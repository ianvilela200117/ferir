# DESENHO DA FASE 5b — o grau 5 da magia e a régua dos 24 (Motor 10)

Este é o desenho próprio que o contrato pede antes de construir a 5b (`projeto/etapa_efeitos/DESENHO.md`, seção 11, FASE 5, item 5b; a meta MU6 da seção 10).
O método é o dos cinco rascunhos (D1 a D5): **medir no motor, depois decidir.** Nada disto está no motor. Os números são de partida; quem decide é o banco (seção 7).

- **Os pontos** são os do contrato: "+6,2" quer dizer que quem tem o feitiço vence 56,2% do duelo de iguais (nível 50, tudo Raro: cajado ou símbolo, couro ou malha, amuleto; mão Mestre na tradição, a do nível 50).
  O duelo espelhado é o `provas._pontos` (com contra sem, os dois sentidos); o cenário desigual é o `provas._delta` (com − sem, contra o mesmo lado, com os mesmos dados). 4.000 lutas por linha (±1,1), salvo onde diz.
- **As marcas:** (m) medido; (c) conta; (d) desenho, sem vitória a medir.
- **As medidas** rodaram no motor de hoje (o commit `fe9bc73`), com as mudanças postas por cima, em monkeypatch, só na medida. Os scripts e as saídas estão no rascunho da sessão
  (`/tmp/claude-0/-home-user-ferir/61eca6e7-b42a-5d47-8b22-754967c92aea/scratchpad/magia5/`: `mede.py` a régua, `variantes.py` as subidas e os consertos do robô, `grau5.py` o protótipo do grau 5, `metas_m.py` as metas M de hoje, `m2.py` a M2).
- Todo nome novo é provisório: antes da mesa, passa pela checagem das três letras contra o cânone.

---

## 1. O pedido, e onde cada parte é atendida

| O contrato pede (5b) | Onde |
| --- | --- |
| os 24 feitiços na régua de faixas, por grau | 2 (a medida de hoje), 3 (a régua nova) |
| os fracos sobem | 3.2 |
| o quinto degrau é apelão, de 20 a 40 | 4 |
| com preço de verdade (muita Mana, um núcleo ou anos de vida) | 4.4 |
| o calejo por família | 4.6 |
| o que hoje "sobe um grau" (o Modo Rubro, a Jura do Sangue no Feitiço) só chega a ele se este desenho deixar | 4.7 |
| o que não muda: a Lei do Valor, "o item decide" (decisão 29), a luta de quem não usa magia | 5 |
| as metas, os arquivos, o tamanho, o evento de entrada, as perguntas | 6 a 9 |

---

## 2. A medida de hoje

### 2.1 O que se mede, e por que assim
Um feitiço se mede como um efeito: **o que ele soma ao lançador do banco, no cenário dele** (o D1 mediu a Perfura contra a armadura uma acima, e a Chama no mago contra mago).

- **O lançador do banco** é o de cada tradição no `provas.py`: o mago de cajado, couro e amuleto (a M1); o clérigo de maça, escudo, malha e símbolo (a M12); o druida de cajado (a M13); a bruxa de talismã e adaga (a M13 e a M14).
- **A ARMA de quem lança fica fora da régua.** O ataque de grau 1 da tradição (a seta, o espinho, a sangria; no clérigo, a maça) é o que a espada é para o guerreiro: o kit-base sobre o qual o feitiço soma.
  Tirá-lo do druida ou da bruxa deixa o lançador sem ataque (o espinho tirado mediu +25,5; a sangria, +16,2): isso mede a falta de arma, não o feitiço. A arma tem as metas dela (M2, M8, M13, M14) e a tabela de 2.4.
- **Cada feitiço soma sozinho ao kit-base** (o lançador com a arma e o feitiço, contra o mesmo com a arma só). Medido também sobre o kit inteiro do banco (seta, prender, escudo, lança; raízes e espinho; mau-olhado e sangria):
  ali a ordem do robô (`magia.ORDEM_ROBO`) decide qual feitiço sai, e um esconde o outro (o afugentar caiu de +17,5 para +1,9 porque as raízes prendem a pantera antes; o medo, de +21,9 para +5,9, porque o mau-olhado sai primeiro). A coluna "no kit" de 2.2 fica para a leitura.
- **Os ritos** (quebrar maldição, ler, praga) não saem na luta: sem vitória a medir (d). **O truque** (a luz) não tem faixa: no duelo no escuro mede −15,0, porque acende para os dois.

### 2.2 Os 18 de luta, hoje (m)

