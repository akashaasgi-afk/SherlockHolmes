#!/usr/bin/env python3
"""The drums lead, 1 January 2027, 11:05, the Architect on the drum and bass hour: "electronic beeping, no rhythm, no bass, no life. The sounds must define the whole style."
Measured that hour (above 250 Hz, share of the energy that is drums): drum and bass on air 25, the record he approved on 30 December 35; minimal 48 against 76; tech house 53 against 66. The tunes of the synthesizers stood in front of the drums, and the bass had almost nothing above 120 Hz, so a phone or a laptop played only the tunes.
This mixes the same record again from its seed: drums up, tunes down, bass with body at 120 to 500 Hz. A record is ready only when its drum share reaches GOAL.
  python3 tools/factory/rhythm.py STYLE out.wav SEED"""
import sys,os,json,fcntl,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,floor as F,nightset as N,harmony
DRUMS={'snare','hat','brk','perc','rim','tom','cow','rst','roll'};LOW={'kick','sub','rum'};BASS={'bass','box','slap','warp','reese'}
GOAL=dict(dnb=45,minimal=65,techhouse=62,breaks=55,deep=35,afro=50,progressive=32,electro=50)
# how far the drums go up and the tunes down, in dB, for each style: what leads it
MOVE=dict(dnb=(4.5,-5,3),minimal=(3,-5,2),techhouse=(3,-5,3),breaks=(3,-4,2.5),deep=(3,-3.5,2.5),afro=(4.5,-4,2),progressive=(3,-3.5,2.5),electro=(3.5,-4.5,2.5))
# one sound more for a style, from what was read: drum and bass is a rolling acoustic break, breaks a chopped one (library: Drum and bass, Breakbeat)
MORE=dict(dnb=dict(brk=3),breaks=dict(brk=2))
def share(x):
    import librosa
    from scipy.signal import butter,sosfilt
    m=librosa.resample(x[int(50*P.R):int(75*P.R)].mean(1),orig_sr=P.R,target_sr=22050);y=sosfilt(butter(4,250,'high',fs=22050,output='sos'),m);H,Q=librosa.decompose.hpss(abs(librosa.stft(y,n_fft=2048,hop_length=512)));return 100*(Q**2).sum()/((Q**2).sum()+(H**2).sum())
def make(style,seed,extra=0.):
    up,down,body=MOVE[style];old=P.master;dB=lambda v:10**(v/20)
    def m(s,bus,ducks,keys,loud=-10.5):
        b={k:v*(1 if k in LOW else dB(up+extra) if k in DRUMS else dB(body) if k in BASS else 1 if k in('fx','vox') else dB(down-extra)) for k,v in {**{k:1 for k in s.b},**bus}.items()}
        for k,v in MORE.get(style,{}).items():
            if k in b:b[k]*=dB(v)
        w=getattr(s,'want',None)
        if w is not None:s.want=[v+d for v,d in zip(w,(-.8,-.6,1.8,2.2,1.6,1.4,1.8,2,1.5))]
        with open('/tmp/rhythm.lock','w') as l:          # the desk needs 3 GB: one record at a time, so that two can be built side by side
            fcntl.flock(l,fcntl.LOCK_EX);return old(s,b,ducks,keys,loud)
    P.master=m
    try:
        with harmony.tuned():return N.make(style,seed)
    finally:P.master=old
if __name__=='__main__':
    style,out,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]);x=make(style,seed,1.5);v=share(x)
    if v<GOAL[style]:
        print('drums',round(v,1),'below',GOAL[style],'once more');x=make(style,seed,4.);v=share(x)
    sf.write(out,x,P.R);json.dump({**{k:(list(q) if isinstance(q,tuple) else q) for k,q in N.INFO.items()},'drums':round(float(v),1),**harmony.REPORT},open(out+'.json','w'),default=str);print('READY' if v>=GOAL[style] else 'WEAK',out,'drums',round(v,1))
