#!/usr/bin/env python3
"""The hour of Egypt with no voice. 2 January 2027, for 3 January 18:00. From countries/Egypt.md; the texture from Music in Global America, Traditional Music in the Arab World (https://scalar.usc.edu/works/music-in-global-america/traditional-music-in-the-arab-world).
  python3 tools/factory/masri.py out.wav SEED       SEED = a row of T. GAIA_PLAIN=1 before it = the same notes without what was learned, to compare
Real sounds, all CC0 (sounds/CREDITS.md): a kanun (barisbozkurt), an oud (hammondman), a goblet drum with three strengths of dum and tek (hollandm). Our own tunes from the seed, no song of anybody.
What the lesson became:
 heterophony: everybody plays the SAME tune at the same time, each in the way of his instrument. The kanun beats a long note again and answers itself an octave away, the oud takes it an octave lower with a second stroke and an open string, the flute joins notes and turns round them, the fiddles slide and shake late
 the tune stops before the line of two bars and ANOTHER instrument fills the hole with a short run into the next note (the answer)
 quarter tones: bayati, rast and saba have steps of three quarters of a tone; so there are NO chords, only the home note and its fifth (law 39)
 taqsim: in the rest one player is free, over a drum that never stops
 rhythms: maqsum DT-TD-T-, baladi DD-TD-T-, sa'idi DT-DD-T-; a drummer fills the weak sixteenths softly and opens a roll into the line of eight"""
import sys,os,json,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import produce as P,club,eire as E,nippon as J,gael as G
R=P.R;hz=P.hz;f=P.f;smp=club.smp;INFO={};PLAIN=bool(os.environ.get('GAIA_PLAIN'))
QAN={53:174.43,55:195.93,57:220.53,59:249.78,61:276.52,62:293.67,64:331.24,66:371.3,68:412.76,70:467.5,72:521.86,74:586.18,76:663.92,78:750.41,81:884.11,83:999.29,85:1110.87,87:1227.24};OUD={43:97.95,45:110.26,48:131.26}
_r={}
def rec(n):
    if n not in _r:_r[n]=G.own('egypt/'+n,1.);_r[n]=_r[n]/abs(_r[n]).max()
    return _r[n]
def string(i,m,sec,v,rng,rel=.09):
    """one stroke: soft is darker, and no two strokes are quite alike"""
    S=QAN if i=='qan' else OUD;h=hz(m);n=min(S,key=lambda k:abs(np.log(S[k]/h)));x=rec(f'{i}{n}');r=h/S[n]*2**(rng.normal(0,.02)/12);y=np.interp(np.arange(0,min(len(x)-1,sec*R*r),r),np.arange(len(x)),x);k=min(len(y),int(rel*R));y[-k:]*=np.linspace(1,0,k)
    return f(y,'low',float((2600 if i=='qan' else 1700)+(9000 if i=='qan' else 5500)*v),1)
