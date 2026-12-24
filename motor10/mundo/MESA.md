# MESA · turno 92 · Dia 321, entardecer (16h) · inverno · céu: limpo, a neblina desce na alvorada
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 5 · PV 161/161 · 35 de prata · em Várzea Brava
Corpo: sem fome (fome 2) · sem sono (sono 3) · com forças (cansaço 3) · fôlego máximo −1
```
Ferroem (nível 5, mão de Iniciante) · PV 161/161 · fôlego 13 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Malho de Ferroem: acerto +2,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 1 · vê no escuro, resiste a veneno
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1146 Malho de Ferroem (Comum, 10/10) · EM USO, na mão · i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo · i1148 martelo de forja Incomum (20/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · EM USO, na cabeça · efeitos por escolher: 2 (`oficio.py efeito i1149` mostra o que cabe) · i1157 malho Comum (10/10) · na guarda · efeitos por escolher: 2 (`oficio.py efeito i1157` mostra o que cabe)
Carga: 1 de madeira Comum
Treino: forja: 75 blocos (Iniciante) · malho: 44 blocos (Iniciante) · comércio: 2 dias de negócio (Leigo)
Magia: Mana 12 de 12 · sabe: remendar · sem tradição. Ensinam aqui: Norado (seta, escudo, prender e mais 2; 6 de prata o bloco) · Martim (seta, escudo, destrancar; 6 de prata o bloco) (`magia_mundo.py estudar seta com=norado`). A primeira lição do arcano escolhe a tradição, uma só na vida. A fé se abre pelo voto, no santuário daqui (`magia_mundo.py voto` diz os três).
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (3 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Iniciante, 3 de 10 marcas (calor até 2: prumo 0) · **A Têmpera Certa** Aprendiz, 12 de 30 marcas (uma vez por dia: pronta)
BUILD: 2 pontos livres; da mão: o Peso 2 (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 3 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Terelão [terelao] a Sanha (sanha: fere, e fica mais forte), 3 de prata o bloco · Orlando [orlando] a Guarda de Bigorna (bigorna: mais Defesa) e o Brado de Guerra (brado: põe medo em volta), 10 de prata o bloco
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 59 (+6, 1d6+1d3), Sabedoria 55 (+6, 1d6+1d3), Percepção 45 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 5 · 60 de 100 de experiência (hoje 0 de 100)
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Iniciante · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 1 de 5 camadas · o que restou do mestre Urka está em Ermida Verde
Improviso (`magia_mundo.py improviso`): mexe em ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Várzea Brava** · comida no lugar: 32.712 · há cama
Quem está aqui: Orlando, senhor (Guarda-Linha), Dalva (da casa dos Terigar; Esgrimeiro), Eulália, ferreira (Malhador; a Última Martelada), Jorelada, taverneira (Feirante), Sebastião, guarda (Piqueiro), Terelão, caçador (Mateiro), Irania, curandeira (Raizeiro), Onofre, mercador (Pregoeiro; Quem Dá Mais), Felícia, anciã, Veseleu, aventureiro (Flecheiro), Kazzu, aventureiro (Esgrimeiro), Norado, aventureiro (Conjurador; lança de fogo, seta), Raul, aventureiro (Gatuno), Constança, benzedeira (Benzedor; cura, amparo), Martim, aventureiro (Rimador; seta, escudo)
Perto daqui: a Toca do Sal, a 3 blocos. O que se sabe e como descer: `masmorra.py ver`.

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: sem pagar, na casa de Eulália, fome −3 (`ato.py comer`)
- dormir: cama sem pagar, na casa de Eulália; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 2 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Várzea Brava** · 359 de povo · a loja tem 680 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 10/4 · lenha 15/7 (caro hoje) · carvão 23/11 · sal 34/16 · metal Comum 36/17 · couro Comum 18/8 (barato hoje) · osso Comum 13/5 · madeira Comum 23/11 (você leva 1) · erva Comum 23/11 · água benta não há/14 (há 3, caro hoje)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 14/6 · metal Incomum 21/10 · couro Incomum 12/5 · osso Incomum 9/4 (caro hoje) · madeira Incomum 14/7 · erva Incomum 15/7
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** pedra de seta, poção de Mana, de cura, a 8; antídoto, a 13; frasco de fogo, de visgo, de ácido, pedra de prender, poção de cinza, de coruja, de fúria, de guarda, de sapo, óleo de brasa, de fera, a 10; frasco de fumo, poção de fôlego, de vigília, a 6 · **Incomum:** 6, de 57 a 114.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0234 · elmo de malha i0236
- Comum, a 10: adaga i0227 (6) · amuleto i0242 (2)
- Comum, a 30: espada i0228 (7) · maça i0229 (4) · machado i0230 (5) · lança i0231 (4) · arco i0232 · armadura de couro i0233 · armadura de malha i0235 · escudo i0237 · varinha i0244 · símbolo i0245 · Cartilha do arcano i0246
- acima da sua bolsa: Incomum (a 180): armadura de couro, escudo, espada, lança
**O balcão** livre: paga o preço inteiro pela primeira peça. **As suas peças**, o que a loja paga hoje por uma: i1157 malho Comum (10/10): 19
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Várzea Brava:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (75 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
Ferramentas (somam na Lei do Valor): martelo de forja: i1148 martelo de forja Incomum, +4 · tenaz: nenhuma (forjar ferramenta tenaz CATEGORIA), +0
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): afinada +1
Efeitos por escolher em i1149 Elmo de Ferroem (Comum): 2 (`oficio.py efeito i1149` mostra o que cabe)
Efeitos por escolher em i1157 malho Comum: 2 (`oficio.py efeito i1157` mostra o que cabe)
O Olho de Oficina lê as peças de quem está aqui: Orlando: Espada de Orlando (Raro), Armadura de malha de Orlando (Incomum), Escudo de Orlando (Incomum) · Raul: Adaga de Raul (Raro), Armadura de couro de Raul (Incomum) · Eulália: Martelo de Eulália (Incomum), Armadura de couro de Eulália (Comum) · Kazzu: Machado de Kazzu (Incomum), Armadura de malha de Kazzu (Incomum), Escudo de Kazzu (Comum) · Norado: Armadura de couro de Norado (Incomum) · Veseleu: Armadura de couro de Veseleu (Comum), Arco de Ferord (Incomum)
Matéria na carga: 1 de madeira Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +18 · PROCESSO +26 · TÉCNICA +23 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 2 de 2)

## A caça e a coleta
- **a Charneca dos Sinos** (campo, borda), a 2 blocos [`charneca_dos_sinos`] · caça: corça (há fartura), lobo (quase sumiu), lobisomem (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura; você: 53% por bloco), madeira Comum (há fartura; você: 99% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): corça F · lobo D · lobisomem C

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; para descer à masmorra daqui, 2 dias; todos os 4: `contrato.py ver`): Terelão [`terelao`], nível 19, caça Treinado, arco Treinado, 24 por dia · Irania [`irania`], nível 21, coleta Iniciante (tira até a Incomum), 12 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (2 dias de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
- Na rua, agora: Sebastião assobia, e o burro que empacava volta a andar; Norado acende o cachimbo de um velho com um estalo de dedos.
- Norado: lança de fogo, seta, escudo e mais 3 · ensina a 6 de prata por bloco
- Constança: cura, amparo, juízo e mais 3 · ensina a 3 de prata por bloco · trata ferida leve
- Martim: seta, escudo, destrancar e mais 1 · ensina a 6 de prata por bloco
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
- Onofre: desconfia de você (-1) — disse não quando eu bati à porta

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0110 · matar 1 corça na Charneca dos Sinos · 8 de prata · prazo: Dia 322 · de Felícia · o trigo verde está deitado, e não foi o vento · contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 91 de 100 e morre em 2

**O ranking da semana 46** (fama e peças): 1. Drastum (387) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa

**A caixa** (pedidos com prazo; `caixa.py pergunta XID` abre a pergunta; `caixa.py responde XID LETRA` cumpre):
- cx0003 · Afonso: é a pergunta 2, abaixo · prazo: Dia 324 (em 3 dias) · calar: c · (O filho que vai. Hugo sai com quem for, com peça ou sem peça; Afonso não dorme)
- cx0004 · Martim: é a pergunta 1, abaixo · prazo: Dia 330 (em 9 dias) · calar: b · (nível 12, luta de feitiço; dizem que luta limpo; a sua chance, medida: 40%)

**Notícias que chegaram aqui** (as mais novas):
- Dia 317 (de Pedra Velha): Erado conta da história: no ano 604, morre Tomásia (de uma flecha na estrada); Amaro assume a casa dos Falaroz.
- Dia 316 (de Coval do Vento): A horda da toca do Souto das Águas: o lugar cai: a horda o toma. Não tem volta.
- Dia 316: Irania não pagou, e Onofre já não vende fiado a ninguém
- Dia 314 (de Penha das Rosas): dizem que as luzes chegam ao lugar em Penha das Rosas

## O que é seu
**A bancada de agora** (a matéria que você leva ainda não dá para nada): falta pouco: escudo Comum (faltam 1 de madeira Comum, 1 de metal Comum), elmo de malha Comum (falta 1 de metal Comum)

## Encomendas
**O pedido de Afonso** está na caixa, à espera da resposta: a obra faz-se com `oficio.py forjar armadura malha Comum cobre=cabeça` (hoje, aqui: 100%; falta 1 de metal Comum)

**SUAS PEÇAS NO MUNDO**
- Dia 316: Veseleu (aventureiro, nível 10) comprou em Ribeira da Névoa o arco Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 20; agora, 1 em 4.
- Dia 316: Brites (aventureira, nível 9) comprou em Várzea Brava a besta Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 5; agora, 1 em 3.
- Em mão alheia (2). Aqui: Veseleu, com o arco de Ferord. Com mais 1 pessoa: `nome_lamina.py`
**O que se conta:** A parteira daqui segurou um homem do lado de cá uma vez, e ficou três dias na cama. Quem segurasse três no mesmo dia, ela diz, tinha mão de outra coisa.

## Perguntas abertas
1. [cx0004] Martim pede um duelo a primeiro sangue em Várzea Brava, diante de todos: acaba na metade do PV, e ninguém morre (prazo: Dia 330; calar vale "recuso (ele lembra)")  **a)** aceito, por 5 de prata de cada lado · **b)** recuso (ele lembra)
2. [cx0003] Afonso pede um elmo de malha, Comum ou melhor: uma proteção para Hugo, que sai pela estrada; o recado veio de Pedra Verde, e a entrega é lá (prazo: Dia 324; calar vale "diz não")  **a)** aceita, por 5 de prata: entrega até o Dia 338 · **b)** faz de graça, e a pessoa fica devendo a você: entrega até o Dia 338 · **c)** diz não
3. O elmo saiu com 2 efeitos por escolher. Quais?  **a)** Temível e Robusta: quem começa a luta contra você testa a coragem, e você ganha 1 de fôlego máximo e +3 contra ser derrubado (os dois que mais ajudam na sua conta de hoje) · **b)** Temível e Devolve: o teste de coragem, e 10% do dano que você leva de perto volta em quem bateu · **c)** Couraça e Robusta: 5% menos dano dos golpes, e o fôlego e a firmeza a mais
4. O malho novo também saiu com 2 efeitos; o seu de casa não tem nenhum. A loja paga 19 de prata por um deles. O que faz?  **a)** fica com o novo, com Gume (+10% de dano) e Caçadora contra gente (mais 10% contra salteadores), e vende o velho · **b)** fica com o novo, com Gume e Segundo Golpe (um golpe de graça por luta, serve contra tudo), e vende o velho · **c)** vende o novo e fica com o Malho de Ferroem, que você trouxe de casa
5. Pontos parados antes da estrada: 2 livres e 2 do malho; resta 1 vaga de habilidade  **a)** o Empurrão (2 pontos, ocupa a vaga: o golpe que fere joga o inimigo 2 casas para trás e bate mais forte) e a Batida Firme (1 ponto: +1 de acerto); sobra 1 · **b)** a Guarda de Bigorna (1 ponto, ocupa a vaga: +2 de Defesa, −1 de acerto, quando você quiser) e a Batida Firme (1 ponto); sobram 2 · **c)** só a Batida Firme (1 ponto) e guarda a vaga

## SÓ O MESTRE
- a contagem na Charneca dos Sinos: corça 63/80 · lobo 1/12 · lobisomem 1/1 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Raul: Grande Dom em haste (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Toca do Sal [toca_do_sal]: 20 morando nas salas, o chefe do fundo vivo, 380 de prata nas salas, alarme 0 (`masmorra.py mapa toca_do_sal`)
- a manha de quem está aqui: Raul, Treinado (160 blocos; gazua Rara (Raro))
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 2 · f06 1 · f09 4 · f12 5 · f13 1 · f14 2 · f15 2 · f16 3 · f18 2 · f19 0; 4 barradas; 5 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 4, a 1 estrada daqui) · o herdeiro do erro (passo 3, a 2 estradas daqui) · Fome da Serra, o que dorme (passo 1, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): Brites matou a sós um javali no Brejo do Ferro, com a besta de Ferord na mão
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Veseleu, Kazzu, Norado, Raul, Martim
- dons raros aqui: Constança: a Mão de Ourives (escondido)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: investiga
- encomenda com história: O filho que vai (filho), de Afonso, fase pedida
- a porta: a próxima batida no Dia 329, ou no primeiro dia com motivo
- duelo: o mundo volta a olhar no Dia 334
- o caminho da classe: o elo 1 abre no Dia 323
- o estado está inteiro.