| Feitiço | Tradição · grau | O cenário | Hoje | No kit | Sai por luta | O que se vê |
| --- | --- | --- | --- | --- | --- | --- |
| prender | arcano 1 | contra o guerreiro com amuleto, de longe | +10,4 | +8,8 | 1,9 | no mago contra mago, **−24,3**: o robô prende quem lança (o preso lança igual) |
| escudo | arcano 1 | contra o guerreiro com amuleto, de longe | +2,2 | −2,4 | 1,0 | no duelo, −0,9: o robô só o ergue com o inimigo a 2 casas (sai 0,00 por luta) |
| lança de fogo | arcano 2 | contra o guerreiro com amuleto, de longe | +8,4 | +8,2 | 2,9 | no duelo, +4,3: a lança é duas setas num lance (4 de Mana, 2d8) |
| bola de fogo | arcano 2 | o grupo de cinco contra cinco (a M10) | +18,5 | +3,1 | 3,1 | |
| raio | arcano 3 | contra o guerreiro com amuleto, de longe | +4,1 | −6,0 | 1,6 | no duelo, **−18,7**: o longo se perde sob a seta, e 2d10 é pouco mais que 2d8 |
| cura | fé 1 | duelo, clérigo contra clérigo | +4,1 | +4,1 | 1,6 | no 3 contra 3, −1,1 (o teto do dia) |
| bênção | fé 1 | 3 contra 3 (o clérigo na linha) | −0,1 | +0,8 | 0,5 | o robô só benze quando ninguém está colado nele |
| amparo | fé 1 | 3 contra 3 | −0,1 | −0,8 | 0,3 | contra três de Sangria Épica, +2,2 |
| castigo | fé 2 | duelo, contra o clérigo maldito | +16,9 | +10,7 | 3,3 | contra quem não é maldito o robô não o lança (1d4: a fé não fere de longe) |
| guarda | fé 2 | 3 contra 3, os dele sem amuleto, contra um lado com mago | +6,2 | +4,4 | 0,7 | com amuleto da categoria do foco, a guarda não dá nada |
| raízes | verde 1 | contra o guerreiro com amuleto, de longe | +10,2 | +10,2 | 2,6 | no duelo, **−23,0** (o mesmo defeito do prender) |
| névoa | verde 1 | contra o guerreiro com amuleto, de longe | 0,0 | 0,0 | **0,00** | o robô nunca a lança (não está na `ORDEM_ROBO`) |
| afugentar | verde 1 | contra a pantera, de longe | +17,5 | +1,9 | 2,1 | |
| seiva | verde 2 | 3 contra 3 (o druida atrás) | −1,4 | −1,2 | **0,00** | o robô nunca a lança (vem depois do dano, e sempre há Mana para o espinho) |
| chamar | verde 3 | duelo no ermo das panteras (a categoria do foco) | +0,2 | — | **0,00** | o robô só chama com menos gente que o outro lado, e depois do dano |
| mau-olhado | pacto 1 | duelo, bruxa contra bruxa | +18,8 | +18,8 | 1,6 | |
| medo | pacto 1 | contra o guerreiro com amuleto, de longe | **+21,9** | +5,9 | 3,0 | o guerreiro quebra e foge: o 26 é o Medo de uma peça Mítica |
| nó | pacto 2 | contra o mago, perto | **−10,8** | −9,7 | 2,5 | 4 de Mana e o turno inteiro para tirar 1 de Mana por turno, por 4 turnos |

### 2.3 O que a medida diz
1. **A régua está de cabeça para baixo.** Os mais fortes são de grau 1 (o medo +21,9, o mau-olhado +18,8, o afugentar +17,5); os mais fracos são de grau 2 e 3 (o nó −10,8, o raio +4,1 e −18,7 no duelo, a guarda +6,2).
2. **Cinco são fracos pelo robô, não pela regra:** o prender e as raízes em quem lança (−24); a névoa, a seiva e o chamar, que não saem nunca; o escudo, que quase não sai. O conserto é a regra curta do robô (3.3), não o número.
3. **Os fracos de verdade:** o escudo, a lança, o raio, a bênção, a guarda, o nó; e a cura, a seiva e o amparo, que esbarram no teto do dia (P7).
4. **Um passa do forte:** o medo (+21,9).

### 2.4 A arma de quem lança (o quadro da M2, da M13 e da M14: o lançador só com o ataque dele contra o guerreiro com amuleto)

| A arma | De longe | De perto |
| --- | --- | --- |
| a seta (1d8, a 8 casas) | 26,7% | 12,5% |
| o espinho (1d6 e o veneno, a 6) | 21,2% | 13,1% |
| a sangria (1d6 e a troca, a 4) | **5,3%** | 5,2% |
| a maça do clérigo (sem feitiço) | 26,3% | 28,7% |

A sangria é a arma mais fraca: a bruxa é "péssima sozinha" de propósito (o projeto da magia, B.6; a M14 a segura em 5 a 20%, medida 14%). Com a sangria a 6 casas, como os outros feitiços do pacto: 7,7% de longe; a M14 fica em 14% (m).

---

## 3. A régua nova dos 24

### 3.1 A faixa de cada grau

| Grau | A mão que pede | A faixa (pontos, no cenário dele) | A força |
| --- | --- | --- | --- |
| truque | — | sem faixa | utilidade |
| 1 | Iniciante | **5 a 20** | normal a forte |
| 2 | Treinado | **10 a 20** | forte |
| 3 | Mestre | **10 a 20** | forte |
| 4 | Lendário | 10 a 20 (nenhum feitiço; é onde chega o "um grau acima", 4.7) | forte |
| 5 | Lendário e um feito | **20 a 40** | apelão |

- **Por quê o teto é o forte do grau 1 ao 4:** o feitiço é um efeito com preço (a Mana, a ação e o dado contra a Defesa ou a Firmeza), e o preço compra uma porta (4.6 do contrato).
  O controle que pega já decide o duelo no grau 1 (o medo quebra, o mau-olhado tira 4 de tudo); o freio dele é o calejo, a Firmeza e o robô que para em 2 calejos. Acima do forte, só o apelão, e o apelão é o grau 5.
- **O grau sobe o piso.** É a leitura de "os fracos sobem" ao pé da letra: o que está abaixo do piso do grau sobe; o que está na faixa fica; o único acima do teto (o medo) desce um ponto de CD.
- A folga do banco é a do contrato: 1 ponto nas bordas.
- **Fora da régua:** a arma (2.4), os ritos e o truque (2.1); e **a cura** (a cura, a seiva, o amparo): o teto do dia (P7: metade do PV, feitiço e poção somados) é o freio delas,
  e elas compram a vida, não a vitória (o precedente é o Imortal, EF2: "a régua não julga"). Mede-se e mostra-se; não se reprova.

