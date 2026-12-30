#!/usr/bin/env python3
"""The word check for songs in Irish, which the usual speech check (whisper) does not know. It splits the voice from the song, writes down what an open
Irish speech model hears, and compares every line with it. The control is the same measure for lines that are NOT in the song.
  python3 tools/factory/irish.py song.mp3 "line one|line two"      needs: pip install demucs
Read it so: own must be at least 0.05 above control. The model mishears singing, so own near 0.6 is normal; on 30 December the four songs had 0.59 to 0.67, control 0.42 to 0.52."""
import sys,json,re,subprocess,os,glob,tempfile,unicodedata,numpy as np
from difflib import SequenceMatcher
from transformers import pipeline
HERE=os.path.dirname(os.path.abspath(__file__));f,own=sys.argv[1],sys.argv[2].split('|');o=tempfile.mkdtemp()
subprocess.run([sys.executable,'-m','demucs','-n','htdemucs','--two-stems','vocals','-d','cpu','-o',o,f],check=True,capture_output=True)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',glob.glob(o+'/htdemucs/*/vocals.wav')[0],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
n=lambda s:re.sub(r'[^a-z]','',unicodedata.normalize('NFD',s.lower()))
t=pipeline('automatic-speech-recognition',model='Aditya3107/wav2vec2-Irish-common-voice-Fleurs-living-audio-300m',device='cpu')({'raw':x.copy(),'sampling_rate':16000},chunk_length_s=20)['text'];T=n(t)
def score(L):return round(float(np.mean([max(SequenceMatcher(None,n(l),T[k:k+len(n(l))]).ratio() for k in range(max(1,len(T)-len(n(l))+1))) for l in L])),2)
other=[l for s in json.load(open(HERE+'/../../radio/t/world-Ireland.json')) for l in s['words'] if l not in own]
print('heard:',t[:400]);print('own',score(own),'control',score(other) if other else None)
