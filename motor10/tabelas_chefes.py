"""tabelas_chefes.py — MOTOR 10, A ETAPA DA VARIEDADE, área 3: OS QUATORZE QUE TÊM NOME (os números; as contas: chefes.py; as regras: projeto/etapa_variedade/regras/03_chefes.md).
O que é segredo do mundo (onde estão, o que temem, por que estão ali, o que cada fim faz à região) mora em tabelas_segredo.py, bloco FERAS. Aqui só o que se aprende com o corpo à frente.

AS CINCO PERGUNTAS
  Faz de diferente?   O jeito de matar escolhe o que sobra: fio, ponta, malho, fogo, gelo, feitiço, veneno, captura ou sono. A ordem em que se tira, com três blocos de carcaça, é outra escolha. E há quatro
                      fins para cada um (matar, enganar, curar, aliar), três deles pela bancada do ferreiro.
  Quando é ruim?      Todo jeito estraga uma parte; a ferida grave no lugar errado tira outra; a peça de parte carrega o defeito da essência dela, e o conjunto tem o seu; morto um deles, a região sente.
  Quem mais quer?     Os rivais tentam os acordados; quem perdeu com ele põe preço; quem vive dele guarda rancor de quem mata, e abre porta a quem cura. Parte de quem foi gente é crime.
  Combina e briga?    Com a companhia (quem dá o maior dano escolhe o jeito), a captura (os estados), o sal, a estação, o ofício. A coluna `resposta` de CONJUNTO vale contra quem o veste, dos dois lados.
  Que história conta? A de quem está ali por um motivo, e não por fome. Nenhum deles precisa morrer; o mundo decide sozinho se ninguém for lá.
"""

# ---------- as partes e o jeito de matar ----------
PARTES = {  # base: a família do material (contrato, seção 2) · obra: (tipo, famílias/materiais que aceita)
 'couro':  dict(base='couro',   diz='a pele, a escama ou a casca', obra=[('armadura', None)]),      # pelo → couro · escama → malha · carapaça, barro, ferro → placa
 'osso':   dict(base='osso',    diz='o osso inteiro', obra=[('arma', ('malho','maça','martelo')), ('ferramenta', None), ('escudo', None)]),
 'presa':  dict(base='osso',    diz='a presa, a garra ou o bico', obra=[('arma', ('adaga','espada','machado','lança','montante','alabarda')), ('gazua', None)]),
 'olho':   dict(base='osso',    diz='o olho', obra=[('amuleto', None), ('foco', None)]),
 'tendão': dict(base='couro',   diz='o tendão ou a seda', obra=[('arma', ('arco','besta')), ('amuleto', None)]), 'fole':   dict(base='couro',   diz='o fole, a bolsa ou a garganta', obra=[('ferramenta', None), ('foco', None)]),
 'sangue': dict(base='peçonha', diz='um frasco de sangue', obra='têmpera'),    # não é matéria: tempera UMA peça de outro metal ao nascer (liga='sangue-…', liga_de=[essência]); dura 10 dias, 30 com sal; a peça temperada grava `conjunto` e conta no par e no trio
}
# O JEITO: soma-se na luta o dano que o bicho levou, por tipo (golpe da arma; fogo e gelo do feitiço e do filete; veneno; o resto, magia). O jeito é o tipo com metade ou mais do total; sem metade, `misto`.
JEITO = {   # estraga: a parte não sai · apura: saem DUAS dela
 'corte':    dict(estraga=('couro','sangue'),        apura='osso',   diz='o fio abre a pele e sangra o bicho no chão; o osso sai limpo'),
 'ponta':    dict(estraga=('fole','tendão'),         apura='sangue', diz='a ponta fura o que é de dentro; por um furo só, o sangue se colhe'),
 'impacto':  dict(estraga=('osso','presa'),          apura='couro',  diz='mói por dentro; a pele não tem um rasgo'),
 'fogo':     dict(estraga=('couro','olho','tendão'), apura='presa',  diz='queima o que é mole; a presa endurece'),
 'gelo':     dict(estraga=('sangue',),               apura='olho',   diz='o sangue vira pedra; o olho fica claro'),
 'magia':    dict(estraga=('olho','sangue'),         apura='tendão', diz='o olho se turva; o tendão guarda o tremor'),      # raio e o feitiço sem elemento
 'veneno':   dict(estraga=('sangue','olho'),         apura='fole',   diz='o veneno corre o corpo e se junta na bolsa'),
 'misto':    dict(estraga='o que o tipo do ÚLTIMO golpe estraga', apura=None, diz='morreu de tudo um pouco'),
 'captura':  dict(estraga=(), apura=None, diz='caiu preso, sem rasgo'), 'sono':     dict(estraga=(), apura=None, diz='não chegou a abrir os olhos'),    # morto de surpresa sem ter agido: tudo inteiro, mas o núcleo nasce `dormindo`
 'engano':   dict(estraga='todas menos uma (sorte_fixa)', apura=None, diz='o tempo e os bichos chegaram antes'),    # morreu fora de luta: queda, armadilha, fome
}
GRAVE = {'cabeça':'olho', 'tronco':'fole', 'braços':'presa', 'pernas':'tendão'}      # uma ferida GRAVE nesse lugar também perde a parte: mirar a cabeça acaba mais cedo e cega o prêmio

