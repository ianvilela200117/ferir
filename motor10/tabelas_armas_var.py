"""tabelas_armas_var.py — A ETAPA DA VARIEDADE, ÁREA 5 (ARMAS), parte 1: os 12 jeitos de família, os 8 tipos finos e as ordens (o desenho: projeto/etapa_variedade/areas/05_armas.md §2 a §4). A conta mora em armas_var.py.

AS CINCO PERGUNTAS
(1) Diferente: quem vai à frente, quem fica parado, quando soltar o virote, se quebra a couraça que queria levar inteira: cada família faz uma coisa que nenhuma outra faz.
(2) Ruim: todo jeito e todo tipo tem `ruim` (cobrado no código), `resposta` (o que o anula) e uma cena em que não serve.
(3) Quem quer: o campo `quer`.
(4) Combina e briga: §8 do desenho (a parte das essências); o machado abre para os outros, a lança só vive atrás de alguém, a alabarda fecha, o montante não é cercado.
(5) História: a gola que prende vivo, o martelo de forja que marca a obra depois de bater em elmo, a azagaia que fica no escudo do outro.

`n` é o único lugar de número de força: a prova mexe só ali.
"""

JEITO = {
'punho': dict(nome='a Mão que Toma', tipo='ação', ordem='tomar a arma de NOME | tomar o frasco de NOME', sinal='ele olha o cinto do outro, e não o rosto',
  faz='1 ação e 1 de fôlego, em inimigo colado que esteja no chão, tonto, preso, sem fôlego, ou que errou na sua guarda (`novas.esta`): um golpe de mão nua com o acerto de sempre e SEM dano. Acertou, a coisa sai dele. A arma cai 2 casas atrás de quem a tomou, e o dono vai lá buscá-la; o frasco ou a dose passa para a mão de quem tomou. Uma vez por inimigo por luta. De mãos nuas, ou com arma de uma mão e sem escudo (aí -4)',
  ruim='braço sem escudo o tempo todo, para um momento só; quem erra a mão leva um golpe livre, se o outro tem reação', resposta='laçar a arma. Bicho não tem o que tomar', quer='ladrão; guarda que precisa do homem vivo; taverneiro',
  robo='o ladrão toma o frasco de quem vai beber; o guarda, a arma de quem está no chão', n=dict(casas=2, pena=-4), cena='duelo contra malho sem reserva'),
'adaga': dict(nome='Dentro da Guarda', tipo='sempre', ordem=None, sinal='ele não para na distância certa: continua',
  faz='o golpe de adaga que fere alguém colado deixa o dono DENTRO da guarda dele. Enquanto dura, aquele inimigo o golpeia com -4 se a arma é pesada, de haste ou de duas mãos, e com -3 se é média (bicho grande: -3); com ele ali, o malho não sobe',
  ruim='quem está dentro de um está de costas para o resto: todo OUTRO inimigo colado o golpeia com +3; e em duelo aberto contra gente treinada, a adaga perde', resposta='`livrar`: a adaga fica 3 turnos do dono sem entrar. Acaba também se alguém muda de casa, cai, ou o dono fere outro', quer='assassino; e a mulher que anda sozinha na estrada',
  robo='escolhe quem leva a arma maior, se está sem aliado colado', n=dict(pesada=-4, media=-3, outros=3, fora=3), cena='duelo contra malho; e um contra três'),
'espada': dict(nome='As Três Bocas', tipo='modo', ordem='empunhar corte | ponta | pomo (uma troca por turno)', sinal='a outra mão desce e segura a própria lâmina',
  faz='escolhe com que parte da espada bate. CORTE, o de sempre. PONTA, com a mão na lâmina: conta como golpe de ponta (acha o elo da malha). POMO, virada ao contrário: conta como impacto (amassa a placa), com 7/10 do dano',
  ruim='na ponta e no pomo, -2 na Defesa e o escudo não apara até o próximo turno dele; o pomo gasta 1 de durabilidade por golpe que acerta. Contra couro, trocar só perde', resposta='bater enquanto a mão está na lâmina; vestir couro; armadura misturada; quem conhece fecha os braços sobre a junta (1 de fôlego) e a ponta e o pomo não acham mais que o corte', quer='quem só pode ter uma arma: viajante, filho segundo',
  robo='mão 4: ponta contra tronco de malha, pomo contra tronco de placa; nunca com menos de um terço do PV', n=dict(defesa=-2, pomo=0.7), cena='duelo contra malha, e contra placa'),
'maça': dict(nome='Bate Cansada', tipo='modo', ordem='teimar | respirar', sinal='o braço cai, e bate mesmo assim',
  faz='sem fôlego e com o braço ferido, o acerto da maça não cai. Teimando, o golpe sai mesmo sem fôlego, a Defesa não cai por isso, o turno não encolhe para uma ação só e o peso da cabeça cai inteiro (fere +30%): cada ponto que falta custa 1% do PV máximo, em vez de parar para respirar',
  ruim='cada golpe desses sai do seu sangue, e quem não respira não se resguarda (perde o +2 na Defesa de quem toma fôlego); três golpes assim, e acaba a luta com +1 de cansaço', resposta='não disputar o fim; quem conhece sai do ritmo do braço cansado (1 de fôlego): o golpe sem fôlego volta a errar como o de qualquer um', quer='guarda velho, sacerdote, quem veste placa pesada demais',
  robo='teima quando o inimigo está abaixo de três quartos do PV; nunca com menos de um quarto do próprio', n=dict(pv=.01, ate=.75, guarda=4, pilha=.3), cena='duelo longo, os dois de placa'),
'machado': dict(nome='a Barba do Machado', tipo='sempre', ordem=None, sinal='o golpe parou no escudo, e o machado não voltou',
  faz='golpe de machado APARADO não se perde: a barba prende na borda do escudo ou na arma, e puxa. Até o fim da rodada, a guarda dele cai contra todos (sai da Defesa o que ela dava, até 8; até 4 se a lâmina traz o tempo, ou o vento da Épica para cima, que já dão a vez a mais). O machado abre; quem vem depois entra',
  ruim='o machado ficou preso ali: até o fim do turno, o dono golpeia qualquer outro com -4. Contra quem não apara, não faz nada', resposta='largar o escudo; ou lutar sem aparar; quem conhece gira o braço (1 de fôlego) e a guarda fica', quer='quem luta em grupo contra parede de escudos; orc',
  robo='bate primeiro no homem de escudo, e os dele batem no mesmo', n=dict(teto=8, teto_voz=4), cena='3 contra 3 com escudos, o machado agindo antes'),
'martelo': dict(nome='Malhar a Peça', tipo='modo', ordem='malhar o escudo | a arma | o elmo | o peito | os braços | as pernas [em NOME] · malhar nada', sinal='ele olha para a fivela, não para o homem',
  faz='o golpe é na peça: o homem leva nove décimos do dano, e a peça escolhida perde 15% da durabilidade máxima (nunca abaixo de 1). PRIMEIRA vez: a armadura racha ali (`reacoes.racha`, até o fim da rodada seguinte); o escudo conta metade pelo mesmo prazo; a arma golpeia com -2 até o fim da luta. SEGUNDA vez na mesma peça: a racha fica até o fim da luta; o escudo não conta mais; a arma cai da mão. Da terceira em diante, só gasta. Casca de bicho: só a primeira, uma vez por luta. PEÇA FEITA PELA MÃO DE QUEM MALHA (`feito_por`): a primeira já vale pela segunda',
  ruim='o que ele abre, ele não leva inteiro; e são dois golpes sem matar ninguém', resposta='couro não racha: cede e volta. Derrubá-lo antes da segunda; pôr outro corpo na frente do malhado', quer='o quebrador de linha; o credor que quer o homem vivo e sem armadura',
  robo='mão 4, contra armadura de categoria maior que o martelo, se há aliado para aproveitar', n=dict(dano=.9, dur=.15, arma=-2), cena='duelo contra placa uma categoria acima; três contra o chefe'),
'lança': dict(nome='Por Cima do Ombro', tipo='sempre', ordem=None, sinal='ele procura um ombro amigo antes de procurar o inimigo',
  faz='com um ALIADO de pé entre a lança e o alvo, ele não atrapalha (devolve o -2), e quem a lança fere assim não contorna nem passa pelo da frente até o fim da rodada seguinte. Se o da frente cai com o culpado ao alcance, a lança bate nele na hora, sem gastar a reação (uma vez por rodada)',
  ruim='caiu o da frente, o lanceiro fica aberto (-4 na Defesa) até o próximo turno dele. Sozinha, é uma vara comprida', resposta='derrubar ou empurrar o da frente; vir por trás; atirar no lanceiro; quem conhece anda com o homem da frente entre ele e a ponta, e derruba o da frente já saindo dela (1 de fôlego)', quer='milícia de vila; quem tem um amigo de escudo',
  robo='fica uma casa atrás de quem tem escudo; se ele anda, anda junto', n=dict(aberto=-4), cena='2 contra 2, escudo na frente'),
'montante': dict(nome='Ninguém Cerca', tipo='sempre', ordem=None, sinal='a lâmina não para, e o vento dela chega antes',
  faz='no turno em que golpeou, e até o próximo dele, o segundo e o terceiro que o atacam ganham só 1 por ele estar cercado, em vez de 3 (devolve 2 do flanco de cada um, de até 2 homens; com o som da veste, 6, vale o maior)',
  ruim='o giro não escolhe: aliado na MESMA casa golpeia com -2. No corredor de largura 2 ou menos não há giro, e o acerto do dono cai 2. Turno sem golpear, está cercado como qualquer um', resposta='levá-lo para lugar apertado; fazê-lo parar (preso, tonto, sem fôlego); um só, bom, em vez de quatro; quem conhece entra no tempo da volta (1 de fôlego), e o cerco conta; se fere, o giro para até ele golpear de novo', quer='guarda-costas de rico; mercenário que cobra dobrado',
  robo='afasta-se dos seus e vai para onde há mais inimigos colados', n=dict(homens=2, cada=2, aliado=-2, aperto=-2), cena='um contra quatro mais fracos'),
'alabarda': dict(nome='a Cancela', tipo='sempre', ordem=None, sinal='ela finca o pé e deita a haste atravessada',
  faz='quem não mudou de casa desde o turno passado, de pé e com reação, fecha o caminho: inimigo nenhum, a não ser voando, contorna nem passa pela casa dele, haja quantos houver; e quem SAI do alcance da haste (de 2 casas para 3), para qualquer lado, leva o golpe dela, gastando a reação. Com um dos seus ATRÁS, quem vem de longe e é ferido pelo golpe da haste ao chegar, ou só o apara, fica na ponta dela: não passa de 2 casas até o fim da rodada. Em passagem de largura 2 ou menos, com um dos seus atrás, ele tem 1 reação a mais, turno sim, turno não (a partir do segundo)',
  ruim='andou, abriu: a cancela só fecha no turno seguinte. Colado nela, a haste atrapalha (-2)', resposta='entrar colado e ficar; empurrar o alabardeiro; voar; gastar a reação dele com o mais resistente e passar os outros', quer='guarda de ponte e de portão; quem defende um mago',
  robo='não sai do lugar enquanto há alguém de tiro ou de feitiço atrás dele e ninguém ao alcance', n=dict(alcance=2, passagem=2), cena='defender o mago atrás; arqueiro que recua'),
'malho': dict(nome='o Malho Erguido', tipo='ação', ordem='erguer o malho [em ALVO]', sinal='sobe por cima da cabeça, e fica',
  faz='1 ação e 1 de fôlego: o malho sobe, todos veem, e só cai no PRÓXIMO turno do dono, no primeiro golpe. Esse golpe não se apara (a guarda do alvo não conta, salvo a de quem conhece o jeito), fere +170% e, se tira PV, joga o alvo 1 casa (a lei do `_move`)',
  ruim='com ele no alto, -2 na Defesa. Golpe que tire 20% do PV máximo o derruba dos braços: perdeu a ação e o fôlego. Ninguém ao alcance quando ele cai: racha o chão, mais 1 de fôlego. Ordem que não seja atacar baixa o malho e perde tudo', resposta='sair de perto (a ação dele pela sua); feri-lo antes; pô-lo no chão; quem conhece entra por baixo do cabo (1 de fôlego): a guarda conta e o golpe perde metade do que juntou', quer='ogro, gigante, chefe; e o anão que não gosta de aparar',
  robo='ergue em quem não pode revidar já (preso, no chão, tonto, sem fôlego), e contra um só que apara com escudo; a mesa avisa "o malho dele está no alto"', n=dict(pilha=1.7, defesa=-2, quebra=.20), cena='duelo contra escudo'),
'arco': dict(nome='a Corda Esticada', tipo='ação', ordem='esticar em NOME se lança | se anda', sinal='a flecha está na corda, e não sai',
  faz='1 ação e 1 de fôlego: em vez de atirar, espera UMA coisa de UM inimigo até o próximo turno, e sai já mirada (+8 no acerto). SE LANÇA: a flecha sai antes do feitiço; se tira 2% do PV máximo, o feitiço não sai (a ação dele vai, a Mana fica). SE ANDA: ela o pega no primeiro passo; se fere, ele para ali',
  ruim='ele fez outra coisa: a flecha volta à aljava, e foi-se a ação e o fôlego', resposta='ver a corda e fazer o contrário; alguém no caminho; neblina; lançar de onde ele não vê', quer='caçador de mago; guarda de muralha',
  robo='com mago do outro lado, se lança; na muralha, se anda. A mesa mostra em QUEM ela está apontada, não o que espera', n=dict(pv=.02, mira=8), cena='arco contra mago; arco contra a espada que chega'),
'besta': dict(nome='À Queima-Roupa', tipo='modo', ordem='gatilho preso | gatilho solto · recarregar · carregar a besta de NOME', sinal='ele tem o virote pronto, e deixa você chegar',
  faz='CARREGADA, atira também em quem está colado (nenhuma outra arma de tiro o faz) e, a 1 casa ou menos, a proteção conta sete décimos. Gatilho preso: não atira até alguém colar. Quem está colado no besteiro, de mão livre, pode carregá-la por ele (1 ação do ajudante)',
  ruim='um virote só. Com inimigo colado, recarregar custa 3 ações (`recarregar`); descarregada, ele luta com a faca que tiver. Guardar é não atirar em quem está longe', resposta='mandar primeiro o de escudo mais grosso, para gastá-lo; ficar longe; bater no ajudante; quem conhece vira o corpo na hora do gatilho (1 de fôlego) e a proteção conta inteira', quer='bandido que ameaça sem querer matar; mercador medroso',
  robo='guarda o virote para o que vem de placa; o bandido o encosta em quem leva a carga e manda parar (a fala é da 11)', n=dict(protecao=.7, recarga=3), cena='besta contra espada que chega'),
}
TIPO = {
'quebra-lâmina': dict(nome='quebra-lâmina', familia='adaga', golpe='ponta', perde=True, mais={'metal': 1}, sinal='uma faca com dentes de pente num dos lados',
  faz='ela APARA (o bônus da categoria mais 2, como a espada). A arma de UMA mão, de corte ou ponta, que ela aparou fica presa nos dentes: o inimigo gasta 1 ação em `livrar`, ou a larga. Uma vez por rodada, 3 por luta',
  ruim='fere 1/10 menos; aparar arma pesada ou de duas mãos não prende, e custa 2 de durabilidade', resposta='impacto, dente e garra; arma grande; largar e sacar a outra', quer='duelista; filho de casa rica; nos portos das Marés é o que se usa na cinta', n=dict(dano=.9, luta=3), cena='duelo contra espada'),
'sabre': dict(nome='sabre', familia='espada', golpe='corte', perde=True, mais={}, sinal='uma espada que alguém entortou de propósito',
  faz='CORTA E PASSA (ordem `atravessar` ou `não atravessar`): se o dono andou ao menos 1 casa no turno e o golpe fere, ele atravessa e fica do outro lado do alvo, sem golpe livre. O que ficou no meio de dois conta como cercado para o próximo golpe de um aliado, mesmo que ninguém o tenha batido ainda',
  ruim='do outro lado ele está sozinho no meio deles; parado, é uma espada que não estoca; e não apara arma pesada', resposta='corredor, lama, alguém fincado, a Cancela; dois homens na mesma casa', quer='mensageiro, batedor, gente de cavalo do leste', n=dict(), cena='3 contra 3 com mago atrás'),
'mangual': dict(nome='mangual', familia='maça', golpe='impacto', perde=True, mais={'metal': 1}, sinal='ouve-se a corrente antes do homem',
  faz='a bola DÁ A VOLTA: o escudo não conta contra ela, nem para aparar nem na Defesa (a arma que apara, conta)',
  ruim='quem erra por 8 ou mais, ou tira dois 1, acerta o próprio lado: metade de um golpe seu no aliado colado mais perto ou, sem nenhum, nele mesmo. No corredor de largura 2, -4. E faz barulho: com ele na mão, os seus não surpreendem ninguém', resposta='brigar em lugar apertado; colar nos aliados dele; largar o escudo e lutar com arma na mão', quer='orc e bandido de estrada', n=dict(erro=8, volta=.5), cena='duelo contra espada e escudo'),
'bico-de-corvo': dict(nome='bico de corvo', familia='martelo', golpe='ponta', perde=True, mais={'metal': 1}, sinal='um martelo com um bico do outro lado, curvo para baixo',
  faz='contra malha, placa e carapaça a proteção conta menos (a placa e a carapaça, pouco mais da metade; a malha, quase toda). Se fere através de metal ou casca, o bico FICA: o alvo golpeia com -1 enquanto o tem (`livrar` tira, e abre um filete de 1/5 do golpe por 2 rodadas)',
  ruim='para bater de novo com ele, o dono gasta 1 ação puxando; ou o deixa lá e saca outra. Contra couro é um martelo pior: não fura mais e não fica', resposta='couro; recuar com o bico dentro: o martelo vai junto, e o dono fica sem ele', quer='Grundar, que o faz melhor; quem caça cavaleiro', n=dict(protecao=.85, placa=.55, dano=.8, pena=-1), cena='duelo contra placa'),
'azagaia': dict(nome='azagaia', familia='lança', golpe='ponta', perde=True, mais={}, sinal='curta demais para lança, comprida demais para flecha',
  faz='`arremessar em NOME`: 1 ação, de 2 a 5 casas, com o acerto da mão de lança (golpe de perto no código, `distancia=False`: por isso se apara, e conta no cerco). APARADA pelo escudo, crava nele: o escudo não conta até ele livrar-se dela ou largá-lo. FERIU, fica na carne: `lento`, renovado a cada turno dele, até `livrar`, que abre um filete de 1/5 do golpe por 3 rodadas. A arma fica onde o alvo está',
  ruim='na mão, alcance 1 e não 2; jogada, ele luta com o que tem na cinta, e tem de ir buscá-la onde ela caiu', resposta='a 1 casa ou a 6 ela não voa; escudo velho, que se larga', quer='homem-lagarto e gente do brejo; caçador que quer o couro da frente inteiro', n=dict(de=2, ate=5), cena='começo longe contra espada e escudo'),
'gola-de-ronda': dict(nome='gola de ronda', familia='alabarda', golpe='impacto', perde=True, mais={'metal': 1}, sinal='uma argola aberta, com espinhos por dentro, na ponta de uma vara',
  faz='não é para matar. Acertou alguém do tamanho do dono ou menor: 1/3 do dano, e `preso` por até 2 turnos (modo ferro; o corpo aprende, área 2) enquanto o dono gastar 1 ação por turno segurando (`largar NOME` solta). Preso assim e abaixo de metade do PV, testa a moral como quem está cercado, e pode se render; quem ela leva a zero cai vivo e firme, sempre',
  ruim='as duas mãos num homem só: qualquer outro bate à vontade', resposta='`livrar`, só para quem tem mais Força que o dono; um amigo com `soltar NOME`; ferir quem segura em 10% do PV; ser maior; não estar sozinho', quer='toda guarda de cidade; cobrador; Orvália, que não gosta de sangue de lançador; e quem caça gente', n=dict(dano=1/3, turnos=2), cena='dois guardas contra um mais forte, vivo'),
'besta-de-soleira': dict(nome='besta de soleira', familia='besta', golpe='ponta', perde=True, mais={'madeira': 1}, sinal='uma besta sem coronha, com um gancho para o cordão',
  faz='ARMA-SE NUMA CASA: `armar na casa N` (2 ações, até 1 casa do dono): o PRIMEIRO que pisa ali, de qualquer lado, leva o virote com +6',
  ruim='na mão, fere 1/20 menos. E ela não conhece ninguém: atira em quem pisar, seja seu ou do outro', resposta='não ser o primeiro a pisar: mandar o de armadura grossa na frente; lutar longe daquela casa', quer='quem segura uma passagem sozinho', n=dict(acerto=6, dano=.95), cena='segurar uma porta'),
'martelo-de-dois-oficios': dict(nome='martelo de dois ofícios', familia='martelo', golpe='impacto', perde=False, mais={'madeira': 1}, sinal='um martelo de forja com o cabo comprido demais',
  faz='é arma E ferramenta. Na luta, malha a peça. Na bancada, conta como martelo de forja de uma categoria abaixo, sem efeito nenhum, se não houver melhor à mão',
  ruim='fere 5% menos. E a boca que bateu em elmo marca a obra: depois de luta em que acertou alguém, a próxima obra feita com ele leva -2 na TÉCNICA, até `armas_var.py aplaina IID` (1 bloco)', resposta='a do martelo: couro não racha, e quem o derruba antes da segunda batida não perde a peça', quer='ferreiro de caravana, amolador', n=dict(dano=.95, obra=-2), cena='a mesma do martelo; fora: a bancada de quem viaja'),
}

