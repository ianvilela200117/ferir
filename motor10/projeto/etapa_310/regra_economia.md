# A LOJA A 40% E O BALCÃO (a etapa do Dia 310) — rascunho do capítulo

> A decisão do jogador: a loja paga 40% pelas peças (foi ele quem escolheu o número). A onda 1 da etapa tinha baixado para um terço, porque a forja nova fazia da loja uma mina. Os 40% voltaram, e quem segura a mina é outra coisa: **o balcão**.
> Os números: `tabelas_mercado.py` (`PAGA_PECA`, `FARTA`, `BALCAO`, `BALCAO_DIAS`, `balcao_ocupa`). O motor: `mercado.py` (`balcao`, `ocupa_balcao`, `farta`, `diz_balcao`), `estado.py` (o campo `lugar.balcao`), `masmorra.py` (a parte de quem vai junto).
> O banco: `provas_mercado.py` (O BALCÃO; FORJAR PARA A LOJA NÃO É MINA; A MÃO BOA NUMA LOJA NOVA NÃO É MINA; A FEIRA RARA NÃO É MINA), `provas_oficio.py` (FJ8, Q5, Q8), `provas_manha.py` (MA9), `provas_habilidades.py` (HB9), `provas_caca.py` (o coletor).

---

## A. O texto da regra (8.8, no lugar de "A loja farta conta a prateleira inteira da categoria")

- **A loja pede** o valor, sem os 10% dos bens. **Pelas peças ela paga 40% do valor** a quem não tem mão de comércio, e 5 pontos a mais por grau, até 60% (8.7; `tabelas_mercado.PAGA_PECA`).
- **A peça igual.** A loja paga **20% a menos por cada peça igual que já tem na prateleira** (mesmo tipo, mesma família ou material, mesma categoria; o recorte da armadura não conta).
- **O BALCÃO.** A loja compra peça de quem chega com a prata que gira no balcão, e cada peça comprada **ocupa lugares** dele até achar quem a leve. **A obra nova** (a peça que tem autor vivo: alguém deste tempo a forjou, e pode forjar outra amanhã) ocupa **a Comum 1, a Incomum 2, a Rara 4, a Épica 8**. **A peça achada, tomada, herdada ou antiga** (sem autor vivo) ocupa **1 lugar, seja qual for a categoria** (a decisão do Mestre na junção: com o dobro por categoria para todas, quatro Raras de uma descida saíam por 432, 103, 24 e 5, e uma Única vendida fechava a loja por meses; o que o balcão segura é a forja para vender, `mercado.obra_nova`).
  **Por lugar ocupado, a loja paga 30% a menos pela peça seguinte, seja qual for** (as reduções se multiplicam). O tempo desocupa um lugar por vez: **um a cada 7 dias na capital, 8 na cidade, 10 na vila, 14 na aldeia e no posto**.
  - **Uma peça só, vendida a uma loja que não a tem, com o balcão livre, rende os 40% inteiros, sempre.** O balcão pesa na repetição, nunca na primeira.
  - Numa vila, quatro Comuns de tipos que a loja não tem, vendidas no mesmo dia por um Leigo, saem por 40%, 28%, 20% e 14% do valor. Uma a cada dez dias, todas saem por 40%.
  - O que o povo do lugar faz e o que a loja já tinha **não ocupam o balcão**: só o que se vende a ela. (A regra de antes contava a prateleira inteira da categoria, e a loja cheia de espada do ferreiro da vila pagava nada por uma peça que ela não tinha.)
  - Vale para toda peça vendida, também a que se tirou de um morto (essa ocupa um lugar só): quem volta da descida com quatro Raras de feitios diferentes leva 432, 302, 211 e 148 no mesmo dia; quem as forjou, 432, 103, 24 e 5. Vende-se a melhor primeiro, ou anda-se até outra loja. **O balcão é de cada lugar.**
  - O que a loja **pede** não muda. O que ela compra vai para a prateleira, e quem compra a igual de lá abre espaço para outra igual (o balcão, só o tempo desocupa).
