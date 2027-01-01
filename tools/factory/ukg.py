#!/usr/bin/env python3
"""Real UK garage, not a song with verses. The Architect, 31 December 2026, 16:20: "do you know what garage is? songs, ballads: dead".
What the lessons say (musicradar UK garage and Silva Bumpa, Attack 2-step, Native Instruments, Wikipedia 2-step and speed garage): 127 to 135 a minute; kick on step 1 and 11 (the second and fourth kick are missing), snare on 5 and 13,
skippy rims and quiet ghost snares that swing MORE than the shakers, shakers nearly straight; short kick without a boom, room for the bass; organ bass or a warped, sliding bass; warm short 7th and 9th stabs;
the voice is an instrument: pieces of one syllable, tuned, two of them make the riff, a stutter ends the phrase; crunchy 12 bit drums; an edit every 8 bars, one empty bar before the drop. No verses, no ballad, no long chords.
  python3 -m demucs -n htdemucs -d cpu -o STEMS song.wav ; python3 tools/factory/ukg.py NAME STEMS/htdemucs/song out.wav [seed]      NAME = a row of the table"""
import sys,os,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,club
R=P.R;hz=P.hz;f=P.f
MOVE=dict(warm=(0,0,-4,-2),lift=(0,3,-4,-2),dark=(0,0,0,-2),float=(-4,-2,0,0),climb=(0,5,-4,-2))
CH={0:(0,3,7,10,14),-4:(-4,0,3,7,10),-2:(-2,2,5,9,12),3:(3,7,10,14,17),5:(5,8,12,15,19)}
# bass riffs over two bars: (step, length, half tones above the chord, slide from)
RIFF=dict(
 bump=[(0,2,0,None),(3,1,0,None),(6,2,12,None),(10,2,0,None),(13,1,7,None),(16,2,0,None),(19,2,10,None),(22,1,12,None),(26,3,7,0),(30,1,-2,None)],
 skip=[(0,3,0,None),(5,1,12,None),(7,2,10,None),(11,2,0,None),(14,1,0,None),(18,2,0,None),(21,1,7,None),(23,2,12,None),(27,2,10,12),(30,2,3,None)],
 talk=[(0,4,0,12),(6,1,0,None),(7,1,0,None),(10,4,7,0),(17,2,0,None),(20,3,12,0),(24,1,10,None),(26,5,0,10)],
 roll=[(0,1,0,None),(2,1,0,None),(3,2,12,None),(6,1,0,None),(8,1,7,None),(10,2,0,None),(13,1,10,None),(15,1,12,None),(16,1,0,None),(18,1,0,None),(19,2,15,None),(22,1,12,None),(24,1,0,None),(26,2,7,None),(29,2,3,None)],
 stairs=[(0,2,0,None),(3,2,3,None),(6,2,5,None),(10,3,7,5),(16,2,10,None),(19,2,7,None),(22,1,5,None),(26,2,3,None),(30,1,0,None)],
 offb=[(2,2,0,None),(6,2,0,None),(9,1,12,None),(10,2,0,None),(14,2,-2,None),(18,2,0,None),(22,2,7,None),(25,1,10,None),(27,2,12,0),(31,1,7,None)],
 drag=[(0,6,0,-5),(8,1,0,None),(11,4,3,7),(16,1,0,None),(18,1,0,None),(20,6,-2,5),(29,2,7,None)],
 hopp=[(0,1,0,None),(3,1,0,None),(5,1,7,None),(8,2,0,None),(11,1,12,None),(13,2,10,None),(17,1,0,None),(20,1,3,None),(21,1,5,None),(24,2,0,None),(27,1,12,None),(30,2,-5,None)],
 deepq=[(0,5,0,None),(7,2,-5,None),(10,4,0,-5),(16,3,0,None),(22,2,3,None),(25,2,5,3),(28,3,0,None)])
