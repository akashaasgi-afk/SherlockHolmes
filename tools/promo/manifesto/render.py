"""python3 render.py DIR OUT.mp4 ; DIR holds voice.wav, t.json, clip.html, logo.svg, qr.svg"""
import json,subprocess,sys,pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(sys.argv[1]).resolve();J=json.load(open(D/'t.json'));T=json.dumps(J['t']);tot=J['total'];F=30;M=pathlib.Path(__file__).resolve().parents[1]/'src/music-nr.mp3'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto(f'file://{D}/clip.html');g.wait_for_timeout(600)
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(F),'-i','-','-i',str(D/'voice.wav'),'-stream_loop','2','-i',str(M),'-filter_complex',f"[1:a]aresample=48000,loudnorm=I=-15:TP=-1.5,aresample=48000,aformat=channel_layouts=stereo,apad,asplit[v][k];[2:a]aresample=48000,volume=0.5,afade=out:st={tot-1.5}:d=1.5[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=300[d];[v][d]amix=2:normalize=0:duration=longest,alimiter=limit=0.9[a]",'-map','0:v','-map','[a]','-t',str(tot),'-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
    for n in range(int(tot*F)):g.evaluate(f"draw({n/F},{T})");q.stdin.write(g.screenshot(type='jpeg',quality=92))
    q.stdin.close();q.wait();b.close()
