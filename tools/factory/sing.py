#!/usr/bin/env python3
"""Our own singer: OUR words on OUR notes, no music around the voice (SoulX-Singer, Apache 2.0, free).
  python3 tools/factory/sing.py setup                                   code and model, 2.8 GB, into /tmp/gaia-singer
  python3 tools/factory/sing.py voice STEM.wav FROM TO "the words"       a short example of an artificial voice of ours -> voice.json. Never a real person.
  python3 tools/factory/sing.py sing song.json out.wav                   song.json: {"bpm":124,"notes":[["Ev-ery",[[0,2,69],[2,2,71]]],["drop",[[4,4,72]]]]}   start and length in sixteenths, note as MIDI
A word may have as many notes as it has syllables; more notes = the last syllable is held and slides on."""
import sys,os,json,subprocess,re
sys.dont_write_bytecode=True;H=os.environ.get('GAIA_SINGER','/tmp/gaia-singer');C=H+'/SoulX-Singer-main'
def setup():
    os.makedirs(H,exist_ok=True);subprocess.run(['pip','install','--break-system-packages','-q','librosa','omegaconf','accelerate','cmudict'],check=True);subprocess.run(['pip','install','-q','--no-deps','--target',H+'/lib','transformers==4.46.3','tokenizers==0.20.3','huggingface_hub==0.26.5'],check=True)
    if not os.path.exists(C):subprocess.run(f'cd {H} && curl -sfL https://codeload.github.com/Soul-AILab/SoulX-Singer/tar.gz/refs/heads/main | tar xz',shell=True,check=True)
    if not os.path.exists(H+'/model.pt'):subprocess.run(['curl','-sfL','--retry','4','-o',H+'/m.part','https://huggingface.co/Soul-AILab/SoulX-Singer/resolve/main/model.pt'],check=True);os.replace(H+'/m.part',H+'/model.pt')
def sounds(w):
    """the syllables of an English word, each as a list of sounds"""
    import cmudict;global _d
    try:_d
    except NameError:_d=cmudict.dict()
    k=re.sub(r"[^a-z']",'',w.lower());p=_d.get(k) or _d.get(k.strip("'"));assert p,'unknown word '+w;p=p[0];v=[i for i,x in enumerate(p) if x[-1].isdigit()];o=[];a=0
    for j,i in enumerate(v):
        n=v[j+1] if j+1<len(v) else None;z=len(p) if n is None else (n if n-i<2 else i+1+(n-i-1)//2);o.append(p[a:z]);a=z
    return o
def notes(L,st):
    """our notes in the language of the model; pauses become <SP>"""
    T=[];at=0
    def add(ph,tx,d,m,t):T.append((ph,tx,round(d,3),m,t))
    for w,N in L:
        s=sounds(w)
        for j,(a,l,m) in enumerate(N):
            if a*st-at>.03:add('<SP>','<SP>',a*st-at,0,1)
            if len(N)<len(s) and j==len(N)-1:ph=sum(s[j:],[])
            else:ph=s[min(j,len(s)-1)] if j<len(s) else [x for x in s[-1] if x[-1].isdigit()]
            add('en_'+'-'.join(ph),w,l*st,m,2 if j<len(s) else 3);at=(a+l)*st
    add('<SP>','<SP>',.4,0,1);return dict(language='English',text=' '.join(x[1] for x in T),phoneme=' '.join(x[0] for x in T),duration=' '.join(str(x[2]) for x in T),note_pitch=' '.join(str(x[3]) for x in T),note_type=' '.join(str(x[4]) for x in T))
def voice(f,a,b,words):
    import numpy as np,librosa,soundfile as sf;from faster_whisper import WhisperModel
    a,b=float(a),float(b);o=H+'/voice.wav';subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar','24000','-af','loudnorm=I=-18',o],check=True)
    x,r=sf.read(o);seg,_=WhisperModel('small',compute_type='int8').transcribe(librosa.resample(x,orig_sr=r,target_sr=16000).astype('float32'),language='en',word_timestamps=True,initial_prompt=words);W=[w for s in seg for w in s.words];print('heard',' '.join(w.word.strip() for w in W))
    f0,v,_=librosa.pyin(x,fmin=110,fmax=900,sr=r,hop_length=480);m=librosa.hz_to_midi(f0);L=[]
    for w in W:
        q=m[int(w.start*50):max(int(w.end*50),int(w.start*50)+1)];q=q[~np.isnan(q)]
        if len(q):L.append([w.word.strip(),[[w.start,w.end-w.start,int(round(float(np.median(q))))]]])
    d=notes(L,1.);q=[float(v) for v in d['duration'].split()];q[-1]=max(.02,b-a-sum(q[:-1]));d['duration']=' '.join(str(round(v,3)) for v in q);json.dump(dict(d,index='voice',time=[0,int((b-a)*1000)]),open(H+'/voice.json','w'));print('notes',d['note_pitch'])
def sing(f,out,steps=None):
    import time;sys.path[:0]=[H+'/lib',C];os.chdir(C);import torch,numpy as np,soundfile as sf
    from soulxsinger.utils.file_utils import load_config;import soulxsinger.utils.data_processor as D;D.load_wav=lambda p,r:torch.from_numpy(sf.read(p,dtype='float32')[0]).unsqueeze(0);DataProcessor=D.DataProcessor;from cli.inference import build_model
    j=json.load(open(f));st=15/j['bpm'];c=load_config('soulxsinger/config/soulxsinger.yaml');M=build_model(H+'/model.pt',c,'cpu');P=DataProcessor(c.audio.hop_size,c.audio.sample_rate,'soulxsinger/utils/phoneme/phone_set.json','cpu');p=P.process(json.load(open(H+'/voice.json')),H+'/voice.wav');t=time.time()
    with torch.no_grad():y=M.infer(dict(prompt=p,target=P.process(notes(j['notes'],st))),auto_shift=False,n_steps=int(steps or c.infer.n_steps),cfg=c.infer.cfg,control='score').squeeze().numpy()
    sf.write(out,y,24000);print('seconds of singing',round(len(y)/24000,1),'made in',round(time.time()-t),'s')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='sing':a[2:4]=[os.path.abspath(x) for x in a[2:4]]
    dict(setup=setup,voice=voice,sing=sing)[a[1]](*a[2:])
