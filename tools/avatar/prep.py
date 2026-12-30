# prep.py: from the raw clips to clean frames of Gaia (colour, room drift, cut-out, sharper face) and one still room without her
import cv2,numpy as np,onnxruntime as ort,sys,os
S=2;W,H=832,1088
o=ort.SessionOptions();o.intra_op_num_threads=2
net=ort.InferenceSession('modnet.onnx',o,providers=['CPUExecutionProvider']);inp=net.get_inputs()[0].name
def matte(f):
  h,w=f.shape[:2];x=cv2.resize(f,(576,768),interpolation=cv2.INTER_CUBIC)[...,::-1].astype(np.float32)/127.5-1
  return np.clip(cv2.resize(net.run(None,{inp:x.transpose(2,0,1)[None]})[0][0,0],(w,h)),0,1)
def read(n,last=19):
  c=cv2.VideoCapture(n+'.avi');F=[]
  while len(F)<last:
    ok,f=c.read()
    if not ok:break
    F.append(f)
  return F
photo=cv2.resize(cv2.imread('in_photo.png'),(W,H),interpolation=cv2.INTER_AREA)
def drift(F):  # how the room moves against the first picture: tracked on the walls and the ball
  g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F];h,w=g[0].shape;m=np.zeros((h,w),np.uint8);m[:int(.45*h),:int(.14*w)]=255;m[:int(.45*h),int(.8*w):]=255
  p=cv2.goodFeaturesToTrack(g[0],200,.01,5,mask=m);q=p;A=[np.float32([[1,0,0],[0,1,0]])]
  for a,b in zip(g,g[1:]):
    q,_,_=cv2.calcOpticalFlowPyrLK(a,b,q,None);M,_=cv2.estimateAffinePartial2D(q,p,ransacReprojThreshold=2.5);A.append(M.astype(np.float32) if M is not None else A[-1])
  return A
def colour(F,M):
  L=[cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32) for f in F];m0=M[0]>.9;r=L[0][m0];rm,rs=r.mean(0),r.std(0);out=[]
  for l,m in zip(L,M):
    x=l[m>.9];s=np.clip(rs/x.std(0),.85,1.15);out.append(cv2.cvtColor(np.clip((l-x.mean(0))*s+rm,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR))
  return out
_g=None
def face(f):  # f is already big
  global _g
  if _g is None:_g=(ort.InferenceSession('gfpgan.onnx',o,providers=['CPUExecutionProvider']),cv2.FaceDetectorYN.create('yunet.onnx','',(W,H),.6))
  n,d=_g;_,r=d.detect(f)
  if r is None:return f
  k=r[np.argmax(r[:,2]*r[:,3])][4:14].reshape(5,2)
  T=np.float32([[192.98138,239.94708],[318.90277,240.1936],[256.63416,314.01935],[201.26117,371.41043],[313.08905,371.15118]])
  A,_=cv2.estimateAffinePartial2D(k,T,method=cv2.LMEDS);c=cv2.warpAffine(f,A,(512,512),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
  y=n.run(None,{n.get_inputs()[0].name:(c[...,::-1].astype(np.float32)/127.5-1).transpose(2,0,1)[None]})[0][0].transpose(1,2,0)[...,::-1];y=np.clip((y+1)*127.5,0,255).astype(np.float32)
  y+=c.astype(np.float32).mean((0,1))-y.mean((0,1));I=cv2.invertAffineTransform(A);m=np.zeros((512,512),np.float32);cv2.ellipse(m,(256,275),(135,175),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),22)
  Y=cv2.warpAffine(y,I,(W,H));m=(cv2.warpAffine(m,I,(W,H))*.75)[...,None];return np.clip(f*(1-m)+Y*m,0,255).astype(np.uint8)
def room(names):
  acc=np.zeros((544,416,3),np.float64);n=np.zeros((544,416,1))
  for nm in names:
    F=read(nm);M=[matte(f) for f in F];F=colour(F,M);D=drift(F)
    for f,m,A in zip(F,M,D):
      f=cv2.warpAffine(f,A,(416,544));m=cv2.warpAffine(cv2.dilate(m,np.ones((7,7))),A,(416,544),borderValue=1);v=(m<.04)[...,None];acc+=f*v;n+=v
  a=np.where(n>0,acc/np.maximum(n,1),0).astype(np.uint8);a=cv2.inpaint(a,(n[...,0]==0).astype(np.uint8)*255,7,cv2.INPAINT_TELEA)
  big=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);m=cv2.GaussianBlur(cv2.dilate(matte(photo),np.ones((13,13))),(0,0),5)[...,None];m=np.clip(m*1.3,0,1)
  return (photo*(1-m)+big*m).astype(np.uint8)
def clip(nm,faces=True,last=19):
  F=read(nm,last);M=[matte(f) for f in F];F=colour(F,M);out=[]
  for f,m in zip(F,M):
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4);f=cv2.addWeighted(f,1.25,cv2.GaussianBlur(f,(0,0),2),-.25,0)
    if faces:f=face(f)
    out.append(np.dstack([f,(np.clip(cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC)*1.08-.04,0,1)*255).astype(np.uint8)]))
  np.save(nm+'.npy',np.array(out))
if __name__=='__main__':
  if sys.argv[1]=='room':cv2.imwrite('room.png',room(sys.argv[2:]))
  else:clip(sys.argv[1],last=int(sys.argv[2]) if len(sys.argv)>2 else 19)
