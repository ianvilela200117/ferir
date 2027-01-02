"""tabelas_armas_ess.py — A ETAPA DA VARIEDADE, ÁREA 5 (ARMAS), parte 3: as 24 essências NA ARMA (o desenho: projeto/etapa_variedade/areas/05_armas.md, §6 e §8).
O código: armas_ess.py, que o armas_var importa e chama. A conta de QUAL essência fala é do essencias.py (w['ess'] e w['ess_fala']); aqui está o que ela FAZ.

AS CINCO PERGUNTAS
(1) Diferente: cada essência muda o que se faz com a arma: onde se fica, em quem se bate, quando se gasta a voz. Nenhuma é "+N" solto.
(2) Ruim: toda essência tem `defeito` (cobrado no código quando vem de parte de chefe ou de núcleo; a matéria de nome cobra o próprio, na área 1) e a RESPOSTA
    (tabelas_materiais.RESPOSTA, lida por reacoes.calada) que cala o poder.
(3) Quem quer: o campo `quer`.
(4) Combina e briga: a lei das vozes e a das opostas (essencias); PAR, abaixo, é o que briga ou troca com o jeito e com o tipo fino.
(5) História: a ferida com a marca da essência (`marca`), a voz que se baixa, se cala e se acorda, e a arma que ninguém reconhece calada.

`n1` (Incomum, Rara), `n2` (Épica, Única) e `n3` (Lendária, Mítica, Primordial) são o único lugar de número de força: a prova mexe só ali.
`lei`: 'sempre' · 'luta' (n3 vezes por luta) · 'cada' (uma vez a cada n3 rodadas) · 'uma' (uma vez por luta; o n3 é outro número).
"""

