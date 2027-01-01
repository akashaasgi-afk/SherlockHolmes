#!/usr/bin/env python3
"""The hour of Japan with NO sung voice (law 32: no voice made by a machine). Koto, shamisen, shakuhachi, bamboo flute and taiko, from countries/Japan.md. 1 January 2027.
  python3 tools/factory/nippon.py out.wav SEED        seed % 6 = the kind of music, from old to new:
  0 festival: DON doko don DON, flute, small high drum, hand gong      1 shamisen and rock band (the new mix: IV V iii vi under an old scale)
  2 New Year: two kotos and a shakuhachi over a walking drum           3 work dance (ondo): swung don-go don-go, mallets and claps
  4 three taiko players who talk, a shakuhachi calls                   5 city evening: electric piano, slap bass, koto sings the tune
What the lessons became: the tune has four parts A A' B A' and comes back note for note (law 9); parts change only on the line of 8 bars (law 3); the scale is the one of the kind (min'yo 0 3 5 7 10, miyako-bushi 0 1 5 7 8, yonanuki);
ornaments: the flute slides into the note and shakes only late in a long note, the koto bends after the pluck and runs down five strings at the end of a phrase; ma = half a bar of silence before the big return; the rest keeps a drum (his word: a rest never sleeps).
Every tune grows from the seed: no song of anybody is copied."""
import sys,os,json,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,club
R=P.R;hz=P.hz;f=P.f;smp=club.smp;INFO={};VAR=np.random.default_rng(1)
def src(i,m):h=hz(m);n=min(P.PITCH[i],key=lambda q:abs(np.log(q[1]/h)));return P.one(n[0]),h/n[1]
def blow(i,m,sec,rng,slide=True):
    """a wind note as long as it must be: the steady middle of the recording goes round, the pitch slides in from below and shakes late"""
    x,r=src(i,m);n=int(sec*R);t=np.arange(n)/R;c=np.zeros(n)
    if slide:c-=(1.6 if rng.random()<.4 else .7)*np.exp(-t/.045)
    c+=.28*np.sin(2*np.pi*5.1*t+1)*np.clip((t-.38)/.5,0,1);c-=.9*np.clip((t-sec+.09)/.09,0,1)*(rng.random()<.5);p=np.cumsum(r*2**(c/12));a,b=int(.45*R),min(len(x)-10,int(1.25*R));L=b-a;w=int(.12*R)
    y=x.copy();k=np.linspace(0,1,w);y[b-w:b]=x[b-w:b]*(1-k)**.5+x[a-w:a]*k**.5;q=np.where(p<b,p,a+(p-a)%L);o=np.interp(q,np.arange(len(y)),y);e=np.minimum(1,t/.02)*np.minimum(1,(t[-1]-t)/.07)*(.72+.28*np.clip(t/.5,0,1))
    # the breath of the player: air round the tone, a puff at the start, more air when the note is soft; the level of the tone is never quite still
    w=rng.standard_normal(n);h=hz(m);br=f(w,'band',(h*.9,min(9000,h*5)),2);br/=abs(br).max()+1e-9;lv=abs(o).max()+1e-9
    sl=np.interp(t,np.arange(0,sec+.3,.11),1+.1*rng.standard_normal(len(np.arange(0,sec+.3,.11))));return (o*sl+lv*br*(.13+.5*np.exp(-t/.035)))*e
def pluck(i,m,sec,bend=0.,rel=.12):
    x,r=src(i,m);r*=2**(VAR.normal(0,.05)/12);n=int(min(sec,1.7/max(r,.5))*R);t=np.arange(n)/R;c=bend*np.clip((t-.09)/.07,0,1)*np.exp(-np.maximum(0,t-.3)/.25);y=np.interp(np.cumsum(r*2**(c/12)),np.arange(len(x)),x,right=0);k=min(n,int(rel*R));y[-k:]*=np.linspace(1,0,k)
    # no two strokes alike: another place on the string (a comb), another hardness (dark or bright), the plectrum on the skin, the wood of the body
    d=max(2,int(R/hz(m)*VAR.uniform(.09,.3)));y[d:]-=.55*y[:-d].copy();y=f(y,'low',float(np.clip(VAR.normal(6200 if i=='sha' else 4800,1500),2200,10000)),1);a=abs(y).max()+1e-9
    c=int(.022*R);tick=VAR.standard_normal(c)*np.exp(-np.arange(c)/R/.004);y[:c]+=a*(.34 if i=='sha' else .14)*f(tick,'band',(500,4200),2)[:len(y[:c])]
    b=f(y,'band',(170,420),2);return (y+.7*b)/a*.8
