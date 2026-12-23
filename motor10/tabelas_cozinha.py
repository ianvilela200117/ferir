"""tabelas_cozinha.py — MOTOR 10, O PRATO DO DIA: a panela (a regra mora no cozinha.py). Não importa nada do jogo.
Um prato quente por pessoa e por dia: escolhe-se pelo dia que vem (vai lutar, viajar, forjar, velar). Come-se na hora: não se guarda e não se vende (por isso não há mina)."""

# o que cada um gasta (a matéria com categoria: vale a mais baixa que houver na bolsa) e o que faz até o fim da noite que vem (ATE)
PRATOS = {
    'caldo':    dict(nome='caldo de osso', leva={'comida': 1, 'osso': 1}, curto='−2 de cansaço', faz='tira 2 de cansaço na hora', cansaco=-2),
    'chá':      dict(nome='chá de raiz', leva={'erva': 2}, curto='−2 de sono', faz='tira 2 de sono na hora', sono=-2, so_bebe=True),
    'assado':   dict(nome='assado na brasa', leva={'comida': 2, 'lenha': 1, 'sal': 1}, curto='+2 de fôlego na luta', faz='mais 2 de fôlego em toda luta do dia', folego=2),
    'ensopado': dict(nome='ensopado de erva', leva={'comida': 1, 'erva': 1}, curto='a noite cura 1,5 vez', faz='o sono desta noite cura uma vez e meia', cura=1.5),
    'pão':      dict(nome='pão de estrada', leva={'comida': 2, 'sal': 1}, curto='2 dias sem fome', faz='a fome não sobe por 12 blocos (dois dias)', fome=12),
    'bucho':    dict(nome='bucho apimentado', leva={'comida': 1, 'peçonha': 1}, curto='veneno −25% na luta', faz='o veneno fere um quarto a menos na luta do dia', veneno=0.25),
    'azul':     dict(nome='caldo azul', leva={'comida': 1, 'erva': 1, 'osso': 1}, curto='+10% da Mana', faz='devolve um décimo da Mana na hora', mana=0.10),
    'mesa':     dict(nome='mesa farta', leva={'comida': 5, 'sal': 1, 'lenha': 2}, curto='chama 5 daqui à mesa', faz='chama à mesa até 5 pessoas daqui: cada uma lembra (uma vez a cada 10 dias)', gente=5, espera=10),
}
FOGO_FORA = 1                   # no ermo a panela gasta mais isto de lenha
ATE = 2                         # os blocos do dia seguinte que o prato de hoje ainda alcança (a madrugada e a alvorada: a noite inteira dormida)
MESA_LEMBRA = 'pôs mesa farta e me chamou'      # a memória que a mesa farta deixa (é por ela que se conta o prazo de cada um)
