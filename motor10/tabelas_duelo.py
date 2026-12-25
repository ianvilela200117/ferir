"""tabelas_duelo.py — OS NÚMEROS DO DUELO, DO INIMIGO QUE VOLTA E DA MISSÃO DA CLASSE (a equipe, a frente do duelo; o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 4; a regra
escrita: projeto/etapa_310/regra_duelo.md). Três módulos leem daqui: duelo.py, desafeto.py e caminho.py. Número de regra nenhum mora neles."""

# ==================== O DUELO A PRIMEIRO SANGUE (duelo.py) ====================
FIM_PV = 0.5               # o duelo acaba quando um dos dois chega a esta fração do PV
PV_MIN = 0.75              # quem está abaixo disto não entra num duelo (o homem ferido se espera)
DUREZA_MAX = 2             # a dureza do duelo não passa disto: dá marca às técnicas como uma luta pequena...
DUREZA_ELO = 3             # ... e a do duelo da missão da classe, disto (é o feito que a Firmada pede). O feito de dureza 5 não sai de duelo nenhum que não seja o da escolha
MAO_SOLTA = 0.10           # 1 em 10 não segura a mão (é da pessoa, e a fama dela avisa antes)
MAO_SOLTA_FAMA = -2        # a fama que perde quem não parou na metade

DESCANSO = 14              # os dias, depois de um desafio que chegou, em que nenhum outro chega
CADA = 7                   # passado o descanso, o mundo olha de tantos em tantos dias...
CHANCE = 0.5               # ... e um desafio chega com esta chance (a espera média: de 2 em 2 a 4 em 4 semanas)
PRIMEIRO = (8, 16)         # o primeiro desafio não chega antes de tantos dias (da entrada, ou do nascimento do personagem)
RESPOSTA = 10              # os dias que o desafiante espera a resposta (um turno do jogador leva de 2 a 12 dias: com menos, o desafio venceria sem ele ter visto)
ESPERA = 7                 # os dias que quem aceitou tem para aparecer na praça
LONGE = 2                  # o desafiante vem de até tantas estradas de distância (quem é do lugar vem antes)
RIXA = -2                  # (Dia 360) o motivo do desafio: a opinião daqui para baixo é rixa (um "não" só, −1, ainda não é)...
AMIGO = 2                  # ... quem tem esta opinião ou mais não desafia por rivalidade nem por inveja...
INVEJA_FAMA = 10           # ... a inveja do aventureiro só começa com esta fama (a mesma em que as missões de perto deixam de fazer nome), se é maior que a dele...
INVEJA_LONGE = 1           # ... e de até tantas estradas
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
LISTA_NAO = 6              # quantos dos que não aceitam a lista diz pelo nome (os mais perto de aceitar)
NAO_REPETE = 6             # quem já desafiou não volta a desafiar antes de outros tantos
IDADE_MIN = 16