def tune(r,sc,lo,hi,rh):
    """four parts of two bars: A, A with another end, B higher, A with the home note"""
    Q=[12*o+x for o in(-1,0,1,2) for x in sc if lo<=12*o+x<=hi];home=[j for j,x in enumerate(Q) if x%12==0];fifth=[j for j,x in enumerate(Q) if x%12==7]
    def part(i,rr,end):
        o=[]
        for h in(0,1):
            K=rr[h]
            for j,k in enumerate(K):
                if h==1 and j==len(K)-1:i=min(end,key=lambda q:abs(q-i))
                o.append((h*16+k,(K[j+1] if j+1<len(K) else 16)-k,Q[i]));i=int(np.clip(i+r.choice([-2,-1,-1,1,1,2,3]),0,len(Q)-1))
        return o
    a=part(home[len(home)//2],rh[:2],fifth);e=[x for x in a if x[0]<16]+part(min(home[-1],len(Q)-3),(rh[0],rh[1]),home)[len(rh[0]):];b=part(min(len(Q)-1,home[-1]+1),rh[2:4],fifth);e[-1]=(e[-1][0],e[-1][1],min((Q[j] for j in home),key=lambda x:abs(x-e[-2][2])));return [a,e,b,e]
DR={0:("D...d.k.d...D...","D.d.d.k.D.d.D.dk",.0),1:("D.....D.D...D.k.","D..D..D.D..D.D.d",.0),2:("D.......d.....d.","D.....d.d...k.d.",.0),3:("D..kd..kD..kd.dk","D..kD..kd.dkD.D.",.0),4:("D..d..D.k.d.D.dk","D.ddD.ddk.k.D.D.",.0),5:("D.........D.....","D.....D...D...d.",.0)}
def make(seed):
    global VAR;VAR=np.random.default_rng(seed*31);kind=seed%6;r=np.random.default_rng(seed*9973);pick=lambda L:L[int(r.integers(len(L)))]
    bpm=int(r.integers(*((126,139),(134,149),(98,109),(110,121),(120,133),(106,117))[kind]));sw=(.54,.5,.5,.64,.5,.55)[kind];bars=8*max(10,round(212/(240/bpm)/8));s=P.Song(bpm,bars,sw);P.rng=np.random.default_rng(seed);rng=P.rng;at=s.at;st=s.st
    sc=((0,3,5,7,10),pick(((0,2,3,7,8),(0,3,5,7,10))),(0,1,5,7,8),pick(((0,3,5,7,10),(0,2,5,7,9))),pick(((0,1,5,7,8),(0,3,5,7,10))),(0,2,4,7,9))[kind];root=int(r.integers(50,57));root-=12*(root>=56)
    RH=[(0,4,6,8,12),(0,3,6,8,12),(0,4,8,10,12,14),(0,2,4,8,12),(0,6,8,12),(0,4,7,8,12),(0,2,4,6,8,12)];SL=[(0,8),(0,6,8),(0,4,8),(0,8,12),(0,12)];rh=[pick(SL if kind in(2,4) else RH) for _ in range(4)];T=tune(r,sc,-5,17,rh);T2=tune(r,sc,-5,17,[pick(SL) for _ in range(4)])
    LD,AN=((pick(('rec','shk')),'sha'),('sha',pick(('shk','kot'))),('shk','kot'),(pick(('rec','shk')),'sha'),('shk','sha'),('kot',pick(('shk','rec'))))[kind];pro=((0,),pick(((-4,-2,-5,0),(-4,-2,0,0),(0,-4,-2,-5))),(0,),(0,),(0,),pick(((5,7,4,-3),(5,4,2,0),(-3,2,7,0))))[kind];LD=('rec','shk')[seed//6%2] if kind in(0,3) else LD;INFO.update(bpm=bpm,root=root,kind=('festival','shamisen and band','New Year','work dance','three drums','city evening')[kind],lead=LD,answer=AN)
    nb=bars//8;mid=pick(('T','T','S'));F=['I','A','A','B',mid,'A','B','M','F','F'];
    while len(F)<nb:F.insert(3 if len(F)%2 else -2,'A' if len(F)%2 else 'F') if len(F)<12 else F.insert(5,pick(('S','T','B')))
    F=F[:nb-1]+['O'] if len(F)>=nb else F
    HIT={};DP=[P.phrase(P.DRUM[a][i]) for a,i in(('soul',int(r.integers(4))),('funk',int(r.integers(4))))];KIT={'s':('sn1',.9),'x':('stick',.5),'h':('hc1',.42),'p':('hc2',.34),'o':('ho',.34),'r':('ride',.3),'b':('ride',.3),'t':('tmh',.8),'u':('tmm',.8),'v':('tml',.8),'k':('tml',.0)};BIG=(lambda x:x/abs(x).max())(np.pad(smp('tai',.66),(0,0)));OD=smp('tup',.72);MD=smp('tai',1.12);SH=smp('frames',1.5);WD=smp('wood');W2=smp('wood2');KN=smp('agoh',1.5);CLP=smp('clap1');sh=pick((("x.xxx.xxx.xxx.xx"),("x.x.xxx.x.xxx.x."),("xxx.xxx.xxx.xxxx"),("x..xx.x.x..xx.xx")));A1,A2,_=DR[kind];keys=[];ost=[pick(sc)+pick((0,0,12)) for _ in range(pick((6,8,8,12)))];ost[0]=0;rif=sorted(r.choice(range(1,16),6,replace=False).tolist())+[];rif=[0]+rif;rn=[0]+[pick(sc)-pick((0,0,12)) for _ in rif[1:]]
    def strike(X,v):
        """a skin is not a machine: a soft stroke is dark, a hard one is bright, and no two strokes have the same tone"""
        q=int(round(4*min(1,max(0,v)))),int(rng.integers(5));K=(id(X),)+q
        if K not in HIT:
            w=1+(q[1]-2)*.011;y=np.interp(np.arange(0,len(X)-1,w),np.arange(len(X)),X);HIT[K]=f(y,'low',(900,1500,2800,5200,11000)[q[0]],2)*(1,1,.97,1.03,1)[q[1]]
        return HIT[K]
    def big(b,k,g,pan=0.):
        i=at(b,k);s.put('odo',strike(BIG,g),i,g,pan-.08);s.put('odo',strike(OD,g),i+int(.006*R),g*.7,pan+.12)
        if g>.75:keys.append(i)
    def drummer(b,w,v):
        for t,x,g in DP[w]:
            if (b%4)*16<=t<(b%4)*16+16 and x in KIT and KIT[x][1]:s.put('snr',strike(P.one(KIT[x][0]),.35+.65*g),int((b*16+t-(b%4)*16)*st),KIT[x][1]*(.35+.65*g)*v,{'h':-.25,'o':.2,'r':.3,'t':.35,'v':-.35}.get(x,0))
    def roll(b,k0,k1,a,z,X,pan=0.):
        q=k0;d=2.
        while q<k1:u=(q-k0)/(k1-k0);s.put('tai',strike(X,a+(z-a)*u),int((b*16+q)*st),a+(z-a)*u,pan+.3*(-1)**int(q*2));q+=max(.5,d*(1-u))
    def theme(b,inst,TT,tr,g,pan,bus='led'):
        for a,l,m in TT[(b//2)%4]:
            if a//16!=b%2:continue
            n=root+12+m+tr;sec=l*st/R;i=at(b,a%16);v=g*(.8+.3*rng.random())*(1.12 if a%16==0 else 1)
            if inst in('shk','rec'):
                if l>=3 and rng.random()<.35:s.put(bus,blow(inst,n+pick((2,3)),.07,rng,False),i-int(.06*R),v*.6,pan)
                s.put(bus,blow(inst,n,sec*.96,rng),i,v,pan)
            else:
                s.put(bus,pluck(inst,n,max(.3,sec*1.25),.9 if l>=6 and rng.random()<.5 else 0),i,v,pan)
                if l>=6:                                                     # a long note of a plucked string is beaten again and again, softer, then louder
                    for j in range(2,int(l)):s.put(bus,pluck(inst,n,.2),at(b,a%16)+int(j*st),v*(.3+.5*j/l)*(1 if j%2 else .7),pan)
    for b in range(bars):
        z=F[b//8];j=b%8;last=j==7;e=b//8;loud=z in'ABFT';ma=b+1<bars and last and F[min(nb-1,e+1)]=='F' and z!='F';o=pro[(b//(2 if kind==1 else 1))%len(pro)]
        pat=A2 if (b%4==3 or z=='F' and b%2) else A1
        if ma:big(b,0,1.);big(b,3,.8);s.put('wod',WD,at(b,6),.9);roll(b,12,16,.3,.8,MD);continue           # ma: half a bar of silence before the big return
        # drums
        g=1. if loud else .62
        if z!='I' or j>=(0 if kind in(0,3,4) else 2):
            for k,c in enumerate(pat):
                if last and k>=8 and z not in'MI':break
                if c=='D':big(b,k,g*(1 if k==0 else .86))
                elif c=='d':v=.8*g*(.55+.5*rng.random());s.put('tai',strike(MD,v),at(b,k),v,.22)
                elif c=='k':s.put('wod',WD,at(b,k),.62*g,-.3)
            if last and z not in'MI':roll(b,8,16,.25,1.,MD)
        if z=='T' or z=='M':                                                # the drums talk: one asks, one answers
            lo=j%4<2;K=[x for x in range(16) if ((x*(3 if lo else 5)+e*7+j%2*3)%8)<(4 if z=='T' else 2)]
            for k in K:s.put('tai',strike(MD if lo else SH,(.9 if k%4==0 else .3+.4*rng.random())),at(b,k),(.75 if k%4==0 else .5)*(.8+.35*rng.random())*(1 if z=='T' else .8),-.4 if lo else .4)
            if j%4==3:roll(b,8,16,.2,.8,SH,.3)
        if loud and (b>=4):
            for k,c in enumerate(sh):
                if c=='x' and not(kind==2 and k%2):s.put('shi',strike(SH,(.9,.35,.7,.5)[k%4]),at(b,k),(.5,.2,.34,.26)[k%4]*(.8+.35*rng.random())*(.7 if kind in(2,5) else 1),.35)
        elif z in'IMSO' and kind!=2:[s.put('shi',SH,at(b,k),(.3 if k%8==0 else .16)*(.8+.3*rng.random()),.35) for k in range(0,16,2)]
        if kind in(0,4) and loud:[s.put('kne',KN,at(b,k),v,-.45) for k,v in((0,.3),(4,.2),(6,.14),(8,.3),(12,.2),(14,.14))]
        if kind==3 and loud:[s.put('clp',CLP,at(b,k),.42,.1) for k in((4,12) if b%2 else (4,10,12))];[s.put('wod',W2,at(b,k),.5,.4) for k in(2,6,10,14)]
        if kind==2 and z!='I':[s.put('wod',W2,at(b,k),.3,.4) for k in((4,12) if b%2 else (4,11,12))]
        # the ground: shamisen or koto figure, band
        if kind in(0,3,4) and z!='T' and (b>=4) and not(kind==4 and z=='B'):
            for k,m in zip(rif,rn):s.put('acc',pluck('sha',root+m+(5 if b%8 in(4,5) and z=='B' else 0),.3,0,.05),at(b,k),(.62 if k%4==0 else .46)*(.8+.3*rng.random())*(.75 if z in'IM' else 1),-.25);k%4==0 and s.put('wod',smp('cajon3',1.6),at(b,k),.1,-.25)
        if kind in(2,5) and not(z=='T'):
            for k in range(0,16,1 if z in'BF' and kind==2 else 2):
                m=ost[(b*16+k)//(1 if z in'BF' and kind==2 else 2)%len(ost)];s.put('acc',pluck('kot',root+m+(o if kind==5 else 0)+(12 if k%8==6 else 0),.7),at(b,k),(.5 if k%4==0 else .33)*(.8+.3*rng.random())*(.7 if kind==5 else 1)*(1.5 if z=='I' else 1),-.3+.2*(k%3))
            if last or j==3 and kind==2:
                Q=[12*q+x for q in(1,0,-1) for x in sc[::-1]][:10];[s.put('acc',pluck('kot',root+12+x,.9),at(b,12)+int(i*.42*st),.3+.02*i,.3-.06*i) for i,x in enumerate(Q)]
        if kind in(2,4,0,3) and z in'ABFS' and b%2==0:s.put('bas',P.inst('upb' if kind!=0 else 'ebf',root-12-(12 if root-12>43 else 0)+(5 if j==4 and z=='B' else 0),12*st/R,.3),at(b,0),.8);s.put('bas',P.inst('upb' if kind!=0 else 'ebf',root-12-(12 if root-12>43 else 0)+7,4*st/R,.1),at(b,10 if kind!=3 else 12),.55);kind in(0,3) and [s.put('bas',P.inst('upb',root-12-(12 if root-12>43 else 0)+m,3*st/R,.08),at(b+1,k),v) for k,m,v in((0,0,.8),(6,7,.55),(8,0,.7),(14,-2 if 10 in sc else 7,.5))]
        if kind==1 and z in'IM':
            for k in range(0,16):s.put('acc',pluck('sha',root+ost[k%len(ost)],.22,0,.04),at(b,k),(.75 if k%4==0 else .5)*(.8+.3*rng.random()),-.2)
        if kind==1 and z not in'IMT':
            n=root-12+o;n-=12*(n>45);D_=P.one('sn1')
            for k in((0,3,6,8,10,12,14) if z in'BF' else (0,6,8,14)):s.put('bas',P.inst('ebf',n,1.8*st/R,.03),at(b,k),.9 if k in(0,8) else .7)
            for k in((0,3,6,10) if z!='F' else (0,2,3,6,8,10,11,14)):
                for m,p in((0,-.55),(7,-.45),(12,.5)):s.put('gtr',P.inst('ovg' if z in'BF' else 'gmu',n+12+m,(2.6 if z in'BF' else .8)*st/R,.03),at(b,k),.5,p)
            drummer(b,1,1. if z!='F' else 1.15)
            if j==0:s.put('snr',P.one('crash'),at(b,0),.4,.3)
        if kind==5 and z not in'IT':
            n=root-12+o;n-=12*(n>43);ch=(0,4,7,11,14) if o%12 in(0,5) else (0,3,7,10,14)
            for k,l in(((0,3),(6,2),(10,4)) if b%2 else ((0,5),(7,2),(11,3))):[s.put('gtr',P.inst('fmp',root+o+m,l*st/R,.1),at(b,k),.34,p) for m,p in zip(ch,(-.4,-.2,0,.2,.4))]
            for k,m in((0,0),(3,0),(6,12),(8,7),(10,0),(11,10 if 3 in ch else 7),(14,12)):s.put('bas',P.inst('upb',n+m,1.8*st/R,.05),at(b,k),.95 if k%8==0 else .7)
            if z!='M':
                drummer(b,0,.9)
        # the tune: first alone, then together an octave apart, in the rest the other instrument has it
        tr=0
        if z=='A':theme(b,LD,T,tr,.9,.05)
        if z=='B':theme(b,AN if kind!=4 else LD,T2 if kind in(2,4) else [T[2],T[1],T[2],T[3]],tr,.85,-.1);(j>=4 and theme(b,LD,T,12 if LD in('rec',) else 0,.5,.25,'an2'))
        if z=='S':theme(b,AN,T,0,.9,0)
        if z=='M':theme(b,'shk' if kind!=2 else 'kot',T2,0,.95,0)
        if z=='F':theme(b,LD,T,0,.95,.1);theme(b,AN,T,-12 if AN!='rec' else 0,.6,-.3,'an2')
        if z=='O' and j<6:theme(b,LD,T,0,.8*(1-j/9),.05)
        if z=='I' and j>=4 and kind in(2,4):theme(b,LD,T2,0,.8,.05)
        if z=='O' and last:big(b,0,1.);break
    for k in('kick','vox'):s.put(k,np.zeros((2,10)),0)
    wet=lambda k,a,g:P.room(s.b[k],a)*g if k in s.b else 0
    s.put('air',wet('led',2.,.22)+wet('an2',1.6,.26)+wet('acc',1.2,.22)+wet('odo',2.2,.34)+wet('tai',1.8,.42)+wet('wod',1.6,.36)+wet('kne',1.5,.2)+wet('shi',.5,.15)+wet('snr',.7,.15),0)
    s.want=[-9.5,-5.6,-7,-7.8,-8.8,-11,-14,-17.5,-22] if kind not in(1,5) else [-5.5,-4.2,-7.8,-10.5,-12.5,-14,-16,-18.5,-22]
    return P.master(s,dict(odo=1.,tai=.66,shi=.52,wod=.56,kne=1.,clp=.6,acc=.64,bas=.62,gtr=.36,snr=.55,led=.38 if LD!='sha' else .46,an2=.46,air=.5),dict(bas=.45,gtr=.25,acc=.15,air=.2),keys,-11.2)
if __name__=='__main__':
    a=sys.argv;x=make(int(a[2]));sf.write(a[1],x,R);json.dump(INFO,open(a[1]+'.json','w'),default=str);print(a[1],round(len(x)/R,1),'s',INFO,flush=True)
