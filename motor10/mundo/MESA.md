# MESA · turno 105 · Dia 347, noite (20h) · inverno · céu: limpo, venta na alvorada
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 8 · PV 162/162 · 12 de prata · em Pedra Velha
Corpo: sem fome (fome 3) · sem sono (sono 5) · com forças (cansaço 7) · fôlego máximo −2
```
Ferroem (nível 8, mão de Iniciante) · PV 162/162 · fôlego 14 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Comum: acerto +3,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 3 · vê no escuro, resiste a veneno
  magia (fé): Mana 12/12 · sabe: cura, amparo · Conjuração −1 · Firmeza 26 · sem foco (lança com as mãos: Comum, −4) · sem amuleto: contra a magia, a armadura guarda 0,6
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo · i1148 martelo de forja Incomum (16/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · na guarda · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · EM USO, na mão · Gume +10% · Segundo Golpe ×1 · i1167 elmo de malha Comum (10/10) · na guarda · Não Quebra · Temível 20 · i1168 Tenaz de Ferroem (Incomum, 20/20) · ferramenta, na carga · remendo 8 · i1169 elmo de malha Incomum (20/20) · EM USO, na cabeça · Robusta +4 · Não Quebra
Carga: 1 de madeira Comum, 2 de poção de cura Comum, 1 de comida, 2 de metal Incomum, 1 de madeira Incomum (`ato.py comer carga` come da sua comida)
Treino: forja: 115 blocos (Iniciante) · malho: 48 blocos (Iniciante) · comércio: 10 dias de negócio (Leigo) · coleta: 2 blocos (Leigo) · fé: 10 blocos (Leigo)
Magia: Mana 12 de 12 · a fé: Leigo (10 blocos) · sabe: remendar, cura, amparo · voto da lâmina (em Várzea Brava)
O VOTO da lâmina (feito em Várzea Brava): não pôr em uso arma de corte nem de ponta. QUEBRAR o voto apaga a Mana, tira a magia da fé e deixa uma marca (o Voto Quebrado), que só sai com a penitência de um clérigo Mestre. Das suas peças de hoje, nenhuma o quebra; quebra a arma de corte ou de ponta (adaga, espada, machado, lança, montante, alabarda, arco, besta): guardar pode, pôr em uso não.
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Adepto, 36 de 80 marcas (calor até 3: prumo 0) · **A Têmpera Certa** Aprendiz, 14 de 30 marcas (uma vez por dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas
BUILD: 0 pontos livres; vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna, o Malho Quente, a Liga Dura
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 60 (+7, 2d6), Sabedoria 55 (+6, 1d6+1d3), Percepção 49 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 8 · 20 de 100 de experiência (hoje 0 de 100) · subida posta: Percepção +2, Inteligência +1
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Adepto · para Firmada: um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 2 de 5 camadas · só quem forja uma peça Rara ou melhor lê o que o mestre Urka deixou escrito na obra
Improviso (`magia_mundo.py improviso`): mexe em corpo, medo, palavra e mortos, e ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Pedra Velha** · comida no lugar: 23.514 · há cama
Quem está aqui: Berareu, lavrador, Félix, taverneiro (Feirante; Olha a Freguesia), Adelaide, aprendiz, Osorino, guarda (Piqueiro), Nora, caçadora (Espreitador), Paio, curandeiro (Mezinheiro), Tânia, mercadora (Pregoeiro), Erado, ancião, Odete, benzedeira (Musgueiro; espinho, névoa)
Perto daqui: a Toca do Sal, a 3 blocos. O que se sabe e como descer: `masmorra.py ver`.

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, que vale 6 blocos (um dia) a contar de quando se paga; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Pedra Velha** · 360 de povo · a loja tem 1.267 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 11/5 (você leva 1) · lenha 17/8 (caro hoje) · carvão 23/11 · sal 34/17 · metal Comum 34/16 · couro Comum 22/10 · osso Comum 12/5 · madeira Comum 23/11 (você leva 1) · erva Comum 23/11 · água benta 36/10 (há 11, barato hoje)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 8/3 · ferramenta 14/6 · metal Incomum 19/9 (você leva 2) · couro Incomum 14/6 · osso Incomum 5/2 (barato hoje) · madeira Incomum 15/7 (você leva 1) · erva Incomum 16/7
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** poção de cura (você leva 2; a loja paga 2), a 6; antídoto, a 5; frasco de visgo, pedra de bênção, de medo, poção de cinza, de fôlego, de fúria, de guarda, de sapo, a 10; poção de vigília, a 4; frasco de fogo, de ácido, pedra de prender, poção de coruja, óleo de fera, a 6; mais 1, a 13 · **Incomum:** 8, de 51 a 68.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0214 · elmo de malha i0216
- Comum, a 10: adaga i0207 (2) · amuleto i0222 (2)
- acima da sua bolsa: Comum (de 30 a 50): Alabarda de Ferord, arco, armadura de couro, armadura de malha, Cartilha do arcano e mais 7; Incomum (de 180 a 240): armadura de couro, Besta de Ferord, escudo, espada, lança
**O balcão** livre: paga o preço inteiro pela primeira peça. **As suas peças**, o que a loja paga hoje por uma: i1149 Elmo de Ferroem (Comum, 10/10): 1 · i1167 elmo de malha Comum (10/10): 1
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Pedra Velha:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (115 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
Ferramentas (somam na Lei do Valor): martelo de forja: i1148 martelo de forja Incomum, +4 · tenaz: i1168 Tenaz de Ferroem (Incomum), +3
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): afinada +1, remendo 8 por bloco
O Olho de Oficina lê as peças de quem está aqui: Nora: Arco de Nora (Incomum), Adaga de Nora (Comum), Armadura de couro de Nora (Comum) · Félix: Adaga de Félix (Comum) · Osorino: Lança de Osorino (Comum), Armadura de malha de Osorino (Comum), Elmo de malha de Osorino (Comum), Escudo de Osorino (Comum) · Paio: Adaga de Paio (Comum)
Matéria na carga: 1 de madeira Comum, 2 de metal Incomum, 1 de madeira Incomum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +19 · PROCESSO +26 · TÉCNICA +28 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **a Charneca dos Sinos** (campo, borda), a 2 blocos [`charneca_dos_sinos`] · caça: corça (há, mas rareou), lobo (quase sumiu), lobisomem (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura; você: 53% por bloco), madeira Comum (há fartura; você: 99% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): corça F · lobo D · lobisomem C

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; para descer à masmorra daqui, 2 dias; todos os 4: `contrato.py ver`): Nora [`nora`], nível 25, caça Treinado, arco Treinado, 24 por dia · Osorino [`osorino`], nível 33, lança Iniciante, 24 por dia
Quem tira a Rara, aqui não há: o mais perto é Inês [`ines`], mineira, em Castro Branco (1 dia de estrada; metal Raro: 28% por bloco nas Grutas do Vento, a 1 bloco).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
- Odete: espinho, névoa, granizo e mais 1 · ensina a 3 de prata por bloco · trata ferida, também a grave
- um truque da casa (1 de prata): 6 daqui sabem (quem e qual: `gente.py quem`)
- Paio: trata ferida leve (2 de prata e um remédio; um tratamento por dia; a grave pede mão de Treinado)
- o santuário (+1): o voto, a prece, `magia_mundo.py agua N`, `magia_mundo.py benzer ARMA`, `magia_mundo.py jornal N`
- o altar ensina a você os feitiços da fé, sem cobrar: `magia_mundo.py estudar FEITICO santuario`

## A botica e as poções
**Pedra Velha:** botica de vila (+1) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)
Poções: 2 de poção de cura Comum
Hoje: 0 poções bebidas de 2 sem enjoar · cura recebida 0 de 81 (o teto do dia)

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Souto Negro: 2 blocos; de assalto às vezes
- para Castro do Sal: 2 blocos; de assalto às vezes (você já andou nela)
- para Várzea Brava: 3 blocos; de assalto às vezes (você já andou nela)
- para Ribeira da Névoa: 3 blocos; de assalto às vezes

**O que a gente daqui lembra de você:**
- Berareu: confia em você (+4) — fez a peça de que eu precisava, e não quis prata; Dia 347: Ferroem falou de Ferord à minha porta, pediu perdão pela morte dele e de Filipa, e prometeu que a família de Ferord e a de Fenrir podem contar com ele; eu disse que o martelo de forja de Ferord, se ele o achar, é dele
- Félix: gosta de você (+1) — entregou o que eu lhe confiei (o livro de contas)

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0151 · levar um sino sem badalo a Eloi, em Ribeira da Névoa · 12 de prata, de quem recebe · prazo: Dia 351 · de Nora · Nora tem o sino, e o badalo ficou lá · 3 blocos de estrada de assalto às vezes

**O ranking da semana 50** (fama e peças): 1. Drastum (387) · 2. Nynena (342) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 10

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f18 · o bando da toca cresce em Várzea da Névoa
- f13 · a serra treme de noite em Ribeira do Lobo
- f03 · os mortos da masmorra se mexem em Várzea da Névoa
- f15 · os recrutadores levam os moços em Vale do Corvo
- f06 · o mercador compra todo o metal que acha em Vale do Corvo

**Notícias que chegaram aqui** (as mais novas):
- Dia 347 (de Várzea da Névoa): Um caçador não volta do mato em Várzea da Névoa
- Dia 347 (de Vale do Corvo): dizem que Lesoril cumpriu a missão de Vale do Corvo: descobrir o que há por trás do cartel de Selina
- Dia 346 (de Pedra Verde): Celinia conta da história: no ano 1130, Brarku faz forjar o Malho do Silêncio (Épica).
- Dia 343 (de Ribeira da Névoa): Salvador matou a sós um javali no Brejo do Ferro, com a alabarda de Ferord na mão
- Dia 342 (de Várzea Brava): Ferroem levou Jorelada até Souto Negro, sem faltar um pedaço
- Dia 341 (de Ermida Verde): Alguém compra todo o metal da praça em Ermida Verde (40 de metal sai de Ermida Verde)

## O que é seu
**A bancada de agora** (o que a matéria que você leva já dá aqui, e a chance): elmo de malha Incomum 98%; falta pouco: escudo Comum (faltam 1 de madeira Comum, 1 de metal Comum) (`oficio.py forjar armadura malha Incomum cobre=cabeça`)

## Encomendas
Você entregou a encomenda de Berareu. O que saiu dela ainda não se sabe.

**SUAS PEÇAS NO MUNDO**
- Dia 344: Gilino (aventureiro, nível 6) comprou em Castro Real a besta Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 5; agora, 1 em 3.
- Dia 344: Celão (aventureiro, nível 7) comprou em Souto Negro a besta Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 5; agora, 1 em 3.
- Em mão alheia (11). Aqui: Berareu, com a sua espada. Com mais 10 pessoas: `nome_lamina.py`
**O que se conta:** Um mercador que fecha cedo diz que loja nenhuma pagou mil de prata por peça feita por gente desta terra. No dia em que pagar, ele diz, todo balcão do reino aprende o nome.

## Perguntas abertas
1. O martelo de forja de Ferord está com o corpo de Fenrir, no Brejo do Ferro, a 1 bloco de Ribeira da Névoa. Vai buscar? (12 de prata; sozinho, contra 5 ratazanas, vence 13 em 100 e morre em 52; com uma escolta boa, vence 98 e morre em 2)  **a)** vai agora: leva o sino de Nora a Eloi, em Ribeira (12 de prata, 3 blocos), contrata escolta lá, perto de 24 por dia, e entra no Brejo · **b)** depois: volta a Várzea Brava, à oficina, até Treinado (faltam 36 blocos)
2. Quando pagar o favor de Simão: uma mão na bigorna dele, em Vale do Corvo, sem paga?  **a)** depois do martelo: de Ribeira a Vale do Corvo são 5 blocos de estrada · **b)** agora: de Pedra Velha são 4 blocos, e o martelo de Ferord espera · **c)** só quando tiver a matéria Rara: paga o favor e forja o martelo Raro na grande forja, na mesma viagem

## SÓ O MESTRE
- a contagem na Charneca dos Sinos: corça 55/80 · lobo 1/12 · lobisomem 1/1 · acaso 0% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Nora: Dom em tiro (escondido) · Odete: Dom em haste (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Toca do Sal [toca_do_sal]: 20 morando nas salas, o chefe do fundo vivo, 380 de prata nas salas, alarme 0 (`masmorra.py mapa toca_do_sal`)
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 3 · f06 1 · f09 3 · f13 2 · f14 3 · f15 3 · f16 4 · f18 3 · f19 0; 4 barradas; 6 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): o herdeiro do erro (passo 4, a 1 estrada daqui) · a guerra dos Astolan (passo 3, a 2 estradas daqui) · a seca de Pedra Verde (passo 3, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): Um caçador não volta do mato em Várzea da Névoa · Celão matou a sós um javali no Rossio de Castro do Sal, com a besta de Ferord na mão
- a conta do dom desperto do personagem: pecas 1
- classes: pedidos selados perto de abrir: Herarina (2: entrega), Irania (3: visita), Nororado (3: visita), Perina (3: recado)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: feito
- encomenda com história: O nome do morto (luto), de Berareu, fase entregue, o desfecho cai no Dia 351
- a porta: a próxima batida no Dia 352, ou no primeiro dia com motivo
- duelo: o mundo volta a olhar no Dia 348
- o caminho da classe: o elo 2 abre no Dia 353
- o estado está inteiro.
