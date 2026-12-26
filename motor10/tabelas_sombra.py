"""tabelas_sombra.py, MOTOR 10, A SOMBRA: todos os números da masmorra do ladino, do furto na vila e do dia de quem não tem prata (a regra mora no sombra.py).

  1. O GESTO ESCONDIDO na masmorra: abrir, procurar, desarmar, pegar e contornar com gente na sala, sem que ela veja
  2. A MÃO NA BOLSA: o furto na vila (a base dele, o 20 + a Percepção, o 1d6, o triplo e os 3 dias, segue no tabelas_manha.FURTO)
  3. SEM PRATA: o recado, o olheiro e o achado
  4. AS PALAVRAS que cada comando da masmorra e da mão na bolsa conhece (a que ele não conhece recusa, em vez de sumir calada)
Mudar a sombra é mudar esta página e rodar `provas_sombra.py` (e o `provas_manha.py`, que guarda a renda do furto). Esta página não importa nada.
"""

# ---------- 1. o gesto escondido (na masmorra, com o grupo na sala sem ser visto) ----------
GESTO = -4              # cada gesto é um teste de andar escondido de quem mexe (o grupo todo, para contornar), com isto a mais contra ele
GESTO_MAIS = -4         # e mais isto por gesto que a sala já sentiu: o silêncio se gasta, e quem quer levar tudo acorda todos
GESTO_ESFRIA = 1        # a sala esquece um gesto por dia (sair e voltar no mesmo dia não zera a conta)
GESTO_FUNDO = -4        # por degrau da categoria da sala acima do Comum: quem mora mais fundo tem o ouvido mais fino
GESTO_CHEFE = -10       # com o chefe de pé na sala: ele não dorme em cima do que é dele
GESTO_PECA = -4         # por degrau que a PEÇA vale acima da sala (a peça Única numa cripta Comum: −16): a que vale mais é a que eles vigiam, e a mesa diz a chance dela à parte
GESTO_ALARME = 1        # falhou: quem mora na sala acorda, e o barulho soma isto no alarme da masmorra
PUNHADO_PRATA = 40      # escondido, cada `pegar` leva o que a mão leva calada: até isto de prata...
PUNHADO_BENS = 2        # ...e até isto de cada bem; ou UMA peça (sem prata nem bens à vista, ou quando se diz qual)
PECAS_DIZ = 4           # quantas peças da sala a linha do escondido lista pelo id
FRENTE_PV = 1.15        # a boca da escada: se alguém do grupo tem tantas vezes o PV de quem ficaria na frente, a tela diz a ordem de marcha que o põe ali
# o que quem segura a boca não usa por conta própria, porque o tira do lugar (o jogador, com a ordem dele, usa o que quiser)
BOCA_TIRA = ('anda', 'recua', 'atravessa')      # a única com um destes números...
BOCA_TIRA_DITAS = ('salto_da_vara', 'montar_bravo', 'onde_a_seta_cai')      # ... e as que mudam de casa sem ter nenhum deles
BOCA_TIRA_ARTE = ('recua', 'passa')             # a Arte com um destes (a que atira andando para trás é o passo do atirador, e fica)

# ---------- 2. a mão na bolsa ----------
FURTO_HORAS = (2, 3, 4)     # só de dia (o bloco das 8h, o das 12h e o das 16h): de noite a bolsa está em casa, atrás da porta
FURTO_GUARDA = ('guarda', 'mercador', 'capitão')      # quem conta moeda ou vigia por ofício: +4 (tabelas_manha.FURTO['guarda'])
ALERTA = 3              # cada furto que passa (e cada flagrante) soma isto ao número de TODO furto naquela vila...
ALERTA_DIAS = 7         # ...por tantos dias (o alerta é da vila, não da vítima)
ALERTA_HOJE = 3         # ...e, no próprio dia, mais isto por furto: a praça ainda procura quem foi (a mão que tenta três vezes no mesmo dia paga por isso)
ALERTA_GRANDE = (15, 2) # o furto de tanto de prata para cima corre a vila mais depressa: soma mais isto
FURTO_GORDA = (200, 4, 1.5)      # a bolsa de tanto para cima: tanto mais difícil (o dono sabe o que leva), e a mão sai com tantas vezes a prata
FURTO_MAGRA = 10        # abaixo disto, a bolsa é magra (a mão leva o que houver)
FURTO_DESCONFIA = (-2, 4)        # quem tem de você esta opinião ou pior segura a bolsa: tanto mais difícil
FURTO_PEGO = dict(vitima=-2, vitima_fraqueza=-3, guarda=-2, vila=-1)      # o que cada um lembra de quem foi pego (a fraqueza é a das classes da manha: "quem o pega lembra −3, não −2")
MULTAS = 2              # a guarda de cada vila aceita a multa tantas vezes; daí em diante, ali, só o cepo
ALCUNHA_FLAGRA = 2      # do segundo flagrante em diante (ou do primeiro cepo, que é na praça) a alcunha de Mão-Leve corre a estrada
CEPO_DORME = (5, 0)     # os blocos em que se dorme no cepo (no chão, mal)
CEPO_COME = 3           # o bloco da refeição do cepo (uma por dia, a pão e água, do celeiro da vila; se ele está vazio, da carga de quem está preso)
CEPO_FOME = 6           # com esta fome ou mais, o pão vem na hora: a vila prende, e não mata ninguém de fome na praça
JUNTOS = {'odeia ': 'odeiam ', 'não gosta ': 'não gostam ', 'desconfia ': 'desconfiam ', 'não tem ': 'não têm ', 'gosta ': 'gostam ', 'confia ': 'confiam ', 'faria ': 'fariam '}      # a linha da praça junta fala de muitos (tabelas_regiao.OPINIAO_DIZ no plural)
LISTA = 6               # quantas bolsas o `manha.py furtar` lista (as que mais rendem, contando a chance)