ARMA_ESS = {
'fogo': dict(f1='quem fere, queima: fogo por 2 rodadas; não soma, renova', n1=(.12, .15), f2='o mesmo, mais forte; e uma vez por rodada metade pula para um inimigo colado no alvo', n2=(.20, .24),
    f3='o mesmo por 3 rodadas, e soma até duas vezes; a casa onde alguém CAI fica acesa 2 rodadas', n3=(.25, .30, .35), lei='sempre', defeito='no escuro você é a tocha: metade da pena do escuro some para quem bate em você',
    cena='3 contra 3 colados', quer='ferreiros e o culto da brasa; nenhum dono de celeiro', marca='a borda preta e seca, sem sangue'),
'gelo': dict(f1='quem fere deixa lento 1 turno; cada alvo, uma vez a cada tantas rodadas', n1=(3, 2), f2='quem fere fica de mão gelada: a guarda dele vale 5 a menos até o fim da rodada seguinte; e o segundo golpe seu que fere o MESMO alvo, na mesma rodada ou na seguinte, o deixa preso no gelo', n2=2,
    f3='prende como na voz; e o preso no gelo que leva impacto, de qualquer um, trinca: a parte racha', n3=(2, 3, 3), lei='sempre', defeito='o metal frio é frágil: aparar ou ser aparado gasta a durabilidade dela',
    cena='2 contra 2 com um malho do seu lado', quer='caçador de pele e carniceiro', marca='a carne branca, que não inchou'),
'raio': dict(f1='o crítico salta para um inimigo a 1 casa do alvo (prefere metal ou molhado)', n1=(.30, .40), f2='todo golpe que fere salta, uma vez por rodada, para quem veste metal ou está molhado: um inimigo a até 2 casas do alvo; não havendo, um dos seus que esteja a 1', n2=(.75, .80),
    f3='salta como na voz; e quem leva o golpe de arma de metal tem de a segurar (2d20 + a mão contra 22) ou a larga; uma vez por luta cada um (chefe: só no crítico)', n3=(.85, .90, .95), lei='sempre', defeito='feitiço de raio dói 25% a mais em você',
    cena='3 contra 3 de malha', quer='capitão que enfrenta linha de placa', marca='um risco em galho, da ferida até o metal mais perto'),
'terra': dict(f1='o primeiro golpe do turno que fere empurra o alvo uma casa para longe de você', n1=1, f2='empurra igual; empurrado contra parede, coisa ou gente, os que se bateram se ferem e podem ir ao chão', n2=(.80, .95),
    f3='`chamar terra`: 1 ação: bate no chão, e todo mundo colado, os seus também, leva a carga da queda; quem cai perde 25% do PV máximo, quem fica de pé 12% (chefe e bicho grande, até 8% por rodada)', n3=(3, 3, 2), lei='cada', defeito='pesa de ficar: a fuga leva 6 a menos', grupo='Serve em grupo: num duelo quase não muda nada',
    cena='corredor ou beira', quer='guarda de portão e de ponte', marca='o osso quebrado longe de onde bateu'),
'vento': dict(f1='depois de ferir você pode recuar 1 casa sem golpe livre (quem você comanda pede: `chamar vento`)', n1=1, f2='corta 1 casa mais longe; na arma Única, o golpe a essa distância tem +1 no acerto', n2=(0, 1),
    f3='quem erra você de perto leva um golpe seu na hora', n3=(1, 1, 2), lei='sempre', defeito='leve demais para segurar: apara com -2 (se só o núcleo a traz, -1), e empurrão em você anda 1 casa a mais',
    cena='duelo contra arma de alcance 1', quer='duelista, mensageiro', marca='corte fino, mais fundo do que devia'),
'peso': dict(f1='contra quem apara (escudo ou arma), mais acerto: a guarda conta menos', n1=(1, 2), f2='o mesmo acerto; e todo golpe seu que chega ou é aparado gasta mais o aço dele', n2=(2, 3),
    f3='o mesmo; e quem está no chão e você fere não se levanta no próximo turno; de pé, fica pesado', n3=(1, 1, 2), lei='sempre', defeito='a luta inteira com 1 de fôlego a menos',
    cena='contra escudo, luta longa', quer='quem enfrenta cavaleiro; o saqueador não: ela estraga o despojo', marca='a armadura funda para dentro, e o homem inteiro'),
'água': dict(f1='quem fere deixa o alvo encharcado', n1=(2, 3), f2='o golpe que ele apara escorre: ainda passa uma parte', n2=(.25, .30),
    f3='o golpe que fere apaga um estado bom ou um encanto aceso; a tela diz qual', n3=(2, 2, 1), lei='cada', defeito='o molhado chama: raio dói 25% a mais em você',
    cena='contra encantador ou escudo alto', quer='quem luta ao lado de um mago de raio', marca='a ferida lavada, sem crosta'),
'sal': dict(f1='morto, espectro e osso sentem como carne', n1=1, f2='a ferida que ela abre não fecha com MAGIA nesta luta (feitiço, poção, regeneração); erva e pano funcionam', n2=1,
    f3='`chamar sal`: 1 ação: risca a casa à sua frente; morto e espírito não a cruzam por 3 rodadas', n3=(1, 1, 2), lei='luta', defeito='arde em você também: toda cura em você rende 20% menos',
    cena='contra mortos, ou contra quem tem curandeiro', quer='santuário e coveiro; o curandeiro a odeia', marca='seca, aberta, com um fio branco na beira'),
'luz': dict(f1='tira parte da sua pena de escuro (golpe e tiro)', n1=(.5, 1), f2='a pena de escuro some para você; e quem fere fica marcado: todos o acham', n2=(2, 3), f3='o crítico cega; o primeiro golpe seu que fere cada alvo também', n3=(1, 2, 3), lei='sempre',
    defeito='brilha: você não faz surpresa com ela na mão', cena='no escuro; na voz, com 2 aliados', quer='mineiro, guarda da noite, juiz', marca='a pele clara em volta, como de sol'),
'sombra': dict(f1='o seu primeiro golpe da luta não pode ser aparado, e tem mais acerto', n1=(2, 4), f2='depois de derrubar alguém você some: ninguém mira em você até a sua próxima ação', n2=1,
    f3='`chamar sombra em ALVO`: de graça: o golpe bate na sombra dele, e a proteção cai (nunca abaixo de quem está nu); uma vez por luta', n3=(1/3, 1/4, 1/5), lei='uma',
    defeito='sob sol forte, sem abrigo, dorme inteira', cena='1 contra 3 fracos; na lei, contra placa', quer='assassino; quem é visto comprando também é visto', marca='nenhum furo na roupa sobre a ferida'),
'som': dict(f1='golpe na cabeça, ou aparado por escudo: a cabeça dele zune (carga de atordoar)', n1=(1, 1), f2='ecoa: um segundo toque que não conta armadura', n2=(.07, .12),
    f3='no que é duro (placa, escudo, osso, casca, gelo) gasta mais e racha a parte, uma vez por alvo; no mole, fala a voz', n3=(3, 4, 5), lei='sempre', defeito='canta quando sai da bainha: sem emboscada',
    cena='contra placa e escudo', quer='mineiro, sapador, quem abre cofre', marca='o osso trincado sob pele inteira'),
'silêncio': dict(f1='quem ela fere não grita, não dá ordem e não chama reforço', n1=(1, 2), f2='quem fere fica calado 2 turnos (o corpo aprende); cada alvo, uma vez a cada tantas rodadas; e quem está sem voz não ouve o golpe vir: +4 no seu acerto contra ele', n2=(3, 2),
    f3='quem ela derruba cai sem som: os outros não testam a coragem, e o seu próximo golpe é como pelas costas', n3=(1, 2, 3), lei='luta', defeito='pesa na língua: com ela na mão você não anima os seus nem solta o brado',
    cena='contra armadura pesada, onde acertar é o difícil; no conjurador, cala a magia por 2 turnos', quer='caçador de mago e ladrão; as Marés proíbem', marca='não se lê: quem olha diz só "morreu"'),
'vida': dict(f1='derrubar alguém fecha a sua ferida um pouco', n1=(.05, .08), f2='cada golpe que fere fecha um pouco a ferida de quem está pior, você ou o colado em você; e devolve 1 de durabilidade a ela, que não quebra nesta luta', n2=(.35, .70, 1.0),
    f3='`chamar vida em ALIADO`: 1 ação: o próximo golpe seu que fere cura nele duas vezes e meia o que ela valeria, e estanca o sangue; e cada golpe ainda fecha como na voz', n3=(2, 2, 3), lei='luta',
    defeito='é viva e quer trato: 7 dias sem uso, dorme até a próxima ferida que VOCÊ abrir', cena='3 contra 3', quer='parteira, casa que tem filho na guerra', marca='a beira rosada, de ferida de dias'),
'podridão': dict(f1='o golpe que chega gasta mais a armadura daquela parte (couro: o dobro)', n1=(1, 2), f2='cada golpe que fere amolece tudo o que ele veste (até 3 vezes; couro, o dobro); e por 3 rodadas a ferida não se ata, e toda cura nele vale metade', n2=(.14, .17),
    f3='amolece como na voz; e um efeito da peça atingida apodrece: dorme até ela passar por conserto', n3=(1, 2, 2), lei='luta', defeito='cheira: aliado colado em você se cura 25% menos',
    cena='contra couro ou quem se cura', quer='quem quer mal a um nobre; a peça podre dá trabalho a ferreiro', marca='verde na beira, antes da hora'),
'tempo': dict(f1='no seu primeiro turno, se você andar, 1 ação a mais', n1=1, f2='a ação a mais; e quem ela fere age por último na rodada seguinte, uma rodada sim, outra não', n2=1,
    f3='`chamar tempo e ORDEM`: de graça, dito antes. No primeiro golpe seu que errar, aquela ação não houve: voltam a ação e o fôlego, e você faz a ORDEM. O erro na ação a mais não conta', n3=(1, 1, 2), lei='luta',
    defeito='o que deu ele cobra: no 3º turno, 1 ação a menos', cena='duelo; na voz, 2 contra 2', quer='duelista, mensageiro; em Quitânia é coisa de templo', marca='o morto esfriou depressa demais'),
'sorte': dict(f1='`chamar sorte`: de graça, ANTES do golpe: se ele errar, rola de novo. Se acertar, gastou à toa', n1=1, f2='o mesmo; e `chamar sorte em ALVO`: o próximo golpe dele que acertar VOCÊ rola de novo', n2=(2, 3),
    f3='`chamar sorte em ALVO`: o seu último dado, que a tela mostra guardado, vira o do próximo golpe dele, e o dele vira o do seu', n3=(2, 2, 3), lei='luta',
    defeito='ela se paga: depois de um crítico seu, o próximo golpe tem -4', cena='duelo', quer='jogador, capitão velho', marca='o golpe entrou por onde não devia: fivela aberta, malha furada'),
'passagem': dict(f1='depois de ferir alguém a até 2 casas, você aparece do outro lado dele, sem golpe livre (quem você comanda pede: `chamar passagem`)', n1=(2, 4),
    f2='`chamar passagem em ALVO`: 1 ação: atira a arma a até tantas casas, e ela volta à mão', n2=(4, 5), f3='`chamar passagem em ALVO`: 1 ação, uma vez por rodada: o golpe alcança quem está longe, através de gente', n3=(2, 3, 4),
    lei='sempre', defeito='abaixo de 1/4 do PV você cai na casa errada', cena='contra linha com guarda e mago', quer='mensageiro e ladrão; Quitânia taxa', marca='furo de entrada, e nenhum de saída'),
'espinho': dict(f1='quem se afasta de você leva um golpe mesmo com a sua reação gasta', n1=1, f2='o golpe em quem se afasta; e quem leva golpe fundo (30% do PV máximo ou mais) fica preso a você (ancorado) 1 turno; cada alvo, uma vez a cada tantas rodadas', n2=(3, 2),
    f3='o espinho fica 3 rodadas: cada casa que ele anda ou é levado tira PV; `arrancar espinho` tira', n3=(.03, .04, .05), lei='sempre', defeito='o cabo também tem: no começo da luta fere você em 2% do PV máximo',
    cena='contra quem recua ou atira', quer='caçador de recompensa, guarda de gado', marca='a ferida puxa para fora, com ponta dentro'),
'vazio': dict(f1='quem ela fere perde Mana', n1=(1, 2), f2='quem ela fere perde mais Mana, e cada ponto que se vai lhe tira 1% do PV; e o golpe que acerta quebra uma proteção mágica (casca, escudo, bênção)', n2=(5, 6),
    f3='a Mana se vai e dói como na voz; e, até o próximo turno dele, nenhuma magia sai dele nem entra nele, cura inclusive; nunca dois turnos seguidos no mesmo', n3=(2, 3, 4), lei='luta',
    defeito='oco dos dois lados: poção e bênção em você valem metade', cena='contra conjurador', quer='caçador de mago; Orvália proíbe, e paga quem entregar o ferreiro', marca='nada em volta: vela acesa ao lado apaga'),
'elo': dict(f1='o óleo posto na lâmina dura mais golpes', n1=(1, 2), f2='se um aliado feriu o mesmo alvo desde o seu último turno, os dois acertam e batem melhor contra ele', n2=(.60, .75),
    f3='`chamar elo em ALVO`: 1 ação: sai da arma o último feitiço que feriu você nesta luta, pela metade', n3=(1, 1, 2), lei='luta', defeito='o que cai ao seu lado dói em você: aliado caído, 5% do PV máximo', grupo='Serve em grupo: num duelo quase não muda nada',
    cena='2 contra 2', quer='irmãos de armas e casais; em Orvália é coisa de templo', marca='dois cortes de armas diferentes que se encontram'),
'veneno': dict(f1='a ferida envenena por 2 rodadas; não soma, vale o maior', n1=(.08, .10), f2='soma: cada ferida põe mais, até um teto, e renova 3 rodadas', n2=(.12, .15),
    f3='o mesmo, com teto maior; e o envenenado que cai espalha: quem o acudir de perto leva metade; na adaga, que fere muitas vezes, a dose e o teto são menores', n3=(.18, .22, .26), lei='sempre', defeito='mão descuidada: na falha total (dois 1), quem se envenena é você',
    cena='duelo longo', quer='herdeiro com pressa; o boticário faz a conta de quem compra antídoto', marca='roxa em volta, e a língua escura'),
'sangue': dict(f1='a ferida sangra nas próximas 2 rodadas em que ele ANDAR ou BATER; se só apara ou toma fôlego, estanca', n1=(.15, .20), f2='quanto mais ferido você, mais ela corta', n2=(.20, .20),
    f3='o mesmo; e bebe: parte do que tirou volta em PV', n3=(.40, .55, .70), lei='sempre', defeito='tem sede: rodada sua sem ferir ninguém tira 1% do seu PV máximo',
    cena='duelo', quer='o culto, quem luta em fúria; o santuário não a benze', marca='sangue demais no chão para o tamanho do corte'),
'fome': dict(f1='uma vez por rodada, quem ela fere perde 1 de fôlego (na Rara, você ganha)', n1=1, f2='cada um que VOCÊ derruba: bate mais até o fim da luta, até 3 vezes', n2=(.12, .15),
    f3='come um efeito da arma que ele usa e o usa até o fim; o dono o tem de volta depois', n3=(1, 1, 2), lei='luta', defeito='da 5ª rodada em diante, rodada sem ferir custa 1 do seu fôlego',
    cena='1 contra 3; na lei, contra arma Rara ou melhor', quer='mercenário pago por cabeça', marca='o corpo mirrado, a barriga funda'),
'mente': dict(f1='o seu primeiro golpe em cada alvo (na Rara, o primeiro de cada rodada) cai na parte menos coberta', n1=(0, 1), f2='cada golpe que ele escapa ensina: mais acerto contra ELE, até 6; acertou, zera', n2=(2, 3),
    f3='quem fere hesita até o turno dele: fica sem reação, e apara você pior', n3=(3, 4, 5), lei='sempre', defeito='ela também aprende você: depois de ferida grave, a noite rende metade do sono',
    cena='contra Defesa alta', quer='mestre de armas, juiz de duelo', marca='um golpe só, no único lugar possível'),
}

