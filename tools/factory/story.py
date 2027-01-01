#!/usr/bin/env python3
"""How different is the last drop? python3 tools/factory/story.py FILE.wav ... (made by nightset.py, with its .json). Picture = 16 steps by 32 bands; distance = 1 minus correlation: 0 the same, 1 nothing in common. GAIA_TURN=0 before nightset.py builds the old form, to compare."""
import sys,json,numpy as np,soundfile as sf
def V(w):
    q=json.load(open(w+'.json'));x,r=sf.read(w);m=x.mean(1);st=15/q['bpm']*r;e=np.geomspace(35,9000,33)
    n=int(len(m)/st/16);S=[];f=np.fft.rfftfreq(8192,1/r);M=[(f>=c)&(f<max(d,c+r/8192)) for c,d in zip(e,e[1:])];h=np.hanning(int(st))
    for b in range(n):
        S.append([[np.log10(z[k].sum()+1e-3) for k in M] for z in [np.abs(np.fft.rfft(m[int((b*16+k)*st):int((b*16+k)*st)+int(st)]*h,8192))**2 for k in range(16)]])
    return np.array(S)
def d(a,b):
    a=a-a.mean(0);b=b-b.mean(0);return 1-np.corrcoef(a.ravel(),b.ravel())[0,1]
for w in sys.argv[1:]:
    A,b1,B,b2,D,out=json.load(open(w+'.json'))['marks'];S=V(w);p=lambda a,z:S[a:z].mean(0);bl=[p(a,min(a+7,out)) for a in range(D,out-3,8)]
    print(w.split('/')[-1],'1st>last',round(d(p(A,b1),p(D,out)),3),'2nd>last',round(d(p(B,b2),p(D,out)),3),'inside last',[round(d(x,y),3) for x,y in zip(bl,bl[1:])],'level',[round(float(10*x.mean()),1) for x in bl])
