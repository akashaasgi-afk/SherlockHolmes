
{
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
let lg='en';try{const s=localStorage.getItem('gaia-lang');lg=LANG[s]?s:(LANG[(navigator.language||'en').slice(0,2)]?navigator.language.slice(0,2):'en')}catch{}
let L=LANG[lg],U=L.u;
const X=()=>XT[lg];
const TR='M28 6 52 48H4Z',DN='M28 50 4 8H52Z',KEYS=['earth','air','water','fire','ether'];
const SG={earth:['I',DN+'M10 36H46',27],air:['II',TR+'M10 20H46',42],water:['III',DN,27],fire:['IV',TR,42],ether:['V','M28 4a24 24 0 1 0 .01 0Z',33]};
const IC={earth:'M28 11a8 8 0 0 0-4.6 14.5V29h9.2v-3.5A8 8 0 0 0 28 11ZM25 32.5h6',air:'M23 31a4 4 0 1 1 .01 0M33 31a4 4 0 1 1 .01 0M16 43q1-9 7-9 4 0 5 3 1-3 5-3 6 0 7 9',water:'M18 17h18l-4-4.5M38 24H20l4 4.5',fire:'M23 27v15l13-7.5Z',ether:'M28 27a6.5 6.5 0 1 1 .01 0M16 42q1-12 12-12t12 12'};
const pic=k=>`<svg class="sg" viewBox="0 0 56 56" aria-hidden="true"><path d="${SG[k][1].split('M10')[0]}" opacity=".55"/><path d="${IC[k]}" stroke-width="2.6" stroke-linecap="round" fill="${k==='fire'?'currentColor':'none'}"/></svg>`;
const FN=k=>X().f[KEYS.indexOf(k)];
const E=k=>L.el[KEYS.indexOf(k)];
const sign=k=>`<svg class="sg" viewBox="0 0 56 56" aria-hidden="true"><path d="${SG[k][1]}"/><text x="28" y="${SG[k][2]}">${SG[k][0]}</text></svg>`;
const COL={red:'#ff4d4d',white:'#fff',green:'#4fd67a',blue:'#4aa8ff'};
const PPL=[['ana','Ana','green',[23.3,42.7]],['juma','Juma','white',[39.5,-6.3]],['leo','Leo','blue',[-.1,51.5]],['mei','Mei','green',[99,18.8]],['rosa','Rosa','red',[-72,-13.5]],['sam','Sam','white',[-121,44]],['nia','Nia','blue',[36.8,-1.3]]].map(([id,n,l,g],i)=>({id,n,l,g,i,get w(){return L.ppl[i][0]},get d(){return L.ppl[i][1]},get t(){return L.ppl[i][2]}}));
/* Камери: броят по места е от каталозите на Globescope и Windy; точките в кръга са разпръснати за вид. */
const CAMS=[['Florida',-81.6,28.2,5000,2],['Georgia',-83.5,32.8,4300,1.6],['California',-119.8,36.8,3600,3.4],['Italia',12.3,43,3198,3],['Österreich',13.5,47.5,3095,1.6],['Deutschland',10.3,51,2779,2.6],['Suomi',26,63,2300,3],['Ontario',-80,44.6,1700,2.6],['Hong Kong',114.15,22.35,1010,.5],['Norge',9.5,61.5,900,3],['London',-.1,51.5,890,.6],['Idaho',-114.5,44.2,730,2],['Alberta',-113.8,52.6,350,2.4],['New Zealand',174.5,-39.5,310,2.4]];
let sd=7;const rnd=()=>(sd=sd*16807%2147483647)/2147483647,gau=()=>Math.sqrt(-2*Math.log(rnd()+1e-9))*Math.cos(6.283*rnd());
const CPT=CAMS.flatMap(([n,x,y,c,s])=>Array.from({length:Math.round(c/22)},()=>[x+gau()*s*.55/Math.cos(y*.01745),y+gau()*s*.5]));
const LK=['people','good','storm','war','cam','sun'],ON={people:1,good:1,storm:0,war:0,cam:0,sun:1};
const PT={good:['#ff7a33',[[12,42],[77,13],[-58,-34],[139,36],[30,-26]]],storm:['#a9d8ff',[[-60,18],[128,16],[88,15]]],war:['#ff9aa2',[[36,48.5],[30,14],[44,15]]]};
$('lp').onchange=e=>{ON[e.target.id.slice(2)]=+e.target.checked;dirty=1};
$('lb').onclick=()=>{const h=$('lp').hidden=!$('lp').hidden;$('lb').setAttribute('aria-expanded',!h)};
$('radio').onclick=e=>{const b=e.currentTarget,on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);$('rt').textContent=on?L.on:L.radio};
const NEED={en:'I need',bg:'Трябва ми',es:'Necesito',sw:'Nahitaji'};
function nt(t){$('nt').firstElementChild.textContent=t;$('nt').setAttribute('font-size',Math.min(54,300/Math.max(4,t.length)));$('need').setAttribute('aria-label',t)}
function setLang(k){lg=k;L=LANG[k];U=L.u;try{localStorage.setItem('gaia-lang',k)}catch{}document.documentElement.lang=k;
 $('lg').textContent=k.toUpperCase();$('lg').setAttribute('aria-label',U.lang);$('lb').textContent=L.layers;$('rt').textContent=$('radio').getAttribute('aria-pressed')==='true'?L.on:L.radio;
 if(!ring)nt(NEED[k]);$('sol').textContent=zoom<.3?X().e:X().s;$('note').textContent=self.__RT&&/^gaia-app\./.test(location.hostname)?RT[k].jp:U.note;$('pc').hidden=true;
 $('lp').innerHTML=LK.map((q,i)=>`<label><input type="checkbox" id="l-${q}" ${ON[q]?'checked':''}>${L.lay[i]}</label>`).join('');
 $('dock').innerHTML=KEYS.map(q=>`<button data-go="${q}" style="--c:var(--${q})" aria-label="${FN(q)}">${pic(q)}${FN(q)}</button>`).join('');lit();sky()}

/* Земята: истинска снимка на NASA върху кълбо, със слънцето там, където е в момента */
const cv=$('cv'),cx=cv.getContext('2d'),glc=$('gl'),gl=glc.getContext('webgl2',{alpha:true,premultipliedAlpha:true}),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=0,H=0,Q=1,land=null,rot=[-22,-20],zoom=1,idle=0,dirty=1,ready=0,loc={};const ptr=new Map();
const stars=Array.from({length:150},()=>[rnd(),rnd(),rnd()]);
const size=()=>{const r=cv.getBoundingClientRect();Q=Math.min(devicePixelRatio||1,2);W=r.width;H=r.height;for(const c of[cv,glc]){c.width=W*Q;c.height=H*Q}cx.setTransform(Q,0,0,Q,0,0);dirty=1};
const ro=new ResizeObserver(size);ro.observe(cv);
if(gl){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},P=gl.createProgram();
 gl.attachShader(P,sh(gl.VERTEX_SHADER,`#version 300 es
in vec2 p;void main(){gl_Position=vec4(p,0,1);}`));
 gl.attachShader(P,sh(gl.FRAGMENT_SHADER,`#version 300 es
precision highp float;uniform vec2 c,o;uniform float R,day;uniform vec3 sun;uniform sampler2D D,N;out vec4 f;
void main(){vec2 q=vec2(gl_FragCoord.x-c.x,gl_FragCoord.y-c.y)/R;float r=dot(q,q);
if(r>1.){float a=exp(-(sqrt(r)-1.)*16.)*.55;f=vec4(vec3(.33,.66,1.)*a,a*.8);return;}
float z=sqrt(1.-r),sp=sin(o.y),cp=cos(o.y);float la=asin(clamp(z*sp+q.y*cp,-1.,1.)),lo=o.x+atan(q.x,z*cp-q.y*sp);
vec3 n=vec3(cos(la)*cos(lo),cos(la)*sin(lo),sin(la));vec2 uv=vec2(fract(lo/6.2831853+.5),.5-la/3.14159265);
float l=max(0.,log2(float(textureSize(D,0).x)/(6.2831853*R)));vec3 d=textureLod(D,uv,l).rgb,k=textureLod(N,uv,max(0.,l-1.)).rgb;
float s=dot(n,sun),t=mix(1.,smoothstep(-.12,.22,s),day);d=pow(d,vec3(.82))*1.18;
float sea=smoothstep(.02,.16,d.b-max(d.r,d.g));vec3 v=vec3(cos(o.y)*cos(o.x),cos(o.y)*sin(o.x),sin(o.y));
float g=pow(max(dot(reflect(-sun,n),v),0.),24.)*sea*day*.5;
vec3 col=mix(d*vec3(.17,.2,.28)+pow(k,vec3(1.35))*2.1*vec3(1.,.84,.55),d*mix(1.,.55+.6*max(s,0.),day)+g,t);
col+=vec3(.25,.55,1.)*pow(1.-z,3.)*(.25+.6*t);f=vec4(col,1.);}`));
 gl.linkProgram(P);gl.useProgram(P);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(P,0,'p');gl.vertexAttribPointer(gl.getAttribLocation(P,'p'),2,gl.FLOAT,false,0,0);gl.enableVertexAttribArray(gl.getAttribLocation(P,'p'));
 for(const n of['c','o','R','day','sun','D','N'])loc[n]=gl.getUniformLocation(P,n);
 const tex=(u,i)=>{const im=new Image;im.onload=()=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.uniform1i(loc[i?'N':'D'],i);ready++;dirty=1};im.src=u};const big=()=>{tex('day.jpg',0);tex('night.jpg',1)};let nb=0;for(const[u,i]of[['day-s.webp',0],['night-s.webp',1]]){tex(u,i);}setTimeout(big,900)}
