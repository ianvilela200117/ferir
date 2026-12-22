# A FORJA DE QUATRO PARTES (a regra da parte FORJA da etapa do Dia 310)

Este arquivo é o texto que o Mestre leva aos livros: o capítulo (A), as linhas velhas a trocar (B), as linhas do GUIA (C) e a linha do MUDANCAS (D).
Os números moram em `tabelas_oficio.py`; a conta, em `oficio.py`; o dado, em `teste.rola_partes`; as provas, em `provas_oficio.py`.

## A. O texto do capítulo (entra no REGRAS.md como a nova 7.3 e a nova 7.6; o que não está aqui fica como estava)

**7.3 Forjar: a LEI DO VALOR EM QUATRO PARTES** (o jogador, no Dia 310: "matéria, técnica, acaso e um quarto que não lembro"; "até a Sorte que eu upava contava"; o quarto é o PROCESSO).
Na **forja** e no **couro**, a categoria não se escolhe: escolhe-se a peça e o que entra nela. A obra rola **quatro dados, um por parte**, cada um **1d20 que rola de novo no 20 e soma**.
Cada parte tem a sua soma; o **TOTAL** é a soma das quatro; a peça sai na **maior categoria cuja CD ele alcança**, até o teto.

| A parte | Os atributos | O que mais soma |
| --- | --- | --- |
| **MATÉRIA** | Percepção e Inteligência | a mão · a matéria (Comum 0, Incomum +20, Rara +40) · o núcleo (Épico +20, Único +40, Lendário +60, por cima da matéria Rara) · a receita (+2) |
| **PROCESSO** | Vigor e Sabedoria (com núcleo, **Afinidade** e Sabedoria: o núcleo se acorda) | a mão · a oficina (0 a 4) · o fogo (+2) |
| **TÉCNICA** | Força e Agilidade (no couro, a Agilidade em dobro) | a mão · o martelo de forja e a tenaz (7.14) · a bigorna (+2) · os nós da árvore · o dom · a pena do corpo |
| **ACASO** | a Sorte, em dobro | a mão · o ajudante (+2) |
| ou **PACIÊNCIA** | a Vontade, em dobro | a mão · o ajudante (+2) |

- **O bônus de um atributo na obra:** 5 com 50, e mais 1 a cada 5 pontos (40 = +3, 60 = +7, 75 = +10, 100 = +15). É o atributo de **agora**: o do nascimento, o da subida e o do uso, tudo conta.
  Dez pontos a mais num atributo valem +2 no total; na Sorte e na Vontade, +4. É régua da obra: a chave do peso (37.1) não mexe nela.
- **A mão** (0, 2, 4, 6, 8) soma em **cada uma** das quatro partes.
- **O preparo e o dom** seguem com a tampa de hoje: os dois juntos, até +8. O dom que a pessoa ainda não viu entra só no total; a mesa não o mostra até ele decidir uma obra.
- **O povo** que dá alguma coisa na obra (`povos.mod(p, 'obra', ...)`) soma na Matéria, no Processo e na Técnica, dito na mesa.
- **As CDs:** Comum **80** · Incomum **120** · Rara **160** · Épica **204** · Única **260** · Lendária **324**. Abaixo de 80, a matéria se perde, e o núcleo junto. Os quatro dados somam 44 em média.
- **O teto, a porta do degrau, o preparo pelo alcance, o tempo (3^k blocos) e o núcleo** ficam como estavam.

**As escolhas de quem forja** (ditas ao abrir a obra, guardadas nela: `oficio.py forjar ... quarto=paciencia capricho=tecnica`):
- **O quarto dado:** `quarto=acaso` (o padrão): a Sorte; o 20 dele vale **dois** efeitos. `quarto=paciencia`: a Vontade; o dado dela **não explode**, e nem o 1 nem o 20 pesam; a obra leva **metade a mais** dos blocos.
- **O capricho:** `capricho=materia|processo|tecnica|acaso` (ou `paciencia`, se é ela o quarto dado): essa parte rola **duas vezes e fica a melhor**; mais metade dos blocos.
- A metade arredonda para cima e é no mínimo 1 bloco; as duas somam (a obra Incomum: 3 blocos, 5 com uma, 7 com as duas; a de núcleo Épico: 27, 41, 55).
- O ferreiro do mundo, o rival e a obra aberta antes desta regra ficam no acaso, sem capricho. O encanto, a alquimia, a gravação, a runa e o ajuste não têm as escolhas: seguem no teste de passar.

