#!/usr/bin/env python3
"""Real club records without a song on top: acid, techno, trance, breaks. The Architect, 31 December 2026: "learn every style to the smallest detail before you play it again; little songs are dead".
Read first (Attack: Armando acid, rolling techno; Native Instruments acid house and breakbeat; musicradar TB-303 and trance tips; EDMProd and Beatport techno):
acid = one bar of 303, saw through a sharp 18 dB filter, resonance about two thirds, accents open the filter, few slides, a 12 step line over 16, 909, rimshots in the gaps, clap fill in bar 4; the filter IS the form
techno = hard kick, a rumble of sixteenths that ducks under it, offbeat hats, ride on eighths, low toms on every sixteenth, one stab of 1 or 2 bars whose filter moves, 3/16 delay; claps sparingly; voice only as one word far away
trance = tight kick, bass slap-bang BETWEEN the kicks, gated chords, detuned saws in a big room, one tune, a break of melody, snares like a machine gun, the key lifts for the last peak
breaks = a live drummer who never plays four even kicks, ghost notes, rolls into the bar, fuzzed bass locked to the kick, horns and guitar that answer
  python3 tools/factory/floor.py NAME out.wav [seed] [STEMS of our own unused song, only for single syllables]      NAME = a row of the tables"""
import sys,os,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,club,ukg
R=P.R;hz=P.hz;f=P.f;_=None
N=112;A,b1,B,b2,D,out=8,32,40,72,80,104
zone=lambda b:0 if b<A else 1 if b<b1 else 2 if b<B else 3 if b<b2 else 4 if b<D else 5 if b<out else 6
def story(q,seed):
    """the last drop is another story (law 3, STYLES.md): None = no turn here, else 0 call and answer, 1 another bass walk, 2 the line steps back and something else leads, 3 everything together. Another order for every record"""
    o=[[0,1,2,3],[1,0,2,3],[0,2,1,3],[1,2,0,3]][seed%4];on=q.get('turn',os.environ.get('GAIA_TURN')!='0');return lambda b:(o[((b-D)//8)%4] if out-b>8 or out-D<=16 else 3) if on and D<=b<out else None
hole=lambda b:b in(A-1,B-1,D-1);rest=lambda b:zone(b) in(2,4)
ACID=dict(
 honey=dict(bpm=136,root=33,lines=([0,_,12,0,_,3,0,_,0,12,_,10,0,_,7,_],[0,0,_,12,_,0,15,_,0,_,10,0,_,12,3,_]),slide=(3,11,14),acc=(2,5,9,14),l2=[0,_,7,_,12,_,_,10,_,3,_,_],color='did',kit=0),
 tuba=dict(bpm=139,root=31,lines=([0,12,_,0,_,0,3,_,0,_,12,5,_,0,_,10],[0,_,0,12,0,_,_,7,0,_,3,_,12,_,0,-2]),slide=(1,6,15),acc=(1,4,10,13),l2=[12,_,_,0,_,15,_,_,10,_,0,_],color='brs',kit=1),
 bamboo=dict(bpm=134,root=28,lines=([0,_,_,12,0,_,10,_,_,0,12,_,3,_,0,_],[0,_,5,_,12,_,0,0,_,7,_,12,_,0,_,3]),slide=(6,10,12),acc=(3,6,10),l2=[0,_,12,_,_,7,_,10,_,_,5,_],color='mar',kit=2))
TECHNO=dict(
 mountain=dict(bpm=137,root=29,stab=[0,3,6,9,14],ch=(0,3,7,10),st2=[2,7,10,13],color='taiko',ride=1,box=0),
 foundry=dict(bpm=139,root=31,stab=[3,6,11],ch=(0,1,7),st2=[0,3,6,9,12,15],color='anvil',ride=0,box=1),
 northwind=dict(bpm=134,root=28,stab=[2,5,8,11,14],ch=(0,7,12,15),st2=[6,14],color='choir',ride=1,box=0))
TRANCE=dict(
 snowmelt=dict(bpm=138,root=31,prog=(0,-4,3,-2),tune=[(0,3,19),(3,3,15),(6,2,14),(8,6,12),(14,2,14),(16,3,15),(19,3,19),(22,2,20),(24,8,19),(32,3,22),(35,3,19),(38,2,15),(40,6,14),(46,2,15),(48,6,17),(54,2,14),(56,8,10)],lead2='dul',pad='vln'),
 lantern=dict(bpm=140,root=28,prog=(-4,-2,0,0),tune=[(0,4,20),(4,2,19),(6,4,15),(12,2,12),(14,2,14),(16,4,17),(20,2,15),(22,4,14),(28,4,10),(32,6,12),(38,2,15),(40,6,19),(48,3,24),(51,3,22),(54,2,19),(56,8,15)],lead2='vib',pad='cho'))
BREAKS=dict(
 tworivals=dict(bpm=134,root=28,ph=(('funk',1),('funk',4),('soul',2),('funk',7)),bass='slp',horn='brs',gtr='gmu',riff=[(0,2,0),(3,1,12),(6,2,10),(10,1,0),(11,1,3),(14,2,5),(16,2,0),(19,1,12),(22,2,15),(26,3,7),(30,1,3)]),
 icecream=dict(bpm=137,root=33,ph=(('soul',4),('funk',6),('hip',2),('funk',3)),bass='ebf',horn='tbn',gtr='ovg',riff=[(0,3,0),(4,1,0),(7,2,-2),(10,3,3),(16,3,0),(20,1,12),(23,2,10),(26,2,7),(29,2,5)]))
FORMS=((8,32,40,72,80,104),(8,40,44,72,80,104),(8,24,32,64,68,104),(8,32,36,64,72,104))
def grow(style,seed):
    """a new row from rules, not from chance alone: scale, holes, slides and colour follow the lessons; the check and the ears choose"""
    r=np.random.default_rng(seed*7919);pick=lambda L:L[int(r.integers(len(L)))]
    if style=='acid':
        sc=pick(((0,3,5,7,10),(0,1,5,7,10),(0,2,3,7,9),(0,3,6,7,10)));ln=[]
        for v in range(2):
            l=[_]*16
            for k in range(16):
                if r.random()<(.88 if k%4==0 else .62):l[k]=int(pick((0,0,0,12,12)+sc[1:]+(sc[1]+12,-2)))
            l[0]=0 if v==0 else pick((0,12));l[8]=l[8] if l[8] is not None else 0;ln.append(l)
        l2=[int(pick(sc))+pick((0,12)) if r.random()<.5 else _ for k in range(12)];l2[0]=0
        return dict(bpm=int(r.integers(132,142)),root=int(r.integers(27,34)),lines=tuple(ln),slide=tuple(sorted(r.choice(range(1,16),3,replace=False).tolist())),acc=tuple(sorted(r.choice(16,4,replace=False).tolist())),l2=l2,color=pick(('did','brs','mar','kal','vib','flt','std','gmu','ovg','pan','bal','clr','acc','hrp')),kit=int(r.integers(3)),form=int(r.integers(4)))
    if style=='trance':
        pr=pick(((0,-4,3,-2),(-4,-2,0,0),(0,3,-2,-4),(0,-2,-4,-2),(-4,3,-2,0),(0,-4,-2,3)));TR={0:(0,3,7),-4:(-4,0,3),3:(3,7,10),-2:(-2,2,5)};SC=(0,2,3,5,7,8,10)
        rh=[pick(((0,3,6,8,12),(0,3,6,10,12,14),(0,4,6,8,11,14),(0,6,8,12),(0,2,4,8,11),(0,3,8,11,14)))for v in range(2)];tune=[];m=12+pick((3,7,0));
        for h in range(4):                                       # a question of one bar, its answer, the question again on the next chord, a long last note
            c=[12+x for x in TR[pr[h//2*1]]]+[24+x for x in TR[pr[h//2*1]]];r_=rh[(0,1,0,1)[h]]
            for j,a in enumerate(r_):
                near=[x for x in c if abs(x-m)<=7 and x!=m] or c;step=[12*o+x for o in(1,2) for x in SC if 0<abs(12*o+x-m)<=3]
                m=pick(near) if a in(0,8) or j==0 else pick(step);m=min(27,max(10,m));e=r_[j+1] if j+1<len(r_) else 16;tune.append((h*16+a,min(e-a,8),m))
        return dict(bpm=int(r.integers(136,142)),root=int(r.integers(27,34)),prog=pr,tune=tune,lead2=pick(('dul','vib','flt','hrp','kal','piz','gcl','pan')),pad=pick(('vln','cho','ens','stk')),form=int(r.integers(4)))
    if style=='dnb':
        t=grow('trance',seed+5000);jump=bool(r.random()<.45);ST=[0,2,3,6,7,8,10,11,13,14];rf=[]
        for v in range(4):
            k=0;l=[]
            while k<16:
                d=pick((1,1,2,2,3) if jump else (2,3,4,6));l.append((k,min(d,16-k),pick((0,0,0,12,7,10,3) if jump else (0,0,0,7,-2,3)),r.random()<.3));k+=d+pick((0,1,1,2) if jump else (0,0,1))
            rf.append(l)
        return dict(N=144,bpm=int(r.integers(173,177)),root=int(r.integers(28,33)),prog=t['prog'],tune=t['tune'],riff=rf,jump=jump,keys=pick(('fmp','pno','hrp','vib','rog')),lead2=pick(('tru','flt','sax','vln','clr','mar','har')),low=pick(('reese','reese','upb')),ph=pick(((('funk',1),('funk',4),('soul',2),('funk',7)),(('soul',4),('funk',6),('hip',2),('funk',3)),(('funk',0),('soul',1),('funk',8),('soul',5)))),form=int(r.integers(4)))
    if style=='techno':
        e=[(0,3,6,9,14),(2,5,10,13),(3,6,11,14),(0,5,10,15),(2,4,7,10,12,15),(6,9,14),(1,4,7,10,13),(3,7,11,15)];a,b=r.permutation(len(e))[:2]
        return dict(bpm=int(r.integers(131,141)),root=int(r.integers(26,33)),stab=e[a],ch=pick(((0,3,7,10),(0,7,12,15),(0,3,10,14),(0,5,7,12),(0,1,7,12),(0,6,7,12))),st2=e[b],color=pick(('taiko','anvil','choir','bell','drone','clap')),ride=int(r.integers(2)),box=int(r.random()<.35),form=int(r.integers(4)))
def shape(q):
    global A,b1,B,b2,D,out,N;N=q.get('N',112);A,b1,B,b2,D,out=FORMS[q.get('form',0)] if N==112 else ((8,40,48,80,88,136),(16,48,56,96,100,136),(8,48,56,88,92,132),(16,56,60,92,100,136))[q.get('form',0)]
def fresh(bpm,seed):P.rng=np.random.default_rng(seed);s=P.Song(bpm,N,.5);return s,P.rng
def fit(m,chord):
    """law 39 for the tune: a note a half tone beside the chord that sounds now moves to the nearest tone of that chord; a note that only colours it stays"""
    c={x%12 for x in chord}
    if m%12 in c or not((m+1)%12 in c or (m-1)%12 in c):return m
    return m+min((d for d in range(-4,5) if (m+d)%12 in c),key=lambda d:(abs(d),-d))
def box(s,notes,cut,q=4.8,dirt=2.3):
    """a 303: notes (start, length, midi, slide from, accent). Three poles, envelope into the filter, accent opens it wider and shorter"""
    n=s.n;fr=np.zeros(n);g=np.zeros(n);c=np.full(n,200.)
    for i,l,m,sl,ac in notes:
        e=min(n,i+l);t=np.arange(e-i)/R;p=np.full(e-i,float(m))
        if sl is not None:p+=(sl-m)*np.exp(-t/.028)
        fr[i:e]=hz(p);k=cut[min(i,n-1)];g[i:e]=(1.2 if ac else .8)*np.minimum(1,t/.002)*np.minimum(1,(t[-1]-t)/.005);c[i:e]=180+k*(1+(1.3 if ac else 0))*np.exp(-t/(.055 if ac else .13))+k*.22
    fr[fr==0]=55;ph=np.cumsum(fr)/R;x=P.saw(ph);x=P.svf(x,np.minimum(c*1.5,9000),.7)[0];lo,ba=P.svf(x,np.minimum(c,8000),q);return P.drive(P.drive(lo+.35*ba,dirt)*g,1.4)
def syll(d,st):
    if not d:return []
    return ukg.pieces(P.voice(P.load(d)['vocals']),st)
def swell(s,d_,bars=4,g=.32):
    n=int(bars*16*s.st);w=P.rng.standard_normal((2,n));t=np.arange(n)/n;s.put('fx',np.stack([P.svf(c,300+8500*t**2,1.6)[1] for c in w])*t**2*g,s.at(d_,0)-n)
def turned(s,at,b,w,ho):
    """the metal of the last drop, techno only (2 January 2027): every eight bars something else keeps the time. 0 an open hat, short then long, its tone climbs bar by bar, over a shaker whose second hit is softer; 1 the ride on the eighths, every second one softer and shorter; 2 only a closed hat in threes, the drums lead; 3 open hat with the ride under it, 6 dB lower"""
    up=2**((b%8)*.45/12)
    if w==0:
        o=[club.smp('808/oh25',.92*up),P.one('ho',1.1*up)]
        for j,k in enumerate((2,6,10,14)):s.put('hat',o[0][:int((.06 if j%2==0 else .2)*R)]*np.linspace(1,.0,len(o[0][:int((.06 if j%2==0 else .2)*R)]))**.5,at(b,k),.8,.12)
        for k in range(1,16,2):s.put('hat',club.smp('808/ma') if 0 else P.one('shd'),at(b,k),.5 if k%4==1 else .26,-.35)
    if w in(1,3):
        x=club.smp('linn/ride')
        for k in((0,2,4,6,8,10,12,14) if w==1 else (2,6,10,14)):g=1 if k%4==2 else .55;s.put('hat',x if g==1 else x[:int(.09*R)]*np.linspace(1,0,min(len(x),int(.09*R))),at(b,k),(.62 if w==1 else .3)*g,.3)
    if w==3:[s.put('hat',ho,at(b,k),.55,.12) for k in(2,6,10,14)]
def four(s,rng,K,CL,hc,ho,style,keys,clapb=2,T=None):
    """909 floor: kick on every beat, clap, sixteenth hats with loud and soft, an edit at the end of every eight"""
    at=s.at
    for b in range(N):
        if hole(b):
            for k in range(0,12):s.put('snare',CL,at(b,k),.15+.035*k)
            continue
        z=zone(b);e=b//8;last=b%8==7
        if b%16==0:s.put('fx',club.smp('808/cy2525'),at(b,0),.6 if b else .25)
        if not rest(b):
            for k in(0,4,8,12):
                if last and (e%3==0 and k==12 or e%3==1 and k>=8):continue
                i=at(b,k);s.put('kick',K,i);keys.append(i)
            if b>=clapb:[s.put('snare',CL,at(b,k),.75) for k in(4,12)]
            if b%4==3 and b>=8:[s.put('snare',CL,at(b,k),g) for k,g in(((14,.3),(15,.45)) if e%2 else ((10,.25),(15,.4)))]
            if last:[s.put('snare',CL,at(b,k),.2+.06*j) for j,k in enumerate((9,11,13,14,15))]
        for k in range(16):
            if rest(b) and k%4!=2:continue
            v=(.22,.34,.12,.3)[k%4]*(.8+.35*rng.random());w=T(b) if T else None
            if b>=2:s.put('hat',hc,at(b,k),v*(1 if w is None or w==3 else 0 if w in(0,1) else 1.5 if (b%2*16+k)%3==0 else 0),-.2)
        if T and T(b) is not None and not rest(b):turned(s,at,b,T(b),ho);continue
        if (b>=4 and not rest(b)) or z==2 and b>=b1+4:
            for k in(2,6,10,14):s.put('hat',ho,at(b,k),(.55 if not rest(b) else .25)*(1 if k!=10 or e%2 else .7),.12)
def words(s,C,root,bars,g=.6,run=(0,)):
    """one syllable of our own singer, far away, with an echo: never a line, never a verse"""
    for j,b in enumerate(bars):
        if C:
            _,p,x=C[j%min(6,len(C))]
            for k,m in run:s.put('vox',ukg.tune(x,p,root+m,2.6*s.st),s.at(b,k),g,(-.25,.25)[j%2])
def finish(s,bus,duck,keys,loud=-10.8,want=None):
    if 'vox' not in s.b:s.put('vox',np.zeros((2,10)),0)
    s.falls=[(s.at(b1,0),s.at(b1+4,0),.27),(s.at(b1+4,0),s.at(B-1,0),.42),(s.at(b2,0),s.at(b2+4,0),.3),(s.at(b2+4,0),s.at(D-1,0),.45)]
    if want:s.want=want
    return P.master(s,bus,duck,keys,loud)
def acid(q,seed,C):
    s,rng=fresh(q['bpm'],seed);at=s.at;st=s.st;keys=[];K=P.kick(52,.15,230,1.,3.2);CL=club.smp(('808/cp','linn/snare-h','808/cp')[q['kit']]);hc=P.hat(.016,8600);ho=P.hat(.09,7200);RM=club.smp('808/rs')
    four(s,rng,K,CL,hc,ho,'acid',keys);x=np.arange(s.n)/(16*st)            # bars
    cut=350+np.interp(x,[0,6,16,30,32,36,39.5,40,56,70,72,76,79.5,80,96,104,112],[150,500,900,2600,700,1500,4200,1200,2000,4200,600,1500,4800,2200,4800,3000,300])
    L1,L2=[],[];base=q['root']+12;q=dict(q,lines=tuple([None if x is None else fit(x,(0,3,7,10)) for x in l] for l in q['lines']),l2=[None if x is None else fit(x,(0,3,7,10)) for x in q['l2']]);T=story(q,seed);l3=[q['lines'][0][(5*k+3)%16] for k in range(16)];l3[0]=0;ac3=tuple(sorted({(a+3)%16 for a in q['acc']}|{0}))
    for b in range(N):
        if hole(b) and b!=D-1:continue
        z=zone(b);l=q['lines'][(b//8)%2 if z<5 else (b//4)%2];w_=T(b);SL,AC=q['slide'],q['acc']
        if w_==1:l,AC,SL=l3,ac3,tuple(sorted(set(q['slide'])|{7,15}))
        for k in range(16):
            m=l[k]
            if w_==0 and b%4>=2 or w_==2 and k not in AC and k%4!=2 and k not in(0,8):m=None      # 0: two bars are left for the other box; 2: only the accents and the offbeats speak
            if w_==0 and b%4>=2 and l[(k+8)%16] is not None:L2.append((at(b,k),int(st*.7),base+12+l[(k+8)%16],None,(k+8)%16 in AC))
            if m is None or (b%8==7 and k>=12 and b%16==7):continue
            if b%8==7 and k>=8:m=l[(k+4)%16] if l[(k+4)%16] is not None else m      # the last bar of eight turns the line round
            pr=l[(k-1)%16];sl=k in SL and pr is not None and w_!=2;L1.append((at(b,k),int(st*(1.02 if (k+1)%16 in SL else .62 if w_!=2 else .45)),base+m,base+pr if sl else None,k in AC))
            if (z==3 or z==5 and w_ in(None,2,3)):
                n=(b*16+k)%12;w=q['l2'][n]
                if w is not None and ((b//8)%2 if w_ is None else True):L2.append((at(b,k),int(st*.55),base+12+w,None,n%5==0))
        if not rest(b):
            for k in((3,6,11) if b%2 else (3,10,14)):s.put('rim',RM,at(b,k),.5*(.7+.4*rng.random()),.35)
            if b//8%2:[s.put('rim',club.smp('cr78/tamb-short'),at(b,k),.45,-.4) for k in((4,12,15) if b%4==2 else (4,12))]
            if b//8%3==2 or w_ in(2,3):[s.put('rim',club.smp(('conga','cr78/bongo-h','linn/conga-m')[q['kit']]),at(b,k),.5*(.6+.5*rng.random()),-.3) for k in(2,3,6,9,11,14)]
    s.put('box',box(s,L1,cut),0,1,-.12);s.put('box2',box(s,L2,cut*.8+300,3.5,1.8),0,1,.4) if L2 else 0
    # under the box a clean sub on the offbeats, so that the floor has a body
    for b in range(4,N):
        if rest(b) or hole(b) or zone(b)==6 and b>=out+4:continue
        for k in((2,6,10,14) if T(b)!=1 else (2,3,6,7,10,11,14,15)):l=int(st*(1.5 if T(b)!=1 else .9));t=np.arange(l)/R;m=q['root']+(q['lines'][0][8] or 0)*0;s.put('sub',P.drive(np.sin(2*np.pi*hz(m+(12 if hz(m)<40 else 0))*t),1.5)*np.minimum(1,t/.004)*np.minimum(1,(t[-1]-t)/.02),at(b,k),.9)
    top=q['root']+36
    for b in range(8,out):
        z=zone(b)
        if hole(b) or not(rest(b) or (b//8%2==0 and z>1 if T(b) is None else T(b) in(1,2,3))):continue
        if q['color']=='did':
            if b%2==0:x=P.inst('did',q['root']+12,1.9*16*st/R,.2) if 'did' in P.PITCH else club.smp('did0');s.put('col',x,at(b,0),.45,.2)
        elif q['color']=='brs':[s.put('col',P.inst('tbn',q['root']+24+m,.22,.05),at(b,k),.8,.2) for k,m in(((0,0),(3,0),(6,3),(10,5)) if b%4<2 else ((0,7),(4,5),(7,3),(12,-2)))]
        else:[s.put('col',P.inst(q['color'],top+m,.5,.1),at(b,k),.7*(.7+.4*rng.random()),(-.4,.4)[j%2]) for j,(k,m) in enumerate(((0,0),(3,7),(5,10),(8,3),(11,12),(13,7)) if b%2 else ((1,3),(4,0),(7,7),(10,15),(14,10)))]
    words(s,C,top,[b for b in range(11,out,8)],.6,((8,0),))
    for b in range(8,out):                                       # a warm short chord behind the box, so that it has somebody to talk to
        if hole(b) or b//8%2==0 and not rest(b) and T(b)!=2:continue
        for k in((3,10) if b%2 else (6,)) if T(b)!=2 else ((3,6,11,14) if b%2 else (2,6,10,13)):[s.put('org',ukg.organ(top-12+m,.16 if not rest(b) else .3),at(b,k),.5,p) for m,p in((0,-.3),(3,.1),(7,.3),(10,-.1))]
    for d in(A,B,D):swell(s,d)
    s.put('air',P.echo(s.b['box'],3*st,.38,4)*.22+P.room(s.b['snare'],.5)*.2+P.room(s.b['rim'],.25)*.3+(P.room(s.b['col'],1.2)*.35)+P.room(s.b['org'],1.)*.3+(P.echo(s.b['vox'],3*st,.5,6)*.7 if 'vox' in s.b else 0),0)
    return finish(s,dict(kick=1.1,snare=.42,hat=.32,rim=.34,sub=.62,box=.62,box2=.3,col=.34,org=.34,vox=.4,air=.4,fx=.32),dict(sub=.95,box=.35,box2=.3,col=.4,air=.4),keys)
def techno(q,seed,C):
    s,rng=fresh(q['bpm'],seed);at=s.at;st=s.st;keys=[];r=q['root']+(12 if hz(q['root'])<41 else 0);T=story(q,seed);K=P.drive(P.kick(max(46,hz(r)) if hz(r)<56 else 49,.2,280,1.4,5.5,.46),1.8);CL=club.smp('808/cp');hc=club.smp('808/ch');ho=P.hat(.08,7600);RD=club.smp('linn/ride')
    four(s,rng,K,CL,hc,ho,'techno',keys,8,T);s.b['snare']*=.7;L=[]
    for b in range(N):
        if rest(b) or hole(b) or b>=out+4:continue
        for k in range(16):
            if T(b)==1:                                          # the rumble walks in threes over the four
                if k%4 and (b%2*16+k)%3!=1:L.append((at(b,k),int(st*.92),r+(12 if (b%2*16+k)%3==0 and k>8 else 0),None,.75 if (b%2*16+k)%3==0 else .35))
                continue
            if k%4:L.append((at(b,k),int(st*.92),r+(0 if not(b%4==3 and k>12) else 3),None,.25+.5*(k%4==2)))
        for k in range(16):                                      # low toms on every sixteenth, filtered: they roll, they are not heard one by one
            s.put('tom',club.smp('808/lt25',1.12 if (k*3+b)%5==0 else .94),at(b,k),(.0,.35,.5,.42)[k%4]*(.8+.3*rng.random()),(-.35,.35)[k%2])
        if q['ride'] and b>=16 and zone(b)!=6 and b//8%2==0 and T(b) is None:[s.put('hat',RD,at(b,k),.5 if k%4==2 else .3,.3) for k in range(0,16,2)]
        if T(b)==2:[s.put('rim',club.smp(('tai','linn/conga-m')[k%2],1.+.1*(k%3)),at(b,k),1.5*(.55+.5*rng.random()),(-.4,.4)[k%2]) for k in((0,3,6,7,10,13,14) if b%2 else (2,3,6,9,11,14,15))]
        for k in((3,7,10,15) if b//8%2 else (1,6,9,14)):s.put('rim',club.smp(('808/rs','808/cl')[b//16%2]),at(b,k),.5*(.6+.5*rng.random()),(-.45,.45)[k%2])
    sub,mid=P.bassline(s,L,'roll');s.put('rum',f(mid,'low',210,2),0);s.put('sub',sub,0);s.b['tom']=f(s.b['tom'],'low',900,2)
    top=q['root']+36-(12 if q['root']>=31 else 0);x=np.arange(N);cu=np.interp(x,[0,16,30,32,39,40,56,71,72,79,80,96,104,112],[300,500,1100,350,2600,600,1300,2400,400,3000,1100,2600,1200,300])
    for b in range(6,N):
        if hole(b):continue
        z=zone(b);pt=q['stab'] if z in(0,1,2,6) or b//8%2 else q['st2'];sh=0 if b%8<6 else (1 if q['ch'][1]==1 else -2)
        w_=T(b)
        if w_==0:pt=q['stab'] if b%4<2 else q['st2'];sh=0 if b%4<2 else (3 if q['ch'][1]!=1 else 1)     # the stab asks for two bars, a higher one answers for two
        if w_==2:pt=(0,) if b%2==0 else ()                       # one long stab, the drums lead
        if w_==3:pt=q['stab'] if b%4<2 else tuple(sorted(set(q['st2'])|{15}))
        for j,k in enumerate(pt):
            if w_ is None and b//8%4==1 and z!=2 and j%2:continue
            if w_==2:s.put('stab',P.sup([top+m for m in q['ch']],9*st/R,n=5,cut=(cu[b]*1.6,300),q=1.2,seed=b*7,rel=.2),at(b,k),.8,0);continue
            y=P.sup([top+m+sh for m in q['ch']],.16,n=5,cut=(cu[b]*(1.3 if j%3==0 else .8),180+cu[b]*.12),q=1.1,seed=b*7+k);s.put('stab',y,at(b,k),.7*(.75+.3*rng.random()),(-.2,.2)[j%2])
    if q['box']:
        nt=[(at(b,k),int(st*.6),r+12+m,None,k%5==0) for b in range(B,out) if not rest(b) and not hole(b) and b//8%2 for k,m in((0,0),(2,0),(3,12),(6,1),(8,0),(11,12),(14,10))];s.put('box',box(s,nt,np.full(s.n,1500.),5.,3.5),0)
    for b in range(8,out):
        if hole(b):continue
        z=zone(b)
        if q['color']=='taiko' and (rest(b) or z in(3,5) and b//8%2==0):
            for k,g in(((0,1.),(3,.6),(6,.8),(10,.6),(12,1.),(14,.7)) if b%2 else ((0,1.),(6,.7),(8,.9),(11,.5),(14,.6),(15,.8))):s.put('col',club.smp('tai',1.+.12*(k%3)),at(b,k),g,(-.3,.3)[k%2])
        if q['color']=='bell' and (rest(b) or z in(3,5) and b//8%2==0):[s.put('col',P.inst('hit' if 'hit' in P.PITCH and 0 else 'vib',top+12+m,.8,.2),at(b,k),.5,p) for k,m,p in(((0,q['ch'][1],-.4),(6,q['ch'][2],.4)) if b%2 else ((3,q['ch'][3]-12,.3),(11,0,-.3)))]
        if q['color']=='drone' and b%4==0 and (rest(b) or b//8%2):y=P.sup([r+12,r+19,r+24],4*16*st/R,det=.02,n=5,cut=(200,1400),q=1.6,seed=b,rel=.3);s.put('col',y,at(b,0),.5)
        if q['color']=='clap' and z in(3,5):[s.put('col',club.smp(('clap1','clap2')[k%2]),at(b,k),g,p) for k,g,p in(((3,.5,.4),(7,.4,-.4),(10,.6,.4),(15,.4,-.4)) if b%2 else ((6,.5,-.4),(11,.5,.4)))]
        if q['color']=='anvil' and (z in(3,5) or rest(b)):[s.put('col',club.smp(('anvil','brake')[k%2]),at(b,k),g,.35) for k,g in(((4,.7),(11,.4)) if b%2 else ((2,.4),(7,.6),(12,.7)))]
        if q['color']=='choir' and (rest(b) or b//8%2==0) and b%2==0:
            for m in(0,7,12,15 if b%8<4 else 14):
                y=P.inst('cho',top+m,2*16*st/R,.2);g=np.zeros(len(y));t=(np.arange(len(y))/st).astype(int);g=np.where(np.isin(t%16,(0,2,3,6,8,10,11,14)),1.,.12);s.put('col',y*np.convolve(g,np.ones(300)/300,'same'),at(b,0),.45,(-.5,.5)[m%2])
    words(s,C,top,[b for b in range(15,out,16)],.6,((0,0),(3,0),(6,0)))
    for d in(A,B,D):swell(s,d)
    s.put('air',P.echo(s.b['stab'],3*st,.5,6,400,5000)*.42+P.room(s.b['stab'],1.6)*.2+P.room(s.b['snare'],.6)*.2+P.room(s.b['rim'],.4)*.25+(P.room(s.b['col'],1.3)*.35 if 'col' in s.b else 0)+(P.echo(s.b['vox'],3*st,.55,7)*.8 if 'vox' in s.b else 0),0)
    return finish(s,dict(kick=1.45,snare=.36,hat=.42,rim=.14,tom=.3,rum=.8,sub=.6,stab=.36,box=.34,col=.44,vox=.34,air=.42,fx=.34),dict(sub=1.,rum=.95,tom=.7,stab=.45,box=.35,col=.3,air=.55),keys,-10.2,[-4.2,-3.2,-8.2,-12.5,-15.5,-18.5,-21,-23.5,-27])
def trance(q,seed,C):
    s,rng=fresh(q['bpm'],seed);at=s.at;st=s.st;keys=[];K=P.kick(53,.12,250,1.,3.);CL=P.clap(.12);hc=P.hat(.014,9000);ho=P.hat(.1,7400)
    four(s,rng,K,CL,hc,ho,'trance',keys);NT=[];T=story(q,seed);lift=lambda b:2 if b>=D else 0;TR={0:(0,3,7,12),-4:(-4,0,3,8),3:(3,7,10,15),-2:(-2,2,5,10)};top=q['root']+36;x=np.arange(N);cu=np.interp(x,[0,8,24,32,39,40,56,72,79,80,104,112],[500,1200,2600,900,7000,3000,5000,900,8500,5000,6500,700])
    for b in range(N):
        if hole(b):continue
        z=zone(b);r=q['prog'][(b//2)%4]+lift(b);c=[top+m+lift(b) for m in TR[q['prog'][(b//2)%4]]]
        if not rest(b) and b>=4 and b<out+4:
            w_=T(b)
            if w_ in(0,1):                                       # the bass walks another way: 0 octaves on the eighths between the kicks, 1 pairs (steps 3-4 and 7-8)
                n0=q['root']+r+(12 if hz(q['root']+r)<41 else 0)
                for k,o,l in(((2,0,1.6),(6,12,1.6),(10,0,1.6),(14,12,1.6)) if w_==0 else ((2,0,.9),(3,0,.8),(6,0,.9),(7,12,.8),(10,0,.9),(11,0,.8),(14,0,.9),(15,7 if b%2 else 12,.8))):NT.append((at(b,k),int(st*l),n0+o,None,1. if k%4==2 else .75))
            for k in range(16) if w_ not in(0,1) else ():
                if k%4:NT.append((at(b,k),int(st*.8),q['root']+r+(12 if hz(q['root']+r)<41 else 0)+(12 if k%4==3 and b%4==3 else 0),None,.5+.5*(k%4==2)))
        if b>=6 and (z!=1 or b//8%2):                            # the gate: chords cut into a rhythm
            y=P.sup(c,16*st/R,det=.011,n=7,cut=(cu[b],cu[b]*1.15),seed=b,rel=.01);g=np.isin((np.arange(y.shape[1])/st).astype(int)%16,(0,1,3,4,6,8,9,11,12,14) if b//8%2 else (0,2,3,5,6,8,10,11,13,14)).astype(float);s.put('pad',y*np.convolve(g,np.ones(260)/260,'same'),at(b,0),.8)
        for k in range(16):                                      # a small bell of sixteenths that climbs
            if z in(1,3,5) and b//8%2==0 or z==4:
                m=c[(k*3+b)%4]+12;t=np.arange(int(.14*R))/R;s.put('arp',P.svf(P.saw(hz(m)*t)+P.saw(hz(m)*1.006*t),300+cu[b]*np.exp(-t/.05),0.8)[0]*np.exp(-t/.06),at(b,k),.3,(-.5,.5)[k%2])
        if rest(b):[s.put('str',P.inst(q['pad'],m-12,16*st/R,.15),at(b,0),.5,p) for m,p in zip(c[:3],(-.4,0,.4))]
        if z in(3,5):[s.put('hat',club.smp('linn/ride'),at(b,k),.25,.35) for k in(0,4,8,12)]
        if b in range(B-4,B-1) or b in range(D-4,D-1):[s.put('snare',CL,at(b,k),.1+.12*(b%4)+.01*k) for k in range(0,16,2 if b%4==0 else 1)]
    LD=[]
    for i,l,m,g_,c_ in NT:
        t=np.arange(l)/R;w=np.minimum(1,t/.003)*np.minimum(1,(t[-1]-t)/.01);s.put('sub',np.sin(2*np.pi*hz(m)*t)*w,i,.5*c_);y=sum(P.saw(hz(m+12)*d*t+d) for d in(.996,1.004));s.put('bass',P.svf(y/2,250+1500*c_*np.exp(-t/.045),.9)[0]*w,i,.8)
    for b0 in range(0,out,4):
        z=zone(b0);lead=z in(3,5);soft=z in(2,4)
        if not(lead or soft or b0>=24 and z==1):continue
        w_=T(b0)
        for a,l,m in q['tune']:
            b=b0+a//16
            if hole(b) or z==1 and a>=32 or (b0//8)%4==3 and a%8 and lead and z==3:continue
            m=fit(m,TR[q['prog'][(b//2)%4]]);n=top-12+m+lift(b)
            if lead and not(w_==2 and a>=32):LD.append((at(b,a%16),int(l*st*.94),n))
            if w_ is not None:
                ct=[top+lift(b)+x+o for x in TR[q['prog'][(b//2)%4]][:3] for o in(-12,0,12)]
                if w_==2 and a>=32:y=P.inst(q['lead2'],n,max(.6,l*st/R),.15);s.put('real',y,at(b,a%16),1.5,-.1)                 # the saws ask, the real instrument answers
                if w_ in(0,3) and l>=3:                          # contrary motion: when the tune climbs, this voice goes down, always on a note of the chord
                    c_=min(ct,key=lambda x:abs(x-(top+lift(b)+22-m)));s.put('ctr',P.inst(q['pad'] if q['pad']!='cho' else 'vln',c_,max(.7,l*st*1.4/R),.15),at(b,a%16),.8,-.35)
                if w_==1:
                    c_=max([x for x in ct if x<=n-3] or [n-12]);LD.append((at(b,a%16),int(l*st*.9),c_))                         # a second saw under the tune, a third or more lower
            if soft or z==1 or z==5:y=P.inst(q['lead2'],n+(12 if z==5 else 0),max(.5,l*st/R),.15);s.put('real',y,at(b,a%16),.8,.1)
    for i,l,n in LD:y=P.sup([n],l/R,det=.014,n=7,cut=(6500,3200),seed=n,rel=.03);s.put('lead',y,i,.8)
    words(s,C,top,[b1+2,b1+4,b2+2,b2+4],.6,((0,7),(6,3)))
    for d in(A,B,D):swell(s,d,4,.4)
    s.put('air',P.echo(s.b['lead'],3*st,.42,5,500,6500)*.4+P.room(s.b['lead'],2.8)*.55+P.room(s.b['pad'],2.2)*.4+P.room(s.b['real'],1.8)*.4+(P.room(s.b['ctr'],2.)*.4 if 'ctr' in s.b else 0)+P.echo(s.b['arp'],3*st,.45)*.4+P.room(s.b['snare'],.8)*.2+(P.room(s.b['vox'],2.)*.7 if 'vox' in s.b else 0),0)
    return finish(s,dict(kick=1.05,snare=.27,hat=.2,sub=.62,bass=.55,pad=.5,arp=.3,str=.42,real=.42,lead=.68,ctr=.44,vox=.35,air=.42,fx=.36),dict(sub=.95,bass=.8,pad=.6,arp=.3,lead=.2,real=.2,air=.4),keys,-10.6,[-6.2,-4.4,-8,-11,-12.5,-14.5,-16,-17.5,-20.5])
def breaks(q,seed,C):
    s,rng=fresh(q['bpm'],seed);at=s.at;st=s.st;keys=[];K=P.kick(54,.11,220,.9,2.8);SN=P.snare(192,.12,1.1,4);DR=P.DRUM;ph=[P.phrase(DR[a][i]) for a,i in q['ph']];fl=[P.phrase(t) for t in DR['fill']];r=q['root'];top=r+36-(12 if r>31 else 0)
    M={'s':('sn1',1.),'x':('stick',.7),'h':('hc1',.62),'p':('hc2',.45),'o':('ho',.5),'r':('ride',.34),'b':('ride',.36),'t':('tmh',1.),'u':('tmm',1.),'v':('tml',1.),'k':('cajon1',.5)};L=[]
    for b in range(N):
        z=zone(b);e=b//8;fill=b%8==7
        if hole(b):[s.put('snare',SN,at(b,k),.3+.05*k) for k in(0,3,6,8,10,11)];continue
        quiet=rest(b)
        for t,c,g in(fl[(e+seed)%len(fl)] if fill else ph[(e+b//4%2)%4]):
            if not fill and not (b%4)*16<=t<(b%4)*16+16:continue
            t=t if fill else t-(b%4)*16;i=int((b*16+t)*st)
            if quiet and c in'kstuv' and b%8<4:continue
            if c in M:x=M[c];s.put('brk',P.one('sng' if c=='s' and g<.5 else x[0],1.+.06*(e%2)),i,x[1]*(.25+.75*g)*(.6 if quiet else 1),{'h':-.25,'o':.2,'r':.3,'t':.35,'v':-.35}.get(c,0))
            if quiet:continue
            if c=='k':s.put('kick',K,i,.6+.4*g);keys.append(i)
            if c=='s' and g>=.55:s.put('snare',SN,i,.55+.35*g)
        if not quiet and b>=8:
            for k in((3,6,10,11,14) if e%2 else (2,5,8,11,13)):s.put('perc',P.one(('conga','quinto','cow')[(k+e)%3]),at(b,k),.35*(.6+.6*rng.random()),(-.4,.4)[k%2])
            if e%3==1:[s.put('perc',club.smp('linn/tamb'),at(b,k),.4,.4) for k in(4,12)]
        if b>=4 and not quiet and b<out+4:
            for a,l,m in q['riff']:
                if a//16==b%2 and not(fill and a%16>=8):
                    m2=r+m+(5 if b%8 in(4,5) else 0);L.append((at(b,a%16),int(l*st*.88),m2+(12 if hz(m2)<41 else 0),None,.6+.4*(a%4==0)));s.put('slap',P.inst(q['bass'],m2+12,min(.4,l*st/R),.04),at(b,a%16),.8)
        c=(0,3,7,10) if b%8 not in(4,5) else (5,8,12,15)
        if b>=8 and (z in(3,5) or quiet or e%2):
            if b%4 in((0,1) if e%2 else (2,3)):[s.put('horn',P.inst(q['horn'],top+m-(12 if m>9 else 0),.2 if k!=10 else .5,.05),at(b,k),.55,p) for k in((0,3,10) if b%2 else (6,14)) for m,p in zip(c,(-.4,-.1,.2,.4))]
        if b>=4 and (e%4!=2):[s.put('gtr',P.inst(q['gtr'],top+m-12*(m>9),.13,.03),at(b,k)+int(j*.007*R),.6*g,.35) for k,g in((2,.8),(3,.4),(6,1.),(9,.4),(10,.9),(14,.8),(15,.5)) for j,m in enumerate(c[1:])]
        if z==3 and e%2 or quiet and b%8>=4:[s.put('keys',P.inst('org',top+m,.18,.03),at(b,k),.5,-.3) for k in((1,4,7,12) if b%2 else (3,8,11)) for m in c[:3]]
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);m=P.drive(mid/(abs(mid).max()+1e-9),3.,.15);s.put('bass',mid*.7+.3*f(m,'band',(200,2600),2),0)
    words(s,C,top,[b for b in range(9,out) if b%4==1 and not hole(b)],.75,((4,0),(7,3),(10,0)))
    for d in(A,B,D):swell(s,d,2)
    s.b['brk']=s.b['brk']*.8+.5*P.crush(s.b['brk'],2.6,120,8500);s.put('air',P.room(s.b['brk'],.4)*.12+P.room(s.b['horn'],.8)*.25+P.echo(s.b['gtr'],3*st,.3)*.2+(P.echo(s.b['vox'],4*st,.4,4)*.5 if 'vox' in s.b else 0),0)
    return finish(s,dict(kick=.95,snare=.5,brk=.55,perc=.32,sub=.7,bass=.55,slap=.45,horn=.42,gtr=.4,keys=.38,vox=.42,air=.42,fx=.36),dict(sub=.8,bass=.45,slap=.3,horn=.2,gtr=.2,air=.35,brk=.1),keys,-10.)
def dnb(q,seed,C):
    """drum and bass: kick on 1 and late on 11, snare hard on 5 and 13, quiet ghosts right after it, a real drummer under it, one reese that moves over a clean sine, chords in long air. 170 to 176, no swing on kick and snare"""
    s,rng=fresh(q['bpm'],seed);at=s.at;st=s.st;keys=[];K=P.kick(56,.09,260,1.1,3.2,.26);SN=P.snare(205,.14,1.1,3);H=P.hat(.018,8200);HO=P.hat(.07,7000);ph=[P.phrase(P.DRUM[a][i]) for a,i in q['ph']];fl=[P.phrase(t) for t in P.DRUM['fill']];r0=q['root'];top=r0+36-(12 if r0>31 else 0);TR={0:(0,3,7,10,14),-4:(-4,0,3,7,10),3:(3,7,10,14,17),-2:(-2,2,5,9,12)};NT=[]
    KK=[(0,10),(0,10),(0,7,10),(0,10,13)] if not q['jump'] else [(0,10),(0,2,10),(0,10,11),(0,7,10)]
    # the second drop is another story (STYLES.md: 'second drop changed'): T(b) = 0 call and answer of the bass, 1 a fast broken kick, 2 eight bars in half time, 3 everything; None = no turn here
    turn=q.get('turn',True);o4=[[0,1,2,3],[1,0,2,3],[0,2,1,3],[1,2,0,3]][seed%4];T=lambda b:o4[((b-D)//8)%4] if turn and D<=b<out else None;AN=q.get('answer') or ('ebf','slp','tbn','ovg','gmu')[seed%5]
    M={'s':('sn1',.55),'x':('stick',.5),'h':('hc1',.5),'p':('hc2',.4),'o':('ho',.4),'r':('ride',.3),'b':('ride',.3),'t':('tmh',.9),'u':('tmm',.9),'v':('tml',.9)}
    for b in range(N):
        z=zone(b);e=b//8;last=b%8==7;c=[top+m for m in TR[q['prog'][(b//4)%4]]];o=q['prog'][(b//4)%4]
        if hole(b):[s.put('snare',SN,at(b,k),.12+.05*k) for k in(0,2,4,6,7,8,9,10,11)];continue
        play=not rest(b)
        if play:
            if not last:
                for k in(((0,3,10) if b%2 else (0,7)) if T(b)==2 else ((0,2,10,13) if b%2 else (0,6,10)) if T(b)==1 else KK[(b+e)%4]):i=at(b,k);s.put('kick',K,i);keys.append(i)
                for k in((8,) if T(b)==2 else (4,12)):s.put('snare',SN,at(b,k),1.)
                for k,g in((5,.16),(7,.22),(9,.2),(15,.24)):
                    if rng.random()<.7:s.put('snare',P.one('sng'),at(b,k),g*1.3,.12)
            for k in range(16):s.put('hat',H,at(b,k),(.42,.2,.5,.26)[k%4]*(.8+.35*rng.random()),-.2)
            if e%2 or z==5:[s.put('hat',P.one('ride') if z==5 else HO,at(b,k),.42,.25) for k in(2,6,10,14)]
            if e%4==2:[s.put('perc',club.smp(('808/ma','linn/tamb')[k%2]),at(b,k),.3,.45) for k in range(0,16,3)]
        for t,x,g in(fl[(e+seed)%len(fl)] if last else ph[(e+b//4%2)%4]):       # the live drummer under the machine
            if not last and not (b%4)*16<=t<(b%4)*16+16:continue
            t=t if last else t-(b%4)*16;i=int((b*16+t)*st)
            if x in M and (play or b%8>=4 or x in'hpor'):s.put('brk',P.one(M[x][0],1.14),i,M[x][1]*(.3+.7*g)*(1 if play else .6),{'h':-.25,'o':.2,'r':.3,'t':.35,'v':-.35}.get(x,0))
            if last and play and x=='k':s.put('kick',K,i,.8);keys.append(i)
            if last and play and x=='s' and g>.5:s.put('snare',SN,i,.8*g)
        if play and b>=4 and b<out+4:
            for a,l,m,sl in ([(0,6,0,False),(6,3,12,True),(10,6,[-2,3][b%2],True)] if T(b)==2 else q['riff'][(b%2)+2*(z==3 or z==5 and (T(b) in(0,1) or not turn and e%2))]):
                m=m if (o+m)%12 in {x%12 for x in TR[o]} else 0      # the bass and its answer play only tones of the chord (1 January 2027: 'complete dissonance')
                if T(b)==0 and b%4>=2 and (a>=6 or b%4==3):        # the bass calls for two bars, a real instrument answers
                    s.put('ans',P.inst(AN,r0+24+o+(m if m<12 else 12),max(.18,l*st/R*.9),.05),at(b,a),.9*(.7+.3*(a%4!=0)),.15 if a%4 else -.15)
                    if a>=8 or b%4==3 and a:continue
                if last and a>=10:continue
                m2=r0+o+m;m2+=12 if hz(m2)<41 else 0;NT.append((at(b,a),int(l*st*.93),m2,m2-5 if sl else None,.5+.5*(a%4!=0)))
        if T(b)==0 and b%4>=2 and not last and play:n_=r0+o+(12 if hz(r0+o)<41 else 0);NT.append((at(b,8),int(7*st),n_,None,.3))      # the deep tone stays under the answer, never a hole in the bass
        if b>=2:                                                  # chords: held in the rests, short and late in the drops
            if not play or z==0:[s.put('keys',P.inst(q['keys'],n,15*st/R,.2),at(b,0),.5,p) for n,p in zip(c,(-.5,-.2,0,.3,.5)) if b%2==0 or not play];
            elif e%3!=2:[s.put('keys',P.inst(q['keys'],n,.35,.08),at(b,k),.5,p) for k in((3,9) if b%2 else (6,14)) for n,p in zip(c[:4],(-.4,-.1,.2,.4))]
            if b%4==0 and (e%2==0 or not play):y=P.sup([n-12 for n in c[:4]],4*16*st/R,det=.013,n=5,cut=(500,1900 if play else 3800),seed=b,rel=.2);s.put('pad',y,at(b,0),.6)
    n=s.n;fr=np.zeros(n);g=np.zeros(n);op=np.zeros(n)
    for i,l,m,sl,ac in NT:
        e=min(n,i+l);t=np.arange(e-i)/R;p=np.full(e-i,float(m))+(0 if sl is None else (sl-m)*np.exp(-t/.04));fr[i:e]=hz(p);g[i:e]=np.minimum(1,t/.003)*np.minimum(1,(t[-1]-t)/.012);op[i:e]=ac
    fr[fr==0]=48;ph_=np.cumsum(fr)/R;s.put('sub',P.drive(np.sin(2*np.pi*ph_),1.2)*g,0)
    if q['low']=='upb':
        for i,l,m,sl,ac in NT:s.put('bass',P.inst('upb',m+12,max(.2,l/R),.05),i,.9*(.7+.4*ac))
    else:
        w=(P.saw(ph_*2.011)+P.saw(ph_*1.989)+.8*P.saw(ph_*1.003)+.6*P.saw(ph_*4.02))/3;rt=np.full(n,6. if q['jump'] else 32.)
        for b in range(D,out):
            if T(b) is not None:rt[at(b,0):at(b+1,0)]=(8,3,5.333,(4 if b%2 else 6))[T(b)]                    # the filter of the bass moves at another speed in every eight bars
        mv=.5-.5*np.cos(2*np.pi*np.cumsum(1/rt)/st);cu=220+np.where(rt!=(6 if q['jump'] else 32),2400,2600 if q['jump'] else 1300)*mv*(.4+.6*op);lo,ba=P.svf(w,cu,1.6);x=f(P.drive(lo+.3*ba,2.6)*g,'high',95,2);s.put('bass',np.stack([x,np.roll(x,int(.009*R))]),0)
    for b0 in range(0,out,4):                                     # the hook: a real instrument, then saws and the instrument together
        z=zone(b0)
        if z not in(2,3,4,5) or z==3 and b0//8%2==0:continue
        for a,l,m in q['tune']:
            b=b0+a//16
            if hole(b) or b>=out:continue
            nn=top-12+m;ct={(top+x)%12 for x in TR[q['prog'][(b//4)%4]]}
            if nn%12 not in ct and (a%4==0 or l>=4 or (nn+1)%12 in ct or (nn-1)%12 in ct):nn+=min((x for x in range(-6,7) if (nn+x)%12 in ct),key=abs)      # long and strong notes of the tune belong to the chord
            s.put('lead',P.inst(q['lead2'],nn,max(.35,l*st/R),.1),at(b,a%16),.85,.1)
            if z==5:s.put('saw',P.sup([nn],l*st*.95/R,det=.012,n=5,cut=(4200,1800),seed=nn,rel=.03),at(b,a%16),.5)
    words(s,C,top,[b for b in range(A+2,out,8)],.65,((0,0),(3,3),(6,7)))
    for d in(A,B,D):swell(s,d)
    for k_,c_ in(('keys',210),('pad',260),('ans',150),('lead',180)):                # the chords and the tune leave the low middle to the bass (ears on 219, 220, 227, 231: crowded there)
        if k_ in s.b:s.b[k_]=f(s.b[k_],'high',c_,2)
    s.b['brk']=.7*s.b['brk']+.5*P.crush(s.b['brk'],2.6,150,8500)
    if 'ans' not in s.b:s.put('ans',np.zeros((2,10)),0)
    s.put('air',P.room(s.b['ans'],.6)*.25+P.room(s.b['snare'],.5)*.16+P.echo(s.b['lead'],3*st,.42,5)*.4+P.room(s.b['lead'],1.6)*.3+P.room(s.b['keys'],1.6)*.35+(P.echo(s.b['vox'],3*st,.5,6)*.6 if 'vox' in s.b else 0),0)
    return finish(s,dict(kick=1.05,snare=.78,hat=.3,brk=.36,perc=.25,sub=.85,bass=.5,keys=.42,ans=.55,pad=.32,lead=.5,saw=.22,vox=.4,air=.45,fx=.34),dict(sub=.97,bass=.72,keys=.3,pad=.6,lead=.1,air=.4,brk=.15,saw=.3,ans=.2),keys,-10.4,[-5.4,-3.6,-9.2,-13.2,-13.8,-16,-17.5,-19.,-22.5])
TAB=[('acid',ACID,acid),('techno',TECHNO,techno),('trance',TRANCE,trance),('breaks',BREAKS,breaks)]
def make(name,seed=1,stems=None):
    if name.startswith('grow-'):
        st_=name[5:];q=grow(st_,seed);shape(q);print(q);return dict(acid=acid,techno=techno,trance=trance,dnb=dnb)[st_](q,seed,syll(stems,15*R/q['bpm']))
    for sty,T,fn in TAB:
        if name in T:
            shape(T[name]);return fn(T[name],seed,syll(stems,15*R/T[name]['bpm']))
if __name__=='__main__':
    x=make(sys.argv[1],int(sys.argv[3]) if len(sys.argv)>3 else 1,sys.argv[4] if len(sys.argv)>4 else None);sf.write(sys.argv[2],x,R);print(sys.argv[2],round(len(x)/R,1),'s')
