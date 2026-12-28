#!/usr/bin/env python3
"""Acquire a direct public HTTP(S) media file; preserve provenance, verify decode, never overwrite."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request


def checked_url(url):
    p=urllib.parse.urlsplit(url)
    if p.scheme not in ('http','https') or not p.hostname or p.username or p.password:
        raise ValueError('Only HTTP(S) URLs without embedded credentials are supported')
    return url


def public_url(url):
    p=urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme,p.netloc,p.path,'',''))


class Redirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        checked_url(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)


def run(args):
    r=subprocess.run(args,capture_output=True,text=True,timeout=90)
    if r.returncode: raise ValueError('Media verification failed: '+r.stderr[-1000:])
    return r.stdout


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('url')
    p.add_argument('--landing-page',required=True)
    p.add_argument('--purpose',required=True)
    p.add_argument('--kind',choices=['image','video','audio'],required=True)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--publisher',default='unverified')
    p.add_argument('--rights',default='unclear; verify before intended use')
    p.add_argument('--rights-url')
    p.add_argument('--max-mb',type=int,default=128)
    a=p.parse_args()
    checked_url(a.url);checked_url(a.landing_page)
    if a.rights_url:checked_url(a.rights_url)
    if not 1<=a.max_mb<=2048:raise ValueError('max-mb must be between 1 and 2048')
    sidecar=a.out.with_name(a.out.name+'.asset.json')
    if a.out.exists() or sidecar.exists():raise ValueError('Output or manifest already exists; choose a new path')
    for binary in ('ffprobe','ffmpeg'):
        if not shutil.which(binary):raise ValueError(binary+' required on PATH')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    temp=None
    try:
        request=urllib.request.Request(a.url,headers={'User-Agent':'Forma/0.1 (media acquisition)'})
        opener=urllib.request.build_opener(Redirects())
        started=time.monotonic()
        digest=hashlib.sha256();size=0
        with opener.open(request,timeout=30) as response:
            final_url=checked_url(response.url)
            mime=response.headers.get_content_type()
            if mime in ('text/html','application/xhtml+xml','application/json'):
                raise ValueError('Server returned a document, not a direct media asset')
            length=response.headers.get('Content-Length')
            if length and int(length)>a.max_mb*1024*1024:raise ValueError('Asset exceeds size limit')
            with tempfile.NamedTemporaryFile(dir=a.out.parent,prefix='.forma-',delete=False) as f:
                temp=Path(f.name)
                while True:
                    block=response.read(1024*256)
                    if not block:break
                    size+=len(block)
                    if size>a.max_mb*1024*1024:raise ValueError('Asset exceeds size limit')
                    if time.monotonic()-started>180:raise ValueError('Download exceeded 180 seconds')
                    digest.update(block);f.write(block)
        if not size:raise ValueError('Empty download')
        probe=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(temp)]))
        streams=probe.get('streams',[])
        wanted='audio' if a.kind=='audio' else 'video'
        if not any(s.get('codec_type')==wanted for s in streams):raise ValueError('Media does not contain expected stream type')
        fmt=probe.get('format',{}).get('format_name','')
        image_format=any(x in fmt for x in ['image2','jpeg_pipe','png_pipe','webp_pipe','bmp_pipe','tiff_pipe','gif','apng','avif'])
        if a.kind=='image' and not image_format:raise ValueError('Expected a supported image container, got '+fmt)
        if a.kind=='video' and image_format:raise ValueError('Expected video, got image container '+fmt)
        # Verify a bounded decode; do not imply the entire clip was checked.
        check=['ffmpeg','-v','error','-xerror','-nostdin','-i',str(temp)]
        check+=['-frames:v','1'] if a.kind=='image' else ['-t','3']
        run(check+['-f','null','-'])
        report={'asset_id':'sha256:'+digest.hexdigest(),'path':a.out.name,'kind':a.kind,'bytes':size,
                'source_url':public_url(a.url),'resolved_url':public_url(final_url),
                'url_query_omitted':bool(urllib.parse.urlsplit(a.url).query or urllib.parse.urlsplit(final_url).query),
                'landing_page':public_url(a.landing_page),'publisher_claim':a.publisher,
                'acquired_at':datetime.now(timezone.utc).isoformat(),'purpose':a.purpose,
                'usage_evidence':a.rights,'rights_url':public_url(a.rights_url) if a.rights_url else None,
                'state':'acquired','technical_check':'first image frame' if a.kind=='image' else 'first up to 3 seconds decoded',
                'content_inspection':'not_performed','selected_ranges':[], 'content_type':mime,
                'format':{k:v for k,v in probe.get('format',{}).items() if k in ('format_name','duration','size','bit_rate')},
                'streams':[{k:v for k,v in s.items() if k in ('codec_type','codec_name','width','height','avg_frame_rate','time_base','duration','sample_rate','channels')} for s in streams]}
        # Exclusive creation avoids silent overwrite, including races.
        with a.out.open('xb') as dest, temp.open('rb') as src:shutil.copyfileobj(src,dest)
        try:
            with sidecar.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
        except Exception:
            a.out.unlink();raise
        print(json.dumps({'asset':str(a.out),'manifest':str(sidecar),'asset_id':report['asset_id']}))
    finally:
        if temp:temp.unlink(missing_ok=True)


if __name__=='__main__':
    try:main()
    except Exception as exc:
        # Avoid printing signed request URLs in transport errors.
        message=str(exc) if isinstance(exc,(ValueError,FileExistsError)) else type(exc).__name__+': acquisition failed'
        print(message,file=sys.stderr);sys.exit(1)