**O que a mesa mostra** (`oficio.py pede PEÇA CAT`, antes; `forjar`, depois). Antes: as quatro partes, com cada parcela; o total e as CDs; a chance de cada categoria; **o que mais paga** (o que dez pontos
a mais em cada atributo fariam na chance de hoje); a régua da faixa; as escolhas, com a chance e os blocos de cada uma. Depois: uma linha por parte (o dado, o que soma, a palavra: *falhou feio, fraca, firme, boa, brilhou*) e o total:

```
#1 Aldric, forjar tenaz Incomum: quatro partes, um dado em cada
  MATÉRIA   20+7 +36 = 63: BRILHOU
  PROCESSO  14 +20 = 34: boa
  TÉCNICA   15 +24 = 39: boa
  ACASO     14 +8 = 22: boa
  TOTAL     63 + 34 + 39 + 22 = 158
```

**A FAIXA** (os efeitos saem de quanto faltou para a CD de cima) na escala nova:

| Faltou para a CD de cima | Efeitos da faixa | À mesa |
| --- | --- | --- |
| 26 ou mais | 0 | o terço de baixo |
| 14 a 25 | 1 | o terço do meio |
| 9 a 13 | 2 | o terço de cima |
| 4 a 8 | 3 | colada |
| 1 a 3 | 4 | no fio |

| Faixa | 0 efeito | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Comum (80 a 119) | 80–94 | 95–106 | 107–111 | 112–116 | 117–119 |
| Incomum (120 a 159) | 120–134 | 135–146 | 147–151 | 152–156 | 157–159 |
| Rara (160 a 203) | 160–178 | 179–190 | 191–195 | 196–200 | 201–203 |
| Épica (204 a 259) | 204–234 | 235–246 | 247–251 | 252–256 | 257–259 |
| Única (260 a 323) | 260–298 | 299–310 | 311–315 | 316–320 | 321–323 |
| Lendária (324 a 389) | 324–364 | 365–376 | 377 em diante (sempre no teto: para em 2) | — | — |

No teto a régua para em 2, como antes. O teto de efeitos, o cheio, a escolha (7.16) e o gravador ficam como estavam. O prumo tira do que falta 1, 3, 5, 7 ou 9 (com prumo 1 a 5).

**7.6 Os dados especiais** (na forja e no couro). Contam os dados que abrem em 1 e em 20; o da paciência não conta para nada disto:

| Os dados | O que fazem |
| --- | --- |
| cada 20 (o que abre e os da cadeia) | **+1 efeito**; no dado do **ACASO, +2** |
| um dado abrindo em 1 | **um efeito a menos** (nunca abaixo de zero); a categoria fica |
| dois abrindo em 1 | a peça cai **uma categoria**; a Comum sai **tosca** (metade da durabilidade); a faixa fica |
| três ou mais abrindo em 1 | a matéria e o núcleo **se perdem** (a ferramenta Épica segura: Comum, tosca, sem efeito) |
| dois ou mais abrindo em 20 | **OBRA-PRIMA**: sobe uma categoria, se o teto deixa; no teto, +1 efeito, que pode passar do teto de efeitos |
| dois em 1 e dois em 20 na mesma obra | um apaga o outro: a categoria é a do total |
| o total abaixo de 80 | a matéria e o núcleo se perdem (a ferramenta Rara segura até 8 abaixo: Comum, tosca, sem efeito) |

**A obra treina quem forja** (o uso, 32.5): cada parte treina, uma vez por obra fechada, o **menor** dos dois atributos dela; o acaso, a Sorte; a paciência, a Vontade. O ferreiro que fecha uma obra por dia, um ano, na mesma mão
e na mesma oficina, soma +10 no total só pelo que treinou: na prova (AT2, a mão e a oficina de começo, sem ferramenta), a obra de matéria Incomum passa de 14 a 32% de Incomum.

**Medido** (a conta exata; `python3 provas_oficio.py`, as metas Q1):

