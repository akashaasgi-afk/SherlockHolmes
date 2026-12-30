# recut.py clip : for fast turns and raised arms, where the cut-out loses hair or hands.
# Everything that differs from the still room, and everything where the room is only guessed, is taken from the clip itself.
import numpy as np,cv2,sys
nm=sys.argv[1];W,H=832,1088;a=np.load(nm+'.npy');room=cv2.imread('room.png')
U=np.load('dance.npy')[0][...,3];U=cv2.GaussianBlur(cv2.dilate(U,np.ones((21,21))),(0,0),8).astype(np.float32)/255
g=[cv2.resize(cv2.cvtColor(f[...,:3],cv2.COLOR_BGR2GRAY),(416,544),interpolation=cv2.INTER_AREA) for f in a];h,w=544,416
m=np.zeros((h,w),np.uint8);m[:int(.4*h),:int(.12*w)]=255;m[int(.88*h):,:int(.2*w)]=255;m[int(.88*h):,int(.85*w):]=255;m[int(.2*h):int(.4*h),int(.88*w):]=255
p=cv2.goodFeaturesToTrack(g[0],200,.01,5,mask=m);q=p.copy();R=cv2.GaussianBlur(room,(0,0),5).astype(np.float32);Y=np.arange(H)[:,None]/H
low=1-np.clip((Y-.72)/.08,0,1);M=np.float32([[1,0,0],[0,1,0]]);S=M.copy()
for k in range(len(a)):
  if k:
    q,s,_=cv2.calcOpticalFlowPyrLK(g[k-1],g[k],q,None);N,i=cv2.estimateAffinePartial2D(q,p,ransacReprojThreshold=2)
    if N is not None and i.sum()>15 and abs(np.hypot(N[0,0],N[1,0])-1)<.05 and len(sys.argv)<3:M=N.astype(np.float32)
    S=.5*S+.5*M
  T=S.copy();T[:,2]*=2;f=cv2.warpAffine(a[k],T,(W,H),borderMode=cv2.BORDER_REPLICATE)
  d=np.abs(cv2.GaussianBlur(f[...,:3],(0,0),5).astype(np.float32)-R).max(2);D=(d>38).astype(np.uint8)
  if len(sys.argv)>2:  # arms up: only skin and wool may cover the room, so the ball and the beams stay where they are
    c=cv2.GaussianBlur(f[...,:3],(0,0),3).astype(np.float32);D=D*((c[...,2]>c[...,0]+4)&(c[...,2]>70)|(f[...,3]>128)).astype(np.uint8)
  D=cv2.morphologyEx(D,cv2.MORPH_CLOSE,np.ones((25,25)));D=cv2.morphologyEx(D,cv2.MORPH_OPEN,np.ones((9,9)));D=cv2.GaussianBlur(cv2.dilate(D,np.ones((13,13))).astype(np.float32),(0,0),7)
  al=np.maximum(f[...,3]/255.,np.maximum(U,D*low));a[k]=np.dstack([f[...,:3],(np.clip(al,0,1)*255).astype(np.uint8)])
np.save(nm+'2.npy',a);print(nm,np.round(S,3).tolist())
