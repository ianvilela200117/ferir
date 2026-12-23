#!/usr/bin/env python3
"""tabelas_evolui.py: A TÉCNICA QUE É SÓ DELE (a equipe do Dia 310, a frente EVOLUI: o contrato, seção 10). Só números e frases; a regra mora no evolui.py.

O PORQUÊ. O grau é um número que sobe: dois guerreiros com o Corte de Brasa no Mestre eram o mesmo guerreiro. Aqui a técnica passa a ser DE ALGUÉM:
  O PENDOR   no Adepto, a técnica que se manda fazer pergunta que jeito ela ganha, um entre dois, para a vida toda. O par sai do que a técnica FAZ (a linha dela na tabela das habilidades), e não de uma lista de
             nomes: a técnica nova de amanhã já chega com o par dela.
  A TRANÇA   duas técnicas que andaram juntas viram uma, com o nome que o jogador puser; as duas somem, e sobra uma vaga.

O TAMANHO (a medida: provas_evolui, EV14 e EV15). O pendor vale de 0 a uns 9 pontos de vitória no duelo de iguais, e a trança fica na faixa da Arte (pequena até 14, grande até 25, no Perito). O que se provou que
NÃO serve: "mais dano por mais fôlego" (o golpe da arma já se repete, e o fôlego acaba antes), e a trança que cobra o fôlego das duas (fica pior do que ter só a melhor).
"""

# ---------- O PENDOR ----------
GRAU = 2                    # o grau em que a técnica pergunta (o Adepto)
ABERTAS = 2                 # quantas perguntas de jeito ficam abertas ao mesmo tempo no caderno (as outras esperam a vez)
FUNDO = 1.5                 # FUNDO: o que a técnica deixa no outro (o fogo, o sangue, a carga, o estorvo) vezes isto
FUNDO_CAMPOS = ('queima', 'sangra', 'pernas', 'cabeca', 'cega', 'filete', 'carga')      # os campos da linha que o FUNDO engorda (do par, só o primeiro número: as rodadas são as mesmas)
FUNDO_DEFESA = 2            # FUNDO na que dá Defesa a quem a faz (a Pele de Ferro): isto a mais, no teto de +8
SEGUIDO = 1                 # SEGUIDO: o fôlego que volta quando ela fere (uma vez por turno, por técnica)
FECHADO = 2                 # FECHADO: a Defesa a mais até o próximo turno (com a Pele de Ferro ou a guarda, vale a maior; no teto de +8)
CHEIO = (2, .15)            # CHEIO, nas que pagam Mana: o acerto e o dano a mais
POUPADO = 1                 # POUPADO, nas que pagam Mana: a Mana a menos (nunca abaixo de 1)

JEITO = dict(fundo=('fundo', 'funda'), seguido=('seguido', 'seguida'), fechado=('fechado', 'fechada'), cheio=('cheio', 'cheia'), poupado=('poupado', 'poupada'),      # o nome, no masculino e no feminino
             longo=('longo', 'longa'), seco=('seco', 'seca'), firme=('firme', 'firme'), manhoso=('manhoso', 'manhosa'), caprichoso=('caprichoso', 'caprichosa'), leve=('leve', 'leve'), forte=('forte', 'forte'),
             largo=('largo', 'larga'), agudo=('agudo', 'aguda'), farto=('farto', 'farta'))      # (do `longo` em diante: os das que não são de luta, V.VIDA)

# As que não são linha de Arte: o par de cada uma, pela chave (só as que têm quem as faça na luta; a muda não pergunta nada: nada se promete que não se cumpra)
PAR = dict(corte_fundo=('fundo', 'seguido'), rasteira=('fundo', 'seguido'), tranco=('seguido', 'fechado'), varrida=('seguido', 'fechado'), mira_firme=('fundo', 'fechado'), golpe_voto=('cheio', 'poupado'),
           brado=('fundo', 'fechado'), estanca=('fundo', 'seguido'), ferro_brasa=('seguido', 'fechado'), sopro_volta=('fundo', 'fechado'))
