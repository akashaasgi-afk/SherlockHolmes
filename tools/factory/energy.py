#!/usr/bin/env python3
# energy.py [style ...] : how alive is every song on air? Writes tools/factory/energy.json and prints the weakest first.
# drive = how many clear hits a second (hands and feet), punch = how far the hits stand out, move = how much the picture changes from bar to bar, start = seconds until full energy, dull = the longest stretch without change
import numpy as np,json,glob,os,subprocess,sys
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../radio/t/');P=os.path.join(T,'../../tools/factory/energy.json');old=json.load(open(P)) if os.path.exists(P) else {}
def look(f,bpm,b0):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,b0)),'-i',f,'-f','f32le','-ac','1','-ar','22050','-'],capture_output=True).stdout,np.float32);h=256;w=np.hanning(1024)
  S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,1024)[::h]*w,axis=1));e=np.geomspace(2,512,25).astype(int);B=np.log1p(40*np.stack([S[:,a:max(b,a+1)].mean(1) for a,b in zip(e,e[1:])],1));fps=22050/h
  o=np.maximum(0,np.diff(B,axis=0)).mean(1);m=np.convolve(o,np.ones(43)/43,'same');pk=(o[1:-1]>o[:-2])&(o[1:-1]>=o[2:])&(o[1:-1]>m[1:-1]*1.35+.01);drive=pk.sum()/(len(o)/fps);punch=float(np.percentile(o,97)/(np.median(o)+1e-6))
  bar=int(240/bpm*fps);n=len(B)//bar;V=np.stack([B[i*bar:(i+1)*bar].mean(0) for i in range(n)]);R=np.array([o[i*bar:(i+1)*bar].mean() for i in range(min(n,len(o)//bar))]);d=np.linalg.norm(np.diff(V,axis=0),axis=1)/np.linalg.norm(V,axis=1).mean()
  full=np.percentile(R,75);st=next((i for i in range(len(R)-3) if R[i:i+4].mean()>.8*full),0)*240/bpm;run=best=0
  for v in d:run=run+1 if v<.045 else 0;best=max(best,run)
  return dict(drive=round(float(drive),2),punch=round(punch,1),move=round(float(d.mean()),3),start=round(st,1),dull=round(best*240/bpm,1))
new={}
for j in sorted(glob.glob(T+'*.json')):
  s=os.path.basename(j)[:-5]
  if s=='energy':continue
  L=json.load(open(j))
  if not isinstance(L,list):continue
  for t in L:
    if not t.get('ok'):continue
    k=t['id'];key=str(t.get('made'))+str(t['sec'])+str(t['beat'])
    new[k]=old[k] if old.get(k,{}).get('key')==key else dict(look(T+k+'.mp3',t['bpm'],t['beat']),style=s,bpm=t['bpm'],ce=t.get('ce'),key=key)
A=np.array([[v['drive'],v['punch'],v['move'],-v['start'],-v['dull']] for v in new.values()]);r=A.argsort(0).argsort(0)/max(1,len(A)-1)
for v,q in zip(new.values(),r):v['score']=round(float(q@[.4,.2,.15,.15,.1])*100)
json.dump(new,open(P,'w'),indent=0)
for k,v in sorted(new.items(),key=lambda z:z[1]['score']):
  if len(sys.argv)<2 or v['style'] in sys.argv[1:]:print(v['score'],k,v['style'],{a:v[a] for a in('bpm','ce','drive','punch','start','dull')})