fetch('land.json').then(r=>r.json()).then(j=>{land=topojson.feature(j,j.objects.land);dirty=1}).catch(()=>{});
const sunAt=()=>{const d=new Date,n=(d-Date.UTC(2000,0,1,12))/864e5,g=(357.529+.98560028*n)*.0174533,q=280.459+.98564736*n,l=(q+1.915*Math.sin(g)+.02*Math.sin(2*g))*.0174533,e=.40909,ra=Math.atan2(Math.cos(e)*Math.sin(l),Math.cos(l)),de=Math.asin(Math.sin(e)*Math.sin(l)),gm=(18.697374558+24.06570982441908*n)%24*15*.0174533,lo=ra-gm;return[Math.cos(de)*Math.cos(lo),Math.cos(de)*Math.sin(lo),Math.sin(de)]};
/* Планетите: елементи на орбитите от JPL (NASA), валидни 1800-2050; ъглите са истински, разстоянията са свити, за да се съберат */
const EL=`0.38709927 0.20563593 7.00497902 252.2503235 77.45779628 48.33076593 3.7e-7 1.906e-5 -0.00594749 149472.67411175 0.16047689 -0.12534081
0.72333566 0.00677672 3.39467605 181.9790995 131.60246718 76.67984255 3.9e-6 -4.107e-5 -0.0007889 58517.81538729 0.00268329 -0.27769418
1.00000261 0.01671123 -0.00001531 100.46457166 102.93768193 0 5.62e-6 -4.392e-5 -0.01294668 35999.37244981 0.32327364 0
1.52371034 0.0933941 1.84969142 -4.55343205 -23.94362959 49.55953891 1.847e-5 7.882e-5 -0.00813131 19140.30268499 0.44441088 -0.29257343
5.202887 0.04838624 1.30439695 34.39644051 14.72847983 100.47390909 -0.00011607 -0.00013253 -0.00183714 3034.74612775 0.21252668 0.20469106
9.53667594 0.05386179 2.48599187 49.95424423 92.59887831 113.66242448 -0.0012506 -0.00050991 0.00193609 1222.49362201 -0.41897216 -0.28867794
19.18916464 0.04725744 0.77263783 313.23810451 170.9542763 74.01692503 -0.00196176 -4.397e-5 -0.00242939 428.48202785 0.40805281 0.04240589
30.06992276 0.00859048 1.77004347 -55.12002969 44.96476227 131.78422574 0.00026291 5.105e-5 0.00035372 218.45945325 -0.32241464 -0.00508664`.split('\n').map(l=>l.split(' ').map(Number)),D2=Math.PI/180;
const helio=ms=>{const T=(ms/864e5+2440587.5-2451545)/36525;return EL.map(e=>{const[a,c,I,Lo,w,O]=[0,1,2,3,4,5].map(i=>e[i]+e[i+6]*T),M=((Lo-w)%360)*D2;let x=M;for(let i=0;i<9;i++)x-=(x-c*Math.sin(x)-M)/(1-c*Math.cos(x));
 const u=a*(Math.cos(x)-c),v=a*Math.sqrt(1-c*c)*Math.sin(x),p=(w-O)*D2,o=O*D2,i=I*D2,cp=Math.cos(p),sp=Math.sin(p),co=Math.cos(o),so=Math.sin(o),ci=Math.cos(i),si=Math.sin(i);
 return[(cp*co-sp*so*ci)*u+(-sp*co-cp*so*ci)*v,(cp*so+sp*co*ci)*u+(-sp*so+cp*co*ci)*v,sp*si*u+cp*si*v]})};
const mlon=ms=>{const d=ms/864e5+2440587.5-2451545;return(218.316+13.176396*d+6.289*Math.sin((134.963+13.064993*d)*D2))*D2};
let HP=helio(Date.now()),spin=.6,tilt=.7,zt=0,pick=-1,pp=[];setInterval(()=>HP=helio(Date.now()),2000);
const PR=[3.5,6,0,5,13,11,8,8],mimg=new Image;mimg.src='moon.webp';
const SPR=PR.map((_,i)=>{const c=document.createElement('canvas');c.width=c.height=96;const g=c.getContext('2d'),B=[['#8f8a84'],['#e9d3a0','#f6e7c2','#dcbf86','#f0dcae'],['#2f7fd0'],['#c8643a','#b9552f','#d47a4b','#a84a2a'],['#d9b48c','#f1e2c6','#b9825a','#f4e9d4','#c99a70','#ecd9ba','#a8714b','#e7cfad'],['#e8cf96','#f4e4b8','#dcbd7e','#efdba6'],['#a9e4ea','#b8ecf0'],['#3e66e0','#4f7bf0','#3457c9']][i];
 const gr=g.createLinearGradient(0,0,0,96);B.forEach((k,n)=>gr.addColorStop(B.length>1?n/(B.length-1):0,k));g.fillStyle=gr;g.fillRect(0,0,96,96);
 if(i===4){for(let y=6;y<96;y+=7){g.fillStyle=y%2?'#8d5a3a44':'#fff6e044';g.fillRect(0,y,96,2)}g.fillStyle='#b8452a';g.beginPath();g.ellipse(64,62,11,6,0,0,7);g.fill()}
 if(i===3){g.fillStyle='#6e2f1c66';for(const[x,y,w,h]of[[30,52,20,7],[62,44,16,9],[50,66,24,6]]){g.beginPath();g.ellipse(x,y,w,h,.3,0,7);g.fill()}g.fillStyle='#fff';g.beginPath();g.ellipse(48,3,17,6,0,0,7);g.fill()}
 if(i===7){g.fillStyle='#ffffff55';g.fillRect(20,34,34,3);g.fillRect(46,60,26,2)}return c});
function planet(i,x,y,r,sx,sy){cx.save();const ring=f=>{cx.save();cx.translate(x,y);cx.rotate(-.35);cx.scale(1,.34);cx.beginPath();cx.arc(0,0,r*1.85,f?0:Math.PI,f?Math.PI:2*Math.PI);cx.lineWidth=r*.62;cx.strokeStyle='#d8c08acc';cx.stroke();cx.beginPath();cx.arc(0,0,r*1.9,f?0:Math.PI,f?Math.PI:2*Math.PI);cx.lineWidth=r*.07;cx.strokeStyle='#5a4a2c';cx.stroke();cx.restore()};
 if(i===5)ring(0);cx.save();cx.beginPath();cx.arc(x,y,r,0,7);cx.clip();cx.drawImage(i?SPR[i]:mimg.complete&&mimg.width?mimg:SPR[0],x-r,y-r,2*r,2*r);
 const a=Math.atan2(sy-y,sx-x),g=cx.createRadialGradient(x+Math.cos(a)*r*.6,y+Math.sin(a)*r*.6,r*.3,x+Math.cos(a)*r*.3,y+Math.sin(a)*r*.3,r*1.5);g.addColorStop(0,'#0000');g.addColorStop(.55,'#0003');g.addColorStop(1,'#000d');cx.fillStyle=g;cx.fillRect(x-r,y-r,2*r,2*r);cx.restore();if(i===5)ring(1);cx.restore()}
const eNow=()=>{const u=Math.max(0,Math.min(1,(Math.log(.8)-Math.log(zoom))/(Math.log(.8)-Math.log(.07))));return u*u*(3-2*u)};
function space(e){const S=W*.46,c=[W/2,CY()],F=a=>.13+.87*Math.log(a/.3)/Math.log(100.9),sol=p=>{const a=Math.atan2(p[1],p[0])+spin,q=F(Math.hypot(p[0],p[1]))*S;return[c[0]+Math.cos(a)*q,c[1]-Math.sin(a)*q*tilt]},mix=(a,b)=>[a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e];
 const E0=HP[2],R0=Math.min(W*.47,H*.29),used=[],hw=W/2-20,up=H*.42-136,dn=R0+40,cl=Math.sqrt(Math.max(0,(R0*1.09)**2-hw*hw)),sky=p=>{const a=Math.atan2(p[1]-E0[1],p[0]-E0[0])+spin,x=Math.cos(a),y=-Math.sin(a),k=Math.min(hw/Math.abs(x||1e-6),(y<0?up:dn)/Math.abs(y||1e-6));let q=[x*k,y*k];if(Math.abs(q[0])>hw-1&&Math.abs(q[1])<cl)q[1]=q[1]<0?-cl:cl;
  while(used.some(o=>Math.hypot(o[0]-q[0],o[1]-q[1])<36))q=[q[0],q[1]+(q[1]<0?-37:37)];used.push(q);return[c[0]+q[0],c[1]+q[1]]};
 const sa=Math.atan2(-E0[1],-E0[0])+spin,sun=mix([c[0]+Math.cos(sa)*W*1.5,c[1]-Math.sin(sa)*W*1.5],c);
 return{e,c,S,F,sun,earth:mix(c,sol(E0)),pl:HP.map((p,i)=>i===2?null:mix(sky(p),sol(p)))}}
function drawSpace(q,R,t){const{e,c,S,F,sun}=q;
 if(e>.05){for(const k of EL){cx.beginPath();const a=F(k[0])*S;cx.ellipse(c[0],c[1],a,a*tilt,0,0,7);cx.strokeStyle='#9cc7e0';cx.globalAlpha=.34*e;cx.lineWidth=1;cx.stroke()}cx.globalAlpha=e;
  const r=17+(still?0:Math.sin(t/700)*.8),g=cx.createRadialGradient(sun[0],sun[1],r*.5,sun[0],sun[1],r*4.2);g.addColorStop(0,'#ffd873');g.addColorStop(.25,'#ff9d2e99');g.addColorStop(1,'#ff7a0000');cx.fillStyle=g;cx.beginPath();cx.arc(sun[0],sun[1],r*4.2,0,7);cx.fill();
  const h=cx.createRadialGradient(sun[0]-4,sun[1]-4,2,sun[0],sun[1],r);h.addColorStop(0,'#fffbe6');h.addColorStop(.6,'#ffdb6b');h.addColorStop(1,'#ff9a1f');cx.fillStyle=h;cx.beginPath();cx.arc(sun[0],sun[1],r,0,7);cx.fill();cx.globalAlpha=1}
 pp=[];const near=Math.max(0,Math.min(1,(1.2-zoom)/.16));if(near)q.pl.forEach((p,i)=>{if(!p)return;const r=PR[i]*(1.3-.3*e);if(e<.9&&Math.hypot(p[0]-q.earth[0],p[1]-q.earth[1])<R*.98)return;cx.globalAlpha=near;planet(i,p[0],p[1],r,...sun);cx.globalAlpha=1;pp.push([i,p[0],p[1],r])});
 if(zoom<.62&&mimg.width){const a=mlon(Date.now())+spin,d=R*2.1+3,r=Math.max(2.4,R*.27);cx.globalAlpha=Math.min(1,(.62-zoom)*6);cx.drawImage(mimg,q.earth[0]+Math.cos(a)*d-r,q.earth[1]-Math.sin(a)*d*tilt-r,2*r,2*r);cx.globalAlpha=1}
 if(e>.75){cx.globalAlpha=(e-.75)*4;cx.font='600 13px Commissioner,sans-serif';cx.textAlign='center';const pl=[];for(const[i,x,y,r]of pp.concat([[2,...q.earth,R]])){let yy=y+(y<c[1]?-r-9:r+18);while(pl.some(o=>Math.abs(o[0]-x)<58&&Math.abs(o[1]-yy)<15))yy+=y<c[1]?-15:15;pl.push([x,yy]);cx.lineWidth=4;cx.strokeStyle='#02090d';cx.strokeText(X().pl[i],x,yy);cx.fillStyle=i===2?'#7fd0ff':'#fff';cx.fillText(X().pl[i],x,yy)}cx.globalAlpha=1}
 if(pick>=0){const k=pp.find(o=>o[0]===pick);if(k){cx.beginPath();cx.arc(k[1],k[2],k[3]+7,0,7);cx.strokeStyle='#fff';cx.lineWidth=2;cx.stroke()}}}