# o que a essência faz FORA das leis (leis 1 e 9)
DO_DONO = ('a corda', 'o malho', 'a arma atirada', 'o golpe da ordem')      # golpe livre que é do dono, no turno dele (lei 1): fala
LIGA_VIRTUDE = ('bronze-tardio', 'aço-de-neblina', 'aço-anzol', 'aço-de-trégua', 'amieiro-de-parteira')      # lei 9: a arma usa a virtude, e a linha da essência dorme
METAL = ('espada', 'adaga', 'maça', 'machado', 'martelo', 'lança', 'montante', 'alabarda', 'malho')      # famílias com ferro na ponta (o raio 3 faz largar)
BOM = ('benzido', 'casca', 'acesa', 'guardado', 'seiva', 'furia')      # o que a água 3 apaga
PROTEGE = ('casca', 'guardado', 'benzido')                            # o que o vazio 2 quebra
SEM_FOGO = ('brado',)

# §8: (jeito ou tipo fino, essência) que não somam: 'cala' (o poder da essência não vale com aquele jeito) ou a marca que o código lê
PAR = {
('alabarda', 'espinho'): 'um_por_saida',    # o golpe livre do espinho 1 não se soma ao da Cancela
('azagaia', 'passagem'): 'volta',           # não há `chamar` de atirar: ela já se atira
('machado', 'peso'): 'sem_acerto', ('malho', 'peso'): 'sem_acerto',       # a guarda já não conta: sobra o gasto do aço
('sabre', 'vento'): 'sem_recuo',            # passou: não recua no mesmo golpe
('machado', 'água'): 'sem_passe',           # aparado, vale o gancho; não passa dano
}