NUMERO = {('mira_firme', 'fundo', 'acerto'): ('+', 2), ('brado', 'fundo', 'cd'): ('+', 2), ('golpe_voto', 'cheio', 'dano'): ('+', .15), ('golpe_voto', 'poupado', 'mana'): ('-', 1), ('sopro_volta', 'fundo', 'pv'): ('x', 1.5)}      # o número da habilidade que o jeito muda (a Mira era seguida: quem mira gasta a ação parado, está com o fôlego cheio, e o que voltava se perdia)
ESTANCA_FUNDO = 1.5         # a Mão que Estanca, funda: a vida que a atadura devolve vezes isto
# AS QUE NÃO SÃO DE LUTA e se mandam fazer (a de fala, a de casa, a de oficina): só pergunta a que tem DOIS números que servem para a vida toda, um para cada jeito; a que tem um só (a Língua de Feira, a Voz da
# Praça, a Têmpera Certa, o Colher o Jeito) não teria o que escolher. {técnica: {jeito: {o campo da linha dela: ('+', isto a mais) ou ('x', vezes isto)}}}. São os campos do catálogo novo (tabelas_catalogo.py):
# sem eles, a técnica não pergunta nada. Os nomes destes jeitos são só daqui: é por eles que o grau sabe que leva um jeito dentro (evolui.Grau)
VIDA = dict(ameaca_surda=dict(longo=dict(dias=('+', 1)), seco=dict(mais=('+', 2))), penhor=dict(firme=dict(segura=('+', 2)), manhoso=dict(quebrada=('+', 2))),
            paciencia=dict(caprichoso=dict(prumo=('+', 1)), leve=dict(folga=('+', 1))), benzimento=dict(forte=dict(mais=('+', 1)), largo=dict(pessoas=('x', 1.5))),
            risco_talho=dict(agudo=dict(mais=('+', 2)), farto=dict(mes=('+', 1))))

# ---------- AS FRASES ({ele}: ele ou ela, pelo artigo da técnica) ----------
DEIXA = dict(queima='o fogo que {ele} deixa', sangra='o sangue que {ele} tira', filete='o sangue que {ele} tira', pernas='o desequilíbrio que {ele} põe nas pernas', carga='o desequilíbrio que {ele} põe nas pernas',
             cabeca='o baque que {ele} põe na cabeça', cega='o que {ele} tira do golpe do outro')
FRASE = dict(fundo='{deixa} metade a mais', seguido='se fere, devolve 1 de fôlego (uma vez por turno)', fechado='depois {dele}, +2 na Defesa até o próximo turno', cheio='+2 no acerto e 15% a mais de dano',
             poupado='custa 1 de Mana a menos')