- **A mesa diz antes da venda** (`mercado.py ver` e a MESA, a linha **O balcão**): livre, a regra numa frase; ocupado, "hoje paga 70% do que pagaria por qualquer peça, porque comprou há pouco (o balcão tem 1 lugar ocupado; desocupa um a cada 10 dias, e volta ao preço inteiro em 10 dias)". A venda diz o mesmo no fim.
- **A parte de quem vai junto** (o `pegar` da descida) usa a mesma conta: o que a loja de casa daria hoje por ela a um Leigo, com o balcão e a prateleira como estão, e as peças pegas juntas contam uma depois da outra.
- O `alvo de peças` do lugar (`lugar.alvo_pecas`) fica só como o registro do que a prateleira tinha ao abrir. Não entra mais em preço nenhum.

### O que se mediu (N = 300)

| Quem forja para vender, em 30 vilas de teste com a loja nova | Meta | Medido |
| --- | --- | --- |
| o ferreiro de começo (FORJAR PARA A LOJA) | até 6 por dia nos 5 primeiros dias, o pior até 12; até 4 depois | 4,7 (o pior 4,8); 1,1 depois |
| o mesmo com a tenaz Incomum de poupa-ferro (FJ8) | as mesmas | 5,6 (o pior 5,6); 1,5 depois |
| o mesmo com a gazua na lista (MA9) | as mesmas | 4,8 (o pior 4,8); 0,8 depois |
| o mesmo com a Língua de Feira no Grão-Mestre (HB9) | as mesmas | 5,5 (o pior 6,2); 1,9 depois |
| **quem já é Treinado** (meta nova) | até 27 (uma vez e meia o soldo de 18), o pior até 54; até 4 depois | 18,0 (o pior 32,0); o anão 23,1 (35,4); quase nada depois |
| **quem já é Mestre** (meta nova) | até 36 (o dobro do soldo), o pior até 54; até 4 depois | 21,4 (o pior 35,0); o anão 31,1 (35,4); quase nada depois |
| a feira rara: a peça que mais rende, na capital, 120 dias | até 6 por dia; quem espera o balcão, até 20 | de 2,2 a 4,2; o que espera, 3,0 (Leigo) a 11,8 (Lendário em comércio) |
| o coletor a soldo | até 24 por dia no primeiro mês, 6 em 120 dias | 11,9 no primeiro mês, 2,7 em 120 dias (com a escolta, 4,5 e 0,9) |

Sem o balcão, com a forja nova, os 40% davam 35 por dia ao Treinado e 61 ao Mestre. Com um terço (a onda 1), 25 e 42. O motor de antes da etapa, com 40%: 9,6 e 10,1, mas com a forja velha.
**O que o balcão não segura, de propósito:** a primeira peça. Um Mestre anão com a build inteira e as ferramentas dele que tire UMA Rara na primeira semana recebe os 40% dela (de 350 a 720 de prata) e passa de qualquer média de cinco dias. É a peça dele, vendida uma vez.

---

**No 8.7 (a mão de comércio), a linha nova:**
- **O que o balcão conta** (a etapa do Dia 310): quem é Iniciante em comércio lê, no mercado, que bens dali pagam hoje a compra se levados a um lugar a até 8 blocos de estrada, na conta dos primeiros 10 (`CONTA_*`). A linha diz o bem, o lugar e os blocos, sem o preço de lá (o preço é da única Preço do Outro Lado). Quase sempre ela diz que nada paga: os mercadores do mundo levam o que falta antes (21.6). A rota abre quando uma estrada fecha, uma seca ou uma horda mexe no que há, e dura poucos dias.

## B. As linhas velhas do `REGRAS.md` a trocar

As linhas são as do arquivo no começo da etapa. **Ficam como estão**, porque já dizem 40%: 909 (de 40 a 60%), 921 a 925 (40 · 45 · 50 · 55 · 60%), 952 a 955 (432 · 302 · 43 · 72), 986, 995, 1294, 2556, 3011, 3102.

