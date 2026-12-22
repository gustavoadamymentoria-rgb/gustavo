h=open('comp.html').read()
i=h.index('let TT=0;async function draw')
H=h[:i]
def R(a,b):
    global H
    assert H.count(a)==1,(H.count(a),a[:60]);H=H.replace(a,b)
import re
a=H.index('const RG=');b=H.index('\n',a)
H=H[:a]+"const RG={b_hero:[0,5],b_salta:[23.2,26.9],b_confere:[26.65,28.65],b_acoes:[28.5,31.25],b_cola:[31.05,32],b_cavilha:[31.85,33.05],b_paraf:[32.9,34.35],b_toca:[34.2,37.8],b_volta:[41.2,45],b_split:[44.85,49.75],b_fim:[49.6,57.4]};"+H[b:]
R(".padStart(5,'0')}.jpg`)}",".padStart(5,'0')}.${n==='b_salta'?'png':'jpg'}`)}")
R("ph(TT,20.05,21)","ph(TT,ENT[0],ENT[0]+.95)")
R("!k.includes('pg-')","!k.includes('pg-')&&!k.includes('/b/')")
QR=open('../b/qr.json').read()
H+='''
let TT=0,ENT=[22.0];const DK='#1b1815',OR='#f08a3c',QR='''+QR+''';
const stop0=(t,a,b)=>c01((t-a)/(b-a));
function dark(t){g.fillStyle=DK;g.fillRect(0,0,W,H);const x=W/2+Math.sin(t*.6)*380,y=960+Math.cos(t*.43)*260,q=g.createRadialGradient(x,y,40,x,y,1050);q.addColorStop(0,'rgba(196,98,34,.46)');q.addColorStop(1,'rgba(196,98,34,0)');g.fillStyle=q;g.fillRect(0,0,W,H)}
function shake(t,a,p,d=.4){const k=1-ph(t,a,a+d);if(t<a||k<=0)return;g.translate(Math.sin(t*95)*p*k*k,Math.cos(t*83)*p*k*k)}
function qr(cx,cy,s,k=1){g.save();g.translate(cx,cy);g.scale(k,1);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=60;g.shadowOffsetY=24;g.fillStyle='#fff';rr(-s/2-46,-s/2-46,s+92,s+92,34);g.fill();g.shadowColor='transparent';g.fillStyle='#16130f';const n=QR.length,u=s/n;QR.forEach((r,y)=>r.forEach((v,x)=>{if(v)g.fillRect(-s/2+x*u,-s/2+y*u,u+.6,u+.6)}));g.restore()}
const scan=new OffscreenCanvas(700,1400);function scanUi(t){const c=scan.getContext('2d');c.fillStyle='#2b2622';c.fillRect(0,0,700,1400);const z=1+.06*Math.sin(t*3),s=380*z;c.save();c.translate(350,640);c.rotate(.05*Math.sin(t*2.2));c.fillStyle='#fff';c.fillRect(-s/2-26,-s/2-26,s+52,s+52);c.fillStyle='#16130f';const u=s/QR.length;QR.forEach((r,y)=>r.forEach((v,x)=>{if(v)c.fillRect(-s/2+x*u,-s/2+y*u,u+.6,u+.6)}));c.restore();const ok=ph(t,22.85,23.05),b=mix(300,232,sm(ph(t,22.3,22.95)));c.strokeStyle=ok>0?'#4fc27c':OR;c.lineWidth=14;c.lineCap='round';for(const[sx,sy]of[[-1,-1],[1,-1],[1,1],[-1,1]]){c.beginPath();c.moveTo(350+sx*b,640+sy*(b-90));c.lineTo(350+sx*b,640+sy*b);c.lineTo(350+sx*(b-90),640+sy*b);c.stroke()}if(ok<=0){const y=640-b+((t*1.6)%1)*2*b;c.strokeStyle='rgba(240,138,60,.8)';c.lineWidth=6;c.beginPath();c.moveTo(350-b,y);c.lineTo(350+b,y);c.stroke()}c.fillStyle='#fff';c.textAlign='center';c.font='600 40px Barlow';c.fillText(ok>0?'Abrindo o manual':'Aponte para o código',350,1120);return scan}
// recortes dos 4 parafusos na folha de ferragens (pg-2): x,y,l,a na escala da imagem
const CUT={A:[414,274,204,54],B:[480,338,146,54],R:[498,984,124,52],S:[520,1054,74,34]},SL={A:[285,840],B:[795,840],R:[285,1130],S:[795,1130]},SC=2.05;
async function cuts(t,cx,cy,z,sx,sy){let i=0;for(const c of'ABRS'){const a=8.3+i++*.26,k=back(ph(t,a,a+.5));if(k<=0)continue;const[x,y,w,h]=CUT[c],p0=toS(x+w/2,y+h/2,cx,cy,z,sx,sy),X=mix(p0[0],SL[c][0],k),Y=mix(p0[1],SL[c][1],k)+Math.sin(t*2.4+i)*6;g.save();g.translate(X,Y);g.rotate((1-c01(k))*.5+Math.sin(t*1.5+i*2)*.02);g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=40;g.shadowOffsetY=14;g.fillStyle='#fff';const m=c01(k*3);g.globalAlpha=m;rr(-235,-120,470,240,26);g.fill();g.shadowColor='transparent';const p=await im('/pg-2.png'),S=SC*z/z;g.imageSmoothingQuality='high';g.drawImage(p,x*PS,y*PS,w*PS,h*PS,-w*S/2,-h*S/2,w*S,h*S);if(c==='A'){g.fillStyle='#fff';g.fillRect(-w*S/2-2,-h*S/2-2,18*S,14*S)}g.restore()}
 const q=(x,y,a)=>{const e=back(ph(t,a,a+.32));if(e<=0)return;g.save();g.translate(x,y);g.scale(e,e);g.rotate(Math.sin(t*5+x)*.12);g.fillStyle='#d5301f';g.beginPath();g.arc(0,0,62,0,7);g.fill();g.fillStyle='#fff';g.font=D(96);g.textAlign='center';g.fillText('?',0,33);g.restore()};q(SL.A[0]+215,SL.A[1]-110,10.96);q(SL.B[0]+215,SL.B[1]-110,11.12);q(SL.R[0]+215,SL.R[1]-110,11.28);q(SL.S[0]+215,SL.S[1]-110,11.44)}
const KB=[[4.9,1148,812,.455],[6.2,1700,760,.95],[6.9,1650,800,1.05]];
function flash(t,a){const k=1-ph(t,a,a+.16);if(t>=a&&k>0){g.fillStyle=`rgba(255,255,255,${k*.7})`;g.fillRect(-60,-60,W+120,H+120)}}
async function draw(t){TT=t;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.fillStyle=OLD;g.fillRect(0,0,W,H);
 if(t<4.78){ // gancho
  shake(t,2.98,26);const s=1+.03*ph(t,2.5,4.8);const i=await shot('b_hero',Math.min(t,2.6));const d=sm(ph(t,2.55,2.9));if(d>0)g.filter=`blur(${d*10}px)`;full(i,s+.04);g.filter='none';if(d>0){g.fillStyle=`rgba(24,20,17,${.55*d})`;g.fillRect(-60,-60,W+120,H+120)}
  if(t<2.6)shade(.85);title([['Você caprichou',.12],['no móvel inteiro...',.95]],300,146,INK,t,2.62);
  if(t>2.6){const k=ph(t,2.62,2.98),e=k*k,j=t>2.98?Math.exp(-(t-2.98)*7)*Math.sin((t-2.98)*26)*.05:0;await page(1,1148,812,mix(1.5,.452,e)*(1+j)+.012*(t-3),W/2,mix(-700,1010,e),mix(.5,-.05,e)+j)}
  title([['e mandou ISSO',2.9],['dentro da caixa.',3.62]],300,158,'#fff',t,4.76)}
 else if(t<12.3){
  if(t<8.05){let i=0;while(i<KB.length-2&&t>KB[i+1][0])i++;const a=KB[i],b=KB[i+1],k=sm(ph(t,a[0],b[0]));const f=ph(t,6.98,7.62);const cx=mix(a[1],b[1],k),cy=mix(a[2],b[2],k),z=mix(a[3],b[3],k);
   if(f<=0)await page(1,cx,cy,z,W/2,990,mix(-.05,0,k));else{ // vira a folha
    const c=Math.cos(f*Math.PI),n=f<.5?1:2;g.save();g.translate(W/2,0);g.scale(Math.max(Math.abs(c),.02),1);g.translate(-W/2,0);await page(n,n===1?cx:mix(700,560,sm(ph(t,7.3,8.05))),n===1?cy:mix(812,790,sm(ph(t,7.3,8.05))),n===1?z:mix(1.02,1.12,sm(ph(t,7.3,8.05))),W/2,990);g.restore()}
   strip(t,5.0,99);title([['O cliente abre...',5.04]],300,150,INK,t,6.2);title([['olha...',6.24]],300,150,INK,t,6.94);title([['vira a folha...',6.96]],300,150,INK,t,8.12)}
  else{const d=sm(ph(t,8.15,8.6)),z=1.12+.04*ph(t,8,12.3);if(d>0)g.filter=`blur(${d*9}px)`;await page(2,560,790,z,W/2,990);g.filter='none';g.fillStyle=`rgba(207,207,204,${.8*d})`;g.fillRect(0,0,W,H);strip(8.8,5,99);await cuts(t,560,790,1.12,W/2,990);
   title([['4 tipos de parafuso.',8.48]],330,142,INK,t,10.2);title([['No papel, todos',10.3],['parecidos.',11.25]],300,142,INK,t)}}
 else if(t<14.62){ // parafuso errado
  shake(t,13.62,24,.5);const z=mix(2.5,2.75,ph(t,12.3,14.6)),hx=1210,hy=1243,sx=600,sy=1060;await page(4,hx,hy,z,sx,sy,0,false);
  const p=await im('/b/pA.png');const inn=sm(ph(t,12.62,13.5)),bo=ph(t,13.62,14.3);const dx=mix(-900,-14,inn)-bo*230,dy=mix(420,8,inn)+bo*bo*560-Math.sin(bo*Math.PI)*120;g.save();g.translate(sx+dx,sy+dy);g.rotate(-.44+bo*2.6);const L=760,hh=L*220/900;g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=26;g.shadowOffsetY=18;g.translate(0,Math.sin(t*60)*3*inn*(1-ph(t,13.6,13.7)));g.drawImage(p,-L*.985,-hh/2,L,hh);g.restore();
  const x=back(ph(t,13.62,13.9));if(x>0){g.save();g.translate(sx+60,sy-10);g.scale(x,x);g.rotate(-.08);g.strokeStyle='#d5301f';g.lineWidth=44;g.lineCap='round';g.beginPath();g.moveTo(-130,-130);g.lineTo(130,130);g.moveTo(130,-130);g.lineTo(-130,130);g.stroke();g.restore()}
  strip(t,0,99);title([['Ele chuta um.',12.45]],300,160,INK,t,13.55);title([['Não encaixa.',13.6]],300,170,'#b3200f',t)}
 else if(t<18.05){ // reclamacao
  g.fillStyle='#26211d';g.fillRect(0,0,W,H);shake(t,16.7,18);const e=out(ph(t,14.64,15.15)),b=ph(t,16.6,17.0),y=mix(2100,870,e),s=1+.03*ph(t,14.6,18);
  title([['De quem ele',14.95],['reclama?',15.72]],330,164,'#fff',t,16.56);title([['Da SUA',16.62],['marca.',17.2]],330,190,OR,t);
  g.save();g.translate(W/2,y+190);g.scale(s,s);g.rotate(mix(.12,-.025,e));g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=70;g.shadowOffsetY=30;g.fillStyle='#fff';rr(-450,-230,900,500,40);g.fill();g.shadowColor='transparent';g.textAlign='left';g.fillStyle='#8c847a';g.font=T(36,600);g.fillText('Avaliação da sua loja',-390,-150);
  for(let i=0;i<5;i++){const k=i?1:back(ph(t,15.2,15.5));g.save();g.translate(-340+i*112,-60);g.scale(k,k);g.beginPath();for(let j=0;j<10;j++){const r=j%2?20:48,a=-Math.PI/2+j*Math.PI/5;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.fillStyle=i?'#e3ddd4':'#e9a21c';g.fill();g.restore()}
  const m='Não consegui montar. O manual não ajuda em nada.',n=Math.floor(ph(t,15.35,16.5)*m.length);g.fillStyle=INK;g.font=T(50,600);const s1=m.slice(0,Math.min(n,21)),s2=m.slice(21,n);g.fillText(s1,-390,80);g.fillText(s2,-390,148);if(t%.7<.4){const q=s2?[g.measureText(s2).width,148]:[g.measureText(s1).width,80];g.fillRect(-384+q[0],q[1]-42,4,52)}g.restore()}
 else if(t<22.05){ // o papel vira QR code
  const w=sm(ph(t,20.35,20.95));dark(t);if(w<1){g.save();g.globalAlpha=1-w;g.fillStyle=OLD;g.fillRect(0,0,W,H);g.restore()}
  const f=ph(t,20.3,21.0),c=Math.cos(sm(f)*Math.PI),pz=mix(.452,.34,sm(ph(t,18.05,20.3))),fl=Math.sin(t*2)*8,e=out(ph(t,18.05,18.6));if(f<.5){g.save();g.translate(W/2,0);g.scale(Math.max(c,.02),1);g.translate(-W/2,0);await page(1,1148,812,pz,W/2,mix(2300,1040,e)+fl,mix(.2,-.03,e)*(1-f*2));g.restore()}else{const p=back(ph(t,20.65,21.2));qr(W/2,1040+fl,470*mix(.8,1,p),Math.max(-c,.02))}
  title([['Agora imagina:',18.2]],320,150,INK,t,20.3);title([['no lugar do papel',19.4]],480,120,INK,t,20.3);title([['um QR code.',20.8]],330,176,'#fff',t);flash(t,20.68)}
 else if(t<26.72){ // aponta e a comoda salta
  dark(t);ENT=[22.05];const j=out(ph(t,23.2,23.9)),py=mix(2050,415,out(ph(t,22.05,22.75)))+j*760,s=mix(1,.82,j);
  if(t<23.1)qr(W/2,1040,470*(1-.25*ph(t,22.05,22.7)));
  await phone([[scanUi(t),1]],W/2,py,s);
  if(t>=23.2){const i=await shot('b_salta',t),k=back(ph(t,23.2,23.85)),z=mix(.12,1.36,k)*(1-.2*sm(ph(t,24.3,25.7)));const gl=g.createRadialGradient(W/2,1000,20,W/2,1000,720);gl.addColorStop(0,`rgba(255,190,120,${.5*c01(k)})`);gl.addColorStop(1,'rgba(255,190,120,0)');g.fillStyle=gl;g.fillRect(0,0,W,H);g.save();g.translate(W/2,mix(1500,1010,c01(k)));g.scale(z,z);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=60;g.shadowOffsetY=40;g.drawImage(i,-W/2,-H/2,W,H);g.restore()}
  title([['Aponta o celular...',22.32]],300,136,'#fff',t,23.38);title([['Abriu em 3D.',24.16]],300,180,'#fff',t,25.46);title([['Peça por peça.',25.5]],300,170,OR,t);flash(t,23.2)}
 else if(t<31.1){dark(t);ENT=[26.6];const L=[];if(t<28.6)L.push([await shot('b_confere',t),1]);if(t>=28.55)L.push([await shot('b_acoes',t),1]);await phone(L,W/2,mix(2050,430,out(ph(t,26.72,27.3))));
  title([['Confere a caixa.',27.3]],290,156,'#fff',t,28.52);title([['Depois monta:',28.58]],290,166,'#fff',t,29.56);title([['uma ação',29.62],['de cada vez.',30.24]],215,138,'#fff',t)}
 else if(t<34.28){const[n,a,w]=t<31.9?['b_cola',31.1,'Cola aqui.']:t<32.94?['b_cavilha',31.9,'Cavilha ali.']:['b_paraf',32.94,'Parafuso no lugar.'];full(await shot(n,t),1.06-.05*out(ph(t,a,a+.5)));shade(.9);if(n==='b_paraf'){shade(1,1000);shade(.9,800)}title([[w,a+.03]],310,w.length>14?146:180,INK,t);flash(t,a)}
 else if(t<41.3){dark(t);ENT=[33.8];const u=out(ph(t,37.35,37.9));const P=await phone([[await shot('b_toca',t),1]],W/2,mix(415,1980,u*u));
  title([['Qual parafuso é?',34.34]],290,156,'#fff',t,35.86);title([['Toca e compara.',35.95]],290,156,'#fff',t,37.5);
  const[x,y]=P(...BX2.paraf),mk=sm(ph(t,35.4,36.12));touch(x+(1-mk)*220,y+(1-mk)*330,sm(ph(t,35.3,35.6))*(1-ph(t,36.4,36.6)),ph(t,36.1,36.22)*(1-ph(t,36.35,36.45)));ripple(x,y,t,36.22);
  // os 4 na mesma escala
  const ex=sm(ph(t,41.05,41.3));if(t>37.4){let i=0;for(const[c,mm,a]of[['A',40,37.68],['B',25,38.4],['R',20,39.36],['S',12,40.0]]){const k=out(ph(t,a-.08,a+.4)),Y=560+i++*300;if(k<=0)continue;const im0=await im(`/b/p${c}.png`),L=760,h=L*220/900,pw=L*mm/46;g.save();g.translate(-ex*1200*(1+i*.1),0);g.globalAlpha=c01(k*2);g.fillStyle='rgba(255,255,255,.07)';rr(60,Y-125,960,250,30);g.fill();
    g.save();g.translate(100-(1-k)*700,Y-38);g.rotate(0);const off=(L-pw)/2-12;g.drawImage(im0,-off,-h/2,L,h);g.restore();
    g.strokeStyle=OR;g.lineWidth=8;g.lineCap='round';const x1=100+pw*k;g.beginPath();g.moveTo(100,Y+76);g.lineTo(x1,Y+76);g.moveTo(100,Y+58);g.lineTo(100,Y+94);g.moveTo(x1,Y+58);g.lineTo(x1,Y+94);g.stroke();
    g.textAlign='right';g.fillStyle='#fff';g.font=D(100);const nn=Math.round(mm*k);g.fillText(nn+' mm',985,Y+(i===1?100:34));g.restore()}
   title([['4 parafusos.',37.62]],290,170,'#fff',t,41.2)}}
 else if(t<44.92){dark(t);ENT=[41.2];const P=await phone([[await shot('b_volta',t),1]],W/2,mix(2050,430,out(ph(t,41.25,41.85))));title([['Se perdeu?',41.4]],290,176,'#fff',t,42.36);title([['Volta.',42.42]],290,190,'#fff',t,43.08);title([['Gira.',43.12]],290,190,'#fff',t,43.74);title([['Olha por trás.',43.8]],290,164,'#fff',t);
  const kr=sm(ph(t,43.1,44.4)),a1=sm(ph(t,42.95,43.12))*(1-ph(t,44.4,44.6));const[x,y]=P(mix(320,70,kr),mix(480,470,kr));touch(x,y,a1,1);
  const r=ph(t,42.42,43.1);if(r>0&&r<1){g.save();const[cx,cy]=P(195,560);g.translate(cx,cy);g.globalAlpha=Math.sin(r*Math.PI);g.fillStyle='rgba(27,24,21,.8)';g.beginPath();g.arc(0,0,84,0,7);g.fill();g.fillStyle='#fff';for(const o of[-44,4]){g.beginPath();g.moveTo(o,0);g.lineTo(o+44,-36);g.lineTo(o+44,36);g.fill()}g.restore()}}
 else if(t<49.7){ // mesmo movel, dois manuais
  const k=out(ph(t,44.92,45.5)),gr=sm(ph(t,47.65,48.5)),yb=mix(1010,560,gr);g.fillStyle='#e8e8e5';g.fillRect(0,0,W,H);g.save();g.beginPath();g.rect(0,0,W,yb);g.clip();await page(4,1490,mix(812,900,gr),.70+.02*ph(t,45,49),W/2,mix(-500,mix(560,250,gr),k),0,false);if(gr>0){g.fillStyle=`rgba(207,207,204,${.55*gr})`;g.fillRect(0,0,W,yb)}g.restore();
  const i=await shot('b_split',t);g.save();g.beginPath();g.rect(0,yb+(1-k)*1000,W,H);g.clip();const s=mix(1.03,1.42,gr);g.drawImage(i,W/2-W*s/2,yb+(1-k)*1000+mix(0,0,gr),W*s,960*s);g.restore();g.fillStyle=OR;g.fillRect(0,yb-7,W*k,14);
  const tag=(s,y,c,f,a)=>{const e=back(ph(t,a,a+.35));if(e<=0)return;g.save();g.font=D(78);const w=g.measureText(s).width+72;g.translate(W/2,y);g.scale(e,e);g.fillStyle=c;rr(-w/2,-62,w,124,62);g.fill();g.fillStyle=f;g.textAlign='center';g.fillText(s,0,27);g.restore()};
  tag('O mesmo móvel',yb-92,INK,'#fff',45.12);tag('O mesmo manual',yb+92,OR,INK,46.4);
  if(t>47.6){const a=out(ph(t,47.6,47.9));g.save();g.globalAlpha=.94*a;g.fillStyle=INK;g.fillRect(0,1290,W,400);g.restore();title([['Só que agora',47.65],['dá pra entender.',48.4]],1450,158,'#fff',t)}}
 else{full(await shot('b_fim',t));shade(.9,900);const w=ph(t,49.7,50.0);if(w<1){g.fillStyle=INK;g.fillRect(0,0,W,H*(1-sm(w)))}
  const k=out(ph(t,49.75,50.2)),go=ph(t,50.95,51.65),e=sm(go);if(t<51.66)await page(1,1148,812,mix(.42,.05,e),W/2,mix(mix(-600,1010,k),960,e),mix(.05,-.3,e));
  title([['Você manda o PDF.',49.8]],300,140,INK,t,51.14);title([['A gente devolve',51.2],['em 3D.',52.2]],300,152,INK,t,53.05);title([['Comenta',53.12],['MANUAL',53.72]],270,180,INK,t);
  const c=back(ph(t,53.15,53.6));if(c>0){g.save();g.translate(W/2,1420);g.scale(mix(.8,1,c),mix(.8,1,c));g.globalAlpha=c01(c);g.shadowColor='rgba(0,0,0,.25)';g.shadowBlur=40;g.shadowOffsetY=14;g.fillStyle='#fff';rr(-400,-62,800,124,62);g.fill();g.shadowColor='transparent';g.textAlign='left';const s='MANUAL'.slice(0,Math.floor(ph(t,53.72,54.3)*6.01));g.font=T(48,s?700:400);g.fillStyle=s?INK:'#8c847a';g.fillText(s||'Adicione um comentário',-350,17);if(s&&t%.8<.45)g.fillRect(-346+g.measureText(s).width,-28,4,54);g.font=T(42,700);g.textAlign='right';g.fillStyle=t>54.4?'#ad5a1f':'#c9c1b7';if(s)g.fillText('Publicar',350,15);g.restore();ripple(W/2+265,1420,t,54.7)}
  const l=out(ph(t,55.2,55.7));if(l>0){g.save();g.globalAlpha=l;g.textAlign='center';g.fillStyle=INK;g.font=D(84);g.fillText('Linxia',W/2,1610+(1-l)*30);g.restore()}}
}
const BX2={paraf:[122,212]};
</script>
'''
open('compb.html','w').write(H)
r=open('render.mjs').read().replace("const [,,m,a,b]=process.argv;","const [,,m,a,b,V='']=process.argv;").replace("/src/comp.html","/src/comp${V}.html").replace("'st/':'out/')","'st/':V?'outb/':'out/')")
open('render.mjs','w').write(r)