# a lei que a FAMÍLIA da arma segura, com jeito ou sem: a adaga fere muitas vezes por turno, e o que se conta por golpe rendia nela o dobro do teto
FAMILIA = {
('adaga', 'veneno'): 'dose_menor',         # na lei: a dose do sussurro e o teto DOSE_MENOR, uma vez por turno (o que cai continua a espalhar)
('adaga', 'vento'): 'contra_curto',        # na lei: o contragolpe como o da arma pesada, um por rodada, uma rodada sim, outra não
}
DOSE_MENOR = .2

# o que se chama (`chamar NOME [em ALVO]`): essência -> {nível: (custa ação?, pede alvo?)}
CHAMA = {
'terra': {3: (True, False)}, 'sal': {3: (True, False)}, 'vida': {3: (True, True)}, 'elo': {3: (True, True)},
'sombra': {3: (False, True)}, 'sorte': {1: (False, False), 2: (False, None), 3: (False, True)}, 'tempo': {3: (False, False)},
'passagem': {1: (False, False), 2: (True, True), 3: (True, True)}, 'vento': {1: (False, False)},
}

SEM_OUVIR = 4               # o silêncio: o acerto a mais em quem está sem voz (não ouve o golpe vir), e no golpe depois de uma queda sem som
OCO_DOI = .01               # o vazio: o que cada ponto de Mana arrancado tira do PV
ESPINHO_FUNDO = .30         # o espinho 2: o golpe que não tira ao menos isto do PV máximo arranha e não prende (medido: +12 contra arqueiro na Épica, teto 9)
ELO_ACERTO = 4              # o elo: o acerto a mais dos dois contra quem ambos feriram
ABALO = .12                 # ... e a de quem fica de pé
TOMBO = .25                 # a terra na lei: a parte do PV máximo que perde quem cai
SALTO = 2                   # o raio na voz: até onde salta de um inimigo para outro
MAO_FRIA = 5                # o gelo na voz: o que a mão gelada tira da guarda
CURA_LEI = 2.5             # a vida na lei: o PV que o `chamar` devolve, em golpes dela
MOLE, MOLE_TETO, PODRE = 3, .6, 3      # a podridão na voz: quantas vezes amolece, o máximo que tira da proteção, os turnos em que a ferida não se ata
TOCHA = .5                 # o defeito do fogo: a parte da pena do escuro que volta contra quem leva a tocha (inteira, comia o dobro do que a essência dá)
CHOQUE = 22                # o raio na lei: segura a arma quem tira isto com 2d20 + a mão que tem nela
PAGINA_NIVEL = {1: 'o sussurro', 2: 'a voz', 3: 'a lei'}
FALA_CURTA = {'fogo': 'a lâmina esquenta', 'gelo': 'a lâmina esfria', 'raio': 'a arma estala', 'terra': 'o golpe pesa no chão', 'vento': 'a arma assobia', 'peso': 'o golpe afunda',
    'água': 'a lâmina pinga', 'sal': 'a lâmina arde', 'luz': 'a lâmina acende', 'sombra': 'a lâmina escurece', 'som': 'o aço canta', 'silêncio': 'o golpe não faz barulho', 'vida': 'a lâmina reverdece',
    'podridão': 'a lâmina cheira', 'tempo': 'o golpe chega antes', 'sorte': 'a sorte vira', 'passagem': 'o golpe passa', 'espinho': 'a lâmina agarra', 'vazio': 'o ar some em volta',
    'elo': 'a lâmina puxa', 'veneno': 'a lâmina baba', 'sangue': 'o sangue não para', 'fome': 'a lâmina come', 'mente': 'a lâmina sabe'}