### 3.2 As subidas (o novo, medido com os consertos do robô de 3.3)

| Feitiço | Grau · faixa | Hoje | Novo | O que muda |
| --- | --- | --- | --- | --- |
| escudo | 1 · 5–20 | +2,2 | **+6,1** (duelo +5,6) | o guardado dá **+6** na Defesa (era +4); o robô o ergue quando algum inimigo o alcança no turno dele (R4) |
| bênção | 1 · 5–20 | −0,1 | **+4,8** (na folga) | **em área:** benze todos os aliados a até 4 casas; o robô a solta quando dois ou mais estão sem ela |
| névoa | 1 · 5–20 | 0,0 | **+7,3** | nada na regra; o robô põe a lama contra quem vem a pé, de 2 casas para lá (R3) |
| prender · raízes | 1 · 5–20 | +10,4 · +10,2 | iguais (no duelo, −0,1 e −0,4) | nada na regra; o robô não prende quem lança (R1) |
| medo | 1 · 5–20 | +21,9 | **+16,6** | o teste de coragem **26 → 25** (`TM.MEDO`) |
| lança de fogo | 2 · 10–20 | +8,4 | **+15,8** (duelo +12,7) | **2d8 → 2d10** — **a pergunta 3** (a M2 se move) |
| guarda | 2 · 10–20 | +6,2 | **+11,2** | dura **até o fim da luta** (era 4 turnos); quem ela guarda tem também a **Guarda Mágica da categoria do foco** (a couraça do feitiço: 12% na Rara); o robô a lança com um só desguardado |
| nó | 2 · 10–20 | −10,8 | **+14,6** | o nó que pega **seca metade da Mana** que o alvo tem; cada feitiço dele custa **2 a mais** (era 1) |
| raio | 3 · 10–20 | +4,1 | **+9,1** (na folga) | **o raio que acerta tira o turno inteiro** (o atordoar da carga, com os cinco freios da família cabeça: 3.5 do contrato); o dado fica 2d10 |
| chamar | 3 · 10–20 | +0,2 | **+16,7** | o robô chama quando não tem mais gente que o outro lado, antes do dano (R5, R6); **o bicho vem com um terço do PV** (vem de longe, ferido da caça) |
| seiva | 2 · (a cura) | −1,4 | −2,0 (sai 0,56 por luta) | **em área:** todos os aliados a até 2 casas; o robô a dá antes do dano (R2) |
| sangria | (a arma) | 5,3% de longe | 7,7% | a **6 casas** (era 4), como os outros feitiços do pacto |

**Os que ficam como estão** (na faixa): o prender (+10,4), as raízes (+10,2), o afugentar (+17,5; com os consertos, +14,6), o mau-olhado (+18,8), a bola de fogo (+18,5), o castigo (+16,9, no maldito), a cura (+4,1, na folga; a cura), o amparo (a cura).

**O que se tentou e não ficou** (m, com os consertos):
- **O raio:** 3d12 dá +17,9, mas a mediana passa a 68% do PV (a M8 segura 45%); 2d12 com o turno, +12,8, mas a mediana fica em 46%. O raio que não se perde pelo golpe dá +16,7, mas apaga a M15 e a M16 (o longo sob flecha). O raio só canalizado sem tiro à vista desligava a M15. Ficou o turno tirado, que não mexe nem no dado nem no longo.
- **A lança 3d8:** +26,4 contra o guerreiro (acima do forte).
- **O chamar** com o bicho inteiro, +25,4 (acima do forte); com o bicho uma categoria abaixo do foco (o lobo), −15,5; com metade do PV, +23,2.
- **A seiva** de 8% e de 10% por rodada, de prazo até o fim da luta, e de uma ação só: de −5,5 a +0,5. A seiva nunca chega ao piso enquanto o teto do dia valer: por isso a cura fica fora da régua (3.1).
- **O amparo** que levanta quem caiu (um décimo do PV, uma vez por luta): +1,2; o que também cura 1d6: −1,7. O amparo é o remédio do sangue e do veneno; o robô só o lança nisso.

### 3.3 Os consertos do robô (`magia._alvo_robo`, `magia.ORDEM_ROBO`; a regra curta de quem o jogador não comanda)

| | O conserto | Por quê (m) |
| --- | --- | --- |
| R1 | o prender e as raízes só em quem não lança | o preso lança igual: no duelo de magos o robô gastava a Mana e o turno (−24,3 e −23,0 → −0,1 e −0,4) |
| R2 | a seiva vem antes do dano | depois do dano ela não saía nunca (0,00 por luta) |
| R3 | a névoa entra na ordem: a lama contra quem vem a pé, de 2 casas para lá, se o campo não a tem | não estava na ordem (0,00 por luta → 1,00) |
| R4 | o escudo em si quando algum inimigo o alcança no turno dele (o que lança, o que atira, ou o que está a 4 casas) | com "a 2 casas", não saía no duelo |
| R5 · R6 | o chamar quando não tem mais gente que o outro lado (era: menos), antes do dano | não saía nunca no ermo |

- O robô do jogador não existe: quem o jogador comanda lança o que ele manda. Os consertos tocam só quem lança: **a luta sem magia não muda** (5.3).
- Os consertos tocam só a escolha do robô; as metas de hoje passam com eles e com as subidas (3.4).

