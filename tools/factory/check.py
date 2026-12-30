#!/usr/bin/env python3
"""Step 4 of the line: the check of a finished club song, by someone who did not make it.
  python3 tools/factory/check.py song.mp3 garage 135 ["line one|line two"]
Prints every measure with its limit and the verdict. The limits are in README.md, part "The line"."""
import sys,os,json,numpy as np
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import make,ear
def shape(f,beat,bpm):
    """loudness, body of the bass and likeness of the bars, in blocks of 4 bars"""
    x=ear.sound(f,44100);n=int(960/bpm*44100);a=int(beat*44100);o=[]
    for i in range((len(x)-a)//n):
        s=x[a+i*n:a+(i+1)*n];F=np.abs(np.fft.rfft(s))**2;q=np.fft.rfftfreq(len(s),1/44100);T=F.sum()+1e-12;b=lambda u,v:F[(q>=u)&(q<v)].sum()/T
        o.append((20*np.log10(np.sqrt((s**2).mean())+1e-6),b(20,60),b(60,120)))
    o=np.array(o);peak=o[:,0]>=np.percentile(o[:,0],60);k=np.flatnonzero(peak);inner=o[k[0]:k[-1]+1,0];return {'body':round(float(o[peak,2].mean()*100)),'sub':round(float(o[peak,1].mean()*100)),'fall':round(float(np.median(o[peak,0])-inner.min()),1),'curve':o[:,0].round(1).tolist()}
def check(f,s,bpm,lines=''):
    import soundfile as sf,subprocess,tempfile
    w=tempfile.mktemp('.wav');subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','48000',w],check=True);t,p,st=make.beat(w,bpm);h=make.hear(w);e=ear.style(w,s);g=ear.groove(w,p,t);z=shape(w,p,t);v=make.words(w,'en',lines.replace('|','\n')) if lines else (None,'');os.remove(w)
    hard=s in('dnb','techno','acid','minimal');T=[('style place',e['place'],e['place']<=3,'1 to 3'),('groove from bar',int(g),g<=4,'4 or sooner'),('enjoyment',h['CE'],h['CE']>=(5.8 if hard else 6.6),5.8 if hard else 6.6),('quality',h['PQ'],h['PQ']>=7.2,7.2),('bass body 60-120 Hz %',z['body'],z['body']>=25,'25 or more'),('fall before the drop dB',z['fall'],z['fall']>=9,'9 or more')]
    if v[0] is not None:T.append(('words heard',v[0],v[0]>=.25,.25))
    print('==',os.path.basename(f),s,'bpm',round(t,2),'sounds like',e['like'],'sub under 60 Hz %',z['sub']);[print('  ','ok ' if ok else 'NO ',n,x,'(limit',str(l)+')') for n,x,ok,l in T];print('   loudness of every 4 bars',z['curve']);print('   heard:',v[1][:160]);print('   VERDICT','PASSED' if all(q[2] for q in T) else 'BACK TO THE PRODUCER: '+', '.join(q[0] for q in T if not q[2]),flush=True)
if __name__=='__main__':check(sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4] if len(sys.argv)>4 else '')
