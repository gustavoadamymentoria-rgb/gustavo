const c01=x=>Math.min(Math.max(x,0),1),sm=x=>{x=c01(x);return x*x*(3-2*x)},ph=(t,a,b)=>c01((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,mixA=(a,b,k)=>a.map((v,i)=>mix(v,b[i]??0,k)),out=x=>1-Math.pow(1-c01(x),4);
const F=[540,960,2],C=[390,780,2.4],BX=1.55,BZ=.75,PI=Math.PI;
const clean=(s)=>{app.className='app clean';guia.go(s,false);V3.spun()},cheia=(s)=>{app.className='app cheia';document.getElementById('fs').textContent='Sair da tela cheia';guia.go(s,false);V3.spun()};
const rnd=(s=>()=>{s=(s*16807)%2147483647;return s/2147483647})(4211);
const vazio=()=>{clean(0);V3.furniture.visible=false;V3.board.visible=false};
const madeira=()=>{let m;V3.items.forEach(i=>i.obj.traverse(o=>{if(!m&&o.isMesh&&o.material.map)m=o.material}));return m};
// queda com um quique curto; k em segundos desde a soltura, T tempo de queda
const cai=(u,T,h,q=.05)=>u<=0?h:u<T?h*(1-(u/T)**2):u<T+.16?q*h*4*((u-T)/.16)*(1-(u-T)/.16):0;
window.SHOTS={
 e_caixa:{vp:F,a:0,b:3.5,init(){vazio();const T=V3.THREE,b=this.b0=new T.Group(),w=1.12,h=.30,d=.56;
   const cv=document.createElement('canvas');cv.width=1120;cv.height=300;const x=cv.getContext('2d');x.fillStyle='#b98a57';x.fillRect(0,0,1120,300);for(let i=0;i<2600;i++){x.fillStyle=`rgba(${rnd()<.5?'90,55,20':'235,200,150'},.05)`;x.fillRect(rnd()*1120,rnd()*300,30+rnd()*60,1)}
   x.fillStyle='#f7f5f0';x.fillRect(720,60,320,180);x.fillStyle='#1d1a17';x.font='700 42px "Barlow Condensed"';x.fillText('MÓVEL',742,104);x.font='600 29px "Barlow Condensed"';x.fillText('Pedido entregue',742,136);for(let i=0,p=742;p<1015;i++){const q=2+Math.floor(rnd()*6);x.fillRect(p,156,q,64);p+=q+3+rnd()*5}
   x.strokeStyle=x.fillStyle='#5d3b1a';x.lineWidth=9;for(const p of[110,190]){x.beginPath();x.moveTo(p,210);x.lineTo(p,110);x.moveTo(p-26,140);x.lineTo(p,108);x.lineTo(p+26,140);x.stroke()}x.fillRect(76,222,150,9);x.font='700 46px "Barlow Condensed"';x.fillText('FRÁGIL',270,185);
   const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;const lm=c=>new T.MeshStandardMaterial({color:c,roughness:.9}),k=lm('#b98a57'),fr=new T.MeshStandardMaterial({map:tx,roughness:.9});
   const m=new T.Mesh(new T.BoxGeometry(w,h,d),[k,k,lm('#c39461'),k,fr,k]);m.position.y=h/2;m.castShadow=m.receiveShadow=true;b.add(m);
   const fita=new T.Mesh(new T.BoxGeometry(w+.004,.002,.07),lm('#d9bd8c'));fita.position.y=h+.001;b.add(fita);for(const s of[-1,1]){const f=new T.Mesh(new T.BoxGeometry(.002,.09,.07),lm('#d9bd8c'));f.position.set(s*(w/2+.001),h-.045,0);b.add(f)}V3.scene.add(b)},
  f(t){const y=cai(t+.12,.46,.95,.045);this.b0.position.y=y;this.b0.rotation.set(0,.16,y*.10);const k=sm(ph(t,.9,2.2));V3.cam([mix(-.10,.10,sm(t/3.5)),mix(.16,.12,k),mix(1.75,2.05,k)*1.0,mix(.50,.66,k),0,0])}},
 e_pecas:{vp:F,a:3.3,b:5.3,init(){vazio();const T=V3.THREE,M=madeira();this.p=[];const Q=[[1,2,.42,.78,.015],[3,2,.95,.42,.018],[10,1,.42,.76,.015],[9,3,.30,.80,.004],[8,2,.90,.07,.015],[12,1,.90,.07,.015],[7,10,.40,.36,.004],[6,10,.44,.15,.015],[5,10,.40,.11,.012],[4,20,.36,.11,.012]];let n=0;
   for(const[c,q,a,b,e]of Q)for(let i=0;i<q;i++){const m=new T.Mesh(new T.BoxGeometry(a,e,b),M);m.castShadow=m.receiveShadow=true;const g=n<9,r=g?.42:.95,an=n*2.399+rnd()*.5,rr=Math.sqrt((n+2)/63)*r;m.position.set(Math.cos(an)*rr*.72,0,Math.sin(an)*rr*1.12+.05);const o={m,y:.012+n*.0042,r:(rnd()-.5)*(g?.7:3.1),t:3.28+n*.0195,x:(rnd()-.5)*1.6,z:(rnd()-.5)*1.4};m.rotation.order='YXZ';V3.scene.add(m);this.p.push(o);n++}window.__n=n},
  f(t){for(const o of this.p){const u=t-o.t,y=cai(u,.32,1.5,.02),k=1-c01(u/.32);o.m.visible=u>0;o.m.position.y=o.y+y;o.m.rotation.set(o.x*k,o.r,o.z*k)}const k=sm(ph(t,3.3,5.3));V3.cam([mix(-.12,.12,k),mix(.98,1.08,k),mix(1.95,2.15,k),.02,-.12,0])}},
 e_ferr:{vp:F,a:5.05,b:9.8,init(){vazio();const T=V3.THREE;this.p=[];const add=(c,q,t0,dt)=>{const s=V3.showcase(c)[0];s.traverse(o=>{if(o.isMesh)o.castShadow=true});for(let i=0;i<q;i++){const w=new T.Group(),m=s.clone(true);w.add(m);w.rotation.order='YXZ';const L=c==='E'||c==='F';w.scale.setScalar(L?1.7:1.35);w.position.set((rnd()-.5)*.40,0,(rnd()-.5)*.62+.04);V3.scene.add(w);this.p.push({w,r:rnd()*6.28,x:(rnd()-.5)*5,z:(rnd()-.5)*5,t:t0+dt*i+rnd()*.05,y:.006+(L?.003:0),T:.2})}};
   const S=[['S',46],['B',20],['A',10],['R',4]];let t0=5.12;for(const[c,q]of S){add(c,q,t0,.75/80);t0+=q*.75/80}add('E',160,6.8,1.3/224);add('F',64,6.8+160*1.3/224,1.3/224);window.__n=this.p.length},
  f(t){for(const o of this.p){const u=t-o.t,k=1-c01(u/o.T);o.w.visible=u>0;o.w.position.y=o.y+cai(u,o.T,.34,.06);o.w.rotation.set(o.x*k,o.r,o.z*k)}const k=sm(ph(t,5.05,9.6));V3.cam([mix(-.1,.14,k),1.12,mix(.50,.60,k),.0,0,0])}},
 e_fone:{vp:C,a:10.9,b:12.5,init(){app.className='app';guia.go(0,false);V3.spun()},f(t){V3.cam([mix(.9,.35,out(ph(t,11.1,12.5))),.2,2.95,.43,0,0])}},
 e_passo:{vp:C,a:12.35,b:15.1,init(){app.className='app';guia.go(2,false)},f(t){const k=ph(t,12.5,14.9);V3.prog(mix(.62,.999,k),k<1);V3.cam(mixA([.35,.62,1.05,.05,BZ,BX],[.6,.42,1.5,.18,BZ,BX],sm(k)))}},
 e_volta:{vp:C,a:14.95,b:16.9,init(){cheia(11)},f(t){V3.prog(t<16.04?.995:mix(.995,.55,sm(ph(t,16.04,16.75))),true);const k=sm(ph(t,15.16,15.95));V3.cam([mix(.95,-.75,k),mix(.24,.28,k),2.75,.45,0,0])}},
 e_paraf:{vp:F,a:16.75,b:19.1,init(){clean(3)},f(t){const k=ph(t,16.8,18.9);V3.prog(mix(.14,.40,k),true);V3.cam([mix(1.0,.6,sm(k)),.55,mix(.42,.36,k),.03,BZ,BX-.21])}},
 e_fim:{vp:F,a:18.95,b:28.9,init(){clean(11)},f(t){V3.prog(mix(.40,1,ph(t,20.7,23.7)),false);const k=sm(ph(t,18.95,23.7)),d=ph(t,23.7,28.9);V3.cam([mix(-.7,-.32,k)+.55*sm(d),mix(.28,.2,k),mix(2.75,2.5,k)+.1*d,.43,0,0])}}
};
