# Abre o guia num navegador real e tira fotos de cada etapa (fim da animacao e meio dela).
# Uso: python -I teste.py [largura altura]  -> quadros em teste/
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AP = Path(__file__).parent
W, H = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1440, 860)
OUT = AP / "teste"
OUT.mkdir(exist_ok=True)
args = ["--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader"]
with sync_playwright() as p:
    b = p.chromium.launch(args=args)
    pg = b.new_context(viewport={"width": W, "height": H}).new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto((AP / "index.html").as_uri())
    pg.wait_for_function("window.guia !== undefined", timeout=40000)
    pg.wait_for_timeout(1200)
    for s in range(12):
        pts = [1.0] if s < 2 else [0.45, 1.0]
        for t in pts:
            pg.evaluate(f"guia.go({s})")
            pg.wait_for_timeout(1300)
            pg.evaluate(f"guia.at({t})")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / f"e{s:02d}_{int(t * 100):03d}_{W}.jpg"), type="jpeg", quality=80)
    print("erros:", errs[:10])
    b.close()
