# bake.py clip.avi out.mp4 "0,17,4,22,0,..." ; one beat = 15 frames at 30 fps, extremes land on the beats
import cv2,numpy as np,sys,subprocess
src,out,seq=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(',')]
cap=cv2.VideoCapture(src);F=[]
while True:
  ok,f=cap.read()
  if not ok:break
  F.append(f)
ref=cv2.cvtColor(F[0],cv2.COLOR_BGR2LAB).astype(np.float32);rm,rs=ref.mean((0,1)),ref.std((0,1))
G=[]
for f in F:
  l=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32);l=(l-l.mean((0,1)))*(rs/l.std((0,1)))+rm
  G.append(cv2.cvtColor(np.clip(l,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR))
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);C={}
h,w=G[0].shape[:2];X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def at(p):
  p=float(p);i=int(min(p,len(G)-1));t=p-i
  if t<.03 or i+1>=len(G):return G[i]
  if t>.97:return G[i+1]
  if i not in C:
    a,b=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in (G[i],G[i+1])];C[i]=(dis.calc(a,b,None),dis.calc(b,a,None))
  u,v=C[i];A=cv2.remap(G[i],X-t*u[...,0],Y-t*u[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);B=cv2.remap(G[i+1],X-(1-t)*v[...,0],Y-(1-t)*v[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  return cv2.addWeighted(A,1-t,B,t,0)
N=15;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','624x816','-r','30','-i','-','-an','-c:v','libx264','-profile:v','main','-pix_fmt','yuv420p','-crf','21','-preset','slow','-g','15','-movflags','+faststart',out],stdin=subprocess.PIPE)
for a,b in zip(seq,seq[1:]):
  for k in range(N):
    t=k/N;e=.5-.5*np.cos(np.pi*t);f=cv2.resize(at(float(a+(b-a)*e)),(624,816),interpolation=cv2.INTER_LANCZOS4)
    f=cv2.addWeighted(f,1.2,cv2.GaussianBlur(f,(0,0),1.6),-.2,0);p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
