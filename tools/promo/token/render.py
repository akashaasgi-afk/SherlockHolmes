import json,subprocess,sys
from playwright.sync_api import sync_playwright
J=json.load(open('t.json'));T=J['t'];tot=J['total'];F=25;only=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/clip4/clip.html');g.wait_for_timeout(500)
    for f in 'gsg','gss','qr','logo': g.evaluate("f=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=f+'.svg'})",f)
    if only:
        for i,t in enumerate(only): g.evaluate(f"draw({t},{json.dumps(T)},{tot})");g.wait_for_timeout(200);g.screenshot(path=f'k{i}.png')
    else:
        q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(F),'-i','-','-i','voice.wav','-stream_loop','2','-i','/home/claude/shl/tools/promo/src/music-pr.mp3','-filter_complex',f"[1:a]aresample=48000,loudnorm=I=-15:TP=-1.5,aresample=48000,asplit[v][k];[2:a]aresample=48000,volume=0.35,afade=in:d=0.5,afade=out:st={tot-1.5}:d=1.5[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[d];[v]aformat=channel_layouts=stereo[w];[w][d]amix=2:normalize=0:duration=longest[a]",'-map','0:v','-map','[a]','-t',str(tot),'-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','GaiaSpeak_countdown.mp4'],stdin=subprocess.PIPE)
        for n in range(int(tot*F)): g.evaluate(f"draw({n/F},{json.dumps(T)},{tot})");q.stdin.write(g.screenshot(type='jpeg',quality=93))
        q.stdin.close();q.wait()
