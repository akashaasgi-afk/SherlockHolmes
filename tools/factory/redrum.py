#!/usr/bin/env python3
"""New drums under a finished song. For a song from make.py that sings well but was rejected because its drums do not carry the style:
the singer, the instruments and the bass line of the song stay whole and in their own time, only the drums are replaced by ours (from produce.py), on the exact grid.
  python3 -m demucs -n htdemucs -d cpu -o STEMS song.wav
  python3 tools/factory/redrum.py dnb STEMS/htdemucs/song out.wav 174 [seed]        then check.py as for every club song
So far: dnb. Where the song itself rests, our drums rest too; before every return they stop for two beats."""
import sys,os,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,make
from scipy.signal import resample_poly
R=P.R
def stems(d):
    o={}
    for k in('vocals','other','bass','drums'):
        x,r=sf.read(f'{d}/{k}.wav');o[k]=resample_poly(x.T,R,r,axis=1) if r!=R else x.T
    return o
def grid(S,bpm):
    """tempo, first beat and which beat is the one: the bass and the chords move on it"""
    import tempfile
    w=tempfile.mktemp('.wav');sf.write(w,sum(S.values()).T,R);t,p,q=make.beat(w,bpm);os.remove(w);b=60/t*R;n=int((S['drums'].shape[1]-p*R)/b)-1
    dr=P.f(S['drums'].mean(0),'band',(180,4000),2);bs=P.f(S['bass'].mean(0),'band',(30,200),2);o=(S['other']+S['bass']).mean(0);w=np.hanning(int(b));fr=np.fft.rfftfreq(len(w),1/R);ok=(fr>60)&(fr<1500);C=[];E=[];G=[]
    for i in range(n):
        a=int(p*R+i*b);E.append((dr[a:a+4000]**2).sum());G.append((bs[a:a+4000]**2).sum());x=o[a:a+len(w)];F=np.abs(np.fft.rfft(x*w[:len(x)],len(w)))[ok];c=np.zeros(12);np.add.at(c,np.round(69+12*np.log2(fr[ok]/440)).astype(int)%12,F);C.append(c/(np.linalg.norm(c)+1e-9))
    C=np.array(C);q4=lambda e:np.array([np.mean(e[k::4])/(np.mean(e)+1e-12) for k in range(4)]);sn,ba,ch=q4(np.array(E)),q4(np.array(G)),q4(np.r_[0,1-(C[1:]*C[:-1]).sum(1)])
    # snares on two and four, or, when the song feels half as fast, one snare on three
    sc=[ba[k]+ch[k]+max(sn[(k+2)%4],(sn[(k+1)%4]+sn[(k+3)%4])/2)-sn[k] for k in range(4)];one=int(np.argmax(sc));print('tempo',round(t,2),'first beat',round(p,3),'steady',round(q,3),'the one is beat',one,'scores',np.round(sc,2));return t,p*R+one*b
