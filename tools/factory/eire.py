#!/usr/bin/env python3
"""One model record for the hour of Ireland with NO sung voice (laws 32, 40). 1 January 2027, from countries/Ireland.md and Wikipedia, Irish traditional music (CC BY-SA).
  python3 tools/factory/eire.py out.wav SEED       GAIA_PLAIN=1 before it = the same notes without what was learned, to compare
Our own tune from the seed, no song of anybody. A set: a jig (the beat in three) goes over into a reel (the beat in four) without a pause and without a change of speed.
What the lesson became:
 a tune has two parts of eight bars, each played twice (AABB), and the whole tune two or three times
 players are in unison and follow the leader; each adds small turns of his own: nobody plays chords over the tune, a bouzouki has only root and fifth, and a low note (drone) goes through
 two equal notes are parted by a CUT (a very short higher note); a long note becomes a ROLL: note, above, note, below, note, growing a little
 strong beats stand on tones of the chord (law 39), and the bass is the root of the same chord"""
import sys,os,json,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,club
R=P.R;hz=P.hz;f=P.f;smp=club.smp;INFO={};PLAIN=bool(os.environ.get('GAIA_PLAIN'))
def bar_(r,Q,ch,n,a,b,g):
    """one bar of 2 beats with n notes each: starts on a, leads to b; the first of every beat is a tone of the chord; best of many tries"""
    best=None
    for _ in range(400):
        x=[a]
        for j in range(1,2*n):x.append(int(np.clip(x[-1]+r.choice((-2,-1,-1,1,1,2,3,-3)),0,len(Q)-1)))
        d=np.diff(x+[b]);ok=Q[x[n]]%12 in ch;v=(0 if ok else 9)+2*(abs(d)>2).sum()+3*(abs(d[-1])>2)+1.5*(d==0).sum()-.5*sum(Q[i]%12 in ch for i in x)+1.5*max(0,(np.abs(np.convolve(np.sign(d),(1,1,1,1),'valid'))==4).sum())+2*(len(set(x))<4)+.8*abs(np.mean(x)-g)+r.random()
        if best is None or v<best[0]:best=(v,x)
    return best[1]
def tune(r,sc,n,sev):
    """AABB in scale steps. Two chords take turns: the home chord and the one a step below (or the fifth), as in very many dance tunes. Gives notes (eighth, length, semitone) and the chord of every bar"""
    Q=[12*o+x for o in(-1,0,1,2) for x in sc if -5<=12*o+x<=17];z=lambda m:min(range(len(Q)),key=lambda i:abs(Q[i]-m));I={0,sc[2],7};V={(x+sev)%12 for x in(0,4,7)};G=len(sc)
    PA=[I,I,V,V,I,I,V,I];PB=[I,V,I,V,I,V,V,I];lo,hi=z(5),z(12);near=lambda i,c:min((k for k in range(len(Q)) if Q[k]%12 in c),key=lambda k:(abs(k-i),k))
    def part(C,g,s):
        st=[near(g+int(r.integers(-1,2)),c) for c in C];st[0]=near(s,I);st[4]=st[0];st[7]=z(0) if g==lo else z(0);B=[]
        for k in range(8):
            if k==4:B.append(list(B[0]));continue
            if k==2 and g==lo:                                   # the first idea again, a step lower: the sound of the old dance tunes
                B.append([int(np.clip(i-1,0,len(Q)-1)) for i in B[0]]) if sev in(10,-2) else B.append(bar_(r,Q,C[k],n,st[k],st[k+1],g));continue
            B.append(bar_(r,Q,C[k],n,st[k],st[(k+1)%8],g))
        return B
    a=part(PA,lo,z(7) if r.random()<.5 else z(0));b=part(PB,hi,z(12));b[6]=list(a[6]);b[7]=list(a[7])
    def out(B):
        o=[]
        for k,x in enumerate(B):
            j=0
            while j<2*n:
                l=1
                if k%8==7 and j>=n:o.append((k*2*n+n,n-1,0 if Q[x[n]]<7 else 12));o.append((k*2*n+2*n-1,1,Q[x[-1]]));break
                if j%n==0 and ((k in(1,5) and j==0) or (k==3 and j==n)):l=n if n==3 else 2      # room for a roll
                o.append((k*2*n+j,l,Q[x[j]]));j+=l
        return o
    return out(a),out(b),PA,PB