### 3.4 As metas de hoje com a régua nova (m, `provas.magia_luta(600)`)
- **Com os consertos e as subidas de 3.2, menos a lança e o escudo +6:** 34 de 34 (M1 a M21, P1 a P9, E1 a E3, as fases, a ordem, a luta que volta ao estado; o raio tirando o turno na ferida; a M14, 14%, com a sangria a 6 casas).
  **Com o escudo +6:** a M2 dá 41%, 26% e 16% (2.400 lutas; a faixa: 28–45 · 12–28 · 4–16; o colado na borda). O raio que tira o turno em todo acerto não mexe no dado (a M8) nem no longo (a M15 e a M16).
- **Com a lança 2d10 (e o escudo +6):** a M2 dá **51%, 28% e 18%**: o mago de longe passa a vencer o guerreiro com amuleto em metade das lutas. As do item passam (na rodada com a lança 2d10: a M8 da lança, 39% na mediana; a M4, 95% e 78%; a M5, 15% e 3%; a M6, 80% e 27%; a M7, 27%).
  A lança está no kit da M2; tudo o que a faz subir no tiro move a M2. **É a pergunta 3.**

---

## 4. O quinto degrau: o grau 5

### 4.1 O que é
Um feitiço de grau 5 não é um feitiço de grau 4 mais forte: **é outra regra**, uma por tradição (o arcano tem duas), que dobra a luta por um instante e cobra um preço que fica no mundo.
Entre iguais, vale um apelão: **de 20 a 40 pontos, nunca mais** (a PESQUISA, 3.7; o contrato, 4.5).

### 4.2 Os cinco

| Feitiço (provisório) | Tradição | O que faz | O cenário | Medido (m) |
| --- | --- | --- | --- | --- |
| **A HORA PARADA** | arcano | por uma rodada só quem lançou se move: os outros perdem o próximo turno (a família cabeça, 4.6) e ficam expostos até o fim da rodada seguinte; quem lançou age de novo logo depois deste turno (um turno inteiro a mais) | duelo, mago contra mago | **+19,0 a +20,2** |
| **A CHUVA DE BRASA** | arcano | 3d8 em todo inimigo de três casas seguidas (o fogo escolhe: só os do outro lado), contra a Defesa sem escudo e sem arma, como a área; a ferida queima | 3 contra 3 · cinco contra cinco · duelo | **+36,5 · +39,7 · +23,5** |
| **O CHAMADO DE VOLTA** | fé | quem caiu nesta luta, mesmo morto nela, volta de pé com o PV inteiro e sem as feridas da luta (uma vez na vida de cada um); quem está de pé recobra metade do PV (fora do teto do dia) | o grupo de cinco (o clérigo atrás) | **+19,9** (no 3 contra 3, +14,6) |
| **O ERMO EM ARMAS** | verde | três bichos do ermo, até **uma categoria abaixo** do foco, vêm lutar ao lado; o ermo perde a fartura de uma estação, e os que morrem saem da contagem | duelo no ermo dos lobos (foco Raro, bicho Incomum) | **+32,9** |
| **A DÍVIDA PASSADA** | pacto | contra a Firmeza: pegou, o alvo perde **12% do PV máximo por ponto da dívida** de quem lança (no mínimo 4: 48%) e fica com o mau-olhado; não pegou, metade do dano; a dívida dela zera; fora da luta vira a maldição da Conta nele, da categoria do foco | contra o guerreiro com amuleto, de longe (o cenário do medo) | **+19,8** (no duelo de bruxas, +8,8) |

Medido com o protótipo (`grau5.py`): os dois lados com a mão Lendária (8), nível 50, tudo Raro, o kit inteiro do banco de cada tradição (quem chega ao grau 5 sabe o resto), o feitiço de grau 5 por cima; 2.000 a 4.000 lutas por linha.

**O que a medida decidiu:**
1. **O grau 5 sai na hora (2 ações, o turno inteiro), não é longo.** Longo de 2 rodadas (o do grau 4), ele se perde sob a seta e o turno gasto não volta: a Hora Parada mediu −9,5 a −18,7; a Dívida, −5,4 a −7,0; a Chuva, +12,5 no duelo.
   Longo de 1, sem se perder pelo golpe: a Chuva +15,8, a Dívida +9,1. **O preço é o que se paga; a canalização não.**
2. **A Hora Parada precisa do turno a mais.** Só tirando o turno dos outros, ela troca um turno por um turno: −0,4 a +2,2, mesmo com os expostos. Com o turno a mais, +19 a +20.
3. **O fogo que escolhe.** Com amigo ou inimigo, o robô quase nunca acha onde soltar a Chuva no corpo a corpo (0,4 por luta: +12,7 a +13,8). Só o inimigo: sai sempre, +36,5.
4. **O ermo, uma categoria abaixo.** Três bichos da categoria do foco, +48,4 (acima do apelão): um bicho do ermo da categoria do foco vale um lutador igual.
5. **A dívida não passa da metade do PV de uma vez.** Com 13% (52% do PV), o golpe vira terrível (a moral de quem está perto testa) e a medida salta a +41,9: o 12% é o teto do botão.
6. **Três estão na beira de baixo** (a Hora, o Chamado, a Dívida, de 19,8 a 20,2). A construção afina para o meio da faixa com os botões escritos em 6.2 e o banco decide (MU7).

### 4.3 Quem chega
- **A porta:** a mão **Lendária** na tradição (1.500 blocos de treino e o feito de Mestre e de Lendário que a mão já pede) e **um feito de tradição** (o mesmo da MU7: o feito que vira notícia, com a tradição, diante de alguém com nome).
  Abaixo da mão, nunca: **o grau 5 não se lança forçado.**
