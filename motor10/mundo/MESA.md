# MESA · a criação · Dia 310, noite (20h) · inverno · ano 1218 do Reino de Belogar

**O mundo:** Belogar: 16 lugares de povo (9.663 pessoas em número), 193 com nome, 51 aventureiros rivais, 8 masmorras, 825 anos de história.
O personagem ainda não nasceu: o jogador escolhe o povo, o berço, a inclinação e a build, e diz o nome; o dado do mundo faz o resto, uma vez. A oferta inteira (o que cada técnica e cada classe faz): `cria.py ofertas`, ou `cria.py ofertas berco=LETRA`.

OS POVOS (cada um é o melhor numa coisa (+) e o pior noutra (−). O caminho forte: o dado do talento rola 3 vezes e vale o melhor, e ali ninguém nasce lerdo; o contra: rola 2 vezes e vale o pior. Só o humano tem a segunda inclinação):
  a) humano: o que aprende depressa, e aprende o que quiser.
     + A SEGUNDA INCLINAÇÃO E A PRESSA: escolhe dois caminhos (os outros povos, um só), e o segundo, qualquer um, vale como caminho forte; a experiência rende 25% a mais; as marcas de habilidade rendem 25% a mais.
     − NENHUM DOM DE SANGUE: nenhum atributo acima, nenhum traço, cego no escuro, e a vida curta.
     Atributos: os de quem nasce, sem tirar nem pôr. Caminho forte: o da segunda inclinação, à escolha. Vive até 90 anos.
  b) anão: duro, teimoso e lento; o ferro lhe obedece, e do perigo ele não corre.
     + A FORJA E A MINA: +4 em cada uma das três partes de trabalho da obra de metal (a Matéria, o Processo e a Técnica); +12 ao tirar metal; +2 em achar a armadilha e a passagem na pedra (cripta, mina, ruína); vê no escuro; o veneno pega pela metade.
     − LENTO: a menor Agilidade de todos: age tarde e apanha mais; −4 ao colher erva; −4 ao fugir (do bicho e na estrada); −3 na Conjuração do verde.
     Atributos: Vigor +10, Vontade +10, Força +5, Agilidade −15, Carisma −5. Caminhos fortes: a forja · a coleta (o contra: o verde). Vive até 300 anos.
  c) elfo: leve, de olho longo e de vida longa; acerta de longe, e quebra de perto.
     + O TIRO E O OLHO: a maior Agilidade e a maior Percepção de todos, e a vida mais longa; +3 no acerto do arco e da besta; +20% no dano do arco e da besta; +4 no rastro; +2 em achar a armadilha e a passagem escondida; vê no escuro.
     − FRÁGIL: o menor Vigor de todos (o PV), e pouca Força: a arma e a armadura pesadas lhe pesam.
     Atributos: Agilidade +15, Percepção +15, Afinidade +5, Força −15, Vigor −15. Caminhos fortes: o arco e a besta · o verde (o contra: as armas de peso). Vive até 800 anos.
  d) meio-orc: forte como o pai orc, e mais perigoso quando sangra; ninguém confia nele.
     + A FORÇA E A FÚRIA: a maior Força de todos; ferido abaixo de metade do PV, +2 no acerto e +20% no dano de perto (a fúria); +2 em arrombar; vê no escuro.
     − A GENTE DESCONFIA: o menor Carisma de todos; −4 em todo pedido a gente de outro povo; a opinião de quem o conhece vale 2 a menos no pedido e no ensino, até zero (entre os seus, não); a loja cobra 10% a mais dele; −3 na soma do encanto.
     Atributos: Força +20, Vigor +5, Afinidade −10, Inteligência −10, Carisma −15. Caminhos fortes: as armas de peso · as armas de haste (o contra: o encanto). Vive até 75 anos.
  e) pequenino: miúdo, sortudo e sem medo; ninguém o vê chegar, e ninguém o alcança.
     + SEM MEDO E SEM SER VISTO: a maior Sorte de todos; +8 em andar escondido; +8 ao fugir (do bicho e na estrada); coragem +4 diante do que apavora.
     − MIÚDO: a menor Força de todos; a arma pesada (o machado, o montante, a alabarda, o martelo, o malho) lhe pede 10 de Força a mais; a armadura de gente grande não lhe serve até um ferreiro ajustar.
     Atributos: Agilidade +10, Vontade +5, Vigor +3, Percepção +3, Força −20, Sorte +15. Caminhos fortes: a manha · o comércio (o contra: as armas de haste). Vive até 130 anos.
  f) gnomo: miúdo, curioso e de mão fina; a runa e o mecanismo não têm segredo para ele.
     + O ENCANTO E O MECANISMO: a maior Afinidade de todos; +3 na soma do encanto; +4 de Mana; +10 em abrir fechadura; +10 em desarmar armadilha; vê no escuro.
     − FRACO DE BRAÇO: pouco PV e pouca Força; −6 ao tirar metal; −6 ao tirar madeira; a armadura de gente grande não lhe serve até um ferreiro ajustar.
     Atributos: Afinidade +20, Agilidade +5, Força −15, Vigor −8, Inteligência +10. Caminhos fortes: o encanto · o arcano (o contra: as armas de peso). Vive até 400 anos.

