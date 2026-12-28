#!/usr/bin/env python3
"""Bounded single-speaker Gemini TTS with dry-run estimate and no automatic retry."""
import argparse,base64,hashlib,io,json,math,os,sys,urllib.error,urllib.request,wave
from pathlib import Path
MODEL='gemini-3.8-flash-tts'
ENDPOINT='https://generativelanguage.googleapis.com/v1beta/interactions'

def estimate(text,style):
    # Conservative planning estimate, not an enforceable provider token/output limit.
    seconds=max(len(text.split())/1.5,len(text)/8)*1.5+10
    return {'estimated_seconds':seconds,'estimated_usd':(len((text+style).encode())*0.5+seconds*25*9)/1000000,
            'rates_checked':'2026-10-09','is_hard_cap':False}

def payload(text,voice,style):
    return {'model':MODEL,'input':[{'type':'user_input','content':[{'type':'text','text':text,'annotations':[{'type':'speech_metadata','style':style}]}]}],
            'response_format':{'type':'audio'},'generation_config':{'speech_config':[{'voice':voice}]}}

def extract_audio(response):
    if response.get('status')!='completed':raise ValueError('TTS interaction is not completed; inspect saved response before any retry')
    parts=[c for s in response.get('steps',[]) if s.get('type')=='model_output' for c in s.get('content',[]) if c.get('type')=='audio']
    if not parts:raise ValueError('Response has no audio output')
    part=parts[-1]
    if part.get('mime_type') not in ('audio/wav','audio/x-wav'):raise ValueError('Expected WAV; preserve response and inspect MIME before conversion')
    raw=base64.b64decode(part['data'],validate=True)
    with wave.open(io.BytesIO(raw),'rb') as w:
        frames=w.getnframes();rate=w.getframerate();channels=w.getnchannels();width=w.getsampwidth()
        if not frames or rate<=0 or len(w.readframes(frames))!=frames*channels*width:raise ValueError('Empty or truncated WAV')
        info={'seconds':frames/rate,'sample_rate':rate,'channels':channels,'sample_width':width}
    return raw,info

def key():
    value=os.environ.get('GEMINI_API_KEY')
    if not value:
        path=Path.home()/'.config/forma/credentials.json'
        if path.exists():value=json.loads(path.read_text()).get('GEMINI_API_KEY')
    if not value:raise ValueError('Configure GEMINI_API_KEY privately; never paste it into a project')
    return value

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('script',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--voice',default='Charon');p.add_argument('--style',default='Clear, natural delivery. Read the supplied text exactly, without introductions or additions.');p.add_argument('--max-estimated-usd',type=float,default=0.25);p.add_argument('--dry-run',action='store_true');a=p.parse_args()
    text=a.script.read_text().strip()
    if not text or len(text)>4000 or len(a.style)>1000 or len(a.voice)>100:raise ValueError('Use 1–4000 script characters and a bounded style/voice')
    if not math.isfinite(a.max_estimated_usd) or a.max_estimated_usd<=0:raise ValueError('Cost threshold must be finite and positive')
    budget=estimate(text,a.style)
    if budget['estimated_usd']>a.max_estimated_usd:raise ValueError('Planning estimate exceeds requested threshold; shorten the take or explicitly change the threshold')
    if a.dry_run:print(json.dumps({'model':MODEL,'voice':a.voice,**budget}));return
    if a.out.exists():raise ValueError('Output directory exists; inspect prior results before making another request')
    api_key=key();body=payload(text,a.voice,a.style);a.out.mkdir(parents=True)
    (a.out/'request.json').write_text(json.dumps(body,ensure_ascii=False,indent=2))
    record={'model':MODEL,'budget':budget,'status':'request_started','retry':'none; inspect this checkpoint after unknown outcomes','script_sha256':hashlib.sha256(text.encode()).hexdigest()};checkpoint=a.out/'result.json';checkpoint.write_text(json.dumps(record,indent=2))
    request=urllib.request.Request(ENDPOINT,data=json.dumps(body).encode(),headers={'x-goog-api-key':api_key,'Content-Type':'application/json','User-Agent':'Forma/0.2'})
    try:
        with urllib.request.urlopen(request,timeout=180) as r:
            data=r.read(24*1024*1024+1)
        if len(data)>24*1024*1024:raise ValueError('Response exceeds bounded size; request may have completed, do not retry blindly')
        (a.out/'response.json').write_bytes(data);response=json.loads(data);raw,info=extract_audio(response)
        with (a.out/'narration.wav').open('xb') as f:f.write(raw)
        record.update(status='complete',audio='narration.wav',properties=info,usage=response.get('usage'),inspection='No listening or transcript comparison performed')
    except urllib.error.HTTPError as e:
        record.update(status='http_error',http_status=e.code);raise ValueError('TTS HTTP '+str(e.code)+'; no automatic retry') from None
    except Exception:
        record['status']='incomplete_or_unknown';raise
    finally:checkpoint.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'audio':str(a.out/'narration.wav'),'properties':info,'usage':record['usage']}))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,wave.Error) as e:print(str(e),file=sys.stderr);sys.exit(1)
