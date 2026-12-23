"""tabelas_duelo.py — OS NÚMEROS DO DUELO, DO INIMIGO QUE VOLTA E DA MISSÃO DA CLASSE (a equipe, a frente do duelo; o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 4; a regra
escrita: projeto/etapa_310/regra_duelo.md). Três módulos leem daqui: duelo.py, desafeto.py e caminho.py. Número de regra nenhum mora neles."""

# ==================== O DUELO A PRIMEIRO SANGUE (duelo.py) ====================
FIM_PV = 0.5               # o duelo acaba quando um dos dois chega a esta fração do PV
PV_MIN = 0.75              # quem está abaixo disto não entra num duelo (o homem ferido se espera)
DUREZA_MAX = 3             # a dureza do duelo não passa disto: dá marca às técnicas, nunca o feito de dureza 5
MAO_SOLTA = 0.10           # 1 em 10 não segura a mão (é da pessoa, e a fama dela avisa antes)
MAO_SOLTA_FAMA = -2        # a fama que perde quem não parou na metade

DESCANSO = 14              # os dias, depois de um desafio que chegou, em que nenhum outro chega
CADA = 7                   # passado o descanso, o mundo olha de tantos em tantos dias...
CHANCE = 0.5               # ... e um desafio chega com esta chance (a espera média: de 2 em 2 a 4 em 4 semanas)
PRIMEIRO = (8, 16)         # o primeiro desafio não chega antes de tantos dias (da entrada, ou do nascimento do personagem)
RESPOSTA = 3               # os dias que o desafiante espera a resposta
ESPERA = 7                 # os dias que quem aceitou tem para aparecer na praça
LONGE = 2                  # o desafiante vem de até tantas estradas de distância (quem é do lugar vem antes)
BANDA = (0.30, 0.70)       # força parecida: a chance do personagem, medida em duelos de ensaio, fica nesta faixa
BANDA_FORTE = (0.12, 0.35) # depois de três vitórias seguidas quem vem é mais forte: a faixa dele
SEGUIDAS = 3               # as vitórias seguidas que chamam alguém mais forte
ACEITA = (0.20, 0.80)      # o personagem desafia: a pessoa aceita se a chance dela está nesta faixa (nem surra, nem vergonha)
NIVEL_MIN = 3              # criança e aprendiz de mãos limpas não duelam
MES = 28                   # o personagem desafia uma vez a cada tantos dias em cada lugar
ENSAIOS = 40               # os duelos de ensaio que medem a chance de cada um que o mundo olha (dado à parte: não gasta o dado da luta)...
ENSAIOS_DITOS = 120        # ... e os que medem a chance dita à mesa antes de um duelo abrir
OLHA = 14                  # quantos o mundo mede, no máximo, à procura de quem desafie...
ESCOLHE = 4                # ... e para quando acha tantos de força parecida (o acaso do mundo escolhe entre eles)
NAO_REPETE = 6             # quem já desafiou não volta a desafiar antes de outros tantos
IDADE_MIN = 16

APOSTA_PARTE = 0.15        # a aposta em prata que o desafiante propõe: esta fração da bolsa mais curta dos dois...
APOSTA = (5, 300)          # ... entre isto e isto (abaixo do primeiro: "só pela fama")
APOSTA_TETO = 0.5          # numa aposta pedida pelo personagem, ninguém põe na mesa mais que esta fração da própria bolsa
PECA_PERTO = 1             # peça contra peça: a categoria da outra, até esta diferença
FAMA_VENCE = 2             # a fama de quem vence
FAMA_RECUSA = -1           # a de quem recusa em público
FAMA_FALTA = -2            # a de quem aceitou e não apareceu
OPINIAO = dict(venceu=1, perdeu=1, recusou=-1, faltou=-2)      # o que o outro lembra: quem lutou de frente ganha respeito, ganhando ou perdendo; quem recusou ou faltou, não
OLHO = 0.25                # a chance de alguém que assistiu aprender uma técnica que o personagem mostrou