HOME={0,2,3,5,7,8,10};BASS={}                                       # law 39: the riffs are written for a minor chord, but the chords a step and two steps below home are major: there 3 and 10 half tones above the root stood a half tone beside the chord
def own(m,o):
    """the bass note m of a riff over the chord on o: a tone that is strange to the key, or a half tone under a tone of the chord, moves to the nearest tone of that chord"""
    c={x%12 for x in CH[o]};p=(o+m)%12;bad=p not in c and (p not in HOME or (p+1)%12 in c or (p-1)%12 in c);BASS['notes']=BASS.get('notes',0)+1;BASS['moved']=BASS.get('moved',0)+bad
    return m if not bad or os.environ.get('GAIA_FIT')=='0' else m+min((d for d in range(-4,5) if (p+d)%12 in c),key=lambda d:(abs(d),-d))
TABLE=dict(
 comein=dict(bpm=132,sw=.60,kit=1,bass='organ',riff=('bump','roll'),move='climb',stab='organ',spark='vib',four=0,up=3),
 bread=dict(bpm=134,sw=.58,kit=0,bass='warp',riff=('talk','skip'),move='dark',stab='brass',spark=None,four=1,up=0),
 fire=dict(bpm=133,sw=.62,kit=2,bass='reese',riff=('deepq','skip'),move='float',stab='strings',spark='piz',four=0,up=5),
 clock=dict(bpm=130,sw=.60,kit=0,bass='organ',riff=('skip','bump'),move='lift',stab='rhodes',spark='kal',four=1,up=4),
 gate=dict(bpm=131,sw=.63,kit=2,bass='organ',riff=('stairs','offb'),move='dark',stab='harp',spark='vib',four=0,up=0,form=1),
 bakery=dict(bpm=136,sw=.57,kit=2,bass='warp',riff=('drag','hopp'),move='climb',stab='organ',spark=None,four=1,up=0,form=1),
 torch=dict(bpm=132,sw=.61,kit=0,bass='warp',riff=('hopp','bump'),move='lift',stab='rhodes',spark='flt',four=0,up=0,form=2),
 gears=dict(bpm=134,sw=.59,kit=1,bass='reese',riff=('offb','drag'),move='warm',stab='strings',spark='pan',four=1,up=0,form=1),
 patio=dict(bpm=130,sw=.62,kit=2,bass='organ',riff=('hopp','stairs'),move='float',stab='guitar',spark='mar',four=0,up=0,form=2),
 night=dict(bpm=133,sw=.6,kit=1,bass='reese',riff=('talk','roll'),move='dark',stab='piano',spark='kal',four=0,up=0,form=1),
 ladder=dict(bpm=135,sw=.58,kit=0,bass='organ',riff=('offb','roll'),move='lift',stab='brass',spark=None,four=1,up=0,form=2),
 cellar=dict(bpm=131,sw=.62,kit=1,bass='warp',riff=('deepq','drag'),move='climb',stab='sax',spark='piz',four=0,up=0,form=0),
 window=dict(bpm=132,sw=.6,kit=0,bass='organ',riff=('roll','stairs'),move='climb',stab='guitar',spark='pan',four=1,up=0,form=1),
 biscuit=dict(bpm=134,sw=.61,kit=1,bass='warp',riff=('bump','offb'),move='float',stab='harp',spark='mar',four=0,up=0,form=2),
 market=dict(bpm=136,sw=.58,kit=2,bass='organ',riff=('talk','hopp'),move='dark',stab='sax',spark='vib',four=1,up=0,form=0),
 umbrella=dict(bpm=130,sw=.63,kit=0,bass='warp',riff=('stairs','skip'),move='lift',stab='organ',spark='hrp',four=0,up=0,form=1),
 parrot=dict(bpm=133,sw=.6,kit=2,bass='organ',riff=('drag','bump'),move='warm',stab='rhodes',spark='flt',four=0,up=0,form=2),
 samba=dict(bpm=135,sw=.57,kit=1,bass='warp',riff=('roll','talk'),move='warm',stab='piano',spark='mar',four=0,up=2))
