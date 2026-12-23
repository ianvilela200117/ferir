"""tabelas_bancada.py — MOTOR 10, A BANCADA INTEIRA: todos os números do que os ofícios ganham em cima do que já havia (a regra mora no bancada.py e no encomendas.py).

  1. A BOTICA INTEIRA: quatro poções de beber, dois óleos de passar na arma, quatro frascos de atirar
  2. A PEDRA DE FEITIÇO: o feitiço solto, numa pedra que qualquer um usa uma vez
  3. A PEÇA QUE CRESCE com o dono
  4. A RECEITA PRÓPRIA
Esta página não importa nada: quem a lê é o tabelas_mundo.py (os nomes) e o tabelas_magia_mundo.py (as receitas).
A CONTA QUE NÃO DEIXA VIRAR MINA: a receita leva 8 de matéria COM categoria (na base da loja: erva, couro, madeira e peçonha 2, osso 1), e rende 2 doses que valem 6 cada (12): os mesmos
dois terços da poção de cura. O bem sem categoria (o carvão) entra POR CIMA dos 8, porque não cresce com a categoria. Do Incomum para cima tudo cresce ×6 junto.
"""

# ---------- 1. a botica inteira ----------
# de beber (gasta a dose do dia, como as outras; do Épico para cima, elixir)
BEBER = {'fôlego': 'poção de fôlego', 'cinza': 'poção de cinza', 'sapo': 'poção de sapo', 'coruja': 'poção de coruja'}
# de passar na arma, fora da luta (a arma leva UM banho só: o óleo tira o veneno, e o veneno tira o óleo)
OLEO = {'brasa': 'óleo de brasa', 'fera': 'óleo de fera'}
# de atirar na luta (a ordem `atirar FRASCO em ALVO | casa N`)
FRASCO = {'fogo': 'frasco de fogo', 'ácido': 'frasco de ácido', 'visgo': 'frasco de visgo', 'fumo': 'frasco de fumo'}
NOVAS = {**BEBER, **OLEO, **FRASCO}
ELIXIR = {'sangue': 'elixir de sangue'}                # só do Épico para cima (o item do Livro): o elixir raro
RECEITAS = {
    'fôlego': {'erva': 3, 'osso': 2},
    'cinza':  {'madeira': 4, 'carvão': 1},
    'sapo':   {'peçonha': 2, 'erva': 2},
    'coruja': {'osso': 4, 'erva': 2},
    'brasa':  {'madeira': 3, 'osso': 2, 'carvão': 1},
    'fera':   {'couro': 2, 'osso': 4},
    'fogo':   {'madeira': 4, 'carvão': 1},
    'ácido':  {'peçonha': 3, 'osso': 2},
    'visgo':  {'madeira': 2, 'osso': 4},
    'fumo':   {'erva': 2, 'madeira': 2},
}
RECEITAS_ELIXIR = {'sangue': {'osso': 4, 'erva': 2}}      # à parte: quem varre RECEITAS e POCOES conta com o que existe do Comum para cima, e o elixir não existe
SO_DO_EPICO = tuple(ELIXIR)
SANGUE = {3: 480, 4: 1440, 5: 4320}                # o elixir de sangue: o treino que ele põe num atributo, de uma vez (o mesmo treino_at do uso: de 60 a 61 custa 120; de 70 a 71, 240; de 80 a 81, 480)
SANGUE_CD = {3: 24, 4: 30, 5: 36}                  # o Vigor de quem bebe contra isto
SANGUE_RECUSA = (8, 0.30)                          # o corpo recusa: entra a metade, e vêm este cansaço e esta parte do PV
SO_ATE_RARO = tuple(OLEO) + tuple(FRASCO)          # do Épico para cima não há óleo nem frasco (como o veneno de lâmina): quem atira um elixir atira prata

FOLEGO = (6, 9, 12, 16, 20, 25)                    # o fôlego que a poção devolve, por categoria (respirar fundo devolve 1d4+1)
PELE = {'cinza': 'fogo', 'sapo': 'veneno'}         # a poção que faz a pele resistir, e a quê
RESISTE = (0.25, 0.35, 0.50, 0.60, 0.70, 0.80)     # a parte do mal que ela tira, por categoria, até o fim da luta (ou por 2 blocos, bebida antes)
ANTES_DURA = 2                                     # bebida antes da luta, vale tantos blocos (a de cinza, a de sapo e a de coruja)

OLEO_GOLPES = (3, 4, 5)                            # os golpes que ferem que cada banho rende numa luta, por categoria
OLEO_FERA = (0.20, 0.25, 0.30)                     # o óleo de fera: dano a mais em bicho (no grupo PEÇAS, com o Gume e a Caçadora)
OLEO_BRASA = (0.15, 3)                             # o óleo de brasa: o filete de fogo (a fração do golpe por rodada, as rodadas): o mesmo do efeito Brasa
OLEO_ACIMA = 1 / 3                                 # na arma de categoria acima do óleo, um terço por degrau (como o veneno)

ATIRA = dict(alc=4, por_turno=1)                   # joga-se a até 4 casas; um frasco por turno; é 1 ação
FRASCOS = {                                        # pega todos da casa (até tabelas_magia.AREA_ALVOS), amigo ou inimigo
    'fogo':  dict(dado='1d6', queima=True, faz='fogo em todos de uma casa, os seus também'),
    'ácido': dict(dado='1d4', gasta=(1, 2, 3), expoe=1, faz='come a armadura de todos de uma casa e os deixa expostos (+50% no dano) até o fim desta rodada'),
    'visgo': dict(preso=2, faz='prende no lugar todos de uma casa por 2 turnos'),
    'fumo':  dict(cego=(1, 2, 2), faz='cega todos de uma casa (1 turno a Comum, 2 da Incomum para cima): erram mais, e não dão golpe livre em quem sai'),
}

