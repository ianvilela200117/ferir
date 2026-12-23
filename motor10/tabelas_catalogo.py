"""tabelas_catalogo.py — O CATÁLOGO QUE SE SENTE (a equipe do Dia 310, a frente CATÁLOGO: o contrato, seção 9). Só números e frases; a regra mora no habilidade.py (a luta, as marcas) e no
catalogo.py (a cena, a fala, a estrada, a bancada).

O PORQUÊ. Quatorze habilidades estavam no catálogo e nenhum script as lia: o jogador aprendia, gastava a vaga e nada mudava ("o Mestre os aplica em cena"). E 83 degraus de grau não mudavam
número nenhum: a pessoa juntava as marcas, subia de Aprendiz a Adepto e batia igual. Aqui estão os números que faltavam: agora cada habilidade tem quem a leia (a prova HB17) e cada grau muda um
número que se vê na tela da subida (a prova HB18).

Entra POR CIMA do tabelas_habilidades.py, por uma linha só no fim dele (`entra`), sem mexer em linha velha:
  NUMEROS   {chave: {campo: (I, Ap, Ad, P, M, GM)}}   o campo que muda ou nasce em HABILIDADES[chave]['g']. Ninguém PERDE número: o grau que existia fica igual ou melhora
  ARTES     o que a Arte muda SÓ no degrau que era mudo (se ele ainda for mudo quando esta linha roda: quem mudou a Arte por outro lado não leva duas vezes)
  FAZ       a frase e o preço das que mudaram (o `habilidade.py ver` e o ensino leem daqui)
  ROMPER    a linha de Arte do Romper a Linha (não é de árvore nenhuma: vale com toda arma de perto)
  DIZ       como cada número se diz na tela da subida ("★ O CORTE DE BRASA SOBE: Aprendiz → Adepto (acerto +1 → +2; o fogo 30% → 35% do dano)")
"""
F, V = False, True

