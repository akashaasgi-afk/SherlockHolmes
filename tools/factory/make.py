#!/usr/bin/env python3
"""Gaia's song factory. It turns recipes into finished tracks for the radio, free of charge, on an ordinary computer.
Model: ACE-Step 1.5 turbo (MIT licence, commercial use of the music is allowed). About 5 minutes of work for 2.5 minutes of music.

  python3 tools/factory/make.py setup            once per new computer: installs the tools and downloads the model (5.6 GB, to $GAIA_MODEL or /tmp/gaia-model)
  python3 tools/factory/make.py make recipes.json  makes every recipe that is not made yet, checks it and puts the good ones in radio/t
  python3 tools/factory/make.py list             what is in the library

A recipe: {"id":"deep-heartbeat","style":"deep","title":"One Heartbeat","bpm":122,"key":"A minor","lang":"en","sec":150,"seed":1,
  "prompt":"deep house, warm Rhodes, live saxophone ...","lyrics":"[intro]\\n[verse]\\n...","meaning":"one line in English"}
style is one of the twelve styles, or world-<Country> (world-Tanzania) for the hour of the country; then "ts" may be 3, 4 or 6.
Every style has its own list, radio/t/<style>.json, so two workers with different styles never touch the same file."""
import sys,os,json,subprocess,time,re,glob
HERE=os.path.dirname(os.path.abspath(__file__));LIB=os.path.join(HERE,'../../radio/t');M=os.environ.get('GAIA_MODEL','/tmp/gaia-model');W=os.environ.get('GAIA_WORK','/tmp/gaia-work');REPO='https://huggingface.co/Runware/acestep-v15-turbo-diffusers/resolve/main/'
FILES='''condition_encoder/config.json condition_encoder/diffusion_pytorch_model.safetensors model_index.json scheduler/scheduler_config.json silence_latent.pt text_encoder/config.json text_encoder/model.safetensors tokenizer/chat_template.jinja tokenizer/tokenizer.json tokenizer/tokenizer_config.json transformer/config.json transformer/diffusion_pytorch_model.safetensors vae/config.json vae/diffusion_pytorch_model.safetensors'''.split()
SPEED=dict(minimal=130,techhouse=128,deep=128,afro=122,techno=136,acid=140,progressive=124,trance=138,dnb=174,breaks=135,electro=130,garage=134,disco=121,latin=125,funk=124,house=124)  # from the charts of 2026, see STYLES.md
SUNG=lambda j:any(l.strip() and l.strip()[0]!='[' for l in j.get('lyrics','').split('\n'))  # an instrumental has only tags, so no words are asked of it
def setup():
    for p,i in(('torch','torch torchaudio --index-url https://download.pytorch.org/whl/cpu'),('diffusers','diffusers'),('transformers','transformers accelerate'),('soundfile','soundfile numpy'),('audiobox_aesthetics','audiobox_aesthetics'),('faster_whisper','faster-whisper')):
        if subprocess.run([sys.executable,'-c','import '+p],capture_output=True).returncode:
            r=subprocess.run(f'{sys.executable} -m pip install --break-system-packages -q {i}',shell=True,capture_output=True,text=True)
            if r.returncode and p=='torch':subprocess.run(f'{sys.executable} -m pip install --break-system-packages -q torch',shell=True)
    for f in FILES:
        o=os.path.join(M,f)
        if os.path.exists(o) and os.path.getsize(o):continue
        os.makedirs(os.path.dirname(o),exist_ok=True);print('downloading',f,flush=True);subprocess.run(['curl','-sfL','--retry','4','-o',o+'.part',REPO+f],check=True);os.replace(o+'.part',o)
    subprocess.run([sys.executable,'-c','from diffusers import AceStepPipeline'],check=True);print('ready')