let inSol=null;
function mode(e){const on=e>.6;if(on===inSol)return;inSol=on;$('sol').setAttribute('aria-pressed',on);$('sol').textContent=on?X().e:X().s;$('lb').parentNode.style.visibility=on?'hidden':'';$('pc').hidden=true;pick=-1;if(!ring)sky()}
function sky(){const h=$('hint');h.hidden=!inSol;h.style.top='128px';if(inSol)h.innerHTML=`<p>${new Date().toLocaleString(lg==='en'?'en-GB':lg,{day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'})}<br>${X().n}</p>`}
const pr=d3.geoOrthographic().clipAngle(90),path=d3.geoPath(pr,cx),RA=()=>Math.min(W*.47,H*.29)*zoom,CY=()=>{const a=H*.42,b=Math.max(a,238+W*.46*tilt);return a+(b-a)*eNow()};let EP=[0,0];
const vis=g=>!!g&&d3.geoDistance(g,[-rot[0],-rot[1]])<1.5;
function draw(t){requestAnimationFrame(draw);if(!W||!$('sheet').hidden||!$('city').hidden)return;
 if(!ptr.size&&t>idle&&!still&&zoom<1.6)rot[0]+=.05;
 if(zt){zoom*=(zt/zoom)**(still?1:.07);if(Math.abs(Math.log(zt/zoom))<.02){zoom=zt;zt=0}}
 const R=RA(),e=eNow(),q0=space(e);EP=q0.earth;mode(e);if(e>.9&&!ptr.size&&!still)spin+=.0006;if(e<.02)spin+=(.6-Math.atan2(Math.sin(spin),Math.cos(spin)))*.05+Math.atan2(Math.sin(spin),Math.cos(spin))-spin;pr.scale(R).translate(EP).rotate(rot);cx.clearRect(0,0,W,H);
 cx.fillStyle='#fff';for(const s of stars){const x=s[0]*W,y=s[1]*H;if(Math.hypot(x-EP[0],y-EP[1])>R*1.06){cx.globalAlpha=.2+.6*s[2];cx.fillRect(x,y,s[2]>.8?2:1,s[2]>.8?2:1)}}cx.globalAlpha=1;
 if(gl&&ready>=2){gl.viewport(0,0,glc.width,glc.height);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform2f(loc.c,EP[0]*Q,(H-EP[1])*Q);gl.uniform2f(loc.o,-rot[0]*.0174533,-rot[1]*.0174533);gl.uniform1f(loc.R,R*Q);gl.uniform1f(loc.day,ON.sun*(1-e*.9));gl.uniform3fv(loc.sun,sunAt());gl.drawArrays(gl.TRIANGLES,0,3)}
 else{cx.beginPath();path({type:'Sphere'});cx.fillStyle='#0b4a63';cx.fill();if(land){cx.beginPath();path(land);cx.fillStyle='#7fae6b';cx.fill()}}
 drawSpace(q0,R,t);if(zoom<.6)return;
 if(ON.cam){cx.fillStyle='#ffe08a';const z=Math.max(1.4,Math.min(3,zoom*1.2));for(const g of CPT)if(vis(g)){const p=pr(g);cx.fillRect(p[0]-z/2,p[1]-z/2,z,z)}
  if(zoom>1.3){cx.font='600 13px Commissioner,sans-serif';cx.textAlign='center';const pl=[];for(const c of CAMS)if(vis([c[1],c[2]])){const p=pr([c[1],c[2]]),s=c[0]+' '+c[3].toLocaleString(lg);if(pl.some(o=>Math.abs(o[0]-p[0])<110&&Math.abs(o[1]-p[1])<17))continue;pl.push(p);cx.lineWidth=4;cx.strokeStyle='#02090d';cx.strokeText(s,p[0],p[1]-12);cx.fillStyle='#fff';cx.fillText(s,p[0],p[1]-12)}}}
 for(const k in PT)if(ON[k])for(const g of PT[k][1])if(vis(g)){const p=pr(g);cx.beginPath();cx.rect(p[0]-4,p[1]-4,8,8);cx.fillStyle=PT[k][0];cx.fill();cx.strokeStyle='#02090d';cx.lineWidth=1.5;cx.stroke()}
 if(ON.people)for(const q of PPL)if(vis(q.g)){const p=pr(q.g),w=Math.abs((t/1400+q.g[0])%1);if(!still){cx.beginPath();cx.arc(p[0],p[1],7+w*(q.l==='red'?20:10),0,7);cx.strokeStyle=COL[q.l];cx.globalAlpha=1-w;cx.lineWidth=2;cx.stroke();cx.globalAlpha=1}
  cx.beginPath();cx.arc(p[0],p[1],7,0,7);cx.fillStyle=COL[q.l];cx.fill();cx.strokeStyle='#02090d';cx.lineWidth=2;cx.stroke()}}
requestAnimationFrame(draw);
/* влачене и увеличаване: едно и също за Земята и за града */
function gest(el,map,pan,zm,tap){let pinch=0,moved=0;
 el.onpointerdown=e=>{el.setPointerCapture(e.pointerId);map.set(e.pointerId,[e.clientX,e.clientY]);moved=0;pinch=0};
 el.onpointermove=e=>{const a=map.get(e.pointerId);if(!a)return;const dx=e.clientX-a[0],dy=e.clientY-a[1];moved+=Math.abs(dx)+Math.abs(dy);map.set(e.pointerId,[e.clientX,e.clientY]);
  if(map.size===2){const [p,q]=[...map.values()],d=Math.hypot(p[0]-q[0],p[1]-q[1]);if(pinch)zm(d/pinch);pinch=d}else pan(dx,dy)};
 el.onpointerup=el.onpointercancel=e=>{map.delete(e.pointerId);if(tap&&moved<8&&e.type==='pointerup')tap(e);idle=performance.now()+4000};
 el.addEventListener('wheel',e=>{e.preventDefault();zm(e.deltaY<0?1.15:.87);idle=performance.now()+4000},{passive:false})}
gest(cv,ptr,(dx,dy)=>{if(eNow()>.5){spin-=dx*.006;tilt=Math.max(.3,Math.min(1,tilt+dy*.003));return}rot[0]+=dx*.3/zoom;rot[1]=Math.max(-85,Math.min(85,rot[1]-dy*.3/zoom))},f=>{zt=0;zoom=Math.max(.045,zoom*f);if(zoom>7){zoom=6;ptr.clear();openCity()}},e=>{
 const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let b=null,m=26;
 if(eNow()>.5||pp.some(o=>Math.hypot(o[1]-x,o[2]-y)<o[3]+8)){let n=30;pick=-1;for(const o of pp){const d=Math.hypot(o[1]-x,o[2]-y);if(d<n){n=d;pick=o[0]}}$('pc').hidden=pick<0||inSol;if(inSol&&pick<0)sky();if(pick>=0){const a=HP[pick],g=HP[2],d=Math.hypot(a[0]-g[0],a[1]-g[1],a[2]-g[2])*149.5978707;(inSol?$('hint'):$('pc')).innerHTML=`<h3>${X().pl[pick]}</h3><p>${X().d(d.toLocaleString(lg,{maximumFractionDigits:d<300?1:0}),Math.round(d/17.987547))}</p>`}return}pick=-1;
 if(ON.people)for(const q of PPL)if(zoom>.6&&vis(q.g)){const p=pr(q.g),d=Math.hypot(p[0]-x,p[1]-y);if(d<m){m=d;b=q}}
 let c=null;if(!b&&ON.cam){let n=34;for(const k of CAMS)if(vis([k[1],k[2]])){const p=pr([k[1],k[2]]),d=Math.hypot(p[0]-x,p[1]-y);if(d<n){n=d;c=k}}}
 $('pc').hidden=!b&&!c;
 if(b)$('pc').innerHTML=`<h3>${b.n}, ${b.w}</h3><p>${L.lo[b.l]}. ${b.t}</p><div class="row"><button class="pill" data-chat="${b.id}">${U.write}</button><button class="pill" data-call="${b.id}">${U.call}</button></div>`;
 else if(c)$('pc').innerHTML=`<h3>${c[0]}</h3><p>${c[3].toLocaleString(lg)} ${U.camT}</p>`});

/* Улици и маршрут: истински данни от OpenStreetMap, пътят се смята тук */
let C=null,cs={x:0,y:0,k:.3},rt=null,pos=null,tm=0;const cptr=new Map(),MX=.6144;
async function loadCity(){if(C)return C;const j=await(await fetch('city.json')).json(),P=(a,c)=>{const p=new Path2D;for(const w of a){for(let i=0;i<w.length;i+=2)i?p.lineTo(w[i]*MX,-w[i+1]):p.moveTo(w[i]*MX,-w[i+1]);if(c)p.closePath()}return p};
 const N=j.nodes,nx=i=>N[2*i]*MX,ny=i=>-N[2*i+1],adj=Array.from({length:N.length/2},()=>[]);
 const byK=[[],[],[],[],[],[]];j.roads.forEach((r,ri)=>{byK[r[0]].push(r[3].flatMap(i=>[N[2*i],N[2*i+1]]));for(let i=1;i<r[3].length;i++){const a=r[3][i-1],b=r[3][i],d=Math.hypot(nx(a)-nx(b),ny(a)-ny(b))*1.1132;adj[a].push([b,d,ri]);adj[b].push([a,d,ri])}});
 /* най-голямата свързана част, за да има път между всеки две места */
 const comp=new Int32Array(adj.length).fill(-1);let best=0,bn=0;for(let s=0,c=0;s<adj.length;s++)if(comp[s]<0){const q=[s];comp[s]=c;let n=0;while(q.length){const a=q.pop();n++;for(const[b]of adj[a])if(comp[b]<0){comp[b]=c;q.push(b)}}if(n>bn){bn=n;best=c}c++}
 const seen={},pl=j.places.filter(p=>!seen[p[0]]&&(seen[p[0]]=1)).map(([n,lo,la])=>{const x=(lo-j.b[0])*1e5*MX,y=-(la-j.b[1])*1e5;let b=0,m=1e9;for(let i=0;i<adj.length;i++)if(comp[i]===best){const d=(nx(i)-x)**2+(ny(i)-y)**2;if(d<m){m=d;b=i}}return{n,x,y,i:b}}).sort((a,b)=>a.n.localeCompare(b.n));
 return C={j,adj,nx,ny,pl,build:P(j.build,1),green:P(j.green,1),wa:P(j.water.filter(w=>w[0]).map(w=>w[1]),1),wl:P(j.water.filter(w=>!w[0]).map(w=>w[1])),road:byK.map(a=>P(a)),w:(j.b[2]-j.b[0])*1e5*MX,h:(j.b[3]-j.b[1])*1e5}}
function dij(a,b){const D=new Float64Array(C.adj.length).fill(1/0),pv=new Int32Array(C.adj.length).fill(-1),pe=new Int32Array(C.adj.length),h=[[0,a]];D[a]=0;
 const up=i=>{while(i){const p=(i-1)>>1;if(h[p][0]<=h[i][0])break;[h[p],h[i]]=[h[i],h[p]];i=p}},dn=()=>{let i=0;for(;;){let m=i;for(const c of[2*i+1,2*i+2])if(c<h.length&&h[c][0]<h[m][0])m=c;if(m===i)break;[h[m],h[i]]=[h[i],h[m]];i=m}};
 while(h.length){const[d,u]=h[0],l=h.pop();if(h.length){h[0]=l;dn()}if(d>D[u])continue;if(u===b)break;for(const[v,w,r]of C.adj[u])if(d+w<D[v]){D[v]=d+w;pv[v]=u;pe[v]=r;h.push([D[v],v]);up(h.length-1)}}
 if(!isFinite(D[b]))return null;const p=[],e=[];for(let u=b;u>=0;u=pv[u]){p.unshift(u);if(pv[u]>=0)e.unshift(pe[u])}return{d:D[b],p,e}}