| Linha | O que está | O que fica |
| --- | --- | --- |
| **941** | "É o que fecha a conta de quem forja para vender com o salário de quem trabalha (8.13)" | tirar a frase: quem fecha a conta é o balcão. O resto fica |
| **942 a 946** | "A loja farta conta a prateleira inteira da categoria" até "40%, 32%, 26% e 20% do valor" | o texto da seção A: **O BALCÃO** inteiro |
| **983** | "e o alvo de peças por categoria (o que a prateleira nasce tendo: 8.8)" | "e o registro do que a prateleira nasce tendo (`alvo_pecas`; não entra em preço)" |
| **998** | "3, 2, 1 e recusa as outras onze" | "3, 1, 1 e recusa as outras onze (não valem uma moeda)" |
| **999** | "a loja farta da categoria inteira ..." | "**o balcão**: depois dessas, um malho, que a loja não tinha: sai por 6 (os 20 inteiros, com o balcão livre)" |
| **1000** | "quem compra da prateleira abre espaço de novo ..." | "**uma peça só**, com a prateleira normal ou com 40 peças a mais do povo do lugar: os 40% inteiros nas dez medidas" |
| **1001** | "cerca de 4,7 por dia nos 5 primeiros dias (visto de 4,4 a 4,9 ...)" | "4,7 por dia nos 5 primeiros dias (o pior caso, 4,8), e cerca de 1 depois". Somar as linhas da tabela de cima (Treinado, Mestre, a tenaz) |
| **1005** | "Com a arma pela matéria e a loja farta da categoria inteira (8.8) ..." | acrescentar: "(a loja farta da categoria inteira saiu no Dia 310: no lugar dela, o balcão)" |
| **1006** | "Com a loja pagando 40% pelas peças ... com 52,5% de chance de dar certo" | "**Com a loja pagando 40% pelas peças** (decisão do jogador) **e o balcão** (Dia 310: a forja de quatro partes acerta mais, e reabriu a conta), o ferreiro de começo rende 4,7 nos 5 primeiros dias e cerca de 1 depois. Quem já é Treinado tira 14 por dia na primeira semana de uma loja nova, e o Mestre, 21: é um ganho por loja, não um salário." |
| **1235** | "Com a loja pagando 40% pelas peças e farta depressa (8.8)" | "... e com o balcão cheio depressa (8.8)" |
| **1240** | "quatro peças Raras de tipos diferentes levam 1.274 (432, 345, 276 e 221: a loja farta, 8.8), e as nove ... sobram 136" | "quatro peças Raras de tipos diferentes, achadas na descida e vendidas no mesmo dia, levam 1.093 (432, 302, 211 e 148: o balcão, 8.8; a peça achada ocupa um lugar). Forjadas por quem vende, 564 (432, 103, 24 e 5): a obra Rara ocupa quatro lugares, e numa vila a segunda só volta a valer inteira 40 dias depois." |
| **2000** (o `pegar`) | "(40% do valor, com a loja farta como está)" | "(40% do valor, com o balcão e a prateleira como estão)" |
| **2162** | "a loja farta conta a gazua junto com as peças da mesma categoria" | "a gazua ocupa o balcão como as outras peças" |
| **3180** (Inteligência) | "**a leva da alquimia** (fora da Lei do Valor) e **a Conjuração do arcano fora da luta**: soma por cima" | "**a leva da alquimia**: soma (Inteligência − 50) ÷ 10, de −2 a +5 (a régua da bancada: o peso do atributo não mexe na obra) · **a Conjuração do arcano fora da luta**: soma por cima" |

**8.7** (a tabela da mão de comércio) não muda. **MA9** (2186): "perto de 4,5 por dia (o pior caso, 5), e nada depois" → "4,8 por dia (o pior caso, 4,8), e cerca de 1 depois".

---

## C. O que isto anula nos outros rascunhos da etapa

