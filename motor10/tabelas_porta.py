"""tabelas_porta.py — MOTOR 10, A ETAPA DO DIA 310, A EQUIPE: TODOS os números e as frases da PORTA (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 2; a regra:
projeto/etapa_310/regra_porta.md).

O defeito que a porta cura: o dia seguinte ao nascimento era vazio. O fio ficava parado noutra vila, o quadro de missões estava vazio em 14 lugares de 16, seis lugares não tinham mato
ao lado, a loja de vila não tinha uma moeda, a cama da casa da mãe se pagava, o jornal gastava o bloco e pagava zero, e só quem forja era procurado por alguém.

  1. O FIO NA PRIMEIRA CENA (alguém do lugar olha quem nasceu e reconhece alguma coisa; e o relógio do inimigo, quando anda, se ouve na rua)
  2. O QUADRO DE PERTO (há sempre uma missão que ele alcança, ali e a um dia; a missão de um mato aparece no quadro das vilas encostadas nele)
  3. O MATO DE PERTO (o arrabalde a 1 bloco, com caça miúda, onde não havia mato nem masmorra)
  4. A FEIRA DA SEMANA (a gente do lugar gasta na loja dali até o caixa voltar a 30% do que devia ter)
  5. A CASA DE QUEM O CRIOU (cama e prato sem pagar) e 6. O JORNAL QUE NÃO TEM COM QUE PAGAR (cama e comida, ou a recusa antes do bloco)
  7. A PORTA BATE PARA TODOS (os pedidos de gente com nome, conforme a mão de quem é procurado)
Mudar a porta é mudar esta página e rodar `provas_porta.py`.
"""

MARCO = 'entrada/porta'     # o marco no mundo.oculto: o dia em que a porta passou a valer neste mundo (a entrada do save, ou o fim do gera.mundo)

# ---------- 1. o fio na primeira cena ----------
FIO_PRAZO = 4               # quem reconheceu espera a resposta tantos dias (calar vale "fica para outro dia")
CALA_PESO = -1              # mandar calar: a opinião dela sobre ele. Abaixo de zero ela não conta (tabelas_fio.LEMBRA_OPINIAO): só depois de desfeita a mágoa
RECONHECE = {               # (o que ela viu, o que ela disse), pelo berço (fio.berco)
    'forja':    [('viu as suas mãos no martelo', 'essas mãos eu conheço'), ('ouviu o seu martelo da rua', 'só uma pessoa batia nesse compasso')],
    'nobre':    [('ouviu o seu nome', 'pensei que esse sangue tinha acabado'), ('viu você entrar na sala', 'já vi esse queixo, num retrato que mandaram queimar')],
    'caça':     [('viu você sair do mato sem quebrar um galho', 'só uma pessoa pisava assim'), ('viu você ler um rastro na lama', 'esse jeito de olhar o chão tem dono')],
    'guarda':   [('viu a sua guarda no pátio', 'essa guarda não é daqui, e eu sei de quem é'), ('viu você parar na porta', 'já vi alguém ficar de pé assim, e não caiu')],
    'mercador': [('viu a sua letra no livro de contas', 'essa letra é de uma casa que não existe mais'), ('ouviu você fechar um preço', 'quem falava assim perdeu tudo numa noite')],
    'templo':   [('ouviu a sua voz na reza', 'essa voz eu já ouvi, e foi num enterro'), ('viu você acender a vela', 'esse sinal com a mão ninguém mais faz')],
    'torre':    [('viu a sua letra na lousa', 'essa letra eu já li, num livro mais velho que a torre'), ('ouviu você ler em voz alta', 'esse sotaque está nas pedras do cemitério velho')],
    'bruxa':    [('olhou nos seus olhos e demorou', 'esses olhos já me olharam antes'), ('viu você falar sozinho com a panela', 'conheci alguém que fazia isso, e a panela respondia')],
    'druida':   [('viu o cão bravo deitar aos seus pés', 'isso eu só vi acontecer com uma pessoa'), ('viu você pisar descalço na geada', 'o seu sangue vem de longe, e eu sei de onde')],
    'botica':   [('viu você moer a erva', 'esse jeito de mão é de uma casa que fechou'), ('cheirou o que você fez', 'essa mistura eu bebi quando era criança')],
    'rua':      [('segurou você pelo braço na feira', 'eu sei de quem é essa cara'), ('viu você correr pelo beco', 'já vi alguém fugir assim, e não era ladrão')],
}
RECONHECE_SEM = [('parou você na rua', 'eu conheci gente do seu sangue')]      # sem berço lido
FIO_OPCOES = {'a': 'ouvir agora (1 bloco): o começo da história do seu sangue', 'b': 'outro dia: {nome} espera, e quem não quer essa história contada ganha tempo',
              'c': 'mandar calar: {nome} guarda mágoa e só conta quando ela passar, e o outro ganha tempo do mesmo jeito'}
SINAL = {                   # o que a rua conta quando o relógio do inimigo anda (o passo em que ele fica): sem número e sem o nome dele
    1: ['um homem de fora perguntou por {nome} na taverna, e pagou a bebida de quem respondeu', 'alguém que ninguém conhece quis saber onde {nome} dorme'],
    2: ['andam perguntando quem ensinou {nome}, e quem são os seus', 'um homem de bota limpa ofereceu prata por uma história sobre {nome}'],
    3: ['na estrada, há quem pergunte por {nome} antes de deixar passar', 'um desenho do rosto de {nome} andou de mão em mão na taverna'],
    4: ['viram gente chegada a {nome} falando baixo com estranhos', 'alguém que gostava de {nome} parou de vir à feira, e ninguém diz por quê'],
    5: ['há quem jure ter visto noutras mãos o que era do sangue de {nome}'],
    6: ['na taverna já não perguntam por {nome}: falam como se fala de quem perdeu'],
}

