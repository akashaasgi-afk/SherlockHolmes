// Renders Gaia's music to a WAV file, exactly as a listener's phone would calculate it.
// node tools/ears/render.js STYLE OUT.wav [taste.json] [from second] [seconds] [sound to leave out, e.g. s:shl or n:sax, or -] [day: for style world 0 = Bulgaria, 1 = Tanzania, 2 = India, 3 = Japan, 4 = Ireland]
const fs=require('fs'),os=require('os'),path=require('path'),cp=require('child_process'),D=path.join(__dirname,'../../radio/'),R=44100;
const[,,style,out,tasteFile,from='70',sec='110',mute,day='0']=process.argv,C=path.join(os.tmpdir(),'gaia-decoded');fs.mkdirSync(C,{recursive:true});
new Function('module',fs.readFileSync(D+'core.js','utf8')+';globalThis.X={Mixer,ORDER,LINES,RATE}')({});
const dec=(f,r)=>{const c=path.join(C,path.basename(f)+r);if(!fs.existsSync(c))fs.writeFileSync(c,cp.execFileSync('ffmpeg',['-v','error','-i',f,'-ac','1','-ar',''+r,'-f','f32le','pipe:1'],{maxBuffer:1e9}));const o=fs.readFileSync(c);return new Float32Array(o.buffer.slice(o.byteOffset,o.byteOffset+o.length))};
const trim=(x,k)=>{let i=0;while(i<x.length&&Math.abs(x[i])<k)i++;return x.subarray(i)},vox={};
const m=new X.Mixer(R,vox,36e5*(499602+24*day)+1000*from,{tastes:tasteFile&&tasteFile!=='-'?JSON.parse(fs.readFileSync(tasteFile)):{},order:X.ORDER.concat(X.ORDER),force:style});
m.need=ids=>{for(const i of ids)if(!vox[i]){const k=i[1]==='_'?i[0]:'v',f=D+(k==='v'?'v/'+i:k==='g'?'song/'+i.slice(2):'s/'+i.slice(2))+'.mp3';if(fs.existsSync(f))vox[i]=k==='v'?dec(f,24000):trim(dec(f,X.RATE[k]),k==='g'?.3:.02)}};
if(mute&&mute!=='-'){const add=m.add;m.add=function(k,e,f,p){const n=e[0]==='s'||e[0]==='n'?e[0]+':'+e[3][0]:e[0];if(!mute.split(',').includes(n))add.call(this,k,e,f,p)}}
const parts=[];for(let i=0;i<sec/2;i++){const[l,r]=m.render(2*R),b=new Float32Array(l.length*2);for(let j=0;j<l.length;j++){b[2*j]=l[j];b[2*j+1]=r[j]}parts.push(Buffer.from(b.buffer))}
cp.execFileSync('ffmpeg',['-y','-v','error','-f','f32le','-ar',''+R,'-ac','2','-i','pipe:0',out],{input:Buffer.concat(parts)});
