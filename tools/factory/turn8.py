#!/usr/bin/env python3
"""Something new every eight bars. The Architect, 31 December 2026: "monotonous, the rhythms do not change, the cycles must be shorter".
A song of the model keeps one drum pattern from start to end. This tool takes the four parts of the song (demucs) and turns it over at every eighth bar:
another pair of hands plays each block (congas, timbales, bongos, claps, darbuka), and the last bar of every block is a different surprise
(the bass rests, the song's own drums stutter, toms roll into the next block, everything but the singer stops for two beats). The singer is never touched.
  python3 tools/factory/steady.py fix song.wav even.wav BPM      first, so that our hands lie on the beat of the song
  python3 -m demucs -n htdemucs -d cpu -o STEMS even.wav
  python3 tools/factory/turn8.py STEMS/htdemucs/even out.wav BPM [seed] [how loud the hands are, 0.22]     then check.py and energy.py"""
import sys,os,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,redrum
R=P.R
# sixteenths of two bars; upper case = loud. (sound, side, pattern)
HANDS=[
 [('conga',-.45,'..x..xX...x..xx...x..xX..x.x..Xx'),('quinto',.45,'x.....x...x.....x..x..x...x...x.'),('shaker',.6,'xxXxxxXxxxXxxxXxxxXxxxXxxxXxxxXx')],
 [('tmh',.4,'X..x..x...X.x...X..x..x...x.xxX.'),('tmm',-.4,'....x.......x.x.....x.......x..x'),('cow',.15,'X...X.x.X...X.x.X...X.x.X..xX.x.')],
 [('bongoh',.45,'X.xxx.xxX.xxx.xxX.xxx.xxX.xxX.x.'),('bongol',-.35,'......x.......x.......x...x...x.'),('cab',-.6,'..x...x...x...x...x...x...x...x.')],
 [('clap1',-.3,'....X.......X.......X.......X..x'),('clap2',.3,'....X..x....X.......X..x....X.x.'),('tamb',.55,'x.X.x.X.x.X.x.X.x.X.x.X.x.X.x.Xx')],
 [('dar1',.35,'X.....x...X.....X..x..x...X...x.'),('dar2',-.35,'..x.x...x.....x...x.x...x...x.xx'),('clave',.1,'X..X..X...X.X...X..X..X...X.X...')]]
def one(n):
    try:return P.one(n)
    except Exception:return None
def turn(d,out,bpm,seed=1,loud=.22):
    P.rng=rng=np.random.default_rng(seed);S=redrum.stems(d);t,a0=redrum.grid(S,bpm);st=15*R/t;n=S['vocals'].shape[1];at=lambda b,k=0:int(a0+(b*16+k)*st);N=int((n-a0)/(16*st));H=np.zeros((2,n+3*R))
    alias={'shaker':'shu','cab':'cab','tamb':'tamb','clap1':'clap1'};snd={k:one(alias.get(k,k)) for h in HANDS for k,_,_ in h};snd={k:v for k,v in snd.items() if v is not None};print('hands without a sound:',[k for h in HANDS for k,_,_ in h if k not in snd])
    lv=np.array([np.sqrt((S['drums'][:,at(b):at(b+1)]**2).mean()) for b in range(N)]);on=lv>.4*np.percentile(lv,80);order=rng.permutation(len(HANDS));fills=rng.permutation(4);done=[]
    env={k:np.ones(n) for k in S};edge=int(.004*R)
    def rest(k,a,b,to=0.):
        a,b=max(0,a),min(n,b);env[k][a:b]=np.minimum(env[k][a:b],to)
    def hit(k,i,g,p):
        x=snd[k];i=int(i+rng.normal(0,.003)*R)
        if i<0:return
        m=min(x.shape[-1],H.shape[1]-i)
        if m<=0:return
        y=x if x.ndim==2 else np.stack([x,x]);H[0,i:i+m]+=y[0,:m]*g*(1-max(0,p));H[1,i:i+m]+=y[-1,:m]*g*(1+min(0,p))
    for b in range(N):
        i=b//8;q=b%8
        if not on[b]:continue
        turnbar=q==7 and i<N//8;hands=HANDS[order[i%len(HANDS)]]
        for j,(k,p,pat) in enumerate(hands):
            if k not in snd or (q<2 and j==2):continue            # the third hand comes in after two bars
            for s in range(16):
                c=pat[(b%2)*16+s]
                if c!='.' and not(turnbar and s>=8):hit(k,at(b,s),(1. if c=='X' else .55)*(.85+.3*rng.random())*(.7+.3*q/7),p)
        if turnbar:
            f=int(fills[i%4]);done.append(f)
            if f==0:rest('bass',at(b),at(b+1)-edge)               # the bass rests for one bar and lands again on the one
            if f==1:                                              # the song's own drums stutter: the last beat but one, twice as short each time
                L=int(2*st);src=S['drums'][:,at(b,8):at(b,8)+L].copy();w=np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/edge)
                for m in range(4):a=at(b,8+2*m);z=min(L,n-a);S['drums'][:,a:a+z]=(src*w)[:,:z]*(.7+.1*m)
            if f==2:                                              # toms roll into the next block
                rest('drums',at(b,12),at(b+1)-edge,.25)
                for m in range(8):
                    k=('tmh','tmh','tmm','tmm','bongoh','bongol','tmh','tmm')[m]
                    if k in snd:hit(k,at(b,8+m),1.3*(.5+.08*m),(-.4,.4)[m%2])
            if f==3:[rest(k,at(b,8),at(b+1)-edge,.0 if k!='other' else .35) for k in('drums','bass','other')]   # only the singer and an echo of the room
    g=np.ones(65)/65;x=sum(S[k]*np.stack([np.convolve(np.pad(env[k],32,'edge'),g,'valid')]*2) for k in S);H=H[:,:n];r=lambda z:np.sqrt((z**2).mean());H=P.f(H,'high',130,2);H*=loud*r(x)/(r(H)+1e-9)*1.6;H=H+P.room(H,.35)[:,:n]*.12
    y=x+H;y=y/np.percentile(abs(y),99.9)*.9;y=np.where(abs(y)>.8,np.sign(y)*(.8+.18*np.tanh((abs(y)-.8)/.18)),y);sf.write(out,y.T,R);print(os.path.basename(out),'bars',N,'turns',len(done),'kinds',done)
if __name__=='__main__':turn(sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 1,float(sys.argv[5]) if len(sys.argv)>5 else .22)
