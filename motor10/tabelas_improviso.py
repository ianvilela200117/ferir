"""tabelas_improviso.py — MOTOR 10: OS NÚMEROS DA MAGIA DE IMPROVISO (a equipe do Dia 310, frente CÉU). A regra mora no improviso.py.

A CHANCE (2d20 + metade dos dados do atributo da tradição + a Conjuração, como o rito e a praga), de quem acabou de nascer, de corpo inteiro (a prova confere a tabela; uns pontos a mais ou a menos
conforme a Inteligência e a Sabedoria com que se nasce):
                                             o truque dele 19   miúdo 23   médio 27   grande 31   o que alguém esconde 37
  o guarda e o caçador que sabem acender          44%              .          .           .               .          (Inteligência 49)
  o ferreiro que sabe acender                     75%              .          .           .               .          (Inteligência 59)
  a bruxa (pacto, Afinidade 55)                   86%             74%        57%         40%             20%
  o druida (verde, Percepção 60)                  92%             82%        68%         50%             28%         (Sabedoria 55)
  o mago da Torre (arcano, Afinidade 70)          96%             89%        78%         63%             38%         (Inteligência 59)
  o noviço do templo (fé, Vontade 75)             98%             92%        82%         68%             42%         (Sabedoria 55)
O PREÇO é a Mana (que faz falta na luta), uma vez por bloco e três por dia, e o retrochoque de quem falha feio. O GANHO vale um teste e some.
O TRUQUE CONTRA 19 é decisão da obra: contra 23, o guarda que sabe acender tinha 29%, e 34% de levar o retrochoque: ninguém tentaria. A mão que já sabe o gesto tem cara ou coroa.
"""

# ---------- AS COISAS ----------
COISAS = {                  # o que cada tradição mexe (a tradição da pessoa, e a de cada feitiço de grau 1 para cima que ela sabe)
    'arcano': ('fogo', 'luz', 'ferro', 'ar'),
    'verde': ('planta', 'bicho', 'água', 'terra'),
    'fé': ('corpo', 'medo', 'palavra', 'mortos'),
    'pacto': ('sombra', 'sono', 'sangue', 'osso'),
}
DO_TRUQUE = dict(acender='fogo', luz='luz', benzedura='corpo', conservar='planta', remendar='ferro', aquietar='bicho', limpar='água', achar='terra', vigiar='sono')      # quem só sabe um truque mexe na coisa dele, e só no miúdo
COISA_DIZ = dict(fogo='o fogo', luz='a luz', ferro='o ferro', ar='o ar', planta='a planta', bicho='o bicho', água='a água', terra='a terra', corpo='o corpo', medo='o medo', palavra='a palavra',
                 mortos='os mortos', sombra='a sombra', sono='o sono', sangue='o sangue', osso='o osso')

# ---------- OS TAMANHOS ----------
TAMANHOS = {                # contra quanto se rola, a Mana, o que soma no teste, e o que alcança
    'miúdo':  dict(contra=23, mana=1, soma=4, alcanca='o que cabe na mão'),
    'médio':  dict(contra=27, mana=2, soma=6, alcanca='uma pessoa, uma porta'),
    'grande': dict(contra=31, mana=4, soma=0, alcanca='uma sala, um bando'),
}
TRUQUE_CONTRA = 19          # o MIÚDO com a coisa de um truque que a pessoa sabe (a mão já conhece o gesto): é o que põe o improviso na mão do ferreiro e do guarda, que mal têm Conjuração
VONTADE = 37                # o grande contra a vontade de alguém (o que uma pessoa esconde)
NO_DIA = 3                  # quantos por dia, de quem faz e de quem recebe (e um por bloco)
VALE = 1                    # o ganho vale no bloco em que foi feito e em mais este tanto (a masmorra e a caçada passam o bloco antes de rolar)
TETO = 8                    # o que se soma num teste não passa disto (o teto de sempre: tabelas_habilidades.FALA_HAB_TETO, tabelas_efeitos.FIXO_TETO)
RETRO = dict(por=10, pena=-4, foco=1)      # o RETROCHOQUE: falhar por 10 ou mais, ou dois 1 no dado: o foco perde 1 de durabilidade, e o próximo teste dele leva −4

# ---------- PARA QUE SERVE ----------
TESTES = ('teste', 'fala', 'fuga', 'escondido', 'escutar', 'achar', 'gazua', 'desarmar', 'arrombar')      # o miúdo e o médio somam num destes, uma vez
TESTE_DIZ = dict(teste='no próximo teste da cena (`teste.py`)', fala='no próximo pedido (`fala.py`; o preço não)', fuga='na próxima fuga (na estrada ou do bicho)', escondido='no próximo andar escondido', escutar='no próximo escutar à porta',
                 achar='na próxima procura (na sala da masmorra ou no `teste.py`; o rastro da caça, não)', gazua='na próxima fechadura com a gazua ou o grampo', desarmar='na próxima armadilha a desarmar', arrombar='no próximo arrombar')
