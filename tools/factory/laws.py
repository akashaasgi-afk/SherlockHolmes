#!/usr/bin/env python3
"""The laws of LAWS.md that can be measured. python3 laws.py [style ...] : every song on air, the broken laws, and the middle of each style.
peak = true peak in dBTP, loud = LUFS, mono = how alike left and right are under 120 Hz (1 = the same), grid = share of the big changes that fall on a line of 4 bars (chance is 0.25),
off = share of hits that are off the beat (syncopation), key = Camelot number of the key"""
import sys,os,json,glob,subprocess,re,numpy as np
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../radio/t/');SR=22050
MA=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);MI=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
def camelot(ch):
    b=max(((np.corrcoef(np.roll(ch,-k),p)[0,1],k,m) for k in range(12) for m,p in((1,MA),(0,MI))),key=lambda z:z[0]);k=b[1] if b[2] else (b[1]+3)%12;return f"{(7*k+7)%12+1}{'B' if b[2] else 'A'}",round(float(b[0]),2)
def look(f,bpm,b0):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,'f4').reshape(-1,2);F=np.fft.rfft(x,axis=0);q=np.fft.rfftfreq(len(x),1/SR);L=F[(q>25)&(q<120)];mono=float(np.real(L[:,0]*np.conj(L[:,1])).sum()/np.sqrt((abs(L[:,0])**2).sum()*(abs(L[:,1])**2).sum()))
    m=x.mean(1);h=256;S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(m,2048)[::h]*np.hanning(2048),axis=1));fq=np.fft.rfftfreq(2048,1/SR);fps=SR/h
    c=np.zeros(12);u=(fq>110)&(fq<1800);np.add.at(c,(np.round(12*np.log2(fq[u]/440)).astype(int)+9)%12,S[:,u].mean(0))
    ed=np.geomspace(2,900,21).astype(int);B=np.log1p(40*np.stack([S[:,a:max(b,a+1)].mean(1) for a,b in zip(ed,ed[1:])],1));bar=240/bpm*fps;n=int((len(B)-b0*fps)/bar);V=np.stack([B[int(b0*fps+i*bar):int(b0*fps+(i+1)*bar)].mean(0) for i in range(n)])
    nov=np.array([np.linalg.norm(V[i:i+4].mean(0)-V[max(0,i-4):i].mean(0)) for i in range(4,n-3)]);top=np.argsort(-nov)[:max(4,n//12)]+4;grid=float(np.mean(top%4==0))
    o=np.maximum(0,np.diff(B,axis=0)).mean(1);w=np.zeros(16)
    for i in range(int(n*16)):
        a=int(b0*fps+i*bar/16-1);w[i%16]+=o[max(0,a):a+4].max() if a+4<len(o) else 0
    w-=w.min();return dict(loud=I,peak=P,mono=round(mono,2),grid=round(grid,2),off=round(float(w[[i for i in range(16) if i%4]].sum()/(w.sum()+1e-9)),2),key=camelot(c))
if __name__=='__main__':
    R=[]
    for j in sorted(glob.glob(T+'*.json')):
        s=os.path.basename(j)[:-5]
        if len(sys.argv)>1 and s not in sys.argv[1:]:continue
        for t in json.load(open(j)):
            if t.get('ok'):
                r=dict(id=t['id'],style=s,**look(T+t['id']+'.mp3',t['bpm'],t.get('beat0',t['beat']) or 0));r['broken']=[n for n,b in(('peak over -1',r['peak']>-1),('bass not mono',r['mono']<.9),('changes off the grid',r['grid']<.5)) if b];R.append(r);print(r['id'],r['loud'],r['peak'],r['mono'],r['grid'],r['off'],r['key'],'; '.join(r['broken']) or 'ok',flush=True)
    for s in sorted({r['style'] for r in R}):
        q=[r for r in R if r['style']==s];print('MIDDLE',s,len(q),{k:round(float(np.median([r[k] for r in q])),2) for k in('loud','peak','mono','grid','off')},'keys',[r['key'][0] for r in q])
    json.dump(R,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'laws.json'),'w'),indent=0)