# ---------- OS NÚMEROS (I · Ap · Ad · P · M · GM) ----------
NUMEROS = {
    # ---- AS QUATORZE QUE O MOTOR NÃO LIA (habilidades.md, parte 2) ----
    'faro_trilha': dict(noite=(0, 1, 1, 2, 2, 3)),                      # o rastro (`mais`, que já estava escrito) e, do Aprendiz, o tanto que o escuro tira a menos dele (caca.RASTRO_ESCURO)
    'passo_manso': dict(feio=(0, 1, 1, 2, 2, 3), antes=(F, F, F, F, V, V)),      # a falha por até isso não o entrega (não conseguiu, mas ninguém o viu); do Mestre, o encontro em que ninguém esperava ninguém é dele
    'traco_fiel': dict(dur=(5, 3, 3, 1, 1, 0)),                         # a durabilidade que a gravação que falha tira da peça (encanto: 5 em todos)
    'medida_certa': dict(erra=(1, 2, 2, 3, 4, 4), pocoes=(0, 0, 1, 1, 1, 2)),    # a leva que falha por até isso sai da categoria certa; a dose a mais de quem passa por 6 (do GM, uma sempre)
    'marcha_longa': dict(cansaco=(1, 1, 1, 2, 2, 2), quantos=(0, 1, 2, 3, 5, 99)),      # o cansaço que ela tira por dia de estrada, e em quantos dos que vão com ele também
    'picada': dict(mata=(4, 4, 3, 3, 3, 2), ida=(F, F, V, V, V, V), cansa=(2, 1, 1, 1, 1, 1), dias=(0, 0, 0, 7, 14, 28)),
    # (a adaptação: os ermos do mundo ficam a 1 ou 2 blocos, e a tabela do relatório, "o ermo a 4 blocos ou mais", nunca se sentiria.) A ESTRADA de tantos blocos ou mais (`mata`) leva 1 a menos; o ERMO a 2
    # blocos fica a 1 na volta (e do Adepto na `ida` também); abrir a picada cansa (`cansa`) e pede arma de corte; a que se abriu fica aberta tantos `dias` (por ela, sem corte e sem cansaço)
    'ler_peca': dict(mira=(7, 7, 7, 6, 6, 5)),                          # mirar a fresta de quem ele lê pede isto a mais, e não 8 (tabelas.MIRA_ACERTO)
    'avaliador': dict(mais=(0, 1, 1, 2, 2, 3), ve=('os três jeitos', 'o que ofende', 'o preço mais baixo', 'o querer da semana', 'o que mais pesa na memória', 'o que o faria dizer sim')),
    'penhor': dict(segura=(6, 7, 7, 8, 8, 8)),                          # o "não" por menos disso vira "ganha com um preço"
    'risco_talho': dict(mes=(1, 1, 1, 1, 1, 3)),                        # quantas vezes por mês cada talho do livro abre uma obra
    'eco_golpe': dict(chance=(.08, .10, .12, .15, .18, .22)),           # a chance, por luta, de colher a técnica que o feriu (ferido duas vezes por ela, o dobro)
    # ---- OS DEGRAUS MUDOS (4.3): as de luta ----
    'roda': dict(fecho=(F, F, V, V, V, V), abrir=(F, F, F, V, V, V), entra=(0, 0, 0, 0, 1, 2), guarda=(F, F, F, F, F, V)),      # (já valiam: estavam só no código, RODA_ENTRA e companhia; agora a tela da subida os diz)
    'tranco': dict(sem_calejo=(F, F, F, F, V, V)),                      # (já valia)
    'bigorna': dict(firme=(F, F, V, V, V, V)),                          # (já valia)
    'teima': dict(morte=(0, 1, 1, 2, 2, 3)),                            # caído, ele teima com a morte: isto a mais no dado dela. (Medido e recusado: acender mais cedo, a 60 ou 75% do PV, ou devolver fôlego ao acender, dava +1 a +3 pontos à Bigorna-Viva Plena, que está no teto da CL1)
    'varrida': dict(acerto=(0, 1, 1, 2, 2, 2)),                         # o acerto a mais do segundo golpe
    'manter': dict(dano=(0, .10, .10, .10, .15, .20)),                  # o dano a mais do golpe livre em quem entra (TÉCNICA)
    'mira_firme': dict(cobre=(0, 0, 2, 2, 4, 4)),                       # quanto a cobertura e quem está no caminho pesam a menos no tiro mirado
    'estanca': dict(cura=(.04, .05, .05, .06, .06, .07)),               # a parte do PV que a atadura devolve, antes da pilha (era 4% em todos)
    'ferro_brasa': dict(cansa=(1, 0, 0, 0, 0, 0), leve=(1, 1, 1, .5, .5, .5)),      # o cansaço de quem o leva; os dias de repouso com que a ferida leve sara
    'sopro_volta': dict(pv=(.05, .07, .10, .12, .15, .20)),
    'vigilia': dict(casas=(1, 1, 1, 2, 2, 3), defesa=(0, 1, 1, 1, 2, 2)),      # a quantas casas ela alcança quem cai; a Defesa de quem vela, até o próximo turno dele
    'corrente': dict(fica=(0, 0, 1, 1, 1, 2)),                          # quantos pontos ficam quando ela quebra
    'mao_rito': dict(devolve=(.50, .60, .60, .75, .75, 1.0), cedo=(0, 0, 1, 1, 2, 2)),      # a parte da Mana que volta do feitiço longo que se perde; quantos longos por luta saem uma rodada mais cedo
    'mana_curta': dict(vezes=(1, 2, 3, 4, 4, 5)),                       # quantos feitiços da luta custam menos (era só o primeiro)
    # ---- as de cura, de fala, de trabalho e de cópia ----
    'esquenta': dict(cansa_a_cada=(2, 3, 3, 4, 4, 5)),                  # +1 de cansaço a cada tantos tratados (era 2 em todos)
    'trato': dict(leve=(F, V, V, V, V, V)),                             # o bloco de tratar não cansa quem trata
    'fio_conversa': dict(mais=(0, 1, 1, 2, 2, 3)),                      # com pelo menos um fio na mão, isto a mais no pedido
    'lingua': dict(mais=(2, 3, 4, 4, 5, 6)),
    'palavra_firme': dict(segura=(0, 0, 3, 3, 5, 5), nao_ofende=(F, F, V, V, V, V)),                   # no jeito duro, quem falha por menos disso não ofende (era só do Mestre, por menos de 5)
    'ameaca_surda': dict(dias=(1, 1, 2, 2, 3, 3)),                      # por quantos dias o ameaçado não age contra ele (era o dia)
    'malho_quente': dict(cansa_a_cada=(2, 3, 3, 3, 4, 4)),              # +1 de cansaço a cada tantos de calor (era 2 em todos)
    'paciencia': dict(folga=(0, 1, 1, 2, 2, 3)),                        # o cansaço que o corpo solta quando a obra feita sem pressa se fecha
    'tempera_certa': dict(salva=(0, .25, .50, .50, .50, .50)),          # a parte da matéria que volta, se a obra que a leva se perde (o prumo, que o contrato pedia, passava do teto de feitio dela no Grão-Mestre)
    'brio': dict(prumo=(1, 1, 2, 2, 3, 4), alivio=(0, 1, 1, 2, 2, 2)),  # o cansaço a menos de cada bloco pesado feito com ele olhando
    'reparo': dict(bloco=(6, 7, 8, 9, 10, 11)),
    'olho_luta': dict(estalo=(.01, .02, .03, .04, .05, .06)),           # de 1 em 1: o dado de cem lê por cento inteiro
}