# the jins at home, the jins on the fifth or fourth, and where the middle part rests
M=dict(bayati=((0,1.5,3,5,7,8,10),5),rast=((0,2,3.5,5,7,9,10.5),7),hijaz=((0,1,4,5,7,8,10),7),nahawand=((0,2,3,5,7,8,11),7),saba=((0,1.5,3,4,7,8,10),3),nubia=((0,2,4,7,9),7),nubia2=((0,3,5,7,10),7),ajam=((0,2,4,5,7,9,11),7),kurd=((0,1,3,5,7,8,10),5))
C16=((0,2,4,6,8,10,12),(0,3,4,6,8,12),(0,2,3,4,6,8,10,12,14),(0,4,6,8,10,11,12),(0,2,6,8,10,12,14),(0,3,6,8,10,12),(0,1,2,4,6,8,12),(2,4,6,8,10,12,14));C12=((0,2,3,5,6,9),(0,1,2,3,6,8,9,11),(0,3,5,6,8,9),(0,2,3,6,9,11),(0,3,4,5,6,9))
END16=((0,2,4,6,8),(0,3,4,6,8),(0,2,4,8),(0,4,6,8),(0,2,3,4,8));END12=((0,2,3,6),(0,3,5,6),(0,1,2,3,6))
def tune(r,sc,gh,n):
    """three parts of eight bars, each four sayings of two bars that end before the line. A lives round the home note, B round the resting note of the middle, C starts high and walks home. Mostly steps; a leap turns back"""
    Q=[12*o+x for o in(-1,0,1,2) for x in sc if -4<=12*o+x<=15];z=lambda m:min(range(len(Q)),key=lambda i:abs(Q[i]-m));CE,EN=(C16,END16) if n==16 else (C12,END12);half=n//2
    def saying(a,end,g,rh):
        N=[(k,0) for k in rh[0]]+[(k,1) for k in rh[1]];best=None
        for _ in range(500):
            x=[a]
            for j in range(1,len(N)):x.append(int(np.clip(x[-1]+r.choice((-2,-1,-1,-1,0,1,1,1,2,3)),0,len(Q)-1)))
            x[-1]=end;d=np.diff(x);st=[i for i,(k,_) in zip(x,N) if k%half==0]
            v=3*(abs(d)>3).sum()+1.2*(abs(d)==2).sum()+1.5*(d==0).sum()+2*sum(abs(d[j])>=2 and d[j]*d[j+1]>0 for j in range(len(d)-1))+1.3*sum(Q[i]%12 not in(0,sc[2] if len(sc)>5 else 0,gh,7) for i in st)+.9*abs(np.mean(x)-g)+2.5*(len(set(x))<4)+r.random()
            if best is None or v<best[0]:best=(v,x)
        o=[]
        for j,((k,b),i) in enumerate(zip(N,best[1])):t=b*n+k;u=N[j+1][1]*n+N[j+1][0] if j+1<len(N) else n+n*3//4;o.append([t,u-t,i])
        return o
    pick=lambda L:L[int(r.integers(len(L)))];rh=lambda:(pick(CE),pick(EN))
    def part(st,g,ends):
        h=rh();h2=rh();a=saying(st,ends[0],g,h);b=[list(x) for x in a[:-2]]+[[a[-2][0],a[-2][1],int(np.clip(ends[1]+1,0,len(Q)-1))],[a[-1][0],a[-1][1],ends[1]]];lo=[[t,l,max(0,i-1)] for t,l,i in a];c=saying(max(0,st-1),ends[2],g-.5,h2) if r.random()<.5 else lo[:-1]+[[lo[-1][0],lo[-1][1],ends[2]]];d=saying(min(len(Q)-1,a[0][2]),ends[3],g-1,h)
        return [(k*2*n+t,l,Q[i]) for k,x in enumerate((a,b,c,d)) for t,l,i in x]
    o,g,t=z(0),z(gh),z(12)
    return part(pick((o,z(sc[2]))),z(3),(g,o,z(sc[1]) if len(sc)>5 else g,o)),part(g,z(gh)+1,(g,z(sc[2]),g,g)),part(t,z(9),(t,g,z(sc[2]),o))
def nextup(m,sc):return min(12*o+x for o in range(-3,5) for x in sc if 12*o+x>m+.1)
def nextdn(m,sc):return max(12*o+x for o in range(-3,5) for x in sc if 12*o+x<m-.1)
B8=dict(maqsum='DT.TD.T.',baladi='DD.TD.T.',saidi='DT.DD.T.');NUB=('D.tT.tD.DT.t','D.t.tTD.tT.t')
KIND=('stick dance','Nubian river','old takht','golden orchestra','canal lyre','street today')
# who leads, who answers, who walks beside; the drum; tempo is counted in beats of four
SH=([('I',),('A','l',2),('A','la',3),('B','ab',3),('C','lab',4),('X','a'),('A','lb',3),('B','lab',4),('S',),('C','lab',4),('A','lab',4),('O',)],
    [('I',),('A','a',2),('A','la',3),('C','lb',3),('S',),('B','ab',3),('A','lab',4),('X','l'),('B','lab',4),('C','lab',4),('A','lab',4),('O',)],
    [('I',),('B','b',2),('A','lb',3),('A','lab',4),('B','la',3),('X','b'),('C','lab',4),('A','lab',4),('B','ab',3),('S',),('A','lab',4),('C','lab',4),('O',)])
