#!/usr/bin/env python3
"""Bounded Groq (Orpheus) narration: dry-run estimate, sentence-sized requests, no automatic retry.

Groq accepts at most 200 characters per request, so the script is split at sentence
boundaries and the returned WAV parts are joined with a short pause.
"""
import argparse,hashlib,io,json,math,os,re,sys,time,urllib.error,urllib.request,wave
from pathlib import Path
MODELS={'en':'canopylabs/orpheus-v1-english','ar':'canopylabs/orpheus-arabic-saudi'}
VOICES={'en':('autumn','diana','hannah','austin','daniel','troy'),'ar':('abdullah','fahad','sultan','lulwa','noura','aisha')}
USD_PER_MILLION={'en':22,'ar':40}  # https://console.groq.com/docs/text-to-speech/orpheus, checked 2026-12-28
ENDPOINT='https://api.groq.com/openai/v1/audio/speech'
LIMIT=200
MAX_PART_BYTES=24*1024*1024

def split_text(text,limit=LIMIT):
    """Split at sentence ends, then clauses, then words. Spoken text is never dropped."""
    pieces=[]
    def add(chunk,patterns):
        chunk=chunk.strip()
        if not chunk:return
        if len(chunk)<=limit:pieces.append(chunk);return
        if not patterns:raise ValueError(f'A single word is longer than {limit} characters; edit the script')
        for part in re.split(patterns[0],chunk):add(part,patterns[1:])
    add(' '.join(text.split()),[r'(?<=[.!?؟…])\s+',r'(?<=[,;:،؛—–])\s+',r'\s+'])
    out=[]
    for piece in pieces:
        # Refill after splitting, but keep a finished sentence at the end of its request where possible.
        if out and len(out[-1])+1+len(piece)<=limit and (out[-1][-1] not in '.!?؟…' or len(out[-1])<60):out[-1]+=' '+piece
        else:out.append(piece)
    return out

def with_direction(chunks,direction):
    return [f'[{direction}] {c}' for c in chunks] if direction else chunks

def key():
    value=os.environ.get('GROQ_API_KEY')
    if not value:
        path=Path.home()/'.config/forma/credentials.json'
        if path.exists():value=json.loads(path.read_text()).get('GROQ_API_KEY')
    if not value:raise ValueError('No Groq key. Run configure_credentials.py in your own terminal; never paste a key into a project')
    return value

