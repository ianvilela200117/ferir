#!/usr/bin/env python3
"""tabelas_forja_outros.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 4 (parte 3): OS OUTROS OFÍCIOS E AS MESMAS MÃOS. Só dados e texto; a conta é forja_outros.py.

AS CINCO PERGUNTAS (DESENHO §0):
  1. Faz de diferente? Escolhe a flecha antes de puxar, bebe a voz de outra peça, bate um tambor, desarma a mesa com uma panela, manda outro fazer e espera.
  2. Quando é ruim? Tudo gasta matéria de nome; o gole deixa ressaca (com as vestes no jogo); a borra do jarro estoura, a do rio desce até alguém; a trégua guarda o assassino também; o artesão tem mania e às vezes não devolve.
  3. Quem mais quer? O povoado de baixo do rio, o guarda que anda com bainha, a gente armada de gole e flecha, o ladrão na casa do artesão.
  4. Combina e briga? A essência é a mesma da arma e do corpo (essencias.no_corpo); a do golpe toma o lugar da do arco.
  5. Que história conta? "O coureiro assinou por dentro, e três anos depois a guarda achou o sinal na bainha do morto."
"""

# k -> nome, ofício, matéria que serve (base), banca, mão do nível 1 e 2, o que se gasta de comum (bem: n, na categoria da matéria; 'c0' é a categoria Comum)
OUTROS = {
    'flechas': dict(nome='o Molho de Nome', of='forja', base=('madeira', 'osso', 'metal'), comum=dict(madeira=2, metal=1), rende=6, regra='6 flechas que falam a essência da matéria no lugar da do arco, um golpe cada'),
    'gole': dict(nome='o Gole Emprestado', of='alquimia', base=('erva', 'peçonha'), comum=dict(erva=2), rende=2, regra='o corpo tem a essência até o fim da luta, como voz de empréstimo'),
    'bainha': dict(nome='a Bainha que Fala', of='couro', base=('couro', 'madeira'), comum=dict(metal=1), regra='o primeiro golpe que fere, em luta aberta com a arma guardada, fala a essência da bainha; volta depois de uma noite'),
    'avesso': dict(nome='o Avesso', of='couro', base=('couro', 'erva'), comum=dict(couro=2), regra='forro da essência OPOSTA: o defeito da peça se cala de vez, e o poder dela fala um nível abaixo'),
    'tambor': dict(nome='o Tambor de Pele', of='couro', base=('couro',), comum=dict(madeira=2), regra='1 ação, 1 vez por luta: o bicho daquela espécie, ou menor, testa a coragem'),
    'tregua': dict(nome='a Panela de Trégua', of=None, base=None, comum=dict(comida=4, lenha=1), regra='quem come da mesma panela não fere quem comeu, até a próxima alvorada: se a luta abrir com outros, quem comeu fica de fora. Quem tem raiva demais de alguém da mesa não come'),
}
MAO_NIVEL = {1: 2, 2: 4}                     # a mão que cada nível pede
TREGUA_ESS = ('elo', 'vida', 'sal')
TREGUA_RAIVA = -6                            # com esta opinião, ou pior, de alguém da mesa, a pessoa não come da panela
# o que o gole faz enquanto a essência de roupa não protege (as vestes, de outra entrega): sem ganho que a pague, a ressaca espera. Quem decide é forja_outros.ressaca_vale
GOLE_HOJE = 'Por ora ele só ocupa uma das três vozes do corpo (enfraquece a essência oposta, soma no coro), ainda não protege sozinho, e por isso não deixa ressaca'
LIMITE = dict(flechas=12, gole=4, tambor=1)
MAX_FLECHAS = 3                              # flechas de nome por luta
TAMBOR_CD = (26, 4)                          # 26 + 4 x categoria
RESSACA = -2                                 # em coragem e em resistência, no dia seguinte (só com as vestes no jogo)
BORRA_DIAS = (14, 7)                         # no rio: aos 14 dias o povoado de baixo sente, por 7
ESTOURO = .15                                # o jarro: fração do PV máximo de quem estiver em casa

MANIA = {  # k: (nome, o que faz se você DEIXA, soma no teste, dias a mais)
    'ponto': ('dá um ponto a mais', 'gasta 1 da matéria além do dito, e o trabalho sai com +2', 2, 0),
    'retalho': ('guarda o retalho', 'a sobra da matéria comum fica com ele: 1 a mais', 0, 0),
    'quem': ('quer saber para quem é', 'contada a verdade, +4', 4, 0),
    'corrige': ('corrige sem pedir', '1 em 3 mexe no que você pediu: metade das vezes sai melhor do que ia sair', 0, 0),
    'boca': ('fala enquanto trabalha', 'a vila fica sabendo o que você mandou fazer', 0, 0),
    'fundo': ('assina por dentro', 'há a marca dele num lugar que ele não diz', 0, 0),
    'jura': ('não põe a mão em peça que matou inocente', 'recusa essa peça', 0, 0),
    'mede': ('só trabalha com o dono presente', 'só com olho=fica', 0, 0),
    'some': ('some três dias', 'o prazo escorrega 3 dias; o teste tem +6', 6, 3),
    'troca': ('não quer prata', 'com prata na mão, trabalha a -4', -4, 0),
}
PRAZO = {'já': (-4, .5, 1.5), 'dele': (4, 1.0, 1.0)}      # (teste, fração dos dias, preço)
OLHO = {'fica': 2, 'deixa': 0}
OLHO_BLOCOS = 4                              # quem fica de olho dá metade dos blocos da obra, até isto
MORTO_DIAS = 28                              # o artesão morreu: por tantos dias o que era seu se busca onde ele trabalhava; depois a casa dele devolve a peça e fica com a matéria
MARCA = {'dele': .9, 'duas': 1.0, 'sua': 1.25}           # o preço; a marca que não se diz é a dele (a mais barata)
MARCA_DIZ = dict(dele='a obra não leva o seu nome, nem acusa você', duas='as duas marcas: quem faz passa a falar bem de você', sua='só a sua marca: saindo como se quis, +1 de fama para você')
SEM_VOLTA = (1 / 20, 1 / 10)                              # até Incomum; Rara em diante
SEM_VOLTA_DIAS = 28
VOLTA = {  # motivo -> (o que se conta, o que custa ir buscar: blocos, fração do preço)
    'adoeceu': ('está doente; a peça está pronta e trancada', 2, 0),
    'penhorou': ('devia a alguém e deu a sua em penhor: paga-se a dívida', 0, 1.0),
    'mostrou': ('um graúdo viu e guardou: resgata-se', 1, .5),
    'fugiu': ('sumiu com ela, e levou dois blocos de estrada até ser achado', 2, 0),
    'não dá': ('terminou, e não quer dar: é a melhor coisa que já fez. Ela sai com o nome dele', 0, 0),
}
RECUSA_MAT = 'não conheço matéria de nome com essas palavras. Nada mudou.'