def sing(j,out):
    # one process per track, so that memory is always given back; the sound is decoded in short overlapping pieces
    import torch,gc,numpy as np,soundfile as sf,warnings;warnings.filterwarnings('ignore')
    from diffusers import AceStepPipeline
    p=AceStepPipeline.from_pretrained(M,torch_dtype=torch.bfloat16,audio_tokenizer=None,audio_token_detokenizer=None)
    z=p(prompt=j['prompt'],lyrics=j.get('lyrics',''),vocal_language=j.get('lang','en'),audio_duration=float(j.get('sec',150)),bpm=j['bpm'],keyscale=j.get('key'),timesignature=str(j.get('ts',4)),num_inference_steps=8,guidance_scale=1.0,shift=3.0,generator=torch.Generator().manual_seed(j.get('seed',1)),output_type='latent').audios
    z=torch.as_tensor(z).float();v=p.vae.float();p.transformer=p.text_encoder=p.condition_encoder=None;del p;gc.collect()
    if z.shape[1]!=64:z=z.transpose(1,2)
    n=z.shape[2];w,c,h=250,16,1920;o=[]
    with torch.no_grad():
        for a in range(0,n,w):
            s,e=max(0,a-c),min(n,a+w+c);x=v.decode(z[:,:,s:e]).sample[0].numpy();o.append(x[:,(a-s)*h:(a-s)*h+(min(n,a+w)-a)*h])
    x=np.concatenate(o,1);sf.write(out,(x/max(1,abs(x).max()/.98)).T,48000,subtype='FLOAT')
def beat(f,bpm):
    """the exact tempo and the moment of the first beat"""
    import numpy as np,soundfile as sf
    x,r=sf.read(f);x=x.mean(1);h=240;S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,1024)[::h]*np.hanning(1024),axis=1));fr=np.fft.rfftfreq(1024,1/r)
    lo=np.diff(np.log1p(20*S[:,fr<200]),axis=0).clip(0).sum(1);al=np.diff(np.log1p(20*S),axis=0).clip(0).sum(1);o=lo/lo.std()+al/al.std();o-=o.mean();k=np.arange(len(o))*h/r+512/r
    P=lambda t:abs(np.sum(o*np.exp(-2j*np.pi*t/60*k)))+.5*abs(np.sum(o*np.exp(-2j*np.pi*t/30*k)))
    t=max(np.arange(bpm*.97,bpm*1.03,.02),key=P);t=max(np.arange(t-.03,t+.03,.002),key=P);c=60/t
    ph=max(np.arange(0,c,.004),key=lambda q:np.interp(np.arange(q,k[-1],c),k,o).sum());steady=P(t)/np.abs(o).sum()
    return float(t),float(ph),float(steady)
def hear(f):
    import numpy as np,soundfile as sf,torch,warnings;warnings.filterwarnings('ignore')
    from audiobox_aesthetics.infer import initialize_predictor
    p=initialize_predictor();n=sf.info(f);d=n.frames/n.samplerate;o=[]
    for a in np.linspace(8,d-30,4):
        x,r=sf.read(f,start=int(a*n.samplerate),stop=int((a+15)*n.samplerate),dtype='float32');o.append(p.forward([{'path':torch.from_numpy(x.T.copy()),'sample_rate':r}])[0])
    return {k:round(float(np.mean([q[k] for q in o])),2) for k in('CE','PQ')}
def words(f,lang,lyrics):
    """how much of the text is really heard"""
    import numpy as np;from faster_whisper import WhisperModel;from difflib import SequenceMatcher
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    try:t=' '.join(s.text for s in WhisperModel('small',compute_type='int8').transcribe(x,beam_size=2,language=lang)[0])
    except Exception:return None,''
    n=lambda s:re.findall(r'\w+',s.lower());L=[l for l in lyrics.split('\n') if l.strip() and not l.startswith('[')];T=n(t);got=0
    for l in L:
        w=' '.join(n(l));got+=max([SequenceMatcher(None,w,' '.join(T[i:i+len(n(l))])).ratio() for i in range(max(1,len(T)))] or [0])>.6
    return round(got/max(1,len(L)),2),t[:300]
def step(*a):
    r=subprocess.run([sys.executable,os.path.abspath(__file__),*a],capture_output=True,text=True)
    if r.returncode:print(r.stderr[-600:],flush=True);return None
    return json.loads(r.stdout.strip().split('\n')[-1]) if r.stdout.strip() else {}
