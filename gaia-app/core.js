/* GaiaSpeak: ядро за съобщения. Един и същ файл работи в апа и в симулацията.
   Път на съобщението: интернет, ако има; иначе от устройство на устройство (телефон до телефон или LoRa радио). */
(function(root){
const MAX=237,HEAD=16,TAG=12,BODY=MAX-HEAD-TAG;            /* байта в един радио пакет */
const TEXT=0,ACK=1,SOS=2,HERE=3;
/* колко секунди пакет от n байта заема ефира (формулата на Semtech за LoRa) */
function airtime(n,sf=11,bw=250e3,cr=1){const ts=2**sf/bw,de=ts>.016?1:0,s=8+Math.max(Math.ceil((8*n-4*sf+28+16)/(4*(sf-2*de)))*(cr+4),0);return(16+4.25+s)*ts}
/* текст: кирилицата се пази с 1 байт на буква вместо с 2, иначе българското съобщение излиза двойно по-дълго */
const dec=new TextDecoder('windows-1251'),tab=new Map;for(let i=0;i<256;i++)tab.set(dec.decode(new Uint8Array([i])),i);
function enc(t){const a=[...t];if(a.every(c=>tab.has(c)))return Uint8Array.from([1,...a.map(c=>tab.get(c))]);const u=new TextEncoder().encode(t),o=new Uint8Array(u.length+1);o.set(u,1);return o}
function decode(b){return b[0]===1?dec.decode(b.subarray(1)):new TextDecoder().decode(b.subarray(1))}
const split=b=>{const o=[];for(let i=0;i<b.length||!i;i+=BODY)o.push(b.slice(i,i+BODY));return o};
function pack(p){const o=new Uint8Array(HEAD+p.b.length),v=new DataView(o.buffer);v.setUint32(0,p.d);v.setUint32(4,p.s);v.setUint32(8,p.id);o[12]=p.k<<4|p.h;o[13]=p.p;o[14]=p.n;o[15]=p.r&255;o.set(p.b,HEAD);return o}
function unpack(o){if(o.length<HEAD)return null;const v=new DataView(o.buffer,o.byteOffset);return{d:v.getUint32(0),s:v.getUint32(4),id:v.getUint32(8),k:o[12]>>4,h:o[12]&15,p:o[13],n:o[14],r:o[15],b:o.slice(HEAD)}}
/* шифър между двама души: само получателят чете; сменен дори един байт се отхвърля */
const iv=p=>{const o=new Uint8Array(12),v=new DataView(o.buffer);v.setUint32(0,p.s);v.setUint32(4,p.id);o[8]=p.p;o[9]=p.k;return o},aad=p=>{const o=new Uint8Array(12),v=new DataView(o.buffer);v.setUint32(0,p.d);v.setUint32(4,p.s);o[8]=p.n;o[9]=p.k;return o};
const C=()=>root.crypto.subtle,pair=()=>C().generateKey({name:'ECDH',namedCurve:'P-256'},false,['deriveKey']),
 shared=(mine,theirs)=>C().deriveKey({name:'ECDH',public:theirs},mine,{name:'AES-GCM',length:256},false,['encrypt','decrypt']),
 seal=async(k,p)=>({...p,b:new Uint8Array(await C().encrypt({name:'AES-GCM',iv:iv(p),additionalData:aad(p),tagLength:96},k,p.b))}),
 open=async(k,p)=>({...p,b:new Uint8Array(await C().decrypt({name:'AES-GCM',iv:iv(p),additionalData:aad(p),tagLength:96},k,p.b))});
class Node{
 constructor(o){Object.assign(this,{id:0,relay:true,hops:3,tries:4,wait:25,life:86400,rnd:Math.random,net:false,onText(){},onState(){}},o);this.q=[];this.seen=new Map;this.parts=new Map;this.out=new Map;this.n=Math.floor(this.rnd()*2**31)}
 send(to,bytes,now,k=TEXT){const id=this.n++>>>0,ps=split(bytes),m={id,to,k,ps,t0:now,left:this.tries,next:now,st:'wait'};this.out.set(id,m);this.tick(now);return id}
 here(now){this.push({d:0xffffffff,s:this.id,id:this.n++>>>0,k:HERE,h:0,p:0,n:1,r:0,b:new Uint8Array(12)},now)}
 push(p,now,delay=0){const pr=p.k===SOS?0:p.k===ACK?1:p.s===this.id?2:p.k===HERE?4:3;this.q.push({p,at:now+delay,pr});this.q.sort((a,b)=>a.pr-b.pr||a.at-b.at)}
 tick(now){for(const[id,m]of this.out){if(m.st==='done')continue;if(now-m.t0>this.life){m.st='lost';this.out.delete(id);this.onState(id,'lost');continue}
   if(now<m.next||!m.left)continue;m.left--;const a=this.tries-m.left;m.next=now+this.wait*Math.max(1,m.ps.length*.8)*a*(1+this.rnd());if(!m.left){m.left=this.tries;m.next=now+900*(1+this.rnd())}   /* не се отказва: пробва пак по-късно */
   m.ps.forEach((b,i)=>this.push({d:m.to,s:this.id,id,k:m.k,h:this.hops,p:i,n:m.ps.length,r:a,b},now));this.onState(id,'air')}}
 next(now){const i=this.q.findIndex(x=>x.at<=now&&(x.pr===0||now>=(this.hush||0)));return i<0?null:this.q[i]}
 took(x){const i=this.q.indexOf(x);if(i>=0)this.q.splice(i,1)}
 hear(p,now){const key=p.s+':'+p.id+':'+p.p+':'+p.k+':'+p.r;if(p.s===this.id)return;if(this.seen.has(key)){if(p.k!==SOS){const i=this.q.findIndex(x=>x.key===key);if(i>=0)this.q.splice(i,1)}return}   /* друг вече го е препредал: мълчим */
  if(p.k===SOS&&this.quiet!==false)this.hush=now+30;this.seen.set(key,now);if(this.seen.size>4000)for(const k of this.seen.keys()){this.seen.delete(k);if(this.seen.size<=3000)break}
  if(p.k===HERE)return;
  if(p.k===ACK&&p.d===this.id){const m=this.out.get(p.id);if(m&&m.st!=='done'){m.st='done';this.out.delete(p.id);this.q=this.q.filter(x=>!(x.p.s===this.id&&x.p.id===p.id));this.onState(p.id,'done',now-m.t0,this.hops-p.h+1)}return}
  if(p.d===this.id||p.d===0xffffffff){const k=p.s+':'+p.id;let m=this.parts.get(k);if(!m)this.parts.set(k,m={g:[],done:0});m.g[p.p]=p.b;
   if(!m.done&&m.g.filter(Boolean).length===p.n){m.done=1;this.onText(p.s,m.g,now,p)}
   if(m.done&&p.d===this.id&&p.p===p.n-1)this.push({d:p.s,s:this.id,id:p.id,k:ACK,h:this.hops,p:0,n:1,r:p.r,b:new Uint8Array(0)},now,.1);
   if(p.d===this.id)return}
  if(this.relay&&p.h>0){this.push({...p,h:p.h-1},now,(this.router?.2:1)+this.rnd()*(this.router?1:4));const x=this.q.find(x=>x.p.s===p.s&&x.p.id===p.id&&x.p.p===p.p&&x.p.k===p.k);if(x)x.key=key}}
}
/* колкото повече хора, толкова по-бърз и по-къс радио режим; над 60 души препредават само покривните станции */
const plan=n=>n<=60?{sf:11,all:true}:n<=150?{sf:9,all:false}:{sf:7,all:false};
root.GaiaCore={plan,MAX,BODY,TEXT,ACK,SOS,HERE,airtime,enc,decode,split,pack,unpack,pair,shared,seal,open,Node};
})(globalThis);
