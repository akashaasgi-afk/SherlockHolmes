#!/usr/bin/env python3
"""The hour of Ireland with Highland bagpipes in front and no voice. 2 January 2027; his word through Sherlock, 1 January 17:53: the Irish hour is approved, Scottish bagpipes the leading instrument.
  python3 tools/factory/gael.py out.wav SEED       SEED = a row of T. GAIA_PLAIN=1 before it = the same notes without what was learned, to compare
Pipes: nine real notes of a chanter and its drones, IowaSpaceWizard, freesound.org 527268 to 527278, CC0. Our own tunes from the seed, no song of anybody.
Read: Introduction to Bagpipe Music (https://mcnabbs.org/andrew/comments/pipemusic), Musical expression for five tune types (https://bagpipelessons.com/learn/video/musical-expression/), glossary of bagpipe terms (https://en.wiktionary.com/wiki/Appendix:Glossary_of_bagpipe_terms). What it became:
 nine notes only, low G to high A; the tune is written for them and never leaves them
 the bag never stops: no silence and no loud or soft inside a tune, so the sound goes on without a gap
 two equal notes are parted by a grace note, and the accent is a LONGER first note of the beat ("pulsing"), never a louder one
 doubling = high G, the note, a short higher note, the note; birl = low A cut twice by low G; the way through low G with D and E leads to a long note
 a strathspey is long-short and short-long, a jig stays even, a hornpipe and a march lean on the first
 the band is called in by two rolls of three paces; the drones enter on beat five, the note E on beat seven"""
import sys,os,json,subprocess,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import produce as P,club,eire as E
R=P.R;hz=P.hz;f=P.f;smp=club.smp;INFO={};PLAIN=bool(os.environ.get('GAIA_PLAIN'))
S9=(-2,0,2,4,5,7,9,10,12);HZ={-2:427.2,0:487.4,2:548.,4:611.,5:656.3,7:737.1,9:812.1,10:877.3,12:982.};LOUD={-2:1,0:0,2:1,4:-1,5:0,7:3.5,9:-2,10:-2,12:-2.5};JUST={4:-7,9:-8,10:-6}      # half of the pure tuning of a chanter, so guitars beside it stay in tune
_n={}
def raw(n):
    if n not in _n:_n[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/sounds/pipes/{n}.mp3','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    return _n[n]
def loop(x,a,z,w):
    """the middle of a recording as an endless sound"""
    y=x[a:z].copy();k=np.linspace(0,1,w);y[-w:]=y[-w:]*(1-k)**.5+x[a-w:a]*k**.5;return y
LOOP={}
def chanter(N,total,PA,cents=0.):
    """N = (start, length, half tones above low A) in seconds, joined without a gap: only the note changes, never the breath"""
    y=np.zeros(int(total*R)+R);x4=int(.004*R)
    for a,l,m in N:
        if m not in LOOP:x=raw(f'n{m+2}');LOOP[m]=loop(x,int(.7*R),int(2.9*R),int(.3*R))
        z=LOOP[m];r=hz(PA+m)*2**((JUST.get(m,0)+cents)/1200)/HZ[m];n=int(l*R)+x4;q=(np.arange(n)*r+(a*7919)%1*R)%(len(z)-1);o=np.interp(q,np.arange(len(z)),z);e=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/x4);j=int(a*R)
        if 0<=j<len(y)-n:y[j:j+n]+=o*e*10**(LOUD[m]/20)                      # every note of a real chanter has its own loudness, E the loudest; levelled notes sounded like a toy
    t=np.arange(len(y))/R;y*=1+.05*np.sin(2*np.pi*.31*t+PA)+.035*np.sin(2*np.pi*.83*t+2);hi=f(y,'high',2600,1);return y+1.3*hi      # the arm on the bag, and the bright edge of the reed that the mix had taken
def drones(sec,PA):
    x=raw('drones');z=loop(x,int(2*R),int(13*R),R);r=hz(PA)/489.;n=int(sec*R);o=np.interp((np.arange(n)*r)%(len(z)-1),np.arange(len(z)),z);return o