# as quatro ordens que servem a todos (§2.1)
ORDENS_DE_TODOS = {
    'sacar': ('1 ação', 'a reserva vem à mão, a outra vai à cinta'),
    'livrar': ('1 ação', 'tira UMA coisa que a arma do outro deixou em você (dentes, bico, azagaia, adaga dentro da guarda, gola)'),
    'laçar a arma': ('1 ação', 'amarra no pulso: ninguém a toma nem derruba, e você não larga nem saca outra'),
    'largar o escudo': ('sem ação', 'sem ele, a barba e a azagaia não têm o que segurar'),
    'apanhar o escudo': ('1 ação', 'o escudo volta ao braço'),
}
FAMILIA_PALAVRA = {'escudo': 'escudo', 'arma': 'arma', 'elmo': 'cabeça', 'peito': 'tronco', 'braços': 'braços', 'pernas': 'pernas'}
BOCAS = {'corte': 'corte', 'ponta': 'ponta', 'pomo': 'impacto'}
NOME_JEITO = {k: v['nome'] for k, v in JEITO.items()}
# o papel de quem o tipo serve (armas_var.nasce_do_mundo: o mundo nasce armado com o que lhe serve)
SERVE = {'quebra-lâmina': ('nobre', 'senhor', 'aventureiro'), 'sabre': ('aventureiro', 'mercador', 'caçador'), 'mangual': ('aventureiro', 'ladino'), 'bico-de-corvo': ('aventureiro', 'capitão', 'mineiro'),
         'azagaia': ('caçador', 'aventureiro'), 'gola-de-ronda': ('guarda', 'capitão', 'senhor'), 'besta-de-soleira': ('mercador', 'taverneiro', 'ladino', 'guarda'), 'martelo-de-dois-oficios': ('ferreiro', 'coureiro', 'ladino', 'mineiro')}