- **`regra_forja.md`, parte B:** as linhas do rascunho sobre **909, 921 a 925, 941, 946, 952 a 955, 986, 995, 1006, 1235, 2556, 2162, 1240, 1294 e 3102** (o "um terço", o 53,3%, 360 · 252 · 36 · 60): **não aplicar nenhuma**. Vale a seção B daqui.
- **`regra_forja.md`, parte C**, "A loja paga **um terço** pelas peças (eram 40%), mais 5 pontos por grau de comércio": trocar pela linha do GUIA daqui (seção D).
- **`regra_forja.md`, parte D**, "**A loja paga um terço pelas peças** (eram 40%) ...": tirar. Vale a linha do MUDANCAS daqui (seção E).
- **`regra_peso.md`**, a tabela, a linha **Inteligência**: "investigar, a Conjuração do arcano fora da luta, a leva da alquimia | +2 por cima" → "investigar, a Conjuração do arcano fora da luta | +2 por cima; **na leva da alquimia, +1** (a régua da bancada)".
- **`regra_materia.md`**, "a prateleira farta come o ganho (8.8)": → "o balcão da loja come o ganho (8.8)".
- **`regra_povos.md`** não muda: o anão ficou como está (a medida, na seção F).

---

## D. As linhas do GUIA (`GUIA_MUNDO.md`)

No fim da seção A FORJA DE QUATRO PARTES (no lugar da linha do "um terço"), e vale também para o saque:

- **A LOJA E O BALCÃO** (REGRAS 8.8): a loja paga **40%** pelas peças, mais 5 pontos por grau de comércio, e 20% a menos por igual que já tem. **A primeira peça sai inteira; cada peça vendida tira 30% da seguinte, seja qual for** (a OBRA NOVA, de autor vivo, pesa mais: a Incomum por duas, a Rara por quatro; a peça achada, tomada ou antiga pesa por uma só), e o balcão esvazia um lugar a cada 7 a 14 dias. A linha **O balcão** da MESA diz quanto ela paga hoje e quando volta ao inteiro.
  O Mestre diz isso à mesa ANTES de o jogador vender a segunda peça ("o mercador coça o queixo: já comprei duas suas nesta semana"). Vende-se a melhor primeiro; o resto espera, vai a outra loja, ou serve de encomenda.

E uma linha na seção da MESA (o que o SÓ O MESTRE não repete mais):

- No SÓ O MESTRE, o talento de quem está aqui vem em letras (P Prodígio, J Jeitoso, N Negado); o Lerdo sai no `talento.py mestre ID`; a frente que acabou vem só pelo número (`frentes.py mestre` diz todas); a mão de cada um, no `habilidade.py mao quem=ID`. Nos Fatos do turno, os eventos de rotina sem texto vêm juntos, com os números.

---

## E. A linha do MUDANCAS.md

## Etapa do Dia 310 (fora do jogo): a loja a 40% e o balcão
- **Por quê:** a loja paga 40% por decisão do jogador. A forja de quatro partes acerta mais, e com 40% a loja nova virava mina (35 de prata por dia para um Treinado, 61 para um Mestre, na primeira semana). A onda 1 baixou a paga para um terço; a decisão dele voltou, e o freio mudou de lugar.
- **O balcão** (`lugar.balcao`): cada peça vendida ocupa lugares (a obra nova, de autor vivo: Comum 1, Incomum 2, Rara 4, Épica 8; a achada, tomada ou antiga: 1), e por lugar ocupado a loja paga 30% a menos pela seguinte, seja qual for; o tempo desocupa um lugar a cada 7 a 14 dias. Uma peça só rende sempre os 40% inteiros. A mesa diz antes da venda.
- **Saiu** a conta "acima do alvo da categoria": no save, o ferreiro da vila enchia a prateleira, e uma peça que a loja não tinha saía por nada.
- **As metas novas:** o Treinado até 27 por dia e o Mestre até 36 na primeira semana de uma loja nova (medido: 14 e 21; o anão, 23 e 29). A mão melhor rende mais que o soldo de 18, e não o triplo.
- **A leva da alquimia** lê a Inteligência pela régua da bancada (÷ 10): com o peso novo ela somava o dobro da Afinidade, que é o atributo do ofício. A frase do fim da leva, do encanto e da runa diz todas as parcelas (a Inteligência, a árvore, o povo).
- **O anão na forja** (Q8): a oferta é cumprida no `pede`, na conta e no dado. O ferreiro do mundo passou a olhar a peça: o anão não soma mais no arco de um rival.
- **O coletor já Treinado conta primeiro** na entrada da matéria (dois mundos gerados ganhavam um coletor a mais).
- **A MESA e o RETOMAR** do dia 90 cabem de novo: até 19,8 KB nas duas sementes da prova (o teto, 22; antes do corte, até 23,9). Cortado o que se repetia; nada do que decide saiu.