| Quem forja | A obra | O que se soma aos quatro dados | O que sai |
| --- | --- | --- | --- |
| um Iniciante sem nada (tudo em 50) | matéria Comum | +49 | Comum 84% · perde 16% |
| o recém-nascido do berço da forja (Iniciante, forja de vila, receita, fogo e bigorna, martelo e tenaz Comuns) | matéria Comum | +62 | Comum 98% |
| o mesmo | matéria Incomum | +82 | Incomum 66% · Comum 34% (antes, Incomum 28%) |
| o mesmo | matéria Rara | +96 | Incomum 84% · Rara 10% · Comum 6% |
| o Ferord do Dia 310 | matéria Incomum | +85 | Incomum 71% · Comum 26% · Rara 4% (antes, 34% de Incomum) |
| o Treinado de build, equipado | matéria Incomum | +108 | Incomum 71% · Rara 27% |
| o mesmo | matéria Rara | +128 | Rara 81% |
| o Mestre do mundo | núcleo Épico | +152 | Épica 27% · Rara 71% |
| o Mestre de build | núcleo Épico | +174 | Épica 85% |
| o Mestre tardio, ferramentas Épicas | núcleo Único | +214 | Única 43% |
| o Lendário de build, ferramentas Únicas | núcleo Lendário | +263 | Lendária 13% |
| o melhor possível (tudo em 100, ferramentas Lendárias) | núcleo Lendário | +292 | Lendária 81% |

A escada em dias (o robô com a matéria, o núcleo e as ferramentas do degrau, e os atributos de quem o contrato põe nele): Rara no Dia 17, Épica no Dia 51, Única no Dia 154, a primeira obra Lendária no Dia 356: as janelas de antes ficam.
Quem só tem a bancada (os atributos do berço, os do nível e os do uso) faz a Rara perto do Dia 20 e a Épica perto do Dia 66; a Única, só parte das vidas. É aí que a build e o treino contam.

## B. As linhas velhas a trocar (REGRAS.md, na numeração do ramo de partida, `fd37914`)

**18**, a última frase ("Os pontos de subida não entram na Afinidade da Lei do Valor...") → "Os pontos de subida contam na forja e no couro como os do nascimento (7.3)."

**604 a 606, e a tabela da obra (608 a 615)** (o título da 7.3, a linha do TOTAL e a coluna "A obra soma") → o texto A até "o que mais soma". A tabela da obra fica assim:

| A obra (o que entra) | Blocos de bancada | A MATÉRIA soma | O teto |
| --- | --- | --- | --- |
| matéria Comum | 1 | 0 | Incomum (sem a mão de Treinado: Comum) |
| matéria Incomum | 3 | +20 | Rara (sem a mão de Treinado: Incomum) |
| matéria Rara | 9 | +40 | Rara |
| matéria Rara e núcleo Épico | 27 | +60 | Épica (com a ferramenta Lendária: Única) |
| matéria Rara e núcleo Único | 81 | +80 | Única (com a ferramenta Lendária: Lendária) |
| matéria Rara e núcleo Lendário | 243 | +100 | Lendária |

**617** (as CDs) → "**Comum 80 · Incomum 120 · Rara 160 · Épica 204 · Única 260 · Lendária 324**. **Abaixo de 80, a matéria se perde**, e o núcleo junto." As linhas 618 a 624 (o teto, a porta, o alcance, o tempo, a mão, o núcleo, o encanto) ficam.
Em **624**, "2d20 + maestria + Afinidade ÷ 10 + a bancada + o preparo" segue certo para o encanto, a alquimia e a gravação; no **ajuste**, o atributo é a média dos dois da TÉCNICA do ofício (a linha 761, abaixo).

**626 a 635** (a tabela "Medido") → a tabela "Medido" do texto A.

**639 a 654** (as duas tabelas da faixa) → as duas do texto A.

**656** (no teto) → "... faltou 26 ou mais dá 0; de 14 a 25, 1; 13 ou menos, 2; e passar da CD trancada dá 2."

**657** → "Os efeitos da obra = os da faixa + 1 por cada 20 dos dados (**2 no do acaso**) + o quase + a fagulha **− 1, se UM dado abriu em 1**, até o TETO DE EFEITOS ..." (os tetos ficam).

**663** (o exemplo do remate) → "a peça sai Incomum; faltaram 2 para a Rara (160): no fio, 4 da faixa, 1 dos 20 = 5: 4 efeitos por escolher (o teto da Incomum: 4), e 1 cheio".

**665 a 680** (a faixa, medida) → "**A faixa, medida** (a conta exata dos quatro dados; `python3 provas_oficio.py faixa`). Ferord com o jogo de forja Incomum e afinado: os quatro dados **+68 na matéria Comum, +88 na Incomum** (a obra da tenaz). % por obra; cheios por 100 obras.