def src(i,m):h=hz(m);q=min(P.PITCH[i],key=lambda q:abs(np.log(q[1]/h)));return P.one(q[0]),h/q[1]
def line(i,N,total,bite=.5,rng=None,vib=.16):
    """a player who does not put the bow down: N = (start, length, note, loudness) in seconds. The steady middle of the recording goes on, notes are joined; only strong notes get the bite of the recording"""
    y=np.zeros(int(total*R)+R)
    for a,l,m,v in N:
        x,r=src(i,m);n=int((l+.014)*R);t=np.arange(n)/R;E=min(len(x)-4,int(1.3*R));A=int(E*.4);L=E-A;w=int(.25*L);z=x.copy();k=np.linspace(0,1,w);z[E-w:E]=x[E-w:E]*(1-k)**.5+x[A-w:A]*k**.5
        on=np.argmax(abs(x)>.25*abs(x).max());s0=max(0,on-int(.004*R)) if v>bite else on+int(.03*R)
        c=vib*np.sin(2*np.pi*5.4*t)*np.clip((t-.2)/.25,0,1)-(.5*np.exp(-t/.02) if v>bite else 0);p=s0+np.cumsum(r*2**(c/12));q=np.where(p<E,p,A+(p-A)%L);o=np.interp(q,np.arange(len(z)),z);o/=np.sqrt((x[A:E]**2).mean())*4+1e-9
        e=np.minimum(1,t/(.005 if v>bite else .009))*np.minimum(1,(t[-1]-t)/.012);j=int(a*R)
        if 0<=j<len(y)-n:y[j:j+n]+=np.clip(o,-1.4,1.4)*e*v
    return y
def turns(N,sc,root,e,n,who,r):
    """cuts and rolls. N in eighths; gives seconds"""
    S=[root+12*o+x for o in range(-2,4) for x in sc];up=lambda m:min(x for x in S if x>m);dn=lambda m:max(x for x in S if x<m);o=[];pre=None
    for a,l,m in N:
        m=root+m;strong=int(a)%n==0;v=(.98 if int(a)%(2*n)==0 else .86) if strong else (.66 if n==3 and a%3==1 else .74);t=a*e
        if n==3:t+=(0,.10,.04)[int(a)%3]*e*.6          # the jig is not even: long, short, middle (law 7, a pattern)
        elif int(a)%2:t+=.08*e
        if PLAIN:o.append((t,l*e*.97,m,.8));continue
        if l>=2 and l*e>.22:
            d=l*e;q=min(.042,d/8);h=(d-2*q)/3;c=(.9,.8,1.) if who%2==0 else (1.,.84,.94)
            for a0,d0,m0,v0 in((0,h,m,c[0]),(h,q,up(m),.6),(h+q,h,m,c[1]),(2*h+q,q,dn(m),.6),(2*h+2*q,h,m,c[2])):o.append((t+a0,d0,m0,v*v0))
        elif pre==m or (strong and r.random()<(.16,.26,.1)[who%3]):g=.034;o.append((t,g,up(up(m)) if who%2 else up(m),.55));o.append((t+g,l*e-g,m,v))
        else:o.append((t,l*e*.985,m,v))
        pre=m
    return o
def skin(pitch,v,rng):
    """bodhran: a goatskin, the hand behind it makes the tone higher, the stick gives the tick"""
    t=np.arange(int(.34*R))/R;h=(74,92,121,160)[pitch];x=np.sin(2*np.pi*np.cumsum(h*(1+.55*np.exp(-t/.016)))/R)*np.exp(-t/(.13,.1,.07,.05)[pitch])+.45*np.sin(2*np.pi*h*1.59*t)*np.exp(-t/.05)+.25*np.sin(2*np.pi*h*2.3*t)*np.exp(-t/.03)
    w=rng.standard_normal(len(t));x+=f(w,'band',(900,3200+3600*v),2)*np.exp(-t/.007)*(.5+.9*v)+f(w,'band',(250,800),2)*np.exp(-t/.022)*.5;return x/abs(x).max()
