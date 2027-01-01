#!/usr/bin/env python3
"""The night shift, 1 January 2027, 02:15, the Architect on the deep hour: "pure rubbish, take the electronic vocal away, it is false and does not fit the style. When do you start to use what you read?"
So: every club style is built from the lessons, with NO voice at all, in the spirit he confirmed (technoset.py: a rest never sleeps). Seed = record, the same seed gives the same record.
  python3 tools/factory/nightset.py STYLE out.wav SEED      STYLE = deep electro breaks garage (built here, garage on ukg.py), minimal techhouse afro progressive (groove.py without a voice), dnb trance acid (floor.py)
What each lesson became, so that it can be heard and checked:
 law 3, 14  a part comes or goes only on the line of 8 bars; the mix of two records lasts 32 beats
 law 5      the kick holds the floor, the surprise sits in bass, chords and hands (middle syncopation)
 law 6, 8   nothing is late by chance; life comes from loud and soft, weak sixteenths 20 to 30 percent softer
 law 7      swing per style: deep 57 to 60, electro 50, breaks the drummer's own
 law 10     two or four chords with sevenths and ninths; the fragile chord only in a rest
 law 12     a loop of 3, 5 or 7 steps over the straight 16 in the hands, back on the one after 8 bars
 law 20, 24 bass in the middle, its notes between the kicks
 law 23     deep: warm chords and a round bass with its own tune; electro: 808, NO four even kicks; breaks: a drummer, NO four even kicks"""
import sys,os,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,club,floor as F,groove as G
R=P.R;hz=P.hz;f=P.f;smp=club.smp;INFO=G.INFO
HANDS=dict(garage=('linn/stick-h','bongoh'),deep=('conga','bongol'),minimal=('cajon1','clave'),techhouse=('linn/conga-h','conga'),afro=('dar2','quinto'),progressive=('conga','bongoh'),electro=('808/mc25','808/hc25'),breaks=('conga','quinto'),dnb=('conga','quinto'))
def awake(style,seed):
    """a rest never sleeps (his word on techno): hands roll in threes over the four, a low heart goes on, the last four bars climb into the drop"""
    old=F.finish
    def fin(s,bus,duck,keys,loud=-10.8,want=None):
        rng=np.random.default_rng(seed*13);h=HANDS.get(style,('conga','quinto'));lp=(3,5,7)[seed%3]
        for b in range(F.A,F.out):
            if not F.rest(b) or F.hole(b):continue
            left=(F.B if b<F.B else F.D)-b
            for k in range(16):
                a=(b*16+k)%lp==0;s.put('rst',smp(h[a],1+.05*((k*5+b)%3)),s.at(b,k),((.85 if a else (.34,.14,.26,.18)[k%4])*(.8+.3*rng.random()))*(1.12-.05*min(left,8)),(-.35,.35)[k%2])
                if left<=4 and (k%4==0 if left>2 else k%2==0):s.put('rst',smp('linn/snare-h') if style!='electro' else smp('808/sd2550'),s.at(b,k),.16+.07*(4-left)+.008*k,0)
            for k in ((0,6,10) if style in('electro','breaks','dnb') else (0,8) if left>4 else (0,4,8,12)):s.put('rst',smp('808/bd2510'),s.at(b,k),.62 if k==0 else .42,0)
        if 'vox' not in s.b:s.put('vox',np.zeros((2,10)),0)
        s.falls=[(s.at(F.b1,0),s.at(F.b1+2,0),.85),(s.at(F.b2,0),s.at(F.b2+2,0),.85)]
        if want:s.want=want
        return P.master(s,dict(bus,rst=1.25),dict(duck,rst=0),keys,loud)
    F.finish=fin;return old
