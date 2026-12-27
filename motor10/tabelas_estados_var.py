#!/usr/bin/env python3
"""tabelas_estados_var.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 2: OS DOZE ESTADOS E AS DEZENOVE REAÇÕES (o código: estados_var.py; o desenho: projeto/etapa_variedade/areas/02_efeitos.md, seção 5).

AS CINCO PERGUNTAS (DESENHO, seção 0)
 1. O que ele faz de diferente? A ordem dos golpes passa a contar: gelar antes do martelo, molhar antes do raio, afastar o seu antes de o raio sair, soltar quem está preso em vez de bater.
 2. Quando é ruim? Todo estado tem um `troco` para quem o leva (o gelado não sangra, o preso não cai, o calado não ouve brado) e toda reação tem um para quem a faz (o raio pega os seus molhados,
    a névoa cobre a fuga do ferido, a arma que trinca o gelo se gasta). Armar custa uma ação, e o corpo aprende: da segunda vez prende menos, da terceira não prende.
 3. Quem mais quer? `QUER`: o quebrador de linha, o caçador, o carcereiro; e a chuva, que não é de ninguém. Quem o jogador não comanda escolhe o alvo já armado e solta os seus.
 4. Com o que mexe? Com a matéria e a runa que põem a essência na peça (1, 5), o feitiço (7), o núcleo e a casca do bicho (3), o braseiro e a água da cena (11), os efeitos e as combinações (`reacoes`).
 5. Que história conta? A do carreteiro molhado; a do homem que largou a arma, abriu as mãos e não tinha voz para se render: matá-lo ou não é de quem o vê.
"""

PRAZO_MAX = 3               # turnos: nenhum estado passa disto
ESTADOS_MAX = 3             # dos doze, por corpo: o quarto tira o mais velho
CALEJA = ('preso', 'cego', 'calado', 'confuso')      # o corpo aprende com estes: cada vez que um acaba, o próximo dura 1 turno a menos
PRENDE_MAX, PRENDE_CHEFE = 3, 1                      # ... e a soma de cada um deles numa luta: 3 turnos; no chefe e no bicho grande, 1
SEM_VIDA_NAO = ('faminto', 'confuso')                # quem não tem vida não fica assim
IMATERIAL_NAO = ('preso', 'gelado', 'encharcado', 'pesado')
BONS = ('enraizado',)                                # o que é escolha dele: `tira(..., 'ruim')` não leva
SOLTA = ('preso', 'ancorado', 'cego', 'confuso', 'gelado', 'pesado', 'lento', 'encharcado', 'marcado', 'enraizado')      # o que `soltar` tira primeiro (marcado e fincado, só se não há outro)
SO_COM_AJUDA = ('confuso',)                          # não se solta sozinho (nem do preso no ferro)
MODO = {'raiz': 'na raiz', 'teia': 'na teia', 'gelo': 'no gelo', 'ferro': 'no ferro', 'luz': 'na luz', 'arpeu': 'no arpéu', 'laço': 'no laço'}
QUEIMA = ('raiz', 'teia', 'laço')                    # o que o fogo solta

