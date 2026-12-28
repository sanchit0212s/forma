#!/usr/bin/env python3
"""Check explicit export properties and optional complete decode; never overwrite a report."""
import argparse,json,math,subprocess,sys
from fractions import Fraction
from pathlib import Path
ALLOWED={'width','height','fps','fps_tolerance','duration','duration_tolerance','video_codec','audio_required','audio_codec','sample_rate','channels','color_transfer','color_primaries','color_space'}

def validate_spec(spec):
    if not isinstance(spec,dict) or not spec:raise ValueError('Specification must be a nonempty object')
    if set(spec)-ALLOWED:raise ValueError('Unknown specification keys: '+', '.join(sorted(set(spec)-ALLOWED)))
    for k,v in spec.items():
        if k=='audio_required':
            if type(v) is not bool:raise ValueError('audio_required must be boolean')
        elif k in ('video_codec','audio_codec','color_transfer','color_primaries','color_space'):
            if not isinstance(v,str) or not v:raise ValueError(k+' must be a string')
        elif type(v) not in (int,float) or not math.isfinite(v) or v<0 or (v==0 and not k.endswith('tolerance')):raise ValueError('Invalid '+k)
    if spec.get('audio_required') is False and any(k in spec for k in ('audio_codec','channels','sample_rate')):raise ValueError('Audio properties conflict with audio_required=false')

def inspect(path,spec,decode=False):
    validate_spec(spec)
    p=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)],capture_output=True,text=True,timeout=60)
    if p.returncode:raise ValueError('Cannot probe media: '+p.stderr[-1000:])
    raw=json.loads(p.stdout);v=next((s for s in raw['streams'] if s['codec_type']=='video'),{});a=next((s for s in raw['streams'] if s['codec_type']=='audio'),{})
    try:fps=float(Fraction(v.get('avg_frame_rate','0/1')))
    except (ValueError,ZeroDivisionError):fps=None
    observed={'width':v.get('width'),'height':v.get('height'),'fps':fps,'duration':float(raw['format'].get('duration',0)),
        'video_codec':v.get('codec_name'),'audio_required':bool(a),'audio_codec':a.get('codec_name'),'sample_rate':int(a.get('sample_rate',0)),
        'channels':a.get('channels'),'color_transfer':v.get('color_transfer'),'color_primaries':v.get('color_primaries'),'color_space':v.get('color_space')}
    failures=[]
    for k,want in spec.items():
        if k.endswith('_tolerance'):continue
        actual=observed[k]
        tolerance=spec.get(k+'_tolerance',0.01 if k=='fps' else 0.1) if k in ('fps','duration') else 0
        good=actual is not None and (abs(actual-want)<=tolerance if k in ('fps','duration') else actual==want)
        if not good:failures.append({'property':k,'expected':want,'actual':actual})
    decode_result='not_requested'
    if decode:
        result=subprocess.run(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(path),'-f','null','-'],capture_output=True,text=True,timeout=1800)
        decode_result='passed' if result.returncode==0 else 'failed'
        if result.returncode:failures.append({'property':'full_decode','detail':result.stderr[-2000:]})
    return {'source':path.name,'spec':spec,'observed':observed,'full_decode':decode_result,'failures':failures,'passed':not failures,
            'limits':'Average fps and file mechanics only; no editorial, perceptual, caption or listening certification'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('media',type=Path);p.add_argument('--spec',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--decode',action='store_true');a=p.parse_args()
    if a.out.exists():raise ValueError('Report exists; choose a new path')
    result=inspect(a.media,json.loads(a.spec.read_text()),a.decode)
    with a.out.open('x') as f:json.dump(result,f,indent=2)
    print(json.dumps({'passed':result['passed'],'report':str(a.out)}));return 0 if result['passed'] else 1
if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,OSError,KeyError,subprocess.TimeoutExpired) as e:print(str(e),file=sys.stderr);sys.exit(1)
