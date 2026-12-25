# MESA · turno 131 · Dia 428, noite (20h) · primavera · céu: limpo
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 13 · PV 163/163 · 8 de prata · em Ribeira da Névoa
Corpo: sem fome (fome 1) · sem sono (sono 5) · no limite das forças (cansaço 10) · pena −2 em todo teste · fôlego máximo −3
Ferida: braços · −2 no acerto (Dia 375; 3,5 de 7 dias de repouso)
Ferida: tronco · −3 de fôlego ao começar a luta (Dia 402; 0 de 7 dias de repouso) · conta o dia sem luta, sem ermo nem estrada, e com menos de 2 blocos pesados
```
Ferroem (nível 13, mão de Iniciante) · PV 163/163 · fôlego 13 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Raro: acerto +10,5 · 1d12 × 11,25 (impacto), força × 1,21 · 2 de fôlego por golpe
  Defesa 30,5 · proteção: cabeça 3 · tronco 9 · braços 9 · pernas 9 · vê no escuro, resiste a veneno
  magia (fé): Mana 12/12 · sabe: cura, amparo · Conjuração −3 · Firmeza 31 · sem foco (lança com as mãos: Comum, −4) · sem amuleto: contra a magia, a armadura guarda 0,6
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i1147 Couro de Ferroem (Comum, 5/10) · na guarda · i1148 martelo de forja Incomum (16/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · na guarda · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · na guarda · Gume +10% · Segundo Golpe ×1 · i1167 elmo de malha Comum (10/10) · na guarda · Não Quebra · Temível 20 · i1168 Tenaz de Ferroem (Incomum, 20/20) · ferramenta, na carga · remendo 8 · i1169 elmo de malha Incomum (20/20) · EM USO, na cabeça · Robusta +4 · Não Quebra · i1206 malho Raro (26/30) · EM USO, na mão · Segundo Golpe ×2 · e mais 4
Carga: 1 de madeira Comum, 2 de comida, 7 de couro Comum, 8 de metal Comum (`ato.py comer carga` come da sua comida)
Treino: forja: 274 blocos (Treinado) · malho: 59 blocos (Iniciante) · comércio: 21 dias de negócio (Iniciante) · coleta: 2 blocos (Leigo) · fé: 15 blocos (Leigo) · caça: 1 bloco (Leigo)
Magia: Mana 12 de 12 · a fé: Leigo (15 blocos) · sabe: remendar, cura, amparo · voto da lâmina (em Várzea Brava)
O VOTO da lâmina (feito em Várzea Brava): não pôr em uso arma de corte nem de ponta. QUEBRAR o voto apaga a Mana, tira a magia da fé e deixa uma marca (o Voto Quebrado), que só sai com a penitência de um clérigo Mestre. Das suas peças de hoje, nenhuma o quebra; quebra a arma de corte ou de ponta (adaga, espada, machado, lança, montante, alabarda, arco, besta): guardar pode, pôr em uso não.
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 15 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Adepto, 36 de 80 marcas (calor até 3: prumo 0) · **A Têmpera Certa** Aprendiz, 20 de 30 marcas (uma vez por dia: usada hoje) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **A Paciência** Aprendiz, 12 de 30 marcas (uma vez por dia: pronta) · **O Ler a Peça** Aprendiz, 16 de 30 marcas
BUILD: 1 ponto livre; da mão: o Comércio 2 (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna, o Malho Quente, a Liga Dura, o Prumo da Têmpera
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Iria [iria] a Rasteira (rasteira: vai derrubando), de graça · Zeno [zeno] o Martelo que Volta (martelo_volta: o martelo voa e volta), 6 de prata o bloco · Eloi [eloi] o Ajuste Fino (ajuste_fino: ajusta em menos tempo), de graça · e mais 8 (`habilidade.py ensina`)
CORPO: Força 74 (+9, 3d6), Agilidade 31 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 60 (+7, 2d6), Sabedoria 56 (+6, 1d6+1d3), Percepção 53 (+5, 1d6)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 66 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 13 · 15 de 100 de experiência (hoje 20 de 100) · PONTOS POR PÔR: 1 (1 ponto em Força ou Vigor ou Percepção: `nivel.py poe ATRIBUTO`) · subida posta: Percepção +2, Inteligência +1, Força +4
ALCUNHAS: o Sangue de Urka (a boa se recusa: `dons.py alcunha tira NOME`)
TÍTULO: nenhum vale agora. Pode valer: o Sangue de Urka (+2 de coragem na luta) (`dons.py titulo NOME`, num povoado)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
CLASSE: o Temperador (Incomum) · Recebida · a Paciência no Aprendiz, o Ler a Peça no Aprendiz · para Firmada: a Paciência no Adepto; o Ler a Peça no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Brasa na Cinza, no veio FUNDO (`oficio.py cinza OBRA parte=P`; 1 de cada vez) — gasta: já foi 1 ao mesmo tempo · sempre: o Fogo Certo
PEDIDO: Constança confia em você e pede: guardar um segredo que lhe confia e trazê-lo de volta na hora certa (até o Dia 440; paga 25 de prata)
PEDIDO: Eulália confia em você e pede: guardar um segredo que lhe confia e trazê-lo de volta na hora certa (até o Dia 440; paga 25 de prata)
PEDIDO: Baltasar confia em você e pede: ir ver como estão as coisas no Rossio de Castro do Sal (até o Dia 454; paga 25 de prata)
**O fio** (`fio.py ver`): 4 de 5 camadas · tome a herança (O Martelo do Lobo): está com Nynena
ORGULHO: +1 de 20 · vai embora se a loja comprar: malho Raro (i1206): Vontade +1
Improviso (`magia_mundo.py improviso`): mexe em corpo, medo, palavra e mortos, e ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Ribeira da Névoa** · comida no lugar: 38.514 · há cama
Quem está aqui: Iria, capitã (Talhador do Pique; o Pedágio de Sangue), Madalena, capitã (Talhador do Pique; o Pedágio de Sangue), Damião, lavrador, Terinada, guarda (Lanceiro; o Salto da Vara), Gervásio, guarda (Guarda-Linha; a Linha no Chão), Valentina, curandeira (Atador; a Faixa de Véspera), Inácio, ferreiro (Temperador; a Brasa na Cinza), Isidoro, criança, Eloi, coureiro (Curtidor; o Avesso), Rosareu, taverneiro (Tropeiro; o Fiado), Estela, mercadora (Mascate; de Porta em Porta), Pascoal, mercador (Pregoeiro; Quem Dá Mais), Policarpo, taverneiro (Gumeiro; Sangue nos Olhos), Baltasar, curandeiro (Colhedor; o Palmo a Mais), Zeno, sacerdote (Benzedor; muralha de luz, palavra verdadeira; o Mal em Mim), Rosarado, taverneiro (Tropeiro; o Fiado) e mais 17

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, e a sua está paga até o Dia 429, alvorada (4h); cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Ribeira da Névoa** · 1.519 de povo · a loja tem 2.588 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 64% do preço pelos bens e 45% do valor pelas peças (a sua mão em comércio: Iniciante; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 18/9 (caro hoje, você leva 2) · lenha 12/6 · carvão 23/12 · sal 35/19 · metal Comum 34/18 (você leva 8) · couro Comum 21/11 (você leva 7) · osso Comum 12/6 · madeira Comum 23/12 (você leva 1) · erva Comum 23/12 · água benta 39/17 (há 22) · tocha 12/6
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/3 · remédio 9/4 · ferramenta 14/7 · metal Incomum 21/11 · couro Incomum 14/7 · osso Incomum 7/3 · madeira Incomum 14/7 · erva Incomum 14/7
**A feira rara** (o que há, o preço de uma e o que a loja paga): metal Raro 4, a 228 (paga 112) · couro Raro acabou (paga 134) · osso Raro 1, a 120 (paga 45) · madeira Rara 6, a 172 (paga 88) · erva Rara 6, a 122 (paga 62)

**O que o balcão conta** (a sua mão em comércio): hoje nada daqui, levado a um lugar a até 8 blocos, paga a compra.
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** pedra de seta, poção de cura, a 8; antídoto, frasco de fogo, pedra de bênção, de prender, poção de fôlego, de quebra-maldição, a 7; poção de Mana, óleo de fera, a 5; frasco de ácido, poção de cinza, de coruja, de sapo, de vigília, óleo de brasa, a 6; mais 5, de 9 a 20 · **Incomum:** 19, de 26 a 75.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0118 · elmo de malha i0120
- acima da sua bolsa: Comum (de 9 a 50): adaga, amuleto, arco, armadura de couro, armadura de malha e mais 15; Incomum (de 45 a 300): amuleto, arco, armadura de couro, armadura de malha, Besta de Ferord e mais 10; Raro (de 1.080 a 1.800): Alabarda de Ferord, espada, maça
**O balcão** hoje paga 24% do que pagaria por qualquer peça, porque comprou há pouco (o balcão tem 4 lugares ocupados; desocupa um a cada 8 dias, e volta ao preço inteiro em 28 dias). **As suas peças**, o que a loja paga hoje por uma: i1147 Couro de Ferroem (Comum, 5/10): 0 · i1149 Elmo de Ferroem (Comum, 10/10): 0 · i1157 malho Comum (10/10): 5 · i1167 elmo de malha Comum (10/10): 0
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Ribeira da Névoa:** forja de cidade (+2) · conserta, pago, até o Épico
Mão: forja Treinado (274 blocos de bancada; Mestre aos 375 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: até o Comum · fogo: até o Raro · bigorna: até o Raro
Ferramentas (somam na Lei do Valor): martelo de forja: i1241 martelo de forja Raro, +5 · tenaz: i1251 tenaz Rara, +5 · poder: a matéria só se perde 8 abaixo da CD do Comum (a peça sai Comum, tosca)
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): recobro, sinete, poupa-ferro, mão de medida (o ajuste: metade dos blocos, +2)
Matéria na carga: 1 de madeira Comum, 7 de couro Comum, 8 de metal Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +22 · PROCESSO +29 · TÉCNICA +31 · ACASO +14
- consertar Couro de Ferroem (i1147, 5/10): você, 1 bloco e 1 de couro Comum; pago, 3 de prata e 1 bloco de espera
- consertar malho Raro (i1206, 26/30): você, 1 bloco e 1 de metal Raro (o remendo: 8 por bloco); pago, 144 de prata e 1 bloco de espera
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 2) · `jornal N`, 6 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **o Brejo do Ferro** (brejo, interior), a 1 bloco [`brejo_do_ferro`] · caça: javali (há fartura), ratazana (há fartura), surucucu (há fartura), trasgo (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura; você: 50% por bloco), madeira Comum (há fartura; você: 97% por bloco), erva Incomum (há fartura; pede mão de Iniciante), erva Rara (é coisa pouca, e sempre foi assim; pede mão de Treinado)
- **as Grutas do Vento** (caverna, interior), a 1 bloco [`grutas_do_vento`] · caça: ratazana (há fartura), urso (há pouco, e sempre foi assim), aranha-de-toca (é raro ver), trasgo (há pouco, e sempre foi assim) · tira-se: metal Comum (há fartura; você: 100% por bloco), metal Incomum (há fartura; pede mão de Iniciante), metal Raro (sumiu; pede mão de Treinado)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): ratazana F · javali E · surucucu D · urso D · aranha-de-toca C · trasgo C

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; todos os 13: `contrato.py ver`): Baltasar [`baltasar`], nível 28, coleta Treinado (tira até a Rara), 29 por dia (erva Rara: 5% por bloco no Brejo do Ferro, a 1 bloco) · Inácio [`inacio`], nível 40, martelo Iniciante, 29 por dia

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata. Cada um ensina a 6 de prata por bloco (quem cobra outro preço, a linha diz), até 2 blocos por dia
- Ernesto: esconjuro, castigo, cura em roda e mais 6 · lê maldição, dom e peça · quebra maldição (rito) · cura
- Olga: fio de cabelo, sonho emprestado, sanguessuga e mais 6 · lê maldição, dom e peça
- Roma: lança de fogo, estilhaço, ver através e mais 5 · ensina a 10 de prata por bloco
- Aerion: esconjuro, castigo, cura em roda e mais 5 · lê maldição, dom e peça · quebra maldição (rito) · cura
- Henrique: castigo, palavra verdadeira, cura e mais 4 · lê maldição, dom e peça
- e mais 7 que sabem magia: Zeno, Aurora, Droggash, Mararada, Urias, Urbano, Zoddolo
- um truque da casa (1 de prata): 16 daqui sabem (quem e qual: `gente.py quem`)
- Valentina: trata ferida leve (2 de prata e um remédio; um tratamento por dia; a grave pede mão de Treinado)
- Baltasar: trata ferida, também a grave (2 de prata e um remédio; um tratamento por dia)
- a sua ferida: `mercado.py comprar remédio 1` e `magia_mundo.py tratar eu quem=valentina`
- o santuário (+2): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)
- o altar ensina a você os feitiços da fé, sem cobrar: `magia_mundo.py estudar FEITICO santuario`

## A botica e as poções
**Ribeira da Névoa:** botica de cidade (+2) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

## O encanto
Ribeira da Névoa: mesa de runas (+1) (`encanto.py ver`)

De outros povos, aqui (pequeninos: Roma; anões: Rogrin; elfos: Aerion; meio-orcs: Droggash; gnomos: Zoddolo).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Pedra Velha: 3 blocos; de assalto às vezes (você já andou nela)
- para Castro Branco: 3 blocos; de assalto às vezes (você já andou nela)
- para Castro do Sal: 3 blocos; de assalto às vezes
- para Castro Real: 4 blocos; de assalto às vezes (você já andou nela)

**O que a gente daqui lembra de você:**
- Iria, Madalena, Damião e mais 25: gostam de você (+2) — ouviram falar de Ferroem, o Sangue de Urka
- Inácio: confia em você (+4) — mostrou-me o trabalho do Temperador, e servia; ouviu falar de Ferroem, o Sangue de Urka
- Baltasar: confia em você (+6) — com a peça que me fez, matei Justa; ouviu falar de Ferroem, o Sangue de Urka; fez a peça de que eu precisava
- Davi e Gilanado: desconfiam de você (-1) — armou a mão que matou Justa; ouviram falar de Ferroem, o Sangue de Urka
- Aurora: gosta de você (+1) — ouviu falar de Ferroem, o Sangue de Urka; recusou o duelo diante de todos

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0217 · trazer 1 de comida a Madalena · 10 de prata · prazo: Dia 431 · de Madalena · cumprida, segura uma ameaça do mundo
- m0223 · matar 1 javali no Brejo do Ferro · 14 de prata · prazo: Dia 437 · de Damião · revira a roça · contra um, de dia, só atacando e indo atrás do sangue, você o derruba em 99 de 100 e morre em 1

**O ranking da semana 62** (fama e peças): 1. Nynena (352) · 2. Ernesto (118) · 3. Aerion (104) · 4. Aemine (98) · 5. Mushag (88) · você: 39

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f15 · os recrutadores levam os moços em Vale do Corvo
- f03 · os mortos da masmorra se mexem em Várzea da Névoa
- f09 · o rio baixa em Pedra Verde
- f18 · o bando da toca cresce em Várzea da Névoa

**A caixa** (pedidos com prazo; `caixa.py pergunta XID` abre a pergunta; `caixa.py responde XID LETRA` cumpre):
- cx0020 · Zeno: é a pergunta 1, abaixo · prazo: Dia 428 (HOJE) · calar: c · (dá para fazer até o Dia 433; no Dia 425, às escondidas: `porta.py faz`, Agilidade, 40% (com `calma` no fim, 52%) · pela porta da frente: `porta.py faz fala`, Empatia, 79% (com `calma` no fim, 87%))
- cx0021 · Taskar: é a pergunta 2, abaixo · prazo: Dia 435 (em 7 dias) · calar: b · (escreve de Vale do Corvo: ouviu que Braggok matou a sós um javali no Matagal de Vale do Corvo com a sua maça; entrega-se lá, com `oficio.py entrega ITEM`)

**Notícias que chegaram aqui** (as mais novas):
- Dia 428 (de Vale do Corvo): Braggok matou a sós um javali no Matagal de Vale do Corvo, com a maça de Ferroem na mão
- Dia 426 (de Vale do Corvo): O cartel de Selina acabou: o dono dela caiu.
- Dia 425 (de Vale do Corvo): Ferroem levou Danano até Várzea da Névoa, sem faltar um pedaço
- Dia 424 (de Vale do Corvo): Isabel conta da história: no ano 1091, morre Selinina (à traição, por um parente); Bera assume a casa dos Orirena.

## O que é seu
**As peças que crescem com você** (a luta fácil não conta): malho Raro (i1206), nova na mão: 1 de 5 pontos para o grau 1 · Couro de Ferroem (i1147), nova na mão: 1 de 5 pontos para o grau 1; fora de uso, segura uma das 2 vagas (`bancada.py larga i1147` abre a vaga)
**A bancada de agora** (o que a matéria que você leva já dá aqui, e a chance): malho Comum 100% · elmo de malha Comum 100%; falta pouco: escudo Comum (falta 1 de madeira Comum) (`oficio.py forjar arma malho Comum`)

## Encomendas
Você entregou a encomenda de Nara. O que saiu dela ainda não se sabe.

**A sua oficina** em Vale do Corvo: 5 de prata no Dia 431

**SUAS PEÇAS NO MUNDO**
- Dia 425: Braggok matou a sós um javali no Matagal de Vale do Corvo, com a sua maça. Dizem o seu nome em Vale do Corvo.
- Dia 424: Mendo foi a sós atrás de um javali no Souto das Águas e voltou ferido.
- Em mão alheia (18). Aqui: Salvador (3 feitos), com a alabarda de Ferord; Brites (3 feitos), com a besta de Ferord; Baltasar, com a sua espada. Com mais 14 pessoas: `nome_lamina.py`

## Perguntas abertas
1. [cx0020] Zeno pede que você traga de volta a faca de um morto: está com Estela, que diz que não está (prazo: Dia 428; calar vale "dizer não")  **a)** aceitar, por 11 de prata (no Dia 428, 32% às escondidas, 72% pela porta da frente) · **b)** aceitar sem cobrar: Zeno não esquece · **c)** dizer não
2. [cx0021] Taskar pede uma espada de categoria Raro ou melhor, em 42 dias, por 972 de prata (prazo: Dia 435; calar vale "diz não, sem ofender")  **a)** aceita a encomenda · **b)** diz não, sem ofender
3. O ponto do nível 13 vai para onde?  **a)** Força (74 → 75: +1 na bancada e no golpe) · **b)** Vigor (80 → 81) · **c)** Percepção (53 → 54)
4. Sobraram 8 de prata. Para onde agora?  **a)** volta a Vale do Corvo (3 dias), para a oficina própria: lá o prumo novo vale, e dá para pedir a Taskar um adiantamento pela espada · **b)** vai a Castro do Sal (3 blocos) ver o Rossio para Baltasar, que paga 25 de prata · **c)** fica em Ribeira: leva 1 comida a Madalena (10 de prata) e serve na forja de Inácio (perto de 12 de prata por dia)
5. Matéria acima da Rara: hoje não existe metal Épico; a peça Épica, Única ou Lendária leva matéria Rara e um núcleo, que só sai de chefe morto. Muda?  **a)** fica assim: cada peça grande pede uma caçada · **b)** cria matéria Épica, Única e Lendária no mundo, em lugar mais perigoso e com mão maior; o núcleo continua

## SÓ O MESTRE
- a contagem no Brejo do Ferro: javali 38/40 · ratazana 90/90 · surucucu 8/8 · trasgo 2/2 · acaso 4% por bloco
- junto do corpo de Fenrir no Brejo do Ferro (não muda de mão sozinho: quem fica com o quê entra por evento): 2 de tocha, 1 de remédio, 16 de comida, 46 de madeira Comum, 2 de couro Comum e 1 de osso Comum
- a contagem nas Grutas do Vento: ratazana 80/90 · urso 2/3 · aranha-de-toca 1/6 · trasgo 2/2 · acaso 2% por bloco
- junto do corpo de Louado nas Grutas do Vento (não muda de mão sozinho: quem fica com o quê entra por evento): 450 de prata
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- magia de Zeno: Mana 11 de 17 · a fé: Treinado (168 blocos) · sabe: luz, cura, bênção, amparo, benzedura, muralha de luz, palavra verdadeira · voto do socorro (em Ribeira da Névoa) · foco: Símbolo de Zeno
- peças malditas longe daqui: 2
- a Fome da Serra dorme na câmara do tesouro até o Dia 747 (`dragoes.py covil covil_dos_sinos_3`)
- celeiro baixo: Pedra Verde (0 dias)
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 4 · f09 4 · f13 1 · f14 4 · f15 4 · f16 5 · f18 4 · f19 1 · f20 0; 5 barradas; 6 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): o herdeiro do erro (passo 5, a 0 estradas daqui) · a horda da toca do Souto das Águas (passo 4, a 2 estradas daqui, andou nesta semana) · o herdeiro do erro (passo 4, a 2 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): A horda ataca de dia em Várzea da Névoa · Nynena matou Selina: agora o chamam de Mata-Selina
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Aurora, Ernesto, Aerion, Salvador, Brites, Mararada
- a conta do dom desperto do personagem: pecas 6, graus 2, obra3 2, escuro 2
- classes: pedidos selados perto de abrir: Adelaide (2: visita), Águeda (2: segredo), Alba (2: recado), Alelia (2: recado), Beatriz (2: recado)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 1/6 · a próxima chave: heranca
- a porta: o que ficou na casa errada, de Zeno, fase pedida
- duelo: o mundo volta a olhar no Dia 435
- não seguram a mão num duelo, aqui: Aurora
- o caminho da classe: o elo 2 abre no Dia 448
- no chão em Ribeira da Névoa (soltas; quem fica com elas entra por evento): i0403 Adaga de Justa · i0404 Armadura de couro de Justa · e mais 2
- o estado está inteiro.
