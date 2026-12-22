// Testes do guia num navegador real (Node + playwright).
// node testes/testar.js contas <pasta>             quantidades do 3D x tabela do PDF
// node testes/testar.js fotos <pasta> [pc|cel] [etapas,separadas]   uma foto por acao, em <pasta>/teste/
// node testes/testar.js uso <pasta> [pc|cel]       toca, marca, pausa, repete acao, tela cheia, desenho, retomar
// node testes/testar.js peso <pasta> [pc|cel]      tempo de cada quadro (para comparar antes e depois)
// Sem internet para o jsdelivr: npm i three@0.170.0 numa pasta e THREE_DIR=<pasta>/node_modules/three
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const [,, modo, pasta, tela = 'pc', extra] = process.argv, cel = tela === 'cel', T3 = process.env.THREE_DIR;
if (!modo || !pasta) { console.log('uso: node testes/testar.js contas|fotos|uso|peso <pasta> [pc|cel]'); process.exit(1); }
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext(cel ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: modo === 'peso' ? 3 : 1 } : { viewport: { width: 1100, height: 700 }, deviceScaleFactor: modo === 'peso' ? 2 : 1 });
  if (T3) await ctx.route(/^https?:/, (r) => { const u = new URL(r.request().url()), m = u.pathname.match(/^\/npm\/three@[\d.]+\/(.*)/); m ? r.fulfill({ path: path.join(T3, m[1]), contentType: 'application/javascript' }) : r.abort(); });
  const pg = await ctx.newPage(), errs = []; pg.on('pageerror', (e) => errs.push(String(e.stack).slice(0, 400)));
  const t0 = Date.now(), pronto = () => pg.waitForFunction('window.guia !== undefined', null, { timeout: 90000 }), I = () => pg.evaluate('guia.info()'), espera = (ms) => pg.waitForTimeout(ms), toca = (q) => (cel ? pg.tap(q) : pg.click(q));
  await pg.goto('file://' + path.resolve(pasta, 'index.html')); await pronto(); console.log('abriu em', Date.now() - t0, 'ms');
  let ruim = 0; const ok = (nome, v) => { if (!v) ruim++; console.log(v ? 'ok   ' : 'FALHA', nome); };
  if (modo !== 'uso') await pg.evaluate('guia.fixa()'); // sem isso o ajuste automatico de qualidade muda no meio do teste
  if (modo === 'contas') {
    const P = JSON.parse(fs.readFileSync(path.join(pasta, 'produto.json'), 'utf8')), rep = P.repeticao || { ate_etapa: 0, vezes: 1 };
    const n = await pg.evaluate((rep) => { const n = {}; guia.items.forEach((it) => { const c = it.hw || it.code; if (!c || it.layout || it.grow || it.noCount || c === 'G') return; n[c] = (n[c] || 0) + (it.step <= rep.ate_etapa ? rep.vezes : 1); }); return n; }, rep);
    const cola = Object.entries(P.ferragens).filter(([, f]) => f.lib.startsWith('cola')).map(([c]) => c); // nao se conta por peca
    for (const [c, q] of Object.entries({ ...P.pecas, ...P.ferragens })) if (!cola.includes(c)) ok(`${c}: 3D ${n[c]} / PDF ${q.qtd}`, n[c] === q.qtd);
  } else if (modo === 'fotos') {
    const out = path.join(pasta, 'teste'); fs.mkdirSync(out, { recursive: true });
    const lista = extra ? extra.split(',').map(Number) : [...Array(await pg.evaluate('guia.n')).keys()];
    for (const s of lista) { await pg.evaluate(`guia.go(${s},false)`); const A = await pg.evaluate(`guia.acts(${s})`); let p0 = 0;
      for (const [i, a] of (A.length ? A : [1]).entries()) { await pg.evaluate(`guia.at(${i === A.length - 1 || !A.length ? 1 : p0 + (a - p0) * 0.55})`); p0 = a; await espera(700); await pg.screenshot({ path: path.join(out, `${tela}_${String(s).padStart(2, '0')}_${i}.jpg`), type: 'jpeg', quality: 80 }); } }
    console.log('fotos em', out);
  } else if (modo === 'uso') {
    await toca('#play'); await espera(1200); await toca('.chk >> nth=0'); ok('marcar peca', /^1 de/.test(await pg.textContent('#falta p'))); ok('botao da conferencia', /Ir para a montagem/.test(await pg.textContent('#play')));
    await toca('#play'); await espera(2000); let i = await I(); ok('animacao anda', i.step === 2 && i.prog > 0);
    await toca('#acts li:nth-child(2) button'); await espera(400); i = await I(); ok('tocar numa acao', i.act === 1 && i.playing);
    await toca('#play'); const p = (await I()).prog; await espera(400); ok('pausar', p === (await I()).prog);
    await toca('.ref >> nth=0'); ok('cartao da peca', await pg.isVisible('#info')); await toca('#info .x');
    await toca('#fs'); await espera(500); ok('tela cheia', await pg.evaluate("document.getElementById('app').classList.contains('cheia')")); await toca('#fs'); await espera(300);
    await toca('#modo'); await espera(300); ok('modo desenho', /foto/.test(await pg.textContent('#modo'))); await toca('#modo');
    await pg.evaluate('guia.go(3,false)'); await pg.reload(); await pronto(); ok('retomar', /etapa 3/.test(await pg.textContent('#cont')));
    ok('sem rolagem lateral', (await pg.evaluate('document.documentElement.scrollWidth-innerWidth')) <= 0);
  } else if (modo === 'peso') {
    const n = await pg.evaluate('guia.n');
    for (const [s, q] of [[0, 1], [n - 1, 0.9]]) { await pg.evaluate(`guia.go(${s},false);guia.at(${q})`); await espera(500);
      const mede = (anima) => pg.evaluate(async ([anima, q]) => { const g = document.querySelector('#stage canvas').getContext('webgl2'), px = new Uint8Array(4), t = performance.now(); let k = 0; while (performance.now() - t < 1500 || k < 2) { anima ? guia.at(q - (k % 2) * 0.004) : guia.redraw(); await new Promise((r) => requestAnimationFrame(r)); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); k++; } return Math.round((performance.now() - t) / k); }, [anima, q]);
      console.log(`etapa ${s}: girar ${await mede(false)} ms, animar ${await mede(true)} ms por quadro`); }
  }
  ok('sem erros na pagina ' + errs.join(' | '), !errs.length); await b.close(); process.exit(ruim ? 1 : 0);
})();