def deep(seed):
    r0=np.random.default_rng(seed*6679);pick=lambda L:L[int(r0.integers(len(L)))];bpm=int(r0.integers(121,125));F.shape(dict(form=seed%4));s,rng=G.start(bpm,seed,pick((.57,.58,.6)));at=s.at;st=s.st;keys=[]
    root=G.low(24+int(r0.integers(12)));top=root+24+(12 if root<34 else 0);CH=pick(('fmp','org','vib','pno','fmp'));LD=pick(('sax','tru','flt','vib','clr','gtr','mar')) if seed<=20 else pick(('vib','gtr','mar','flt','kal','hrp','fmp'));pro=pick(((0,5),(0,-2),(0,3),(0,-4),(0,5,3,-2),(0,-4,-2,0),(0,0,5,5)))
    Q={0:(0,3,7,10,14),5:(5,8,12,15,19),-2:(-2,2,5,9,12),3:(3,7,10,14,17),-4:(-4,0,3,7,10)};sc=(0,2,3,5,7,9,10);INFO.update(bpm=bpm,root=root,chords=CH,lead=LD,prog=pro)
    K=P.kick(max(47,hz(root) if hz(root)<57 else 50),.19,165,.38,2.);CL=smp(pick(('clap1','808/cp','linn/snare-h')));hc=smp(pick(('cr78/hihat','808/ch')));ho=P.hat(.095,6600);F.four(s,rng,K,CL,hc,ho,'deep',keys,8);s.b['snare']*=.62;s.b['hat']*=.85
    # the chord speaks twice in two bars, always off the beat; the bass has a tune of its own and breathes between the kicks
    cr=[pick(((3,10),(2,7,14),(6,13),(3,6,11),(7,15))) for _ in range(4)];bl=[]
    for v in range(4):
        ks=sorted(set([0 if v%2==0 else 2]+r0.choice([2,3,6,7,10,11,13,14],int(r0.integers(3,5)),replace=False).tolist()));m=0;q=[]
        for j,k in enumerate(ks):
            l=(ks[j+1] if j+1<len(ks) else 17)-k;q.append((k,min(l,3)*.92,m,.4+.5*(k%4!=0)));m=int(pick((0,0,7,10,12,3,-2,5)))
        bl.append(q)
    phr=G.motif(r0,sc,sorted(r0.choice([0,2,3,6,8,10,11,14],int(r0.integers(3,5)),replace=False).tolist()),5,19);an=G.motif(r0,sc,sorted(r0.choice([4,6,7,10,12],2,replace=False).tolist()),3,15);lp=pick((5,7));HA=pick((('conga','quinto'),('bongol','bongoh'),('linn/conga-l','linn/conga-h'),('cr78/conga-l' if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sounds/cr78/conga-l.wav')) else 'conga','clave')));L=[]
    for b in range(F.N):
        z=F.zone(b);e=b//8;last=b%8==7;q=F.rest(b);o=pro[(b//(4 if len(pro)==2 else 2))%len(pro)];c=[top-12+m for m in Q[o]];op=np.interp(b,[0,F.A,F.b1,F.b1+1,F.B,F.b2,F.D,F.out,F.N],[500,1100,2600,900,2000,3800,1600,4200,700])
        if F.hole(b):continue
        for k in range(16):
            if b>=2:s.put('perc',P.one('shd'),at(b,k),(.2,.11,.3,.15)[k%4]*(.8+.3*rng.random()),.45)
            if b>=4 and ((b*16+k)%lp==0 or k in(6,14)) and not(q and b%8<2):s.put('perc',smp(HA[((b*16+k)//lp)%2],1+.04*(k%3)),at(b,k),.46*(.65+.5*rng.random()),(-.4,.35)[k%2])
        if e%4==3 and not q:[s.put('perc',smp('808/rs'),at(b,k),.3,-.5) for k in((3,11,14) if b%2 else (6,9))]
        for j,k in enumerate(cr[(b%2)+2*(e%2)]):
            d=(.34 if not q else 1.1)*(1.35 if j==0 else 1);h=.34*(1 if j==0 else .72)*(.9+.2*rng.random())
            for m,g in zip(c,(1,.8,.75,.7,.5)):s.put('chd',f(P.inst(CH,m,d,.18),'low',op*1.6,1),at(b,k),h*g,(-.18,.18)[j%2])
        if (z>=1 and b%2==0):s.put('pad',P.sup(c[:4],32*st/R,.009,5,(op*.3+160,op*.45+200),.7,b+seed,.25),at(b,0),.5 if not q else .8)
        if not q and b>=4 and b<F.out+5 and not(e%4==2 and b%8<1):
            for k,l,m,a in bl[(b%2)+(2 if e%4==3 or z==5 and e%2 else 0)]:
                if last and k>=11:continue
                L.append((at(b,k),int(l*st),G.low(root+o+m-(12 if m>=10 else 0)) if m!=12 else root+o+12,None,a))
        if z in(2,3,4,5) and e%2==(1 if z==3 else 0) and b%4<2:
            for a,l,m in phr:
                if a//16==b%2:s.put('led',P.inst(LD,top+m-(12 if LD in('sax','tru') and m>9 else 0),min(1.4,max(.25,l*st/R)),.12),at(b,a%16),.8*(.75+.3*rng.random()),.12)
        if z in(3,5) and b%8>=6:
            for a,l,m in an:
                if a//16==b%2:s.put('led',P.inst('vib' if LD!='vib' else 'gtr',top+m,.5,.12),at(b,a%16),.6,-.3)
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);s.put('bass',f(mid,'low',520,2),0)
    for d_ in(F.A,F.B,F.D):F.swell(s,d_,2,.16)
    s.put('air',P.echo(s.b['chd'],3*st,.52,8,300,3200)*.5+P.room(s.b['chd'],1.3)*.25+(P.room(s.b['led'],1.8)*.45+P.echo(s.b['led'],4*st,.35,4)*.25 if 'led' in s.b else 0)+P.room(s.b['perc'],.5)*.16+P.room(s.b['snare'],.7)*.2,0)
    return F.finish(s,dict(kick=1.,snare=.34,hat=.26,perc=.5,sub=.82,bass=.62,chd=.62,pad=.3,led=.44,air=.44,fx=.22),dict(sub=.9,bass=.5,chd=.25,pad=.6,air=.4,led=.1),keys,-10.8,[-5.2,-4.2,-8.4,-11.8,-13.2,-15.6,-17.4,-19.4,-22.5])
def electro(seed):
    r0=np.random.default_rng(seed*8191);pick=lambda L:L[int(r0.integers(len(L)))];bpm=int(r0.integers(127,133));F.shape(dict(form=seed%4));s,rng=G.start(bpm,seed,.5);at=s.at;st=s.st;keys=[]
    root=G.low(24+int(r0.integers(12)));top=root+24+(12 if root<34 else 0);sc=pick(((0,3,5,7,10),(0,1,5,7,8),(0,2,3,7,8,10)));pro=pick(((0,0,0,-2),(0,0,3,-2),(0,0,-4,-2),(0,0,0,0)));LD=pick(('dul','vib','clv','hrp','mtr','flt'))
    KP=[pick(((0,7,10),(0,3,10),(0,6,10,15),(0,7,10,13),(0,5,10))) for _ in range(2)]+[(0,2,7,10)];BP=sorted(set([0,3]+r0.choice([5,6,8,10,11,12,14,15],int(r0.integers(3,6)),replace=False).tolist()));bn=[0]+[int(pick((0,0,12,12)+tuple(sc[1:]))) for _ in BP[1:]];ar=[int(pick(sc))+pick((0,12)) for _ in range(pick((6,8,12,16)))];INFO.update(bpm=bpm,root=root,lead=LD,kick=KP,bass=BP)
    K=P.drive(np.pad(smp('808/bd5025'),(0,0)),1.5);SN=smp('808/sd2550');CP=smp('808/cp');H=smp('808/ch');HO=smp('808/oh25');tune=G.motif(r0,sc,pick(((0,3,6,10,12),(0,4,6,11),(0,3,8,11,14),(0,2,6,8,14))),0,17);tu2=G.motif(r0,sc,pick(((0,6,12),(2,6,10),(0,8))),4,19);L=[]
    for b in range(F.N):
        z=F.zone(b);e=b//8;last=b%8==7;q=F.rest(b);o=pro[(b//4)%4]
        if F.hole(b):[s.put('snare',SN,at(b,k),.2+.05*k) for k in(0,3,6,8,10,11)];continue
        if not q:
            for k in(KP[2] if last else KP[(b+e)%2]):i=at(b,k);s.put('kick',K,i,1. if k in(0,10) else .8);keys.append(i)
            if b>=2:[s.put('snare',SN,at(b,k),.9) for k in(4,12)];[s.put('snare',CP,at(b,k),.5) for k in(4,12) if e%2];[s.put('snare',CP,at(b,k),.16) for k in(7,14)]
            if last:[s.put('tom',smp(('808/ht25','808/mt25','808/lt25')[j//2]),at(b,k),.7,(-.4,0,.4)[j//2]) for j,k in enumerate((8,9,11,12,14,15))]
        for k in range(16):
            s.put('hat',H,at(b,k),(.5,.24,.4,.3)[k%4]*(.8+.3*rng.random()),-.2)
            if not q and b>=8 and e%3!=0 and (b*16+k)%(5 if e%2 else 7)==0:s.put('cow',smp('808/cb',1 if k%3 else 1.12),at(b,k),.3,.35)
        if not q and b>=4:[s.put('hat',HO,at(b,k),.34,.15) for k in((6,14) if e%2 else (2,10))]
        if not q and b>=2 and b<F.out+5:
            for j,(k,m) in enumerate(zip(BP,bn)):
                if last and k>=8:continue
                l=(BP[j+1] if j+1<len(BP) else 17)-k;L.append((at(b,k),int(min(l,2)*st*.8),root+o+m,None,.5+.5*(j%2)))
        cu=np.interp(b%32,[0,16,31],[700,4200,1200])
        if b>=8 and (z!=3 or e%2 or q):
            for k in range(0,16,1 if z==5 or q else 2):
                m=top+o+ar[(b*16+k)%len(ar)];t=np.arange(int(.16*R))/R;w=np.sign(np.sin(2*np.pi*hz(m)*t))+P.saw(hz(m)*1.004*t);s.put('arp',P.svf(w,250+cu*np.exp(-t/.045),2.2)[0]*np.exp(-t/.06),at(b,k),.34*(.7+.4*rng.random()),(-.5,.5)[(k//2)%2])
        if b>=8 and b%4==(3 if e%2 else 1):[s.put('stb',P.sup([top+o+m for m in(0,3 if 3 in sc else 1,7,10)],.16,.014,7,(4600,700),1.3,b+seed),at(b,k),.7) for k in((3,6) if e%2 else (10,13))]
        if (q or z in(3,5)) and b%2==0:s.put('pad',P.sup([top-12+o+m for m in(0,7,12,15 if 3 in sc else 13)],32*st/R,.011,5,(500,1500),.9,b,.2),at(b,0),.5)
        if z in(2,3,4,5) and not(z==3 and e%2==0):
            for a,l,m in(tune if b%4<2 else tu2):
                if a//16==b%2:s.put('led',P.inst(LD,top+m,max(.3,l*st/R),.08),at(b,a%16),.8,.1);(z==5 and s.put('saw',P.sup([top+m],l*st*.9/R,.01,5,(3800,1500),1.,m,.03),at(b,a%16),.4))
    sub,mid=P.bassline(s,L,'roll');s.put('sub',sub,0);s.put('bass',P.drive(mid/(abs(mid).max()+1e-9),2.4)*.8,0)
    for d_ in(F.A,F.B,F.D):F.swell(s,d_,2,.3)
    s.put('air',P.echo(s.b['arp'],3*st,.42,5)*.4+(P.echo(s.b['led'],3*st,.45,6)*.45+P.room(s.b['led'],1.6)*.3 if 'led' in s.b else 0)+P.room(s.b['snare'],.8)*.24+P.echo(s.b['stb'],3*st,.4,4)*.4,0)
    return F.finish(s,dict(kick=1.15,snare=.62,hat=.34,cow=.3,tom=.5,sub=.7,bass=.62,arp=.4,stb=.42,pad=.3,led=.46,saw=.24,air=.44,fx=.32),dict(sub=.7,bass=.4,arp=.15,pad=.4,air=.3),keys,-10.3)
def breaks(seed):
    r=np.random.default_rng(seed*4447);pick=lambda L:L[int(r.integers(len(L)))];al=[(a,i) for a in('funk','soul','hip') for i in range(len(P.DRUM[a]))];rf=[];k=0
    while k<32:
        d=int(pick((1,2,2,3)));rf.append((k,d,0 if k%16==0 else int(pick((0,0,12,10,7,3,5,-2)))));k+=d+int(pick((1,1,2,2,3)))
    q=dict(bpm=int(r.integers(131,138)),root=int(r.integers(28,34)),ph=tuple(al[i] for i in r.permutation(len(al))[:4]),bass=pick(('slp','ebf','upb')),horn=pick(('brs','tbn','sax','tru')),gtr=pick(('gmu','ovg','clv','fmp')),riff=rf,form=seed%4);INFO.update({a:q[a] for a in('bpm','root','bass','horn','gtr')});F.shape(q);return F.breaks(q,seed,[])
def garage(seed):
    import ukg
    r=np.random.default_rng(seed*5923);pick=lambda L:L[int(r.integers(len(L)))];k=list(ukg.RIFF);i=r.permutation(len(k))[:2];fm=int(r.integers(3))
    q=dict(bpm=int(r.integers(130,137)),sw=pick((.58,.6,.61,.62)),kit=seed%3,bass=('organ','warp','reese')[int(r.integers(3))],riff=(k[i[0]],k[i[1]]),move=pick(list(ukg.MOVE)),stab=pick(('organ','rhodes','piano','strings','guitar','harp','organ')),spark=pick(('vib','kal','mar','pan','piz','hrp','dul')),four=seed%2,up=0,form=fm,root=int(r.integers(12)))
    F.N=112;F.A,F.b1,F.B,F.b2,F.D,F.out=((8,32,40,72,76,104),(8,40,44,68,76,104),(8,24,32,64,68,104))[fm];INFO.update(bpm=q['bpm'],root=q['root'],bass=q['bass'],stab=q['stab'],lead=q['spark'],form=fm);ukg.TABLE['n']=q;old=P.master
    def m(s,bus,duck,keys,loud=-10.8):P.master=old;return F.finish(s,bus,duck,keys,loud)
    P.master=m
    try:return ukg.make('n',None,seed)
    finally:P.master=old
AHEAD=dict(garage=.68,acid=.68,trance=.46,techno=.01)               # the drums in front, see front() in produce.py ; the techno set he loved measures .42 (technoset.py engine)
def make(style,seed):
    INFO.clear();P.FRONT=AHEAD.get(style) if os.environ.get('GAIA_FRONT')!='0' else None
    if style=='techno':                                          # his measure: technoset.py with a row grown from rules, answers and all
        import technoset as Z
        r=np.random.default_rng(seed*911);q=F.grow('techno',seed);F.shape(dict(form=0));q.update(seed=seed,form=int(r.integers(5)),add=('brake','conga','tom','clave','kal','cow','dar','agogo','mar','bongo','did')[int(r.integers(11))]);Z.T['n']=q;INFO.update(bpm=q['bpm'],root=q['root'],colour=q['color'],answer=q['add'],stab=q['stab']);return Z.make('n')
    old=awake(style,seed)
    try:
        if style in('deep','electro','breaks','garage'):return globals()[style](seed)
        if style in('minimal','techhouse','afro','progressive'):return getattr(G,style)(seed,None)
        q=F.grow(style,seed);F.shape(q);INFO.update(bpm=q['bpm'],root=q['root'],lead=q.get('lead2',q.get('color')));return getattr(F,style)(q,seed,[])
    finally:F.finish=old
if __name__=='__main__':
    a=sys.argv;x=make(a[1],int(a[3]));INFO['marks']=[F.A,F.b1,F.B,F.b2,F.D,F.out];INFO['marks']=[F.A,F.b1,F.B,F.b2,F.D,F.out];sf.write(a[2],x,R);import json;json.dump({k:(list(v) if isinstance(v,tuple) else v) for k,v in INFO.items()},open(a[2]+'.json','w'),default=str);print(a[2],round(len(x)/R,1),'s',INFO,flush=True)