T={1:dict(title='The Stick Draws a Circle',k=0,m='bayati',bpm=112,root=57,w=('zur','fid','qan'),d='saidi',form=0),
 2:dict(title='Felucca Wind',k=1,m='nubia',bpm=108,root=57,w=('oud','shk','acc'),d='nub',form=1),
 3:dict(title='The Lamp on the Balcony',k=2,m='rast',bpm=98,root=60,w=('qan','shk','vln'),d='maqsum',form=0),
 4:dict(title='Rooftops of the Golden Years',k=3,m='nahawand',bpm=106,root=57,w=('vln','qan','acc'),d='maqsum',form=2),
 5:dict(title='Ropes and Salt',k=4,m='ajam',bpm=120,root=60,w=('qan','shk','vln'),d='baladi',form=1),
 6:dict(title='Seven Streets Awake',k=5,m='hijaz',bpm=124,root=57,w=('zur','qan','vln'),d='maqsum',form=0),
 7:dict(title='Dust, Drum and Laughter',k=0,m='rast',bpm=118,root=58,w=('fid','zur','oud'),d='saidi',form=2),
 8:dict(title='Two Palms, One Shadow',k=1,m='nubia2',bpm=116,root=58,w=('oud','qan','shk'),d='nub',form=2),
 9:dict(title='Mint Tea for the Moon',k=2,m='bayati',bpm=102,root=62,w=('shk','oud','qan'),d='maqsum',form=1),
 10:dict(title='The Violins Cross the River',k=3,m='kurd',bpm=112,root=58,w=('vln','shk','qan'),d='baladi',form=0),
 11:dict(title='Harbour of a Thousand Nets',k=4,m='hijaz',bpm=126,root=57,w=('oud','qan','fid'),d='maqsum',form=0),
 12:dict(title='The Wedding Found Our Door',k=5,m='bayati',bpm=120,root=58,w=('fid','zur','qan'),d='baladi',form=1),
 13:dict(title='Sugar Cane at Noon',k=0,m='hijaz',bpm=108,root=60,w=('zur','oud','fid'),d='saidi',form=1),
 14:dict(title='The Boat Keeps the Beat',k=1,m='nubia',bpm=122,root=60,w=('qan','acc','oud'),d='nub',form=0),
 15:dict(title='Jasmine after the Rain',k=3,m='saba',bpm=100,root=60,w=('shk','vln','qan'),d='maqsum',form=1),
 16:dict(title='Minibus with Coloured Lights',k=5,m='kurd',bpm=128,root=60,w=('qan','acc','zur'),d='saidi',form=2),
 17:dict(title='Bread Rises before the Sun',k=2,m='ajam',bpm=106,root=58,w=('oud','vln','qan'),d='baladi',form=2),
 18:dict(title='The Lighthouse Claps Along',k=4,m='bayati',bpm=116,root=58,w=('qan','acc','shk'),d='maqsum',form=2)}
