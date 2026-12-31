#!/usr/bin/env python3
"""A techno set in the spirit the Architect loved on 31 December 2026, 18:20 ("alive, pumped, bang"): floor.py with other shapes, stabs, drums and answers, so no two tracks are built alike.
  python3 tools/factory/technoset.py NAME out.wav      NAME = a row of T. The voice of the Architect only in the rows with `voice` (rarely, his word), always his own recorded phrases, made heavy."""
import sys,os,subprocess,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import produce as P,club,floor
R=P.R;MIN=(0,3,7,10,14);DARK=(0,1,7,10);SUS=(0,5,7,10);OPEN=(0,7,12,15)
# shape = first drop, rest, second part, rest, last drop, end (bars of 112); every one of them on a line of 8
F=[(8,32,40,72,80,104),(8,40,48,64,72,104),(16,40,48,72,80,104),(8,24,32,64,72,104),(8,48,56,80,88,104)]
T=dict(
 mountain =dict(title='The Mountain Moves',say='Even the mountain dances when we stand together',bpm=137,root=29,stab=[0,3,6,9,14],ch=(0,3,7,10),st2=[2,7,10,13],color='taiko',ride=1,box=0,form=0,add='',seed=1),
 northwind=dict(title='North Wind Choir',say='The cold wind sings and the feet stay warm',bpm=134,root=28,stab=[2,5,8,11,14],ch=(0,7,12,15),st2=[6,14],color='choir',ride=1,box=0,form=0,add='',seed=2),
 foundry  =dict(title='Foundry of Sparks',say='What is hard is made in fire and in rhythm',bpm=139,root=31,stab=[3,6,11],ch=(0,1,7),st2=[0,3,6,9,12,15],color='anvil',ride=0,box=1,form=1,add='brake',seed=3),
 pulse    =dict(title='Pulse Under the City',say='Below the streets one heart beats for all',bpm=136,root=30,stab=[0,6,10],ch=MIN[:4],st2=[3,6,11,14],color='drone',ride=1,box=0,form=2,add='conga',seed=4),
 thunder  =dict(title='Thunder Has a Smile',say='The storm came to dance, not to frighten',bpm=138,root=29,stab=[2,3,7,10,11],ch=SUS,st2=[0,5,8,13],color='taiko',ride=0,box=1,form=3,add='tom',seed=5),
 temple   =dict(title='Temple of Gaia',say='The Architect himself: music, spirituality, temple',bpm=137,root=31,stab=[0,3,8,11],ch=(0,3,7,14),st2=[2,6,10,14],color='choir',ride=1,box=0,form=1,add='clave',seed=6,voice=(4,3)),
 comet    =dict(title='Comet on the Night Bus',say='A bright thing passes and everyone looks up',bpm=140,root=28,stab=[3,7,10,15],ch=OPEN,st2=[1,4,7,10,13],color='bell',ride=1,box=0,form=4,add='kal',seed=7),
 engine   =dict(title='Engine of Joy',say='A machine that runs only on laughter',bpm=139,root=30,stab=[0,2,6,8,11],ch=DARK,st2=[4,7,12,15],color='clap',ride=0,box=1,form=2,add='cow',seed=8),
 caravan  =dict(title='Caravan of Drums',say='A hundred hands walk through the night with one step',bpm=135,root=29,stab=[6,9,14],ch=(0,1,5,8),st2=[2,5,10,13],color='taiko',ride=1,box=0,form=4,add='dar',seed=9),
 waves    =dict(title='In Sound Waves',say='The Architect calls: GaiaSpeak in Sound Waves',bpm=138,root=28,stab=[0,3,6,10,12],ch=(0,3,7,10),st2=[3,5,8,14],color='drone',ride=1,box=1,form=3,add='agogo',seed=10,voice=(2,2)),
 glacier  =dict(title='Glacier Runs Laughing',say='The ice becomes a river and the river runs',bpm=136,root=31,stab=[2,8,10],ch=(0,7,10,15),st2=[0,3,7,11,14],color='bell',ride=0,box=0,form=0,add='mar',seed=11),
 bonfire  =dict(title='Bonfire at the Harbour',say='Boats come home to the light and to the drums',bpm=137,root=30,stab=[1,4,9,12],ch=SUS,st2=[2,6,11,14],color='anvil',ride=1,box=0,form=1,add='bongo',seed=12),
 roots    =dict(title='Roots Drink Lightning',say='The tree takes the storm and gives back leaves',bpm=139,root=29,stab=[0,5,7,10,15],ch=(0,3,8,12),st2=[3,6,9,12],color='choir',ride=0,box=1,form=2,add='did',seed=13),
 morning  =dict(title='The Floor Greets the Sun',say='We danced until the light came in, and it danced too',bpm=138,root=31,stab=[0,3,6,8,11,14],ch=(0,4,7,11),st2=[2,5,10,13],color='bell',ride=1,box=0,form=4,add='tbn',seed=14))
