# Auditoria técnica: Cômoda Ref. 210

Conferência do manual em PDF (4 páginas) contra o guia 3D. A tabela e os desenhos do PDF mandam; o que não fecha vira dúvida, nunca peça inventada.

## Contas que fecham

| Item | Total no PDF | Onde entra no guia | Confere |
|---|---|---|---|
| D Cavilha 6 × 30 | 46 | 4 por gaveta (40) + 6 no tampo superior | Sim |
| S Parafuso 3,5 × 12 | 46 | 4 por gaveta (40) + 6 nas cantoneiras do tampo | Sim |
| C Cantoneira 18 × 18 | 23 | 2 por gaveta (20) + 3 no tampo | Sim |
| E Prego anelado 10 × 10 | 160 | 16 por gaveta: 4 no traseiro + 12 no fundo | Sim |
| B Parafuso 3,5 × 25 | 20 | 2 por puxador | Sim |
| M Puxador 96 mm | 10 | 1 por gaveta | Sim |
| P Corrediça plástica | 16 | 4 fileiras × 4 faces (laterais e os dois lados da divisória) | Sim |
| F Prego 10 × 10 | 64 | 8 nas sapatas H + 2 nas sapatas V + 54 nas costas | Sim |
| A Parafuso 3,5 × 40 | 10 | Base do corpo (passo 1) | Sim |
| Q Rolete / R Parafuso 3,5 × 20 | 4 / 4 | 1 parafuso R por rolete | Sim |
| T Porca plástica | 2 | Tampo inferior, lado da lateral direita | Sim |
| H, V, U, J | 4, 2, 1, 2 | Etapas 9, 9, 9 e 2/8 | Sim |

Todas as 16 ferragens e as 12 peças da tabela aparecem no guia. O `teste.py` conta as peças do 3D e avisa se alguma quantidade não bater com a tabela (a cola J não é contada por peça).

## Corrigido em relação à versão anterior do guia

- **Tampo inferior 11**: cobre só o vão da direita, como no desenho do passo 1. Antes ia de ponta a ponta.
- **Corrediça fina U**: apoia a gaveta de baixo da esquerda, que não tem tampo embaixo.
- **Travessa 12**: deitada, atrás, a pouco mais da metade da altura. Antes estava em pé, no alto.
- **Corpo**: montado deitado de costas nas etapas 7 a 9, como no desenho, e levantado no fim da etapa 9.
- **Corrediças P**: ficam sob as gavetas 1 a 4 de cada lado, com 5 pinos.
- **Cantoneiras do tampo e puxador**: posição e formato conforme o desenho.

## Dúvidas para a fábrica

1. **Medidas das peças.** O PDF não traz nenhuma medida. O 3D usa proporções tiradas do desenho; o cartão de cada peça diz "Medida não informada no PDF". Pedir o plano de corte.
2. **Cavilha no rodapé?** O passo 1 mostra cola e cavilha perto do rodapé e da lateral 2, mas a conta não deixa nenhuma para lá: 40 nas gavetas + 6 no tampo = 46. O guia não coloca cavilha nesse ponto. Confirmar.
3. **Lado do fundo da gaveta.** O texto diz que o lado sem os cantos cortados entra na ranhura da frente; o detalhe do desenho parece mostrar o canto cortado na ranhura. O guia segue o texto. Confirmar.
4. **Travessa 12.** Confirmar a altura exata.
5. **Corrediça fina U.** Confirmar que serve à gaveta de baixo da esquerda.
6. **Roletes Q.** No guia ficam na frente, no alto dos 2 vãos, nas 4 faces. Confirmar a posição.
7. **Parafusos A (10).** O total confere, mas o desenho não detalha cada furo. No guia: 4 pela lateral 2 (2 nos rodapés, 2 nas porcas T), 2 por baixo do tampo inferior, 1 pela divisória na travessa e 3 pela lateral 1 (2 nos rodapés, 1 na travessa).
8. **Pregos F das costas (54).** O manual não mostra cada prego. No guia: 36 nas verticais, 9 em cima e 9 embaixo, como sugestão.
9. **Sapatas H e V.** Posição lida do desenho: H nos 4 cantos, V no meio dos rodapés. Confirmar.
10. **Ordem da etapa 7.** O PDF mostra a base numa figura só; a sequência das ações é sugestão.
11. **Comprimento dos pregos.** "10 × 10" não diz o comprimento em mm. O 3D usa 20 mm.

## Erros de texto no PDF (não afetam a montagem)

- Sapata L 40 mm (H): a tradução diz "Tirador / Handle", que é puxador.
- Tampo inferior (11): a tradução diz "Left Top".
- Lateral esquerda (1): "Left sid", sem o "e".
