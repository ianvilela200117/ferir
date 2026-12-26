"""tabelas_mercado.py — MOTOR 10: TODOS os números do mercado num lugar só (o preço, o povo que come, o lugar que produz, as peças da loja).

Os números do mundo moram no tabelas_mundo.py (a estação, a colheita, o preço de tabela das peças, o salário); os da luta e dos itens, no tabelas.py.
Mudar o mercado é mudar esta página e rodar `provas_mercado.py` (ou `provas_mundo.py`, que o chama).
"""
import tabelas as T
import tabelas_mundo as M

# ---------- o preço de um bem ----------
# preço do dia = base × √(alvo ÷ estoque), entre FATOR_MIN e FATOR_MAX vezes a base. O alvo são tantos dias de consumo do lugar.
FATOR_MIN = 0.4
FATOR_MAX = 3.0
COMPRA = 1.10               # comprar custa isto vezes o preço
PAGA = 0.60                 # a loja paga esta fração do preço a quem é Leigo em comércio...
PAGA_GRAU = 0.05            # ... e isto a mais por grau de maestria de comércio de quem vende (Iniciante 65% ... Lendário 80%)
FOLGA = 0.05                # A FOLGA DA LOJA (o conserto da prata): pelos bens, a loja nunca paga a alguém mais do que o menor preço que cobraria DELE (com a Astúcia, os nós e o regateio dele), menos isto.
                            # Sem ela, a ficha no teto (Mestre de comércio, Carisma 100, os nós da venda e os da compra) vendia a 98% e comprava a 93% do preço do dia: a ida e a volta dava prata
# a prata é inteira: a compra arredonda para cima, a venda para baixo (a loja arredonda a favor dela). Venda que não chega a 1 de prata é recusada.

# o preço de base, em prata, de uma unidade (a comida é a refeição: uma unidade alimenta uma pessoa por um dia)
BASE = {'comida': M.REFEICAO_PRECO, 'lenha': 1, 'carvão': 2, 'sal': 3, 'pano': 5, 'remédio': 8, 'ferramenta': 12}
BASE_MATERIA = dict(metal=3, couro=2, osso=1, madeira=2, erva=2)       # a matéria Comum...
MATERIA_VEZES = M.PECA_VEZES                                            # ... vezes isto a cada categoria (como as peças): metal Comum 3, Incomum 18, Raro 108


# OS BENS DA MAGIA (etapa da magia): as poções do Comum ao Raro (tabelas_mundo.POCOES: "cura:0" ... "quebra-maldição:2"), a peçonha (a matéria do bicho de veneno) e a água benta.
# Ficam FORA de bens(): o mercado que o gerador abre (funda) é o de sempre; a parte da magia abre-se à parte (mercado.funda_magia), onde há magia.
POCAO_BASE = {n: M.POCAO_BASE for n in M.POCOES}         # a poção Comum: 6 de prata (a matéria da leva, 2 de erva por dose, fica em dois terços disto)...
POCAO_VEZES = M.PECA_VEZES                                # ... vezes isto a cada categoria (36 a Incomum, 216 a Rara). Do Épico para cima é elixir: item contado, sem loja
BASE_MAGIA = {'água benta': 3}                            # os bens novos sem categoria (o clérigo benze 1 de erva com 2 de Mana)
BASE_MAGIA_MATERIA = {'peçonha': 2}                       # a matéria nova, Comum (vezes MATERIA_VEZES por categoria, até o Raro)
from tabelas_bancada import PEDRA_BASE, PEDRA_VALE
CRIME = ('veneno',)                                       # A LOJA NÃO NEGOCIA o veneno de lâmina: é crime nas vilas (quem vende é a bruxa, de pessoa a pessoa). O preço de base serve à conta dela

# OS BENS DA ETAPA 4b (as masmorras): a TOCHA. Fica FORA de bens(), como a magia: o mercado que o gerador abre (funda) é o de sempre; a parte da masmorra abre-se à parte
# (mercado.funda_masmorra: a tocha que o povo gasta, e a gazua na prateleira), onde há masmorra perto (na vila de teste, pelo manha.na_vila)
BASE_MASMORRA = {'tocha': 1}                              # a tocha: 1 de prata; arde um bloco (quem a gasta na descida é a masmorra)
PECAS_LADINO = ('gazua',)                                 # a loja negocia a GAZUA como peça (ter gazua não é crime: é ferramenta de serralheiro). Vale pela matéria (a da adaga: Comum 10);
                                                          # paga-se como peça (40%, mais a mão de comércio) e ocupa o balcão como as outras.
                                                          # A CHAVE a loja não compra nem vende (abre uma porta só)


