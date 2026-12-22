// video do site (16:9). Tempo local de cada cena, em segundos.
const c01=x=>Math.min(Math.max(x,0),1),sm=x=>{x=c01(x);return x*x*(3-2*x)},ph=(t,a,b)=>c01((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,mixA=(a,b,k)=>a.map((v,i)=>mix(v,b[i]??0,k)),out=x=>1-Math.pow(1-c01(x),4);
const W=[1280,720,1.5],L=[1280,617,1.5],C=[390,780,2],PI=Math.PI,$q=s=>document.querySelector(s);
const pad=c=>[0,1,2,3,4,5].map(i=>c[i]??0);
const clean=s=>{app.className='app clean';guia.go(s,false);V3.spun()},norm=s=>{app.className='app';guia.go(s,false);V3.spun()};
// camera da acao, com passagem suave de uma acao para a outra (d = parte da etapa gasta na passagem)
const camAt=(s,p,d=.09)=>{const A=V3.STEPS[s].acts;let i=A.findIndex(x=>p<x[0]-1e-6);if(i<0)i=A.length-1;const c=pad(A[i][2]);if(!i)return c;return mixA(pad(A[i-1][2]),c,sm((p-A[i-1][0])/d))};
const run=(s,p,on=true,d)=>{V3.prog(p,on&&p<1);V3.cam(camAt(s,p,d))};
const press=(sel,on)=>document.querySelectorAll(sel).forEach(b=>b.setAttribute('aria-pressed',String(on)));
// capa/abertura: comoda que se abre em pecas, fundo transparente; d = versao desenho
const capa=d=>({vp:[1280,720,1.5],alpha:1,a:0,b:6.6,init(){document.documentElement.classList.add('alfa');clean(0);if(d)$q('#modo').click();V3.scene.background=null;V3.room.visible=false;
  V3.scene.traverse(o=>{if(o.type==='GridHelper'||(o.isLineSegments&&o.parent===V3.scene))o.visible=false});
  this.l=V3.items.filter(i=>i.vis).map(i=>{const c=i.obj.userData.code,p=i.base;let v=null,d=0;
   if(c==='G'){const row=Math.round(p.y/.155),s=p.x<0?-1:1;v=[s*.09,(row-2.5)*.055,.20+(5-row)*.075];d=.02+(5-row)*.05+(s>0?.03:0)}
   else if(c==='3')v=[0,.36,0],d=.25;else if(c==='1'||c==='2')v=[(p.x<0?-1:1)*.36,0,0],d=.3;else if(c==='9')v=[0,0,-.4],d=.36;else if(c==='11')v=[0,-.14,0],d=.36;else if(c==='8')v=[0,-.2,p.z>0?.12:-.12],d=.36;else if(c==='12')v=[0,0,-.2],d=.36;else if(c==='10')v=[0,0,0],d=.3;return{i,v,d}})},
 f(t){V3.prog(1,false);const T=ph(t,1.5,4.3);this.l.forEach(({i,v,d})=>{if(!v){i.obj.visible=T<=0;return}const k=out((T-d*.9)/.6);i.obj.position.set(i.base.x+v[0]*k,i.base.y+v[1]*k,i.base.z+v[2]*k);if(i.obj.userData.code==='G')i.obj.children.forEach(c=>c.visible=true)});
  const k=sm(t/6);V3.cam([mix(-.85,-.52,k),mix(.14,.25,k),mix(2.7,3.75,sm(ph(t,1.2,3.6))),.45,0,mix(-.45,-.66,k)])}});
window.SHOTS={
 c_capa:capa(0),c_capd:capa(1),
 c_hero:{vp:[1280,720,1.5],a:0,b:6.6,init(){clean(0)},f(t){const k=out(t/6.5);V3.cam([mix(-1.0,.38,k),mix(.06,.2,k),mix(1.5,3.0,k),mix(.62,.42,k),0,mix(-.1,-.68,out(t/4.5))])}},
 c_over:{vp:W,a:0,b:8,init(){norm(0)},f(t){V3.cam([mix(-.45,.65,sm(t/8)),.2,2.95,.43,0,0])}},
 c_overp:{vp:C,a:0,b:8,init(){norm(0)},f(t){V3.cam([mix(.65,-.35,sm(t/8)),.2,2.95,.43,0,0])}},
 c_conf:{vp:W,a:0,b:12,init(){norm(1);V3.mem.ok.length=0;V3.ui();this.n=0;this.A=[...document.querySelectorAll('.chk')].map(b=>b.dataset.k);navigator.clipboard.writeText=async()=>{}},
  f(t){V3.prog(ph(t,.2,2.4),false);if(t>2.4)V3.prog(1,false);V3.cam([0,1.08,4.75,0,.2,0]);const f=$q('#ficha'),q=ph(t,2.9,7.2)*28,n=Math.floor(q);while(this.n<n){const b=document.querySelectorAll('.chk')[this.n++];if(!['C','T'].includes(b.dataset.k))b.click()}
   this.y??=$q('.chk').getBoundingClientRect().top+f.scrollTop-150;const mx=f.scrollHeight-f.clientHeight;f.scrollTop=t<2.9?mix(0,this.y,sm(ph(t,2.0,2.9))):Math.min(mx,this.y+Math.max(0,q-3)*59);if(t>7.2)f.scrollTop=mix(f.scrollTop,mx,sm(ph(t,7.2,7.8)));
   if(t>=9.4&&!this.x){this.x=1;$q('#falta button').click()}}},
 c_lat:{vp:W,a:0,b:12,init(){norm(2)},f(t){run(2,ph(t,.5,11.6)*.9999,true,.1)}},
 c_volta:{vp:W,a:0,b:15,init(){norm(3)},f(t){let p;if(t<5)p=mix(.0,.545,ph(t,.2,5));else if(t<7)p=.545;else p=mix(.121,.545,ph(t,7,t<10.2?13.2:13.2));
   // depois de "Mais devagar" a animacao anda na metade da velocidade
   if(t>=7){const v=t<10.2?(t-7)*.055:3.2*.055+(t-10.2)*.0275;p=Math.min(.545,.121+v)}
   press('[data-vel]',t>=10.2);const c=camAt(3,p,.1),c1=pad(V3.STEPS[3].acts[1][2]);V3.prog(p,p<.545);const z=t<7?c:mixA([1.05,.62,.62,.03,.75,1.34],c1,sm(ph(t,7,10)));V3.cam(t<7?c:z)}},
 c_gav:{vp:L,a:0,b:8.2,init(){clean(4);this.s=4},f(t){const s=t<2.3?4:t<4.9?5:6;if(s!==this.s){this.s=s;clean(s)}const p=s===4?mix(.02,.8,ph(t,0,2.3)):s===5?mix(.02,.9,ph(t,2.3,4.9)):mix(.02,1,ph(t,4.9,7.6));run(s,Math.min(p,.9999),true,.14)}},
 c_gira:{vp:W,a:0,b:16,init(){norm(7);V3.prog(1,false)},
  f(t){V3.prog(1,false);const c0=pad(V3.STEPS[7].acts[5][2]),a=sm(ph(t,.9,3.0)),z=sm(ph(t,3.4,4.8)),b=sm(ph(t,6.3,7.2));let c=mixA(c0,[.85,.42,2.0,.15,.08,-.05],a);c=mixA(c,[.62,.4,1.2,.15,.3,.3],z);c=mixA(c,c0,b);
   if(t>8.4)c=mixA(c0,[.95,.4,1.45,.2,.2,.12],sm(ph(t,8.8,10.4)));V3.cam(c);$q('#vista').hidden=!(t>.95&&t<6.3);if(t>=9.4&&!this.s){this.s=1;V3.select('A')}if(t>=14.6&&this.s===1){this.s=2;V3.clearSel()}}},
 c_desf:{vp:W,a:0,b:2.6,init(){norm(8)},f(t){run(8,mix(.0,.66,ph(t,.1,9.6)),true,.11)}},
 c_desd:{vp:W,a:1.1,b:8.8,init(){norm(8);$q('#modo').click()},f(t){run(8,mix(.0,.66,ph(t,.1,9.6)),true,.11)}},
 c_desg:{vp:W,a:7.4,b:9.6,init(){norm(8)},f(t){run(8,mix(.0,.66,ph(t,.1,9.6)),true,.11)}},
 c_full:{vp:W,a:0,b:9.2,init(){norm(9)},f(t){const on=t>=1.5;app.className=on?'app cheia':'app';$q('#fs').textContent=on?'Sair da tela cheia':'Tela cheia';if(on!==this.o){this.o=on;window.dispatchEvent(new Event('resize'));guia.rs&&guia.rs()}press('[data-voz]',t>=4.4);run(9,mix(.0,.9,ph(t,.2,9)),true,.1)}},
 c_cont:{vp:C,a:0,b:6.4,init(){V3.mem.step=10;norm(0);V3.mem.step=10;V3.ui()},f(t){if(t<2.7)V3.cam([mix(.3,.6,t/2.7),.2,2.95,.43,0,0]);else{if(!this.g){this.g=1;norm(10)}run(10,mix(0,.62,ph(t,2.9,6.4)),true,.12)}}},
 c_corpo:{vp:L,a:0,b:12.4,init(){clean(9);this.s=9},f(t){const s=t<2.7?9:t<6.3?10:11;if(s!==this.s){this.s=s;clean(s)}
   if(s===9){V3.prog(mix(.9,1,ph(t,.5,2.3))*.99999,true);V3.cam(mixA([-.3,.3,1.7,.18,.44,-.1],[.5,.25,2.9,.43,0,0],sm(ph(t,.3,2.3))))}
   else if(s===10){const p=mix(.05,1,ph(t,2.7,6.1));V3.prog(Math.min(p,.9999),true);V3.cam([mix(PI-.75,PI-.3,sm(ph(t,2.7,6.3))),.2,2.45,.45,0,0])}
   else{const k=ph(t,6.3,12);V3.prog(k<.2?mix(.02,.38,k/.2):mix(.4,1,(k-.2)/.8)*.99999,true);V3.cam(k<.2?[.42,-.02,.95,.8,.08,-.24]:mixA([.42,-.02,.95,.8,.08,-.24],[mix(.9,.45,k),.24,2.6,.45,0,0],sm((k-.2)/.22)))}}},
 c_fim:{vp:[1280,720,1.5],a:0,b:6,init(){clean(11);V3.prog(1,false)},f(t){V3.prog(1,false);V3.cam([mix(.45,-.35,sm(t/7)),.2,mix(2.6,2.35,t/6),.42,0,0])}}
};
