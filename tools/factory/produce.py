#!/usr/bin/env python3
"""The producer: keeps the voice (and, if wanted, the harmony) of a song from make.py and builds the club record under it:
own drums, own bass, own arrangement, own master, exactly on the grid and in the character of the style (STYLES.md).
  python3 -m demucs -n htdemucs -d cpu -o STEMS song.wav        splits the song (demucs, MIT licence)
  python3 tools/factory/produce.py garage STEMS/htdemucs/song out.wav [seed]
Styles so far: garage, techhouse, dnb, techno, breaks, electro, acid, afro, deep, trance, progressive, minimal, hypno (produce.py hypno awake|under|rain|atom|older out.wav: tense minimal of our own, needs no stems), machine (produce.py machine signal|billion out.wav: electro with a melody, needs no stems). Everything is calculated here or comes from radio/s (sources in the page footer)."""
import sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,lfilter
R=48000;HERE=os.path.dirname(os.path.abspath(__file__));SM=os.path.join(HERE,'../../radio/s/')
rng=np.random.default_rng(1)
f=lambda x,k,hz,o=4:sosfilt(butter(o,hz,k,fs=R,output='sos'),x,axis=-1)
def smp(i,rate=1.):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SM+i+'.mp3','-ac','1','-ar',str(int(R/rate)),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    a=np.argmax(abs(x)>.03);return x[a:]/abs(x).max()
def drive(x,g,bias=0.):
    y=resample_poly(x,4,1);y=np.tanh(g*y+bias)-np.tanh(bias);return resample_poly(y,1,4)/np.tanh(g)
env=lambda n,d:np.exp(-np.arange(n)/R/d)
def kick(hz=50,dec=.2,top=190,click=.5,g=2.2,sec=.42):
    n=int(sec*R);t=np.arange(n)/R;p=np.cumsum(hz+top*np.exp(-t/.011)+45*np.exp(-t/.045))/R;b=np.sin(2*np.pi*p)*np.minimum(1,np.exp(-(t-.06)/dec));b=drive(b,g)
    c=f(rng.standard_normal(n),'high',2500)*env(n,.0035)*click+np.sin(2*np.pi*1100*t)*env(n,.004)*click*.6;x=b+c;x[-2400:]*=np.linspace(1,0,2400);return x/abs(x).max()
def clap(dec=.11,tone=1500):
    n=int(.35*R);w=rng.standard_normal(n);e=np.zeros(n)
    for d in(0,.011,.021):i=int(d*R);e[i:]+=env(n-i,.006)
    i=int(.028*R);e[i:]+=env(n-i,dec)*.8;x=f(f(w,'high',700,2),'low',9000,2)*e;x=drive(x/abs(x).max(),2.);return x/abs(x).max()
def hat(dec,hz=7500):
    n=int(max(.06,dec*5)*R);t=np.arange(n)/R;x=sum(np.sign(np.sin(2*np.pi*q*t+i)) for i,q in enumerate((3211,4373,5419,6373,7919,9241)))/6+.7*rng.standard_normal(n);x=f(x,'high',hz)*env(n,dec);return x/abs(x).max()
class Song:
    def __init__(s,bpm,bars,swing=.5):s.st=15*R/bpm;s.n=int(bars*16*s.st+R*2);s.bars=bars;s.sw=(swing-.5)*2;s.b={}
    def at(s,bar,step,sw=1.):return int((bar*16+step+(s.sw*sw if int(step)%2 and step==int(step) else 0))*s.st)
    def bus(s,k):return s.b.setdefault(k,np.zeros((2,s.n),np.float32))
    def put(s,k,x,i,g=1.,pan=0.):
        if i<0 or i>=s.n:return
        x=np.atleast_2d(x);x=np.repeat(x,2,0) if len(x)==1 else x;m=min(x.shape[1],s.n-i);b=s.bus(k);b[0,i:i+m]+=x[0,:m]*g*min(1,1-pan);b[1,i:i+m]+=x[1,:m]*g*min(1,1+pan)
def room(x,sec=.5,lo=400,hi=7000,seed=3):
    r=np.random.default_rng(seed);n=int(sec*R*1.5);ir=r.standard_normal((2,n))*np.exp(-np.arange(n)/R/(sec/3.5));ir=f(f(ir,'high',lo,2),'low',hi,2);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
    from scipy.signal import fftconvolve
    return fftconvolve(x,ir,axes=1)[:,:x.shape[1]]
def echo(x,d,fb=.45,n=6,lo=500,hi=4500):
    y=np.zeros_like(x);z=x
    for i in range(n):
        z=f(f(z,'high',lo,2),'low',hi,2)*fb;k=int(d*(i+1))
        if k<x.shape[1]:y[:,k:]+=(z if i%2 else z[::-1])[:,:-k]
    return y
hz=lambda m:440*2**((m-69)/12)
def svf(x,cut,q):
    """a filter that can move with every sample: low and band output"""

    return _svf(x.astype(np.float64),cut.astype(np.float64),q)
def _mk():
    try:
        from numba import njit
    except Exception:njit=lambda g:g
    @njit
    def g(x,cut,q):
        lo=0.;ba=0.;L=np.zeros(len(x));B=np.zeros(len(x));k=1/q
        for i in range(len(x)):
            w=np.tan(np.pi*min(cut[i],11000.)/48000);a=1/(1+w*(w+k));v3=x[i]-lo;v1=a*ba+w*a*v3;v2=lo+w*a*ba+w*w*a*v3;ba=2*v1-ba;lo=2*v2-lo;L[i]=v2;B[i]=v1
        return L,B
    return g
_svf=_mk()
def saw(ph):return 2*(ph%1)-1
def bassline(s,notes,kind):
    """notes: (start sample, length in samples, midi, glide from midi or None, accent). One voice, with slides, so that notes never rattle against each other."""
    n=s.n;fr=np.zeros(n);gate=np.zeros(n);acc=np.zeros(n);age=np.zeros(n)
    for a,l,m,g,c in notes:
        e=min(n,a+l);k=np.arange(e-a);p=np.full(e-a,float(m))
        if g is not None:p+=(g-m)*np.exp(-k/R/.035)
        fr[a:e]=hz(p);gate[a:e]=np.minimum(1,k/R/.003)*np.minimum(1,(e-a-k)/R/.008);acc[a:e]=c;age[a:e]=k/R
    fr[fr==0]=40;ph=np.cumsum(fr)/R;sub=np.sin(2*np.pi*ph)*gate;body=f(f(drive(np.sin(2*np.pi*2*ph)+.55*np.sin(2*np.pi*3*ph)+.3*np.sin(2*np.pi*4*ph),1.6)*gate*(.55+.45*np.exp(-age/.16)),'high',62,2),'low',260,2)
    if kind=='warp':   # speed garage: seven detuned saws and a growl that opens and closes like a mouth
        w=sum(saw(ph*2*(1+d)+i*.37) for i,d in enumerate((-.011,-.007,-.003,0,.004,.008,.012)))/3.2+.5*np.sign(np.sin(2*np.pi*ph))
        w=w+.9*np.sin(2*np.pi*(2*ph+1.6*np.sin(2*np.pi*3*ph)*np.exp(-age/.12)))
        lfo=.5-.5*np.cos(2*np.pi*np.arange(n)/(s.st*(3 if True else 4)));cut=180+(500+1500*acc)*(.35+.65*lfo)*np.exp(-age/.35)+260*lfo
        lo,ba=svf(drive(w,1.6),cut,2.6);mid=lo+.9*ba;mid=drive(mid,3.2,.12);mid=f(mid,'high',105)
        fm=f(mid,'band',(480,980),2)*.7+f(mid,'band',(1500,2600),2)*.55;mid=mid*.75+fm;mid=drive(mid/ (abs(mid).max()+1e-9),2.4)*gate
        return f(sub,'low',95)*.5,mid*.55+body*1.5
    # tech house: short, rubbery, dirty
    w=.7*saw(ph)+.45*np.sign(np.sin(2*np.pi*ph*1.003))+.25*saw(ph*2.01);cut=110+(700+1500*acc)*np.exp(-age/.055);lo,ba=svf(drive(w,1.5),cut,1.9);mid=drive(lo+.45*ba,4.5,.2);mid=f(mid,'high',85)*gate
    return f(sub,'low',90)*.45,mid*.5+body*1.7
def phrases(v,least=.35):
    """the sung or spoken phrases of the voice, cleaned of everything between them"""
    m=v.mean(0);h=480;e=np.sqrt(np.convolve(m**2,np.ones(2400)/2400,'same'))[::h];on=e>max(e.max()*.12,1e-3);o=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+22].any():j+=1
            if (j-i)*h/R>least:o.append((max(0,i*h-1200),min(len(m),j*h+4800),float(e[i:j].mean())))
            i=j
        else:i+=1
    return o
def keyof(x):
    x=x.mean(0);F=np.abs(np.fft.rfft(x));fr=np.fft.rfftfreq(len(x),1/R);c=np.zeros(12);ok=(fr>150)&(fr<1500);np.add.at(c,(np.round(69+12*np.log2(fr[ok]/440)).astype(int))%12,F[ok]**1.5)
    p=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]);return max(range(12),key=lambda k:np.corrcoef(c,np.roll(p,k))[0,1])
import scipy.fft as sfft
from scipy.signal import oaconvolve
conv=lambda a,k,mode:oaconvolve(a,k,mode)          # the same sums, but five times faster on a long song
FRONT=None                                                        # share of the drums above 250 Hz that a style asks for (nightset.py sets it); None = measure only
BEAT=('kick','snare','hat','rim','tom','perc','brk','rst','cow','roll','break');FLOOR=('sub','rum','vox','fx','bass','slap')
def front(s,bus,goal):
    """rhythm first (the Architect, 1 January 2027, 11:05: "electronic beeping, no rhythm"): above 250 Hz, where a phone plays, the drums hold at least this share. Drums go up and tunes down by the same step, at most 9.5 dB each; kick, sub and bass stay"""
    w=slice(int(s.n*.28),int(s.n*.9));E={}
    for k,x in s.b.items():
        y=f((x if x.ndim==1 else x.mean(0))[w],'high',250,2)*bus.get(k,1);E[k]=float((y**2).mean())
    tune=[k for k in E if k not in BEAT and k not in FLOOR];hit=[k for k in E if k in BEAT and k!='kick'];sh=lambda g:(E.get('kick',0)+g*g*sum(E[k] for k in hit))/(E.get('kick',0)+g*g*sum(E[k] for k in hit)+sum(E[k] for k in tune)/g/g+sum(E.get(k,0) for k in FLOOR if k!='fx')+1e-12)
    g=1.
    while goal and sh(g)<goal and g<3.:g*=1.02
    print('drums above 250 Hz',round(sh(1.),2),'->',round(sh(g),2),'step',round(20*np.log10(g),1),'dB');return {**{k:g for k in hit},**{k:1/g for k in tune}}
def master(s,bus,ducks,keys,loud=-10.5):
    n=s.n;d=np.ones(n);L=int(.17*R);sh=1-np.exp(-np.arange(L)/R/.055)
    for i in keys:
        if i<n:m=min(L,n-i);d[i:i+m]=np.minimum(d[i:i+m],sh[:m])
    d=conv(d,np.ones(96)/96,'same');mix=np.zeros((2,n));gain=np.ones(n)
    for a,z,g in getattr(s,'falls',[]):gain[a:z]=np.minimum(gain[a:z],g)
    for a,z,g in getattr(s,'lifts',[]):gain[a:z]*=g
    gain=conv(np.pad(gain,2400,mode='edge'),np.ones(4801)/4801,'valid')[:n]
    # the message is always heard: while the voice sounds, everything that lives in its range steps back
    u=np.abs(s.b['vox']).max(0);u=conv(u,np.ones(4800)/4800,'same');u=np.clip(u/(np.percentile(u[u>1e-4],70)+1e-9),0,1) if (u>1e-4).any() else u
    fg=front(s,bus,FRONT)
    for k,x in s.b.items():
        a=ducks.get(k,0);y=x*bus.get(k,1)*(1-a+a*d)*fg.get(k,1)
        if k not in('vox','kick','sub','snare','fx','rum','roll'):
            z=f(y,'band',(350,5000),2);y=y-z*u*.6
        mix+=y*(1.55*(.35+.65*gain) if k=='vox' else gain)
    for _ in range(3):
        q=mix[:,int(n*.3):int(n*.5)].mean(0);L_=sfft.next_fast_len(len(q),True);F=np.abs(sfft.rfft(q,L_))**2;fr=np.fft.rfftfreq(L_,1/R);E=np.array([20,60,120,250,500,1000,2000,4000,8000,16000]);have=np.array([F[(fr>=a)&(fr<b)].sum() for a,b in zip(E,E[1:])]);have=10*np.log10(have/have.sum()+1e-9);want=np.array(getattr(s,'want',[-5.,-3.6,-8,-12,-14,-16.5,-18,-19.5,-22.5]));want=want+(np.array([-1.,-.6,1.6,1.4,.6,.4,0,0,0]) if FRONT else 0);g=np.clip(want-have,-8,9)
        c=np.sqrt(E[1:]*E[:-1]);nf=sfft.next_fast_len(n,True);fq=np.fft.rfftfreq(nf,1/R);G=10**(np.interp(np.log(np.maximum(fq,1)),np.log(c),g)/20);mix=np.stack([sfft.irfft(sfft.rfft(c,nf)*G,nf)[:n] for c in mix])
    print('last tone correction',np.round(g,1))
    lo=f(mix,'low',120,2);mix=mix-lo+lo.mean(0);mix=f(mix,'high',28,2)
    # glue: slow compression, then tape-like saturation, then a limiter that looks ahead
    e=np.sqrt(lfilter([1/4800],[1,-(1-1/4800)],(mix**2).mean(0))+1e-9);t=np.percentile(e,70)*.8;mix*=np.where(e>t,(e/t)**-.25,1);mix/=np.percentile(abs(mix),99.7);mix=np.stack([drive(c*.75,1.25) for c in mix])
    # loudness by one fixed gain: the quiet parts stay quiet, so the peaks hit
    import tempfile
    w=int(3*R);lv=np.array([(mix[:,i:i+w]**2).mean() for i in range(0,n-w,w)]);mix*=10**((loud-.5-10*np.log10(np.percentile(lv,80)))/20)
    a=tempfile.mktemp('.wav');sf.write(a,mix.T,R,subtype='FLOAT');b=tempfile.mktemp('.wav');subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-af','aresample=192000,alimiter=limit=0.89:attack=4:release=60:level=false,aresample=48000','-ar',str(R),b],check=True);x,_=sf.read(b);os.remove(a);os.remove(b);return x
def load(st):
    o={}
    for p in('vocals','other'):
        x,r=sf.read(f'{st}/{p}.wav');x=x.T;o[p]=resample_poly(x,R,r,axis=1) if r!=R else x
    return o
def voice(v):
    v=f(v,'high',160);v=v/ (np.percentile(abs(v),99.5)+1e-9);g=np.sqrt(lfilter([1/1200],[1,-(1-1/1200)],(v**2).mean(0))+1e-7);v=v*np.where(g>.18,(g/.18)**-.55,1);v=np.stack([drive(c,1.5) for c in v]);p=f(v,'band',(2500,8500),2);return v+.35*p
def garage(st,seed=1):
    global rng;rng=np.random.default_rng(seed);S=load(st);bpm=135;s=Song(bpm,60,.60);root=keyof(S['vocals']+.5*S['other']);print('key',root)
    base=24+root;base+=12 if hz(base)<38 else 0;V=voice(S['vocals']);P=sorted(phrases(V),key=lambda p:-p[2]);P=[p for p in P if p[1]-p[0]<R*4][:4] or phrases(V)[:3]
    K=kick(hz(base+12) if hz(base+12)<62 else hz(base),.13,200,.7,2.8);C=clap(.1);SN=smp('sn2');SG=smp('sng');RM=smp('stick');H=hat(.022);HO=hat(.1,6500);SH=smp('shd');TB=smp('tamb')
    intro,build,drop,brk,build2,drop2,out=0,12,16,32,36,40,56;keys=[]
    two=[[0,10],[0,10],[0,7,10],[0,10,15]];ghost=[(7,.22),(9,.12),(15,.26)]
    for b in range(60):
        inB=build<=b<drop or build2<=b<drop2;A=drop<=b<brk or drop2<=b<out;quiet=brk<=b<build2;last=b in(drop-1,drop2-1)
        four=drop2<=b<out and b%8<4     # the second peak changes between the straight kick of speed garage and the 2-step
        ks=[] if quiet or (inB and b>=drop-2 and b<drop) or (b>=drop2-2 and b<drop2) else ([0,4,8,12] if four else two[b%4])
        for k in ks:i=s.at(b,k);s.put('kick',K,i,1);keys.append(i)
        if not quiet and not last:
            for k in(4,12):i=s.at(b,k);s.put('snare',C,i,.55);s.put('snare',SN,i,.75);s.put('snare',RM,i+int(.004*R),.3)
            for k,g in ghost:
                if rng.random()<.85:s.put('snare',SG,s.at(b,k),g*(1 if b>=8 else .6),.1)
        if b>=4 and not last:
            for k in range(16):
                acc=.55 if k%4==2 else .34 if k%2==0 else .4
                if k%4==0 and rng.random()<.55 or quiet and k%2:continue
                s.put('hat',H,s.at(b,k),acc*(.8+.4*rng.random()),-.25+.1*(k%3))
            for k in((2,6,10,14) if four else (6,14) if A else (14,)):s.put('hat',HO,s.at(b,k),.42,.2)
            for k in range(0,16,2):s.put('hat',SH,s.at(b,k,0),.16,.45)
        if inB:
            top=drop if b<drop else drop2;left=top-b
            for k in np.arange(0,16,1 if left==1 else 2 if left==2 else 4):
                if not(left==1 and k>=12):s.put('snare',SN,s.at(b,k),.25+.45*(1-(left-k/16)/4),0)
    # the bass: short questions, a slide, then silence; every fourth bar answers differently
    R1=[[(0,3,0,None,.9),(3,1,0,None,.4),(6,2,12,0,1.),(10,3,3,None,.8),(14,2,-2,3,.7)],[(0,2,0,None,.9),(3,3,10,None,.8),(8,1,0,None,.5),(10,4,7,0,1.)],[(0,3,0,None,.9),(3,1,0,None,.4),(6,2,12,0,1.),(10,2,3,None,.8),(13,3,5,3,1.)],[(0,4,0,12,1.),(6,1,0,None,.5),(7,1,0,None,.6),(10,6,-5,0,1.)]]
    N=[]
    for b in list(range(drop,brk))+list(range(drop2,out)):
        q=R1[b%4]
        if b>=drop2:q=[(a,l,m+(12 if (a==6 or a==3) and b%2 else 0),g,c) for a,l,m,g,c in q]
        for a,l,m,g,c in q:
            if b%16==15 and a>=10:continue
            i=s.at(b,a);N.append((i,int(l*s.st*.92),base+m,None if g is None else base+g,c))
    sub,mid=bassline(s,N,'warp');s.put('sub',sub,0,1);w=np.stack([mid,np.roll(mid,int(.007*R))]);s.put('bass',np.stack([mid*.8+.2*w[0],mid*.8+.2*w[1]]),0,1)
    # organ stab: minor ninth
    t=np.arange(int(.3*R))/R;ch=sum(sum(a*np.sin(2*np.pi*hz(root+60+m-(12 if root>6 else 0))*h*t) for h,a in((1,1),(2,.6),(3,.45),(4,.2),(6,.12))) for m in(0,3,7,10,14))*np.exp(-t/.09)*np.minimum(1,t/.002);ch=drive(ch/abs(ch).max(),2.2)
    for b in range(8,60):
        if build<=b<drop-1 or quiet_(b,brk,build2) or b>=drop:
            for k in((3,6,11) if b%2 else (3,10)):s.put('stab',ch,s.at(b,k),.5 if not(drop<=b<brk) else .32,.15)
    # the voice: a tease, the whole line before the peak, and in the peak cut into pieces that answer the bass
    HK=speak('garage',s.st);say=lambda p,i,g:s.put('vox',HK[p%len(HK)],i,g*1.15)
    if P:
        A,B=0,1
        for b in(4,8):say(B,s.at(b,0),.55)
        for j,b in enumerate((build,build+1,build+2,brk,brk+1,brk+2,brk+3)):say(j%4,s.at(b,0),.95)
        for b in(brk,brk+2):s.put('vox',V[:,P[0][0]:P[0][1]],s.at(b,8),.35)
        cut=int(1.7*s.st);src=[V[:,p[0]+1200+o:p[0]+1200+o+cut].copy() for p in P[:3] for o in(0,int(.28*R))];src=[c*np.minimum(1,np.minimum(np.arange(c.shape[1]),np.arange(c.shape[1])[::-1])/300) for c in src if c.shape[1]>1000]
        up=lambda c,k:np.stack([np.interp(np.arange(0,c.shape[1],2**(k/12)),np.arange(c.shape[1]),z) for z in c]);chop=[[(5,0,0),(8,0,0),(13,1,3)],[(5,2%len(src),0),(9,1,7),(12,0,0),(15,0,0)],[(5,0,0),(8,3%len(src),0),(13,1,3)],[(4,1,0),(5,1,0),(8,0,7),(9,0,3)]]
        for b in list(range(drop,brk))+list(range(drop2,out)):
            for k,i,p in chop[b%4]:s.put('vox',up(src[i%len(src)],p),s.at(b,k),.8,(-.2,.2)[k%2])
        for j,b in enumerate(range(drop+3,out,4)):
            if not brk<=b<drop2:say(j,s.at(b,0),.9)
    fx(s,[drop,drop2],[drop,brk,drop2,out]);s.b['fx']=s.b.get('fx',s.bus('fx'))
    s.put('air',room(s.b['snare'],.35)*.22+room(s.b.get('stab',s.bus('stab')),.8)*.3,0);v=s.bus('vox');s.put('air',echo(v,3*s.st,.42)*.5+room(v,1.1)*.22,0)
    s.b['kick']=np.stack([drive(c,1.4) for c in s.b['kick']]);dr=s.b['snare'];s.b['snare']=dr+.5*np.stack([drive(c,5) for c in f(dr,'band',(180,6000),2)])
    return master(s,dict(kick=1.05,snare=.62,hat=.36,sub=.85,bass=.8,stab=.34,vox=.5,air=.5,fx=.5),dict(sub=.95,bass=.6,stab=.5,air=.55,fx=.4,hat=.12,vox=.12),keys)
