// Gaia's phrases: file name, kind of voice, words
const VOICES={"talk_feel": {"kind": "talk", "text": "Feel the sound", "sec": 0.94},
"whisper_feel": {"kind": "whisper", "text": "Feel the sound", "sec": 1.3},
"choir_feel": {"kind": "choir", "text": "Feel the sound", "sec": 0.94},
"robot_feel": {"kind": "robot", "text": "Feel the sound", "sec": 0.94},
"talk_waves": {"kind": "talk", "text": "Sound waves", "sec": 0.84},
"whisper_waves": {"kind": "whisper", "text": "Sound waves", "sec": 1.22},
"robot_waves": {"kind": "robot", "text": "Sound waves", "sec": 0.84},
"talk_gaia": {"kind": "talk", "text": "Gaia", "sec": 0.53},
"whisper_gaia": {"kind": "whisper", "text": "Gaia", "sec": 0.73},
"talk_dont": {"kind": "talk", "text": "Do not stop", "sec": 0.89},
"whisper_dont": {"kind": "whisper", "text": "Do not stop", "sec": 1.15},
"choir_dont": {"kind": "choir", "text": "Do not stop", "sec": 0.87},
"robot_dont": {"kind": "robot", "text": "Do not stop", "sec": 0.87},
"talk_move": {"kind": "talk", "text": "Move your body", "sec": 0.89},
"whisper_move": {"kind": "whisper", "text": "Move your body", "sec": 1.1},
"choir_move": {"kind": "choir", "text": "Move your body", "sec": 0.89},
"robot_move": {"kind": "robot", "text": "Move your body", "sec": 0.89},
"talk_one": {"kind": "talk", "text": "One planet, one beat", "sec": 1.44},
"whisper_one": {"kind": "whisper", "text": "One planet, one beat", "sec": 1.95},
"robot_one": {"kind": "robot", "text": "One planet, one beat", "sec": 1.44},
"talk_louder": {"kind": "talk", "text": "Louder", "sec": 0.55},
"whisper_louder": {"kind": "whisper", "text": "Louder", "sec": 0.81},
"talk_night": {"kind": "talk", "text": "All night long", "sec": 0.79},
"whisper_night": {"kind": "whisper", "text": "All night long", "sec": 1.22},
"choir_night": {"kind": "choir", "text": "All night long", "sec": 0.8},
"robot_night": {"kind": "robot", "text": "All night long", "sec": 0.8},
"talk_close": {"kind": "talk", "text": "Come closer", "sec": 0.83},
"whisper_close": {"kind": "whisper", "text": "Come closer", "sec": 0.96},
"choir_close": {"kind": "choir", "text": "Come closer", "sec": 0.84},
"robot_bg1": {"kind": "robot", "text": "Усети звука", "sec": 1.08},
"choir_bg1": {"kind": "choir", "text": "Усети звука", "sec": 1.08},
"robot_bg2": {"kind": "robot", "text": "Не спирай", "sec": 0.72},
"choir_bg2": {"kind": "choir", "text": "Не спирай", "sec": 0.72},
"robot_bg3": {"kind": "robot", "text": "Това е Гая", "sec": 0.82},
"choir_bg3": {"kind": "choir", "text": "Това е Гая", "sec": 0.82},
"robot_sw1": {"kind": "robot", "text": "Cheza na mimi", "sec": 1.21},
"choir_sw1": {"kind": "choir", "text": "Cheza na mimi", "sec": 1.21},
"robot_sw2": {"kind": "robot", "text": "Sauti ya dunia", "sec": 1.51},
"choir_sw2": {"kind": "choir", "text": "Sauti ya dunia", "sec": 1.51},
"robot_es1": {"kind": "robot", "text": "Más fuerte", "sec": 0.87},
"choir_es1": {"kind": "choir", "text": "Más fuerte", "sec": 0.87},
"robot_fr1": {"kind": "robot", "text": "Toute la nuit", "sec": 0.69},
"choir_fr1": {"kind": "choir", "text": "Toute la nuit", "sec": 0.69},
"robot_de1": {"kind": "robot", "text": "Immer weiter", "sec": 0.77},
"choir_de1": {"kind": "choir", "text": "Immer weiter", "sec": 0.77}};
if(typeof module!=="undefined")module.exports={VOICES};

