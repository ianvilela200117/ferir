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
  (o 8, o bem pelo nome no mercado, não tem número: porta.por_nome)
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
ALCANCE = 0.70              # a caça só serve se ele, sozinho, descansado, com as peças de agora e SÓ ATACANDO (a ordem mais simples), vence o menor bando dela em tantas vezes (MEDE lutas de verdade)...
MEDE = 200                  # (a medida para cedo quando não há esperança; a que chega ao fim é a que a tela diz, e com 200 lutas ela erra por 1 ou 2 em 100)
MORA_CONTAS = 3             # (o jogador de guerra) de quantos dos que costumam morar numa masmorra daquelas a tela diz a conta
MEDE_ENCONTRO = 120         # (o jogador de guerra) as lutas que medem a conta dita diante do bicho, do bando e de quem mora na sala, com o corpo de agora (erra por uns 4 em 100)
ENCONTRO_MORTE = 0.25       # ... e a partir de tantas mortes a tela diz que é briga de morte
MORRE = 0.10                # ... e se não morre em mais que tantas delas (vencer nove em dez e morrer na outra não é "ao alcance")
MORRE_TODO = 0.12           # ... nem em mais que tantas no pedido INTEIRO: duas cabeças são duas brigas, e o pedido encolhe até caber
ALCANCE_CONTA = 0.60        # a missão que outro pôs no quadro serve pela conta de sempre (conta.chance), a partir daqui
CACA = {                    # a fera: (de quantas a quantas cabeças ela pede, a paga por cabeça, os porquês: sai um que ainda não saiu). Só bicho Comum e Incomum: nada de chefe, nada de gente
    'corça':    ((1, 2), 8, ('a horta amanhece comida', 'a casca do pomar novo amanheceu roída', 'as flores das covas sumiram, e o rastro é de casco',
                             'a semente some do chão antes de brotar', 'o trigo verde está deitado, e não foi o vento', 'há casa sem carne desde a lua nova', 'a couve da viúva já foi toda', 'a cerca da horta não segura mais nada')),
    'ratazana': ((3, 4), 5, ('roem o celeiro', 'sobem da vala para a despensa', 'morderam uma criança no berço', 'acharam o saco da semente', 'o gato da casa já não desce ao porão')),
    'javali':   ((1, 1), 14, ('revira a roça', 'quebrou a cerca, e não larga o milho', 'fez um homem passar a noite em cima da árvore', 'abriu a cova dos nabos', 'o cão que foi atrás voltou aberto')),
    'lobo':     ((2, 3), 24, ('levam as ovelhas', 'uivam cada noite mais perto', 'seguiram um menino até a porta', 'o cão de guarda sumiu com a corrente', 'ninguém mais busca lenha sozinho')),
    'surucucu': ((1, 1), 36, ('mordeu gente na lavoura', 'fez ninho na trilha da água')),
    'urso':     ((1, 1), 48, ('rondou as casas', 'abriu o celeiro como quem abre um pão')),
}
CACA_PAPEIS = ('lavrador', 'ancião', 'taverneiro', 'senhor', 'capitão', 'caçador', 'nobre')      # quem costuma pedir (entre os que têm a bolsa)
COLHE = {                   # o que se colhe com a mão: (de quanto a quanto, a paga por unidade, quem pede, por quê). Um bloco que passa rende 1 de erva ou de metal, ou 2 de madeira
    'erva:0':    ((2, 3), 5, ('curandeiro', 'benzedeira', 'alquimista', 'druida', 'bruxa', 'sacerdote'), ('tem de ser fresca, que a guardada já secou', 'é para um chá que não pode esperar', 'há febre na rua de baixo, e o pote está vazio')),
    'madeira:0': ((4, 6), 3, ('ancião', 'taverneiro', 'lavrador', 'senhor', 'lenhador'), ('o telhado não aguenta outra chuva', 'a ponte do riacho perdeu duas tábuas', 'é para o berço de quem ainda vai nascer')),
    'metal:0':   ((2, 3), 7, ('ferreiro', 'mercador', 'mineiro', 'capitão'), ('quer ver o veio de onde sai', 'o do estoque veio com escória', 'é para um cadeado que não pode ceder')),
}
COLHE_FOLGA = 3             # só pede se o mato tem pelo menos tantas vezes o que pede...
COLHE_ALCANCE = 0.45        # ... e se o bloco dele passa em pelo menos tantas vezes (caca.coleta_conta: a mesma conta que a mesa diz); se nenhuma matéria chega a isto, a de melhor chance
COLHE_BLOCOS = 4            # e nunca mais do que ele tira, em média, em tantos blocos (uma saída)
CACA_VEZ = {'caça': 1.0, 'arma': 0.85, None: 0.65, 'coleta': 0.25}      # quando dá para pedir as duas coisas, a caça sai nesta fração das vezes: sempre a quem tem mão de caça, quase sempre a quem só tem a da arma, pouco a quem tem mão de coleta
PRAZO = (8, 14)             # o prazo dela, em dias
PERTO_FAMA = 10             # a missão de perto dá fama até aqui: lenha e corça fazem o nome de quem começa, não o de quem já tem um (a paga, a experiência e a memória de quem pediu seguem)
TOMADA_DIAS, TOMADAS = 3, 2  # a que ele tomou vale pela do quadro até tantos dias depois de posta: passado isso (o bicho não aparece, o bando é grande demais), o quadro põe outra; e nunca mais de tantas tomadas no mesmo lugar
LEVA_VEZ = 0.35             # do segundo pedido em diante, o quadro às vezes não quer bicho nem lenha: quer que se leve alguma coisa a quem mora na vila vizinha (e sempre, quando o mato só daria a mesma coisa outra vez)
LEVA_BLOCOS = 6             # a estrada até lá, direta e aberta, tem até tantos blocos
LEVA_RISCO = 0.25           # e nela, só de ida e de dia, a chance de topar com alguma coisa não passa disto (a conta é do Mestre; à mesa vão as palavras de sempre: tranquila, de assalto às vezes, perigosa)
LEVA_PAGA, LEVA_MIN = {1: 3, 2: 4, 3: 5}, 6      # paga quem recebe, lá, na entrega: isto por bloco, pelo perigo da estrada, e nunca menos que o segundo
BATE_RISCO = 0.35           # a companhia que alguém pede na porta: o mesmo, um pouco mais (quem tem estrada tranquila não pede companhia), e paga 1 a mais por bloco a cada grau do perigo
LEVA_AVISO = 'Saia de manhã: no escuro aparece mais coisa na estrada, e a luta é pior.'
LEVA_SOUBE, LEVA_FALTA = 1, -2      # quem confiou a coisa também lembra: se chegou, e se não chegou
LEVA = (                    # (o que se leva, por quê): só vale para quem recebe, e não entra na carga. {com} é quem o tem aqui
    ('uma carta lacrada', '{com} escreveu, e não quer que passe pela taverna'), ('a chave de um baú', 'o baú está lá, e a chave ficou com {com}'), ('o livro de contas', 'ficou na mesa de {com}, e lá ninguém fecha a conta'),
    ('um anel de noivado', '{com} diz que já não é de ninguém daqui'), ('um pote de mel', 'é promessa de {com}, e promessa velha azeda'), ('meia colcha', '{com} fez esta metade, e a outra está lá'),
    ('um sino sem badalo', '{com} tem o sino, e o badalo ficou lá'), ('um par de botas de criança', '{com} guardou para quando houvesse quem as calçasse'),
)
BOLSA = 0.6                 # quem paga dá no máximo esta fração da bolsa (a regra do quadro)
TROCA_DIA = 4               # sem prata, a paga é em casa, matéria ou ensino: um dia de cama e comida vale isto em prata (a cama 2, dois pratos 2)...
TROCA_DIAS = (2, 6)         # ... e a missão dá de tantos a tantos dias
TROCA_MATERIA = {'forja': 'metal:0', 'couro': 'couro:0', 'alquimia': 'erva:0', 'cura': 'erva:0', 'coleta': 'madeira:0'}      # a matéria com que ele trabalha vem primeiro (a mão mais alta antes)...
TROCA_ORDEM = ('metal:0', 'couro:0', 'madeira:0', 'erva:0')      # ... e depois, a que o estoque tem de sobra, nesta ordem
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