CURTA = dict(seguido='se fere, 1 de fôlego volta', fechado='+2 na Defesa depois', cheio='+2 no acerto, 15% a mais de dano', fundo='o que deixa, metade a mais')      # nas ORDENS DE AGORA, onde a linha é curta
DEPOIS = r'(?:(?:ainda|por ora|agora|hoje),? )*nao\b.*|(?:depois|mais tarde|espera|talvez|sei la|deixa|outra hora)(?:,? (?:eu|a gente|para|pra|mais|quem sabe)\b.*)?'      # a resposta inteira de quem ainda não quer escolher (sem acento, minúscula): "agora não", "depois eu vejo"
NEGA = ('nao', 'nem', 'menos', 'talvez', 'exceto')      # com uma destas na resposta, o jeito dito não se grava sem o Mestre conferir: é para a vida toda
SIM = tuple('sim quero claro aceito ok isso bora beleza pode topo vamos'.split())      # quem só diz que sim ainda não deu o nome
FRASE_DE = {      # as que dizem outra coisa: (a técnica, o jeito) ou (o caso, o jeito)
    ('defesa', 'fundo'): 'dá 2 a mais de Defesa (o teto segue em 8, com a do escudo)', ('defesa', 'seguido'): 'se você chega ao próximo turno sem perder vida, devolve 1 de fôlego',
    ('ponta', 'seguido'): 'se a ponta fere quem chega, devolve 1 de fôlego (uma vez por turno)', ('sem dado', 'cheio'): '+2 no acerto',
    ('brado', 'fundo'): 'o medo que ele põe é mais difícil de aguentar (2 a mais)', ('brado', 'fechado'): 'depois dele, +2 na Defesa até o próximo turno',
    ('golpe_voto', 'cheio'): 'o voto dá 15% a mais de dano', ('estanca', 'fundo'): 'devolve metade a mais de vida', ('estanca', 'seguido'): 'cada vez que ata, devolve 1 de fôlego a quem ata',
    ('ferro_brasa', 'seguido'): 'na luta, devolve 1 de fôlego a quem o passa', ('ferro_brasa', 'fechado'): 'na luta, quem o passa fica com +2 na Defesa até o próximo turno',
    ('sopro_volta', 'fundo'): 'quem se levanta volta com metade a mais de vida', ('sopro_volta', 'fechado'): 'quem dá o sopro e quem se levanta ficam com +2 na Defesa, cada um até o próximo turno dele',
    ('mira_firme', 'fundo'): 'o tiro mirado ganha 2 a mais no acerto', ('mira_firme', 'fechado'): 'quem mira fica com +2 na Defesa até o próximo turno',
    ('varrida', 'seguido'): 'se o segundo golpe fere, devolve 1 de fôlego (uma vez por turno)',
    ('ameaca_surda', 'longo'): 'o medo que ela deixa dura 1 dia a mais', ('ameaca_surda', 'seco'): '+2 no teste da ameaça',
    ('penhor', 'firme'): 'a palavra salva também quem falha por 2 a mais', ('penhor', 'manhoso'): 'a palavra quebrada pesa 2 a menos na lembrança dele',
    ('paciencia', 'caprichoso'): '1 a mais de prumo nas obras do dia', ('paciencia', 'leve'): 'a obra que fecha tira 1 a mais de cansaço',
    ('benzimento', 'forte'): 'a coragem e a Firmeza que ele dá valem 1 a mais', ('benzimento', 'largo'): 'alcança metade a mais de gente',
    ('risco_talho', 'agudo'): '+2 no estudo da peça', ('risco_talho', 'farto'): 'cada talho abre 1 obra a mais por mês'}

# ---------- A VOLTA ATRÁS (uma na vida) ----------
VOLTA_BLOCOS = 10           # os blocos de treino com o mestre
VOLTA_MESTRE = 4            # o grau que o mestre tem de ter na técnica (o Mestre)

# ---------- A TRANÇA: duas técnicas viram uma ----------
TRANCA_GRAU = 2             # as duas no Adepto ou mais
TRANCA_LUTAS = 3            # as lutas ganhas em que as duas saíram
TRANCA_DUREZA = 2           # a dureza que a luta tem de ter para contar (surrar um fraco não ensina nada)
TRANCA_BLOCOS = 10          # o treino que a fecha
TRANCA_DANO = 1.40          # o teto do dano da que é golpe
TRANCA_CABEM = ((60, 3), (30, 2), (1, 1))      # quantas uma pessoa faz na vida: uma até o nível 29, duas até o 59, três depois
TRANCA_DE_NOVO = 5          # quem disse "ainda não" ouve a pergunta de novo depois de mais tantas lutas ganhas com as duas (ou quando quiser: `evolui.py tranca A B`)
TRANCA_COPIA = 3            # quem a leva tantas vezes numa luta e sai vivo pega o jeito dela
TRANCA_ORIGEM = dict(letra='Tr', nome='tranca', teto=5, diz='da trança de duas técnicas suas')      # a origem nova: sobe até o Grão-Mestre; ninguém a ensina