# ---------- o que cada um deixa inteiro: K: ([(parte, material, nome à mesa, essência)], (os jeitos que o deixam inteiro)) ----------
DEIXA = {   # K: [(parte, material, nome à mesa, essência)], inteiro
 'come-ferro':   ([('couro','couro-ferrado','couro ferrado','fome'), ('fole','moela-de-ferro','moela de ferro','fome'), ('presa','presa-de-arado','presa de arado','terra')], ('gelo','magia','veneno')),
 'mao-leve':   ([('couro','pena-de-ladra','manto de pena','sorte'), ('presa','garra-de-ladra','garra de ladra','sorte'), ('olho','olho-de-ladra','olho de ladra','luz')], ('ponta','gelo')),
 'coroa-rasa':   ([('couro','pele-de-coroa','pele do lobo-rei','elo'), ('presa','colmilho-de-coroa','colmilho do lobo-rei','elo'), ('tendão','tendão-de-coroa','tendão do lobo-rei','sangue')], ('gelo','magia','veneno')),
 'sineiro':      ([('couro','pele-do-sineiro','pele do Sineiro','som'), ('osso','osso-do-sineiro','osso do Sineiro','som'), ('sangue','sangue-do-sineiro','sangue do Sineiro','sangue')], ('ponta',)),
 'segura-teto':  ([('couro','casca-de-escora','casca de barro cozido','terra'), ('osso','viga-do-peito','viga do peito','terra'), ('olho','olho-de-barro','olho de barro','peso')], ('ponta','gelo')),
 'trovao-manco': ([('couro','pluma-de-trovão','pluma de trovão','raio'), ('presa','bico-de-trovão','bico de trovão','raio'), ('osso','osso-oco','osso oco','vento')], ('ponta','gelo','magia','veneno')),
 'bolor':        ([('couro','casca-de-bolor','casca de bolor','podridão'), ('fole','fole-de-esporo','fole de esporo','podridão'), ('osso','osso-florido','osso florido','vida')], ('gelo','magia','veneno')),
 'mae-do-brejo':  ([('couro','escama-da-mãe','escama da Mãe','vida'), ('osso','costela-da-mãe','costela da Mãe','vida'), ('fole','bolsa-da-mãe','bolsa da Mãe','veneno')], ('gelo','magia','veneno')),
 'mestre-ontem': ([('olho','olho-de-ontem','olho de ontem','tempo'), ('osso','falange-de-ontem','falange de ontem','tempo'), ('sangue','sangue-de-ontem','sangue de ontem','mente')], ('ponta',)),
 'viuva':        ([('couro','asa-da-viúva','asa da Viúva','vento'), ('presa','esporão-da-viúva','esporão da Viúva','vento'), ('fole','garganta-da-viúva','garganta da Viúva','som')], ('gelo','magia','veneno')),
 'fiel':         ([('couro','placa-do-fiel','placa do Fiel','peso'), ('osso','osso-do-fiel','osso do Fiel','peso'), ('olho','visor-do-fiel','visor do Fiel','silêncio')], ('ponta','gelo')),
 'rescaldo':     ([('couro','escama-de-rescaldo','escama de rescaldo','fogo'), ('osso','osso-de-rescaldo','osso de rescaldo','fogo'), ('fole','fole-de-rescaldo','fole de rescaldo','vida')], ('gelo','magia','veneno')),
 'credor':       ([('presa','canino-do-credor','canino do Credor','sangue'), ('sangue','sangue-do-credor','sangue do Credor','sangue'), ('olho','olho-do-credor','olho do Credor','mente')], ('ponta',)),
 'fiandeira':    ([('couro','casca-cega','casca cega','silêncio'), ('tendão','seda-cega','seda cega','silêncio'), ('fole','bolsa-de-fio','bolsa de fio','espinho')], ('impacto','gelo','magia','veneno')),
}
VISTO = {'couro': 'pele estranha', 'osso': 'osso estranho', 'presa': 'presa estranha', 'olho': 'olho estranho', 'tendão': 'tendão estranho', 'fole': 'bolsa estranha', 'sangue': 'sangue estranho', 'badalo': 'badalo estranho'}      # como a parte se chama antes de se saber o nome (o sinal vai ao lado)
TRATO = dict(a=('ceder ao que ela pede, sem pressa', {'custa': {'blocos': .34}, 'da': {'defeito': .5}}), b=('dobrá-la à força, enquanto dura o calor', {'custa': {'blocos': -.34}, 'da': {'defeito': 2}}))      # o jeito de trabalhar a parte de quem tinha nome (a forma da área 1): o que ela pede é a frase da essência
SINAL_MAT = {   # o que se vê em cada parte antes de saber (contrato, seção 2: `sinal`). O defeito e o trato dela são os da essência; nenhuma é viva nem tem segundo poder
 'couro-ferrado': 'o pelo prende na fivela e não larga', 'moela-de-ferro': 'há pregos inteiros dentro, e estão lisos', 'presa-de-arado': 'terra velha na raiz, que não sai com água',
 'pena-de-ladra': 'cada pena de uma cor, e nenhuma dela', 'garra-de-ladra': 'fecha sozinha sobre o que brilha', 'olho-de-ladra': 'mostra a sala inteira num ponto só',
 'pele-de-coroa': 'o pelo da nuca cresce em roda', 'colmilho-de-coroa': 'dois deles, lado a lado, encostam-se', 'tendão-de-coroa': 'esticado, bate como um pulso',
 'pele-do-sineiro': 'arrepia antes do trovão e do sino', 'osso-do-sineiro': 'batido com a unha, demora a calar', 'sangue-do-sineiro': 'treme no frasco com a mesa parada', 'badalo-velho': 'polido num lado só, onde a mão pegava',
 'casca-de-escora': 'tem a marca de dedos por dentro', 'viga-do-peito': 'barro com a fibra de madeira', 'olho-de-barro': 'afunda na palha, e não rola',
 'pluma-de-trovão': 'levanta o cabelo de quem chega perto', 'bico-de-trovão': 'cheira a chuva que ainda não caiu', 'osso-oco': 'assobia quando se vira',
 'casca-de-bolor': 'cede ao dedo e volta', 'fole-de-esporo': 'solta um pó que brilha contra a luz', 'osso-florido': 'dá flor no escuro',
 'escama-da-mãe': 'riscada, amanhece sem o risco', 'costela-da-mãe': 'tem dois nós, como se fosse quebrar em duas', 'bolsa-da-mãe': 'a pele da mão dorme só de segurar',
 'olho-de-ontem': 'o que passa diante dele passa duas vezes', 'falange-de-ontem': 'gasta de segurar pena', 'sangue-de-ontem': 'seca, e de manhã está líquido',
 'asa-da-viúva': 'não fica dobrada', 'esporão-da-viúva': 'aponta para onde sopra', 'garganta-da-viúva': 'perto do ouvido, dá um tom',
 'placa-do-fiel': 'fria do lado de dentro', 'osso-do-fiel': 'a balança mente quando está no prato', 'visor-do-fiel': 'quem olha por ele não ouve a própria voz',
 'escama-de-rescaldo': 'a neve não assenta nela', 'osso-de-rescaldo': 'a brasa corre por dentro quando se sopra', 'fole-de-rescaldo': 'enche e esvazia, devagar, sozinho',
 'canino-do-credor': 'nunca fica sujo', 'sangue-do-credor': 'sobe pela parede do vidro na direção de quem o segura', 'olho-do-credor': 'parece contar',
 'casca-cega': 'o golpe nela não faz barulho', 'seda-cega': 'não se vê, só se sente', 'bolsa-de-fio': 'pica a mão por dentro da luva',
}
QUER = {'segura-teto':'ordem','trovao-manco':'altura','bolor':'doente','mae-do-brejo':'sossego','mestre-ontem':'vigília','viuva':'mato','fiel':'palavra','rescaldo':'lenha','credor':'prata','fiandeira':'boca fechada'}      # a vontade do núcleo dele. Os quatro de categoria 2 não deixam núcleo

