#!/usr/bin/env python3
# ngoma.py in.mp3 out.mp3 BPM BEAT0 TS SPEED [seed] : a finished song becomes faster (the pitch stays) and gets a living drum circle on its grid.
# TS 4 = straight sixteenths, 6 = rolling six, c = club: shaker, cabasa, tambourine and congas under a finished club song, softer.
# old note: TS 4 = straight sixteenths, 6 = rolling six. Drums: our recorded congas, bongos, cajon, frame drum, claps, shaker. Every bar is played a little differently, every 4 bars a roll, every 8 bars a call.
import sys,subprocess,numpy as np,os,glob
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;R=os.path.join(os.path.dirname(__file__),'../../radio/s/')
def rd(f,af=None):
  c=['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
inp,out,bpm,b0,ts,k=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5].replace('c','4')),float(sys.argv[6]);rng=np.random.default_rng(int(sys.argv[7]) if len(sys.argv)>7 else 3)
x=rd(inp,f'rubberband=tempo={k}:transients=crisp:detector=percussive:pitchq=quality');bpm*=k;b0/=k;n=len(x);y=np.zeros((n+SR*3,2),np.float32)
SN=os.path.join(os.path.dirname(os.path.abspath(__file__)),'sounds/');club=sys.argv[5]=='c'
def smp(name,g=1,pitch=1):
  s=rd((SN if os.path.exists(SN+name+'.mp3') else R)+name+'.mp3');s=s[np.argmax(np.abs(s).max(1)>.02):]
  if pitch!=1:i=np.arange(0,len(s)-1,pitch);s=np.stack([np.interp(i,np.arange(len(s)),s[:,c]) for c in(0,1)],1)
  return (s/np.abs(s).max()*g).astype(np.float32)
D={'lo':smp('conga',1,.62),'mid':smp('conga',.8,.86),'hi':smp('bongoh',.62,1),'hi2':smp('bongoh2',.55,1.08),'ton':smp('bongol',.7,1),'bot':smp('cajon1',1,.72),'slp':smp('cajon3',.6,1),'clp':smp('clap1',.5,1),'clp2':smp('clap2',.45,1.05),'sd':smp('shd1',.34),'su':smp('shu1',.26),'cab':smp('cab1',.4),'tam':smp('tamb1',.3),'big':smp('big',.95),'log':smp('logh',.5),'lol':smp('logl',.55),'dar':smp('dart',.5)}
PAN={'lo':0,'mid':-.25,'hi':.45,'hi2':-.5,'ton':.25,'bot':0,'slp':.1,'clp':-.35,'clp2':.4,'sd':.55,'su':.55,'cab':-.6,'tam':-.3,'big':0,'log':-.45,'lol':.35,'dar':.6}
# a song of the model breathes: the beat wanders by up to 80 ms. The circle listens to it and follows.
def follow():
  mono=x.mean(1);T=[];O=[];S=60/bpm/2;h=128;es=[]
  for lo,hi in((40,160),(2500,9000)):
    q=sosfilt(butter(3,[lo,hi],'band',fs=SR,output='sos'),mono);E=np.sqrt(np.add.reduceat(q**2,np.arange(0,n-h,h))/h);E/=E.mean();es.append(np.maximum(0,np.diff(np.convolve(E,np.ones(4)/4,'same'))))
  t=(np.arange(len(es[1]))+1)*h/SR
  for c in np.arange(4,n/SR-4,3):
    m=np.abs(t-c)<7;w=1-np.abs(t[m]-c)/7;z=0
    for o in es:u=o[m]*w;z=z+(u*np.exp(2j*np.pi*(t[m]-b0)/S)).sum()/(u.sum()+1e-9)
    T.append(c);O.append((np.angle(z)/2/np.pi*S if abs(z)>.12 else np.nan,abs(z)))
  o=np.array([v[0] for v in O]);good=~np.isnan(o);print('beat heard in',round(good.mean()*100),'% of the song; wander ms',np.round(o*1000)[::4]);o=np.interp(T,np.array(T)[good],o[good]);o=np.array([np.median(o[max(0,i-1):i+2]) for i in range(len(o))]);o=np.convolve(np.pad(o,1,'edge'),[.25,.5,.25],'valid');return np.array(T),o
FT,FO=follow() if ts==4 else (np.array([0.,1e4]),np.array([.008,.008]))
def hit(t,d,v):
  t=t+np.interp(t,FT,FO)-.008;i=int((t+rng.normal(0,.0035))*SR)
  if i<0 or i>=n:return
  s=D[d];p=PAN[d];a=v*(1+rng.normal(0,.08));y[i:i+len(s)][:,0]+=s[:len(y)-i,0]*a*(1-max(0,p));y[i:i+len(s)][:,1]+=s[:len(y)-i,1]*a*(1+min(0,p))
