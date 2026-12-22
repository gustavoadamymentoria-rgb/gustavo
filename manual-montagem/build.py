# Junta a biblioteca de ferragens e o produto dentro da pagina do guia e gera as tabelas em CSV.
# Uso: python -I build.py comoda-210
#   - comoda-210/index.html recebe os dados entre /*<DADOS>*/ e /*</DADOS>*/
#   - comoda-210/tabela.csv: pecas e ferragens do produto
#   - biblioteca/ferragens.csv: a biblioteca inteira, com os produtos que usam cada item
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
LIB_PATH = ROOT / "biblioteca" / "ferragens.json"


def medidas(item):
    skip = {"tipo", "nome", "fonte", "obs"}
    return ", ".join(f"{k}={v}" for k, v in item.items() if k not in skip)


def main(prod_dir):
    lib = json.loads(LIB_PATH.read_text(encoding="utf-8"))
    lib = {k: v for k, v in lib.items() if not k.startswith("_")}
    pasta = ROOT / prod_dir
    prod = json.loads((pasta / "produto.json").read_text(encoding="utf-8"))

    faltando = [f["lib"] for f in prod["ferragens"].values() if f["lib"] not in lib]
    if faltando:
        sys.exit(f"Ferragens sem cadastro na biblioteca: {', '.join(faltando)}")

    usados = {k: lib[k] for k in dict.fromkeys(f["lib"] for f in prod["ferragens"].values())}
    dados = "/*<DADOS>*/const LIB = " + json.dumps(usados, ensure_ascii=False) + "; const PROD = " + json.dumps(prod, ensure_ascii=False) + ";/*</DADOS>*/"
    page = pasta / "index.html"
    html = page.read_text(encoding="utf-8")
    html, n = re.subn(r"/\*<DADOS>\*/.*?/\*</DADOS>\*/", lambda _: dados, html, flags=re.S)
    if n != 1:
        sys.exit("Marcador /*<DADOS>*/ nao encontrado na pagina")
    page.write_text(html, encoding="utf-8")

    # versao com a marca do cliente: so quando existe marca.json; sai em <pasta>/cliente/index.html
    # (pagina com marca de outra empresa nao vai para o link do Claude, vai para o dominio da Linxia)
    marca_path = pasta / "marca.json"
    if marca_path.exists():
        import base64
        marca = json.loads(marca_path.read_text(encoding="utf-8"))
        logo = pasta / marca["logo"]
        mime = "image/png" if logo.suffix.lower() == ".png" else "image/svg+xml" if logo.suffix.lower() == ".svg" else "image/jpeg"
        marca["logo"] = f"data:{mime};base64," + base64.b64encode(logo.read_bytes()).decode()
        bloco = "/*<MARCA>*/const MARCA = " + json.dumps(marca, ensure_ascii=False) + ";/*</MARCA>*/"
        html_c, n = re.subn(r"/\*<MARCA>\*/.*?/\*</MARCA>\*/", lambda _: bloco, html, flags=re.S)
        if n != 1:
            sys.exit("Marcador /*<MARCA>*/ nao encontrado na pagina")
        html_c = re.sub(r"<title>.*?</title>", f"<title>{marca['modelo']} · {marca['nome']}</title>", html_c, count=1)
        (pasta / "cliente").mkdir(exist_ok=True)
        (pasta / "cliente" / "index.html").write_text(html_c, encoding="utf-8")
        print(f"versao do cliente: {pasta.name}/cliente/index.html ({marca['nome']})")

    with open(pasta / "tabela.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["codigo", "tipo", "nome", "quantidade", "medida", "id_biblioteca"])
        for c, p in prod["pecas"].items():
            w.writerow([c, "peça", p["nome"], p["qtd"], p["medida"] or "não informada no PDF", ""])
        for c, f_ in prod["ferragens"].items():
            item = lib[f_["lib"]]
            w.writerow([c, "ferragem", item["nome"], f_["qtd"], medidas(item), f_["lib"]])

    # quem usa cada item da biblioteca, olhando todos os produtos
    uso = {}
    for pj in ROOT.glob("*/produto.json"):
        pr = json.loads(pj.read_text(encoding="utf-8"))
        for c, f_ in pr["ferragens"].items():
            uso.setdefault(f_["lib"], []).append(f"{pr['nome']} {pr['ref']} ({c})")
    with open(ROOT / "biblioteca" / "ferragens.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["id", "tipo", "nome", "medidas", "usado_em", "fonte", "obs"])
        for k, item in lib.items():
            w.writerow([k, item["tipo"], item["nome"], medidas(item), " | ".join(uso.get(k, [])), item.get("fonte", ""), item.get("obs", "")])
    print(f"ok: {len(prod['pecas'])} peças, {len(prod['ferragens'])} ferragens, biblioteca com {len(lib)} itens")


if __name__ == "__main__":
    main(sys.argv[1])