# ---------- 7. a porta bate para todos (batida.py) ----------
PRIMEIRA = (2, 4)           # a primeira batida, tantos dias depois do nascimento (ou da entrada, em quem já vivia)...
INTERVALO = (6, 12)         # ... e as outras, tantos dias depois da última. Conta junto com a encomenda com história: nunca dois pedidos abertos
RESPOSTA = 3                # a caixa espera tantos dias pelo sim ou pelo não (calar vale "diz não")
FEBRE_VOLTA = 60            # (a equipe, o jogador de ofício) quem o personagem curou da febre não volta à cama antes de tantos dias, nem pela porta nem pela encomenda (curada no Dia 313, a mesma pessoa vinha de novo no Dia 317)
FOLGA = 2                   # fechado um pedido, ninguém bate antes de tantos dias
CHANCE_ALVO = (0.58, 0.78)  # procuram-no para o que está ao alcance da mão dele: o número do teste é o mais alto que ainda lhe dá uma chance nesta faixa (sorteada). Mão melhor, caso mais difícil...
CONTRA = (23, 60)           # ... entre estes dois números (a conferência: com 45, o mago gnomo nascia com 83%, e o mago feito não falhava nunca)
PAGA_CONTRA = 0.08          # e a paga sobe esta fração por ponto acima de PAGA_BASE_CONTRA
PAGA_BASE_CONTRA = 27
CALMA = 3                   # `porta.py faz calma`: um bloco a mais, e isto a mais no teste
FEITICO = 2                 # quem sabe um feitiço que serve ao caso soma isto
FIADO = 1                   # aceitar sem cobrar: a pessoa lembra isto a mais
RECUSA_PESO, FALTA_PESO = -1, -2      # quem bateu lembra: disse não · prometeu e não veio
VIGIA_CHANCE, VIGIA_MORRE = 0.75, 0.10         # a noite de guarda: a luta é medida antes (porta.mede), e vem o pior que ele vence em tantas vezes sem morrer em mais que tantas; se sozinho não chega, quem pediu fica ao lado dele. A mesa diz os dois números
VIGIA_SO = 0.50              # quem, sozinho, dá conta do que ronda a casa em tantas vezes (a conta rápida do motor) não pede companhia: a senhora de nível 29 não chama um menino para guardar o quintal
MUDA_PAPEIS = ('lavrador', 'ancião', 'aprendiz', 'caçador', 'mineiro', 'lenhador', 'coureiro', 'bardo', 'escriba', 'guarda', 'aventureiro')      # quem se muda de vila: ninguém de quem o lugar depende
FEIRA_PAPEIS = ('mercador', 'lavrador', 'coureiro', 'ferreiro', 'alquimista', 'taverneiro', 'mineiro', 'lenhador', 'caçador', 'curandeiro')      # quem vai à feira da vila vizinha, e volta...
FEIRA_VEZ, FEIRA_VOLTA = 0.35, (3, 6)      # ... tantos dias depois; e quantas vezes o motivo é este, havendo outro
FICA_PAPEIS = ('senhor', 'capitão', 'mestre de guilda', 'nobre')      # e quem não se perde no mato
MEDO_PASSO = 2              # quem tem medo de ficar: há uma frente no lugar neste passo ou acima

