#!/usr/bin/env python3
"""What does a sound resemble? An open listening model (LAION CLAP) compares it with words; a real recording of the instrument goes beside ours as the measure. It finds the faulty part, it never approves (law 33).
  python3 tools/factory/likeness.py real.mp3@12,25,38 ours.wav [...]      @ = the seconds to listen at; GAIA_WORDS="a;b;c" = other words. Needs torch and transformers
How it was used on 2 January 2027: the parts of a record were left out one by one; without the side drum the word "video game" fell from 38 to 26, with the drones it fell from 33 to 22."""
import sys,os,subprocess,numpy as np,warnings;warnings.filterwarnings('ignore');import torch
from transformers import ClapModel,ClapProcessor
H='/tmp/gaia-ear';n='larger_clap_music_and_speech';os.makedirs(f'{H}/{n}',exist_ok=True)
for q in('config.json','preprocessor_config.json','tokenizer.json','tokenizer_config.json','vocab.json','merges.txt','special_tokens_map.json','pytorch_model.bin'):
    o=f'{H}/{n}/{q}'
    if not os.path.exists(o):subprocess.run(['curl','-sfL','--retry','4','-o',o,f'https://huggingface.co/laion/{n}/resolve/main/{q}'],check=True)
T=os.environ['GAIA_WORDS'].split(';') if os.environ.get('GAIA_WORDS') else ['Scottish bagpipes playing','a pipe band with drums','tin whistle','8-bit chiptune video game music','synthesizer lead','accordion','Irish folk dance music','electronic dance music']
m=ClapModel.from_pretrained(f'{H}/{n}').eval();p=ClapProcessor.from_pretrained(f'{H}/{n}');g=lambda o:(lambda z:z/z.norm(dim=-1,keepdim=True))(o if torch.is_tensor(o) else o.pooler_output)
print([t[:14] for t in T])
with torch.no_grad():
    t=g(m.get_text_features(**p(text=T,return_tensors='pt',padding=True)))
    for a in sys.argv[1:]:
        f,_,s=a.partition('@');s=[float(v) for v in s.split(',')] if s else [20,60,110,160];r=[]
        for at in s:
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(at),'-t','10','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
            r.append((g(m.get_audio_features(**p(audio=x,sampling_rate=48000,return_tensors='pt')))@t.T)[0].numpy())
        print(f[-26:],(100*np.mean(r,0)).round().astype(int).tolist(),flush=True)
