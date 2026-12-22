# Reels "O mesmo manual, agora em 3D"
- `reels-manual-3d.mp4`: 1080x1920, 30 qps, 49 s.
- `fontes/`: `cap.mjs` filma o guia 3D quadro a quadro (cenas em `shots.js`), `comp.html` + `render.mjs` montam textos e transicoes, `som.py` faz trilha e efeitos. `palavras.json` = tempo de cada palavra da narracao.
- Ordem: capall.sh, meas.mjs, render.mjs, som.py, ffmpeg. As pastas de trabalho estao fixas em `lib.mjs`, `capall.sh`, `render.mjs`, `som.py` e `asr.py` (variavel B): ajustar antes de rodar. O `comp.html` ja traz as medidas de `bx.json`.
- A narracao original repete o convite no fim ("fabrica de imoveis"); o corte em 47,62 s tira a repeticao.
