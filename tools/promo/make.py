"""Vertical promo clip (1080x1920) of DJ Gaia, cut on the beat of her own song. All free.
python3 make.py SPEC.json OUT.mp4   spec: song, bpm, at (first beat, sec), url, scenes [[clip, small, BIG]], end [clips], cta, sub, address
hook (optional): [[clip, start sec, zoom], ...] = quick shots on the beat in place of the picture of the first scene, each starts inside the move and pushes in; the first words stand from frame 1
loud (optional): loudness of the song, duck (optional): 0.35 = the song steps back while the sound code sounds, for songs that hide it (bagpipes)"""
import json,subprocess,sys,tempfile,pathlib,html
import segno
R=pathlib.Path(__file__).resolve().parents[2]/'radio'
S=json.load(open(sys.argv[1]));out=sys.argv[2];d=pathlib.Path(tempfile.mkdtemp())
HUE=f",hue=h={S['hue']}" if S.get('hue') else ''
beat=60/S['bpm'];seg=S.get('beats',8)*beat
segno.make(S['url'],error='m').save(str(d/'qr.png'),scale=14,border=3)
css='''<style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;font-family:Montserrat;color:#fff;position:relative;text-align:center;background:transparent}
.t{position:absolute;left:70px;right:70px;top:150px}.s{font-size:44px;font-weight:600;letter-spacing:.02em;color:TINT}.b{font-size:92px;font-weight:900;line-height:1.04;margin-top:14px;text-shadow:0 6px 30px #12062b}
.n{position:absolute;left:0;right:0;top:78px;font-size:30px;font-weight:700;letter-spacing:.14em}
.e{position:absolute;left:0;right:0;top:985px;height:935px;background:linear-gradient(transparent,#12062b 18%)}.e img{width:430px;border-radius:28px;margin-top:135px}.c{font-size:62px;font-weight:900;margin-top:20px}.u{font-size:35px;font-weight:700;color:TINT;margin-top:8px}.k{position:absolute;left:50%;top:1012px;transform:translateX(-50%);white-space:nowrap;background:#ffe14a;color:#1a0423;border-radius:99px;padding:14px 38px;font-size:38px;font-weight:800;box-shadow:0 0 50px #ffe14a88}.a{position:absolute;left:0;right:0;top:1660px;font-size:26px;font-weight:600;opacity:.85}</style>'''
css=css.replace('TINT',S.get('tint','#ffd9a0'))
N='<div class="n">GAIASPEAK IN SOUND WAVES</div>';E=html.escape
A='<div class="a">'+E(S.get('small','DJ, voice and music made with AI'))+'</div>'
pages=[css+N+f'<div class="t"><div class="s">{E(a)}</div><div class="b">{E(b)}</div></div>'+A for _,a,b in S['scenes']]
pages.append(css+N+f'<div class="t"><div class="b" style="font-size:80px">{E(S["cta"])}</div></div><div class="e"><img src="qr.png"><div class="c">{E(S["sub"])}</div><div class="u">{E(S["address"])}</div></div>'+(A.replace('class="a"','class="a" style="top:1785px"') if S.get('small') else ''))
pages.append(css+'<div class="k">))) Sound code playing now (((</div>')   # shown only while the code sounds
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    for i,h in enumerate(pages):
        (d/f'{i}.html').write_text('<!DOCTYPE html><meta charset=utf-8>'+h);g.goto(f'file://{d}/{i}.html');g.wait_for_timeout(300);g.screenshot(path=str(d/f'{i}.png'),omit_background=True)
    b.close()
clips=[s[0] for s in S['scenes']]+S['end'];n=len(clips);tot=n*seg
cmd=['ffmpeg','-v','error','-y'];f=[]
for i,c in enumerate(clips):
    cmd+=['-i',str(R/f'dj-{c}.mp4')]
    # the clip is 8 beats in 4 s; stretched to 8 beats of the song. Soft copy behind, sharp picture in front with melted edges
    f.append(f"[{i}:v]setpts=PTS*{seg/4:.6f},fps=30,trim=duration={seg:.5f},setpts=PTS-STARTPTS,split[x{i}][y{i}];[x{i}]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=14:2,scale=1080:1920,eq=brightness=-0.16{HUE}[z{i}];[y{i}]scale=1180:-2:flags=lanczos,crop=1080:1500,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(Y/150,(1500-Y)/190))'[w{i}];[z{i}][w{i}]overlay=0:330,format=yuv420p[v{i}]")
