// DJ Gaia as a living avatar: short clips, with club lights around her that follow the beat of the radio.
// Every clip is 4 seconds long and starts and ends in the same pose, so they join without a seam. 31 December, the Architect: she moves in her own natural time, not on the beat; every clip plays at the speed it was made.
window.Club=(cv,beat)=>{
  const c=cv.getContext('2d'),dance=document.getElementById('dv'),sign=document.getElementById('wv'),box=document.getElementById('club');
  const HOT='#ff2e88',SKY='#22d9ff',SUN='#ffe14a',N=8,CLIP=4,url=s=>'dj-'+s+'.mp4?v=7';let W=0,H=0,run=false,t0=0,shown=dance,ready='';
  // her repertoire lives in moves.json: a new move = its clip and one line there. w = how often. Nothing returns before four others have been seen
  let MOVES=[{n:'wave',w:2},{n:'heart',w:1},{n:'spin',w:1},{n:'peace',w:1},{n:'kiss',w:1},{n:'groove',w:2}],plan=[];fetch('moves.json?d='+Math.floor(Date.now()/36e5)).then(r=>r.json()).then(l=>{l=l.filter(m=>/^[a-z0-9]+$/.test(m.n)&&m.w>0);if(l.length>5){MOVES=l;plan.length=Math.min(plan.length,2)}}).catch(()=>{});
  const move=i=>{while(plan.length<=i){const L=MOVES.filter(m=>!plan.slice(-Math.min(4,MOVES.length-1)).includes(m.n));let r=Math.random()*L.reduce((a,m)=>a+m.w,0);plan.push((L.find(m=>(r-=m.w)<=0)||L[0]).n)}return plan[i]};
  const size=()=>{const d=Math.min(1.5,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;c.setTransform(d,0,0,d,0,0)};
  // keep the clips in step with each other: a small error is corrected by speed, a big one by a jump
  const follow=(v,b,rate)=>{const D=v.duration;if(!D||!isFinite(D))return;const want=((b%N)+N)%N/N*D;let e=want-v.currentTime;if(e>D/2)e-=D;if(e<-D/2)e+=D;
    if(Math.abs(e)>.3&&!v.seeking){v.currentTime=want;e=0}v.playbackRate=Math.min(3,Math.max(.3,D/N*rate+e*1.6));if(v.paused)v.play().catch(()=>{})};
  const show=v=>{if(v===shown)return;shown=v;dance.classList.toggle('up',v===dance);sign.classList.toggle('up',v===sign)};
  const load=s=>{if(ready===s)return;ready=s;sign.src=url(s);sign.load()};
  const stop=()=>{run=false;dance.pause();sign.pause();show(dance);box.style.removeProperty('--hit');c.clearRect(0,0,W,H);bx.clearRect(0,0,W,H)};
  // the mirror ball: a real sphere of small mirrors that turns; every mirror shows its own piece of the room, and its light runs over the walls
  const bc=document.createElement('canvas'),bx=bc.getContext('2d');bc.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none;transition:opacity .25s';bc.setAttribute('aria-hidden','true');cv.before(bc);
  const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,ROWS=25,TILES=[];{let seed=7;const rn=()=>(seed=(seed*16807)%2147483647)/2147483647;for(let r=0;r<ROWS;r++){const la=-Math.PI/2+(r+.5)*Math.PI/ROWS,n=Math.max(6,Math.round(1.9*ROWS*Math.cos(la)));for(let k=0;k<n;k++)TILES.push([la,k*2*Math.PI/n,Math.PI/n,(rn()-.5)*.22,(rn()-.5)*.22,rn()])}}
  const LAMPS=[[-.75,.35,.55,'255,46,190'],[.8,-.3,.5,'60,225,255'],[.1,.75,.65,'255,255,255'],[-.3,-.6,.7,'150,90,255'],[.55,.5,.65,'255,225,90']];let lastBall=0;
  const ball=(t,hit,m)=>{const z=Math.max(W/720,H/944),X=W/2+(620-360)*z,Y=H/2+(33-472)*z,R=102*z,turn=calm?.4:t*.55;
    if(t-lastBall>.03){lastBall=t;const d=bc.width===cv.width&&bc.height===cv.height;if(!d){bc.width=cv.width;bc.height=cv.height}const q=cv.width/W;bx.setTransform(q,0,0,q,0,0);bx.clearRect(X-R*1.6,0,R*3.2,Y+R*1.8);bc.style.opacity=m==='groove'?.25:1; // raised arms pass in front of the ball
      bx.save();bx.beginPath();bx.arc(X,Y,R,0,7);bx.clip();bx.fillStyle='#120a24';bx.fillRect(X-R,Y-R,2*R,2*R);const half=Math.PI/ROWS/2*.9;
      for(const[la,lo,hw,ja,jb,h]of TILES){const a=lo+turn,cz=Math.cos(la)*Math.cos(a);if(cz<.03)continue;const pt=(u,v)=>[X+R*Math.cos(v)*Math.sin(u),Y-R*Math.sin(v)],w=hw*.9;
        // where this mirror looks: straight ahead, reflected
        const A=a+ja,B=la+jb,nx=Math.cos(B)*Math.sin(A),ny=Math.sin(B),nz=Math.cos(B)*Math.cos(A),rx=2*nz*nx,ry=2*nz*ny,rz=2*nz*nz-1;let best=0,col='';for(const[x,y,zz,c]of LAMPS){const D=Math.max(0,(rx*x+ry*y+rz*zz)/Math.hypot(x,y,zz)),e=D**12;if(e>best){best=e;col=c}}
        const base=34+120*h*h*(.45+.55*Math.abs(Math.sin(a*2+la*3)))+46*Math.max(0,ry);bx.beginPath();bx.moveTo(...pt(a-w,la-half));bx.lineTo(...pt(a+w,la-half));bx.lineTo(...pt(a+w,la+half));bx.lineTo(...pt(a-w,la+half));bx.closePath();bx.fillStyle=`rgb(${base*(1+.5*Math.max(0,-rx))|0},${base*.72|0},${base*(1.25+.4*Math.max(0,rx))|0})`;bx.fill();if(best>.05){bx.fillStyle=`rgba(${col},${Math.min(1,best*(.85+.5*hit))})`;bx.fill()}}
      const g=bx.createRadialGradient(X-R*.2,Y+R*.1,R*.45,X,Y,R);g.addColorStop(0,'#0000');g.addColorStop(.8,'#0a041844');g.addColorStop(.94,'#7a2bd088');g.addColorStop(1,'#59e4ffcc');bx.fillStyle=g;bx.fillRect(X-R,Y-R,2*R,2*R);bx.restore();
      const hot=TILES[Math.floor(t*2.2)%TILES.length],px=X+R*.62*Math.sin(hot[1]*3),py=Y+R*(.25+.5*hot[5]),gl=R*(.14+.22*hit)*Math.abs(Math.sin(t*2.2*Math.PI));bx.globalCompositeOperation='lighter';bx.strokeStyle='#fff';bx.lineWidth=Math.max(1,R*.018);bx.beginPath();bx.moveTo(px-gl,py);bx.lineTo(px+gl,py);bx.moveTo(px,py-gl);bx.lineTo(px,py+gl);bx.stroke();bx.globalCompositeOperation='source-over'}
    // its light on the walls and over the crowd: spots in rows that travel all together, wide and faster far from the ball
    for(let r=0;r<6;r++)for(let k=0;k<9;k++){const a=((k/9*Math.PI*2+turn*2+r*.37)%(Math.PI*2))-Math.PI;if(Math.abs(a)>1.25)continue;const x=X-W*.32+Math.tan(a)*W*.42,y=Y+R*.7+(r+.4)*H*.135/Math.cos(a*.6);if(x<-20||x>W+20||y>H)continue;const s=W*.011*(1+.9*Math.abs(Math.tan(a)));c.globalAlpha=(.13+.3*hit)*(.6+.4*Math.sin(r*5+k*3));c.fillStyle=['#ffffff',SKY,HOT,SUN][(r+k)%4];c.save();c.translate(x,y);c.rotate(a*.5);c.beginPath();c.ellipse(0,0,s*1.5,s,0,0,7);c.fill();c.restore()}};
  const draw=()=>{
    const{on,n}=beat();if(!on){if(run)stop();return}
    const q=n/4,f=q%1,hit=Math.exp(-f*4.5),rate=N/CLIP,b=performance.now()/1e3*rate;
    if(!run||Math.abs(b-t0)>1e5||b<t0-N){run=true;plan=plan.slice(0,1);t0=Math.ceil(b/N)*N}
    // four seconds of a sign, four seconds of dance: one after the other
    const k=b-t0,turn=Math.floor(k/N),now=k>=0&&turn%2===0,s=move(Math.max(0,now?turn/2:Math.floor(turn/2)+1));
    follow(dance,b,rate);
    if(now&&ready===s&&sign.readyState>2){follow(sign,b,rate);if(!sign.seeking)show(sign)}
    else{show(dance);if(now?ready!==s:k%N>.5){load(s);if(!sign.paused)sign.pause()}}
    box.style.setProperty('--hit',hit.toFixed(3));
    c.clearRect(0,0,W,H);c.globalCompositeOperation='lighter';const L=W+H;
    for(let i=0;i<8;i++){const s=i%2?1:-1,x=s>0?W:0,a=(.2+.65*(.5+.5*Math.sin(q*.35+i*.9)))*Math.PI/2;c.globalAlpha=.12+.5*hit*(Math.floor(q)%2===i%2?1:.25);c.strokeStyle=[HOT,SKY,SUN,HOT][i>>1];c.lineWidth=Math.max(2,W*.005);c.beginPath();c.moveTo(x,H*.04+i*3);c.lineTo(x-s*Math.cos(a)*L,H*.04+Math.sin(a)*L);c.stroke()}
    ball(performance.now()/1e3,hit,shown===sign?ready:'');
    c.globalAlpha=1;c.globalCompositeOperation='source-over'};
  load(move(0));new ResizeObserver(size).observe(cv);size();setInterval(()=>{if(run&&!beat().on)stop()},400);return draw};
// pictures that dance with the music: they load only while the radio plays, change on the beat, and rest when the phone is too slow
window.setupLights=()=>{const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,st=$('stage'),mx=$('mx');let want=!calm,v=null,src=null,i=-1,next=0,slow=0,last=0,n=0,t0=0,load=null;
const lib=()=>load||=new Promise((y,x)=>{const s=document.createElement('script');s.src='visual.js?v=1';s.onload=y;s.onerror=x;document.head.append(s)}),size=()=>{const w=mx.clientWidth,h=mx.clientHeight,q=Math.min(1,480/Math.max(w,h,1));mx.width=Math.round(w*q);mx.height=Math.round(h*q);v?.setRendererSize(mx.width,mx.height)};
const off=()=>{st.classList.remove('mx')};
const start=async()=>{try{await lib();if(!dj.on||!want)return;if(!v||src!==dj.vol){size();const B=butterchurn.default||butterchurn;v=B.createVisualizer(dj.ac,mx,{width:mx.width,height:mx.height,pixelRatio:1});v.connectAudio(dj.vol);src=dj.vol;i=Math.floor(Math.random()*GaiaPictures.length);v.loadPreset(GaiaPictures[i].p,0)}next=performance.now()+4e4;n=0;t0=performance.now();st.classList.add('mx')}catch{want=false;off()}};
const frame=t=>{requestAnimationFrame(frame);if(!dj.on||!want){if(st.classList.contains('mx'))off();return}if(!v||src!==dj.vol){if(!load||src!==dj.vol){src=dj.vol;v=null;start()}return}if(document.hidden||t-last<30||scrollY>st.offsetHeight)return;last=t;v.render();n++;
  if(t-t0>6e3){const f=n/(t-t0)*1e3;n=0;t0=t;if(f<14){if(++slow>1){want=false;off()}}else slow=0}
  if(t>next){next=t+4e4;i=(i+1+Math.floor(Math.random()*(GaiaPictures.length-1)))%GaiaPictures.length;v.loadPreset(GaiaPictures[i].p,5)}};
addEventListener('resize',()=>v&&size());document.addEventListener('fullscreenchange',()=>setTimeout(()=>v&&size(),300));requestAnimationFrame(frame)};