# ---------- o que as peças dele fazem juntas ----------
CONJUNTO = {  # K: (par, trio, defeito, resposta)
 'come-ferro':   ('mastigar (1 de metal da carga; a primeira do turno não custa ação): a sua peça mais gasta recupera 5 de durabilidade, no meio da luta mesmo', 'peça que você quebra na luta lhe rende 1 de metal da categoria dela (até a Rara), uma vez por luta', 'come 1 de metal da carga por dia; sem ele, 1 de durabilidade da pior peça sua', 'inimigo sem metal'),
 'mao-leve':   ('ao abrir a luta, você vê a melhor peça deles e os efeitos dela', 'seu crítico, e todo golpe seu que abre ferida, arranca a peça de armadura da parte atingida: ela cai no chão, e vestir de novo custa 2 ações', 'ladrão escolhe você primeiro', 'quem não veste armadura; fivela dobrada (1 de couro, antes da luta)'),
 'coroa-rasa':   ('a cada rodada você diz o nome de um aliado: ele age logo depois de você', 'quem você feriu não recua nem foge enquanto um dos seus está colado nele', 'sozinho, −2 de coragem', 'afastar o companheiro'),
 'sineiro':      ('seu terceiro golpe certo da luta atordoa (e cada terceiro)', 'e quem o ouve a até 3 casas testa coragem', 'nem você nem os seus surpreendem ninguém', 'calado, a conta para'),
 'segura-teto':  ('a sua guarda de um aliado não gasta reação, uma vez por rodada', 'sopro e feitiço de área: quem está na sua casa leva metade', 'você não recua por vontade', 'encharcado'),
 'trovao-manco': ('raio em você ou em quem está colado cai pela metade', 'e o seu próximo golpe o devolve: salta para o segundo', 'sob chuva, é o primeiro alvo de todo raio', 'terra; encharcado leva inteiro'),
 'bolor':        ('você não pega febre', 'uma vez por semana, tira a doença de alguém: ela fica em você 3 dias, calada, e some', 'poção de cura rende metade', 'fogo: enquanto queima, o conjunto dorme'),
 'mae-do-brejo':  ('a ferida leve mais nova fecha no fim da luta', 'uma vez por luta, a ferida grave só pesa 3 rodadas depois', 'o fogo em você dura uma rodada a mais', 'fogo'),
 'mestre-ontem': ('uma vez por dia, refaz um teste falho fora da luta; vale o segundo, mesmo pior', 'uma vez por semana, desfaz o último bloco da bancada: a matéria volta, a hora não', 'a cada uso do trio, a última página do caderno volta a "?"', 'sorte acordada em quem está perto'),
 'viuva':        ('grito (1 ação, uma vez por luta): o inimigo que você nomeia vem até a sua casa no turno dele, por cima do que queria', 'depois de andar 2 casas, seu golpe empurra uma', 'em lugar fechado o conjunto dorme', 'calado, preso, ou sem ouvido (sem vida, quem está em silêncio)'),
 'fiel':         ('a sua arma não se perde nem cai da mão', 'marque um alvo: até ele cair, os outros têm −4 contra você, e você −4 contra eles', 'não pode fugir enquanto o marcado está de pé', 'o marcado foge: acaba'),
 'rescaldo':     ('a panela não pede lenha, em casa ou no ermo; e o frio do chão não cansa: no ermo, dormir no chão descansa como numa cama', 'a forja onde os três estão tem um fogo que não é comum (a saga da Mítica o aceita)', 'no inverno pede 1 de lenha por dia, ou dorme', 'encharcado'),
 'credor':       ('emprestado (sem ação, uma vez por luta): uma ação a mais agora, e uma a menos no seu turno seguinte; até lá, −4 de defesa', 'uma vez por luta, quem você feriu testa coragem: rende-se, ou sangra (não na luta em que o seu núcleo de hidra já brotou)', 'dívida vencida sua faz o conjunto dormir', 'bater nele no turno em que deve; quem não tem sangue não se rende à dívida'),
 'fiandeira':    ('você luta de ouvido: escuro, névoa e sombra não pesam contra quem fez barulho na rodada (golpeou, lançou, falou, andou de placa)', 'quem erra um golpe de perto em você fica preso 1 turno (teia), uma vez por inimigo e um por rodada', 'na luta, a sua ordem só chega a quem está a até 3 casas', 'ficar parado e quieto; atacar de longe; fogo na teia'),
}