# AS ARTES: só o degrau que era mudo ({chave: {grau: {campo: o valor}}}; `+x` soma ao que lá está, em todos os graus dali para cima se o campo é o acerto)
ARTES = {
    'corte_brasa': {1: dict(queima=(.32, 3))}, 'passo_fantasma': {1: dict(dano=('+', .03))}, 'danca_laminas': {2: dict(dado='2d3')}, 'estocada_longa': {5: dict(acerto=('+', 1))},
    'lanca_luz': {2: dict(acerto=('++', 1))}, 'guarda_ponta': {1: dict(dano=('+', .05))}, 'muro_pontas': {1: dict(acerto=('+', 1)), 3: dict(acerto=('+', 1))},
    'giro_malho': {1: dict(dano=('+', .02))}, 'empurrao': {1: dict(dano=('+', .03))}, 'chuva_setas': {1: dict(dado='2d2')},
}

NAO_DESCE = (('guarda_ponta', 2, 'dano'), ('flecha_prende', 2, 'acerto'))      # (o conferente) o degrau que ganhava uma coisa e perdia outra que o de baixo já dava: fica com a do de baixo

# O ROMPER A LINHA: vira linha de Arte (um executor só, habilidade.arte_faz). O nome, o campo (mover), as origens e a vaga são os de sempre
TAMBEM = {'tranco': ('lança', 'alabarda')}      # as armas que a habilidade ganha além das dela (o nó da Haste vendia o Tranco, e ele não valia com a haste: o cabo também bate no queixo)
CHEGA = {'encomenda_rei': 14}              # a única que chega sozinha na virada, de tantos em tantos dias (unica_gente._v_rei): a mesa conta o dia
PERTO = ('adaga', 'espada', 'machado', 'montante', 'lança', 'alabarda', 'maça', 'martelo', 'malho', 'cajado', 'punho')
ROMPER = dict(nome='o Romper a Linha', arvore=None, ramo=None, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, armas=PERTO, cena='dois contra o homem da frente e o arqueiro atrás dele', degrau=None,
              g=dict(usos=(1, 1, 2, 2, 3, 3), acerto=(1, 1, 2, 2, 3, 4), dano=(.90, .95, .95, 1.0, 1.05, 1.10), passa=(V,) * 6),
              faz='golpeia e PASSA para o outro lado do inimigo: o seu próximo golpe nele entra pelas costas (+3), e quem ele guardava fica ao seu alcance; não passa por quem é maior, nem no corredor de uma casa')