def dnb(d,bpm,seed=1):
    P.rng=np.random.default_rng(seed);S=stems(d);t,a0=grid(S,bpm);n=S['vocals'].shape[1];st=15*R/t;s=P.Song(t,int((n-a0)/(16*st)));s.st=st;s.n=n;at=lambda b,k:int(a0+(b*16+k)*st);N=s.bars
    lv=lambda x:np.array([np.sqrt((x[:,max(0,at(b,0)):at(b+1,0)]**2).mean()) for b in range(N)]);D=lv(S['drums'])+lv(S['bass']);on=D>.45*np.percentile(D,75)
    # the form in blocks of 8 bars: a block plays when the song plays; at least one real rest in the middle, a quiet end
    B=[on[i:i+8].mean()>.5 for i in range(0,N,8)];B[0]=B[1]=True;third=range(len(B)//3,len(B)-3)
    if all(B[i] for i in third):m=len(B)//2;q=min(range(max(2,m-2),min(len(B)-1,m+3)),key=lambda i:D[i*8:i*8+8].mean());B[q]=False
    play=lambda b:0<=b<N and B[b//8];print('blocks of 8 bars','' .join('#' if x else '.' for x in B))
    K=P.kick(54,.085,260,.9,3.);SN=P.snare(205,.14);H=P.hat(.02);keys=[];F=P.DRUM;ph=[P.phrase(F['funk'][i]) for i in(0,2,8)]+[P.phrase(F['soul'][0])];fl=[P.phrase(x) for x in F['fill']]
    for b in range(N):
        i8=b//8;back=not play(b) and play(b+1)
        if back:
            for k in range(0,8):s.put('snare',SN,at(b,k),.15+.06*k)
            continue
        if not play(b):
            if b>=16 and not any(B[max(0,i8-2):i8+1]) and any(B[i8+1:]):   # a long rest: the live drummer comes back softly before the peak, so that the floor never empties
                for q,c,g in ph[i8%4]:
                    if (b%4)*16<=q<(b%4)*16+16 and c in'shxop':s.put('break',P.one({'s':'sn1','h':'hc1','x':'stick','o':'ho','p':'hc2'}[c],1.12),at(b,q-(b%4)*16),.3*g*(b%8+2)/9,.1)
                for k in range(0,16,2):s.put('hat',H,at(b,k),.25*(b%8+2)/9,-.15)
            continue
        fill=b%8==7;full=b>=4
        if not fill:
            for k in((0,10) if b%4!=3 else (0,7,10)):i=at(b,k);s.put('kick',K,i);keys.append(i)
            for k in(4,12):s.put('snare',SN,at(b,k),1.)
        for q,c,g in(fl[(i8+seed)%len(fl)] if fill else ph[(i8+seed)%4]):
            if not fill and not (b%4)*16<=q<(b%4)*16+16:continue
            i=at(b,q if fill else q-(b%4)*16);x={'k':('cajon1',.8 if fill else 0),'s':('sng' if g<.5 else 'sn1',.9),'x':('stick',.6),'h':('hc1',.6),'p':('hc2',.4),'o':('ho',.45),'r':('ride',.3),'b':('ride',.3),'t':('tmh',.9),'u':('tmm',.9),'v':('tml',.9)}.get(c)
            if x and x[1]:s.put('break',P.one(x[0],1.12),i,x[1]*(.3+.7*g),{'h':-.25,'o':.25,'t':.3,'v':-.3}.get(c,0))
            if fill and c=='k':s.put('kick',K,i,.85);keys.append(i)
            if fill and c=='s':s.put('snare',SN,i,.4+.5*g)
        if full:
            for k in range(0,16,2):s.put('hat',H,at(b,k),(.5 if k%4 else .3)*(.85+.3*P.rng.random()),-.15)
            if i8%2:[s.put('hat',P.one('ride'),at(b,k),.35,.3) for k in range(0,16,4)]
        for k in(9,15):s.put('snare',P.one('sng'),at(b,k),.2)
    nz=lambda x,p=99.5:x/(np.percentile(abs(x),p)+1e-9)
    g=np.ones(n)
    for b in range(N):
        if not play(b):g[max(0,at(b,0)):at(b+1,0)]=0
    g=np.convolve(np.pad(g,1200,mode='edge'),np.ones(2401)/2401,'valid')[:n]
    # the bass of the song: its deep note clean and in the middle, its body warmed; it rests together with the drums
    bs=nz(S['bass']).mean(0);sub=P.f(bs,'low',95);body=P.drive(P.f(P.f(bs,'high',70,2),'low',900,2),1.3);s.put('sub',sub*g,0);s.put('bass',body*(.25+.75*g),0);s.put('keys',nz(S['other']),0);s.put('vox',.45*P.voice(S['vocals'])+.55*nz(S['vocals']),0)
    s.b['break']=s.b['break']*.8+.45*P.crush(s.b['break'],2.);s.put('air',P.room(s.b['snare'],.45)*.16+P.room(s.b['vox'],1.2)*.12,0)
    # where the drums rest, the singer and the instruments come forward: a rest is never an empty hole
    M=sum(P.f(s.b[k],'high',60,2) for k in('vox','keys','bass'));pk=np.percentile([np.sqrt((M[:,max(0,at(b,0)):at(b+1,0)]**2).mean()) for b in range(N) if play(b)],50);up=np.ones(n)
    for b in range(N):
        if not play(b):
            z=slice(max(0,at(b,0)),at(b+1,0));up[z]=np.clip(.8*pk/(np.sqrt((M[:,z]**2).mean())+1e-6),.4,2.6)
    up=P.lfilter([1/24000],[1,-(1-1/24000)],up-1)+1
    for k in('vox','keys'):s.b[k]=s.b[k]*up
    x=P.master(s,dict(kick=1.,snare=.72,hat=.26,**{'break':.36},sub=.8,bass=.58,keys=.5,vox=.6,air=.5),dict(sub=.85,bass=.45,keys=.25,air=.3,hat=.1),keys,-11.);return x
if __name__=='__main__':
    x=dict(dnb=dnb)[sys.argv[1]](sys.argv[2],float(sys.argv[4]),int(sys.argv[5]) if len(sys.argv)>5 else 1);sf.write(sys.argv[3],x,R);print(sys.argv[3],round(len(x)/R,1),'s')