beat=60/bpm;bar=4*beat if ts==4 else 2*beat*1.0 if ts==6 else 4*beat;st=16 if ts==4 else 6
if ts==4:P={'bot':'x.....x...x.....','lo':'x..x..x...x..x..','mid':'..x..x.xx..x..xx','hi':'x.xxx.xxx.xxx.xx','ton':'....x..x....x.x.','clp':'....x.......x...','hi2':'.x...x.x.x...xx.'}
else:P={'bot':'x.....','lo':'x..x..','mid':'.x.xx.','hi':'x.xxxx','ton':'..x..x','clp':'...x..','hi2':'.xx.x.'}
if ts==4:P.update({'sd':'x...x...x...x...','su':'..x...x...x...x.','big':'x.........x.....','log':'..x...x..x....x.','lol':'x.....x.......x.'})
else:P.update({'sd':'x..x..','su':'.xx.xx','big':'x.....','log':'.x..x.','lol':'...x..'})
if club:P={'sd':'x...x...x...x...','su':'..xx..xx..xx..xx','cab':'..x...x...x...x.','tam':'....x.......x...','lo':'......x.......xx','mid':'..x....x..x.....','hi':'x..x..x...x..x..','ton':'...........x....','dar':'.......x.......x'}
# how loud the song is in every bar: the circle breathes with it, and grows to the peaks
nb=int((n/SR-b0)/bar);e=np.array([np.sqrt((x[int((b0+i*bar)*SR):int((b0+(i+1)*bar)*SR)]**2).mean()+1e-9) for i in range(nb)]);e/=np.percentile(e,90);e=np.clip(e,0,1)
for b in range(nb):
  q=b%8;full=e[b]>.55;lay=(['sd','su','hi'] if club else ['hi','mid','lo','sd','su']) if not full else list(P);g=.45+.55*e[b]
  if q==7 and full:lay=['sd','su','hi','ton'] if club else ['bot','hi','hi2','ton','sd','su']  # room for the call
  for d in lay:
    for i,c in enumerate(P[d]):
      if c=='x' and rng.random()>.06:hit(b0+(b+i/st)*bar,d,g*(1 if i%(4 if ts==4 else 3)==0 else .62)*(.8 if d in('hi','hi2') else 1))
      elif d in('hi2','mid') and rng.random()<.1:hit(b0+(b+i/st)*bar,d,g*.25)
  if b%4==3:  # the roll into the next bar
    m=8 if ts==4 else 6
    for i in range(m):hit(b0+(b+1-(m-i)/(st*(2 if b%8==7 else 1)))*bar,['ton','mid','lo','hi'][i%4 if b%8==7 else min(3,i*4//m)],g*(.4+.6*i/m))
Z=np.zeros_like(y);KN=sorted(int(os.path.basename(f)[3:-4]) for f in glob.glob(SN+'tzk*.mp3'));KS={q:smp('tzk%d'%q,1) for q in KN}
def tones(a,b):
  q=x[int(max(0,a)*SR):int(b*SR)].mean(1)
  if len(q)<SR//2:return []
  F=np.abs(np.fft.rfft(q*np.hanning(len(q))));f=np.fft.rfftfreq(len(q),1/SR);C=np.zeros(12);u=(f>180)&(f<1500);np.add.at(C,np.round(69+12*np.log2(f[u]/440)).astype(int)%12,F[u]**1.0/np.sqrt(f[u]));return list(np.argsort(-C)[:4])
RIFF=[0,None,2,1,None,3,2,None,1,None,3,0,2,None,1,None] if ts==4 else [0,2,1,3,1,2]
for b in range(0,nb,2):
  c=tones(b0+b*bar,b0+(b+2)*bar);own=[q for q in KN if q%12 in c]
  if len(own)<3 or (b//8)%2==1:continue  # eight bars it plays, eight bars it rests
  base=int(rng.integers(0,max(1,len(own)-4)))
  for bb in(0,1):
    for i,v in enumerate(RIFF):
      if v is None:continue
      t=b0+(b+bb+i/len(RIFF))*bar;t+=np.interp(t,FT,FO);j=int(t*SR);s_=KS[own[min(len(own)-1,base+v)]]
      if 0<=j<n:Z[j:j+len(s_)]+=s_[:len(Z)-j]*(.75+.25*(i%4==0))*(.5+.5*e[min(b,len(e)-1)])
y=y[:n];Z=Z[:n];room=np.random.default_rng(1).normal(0,1,(int(.5*SR),2))*np.exp(-np.linspace(0,9,int(.5*SR)))[:,None];w=np.stack([fftconvolve(y[:,c],room[:,c])[:n] for c in(0,1)],1);w=sosfilt(butter(2,[250,6000],'band',fs=SR,output='sos'),w,axis=0);y=y+w/np.abs(w).max()*np.abs(y).max()*.12
y=sosfilt(butter(2,45,'high',fs=SR,output='sos'),y,axis=0);r=lambda z:np.sqrt((z**2).mean());y*=r(x)/r(y)*(.3 if club else .62);Z*=r(x)/(r(Z)+1e-9)*(.13 if club else .2)
env=np.abs(y).max(1);h=int(.012*SR);env=np.convolve(env,np.ones(h)/h,'same');z=x*(1-.28*np.clip(env/np.percentile(env,98),0,1))[:,None]+y+Z
z=np.tanh(z/np.percentile(np.abs(z),99.8)*1.05)*.93
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','loudnorm=I=-11:TP=-2:LRA=9','-ar',str(SR),'-b:a','192k',out],input=z.astype(np.float32).tobytes());print(os.path.basename(out),'bpm',round(bpm,3),'beat0',round(b0,3),'sec',round(n/SR,2))