ROMPER_CUSTO = '1 de fôlego (além do da arma), 1 ação e o golpe livre de quem ele atravessa; os usos por luta'
COSTAS = 3                  # o próximo golpe de quem rompeu, naquele inimigo (o mesmo +3 do flanco: tabelas.FLANCO)
RISCO_CD = (28, 6)          # o Risco do Talho: 28 + 6 por categoria
RISCO_TENTATIVAS = 3
RISCO_APRENDE = 3           # a tentativa que falha ensina: isto a mais na próxima com a mesma peça
RISCO_EMPRESTA = 0          # a opinião de que o dono precisa para emprestar a peça ao estudo (quem não gosta de você não a larga)
RISCO_DE = 2                # da peça Rara (2) para cima
RISCO_BLOCOS = 3            # o estudo da peça: um dia de bancada (tantos blocos leves) por categoria; a Inteligência o encurta, como encurta o livro
RISCO_ATRIBUTO = 'Percepção'      # o olho que lê o corte: os dados e o bônus que somam com a mão de forja
MES = 28                    # o mês do mundo (a conta do talho)
CORTA = ('espada', 'machado', 'montante', 'alabarda', 'adaga')      # o que abre o mato: a peça de corte (e a faca) que quem tem a Picada leva
COMPRIDO = dict(estrada=4, ermo=2)      # a dureza do caminho (a marca da Picada e da Marcha Longa, que não têm dado): o perigo dele (1 a 3), +1 no escuro, +1 se tem tantos blocos
PERIGO_MASMORRA = 2         # o caminho da masmorra (ela não tem perigo escrito)
BENZE_BLOCOS = 1            # o Benzimento gasta um bloco leve
PRACA_FALHA = -1            # a Voz da Praça que falha com um falha na frente de todos: −1 na memória de quem ouviu
JUSTO = dict(pequeno=1, medio=4, grande=16, absurdo=64)      # (o Olho de Avaliador) o "sim com um preço" em prata: tantos blocos do salário de um oficial (tabelas_mundo.SALARIO, 6 o bloco), antes da opinião
JUSTO_OPINIAO = .05         # cada ponto da opinião dele sobre você tira (ou põe) isto do preço
OFERTA_CARGA = 12           # e a oferta passa à matéria de cima quando a de baixo pediria mais unidades que isto
OFERTA_VALE = 2             # o que o faria dizer sim sem dado: a matéria que ele quer esta semana, no valor de tantas vezes o preço acima (e nada compra o pedido absurdo)
PALAVRA_SEMANA = 7          # a palavra cumprida outra vez à mesma pessoa antes disto não soma na memória dela (e no mês, vale 1)
PENHOR_ATE = 56             # a promessa empenhada vence em, no máximo, tantos dias
QUERER_DIZ = {              # o querer da semana de cada um (tabelas_regiao.QUERER): o que a mesa lê, e a matéria que o compra
    'forja': ('metal, para a peça que vai forjar para a loja', 'metal:0'), 'pede_materia': ('metal: a loja tem pouco', 'metal:0'), 'curte': ('couro, para a armadura que vai curtir', 'couro:0'),
    'caca': ('bicho no ermo daqui de perto', 'osso:0'), 'recompensa': ('quem mate o bicho que ronda o ermo', 'osso:0'), 'tira': ('vender o que tirou da terra', 'madeira:0'), 'lucra': ('fechar os negócios da semana', 'couro:0'),
    'escolta': ('quem guarde a carga na estrada', 'metal:0'), 'serve': ('a taverna cheia e a despensa também', 'comida'), 'patrulha': ('a estrada limpa de salteador', 'remédio'), 'contra_frente': ('quem barre o mal que anda por aqui', 'remédio'),
    'imposto': ('o imposto do lugar em dia', 'metal:0'), 'limpar': ('quem desça à masmorra', 'remédio'), 'colhe': ('erva do ermo', 'erva:0'), 'estuda': ('uma semana de sossego para estudar', 'erva:0'),
    'furta': ('a bolsa de alguém daqui', 'peçonha:0'), 'conta': ('quem ouça uma história', 'comida'), 'treina': ('treinar o ofício da casa', 'madeira:0'), 'corte': ('ser visto na corte', 'couro:0'),
}
BEM = 6                     # quem passa por 6 ou mais (o "bem" da fala; a dose a mais da Medida Certa)