APOSTA_PARTE = 0.15        # a aposta em prata que o desafiante propõe: esta fração da bolsa mais curta dos dois...
APOSTA = (5, 300)          # ... entre isto e isto (abaixo do primeiro: "só pela fama")
APOSTA_TETO = 0.5          # numa aposta pedida pelo personagem, ninguém põe na mesa mais que esta fração da própria bolsa
PECA_PERTO = 1             # peça contra peça: a categoria da outra, até esta diferença...
PECA_RAZAO = (0.6, 1.5)    # ... e o valor dela, entre isto e isto do valor da sua (ninguém põe um escudo bom contra uma faca velha, nem aceita trocar ouro por lata)
FAMA_VENCE = 2             # a fama de quem vence
FAMA_RECUSA = -1           # a de quem recusa em público
FAMA_FALTA = -2            # a de quem aceitou e não apareceu
OPINIAO = dict(venceu=1, perdeu=1, recusou=-1, faltou=-2, matou=-5)      # o que o outro lembra: quem lutou de frente ganha respeito, ganhando ou perdendo; quem recusou ou faltou, não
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
ENTRE = 75                 # só um ganha nome a cada tantos dias (nunca mais de cinco num ano; quem escapa nesse meio é só mais um que correu)
RANCOR = 70                # o rancor com que ele começa (inimigo é de 60 para cima: gente._inimigo_age já o faz pagar capanga enquanto não volta)
RANCOR_PAGO = 10           # o rancor de quem se deu por satisfeito, desistiu ou mudou de lado (não age mais)
AFETO_DEVE = 45            # o afeto de quem jura a vida a você (o laço de jurado: vira companheiro, com querer e ganância, gente.py)
VOLTA = (7, 28)            # os dias até ele voltar
VOLTAS = 3                 # quantas vezes ele volta, no máximo (depois desiste de você)
NIVEIS = 2                 # cada volta, tantos níveis a mais...
PERTO_DO_SEU = 0.75        # ... e nunca abaixo desta fração do nível do personagem: o ódio treina
HOMENS = (0, 3)            # os homens (ou os goblins) que traz, tirados do bando da estrada ou do ermo dele: tantos quantos ele acha que precisa...
ALVO = 0.40                # ... para vencer com esta chance (a volta dele vence de 35 a 50% das vezes)
ALVO_FOLGA = 0.05          # ... e para de juntar quando chega a tanto disto
SOBRA = 0.55               # gente demais (mais que esta chance dele): então vem sozinho, e mais bem armado
MAL_SARADO = (0.85, 0.7, 0.55, 0.4)      # sozinho e ainda assim demais (mais que SOBRA): vem antes de sarar, com esta fração do PV, até chegar perto do alvo
VESTE = 2                  # a arma e a armadura com que ele volta: até esta categoria (2 é o Raro), e nunca acima da que o personagem usa (quem ficou forte de verdade deixa os velhos inimigos para trás)
NOVATO = 4                 # o nível do homem mais fraco que ele junta (os outros são os da estrada: o nível de lá)
ENSAIOS_VOLTA = 24         # as lutas de ensaio que apontam com quantos homens e com que armas ele vem...
ENSAIOS_CERTOS = 60        # ... e as que confirmam, à parte (é a chance que se diz a você antes de escolher)
MEDO = -4                  # na coragem dele, diante do que mais lhe tirou PV
LICAO = 2                  # na Defesa dele, contra a arma (ou o feitiço) com que você o feriu
POVO_MIN = 40              # ele só junta gente num lugar com mais povo do que isto
LADO = 0.25                # solto pela segunda vez, a chance de jurar a vida a você
FOGE = 0.20                # entregue à guarda, a chance de fugir da cadeia antes da forca
DECIDE = 1                 # os dias para decidir o que fazer de quem caiu na sua mão (com um só, o turno não fecha sem a pergunta: caixa.recusa_fecha). Sem resposta: a guarda; quem a guarda não procura, vai embora
PROCURADOS = ('salteador', 'bandido', 'bandoleiro', 'ladrão', 'assaltante', 'saqueador', 'pirata', 'contrabandista', 'capanga')      # na luta da cena, a guarda enforca quem tem um destes nomes; os outros, não
FAMA_PRESO = 1             # a fama de quem o entrega à guarda
FAMA_MATA = -1             # ... e a de quem acaba com quem já não lutava (só perde quem tem fama)
CICATRIZ = {               # {parte: (a leve, a grave)}: (o que se vê, a alcunha dele, a dela, o que fica: a metade da pena da ferida, para sempre)
    'braços': (('o braço torto', 'Torto', 'Torta', dict(acerto=-1)), ('a mão aleijada', 'Mão-Seca', 'Mão-Seca', dict(acerto=-2))),
    'pernas': (('manca de uma perna', 'Manco', 'Manca', dict(defesa=-1)), ('a perna dura', 'Perna-Dura', 'Perna-Dura', dict(defesa=-2))),
    'tronco': (('a costela mal colada', 'Rouco', 'Rouca', dict(folego=-2)), ('o peito afundado', 'Meio-Fôlego', 'Meio-Fôlego', dict(folego=-3))),
    'cabeça': (('um olho vazado', 'Caolho', 'Caolha', dict(iniciativa=-2)), ('a cara cortada ao meio', 'Cara-Cortada', 'Cara-Cortada', dict(iniciativa=-2, acoes=1)))}
SEM_CICATRIZ = ('Ligeiro', 'Ligeira')      # quem escapou inteiro


# ==================== A MISSÃO DA CLASSE (caminho.py) ====================
ELO_ABRE = (7, 14)         # os dias entre receber a classe e o mestre do caminho chamar
ELO_1_PRAZO = 35           # os dias para o trabalho que o mestre pede (o ofício deixa cumprir em duas semanas; o resto é a estrada)
ELO_1_ATOS = {             # o que o mestre do caminho quer ver, por caminho: (o contador do trabalho visto, classe.vistos; quantos)
    'forja': ('obras', 2), 'couro': ('obras', 2), 'encanto': ('gravacoes', 2), 'alquimia': ('levas', 2), 'caça': ('saidas_ermo', 3), 'coleta': ('colheitas', 3), 'cura': ('tratamentos', 2),
    'comércio': ('vendas', 2), 'fé': ('bencaos', 2), 'fio': ('lutas', 2), 'haste': ('lutas', 2), 'peso': ('lutas', 2), 'tiro': ('lutas', 2), 'manha': (None, 0), 'arcano': (None, 0), 'verde': (None, 0), 'pacto': (None, 0)}
