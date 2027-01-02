/* GaiaWave: писмо по звук. 16 тона, 20 знака в секунда, корекция на грешки Рид-Соломон */
(()=>{const EX=new Uint8Array(512),LG8=new Uint8Array(256);let x=1;for(let i=0;i<255;i++){EX[i]=x;LG8[x]=i;x<<=1;if(x&256)x^=0x11d}for(let i=255;i<512;i++)EX[i]=EX[i-255];
const mul=(a,b)=>a&&b?EX[LG8[a]+LG8[b]]:0,div=(a,b)=>a?EX[(LG8[a]+255-LG8[b])%255]:0;
const gen=n=>{let g=[1];for(let i=0;i<n;i++){const r=new Array(g.length+1).fill(0);g.forEach((c,j)=>{r[j]^=c;r[j+1]^=mul(c,EX[i])});g=r}return g};
const rsEnc=(d,n)=>{const g=gen(n),r=new Uint8Array(d.length+n);r.set(d);for(let i=0;i<d.length;i++){const c=r[i];if(c)for(let j=1;j<g.length;j++)r[i+j]^=mul(g[j],c)}r.set(d);return r};
const ev=(p,x)=>p.reduce((y,c)=>mul(y,x)^c,0);
const rsDec=(r,n)=>{const S=[];let bad=0;for(let i=0;i<n;i++){const s=ev([...r],EX[i]);S.push(s);bad|=s}if(!bad)return r.slice(0,r.length-n);
 let C=[1],B=[1],L=0,m=1,b=1;for(let i=0;i<n;i++){let d=S[i];for(let j=1;j<=L;j++)d^=mul(C[j]||0,S[i-j]);if(!d){m++;continue}const T=[...C],k=div(d,b);while(C.length<B.length+m)C.push(0);B.forEach((v,j)=>C[j+m]^=mul(k,v));if(2*L<=i){L=i+1-L;B=T;b=d;m=1}else m++}
 while(C.length&&!C[C.length-1])C.pop();if(L>n/2||C.length-1!==L)return null;const N=r.length,pos=[];for(let i=0;i<N;i++){const X=EX[(255-i)%255];let y=0;for(let j=C.length-1;j>=0;j--)y=mul(y,X)^C[j];if(!y)pos.push(i)}if(pos.length!==L)return null;
 const W=new Array(n).fill(0);for(let i=0;i<n;i++)for(let j=0;j<=Math.min(i,L);j++)W[i]^=mul(S[i-j],C[j]);const o=r.slice();
 for(const p of pos){const Xi=EX[(255-p)%255],X=EX[p];let w=0;for(let j=n-1;j>=0;j--)w=mul(w,Xi)^W[j];let d=0;for(let j=1;j<C.length;j+=2)d^=mul(C[j],j===1?1:EX[(LG8[Xi]*(j-1))%255]);if(!d)return null;o[N-1-p]^=mul(X,div(w,d))}
 for(let i=0;i<n;i++)if(ev([...o],EX[i]))return null;return o.slice(0,N-n)};
const crc=b=>{let c=0xffff;for(const v of b){c^=v<<8;for(let i=0;i<8;i++)c=c&0x8000?(c<<1^0x1021)&65535:c<<1&65535}return c};
let M51=null;const m51=()=>{if(!M51){M51=new Map;const d=new TextDecoder('windows-1251');for(let i=0;i<256;i++)M51.set(d.decode(new Uint8Array([i])),i)}return M51};
const enc=t=>{const m=m51(),a=[...t].map(c=>m.get(c));return a.every(v=>v!==undefined)?[1,...a]:[2,...new TextEncoder().encode(t)]},dec=b=>new TextDecoder(b[0]===1?'windows-1251':'utf-8').decode(b.slice(1));
const PRE=[0,15,0,15,4,11,4,11],F0=1650,DF=150,SY=.05,ON=.04,par=k=>2*Math.ceil(Math.max(10,k*.4)/2),MAX=140;
const syms=t=>{const d=enc(t.trim());if(d.length>MAX)throw Error('long');const c=crc(d),k=Uint8Array.from([...d,c>>8,c&255]),w=rsEnc(k,par(k.length)),n=k.length,h=[n>>4,n&15];return[...PRE,...h,...h,...h,...[...w].flatMap(v=>[v>>4,v&15])]};
const wave=(t,fs)=>{const S=syms(t),n=Math.round(SY*fs),on=Math.round(ON*fs),o=new Float32Array((S.length+4)*n),r=Math.round(.004*fs);let ph=0;S.forEach((s,i)=>{const w=2*Math.PI*(F0+s*DF)/fs,b=(i+2)*n;for(let j=0;j<on;j++){const e=Math.min(1,j/r,(on-j)/r);o[b+j]=.7*e*Math.sin(ph);ph+=w}});return o};
class Rx{constructor(fs,cb){this.fs=fs;this.cb=cb;this.hop=SY/5*fs;this.win=Math.round(.032*fs);this.buf=new Float32Array(0);this.base=0;this.t=0;this.E=[];this.skip=-1;this.co=Array.from({length:16},(_,k)=>2*Math.cos(2*Math.PI*(F0+k*DF)/fs));this.hn=Float32Array.from({length:this.win},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/this.win));this.lv=0}
 push(a){const b=new Float32Array(this.buf.length+a.length);b.set(this.buf);b.set(a,this.buf.length);this.buf=b;let s=0;for(const v of a)s+=v*v;this.lv=Math.sqrt(s/a.length);for(;;){const p=Math.round(this.t*this.hop)-this.base;if(p+this.win>this.buf.length)break;const e=new Float32Array(16);for(let k=0;k<16;k++){let u=0,v=0;const c=this.co[k];for(let i=0;i<this.win;i++){const w=c*u-v+this.buf[p+i]*this.hn[i];v=u;u=w}e[k]=u*u+v*v-c*u*v}this.E.push(e);this.t++}const d=Math.round(this.t*this.hop)-this.base;if(d>0){this.buf=this.buf.slice(d);this.base+=d}this.scan()}
 at(i,s){const e=this.E[i-this.e0()];return e?e[s]:0}e0(){return this.t-this.E.length}
 sc(i){let g=0;for(let j=0;j<8;j++){const e=this.E[i+j*5];let s=1e-9;for(const v of e)s+=v;g+=e[PRE[j]]/s}return g/8}
 best(i){const e=this.E[i];let b=0;for(let k=1;k<16;k++)if(e[k]>e[b])b=k;return b}
 scan(){for(;;){const o=this.e0();if(this.p===undefined){let i=Math.max(0,this.skip-o);for(;i+8*5<this.E.length;i++){const s=this.sc(i);if(s>.42){let b=i,m=s;for(let j=1;j<5&&i+j+36<this.E.length;j++){const q=this.sc(i+j);if(q>m){m=q;b=i+j}}if(i+5+36>=this.E.length){this.skip=o+i;return}this.p=o+b;break}}if(this.p===undefined){this.skip=o+Math.max(0,this.E.length-41);if(this.E.length>120){const c=this.E.length-60;this.E.splice(0,c)}return}}
  const q=this.p-this.e0(),need=(8+6)*5;if(this.E.length<q+need)return;const H=[0,1,2,3,4,5].map(j=>this.best(q+(8+j)*5)),vt=(a,b,c)=>a===b||a===c?a:b===c?b:-1,hi=vt(H[0],H[2],H[4]),lo=vt(H[1],H[3],H[5]),n=hi<0||lo<0?0:hi*16+lo;if(n<4||n>MAX+2){this.skip=this.p+3;this.p=undefined;this.cb?.({st:'idle'});continue}
  const N=n+par(n),all=(14+2*N)*5;if(this.E.length<q+all-4){this.cb?.({st:'rx',k:Math.min(1,(this.E.length-q)/all)});return}
  const w=new Uint8Array(N);for(let j=0;j<N;j++)w[j]=this.best(q+(14+2*j)*5)<<4|this.best(q+(15+2*j)*5);const r=rsDec(w,par(n));let t=null;if(r&&crc(r.slice(0,-2))===(r[n-2]<<8|r[n-1])&&(r[0]===1||r[0]===2))t=dec(r.slice(0,-2));this.skip=this.p+(t===null?8:all-4);this.p=undefined;this.cb?.(t===null?{st:'bad'}:{st:'ok',t})}}}
const GW={wave,Rx,MAX,len:t=>enc(t.trim()).length,secs:t=>syms(t).length*SY};if(typeof module!=='undefined')module.exports=GW;else self.GaiaWave=GW})();
