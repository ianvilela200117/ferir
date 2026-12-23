# A REGRA DO PESO NOVO FORA DA LUTA (Dia 310, parte PESO)

O texto para o `REGRAS.md`, o `GUIA_MUNDO.md` e o `MUDANCAS.md`. Quem junta as partes cola daqui. Os números são os do motor (`tabelas.PESO_NOVO = True`) e as chances são contas exatas (2d20 que explode no 20, mais os dados do atributo).

---

## 1. O capítulo (entra no lugar do 37.1 inteiro: `REGRAS.md` 3774 a 3782)

37.1 **O peso dos atributos** (o jogador, turno 41: "um mix de A e C", "em tudo"; turno 50: o dado é o d6; Dia 310: ligado fora da luta). Fora da luta e fora da obra, o atributo entra no teste de dois jeitos ao mesmo tempo:

- **o bônus**: 5 + (atributo − 50) ÷ 5, para baixo (`tabelas.bonus`);
- **os dados**: 1d6 a cada 10 acima de 40 (`tabelas.dados_atr`), e **meio dado, 1d3**, para quem está no 5 do meio (45 a 49, 55 a 59, 65 a 69...: `tabelas.meio_dado`). O meio dado é o que alisa a escada: sem ele, o ponto que leva de 49 a 50 valia 20 em cem de uma vez.

| Atributo | O que põe no teste | A média |
| --- | --- | --- |
| 40 | +3 | 3 |
| 45 | 1d3 + 4 | 6 |
| 50 | 1d6 + 5 | 8,5 |
| 55 | 1d6 + 1d3 + 6 | 11,5 |
| 60 | 2d6 + 7 | 14 |
| 65 | 2d6 + 1d3 + 8 | 17 |
| 70 | 3d6 + 9 | 19,5 |
| 75 | 3d6 + 1d3 + 10 | 22,5 |
| 80 | 4d6 + 11 | 25 |
| 90 | 5d6 + 13 | 30,5 |
| 100 | 6d6 + 15 | 36 |

**As dificuldades fixas subiram 3** (`tabelas.cd`), a média do 1d6 de quem tem 50: o mediano fica onde estava, quem tem 40 perde, e quem tem 70 ganha muito.

| O teste (o número de antes → o de hoje) | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- |
| fácil (20 → 23: o rastro, a coleta Comum, achar o Comum, escapar da armadilha Comum) | 74 → 57% | 77 → 79% | 80 → 92% | 83 → 99% | 86 → 100% |
| comum (24 → 27: o exame da classe, o fio, a frente) | 57 → 40% | 62 → 64% | 66 → 83% | 70 → 94% | 74 → 99% |
| difícil (28 → 31: o sono que derruba, a poção a mais) | 40 → 26% | 44 → 46% | 48 → 69% | 52 → 86% | 57 → 96% |
| duro (34 → 37) | 20 → 12% | 23 → 25% | 26 → 44% | 29 → 67% | 32 → 85% |
| quase impossível (40 → 43) | 9 → 5% | 10 → 11% | 12 → 23% | 13 → 43% | 15 → 65% |

**Quem não rola leva metade** (`tabelas.passivo`). O bicho de quem se foge, quem ouve o pedido, o vigia, o dragão: o atributo deles está no número contra, e não no dado. O número leva metade do que o peso novo lhes daria a mais: 40: 3 · 50: 6 · 60: 10 · 70: 13 · 75: 14 · 80: 16 · 90: 19 · 100: 23. Assim a mesma força não conta duas vezes.

**A luta não muda**: o golpe, o acerto, a Defesa, o fôlego, a Mana, a Firmeza, a coragem e a iniciativa seguem no atributo ÷ 10 (`PESO_NA_LUTA` e `D4_NA_LUTA` desligados). **A obra** (a forja, o couro, o encanto, a alquimia) tem a conta dela.

**Os seis novos** (32.3) somam por cima o dobro de antes: (atributo − 50) ÷ 5, de −4 a +10.

**O rito e a praga** contam meio atributo (a Conjuração é metade do bônus), e por isso rolam **metade dos dados** (`tabelas.dados_meia`: 50, 1d3 · 60, 1d6 · 80, 2d6). O rito de quebrar vai contra 33 + a força (era 28 sem dado).