| Ferord, matéria Comum (teto Incomum) | chance | 0 efeito | 1 | 2 | 3 | 4 | 5+ | cheios |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Comum | 72,4% | 16,0 | 22,5 | 34,0 | · | · | · | 28,4 |
| Incomum (no teto) | 27,3% | 12,8 | 6,0 | 4,7 | 1,8 | 1,0 | 1,0 | 0,9 |

| Ferord, a tenaz: matéria Incomum (teto Rara) | chance | 0 efeito | 1 | 2 | 3 | 4 | 5+ | cheios |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Comum | 18,7% | 1,1 | 2,5 | 15,1 | · | · | · | 14,7 |
| Incomum | 76,6% | 41,2 | 20,2 | 6,6 | 4,1 | 4,5 | · | 2,2 |
| Rara (no teto) | 4,6% | 0,1 | 1,9 | 1,0 | 0,5 | 0,9 | 0,3 | 0,6 |

- Na matéria Comum: 1,20 efeito por obra, obra com efeito 71%. Na tenaz: 1,07 efeito por obra, obra com efeito 58%; a Incomum de 3 ou 4 efeitos em 8,6% das obras. A Incomum típica segue saindo sem efeito (41 das 77).
- Os outros (efeitos por obra · obra com efeito): um Iniciante sem nada (+49, a porta) 0,65 · 42%; um Mestre com matéria Rara (+120) 1,32 · 56%; o Mestre do mundo com núcleo Épico (+152) 1,42 · 70%; o Lendário de build com núcleo Lendário (+268) 1,54 · 70%. Abaixo da mão: o Mestre com matéria Comum tira 0,94 vez os efeitos da obra de núcleo dele; o Lendário, 1,35 vez.
- O motor é conferido contra a mesma regra escrita à parte, de outro jeito, no banco (B2), com e sem as escolhas e as ferramentas."

**709 a 718** (a 7.6, a forja e o couro) → a 7.6 do texto A. (A tabela do encanto, 720 em diante, fica.) Um 20, em pelo menos um dos quatro dados, sai em 19% das obras; dois em 1, em 1,4%; três em 1, em 1 a cada 2.000.

**761** (7.11, "com a mesma soma da forja") → "um teste de passar: 2d20 + a mão + **a média dos dois atributos da TÉCNICA do ofício ÷ 10** (na forja, a Força e a Agilidade; no couro, a Agilidade) + a bancada + o preparo + as ferramentas, contra **22 + 6 por categoria**". O resto fica.

**768 a 779** (Quanto se acerta) → o título passa a "Quanto se acerta no teste de passar (o encanto, a alquimia)"; a tabela serve a eles. A forja e o couro têm a tabela da 7.3.

**781 a 795** (7.13) → os números novos (30 a 50 vidas do robô, uma rodada de 300):

| A primeira peça | Meta (o dia) | Medido | A primeira obra fecha | Núcleos por vida | Com um núcleo só, nasce em |
| --- | --- | --- | --- | --- | --- |
| Rara | 15 a 30 | Dia 17 | Dia 17 | (1,2 leva de matéria) | |
| Épica | 45 a 80 | Dia 51 | Dia 51 | 1,4 | 72% das vidas |
| Única | 130 a 200 | Dia 154 | Dia 131 | 2,8 | 32% |
| Lendária | 300 a 450 (a primeira OBRA fecha), e a peça em pelo menos 1 e menos da metade das vidas | Dia 356; a peça nasceu em 10 de 30 | Dia 356 | 2,4 | 20% (a conta exata: 12,5%) |

O robô leva, em cada degrau, a matéria, o núcleo, as ferramentas **e os atributos** do ferreiro daquele degrau (o recém-nascido, o Treinado, o Mestre, o Mestre tardio, o Lendário de build). O mesmo robô **só com a bancada** (os atributos do
berço, os do nível e os do uso): a Rara no Dia 20, a Épica do Dia 66 ao 74, a Única em 7 a 9 de 20 a 30 vidas até o Dia 450.
As três linhas de baixo (793 a 795): "o melhor ferreiro possível (tudo em 100) acerta a Lendária | 60 a 85% | 81,2%" · "o recém-nascido do berço da forja faz a Comum | 95% ou mais | 98,5%" · "o mesmo acerta a Rara | 6 a 15% | 9,5%".

