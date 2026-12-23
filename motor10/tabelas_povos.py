"""tabelas_povos.py — MOTOR 10: TODOS os números dos povos do personagem (capítulo 19; a etapa 4b e a etapa do Dia 310: projeto/etapa_310/DESENHO.md, seção 4).

A LEI (o jogador, Dia 310: "por que só pega humano e coloca forja? fica a mesma coisa. Cada coisa tem que ter uma vantagem muito grande e uma desvantagem muito grande"):
cada povo é claramente O MELHOR numa coisa e claramente O PIOR noutra, e nenhum é o melhor escolhido para tudo. A lei velha (a soma dos atributos igual à do humano, e nenhum
povo acima do Grande Dom) saiu. Ficam: a arma uma categoria acima ainda decide, contra qualquer povo; e, de peças iguais, nenhum duelo contra o humano passa de 68% nem cai de 30%.
O NÚCLEO DO MOTOR LÊ ESTA PÁGINA DIRETO (o gravador, o lutador, o talento, a luta, o gerador do mundo): os campos de POVOS e os números ESCURO e VENENO. Quem soma o que o povo dá
fora dos atributos é um ponto só, `povos.mod(p, gancho, ...)`, que lê o campo `ganchos`. Mudar um povo é mudar esta página e rodar `provas_povos.py` (o `provas_mundo.py` também o roda).

COMO OS NÚMEROS FORAM AFINADOS (provas_povos.py: PO1, PO2, PO9 e PO10; medido nos dois pesos do atributo, o ÷ 10 e o novo, `tabelas.PESO_NOVO`):
  o duelo contra o humano de peças iguais (espada, adaga, arco; níveis 5, 20 e 50; 1.200 lutas por linha): anão de 46 a 61%, elfo de 33 a 63%, meio-orc de 52 a 67%, pequenino de 32 a
  58%, gnomo de 32 a 49%. O Vigor pesa ponto a ponto (o PV); a Força e a Agilidade, aos degraus de 10. Com o elfo em Vigor −12, ele e o gnomo quase empatavam no menor PV: ficou em −15.
  o tiro do elfo (+3 e +20%): 58 a 60% no arco; com +1 no acerto, o do contrato, o arqueiro elfo perdia do humano. No arco com a peça do rival uma acima, ele cai a 25%: a arma decide.
  a fúria do meio-orc (+2 e +20%, de perto): 59 a 63% nas armas de peso; com +1 e +10%, o do contrato, 52 a 57%.
  a obra de metal do anão (+4 por parte): 84% onde o segundo, o pequenino (a Sorte pesa no Acaso), tem 63%; com +2, a Agilidade −15 lhe comia a vantagem.
  a fuga e o andar escondido (+8), a gazua (+10), a coleta do anão (+12) e a do gnomo (−6): com o peso novo do atributo, os 15 de Agilidade do elfo e os 20 de Força do meio-orc valem de
  8 a 11 num teste; com os +4 do contrato, quem não tem o dom encostava em quem tem.
  a arma pesada (o malho) na mão do elfo, do pequenino e do gnomo: de 17 a 31% contra o humano, fora da faixa de propósito: é a desvantagem deles.
"""