---

## F. As contas cruzadas da junção

**A Inteligência na leva.** Somava pela régua do peso novo, (Inteligência − 50) ÷ 5, de −4 a +10, contra uma CD (28 + 6 por categoria) medida com a régua velha, em que a Afinidade vale ÷ 10. Com Inteligência 80, um Mestre acertava a leva Rara em 77% (sem a Inteligência, 52%). Pela régua da bancada, 66%. A prova: Q5.

**O encanto do povo.** O gnomo soma 3 e o meio-orc tira 3 na soma do encanto. Estava na oferta do nascimento e no "Você", mas a conta do foco e do amuleto (`oficio.py pede`) e a frase do fim não diziam a parcela: a soma escrita não fechava com o dado. Agora diz "+ o povo 3" ou "− o povo 3". A prova: Q5.

**O anão na forja** (+4 em cada uma das três partes de trabalho, +12 na soma; com os atributos do povo por cima dos do ferreiro da meta):

| Quem, em que obra | A meta (o humano) | O humano | O anão |
| --- | --- | --- | --- |
| o recém-nascido da forja, matéria Incomum: a Incomum | 50 a 70% | 66% | 92% |
| o mesmo, matéria Rara: a Rara | 6 a 15% | 10% | 27% |
| o Treinado de build, matéria Incomum: a Rara | 15 a 35% | 27% | 60% |
| o mesmo, matéria Rara: a Rara | 70 a 90% | 81% | 97% |
| o Mestre do mundo, núcleo Épico: a Épica | 25 a 45% | 27% | 54% |
| o Mestre de build, núcleo Épico: a Épica | 70 a 90% | 85% | 97% |
| o Mestre tardio, núcleo Único: a Única | 35 a 60% | 42% | 71% |
| o Lendário de build, núcleo Lendário: a Lendária | 8 a 25% | 13% | 30% |
| o melhor possível, núcleo Lendário: a Lendária | 60 a 85% | 81% | 95% |

O anão passa da faixa do humano em quase toda linha: é a vantagem muito grande que o jogador pediu (+12 na soma), e o que ela rende em prata cabe nas metas da loja. O topo segue difícil (a Lendária, 30%). O povo não foi mexido.

## G. O tamanho da mesa (a MESA e o RETOMAR somados, em bytes; o teto da prova ROBÔS é 22 KB)

| Onde | Antes da etapa | Com a etapa, sem corte | Com o corte |
| --- | --- | --- | --- |
| o robô do dia 90, seis sementes | 22,5 KB (o pior de duas) | 23.871 (o pior de duas) | de 19.177 a 21.491 |
| uma cópia do save, um personagem novo em Ribeira da Névoa | 24.463 | 25.991 | 21.630 |
| o mesmo em Vale do Corvo (a capital) | 23.530 | 24.631 | 19.973 |
| o mesmo em Castro Real (uma vila) | 17.381 | 18.676 | 16.166 |

**O que se juntou ou saiu:** o talento de quem está aqui, numa linha com letras (o Lerdo, no comando) · a prateleira com as iguais juntas e sem repetir a categoria · a tocha na tabela da magia · o preço do ensino dito uma vez ·
os outros povos juntos, por povo · as peças malditas e a manha numa linha cada · as estradas sem bando · as frentes que já acabaram, só pelo número · quatro habilidades altas do mundo, em vez de oito · os eventos de rotina sem texto, juntos no RETOMAR ·
o fato que a pessoa lembra duas vezes, uma vez com "(× 2)".
**O que ficou inteiro:** as poções, a feira rara, as classes, quem se contrata, os serviços de magia, as peças do personagem, a pauta do diretor, as frentes abertas, os dragões.
