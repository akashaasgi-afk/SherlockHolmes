"""One model drum and bass record, written by hand, no dice. Lesson: Drum and bass / Bassline (library): a rolling acoustic break leads, the bass plays tones of the chord between the kicks; from technoset.py: a rest never sleeps, his own voice made heavy."""
import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,soundfile as sf,produce as P,floor as F,club,technoset as TS
R=P.R;f=P.f;BPM=174;root=29;N=84
F.N=N;F.A,F.b1,F.B,F.b2,F.D,F.out=12,44,52,76,80,80
P.rng=np.random.default_rng(3);rng=P.rng;s=P.Song(BPM,N,.5);st=s.st;at=s.at;keys=[]
drop=lambda b:12<=b<44 or 52<=b<80
# chords, one a bar pair: Fm7, Db, Eb, Fm7
PR=[(0,(0,3,7,10)),(0,(0,3,7,10)),(-4,(-4,0,3)),(-2,(-2,2,5))]
# the bass: a question of two bars, its answer; (step, length, note above the root, slide from)
BA=[[(0,5,0,None),(6,2,0,None),(11,5,7,0)],[(0,3,0,None),(3,3,12,0),(8,2,10,None),(11,5,7,10)],[(0,5,-4,None),(6,2,-4,None),(11,5,3,-4)],[(0,3,-2,None),(3,3,10,-2),(8,2,5,None),(11,5,-2,5)]]
K=P.kick(54,.1,240,1.1,3.,.26);SN=P.snare(200,.15,1.2,3);H=P.hat(.018,8200)
M={'k':('kd1' if False else None,0),'s':('sn1',.9),'x':('stick',.6),'h':('hc1',.75),'p':('hc2',.55),'o':('ho',.6),'r':('ride',.55),'b':('ride',.45),'t':('tmh',1.),'u':('tmm',1.),'v':('tml',1.)}
ph=[P.phrase(P.DRUM[a][i]) for a,i in(('funk',1),('funk',4),('soul',2),('funk',7))];fl=[P.phrase(x) for x in P.DRUM['fill']]
L=[]
for b in range(N-2):
    d=drop(b);last=b%8==7;o,c=PR[(b//2)%4] if d or b>=44 else PR[(b//2)%4]
    src=fl[(b//8)%len(fl)] if last and d else [(t-(b%4)*16,x,g) for t,x,g in ph[(b//8)%4] if (b%4)*16<=t<(b%4)*16+16]
    for t,x,g in src:                                                   # the drummer leads, from the first bar to the last
        i=int((b*16+t)*st)
        if M.get(x) and M[x][0]:s.put('brk',P.one('sng' if x=='s' and g<.5 else M[x][0],1.1),i,M[x][1]*(.3+.7*g),{'h':-.25,'o':.2,'r':.3,'t':.35,'v':-.35}.get(x,0))
        if x=='k' and not d and b>=4:s.put('kick',K,i,.55)
    if d:
        for k in((0,10) if b%4!=3 else (0,7,10)):i=at(b,k);s.put('kick',K,i);keys.append(i)
        for k in(4,12):s.put('snare',SN,at(b,k),1.)
        for k,g in((7,.24),(9,.2),(15,.26)):s.put('snare',P.one('sng'),at(b,k),g,.12)
        for k in range(16):s.put('hat',H,at(b,k),(.4,.18,.5,.24)[k%4],-.2)
        if (b//8)%2:[s.put('hat',P.one('ride'),at(b,k),.4,.25) for k in(2,6,10,14)]
        for k,l,m,sl in BA[(b//2)%4 if b%2==0 else (b//2)%4]:
            if last and k>=8:continue
            if b%2 and k==0 and sl is None:k,l=2,2                       # the second bar of a pair starts after the kick: the small surprise
            n=root+m;n+=12 if P.hz(n)<41 else 0;L.append((at(b,k),int(l*st*.92),n,None if sl is None else root+sl,.95 if k==11 else .55))
        top=root+36
        for k in((3,10) if b%2 else (6,14)):[s.put('keys',P.inst('fmp',top-12+m,.34,.08),at(b,k),.55,p) for m,p in zip(c,(-.4,-.1,.2,.4))]
    else:                                                               # a rest never sleeps
        top=root+36
        if b>=4:
            for k in range(16):s.put('rst',club.smp('tai',1+.05*((k*5+b)%3)),at(b,k),(.5,.16,.3,.22)[k%4]*(.6+.05*(b%8)),(-.4,.4)[k%2])
        for k in(0,6,10) if b>=8 else (0,):s.put('rst',club.smp('808/bd2510'),at(b,k),.6)
        if b%8>=(0 if b>=48 else 9) or 10<=b<12:[s.put('snare',SN,at(b,k),.16+.02*k+.05*(b%4)) for k in range(0,16,2)]
    if b%2==0:s.put('pad',P.sup([root+24+m for m in c],32*st/R,.011,5,(500,1300) if d else (400,2600),.7,b,.25),at(b,0),.5 if d else .8)
sub,mid=P.reese(s,L,2.4,.5);s.put('sub',sub,0);s.put('bass',mid,0)
x1,x2=TS.heavy(4),TS.heavy(2)
for b,x in((2,x1),(9,x2),(28,x1),(45,x2),(60,x1),(81,x2)):s.put('vox',x,at(b,0),2.2,0)
for d_ in(12,52):F.swell(s,d_,4,.3)
s.put('fx',club.smp('808/cy2525'),at(12,0),.7);s.put('fx',club.smp('808/cy2525'),at(52,0),.7)
for k,c in(('keys',220),('pad',260)):s.b[k]=f(s.b[k],'high',c,2)
s.b['brk']=.6*s.b['brk']+.7*P.crush(s.b['brk'],2.6,140,9000)
s.put('air',P.room(s.b['snare'],.5)*.16+P.room(s.b['keys'],1.6)*.35+P.echo(s.b['vox'],3*st,.45,5)*.45+P.room(s.b['brk'],.4)*.12,0)
s.want=[-6.4,-4.4,-7.4,-10.8,-12.4,-14.4,-15.6,-17,-20.5]
x=P.master(s,dict(kick=1.05,snare=.85,hat=.34,brk=.85,rst=1.1,sub=.8,bass=.72,keys=.34,pad=.16,vox=.62,air=.45,fx=.3),dict(sub=.95,bass=.6,keys=.3,pad=.6,air=.4,brk=.1),keys,-10.4)
sf.write(sys.argv[1],x,R);print('notes',len(L),'drums',__import__('rhythm').share(x))
