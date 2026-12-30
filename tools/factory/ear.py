#!/usr/bin/env python3
"""The style ear: does a song sound like its style, and how soon does the groove start?
Two open listening models (LAION CLAP) compare the song with a description of every style, of a ballad and of a pop song.
  python3 tools/factory/ear.py song.mp3 breaks 134     prints the place of the style (1 is best of 14), what it sounds like most, and the bar of the groove
The numbers are an opinion of a model, good for rejecting ballads. The Architect's ear stands above them.
ear.json holds the average of the 29 club songs of 30 December 2026: without it every song looks alike."""
import sys,os,json,subprocess,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));H=os.environ.get('GAIA_EAR','/tmp/gaia-ear');NAMES=('larger_clap_music_and_speech','clap-htsat-unfused')
D=dict(minimal='minimal techno with a dry kick and bubbling percussion',techhouse='tech house with a rolling bassline and punchy drums',deep='deep house with warm chords',afro='afro house with congas and african percussion',techno='hard peak time techno',acid='acid techno with a squelching 303 bassline',progressive='progressive house with evolving arpeggios',trance='uplifting trance with supersaw melody',dnb='drum and bass with fast breakbeats and reese bass',breaks='breakbeat with funky drum breaks',electro='electro with 808 drum machine and robot voice',garage='UK garage with two step shuffled drums and warped bass',ballad='slow emotional pop ballad',pop='pop song with singing')
def sound(f,r,a=0):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f,'-ac','1','-ar',str(r),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def fetch():
    for n in NAMES:
        os.makedirs(f'{H}/{n}',exist_ok=True)
        for q in('config.json','preprocessor_config.json','tokenizer.json','tokenizer_config.json','vocab.json','merges.txt','special_tokens_map.json','pytorch_model.bin'):
            o=f'{H}/{n}/{q}'
            if not os.path.exists(o):subprocess.run(['curl','-sfL','--retry','4','-o',o+'.part',f'https://huggingface.co/laion/{n}/resolve/main/{q}'],check=True);os.replace(o+'.part',o)
def raw(files):
    import torch,warnings;warnings.filterwarnings('ignore');from transformers import ClapModel,ClapProcessor
    fetch();out=[];un=lambda o:(lambda z:z/z.norm(dim=-1,keepdim=True))(o if torch.is_tensor(o) else o.pooler_output)
    with torch.no_grad():
        for n in NAMES:
            m=ClapModel.from_pretrained(f'{H}/{n}').eval();p=ClapProcessor.from_pretrained(f'{H}/{n}');t=un(m.get_text_features(**p(text=['This is '+v for v in D.values()],return_tensors='pt',padding=True)));R=[]
            for f in files:
                x=sound(f,48000);R.append(np.mean([(un(m.get_audio_features(**p(audio=x[int(a):int(a)+480000],sampling_rate=48000,return_tensors='pt')))@t.T)[0].numpy() for a in np.linspace(0,len(x)-480000,8)],0))
            out.append(R);del m
    return np.array(out)
def style(f,s):
    z=(raw([f])[:,0]-np.array(json.load(open(HERE+'/ear.json'))['mean'])).mean(0);K=list(D);o=np.argsort(-z);return {'place':[K[i] for i in o].index(s)+1,'like':[K[i] for i in o[:3]]}
def groove(f,beat,bpm,ts=4):
    """the first bar in which kick and bass both work"""
    x=sound(f,11025);S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,512)[::110]*np.hanning(512),axis=1));fr=np.fft.rfftfreq(512,1/11025);fp=11025/110
    lo=np.diff(np.log1p(20*S[:,fr<150]),axis=0).clip(0).sum(1);E=(S[:,fr<150]**2).sum(1)**.5;bar=60*ts/bpm;n=int((len(x)/11025-beat)/bar);g=lambda a,i:a[int((beat+i*bar)*fp):int((beat+(i+1)*bar)*fp)]
    L=np.array([np.percentile(g(lo,i),92) for i in range(n)]);B=np.array([g(E,i).mean() for i in range(n)]);w=np.minimum(np.minimum(1,L/np.percentile(L,75)),np.minimum(1,B/np.percentile(B,75)));top=max(0,int((len(x)/11025-beat-85)/bar))
    return next((i for i in range(top+1) if w[i:i+4].mean()>.55 and min(w[i:i+2])>.4),max(range(top+1),key=lambda i:w[i:i+8].mean()))
if __name__=='__main__':print(json.dumps({**style(sys.argv[1],sys.argv[2]),'groove':int(groove(sys.argv[1],0,float(sys.argv[3])))}))
