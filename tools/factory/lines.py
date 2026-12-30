#!/usr/bin/env python3
"""Finds where whole, clearly sung lines are in a split voice, so that the producer uses sentences and not sounds.
python3 tools/factory/lines.py STEMS/htdemucs/song [language]   writes lines.json: [start, end, text, clarity]"""
import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
d=sys.argv[1];l=sys.argv[2] if len(sys.argv)>2 else 'en'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/vocals.wav','-ac','1','-ar','16000','-af','loudnorm=I=-18','-f','f32le','-'],capture_output=True).stdout,np.float32)
o=[]
for s in WhisperModel('small',compute_type='int8').transcribe(x,beam_size=3,language=l,word_timestamps=True,condition_on_previous_text=False,vad_filter=True)[0]:
    w=s.words or []
    # a line is cut where the singer breathes, and only clear words stay
    a=[]
    for i,q in enumerate(w):
        if a and q.start-a[-1].end>.55:o.append(a);a=[]
        a.append(q)
    if a:o.append(a)
r=[]
for a in o:
    c=float(np.mean([q.probability for q in a]));t=' '.join(q.word.strip() for q in a);n=a[-1].end-a[0].start
    if len(a)>=2 and .7<n<8 and c>.5:r.append([round(a[0].start,2),round(a[-1].end,2),t,round(c,2)])
json.dump(r,open(d+'/lines.json','w'),ensure_ascii=False);print(d.split('/')[-1],*r,sep='\n  ')