ESTADOS = {  # dura: turnos de base · poe: a essência que o traz · sai: além do prazo · 'soltar' = a ordem de 1 ação
 'encharcado': dict(nome='encharcado', dura=3, poe='água', sai=('fogo','sal','soltar'),
    faz='o raio salta dele, o gelo o prende; tiro dele com arco ou besta: -2', troco='fogo não pega nele: filete de fogo apaga e nenhum abre'),
 'gelado':     dict(nome='gelado', dura=1, poe='feitiço de gelo que fere (5.2); na arma, o sussurro põe `lento` e a voz, `preso` (5)', sai=('fogo','soltar'),
    faz='sem reação: não apara com Aparadora, não guarda ninguém, não dá golpe livre (reac=0); quem bate de impacto o acerta melhor (+6), e o trinca', troco='o sangue e o veneno dele PARAM enquanto dura (não tiram PV nem gastam prazo), e voltam depois'),
 'preso':      dict(nome='preso', dura=2, poe='vida (raiz), espinho (teia, laço), gelo', sai=('soltar','fogo se é raiz ou teia','passagem','água'),
    faz='não anda, não recua, não foge', troco='nada o derruba, empurra ou puxa'),
 'lento':      dict(nome='de perna pesada', dura=2, poe='gelo (sussurro), tempo', sai=('soltar','vento'),
    faz='anda 1 casa por ação', troco='quem anda devagar não dá as costas: não leva golpe livre ao recuar'),
 'marcado':    dict(nome='marcado', dura=3, poe='luz', sai=('sombra','soltar'),
    faz='não se esconde nem some; escuro, neblina e cobertura não pesam em quem o ataca', troco='a luz é dele também: o escuro não pesa no golpe dele'),
 'calado':     dict(nome='sem voz', dura=2, poe='silêncio', sai=('som',),
    faz='não lança feitiço, não dá ordem nem brado, não chama reforço, e NÃO CONSEGUE SE RENDER', troco='grito, canto, brado e medo de peça não o pegam'),
 'cego':       dict(nome='cego', dura=1, poe='luz (crítico), cinza, fumo', sai=('água','soltar'),
    faz='-4 no golpe, -8 no tiro, sem golpe livre (os números de hoje)', troco='não vê o que apavora: Pavor, Temível e Medo não o testam'),
 'pesado':     dict(nome='pesado', dura=2, poe='peso', sai=('vento','soltar'),
    faz='quem voa desce; todo golpe dele custa 1 de fôlego a mais; não salta', troco='o golpe dele de perto cai com +15% (luta.pilha), e nada o empurra'),
 'confuso':    dict(nome='sem saber quem é quem', dura=1, poe='mente, sorte virada', sai=('levar dano','soltar de um aliado'),
    faz='no começo do turno perde 1 ação e acerta quem estiver MAIS PERTO dentro do alcance, de qualquer lado (metade de unica_luta._medio, sem dado; empate: quem o feriu por último, depois o nome)', troco='ninguém lê o que ele vai fazer ("?" na tela), e medo não o pega'),
 'faminto':    dict(nome='faminto', dura=3, poe='fome', sai=('derrubar alguém','beber ou comer (1 ação)'),
    faz='o fôlego que volta no turno (+1) vai para quem o pôs assim, se este está de pé a até 3 casas', troco='se ele derruba alguém, o fôlego enche inteiro'),
 'enraizado':  dict(nome='fincado', dura=3, poe='terra (em si, por escolha)', sai=('soltar','fogo se é raiz'),
    faz='nada o empurra, puxa ou derruba, e nenhum inimigo passa por ele', troco='não anda; +25% do dano de feitiço de área nele'),
 'ancorado':   dict(nome='ancorado', dura=2, poe='espinho', sai=('soltar','quem o ancorou cair'),
    faz='não salta, não some, e não se afasta mais de `casas` de quem o ancorou', troco='a corrente tem duas pontas: quem o ancorou também não salta nem passa disso'),
}

