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
PAR = dict(corte_fundo=('fundo', 'seguido'), rasteira=('fundo', 'seguido'), tranco=('seguido', 'fechado'), varrida=('seguido', 'fechado'), mira_firme=('seguido', 'fechado'), golpe_voto=('cheio', 'poupado'),
           brado=('fundo', 'fechado'), estanca=('fundo', 'seguido'), ferro_brasa=('seguido', 'fechado'), sopro_volta=('fundo', 'fechado'))
NUMERO = {('brado', 'fundo', 'cd'): ('+', 2), ('golpe_voto', 'cheio', 'dano'): ('+', .15), ('golpe_voto', 'poupado', 'mana'): ('-', 1), ('sopro_volta', 'fundo', 'pv'): ('x', 1.5)}      # o número da habilidade que o jeito muda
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
FRASE_DE = {      # as que dizem outra coisa: (a técnica, o jeito) ou (o caso, o jeito)
    ('defesa', 'fundo'): 'dá 2 a mais de Defesa (o teto segue em 8, com a do escudo)', ('defesa', 'seguido'): 'se você chega ao próximo turno sem perder vida, devolve 1 de fôlego',
    ('ponta', 'seguido'): 'se a ponta fere quem chega, devolve 1 de fôlego (uma vez por turno)', ('sem dado', 'cheio'): '+2 no acerto',
    ('brado', 'fundo'): 'o medo que ele põe é mais difícil de aguentar (2 a mais)', ('brado', 'fechado'): 'depois dele, +2 na Defesa até o próximo turno',
    ('golpe_voto', 'cheio'): 'o voto dá 15% a mais de dano', ('estanca', 'fundo'): 'devolve metade a mais de vida', ('estanca', 'seguido'): 'cada vez que ata, devolve 1 de fôlego a quem ata',
    ('ferro_brasa', 'seguido'): 'na luta, devolve 1 de fôlego a quem o passa', ('ferro_brasa', 'fechado'): 'na luta, quem o passa fica com +2 na Defesa até o próximo turno',
    ('sopro_volta', 'fundo'): 'quem se levanta volta com metade a mais de vida', ('sopro_volta', 'fechado'): 'quem dá o sopro e quem se levanta ficam com +2 na Defesa, cada um até o próximo turno dele',
    ('mira_firme', 'seguido'): 'se o tiro mirado fere, devolve 1 de fôlego', ('mira_firme', 'fechado'): 'quem mira fica com +2 na Defesa até o próximo turno',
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
# A PEQUENA QUE PEGA VÁRIOS (o Arco de Aço, o Giro do Malho): o que a outra põe nela se multiplica pelos alvos, e sem isto passava da faixa (medido, um contra quatro, no Perito: de 19 a 24 pontos; a Arte sozinha, 12 a 15)
AREA = ('colados', 'volta', 'linha', 'casa')
AREA_MEIO = ('recua', 'anda', 'defesa')      # o acerto, a corrida e a Defesa que a outra traz valem a metade (para cima)
AREA_PESA = ('queima', 'sangra', 'defesa', 'cega', 'quebra')      # se a outra deixa um destes em cada um, o golpe bate mais leve em todos:
AREA_DANO = .8
JA_DIZ = dict(queima='queima', sangra='sangra', pernas='desequilibra', cabeca='tonto', puxa='puxa', afasta='joga', cega='golpeiam? pior', quebra='armadura', recua='recua', anda='recua', defesa='Defesa')      # a palavra com que a frase da técnica que paga Mana já conta o efeito dela (a trança não o diz duas vezes)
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
NOME_FRACO = ('de Luta',); NOME_FEIO = ('a Flecha de Setas', 'o Passo Fundo')      # o resto de nome que nada diz, e as junções que o motor não oferece
NOME_PALAVRAS = 5; NOME_LETRAS = (3, 30)
NOME_NAO = ('em', 'casa', 'sempre', 'fecho', 'remate', 'agressiva', 'defensiva', 'bigorna', 'trunfo', 'grupo', 'todos')      # palavras que as ordens da luta já usam
