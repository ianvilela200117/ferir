# MESA · turno 128 · Dia 412, manhã (8h) · primavera · céu: vento forte, acalma à noite
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 12 · PV 163/163 · 428 de prata · em Vale do Corvo
Corpo: sem fome (fome 2) · sem sono (sono 3) · com forças (cansaço 8) · fôlego máximo −2
Ferida: braços · −2 no acerto (Dia 375; 3,5 de 7 dias de repouso)
Ferida: tronco · −3 de fôlego ao começar a luta (Dia 402; 0 de 7 dias de repouso) · conta o dia sem luta, sem ermo nem estrada, e com menos de 2 blocos pesados
```
Ferroem (nível 12, mão de Iniciante) · PV 163/163 · fôlego 14 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Raro: acerto +12,5 · 1d12 × 11,25 (impacto), força × 1,21 · 2 de fôlego por golpe
  Defesa 35,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 3 · vê no escuro, resiste a veneno
  magia (fé): Mana 12/12 · sabe: cura, amparo · Conjuração −1 · Firmeza 27 · sem foco (lança com as mãos: Comum, −4) · sem amuleto: contra a magia, a armadura guarda 0,6
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i1147 Couro de Ferroem (Comum, 5/10) · EM USO, no corpo · i1148 martelo de forja Incomum (16/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · na guarda · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · na guarda · Gume +10% · Segundo Golpe ×1 · i1167 elmo de malha Comum (10/10) · na guarda · Não Quebra · Temível 20 · i1168 Tenaz de Ferroem (Incomum, 20/20) · ferramenta, na carga · remendo 8 · i1169 elmo de malha Incomum (20/20) · EM USO, na cabeça · Robusta +4 · Não Quebra · i1206 malho Raro (26/30) · EM USO, na mão · Segundo Golpe ×2 · e mais 2
Carga: 1 de madeira Comum, 1 de comida, 7 de couro Comum, 8 de metal Comum, 2 de metal Raro (`ato.py comer carga` come da sua comida)
Treino: forja: 238 blocos (Treinado) · malho: 59 blocos (Iniciante) · comércio: 18 dias de negócio (Leigo) · coleta: 2 blocos (Leigo) · fé: 15 blocos (Leigo) · caça: 1 bloco (Leigo)
Magia: Mana 12 de 12 · a fé: Leigo (15 blocos) · sabe: remendar, cura, amparo · voto da lâmina (em Várzea Brava)
O VOTO da lâmina (feito em Várzea Brava): não pôr em uso arma de corte nem de ponta. QUEBRAR o voto apaga a Mana, tira a magia da fé e deixa uma marca (o Voto Quebrado), que só sai com a penitência de um clérigo Mestre. Das suas peças de hoje, nenhuma o quebra; quebra a arma de corte ou de ponta (adaga, espada, machado, lança, montante, alabarda, arco, besta): guardar pode, pôr em uso não.
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 15 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Adepto, 36 de 80 marcas (calor até 3: prumo 0) · **A Têmpera Certa** Aprendiz, 14 de 30 marcas (uma vez por dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **A Paciência** Aprendiz, 10 de 30 marcas (uma vez por dia: pronta) · **O Ler a Peça** Aprendiz, 10 de 30 marcas
BUILD: 4 pontos livres (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna, o Malho Quente, a Liga Dura
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Fábio [fabio] o Empurrão (empurrao: joga para longe), de graça · Gilela [gilela] a Varrida (varrida: pega dois) e a Ombrada (ombrada: empurra e tonteia) e mais 1, de graça · Nuno [nuno] a Rasteira (rasteira: vai derrubando), de graça · e mais 8 (`habilidade.py ensina`)
CORPO: Força 73 (+9, 3d6), Agilidade 31 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 60 (+7, 2d6), Sabedoria 56 (+6, 1d6+1d3), Percepção 52 (+5, 1d6)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 66 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 12 · 10 de 100 de experiência (hoje 10 de 100) · PONTOS POR PÔR: 1 (1 ponto em Força ou Vigor ou Percepção: `nivel.py poe ATRIBUTO`) · subida posta: Percepção +2, Inteligência +1, Força +3
ALCUNHAS: o Sangue de Urka (a boa se recusa: `dons.py alcunha tira NOME`)
TÍTULO: nenhum vale agora. Pode valer: o Sangue de Urka (+2 de coragem na luta) (`dons.py titulo NOME`, num povoado)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
CLASSE: o Temperador (Incomum) · Recebida · a Paciência no Aprendiz, o Ler a Peça no Aprendiz · para Firmada: a Paciência no Adepto; o Ler a Peça no Adepto; um feito de dureza 3 com a classe
ÚNICA: a Brasa na Cinza, no veio FUNDO (`oficio.py cinza OBRA parte=P`; 1 de cada vez) — gasta: já foi 1 ao mesmo tempo · sempre: o Fogo Certo
EM CURSO: brasa guardada (forja, matéria Raro, entra valendo 16, até o Dia 425)
PEDIDO: Constança confia em você e pede: guardar um segredo que lhe confia e trazê-lo de volta na hora certa (até o Dia 440; paga 25 de prata)
PEDIDO: Eulália confia em você e pede: guardar um segredo que lhe confia e trazê-lo de volta na hora certa (até o Dia 440; paga 25 de prata)
PEDIDO: Danano confia em você e pede: levar um recado que ninguém mais pode ouvir (até o Dia 425; queria pagar 10 de prata, e hoje tem 9)
**O fio** (`fio.py ver`): 4 de 5 camadas · tome a herança (O Martelo do Lobo): está com Nynena
ORGULHO: +1 de 20 · vai embora se a loja comprar: malho Raro (i1206): Vontade +1
O CAMINHO DO TEMPERADOR (1 de 3): Inácio, em Ribeira da Névoa, quer ver até o Dia 434: 2 obras rematadas (2), ou 12 blocos de prática com a forja (12). Está feito: lá, `caminho.py mostra`
Improviso (`magia_mundo.py improviso`): mexe em corpo, medo, palavra e mortos, e ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Vale do Corvo** · comida no lugar: 67.740 · há cama
Quem está aqui: Gilela, senhora (Talhador; No Mesmo Corte), Hilda (da casa dos Orirena; Pelejador; o Convite), Nuno, capitão (Hasteiro; a Ponta e o Conto), Leandro, lavrador, Herorino, guarda (Lanceiro; o Salto da Vara), Pedro, criança, Osoro, guarda (Lanceiro; o Salto da Vara), Simão (o mestre ferreiro da capital; Mestre de Molde; o Molde), Tomé, ferreiro (Malhador; a Última Martelada), Urko, coureiro (Curtidor; o Avesso), Graça, mercadora (Mascate; de Porta em Porta), Fausto, mercador (Mascate; de Porta em Porta), Selina, mercadora (Cambista; o Papel que Vale Prata), Tisso, taverneiro (Cambista; o Papel que Vale Prata), Águeda, taverneira (Esgrimeiro; a Meia-Volta), Fábio, sacerdote (Romeiro; palavra verdadeira, cura; a Promessa de Estrada) e mais 24

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, que vale 6 blocos (um dia) a contar de quando se paga; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Vale do Corvo** · 3.977 de povo · a loja tem 7.099 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 21/10 (caro hoje, você leva 1) · lenha 13/6 · carvão 23/11 · sal 34/17 · metal Comum 43/21 (caro hoje, você leva 8) · couro Comum 21/10 (você leva 7) · osso Comum 12/5 · madeira Comum 23/11 (você leva 1) · erva Comum 23/11 · água benta 36/16 · tocha 12/5
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 14/6 · metal Incomum 21/10 · couro Incomum 14/7 · osso Incomum 7/3 · madeira Incomum 14/6 · erva Incomum 14/6
**A feira rara** (o que há, o preço de uma e o que a loja paga): metal Raro 5, a 326 (paga 151; você leva 2) · couro Raro 11, a 142 (paga 69) · osso Raro 1, a 120 (paga 61) · madeira Rara 19, a 152 (paga 75) · erva Rara 9, a 158 (paga 76)
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** frasco de fumo, de ácido, pedra de escudo, de prender, poção de cura, de quebra-maldição, de sapo, a 7; antídoto, frasco de visgo, óleo de brasa, a 6; frasco de fogo, pedra de bênção, de seta, poção de Mana, de fôlego, de vigília, óleo de fera, a 8; poção de fúria, de guarda, a 10; pedra de medo, poção de cinza, de coruja, a 9 · **Incomum:** poção de cura, a 39; mais 22, de 20 a 104 · **Rara:** 10, de 340 a 873.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0038 · elmo de malha i0040
- Comum, a 10: adaga i0031 (18) · amuleto i0055 (2) · gazua i0071 (2)
- Comum, a 30: espada i0032 (13) · maça i0033 (25) · machado i0034 (13) · lança i0035 (6) · arco i0036 · armadura de couro i0037 (59) · armadura de malha i0039 · escudo i0041 · varinha i0057 · símbolo i0058 · Cartilha do arcano i0059 · talismã i0061 · Breviário da fé i0065 · Folhas do verde i0066 · Manual do guarda-arcano i0070
- Comum, a 50: cajado i0060
- Incomum, a 45: elmo de malha i0050
- Incomum, a 60: amuleto i0062 · gazua i0073
- Incomum, a 180: espada i0042 · lança i0043 · armadura de couro i0044 · escudo i0045 · machado i0046 · arco i0047 · armadura de malha i0049 · varinha i0063 · símbolo i0064 · Tratado do fogo i0067 · O Caderno do Arrombador i1140 · Tratado do Gelo i1141
- Incomum, a 240: Besta de Ferord i0752
- Incomum, a 300: montante i0048 · cajado i0069
- Raro, a 360: amuleto i0068 · gazua i0074
- gastas: i0948 maça Comum (5/10), a 27 · i0994 maça Comum (5/10), a 27
- acima da sua bolsa: Raro (a 1.080): arco, armadura de malha, escudo, espada, maça e mais 1
**O balcão** hoje paga 24% do que pagaria por qualquer peça, porque comprou há pouco (o balcão tem 4 lugares ocupados; desocupa um a cada 7 dias, e volta ao preço inteiro em 27 dias). **As suas peças**, o que a loja paga hoje por uma: i1149 Elmo de Ferroem (Comum, 10/10): 0 · i1157 malho Comum (10/10): 4 · i1167 elmo de malha Comum (10/10): 0
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Vale do Corvo:** grande forja (+3) · conserta, pago, até o Único
Mão: forja Treinado (238 blocos de bancada; Mestre aos 375 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: até o Comum · fogo: até o Raro · bigorna: até o Raro
Ferramentas (somam na Lei do Valor): martelo de forja: i1241 martelo de forja Raro, +5 · tenaz: i1251 tenaz Rara, +5 · poder: a matéria só se perde 8 abaixo da CD do Comum (a peça sai Comum, tosca)
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): recobro, sinete, poupa-ferro, mão de medida (o ajuste: metade dos blocos, +2)
Matéria na carga: 1 de madeira Comum, 7 de couro Comum, 8 de metal Comum, 2 de metal Raro
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +22 · PROCESSO +30 · TÉCNICA +33 · ACASO +14
- consertar Couro de Ferroem (i1147, 5/10): você, 1 bloco e 1 de couro Comum; pago, 3 de prata e 1 bloco de espera
- consertar malho Raro (i1206, 26/30): você, 1 bloco e 1 de metal Raro (o remendo: 8 por bloco); pago, 144 de prata e 1 bloco de espera
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 2) · `jornal N`, 6 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **o Matagal de Vale do Corvo** (floresta, borda), a 1 bloco [`matagal_de_vale_do_corvo`] · caça: corça (há fartura), javali (há fartura), ratazana (há fartura) · tira-se: madeira Comum (há fartura; você: 99% por bloco), erva Comum (é raro ver; você: 34% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): ratazana F · corça F · javali E

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; todos os 11: `contrato.py ver`): Fábio [`fabio`], nível 32, maça Iniciante, 24 por dia · Osoro [`osoro`], nível 30, lança Iniciante, 24 por dia
Quem tira a Rara, aqui não há: o mais perto é Olímpia [`olimpia`], mineira, em Ribeira do Lobo (4 dias de estrada; metal Raro: 35% por bloco nos Penhascos das Águas, a 2 blocos).

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata. Cada um ensina a 6 de prata por bloco (quem cobra outro preço, a linha diz), até 2 blocos por dia
- Na rua, agora: Urko cola uma jarra quebrada com o polegar; Fausto corre a mão por cima do peixe da banca, para durar mais um dia.
- Nara: lança de fogo, estilhaço, seta e mais 5 · ensina a 10 de prata por bloco
- Rodrigo: lança de fogo, seta, escudo e mais 5
- Fábio: palavra verdadeira, cura, bênção e mais 4 · lê maldição, dom e peça
- Jonas: lança de fogo, seta, escudo e mais 4
- Grurkok: castigo, palavra verdadeira, cura e mais 4 · lê maldição, dom e peça
- e mais 4 que sabem magia: Urraca, Feroria, Violeta, Daninina
- um truque da casa (1 de prata): 26 daqui sabem (quem e qual: `gente.py quem`)
- o santuário (+3): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)
- o altar ensina a você os feitiços da fé, sem cobrar: `magia_mundo.py estudar FEITICO santuario`

## A botica e as poções
**Vale do Corvo:** botica de cidade (+2) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)

## O encanto
Vale do Corvo: oficina de runas (+2) (`encanto.py ver`)

De outros povos, aqui (meio-orcs: Urko, Braggok, Mushag, Grurkok; pequeninos: Tisso; anões: Tarvok, Taskar).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Castro do Sal: 2 blocos; tranquila · FECHADA (a guerra dos Astolan)
- para Várzea da Névoa: 4 blocos; tranquila (você já andou nela)

**O que a gente daqui lembra de você:**
- Gilela, Hilda, Nuno e mais 31: gostam de você (+2) — ouviram falar de Ferroem, o Sangue de Urka
- Herorino: confia em você (+5) — trouxe Pedro de volta; ouviu falar de Ferroem, o Sangue de Urka
- Pedro: confia em você (+6) — me achou no mato; ouviu falar de Ferroem, o Sangue de Urka
- Simão: gosta de você (+2) — deixou o pedido de confiança sem fazer; Dia 382: Ferroem pagou os dois favores, o de Ferord e o de Fenrir, com uma espada Rara e uma Incomum, e agradeceu por todos os ensinamentos; ouviu falar de Ferroem, o Sangue de Urka
- Nara: gosta de você (+3) — ouviu falar de Ferroem, o Sangue de Urka; fez a peça de que eu precisava
- Úrsula: faria tudo por você (+8) — me deu adaga Rara; Dia 389: Ferroem avisou que Sancho procura quem lhe faça uma espada para acertar contas, que disse não a Sancho, e que vai forjar uma adaga para Úrsula se proteger; ouviu falar de Ferroem, o Sangue de Urka
- Danano: confia em você (+6) — ouviu falar de Ferroem, o Sangue de Urka; Dia 377: Ferroem trouxe a Castro Real a prata e as peças de Fenrir, e contou onde ele ficou, coberto de pedras; Dia 403: contei à minha mãe, em Castro Real, que as lembranças de Fenrir acordaram em Ferroem; e acredito

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0205 · acabar com a guerra dos Astolan · 349 de prata · prazo: Dia 423 · de Gilela · cumprida, segura uma ameaça do mundo
- m0207 · matar 2 corças no Matagal de Vale do Corvo · 16 de prata · prazo: Dia 417 · de Leandro · as flores das covas sumiram, e o rastro é de casco · contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 99 de 100 e morre em 1

**O ranking da semana 59** (fama e peças): 1. Nynena (346) · 2. Ernesto (118) · 3. Aerion (104) · 4. Aemine (98) · 5. Mushag (88) · você: 26

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f03 · os mortos da masmorra se mexem em Várzea da Névoa
- f09 · o rio baixa em Pedra Verde
- f18 · o bando da toca cresce em Várzea da Névoa
- f13 · a serra treme de noite em Ribeira do Lobo
- f15 · os recrutadores levam os moços em Vale do Corvo

**Notícias que chegaram aqui** (as mais novas):
- Dia 412 (de Castro Branco): Um amigo some sem deixar recado em Castro Branco
- Dia 412: Gilino matou a sós um javali no Matagal de Vale do Corvo, com a besta de Ferord na mão
- Dia 412 (de Souto Negro): dizem que Vicente conta da história: no ano 997, o inverno da fome em Ermida Verde: o povo come a semente.
- Dia 409 (de Várzea Brava): dizem que raul, aventureiro, morreu em Várzea Brava (caçando para viver)
- Dia 408 (de Várzea da Névoa): Quem sai de noite não volta em Várzea da Névoa
- Dia 408: Alguém compra todo o metal da praça em Vale do Corvo (359 de metal sai de Vale do Corvo)

## O que é seu
**As peças que crescem com você** (a luta fácil não conta): malho Raro (i1206), nova na mão: 1 de 5 pontos para o grau 1 · Couro de Ferroem (i1147), nova na mão: 1 de 5 pontos para o grau 1
**A bancada de agora** (o que a matéria que você leva já dá aqui, e a chance): malho Comum 100% · elmo de malha Raro 95%; falta pouco: escudo Comum (falta 1 de madeira Comum) (`oficio.py forjar arma malho Comum`)

## Encomendas
Você entregou a encomenda de Nara. O que saiu dela ainda não se sabe.

**SUAS PEÇAS NO MUNDO**
- Dia 412: Gilino matou a sós um javali no Matagal de Vale do Corvo, com a besta de Ferord.
- Dia 405: Salvador matou a sós um javali no Brejo do Ferro, com a alabarda de Ferord.
- Em mão alheia (22). Aqui: Gilino (3 feitos), com a besta de Ferord; Úrsula, com a sua adaga; Lourenço, com a sua espada. Com mais 14 pessoas: `nome_lamina.py`

## Perguntas abertas
1. Onde vai ser a oficina? Nenhum ermo dá muito metal Raro: os dois que têm são veios pequenos, que levam meses para voltar. (tem 428 de prata; custa 300 e 18 blocos)  **a)** Vale do Corvo: forja maças com 2 de metal Incomum (perto de 41 de prata): perto de 80% saem Raras, em 7 blocos, sem gastar metal Raro; e a feira tem um pouco do Raro · **b)** Ribeira do Lobo, a 4 dias: Olímpia tira metal Raro nos Penhascos (35% por bloco, só 2 blocos por dia, porque ficam longe), até o veio secar; a forja de lá é mais fraca
2. Nível 12: um ponto para pôr  **a)** Força: 73 para 74 (com 75 a forja sobe 1) · **b)** Percepção: 52 para 53 (com 55 a forja sobe 1) · **c)** Vigor: 80 para 81 (com 85 a forja sobe 1)
3. A picareta, o serrote e a foice nascem com efeitos sorteados, mas esses efeitos são de forja e não ajudam a coletar. Falta a regra. O que vale?  **a)** fica assim: só o +1, +3 ou +5 conta · **b)** o Mestre propõe uma lista curta de efeitos de coleta para você aprovar

## SÓ O MESTRE
- a contagem no Matagal de Vale do Corvo: corça 14/14 · javali 5/6 · ratazana 12/12 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Isabel: Dom em arcano (escondido) · Alba: Dom em manha (escondido) · Danano: Dom em cura (escondido) · Lourenço: Dom em pacto (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- peças malditas longe daqui: 2
- a manha de quem está aqui: Úrsula, Treinado (274 blocos; gazua Comum) · Duarte, Iniciante (40 blocos; gazua Comum)
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- celeiro baixo: Pedra Verde (3 dias)
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 4 · f06 1 · f09 4 · f13 1 · f14 4 · f15 3 · f16 4 · f18 3 · f19 1 · f20 0; 4 barradas; 6 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): o herdeiro do erro (passo 4, a 1 estrada daqui, andou nesta semana) · os mortos da Cripta dos Miraves (passo 4, a 1 estrada daqui, andou nesta semana) · a guerra dos Astolan (passo 3, a 0 estradas daqui)
- dois fatos que não tocam o personagem (para a cena): Um amigo some sem deixar recado em Castro Branco · Gilino matou a sós um javali no Matagal de Vale do Corvo, com a besta de Ferord na mão
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Duarte, Jonas, Braggok, Rodrigo, Laura, Lourenço, Vesanado, Tarvok, Taskar, Mushag, Gilino
- a conta do dom desperto do personagem: pecas 4, graus 1, obra3 1, escuro 2
- classes: pedidos selados perto de abrir: Adelaide (2: visita), Águeda (2: segredo), Alba (2: recado), Alelia (2: recado), Beatriz (2: recado)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 1/6 · a próxima chave: heranca
- encomenda com história: O filho que vai (filho), de Nara, fase entregue, o desfecho cai no Dia 428
- a porta: a próxima batida no Dia 416, ou no primeiro dia com motivo
- duelo: o mundo volta a olhar no Dia 414
- não seguram a mão num duelo, aqui: Mushag, Úrsula, Vesanado
- céu (vento forte): vale em toda luta ao ar livre daqui; a luta debaixo de teto (taverna, casa, templo) leva `"teto": true` no cenário
- no chão em Vale do Corvo (soltas; quem fica com elas entra por evento): i0305 Lança de Cecília · i0306 Armadura de malha de Cecília · e mais 8
- o estado está inteiro.
