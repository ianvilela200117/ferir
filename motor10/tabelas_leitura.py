"""tabelas_leitura.py — MOTOR 10, A EQUIPE: A LEITURA DA LUTA. Todos os números e todas as frases do leitura.py (a regra mora lá).

  1. O QUE ELES VÃO FAZER: até onde se lê o inimigo, e como se diz cada ato
  2. A CONTA NA ORDEM: quantos ensaios, o arredondado, o que é pesar diferente
  3. SEMPRE PODE: quando cada ordem de sempre aparece
  4. A TELA do celular
  5. A ABERTA: a luta para também na hora boa
  6. FUGIR, e o morto que não larga a porta
Esta página não importa nada.
"""

# ---------- 1. o que eles vão fazer ----------
LE_CASAS = 4                # daqui para longe só lê quem tem bom olho
LE_PERCEPCAO = 60           # este é o bom olho
LE_ESCURO = 1               # no escuro (de quem não vê nele) e na névoa do feitiço, só quem está colado (na neblina do céu, mais rala, as quatro de sempre)
LE_ENSAIOS = 24             # quantas vezes se ensaia o turno que vem deles: diz-se o mais votado
LE_CERTO = 0.7              # em quem: só se diz o nome se é o mesmo em tantas das vezes; senão, "em um de vocês"
LE_LINHAS = 5               # quantas coisas diferentes a linha diz: o resto vira "e mais N"
# o ato que pesa no turno dele: (um só, mais de um). {a}: em quem · {q}: o quê
ATOS = {
    'bate': ('bate em {a}', 'batem em {a}'), 'vem_bate': ('vem e bate em {a}', 'vêm e batem em {a}'), 'levanta_bate': ('se levanta e bate em {a}', 'se levantam e batem em {a}'),
    'atira': ('atira em {a}', 'atiram em {a}'), 'recua_atira': ('recua e atira em {a}', 'recuam e atiram em {a}'), 'vem_atira': ('chega mais perto e atira em {a}', 'chegam mais perto e atiram em {a}'),
    'vem': ('vem vindo', 'vêm vindo'), 'vem_se': ('vem, e bate se alcançar', 'vêm, e batem se alcançarem'), 'recua': ('recua', 'recuam'), 'folego': ('toma fôlego', 'tomam fôlego'), 'levanta': ('só se levanta', 'só se levantam'), 'pega': ('apanha a arma', 'apanham a arma'),
    'recarrega': ('recarrega', 'recarregam'), 'espera': ('espera', 'esperam'), 'sopro': ('SOPRA', 'SOPRAM'), 'lanca': ('lança {q} em {a}', 'lançam {q} em {a}'), 'lanca_so': ('lança {q}', 'lançam {q}'),
    'comeca': ('começa a puxar {q}', 'começam a puxar {q}'), 'solta': ('solta {q} em {a}', 'soltam {q} em {a}'), 'solta_so': ('solta {q}', 'soltam {q}'), 'faz': ('faz {q} em {a}', 'fazem {q} em {a}'), 'faz_so': ('faz {q}', 'fazem {q}'),
    'bebe': ('bebe', 'bebem'), 'cuida': ('cuida das feridas', 'cuidam das feridas'), 'anima': ('chama os seus', 'chamam os seus'), 'perde': ('perde o turno', 'perdem o turno'), 'surpreso': ('não esperava: não age na primeira rodada', 'não esperavam: não agem na primeira rodada'),
    'longe': ('está longe demais para se ler', 'estão longe demais para se ler'), 'escuro': ('não se deixa ler no escuro', 'não se deixam ler no escuro'), 'neblina': ('não se deixa ler na neblina', 'não se deixam ler na neblina'), 'guarda': ('tem Mana e guarda um feitiço que você ainda não viu', 'têm Mana e guardam feitiço que você ainda não viu'),
}
DE_CAJADO = ('vem', 'vem_bate', 'vem_se', 'bate', 'levanta_bate', 'espera')      # o que o ensaio diz de um conjurador quando nenhum feitiço que fere foi visto ainda: na luta de verdade ele lança