# ---------- AS FRASES (o que cada uma faz, com os números de agora) ----------
FAZ = {
    'faro_trilha': dict(faz='soma no rastro da caça e no do sangue (+1 a +4); do Aprendiz, o escuro tira menos'),
    'passo_manso': dict(faz='soma no andar escondido e no escutar; do Aprendiz, quem falha por pouco (1 a 3) não consegue, mas também não se entrega; do Mestre, o encontro em que ninguém esperava ninguém é dele: eles perdem o primeiro turno'),
    'traco_fiel': dict(faz='a gravação que erra por pouco (1 a 4) sai inteira, e a que se perde estraga menos a peça'),
    'medida_certa': dict(faz='a leva que falha por pouco (1 a 4) sai da categoria certa; do Adepto, a leva de poção que passa por 6 rende uma dose a mais (no Grão-Mestre, uma sempre e duas por 6); só até a poção Rara, nunca no elixir'),
    'marcha_longa': dict(custo='—', faz='o dia de caminho a pé (a estrada, a ida e a volta do ermo) cansa 1 a menos (do Perito, 2) a você e, do Aprendiz em diante, a quem anda com você'),
    'picada': dict(custo='arma de corte na mão, e o cansaço de abrir o mato', faz='corta caminho: a estrada comprida leva 1 bloco a menos, e o ermo a 2 blocos fica a 1 na volta (do Adepto, na ida também); do Perito, a picada fica aberta por dias'),
    'ler_peca': dict(faz='lê o que o inimigo veste e empunha, à vista: a categoria, quanto resta, os efeitos, os cheios e o sinete, a maldição e o encanto, o poder de lenda; e mirar a fresta dele custa menos'),
    'avaliador': dict(faz='antes do dado, a mesa mostra o que ele lê do outro (os três jeitos, o que ofende, o preço mais baixo, o querer da semana, a memória, o sim sem dado); do Aprendiz, soma no regateio'),
    'voz_praca': dict(custo='1 vez por dia; quem falha com um falha na frente de todos (−1 com quem ouviu)', faz='um teste só vale para todos os que ouvem, cada um com o número dele; e a notícia do que se disse anda uma estrada a mais'),
    'penhor': dict(custo='a promessa empenhada: cumprir no prazo, ou ele lembra (−4 a −6)', faz='empenha uma promessa com prazo: o "não" por pouco vira "ganha com um preço"; cumprida, a memória dele sobe'),
    'benzimento': dict(custo='1 vez por dia, 1 bloco leve', faz='até o amanhecer, coragem e Firmeza contra maldição em quem se benze (+1 a +4, em 1, 2, 3, 4, 6 ou todos os da casa)'),
    'risco_talho': dict(faz='estuda uma peça Rara ou melhor: 2d20 + mão de forja + o grau contra 28 + 6 por categoria; passou, o efeito de regra dela entra no livro de talhos (três tentativas por peça; a que falha dá +3 na seguinte); o livro abre a obra já com aquele efeito, uma vez por mês por talho'),
    'eco_golpe': dict(faz='o corpo aprende com o golpe que levou: uma chance por luta, em segredo, de colher a técnica que o feriu (o dobro se ela o feriu duas vezes); no máximo 3 aprendidas assim'),
    # as que já se liam, com o número novo
    'teima': dict(faz='abaixo de metade do PV, acerto a mais; e, do Aprendiz em diante, caído, teima com a morte (mais no dado dela)'),
    'varrida': dict(faz='o golpe que acerta pega também um outro inimigo colado, com metade do dano e, do Aprendiz, acerto a mais (no Grão-Mestre, o dano inteiro)'),
    'manter': dict(faz='o golpe livre em quem entra no seu alcance, com acerto a mais e, do Aprendiz, mais dano; do Perito, se fere, ele não entra'),
    'mira_firme': dict(faz='1 ação mirando: o próximo tiro tem acerto a mais; do Adepto, a cobertura e quem está no caminho pesam menos nele; do Perito, mirar a fresta pede −5, não −8'),
    'estanca': dict(faz='atar corta filetes e cura 4% do PV máximo (5% do Aprendiz, 6% do Perito, 7% no Grão-Mestre), +3% por ponto da pilha (cada atadura seguida na luta; no teto do dia); do Mestre, firma o caído; no Grão-Mestre, o caído levanta com 10% do PV, uma vez por luta'),
    'ferro_brasa': dict(custo='dói: +1 de cansaço (só no Iniciante); na luta, perde 1 ação (do Mestre, não)', faz='o ferro quente estanca todos os filetes (1 ação na luta, do Adepto; 1 bloco fora, `habilidade.py ferro PACIENTE`: a ferida leve sara com 1 dia de repouso, do Perito com meio; no Grão-Mestre, a grave com 3)'),
    'vigilia': dict(faz='um aliado a 1 casa cai (do Perito, a 2; no Grão-Mestre, a 3): você gasta a reação e o firma (I·Ap só se não golpeou na rodada) e, do Aprendiz, fica com mais Defesa até o seu próximo turno'),
    'corrente': dict(custo='golpear, andar ou ser atordoado a quebra (do Adepto, fica 1 ponto; no Grão-Mestre, 2)'),
    'mao_rito': dict(faz='o feitiço longo que se perde devolve parte da Mana (metade no Iniciante, inteira no Grão-Mestre); do Adepto, o longo sai uma rodada mais cedo, uma vez por luta (do Mestre, duas)'),
    'mana_curta': dict(faz='os primeiros feitiços de cada luta custam menos Mana (1 feitiço no Iniciante, 5 no Grão-Mestre)'),
    'esquenta': dict(custo='+1 de cansaço a cada 2 tratados (3 do Aprendiz, 4 do Perito, 5 no Grão-Mestre)'),
    'trato': dict(faz='o tratar soma repouso e, do Aprendiz, não cansa quem trata; do Perito, trata 2 por bloco (`tratar PACIENTE e=OUTRO`); do Mestre, a ferida grave pede só a mão de Treinado'),
    'fio_conversa': dict(faz='cada pedido ganho no mesmo lugar no dia dá +2 no próximo (e, do Aprendiz, +1 a +3 com um fio na mão); com 3 fios, o pedido sobe um degrau sem subir a CD; falhou, o fio rompe e quem ouviu lembra (−1)'),
    'palavra_firme': dict(faz='o jeito duro fica mais barato (a CD do duro sobe menos); do Adepto, o duro que falha por menos de 3 não ofende (do Mestre, por menos de 5)'),
    'ameaca_surda': dict(faz='soma na ameaça (o duro com Força); passou, por 1 a 3 dias ele não pede nada a você, não cobra e não arma nada contra você'),
    'malho_quente': dict(custo='+1 de cansaço a cada 2 de calor (3 do Aprendiz, 4 do Mestre)'),
    'paciencia': dict(faz='um dia sem pressa: −1 de cansaço por bloco pesado e, do Aprendiz, a obra que fecha descansa o corpo; do Adepto, prumo nas obras do dia; do Mestre, vale sempre'),
    'tempera_certa': dict(faz='uma obra do dia nasce com efeitos de número cheios (I, Ap e Ad só no teto) e, do Aprendiz, se ela se perder no fogo, parte da matéria volta; vale o maior com a têmpera da ferramenta'),
    'brio': dict(faz='com um rival ou um mestre de forja com nome olhando, prumo a mais e, do Aprendiz, menos cansaço por bloco'),
}