**801 a 805** (a Lendária é difícil de propósito) → "**A Lendária segue difícil, e agora é o caminho que a faz.** Uma tentativa são 243 blocos (cerca de 70 dias) e um núcleo Lendário, e o dado rola uma vez, no fim. O Lendário de build comum acerta 1 em 8;
o melhor possível, com TUDO em 100 e as ferramentas Lendárias, 4 em 5: é a meta de quem sobe a vida inteira na forja, não o ponto de partida. Falhou, sai Única (o total que não chega à Lendária quase sempre passa da Única)."
O que muda da decisão antiga ("eu quero que seja difícil mesmo", a etapa 2): a chance do topo do topo sobe de 1 em 4 para 4 em 5, porque a decisão nova manda contar tudo o que ele sobe; a de quem não chegou lá segue baixa.

**818** → "**Rara:** a matéria não se perde se o total ficou a **8** ou menos abaixo de **80** ...; não vale contra os **três 1**." · **819** → "**Épica:** ... nem nos **três 1**." · **820** → "**Única:** o **QUASE**: +1 efeito quando faltaram **9** ou menos ..."

**827 a 837** (a tabela dos efeitos de ferramenta), só as linhas que mudam:

| Efeito | O que faz | Vale |
| --- | --- | --- |
| AFINADA | +1 no total do ofício, uma vez por obra (como antes) | +1,8 ponto na chance da Incomum da tenaz; nos efeitos, quase nada |
| FAGULHA | **o dado do PROCESSO ou da TÉCNICA** que abre em 19 dá +1 efeito, como o 20 (não rola de novo) | +0,09 |
| PRUMO | o que falta para a CD de cima conta **1, 3, 5, 7 ou 9** a menos (com prumo 1 a 5), só para os efeitos (no teto, até 2) | +0,08 · +0,25 · +0,41 · +0,57 · +0,73 |
| LASTRO | como antes | +0,33 |
| TÊMPERA | como antes | +0,31 · +0,47 · +0,55 |
| MOLDE DE MESTRE | como antes | +0,58 |

**845** (a tenaz de Ferord) → "a obra de matéria Incomum, os quatro dados + 88: Incomum em 77% (com efeito em 35% das obras), Comum em 19% (quase sempre com 1 ou 2 efeitos fracos), Rara em 4,6% (quase sempre com efeito)." O resto fica.

**849** (7.15): "a régua pelo que faltou para a CD de cima, cada 20 (**dois no do acaso**), **menos um se um dado abriu em 1**, o quase, a fagulha". O resto fica.

**909**: "de 40 a 60% do valor" → "de um terço a 53,3% do valor". **921 a 925**, a coluna das peças: **33,3% · 38,3% · 43,3% · 48,3% · 53,3%**. **941**: "40% do valor ... até 60%" → "**um terço do valor** ... até 53,3%".
**946**: "por 33%, 27%, 21% e 17% do valor". **952 a 955** (a espada Rara): **360 · 252 · 36 · 60**. **986**: "de um terço a 53,3% (a espada Rara: 360 a um Leigo, 576 a um Lendário em comércio; 360, 252, 36 e 60 ...)". **995**: "360, 252 e 36".
**1006** → "**Com a loja pagando um terço pelas peças** (eram 40%, a decisão do jogador que fechava esta conta; a forja de quatro partes a reabriu, e a loja cedeu), o ferreiro de começo rende cerca de 3,8 nos 5 primeiros dias e 1,5 depois;
com uma tenaz Incomum de poupa-ferro, 4,5 e 2,8. (Com 40%, a tenaz dava 8,3 nos 5 primeiros dias: a mina.) Quem já é **Treinado** enche a loja de Incomuns numa semana e a farta: 25 por dia nos 5 primeiros dias, quase nada depois; o Mestre, 42. É um ganho por loja, não um salário."
**1235** e **2556**: "40%" → "um terço". **2162**: "40% do valor" → "um terço do valor". **1240**: "1.274 (432, 345, 276 e 221...)" → "1.062 (360, 288, 230 e 184...)"; o resto da linha (1.866, 1.756, a quarta recusada, sobram 136) foi medido com 40%: cortar ou medir de novo.
**1294** e **3102**: "60% pelas peças" → "53,3% pelas peças". **3011**: o regateio segue parando em 60% pelas peças.

