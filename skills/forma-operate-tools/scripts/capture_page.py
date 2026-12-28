#!/usr/bin/env python3
"""Record an isolated browser page and bounded observed-selector actions. Silent video only."""
import argparse,datetime,json,math,sys,time
from pathlib import Path
from urllib.parse import urlparse

def validate(url,actions,seconds,width,height):
    if urlparse(url).scheme not in ('http','https'):raise ValueError('Use an HTTP(S) page URL')
    if not math.isfinite(seconds) or not 0<seconds<=30:raise ValueError('Final hold must be 0–30 seconds')
    if not 320<=width<=1920 or not 240<=height<=1080:raise ValueError('Viewport outside bounded recording sizes')
    if not isinstance(actions,list) or len(actions)>30:raise ValueError('At most 30 action steps')
    for s in actions:
        if not isinstance(s,dict) or s.get('type') not in ('click','fill','scroll','wait'):raise ValueError('Unsupported action')
        fields={'click':{'type','selector'},'fill':{'type','selector','text'},'scroll':{'type','x','y'},'wait':{'type','seconds'}}[s['type']]
        if set(s)!=fields:raise ValueError('Action fields do not match its type')
        if s['type'] in ('click','fill') and (not isinstance(s['selector'],str) or not s['selector']):raise ValueError('Observed selector required')
        if s['type']=='fill' and (not isinstance(s['text'],str) or len(s['text'])>4000):raise ValueError('Invalid fill text')
        if s['type']=='wait' and (type(s['seconds']) not in (int,float) or not math.isfinite(s['seconds']) or not 0<=s['seconds']<=15):raise ValueError('Wait at most 15 seconds')
        if s['type']=='scroll' and any(type(s[k]) not in (int,float) or not math.isfinite(s[k]) or abs(s[k])>10000 for k in ('x','y')):raise ValueError('Invalid scroll distance')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('url');p.add_argument('--out',type=Path,required=True);p.add_argument('--actions',type=Path);p.add_argument('--seconds',type=float,default=4);p.add_argument('--width',type=int,default=1280);p.add_argument('--height',type=int,default=720);a=p.parse_args()
    actions=json.loads(a.actions.read_text()) if a.actions else [];validate(a.url,actions,a.seconds,a.width,a.height)
    if a.out.exists():raise ValueError('Output directory already exists')
    from playwright.sync_api import sync_playwright
    a.out.mkdir(parents=True);record={'url':a.url,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'viewport':{'width':a.width,'height':a.height},'audio':False,'profile':'isolated fresh context','events':[],'status':'started','time_accuracy':'wall-clock event offsets approximate video positions; inspect before selecting exact ranges'}
    report=a.out/'capture.json';browser=context=None
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True)
            context=browser.new_context(viewport=record['viewport'],record_video_dir=str(a.out),record_video_size=record['viewport'])
            page=context.new_page();video=page.video;start=time.monotonic()
            page.goto(a.url,wait_until='domcontentloaded',timeout=30000)
            record['events'].append({'event':'page_ready','seconds':time.monotonic()-start})
            for step in actions:
                event={'action':step,'start_seconds':time.monotonic()-start};record['events'].append(event)
                if step['type']=='click':page.locator(step['selector']).click(timeout=10000)
                elif step['type']=='fill':page.locator(step['selector']).fill(step['text'],timeout=10000)
                elif step['type']=='scroll':page.mouse.wheel(step['x'],step['y'])
                else:page.wait_for_timeout(step['seconds']*1000)
                event['end_seconds']=time.monotonic()-start
            page.wait_for_timeout(a.seconds*1000);page.screenshot(path=str(a.out/'final.png'))
            record['final_url']=page.url;context.close();context=None
            saved=Path(video.path());record['video']=saved.name;record['status']='complete'
            browser.close();browser=None
    except Exception as e:
        record['status']='failed';record['error_type']=type(e).__name__;raise
    finally:
        # Playwright's context manager also closes resources on failures.
        report.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'video':str(a.out/record['video']),'manifest':str(report),'audio':False}))
if __name__=='__main__':
    try:main()
    except Exception as e:print(type(e).__name__+': '+str(e)[:500],file=sys.stderr);sys.exit(1)