# ---------- 2. a pedra de feitiço ----------
# feitiço: a menor categoria da pedra que o guarda (o grau do feitiço vai até a categoria + 1)
PEDRA_DE = {'seta': 0, 'escudo': 0, 'prender': 0, 'medo': 0, 'bênção': 0, 'lança-de-fogo': 1, 'bola-de-fogo': 1, 'guarda': 1, 'raio': 2}
PEDRAS = {f'pedra de {k}': k for k in PEDRA_DE}
PEDRA_MATERIA = {'osso': 4, 'erva': 2}             # a essência da gravação, que a pedra segura
PEDRA_RENDE = {1: 2, 2: 1, 3: 1}                   # por grau do feitiço: a pedra pequena (grau 1) sai em par; a grande (2 e 3), uma só...
PEDRA_VALE = {1: 1, 2: 2, 3: 2}                    # ... e vale o dobro (a mesma matéria, a mesma conta: 8 de matéria para 12 de preço)
PEDRA_BASE = 6                                     # o preço de base da pedra pequena Comum (×6 por categoria), o da poção
PEDRA_LUTA = 2                                     # quantas estão à mão numa luta (as outras ficam no fundo da bolsa)
PEDRA_GRAU = (1, 2, 3)                             # a mão que a pedra tem, por categoria (o "grau de quem gravou" do encanto da peça: 2 de Conjuração por grau)
# o que o povo gasta das novas por cabeça e por dia (é o que faz a prateleira voltar a encher: mercado.virada; sem isto a loja vende uma e nunca mais tem): a vila de 400 quer 1 de cada; a cidade de 1.500, 2 a 4
CONSUMO = {'fôlego': 0.0001, 'cinza': 0.00006, 'sapo': 0.00006, 'coruja': 0.00006, 'brasa': 0.00006, 'fera': 0.0001, 'fogo': 0.0001, 'ácido': 0.00006, 'visgo': 0.00006, 'fumo': 0.00006}
CONSUMO_PEDRA = {'seta': 0.00017, 'escudo': 0.00012, 'prender': 0.00008, 'medo': 0.00008, 'bênção': 0.00008, 'lança-de-fogo': 0.0006, 'bola-de-fogo': 0.0004, 'guarda': 0.0004, 'raio': 0.0015}      # (÷ 6 por categoria, como os outros)
PEDRA_ATE_LUGAR = dict(aldeia=-1, posto=0, vila=1, cidade=1, capital=2)      # até que categoria de pedra cada tipo de lugar vende (a aldeia, nenhuma: só o mascate)

# ---------- 3. a peça que cresce ----------
# o LAÇO: a peça usada em luta DE VERDADE pelo mesmo dono ganha (dureza − 1) pontos: a luta fácil (menos de 10% de perder) não dá nada. Quem conta é a pessoa (marca.laco {ITEM: ...}), como o legado
LACO_PONTOS = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}
LACO = (5, 15, 40)                                 # os pontos de cada grau
LACO_VENCE = (0, 3, 4)                             # e a dureza de uma luta VENCIDA com ela que o grau pede (0: nenhuma)
LACO_NOME = ('nova na mão', 'conhece a mão', 'tem vontade própria', 'cresce com o dono')
LACO_TIPOS = ('arma', 'escudo', 'armadura', 'foco')
LACO_ASSENTA = {'arma': 'acerta 1 a mais', 'escudo': 'guarda 1 a mais', 'armadura': 'protege um décimo a mais', 'foco': 'lança com 1 a mais'}      # o que o sob medida dá em cada peça, além dos 10 do atributo (pessoas._assenta; no foco, a Conjuração)
LACO_PEGA = 2                                      # quantas peças criam laço ao mesmo tempo com a mesma pessoa (a terceira espera, ou se larga uma: `bancada.py larga ITEM`)

# ---------- 4. a receita própria ----------
RECEITA_VAGAS = {0: 0, 2: 1, 4: 2, 6: 3, 8: 4}     # quantas receitas próprias cabem, pela maior maestria de ofício (Iniciante 1 ... Lendário 4)
RECEITA_FEITAS = (1, 3, 8)                         # com tantas obras dela já feitas...
RECEITA_PRUMO = (1, 2, 3)                          # ... o prumo a mais (forja e couro: só mexe nos efeitos, nunca na categoria nem no preço)...
RECEITA_SOMA = (1, 2, 3)                           # ... ou a soma a mais no teste de passar (a alquimia, o encanto)
RECEITA_FAMA = (5, 2, 4)                           # na 5ª obra a receita corre o mundo: a notícia, e tanto de fama (uma vez na vida por obra, e só nas quatro primeiras receitas que correm: trocar de receita não é moinho de fama); daí em diante pode chegar encomenda por ela ("A peça com o seu nome")

# ---------- O FOGO: a escolha no caldeirão e no buril (a forja e o couro já têm a deles: o quarto dado e o capricho) ----------
FOGO = {'brando': (1.5, 4), 'alto': (2 / 3, -4)}    # os blocos vezes isto (arredondados: para cima no brando, para baixo no alto), e isto no teste. Nunca muda quantas doses saem

# ---------- a bancada de agora (a linha da mesa) ----------
AGORA_MOSTRA = 6                                   # quantas obras a linha mostra (o resto: `bancada.py agora`)
AGORA_QUASE = 2                                    # e quantas das que falta pouco
AGORA_CHANCE = 0.5                                  # de cada receita, a linha mostra a maior categoria em que a mão acerta pelo menos esta parte das vezes