function steps(r){const o=[],nm=i=>C.j.names[C.j.roads[r.e[i]][1]]||U.path,ang=(a,b)=>Math.atan2(C.ny(b)-C.ny(a),C.nx(b)-C.nx(a));let m=0,cur=null;
 for(let i=0;i<r.e.length;i++){const n=nm(i),d=Math.hypot(C.nx(r.p[i])-C.nx(r.p[i+1]),C.ny(r.p[i])-C.ny(r.p[i+1]))*1.1132;
  if(n!==cur){let t=U.dep;if(cur!==null){let a=ang(r.p[i],r.p[i+1])-ang(r.p[i-1],r.p[i]);a=Math.atan2(Math.sin(a),Math.cos(a));t=a<-.5?U.left:a>.5?U.right:U.st}o.push([t,n,0]);cur=n}o[o.length-1][2]+=d}return o.filter((s,i)=>!i||s[2]>12)}
async function openCity(a,b){$('city').innerHTML=`<div class="sh"><div><h2>${U.cityH}</h2><p>${U.cityP}</p></div><button class="x" data-cx aria-label="${L.close}">✕</button></div><div class="cm"><canvas id="cc"></canvas><div class="zb"><button class="b" id="zi" aria-label="+">+</button><button class="b" id="zo" aria-label="−">−</button></div><span class="osm">© OpenStreetMap</span></div><div class="panel" id="pn">…</div>`;$('city').hidden=false;
 try{await loadCity()}catch{const q=$('pn');if(q){q.innerHTML=`<p>${NW().map}</p><button class="b" id="again">${NW().again}</button>`;$('again').onclick=()=>openCity(a,b)}return}
 if(!$('pn')||$('city').hidden)return;const op=C.pl.map((p,i)=>`<option value="${i}">${esc(p.n)}</option>`).join('');
 $('pn').innerHTML=`<label>${U.from}<select id="cf">${op}</select></label><label>${U.to}<select id="ct">${op}</select></label><div class="row" style="margin:0"><button class="b" id="cg">${U.go}</button><button class="b o" id="cb" hidden>${U.start}</button></div><div id="cr" role="status"></div>`;
 const ix=n=>Math.max(0,C.pl.findIndex(p=>p.n.startsWith(n)));$('cf').value=ix('Utrecht Centraal');$('ct').value=ix('Centraal Museum');
 const k=$('cc'),box=()=>{const r=k.getBoundingClientRect(),q=Math.min(devicePixelRatio||1,2);k.width=r.width*q;k.height=r.height*q;k.W=r.width;k.H=r.height;k.q=q};box();const r2=new ResizeObserver(()=>{box();city()});r2.observe(k);
 cs={k:Math.max(k.W/C.w,k.H/C.h),x:C.w/2,y:-C.h/2};
 gest(k,cptr,(dx,dy)=>{cs.x-=dx/cs.k;cs.y-=dy/cs.k;city()},f=>{cs.k=Math.max(.12,Math.min(6,cs.k*f));city()});$('zi').onclick=()=>{cs.k=Math.min(6,cs.k*1.5);city()};$('zo').onclick=()=>{cs.k=Math.max(.12,cs.k/1.5);city()};
 $('cg').onclick=go;$('cb').onclick=ride;go()}
function go(){clearInterval(tm);pos=null;const a=C.pl[$('cf').value],b=C.pl[$('ct').value];rt=a.i===b.i?null:dij(a.i,b.i);const k=$('cc');
 if(!rt){$('cr').textContent='0 m';$('cb').hidden=true;return city()}
 const s=steps(rt);$('cr').innerHTML=`<p><b>${(rt.d/1000).toFixed(2)} km</b>, ${Math.max(1,Math.round(rt.d/80))} min ${U.walk}, ${Math.max(1,Math.round(rt.d/250))} min ${U.bike}</p><ol>${s.map(x=>`<li>${x[0]}: ${esc(x[1])}, ${Math.round(x[2])} m</li>`).join('')}<li>${U.arr}</li></ol>`;$('cb').hidden=false;
 const X=rt.p.map(C.nx),Y=rt.p.map(C.ny),x0=Math.min(...X),x1=Math.max(...X),y0=Math.min(...Y),y1=Math.max(...Y);cs={x:(x0+x1)/2,y:(y0+y1)/2,k:Math.min(4,k.W*.8/(x1-x0+1),k.H*.75/(y1-y0+1))};city()}
function ride(){clearInterval(tm);let i=0,f=0;cs.k=Math.max(cs.k,2);tm=setInterval(()=>{if($('city').hidden)return clearInterval(tm);const a=rt.p[i],b=rt.p[i+1],l=Math.hypot(C.nx(a)-C.nx(b),C.ny(a)-C.ny(b))||1;f+=3.2/l;if(f>=1){f=0;if(++i>=rt.p.length-1){pos=[C.nx(b),C.ny(b)];clearInterval(tm);return city()}}const c=rt.p[i],d=rt.p[i+1];pos=[C.nx(c)+(C.nx(d)-C.nx(c))*f,C.ny(c)+(C.ny(d)-C.ny(c))*f];cs.x=pos[0];cs.y=pos[1];city()},33)}
function city(){const k=$('cc');if(!k||!C)return;const c=k.getContext('2d'),s=cs.k;c.setTransform(k.q,0,0,k.q,0,0);c.fillStyle='#eef1ea';c.fillRect(0,0,k.W,k.H);c.translate(k.W/2,k.H/2);c.scale(s,s);c.translate(-cs.x,-cs.y);c.lineJoin=c.lineCap='round';
 c.fillStyle='#c5dfae';c.fill(C.green);c.fillStyle='#8cc6e8';c.fill(C.wa);c.strokeStyle='#8cc6e8';c.lineWidth=7;c.stroke(C.wl);
 c.fillStyle='#d9cdbd';c.fill(C.build);if(s>.7){c.strokeStyle='#b3a28c';c.lineWidth=.8/s;c.stroke(C.build)}
 C.road.forEach((p,i)=>{const w=[1.6,3,5,7,9,10][i];if(i){c.strokeStyle='#a9a59c';c.lineWidth=w+1.6/s;c.stroke(p)}c.strokeStyle=i?(i>3?'#ffd98a':'#fff'):'#fffdf6';c.lineWidth=Math.max(w,(i?1.2:.5)/s);c.stroke(p)});
 if(rt){c.beginPath();rt.p.forEach((n,i)=>i?c.lineTo(C.nx(n),C.ny(n)):c.moveTo(C.nx(n),C.ny(n)));c.strokeStyle='#8d0410';c.lineWidth=9/s;c.stroke();c.strokeStyle='#ff2b3a';c.lineWidth=5.5/s;c.stroke()}
 const q=(x,y)=>[(x-cs.x)*s+k.W/2,(y-cs.y)*s+k.H/2];c.setTransform(k.q,0,0,k.q,0,0);c.font='600 13px Commissioner,sans-serif';c.textAlign='center';
 const tx=(t,x,y,f)=>{c.lineWidth=4;c.strokeStyle='#fff';c.strokeText(t,x,y);c.fillStyle=f;c.fillText(t,x,y)};
 if(s>1.1){const d={};for(const r of C.j.roads){const n=C.j.names[r[1]];if(!n||r[0]<1)continue;const m=r[3][r[3].length>>1],[x,y]=q(C.nx(m),C.ny(m));if(x<20||y<20||x>k.W-20||y>k.H-10)continue;if(Object.values(d).some(o=>Math.abs(o[0]-x)<100&&Math.abs(o[1]-y)<20)||d[n])continue;d[n]=[x,y];tx(n,x,y,'#3c4a4d')}}
 const A=C.pl[$('cf')?.value],B=C.pl[$('ct')?.value];for(const p of[A,B])if(p){const[x,y]=q(p.x,p.y);c.beginPath();c.arc(x,y,8,0,7);c.fillStyle=p===B?'#e3101f':'#0b1c1e';c.fill();c.lineWidth=3;c.strokeStyle='#fff';c.stroke();tx(p.n,x,y-14,'#0b1c1e')}
 if(pos){const[x,y]=q(...pos);c.beginPath();c.arc(x,y,11,0,7);c.fillStyle='#1877ff';c.fill();c.lineWidth=4;c.strokeStyle='#fff';c.stroke()}}

