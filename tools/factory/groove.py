#!/usr/bin/env python3
"""Real club records for the four warm styles: minimal, tech house, afro, progressive. The sister of floor.py (acid, techno, trance, breaks); 31 December 2026, after "one hour = one style" and "a club style is not a song with verses".
From STYLES.md and laws 3, 5, 7, 8, 12, 23:
minimal = few dry sounds with swing, a rubber bass between the kicks, hands in loops of 5, 7, 11 steps against the 16 of the bar, one small wooden voice that bubbles, a lot of air, tension, never smooth
techhouse = dry kick, late clap, congas, a bass that rolls in pairs between the kicks, one cheeky riff, one short sung line that is cut to the beat
afro = drums talk in many layers, shaker on every sixteenth, warm round bass, one plucked instrument asks and another answers, a call of the voice
progressive = the filter opens for 32 bars, offbeat bass, plucks with a long echo, one bowed or blown tune that grows
  python3 tools/factory/groove.py STYLE out.wav SEED [STEMS of our own unused song: its voice becomes the hook; cut:STEMS = only syllables]
Every record grows from rules and its seed: scale, holes, loops, instruments, form. The check and the ears choose."""
import sys,os,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,club,ukg,floor as F
R=P.R;hz=P.hz;f=P.f;N=F.N;smp=club.smp
INFO={}
def start(bpm,seed,sw):P.rng=np.random.default_rng(seed);s=P.Song(bpm,N,sw);return s,P.rng
def voice(d,st):
    """the phrases of our own unused singer: the strongest first, each at most two bars"""
    if not d:return [],[],None
    cut=d.startswith('cut:');d=d[4:] if cut else d         # cut: only single syllables, never a line
    S=P.load(d);V=P.voice(S['vocals']);ph=[p for p in P.phrases(V,.5) if p[1]-p[0]<34*st];ph.sort(key=lambda p:-p[2]*min(1,(p[1]-p[0])/(10*st)));o=[]
    for a,b,_ in ph[:8]:x=V[:,a:b].copy();x[:,-1200:]*=np.linspace(1,0,1200);o.append(x/(abs(x).max()+1e-9))
    return [] if cut else o,ukg.pieces(V,st),None if cut else P.keyof(S['vocals']+.5*S['other'])
