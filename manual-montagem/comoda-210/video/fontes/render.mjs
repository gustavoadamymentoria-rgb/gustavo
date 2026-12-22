import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');import {serve,B} from './lib.mjs';import fs from 'fs';
const [,,m,a,b,V='']=process.argv;const port=10000+Math.floor(Math.random()*20000),s=await serve(port),br=await chromium.launch(),p=await br.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
await p.goto(`http://localhost:${port}/src/comp${V}.html`);await p.evaluate(()=>Promise.all(['700 50px "Barlow Condensed"','400 50px Barlow','500 50px Barlow','600 50px Barlow','700 50px Barlow'].map(f=>document.fonts.load(f))));
const L=m==='s'?a.split(',').map(x=>Math.round(x*30)):Array.from({length:b-a},(_,i)=>+a+i);const dir=B+(m==='s'?(process.env.ST||'st/'):V==='e'?'oute/':V==='c'?'outc/':V?'outb/':'out/');fs.mkdirSync(dir,{recursive:true});
for(const i of L){const d=await p.evaluate(async i=>{await draw(i/30);return cv.toDataURL('image/jpeg',.95).slice(23)},i);fs.writeFileSync(dir+String(i).padStart(5,'0')+'.jpg',Buffer.from(d,'base64'))}
await br.close();s.close();
