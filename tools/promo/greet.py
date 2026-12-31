"""A spoken greeting of DJ Gaia (1080x1920): her voice leads, the song steps back under her and lands its strongest moment on one word. python3 greet.py SPEC.json OUT.mp4
words: from, to, small line, BIG line, the same in Bulgarian. The lips do not follow the words: that needs a free lip-sync service with a key (31 December: guest limit reached)."""
import json,subprocess,sys,tempfile,pathlib,html,segno
H=pathlib.Path(__file__).resolve().parent;R=H.parents[1]/'radio';S=json.load(open(sys.argv[1]));out=sys.argv[2];d=pathlib.Path(tempfile.mkdtemp());T=S['total'];E=html.escape
segno.make(S['url'],error='m').save(str(d/'qr.png'),scale=14,border=3)
css='''<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;font-family:Montserrat;color:#fff;position:relative;text-align:center;background:transparent}
.n{position:absolute;left:0;right:0;top:78px;font-size:30px;font-weight:700;letter-spacing:.14em}.t{position:absolute;left:60px;right:60px;top:140px}.s{font-size:46px;font-weight:600;color:#ffe29a;min-height:56px}.b{font-size:100px;font-weight:900;line-height:1.03;margin-top:8px;text-shadow:0 6px 30px #12062b}.g{font-size:40px;font-weight:600;margin-top:16px;color:#ffd1f0;text-shadow:0 3px 14px #12062b}
.y .b{font-size:250px;color:#ffd76a;text-shadow:0 0 60px #ff9d2e,0 8px 30px #12062b;line-height:.95}.a{position:absolute;left:0;right:0;bottom:200px;font-size:27px;font-weight:600;text-shadow:0 2px 10px #000}
.e{position:absolute;left:0;right:0;top:985px;height:935px;background:linear-gradient(transparent,#12062b 18%)}.e img{width:430px;border-radius:28px;margin-top:135px}.c{font-size:58px;font-weight:900;margin-top:20px}.u{font-size:35px;font-weight:700;color:#ffe29a;margin-top:8px}</style>'''
N='<div class="n">GAIASPEAK IN SOUND WAVES</div>';A='<div class="a">DJ, voice and music made with AI</div>'
P=[css+N+f'<div class="t {"y" if b.isdigit() else ""}"><div class="s">{E(a)}</div><div class="b">{E(b)}</div><div class="g">{E(g)}</div></div>'+A for _,_,a,b,g in S['words']]
P.append(css+N+f'<div class="t"><div class="b" style="font-size:84px">{E(S["end"][1])}</div><div class="g">{E(S["end"][2])}</div></div><div class="e"><img src="qr.png"><div class="c">Scan and listen free</div><div class="u">{E(S["address"])}</div><div style="font-size:26px;margin-top:18px;font-weight:600">DJ, voice and music made with AI</div></div>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for i,h in enumerate(P):(d/f'{i}.html').write_text('<!DOCTYPE html><meta charset=utf-8>'+h);g.goto(f'file://{d}/{i}.html');g.wait_for_timeout(300);g.screenshot(path=str(d/f'{i}.png'),omit_background=True)
    b.close()
c=['ffmpeg','-v','error','-y'];f=[];n=len(S['cuts'])
for i,(k,a,l) in enumerate(S['cuts']):
    c+=['-stream_loop','3','-ss',str(a),'-i',str(R/f'dj-{k}.mp4')]
    f.append(f"[{i}:v]fps=30,trim=duration={l},setpts=PTS-STARTPTS,split[x{i}][y{i}];[x{i}]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=14:2,scale=1080:1920,eq=brightness=-0.16[z{i}];[y{i}]scale=1180:-2:flags=lanczos,crop=1080:1500,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(Y/150,(H-Y)/150))'[q{i}];[z{i}][q{i}]overlay=0:300,setsar=1[v{i}]")
f.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[c0]');W=[(a,b) for a,b,*_ in S['words']]+[(S['end'][0],T)]
for i,(a,b) in enumerate(W):
    c+=['-loop','1','-framerate','30','-t',str(T),'-i',str(d/f'{i}.png')];f.append(f"[{n+i}:v]format=rgba,fade=in:st={a}:d=0.18:alpha=1[o{i}];[c{i}][o{i}]overlay=0:0:enable='between(t,{a},{b})'[c{i+1}]")
m=n+len(W);D=S['at_drop'];c+=['-ss',str(S['drop']-D),'-t',str(T),'-i',str(R/'t'/(S['song']+'.mp3')),'-i',str(H/S['voice'])]
f.append(f"[{m}:a]aresample=48000,loudnorm=I=-15:TP=-2,aresample=48000,volume='if(lt(t,{D}),0.55,0.9)':eval=frame,afade=in:d=0.3,afade=out:st={T-.9}:d=0.9[mu];[{m+1}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=90,loudnorm=I=-13:TP=-1.5,aresample=48000,asplit[sp][key];[mu][key]sidechaincompress=threshold=0.02:ratio=7:attack=15:release=260[du];[du][sp]amix=2:normalize=0:duration=first,alimiter=limit=0.89[a]")
c+=['-filter_complex',';'.join(f),'-map',f'[c{len(W)}]','-map','[a]','-t',str(T),'-c:v','libx264','-crf','20','-preset','medium','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out]
subprocess.run(c,check=True);print(out,T)
