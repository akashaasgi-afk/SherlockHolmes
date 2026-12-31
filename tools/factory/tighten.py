#!/usr/bin/env python3
"""Cut a break that drags. The ears of Gaia (Gemini) say where a song is boring; the cut is made on the 4-bar line, so the beat never slips.
python3 tighten.py SONG from to [bars to keep, 8] : writes /tmp/gaia-work/SONG.mp3 and prints what changed. Law 3 and law 4 of LAWS.md"""
import sys,json,glob,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__));T=os.path.join(H,'../../radio/t/');SR=44100
def cut(i,a,b,keep=8):
    j=next(f for f in glob.glob(T+'*.json') if any(t['id']==i for t in json.load(open(f))));t=next(t for t in json.load(open(j)) if t['id']==i)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',T+i+'.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,'f4').reshape(-1,2).copy()
    bar=240/t['bpm'];b0=t.get('beat0',t['beat']) or 0;g=4*bar;n=lambda s:round((s-b0)/g)
    A,B=n(a),n(b);gone=max(0,(B-A)*4-keep)//4
    if gone<1:return None
    # which periods to lose: those with the weakest hits, side by side, never the last one before the return
    P=lambda k:x[int((b0+k*g)*SR):int((b0+(k+1)*g)*SR)];e=[float(np.sqrt((np.diff(P(k).mean(1))**2).mean())) for k in range(A,B)];w=[sum(e[q:q+gone]) for q in range(0,len(e)-gone+1)];q=A+int(np.argmin(w[:max(1,len(w)-1)]))
    s,f=int((b0+q*g)*SR),int((b0+(q+gone)*g)*SR);o=int(60/t['bpm']/2*SR);r=np.linspace(0,1,o)[:,None]
    z=np.concatenate([x[:s-o],x[s-o:s]*np.cos(r*np.pi/2)+x[f-o:f]*np.sin(r*np.pi/2),x[f:]]);os.makedirs('/tmp/gaia-work',exist_ok=True);out=f'/tmp/gaia-work/{i}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.84:level=disabled','-b:a','160k',out],input=z.astype('f4').tobytes(),check=True)
    return dict(song=i,cut_from=round(b0+q*g,1),bars=gone*4,sec=round(len(z)/SR,2),was=t['sec'],file=out)
if __name__=='__main__':print(json.dumps(cut(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 8)))