def _proprio(nome):      # (variedade)
    """(variedade) o registro da matéria de nome próprio, ou None"""
    try: import tabelas_materiais as TM_      # (variedade)
    except ModuleNotFoundError: return None      # (variedade)
    return TM_.MATERIAL.get(nome)      # (variedade)


def _base_proprio(q, cat):      # (variedade)
    """(variedade) até o Raro, a base da matéria comum vezes o `preco` dela; acima, a tabela alta (por base da matéria); o Mítico não tem preço: só se troca"""
    import tabelas_materiais_mundo as TW      # (variedade)
    if cat != q['cat']: return None      # (variedade)
    if cat <= M.MATERIA_ATE: return base(M.materia(q['base'], cat)) * q['preco']      # (variedade)
    return round(TW.PRECO_ALTO[cat] * TW.PRECO_PARTE[q['base']] * q['preco']) if cat in TW.PRECO_ALTO else None      # (variedade)


def base(bem):
    """o preço de base de um bem ou de uma matéria ("metal:1"), ou None se a loja não sabe o que é (as poções e a peçonha até o Raro, a água benta e a tocha, também)"""
    if bem in BASE: return BASE[bem]
    if bem in BASE_MAGIA: return BASE_MAGIA[bem]
    if bem in BASE_MASMORRA: return BASE_MASMORRA[bem]
    nome, cat = M.le_materia(bem)
    if (q := _proprio(nome)): return _base_proprio(q, cat)      # (variedade)
    if cat is None or cat > M.MATERIA_ATE: return None
    if nome in POCAO_BASE and cat <= M.POCAO_ATE: return POCAO_BASE[nome] * POCAO_VEZES ** cat
    if nome in M.PEDRAS: return PEDRA_BASE * PEDRA_VALE[max(1, T.FEITICOS[M.PEDRAS[nome]]['grau'])] * POCAO_VEZES ** cat if M.PEDRA_DE[M.PEDRAS[nome]] <= cat <= M.POCAO_ATE else None      # (a bancada inteira) a pedra de feitiço
    if nome in BASE_MAGIA_MATERIA: return BASE_MAGIA_MATERIA[nome] * MATERIA_VEZES ** cat
    if nome not in BASE_MATERIA: return None
    return BASE_MATERIA[nome] * MATERIA_VEZES ** cat


def bens_magia():
    """os bens da magia que a loja negocia, na ordem da mesa: as poções por categoria (menos o veneno, que é crime), a água benta, a peçonha por categoria"""
    return [M.materia(n, c) for c in range(M.POCAO_ATE + 1) for n in M.POCOES if n not in CRIME] + [M.materia(n, c) for c in range(M.POCAO_ATE + 1) for n, k in M.PEDRAS.items() if M.PEDRA_DE[k] <= c] + list(BASE_MAGIA) + [M.materia(n, c) for c in range(M.MATERIA_ATE + 1) for n in BASE_MAGIA_MATERIA]


def e_magia(bem): n, _ = M.le_materia(bem); return bem in BASE_MAGIA or n in POCAO_BASE or n in BASE_MAGIA_MATERIA or n in M.PEDRAS      # é bem da magia? (fica fora da mesa e do gerador de sempre)
def de_beber(bem): n, c = M.le_materia(bem); return bem == 'água benta' or ((n in POCAO_BASE or n in M.PEDRAS) and c is not None)            # é de usar (poção, água benta)? "vender tudo" não leva
def de_usar(bem): return de_beber(bem) or bem in BASE_MASMORRA                  # o que "vender tudo" não leva: as poções, a água benta e a tocha (etapa 4b): são de usar
def bens_masmorra(): return list(BASE_MASMORRA)                                 # os bens da masmorra que a loja negocia (a tocha), na ordem da mesa


def bens():
    """todos os bens que a loja negocia, na ordem da mesa: os sete bens, depois a matéria por categoria"""
    return list(BASE) + [M.materia(n, c) for c in range(M.MATERIA_ATE + 1) for n in BASE_MATERIA]


