# bake3.py out.mp4 "plan" [hearts] : like bake2, with still poses that come alive on the beat.
# plan: one entry a beat border, "clip:frame" or "@pose"; between two borders with the same pose she holds it and moves with the beat
import sys,types
args=sys.argv[:];out,plan=args[1],args[2].split(',');first=[x for x in plan if ':' in x][0].split(':')[0]
src=open('bake2.py').read();head,tail=src.split("p=subprocess.Popen",1);head=head.replace("need=int(max(seq))+2;A=A[:need].copy()","A=A.copy()")
sys.argv=['x',first,out,'0,1']+args[3:];exec(head);clips={first:(A,C)}
def use(n):
  global A,C
  if n not in clips:
    a=np.load(n+'.npy');clips[n]=(a,{})
  A,C=clips[n]
poses={};photoref=ref
def frame(tok):
  if tok[0]=='@':
    if tok not in poses:poses[tok]=np.load('p_%s.npy'%tok[1:])
    return poses[tok]
  n,k=tok.split(':');use(n);return at(float(k))
hand={'heart':(.5,.585,.17),'blow':(.56,.455,.2),'peace':(.31,.33,.16)}
def alive(q,tok,b):  # sway from the mixer up, a nod of the head, hands that pulse on the beat
  t=b%1;hit=np.exp(-t*4.5);s=np.sin(np.pi*b/2);u=np.clip((Y0-Y)/Y0,0,1)
  dx=16*s*u**1.2;dy=np.zeros_like(X)
  hx,hy=.52*W+13*s,.27*H;r2=((X-hx)/(.27*W))**2+((Y-hy)/(.25*H))**2;m=np.exp(-r2**2);an=np.radians(3.2*np.sin(np.pi*b/2+.5));dx=dx+m*(-(Y-.42*H)*an);dy=dy+m*((X-hx)*an+7*hit)
  if tok[1:] in hand:
    cx,cy,r=hand[tok[1:]];cx,cy=cx*W+9*s,cy*H;m=np.exp(-(((X-cx)/(r*W))**2+((Y-cy)/(r*W))**2)**2);z=(.11 if tok=='@blow' else .055)*hit;dx=dx+m*(X-cx)*z;dy=dy+m*((Y-cy)*z-5*hit)
  return cv2.remap(q,(X-dx).astype(np.float32),(Y-dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
head={'down':(.012,.068),'ear':(.0,.03)}  # how far the head travels from the clip to the pose (part of W, H): the two pictures meet on the way, so no double face
def nod(q,f,k):
  dx,dy=f[0]*W*k,f[1]*H*k;m=np.exp(-(((X-.5*W)/(.36*W))**2+((Y-.25*H)/(.3*H))**2)**2)
  return cv2.remap(q,(X-dx*m).astype(np.float32),(Y-dy*m).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def person(j,t):
  a,b=plan[j],plan[j+1];e=.5-.5*np.cos(np.pi*t**.85)
  if a[0]=='@' and b==a:return alive(frame(a),a,j+t)
  if ':' in a and ':' in b and a.split(':')[0]==b.split(':')[0]:
    n=a.split(':')[0];x,y=float(a.split(':')[1]),float(b.split(':')[1]);use(n);return at(x+(y-x)*e)
  # clip to pose or back, all inside one beat: the hands travel fast and the pose lands on the beat. "clip:from>to" says how far they travel
  up=b[0]=='@' and ':' in a
  c=a if ':' in a else b if ':' in b else None
  if c:
    n,r=c.split(':');x,y=[float(v) for v in (r.split('>') if '>' in r else (r,r))];use(n)
    if up:f=at(x+(y-x)*min(1,t/.8)**1.3);w=np.clip((t-.62)/.26,0,1);fa,fb=f,alive(frame(b),b,j+t)
    else:f=at(y+(x-y)*max(0,(t-.15)/.85)**.8);w=np.clip((t-.04)/.24,0,1);fa,fb=alive(frame(a),a,j+t),f
  else:w=np.clip((t-.68)/.26,0,1);fa,fb=alive(frame(a),a,j+t),alive(frame(b),b,j+t)
  w=w*w*(3-2*w);h=head.get((b if b[0]=='@' else a)[1:])
  if c and h:
    if up:v=np.clip((t-.45)/.5,0,1);v=v*v*(3-2*v);fa,fb=nod(fa,h,v),nod(fb,h,v-1)
    else:v=np.clip(t/.45,0,1);v=v*v*(3-2*v);fa,fb=nod(fa,h,-v),nod(fb,h,1-v)
  A1=fa.astype(np.float32);B1=fb.astype(np.float32);al=A1[...,3:]*(1-w)+B1[...,3:]*w
  rgb=np.where(al>8,(A1[...,:3]*A1[...,3:]*(1-w)+B1[...,:3]*B1[...,3:]*w)/np.maximum(al,1),A1[...,:3]*(1-w)+B1[...,:3]*w);return np.dstack([rgb,al]).astype(np.uint8)
seq=list(range(len(plan)))
body="p=subprocess.Popen"+tail
body=body.replace("q=at(a+(b-a)*e)","q=person(j,t)").replace("dip=.011","dip=.010")
exec(body)
