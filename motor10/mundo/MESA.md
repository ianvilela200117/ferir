# MESA · turno 63 · Dia 206, manhã (8h) · outono

## Você
**Fenrir**, nível 5 · PV 121/121 · 45 de prata · em Castro Branco
Corpo: sem fome (fome 3) · sem sono (sono 0) · com forças (cansaço 0)
```
Fenrir (nível 5, mão de Iniciante) · PV 121/121 · fôlego 12 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Martelo de Fenrir: acerto +1,5 · 1d10 × 1 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 25 · proteção: cabeça 1 · tronco 1 · braços 1 · pernas 1
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0926 Martelo de Fenrir (Comum, 10/10) · EM USO, na mão · i0927 Couro de Fenrir (Comum, 10/10) · na guarda · i0928 martelo de forja Comum (10/10) · ferramenta, na carga · afinada · fagulha · i0929 tenaz Comum (10/10) · ferramenta, na carga · fagulha · recobro · i0945 Elmo de Fenrir (Comum, 10/10) · EM USO, na cabeça · i0946 Malha de Fenrir (Comum, 10/10) · EM USO, no corpo · Leve · Couraça 5%
Carga: 2 de metal Comum, 2 de madeira Comum
Treino: forja: 110 blocos (Treinado) · martelo: 40 blocos (Iniciante) · comércio: 1 dia de negócio (Leigo)
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 17 anos: a medida de todos.
HABILIDADES (3 de 4 vagas): **A Têmpera Certa** Aprendiz, 10 de 20 marcas (de dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **O Ajuste Fino** Aprendiz, 10 de 20 marcas
BUILD: 1 ponto(s) livre(s); vagas 3 de 4; nós: o Olho de Matéria, a Têmpera Certa, a Liga Dura, a Batida Firme, a Guarda de Bigorna, o Ajuste Fino
CORPO: Força 65 (+6), Agilidade 45 (+4), Vigor 60 (+6)
MENTE: Inteligência 48 (+4), Sabedoria 52 (+5), Percepção 51 (+5)
PRESENÇA: Carisma 47 (+4), Astúcia 42 (+4), Empatia 49 (+4)
ESPÍRITO: Vontade 50 (+5), Sorte 52 (+5), Afinidade 70 (+7)
NÍVEL 5 · 90 de 100 de experiência (hoje 10 de 100) · ordem do par: nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
OFERTA DE CLASSE: o Malhador (Comum) · `classe.py ver` diz o que dá, custa e deixa · `classe.py aceita malhador` ou `recusa malhador`
PISTA: Inácio fala do Temperador (Incomum): «a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre»
PEDIDO: Fernão confia em você e pede: ir ver como estão as coisas em o pátio de dentro (até o Dia 229; paga 25 de prata)
**O fio** (`fio.py ver`): 2 de 5 camadas · só quem forja uma peça Rara ou melhor lê o que o mestre Constança deixou escrito na obra

## Aqui
**Castro Branco** · comida no lugar: 8.836 · não há cama: dorme-se no chão
Quem está aqui: Fernão (o ferreiro; conserta e vende o que forja), Erarina (da guarda de Castro Real), Teresa (caça no ermo e vende o couro), Selelina (o mais velho do lugar; sabe das histórias antigas), Gilo (aprende o ofício da casa), Louania (aprende o ofício da casa), Noémia (caça no ermo e vende o couro), Inês (tira o metal da pedra), Irene (aprende o ofício da casa)
Perto daqui: a Cripta dos Vericor, a 1 bloco. O que se sabe e como descer: `masmorra.py ver`.

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar com uma arma: esforço pesado; a maestria sobe aos 40, 160, 500, 1.500 blocos (`ato.py treinar N ARMA`)
- descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Castro Branco** · 110 de povo · a loja tem 232 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo); o seu Carisma: 1% a menos

| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| comida | 8.836 | 0,86 (× 0,86) | 10 por 10 | 5 por 10 |  |
| lenha | 1.091 | 0,87 (× 0,87) | 10 por 10 | 5 por 10 |  |
| carvão | 68 | 1,97 (× 0,99) | 10 por 23 | 11 por 10 |  |
| sal | 38 | 3,95 (× 1,32) | 10 por 47 | 22 por 10 |  |
| pano | 32 | 5,08 (× 1,02) | 1 por 6 | 2 por 1 |  |
| remédio | 18 | 7,66 (× 0,96) | 1 por 9 | 4 por 1 |  |
| ferramenta | 13 | 13,52 (× 1,13) | 1 por 16 | 7 por 1 |  |
| metal Comum | 42 | 2,66 (× 0,89) | 10 por 32 | 14 por 10 | 2 |
| couro Comum | 44 | 1,73 (× 0,87) | 10 por 21 | 9 por 10 |  |
| osso Comum | 11 | 1,22 (× 1,22) | 10 por 21 | 6 por 10 |  |
| madeira Comum | 112 | 1,54 (× 0,77) | 10 por 18 | 8 por 10 | 2 |
| erva Comum | 37 | 1,89 (× 0,94) | 10 por 23 | 10 por 10 |  |
| metal Incomum | 17 | 10,24 (× 0,57) | 1 por 12 | 5 por 1 |  |
| couro Incomum | 2 | 19,90 (× 1,66) | 1 por 26 | 10 por 1 |  |
| osso Incomum | 3 | 5,74 (× 0,96) | 1 por 7 | 3 por 1 |  |
| madeira Incomum | 16 | 9,95 (× 0,83) | 1 por 12 | 5 por 1 |  |
| erva Incomum | 7 | 10,64 (× 0,89) | 1 por 13 | 6 por 1 |  |

**A descida** (a tocha arde um bloco na masmorra):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| tocha | 33 | 1,00 (× 1,00) | 10 por 12 | 5 por 10 |  |

**A prateleira** (peças do Livro de Itens; o preço é o de tabela, menos o desgaste; a arma vale pela matéria que leva, e a armadura pelo que cobre). A loja está farta: tem 2 peças Comuns além das 7 que ela quer ter e 2 peças Incomuns além das 0 que ela quer ter:
- novas, a 8 de prata cada (Comum): i0251 elmo de couro Comum
- novas, a 10 de prata cada (Comum): i0247 adaga Comum · i0253 gazua Comum
- novas, a 30 de prata cada (Comum): i0248 lança Comum · i0249 arco Comum · i0250 armadura de couro Comum · i0252 escudo Comum · i0916 lança Comum
- novas, a 50 de prata cada (Comum): i0857 Alabarda de Ferord
- novas, a 180 de prata cada (Incomum): i0859 Machado de Ferord
- novas, a 240 de prata cada (Incomum): i0858 Besta de Ferord

**As suas peças** (o que a loja paga: 40% do valor; 20% a menos por peça igual que ela já tem, e por peça da mesma categoria além das que quer ter; a que está em uso não se vende sem guardar): i0926 Martelo de Fenrir (Comum, 10/10) EM USO: 10 · i0927 Couro de Fenrir (Comum, 10/10): 4 · i0945 Elmo de Fenrir (Comum, 10/10) EM USO: 1 · i0946 Malha de Fenrir (Comum, 10/10) EM USO: 7

Negociar não gasta bloco: `mercado.py comprar BEM N` · `mercado.py vender BEM N|tudo` · `mercado.py vender tudo` (a cesta: um troco só) · `mercado.py comprar ITEM` · `mercado.py vender ITEM` · `mercado.py preco BEM N` (só olha)

## A oficina
**Castro Branco:** bancada (+0) · conserta, pago, até o Incomum
Mão: forja Treinado (110 blocos de bancada; Mestre aos 250 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: não há · bigorna: não há
Ferramentas (somam na Lei do Valor): martelo de forja: i0928 martelo de forja Comum, +2 · tenaz: i0929 tenaz Comum, +1
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): fagulha, afinada +1, recobro
Matéria na carga: 2 de metal Comum, 2 de madeira Comum

**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria e a chance antes de abrir):
- forjar (a LEI DO VALOR: a soma decide a categoria): escolhe-se a peça e a matéria que entra; os blocos vêm da matéria (Comum 1, Incomum 3, Raro 9); do Épico para cima, a matéria Rara e um núcleo (Épico 27, Único 81, Lendário 243 blocos). A peça sai na maior categoria cuja CD a soma alcança (Comum 22 · Incomum 55 · Raro 80 · Épico 105 · Único 130 · Lendário 155), até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, a matéria se perde. `oficio.py pede ...` diz a chance de cada categoria.
- o conserto pago (`oficio.py consertar ITEM pago`): 2% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa 1 de prata), e um bloco de espera por peça (a cada 10 pontos ou parte): mandar consertar quatro peças leva quatro blocos
- ajustar (sob medida): grau 2; de 1 (Comum) a 5 blocos (Lendário) e um teste contra 22 + 6 por categoria
- jornal: 6 de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: oficial), até a jornada (2 blocos pagos por dia; hoje: 0) (`oficio.py jornal N`)

## A caça e a coleta
- **as Grutas do Vento** (caverna, interior), a 1 bloco [`grutas_do_vento`] · caça: ratazana (há fartura), urso (há pouco, e sempre foi assim), aranha-de-toca (é raro ver), trasgo (há pouco, e sempre foi assim) · tira-se: metal Comum (há fartura), metal Incomum (há fartura; pede mão de Iniciante), metal Raro (é coisa pouca, e sempre foi assim; pede mão de Treinado)
- A sua mão: caça Leigo (0 blocos), coleta Leigo (0 blocos). O rastro: 2d20 + 5 contra 20 ou mais (o bicho arisco e o que rareou pedem mais; de noite, −4). A coleta: 2d20 + 6 (minério, madeira) ou + 5 (erva) contra 20, mais 8 por categoria, e o que rareou pede mais; o bloco que passa rende 1 de minério, 2 de madeira ou 1 de erva, e o que falha não rende.
- `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` (ida, N de procura, volta; N de 1 a 6, 2 se não disser) · `caca.py coletar BEM [ERMO] [blocos=N]` (N de 1 a 4)

## Os bichos daqui (o que todo mundo sabe; a frase inteira: `bichos.py ameaca ESPECIE`)
- ratazana (grau F, Comum, pequena, bando de 3 a 6: matilha) · urso (grau D, Incomum, grande, sozinho: agarra) · aranha-de-toca (grau C, Raro, média, bando de 2 a 3: veneno) · trasgo (grau C, Raro, grande, sozinho: regenera)

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ribeira da Névoa: 3 blocos; de assalto às vezes
- para Castro Real: 4 blocos; perigosa (você já andou nela)

**O que a gente daqui lembra de você:**
- Fernão (pai/mãe): confia em você (+6); abraça você — é do meu sangue; Fenrir contou a ele o que ouviu de Gruskek e do preço na cabeça; Fenrir forjou o próprio martelo e a tenaz na bancada dele, as duas obras limpas
- Erarina: gosta de você (+1) — a conversa: vir com ele a Castro Branco buscar as ferramentas de Ferord: quer crescer para trazer peças melhores à vila (médio, ganhou)
- Teresa: gosta de você (+1) — a conversa: vir com ele a Castro Branco buscar as ferramentas de Ferord: quer crescer para trazer peças melhores à vila (médio, ganhou)

**O ranking da semana 30** (fama e peças): 1. Drastum (385) · 2. Nynena (338) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f17 · o bando da toca cresce em Coval do Vento
- f02 · o bando da toca cresce em Penha das Rosas
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f15 · os recrutadores levam os moços em Vale do Corvo
- f08 · a guilda junta gente em Penha das Rosas (chegou ao fim)

**Notícias que chegaram aqui** (as mais novas):
- Dia 206 (de Coval do Vento): O bando da toca cresce em Coval do Vento
- Dia 206 (de Castro do Sal): Ofélia conta da história: no ano 1152, a mina que dava ferro a Pinhal do Ferro, abandonada no ano 1152 quando o fundo desabou e o que morava embaixo subiu.
- Dia 205 (de Castro Real): Há preço na cabeça de alguém do lugar em Castro Real
- Dia 205 (de Castro Real): Boskul conta da história: no ano 1048, morre Celinino (à traição, por um parente); Catarina assume a casa dos Astasal.
- Dia 204: Selelina conta da história: no ano 577, morre Clara (à traição, por um parente); Zélia assume a casa dos Astasal.
- Dia 202 (de Coval do Vento): Nynena cumpriu a missão de Coval do Vento: matar 3 javalis no Souto das Águas

## Perguntas abertas
(nenhuma: o turno precisa abrir pelo menos duas antes de fechar)

**Respondido neste turno (cumprir antes de fechar):** Fernão aceita o pedido (vir com ele a Castro Branco buscar as ferramentas de Ferord: quer crescer para trazer peças melhores à vila), com um preço: qual? → c) prata (o que ele pedir, dentro do justo) · O PASSO A MAIS (Erarina e Teresa aceitaram bem, e cada uma dá um passo a mais). O que Fenrir pede além da estrada? → a) que desçam com ele à escada da Cripta dos Vericor, onde ficaram as outras ferramentas de Ferord (os 3 esqueletos)

## SÓ O MESTRE
- a contagem nas Grutas do Vento: ratazana 86/90 · urso 2/3 · aranha-de-toca 2/6 · trasgo 2/2 · acaso 3% por bloco
- junto do corpo de Louado nas Grutas do Vento (não muda de mão sozinho: quem fica com o quê entra por evento): 450 de prata
- talento e dom de Fernão: Lerdo em forja, Lerdo em coleta, Prodígio em cura, Lerdo em alquimia, Lerdo em encanto, Lerdo em manha
- talento e dom de Erarina: Lerdo em couro, Jeitoso em encanto
- talento e dom de Teresa: Lerdo em peso, Jeitoso em forja, Lerdo em encanto, Prodígio em pacto
- talento e dom de Selelina: Jeitoso em haste, Lerdo em coleta, Jeitoso em manha, Jeitoso em fé
- talento e dom de Gilo: Jeitoso em fio, Lerdo em fé, Lerdo em verde
- talento e dom de Louania: Jeitoso em peso, Jeitoso em forja, Jeitoso em encanto, Dom em encanto (escondido)
- talento e dom de Noémia: Lerdo em forja, Lerdo em encanto, Jeitoso em manha, Prodígio em fé
- talento e dom de Inês: Jeitoso em alquimia, Jeitoso em encanto, Lerdo em arcano, Prodígio em fé
- talento e dom de Irene: Lerdo em forja
- talento e dom de Fenrir: Jeitoso em forja (já aparece), Jeitoso em coleta, Lerdo em arcano · inclinação do jogador: forja · segunda inclinação: encanto
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a Cripta dos Vericor [cripta_dos_vericor]: 28 morando nas salas, o chefe do fundo vivo, 1058 de prata nas salas, alarme 0 (`masmorra.py mapa cripta_dos_vericor`)
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra e o Livro da Chuva de Brasa · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Ribeira da Névoa a Castro Branco: 0; a estrada de Castro Real a Castro Branco: 2
- os laços: os amigos do peito: Fernão
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 4) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 6, desfecho) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 2, barrada) · f08 a corrida da Liga do Sino Rachado (passo 6, desfecho) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 5) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 2) · f13 Fome da Serra, o que dorme (passo 0) · f14 o herdeiro do erro (passo 1) · f15 a guerra dos Astolan (passo 2) · f16 o herdeiro do erro (passo 3) · f17 a horda da toca do Souto das Águas (passo 1)
- a pauta do diretor (o que pode entrar em cena hoje): a falta de sal de Castro Branco (passo 5, a 0 estrada(s) daqui, toca gente dele) · o herdeiro do erro (passo 3, a 1 estrada(s) daqui, andou nesta semana) · a horda da toca do Souto das Águas (passo 1, a 2 estrada(s) daqui, andou nesta semana)
- dois fatos que não tocam o personagem (para a cena): O bando da toca cresce em Coval do Vento · Há preço na cabeça de alguém do lugar em Castro Real
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Aerion: a Mana Curta P 80m, a Mira Firme Ap 10m, o Pé de Lebre Ap 10m · Alba: a Riposta P 80m · Drastum: a Teima P 80m, o Tranco de Luta P 80m, a Riposta Ad 30m · Ernesto: a Mão no Rito P 80m, o Golpe de Voto P 80m, o Penhor P 80m · Mushag: o Manter à Distância P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Nynena: o Tranco de Luta P 80m, a Sanha P 80m · Simão: a Mão de Reparo P 80m, a Têmpera Certa P 80m, o Risco do Talho P 80m (ao todo, 140 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (de Ferord), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- a conta do dom desperto do personagem: graus 1
- O Couro Mais Cortado (as feridas graves vividas): Veseleu
- O Pé Mais Andado (as estradas andadas): Ferord
- classes: os feitos tortos deste mundo: tres_feras, tres_noites, sem_mestre, tres_covas, coracao_serpe, fome_longa, noite_escura, mil_blocos, peste_vivida, mentira_reino, morte_volta, sangue_dado
- classes: pedidos selados perto de abrir: Boskul (2: visita), Branca (2: visita), Danano (2: recado)
- o fio: o mestre Constança · erro guerra · o inimigo Iria (1/1), relógio 3/6 · a próxima chave: feito
- no chão em Castro Branco (soltas; quem fica com elas entra por evento): i0455 Martelo de Filipa · i0456 Armadura de couro de Filipa · i0691 Martelo de Forja de Ferord · i0860 Terceira Tenaz de Ferord
- o estado está inteiro.