**1292**: "o melhor ferreiro possível segue acertando 1 vez em 4" → "o melhor ferreiro possível já tem o preparo cheio: o dom não muda a chance dele". **1302**: "(um Treinado com Dom +1 se mostra em **2,2%** das obras pela categoria e em **5,0%** pela faixa; com Grande Dom, **4,4%** e **10,1%**)" e
"em mais **4,9%** das obras com Dom +1, e **9,6%** com Grande Dom".

**3058** → "- **A Lei do Valor vê a subida** (o Dia 310): os pontos de subida moram à parte (`marca.postos`), e a forja e o couro leem o atributo inteiro (7.3; o banco, NV5 e NV6)."

**3180 a 3185** (a tabela das portas), somar à frente de cada linha: **Inteligência**: "a obra: a MATÉRIA" · **Sabedoria**: "a obra: o PROCESSO" · **Sorte**: "a obra: o ACASO (em dobro)". **3187** (Fora das portas) → tirar "a Lei do Valor" e escrever: "o Carisma, a Astúcia e a Empatia não entram na obra."

**3209** (o bloco de bancada), linha nova logo abaixo: "| a obra da forja ou do couro que fecha | por parte, 1 no MENOR dos dois atributos dela (o acaso, a Sorte; a paciência, a Vontade) |". **3220** (a Sorte só sobe assim) → "a Sorte sobe assim, pela obra que fecha no acaso, pela missão e pelo cânone".
**3223** → "... a ficha mostra o atributo inteiro, e a Lei do Valor também o lê inteiro (7.3)." **3225** (o ritmo) → "O ritmo (AT4): o ferreiro de 4 blocos de bancada por dia, que fecha uma obra por dia, um ano, leva a Percepção de 45 a 63, a Força de 68 a 73 e o Vigor de 57 a 67; e, pela obra que fecha, a Agilidade, a Inteligência e a Sabedoria sobem de 4 a 5, e a Sorte, 7." **3231**: tirar "a Afinidade da lei" e pôr "a obra de hoje, parte por parte".

**3546 e 3547** → "... **os quatro dados do dado do mundo** (o acaso, sem capricho), os dados especiais (três 1 perdem; dois 1, uma abaixo; um 1, um efeito a menos; dois 20, a obra-prima), e a faixa ...". **3548**: "`SEM_FERREIRO` = 4" → "`SEM_FERREIRO` = **40** (a soma de quem não é do ofício)".
**3560** → "o mestre da capital leva o núcleo Épico ao Épico em **27% de 2.000 obras** (a meta do Mestre do mundo: 25 a 45%; sem a oficina, 3%)". **3590**: "agora, 36,5%" → "agora, 27%". **3591**: "(120 obras: nenhuma perdida e 113 com efeito)".

**3774**: tirar "a forja (as CDs ficam: a forja fica mais fácil para quem tem Afinidade alta)" da lista do que o peso novo muda. **3775**: tirar "Na forja, os d4 são os da Afinidade da lei." e "a forja" da lista das chances com d4.
**3778** (A obra) → "**A obra** (a forja e o couro) tem conta própria (`tabelas_oficio.bonus_parte`, 7.3): o mesmo 5 + (atributo − 50) ÷ 5, sem dado do atributo, com a chave ligada ou desligada. **O teste de passar da bancada** (o encanto, a alquimia, a gravação, a runa, o ajuste) fica no ÷ 10
(`tabelas_oficio.bonus_teste`), sem dado do atributo: a conta da mesa e o dado são a mesma, com a chave ligada ou desligada (o banco, Q5). `PESO_NA_OBRA`, `bonus_obra` e `dados_obra` saíram." **3780**: tirar "além da obra e da luta" → "além da luta". **3782**: `VALOR_CD_PESO` e `TESTE_CD_PESO` saíram do motor: tirar a frase da obra.

## C. As linhas do GUIA (`GUIA_MUNDO.md`)

**71** → "- Doze em quatro grupos; os seis novos não entram na luta. Na **forja e no couro**, nove dos doze contam (só o Carisma, a Astúcia e a Empatia ficam de fora): a seção A FORJA DE QUATRO PARTES. O resto, pelas portas do 32.3 (a receita, o estudo, a loja, a barganha, o achado...)."

**79**: tirar o fim ("Quando ligar, a obra tem a chave dela (`tabelas.PESO_NA_OBRA`)") e "a obra (a Lendária 1 em 5) e". A obra tem régua própria, que a chave não mexe. **80**: tirar ", a escada da obra".

