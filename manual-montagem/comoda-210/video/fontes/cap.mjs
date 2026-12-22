import {createRequire} from 'module';const require=createRequire('/');const {chromium}=require('playwright');
import fs from 'fs';import {B,serve} from './lib.mjs';
const [,,name,mode,w0='0',wn='1']=process.argv;const FPS=30;const port=31000+Math.floor(Math.random()*20000);
const srv=await serve(port);const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const tmp=fs.readFileSync(B+'src/'+(name.startsWith('e_')?'shotse.js':name.startsWith('c_')?'shotsc.js':name.startsWith('b_')?'shotsb.js':'shots.js'),'utf8');globalThis.window={};(0,eval)(tmp);const S=globalThis.window.SHOTS[name];
const pg=await br.newPage({viewport:{width:S.vp[0],height:S.vp[1]},deviceScaleFactor:S.vp[2]});pg.on('pageerror',e=>console.log('ERRO',name,e.message));
await pg.goto(`http://localhost:${port}/guia.html`);await pg.waitForFunction(()=>window.guia&&window.V3,{timeout:90000});
await pg.addScriptTag({content:tmp});await pg.evaluate(()=>document.fonts.ready);
await pg.evaluate(n=>{window.app=document.getElementById('app');window.__dt=1/30;guia.fixa();SHOTS[n].init();window.dispatchEvent(new Event('resize'))},name);await pg.waitForTimeout(400);
const n0=Math.round(S.a*FPS),n1=Math.round(S.b*FPS);fs.mkdirSync(B+'shots/'+name,{recursive:true});
const stills=mode.startsWith('s:')?mode.slice(2).split(',').map(x=>Math.round(x*FPS)):null;const t0=Date.now();
for(let i=n0;i<=n1;i++){const want=stills?stills.includes(i):i%wn==w0;
 // o estado depende de toques anteriores: percorre todos, so desenha os que pede
 await pg.evaluate(([n,t,d])=>{SHOTS[n].f(t);if(d){guia.redraw();window.__frame();}},[name,i/FPS,want]);
 if(want)await pg.screenshot({path:B+`shots/${name}/${stills?'s':''}${String(i).padStart(5,'0')}.${S.alpha?'png':'jpg'}`,...(S.alpha?{type:'png',omitBackground:true}:{type:'jpeg',quality:93})});}
console.log(name,'ok',((Date.now()-t0)/1000).toFixed(1)+'s');await br.close();srv.close();