# ---------- 3. sem prata (um de cada por dia, 1 bloco cada) ----------
POBRE = 5               # com menos que isto de prata, a mesa lembra os três caminhos
PAGA_DE = 10            # quem paga o recado ou o olheiro (e quem perde a moeda do achado) tem pelo menos isto na bolsa
RECADO = 2              # o recado (o caminho honesto): a paga do diarista, da bolsa de quem manda; conta na jornada do dia
RECADO_NUNCA = 0        # de madrugada ninguém manda recado
RECADO_LEMBRA = 1       # quem mandou lembra (uma vez por pessoa)
RECADO_DIZ = ('leva um bilhete fechado de {a} a {b}', 'leva um embrulho de {a} à porta de {b} e volta com a resposta', 'busca com {b} o que {a} esqueceu lá', 'avisa {b} de que {a} espera até a noite',
              'carrega um cesto de {a} até {b}, sem perguntar o que há dentro', 'acha {b} na rua e traz até {a}')
OLHEIRO = 3             # o olheiro (o caminho torto): vigiar a rua para quem não quer ser visto, da bolsa dele; conta na jornada do dia
OLHEIRO_CD = 29         # o teste: 2d20 + Percepção + manha, contra isto mais o degrau da régua nova (tabelas.cd)
OLHEIRO_PEGO = -1       # falhou por 5 ou mais: a guarda o viu, e lembra; e o alerta da vila sobe como num furto
OLHEIRO_DIZ = ('vigia a esquina enquanto {a} fala baixo com quem não devia', 'assobia se a guarda dobrar a rua: {a} está numa porta que não é a dele', 'conta as rondas da guarda e diz a {a} quanto tempo há entre uma e outra',
               'senta na soleira e tosse quando alguém chega, e {a} faz o resto lá dentro')
ACHADO = 3              # o achado: 1d3 de prata caída da bolsa de alguém com nome (não é paga: não conta na jornada)
ACHADO_CD = 26          # o teste: 2d20 + Percepção + manha, contra isto mais o degrau da régua nova
ACHADO_DIZ = ('debaixo da banca onde {a} parou', 'entre as pedras da fonte, onde {a} se abaixou para beber', 'na lama do pátio, no rastro de {a}', 'na palha da estrebaria, onde {a} desmontou')
DEVOLVE = 1             # devolver a prata achada, no mesmo dia: o dono lembra (uma vez por pessoa)

# ---------- 4. as palavras da linha de comando ----------
# comando: (quantas palavras livres leva: a sala, a peça, o número; as palavras fixas que valem; as opções CHAVE=valor; como se escreve). quem=ID vale em todos. O que não está aqui confere sozinho.
PALAVRAS = {
    'masmorra': {
        'ver': (0, (), (), 'ver'), 'ir': (1, ('escondido',), (), 'ir SALA [escondido]'), 'escutar': (1, (), (), 'escutar SALA'), 'procurar': (0, (), (), 'procurar'),
        'abrir': (2, (), (), 'abrir SALA|guardado [gazua|chave|força]'), 'desarmar': (1, (), (), 'desarmar [N]'), 'contornar': (1, (), (), 'contornar [N|SALA]'), 'disparar': (1, (), (), 'disparar [N]'),
        'atacar': (0, ('passagem', 'quebra'), ('inicio',), 'atacar [inicio=longe|perto|colado] [passagem [quebra]]'), 'esperar': (0, (), (), 'esperar'), 'recuar': (0, ('quebra',), (), 'recuar [quebra]'),
        'pegar': (1, (), (), 'pegar [tudo|prata|ITEM]'), 'punhado': (0, (), (), 'punhado'), 'descansar': (1, (), ('vigia',), 'descansar N [vigia=ID]'), 'ordem': (1, (), (), 'ordem ID,ID,...'),
        'luz': (1, (), ('quem_luz',), 'luz tocha|feitiço|nada'), 'voltar': (0, (), (), 'voltar'), 'sair': (0, (), (), 'sair'),
        'descer': (1, ('porta', 'escondido'), ('com', 'ordem', 'luz', 'quem_luz', 'porta', 'boca'), 'descer [MASMORRA] [boca=K] [escondido] [com=ID,ID] [ordem=ID,ID,...] [luz=tocha|feitiço|nada] [quem_luz=ID]')},      # (variedade) boca
    'manha': dict({k: (0, (), (), k) for k in ('multa', 'cepo', 'recado', 'olheiro', 'achado', 'devolve')}, furtar=(9, ('ver',), (), 'furtar [NOME] [ver]'))}
