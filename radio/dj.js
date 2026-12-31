// DJ Gaia as a living avatar: short clips, with club lights around her that follow the beat of the radio.
// Every clip is 4 seconds long and starts and ends in the same pose, so they join without a seam. 31 December, the Architect: she moves in her own natural time, not on the beat; every clip plays at the speed it was made.
window.Club=(cv,beat)=>{
  const c=cv.getContext('2d'),dance=document.getElementById('dv'),sign=document.getElementById('wv'),box=document.getElementById('club');
  const HOT='#ff2e88',SKY='#22d9ff',SUN='#ffe14a',SIGNS=['wave','heart','spin','peace','kiss','groove'],N=8,CLIP=4,url=s=>'dj-'+s+'.mp4?v=6';let W=0,H=0,run=false,t0=0,shown=dance,ready='';
  const size=()=>{const d=Math.min(1.5,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;c.setTransform(d,0,0,d,0,0)};
  // keep the clips in step with each other: a small error is corrected by speed, a big one by a jump
  const follow=(v,b,rate)=>{const D=v.duration;if(!D||!isFinite(D))return;const want=((b%N)+N)%N/N*D;let e=want-v.currentTime;if(e>D/2)e-=D;if(e<-D/2)e+=D;
    if(Math.abs(e)>.3&&!v.seeking){v.currentTime=want;e=0}v.playbackRate=Math.min(3,Math.max(.3,D/N*rate+e*1.6));if(v.paused)v.play().catch(()=>{})};
  const show=v=>{if(v===shown)return;shown=v;dance.classList.toggle('up',v===dance);sign.classList.toggle('up',v===sign)};
  const load=s=>{if(ready===s)return;ready=s;sign.src=url(s);sign.load()};
  const stop=()=>{run=false;dance.pause();sign.pause();show(dance);box.style.removeProperty('--hit');c.clearRect(0,0,W,H)};
  const draw=()=>{
    const{on,n}=beat();if(!on){if(run)stop();return}
    const q=n/4,f=q%1,hit=Math.exp(-f*4.5),rate=N/CLIP,b=performance.now()/1e3*rate;
    if(!run||Math.abs(b-t0)>1e5||b<t0-N){run=true;t0=Math.ceil(b/N)*N}
    // four seconds of a sign, four seconds of dance: one after the other
    const k=b-t0,turn=Math.floor(k/N),now=k>=0&&turn%2===0,s=SIGNS[((now?turn/2:Math.floor(turn/2)+1)%SIGNS.length+SIGNS.length)%SIGNS.length];
    follow(dance,b,rate);
    if(now&&ready===s&&sign.readyState>2){follow(sign,b,rate);if(!sign.seeking)show(sign)}
    else{show(dance);if(now?ready!==s:k%N>.5){load(s);if(!sign.paused)sign.pause()}}
    box.style.setProperty('--hit',hit.toFixed(3));
    c.clearRect(0,0,W,H);c.globalCompositeOperation='lighter';const L=W+H;
    for(let i=0;i<8;i++){const s=i%2?1:-1,x=s>0?W:0,a=(.2+.65*(.5+.5*Math.sin(q*.35+i*.9)))*Math.PI/2;c.globalAlpha=.12+.5*hit*(Math.floor(q)%2===i%2?1:.25);c.strokeStyle=[HOT,SKY,SUN,HOT][i>>1];c.lineWidth=Math.max(2,W*.005);c.beginPath();c.moveTo(x,H*.04+i*3);c.lineTo(x-s*Math.cos(a)*L,H*.04+Math.sin(a)*L);c.stroke()}
    for(let i=0;i<26;i++){const a=i*2.4+q*.12,d=(i%7+1)*W*.09;c.globalAlpha=i%4===Math.floor(q)%4?.5*hit:.08;c.fillStyle=[HOT,SKY,SUN][i%3];c.beginPath();c.ellipse(W*.86+Math.cos(a)*d*1.5,H*.08+Math.abs(Math.sin(a*1.3))*d*1.2,W*.014,W*.01,0,0,7);c.fill()}
    c.globalAlpha=1;c.globalCompositeOperation='source-over'};
  load(SIGNS[0]);new ResizeObserver(size).observe(cv);size();setInterval(()=>{if(run&&!beat().on)stop()},400);return draw};
// pictures that dance with the music: they load only while the radio plays, change on the beat, and rest when the phone is too slow
window.setupLights=()=>{const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,st=$('stage'),mx=$('mx');let want=!calm,v=null,src=null,i=-1,next=0,slow=0,last=0,n=0,t0=0,load=null;
const lib=()=>load||=new Promise((y,x)=>{const s=document.createElement('script');s.src='visual.js?v=1';s.onload=y;s.onerror=x;document.head.append(s)}),size=()=>{const w=mx.clientWidth,h=mx.clientHeight,q=Math.min(1,480/Math.max(w,h,1));mx.width=Math.round(w*q);mx.height=Math.round(h*q);v?.setRendererSize(mx.width,mx.height)};
const off=()=>{st.classList.remove('mx')};
const start=async()=>{try{await lib();if(!dj.on||!want)return;if(!v||src!==dj.vol){size();const B=butterchurn.default||butterchurn;v=B.createVisualizer(dj.ac,mx,{width:mx.width,height:mx.height,pixelRatio:1});v.connectAudio(dj.vol);src=dj.vol;i=Math.floor(Math.random()*GaiaPictures.length);v.loadPreset(GaiaPictures[i].p,0)}next=performance.now()+4e4;n=0;t0=performance.now();st.classList.add('mx')}catch{want=false;off()}};
const frame=t=>{requestAnimationFrame(frame);if(!dj.on||!want){if(st.classList.contains('mx'))off();return}if(!v||src!==dj.vol){if(!load||src!==dj.vol){src=dj.vol;v=null;start()}return}if(document.hidden||t-last<30||scrollY>st.offsetHeight)return;last=t;v.render();n++;
  if(t-t0>6e3){const f=n/(t-t0)*1e3;n=0;t0=t;if(f<14){if(++slow>1){want=false;off()}}else slow=0}
  if(t>next){next=t+4e4;i=(i+1+Math.floor(Math.random()*(GaiaPictures.length-1)))%GaiaPictures.length;v.loadPreset(GaiaPictures[i].p,5)}};
addEventListener('resize',()=>v&&size());document.addEventListener('fullscreenchange',()=>setTimeout(()=>v&&size(),300));requestAnimationFrame(frame)};