REACOES = {  # tem: o que já está no alvo · toque: o que chega · a ordem é a do dict (a primeira que serve é a que acontece)
 'chamariz':   dict(tem='OUTRO corpo marcado a até 3 casas do atingido', toque='raio', nome='O chamariz', faz='o raio corre para o marcado, seco ou molhado, com metade a mais do que feriu, em vez de procurar o vizinho', gasta='a marca', troco='o marcado pode ser um dos seus'),
 'salta':      dict(tem='encharcado', toque='raio', nome='O raio que salta', faz='o encharcado leva três quartos a mais, e metade do dano pula para até 2 outros a 1 casa dele que estejam encharcados ou de malha ou placa', gasta='só o encharcado do primeiro (a chuva não acaba)', troco='pega os seus, e você se estiver molhado e colado; quem tem terra (matéria, ou enraizado) engole o salto'),
 'prende':     dict(tem='encharcado', toque='gelo', nome='A água que segura', faz='fica preso 1 turno (modo gelo) e exposto até o fim da rodada seguinte. No feitiço, o COMBINA já o prende: aqui só gasta', gasta='o encharcado', troco='preso, ele não pode ser derrubado nem empurrado'),
 'trinca':     dict(tem='gelado', toque='impacto', nome='O trinco', faz='a parte atingida racha (`racha`): protege METADE até o fim da rodada seguinte; na placa, METADE até o fim desta, e o ferro gelado entra na carne (10% do PV); parte nua: fica exposto na rodada', gasta='o gelado', troco='a arma que trincou perde 2 de durabilidade; e o sangue parado volta a correr'),
 'derrete':    dict(tem='gelado', toque='fogo', nome='O degelo', faz='sai o gelado, a peça atingida racha até o fim da rodada seguinte (do gelo ao fogo), e ele fica encharcado 2 turnos', gasta='o gelado e o fogo do golpe (não abre filete)', troco='você apagou o próprio fogo: a jogada agora é o raio'),
 'nevoa':      dict(tem='encharcado', toque='fogo', nome='A névoa', faz='vapor na casa dele e nas duas do lado até o fim da rodada seguinte: tiro que a cruza, -8; dentro dela ninguém fica marcado e quem sai não leva golpe livre', gasta='o encharcado e o fogo (com chuva ou luta na água não há névoa: o fogo só morre)', troco='a névoa é de todos: é por ela que o ferido foge'),
 'pega':       dict(tem='coberto de azeite ou de breu, e seco', toque='fogo', nome='O azeite que pega', faz='o fogo agarra: um filete de 6% do PV por 3 rodadas (no feitiço de fogo, o breu já faz mais que isso, e gasta-se nele)', gasta='o azeite', troco='o fogo respinga: quem está encostado nele, de qualquer lado, leva um quarto disso por 1 rodada'),
 'estoura':    dict(tem='veneno (ou dose dormindo)', toque='fogo', nome='O veneno que estoura', faz='tira de uma vez 75% do que o veneno e as doses ainda tirariam', gasta='o veneno, as doses e o fogo do golpe', troco='a fumaça cega 1 turno todos os colados nele, de qualquer lado, inclusive você'),
 'queima_raiz':dict(tem='preso ou enraizado, de raiz ou teia', toque='fogo', nome='A teia que arde', faz='solta na hora', gasta='a prisão', troco='quem estava dentro fica com um filete de fogo (7% do PV por 2 rodadas)'),
 'cauteriza':  dict(tem='sangue', toque='fogo de um ALIADO, pela ordem `soltar com fogo`', nome='O ferro na ferida', faz='fecha todo o sangue, até o que não se ata', gasta='os filetes de sangue', troco='6% do PV máximo, e até o fim da rodada ele não reage (não apara com a Aparadora, não guarda ninguém, não dá golpe livre)'),
 'espalha':    dict(tem='fogo', toque='vento', nome='O fogo que anda', faz='o filete mais forte passa também, pela metade, a quem estiver mais perto dele para o lado que o vento sopra (até 2 casas)', gasta='nada; se o filete só tinha 1 rodada, o vento o APAGA', troco='o vento sopra para longe de quem o lançou: do outro lado, sopra em você'),
 'revela':     dict(tem='escondido, na sombra ou com sombra acesa', toque='luz', nome='Quem estava ali', faz='perde o esconderijo, fica marcado 1 turno e exposto até o fim da rodada seguinte; a Sombra de Pé se desfaz', gasta='a sombra', troco='o contrário também vale: sombra tocando um marcado apaga a marca'),
 'limpa':      dict(tem='veneno, dose ou podridão', toque='sal', nome='O sal na ferida', faz='sai o veneno e a ferida volta a fechar', gasta='tudo isso', troco='arde: cura nele rende metade por 2 turnos'),
 'estilhaca':  dict(tem='rígido: placa, escudo, osso, carapaça ou gelado', toque='som', nome='O estilhaço', faz='placa e escudo perdem 3 de durabilidade, e a parte de placa atingida racha até o fim da rodada; osso, carapaça e gelado racham como no trinco', gasta='o gelado', troco='BARULHO: acorda quem dorme; na masmorra, alarme +1'),
 'nao_sai':    dict(tem='ancorado', toque='passagem', nome='A corrente', faz='o salto falha e se gasta; quem tentou fica preso 1 turno (ferro) e exposto até o fim da rodada seguinte', gasta='o ancorado', troco='a corrente arrebenta: quem ancorou perde a dele'),
 'afunda':     dict(tem='encharcado', toque='peso', nome='O fundo', faz='vai ao chão e perde 2 de fôlego; se a luta é na água, fica preso 1 turno em vez disso', gasta='o encharcado', troco='caído na água ou na lama, nem fogo nem raio de arma o acham até levantar'),
 'desnorteia': dict(tem='cego', toque='som', nome='De que lado?', faz='fica confuso 1 turno', gasta='o cego', troco='confuso, bate no mais perto: afaste-se, ou é você'),
 'lava':       dict(tem='veneno acordado e sangue juntos', toque='(fim da rodada)', nome='O sangue leva', faz='o veneno perde 1 rodada de prazo a mais', gasta='nada', troco='quem ata o sangue segura o veneno dentro: escolher qual dos dois'),
 'cobra':      dict(tem='fogo, sangue ou veneno', toque='tempo', nome='A conta agora', faz='tudo o que o mais forte deles ainda tiraria sai já, com 65%', gasta='ele', troco='dava para atar e curar; agora não: serve também para ACABAR com o seu, se você aguenta'),
}