# jig: 12 eighths = 2 bars; reel: 16 sixteenths of the page = 2 bars. Capital = loud, digit of the tone below
JIG=(('0.11.00.12.1','4.23.34.23.2'),('0.10.11.10.2','4.32.43.32.4'),('01101.01201.','42342.42343.'))
REEL=(('0.1201.10.1201.2','4.2342.24.2342.3'),('0.10.1.20.10.12.','4.24.2.44.24.34.'),('0110011001100112','4232432342324343'))
def make(seed):
    r=np.random.default_rng(seed*7919);pick=lambda L:L[int(r.integers(len(L)))];rng=P.rng=np.random.default_rng(seed);bpm=int(r.integers(114,121));bars=104;s=P.Song(bpm,bars,.5);st=s.st;beat=4*st/R;root=pick((62,64,62,67-12+5));root=62 if root>64 else root
    mode,sc,sev=pick((('mixolydian',(0,2,4,5,7,9,10),10),('dorian',(0,2,3,5,7,9,10),10)));J=tune(r,sc,3,sev);Q=tune(r,sc,4,sev);A1,A2,A3=pick((('fid','flt','acc'),('vln','rec','acc'),('fid','rec','acc')));INFO.update(bpm=bpm,root=root,mode=mode,kind='a jig into a reel',lead=A1,answer=A2,third=A3)
    keys=[];tot=s.n/R;TR={'rec':12,'flt':0,'acc':0,'fid':0,'vln':0}
    def play(bus,i,who,b0,T,n,g,pan,parts='AABB'):
        N=[];e=beat/n;k=0
        for p in parts:
            N+=[(a+k*16*n,l,m) for a,l,m in(T[0] if p=='A' else T[1])];k+=1
        O=turns(N,sc,root+TR[i],e,n,who,np.random.default_rng(seed*100+who+b0))
        # a phrase of two bars is one breath: it grows to its middle and the last note lets go; the others follow the leader by a hair and the bellows stay behind the bow
        if not PLAIN:O=[(t+(0,.009,.016)[who],d,m,v*(.8+.34*np.sin(np.pi*min(1,((t/beat)%4)/3.4)))) for t,d,m,v in O]
        y=line(i,O,len(parts)*16*beat,(.5,.6,.72)[who],vib=(.16,.1,.02)[who]);a=s.at(b0,0)
        if who==2:y=f(y,'low',2600,1)*.8;s.put(bus,y[:s.n-a],a,g,pan)
    # form, bars of four beats: 0 drone and drum, 8 jig alone with drum, 24 jig all, 40 rest, 48 reel, 64 reel all, 80 reel with feet and hands, 96 end
    play('led',A1,0,8,J,3,.9,-.12);play('led',A1,0,24,J,3,.85,-.2);play('an2',A2,1,24,J,3,.62,.28);play('an2',A3,2,32,(J[1],J[1]),3,.4,.05,'AA')
    play('an2',A2,1,40,(J[0],J[1]),3,.75,.1,'AA')
    for b0 in(48,64,80):
        play('led',A1,0,b0,Q,4,.9,-.16)
        if b0>48:play('an2',A2,1,b0,Q,4,.62,.3)
        else:play('an2',A2,1,b0+8,(Q[1],Q[1]),4,.55,.3,'AA')
        if b0>64:play('an2',A3,2,b0,Q,4,.5,.05)
    play('led',A1,0,96,Q,4,.85,-.1,'B');HIT=[[[skin(p,v,rng) for _ in range(5)] for v in(.2,.45,.7,1.)] for p in range(4)]
    def drum(b,k,p,v,pan=.1):x=HIT[p][int(np.clip(round(v*3),0,3))][int(rng.integers(5))];i=int((b*16+k)*st);s.put('tai',x,i,v*(.93+.14*rng.random()),pan);(p==0 and v>.8 and keys.append(i))
    for b in range(bars):
        jig=b<48;q=40<=b<48;e=b//8;z=b%8;last=z==7;big=24<=b<40 or 64<=b<96;n=3 if jig else 4
        T=J if jig else Q;pb=b%16;ch=(T[2] if pb<8 or 40<=b<48 or b>=100 else T[3]);cc=[ch[(2*b)%8],ch[(2*b+1)%8]];home={0,sc[2],7};ro=[0 if c==home else (sev if sev<7 else sev-12) for c in cc]
        # the drum leads: two hands talk, the last bar of eight is a run
        if b<100:
            pt,lv=(JIG if jig else REEL)[(b//4+seed)%3 if b>=4 else 0];w=16/len(pt);g=.62 if b<8 or q else .8 if not big else 1.
            for k,c in enumerate(pt):
                if c!='.':drum(b,k*w,int(c),g*int(lv[k])/4)
                elif big and rng.random()<.5:drum(b,k*w,1,.2)
            if last:
                m=6 if jig else 8
                for k in range(m):drum(b,8+k*8/m,(1,2,1,3)[k%4],.35+.6*k/m,.3)
        # feet on the boards, then hands: the room gets up
        if 24<=b<40 or b>=48 and b<100:
            for k in(0,4,8,12):
                i=s.at(b,k);keys.append(i);s.put('kick',P.kick(54,.13,150,.3,1.8),i,(.62 if b<64 else .85 if b<80 else 1.)*(1 if k%8==0 else .84));s.put('sho',smp('cajon1',.8),i,.5,0)
        if 32<=b<40 or b>=64 and b<100:
            for k in(4,12):[s.put('clp',smp(c),s.at(b,k)+int(d*R),.6,p) for c,d,p in(('clap1',0,-.3),('clap2',.011,.35))]
            if b>=80:[s.put('clp',smp('tamb1') if 0 else smp('linn/tamb'),s.at(b,k),.3*(1 if k%4==2 else .6),.5) for k in range(0,16,2)]
        if b>=80 and b<96 and not PLAIN:[s.put('sho',smp('stick',1.1),s.at(b,k),.3*(1 if k%4==0 else .6),-.45) for k in(0,3,4,6,8,11,12,14,15)]
        # bouzouki: root and fifth only, the strum follows the beat of the dance; bass the root of the same bar
        if b>=16 and b<100:
            G=((0,1.),(8/3*1,.45),(4,.8),(4+8/3,.5)) if jig else ((0,1.),(2,.45),(3,.35),(4,.8),(6,.6),(7,.35))
            for h in(0,1):
                o=root-12+ro[h]
                for k,v in G:
                    if q and k not in(0,4):continue
                    for j,(m,p) in enumerate(((0,-.5),(7,-.4),(12,-.3),(19,-.45))):s.put('gtr',P.inst('gtr',o+m,(1.9 if not q else 4)*st/R,.05),int((b*16+h*8+k)*st)+int((j if k%4==0 else 3-j)*.006*R),v*.5,p)
                if b>=24 and not q:
                    for k,v in((0,1.),(4,.7)) if big else ((0,1.),):n_=root-24+ro[h]+(7 if k==4 and h and ro[h]==0 else 0);s.put('bas',P.inst('upb',n_ if n_>=36 else n_+12,3.4*st/R,.05),int((b*16+h*8+k)*st),v)
        if (b<8 or q or b>=100) and b%4==0:                       # the low note that goes through: pipes at rest
            n_=int(64*st)+800;t=np.arange(n_)/R;x=sum(P.saw(hz(root+m)*(1+d)*t)*g for m,d,g in((-24,0,.5),(-12,.0012,1.),(-12,-.001,1.),(0,.0007,.5)));x=P.f(x,'band',(150,2400),1);E=np.minimum(1,t/.25)*np.minimum(1,(t[-1]-t)/.2);s.put('drn',x/abs(x).max()*E,s.at(b,0),.8)
    i=s.at(100,0);s.put('led',line(A1,[(0,3.4*beat,root+(0 if A1!='rec' else 12),.9)],6),i,.9,0);drum(100,0,0,1.);s.put('bas',P.inst('upb',root-24 if root-24>=36 else root-12,2.5,.4),i,1.)
    for k,x in s.b.items():
        if k in('led','an2'):x[:]=P.f(x,'high',170,2)
    for k in('kick','vox','sho'):s.put(k,np.zeros((2,10)),0)
    w=lambda k,a,g:P.room(s.b[k],a)*g if k in s.b else 0
    s.put('air',w('led',1.1,.26)+w('an2',1.3,.3)+w('tai',.7,.25)+w('clp',.9,.3)+w('gtr',.8,.15),0);s.want=[-8.5,-5.2,-7,-7,-7.6,-9.6,-13,-17.5,-23]
    return P.master(s,dict(kick=.95,tai=1.1,sho=.5,clp=.5,led=.66,an2=.52,gtr=.33,bas=.62,drn=.2,air=.55),dict(bas=.4,gtr=.15,drn=.2),keys,-11.)
if __name__=='__main__':
    a=sys.argv;x=make(int(a[2]));sf.write(a[1],x,R);json.dump(INFO,open(a[1]+'.json','w'),default=str);print(a[1],round(len(x)/R,1),'s',INFO,flush=True)
