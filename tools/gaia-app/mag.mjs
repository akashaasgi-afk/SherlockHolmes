import g from 'geomagnetism';import fs from 'fs';
const m=g.model(new Date('2027-01-01'),{allowOutOfBoundsModel:true}),o=[];
for(let la=-85;la<=85;la+=5)for(let lo=-180;lo<180;lo+=5){const p=m.point([la,lo]);o.push(Math.round(p.decl),Math.round(p.incl),Math.round(p.f/100))}
fs.writeFileSync('site/mag.json',JSON.stringify(o));console.log(o.length,fs.statSync('site/mag.json').size);
for(const[n,a]of[['Boulder',[40.137,-105.237]],['Guam',[13.59,144.87]],['Sofia',[42.7,23.3]]]){const p=m.point(a);console.log(n,Math.round(p.f),p.decl.toFixed(1),p.incl.toFixed(1))}
// мрежа
