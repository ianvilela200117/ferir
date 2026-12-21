# MESA · turno 74 · Dia 238, tarde (12h) · outono

## Você
**Fenrir**, nível 6 · PV 121/121 · 4 de prata · em Castro Real
Corpo: sem fome (fome 2) · sem sono (sono 1) · com forças (cansaço 0)
```
Fenrir (nível 6, mão de Iniciante) · PV 121/121 · fôlego 12 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Martelo de Fenrir: acerto +1,5 · 1d10 × 1 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 25 · proteção: cabeça 1 · tronco 1 · braços 1 · pernas 1
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i0926 Martelo de Fenrir (Comum, 9/10) · EM USO, na mão · i0927 Couro de Fenrir (Comum, 10/10) · na guarda · i0928 martelo de forja Comum (10/10) · ferramenta, na carga · afinada · fagulha · i0929 tenaz Comum (10/10) · ferramenta, na carga · fagulha · recobro · i0945 Elmo de Fenrir (Comum, 9/10) · EM USO, na cabeça · i0946 Malha de Fenrir (Comum, 7/10) · EM USO, no corpo · Leve · Couraça 5% · i0986 Tenaz de Fenrir (Incomum, 20/20) · ferramenta, na carga
Carga: 1 de madeira Comum, 2 de tocha, 1 de remédio
Treino: forja: 154 blocos (Treinado) · martelo: 40 blocos (Iniciante) · comércio: 4 dias de negócio (Leigo)
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 17 anos: a medida de todos.
HABILIDADES (3 de 4 vagas): **A Têmpera Certa** Aprendiz, 10 de 20 marcas (de dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **O Ajuste Fino** Aprendiz, 10 de 20 marcas · **O Malho Quente** Iniciante, 4 de 7 marcas (calor até 2: prumo 0)
BUILD: 2 ponto(s) livre(s); vagas 3 de 4; nós: o Olho de Matéria, a Têmpera Certa, a Liga Dura, a Batida Firme, a Guarda de Bigorna, o Ajuste Fino
CORPO: Força 65 (+6), Agilidade 45 (+4), Vigor 60 (+6)
MENTE: Inteligência 48 (+4), Sabedoria 52 (+5), Percepção 52 (+5)
PRESENÇA: Carisma 47 (+4), Astúcia 42 (+4), Empatia 49 (+4)
ESPÍRITO: Vontade 50 (+5), Sorte 52 (+5), Afinidade 70 (+7)
NÍVEL 6 · 60 de 100 de experiência (hoje 0 de 100) · subida posta: Percepção +1 · ordem do par: nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Iniciante · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
PISTA: Inácio fala do Temperador (Incomum): «a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre»
**O fio** (`fio.py ver`): 2 de 5 camadas · só quem forja uma peça Rara ou melhor lê o que o mestre Constança deixou escrito na obra

## Aqui
**Castro Real** · comida no lugar: 40.840 · há cama
Quem está aqui: Branca (cura ferida e colhe erva), Danano (aprende o ofício da casa), Rute (da taverna; sabe de tudo o que se conta), Guiomar (cura ferida e colhe erva), Serafina (caça no ermo e vende o couro), Genoveva (criança da casa), Gruskek (cura ferida e colhe erva), Mateus (mercador; compra e vende, e leva carga pela estrada), Boskul (o mais velho do lugar; sabe das histórias antigas)

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, que vale 6 blocos (um dia) a contar de quando se paga; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar com uma arma: esforço pesado; a maestria sobe aos 40, 160, 500, 1.500 blocos (`ato.py treinar N ARMA`)
- descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Castro Real** · 367 de povo · a loja tem 1.354 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo); o seu Carisma: 1% a menos

| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| comida | 40.840 | 0,73 (× 0,73) | 10 por 9 | 4 por 10 |  |
| lenha | 3.323 | 0,91 (× 0,91) | 10 por 11 | 5 por 10 |  |
| carvão | 223 | 1,99 (× 0,99) | 10 por 23 | 11 por 10 |  |
| sal | 219 | 3,01 (× 1,00) | 10 por 34 | 17 por 10 |  |
| pano | 107 | 5,07 (× 1,01) | 1 por 6 | 3 por 1 |  |
| remédio | 51 | 8,31 (× 1,04) | 1 por 10 | 4 por 1 | 1 |
| ferramenta | 53 | 12,23 (× 1,02) | 1 por 14 | 7 por 1 |  |
| metal Comum | 91 | 3,30 (× 1,10) | 10 por 38 | 19 por 10 |  |
| couro Comum | 107 | 2,03 (× 1,01) | 10 por 23 | 11 por 10 |  |
| osso Comum | 57 | 0,98 (× 0,98) | 10 por 12 | 5 por 10 |  |
| madeira Comum | 221 | 2,00 (× 1,00) | 10 por 23 | 11 por 10 | 1 |
| erva Comum | 109 | 2,01 (× 1,01) | 10 por 23 | 11 por 10 |  |
| metal Incomum | 19 | 17,69 (× 0,98) | 1 por 20 | 10 por 1 |  |
| couro Incomum | 14 | 13,74 (× 1,14) | 1 por 16 | 8 por 1 |  |
| osso Incomum | 5 | 8,13 (× 1,35) | 1 por 10 | 4 por 1 |  |
| madeira Incomum | 34 | 12,47 (× 1,04) | 1 por 14 | 7 por 1 |  |
| erva Incomum | 21 | 11,22 (× 0,93) | 1 por 13 | 6 por 1 |  |

**A magia** (as poções até a Rara; a água benta; a peçonha):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| poção de Mana Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de guarda Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de fúria Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| água benta | 13 | 1,95 (× 0,65) | 10 por 29 | 9 por 10 |  |

**A descida** (a tocha arde um bloco na masmorra):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| tocha | 0 | 3,00 (× 3,00) | não há | 17 por 10 | 2 |

**A prateleira** (peças do Livro de Itens; o preço é o de tabela, menos o desgaste; a arma vale pela matéria que leva, e a armadura pelo que cobre). A loja está farta: tem 13 peças Comuns além das 16 que ela quer ter e 2 peças Incomuns além das 4 que ela quer ter:
- novas, a 8 de prata cada (Comum): i0154 elmo de couro Comum · i0156 elmo de malha Comum
- novas, a 10 de prata cada (Comum): i0147 adaga Comum · i0162 amuleto Comum · i0163 amuleto Comum · i0854 adaga Comum · i0906 adaga Comum
- novas, a 30 de prata cada (Comum): i0148 espada Comum · i0149 maça Comum · i0150 machado Comum · i0151 lança Comum · i0152 arco Comum · i0153 armadura de couro Comum · i0155 armadura de malha Comum · i0157 escudo Comum · i0164 varinha Comum · i0165 símbolo Comum · i0166 Cartilha do arcano · i0675 lança Comum · i0681 espada Comum · i0750 espada Comum · e mais 6
- novas, a 50 de prata cada (Comum): i0891 Alabarda de Ferord
- novas, a 180 de prata cada (Incomum): i0158 espada Incomum · i0159 lança Incomum · i0160 armadura de couro Incomum · i0161 escudo Incomum
- novas, a 240 de prata cada (Incomum): i0901 Besta de Ferord
- novas, a 300 de prata cada (Incomum): i0892 Montante de Ferord
- i0934 espada Comum (5/10): 27 de prata

**As suas peças** (o que a loja paga: 40% do valor; 20% a menos por peça igual que ela já tem, e por peça da mesma categoria além das que quer ter; a que está em uso não se vende sem guardar): i0926 Martelo de Fenrir (Comum, 9/10) EM USO: 0 · i0927 Couro de Fenrir (Comum, 10/10): 0 · i0945 Elmo de Fenrir (Comum, 9/10) EM USO: 0 · i0946 Malha de Fenrir (Comum, 7/10) EM USO: 0

Negociar não gasta bloco: `mercado.py comprar BEM N` · `mercado.py vender BEM N|tudo` · `mercado.py vender tudo` (a cesta: um troco só) · `mercado.py comprar ITEM` · `mercado.py vender ITEM` · `mercado.py preco BEM N` (só olha)

## A oficina
**Castro Real:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Treinado (154 blocos de bancada; Mestre aos 250 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: até o Comum · fogo: até o Incomum · bigorna: até o Incomum
Ferramentas (somam na Lei do Valor): martelo de forja: i0691 Martelo de Forja de Ferord (Incomum), +3 · tenaz: i0860 Terceira Tenaz de Ferord (Incomum), +3
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): prumo 1
Matéria na carga: 1 de madeira Comum

**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria e a chance antes de abrir):
- forjar (a LEI DO VALOR: a soma decide a categoria): escolhe-se a peça e a matéria que entra; os blocos vêm da matéria (Comum 1, Incomum 3, Raro 9); do Épico para cima, a matéria Rara e um núcleo (Épico 27, Único 81, Lendário 243 blocos). A peça sai na maior categoria cuja CD a soma alcança (Comum 22 · Incomum 55 · Raro 80 · Épico 105 · Único 130 · Lendário 155), até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, a matéria se perde. `oficio.py pede ...` diz a chance de cada categoria.
- consertar Martelo de Fenrir (i0926, 9/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- consertar Elmo de Fenrir (i0945, 9/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- consertar Malha de Fenrir (i0946, 7/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 2 de prata e 1 bloco de espera
- o conserto pago (`oficio.py consertar ITEM pago`): 2% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa 1 de prata), e um bloco de espera por peça (a cada 10 pontos ou parte): mandar consertar quatro peças leva quatro blocos
- ajustar (sob medida): grau 2; de 1 (Comum) a 5 blocos (Lendário) e um teste contra 22 + 6 por categoria
- jornal: 6 de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: oficial), até a jornada (2 blocos pagos por dia; hoje: 0) (`oficio.py jornal N`)

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata
- Branca trata ferida (2 de prata e um remédio; um tratamento por dia)
- Guiomar trata ferida (2 de prata e um remédio; um tratamento por dia)
- Gruskek trata ferida (2 de prata e um remédio; um tratamento por dia)
- o santuário (+1): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)

## A botica e as poções
**Castro Real:** panela (+0) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

De outros povos, aqui: Gruskek (do povo dos anões), Boskul (do povo dos meio-orcs).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ribeira da Névoa: 4 blocos; de assalto às vezes
- para Castro Branco: 4 blocos; perigosa (você já andou nela)
- para Várzea da Névoa: 4 blocos; de assalto às vezes
- para Coval do Vento: 4 blocos; de assalto às vezes

**O que a gente daqui lembra de você:**
- Branca (parente): gosta de você (+3) — é do meu sangue; Fenrir voltou da escada dos Vericor e contou como Fernão morreu
- Danano (irmão/irmã): gosta de você (+3); sorri ao ver você — é do meu sangue; Fenrir voltou da escada dos Vericor e contou como Fernão morreu
- Serafina: gosta de você (+1) — a conversa: ser a guarda de Castro Real, revezando o portão com a outra, com a espada que Fenrir forjou e as armas consertadas de graça (médio, ganhou)
- Gruskek: gosta de você (+1) — Fenrir veio ouvir dela no dia em que Rogrin foi embora
- Boskul: confia em você (+5) — Serafina o chamou para revezar o portão à noite, e ele aceitou; Fenrir abriu a forja e fez a espada da guarda antes de pedir: Boskul chamou a vila; a conversa: chamar a gente da vila à taverna para decidir juntos quem guarda Castro Real; a forja já está aberta, e Fenrir faz a espada da guarda (médio, ganhou)

**O ranking da semana 34** (fama e peças): 1. Drastum (385) · 2. Nynena (338) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f02 · o bando da toca cresce em Penha das Rosas
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f17 · o bando da toca cresce em Coval do Vento
- f15 · os recrutadores levam os moços em Vale do Corvo
- f08 · a guilda junta gente em Penha das Rosas (chegou ao fim)

**Notícias que chegaram aqui** (as mais novas):
- Dia 238 (de Coval do Vento): Drastum cumpriu a missão de Coval do Vento: matar 3 javalis no Souto das Águas
- Dia 236 (de Pedra Velha): Nynena cumpriu a missão de Pedra Velha: matar 3 lobos na Charneca dos Sinos
- Dia 235 (de Pedra Verde): Celinia conta da história: no ano 873, morre Iranado (de uma flecha na estrada); Dalva assume a casa dos Terigar.
- Dia 234 (de Pedra Velha): Erado conta da história: no ano 1134, o que sobrou de Vale da Bruma, saqueada no ano 1134 na guerra do Sal de 1133, e nunca mais erguida.
- Dia 228 (de Souto Negro): Vicente conta da história: no ano 1211, drastum, dos anões, achou o veio de ferro que fez a riqueza de Souto Negro: todo o reino sabe o nome.
- Dia 227 (de Penha das Rosas): A estrada fecha: a horda está nela em Penha das Rosas

## Perguntas abertas
1. Branca aceita o pedido (trabalhar com ele na forja da casa, para ela e Danano cuidarem da ferraria quando ele partir para se aprimorar), com um preço: qual?  **a)** um favor (ele cobra depois) · **b)** um prazo (fica para outro dia) · **c)** prata (o que ele pedir, dentro do justo) · **d)** desisto do pedido
2. O QUE VEM (Dia 238, 8h; 4 de prata; a forja em 154 blocos; a Tenaz de Fenrir saiu Incomum sem efeito: a Rara do fio não veio). A Rara pede sorte (7% aqui) ou mais soma: a forja de cidade de Ribeira (+1 sobre a de vila), ou a grande forja de Simão em Vale do Corvo (+2; o mestre ferreiro do reino; as estradas do Vale estão fechadas ao exército).  **a)** mais uma semana de jornada (uns 40 de prata) e outra tentativa aqui · **b)** juntar a prata e ir a Ribeira da Névoa forjar lá (4 blocos de estrada; Danano e Branca cuidam da forja) · **c)** juntar a prata e partir para se aprimorar com o mestre Simão em Vale do Corvo (longe; a guerra no caminho)

## SÓ O MESTRE
- talento e dom de Branca: Prodígio em forja, Lerdo em coleta, Lerdo em comércio, Jeitoso em cura, Lerdo em alquimia, Lerdo em encanto, Lerdo em verde
- talento e dom de Danano: Lerdo em coleta (já aparece), Jeitoso em comércio, Jeitoso em encanto, Jeitoso em manha, Lerdo em fé, Jeitoso em verde, Dom em cura (escondido)
- talento e dom de Rute: Lerdo em haste, Lerdo em peso, Jeitoso em alquimia, Lerdo em encanto, Lerdo em manha, Jeitoso em fé, Lerdo em verde
- talento e dom de Guiomar: Jeitoso em tiro, Jeitoso em couro, Jeitoso em alquimia, Jeitoso em encanto, Jeitoso em fé, Jeitoso em verde
- talento e dom de Serafina: Negado em coleta, Lerdo em comércio, Prodígio em alquimia, Prodígio em manha, Jeitoso em arcano, Jeitoso em verde
- talento e dom de Genoveva: Prodígio em verde, Jeitoso em pacto
- talento e dom de Gruskek: Negado em tiro, Jeitoso em alquimia, Lerdo em arcano, Jeitoso em pacto
- talento e dom de Mateus: Lerdo em alquimia, Lerdo em manha, Jeitoso em pacto
- talento e dom de Boskul: Jeitoso em haste, Jeitoso em couro, Lerdo em coleta, Lerdo em cura, Lerdo em encanto
- talento e dom de Fenrir: Jeitoso em forja (já aparece), Jeitoso em coleta, Lerdo em arcano · inclinação do jogador: forja · segunda inclinação: encanto
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra e o Livro da Chuva de Brasa · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Ribeira da Névoa a Castro Real: 0; a estrada de Castro Real a Castro Branco: 1; a estrada de Várzea da Névoa a Castro Real: 0; a estrada de Castro Real a Coval do Vento: 0
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 5) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 6, desfecho) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 2, barrada) · f08 a corrida da Liga do Sino Rachado (passo 6, desfecho) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 6, desfecho) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 3) · f13 Fome da Serra, o que dorme (passo 0) · f14 o herdeiro do erro (passo 1) · f15 a guerra dos Astolan (passo 2) · f16 o herdeiro do erro (passo 3) · f17 a horda da toca do Souto das Águas (passo 1)
- a pauta do diretor (o que pode entrar em cena hoje): a horda da toca do Souto das Águas (passo 5, a 2 estrada(s) daqui) · o herdeiro do erro (passo 3, a 1 estrada(s) daqui) · as luzes das Ruínas do Urso (passo 3, a 2 estrada(s) daqui)
- dois fatos que não tocam o personagem (para a cena): Drastum cumpriu a missão de Coval do Vento: matar 3 javalis no Souto das Águas
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Aerion: a Mana Curta P 80m, a Mira Firme Ap 10m, o Pé de Lebre Ap 10m · Alba: a Riposta P 80m · Drastum: a Teima P 80m, o Tranco de Luta P 80m, a Riposta Ad 30m · Ernesto: a Mão no Rito P 80m, o Golpe de Voto P 80m, o Penhor P 80m · Mushag: o Manter à Distância P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Nynena: o Tranco de Luta P 80m, a Sanha P 80m · Simão: a Mão de Reparo P 80m, a Têmpera Certa P 80m, o Risco do Talho P 80m (ao todo, 137 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (de Ferord), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- a conta do dom desperto do personagem: graus 1, grave 1
- O Couro Mais Cortado (as feridas graves vividas): Veseleu
- O Pé Mais Andado (as estradas andadas): Ferord
- classes: os feitos tortos deste mundo: tres_feras, tres_noites, sem_mestre, tres_covas, coracao_serpe, fome_longa, noite_escura, mil_blocos, peste_vivida, mentira_reino, morte_volta, sangue_dado
- classes: pedidos selados perto de abrir: Branca (3: visita), Danano (3: recado)
- o fio: o mestre Constança · erro guerra · o inimigo Iria (1/1), relógio 3/6 · a próxima chave: feito
- no chão em Castro Real (soltas; quem fica com elas entra por evento): i0656 Lança de Sara · i0657 Malha de Sara
- o estado está inteiro.