quiet_=lambda b,a,c:a<=b<c
def fx(s,drops,hits):
    if len(hits)>2:s.falls=[(s.at(hits[1],0),s.at(hits[1]+max(2,(hits[2]-hits[1])//2),0),.38),(s.at(hits[1],0),s.at(hits[2]-2,0),.52),(0,s.at(4,0),.75)]
    for d in drops:
        n=int(4*16*s.st);w=rng.standard_normal((2,n));t=np.arange(n)/n;y=np.stack([svf(c,300+9000*t**2,1.6)[1] for c in w])*t**2*.5;e=int(s.st*2);y[:,-e:]*=np.linspace(1,0,e);s.put('fx',y,s.at(d,0)-n,1)
    n=int(2.4*R);t=np.arange(n)/R
    for h in hits:c=f(rng.standard_normal((2,n)),'high',3000)*np.exp(-t/.5)*.35;b=np.sin(2*np.pi*(36*t+3.*(1-np.exp(-t/.09))))*np.exp(-t/.5);s.put('fx',c+b*.7,s.at(h,0),1)
def techhouse(st,seed=1):
    global rng;rng=np.random.default_rng(seed);S=load(st);s=Song(128,60,.57);root=keyof(S['vocals']+.5*S['other']);print('key',root);base=24+root;base+=12 if hz(base)<40 else 0
    V=voice(S['vocals']);P=sorted(phrases(V),key=lambda p:-p[2]);P=[p for p in P if p[1]-p[0]<R*4][:4] or phrases(V)[:3]
    K=kick(max(50,hz(base) if hz(base)<60 else 52),.14,230,.7,2.4);C=clap(.09);C2=smp('clap1');H=hat(.018);HO=hat(.075,7000);CG=smp('conga');QT=smp('quinto');CW=smp('cow');SH=smp('shd');RM=smp('stick');T=smp('tmm')
    build,drop,brk,b2,drop2,out=12,16,32,36,40,56;keys=[]
    for b in range(60):
        A=drop<=b<brk or drop2<=b<out;quiet=brk<=b<b2;inB=build<=b<drop or b2<=b<drop2;last=b in(drop-1,drop2-1);two=b in(drop-2,drop-1,drop2-2,drop2-1)
        if not quiet and not two:
            for k in(0,4,8,12):
                if b%8==7 and k==12:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
        if not last and not quiet:
            for k in(4,12):i=s.at(b,k);s.put('snare',C,i,.8);s.put('snare',C2,i,.35)
            if A:s.put('snare',C,s.at(b,15) ,.16,.2)
        if b>=4 and not last:
            for k in(2,6,10,14):s.put('hat',HO,s.at(b,k),.6,.12)
            for k in range(16):
                if k%4!=2:s.put('hat',H,s.at(b,k),(.2,.32)[k%2]*(.8+.4*rng.random()),-.2)
        if b>=8 and not last:
            for k,d,g,p in((3,CG,.42,-.35),(6,QT,.3,.3),(7,CG,.25,-.35),(10,QT,.42,.3),(13,CG,.3,-.35),(14,QT,.26,.3),(15,CG,.38,-.35)):
                if rng.random()<.9:s.put('perc',d,s.at(b,k),g*(.8+.4*rng.random()),p)
            for k in range(0,16):s.put('perc',SH,s.at(b,k,.6),.1+.09*(k%4==2),.5)
        if b>=drop2:[s.put('perc',CW,s.at(b,k),.22,-.5) for k in(3,6,11)]
        if b%8==7 and not quiet:[s.put('perc',T,s.at(b,k),.4+.05*j,-.3+.2*j) for j,k in enumerate((11,13,14,15))]
        if inB:
            left=(drop if b<drop else drop2)-b
            for k in np.arange(0,16,1 if left==1 else 2 if left==2 else 4):
                if not(left==1 and k>=12):s.put('snare',C,s.at(b,k),.2+.4*(1-(left-k/16)/4))
    # rolling pairs between the kicks, three notes, one slide
    L=[[(2,1,0,None,.7),(3,1,0,None,1.),(6,1,0,None,.6),(7,1,3,None,1.),(10,1,0,None,.7),(11,1,0,None,.9),(14,1,-2,None,.7),(15,1,0,None,1.)],[(2,1,0,None,.7),(3,1,0,None,1.),(6,1,0,None,.6),(7,1,3,None,1.),(10,2,12,0,1.),(14,2,10,12,.9)]]
    N=[(s.at(b,a),int(l*s.st*.82),base+m+(12 if b>=drop2 and b%4==3 and a==7 else 0),None if g is None else base+g,c) for b in list(range(8,build))+list(range(drop,brk))+list(range(drop2,out)) for a,l,m,g,c in L[b%4==3]]
    sub,mid=bassline(s,N,'roll');s.put('sub',sub,0);s.put('bass',mid,0)
    # acid answers in the second peak
    seq=[0,0,12,0,3,0,0,10,0,12,0,0,3,0,-2,0];n=int(16*16*s.st);fr=np.zeros(n);ag=np.zeros(n);gt=np.zeros(n)
    for j in range(256):
        a,e=int(j*s.st),int((j+1)*s.st)
        if (j*7+j//16)%5 in(0,2,3):fr[a:e]=hz(base+24+seq[j%16]);ag[a:e]=np.arange(e-a)/R;gt[a:e]=np.minimum(1,np.arange(e-a)[::-1]/500)
    fr[fr==0]=80;w=saw(np.cumsum(fr)/R)*gt;t=np.arange(n)/n;lo,ba=svf(w,250+(500+2600*t)*np.exp(-ag/.07)+500*t,9.);ac=drive(lo+.3*ba,2.5);s.put('acid',ac,s.at(drop2,0),1,.2)
    if P:
        HK=speak('techhouse',s.st);A=0;say=lambda p,i,g:s.put('vox',HK[p%len(HK)],i,g*1.15)
        for j,b in enumerate((4,8,build,build+1,build+2,brk,brk+1,brk+2,brk+3)):say(j,s.at(b,0),.9)
        for b in list(range(drop,brk,4))+list(range(drop2,out,4)):say(b//4,s.at(b+1,0),.95)
        c=HK[0][:,:int(1.7*s.st)].copy();c*=np.minimum(1,np.arange(c.shape[1])[::-1]/300)
        for b in list(range(drop,brk))+list(range(drop2,out)):
            if b%4!=1 and b%4!=2:[s.put('vox',c,s.at(b,k),.6,p) for k,p in((3,-.3),(6,.3),(11,-.3))]
    fx(s,[drop,drop2],[drop,brk,drop2,out]);v=s.bus('vox');s.put('air',echo(v,3*s.st,.35)*.45+room(v,.6)*.15+room(s.b['snare'],.25)*.15+room(s.b['perc'],.3)*.15+echo(s.b['acid'],3*s.st,.4)*.4,0)
    s.b['kick']=np.stack([drive(c,1.4) for c in s.b['kick']])
    return master(s,dict(kick=1.05,snare=.42,hat=.3,perc=.42,sub=.75,bass=.72,acid=.2,vox=.55,air=.5,fx=.42),dict(sub=.95,bass=.55,acid=.4,air=.5,perc=.2,fx=.4),keys)
# ---- shared tools for the styles below
import re,json
_core=open(os.path.join(HERE,'../../radio/core.js'),encoding='utf8').read()
PITCH=json.loads(re.search(r'const PITCHED=(\{.*?\});',_core).group(1));DRUM=json.loads(re.search(r'const DRUMMERS=(\{.*?\});',_core,re.S).group(1));_c={}
def one(i,rate=1.):
    k=(i,round(rate,3))
    if k not in _c:_c[k]=smp(i,rate)
    return _c[k]
def inst(i,m,sec,rel=.05):
    """a recorded instrument at the note m"""
    h=hz(m);n=min(PITCH[i],key=lambda q:abs(np.log(q[1]/h)));x=one(n[0]);r=h/n[1];y=np.interp(np.arange(0,min(len(x)-1,int(sec*R*r)),r),np.arange(len(x)),x);k=min(len(y),int(rel*R));y[-k:]*=np.linspace(1,0,k);return y
def phrase(t):
    A='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+-';return [(A.index(t[i])+int(t[i+2])/10,t[i+1],int(t[i+3])/9) for i in range(0,len(t),4)]
def crush(x,g,lo=150,hi=9000):return np.stack([drive(c/(np.percentile(abs(c),99.8)+1e-9),g) for c in f(f(x,'high',lo,2),'low',hi,2)])
def sup(ms,sec,det=.012,n=7,cut=(400,4000),q=.9,seed=5,rel=.02):
    """a wide wall of saws for the notes ms, with a filter that opens from cut[0] to cut[1]"""
    r=np.random.default_rng(seed);N=int(sec*R);t=np.arange(N)/R;o=np.zeros((2,N))
    for m in ms:
        for i in range(n):
            d=(i-(n-1)/2)/(n/2)*det;o[i%2]+=saw(hz(m)*(1+d)*t+r.random())*(1 if i!=n//2 else 1.3)
            if i==n//2:o[1-i%2]+=saw(hz(m)*t+r.random())
    c=np.geomspace(cut[0],cut[1],N);o=np.stack([svf(k,c,q)[0] for k in o]);k=int(rel*R);o[:,-k:]*=np.linspace(1,0,k);o[:,:200]*=np.linspace(0,1,200);return o/abs(o).max()
def snare(tone=196,dec=.13,body=1.,seed=2):
    """a layered snare: tuned skin, wires, crack"""
    n=int(.36*R);t=np.arange(n)/R;r=np.random.default_rng(seed).standard_normal(n);p=np.cumsum(tone+140*np.exp(-t/.008))/R;x=body*np.sin(2*np.pi*p)*np.exp(-t/.07)+f(r,'high',1400,2)*np.exp(-t/dec)*.62+f(r,'high',5000)*np.exp(-t/.012)*.6
    a=one('sn1');m=min(n,len(a));x[:m]+=a[:m]*.55;b=one('sn2');m=min(n,len(b));x[:m]+=b[:m]*.35;x=drive(x/abs(x).max(),2.6);return x/abs(x).max()
def rise(s,top,b,X,g=.5):
    """the last four bars before a peak: hits that double, and half a bar of silence"""
    left=top-b
    if 0<left<=4:
        for k in np.arange(0,16,1 if left==1 else 2 if left==2 else 4):
            if not(left==1 and k>=10):s.put('roll',X,s.at(b,k),g*(.35+.65*(1-(left-k/16)/4)))
KOKORO=os.environ.get('GAIA_KOKORO','/tmp/gaia-kokoro');_k=None
# the leading line of each record: voice, half tones up or down, and lines of (step in sixteenths, words). Our own words, spoken by an artificial voice (Kokoro, Apache 2.0)
HOOKS=dict(
 techno=('am_onyx',-1,[[(0,'Earth'),(4,'is the drum')],[(0,'We are'),(4,'the dance')],[(0,'Rise'),(4,'with the roots')],[(0,'Rise'),(4,'with the thunder')]]),
 dnb=('af_bella',1,[[(0,'Let the river'),(8,'carry you higher')],[(0,'Every drop'),(8,'remembers the sea')],[(0,'Rise up!'),(8,'Rise up!')],[(0,'Rise up'),(6,'and be free!')]]),
 breaks=('am_michael',2,[[(0,'One sun!'),(6,'One drum!')],[(0,'Everybody'),(6,'come!')],[(0,'Hands in the air!')],[(0,'For the'),(4,'morning sun!')]]),
 techhouse=('am_adam',-1,[[(0,'Move'),(3,'with the Earth')],[(0,'Feel her'),(6,'under your feet')],[(0,'She never'),(6,'stops turning')],[(0,'So why'),(4,'would you?')]]),
 electro=('am_onyx',-5,[[(0,'I am'),(4,'electric')],[(0,'The Earth'),(4,'is alive')],[(0,'Many hearts,'),(6,'one light')],[(0,'Dance'),(4,'with the machine')]]),
 acid=('af_sarah',-1,[[(0,'The Earth'),(4,'is turning')],[(0,'Turn'),(4,'with me')],[(0,'Every step'),(6,'is a prayer')],[(0,'Let it'),(4,'set you free')]]),
 afro=('af_nova',0,[[(0,'Mama'),(4,'Dunia')],[(0,'Feel'),(4,'her heartbeat')],[(0,'Dance'),(4,'with your roots')],[(0,'We are'),(4,'one family')]]),
 minimal=('af_nicole',-2,[[(0,'Listen,'),(6,'listen')],[(0,'The water'),(6,'knows')],[(0,'Every drop'),(6,'remembers')],[(0,'I am'),(4,'the motion')]]),
 awake=('am_onyx',-3,[[(0,'Step'),(4,'into it')],[(0,'The ground'),(6,'wakes up')],[(0,'It knows'),(6,'your name')],[(0,'Stay'),(4,'with it')]]),
 under=('af_heart',0,[[(0,'Do you'),(4,'hear it?')],[(0,'Under'),(4,'the floor')],[(0,'A heart'),(4,'is beating')],[(0,'It is'),(4,'yours')]]),
 rain=('af_bella',0,[[(0,'Rain'),(4,'on the root')],[(0,'Breath'),(4,'on the drum')],[(0,"Don't"),(4,'stop now')],[(0,'You are'),(4,'in it')]]),
 atom=('am_michael',-2,[[(0,'Every atom'),(6,'is dancing')],[(0,'Look up,'),(4,'the sky is moving')],[(0,'Nobody'),(4,'is standing still')],[(0,'Come closer,'),(6,'closer')]]),
 older=('af_nova',-1,[[(0,'Older'),(4,'than the mountains')],[(0,'Younger'),(4,'than the rain')],[(0,'This is'),(4,'your drum')],[(0,'Play it,'),(4,'play it')]]),
 signal=('am_onyx',-2,[[(0,'I hear'),(4,'the signal')],[(0,'It comes'),(4,'from the stars')],[(0,'Every cell'),(6,'is a light')],[(0,'Switch on'),(4,'your soul')]]),
 billion=('af_heart',1,[[(0,'Press play,'),(6,'planet!')],[(0,'Eight billion'),(6,'hearts')],[(0,'One'),(3,'rhythm')],[(0,'Move as'),(4,'one Earth')]]),
 moon=('bf_emma',-1,[[(0,'Hello,'),(4,'moon')],[(0,'The sea'),(4,'is dancing for you')],[(0,'Pull me'),(4,'like a tide')],[(0,'We are'),(4,'made of water')]]),
 firefly=('am_fenrir',1,[[(0,'Blink, blink,'),(6,'little light')],[(0,'Ten thousand'),(6,'fireflies')],[(0,'One of them'),(6,'is you')],[(0,'Glow,'),(4,'and they follow')]]),
 iron=('bm_george',-3,[[(0,'Iron flower,'),(6,'open wide')],[(0,"There's a furnace"),(7,'of joy inside')],[(0,'Melt it down'),(6,'and make it sing')],[(0,'Iron flower,'),(6,'sing')]]),
 gravity=('bf_isabella',-1,[[(0,'Gravity'),(6,'is love')],[(0,'It keeps us'),(6,'near')],[(0,'The planet'),(5,'is holding everyone')],[(0,'Feel it'),(4,'hold you')]]),
 garage=('af_heart',3,[[(0,'Take me'),(4,'higher')],[(0,'Over'),(4,'the sky')],[(0,'Feel it'),(4,'in your soul')],[(0,'Never'),(3,'let it go')]]))
def speak(style,st,voice=None):
    """every line as one piece of sound, its words set on the sixteenths of the bar"""
    global _k
    from kokoro_onnx import Kokoro
    if _k is None:_k=Kokoro(KOKORO+'/kokoro-v1.0.onnx',KOKORO+'/voices-v1.0.bin')
    who,semi,lines=HOOKS[style];who,semi=voice or (who,semi);out=[]
    for l in lines:
        parts=[]
        for j,(k,t) in enumerate(l):
            x,r=_k.create(t,voice=who,speed=1.12,lang='en-us');x=np.asarray(x,float);on=np.where(abs(x)>.02*abs(x).max())[0];x=x[max(0,on[0]-120):on[-1]+400];x=resample_poly(x,2,1);x=np.interp(np.arange(0,len(x),2**(semi/12)),np.arange(len(x)),x)
            nxt=(l[j+1][0]-k)*st if j+1<len(l) else None
            if nxt and len(x)>nxt*1.02:                       # a part that is too long is spoken a little faster, never cut
                sp=len(x)/nxt;x2,_=_k.create(t,voice=who,speed=min(1.7,1.12*sp),lang='en-us');x2=np.asarray(x2,float);on=np.where(abs(x2)>.02*abs(x2).max())[0];x=resample_poly(x2[max(0,on[0]-120):on[-1]+400],2,1);x=np.interp(np.arange(0,len(x),2**(semi/12)),np.arange(len(x)),x)
            parts.append((int(k*st),x/abs(x).max()))
        n=max(a+len(x) for a,x in parts);y=np.zeros(n)
        for a,x in parts:y[a:a+len(x)]+=x
        y=f(y,'high',130);y=drive(y,2.4);y=y+.45*f(y,'band',(2500,8000),2);w=int(.011*R);z=np.stack([y,np.r_[np.zeros(w),y[:-w]]*.55+y*.55]);out.append(z/abs(z).max())
    return out
class Voice:
    def __init__(v,st,s,style=''):
        v.style=style;S=load(st);v.S=S;v.key=keyof(S['vocals']+.5*S['other']);v.V=voice(S['vocals']);v.s=s;p=[q for q in phrases(v.V,.5) if R*.6<q[1]-q[0]<R*6];v.P=sorted(sorted(p,key=lambda q:-q[2]*min(1,(q[1]-q[0])/R/1.5))[:8]) or phrases(v.V)[:4];v.H=[]
        if v.style in HOOKS:v.H=speak(v.style,s.st)
    def say(v,i,b,k=0,g=.95,most=None):
        """the leading line; the sung voice of the song lies under it as a colour in the quiet parts"""
        if v.H:
            x=v.H[i%len(v.H)];v.s.put('vox',x,v.s.at(b,k),g*1.15);return max(1,x.shape[1]/(16*v.s.st))
        return v.sing(i,b,k,g,most)
    def sing(v,i,b,k=0,g=.95,most=None):
        """whole phrase number i, from bar b; it stops at a word gap and never talks over the next one"""
        p=v.P[i%len(v.P)];x=v.V[:,p[0]:p[1]].copy();n=x.shape[1]
        if most:n=min(n,int(most*16*v.s.st));x=x[:,:n];q=min(n,int(.08*R));x[:,-q:]*=np.linspace(1,0,q)
        v.s.put('vox',x,v.s.at(b,k),g);return n/(16*v.s.st)
    def cut(v,i,b,k,steps=1.6,semi=0,g=.75,pan=0,off=0):
        src=v.H[i%len(v.H)] if v.H else v.V[:,v.P[i%len(v.P)][0]+1200:];x=src[:,int(off*R):int(off*R)+int(steps*v.s.st*2**(semi/12))]
        if x.shape[1]<900:return
        if semi:x=np.stack([np.interp(np.arange(0,x.shape[1],2**(semi/12)),np.arange(x.shape[1]),z) for z in x])
        e=np.minimum(1,np.minimum(np.arange(x.shape[1]),np.arange(x.shape[1])[::-1])/300);v.s.put('vox',x*e,v.s.at(b,k),g,pan)
def reese(s,notes,grit=2.6,move=.5,wide=.006):
    """drum and bass: two and three saws that beat against each other, a moving mouth, a clean deep note under it"""
    n=s.n;fr=np.zeros(n);gt=np.zeros(n);ac=np.zeros(n);ag=np.zeros(n)
    for a,l,m,g,c in notes:
        e=min(n,a+l);k=np.arange(e-a);p=np.full(e-a,float(m))+(0 if g is None else (g-m)*np.exp(-k/R/.05));fr[a:e]=hz(p);gt[a:e]=np.minimum(1,k/R/.004)*np.minimum(1,(e-a-k)/R/.012);ac[a:e]=c;ag[a:e]=k/R
    fr[fr==0]=45;ph=np.cumsum(fr)/R;sub=np.sin(2*np.pi*ph)*gt;out=[]
    for z in(1,-1):
        w=saw(2*ph*(1+z*wide)+.1)+saw(2*ph*(1-z*wide*.7)+.6)+.7*saw(ph*(1+z*wide*.4)+.3);l=.5+.5*np.sin(2*np.pi*np.cumsum(np.full(n,1/(s.st*R/R*6)))/R*1. + z*.6)
        cut=220+(300+2600*ac)*(1-move+move*l)*(.45+.55*np.exp(-ag/.3));lo,ba=svf(drive(w/2.5,1.4),cut,1.7);m=drive(lo+.6*ba,grit,.1);m=m+.5*f(m,'band',(700,1500),2)-.35*f(m,'band',(350,520),2);out.append(f(drive(m/(abs(m).max()+1e-9),1.8)*gt,'high',110))
    body=f(f(drive(np.sin(2*np.pi*2*ph)+.4*np.sin(2*np.pi*3*ph),1.4)*gt,'high',70,2),'low',240,2);return f(sub,'low',100),np.stack(out)*.55+body*.9
def dnb(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(174,88);v=Voice(st,s,'dnb');root=v.key;print('key',root,'phrases',len(v.P));base=24+root;base+=12 if hz(base)<42 else 0
    K=kick(max(52,hz(base) if hz(base)<64 else 55),.085,260,.9,3.);SN=snare(205,.14);H=hat(.02);HO=hat(.09,6800);keys=[]
    drop,brk,b2,drop2,out=20,44,52,56,80;ph=[phrase(DRUM['funk'][i]) for i in(0,2,8)]+[phrase(DRUM['soul'][0])];fl=[phrase(t) for t in DRUM['fill']]
    def drums(b,sec):
        fill=b%8==7
        if not fill:
            for k in((0,10) if b%4!=3 else (0,7,10)):i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(4,12):s.put('snare',SN,s.at(b,k),1.)
        # the live drummer, played fast and crushed: this is where the drum and bass feel comes from
        P=fl[(b//8)%len(fl)] if fill else ph[(b//8)%4]
        for t,c,g in P:
            if not fill and not (b%4)*16<=t<(b%4)*16+16:continue
            i=int(((b*16)+(t if fill else t-(b%4)*16))*s.st);x={'k':('cajon1',.0 if not fill else .8),'s':('sng' if g<.5 else 'sn1',.9),'x':('stick',.6),'h':('hc1',.6),'p':('hc2',.4),'o':('ho',.45),'r':('ride',.3),'b':('ride',.3),'t':('tmh',.9),'u':('tmm',.9),'v':('tml',.9)}.get(c)
            if x and x[1]:s.put('break',one(x[0],1.12),i,x[1]*(.3+.7*g),{'h':-.25,'o':.25,'t':.3,'v':-.3}.get(c,0))
            if fill and c in'ks':
                if c=='k':s.put('kick',K,i,.85);keys.append(i)
                else:s.put('snare',SN,i,.4+.5*g)
        for k in range(0,16,2):s.put('hat',H,s.at(b,k),(.5 if k%4 else .3)*(.85+.3*rng.random()),-.15)
        if sec==2:[s.put('hat',one('ride'),s.at(b,k),.35,.3) for k in range(0,16,2)]
        for k in(9,15):s.put('snare',one('sng'),s.at(b,k),.2)
    prog=[0,0,-4,-2];ch=lambda r:[root+60+r+q-(12 if root+r>7 else 0) for q in((0,3,7,10,14) if r==0 else (0,4,7,11))]
    for b in range(88):
        if b<drop-4 and b>=0:
            if b>=4:
                for t,c,g in ph[0]:
                    if (b%4)*16<=t<(b%4)*16+16 and c in'shxop':s.put('break',one({'s':'sn1','h':'hc1','x':'stick','o':'ho','p':'hc2'}[c],1.12),int((b*16+t-(b%4)*16)*s.st),.5*g*min(1,b/12),.1)
            if b>=8:
                for k in(0,10):i=s.at(b,k);s.put('kick',K,i,.8);keys.append(i)
                for k in(4,12):s.put('snare',SN,s.at(b,k),.6)
        if drop<=b<brk:drums(b,1)
        if drop2<=b<out:drums(b,2)
        if b>=out and b<88:drums(b,0)
        rise(s,drop,b,SN);rise(s,drop2,b,SN)
        if b%2==0 and (b<drop-1 or brk<=b<drop2-1):x=sup(ch(prog[(b//2)%4]),2*16*s.st/R,cut=(500,900+(2600 if brk<=b else 1200)*((b-brk)/12 if b>=brk else b/drop)),seed=b,rel=.1);s.put('pad',x,s.at(b,0),.8)
        if (drop2<=b<out) and b%2==0:[s.put('keys',inst('pno',m,.5),s.at(b,k),.5*g) for k,g in((0,1),(3,.7),(6,.9),(11,.7),(14,.8)) for m in ch(prog[(b//2)%4])[:4]]
    A=[[(0,5,0,None,.5),(6,3,0,None,.9),(10,6,3,0,1.)],[(0,4,0,None,.6),(5,1,12,None,1.),(7,3,0,12,.7),(11,2,-2,None,.8),(14,2,-5,-2,.9)],[(0,8,-4,None,.5),(9,2,-4,8,1.),(12,4,3,-4,.8)],[(0,3,-2,None,.7),(4,1,-2,None,.5),(6,2,10,None,1.),(8,8,-2,10,.9)]];N=[]
    for b in list(range(drop,brk))+list(range(drop2,out)):
        for a,l,m,g,c in A[b%4]:
            if b%8==7 and a>=8:continue
            if b>=drop2 and b%2:                                 # second peak: the line breaks into short bites
                for j in range(0,int(l),2):N.append((s.at(b,a+j),int(1.5*s.st),base+m+(12 if j%4==2 else 0),None,min(1,c+.2)))
            else:N.append((s.at(b,a),int(l*s.st*.95),base+m,None if g is None else base+g,c))
    sub,mid=reese(s,N);s.put('sub',sub,0,.8);s.put('bass',mid,0)
    n=len(v.P);b=4;i=0
    while b<drop-2:b+=int(np.ceil(v.say(i,b,0,.75,3)+.5));i+=1
    b=brk
    while b<drop2-2:v.sing(i,b,0,.38,2);b+=int(np.ceil(v.say(i,b,0,1.,4)+.8));i+=1
    for a,z in((drop,brk),(drop2,out)):
        for b in range(a+4,z-2,8):v.say((b//8),b,0,.85,3)
        for b in range(a,z,8):[v.cut(b//8,b+2,k,1.8,p,.7,q) for k,p,q in((6,0,-.3),(9,0,.3),(12,7,0))]
    fx(s,[drop,drop2],[drop,brk,drop2,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st*2,.4)*.4+room(x,1.4)*.25+room(s.b['snare'],.45)*.16+room(s.b['pad'],1.2)*.25,0)
    s.b['break']=s.b['break']*.5+.8*crush(s.b['break'],4.);s.b['pad']=f(s.b['pad'],'high',220)
    return master(s,dict(kick=1.,snare=.72,roll=.5,hat=.26,**{'break':.36},sub=.75,bass=.55,pad=.3,keys=.3,vox=.5,air=.5,fx=.5),dict(sub=.9,bass=.5,pad=.5,keys=.35,air=.4,fx=.3,hat=.1),keys,-9.8)
TECHNO=dict(
 old=dict(bpm=136,t=(16,36,48,72,72,76),hook='techno',metal=('anvil','brake'),ch=(0,3,7),seq=([(3,0),(6,0),(11,1),(14,0)],[(3,0),(6,0),(9,0),(11,1),(14,-2)]),q=[0,0,12,0,0,3,0,12,0,0,10,0,-2,0,12,3],gap=0),
 iron=dict(bpm=134,t=(16,40,48,76,108,112),hook='iron',metal=('anvil','slith'),ch=(0,3,10),seq=([(2,0),(5,0),(8,3),(11,0),(14,-2)],[(2,0),(5,0),(10,3),(13,5)]),q=[0,12,0,0,7,0,0,10,0,12,0,3,0,0,5,0],gap=4),
 gravity=dict(bpm=138,t=(16,40,48,76,108,112),hook='gravity',metal=('brake','anvil'),ch=(0,5,7),seq=([(3,0),(7,0),(10,7),(15,0)],[(3,3),(7,3),(10,2),(12,0)]),q=[0,0,7,12,0,0,3,0,0,12,0,0,5,0,3,-2],gap=4))
def techno(st,seed=1,name='old'):
    Z=TECHNO[name]
    global rng;rng=np.random.default_rng(seed);s=Song(Z['bpm'],Z['t'][5]);v=Voice(st,s,Z['hook']);root=v.key;print('key',root,'phrases',len(v.P));base=24+root;base+=12 if hz(base)<42 else 0
    K=kick(max(47,hz(base) if hz(base)<58 else 49),.17,240,.9,4.,.4);C=clap(.13);H=hat(.016,8500);HO=hat(.085,7200);RD=one('ride');AN=one(Z['metal'][0]);BR=one(Z['metal'][1]);keys=[];drop,brk,drop2,g0,out,end=Z['t'];g1=g0+Z['gap'];gone=lambda b:g0<=b<g1
    # the rumble: the kick's own tail, thrown into a dark room, driven, and pushed away by the next kick
    for b in range(end):
        quiet=brk<=b<drop2 or b in(drop-1,) or gone(b);A=drop<=b<brk or drop2<=b<out and not gone(b)
        if not quiet:
            for k in(0,4,8,12):
                if b%16==15 and k==12:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
                for j,g in((1,.55),(2,.85),(3,.7)):s.put('rum',K[int(.03*R):],s.at(b,k+j),g)
        if b>=4 and not quiet:
            for k in(2,6,10,14):s.put('hat',HO,s.at(b,k),.62*min(1,b/12+.3),.08)
        if b>=8 and b not in(drop-1,drop2-1) and not(brk<=b<brk+4):
            for k in range(16):s.put('hat',H,s.at(b,k),(.34 if k%2 else .2)*(.75+.5*rng.random()),-.2)
        if A:
            for k in(4,12):s.put('snare',C,s.at(b,k),.7)
            for k in range(16):                                  # metal in loops of 3 and 5 steps, so it never lands the same way
                if (b*16+k)%5==3:s.put('metal',AN,s.at(b,k),.22+.1*rng.random(),.45)
                if (b*16+k)%6==4 and b%8>=4:s.put('metal',BR,s.at(b,k),.3,-.45)
        if drop2<=b<out and not gone(b):[s.put('hat',RD,s.at(b,k),.5,.25) for k in(0,2,4,6,8,10,12,14)]
        if b%16==15 and not quiet:[s.put('metal',one('tml'),s.at(b,k),.7,-.3+.15*j) for j,k in enumerate((10,12,13,14,15))]
        rise(s,drop,b,C,.45);rise(s,drop2,b,C,.45)
        if Z['gap']:rise(s,g1,b,C,.45)
    # one hypnotic voice of the machine: two notes, a filter that takes the whole part to open, a delay that answers off the beat
    def stab(m,o):
        n=int(.34*R);t=np.arange(n)/R;w=sum(saw(hz(m+q)*(1+d)*t+q*.1) for q in Z['ch'] for d in(-.006,.006))/6+.5*np.sin(2*np.pi*hz(m)*t+3*o*np.exp(-t/.05)*np.sin(2*np.pi*hz(m)*2.01*t));return drive(svf(w,(250+4200*o**2)*np.exp(-t/.11)+180,2.2)[0],2.4)*np.minimum(1,t/.002)*np.minimum(1,(t[-1]-t)/.03)
    seq=Z['seq']
    for b in range(6,out):
        o=(b-6)/(drop-6)*.55 if b<drop else .5+.5*(b-drop)/(brk-drop) if b<brk else .25+.75*(b-brk)/12 if b<drop2 else 1-.35*abs(((b-drop2)%16)/8-1)
        if b in(drop-1,drop2-1,g1-1 if Z['gap'] else -1):continue
        for k,m in seq[b%2]:s.put('stab',stab(root+48+m,o),s.at(b,k),.75,.12)
    # acid in the second peak: one bar, slides and accents, the filter opens over sixteen bars
    q=Z['q'];n=int((out-drop2)*16*s.st);fr=np.zeros(n);gt=np.zeros(n);ac=np.zeros(n);ag=np.zeros(n)
    for j in range((out-drop2)*16):
        a,e=int(j*s.st),int((j+1)*s.st)
        if j%16 in(1,4,9,13) or gone(drop2+j//16):continue
        m=base+24+q[j%16];p=np.full(e-a,float(m))
        if j%16 in(3,8,15):p+=(q[(j-1)%16]-q[j%16])*np.exp(-np.arange(e-a)/R/.02)
        fr[a:e]=hz(p);ag[a:e]=np.arange(e-a)/R;ac[a:e]=j%16 in(2,7,14);gt[a:e]=np.minimum(1,np.arange(e-a)[::-1]/400)
    fr[fr==0]=90;t=np.minimum(1,np.arange(n)/n*1.4);w=saw(np.cumsum(fr)/R)*gt;lo,ba=svf(w,200+700*t**2+(300+3200*t)*(.6+.8*ac)*np.exp(-ag/(.06+.05*ac)),11.);s.put('acid',drive((lo+.25*ba)*(.8+.5*ac),3.2),s.at(drop2,0),1,-.12)
    for b in range(brk,drop2-1,2):s.put('pad',np.stack([inst('ooh',root+48+m,2*16*s.st,.3) if False else np.tile(inst('ooh',root+48+m,1.9,.2),3)[:int(2*16*s.st)] for m in(0,7)]).repeat(1,0)*np.repeat([[1,.15]],1,0).repeat(int(8),0).ravel()[np.minimum(15,(np.arange(int(2*16*s.st))/(2*s.st)).astype(int))],s.at(b,0),.8);s.put('pad',np.tile(inst('ooh',root+51,1.9,.2),3)[:int(2*16*s.st)],s.at(b,0),.35)
    sub=[(s.at(b,k),int(s.st*.9),base,None,.3) for b in list(range(drop,brk))+list(range(drop2,out)) for k in range(16) if k%4 and not gone(b)];_,m=bassline(s,sub,'roll');s.put('bass',f(m,'low',420,2),0)
    b=8;v.say(0,b,0,.8,3);v.say(0,12,0,.9,3);b=brk;i=1
    while b<drop2-2:v.sing(i,b,0,.35,2);b+=int(np.ceil(v.say(i,b,0,1.,4)+.6));i+=1
    for a,z in((drop,brk),(drop2,out)):
        for j,b in enumerate(range(a,z-2,8)):v.say(j,b+4,0,.85,2.5)
        for b in range(a,z,4):[v.cut(b//4,b+1,k,1.5,0,.55,p) for k,p in((6,-.4),(9,.4),(14,0))]
    fx(s,[drop,drop2]+([g1] if Z['gap'] else []),[drop,brk,drop2]+([g1] if Z['gap'] else [])+[out]);r=room(s.b['rum'],.9,40,260,7);r=np.stack([drive(c/(np.percentile(abs(c),99)+1e-9),2.2) for c in f(r,'low',135)]);s.b['rum']=np.repeat(r.mean(0)[None],2,0);x=s.bus('vox')
    s.put('air',echo(x,3*s.st,.42,6)*.32+room(x,1.4)*.16+echo(s.b['stab'],3*s.st,.52,8)*.6+room(s.b['stab'],1.5)*.2+room(s.b['snare'],.6)*.18+room(s.b['metal'],1.2)*.35+room(s.b['pad'],1.6)*.4+echo(s.b['acid'],3*s.st,.35)*.25,0)
    if Z['gap']:s.want=[-7.6,-4.8,-10.1,-12.2,-13.9,-16.5,-18.9,-19.7,-22.7]      # the colour of 14 open techno records
    return master(s,dict(kick=1.1,snare=.36,roll=.35,hat=.26 if not Z['gap'] else .34,metal=.3 if not Z['gap'] else .2,rum=.42 if not Z['gap'] else .56,bass=.36,stab=.34 if not Z['gap'] else .25,acid=.2 if not Z['gap'] else .03,pad=.3,vox=.72,air=.5,fx=.45),dict(rum=1.,bass=.9,stab=.45,acid=.35,pad=.6,air=.6,hat=.15,fx=.4,metal=.2),keys,-9.8)
def breaks(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(135,60);v=Voice(st,s,'breaks');root=v.key;print('key',root,'phrases',len(v.P));base=24+root;base+=12 if hz(base)<40 else 0
    K=kick(max(50,hz(base) if hz(base)<62 else 52),.12,210,.8,2.8);SN=snare(188,.12,1.1,4);keys=[];ph=[phrase(DRUM['funk'][i]) for i in(0,5,2,9)]+[phrase(DRUM['hip'][1])];fl=[phrase(t) for t in DRUM['fill']];drop,brk,b2,drop2,out=12,28,34,38,56
    M={'s':('sn1',1.),'x':('stick',.7),'h':('hc1',.62),'p':('hc2',.45),'o':('ho',.5),'r':('ride',.34),'b':('ride',.36),'t':('tmh',1.),'u':('tmm',1.),'v':('tml',1.),'k':('cajon1',.5)}
    for b in range(60):
        quiet=brk<=b<brk+4;last=b in(drop-1,drop2-1);fill=b%8==7 and not last;P=fl[(b//8+1)%len(fl)] if fill else ph[(b//8)%len(ph)];A=drop<=b<brk or drop2<=b<out
        if last or quiet:continue
        for t,c,g in P:
            if not fill and not (b%4)*16<=t<(b%4)*16+16:continue
            i=int((b*16+(t if fill else t-(b%4)*16))*s.st);z=t%16
            if c in M:
                q=M[c];s.put('break',one('sng' if c=='s' and g<.5 else q[0],1. if A else .96),i,q[1]*(.25+.75*g),{'h':-.25,'o':.2,'r':.3,'t':.35,'v':-.35}.get(c,0))
            if c=='k' and (b>=4):s.put('kick',K,i,.6+.4*g);keys.append(i)
            if c=='s' and g>=.55 and b>=4:s.put('snare',SN,i,.55+.35*g)
        if A:[s.put('perc',one('tamb'),s.at(b,k),.4,.4) for k in(4,12)];[s.put('perc',one(('conga','quinto')[k%2]),s.at(b,k),.3+.2*rng.random(),(-.4,.4)[k%2]) for k in(3,6,10,11,14)]
        if b>=drop2:[s.put('perc',one('cow'),s.at(b,k),.3,-.5) for k in(0,3,6,10,12)]
        rise(s,drop,b,SN);rise(s,drop2,b,SN)
    # the fuzz: one note and a half, played hard, with holes for the drummer
    L=[[(0,2,0,None,1.),(3,1,0,None,.6),(6,2,3,0,1.),(10,1,0,None,.7),(12,1,-2,None,.8),(14,2,0,-2,1.)],[(0,2,0,None,1.),(3,1,12,None,1.),(4,2,0,12,.6),(8,1,0,None,.7),(10,2,5,3,1.),(13,3,3,5,.9)]];N=[(s.at(b,a),int(l*s.st*.9),base+m,None if g is None else base+g,c) for b in list(range(drop,brk))+list(range(drop2,out)) for a,l,m,g,c in L[(b%4==3)] if not(b%8==7 and a>=8)]
    sub,mid=bassline(s,N,'roll');s.put('sub',sub,0,1);m=drive(mid/(abs(mid).max()+1e-9),5.,.25);s.put('bass',mid*.6+.5*f(m,'band',(200,3200),2),0)
    for a,l,m,g,c in N:s.put('slap',inst('slp',m-24+24 if m>=28 else m+12,min(.35,l/R)),a,.6*c)
    minor=(0,3,7,10)
    for b in range(8,out):
        if b in(drop-1,drop2-1) or quiet_(b,brk,brk+4) and b%2:continue
        for k in((0,3,10) if b%2 else (6,14)):                    # horns call, guitar answers
            if A_(b,drop,brk,drop2,out) and b%4<2:[s.put('brass',inst('brs',root+60+q-(12 if root>6 else 0),.24 if k!=10 else .5),s.at(b,k),.5,p) for q,p in zip(minor,(-.4,-.1,.2,.4))]
        for k,g in((2,.8),(3,.4),(6,1.),(7,.5),(9,.4),(10,.9),(14,.8),(15,.5)):[s.put('gtr',inst('gmu',root+60+q-(12 if root>4 else 0),.16),s.at(b,k)+int(j*.008*R),.6*g,.35) for j,q in enumerate((7,10,15))]
    for b in range(brk,drop2-1):[s.put('org',inst('rog',root+48+q,16*s.st*.98),s.at(b,0),.35,p) for q,p in zip((0,7,10,15),(-.3,.1,.3,0))]
    v.say(0,4,0,.8,2.5);v.say(1,8,0,.95,2.5);b=brk;i=2
    while b<drop2-2:v.sing(i,b,0,.35,1);b+=int(np.ceil(v.say(i,b,0,1.,3)+.3));i+=1
    for a,z in((drop,brk),(drop2,out)):
        for j,b in enumerate(range(a+2,z-1,4)):v.say(j,b,0,.9,1.9)
        for b in range(a,z,4):[v.cut(0,b,k,1.4,0,.7,p) for k,p in((8,-.3),(10,.3),(11,0))]
    # a siren of our own, before both peaks
    for d in(drop,drop2):n=int(2*16*s.st);t=np.arange(n)/R;w=np.sign(np.sin(2*np.pi*np.cumsum(620+260*np.sin(2*np.pi*t/(4*s.st)))/R));s.put('fx',f(w,'band',(500,2500),2)*np.linspace(.1,.5,n),s.at(d,0)-n-int(6*s.st),.5)
    fx(s,[drop,drop2],[drop,brk,drop2,out]);x=s.bus('vox');s.b['break']=s.b['break']*.5+.9*crush(s.b['break'],5.,120,8500);s.put('air',echo(x,4*s.st,.38)*.4+room(x,.8)*.2+room(s.b['break'],.4)*.12+room(s.b['brass'],.9)*.25+echo(s.b['gtr'],3*s.st,.3)*.2,0)
    return master(s,dict(kick=.95,snare=.5,roll=.45,perc=.34,**{'break':.55},sub=.7,bass=.6,slap=.4,brass=.42,gtr=.34,org=.35,vox=.55,air=.45,fx=.45),dict(sub=.8,bass=.45,slap=.3,brass=.25,gtr=.2,org=.5,air=.4,fx=.3,**{'break':.1}),keys,-9.8)
A_=lambda b,a,z,c,d:a<=b<z or c<=b<d
# ---- nature, the old trumpet, the wordless voice, the masked voice
def wild(s,i,bar,g=.5,step=0,pan=0.,far=.35,low=180,sec=None,rate=1.):
    """a recording of nature (tools/factory/nature, public domain) in the background; far = how deep in the room it stands"""
    k=('w',i,rate)
    if k not in _c:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(HERE,'nature',i+'.mp3'),'-ac','2','-ar',str(int(R/rate)),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).T.astype(float);_c[k]=x/abs(x).max()
    x=_c[k];x=x[:,:int(sec*R)].copy() if sec else x.copy();x=f(x,'high',low,2);n=x.shape[1];q=min(n//4,int(.6*R));x[:,:q//6]*=np.linspace(0,1,q//6);x[:,-q:]*=np.linspace(1,0,q);y=x*(1-far)+room(x,2.2,200,6000,11)*far*1.6;s.put('wild',y,s.at(bar,step),g,pan)
def pharaoh(m=46,sec=3.2,seed=1):
    """the long metal trumpet that greeted kings: rebuilt from what is known of such instruments, no valves, so only the natural tones, a rough lip, a hard thin bell and a stone hall"""
    r=np.random.default_rng(seed);n=int(sec*R);t=np.arange(n)/R;o=np.zeros(n)
    for a,z,h in((0,.42,1.),(.44,.62,1.),(.64,sec,1.5)):          # a call: low, low, and the fifth held
        i,e=int(a*R),int(z*R);k=np.arange(e-i)/R;fr=hz(m)*h*(1-.06*np.exp(-k/.035))*(1+.006*np.sin(2*np.pi*4.6*k)*np.minimum(1,k/.6)+.002*np.cumsum(r.standard_normal(e-i))/np.sqrt(R));ph=2*np.pi*np.cumsum(fr)/R;br=np.minimum(1,k/.05)*(.75+.25*np.minimum(1,k/.8))
        w=sum(np.sin(ph*q+.3*q)*np.exp(-q/(2.+7.*br))/1. for q in range(1,19));w+=.06*r.standard_normal(e-i)*br;o[i:e]+=w*np.minimum(1,k/.02)*np.minimum(1,(k[-1]-k)/.09)
    o=o/abs(o).max();o=drive(o+.6*f(o,'band',(900,1900),2)+.35*f(o,'band',(2600,3800),2),2.6);x=np.stack([o,o])*.5;p=np.concatenate([x,np.zeros((2,int(3.2*R)))],1);return p+room(p,3.4,150,5200,21)*1.5
def angel(notes,st,seed=3):
    """a voice without words: open vowels that slide from note to note, doubled wide, in a cathedral. notes: (length in sixteenths, midi)"""
    n=int(sum(l for l,_ in notes)*st);m=np.zeros(n);a=0
    for l,q in notes:
        e=a+int(l*st);m[a:e]=q;a=e
    m[a:]=notes[-1][1];w=int(.09*R);m=np.convolve(np.pad(m,w,mode='edge'),np.ones(2*w+1)/(2*w+1),'valid')[:n];r=np.random.default_rng(seed);t=np.arange(n)/R;out=[]
    for d in(-.06,0,.07):
        vib=.16*np.sin(2*np.pi*(5.1+d*3)*t+r.random()*6)*np.minimum(1,(t%(4*st*4/R))/.5);ph=np.cumsum(hz(m+vib+d))/R;src=(saw(ph)+.35*np.convolve(r.standard_normal(n),np.ones(6)/6,'same')*.5)
        v=sum(g*f(src,'band',(c-b,c+b),2) for c,b,g in((640,90,1.),(1100,110,.55),(2650,190,.22),(3300,200,.12)));out.append(v)
    x=np.stack([out[0]+out[1]*.7,out[2]+out[1]*.7]);sw=np.minimum(1,np.minimum(t,t[-1]-t)/.35);x*=sw;x=np.concatenate([x,np.zeros((2,int(3*R)))],1);x/=abs(x).max();return x*.5+room(x,3.6,250,7000,31)*1.3
def vocode(v,ms,st):
    """a robot of our own: the spoken line shapes a chord of saws in eighteen bands"""
    n=v.shape[1];t=np.arange(n)/R;c=sum(saw(hz(m)*t+i*.21)+.6*saw(hz(m)*1.004*t) for i,m in enumerate(ms))+.25*np.random.default_rng(1).standard_normal(n);E=np.geomspace(140,9000,19);o=np.zeros(n);x=v.mean(0)
    for a,b in zip(E,E[1:]):
        e=np.sqrt(lfilter([1/700],[1,-(1-1/700)],f(x,'band',(a,min(b,R/2-1)),2)**2)+1e-12);y=f(c,'band',(a,b),2);o+=y/(y.std()+1e-9)*e
    return np.stack([o,o])/abs(o).max()
def dark(v):
    """a deep voice behind a mask: an octave-down shadow, breath of metal, a small hard chamber. Invented here, no actor is imitated"""
    x=v.mean(0);n=len(x);t=np.arange(n)/R;k=int(.045*R);sh=np.zeros(n);w=np.hanning(2*k)
    for a in range(0,n-2*k,k):
        g=x[a:a+2*k];sh[a:a+2*k]+=np.interp(np.arange(2*k)*.62,np.arange(2*k),g)*w
    y=.55*x+.9*sh;y=drive(y/abs(y).max(),2.8);y=y+.5*f(y,'band',(380,900),2)+.3*f(y,'band',(2100,3000),2);y=f(y,'low',5200,2);y=np.stack([y,np.r_[np.zeros(260),y[:-260]]]);return (y+room(y,.35,250,3500,8)*.5)/abs(y).max()
def electro(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(130,96);root=5;base=29;H=speak('electro',s.st);print('key',root)
    K=kick(49,.3,150,.7,2.,.62);SN=snare(182,.1,.9,6);C=clap(.12);HH=hat(.014,8800);HO=hat(.12,7600);CB=one('cow');keys=[];drop,brk,b2,drop2,brk2,drop3,out=16,36,44,48,68,72,92;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out
    H2=speak('electro',s.st,('am_michael',-1));RB=[]
    for h in H2:y=vocode(h,[root+36,root+48,root+55,root+60],s.st);cl=f(h,'high',1800,2);RB.append(.75*y+.42*h/abs(h).max()+.5*cl/abs(cl).max());DK=[dark(h) for h in H]
    for b in range(96):
        quiet=brk<=b<b2 or brk2<=b<drop3-1;last=b in(drop-1,drop2-1,drop3-1)
        if quiet or last:pass
        else:
            for k in((0,7,10) if b%2==0 else (0,7,10,14) if b%4==1 else (0,3,7,10,13)):i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(4,12):s.put('snare',SN,s.at(b,k),1.);s.put('snare',C,s.at(b,k),.5)
            if b>=4:
                for k in range(16):
                    if not(b%8==7 and k>12):s.put('hat',HH,s.at(b,k),(.62 if k%4==2 else .3 if k%2==0 else .16)*(.85+.3*rng.random()),-.15)
                for k in((6,) if b%2 else (14,)):s.put('hat',HO,s.at(b,k),.5,.2)
            if A(b):
                for k in(7,14):s.put('snare',C,s.at(b,k),.2,.25)
                for k in((3,6,11) if b%2 else (2,6,8,11,14)):s.put('perc',CB,s.at(b,k),.3,-.45)
            if b%8==7:[s.put('perc',one(q),s.at(b,k),.8,p) for q,k,p in(('tmh',10,.3),('tmh',11,.3),('tmm',12,0),('tmm',13,0),('tml',14,-.3),('tml',15,-.3))]
        for d in(drop,drop2,drop3):rise(s,d,b,SN,.4)
    seqs=[[(0,0),(3,0),(6,12),(8,0),(11,3),(12,0),(14,10)],[(0,0),(3,12),(6,0),(8,-2),(10,-2),(12,3),(14,5)],[(0,0),(2,0),(3,12),(6,0),(8,0),(9,12),(12,7),(14,3)],[(0,-4),(3,-4),(6,8),(8,-2),(11,-2),(12,10),(14,-2)]];N=[]
    for b in range(8,96):
        if not(A(b) or 8<=b<drop-2):continue
        for a,m in seqs[(b%4) if b<drop2 else (b*3+b//4)%4]:N.append((s.at(b,a),int(1.35*s.st),base+m,None if (a+b)%5 else base+m-12,.55+.45*((a+b)%3==0)))
    sub,mid=bassline(s,N,'roll');s.put('sub',sub,0);s.put('bass',mid,0);m2=[(a,l,m+12,g,c) for a,l,m,g,c in N if a>=s.at(drop3,0)];_,hi=bassline(s,m2,'warp') if m2 else (0,np.zeros(s.n));s.put('bass',hi,0,.45,.15)
    ch=[(0,3,7,10),(0,3,7,10),(-4,0,3,7),(-2,2,5,9)]
    for b in range(4,96):
        if b in(drop-1,drop2-1,drop3-1):continue
        c=ch[(b//2)%4]
        if A(b) or b>=8:                                               # plucks climb in sixteenths and open
            o=min(1,(b%16)/16+.15)
            for k in range(16):
                if (k*7+b)%5<3:
                    n=int(.16*R);t=np.arange(n)/R;q=c[(k*3+b)%4]+(12 if k%5==0 else 0);w=np.sign(np.sin(2*np.pi*hz(root+60+q)*t))*.5+saw(hz(root+60+q)*1.004*t);x=svf(w,500+5200*o*np.exp(-t/.05),2.)[0]*np.exp(-t/.07);s.put('arp',x*np.minimum(1,(n-np.arange(n))/300),s.at(b,k),.35,(-.5,.5)[k%2])
        if A(b) and b%2==0:
            for k in(0,3,11):s.put('stab',sup([root+48+q for q in c],.2,cut=(3000,500),seed=b),s.at(b,k),.6)
        if (brk<=b<drop2-1 or brk2<=b<drop3-1) and b%2==0:s.put('pad',sup([root+48+q for q in c],2*16*s.st/R,cut=(400,2600),seed=b,rel=.2),s.at(b,0),.7)
    for j,b in enumerate((5,9,12)):s.put('vox',RB[j],s.at(b,0),.95)
    for j,b in enumerate(range(brk,drop2-2,2)):s.put('vox',(DK[j%4] if j%2==0 else RB[j%4]),s.at(b,0),1.1)
    for j,b in enumerate(range(brk2,drop3-1)):s.put('vox',RB[j%4],s.at(b,0),1.)
    for b in range(drop,out,4):
        if A(b):s.put('vox',RB[(b//4)%4],s.at(b+2,0),1.);s.put('vox',RB[(b//4)%4][:,:int(2*s.st)],s.at(b+3,8),.6,-.3);s.put('vox',RB[(b//4)%4][:,:int(2*s.st)],s.at(b+3,11),.6,.3)
    wild(s,'whale',brk,.5,far=.6,low=220);wild(s,'storm',drop2-4,.5,far=.3,low=60,sec=8);wild(s,'dolphins',brk2,.4,far=.5,low=900,sec=8);wild(s,'crickets',0,.22,far=.2,low=1500)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st,.35)*.28+room(x,.7)*.12+echo(s.b['arp'],3*s.st,.45)*.5+room(s.b['stab'],1.)*.2+room(s.b['pad'],1.5)*.25+room(s.b['snare'],.3)*.12,0)
    s.falls=s.falls+[(s.at(brk2,0),s.at(drop3-1,0),.45)];return master(s,dict(kick=1.,snare=.62,roll=.4,hat=.3,perc=.34,sub=.65,bass=.62,arp=.36,stab=.36,pad=.3,vox=.72,air=.4,fx=.5,wild=.42),dict(sub=.8,bass=.45,stab=.4,arp=.2,pad=.5,air=.4,fx=.35,wild=.3),keys,-9.8)
def acid(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(140,104,.52);v=Voice(st,s,'acid');root=v.key;base=24+root;base+=12 if hz(base)<42 else 0;print('key',root)
    K=kick(max(48,hz(base) if hz(base)<60 else 50),.15,230,1.,3.4);C=clap(.1);HH=hat(.015,8600);HO=hat(.09,7200);RM=one('stick');keys=[];drop,brk,b2,drop2,brk2,drop3,out=16,40,48,52,72,76,100;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out
    for b in range(104):
        quiet=brk<=b<b2 or brk2<=b<drop3-1;last=b in(drop-1,drop2-1,drop3-1);two=b in(drop2-2,)
        if not quiet and not last and not two:
            for k in(0,4,8,12):
                if b%8==7 and k==12:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            if b>=4:
                for k in(2,6,10,14):s.put('hat',HO,s.at(b,k),.6,.1)
            if b>=8:
                for k in(4,12):s.put('snare',C,s.at(b,k),.85)
                for k in range(16):s.put('hat',HH,s.at(b,k),(.2,.34)[k%2]*(.8+.4*rng.random()),-.2)
        if A(b):
            for k in((3,6,11,14) if b%2 else (3,8,11)):s.put('perc',RM,s.at(b,k),.5,.35)
            if b>=drop2:[s.put('perc',one('tamb'),s.at(b,k),.35,-.35) for k in(2,6,10,14)]
            if b%8==7:[s.put('snare',C,s.at(b,k),.3+.1*j) for j,k in enumerate((10,12,13,14,15))]
        for d in(drop,drop2,drop3):rise(s,d,b,C,.45)
    # two silver boxes: the first one leads, the second answers an octave higher from the second peak on
    pats=[[0,0,12,0,0,3,0,12,0,-2,0,10,0,0,12,3],[0,12,0,0,7,0,3,0,0,12,0,-2,0,3,5,12],[0,0,0,15,0,12,0,3,0,0,10,0,12,0,-2,0]];rest=[(1,4,9,13),(2,7,10),(1,6,11,14)];sl=[(3,8,15),(5,9,14),(4,12)];ac=[(2,7,14),(1,4,8,13),(3,6,12)]
    def box(a,z,oct,pt,curve,seedp):
        n=s.at(z,0)-s.at(a,0)+10;fr=np.zeros(n);gt=np.zeros(n);acc=np.zeros(n);ag=np.zeros(n)
        for b in range(a,z):
            q=pt(b);P=pats[q]
            for k in range(16):
                if k in rest[q] and not(b%8==7 and k>8):continue
                i=s.at(b,k)-s.at(a,0);e=min(n,i+int(s.st));kk=np.arange(e-i)/R;m=base+oct+P[(k+(b%8==7)*3)%16];p=np.full(e-i,float(m));pr=base+oct+P[(k-1)%16]
                if k in sl[q]:p+=(pr-m)*np.exp(-kk/.022)
                fr[i:e]=hz(p);ag[i:e]=kk;acc[i:e]=k in ac[q];gt[i:e]=1 if k+1 in sl[q] else np.minimum(1,np.arange(e-i)[::-1]/500)*(kk<.075+.03*(k in ac[q]))
        gt=np.convolve(gt,np.ones(90)/90,'same');fr[fr==0]=90;t=np.arange(n)/n;o=curve(t);w=saw(np.cumsum(fr)/R);lo,ba=svf(w,170+500*o+(260+3600*o)*(.55+.9*acc)*np.exp(-ag/(.05+.07*acc*o)),7.+6.*o.mean());x=(lo+.3*ba)*gt*(.75+.6*acc);x=drive(x/(np.percentile(abs(x),99.5)+1e-9),2.2+2.6*float(o.mean()));return x
    s.put('acid',box(6,drop-1,12,lambda b:0,lambda t:.05+.55*t**1.5,1),s.at(6,0),.8);s.put('acid',box(drop,brk,12,lambda b:(b//8)%3,lambda t:.35+.5*np.sin(np.pi*t*1.5)**2,2),s.at(drop,0));s.put('acid',box(brk+2,drop2-1,12,lambda b:1,lambda t:.1+.85*t**2,3),s.at(brk+2,0),.8)
    s.put('acid',box(drop2,brk2,12,lambda b:(b//4)%3,lambda t:.5+.45*np.sin(np.pi*t*2)**2,4),s.at(drop2,0));s.put('acid2',box(drop2+4,brk2,24,lambda b:2,lambda t:.3+.5*t,5),s.at(drop2+4,0),.7,.4);s.put('acid',box(drop3,out,12,lambda b:(b//2)%3,lambda t:.6+.4*np.sin(np.pi*t*3)**2,6),s.at(drop3,0));s.put('acid2',box(drop3,out,24,lambda b:(b+1)%3,lambda t:.5+.45*t,7),s.at(drop3,0),.75,-.4)
    N=[(s.at(b,k),int(.85*s.st),base+(0 if (k+b)%7 else -2),None,.35) for b in range(8,104) if A(b) or b<drop-2 for k in(2,3,6,7,10,11,14,15)];sub,mid=bassline(s,N,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',600,2),0)
    for b in list(range(brk,drop2-1,2))+list(range(brk2,drop3-1,2)):s.put('pad',sup([root+48+q for q in((0,7,10,15) if (b//2)%2==0 else (-2,5,10,14))],2*16*s.st/R,cut=(300,3200),seed=b,rel=.2),s.at(b,0),.7)
    v.say(0,4,0,.8);v.say(1,5,0,.8);v.say(0,12);v.say(1,13)
    for j,b in enumerate(range(brk,drop2-2)):v.say(j,b,0,1.)
    for j,b in enumerate(range(brk2,drop3-1)):v.say(j+2,b,0,1.)
    v.sing(1,brk,8,.4,2);v.sing(0,brk+4,0,.4,2)
    for j,b in enumerate([b for b in range(drop,out,4) if A(b)]):v.say(j,b+3,0,.9);[v.cut(j,b+1,k,1.5,0,.55,p) for k,p in((6,-.4),(9,.4),(14,0))]
    s.put('air',pharaoh(root+41 if root<5 else root+29),s.at(drop2-4,0),.5);wild(s,'stream',0,.35,far=.2,low=500);wild(s,'birds',brk,.35,far=.3,low=1200);wild(s,'thunder',drop2-2,.6,far=.3,low=50,sec=6);wild(s,'wolf',brk2,.4,far=.6,low=250,sec=7)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st,.42)*.35+room(x,1.2)*.16+echo(s.b['acid'],3*s.st,.4)*.32+echo(s.b['acid2'],5*s.st,.4)*.4+room(s.b['pad'],1.5)*.25+room(s.b['snare'],.4)*.12+room(s.b['perc'],.8)*.2,0)
    s.falls=s.falls+[(s.at(brk2,0),s.at(drop3-1,0),.5)];return master(s,dict(kick=1.1,snare=.4,roll=.4,hat=.26,perc=.28,sub=.62,bass=.4,acid=.46,acid2=.26,pad=.28,vox=.66,air=.45,fx=.45,wild=.45),dict(sub=1.,bass=.7,acid=.3,acid2=.3,pad=.5,air=.4,fx=.35,hat=.1,wild=.3),keys,-9.8)
def afro(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(122,88,.53);v=Voice(st,s,'afro');root=v.key;base=24+root;base+=12 if hz(base)<42 else 0;print('key',root)
    K=kick(max(48,hz(base) if hz(base)<60 else 50),.19,130,.35,1.8,.5);C=clap(.14);keys=[];drop,brk,b2,drop2,brk2,drop3,out=16,36,44,48,64,68,84;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out
    # four hands: a busy player, a slow one, high fingers and a deep drum; every hit has its own force and is a little early or late
    G=dict(busy=('conga','quinto','..6.65..6.6.65.6','.6.6..65.6.6..65',-.4,.62),slow=('tumba','tumba','8......6..8.6...','8..6......8..6..',.15,.8),high=('bongoh','bongoh2','.45..4.5..45.4..','4.5.4..54.5..4.5',.5,.5),slap=('slap','slap','......7.......7.','....7......7....',-.15,.55),djem=('dar1','dar2','8..5..7.5..7..5.','8..5..7...7.5.75',.3,.55),bell=('agoh','agol','7..6..7...6.7...','7..6..7...6.7.6.',.62,.2),cl=('clave','clave','7..7...7..7.7...','7..7...7..7.7...',-.6,.22))
    def play(b,names,g=1.):
        for n in names:
            a,c,p,q,pan,vol=G[n];P=p if (b//2)%2==0 else q
            for k,z in enumerate(P):
                if z!='.' and rng.random()<.96:s.put('perc',one((a,c)[(k+b)%2],(1.,.985,1.015)[int(rng.integers(3))]),s.at(b,k)+int(rng.normal(0,.0035)*R),vol*g*(.35+.65*int(z)/9)*(.85+.3*rng.random()),pan)
    for b in range(88):
        quiet=brk<=b<b2 or brk2<=b<drop3-1;last=b in(drop-1,drop2-1,drop3-1)
        if not quiet and not last:
            for k in(0,4,8,12):i=s.at(b,k);s.put('kick',K,i,.85 if b<8 else 1.);keys.append(i)
        N=['busy'] if b<4 else ['busy','slow'] if b<8 else ['busy','slow','high','slap'] if b<drop else ['djem','slow'] if quiet else list(G)[:5]+(['bell'] if b%16>=8 else [])+(['cl'] if b>=drop2 else [])
        if not last:play(b,N,.8 if quiet else 1.)
        for k in range(16):s.put('hat',one(('shd','shu')[k%2]),s.at(b,k),(.5 if k%4==2 else .3)*(.8+.4*rng.random())*(.7 if b<drop else 1),-.1)
        if A(b):
            for k in(4,12):s.put('snare',C,s.at(b,k),.5)
            for k in(2,6,10,14):s.put('hat',one('ho'),s.at(b,k),.32,.25)
        if b%8==7 and not last:[s.put('perc',one(q),s.at(b,k),.9*(.6+.08*j),p) for j,(q,k,p) in enumerate((('quinto',8,.3),('quinto',9,.3),('conga',10,-.3),('conga',11,-.3),('tumba',12,0),('tumba',13,.1),('tup',14,0),('tup',15,0)))]
        for d in(drop,drop2,drop3):
            if 0<d-b<=2:[s.put('roll',one('tup' if k%2==0 else 'tup2'),s.at(b,k),.25+.6*(1-(d-b-k/16)/2)) for k in range(0,16 if d-b==2 else 12,2 if d-b==2 else 1)]
    L=[[(0,3,0,None,.5),(3,2,0,None,.4),(6,2,7,None,.6),(10,2,0,None,.5),(12,1,3,None,.6),(14,2,-2,None,.6)],[(0,3,0,None,.5),(3,2,7,None,.6),(6,3,0,7,.5),(11,2,-2,None,.6),(14,2,3,-2,.7)]]
    nt=[(s.at(b,a),int(l*s.st*.92),base+m,None if g is None else base+g,c*.55) for b in range(8,88) if A(b) or b<drop-2 for a,l,m,g,c in L[(b%4==3)]];sub,mid=bassline(s,nt,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',700,2),0);[s.put('slap',inst('ebf',m+(12 if m<28 else 0),min(.5,l/R)),a,.6) for a,l,m,g,c in nt]
    mel=[[(0,0),(3,7),(6,10),(8,7),(11,3),(14,5)],[(1,12),(3,10),(6,7),(9,3),(11,5),(14,0)],[(0,7),(2,10),(5,12),(8,15),(11,12),(13,10)],[(0,3),(3,5),(6,7),(10,3),(12,0)]]
    for b in range(4,88):
        if b in(drop-1,drop2-1,drop3-1):continue
        for k,m in mel[(b+b//8)%4]:
            if b>=8 or k<8:s.put('kal',inst('kal',root+60+m,1.2),s.at(b,k),.55,(-.3,.3)[k%2])
            if b>=drop2 and A(b):s.put('kal',inst('bal',root+60+m-(0 if k%3 else 12),.8),s.at(b,k)+int(s.st*.02),.6,.35)
        if A(b) and b%4>=2:[s.put('gtr',inst('gmu',root+60+q,.16),s.at(b,k),.5,-.35) for k,q in((2,7),(3,10),(6,12),(9,10),(10,7),(14,3))]
        if b%4==0 and b>=8:s.put('pad',sup([root+48+q for q in((0,7,10,14) if (b//4)%2==0 else (-4,3,7,10))],4*16*s.st/R*.98,cut=(300,1100 if A(b) else 1700),seed=b,rel=.5),s.at(b,0),.5)
        if drop3<=b<out and b%2==0:[s.put('brass',inst('brs',root+48+q,.3),s.at(b,k),.5,p) for k in(6,9,14) for q,p in((0,-.3),(3,0),(7,.2),(10,.35))]
    an=[(8,root+72),(8,root+75),(12,root+79),(4,root+77),(16,root+75),(8,root+70),(24,root+72)]
    s.put('angel',angel([(l,m-(12 if root>6 else 0)) for l,m in an],s.st),s.at(brk,0),1.);s.put('angel',angel([(l,m-(12 if root>6 else 0)) for l,m in an],s.st,9),s.at(drop3,0),.45);s.put('air',pharaoh(root+41 if root<5 else root+29,3.4,2),s.at(drop2-3,0),.6)
    # only the singer: the Architect heard speech lying on the song and it did not belong there (30 December)
    v.sing(0,4,0,.7,2);v.sing(1,10,0,.8,2)
    for j,b in enumerate(range(brk,drop2-3,2)):v.sing(j,b,0,1.05,1.9)
    for j,b in enumerate(range(brk2,drop3-1,2)):v.sing(j+2,b,0,1.,1.8)
    for j,b in enumerate([b for b in range(drop,out,4) if A(b)]):v.sing(j,b+1,0,1.,1.9)
    wild(s,'birds',0,.45,far=.3,low=900);wild(s,'crickets',0,.25,far=.2,low=1800);wild(s,'frogs',4,.16,far=.3,low=600);wild(s,'elephant',drop-1,.9,far=.4,low=150);wild(s,'waves',brk,.4,far=.2,low=150);wild(s,'whale',brk+2,.45,far=.6,low=200);wild(s,'lion',drop2-2,1.,far=.35,low=60,sec=4);wild(s,'stream',brk2,.35,far=.2,low=400);wild(s,'elephant',drop3-1,.8,far=.5,low=150,pan=.3)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st,.38)*.3+room(x,1.5)*.2+room(s.b['perc'],.7)*.16+echo(s.b['kal'],3*s.st,.45)*.4+room(s.b['kal'],1.6)*.25+room(s.b['snare'],.8)*.25+room(s.b['pad'],1.6)*.2,0)
    s.falls=s.falls+[(s.at(brk2,0),s.at(drop3-1,0),.5)];return master(s,dict(kick=.85,snare=.3,roll=.6,hat=.4,perc=1.05,sub=.6,bass=.3,slap=.42,kal=.3,gtr=.2,pad=.12,brass=.24,angel=.4,vox=.62,air=.4,fx=.35,wild=.55),dict(sub=.8,bass=.5,slap=.4,kal=.15,pad=.5,brass=.3,angel=.35,air=.35,fx=.35,wild=.25),keys,-10.2)
# ---- 30 December: the four styles with chords. Where someone sings, nobody talks.
def chord(root,ms):
    """a chord near the middle of the keyboard, whatever the key"""
    return [root+m+(48 if root+m>7 else 60) for m in ms]
# ---- real synthesizers (DawDreamer with Faust, free) and our own singer (sing.py)
FAUST=dict(
 wall='s(d)=os.sawtooth(freq*(1+d)+d*3);L=(s(-.013)+s(-.007)+s(0)+s(.006)+s(.011))/3.2;R_=(s(-.010)+s(-.004)+s(0.001)+s(.008)+s(.014))/3.2;process=L,R_:par(i,2,ve.moog_vcf_2bn(.25,cut)*gate);',
 pluck='w=.7*os.sawtooth(freq)+.35*os.square(freq*.5);process=w:ve.moog_vcf_2bn(.45,cut)*gate<:_,_;',
 warm='w=os.triangle(freq)*.9+.35*os.sawtooth(freq)+.25*os.square(freq*1.002);process=w:ve.moog_vcf_2bn(.2,cut)*gate<:_,_;')
def fsyn(s,notes,kind,cut=(300,3000),fall=.2,o=None,slide=.0):
    """one line of notes (start, length in samples, midi, open 0..1) through a real ladder filter, every number moves with every sample"""
    import dawdreamer as daw
    n=s.n;fr=np.full(n,100.,np.float32);g=np.zeros(n,np.float32);c=np.full(n,float(cut[0]),np.float32);last=None
    for a,l,m,q in notes:
        e=min(n,int(a+l));k=np.arange(e-a)/R
        if e<=a:continue
        p=np.full(e-a,float(m));p+=(0 if last is None or not slide else (last-m))*np.exp(-k/max(slide,1e-3));last=m;fr[a:e]=hz(p);g[a:e]=np.minimum(1,np.minimum(k/.003,(k[-1]-k)/.012));c[a:e]=cut[0]+(cut[1]-cut[0])*q*np.exp(-k/fall)
    E=daw.RenderEngine(R,512);x=E.make_faust_processor('x');x.set_dsp_string('import("stdfaust.lib");freq=hslider("freq",110,10,12000,.001);gate=hslider("gate",0,0,1,.001);cut=hslider("cut",800,30,19000,.1);'+FAUST[kind]);N={p['name'].split('/')[-1]:p['name'] for p in x.get_parameters_description()}
    for k,v in dict(freq=fr,gate=g,cut=np.minimum(c,18000)).items():x.set_automation(N[k],v.astype(np.float32))
    E.load_graph([(x,[])]);E.render(n/R);y=E.get_audio()[:,:n].astype(np.float32);return y/(abs(y).max()+1e-9)
class Lines:
    """a song of our own, sung by sing.py: four lines of two bars, one for each chord, in one or two voices. It always sings the line that belongs to the chord."""
    def __init__(v,d,s):
        v.s=s;J=json.load(open(d+'/song.json'));v.key=J['root'];v.song=J['lines'];v.P=J['lines'];v.W=[]
        for q in('a','h'):
            x,r=sf.read(f'{d}/{q}.wav');x=resample_poly(x,R,r);x=voice(np.stack([x,x]));k=int(.011*R);x=np.stack([x[0],np.r_[np.zeros(k),x[1][:-k]]*.5+x[1]*.5]) if q=='h' else x;v.W.append(x)
        v.two=False
    def sing(v,i,b,k=0,g=.95,most=None):
        b-=b%2;i=(b//2)%4;a=int(i*32*v.s.st);n=int(35*v.s.st)
        for q,x in enumerate(v.W):
            if q and not v.two:continue
            y=x[:,a:a+n].copy();e=int(3*v.s.st);y[:,-e:]*=np.linspace(1,0,e);y[:,:200]*=np.linspace(0,1,200);v.s.put('vox',y,v.s.at(b,0,0),g*(.5 if q else 1.))
        return 1.6
def deep(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(124,96,.53);v=Voice(st,s,'deep');root=v.key;base=24+root;base+=12 if hz(base)<42 else 0;print('key',root,'phrases',len(v.P))
    K=kick(max(48,hz(base) if hz(base)<60 else 50),.17,150,.45,1.9,.46);C=clap(.12);RM=one('stick');HH=hat(.02,8200);HO=hat(.1,7000);keys=[];drop,brk,b2,drop2,brk2,drop3,out=16,40,48,52,72,76,92;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out
    for b in range(96):
        quiet=brk<=b<b2+2 or brk2<=b<drop3-1;last=b in(drop-1,drop2-1,drop3-1)
        if not quiet and not last:
            for k in(0,4,8,12):
                if b%16==15 and k==12:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(2,6,10,14):s.put('hat',HO,s.at(b,k),.5 if b>=4 else .28,.12)
            for k in(4,12):s.put('snare',C,s.at(b,k),.7 if b>=8 else .35)
            for k in((7,) if b%2 else (3,10)):s.put('snare',RM,s.at(b,k),.4,.3)
        if not last:
            for k in range(16):s.put('hat',one(('shd','shu')[k%2]),s.at(b,k),(.42 if k%4==2 else .22)*(.8+.4*rng.random())*(.6 if quiet else 1),-.3)
            for k in range(16):
                if A(b) and k%4!=2 and rng.random()<.7:s.put('hat',HH,s.at(b,k),.17+.1*rng.random(),.3)
        if A(b) and b%16>=8:[s.put('perc',one(q),s.at(b,k),g*(.8+.4*rng.random()),p) for q,k,g,p in(('conga',3,.4,-.4),('conga',6,.3,-.4),('quinto',11,.4,.4),('quinto',14,.35,.4))]
        if b%8==7 and not quiet and not last:[s.put('perc',one(q),s.at(b,k),.55,p) for q,k,p in(('tmh',11,.3),('tmm',13,0),('tml',14,-.3))]
        for d in(drop,drop2,drop3):
            if 0<d-b<=2:[s.put('roll',C,s.at(b,k),.12+.3*(1-(d-b-k/16)/2)) for k in range(0,16 if d-b==2 else 10,2)]
    # four warm chords, two bars each: minor ninth, the sixth step, the fourth, the seventh
    prog=[(0,(0,3,7,10,14)),(-4,(0,4,7,11,14)),(5,(0,3,7,10,14)),(-2,(0,4,7,9,14))];rh=[((0,.9,3.5),(6,.6,1.2),(11,.75,2.5)),((3,.8,2.),(8,.5,1.),(14,.7,2.))]
    for b in range(96):
        if b in(drop-1,drop2-1,drop3-1):continue
        r,q=prog[(b//2)%4];ch=chord(root,[r+m for m in q]);full=b>=8 or b%2==0
        for k,g,l in rh[b%2]:
            if full:[s.put('keys',inst('fmp',m,l*2*s.st/R+.25,.12),s.at(b,k)+int(j*.004*R),.5*g*(.85+.3*rng.random()),(-.35,-.15,0,.2,.38)[j]) for j,m in enumerate(ch)]
        if b%2==0:s.put('pad',sup([m-12 for m in ch[:4]],2*16*s.st/R*.99,cut=(260,700 if A(b) else 1500),seed=b,rel=.3),s.at(b,0),.6)
        # vibraphone: a few drops of light
        if A(b) or quiet_(b,brk,drop2-1):
            for k,j,o in(((2,3,12),(5,4,0),(9,2,12)) if b%4==1 else ((6,4,0),(10,3,0),(13,1,12)) if b%4==3 else ()):s.put('vib',inst('vib',ch[j]+o,1.6,.3),s.at(b,k),.5,(-.4,.4)[k%2])
    # saxophone: calls in the break and between the lines of the singer
    lick=[[(0,7,3),(3,10,2),(5,12,5),(11,10,2),(13,7,3)],[(2,3,2),(4,5,2),(6,7,6),(13,5,3)],[(0,12,4),(5,10,2),(7,7,2),(9,5,2),(11,3,5)],[(1,0,2),(3,3,2),(5,5,2),(7,7,8)]]
    for b in [brk,brk+1,brk+4,brk+5,drop2+7,drop2+15,drop3+3,drop3+7,drop3+11,brk2+1]+[8,9]:
        for k,m,l in lick[(b*3+b//4)%4]:s.put('sax',inst('sax',root+m+(60 if root<6 else 48),l*s.st/R*1.15,.06),s.at(b,k)+int(rng.normal(.004,.004)*R),.62,-.1)
    L=[[(0,3,0,None,.5),(3,2,0,None,.35),(6,3,7,None,.5),(10,2,12,None,.55),(13,2,10,12,.5)],[(0,4,0,None,.5),(6,2,0,None,.4),(8,2,7,0,.5),(11,3,5,None,.45),(14,2,3,None,.5)]]
    nt=[(s.at(b,a),int(l*s.st*.93),base+prog[(b//2)%4][0]+m-(12 if base+prog[(b//2)%4][0]+m>50 else 0),None if g is None else base+prog[(b//2)%4][0]+g-(12 if base+prog[(b//2)%4][0]+m>50 else 0),c) for b in range(4,96) if A(b) or b<drop-1 for a,l,m,g,c in L[b%2]];sub,mid=bassline(s,nt,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',620,2),0);[s.put('slap',inst('ebf',m if m>=28 else m+12,min(.6,l/R)),a,.6) for a,l,m,g,c in nt]
    v.sing(0,10,0,.7,2);v.sing(1,12,0,.8,2)
    for j,b in enumerate(range(brk+2,drop2-2,2)):v.sing(j,b,0,1.05,1.9)
    for j,b in enumerate(range(brk2,drop3-1,2)):v.sing(j+2,b,0,1.,1.8)
    for j,b in enumerate([b for b in range(drop+2,out-2,4) if A(b) and A(b+1)]):v.sing(j,b,0,.95,1.9)
    wild(s,'rain',0,.4,far=.2,low=500);wild(s,'waves',brk,.4,far=.25,low=150);wild(s,'birds',brk2,.3,far=.4,low=1200)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);s.b['fx']*=.6;x=s.bus('vox');s.put('air',echo(x,3*s.st,.36)*.3+room(x,1.6)*.2+echo(s.b['keys'],3*s.st,.35)*.25+room(s.b['keys'],1.2)*.18+room(s.b['sax'],1.8)*.4+echo(s.b['sax'],4*s.st,.3)*.25+room(s.b['vib'],2.)*.4+room(s.b['snare'],.7)*.22+room(s.bus('perc'),.6)*.2,0)
    s.want=[-6.5,-4.2,-6.3,-9.,-11.5,-15.5,-19.5,-23,-27];s.falls=[(s.at(brk,0),s.at(brk+4,0),.42),(s.at(brk,0),s.at(drop2-1,0),.6),(s.at(brk2,0),s.at(drop3-1,0),.5)];return master(s,dict(kick=.95,snare=.28,roll=.3,hat=.24,perc=.4,sub=.6,bass=.3,slap=.5,keys=.68,pad=.42,vib=.3,sax=.34,vox=.5,air=.46,fx=.3,wild=.42),dict(sub=.85,bass=.5,slap=.4,keys=.38,pad=.6,vib=.2,sax=.15,air=.35,fx=.35,wild=.3),keys,-10.2)
def trance(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(138,112);own=os.path.exists(st+'/song.json');v=Lines(st,s) if own else Voice(st,s,'trance');root=v.key;base=24+root;base+=12 if hz(base)<42 else 0;print('key',root,'phrases',len(v.P))
    K=kick(max(50,hz(base) if hz(base)<60 else 51),.12,240,.8,2.9);C=clap(.13);HH=hat(.016,8800);HO=hat(.085,7400);RD=one('ride');keys=[];drop,brk,b2,drop2,brk2,drop3,out=16,36,56,60,80,88,108;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out
    for b in range(112):
        quiet=brk<=b<drop2-4 or brk2<=b<drop3-2;last=b in(drop-1,drop2-1,drop3-1);build=0<drop2-b<=4 or 0<drop3-b<=2
        if not quiet and not last and not build:
            for k in(0,4,8,12):
                if b%8==7 and k==12 and b>4:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(2,6,10,14):s.put('hat',HO,s.at(b,k),.62 if b>=4 else .4,.1)
            if b>=4:
                for k in(4,12):s.put('snare',C,s.at(b,k),.75)
                for k in range(16):s.put('hat',HH,s.at(b,k),(.18,.3)[k%2]*(.8+.4*rng.random()),-.2)
            if A(b) and b>=drop2:[s.put('hat',RD,s.at(b,k),.42,.3) for k in(0,2,4,6,8,10,12,14)]
            if b%8==7:[s.put('snare',C,s.at(b,k),.35+.1*j) for j,k in enumerate((10,12,13,14,15))]
        for d in(drop,drop2,drop3):rise(s,d,b,C,.5)
    prog=[(0,(0,3,7,12)),(-4,(0,4,7,12)),(3,(0,4,7,12)),(-2,(0,4,7,12))];P=lambda b:prog[(b//2)%4]
    # the bass rolls in the three sixteenths between the kicks, tight and plucked
    nt=[(s.at(b,k),int(.82*s.st),base+P(b)[0]+(12 if k%4==3 and b%2 else 0),None,.75 if k%4==2 else .5) for b in range(4,112) if A(b) or b<drop-1 or b>=out for k in range(16) if k%4];sub,mid=bassline(s,nt,'roll');s.put('sub',sub,0)
    if own:s.put('bass',fsyn(s,[(a,l,m,.5+.5*c*min(1,a/s.at(drop,0))) for a,l,m,g,c in nt],'pluck',(140,1900),.05),0,1.);s.put('bass',f(mid,'low',420,2),0,.5)
    else:s.put('bass',f(mid,'low',1400,2),0)
    # the melody that the whole record waits for: first as small bells, then as a wall of saws
    M=[(0,3,12),(3,3,15),(6,4,19),(10,3,17),(13,3,15),(16,3,14),(19,3,12),(22,6,10),(28,4,12)],[(0,3,15),(3,3,14),(6,4,12),(10,3,10),(13,3,7),(16,3,10),(19,3,14),(22,6,17),(28,4,14)]
    up=60 if root<4 else 48
    def lead(b0,bus,g,wall,o=1.):
        for j in range(4):
            r=P(b0+2*j)[0]
            for k,l,m in M[j%2]:
                q=min((m+e for e in(-1,0,1,-2,2)),key=lambda z:(0 if (z)%12 in(0,2,3,5,7,8,10) else 9)+abs(z-m))
                i=s.at(b0+2*j,k,0)
                if wall:s.put(bus,sup([root+up+q,root+up+q-12],l*s.st/R*.98,.014,7,(2500+3500*o,2200+5200*o),.8,b0+k,.03),i,g)
                else:s.put(bus,inst('kal',root+up+q,.9),i,g,(-.35,.35)[k%2])
    if own:
        A_l=[]
        def lead(b0,bus,g,wall,o=1.):
            for j in range(4):
                for k,l,m in v.song[((b0+2*j)//2)%4]:
                    if wall:A_l.append((s.at(b0+2*j,k,0),int(l*s.st*.97),m+12,o,g))
                    else:s.put(bus,inst('kal',m+12,.9),s.at(b0+2*j,k,0),g,(-.35,.35)[k%4//2])
    lead(8,'bell',.5,0);lead(brk+4,'bell',.55,0);lead(b2-8,'lead',.42,1,.15);lead(brk2,'lead',.45,1,.2)
    lead(drop+4,'lead',.6,1,.45);lead(drop+12,'lead',.65,1,.55)
    for b in range(drop2,brk2-4,8):lead(b,'lead',.8,1,.75)
    for b in range(drop3,out-4,8):lead(b,'lead',.85,1,1.)
    if own:
        A_l.sort();N1=[(a,l,m,.25+.75*o) for a,l,m,o,g in A_l];gg=np.zeros(s.n,np.float32)
        for a,l,m,o,g in A_l:gg[a:a+l+400]=g
        gg=np.convolve(gg,np.ones(400)/400,'same');s.put('lead',fsyn(s,N1,'wall',(900,9500),.9,slide=.012)*gg+.7*fsyn(s,[(a,l,m-12,q) for a,l,m,q in N1],'wall',(700,7000),.9,slide=.012)*gg,0,1.)
    # chords cut by a gate in sixteenths, opening and closing over eight bars
    gate=[1,0,1,1,0,1,1,0,1,0,1,1,0,1,1,1];env16=np.repeat(gate,int(s.st)+1).astype(float);env16=np.convolve(env16,np.ones(260)/260,'same')
    for b in range(0,112):
        if b in(drop-1,drop2-1,drop3-1):continue
        r,q=P(b);ch=chord(root,[r+m for m in q]);n=int(16*s.st)
        if (A(b) or 8<=b<drop) :o=.25+.6*(b%16)/16;x=sup(ch,n/R,.012,5,(500+2500*o,700+3000*o),1.,b,.01);e=env16[:n] if len(env16)>=n else np.pad(env16,(0,n-len(env16)));s.put('gate',x*e,s.at(b,0),.6)
        if (brk<=b<drop2-1 or brk2<=b<drop3-1 or b<4) and b%2==0:s.put('pad',sup([m-12 for m in ch]+ch[1:3],2*n/R*.99,.012,7,(350,900+2600*max(0,(b-brk)/(drop2-brk) if b<drop2 else .8)),.8,b,.3),s.at(b,0),.8)
        if A(b) or b>=drop2-8 and b<drop2-1:
            for k in range(16):
                if (k*5+b)%4!=1:m=ch[(k*3+b)%4]+(12 if k%4==2 else 0);t=np.arange(int(.12*R))/R;w=saw(hz(m)*t)+.6*saw(hz(m)*1.006*t);s.put('arp',svf(w,900+3800*np.exp(-t/.04),1.6)[0]*np.exp(-t/.05)*np.minimum(1,(t[-1]-t)/.01),s.at(b,k),.3,(-.5,.5)[k%2])
    # the singer has the break for herself, her best lines come back over the peaks
    v.sing(0,8 if own else 12,0,.75,2);b=brk+4 if own else brk;i=0
    while b<drop2-5:
        if own:v.two=b>=brk+12
        b+=int(np.ceil(v.sing(i,b,0,1.1,3)+.35));i+=1
    b=brk2
    if own:v.two=True;v.sing(3,drop3-2,0,1.05)
    while b<drop3-3:b+=int(np.ceil(v.sing(i,b,0,1.05,2)+.3));i+=1
    v.two=False
    for j,b in enumerate([b for b in range(drop,out-2,4) if A(b) and A(b+2)]):v.two=b>=drop3;v.sing(j,b+(0 if b<brk else 2),0,.9,1.9)
    if own:[v.sing(0,b,0,.95) for b in range(drop3,out-3,4)]
    an=[(16,12),(16,15),(16,14),(16,10),(16,12),(16,19),(32,17)];s.put('angel',angel([(l,m+root+up) for l,m in an],s.st),s.at(brk+8,0),.8);s.put('angel',angel([(l,m+root+up) for l,m in an],s.st,9),s.at(drop3+4,0),.4)
    wild(s,'waves',brk,.4,far=.25,low=150);wild(s,'birds',0,.3,far=.3,low=1200);wild(s,'thunder',drop2-2,.6,far=.3,low=50,sec=6);wild(s,'whale',brk2,.4,far=.6,low=200)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st,.42)*.4+room(x,2.2)*.3+echo(s.bus('lead'),3*s.st,.42)*.45+room(s.b['lead'],1.8)*.25+echo(s.bus('bell'),3*s.st,.5)*.6+room(s.b['bell'],2.2)*.4+echo(s.b['arp'],3*s.st,.45)*.4+room(s.b['pad'],1.8)*.25+room(s.b['snare'],.6)*.15,0)
    s.falls=[];s.lifts=[(s.at(brk,0),s.at(drop2-4,0),2.),(s.at(drop2-4,0),s.at(drop2-1,0),2.6),(s.at(brk2,0),s.at(drop3-1,0),2.)];s.want=[-9.,-7.,-8.5,-9.5,-10.,-11.5,-13.5,-15.5,-19];return master(s,dict(kick=1.,snare=.36,roll=.5,hat=.28,sub=.42,bass=.36,lead=.8,gate=.46,pad=.55,arp=.36,bell=.5,angel=.42,vox=.66,air=.6,fx=.45,wild=.4),dict(sub=.95,bass=.7,lead=.45,gate=.6,pad=.4,arp=.3,bell=.2,angel=.4,air=.5,fx=.4,hat=.12,wild=.3),keys,-9.8)
def progressive(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(124,104,.52);v=Voice(st,s,'progressive');root=v.key;base=24+root;base+=12 if hz(base)<42 else 0;print('key',root,'phrases',len(v.P))
    K=kick(max(48,hz(base) if hz(base)<60 else 50),.16,180,.5,2.3);C=clap(.1);HH=hat(.018,8400);HO=hat(.08,7400);RM=one('stick');keys=[];drop,brk,b2,drop2,brk2,drop3,out=20,44,56,60,80,84,100;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out
    for b in range(104):
        quiet=brk<=b<b2 or brk2<=b<drop3-1;last=b in(drop-1,drop2-1,drop3-1)
        if not quiet and not last:
            for k in(0,4,8,12):
                if b%16==15 and k>=8 or b in(b2+2,) and k>4:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(2,6,10,14):s.put('hat',HO,s.at(b,k),min(.5,.25+b*.03),.15)
            if b>=8:[s.put('snare',C,s.at(b,k),.5) for k in(4,12)]
        if not last:
            for k in range(16):s.put('hat',one(('shd','shu')[k%2]),s.at(b,k),(.34 if k%4==2 else .2)*(.8+.4*rng.random())*(.5 if quiet else 1),-.35)
        if b>=8 and not last:                                          # light hands in loops of three and five, so the pattern breathes for a long time
            for k in range(16):
                z=b*16+k
                if z%6==3:s.put('perc',one('bongoh'),s.at(b,k),.3*(.7+.5*rng.random())*(.5 if quiet else 1),.45)
                if z%10==7:s.put('perc',one('dar2'),s.at(b,k),.35*(.7+.5*rng.random())*(.5 if quiet else 1),-.45)
                if A(b) and z%14==11:s.put('perc',RM,s.at(b,k),.35,.2)
        for d in(drop,drop2,drop3):rise(s,d,b,C,.3)
    prog=[(0,(0,3,7,14)),(0,(0,3,7,10)),(-4,(0,4,7,14)),(-2,(0,4,7,14))];P=lambda b:prog[(b//4)%4]
    L=[(2,1.6,0,.6),(3,.9,0,.4),(6,1.6,0,.6),(7,.9,12,.6),(10,1.6,0,.6),(11,.9,0,.4),(14,1.6,-2,.6),(15,.9,0,.5)]
    nt=[(s.at(b,a),int(l*s.st*.9),base+P(b)[0]+m,None,c) for b in range(8,104) if A(b) or b<drop-1 or b>=out for a,l,m,c in L];sub,mid=bassline(s,nt,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',900,2),0)
    # one arp for the whole journey; its mouth opens over sixty-four bars and closes again
    pat=[0,2,1,3,2,0,3,1,0,3,2,1,3,0,2,3];n=s.n;w=np.zeros(n);cut=np.zeros(n)+300;ag=np.zeros(n)
    def op(b):return (.05+.5*b/drop) if b<drop else .5+.35*(b-drop)/(brk-drop) if b<brk else .12+.8*((b-brk)/(drop2-brk))**1.5 if b<drop2 else .7+.3*np.sin((b-drop2)/20*np.pi) if b<brk2 else .3+.6*(b-brk2)/4 if b<drop3 else 1.-.5*(b-drop3)/20
    for b in range(0,104):
        if b in(drop-1,drop2-1,drop3-1):continue
        ch=chord(root,[P(b)[0]+m for m in P(b)[1]])
        for k in range(16):
            if (k*3+b//8)%8==5:continue
            i=s.at(b,k);e=min(n,i+int(s.st*.95));t=np.arange(e-i)/R;m=ch[pat[(k+b//4)%16]]+(12 if k in(3,10) else 0);x=saw(hz(m)*t)+.8*saw(hz(m)*1.007*t+.3)+.5*np.sign(np.sin(2*np.pi*hz(m-12)*t));w[i:e]+=x*np.minimum(1,np.minimum(t/.002,(t[-1]-t)/.008));o=op(b+k/16);cut[i:e]=220+(400+6200*max(0,o)**1.6)*np.exp(-t/(.05+.14*o))+900*o
    lo,ba=svf(w/3,cut,2.2);s.put('arp',drive(lo+.25*ba,1.6),0,1)
    for b in range(0,104,2):
        if b in(drop-2,):continue
        ch=chord(root,[P(b)[0]+m for m in P(b)[1]]);o=op(b);s.put('pad',sup([m-12 for m in ch]+[ch[2]],2*16*s.st/R*.99,.011,7,(260+500*o,320+(1100 if A(b) else 2600)*o),.8,b,.4),s.at(b,0),.8)
        if (brk<=b<drop2-1 or drop3<=b<out) :[s.put('str',inst('ens',m,2*16*s.st/R*.97,.4),s.at(b,0),.4,p) for m,p in zip(ch,(-.4,-.1,.2,.4))]
        if A(b) or b>=brk:
            for k,j in((4,3),(11,1),(20,2),(27,3)):s.put('plk',inst('pno',ch[j]+12,.5,.1),s.at(b,k),.42,(-.45,.45)[k%2])
    v.sing(0,8,0,.55,2);v.sing(1,14,0,.6,2);b=brk;i=0
    while b<drop2-3:b+=int(np.ceil(v.sing(i,b,0,1.05,3)+.4));i+=1
    for j,b in enumerate(range(brk2,drop3-1,2)):v.sing(j+i,b,0,1.,1.8)
    for j,b in enumerate([b for b in range(drop+4,out-3,8) if A(b) and A(b+2)]):v.sing(j,b,0,.85,2.4)
    s.put('angel',angel([(16,root+(60 if root<6 else 48)+m) for m in(12,14,15,10,12,7)],s.st),s.at(brk+4,0),.5)
    wild(s,'stream',0,.38,far=.2,low=450);wild(s,'waves',brk,.42,far=.25,low=150);wild(s,'birds',brk+4,.28,far=.4,low=1200);wild(s,'whale',drop2-4,.4,far=.6,low=200);wild(s,'crickets',brk2,.25,far=.2,low=1500)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);s.b['fx']*=.7;x=s.bus('vox');s.put('air',echo(x,3*s.st,.48,8)*.45+room(x,2.4)*.3+echo(s.b['arp'],3*s.st,.42)*.35+room(s.b['arp'],1.4)*.12+echo(s.b['plk'],3*s.st,.55,8)*.7+room(s.b['plk'],2.)*.3+room(s.b['pad'],1.6)*.2+room(s.b['snare'],.8)*.2+room(s.b['perc'],1.)*.3,0)
    s.falls=[(s.at(brk,0),s.at(brk+6,0),.32),(s.at(brk,0),s.at(drop2-1,0),.5),(s.at(brk2,0),s.at(drop3-1,0),.42)];return master(s,dict(kick=1.02,snare=.32,roll=.3,hat=.3,perc=.5,sub=.66,bass=.44,arp=.36,pad=.26,plk=.26,angel=.3,vox=.56,air=.48,fx=.4,wild=.42,**{'str':.28}),dict(sub=.95,bass=.6,arp=.35,pad=.6,plk=.2,air=.45,fx=.35,wild=.3,angel=.35,**{'str':.4}),keys,-10.)
def drop_(hi=1500,lo=520,sec=.11):
    """one drop of water, calculated"""
    n=int(sec*R);t=np.arange(n)/R;fr=lo+(hi-lo)*(t/sec)**2.2;return np.sin(2*np.pi*np.cumsum(fr)/R)*np.exp(-t/.035)*np.minimum(1,t/.002)
def minimal(st,seed=1):
    global rng;rng=np.random.default_rng(seed);s=Song(130,96,.58);v=Voice(st,s,'minimal');root=v.key;base=24+root;base+=12 if hz(base)<42 else 0;print('key',root)
    K=kick(max(49,hz(base) if hz(base)<60 else 51),.09,200,.6,2.6,.3);C=clap(.06);RM=one('stick');HH=hat(.012,9000);HO=hat(.05,7800);keys=[];drop,brk,b2,drop2,brk2,drop3,out=16,40,44,48,68,72,92;A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out;D=[drop_(1500*q,520*q) for q in(.8,1.,1.25,1.6)]
    for b in range(96):
        quiet=brk<=b<b2 or brk2<=b<drop3-1;last=b in(drop-1,drop2-1,drop3-1)
        if not quiet and not last:
            for k in(0,4,8,12):
                if b%8==7 and k==12:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(4,12):s.put('snare',C if b>=8 else RM,s.at(b,k)+int(.012*R),.6);s.put('snare',RM,s.at(b,k)+int(.012*R),.4,.15)
        if not last:
            for k in range(16):
                z=b*16+k;ph=b//8                                      # every eight bars one small thing changes
                if b>=2 and k%4==2 and not quiet:s.put('hat',HO,s.at(b,k),.5,.1)
                if b>=4 and (z+ph)%3!=0:s.put('hat',HH,s.at(b,k),.26*(.7+.6*rng.random()),-.25)
                if z%5==(2+ph)%5:s.put('perc',one('clave' if ph%2 else 'bongoh2'),s.at(b,k),.32*(.7+.5*rng.random()),.5)
                if z%7==(3+ph)%7 and b>=8:s.put('perc',one('conga'),s.at(b,k),.34*(.7+.5*rng.random()),-.5)
                if z%11==6:s.put('water',D[(z//11)%4],s.at(b,k),.5,(-.6,.6)[(z//11)%2])
                if A(b) and z%9==5 and ph%2:s.put('perc',one('guiro'),s.at(b,k),.25,.3)
        for d in(drop,drop2,drop3):
            if d-b==1:[s.put('roll',D[k%4],s.at(b,k),.3+.05*k,(-.5,.5)[k%2]) for k in range(0,12)]
    # rubber: two or three notes between the kicks, one of them slides
    L=[[(2,1,0,None,.7),(3,2,0,None,.9),(7,1,12,None,.8),(10,2,3,0,.9),(14,1,0,None,.6)],[(2,1,0,None,.7),(3,2,0,None,.9),(6,1,0,None,.5),(9,2,-2,None,.8),(11,1,0,-2,.9),(14,2,12,0,.9)],[(3,2,0,None,.9),(7,1,0,None,.6),(10,1,12,None,.9),(11,2,10,12,.8)]]
    nt=[(s.at(b,a),int(l*s.st*.8),base+m,None if g is None else base+g,c) for b in range(4,96) if A(b) or b<drop-1 or b>=out for a,l,m,g,c in L[(b//8+(b%4==3))%3]];sub,mid=bassline(s,nt,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',620,2),0)
    # bubbles: a small round pluck that jumps from side to side
    for b in range(6,96):
        if last_(b,(drop,drop2,drop3)):continue
        o=.3+.7*((b%24)/24)
        for k in range(16):
            z=b*16+k
            if z%6==1 or z%16==(7 if b//8%2 else 12):
                t=np.arange(int(.13*R))/R;m=root+(60 if root<6 else 48)+(0,3,7,10,12)[(z//3+b//8)%5];x=np.sin(2*np.pi*hz(m)*t+2.4*o*np.sin(2*np.pi*hz(m)*2*t)*np.exp(-t/.03))*np.exp(-t/.045);s.put('bub',x*np.minimum(1,(t[-1]-t)/.01),s.at(b,k),.6,(-.5,.5)[(z//6)%2])
        if b>=drop2 and A(b) and b%4==2:[s.put('stab',inst('fmp',m,.25,.05),s.at(b,k),.4,p) for k in(6,9) for m,p in zip(chord(root,(0,3,7,10)),(-.3,-.1,.1,.3))]
    # one tiny line, spoken; no singing in this record
    v.say(0,8,0,.7);v.say(1,12,0,.8)
    for j,b in enumerate(range(brk,drop2-1)):v.say(j,b,0,1.)
    for j,b in enumerate(range(brk2,drop3-1)):v.say(j+1,b,0,1.)
    for j,b in enumerate([b for b in range(drop+3,out,4) if A(b)]):
        v.say(j,b,0,.9)
        if j%2:[v.cut(1,b-2,k,1.3,q,.5,p) for k,q,p in((6,0,-.5),(9,0,.5),(14,-5,0))]
    wild(s,'stream',0,.4,far=.15,low=600);wild(s,'frogs',drop,.2,far=.3,low=600);wild(s,'rain',brk,.45,far=.2,low=400);wild(s,'frogs',brk2,.4,far=.3,low=500);wild(s,'crickets',drop3,.2,far=.2,low=1800)
    fx(s,[drop,drop2,drop3],[drop,brk,drop2,drop3,out]);s.b['fx']*=.45;x=s.bus('vox');s.put('air',echo(x,3*s.st,.4)*.35+room(x,.5)*.1+echo(s.b['bub'],3*s.st,.5,8)*.6+echo(s.b['water'],5*s.st,.45,6)*.5+room(s.b['perc'],.35)*.15+room(s.b['snare'],.25)*.12+echo(s.bus('stab'),3*s.st,.4)*.4,0)
    s.want=[-5.5,-4.4,-9.5,-13,-14,-15,-16.5,-17,-20];s.falls=[(s.at(brk,0),s.at(drop2-1,0),.42),(s.at(brk2,0),s.at(drop3-1,0),.42)];return master(s,dict(kick=1.08,snare=.36,roll=.4,hat=.34,perc=.8,water=.36,sub=.62,bass=.44,bub=.42,stab=.26,vox=.66,air=.42,fx=.35,wild=.36),dict(sub=.95,bass=.5,bub=.15,air=.4,fx=.4,wild=.3,stab=.3),keys,-10.)
# ---- minimal that never sleeps (30 December, his words: "too smooth, too much chill out, forbidden"): tension, dry hands, a surprise every eight bars. Needs no song from the model.
HYPNO=dict(
 awake=dict(root=29,clap=.5,sw=.57,bass=[[(2,1,0,None,.7),(3,1.6,0,None,1.),(6,1,0,None,.6),(7,2,1,0,1.),(10,1,0,None,.7),(11,1,12,None,.9),(14,2,-2,0,.8)],[(2,1,0,None,.7),(3,1.6,0,None,1.),(6,1,0,None,.6),(7,1,0,None,.8),(9,2,3,1,1.),(13,1,1,None,.8),(14,2,0,1,.9)]],loop=5,mot=(0,1,7,0,3),hands=(('conga',7,3,-.45,.62),('bongoh',5,2,.45,.42),('clave',11,6,.2,.36)),voice=None),
 under=dict(root=31,clap=.35,sw=.54,bass=[[(2,1,0,None,.6),(3,1,0,None,1.),(5,1,0,None,.4),(6,1,0,None,.9),(7,1,0,None,.5),(10,1,0,None,.7),(11,1,0,None,1.),(14,1,0,None,.6),(15,1,1,None,1.)],[(2,1,0,None,.6),(3,1,0,None,1.),(5,1,0,None,.4),(6,1,0,None,.9),(7,1,0,None,.5),(9,1,6,None,.9),(10,3,0,6,1.),(14,1,0,None,.6),(15,1,-1,None,1.)]],loop=7,mot=(0,6,0,1,0,12,7),hands=(('dar2',7,5,-.5,.55),('stick',5,1,.5,.42),('anvil',13,9,.15,.16)),voice=None),
 rain=dict(root=33,sw=.6,bass=[[(3,3,0,None,1.),(7,1,0,None,.6),(10,1,3,None,.8),(11,2.5,0,3,1.),(15,1,-2,None,.7)],[(3,3,0,None,1.),(7,1,0,None,.6),(10,1,12,None,.9),(11,1,10,None,.8),(13,2.5,0,10,1.)]],loop=3,mot=(0,3,1),hands=(('conga',5,3,-.5,.6),('quinto',7,4,.5,.5),('cow',11,7,.25,.24)),voice=None),
 atom=dict(root=30,clap=.3,sw=.5,bass=[[(1,1,0,None,.5),(3,1,0,None,1.),(5,1,0,None,.5),(7,1,0,None,1.),(9,1,0,None,.5),(11,1,7,None,.9),(13,1,0,None,.5),(15,1,0,None,1.)],[(1,1,0,None,.5),(3,1,0,None,1.),(5,1,0,None,.5),(7,1,1,None,1.),(9,1,0,None,.5),(11,1,0,None,.9),(13,2.5,8,0,1.)]],loop=9,mot=(7,0,8,0,12,1),hands=(('bongoh2',3,1,.45,.34),('tmm',9,5,-.4,.4),('clave',7,3,-.2,.3)),voice=None),
 older=dict(root=32,clap=.6,sw=.62,bass=[[(3,1,0,None,1.),(4.5,1.2,0,None,.6),(7,2,-5,0,.9),(10,1,0,None,.7),(11,1,0,None,1.),(14.5,1.3,3,None,.9)],[(3,1,0,None,1.),(6,3,12,0,1.),(10,1,0,None,.7),(11,1,10,None,.9),(13,2.5,-2,3,1.)]],loop=6,mot=(0,10,3,0,7),hands=(('conga',7,5,-.5,.6),('dar1',5,2,.45,.46),('guiro',13,8,.2,.3)),voice=None))
def hypno(name,seed=1):
    global rng;rng=np.random.default_rng(seed);q=HYPNO[name];s=Song(132,96,q['sw']);base=q['root'];root=base%12;H=speak(name,s.st);H=[(lambda d:.8*x+.45*d[:,:x.shape[1]])(dark(x)) for x in H] if q['voice']=='dark' else H
    drop,brk,drop2,brk2,drop3,out=8,32,36,60,66,92;tops=(drop,drop2,drop3);A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out;quiet=lambda b:brk<=b<drop2 or brk2<=b<drop3
    K=kick(max(48,hz(base)),.12,240,.75,3.2,.34);C=clap(.07);RM=one('stick');HH=hat(.014,8600);HO=hat(.06,7400);keys=[];hole=lambda b,k:last_(b,tops) and k>=8 or b%16==15 and k>=12 and not quiet(b)
    for b in range(96):
        for k in range(16):
            z=b*16+k;ph=b//8;off=hole(b,k)
            if k%4==0 and not quiet(b) and not off:i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            if b%8==5 and k==14 and A(b):s.put('kick',K,s.at(b,k),.6)
            if off:continue
            if k in(4,12) and not quiet(b):i=s.at(b,k)+int(.008*R);s.put('snare',C,i,q.get('clap',.8));s.put('snare',RM,i,.6,.12)
            if k%4==2 and not quiet(b):s.put('hat',HO,s.at(b,k),.62,.1)
            if b>=2 and (z+ph)%3!=0:s.put('hat',HH,s.at(b,k),(.28,.4)[z%5==1]*(.75+.5*rng.random()),-.25)
            if b>=4:s.put('hat',one('shd'),s.at(b,k),(.12,.1,.24,.14)[k%4],.4)
            for j,(i,n,o,pan,g) in enumerate(q['hands']):                # loops of 5, 7, 11 and 13 steps against the 16 of the bar: it never repeats, it pulls
                if b>=j*4 and z%n==(o+ph)%n:s.put('perc',one(i,1-.03*(z//n%3)),s.at(b,k),g*(.7+.5*rng.random()),pan)
            if A(b) and ph%2 and z%16 in(7,10,15):s.put('perc',one('tmm'),s.at(b,k),.3+.1*(k==15),-.2)
        for d in tops:rise(s,d,b,RM if d!=drop3 else C,.42)
    nt=[]
    for b in range(96):
        if quiet(b):continue
        for a,l,m,g,c in q['bass'][b%4==3 or (b//8)%4==3 and b%2]:
            if hole(b,a) or b<4 and a>8:continue
            nt.append((s.at(b,a),int(l*s.st*.86),base+m,None if g is None else base+g,min(1,c*(.55+.5*((b%16)/16)) if b<drop3 else c)))
    sub,mid=bassline(s,nt,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',950,2),0)
    # the bubble: one short metal pluck, a loop that is not as long as the bar; it opens over sixteen bars and shuts
    for b in range(4,94):
        o=((b-4)%16)/15
        for k in range(16):
            z=b*16+k
            if hole(b,k) or z%q['loop'] not in(0,2):continue
            m=root+48+(12 if root<5 else 0)+q['mot'][(z//q['loop'])%len(q['mot'])];t=np.arange(int(.12*R))/R;x=np.sin(2*np.pi*hz(m)*t+(1.2+3.6*o)*np.sin(2*np.pi*hz(m)*2.76*t)*np.exp(-t/.025))*np.exp(-t/(.022+.03*o));s.put('bub',x*np.minimum(1,(t[-1]-t)/.01),s.at(b,k),(.5 if z%q['loop'] else .75),(-.55,.55)[(z//q['loop'])%2])
    # the pressure: two tones a half step apart that lean upwards before every peak and stop dead
    for a,d in((drop-4,drop),(brk,drop2),(brk2,drop3),(20,24),(48,52),(80,84)):
        n=int((d-a)*16*s.st-(s.st*8 if d in tops else 0));t=np.arange(n)/n;m=root+48+7*t**2.2;ph=np.cumsum(hz(m))/R;w=np.stack([saw(ph)+saw(ph*1.0595),saw(ph*1.004)+saw(ph*1.055)]);w=np.stack([svf(c,300+3800*t**2,3.)[0] for c in w]);gt=np.repeat([1,.25,.7,.25],int(s.st));gt=np.convolve(np.resize(gt,n),np.ones(300)/300,'same');s.put('press',w*gt*t**.9*np.minimum(1,(n-np.arange(n))/400),s.at(a,0),.5 if d in tops else .3)
    st=[sup(chord(root,ms),.16,.008,5,(2800,500),1.4,3,.03) for ms in((0,3,6),(1,5,8))]
    for b in range(drop,out):
        if A(b) and b>=16 and b%4 in(1,3):s.put('stab',st[b%8==7],s.at(b,(6,11)[b%8==3]),.6,(-.25,.25)[b%8==3])
    # the voice: near, short, and thrown into the holes
    say=lambda i,b,k=0,g=1.:s.put('vox',H[i%4],s.at(b,k),g*1.15)
    def cut(i,b,k,l,g=.6,p=0.):x=H[i%4][:,:int(l*s.st)].copy();x[:,-300:]*=np.linspace(1,0,300);s.put('vox',x,s.at(b,k),g,p)
    say(0,2);say(1,6)
    for j,b in enumerate(range(brk,drop2)):say(j,b)
    for j,b in enumerate(range(brk2,drop3)):say(j,b)
    for j,b in enumerate([b for b in range(drop+2,out,4) if A(b)]):
        say(j,b,0,.95)
        if j%2:[cut(j,b+1,k,1.5,.55,p) for k,p in((3,-.6),(6,.6),(9,-.6),(11,.6))]
    wild(s,dict(under='storm',rain='rain').get(name,'thunder'),brk,.5,far=.2,low=90);wild(s,'thunder',drop3-1,.5,far=.2,low=50,sec=5)
    fx(s,list(tops),[drop,24,brk,drop2,48,drop3,78,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st,.4)*.28+room(x,.35)*.1+echo(s.b['bub'],3*s.st,.45,6)*.4+echo(s.b['stab'],3*s.st,.5,7)*.6+room(s.b['perc'],.28)*.2+room(s.b['snare'],.22)*.16,0)
    # rooms: the listener is led in and out. First only kick and bass, then only bass, wood and voice, then only hands and kick without any bass
    for b0,b1,off in((20,24,('hat','snare','bub','stab')),(44,48,('perc','bub','hat','air')),(74,78,('sub','bass','bub','stab'))):
        for k in off:
            if k in s.b:x=s.b[k];i,e=s.at(b0,0),s.at(b1,0);x[:,i:e]*=.05
        if 'sub' in off:s.b['perc'][:,s.at(b0,0):s.at(b1,0)]*=1.7
    # hands on the desk: every eight bars the whole record trips, never twice the same way
    for j,b in enumerate(range(15,out,8)):
        if quiet(b) or last_(b,tops):continue
        for k,x in s.b.items():
            if k=='vox':continue
            a=s.at(b,12,0);w=int(s.st)
            if j%3==0:                                                   # a stutter: one sixteenth, then halves
                g=x[:,a-4*w:a-3*w].copy();g[:,-200:]*=np.linspace(1,0,200)
                for r in range(4):x[:,a+r*w:a+(r+1)*w]=g
                g=g[:,:w//2];g[:,-200:]*=np.linspace(1,0,200);x[:,a+3*w:a+3*w+w//2]=g;x[:,a+3*w+w//2:a+3*w+2*(w//2)]=g
            elif j%3==1:                                                 # the tape slows down and stops
                n=4*w;p=np.arange(n)-np.arange(n)**2/(2*n);g=x[:,a:a+n].copy();x[:,a:a+n]=np.stack([np.interp(p,np.arange(n),c) for c in g])*np.linspace(1,0,n)**.5
            else:x[:,a:a+4*w]*=np.interp(np.arange(4*w)%w,[0,w*.45,w*.5,w],[1,1,.04,.04])        # a gate
    # before every peak the floor is pulled away
    for d in tops[1:]:
        a,e=s.at(d-6 if d==drop3 else d-4,0),s.at(d,0);r=np.linspace(0,1,e-a)**.6
        for k in('perc','hat','bub','stab','press'):y=s.b[k][:,a:e];s.b[k][:,a:e]=y-f(y,'low',420,2)*r
    s.want=[-5.2,-4.,-9,-12.5,-13.5,-15,-16.5,-17.5,-20.5];s.falls=[(s.at(brk,0),s.at(drop2-1,0),.24),(s.at(brk2,0),s.at(drop3-1,0),.3),(0,s.at(4,0),.7),(s.at(20,0),s.at(24,0),.8),(s.at(44,0),s.at(48,0),.75),(s.at(74,0),s.at(78,0),.85)]
    return master(s,dict(kick=1.12,snare=.46,roll=.5,hat=.4,perc=.95,sub=.72,bass=.62,bub=.4,press=.22,stab=.3,vox=.68,air=.34,fx=.4,wild=.34),dict(sub=.95,bass=.5,bub=.12,air=.45,fx=.4,wild=.3,stab=.3,press=.4,perc=.1),keys,-9.8)
# ---- electro with a melody (30 December, evening): one table row is one record. The broken 808 drums stay, everything that makes a record itself is in the row.
MACHINE=dict(
 signal=dict(base=31,kicks=((0,7,10),(0,3,7,10),(0,7,10),(0,7,10,13)),bell='cow',bells=((3,6,11),(2,6,8,11,14)),
  bass=[[(0,2,0),(3,1,12),(4,1,0),(6,1,0),(8,2,0),(11,1,12),(14,2,10)],[(0,2,0),(3,1,12),(6,2,3),(9,1,3),(10,1,15),(12,1,5),(14,1,7)],[(0,2,-4),(3,1,8),(4,1,-4),(6,1,-4),(8,2,-4),(11,1,8),(14,2,3)],[(0,2,-2),(3,1,10),(6,2,-2),(9,1,-2),(10,1,10),(12,2,2),(14,2,5)]],
  ch=((0,3,7,10),(0,3,7,14),(-4,0,3,7),(-2,2,5,9)),lead=[(0,3,12),(3,3,15),(6,4,19),(12,2,17),(14,2,15),(16,6,14),(24,2,10),(26,2,12),(28,4,14),(32,3,15),(35,3,12),(38,6,8),(46,2,10),(48,3,14),(51,3,17),(54,8,14)],keys='vib',robot=(36,43,48,51),angel=((32,67),(32,70),(32,63),(32,65)),wild=('storm','whale'),human=0),
 moon=dict(base=29,kicks=((0,3,10),(0,7,10,11),(0,3,10),(0,6,10,14)),bell='slith',bells=((0,3,7,10,13),(2,5,8,12)),
  bass=[[(0,3,0),(4,1,12),(6,2,0),(10,1,7),(11,1,10),(14,2,12)],[(0,3,-4),(4,1,8),(6,2,-4),(10,1,3),(12,2,8)],[(0,3,3),(4,1,15),(6,2,3),(10,1,10),(11,1,7),(14,2,3)],[(0,3,-2),(4,1,10),(6,2,-2),(10,1,5),(13,1,2),(14,2,-1)]],
  ch=((0,3,7,10),(-4,0,3,7),(3,7,10,14),(-2,2,5,10)),lead=[(0,6,19),(6,2,15),(8,4,12),(14,2,14),(16,6,15),(22,2,12),(24,6,8),(32,4,10),(36,2,14),(38,6,17),(46,2,19),(48,3,17),(51,3,14),(54,8,10)],keys='pno',robot=(29,41,48,56),angel=((32,65),(32,68),(32,67),(32,65)),wild=('waves','whale'),human=1),
 firefly=dict(base=28,kicks=((0,5,10),(0,3,8,10),(0,5,10,13),(0,7,10,14)),bell='agol',bells=((2,3,6,10,11),(0,4,7,12,14)),
  bass=[[(0,1,0),(1,1,0),(4,1,12),(5,1,0),(8,2,3),(11,1,12),(13,1,10),(15,1,7)],[(0,1,5),(1,1,5),(4,1,17),(5,1,5),(8,2,9),(11,1,17),(14,2,3)],[(0,1,0),(1,1,0),(4,1,12),(5,1,0),(8,2,7),(11,1,10),(13,1,12),(15,1,10)],[(0,1,-2),(1,1,-2),(4,1,10),(5,1,-2),(8,2,2),(11,1,5),(14,2,-1)]],
  ch=((0,3,7,10),(5,9,12,15),(0,3,7,14),(-2,2,5,9)),lead=[(0,3,12),(3,3,15),(6,6,19),(14,2,17),(16,4,14),(20,3,17),(23,5,21),(32,3,19),(35,3,15),(38,6,14),(46,2,12),(48,4,14),(52,3,17),(55,6,14)],keys='mar',robot=(40,52,59,64),angel=((32,64),(32,68),(32,67),(32,66)),wild=('birds','frogs'),human=1),
 billion=dict(base=33,kicks=((0,7,10),(0,6,10,14),(0,3,7,10),(0,5,7,10,13)),bell='agoh',bells=((0,3,6,10,12),(2,4,7,10,13)),
  bass=[[(0,1,0),(2,1,0),(3,2,12),(6,1,0),(7,1,0),(10,2,7),(13,1,10),(14,2,12)],[(0,1,0),(2,1,0),(3,2,12),(6,1,0),(7,1,0),(10,2,3),(13,1,5),(14,2,7)],[(0,1,5),(2,1,5),(3,2,17),(6,1,5),(7,1,5),(10,2,0),(13,1,3),(14,2,5)],[(0,1,-2),(2,1,-2),(3,2,10),(6,1,-2),(7,1,-2),(10,2,5),(13,1,2),(14,2,-1)]],
  ch=((0,3,7,10),(0,3,7,10),(0,5,8,12),(-2,2,5,10)),lead=[(0,2,24),(2,2,22),(4,2,19),(7,3,22),(12,4,19),(18,2,15),(20,2,17),(23,5,19),(32,2,20),(34,2,19),(36,2,17),(39,3,20),(44,4,17),(50,2,14),(52,2,17),(55,6,19)],keys='fmp',robot=(33,45,52,57),angel=((32,69),(32,72),(32,65),(32,67)),wild=('waves','dolphins'),human=1))
def lead(s,notes,cut=900,open_=3400):
    """one bright voice of two saws and a square with small slides and a late vibrato: the tune one remembers"""
    n=s.n;fr=np.zeros(n);gate=np.zeros(n);age=np.zeros(n);last=None
    for a,l,m in notes:
        e=min(n,a+l);k=np.arange(e-a)/R;p=np.full(e-a,float(m))
        if last is not None:p+=(last-m)*np.exp(-k/.018)
        fr[a:e]=hz(p+.13*np.sin(2*np.pi*5.3*k)*np.clip((k-.18)/.2,0,1));gate[a:e]=np.minimum(1,k/.004)*np.minimum(1,(k[-1]-k)/.03);age[a:e]=k;last=m
    fr[fr==0]=220;ph=np.cumsum(fr)/R;c=cut+open_*np.exp(-age/.16);o=[]
    for d in(.9965,1.0035):o.append(svf(.6*saw(ph*d)+.45*np.sign(np.sin(2*np.pi*ph))+.35*saw(ph*d*.5),c,1.3)[0]*gate)
    return np.stack(o)/2
def machine(name,seed=1):
    global rng;rng=np.random.default_rng(seed);q=MACHINE[name];s=Song(130,96,.52);base=q['base'];root=base%12;H=speak(name,s.st);top=60 if root<8 else 48
    drop,brk,drop2,brk2,drop3,out=8,32,40,64,72,92;tops=(drop,drop2,drop3);A=lambda b:drop<=b<brk or drop2<=b<brk2 or drop3<=b<out;quiet=lambda b:brk<=b<drop2 or brk2<=b<drop3
    K=kick(max(48,hz(base)),.32,170,.75,2.2,.62);SN=snare(188,.11,.95,6);C=clap(.13);HH=hat(.013,8800);HO=hat(.11,7400);BL=one(q['bell']);keys=[]
    RB=[]
    for h in H:y=vocode(h,q['robot'],s.st);c=f(h,'high',1700,2);RB.append(.75*y+.45*h/abs(h).max()+.5*c/abs(c).max())
    LD=[h+room(h,.4)*.15 for h in H] if q['human'] else RB
    for b in range(96):
        gone=quiet(b) or last_(b,tops)
        if not quiet(b):
            for k in q['kicks'][b%4]:
                if last_(b,tops) and k>=8:continue
                i=s.at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(4,12):
                if not(last_(b,tops) and k==12):s.put('snare',SN,s.at(b,k),1.);s.put('snare',C,s.at(b,k),.55)
            if A(b):s.put('snare',SN,s.at(b,15 if b%2 else 7),.2,.2)
        if not gone:
            for k in range(16):
                if not(b%8==7 and k>12):s.put('hat',HH,s.at(b,k),(.34,.17,.6,.2)[k%4]*(.82+.36*rng.random()),-.18)
            for k in((6,) if b%2 else (10,14)):s.put('hat',HO,s.at(b,k),.45,.22)
            for k in range(16):s.put('hat',one('shk1'),s.at(b,k),(.05,.09,.16,.09)[k%4]*(b>=4),.45)
            if b>=4:
                for k in q['bells'][b%2]:s.put('perc',BL,s.at(b,k),.3*(.75+.4*rng.random()),-.45)
            if A(b) and (b//8)%2:
                for k,g in((2,.35),(5,.5),(9,.3),(11,.5),(14,.4)):s.put('perc',one('conga' if k%2 else 'tumba'),s.at(b,k),g*(.8+.3*rng.random()),.4)
            if b%8==7:[s.put('perc',one(z),s.at(b,k),.8,p) for z,k,p in(('tmh',10,.35),('tmh',11,.35),('tmm',12,0),('tmm',13,0),('tml',14,-.35),('tml',15,-.35))]
        for d in tops:rise(s,d,b,SN,.42)
    # the bass is the leader: it moves with the kick, jumps octaves, slides into every fourth bar
    N=[]
    for b in range(96):
        if quiet(b) or last_(b,tops):continue
        for a,l,m in q['bass'][b%4]:
            if b>=drop3 and b%8>=4 and a in(3,6):m+=12
            N.append((s.at(b,a),int(l*s.st*.88),base+m,None if a%7 else base+m-(5 if b%4==3 else 0) if b%4==3 else None,.55+.45*((a+b)%3==0)))
    sub,mid=bassline(s,N,'roll');s.put('sub',sub,0);s.put('bass',mid,0);W=[(a,l,m+12,g,c) for a,l,m,g,c in N if a>=s.at(drop2,0)];s.put('bass',bassline(s,W,'warp')[1],0,.4,.12)
    r0=root+top
    for b in range(2,96):
        if last_(b,tops):continue
        c=q['ch'][b%4];o=min(1,(b%16)/16+.15)
        for k in range(16):
            if (k*7+b)%5<3 and (b>=4 or k%2==0):
                t=np.arange(int(.17*R))/R;m=r0+c[(k*3+b)%4]+(12 if k%5==0 else 0);x=svf(np.sign(np.sin(2*np.pi*hz(m)*t))*.5+saw(hz(m)*1.004*t),450+4600*o*np.exp(-t/.05),1.8)[0]*np.exp(-t/.07);s.put('arp',x*np.minimum(1,(t[-1]-t)/.01),s.at(b,k),.32,(-.55,.55)[k%2])
        if A(b):
            for k in((0,3,11) if b%2==0 else (6,14)):s.put('stab',sup([r0-12+z for z in c],.2,cut=(3000,500),seed=b),s.at(b,k),.5)
        if A(b) or quiet(b):                                             # a real electric piano or vibraphone, played late and soft, so that a hand is heard in the machine
            for j,z in enumerate(c):s.put('keys',inst(q['keys'],r0+z,1.5,.2),s.at(b,2)+int((.012*j+.01*rng.random())*R),.5*(.8+.3*rng.random()),-.4+.27*j)
            if b%2:[s.put('keys',inst(q['keys'],r0+z+12,.6,.1),s.at(b,k)+int(.008*rng.random()*R),.35,p) for z,k,p in((c[2],9,.3),(c[1],11,-.3))]
        if quiet(b):s.put('pad',sup([r0-12+z for z in c],16*s.st/R,cut=(400,1200+350*(b%8)),seed=b,rel=.08),s.at(b,0),.5)
    M=[]
    for b0 in[b for b in range(16,out,4) if (24<=b<brk or b>=drop2+8 and b<brk2 or drop3<=b<out)]+[brk+4]:
        for a,l,m in q['lead']:
            if not last_(b0+a//16,tops):M.append((s.at(b0+a//16,a%16),int(l*s.st*.93),base%12+top-12+m))
    M.sort();s.put('lead',lead(s,M),0)
    x=angel(list(q['angel']),s.st);w=int(16*8*s.st);x=x[:,:w];x[:,-4800:]*=np.linspace(1,0,4800);[s.put('angel',x,s.at(b,0),.8) for b in(brk2,)]
    for j,b in enumerate((2,4,6)):s.put('vox',RB[j],s.at(b,0),1.)
    for j,b in enumerate((brk,brk+1,brk+2,brk+3)):s.put('vox',LD[j],s.at(b,0),1.1)
    for j,b in enumerate((brk2+1,brk2+3,brk2+5,brk2+6)):s.put('vox',(LD,RB)[j%2][j],s.at(b,0),1.1)
    for j,b in enumerate(b for b in range(drop+2,out,4) if A(b)):
        s.put('vox',(RB,LD)[j%2 if q['human'] else 0][j%4],s.at(b,0),1.)
        for k,p in((8,-.4),(11,.4),(14,-.2)):
            if j%2:x=RB[j%4][:,:int(1.9*s.st)].copy();x[:,-300:]*=np.linspace(1,0,300);s.put('vox',x,s.at(b+1,k),.55,p)
    wild(s,q['wild'][0],brk,.45,far=.3,low=120,sec=14);wild(s,q['wild'][1],brk2,.4,far=.5,low=300,sec=12)
    fx(s,list(tops),[drop,brk,drop2,brk2,drop3,out]);x=s.bus('vox');s.put('air',echo(x,3*s.st,.35)*.28+room(x,.7)*.12+echo(s.b['arp'],3*s.st,.45)*.45+echo(s.b['lead'],3*s.st,.42)*.5+room(s.b['lead'],1.2)*.2+room(s.b['stab'],1.)*.2+room(s.b['keys'],1.2)*.25+room(s.b['snare'],.3)*.12,0)
    a,e=s.at(20,0),s.at(24,0)                                            # a room with only drums, bell and bass: the machine breathes
    for k in('arp','stab','keys','air'):s.b[k][:,a:e]*=.08
    s.want=[-5.4,-3.8,-8.2,-11.8,-13.2,-15,-16.6,-18,-21];s.falls=[(s.at(brk,0),s.at(drop2-1,0),.36),(s.at(brk2,0),s.at(drop3-1,0),.33),(0,s.at(4,0),.8)]
    return master(s,dict(kick=1.02,snare=.6,roll=.42,hat=.3,perc=.36,sub=.68,bass=.6,arp=.3,stab=.3,keys=.4,pad=.26,lead=.56,angel=.4,vox=.72,air=.38,fx=.42,wild=.36),dict(sub=.8,bass=.45,stab=.4,arp=.2,keys=.25,pad=.5,lead=.12,air=.4,fx=.35,wild=.3),keys,-10.8)
last_=lambda b,d:any(b==q-1 for q in d)
if __name__=='__main__':
    x=dict(garage=garage,techhouse=techhouse,dnb=dnb,techno=techno,breaks=breaks,electro=electro,acid=acid,afro=afro,deep=deep,trance=trance,progressive=progressive,minimal=minimal,hypno=hypno,machine=machine,iron=lambda a,b:techno(a,b,'iron'),gravity=lambda a,b:techno(a,b,'gravity'))[sys.argv[1]](sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 1);sf.write(sys.argv[3],x,R);print(sys.argv[3],round(len(x)/R,1),'s peak',round(float(abs(x).max()),2))
