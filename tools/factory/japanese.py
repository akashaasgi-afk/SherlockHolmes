#!/usr/bin/env python3
"""The word check for songs in Japanese. make.py compares spelling: we write kanji, whisper often answers in kana, so a clearly sung line can count as zero.
Here both sides are first turned into their sound (hiragana). The limit is the one of make.py (a line is heard above 0.6, a quarter of the lines must be heard);
the control is the same measure for lines that are NOT in the song and must stay near zero, otherwise the result means nothing.
  python3 tools/factory/japanese.py song.wav recipe.json      needs: pip install pykakasi     recipe.json: {"lyrics": ...}
A song passes when words is 0.25 or more AND at least 0.2 above control."""
import sys,json,re,glob,os,subprocess,numpy as np,pykakasi
from difflib import SequenceMatcher
from faster_whisper import WhisperModel
HERE=os.path.dirname(os.path.abspath(__file__));K=pykakasi.kakasi()
kana=lambda s:re.sub(r'[^ぁ-んー]','',''.join(w['hira'] for w in K.convert(s)))
def lines(t):return list(dict.fromkeys(l for l in t.split('\n') if l.strip() and l[0]!='['))
def score(L,T):
    r=[max([SequenceMatcher(None,k,T[i:i+len(k)],autojunk=False).ratio() for i in range(max(1,len(T)-len(k)+1))]) for k in map(kana,L)];return round(float(np.mean([x>.6 for x in r])),2),round(float(np.mean(r)),2)
if __name__=='__main__':
    f,own=sys.argv[1],lines(json.load(open(sys.argv[2]))['lyrics'])
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    t=' '.join(s.text for s in WhisperModel('small',compute_type='int8').transcribe(x,beam_size=2,language='ja')[0]);T=kana(t)
    other=[l for s in json.load(open(HERE+'/../../radio/t/world-Japan.json')) for l in s['words'] if l not in own]
    a,b=score(own,T),score(other,T);print(os.path.basename(f),'words',a[0],'control',b[0],'mean likeness',a[1],'against',b[1],'PASSED' if a[0]>=.25 and a[0]-b[0]>=.2 else 'NOT HEARD');print('  heard:',t[:300])