def heavy(i):
    """his own phrase, deep: pitch and throat down, clean and close. Only the words he said"""
    af='highpass=70,afftdn=nr=14:nf=-38,acompressor=threshold=-22dB:ratio=3.5:attack=6:release=120:makeup=2,rubberband=pitch=%f:formant=shifted:pitchq=quality,equalizer=f=120:t=q:w=1:g=3,equalizer=f=2800:t=q:w=1:g=6'%2**(-4.5/12)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/../../radio/v/architect{i}.mp3','-af',af,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);k=np.flatnonzero(abs(x)>.05*abs(x).max());x=x[max(0,k[0]-500):k[-1]+4000];return x/abs(x).max()
PAT=dict(a=(3,6,11,14),b=(2,5,7,10,13),c=(1,4,9,12,15),d=(0,3,6,10,12))
def answers(q):
    """what comes in over the machine: hands or one small tune, another picture every eight bars, silent where the stab speaks alone"""
    def go(s,C,top,bars,g=.6,run=(0,)):
        rng=np.random.default_rng(q['seed']*7);at=s.at;a=q['add'];st=s.st;A,D,out=floor.A,floor.D,floor.out
        for b in range(A,out):
            if floor.hole(b):continue
            if floor.rest(b):                                   # a rest never sleeps: hands roll, a low heart goes on, and the snare climbs into the drop
                left=(floor.B if b<floor.B else floor.D)-b
                for k in range(16):
                    g=(.5,.22,.36,.28)[k%4]*(1.15-.06*left);s.put('rst',club.smp('tai',1.+.06*((k*5+b)%4)),at(b,k),g*1.5,(-.45,.45)[k%2])
                    if left<=4 and (k%2==0 or left<=2):s.put('rst',club.smp('808/sd2550',1.+.02*(4-left)),at(b,k),.25+.12*(4-left)+.01*k,0)
                for k in(0,6,10):s.put('rst',club.smp('808/bd2510'),at(b,k),.95 if k==0 else .6,0)
            if not a:continue
            e=b//8;on=e%2==0 or floor.rest(b);p=PAT['abcd'[(e+q['seed'])%4]]
            if not on:continue
            for j,k in enumerate(p):
                v=.55+.45*rng.random();side=(-.5,.5)[j%2]
                if a in('kal','mar'):
                    m=q['ch'][(j+b)%len(q['ch'])]+(12 if (b%4==3 and j%2) else 0);s.put('ans',P.inst(a,top+12+m,.22,.12),at(b,k),v*.8,side)
                elif a=='tbn':
                    if b%4 in(1,3):[s.put('ans',P.inst('tbn',top+m,.16 if k!=p[-1] else .5,.05),at(b,k),v*.5,sd) for m,sd in((q['ch'][0],-.3),(q['ch'][2],.3))]
                elif a=='did':
                    if j<3:s.put('ans',P.inst('did',q['root']+12,.35,.05),at(b,k),v*.9,side*.4)
                else:
                    n={'brake':('brake','anvil'),'conga':('conga','bongol'),'tom':('808/lt25','808/lt25'),'clave':('clave','agol'),'cow':('cow','clave'),'dar':('dar1','dar3'),'agogo':('agoh','agol'),'bongo':('bongoh','bongol')}[a]
                    s.put('ans',club.smp(n[j%2],1.+.04*((b+j)%3)),at(b,k),v*(.9 if k%4==2 else .7),side)
        if q.get('voice'):
            x1,x2=[heavy(i) for i in q['voice']];w=int(3*st)
            for b,x in((A+8,x1),(floor.b1+1,x2),(D-3,x1),(D+8,x1)):s.put('vox',x,at(b,0),2.4,0)
            c=x1[:int(1.9*st)]*np.linspace(1,.15,int(1.9*st))
            for j,k in enumerate(range(0,16,2)):s.put('vox',c,at(floor.B-2,k),.9+.12*j,(-.3,.3)[j%2])
        if 'ans' in s.b:s.put('ans',P.room(s.b['ans'],.8)*.22+P.echo(s.b['ans'],3*st,.32,3)*.22,0)
    return go
def make(name):
    q=T[name];floor.A,floor.b1,floor.B,floor.b2,floor.D,floor.out=F[q['form']];floor.words=answers(q);old=floor.finish
    def fin(s,bus,duck,keys,loud,want=None):
        bus=dict(bus,rst=1.35);duck=dict(duck,rst=0)
        if 'ans' in s.b:bus=dict(bus,ans=.4);duck=dict(duck,ans=.3)
        if q.get('voice'):bus=dict(bus,vox=.5,stab=bus['stab']*.9)
        s.falls=[(s.at(floor.b1,0),s.at(floor.b1+2,0),.8),(s.at(floor.b2,0),s.at(floor.b2+2,0),.8)]      # he hates holes: a rest is lighter, never silent
        if want:s.want=want
        if 'vox' not in s.b:s.put('vox',np.zeros((2,10)),0)
        return P.master(s,bus,duck,keys,loud)
    floor.finish=fin
    try:return floor.techno(q,q['seed'],[])
    finally:floor.finish=old
if __name__=='__main__':
    x=make(sys.argv[1]);sf.write(sys.argv[2],x,R);print(sys.argv[1],round(len(x)/R,1),'s',flush=True)