/* Секциите */
const TK=['power','water','food','net','grant','home'],XK=['give','seek','hour','cause'],XN=['Juma','Sam','Leo','Nia','Ana','Mei','🜄','🜃'];
let CL=[['Mei',0,4,['#2e7d4f','#ffd166']],['Sam',1,3,['#1b4965','#ffb703']],['Nia',2,5,['#0077b6','#caf0f8']]];
const MS={};let cur=null,hlk='',gn='',tab='give',open=null,mine='green',joined=false,member='',talk=[],busy=false;
const REAL=/^gaia-app\./.test(location.hostname)||!!self.__REAL;
const person=(q,h)=>`<div class="it ${h===q.id?'hl':''}"><div class="p"><span class="av">${q.n[0]}${q.off?'':`<i style="background:${COL[q.l]}"></i>`}</span><div style="flex:1"><h3>${q.n}</h3><p>${q.d}${q.off?'':'. '+L.lo[q.l]}.</p></div></div><div class="row"><button class="b" data-chat="${q.id}">${U.write}</button>${REAL?'':`<button class="b o" data-call="${q.id}">${U.call}</button>`}</div></div>`;
const clip=c=>`<svg class="clip" viewBox="0 0 400 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="150" fill="${c[0]}"/><circle cx="300" cy="58" r="34" fill="${c[1]}"/><path d="M0 120Q90 70 190 112T400 96V150H0Z" fill="#00000040"/><path d="M182 52v46l38-23z" fill="#fff"/></svg>`;
const V={
 earth:h=>`<p>${U.eI}</p>`+TK.map((k,i)=>{const v=L.top[i];return`<div class="it ${h===k?'hl':''}"><button class="sec" data-open="${k}" aria-expanded="${open===k}"><span><h3>${v[0]}</h3><p>${v[1]}</p></span></button>${open===k?`<ol>${v[2].map(x=>`<li>${x}</li>`).join('')}</ol><div class="row"><button class="b" data-ask="${esc(v[0]+': '+v[3])}">${v[3]}</button></div>`:''}</div>`}).join(''),
 air:h=>`<div class="it"><label class="sw"><span><h3>${NW().t}</h3><p>${off?NW().on:NW().off}</p></span><input type="checkbox" id="nonet" ${off?'checked':''}></label></div><div class="it ${h==='route'?'hl':''}"><h3>${U.cityH}</h3><div class="row"><button class="b" id="route">${L.route}</button></div></div><div class="it"><h3>${X().tr}</h3><p>${X().trP}</p><div class="row"><button class="b" data-inc="ana">${X().trB}</button></div></div><h3>${U.aH}</h3><p>${U.aP}</p>`+PPL.slice(0,5).map(q=>person(q,h)).join('')+`<button class="b" data-toast="${esc(U.invT)}">${U.inv}</button>`,
 water:()=>{const t=XK.indexOf(tab);return`<div class="tabs">${XK.map((k,i)=>`<button class="b ${tab===k?'':'o'}" data-tab="${k}">${U.tabs[i]}</button>`).join('')}</div>${t===2?`<div class="it"><p>${U.bal}</p><p class="big">${U.hrs}</p><p>${U.balP}</p></div>`:''}`+[2*t,2*t+1].map(i=>`<div class="it"><h3>${L.xc[i][0]}</h3><p>${XN[i]<'z'?XN[i]+', ':''}${L.xc[i][1]}</p><div class="row"><button class="b" data-toast="${esc(U.req)}">${t===3?U.join:t===1?U.can:U.want}</button></div></div>`).join('')+`<button class="b" data-ask="${esc(U.postA)}">${U.post}</button>`},
 fire:h=>`<div class="it ${h==='upload'?'hl':''}"><h3>${U.up}</h3><p>${U.upP}</p><div class="row"><button class="b" id="up">${U.upB}</button></div></div>`+CL.map(c=>`<div class="it">${clip(c[3])}<h3>${L.cl[c[1]][0]}</h3><p>${c[0]||U.you}. ${U.lvl} ${c[2]}: ${L.cl[c[1]][1]}</p><p class="stars" aria-label="${c[2]}/5">${'★'.repeat(c[2])}${'☆'.repeat(5-c[2])}</p><div class="row"><button class="b" data-toast="${esc(U.supT)}">${U.sup}</button><button class="b o" data-toast="${esc(U.colT)}">${U.col}</button></div></div>`).join(''),
 ether:h=>{if(h)os=h;const q=(k,t,sub,b)=>`<div class="it"><button class="sec" data-sec="${k}" aria-expanded="${os===k}"><span><h3>${t}</h3><p>${sub}</p></span></button>${os===k?`<div class="pop">${b}</div>`:''}</div>`;return q('light',U.my,L.li[mine],`<div class="row">${Object.keys(COL).map(l=>`<button class="b ${mine===l?'':'o'}" data-light="${l}"><span style="display:inline-block;width:13px;height:13px;border-radius:50%;background:${COL[l]};box-shadow:0 0 0 2px #7f8f91;margin-right:8px"></span>${L.li[l]}</button>`).join('')}</div>`)
 +q('member',U.mem,member?U[member]:U.days,(member?`<p>${U.mset}</p>`:`<div class="bar"><i style="width:40%"></i></div><p>${U.free}</p>`)+`<div class="row"><button class="b" data-mem="ms">${U.ms}</button><button class="b" data-mem="mg">${U.mg}</button></div>`)
 +q('child',U.child,'',`<p>${U.childP}</p><div class="row"><button class="b" data-toast="${esc(U.addT)}">${U.addC}</button></div>`)
 +q('privacy',U.see,'',U.pv.map((t,i)=>`<label class="sw"><span>${t}</span><input type="checkbox" id="pv${i}" ${i<3?'checked':''}></label>`).join(''))
 +q('band',U.band,'',`<p>${U.bandP}</p><div class="row"><button class="b" id="join" ${joined?'disabled':''}>${joined?U.bandD:U.bandB}</button></div>`)
 +q('lang',U.lang,L.name,`<select id="ls" aria-label="${U.lang}">${Object.keys(LANG).map(k=>`<option value="${k}" ${k===lg?'selected':''}>${LANG[k].name}</option>`).join('')}</select>`)}};
let os='',missed='',ring='',fresh=1;
const roll=b=>`<div class="roll ${fresh?'un':''}"><div class="rod"></div><div class="body">${b}</div><div class="rod"></div></div>`;
const unroll=()=>{const q=$('sheet').querySelector('.roll');q.style.setProperty('--h',q.clientHeight-52+'px')};
const head=(k,t,s)=>`<div class="sh">${k?sign(k):''}<div><h2 id="st">${t}</h2><p>${s}</p></div><button class="x" data-x aria-label="${L.close}">✕</button></div>`;
function show(k,h,note){fresh=$('sheet').hidden||cur!==k;if(k==='air'&&missed){note=note||X().mi(missed);missed='';lit()}cur=k;hlk=h;gn=note;const s=$('sheet');s.style.setProperty('--c',`var(--${k})`);const y=s.hidden?0:(s.querySelector('.body')?.scrollTop||0);
 s.innerHTML=head(k,FN(k),X().h[KEYS.indexOf(k)])+roll(`${note?'<div class="gaia"></div>':''}${V[k](h)}`);if(note)s.querySelector('.gaia').textContent=L.gaia+': '+note;s.hidden=false;unroll();
 const b=s.querySelector('.body');b.scrollTop=fresh?0:y;const g=h&&s.querySelector('.hl');if(g)b.scrollTop=g.offsetTop-b.offsetTop-90}
function close(){if(REAL&&(!R.s||R.err==='gone'))return;$('sheet').hidden=true;cur=null;if(!ring)$('need').classList.remove('red')}
function toast(t){const b=$('sheet').querySelector('.body');if(!b)return;b.querySelector('.gaia')?.remove();const d=document.createElement('div');d.className='gaia';d.setAttribute('role','status');d.textContent=t;b.prepend(d);b.scrollTop=0}
/* Без интернет: истинското ядро (core.js) с истински шифър; само радиото между устройствата е симулирано тук, със същото време в ефира */
const GC=GaiaCore,NW=()=>X().net;let off=false,lab=null,track={};
try{const o=JSON.parse(localStorage.getItem('gaia-chat')||'{}');for(const k in o)if(Array.isArray(o[k]))MS[k]=o[k].filter(m=>Array.isArray(m)&&typeof m[1]==='string').slice(-200)}catch{}
const keep=()=>{try{localStorage.setItem('gaia-chat',JSON.stringify(MS))}catch{}};
async function mkLab(){const now=()=>performance.now()/1000,names=['me','juma','leo'].concat(PPL.map(p=>p.id).filter(i=>i!=='juma'&&i!=='leo')),me=await GC.pair(),K={},nodes={};
 const hop={me:['juma'],juma:['me','leo'],leo:['juma',...names.slice(3)]};names.slice(3).forEach(n=>hop[n]=['leo']);
 for(const n of names){const kp=n==='me'?me:await GC.pair();if(n!=='me')K[n]=[await GC.shared(me.privateKey,kp.publicKey),await GC.shared(kp.privateKey,me.publicKey)];
  nodes[n]=new GC.Node({id:names.indexOf(n)+1,wait:12,relay:n==='juma'||n==='leo',onText:async(f,g,t,p)=>{if(f!==1||p.k===GC.SOS)return;try{const o=await Promise.all(g.map((b,i)=>GC.open(K[n][1],{...p,b,p:i})));const q=track[p.id];if(q)q.read=GC.decode(Uint8Array.from(o.flatMap(x=>[...x.b])))}catch{}},
   onState:(id,st,dt,ln)=>{const q=track[id];if(!q||st!=='done')return;q.m[2]='done';q.m[3]=Math.max(1,ln-1);q.m[4]=Math.round(dt*10)/10;q.ok=q.read===q.m[1];keep();q.draw()}})}
 const busy={};setInterval(()=>{const t=now();for(const n of names){const d=nodes[n];d.tick(t);if(busy[n])continue;const x=d.next(t);if(!x||hop[n].some(h=>busy[h]))continue;d.took(x);busy[n]=1;const q=x.p.s===1&&track[x.p.id];if(q&&(n==='juma'||n==='leo')&&!q.via.has(n)){q.via.add(n);q.m[2]='air';q.m[3]=n;q.draw()}
  setTimeout(()=>{busy[n]=0;for(const h of hop[n])nodes[h].hear(GC.unpack(GC.pack(x.p)),now())},GC.airtime(GC.pack(x.p).length)*1000)}},60);
 return{async send(to,m,draw){const d=nodes.me,b=GC.enc(m[1]),id=d.n>>>0,ps=GC.split(b),me_={m,draw,via:new Set};track[id]=me_;m[2]='wait';
   const sealed=await Promise.all(ps.map((x,i)=>GC.seal(K[to][0],{d:names.indexOf(to)+1,s:1,id,k:0,p:i,n:ps.length,b:x})));d.n++;const t=now(),o={id,to:names.indexOf(to)+1,k:0,ps:sealed.map(x=>x.b),t0:t,left:d.tries,next:t,st:'wait'};d.out.set(id,o);d.tick(t)},
  sos(){const d=nodes.me,id=d.n++>>>0;for(let a=0;a<3;a++)d.push({d:0xffffffff,s:1,id,k:GC.SOS,h:3,p:0,n:1,r:a,b:GC.enc('SOS')},now(),a*20)}}}
const net=v=>{off=v;if(off)lab??=mkLab()};addEventListener('offline',()=>net(true));addEventListener('online',()=>net(false));if(navigator.onLine===false)net(true);
const stat=m=>m[2]==='done'?NW().done(m[3],m[4]):m[2]==='air'?NW().air(PPL.find(p=>p.id===m[3])?.n||''):m[2]==='wait'?NW().wait:'';
function chat(id){if(REAL)return rchat(id);const q=PPL.find(p=>p.id===id);fresh=1;cur='chat';const s=$('sheet');s.style.setProperty('--c','var(--air)');MS[id]??=[];
 const base=q.i<2?L.ch[q.i].map((t,i)=>[i%2?'me':'',t]):[['',q.t]];
 s.innerHTML=head('',q.n,off?NW().top:q.d+'. '+L.lo[q.l]+'.')+roll('<div class="msgs"></div><p class="cnt" id="cnt"></p>')+`<form class="say"><input id="cm" aria-label="${U.msg}" placeholder="${U.msg}" autocomplete="off"><button class="b">${U.send}</button></form>`;
 const r=()=>{const box=s.querySelector('.msgs');if(cur!=='chat'||s.dataset.who!==id||!box)return;box.replaceChildren(...base.concat(MS[id]).flatMap(m=>{const d=document.createElement('div');d.className='m '+m[0];d.textContent=m[1];const t=m[0]&&stat(m);if(!t)return[d];const e=document.createElement('div');e.className='st';e.setAttribute('role','status');e.textContent=t;return[d,e]}))};s.dataset.who=id;
 const go=m=>{if(off)lab.then(l=>l.send(id,m,r)).catch(()=>{})},dn=()=>{const b=s.querySelector('.body');b.scrollTop=b.scrollHeight};r();MS[id].forEach(m=>{if(off&&(m[2]==='wait'||m[2]==='air')&&!Object.values(track).some(q=>q.m===m))go(m)});
 $('cm').maxLength=1000;$('cm').oninput=()=>{const n=GC.split(GC.enc($('cm').value)).length;$('cnt').textContent=off&&n>1?NW().parts(n):'';if($('cnt').textContent)dn()};
 s.querySelector('form').onsubmit=e=>{e.preventDefault();const v=$('cm').value.trim();if(v){const m=['me',v];MS[id].push(m);$('cm').value='';$('cnt').textContent='';if(off){m[2]='wait';go(m)}keep();r();dn()}};s.hidden=false;unroll()}