# quem duela: os papéis que vivem de arma, e quem tem a mão de arma ou de feitiço de luta do tamanho disto
PAPEIS = ('aventureiro', 'guarda', 'capitão', 'ladino', 'caçador')
ANDAM = ('aventureiro', 'caçador', 'ladino')      # destes, quem vem de outro lugar só para isso (o guarda não larga o posto)
PECAS = ('arma', 'escudo', 'armadura', 'foco', 'amuleto')      # o que serve de aposta
DISTANCIA = 'perto'        # os dois começam a três casas: é a lei da praça

DIZ_LIMPO = 'dizem que luta limpo'
DIZ_SOLTA = 'dizem que não segura a mão quando o sangue esquenta'


# ==================== O INIMIGO QUE VOLTA (desafeto.py) ====================
VIVOS = 3                  # no máximo tantos desafetos vivos de uma vez
ENTRE = 60                 # só um ganha nome a cada tantos dias (dá de 2 a 5 por ano a quem luta; quem escapa nesse meio é só mais um que correu)
RANCOR = 70                # o rancor com que ele começa (inimigo é de 60 para cima: gente._inimigo_age já o faz pagar capanga enquanto não volta)
RANCOR_PAGO = 10           # o rancor de quem se deu por satisfeito, desistiu ou mudou de lado (não age mais)
AFETO_DEVE = 45            # o afeto de quem jura a vida a você (o laço de jurado: vira companheiro, com querer e ganância, gente.py)
VOLTA = (7, 28)            # os dias até ele voltar
VOLTAS = 3                 # quantas vezes ele volta, no máximo (depois desiste de você)
NIVEIS = 2                 # cada volta, tantos níveis a mais...
PERTO_DO_SEU = 0.75        # ... e nunca abaixo desta fração do nível do personagem: o ódio treina
HOMENS = (0, 3)            # os homens (ou os goblins) que traz, tirados do bando da estrada ou do ermo dele: tantos quantos ele acha que precisa...
ALVO = 0.42                # ... para vencer com esta chance (a volta dele vence de 35 a 50% das vezes)
ALVO_FOLGA = 0.05          # ... e para de juntar quando chega a tanto disto
NOVATO = 4                 # o nível do homem mais fraco que ele junta (os outros são os da estrada: o nível de lá)
ENSAIOS_VOLTA = 24         # as lutas de ensaio com que ele se decide (e que dizem a sua chance, antes de você escolher)
MEDO = -4                  # na coragem dele, diante do que mais lhe tirou PV
LICAO = 2                  # na Defesa dele, contra a arma (ou o feitiço) com que você o feriu
POVO_MIN = 40              # ele só junta gente num lugar com mais povo do que isto
LADO = 0.25                # solto pela segunda vez, a chance de jurar a vida a você
FOGE = 0.20                # entregue à guarda, a chance de fugir da cadeia antes da forca
DECIDE = 2                 # os dias para decidir o que fazer de quem caiu na sua mão (sem resposta: a guarda)
FAMA_PRESO = 1             # a fama de quem o entrega à guarda
FAMA_MATA = -1             # ... e a de quem acaba com quem já não lutava (só perde quem tem fama)
CICATRIZ = {               # {parte: (a leve, a grave)}: (o que se vê, a alcunha dele, a dela, o que fica: a metade da pena da ferida, para sempre)
    'braços': (('o braço torto', 'Torto', 'Torta', dict(acerto=-1)), ('a mão aleijada', 'Mão-Seca', 'Mão-Seca', dict(acerto=-2))),
    'pernas': (('manca de uma perna', 'Manco', 'Manca', dict(defesa=-1)), ('a perna dura', 'Perna-Dura', 'Perna-Dura', dict(defesa=-2))),
    'tronco': (('a costela mal colada', 'Rouco', 'Rouca', dict(folego=-2)), ('o peito afundado', 'Meio-Fôlego', 'Meio-Fôlego', dict(folego=-3))),
    'cabeça': (('um olho vazado', 'Caolho', 'Caolha', dict(iniciativa=-2)), ('a cara cortada ao meio', 'Cara-Cortada', 'Cara-Cortada', dict(iniciativa=-2, acoes=1)))}
SEM_CICATRIZ = ('Ligeiro', 'Ligeira')      # quem escapou inteiro
