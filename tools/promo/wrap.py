"""A clip made of parts of an older film, with a new voice, our own music, a QR code and a sound code that open the service.
python3 wrap.py SPEC.json OUT.mp4 ; needs kokoro (GAIA_KOKORO), segno, playwright, ffmpeg"""
import json,subprocess,sys,tempfile,pathlib,html,os
import numpy as np,soundfile as sf,segno
from kokoro_onnx import Kokoro
H=pathlib.Path(__file__).resolve().parent;S=json.load(open(sys.argv[1]));out=sys.argv[2];d=pathlib.Path(tempfile.mkdtemp());K=os.environ.get('GAIA_KOKORO','/tmp/gaia-kokoro')
k=Kokoro(K+'/kokoro-v1.0.onnx',K+'/voices-v1.0.bin');E=html.escape;SR=48000
def say(t):
    a,r=k.create(t,voice=S['voice'],speed=S.get('speed',.9),lang='en-gb' if S['voice'][0]=='b' else 'en-us');f=d/'a.wav';g=d/'b.wav';sf.write(f,a,r);p=2**(S.get('pitch',0)/12)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'asetrate={int(r*p)},aresample={SR},atempo={1/p:.5f},highpass=f=55,bass=g={S.get("bass",0)}:f=130,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2','-ac','1','-ar',str(SR),g],check=True);return sf.read(g)[0]
L=S['lines'];gap=S.get('gap',.3);T=[];v=[];t=S.get('lead',.4);end=S.get('end',6.2)
for l in L:
    a=say(l['say']);n=len(a)/SR;T.append([t,t+n]);v.append(a);t+=n+gap