**A mesa diz o dado.** A conta que se lê antes de rolar (a caça, a coleta, a fuga, a fala, a estrada) traz os dados e o bônus ("2d20 + 3d6 + 9 contra 32"), com as mesmas parcelas de quem rola; a linha do teste traz o que caiu ("2d6+1d3 (4+2+3)"); a chance mostrada (a fala, a manha) é a exata, com os dados dentro.
**A mesa e o dado são uma conta só** (a revisão da etapa): o que a mesa mostra somado é o que o dado soma, e por lei do código: na manha, a chance mostrada e o teste rolado leem a mesma função (`manha._a_mais`: o grau, o nó da árvore, o povo, a única, o pé de gato),
e o grupo anda no passo de quem ROLA pior. Antes, o nó "+2 de manha" entrava na chance da mesa e não no dado (90% mostrados, 85% rolados), e o pé de gato, no dado sem ir à mesa. Na fuga do bicho, o número contra da mesa já traz a sola virada que o dado tira;
no rastro, a conta do `caca.py ver` já traz o remate da caça do dia. A prova: A MESA E O DADO SOMAM O MESMO (`provas_manha.py`), que compara, teste a teste, a chance da mesa com o que o dado escreveu no turno.

**O número do Mestre** no teste solto (`teste.py ... contra=N`): **23** o fácil, **27** o comum, **31** o difícil, **37** o duro, **43** o quase impossível (a tabela de cima diz o que cada um pede).

### O que +10 num atributo muda, fora da luta

"Um dado e mais 2" é +1d6 e +2 no bônus: **5,5 em média no teste**. Num teste difícil (31), de 50 para 60 são mais 23 em cem; de 60 para 70, mais 17; de 70 para 80, mais 10.

| Atributo | Onde entra | O que +10 dá |
| --- | --- | --- |
| **Força** | a coleta de minério e de madeira; arrombar; o jeito duro de ameaça na fala | um dado e mais 2 |
| **Agilidade** | fugir do bicho e na estrada; andar escondido; a gazua e desarmar; escapar do fosso e da pedra | um dado e mais 2 (no bicho de quem se foge, e em quem embosca: +3 a +4 no número contra) |
| **Vigor** | aguentar a poção a mais; o gás da masmorra; o exame de classe que o pede | um dado e mais 2 |
| **Percepção** | o rastro e o sangue; a coleta da erva; achar, escutar, notar a emboscada; investigar a frente e o fio | um dado e mais 2 (no vigia e no dragão: +3 a +4 no número contra) |
| **Vontade** | a fala; não cair de sono; o rito de quebrar a maldição | um dado e mais 2 (no rito, metade: +1 e meio dado); em quem ouve o pedido, +1 a +2 no número contra; em quem recebe a praga, +1 a +2 |
| **Afinidade** | a praga e a Conjuração do pacto fora da luta; o exame que a pede; a obra (a conta dela) | na praga, +1 e meio dado |
| **Inteligência** | investigar, a Conjuração do arcano fora da luta, a leva da alquimia | +2 por cima; o resto do 32.3 (a receita, o estudo) não muda |
| **Sabedoria** | a Conjuração da fé e do verde fora da luta, o dado da cura, tratar a ferida | +2 por cima (na ferida, um dia de repouso a menos); a estrada não muda |
| **Carisma** | a corte e o exame que o pede; o jeito manso da fala | na corte e no exame, um dado e mais 2; na fala, +2 por cima; vender não muda |
| **Astúcia** | a barganha; fugir na estrada | +2 por cima; comprar não muda |
| **Empatia** | aprender com um mestre; ler o querer | não muda (as portas do 32.3 são por cento) |
| **Sorte** | o achado; o dom raro | não muda |

---

## 2. As linhas velhas do `REGRAS.md` a trocar

As linhas são as do arquivo no começo da etapa (o commit do contrato).

