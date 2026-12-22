# Padrão do manual 3D

O que foi aprovado na Cômoda Ref. 210 (22/12/2026) e vale para os próximos. Ler inteiro antes de começar um guia novo.
Base para copiar: `comoda-210/`. Regras de entrega e publicação: `SKILL.md` da skill `manual-3d`.

## 1. O que o Gustavo aprovou

- **Realista no móvel, simples no resto.** Madeira com veio em escala real, ferragem com forma verdadeira (rosca, cabeça, pinos), ferramenta que bate e gira. Piso liso cinza-claro e parede simples: "essa parte de piso não tem muita importância".
- **Leve.** Travar é defeito. Qualquer efeito novo só entra se o teste de peso não piorar.
- **Prático para quem está montando**, com as mãos ocupadas e sem experiência:
  - ações curtas e numeradas por etapa; tocar numa ação passa só aquele movimento, com a câmera já no lugar;
  - conferência das peças com marcação e "Copiar lista do que falta";
  - contador do conjunto repetido ("3 de 10 gavetas prontas") e "Montar a próxima gaveta";
  - leitura em voz, "Mais devagar", tela não apaga, "Continuar de onde parei";
  - cartão do parafuso compara o comprimento com os outros;
  - tela cheia (no iPhone, a ficha some do mesmo jeito) e "Ver como desenho".
- Ao fim da etapa, o botão destacado passa a ser "Próxima".

## 2. Ordem de trabalho

1. **Ler todas as páginas do PDF com zoom**, passo por passo. Recortar e ampliar cada figura.
2. **Fechar as contas antes de desenhar**: cada ferragem, total da tabela = soma das etapas. O que não fecha vira dúvida.
3. **Responder a lista da seção 3** olhando o desenho, não o costume.
4. `produto.json`: peças, ferragens e, se houver conjunto repetido, `repeticao` (`ate_etapa`, `vezes`).
5. Página: trocar as partes da seção 4.
6. `python -I build.py <pasta>`, testar (seção 6), olhar **todas** as fotos, corrigir.
7. `AUDITORIA.md`, versão do cliente e entrega.

## 3. Onde já erramos: conferir no desenho

A primeira versão da 210 parecia certa e tinha estes erros:

| Errado | Certo, pelo PDF | Pergunta para o próximo |
|---|---|---|
| Tampo inferior de ponta a ponta | Só no vão direito | Cada tampo e prateleira cobre quais vãos? |
| Travessa em pé, no alto | Deitada, atrás, a pouco mais da metade | Peça estreita: deitada ou em pé? Frente ou fundo? Que altura? |
| Corrediça avulsa sem função | Apoia a gaveta sem tampo embaixo | Ferragem com 1 unidade: por que é diferente? |
| Corpo montado em pé | Deitado de costas até levantar | Em que posição o desenho mostra o móvel em cada passo? |
| Cantoneiras no canto da frente | No meio da profundidade | Em que face e profundidade fica cada ferragem? |
| Puxador reto | Em arco | A forma da ferragem bate com a figura da tabela? |

Conferir também: lado dos cantos cortados e ranhuras, quantos pregos por lado, onde entra cola.
Quando texto e desenho discordam, seguir o texto, avisar na etapa e pôr na auditoria.

## 4. Como a página é feita (`index.html`)

O script vai nesta ordem:

| Parte | O que tem | Num móvel novo |
|---|---|---|
| `MARCA`, `DADOS` | Gerados pelo `build.py` | Não mexer |
| `STEPS` | Título, fase, texto, aviso, ferramenta, peças e `acts` | **Reescrever** |
| Cena, texturas, sala | Luz, sombra, madeira, piso, parede | Manter; ajustar só a cor da madeira |
| `hw()` | Desenho 3D de cada tipo de ferragem | Manter; acrescentar tipo novo |
| Medidas | `W`, `D`, `HL`, `T`… em metros | **Reescrever** |
| Itens (`add(...)`) | Cada peça e ferragem: posição, etapa, quando entra | **Reescrever** |
| Ferramentas | Chave, martelo, martelo de borracha | Manter |
| `PART_DIM` e mesa da etapa 1 | Tamanho das peças e fileiras | **Reescrever** |
| Rótulos, animação, câmera, voz, toque, interface | Motor do guia | Manter, exceto os pontos abaixo |

**`acts`**: `[fim, "texto", [giro, altura, distância, alvoY, alvoZ, alvoX]]`. `fim` vai de 0 a 1; a última ação termina em 1. Giro 0 é de frente; perto de `PI`, por trás.