# ---------- os povos ----------
# mods: o que soma em cada um dos seis atributos da luta · mods_novos: o mesmo nos seis novos (à parte: os novos se rolam ao nascer, atributos.novos) · tracos: a lista fechada
# (tabelas.TRACOS_POVO) · coragem: soma no teste de coragem · corpo: 'gente' ou 'miúdo' (a armadura é feita para o corpo) · fortes: os CAMINHOS FORTES (o dado do talento rola
# tabelas_talento.FORTE vezes a mais e vale o melhor; nunca sai Lerdo nem Negado) · contra: o caminho em que o dado rola TENDENCIA vezes a mais e vale o pior · vida: (adulto aos,
# velho aos, o máximo; NUNCA baixar o máximo: há gente viva) · frase: o que o jogador lê primeiro · vantagem e desvantagem: (o nome, o que é), a oferta do nascimento
# ganchos: o que o povo soma fora dos atributos (povos.mod): um número, ou {qualidade: número}:
#   obra {metal}: em CADA uma das três partes de trabalho da obra (Matéria, Processo e Técnica) · encanto: na soma do encanto · coleta {bem} · rastro · fuga · fala · opiniao (a de quem
#   o conhece, na fala e no ensino: um termo à parte) · preco (a fração a mais que a loja cobra) · manha {teste} · mana (a máxima) · conjura {tradição} · acerto {mão de arma} ·
#   furia (o acerto, a fração do dano, abaixo de que fração do PV) · peso_pesado (a Força a mais que a arma pesada pede) · xp e marcas (a fração a mais)
POVOS = {
    'humano':    dict(mods={}, mods_novos={}, tracos=[], coragem=0, corpo='gente', fortes=(), contra=None, vida=(16, 60, 90),
                      ganchos=dict(xp=0.25, marcas=0.25),
                      frase='o que aprende depressa, e aprende o que quiser',
                      vantagem=('A SEGUNDA INCLINAÇÃO E A PRESSA', 'escolhe dois caminhos (os outros povos, um só), e o segundo, qualquer um, vale como caminho forte'),
                      desvantagem=('NENHUM DOM DE SANGUE', 'nenhum atributo acima, nenhum traço, cego no escuro, e a vida curta')),
    'anão':      dict(mods=dict(Vigor=10, Vontade=10, Força=5, Agilidade=-15), mods_novos=dict(Carisma=-5), tracos=['vê no escuro', 'resiste a veneno'], coragem=0, corpo='gente',
                      fortes=('forja', 'coleta'), contra='verde', vida=(30, 200, 300),
                      ganchos=dict(obra={'metal': 4}, coleta={'metal': 12, 'erva': -4}, fuga=-4, conjura={'verde': -3}, manha={'achar_pedra': 2}),
                      frase='duro, teimoso e lento; o ferro lhe obedece, e do perigo ele não corre',
                      vantagem=('A FORJA E A MINA', ''),
                      desvantagem=('LENTO', 'a menor Agilidade de todos: age tarde e apanha mais')),
    'elfo':      dict(mods=dict(Agilidade=15, Percepção=15, Afinidade=5, Força=-15, Vigor=-15), mods_novos={}, tracos=['vê no escuro'], coragem=0, corpo='gente',
                      fortes=('tiro', 'verde'), contra='peso', vida=(80, 500, 800),
                      ganchos=dict(acerto={'tiro': 3}, dano={'tiro': 0.20}, rastro=4, manha={'achar': 2}),
                      frase='leve, de olho longo e de vida longa; acerta de longe, e quebra de perto',
                      vantagem=('O TIRO E O OLHO', 'a maior Agilidade e a maior Percepção de todos, e a vida mais longa'),
                      desvantagem=('FRÁGIL', 'o menor Vigor de todos (o PV), e pouca Força: a arma e a armadura pesadas lhe pesam')),
    'meio-orc':  dict(mods=dict(Força=20, Vigor=5, Afinidade=-10), mods_novos=dict(Inteligência=-10, Carisma=-15), tracos=['vê no escuro'], coragem=0, corpo='gente',
                      fortes=('peso', 'haste'), contra='encanto', vida=(14, 50, 75),
                      ganchos=dict(furia=(2, 0.20, 0.5), fala=-4, opiniao=-2, preco=0.10, encanto=-3, manha={'arrombar': 2}),
                      frase='forte como o pai orc, e mais perigoso quando sangra; ninguém confia nele',
                      vantagem=('A FORÇA E A FÚRIA', 'a maior Força de todos'),
                      desvantagem=('A GENTE DESCONFIA', 'o menor Carisma de todos')),
    'pequenino': dict(mods=dict(Agilidade=10, Vontade=5, Vigor=3, Percepção=3, Força=-20), mods_novos=dict(Sorte=15), tracos=[], coragem=4, corpo='miúdo',
                      fortes=('manha', 'comércio'), contra='haste', vida=(25, 80, 130),
                      ganchos=dict(manha={'escondido': 8}, fuga=8, peso_pesado=10),
                      frase='miúdo, sortudo e sem medo; ninguém o vê chegar, e ninguém o alcança',
                      vantagem=('SEM MEDO E SEM SER VISTO', 'a maior Sorte de todos'),
                      desvantagem=('MIÚDO', 'a menor Força de todos')),
    'gnomo':     dict(mods=dict(Afinidade=20, Agilidade=5, Força=-15, Vigor=-8), mods_novos=dict(Inteligência=10), tracos=['vê no escuro'], coragem=0, corpo='miúdo',
                      fortes=('encanto', 'arcano'), contra='peso', vida=(35, 250, 400),
                      ganchos=dict(encanto=3, mana=4, manha={'gazua': 10, 'desarmar': 10}, coleta={'metal': -6, 'madeira': -6}),
                      frase='miúdo, curioso e de mão fina; a runa e o mecanismo não têm segredo para ele',
                      vantagem=('O ENCANTO E O MECANISMO', 'a maior Afinidade de todos'),
                      desvantagem=('FRACO DE BRAÇO', 'pouco PV e pouca Força')),
}
HUMANO = 'humano'           # quem não tem o campo `povo` é humano (o save antigo, a gente de hoje): luta e trabalha como sempre, e não ganha o que o humano ESCRITO ganha (a pressa)
ATRIBUTO_MIN = 5            # o povo não deixa ninguém abaixo disto num atributo (a criança, o molde fraco)
CORPOS = ('gente', 'miúdo')
PLURAL = {'humano': 'humanos', 'anão': 'anões', 'elfo': 'elfos', 'meio-orc': 'meio-orcs', 'pequenino': 'pequeninos', 'gnomo': 'gnomos'}      # "do povo dos anões" (a mesa não sabe se é ele ou ela)
FORMAS = {'humano': ('humano', 'humana'), 'anão': ('anão', 'anã'), 'elfo': ('elfo', 'elfa'), 'meio-orc': ('meio-orc',), 'pequenino': ('pequenino', 'pequenina'), 'gnomo': ('gnomo', 'gnoma')}      # como o povo se diz no começo do "sobre"

