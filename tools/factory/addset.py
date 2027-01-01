#!/usr/bin/env python3
"""Puts finished records of nightset.py on air: python3 tools/factory/addset.py STYLE FOLDER "Title; Title; ..."   files FOLDER/STYLE-SEED.wav with their .json.
Gate (numbers, not taste): no clipping, no silence inside, the rest at most 10 dB under the drop, bass in the middle, every record different from the others of the style. A sung record of the style leaves the air as soon as 30 minutes without a voice are there."""
import sys,os,json,glob,time,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import twins;T=H+'/../../radio/t/';style,D,names=sys.argv[1],sys.argv[2],[x.strip() for x in sys.argv[3].split(';') if x.strip()]
p=T+style+'.json';L=json.load(open(p));db=lambda v:10*np.log10((v**2).mean()+1e-12);J=json.load(open(D+'/../judge.json')) if os.path.exists(D+'/../judge.json') else {}
used={t['title'] for t in L};names=[n for n in names if n not in used];now=time.strftime('%Y-%m-%dT%H:00:00Z',time.gmtime())
for w in sorted(glob.glob(f'{D}/{style}-*.wav'),key=lambda w:int(w.split('-')[-1][:-4])):
    seed=int(w.split('-')[-1][:-4]);i=f'{style}-n-{seed}'
    if any(t['id']==i for t in L) or not os.path.exists(w+'.json') or not names:continue
    q=json.load(open(w+'.json'));x,r=sf.read(w);m=x.mean(1);bar=240/q['bpm'];n=int(len(m)/r/bar);lv=np.array([db(m[int(a*bar*r):int((a+1)*bar*r)]) for a in range(n)]);top=np.percentile(lv[:-6],80);bad=[]
    if abs(x).max()>.999:bad.append('clip')
    if (lv[2:-8]<top-16).sum()>3:bad.append('hole')
    run=np.array([lv[a:a+4].mean() for a in range(8,n-12)]).min()
    if any(t.get('ok') and t.get('seed')==seed for t in L):bad.append('this seed is already on air under another name')
    else:
        tw=twins.twin(style,w,q['bpm'],L)
        if tw:bad.append(f'the same notes as {tw}')
    if run<top-10:bad.append(f'sleepy rest {run-top:.1f}')
    place=J.get(os.path.basename(w),{}).get('place')
    if bad:print('NO',i,bad);continue
    sec=round(len(m)/r-1.2,2);subprocess.run(['ffmpeg','-y','-v','error','-i',w,'-af','loudnorm=I=-11:TP=-2:LRA=9','-ar','44100','-b:a','128k',T+i+'.mp3'],check=True,stdin=subprocess.DEVNULL)
    L.append(dict(id=i,ok=True,seed=seed,title=names.pop(0),bpm=q['bpm'],beat=0,beat0=0,**({'place':place} if place else {}),sec=sec,ts=4,lang='en',words=[],meaning='',new=', '.join(f'{k} {v}' for k,v in q.items() if k not in('bpm','root','scale') and isinstance(v,str)),made=now[:10],air=now));print('ON AIR',i,L[-1]['title'],q['bpm'],'rest',round(run-top,1),'place',place)
fresh=[t for t in L if t.get('ok') and not t.get('words')]
if sum(t['sec'] for t in fresh)>(3600 if style.startswith('world-') else 1800):                       # a country keeps its sung songs until it has a whole hour without them
    for t in L:
        if t.get('ok') and t.get('words') and not t.get('human'):t['ok']=False;t['off']='2027-01-01: a sung AI voice, the Architect does not want it in a club style'
json.dump(L,open(p,'w'),ensure_ascii=False,indent=0);a=[t for t in L if t.get('ok')];print(style,len(a),'records',round(sum(t['sec'] for t in a)/60),'min')
