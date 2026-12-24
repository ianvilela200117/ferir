# MESA · turno 93 · Dia 322, tarde (12h) · inverno · céu: vento forte, acalma à noite
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 5 · PV 161/161 · 46 de prata · em Ponte da Cruz
Corpo: sem fome (fome 1) · sem sono (sono 2) · com forças (cansaço 2)
```
Ferroem (nível 5, mão de Iniciante) · PV 161/161 · fôlego 15 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Comum: acerto +3,5 · 1d12 × 1,25 (impacto), força × 1,21 · 3 de fôlego por golpe
  Defesa 27,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 1 · vê no escuro, resiste a veneno
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i1147 Couro de Ferroem (Comum, 10/10) · EM USO, no corpo · i1148 martelo de forja Incomum (20/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · EM USO, na cabeça · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · EM USO, na mão · Gume +10% · Segundo Golpe ×1 · i1158 Elmo de Hugo (Comum, 10/10) · na guarda · efeitos por escolher: 2 (`oficio.py efeito i1158` mostra o que cabe)
Carga: 1 de madeira Comum, 4 de comida (`ato.py comer carga` come da sua comida)
Treino: forja: 76 blocos (Iniciante) · malho: 44 blocos (Iniciante) · comércio: 3 dias de negócio (Leigo)
Magia: Mana 12 de 12 · sabe: remendar · sem tradição (aqui ninguém ensina o arcano)
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 10 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Iniciante, 4 de 10 marcas (calor até 2: prumo 0) · **A Têmpera Certa** Aprendiz, 12 de 30 marcas (uma vez por dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas
BUILD: 2 pontos livres (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Oselino [oselino] os Trunfos (trunfos: guarda o dado para a hora), 3 de prata o bloco
CORPO: Força 70 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 59 (+6, 1d6+1d3), Sabedoria 55 (+6, 1d6+1d3), Percepção 45 (+4, 1d3)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 65 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 5 · 80 de 100 de experiência (hoje 10 de 100)
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Iniciante · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
**O fio** (`fio.py ver`): 1 de 5 camadas · o que restou do mestre Urka está em Ermida Verde
Improviso (`magia_mundo.py improviso`): mexe em ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Ponte da Cruz** · comida no lugar: 9.765 · não há cama: dorme-se no chão
Quem está aqui: Gilelina, anciã, Oselino, caçador (Espreitador), Jordão, aprendiz, Loueu, lavrador, Bilita, curandeiro (Mezinheiro)

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: no chão, sem pagar; cada bloco tira 2 de sono e de cansaço e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Ponte da Cruz** · 108 de povo · a loja tem 964 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 9/4 (você leva 4) · lenha 15/7 (caro hoje) · carvão 24/11 · sal 36/17 · metal Comum 33/15 (há 38) · couro Comum 22/10 (há 38) · osso Comum 21/5 (há 11, caro hoje) · madeira Comum 24/11 (você leva 1) · erva Comum 25/10 (há 32)
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 13/6 · metal Incomum 22/10 · couro Incomum 9/4 (barato hoje) · osso Incomum 7/3 (há 3) · madeira Incomum 13/6 · erva Incomum 17/7 (há 4)
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** poção de cura, a 7.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0258
- Comum, a 10: adaga i0254
- Comum, a 30: lança i0255 · arco i0256 · armadura de couro i0257 · escudo i0259
**O balcão** livre: paga o preço inteiro pela primeira peça. **As suas peças**, o que a loja paga hoje por uma: i1158 Elmo de Hugo (Comum, 10/10): 2
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Ponte da Cruz:** bancada (+0) · conserta, pago, até o Incomum
Mão: forja Iniciante (76 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: não há · bigorna: não há
Ferramentas (somam na Lei do Valor): martelo de forja: i1148 martelo de forja Incomum, +4 · tenaz: nenhuma (forjar ferramenta tenaz CATEGORIA), +0
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): afinada +1
Efeitos por escolher em i1158 Elmo de Hugo (Comum): 2 (`oficio.py efeito i1158` mostra o que cabe)
O Olho de Oficina lê as peças de quem está aqui: Oselino: Arco de Oselino (Incomum), Adaga de Oselino (Comum), Armadura de couro de Oselino (Comum) · Bilita: Adaga de Bilita (Comum)
Matéria na carga: 1 de madeira Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +18 · PROCESSO +23 · TÉCNICA +21 · ACASO +10
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 1) · `jornal N`, 3 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **as Capoeiras de Ponte da Cruz** (floresta, borda), a 1 bloco [`capoeiras_de_ponte_da_cruz`] · caça: corça (há fartura), javali (há fartura), ratazana (há fartura) · tira-se: madeira Comum (há fartura; você: 99% por bloco), erva Comum (há fartura; você: 53% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): ratazana F · corça F · javali E

**Quem se contrata aqui** (`caca.py contrata ID dias=N`): Oselino [`oselino`], nível 28, caça Treinado, arco Treinado, 24 por dia · Bilita [`bilita`], nível 10, coleta Iniciante (tira até a Incomum), 12 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (2 dias de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura 3 o lance, ler 10)
- Na rua, agora: Bilita assobia, e o burro que empacava volta a andar; Gilelina estica um fio de luz na porta de casa.
- um truque da casa (1 de prata): 5 daqui sabem (quem e qual: `gente.py quem`)
- Bilita: trata ferida leve (2 de prata e um remédio; um tratamento por dia; a grave pede mão de Treinado)

De outros povos, aqui (pequeninos: Bilita).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ermida Verde: 2 blocos; perigosa
- para Pedra Verde: 2 blocos; de assalto às vezes
- para Várzea Brava: 2 blocos; de assalto às vezes (você já andou nela)
- para Souto Negro: 5 blocos; de assalto às vezes

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0122 · levar um pote de mel a Sebastião, em Várzea Brava · 8 de prata, de quem recebe · prazo: Dia 332 · de Loueu · é promessa de Loueu, e promessa velha azeda · 2 blocos de estrada de assalto às vezes

**O ranking da semana 46** (fama e peças): 1. Drastum (387) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa

**Notícias que chegaram aqui** (as mais novas):
- Dia 318 (de Pedra Velha): Erado conta da história: no ano 604, morre Tomásia (de uma flecha na estrada); Amaro assume a casa dos Falaroz.
- Dia 317 (de Várzea Brava): Irania não pagou, e Onofre já não vende fiado a ninguém
- Dia 316 (de Coval do Vento): A horda da toca do Souto das Águas: o lugar cai: a horda o toma. Não tem volta.
- Dia 315 (de Penha das Rosas): dizem que as luzes chegam ao lugar em Penha das Rosas

## O que é seu
**A bancada de agora** (a matéria que você leva ainda não dá para nada): falta pouco: escudo Comum (faltam 1 de madeira Comum, 1 de metal Comum), elmo de malha Comum (falta 1 de metal Comum)

## Encomendas
**A encomenda de Afonso** (O filho que vai): um elmo de malha, Comum ou melhor, por 5 de prata; a entrega é em Pedra Verde, até o Dia 338 (faltam 16 dias): a obra já está com você, `oficio.py entrega i1158`

**SUAS PEÇAS NO MUNDO**
- Dia 316: Veseleu (aventureiro, nível 10) comprou em Ribeira da Névoa o arco Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 20; agora, 1 em 4.
- Dia 316: Brites (aventureira, nível 9) comprou em Várzea Brava a besta Incomum de Ferord. Contra um lobo, a sós, vencia 1 em 5; agora, 1 em 3.
- Em mão alheia (2): Brites (1 feito), com a besta de Ferord. Com mais 1 pessoa: `nome_lamina.py`
**O que se conta:** A parteira daqui segurou um homem do lado de cá uma vez, e ficou três dias na cama. Quem segurasse três no mesmo dia, ela diz, tinha mão de outra coisa.

## Perguntas abertas
1. Como você vai a Ermida Verde? (2 blocos de estrada perigosa: perto de 1 em 6 de cruzar com um bicho do Bosque do Urso; você tem 46 de prata)  **a)** agora mesmo, sozinho: chega às 20h · **b)** agora, com o caçador Oselino a soldo por 1 dia: 24 de prata; ele luta ao seu lado · **c)** antes Pedra Verde (2 blocos, estrada mais mansa): entrega o elmo de Hugo e recebe os 5 de prata; Ermida Verde depois
2. O pote de mel de Loueu: levar a Sebastião, em Várzea Brava, até o Dia 332, por 8 de prata (falhar custa fama)  **a)** pega: é o seu caminho de volta · **b)** deixa no quadro
3. Poção de cura para a estrada? (há 2 na loja: uma custa 7, as duas 19)  **a)** uma · **b)** as duas · **c)** nenhuma

## SÓ O MESTRE
- a contagem nas Capoeiras de Ponte da Cruz: corça 13/14 · javali 6/6 · ratazana 12/12 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Bilita: Grande Dom em encanto (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- os laços: os amigos do peito: Eulália
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 2 · f06 1 · f09 4 · f12 5 · f13 1 · f14 2 · f15 2 · f16 3 · f18 2 · f19 0; 4 barradas; 5 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 4, a 1 estrada daqui) · Fome da Serra, o que dorme (passo 1, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): Brites matou a sós um javali no Brejo do Ferro, com a besta de Ferord na mão
- a conta do dom desperto do personagem: pecas 1
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: investiga
- encomenda com história: O filho que vai (filho), de Afonso, fase aberta
- a porta: a próxima batida no Dia 329, ou no primeiro dia com motivo
- duelo: o mundo volta a olhar no Dia 334
- o caminho da classe: o elo 1 abre no Dia 323
- céu (vento forte): vale em toda luta ao ar livre daqui; a luta debaixo de teto (taverna, casa, templo) leva `"teto": true` no cenário
- o estado está inteiro.
