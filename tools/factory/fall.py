#!/usr/bin/env python3
"""A deeper fall before the peak. For a finished song that keeps the same loudness all the way, so the peak does not hit.
  python3 tools/factory/fall.py song.mp3 out.wav BPM BEAT0 [depth in dB, 9]
It looks for the bar where the song already opens most (at most two places, 24 bars apart). In the 4 bars before it the bass and the drums sink away
(a low cut that rises, the loudness goes down), the last half bar is almost still, and then everything returns on the one. Nothing is added: the song keeps its
singer, its notes and its length, so its tempo and "beat" in the list stay the same.
Run check.py before and after and keep the result only when the fall is deeper and the words are still heard: it helped one song of three (30 December 2026)."""
import sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
R=44100
def run(i,o,bpm,beat,depth=9.):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',i,'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.astype(float)
    bar=240/bpm*R;N=int((x.shape[1]-beat*R)/bar);at=lambda b:int(beat*R+b*bar);rms=lambda y,a,z:20*np.log10(np.sqrt((y[:,at(a):at(z)]**2).mean())+1e-6)
    f=lambda y,k,h:sosfilt(butter(2,h,k,fs=R,output='sos'),y,axis=1)
    lo=f(x,'low',150);e=np.array([rms(x,b,b+1) for b in range(N)]);l=np.array([rms(lo,b,b+1) for b in range(N)]);top=np.percentile(e,60)
    # a good place: loud for 6 bars afterwards, not in the first 16 or the last 12 bars
    C=[b for b in range(16,N-12) if np.median(e[b:b+6])>=top-1.5]
    sc={b:np.median(e[b:b+4])-np.median(e[b-4:b])+.5*(np.median(l[b:b+4])-np.median(l[b-4:b])) for b in C};P=[]
    for b in sorted(sc,key=lambda q:-sc[q]):
        if len(P)<2 and all(abs(b-q)>=24 for q in P):P.append(b)
    y=x.copy()
    for b in sorted(P):
        a,z=at(b-4),at(b);n=z-a;t=np.linspace(0,1,n);have=np.median(e[b:b+4])-np.median(e[b-4:b]);d=max(0,depth-max(0,have))
        w=x[:,a-R//10:z];hp=[w]+[f(w,'high',h) for h in(120,260,480)];hp=[q[:,R//10:] for q in hp];p=np.minimum(t*4,2.999);k=p.astype(int);u=p-k;H=np.stack(hp);j=np.arange(n);m=H[k,:,j].T*(1-u)+H[np.minimum(k+1,3),:,j].T*u
        g=10**(-(d*np.minimum(1,t*2.5))/20);h=int(bar/2);q=np.ones(n);q[-h:]=np.linspace(1,.35,h);y[:,a:z]=m*g*q;c=96;y[:,z-c:z]=y[:,z-c:z]*np.linspace(1,0,c)+x[:,z-c:z]*np.linspace(0,1,c)
    print('peaks at bars',sorted(P),'of',N);sf.write(o,y.T,R)
if __name__=='__main__':run(sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),*map(float,sys.argv[5:6]))