# ---------- COMO O NÚMERO SE DIZ (a tela da subida) ----------
# campo: (a palavra, o modo). Modos: '+' com sinal · 'n' o número · '%' por cento · 'abre' (o que o grau passa a ter) · 'par' ((fração, rodadas)) · 'dados' ((quantos, lados)) · 'd' (o dado de N) · 'txt'
DIZ = dict(
    batidas=('teto de batidas', 'n'), fecho=('o FECHO', 'abre'), abrir=('o ABRIR (a batida que acerta tira 2 da Defesa dele)', 'abre'), entra=('entra com batidas', 'n'), guarda=('o golpe que o fere não tira batida', 'abre'),
    pontos=('teto de pontos', 'n'), usos=('usos por luta', 'n'), dados=('os trunfos da luta', 'dados'), acerto=('acerto', '+'), sem_calejo=('o turno que ele tira não deixa o outro mais firme', 'abre'),
    filete=('o corte', 'par'), carga=('carga de pernas', 'n'), margem=('devolve quem erra por até', 'n'), prot=('a armadura melhor protege só', '%'), defesa=('Defesa', '+'), firme=('a perna ferida não derruba', 'abre'),
    cd=('a coragem deles contra', 'n'), desde=('acende abaixo de', 'pv'), inteiro=('o segundo golpe com o dano inteiro', 'abre'), dano=('dano', '%+'), segura=('quem leva o golpe não entra', 'abre'),
    cobre=('a cobertura pesa menos', 'n'), fresta=('mirar a fresta pede −5, e não −8', 'abre'), dobro=('o dobro contra o maldito', 'abre'), mana=('Mana', 'n'), dado=('o dado a mais', 'd'), turnos=('turnos', 'n'), custo=('o preço em vida', 'd'),
    filetes=('filetes que corta', 'n'), pilha=('teto da pilha', 'n'), firma=('firma quem caiu', 'abre'), levanta=('levanta quem caiu, uma vez por luta', 'abre'), cura=('a atadura devolve', '%'),
    dias=('dias', 'n'), dois=('trata dois no mesmo bloco', 'abre'), grave_treinado=('a ferida grave com a mão de Treinado', 'abre'), leve=('o bloco de tratar não cansa', 'abre'), luta=('vale na luta', 'abre'),
    sem_acao=('o ferido não perde a ação', 'abre'), grave=('fecha a ferida grave', 'abre'), cansa=('cansaço', 'n'), pv=('levanta com', '%pv'), qualquer=('vale também se você já golpeou', 'abre'), casas=('casas', 'n'),
    mais=('no teste', '+'), pessoas=('pessoas', 'n'), fios=('fios', 'n'), prateleira=('regateia a prateleira', 'abre'), duro=('o jeito duro sobe a conta em', 'n'), nao_ofende=('', 'cala'), ouvem=('quantos ouvem', 'n'),
    ve=('lê também', 'txt'), le=('lê também', 'txt'), cumprida=('cumprida, ele lembra', '+'), quebrada=('quebrada', '+'), calor=('teto de calor', 'n'), cansa_a_cada=('+1 de cansaço só a cada', 'n'), prumo=('prumo', 'n'),
    passiva=('vale todo dia, sem acender', 'abre'), folga=('a obra que fecha descansa', 'n'), cheios=('efeitos cheios', 'n'), so_teto=('só no teto da obra', 'fecha'), alivio=('cansaço a menos por bloco', 'n'), salva=('a matéria que a obra perdida devolve', '%'), bloco=('durabilidade por bloco', 'n'),
    blocos=('blocos a menos', 'n'), teste=('no teste', '+'), mira=('mirar a fresta de quem ele lê pede', 'n'), noite=('o escuro tira menos', 'n'), erra=('a que falha por até isto se salva', 'n'), dur=('a que se perde gasta a peça em', 'n'),
    pocoes=('doses a mais', 'n'), chance=('a chance', '%'), estalo=('o estalo', '%+'), mes=('vezes por mês, cada talho', 'n'), todo=('vale em todo recuo da luta', 'abre'), livre=('o golpe em quem recua', '+'), sai=('sai da luta a quantas casas', 'n'),
    mata=('corta a estrada de tantos blocos', 'n'), ida=('o ermo encurta na ida também', 'abre'), feio=('a falha por até isto não o entrega', 'n'), antes=('quando ninguém viu primeiro, a vez é dele', 'abre'), cansaco=('cansaço a menos por dia', 'n'),
    quantos=('e em quantos dos que vão com ele', 'n'), devolve=('a Mana que volta do feitiço perdido', '%'), cedo=('feitiços longos que saem mais cedo, por luta', 'n'), menos=('Mana a menos', 'n'), vezes=('feitiços por luta', 'n'), fica=('pontos que ficam quando quebra', 'n'),
    # as Artes
    queima=('o fogo', 'par'), sangra=('o sangue', 'par'), recua=('casas que recua', 'n'), golpes=('golpes', 'n'), alvos=('alvos', 'n'), pernas=('carga de pernas', 'n'), cabeca=('carga de cabeça', 'n'), puxa=('casas que puxa', 'n'),
    afasta=('casas que afasta', 'n'), anda=('casas que anda', 'n'), ponta=('', 'cala'), derruba=('derruba', 'abre'), tonteia=('ações que tira', 'n'), turno=('tira o turno inteiro', 'abre'), prende=('turnos preso', 'n'), planta=('', 'cala'), passa=('', 'cala'),
)
DE_CADA = {                 # o mesmo campo, com outra palavra nesta habilidade
    ('vigilia', 'casas'): ('alcança quem cai a quantas casas', 'n'), ('pe_lebre', 'casas'): ('casas no recuo', 'n'), ('vigilia', 'defesa'): ('Defesa de quem vela', '+'), ('trato', 'dias'): ('dias de repouso', '+'),
    ('ameaca_surda', 'dias'): ('dias em que ele não age contra você', 'n'), ('picada', 'dias'): ('dias em que ela fica aberta', 'n'), ('picada', 'cansa'): ('cansaço de abrir', 'n'), ('ferro_brasa', 'leve'): ('a ferida leve sara em dias', 'n'),
    ('ferro_brasa', 'cansa'): ('cansaço em quem o leva', 'n'), ('palavra_firme', 'segura'): ('no duro, não ofende quem falha por menos de', 'n'), ('penhor', 'segura'): ('o "não" que ela salva: por menos de', 'n'), ('manter', 'dano'): ('dano do golpe livre', '%+'),
    ('golpe_voto', 'dano'): ('dano', '%+'), ('fio_conversa', 'mais'): ('com um fio na mão', '+'), ('lingua', 'mais'): ('no regateio', '+'), ('avaliador', 'mais'): ('no regateio', '+'), ('ameaca_surda', 'mais'): ('na ameaça', '+'),
    ('benzimento', 'mais'): ('na coragem e na Firmeza contra maldição', '+'), ('faro_trilha', 'mais'): ('no rastro', '+'), ('passo_manso', 'mais'): ('no andar escondido e no escutar', '+'), ('risco_talho', 'mais'): ('no estudo da peça', '+'),
    ('teima', 'acerto'): ('acerto', '+'), ('teima', 'morte'): ('caído, no dado da morte', '+'), ('varrida', 'acerto'): ('acerto do segundo golpe', '+'), ('mira_firme', 'acerto'): ('acerto do tiro mirado', '+'), ('colher_jeito', 'chance'): ('a chance da cópia', '%+'),
    ('romper_linha', 'dano'): ('o golpe', '%'), ('corrente', 'pilha'): ('teto da Corrente', 'n'), ('ajuste_fino', 'teste'): ('no teste do ajuste', '+'), ('rito_veia', 'custo'): ('o preço em vida', 'd'),
}


