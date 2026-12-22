# MESA · turno 83 · Dia 287, alvorada (4h) · inverno

## Você
**Fenrir**, nível 8 · PV 124/124 · 40 de prata · em Coval do Vento
Corpo: sem fome (fome 1) · sem sono (sono 0) · com forças (cansaço 0)
```
Fenrir (nível 8, mão de Iniciante) · PV 124/124 · fôlego 12 · 2 ações (a mais: 1 pelo dobro do fôlego)
  martelo Incomum: acerto +6,5 · 1d10 × 3 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 29 · proteção: cabeça 3 · tronco 3 · braços 3 · pernas 3
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i0926 Martelo de Fenrir (Comum, 9/10) · na guarda · i0927 Couro de Fenrir (Comum, 10/10) · na guarda · i0929 tenaz Comum (10/10) · ferramenta, na carga · fagulha · recobro · i0945 Elmo de Fenrir (Comum, 9/10) · na guarda · i0946 Malha de Fenrir (Comum, 7/10) · na guarda · Leve · Couraça 5% · i0986 Tenaz de Fenrir (Incomum, 20/20) · ferramenta, na carga · i1010 Martelo de Forja de Fenrir (Incomum, 20/20) · ferramenta, na carga · afinada · i1011 martelo de forja Incomum (20/20) · ferramenta, na carga · afinada · fagulha · prumo 1 · e mais 3
Carga: 2 de tocha, 1 de remédio, 4 de comida (`ato.py comer carga` come da sua comida)
Treino: forja: 255 blocos (Treinado) · martelo: 40 blocos (Iniciante) · comércio: 9 dias de negócio (Leigo) · encanto: 22 blocos (Leigo)
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 17 anos: a medida de todos.
HABILIDADES (4 de 4 vagas): **A Têmpera Certa** Aprendiz, 10 de 20 marcas (de dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **O Ajuste Fino** Aprendiz, 10 de 20 marcas · **O Malho Quente** Aprendiz, 15 de 20 marcas (calor até 2: prumo 0) · **O Brio de Oficina** Adepto, 32 de 54 marcas
BUILD: 1 ponto(s) livre(s); vagas 4 de 4; nós: o Olho de Matéria, a Têmpera Certa, a Liga Dura, a Batida Firme, a Guarda de Bigorna, o Ajuste Fino, o Brio de Oficina
CORPO: Força 67 (+6), Agilidade 45 (+4), Vigor 61 (+6)
MENTE: Inteligência 49 (+4), Sabedoria 52 (+5), Percepção 55 (+5)
PRESENÇA: Carisma 47 (+4), Astúcia 42 (+4), Empatia 49 (+4)
ESPÍRITO: Vontade 50 (+5), Sorte 52 (+5), Afinidade 70 (+7)
NÍVEL 8 · 10 de 100 de experiência (hoje 0 de 100) · subida posta: Percepção +2, Força +1 · ordem do par: forja → Percepção
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Aprendiz · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
PISTA: Inácio fala do Temperador (Incomum): «a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre»
**O fio** (`fio.py ver`): 2 de 5 camadas · só quem forja uma peça Rara ou melhor lê o que o mestre Constança deixou escrito na obra

## Aqui
**Coval do Vento** · comida no lugar: 14.884 · não há cama: dorme-se no chão
Quem está aqui: Branca (cura ferida e colhe erva), Lino (o mais velho do lugar; sabe das histórias antigas), Dulce (cura ferida e colhe erva), Ferorada (tira madeira do mato), Herania (aprende o ofício da casa)

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar com uma arma: esforço pesado; a maestria sobe aos 40, 160, 500, 1.500 blocos (`ato.py treinar N ARMA`)
- descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Coval do Vento** · 122 de povo · a loja tem 213 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo); o seu Carisma: 1% a menos

| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| comida | 14.884 | 0,70 (× 0,70) | 10 por 8 | 4 por 10 | 4 |
| lenha | 855 | 1,03 (× 1,03) | 10 por 12 | 6 por 10 |  |
| carvão | 79 | 1,93 (× 0,96) | 10 por 22 | 11 por 10 |  |
| sal | 77 | 2,93 (× 0,98) | 10 por 34 | 16 por 10 |  |
| pano | 35 | 5,11 (× 1,02) | 1 por 6 | 3 por 1 |  |
| remédio | 28 | 6,47 (× 0,81) | 1 por 8 | 3 por 1 | 1 |
| ferramenta | 22 | 10,94 (× 0,91) | 1 por 13 | 6 por 1 |  |
| metal Comum | 32 | 3,21 (× 1,07) | 10 por 39 | 17 por 10 |  |
| couro Comum | 54 | 1,65 (× 0,82) | 10 por 20 | 9 por 10 |  |
| osso Comum | 21 | 0,93 (× 0,93) | 10 por 12 | 5 por 10 |  |
| madeira Comum | 109 | 1,64 (× 0,82) | 10 por 19 | 9 por 10 |  |
| erva Comum | 42 | 1,87 (× 0,93) | 10 por 22 | 10 por 10 |  |
| metal Incomum | 9 | 14,82 (× 0,82) | 1 por 17 | 8 por 1 |  |
| couro Incomum | 4 | 14,82 (× 1,23) | 1 por 18 | 8 por 1 |  |
| osso Incomum | 5 | 4,69 (× 0,78) | 1 por 6 | 2 por 1 |  |
| madeira Incomum | 14 | 11,20 (× 0,93) | 1 por 13 | 6 por 1 |  |
| erva Incomum | 6 | 12,10 (× 1,01) | 1 por 14 | 6 por 1 |  |

**A descida** (a tocha arde um bloco na masmorra):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| tocha | 0 | 3,00 (× 3,00) | não há | 15 por 10 | 2 |

**A prateleira** (peças do Livro de Itens; o preço é o de tabela, menos o desgaste; a arma vale pela matéria que leva, e a armadura pelo que cobre):
- novas, a 8 de prata cada (Comum): i0270 elmo de couro Comum
- novas, a 10 de prata cada (Comum): i0266 adaga Comum
- novas, a 30 de prata cada (Comum): i0267 lança Comum · i0268 arco Comum · i0269 armadura de couro Comum · i0271 escudo Comum

**As suas peças** (o que a loja paga: 40% do valor; 20% a menos por peça igual que ela já tem, e por peça da mesma categoria além das que quer ter; a que está em uso não se vende sem guardar): i0926 Martelo de Fenrir (Comum, 9/10): 15 · i0927 Couro de Fenrir (Comum, 10/10): 7 · i0945 Elmo de Fenrir (Comum, 9/10): 2 · i0946 Malha de Fenrir (Comum, 7/10): 11 · i1027 martelo Incomum (20/20) EM USO: 95 · i1041 elmo de malha Incomum (20/20) EM USO: 17 · i1042 armadura de malha Incomum (20/20) EM USO: 71

Negociar não gasta bloco: `mercado.py comprar BEM N` · `mercado.py vender BEM N|tudo` · `mercado.py vender tudo` (a cesta: um troco só) · `mercado.py comprar ITEM` · `mercado.py vender ITEM` · `mercado.py preco BEM N` (só olha)

## A oficina
**Coval do Vento:** bancada (+0) · conserta, pago, até o Incomum
Mão: forja Treinado (255 blocos de bancada; Mestre aos 250 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: até o Comum · fogo: não há · bigorna: não há
Ferramentas (somam na Lei do Valor): martelo de forja: i1011 martelo de forja Incomum, +4 · tenaz: i0860 Terceira Tenaz de Ferord (Incomum), +3
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): prumo 2, fagulha, afinada +1

**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria e a chance antes de abrir):
- forjar (a LEI DO VALOR: a soma decide a categoria): escolhe-se a peça e a matéria que entra; os blocos vêm da matéria (Comum 1, Incomum 3, Raro 9); do Épico para cima, a matéria Rara e um núcleo (Épico 27, Único 81, Lendário 243 blocos). A peça sai na maior categoria cuja CD a soma alcança (Comum 22 · Incomum 55 · Raro 80 · Épico 105 · Único 130 · Lendário 155), até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, a matéria se perde. `oficio.py pede ...` diz a chance de cada categoria.
- consertar Martelo de Fenrir (i0926, 9/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- consertar Elmo de Fenrir (i0945, 9/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- consertar Malha de Fenrir (i0946, 7/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 2 de prata e 1 bloco de espera
- o conserto pago (`oficio.py consertar ITEM pago`): 2% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa 1 de prata), e um bloco de espera por peça (a cada 10 pontos ou parte): mandar consertar quatro peças leva quatro blocos
- ajustar (sob medida): grau 2; de 1 (Comum) a 5 blocos (Lendário) e um teste contra 22 + 6 por categoria
- jornal: 6 de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: oficial), até a jornada (2 blocos pagos por dia; hoje: 0) (`oficio.py jornal N`)

## A caça e a coleta
- **o Souto das Águas** (floresta, borda), a 2 blocos [`souto_das_aguas`] · caça: corça (há fartura), goblin (há fartura), javali (há fartura), lobo (sumiu), surucucu (há fartura), urso (há pouco, e sempre foi assim) · tira-se: madeira Comum (há fartura), erva Comum (há fartura)
- A sua mão: caça Leigo (0 blocos), coleta Leigo (0 blocos). O rastro: 2d20 + 5 contra 20 ou mais (o bicho arisco e o que rareou pedem mais; de noite, −4). A coleta: 2d20 + 6 (minério, madeira) ou + 5 (erva) contra 20, mais 8 por categoria, e o que rareou pede mais; o bloco que passa rende 1 de minério, 2 de madeira ou 1 de erva, e o que falha não rende.
- `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` (ida, N de procura, volta; N de 1 a 6, 2 se não disser) · `caca.py coletar BEM [ERMO] [blocos=N]` (N de 1 a 4)

## Os bichos daqui (o que todo mundo sabe; a frase inteira: `bichos.py ameaca ESPECIE`)
- corça (grau F, Comum, média, de 1 a 2) · goblin (grau F, Comum, pequeno, bando de 2 a 4, povo que veste peças: noturno) · javali (grau E, Comum, médio, sozinho: investida) · surucucu (grau D, Incomum, média, sozinha: bote, veneno) · urso (grau D, Incomum, grande, sozinho: agarra)

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata
- Branca trata ferida (2 de prata e um remédio; um tratamento por dia)
- Dulce trata ferida (2 de prata e um remédio; um tratamento por dia)

## O encanto
Mão de encanto: Leigo (22 blocos de runas)

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Penha das Rosas: 2 blocos; perigosa · FECHADA (a horda da toca do Souto das Águas)
- para Várzea da Névoa: 3 blocos; de assalto às vezes
- para Castro Real: 4 blocos; de assalto às vezes (você já andou nela)

**O que a gente daqui lembra de você:**
- Branca (parente): confia em você (+5); sorri ao ver você — é do meu sangue; Fenrir pagou o favor: trouxe-a a Coval do Vento e ficou de guarda enquanto ela tratava os feridos da horda; Aceitou a forja da casa com Danano; Fenrir lhe deve um favor, que ela cobra quando quiser

**O ranking da semana 41** (fama e peças): 1. Drastum (386) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 10

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f17 · o bando da toca cresce em Coval do Vento
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa
- f02 · o bando da toca cresce em Penha das Rosas (chegou ao fim)

**Notícias que chegaram aqui** (as mais novas):
- Dia 286 (de Ponte da Cruz): dizem que gilelina conta da história: no ano 644, morre Dimas (de peste); Gilão assume a casa dos Valedel.
- Dia 285 (de Pedra Verde): dizem que celinia conta da história: no ano 888, o inverno da fome em Coval do Vento: o povo come a semente.
- Dia 283 (de Vale do Corvo): Isabel conta da história: no ano 857, morre Vicente (de uma flecha na estrada); Beatriz assume a casa dos Astolan.
- Dia 280 (de Pinhal do Ferro): dizem que helena conta da história: no ano 731, morre Graça (de uma flecha na estrada); Eulália assume a casa dos Astolan.
- Dia 279 (de Ribeira do Lobo): dizem que dizem que Drastum é agora O Pé Mais Andado (as estradas andadas: 9)
- Dia 278 (de Pedra Verde): dizem que celinia conta da história: no ano 710, morre Alarino (caçando na serra); Raul assume a casa dos Astasal.

## Perguntas abertas
1. A COLETA (o seu pedido: pensar em coleta). Daqui, o Souto das Águas fica a 2 blocos (a borda da floresta): madeira Comum e erva Comum, com fartura. A sua mão de coleta é Leiga (0 blocos): cada bloco é um teste, perto de 8 em 10 passam (a madeira rende 2, a erva 1); a mão sobe com os blocos. No Souto andam goblins em fartura (bando de 2 a 4, de noite), javali, surucucu (veneno) e urso. Branca ainda não disse que basta.  **a)** vai ao Souto com Branca, de dia (ela colhe erva para os remédios; dois juntos), 4 blocos de coleta por saída, e volta à vila para dormir · **b)** vai sozinho, de dia; Branca fica tratando na vila, com Dulce · **c)** fica na bancada da vila (12 de prata por dia) até Branca dizer que basta; a coleta fica para Ribeira (as Grutas do Vento e o Brejo do Ferro)
2. O QUE COLHER (se for ao Souto)  **a)** madeira Comum (2 por bloco que passa; a loja paga uns 1 por unidade) · **b)** erva Comum (1 por bloco; Branca usa para remédio, e a runa de ofício numa ferramenta Comum pede 2 de erva da categoria dela) · **c)** metade de cada

## SÓ O MESTRE
- a contagem no Souto das Águas: corça 78/80 · goblin 24/27 · javali 39/40 · lobo 0/12 · surucucu 8/8 · urso 3/3 · acaso 3% por bloco
- talento e dom de Branca: Prodígio em forja, Lerdo em coleta, Lerdo em comércio, Jeitoso em cura, Lerdo em alquimia, Lerdo em encanto, Lerdo em verde
- talento e dom de Lino: Jeitoso em peso, Jeitoso em forja, Prodígio em cura, Lerdo em verde
- talento e dom de Dulce: Jeitoso em fio, Jeitoso em haste, Lerdo em peso, Lerdo em forja, Lerdo em alquimia, Lerdo em encanto, Lerdo em arcano, Lerdo em pacto
- talento e dom de Ferorada: Jeitoso em fio, Jeitoso em haste, Jeitoso em arcano
- talento e dom de Herania: Jeitoso em haste, Lerdo em tiro, Lerdo em couro, Jeitoso em comércio
- talento e dom de Fenrir: Jeitoso em forja (já aparece), Jeitoso em coleta, Lerdo em arcano · inclinação do jogador: forja · segunda inclinação: encanto
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a toca dos goblins no Souto das Águas: 24 goblins (teto 16), o capataz goblin de pé, com o xamã goblin · fome 0 · tesouro: 133 de prata, 9 de comida (`caca.py sair souto_das_aguas alvo=toca`)
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra e o Livro da Chuva de Brasa · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Coval do Vento a Penha das Rosas: 0; a estrada de Várzea da Névoa a Coval do Vento: 0; a estrada de Castro Real a Coval do Vento: 0
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 6, desfecho) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 6, desfecho) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 2, barrada) · f08 a corrida da Liga do Sino Rachado (passo 6, desfecho) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 6, desfecho) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 4) · f13 Fome da Serra, o que dorme (passo 1) · f14 o herdeiro do erro (passo 2) · f15 a guerra dos Astolan (passo 2) · f16 o herdeiro do erro (passo 3) · f17 a horda da toca do Souto das Águas (passo 4) · f18 a horda da toca do Souto das Águas (passo 2)
- a pauta do diretor (o que pode entrar em cena hoje): a horda da toca do Souto das Águas (passo 4, a 0 estrada(s) daqui, toca gente dele) · as luzes das Ruínas do Urso (passo 4, a 1 estrada(s) daqui) · o herdeiro do erro (passo 2, a 1 estrada(s) daqui)
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Aerion: a Mana Curta P 80m, a Mira Firme Ap 10m, o Pé de Lebre Ap 10m · Alba: a Riposta P 80m · Drastum: a Teima P 80m, o Tranco de Luta P 80m, a Riposta Ad 30m · Ernesto: a Mão no Rito P 80m, o Golpe de Voto P 80m, o Penhor P 80m · Mushag: o Manter à Distância P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Nynena: o Tranco de Luta P 80m, a Sanha P 80m · Simão: a Mão de Reparo P 80m, a Têmpera Certa P 80m, o Risco do Talho P 80m (ao todo, 134 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (de Ferord), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- a conta do dom desperto do personagem: graus 1, grave 1, obra3 1
- O Couro Mais Cortado (as feridas graves vividas): Veseleu
- O Pé Mais Andado (as estradas andadas): Drastum
- classes: os feitos tortos deste mundo: tres_feras, tres_noites, sem_mestre, tres_covas, coracao_serpe, fome_longa, noite_escura, mil_blocos, peste_vivida, mentira_reino, morte_volta, sangue_dado
- classes: pedidos selados perto de abrir: Danano (3: recado), Serafina (2: caca)
- o fio: o mestre Constança · erro guerra · o inimigo Iria (1/1), relógio 3/6 · a próxima chave: feito
- no chão em Coval do Vento (soltas; quem fica com elas entra por evento): i0494 Arco de Nororão · i0495 Adaga de Nororão · i0496 Armadura de couro de Nororão
- o estado está inteiro.
