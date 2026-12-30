#!/usr/bin/env python3
# liven.py style ... : gives every sung song of a style the soft circle (ngoma.py c) and keeps the new version only if it is liked at least as much.
# Kept = enjoyment not lower than before (0.03 is noise), quality at least 7.8, drive higher. The old file stays with ok:false.
import sys,json,os,subprocess
H=os.path.dirname(os.path.abspath(__file__));T=os.path.join(H,'../../radio/t/');S=open(os.path.join(H,'make.py')).read();exec("import subprocess\n"+S[S.index('def hear(f)'):S.index('def words(')])
import re
E_=open(os.path.join(H,'energy.py')).read().split('new={}')[0].replace('__file__',repr(os.path.join(H,'energy.py')));exec(E_)
def ear(f):subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','48000','/tmp/liven.wav']);return hear('/tmp/liven.wav')
for s in sys.argv[1:]:
  p=T+s+'.json';L=json.load(open(p));multi=open(p).read().count('\n')>len(L)*3
  for t in list(L):
    if not t.get('ok') or '-p-' in t['id'] or '-h-' in t['id'] or t.get('tool')=='liven.py':continue
    n=t['id']+'-live';b0=t.get('beat0',t['beat']);r=subprocess.run([sys.executable,H+'/ngoma.py',T+t['id']+'.mp3',T+n+'.mp3',str(t['bpm']),str(b0),'c','1.0'],capture_output=True,text=True)
    if r.returncode:print(n,'failed',r.stderr[-120:]);continue
    a,b=ear(T+t['id']+'.mp3'),ear(T+n+'.mp3');d,e=look(T+t['id']+'.mp3',t['bpm'],t['beat']),look(T+n+'.mp3',t['bpm'],t['beat']);good=b['CE']>=a['CE']-.03 and b['PQ']>=7.8 and e['drive']>d['drive'];print('KEPT' if good else 'no',t['id'],'enjoyment',a['CE'],b['CE'],'quality',a['PQ'],b['PQ'],'drive',d['drive'],e['drive'],flush=True)
    if good:t['ok']=False;L=[x for x in L if x['id']!=n]+[dict(t,id=n,ok=True,ce=b['CE'],tool='liven.py',made='2026-12-30')];json.dump(L,open(p,'w'),ensure_ascii=False,indent=1 if multi else None)
    else:os.remove(T+n+'.mp3')