MAOS = {                    # a mão de cada um, para saber a que pedido ele serve (a luta: qualquer arma)
    'magia': ('arcano', 'encanto', 'pacto', 'fé', 'verde'), 'cura': ('cura', 'alquimia', 'fé', 'verde'), 'sombra': ('manha',), 'mato': ('caça', 'coleta', 'verde'), 'fala': ('comércio',),
}
SABE = {'mau_olhado': 'magia', 'marca': 'magia', 'doente': 'cura'}      # quem é Treinado (ENSINO_MAO) nesta mão não pede isto a ninguém: o curandeiro não chama outro para a febre, o mago lê a marca da própria porta
BERCO_MAO = {'forja': ('luta',), 'caça': ('mato',), 'guarda': ('luta',), 'mercador': ('fala',), 'templo': ('cura', 'magia'), 'nobre': ('luta', 'fala'), 'torre': ('magia',), 'bruxa': ('magia',),
             'druida': ('mato', 'magia'), 'botica': ('cura',), 'rua': ('sombra',)}      # e o berço soma 2 à mão que é a dele
CARISMA_FALA = 60           # quem tem Carisma ou Empatia nisto também é procurado para falar

NOITE = {'ratazana': (2, 3), 'javali': (1, 1), 'lobo': (1, 2), 'surucucu': (1, 1), 'urso': (1, 1)}      # o que vem do mato de noite, e quantos (de, a)
OBJETOS = ('a aliança da casa', 'o livro de rezas', 'a chave do baú', 'o retrato do casamento', 'a faca de um morto', 'o sino da porta', 'o dado de osso')      # o que se quer de volta: vale para quem pede, e para mais ninguém

