# MESA · turno 94 · Dia 323, alvorada (4h) · inverno · céu: limpo, chove de manhã
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 5 · PV 161/161 · 25 de prata · em Pedra Verde
Corpo: sem fome (fome 0) · sem sono (sono 0) · com forças (cansaço 0)
```
Ferroem (nível 5, mão de Iniciante) · PV 161/161 · fôlego 15 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Comum: acerto +3,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 1 · vê no escuro, resiste a veneno
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo · i1148 martelo de forja Incomum (20/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · EM USO, na cabeça · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · EM USO, na mão · Gume +10% · Segundo Golpe ×1 · i1158 Elmo de Hugo (Comum, 10/10) · na guarda · efeitos por escolher: 2 (`oficio.py efeito i1158` mostra o que cabe)
Carga: 1 de madeira Comum, 2 de comida, 2 de poção de cura Comum
Treino: forja: 76 blocos (Iniciante) · malho: 44 blocos (Iniciante) · comércio: 4 dias de negócio (Leigo)
Magia: Mana 12 de 12 · sabe: remendar · sem tradição (aqui ninguém ensina o arcano). A fé se abre pelo voto, no santuário daqui (`magia_mundo.py voto` diz os três).
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Iniciante, 4 de 10 marcas (calor até 2: prumo 0) · **A Têmpera Certa** Aprendiz, 12 de 30 marcas (uma vez por dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas
BUILD: 2 pontos livres (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Valora [valora] o Golpe de Quebra (golpe_quebra: vence armadura) e a Paciência (paciencia: o trabalho cansa menos), 6 de prata o bloco · Valada [valada] a Varrida (varrida: pega dois), 10 de prata o bloco
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 59 (+6, 1d6+1d3), Sabedoria 55 (+6, 1d6+1d3), Percepção 45 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 5 · 90 de 100 de experiência (hoje 0 de 100)
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Iniciante · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 1 de 5 camadas · o que restou do mestre Urka está em Ermida Verde
O CAMINHO DO MALHADOR (1 de 3): Herarina, em Castro do Sal, quer ver até o Dia 358: 2 obras rematadas (0), ou 12 blocos de prática com a forja (0). Depois, lá, `caminho.py mostra`
Improviso (`magia_mundo.py improviso`): mexe em ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Pedra Verde** · comida no lugar: 21.058 · há cama
Quem está aqui: Valada, senhora (Esgrimeiro), Valora, ferreira (Temperador), Joaquim, aprendiz, Domingas, taverneira (Feirante), Afonso, caçador (Espreitador), Benedita, lavradora, Hugo, aprendiz, Natália, curandeira (Catador), Louão, mercador (Pregoeiro), Celinia, anciã, Gila, aprendiz, Fernanda, benzedeira (Silvano; espinho, vinha)

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (agora, sem fome)
- dormir: cama por 2 de prata, e a sua está paga até o Dia 323, noite (20h); cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Pedra Verde** · 393 de povo · a loja tem 570 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 12/6 (você leva 2) · lenha 16/7 (caro hoje) · carvão 23/11 · sal 34/17 · metal Comum 35/17 · couro Comum 23/11 · osso Comum 12/5 · madeira Comum 23/11 (você leva 1) · erva Comum 23/11 · água benta não há/14 (há 4, caro hoje)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 14/6 · metal Incomum 21/10 · couro Incomum 13/6 · osso Incomum 5/2 (barato hoje) · madeira Incomum 14/6 · erva Incomum 14/6
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** poção de cura (você leva 2; a loja paga 3), a 9; antídoto, pedra de bênção, poção de Mana, óleo de fera, a 6; frasco de visgo, de ácido, pedra de medo, de prender, poção de cinza, de coruja, de fúria, de guarda, óleo de brasa, a 10; poção de vigília, a 11; pedra de seta, a 14; pedra de escudo, a 7 · **Incomum:** 8, de 57 a 114.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0194 · elmo de malha i0196
- Comum, a 10: adaga i0187 (4) · amuleto i0202 (2)
- acima da sua bolsa: Comum (de 27 a 30): arco, armadura de couro, armadura de malha, Cartilha do arcano, escudo e mais 6; Incomum (a 180): armadura de couro, escudo, espada, lança
**O balcão** livre: paga o preço inteiro pela primeira peça. **As suas peças**, o que a loja paga hoje por uma: i1158 Elmo de Hugo (Comum, 10/10): 1
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Pedra Verde:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (76 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
Ferramentas (somam na Lei do Valor): martelo de forja: i1148 martelo de forja Incomum, +4 · tenaz: nenhuma (forjar ferramenta tenaz CATEGORIA), +0
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): afinada +1
Efeitos por escolher em i1158 Elmo de Hugo (Comum): 2 (`oficio.py efeito i1158` mostra o que cabe)
O Olho de Oficina lê as peças de quem está aqui: Valada: Espada de Valada (Incomum), Armadura de malha de Valada (Raro), Escudo de Valada (Incomum) · Valora: Martelo de Valora (Incomum), Armadura de couro de Valora (Comum) · Afonso: Arco de Afonso (Comum), Adaga de Afonso (Comum), Armadura de couro de Afonso (Comum) · Domingas: Adaga de Domingas (Comum) · Natália: Adaga de Natália (Comum)
Matéria na carga: 1 de madeira Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +18 · PROCESSO +26 · TÉCNICA +23 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **a Devesa de Pedra Verde** (floresta, borda), a 1 bloco [`devesa_de_pedra_verde`] · caça: corça (há, mas rareou), javali (há fartura), ratazana (há fartura) · tira-se: madeira Comum (há fartura; você: 99% por bloco), erva Comum (há fartura; você: 44% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): ratazana F · corça F · javali E

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; todos os 4: `contrato.py ver`): Afonso [`afonso`], nível 26, caça Treinado, arco Treinado, 24 por dia · Valora [`valora`], nível 25, martelo Iniciante, 24 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (1 dia de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
- Na rua, agora: Valada assobia, e o burro que empacava volta a andar; Natália passa a mão na testa de uma criança, e o choro para.
- Fernanda: espinho, vinha · ensina a 3 de prata por bloco · trata ferida leve
- um truque da casa (1 de prata): 8 daqui sabem (quem e qual: `gente.py quem`)
- Natália: trata ferida leve (2 de prata e um remédio; um tratamento por dia; a grave pede mão de Treinado)
- o santuário (+1): o voto, a prece, `magia_mundo.py agua N`, `magia_mundo.py benzer ARMA`, `magia_mundo.py jornal N`

## A botica e as poções
**Pedra Verde:** botica de vila (+1) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)
Poções: 2 de poção de cura Comum
Hoje: 0 poções bebidas de 2 sem enjoar · cura recebida 0 de 80 (o teto do dia)

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ponte da Cruz: 2 blocos; de assalto às vezes (você já andou nela)
- para Várzea Brava: 3 blocos; de assalto às vezes
- para Castro do Sal: 3 blocos; tranquila
- para Ribeira do Lobo: 5 blocos; de assalto às vezes

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0121 · levar meia colcha a Perina, em Castro do Sal · 9 de prata, de quem recebe · prazo: Dia 331 · de Benedita · Benedita fez esta metade, e a outra está lá · 3 blocos de estrada tranquila
**As suas missões** (`missoes.py entrega MID`):
- m0122 · levar um pote de mel a Sebastião, em Várzea Brava · prazo: Dia 332 · Sebastião espera em Várzea Brava · `viagem.py ir varzea_brava` (3 blocos de estrada de assalto às vezes)

**O ranking da semana 47** (fama e peças): 1. Drastum (387) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa

**Notícias que chegaram aqui** (as mais novas):
- Dia 322 (de Ribeira da Névoa): Brites matou a sós um javali no Brejo do Ferro, com a besta de Ferord na mão
- Dia 318 (de Pedra Velha): Erado conta da história: no ano 604, morre Tomásia (de uma flecha na estrada); Amaro assume a casa dos Falaroz.
- Dia 317 (de Várzea Brava): Irania não pagou, e Onofre já não vende fiado a ninguém
- Dia 316 (de Coval do Vento): A horda da toca do Souto das Águas: o lugar cai: a horda o toma. Não tem volta.

## O que é seu
**A bancada de agora** (a matéria que você leva ainda não dá para nada): falta pouco: escudo Comum (faltam 1 de madeira Comum, 1 de metal Comum), elmo de malha Comum (falta 1 de metal Comum)

## Encomendas
**A encomenda de Afonso** (O filho que vai): um elmo de malha, Comum ou melhor, por 5 de prata; a entrega é em Pedra Verde, até o Dia 338 (faltam 15 dias): a obra já está com você, `oficio.py entrega i1158`

**SUAS PEÇAS NO MUNDO**
- Dia 321: Veseleu foi a sós atrás de um lobo na Charneca dos Sinos e voltou ferido.
- Dia 320: Brites matou a sós um javali no Brejo do Ferro, com a besta de Ferord.
- Em mão alheia (2): Brites (1 feito), com a besta de Ferord. Com mais 1 pessoa: `nome_lamina.py`
**O que se conta:** A parteira daqui segurou um homem do lado de cá uma vez, e ficou três dias na cama. Quem segurasse três no mesmo dia, ela diz, tinha mão de outra coisa.

## Perguntas abertas
1. O Elmo de Hugo espera 2 efeitos antes da entrega. Quais?  **a)** Temível e Robusta, iguais aos do seu: quem ataca testa a coragem, e ele aguenta melhor em pé · **b)** Couraça e Firme: 5% menos dano dos golpes, e ele não é derrubado · **c)** Temível e Devolve: o teste de coragem, e 10% do dano volta em quem bateu de perto
2. Entregue o elmo (5 de prata), para onde? (sai hoje, Dia 323, às 4h; você tem 25 de prata)  **a)** Ermida Verde, sozinho: 4 blocos, por Ponte da Cruz, com os 2 últimos na estrada perigosa (perto de 1 em 6 de cruzar com bicho) · **b)** Ermida Verde com Afonso a soldo por 1 dia: 24 de prata; ele é caçador e luta ao seu lado · **c)** Castro do Sal primeiro: 3 blocos de estrada tranquila, levando a meia colcha de Benedita a Perina (9 de prata); lá vive Herarina, que quer ver 2 obras suas até o Dia 358 e pode corrigir a sua mão; Ermida Verde fica para depois

## SÓ O MESTRE
- a contagem na Devesa de Pedra Verde: corça 10/14 · javali 6/6 · ratazana 12/12 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Domingas: Dom em pacto (escondido) · Afonso: Dom em forja (escondido) · Louão: Dom em manha (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 2 · f06 2 · f09 4 · f12 5 · f13 1 · f14 2 · f15 2 · f16 3 · f18 2 · f19 0; 4 barradas; 5 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 4, a 0 estradas daqui) · o cartel de Selina (passo 2, a 2 estradas daqui, andou nesta semana) · o herdeiro do erro (passo 3, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): Brites matou a sós um javali no Brejo do Ferro, com a besta de Ferord na mão · O metal some das lojas em Vale do Corvo
- a conta do dom desperto do personagem: pecas 1
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: investiga
- encomenda com história: O filho que vai (filho), de Afonso, fase aberta
- a porta: a próxima batida no Dia 329, ou no primeiro dia com motivo
- duelo: o mundo volta a olhar no Dia 334
- no chão em Pedra Verde (soltas; quem fica com elas entra por evento): i0442 Espada de Elvira · i0443 Armadura de couro de Elvira · e mais 4
- o estado está inteiro.
