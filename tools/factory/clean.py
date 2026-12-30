#!/usr/bin/env python3
"""Is a rude word heard where we wrote an innocent one? On 30 December "Ngoma ya bibi" was sung so that the speech check heard a very rude Swahili word.
python3 tools/factory/clean.py world-Tanzania afro     listens to every song of the lists and prints what is suspicious. Then change the line and sing again, never let it pass."""
import sys,os,json,re,subprocess,numpy as np
from faster_whisper import WhisperModel
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../radio/t/');BAD=dict(sw=r'\b\w{0,2}(?:kuma|mboo|mkundu|tomba|malaya|matako)\w{0,2}\b',en=r'\b(?:whore|bitch|fuck|shit|cunt|dick|nigg)\w*')
m=WhisperModel('small',compute_type='int8')
for s in sys.argv[1:]:
    for x in json.load(open(T+s+'.json')):
        if x['lang'] not in BAD:continue
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',T+x['id']+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        t=' | '.join(q.text for b in(2,) for q in m.transcribe(a,beam_size=b,language=x['lang'],condition_on_previous_text=False)[0]).lower();b=re.findall(BAD[x['lang']],t);print(x['id'],'SUSPICIOUS '+str(b) if b else 'clean',flush=True)
