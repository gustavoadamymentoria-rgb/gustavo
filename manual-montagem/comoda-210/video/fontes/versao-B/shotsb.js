const c01=x=>Math.min(Math.max(x,0),1),sm=x=>{x=c01(x);return x*x*(3-2*x)},ph=(t,a,b)=>c01((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,mixA=(a,b,k)=>a.map((v,i)=>mix(v,b[i]??0,k)),out=x=>1-Math.pow(1-c01(x),4);
const F=[540,960,2],C=[390,780,2.4],BX=1.55,BZ=.75,PI=Math.PI;
const clean=(s)=>{app.className='app clean';guia.go(s,false);V3.spun()},cheia=(s)=>{app.className='app cheia';document.getElementById('fs').textContent='Sair da tela cheia';guia.go(s,false);V3.spun()};
window.SHOTS={
 b_hero:{vp:F,a:0,b:5,init(){clean(0)},f(t){const k=out(t/3.6);V3.cam([mix(1.0,-0.42,k),mix(.05,.24,k),mix(1.25,2.45,k),mix(.62,.44,k),0,0])}},
 b_salta:{vp:[540,960,2],alpha:1,a:23.2,b:26.9,init(){document.documentElement.classList.add('alfa');clean(0);V3.scene.background=null;V3.room.visible=false;
   this.l=V3.items.filter(i=>i.vis).map(i=>{const c=i.obj.userData.code,p=i.base;let v=null,d=0;
    if(c==='G'){const row=Math.round(p.y/.155),s=p.x<0?-1:1;v=[s*.30,(row-2.5)*.045,.62+row*.05];d=.02+(5-row)*.05+(s>0?.03:0)}
    else if(c==='3')v=[0,.42,0],d=.3;else if(c==='1')v=[(p.x<0?-1:1)*.62,0,0],d=.36;else if(c==='2')v=[(p.x<0?-1:1)*.62,0,0],d=.36;else if(c==='9')v=[0,0,-.55],d=.42;else if(c==='11')v=[0,-.22,0],d=.4;else if(c==='8')v=[0,-.30,p.z>0?.18:-.18],d=.44;else if(c==='12')v=[0,0,-.3],d=.44;else if(c==='10')v=[0,.0,0];
    return{i,v,d}})},
  f(t){V3.prog(1,false);const T=ph(t,24.35,26.5);this.l.forEach(({i,v,d})=>{if(!v){i.obj.visible=T<=0;return}const k=out((T-d*.9)/.5);i.obj.position.set(i.base.x+v[0]*k,i.base.y+v[1]*k,i.base.z+v[2]*k);if(i.obj.userData.code==='G')i.obj.children.forEach(c=>c.visible=true)});
   const k=sm(ph(t,23.2,26.9));V3.cam([mix(-.95,.62,k),mix(.12,.36,k),mix(2.5,3.75,sm(ph(t,24.2,25.8))),.44,0,0])}},
 b_confere:{vp:C,a:26.65,b:28.65,init(){app.className='app';const g=guia;V3.mem.ok.length=0;g.go(1,false);V3.prog(1,false);const A=[...document.querySelectorAll('.chk')].map(b=>b.dataset.k);V3.mem.ok=[];V3.ui();this.A=A;this.n=0},
  f(t){V3.prog(1,false);V3.cam([0,1.08,4.75,0,.2,0]);const n=Math.floor(ph(t,26.95,28.45)*13);while(this.n<n){document.querySelectorAll('.chk')[this.n++].click()}const f=document.getElementById('ficha');this.y??=document.querySelector('.chk').getBoundingClientRect().top+f.scrollTop-f.getBoundingClientRect().top-50;f.scrollTop=this.y+Math.max(0,ph(t,26.95,28.45)*13-2.2)*66}},
 b_acoes:{vp:C,a:28.5,b:31.25,init(){app.className='app';guia.go(2,false)},f(t){const k=ph(t,28.6,31.1);V3.prog(mix(.01,.99,k),k<1);V3.cam(mixA([.35,.75,1.05,.04,BZ,BX],[.6,.42,1.5,.18,BZ,BX],sm(k)))}},
 b_cola:{vp:F,a:31.05,b:32,init(){clean(2)},f(t){V3.prog(mix(.09,.24,ph(t,31.05,32)),true);V3.cam([mix(.1,.45,ph(t,31.05,32)),.5,.44,.06,BZ,BX-.19])}},
 b_cavilha:{vp:F,a:31.85,b:33.05,init(){clean(2)},f(t){V3.prog(mix(.445,.55,ph(t,31.85,33)),true);V3.cam([mix(.55,.2,ph(t,31.85,33)),.45,.44,.06,BZ,BX-.19])}},
 b_paraf:{vp:F,a:32.9,b:34.35,init(){clean(3)},f(t){V3.prog(mix(.14,.34,ph(t,32.9,34.3)),true);V3.cam([mix(.95,.6,ph(t,32.9,34.3)),.55,.38,.03,BZ,BX-.21])}},
 b_toca:{vp:C,a:34.2,b:37.8,init(){app.className='app';guia.go(3,false);V3.prog(.545,false)},f(t){V3.prog(.545,false);V3.cam([mix(.75,.5,ph(t,34.2,37.8)),.55,.52,.03,BZ,BX-.21]);if(t>=36.2&&!this.s){this.s=1;guia.select('S')}}},
 b_volta:{vp:C,a:41.2,b:45,init(){cheia(11)},f(t){V3.prog(t<42.45?mix(.8,.995,ph(t,41.2,42.35)):mix(.995,.62,sm(ph(t,42.45,43.15))),true);const k=sm(ph(t,43.1,44.55));V3.cam([mix(.5,PI+.45,k),mix(.24,.28,k),2.75,.45,0,0])}},
 b_split:{vp:[540,480,2],a:44.85,b:49.75,init(){clean(7)},f(t){const k=ph(t,45,49.3);V3.prog(mix(.02,1,k),k<1);V3.cam([mix(.75,-.5,sm(k)),.5,2.15,.14,.05,0])}},
 b_fim:{vp:F,a:49.6,b:57.4,init(){clean(11)},f(t){V3.prog(mix(.42,1,ph(t,50.7,53.0)),false);const k=sm(ph(t,49.6,53.2)),d=ph(t,53,57.4);V3.cam([mix(-.75,-.35,k)+.5*sm(d),mix(.3,.2,k),mix(2.75,2.55,k)+.12*d,.43,0,0])}}
};
