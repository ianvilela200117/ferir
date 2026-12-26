"""tabelas_lacos.py — MOTOR 10, A ETAPA DO PESO: TODOS os números dos LAÇOS COM PESO (a parte B) e do PERIGO QUE CHEGA (a parte C)
(o contrato: projeto/etapa_peso/DESENHO.md; a regra: o capítulo 34, rascunho em projeto/etapa_peso/regras_peso.md).

O AFETO e o RANCOR: de cada pessoa com nome pelo personagem, de 0 a 100 cada, separados (alguém pode amar e guardar mágoa). Movem-se pelos FATOS DA MEMÓRIA (o peso que o
  gente.lembra grava, já com as portas do Carisma e da Empatia da etapa dos atributos: o afeto lê o mesmo peso) e pelos atos (o presente, a paga, a corte, o casamento, a traição).
  A MÁGOA DURA: o rancor cai devagar (por estação); o afeto cai mais depressa se ninguém o alimenta (por semana, depois de um mês sem fato bom).
OS DEGRAUS: conhecido, amigo (afeto 40), amigo do peito (70), inimigo (rancor 60, e o rancor maior que o afeto). O personagem vê o degrau pelo gesto, nunca o número.
A OPINIÃO (−10 a 10, a soma da memória) segue como era: é ela que a missão oculta, o pedido do ferreiro e o exame leem. O afeto é a conta que DURA (a memória esquece o fato
  pequeno quando passa de 12; o afeto, não).
Mudar os laços é mudar esta página e rodar `provas_peso.py` (o `provas_mundo.py` também o roda).
"""

# ---------- o afeto e o rancor ----------
TETO = 100                  # o afeto e o rancor vão de 0 a isto
POR_PESO_BOM = 6            # o fato bom: o afeto sobe tanto por ponto de peso (o +5 da memória vale 30)
CURA_RANCOR = 2             # ... e o rancor cai tanto por ponto (a mágoa sai devagar: "a inimiga que vira amiga" é possível, nunca de uma vez)
POR_PESO_RUIM = 8           # o fato ruim: o rancor sobe tanto por ponto (o −5 vale 40: a mágoa pesa mais que o agrado)
FERE_AFETO = 4              # ... e o afeto cai tanto por ponto
FOME_AFETO = 28             # dias sem fato bom: daí o afeto começa a cair
AFETO_CAI = 2               # ... tanto por semana (na virada da semana)
RANCOR_CAI = 6              # o rancor cai tanto por estação (na virada da estação): a mágoa dura
SANGUE_PISO = 30            # o afeto do sangue (pai, mãe, filho, irmão) não cai sozinho abaixo disto; o sangue que mora no mesmo lugar não cai (o convívio alimenta)
LACO_ENTRADA = {'pai': 50, 'mãe': 50, 'filho': 50, 'irmão': 40, 'parente': 20, 'mestre': 30, 'aprendiz': 30, 'jurado': 40, 'amigo': 40, 'cônjuge': 60, 'inimigo': 0, 'rival': 0}
LACO_RANCOR = {'inimigo': 60, 'rival': 20}      # (a entrada) o rancor que o laço já explica
SANGUE = ('pai', 'mãe', 'filho', 'irmão')
FAMILIA = SANGUE + ('parente',)      # com a família não há corte nem pedido

# ---------- os degraus (o gesto que o personagem vê) ----------
AMIGO = 40
PEITO = 70
INIMIGO = 60
MAGOA = 30                  # o rancor que já se vê no gesto ("guarda mágoa"), mesmo no amigo
GESTO = {'amigo': 'sorri ao ver você', 'amigo do peito': 'abraça você', 'inimigo': 'vira a cara', 'magoa': 'guarda mágoa'}

# ---------- o presente e a paga ----------
PRESENTE = [(5, 1), (20, 2), (60, 3)]        # (prata até, o peso do fato): o presente de 5 de prata vale +1; de 20, +2; de 60 ou mais, +3 (a prata vai a quem recebe)
PRESENTE_MIN = 2            # menos que isto não é presente
PRESENTE_SEMANA = 1         # um presente por pessoa por semana conta (o segundo é só prata)

# ---------- o amor e o casamento ----------
CORTE_AFETO = 70            # a corte pede o afeto do amigo do peito
CORTE_RANCOR = 30           # ... e o rancor abaixo disto
CORTE_IDADE = 20            # os dois de 20 anos para cima (a área 14: a lei dos vinte, no jogo inteiro)      # (variedade)
CORTE_CONTRA = 26           # o teste da corte: Carisma contra isto (o afeto acima de 70 tira 1 a cada 5)
CORTE_BLOCOS = 1
CORTE_VALE = 91             # a corte aceita vale tantos dias para o pedido
PEDE_BASE = 0.35            # o pedido (o dado do mundo: quem decide é a outra pessoa): esta chance, +1% por ponto de afeto acima de 70, −2% por ponto de rancor
PEDE_TETO = 0.95
FESTA_PRATA = 30            # a festa: a prata vai ao lugar (a taverna, a comida, a música); com menos, não há festa
FESTA_BLOCOS = 4            # ... e toma tantos blocos
CONJUGE_GASTA = (2, 8)      # o querer da casa: o cônjuge gasta tanto da prata do personagem, por semana, no lugar (a prata vai ao lugar, nunca some)
CONJUGE_JUNTO = 2           # a semana passada em casa: +2 de afeto (o fato não entra na memória; é a companhia)
CONJUGE_LONGE = 3           # a semana longe de casa: +3 de rancor
CONJUGE_VAI = 0             # o cônjuge vai embora quando o rancor passa do afeto por mais que isto

