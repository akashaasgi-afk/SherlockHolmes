# bake2.py clip out.mp4 "0,16,2,..." : still room + crowd that jumps on the beat + Gaia. One beat = 15 frames, 30 fps; every extreme lands on a beat.
import cv2,numpy as np,sys,subprocess
nm,out,seq=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(',')]
W,H=832,1088;OW,OH=720,944
A=np.load(nm+'.npy');room=cv2.imread('room.png');photo=cv2.resize(cv2.imread('in_photo.png'),(W,H),interpolation=cv2.INTER_AREA)
need=int(max(seq))+2;A=A[:need].copy()
for a in A:  # keep only her: drop loose sparks around the hair
  m=(a[...,3]>60).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(m)
  if n>2:k=1+np.argmax(s[1:,4]);a[...,3]=(a[...,3]*cv2.GaussianBlur(cv2.dilate((l==k).astype(np.float32),np.ones((15,15))),(0,0),4)).astype(np.uint8)
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
st=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
band=(st(.31*H,.41*H,Y)*(1-st(.69*H,.76*H,Y))).astype(np.float32)
r=np.random.default_rng(4);noise=lambda n:cv2.GaussianBlur(cv2.resize(r.random((1,n)).astype(np.float32),(W,1),interpolation=cv2.INTER_CUBIC),(0,0),9)[0]
amp,ph,lean=9+13*noise(13),(noise(11)-.5)*.16,noise(9)*6.3
def crowd(b):
  dy=amp*np.abs(np.sin(np.pi*(b+ph)));dx=6*np.sin(np.pi*b/2+lean)
  return cv2.remap(room,(X-dx[None]*band).astype(np.float32),(Y+dy[None]*band-3*band).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);C={}
def at(p):
  p=float(min(p,len(A)-1));i=int(p);t=p-i
  if t<.03 or i+1>=len(A):return A[i]
  if t>.97:return A[i+1]
  if i not in C:
    g=[cv2.cvtColor(cv2.resize(A[j][...,:3],(W//2,H//2)),cv2.COLOR_BGR2GRAY) for j in (i,i+1)];C[i]=[cv2.resize(d,(W,H))*2 for d in (dis.calc(g[0],g[1],None),dis.calc(g[1],g[0],None))]
  u,v=C[i];w=lambda im,f,s:cv2.remap(im,(X-s*f[...,0]).astype(np.float32),(Y-s*f[...,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  return cv2.addWeighted(w(A[i],u,t),1-t,w(A[i+1],v,1-t),t,0)
Y0=.85*H;desk=st(.835*H,.865*H,Y)[...,None].astype(np.float32);ref=cv2.GaussianBlur(A[0][...,:3],(0,0),3).astype(np.float32)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-an','-c:v','libx264','-profile:v','main','-pix_fmt','yuv420p','-crf','25','-preset','slow','-g','15','-movflags','+faststart',out],stdin=subprocess.PIPE)
N=15
# glowing hearts that leave her hands: argv[4] = x,y,first beat,last beat (part of the picture, 0 to 1)
HE=[float(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else None
th=np.linspace(0,2*np.pi,60);HX,HY=np.sin(th)**3,-(13*np.cos(th)-5*np.cos(2*th)-2*np.cos(3*th)-np.cos(4*th))/16
def hearts(z,b):
  x,y,b0,b1=HE[:4];big=HE[4] if len(HE)>4 else 0;L=np.zeros((H,W),np.float32)
  for i in range(int((b1-b0)*2)):
    a=(b-b0-i*.5)/2.2
    if not 0<a<1:continue
    sz=(16+(34+110*big*a)*a)*(1 if i%2 else 1.35);cx=x*W+(1 if i%2 else -1)*W*(.05+.4*a**.6+.03*np.sin(a*9+i));cy=y*H+H*.02-a*H*.34
    c=np.zeros_like(L);cv2.fillPoly(c,[np.int32(np.stack([cx+HX*sz,cy+HY*sz],1)*16)],1.,cv2.LINE_AA,4);L=np.maximum(L,c*min(1,a*8)*(1-a)**.6)
  g=cv2.GaussianBlur(L,(0,0),14)*1.1;m=(np.clip(L*.88,0,1))[...,None];z=z*(1-m)+np.float32([165,70,255])*m
  return 255-(255-z)*(1-np.clip(g,0,1)[...,None]*np.float32([.6,.25,1]))
for j,(a,b) in enumerate(zip(seq,seq[1:])):
  for k in range(N):
    t=k/N;e=.5-.5*np.cos(np.pi*t**.85);q=at(a+(b-a)*e)
    # a small dip of the body on every beat, held at the mixer
    dip=.011*np.exp(-t*5)+.011*np.exp(-(1-t)*14);yy=np.where(Y<Y0,Y0-(Y0-Y)/(1-dip),Y).astype(np.float32);q=cv2.remap(q,X,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    f=q[...,:3].astype(np.float32);m=q[...,3:].astype(np.float32)/255;top=f*m+crowd(j+t).astype(np.float32)*(1-m)
    d=np.abs(cv2.GaussianBlur(q[...,:3],(0,0),3).astype(np.float32)-ref).max(2);w=cv2.GaussianBlur(cv2.dilate(st(16,34,d).astype(np.float32),np.ones((9,9))),(0,0),4)[...,None]
    low=photo*(1-w)+f*w;z=top*(1-desk)+low*desk
    if HE:z=hearts(np.clip(z,0,255),j+t)
    p.stdin.write(cv2.resize(np.clip(z,0,255).astype(np.uint8),(OW,OH),interpolation=cv2.INTER_AREA).tobytes())
p.stdin.close();p.wait()