# ---------- os traços do povo (a frase; os nomes moram no tabelas.TRACOS_POVO) ----------
TRACOS = {'vê no escuro': 'de perto, o escuro pesa só a metade, −2 no golpe e não −4; no tiro e no feitiço que voa, pesa inteiro; fora da luta, anda, procura, abre e desarma sem luz',
          'resiste a veneno': 'o veneno tira a metade por rodada'}
ESCURO = 0.5                # a fração do escuro (tabelas.TEMPO['escuro']) que ainda pesa no golpe de quem vê no escuro: a metade (o juízo da etapa)
ESCURO_TIRO = 1.0           # a fração do escuro que pesa no TIRO e no feitiço que voa de quem vê no escuro: inteiro (medido: com a metade, o arqueiro que vê no escuro vence
                            # o humano de 63 a 67% de noite). O luta.py e o magia.py passam a ler este número no lugar do ESCURO quando o golpe é de longe (pedido ao integrador)
VENENO = 0.5                # a fração do veneno (o que entra por rodada) que pesa em quem resiste a veneno

# ---------- o povo nos testes do ladino (os testes: tabelas_manha.TESTES; os números: o gancho `manha` de cada povo) ----------
MANHA = {pv: dict(r['ganchos']['manha']) for pv, r in POVOS.items() if r['ganchos'].get('manha')}
MANHA_TETO = 10             # o povo não soma (nem tira) mais que isto num teste (era 2: a etapa do Dia 310)
MANHA_DIZ = {'escondido': 'andar escondido', 'escutar': 'escutar', 'achar': 'achar a armadilha e a passagem escondida', 'achar_pedra': 'achar a armadilha e a passagem na pedra (cripta, mina, ruína)',
             'gazua': 'abrir fechadura', 'desarmar': 'desarmar armadilha', 'arrombar': 'arrombar', 'atencao': 'vigiar'}

# ---------- como se diz o que o povo soma (povos.diz_ganchos escreve a oferta, o `ver` e a mesa daqui: o texto nunca se afasta do número) ----------
# {s}: o número com o sinal · {n}: o número sem sinal · {p}: a fração em % · os ganchos com qualidade dizem-se por "gancho.qualidade" (o da manha, pelo MANHA_DIZ)
GANCHOS_DIZ = {
    'obra.metal': '{s} em cada uma das três partes de trabalho da obra de metal (a Matéria, o Processo e a Técnica)', 'encanto': '{s} na soma do encanto', 'mana': '{s} de Mana',
    'coleta.metal': '{s} ao tirar metal', 'coleta.madeira': '{s} ao tirar madeira', 'coleta.erva': '{s} ao colher erva', 'rastro': '{s} no rastro', 'fuga': '{s} ao fugir (do bicho e na estrada)',
    'fala': '{s} em todo pedido a gente de outro povo', 'opiniao': 'a opinião de quem o conhece vale {n} a menos no pedido e no ensino, até zero (entre os seus, não)', 'preco': 'a loja cobra {p} a mais dele',      # (a revisão do Dia 310) o que a oferta diz é o que a conta cobra: o estranho, só o do pedido; quem o conhece, os dois; um dos seus, nenhum
    'conjura.verde': '{s} na Conjuração do verde', 'acerto.tiro': '{s} no acerto do arco e da besta', 'dano.tiro': '+{p} no dano do arco e da besta',
    'peso_pesado': 'a arma pesada (o machado, o montante, a alabarda, o martelo, o malho) lhe pede {n} de Força a mais', 'xp': 'a experiência rende {p} a mais', 'marcas': 'as marcas de habilidade rendem {p} a mais',
}
FURIA_DIZ = 'ferido abaixo de {q} do PV, +{a} no acerto e +{p} no dano de perto (a fúria)'
RUIM = ('preco', 'peso_pesado')      # os ganchos em que o número para cima é desvantagem