# as declaradas, como linha de Arte: {campo da linha: o número dela na tabela das habilidades}. O Tranco leva os usos por luta: a trança tira o turno tantas vezes por luta quantas ele tirava
TRADUZ = dict(corte_fundo=dict(acerto='acerto', sangra='filete'), rasteira=dict(acerto='acerto', pernas='carga'), tranco=dict(acerto='acerto', tranco='usos'))
CONTROLE = ('pernas', 'cabeca', 'derruba', 'tonteia', 'turno', 'prende', 'tranco')      # derrubar, prender, tirar o turno: em muitos de uma vez, não se trança (medido: 16,7 pontos já no Iniciante)
COM_DANO = ('queima', 'sangra', 'pernas', 'cabeca', 'puxa', 'afasta')      # o que só entra em quem perdeu PV (a grande sem dado não o leva)
CARREGA = COM_DANO + ('cega', 'quebra', 'prende', 'tranco', 'recua', 'anda', 'defesa', 'planta')      # o que uma técnica leva à outra
CONHECE = CARREGA + ('acerto', 'dano', 'dado', 'alvos', 'golpes', 'ponta', 'segura', 'turno', 'derruba', 'tonteia')      # os campos que a trança sabe cumprir e dizer: a linha que traz outro (um gesto que só a técnica dela sabe fazer) não se trança
ESTADOS = dict(chao='no chão', preso='preso', sangra='sangrando ou ardendo', tonto='tonto', folego='sem fôlego', errou='que errou na sua guarda', agressor='que o acertou por último')      # em quem a técnica com `so_em` pega (as palavras do tabelas_novas.ESTADOS)
# A QUE PEGA VÁRIOS (o Arco de Aço, o Giro do Malho, o Ciclone), OU BATE MAIS DE UMA VEZ (a Dança das Lâminas): o que a outra põe entra tantas vezes quantos os alvos ou os golpes, e sem isto passava da faixa (medido no
# Perito: a pequena, um contra quatro, de 19 a 24 pontos, e sozinha 12 a 15; a Dança com o Corte de Brasa, no duelo, 28,3 em 1.600 lutas, e sozinha 16,9)
AREA = ('colados', 'volta', 'linha', 'casa')
AREA_MEIO = ('recua', 'anda', 'defesa')      # o acerto que a outra traz vale a metade (para cima); na que PEGA VÁRIOS, a corrida e a Defesa também
AREA_PESA = ('queima', 'sangra', 'defesa', 'cega', 'quebra')      # na PEQUENA, se a outra deixa um destes em cada um, o golpe bate mais leve em todos:
AREA_DANO = .8
AREA_FICA = ('queima', 'sangra')      # na que PAGA MANA, ou bate mais de uma vez, o golpe é o dela, e o fogo e o sangue que a outra deixa em cada um valem isto do que valiam:
AREA_FOGO = .5
# O TETO DA QUE ACERTA UM: a trança não passa da faixa de uma Arte do porte dela (provas_habilidades.ARTE_META: a pequena até +14, a grande até +25 no Perito). A FORÇA de uma linha é a soma dos números dela, cada um pelo
# seu peso, em pontos de vitória; os pesos saíram, por mínimos quadrados, das medidas de uns 250 pares (a conta erra de 3 a 4 pontos: por isso o teto do Perito fica de 2 a 3 abaixo da faixa). Quando as duas somadas passam do teto
# do grau, encolhe primeiro o acerto e o dano a mais, depois o que a outra põe, até a metade, e por último o golpe bate mais leve (evolui._cabe)
TETO = dict(pequena=(8, 9.5, 11, 12, 16, 20), miuda=(11, 13, 15, 17, 21, 25), grande=(13, 16, 18.5, 21.5, 27.5, 33))
MIUDA = 2                   # a que paga até isto de Mana (o Dardo, o Cipó, a Cobrança) sai muitas vezes numa luta: o teto dela fica entre os outros dois
PESA_BASE = dict(pequena=-5.5, grande=-9)      # o que o golpe pago (o fôlego, a Mana, a ação) custa antes de qualquer número
# o peso de cada campo, na pequena e na que paga Mana: por ponto; o dano por 100%; o dado por ponto da média; o fogo e o sangue por golpe inteiro (a fração vezes as rodadas); a corrida do tiro pela primeira casa (é ela que
# põe o arqueiro fora do alcance: medido, 15,3 com uma e 16,5 com duas); a prisão vale mais de longe, em quem ainda vem, do que de perto
PESA = dict(acerto=(1.8, 1.2), dano=(12, 0), dado=(0, 2.5), queima=(6.5, 8.8), sangra=(7, 8.4), cega=(.3, 1), cabeca=(.5, .5), pernas=(.6, .7), recua=(.5, 1.4), anda=(15, 0), prende=(5, 11), tranco=(3.5, 5), defesa=(1, 2))
PESA_VEZES = 5              # a pequena que bate mais de uma vez (as Duas Setas) vale isto a mais, e o que a outra põe conta uma vez por golpe (o fogo e a carga de cada um)
PESA_PONTA = 3              # e a guarda em riste, que golpeia cada um que chega, isto a mais (medido, um contra quatro: com a Correia no Pé, 15,6 pontos em 1.600 lutas pela conta de 9,5)
PESA_TRANCO = (4.5, 1.5, -2)      # e a pequena com o Tranco dentro, isto a mais, e por ponto de carga na cabeça que a outra ponha (medido, 13 pares, 300 a 400 lutas cada um: sem isto a Estocada Longa dava 20 pontos, o Dedo no Nervo
#                             18 e a Cabeçada 21); com a que empurra, que é do martelo e da maça, 2 a menos: a cabeça que essas armas já enchem tira parte dos mesmos turnos
PESA_NUA = (3, 2)           # e a de mãos nuas que enche a cabeça (a Cabeçada), isto a mais, e por ponto de acerto: sem elmo a carga vale em dobro, e o outro fica tonto depressa (medido, 7 pares de 300 a 400 lutas: com 4 de acerto, de 17
#                             a 20 pontos; sem nenhum, 6)
PESA_JOGA = 3               # e o tiro que joga para trás quem ainda vem (o Virote que Joga), isto por casa: é mais um tiro antes de ele chegar (medido: com a Flecha de Brasa, 19 pontos em 660 lutas pela conta de 12)
PESA_FURA = (2, 3, 2)       # e o tiro solto que fura a armadura (a Veia da Pedra numa flecha), isto: o arqueiro o dá em quem ainda vem (medido em 2.400 lutas: com o Tiro Andando, 16,9 pontos pela conta de 11,9; com a Flecha
#                             de Brasa, 16,1 pela de 11,7), e 2 a mais o que também corre; o que pede o pé parado (o Tiro Firme) e o das Duas Setas já pagam a parte deles. E, com o Tranco dentro, a armadura furada vale isto a mais (com a Veia da Pedra, 17,1 em 1.200)
TETO_SO_EM = 5              # a pequena que só pega quem está de um jeito (o Bote de Tocaia) sai menos vezes: cabe isto a mais nela
TETO_AREA = dict(pequena=9, grande=4)      # a que pega os de volta, ou a casa inteira (o Ciclone, a Chuva de Setas, o Arco de Aço): sozinha já mora perto do teto (12 pontos na pequena, 20 na que paga Mana), e o que a outra
#                             põe não passa disto na conta (na pequena, que o golpe mais leve em todos já paga, 9 na conta dão de 0 a 2 na luta)
TETO_PASSOS = [(t / 10, 1, 1) for t in range(10, -1, -1)] + [(0, u / 10, 1) for u in (9, 8, 7, 6, 5)] + [(0, .5, d) for d in (.95, .9, .85, .8)]      # (quanto fica do acerto e do dano a mais; do que a outra põe; do golpe, na pequena)
JA_DIZ = dict(queima='queima', sangra='sangra', pernas='desequilibra', cabeca='tonto', puxa='puxa', afasta='joga', cega='golpeiam? pior', quebra='armadura', recua='recua', anda='recua', defesa='Defesa', prende='prende|prega')      # a palavra com que a frase da técnica que paga Mana já conta o efeito dela (a trança não o diz duas vezes)
MENOR_E_MAIS = ('quebra',)  # neste campo o número menor é o mais forte
UMA_VEZ = ('uma_vez', 'recarga', 'gesto', 'tranca')      # a linha que traz um destes não se trança (a de uma vez por inimigo, o gesto, a que já é trança)
TRAZ = (2, .10)             # a técnica seca (sem efeito nem alcance a mais) só entra na trança se dá ao menos isto de acerto, ou de dano, a mais do que a outra
NAO_TRANCA = ()             # os pares que a medida pôs fora da faixa (EV15), cada um em ordem alfabética das chaves