def _pc(v): return f"{round(100 * v)}%"


def _val(modo, v):
    if isinstance(v, bool): return 'sim' if v else 'não'
    if modo == 'par': return f"{_pc(v[0])} do dano por {v[1]}"
    if modo == 'dados': return f"{v[0]}d{v[1]}"
    if modo == 'd': return f"1d{v}" if isinstance(v, int) else str(v)
    if modo in ('%', '%pv', 'pv'): return _pc(v) + (' do PV' if modo != '%' else '')
    if modo == '%+': return (f"+{round(100 * v)}%" if v >= 0 else f"−{round(-100 * v)}%")
    if isinstance(v, int) and v >= 99: return 'todos'
    if modo == '+': return (f"{v:+g}").replace('-', '−').replace('.', ',')
    if isinstance(v, float): return f"{v:g}".replace('.', ',')
    return str(v)


def _campo(k, c): return DE_CADA.get((k, c)) or DIZ.get(c) or (c, 'n')


def rotulo(k, c):
    """o nome do número na mesa (o `habilidade.py ver CHAVE`), ou '' se ele não se mostra"""
    nome, modo = _campo(k, c); return '' if modo == 'cala' else nome


def valor(k, c, v):
    """o número de um grau como a mesa o diz ('' se o de sempre serve)"""
    modo = _campo(k, c)[1]
    return 'sim' if v is True else 'não' if v is False else v if modo == 'txt' else _val(modo, v)