| Linha | O que está | O que fica |
| --- | --- | --- |
| 16 (1.1) | "O bônus de um atributo é o atributo ÷ 10." | "Fora da luta e da obra, o atributo põe no teste o bônus 5 + (atributo − 50) ÷ 5 e os dados (1d6 a cada 10 acima de 40; o 5 do meio, 1d3): 37.1. Na luta, vale o atributo ÷ 10; a obra tem a conta dela." |
| 331 (5.x, o sono) | "Vontade contra 28 a cada bloco" | "Vontade contra 31 a cada bloco" |
| 364 (5.8) | "2d20 + bônus do atributo + a pena do corpo, contra um número." | "2d20 + os dados e o bônus do atributo (37.1) + a pena do corpo, contra um número. O número do Mestre: 23 o fácil, 27 o comum, 31 o difícil, 37 o duro, 43 o quase impossível." |
| 1039 (9.3) | "2d20 + Percepção ÷ 10 + maestria de caça" | "2d20 + os dados e o bônus da Percepção + maestria de caça" |
| 1043 (9.3, "a base") | "20" | "23" |
| 1096 (9.x, fugir) | "Agilidade contra 20 + Agilidade ÷ 10 do bicho" | "Agilidade contra 16 + a Agilidade do bicho, que não rola (37.1): a ratazana 29, o lobo 30, o javali e o urso 22, a pantera 37" |
| 1121 e 1122 (9.12) | "2d20 + atributo ÷ 10 + maestria... contra 20 + 8 por categoria da matéria + 8 × o que falta dela"; "Com o veio cheio: Comum 20, Incomum 28, Rara 36." | "2d20 + os dados e o bônus do atributo + maestria de coleta, com a pena do corpo, contra o número da matéria + 8 × o que falta dela (1 − o que há ÷ teto). Com o veio cheio: **Comum 23, Incomum 32, Rara 52**, e mais 20 a cada categoria acima." + a tabela 3.1 daqui |
| 1219 (9.17, K3) | "o Treinado (maestria 4, atributo 90)... 35 a 60% ... 43,7%" | "o Treinado de Força 75 acerta o bloco de matéria Rara em 33 a 45% (35%), e o de 90 em 50 a 67% (67%)". Em K1 e K2, o robô coletor tem Agilidade 50 (com a de 78 que ele tinha, hoje foge do lobo em 94 de 100 e não se fere nunca: a meta das feridas não media mais nada) |
| 1532 (12.4, a poção fora da luta) | "Vigor contra 24 + 4 por dose a mais" | "Vigor contra 27 + 4 por dose a mais" (o 1406, a ordem `beber` na luta, não muda: 24 + 4, com o Vigor ÷ 10) |
| 1568 (o rito) | "2d20 + Conjuração da fé contra 28 + a força + 2 por passo"; "57% no passo 1, 48% no passo 2, 40% no 3" | "2d20 + metade dos dados da Vontade + Conjuração da fé contra 33 + a força + 2 por passo"; "69%, 61% e 53%" |
| 1622 (MG5) | "57% e 48%" | "69% e 61%" |
| 1602 (a praga) | "contra a Firmeza do alvo" | "2d20 + metade dos dados da Afinidade + a Conjuração do pacto, contra a Firmeza do alvo + 3 + metade do que o peso daria à Vontade dele" |
| 1928 (17.x, escondido) | "2d20 + Agilidade ÷ 10 + a manha...", "20 + a Percepção ÷ 10 do melhor vigia da sala" | "2d20 + os dados e o bônus da Agilidade + a manha...", "20 + a Percepção do melhor vigia da sala, que não rola (37.1)" |
| 1929 (a emboscada) | "2d20 + Percepção ÷ 10 + a manha contra 20 + a Agilidade ÷ 10 deles" | "2d20 + os dados e o bônus da Percepção + a manha contra 20 + a Agilidade deles, que não rola" |
| 1963, 1964, 1965 | "contra 20 + 6 por categoria" | "contra 23 + 6 por categoria" |
| 1969 (achar) | "2d20 + Percepção ÷ 10 + a manha contra 20 + 6 por categoria" | "2d20 + os dados e o bônus da Percepção + a manha contra 23 + 6 por categoria" |
| 1971 (desarmar) | "2d20 + Agilidade ÷ 10 + a manha contra 24 + 8 × (a categoria dela − a da gazua)" | "2d20 + os dados e o bônus da Agilidade + a manha, contra o número da diferença entre a categoria dela e a da gazua (18.2)" |
| 1983 (a porta) | "26 contra 22 da madeira" | "29 contra 25 da madeira" |
| 1986 (arrombar) | "2d20 + Força ÷ 10 contra 24 + 8 × (a categoria da porta − a da arma de impacto em uso...)" | "2d20 + os dados e o bônus da Força contra o número da diferença entre a categoria da porta e a da arma de impacto em uso (18.2; o ombro conta um degrau abaixo do Comum)" |
| 2093 (18.2) | "mais o atributo dividido por 10" | "mais os dados e o bônus do atributo (37.1)" |
| 2098 (escutar) | "22; ... 26; mais 6" | "25; ... 29; mais 6" |
| 2099 (achar) | "20 mais 6 por categoria" | "23 mais 6 por categoria" |
| 2100, 2102 (a gazua, arrombar) | "24 mais 8 vezes a diferença" | a tabela 3.2 daqui |
| 2111 a 2118 e 2122 (18.3 e 18.4, a tabela, o "como ler" e as chances) | as chances de antes | a tabela 3.2 daqui |
| 2179 (o furto) | "2d20 mais Agilidade dividida por 10...", "20 mais a Percepção da vítima dividida por 10" | "2d20 mais os dados e o bônus da Agilidade...", "20 mais a Percepção da vítima, que não rola (37.1)" (a regra segue desligada) |
| 2185 (MA8) | "66%, 32%, 12%; 36%" | "73%, 37%, 3%; 39%" |
| 2449 (a vigília) | "20 + Percepção ÷ 10 + 2"; "O jovem começa em 29; o adulto, em 30; o velho e o ancião, em 31." | "27 + a Percepção dele, que não rola (37.1), + 2"; os começos: a linha 3.4 daqui |
| 2535 (a estrada) | "2d20 + Agilidade ÷ 10 contra 20 + quantos são" | "2d20 + os dados e o bônus da Agilidade contra 23 + quantos são" |
| 2613 (investigar) | "2d20 + Percepção ÷ 10 + manha contra 22 + 2 por categoria" | "2d20 + os dados e o bônus da Percepção + manha contra 25 + 2 por categoria" |
| 2980 (30.2) | "2d20 + o bônus de Vontade...", "contra 22 + 6 por degrau + metade do bônus de Vontade de quem ouve" | "2d20 + os dados e o bônus da Vontade (no jeito duro de ameaça, da Força)...", "contra 25 + 6 por degrau + metade da Vontade de quem ouve, que não rola (37.1: 50 soma 3; 70, 6; 90, 9)" |
| 2989 a 2992 (30.3) | 22, 28, 34, 40 | 25, 31, 37, 43 |
| 3016 (30.x) | "contra 22 + 6 por degrau + metade da Vontade dele" | "contra 25 + 6 por degrau + metade da Vontade dele" |
| 3176 (32.3) | "(atributo − 50) ÷ 10, para baixo, de −2 a +5" | "(atributo − 50) ÷ 5, para baixo, de −4 a +10" |
| 3371, 3372, 3374 (o fio) | Percepção contra 24, 24, 22 | contra 27, 27, 25 |
| 3416 (a corte) | "Carisma contra 26" | "Carisma contra 29" |
| os exames de classe (33) | contra 24 e 26 | contra 27 e 29 (`tabelas_classes.EXAMES` guarda 24 e 26; o +3 entra no exame) |