def read_wav(raw):
    """Return (params, pcm). Streamed WAV headers may carry placeholder sizes, so read the real data."""
    with wave.open(io.BytesIO(raw),'rb') as w:
        params=(w.getnchannels(),w.getsampwidth(),w.getframerate())
        pcm=w.readframes((len(raw)//(params[0]*params[1]))+1)
    size=params[0]*params[1]
    pcm=pcm[:len(pcm)//size*size]
    if not pcm:raise ValueError('Groq returned an empty WAV')
    return params,pcm

def explain(code,body):
    try:error=json.loads(body).get('error',{})
    except (json.JSONDecodeError,UnicodeDecodeError,AttributeError):error={}
    if not isinstance(error,dict):error={}
    kind=str(error.get('code') or '');message=str(error.get('message') or '')
    if 'terms' in kind or 'terms' in message.lower():
        return 'Groq needs the model terms accepted once. An account admin should open https://console.groq.com/playground?model=canopylabs%2Forpheus-v1-english, accept them, then run this again with --resume'
    if code==401:return 'Groq rejected the key. Run configure_credentials.py again'
    if code==429:return 'Groq rate or daily voice limit reached. Wait and use --resume, or make this narration with narrate.py (Gemini). Limits: https://console.groq.com/docs/rate-limits'
    return f'Groq HTTP {code}{" ("+kind+")" if re.fullmatch("[a-z_]{1,60}",kind) else ""}; no automatic retry'

def request_part(text,model,voice,api_key):
    body=json.dumps({'model':model,'voice':voice,'input':text,'response_format':'wav'}).encode()
    request=urllib.request.Request(ENDPOINT,data=body,headers={'Authorization':'Bearer '+api_key,'Content-Type':'application/json','User-Agent':'Forma/0.3'})
    with urllib.request.urlopen(request,timeout=120) as r:data=r.read(MAX_PART_BYTES+1)
    if len(data)>MAX_PART_BYTES:raise ValueError('Response exceeds bounded size')
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('script',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--language',choices=sorted(MODELS),default='en');p.add_argument('--voice',help='English: '+', '.join(VOICES['en'])+'. Arabic: '+', '.join(VOICES['ar']))
    p.add_argument('--direction',default='',help='English only: one or two words such as "warm" or "professionally"; empty is most natural')
    p.add_argument('--pause',type=float,default=0.18,help='Seconds of silence between requests')
    p.add_argument('--interval',type=float,default=6.5,help='Seconds between requests; the free plan allowed about 10 a minute when checked')
    p.add_argument('--max-estimated-usd',type=float,default=0.25);p.add_argument('--resume',action='store_true',help='Continue this --out directory, sending only the missing parts')
    p.add_argument('--dry-run',action='store_true');a=p.parse_args()
    text=a.script.read_text(encoding='utf-8').strip()
    if not text or len(text)>12000:raise ValueError('Use 1–12000 script characters; split longer narration by chapter')
    if a.direction and (a.language!='en' or not re.fullmatch(r'[A-Za-z ]{1,40}',a.direction)):raise ValueError('Directions are short English words and need the English model')
    if not 0<=a.pause<=3 or not 0<=a.interval<=120:raise ValueError('Pause must be 0–3 s and interval 0–120 s')
    if not math.isfinite(a.max_estimated_usd) or a.max_estimated_usd<=0:raise ValueError('Cost threshold must be finite and positive')
    voice=a.voice or VOICES[a.language][0 if a.language=='ar' else 5]
    if voice not in VOICES[a.language]:raise ValueError('Unknown voice; choose from '+', '.join(VOICES[a.language]))
    limit=LIMIT-(len(a.direction)+3 if a.direction else 0)
    chunks=with_direction(split_text(text,limit),a.direction);model=MODELS[a.language]
    usd=sum(map(len,chunks))*USD_PER_MILLION[a.language]/1e6
    plan={'model':model,'voice':voice,'requests':len(chunks),'characters':sum(map(len,chunks)),'estimated_usd_if_paid_plan':round(usd,5),'is_hard_cap':False}
    if usd>a.max_estimated_usd:raise ValueError('Planning estimate exceeds the threshold; shorten the take or change the threshold')
    if a.dry_run:print(json.dumps({**plan,'parts':chunks},ensure_ascii=False,indent=2));return
    digest=hashlib.sha256(json.dumps([model,voice,chunks]).encode()).hexdigest();checkpoint=a.out/'result.json'
    if a.out.exists():
        if not a.resume:raise ValueError('Output directory exists; inspect it, then choose a new --out or add --resume')
        if json.loads(checkpoint.read_text()).get('plan_sha256')!=digest:raise ValueError('The script, voice or direction changed; use a new --out')
    api_key=key();a.out.mkdir(parents=True,exist_ok=True)
    record={'provider':'groq',**plan,'plan_sha256':digest,'parts':chunks,'status':'request_started','retry':'none; inspect, then use --resume for missing parts'}
    save=lambda:checkpoint.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    save();sent=0
    try:
        for i,chunk in enumerate(chunks):
            target=a.out/f'part-{i:03d}.wav'
            if target.exists():continue
            if sent:time.sleep(a.interval)
            sent+=1;raw=request_part(chunk,model,voice,api_key);read_wav(raw)
            temporary=target.with_suffix('.tmp');temporary.write_bytes(raw);temporary.replace(target)
        params=None;starts=[];frames=0;audio=[]
        for i in range(len(chunks)):
            current,pcm=read_wav((a.out/f'part-{i:03d}.wav').read_bytes());params=params or current
            if current!=params:raise ValueError('Parts have different audio formats; inspect them before joining')
            size=params[0]*params[1]
            if i:
                gap=round(a.pause*params[2]);audio.append(b'\0'*gap*size);frames+=gap
            starts.append(round(frames/params[2],3));audio.append(pcm);frames+=len(pcm)//size
        with wave.open(str(a.out/'narration.wav'),'wb') as w:
            w.setnchannels(params[0]);w.setsampwidth(params[1]);w.setframerate(params[2]);w.writeframes(b''.join(audio))
        record.update(status='complete',audio='narration.wav',part_starts=starts,properties={'seconds':round(frames/params[2],3),'sample_rate':params[2],'channels':params[0]},inspection='No listening or transcript comparison performed')
    except urllib.error.HTTPError as e:
        record.update(status='http_error',http_status=e.code);raise ValueError(explain(e.code,e.read(65536))) from None
    except Exception:
        record['status']='incomplete_or_unknown';raise
    finally:save()
    print(json.dumps({'audio':str(a.out/'narration.wav'),'properties':record['properties'],'requests':len(chunks)}))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,EOFError,wave.Error) as e:print(str(e),file=sys.stderr);sys.exit(1)