TESTE_PALAVRA = dict(       # o `teste.py` leva também o que foi preparado para um destes, se o nome do teste diz que é ele ("passar escondido pelo guarda"). Sem acento, no meio da palavra
    escondido=('escond', 'sem ser vist', 'furtiv', 'sorrateir'), escutar=('escut', 'ouvir'), achar=('procur', 'achar', 'vasculh', 'revist'), gazua=('gazua', 'fechadura', 'cadeado'), desarmar=('desarm',),
    arrombar=('arromb',), fuga=('fug', 'escapar'), fala=('convenc', 'persuad', 'pedir', 'mentir', 'intimid'))
PARA_OUTRO = {              # o PARA dito de outro jeito
    'esconder': 'escondido', 'esconder-se': 'escondido', 'furtivo': 'escondido', 'ouvir': 'escutar', 'procurar': 'achar', 'procura': 'achar', 'fechadura': 'gazua', 'cadeado': 'gazua', 'armadilha': 'desarmar', 'arromba': 'arrombar',
    'fugir': 'fuga', 'falar': 'fala', 'pedir': 'fala', 'pedido': 'fala', 'verdade': 'fato', 'nevoa': 'neblina', 'claro': 'limpo', 'testes': 'teste',
}
ESTORVOS = {                # o médio também tira um estorvo da cena, neste bloco e no seguinte: (as coisas que o tiram)
    'frio': ('fogo', 'corpo', 'sangue', 'bicho'),
    'escuro': ('fogo', 'luz'),
    'fumaça': ('ar', 'água', 'planta'),
    'barulho': ('ar', 'terra', 'palavra', 'sombra', 'sono'),
}
CAMPOS = {                  # o grande muda o começo da próxima luta: (as coisas que o fazem). A neblina e a lama têm o prazo das do céu (tabelas_ceu.FREIO)
    'neblina': ('ar', 'água', 'sombra', 'mortos'),
    'lama': ('terra', 'água', 'osso'),
    'luz': ('fogo', 'luz', 'palavra'),
    'limpo': ('ar', 'água'),
}
CAMPO_DIZ = dict(neblina='com a neblina nas duas primeiras rodadas', lama='com o chão em lama (de perto, da 2ª rodada em diante)', luz='com luz: o escuro não pesa em ninguém',
                 limpo='de tempo bom: sem chuva, vento, neblina, lama nem calor')
# e o grande `fato`: uma verdade sobre o que a coisa viu ou sente, que o Mestre tem de dar

# ---------- O QUE O IMPROVISO NÃO FAZ ----------
# (o motivo, as palavras que o dizem no pedido): sem acento, no começo da palavra; com o ponto no fim, a palavra inteira. Pega o que se quer GANHAR, e o Mestre diz de outro jeito se não era isso
RECUSA = (
    ('prata não se improvisa: ela muda de mão, nunca nasce', ('prata.', 'pratas.', 'moeda', 'ouro.', 'dinheiro', 'tesouro')),
    ('matéria não se improvisa: colhe-se, compra-se ou tira-se da mina', ('materia.', 'materias.', 'minerio', 'lingote', 'essencia.', 'essencias.', 'peconha')),
    ('peça não se improvisa: faz-se na bancada, e conserta-se nela', ('forjar', 'forje', 'forja uma', 'forja um ', 'forja a ', 'fabrica', 'consert', 'afiar a ', 'afia a ', 'amola', 'temperar.', 'tempera a ', 'encantar.', 'encanta a ', 'gravar', 'na obra.', 'da obra.', 'a obra.', 'obra-prima')),
    ('comida não se improvisa (o truque de aquietar tira a fome; o de conservar guarda a comida)', ('comida', 'de comer.', 'para comer.', 'pao.', 'paes.', 'mata a fome', 'matar a fome', 'refeicao')),
    ('ferida e PV não se improvisam (a cura é feitiço; tratar e a benzedura fazem o resto)', ('cura.', 'curar', 'curando', 'ferida', 'ferimento', 'sarar', 'sarando', 'cicatriza', 'estanca', 'pv.')),
    ('preço não se improvisa: regateia-se (`fala.py regateia`)', ('preco', 'desconto', 'vender', 'vende.', 'a venda.', 'vendas.', 'comprar.', 'regate', 'barganh', 'mais barato')),
    ('o estudo e a cópia não se improvisam: pedem os blocos deles', ('estuda', 'estudo', 'copiar', 'copia.', 'copias.', 'aprender', 'aprende.', 'treina', 'treino')),
)
PARA_RECUSA = {             # e o que não se aceita como PARA (o número é o da linha de cima que diz o motivo)
    'prata': 0, 'moeda': 0, 'ouro': 0, 'dinheiro': 0, 'materia': 1, 'coleta': 1, 'colher': 1, 'caca': 1, 'metal': 1, 'erva': 1, 'couro': 1, 'peca': 2, 'forja': 2, 'obra': 2, 'oficio': 2, 'bancada': 2, 'encanto': 2,
    'comida': 3, 'fome': 3, 'cura': 4, 'curar': 4, 'ferida': 4, 'pv': 4, 'preco': 5, 'venda': 5, 'compra': 5, 'regateio': 5, 'negocio': 5, 'estudo': 6, 'estudar': 6, 'copia': 6, 'treino': 6,
}
