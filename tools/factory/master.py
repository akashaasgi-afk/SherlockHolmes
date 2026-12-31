#!/usr/bin/env python3
"""The mastering desk. python3 master.py : listens to every song on air and writes radio/master.json, which the player reads.
Nothing is sung or saved again: the player turns the knobs while it plays, so no quality is lost and all is reversible.
For each song: g = level, s = sub (45 Hz), b = bass (90 Hz), m = mud (260 Hz, only down), all in dB, k = Camelot key (only if it is sure).
The aim is the middle of the song's own style, so a style keeps its own colour and no song in it is boomy, thin or louder than its neighbours.
A song that is not in the file gets the middle settings (see DESK in radio.js), so new songs work at once; run this after every batch."""
import json,glob,os,sys,subprocess,numpy as np
from multiprocessing import Pool
from scipy.signal import butter,sosfiltfilt
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import laws
T=os.path.join(H,'../../radio/t/');OUT=os.path.join(H,'../../radio/master.json');R=22050
db=lambda v:10*np.log10(max(float(v),1e-12))
def band(x,a,b):return sosfiltfilt(butter(4,[a,b],'band',fs=R,output='sos'),x)
def one(a):
    s,t=a;f=T+t['id']+'.mp3';l=laws.look(f,t['bpm'],t.get('beat0',t['beat']) or 0)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).mean(1)
    # everything is measured against the middle of the sound (500 to 2000 Hz), where the voice and the tune are
    e=[db((band(x,*q)**2).mean()) for q in((28,60),(60,120),(180,400),(500,2000))]
    return dict(id=t['id'],style=s,loud=l['loud'],key=l['key'],sub=e[0]-e[3],bass=e[1]-e[3],mud=e[2]-e[3])
if __name__=='__main__':
    L=[(os.path.basename(f)[:-5],t) for f in sorted(glob.glob(T+'*.json')) for t in json.load(open(f)) if t.get('ok')]
    with Pool(2) as p:Q=p.map(one,L)
    mid={s:{k:float(np.median([r[k] for r in Q if r['style']==s])) for k in('sub','bass','mud')} for s in{r['style'] for r in Q}};loud=float(np.median([r['loud'] for r in Q]));c=lambda v,a,b:round(float(min(b,max(a,v))),1);D={}
    for r in Q:
        m=mid[r['style']];w=r['style'].startswith('world');D[r['id']]=dict(g=c(loud-r['loud'],-3,2),s=c(.7*(m['sub']-r['sub']),-2.5,2.5),b=c(.7*(m['bass']-r['bass']),-2.5,2.5),m=-c(r['mud']-m['mud']+(.5 if w else 1.5),0,3 if w else 3.5),**({'k':r['key'][0]} if r['key'][1]>=.6 else {}))
    json.dump(D,open(OUT,'w'),separators=(',',':'));print(len(D),'songs; level',round(loud,1),'LUFS; keys sure',sum('k' in d for d in D.values()))
    for k in'gsbm':v=[d[k] for d in D.values()];print(k,'from',min(v),'to',max(v))
    print('spread of level inside the radio, before',round(float(np.std([r['loud'] for r in Q])),2),'after',round(float(np.std([r['loud']+D[r['id']]['g'] for r in Q])),2),'LU')
    for n in('sub','bass','mud'):print(n,'spread inside a style, before',round(float(np.mean([np.std([r[n] for r in Q if r['style']==s]) for s in mid])),2),'after',round(float(np.mean([np.std([r[n]+D[r['id']][{'sub':'s','bass':'b','mud':'m'}[n]] for r in Q if r['style']==s]) for s in mid])),2),'dB')