**87**: "O rival e o ferreiro do mundo forjam pela mesma Lei do Valor" → "... pelos mesmos quatro dados".

**112** (o reforço): nada muda na regra; "a MESMA soma da Lei do Valor" agora são as quatro partes, e as escolhas (`quarto=`, `capricho=`) valem nele.

**Seção nova:**

## A FORJA DE QUATRO PARTES (o jogador, Dia 310: "até a Sorte que eu upava contava"; REGRAS 7.3 e 7.6)
- Quatro dados, um por parte: **MATÉRIA** (Percepção, Inteligência, a matéria, o núcleo, a receita) · **PROCESSO** (Vigor, Sabedoria, a oficina, o fogo; com núcleo, a Afinidade no lugar do Vigor) · **TÉCNICA** (Força, Agilidade, o martelo e a tenaz, a bigorna) · **ACASO** (a Sorte em dobro, o ajudante) ou **PACIÊNCIA** (a Vontade em dobro).
- **Antes de abrir a obra, o Mestre roda `oficio.py pede PEÇA CAT` e leva à mesa a chance, o que mais paga e as escolhas.** As duas perguntas são do jogador: o **quarto dado** (`quarto=acaso|paciencia`) e o **capricho** (`capricho=PARTE`). Cada uma custa metade a mais dos blocos. Sem resposta, vale o acaso, sem capricho.
- **O remate se narra pelas quatro linhas:** a palavra de cada parte (falhou feio, fraca, firme, boa, brilhou) é a cena. A matéria que brilhou é o metal que cantou; o processo que falhou feio é o fogo que passou do ponto; o acaso que brilhou é o golpe que ninguém ensinou.
- Um 1 tira um efeito; dois 1 derrubam uma categoria; três 1 perdem tudo. Dois 20: obra-prima.
- A loja paga **um terço** pelas peças (eram 40%), mais 5 pontos por grau de comércio.

## D. A linha do MUDANCAS.md

## Etapa do Dia 310 (fora do jogo): a forja de quatro partes
- **Por quê:** o jogador ("a forja ficou difícil pra caramba"; "nos outros saves até a Sorte que eu upava contava": a matéria, a técnica, o acaso e um quarto que ele não lembrava, o PROCESSO).
- **A obra da forja e do couro rola quatro dados**, um por parte, e nove dos doze atributos contam, venham do berço, do nível ou do uso (a Lei do Valor não via a subida: agora vê). `teste.rola_partes`, `oficio.partes_da_obra`, `tabelas_oficio.PARTES`. As CDs: 80 · 120 · 160 · 204 · 260 · 324.
- **As escolhas de quem forja:** o quarto dado (o acaso ou a paciência) e o capricho numa parte; cada uma, metade a mais dos blocos. **A mesa** mostra as quatro partes, o que mais paga e a chance de cada escolha.
- **Os dados especiais, em quatro dados:** um 1 tira um efeito (antes, uma categoria); dois 1, uma categoria; três 1, a matéria; o 20 do acaso vale dois efeitos.
- **O que muda na chance:** o recém-nascido da forja tira a Incomum em 66% (eram 28%); Ferord, 71% (eram 34%); o Mestre do mundo, a Épica em 27%; o melhor possível, com tudo em 100, a Lendária em 81% (era 1 em 4, com só a Afinidade).
- **A loja paga um terço pelas peças** (eram 40%): com a forja nova, os 40% viravam mina (8,3 de prata por dia para o ferreiro de começo com a tenaz Incomum); com um terço, a conta volta ao que era quando o jogador decidiu os 40%.
- **O ajuste** usa a média dos dois atributos da técnica do ofício (era a Afinidade); **o encanto e a alquimia** seguem, com o dado igual à conta da mesa. O rival e o ferreiro do mundo forjam pelos mesmos quatro dados.
- **Saíram:** `tabelas.PESO_NA_OBRA`, `bonus_obra`, `dados_obra`, `nivel.afinidade_lei`, `VALOR_CD_PESO`, `TESTE_CD_PESO`.
- **As provas:** o `provas_oficio.py` ganhou a Q1 a Q7 (as metas, cada atributo, a conta da mesa, as escolhas, o peso, o uso, o povo) e a escada de quem só tem a bancada; a B2 confere o motor contra a regra escrita à parte; a NV6 e a AT2 viraram ao contrário ("a lei vê tudo o que ele sobe").
