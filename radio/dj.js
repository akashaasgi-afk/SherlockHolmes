// DJ Gaia as a living avatar: two short clips (dance, wave) that follow the beat of the radio, with club lights around her.
// Each clip is baked so that one beat has a fixed length; the player keeps it on the beat by speeding it up or slowing it down.
window.Club=(cv,beat)=>{
  const c=cv.getContext('2d'),dance=document.getElementById('dv'),wave=document.getElementById('wv'),box=document.getElementById('club');
  const HOT='#ff2e88',SKY='#22d9ff',SUN='#ffe14a';let W=0,H=0,run=false,t0=0,shown=dance;
  const size=()=>{const d=Math.min(1.5,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;c.setTransform(d,0,0,d,0,0)};
  const beats=v=>+v.dataset.beats;
  // keep a clip on the beat: a small error is corrected by speed, a big one by a jump
  const follow=(v,b,rate)=>{const D=v.duration;if(!D||!isFinite(D))return;const N=beats(v),want=((b%N)+N)%N/N*D;let e=want-v.currentTime;if(e>D/2)e-=D;if(e<-D/2)e+=D;
    const base=D/N*rate;if(Math.abs(e)>.35&&!v.seeking){v.currentTime=want;e=0}v.playbackRate=Math.min(3,Math.max(.3,base+e*1.2));if(v.paused)v.play().catch(()=>{})};
  const show=v=>{if(v===shown)return;shown=v;dance.classList.toggle('up',v===dance);wave.classList.toggle('up',v===wave)};
  const stop=()=>{run=false;dance.pause();wave.pause();show(dance);box.style.removeProperty('--hit');c.clearRect(0,0,W,H)};
  const draw=()=>{
    const{on,n,bpm}=beat();if(!on){if(run)stop();return}
    const half=bpm>150?.5:1,q=n/4,b=q*half,f=q%1,hit=Math.exp(-f*4.5),N=beats(wave)||8;
    if(!run){run=true;t0=Math.ceil(b/N)*N}
    // she waves when the music starts and then once every 64 beats, always from the first beat of a bar
    const k=b-t0,w=wave.readyState>1&&k>=0&&k%64<N;
    follow(dance,b,bpm*half/60);if(w)follow(wave,k%64,bpm*half/60);else if(!wave.paused)wave.pause();show(w?wave:dance);
    box.style.setProperty('--hit',hit.toFixed(3));
    c.clearRect(0,0,W,H);c.globalCompositeOperation='lighter';const L=W+H;
    for(let i=0;i<8;i++){const s=i%2?1:-1,x=s>0?W:0,a=(.2+.65*(.5+.5*Math.sin(q*.35+i*.9)))*Math.PI/2;c.globalAlpha=.14+.5*hit*(Math.floor(q)%2===i%2?1:.25);c.strokeStyle=[HOT,SKY,SUN,HOT][i>>1];c.lineWidth=Math.max(2,W*.005);c.beginPath();c.moveTo(x,H*.04+i*3);c.lineTo(x-s*Math.cos(a)*L,H*.04+Math.sin(a)*L);c.stroke()}
    for(let i=0;i<26;i++){const a=i*2.4+q*.12,d=(i%7+1)*W*.09;c.globalAlpha=i%4===Math.floor(q)%4?.5*hit:.08;c.fillStyle=[HOT,SKY,SUN][i%3];c.beginPath();c.ellipse(W*.86+Math.cos(a)*d*1.5,H*.08+Math.abs(Math.sin(a*1.3))*d*1.2,W*.014,W*.01,0,0,7);c.fill()}
    c.globalAlpha=1;c.globalCompositeOperation='source-over'};
  new ResizeObserver(size).observe(cv);size();setInterval(()=>{if(run&&!beat().on)stop()},400);return draw};
