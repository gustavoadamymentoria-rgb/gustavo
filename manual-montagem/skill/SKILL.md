---
name: manual-3d
description: Transforma o PDF do manual de montagem de um móvel num guia 3D interativo (Three.js) no padrão da Cômoda Ref. 210, com marca do cliente e publicação no domínio da Linxia.
---

# manual-3d

Guia 3D de montagem a partir do PDF do fabricante. A Linxia entrega **pronto**: a fábrica só manda o PDF. Quem pede ajuste é o Gustavo, no chat. Responder em português claro, sem tecnicismo. Isto **não é vídeo**: é a página interativa (reproduzir, pausar, repetir, anterior/próxima, tocar na peça).

**Antes de escrever código, leia `PADRAO-MANUAL-3D.md` inteiro** (em `base/` ou na pasta da máquina): o que foi aprovado, erros já cometidos ao ler o PDF, mapa do código, regras de peso e testes.

Tudo mora em `C:\linxia\videos\manual-montagem\`:

| O quê | Onde |
|---|---|
| Base aprovada (copiar daqui) | `comoda-210/index.html` + `comoda-210/teste.py` |
| Biblioteca de ferragens (reaproveitável) | `biblioteca/ferragens.json` (+ `ferragens.csv` gerado) |
| Junta dados + marca na página | `build.py <pasta>` (python -I) |
| Padrão aprovado, erros a evitar, mapa do código | `PADRAO-MANUAL-3D.md` |
| Testes (contas, uso, fotos, peso) | `testes/testar.js` (Node) |
| Painel de manuais do cliente | `central-evidencia/index.html` (modelo) |
| Publicação de um cliente | `C:\linxia\<cliente>-deploy\` (modelo: `C:\linxia\evidencia-deploy`) |

## Em outro computador (skill vinda da conta Claude)
Se `C:\linxia\videos\manual-montagem\` **não existir**, crie essa pasta e copie para ela o conteúdo da pasta `base/` desta skill (fica ao lado deste SKILL.md): `comoda-210/`, `biblioteca/`, `central-evidencia/`, `testes/`, `build.py`, `PADRAO-MANUAL-3D.md`. A partir daí, siga igual. Se a pasta já existir, **use a da máquina** (nunca sobrescreva a biblioteca local), com uma exceção: se nela **não houver** `PADRAO-MANUAL-3D.md`, a base de lá é a antiga (pesada e com erros de leitura do PDF); mostre ao Gustavo e, com o OK, atualize `comoda-210/`, `testes/`, `build.py` e o padrão pela cópia da skill.
Sem acesso ao Windows (sessão na nuvem): trabalhe em `manual-montagem/` do repositório; se não existir, crie a partir de `base/`.
Precisa na máquina: Python com `playwright` (`pip install playwright` + `python -m playwright install chromium`) para os testes; Node + `npx wrangler login` na conta Cloudflare da Linxia para publicar. O certificado do AVG (`avg-root.pem`) só é necessário se a máquina tiver AVG.
A cópia em `base/` é uma foto de 22/12/2026: quando o padrão ou a biblioteca mudarem, recopiar para `base/` e reenviar o .zip da skill para a conta.

## Antes de começar, pergunte só o que falta
1. **PDF** do manual (caminho). Leia **todas** as páginas antes de escrever código.
2. **Cliente** (marca) e se esse guia vai com a marca dele. Se o cliente já existe (ex.: Evidência), reaproveite `marca.json` e a pasta de deploy dele.
3. **Nome do modelo** como o cliente chama (ex.: "Cômoda Ref. 210").

## Passo a passo
1. **Pasta do produto**: `videos/manual-montagem/<modelo-ref>/` (ex.: `roupeiro-305`). Copie `comoda-210/index.html` e `comoda-210/teste.py` para lá. Anote a hora de início (o Gustavo mede ~1 h por manual simples).
2. **Cadastro** em `<pasta>/produto.json` (mesmo formato da cômoda): peças da tabela do PDF (código, nome, qtd, medida ou `null`) e ferragens apontando para ids da biblioteca. Ferragem que **já existe** na biblioteca: só referencie. Ferragem nova: cadastre uma vez em `biblioteca/ferragens.json` com `tipo` de um desenho existente (parafuso, prego, cavilha, cantoneira, corredica, sapata_l, sapata_u, puxador, rolete, porca, cola) ou crie o desenho novo no `HW` da página e use o mesmo `tipo` dali em diante.
3. **Geometria e etapas** no `index.html` (trocar o miolo da cômoda pelo móvel novo): medidas do PDF; se o PDF não tiver medidas, estime pelo desenho e o cartão diz "medida não informada no PDF". Etapas na ordem do manual, agrupadas em partes (ex.: Gavetas / Corpo / Encaixe).
4. `python -I build.py <pasta>` → injeta biblioteca + produto, gera `tabela.csv` e, se houver `marca.json`, a versão do cliente em `<pasta>/cliente/index.html`.
5. **Teste**: `node testes/testar.js` nos modos `contas`, `uso` e `fotos` (pc e cel) e `peso` (ou `python -I <pasta>/teste.py`, com contas e fotos). Olhe as fotos; corrija; teste de novo.
6. **Auditoria**: `<pasta>/AUDITORIA.md` com a tabela de contas (total do PDF × onde entra no guia) e as dúvidas para a fábrica.
7. **Entrega**: versão sem marca pode ir para artifact privado; **versão com marca do cliente só no domínio da Linxia**, e só com o OK do Gustavo (ver Publicação).

## Padrão obrigatório (cada item foi pedido ou corrigido pelo Gustavo)
- **Toda ferragem do PDF aparece**; o que o PDF não posiciona vai para lista à parte e para a auditoria como sugestão, nunca inventado. Tabela e rótulos do PDF mandam: conta que não fecha vira dúvida, não peça nova.
- **Etapa 1 "Confira as peças"**: mesa com todas as peças deitadas + bandeja com as ferragens ampliadas, etiqueta "código ×qtd". A bandeja aparece **só** nessa etapa.
- **Código do manual em cada peça**, rótulos fora do móvel com linha; tocar na peça acende todas as iguais e abre o cartão (nome, medida, qtd total, etapas em que entra).
- **Ferragem clicável**: rótulo da ferragem seleciona; toque a até 22 px de uma peça pequena já seleciona.
- **Ferragem repetida nunca uma a uma**: a primeira devagar, o resto rápido (`rh`), com contador até o total. Subconjunto repetido (ex.: 10 gavetas): monta 1, os outros aparecem prontos com contador 10/10.
- **Cola**: a bisnaga visita furo por furo deixando uma gota branca, rótulo "Cola nos furos · n/total", só depois entra a cavilha; aviso escrito para quem não sabe nada.
- **Cavilha nunca atravessa a peça de cima.**
- **Mostrar o encaixe**: parafuso/sapata por baixo → o móvel fica deitado como no desenho (`bodyPose`) e levanta no fim; peça escondida → câmera própria em cada ação (`acts`).
- **Ferramenta é ilustrativa** (chave de fenda mesmo se o manual disser parafusadeira).
- **Leve**: nada de efeito que trave no celular; piso liso e parede simples. Regras em `PADRAO-MANUAL-3D.md`, seção 5.
- **Prático**: ações numeradas tocáveis, conferência com lista do que falta, contador de conjunto repetido, voz, mais devagar, retomar.
- **Sem tapete na sala.** `<meta charset="utf-8">` e `<meta name="viewport" ...>` no topo (sem eles os acentos quebram fora do artifact e o celular cai no layout de computador).
- Marca do cliente: logo no alto do painel (centralizada) e quadro na parede da sala com logo + nome do modelo.

## Publicação no domínio da Linxia (só com OK do Gustavo)
Um Worker de arquivos estáticos **por cliente**, separado de tudo (nunca misturar clientes; Evidência ≠ Atualle):
- `C:\linxia\<cliente>-deploy\wrangler.toml`: `name = "<cliente>-previa"`, `[assets] directory = "./site"`, rota `<cliente>.linxiastudio.com.br` com `custom_domain = true`.
- `site/_headers` com `X-Robots-Tag: noindex, nofollow`; `site/index.html` redireciona para `/manuais/`.
- Cada guia em `site/<modelo-ref>/index.html` (cópia de `<pasta>/cliente/index.html`); painel em `site/manuais/` com um cartão por guia (link `/<modelo-ref>/`).
- Antes do deploy, no PowerShell: `$env:NODE_EXTRA_CA_CERTS = "$HOME\avg-root.pem"` (certificado do AVG) e depois `npx wrangler deploy` na pasta.
- Depois: abrir o endereço publicado num celular simulado (Playwright), seguir do painel até o guia, conferir acentos e erros.

## Ao entregar
Link, o que tem em cada parte, contas da auditoria, dúvidas para a fábrica (medidas, posições interpretadas), o que foi testado e o que não foi, e o tempo gasto (hora de início até a entrega).