# ---------- os números ----------
ESTADOS = ('vivo', 'morto', 'enganado', 'curado', 'aliado')
NUMERO = {2: 31, 3: 37, 4: 43, 5: 49}      # enganar, curar e aliar, pela categoria
RASTRO = {2: 27, 3: 31, 4: 37, 5: 43}      # seguir: Percepção; por -8, ele o acha
PAGINA_MENOS = 3; PRESO_MENOS = 6; RANCOR = 3          # cada página além da exigida; o capturado; o enganado que volta
COISA_MENOS = 4; ENCOMENDA_VEZES = 3; ENCOMENDA_MAO = 4      # a coisa: o número menos 4; quem não forja paga três vezes a matéria a uma mão 4 ou mais
ESPERA = 10; ATACA = 8                      # falhou: de novo em 10 dias; por 8 ou mais, ele ataca e age primeiro
TIRA = {0: 35, 1: 45, 2: 55, 3: 65, 4: 75, 5: 82, 6: 90, 7: 94, 8: 98}      # a chance de tirar a parte inteira, pela mão
AJUDA_MAO = 2; ESTRAGOU = 3; ESTRAGOU_CAT = 2                # a mão que ajuda tira outra no mesmo bloco; a que falha vira 3 de matéria comum Rara
CARCACA = 3; CARCACA_LONGA = 6; CARCACA_SAL = 3; BICHO_VEM = .20      # blocos que o corpo dura; no inverno, na masmorra ou com 3 de sal; no ermo, a chance por bloco de chegar outro
CORPO_FORJA = ('segura-teto', 'fiel')      # corpo de barro, ferro ou placa: tira-se com a mão da forja
A_MAIS = {'corte': 'osso', 'impacto': 'couro', 'veneno': 'peçonha'}      # o 1 a mais do bicho comum, pela matéria que o jeito apura (a peçonha, só de quem já a dá)
SANGUE_DIAS = 10; SANGUE_SAL = 30           # quantos dias o frasco serve
PRECO_VEZES = 1.6                           # a parte vale isto da matéria comum da base, na categoria dela
MATAR_DEPOIS = 20; SUCESSOR = 90; PRAZO = 60            # dias: o que a morte faz começa; o sucessor; quanto dura o que tem prazo
RESERVA = {'mineiro': ('mineiro', 'lenhador', 'lavrador')}; MORRE_VILAS = 3      # o papel de quem a morte dele leva, com os de reserva; e em quantos povoados, do mais perto para o mais longe, se procura
COBRA_PARTE = .10; COBRA_MIN = 20          # o cobrador: por semana, a parte da prata de quem tem mais ali (com 20 ou mais)
COM_PRAZO = ('produz', 'vagantes', 'perigo', 'coleta', 'adoece', 'raio', 'inverno', 'mare', 'dívida', 'ratos')      # o resto fica
MEXIDA = 28                                 # o mesmo ermo não recebe outra novidade antes disto
SINAL = 6                                   # a espécie nova: o boato vem estes dias antes do bicho
RIVAL_CADA = 30; RIVAL_NIVEL = .8; RIVAL_ATE = .45; SEGUIDO = 10         # os rivais tentam um acordado; nunca o que o jogador seguiu há pouco
VIVO_RANCOR = -8; VIVO_ABRE = 10; GENTE_RANCOR = -6
FERRO_SEMANA = 3; FERRO_NIVEL = 30; FERRO_MAIS = 5; FERRO_ATE = 60
PREMIO = {2: 120, 3: 300, 4: 700, 5: 1500}      # o que a vila junta pela cabeça dele, até isto, do que tem
TRATO_FALTAS = 2; TRATO_DIAS = 28; DADA_DIAS = 364
# ---------- a luta (os números de cada regra; qual é de quem, a luta mostra) ----------
RAIO_DESCE = 1; AREIA_PARA = 1; AREIA_NU = 3      # em turnos: o que desce no ferro fincado, e os mortos quando a ampulheta se parte; e a proteção dele (×) daí em diante
IMA = 1; CASCA = .15; CASCA_ATE = 3; TETO_PV = .25; TETO_CASAS = 4; ESCORAS = 2; RAIO_PV = .33; ESPORO = (.06, 3); ESPORO_CD = 15; BOCAS = 3; VOLTA_CADA = 3; VOLTA_ATRAS = 2; AMPULHETA = 2
FOGE_CASAS = 1; GASTA_MAIS = 1 / 6; SOPROS = 2; SOPRO_ABRE = .75; AGUA = 1.5; BEBE_CADA = 3; BEBE = .5; OUVE_ACERTO = 8; CANTA = dict(acerto=-12, defesa=-6); SO_MAIS = 2; SOM = dict(impacto=3, feitico=2, golpe=1, passo=1, escudo=4)
RONDA_DEF = 4; TRES = 3; RECUO_PROT = 1.2; SECO = 3; SALGADO = 3
CONJ = dict(mastiga=5, coragem=-2, marca=-4, atordoa=3, ouve=3, longe=3, raio=.5, area=.5, teia=1, grave=3, foge=1, deve=4)
CONJ_CD = 26        # o susto do sino e o da cobrança
BADALO = ('badalo-velho', 'badalo velho', 'som')        # o que um deles dá, curado, no lugar de uma parte: metal, da categoria dele
# a prova o mede: contra quatro homens do degrau dele, sem a resposta, o grupo vence de 25 a 45%; com ela, de 50 a 75% (mudou um número daqui: `python3 provas_chefes.py medir 1000 grava`)
# K: (PV ×, acerto +, ações a mais por turno, proteção ×)
VIGOR = {'come-ferro': (.65, -2, 0, 1), 'mao-leve': (8.4, 4, 1, 2), 'coroa-rasa': (8, 7, 2, 1.2), 'sineiro': (4.8, 0, 1, 1), 'segura-teto': (4.8, 0, 2, 1), 'trovao-manco': (2.8, 1, 1, 1), 'bolor': (3.5, 0, 1, 1),
         'mae-do-brejo': (.96, 0, 1, 1), 'mestre-ontem': (7.5, 4, 1, 5.2), 'viuva': (.77, 0, 1, 1), 'fiel': (1.15, 0, 1, 1), 'rescaldo': (1.27, 0, 1, 1), 'credor': (.43, -8, 0, 4), 'fiandeira': (3.3, 0, 1, 1)}
LACAIOS = {'mestre-ontem': (('esqueleto', 4),)}