# ---------- 2. a conta na ordem ----------
SEMENTE = 310_000           # o dado do ensaio é outro, e sempre o mesmo: a mesma parada dá a mesma conta
ENSAIOS = 100               # quantas vezes cada ordem da tela se ensaia (com 40 o número pulava de uma parada para a outra)
PENEIRA = 24                # a primeira passada, em todas: escolhe as que vão à tela
TURNOS = 2000               # quantos turnos de luta uma parada ensaia ao todo (menos de um segundo de processador, mesmo com a máquina cheia): na luta grande os ensaios caem ...
PISO, PISO_PENEIRA = 16, 6  # ... mas daqui não descem (os da tela, os da peneira)
ARREDONDA = 5               # "tira uns 30"
EM_DEZ = dict(acaba=2, abre=2, cai=1)      # "um a menos: 3 em 10": de quantas em dez para cima vale dizer (cair e morrer, sempre)
PESA = (8, 0.25, 0.2)       # pesar diferente: tirar (ou levar) 8 de PV a mais ou a menos e um quarto do maior, ou abrir o inimigo 2 vezes em 10 a mais
VALE_CAIR = 0.6             # na nota da ordem: cair custa isto (a parte do próprio PV que ela tira conta 1)
VALE_ACABAR = 0.25          # ... e acabar com um inimigo soma isto
VALE_ABRIR = 0.10           # ... e pôr um no chão, tonto ou preso, isto

# ---------- 3. sempre pode ----------
APERTO = 0.40               # com menos disto do PV, as saídas vêm primeiro
APERTO_CAI = 0.4            # ... e também quando até na melhor ordem de luta a conta o põe no chão tantas vezes
SALVA = 0.10                # a ordem que poupa isto do PV dele (contra a de atacar), e quase não fere, é uma saída: a poção, o emplastro, o escudo
FOLEGO_BAIXO = 0.5          # abaixo da metade do fôlego, a ordem de tomar fôlego aparece
FERIDO = 0.85               # o aliado abaixo disto do PV é o que se cobre
OUTRO_FERIDO = 0.15         # o inimigo mais ferido só ganha linha própria se está isto (da vida dele) abaixo do da ordem

# ---------- 4. a tela ----------
LINHAS = 10                 # as linhas de ordem, no máximo (com dois comandados, metade para cada um)
MINIMO = 3                  # e nunca menos que estas, por mais cheia que a tela esteja
TELA = 2500                 # bytes de uma parada inteira, com o registro do que aconteceu
RODAPE = 135                # o que o ato.py ainda escreve embaixo do quadro
# a tela encolhe até caber, passo a passo: (quantas letras do "o que faz" cabem na linha, com pelo menos quantas linhas de ordem, e se ainda leva o "não agora" e o "valem sozinhas"). A ordem que perde a linha
# vai no "também"; o que uma técnica faz é das últimas coisas a sair (o nome dela sozinho não diz nada a quem a lê pela primeira vez), e no passo −1 saem o preço e o nome que a ordem já diz
TEXTO = ((90, 8, True), (60, 7, True), (48, 6, True), (48, 4, False), (0, 3, False), (-1, 3, False))      # (48: a de render-se cabe inteira, com o preço)
PRECO_CURTO = (('sem gastar ação', 'sem ação'), (' até o próximo turno dele', ' por uma rodada'), (', e, acabado o turno, fica exposto (+50% no dano que leva) até o fim da rodada', ', e depois fica exposto (+50% no dano que leva)'), ('se a luta acaba antes', 'se a luta acabar logo'))      # o preço da única em curto, para caber inteiro na linha
PRECO_UNICA = 170            # e até onde ele vai (o das outras ordens, 64)
SOZINHAS_BYTES = 200        # "valem sozinhas" e "não agora", no máximo

# ---------- 5. a aberta ----------
ABERTA_CASAS = 2            # o inimigo que se abre a até isto de quem o jogador comanda (ou no alcance da arma dele) para a luta
ABERTA = {'chao': 'foi ao chão: a guarda está ABERTA até se levantar', 'turno': 'está tonto e perde o próximo turno: a guarda está ABERTA', 'preso': 'está preso no lugar: a guarda está ABERTA', 'folego': 'está sem fôlego: a guarda está ABERTA até respirar'}

# ---------- 6. fugir ----------
# o número: a base de quem foge na caça (tabelas_caca.FUGA_BASE_PESO) e a Agilidade do mais ligeiro que pode ir atrás, e mais isto
COLADO = 4                  # com um inimigo colado
COLADO_MAIS = 3             # por inimigo colado a mais
NO_CHAO = 4                 # fugir do chão: ainda tem de se levantar
LARGA = -6                  # largando a carga ou a arma
LARGAR = {'carga': 'largando a carga', 'arma': 'largando a arma'}
PORTA = 4                   # na masmorra, o morto que guarda a sala não passa disto para lá da porta por onde se entrou (a casa 0)
