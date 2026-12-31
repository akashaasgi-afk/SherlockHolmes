#!/usr/bin/env python3
"""The right feet under a good song. The model sings and plays well, but its drums often belong to another style (pop, ballad), so the style ear refuses the song.
Like redrum.py for drum and bass: singer, instruments and bass of the song stay, the drums are ours, on the exact grid, in the pattern of the style (STYLES.md, law 23), from real free sounds
(sounds/808, linn, cr78 and radio/s). Every eight bars another kick, another hat and another pair of hands; the last bar of eight is a surprise. A rest is never longer than eight bars.
  python3 tools/factory/steady.py fix song.wav even.wav BPM ; python3 -m demucs -n htdemucs -d cpu -o STEMS even.wav
  python3 tools/factory/club.py garage|breaks|electro|techno|acid|trance STEMS/htdemucs/even out.wav BPM [seed] [kit]      kit: 0 to 2, other sounds for the same style"""
import sys,os,subprocess,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import produce as P,redrum
R=P.R;_c={}
def smp(n,rate=1.):
    """a sound of the workshop (808/bd2510) or of the page (conga)"""
    k=(n,rate)
    if k not in _c:
        if '/' not in n:_c[k]=P.one(n,rate)
        else:
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/sounds/{n}.wav','-ac','1','-ar',str(int(R/rate)),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);a=np.argmax(abs(x)>.03*abs(x).max());x=x[a:]/abs(x).max();m=min(480,len(x));x[-m:]*=np.linspace(1,0,m);_c[k]=x
    return _c[k]
# sixteenths of one bar. kick: four pictures that take turns; hats: (closed, open); hands: pairs of (sound, side, two bars), upper case = loud
FOUR=((0,4,8,12),)*4
S=dict(
 garage=dict(sw=.6,kick=((0,10),(0,7,10),(0,10,15),(0,3,10)),snare=(4,12),ghost=(7,15),hat='x.XxX.x.x.XxX.xx',open=(2,6,10,14),pump=.35),
 breaks=dict(sw=.53,kick=((0,10,11),(0,2,10),(0,7,10,11),(0,3,10)),snare=(4,12),ghost=(7,9,15),hat='X.x.X.x.X.x.X.xx',open=(6,14),pump=.3),
 electro=dict(sw=.5,kick=((0,7,10),(0,3,7,10),(0,3,6,11),(0,7,10,13)),snare=(4,12),ghost=(7,15),hat='XxxxXxxxXxxxXxxx',open=(6,14),pump=.3),
 techno=dict(sw=.5,kick=FOUR,snare=(4,12),ghost=(),hat='.xXx.xXx.xXx.xXx',open=(2,6,10,14),pump=.75),
 acid=dict(sw=.5,kick=FOUR,snare=(4,12),ghost=(),hat='xxXxxxXxxxXxxxXx',open=(2,6,10,14),pump=.6),
 trance=dict(sw=.5,kick=FOUR,snare=(4,12),ghost=(),hat='x.X.x.X.x.X.x.X.',open=(2,6,10,14),pump=.7))
KITS=dict(garage=[('linn/snare-h','cr78/hihat','cr78/hihat-metal'),('808/sd2550','linn/hihat-closed-short','linn/hihat-open'),('cr78/snare-accent','808/ch','808/oh25')],
 breaks=[('sn1','hc1','ho'),('linn/snare-l','linn/hihat-closed-long','linn/hihat-open'),('sn2','hc2','ho')],
 electro=[('808/sd5025','808/ch','808/oh25'),('808/sd2550','cr78/hihat','808/oh25'),('linn/snare-l','808/ch','cr78/hihat-metal')],
 techno=[('808/cp','808/ch','808/oh25'),('808/cp','cr78/hihat-metal','linn/hihat-open'),('linn/snare-l','808/ch','ho')],
 acid=[('808/cp','808/ch','808/oh25'),('linn/snare-h','cr78/hihat','808/oh25'),('808/cp','linn/hihat-closed-short','linn/hihat-open')],
 trance=[('808/cp','linn/hihat-closed-short','linn/hihat-open'),('808/cp','808/ch','808/oh25'),('linn/snare-h','cr78/hihat','ho')])
