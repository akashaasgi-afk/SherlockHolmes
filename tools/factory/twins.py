#!/usr/bin/env python3
"""The same record twice, 1 January 2027, 22:40. Law C of the Architect: never the same piece. Found: three trance, two minimal and one progressive record stood in the lists under two names each, because the older ones had no seed written down.
  python3 tools/factory/twins.py STYLE [STYLE...]          listens to the records on air: the notes of every sixteenth of bars 24 to 88, each pair compared. 1 = the same notes, other records of a style lie at 0.2 to 0.55
  python3 tools/factory/twins.py seed trance ID [ID...]    finds the lost seed of a trance or acid record: grows 1500 rows and compares their notes with what sounds. The right one is 2 to 4 times above the next
Techno shares tempo, root and drums between records (0.79 for two different ones), so there the limit is higher."""
import sys,os,json,subprocess,numpy as np
sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);T=H+'/../../radio/t/';R=22050
LIMIT=dict(techno=.9);limit=lambda s:LIMIT.get(s,.7)
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
def notes(x,bpm,lo=50,bars=(0,112)):
    """loudness of 41 half tones from midi lo up, for every sixteenth of these bars"""
    st=15/bpm;W=4096;w=np.hanning(W);mi=69+12*np.log2(np.maximum(np.fft.rfftfreq(W,1/R),1)/440);M=[np.abs(mi-lo-m)<.6 for m in range(41)];a0,a1=bars[0]*16,bars[1]*16;x=np.pad(x,(0,max(0,int(a1*st*R)+2*W-len(x))));o=np.zeros((a1-a0,41))
    for i in range(a0,a1):
        a=int((i+.1)*st*R);s=np.abs(np.fft.rfft(x[a:a+W]*w));o[i-a0]=[s[q].max() if q.any() else 0 for q in M]
    o=np.log1p(20*o/(o.max()+1e-9));o-=o.mean(0);return o
def unit(x,bpm):o=notes(x,bpm,bars=(24,88));return o/(np.sqrt((o**2).sum())+1e-9)
def pairs(style,L=None):
    L=[t for t in (L or json.load(open(T+style+'.json'))) if t.get('ok')];V=[unit(load(T+t['id']+'.mp3'),t['bpm']) for t in L];return sorted(((round(float((V[i]*V[j]).sum()),2),L[i]['id'],L[j]['id'],L[i]['bpm']==L[j]['bpm']) for i in range(len(L)) for j in range(i)),reverse=True)
def twin(style,wav,bpm,L):
    """for the gate in addset.py: the record on air that has the same notes, or None"""
    u=unit(load(wav),bpm)
    for t in L:
        if t.get('ok') and t['bpm']==bpm:
            c=float((u*unit(load(T+t['id']+'.mp3'),t['bpm'])).sum())
            if c>limit(style):return t['id'],round(c,2)
def seed(style,ids):
    import floor as F;TR={0:0,-4:0,3:0,-2:0}
    for t in json.load(open(T+style+'.json')):
        if t['id'] not in ids:continue
        lo=45 if style=='acid' else 55;P=notes(load(T+t['id']+'.mp3'),t['bpm'],lo);r=[]
        for n in range(1,1500):
            q=F.grow(style,n)
            if q['bpm']!=t['bpm']:continue
            F.shape(q);o=np.zeros((112*16,41));u=np.zeros(112*16,bool)
            if style=='acid':
                for b in range(F.B,F.D-1):
                    u[b*16:b*16+16]=b%8<7;l=q['lines'][(b//8)%2]
                    for k in range(16):
                        for h in(0,12,19,24):
                            if l[k] is not None and 0<=q['root']+12+l[k]+h-lo<41:o[b*16+k,q['root']+12+l[k]+h-lo]+=1
            else:
                u=np.array([F.zone(i//16) in(2,3,4,5) for i in range(112*16)])
                for b0 in range(0,F.out,4):
                    for a,l,m in q['tune']:
                        b=b0+a//16;k=q['root']+24+m+(2 if b>=F.D else 0)-lo
                        if 0<=k<41 and F.zone(b0)>1:o[b*16+a%16:b*16+a%16+l,k]+=1
            a=P[u];c=o[u]-o[u].mean(0);r.append((round(float((a*c).sum()/np.sqrt((a**2).sum()*(c**2).sum())),3),n))
        r.sort(reverse=True);print(t['id'],'seed',r[0][1] if r[0][0]>1.5*r[1][0] and r[0][0]>.1 else 'not sure',r[:3],flush=True)
if __name__=='__main__':
    if sys.argv[1]=='seed':seed(sys.argv[2],sys.argv[3:])
    else:
        for s in sys.argv[1:]:p=pairs(s);print(s,'TWINS',[x for x in p if x[0]>limit(s)] or 'none','| nearest',p[:3],flush=True)
