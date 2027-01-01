#!/usr/bin/env python3
"""Real records by real producers, with a licence that lets a radio play them (CC BY): on air only with the name of the author, never in our shop.
  python3 tools/factory/people.py add STYLE picks.json      picks = [{title, artist, licence, page, path, bpm}]   puts them on air and writes the credits into radio/licence.html
The Architect, 1 January 2027, on eight of them: "This is good. Go on in the same spirit, also for the other styles." """
import sys,os,json,re,html,subprocess,tempfile,time
sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);R=H+'/../../radio/'
def credits():
    L=[]
    for f in sorted(os.listdir(R+'t')):
        if f.endswith('.json'):L+=[t for t in json.load(open(R+'t/'+f)) if t.get('ok') and t.get('licence')]
    e=html.escape;s='<!--people--><h2 id="people">Records by other producers</h2><p>These records are not ours. Their authors gave them to everybody under a Creative Commons Attribution licence. We thank them. We only set the level and cut the ends for the mix. Our licences and our shop do not cover them.</p><ul>'+''.join(f'<li><a href="{e(t["page"])}" rel="noopener">{e(t["name"])}</a> by {e(t["by"])}, <a href="{e(t["licence"])}" rel="license noopener">CC BY {e(re.search(r"by/([0-9.]+)",t["licence"])[1])}</a></li>' for t in L)+'</ul><!--/people-->'
    p=R+'licence.html';h=open(p).read();h=re.sub(r'<!--people-->.*?<!--/people-->','',h,flags=re.S);k=h.index('<h2>Did you hear our music');open(p,'w').write(h[:k]+s+h[k:]);return len(L)
def add(style,picks):
    import make
    p=R+f't/{style}.json';L=json.load(open(p));now=time.strftime('%Y-%m-%dT%H:00:00Z',time.gmtime())
    for q in json.load(open(picks)):
        assert re.search(r'creativecommons\.org/licenses/by/[0-9.]+',q['licence']),q;i='people-'+re.sub(r'[^a-z0-9]+','-',(q['artist']+' '+q['title']).lower()).strip('-')[:60];w=tempfile.mktemp('.wav');subprocess.run(['ffmpeg','-y','-v','error','-i',q['path'],'-vn','-ac','2','-ar','48000',w],check=True)
        t,b,s=make.beat(w,q['bpm']);
        if s<.05:print('NO steady beat',q['title'],round(s,3));continue
        f=R+'t/'+i+'.mp3';subprocess.run(['ffmpeg','-y','-v','error','-i',w,'-map_metadata','-1','-metadata','title='+q['title'],'-metadata','artist='+q['artist'],'-metadata','copyright='+q['licence'],'-af','loudnorm=I=-11:TP=-2:LRA=11','-ar','44100','-b:a','128k',f],check=True);sec=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]));os.remove(w)
        v=re.search(r'by/([0-9.]+)',q['licence'])[1];L=[x for x in L if x['id']!=i]+[dict(id=i,ok=True,guest=True,title=f"{q['title']} by {q['artist']}"[:110],name=q['title'],by=q['artist'],licence=q['licence'],page=q['page'],bpm=round(t,3),beat=round(b,3),beat0=round(b,3),sec=round(sec-.3,2),ts=4,lang='',words=[],meaning=f'A record by {q["artist"]}, CC BY {v}',human=q.get('human',''),made=now[:10],air=now)];print('ON AIR',i,round(t,2),round(sec))
    json.dump(L,open(p,'w'),ensure_ascii=False,indent=0);print(credits(),'credits')
if __name__=='__main__':add(sys.argv[2],sys.argv[3]) if sys.argv[1]=='add' else print(credits())
