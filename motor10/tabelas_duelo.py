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

APOSTA_PARTE = 0.12        # a aposta em prata que o desafiante propõe: esta fração da bolsa mais curta dos dois...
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