- **Aprender:** 486 blocos de estudo (a escada de hoje, vezes 3: `ESTUDO` 3 · 6 · 18 · 54 · 162 · **486**), vezes o talento na tradição. **Ninguém vivo ensina:** só um **escrito achado** (o fundo da masmorra, o tesouro do dragão, a peça da história) ou **o túmulo de um mestre morto** (o legado da Lendária, a cadeia do mestre).
- **No mundo:** no começo, ninguém vivo sabe um grau 5. Os escritos estão onde o gerador já pôs os tesouros (o evento de entrada, 8). O rival que acha um pode aprender (o ano, B1).
- **O talento** só encurta o estudo; o **dom** de tradição não abre a porta (ele soma na Conjuração, como hoje).

### 4.4 O preço de verdade
**Na luta**, o grau 5 custa a Mana da tabela: **10** (2 por grau), a mais cara de todas. **O preço** é pago ao lançar, **fora da Mana da luta**, numa de três moedas, à escolha de quem lança (o script pergunta; o robô escolhe pela ordem abaixo, a primeira que tem):

| A moeda | O que custa | Quanto pesa |
| --- | --- | --- |
| **O NÚCLEO** | um núcleo **Lendário ou maior** se desfaz na hora | o núcleo que faria a obra Lendária (o melhor ferreiro a faz em 1 de 4 vidas); Ferord, ferreiro, sabe o que está queimando |
| **OS ANOS** | **um décimo da vida do povo** somado à idade (humano 9 anos; anão 30; elfo 80; meio-orc 7; pequenino 13; gnomo 40) | quem passa do máximo do povo morre no fim da luta (o gravador já recusa vivo acima do máximo); a velhice da etapa 7 cobra o resto |
| **A MANA FUNDA** | a **Mana máxima cai à metade por 28 dias** (a lua) | o lançador vira meio lançador por um mês; o segundo grau 5 no mesmo prazo não paga com ela (pede outra moeda) |

- **Por que fora da luta (m):** com a Mana inteira como preço, gasta na luta e sem voltar, os cinco mediram de **−47,7** (a Hora Parada: o mago fica sem Mana a luta toda) a +26,8 (a Chuva, que decide de uma vez); a Dívida, +1,4; o Ermo, +25,0.
  O mesmo preço dava um feitiço morto e outro bom: a régua não fecha. Fora da luta, o valor na luta é um só (o de 4.2) e o preço é o mesmo para todos.
- **O pacto** soma ainda a dívida do grau 5: **+4** (`DIVIDA_GRAU[5]`), e a Dívida Passada a zera depois de passá-la.
- **Os freios do apelão** (o contrato, 4.5: pelo menos dois): a **porta** (a mão Lendária, o feito, o escrito raro); o **preço** (as três moedas); o **uso** (**um grau 5 por luta**, por pessoa); o **banco** (de 20 a 40).
- **O que não o solta:** o **Domínio** do foco (o preço não se dispensa); a **peça encantada** (o grau 5 não se grava); a **poção** de Mana (paga os 10, não o preço).
- **O retrochoque:** um 1 no primeiro dado (1 em 20; hoje, dois 1, 1 em 400): o feitiço pega quem lançou (a Chuva, nele e nos vizinhos; a Hora, só ele perde o turno; a Dívida, a dívida vira dele em dobro); **o preço já foi.**
- **A marca no mundo:** o lugar onde se lança vira **lugar maldito por uma estação**, da categoria do foco (13.3 de hoje); **a notícia corre** (22.3), e o rei e as guildas ficam sabendo quem foi.

### 4.5 O valor contra o item (m)
O lançador Raro com o grau 5 contra o igual de foco, couro e amuleto **Épicos**, sem ele (a mão Lendária nos dois): **o Épico vence 89,7% (a Hora) · 92,4% (a Chuva) · 85,7% (a Dívida) · 89,3% (o Ermo).**
O topo da magia contra o conjunto uma acima perde (a decisão 29 pede 60% ou mais). O foco e o amuleto seguem mandando (as M4 e M5).

### 4.6 O calejo por família
O grau 5 entra nas famílias do contrato (3.5) como todo controle, sem regra nova:
- **A Hora Parada é da família CABEÇA.** Tirar o turno é o atordoar: **os cinco freios valem** (a cabeça firme de dois turnos; ninguém perde mais de 1 turno em cada 3; o chefe e o bicho grande, calejados de saída, **não perdem o turno: ficam só expostos**).
  Quem perdeu o turno ganha o **calejo de cabeça** (+4 na resistência à carga de cabeça e +4 na Firmeza contra o feitiço de cabeça, até o fim da luta). A janela de 3 turnos com 2 perdidos segue a da EF5 (0,1%, só a ferida grave de hoje): a Hora e o raio não abrem janela nova, porque o freio de 1 em 3 os segura antes.
- **O raio novo** (3.2) também é da cabeça: o turno que ele tira e o da Hora são o mesmo freio. Um mago que solta a Hora e o raio no mesmo alvo não o trava.
- **A Dívida Passada** vai contra a Firmeza e dá o calejo de hoje (+4, geral), como o mau-olhado: **não tem família** (a pena dela é a de magia, que não soma: vale a pior).
- **A Chuva, o Chamado e o Ermo** não são controle: sem calejo.
- O feitiço de controle que pega segue dando o calejo de família de 3.5 (o prender e as raízes, pernas; o nó, mana); o nó novo seca a Mana uma vez por pega, e o calejo de mana segura o segundo.