# os nomes que a trança oferece saem dos nomes das duas; o que não muda com o gênero
TRACO = dict(tranco=('o Trovão', 'que Cala'), prende=('a Raiz', 'que Prende'), pernas=('a Ceifa', 'que Derruba'), cabeca=('o Sino', 'que Atordoa'), queima=('a Brasa', 'que Queima'), sangra=('a Sangria', 'que Sangra'),
             puxa=('o Anzol', 'que Puxa'), afasta=('o Coice', 'que Afasta'), recua=('a Raposa', 'que Foge'), anda=('o Andarilho', 'que Recua'), defesa=('a Couraça', 'que Guarda'), quebra=('a Bigorna', 'que Quebra'),
             cega=('a Névoa', 'que Cega'), planta=('a Garça', 'que Espera'), area=('o Vendaval', 'que Gira'), casa=('o Granizo', 'que Chove'), ponta=('o Espinheiro', 'que Espera'), golpes=('o Enxame', 'que Repete'),
             longe=('a Víbora', 'que Alcança'), certo=('o Falcão', 'que Não Erra'))      # o que mais se vê numa técnica: (o nome, o jeito dele). A trança oferece o nome de uma com o jeito da outra: "a Raposa que Queima"
INVARIAVEL = ('fantasma', 'andando', 'firme', 'ruim')
# O ARTIGO que falta no nome do jogador, deduzido da primeira palavra ("Ventania" é a Ventania, "Coice" é o Coice): pede "a" a que acaba num destes, ou está na lista; o resto pede "o"
NOME_ELA_FIM = ('a', 'ade', 'gem', 'tude', 'idao', 'triz', 'ose')
NOME_ELA_FIM_TIL = ('ção', 'são', 'ã', 'gião')      # (com o til, que a comparação sem acento perderia)
NOME_ELA = tuple("""mao luz cruz voz foz paz noz tez vez raiz perdiz rapidez solidez surdez mudez flor dor cor mulher colher noite morte sorte arte parte neve nave ave trave chave clave serpente corrente semente torrente
    enchente vertente nascente mente gente frente lente fonte ponte haste veste hoste peste fome sede rede parede sebe plebe febre lebre torre arvore foice face esfinge falange pele prole estirpe tarde mare re rale chamine lei grei
    fe mo enxo nau tribo cal moral espiral catedral vestal nuvem ordem desordem legiao uniao reuniao rebeliao paixao razao questao gestao combustao saude fase base frase crise tosse posse elipse iris fenix""".split())      # as que pedem "a" sem o fim o dizer
