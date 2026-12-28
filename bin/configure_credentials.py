#!/usr/bin/env python3
"""Save your own API keys for Forma. Run this in your own terminal, not in a chat.

  python3 configure_credentials.py          add or change keys (typing stays hidden)
  python3 configure_credentials.py --check  test saved keys without showing them
"""
import argparse,getpass,json,os,sys,tempfile,urllib.error,urllib.request
from pathlib import Path
PATH=Path.home()/'.config'/'forma'/'credentials.json'
KEYS=[
 ('GROQ_API_KEY','Groq','recommended, free plan','https://console.groq.com/keys',
  ['Transcription, captions and English voiceover.','Voiceover also needs the voice model terms accepted once at',
   'https://console.groq.com/playground?model=canopylabs%2Forpheus-v1-english'],
  'https://api.groq.com/openai/v1/models','Authorization','Bearer '),
 ('GEMINI_API_KEY','Gemini','optional, free tier where available','https://aistudio.google.com/apikey',
  ['Lets Claude watch your footage, and gives a second voice for longer narration.',
   'AI Studio is limited to supported countries and ages. On the free tier Google may use',
   'what you send to improve its products, so do not send private or client footage.'],
  'https://generativelanguage.googleapis.com/v1beta/models?pageSize=1','x-goog-api-key',''),
 ('ASSEMBLYAI_API_KEY','AssemblyAI','optional, most people skip this','https://www.assemblyai.com/dashboard',
  ['Transcription with speaker labels.'],'https://api.assemblyai.com/v2/transcript?limit=1','Authorization',''),
]

def load():
    if not PATH.exists():return {}
    try:data=json.loads(PATH.read_text(encoding='utf-8'))
    except json.JSONDecodeError:raise SystemExit(f'{PATH} is not valid JSON. Fix or move it first; nothing was changed.')
    if not isinstance(data,dict):raise SystemExit(f'{PATH} has an unexpected format; nothing was changed.')
    return data

def save(data):
    PATH.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(dir=PATH.parent,prefix='.credentials-')  # created with mode 0600
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:json.dump(data,f,indent=2);f.write('\n')
        os.replace(name,PATH)
    except BaseException:
        if os.path.exists(name):os.unlink(name)
        raise

def test(entry,value):
    _,_,_,_,_,url,header,prefix=entry
    request=urllib.request.Request(url,headers={header:prefix+value,'User-Agent':'Forma/0.3'})
    try:
        with urllib.request.urlopen(request,timeout=20):return True,'works'
    except urllib.error.HTTPError as e:
        if e.code in (400,401,403):return False,f'rejected (HTTP {e.code})'
        return None,f'could not be checked (HTTP {e.code})'
    except (urllib.error.URLError,OSError):return None,'could not be checked (no connection)'

def check():
    data=load();bad=False
    for entry in KEYS:
        value=os.environ.get(entry[0]) or data.get(entry[0])
        if not value:print(f'  {entry[1]}: not set ({entry[2]})');continue
        ok,message=test(entry,value);bad|=ok is False
        print(f'  {entry[1]}: {message}')
    return 1 if bad else 0

def configure():
    if not sys.stdin.isatty():raise SystemExit('Run this in your own terminal so your keys stay hidden and out of the chat.')
    data=load();changed=False
    print('Forma keys. Typing is hidden. Press Enter to skip a key or keep the saved one.')
    for entry in KEYS:
        name,label,status,link,notes=entry[:5]
        print(f'\n{label} ({status}){" - already saved" if data.get(name) else ""}')
        for note in notes:print('  '+note)
        print('  Get a key: '+link)
        value=getpass.getpass(f'  {label} key: ').strip()
        if not value:continue
        if any(c.isspace() or not c.isprintable() for c in value) or not value.isascii():print('  That does not look like a key; skipped.');continue
        _,message=test(entry,value);print(f'  Key {message}.')
        if _ is False:print('  Not saved.');continue
        data[name]=value;changed=True
    if changed:save(data);print(f'\nSaved to {PATH}, readable only by you.')
    else:print('\nNothing changed.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--check',action='store_true');a=p.parse_args()
    try:sys.exit(check() if a.check else configure())
    except (KeyboardInterrupt,EOFError):print('\nStopped. Nothing was saved.');sys.exit(130)
