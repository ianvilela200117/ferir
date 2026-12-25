# MESA · turno 118 · Dia 380, noite (20h) · primavera · céu: limpo, o chão em lama, seca de madrugada
(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)

## Você
**Ferroem**, nível 10 · PV 162/162 · 348 de prata · em Vale do Corvo
Corpo: sem fome (fome 2) · sem sono (sono 4) · com forças (cansaço 4) · fôlego máximo −1
Ferida: braços · −2 no acerto (Dia 375; 3,5 de 7 dias de repouso) · conta o dia sem luta, sem ermo nem estrada, e com menos de 2 blocos pesados
```
Ferroem (nível 10, mão de Iniciante) · PV 162/162 · fôlego 15 · 2 ações (a mais: 1 pelo dobro do fôlego)
  malho Raro: acerto +12,5 · 1d12 × 11,25 (impacto), força × 1,21 · 2 de fôlego por golpe
  Defesa 35,5 · proteção: tronco 0,7 · braços 0,7 · pernas 0,7 · cabeça 3 · vê no escuro, resiste a veneno
  magia (fé): Mana 6/12 · sabe: cura, amparo · Conjuração −1 · Firmeza 27 · sem foco (lança com as mãos: Comum, −4) · sem amuleto: contra a magia, a armadura guarda 0,6
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i1147 Couro de Ferroem (Comum, 7/10) · EM USO, no corpo · i1148 martelo de forja Incomum (16/20) · ferramenta, na carga · afinada · i1149 Elmo de Ferroem (Comum, 10/10) · na guarda · Temível 20 · Robusta +3 · i1157 malho Comum (10/10) · na guarda · Gume +10% · Segundo Golpe ×1 · i1167 elmo de malha Comum (10/10) · na guarda · Não Quebra · Temível 20 · i1168 Tenaz de Ferroem (Incomum, 20/20) · ferramenta, na carga · remendo 8 · i1169 elmo de malha Incomum (20/20) · EM USO, na cabeça · Robusta +4 · Não Quebra · i1206 malho Raro (27/30) · EM USO, na mão · Segundo Golpe ×2
Carga: 1 de madeira Comum, 2 de poção de cura Comum, 1 de madeira Rara, 5 de comida, 6 de couro Comum, 3 de metal Raro, 8 de metal Comum (`ato.py comer carga` come da sua comida)
Treino: forja: 172 blocos (Treinado) · malho: 59 blocos (Iniciante) · comércio: 15 dias de negócio (Leigo) · coleta: 2 blocos (Leigo) · fé: 12 blocos (Leigo) · caça: 1 bloco (Leigo)
Magia: Mana 6 de 12 · a fé: Leigo (12 blocos) · sabe: remendar, cura, amparo · voto da lâmina (em Várzea Brava)
O VOTO da lâmina (feito em Várzea Brava): não pôr em uso arma de corte nem de ponta. QUEBRAR o voto apaga a Mana, tira a magia da fé e deixa uma marca (o Voto Quebrado), que só sai com a penitência de um clérigo Mestre. Das suas peças de hoje, nenhuma o quebra; quebra a arma de corte ou de ponta (adaga, espada, machado, lança, montante, alabarda, arco, besta): guardar pode, pôr em uso não.
Povo: anão, 31 anos (o que muda: `povos.py ver anão`).
HABILIDADES (4 de 4 vagas): **O Tranco de Luta** Aprendiz, 10 de 30 marcas (de luta: pronta) · **O Giro do Malho** Aprendiz, 14 de 30 marcas (Arte pequena, `fazer giro do malho`: 1 de fôlego (além do da arma), 1 ação) · **O Malho Quente** Adepto, 36 de 80 marcas (calor até 3: prumo 0) · **A Têmpera Certa** Aprendiz, 14 de 30 marcas (uma vez por dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas
BUILD: 3 pontos livres (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra); vagas 4 de 4; nós: o Tranco de Luta, o Olho de Matéria, a Têmpera Certa, a Batida Firme, a Guarda de Bigorna, o Malho Quente, a Liga Dura
Ensinam aqui (`habilidade.py ensina QUEM CHAVE`): Fábio [fabio] o Empurrão (empurrao: joga para longe), de graça · Gilela [gilela] a Varrida (varrida: pega dois) e a Ombrada (ombrada: empurra e tonteia) e mais 1, de graça · Nuno [nuno] a Rasteira (rasteira: vai derrubando), de graça · e mais 8 (`habilidade.py ensina`)
CORPO: Força 72 (+9, 3d6), Agilidade 30 (+1), Vigor 80 (+11, 4d6)
MENTE: Inteligência 60 (+7, 2d6), Sabedoria 56 (+6, 1d6+1d3), Percepção 51 (+5, 1d6)
PRESENÇA: Carisma 39 (+2), Astúcia 45 (+4, 1d3), Empatia 51 (+5, 1d6)
ESPÍRITO: Vontade 66 (+8, 2d6+1d3), Sorte 47 (+4, 1d3), Afinidade 60 (+7, 2d6)
NÍVEL 10 · 60 de 100 de experiência (hoje 10 de 100) · subida posta: Percepção +2, Inteligência +1, Força +2
ALCUNHAS: o Sangue de Urka (a boa se recusa: `dons.py alcunha tira NOME`)
TÍTULO: nenhum vale agora. Pode valer: o Sangue de Urka (+2 de coragem na luta) (`dons.py titulo NOME`, num povoado)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
CLASSE: o Malhador (Comum) · Recebida · o Malho Quente no Adepto · para Firmada: um feito de dureza 3 com a classe
ÚNICA: a Última Martelada, no veio FUNDO (`oficio.py martelada OBRA parte=tecnica`; 1 por obra) · sempre: o Olho de Oficina, a Mão de Vila
PISTA: Inácio fala do Temperador (Incomum): «a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre»
PEDIDO: Constança confia em você e pede: guardar um segredo que lhe confia e trazê-lo de volta na hora certa (até o Dia 440; paga 25 de prata)
PEDIDO: Eulália confia em você e pede: guardar um segredo que lhe confia e trazê-lo de volta na hora certa (até o Dia 440; paga 25 de prata)
**O fio** (`fio.py ver`): 4 de 5 camadas · tome a herança (O Martelo do Lobo): está com Nynena
ORGULHO: +1 de 20 · vai embora se a loja comprar: malho Raro (i1206): Vontade +1
Improviso (`magia_mundo.py improviso`): mexe em corpo, medo, palavra e mortos, e ferro (só o miúdo) · restam 3 de 3 hoje

## Aqui
**Vale do Corvo** · comida no lugar: 80.154 · há cama
Quem está aqui: Gilela, senhora (Talhador; No Mesmo Corte), Hilda (da casa dos Orirena; Pelejador; o Convite), Nuno, capitão (Hasteiro; a Ponta e o Conto), Leandro, lavrador, Herorino, guarda (Lanceiro; o Salto da Vara), Pedro, criança, Osoro, guarda (Lanceiro; o Salto da Vara), Simão (o mestre ferreiro da capital; Mestre de Molde; o Molde), Tomé, ferreiro (Malhador; a Última Martelada), Urko, coureiro (Curtidor; o Avesso), Graça, mercadora (Mascate; de Porta em Porta), Fausto, mercador (Mascate; de Porta em Porta), Selina, mercadora (Cambista; o Papel que Vale Prata), Tisso, taverneiro (Cambista; o Papel que Vale Prata), Águeda, taverneira (Esgrimeiro; a Meia-Volta), Sancho, curandeiro (Catador; o que Ficou no Chão) e mais 24

**O que dá para fazer, e o que custa** (1 bloco = 4 horas):
- comer: 1 de prata, fome −3 (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)
- dormir: cama por 2 de prata, que vale 6 blocos (um dia) a contar de quando se paga; cada bloco tira 3 de sono e de cansaço (no chão, 2) e devolve PV (`ato.py dormir N`)
- trabalhar (aprendiz): 3 de prata por bloco, esforço pesado; a jornada são 2 blocos pagos por dia (hoje: 0 de 2) (`ato.py trabalhar N`)
- treinar uma arma (pesado: `ato.py treinar N ARMA`) · descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)

## O mercado
**Vale do Corvo** · 3.977 de povo · a loja tem 5.875 de prata (sem prata, ela não compra) · comprar custa 11% a mais (1% que o mercador do balcão puxa) · a loja paga 59% do preço pelos bens e 40% do valor pelas peças (a sua mão em comércio: Leigo; o mercador do balcão: −1 nos bens); o seu Carisma: 3% a menos
**Os bens, de 10 em 10** (o que você paga/o que a loja paga): comida 20/9 (caro hoje, você leva 5) · lenha 14/7 (caro hoje) · carvão 23/11 · sal 34/17 · metal Comum 37/18 (você leva 8) · couro Comum 21/10 (você leva 6) · osso Comum 12/5 · madeira Comum 23/11 (você leva 1) · erva Comum 23/11 · água benta 36/16 · tocha 12/5
**Os bens, um a um** (o que você paga/o que a loja paga): pano 6/2 · remédio 9/4 · ferramenta 14/6 · metal Incomum 20/10 · couro Incomum 14/6 · osso Incomum 7/3 · madeira Incomum 14/6 · erva Incomum 14/6
**A feira rara** (o que há, o preço de uma e o que a loja paga): metal Raro 8, a 253 (paga 122; você leva 3) · couro Raro 9, a 158 (paga 76) · osso Raro 8, a 60 (paga 28) · madeira Rara 20, a 148 (paga 74; você leva 1) · erva Rara 10, a 150 (paga 73)
**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): **Comum:** poção de cura (você leva 2; a loja paga 3), a 7; antídoto, frasco de fogo, de fumo, pedra de prender, poção de coruja, de quebra-maldição, óleo de brasa, a 6; pedra de bênção, de escudo, de medo, de seta, poção de Mana, de sapo, óleo de fera, a 7; frasco de visgo, poção de cinza, de fúria, de guarda, de vigília, a 10; frasco de ácido, poção de fôlego, a 8 · **Incomum:** poção de cura, a 31; mais 24, de 20 a 89 · **Rara:** 9, de 296 a 677.
**A prateleira** (cada uma nova, com um id de cada feitio; no parêntese, quantas iguais):
- Comum, a 8: elmo de couro i0038 · elmo de malha i0040
- Comum, a 10: adaga i0031 (18) · amuleto i0055 (2) · gazua i0071 (2)
- Comum, a 30: espada i0032 (13) · maça i0033 (22) · machado i0034 (12) · lança i0035 (5) · arco i0036 · armadura de couro i0037 (55) · armadura de malha i0039 · escudo i0041 · varinha i0057 · símbolo i0058 · Cartilha do arcano i0059 · talismã i0061 · Breviário da fé i0065 · Folhas do verde i0066 · Manual do guarda-arcano i0070
- Comum, a 50: cajado i0060
- Incomum, a 45: elmo de malha i0050
- Incomum, a 60: amuleto i0062 · gazua i0073
- Incomum, a 180: espada i0042 · lança i0043 · armadura de couro i0044 · escudo i0045 · machado i0046 · arco i0047 · armadura de malha i0049 · varinha i0063 · símbolo i0064 · Tratado do fogo i0067 · O Caderno do Arrombador i1140 · Tratado do Gelo i1141
- Incomum, a 240: Besta de Ferord i0752
- Incomum, a 300: montante i0048 · cajado i0069
- gastas: i0948 maça Comum (5/10), a 27 · i0994 maça Comum (5/10), a 27
- acima da sua bolsa: Raro (de 360 a 1.080): amuleto, arco, armadura de malha, escudo, espada e mais 2
**O balcão** hoje paga 24% do que pagaria por qualquer peça, porque comprou há pouco (o balcão tem 4 lugares ocupados; desocupa um a cada 7 dias, e volta ao preço inteiro em 28 dias). **As suas peças**, o que a loja paga hoje por uma: i1149 Elmo de Ferroem (Comum, 10/10): 0 · i1157 malho Comum (10/10): 4 · i1167 elmo de malha Comum (10/10): 0
Negociar não gasta bloco (`mercado.py ...`): `comprar BEM N` · `vender BEM N` · `vender tudo` · `comprar ITEM` · `vender ITEM` · `preco BEM N` · tudo, com os ids e os preços: `mercado.py ver`

## A oficina
**Vale do Corvo:** grande forja (+3) · conserta, pago, até o Único
Mão: forja Treinado (172 blocos de bancada; Mestre aos 375 e uma obra Épica)
Preparo (+2 cada, na obra que ele alcança): receita: até o Raro · ajudante: não há · fogo: até o Raro · bigorna: até o Raro
Ferramentas (somam na Lei do Valor): martelo de forja: i1148 martelo de forja Incomum, +4 · tenaz: i1168 Tenaz de Ferroem (Incomum), +3
Os efeitos das ferramentas em uso (o mesmo efeito em duas vale o maior; o prumo soma, até 5): afinada +1, remendo 8 por bloco
O Olho de Oficina lê as peças de quem está aqui: Alba: Espada de Alba (Raro), Armadura de malha de Alba (Raro), Escudo de Alba (Incomum) · Gilela: Espada de Gilela (Incomum), Armadura de malha de Gilela (Raro), Escudo de Gilela (Incomum) · Mushag: Lança de Mushag (Raro), Armadura de malha de Mushag (Incomum), Escudo de Mushag (Comum) · Nuno: Espada de Nuno (Raro), Armadura de malha de Nuno (Incomum), Elmo de malha de Nuno (Incomum), Escudo de Nuno (Incomum) · Tarvok: Montante de Tarvok (Raro), Armadura de malha de Tarvok (Incomum) · Taskar: Espada de Taskar (Incomum), Armadura de malha de Taskar (Raro), Escudo de Taskar (Incomum)
Matéria na carga: 1 de madeira Comum, 1 de madeira Rara, 6 de couro Comum, 3 de metal Raro, 8 de metal Comum
Na bancada (`oficio.py ver` mostra a Lei do Valor inteira; `oficio.py pede arma espada Comum`, a matéria e a chance de uma obra). Os quatro dados da obra Comum, hoje: MATÉRIA +22 · PROCESSO +30 · TÉCNICA +30 · ACASO +12
- consertar Couro de Ferroem (i1147, 7/10): você, 1 bloco e 1 de couro Comum; pago, 2 de prata e 1 bloco de espera
- consertar malho Raro (i1206, 27/30): você, 1 bloco e 1 de metal Raro (o remendo: 8 por bloco); pago, 108 de prata e 1 bloco de espera
Outras ordens: `oficio.py forjar arma espada Comum` · `consertar ITEM` (ou `consertar ITEM pago`) · `ajustar ITEM` (grau 2) · `jornal N`, 6 de prata por bloco (hoje: 0 de 2)

## A caça e a coleta
- **o Matagal de Vale do Corvo** (floresta, borda), a 1 bloco [`matagal_de_vale_do_corvo`] · caça: corça (há fartura), javali (há fartura), ratazana (há fartura) · tira-se: madeira Comum (há fartura; você: 99% por bloco), erva Comum (é raro ver; você: 34% por bloco)
- A sua mão: caça Leigo, coleta Leigo (a conta do rastro e da coleta: `caca.py ver`) · `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` · `caca.py coletar BEM [ERMO] [blocos=N]`

Os bichos daqui, pelo grau (`bichos.py ameaca ESPECIE` diz o que se sabe): ratazana F · corça F · javali E

**Quem se contrata aqui** (`caca.py contrata ID dias=N`; todos os 13: `contrato.py ver`): Fábio [`fabio`], nível 32, maça Iniciante, 24 por dia · Osoro [`osoro`], nível 30, lança Iniciante, 24 por dia
Quem tira a Rara, aqui não há: o mais perto é Inês [`ines`], mineira, em Castro Branco (2 dias de estrada; metal Raro: 17% por bloco nas Grutas do Vento, a 1 bloco).

## A magia daqui
Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler 10 · cura 3 o lance · bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar: Comum 10, Incomum 60, Rara 360 de prata. Cada um ensina a 6 de prata por bloco (quem cobra outro preço, a linha diz), até 2 blocos por dia
- Nara: lança de fogo, estilhaço, seta e mais 5 · ensina a 10 de prata por bloco
- Rodrigo: lança de fogo, seta, escudo e mais 5
- Fábio: palavra verdadeira, cura, bênção e mais 4 · lê maldição, dom e peça
- Jonas: lança de fogo, seta, escudo e mais 4
- Grurkok: castigo, palavra verdadeira, cura e mais 4 · lê maldição, dom e peça
- e mais 4 que sabem magia: Urraca, Feroria, Violeta, Daninina
- um truque da casa (1 de prata): 26 daqui sabem (quem e qual: `gente.py quem`)
- Sancho: trata ferida, também a grave (2 de prata e um remédio; um tratamento por dia)
- a sua ferida: `mercado.py comprar remédio 1` e `magia_mundo.py tratar eu quem=sancho`
- o santuário (+3): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)
- o altar ensina a você os feitiços da fé, sem cobrar: `magia_mundo.py estudar FEITICO santuario`

## A botica e as poções
**Vale do Corvo:** botica de cidade (+2) · a leva Comum: 1 bloco pesado, 4 de matéria, rende 2 doses (`alquimia.py pede cura Comum`)
Poções: 2 de poção de cura Comum
Hoje: 0 poções bebidas de 2 sem enjoar · cura recebida 0 de 81 (o teto do dia)

## O encanto
Vale do Corvo: oficina de runas (+2) (`encanto.py ver`)

De outros povos, aqui (meio-orcs: Urko, Braggok, Mushag, Grurkok; pequeninos: Tisso; anões: Tarvok, Taskar).

**Estradas daqui** (`viagem.py ir DESTINO`):
- para Castro do Sal: 2 blocos; tranquila · FECHADA (a guerra dos Astolan)
- para Várzea da Névoa: 4 blocos; tranquila (você já andou nela)

**O que a gente daqui lembra de você:**
- Gilela, Hilda, Nuno e mais 36: gostam de você (+2) — ouviram falar de Ferroem, o Sangue de Urka
- Simão: gosta de você (+3) — ouviu falar de Ferroem, o Sangue de Urka; Dia 346: Ferroem mandou recado de Várzea Brava: assume a dívida de Ferord comigo, a mão na minha bigorna, sem paga, e vem pagar o favor

**O quadro de missões daqui** (`missoes.py toma MID`):
- m0190 · acabar com a guerra dos Astolan · 360 de prata · prazo: Dia 394 · de Gilela · cumprida, segura uma ameaça do mundo
- m0192 · matar 2 corças no Matagal de Vale do Corvo · 16 de prata · prazo: Dia 391 · de Leandro · há casa sem carne desde a lua nova · contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 99 de 100 e morre em 1

**O ranking da semana 55** (fama e peças): 1. Nynena (346) · 2. Ernesto (118) · 3. Aerion (104) · 4. Aemine (98) · 5. Mushag (88) · você: 24

**As frentes que você conhece** (pelos sinais; `frentes.py investigar FID`):
- f18 · o bando da toca cresce em Várzea da Névoa
- f13 · a serra treme de noite em Ribeira do Lobo
- f03 · os mortos da masmorra se mexem em Várzea da Névoa
- f15 · os recrutadores levam os moços em Vale do Corvo
- f06 · o mercador compra todo o metal que acha em Vale do Corvo

**A caixa** (pedidos com prazo; `caixa.py pergunta XID` abre a pergunta; `caixa.py responde XID LETRA` cumpre):
- cx0014 · Lucinda: é a pergunta 1, abaixo · prazo: Dia 383 (em 3 dias) · calar: c · (dá para fazer até o Dia 389; no Dia 380, na conversa: `porta.py faz`, Empatia, 34% (com `calma` no fim, 46%) · pelo medo: `porta.py faz aperta`, Força, 71% (com `calma` no fim, 81%))

**Notícias que chegaram aqui** (as mais novas):
- Dia 380 (de Várzea da Névoa): Ferroem é do sangue do mestre Urka: agora o chamam de o Sangue de Urka
- Dia 380 (de Ribeira da Névoa): Justa morreu; ficam Davi (cônjuge), Gilanado (pai/mãe)
- Dia 380 (de Ribeira da Névoa): Salvador matou a sós um javali no Brejo do Ferro, com a alabarda de Ferord na mão
- Dia 379 (de Ribeira da Névoa): Baltasar matou Justa em Ribeira da Névoa: levava uma espada Incomum, obra de Ferroem
- Dia 379 (de Ribeira da Névoa): Brites matou a sós um javali no Brejo do Ferro, com a besta de Ferord na mão
- Dia 379 (de Penha das Rosas): Dora matou a sós um lobo no Souto das Águas, com a besta de Ferord na mão

## O que é seu
**As peças que crescem com você** (a luta fácil não conta): malho Raro (i1206), nova na mão: 1 de 5 pontos para o grau 1 · Couro de Ferroem (i1147), nova na mão: 1 de 5 pontos para o grau 1
**A bancada de agora** (o que a matéria que você leva já dá aqui, e a chance): malho Comum 100% · elmo de malha Raro 92%; falta pouco: escudo Comum (falta 1 de madeira Comum) (`oficio.py forjar arma malho Comum`)

## Encomendas
O que a sua obra fez, ou o que se deu sem ela: Dia 376: A lâmina da conta velha. Baltasar matou Justa em Ribeira da Névoa: levava uma espada Incomum, obra de Ferroem

**SUAS PEÇAS NO MUNDO**
- Dia 377: Dora matou a sós um lobo no Souto das Águas, com a besta de Ferord.
- Dia 377: Salvador matou a sós um javali no Brejo do Ferro, com a alabarda de Ferord.
- Em mão alheia (12). Aqui: Gilino (1 feito), com a besta de Ferord; Herorino, com a alabarda de Ferord. Com mais 10 pessoas: `nome_lamina.py`
**O que se conta:** Um guarda sem dois dedos viu muito homem morrer para aço melhor que o seu. Nunca viu um que apanhasse de aço duas vezes melhor e saísse andando. Desse, ele diz, a morte desistia.

## Perguntas abertas
1. [cx0014] Lucinda pede que você cobre Jorano: deve 10 de prata, e ri de quem pede (prazo: Dia 383; calar vale "dizer não")  **a)** aceitar, por 3 de prata (no Dia 380, 34% na conversa, 71% pelo medo) · **b)** aceitar sem cobrar: Lucinda não esquece · **c)** dizer não
2. O favor a Simão. Ferord ficou devendo um (a Mão de Reparo), e Fenrir ficou devendo outro (Simão olhou o martelo dele, no Dia 256). O preço que Simão pede por cada um: uma espada Incomum, com a matéria dele, 3 blocos. Quais você paga?  **a)** os dois, antes do martelo (6 blocos, uns 2 dias) · **b)** só o de Ferord, que você já assumiu (3 blocos)
3. Como forja o martelo Raro?  **a)** com paciência: 98% de sair Raro, 1,2 efeito em média, 14 blocos (uns 5 dias) · **b)** com paciência e capricho: 99%, 1,4 efeito em média, 19 blocos (uns 7 dias) · **c)** o mais rápido: 92%, 1,1 efeito em média, 9 blocos (uns 3 dias)
4. Sobra 1 metal Raro. Faz também uma tenaz Rara, para somar mais em toda obra?  **a)** sim, depois do martelo: compra 1 madeira Rara (148 de prata); 98% de sair Rara, 14 blocos · **b)** não: guarda o metal e a prata

## SÓ O MESTRE
- a contagem no Matagal de Vale do Corvo: corça 14/14 · javali 6/6 · ratazana 12/12 · acaso 1% por bloco
- os dons de quem está aqui (os talentos: `talento.py mestre aqui`): Isabel: Dom em arcano (escondido) · Alba: Dom em manha (escondido) · Lourenço: Dom em pacto (escondido)
- talento e dom de Ferroem: Negado em haste, Jeitoso em couro, Prodígio em pacto · inclinação do jogador: forja
- magia de Ferroem: Mana 6 de 12 · a fé: Leigo (12 blocos) · sabe: remendar, cura, amparo · voto da lâmina (em Várzea Brava)
- peças malditas longe daqui: 2
- a manha de quem está aqui: Úrsula, Treinado (268 blocos; gazua Comum) · Duarte, Iniciante (40 blocos; gazua Comum)
- a Fome da Serra dorme na câmara do tesouro até o Dia 421 (`dragoes.py covil covil_dos_sinos_3`)
- as frentes, pelo passo de 6 (`frentes.py mestre` diz o nome e o que cada uma faz): f03 3 · f06 1 · f09 3 · f13 1 · f14 3 · f15 3 · f16 4 · f18 3 · f19 0; 4 barradas; 6 no desfecho
- a pauta do diretor (o que pode entrar em cena hoje): a guerra dos Astolan (passo 3, a 0 estradas daqui) · o herdeiro do erro (passo 3, a 1 estrada daqui) · a horda da toca do Souto das Águas (passo 3, a 1 estrada daqui)
- dois fatos que não tocam o personagem (para a cena): Salvador matou a sós um javali no Brejo do Ferro, com a alabarda de Ferord na mão · Justa morreu; ficam Davi (cônjuge), Gilanado (pai/mãe)
- rivais que estão aqui (as habilidades: `habilidade.py mao quem=ID`): Duarte, Jonas, Braggok, Rodrigo, Laura, Lourenço, Vesanado, Tarvok, Taskar, Mushag, Gilino
- a conta do dom desperto do personagem: pecas 3, graus 1, obra3 1, escuro 1
- classes: pedidos selados perto de abrir: Águeda (2: segredo), Alba (2: recado), Bento (2: vinganca), Boskul (3: visita), Catarina (2: visita)
- o fio: o mestre Urka · erro aprendiz · o inimigo Vesanado (1/1), relógio 0/6 · a próxima chave: heranca
- a porta: a dívida velha, de Lucinda, fase pedida
- duelo: o mundo volta a olhar no Dia 383
- não seguram a mão num duelo, aqui: Mushag, Úrsula, Vesanado
- o caminho da classe: o elo 2 abre no Dia 454
- céu (limpo, o chão em lama): vale em toda luta ao ar livre daqui; a luta debaixo de teto (taverna, casa, templo) leva `"teto": true` no cenário
- no chão em Vale do Corvo (soltas; quem fica com elas entra por evento): i0305 Lança de Cecília · i0306 Armadura de malha de Cecília · e mais 7
- o estado está inteiro.