H=S.get('hook',[])
if H:   # every clip begins and ends in a blurred step between two moves, so a shot must start at 0.5 s or later and end before 3.4 s of the clip
    w=seg/len(H);f[0]='[0:v]nullsink'
    for j,(c,a,z) in enumerate(H):
        x=f"movie='{R/f'dj-{c}.mp4'}',trim=start={a},setpts=(PTS-STARTPTS)*{seg/4:.6f},fps=30,trim=duration={w:.5f},setpts=PTS-STARTPTS,split[hx{j}][hy{j}];[hx{j}]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=14:2,scale=1080:1920,eq=brightness=-0.16{HUE}[hz{j}];"
        f.append(x+f"[hy{j}]scale=2360:-2:flags=lanczos,crop=2160:3000:100:30,zoompan=z='{z}*(1+0.10*on/{w*30:.3f})':x='(iw-iw/zoom)*0.52':y='(ih-ih/zoom)*0.10':d=1:s=1080x1500:fps=30,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(Y/150,(1500-Y)/190))'[hw{j}];[hz{j}][hw{j}]overlay=0:330,format=yuv420p,setsar=1[h{j}]")
    f.append(''.join(f'[h{j}]' for j in range(len(H)))+f'concat=n={len(H)}:v=1:a=0,trim=duration={seg:.5f},setpts=PTS-STARTPTS[v0]')
f.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[c0]')
k=len(S['scenes'])
for i in range(k+1):
    cmd+=['-loop','1','-framerate','30','-t',f'{tot:.4f}','-i',str(d/f'{i}.png')]
    a=i*seg;z=tot if i==k else (i+1)*seg
    f.append(f"[{n+i}:v]format=rgba{'' if H and i==0 else f',fade=in:st={a:.4f}:d=0.2:alpha=1'}[o{i}];[c{i}][o{i}]overlay=0:0:enable='between(t,{a:.4f},{z-.001:.4f})'[c{i+1}]")
# the code: ggwave AUDIBLE_NORMAL, because the networks cut everything above about 16 kHz and the high code of the radio dies there
CT=[k*seg+.25,(k+1)*seg-.25];CL=1.6
cmd+=['-loop','1','-framerate','30','-t',f'{tot:.4f}','-i',str(d/f'{k+1}.png')]
en='+'.join(f'between(t,{c-.2:.3f},{c+CL:.3f})' for c in CT)
f.append(f"[c{k+1}][{n+k+1}:v]overlay=0:0:enable='{en}'[cc]")
cmd+=['-ss',f"{S['at']:.4f}",'-t',f'{tot:.4f}','-i',str(R/'t'/(S['song']+'.mp3'))]
cmd+=['-i',str(pathlib.Path(__file__).parent/f"code-{S.get('code','S02')}.wav")]
f.append(f"[{n+k+2}:a]loudnorm=I={S.get('loud',-14)}:TP=-1.2,aresample=48000,volume='if({en},{S.get('duck',1)},1)':eval=frame,afade=in:d=0.05,afade=out:st={tot-0.8:.3f}:d=0.8[m];[{n+k+3}:a]volume={S.get('cvol',.15)},aformat=channel_layouts=stereo,asplit[k1][k2];[k1]adelay={int(CT[0]*1000)}:all=1[k3];[k2]adelay={int(CT[1]*1000)}:all=1[k4];[m][k3][k4]amix=3:normalize=0:duration=first,alimiter=limit=0.9[a]")
cmd+=['-filter_complex',';'.join(f),'-map','[cc]','-map','[a]','-t',f'{tot:.4f}','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out]
subprocess.run(cmd,check=True);print(out,round(tot,2),'s')