# a beat has 12 ticks. Every dance has its own pictures of a beat: (start, length)
e4=((0,3),(3,3),(6,3),(9,3));e3=((0,4),(4,4),(8,4));B=dict(
 reel=((e4,6),(((0,6),(6,3),(9,3)),3),(((0,3),(3,3),(6,6)),1)),jig=((e3,6),(((0,8),(8,4)),4)),
 strathspey=((((0,9),(9,3)),5),(((0,3),(3,9)),4),(e3,2)),march=((((0,9),(9,3)),5),(((0,12),),2),(((0,6),(6,3),(9,3)),2)),
 hornpipe=((((0,4),(4,2),(6,4),(10,2)),6),(e3,1),(((0,6),(6,4),(10,2)),2)),polka=((((0,6),(6,3),(9,3)),4),(((0,6),(6,6)),4),(e4,1)),air=((((0,12),),4),(((0,18),(18,6)),5),(((0,24),),2)))
# where the tune is at home on the nine notes: home, the chords of its two parts (root on the chanter, tones), eight dance bars each
def tri(r,minor=0):return (r,{r%12,(r+(3 if minor else 4))%12,(r+7)%12})
A_,G_,D_,Bm,Em,Fm=tri(0),tri(-2),tri(5),tri(2,1),tri(7,1),tri(-3,1)
HOME=dict(A=(0,'mixolydian',(A_,A_,G_,G_,A_,A_,G_,A_),(A_,G_,A_,D_,A_,G_,G_,A_)),B=(2,'minor of five and seven notes',(Bm,Bm,A_,A_,Bm,G_,A_,Bm),(Bm,A_,Bm,D_,Bm,G_,A_,Bm)),D=(5,'major',(D_,D_,G_,A_,D_,G_,A_,D_),(Bm,G_,D_,A_,Bm,G_,A_,D_)),E=(7,'dorian',(Em,Em,D_,D_,Em,Em,D_,Em),(Em,D_,G_,A_,Em,D_,D_,Em)))
def tune(r,kind,home):
    """AABB, eight bars of two beats a part. The first bar comes back in bar five, the sequence one step lower in bar three, both parts end alike. Strong notes are tones of the chord"""
    h,_,CA,CB=HOME[home];Q=[i for i,m in enumerate(S9)];W=np.array([w for _,w in B[kind]],float);pen=lambda i,c:0 if S9[i]%12 in c[1] else 1
    def rhythm():
        if kind=='air':k=int(r.choice(len(W),p=W/W.sum()));return ((0,12),(12,12)) if k==0 else B[kind][k][0]
        o=[]
        for b in(0,1):o+=[(a+12*b,l) for a,l in B[kind][int(r.choice(len(W),p=W/W.sum()))][0]]
        return tuple(o)
    def bar(C,a,goal,g):
        rh=rhythm();best=None
        for _ in range(300):
            x=[a]
            for j in range(1,len(rh)):x.append(int(np.clip(x[-1]+r.choice((-3,-2,-1,-1,0,1,1,2,3)),0,8)))
            d=np.diff(x+[goal]);v=sum((9 if t%12==0 else 1.2 if l>=6 else .5)*pen(i,C) for i,(t,l) in zip(x,rh))+2*(abs(d)>2).sum()+2.2*(d==0).sum()+2.5*(abs(d[-1])>2)+.7*abs(np.mean(x)-g)+2*(len(set(x))<min(3,len(x)))+r.random()
            if best is None or v<best[0]:best=(v,x)
        return [[t,l,i] for (t,l),i in zip(rh,best[1])]
    def part(CH,g,top):
        near=lambda i,c:min((k for k in Q if S9[k]%12 in c[1]),key=lambda k:(abs(k-i),k));st=[near(int(np.clip(g+r.integers(-2,3),0,8)),c) for c in CH];st[0]=near(top,CH[0]);st[4]=st[0];hm=min(Q,key=lambda k:(S9[k]%12!=h%12,abs(k-4)));o=[]
        for k in range(8):
            if k==4:o.append([list(n) for n in o[0]]);continue
            if k==2:
                y=[[t,l,int(np.clip(i+(-1 if top>3 or h else 1)*1,0,8))] for t,l,i in o[0]]
                if sum(pen(n[2],CH[k]) for n in y if n[0]%12==0)==0:o.append(y);continue
            if k==7:
                y=bar(CH[k],st[k],hm,g)[:];y=[n for n in y if n[0]<12];y.append([12,12,hm]);o.append(y);continue
            o.append(bar(CH[k],st[k],st[(k+1)%8],g))
        return o
    a=part(CA,3 if home!='E' else 4,int(r.choice((1,3))));b=part(CB,6,int(r.choice((5,8,7))));b[6]=[list(n) for n in a[6]];b[7]=[list(n) for n in a[7]]
    flat=lambda p:[(k*24+t,l,S9[i]) for k,x in enumerate(p) for t,l,i in x];return flat(a),flat(b),[c[0] for c in CA],[c[0] for c in CB],[c[1] for c in CA],[c[1] for c in CB]