def make(path):
    os.makedirs(W,exist_ok=True);os.makedirs(LIB,exist_ok=True)
    for i,j in enumerate(json.load(open(path))):
        t=time.time();lst=os.path.join(LIB,j['style']+'.json');L=json.load(open(lst)) if os.path.exists(lst) else []
        if any(x['id']==j['id'] for x in L):continue
        import norepeat;r=norepeat.same(j,norepeat.past())
        if r:print('REJECTED words already sung in',r,j['id'],flush=True);continue
        j.setdefault('bpm',SPEED.get(j['style'],110));w=os.path.join(W,j['id']+'.wav');rj=os.path.join(W,j['id']+'.json');json.dump(j,open(rj,'w'),ensure_ascii=False)
        if step('_sing',rj,w) is None:print('FAILED',j['id'],flush=True);continue
        q=step('_check',rj,w)
        if not q:print('FAILED check',j['id'],flush=True);continue
        # the ear decides: weak sound, an unsteady beat or unclear words do not go on air
        need=5.8 if j['style'].startswith('world') or j['style'] in('dnb','techno','acid','minimal') else 6.6
        bad=[k for k,b in(('enjoyment',q['CE']<need),('quality',q['PQ']<7.2),('words',q['words'] is not None and SUNG(j) and q['words']<.25)) if b]
        club=j['style'] in SPEED;import ear;k=ear.groove(w,q['beat'],q['bpm'],j.get('ts',4));e=ear.style(w,j['style']) if j['style'] in ear.D else {'place':1,'like':[]}
        if e['place']>3:bad.append('style')          # it sounds like something else, most often a ballad
        if club and k>16:bad.append('slow start')
        print(j['id'],'style place',e['place'],'sounds like',e['like'],'groove from bar',k,flush=True)
        print(('REJECTED '+','.join(bad)) if bad else 'GOOD',j['id'],{k:q[k] for k in('CE','PQ','words','bpm','steady')},'heard:',q['heard'][:120],round(time.time()-t),'s',flush=True)
        if bad:continue
        subprocess.run(['ffmpeg','-y','-v','error','-i',w,'-af','loudnorm=I=-11:TP=-2:LRA=9','-ar','44100','-b:a','128k',os.path.join(LIB,j['id']+'.mp3')],check=True)
        L.append({'id':j['id'],'ok':False,'title':j.get('title',j['id']),'bpm':round(q['bpm'],3),'beat':round(q['beat']+max(0,k-(4 if club else 2))*60*j.get('ts',4)/q['bpm'],3),'beat0':round(q['beat'],3),'place':e['place'],'sec':round(q['sec'],2),**({'era':j['era']} if 'era' in j else {}),'ts':j.get('ts',4),'lang':j.get('lang','en'),'words':[l for l in j.get('lyrics','').split('\n') if l.strip() and l[0]!='['][:4],'meaning':j.get('meaning',''),'ce':q['CE'],'made':time.strftime('%Y-%m-%d')});json.dump(L,open(lst,'w'),ensure_ascii=False,indent=0);os.environ.get('GAIA_KEEP') or os.remove(w)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else ''
    if a=='setup':setup()
    elif a=='make':make(sys.argv[2])
    elif a=='_sing':sing(json.load(open(sys.argv[2])),sys.argv[3]);print('{}')
    elif a=='_check':
        import soundfile as sf
        j=json.load(open(sys.argv[2]));b,p,s=beat(sys.argv[3],j['bpm']);r,t=words(sys.argv[3],j.get('lang','en'),j.get('lyrics','')) if SUNG(j) else (None,'')
        n=sf.info(sys.argv[3]);print(json.dumps({**hear(sys.argv[3]),'bpm':b,'beat':p,'steady':round(s,3),'words':r,'heard':t,'sec':n.frames/n.samplerate}))
    elif a=='list':
        for f in sorted(glob.glob(LIB+'/*.json')):L=json.load(open(f));print(os.path.basename(f)[:-5],len(L),'tracks',round(sum(x['sec'] for x in L)/60),'min',[(x['title'],x['ce']) for x in L])
    else:print(__doc__)