# cada molde: a que mãos serve (e o peso), a paga de base, o prazo depois da resposta, os papéis que costumam pedir, o que se pede (depois de "Fulano pede"), e o que a pessoa lembra de quem fez
BATE = {
    'vigia':      dict(maos={'luta': 3, 'mato': 2, 'sombra': 1}, paga=14, prazo=4, papeis=('lavrador', 'taverneiro', 'mercador', 'senhor', 'coureiro'), titulo='a noite de guarda',
                       pede='uma noite de guarda: {feras} {de_onde} rondam a casa depois que escurece, e ninguém lá dentro dorme', lembra='guardou a minha casa uma noite inteira'),
    'acompanha':  dict(maos={'luta': 2, 'mato': 2, 'fala': 1}, todos=1, paga=4, prazo=5, papeis=(), titulo='a companhia na estrada',
                       pede='companhia na estrada até {destino}: {motivo}', lembra='andou a estrada comigo'),
    'fera':       dict(maos={'mato': 3, 'luta': 2}, paga=0, prazo=6, papeis=('lavrador', 'caçador', 'ancião', 'taverneiro', 'senhor'), titulo='a fera que não larga a casa',
                       pede='que você mate {feras} {onde_mato}: {porque}', lembra='matou o que rondava a minha casa'),
    'mau_olhado': dict(maos={'magia': 3}, paga=13, prazo=4, papeis=(), titulo='o mau-olhado',
                       pede='que você tire um mau-olhado: há dias não come nem dorme, e ninguém sabe de onde veio', lembra='tirou o peso de cima de mim'),
    'casa':       dict(maos={'magia': 3, 'cura': 1}, paga=14, prazo=5, papeis=('ancião', 'taverneiro', 'lavrador', 'sacerdote'), titulo='a casa que não dorme',
                       pede='que você fale com a casa de {morto}: desde o enterro, ninguém dorme lá dentro', lembra='fez a casa voltar a dormir'),
    'perdido':    dict(maos={'mato': 3, 'magia': 1, 'cura': 1, 'sombra': 1}, todos=1, paga=16, prazo=3, papeis=(), titulo='quem não voltou do mato',
                       pede='ajuda para achar {alvo}, {laco}: saiu para {o_mato} e não voltou', lembra='trouxe {alvo} de volta'),
    'marca':      dict(maos={'magia': 3, 'sombra': 1}, paga=13, prazo=5, papeis=(), titulo='a marca na porta',
                       pede='que você leia a marca que riscaram na porta de noite: ninguém daqui sabe o que ela quer dizer', lembra='leu a marca da minha porta'),
    'doente':     dict(maos={'cura': 4}, paga=13, prazo=4, papeis=(), titulo='a febre',
                       pede='que você veja {alvo}, {laco}: a febre não larga, e já não levanta', lembra='tirou a febre de {alvo}'),
    'volta':      dict(maos={'sombra': 3, 'fala': 2}, paga=11, prazo=5, papeis=(), titulo='o que ficou na casa errada',
                       pede='que você traga de volta {objeto}: está com {alvo}, que diz que não está', lembra='trouxe de volta {objeto}'),
    'quem_foi':   dict(maos={'sombra': 3, 'fala': 2, 'magia': 1}, paga=13, prazo=6, papeis=(), titulo='quem abriu a casa',
                       pede='que você descubra quem entrou na casa: levaram {valor} de prata, e ninguém viu nada', lembra='descobriu quem me roubou'),
    'divida':     dict(maos={'fala': 3, 'sombra': 1, 'luta': 1}, paga=0, prazo=6, papeis=('mercador', 'taverneiro', 'curandeiro', 'ferreiro', 'alquimista'), titulo='a dívida velha',
                       pede='que você cobre {alvo}: deve {valor} de prata, e ri de quem pede', lembra='cobrou o que me deviam, e entregou'),
    'luto':       dict(maos={'cura': 1, 'fala': 1, 'magia': 1}, todos=1, paga=6, prazo=4, papeis=('sacerdote', 'ancião'), titulo='a palavra que faltou',
                       pede='uma palavra na cova de {morto}: enterraram o corpo, e até hoje ninguém disse nada', lembra='falou por {morto} quando ninguém falava'),
}
DIVIDA = (0.20, 0.40)       # a dívida: esta fração do que o devedor tem de verdade; quem cobra fica com DIVIDA_PARTE dela
DIVIDA_PARTE = 0.25
DIVIDA_MAX = 80             # ... e a dívida nunca passa disto: o mais rico da vila tem mais de mil de prata, e quem cobra pode ficar com ela (sem teto, um bloco de conversa valia 500)
CALA_PARTE = 0.30           # quem descobre o ladrão e cala leva esta fração do que ele levou (da bolsa dele)
FURTO_DIAS = 21             # o furto que se investiga: um de verdade, dos últimos tantos dias
FERA_PAGA = 1.25            # a fera que não larga a casa paga isto vezes a cabeça do quadro

