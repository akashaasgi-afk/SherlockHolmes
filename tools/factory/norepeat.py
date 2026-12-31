#!/usr/bin/env python3
"""The law of the Architect, 31 December 2026: a song that was made is only the base for the next one. Never the same words, never the same hook again.
python3 tools/factory/norepeat.py recipes.json   says NO for every recipe whose words were already sung (in the dossier, in the lists or earlier in the same file). make.py asks it before it sings.
A new version of an old song on purpose: put "remake": "ID" in the recipe; it takes the old song's place and both share one "voice"."""
import json,glob,os,re,sys
from difflib import SequenceMatcher
H=os.path.dirname(os.path.abspath(__file__))
n=lambda s:re.sub(r'[^\w ]','',s.lower()).strip()
lines=lambda x:[l for l in map(n,x if isinstance(x,list) else x.split('\n')) if len(l)>7]
def past():
    o=[]
    if os.path.exists(H+'/dossier.jsonl'):o+=[(d['id'],lines(d.get('words') or [])) for d in map(json.loads,open(H+'/dossier.jsonl'))]
    for f in glob.glob(H+'/../../radio/t/*.json'):
        L=json.load(open(f));o+=[(x['id'],lines(x.get('words') or [])) for x in L if isinstance(x,dict)] if isinstance(L,list) else []
    return o
def same(j,old):
    """the id of the song that already has these words, or None: two equal lines, or most of the text"""
    A=[l for l in lines(re.sub(r'\[[^\]]*\]','',j.get('lyrics','')))]
    A=list(dict.fromkeys(A))
    if not A or j.get('remake'):return None
    for i,B in old:
        if i==j['id'] or not B:continue
        hit=sum(any(SequenceMatcher(None,a,b).ratio()>.8 for b in B) for a in A)
        if hit>=2 or hit>=len(A)/2 or SequenceMatcher(None,' '.join(A[:4]),' '.join(B[:4])).ratio()>.62:return i
    return None
if __name__=='__main__':
    old=past();bad=0
    for j in json.load(open(sys.argv[1])):
        s=same(j,old);bad+=bool(s);print('NO, these words were sung in '+s if s else 'new',j['id']);old.append((j['id'],lines(re.sub(r'\[[^\]]*\]','',j.get('lyrics','')))))
    sys.exit(1 if bad else 0)