def parte(maestria): return min(PAGA + PAGA_GRAU * 4, PAGA + PAGA_GRAU * max(0, maestria) / 2)     # a fração do preço que a loja paga a quem tem esta maestria de comércio (0 a 8)
PAGA_PECA = 0.40            # pelas PEÇAS (arma, armadura, escudo) a loja paga menos que pelos bens: esta fração do valor a quem é Leigo em comércio, e o mesmo PAGA_GRAU a mais por grau (até 60%).
                            # É a decisão do jogador, e não muda: quem segura a mina da forja é O BALCÃO (abaixo), que pesa na repetição e nunca na primeira peça
def parte_peca(maestria): return min(PAGA_PECA + PAGA_GRAU * 4, PAGA_PECA + PAGA_GRAU * max(0, maestria) / 2)     # a fração do valor de uma PEÇA que a loja paga a quem tem esta maestria de comércio (0 a 8)


# ---------- o povo que consome (por cabeça, por dia) ----------
CONSUMO = {'comida': 1.0, 'lenha': 0.25, 'carvão': 0.02, 'sal': 0.02, 'pano': 0.01, 'remédio': 0.005, 'ferramenta': 0.005}
CONSUMO_MATERIA = dict(metal=0.01, couro=0.01, osso=0.005, madeira=0.02, erva=0.01)       # a matéria Comum (o ferreiro, o coureiro e o curandeiro do povo)...
CONSUMO_CAT = 6                                                                           # ... dividida por isto a cada categoria
CONSUMO_ESTACAO = {'lenha': [1, 0.75, 1, 1.5]}  # o consumo que muda com a estação (primavera, verão, outono, inverno): no inverno queima-se metade a mais de lenha


CONSUMO_POCAO = {'cura': 0.0005, 'antídoto': 0.00017, 'vigília': 0.0001, 'quebra-maldição': 0.0001, 'mana': 0.00017}     # o povo gasta pouco (a poção Comum; dividida por CONSUMO_CAT a cada categoria):
                                                                                                        # a vila de 400 quer 6 de cura, 2 de antídoto, 1 de vigília e 1 de quebra-maldição Comuns, e 1 de cura Incomum.
                                                                                                        # As outras (guarda, fúria) o povo não gasta: o alvo é o mínimo. (A etapa do Dia 310) a de Mana, agora sim: 2 na vila
from tabelas_bancada import CONSUMO as _CB, CONSUMO_PEDRA
CONSUMO_POCAO.update(_CB)                       # (a bancada inteira) sem isto a loja vende uma das novas e nunca mais tem
CONSUMO_MAGIA = {'água benta': 0.0005}          # a água benta que o povo gasta (a vila de 400 quer 6)
CONSUMO_MASMORRA = {'tocha': 0.01}              # a tocha que o povo gasta (etapa 4b; chute do projeto A): a vila de 400 queima 4 por dia e quer 120 no estoque


def consumo(bem):
    """o que UMA pessoa gasta deste bem por dia (0 se o povo não o gasta)"""
    if bem in CONSUMO: return CONSUMO[bem]
    if bem in CONSUMO_MAGIA: return CONSUMO_MAGIA[bem]
    if bem in CONSUMO_MASMORRA: return CONSUMO_MASMORRA[bem]
    nome, cat = M.le_materia(bem)
    if cat is not None and nome in CONSUMO_POCAO and cat <= M.POCAO_ATE: return CONSUMO_POCAO[nome] / CONSUMO_CAT ** cat
    if cat is not None and nome in M.PEDRAS and M.PEDRA_DE[M.PEDRAS[nome]] <= cat <= M.POCAO_ATE: return CONSUMO_PEDRA[M.PEDRAS[nome]] / CONSUMO_CAT ** cat
    if cat is None or nome not in CONSUMO_MATERIA or cat > M.MATERIA_ATE: return 0
    return CONSUMO_MATERIA[nome] / CONSUMO_CAT ** cat