### 4.7 O Modo Rubro e a Jura do Sangue no Feitiço
Hoje os dois "sobem um grau de efeito" (o dado um degrau acima na escada 1d8 → 2d8 → 2d12 → 3d12; o prazo, uma rodada a mais), **nunca acima do grau 4 até a fase 5**.
**A decisão deste desenho (a pergunta 2 confere):**
- **O "um grau acima" para no grau 4, para sempre.** O grau 5 não é um dado maior; nenhum feitiço de grau 1 a 3 vira grau 5 pelo sangue.
- **Num feitiço de grau 5, o sangue paga os 10 de Mana**, como paga a Mana dos outros (a Jura: uma ferida leve no braço; o Rubro: a vida a 80%). **Nunca paga o preço** (o núcleo, os anos, a Mana funda) e **não sobe o efeito** (não há grau 6).
- O raio novo (2d10, o turno) no grau acima: 2d12 e o turno (a mediana 46% da M8 só com o sangue: a M8 mede sem ele, como hoje).

---

## 5. O que não muda

### 5.1 A Lei do Valor
Nada desta fase toca o total da forja, o teto da obra ou a chance de cada categoria (a decisão 14; a B2: diferença até 1e−12). **O núcleo que paga o grau 5 é o item do mundo**, gasto como bem: a forja não o vê.
Quem o queima deixa de fazer com ele a obra Lendária: é escolha do jogador, não conta da forja.

### 5.2 "O item decide" (a decisão 29)
- **Um sistema sozinho:** o topo da magia (o Raro com o grau 5) contra o conjunto uma acima: o Épico vence de **85,7 a 92,4%** (4.5). O mínimo pedido é 60%.
- **O foco e o amuleto:** as M4 (95%, 78%), M5 (15%, 3%), M6 (80%, 27%) e M7 (27%) passam com a régua nova (m).
- **Todos juntos** (a B3 da fase 4, com o grau 5 somado): o banco mede na construção (MU7); o grau 5 sozinho já perde 86% ou mais para o conjunto uma acima, longe da borda dos 35%.

### 5.3 A luta de quem não usa magia
O `luta.py` só chama a magia numa luta com magia (`S['magia']`). Os consertos do robô estão no `magia.escolhe` e no `magia._alvo_robo`; as subidas, nas tabelas da magia e no `magia.resolve`.
**A luta sem magia é a de hoje, dado por dado** (a B0; a meta "A PESSOA COMUM É A DE HOJE" passa). O turno a mais da Hora Parada é o único toque no `luta._turno`, e só acende com ela.

---

## 6. A construção

### 6.1 Os arquivos que mudam

| Arquivo | O que muda | Linhas (perto de) |
| --- | --- | --- |
| `tabelas.py` | os cinco do grau 5 no `FEITICOS` (grau 5, Mana 10, `fora=False`) | 10 |
| `tabelas_magia.py` | `MEDO` 25; o guardado +6; a guarda até o fim da luta; a lança (a pergunta 3); `NO_CUSTO` 2 e `NO_SECA` 0,5; o raio que tira o turno; o chamar com um terço do PV; a bênção e a seiva em área; a sangria a 6; `MAO[5]`, `ACOES[5]`, os cinco do grau 5 na luta; `GRAU5` (as moedas, um por luta, o retrochoque de 1 em 20, os botões de 6.2) | 70 |
| `tabelas_magia_mundo.py` | `ESTUDO` com o 486; `DIVIDA_GRAU[5]` 4; as fontes do grau 5 (o escrito achado, o túmulo); `MANA_FUNDA` (metade, 28 dias); `ANOS` (um décimo da vida do povo) | 15 |
| `magia.py` | R1 a R6; a bênção, a seiva, a guarda (e a Guarda Mágica no `L.efeito`), o nó, o raio, o chamar; os cinco tipos novos no `resolve` (hora, chuva, volta, ermo, dívida); o grau 5 nunca forçado, um por luta, fora do Domínio e do encanto; o retrochoque dele; o preço perguntado na ordem (`lancar FEITICO preco=nucleo|anos|mana`) e escolhido pelo robô; o calejo de cabeça da Hora | 200 |
| `luta.py` | o turno a mais da Hora Parada (uma linha no laço do `_turno`, só com ela) | 10 |
| `magia_mundo.py` | estudar o grau 5 (a porta, a fonte rara, os 486 blocos); o preço no mundo (o núcleo some, a idade soma, a morte acima do máximo, a Mana funda com prazo); o lugar maldito; a notícia | 110 |
| `estado.py` | aceitar o grau 5 no `valida`; o campo `mana_funda` (até o dia) na pessoa | 15 |
| `provas.py` | o bloco novo `provas.py [N] magia5` (MU6 a MU12) | 150 |
| `REGRAS.md` | 11.3, 11.4, 11.5, 11.6 (a régua nova e o grau 5), 14.1 (o estudo), 14.4 (o preço) | (texto) |

**Perto de 580 linhas** (o contrato estimou 500; os dois arquivos a mais são o `luta.py` e o `estado.py`, de 25 linhas juntos).

