import base64,math
from PIL import Image
im=Image.open('/home/claude/wt/radio/logo.png').convert('RGBA');d=im.crop((456-238,545-238,456+238,545+238)).resize((1052,1052),Image.LANCZOS)
from PIL import ImageDraw
m=Image.new('L',(1052*2,)*2,0);ImageDraw.Draw(m).ellipse((8,8,2096,2096),fill=255);d.putalpha(m.resize((1052,1052),Image.LANCZOS));d.save('disc.png')
arc=lambda r,s:f'<path d="M {s*r*math.cos(.62):.1f} {-r*math.sin(.62):.1f} A {r} {r} 0 0 {1 if s>0 else 0} {s*r*math.cos(.62):.1f} {r*math.sin(.62):.1f}" stroke="#f2b84b" stroke-width="17" fill="none" stroke-linecap="round"/>'
E='<svg viewBox="-500 -500 1000 1000" style="width:100%;height:100%;display:block"><image href="disc.png" x="-275" y="-275" width="550" height="550"/><circle r="284" fill="none" stroke="#f2b84b" stroke-width="15"/>'+''.join(arc(r,s) for r in(338,392,446) for s in(1,-1))+'</svg>'
H='<!DOCTYPE html><meta charset=utf-8><style>*{margin:0;box-sizing:border-box}body{font-family:Montserrat;color:#fff;background:radial-gradient(circle at 50% 45%,#23306b,#0b1020 70%);overflow:hidden}'
open('logo.html','w').write(H+'</style><div style="width:1080px;height:1080px;padding:20px">'+E+'</div>')
B={'youtube':(2560,1440,330,92,38,'center'),'linkedin':(1584,396,250,66,27,'right'),'facebook':(1640,624,330,84,34,'center'),'x':(1500,500,270,72,29,'center')}
for n,(w,h,e,t,s,al) in B.items():
    j='flex-end;padding-right:70px' if al=='right' else 'center'
    open(n+'.html','w').write(H+f'body{{width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:{j};gap:{e//7}px}}</style><div style="width:{e}px;height:{e}px;flex:none">{E}</div><div><div style="font-size:{t}px;font-weight:900;line-height:1.02">GaiaSpeak<br><span style="color:#f2b84b">Ecosystem</span></div><div style="font-size:{s}px;font-weight:600;margin-top:{s//2}px">Music that lifts. Answers you can check.</div></div>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(w,h) in {'logo':(1080,1080),**{k:v[:2] for k,v in B.items()}}.items():
        g=b.new_page(viewport={'width':w,'height':h});g.goto(f'file:///tmp/x/brand/{n}.html');g.wait_for_timeout(300);g.screenshot(path=n+'.png')