ELO_1_TREINO = 12          # ... ou, em qualquer caminho, tantos blocos de prática nele (o treino da pessoa)
ELO_1_MARCAS = 6           # o mestre corrige a mão: as marcas na habilidade da classe que está mais atrás
ELO_1_OPINIAO = 2          # o que ele passa a pensar de quem cumpriu
ELO_2_DEPOIS = (21, 42)    # os dias entre o primeiro elo cumprido e o rival chegar
ELO_3_DEPOIS = (21, 42)    # os dias entre a Firmada e a escolha
ELO_RESPOSTA = 10          # os dias para responder ao rival (sem resposta: recusou)
ELO_2_PRAZO = 10           # aceito, os dias para a prova
ELO_3_PRAZO = 28           # escolhido o lado, os dias para a prova (é na terra do mestre)
ELO_FECHA = 91             # falhado, o elo fecha por uma estação
ELO_VEZES = 2              # falhado tantas vezes com a mesma pessoa, ela não o prova mais: o mundo procura outra
ELO_LONGE = 3              # o mestre e o rival vêm de até tantas estradas (sem ninguém, o mais perto que houver)
ELO_FAIXA = {2: (0.35, 0.65), 3: (0.25, 0.45)}      # a sua chance na prova fica sempre aqui dentro (é o que faz a dureza): fora dela, um dá partido ao outro
ELO_TENTA = 4              # quantos rivais o mundo experimenta em cada roda (a da classe, a do caminho) até achar um cuja chance caiba na faixa
ELO_FOLGA = 0.10           # a folga do ensaio curto (40 duelos erram por aí): perto da faixa, o ensaio comprido decide
ELO_PISOS = (0.5, 0.6, 0.7, 0.8, 0.9)      # o partido no duelo: em que parte do PV a luta acaba para quem o dá
ELO_DUREZA = {2: 3, 3: 5}  # o feito que cada elo vale (os que a Firmada e a Plena pedem, tabelas_classes.FIRMADA e PLENA): o terceiro é 5 pelo preço, um inimigo para sempre
ELO_FAMA = {2: 1, 3: 3}    # a fama do elo ganho (no duelo, a do duelo já conta; vale a maior)
ELO_FAMA_RIVAL = 1         # a fama que leva quem o venceu, ou quem você não quis enfrentar
ELO_RANCOR = 70            # o que passa a sentir quem você deixou do outro lado, na escolha (inimigo é de 60 para cima)
ELO_AFETO = 25             # ... e o que ganha quem você escolheu
MEDIA = 22                 # na prova de ofício, o que o outro tira nos dois dados (a média de 2d20, com o 20 que rola de novo)
MAO_VALE = 2               # na prova de ofício, cada grau de mão no caminho vale tanto
PECA_VALE = 2              # ... e cada categoria da melhor peça sua que você leva (só no ofício que faz peça)
PECA_DE = {'alquimia': 'poção ou frasco', 'encanto': 'peça ou pedra'}      # como se diz a peça onde ela não é (só) do Livro de Itens
PELEJA = {                 # a prova de ofício, por caminho: (o atributo, o que é, à mesa, se conta a peça)
    'forja': ('Força', 'a obra contra a obra: o mesmo ferro, o mesmo dia, duas bigornas', True), 'couro': ('Percepção', 'a obra contra a obra: o mesmo couro, o mesmo dia, duas mesas', True),
    'encanto': ('Afinidade', 'a gravação contra a gravação: duas peças iguais, o mesmo feitiço', True), 'alquimia': ('Inteligência', 'a leva contra a leva: as mesmas ervas, dois fogos', True),
    'caça': ('Percepção', 'o rastro contra o rastro: o mesmo ermo, a mesma manhã', False), 'coleta': ('Vigor', 'a colheita contra a colheita: a mesma encosta, o mesmo sol', False),
    'cura': ('Sabedoria', 'a cura contra a cura: dois doentes da mesma febre', False), 'comércio': ('Carisma', 'a venda contra a venda: a mesma praça, a mesma carga', False),
    'manha': ('Agilidade', 'o passo contra o passo: a mesma casa vigiada, a mesma noite', False), 'arcano': ('Inteligência', 'o feitiço contra o feitiço: a mesma vela, duas mãos', False),
    'fé': ('Sabedoria', 'o rito contra o rito: o mesmo altar, dois pedidos', False), 'verde': ('Sabedoria', 'o rito contra o rito: a mesma clareira, dois pedidos', False), 'pacto': ('Vontade', 'a palavra contra a palavra: a mesma porta, quem ela atende', False)}
