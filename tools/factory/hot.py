#!/usr/bin/env python3
"""Finds the hottest 16 seconds of every song (the second its strongest peak opens) and writes it as "hot" in radio/t/*.json,
so that listeners can hear a taste of the coming hours. python3 tools/factory/hot.py"""
import json,glob,os,time,subprocess,numpy as np
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../radio/t/')
for p in sorted(glob.glob(T+'*.json')):
    L=json.load(open(p));ch=False
    for x in L:
        if x.get('ok') and not x.get('air') and x.get('made')==time.strftime('%Y-%m-%d'):x['air']=time.strftime('%Y-%m-%dT%H:00:00Z',time.gmtime());ch=True  # from this hour the player may use it; older hours are never planned again
        if 'hot' in x and x.get('hotof')==x['sec']:continue
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',T+x['id']+'.mp3','-ac','1','-ar','11025','-f','f32le','-'],capture_output=True).stdout,np.float32);b=60/x['bpm']*x.get('ts',4);n=int(b*11025);o=int(x.get('beat',0)*11025);e=np.array([np.sqrt((y[o+i*n:o+(i+1)*n]**2).mean()) for i in range((len(y)-o)//n)]);w=max(4,int(round(16/b)));q=4
        # a peak that follows something quieter hits hardest: start just before it opens
        sc=[e[i:i+w].mean()-.75*e[max(0,i-q):i].mean() if i>=q and i+w<=len(e) else -9 for i in range(len(e))];i=int(np.argmax(sc));x['hot']=round(max(0,x.get('beat',0)+(i-1)*b),2);x['hotof']=x['sec'];ch=True
    if ch:json.dump(L,open(p,'w'),ensure_ascii=False,indent=0)
    print(os.path.basename(p),[(x['id'][:26],x['hot']) for x in L][:4])