/* Обаждане: Луната светва в зелено и расте; докосване или дърпане надясно отговаря, наляво отказва; после самата Луна се отваря като камера */
const nd=$('need'),NX=()=>Math.max(0,W/2-43);let nx=0,rt2=0,stream=null;try{nx=+localStorage.getItem('gaia-moon')||0}catch{}
const put=(x,y=0,k=1)=>{nd.style.setProperty('--mx',x+'px');nd.style.setProperty('--my',y+'px');nd.style.setProperty('--ms',k)};
const rest=()=>{nx=Math.max(-NX(),Math.min(NX(),nx));put(nx)};
const lit=()=>{const b=$('dock').querySelector('[data-go=air]');b?.classList.toggle('lit',!!missed||(REAL&&R.unread()>0))};
const sceneF=i=>{const a=[['#f3b27a','#7d3f2a','#3b6b57','#8a5638','#23140d','#c43d3d'],['#8ed0e6','#2d7f74','#e6cf93','#5b3a26','#120c08','#f2c14e']][i%2];return`<svg viewBox="0 0 400 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="sk" x2="0" y2="1"><stop stop-color="${a[0]}"/><stop offset="1" stop-color="#fff1d6"/></linearGradient></defs><rect width="400" height="800" fill="url(#sk)"/><circle cx="310" cy="170" r="46" fill="#fff6d8"/><path d="M0 430Q90 330 190 410T400 370V800H0Z" fill="${a[1]}" opacity=".55"/><path d="M0 520Q130 440 250 500T400 480V800H0Z" fill="${a[2]}"/><path d="M60 800Q70 600 200 590T340 800Z" fill="${a[5]}"/><path d="M168 520h64v76q-32 34-64 0z" fill="${a[3]}"/><path d="M112 420Q108 290 200 286T288 420Q296 520 262 560L138 560Q104 520 112 420Z" fill="${a[4]}"/><ellipse cx="200" cy="432" rx="66" ry="86" fill="${a[3]}"/><path d="M130 408Q150 340 200 346T270 408Q240 376 200 378T130 408Z" fill="${a[4]}"/><path d="M168 424q10-10 22 0M210 424q10-10 22 0" stroke="#1a0f08" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M172 470q28 26 56 0z" fill="#fff"/></svg>`};
function incoming(id){const q=PPL.find(p=>p.id===id);ring=id;close();zt=0;if(zoom<.6)zoom=1;if(!$('city').hidden){clearInterval(tm);$('city').hidden=true}$('app').classList.add('dim');$('pc').hidden=true;
 const h=$('hint');h.hidden=false;h.style.top='15%';h.innerHTML=`<h2>${q.n}</h2><p>${X().in}</p>`;nd.classList.remove('red');nd.classList.add('fly','ring');nt(q.n);nd.setAttribute('aria-label',q.n+': '+X().an);
 const top=$('app').clientHeight*.5,o=nd.parentNode.offsetTop+37;put(0,top-o,3.2);const sd=$('sides');sd.hidden=false;sd.style.setProperty('--sy','calc(50% + 170px)');sd.innerHTML=`<button class="pill no" id="rno">${X().no}</button><button class="pill yes" id="rye">${X().an}</button>`;nd.focus({preventScroll:true});
 try{navigator.vibrate?.([300,150,300])}catch{}clearTimeout(rt2);rt2=setTimeout(()=>endRing(true),30000)}
function endRing(miss){clearTimeout(rt2);const id=ring;if(!id)return;ring='';$('app').classList.remove('dim');$('sides').hidden=true;nd.classList.remove('ring');nt(NEED[lg]);rest();setTimeout(()=>nd.classList.remove('fly'),520);sky();if(miss){missed=PPL.find(p=>p.id===id).n;lit()}return id}
function answer(){const b=nd.getBoundingClientRect(),a=$('app').getBoundingClientRect(),c=$('call').style;c.setProperty('--ox',b.left+b.width/2-a.left+'px');c.setProperty('--oy',b.top+b.height/2-a.top+'px');const id=endRing();callP(id,1)}
function callP(id,on){if(off){const n=PPL.find(p=>p.id===id).n;if(ring)endRing();show('air',id);return toast(NW().nocall(n))}const q=PPL.find(p=>p.id===id),k=$('call');if(!on){k.style.setProperty('--ox','50%');k.style.setProperty('--oy','50%')}k.innerHTML=sceneF(q.i)+`<button class="mycam" id="mycam">${X().my}</button><div class="cb"><h2>${q.n}</h2><p id="cs">${on?X().on:U.ring}</p><div class="row">${[U.mic,U.tr].map(t=>`<button class="pill" data-tg>${t}</button>`).join('')}</div><button class="b" id="end" style="background:#c9202c;color:#fff">${U.end}</button></div>`;k.hidden=false;k.classList.remove('in');void k.offsetWidth;k.classList.add('in');$('end').focus({preventScroll:true})}
function hang(){stream?.getTracks().forEach(t=>t.stop());stream=null;$('call').hidden=true;$('call').innerHTML=''}
async function myCam(){const b=$('mycam');if(stream)return;try{const m=await navigator.mediaDevices.getUserMedia({video:{facingMode:'user'}});if($('call').hidden||!b.isConnected){m.getTracks().forEach(t=>t.stop());return}stream=m;const v=document.createElement('video');v.autoplay=v.muted=v.playsInline=true;v.srcObject=m;b.replaceChildren(v)}catch{if(b.isConnected)b.textContent=X().nc}}
let g0=null,slid=0;
nd.onpointerdown=e=>{nd.setPointerCapture(e.pointerId);g0=[e.clientX,ring?0:nx];slid=0;if(!ring)nd.classList.add('red')};
nd.onpointermove=e=>{if(!g0)return;const d=e.clientX-g0[0];if(!slid&&Math.abs(d)<7)return;slid=1;nd.classList.remove('red','fly');if(ring){const t=$('app').clientHeight*.5-nd.parentNode.offsetTop-37;put(Math.max(-150,Math.min(150,d)),t,3.2)}else{nx=g0[1]+d;rest()}};
nd.onpointerup=e=>{if(!g0)return;const d=e.clientX-g0[0];g0=null;if(!slid)return;if(ring){nd.classList.add('fly');if(d>80)answer();else if(d<-80)endRing(true);else put(0,$('app').clientHeight*.5-nd.parentNode.offsetTop-37,3.2)}else try{localStorage.setItem('gaia-moon',Math.round(nx))}catch{}};
nd.onpointercancel=()=>{g0=null;slid=0;nd.classList.remove('red')};
nd.onkeydown=e=>{if(!ring&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){nx+=e.key==='ArrowLeft'?-24:24;rest()}};
nd.onclick=()=>{if(slid){slid=0;return}if(ring)return answer();nd.classList.add('red');setTimeout(()=>need(),still?0:360)};
new ResizeObserver(()=>{if(!ring)rest()}).observe($('app'));

