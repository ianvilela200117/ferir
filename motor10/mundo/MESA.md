# MESA · turno 91 · Dia 315, entardecer (16h) · inverno · céu: limpo, venta amanhã à tarde
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 5 · PV 161/161 · 3 de prata · em Várzea Brava
Corpo: sem fome (fome 2) · sem sono (sono 3) · com forças (cansaço 7) · fôlego máximo −2
```
Ferroem (nível 5, mão de Iniciante) · PV 161/161 · fôlego 12 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Malho de Ferroem: acerto +2,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · SEM PROTEÇÃO: cabeça · vê no escuro, resiste a veneno
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1146 Malho de Ferroem (Comum, 10/10) · EM USO, na mão · i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo
Carga: 4 de metal Comum, 2 de madeira Comum
Treino: forja: 61 blocos (Iniciante) · malho: 40 blocos (Iniciante) · comércio: 2 dias de negócio (Leigo)
Magia: Mana 12 de 12 · sabe: remendar · sem tradição. Ensinam aqui: Norado (seta, escudo, prender e mais 2; 6 de prata o bloco) (`magia_mundo.py estudar seta com=norado`). A primeira lição do arcano escolhe a tradição, uma só na vida. A fé se abre pelo voto, no santuário daqui (`magia_mundo.py voto` diz os três).
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (3 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Iniciante, 0 de 10 marcas (calor até 2: prumo 1 agora) · **A Têmpera Certa** Aprendiz, 10 de 30 marcas (uma vez por dia: acesa hoje)
BUILD: 2 pontos livres; da mão: o Peso 2 (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 3 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Terelão [terelao] a Sanha (sanha: fere, e fica mais forte), 3 de prata o bloco · Orlando [orlando] a Guarda de Bigorna (bigorna: mais Defesa) e o Brado de Guerra (brado: põe medo em volta), 10 de prata o bloco
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 59 (+6, 1d6+1d3), Sabedoria 55 (+6, 1d6+1d3), Percepção 45 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 5 · 0 de 100 de experiência (hoje 0 de 100)
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Iniciante · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 1 de 5 camadas · o que restou do mestre Urka está em Ermida Verde
Improviso (`magia_mundo.py improviso`): mexe em ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Várzea Brava** · comida no lugar: 34.867 · há cama
Quem está aqui: Orlando, senhor (Guarda-Linha), Dalva (da casa dos Terigar; Esgrimeiro), Eulália, ferreira (Malhador; a Última Martelada), Jorelada, taverneira (Feirante), Sebastião, guarda (Piqueiro), Terelão, caçador (Mateiro), Irania, curandeira (Raizeiro), Onofre, mercador (Pregoeiro), Felícia, anciã, Veseleu, aventureiro (Flecheiro), Kazzu, aventureiro (Esgrimeiro), Norado, aventureiro (Conjurador; lança de fogo, seta), Raul, aventureiro (Gatuno), Constança, benzedeira (Benzedor; cura, amparo)
Perto daqui: a Toca do Sal, a 3 blocos. O que se sabe e como descer: `masmorra.py ver`.

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: sem pagar, na casa de Eulália, fome −3 (`ato.py comer`)
- dormir: cama sem pagar, na casa de Eulália; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Várzea Brava** · 359 de povo · a loja tem 539 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 9/4 (barato hoje) · lenha 15/7 (caro hoje) · carvão 23/11 · sal 34/16 · metal Comum 36/17 (você leva 4) · couro Comum 18/8 (barato hoje) · osso Comum 13/5 · madeira Comum 23/11 (você leva 2) · erva Comum 24/11 · água benta não há/13 (há 4)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 14/6 · metal Incomum 20/9 · couro Incomum 13/6 · osso Incomum 8/3 · madeira Incomum 14/7 · erva Incomum 16/7
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** 17, de 8 a 13 · **Incomum:** 8, de 57 a 118.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- acima da sua bolsa: Comum (de 8 a 30): adaga, amuleto, arco, armadura de couro, armadura de malha e mais 10; Incomum (de 180 a 240): armadura de couro, Besta de Ferord, escudo, espada, lança
**O balcão** livre: paga o preço inteiro pela primeira peça.
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Várzea Brava:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (61 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
Obra aberta o0061: martelo de forja Incomum, 3 de 3 blocos, em Várzea Brava (`oficio.py continua o0061`) · RUBRA: os dados caíram e esperam por ele (`oficio.py fecha o0061` fecha como está; largar agora perde a matéria)
O Olho de Oficina lê as peças de quem está aqui: Orlando: Espada de Orlando (Raro), Armadura de malha de Orlando (Incomum), Escudo de Orlando (Incomum) · Raul: Adaga de Raul (Raro), Armadura de couro de Raul (Incomum) · Eulália: Martelo de Eulália (Incomum), Armadura de couro de Eulália (Comum) · Kazzu: Machado de Kazzu (Incomum), Armadura de malha de Kazzu (Incomum), Escudo de Kazzu (Comum) · Norado: Armadura de couro de Norado (Incomum) · Dalva: Espada de Dalva (Comum), Armadura de couro de Dalva (Comum)
Matéria na carga: 4 de metal Comum, 2 de madeira Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +18 · PROCESSO +26 · TÉCNICA +19 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **a Charneca dos Sinos** (campo, borda), a 2 blocos [`charneca_dos_sinos`] · caça: corça (há fartura), lobo (quase sumiu), lobisomem (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura; você: 53% por bloco), madeira Comum (há fartura; você: 99% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): corça F · lobo D · lobisomem C

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; para descer à masmorra daqui, 2 dias; todos os 4: `contrato.py ver`): Terelão [`terelao`], nível 19, caça Treinado, arco Treinado, 24 por dia · Irania [`irania`], nível 21, coleta Iniciante (tira até a Incomum), 12 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (2 dias de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
- Na rua, agora: Dalva anda de mão aberta atrás de uma moeda perdida; quem deve desvia de Constança na rua.
- Norado: lança de fogo, seta, escudo e mais 3 · ensina a 6 de prata por bloco
- Constança: cura, amparo, juízo e mais 3 · ensina a 3 de prata por bloco · trata ferida leve
- um truque da casa (1 de prata): 11 daqui sabem (quem e qual: `gente.py quem`)
- Irania: trata ferida leve (2 de prata e um remédio; um tratamento por dia; a grave pede mão de Treinado)
- o santuário (+1): o voto, a prece, `magia_mundo.py agua N`, `magia_mundo.py benzer ARMA`, `magia_mundo.py jornal N`

## A botica e as poções
**Várzea Brava:** botica de vila (+1) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

De outros povos, aqui (meio-orcs: Kazzu).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ponte da Cruz: 2 blocos; de assalto às vezes
- para Pedra Velha: 3 blocos; de assalto às vezes
- para Souto Negro: 3 blocos; de assalto às vezes
- para Pedra Verde: 3 blocos; de assalto às vezes

**O que a gente daqui lembra de você:**
- Eulália (pai/mãe): confia em você (+4); abraça você — é do meu sangue

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0110 · matar 1 corça na Charneca dos Sinos · 8 de prata · prazo: Dia 322 · de Felícia · o trigo verde está deitado, e não foi o vento · contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 91 de 100 e morre em 2

**O ranking da semana 45** (fama e peças): 1. Drastum (387) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f17 · o bando da toca cresce em Coval do Vento
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa

**A caixa** (pedidos com prazo; `caixa.py pergunta XID` abre a pergunta; `caixa.py responde XID LETRA` cumpre):
- cx0002 · Onofre: é a pergunta 1, abaixo · prazo: Dia 316 (amanhã) · calar: c · (dá para fazer até o Dia 322; no Dia 313, na conversa: `porta.py faz`, Empatia, 38% (com `calma` no fim, 50%) · pelo medo: `porta.py faz aperta`, Força, 74% (com `calma` no fim, 84%))

**Notícias que chegaram aqui** (as mais novas):
- Dia 314 (de Penha das Rosas): dizem que as luzes chegam ao lugar em Penha das Rosas
- Dia 314 (de Vale do Corvo): dizem que Isabel conta da história: no ano 393, nasce o Reino de Souto Alto.
- Dia 313 (de Coval do Vento): dizem que a estrada fecha: a horda está nela em Coval do Vento
- Dia 313 (de Ribeira da Névoa): Fenrir morreu; ficam Branca (parente), Danano (irmão/irmã)
- Dia 310 (de Vale do Corvo): na Noite da Maré a Mana subiu nas pedras: quem tinha jeito acordou sabendo um truque, e as boticas aprenderam a cura

## O que é seu
**A bancada de agora** (o que a matéria que você leva já dá aqui, e a chance): malho Comum 100% · escudo Comum 98% · elmo de malha Comum 100% (`oficio.py forjar arma malho Comum`)

**Sem prata**, 1 bloco cada: `manha.py recado` (honesto, 2 de prata) · `manha.py olheiro` (torto, 3, 32%) · `manha.py achado` (1 a 3, 44%).

## Perguntas abertas
1. [cx0002] Onofre pede que você cobre Irania: deve 42 de prata, e ri de quem pede (prazo: Dia 316; calar vale "dizer não")  **a)** aceitar, por 10 de prata (no Dia 315, 38% na conversa, 74% pelo medo) · **b)** aceitar sem cobrar: Onofre não esquece · **c)** dizer não
2. O martelo está rubro na bigorna: os quatro dados deram 136 (Incomum pede 120), e ele nasce Incomum com 1 efeito. Como fecha?  **a)** fechar com o Poupa-Ferro: a obra que leva 3 ou mais de metal gasta 1 a menos · **b)** fechar com o Prumo: as próximas peças saem um pouco mais vezes com efeito · **c)** fechar com a Afinada: +1 na soma de toda obra, além do que o martelo já soma · **d)** a Última Martelada antes de fechar: segue Incomum, mas em média fica com 0,6 efeito em vez de 1, e custa 2 de cansaço
3. E depois do martelo? (você tem 3 de prata, 4 de metal Comum e 2 de madeira Comum)  **a)** bancada e prata: forjar o malho Comum para vender (100%, uns 19 de prata) e uns dias de jornal (6 de prata por dia) · **b)** a estrada: Ermida Verde, atrás do que restou do mestre Urka: 4 blocos, por Ponte da Cruz, com assalto às vezes, sozinho e quase sem prata · **c)** a corça da Felícia na Charneca dos Sinos: 8 de prata, prazo Dia 322; contra uma, de dia, você a derruba em 91 de 100 e morre em 2 · **d)** primeiro a bancada por uns 6 dias, juntar prata e um elmo, e só então a estrada para Ermida Verde

## SÓ O MESTRE
- a contagem na Charneca dos Sinos: corça 64/80 · lobo 1/12 · lobisomem 1/1 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Raul: Grande Dom em haste (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Toca do Sal [toca_do_sal]: 20 morando nas salas, o chefe do fundo vivo, 380 de prata nas salas, alarme 0 (`masmorra.py mapa toca_do_sal`)
- a manha de quem está aqui: Raul, Treinado (160 blocos; gazua Rara (Raro))
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 2 · f06 1 · f09 4 · f12 5 · f13 1 · f14 2 · f15 2 · f16 3 · f17 5 · f18 2 · f19 0; 4 barradas; 4 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 4, a 1 estrada daqui) · o herdeiro do erro (passo 3, a 2 estradas daqui) · Fome da Serra, o que dorme (passo 1, a 2 estradas daqui)
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Veseleu, Kazzu, Norado, Raul
- dons raros aqui: Constança: a Mão de Ourives (escondido)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: investiga
- a porta: a dívida velha, de Onofre, fase pedida
- duelo: o mundo volta a olhar no Dia 320
- o caminho da classe: o elo 1 abre no Dia 323
- o estado está inteiro.
