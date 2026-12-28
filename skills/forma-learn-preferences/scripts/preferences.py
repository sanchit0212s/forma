#!/usr/bin/env python3
"""Inspect or append scoped editorial preferences; preserve superseded history."""
import argparse,datetime,json,os,re,sys,tempfile,uuid
from pathlib import Path

def read(path):
    if path.is_symlink():raise ValueError('Preference path must not be a symlink')
    data=json.loads(path.read_text()) if path.exists() else {'schema':1,'entries':[]}
    if data.get('schema')!=1 or not isinstance(data.get('entries'),list):raise ValueError('Invalid preference file')
    return data

def valid_scope(scope):
    return scope=='general' or re.fullmatch(r'(project|format|channel|brand):[^\s:][^\n]*',scope) is not None

def add(path,statement,scope,source,kind,supersedes=None):
    if not valid_scope(scope) or not statement.strip() or not source.strip() or kind not in ('explicit','inferred'):raise ValueError('Statement, source, kind and explicit scope required')
    data=read(path)
    if supersedes:
        prior=next((e for e in data['entries'] if e['id']==supersedes),None)
        if not prior or prior['scope']!=scope or not prior['active']:raise ValueError('Supersedes must name an active record in the same scope')
        if prior['kind']=='explicit' and kind=='inferred':raise ValueError('An inference cannot supersede an explicit instruction')
        prior['active']=False
    record={'id':str(uuid.uuid4()),'statement':statement,'scope':scope,'source':source,'kind':kind,'supersedes':supersedes,'active':True,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    data['entries'].append(record);path.parent.mkdir(parents=True,exist_ok=True)
    fd,temp=tempfile.mkstemp(prefix='.forma-preferences-',dir=path.parent)
    try:
        with os.fdopen(fd,'w') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
        os.replace(temp,path)
    finally:
        if os.path.exists(temp):os.unlink(temp)
    return record

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['add','list']);p.add_argument('file',type=Path)
    p.add_argument('--statement');p.add_argument('--scope');p.add_argument('--source');p.add_argument('--kind',choices=['explicit','inferred'],default='explicit');p.add_argument('--supersedes');p.add_argument('--history',action='store_true');a=p.parse_args()
    if a.action=='add':
        if not all((a.statement,a.scope,a.source)):raise ValueError('add requires statement, scope and source')
        result=add(a.file,a.statement,a.scope,a.source,a.kind,a.supersedes)
    else:result=[e for e in read(a.file)['entries'] if (a.history or e['active']) and (not a.scope or e['scope']==a.scope)]
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError) as e:print(str(e),file=sys.stderr);sys.exit(1)