e0=t;ea=say(S['endsay']);T.append([e0+.3,e0+.3+len(ea)/SR]);v.append(ea);tot=e0+max(end,.3+len(ea)/SR+4.2)
voice=np.zeros(int(tot*SR)+SR)
for (a,_),x in zip(T,v):i=int(a*SR);voice[i:i+len(x)]+=x
sf.write(d/'voice.wav',voice[:int(tot*SR)],SR)
segno.make(S['url'],error='m').save(str(d/'qr.png'),scale=14,border=3)
css='''<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;font-family:Montserrat;color:#fff;position:relative;text-align:center;background:transparent}
.c{position:absolute;left:60px;right:60px;top:1255px;display:grid;place-items:center;height:230px}.c b{font-size:54px;font-weight:800;line-height:1.16;background:#0b1020d9;border-radius:30px;padding:24px 34px}.c i{font-style:normal;color:#ffd27a}
.ad{position:absolute;left:44px;top:70px;font-size:28px;font-weight:700;background:#0b1020b8;border-radius:12px;padding:7px 18px}.f{position:absolute;left:60px;right:60px;font-size:27px;font-weight:600;line-height:1.35;text-shadow:0 2px 10px #000}
.e{position:absolute;inset:0;background:#0b1020c4}.h{position:absolute;left:60px;right:60px;top:240px;font-size:86px;font-weight:900;line-height:1.05}.g{position:absolute;left:60px;right:60px;top:560px;font-size:44px;font-weight:700;color:#ffd27a;line-height:1.2}
img{position:absolute;left:50%;top:800px;transform:translateX(-50%);width:460px;border-radius:30px}.s{position:absolute;left:0;right:0;top:1285px;font-size:56px;font-weight:900}.u{position:absolute;left:0;right:0;top:1360px;font-size:37px;font-weight:700;color:#ffd27a}
.k{position:absolute;left:50%;top:695px;transform:translateX(-50%);white-space:nowrap;background:#ffe14a;color:#1a0423;border-radius:99px;padding:14px 38px;font-size:38px;font-weight:800;box-shadow:0 0 50px #ffe14a88}</style>'''
ad='<div class="ad">Ad</div>'+(f'<div style="position:absolute;left:50%;top:104px;transform:translateX(-50%);width:680px;padding:19px 0;border-radius:99px;background:#0b1020;color:#ffd27a;font-size:34px;font-weight:800">{E(S["top"])}</div>' if S.get('top') else '');ft=f'<div class="f" style="top:{S.get("foot",1520)}px">{E(S["small"])}</div>'
P=[css+ad+f'<div class="c" style="top:{S.get("captop",1255)}px"><b>{l["cap"]}</b></div>'+ft for l in L]
P.append(css+'<div class="e"></div>'+ad+f'<div class="h">{E(S["title"])}</div><div class="g">{E(S["sub"])}</div><img src="qr.png"><div class="s">{E(S["cta"])}</div><div class="u">{E(S["address"])}</div><div class="f" style="top:1440px">{E(S["note"])}</div>')
P.append(css+'<div class="k">))) Sound code playing now (((</div>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for i,h in enumerate(P):(d/f'{i}.html').write_text('<!DOCTYPE html><meta charset=utf-8>'+h);g.goto(f'file://{d}/{i}.html');g.wait_for_timeout(250);g.screenshot(path=str(d/f'{i}.png'),omit_background=True)
    b.close()
src=str(H/'src'/S['film']);n=len(L);cut=[0]+[T[i][0]-gap/2 for i in range(1,n)]+[e0,tot];f=[]
for i in range(n+1):
    a,z=(L[i]['film'] if i<n else S['endfilm']);w=cut[i+1]-cut[i];r=w/(z-a)
    x=f"[0:v]trim={a}:{z},setpts=(PTS-STARTPTS)*{r:.5f}"
    if r>1.15:x+=",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1"
    f.append(x+f",fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=duration={w:.4f},setpts=PTS-STARTPTS"+(",boxblur=10:2" if i==n else (S.get('mask','') and ','+S['mask'].replace('#',f'q{i}')))+f"[v{i}]")
f.append(''.join(f'[v{i}]' for i in range(n+1))+f'concat=n={n+1}:v=1:a=0,format=yuv420p[c0]')
cmd=['ffmpeg','-v','error','-y','-i',src]
for i in range(n+2):cmd+=['-loop','1','-framerate','30','-t',f'{tot:.3f}','-i',str(d/f'{i}.png')]
for i in range(n+1):f.append(f"[{i+1}:v]format=rgba,fade=in:st={cut[i]:.3f}:d=0.15:alpha=1[o{i}];[c{i}][o{i}]overlay=0:0:enable='between(t,{cut[i]:.3f},{cut[i+1]-.001:.3f})'[c{i+1}]")
CT=[T[-1][1]+.25,T[-1][1]+2.2];en='+'.join(f'between(t,{c-.15:.3f},{c+1.6:.3f})' for c in CT)
f.append(f"[c{n+1}][{n+2}:v]overlay=0:0:enable='{en}'[cc]")
cmd+=['-i',str(d/'voice.wav'),'-i',str(H/'src'/S['music']),'-i',str(H/f"code-{S['code']}.wav")];q=n+3
f.append(f"[{q}:a]loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo,asplit[va][vb];[{q+1}:a]atrim={S.get('mstart',0)},asetpts=PTS-STARTPTS,volume={S.get('mvol',.5)},aresample=48000,afade=out:st={tot-1:.2f}:d=1[mu];[mu][va]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=350[md];[{q+2}:a]volume=0.16,aformat=channel_layouts=stereo,asplit[k1][k2];[k1]adelay={int(CT[0]*1000)}:all=1[k3];[k2]adelay={int(CT[1]*1000)}:all=1[k4];[vb][md][k3][k4]amix=4:normalize=0:duration=first,alimiter=limit=0.9[a]")
cmd+=['-filter_complex',';'.join(f),'-map','[cc]','-map','[a]','-t',f'{tot:.3f}','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out]
r=subprocess.run(cmd,capture_output=True,text=True)
if r.returncode:sys.exit(r.stderr[-1500:])
print(out,round(tot,1),'s, code at',[round(c,1) for c in CT])