/* Истинската част: вход с покана, кръг, заключен чат. Ключовете се раждат в този браузър и не излизат от него */
const RX=()=>RT[lg],ab=b=>btoa(String.fromCharCode(...new Uint8Array(b))),ba=t=>Uint8Array.from(atob(t),c=>c.charCodeAt(0)),TE=new TextEncoder,pub=async k=>{const{kty,crv,x,y}=await crypto.subtle.exportKey('jwk',k);return{kty,crv,x,y}};
const R={s:null,people:[],chats:{},keys:{},err:'',q:Promise.resolve(),
 db(){return this._d??=new Promise((y,n)=>{const o=indexedDB.open('gaia',1);o.onupgradeneeded=()=>o.result.createObjectStore('k');o.onsuccess=()=>y(o.result);o.onerror=()=>n(o.error)})},
 async get(k){const d=await this.db();return new Promise((y,n)=>{const r=d.transaction('k').objectStore('k').get(k);r.onsuccess=()=>y(r.result);r.onerror=()=>n(r.error)})},
 async put(k,v){const d=await this.db();return new Promise((y,n)=>{const t=d.transaction('k','readwrite');t.objectStore('k').put(v,k);t.oncomplete=y;t.onerror=()=>n(t.error)})},
 async wipe(){(await this.db()).close();this._d=null;await new Promise(y=>{const r=indexedDB.deleteDatabase('gaia');r.onsuccess=r.onerror=r.onblocked=y})},
 async post(h,body){const c=new AbortController,t=setTimeout(()=>c.abort(),15000);try{const r=await fetch('/api',{method:'POST',headers:{'content-type':'application/json',...h},body,signal:c.signal}),j=await r.json().catch(()=>({}));if(!r.ok)throw Object.assign(new Error(j.error||'server'),{code:r.status});return j}finally{clearTimeout(t)}},
 call(o){const f=async()=>{const S=this.s;S.seq=Math.max(S.seq+1,Date.now());await this.put('s',S);const b=JSON.stringify(o),g=await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'},S.sign.privateKey,TE.encode(S.dev+'.'+S.seq+'.'+b));return this.post({'x-dev':S.dev,'x-seq':S.seq,'x-sig':ab(g)},b)};const p=this.q.then(f,f);this.q=p.catch(()=>{});return p},
 async start(){const h=new URLSearchParams(location.hash.slice(1)),t=h.get('i')||h.get('m');try{this.s=await this.get('s');this.chats=await this.get('chats')||{};this.keys=await this.get('keys')||{};this.after=await this.get('after')||0}catch{this.err='store'}
  PPL.length=0;if(!this.s||h.get('m'))return rjoin(/^[0-9a-f]{40}$/.test(t||'')?t:'',!!h.get('m'));if(t)history.replaceState(0,'',location.pathname);this.loop();document.addEventListener('visibilitychange',()=>{if(!document.hidden)this.loop()});addEventListener('online',()=>this.loop())},
 async join(t,name){const E={name:'ECDSA',namedCurve:'P-256'},sign=await crypto.subtle.generateKey(E,false,['sign','verify']),box=await GC.pair(),r=await this.post({},JSON.stringify({do:'join',token:t,name,lang:lg,adult:true,sign:await pub(sign.publicKey),box:await pub(box.publicKey)}));
  const same=this.s?.me===r.person;this.s={dev:r.device,me:r.person,sign,box,seq:0};if(!same){this.chats={};this.keys={}}this.after=0;await this.put('s',this.s);await this.put('after',0);await this.put('chats',this.chats);history.replaceState(0,'',location.pathname);navigator.storage?.persist?.();this.loop()},
 loop(){clearTimeout(this.t);this.sync().catch(e=>{this.err=e.code===401&&e.message==='gone'?'gone':e.code?'srv':'off'}).finally(()=>{clearTimeout(this.t);if(this.s&&this.err!=='gone')this.t=setTimeout(()=>this.loop(),document.hidden?30000:4000);else if(this.err==='gone')rjoin('',true)})},
 key(who,dev){const p=this.people.find(x=>x.id===who);return p?.dev===dev?p.key:this.keys[dev]?.who===who?this.keys[dev].key:null},
 async secret(k){const id=k.x+k.y;return(this._k??={})[id]??=crypto.subtle.importKey('jwk',k,{name:'ECDH',namedCurve:'P-256'},false,[]).then(p=>GC.shared(this.s.box.privateKey,p))},
 unread(){return Object.values(this.chats).reduce((a,c)=>a+c.filter(m=>m.un).length,0)},
 async sync(){if(this.busy)return;this.busy=1;try{const mine=[];for(const c of Object.values(this.chats))for(const m of c)if(m.me&&m.st==='sent')mine.push(m.id);
   const r=await this.call({do:'sync',after:this.after,mine:mine.slice(-100)});let ch=this.err?1:0;this.err='';this.mine=r.me;for(const k of r.keys)this.keys[k.dev]=k;const sig=JSON.stringify(r.people.map(p=>[p.id,p.name,p.light,p.area,p.dev,p.blocked,p.off]));if(sig!==this.sig)ch=1;this.sig=sig;this.people=r.people;
   for(const p of r.people)if(p.dev){const c=this.chats[p.id]??=[],l=this.keys['last:'+p.id];if(l&&l!==p.dev){c.push({sys:1,t:'dev',at:Date.now()});ch=1}this.keys['last:'+p.id]=p.dev;this.keys[p.dev]={who:p.id,key:p.key}}
   for(const m of r.msgs){const c=this.chats[m.s]??=[];if(!c.some(x=>x.id===m.id)){const k=this.key(m.s,m.s_dev);let t=null;try{t=new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:ba(m.iv),additionalData:TE.encode(m.s+'|'+this.s.me+'|'+m.id)},await this.secret(k),ba(m.body)))}catch{}c.push(t===null?{sys:1,t:'bad',id:m.id,at:Date.parse(m.created_at)}:{id:m.id,t,at:Date.parse(m.created_at),un:cur==='chat'&&$('sheet').dataset.who===m.s&&!document.hidden?0:1});ch=1}this.after=Math.max(this.after,m.n)}
   for(const id of r.got)for(const c of Object.values(this.chats)){const m=c.find(x=>x.id===id);if(m&&m.st!=='got'){m.st='got';ch=1}}
   for(const p of this.people)for(const m of this.chats[p.id]||[])if(m.me&&(m.st==='wait'||(m.st==='sent'&&m.dev!==p.dev&&p.dev))&&!p.off&&!p.blocked){if(m.st==='sent'){m.id=crypto.randomUUID();m.st='wait'}await this.push(p,m);ch=1}
   await this.put('keys',this.keys);await this.put('chats',this.chats);await this.put('after',this.after);if(ch)this.paint()}finally{this.busy=0}},
 async push(p,m){const iv=crypto.getRandomValues(new Uint8Array(12)),b=await crypto.subtle.encrypt({name:'AES-GCM',iv,additionalData:TE.encode(this.s.me+'|'+p.id+'|'+m.id)},await this.secret(p.key),TE.encode(m.t));try{await this.call({do:'send',d:p.id,dev:p.dev,id:m.id,iv:ab(iv),body:ab(b)});m.st='sent';m.dev=p.dev}catch(e){if(e.code===400||e.code===403)m.st='no';else if(e.code!==409)throw e}},
 async code(p){const a=this.mine?.key,b=p.key;if(!a||!b)return'';const h=new Uint8Array(await crypto.subtle.digest('SHA-256',TE.encode([a.x+a.y,b.x+b.y].sort().join('|'))));return Array.from({length:5},(_,i)=>String((h[2*i]<<8|h[2*i+1])%1000).padStart(3,'0')).join(' ')},
 paint(){PPL.length=0;this.people.forEach((p,i)=>PPL.push({id:p.id,n:p.name,l:p.light||'blue',off:p.off||p.blocked,g:null,i:9,w:p.area||'',d:p.off?RX().offp:p.blocked?RX().blk:p.area||RX().circ,t:'',un:(this.chats[p.id]||[]).filter(m=>m.un).length}));if(this.mine)mine=this.mine.light;lit();if(cur==='air')show('air');else if(cur==='chat')this.draw?.()}};
function rjoin(t,move){const s=$('sheet');cur='join';fresh=1;s.style.setProperty('--c','#e0202c');s.innerHTML=`<div class="sh"><div><h2 id="st">GaiaSpeak</h2><p>${RX().jp}</p></div></div>`+roll(R.err==='store'?`<p>${RX().nost}</p>`:t?`<form id="jf"><p>${move?RX().mvin:RX().jt}</p>${move?'':`<label class="fld"><b>${RX().nm}</b><input id="jn" maxlength="40" autocomplete="nickname" required></label>`}<label class="sw"><span>${RX().ad}</span><input type="checkbox" id="ja" required></label><p>${RX().pr}</p><div class="row"><button class="b">${RX().go}</button></div><p id="je" role="alert"></p></form>`:`<p>${R.err==='gone'?RX().gone:RX().only}</p>`)+'';s.hidden=false;unroll();
 if($('jf'))$('jf').onsubmit=async e=>{e.preventDefault();const b=e.submitter;b.disabled=true;$('je').textContent='';try{await R.join(t,move?'x':$('jn').value.trim());R.err='';cur=null;show('air')}catch(x){b.disabled=false;$('je').textContent=x.code===403?RX().bad:RX().net}}}
const rair=h=>`${R.err==='off'||R.err==='srv'?`<div class="gaia">${RX().off}</div>`:''}<h3>${RX().mc}</h3>${PPL.length?'':`<p>${RX().none}</p>`}`+PPL.map(q=>person({...q,n:esc(q.n),d:esc(q.d)},h).replace('</h3>',q.un?` <b class="new">${q.un}</b></h3>`:'</h3>')).join('')+`<div class="it"><h3>${U.inv}</h3><p>${RX().invp}</p><div class="row"><button class="b" id="rinv">${RX().mk}</button></div><div id="rl"></div></div><div class="it"><h3>${U.cityH}</h3><div class="row"><button class="b o" id="route">${L.route}</button></div></div>`;
const rether=h=>{if(h)os=h;const q=(k,t,sub,b)=>`<div class="it"><button class="sec" data-sec="${k}" aria-expanded="${os===k}"><span><h3>${t}</h3><p>${sub}</p></span></button>${os===k?`<div class="pop">${b}</div>`:''}</div>`,M=R.mine||{name:'',area:'',light:'green'};
 return q('light',U.my,L.li[mine],`<div class="row">${Object.keys(COL).map(l=>`<button class="b ${mine===l?'':'o'}" data-light="${l}"><span style="display:inline-block;width:13px;height:13px;border-radius:50%;background:${COL[l]};box-shadow:0 0 0 2px #7f8f91;margin-right:8px"></span>${L.li[l]}</button>`).join('')}</div>`)
 +q('prof',RX().prof,esc(M.name),`<label class="fld"><b>${RX().nm}</b><input id="pn" maxlength="40" value="${esc(M.name)}"></label><label class="fld"><b>${RX().ar}</b><input id="pa" maxlength="60" value="${esc(M.area||'')}"></label><p>${RX().arp}</p><div class="row"><button class="b" id="ps">${RX().sv}</button></div>`)
 +q('move',RX().mv,'',`<p>${RX().mvp}</p><div class="row"><button class="b" id="rmove">${RX().mk}</button></div><div id="rl"></div>`)
 +q('lang',U.lang,L.name,`<select id="ls" aria-label="${U.lang}">${Object.keys(LANG).map(k=>`<option value="${k}" ${k===lg?'selected':''}>${LANG[k].name}</option>`).join('')}</select>`)
 +q('know',RX().kn,'',`<ul>${RX().knl.map(x=>`<li>${x}</li>`).join('')}</ul>`)
 +q('leave',RX().lv,'',`<p>${RX().lvp}</p><label class="sw"><span>${RX().lvs}</span><input type="checkbox" id="lvc"></label><div class="row"><button class="b" id="rleave" style="background:#a3121d;color:#fff">${RX().lv}</button></div>`)};
function rlink(k,t){const u=location.origin+'/#'+k+'='+t,d=$('rl');if(!d)return;d.innerHTML=`<label class="fld"><b>${RX().lk}</b><input readonly id="rlu"></label><div class="row"><button class="b" id="rcp">${RX().cp}</button>${navigator.share?`<button class="b o" id="rsh">${RX().sh}</button>`:''}</div><p>${k==='m'?RX().l15:RX().l7}</p>`;$('rlu').value=u;$('rcp').onclick=async()=>{try{await navigator.clipboard.writeText(u)}catch{$('rlu').select();document.execCommand('copy')}$('rcp').textContent=RX().cpd};if($('rsh'))$('rsh').onclick=()=>navigator.share({title:'GaiaSpeak',url:u}).catch(()=>{})}
function rchat(id){const P=()=>R.people.find(p=>p.id===id),q=P();if(!q)return;fresh=1;cur='chat';const s=$('sheet'),c=()=>R.chats[id]??=[];s.dataset.who=id;s.style.setProperty('--c','var(--air)');
 s.innerHTML=`<div class="sh"><div><h2 id="st"></h2><p>${RX().lock}</p></div><button class="x" data-back aria-label="${L.close}">✕</button></div>`+roll('<div class="msgs" aria-live="polite"></div><p class="cnt" id="cnt"></p>')+(q.off||q.blocked?'':`<form class="say"><input id="cm" maxlength="1500" aria-label="${U.msg}" placeholder="${U.msg}" autocomplete="off"><button class="b">${U.send}</button></form>`);$('st').textContent=q.name;
 const hm=t=>new Date(t).toLocaleTimeString(lg==='en'?'en-GB':lg,{hour:'2-digit',minute:'2-digit'}),box=s.querySelector('.msgs'),bd=s.querySelector('.body');
 R.draw=()=>{if(cur!=='chat'||s.dataset.who!==id)return;let un=0;const end=bd.scrollHeight-bd.scrollTop-bd.clientHeight<80;box.replaceChildren(...c().flatMap(m=>{if(m.un&&!document.hidden){m.un=0;un=1}const d=document.createElement('div');if(m.sys){d.className='gaia';d.textContent=m.t==='dev'?RX().newd(q.name):RX().cant;return[d]}d.className='m '+(m.me?'me':'');d.textContent=m.t;const e=document.createElement('div');e.className='st';if(!m.me)e.style.justifySelf='start';e.textContent=hm(m.at)+(m.me?', '+RX().sts[m.st]:'');return[d,e]}));if(end||un)bd.scrollTop=bd.scrollHeight;if(un){R.put('chats',R.chats);R.people.length&&R.paint2()}};
 R.code(q).then(k=>{if($('cnt')&&s.dataset.who===id)$('cnt').innerHTML=`<details><summary>${RX().sure}</summary><p>${RX().codep}</p><p><b style="font-size:20px">${k}</b></p><div class="row"><button class="b o" id="rblk">${q.blocked?RX().unb:RX().bl}</button><button class="b o" id="rrep">${RX().rp}</button></div><div id="rpb"></div></details>`;if($('rblk'))$('rblk').onclick=async()=>{try{await R.call({do:'block',who:id,on:!q.blocked});await R.sync();show('air')}catch{}};if($('rrep'))$('rrep').onclick=()=>{$('rpb').innerHTML=`<label class="fld"><b>${RX().rpw}</b><input id="rpt" maxlength="500"></label><div class="row"><button class="b" id="rps">${U.send}</button></div>`;$('rps').onclick=async()=>{const v=$('rpt').value.trim();if(v)try{await R.call({do:'report',who:id,why:v});$('rpb').textContent=RX().rpd}catch{$('rpb').textContent=RX().net}}}});
 R.paint2=()=>{for(const p of PPL)p.un=(R.chats[p.id]||[]).filter(m=>m.un).length;lit()};s.hidden=false;unroll();R.draw();bd.scrollTop=bd.scrollHeight;
 const f=s.querySelector('form');if(f)f.onsubmit=e=>{e.preventDefault();const v=$('cm').value.trim();if(!v)return;$('cm').value='';const m={id:crypto.randomUUID(),me:1,t:v,st:'wait',at:Date.now()};c().push(m);R.draw();bd.scrollTop=bd.scrollHeight;R.put('chats',R.chats).catch(()=>{});R.loop()}}
