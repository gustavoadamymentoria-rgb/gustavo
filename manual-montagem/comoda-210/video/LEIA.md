# Reels "O mesmo manual, agora em 3D"
- `reels-manual-3d.mp4`: 1080x1920, 30 qps, 49 s.
- `fontes/`: `cap.mjs` filma o guia 3D quadro a quadro (cenas em `shots.js`), `comp.html` + `render.mjs` montam textos e transicoes, `som.py` faz trilha e efeitos. `palavras.json` = tempo de cada palavra da narracao.
- Ordem: capall.sh, meas.mjs, render.mjs, som.py, ffmpeg. As pastas de trabalho estao fixas em `lib.mjs`, `capall.sh`, `render.mjs`, `som.py` e `asr.py` (variavel B): ajustar antes de rodar. O `comp.html` ja traz as medidas de `bx.json`.
- A narracao original repete o convite no fim ("fabrica de imoveis"); o corte em 47,62 s tira a repeticao.

## Versao B (teste A/B)
- `reels-manual-3d-versao-B.mp4`: 1080x1920, 57 s. Gancho: "Voce caprichou no movel inteiro... e mandou isso aqui dentro da caixa."
- `fontes/versao-B/`: cenas (`shotsb.js`), parafusos recortados (`solo.mjs`), montagem (`mkb.py` gera `compb.html` a partir de `comp.html`), som (`somb.py`, mesma trilha da A). Render: `render.mjs a INICIO FIM b`.
- O QR code do video contem so o texto "Comenta MANUAL"; trocar pelo endereco do manual quando ele estiver no ar.

## Tela final com a logo da Linxia (A e B)
- `fontes/logo.js` desenha a assinatura; usa `fontes/logo-linxia-2x.png` (no render fica em `b/logo2.png`). Original: `logo-linxia.png`, 480 px, do "Controle Linxia". A logo e prata e dourada: usar sempre em fundo escuro. Trocar por arquivo maior/vetor quando houver.

## Video do site (institucional, sem narracao)
- `manual-3d-site.mp4` (1920x1080, 2min08), `manual-3d-site-leve.mp4` (720p, para a pagina abrir rapido), `manual-3d-site-capa.jpg` (capa).
- `fontes/site/`: cenas (`shotsc.js`), composicao e textos das legendas (`compc.html`, lista CAP), trilha (`somc.py`). Filmar: `capc.sh`. Render: `render.mjs a INICIO FIM c` (3855 quadros).
- Capa aprovada ("Do papel ao 3D"): folha do manual rasgada + movel em 3D, quadro 144 do video. E tambem a abertura.

## reel-ecommerce.mp4 ("O móvel chegou. O montador, não.")
1080×1920, 30,5 s, 30 fps. Roteiro e legenda em `roteiro-reel-ecommerce.md`; fontes em `fontes/ecommerce/`.
Gravar cenas: `node src/cap.mjs e_<cena> a <w> 4`. Quadros: `node src/render.mjs a <de> <ate> e`. Som: `some.py`.
As 61 peças, os 80 parafusos e os 224 pregos que caem são a quantidade real; as medidas das placas são ilustrativas.