// DJ Gaia. Every sound except the voice phrases is calculated here; no recordings of other people.
// The same hour, style and taste always give the same music, so everyone on air hears the same thing.
const BARS=64, MIX=16, STEP=BARS-MIX, HOUR=36e5;     // a track is 64 bars; its last 16 are mixed into the next one
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0};
const F4='x...x...x...x...',BK='....x.......x...',OF='..x...x...x...x.',A16='xxxxxxxxxxxxxxxx',A8='x.x.x.x.x.x.x.x.';
// name, beats a minute, kick, clap or snare, open hat, closed hat, kind of bass, kind of melody, swing, darkness
const STYLES={
  minimal:{n:'Minimal',speed:126,kick:F4,clap:BK,open:OF,hat:A16,bt:'sub',mt:'stab',swing:35,dark:60,mood:'hypnotic'},
  techhouse:{n:'Tech house',speed:127,kick:F4,clap:BK,open:OF,hat:A16,bt:'donk',mt:'stab',swing:45,dark:40,mood:'hypnotic'},
  deep:{n:'Deep house',speed:122,kick:F4,clap:BK,open:OF,hat:'x.xxx.xxx.xxx.xx',bt:'donk',mt:'keys',swing:50,dark:45,mood:'warm'},
  afro:{n:'Afro house',speed:121,kick:F4,clap:'....x..x....x...',open:OF,hat:'xx.xxx.xxx.xxx.x',bt:'sub',mt:'keys',swing:40,dark:35,mood:'warm',perc:80},
  techno:{n:'Techno',speed:135,kick:F4,clap:BK,open:OF,hat:A16,bt:'rumble',mt:'stab',swing:0,dark:75,mood:'dark',grit:45},
  acid:{n:'Acid',speed:131,kick:F4,clap:BK,open:OF,hat:A16,bt:'acid',mt:'none',swing:10,dark:35,mood:'dark',grit:35},
  progressive:{n:'Progressive house',speed:125,kick:F4,clap:BK,open:OF,hat:A16,bt:'roll',mt:'arp',swing:15,dark:45,mood:'warm'},
  trance:{n:'Trance',speed:138,kick:F4,clap:BK,open:OF,hat:A16,bt:'roll',mt:'arp',swing:0,dark:20,mood:'happy'},
  dnb:{n:'Drum and bass',speed:174,kick:'x.........x.....',clap:BK,open:'..............x.',hat:A8,bt:'reese',mt:'keys',swing:0,dark:50,mood:'dark',snare:1},
  breaks:{n:'Breakbeat',speed:132,kick:'x.x.......xx....',clap:'....x..x.x..x..x',open:'......x.......x.',hat:A8,bt:'acid',mt:'stab',swing:20,dark:35,mood:'dark',snare:1},
  electro:{n:'Electro',speed:129,kick:'x..x..x...x..x..',clap:BK,open:'..x.......x.....',hat:A16,bt:'donk',mt:'arp',swing:0,dark:40,mood:'dark',snare:1,voice:'robot'},
  garage:{n:'UK garage',speed:132,kick:'x......x..x.....',clap:BK,open:'..x...x...x...x.',hat:'x.xxx.xxx.xxx.xx',bt:'donk',mt:'keys',swing:75,dark:30,mood:'warm',snare:1}};
const ORDER=['minimal','techhouse','deep','afro','progressive','breaks','electro','garage','acid','trance','techno','dnb'];
const BASE={bass:60,drums:55,echo:45,melody:50,vocal:55,grit:15,perc:45,swing:0,voice:'all'};
const MOOD={dark:[[0,3,7],[0,3,7,10],[0,1,7]],hypnotic:[[0,3,7,10],[0,5,10],[0,7,12,15]],warm:[[0,3,7,10,14],[0,4,7,11],[0,3,7,10]],happy:[[0,4,7,12],[0,5,9,12],[0,4,7,11]]};
const isPat=s=>typeof s==='string'&&/^[x.]{16}$/.test(s);
// Only known fields inside their limits are accepted, wherever the taste comes from
function taste(style,x={}){const s=STYLES[style],o={...BASE,...s};for(const k of['bass','drums','echo','melody','vocal','grit','perc','swing','dark'])if(Number.isFinite(x[k]))o[k]=Math.min(100,Math.max(0,Math.round(x[k])));
  if(Number.isFinite(x.speed))o.speed=Math.min(s.speed+15,Math.max(s.speed-15,Math.round(x.speed)));for(const k of['kick','clap','open','hat','bassline'])if(isPat(x[k]))o[k]=x[k];
  if(MOOD[x.mood])o.mood=x.mood;if(['all','whisper','talk','robot','choir'].includes(x.voice))o.voice=x.voice;return o}