# ---------- os números (o que a prova mede: provas_estados_var.py) ----------
TIRO_MOLHADO = -2           # a corda molhada: o tiro de arco ou besta de quem está encharcado
NEVOA_TIRO = -8             # o tiro que cruza a névoa
PESADO_MAIS = 0.15          # o golpe de perto do pesado
FINCADO_AREA = 0.25         # o que o feitiço de área tira a mais do fincado
FOME_CASAS = 3              # até onde o fôlego do faminto corre para quem o pôs assim
RX_TETO, RX_CHEFE = 0.20, 0.08       # o dano de uma reação, do PV máximo de quem leva
RX_LUTA = 2                 # a mesma reação no mesmo alvo, por luta
REVELA = 1                  # os turnos de marcado de quem a luz achou
SALTO_NELE = 0.75           # o que o raio tira a mais de quem estava encharcado
SALTO = 0.50                # o quinhão do raio que pula
CHAMARIZ = 1.50             # o quinhão que corre para o marcado: um alvo só, e gasta a marca (o desenho dizia 0,30: medido, armar isto era pior que não armar)
SALTO_N, SALTO_CASAS, CHAMARIZ_CASAS = 2, 1, 3
ESTOURO, COBRA = 0.75, 0.65
TRINCA_DUR, SOM_DUR = 2, 3
GELA_PV = 0.15              # abaixo disto, do PV de quem ia ser gelado, o lançador prefere o feitiço que mata
ENCAIXA = ('prende', 'salta', 'pega', 'estoura', 'chamariz')      # as reações que quem lança procura, quando um deles já está armado
GELA_CHEGA = 3              # ... e a quantas casas, além do alcance, pode estar o martelo que vai aproveitar
GELA_JOGA = 1               # ... e a quantas, quando o gelo é o do saco (mais curto: ele dura um turno)
GELADO_ACERTO = 6           # o gelado não sai da frente do martelo: a mais no acerto de quem bate de impacto
TRINCA_FERE = 0.10          # na placa, o ferro gelado parte para dentro: este tanto do PV máximo, na hora
RACHA_VALE = 0.5            # o que a parte rachada ainda protege
DEGELO = 2                  # os turnos de encharcado que o gelo derretido deixa
DEGELO_RACHA = 2            # do gelo ao fogo, a parte atingida racha por estas rodadas, contando esta
DESGUARDA = 2               # as rodadas, contando esta, em que fica exposto quem a reação apanhou desarrumado (o pé no gelo, o tranco da corrente, a luz em quem se escondia)
FUNDO_PV = 0.4              # na chuva, quem não tem ordem só procura derrubar quem ainda tem mais que isto do PV
FUNDO_FOL = 2               # o fôlego que se perde ao cair com a roupa cheia de água
SOM_RACHA = 1               # por quantas rodadas, contando esta, a placa que o som estalou fica rachada
ARDE_CURA, ARDE_TURNOS = 0.5, 2
TEIA_FOGO = (0.07, 2)       # o filete de quem estava dentro do que ardeu: (do PV máximo, rodadas)
FERRO_PRECO = 0.06          # o ferro na ferida

# os elementos do feitiço (tabelas_feiticos) já têm o nome da essência; os feitiços sem elemento que tocam assim mesmo:
FEITICO_TOCA = {'clarão': 'luz'}
IMPACTO = 'impacto'         # não é essência: é o jeito de bater (w['golpe'])