# ---------- 2. o quadro de perto ----------
PERTO_BLOCOS = 6            # onde o personagem está, e nos lugares a até tantos blocos de estrada aberta (um dia), o quadro tem uma missão que ele alcança
ALVO_BLOCOS = 2             # o mato dela fica a até tantos blocos do quadro
ALCANCE = 0.70              # a caça só serve se ele, sozinho, com o corpo e as peças de agora, vence o menor bando dela em tantas vezes (MEDE lutas de verdade, no mesmo motor da luta)...
MEDE = 24                   # ... e a missão que outro pôs no quadro, pela conta de sempre (conta.chance), a partir de ALCANCE_CONTA
ALCANCE_CONTA = 0.60
CACA = {                    # a fera: (de quantas a quantas cabeças ela pede, a paga por cabeça, o porquê). Só bicho Comum e Incomum: nada de chefe, nada de gente
    'corça':    ((1, 2), 8, 'comem a horta de noite'), 'ratazana': ((3, 4), 5, 'roem o celeiro'), 'javali': ((1, 1), 14, 'revira a roça'),
    'lobo':     ((2, 3), 24, 'levam as ovelhas'), 'surucucu': ((1, 1), 36, 'mordeu gente na lavoura'), 'urso': ((1, 1), 48, 'rondou as casas'),
}
CACA_PAPEIS = ('lavrador', 'ancião', 'taverneiro', 'senhor', 'capitão', 'caçador', 'nobre')      # quem costuma pedir (entre os que têm a bolsa)
COLHE = {                   # o que se colhe com a mão: (de quanto a quanto, a paga por unidade, quem pede, por quê). Um bloco que passa rende 1 de erva ou de metal, ou 2 de madeira
    'erva:0':    ((2, 3), 5, ('curandeiro', 'benzedeira', 'alquimista', 'druida', 'bruxa', 'sacerdote'), 'quer da colhida hoje, que a da loja já secou'),
    'madeira:0': ((4, 6), 3, ('ancião', 'taverneiro', 'lavrador', 'senhor', 'lenhador'), 'o telhado não aguenta outra chuva'),
    'metal:0':   ((2, 3), 7, ('ferreiro', 'mercador', 'mineiro', 'capitão'), 'quer ver o veio de onde sai'),
}
COLHE_FOLGA = 3             # só pede se o mato tem pelo menos tantas vezes o que pede...
COLHE_ALCANCE = 0.45        # ... e se o bloco dele passa em pelo menos tantas vezes (caca.coleta_conta: a mesma conta que a mesa diz); se nenhuma matéria chega a isto, a de melhor chance
COLHE_BLOCOS = 4            # e nunca mais do que ele tira, em média, em tantos blocos (uma saída)
CACA_VEZ = {'caça': 1.0, 'coleta': 0.25, None: 0.65}      # quando dá para pedir as duas coisas, a caça sai nesta fração das vezes: sempre a quem tem mão de caça, pouco a quem tem mão de coleta
PRAZO = (8, 14)             # o prazo dela, em dias
BOLSA = 0.6                 # quem paga dá no máximo esta fração da bolsa (a regra do quadro)
TROCA_DIA = 4               # sem prata, a paga é em casa, matéria ou ensino: um dia de cama e comida vale isto em prata (a cama 2, dois pratos 2)...
TROCA_DIAS = (2, 6)         # ... e a missão dá de tantos a tantos dias
ENSINO_BLOCO = 4            # um bloco de ensino vale isto em prata...
ENSINO_MAO = 4              # ... e quem ensina tem a mão nisto ou mais (o Treinado)
TAMBEM = 2                  # quantas missões de um mato encostado, postas noutra vila, o quadro daqui mostra

# ---------- 3. o mato de perto ----------
ARRABALDES = [('os Baldios', 'campo'), ('as Capoeiras', 'floresta'), ('a Devesa', 'floresta'), ('as Hortas Velhas', 'campo'), ('o Matagal', 'floresta'), ('o Rossio', 'campo')]
ARRABALDE = {               # a caça miúda e o que se colhe: um quarto do que tem um ermo de verdade. Sem lobo, sem urso, sem metal e sem matéria acima do Comum
    'floresta': dict(teto={'corça': 14, 'javali': 6, 'ratazana': 12}, coleta={'madeira:0': 40, 'erva:0': 20}),
    'campo':    dict(teto={'corça': 12, 'javali': 4, 'ratazana': 18}, coleta={'erva:0': 36, 'madeira:0': 15}),
}
ARRABALDE_PERIGO = 1        # a borda
ARRABALDE_LONGE = 1         # a 1 bloco

# ---------- 4. a feira da semana ----------
FEIRA_META = 0.30           # a gente do lugar gasta na loja dali até o caixa chegar a esta fração do que devia ter (tabelas_mercado.PRATA_CABECA por cabeça)
FEIRA_BOLSA = 0.50          # cada um gasta por semana até esta fração do que tem acima do pão da semana...
FEIRA_SOBRA = 8             # ... que é isto, e não sai do bolso de ninguém

# ---------- 5 e 6. a casa e o jornal ----------
CRIOU = ('pai', 'mãe', 'mestre')       # os laços de quem o criou (sem o marco do nascimento, vale o laço)
OFICINA = ('ferreiro', 'taverneiro', 'alquimista', 'encantador', 'sacerdote', 'senhor', 'ancião', 'capitão')      # quem paga o jornal em cama e comida, quando o caixa está vazio
HOSPEDE_MAX = 14            # a hospedagem ganha (missão, jornal) não junta mais que tantos dias