function plan(key,k,p){
  const r=rng(hash(key+'#'+k)),pick=a=>a[Math.floor(r()*a.length)];
  const some=(from,n)=>{const a=[...from],o=[];while(o.length<n&&a.length)o.push(a.splice(Math.floor(r()*a.length),1)[0]);return o.sort((x,y)=>x-y)};
  const bs={sub:()=>some([2,3,5,6,7,10,11,13,14],3+Math.round(p.bass/25)),donk:()=>some([0,3,6,7,10,11,14],4+Math.round(p.bass/50)),rumble:()=>[1,2,3,5,6,7,9,10,11,13,14,15],roll:()=>pick([[2,6,10,14],[2,3,6,7,10,11,14,15]]),acid:()=>some([...Array(16).keys()],10+Math.round(p.bass/25)),reese:()=>pick([[0,6,10],[0,8],[0,3,10]])}[p.bt]();
  const lines=isPat(p.bassline)?[...p.bassline].flatMap((c,i)=>c==='x'?[i]:[]):bs, ch=pick(MOOD[p.mood]);
  const names=Object.keys(VOICES).filter(v=>p.voice==='all'||VOICES[v].kind===p.voice);
  return{k,root:43.65*2**(Math.floor(r()*8)/12),kick:p.bt==='reese'?52:43+r()*5,kd:p.grit>40?.2:.14+r()*.05,bs:lines.length?lines:[0],bn:[0,0,pick([0,3,-2]),pick([0,7,-5]),0,pick([-2,3,5]),12,0],
    ps:some([1,3,4,6,7,9,11,14,15],1+Math.round(p.perc/14)),pf:[0,1,2,3].map(()=>(p.perc>65?170:280)+r()*560),fm:1.3+r()*.9,ch,sn:pick([[0,0,-2,3],[0,-4,3,-2],[0,5,-2,0],[0,-2,-4,-2]]),
    ss:p.mt==='arp'?[...Array(16).keys()].filter(()=>r()<.8):p.mt==='keys'?some([0,3,6,8,10,11,14],3):some([1,3,6,9,10,14],2),ar:[...Array(16)].map(()=>Math.floor(r()*ch.length)+(r()<.3?ch.length:0)),hook:[pick(names),pick(names)],seed:Math.floor(r()*1e9)};
}
// What sounds on one sixteenth note: [sound, volume, side, extra]
function events(t,b,s,p,first,last){
  const out=[],r=rng(t.seed+b*16+s),x=(b+s/16)/MIX,y=(b+s/16-STEP)/MIX,go=first||b>=MIX;
  const hi=(first||x>=1?1:Math.sin(x*Math.PI/2))*(y>0?Math.cos(y*Math.PI/2):1),low=(first||b>=8)&&b<STEP+8,on=k=>p[k][s]==='x';
  if(last){if(s%2===0)out.push(['snare',.12+.02*s,0]);if(s%4===0)out.push(['kick',.8,0]);return out}      // one bar of build-up before a new style
  if(s===0&&b%16===0&&(first||b>=MIX)&&y<0)out.push(['crash',b?.12:.24,0]);
  if(low&&on('kick')&&!(b%8===7&&s>=14))out.push(['kick',.85,0]);
  if(low&&t.bs.includes(s)){const i=t.bs.indexOf(s),a=p.bt==='acid'||p.bt==='donk';out.push(['bass',(.2+.3*p.bass/100)*(a&&r()<.3?1.25:1),0,t.bn[(i+(b%4===3?3:0))%8],500+(100-p.dark)*18*(.5-.5*Math.cos(b*Math.PI/8))+(p.bt==='acid'?500:150)])}
  const d=.55+.8*p.drums/100;
  if(on('open'))out.push(['open',.16*d*hi,.15]);
  if(on('hat'))out.push(['hat',(s%4?.09:.05)*d*hi*(.7+.6*r()),-.25]);
  if(on('clap'))out.push([p.snare?'snare':'clap',(p.snare?.42:.27)*d*hi,0]);
  if(b%8===7&&s>=12&&go)out.push([p.snare?'snare':'clap',.07*(s-10)*d*hi,.2]);
  if(t.ps.includes(s)&&r()<.88){const j=t.ps.indexOf(s)%4;out.push(['perc'+j,(.07+.14*p.perc/100)*hi,j%2?-.5:.5])}
  if(p.mt!=='none'&&t.ss.includes(s)&&(p.mt!=='stab'||b%2===0||r()<.5)){const c=700+(100-p.dark)*32+900*(.5-.5*Math.cos(b*Math.PI/16)),n=t.sn[(b>>1)%4];
    out.push(p.mt==='arp'?['pluck',.17*p.melody/100*hi,r()-.5,[n+t.ch[t.ar[s]%t.ch.length]+(t.ar[s]>=t.ch.length?12:0),c]]:['chord',(p.mt==='keys'?.17:.2)*p.melody/100*hi,.1,[n,c]])}
  // a short phrase that keeps coming back, sometimes chopped
  if(go&&y<0&&t.hook[0]&&hash(t.seed+'v'+(b>>1))%100<p.vocal){const h=t.hook[(b>>3)%2];if(b%2===1&&s===0)out.push(['voice',.5,0,[h,3]]);if(b%8===6&&[8,11,14].includes(s))out.push(['voice',.42,s===11?-.4:.4,[h,.17]])}
  return out;
}
function sounds(R,t,p){
  const r=rng(t.seed),T=2*Math.PI,store={};
  const make=(sec,f)=>{const n=Math.floor(sec*R),d=new Float32Array(n);for(let i=0;i<n;i++)d[i]=f(i/R)*Math.min(1,(n-i)/(.004*R));return d};
  const hiss=(dec,mix)=>{let a=0,c=0;return u=>{const w=r()*2-1;a+=mix*(w-a);const h=w-a;c+=mix*(h-c);return(h-c)*Math.exp(-u/dec)}},saw=v=>2*(v%1)-1;
  let ph=0,l=0,m=0,q=0;const dr=1.5+p.grit/35;
  const recipe={kick:()=>make(.42,u=>{ph+=(t.kick+150*Math.exp(-u/.018)+35*Math.exp(-u/.07))/R;return Math.tanh(dr*Math.sin(T*ph)*Math.exp(-u/t.kd)+(u<.006?.3*(1-u/.006)*Math.sin(T*2400*u):0))*Math.min(1,(.42-u)/.03)}),
    hat:()=>make(.09,hiss(.014,.62)),open:()=>make(.28,hiss(.045,.6)),crash:()=>make(1.8,hiss(.5,.5)),
    clap:()=>make(.25,u=>{l+=.45*((r()*2-1)-l);m+=.12*(l-m);return 2*(l-m)*(u<.011?Math.exp(-u/.012):u<.023?Math.exp(-(u-.011)/.012):Math.exp(-(u-.023)/.07))}),
    snare:()=>make(.24,u=>{q+=.6*((r()*2-1)-q);return Math.tanh(1.6*(.7*Math.sin(T*(185*u+1.1*(1-Math.exp(-u/.02))))*Math.exp(-u/.05)+.8*q*Math.exp(-u/.08)))})};
  const perc=i=>make(.22,u=>Math.sin(T*t.pf[i]*u+2.2*Math.exp(-u/.02)*Math.sin(T*t.pf[i]*t.fm*u))*Math.exp(-u/.05));
  const bass=n=>{const f=t.root*2**(n/12),bt=p.bt,L=bt==='reese'?.62:bt==='rumble'?.13:bt==='acid'?.15:.21,g=u=>Math.min(1,u/.005)*Math.min(1,(L-u)/.02);
    return make(L,bt==='acid'?u=>.6*saw(2*f*u)*g(u):bt==='reese'?u=>.4*(saw(f*.993*u)+saw(f*1.007*u+.3)+Math.sin(T*f*u))*g(u):bt==='donk'?u=>Math.tanh(1.5*Math.sin(T*f*u+2.4*Math.exp(-u/.05)*Math.sin(T*f*2*u))*Math.exp(-u/.2))*g(u):bt==='roll'?u=>.7*(.6*saw(f*u)+.7*Math.sin(T*f*u))*Math.exp(-u/.16)*g(u):u=>Math.tanh(1.3*(Math.sin(T*f*u)+.35*Math.sin(2*T*f*u+.4)+.12*Math.sin(3*T*f*u))*Math.exp(-u/.28))*g(u))};
  const chord=n=>{const k=p.mt==='keys';return make(k?.7:.55,u=>{let x=0;for(const c of t.ch){const f=t.root*4*2**((c+n)/12);if(k)x+=Math.sin(T*f*u+1.6*Math.exp(-u/.12)*Math.sin(T*f*2*u));else for(const z of[.996,1.004])x+=saw(f*z*u+c*.13)}return x*(k?.9:.6)*Math.exp(-u/(k?.2:.11))*Math.min(1,u/.003)})};
  const pluck=n=>{const f=t.root*8*2**(n/12);return make(.3,u=>(saw(f*.997*u)+saw(f*1.003*u+.4))*Math.exp(-u/.09)*Math.min(1,u/.002))};
  return(name,x)=>{const id=name+(x??'');return store[id]??=recipe[name]?.()??(name[0]==='p'&&name!=='pluck'?perc(+name[4]):name==='bass'?bass(x):name==='chord'?chord(x):pluck(x))};
}
// Where we are in the day's program at the time ms
const whereAt=(ms,get,order,force)=>{const h=Math.floor(ms/HOUR),style=force||order(new Date(h*HOUR).getUTCHours()),p=taste(style,get(style)),st=15/p.speed,n=(ms-h*HOUR)/1000/st,bar=Math.floor(n/16),total=Math.floor(3600/st/16);
  return{h,style,p,st,n,bar,k:Math.floor(bar/STEP),key:h+style,last:!force&&bar>=total-1}};