HANDS=dict(
 garage=[[('linn/stick-h',.35,'...x..x....x..x....x..x...x..xx.'),('cr78/tamb-short',-.4,'....X.......X.......X.......X...')],[('cr78/bongo-h',.4,'..x..x....x..x.x..x..x....x.xx..'),('cr78/bongo-l',-.3,'x......x......x.x......x...x....')],[('808/cb',.2,'......x..x............x..x....x.'),('808/ma',-.45,'xxXxxxXxxxXxxxXxxxXxxxXxxxXxxxXx')]],
 breaks=[[('conga',-.4,'..x..xX...x..xx...x..xX..x.x..Xx'),('quinto',.4,'x.....x...x.....x..x..x...x...x.')],[('linn/tamb',.4,'..X...X...X...X...X...X...X...Xx'),('cow',-.3,'X..x..X.....X...X..x..X...x.X...')],[('cr78/guiro-short',.45,'x..xx.x.x..xx.x.x..xx.x.x..xx.x.'),('linn/conga-m',-.35,'......xX......xx......xX..x...xx')]],
 electro=[[('808/cb',-.35,'...x..x....x......x...x.x..x..x.'),('808/ma',.4,'xxXxxxXxxxXxxxXxxxXxxxXxxxXxxxXx')],[('808/cl',.4,'x..x..x...x.x...x..x..x...x.x...'),('808/hc25',-.3,'......x...xx..........x...xx..x.')],[('808/rs',.3,'..x..x....x..x....x..x...xx..x..'),('808/mt25',-.4,'..............x..............xx.')]],
 techno=[[('808/rs',.4,'...x..x..x..x.....x..x..x..x..x.'),('808/lt25',-.35,'......x.......x.......x...x...x.')],[('808/ma',.4,'xxXxxxXxxxXxxxXxxxXxxxXxxxXxxxXx'),('linn/ride',-.25,'X...X...X...X...X...X...X...X...')],[('linn/conga-l',-.35,'..x..x..x..x..x...x..x..x..x..x.'),('808/cl',.45,'....x.....x.......x.....x.....x.')]],
 acid=[[('808/rs',.35,'...x..x....x..x...x..x....x..x..'),('cr78/tamb-short',-.4,'..X...X...X...X...X...X...X...X.')],[('conga',-.4,'..x..xX...x..xx...x..xX..x.x..Xx'),('808/ma',.4,'xxXxxxXxxxXxxxXxxxXxxxXxxxXxxxXx')],[('808/cb',.25,'x..x..x..x..x...x..x..x..x..x...'),('808/ht25',-.35,'..............xx..........x...x.')]],
 trance=[[('808/ma',.4,'xxXxxxXxxxXxxxXxxxXxxxXxxxXxxxXx'),('linn/ride',-.3,'..X...X...X...X...X...X...X...X.')],[('cr78/tamb-short',-.4,'....X.......X.......X.......X...'),('808/rs',.35,'...x..x..x....x....x..x..x....x.')],[('linn/ride',.3,'X...X...X...X...X...X...X...X...'),('cr78/bongo-h',-.4,'..x..x....x..x....x..x....x.xx..')]])
