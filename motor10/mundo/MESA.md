# MESA · turno 100 · Dia 329, tarde (12h) · inverno · céu: chuva, para à noite e deixa lama
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 7 · PV 161/161 · 32 de prata · em Várzea Brava
Corpo: sem fome (fome 2) · sem sono (sono 3) · com forças (cansaço 5) · fôlego máximo −1
```
Ferroem (nível 7, mão de Iniciante) · PV 161/161 · fôlego 15 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Comum: acerto +3,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 3 · vê no escuro, resiste a veneno
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo · i1148 martelo de forja Incomum (16/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · na guarda · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · EM USO, na mão · Gume +10% · Segundo Golpe ×1 · i1167 elmo de malha Comum (10/10) · na guarda · Não Quebra · Temível 20 · i1168 Tenaz de Ferroem (Incomum, 20/20) · ferramenta, na carga · remendo 8 · i1169 elmo de malha Incomum (20/20) · EM USO, na cabeça · Robusta +4 · Não Quebra
Carga: 1 de madeira Comum, 2 de poção de cura Comum, 2 de comida (`ato.py comer carga` come da sua comida)
Treino: forja: 84 blocos (Iniciante) · malho: 44 blocos (Iniciante) · comércio: 6 dias de negócio (Leigo) · coleta: 2 blocos (Leigo)
Magia: Mana 12 de 12 · sabe: remendar · sem tradição. Ensinam aqui: Norado (seta, escudo, prender e mais 2; 6 de prata o bloco) (`magia_mundo.py estudar seta com=norado`). A primeira lição do arcano escolhe a tradição, uma só na vida. A fé se abre pelo voto, no santuário daqui (`magia_mundo.py voto` diz os três).
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Adepto, 36 de 80 marcas (calor até 3: prumo 0) · **A Têmpera Certa** Aprendiz, 14 de 30 marcas (uma vez por dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas
BUILD: 1 ponto livre (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna, o Malho Quente
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Terelão [terelao] a Sanha (sanha: fere, e fica mais forte), 3 de prata o bloco · Orlando [orlando] o Brado de Guerra (brado: põe medo em volta), 10 de prata o bloco
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 60 (+7, 2d6), Sabedoria 55 (+6, 1d6+1d3), Percepção 47 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 7 · 80 de 100 de experiência (hoje 20 de 100) · subida posta: Percepção +1, Inteligência +1
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Adepto · para Firmada: um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 1 de 5 camadas · o que restou do mestre Urka está em Ermida Verde
Improviso (`magia_mundo.py improviso`): mexe em ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Várzea Brava** · comida no lugar: 29.836 · há cama
Quem está aqui: Orlando, senhor (Guarda-Linha), Dalva (da casa dos Terigar; Esgrimeiro), Eulália, ferreira (Malhador; a Última Martelada), Jorelada, taverneira (Feirante; Olha a Freguesia), Sebastião, guarda (Piqueiro; a Cancela), Terelão, caçador (Mateiro), Irania, curandeira (Raizeiro; Come do Chão), Onofre, mercador (Pregoeiro; Quem Dá Mais), Felícia, anciã, Veseleu, aventureiro (Flecheiro), Kazzu, aventureiro (Esgrimeiro), Norado, aventureiro (Conjurador; lança de fogo, seta), Raul, aventureiro (Gatuno), Constança, benzedeira (Benzedor; cura, amparo; o Mal em Mim)
Perto daqui: a Toca do Sal, a 3 blocos. O que se sabe e como descer: `masmorra.py ver`.

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: sem pagar, na casa de Eulália, fome −3 (`ato.py comer`; da sua carga: `ato.py comer carga`)
- dormir: cama sem pagar, na casa de Eulália; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Várzea Brava** · 359 de povo · a loja tem 624 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 10/4 (você leva 2) · lenha 16/7 (caro hoje) · carvão 23/11 · sal 34/17 · metal Comum 37/18 · couro Comum 18/8 (barato hoje) · osso Comum 12/5 · madeira Comum 23/11 (você leva 1) · erva Comum 23/11 · água benta não há/12 (há 6)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 14/6 · metal Incomum 21/10 · couro Incomum 12/5 · osso Incomum 9/4 (caro hoje) · madeira Incomum 14/7 · erva Incomum 14/6
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** poção de cura (você leva 2; a loja paga 3), a 9; antídoto, pedra de seta, poção de Mana, a 13; frasco de fogo, de visgo, de ácido, pedra de prender, poção de cinza, de coruja, de fúria, de guarda, de sapo, a 10; frasco de fumo, poção de fôlego, de vigília, a 6; pedra de escudo, a 11 · **Incomum:** 7, de 57 a 118.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0234 · elmo de malha i0236
- Comum, a 10: adaga i0227 (6) · amuleto i0242 (2)
- Comum, a 30: espada i0228 (7) · maça i0229 (4) · machado i0230 (6) · lança i0231 (4) · arco i0232 · armadura de couro i0233 · armadura de malha i0235 · escudo i0237 · varinha i0244 · símbolo i0245 · Cartilha do arcano i0246
- acima da sua bolsa: Comum (a 50): Malho de Ferroem; Incomum (a 180): armadura de couro, escudo, espada, lança
**O balcão** hoje paga 70% do que pagaria por qualquer peça, porque comprou há pouco (o balcão tem 1 lugar ocupado; desocupa um a cada 10 dias, e volta ao preço inteiro em 2 dias). **As suas peças**, o que a loja paga hoje por uma: i1149 Elmo de Ferroem (Comum, 10/10): 1 · i1167 elmo de malha Comum (10/10): 1
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Várzea Brava:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (84 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
Ferramentas (somam na Lei do Valor): martelo de forja: i1148 martelo de forja Incomum, +4 · tenaz: i1168 Tenaz de Ferroem (Incomum), +3
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): afinada +1, remendo 8 por bloco
O Olho de Oficina lê as peças de quem está aqui: Orlando: Espada de Orlando (Raro), Armadura de malha de Orlando (Incomum), Escudo de Orlando (Incomum) · Raul: Adaga de Raul (Raro), Armadura de couro de Raul (Incomum) · Eulália: Martelo de Eulália (Incomum), Armadura de couro de Eulália (Comum) · Kazzu: Machado de Kazzu (Incomum), Armadura de malha de Kazzu (Incomum), Escudo de Kazzu (Comum) · Norado: Armadura de couro de Norado (Incomum) · Sebastião: Armadura de malha de Sebastião (Comum), Elmo de malha de Sebastião (Comum), Escudo de Sebastião (Comum), Alabarda de Ferord (Incomum)
Matéria na carga: 1 de madeira Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +19 · PROCESSO +26 · TÉCNICA +26 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **a Charneca dos Sinos** (campo, borda), a 2 blocos [`charneca_dos_sinos`] · caça: corça (há fartura), lobo (quase sumiu), lobisomem (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura; você: 53% por bloco), madeira Comum (há fartura; você: 99% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): corça F · lobo D · lobisomem C

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; para descer à masmorra daqui, 2 dias; todos os 4: `contrato.py ver`): Terelão [`terelao`], nível 19, caça Treinado, arco Treinado, 24 por dia · Irania [`irania`], nível 21, coleta Iniciante (tira até a Incomum), 12 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (2 dias de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
- Na rua, agora: os meninos atiram casca de noz em Norado, e nenhuma chega: há uma placa de luz no meio; Irania assobia, e o burro que empacava volta a andar.
- Norado: lança de fogo, seta, escudo e mais 3 · ensina a 6 de prata por bloco
- Constança: cura, amparo, juízo e mais 3 · ensina a 3 de prata por bloco · trata ferida leve
- um truque da casa (1 de prata): 11 daqui sabem (quem e qual: `gente.py quem`)
- Irania: trata ferida leve (2 de prata e um remédio; um tratamento por dia; a grave pede mão de Treinado)
- o santuário (+1): o voto, a prece, `magia_mundo.py agua N`, `magia_mundo.py benzer ARMA`, `magia_mundo.py jornal N`

## A botica e as poções
**Várzea Brava:** botica de vila (+1) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)
Poções: 2 de poção de cura Comum
Hoje: 0 poções bebidas de 2 sem enjoar · cura recebida 0 de 80 (o teto do dia)

De outros povos, aqui (meio-orcs: Kazzu).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ponte da Cruz: 2 blocos; de assalto às vezes (você já andou nela)
- para Pedra Velha: 3 blocos; de assalto às vezes (você já andou nela)
- para Souto Negro: 3 blocos; de assalto às vezes
- para Pedra Verde: 3 blocos; de assalto às vezes

**O que a gente daqui lembra de você:**
- Eulália (pai/mãe): confia em você (+4); abraça você — é do meu sangue
- Jorelada: gosta de você (+3) — cumpriu a missão que eu paguei (colher no mato 4 de madeira Comum para Jorelada)
- Sebastião: confia em você (+6) — cumpriu a missão que eu paguei (levar um pote de mel a Sebastião); cumpriu a missão que eu paguei (levar o livro de contas a Sebastião)
- Irania: gosta de você (+3) — trouxe Constança de volta
- Onofre: desconfia de você (-1) — disse não quando eu bati à porta
- Constança: confia em você (+4) — me achou no mato

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0135 · matar 1 corça na Charneca dos Sinos · 8 de prata · prazo: Dia 337 · de Orlando · o trigo verde está deitado, e não foi o vento · contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 72 de 100 e morre em 1

**O ranking da semana 47** (fama e peças): 1. Drastum (387) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 7

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f06 · o mercador compra todo o metal que acha em Vale do Corvo
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa

**Notícias que chegaram aqui** (as mais novas):
- Dia 329: Ferroem achou Constança na Charneca dos Sinos, com vida
- Dia 328 (de Vale do Corvo): dizem que o metal some das lojas em Vale do Corvo
- Dia 327 (de Ponte da Cruz): Ferroem cumpriu a missão de Ponte da Cruz: levar um pote de mel a Sebastião, em Várzea Brava
- Dia 327 (de Pedra Velha): Ferroem cumpriu a missão de Pedra Velha: levar o livro de contas a Sebastião, em Várzea Brava
- Dia 327: Ferroem cumpriu a missão de Várzea Brava: colher no mato 4 de madeira Comum para Jorelada
- Dia 325 (de Castro do Sal): Ferroem cumpriu a missão de Castro do Sal: trazer 1 de comida a Nororado

## O que é seu
**A bancada de agora** (a matéria que você leva ainda não dá para nada): falta pouco: escudo Comum (faltam 1 de madeira Comum, 1 de metal Comum), elmo de malha Comum (falta 1 de metal Comum)

## Encomendas
Você entregou a encomenda de Afonso. O que saiu dela ainda não se sabe.

**SUAS PEÇAS NO MUNDO**
- Dia 323: Sebastião (guarda, nível 16) comprou em Pedra Velha a alabarda Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 5; agora, metade das vezes.
- Dia 323: Herorino (guarda, nível 29) comprou em Vale do Corvo a alabarda Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 4; agora, 3 em 5.
- Em mão alheia (5). Aqui: Sebastião, com a alabarda de Ferord; Veseleu, com o arco de Ferord. Com mais 3 pessoas: `nome_lamina.py`

## Perguntas abertas
1. Agora o malho Incomum ou o mestre Urka primeiro? (32 de prata; a matéria do malho custa hoje 102)  **a)** o malho: jornal na oficina, 6 de prata por dia, uns 12 dias; a mão da forja vai de 84 a uns 108 de 150; depois Ermida Verde, com ele na mão · **b)** Urka já: 4 blocos de estrada por Ponte da Cruz, com o malho Comum; o jornal fica para a volta
2. Constança pode ensinar a cura a Ferroem. Aprende? (é da fé; a primeira tradição de magia vale para a vida toda)  **a)** sim: 1 bloco para o voto da lâmina no santuário (nunca usar arma de corte nem de ponta; o malho pode), e uns 6 blocos de lição a 3 de prata cada · **b)** agora não

## SÓ O MESTRE
- a contagem na Charneca dos Sinos: corça 62/80 · lobo 1/12 · lobisomem 1/1 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Raul: Grande Dom em haste (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Toca do Sal [toca_do_sal]: 20 morando nas salas, o chefe do fundo vivo, 380 de prata nas salas, alarme 0 (`masmorra.py mapa toca_do_sal`)
- a manha de quem está aqui: Raul, Treinado (160 blocos; gazua Rara (Raro))
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 2 · f06 2 · f09 3 · f12 5 · f13 1 · f14 2 · f15 2 · f16 3 · f18 2 · f19 0; 4 barradas; 5 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 3, a 1 estrada daqui, andou nesta semana) · o herdeiro do erro (passo 3, a 2 estradas daqui) · Fome da Serra, o que dorme (passo 1, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): Nynena cumpriu a missão de Pinhal do Ferro: matar 3 javalis nos Baldios de Pinhal do Ferro
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Veseleu, Kazzu, Norado, Raul
- dons raros aqui: Constança: a Mão de Ourives (escondido)
- a conta do dom desperto do personagem: pecas 1
- classes: pedidos selados perto de abrir: Herarina (2: entrega), Irania (3: visita), Jorelada (3: recado), Nororado (3: visita), Perina (3: recado)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: investiga
- encomenda com história: O filho que vai (filho), de Afonso, fase entregue, o desfecho cai no Dia 331
- a porta: a próxima batida no Dia 337, ou no primeiro dia com motivo
- duelo: o mundo volta a olhar no Dia 334
- o caminho da classe: o elo 2 abre no Dia 353
- céu (chuva): vale em toda luta ao ar livre daqui; a luta debaixo de teto (taverna, casa, templo) leva `"teto": true` no cenário
- o estado está inteiro.