### 6.2 Os botões (onde a construção afina, sem mudar a regra)
- **A Hora Parada** (+19 a +20): os expostos até o fim da rodada seguinte → **duas rodadas**; ou o turno a mais com **mais 1 ação**.
- **O Chamado de Volta** (+19,9): quem está de pé recobra **metade → três quartos**.
- **A Dívida Passada** (+19,8): **12% por ponto** (o teto: abaixo da metade do PV, 4.2); o mau-olhado → **o mau-olhado e o exposto**.
- **A Chuva** (cinco contra cinco +39,7, na borda de cima): **3d8 → 2d10**.
- **A bênção** (+4,8) e **o raio** (+9,1), na folga de baixo: a bênção com **+2 na Defesa** também; o raio com **o turno e o exposto**.

### 6.3 A ordem
1. Os consertos do robô (R1 a R6) e a régua (3.2), com a MU6 e as metas de hoje passando.
2. O grau 5 na luta (os cinco, o preço perguntado, o calejo), com a MU7, a MU9 e a MU12.
3. O grau 5 no mundo (o estudo, o preço, o lugar maldito, a notícia, o evento de entrada), com a MU8, a MU10 e a MU11.

---

## 7. O banco (o bloco novo `provas.py [N] magia5`; o padrão de 4.000 lutas por linha e 20.000 no longo, a folga de 1 ponto)

| Meta | O que se mede | A faixa aceita |
| --- | --- | --- |
| **MU6 A régua dos 24** | cada feitiço de luta no cenário dele (2.2), sobre o kit-base da tradição | grau 1: 5 a 20; graus 2 e 3: 10 a 20; a folga de 1; a arma, os ritos, o truque e a cura sem faixa (mostrados) |
| **MU7 O grau 5** | os cinco, cada um no cenário de 4.2, com a mão Lendária, o preço pago; o topo contra o conjunto uma acima | de 20 a 40 cada; o Épico vence 60% ou mais (medido 85,7 a 92,4) |
| **MU8 O preço** | 1.000 lances simulados de grau 5, em cada moeda | o núcleo Lendário ou maior some; a idade soma o décimo do povo; acima do máximo, morre no fim da luta; a Mana máxima à metade por 28 dias, e o segundo no prazo pede outra moeda; o lugar maldito por uma estação; a notícia; cada um, um evento |
| **MU9 O calejo** | a Hora Parada e o raio no mesmo alvo, no igual, no chefe e no 3 contra 3 | em cada janela de 3 turnos o alvo age em 2 (EF5); o chefe e o bicho grande só expostos; o calejo de cabeça +4 |
| **MU10 Os freios** | o grau 5 forçado, dois na mesma luta, o Domínio, o encanto, a poção de Mana, o retrochoque | recusado antes do dado (forçado, o segundo, o encanto); o Domínio não o solta; a poção paga os 10 e não o preço; o retrochoque em 4 a 6% dos lances (a conta: 5%) |
| **MU11 O robô** | 1.000 lutas de cada lançador gerado | o prender e as raízes nunca em quem lança; a névoa, a seiva e o chamar saem quando cabem; o escudo sai no duelo |
| **MU12 O sangue no grau 5** | a Jura e o Rubro num feitiço de grau 5 e num de grau 3 | os 10 de Mana pagos com sangue; o preço cobrado igual; o efeito não sobe; o "um grau acima" nunca passa do grau 4 |
| **as de hoje** | M1 a M21, P1 a P9, E1 a E3, as fases, a ordem, a luta que volta ao estado (`provas.py 600 magia`); a B0; a B1 (o ano, com os escritos no mundo); a B2 | passam (a M2, pela pergunta 3); a B0 igual dado por dado; os rivais não matam o dragão no primeiro mês; diferença 0 na forja |

---

## 8. O evento de entrada no save
**É preciso um, pequeno, e só para o grau 5.** A régua nova (3.2) muda números de tabela: o save não muda, e quem já sabe um feitiço continua sabendo.

- **"A magia de grau 5 entra no mundo"** (do Mestre, fora do jogo, com o jogador sabendo que ela entrou, como as peças da história da 5a): os **cinco escritos de grau 5** vão aos tesouros que o mundo já tem, pela semente
  (o covil da calamidade, o fundo da masmorra mais funda, o tesouro do dragão jovem e os túmulos da crônica), em `oculto` (onde está cada um só o SÓ O MESTRE vê). Nenhuma pessoa viva ganha um grau 5.
- **O que o jogador sabe:** que a magia de grau 5 existe e que ninguém vivo a ensina; onde estão os escritos, ele descobre por boato, pelo `ler` ou achando.
- **No mesmo commit da fase:** a validação aceita o grau 5 e o campo `mana_funda` antes do evento; o save de hoje carrega sem erro.

---

## 9. As perguntas ao jogador

**1. O preço do grau 5.**
(a) **Três moedas, fora da luta, escolhidas a cada lance: um núcleo Lendário ou maior, um décimo da vida do povo em anos, ou a Mana máxima à metade por 28 dias.** Na luta, o grau 5 custa 10 de Mana.
(b) Só o núcleo e os anos (a Mana não é preço de verdade para quem a tem de sobra).
(c) A Mana inteira, na luta, sem voltar (medido: a Hora Parada −47,7, a Dívida +1,4, a Chuva +26,8: só o que decide de uma vez fica de pé).
**Recomendo (a):** é o preço que o contrato nomeia, as três moedas pesam de verdade e cada uma de um jeito (o ferreiro que queima o núcleo, o elfo que paga 80 anos, o mago que fica fraco por um mês), e o valor na luta fica na faixa para todos.

