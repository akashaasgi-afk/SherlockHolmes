# pose_prep.py name : a still pose -> cut-out in the colours of the photo, laid exactly over the room
import cv2,numpy as np,sys
import prep
from prep import W,H,matte,photo
n=sys.argv[1];im=cv2.resize(cv2.imread('k_%s.png'%n),(W,H),interpolation=cv2.INTER_LANCZOS4)
# line the room up with the photo (walls and mixer)
g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in (photo,im)];m=np.zeros((H,W),np.uint8);m[:int(.4*H),:int(.12*W)]=255;m[:int(.4*H),int(.82*W):]=255;m[int(.9*H):]=255
p=cv2.goodFeaturesToTrack(g[0],300,.01,7,mask=m);q,s,_=cv2.calcOpticalFlowPyrLK(g[0],g[1],p,None,winSize=(31,31));A,inl=cv2.estimateAffinePartial2D(q[s>0],p[s>0],ransacReprojThreshold=4);print(n,'line up',np.round(A,3).tolist(),int(inl.sum()),'of',len(p))
if inl.sum()>20 and abs(np.hypot(A[0,0],A[1,0])-1)<.06:im=cv2.warpAffine(im,A,(W,H),borderMode=cv2.BORDER_REPLICATE)
a=matte(im);b=matte(photo);im=prep.colour([photo,im],[b,a])[1]
np.save('p_%s.npy'%n,np.dstack([im,(np.clip(a*1.08-.04,0,1)*255).astype(np.uint8)]))
