# Abre o guia num navegador real, tira uma foto de cada acao de cada etapa e confere as quantidades com o produto.json.
# Uso: python -I teste.py [largura altura]  -> fotos em teste/
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AP = Path(__file__).parent
W, H = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1440, 860)
OUT = AP / "teste"
OUT.mkdir(exist_ok=True)
PROD = json.loads((AP / "produto.json").read_text(encoding="utf-8"))
CONTA = """(rep) => { const n = {}; guia.items.forEach((it) => { const c = it.hw || it.code;
  if (!c || it.layout || it.grow || it.noCount || c === 'G') return; n[c] = (n[c] || 0) + (it.step <= rep.ate_etapa ? rep.vezes : 1); }); return n; }"""
args = ["--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader"]
with sync_playwright() as p:
    b = p.chromium.launch(args=args)
    pg = b.new_context(viewport={"width": W, "height": H}).new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto((AP / "index.html").as_uri())
    pg.wait_for_function("window.guia !== undefined", timeout=60000)
    pg.evaluate("guia.fixa()")
    n = pg.evaluate(CONTA, PROD.get("repeticao", {"ate_etapa": 0, "vezes": 1}))
    for c, q in {**PROD["pecas"], **PROD["ferragens"]}.items():
        if not q.get("lib", "").startswith("cola") and n.get(c) != q["qtd"]:  # a cola nao se conta por peca
            print(f"CONTA NAO FECHA: {c} no 3D {n.get(c)}, no PDF {q['qtd']}")
    for s in range(pg.evaluate("guia.n")):
        pg.evaluate(f"guia.go({s}, false)")
        fins, ini = pg.evaluate(f"guia.acts({s})") or [1], 0
        for i, f in enumerate(fins):
            pg.evaluate(f"guia.at({1 if i == len(fins) - 1 else ini + (f - ini) * 0.55})")
            ini = f
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(OUT / f"e{s:02d}_{i}_{W}.jpg"), type="jpeg", quality=80)
    print("erros:", errs[:10])
    b.close()