def club(style,d,bpm,seed=1,kit=0):
    rng=P.rng=np.random.default_rng(seed);T=S[style];St=redrum.stems(d);t,a0=redrum.grid(St,bpm);n=St['vocals'].shape[1];st=15*R/t;s=P.Song(t,int((n-a0)/(16*st)));s.st=st;s.n=n;N=s.bars;sw=(T['sw']-.5)*2
    at=lambda b,k=0:int(a0+(b*16+k+(sw if k%2 else 0))*st);cutat=lambda b:max(0,int(a0+b*16*st))
    lv=lambda x:np.array([np.sqrt((x[:,cutat(b):cutat(b+1)]**2).mean()) for b in range(N)]);D=lv(St['drums'])+lv(St['bass']);on=D>.45*np.percentile(D,75);m8=(N+7)//8
    B=[on[i:i+8].mean()>.5 for i in range(0,N,8)];B[0]=B[1]=True
    for i in range(2,m8):                                       # law: a rest has at most eight bars
        if not B[i] and not B[i-1] and i<m8-1:B[i]=True
    mid=range(max(2,m8//3),max(3,m8-3))
    if all(B[i] for i in mid):B[min(mid,key=lambda i:D[i*8:i*8+8].mean())]=False
    gaps=[i for i in range(2,m8-1) if not B[i]]                 # two rests in a song are breath, more are holes: the quietest ones stay
    for i in sorted(gaps,key=lambda i:D[i*8:i*8+8].mean())[2 if m8<18 else 3:]:B[i]=True
    play=lambda b:0<=b<N and B[b//8];print('blocks of 8 bars',''.join('#' if x else '.' for x in B))
    four=T['kick'] is FOUR;K=dict(garage=lambda:P.kick(52,.12,220,.7,2.4),breaks=lambda:P.kick(55,.1,240,.9,2.8),electro=lambda:P.kick(48,.3,150,.6,2.2,.6),techno=lambda:P.kick(47,.16,230,1.,3.4),acid=lambda:P.kick(50,.14,230,1.,3.2),trance=lambda:P.kick(51,.13,240,.9,3.))[style]()
    sn,hc,ho=(smp(x) for x in KITS[style][kit%3]);body=P.snare(196,.12) if style in('breaks','garage') else P.clap(.11);HA=HANDS[style];order=rng.permutation(len(HA));ko=rng.permutation(4);keys=[]
    fills=[('808/ht25','808/mt25','808/lt25') if style in('electro','techno','acid','trance') else ('linn/tom-h','linn/tom-m','linn/tom-ll')][0]
    for b in range(N):
        i8,q=b//8,b%8
        if not play(b):
            if play(b+1):
                for k in range(0,12,1 if q==7 else 2):s.put('snare',sn,at(b,k),.12+.045*k)
            elif i8>1 and any(B[i8+1:]):                         # the rest keeps a soft hand, so that the floor never empties
                for k in range(0,16,2):s.put('hat',hc,at(b,k),.3*(q+2)/9,-.15)
                if q>=4:
                    for k in((0,8) if q<6 else (0,4,8,12)):s.put('snare',sn,at(b,k),.25)
            continue
        last=q==7;f=int((i8+seed)%4) if last else -1;kk=T['kick'][ko[(b//2)%4]] if not four else T['kick'][0]
        for k in kk:
            if (f==0 and k>=8) or (f==2 and k>=12):continue      # surprise 0: half a bar without a kick; 2: toms
            i=at(b,k);s.put('kick',K,i);keys.append(i)
        if b>=2 or not four:
            for k in T['snare']:
                if not(f==2 and k==12):s.put('snare',sn,at(b,k),.9);s.put('snare',body,at(b,k),.5)
            for k in T['ghost']:
                if rng.random()<.75:s.put('snare',sn,at(b,k),.13+.1*rng.random(),.15)
        for k,c in enumerate(T['hat']):
            if c!='.' and not(f==3 and k>=8):s.put('hat',hc,at(b,k),(.5 if c=='X' else .28)*(.8+.35*rng.random()),-.18)
        if i8%2 or four and b>=4:
            for k in T['open']:
                if not(last and k>8):s.put('hat',ho,at(b,k),(.5 if four else .32)*(.85+.25*rng.random()),.2)
        if b>=4:
            for j,(x,p,pat) in enumerate(HA[order[i8%len(HA)]]):
                if q<2 and j:continue
                for k in range(16):
                    c=pat[(b%2)*16+k]
                    if c!='.':s.put('perc',smp(x),at(b,k),(.8 if c=='X' else .45)*(.8+.35*rng.random())*(.75+.3*q/7),p)
        if f==1:[s.put('snare',sn,at(b,k),.2+.05*j) for j,k in enumerate((8,10,11,13,14,15))]
        if f==2:[s.put('perc',smp(fills[min(2,j//2)]),at(b,k),1.1*(.6+.07*j),(-.3,.3)[j%2]) for j,k in enumerate((10,11,12,13,14,15))]
        if f==3:s.put('snare',body,at(b,14),.6)
        if q==0 and b and not play(b-1):s.put('fx',smp('808/cy2525'),at(b,0),.8)
    nz=lambda x,p=99.5:x/(np.percentile(abs(x),p)+1e-9);g=np.ones(n)
    for b in range(N):
        if not play(b):g[cutat(b):cutat(b+1)]=0
        elif b%8==7 and (b//8+seed)%4==1:g[cutat(b):cutat(b)+int(8*st)]=.15           # the bass takes a breath
    g=np.convolve(np.pad(g,1200,mode='edge'),np.ones(2401)/2401,'valid')[:n]
    bs=nz(St['bass']).mean(0);sub=P.f(bs,'low',95);bd=P.drive(P.f(P.f(bs,'high',70,2),'low',900,2),1.5)
    s.put('sub',sub*g,0);s.put('bass',bd*(.2+.8*g),0);s.put('keys',nz(St['other']),0)
    if abs(St['vocals']).max()>.05 and lv(St['vocals']).mean()>.004:s.put('vox',.45*P.voice(St['vocals'])+.55*nz(St['vocals']),0)
    else:s.put('vox',np.zeros((2,n)),0)
    if style=='electro' and abs(s.b['vox']).max()>0:             # only electro may have a machine beside the singer
        r0=P.keyof(St['other']+.6*St['bass'])+36;y=P.vocode(s.b['vox'],(r0-12,r0,r0+7,r0+12),st);m=min(n,y.shape[1]);v=s.b['vox'];s.b['vox']=np.zeros_like(v);s.b['vox'][:,:m]=.75*y[:,:m]/(abs(y).max()+1e-9)+.45*v[:,:m]/(abs(v).max()+1e-9)
    s.put('own',P.f(nz(St['drums']),'high',300,2)*(.35+.65*(1-g)),0)                 # the colours of the song's own drums (cuica, timbales, clapsticks) stay behind ours
    root=P.keyof(St['other']+.6*St['bass']);base=24+root;base+=12 if P.hz(base)<42 else 0
    if style in('techno','acid','electro'):
        r=.5 if style=='techno' else 0
        if r:                                                    # the rumble: every sixteenth but the kick
            L=[(at(b,k),int(st*.9),base+(12 if P.hz(base)<45 else 0),None,.3+.4*(k%4==2)) for b in range(N) if play(b) and b%8!=7 for k in range(16) if k%4];s.put('rum',P.f(P.bassline(s,L,'roll')[1],'low',240,2),0)
        pats=[[0,0,12,0,0,7,0,12,0,-2,0,10,0,0,12,7],[0,12,0,0,7,0,12,0,0,12,0,-2,0,7,10,12],[0,0,0,12,0,12,0,7,0,0,10,0,12,0,-2,0],[0,7,12,0,0,0,10,0,12,0,0,7,0,-2,0,12]]
        fr=np.zeros(n);gt=np.zeros(n);ag=np.zeros(n);cu=np.zeros(n)
        for b in range(2 if style=='acid' else 8,N):
            if style!='acid' and (b//8)%2==0:continue
            pt=pats[(b//8+seed)%4]
            for k in range(16):
                if (k*5+b//8)%7 in(2,5):continue
                i=at(b,k);e=min(n,i+int(st*.95));z=np.arange(e-i)/R;m=base+12+pt[k];p=np.full(e-i,float(m))
                if (k*3+seed)%5==0:p+=(pt[k-1]+base+12-m)*np.exp(-z/.03)
                acc=((k+b)%3==0);op=.5-.5*np.cos(2*np.pi*(b*16+k)/(16*16));fr[i:e]=P.hz(p);gt[i:e]=np.minimum(1,z/.003)*np.minimum(1,(z[-1]-z)/.006);ag[i:e]=z;cu[i:e]=220+(500+2600*op)*(1.5 if acc else .8)*np.exp(-z/(.05+.12*op))
        fr[fr==0]=60;cu[cu==0]=220;w=P.saw(np.cumsum(fr)/R);lo,ba=P.svf(w,cu,5.);x=P.drive(lo+.5*ba,2.6)*gt;s.put('box',P.f(x,'high',110,2),0);s.put('air',P.echo(np.stack([x,x]),3*st,.4)*.25,0)
    s.put('air',P.room(s.b['snare'],.4)*.14+P.room(s.b['vox'],1.1)*.12,0)
    M=sum(P.f(s.b[k],'high',60,2) for k in('vox','keys','bass'));pk=np.percentile([np.sqrt((M[:,cutat(b):cutat(b+1)]**2).mean()) for b in range(N) if play(b)],50);up=np.ones(n)
    for b in range(N):
        if not play(b):z=slice(cutat(b),cutat(b+1));up[z]=np.clip(.65*pk/(np.sqrt((M[:,z]**2).mean())+1e-6),.4,2.)
    up=P.lfilter([1/24000],[1,-(1-1/24000)],up-1)+1
    for k in('vox','keys'):s.b[k]=s.b[k]*up
    pu=T['pump'];return P.master(s,dict(kick=1.05,snare=.6,hat=.3,perc=.34,own=.2,sub=.72,bass=.55,keys=.5 if style!='acid' else .4,vox=.6,air=.45,rum=.5,box=.42 if style=='acid' else .22,fx=.3),dict(sub=max(.7,pu),bass=max(.45,pu*.8),rum=.8,keys=pu*.55,own=.2,air=.4,box=pu*.4),keys,-11.)
if __name__=='__main__':
    a=sys.argv;x=club(a[1],a[2],float(a[4]),int(a[5]) if len(a)>5 else 1,int(a[6]) if len(a)>6 else 0);sf.write(a[3],x,R);print(a[3],round(len(x)/R,1),'s')