def low(r):return r+12 if hz(r)<41 else r
def motif(rng,sc,steps,lo=0,hi=17):
    """two bars: a question and an answer on the same rhythm, mostly steps, home on the last long note"""
    P_=[12*o+x for o in(-1,0,1,2) for x in sc if lo<=12*o+x<=hi];i=int(rng.integers(len(P_)//3,2*len(P_)//3));o=[]
    for h in(0,1):
        for j,k in enumerate(steps):
            i=int(np.clip(i+rng.choice([-2,-1,-1,1,1,2]),0,len(P_)-1));m=P_[i];l=(steps[j+1] if j+1<len(steps) else 16)-k
            if h and j==len(steps)-1:m=min((x for x in P_ if x%12==0),key=lambda x:abs(x-m))
            o.append((h*16+k,l,m))
    return o
def sing(s,H,C,top,style):
    """the hook comes in bar 9, answers itself in pieces, is alone in the rests, and never sounds four times in the same way"""
    if not H:
        if C:F.words(s,C,top,[b for b in range(11,F.out,8)],.55,((0,0),(3,0),(6,3)))
        return
    at=s.at;st=s.st;bars=[b for b in range(8,F.out,4)]
    for j,b in enumerate(bars):
        if F.hole(b):continue
        x=H[(0,1,0,2,0,1,3)[j%7]%len(H)];w=j%4
        if F.rest(b):s.put('vox',x,at(b,0),1.);continue
        if w in(0,1):s.put('vox',x,at(b,0),.95)
        if w==2:                                                 # the first piece runs, then the whole line
            c=x[:,:int(2.6*st)].copy();c[:,-400:]*=np.linspace(1,0,400);[s.put('vox',c,at(b,k),.7,p) for k,p in((0,-.3),(3,.3),(6,-.3),(11,.3))];s.put('vox',x,at(b+1,0),.95) if not F.hole(b+1) else 0
        if w==3:c=x[:,-int(6*st):].copy();c[:,:600]*=np.linspace(0,1,600);[s.put('vox',c,at(b+q,8),.6,p) for q,p in((0,-.4),(1,.4)) if not F.hole(b+q)]
def minimal(seed,d):
    rng0=np.random.default_rng(seed*7919);pick=lambda L:L[int(rng0.integers(len(L)))];bpm=int(rng0.integers(126,132));F.shape(dict(form=seed%4));s,rng=start(bpm,seed,pick((.55,.58,.6,.62)));at=s.at;st=s.st;H,C,key=voice(d,st)
    root=low(24+(key if key is not None else int(rng0.integers(12))));top=root+24+(12 if root<33 else 0);sc=pick(((0,1,5,7,8),(0,3,5,6,10),(0,2,3,7,8),(0,1,3,7,10)))
    BUB=pick(('kal','mar','gcl','clv','piz','tac','slith','bal','dan','kot'));HA=[pick(h) for h in((('conga',),('dar2',),('tmm',),('cajon1',),('linn/conga-m',)),(('quinto',),('bongoh',),('dar1',),('cr78/bongo-h',)),(('clave',),('cr78/guiro-short',),('808/cl',),('anvil',),('linn/stick-h',)))];LP=[pick((5,7)),pick((7,9)),pick((11,13))];loop=pick((3,5,6,7,9));CLK=pick(('808/cp','linn/stick-m','808/rs'))
    INFO.update(bpm=bpm,root=root,bubble=BUB,hands=HA,loops=LP,loop=loop,scale=sc);K=P.kick(max(47,hz(root) if hz(root)<58 else 50),.11,230,.75,3.,.32);CL=smp(CLK);HH=P.hat(.013,8800);HO=P.hat(.05,7600);keys=[];L=[]
    # two bars of rubber: three to five notes a bar, never on the kick, one slide
    free=[1,2,3,5,6,7,9,10,11,13,14,15];pat=[]
    for v in range(4):
        ks=sorted(rng0.choice(free,int(rng0.integers(4,6)),replace=False).tolist());q=[]
        for j,k in enumerate(ks):m=0 if rng0.random()<.62 else int(pick(sc[1:]))-(12 if rng0.random()<.2 else 0);q.append((k,min((ks[j+1] if j+1<len(ks) else 17)-k,2)*.86,max(m,-3),0 if m>3 and rng0.random()<.5 else None,.6+.4*(k%2)))
        pat.append(q)
    mot=[0,sc[1]]+[int(pick(sc))+pick((0,0,12)) for _ in range(4)]
    for b in range(N):
        z=F.zone(b);e=b//8;last=b%8==7;q=F.rest(b);gone=b in(F.b1-9,F.b1-8) or (e%5==3 and b%8<2 and not q)          # two bars where something is missing pull more than any roll
        if F.hole(b):[s.put('snare',CL,at(b,k),.2+.05*k) for k in(0,3,6,9,10,11)];continue
        for k in range(16):
            n=b*16+k
            if k%4==0 and not q and not(last and k>=8 and e%2==0):i=at(b,k);s.put('kick',K,i);keys.append(i)
            if k in(4,12) and not q and b>=4:s.put('snare',CL,at(b,k)+int(.007*R),.8)
            if k%4==2 and not q and b>=2:s.put('hat',HO,at(b,k),.5,.12)
            if b>=1 and (n+e)%3:s.put('hat',HH,at(b,k),(.26,.42)[n%5==1]*(.75+.5*rng.random()),-.25)
            for j,((h,),lp) in enumerate(zip(HA,LP)):
                if b>=j*4 and (n%lp==(j*2+e)%lp or n%lp==(j*2+e+3)%lp and e%2) and not(q and j==0 and b%8<4):s.put('perc',smp(h,1-.03*(n//lp%3)),at(b,k),(.62,.5,.34)[j]*(.65+.5*rng.random()),(-.45,.45,.15)[j])
            if b>=6 and n%loop in(0,2) and not(z==1 and e%2==0 and b<16):
                m=top+mot[(n//loop+e//2)%len(mot)];o=.5-.5*np.cos(2*np.pi*(b%16)/16);y=(P.inst(BUB,m,.1+.22*o,.05) if BUB in P.PITCH else smp(BUB,2**((mot[(n//loop)%6]%12)/12)));s.put('bub',f(y,'low',1200+5200*o,2),at(b,k),(.55 if n%loop else .8)*(.7+.4*rng.random()),(-.5,.5)[(n//loop)%2])
        if not q and b>=2 and not gone and b<F.out+5:
            for k,l,m,g,c in pat[(b%2)+(2 if e%4==3 or z==5 and e%2 else 0)]:
                if last and k>=8:continue
                L.append((at(b,k),int(l*st),root+m,None if g is None else root+g,c))
        if z in(3,5) and b%4==(1 if e%2 else 3):s.put('stab',P.sup([top-12+m for m in(0,sc[1],7)],.13,.009,5,(2600,500),1.3,seed+b),at(b,(6,11)[e%2]),.7,(-.25,.25)[e%2])
        if q and b%8==0 or b==F.b1-8:
            n=int(8*16*st*.96);t=np.arange(n)/n;ph=np.cumsum(hz(top+7*t**2))/R;w=P.saw(ph)+P.saw(ph*1.0595);w=P.svf(w,280+3000*t**2,2.6)[0];g=np.convolve(np.resize(np.repeat([1,.2,.7,.25,.9,.2],int(st)),n),np.ones(300)/300,'same');s.put('press',w*g*t*np.minimum(1,(1-t)*60),at(b,0),.5)
        if last and not q:[s.put('perc',smp(HA[1][0],1.1-.05*j),at(b,k),.4+.06*j,-.3+.15*j) for j,k in enumerate((8,10,11,13,14,15))]
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',1000,2),0);sing(s,H,C,top,'minimal')
    for d_ in(F.A,F.B,F.D):F.swell(s,d_,2,.25)
    s.put('air',P.echo(s.b['bub'],3*st,.5,7)*.5+P.room(s.b['perc'],.3)*.2+P.room(s.b['snare'],.25)*.18+(P.echo(s.b['stab'],3*st,.5,7)*.6 if 'stab' in s.b else 0)+(P.echo(s.b['vox'],3*st,.42,5)*.3 if 'vox' in s.b else 0),0)
    return F.finish(s,dict(kick=1.12,snare=.4,hat=.36,perc=.85,sub=.72,bass=.62,bub=.46,stab=.3,press=.2,vox=.62,air=.38,fx=.32),dict(sub=.95,bass=.5,bub=.12,air=.45,stab=.3,press=.4,perc=.1),keys,-10.2,[-5.2,-4.,-9,-12.5,-13.5,-15,-16.5,-17.5,-20.5])
def techhouse(seed,d):
    rng0=np.random.default_rng(seed*6151);pick=lambda L:L[int(rng0.integers(len(L)))];bpm=int(rng0.integers(125,130));F.shape(dict(form=seed%4));s,rng=start(bpm,seed,pick((.56,.57,.58)));at=s.at;st=s.st;H,C,key=voice(d,st)
    root=low(24+(key if key is not None else int(rng0.integers(12))));top=root+24+(12 if root<33 else 0);sc=pick(((0,3,5,7,10),(0,3,5,6,7,10),(0,2,3,7,10)));RIF=pick(('gmu','brs','fmp','clv','ovg','mtr','har','tbn','slp','acc'));ANS=pick(('org','vib','mar','pno','hit','sax','tru'));keys=[];rolls=int(rng0.integers(4))
    INFO.update(bpm=bpm,root=root,riff=RIF,answer=ANS,scale=sc,roll=rolls);K=P.kick(max(49,hz(root) if hz(root)<59 else 52),.14,235,.8,2.8);CL=pick(('808/cp','linn/snare-h','clap1'));CL=smp(CL);hc=P.hat(.017,8400);ho=P.hat(.075,7000);F.four(s,rng,K,CL,hc,ho,'techhouse',keys,4);L=[]
    PR=[((2,0),(3,0),(6,0),(7,3),(10,0),(11,0),(14,-2),(15,0)),((2,0),(3,12),(6,0),(7,0),(9,0),(11,10),(14,7),(15,0)),((1,0),(3,0),(6,3),(7,0),(10,0),(11,5),(13,0),(15,-2)),((2,0),(3,0),(5,0),(7,10),(10,0),(11,12),(14,0),(15,3))];A1,A2=PR[rolls],PR[(rolls+1+int(rng0.integers(3)))%4]
    rs=sorted(rng0.choice([0,2,3,5,6,8,10,11,13,14],int(rng0.integers(4,6)),replace=False).tolist());rf=motif(rng0,sc,rs,-3,12);an=motif(rng0,sc,sorted(rng0.choice([1,3,4,6,7,9,12,14],3,replace=False).tolist()),0,15);HP=pick(((('conga',-.4,(3,6,7,11,14)),('quinto',.35,(2,5,10,13,15))),(('linn/conga-l',-.4,(2,3,7,10,15)),('cr78/bongo-h',.4,(1,6,9,11,14))),(('tmm',-.35,(3,7,10,14)),('cajon1',.35,(1,6,8,11,15)))));TOY=pick(('cow','808/cb','cr78/cowbell','agoh','linn/tamb','anvil'))
    for b in range(N):
        z=F.zone(b);e=b//8;last=b%8==7;q=F.rest(b)
        if F.hole(b):continue
        if not q and b<F.out+5 and not(e%4==2 and b%8<1 and z>2):
            for k,m in(A1 if b%4<3 else A2) if z<5 or e%2 else (A2 if b%4<3 else A1):
                if last and k>=10:continue
                L.append((at(b,k),int(st*(.8 if k%4!=3 else .95)),root+m,root if m>=10 else None,.65+.35*(k%2)))
        for j,(h,p,ks) in enumerate(HP):
            if b>=4*(j+1) and not(q and j):[s.put('perc',smp(h,1+.05*((k+b)%2)),at(b,k),(.75 if k in(7,10,11) else .45)*(.7+.45*rng.random()),p) for k in ks]
        if b>=2 and not q:[s.put('perc',P.one('shd'),at(b,k),(.12,.16,.26,.16)[k%4],.5) for k in range(16)]
        if e%2 and z!=2 and b>=8:[s.put('perc',smp(TOY),at(b,k),.38,-.5) for k in((3,6,11) if b%2 else (3,8,14))]
        if b>=8 and (z==3 or z==5 or q or e%3==1) and not(e%4==3 and not q):       # the cheeky riff
            for a,l,m in rf:
                if a//16==b%2 and not(last and a%16>9):s.put('riff',P.inst(RIF,top+m-(12 if RIF in('slp','tbn') else 0),max(.12,.8*l*st/R) if l<4 else .3,.04),at(b,a%16),.8*(.75+.3*rng.random()),-.12)
        if (z==5 or z==3 and e%2) and b%4>=2:
            for a,l,m in an:
                if a//16==b%2:s.put('ans',P.inst(ANS,top+m,.3,.05),at(b,a%16),.7,.3)
        if z in(1,3,5) and b%2 and e%2==0:s.put('stab',P.sup([top+m for m in(0,3,7,10)],.14,n=5,cut=(3200,600),seed=b),at(b,(6,11)[b%4==3]),.6)
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);s.put('bass',mid,0);sing(s,H,C,top,'techhouse')
    for d_ in(F.A,F.B,F.D):F.swell(s,d_,2,.3)
    rf_=s.b.get('riff',0)*1.;s.put('air',P.echo(rf_,3*st,.3,4)*.25+(P.room(s.b['ans'],.8)*.3 if 'ans' in s.b else 0)+P.room(s.b['snare'],.3)*.16+P.room(s.b['perc'],.3)*.15+(P.echo(s.b['vox'],3*st,.35,4)*.35 if 'vox' in s.b else 0),0)
    return F.finish(s,dict(kick=1.08,snare=.44,hat=.3,perc=.5,sub=.74,bass=.68,riff=.42,ans=.34,stab=.24,vox=.66,air=.42,fx=.34),dict(sub=.95,bass=.55,riff=.25,stab=.4,air=.5,perc=.15),keys,-10.4)
def afro(seed,d):
    rng0=np.random.default_rng(seed*4801);pick=lambda L:L[int(rng0.integers(len(L)))];bpm=int(rng0.integers(120,124));F.shape(dict(form=seed%4));s,rng=start(bpm,seed,.54);at=s.at;st=s.st;H,C,key=voice(d,st)
    root=low(24+(key if key is not None else int(rng0.integers(12))));top=root+24+(12 if root<33 else 0);sc=pick(((0,3,5,7,10),(0,2,3,7,10),(0,2,5,7,9)));minor=3 in sc;ASK=pick(('kal','hrp','bal','mar','gtr'));REP=pick([x for x in('flt','bal','kal','mar','acc','oca','sax') if x!=ASK]);keys=[]
    INFO.update(bpm=bpm,root=root,ask=ASK,reply=REP,scale=sc);K=P.kick(max(47,hz(root) if hz(root)<56 else 50),.17,190,.5,2.3);CL=smp('clap1');hc=smp('cr78/hihat');ho=P.hat(.06,7400);F.four(s,rng,K,CL,hc,ho,'afro',keys,8);s.b['snare']*=.7;s.b['hat']*=.8
    ks=sorted(rng0.choice([0,2,3,5,6,8,10,11,13,14],int(rng0.integers(5,7)),replace=False).tolist());ask=motif(rng0,sc,ks,0,17);rep=motif(rng0,sc,sorted(rng0.choice([0,3,4,7,8,11,12],3,replace=False).tolist()),5,19);pro=pick(((0,0,-4,-2),(0,0,3,-2),(0,-5,0,-2),(0,0,0,5))) if minor else pick(((0,0,5,7),(0,0,-5,0)));L=[];bp=pick(((0,3,6,10,14),(0,6,8,11),(2,3,6,10,14),(0,3,8,11,14)))
    ph=[P.phrase(t) for t in P.DRUM['afro']];M={'k':'cajon1','s':'slap','h':'conga','p':'quinto','o':'tmm','r':'agoh','b':'agol','t':'tmh','u':'tmm','v':'tml','x':'stick'}
    LAY=[('conga',-.45,'x..x..X...x.x.X.'),('quinto',.45,'..x..xX..x..x..X'),('bongoh',.2,'x.xx.x.xx.xx.x.x'),('tml',-.2,'X.....x...X..x..'),('agoh',.5,'x...x..x..x..x..'),('dar2',-.55,'..X...x.X...x.x.'),('clave',.3,'x..x..x...x.x...')];LAY=[LAY[i] for i in rng0.permutation(7)]
    for b in range(N):
        z=F.zone(b);e=b//8;last=b%8==7;q=F.rest(b);c=pro[(b//2)%4];oc=lambda m:m
        if F.hole(b):[s.put('perc',smp(('tml','tmm','tmh','tmh')[j%4]),at(b,k),.4+.07*j,(-.4,.4)[j%2]) for j,k in enumerate((0,2,3,6,7,8,10,11))];continue
        for k in range(16):s.put('perc',P.one('shd'),at(b,k),(.3,.16,.38,.2)[k%4]*(.8+.35*rng.random()),.45)
        for j,(h,p,pt) in enumerate(LAY[:4]+[LAY[4+e%3]]):       # four drums always talk, the fifth changes every eight bars
            if b>=2*j and not(q and j in(1,3)):[s.put('perc',smp(h,1+.04*((b+k)%2)),at(b,k),(.8 if x=='X' else .42)*(.65+.5*rng.random()),p) for k,x in enumerate(pt) if x!='.' and not(j==(e%4) and b%8<1)]
        for t,cc,g in ph[(e+b//4)%len(ph)]:
            if (b%4)*16<=t<(b%4)*16+16 and cc in M and b>=8:s.put('perc',smp(M[cc]),at(b,0)+int((t-(b%4)*16)*st),.4*g,-.1)
        if last:[s.put('perc',smp(('tmh','tmm','tml')[j%3]),at(b,k),.5+.06*j,(-.4,.4)[j%2]) for j,k in enumerate((8,10,11,13,14,15))]
        if not q and b>=4 and b<F.out+5:
            for j,k in enumerate(bp):
                if last and k>9:continue
                l=(bp[j+1] if j+1<len(bp) else 16)-k;m=root+c+(7 if j==len(bp)-1 and b%2 else 0);L.append((at(b,k),int(min(l,3)*st*.9),low(m),None,.35+.2*(k%4>0)))
        if b>=4 and (z!=4 or b%8>=4) and not(e%4==2 and z==3):
            for a,l,m in ask:
                if a//16==b%2:s.put('ask',P.inst(ASK,top+m,.6,.12),at(b,a%16),.85*(.7+.4*rng.random()),-.22)
        if (z in(3,5) or q) and b%4>=2:
            for a,l,m in rep:
                if a//16==b%2:s.put('rep',P.inst(REP,top+m,max(.4,l*st/R),.12),at(b,a%16),.75,.3)
        if (q or z in(3,5) and e%2) :[s.put('pad',P.inst('cho',top-12+c+m,16*st/R,.25),at(b,0),.4,p) for m,p in(((0,-.4),(3 if minor else 4,.3),(7,.1)))]
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',600,2),0);sing(s,H,C,top,'afro')
    for d_ in(F.A,F.B,F.D):F.swell(s,d_,2,.22)
    s.put('air',P.echo(s.b['ask'],3*st,.42,5)*.35+P.room(s.b['perc'],.6)*.22+(P.room(s.b['rep'],1.6)*.4 if 'rep' in s.b else 0)+(P.room(s.b['vox'],1.4)*.35+P.echo(s.b['vox'],4*st,.4,4)*.25 if 'vox' in s.b else 0),0)
    return F.finish(s,dict(kick=1.,snare=.26,hat=.24,perc=.74 if seed<=18 else .6,sub=.78,bass=.6,ask=.56,rep=.44,pad=.3,vox=.66,air=.42,fx=.26),dict(sub=.9,bass=.5,ask=.12,pad=.5,air=.35),keys,-10.8)
def progressive(seed,d):
    rng0=np.random.default_rng(seed*3571);pick=lambda L:L[int(rng0.integers(len(L)))];bpm=int(rng0.integers(123,127));F.shape(dict(form=seed%4));s,rng=start(bpm,seed,.5);at=s.at;st=s.st;H,C,key=voice(d,st)
    root=low(24+(key if key is not None else int(rng0.integers(12))));top=root+24+(12 if root<33 else 0);sc=(0,2,3,5,7,8,10);pro=pick(((0,-4,3,-2),(0,-2,-4,-2),(0,3,-4,-2),(0,-4,-2,3)));TR={0:(0,3,7,10),-4:(-4,0,3,7),3:(3,7,10,14),-2:(-2,2,5,9)};LD=pick(('vln','ens','sax','flt','clr','std','har'));PL=pick(('dul','hrp','pan','kal','vib','gtr','mtr','piz'));keys=[]
    INFO.update(bpm=bpm,root=root,lead=LD,pluck=PL,prog=pro);K=P.kick(max(48,hz(root) if hz(root)<57 else 51),.15,220,.8,2.6);CL=P.clap(.1);hc=P.hat(.015,8800);ho=P.hat(.08,7200);F.four(s,rng,K,CL,hc,ho,'progressive',keys,8);s.b['snare']*=.75
    ord_=[int(x) for x in rng0.integers(0,4,16)];hole_=set(rng0.choice(range(1,16),4,replace=False).tolist());pk=sorted(rng0.choice([0,2,3,5,6,8,10,11,13,14],5,replace=False).tolist());pn=[int(rng0.integers(4)) for _ in pk];tune=[]
    for h in range(4):
        c=TR[pro[h]];ks=((0,6,10),(0,4,8,14),(0,6,12),(0,8))[int(rng0.integers(4))]
        for j,k in enumerate(ks):tune.append((h*32+2*k,2*((ks[j+1] if j+1<len(ks) else 16)-k),12+(c[int(rng0.integers(4))] if j%2==0 else int(pick(sc)))))
    x=np.arange(N);cu=np.interp(x,[0,8,F.b1-1,F.b1,F.B-1,F.B,F.b2-1,F.b2,F.D-1,F.D,F.out,N],[260,500,3800,700,5200,1100,5600,600,6800,2600,5200,400]);L=[]
    for b in range(N):
        z=F.zone(b);e=b//8;last=b%8==7;q=F.rest(b)
        if F.hole(b):continue
        r=pro[(b//2)%4];c=[top+m for m in TR[r]]
        if not q and 4<=b<F.out+5:
            for k in((2,3,6,7,10,11,14,15) if e%2 or z==5 else (2,6,7,10,14,15)):
                if last and k>11:continue
                L.append((at(b,k),int(st*(.95 if k%4==2 else .8)),low(root+r)+(12 if k==15 and b%4==3 else 0),None,.35+.45*(k%4==2)))
        for k in range(16):
            if k in hole_ and not(z==5 and k%2):continue
            if b<2:continue
            m=c[ord_[(k+(b%2)*3)%16]]+(12 if k%5==0 and e%2 else 0);t=np.arange(int(.2*R))/R;w=P.saw(hz(m)*t)+P.saw(hz(m)*1.005*t)+.6*np.sign(np.sin(np.pi*hz(m)*t));s.put('arp',P.svf(w,180+cu[b]*np.exp(-t/.06),1.6)[0]*np.exp(-t/.07)*np.minimum(1,t/.002),at(b,k),.4*(.75+.35*rng.random()),(-.45,.45)[k%2])
        if b>=8 and (z!=1 or e%2):
            for k,n in zip(pk,pn):s.put('plk',P.inst(PL,c[n],.6,.12),at(b,k),.75*(.7+.4*rng.random()),.25)
        if b>=8 and (q or z in(3,5) or b>=16):s.put('pad',P.sup([m-12 for m in c[:3]],16*st/R,.01,5,(cu[b]*.35+150,cu[b]*.5+200),.8,b,.12),at(b,0),.55)
        if b>=8 and not q:
            [s.put('perc',P.one('shd'),at(b,k),(.12,.18,.3,.18)[k%4],.5) for k in range(16)];[s.put('perc',smp(('conga','808/cl','linn/conga-h')[e%3]),at(b,k),.45*(.7+.4*rng.random()),(-.4,.4)[k%2]) for k in((3,6,10,13) if b%2 else (3,7,11,14))]
        if z in(3,5):[s.put('hat',smp('linn/ride'),at(b,k),.2,.35) for k in(2,6,10,14)] if e%2 else 0
    for b0 in range(8,F.out,8):
        z=F.zone(b0)
        if not(z in(2,3,4,5)) or (z==3 and (b0//8)%2==0):continue
        for a,l,m in tune:
            b=b0+a//16
            if b<F.out and not F.hole(b):s.put('lead',P.inst(LD,top-12+m,max(.5,l*st/R),.2),at(b,a%16),.85,-.05)
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',700,2),0);sing(s,H,C,top,'progressive')
    for d_ in(F.A,F.B,F.D):F.swell(s,d_,4,.34)
    s.put('air',P.echo(s.b['plk'],3*st,.55,8)*.6+P.echo(s.b['arp'],3*st,.4,4)*.25+(P.room(s.b['lead'],2.4)*.5 if 'lead' in s.b else 0)+P.room(s.b['perc'],.5)*.15+P.room(s.b['snare'],.7)*.2+(P.room(s.b['vox'],2.)*.35+P.echo(s.b['vox'],3*st,.45,6)*.3 if 'vox' in s.b else 0),0)
    return F.finish(s,dict(kick=1.05,snare=.3,hat=.26,perc=.4,sub=.72,bass=.58,arp=.42,plk=.42,pad=.36,lead=.5,vox=.6,air=.46,fx=.32),dict(sub=.95,bass=.7,arp=.4,plk=.2,pad=.7,lead=.2,air=.45),keys,-10.8,[-5.6,-4.2,-8.4,-11.5,-13,-15.5,-17,-18.5,-21.5])
if __name__=='__main__':
    a=sys.argv;x=globals()[a[1]](int(a[3]),a[4] if len(a)>4 else None);sf.write(a[2],x,R);print(a[2],round(len(x)/R,1),'s',INFO)