# ---------- a idade de quem nasce agora (o personagem): a de adulto do povo mais um dado ----------
IDADE_DADO = 10             # o personagem nasce com a idade de adulto do povo mais 1d10 anos (o dado do mundo: idade|PESSOA)

# ---------- a gente do mundo (proposta para o gerador da região, etapa 7: aqui é chute) ----------
# {lugar: {povo: fração}}; a loja de cada lugar põe na prateleira as armaduras dos corpos da gente dele, na proporção
GENTE = {
    'capital':          {'humano': 0.80, 'anão': 0.06, 'elfo': 0.03, 'meio-orc': 0.04, 'pequenino': 0.05, 'gnomo': 0.02},
    'cidade':           {'humano': 0.85, 'anão': 0.05, 'elfo': 0.02, 'meio-orc': 0.03, 'pequenino': 0.04, 'gnomo': 0.01},
    'cidade da serra':  {'humano': 0.25, 'anão': 0.65, 'meio-orc': 0.02, 'pequenino': 0.03, 'gnomo': 0.05},
    'vila da floresta': {'humano': 0.30, 'elfo': 0.65, 'pequenino': 0.05},
    'vila':             {'humano': 0.80, 'anão': 0.02, 'elfo': 0.01, 'meio-orc': 0.02, 'pequenino': 0.14, 'gnomo': 0.01},
    'fronteira orc':    {'humano': 0.70, 'anão': 0.03, 'meio-orc': 0.25, 'pequenino': 0.02},
    'tocas da colina':  {'humano': 0.20, 'anão': 0.10, 'pequenino': 0.10, 'gnomo': 0.60},
    'rivais':           {'humano': 0.70, 'anão': 0.10, 'elfo': 0.08, 'meio-orc': 0.06, 'pequenino': 0.04, 'gnomo': 0.02},
}

# ---------- a vila de teste (povos.na_vila: acrescenta, só por eventos "gera") ----------
# a gente de Pedra Rasa · a gente de outros povos: (id, nome, povo, idade, sobre, nível, molde, grau de ofício, maestria, prata, as peças: (tipo, família ou material, categoria, cobre, uso))
# · a prateleira: as armaduras miúdas Comuns (tipo, material, categoria, cobre)
VILA = dict(
    povos={'humano': 0.88, 'pequenino': 0.08, 'anão': 0.02, 'meio-orc': 0.02},
    gente=[
        ('durva', 'Durva', 'anão', 112, 'anã, ferreira de passagem; forja e conserta, e vai junto se a chamam', 34, 'guerreiro', 'oficial', {'forja': 4, 'martelo': 4}, 40,
         [('arma', 'martelo', 1, None, 'arma'), ('armadura', 'couro', 1, None, 'veste')]),
        ('brasco', 'Brasco', 'meio-orc', 31, 'meio-orc, guarda de caravana de passagem; viu o que o dragão deixou em Vau Seco', 26, 'guerreiro', 'diarista', {'malho': 4}, 30,
         [('arma', 'malho', 0, None, 'arma'), ('armadura', 'malha', 0, None, 'veste')]),
        ('ilvena', 'Ilvena', 'elfo', 240, 'elfa, caçadora de passagem; segue rastro de noite', 38, 'arqueiro', 'aprendiz', {'arco': 4, 'caça': 4, 'adaga': 2}, 25,
         [('arma', 'arco', 1, None, 'arma'), ('arma', 'adaga', 0, None, 'arma2'), ('armadura', 'couro', 1, None, 'veste')]),
        ('nena', 'Nena Ramalho', 'pequenino', 44, 'pequenina, faz o pão da pousada; mora na vila', 9, 'comum', 'aprendiz', {'coleta': 2}, 12, []),
    ],
    loja=[('armadura', 'couro', 0, None), ('armadura', 'malha', 0, None), ('armadura', 'malha', 0, ['cabeça'])],
)
