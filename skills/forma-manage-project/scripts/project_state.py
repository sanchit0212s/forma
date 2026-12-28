#!/usr/bin/env python3
"""Hash an explicit project inventory or verify it after relocation."""
import argparse,hashlib,json,sys
from pathlib import Path

def safe(root,name):
    p=Path(name)
    if p.is_absolute() or '..' in p.parts or not p.parts:raise ValueError('Use project-relative file paths')
    q=root
    for part in p.parts:
        q=q/part
        if q.is_symlink():raise ValueError('Symlink outside portable inventory: '+name)
    if not q.is_file():raise ValueError('Missing file: '+name)
    return q

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True)
    s=sub.add_parser('snapshot');s.add_argument('root',type=Path);s.add_argument('--files',nargs='+',required=True);s.add_argument('--out',type=Path,required=True)
    v=sub.add_parser('verify');v.add_argument('root',type=Path);v.add_argument('--manifest',type=Path,required=True);a=p.parse_args()
    root=a.root.resolve()
    if a.action=='snapshot':
        if a.out.exists():raise ValueError('Manifest exists')
        files={n:digest(safe(root,n)) for n in a.files}
        with a.out.open('x') as f:json.dump({'schema':1,'files':files,'coverage':'Only explicitly listed files'},f,indent=2)
        print(json.dumps({'files':len(files),'manifest':str(a.out)}))
    else:
        record=json.loads(a.manifest.read_text())
        if record.get('schema')!=1 or not record.get('files'):raise ValueError('Invalid inventory')
        failed=[n for n,h in record['files'].items() if digest(safe(root,n))!=h]
        if failed:raise ValueError('Changed files: '+', '.join(failed))
        print(json.dumps({'verified':len(record['files']),'scope':'Listed files; dependencies not checked'}))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError) as e:print(str(e),file=sys.stderr);sys.exit(1)