# o que o estado arma, na palavra da tela: (o toque, a reação). Sai "?" até a página estar escrita, ou até se ver acontecer nesta luta
ARMA = {
 'encharcado': (('raio', 'salta'), ('gelo', 'prende'), ('fogo', 'nevoa'), ('peso', 'afunda')),
 'gelado':     (('impacto', 'trinca'), ('fogo', 'derrete'), ('som', 'estilhaca')),
 'preso':      (('fogo', 'queima_raiz'),),
 'enraizado':  (('fogo', 'queima_raiz'),),
 'marcado':    (('raio', 'chamariz'),),
 'cego':       (('som', 'desnorteia'),),
 'ancorado':   (('passagem', 'nao_sai'),),
 'untado':     (('fogo', 'pega'),),
}

# o que ele VIU, para a página do caderno (`comb/CHAVE`): sem número. FORTE: qual fica com a única página da luta
VISTO = {
 'chamariz':    'o raio largou quem feriu e correu para outro, que tinha a luz grudada nele. Seco ou molhado, foi nele',
 'salta':       'o raio pula de quem está encharcado para quem está encostado nele, molhado ou coberto de ferro. Não pergunta de que lado é',
 'prende':      'o frio pega a água e segura o homem no lugar. Preso assim, ninguém o derruba nem o empurra',
 'trinca':      'o ferro gelado estala com pancada: a peça racha e fica valendo a metade por um tempo. A arma que bateu também sentiu, e o sangue do outro voltou a correr',
 'derrete':     'o fogo derrete o gelo e morre ali: o homem fica encharcado, e não queima; e o ferro que passou do gelo ao fogo estala',
 'nevoa':       'fogo em gente encharcada vira vapor. A névoa cobre três casas, atrapalha a flecha e esconde quem quer sair',
 'pega':        'azeite e breu seguram o fogo na roupa: ele não larga, e respinga em quem está encostado',
 'estoura':     'o fogo acha o veneno e o faz estourar de uma vez. A fumaça cega quem está encostado, de qualquer lado',
 'queima_raiz': 'raiz e teia ardem: quem estava preso se solta, e sai queimado',
 'cauteriza':   'ferro em brasa fecha a ferida que ninguém atava. Dói, e até a rodada acabar o homem não acode a nada',
 'espalha':     'o vento leva o fogo de um para o outro, sempre para longe de quem soprou. Fogo no fim, o vento apaga',
 'revela':      'a luz mostrou quem estava na sombra, e ficou grudada nele',
 'limpa':       'o sal na ferida põe o veneno para fora. Arde, e por um tempo a cura rende pouco ali',
 'estilhaca':   'som alto quebra o que é duro: placa, escudo, osso, gelo. Acorda todo mundo em volta',
 'nao_sai':     'quem está na corrente não salta: o pulo falhou, a corrente arrebentou, e os dois pagaram',
 'afunda':      'peso em gente encharcada leva ao chão; dentro da água, segura no fundo',
 'desnorteia':  'quem não vê e ouve o estrondo perde o lado: bate em quem estiver mais perto',
 'lava':        'o sangue que corre leva o veneno junto. Atada a ferida, o veneno fica',
 'cobra':       'o que ia sangrar, queimar ou envenenar por rodadas saiu todo naquela hora, um pouco menos',
}
FORTE = ('salta', 'estoura', 'pega', 'cobra', 'trinca', 'desnorteia', 'chamariz', 'nao_sai', 'nevoa', 'estilhaca', 'derrete', 'espalha', 'prende', 'afunda', 'limpa', 'revela', 'cauteriza', 'queima_raiz', 'lava')