ALVO_DIAS = 30              # o alvo do estoque: tantos dias de consumo do lugar...
ALVO_DIAS_BEM = {'comida': 60}      # ... menos a comida, que se colhe uma vez por ano: o celeiro tem de atravessar o inverno e a entressafra
ALVO_MIN = 1                # o alvo nunca é menor que isto (lugar pequeno, matéria rara)
def alvo_dias(bem): return ALVO_DIAS_BEM.get(bem, ALVO_DIAS)

# ---------- o lugar que produz ----------
# lugar.produz = {bem: quanto por dia}. TODA produção acompanha o preço; a COLHEITA, além disso, segue a estação (tabelas_mundo.COLHEITA: × 0,5 · 1 · 2,5 · 0).
RESPOSTA = (0.5, 2.0)       # a produção do dia é a de tabela vezes o fator do preço, entre estes dois (falta: o povo dobra o serviço; sobra: corta pela metade)
SAFRA = ('comida',)         # os bens que são colheita: a produção do dia é, além disso, vezes a estação
CELEIRO_DIAS = 47           # os dias de comida que um lugar equilibrado tem no celeiro no fim do inverno: o ponto em que o ciclo do ano se repete igual
                            # (é com isto que o gerador abre um mercado no Dia 1; mudou o alvo, a resposta ou a colheita, este número se mede de novo)
PRODUZ_ATE = 1              # o povo de um lugar qualquer tira matéria até o Incomum; a Rara só se acha à venda na feira rara da capital e das cidades (FEIRA_RARA, no fim deste
                            # arquivo), pouca e cara; no resto do mundo vem do ermo e da masmorra, pela mão de quem foi buscar (ou de quem se pagou para tirar: CONTRATO)
PRATA_CABECA = 5            # a prata de um lugar quando o gerador abre o mercado: isto por pessoa (aldeia de 120: 600; vila de 400: 2.000; cidade de 1.500: 7.500)


