#!/usr/bin/env python3
"""Create a bounded SDR proxy/excerpt; preserve originals and record container-clock mapping."""
import argparse, hashlib, json, math, subprocess, sys
from pathlib import Path

def run(args):
    p=subprocess.run(args,capture_output=True,text=True,timeout=1800)
    if p.returncode: raise ValueError(p.stderr[-2000:])
    return p.stdout

def probe(path):
    return json.loads(run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--start',type=float,default=0);p.add_argument('--duration',type=float)
    p.add_argument('--width',type=int,default=1280);p.add_argument('--fps',type=float,default=30)
    p.add_argument('--audio-stream',type=int,default=0);p.add_argument('--assume-sdr',action='store_true')
    a=p.parse_args()
    if not a.source.is_file() or a.out.exists():raise ValueError('Source must exist and output directory must be new')
    if not math.isfinite(a.start) or a.start<0 or not math.isfinite(a.fps) or not 1<=a.fps<=120 or not 64<=a.width<=3840:raise ValueError('Invalid start, fps or width')
    if a.audio_stream<0:raise ValueError('Audio ordinal must be nonnegative')
    source=probe(a.source);streams=source['streams'];v=next((s for s in streams if s['codec_type']=='video'),None)
    if not v:raise ValueError('No video stream')
    tr=v.get('color_transfer','unknown')
    if tr in ('smpte2084','arib-std-b67','log','log_sqrt'):raise ValueError('HDR/log requires a profile-aware conversion; this helper handles SDR only')
    if tr in ('unknown','unspecified') and not a.assume_sdr:raise ValueError('Unknown transfer: inspect source and pass --assume-sdr only if appropriate')
    total=float(source['format']['duration']);duration=a.duration if a.duration is not None else total-a.start
    if not math.isfinite(total) or not math.isfinite(duration) or duration<=0 or duration>3600 or a.start+duration>total+0.001:raise ValueError('Range must fit source and be at most one hour')
    audio=[s for s in streams if s['codec_type']=='audio']
    if audio and a.audio_stream>=len(audio):raise ValueError('Audio stream ordinal does not exist')
    a.out.mkdir(parents=True);output=a.out/'prepared.mp4'
    record={'source_name':a.source.name,'source_sha256':digest(a.source),'source_probe':source,'requested_start':a.start,'requested_duration':duration,
            'clock':'seconds relative to container start; input streams retain relative offsets',
            'source_time_mapping':'source_relative_seconds = output_seconds + requested_start',
            'mapping_tolerance_seconds':1/a.fps,'fps_conversion':'CFR resampling; not lossless',
            'assumed_sdr':a.assume_sdr,'audio_ordinal':a.audio_stream if audio else None,'status':'started'}
    report=a.out/'preparation.json';report.write_text(json.dumps(record,indent=2))
    cmd=['ffmpeg','-v','error','-nostdin','-i',str(a.source.resolve()),'-ss',str(a.start),'-t',str(duration),'-map','0:v:0']
    if audio:cmd+=['-map',f'0:a:{a.audio_stream}']
    cmd+=['-vf',f"scale=w='min({a.width},iw)':h=-2:reset_sar=1,fps={a.fps}",'-c:v','libx264','-threads','1','-preset','fast','-crf','20','-pix_fmt','yuv420p']
    if audio:cmd+=['-c:a','aac','-ar','48000']
    cmd+=['-movflags','+faststart','-n',str(output)]
    try:
        run(cmd);record['output_probe']=probe(output)
        run(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(output),'-f','null','-'])
        record.update(status='complete',output='prepared.mp4',output_sha256=digest(output))
    except Exception:
        record['status']='failed';raise
    finally:report.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'output':str(output),'record':str(report)}))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,subprocess.TimeoutExpired) as e:print(str(e),file=sys.stderr);sys.exit(1)