NOME_ELE = tuple("""fantasma cometa planeta dia mapa clima poeta drama tema lema poema enigma emblema dilema esquema sistema prisma miasma estigma cataclisma trauma aroma magma diadema carisma tapa samba puma gorila pirata monarca patriarca
    profeta delta abade confrade""".split())      # as que acabam como as de "a", e pedem "o"
NOME_VERBO = tuple('quebra mata corta racha fura arranca beija tira saca pega passa para porta espanta papa bate rompe vira troca trava abre fecha tranca risca limpa parte arrasta derruba segura rasga salta caça busca guarda come morde'.split())      # Quebra-Ossos, Fura-Couro: o composto de verbo pede "o"
NOME_CONTA = dict(dois=None, duas='as', tres=None, quatro=None, cinco=None, seis=None, sete=None, oito=None, nove=None, dez=None, cem=None, mil=None)      # o número na frente: o artigo é o da palavra de depois, no plural (os Mil Cortes, as Sete Quedas)
NOME_UM = dict(mares='mar')       # o plural que se confunde (os mares, e não as marés)
NOME_SINGULAR_S = tuple('tenis lapis iris virus oasis atlas deus jesus zeus gas as cais mais mes reves vies arnes pires adeus onus arco-iris'.split())      # acabam em s e são um só
NOME_FRACO = ('de Luta',); NOME_RESTO = dict(Setas='de Setas'); NOME_FEIO = ('a Flecha de Setas', 'o Passo Fundo')      # o resto de nome que nada diz, e as junções que o motor não oferece
NOME_PALAVRAS = 5; NOME_LETRAS = (3, 30)
NOME_LIGA = ('no', 'na', 'nos', 'nas', 'num', 'numa', 'ao', 'aos')      # no meio do nome (o Corte no Escuro), são do nome; depois dele, dizem em quem
NOME_SEM = ('voto', 'riposta')      # `sem voto` e `sem riposta` são ordens: o nome não pode trazê-las
NOME_NAO = ('em', 'casa', 'sempre', 'fecho', 'remate', 'agressiva', 'defensiva', 'bigorna', 'trunfo', 'grupo', 'todos')      # palavras que as ordens da luta já usam