# o que anula cada uma, na palavra do Mestre (e do mestre de armas que ensina): entra na página quando ele a aprende por conversa, ou quando a perdeu
RESPOSTA_RX = {
 'chamariz': 'apagar a marca com sombra, soltar-se, ou ficar a mais de 3 casas de quem vai levar o raio', 'salta': 'desencostar-se; secar-se com fogo, sal ou `soltar`; terra na veste, ou os pés fincados, engole o salto',
 'prende': 'secar-se antes; soltar custa uma ação', 'trinca': 'soltar-se do gelo, ou afastar-se do martelo por um turno: o gelo passa sozinho', 'derrete': 'soltar-se do gelo antes do fogo; e secar-se antes do raio que vem depois',
 'nevoa': 'entrar nela e lutar de perto', 'pega': 'água: molhado, o azeite não pega; e não se encostar em quem está untado',
 'estoura': 'antídoto ou sal antes do fogo; não se encostar no envenenado', 'queima_raiz': 'prender com ferro ou gelo, que não ardem', 'cauteriza': 'ferir de novo',
 'espalha': 'abrir espaço para o lado do vento; quem está encharcado não pega fogo', 'revela': 'não sair da sombra perto de quem tem luz', 'limpa': 'guardar a dose para depois do sal',
 'estilhaca': 'couro não estala', 'nao_sai': 'soltar-se antes de saltar', 'afunda': 'secar-se; preso ou fincado, não cai', 'desnorteia': 'afastar-se do cego: ele bate no mais perto',
 'lava': 'atar a ferida segura o veneno dentro', 'cobra': 'atar, apagar e curar antes que o tempo toque',
}
QUER = {      # quem no mundo procura armar isto, e o que faz para ter (a fala e a notícia usam a frase; quem faz de verdade é o PREPARA, abaixo, e a escolha do lançador em estados_var)
 'fogo': 'o salteador de estrada, que joga azeite antes da tocha; e quem luta ao lado de um lançador de fogo ou de veneno', 'gelo': 'o caçador de couraça: leva gelo de poço num saco, e o do martelo atrás', 'raio': 'o lançador de tropa, que manda molhar antes com um balde',
 'água': 'a patrulha com lançador: molha e recua', 'peso': 'quem luta de perto, e põe o corpo inteiro no golpe quando o outro está encharcado, ou de ferro gelado', 'impacto': 'o quebrador de linha, que espera o ferro gelar',
 'luz': 'ninguém arma de caso pensado: quem traz luz na peça aproveita', 'sombra': 'ninguém arma de caso pensado: o ladrão aproveita', 'som': 'ninguém arma de caso pensado: quem quebra escudo aproveita', 'sal': 'o curandeiro do brejo, na ferida dos seus',
 'vento': 'ninguém arma de caso pensado: quem lança a rajada aproveita o fogo dos outros', 'passagem': 'ninguém: é o que se teme', 'tempo': 'ninguém arma de caso pensado: o cobrador aproveita',
}

