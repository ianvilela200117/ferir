# MESA · turno 90 · Dia 310, noite (20h) · inverno · céu: limpo
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 5 · PV 161/161 · 30 de prata · em Várzea Brava
Corpo: sem fome (fome 0) · sem sono (sono 0) · com forças (cansaço 0)
```
Ferroem (nível 5, mão de Iniciante) · PV 161/161 · fôlego 14 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Malho de Ferroem: acerto +2,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · SEM PROTEÇÃO: cabeça · vê no escuro, resiste a veneno
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1146 Malho de Ferroem (Comum, 10/10) · EM USO, na mão · i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo
Carga: 4 de metal Comum, 2 de madeira Comum
Treino: forja: 50 blocos (Iniciante) · malho: 40 blocos (Iniciante)
Magia: Mana 12 de 12 · sem tradição. Ensinam aqui: Norado (seta, escudo, prender e mais 2; 6 de prata o bloco) (`magia_mundo.py estudar seta com=norado`). A primeira lição do arcano escolhe a tradição, uma só na vida. A fé se abre pelo voto, no santuário daqui (`magia_mundo.py voto` diz os três).
A ÚLTIMA LIÇÃO de casa está por escolher: a pergunta 1 (a letra já a aplica; vale também o nome do feitiço).
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (2 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Iniciante, 0 de 10 marcas (calor até 2: prumo 0)
BUILD: 2 pontos livres; da mão: o Peso 2, a Forja 2 (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 2 de 4; nós: o Tranco de Luta
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Terelão [terelao] a Sanha (sanha: fere, e fica mais forte), 3 de prata o bloco · Orlando [orlando] a Guarda de Bigorna (bigorna: mais Defesa) e o Brado de Guerra (brado: põe medo em volta), 10 de prata o bloco
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 59 (+6, 1d6+1d3), Sabedoria 55 (+6, 1d6+1d3), Percepção 45 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 5 · 0 de 100 de experiência (hoje 0 de 100)
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Iniciante · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 0 de 5 camadas · Irania em Várzea Brava conheceu gente do seu sangue, e lembra. Irania está aqui: `fio.py investigar` (1 bloco de conversa).

## Aqui
**Várzea Brava** · comida no lugar: 36.669 · há cama
Quem está aqui: Orlando, senhor (Guarda-Linha), Dalva (da casa dos Terigar; Esgrimeiro), Eulália, ferreira (Malhador; a Última Martelada), Jorelada, taverneira (Feirante), Sebastião, guarda (Piqueiro), Terelão, caçador (Mateiro), Irania, curandeira (Raizeiro), Onofre, mercador (Pregoeiro), Felícia, anciã, Veseleu, aventureiro (Flecheiro), Kazzu, aventureiro (Esgrimeiro), Norado, aventureiro (Conjurador; lança de fogo, seta), Raul, aventureiro (Gatuno), Constança, benzedeira (Benzedor; cura, amparo)
Perto daqui: a Toca do Sal, a 3 blocos. O que se sabe e como descer: `masmorra.py ver`.

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: sem pagar, na casa de Eulália, fome −3 (agora, sem fome)
- dormir: cama sem pagar, na casa de Eulália; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Várzea Brava** · 359 de povo · a loja tem 539 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 9/4 (barato hoje) · lenha 14/7 (caro hoje) · carvão 23/11 · sal 34/16 · metal Comum 36/17 (você leva 4) · couro Comum 18/8 (barato hoje) · osso Comum 13/5 · madeira Comum 23/11 (você leva 2) · erva Comum 24/11 · água benta não há/14 (há 3, caro hoje)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 8/4 · ferramenta 14/6 · metal Incomum 18/9 · couro Incomum 13/6 · osso Incomum 7/3 · madeira Incomum 14/6 · erva Incomum 15/7
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** antídoto, pedra de seta, poção de Mana, de cura, a 8; frasco de fogo, de fumo, de visgo, de ácido, pedra de bênção, de medo, de prender, poção de cinza, de coruja, de fôlego, de fúria, de guarda, de sapo, de vigília, óleo de brasa, de fera, a 10; pedra de escudo, a 11 · **Incomum:** 8, de 57 a 118.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0234 · elmo de malha i0236
- Comum, a 10: adaga i0227 (6) · amuleto i0242 (2)
- Comum, a 30: espada i0228 (7) · maça i0229 (4) · machado i0230 (5) · lança i0231 (3) · arco i0232 · armadura de couro i0233 · armadura de malha i0235 · escudo i0237 · varinha i0244 · símbolo i0245 · Cartilha do arcano i0246
- acima da sua bolsa: Incomum (de 180 a 240): armadura de couro, Besta de Ferord, escudo, espada, lança
**O balcão** livre: paga o preço inteiro pela primeira peça.
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Várzea Brava:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (50 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Comum · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
O Olho de Oficina lê as peças de quem está aqui: Orlando: Espada de Orlando (Raro), Armadura de malha de Orlando (Incomum), Escudo de Orlando (Incomum) · Raul: Adaga de Raul (Raro), Armadura de couro de Raul (Incomum) · Eulália: Martelo de Eulália (Incomum), Armadura de couro de Eulália (Comum) · Kazzu: Machado de Kazzu (Incomum), Armadura de malha de Kazzu (Incomum), Escudo de Kazzu (Comum) · Norado: Armadura de couro de Norado (Incomum) · Dalva: Espada de Dalva (Comum), Armadura de couro de Dalva (Comum)
Matéria na carga: 4 de metal Comum, 2 de madeira Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +18 · PROCESSO +26 · TÉCNICA +18 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **a Charneca dos Sinos** (campo, borda), a 2 blocos [`charneca_dos_sinos`] · caça: corça (há fartura), lobo (quase sumiu), lobisomem (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura; você: 53% por bloco), madeira Comum (há fartura; você: 99% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): corça F · lobo D · lobisomem C

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; para descer à masmorra daqui, 2 dias; todos os 4: `contrato.py ver`): Terelão [`terelao`], nível 19, caça Treinado, arco Treinado, 24 por dia · Irania [`irania`], nível 21, coleta Iniciante (tira até a Incomum), 12 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (2 dias de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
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
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f17 · o bando da toca cresce em Coval do Vento
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa

**A caixa** (pedidos com prazo; `caixa.py pergunta XID` abre a pergunta; `caixa.py responde XID LETRA` cumpre):
- cx0001 · Irania: é a pergunta 2, abaixo · prazo: Dia 314 (em 4 dias) · calar: b · (o fio do seu sangue: `fio.py ver`)

**Notícias que chegaram aqui** (as mais novas):
- Dia 310 (de Vale do Corvo): na Noite da Maré a Mana subiu nas pedras: quem tinha jeito acordou sabendo um truque, e as boticas aprenderam a cura
- Dia 310 (de Souto Negro): Vicente conta da história: no ano 537, morre Sara (num desabamento); Júlia assume a casa dos Falaroz.

## O que é seu
**A bancada de agora** (o que a matéria que você leva já dá aqui, e a chance): malho Comum 100% · escudo Comum 98% · elmo de malha Comum 100% (`oficio.py forjar arma malho Comum`)

## Perguntas abertas
1. A última lição de casa: que truque você aprendeu? (1 de Mana, todo dia, sem foco nem mão)  **a)** acender: fogo na ponta do dedo: quem dorme no chão ao pé dele descansa como em cama (1 de Mana) · **b)** benzedura: a ferida leve sara meio dia mais cedo (1 de Mana) · **c)** conservar: a próxima refeição da carga não gasta comida (1 de Mana) · **d)** remendar: a peça Comum gasta ganha 2 de durabilidade (1 de Mana) · **e)** aquietar: o bicho de casa se amansa e dá o que tem: 1 de fome a menos (1 de Mana) · **f)** limpar: a roupa e o corpo limpos: o que você pede hoje pega um pouco melhor (1 de Mana) · **g)** achar: a mão puxa para o que está escondido: ajuda a procurar armadilha e passagem, hoje (1 de Mana) · **h)** vigiar: um fio de luz em volta de onde se dorme: quem vier não pega ninguém dormindo (1 de Mana)
2. [cx0001] Irania pede um bloco da sua atenção: ouviu o seu martelo da rua e disse: "só uma pessoa batia nesse compasso" (prazo: Dia 314; calar vale "outro dia: Irania espera, e quem não quer essa história contada ganha tempo")  **a)** ouvir agora (1 bloco): o começo da história do seu sangue · **b)** outro dia: Irania espera, e quem não quer essa história contada ganha tempo · **c)** mandar calar: Irania guarda mágoa e só conta quando ela passar, e o outro ganha tempo do mesmo jeito
3. O primeiro dia na bancada (você tem 30 de prata, 4 de metal Comum e 2 de madeira Comum)  **a)** forjar o seu martelo de forja Comum: 1 bloco, 2 de metal e 1 de madeira, 100% de sair; ajuda em toda obra depois · **b)** forjar um malho Comum para vender: 1 bloco, os 4 de metal e 1 de madeira, 100% de sair; a loja paga uns 19 de prata · **c)** esperar pelo material bom: uns 4 dias de jornal na oficina (6 de prata por dia) até comprar metal e madeira Incomuns (50 de prata) e fazer logo o martelo Incomum: 85% de sair Incomum, 15% de sair Comum · **d)** a corça da Felícia na Charneca dos Sinos: 8 de prata, prazo Dia 322; contra uma, de dia, você a derruba em 91 de 100 e morre em 2
4. Os pontos da build (2 da mão na forja, 2 da mão no malho e 2 livres; vagas de habilidade: 2 de 4 ocupadas)  **a)** a oficina: o Olho de Matéria (+1 na soma da obra) e a Têmpera Certa (uma obra por dia com efeitos cheios, e a perdida devolve 25% da matéria); gasta os 2 da forja · **b)** a briga: a Batida Firme (+1 de acerto) e a Guarda de Bigorna (postura: +2 de Defesa, −1 de acerto); gasta os 2 do malho · **c)** as duas coisas: gasta 4 pontos, sobram os 2 livres, e as 4 vagas ficam cheias · **d)** guardar tudo por agora

## SÓ O MESTRE
- a contagem na Charneca dos Sinos: corça 60/80 · lobo 1/12 · lobisomem 1/1 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Raul: Grande Dom em haste (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Toca do Sal [toca_do_sal]: 20 morando nas salas, o chefe do fundo vivo, 380 de prata nas salas, alarme 0 (`masmorra.py mapa toca_do_sal`)
- a manha de quem está aqui: Raul, Treinado (160 blocos; gazua Rara (Raro))
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 2 · f06 1 · f09 4 · f12 5 · f13 1 · f14 2 · f15 2 · f16 3 · f17 5 · f18 2 · f19 0; 4 barradas; 4 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 4, a 1 estrada daqui) · o herdeiro do erro (passo 3, a 2 estradas daqui) · Fome da Serra, o que dorme (passo 1, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): na Noite da Maré a Mana subiu nas pedras: quem tinha jeito acordou sabendo um truque, e as boticas aprenderam a cura · A estrada fecha: a horda está nela em Coval do Vento
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Veseleu, Kazzu, Norado, Raul
- dons raros aqui: Constança: a Mão de Ourives (escondido)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: lembra
- a porta: a próxima batida no Dia 313, ou no primeiro dia com motivo
- o estado está inteiro.
