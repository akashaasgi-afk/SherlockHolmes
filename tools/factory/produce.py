#!/usr/bin/env python3
"""The producer: keeps the voice (and, if wanted, the harmony) of a song from make.py and builds the club record under it:
own drums, own bass, own arrangement, own master, exactly on the grid and in the character of the style (STYLES.md).
  python3 -m demucs -n htdemucs -d cpu -o STEMS song.wav        splits the song (demucs, MIT licence)
  python3 tools/factory/produce.py garage STEMS/htdemucs/song out.wav [seed]
Styles so far: garage, techhouse. Everything is calculated here or comes from radio/s (sources in the page footer)."""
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
    def bus(s,k):return s.b.setdefault(k,np.zeros((2,s.n)))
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
def master(s,bus,ducks,keys,loud=-10.5):
    n=s.n;d=np.ones(n);L=int(.17*R);sh=1-np.exp(-np.arange(L)/R/.055)
    for i in keys:
        if i<n:m=min(L,n-i);d[i:i+m]=np.minimum(d[i:i+m],sh[:m])
    d=np.convolve(d,np.ones(96)/96,'same');mix=np.zeros((2,n))
    for k,x in s.b.items():
        a=ducks.get(k,0);mix+=x*bus.get(k,1)*(1-a+a*d)
    q=mix[:,int(n*.3):int(n*.5)].mean(0);F=np.abs(np.fft.rfft(q))**2;fr=np.fft.rfftfreq(len(q),1/R);E=np.array([20,60,120,250,500,1000,2000,4000,8000,16000]);have=np.array([F[(fr>=a)&(fr<b)].sum() for a,b in zip(E,E[1:])]);have=10*np.log10(have/have.sum()+1e-9);want=np.array([-5,-4.5,-8,-11.5,-13,-15.5,-17,-18.5,-22.]);g=np.clip(want-have,-7,6);print('tone correction',np.round(g,1))
    c=np.sqrt(E[1:]*E[:-1]);fq=np.fft.rfftfreq(n,1/R);G=10**(np.interp(np.log(np.maximum(fq,1)),np.log(c),g)/20);mix=np.fft.irfft(np.fft.rfft(mix,axis=1)*G,n,axis=1)
    lo=f(mix,'low',120,2).mean(0);mix=f(mix,'high',120,2)+lo;mix=f(mix,'high',28,2)
    # glue: slow compression, then tape-like saturation, then a limiter that looks ahead
    e=np.sqrt(lfilter([1/4800],[1,-(1-1/4800)],(mix**2).mean(0))+1e-9);t=np.percentile(e,70)*.8;mix*=np.where(e>t,(e/t)**-.35,1);mix/=np.percentile(abs(mix),99.7);mix=np.stack([drive(c*.75,1.25) for c in mix])
    import tempfile
    a=tempfile.mktemp('.wav');sf.write(a,mix.T*.5,R,subtype='FLOAT');b=tempfile.mktemp('.wav');subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-af',f'loudnorm=I={loud}:TP=-1:LRA=7:linear=false,alimiter=limit=0.93:level=false','-ar',str(R),b],check=True);x,_=sf.read(b);os.remove(a);os.remove(b);return x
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
    say=lambda p,i,g:s.put('vox',V[:,p[0]:p[1]],i,g)
    if P:
        A=P[0];B=P[1%len(P)]
        for b in(4,8):say(B,s.at(b,0),.55)
        for b in(build,brk,brk+2):say(A,s.at(b,0),.95)
        if A[1]-A[0]<2.2*16*s.st:say(A,s.at(build+2,0),.95)
        cut=int(1.7*s.st);src=[V[:,p[0]+1200+o:p[0]+1200+o+cut].copy() for p in P[:3] for o in(0,int(.28*R))];src=[c*np.minimum(1,np.minimum(np.arange(c.shape[1]),np.arange(c.shape[1])[::-1])/300) for c in src if c.shape[1]>1000]
        up=lambda c,k:np.stack([np.interp(np.arange(0,c.shape[1],2**(k/12)),np.arange(c.shape[1]),z) for z in c]);chop=[[(5,0,0),(8,0,0),(13,1,3)],[(5,2%len(src),0),(9,1,7),(12,0,0),(15,0,0)],[(5,0,0),(8,3%len(src),0),(13,1,3)],[(4,1,0),(5,1,0),(8,0,7),(9,0,3)]]
        for b in list(range(drop,brk))+list(range(drop2,out)):
            for k,i,p in chop[b%4]:s.put('vox',up(src[i%len(src)],p),s.at(b,k),.8,(-.2,.2)[k%2])
        for b in(drop+7,drop+15,drop2+7):say(B,s.at(b,8),.75)
    fx(s,[drop,drop2],[drop,brk,drop2,out]);s.b['fx']=s.b.get('fx',s.bus('fx'))
    s.put('air',room(s.b['snare'],.35)*.22+room(s.b.get('stab',s.bus('stab')),.8)*.3,0);v=s.bus('vox');s.put('air',echo(v,3*s.st,.42)*.5+room(v,1.1)*.22,0)
    s.b['kick']=np.stack([drive(c,1.4) for c in s.b['kick']]);dr=s.b['snare'];s.b['snare']=dr+.5*np.stack([drive(c,5) for c in f(dr,'band',(180,6000),2)])
    return master(s,dict(kick=1.05,snare=.62,hat=.36,sub=.85,bass=.8,stab=.34,vox=.5,air=.5,fx=.5),dict(sub=.95,bass=.6,stab=.5,air=.55,fx=.4,hat=.12,vox=.12),keys)
quiet_=lambda b,a,c:a<=b<c
def fx(s,drops,hits):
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
        A=P[0];ln=A[1]-A[0];say=lambda p,i,g:s.put('vox',V[:,p[0]:p[1]],i,g)
        for b in(4,build,build+2,brk,brk+2):say(A,s.at(b,0),.9)
        for b in list(range(drop,brk,4))+list(range(drop2,out,4)):say(P[(b//4)%len(P)],s.at(b+(1 if ln<24*s.st else 0),8),.9)
        c=V[:,A[0]+1200:A[0]+1200+int(1.5*s.st)].copy();c*=np.minimum(1,np.arange(c.shape[1])[::-1]/300)
        for b in list(range(drop,brk))+list(range(drop2,out)):
            if b%4!=1 and b%4!=2:[s.put('vox',c,s.at(b,k),.6,p) for k,p in((3,-.3),(6,.3),(11,-.3))]
    fx(s,[drop,drop2],[drop,brk,drop2,out]);v=s.bus('vox');s.put('air',echo(v,3*s.st,.35)*.45+room(v,.6)*.15+room(s.b['snare'],.25)*.15+room(s.b['perc'],.3)*.15+echo(s.b['acid'],3*s.st,.4)*.4,0)
    s.b['kick']=np.stack([drive(c,1.4) for c in s.b['kick']])
    return master(s,dict(kick=1.05,snare=.42,hat=.3,perc=.42,sub=.75,bass=.72,acid=.2,vox=.55,air=.5,fx=.42),dict(sub=.95,bass=.55,acid=.4,air=.5,perc=.2,fx=.4),keys)
if __name__=='__main__':
    x=dict(garage=garage,techhouse=techhouse)[sys.argv[1]](sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 1);sf.write(sys.argv[3],x,R);print(sys.argv[3],round(len(x)/R,1),'s peak',round(float(abs(x).max()),2))