def fingers(N,e,r):
    """what the fingers of a piper add. N = (tick, length, note); e = seconds of a tick. Gives seconds, joined"""
    o=[];g=.03;up=lambda m:{-2:5,0:5,2:5,4:5,5:7,7:9,9:10,10:12,12:10}[m];n=len(N)
    for j,(t,l,m) in enumerate(N):
        a=t*e;d=l*e;strong=t%12==0
        if PLAIN:o.append((a,d*.96,m));continue
        nx=N[j+1] if j+1<n else None;pulse=min(.03,.22*d) if strong and l<9 else 0             # the accent is time
        if j and N[j-1][0]%12==0 and N[j-1][1]<9:a+=min(.03,.22*N[j-1][1]*e);d-=min(.03,.22*N[j-1][1]*e)
        d+=pulse;same=o and o[-1][2]==m and abs(o[-1][0]+o[-1][1]-a)<.01;q=[]
        if l>=12 and m==0 and d>.3:q=[(10,g),(0,.05),(-2,g),(0,.045),(-2,g)]                                                 # birl
        elif l>=9 and m>2 and d>.3 and strong and r.random()<.5:q=[(-2,.045),(5,g),(-2,.03),(7,g)]                       # through low G with D and E
        elif strong and l>=6 and d>.2:q=([(10,g)] if m<10 else [])+[(m,.05),(up(m),g)]                                   # doubling
        elif strong or same:q=[((10 if m<10 else up(m)) if (t//12)%2==0 or same and m>=5 else up(m),g)]
        elif l<=3 and r.random()<.12:q=[(7 if m<7 else 12,g)]
        if same and q and q[0][0]==m:q=q[1:]
        for p,w in q:o.append((a,w,p));a+=w;d-=w
        o.append((a,max(d,.03),m))
    return [(a,(o[j+1][0]-a if j+1<len(o) else d),m) if not PLAIN else (a,d,m) for j,(a,d,m) in enumerate(o)]
def cut(x,sec):n=min(len(x),int(sec*R));x=x[:n].copy();k=min(n,int(.03*R));x[-k:]*=np.linspace(1,0,k);return x/abs(x).max()
def snare(v,rng):
    """the high, hard side drum of a pipe band: a real snare, tuned up, short; soft strokes are darker"""
    x=cut(smp(('sn1','sn2')[int(rng.integers(2))],1.28+.05*rng.random()),.1+.1*v);return cut(f(x,'high',230,2)+.5*v*f(x,'high',3000,2) if v>.5 else f(f(x,'high',230,2),'low',3500+6000*v,1),.2)
def own(n,rate):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/sounds/{n}.mp3','-ac','1','-ar',str(int(R/rate)),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);return x[np.argmax(abs(x)>.03*abs(x).max()):]
def real(n,rate,sec,low=0):
    x=own(n,rate) if os.path.exists(f'{H}/sounds/{n}.mp3') else smp(n,rate)
    return cut(f(x,'low',low,1) if low else x,sec)
def hand(p,v,rng):
    """frame drum: two real recordings, the hand behind the skin makes it higher"""
    x=real(*(('frame',.82),('frame',1.02),('frames',1.),('frames',1.22))[p],(.5,.35,.25,.18)[p]);return cut(f(x,'low',1500+6000*v,1)*(1-.0*v),.5)
# side drum scores of two dance bars: 0 to 4 loud, r = a pressed roll. sixteenths; of a jig twelve
SCORE=dict(reel=('4.23142342r.4232','42.34.23142r4.23','4r.24.3242334232'),jig=('4.2342423r.2','42r423423242','4.r42.423423'),strathspey=('4..3r..24..3r.33','43..4r..4..242r.','4..24..3r.4.2433'),march=('4..2r.4.4.32r.4.','4.r.4.234..2r.43','4r..4..24.2342r.'),hornpipe=('4.233.423.424r.3','42.34.2r4.23423.','4.2r4.234.2343r.'),polka=('4.3.4.234.3.4r..','4.324.3.4.32r.3.','42324.3r42323.4.'),air=('2...............','2.......1.......','2.....1.....1...'))
# shape: eight bars each. (tune, parts, who, energy): p pipes, q second piper, a b c the friends, 0 to 4 energy, R a rest that does not sleep, I opening, O end
SH=([('I',),(1,'AA','p',1),(1,'BB','pq',2),(1,'AB','pa',3),('R',1,'AB','ab'),(2,'AA','pq',3),(2,'BB','pqa',4),(2,'AA','ac',3),('R',2,'BB','b'),(2,'AA','pqa',4),(2,'BB','pqab',4),(1,'AB','pqa',4),(1,'AB','pqab',4),('O',)],
    [('I',),(1,'AA','ab',2),(1,'BB','abc',2),(1,'AA','pq',3),(1,'BB','pqa',4),('R',1,'AA','ac'),(2,'AA','pq',4),(2,'BB','pqa',4),(2,'AB','ab',3),('R',1,'BB','b'),(2,'AA','pqab',4),(2,'BB','pqab',4),(2,'AB','pqa',4),('O',)],
    [('I',),(1,'AB','pa',2),(2,'AB','pq',3),(1,'AB','pqa',4),('R',2,'AB','bc'),(1,'AA','pq',4),(2,'BB','pqb',4),(1,'BB','ab',3),(2,'AA','pqa',4),('R',1,'AB','a'),(2,'AB','pqa',4),(1,'BB','pqab',4),(2,'AB','pqab',4),('O',)])
K=('reel','jig','hornpipe','polka','strathspey','march')
# friends: fid vln fiddles, flt flute, rec whistle, acc accordion, hrp harp, dul dulcimer. bed = what carries them; floor: band side drums and bass drum, feet boards and frame drum, club a straight kick and a synth bass
T={1:dict(title='The Gate Stands Open',k=('march','reel'),home=('A','A'),PA=70,bpm=114,fr=('fid','flt','acc'),bed='gtr',floor='band',form=0),
 2:dict(title='Nine Waves of Galway Light',k=('jig','reel'),home=('B','D'),PA=69,bpm=119,fr=('rec','fid','acc'),bed='gtr',floor='feet',form=1),
 3:dict(title='Copper Hill, Running Feet',k=('reel','reel'),home=('A','B'),PA=71,bpm=122,fr=('vln','flt','rec'),bed='gtr',floor='club',form=2),
 4:dict(title='The Long Table',k=('polka','reel'),home=('D','A'),PA=70,bpm=126,fr=('acc','fid','flt'),bed='pno',floor='feet',form=1),
 5:dict(title='Snow on the Drum',k=('strathspey','reel'),home=('A','A'),PA=70,bpm=118,fr=('fid','rec','dul'),bed='hrp',floor='band',form=0),
 6:dict(title='Two Rivers Shake Hands',k=('hornpipe','jig'),home=('D','B'),PA=68,bpm=112,fr=('flt','acc','fid'),bed='gtr',floor='feet',form=2),
 7:dict(title='Lanterns over the Strand',k=('jig','jig'),home=('E','A'),PA=69,bpm=121,fr=('rec','vln','acc'),bed='dul',floor='club',form=1),
 8:dict(title='The Kind Giant Walks Home',k=('march','jig'),home=('D','D'),PA=70,bpm=108,fr=('flt','fid','acc'),bed='pno',floor='band',form=1),
 9:dict(title='Heather Wire',k=('reel','strathspey'),home=('B','B'),PA=71,bpm=124,fr=('dul','vln','flt'),bed='pno',floor='club',form=0),
 10:dict(title='A Coat of Green Wind',k=('hornpipe','reel'),home=('A','D'),PA=69,bpm=116,fr=('fid','acc','rec'),bed='hrp',floor='feet',form=0),
 11:dict(title='Twelve Brothers and a Moon',k=('strathspey','jig'),home=('B','A'),PA=70,bpm=115,fr=('vln','flt','acc'),bed='gtr',floor='band',form=2),
 12:dict(title='Stone Boat, Silver Oar',k=('polka','polka'),home=('A','E'),PA=68,bpm=128,fr=('acc','rec','vln'),bed='gtr',floor='feet',form=2),
 13:dict(title='The Lighthouse Learns to Reel',k=('jig','reel'),home=('D','E'),PA=71,bpm=120,fr=('flt','vln','dul'),bed='gtr',floor='club',form=2),
 14:dict(title='Bread, Salt and a Tune',k=('hornpipe','hornpipe'),home=('D','A'),PA=70,bpm=110,fr=('fid','dul','acc'),bed='pno',floor='feet',form=0),
 15:dict(title='Ravens Mind the Morning',k=('march','strathspey'),home=('B','D'),PA=69,bpm=106,fr=('rec','acc','vln'),bed='hrp',floor='band',form=1),
 16:dict(title='Sparks from the Blue Forge',k=('reel','jig'),home=('E','B'),PA=70,bpm=123,fr=('vln','acc','rec'),bed='gtr',floor='club',form=0),
 17:dict(title='The Bridge Hums Back',k=('reel','polka'),home=('D','A'),PA=68,bpm=121,fr=('flt','fid','dul'),bed='pno',floor='band',form=2),
 18:dict(title='Everyone Home by Starlight',k=('jig','hornpipe'),home=('A','D'),PA=71,bpm=117,fr=('acc','rec','fid'),bed='hrp',floor='feet',form=1)}
LOW=dict(acc=-12,hrp=0,dul=0,fid=0,vln=0,flt=0,rec=0)
def make(seed):
    q=T[seed];rng=P.rng=np.random.default_rng(seed);sh=SH[q['form']];bars=8*len(sh);s=P.Song(q['bpm'],bars,.5);st=s.st;beat=4*st/R;e=beat/12;PA=q['PA'];TU={i+1:(k,h,tune(np.random.default_rng(seed*7919+i),k,h)) for i,(k,h) in enumerate(zip(q['k'],q['home']))};keys=[];PL=PLAIN
    INFO.update(bpm=q['bpm'],root=PA+HOME[q['home'][1]][0],mode=HOME[q['home'][1]][1],kind=' into '.join(q['k']),lead='Highland pipes',friends='+'.join(q['fr']),floor=q['floor'],bed=q['bed'],title=q['title'])
    def notes(t,parts):
        N=[]
        for k,p in enumerate(parts):N+=[(a+k*192,l,m) for a,l,m in TU[t][2][0 if p=='A' else 1]]
        return N
    def pipes(b0,t,parts,second):
        N=notes(t,parts);tot=len(parts)*16*beat
        for w in range(1+second):y=chanter(fingers(N,e,np.random.default_rng(seed*100+b0+w)),tot,PA,(0,5)[w]);s.put('pip',y[:int(tot*R)+300],s.at(b0,0)+int(w*.009*R),.9 if w==0 else .6,(-.06,.3)[w] if second else 0)
    def friend(b0,t,parts,i,w,g,pan):
        """strings, flute, squeeze box: here loud and soft exists, and a breath every two bars"""
        o=[];tr=PA+LOW[i];n=0
        for a,l,m in notes(t,parts):
            v=(.95 if a%24==0 else .85 if a%12==0 else .7)*(.84+.3*np.sin(np.pi*min(1,(a%48)/42)));d=l*e*.985;T0=a*e+.008*(w+1)
            if not PL and l>=6 and d>.2 and w<2:up=min(x for x in [z+o_ for o_ in(0,12) for z in S9] if x>m);o+=[(T0,d/2,tr+m,v),(T0+d/2,.035,tr+up,.5),(T0+d/2+.035,d/2-.035,tr+m,v*.9)]
            else:o.append((T0,d,tr+m,v))
        if i in('hrp','dul','pno'):
            for a,d,m,v in o:s.put('frd',P.inst(i,m,min(1.2,d+.5),.25),s.at(b0,0)+int(a*R),v*g*.9,pan)
        else:y=E.line(i,o,len(parts)*16*beat,(.5,.6,.72)[w],vib=.12 if i not in('acc','rec') else .03);y=f(y,'low',3000,1)*.85 if i=='acc' else y;s.put('frd',y[:s.n-s.at(b0,0)],s.at(b0,0),g,pan)
    sn=[[snare(v,rng) for _ in range(5)] for v in(.15,.35,.55,.8,1.)];ten=[real('tomh',v,.45) for v in(.8,.95,1.12)];big=[real('big',.9,.75),real('big',1.25,.35)];HIT=[[[hand(p,v,rng) for _ in range(2)] for v in(.2,.45,.7,1.)] for p in range(4)];kick=cut(P.kick(50,.15,150,.25,1.8)+.5*np.pad(big[1],(0,20000))[:len(P.kick(50,.15,150,.25,1.8))],.4)
    def sd(b,k,v,g=1.,pan=.22):s.put('snare',sn[int(np.clip(round(v*4),0,4))][int(rng.integers(5))],int((b*16+k)*st),v*g*(.94+.12*rng.random()),pan)
    def roll(b,k,n,a,z,g=1.):
        m=max(2,int(n*st/R/.032))
        for j in range(m):sd(b,k+j*n/m,(a+(z-a)*j/m)*(.72 if j%2 else .8),g)
    def skin(b,k,p,v,pan=-.2):s.put('tai',HIT[p][int(np.clip(round(v*3),0,3))][int(rng.integers(2))],int((b*16+k)*st),v,pan)
    def harm(t,b,part):
        _,h,(a,b_,ra,rb,ca,cb)=TU[t];C=ra if part=='A' else rb;return [C[(2*b)%8],C[(2*b+1)%8]],[(ca if part=='A' else cb)[(2*b)%8],(ca if part=='A' else cb)[(2*b+1)%8]]
    fz=lambda m,lo:m-12*((m-lo)//12)                              # into the octave above lo
    for z,x in enumerate(sh):
        b0=z*8;rest=x[0]=='R';I=x[0]=='I';O=x[0]=='O'
        if I:t,parts,who,en=1,'AA','',1
        elif O:t,parts,who,en=1,'AB','pqab',4
        elif rest:_,t,parts,who=x;en=1
        else:t,parts,who,en=x
        kind=TU[t][0];tri_=kind=='jig';nxt=z+1<len(sh) and not rest and sh[z+1][0] not in('R',)
        if 'p' in who:pipes(b0,t,parts,'q' in who)
        pw='p' in who;g=.62 if pw else .95
        for w,c in enumerate('abc'):
            if c in who:friend(b0,t,parts,q['fr'][w],w if not(rest or not pw) else min(w,1),g*(1,.8,.6)[min(w,2)],(-.35,.4,.1)[w])
        dr=P.f(drones(8*16*st/R+.05,PA),'high',95,2)
        if not I:s.put('drn',dr*np.minimum(1,np.minimum(np.arange(len(dr)),np.arange(len(dr))[::-1])/(.02*R)),s.at(b0,0),.5 if pw else .3)
        for b in range(b0,b0+8):
            r8=b-b0;pt=parts[r8//4];last=r8==7;left=8-r8;c0,cs=harm(t,r8%4,pt)
            # drums lead
            if q['floor']=='band' and not(I and r8<2):
                sc=SCORE[kind][(r8//2+seed)%3];w=16/len(sc);G=(.35,.5,.75,.9,1.)[en]
                if rest:G=.4
                for k,c in enumerate(sc):
                    if last and not O and k*w>=8:break
                    if c=='r':roll(b,k*w,2*w if tri_ is False else w,.45,.75,G)
                    elif c!='.':sd(b,k*w,int(c)/4,G)
                for k,p,v in((0,0,1.),(8,0,.85),(6 if not tri_ else 16/3,1,.5),(14 if not tri_ else 40/3,1,.55)):
                    if p==0 or en>=2:s.put('kick',big[p],int((b*16+k)*st),v*(.75+.06*en));(p==0 and keys.append(int((b*16+k)*st)))
                for k,p in((4,0),(7,1),(10,2),(12,0),(15,1)) if not tri_ else ((8/3,0),(4,1),(20/3,2),(32/3,0),(12,1)):
                    if en>=2:s.put('tom',ten[(p+r8)%3],int((b*16+k)*st),.5+.08*en,(-.45,.45)[p%2])
            if (q['floor']=='feet' or I or rest) and not(I and r8<2):
                pa,lv=(E.JIG if tri_ else E.REEL)[(r8//4+seed)%3];w=16/len(pa);G=.95 if q['floor']=='feet' else .7
                for k,c in enumerate(pa):
                    if c!='.':skin(b,k*w,int(c),G*int(lv[k])/4*(.7+.08*en))
                    elif en>2 and rng.random()<.5:skin(b,k*w,1,.2)
            if q['floor']=='feet' and not(I and r8<4):
                for k in(0,4,8,12):i=s.at(b,k);keys.append(i);s.put('kick',big[1] if en<2 else kick,i,(.5,.6,.75,.9,1.)[en]*(1 if k%8==0 else .8));s.put('sho',smp('cajon1',.8),i,.5,0)
                if en>=3:
                    for k in(4,12):[s.put('clp',smp(c),s.at(b,k)+int(d*R),.6,p) for c,d,p in(('clap1',0,-.3),('clap2',.011,.35))]
                    if (z+seed)%2:[s.put('hat',smp('linn/tamb'),s.at(b,k),.3*(1 if k%8==4 else .55),.5) for k in((0,4,6,8,12,14) if not tri_ else (0,4,8,12))]
                    else:[s.put('hat',smp('stick',1.1),s.at(b,k*1.),.33*(1 if k%8==0 else .6),-.45) for k in((0,3,6,8,11,14) if not tri_ else (0,8/3,4,8,32/3,12))]
            if q['floor']=='club' and not(I and r8<2):
                for k in(0,4,8,12):
                    i=s.at(b,k)
                    if last and k>=8 and not O:continue
                    s.put('kick',kick,i,(.7,.75,.95,1.,1.)[en]);keys.append(i)
                if en>=2:
                    for k in(4,12):[s.put('clp',smp(c_),s.at(b,k)+int(d_*R),.6,p_) for c_,d_,p_ in(('clap1',0,-.3),('clap2',.011,.35))];sd(b,k,.7,.6,0)
                    for k in((2,6,10,14) if not tri_ else (8/3,20/3,32/3,44/3)):s.put('hat',smp('linn/tamb'),int((b*16+k)*st),.5,.2)
                    sc=SCORE[kind][(r8//2+seed)%3];w=16/len(sc)
                    if en>=3:[sd(b,k*w,int(c)/4,.4,-.3) for k,c in enumerate(sc) if c not in'.r']
                for k in range(0,16,1 if not tri_ else 4):s.put('hat',smp('hc1' if k%4 else 'hc2'),s.at(b,k),(.3,.12,.2,.14)[k%4]*(.5+.12*en),-.15)
            # the line of eight is heard: two rolls of three paces, or a run into the next part
            if I and r8<2:
                if r8==0:roll(b,0,7,.5,.95);roll(b,8,7,.5,1.)
                else:[sd(b,k,v,1.) for k,v in((0,1.),(4,.8),(8,.9),(10,.6),(12,1.),(14,.7),(15,.8))]
                for k in(0,4,8,12):s.put('kick',big[0],s.at(b,k),.8)
            elif rest and r8>=4:                                # a rest never sleeps: the side drum climbs for four bars
                for k in range(0,16,2 if left>2 else 1):sd(b,k,.3+.14*(4-left)+.012*k,.9)
            elif last and not O:
                m=6 if tri_ else 8
                for k in range(m):sd(b,8+k*8/m,.5+.5*k/m,.9);skin(b,8+k*8/m,(1,2,1,3)[k%4],.5+.5*k/m,.3)
            # what carries: strings or keys play root, fifth and, where it fits, the third; bass = the root of the chord
            if not(I and r8<4):
                for h_ in(0,1):
                    ro=PA+c0[h_];lo=fz(ro,50);third=[lo+d for d in range(1,12) if (c0[h_]+d)%12 in cs[h_] and d in(3,4)][0]-lo;bed=q['bed'];i0=b*16+h_*8;bg=(.35,.5,.75,.85,.9)[en]
                    if bed=='gtr':
                        for k,v in(((0,1.),(8/3,.45),(4,.8),(20/3,.5)) if tri_ else ((0,1.),(2,.45),(3,.35),(4,.8),(6,.6),(7,.35))):
                            if en<2 and k not in(0,4):continue
                            for j,(m,p) in enumerate(((0,-.5),(7,-.4),(12,-.3),(19,-.45))):s.put('gtr',P.inst('gtr',lo+m,2*st/R,.05),int((i0+k)*st)+int((j if k%4==0 else 3-j)*.006*R),v*.5*bg,p)
                    elif bed=='pno':
                        for k in(0,4):s.put('gtr',P.inst('pno',lo-12 if lo>=48 else lo,.3,.08),int((i0+k)*st),.6*bg,-.2)
                        for k in((2,6) if not tri_ else (8/3,20/3)):[s.put('gtr',P.inst('pno',(lo+m) if lo+m<=72 else lo+m-12,.22,.06),int((i0+k)*st),.45*bg,p) for m,p in((7,-.3),(12,.1),(12+third,.3))]
                    else:
                        A=(0,7,12,12+third,19,12+third,12,7);n=6 if tri_ else 8
                        for k in range(n):s.put('gtr',P.inst(bed,lo+A[k%8],.9,.3),int((i0+k*8/n)*st),.55*bg*(1 if k==0 else .75),(-.4,.3)[k%2])
                    n_=fz(ro,33)
                    if en>=1 and not(rest and r8<2):
                        if q['floor']=='club':
                            for k in((2,6) if not tri_ else (8/3,20/3)):
                                s.put('bas',P.inst('ebf',n_,2.2*st/R,.03),int((i0+k)*st),1.)
                        else:
                            for k,v in(((0,1.),(4,.75)) if en>=2 else ((0,1.),)):s.put('bas',P.inst('upb',n_ if k==0 or (n_+7)>45 else n_+7,3.4*st/R,.05),int((i0+k)*st),v)
    # two rolls, drones on beat five, E on beat seven
    d=drones(28*beat+.03,PA);k=int(.35*R);d[:k]*=np.linspace(0,1,k)**2;d[-960:]*=np.linspace(1,0,960);s.put('drn',P.f(d,'high',95,2),s.at(1,0),.55);s.put('pip',chanter([(0,10*beat+.01,7)],11*beat,PA),s.at(1,8),.8);pipes(4,1,'A',0)
    i=s.at(bars,0);h1=HOME[q['home'][0]][0];m=fz(PA+h1,50)                                   # one last stroke together, and the bag lets go
    s.put('kick',big[0],i,1.);s.put('bas',P.inst('upb',fz(PA+h1,33),1.6,.6),i,1.);s.put('snare',sn[4][0],i,.8);s.put('pip',chanter([(0,1.5*beat,min(S9,key=lambda v:(v%12!=h1%12,abs(v-4))))],2*beat,PA)[:int(1.6*beat*R)],i,.8);[s.put('gtr',P.inst('gtr',m+d,1.7,.5),i+int(j*.008*R),.6,(-.3,.3)[j%2]) for j,d in enumerate((0,7,12,19))]
    for k,x in s.b.items():
        if k in('pip','frd'):x[:]=f(x,'high',190,2)
    for k in('kick','vox','sho','clp','hat','snare','tom','tai','frd','gtr','bas'):s.put(k,np.zeros((2,10)),0)
    w=lambda k,a,g:P.room(s.b[k],a)*g
    s.put('air',w('pip',1.,.2)+w('frd',1.2,.28)+w('tai',.7,.22)+w('snare',.8,.22)+w('clp',.9,.25)+w('gtr',.8,.15),0);s.want=[-9.,-5.8,-7.4,-7.8,-7.8,-7.8,-8.6,-12.5,-20.]
    global LAST;LAST=s
    bus=dict(kick=1.1,tai=1.9,tom=.95,snare=1.25,sho=.75,clp=.95,hat=1.1,pip=1.2,frd=.5,gtr=.45,bas=.66,drn=1.2,air=.5)
    if q['floor']=='club':bus.update({k:bus[k]*v for k,v in dict(snare=1.5,tai=1.6,hat=1.7,clp=1.7,kick=1.2,sho=1.5,frd=1.25,pip=.92).items()})
    return P.master(s,bus,dict(bas=.55,gtr=.25,drn=.25,pip=.08),keys,-10.5)
if __name__=='__main__':
    a=sys.argv;x=make(int(a[2]));sf.write(a[1],x,R);json.dump(INFO,open(a[1]+'.json','w'),default=str);print(a[1],round(len(x)/R,1),'s',INFO,flush=True)
