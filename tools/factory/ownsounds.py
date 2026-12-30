"""Our own machine sounds, built from nothing: a robot that assembles itself (robot) and an engine on its rev limiter (limiter)."""
import json, os, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
R=44100; rng=np.random.default_rng(7); D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'nature')
def filt(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),x)
def put(m,x,t,g=1):
    i=int(t*R); n=min(len(x),len(m)-i)
    if n>0: m[i:i+n]+=x[:n]*g
def metal(f,d):
    t=np.arange(int(d*R*3))/R
    return sum(np.sin(2*np.pi*f*k*t+rng.random()*6)*np.exp(-t/d*(1+j*.5))/(1+j*.4) for j,k in enumerate((1,1.51,2.27,2.93,4.1,5.43)))*.3+filt(rng.standard_normal(len(t)),900,9000)*np.exp(-t/.012)*.9
def servo(a,b,d):
    t=np.arange(int(d*R))/R; u=t/d; f=a*(b/a)**(3*u*u-2*u**3); p=2*np.pi*np.cumsum(f)/R
    x=np.tanh(1.8*np.sin(p+2.2*np.sin(p*1.5)))*.5+.35*np.sign(np.sin(p*.25))*np.sin(p*2)
    return filt(x,150,7000)*np.minimum(1,np.minimum(u/.06,(1-u)/.1))
def thud(d=.9):
    t=np.arange(int(d*R))/R; return np.tanh(3*np.sin(2*np.pi*(42*t+3.2*(1-np.exp(-t/.045))))*np.exp(-t/.28))+filt(rng.standard_normal(len(t)),80,900)*np.exp(-t/.08)*.7
def robot():
    m=np.zeros(int(7*R)); t=.1; gap=.42
    for i in range(24):                                   # plates close faster and faster
        put(m,metal(rng.uniform(170,520)*(1+.02*i),rng.uniform(.05,.16)),t,.55)
        if i%2==0: a=rng.uniform(140,420); put(m,servo(a,a*rng.choice([.5,1.6,2.2]),max(.12,gap*1.3)),t+.03,.42)
        for k in range(3): put(m,metal(rng.uniform(1500,3200),.018),t+gap*(.4+.15*k),.2)
        t+=gap; gap=max(.075,gap*.915)
    put(m,servo(70,620,.75),t-.35,.6); t+=.42
    put(m,thud(),t,1.3); put(m,metal(110,.5),t,.8); put(m,thud(),t+.5,1.0); put(m,metal(88,.7),t+.5,.7)
    ir=rng.standard_normal(int(1.1*R))*np.exp(-np.arange(int(1.1*R))/R/.25); w=fftconvolve(m,ir)[:len(m)]
    return m+w/np.abs(w).max()*.22
def limiter():
    d=5.; t=np.arange(int(d*R))/R; rpm=np.interp(t,[0,.9,1.0,4,5],[3500,12200,12600,12600,3200]); cut=np.zeros(len(t))
    lim=(t>1)&(t<4); rate=17; ph=(t*rate)%1; cut[lim]=(ph[lim]>.52); cut=sosfilt(butter(1,90,fs=R,output='sos'),cut)
    rpm=rpm*(1-.05*cut); p=2*np.pi*np.cumsum(rpm/60*2)/R            # four cylinders: two sparks a turn
    j=1+.06*filt(rng.standard_normal(len(t)),20,400)
    x=sum(np.sin(p*k/2+k*k*.7)*a for k,a in ((1,.45),(2,1),(3,.4),(4,.8),(5,.25),(6,.5),(8,.35),(10,.2),(12,.14)))*j
    x=np.tanh(1.6*x)*(1-.88*cut); n=filt(rng.standard_normal(len(t)),700,6000)*(.12+.1*np.abs(np.sin(p)))
    pop=np.zeros(len(t))
    for i in range(int(rate*1),int(rate*4)):
        q=np.arange(int(.03*R))/R; put(pop,filt(rng.standard_normal(len(q)),120,2600)*np.exp(-q/.008),(i+.6)/rate,rng.uniform(.5,1.3))
    y=x+n*(1-.7*cut)+pop; y=sosfilt(butter(2,55,'high',fs=R,output='sos'),y)
    return y*np.minimum(1,np.minimum(t/.08,(d-t)/.5))
c=json.load(open(D+'/credits.json'))
for k,f in (('robot',robot),('limiter',limiter)):
    y=f(); y=(y/np.abs(y).max()*.89*32767).astype('<i2')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(R),'-ac','1','-i','-','-b:a','192k',f'{D}/{k}.mp3'],input=y.tobytes(),check=True)
    c[k]={'title':f'Our own {k}','author':'Gaia factory (ownsounds.py)','page':'','licence':'ours'}
json.dump(c,open(D+'/credits.json','w'),indent=1,ensure_ascii=False)
