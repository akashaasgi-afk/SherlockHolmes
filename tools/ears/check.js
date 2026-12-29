// Release check: a whole hour of every style (SEC=600 for a quick look) and parts of all 36 countries. node tools/ears/check.js  -> ends with OK or FAIL (exit code 1)
// bad = broken samples (would silence the radio), late = a voice that was not loaded in time, missing = a sound file that does not exist
const fs=require('fs'),path=require('path'),D=path.join(__dirname,'../../radio/'),R=8000;
new Function('module',fs.readFileSync(D+'core.js','utf8')+';globalThis.X={Mixer,STYLES,ORDER,LINES,SONGS,RATE,nationAt}')({});
const file=i=>D+(i.startsWith('g_')?'song/'+i.slice(2):i[1]==='_'?'s/'+i.slice(2):'v/'+i)+'.mp3',len=i=>i.startsWith('g_')?70*24000:i[1]==='_'?60000:(X.LINES[i]?.[1]||1)*24000;
const inline=fs.readFileSync(D+'radio.js','utf8');let fail=0;
const run=(style,from,sec)=>{const vox=new Proxy({},{get:(t,k)=>typeof k==='string'?(t[k]??=new Float32Array(len(k)).fill(.05)):undefined}),need=new Set(),miss=new Set();let late=0,bad=0,sung=0,said=0;
  const m=new X.Mixer(R,vox,from,{tastes:{},order:X.ORDER.concat(X.ORDER),force:style});m.need=a=>a.forEach(i=>{need.add(i);if(!fs.existsSync(file(i))&&!inline.includes(i+':'))miss.add(i)});
  m.tell=i=>{if(i.includes('/'))sung++;else{said++;if(!need.has(i)&&!i.startsWith('world'))late++}};
  for(let i=0;i<sec/4;i++)for(const c of m.render(R*4))for(const v of c)if(!Number.isFinite(v))bad++;
  if(bad||late||miss.size)fail++;console.log(style==='world'?X.nationAt(from).n:style,'bad',bad,'late',late,'missing',[...miss].join()||0,'spoken',said,'sung lines',sung)};
// the work is shared between the processor's cores; of every country three minutes from each quarter of its hour are played
const jobs=[...Object.keys(X.STYLES).filter(s=>s!=='world').map(s=>[s,36e5*497000,+(process.env.SEC||3600)]),...Array.from({length:36},(_,d)=>[0,1,2,3].map(q=>['world',864e5*(20816+d)+18*36e5+q*9e5+(q?1e5:0),180])).flat()];
if(process.argv[2]){const[a,b]=process.argv[2].split('/').map(Number);jobs.forEach((j,i)=>{if(i%b===a)run(...j)});process.exit(fail?1:0)}
const N=require('os').cpus().length;let left=N,bad=0;for(let i=0;i<N;i++)require('child_process').spawn(process.execPath,[__filename,i+'/'+N],{stdio:'inherit'}).on('exit',c=>{bad+=c?1:0;if(!--left){console.log(bad?'FAIL':'OK');process.exit(bad?1:0)}});