def make(seed):
    global LAST
    q=T[seed];rng=P.rng=np.random.default_rng(seed);J.VAR=np.random.default_rng(seed*31);sh=SH[q['form']];bars=8*len(sh);s=P.Song(q['bpm'],bars,.5);st=s.st;bar=16*st/R;six=q['d']=='nub';n=12 if six else 16;e=bar/n;k0=q['k'];root=q['root'];sc,gh=M[q['m']];keys=[];TU=dict(zip('ABC',tune(np.random.default_rng(seed*6151),sc,gh,n)));W=dict(zip('lab',q['w']))
    INFO.update(bpm=q['bpm'],root=root,mode=q['m'],kind=KIND[k0],lead=q['w'][0],friends='+'.join(q['w'][1:]),floor=q['d'],title=q['title']);at=lambda b,k:int((b*n+k)*e*R)
    def reg(i,m):
        """into the range where the recording is itself"""
        lo,hi={'oud':(43,57.5),'qan':(56,86),'shk':(60,79),'vln':(55,82),'fid':(55,76),'zur':(60,81),'acc':(55,79)}[i]
        while m>hi:m-=12
        while m<lo:m+=12
        return m
    BASE=dict(oud=-12,qan=12,shk=0 if root>=60 else 12,vln=0,fid=0,zur=12 if root<59 else 0,acc=0)
    def play(i,N,b0,g,pan,bus='led',far=0):
        """N = (slot, slots, half tones, loudness) from bar b0. The same tune, in the way of the instrument"""
        tr=root+BASE[i];hi=max(m for _,_,m,_ in N);lo_=min(m for _,_,m,_ in N);lim={'shk':79,'zur':81,'fid':77,'acc':80,'vln':83,'qan':87,'oud':58}[i]
        while hi+tr>lim:tr-=12
        fl=lambda m:m if i!='oud' else (m-12 if m>57.5 else m)
        if i in('qan','oud'):
            for a,l,m,v in N:
                d=l*e;m_=fl(tr+m);x=int((b0*bar+a*e)*R);v*=.86+.22*rng.random()
                if PLAIN:s.put(bus,string(i,m_,max(.25,d*1.1),v,rng),x,v*g,pan);continue
                if i=='qan':
                    if a%(n//2)==0 and l>=2:s.put(bus,string(i,m_-12,max(.3,d),v*.7,rng),x-int(.008*R),v*g*.5,pan-.1)      # the left hand, an octave down
                    if l>=4:                                                   # a long note is beaten again, and the octave answers
                        c=1 if l<=6 else 1;j=0
                        while j<l:w=v*(1 if j==0 else .42+.3*(j%4==0)+.25*j/l);s.put(bus,string(i,m_-(12 if j%4==2 else 0),.34 if j+c<l else .8,w,rng),x+int(j*e*R),w*g,pan+(.12 if j%4==2 else 0));j+=c
                    else:
                        if l>=2 and rng.random()<.3:s.put(bus,string(i,tr+nextup(m,sc),.1,v*.5,rng),x-int(.055*R),v*g*.5,pan)
                        s.put(bus,string(i,m_,d*1.15+.15,v,rng),x,v*g,pan)
                else:
                    s.put(bus,string(i,m_,d*1.1+.1,v,rng),x,v*g,pan)
                    if l>=2:s.put(bus,string(i,m_,.25,v*.5,rng),x+int((1 if l<4 else 2)*e*R),v*g*.5,pan)                       # the plectrum comes back up
                    if l>=5:[s.put(bus,string(i,reg('oud',root-12+o),.5,v*.55,rng),x+int(j*e*R),v*g*.55,pan) for j,o in((3,0),(4,7),(5,0)) if j<l]
            return
        o=[]
        if i=='shk':
            P_=[]
            for a,l,m,v in N:
                if P_ and not PLAIN and P_[-1][2]==m:P_[-1][1]+=l
                else:P_.append([a,l,m,v])
            for a,l,m,v in P_:
                x=int((b0*bar+a*e)*R);d=l*e;m_=tr+m
                if not PLAIN and l>=3 and d>.25:
                    u=tr+nextup(m,sc);w=tr+nextdn(m,sc);s.put(bus,J.blow(i,u,.07,rng,False),x,v*g*.6,pan);s.put(bus,J.blow(i,m_,d*.52,rng),x+int(.055*R),v*g,pan);s.put(bus,J.blow(i,w if rng.random()<.5 else u,.075,rng,False),x+int((.055+d*.5)*R),v*g*.6,pan);s.put(bus,J.blow(i,m_,max(.12,d*.46-.06),rng,False),x+int((.12+d*.5)*R),v*g*.95,pan)
                else:s.put(bus,J.blow(i,m_,max(.12,d*.99),rng,l>1),x,v*g,pan)
            return
        for j,(a,l,m,v) in enumerate(N):
            T0=a*e;d=l*e;m_=tr+m
            if not PLAIN and d>.2 and l>=2:
                u=tr+nextup(m,sc);o.append((T0,.045,u if (j%2 or i=='zur') else tr+nextdn(m,sc),v*.55));T0+=.045;d-=.045
                if l>=5:                                                                    # shakes late, over the end of a long note
                    h=d*.5;o.append((T0,h,m_,v));T0+=h;d-=h;c=max(.05,min(.075,d/4));y=0
                    while d>c*2 and y<6:o+=[(T0,c,u if y%2==0 else m_,v*.7)];T0+=c;d-=c;y+=1
            o.append((T0,d*.985,m_,v))
        L=(8*bar+.3);off=int(.012*R)*far
        for w,(c,p,z) in enumerate(((0,0,1),(.07,.35,.75),(-.06,-.35,.75)) if i=='vln' else ((0,0,1),(.05,.3,.6)) if i=='zur' else ((0,0,1),)):
            y=E.line(i,[(a+.006*w*(j%3),d,m+c,v) for j,(a,d,m,v) in enumerate(o)],L,.6,vib=.2 if i in('vln','fid') else .05)
            if i=='acc':y=f(y,'low',3600,1)
            if i=='zur':y=f(y,'low',6500,1)*.8
            s.put(bus,y[:max(0,s.n-int(b0*bar*R)-off)],int(b0*bar*R)+off+int(w*.007*R),g*z,pan+p)
    def loud(N,g=1.):return [(a,l,m,g*(.95 if a%(n//2)==0 else .8 if a%(n//4)==0 else .66)*(.86+.2*np.sin(np.pi*(a%(2*n))/(2*n)))) for a,l,m in N]
    def fills(N):
        """the answer: a run of four to six short notes from the last note of a saying into the first of the next"""
        o=[];S=[12*a+x for a in(-1,0,1,2) for x in sc]
        for w in range(4):
            X=[x for x in N if x[0]//(2*n)==w];Y=[x for x in N if x[0]//(2*n)==(w+1)%4];a=X[-1];z=min(Y)[2];t0=a[0]+(4 if n==16 else 3);t1=(w+1)*2*n;K=list(range(t0,t1,1 if w%2 else 2)) if t1-t0>4 else list(range(t0,t1));K=K[-(7 if w%2 else 5):]
            i=min(range(len(S)),key=lambda j:abs(S[j]-z));d=1 if (w+seed)%2 else -1;P_=[]
            for j in range(len(K)):P_.append(S[int(np.clip(i+d*(1+(len(K)-1-j)%4 if len(K)>5 else len(K)-j),0,len(S)-1))])
            for j,(k,m) in enumerate(zip(K,P_)):o.append((k,(K[j+1] if j+1<len(K) else t1)-k,m,.62+.3*j/len(K)))
        return o
    def taqsim(r):
        """free over the drum: long notes that climb from home to the fifth and the octave, each with a little run after it, and back"""
        S=[12*a+x for a in(-1,0,1) for x in sc];z=lambda m:min(range(len(S)),key=lambda j:abs(S[j]-m));o=[];t=0;G_=[0,gh,7 if gh!=7 else sc[2],12,gh,sc[1] if len(sc)>5 else gh,0];i=z(-3)
        for g_ in G_:
            j=z(g_);run=list(range(i,j,1 if j>i else -1))[-5:] or [j+1,j-1];
            if r.random()<.6:run=[run[0]]+run
            for x in run:
                if t<8*n-10:o.append((t,1,S[int(np.clip(x,0,len(S)-1))],.6+.25*r.random()));t+=1
            l=int(r.choice((6,8,10)))*n//16;
            if t>=8*n-4:break
            l=min(l,8*n-3-t);o.append((t,l,S[j],.9));t+=l+int(r.choice((0,1,2)));i=j
        return o
    # the hands: three strengths of each stroke, each a little different every time
    HIT={}
    def skin(c,v):
        j=0 if v>.72 else 1 if v>.4 else 2;y=int(rng.integers(4));K=(c,j,y)
        if K not in HIT:x=G.own(f'egypt/{("dum" if c=="D" else "tek")}{j+1}',(.93 if c=='D' else 1.)*(1+.012*(y-1.5)));HIT[K]=x/abs(x).max()
        return HIT[K]
    dr2=[smp('dar3',1.05),smp('dar2')];big=[G.real('big',1.,.45),G.real('big',1.25,.35)];tup=smp('tup');TB=G.real('tamb1',1.,.3);tar=[smp('frame',.9),smp('frames',1.05)];K8=smp('808/bd2510');SN=smp('linn/snare-h');CP=[smp('clap1'),smp('clap2')];roll=G.own('egypt/roll',1.);roll/=abs(roll).max()
    def crowd(i,v):
        """six pairs of hands in a yard, none of them exactly together and none of them alike"""
        for w in range(6):s.put('clp',f(P.one(('clap1','clap2')[w%2],.86+.055*w),'low',3200+700*w,1),i+int(rng.random()*.024*R),v*(.3+.25*rng.random()),-.6+.24*w)
    def hand(b,k,c,v,pan=-.12):v=v*(.9+.13*np.sin(2*np.pi*((b%2)*n+k)/(2*n)+seed)+.14*rng.random());s.put('drm' if c=='D' else 'tek',skin(c,v),at(b,k)+(0 if k%(n//2)==0 else int(abs(rng.normal(0,.003))*R)),v,pan if c=='D' else pan+.22)
    def jing(b,k,v):
        """a real tambourine: soft ones are dark and short, a finger on the rim; the drum machine of the first take was heard at once"""
        y=int(rng.integers(5));q=min(3,int(v*6));K=('j',q,y)
        if K not in HIT:z=np.interp(np.arange(0,len(TB)-1,1+(y-2)*.03),np.arange(len(TB)),TB);HIT[K]=G.cut(f(z,'low',(3800,5500,8000,11000)[q],1),(.07,.1,.16,.26)[q])
        s.put('rq',HIT[K],at(b,k)+int(rng.normal(0,.0015)*R),v,.42)
    def drum(b,r8,en,solo=0):
        """the pattern, and softly all that a hand does between"""
        last=r8==7;pat=[(k*2,c) for k,c in enumerate(B8[q['d']] if r8%4!=3 else B8['maqsum' if q['d']!='maqsum' else 'baladi'])] if not six else list(enumerate(NUB[(r8//2)%2]));pat=[(k,c) for k,c in pat if c!='.'];sl={k for k,_ in pat};V=(.5,.6,.78,.9,1.)[en]
        stop=n*5//8 if last and en>1 else n
        for k,c in pat:
            if k<stop:
                hand(b,k,'D' if c=='D' else 'T',V*(1 if c=='D' else .82 if c=='T' else .5))
                if c=='D':keys.append(at(b,k))
                if en>=3 and c!='D' and not PLAIN:s.put('tek',dr2[0],at(b,k),.3*V,.35)
        for k in range(stop):
            if k not in sl and (rng.random()<(.25,.35,.55,.72,.85)[en]):hand(b,k,'T',(.34 if k%2==0 else .24)*(.75+.5*rng.random()))
        if last and en>1:
            m=n-stop
            for j in range(m*2 if r8==7 and (b//8)%2 else m):w=j/(m*2 if (b//8)%2 else m);hand(b,stop+w*m,'T' if j%4!=3 else 'D',.4+.55*w)
        # riqq: all sixteenths, the accents with the drum
        if k0!=1 and (en>=2 or k0 in(2,3)):
            for k in range(n):jing(b,k,(.5 if k in sl else .12 if k%2 else .24)*(.7+.5*rng.random())*(.7+.08*en))
        if k0==0 and en>=1:
            for k,c in pat:
                if c=='D':s.put('big',big[0],at(b,k),.95*V,-.05);keys.append(at(b,k))
                else:s.put('tek',tup,at(b,k),.34*V,-.4)
        if k0 in(1,4):
            for k,c in pat:                                                            # the frame drum walks with the pattern, never four even beats: those were heard as a club
                if k<stop:s.put('big',f(tar[0 if c=='D' else 1],'low',3500 if c=='D' else 5000,1),at(b,k),(.7 if c=='D' else .3)*V*(.85+.25*rng.random()),-.3)
            if en>=2:
                for k in(((3,9) if r8%2 else (3,8,9,11)) if six else ((4,12) if r8%2==0 else (4,10,12,14))):crowd(at(b,k),.5*V)
        if k0==5 and en>=2:
            for k,c in pat:
                if c=='D':s.put('big',big[1],at(b,k),.9,0)
            for k in(4,12):crowd(at(b,k),.5)
        if k0==3 and en>=2:[s.put('tek',smp('bongoh' if k%4 else 'bongol'),at(b,k),v*.6,.5) for k,v in((0,.5),(3,.35),(4,.6),(6,.4),(8,.5),(10,.4),(12,.6),(14,.4),(15,.3))]
    def solo(b,r8):
        """two drummers talk: one bar asks, the next answers; the frame drum holds the floor"""
        for k in((0,6) if six else (0,8)):s.put('big',big[1] if k0 else big[0],at(b,k),.8,0);keys.append(at(b,k))
        rr=np.random.default_rng(seed*77+r8//2*(1 if r8%4<3 else 5));den=.45+.06*r8;w=1 if r8%2==0 else -1
        for k in range(n):
            acc=k%(3 if (r8//2)%2==0 else n//4)==0
            if r8%2 and k<2 and r8!=7:hand(b,k,'T',.3);continue
            if acc or rr.random()<den:hand(b,k,'D' if (acc and rr.random()<.5) or k==0 else 'T',(.95 if acc else .42)*(.85+.3*rng.random()),-.3*w)
            if r8>=6:hand(b,k+.5,'T',.3+.03*k,.3)
            jing(b,k,(.42 if k%4==0 else .18)*(.7+.5*rng.random()))
        if k0==5:[s.put('big',big[1],at(b,k),.8,0) for k in(0,8)]
        if k0 in(1,4):[crowd(at(b,k),.45) for k in((3,9) if six else (4,12))]
    def ground(b,r8,en,z):
        """home and fifth only. Plucked low string, with the drum"""
        lo=root-12*((root-33)//12);hm=lo;ft=lo+7 if lo+7<=46 else lo-5;gb=lo+(gh if lo+gh<=46 else gh-12);B=z=='B' and r8 in(0,1,4,5)
        I_='ebf' if k0==5 else 'upb';P_=[(k*2,c) for k,c in enumerate(B8[q['d']]) if c!='.'] if not six else [(0,'D'),(3,'T'),(6,'D'),(8,'D'),(9,'T')]
        for j,(k,c) in enumerate(P_):
            m=(gb if B else hm) if c=='D' else (ft if j%2 else hm);nx=P_[j+1][0] if j+1<len(P_) else n
            if r8==7 and k>=n*5//8:continue
            bs=P.inst(I_,m,min(1.7,(nx-k)*.75)*e,.05);bs=bs*np.exp(-np.arange(len(bs))/R/.16);s.put('bas',string('oud',reg('oud',m+12 if m<43 else m),.5,.6,rng),at(b,k),.5);s.put('bas',bs,at(b,k),(.95 if k==0 else .7)*(.7+.08*en))
        if k0 in(1,4,0) or en>=3:                                                    # an oud or the lyre keeps a small figure going
            F=(0,7,12,7,0,12) if six else (0,7,12,7,0,7,12,7)
            for j,d in enumerate(F):
                k=j*2;s.put('acc',string('oud',reg('oud',root-12+d),.4,.5+.2*(j%2==0),rng),at(b,k),(.5 if k%(n//2)==0 else .34)*(.8+.3*rng.random()),-.4)
    PAN=dict(l=0.,a=-.3,b=.32);LV=dict(qan=.8,oud=1.05,shk=.62,vln=.5,fid=.72,zur=.55,acc=.5)
    for z,x in enumerate(sh):
        b0=z*8;t=x[0]
        if t=='I':
            for r8 in range(8):
                b=b0+r8;drum(b,r8,1 if r8<2 else 2 if r8<4 else 3)
                if r8>=2:ground(b,r8,2,'A')
            N=loud(TU['C']);N=[y for y in N if y[0]>=4*n];play(W['l'],N,b0,LV[W['l']]*.95,0.);r0=[(k,1,m,.7) for k,m in zip(range(4*n-8,4*n),[nextup(0,sc)]*1+[0]*0+[12*(j//len(sc))+sc[j%len(sc)] for j in range(7)])]
            play('qan' if 'qan' in q['w'] else 'oud',r0,b0,.6,.3,'an2')
            play(W['a'],[y for y in loud(TU['A']) if y[0]<3.5*n and y[0]>=n*2-n],b0,LV[W['a']]*.7,-.3)
        elif t=='S':
            for r8 in range(8):solo(b0+r8,r8);r8>=4 and ground(b0+r8,r8,2,'A')
            if 1:
                N=[(k,l,m,.7) for w in range(4) for k,l,m in((w*2*n,2,0),(w*2*n+(3 if six else 3),2,0),(w*2*n+6,2,nextdn(0,sc) if w%2 else gh),(w*2*n+8 if not six else w*2*n+9,3,0))];play(W['l' if seed%2 else 'a'],N,b0,LV[W['l' if seed%2 else 'a']]*.75,0.)
        elif t=='X':
            i=W[x[1]];play(i,taqsim(np.random.default_rng(seed*501)),b0,LV[i]*1.15,0.)
            for r8 in range(8):
                b=b0+r8;drum(b,r8,1 if r8<4 else 2 if r8<6 else 3);ground(b,r8,1 if r8<4 else 2,'A')
            o=W['b' if x[1]!='b' else 'a'];N=[(k*n,n,(0 if k%4<2 else 7),.45) for k in range(8)]
            if o in('vln','fid','acc'):play(o,[(k*2*n,2*n-1,(0,7,0,-5)[k],.5) for k in range(4)],b0,LV[o]*.45,.35,'an2')
        else:
            who,en=(x[1],x[2]) if t!='O' else ('lab',4);p=t if t!='O' else 'A';N=TU[p];L=loud(N)
            for j,c in enumerate(who):play(W[c],L,b0,LV[W[c]]*(1. if c=='l' or 'l' not in who else .62),PAN[c] if len(who)>1 else 0.,far=j)
            if not PLAIN:
                c=[c for c in 'bal' if c not in who] or ['b','a'];i=W[c[(z+seed)%len(c)]];i=i if i!='oud' or 'qan' not in q['w'] else 'qan';play(i,fills(N),b0,LV[i]*.8,-.35 if z%2 else .35,'an2')
            for r8 in range(8):
                b=b0+r8;drum(b,r8,en);ground(b,r8,en,p)
                if k0==3 and en>=3 and r8%2==0 and 'vln' in q['w']:s.put('pad',E.line('vln',[(0,2*bar*.98,reg('vln',root),.5)],2*bar+.1,.9,vib=.15),at(b,0),.35,.3);s.put('pad',E.line('vln',[(0,2*bar*.98,reg('vln',root+7),.5)],2*bar+.1,.9,vib=.15),at(b,0),.3,-.3)
                if k0==0 and en>=3 and r8%4==0:y=E.line('fid',[(0,4*bar*.99,reg('fid',root),.5)],4*bar+.1,.9,vib=.02);s.put('pad',y,at(b,0),.4,.3)
    i=at(bars,0);s.put('big',big[0],i,1.,0);hand(bars,0,'D',1.);s.put('bas',P.inst('upb',root-12*((root-33)//12),1.4,.5),i,1.)
    for w,o in(('qan',12),('qan',0),('oud',-12)):s.put('led',string(w,reg(w,root+o),1.6,.9,rng,.6),i,.8)
    for k in('kick','vox','pad','clp','big','rq','an2','acc','tek','drm'):s.put(k,np.zeros((2,10)),0)
    for k in('led','an2','pad','acc'):s.b[k][:]=f(s.b[k],'high',120,2)
    w=lambda k,a,g:P.room(s.b[k],a)*g
    s.put('air',w('led',1.5,.3)+w('an2',1.5,.34)+w('tek',.8,.24)+w('drm',.8,.16)+w('clp',.8,.3)+w('pad',1.6,.3)+w('acc',.9,.2)+w('rq',.6,.15),0)
    s.b['tek']=(s.b['tek']+.8*f(s.b['tek'],'high',2200,1)).astype(np.float32);s.want=[-13.5,-7.6,-6.4,-6.6,-7.,-7.6,-9.,-12,-17.5] if k0!=5 else [-9,-5.8,-7.,-7.8,-8.4,-9.2,-10.6,-13.2,-18]
    LAST=s;bus=dict(drm=1.5 if k0 in(0,2,3) else 1.9,tek=1.05 if k0 in(0,2,3) else 1.45,big=1.25 if k0==0 else .95,rq=.62,clp=.34,led=.62,an2=.5,acc=.45 if k0 not in(1,4) else .55,bas=.72 if k0 in(3,5) else .5,pad=.4,air=.5)
    return P.master(s,bus,dict(bas=.45,acc=.15,pad=.3,led=.06),keys,-10.8)
if __name__=='__main__':
    a=sys.argv;x=make(int(a[2]));sf.write(a[1],x,R);json.dump(INFO,open(a[1]+'.json','w'),default=str);print(a[1],round(len(x)/R,1),'s',INFO,flush=True)