---

## 3. As tabelas novas

### 3.1 A coleta (por bloco, com o veio cheio; a trava da mão segue: a Incomum pede Iniciante, a Rara pede Treinado)

| Quem | Comum (23) | Incomum (32) | Rara (52) |
| --- | --- | --- | --- |
| Leigo, atributo 50 | 79% (era 77) | a mão não deixa | a mão não deixa |
| Iniciante, 50 | 85% (83) | 50% (52) | a mão não deixa |
| Treinado, 50 | 90% (89) | 59% (62) | 6% (29) |
| Treinado, 60 | 98% (91) | 80% (66) | 12% (32) |
| Treinado, 70 | 100% (93) | 93% (70) | 25% (36) |
| **Treinado, 75** | 100% (93) | 97% (70) | **35%** (36) |
| Treinado, 80 | 100% (95) | 99% (74) | 45% (40) |
| **Treinado, 90** | 100% (96) | 100% (77) | **67%** (44) |
| Mestre, 75 | 100% (96) | 99% (77) | 43% (44) |
| Mestre, 90 | 100% (98) | 100% (83) | 74% (52) |

Como ler: a Comum e a Incomum são de quem tem a mão; a Rara é de quem tem a mão **e o corpo**. O coletor de atributo mediano quase não tira a Rara: contrata-se quem tem.