**2. O Modo Rubro e a Jura do Sangue no Feitiço chegam ao grau 5?**
(a) **Não: o "um grau acima" para no grau 4 para sempre; num feitiço de grau 5, o sangue paga só os 10 de Mana, nunca o preço, e o efeito não sobe.**
(b) Pagam também o preço: a Jura com uma ferida grave no lugar da moeda; o Rubro com um décimo do PV máximo para sempre.
(c) Não tocam o grau 5 de jeito nenhum (nem os 10 de Mana: o grau 5 se paga com Mana mesmo quem jurou).
**Recomendo (a):** o sangue segue sendo o que é (troca a Mana por vida), o preço do grau 5 não vira atalho, e a Sangradeira continua sendo a bruxa que mais lança.

**3. A lança de fogo e a meta M2 (o mago contra o guerreiro com amuleto).**
(a) **A lança sobe para 2d10 (+8,4 → +15,8 no tiro; +4,3 → +12,7 no duelo de magos), e a M2 abre para 30–55% de longe, 12–30% de perto e 4–20% colado** (medido 51%, 28%, 18%: o mago de longe vence metade das lutas contra o guerreiro com amuleto).
(b) A lança fica 2d8 (a régua do grau 2 aceita +8,4 como exceção escrita) e a M2 fica como está (medido 41%, 26%, 16%).
(c) A lança sobe pela queima (a ferida que ela abre queima como a Brasa, um filete que soma) e a M2 se mede de novo na construção.
**Recomendo (a):** a régua manda em tudo (a decisão 1) e a magia deve mudar a luta (o pedido 24); o item continua decidindo (M4 a M7 passam), e o mago de longe empatar com o guerreiro de amuleto é o que um lançador de verdade deve conseguir. A meta só muda com a palavra do jogador: por isso a pergunta.

## 10. As respostas do jogador (Dia 157, fora do jogo)
**1a · 2a · 3a**, as três recomendadas: o preço do grau 5 em três moedas fora da luta (o núcleo Lendário ou maior, um décimo da vida do povo em anos, ou a Mana máxima à metade por 28 dias; na luta, 10 de Mana); o Modo Rubro e a Jura do Sangue param no grau 4 (no grau 5 o sangue paga só os 10 de Mana); a lança de fogo sobe para 2d10 e a M2 abre para 30–55% · 12–30% · 4–20%.
A construção da 5b começa depois da 5a (as duas mexem no `luta.py`).

## 11. Notas da construção
A 5b foi construída sobre este desenho, com as respostas 1a · 2a · 3a. O rascunho do capítulo é `projeto/etapa_magia5/regras_magia5.md` (o capítulo 36, com as LEITURAs juntas em 36.12).
- **Os botões de 6.2 que o banco pediu** (4.000 lutas por linha, a semente do banco): a Hora Parada media +13,9 só com o turno a mais (+16,5 com os expostos de duas rodadas);
  ficou **com uma ação a mais no turno a mais**: +24,6. O Chamado de Volta media +18,0; ficou com **três quartos** do PV aos de pé e o robô que o solta quando os de pé perderam
  **40%** do PV do lado: **+19,0** (na folga). A Dívida Passada media +19,3; ficou **com o mau-olhado e o exposto**: +26,2. O raio media +8,1; ficou **com o turno e o exposto**: +11,7.
  A Chuva (+32,8) e o Ermo (+29,9) ficaram como estão.
- **Por que abaixo do protótipo:** o kit do banco subiu com a régua (a lança 2d10, o escudo +6), e o grau 5 ganhou o retrochoque de 1 em 20 (o protótipo não o tinha: na Hora, −2,9).
- **O escudo** mede +4,2 (na folga do grau 1); o desenho mediu +6,1 com o kit de antes.
- **O estresse:** as linhas sem magia saem iguais; as duas linhas da magia mudam (as mesmas lutas sorteadas, os feitiços valendo a régua nova e o robô novo). O grau 5 fica fora do sorteio dele.
- **A B0 (nos três bancos: `provas.py`, `provas_dons.py`, `provas_habilidades.py`):** ela sorteia gente, bichos E lançadores, e a régua nova muda a luta com magia; a B0 passou a conferir
  dado por dado só a luta SEM magia (as com magia são contadas, não julgadas), como o 5.3 diz. O grau 5 fica fora do sorteio dela (a mesma lista nos dois motores).
- **A EF2, fora da faixa (aberta para o jogador):** a **Refletora** do escudo (forte, 10 a 20) foi de +20,0 a **+26,8** (a lança 2d10 que volta; com a lança 2d8, +24,6; sem o escudo
  do robô, +22,2). O **Domínio** do foco (forte) foi de +11,3 a **+7,1**: no duelo de magos os dois erguem o escudo (R4) e a lança do Domínio bate no +6 (sem o escudo do robô,
  +15,2; com a lança 2d8, +8,1; o robô que guarda o Domínio para quem não tem o escudo, +2,5). Não mexi: a força é da tabela dos efeitos (a porta pelo banco, 12.3 da fase 1b).
- **A HB13 (provas_habilidades), fora da faixa (aberta):** a Corrente no grau 0 (teto 5 + 1,5) mede +8,6 (antes, +5,9); sem o escudo do robô no duelo, +5,1. É o mesmo escudo de R4.
- **A decisão do Mestre sobre as três (a faixa de hoje; volta o efeito):** a Refletora devolve **um quarto do dano** (`TE.REFLETORA_DANO = 0.25`): +17,4. O Domínio soma **+3 na
  Conjuração** (`TE.DOMINIO_CONJ = 3`): +13,3. A Corrente no grau 0 empilha **1** (`pilha = (1, 3, 3, 4, 5, 6)`): +5,1. A régua dos 24 e o grau 5 ficam como medidos.
