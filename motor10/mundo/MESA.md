# MESA · turno 81 · Dia 279, manhã (8h) · inverno

## Você
**Fenrir**, nível 8 · PV 124/124 · 7 de prata · em Vale do Corvo
Corpo: sem fome (fome 2) · sem sono (sono 1) · com forças (cansaço 0)
```
Fenrir (nível 8, mão de Iniciante) · PV 124/124 · fôlego 12 · 2 ações (a mais: 1 pelo dobro do fôlego)
  martelo Incomum: acerto +6,5 · 1d10 × 3 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 29 · proteção: cabeça 3 · tronco 3 · braços 3 · pernas 3
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i0926 Martelo de Fenrir (Comum, 9/10) · na guarda · i0927 Couro de Fenrir (Comum, 10/10) · na guarda · i0929 tenaz Comum (10/10) · ferramenta, na carga · fagulha · recobro · i0945 Elmo de Fenrir (Comum, 9/10) · na guarda · i0946 Malha de Fenrir (Comum, 7/10) · na guarda · Leve · Couraça 5% · i0986 Tenaz de Fenrir (Incomum, 20/20) · ferramenta, na carga · i1010 Martelo de Forja de Fenrir (Incomum, 20/20) · ferramenta, na carga · afinada · i1011 martelo de forja Incomum (20/20) · ferramenta, na carga · afinada · fagulha · prumo 1 · e mais 5
Carga: 2 de tocha, 1 de remédio
Treino: forja: 241 blocos (Treinado) · martelo: 40 blocos (Iniciante) · comércio: 9 dias de negócio (Leigo) · encanto: 22 blocos (Leigo)
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 17 anos: a medida de todos.
HABILIDADES (4 de 4 vagas): **A Têmpera Certa** Aprendiz, 10 de 20 marcas (de dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **O Ajuste Fino** Aprendiz, 10 de 20 marcas · **O Malho Quente** Aprendiz, 15 de 20 marcas (calor até 2: prumo 0) · **O Brio de Oficina** Adepto, 32 de 54 marcas
BUILD: 1 ponto(s) livre(s); vagas 4 de 4; nós: o Olho de Matéria, a Têmpera Certa, a Liga Dura, a Batida Firme, a Guarda de Bigorna, o Ajuste Fino, o Brio de Oficina
CORPO: Força 67 (+6), Agilidade 45 (+4), Vigor 61 (+6)
MENTE: Inteligência 48 (+4), Sabedoria 52 (+5), Percepção 54 (+5)
PRESENÇA: Carisma 47 (+4), Astúcia 42 (+4), Empatia 49 (+4)
ESPÍRITO: Vontade 50 (+5), Sorte 52 (+5), Afinidade 70 (+7)
NÍVEL 8 · 0 de 100 de experiência (hoje 0 de 100) · PONTOS POR PÔR: 1 (1 ponto em Força ou Vigor ou Percepção: `nivel.py poe ATRIBUTO`) · subida posta: Percepção +1, Força +1 · ordem do par: nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Aprendiz · para Firmada: o Malho Quente no Adepto; um feito de dureza 3 com a classe
PISTA: Inácio fala do Temperador (Incomum): «a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre»
**O fio** (`fio.py ver`): 2 de 5 camadas · só quem forja uma peça Rara ou melhor lê o que o mestre Constança deixou escrito na obra

## Aqui
**Vale do Corvo** · comida no lugar: 530.031 · há cama
Quem está aqui: Gilela (o senhor de Vale do Corvo; manda na terra e na guarda), Hilda (da casa dos Orirena; herdeiro do nome), Nuno (o capitão da guarda de Vale do Corvo), Leandro (lavra a terra), Herorino (da guarda de Vale do Corvo), Pedro (criança da casa), Osoro (da guarda de Vale do Corvo), Simão (o mestre ferreiro da capital; faz a peça de núcleo para quem traz), Tomé (o ferreiro; conserta e vende o que forja), Urko (o coureiro; curte o couro e faz armadura dele), Graça (mercador; compra e vende, e leva carga pela estrada), Fausto (mercador; compra e vende, e leva carga pela estrada), Selina (mercador; compra e vende, e leva carga pela estrada), Tisso (da taverna; sabe de tudo o que se conta), Águeda (da taverna; sabe de tudo o que se conta), Sancho (cura ferida e colhe erva) e mais 18

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, e a sua está paga até o Dia 280, madrugada (0h); cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar com uma arma: esforço pesado; a maestria sobe aos 40, 160, 500, 1.500 blocos (`ato.py treinar N ARMA`)
- descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Vale do Corvo** · 3.977 de povo · a loja tem 9.912 de prata (sem prata, ela não compra) · comprar custa 10% a mais · a loja paga 60% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo); o seu Carisma: 1% a menos

| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| comida | 530.031 | 0,67 (× 0,67) | 10 por 8 | 3 por 10 |  |
| lenha | 31.013 | 0,98 (× 0,98) | 10 por 11 | 5 por 10 |  |
| carvão | 2.399 | 1,99 (× 1,00) | 10 por 22 | 11 por 10 |  |
| sal | 2.393 | 3,00 (× 1,00) | 10 por 33 | 17 por 10 |  |
| pano | 1.197 | 4,99 (× 1,00) | 1 por 6 | 2 por 1 |  |
| remédio | 597 | 8,00 (× 1,00) | 1 por 9 | 4 por 1 | 1 |
| ferramenta | 597 | 12,00 (× 1,00) | 1 por 14 | 7 por 1 |  |
| metal Comum | 1.167 | 3,03 (× 1,01) | 10 por 34 | 17 por 10 |  |
| couro Comum | 1.409 | 1,84 (× 0,92) | 10 por 21 | 10 por 10 |  |
| osso Comum | 602 | 1,00 (× 1,00) | 10 por 11 | 5 por 10 |  |
| madeira Comum | 2.397 | 2,00 (× 1,00) | 10 por 22 | 11 por 10 |  |
| erva Comum | 1.200 | 1,99 (× 1,00) | 10 por 22 | 11 por 10 |  |
| metal Incomum | 196 | 18,13 (× 1,01) | 1 por 20 | 10 por 1 |  |
| couro Incomum | 197 | 12,06 (× 1,00) | 1 por 14 | 7 por 1 |  |
| osso Incomum | 99 | 6,01 (× 1,00) | 1 por 7 | 3 por 1 |  |
| madeira Incomum | 394 | 12,06 (× 1,00) | 1 por 14 | 7 por 1 |  |
| erva Incomum | 200 | 11,97 (× 1,00) | 1 por 14 | 7 por 1 |  |

**A magia** (as poções até a Rara; a água benta; a peçonha):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| poção de cura Comum | 59 | 6,03 (× 1,01) | 1 por 7 | 3 por 1 |  |
| antídoto Comum | 24 | 5,52 (× 0,92) | 1 por 7 | 3 por 1 |  |
| poção de Mana Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de guarda Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de fúria Comum | 1 | 6,00 (× 1,00) | 1 por 10 | 2 por 1 |  |
| poção de vigília Comum | 13 | 5,75 (× 0,96) | 1 por 7 | 3 por 1 |  |
| poção de quebra-maldição Comum | 15 | 5,35 (× 0,89) | 1 por 6 | 3 por 1 |  |
| poção de cura Incomum | 7 | 42,90 (× 1,19) | 1 por 49 | 24 por 1 |  |
| antídoto Incomum | 4 | 33,09 (× 0,92) | 1 por 39 | 18 por 1 |  |
| poção de Mana Incomum | 1 | 36,00 (× 1,00) | 1 por 57 | 17 por 1 |  |
| poção de guarda Incomum | 1 | 36,00 (× 1,00) | 1 por 57 | 17 por 1 |  |
| poção de fúria Incomum | 1 | 36,00 (× 1,00) | 1 por 57 | 17 por 1 |  |
| poção de vigília Incomum | 3 | 29,31 (× 0,81) | 1 por 36 | 16 por 1 |  |
| poção de quebra-maldição Incomum | 4 | 25,38 (× 0,71) | 1 por 30 | 14 por 1 |  |
| poção de Mana Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 104 por 1 |  |
| poção de guarda Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 104 por 1 |  |
| poção de fúria Rara | 1 | 216,00 (× 1,00) | 1 por 337 | 104 por 1 |  |
| água benta | 59 | 3,02 (× 1,01) | 10 por 35 | 17 por 10 |  |

**A descida** (a tocha arde um bloco na masmorra):
| bem | no lugar | preço do dia (× a base) | comprar | a loja paga | você carrega |
| --- | --- | --- | --- | --- | --- |
| tocha | 1.197 | 1,00 (× 1,00) | 10 por 12 | 5 por 10 | 2 |

**A prateleira** (peças do Livro de Itens; o preço é o de tabela, menos o desgaste; a arma vale pela matéria que leva, e a armadura pelo que cobre). A loja está farta: tem 88 peças Comuns além das 23 que ela quer ter e 3 peças Incomuns além das 15 que ela quer ter:
- novas, a 8 de prata cada (Comum): i0038 elmo de couro Comum · i0040 elmo de malha Comum
- novas, a 10 de prata cada (Comum): i0031 adaga Comum · i0055 amuleto Comum · i0056 amuleto Comum · i0071 gazua Comum · i0072 gazua Comum · i0661 adaga Comum · i0670 adaga Comum · i0704 adaga Comum · i0714 adaga Comum · i0721 adaga Comum · i0824 adaga Comum · i0848 adaga Comum · i0902 adaga Comum · i0909 adaga Comum · e mais 2
- novas, a 30 de prata cada (Comum): i0032 espada Comum · i0033 maça Comum · i0034 machado Comum · i0035 lança Comum · i0036 arco Comum · i0037 armadura de couro Comum · i0039 armadura de malha Comum · i0041 escudo Comum · i0057 varinha Comum · i0058 símbolo Comum · i0059 Cartilha do arcano · i0061 talismã Comum · i0065 Breviário da fé · i0066 Folhas do verde · e mais 76
- novas, a 50 de prata cada (Comum): i0060 cajado Comum
- novas, a 45 de prata cada (Incomum): i0050 elmo de malha Incomum
- novas, a 60 de prata cada (Incomum): i0062 amuleto Incomum · i0073 gazua Incomum
- novas, a 180 de prata cada (Incomum): i0042 espada Incomum · i0043 lança Incomum · i0044 armadura de couro Incomum · i0045 escudo Incomum · i0046 machado Incomum · i0047 arco Incomum · i0049 armadura de malha Incomum · i0063 varinha Incomum · i0064 símbolo Incomum · i0067 Tratado do fogo
- novas, a 240 de prata cada (Incomum): i0743 Besta de Ferord · i0752 Besta de Ferord
- novas, a 300 de prata cada (Incomum): i0048 montante Incomum · i0069 cajado Incomum · i0742 Alabarda de Ferord
- novas, a 360 de prata cada (Raro): i0068 amuleto Raro · i0074 gazua Rara
- novas, a 1.080 de prata cada (Raro): i0051 espada Rara · i0052 arco Raro · i0053 armadura de malha Rara · i0054 escudo Raro
- i0948 maça Comum (5/10): 27 de prata
- i0994 maça Comum (5/10): 27 de prata

**As suas peças** (o que a loja paga: 40% do valor; 20% a menos por peça igual que ela já tem, e por peça da mesma categoria além das que quer ter; a que está em uso não se vende sem guardar): i0926 Martelo de Fenrir (Comum, 9/10): 0 · i0927 Couro de Fenrir (Comum, 10/10): 0 · i0945 Elmo de Fenrir (Comum, 9/10): 0 · i0946 Malha de Fenrir (Comum, 7/10): 0 · i1027 martelo Incomum (20/20) EM USO: 48 · i1028 elmo de malha Comum (5/10): 0 · i1029 elmo de malha Comum (10/10): 0 · i1041 elmo de malha Incomum (20/20) EM USO: 5 · e mais 1

Negociar não gasta bloco: `mercado.py comprar BEM N` · `mercado.py vender BEM N|tudo` · `mercado.py vender tudo` (a cesta: um troco só) · `mercado.py comprar ITEM` · `mercado.py vender ITEM` · `mercado.py preco BEM N` (só olha)

## A oficina
**Vale do Corvo:** grande forja (+3) · conserta, pago, até o Único
Mão: forja Treinado (241 blocos de bancada; Mestre aos 250 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: até o Comum · fogo: até o Raro · bigorna: até o Raro
Ferramentas (somam na Lei do Valor): martelo de forja: i1011 martelo de forja Incomum, +4 · tenaz: i0860 Terceira Tenaz de Ferord (Incomum), +3
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): prumo 2, fagulha, afinada +1
Efeitos por escolher em i1027 martelo Incomum: 2 (`oficio.py efeito i1027` mostra o que cabe)
Efeitos por escolher em i1028 elmo de malha Comum: 2 (2 cheios) (`oficio.py efeito i1028` mostra o que cabe)
Efeitos por escolher em i1029 elmo de malha Comum: 2 (2 cheios) (`oficio.py efeito i1029` mostra o que cabe)
Efeitos por escolher em i1041 elmo de malha Incomum: 1 (`oficio.py efeito i1041` mostra o que cabe)

**Na bancada** (bloco pesado; `oficio.py pede ...` diz a matéria e a chance antes de abrir):
- forjar (a LEI DO VALOR: a soma decide a categoria): escolhe-se a peça e a matéria que entra; os blocos vêm da matéria (Comum 1, Incomum 3, Raro 9); do Épico para cima, a matéria Rara e um núcleo (Épico 27, Único 81, Lendário 243 blocos). A peça sai na maior categoria cuja CD a soma alcança (Comum 22 · Incomum 55 · Raro 80 · Épico 105 · Único 130 · Lendário 155), até o teto (sem núcleo, uma acima da matéria e nunca acima do Raro); abaixo da CD do Comum, a matéria se perde. `oficio.py pede ...` diz a chance de cada categoria.
- consertar Martelo de Fenrir (i0926, 9/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- consertar Elmo de Fenrir (i0945, 9/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- consertar Malha de Fenrir (i0946, 7/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 2 de prata e 1 bloco de espera
- consertar elmo de malha Comum (i1028, 5/10): você, 1 bloco e 1 de metal Comum (o remendo: 8 por bloco); pago, 1 de prata e 1 bloco de espera
- o conserto pago (`oficio.py consertar ITEM pago`): 2% do preço da peça por ponto, em prata inteira (arredonda para cima: um ponto de uma espada Comum custa 1 de prata), e um bloco de espera por peça (a cada 10 pontos ou parte): mandar consertar quatro peças leva quatro blocos
- ajustar (sob medida): grau 2; de 1 (Comum) a 5 blocos (Lendário) e um teste contra 22 + 6 por categoria
- jornal: 6 de prata por bloco de bancada a serviço da oficina (paga-se pelo que a mão vale: oficial), até a jornada (2 blocos pagos por dia; hoje: 0) (`oficio.py jornal N`)

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata
- Fábio sabe luz, cura, bênção, amparo: ensina a 6 de prata por bloco, até 2 blocos por dia · lê maldição, dom e peça · cura
- Nara sabe luz, seta, escudo, prender, lança de fogo: ensina a 10 de prata por bloco, até 2 blocos por dia
- Jonas sabe luz, seta, escudo, lança de fogo, prender: ensina a 6 de prata por bloco, até 2 blocos por dia
- Rodrigo sabe luz, seta, escudo, lança de fogo, prender: ensina a 6 de prata por bloco, até 2 blocos por dia
- Sancho trata ferida (2 de prata e um remédio; um tratamento por dia)
- o santuário (+3): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)

## A botica e as poções
**Vale do Corvo:** botica de cidade (+2) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

## O encanto
**Vale do Corvo:** oficina de runas (+2) · faz-se foco e amuleto (`encanto.py pede amuleto Comum`) e grava-se feitiço em peça (`encanto.py gravar ITEM FEITICO`)
Mão de encanto: Leigo (22 blocos de runas)

De outros povos, aqui: Urko (do povo dos meio-orcs), Tisso (do povo dos pequeninos), Braggok (do povo dos meio-orcs), Tarvok (do povo dos anões), Taskar (do povo dos anões), Mushag (do povo dos meio-orcs).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Castro do Sal: 2 blocos; tranquila · FECHADA (a guerra dos Astolan)
- para Várzea da Névoa: 4 blocos; tranquila (você já andou nela)

**O ranking da semana 40** (fama e peças): 1. Drastum (386) · 2. Nynena (339) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 10

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f12 · luzes nas ruínas de noite em Penha das Rosas
- f17 · o bando da toca cresce em Coval do Vento
- f13 · a serra treme de noite em Ribeira do Lobo
- f18 · o bando da toca cresce em Várzea da Névoa
- f02 · o bando da toca cresce em Penha das Rosas (chegou ao fim)

**Notícias que chegaram aqui** (as mais novas):
- Dia 279 (de Pedra Verde): dizem que celinia conta da história: no ano 710, morre Alarino (caçando na serra); Raul assume a casa dos Astasal.
- Dia 279 (de Souto Negro): dizem que vicente conta da história: no ano 1085, morre Valinina (de febre); Valorada assume a casa dos Terigar.
- Dia 278 (de Castro do Sal): dizem que ofélia conta da história: no ano 716, a velha atalaia que os bichos tomaram no ano 716, quando a guarda deixou de subir.
- Dia 278 (de Pedra Velha): dizem que erado conta da história: no ano 704, os Falaroz não se levantam mais: a casa cai com a guerra.
- Dia 276 (de Castro Real): Boskul conta da história: no ano 830, duldia acha o Bordão da Serra na Toca do Sal.
- Dia 276 (de Coval do Vento): Lino conta da história: no ano 710, morre Alarino (caçando na serra); Raul assume a casa dos Astasal.

## Perguntas abertas
1. OS EFEITOS (a mesma pergunta, agora com o que cada um faz, na mesa): o martelo de luta i1027 (Incomum, 2 por escolher), o elmo i1041 (Incomum, 1) e os dois elmos Comuns que vão a Castro Real (i1028 e i1029: 2 e 2 cheios cada). Os números do motor, em pontos de vitória no seu nível: Gume +8,4, Caçadora +7,9, Sangria +7,2, Segundo Golpe +7,1, Crítico +6,8, Certeira +5,9; elmo Incomum: Couraça +6,0, Temível +3,9, Devolve +3,4; elmo Comum: Temível +3,1, Robusta +2,9, Devolve +2,5, Couraça +0,5. Pode dizer outra combinação.  **a)** martelo: Gume e Crítico · elmo: Couraça · os Comuns: Temível e Devolve, cheios · **b)** martelo: Gume e Segundo Golpe · elmo: Couraça · os Comuns: Temível e Devolve, cheios · **c)** martelo: Gume e Sangria · elmo: Couraça · os Comuns: Temível e Devolve, cheios
2. O PONTO DO NÍVEL 8 (Força, Vigor ou Percepção; os três cabem na metade; não há ordem do par, então cada ponto vira pergunta)  **a)** Força 68 (o dano do martelo de luta sobe com ela) · **b)** Vigor 62 (o PV máximo) · **c)** Percepção 55 (a coleta usa Força ou Percepção) · **d)** deixa uma ordem que vale sempre (diga qual: forja=Força, forja=Vigor ou forja=Percepção)
3. A PARTIDA (Dia 279, 8h, 7 de prata; a cama paga até o Dia 280; a estrada a Ribeira por Várzea e Castro Real: 12 blocos, uns 3 dias, comida da carga: 6 de comida custam 5 aqui)  **a)** parte hoje: compra 6 de comida e chega a Castro Real com uns 2 de prata · **b)** mais 2 dias de jornada paga (uns 16 limpos) e parte no Dia 281 com uns 23 · **c)** mais 4 dias (uns 39) e parte no Dia 283

## SÓ O MESTRE
- talento e dom de Gilela: Lerdo em fio, Lerdo em tiro, Jeitoso em comércio, Jeitoso em arcano
- talento e dom de Hilda: Jeitoso em couro, Jeitoso em alquimia, Negado em encanto
- talento e dom de Nuno: Lerdo em haste, Lerdo em tiro, Lerdo em comércio, Lerdo em arcano
- talento e dom de Leandro: Lerdo em fio, Negado em haste, Negado em tiro, Jeitoso em comércio, Lerdo em alquimia, Jeitoso em manha, Prodígio em pacto
- talento e dom de Herorino: Jeitoso em haste, Prodígio em coleta, Jeitoso em comércio, Jeitoso em encanto, Lerdo em manha, Lerdo em arcano
- talento e dom de Pedro: Lerdo em fio, Lerdo em caça, Lerdo em coleta, Lerdo em comércio, Lerdo em encanto
- talento e dom de Osoro: Jeitoso em fio, Jeitoso em forja, Jeitoso em couro, Lerdo em fé
- talento e dom de Simão: Jeitoso em haste, Lerdo em couro, Jeitoso em coleta, Lerdo em alquimia, Jeitoso em arcano
- talento e dom de Tomé: Lerdo em peso, Prodígio em caça, Negado em alquimia
- talento e dom de Urko: Lerdo em haste, Jeitoso em forja, Negado em coleta, Negado em comércio, Lerdo em manha, Lerdo em verde, Lerdo em pacto
- talento e dom de Graça: Lerdo em fio, Prodígio em cura, Jeitoso em fé, Jeitoso em pacto
- talento e dom de Fausto: Prodígio em fio, Prodígio em tiro, Prodígio em cura, Lerdo em alquimia, Jeitoso em arcano
- talento e dom de Selina: Jeitoso em tiro, Lerdo em caça, Lerdo em manha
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
- talento e dom de Jonas: Lerdo em peso, Lerdo em tiro, Lerdo em coleta, Prodígio em comércio, Jeitoso em manha, Negado em verde
- talento e dom de Braggok: Jeitoso em forja, Jeitoso em couro, Prodígio em caça, Jeitoso em coleta, Lerdo em alquimia, Lerdo em manha, Jeitoso em verde
- talento e dom de Rodrigo: Lerdo em fio, Lerdo em tiro, Lerdo em forja, Jeitoso em cura, Lerdo em manha
- talento e dom de Laura: Lerdo em peso, Jeitoso em tiro, Lerdo em coleta, Lerdo em comércio, Jeitoso em alquimia, Lerdo em arcano, Jeitoso em fé
- talento e dom de Lourenço: Jeitoso em encanto, Lerdo em arcano, Lerdo em verde, Jeitoso em pacto, Dom em pacto (escondido)
- talento e dom de Vesanado: Lerdo em peso, Lerdo em encanto, Lerdo em manha, Prodígio em arcano, Lerdo em verde
- talento e dom de Tarvok: Jeitoso em fio, Lerdo em forja, Jeitoso em cura, Lerdo em manha, Jeitoso em fé
- talento e dom de Taskar: Jeitoso em tiro, Lerdo em couro, Prodígio em caça, Lerdo em arcano, Lerdo em verde
- talento e dom de Mushag: Lerdo em forja, Prodígio em couro, Negado em coleta, Lerdo em verde, Lerdo em pacto
- talento e dom de Gilino: Negado em haste, Jeitoso em arcano, Lerdo em fé
- talento e dom de Fenrir: Jeitoso em forja (já aparece), Jeitoso em coleta, Lerdo em arcano · inclinação do jogador: forja · segunda inclinação: encanto
- magia de Fábio: Mana 17 de 17 · a fé: Treinado (160 blocos) · sabe: luz, cura, bênção, amparo · voto do socorro (em Vale do Corvo) · foco: Símbolo de Fábio
- magia de Nara: Mana 19 de 19 · o arcano: Treinado (394 blocos) · sabe: luz, seta, escudo, prender, lança de fogo · foco: Cajado de Nara
- magia de Jonas: Mana 16 de 16 · o arcano: Iniciante (40 blocos) · sabe: luz, seta, escudo, lança de fogo, prender · foco: Cajado de Jonas
- magia de Rodrigo: Mana 15 de 15 · o arcano: Iniciante (40 blocos) · sabe: luz, seta, escudo, lança de fogo, prender · foco: Cajado de Rodrigo
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a manha de Úrsula: Treinado (244 blocos); gazua: gazua Comum (Comum)
- a manha de Duarte: Iniciante (40 blocos); gazua: gazua Comum (Comum)
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra e o Livro da Chuva de Brasa · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Vale do Corvo a Castro do Sal: 0; a estrada de Vale do Corvo a Várzea da Névoa: 0
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 6, desfecho) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 6, desfecho) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 2, barrada) · f08 a corrida da Liga do Sino Rachado (passo 6, desfecho) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 6, desfecho) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 4) · f13 Fome da Serra, o que dorme (passo 1) · f14 o herdeiro do erro (passo 2) · f15 a guerra dos Astolan (passo 2) · f16 o herdeiro do erro (passo 3) · f17 a horda da toca do Souto das Águas (passo 4) · f18 a horda da toca do Souto das Águas (passo 2)
- a pauta do diretor (o que pode entrar em cena hoje): a guerra dos Astolan (passo 2, a 0 estrada(s) daqui) · a horda da toca do Souto das Águas (passo 4, a 2 estrada(s) daqui) · as luzes das Ruínas do Urso (passo 4, a 2 estrada(s) daqui)
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Aerion: a Mana Curta P 80m, a Mira Firme Ap 10m, o Pé de Lebre Ap 10m · Alba: a Riposta P 80m · Drastum: a Teima P 80m, o Tranco de Luta P 80m, a Riposta Ad 30m · Ernesto: a Mão no Rito P 80m, o Golpe de Voto P 80m, o Penhor P 80m · Mushag: o Manter à Distância P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Nynena: o Tranco de Luta P 80m, a Sanha P 80m · Simão: a Mão de Reparo P 80m, a Têmpera Certa P 80m, o Risco do Talho P 80m (ao todo, 134 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (de Ferord), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- a conta do dom desperto do personagem: graus 1, grave 1, obra3 1
- O Couro Mais Cortado (as feridas graves vividas): Veseleu
- O Pé Mais Andado (as estradas andadas): Drastum
- classes: os feitos tortos deste mundo: tres_feras, tres_noites, sem_mestre, tres_covas, coracao_serpe, fome_longa, noite_escura, mil_blocos, peste_vivida, mentira_reino, morte_volta, sangue_dado
- classes: pedidos selados perto de abrir: Danano (3: recado)
- o fio: o mestre Constança · erro guerra · o inimigo Iria (1/1), relógio 3/6 · a próxima chave: feito
- no chão em Vale do Corvo (soltas; quem fica com elas entra por evento): i0305 Lança de Cecília · i0306 Armadura de malha de Cecília · i0307 Elmo de malha de Cecília · i0308 Escudo de Cecília · i0323 Adaga de Moninho · i0534 Maça de Hurgar · i0535 Símbolo de Hurgar · i0536 Armadura de malha de Hurgar · e mais 1
- o estado está inteiro.
