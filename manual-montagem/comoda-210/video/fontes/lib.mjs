import http from 'http';import fs from 'fs';import path from 'path';
export const B='/tmp/claude-0/s/768570697043/scratchpad/vid/';
const S='/tmp/claude-0/s/768570697043/scratchpad/';
const MT={'.js':'text/javascript','.html':'text/html','.png':'image/png','.jpg':'image/jpeg','.woff2':'font/woff2','.css':'text/css'};
const FF=[['Barlow','barlow',[400,500,600,700]],['Barlow Condensed','barlow-condensed',[600,700]]];
export const fontCss=()=>{const ds=fs.readdirSync(B+'fonts').filter(d=>!d.endsWith('.tgz'));return FF.flatMap(([n,k,ws])=>{const d=ds.find(x=>x.startsWith('fontsource-'+k+'-')&&(k!=='barlow'||!x.includes('condensed')));return ws.map(w=>`@font-face{font-family:"${n}";font-weight:${w};src:url(/fonts/${d}/package/files/${k}-latin-${w}-normal.woff2)}`)}).join('\n')};
function guia(){let h=fs.readFileSync('/home/user/gustavo/manual-montagem/comoda-210/index.html','utf8');
 const R=(a,b)=>{if(!h.includes(a))throw Error('nao achei: '+a);h=h.replaceAll(a,b)};
 h=h.replace(/<link rel="(preconnect|stylesheet)"[^>]*>/g,'');h='<!doctype html><style>'+fontCss()+`
 .clean{grid-template:1fr/1fr!important}.clean .bar,.clean .ficha,.clean .top,.clean .hint,.clean #labels,.clean .leg{display:none!important}.clean #stage{grid-area:1/1!important}.hint{display:none!important}.alfa,.alfa body,.alfa .app,.alfa #stage{background:transparent!important}*{transition:none!important}::-webkit-scrollbar{display:none}</style>`+h;
 h=h.replaceAll('Guia do montador','Guia de montagem');R('https://cdn.jsdelivr.net/npm/three@0.170.0/','/three/');
 R('renderer.setAnimationLoop(() => {','window.__frame = (() => {');R('clock.getDelta()','window.__dt');
 R('performance.now() - lastUi > 120','true');R('behavior: "smooth"','behavior: "auto"');
 R('antialias: true }','antialias: true, preserveDrawingBuffer: true, alpha: true }');R('Math.min(devicePixelRatio, 1.5)','devicePixelRatio');
 R('window.guia = {','window.V3 = { STEPS, select, clearSel, THREE, scene, room, furniture, board, bodyG, items, showcase, camera, controls, cam(c){ userCam = true; camT = 1; const k = camFor(c); camera.position.copy(k.pos); controls.target.copy(k.target); controls.update(); aimSun(c[5] ?? 0, c[4] ?? 0, Math.min(2.6, Math.max(0.9, c[2] * 0.85))); $("vista").hidden = true; redraw(); }, prog(p, on){ playing = false; prog = p; apply(); if (on) playing = true; actUi(); playUi(); playing = false; }, spun(){ spun = 99; furniture.rotation.y = 0; redraw(); }, mem, faltaUi: () => faltaUi(), ui: () => ui() }; window.guia = {');
 return h}
export function serve(port){return new Promise(r=>{const s=http.createServer((q,a)=>{const u=decodeURIComponent(q.url.split('?')[0]);let f;
 if(u==='/guia.html'){a.setHeader('content-type','text/html');return a.end(guia())}
 if(u==='/fonts.css'){a.setHeader('content-type','text/css');return a.end(fontCss())}
 if(u.startsWith('/three/'))f=S+'three/node_modules/three/'+u.slice(7);else if(u.startsWith('/pg-'))f=S+u;else f=B+u;
 fs.readFile(f,(e,d)=>{if(e){a.statusCode=404;return a.end()}a.setHeader('content-type',MT[path.extname(f)]||'application/octet-stream');a.end(d)})}).listen(port,()=>r(s))})}