# O QUE CADA UM LEVA PARA ARMAR (estados_var.leva_preparo, ao abrir a luta do mundo; dos dois lados, comandado ou não; uma vez por luta cada um; 1 ação). Não é coisa da bolsa: é o que se apanha ao sair para a briga, e acaba com
# ela. Quem não tem ordem usa sozinho; quem o jogador comanda, pela `ordem`. `ess`: a palavra do QUER; `casas`: de quão longe; `poe`: (o estado, quantos turnos) sem dado, porque quem joga está perto e o que se joga molha e
# suja, não fere; `diz`: o que se vê; `rotulo` e `faz`: a linha da tela (o que a coisa faz; o que ela arma, a mesa só diz a quem já viu)
PREPARA = {
 'balde':  dict(ess='água', nome='um balde de água', casas=2, poe=('encharcado', 3), diz='{f} joga o balde de água em {e}', ordem='jogar balde', rotulo='O balde de água', faz='encharca por 3 turnos', quem='quem luta ao lado de um lançador que tenha raio ou gelo, de quem leva gelo no saco, ou de quem ponha o corpo no golpe (se quem lança não usa fogo nem veneno)'),
 'gelo':   dict(ess='gelo', nome='gelo de poço num saco', casas=2, poe=('gelado', 1), diz='{f} abre o saco e despeja gelo de poço em {e}', ordem='jogar gelo', rotulo='O gelo de poço', faz='gela por 1 turno: ele não reage', quem='quem luta ao lado do martelo, contra malha ou placa; contra quem anda sem ferro, quem tem um balde do lado, ou a chuva; e, sem martelo contra ferro, quem anda com quem leva tocha'),
 'azeite': dict(ess='fogo', nome='uma bilha de azeite', casas=2, poe=('untado', 2), diz='{f} quebra uma bilha de azeite em {e}', ordem='jogar azeite', rotulo='A bilha de azeite', faz='anda uma casa por vez, por 2 turnos, e o fogo pega mais', quem='o salteador e quem anda na estrada, quando são dois; e quem luta ao lado de um lançador de fogo'),
 'tocha':  dict(ess='fogo', nome='uma tocha', casas=1, toca='fogo', diz='{f} joga a tocha em {e}', ordem='jogar tocha', rotulo='A tocha', faz='põe fogo nele', quem='quem anda com quem leva o azeite, ou o gelo contra o ferro; e quem luta ao lado de quem envenena por feitiço'),
 'corpo':  dict(ess='peso', nome='o peso do corpo', casas=1, toca='peso', diz='{f} põe o corpo inteiro no golpe', ordem='pôr o corpo', rotulo='O corpo inteiro no golpe', faz='o golpe de sempre, e acerta mais; no molhado, ou no ferro gelado: ?', faz_sabe='o golpe de sempre, e acerta mais; se ferir, leva-o ao chão', faz_gelado='o golpe de sempre, e acerta mais; se ferir, o ferro gelado racha', quem='quem luta de perto'),
}
ARMA_GOLPE = 0.6            # só arma quem, com um golpe médio, tira menos que isto do PV que o outro ainda tem: quem está para derrubar, bate
CASAS_FECHA = 1             # ... e a quantas casas do alvo tem de estar quem vai fechar com a tocha ou com o corpo
TOCHA = (0.03, 2)           # o filete da tocha: (do PV máximo, rodadas)
AZEITE = (0.06, 3)          # o que o azeite faz do fogo que o toca
AZEITE_PINGA = 0.25         # ... e o respingo em quem está encostado: esta parte, por 1 rodada
DA_ESTRADA = ('salteador', 'ladino', 'bandido')
DE_FOGO = DA_ESTRADA + ('aventureiro', 'caçador', 'bardo', 'mercador', 'ferreiro', 'aprendiz')      # quem sai de casa com azeite e tocha, e ao lado de quem não lança elemento nenhum os usa sozinho
PREVENIDO = 6               # na rua, sem quem lance e sem ninguém da estrada: uma turma em cada tantas sai de casa com o que armar
JEITO = {                   # o que pesa na escolha entre os planos que servem (o que não está aqui pesa 1; None: não leva nada)
 'água':    {'prende': 3, 'afunda': 3, 'trinca': 3, None: 1},
 'estrada na água': {'prende': 2, 'afunda': 6, 'trinca': 20, None: 7},      # (o salteador quase nunca anda de ferro: o trinco só serve quando há ferro, e aí pesa)
 'estrada': {'pega': 3, 'afunda': 2, 'prende': 2, 'trinca': 2, None: 1},
 '':        {None: 0},
}
PREPARA_NIVEL = 5           # daí para cima a pessoa sabe armar
CORPO_ACERTO = 4            # o corpo inteiro no golpe: acerta mais, e custa 1 de fôlego a mais

# as frases da mesa: o que se vê quando pega, e quando acaba. {n} o nome; {de} quem pôs
PEGA = {
 'encharcado': '{n} fica encharcado', 'gelado': '{n} fica coberto de gelo: não apara', 'preso': '{n} fica preso {modo}', 'lento': 'as pernas de {n} pesam: uma casa por vez',
 'marcado': 'a luz gruda em {n}: onde for, se vê', 'calado': '{n} abre a boca e não sai som', 'cego': '{n} não vê nada', 'pesado': '{n} pesa como chumbo', 'confuso': '{n} não sabe quem é quem',
 'faminto': 'uma fome funda pega {n}', 'enraizado': '{n} finca os pés', 'ancorado': 'uma corrente prende {n} a {de}',
}
LARGA = {
 'encharcado': '{n} está seco', 'gelado': 'o gelo larga {n}', 'preso': '{n} se vê livre', 'lento': 'as pernas de {n} voltam', 'marcado': 'a luz larga {n}',
 'calado': 'a voz volta a {n}', 'cego': '{n} volta a ver', 'pesado': 'o peso larga {n}', 'confuso': '{n} volta a si', 'faminto': 'a fome larga {n}', 'enraizado': '{n} tira os pés do chão', 'ancorado': 'a corrente de {n} cai',
}
