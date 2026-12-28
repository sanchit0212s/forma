#!/usr/bin/env python3
"""Bounded, non-destructive media preparation. Requires ffmpeg/ffprobe on PATH."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys


def run(args, timeout=120):
    result = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(result.stderr[-3000:] or 'Command failed')
    return result


def probe(path):
    raw = json.loads(run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]).stdout)
    keep = ['index','codec_type','codec_name','width','height','sample_aspect_ratio','display_aspect_ratio',
            'r_frame_rate','avg_frame_rate','time_base','start_time','duration','nb_frames','sample_rate',
            'channels','channel_layout','color_space','color_transfer','color_primaries','side_data_list']
    digest = hashlib.sha256()
    with path.open('rb') as f:
        for part in iter(lambda: f.read(1024*1024), b''): digest.update(part)
    return {'asset_id': 'sha256:'+digest.hexdigest(), 'filename':path.name,
            'bytes':path.stat().st_size, 'format':{k:v for k,v in raw.get('format',{}).items()
            if k in ['format_name','duration','start_time','bit_rate','size']},
            'streams':[{k:s[k] for k in keep if k in s} for s in raw.get('streams',[])],
            'content_inspection':'not_performed','sync':'not_measured'}


def number(value):
    x=float(value)
    if not math.isfinite(x) or x<0: raise argparse.ArgumentTypeError('Use finite nonnegative seconds')
    return x


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('--out',type=Path,required=True,help='New output directory; never overwritten')
    parser.add_argument('--times',type=number,nargs='*',default=[],help='Zero-based video PTS sample seconds')
    parser.add_argument('--audio-start',type=number)
    parser.add_argument('--audio-duration',type=number,default=15)
    a=parser.parse_args()
    if not a.source.is_file(): raise ValueError('Source is not a file')
    if a.out.exists(): raise ValueError('Output directory already exists; choose a new one')
    if len(a.times)>48: raise ValueError('At most 48 deliberate samples per invocation')
    if a.audio_start is not None and not 0<a.audio_duration<=120:
        raise ValueError('Audio duration must be greater than 0 and at most 120 seconds')
    for executable in ['ffmpeg','ffprobe']:
        if not shutil.which(executable): raise ValueError(executable+' is required on PATH')
    report=probe(a.source)
    video=next((s for s in report['streams'] if s['codec_type']=='video'),None)
    audio=next((s for s in report['streams'] if s['codec_type']=='audio'),None)
    if a.times and not video: raise ValueError('No video stream to sample')
    if a.audio_start is not None and not audio: raise ValueError('No audio stream to extract')
    a.out.mkdir(parents=True)
    report.update({'sample_clock':'video PTS relative to first decoded video frame',
                   'samples':[], 'audio_extract':None,
                   'coverage':'Selected stills only; no continuous visual inspection or listening performed'})
    try:
        for i,t in enumerate(a.times):
            output=a.out/f'frame-{i:03d}.png'
            # Normalize video timestamps explicitly. Decode until first frame at/after target.
            vf=f'setpts=PTS-STARTPTS,select=gte(t\\,{t:.9f}),showinfo,scale=min(1280\\,iw):-2'
            result=run(['ffmpeg','-hide_banner','-nostdin','-i',str(a.source.resolve()),'-map','0:v:0',
                        '-vf',vf,'-frames:v','1','-fps_mode','vfr','-update','1','-n',str(output)], timeout=180)
            actual=re.search(r'\bn:\s*0\s+pts:.*?pts_time:([\d.eE+\-]+)',result.stderr)
            if not output.exists() or not actual: raise ValueError(f'No decoded frame at or after {t}; may be beyond source end')
            report['samples'].append({'requested_seconds':t,'decoded_video_seconds':float(actual.group(1)),
                                      'path':output.name,'inspection':'not_yet_viewed'})
        if a.audio_start is not None:
            output=a.out/'audio.wav'
            run(['ffmpeg','-v','error','-nostdin','-i',str(a.source.resolve()),'-ss',str(a.audio_start),
                 '-t',str(a.audio_duration),'-map','0:a:0','-vn','-ac','1','-ar','16000','-c:a','pcm_s16le','-n',str(output)])
            info=probe(output)
            report['audio_extract']={'path':output.name,'requested_start_seconds':a.audio_start,
                'clock':'ffmpeg input timeline; verify alignment for nonzero stream starts',
                'requested_duration_seconds':a.audio_duration,'actual_duration_seconds':info['format'].get('duration'),
                'derivative':'mono 16 kHz for speech inspection/transcription; use original for stereo/mix judgment',
                'listened':False}
        report['status']='prepared'
    except Exception as error:
        report['status']='failed'
        report['error']=str(error)
        raise
    finally:
        (a.out/'inspection.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'report':str(a.out/'inspection.json'),'samples':len(report['samples']),'status':report['status']}))


if __name__=='__main__':
    try: main()
    except (ValueError,RuntimeError,OSError,subprocess.TimeoutExpired) as exc:
        print(str(exc),file=sys.stderr);sys.exit(1)