### 3.2 O ladino (o número pela DIFERENÇA de categoria: `tabelas_manha.GAZUA_PESO` e `ARROMBAR_PESO`)

| A diferença | A gazua e o desarmar | Arrombar |
| --- | --- | --- |
| a ferramenta uma acima | 22 | 19 |
| a mesma categoria | 30 | 27 |
| uma abaixo | 39 | 35 |
| duas abaixo | 61 | 52 |
| três abaixo (e assim por diante) | 83 (+22) | 69 (+17) |

A gazua (a conta exata; entre parênteses, a de antes):

| Quem | A gazua da mesma categoria | Uma acima | Duas acima | Três acima |
| --- | --- | --- | --- | --- |
| o Leigo de Agilidade 50 | 50% (62) | 19% (29) | 1% (10) | 0% (4) |
| o Leigo de 60 | 73% (66) | 37% (32) | 3% (12) | 0% (5) |
| o Leigo de 82 | 97% (74) | 79% (40) | 10% (15) | 1% (5) |
| o Iniciante de 70 | 93% (77) | 67% (44) | 6% (18) | 0% (6) |
| o Treinado de 80 | 99% (86) | 90% (57) | 17% (26) | 1% (9) |
| o Mestre de 90 | 100% (93) | 99% (70) | 39% (36) | 3% (13) |
| o Lendário de 100 | 100% (97) | 100% (80) | 68% (48) | 7% (20) |

Como ler: a mão boa abre a fechadura do par sem susto, e a de uma acima quase sempre; duas acima ainda tranca, menos para o Lendário. Continua sendo a gazua que decide.

Achar (23 + 6 por categoria): a Percepção 50 de Leigo acha a Comum em 79% (77), a Incomum em 55% (52), a Rara em 31% (29); o Treinado de 60, em 98% (91), 88% (74) e 69% (48).

Arrombar (com a arma da categoria da porta · uma abaixo · duas abaixo): Força 40, 40%, 15%, 2% · **50, 64%, 31%, 4%** (62, 29, 10) · 60, 83%, 53%, 7% · 70, 94%, 74%, 15% · 80, 99%, 90%, 30% · 90, 100%, 97%, 51%.

### 3.3 Fugir do bicho que viu o caçador

| Agilidade | a ratazana (29) | o lobo (30) | o javali e o urso (22) | a pantera (37) |
| --- | --- | --- | --- | --- |
| 40 | 32% (44) | 29% (44) | 62% (52) | 12% (36) |
| **50** | **55%** (48) | **50%** (48) | 82% (57) | 25% (40) |
| 60 | 77% (52) | 73% (52) | 94% (62) | 44% (44) |
| **70** | **91%** (57) | **89%** (57) | 99% (66) | 67% (48) |
| 80 | 98% (62) | 97% (62) | 100% (70) | 85% (52) |

Como ler: do bicho ligeiro foge quem é ligeiro; do pesado, foge quase todo mundo que não é lento; da pantera, quase ninguém.

### 3.4 A vigília do dragão que dorme

27 + a Percepção dele + 2, e mais 2 a cada punhado: o filhote começa em 42; o jovem, em 43; o adulto, em 47; o velho e o ancião, em 48 (antes: 29, 29, 30 e 31). O ladrão Treinado de Agilidade 80 tira o primeiro punhado do jovem em 4 de 5; o Treinado de 50, em 1 de 5: quem não é ligeiro não rouba dragão.

Na masmorra, o vigia e quem embosca também não rolam (20 + `passivo`, sem o +3 das dificuldades fixas). Na média do bestiário das criaturas, o Leigo que anda escondido de quem está à toa passa: Agilidade 40, 34% (era 50); **50, 53% (54)**; 60, 73% (58); 70, 88% (63). Notar a emboscada: Percepção 50, 46% (52); 70, 81% (60).

### 3.5 A fala (o jeito firme, sem mão nem opinião)