**`add(obj, etapa, {...})`**: `code` (peça) ou `hw` (ferragem); `off` = de onde vem; `delay` e `dur` = quando entra (0 a 1 da etapa); `spin` (parafuso), `nail` (prego), `tap` (cavilha no martelo de borracha); `pl` e `plPos` (rótulo); `until` (some a partir da etapa); `layout` (só na mesa da etapa 1). `rh(i, n, a, b)` faz a primeira devagar e o resto rápido. `holes()` põe os furos prontos; `glueRun()` faz a cola.

**Pontos presos à 210, para trocar:**
- título no `<title>` e em `.brand`;
- fases da barra de progresso (`["Início", 0, 1], ["Gavetas", 2, 6]…`);
- `onBench()`, `POSE` e `benchPose()`: etapas em que a gaveta é montada à parte e como ela vira;
- `bodyPose()`: etapas em que o corpo fica deitado (7 a 9);
- `innards()`: gaveta fechada (etapa 11, código `G`);
- `STACK` e contador de gavetas;
- rótulos da visão geral (`["1", "2", "3", "8"]`);
- `BODY_FB` e `BENCH_FB`: caixas usadas para pôr os rótulos fora do móvel;
- `aimSun`: a área da sombra acompanha a distância da câmera; em móvel alto (roupeiro), conferir se a sombra não corta.

## 5. Regras de peso

| Decisão | Motivo |
|---|---|
| Sem efeito de sombra nos cantos (GTAO, composer) | Era o que mais pesava |
| Resolução limitada a 1,5 | Acima disso pesa muito e quase não se nota |
| Sombra só refeita quando algo se move (`shadowMap.autoUpdate = false`) | Girar a câmera não muda a sombra. Se mover algo por código novo, marcar `needsUpdate` |
| Mapa de sombra 2048; 1024 no celular | Mesmo motivo |
| Parafuso, prego e cavilha sem sombra própria | São muitos e quase não aparece |
| Piso e paredes simples (`MeshLambertMaterial`) | Cobrem a tela toda |
| Interior de gaveta fechada não é desenhado | Não se vê |
| Só desenha quando algo muda | Poupa bateria |
| Qualidade cai sozinha em 3 níveis se o aparelho não acompanha | Aparelho fraco continua usável |
| Formas iguais reaproveitam a mesma geometria (`geo(chave, …)`) | 160 pregos custam 1 forma |

Referência em navegador simulado (só serve para comparar na mesma máquina): no computador, de cerca de 1.450 para 265 ms por quadro; no celular, de 370 para 165 ms.

## 6. Testes

```
node testes/testar.js contas <pasta>
node testes/testar.js uso <pasta> pc
node testes/testar.js uso <pasta> cel
node testes/testar.js fotos <pasta> pc
node testes/testar.js fotos <pasta> cel
node testes/testar.js peso <pasta> cel
```

No Windows, `python -I <pasta>/teste.py` faz contas e fotos. Teste automático não substitui olhar as fotos. Procurar:
- rótulo tapando a própria ferragem, principalmente no celular;
- ferramenta fora da tela ou atravessando peça;
- ferragem escondida: aproximar ou mudar o lado da câmera;
- piso da cor do móvel;
- móvel cortado em 390 × 844.

Só um celular de verdade confirma: fluidez, voz, tela cheia no iPhone.

## 7. Armadilhas técnicas

- Classe CSS reaproveitada em rótulo herda margem e desalinha: rótulo de peça usa `.pc`.
- `localStorage` usa `PROD.ref` na chave. Cada produto precisa de `ref` própria, senão a lista de um aparece no outro.
- O teste trava a qualidade com `guia.fixa()`. Para testar o ajuste automático, não chamar.
- Na nuvem o jsdelivr é bloqueado: `npm i three@0.170.0` e `THREE_DIR`.
- Página com marca de cliente nunca vai para o link do Claude, só para o domínio da Linxia, com OK do Gustavo.

## 8. Situação da Cômoda 210

- Guia sem marca: link privado do Gustavo no Claude.
- Versão Evidência: `comoda-210/cliente/index.html`, pronta, **ainda sem OK** para ir ao ar.
- 11 dúvidas abertas com a fábrica: `comoda-210/AUDITORIA.md`.
- Falta conferir num celular de verdade.

## 9. O que pedir para o próximo

PDF, nome do cliente, nome do modelo e logo (se o cliente for novo). Se a fábrica tiver, o **plano de corte** com as medidas: evita a maior dúvida da 210.