# ---------- o companheiro com querer e ganância ----------
COMPANHEIRO = ('jurado', 'aprendiz', 'amigo')     # os laços do personagem que andam com ele (quem tem um destes laços com o personagem é companheiro)
QUERERES = {'prata': 'prata', 'fama': 'fama', 'vingança': 'vingança', 'peça': 'uma peça', 'casa': 'voltar para casa'}
QUERER_PESOS = [('prata', 40), ('fama', 20), ('peça', 15), ('vingança', 15), ('casa', 10)]
PRECO = {'prata': (10, 30), 'fama': (10, 20), 'peça': (1, 2), 'vingança': (1, 1), 'casa': (1, 1)}      # o preço de cada querer: a prata por mês; a fama do personagem; a categoria da peça
QUERER_MES = 28             # o querer que fica sem paga por tanto tempo: +RANCOR_FOME de rancor por semana
RANCOR_FOME = 3
LEALDADE_TRAI = 10          # a lealdade (o afeto menos o rancor) abaixo disto, com uma oferta de fora: pode trair
TRAI_BASE = 0.15            # ... a chance por semana, +1% por ponto abaixo de LEALDADE_TRAI
TRAI_LEVA = 0.5             # quem trai leva até esta fração da prata do personagem (até o preço dele vezes 3): vai para quem trai

# ---------- o inimigo (o rancor 60) no querer da semana ----------
INIMIGO_AGE = 0.4           # a chance de o inimigo trocar o querer da semana por um ato contra o personagem
INIMIGO_ATOS = [('boato', 4), ('denuncia', 2), ('capanga', 2), ('vende', 2)]
BOATO_QUANTOS = 2           # o boato chega a tantos do lugar dele (−1 na memória sobre o personagem)
CAPANGA_PRATA = 5           # o capanga custa isto (vai à estrada, como a prata do bando)

# ---------- o amigo do peito (ajuda sem ser pago, diz a verdade que dói) ----------
PEITO_AJUDA = 0.3           # por semana, no mesmo lugar
PEITO_PRATA = 10            # dá isto ao personagem com menos de 20 de prata (se tem 30 ou mais)

# ---------- a morte com nome ----------
LUTO_PESO = 3               # quem tinha laço com o morto lembra (de quem morreu) com este peso
LUTO_AFETO = AMIGO          # o amigo do personagem que morre vai ao SÓ O MESTRE e à notícia

# ---------- C: o perigo que chega ----------
ANDA = ('horda', 'bando', 'culto', 'cartel', 'praga', 'peste', 'guerra', 'calamidade')     # as frentes de tipo que anda (abrem ramo)
RAMO_PASSO = 4              # a frente no passo 4 ou mais pode abrir um ramo num lugar vizinho
RAMO_CHANCE = 0.10          # por semana, pelo dado do mundo
RAMO_MAX = 2                # ramos por frente
PERTO = 2                   # "perto": a duas estradas do personagem
QUIETO = 28                 # sem frente viva perto há tanto tempo: a chance sobe (o mundo não fica quieto para sempre)
QUIETO_CHANCE = (0.4, 0.2)  # a chance na quarta semana, e quanto sobe a cada semana a mais
RAMO_PERTO_MES = 28         # no máximo um ramo novo perto do personagem a cada tantos dias
PESTE_DA_PRAGA = 3          # 1 em tantos ramos da praga do gado é a peste (a febre que pega gente)
GUERRA_DA = ('trono',)      # o desfecho destas frentes vira guerra
PESTE_ADOECE = 3            # a peste: quantos do lugar adoecem a cada passo que adoece
PESTE_PV = 0.4              # ... e perdem esta fração do PV máximo (quem já estava fraco morre: a regra do corpo)
GUERRA_ARMAS = 3            # o pedido de armas: tantas armas Comuns
GUERRA_PAGA = 0.6           # ... pagas a esta fração do valor, do bolso do senhor que as pede (a prata nunca nasce)

# ---------- o diretor (escolhe pelo peso; não grava nada) ----------
DIRETOR = dict(passo=2, forca=1, perto=2, laco=4, recente=2)     # o peso de cada coisa na escolha (o passo, a força, a distância, se toca alguém de laço, se andou na semana)

# as frentes que a etapa traz (o molde é o do tabelas_regiao.FRENTES: tipo, nome, meta, os 6 sinais, os efeitos dos 6 passos, a missão contra, o que a barra)
FRENTES = {
    'peste':  ('falta', 'a febre {dono}', 'levar a gente do lugar, casa por casa',
               ['tosse e febre nas casas pobres', 'a febre pega a gente da praça', 'o curandeiro não dá conta', 'enterram gente todo dia', 'a febre leva os fracos e os velhos', 'o lugar fica vazio de velhos e de crianças'],
               [[('adoece',)], [('adoece',), ('estoque', 'remédio', -0.5)], [('adoece',), ('morre', 'curandeiro')], [('adoece',), ('povo', -0.03)], [('adoece',), ('povo', -0.05)], [('povo', -0.1)]], 'entrega', 'entregue'),
    'guerra': ('ameaça', 'a guerra {dono}', 'tomar a terra pela espada',
               ['os recrutadores levam os moços', 'as estradas fecham para o exército', 'o metal e o pão sobem de preço', 'o exército passa e come o que acha', 'o senhor pede armas ao ferreiro', 'o saque: o lugar queima'],
               [[('morre', 'guarda'), ('povo', -0.02)], [('rota', 'fecha')], [('estoque', 'metal:0', -0.4), ('estoque', 'comida', -0.3)], [('estoque', 'comida', -0.3), ('bando', 2)], [('armas',)], [('prata', -0.25), ('povo', -0.1)]], 'matar', 'dono'),
}