KICK=[(0,10),(0,7,10),(0,10,13),(0,3,10)];RIM=['...x.....x....x.','.x....x....x..x.','...x..x..x......','......x..x.x..x.']
def pitch(x):
    y=x.mean(0);y=y[len(y)//5:];n=min(len(y),9600);y=y[:n]-y[:n].mean();a=np.fft.irfft(abs(np.fft.rfft(y,2*n))**2)[:n];lo,hi=int(R/700),int(R/90)
    if n<=hi+10:return None
    k=lo+int(np.argmax(a[lo:hi]));return 69+12*np.log2(R/k/440) if a[k]>.35*a[0] else None
def pieces(V,st):
    """one-syllable pieces with a clear start and a clear note"""
    m=abs(V).max(0);h=240;e=np.convolve(m,np.ones(960)/960,'same')[::h];d=np.diff(np.log(e+1e-3),prepend=0);d=np.convolve(d,np.ones(6),'same');o=[];last=-99
    for i in range(4,len(e)-60):
        if d[i]>.5 and d[i]==d[max(0,i-6):i+7].max() and i-last>18 and e[i+4:i+24].mean()>.25*np.percentile(e,95):
            a=max(0,i*h-300);x=V[:,a:a+int(3.2*st)].copy();p=pitch(x);last=i
            if p:o.append((float(e[i:i+30].mean()),p,x))
    o.sort(key=lambda q:-q[0]);return o[:24]
def tune(x,p,note,n):
    k=note-p;k-=12*round(k/12) if abs(k)>9 else 0;r=2**(k/12);L=min(x.shape[1],int(n*r));y=np.stack([np.interp(np.arange(0,L-1,r),np.arange(L),c[:L]) for c in x]);m=y.shape[1];w=np.minimum(1,np.minimum(np.arange(m)/60,np.arange(m)[::-1]/700));y=y*w;return y/(abs(y).max()+1e-9)
def organ(m,sec,lo=True):
    t=np.arange(int(sec*R))/R;p=hz(m)*t;x=sum(a*np.sin(2*np.pi*p*h) for h,a in((1,1),(2,.75),(3,.42),(4,.28),(6,.12)))*(.35+.65*np.exp(-t/.09))+.25*np.exp(-t/.004)*np.sin(2*np.pi*900*t);return P.drive(x/2.2,1.8)*np.minimum(1,t/.002)*np.minimum(1,(t[-1]-t)/.012)
def make(name,d,seed=1):
    q=TABLE[name];rng=P.rng=np.random.default_rng(seed);N=112;s=P.Song(q['bpm'],N,.5);st=s.st;sw=(q['sw']-.5)*2;S=P.load(d) if d else None;V=P.voice(S['vocals']) if d else None;root=P.keyof(S['vocals']+.5*S['other']) if d else q['root'];C=pieces(V,st) if d else [];HK=[]
    for a_,z_,e_ in sorted(P.phrases(V,.7) if d else [],key=lambda q:-q[2]*min(1,(q[1]-q[0])/R)):
        if (z_-a_)<2.4*R or len(HK)<1:
            y=V[:,a_:min(z_,a_+int(26*st))].copy();y[:,-2400:]*=np.linspace(1,0,2400);HK.append(y/(abs(y).max()+1e-9))
        if len(HK)==3:break
    print(name,'key',root,'pieces',len(C))
    at=lambda b,k,a=1.:int((b*16+k+(sw*a if k%2 else 0))*st);base=24+root+(12 if hz(24+root)<41 else 0);top=60+root-(12 if root>6 else 0);mv=MOVE[q['move']]
    A,b1,B,b2,D,out=((8,32,40,72,76,104),(8,40,44,68,76,104),(8,24,32,64,68,104))[q.get('form',0)]          # opening 8, first drop 24, break 8, second drop 32, breath 4, third drop 28, end 8
    zone=lambda b:0 if b<A else 1 if b<b1 else 2 if b<B else 3 if b<b2 else 4 if b<D else 5 if b<out else 6;hole=lambda b:b in(A-1,B-1,D-1);rest=lambda b:zone(b) in(2,4)
    K=P.kick(58,.075,210,1.,2.6,.24);sn,hc,ho=(club.smp(x) for x in club.KITS['garage'][q['kit']]);CL=P.clap(.09);SG=club.smp('sng');RM=[club.smp('cr78/rim'),club.smp('linn/stick-h'),club.smp('stick')][q['kit']];SH=club.smp('shd');TB=club.smp('cr78/tamb-short');WD=club.smp(('wood','cr78/bongo-h','linn/conga-hh')[q['kit']]);keys=[]
    four=lambda b:q['four'] and (zone(b)==5 or zone(b)==3 and b%16>=8) or not q['four'] and zone(b)==5 and b%16<8
    for b in range(N):
        z=zone(b);e=b//8;last=b%8==7
        if hole(b):continue
        if not rest(b) or z==2 and b>=b1+4:
            soft=z==2;ks=(0,4,8,12) if four(b) else KICK[(b+e)%4] if b%2 else KICK[e%2]
            if not soft:
                for k in ks:
                    if last and e%2 and k>8:continue
                    i=at(b,k,.6);s.put('kick',K,i);keys.append(i)
            for k in(4,12):s.put('snare',sn,at(b,k),.8*(.35 if soft else 1));s.put('snare',CL,at(b,k),.42*(.4 if soft else 1))
            for k,g in((7,.2),(9,.1),(15,.24)):
                if rng.random()<.8:s.put('snare',SG,at(b,k,1.25),g,.12)
            for k,c in enumerate(RIM[(e+b%2)%4]):
                if c=='x' and b>=2:s.put('rim',RM,at(b,k,1.15),.4*(.75+.4*rng.random()),(-.4,.4)[k%2])
            if last:[s.put('snare',sn,at(b,k,1.2),.2+.09*j) for j,k in enumerate(((10,13,14,15),(9,11,14),(13,14,15),(10,11,14,15))[e%4])]
        for k in range(16):
            if rest(b) and k%2:continue
            s.put('hat',SH,at(b,k,.25),(.30,.13,.36,.15)[k%4]*(.85+.3*rng.random()),.4)
            if k%4==3 or k%8==1 or k in(6,14):s.put('hat',hc,at(b,k),.42*(.75+.4*rng.random()),-.25)
        for k in((2,6,10,14) if four(b) else (2,6,14) if e%2 else (6,14)):s.put('hat',ho[:int(.11*R)]*np.linspace(1,0,min(len(ho),int(.11*R))),at(b,k),.4,.18)
        if e%3!=0 and b%2:[s.put('rim',TB,at(b,k),.35,-.5) for k in(8,10,12,14)]
        if e%3==2 or z==5:[s.put('rim',WD,at(b,k,1.1),.45*(.7+.4*rng.random()),.5) for k in((3,6,11) if b%2 else (1,9,14))]
        if b%8==0:s.put('fx',club.smp('808/cy2525'),at(b,0),.5 if b else .2)
    # bass: silent in the opening and in the rests, another riff in the second drop, an octave answer in the third
    NT=[]
    for b in range(0,N):
        if (b<4 or zone(b) in(2,4,6)) and not 0<=b-out<4 or hole(b):continue
        rf=RIFF[q['riff'][0 if zone(b)!=3 else 1]];o=mv[(b//2)%4]
        for a,l,m,g in rf:
            if a//16!=b%2:continue
            k=a%16
            if b%8==7 and k>=10:continue
            m=own(m,o);g=None if g is None else own(g,o)
            NT.append((at(b,k),int(l*st*.86),base+o+m-(12 if base+o+m>base+17 else 0),None if g is None else base+o+g,.55+.45*(k%4!=0),l))
    lowest=lambda m:m+12 if hz(m)<38 else m
    if q['bass']=='organ':
        for i,l,m,g,c,_ in NT:s.put('bass',organ(lowest(m)+12,l/R),i,.75);t=np.arange(l)/R;s.put('sub',np.sin(2*np.pi*hz(lowest(m))*t)*np.minimum(1,t/.004)*np.minimum(1,(t[-1]-t)/.012),i,.6)
    else:
        L=[(i,l,lowest(m),g and lowest(g),c) for i,l,m,g,c,_ in NT];sub,mid=P.bassline(s,L,'warp');s.put('sub',sub,0)
        if q['bass']=='reese':
            fr=np.zeros(s.n);gt=np.zeros(s.n)
            for i,l,m,g,c in L:t=np.arange(l)/R;p=np.full(l,float(m));p=p+(0 if g is None else (g-m)*np.exp(-t/.05));e=min(s.n,i+l);fr[i:e]=hz(p[:e-i]);gt[i:e]=(np.minimum(1,t/.004)*np.minimum(1,(t[-1]-t)/.02))[:e-i]
            fr[fr==0]=50;ph=np.cumsum(fr)/R;w=P.saw(ph*2.012)+P.saw(ph*1.988)+.8*P.saw(ph);cu=260+900*(.5-.5*np.cos(2*np.pi*np.arange(s.n)/(st*24)));mid=P.drive(P.svf(w/2.5,cu,1.4)[0],2.5)*gt
        s.put('bass',np.stack([mid,np.roll(mid,int(.006*R))]),0)
    # stabs: short, warm, late
    def stab(c,g,i):
        ns=[top+x-(12 if x>12 else 0) for x in c]
        if q['stab']=='organ':x=sum(organ(m,.2) for m in ns)
        elif q['stab']=='strings':x=P.sup([m-12 for m in ns],.26,cut=(2600,500),seed=3).mean(0)
        else:x=sum(np.pad(y,(0,int(.4*R)-len(y))) for y in(P.inst(dict(rhodes='fmp',piano='pno',brass='tru',harp='hrp',guitar='gmu',sax='sax')[q['stab']],m,.22 if q['stab']!='rhodes' else .3,.06)[:int(.4*R)] for m in ns))
        s.put('stab',x/(abs(x).max()+1e-9),i,g,.12)
    SP=[(3,10),(3,6,11),(1,6,13),(6,11,14)]
    for b in range(N):
        if hole(b) or b<4:continue
        z=zone(b);c=CH[mv[(b//2)%4]];g=.75 if z in(1,3,5) else .5
        if b//8%4==3 and z!=2:continue                            # every fourth block without chords: only drums, bass and voice
        for k in SP[(b//8+b%2)%4]:stab(c,g*(.8+.3*rng.random()),at(b,k))
        if q['spark'] and z in(2,3,4,5) and b//8%2:
            for j,k in enumerate((0,3,6,9,12,14)):
                n=top+12+c[(j*2+b)%5]-(12 if c[(j*2+b)%5]>9 else 0);x=P.inst(q['spark'],n,.5,.1);s.put('spark',x/abs(x).max(),at(b,k),.45*(.7+.4*rng.random()),(-.5,.5)[j%2])
    # the voice is a drum with notes: two syllables make the riff, the third one stutters at the end
    G=[(0,2.2),(3,1.3),(6,2.),(7,1.4),(10,1.8),(13,1.3)];W=[[(3,0,7,1.6),(6,1,3,2.),(11,0,7,1.3),(14,1,10,1.6)],[(2,1,0,1.7),(5,0,3,1.2),(7,0,3,1.2),(10,1,7,2.6)],[(4,0,10,1.4),(7,1,7,2.),(12,0,3,1.),(13,0,3,1.),(14,0,5,1.6)],[(0,1,7,2.4),(6,0,12,1.3),(9,1,10,1.8)]]
    if len(C)>=4:
        for b in range(N):
            z=zone(b);e=b//8
            if hole(b):                                           # the empty bar before the drop: one syllable that runs
                l,p,x=C[(e+1)%len(C)]
                for j,k in enumerate((0,2,4,6,8,9,10,11,12,13)):s.put('vox',tune(x,p,top+(0,0,3,3,7,7,10,10,12,12)[j],1.1*st),at(b,k,0),.55+.05*j,(-.2,.2)[j%2])
                continue
            if z==6 and b%2 or z==1 and b%8<1:continue
            if HK and (b%8 in(0,1,4) or b%4<2 or e%2 or z==3):
                if b%8 in(0,4) and z!=6:                            # one short real phrase that a dancer can shout back; three of them take turns, never a verse
                    y=HK[e%len(HK)];y=y if b%8==0 else y[:,:min(y.shape[1],int(7*st))]*np.minimum(1,np.arange(min(y.shape[1],int(7*st)))[::-1]/900);s.put('say',y,at(b,0),.95 if b%8==0 else .7,-.1)
                    if b%8==4:[s.put('say',y[:,:int(2*st)]*np.minimum(1,np.arange(min(y.shape[1],int(2*st)))[::-1]/300),at(b,k),.55,p) for k,p in((10,-.3),(13,.3),(16,-.2),(19,.2))]
                continue
            if e%2 and b%4<2 and z!=2:continue                    # Gaia's ears: the syllables tire after four bars, so in every second block they only answer
            two=[(2*e+b%8//4)%len(C),(2*e+1+3*(b%8//4))%len(C)]                    # other syllables in every block of eight
            for k,i,m,l in W[(b%2)+2*((e+b//4%2)%2)]:
                _,p,x=C[two[i]];n=top+m+mv[(b//2)%4]*(m%12==0);s.put('vox',tune(x,p,n+(q['up']>=4)*0,l*st),at(b,k),.85*(.8+.25*rng.random()),(-.25,.25)[i])
            if b%4==3:
                _,p,x=C[(2*e+2)%len(C)]
                for j,k in enumerate((12,13,14,15)):s.put('vox',tune(x,p,top+(7,7,10,12)[j],.9*st),at(b,k),.6+.08*j,(.35,-.35)[j%2])
    else:s.put('vox',np.zeros((2,10)),0)
    for d_ in(A,B,D):
        n=int(2*16*st);w=rng.standard_normal((2,n));t=np.arange(n)/n;y=np.stack([P.svf(c,400+8000*t**2,1.6)[1] for c in w])*t**2*.35;s.put('fx',y,at(d_,0)-n)
    for k in('snare','rim','hat'):x=s.b[k];g=abs(x).max();s.b[k]=.7*x+.45*np.round(np.repeat(x[:,::2],2,1)[:,:x.shape[1]]/g*48)/48*g      # crunch of an old sampler
    v=s.b['vox'];v=.55*f(f(v,'high',220),'low',6000,2)+(f(s.b['say'],'high',160) if 'say' in s.b else 0);s.b['vox']=v;s.b.pop('say',None);s.put('air',P.echo(v,3*st,.42,5,500,5000)*.5+P.room(v,.9)*.28+P.room(s.b.get('stab',s.bus('stab')),.8)*.3+P.room(s.b['snare'],.3)*.16+P.room(s.b.get('spark',s.bus('spark')),1.)*.3,0)
    s.falls=[(at(b1,0),at(b1+4,0),.27),(at(b1+4,0),at(B-1,0),.4),(at(b2,0),at(D-1,0),.34)] if d else []
    return P.master(s,dict(kick=1.05,snare=.62,rim=.4,hat=.4,sub=.8,bass=.62,stab=.36,spark=.24,vox=.56,air=.42,fx=.35),dict(sub=.75,bass=.5,stab=.4,air=.45,vox=.12,spark=.2),keys,-10.8)
if __name__=='__main__':
    x=make(sys.argv[1],sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 1);sf.write(sys.argv[3],x,R);print(sys.argv[3],round(len(x)/R,1),'s')
