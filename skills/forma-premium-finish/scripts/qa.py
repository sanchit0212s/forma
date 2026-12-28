#!/usr/bin/env python3
"""Local render QA: probe, contact sheet, full-size frames, black/freeze/silence, loudness. No network."""
import argparse, json, re, subprocess, sys
from pathlib import Path

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)])
    if r.returncode:
        sys.exit("ffprobe failed: " + r.stderr.strip())
    return json.loads(r.stdout)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--out", type=Path, required=True, help="output directory")
    p.add_argument("--frames", type=int, default=24, help="contact-sheet frame count")
    p.add_argument("--at", default="", help="comma-separated seconds for full-size frames")
    p.add_argument("--cols", type=int, default=6)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    info = probe(a.video)
    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    rep = {"file": str(a.video), "duration_s": round(dur, 3),
           "video": {k: vs.get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "pix_fmt")} if vs else None,
           "audio": {k: au.get(k) for k in ("codec_name", "sample_rate", "channels")} if au else None}
    if vs:
        fps = a.frames / dur
        sheet = a.out / "contact-sheet.jpg"
        rows = -(-a.frames // a.cols)
        r = run(["ffmpeg", "-v", "error", "-y", "-i", str(a.video), "-vf",
                 f"fps={fps},scale=480:-2,tile={a.cols}x{rows}", "-frames:v", "1", "-q:v", "3", str(sheet)])
        rep["contact_sheet"] = str(sheet) if r.returncode == 0 else r.stderr.strip()
        rep["frames"] = []
        for t in [x for x in a.at.split(",") if x.strip()]:
            f = a.out / f"frame-{float(t):08.3f}.png"
            r = run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", str(a.video), "-frames:v", "1", str(f)])
            rep["frames"].append(str(f) if r.returncode == 0 else r.stderr.strip())
        d = run(["ffmpeg", "-hide_banner", "-i", str(a.video), "-vf",
                 "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.003:d=1.5", "-an", "-f", "null", "-"]).stderr
        rep["black_ranges"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", d)
        rep["freeze_starts"] = re.findall(r"freeze_start: ([\d.]+)", d)
    if au:
        d = run(["ffmpeg", "-hide_banner", "-i", str(a.video), "-af",
                 "ebur128=peak=true,silencedetect=n=-50dB:d=1.0", "-vn", "-f", "null", "-"]).stderr
        m = re.search(r"I:\s+(-?[\d.]+) LUFS.*?LRA:\s+([\d.]+) LU.*?Peak:\s+(-?[\d.]+) dBFS", d.split("Summary:")[-1], re.S)
        if m:
            rep["loudness"] = {"integrated_lufs": float(m[1]), "lra_lu": float(m[2]), "true_peak_dbtp": float(m[3])}
        rep["silence_starts"] = re.findall(r"silence_start: ([\d.]+)", d)
    rep["note"] = ("Automated candidates only. View contact sheet and full-size frames; judge motion in playback "
                   "or dense frame sequences. Targets: ~-14 LUFS web, true peak <= -1 dBTP.")
    (a.out / "qa.json").write_text(json.dumps(rep, indent=2))
    print(json.dumps(rep, indent=2))

if __name__ == "__main__":
    main()