def celeiro_dias(dia):
    """os dias de comida no celeiro de um lugar equilibrado (a produção de tabela igual ao consumo) no começo deste dia do mundo: o ciclo do ano, andado desde o fim do inverno"""
    d = CELEIRO_DIAS; a = alvo_dias('comida')
    for t in range(1, (dia - 1) % M.ANO + 1):
        f = FATOR_MAX if d <= 0 else max(FATOR_MIN, min(FATOR_MAX, (a / d) ** 0.5))
        d = max(0, d + M.COLHEITA[(t - 1) // M.ESTACAO] * max(RESPOSTA[0], min(RESPOSTA[1], f)) - 1)
    return d


# ---------- as peças da loja (itens do Livro de Itens com "onde" no lugar e sem dono) ----------
def preco_peca(cat): return M.PECA_BASE * M.PECA_VEZES ** cat      # o preço de tabela da peça nova: 30 a Comum, vezes 6 por categoria (é o da espada: tabelas_mundo.PECA_DE_TABELA)
SUCATA = 0.10               # a peça quebrada (durabilidade 0) vale esta fração do preço de tabela; e nenhuma peça vale menos que isto
# a peça gasta vale o preço de tabela menos o conserto que ela pede (tabelas_mundo.CONSERTO_PONTO: 2% do preço por ponto gasto)
# a peça sob medida vale como uma categoria abaixo (tabelas.NAO_E_DELE): na mão de outro é isso que ela rende
# a armadura vale pelo que cobre (tabelas_mundo.PARTE_PESO): o preço de tabela é o da que cobre tronco, braços e pernas; o elmo vale um quarto; a manga, um quarto
# a arma vale pela matéria que leva (tabelas_mundo.MATERIA_ARMA): o preço de tabela é o da espada (3 unidades); a adaga (1) vale um terço; o montante (5), cinco terços; o escudo (3), o de tabela
# a loja negocia peças até o Épico (tabelas_mundo.PECA_LOJA_ATE); núcleo não se negocia em loja
FARTA = 0.8                 # A PEÇA REPETIDA: a loja paga isto vezes por cada peça IGUAL (mesmo tipo, mesma família ou material, mesma categoria; o recorte não conta) que já tem na prateleira.
                            # Com uma igual, 80% do que pagaria; com cinco, um terço (1 desliga a regra). O que ela PEDE pela peça não muda. Quem compra a igual da prateleira abre espaço de novo.
# O BALCÃO (a etapa do Dia 310; no lugar da conta "além do alvo da categoria"): a loja compra peça de quem chega com a prata que gira no balcão. Cada peça que ela compra ocupa LUGARES do balcão até
# achar quem a leve (a Comum, 1; a cada categoria acima, o dobro: a peça cara prende mais prata), e por lugar ocupado ela paga BALCAO vezes o preço da seguinte, SEJA QUAL FOR A PEÇA. O tempo
# desocupa um lugar a cada tantos dias, mais depressa onde há mais gente. A primeira peça, no balcão livre, sai pelo preço inteiro; vender dez no mesmo dia, não. As peças que o povo do
# lugar faz e as que a loja já tem não ocupam o balcão (com a prateleira cheia de peça alheia, uma peça que a loja não tem saía por nada). Guarda-se no lugar (lugar.balcao: {n: lugares, dia})
BALCAO = 0.7
BALCAO_DIAS = dict(aldeia=14, posto=14, vila=10, cidade=8, capital=7)       # em quantos dias o balcão desocupa um lugar (o tipo que não está aqui: como a vila)
def balcao_ocupa(cat, obra=True): return 2 ** max(0, cat) if obra else 1         # os lugares do balcão que uma peça ocupa. A OBRA NOVA (peça com autor vivo: a que alguém deste tempo forjou, e pode
                                                                            # forjar outra amanhã): Comum 1, Incomum 2, Rara 4, Épica 8. A peça ACHADA, TOMADA OU ANTIGA (sem autor vivo): 1 lugar, seja qual
                                                                            # for a categoria (a decisão do Mestre na junção da etapa: com o dobro por categoria para todas, quatro Raras de uma descida
                                                                            # saíam por 432, 103, 24 e 5, e uma Única vendida fechava a loja por meses; o que o balcão segura é a forja para vender)
def balcao_dias(tipo): return BALCAO_DIAS.get(tipo, BALCAO_DIAS['vila'])


def valor_peca(cat, dur, dur_max, sob_medida=False, peso=1.0):
    """o valor de uma peça (antes de arredondar): o preço da categoria vezes o tamanho dela (tabelas_mundo.peso_da_peca: a armadura vale pelo que cobre;
    a arma e o escudo, pela matéria que levam), menos o conserto que ela pede; quebrada, a sucata"""
    p = preco_peca(cat) * peso / (M.PECA_VEZES ** T.NAO_E_DELE if sob_medida else 1)
    if dur <= 0: return p * SUCATA
    return p * max(SUCATA, 1 - M.CONSERTO_PONTO * (dur_max - dur))


# a prateleira com que o gerador abre a loja, por tipo de lugar: (tipo, família ou material, categoria, cobre)
_COMUNS = [('arma', 'adaga', 0, None), ('arma', 'espada', 0, None), ('arma', 'maça', 0, None), ('arma', 'machado', 0, None), ('arma', 'lança', 0, None), ('arma', 'arco', 0, None),
           ('armadura', 'couro', 0, None), ('armadura', 'couro', 0, ['cabeça']), ('armadura', 'malha', 0, None), ('armadura', 'malha', 0, ['cabeça']), ('escudo', None, 0, None)]
_INCOMUNS = [('arma', 'espada', 1, None), ('arma', 'lança', 1, None), ('armadura', 'couro', 1, None), ('escudo', None, 1, None)]
# (o que o gerador põe aqui, por categoria, fica guardado no lugar como alvo_pecas: a vila, 11 Comuns e 4 Incomuns; a cidade, 11 e 9)
PRATELEIRA = dict(vila=_COMUNS + _INCOMUNS,
                  cidade=_COMUNS + _INCOMUNS + [('arma', 'machado', 1, None), ('arma', 'arco', 1, None), ('arma', 'montante', 1, None), ('armadura', 'malha', 1, None), ('armadura', 'malha', 1, ['cabeça'])])
PRATELEIRA['capital'] = PRATELEIRA['cidade'] + [('arma', 'espada', 2, None), ('arma', 'arco', 2, None), ('armadura', 'malha', 2, None), ('escudo', None, 2, None)]      # a etapa final: a capital tem Raras na prateleira
PRATELEIRA['aldeia'] = [('arma', 'adaga', 0, None), ('arma', 'lança', 0, None), ('arma', 'arco', 0, None), ('armadura', 'couro', 0, None), ('armadura', 'couro', 0, ['cabeça']), ('escudo', None, 0, None)]
PRATELEIRA['posto'] = [('arma', 'espada', 0, None), ('arma', 'lança', 0, None), ('armadura', 'malha', 0, None), ('armadura', 'malha', 0, ['cabeça']), ('escudo', None, 0, None), ('arma', 'espada', 1, None)]
def prateleira_de(tipo): return PRATELEIRA.get(tipo, PRATELEIRA['vila'])        # a prateleira com que nasce a loja de um lugar deste tipo
# A PRATELEIRA DA MAGIA (etapa da magia: mercado.funda_magia, no lugar que já tem mercado): (tipo, forma ou feitiços, categoria, nome). Conta junto no alvo de peças
# da categoria: o foco, o amuleto e o escrito são peças para a loja, pagas como peça (40%, mais a mão de comércio), e ocupam o balcão como as outras
PECAS_MAGIA = ('foco', 'amuleto', 'escrito')        # o que a loja negocia além de arma, armadura e escudo (o elixir não: é contado, sem loja; o núcleo também não)
_MAGIA_VILA = [('amuleto', None, 0, None), ('amuleto', None, 0, None), ('foco', 'varinha', 0, None), ('foco', 'símbolo', 0, None), ('escrito', ['seta', 'luz'], 0, 'Cartilha do arcano')]
PRATELEIRA_MAGIA = dict(vila=_MAGIA_VILA,
                        cidade=_MAGIA_VILA + [('foco', 'cajado', 0, None), ('foco', 'talismã', 0, None), ('amuleto', None, 1, None), ('foco', 'varinha', 1, None), ('foco', 'símbolo', 1, None),
                                              ('escrito', ['cura', 'bênção', 'amparo'], 0, 'Breviário da fé'), ('escrito', ['raízes', 'espinho', 'névoa'], 0, 'Folhas do verde'), ('escrito', ['lança-de-fogo'], 1, 'Tratado do fogo')])
PRATELEIRA_MAGIA['capital'] = PRATELEIRA_MAGIA['cidade'] + [('amuleto', None, 2, None), ('foco', 'cajado', 1, None), ('escrito', ['escudo', 'prender'], 1, 'Manual do guarda-arcano')]      # a etapa final
def prateleira_magia_de(tipo): return PRATELEIRA_MAGIA.get(tipo, PRATELEIRA_MAGIA['vila'])
# A PRATELEIRA DO LADINO (etapa 4b: mercado.funda_masmorra): (tipo, nada, categoria, nome). Conta junto no alvo de peças da categoria, como a da magia
PRATELEIRA_LADINO = dict(vila=[('gazua', None, 0, None)], cidade=[('gazua', None, 0, None), ('gazua', None, 0, None), ('gazua', None, 1, None)])
PRATELEIRA_LADINO['capital'] = PRATELEIRA_LADINO['cidade'] + [('gazua', None, 2, None)]      # a etapa final
def prateleira_ladino_de(tipo): return PRATELEIRA_LADINO.get(tipo, PRATELEIRA_LADINO['vila'])
def alvo_pecas(tipo):
    """{categoria: quantas peças} a loja de um lugar deste tipo quer ter na prateleira: o que o gerador põe nela ao abrir a loja"""
    quer = {}
    for _, _, cat, _ in prateleira_de(tipo): quer[cat] = quer.get(cat, 0) + 1
    return quer

# ---------- a maestria de comércio (maestria.comércio): sobe por DIAS DE NEGÓCIO ----------
NEGOCIO_MIN = 10            # um negócio (compra ou venda) deste tanto de prata ou mais faz do dia um dia de negócio (conta um por dia)
COMERCIO_DIAS = {2: 20, 4: 80, 6: 250, 8: 750}      # dias de negócio para cada grau
FEITO_NEGOCIO = {6: 1000, 8: 10000}                 # de Mestre para cima, além dos dias, um FEITO: um negócio só deste tanto de prata ou mais


# ---------- (a etapa do Dia 310) A FEIRA RARA: a matéria Rara à venda, pouca e cara (mercado.funda_rara) ----------
# As caravanas trazem à capital e às cidades um pouco de metal, couro, osso, madeira e erva Raros: menos do que o povo de lá gasta. Por isso o estoque se assenta bem abaixo do alvo, e o
# preço, bem acima da base (108 o metal): produz × fator = consumo, e o fator é √(alvo ÷ estoque); com 0,55 do consumo, o fator para em 1 ÷ 0,55 = 1,82 (o metal a ~196) e o estoque, em
# 0,55² = 30% do alvo (na capital de 4.000, ~10 de metal; na cidade de 1.500, 3 a 5). Quem compra três para uma espada encarece a quarta, e a reposição é de semanas. A prata não nasce.
FEIRA_RARA_EM = ('capital', 'cidade')       # os tipos de lugar que têm a feira rara
FEIRA_RARA_CAT = 2                          # a categoria dela (2: Rara)
FEIRA_RARA_PRODUZ = 0.55                    # o que chega por dia, como fração do que o povo do lugar gasta desta matéria (abaixo de 0,5 o estoque seca: a resposta do lugar vai até o dobro)
def feira_rara_estoque(alvo): return max(1, round(alvo * FEIRA_RARA_PRODUZ ** 2))      # o estoque com que a feira abre: o ponto em que ela se assenta sozinha


# ---------- (a etapa do Dia 310) O CONTRATO: o coletor e a escolta a soldo (contrato.py) ----------
# A diária de quem se contrata: o salário oficial por bloco (tabelas_mundo.SALARIO) do grau que a mão dele tem (ou do grau de ofício, se maior), vezes a jornada, vezes o RISCO DO ERMO
# (o do ermo vizinho mais perigoso do lugar onde ele mora). A prata sai de quem paga e entra em quem vai: a prata do mundo fecha.
CONTRATO_GRAU = {0: 'diarista', 2: 'aprendiz', 4: 'oficial', 6: 'mestre', 8: 'mestre'}     # a mão (coleta, caça ou arma) e o salário dela
CONTRATO_RISCO = {0: 2, 1: 2, 2: 3, 3: 4}   # o perigo do pior ermo vizinho (0: nenhum; 1 a borda, 2 o interior, 3 o coração): quantas vezes a jornada da vila
CONTRATO_DIAS = 7                           # de cada vez, contrata-se por 1 a tantos dias (e renova-se quando se quer)
CONTRATO_OPINIAO = [(-6, None), (-1, 2.0), (3, 1.0), (10, 0.8)]      # (a opinião dele sobre você, até; a diária vezes isto): quem odeia você não vai; quem desconfia pede o dobro; quem confia cobra menos
CONTRATO_GRACA = 7                          # com esta opinião ("faria tudo por você") ele vai sem soldo, como vão os da família, os companheiros e os da mesma guilda
CONTRATO_FALA = 'medio'                     # o pedido de fala que baixa a diária um passo (fala.py): bem passado, um passo inteiro (dobro → cheia → 0,8); passado por pouco, meio passo
CONTRATO_NAO = ('senhor', 'capitão', 'mestre de guilda', 'nobre', 'criança', 'ancião')      # quem não larga o que faz por diária de ermo
CONTRATO_LUTO = -3                          # o peso, na memória da família, de quem levou um dos seus a soldo e não o trouxe de volta
CONTRATO_MESA = 3                           # quantas pessoas o "Quem se contrata aqui" põe na MESA, numa linha só (o resto: `contrato.py ver`)
# OS COLETORES TREINADOS (contrato.efeitos_coletores): quantos o mundo tem de cada papel, e a matéria Rara de que cada um tem de morar perto
COLETORES = [('mineiro', 'metal', 2), ('lenhador', 'madeira', 1), ('curandeiro', 'erva', 1)]
COLETOR_MAO = 4                             # a mão deles (Treinado: a que a Rara pede)
COLETOR_SERVE = 0.15                       # (o jogador de ofício) a chance por bloco a partir da qual o coletor Treinado de fato tira a Rara: a mesa manda ao mais perto destes
CONTA_MAO, CONTA_ATE, CONTA_LOTE, CONTA_VALE = 2, 8, 10, 1.35      # (o jogador de ofício) O QUE O BALCÃO CONTA (mercado.leva_e_traz): a mão de comércio que ouve, os blocos de estrada até onde se ouve, o lote da conta, e quantas vezes o preço de lá é o daqui para se falar dele (é o número que põe os mercadores do mundo na estrada: 21.6)