# o teste de cada molde: (atributos: o melhor dos dois), a mão que soma, os blocos, os feitiços que servem. '' é o jeito de sempre (`porta.py faz`); os outros têm nome (`porta.py faz fala`)
TESTE = {
    'mau_olhado': {'': dict(atr=('Vontade', 'Afinidade'), maos=('pacto', 'fé', 'verde', 'arcano', 'encanto'), blocos=1, feiticos=('bênção', 'aquietar', 'mau-olhado', 'benzedura', 'luz'))},
    'casa':       {'': dict(atr=('Vontade', 'Empatia'), maos=('fé', 'pacto', 'verde', 'arcano', 'encanto'), blocos=2, feiticos=('luz', 'bênção', 'aquietar'))},
    'perdido':    {'': dict(atr=('Percepção',), maos=('caça', 'coleta', 'verde', 'manha'), blocos=2, feiticos=('achar',))},
    'marca':      {'': dict(atr=('Inteligência', 'Percepção'), maos=('arcano', 'encanto', 'pacto', 'fé', 'manha'), blocos=1, feiticos=('achar', 'vigiar'))},
    'doente':     {'': dict(atr=('Sabedoria', 'Afinidade'), maos=('cura', 'alquimia', 'fé', 'verde'), blocos=1, feiticos=('cura', 'benzedura', 'bênção'))},
    'volta':      {'': dict(atr=('Agilidade',), maos=('manha',), blocos=1, feiticos=(), diz='às escondidas'), 'fala': dict(atr=('Carisma', 'Empatia'), maos=('comércio',), blocos=1, feiticos=(), diz='pela porta da frente')},
    'quem_foi':   {'': dict(atr=('Percepção', 'Astúcia'), maos=('manha', 'caça', 'arcano'), blocos=2, feiticos=('achar',))},
    'divida':     {'': dict(atr=('Carisma', 'Empatia'), maos=('comércio',), blocos=1, feiticos=(), diz='na conversa'), 'aperta': dict(atr=('Força', 'Vontade'), maos=('luta',), blocos=1, feiticos=(), diz='pelo medo', duro=4)},
    'luto':       {'': dict(atr=('Empatia', 'Carisma'), maos=('fé', 'cura', 'comércio'), blocos=1, feiticos=())},
}
PERDIDO_DIA = 2             # quem está perdido fica mais difícil de achar: isto por dia, e por busca que falhou
SEGUE = ('mau_olhado', 'casa', 'marca', 'volta', 'divida')      # nestes, falhar não encerra a história: um ou dois dias depois ela acaba como acabaria sem ele
SEM = {                     # o que acontece sem ele (o dado do mundo): perdido e doente morrem nesta fração das vezes; a estrada, a frente, a casa e a fera cobram nestas
    'perdido': 0.50, 'doente': 0.40, 'estrada_rouba': 0.18, 'estrada_mata': 0.12, 'marca': 0.35, 'casa': 0.60, 'fera': 0.35}
COMIDA_FERA = (20, 60)      # a comida que a fera estraga na casa de quem ficou sem ajuda (sai do celeiro do lugar)
