# MESA · turno 55 · Dia 183, entardecer (16h) · outono

## Você
**Fenrir**, nível 5 · PV 121/121 · 30 de prata · em Castro Real
Corpo: sem fome (fome 0) · sem sono (sono 0) · com forças (cansaço 0)
```
Fenrir (nível 5, mão de Iniciante) · PV 121/121 · fôlego 12 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Martelo de Fenrir: acerto +1,5 · 1d10 × 1 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 28 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · SEM PROTEÇÃO: cabeça
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0926 Martelo de Fenrir (Comum, 10/10) · EM USO, na mão · i0927 Couro de Fenrir (Comum, 10/10) · EM USO, no corpo
Carga: 4 de metal Comum, 2 de madeira Comum
Treino: forja: 50 blocos (Iniciante) · martelo: 40 blocos (Iniciante)
Do povo dos humanos, 17 anos: a medida de todos.
HABILIDADES (0 de 4 vagas): nenhuma ainda (a árvore, o mestre, a lição, o estalo, o livro, o legado, a classe)
BUILD: 2 ponto(s) livre(s); da mão: o Peso 2, a Forja 2; vagas 0 de 4; nenhum nó
CORPO: Força 65 (+6), Agilidade 45 (+4), Vigor 60 (+6)
MENTE: Inteligência 48 (+4), Sabedoria 52 (+5), Percepção 50 (+5)
PRESENÇA: Carisma 47 (+4), Astúcia 42 (+4), Empatia 49 (+4)
ESPÍRITO: Vontade 50 (+5), Sorte 52 (+5), Afinidade 70 (+7)
NÍVEL 5 · 0 de 100 de experiência (hoje 0 de 100) · ordem do par: nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)
PISTA: Erarina fala do Guarda-Linha (Comum): «30 dias de guarda ou 5 lutas defendendo um lugar de povo ou 8 lutas de verdade vencidas»
**O fio** (`fio.py ver`): 0 de 5 camadas · Boskul em Castro Real conheceu gente do seu sangue, e lembra

## Aqui
**Castro Real** · comida no lugar: 17.218 · há cama
Quem está aqui: Fernão (o ferreiro; conserta e vende o que forja), Branca (cura ferida e colhe erva), Danano (aprende o ofício da casa), Rute (da taverna; sabe de tudo o que se conta), Guiomar (cura ferida e colhe erva), Erarina (da guarda de Castro Real), Teresa (caça no ermo e vende o couro), Serafina (caça no ermo e vende o couro), Genoveva (criança da casa), Gruskek (cura ferida e colhe erva), Rogrin (aprende o ofício da casa), Mateus (mercador; compra e vende, e leva carga pela estrada), Boskul (o mais velho do lugar; sabe das histórias antigas)

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, que vale 6 blocos (um dia) a contar de quando se paga; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar com uma arma: esforço pesado; a maestria sobe aos 40, 160, 500, 1.500 blocos (`ato.py treinar N ARMA`)
- descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Castro Real** · 367 de povo · a loja tem 1.431 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo); o seu Carisma: 1% a menos

| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| comida | 17.218 | 1,13 (× 1,13) | 10 por 13 | 6 por 10 |  |
| lenha | 3.968 | 0,83 (× 0,83) | 10 por 10 | 4 por 10 |  |
| carvão | 220 | 2,00 (× 1,00) | 10 por 23 | 11 por 10 |  |
| sal | 212 | 3,06 (× 1,02) | 10 por 35 | 17 por 10 |  |
| pano | 102 | 5,19 (× 1,04) | 1 por 6 | 3 por 1 |  |
| remédio | 50 | 8,39 (× 1,05) | 1 por 10 | 4 por 1 |  |
| ferramenta | 53 | 12,23 (× 1,02) | 1 por 14 | 7 por 1 |  |
| metal Comum | 104 | 3,09 (× 1,03) | 10 por 35 | 17 por 10 | 4 |
| couro Comum | 109 | 2,01 (× 1,01) | 10 por 23 | 11 por 10 |  |
| osso Comum | 61 | 0,95 (× 0,95) | 10 por 11 | 5 por 10 |  |
| madeira Comum | 216 | 2,02 (× 1,01) | 10 por 23 | 11 por 10 | 2 |
| erva Comum | 112 | 1,98 (× 0,99) | 10 por 23 | 11 por 10 |  |
| metal Incomum | 17 | 18,70 (× 1,04) | 1 por 21 | 10 por 1 |  |
| couro Incomum | 20 | 11,49 (× 0,96) | 1 por 13 | 6 por 1 |  |
| osso Incomum | 3 | 10,49 (× 1,75) | 1 por 13 | 5 por 1 |  |
| madeira Incomum | 36 | 12,12 (× 1,01) | 1 por 14 | 7 por 1 |  |
| erva Incomum | 17 | 12,47 (× 1,04) | 1 por 14 | 7 por 1 |  |

**A magia** (as poções até a Rara; a água benta; a peçonha):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| poção de Mana Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de guarda Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de fúria Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| água benta | 15 | 1,82 (× 0,61) | 10 por 26 | 9 por 10 |  |

**A prateleira** (peças do Livro de Itens; o preço é o de tabela, menos o desgaste; a arma vale pela matéria que leva, e a armadura pelo que cobre). A loja está farta: tem 10 peças Comuns além das 16 que ela quer ter e 2 peças Incomuns além das 4 que ela quer ter:
- novas, a 8 de prata cada (Comum): i0154 elmo de couro Comum · i0156 elmo de malha Comum
- novas, a 10 de prata cada (Comum): i0147 adaga Comum · i0162 amuleto Comum · i0163 amuleto Comum · i0854 adaga Comum · i0906 adaga Comum
- novas, a 30 de prata cada (Comum): i0148 espada Comum · i0149 maça Comum · i0150 machado Comum · i0151 lança Comum · i0152 arco Comum · i0153 armadura de couro Comum · i0155 armadura de malha Comum · i0157 escudo Comum · i0164 varinha Comum · i0165 símbolo Comum · i0166 Cartilha do arcano · i0675 lança Comum · i0681 espada Comum · i0750 espada Comum · e mais 4
- novas, a 50 de prata cada (Comum): i0891 Alabarda de Ferord
- novas, a 180 de prata cada (Incomum): i0158 espada Incomum · i0159 lança Incomum · i0160 armadura de couro Incomum · i0161 escudo Incomum
- novas, a 240 de prata cada (Incomum): i0901 Besta de Ferord
- novas, a 300 de prata cada (Incomum): i0892 Montante de Ferord

**As suas peças** (o que a loja paga: 40% do valor; 20% a menos por peça igual que ela já tem, e por peça da mesma categoria além das que quer ter; a que está em uso não se vende sem guardar): i0926 Martelo de Fenrir (Comum, 10/10) EM USO: 1 · i0927 Couro de Fenrir (Comum, 10/10) EM USO: 0

Negociar não gasta bloco: `mercado.py comprar BEM N` · `mercado.py vender BEM N|tudo` · `mercado.py vender tudo` (a cesta: um troco só) · `mercado.py comprar ITEM` · `mercado.py vender ITEM` · `mercado.py preco BEM N` (só olha)

## A oficina
**Castro Real:** forja de vila (+1) · conserta, pago, até o Raro
Mão: forja Iniciante (50 blocos de bancada; Treinado aos 150)
Preparo (+2 cada, na obra que ele alcança): receita: até o Comum · ajudante: não há · fogo: até o Incomum · bigorna: até o Incomum
Ferramentas (somam na Lei do Valor): martelo de forja: nenhum (forjar ferramenta martelo CATEGORIA), +0 · tenaz: nenhuma (forjar ferramenta tenaz CATEGORIA), +0
Matéria na carga: 4 de metal Comum, 2 de madeira Comum

**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria e a chance antes de abrir):
- forjar (a LEI DO VALOR: a soma decide a categoria): escolhe-se a peça e a matéria que entra; os blocos vêm da matéria (Comum 1, Incomum 3, Raro 9); do Épico para cima, a matéria Rara e um núcleo (Épico 27, Único 81, Lendário 243 blocos). A peça sai na maior categoria cuja CD a soma alcança (Comum 22 · Incomum 55 · Raro 80 · Épico 105 · Único 130 · Lendário 155), até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, a matéria se perde. `oficio.py pede ...` diz a chance de cada categoria.
- o conserto pago (`oficio.py consertar ITEM pago`): 2% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa 1 de prata), e um bloco de espera por peça (a cada 10 pontos ou parte): mandar consertar quatro peças leva quatro blocos
- ajustar (sob medida): grau 1; de 1 (Comum) a 6 blocos (Lendário) e um teste contra 22 + 6 por categoria
- jornal: 3 de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: aprendiz), até a jornada (2 blocos pagos por dia; hoje: 0) (`oficio.py jornal N`)

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata
- Branca trata ferida (2 de prata e um remédio; um tratamento por dia)
- Guiomar trata ferida (2 de prata e um remédio; um tratamento por dia)
- Gruskek trata ferida (2 de prata e um remédio; um tratamento por dia)
- o santuário (+1): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)

## A botica e as poções
**Castro Real:** panela (+0) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

De outros povos, aqui: Gruskek (do povo dos anões), Rogrin (do povo dos anões), Boskul (do povo dos meio-orcs).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Ribeira da Névoa: 4 blocos; de assalto às vezes
- para Castro Branco: 4 blocos; perigosa
- para Várzea da Névoa: 4 blocos; de assalto às vezes
- para Coval do Vento: 4 blocos; de assalto às vezes

**O que a gente daqui lembra de você:**
- Fernão (pai/mãe): confia em você (+4); abraça você — é do meu sangue
- Branca (parente): gosta de você (+2) — é do meu sangue
- Danano (irmão/irmã): gosta de você (+2); sorri ao ver você — é do meu sangue

**O ranking da semana 27** (fama e peças): 1. Drastum (385) · 2. Nynena (338) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f15 · os recrutadores levam os moços em Vale do Corvo
- f08 · a guilda junta gente em Penha das Rosas (chegou ao fim)
- f05 · a casa junta aliados em Pedra Verde (chegou ao fim)
- f07 · gente some de noite em Vale do Corvo (barrada)
- f12 · luzes nas ruínas de noite em Penha das Rosas

**Notícias que chegaram aqui** (as mais novas):
- Dia 181 (de Coval do Vento): Drastum cumpriu a missão de Coval do Vento: matar 3 lobos no Souto das Águas
- Dia 181 (de Castro Branco): Nynena cumpriu a missão de Castro Branco: matar 3 ursos nas Grutas do Vento
- Dia 180 (de Ponte da Cruz): dizem que gilelina conta da história: no ano 1194, começa a guerra do Trigo de 1194: os Orirena contra os Astolan; Vale do Corvo é saqueado.
- Dia 178 (de Penha das Rosas): Jorarino, aventureiro, a Liga do Sino Rachado, morreu no pórtico (descendo das Ruínas do Urso)
- Dia 178 (de Penha das Rosas): Quirino, aventureiro, a Liga do Sino Rachado, morreu no pórtico (descendo das Ruínas do Urso)
- Dia 178 (de Vale do Corvo): Os recrutadores levam os moços em Vale do Corvo (Cecília morreu)

## Perguntas abertas
1. O entardecer em Castro Real (16h): o que Fenrir faz primeiro?  **a)** fica na forja com Fernão e faz a primeira obra com o metal da carga (4 metal, 2 madeira Comum) · **b)** vai à taverna da Rute ouvir Boskul, o mais velho, que conheceu gente do seu sangue · **c)** procura a guarda Erarina e pergunta pelo Guarda-Linha
2. Os pontos da BUILD (2 livres, mais 2 da mão só da forja): onde vão?  **a)** tudo na forja: o Olho de Matéria, a Têmpera Certa e a Liga Dura (+3 de soma da obra e uma técnica) · **b)** os 2 da forja no Olho e na Têmpera; os 2 livres guardados para a árvore do Peso (a luta), que mostro quando pedir · **c)** guarda os 4 até ver as outras árvores

## SÓ O MESTRE
- talento e dom de Fernão: Lerdo em forja, Lerdo em coleta, Prodígio em cura, Lerdo em alquimia, Lerdo em encanto, Lerdo em manha
- talento e dom de Branca: Prodígio em forja, Lerdo em coleta, Lerdo em comércio, Jeitoso em cura, Lerdo em alquimia, Lerdo em encanto, Lerdo em verde
- talento e dom de Danano: Lerdo em coleta (já aparece), Jeitoso em comércio, Jeitoso em encanto, Jeitoso em manha, Lerdo em fé, Jeitoso em verde, Dom em cura (escondido)
- talento e dom de Rute: Lerdo em haste, Lerdo em peso, Jeitoso em alquimia, Lerdo em encanto, Lerdo em manha, Jeitoso em fé, Lerdo em verde
- talento e dom de Guiomar: Jeitoso em tiro, Jeitoso em couro, Jeitoso em alquimia, Jeitoso em encanto, Jeitoso em fé, Jeitoso em verde
- talento e dom de Erarina: Lerdo em couro, Jeitoso em encanto
- talento e dom de Teresa: Lerdo em peso, Jeitoso em forja, Lerdo em encanto, Prodígio em pacto
- talento e dom de Serafina: Negado em coleta, Lerdo em comércio, Prodígio em alquimia, Prodígio em manha, Jeitoso em arcano, Jeitoso em verde
- talento e dom de Genoveva: Prodígio em verde, Jeitoso em pacto
- talento e dom de Gruskek: Negado em tiro, Jeitoso em alquimia, Lerdo em arcano, Jeitoso em pacto
- talento e dom de Rogrin: Lerdo em fio, Jeitoso em peso, Lerdo em manha, Lerdo em verde, Jeitoso em pacto
- talento e dom de Mateus: Lerdo em alquimia, Lerdo em manha, Jeitoso em pacto
- talento e dom de Boskul: Jeitoso em haste, Jeitoso em couro, Lerdo em coleta, Lerdo em cura, Lerdo em encanto
- talento e dom de Fenrir: Jeitoso em forja, Jeitoso em coleta, Lerdo em arcano · inclinação do jogador: forja · segunda inclinação: encanto
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra e o Livro da Chuva de Brasa · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Ribeira da Névoa a Castro Real: 0; a estrada de Castro Real a Castro Branco: 0; a estrada de Várzea da Névoa a Castro Real: 0; a estrada de Castro Real a Coval do Vento: 0
- os laços: os amigos do peito: Fernão
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 3) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 6, desfecho) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 2, barrada) · f08 a corrida da Liga do Sino Rachado (passo 6, desfecho) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 5) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 2) · f13 Fome da Serra, o que dorme (passo 0) · f14 o herdeiro do erro (passo 0) · f15 a guerra dos Astolan (passo 2) · f16 o herdeiro do erro (passo 0)
- a pauta do diretor (o que pode entrar em cena hoje): a falta de sal de Castro Branco (passo 5, a 1 estrada(s) daqui) · a horda da toca do Souto das Águas (passo 3, a 2 estrada(s) daqui) · a guerra dos Astolan (passo 2, a 2 estrada(s) daqui, andou nesta semana)
- dois fatos que não tocam o personagem (para a cena): dizem que Ferord é agora O Pé Mais Andado (as estradas andadas: 9) · As estradas fecham para o exército em Vale do Corvo
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Aerion: a Mana Curta P 80m, a Mira Firme Ap 10m, o Pé de Lebre Ap 10m · Alba: a Riposta P 80m · Drastum: a Teima P 80m, o Tranco de Luta P 80m, a Riposta Ad 30m · Ernesto: a Mão no Rito P 80m, o Golpe de Voto P 80m, o Penhor P 80m · Mushag: o Manter à Distância P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Nynena: o Tranco de Luta P 80m, a Sanha P 80m · Simão: a Mão de Reparo P 80m, a Têmpera Certa P 80m, o Risco do Talho P 80m (ao todo, 140 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (de Ferord), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- O Couro Mais Cortado (as feridas graves vividas): Veseleu
- O Pé Mais Andado (as estradas andadas): Ferord
- classes: os feitos tortos deste mundo: tres_feras, tres_noites, sem_mestre, tres_covas, coracao_serpe, fome_longa, noite_escura, mil_blocos, peste_vivida, mentira_reino, morte_volta, sangue_dado
- classes: pedidos selados perto de abrir: Branca (2: visita), Danano (2: recado)
- o fio: o mestre Constança · erro guerra · o inimigo Iria (1/1), relógio 0/6 · a próxima chave: lembra
- no chão em Castro Real (soltas; quem fica com elas entra por evento): i0656 Lança de Sara · i0657 Malha de Sara
- o estado está inteiro.