if(REAL)document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const i=b.id;if('back'in b.dataset)show('air');
 if(i==='rinv'||i==='rmove'){b.disabled=true;try{const r=await R.call({do:i==='rinv'?'invite':'move'});rlink(i==='rinv'?'i':'m',r.token)}catch(x){$('rl').textContent=x.code===429?RX().slow:RX().net}b.disabled=false}
 if(i==='ps'){try{await R.call({do:'me',name:$('pn').value,area:$('pa').value});await R.sync();show('ether');toast(RX().svd)}catch{toast(RX().net)}}
 if(b.dataset.light)R.call({do:'me',light:b.dataset.light}).then(()=>{if(R.mine)R.mine.light=b.dataset.light}).catch(()=>{});
 if(i==='rleave'&&$('lvc').checked){b.disabled=true;try{await R.call({do:'leave',sure:true});clearTimeout(R.t);R.s=null;await R.wipe();location.replace(location.pathname)}catch{b.disabled=false}}});

/* Гая */
const MAP=[['sos',/пожар|кръв|не диша|умира|напада|бие ме|спешн|инфаркт|удав|fire!|bleeding|not breathing|dying|attack|emergency|heart attack|drown|sangr|no respira|emergencia|incendio|dharura|anakufa|damu/],['route',/маршрут|стигна|път до|route|directions|get to|ruta|llegar|njia ya/],['earth:grant',/субсид|грант|документ|програм|grant|subsid|paper|benefit|ayuda econ|beca|corresponde|ruzuku|hati/],['earth:power',/(^|\s)ток|панел|батери|електр|слънч|power|electric|solar|battery|\bluz|panel|umeme|betri/],['water:seek',/търся|купя|назаем|looking for|borrow|busco|natafuta/],['earth:water',/вода|кладен|филтър|water|well|filter|agua|pozo|maji|kisima/],['earth:food',/храна|градин|семен|food|garden|seed|comida|huerto|chakula|bustani|mbegu/],['earth:net',/интернет|мреж|wi-?fi|сателит|internet|network|satellite|red\b|intaneti|mtandao/],['earth:home',/къщ|ремонт|покрив|инструмент|house|repair|roof|tool|casa|herramienta|nyumba|zana/],['fire:upload',/клип|видео|nft|качи|clip|video|upload|subir|pakia/],['ether:child',/дете|син|дъщер|child|son\b|daughter|hij[oa]|mtoto/],['ether:member',/членств|плат|токен|сребър|злат|member|pay|token|silver|gold|pagar|plata|oro\b|malipo|uanachama/],['ether:band',/гривна|wristband|bracelet|pulsera|bangili/],['ether:privacy',/вижда ме|скрий|поверит|privacy|hide|see me|privacidad|faragha/],['ether:lang',/език|language|idioma|lugha/],['water:hour',/(^|\s)час|урок|науч|lesson|learn|clase|aprender|somo/],['water:give',/давам|подар|излишн|обяв|give|post|publicar|regal|natoa|tangaz/],['air:',/човек|приятел|сам съм|говоря|обад|лекар|сестр|alone|talk|friend|nurse|doctor|solo|hablar|amig|peke|kuongea|rafiki/]];
const local=q=>{const s=q.toLowerCase(),m=MAP.find(x=>x[1].test(s));return m?{say:L.say[m[0].split(':')[0]],go:m[0]}:{say:L.say.none,go:''}};
const GO=new Set(MAP.map(m=>m[0]).concat('water:cause','air:ana','air:juma','air:leo'));
const PROMPT=()=>`You are Gaia, the heart of the GaiaSpeak app for life off the grid. The person pressed "I NEED". Help simply, warmly and briefly: at most 3 sentences and one next step. Answer in the language the person writes in; if unclear, in ${L.name}. Guide them to one place in the app.
Places (go): earth:power, earth:water, earth:food, earth:net, earth:grant, earth:home (knowledge and steps); air: (people), air:ana (nurse), air:juma (gives solar panels), air:leo; water:give, water:seek, water:hour (hour for hour), water:cause; fire:upload (upload a clip); ether:member, ether:child, ether:privacy, ether:lang, ether:band (the wristband, waiting list only); route (street map and directions); sos (danger to life: first tell them to call the local emergency number).
If unclear, ask one short question and set go "". Never promise money, treatment or laws you are not sure of. Never invent people. About the wristband say only that it is coming, no details. Return only JSON: {"say":"...","go":"..."}.
Conversation so far:\n`;
let sample;const getS=async()=>sample===undefined?(sample=await Promise.race([self.claude?.use?.('sample')??null,new Promise(r=>setTimeout(r,6000,null))]).catch(()=>null)):sample;
function need(pre){fresh=1;cur='need';const s=$('sheet');s.style.setProperty('--c','#e0202c');
 s.innerHTML=head('',U.nH,U.nP)+roll('<div class="msgs" aria-live="polite"></div><div class="tabs" id="chips"></div>')+`<form class="say"><input id="nq" aria-label="${U.nH}" placeholder="${U.nPh}" autocomplete="off"><button class="b" id="nb">${U.say}</button></form>`;
 s.querySelector('form').onsubmit=e=>{e.preventDefault();const v=$('nq').value.trim();if(v&&!busy){$('nq').value='';ask(v)}};s.hidden=false;unroll();paint();if(pre)ask(pre);else $('nq').focus()}
const label=g=>{const[k,h]=g.split(':');return g==='sos'?U.circle:U.open+': '+(g==='route'?U.cityH:k==='earth'&&h?L.top[TK.indexOf(h)][0]:E(k)[1])};
function paint(){const m=$('sheet').querySelector('.msgs');if(!m||cur!=='need')return;
 m.replaceChildren(...talk.map(x=>{const d=document.createElement('div');d.className='m '+(x.me?'me':'')+(x.go==='sos'?' sos':'');d.textContent=x.t;
  if(x.go){const b=document.createElement('button');b.className='b';b.style.cssText='display:block;margin-top:10px'+(x.go==='sos'?';background:#fff;color:#b3101c':'');b.textContent=label(x.go);b.onclick=()=>jump(x.go,x.t);d.append(b)}return d}));
 $('chips').innerHTML=talk.length?'':U.chips.map(t=>`<button class="b o" data-ask="${esc(t)}">${t}</button>`).join('');const b=$('sheet').querySelector('.body');b.scrollTop=b.scrollHeight}
function jump(go,say){if(go==='sos'){mine='red';if(off)lab.then(l=>l.sos());return show('air','ana',U.sosN)}if(go==='route'){close();return openCity()}const[k,h]=go.split(':');if(k==='earth')open=h;if(k==='water')tab=h||'give';show(k,h,say)}
async function ask(q){if(cur!=='need')return need(q);busy=true;talk.push({me:1,t:q});const w={t:U.think};talk.push(w);paint();let r=null;const quick=local(q);
 if(quick.go!=='sos'&&!off){try{const s=await getS();if(s)r=await s.json(PROMPT()+talk.slice(0,-1).slice(-8).map(x=>(x.me?'Person: ':'Gaia: ')+x.t).join('\n'),{cache:false})}catch(e){r=null}}
 if(!r||typeof r.say!=='string')r=quick;w.t=r.say;w.go=GO.has(r.go)?r.go:'';busy=false;paint()}
$('sol').onclick=()=>{zt=eNow()>.5?1:.052};$('lg').onclick=()=>show('ether','lang');
document.addEventListener('change',e=>{if(e.target.id==='nonet'){net(e.target.checked);show('air')}if(e.target.id==='ls'){setLang(e.target.value);show('ether','lang')}});
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.go){open=null;show(d.go)}else if('x'in d)close();else if('cx'in d){clearInterval(tm);$('city').hidden=true}else if(d.chat)chat(d.chat);else if(d.call)callP(d.call);else if(b.id==='end')hang();else if(b.id==='mycam')myCam();else if(b.id==='rye')answer();else if(b.id==='rno')endRing(true);else if('inc'in d){close();setTimeout(incoming,500,d.inc)}else if(d.sec){os=os===d.sec?'':d.sec;show('ether')}
 else if('tg'in d)b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true');
 else if(d.open){open=open===d.open?null:d.open;show('earth')}else if(d.tab){tab=d.tab;show('water')}else if(d.ask){if(!busy)ask(d.ask)}else if(d.toast)toast(d.toast);
 else if(d.light){mine=d.light;show('ether')}else if(d.mem){member=d.mem;show('ether')}else if(b.id==='route')openCity();else if(b.id==='join'){joined=true;show('ether')}
 else if(b.id==='up'){if(!CL.some(c=>!c[0]))CL.unshift(['',3,4,['#7b2d8b','#ff9f1c']]);show('fire');toast(U.upT)}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(ring)endRing(true);else if(!$('call').hidden)hang();else if(!$('city').hidden)$('city').hidden=true;else close()}});
if(REAL){const mark=f=>h=>`<div class="gaia">${RX().ex}</div>`+f(h);V.water=mark(V.water);V.fire=mark(V.fire);V.air=rair;V.ether=rether}
setLang(lg);if(REAL){document.body.classList.add('real');R.start()}
self.__t={get R(){return R},track,net,helio,incoming,get zoom(){return zoom},set zoom(v){zoom=v;zt=0},get pp(){return pp},get EP(){return EP},dij,loadCity,get C(){return C},local};
}
