#!/usr/bin/env python3
"""The dossier of every song: when it first appeared, the fingerprint of the file, the words, who did what. Facts only, never a claim that a person wrote what a machine wrote.
python3 tools/factory/dossier.py   adds a line to dossier.jsonl for every song and every new version of a file that has none yet (fingerprint = sha256)."""
import json,glob,os,hashlib,subprocess
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../..');D=os.path.join(H,'dossier.jsonl')
old={json.loads(l)['sha256'] for l in open(D)} if os.path.exists(D) else set();n=0
with open(D,'a') as o:
  for p in sorted(glob.glob(os.path.join(R,'radio/t/*.json'))):
    L=json.load(open(p))
    if not isinstance(L,list):continue
    for x in L:
      if not isinstance(x,dict) or 'id' not in x:continue
      f='radio/t/'+x['id']+'.mp3';q=os.path.join(R,f)
      if not os.path.exists(q):continue
      h=hashlib.sha256(open(q,'rb').read()).hexdigest()
      if h in old:continue
      g=subprocess.run(['git','log','--reverse','--format=%aI %h','--',f],cwd=R,capture_output=True,text=True).stdout.split('\n')
      guest=bool(x.get('by') or x.get('guest'))
      o.write(json.dumps(dict(id=x['id'],title=x.get('title'),list=os.path.basename(p)[:-5],sha256=h,sec=x.get('sec'),first=g[0] or 'new',versions=len([a for a in g if a]),words=x.get('words'),meaning=x.get('meaning'),
        origin='a listener, right to play only' if guest else 'ours',made_by=None if guest else 'words, recipe, arrangement and cuts: Claude (AI) for the Architect; sound: ACE-Step 1.5 (MIT) and our own producer; direction, taste and choice: the Architect',human=x.get('human','direction and choice only; no words or voice of a person yet'),venues=not guest),ensure_ascii=False)+'\n');n+=1
print('new lines',n)