def diz(h, k, g0, g1):
    """O GRAU QUE SE VÊ (4.3): o que muda em número do grau g0 para o g1 na habilidade k (h: a linha dela no catálogo), numa frase curta: "acerto +1 → +2; o fogo 30% do dano por 3 → 35% do dano por 3".
    '' se nada muda (a prova HB18 não deixa)"""
    out = []; arte = bool(h.get('arte'))
    for c, v in h['g'].items():
        a, b = v[g0], v[g1]
        if a == b: continue
        nome, modo = _campo(k, c)
        if arte and c == 'dano': nome, modo = 'o golpe', '%'
        if arte and c == 'dado': nome, modo = 'o dado', 'n'
        if modo == 'cala': continue
        if modo == 'abre': out.append(f"abre: {nome}" if b else f"perde: {nome}"); continue
        if modo == 'fecha': out.append(f"não é mais {nome}" if not b else nome); continue
        if modo == 'txt': out.append(f"{nome}: {b[2:] if str(b).startswith('e ') else b}"); continue
        out.append(f"{nome} {_val(modo, a)} → {_val(modo, b)}")
    return '; '.join(out)


# ---------- A ENTRADA NAS TABELAS ----------
def _muda_arte(g, gr, muda):
    """o degrau mudo de uma Arte (gr) ganha o número dele, sem tocar os outros ('+', x: soma x neste grau; '++', x: neste e em todos os de cima)"""
    for c, v in muda.items():
        t = list(g[c])
        if isinstance(v, tuple) and v and v[0] in ('+', '++'):
            for i in range(gr, 6 if v[0] == '++' else gr + 1): t[i] = round(t[i] + v[1], 4)
        else: t[gr] = v
        g[c] = tuple(t)


def mudo(g, gr): return all(v[gr] == v[gr - 1] for v in g.values())


def entra(H):
    """por cima das tabelas do tabelas_habilidades (H: o globals() dele), na última linha do módulo: os números, as Artes, o Romper e as frases. Uma vez por processo (a segunda não soma nada)"""
    if H.get('_CATALOGO'): return
    H['_CATALOGO'] = True; hab, artes = H['HABILIDADES'], H['ARTES']
    for k, campos in NUMEROS.items(): hab[k]['g'].update(campos)
    for k, graus in ARTES.items():
        for gr, muda in graus.items():
            if mudo(artes[k]['g'], gr): _muda_arte(artes[k]['g'], gr, muda)
    for k, gr, c in NAO_DESCE: t = list(artes[k]['g'][c]); t[gr] = max(t[gr], t[gr - 1]); artes[k]['g'][c] = tuple(t)
    artes['romper_linha'] = r = dict(ROMPER, g=dict(ROMPER['g'])); H['ARTE_ARMAS'].setdefault(None, ())
    hab['romper_linha'].update(tipo='arte', custo=ROMPER_CUSTO, armas=PERTO, ordem='romper', g=r['g'], medido=MEDIDO_ROMPER, mede='m', cena=r['cena'], arte=True, porte='pequena', faz=r['faz'], origens=('E', 'Li', 'Me'))
    H['ARTE_MEDIDO']['romper_linha'] = MEDIDO_ROMPER
    for nome in ('romper', 'romper a linha', 'romper linha'): H['APELIDOS'].setdefault(nome, 'romper_linha')
    for k, armas in TAMBEM.items(): hab[k]['armas'] = tuple(dict.fromkeys(tuple(hab[k]['armas'] or ()) + armas))
    for k, h in artes.items():                              # o remate, para as Artes que outra frente ponha: a que ainda tem degrau mudo ganha ali um tanto no dano (ou no acerto), até o fim
        if h.get('gesto') or k == 'romper_linha': continue
        for gr in range(1, 6):
            if mudo(h['g'], gr): _muda_arte(h['g'], gr, dict(dano=('+', .02)) if 'dano' in h['g'] else dict(acerto=('++', 1)) if 'acerto' in h['g'] else dict(usos=('++', 1)))
    for k, x in FAZ.items(): hab[k].update(x)


MEDIDO_ROMPER = (3.7, 3.7, 4.0, 3.9, 4.4, 5.2)      # a medida do Romper na cena dele (1.500 lutas por grau, ±1,6): python3 provas_catalogo.py mede=romper 1500
