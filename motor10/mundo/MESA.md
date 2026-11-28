# MESA · turno 20 · Dia 59, manhã (8h) · primavera

## Você
**Ferord**, nível 5 · PV 111/111 · 6 de prata · em Vale do Corvo
Corpo: sem fome (fome 3) · sem sono (sono 1) · com forças (cansaço 0)
```
Ferord (nível 5, mão de Iniciante) · PV 111/111 · fôlego 11 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Martelo Incomum de Ferord: acerto +5,75 · 1d10 × 3 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 29,5 · proteção: cabeça 1 · tronco 3 · braços 3 · pernas 3
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0659 Couro de Ferord (Comum, 10/10) · na guarda · i0660 Elmo de Ferord (Comum, 10/10) · EM USO, na cabeça · i0677 Martelo Incomum de Ferord (Incomum, 20/20) · EM USO, na mão · o crítico é 19/11 (o de antes: o que nasceu, nasceu) · i0682 Jogo de Forja de Ferord (Comum, 10/10) · ferramenta, na carga · afinada · i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0701 Tenaz de Ferord (Comum, 10/10) · ferramenta, na carga · afinada · i0713 Segunda Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · i0731 Malha de Ferord (Incomum, 20/20) · EM USO, no corpo
Carga: 1 de metal Comum, 1 de madeira Comum, 2 de comida (`ato.py comer carga` come da sua comida)
Treino: forja: 204 blocos (Treinado) · martelo: 54 blocos (Iniciante) · comércio: 8 dias de negócio (Leigo)
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 20 anos: a medida de todos.
HABILIDADES (0 de 6 vagas): nenhuma ainda (a primeira nasce em cena: o mestre, a lição, o estalo, o livro, o legado; a classe, na fase 4)
NÍVEL 5 · 0 de 100 de experiência (hoje 0 de 100) · ordem do par: nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco

## Aqui
**Vale do Corvo** · comida no lugar: 109.535 · há cama
Quem está aqui: Gilela (o senhor de Vale do Corvo; manda na terra e na guarda), Hilda (da casa dos Orirena; herdeiro do nome), Nuno (o capitão da guarda de Vale do Corvo), Leandro (lavra a terra), Cecília (da guarda de Vale do Corvo), Herorino (da guarda de Vale do Corvo), Pedro (criança da casa), Osoro (da guarda de Vale do Corvo), Simão (o mestre ferreiro da capital; faz a peça de núcleo para quem traz), Tomé (o ferreiro; conserta e vende o que forja), Urko (o coureiro; curte o couro e faz armadura dele), Graça (mercador; compra e vende, e leva carga pela estrada), Fausto (mercador; compra e vende, e leva carga pela estrada), Selina (mercador; compra e vende, e leva carga pela estrada), Moninho (da taverna; sabe de tudo o que se conta), Tisso (da taverna; sabe de tudo o que se conta) e mais 25

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, e a sua está paga até o Dia 59, noite (20h); cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar com uma arma: esforço pesado; a maestria sobe aos 40, 160, 500, 1.500 blocos (`ato.py treinar N ARMA`)
- descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Vale do Corvo** · 4.058 de povo · a loja tem 17.507 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo)

| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| comida | 109.535 | 1,49 (× 1,49) | 10 por 17 | 8 por 10 | 2 |
| lenha | 30.579 | 1,00 (× 1,00) | 10 por 11 | 5 por 10 |  |
| carvão | 2.445 | 2,00 (× 1,00) | 10 por 22 | 11 por 10 |  |
| sal | 2.448 | 2,99 (× 1,00) | 10 por 33 | 17 por 10 |  |
| pano | 1.225 | 4,98 (× 1,00) | 1 por 6 | 2 por 1 |  |
| remédio | 612 | 7,98 (× 1,00) | 1 por 9 | 4 por 1 |  |
| ferramenta | 616 | 11,93 (× 0,99) | 1 por 14 | 7 por 1 |  |
| metal Comum | 1.089 | 3,17 (× 1,06) | 10 por 35 | 18 por 10 | 1 |
| couro Comum | 1.330 | 1,91 (× 0,96) | 10 por 22 | 11 por 10 |  |
| osso Comum | 610 | 1,00 (× 1,00) | 10 por 12 | 5 por 10 |  |
| madeira Comum | 2.448 | 1,99 (× 1,00) | 10 por 22 | 11 por 10 | 1 |
| erva Comum | 1.225 | 1,99 (× 1,00) | 10 por 22 | 11 por 10 |  |
| metal Incomum | 201 | 18,08 (× 1,00) | 1 por 20 | 10 por 1 |  |
| couro Incomum | 205 | 11,94 (× 0,99) | 1 por 14 | 7 por 1 |  |
| osso Incomum | 105 | 5,90 (× 0,98) | 1 por 7 | 3 por 1 |  |
| madeira Incomum | 416 | 11,85 (× 0,99) | 1 por 14 | 7 por 1 |  |
| erva Incomum | 205 | 11,94 (× 0,99) | 1 por 14 | 7 por 1 |  |

**A magia** (as poções até a Rara; a água benta; a peçonha):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| poção de cura Comum | 62 | 5,95 (× 0,99) | 1 por 7 | 3 por 1 |  |
| antídoto Comum | 24 | 5,57 (× 0,93) | 1 por 7 | 3 por 1 |  |
| poção de Mana Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de guarda Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de fúria Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de vigília Comum | 6 | 8,55 (× 1,42) | 1 por 10 | 4 por 1 |  |
| poção de quebra-maldição Comum | 17 | 5,08 (× 0,85) | 1 por 6 | 3 por 1 |  |
| poção de cura Incomum | 7 | 43,34 (× 1,20) | 1 por 50 | 25 por 1 |  |
| antídoto Incomum | 5 | 29,90 (× 0,83) | 1 por 35 | 17 por 1 |  |
| poção de Mana Incomum | 1 | 36,00 (× 1,00) | 1 por 57 | 17 por 1 |  |
| poção de guarda Incomum | 1 | 36,00 (× 1,00) | 1 por 57 | 17 por 1 |  |
| poção de fúria Incomum | 1 | 36,00 (× 1,00) | 1 por 57 | 17 por 1 |  |
| poção de vigília Incomum | 1 | 51,28 (× 1,42) | 1 por 80 | 25 por 1 |  |
| poção de quebra-maldição Incomum | 4 | 25,64 (× 0,71) | 1 por 31 | 14 por 1 |  |
| antídoto Raro | 1 | 216,00 (× 1,00) | 1 por 337 | 105 por 1 |  |
| poção de Mana Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 105 por 1 |  |
| poção de guarda Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 105 por 1 |  |
| poção de fúria Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 105 por 1 |  |
| poção de quebra-maldição Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 105 por 1 |  |
| água benta | 60 | 3,02 (× 1,01) | 10 por 35 | 17 por 10 |  |

**A descida** (a tocha arde um bloco na masmorra):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| tocha | 1.220 | 1,00 (× 1,00) | 10 por 12 | 5 por 10 |  |

**A prateleira** (peças do Livro de Itens; o preço é o de tabela, menos o desgaste; a arma vale pela matéria que leva, e a armadura pelo que cobre). A loja está farta: tem 19 peças Comuns além das 23 que ela quer ter:
- novas, a 8 de prata cada (Comum): i0038 elmo de couro Comum · i0040 elmo de malha Comum
- novas, a 10 de prata cada (Comum): i0031 adaga Comum · i0055 amuleto Comum · i0056 amuleto Comum · i0071 gazua Comum · i0072 gazua Comum · i0661 adaga Comum · i0670 adaga Comum · i0704 adaga Comum · i0714 adaga Comum · i0721 adaga Comum
- novas, a 30 de prata cada (Comum): i0032 espada Comum · i0033 maça Comum · i0034 machado Comum · i0035 lança Comum · i0036 arco Comum · i0037 armadura de couro Comum · i0039 armadura de malha Comum · i0041 escudo Comum · i0057 varinha Comum · i0058 símbolo Comum · i0059 Cartilha do arcano · i0061 talismã Comum · i0065 Breviário da fé · i0066 Folhas do verde · e mais 15
- novas, a 50 de prata cada (Comum): i0060 cajado Comum
- novas, a 45 de prata cada (Incomum): i0050 elmo de malha Incomum
- novas, a 60 de prata cada (Incomum): i0062 amuleto Incomum · i0073 gazua Incomum
- novas, a 180 de prata cada (Incomum): i0042 espada Incomum · i0043 lança Incomum · i0044 armadura de couro Incomum · i0045 escudo Incomum · i0046 machado Incomum · i0047 arco Incomum · i0049 armadura de malha Incomum · i0063 varinha Incomum · i0064 símbolo Incomum · i0067 Tratado do fogo
- novas, a 300 de prata cada (Incomum): i0048 montante Incomum · i0069 cajado Incomum
- novas, a 360 de prata cada (Raro): i0068 amuleto Raro · i0074 gazua Rara
- novas, a 1.080 de prata cada (Raro): i0051 espada Rara · i0052 arco Raro · i0053 armadura de malha Rara · i0054 escudo Raro

**As suas peças** (o que a loja paga: 40% do valor; 20% a menos por peça igual que ela já tem, e por peça da mesma categoria além das que quer ter; a que está em uso não se vende sem guardar): i0659 Couro de Ferord (Comum, 10/10): 0 · i0660 Elmo de Ferord (Comum, 10/10) EM USO: 0 · i0677 Martelo Incomum de Ferord (Incomum, 20/20) EM USO: 96 · i0731 Malha de Ferord (Incomum, 20/20) EM USO: 46

Negociar não gasta bloco: `mercado.py comprar BEM N` · `mercado.py vender BEM N|tudo` · `mercado.py vender tudo` (a cesta: um troco só) · `mercado.py comprar ITEM` · `mercado.py vender ITEM` · `mercado.py preco BEM N` (só olha)

## A oficina
**Vale do Corvo:** grande forja (+3) · conserta, pago, até o Único
Mão: forja Treinado (204 blocos de bancada; Mestre aos 250 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Incomum · ajudante: não há · fogo: até o Raro · bigorna: até o Raro
Ferramentas (somam na Lei do Valor): martelo de forja: i0691 Martelo de Forja de Ferord (Incomum), +3 · tenaz: i0713 Segunda Tenaz de Ferord (Incomum), +3
A sua receita (a ferramenta que nasce com efeitos escolhe por ela, na hora): tenaz: prumo, afinada, fagulha
Matéria na carga: 1 de metal Comum, 1 de madeira Comum

**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria e a chance antes de abrir):
- forjar (a LEI DO VALOR: a soma decide a categoria): escolhe-se a peça e a matéria que entra; os blocos vêm da matéria (Comum 1, Incomum 3, Raro 9); do Épico para cima, a matéria Rara e um núcleo (Épico 27, Único 81, Lendário 243 blocos). A peça sai na maior categoria cuja CD a soma alcança (Comum 22 · Incomum 55 · Raro 80 · Épico 105 · Único 130 · Lendário 155), até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, a matéria se perde. `oficio.py pede ...` diz a chance de cada categoria.
- o conserto pago (`oficio.py consertar ITEM pago`): 2% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa 1 de prata), e um bloco de espera por peça (a cada 10 pontos ou parte): mandar consertar quatro peças leva quatro blocos
- ajustar (sob medida): grau 2; de 1 (Comum) a 6 blocos (Lendário) e um teste contra 22 + 6 por categoria
- jornal: 6 de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: oficial), até a jornada (2 blocos pagos por dia; hoje: 0) (`oficio.py jornal N`)

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata
- Fábio sabe luz, cura, bênção, amparo: ensina a 6 de prata por bloco, até 2 blocos por dia · cura
- Nara sabe luz, seta, escudo, prender, lança de fogo: ensina a 10 de prata por bloco, até 2 blocos por dia
- Hurgar sabe luz, cura, bênção, castigo, amparo: ensina a 6 de prata por bloco, até 2 blocos por dia · cura
- Jonas sabe luz, seta, escudo, lança de fogo, prender: ensina a 6 de prata por bloco, até 2 blocos por dia
- Rodrigo sabe luz, seta, escudo, lança de fogo, prender: ensina a 6 de prata por bloco, até 2 blocos por dia
- Jorarino sabe luz, cura, bênção, castigo, amparo: ensina a 6 de prata por bloco, até 2 blocos por dia · cura
- Sancho trata ferida (2 de prata e um remédio; um tratamento por dia)
- o santuário (+3): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)

## A botica e as poções
**Vale do Corvo:** botica de cidade (+2) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

## O encanto
**Vale do Corvo:** oficina de runas (+2) · faz-se foco e amuleto (`encanto.py pede amuleto Comum`) e grava-se feitiço em peça (`encanto.py gravar ITEM FEITICO`)

De outros povos, aqui: Urko (do povo dos meio-orcs), Moninho (do povo dos pequeninos), Tisso (do povo dos pequeninos), Hurgar (do povo dos anões), Braggok (do povo dos meio-orcs), Tarvok (do povo dos anões), Taskar (do povo dos anões), Fupo (do povo dos pequeninos), Mushag (do povo dos meio-orcs), Taskin (do povo dos anões).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Castro do Sal: 2 blocos; tranquila (você já andou nela)
- para Várzea da Névoa: 4 blocos; tranquila

**O que a gente daqui lembra de você:**
- Simão: gosta de você (+1) — Ferord, ferreiro de Pedra Velha, veio à grande forja conhecer o mestre e a bigorna da capital; pediu trabalho de oficial

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0023 · trazer 1 de comida a Alba · 10 de prata · prazo: Dia 65 · de Alba · contra uma frente
- m0030 · limpar a toca dos goblins do Souto das Águas, até não sobrar goblin ali · 52 de prata · prazo: Dia 72 · de Nuno · contra uma frente
- m0031 · acabar com a ambição dos Astolan · 265 de prata · prazo: Dia 84 · de Alba · contra uma frente

**O ranking da semana 9** (fama e peças): 1. Drastum (355) · 2. Taskin (326) · 3. Nynena (324) · 4. Mirys (164) · 5. Ernesto (119) · você: 10

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f09 · o rio baixa em Pedra Verde
- f05 · a casa junta aliados em Pedra Verde
- f10 · o sal some da feira em Castro Branco
- f08 · a guilda junta gente em Penha das Rosas
- f04 · o dragão é visto sobre o lugar em Ribeira do Lobo

**Notícias que chegaram aqui** (as mais novas):
- Dia 59 (de Pedra Verde): Um senhor rival morre de repente em Pedra Verde
- Dia 59 (de Pedra Verde): O gado morre de sede em Pedra Verde
- Dia 59 (de Pedra Verde): Celinia conta da história: no ano 817, morre Joreu (afogado na travessia); Irene assume a casa dos Valedel.
- Dia 55 (de Souto Negro): Os sumiços da Charneca dos Sinos acabou: o dono dela caiu.
- Dia 53 (de Castro Branco): O mercador de sal não vem mais em Castro Branco
- Dia 53 (de Souto Negro): Vicente conta da história: no ano 577, morre Clara (à traição, por um parente); Zélia assume a casa dos Astasal.

## Perguntas abertas
1. A Malha de Ferord saiu Incomum (17 e 4 no dado: soma 62, na grande forja), sem efeito (faltaram 2 para o primeiro); com ela, a proteção do corpo foi de 0,7 a 3 (a Defesa caiu 3). Ferord está em Vale do Corvo, com 6 de prata; a forja em 204 blocos. E agora?  **a)** fica na capital: trabalha na grande forja (a jornada paga igual; aqui a forja soma +3) e junta para o elmo de malha Incomum (1 de metal Incomum, 18) · **b)** volta a Pedra Velha (4 blocos de estrada, por Castro do Sal) e à oficina da Filipa · **c)** fica e pede ao mestre Simão que o ensine (o teste de fala: pedido médio; jeito manso, passa 57% e nunca ofende; jeito firme, passa 40% e ofende 23%)
2. O quadro da capital: limpar os goblins de uma masmorra até o chefe do fundo (52 de prata, até o Dia 72, de Nuno, o capitão da guarda); acabar com a ambição dos Astolan (265 de prata, até o Dia 84). No leilão: o Arco da Última Noite e a Acha da Promessa (de Taskin) e o Martelo do Lobo (de Nynena). E Ferord?  **a)** nenhuma missão por agora · **b)** pergunta ao Nuno o que há na masmorra dos goblins, antes de decidir · **c)** toma a missão dos goblins
3. O MORPHEUS (fora do jogo: o jogador perguntou se o Mestre consegue ser 'tipo um Morpheus de Overgeared'). A proposta: a VOZ (todo fato que o jogador tem direito de saber chega como mensagem entre colchetes, com as janelas da peça, da missão e da ficha; os números saem do script; o oculto segue oculto) e a MISSÃO OCULTA (o pedido de confiança de cada pessoa com nome e o segredo de alguns lugares, tirados da semente e selados antes de achados; abrem quando a confiança e o feito batem; a janela diz o quê, o prazo, a paga e o custo da falha; o prêmio segue a tabela de valor). Entra?  **a)** a voz já, no próximo turno; a missão oculta desenhada, construída e medida junto com a fase 4 (as classes), porque é por ela que chegam as chaves secretas das classes · **b)** a voz já; a missão oculta só depois da fase 5 · **c)** só a voz
4. A missão que faltou no turno: m0023, levar 1 de comida a Alba (10 de prata, até o Dia 65, contra a frente de Pedra Verde: cumprida, ela recua um passo). Ferord carrega 2 de comida.  **a)** toma e entrega já · **b)** deixa no quadro
5. A EXPERIÊNCIA (fora do jogo; o Mestre errou a conta). No desenho, o Mestre disse que Ferord chegaria ao nível 10 perto do Dia 60 e ao 20 entre os Dias 115 e 190. Errou: a conta veio de um robô que forjava mais de uma obra por dia sem pagar o metal. A conta certa, pelo ritmo de verdade (400 rolagens): 1 obra Incomum a cada 10 dias (como dos Dias 40 a 59), nível 10 perto do Dia 308 e o 20 nunca; 1 por semana, Dia 233; a Incomum mais barata (a adaga, uns 22 de prata) a cada 3 dias, Dia 133 (o 20 no Dia 1336); 1 Incomum por dia, Dia 83 (o 20 no 489); a toca dos goblins e a caça no Souto das Águas, um dia sim outro não, Dia 73 (o 20 no 109). Missão do nível dele dá 40 (a m0023 daria 40 de 100). A fase 3 entra contando de hoje: Ferord nível 5, 0 de 100. Como fica?  **a)** fica assim: nível 5, 0 de 100, contando de hoje · **b)** conta desde o Dia 35 (quando o desenho foi aprovado): nível 6, 10 de 100 e 1 ponto em Força ou Vigor; o mundo também (Raul e Lesoril, +20 cada, pelas missões do Dia 40) · **c)** conta desde o Dia 1: nível 7, 0 de 100 e 2 pontos; o Mestre refaz a conta do mundo inteiro desde o Dia 1 (os rivais) antes de pôr · **d)** o Mestre mede de novo a experiência da obra para a economia de um ferreiro de verdade e traz a proposta, que só entra com a sua palavra
6. O PONTO DA FORJA: quando Ferord sobe de nível pela forja, o ponto vai a Força ou a Vigor. Sem ordem, fica "por pôr" e a MESA pergunta. Ferord tem Força 65 e Vigor 55; o martelo dele é pesado e pede Força 80 (cada 5 pontos que faltam tiram 1 do acerto). Que ordem fica?  **a)** Vigor: +2 de PV máximo a cada ponto (111 vira 113 no primeiro); o fôlego sobe 1 aos 60 · **b)** Força: o primeiro ponto já leva o acerto do martelo de +5,75 a +6,75; aos 70, +7 e a força do golpe de ×1,18 a ×1,21; aos 71, +8 e o golpe custa 2 de fôlego em vez de 3; aos 80, +9,25 e ×1,24 · **c)** nenhuma ordem: o Mestre pergunta a cada ponto

## SÓ O MESTRE
- nota: A forja segue a LEI DO VALOR desde o Dia 34 (REGRAS 7.3, 7.6, 7.14, 7.15; projeto/etapa_efeitos/LEI_DO_VALOR_juiz.txt) e, desde o Dia 37, a FAIXA da parte 2 (fase 1a; REGRAS 7.3: faltou 17 ou mais para a CD de cima, 0 efeito; 9 a 16, 1; 6 a 8, 2; 3 a 5, 3; 1 ou 2, 4; na categoria do teto, até 2; teto de efeitos 2/4/4/5/5/6/6/7, e a sobra vira cheio; os 12 efeitos de ferramenta, 7.14; só a ferramenta escolhe efeito até a fase 1b): a categoria dita é a da obra (a matéria; o núcleo do Épico para cima); a peça sai na maior CD que a soma alcança (22, 55, 80, 105, 130, 155), até o teto; a porta do degrau (mão de Treinado para subir acima da matéria). Ferord está em Vale do Corvo desde o Dia 54 (foi por Castro do Sal, sem encontro); conheceu o mestre Simão na grande forja (memória de Simão +1). A Malha de Ferord (i0731, Incomum, sem efeito; Dia 58, soma 62, na grande forja) está vestida no lugar do Couro (i0659). As ferramentas de Ferord: o Martelo de Forja de Ferord (i0691, Incomum, +3) no lugar do martelo; a Segunda Tenaz de Ferord (i0713, Incomum, sem efeito; nasceu no Dia 45, soma 58) no lugar da tenaz (+3): a soma da forja é 2d20 + 39; de reserva, a Tenaz de Ferord (i0701, Comum, afinada; Dia 39, soma 43) e o Jogo de Forja de Ferord (i0682, Comum, afinado) (a loja não negocia ferramenta). A receita dele: tenaz, prumo, afinada, fagulha. O que Ferord ouviu: Félix (Dia 1): as mesas de runas em Ribeira e Várzea da Névoa e a capital; o mestre Simão é o mestre ferreiro da capital. Erado (Dia 24): o Malho do Silêncio se perdeu nas Ruínas do Urso em 1210 (só o Mestre: no nível 3, Único). Félix (Dia 25): quem carrega as peças de nome. Pela vila (Dia 46): não há guilda de ferreiros que alguém daqui conheça; o único mestre de forja de nome é Simão, na grande forja de Vale do Corvo (no mundo, o único vivo com forja de Mestre); as guildas que se conhecem são de aventureiros (a Liga do Sino Rachado de Taskin, a Ordem da Raposa e a Mesa do Corvo Branco, na capital; a Guarda das Sete Pedras de Mirys, em Ribeira da Névoa; a Irmandade da Estrada, em Várzea da Névoa; a Companhia do Lobo Cinzento, pequena, ninguém daqui conhece). Só o Mestre, a crônica dos mestres ferreiros: Constança (Martelo da Aurora, Lendário, 493), Ninkel (Martelo do Rei Velho, Épico, 556), os anões da serra (Bordão da Serra, Mítico, 544), Borda (Gume do Inverno, Épico, 786), Urka (Martelo do Lobo, Lendário, 1049), Guiomar (Martelo da Fome, Épico, 1060); o Martelo do Rei Velho e o Martelo da Fome se perderam na Mina da Névoa. A frente f11 (o lobisomem da Charneca, centro em Souto Negro) está no passo 3 (Dia 36: mais um some de dentro de casa; a notícia chegou a Pedra Velha no Dia 37); Ferord sabe o relógio dela (investigou no Dia 37, 29 contra 26; o frentes.sabe cortava a chave pelo ponto e foi consertado nesse dia); a segunda investigação, no Dia 40, falhou (23 contra 26). A parte 2: o contrato é projeto/etapa_efeitos/DESENHO.md (as respostas do jogador em 12.1; as decisões do Mestre em 12.3); as fases 1a e 1b estão no motor (a faixa da forja, os efeitos de ferramenta e de luta; o martelo de Ferord fica com o critico_19); a fase 2 (as habilidades e a fala) está no motor desde o Dia 53 (entrada 2: a gente com nome tem as habilidades da vida; Ferord nenhuma); a fase 3 (os dons e o nível pela experiência, a resposta 3a) está em construção numa cópia, /home/user/ferir-3 (ramo local fase-3, de 3afa184), a juntar depois da revisão, com o estado.py entrada 3. O que Simão sabe (SÓ O MESTRE): a Mão de Reparo, Perito, de mestre (pode ensinar). A rotina de vários dias roda pelo condutor do Mestre (cópia em saidas/rotina_condutor.py.txt); desde o Dia 40 (o jogador: "melhorar habilidade enquanto isso"), o condutor com treino (saidas/rotina_treino_condutor.py.txt): 2 blocos pagos de forja e o terceiro bloco do dia no treino do martelo. Fora de Pedra Velha, o condutor do lugar (saidas/rotina_capital_condutor.py.txt): olha o lugar onde Ferord está; a missão que vence e o rival que vende e volta são rotina. Repor esta nota, uma só, depois de cada turno.py fecha, e rodar turno.py abre.
- nota: Dia 59, fora do jogo: o jogador perguntou se o Mestre consegue ser 'tipo um Morpheus de Overgeared'. O Mestre respondeu com a opinião e a proposta (a VOZ entre colchetes com as janelas; a MISSÃO OCULTA selada pela semente), que só entra se ele aprovar (pergunta 3; precedente: a proposta das guildas, Ferir 430). No turno 19 faltou nos FIOS a m0023 (comida a Alba, 10 de prata, Dia 65, contra f09): virou a pergunta 4. Defeito de mesa a consertar com os pendentes: a MESA de Vale do Corvo diz 'trabalhar (aprendiz): 3 de prata por bloco' (lê grau_oficio='aprendiz'), mas a paga real é a de oficial, 6 por bloco (eventos dos Dias 54 a 57); é da família do 'Mestre aos 375' da oficina.
- nota: (só o Mestre) o dom raro de quem já existe: Herarina (o Peito de Carvalho), Louado (o Peso da Mão), Rolko (o Olho de Liga) (a lista fica no `dons.py mestre todos`)
- nota: Dia 59, fora do jogo, a junção da fase 3 ao jogo: (1) a fase 3 entrou no save (estado.py entrada 3): Ferord nível 5 · 0 de 100; o vício o olho do fogo (forja); o dom raro de quem já existe (Herarina, Louado, Rolko) e o talento de Ferord ficam no SÓ O MESTRE. (2) Pergunta 1a: o metal Incomum custa 20 de prata, não 18 (o texto da pergunta ficou com o 18; ao jogador foi dito o certo): com 6 de prata, só a 1a pede mais um bloco de jornada antes da compra; com a 4a (+10 da m0023), compra no mesmo dia. (3) Pergunta 2c: a m0030 agora se lê "limpar a toca dos goblins do Souto das Águas, até não sobrar goblin ali" e se entrega pelo jogo (antes nunca se cumpria: o D5 da conferência); o que há na toca é do SÓ O MESTRE (a f02). (4) A nota de antes sobre "trabalhar (aprendiz): 3 de prata" estava errada: não é defeito. O `ato.py trabalhar` paga pelo grau de ofício (aprendiz, 3); a jornada da oficina paga pela mão (oficial, 6); as duas linhas da MESA dizem o certo. O "Mestre aos 375" era defeito e foi consertado (E5: "Mestre aos 250", com o talento). (5) A conta da experiência que o Mestre deu na resposta 3a do desenho estava errada (veio de um robô que forjava mais de uma obra por dia sem pagar o metal): a conta certa está na pergunta 5 e no REGRAS 31.1 (mundo/saidas/d59_ritmo_experiencia.txt, 400 rolagens; a conta para trás, mundo/saidas/d59_experiencia_para_tras.txt). (6) Na conversa, o Mestre disse que +1 de Força não mudava o acerto do martelo: errado. O martelo de Ferord é pesado e pede Força 80, e cada 5 pontos que faltam tiram 1 do acerto; a pergunta 6 diz os números do código. (7) A nota de cima, a que se repõe a cada fecha, ainda diz que a fase 3 está em construção em /home/user/ferir-3: ao repô-la, dizer "a fase 3 (os dons e o nível) está no motor desde o Dia 59 (entrada 3)" e tirar o caminho. (8) As perguntas 3 a 6 entraram fora do jogo; a lista do RETOMAR foi refeita pelo turno.lista_perguntas.
- talento e dom de Gilela: Lerdo em fio, Lerdo em tiro, Jeitoso em comércio, Jeitoso em arcano
- talento e dom de Hilda: Jeitoso em couro, Jeitoso em alquimia, Negado em encanto
- talento e dom de Nuno: Lerdo em haste, Lerdo em tiro, Lerdo em comércio, Lerdo em arcano
- talento e dom de Leandro: Lerdo em fio, Negado em haste, Negado em tiro, Jeitoso em comércio, Lerdo em alquimia, Jeitoso em manha, Prodígio em pacto
- talento e dom de Cecília: Lerdo em haste, Prodígio em fé
- talento e dom de Herorino: Jeitoso em haste, Prodígio em coleta, Jeitoso em comércio, Jeitoso em encanto, Lerdo em manha, Lerdo em arcano
- talento e dom de Pedro: Lerdo em fio, Lerdo em caça, Lerdo em coleta, Lerdo em comércio, Lerdo em encanto
- talento e dom de Osoro: Jeitoso em fio, Jeitoso em forja, Jeitoso em couro, Lerdo em fé
- talento e dom de Simão: Jeitoso em haste, Lerdo em couro, Jeitoso em coleta, Lerdo em alquimia, Jeitoso em arcano
- talento e dom de Tomé: Lerdo em peso, Prodígio em caça, Negado em alquimia
- talento e dom de Urko: Lerdo em haste, Jeitoso em forja, Negado em coleta, Negado em comércio, Lerdo em manha, Lerdo em verde, Lerdo em pacto
- talento e dom de Graça: Lerdo em fio, Prodígio em cura, Jeitoso em fé, Jeitoso em pacto
- talento e dom de Fausto: Prodígio em fio, Prodígio em tiro, Prodígio em cura, Lerdo em alquimia, Jeitoso em arcano
- talento e dom de Selina: Jeitoso em tiro, Lerdo em caça, Lerdo em manha
- talento e dom de Moninho: Lerdo em caça, Lerdo em comércio, Negado em encanto, Prodígio em manha, Negado em verde
- talento e dom de Tisso: Jeitoso em couro, Jeitoso em verde
- talento e dom de Águeda: Jeitoso em fio, Jeitoso em haste, Lerdo em coleta, Jeitoso em verde
- talento e dom de Sancho: Lerdo em tiro, Lerdo em alquimia
- talento e dom de Fábio: Jeitoso em haste, Lerdo em couro, Negado em fé
- talento e dom de Nara: Lerdo em haste, Jeitoso em peso, Lerdo em caça, Lerdo em manha
- talento e dom de Úrsula: Negado em fio, Negado em haste, Prodígio em manha (já aparece), Lerdo em fé
- talento e dom de Isabel: Jeitoso em cura, Jeitoso em encanto, Dom em arcano (escondido)
- talento e dom de Josefa: Negado em forja, Lerdo em pacto
- talento e dom de Alba: Prodígio em manha, Lerdo em pacto, Dom em manha (escondido)
- talento e dom de Petronila: Negado em haste, Jeitoso em couro, Lerdo em caça, Jeitoso em comércio, Lerdo em pacto
- talento e dom de Duarte: Prodígio em manha, Lerdo em arcano
- talento e dom de Hurgar: Lerdo em fio, Negado em couro, Lerdo em alquimia, Negado em manha, Jeitoso em arcano, Lerdo em verde
- talento e dom de Jonas: Lerdo em peso, Lerdo em tiro, Lerdo em coleta, Prodígio em comércio, Jeitoso em manha, Negado em verde
- talento e dom de Braggok: Jeitoso em forja, Jeitoso em couro, Prodígio em caça, Jeitoso em coleta, Lerdo em alquimia, Lerdo em manha, Jeitoso em verde
- talento e dom de Rodrigo: Lerdo em fio, Lerdo em tiro, Lerdo em forja, Jeitoso em cura, Lerdo em manha
- talento e dom de Sílvia: Jeitoso em fio, Jeitoso em haste, Lerdo em encanto, Lerdo em arcano, Dom em arcano (escondido)
- talento e dom de Laura: Lerdo em peso, Jeitoso em tiro, Lerdo em coleta, Lerdo em comércio, Jeitoso em alquimia, Lerdo em arcano, Jeitoso em fé
- talento e dom de Lourenço: Jeitoso em encanto, Lerdo em arcano, Lerdo em verde, Jeitoso em pacto, Dom em pacto (escondido)
- talento e dom de Vesanado: Lerdo em peso, Lerdo em encanto, Lerdo em manha, Prodígio em arcano, Lerdo em verde
- talento e dom de Tarvok: Jeitoso em fio, Lerdo em forja, Jeitoso em cura, Lerdo em manha, Jeitoso em fé
- talento e dom de Taskar: Jeitoso em tiro, Lerdo em couro, Prodígio em caça, Lerdo em arcano, Lerdo em verde
- talento e dom de Fupo: Lerdo em haste, Jeitoso em forja, Jeitoso em couro, Lerdo em coleta, Jeitoso em manha
- talento e dom de Jorarino: Prodígio em fio, Lerdo em tiro, Jeitoso em coleta, Lerdo em alquimia, Lerdo em encanto, Jeitoso em manha, Lerdo em arcano
- talento e dom de Mushag: Lerdo em forja, Prodígio em couro, Negado em coleta, Lerdo em verde, Lerdo em pacto
- talento e dom de Quirino: Lerdo em couro, Jeitoso em encanto
- talento e dom de Taskin: Jeitoso em fio, Negado em peso, Lerdo em tiro, Prodígio em comércio
- talento e dom de Ferord: Prodígio em fio, Lerdo em peso, Jeitoso em tiro, Jeitoso em forja (já aparece), Lerdo em cura, Jeitoso em alquimia, Jeitoso em arcano, Negado em pacto · inclinação do jogador: forja · segunda inclinação: encanto
- magia de Fábio: Mana 17 de 17 · a fé: Treinado (160 blocos) · sabe: luz, cura, bênção, amparo · foco: Símbolo de Fábio
- magia de Nara: Mana 19 de 19 · o arcano: Treinado (208 blocos) · sabe: luz, seta, escudo, prender, lança de fogo · foco: Cajado de Nara
- magia de Hurgar: Mana 14 de 14 · a fé: Iniciante (40 blocos) · sabe: luz, cura, bênção, castigo, amparo · foco: Símbolo de Hurgar
- magia de Jonas: Mana 16 de 16 · o arcano: Iniciante (40 blocos) · sabe: luz, seta, escudo, lança de fogo, prender · foco: Cajado de Jonas
- magia de Rodrigo: Mana 15 de 15 · o arcano: Iniciante (40 blocos) · sabe: luz, seta, escudo, lança de fogo, prender · foco: Cajado de Rodrigo
- magia de Jorarino: Mana 21 de 21 · a fé: Mestre (500 blocos) · sabe: luz, cura, bênção, castigo, amparo · foco: Símbolo de Jorarino
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a manha de Úrsula: Treinado (184 blocos); gazua: gazua Comum (Comum)
- a manha de Duarte: Iniciante (40 blocos); gazua: gazua Comum (Comum)
- a manha de Sílvia: Iniciante (40 blocos); gazua: gazua Incomum (Incomum)
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- o Brasa (dragão jovem da serra, grau C) nos Penhascos das Águas: PV 480 de 480 · dorme até o Dia 63 (vigília 29, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 497 de prata; as peças: O Gume do Inverno · a vila: Ribeira do Lobo (2 ataques, o último no Dia 29) (`dragoes.py covil penhascos_das_aguas`)
- os salteadores nas estradas daqui: a estrada de Vale do Corvo a Castro do Sal: 0; a estrada de Vale do Corvo a Várzea da Névoa: 0
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 2) · f03 os mortos da Cripta dos Miraves (passo 0) · f04 o dragão Brasa (passo 2) · f05 a ambição dos Astolan (passo 3) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 1) · f08 a corrida da Liga do Sino Rachado (passo 2) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 3) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 0) · f13 Fome da Serra, o que dorme (passo 0)
- a pauta do diretor (o que pode entrar em cena hoje): a seca de Pedra Verde (passo 4, a 2 estrada(s) daqui, andou nesta semana) · a ambição dos Astolan (passo 3, a 2 estrada(s) daqui, andou nesta semana) · o cartel de Selina (passo 1, a 0 estrada(s) daqui)
- dois fatos que não tocam o personagem (para a cena): O gado morre de sede em Pedra Verde · O dragão queima um campo em Ribeira do Lobo
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m · Aerion: a Mana Curta P 80m · Alba: a Riposta P 80m · Drastum: a Teima Ad 30m, o Tranco de Luta P 80m · Ernesto: a Mão no Rito P 80m · Jorarino: a Mana Curta P 80m · Louado: a Mana Curta P 80m · Mirys: o Corte Fundo P 80m, a Teima Ad 30m (ao todo, 78 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (aberto), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- o estado está inteiro.