// The mixer. It runs in a worker (a helper beside the page) and calculates finished music ahead of time,
// so a busy or slow phone still has ready sound in stock.
class Mixer{
  constructor(R,vox,from,c){
    Object.assign(this,{R,vox,from,frame:0,live:[],kits:new Map(),next:null,get:s=>c.tastes[s],order:h=>c.order[h],force:c.force});
    this.dl=new Float32Array(2*R);this.dr=new Float32Array(2*R);this.dp=0;this.dn=Math.round(.3*R);this.bz=[0,0,0,0];this.duck=1;this.dk=1e9;this.mg=.8;this.sg=1;
    const w=2*Math.PI*1000/R,al=Math.sin(w)/.8,a0=1+al;this.bp=[al/a0,-2*Math.cos(w)/a0,(1-al)/a0];
    // the room: the same reverb as before, applied to a whole piece at once
    const n=Math.floor(1.4*R),q=rng(5),L=new Float64Array(n),S=new Float64Array(n);for(const d of[L,S])for(let i=0;i<n;i++)d[i]=(q()*2-1)*Math.exp(-i/R/.3);
    let e=0;for(let i=0;i<n;i++)e+=L[i]*L[i]+S[i]*S[i];this.rn=n;this.rs=.3*.00125/Math.sqrt(e/2/n)*44100/R;this.ir=[L,S];this.H={};this.tail=[new Float32Array(n),new Float32Array(n)];
  }
  kit(w,k){const id=w.key+k;if(!this.kits.has(id)){if(this.kits.size>3)this.kits.delete(this.kits.keys().next().value);const t=plan(w.key,k,w.p);this.kits.set(id,{t,o:sounds(this.R,t,w.p)})}return this.kits.get(id)}
  // lay out every sound that starts before `until`
  notes(until){
    let ms=this.next??this.from;
    while(ms<until){const w=whereAt(ms+.01,this.get,this.order,this.force),i=this.next===null?Math.ceil(w.n-1e-6):Math.round(w.n),h0=w.h*HOUR,at=h0+i*w.st*1000,s=((i%16)+16)%16;
      if(at>=h0+HOUR-1){this.next=ms=h0+HOUR;continue}
      if(at>=until&&this.next===null){this.next=at;return}
      w.bar=Math.floor(i/16);w.k=Math.floor(w.bar/STEP);const f=Math.round((at-this.from)/1000*this.R);
      this.set.push([f,Math.round(3*w.st*this.R),.76+w.p.grit/600,.12+w.p.echo/55]);
      const sw=s%2?w.st*w.p.swing/260:0;
      for(const j of[w.k-1,w.k]){const b=w.bar-j*STEP;if(j<0||b>=BARS||(w.last&&j<w.k))continue;const k=this.kit(w,j);for(const e of events(k.t,b,s,w.p,j===0,w.last))this.add(k,e,f+Math.round(sw*this.R),w.p)}
      this.next=ms=at+w.st*1000}
  }
  add(k,[name,vol,pan,x,cut],f,p){
    const v={f,i:0,vol,lp:null,hp:null,rate:1,l:1,r:1,wet:{chord:1,pluck:.8,voice:.45,clap:.3,snare:.12}[name]??(name[0]==='p'?.3:0),bus:name==='kick'||name==='bass'||name==='snare'||name==='voice'?0:1};
    if(name==='voice'){v.b=this.vox[x[0]];if(!v.b)return;const kd=VOICES[x[0]].kind;if(kd==='choir'||kd==='robot'){let q=k.t.root*2/130.81;if(q<.75)q*=2;v.rate=q}v.n=Math.min(Math.floor((v.b.length-1)/v.rate),x[1]<1?Math.round(x[1]*this.R/v.rate):1e9);v.cut=x[1]<1}
    else if(name==='bass'){v.b=k.o('bass',x);v.lp={q:p.bt==='acid'?9:1.5,a:cut*2.2,z:Math.max(120,cut*.6),s:[0,0,0,0]}}
    else if(name==='chord'||name==='pluck'){v.b=k.o(name,x[0]);v.lp={q:2,a:x[1],z:x[1],s:[0,0,0,0]};v.hp=[0,0,0,0]}
    else v.b=k.o(name);
    v.n??=v.b.length;if(pan){const a=(pan+1)*Math.PI/4;v.l=Math.cos(a);v.r=Math.sin(a)}
    if(name==='kick')this.kicks.push(f);this.live.push(v);
  }
  filt(type,f,q){const w=2*Math.PI*Math.min(f,this.R*.49)/this.R,c=Math.cos(w),al=Math.sin(w)/2/10**(q/20),a0=1+al,g=type==='lp'?(1-c)/2:(1+c)/2;return[g/a0,(type==='lp'?2*g:-2*g)/a0,g/a0,-2*c/a0,(1-al)/a0]}
  render(N){
    const R=this.R,F=this.frame,A=[0,1].map(()=>new Float32Array(N)),D=[0,1].map(()=>new Float32Array(N)),E=new Float32Array(N);
    this.set=this.set?.slice(-1)||[];this.kicks=(this.kicks||[]).filter(k=>k>=F);this.notes(this.from+(F+N)/R*1000);this.kicks.sort((a,b)=>a-b);
    const hp=this.filt('hp',200,1),tmp=new Float32Array(N);
    for(const v of this.live){
      const s=Math.max(0,v.f+v.i-F),m=Math.min(N-s,v.n-v.i);if(m<=0)continue;const b=v.b;
      if(v.rate===1)for(let j=0;j<m;j++)tmp[j]=b[v.i+j]*v.vol;else for(let j=0;j<m;j++){const p=(v.i+j)*v.rate,a=p|0;tmp[j]=(b[a]+(b[a+1]-b[a])*(p-a))*v.vol}
      if(v.cut){const e=.004*R;for(let j=Math.max(0,v.n-v.i-Math.ceil(e));j<m;j++)tmp[j]*=(v.n-v.i-j)/e}
      if(v.lp){let[x1,x2,y1,y2]=v.lp.s,c=v.lp.a===v.lp.z?this.filt('lp',v.lp.a,v.lp.q):null;const u=.14*R;
        for(let j=0;j<m;){if(v.lp.a!==v.lp.z)c=this.filt('lp',v.lp.a*(v.lp.z/v.lp.a)**Math.min(1,(v.i+j)/u),v.lp.q);const e=v.lp.a===v.lp.z?m:Math.min(m,j+32-(v.i+j)%32),[b0,b1,b2,a1,a2]=c;
          for(;j<e;j++){const x=tmp[j],y=b0*x+b1*x1+b2*x2-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;tmp[j]=y}}v.lp.s=[x1,x2,y1,y2]}
      if(v.hp){let[x1,x2,y1,y2]=v.hp;const[b0,b1,b2,a1,a2]=hp;for(let j=0;j<m;j++){const x=tmp[j],y=b0*x+b1*x1+b2*x2-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;tmp[j]=y}v.hp=[x1,x2,y1,y2]}
      const[L,S]=v.bus?D:A;for(let j=0;j<m;j++){L[s+j]+=tmp[j]*v.l;S[s+j]+=tmp[j]*v.r}
      if(v.wet)for(let j=0;j<m;j++)E[s+j]+=tmp[j]*v.wet;v.i+=m}
    this.live=this.live.filter(v=>v.i<v.n);
    // the echo, left then right
    let si=0,[x1,x2,y1,y2]=this.bz;const[g,a1,a2]=this.bp,Z=this.dl.length,pl=[Math.cos(.05*Math.PI),Math.sin(.05*Math.PI)],mg=new Float32Array(N),st=this.set;
    for(let j=0;j<N;j++){while(si<st.length&&st[si][0]<=F+j){this.dn=st[si][1];this.mt=st[si][2];this.sg=st[si][3];si++}
      this.mg+=((this.mt??this.mg)-this.mg)*.001;mg[j]=this.mg;const x=E[j]*this.sg;E[j]=x;const y=g*(x-x2)-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;
      const r=(this.dp-this.dn+Z)%Z,l=this.dl[r],q=this.dr[r];this.dl[this.dp]=y+q*.5;this.dr[this.dp]=l;this.dp=(this.dp+1)%Z;
      D[0][j]+=l*pl[0]+q*pl[1];D[1][j]+=l*pl[1]+q*pl[0]}
    this.bz=[x1,x2,y1,y2];this.room(E,D,N);
    // everything soft steps back for a moment under each kick
    let ki=0;const h=Math.round(.02*R),dec=Math.exp(-1/(.08*R));
    for(let j=0;j<N;j++){if(ki<this.kicks.length&&this.kicks[ki]<=F+j){this.dk=0;ki++}const t=this.dk<h?.42:1-(1-this.duck)*dec;this.duck=this.dk<h?this.duck+(t-this.duck)*.03:t;this.dk++;for(const c of[0,1])A[c][j]=(A[c][j]+D[c][j]*this.duck)*mg[j]}
    this.frame+=N;return A;
  }
  room(E,D,N){
    let n=1;while(n<N+this.rn)n*=2;const H=this.H[n]??=(()=>{const re=new Float64Array(n),im=new Float64Array(n);re.set(this.ir[0]);im.set(this.ir[1]);fft(re,im);return[re,im]})();
    const re=new Float64Array(n),im=new Float64Array(n);re.set(E);fft(re,im);for(let i=0;i<n;i++){const a=re[i],b=im[i];re[i]=a*H[0][i]-b*H[1][i];im[i]=-(a*H[1][i]+b*H[0][i])}fft(re,im);
    const k=this.rs/n,T=this.tail,nt=[0,1].map(()=>new Float32Array(this.rn));for(let i=0;i<N+this.rn;i++){const l=re[i]*k+(i<this.rn?T[0][i]:0),r=-im[i]*k+(i<this.rn?T[1][i]:0);if(i<N){D[0][i]+=l;D[1][i]+=r}else{nt[0][i-N]=l;nt[1][i-N]=r}}this.tail=nt;
  }
}
const fft=(re,im)=>{const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
  const c=new Float64Array(n/2),s=new Float64Array(n/2);for(let i=0;i<n/2;i++){c[i]=Math.cos(2*Math.PI*i/n);s[i]=-Math.sin(2*Math.PI*i/n)}
  for(let l=2;l<=n;l*=2){const h=l/2,d=n/l;for(let i=0;i<n;i+=l)for(let k=0,t=0;k<h;k++,t+=d){const a=i+k,b=a+h,x=re[b]*c[t]-im[b]*s[t],y=re[b]*s[t]+im[b]*c[t];re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y}}};
