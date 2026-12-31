#!/usr/bin/env python3
"""One even tempo for a finished song. The model sings with a tempo that wanders (174.1 in the first half, 172.4 in the second), but our drums and the two decks
of the page need one exact grid: with a wandering song they slide away from the singer.
  python3 tools/factory/steady.py measure song.mp3 BPM           how far the beat wanders, in thousandths of a second
  python3 tools/factory/steady.py fix song.wav out.wav BPM       the same song on an exact grid; prints the tempo and the wandering before and after
It follows the beat through the song and moves the sound to an even grid by playing it a little faster or slower (at most 0.8 percent,
about a seventh of a semitone). KEEP the result only when the three grid numbers are not worse (8 of 12 songs on 30 December 2026: sixteenths 0.48 to 0.91 on average, enjoyment the same); a song
whose grid is already 0.9 needs nothing. A song with our own drums already in it (produce.py, liven.py, redrum.py) must not be repaired this way. Do it BEFORE demucs, redrum.py or fall.py."""
import sys,os,subprocess,tempfile,numpy as np,soundfile as sf
R=48000
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.astype(float)
def pulse(x):
    """the hits below 2500 Hz: kick, snare, hands, bass"""
    from scipy.signal import butter,sosfilt
    m=x.mean(0);h=240;o=0
    for lo,hi in((35,140),(140,2500)):
        y=sosfilt(butter(3,(lo,hi),'band',fs=R,output='sos'),m);e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same')[::h]);d=np.diff(e).clip(0);o=o+d/(d.std()+1e-9)
    return o,(np.arange(len(o))*h+h)/R
def phase(x,bpm,win=5.):
    """for every half second: the place of the beat and of the eighth note against an even grid, each with its clearness 0 to 1"""
    o,k=pulse(x);T=np.arange(0,k[-1],.5);Z=np.zeros((2,len(T)),complex)
    for i,t in enumerate(T):
        m=slice(*np.searchsorted(k,[t-win,t+win]));g=np.exp(-.5*((k[m]-t)/(win/2.5))**2)*o[m]
        for q in(0,1):Z[q,i]=np.sum(g*np.exp(-2j*np.pi*bpm/60*(q+1)*k[m]))/(g.sum()+1e-9)
    return T,Z
def follow(x,bpm):
    """how late the beat is at every half second (s). The path may only bend slowly (at most 0.8 percent, which the ear does not notice), so it never slips by half a beat in a quiet part"""
    T,Z=phase(x,bpm);w=2*np.pi*bpm/60;c=60/bpm;G=np.arange(-.9*c,.9*c,.001);S=np.array([(Z[0]*np.exp(1j*w*g)).real+.6*(Z[1]*np.exp(2j*w*g)).real for g in G]).T;r=4;D=np.arange(-r,r+1);cost=.004*D**2
    A=S[0].copy();B=[]
    for s in S[1:]:
        P=np.stack([np.concatenate([np.full(max(0,d),-1e9),A[max(0,-d):len(A)-max(0,d)],np.full(max(0,-d),-1e9)])-k for d,k in zip(D,cost)]);j=P.argmax(0);B.append(np.arange(len(A))-D[j]);A=P.max(0)+s
    i=int(A.argmax());path=[i]
    for q in B[::-1]:i=int(q[i]);path.append(i)
    l=G[np.array(path[::-1])];n=np.hanning(11);l=np.convolve(np.pad(l,5,mode='edge'),n/n.sum(),'valid');return T,l,np.abs(Z[0])
def wander(x,bpm):
    """the best even tempo; what is left of the wandering around it, usual and largest, in ms; and SLIPS: the part of the clear moments (percent) where the beat is
    not where it should be (more than a fifth of a beat away)"""
    T,l,a=follow(x,bpm);p=np.polyfit(T,l,1,w=a+.01);b=bpm/(1+p[0]);q=l-np.polyval(p,T);_,Z=phase(x,b);z=Z[0];ok=np.abs(z)>.4*np.percentile(np.abs(z),85);m=np.angle(np.sum(z));off=np.abs(np.angle(z*np.exp(-1j*m)))/2/np.pi
    return b,float(np.sqrt(np.average(q**2,weights=a+.01))*1000),float(np.abs(q[ok]).max()*1000),float(100*np.average(off[ok]>.2,weights=np.abs(z[ok])))
def grid(x,bpm):
    """the judge, made in another way than the repair: how well the beats, eighths and sixteenths of the whole song lie on ONE even grid (1 = perfectly)"""
    m=x.mean(0);h=240;S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(m,1024)[::h]*np.hanning(1024),axis=1));o=np.diff(np.log1p(20*S),axis=0).clip(0).sum(1);o-=o.mean();k=np.arange(len(o))*h/R;r=[]
    for q in(1,2,4):Z=np.array([np.sum(o[(k>t-4)&(k<t+4)]*np.exp(-2j*np.pi*bpm*q/60*k[(k>t-4)&(k<t+4)])) for t in np.arange(4,k[-1]-4,1.)]);r.append(round(float(abs(Z.sum())/abs(Z).sum()),2))
    return r
def fix(x,bpm):
    from scipy.signal import resample_poly
    b=wander(x,bpm)[0]
    for _ in range(2):   # the second pass takes what the first one left
        T,l,a=follow(x,b);n=x.shape[1];new=np.arange(n)/R;old=new
        for _ in range(4):old=new+np.interp(old,T,l-l[0])      # the sound for an even moment comes from its late moment
        x=np.stack([np.interp(old*R*4,np.arange(n*4),resample_poly(c,4,1)) for c in x])
    return x,b
SAY='tempo %.3f wanders %.0f ms, at most %.0f ms, slipped %.0f%%'
if __name__=='__main__':
    if sys.argv[1]=='measure':
        for f in sys.argv[2:-1]:print(os.path.basename(f),SAY%wander(load(f),float(sys.argv[-1])))
    else:
        x=load(sys.argv[2]);b0=float(sys.argv[4]);print('before:',SAY%wander(x,b0),'grid',grid(x,b0));y,b=fix(x,b0);print('after: ',SAY%wander(y,b),'grid',grid(y,b));sf.write(sys.argv[3],y.T,R,subtype='FLOAT')