OS BERÇOS (2) E AS BUILDS DE CADA UM (4; entre parênteses, tudo o que ela leva e, na primeira vez, o que a técnica faz; no fim, a classe e a única dela):
  a) da casa dos Matos, Eulália (ferreira) em Várzea Brava · leva 30 de prata · na luta: fraco
    a) Quebra-Escudo (martelo e couro): Golpe de Quebra (vence armadura) + Empurrão (joga para longe); Maceiro, com Quebra-Dedo
    b) Muralha (martelo, escudo e couro): Tranco de Luta (tira o turno) + Pele de Ferro (mais Defesa, sem ação); Guarda-Linha, com a Linha no Chão · muda: 15 de prata; 2 de metal Comum
    c) Ferreiro de Batalha (malho e couro): Tranco de Luta + Giro do Malho (bate em volta); Malhador, com a Última Martelada
  b) da casa dos Valente, Oselino (caçador) em Ponte da Cruz; parentes vivos: Jordão · leva 20 de prata · na luta: abaixo do meio
    a) Tocaia (arco, adaga e couro): Mira Firme (espera e acerta mais) + Pé de Lebre (recua longe) + Bote da Tocaia (fere mais quem caiu); Mateiro, com o Vento na Cara
    b) Seta Ligeira (arco, adaga, couro e capuz): Tiro Andando (recua e atira) + Flecha de Brasa (queima); Seteiro, com Duas na Corda · muda: 5 de prata
    c) Espera de Javali (lança, escudo, couro e capuz): Guarda de Ponta (fere quem chega) + Gancho (puxa e derruba); Curtidor, com o Avesso · muda: 0 de prata; 1 de comida; 1 de couro Comum
  c) da casa dos Amado, Crispim (guarda) em Várzea da Névoa · leva 30 de prata · na luta: no meio
    a) Muro de Espada (espada, escudo e malha): Corte Fundo (deixa sangrando) + Riposta (revida quem erra); Guarda-Linha, com a Linha no Chão
    b) Alabarda da Ronda (alabarda, malha e elmo): Guarda de Ponta + Estocada Longa (alcança mais) + Varrida (pega dois); Piqueiro, com a Cancela
    c) Maça da Ronda (maça, escudo e malha): Guarda de Bigorna (mais Defesa) + Golpe de Quebra; Maceiro, com Quebra-Dedo
  d) da casa dos Pardo, Fausto (mercador) em Vale do Corvo · leva 120 de prata · na luta: fraco
    a) Faca de Balcão (adaga e couro): Passo Fantasma (bate e recua) + Guarda de Bigorna; Tropeiro, com o Fiado
    b) Espada de Escolta (espada e capuz): Corte Fundo + Arco de Aço (bate em volta); Pelejador, com o Convite · muda: 110 de prata
    c) Cobrador (maça e couro): Golpe de Quebra + Empurrão; Maceiro, com Quebra-Dedo · muda: 80 de prata
  e) criado no santuário por Grurkok (sacerdote) em Vale do Corvo · leva 10 de prata · na luta: fraco
    a) Mão que Fecha (maça e couro): Mão que Estanca (fecha o sangue) + Guarda de Bigorna + Dedo no Nervo (ele golpeia pior); Erveiro, com o Emplastro Mascado
    b) Martelo do Altar (maça, símbolo e couro, e magia): Golpe de Voto (Mana vira dano) + Empurrão; Benzedor, com o Mal em Mim · muda: 0 de prata; 2 de erva Comum; ganha o feitiço bênção; ganha o feitiço juízo
    c) Porta do Santuário (lança, escudo e couro): Manter à Distância (fere quem vem) + Guarda de Ponta; Guarda-Linha, com a Linha no Chão · muda: 0 de prata
  f) da casa dos Astolan, Valada (senhora) em Pedra Verde · leva 80 de prata · na luta: forte
    a) Duelista da Casa (espada Incomum, escudo e malha): Corte Fundo + Passo Fantasma; Pelejador, com o Convite
    b) Montante da Casa (montante Incomum, malha e elmo): Riposta + Passo Fantasma; Esgrimeiro, com a Meia-Volta · muda: 5 de prata
    c) Lança de Torneio (lança Incomum, escudo e malha): Manter à Distância + Estocada Longa; Lanceiro, com o Salto da Vara
  g) aprendiz na torre com Tomásia (maga) em Várzea da Névoa · leva 20 de prata · na luta: no meio
    a) Voz da Torre (cajado e couro, e magia): Mana Curta (poupa Mana) + Pé de Lebre + Dardo de Mana (fere por 1 de Mana); Conjurador, com a Palavra na Boca
    b) Riscador da Torre (cajado e couro, e magia): Corrente (feitiço cresce) + Pé de Lebre + Sinal de Amarra (prende no lugar); Riscador, com o Risco de Giz · muda: 5 de prata; perde o feitiço escudo
    c) Lâmina e Faísca (adaga, varinha e couro, e magia): Corrente + Passo Fantasma; Guarda-Linha, com a Linha no Chão · muda: 5 de prata; perde o feitiço escudo
  h) criado por Olga (bruxa) em Ribeira da Névoa · leva 10 de prata · na luta: abaixo do meio
    a) Sangue Pago (talismã, adaga e couro, e magia): Rito de Veia (vida vira dano) + Mana Curta; Selador, com a Hora Emprestada
    b) Erva Ruim (talismã, adaga e couro, e magia): Mana Curta + Pé de Lebre + Cobrança (fere quem o feriu); Erveiro, com o Emplastro Mascado [de ofício] · muda: 5 de erva Comum
    c) Faca da Encruzilhada (adaga, talismã e couro, e magia): Rito de Veia + Passo Fantasma; Gumeiro, com Sangue nos Olhos
  i) criado por Aldo (druida) em Ermida Verde · leva 10 de prata · na luta: no meio
    a) Casca e Espinho (cajado e couro, e magia): Guarda de Bigorna + Pé de Lebre; Silvano, com a Pele Emprestada
    b) Flecha do Ermo (arco e couro, e magia): Tiro Firme (parado, acerta mais) + Pé de Lebre; Seteiro, com Duas na Corda · muda: perde o feitiço espinho
    c) Mão de Folha (cajado e couro, e magia): Mão que Estanca + Corrente + Cipó de Espinho (fere e puxa); Erveiro, com o Emplastro Mascado · muda: 5 de erva Comum; 2 de comida; perde o feitiço raízes
  j) aprendiz de botica com Lucinda (alquimista) em Várzea da Névoa · leva 20 de prata · na luta: fraco
    a) Faca e Frasco (adaga e couro): Corte Fundo + Pé de Lebre + Dose Ruim (corrói e atrapalha); Destilador, com a Gota Forte [de ofício]
    b) Flecha de Botica (arco, adaga e couro): Flecha de Brasa + Tiro Firme; Seteiro, com Duas na Corda · muda: 5 de prata; 3 de erva Comum
    c) Foice Curta (adaga e couro): Passo Fantasma + Pé de Lebre + Dedo no Nervo; Erveiro, com o Emplastro Mascado · muda: sem poção de cura Comum
  k) criado na rua, ao pé de Úrsula (ladina) em Vale do Corvo · leva 10 de prata · na luta: fraco
    a) Faca de Beco (adaga, couro e gazua): Corte Fundo + Passo Fantasma; Esgueiro, com o Casaco Vazio
    b) Flecha do Telhado (arco, adaga, capuz e gazua): Tiro Andando + Tiro Firme; Seteiro, com Duas na Corda
    c) Duelista de Taverna (espada, capuz e gazua): Teima (ferido, acerta mais) + Passo Fantasma + Areia nos Olhos (ele golpeia pior); Pelejador, com o Convite