| Quem pede × quem ouve (a Vontade) | pequeno | médio | grande | absurdo |
| --- | --- | --- | --- | --- |
| 50 × 50 | 59% (62) | 34% (36) | 17% (18) | 7% (7) |
| 70 × 50 | 93% (70) | 78% (44) | 55% (23) | 32% (10) |
| 70 × 70 | 86% (66) | 67% (40) | 43% (20) | 22% (9) |
| 50 × 70 | 46% (57) | 25% (32) | 11% (15) | 5% (7) |

---

## 4. As linhas do `GUIA_MUNDO.md`

**No lugar das linhas 79 e 80** (O PESO E A BUILD, os dois primeiros itens):

- **O peso (Dia 310: ligado fora da luta; REGRAS 37.1).** O atributo põe no teste 5 + (atributo − 50) ÷ 5 **e os dados**: 1d6 a cada 10 acima de 40, e 1d3 no 5 do meio (45, 55, 65...). 50 rola 2d20 + 1d6 + 5; 70, 2d20 + 3d6 + 9. O script rola e escreve; o Mestre só escolhe o número do teste solto: **23** fácil · **27** comum · **31** difícil · **37** duro · **43** quase impossível (o 50 passa em 4 de 5 · 2 de 3 · quase metade · 1 de 4 · 1 de 9; o 70, sempre · 9 de 10 · 6 de 7 · 2 de 3 · 2 de 5). Na luta segue o atributo ÷ 10; a obra tem a conta dela.
- **Na cena, o atributo aparece:** quem tem 70 faz bem o que o mediano faz às vezes, e quem tem 40 falha no que os outros acham fácil. A narração diz isso (o passo que não faz barulho, a mão que acha o veio), e o conselho ao jogador também: mandar quem tem o atributo.

**Na linha 71** (OS DOZE ATRIBUTOS, o primeiro item), depois de "entram pelas portas do 32.3": "e somam por cima (atributo − 50) ÷ 5".

---

## 5. A linha do `MUDANCAS.md`

- **O peso novo ligado fora da luta (`tabelas.PESO_NOVO = True`).** O bônus do atributo é 5 + (atributo − 50) ÷ 5 e cada 10 acima de 40 põe 1d6 no teste, com 1d3 no 5 do meio para a escada não dar salto. As dificuldades fixas sobem 3 (quem tem 50 fica a até 5 pontos de antes; quem tem 40 perde; quem tem 70 ganha de 20 a 44 pontos de quem tem 50); quem não rola leva metade; a coleta, a gazua, o arrombar, a fuga, a vigília do dragão e o rito de quebrar têm número medido um por um. A mesa diz os dados antes e depois de rolar. Provas novas: AT11, AT12 e AT13 (`provas_atributos.py`) e A FUGA COM O PESO NOVO (`provas_caca.py`); metas refeitas: K3, MA8 e a tabela do ladino, MG5 (a conta), B9, DR/MI4 (o número da vigília). A luta e a obra não mudam aqui.

---

## 6. Onde a etapa se afastou do contrato, e por quê

- **O 70 ganha mais do que o contrato pedia.** O contrato dizia "12 a 25 pontos em relação a quem tem 50". Com a regra do jogador (o bônus dobrado e o d6), entre o 50 e o 70 são 11 pontos no dado, e isso vale 20 em cem no teste fácil e até 44 no difícil. O teto de 25 só caberia trocando a regra. A prova mede o piso (12) e mostra o resto.
- **O Treinado de 90 tira a Rara em 67%** (o contrato: 50 a 65%). Com o 75 em 33 a 45%, a escada do jogador leva o 90 a isto; um número só não cabe nas duas faixas.
- **A gazua de quem tem 50** caiu (62 → 50% no par, 29 → 19% uma acima), porque a meta MA8 é do Leigo de 60 (55 a 75 e 20 a 40) e do Mestre duas acima (até 40%), e a escada nova separa mais.
- **Fugir do bicho pesado ficou mais fácil** para o 50 (o javali e o urso, 57 → 82%): a base é a mesma para todos, e o contrato fixou a ratazana e o lobo.
- **O meio dado (1d3)** não estava no contrato; ele pedia "alisar se der". Deu.
- **Roubar do dragão que dorme** ficou mais duro para quem não é ligeiro: a base 27 é a que segura o ladrão de Agilidade 80 (com 20, ele vivia disso).
