// cada cena: tamanho, intervalo na linha do tempo da narracao e o que acontece em cada instante
const c01=x=>Math.min(Math.max(x,0),1),sm=x=>{x=c01(x);return x*x*(3-2*x)},ph=(t,a,b)=>c01((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,mixA=(a,b,k)=>a.map((v,i)=>mix(v,b[i]??0,k));
const F=[540,960,2],C=[390,780,2.4];
const M0=[-0.5,0.22,2.55,0.42,0,0];
window.SHOTS={
 hero:{vp:F,a:0,b:4.3,init(){app.className='app clean';guia.go(0);V3.spun()},f(t){V3.cam([mix(-0.95,0.42,sm(t/4.6)),mix(0.34,0.16,sm(t/4.6)),mix(2.05,2.5,sm(t/4)),0.44,0,0])}},
 draw:{vp:F,a:17,b:19.6,init(){app.className='app clean';guia.go(0);V3.spun();document.getElementById('modo').click()},f(t){V3.cam(M0)}},
 foto:{vp:F,a:17,b:20.3,init(){app.className='app clean';guia.go(0);V3.spun()},f(t){const k=sm(ph(t,19.1,20.8));V3.cam([mix(-0.5,0.25,k),0.22,2.55,0.42,0,0])}},
 gira:{vp:C,a:19.7,b:24.15,init(){app.className='app cheia';document.getElementById('fs').textContent='Sair da tela cheia';guia.go(0);V3.spun()},
  f(t){const k=sm(ph(t,21.5,22.95)),z=sm(ph(t,23.0,23.95));V3.cam([mix(0.75,-0.75,k),mix(0.2,0.3,k),mix(2.7,1.6,z),mix(0.43,0.62,z),mix(0,0.12,z),mix(0,-0.2,z)])}},
 encaixa1:{vp:C,a:24.1,b:25.45,init(){app.className='app cheia';document.getElementById('fs').textContent='Sair da tela cheia';guia.go(2,false)},f(t){const k=ph(t,24.1,25.45);V3.prog(mix(0.7,0.995,k),true);V3.cam([mix(0.35,0.75,k),0.42,1.35,0.18,0.75,1.55])}},
 encaixa2:{vp:C,a:25.35,b:27.05,init(){app.className='app cheia';document.getElementById('fs').textContent='Sair da tela cheia';guia.go(7,false)},f(t){const k=ph(t,25.35,26.9);V3.prog(mix(0.03,0.99,k),true);V3.cam([mix(0.55,-0.45,k),0.55,2.35,0.14,0.05,0])}},
 repete:{vp:C,a:26.95,b:34.4,init(){app.className='app';guia.go(3,false);V3.prog(0.54,false)},
  f(t){if(t<28.3){V3.prog(0.545,false)}else{V3.prog(mix(0.12,0.545,ph(t,28.35,31.0)),t<31.0)}
   const s=ph(t,28.3,29.6);V3.cam(t<28.3?[0.75,0.6,0.62,0.03,0.75,1.34]:mixA([1.05,0.62,0.66,0.03,0.75,1.34],[0.6,0.55,0.52,0.03,0.75,1.34],sm(ph(t,28.3,31.2))));
   if(t>=31.55&&!this.s){this.s=1;guia.select('S')} if(this.s)V3.cam(mixA([0.6,0.55,0.52,0.03,0.75,1.34],[0.45,0.5,0.5,0.03,0.75,1.34],ph(t,31.5,34.4)))}},
 falta:{vp:C,a:34.3,b:39.6,init(){app.className='app';const all=[...document.querySelectorAll('.chk')];V3.mem.ok.length=0;guia.go(1,false);V3.prog(1,false);
   const A=[...document.querySelectorAll('.chk')].map(b=>b.dataset.k);this.k=A;V3.mem.ok=A.filter(c=>!['1','2','3','4','C','T'].includes(c));V3.ui();navigator.clipboard.writeText=async()=>{};this.done={}},
  f(t){V3.prog(1,false);V3.cam([0,1.08,4.75,0,0.2,0]);const f=document.getElementById('ficha');
   [['1',34.75],['2',35.0],['3',35.25],['4',35.5]].forEach(([c,a])=>{if(t>=a&&!this.done[c]){this.done[c]=1;document.querySelector(`.chk[data-k="${c}"]`).click()}});
   const y0=document.querySelector('.chk').getBoundingClientRect().top+f.scrollTop-f.getBoundingClientRect().top-50;
   f.scrollTop=t<35.7?mix(y0-30,y0,sm(ph(t,34.3,34.7))):mix(y0,f.scrollHeight-f.clientHeight,sm(ph(t,35.75,36.6)));
   if(t>=37.05&&!this.done.x){this.done.x=1;document.querySelector('#falta button').click()}}},
 fim:{vp:F,a:39.5,b:49.0,init(){app.className='app clean';guia.go(11,false)},f(t){V3.prog(mix(0.42,1,ph(t,40.3,43.3)),false);const k=sm(ph(t,39.5,43.6)),d=ph(t,43.4,49);V3.cam([mix(0.75,0.42,k)-0.55*sm(d),mix(0.3,0.2,k),mix(2.75,2.55,k)+0.12*d,0.43,0,0])}}
};