A INCLINAÇÃO (3; o humano escolhe também a segunda, 5): a) fio · b) haste · c) peso · d) tiro · e) forja · f) couro · g) caça · h) coleta · i) comércio · j) cura · k) alquimia · l) encanto · m) manha · n) arcano · o) fé · p) verde · q) pacto

## Perguntas abertas
1. Que povo? → as letras de OS POVOS, acima
2. Que berço? → as letras de OS BERÇOS, acima
3. Que inclinação? → as letras de A INCLINAÇÃO, acima
4. Que build? → a, b ou c: as três builds do berço escolhido, acima
5. Só se é humano: a segunda inclinação? → as letras de A INCLINAÇÃO, ou r: nenhuma, acima
6. Em que veio nasce a sua única? (a habilidade que só a sua classe tem; à escolha: sem resposta, ela nasce como a de todo mundo)  **a)** FUNDO: mais forte (já nasce com os números do degrau de cima), pelo dobro do preço; na luta, o deixa exposto até o fim da rodada; fora dela, 1 de cansaço · **b)** LARGO: um uso a mais; a vez a mais custa o dobro e 1 de cansaço · **c)** LEVE: metade do preço e sem gastar ação, com três quartos da força · não muda nada em: Tocaia, Martelo do Altar, Faca e Frasco · **d)** COMO TODO MUNDO: a regra de sempre

**Para nascer:** `turno.py responde "1a.2c.3e.4b"` e `cria.py nasce nome=NOME`, ou de uma vez `cria.py nasce "1a.2c.3e.4b" nome=NOME`. Nada se completa sozinho: o que faltar (o povo, o berço, a inclinação, a build), o nascimento recusa e diz; o humano diz também a 5 (um caminho, ou "5r": nenhuma). A 6 (o veio da única) é à escolha: sem ela, a única nasce como a de todo mundo.

## SÓ O MESTRE
- o resto do SÓ O MESTRE (as frentes, o dragão, as peças malditas, os feitos) volta com a MESA de quem nascer; até lá: `frentes.py mestre`, `dragoes.py covil`.
- a crônica tem 270 linhas (`historia` no mundo.json).
- o estado está inteiro.
