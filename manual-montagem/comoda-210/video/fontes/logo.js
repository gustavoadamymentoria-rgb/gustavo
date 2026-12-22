// Tela final com a logo da Linxia (vale para A e B). a = segundo em que comeca, col = altura/tamanho do titulo
let _lg;const lgImg=()=>_lg||(_lg=new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src='/b/logo2.png'}));
async function assinatura(t,a,ty,ts){const u=t-a;if(u<0)return;const L=await lgImg();
 const k=sm(ph(u,0,.42)),top=H*(1-k);g.save();g.beginPath();g.rect(0,top,W,H-top+2);g.clip();
 g.fillStyle='#0f0d0a';g.fillRect(0,0,W,H);const q=g.createRadialGradient(W/2,1000,40,W/2,1000,900);q.addColorStop(0,'rgba(214,178,94,.20)');q.addColorStop(1,'rgba(214,178,94,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
 title([['Comenta',a-9]],ty,ts,'#fff',t);title([['MANUAL',a-9]],ty+ts,ts,'#f0a04b',t);
 const c=document.createElement('canvas');c.width=960;c.height=400;const x=c.getContext('2d');
 const m=back(ph(u,.22,.72)),n=out(ph(u,.42,1.0)); // lince, depois o nome
 if(m>0){x.save();x.globalAlpha=c01(ph(u,.22,.45));x.translate(185,200);const s=mix(.7,1,m);x.scale(s,s);x.drawImage(L,0,0,388,400,-185,-200,388,400);x.restore()}
 if(n>0){x.save();x.globalAlpha=c01(ph(u,.42,.7));x.beginPath();x.rect(388,0,572*n,400);x.clip();x.drawImage(L,388,0,572,400,388-(1-n)*50,0,572,400);x.restore()}
 const b=ph(u,.95,1.55);if(b>0&&b<1){x.globalCompositeOperation='source-atop';const p=mix(-200,1160,b),z=x.createLinearGradient(p-120,0,p+120,60);z.addColorStop(0,'rgba(255,255,255,0)');z.addColorStop(.5,'rgba(255,250,235,.85)');z.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=z;x.fillRect(0,0,960,400)}
 const w=900*(1+.02*ph(u,.4,2.4)),h=w*400/960;g.drawImage(c,W/2-w/2,960-h/2,w,h);g.restore();
 if(k<1){g.fillStyle='#d6b25e';g.fillRect(0,top-6,W,12)}}
