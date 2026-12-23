#!/usr/bin/env python3
"""provas_atributos.py — MOTOR 10, A ETAPA DOS ATRIBUTOS: O BANCO DOS DOZE (o contrato: projeto/etapa_atributos/DESENHO.md, seção 7, as metas AT1 a AT10).

AT1 a luta não muda (os seis novos nos extremos, a mesma luta dado por dado) · AT2 a obra vê o que ele sobe (a NV5 e a NV6; quem forja um ano sobe a chance, dentro da faixa) · AT3 ninguém perde
(toda porta com os novos em 50 dá o número de antes) · AT4 o uso anda, devagar (o ferreiro de 4 blocos por dia, um ano; o que vende 1 dia por semana) · AT5 a prata não nasce ·
AT6 o Carisma não é mina · AT7 o caminho largo · AT8 a entrada (numa cópia do ensaio/ e do mundo/: nada se escreve neles) · AT9 a Sorte · AT10 o tempo do ano.
O PESO NOVO FORA DA LUTA (Dia 310: projeto/etapa_310/DESENHO.md, seção 2): AT11 teste a teste (40, 50 e 70, antes e hoje) · AT12 a mesa diz o dado que rola · AT13 a fala não conta em dobro.
As provas rodam em pastas de rascunho (MOTOR10_MUNDO); o save do jogador e a vila de teste só são LIDOS, numa cópia.
Uso: python3 provas_atributos.py [N] [so=AT1,AT4]      N = o tamanho das amostras (padrão 300); o provas_mundo.py o roda com o N dele
"""
import contextlib, copy, io, json, math, os, random, shutil, sys, tempfile, time
import tabelas as T
import tabelas_atributos as TA
import tabelas_mundo as M
import estado

AQUI = os.path.dirname(os.path.abspath(__file__))
FAM = [f for f in T.FAMILIAS if f != 'punho']


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def _p(x): return f'{x:.1f}%'.replace('.', ',')


@contextlib.contextmanager
def rascunho():
    """uma pasta de rascunho para o MOTOR10_MUNDO (nunca o save): o que o banco escreve fica lá e some"""
    d = tempfile.mkdtemp(prefix='m10_atr_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


def vila(semente=1, doze=True, prata=30, caixa=2000):
    """a vila de prova do provas_mundo (o personagem com os seis de antes), com a oficina; doze: e a entrada dos atributos (os seis novos pelo dado do mundo)"""
    import provas_mundo as PM, atributos
    E = PM.vila(semente, prata=prata, caixa=caixa)
    estado.aplica(E, 'gera', [['lugar', 'vila', 'oficina', 'poe', 1]], texto='a oficina')
    if doze: quieto(atributos.entrada, E)
    return E


def _mestre(E, ef, txt='a prova'): return estado.aplica(E, 'mestre', ef, texto=txt)


# ---------- AT1 a luta não muda ----------
def at1(n):
    """os mesmos lados, uma vez com os seis novos nos extremos (1 a 100, ao acaso) e outra só com os seis de antes: a mesma semente da luta dá a mesma luta, golpe por golpe"""
    import luta
    from pessoas import padrao, veste
    R = random.Random(2027); casos = iguais = 0
    for i in range(n):
        spec = []
        for lado in 'AB':
            k = R.choice([1, 1, 2, 3])
            spec.append([dict(nome=f'{lado}{j}', niv=R.choice([1, 5, 12, 20, 50, 150]), molde=R.choice(list(T.MOLDES)), fam=R.choice(FAM), cat=R.randint(0, 5), arm=R.choice(list(T.MATERIAIS)),
                              novos={a: R.randint(1, 100) for a in TA.NOVOS}) for j in range(k)])
        ini = R.choice(['perto', 'longe', 'colado']); sem = 9000 + i
        def faz(lado, doze):
            out = []
            for s in lado:
                p = padrao(s['nome'], s['niv'], molde=s['molde'])
                if doze: p['atributos'].update(s['novos'])
                else: p['atributos'] = {a: v for a, v in p['atributos'].items() if a in TA.ANTIGOS}
                out.append(veste(p, arma=(s['fam'], s['cat']), armadura=(s['arm'], s['cat'])))
            return out
        res = []
        for doze in (True, False):
            luta.semente(sem); S = luta.nova(faz(spec[0], doze), faz(spec[1], doze), inicio=ini, quieto=True); luta.corre(S)
            res.append((S['fim'], S['r'], [(f['pv'], len(f['feridas']), f['estado'], f.get('folego')) for f in S['L']]))
        casos += 1; iguais += res[0] == res[1]
    return [('AT1 A LUTA NÃO MUDA: os mesmos lados com os seis novos nos extremos (1 a 100) e só com os seis de antes: a mesma luta, dado por dado (o provas.py 600 e o estresse.py 1500 rodam com a gente gerada de doze atributos)',
             f"{casos} lutas de 1 a 3 de cada lado, níveis de 1 a 150, do Comum ao Lendário: iguais em {iguais}", iguais == casos)]


# ---------- AT2 a obra vê o que ele sobe (o Dia 310: antes, "a lei não anda") ----------
def at2(n):
    """(o Dia 310: a promessa virou do avesso, a pedido do jogador) a obra da forja e do couro vê o berço, a subida e o uso, nos nove atributos dela; quem forja um ano forja melhor por isso"""
    import oficio, provas_dons, provas_oficio as PO
    nv5 = provas_dons.nv5(n)[0]; nv6 = provas_dons.nv6(n)[0]
    casos = iguais = sobem = 0
    for mao in (0, 4, 8):
        for base in (30, 50, 70):
            for k in (5, 12):
                for cat in (1, 4):
                    for of in ('forja', 'couro'):
                        E0, E1, E2 = vila(1), vila(1), vila(1)
                        for E_, v in ((E0, base), (E1, base + 2 * k), (E2, base + 2 * k)): _mestre(E_, [['pessoa', 'eu', 'maestria.forja', 'poe', mao], ['pessoa', 'eu', 'maestria.couro', 'poe', mao]]); E_['gente']['eu']['atributos'].update({x: v for x in PO.NOVE})
                        E2['gente']['eu'].setdefault('marca', {}).update(postos={x: k for x in PO.NOVE}, uso={x: k for x in PO.NOVE})      # o mesmo valor: a subida e o uso, k cada, em vez do berço
                        a, b, c = (oficio.valor(E_, 'eu', cat, of) for E_ in (E0, E1, E2)); casos += 1
                        iguais += b['soma'] == c['soma'] and b['chances'] == c['chances'] and oficio.conta(E1, 'eu', cat, of)['soma'] == oficio.conta(E2, 'eu', cat, of)['soma']
                        sobem += c['soma'] - a['soma'] == 8 * ((base + 2 * k - 50) // 5 - (base - 50) // 5)      # as quatro partes, dois atributos em cada (ou um em dobro)
    R = ano_ferreiro(); ch = lambda c: sum(q for x, q in c['chances'].items() if x is not None and x >= 1)
    subiu = ch(R['lei']) - ch(R['lei0'])
    ok = nv5[2] and nv6[2] and iguais == casos == sobem and 0.10 <= subiu <= 0.30
    return [('AT2 A OBRA VÊ O QUE ELE SOBE: NV5 e NV6 passam; com a subida E o uso nos nove atributos da obra, a Lei do Valor da forja e do couro dá o mesmo que a quem nasceu com eles, e cada um soma pela régua; '
             'quem forja um ano, na mesma mão e na mesma oficina, faz a Incomum com 10 a 30 pontos a mais de chance, só pelo que treinou',
             f"NV5: {'passa' if nv5[2] else 'FALHA'} · NV6: {'passa' if nv6[2] else 'FALHA'} · {casos} contas com a subida e o uso: iguais ao berço em {iguais}, a soma certa em {sobem} · "
             f"o ferreiro de um ano: a obra Incomum {R['lei0']['soma']:+d} → {R['lei']['soma']:+d}, a chance de Incomum {_p(100 * ch(R['lei0']))} → {_p(100 * ch(R['lei']))} (pelo uso: {', '.join(f'{k} +{v}' for k, v in R['uso'].items() if v)})", ok)]


# ---------- AT3 ninguém perde ----------
def at3(n):
    """toda porta nova, com a gente mediana (os seis novos em 50, no mundo dos doze), dá o número de antes (o save sem a regra): a conta da fala nos três jeitos e na barganha, a leva
    da alquimia, a Conjuração fora da luta, os testes da manha, o estudo, a loja (comprar e vender), o sono no chão, a memória que a cena grava, o dom raro, a receita que se
    escolhe (a mesma lista); e a luta (AT1). O achado da Sorte é porta nova, não teste: com 50, 2,5% (só no mundo dos doze)"""
    import fala, oficio, magia_mundo, manha, mercado, corpo, gente, dons, atributos, tabelas_manha as TMH
    import provas_mercado as PMc
    def mundo(doze):
        E = PMc.vila(5); estado.aplica(E, 'gera', [['lugar', 'vila', 'oficina', 'poe', 1], ['lugar', 'vila', 'botica', 'poe', 1]], texto='a oficina e a botica')
        E['gente']['bera'] = dict(copy.deepcopy(E['gente']['eu']), nome='Bera', jogador=False, carga={}); E['gente']['bera']['papel'] = 'mercador'
        if doze:
            quieto(__import__('atributos').entrada, E)
            for q in ('eu', 'bera'): E['gente'][q]['atributos'].update({a: 50 for a in TA.NOVOS})
        for q in ('eu', 'bera'): E['gente'][q]['maestria'] = {'forja': 4, 'alquimia': 2, 'arcano': 2, 'fé': 2, 'verde': 2, 'manha': 2, 'comércio': 2}
        return E
    A, B = mundo(False), mundo(True); contas = []
    def c(nome, f): contas.append((nome, f(A), f(B)))
    for j in ('manso', 'firme', 'duro'):
        for cm in (None, 'negocio'): c(f'fala {j} {cm}', lambda E: fala.conta(E, 'eu', 'bera', 'medio', j, cm)['soma'])
    for cat in range(4): c(f'leva {cat}', lambda E: oficio.conta(E, 'eu', cat, 'alquimia', 'vila')['soma'])
    for cat in range(4): c(f'forja {cat}', lambda E: oficio.conta(E, 'eu', cat, 'forja', 'vila')['soma'])
    def obra(E, cat):                                       # (o Dia 310) a obra de quatro partes: os novos em 50 somam o que o save de antes lê (os seis de antes iguais nos dois: o uso retroativo da entrada fica de fora)
        F = copy.deepcopy(E); F['gente']['eu']['atributos'].update({x: A['gente']['eu']['atributos'][x] for x in T.ATRIBUTOS if x not in TA.NOVOS}); return oficio.valor(F, 'eu', cat, 'forja', 'vila')['soma']
    for cat in range(4): c(f'a obra {cat}', lambda E: obra(E, cat))
    for t in T.TRADICOES: c(f'conjuração {t}', lambda E: magia_mundo.conjuracao(E, 'eu', t))
    for t in TMH.TESTES: c(f'manha {t}', lambda E: manha._soma(E, 'eu', t))
    for k in (10, 30, 40): c(f'estudo {k}', lambda E: (atributos.estudo(E, 'eu', k), atributos.estudo(E, 'eu', k, 'bera')))
    for bem in ('comida', 'metal:0', 'sal'):
        c(f'comprar {bem}', lambda E: mercado.custa(E, 'vila', bem, 5, 'eu')); c(f'vender {bem}', lambda E: mercado.paga(E, 'eu', bem, 5))
    c('o sono no chão', lambda E: corpo.bloco(E, 'eu', 'nada', 'chao'))
    c('a memória boa', lambda E: gente.lembra(E, 'bera', 'eu', 'a prova', 2, ajudou=True))
    c('o dom raro', lambda E: dons.sorte_vezes(E, E['gente']['eu']))
    c('a receita', lambda E: (lambda r: len(r) if r else 0)(['prumo', 'afinada', 'fagulha']))
    ruins = [nm for nm, a, b in contas if a != b]
    return [('AT3 NINGUÉM PERDE: com os seis novos em 50 (no mundo dos doze), toda porta dá o número de antes, teste por teste (a fala nos três jeitos e na barganha, a leva da alquimia, a forja, '
             'a Conjuração fora da luta, os testes da manha, o estudo, a loja, o sono no chão, a memória, o dom raro); o achado da Sorte é porta nova (2,5% com 50)',
             f"{len(contas)} contas: iguais em {len(contas) - len(ruins)}" + (f" (diferentes: {', '.join(ruins)})" if ruins else '') + f"; o achado com Sorte 50: {_p(100 * TA.achado(50))}", not ruins)]


# ---------- AT5 e AT6 a prata e o Carisma (o robô ferreiro de loja do provas_mercado, na regra dos doze) ----------
def robo(semente, car=50, ast=50, dias=30, cats=(0, 1)):
    """o robô ferreiro de loja do provas_mercado (compra a matéria, forja o que mais rende, vende à loja; come, dorme e paga), na vila de teste com a regra dos doze e o Carisma e a
    Astúcia dados; `dias`: a vida inteira (a primeira janela é a dos 5 dias, como na meta de hoje)"""
    import provas_mercado as PMc, vila_teste, atributos
    cria0 = vila_teste.cria; d0 = PMc.MINA_DIAS
    def cria(*a, **k):
        E = cria0(*a, **k); quieto(atributos.entrada, E)
        E['gente']['eu']['atributos'].update(Carisma=car, Astúcia=ast); return E
    vila_teste.cria = cria; PMc.MINA_DIAS = (5, dias)
    try:
        with rascunho(): return quieto(PMc.ferreiro_de_loja, semente, cats)
    finally: vila_teste.cria = cria0; PMc.MINA_DIAS = d0


def mercador(dias=365, car=90, ast=90, semente=4):
    """o MERCADOR DE UM ANO: na vila de prova com mercado (o provas_mercado), na regra dos doze, com Carisma e Astúcia dados; todo dia dorme na cama, come, compra e vende metal,
    madeira e comida na loja, e espera o resto do dia (o mundo vira: a loja produz e consome). Devolve o que ele negociou, e a prata do mundo dia a dia"""
    import ato, mercado, atributos, provas_mercado as PMc
    with rascunho():
        E = PMc.vila(semente, prata=200); quieto(atributos.entrada, E); E['gente']['eu']['atributos'].update(Carisma=car, Astúcia=ast)
        PMc.da(E, **{'metal_0': 6, 'madeira_0': 6, 'comida': 6}); p0 = mercado.prata_do_mundo(E); fecha = True; compras = vendas = 0; recusas = 0
        def tenta(f, *a):
            try: return quieto(f, *a)
            except SystemExit: return None
        for d in range(dias):
            tenta(ato.dormir, E, 'eu', 2, E['gente']['eu']['moedas'] < M.CAMA_PRECO + 10, False)
            while E['gente']['eu']['corpo']['fome'] >= 3 and (tenta(ato.comer, E, 'eu', E['gente']['eu'].get('carga', {}).get('comida', 0) >= 1) is not None): pass
            tenta(ato.trabalhar, E, 'eu', 2)
            for bem in ('metal:0', 'madeira:0', 'comida'):
                for f, quanto in ((mercado.comprar, 3), (mercado.vender, 3)):
                    r = tenta(f, E, 'eu', bem, quanto)
                    if r is None: recusas += 1
                    elif f is mercado.comprar: compras += r['prata']
                    else: vendas += r['prata']
            quieto(ato.passa, E, 'eu', M.BLOCOS_DIA - E['relogio']['bloco'], 'esperar', para=False)
            fecha = fecha and mercado.prata_do_mundo(E) == p0
            E['_novos'].clear(); E['turno']['dados'] = []
        p = E['gente']['eu']
        return dict(fecha=fecha, compras=compras, vendas=vendas, recusas=recusas, valida=estado.valida(E), vivo=p['estado'] == 'vivo', a=dict(p['atributos']))


def at5(n):
    import mercado, provas_mercado as PMc
    V = mercador()
    with rascunho():                                        # a loja sem prata não paga mais: o Carisma 90 não tira prata de onde não há
        E = PMc.vila(3, caixa=0); quieto(__import__('atributos').entrada, E); E['gente']['eu']['atributos'].update(Carisma=90, Astúcia=90)
        PMc.da(E, comida=10); p0 = mercado.prata_do_mundo(E); antes = json.dumps(E['gente']['eu'], sort_keys=True)
        r = PMc.recusa(lambda: mercado.vender(E, 'eu', 'comida', 5)); nada = json.dumps(E['gente']['eu'], sort_keys=True) == antes and mercado.prata_do_mundo(E) == p0
    ok = V['fecha'] and not V['valida'] and V['vivo'] and bool(r) and nada
    return [('AT5 A PRATA NÃO NASCE: o mercador de Carisma e Astúcia 90, um ano comprando e vendendo metal, madeira e comida na loja (o mundo virando todo dia): a prata do mundo fecha, dia a dia; '
             'a loja sem prata não paga',
             f"365 dias: comprou por {V['compras']} e vendeu por {V['vendas']} de prata ({V['recusas']} negócios recusados pela loja); a prata do mundo {'fecha todo dia' if V['fecha'] else 'NÃO FECHA'}; "
             f"o estado {'inteiro' if not V['valida'] else 'QUEBRADO: ' + V['valida'][0]}; {'vivo' if V['vivo'] else 'MORREU'}; o Carisma e a Astúcia do ano: {V['a']['Carisma']} e {V['a']['Astúcia']} · "
             f"a loja sem prata: {'recusa' if r else 'PAGOU'} ({(r or '')[:70]}...), {'nada mudou' if nada else 'ALGO MUDOU'}", ok)]


def at6(n):
    import provas_mercado as PMc, mercado
    casos = acima = 0; maior = 0.0                          # a conta exata: a mesma peça (e o mesmo bem), Carisma 100 contra 50, nunca mais de 10% (o arredondamento: 1 de prata)
    with rascunho():
        E = PMc.vila(6); quieto(__import__('atributos').entrada, E); p = E['gente']['eu']
        for peca in PMc._pecas_de_forja((0, 1, 2)):
            for c in range(3):
                p['atributos']['Carisma'] = 50; a = PMc._paga_se(E, peca, c); p['atributos']['Carisma'] = 100; b = PMc._paga_se(E, peca, c)
                casos += 1; acima += b > a * (1 + TA.VENDA_MAX) + 1; maior = max(maior, (b / a - 1) if a >= 20 else 0)
        for bem in ('comida', 'metal:0', 'sal', 'couro:0'):
            PMc.da(E, **{bem.replace(':', '_'): 20})
            p['atributos']['Carisma'] = 50; a = mercado.paga(E, 'eu', bem, 20); p['atributos']['Carisma'] = 100; b = mercado.paga(E, 'eu', bem, 20)
            casos += 1; acima += b > a * (1 + TA.VENDA_MAX) + 1; maior = max(maior, (b / a - 1) if a >= 20 else 0)
    sem = list(range(1, max(3, n // 100) + 1)); R = {}
    for car in (50, 90): R[car] = [robo(s, car, 50, dias=120) for s in sem]
    soma = lambda vs, k, i=None: sum((v[k][0] + v[k][1]) if i is None else v[k][i] for v in vs)
    por_peca = {c: soma(vs, 'vendas') / max(1, soma(vs, 'pecas')) for c, vs in R.items()}
    rende5 = {c: sum(v['rende'][0] for v in vs) / len(vs) for c, vs in R.items()}; rende_d = {c: sum(v['rende'][1] for v in vs) / len(vs) for c, vs in R.items()}
    pior5 = max(v['rende'][0] for v in R[90])
    ok = not acima and rende5[90] <= PMc.MINA_COMECO[0] and pior5 <= PMc.MINA_COMECO[1] and rende_d[90] <= PMc.MINA_DEPOIS and all(v['prata'] and v['inteiro'] for vs in R.values() for v in vs)
    return [('AT6 O CARISMA NÃO É MINA: a mesma peça e o mesmo bem rendem até 10% a mais na venda (Carisma 100 contra 50); o robô ferreiro de loja de Carisma 90 contra o de 50, 120 dias: '
             'a forja nunca passa da meta de hoje (FORJAR PARA A LOJA NÃO É MINA), e a prata fecha',
             f"{casos} peças e bens: o maior a mais (onde a loja paga 20 ou mais) {maior * 100:.1f}%, acima de 10% (mais 1 de arredondamento) em {acima} · {len(sem)} vilas de cada: a forja rende por dia, com Carisma 90: {rende5[90]:.2f} nos 5 primeiros dias "
             f"(o pior: {pior5:.2f}; a meta: {PMc.MINA_COMECO[0]} e {PMc.MINA_COMECO[1]}), {rende_d[90]:.2f} depois (a meta: {PMc.MINA_DEPOIS}); com 50: {rende5[50]:.2f} e {rende_d[50]:.2f} "
             f"(o 90 vende {soma(R[90], 'pecas')} peças por {soma(R[90], 'vendas')}, o 50, {soma(R[50], 'pecas')} por {soma(R[50], 'vendas')}: o balcão da loja corta os dois); a prata fecha em todas".replace('.', ','), ok)]


# ---------- AT9 a Sorte ----------
def at9(n):
    import atributos
    k = max(4000, n * 20); ok_conta = all(abs(TA.achado(s) - max(0.0, (s - 40) / 400)) < 1e-12 for s in range(1, 101))
    medidas = {}
    with rascunho():
        E = vila(9)
        for s in (40, 50, 70, 100):
            E['gente']['eu']['atributos']['Sorte'] = s
            medidas[s] = sum(atributos.achado(E, 'eu', f'prova|{i}') for i in range(k)) / k
        E0 = vila(9, doze=False); fora = sum(atributos.achado(E0, 'eu', f'prova|{i}') for i in range(k))
    perto = all(abs(medidas[s] - TA.achado(s)) <= 0.015 for s in medidas)
    fontes = {f: open(os.path.join(AQUI, f), encoding='utf-8').read() for f in ('luta.py', 'pessoas.py', 'magia.py', 'bichos.py', 'criaturas.py')}
    na_luta = [f for f, s in fontes.items() if any(a in s for a in TA.NOVOS)]
    ok = ok_conta and perto and fora == 0 and not na_luta
    return [('AT9 A SORTE: o achado na coleta, no despojo e no tesouro sai com a chance da página ((Sorte − 40) ÷ 400), pelo dado do mundo; nunca na luta (nenhum atributo novo no código da luta); '
             'fora do mundo dos doze, nunca',
             f"a conta de 1 a 100: {'exata' if ok_conta else 'ERRADA'}; {k} achados por linha: " + ', '.join(f"Sorte {s} {_p(100 * medidas[s])} (a página {_p(100 * TA.achado(s))})" for s in medidas)
             + f"; no save sem a regra: {fora}; a luta lê os novos em: {', '.join(na_luta) or 'nenhum arquivo'}", ok)]


# ---------- AT4 o uso anda, devagar ----------
def ano_ferreiro(dias=365, semente=41, inteiro=False):
    """o ferreiro de 4 blocos de bancada por dia, um ano (o jornal da oficina: o bloco pelo ato.passa, com o uso da bancada), uma obra fechada por dia (o dado das quatro partes, que treina o menor de cada par),
    e um dia de negócio por semana; os seis de antes como os do Ferord (Força 68, Vigor 57, Percepção 45, Afinidade 65)"""
    import ato, teste, mercado, nivel, atributos, tabelas_mercado as C
    _cache = getattr(ano_ferreiro, '_c', {})
    if (dias, semente, inteiro) in _cache: return _cache[(dias, semente, inteiro)]
    ens0 = estado._ensaio
    if inteiro: estado._ensaio = lambda E, efeitos: {k: copy.deepcopy(E[k]) for k in estado.ARQS}      # o gravador inteiro (a cópia de tudo), para conferir o gravador por toque
    try: R = _ano_ferreiro(dias, semente)
    finally: estado._ensaio = ens0
    _cache[(dias, semente, inteiro)] = R; ano_ferreiro._c = _cache
    return R


def _ano_ferreiro(dias, semente):
    import ato, teste, mercado, atributos, oficio, tabelas_mercado as C
    with rascunho():
        E = vila(semente, prata=5000)
        p = E['gente']['eu']; p['atributos'].update(Força=68, Agilidade=50, Vigor=57, Percepção=45, Afinidade=65); p['pv'] = estado.pv_max(p)
        a0 = dict(p['atributos']); lei0 = oficio.valor(E, 'eu', 1)
        oficina = lambda i: [['pessoa', 'eu', 'treino.forja', 'soma', 1]]
        def come():
            while E['gente']['eu']['corpo']['fome'] >= 3: quieto(ato.comer, E, 'eu')
        quieto(ato.passa, E, 'eu', (M.BLOCOS_DIA - E['relogio']['bloco']) % M.BLOCOS_DIA, 'esperar', para=False)
        blocos = 0
        for d in range(dias):
            quieto(ato.dormir, E, 'eu', 2, para=False); come()
            blocos += quieto(ato.passa, E, 'eu', 2, 'trabalhar', esforco='pesado', para=False, mais=oficina, uso=('bancada', 'forja'), texto='o ferreiro na bancada')[0]
            teste.rola_partes(E, 'a peça do dia', oficio.partes_da_obra(E, 'eu', 0), 80, quem='eu'); come()
            blocos += quieto(ato.passa, E, 'eu', 2, 'trabalhar', esforco='pesado', para=False, mais=oficina, uso=('bancada', 'forja'), texto='o ferreiro na bancada')[0]
            if d % 7 == 3: estado.aplica(E, 'venda', mercado._treino(E, 'eu', C.NEGOCIO_MIN), onde='vila', quem=['eu'], texto='o dia de negócio da semana')
            E['turno']['dados'] = []
        p = E['gente']['eu']
        R = dict(a0=a0, a=dict(p['atributos']), uso=atributos.uso(p), lei0=lei0, lei=oficio.valor(E, 'eu', 1), blocos=blocos,
                 valida=estado.valida(E), vivo=p['estado'] == 'vivo', retrato=json.dumps({k: E[k] for k in estado.ARQS if k != 'turno'}, sort_keys=True, ensure_ascii=False))
    return R


def at4(n):
    R = ano_ferreiro(); a0, a = R['a0'], R['a']; d = {k: a[k] - a0[k] for k in a}
    parados = [k for k in ('Vontade', 'Afinidade', 'Empatia') if d[k]]; obra = ('Agilidade', 'Inteligência', 'Sabedoria', 'Sorte')      # (o Dia 310) a obra de cada dia treina o menor de cada par
    confere = ano_ferreiro(60, 43)['retrato'] == ano_ferreiro(60, 43, inteiro=True)['retrato']      # o gravador por toque (o ensaio que copia só o que o efeito toca) contra o inteiro: o mesmo estado
    ok = 60 <= a['Percepção'] <= 75 and 2 <= d['Força'] <= 6 and max(a.values()) <= 100 and all(2 <= d[k] <= 10 for k in obra) and not parados and not R['valida'] and R['vivo'] and confere
    return [('AT4 O USO ANDA, DEVAGAR: o ferreiro que forja 4 blocos por dia e fecha uma obra por dia, um ano (e vende 1 dia por semana): a Percepção de 45 chega a 60 a 75; a Força de 68 sobe 2 a 6; a Agilidade, a Inteligência, a Sabedoria e a Sorte, que só a obra treina, 2 a 10; nenhum passa de 100; '
             'quem não faz, não sobe',
             f"{R['blocos']} blocos de bancada: Percepção 45 → {a['Percepção']} · Força 68 → {a['Força']} ({d['Força']:+d}) · Vigor 57 → {a['Vigor']} · pela obra: {', '.join(f'{k} {a0[k]} → {a[k]}' for k in obra)} · "
             f"Carisma {a0['Carisma']} → {a['Carisma']} e Astúcia {a0['Astúcia']} → {a['Astúcia']} (52 dias de negócio) · sem fazer: Vontade, Afinidade e Empatia {'paradas' if not parados else 'MEXERAM: ' + ', '.join(parados)} · "
             f"o maior: {max(a.values())} · o estado {'inteiro' if not R['valida'] else 'QUEBRADO: ' + R['valida'][0]} · 60 dias com o gravador por toque e com o inteiro (a cópia de tudo): {'o mesmo estado, byte a byte' if confere else 'DIFERENTES'}", ok)]


# ---------- AT7 o caminho largo ----------
def _sobe(E, pid, caminho, nv=None):
    """o nível que sobe por um feito deste caminho (o banco põe a experiência em 99 e passa o dia: o teto de 100 por dia)"""
    import nivel
    p = E['gente'][pid]; p['experiencia'] = 99; E['relogio']['dia'] += 1
    ef = nivel.feito(E, pid, [2 * p['nivel'] + 1], caminho, 'a prova')
    estado.aplica(E, 'missao' if caminho in ('missao',) else 'forjar', ef, onde='vila', quem=[pid], texto='o feito de prova')
    return E['gente'][pid]


def at7(n):
    import nivel
    def recusa(f, *a):
        try: quieto(f, *a); return None
        except SystemExit as e: return str(e)
    R = {}
    with rascunho():
        E = vila(7); p = E['gente']['eu']; p['atributos'].update(Força=68, Vigor=57, Percepção=45)
        p = _sobe(E, 'eu', 'forja'); R['trio'] = (nivel.pares(p) == [['Força', 'Vigor', 'Percepção']])
        R['fora'] = bool(recusa(nivel.poe, E, 'eu', 'Carisma')) and 'trio' in (recusa(nivel.poe, E, 'eu', 'Carisma') or '')
        R['dentro'] = recusa(nivel.poe, E, 'eu', 'Percepção') is None and E['gente']['eu']['atributos']['Percepção'] == 46
        _mestre(E, [['pessoa', 'eu', 'marca.postos', 'poe', {'Força': 3, 'Vigor': 2}]]); p = _sobe(E, 'eu', 'forja')
        R['metade'] = 'metade' in (recusa(nivel.poe, E, 'eu', 'Força') or '') and recusa(nivel.poe, E, 'eu', 'Vigor') is None
        E['gente']['eu']['atributos']['Percepção'] = 100; _sobe(E, 'eu', 'forja')
        R['teto'] = '100' in (recusa(nivel.poe, E, 'eu', 'Percepção') or '') and recusa(nivel.poe, E, 'eu', 'Força') is None
        _sobe(E, 'eu', 'missao'); R['missao'] = recusa(nivel.poe, E, 'eu', 'Carisma') is None
        _sobe(E, 'eu', 'canone'); R['canone'] = recusa(nivel.poe, E, 'eu', 'Sorte') is None
        R['ordem_fora'] = 'trio' in (recusa(nivel.par, E, 'eu', ['forja=Carisma']) or '')
        E['gente']['eu']['atributos']['Percepção'] = 70; quieto(nivel.par, E, 'eu', ['forja=Percepção']); antes = E['gente']['eu']['atributos']['Percepção']; _sobe(E, 'eu', 'forja')
        R['ordem'] = E['gente']['eu']['atributos']['Percepção'] == antes + 1 and not nivel.pontos(E['gente']['eu'])
        npc = []                                            # o NPC põe pelo molde, dentro do trio (comércio: Carisma, Astúcia ou Percepção)
        _mestre(E, [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=10, atributos={a: 50 for a in T.ATRIBUTOS}, lugar='vila', grau_oficio='diarista', maestria={}, moedas=0)]])
        for _ in range(8):
            q = E['gente']['zeca']; a0 = dict(q['atributos']); q = _sobe(E, 'zeca', 'comércio'); npc += [a for a in T.ATRIBUTOS if q['atributos'][a] > a0[a]]
        R['npc'] = len(npc) == 8 and all(a in TA.TRIOS['comércio'] for a in npc) and max(npc.count(a) for a in set(npc)) <= 5
        R['valida'] = estado.valida(E)
    with rascunho():                                        # o save de antes da entrada: o par, como hoje, e o novo recusado
        E = vila(8, doze=False); p = _sobe(E, 'eu', 'forja'); R['par'] = nivel.pares(p) == [['Força', 'Vigor']]
        R['antes'] = 'entrada' in (recusa(nivel.poe, E, 'eu', 'Carisma') or '')
    ok = all(v for k, v in R.items() if k != 'valida') and not R['valida']
    return [('AT7 O CAMINHO LARGO: o ponto vai a um dos três do caminho (o de fora, recusado); a metade e o teto 100 seguem; a missão e o cânone, qualquer um dos doze; a ordem do jogador entre os três; '
             'o NPC pelo molde, dentro do trio; o save de antes da entrada segue no par, e recusa o novo com a frase da entrada',
             ' · '.join(f"{k}: {'sim' if v else 'NÃO'}" for k, v in R.items() if k != 'valida') + f" · o estado {'inteiro' if not R['valida'] else 'QUEBRADO: ' + R['valida'][0]}", ok)]


# ---------- AT8 a entrada ----------
def _entrada_em(src):
    """a entrada numa cópia do save `src` (só lido): o que mudou em cada um"""
    import atributos
    with rascunho() as d:
        shutil.copytree(src, d, dirs_exist_ok=True)
        import turno
        E = estado.carrega(); antes = {k: dict(p['atributos']) for k, p in E['gente'].items()}; eu = estado.eu(E)
        m0 = len(turno.mesa(estado.carrega()).encode('utf-8')) if eu else 0
        t0 = time.time(); ev, L = atributos.entrada(E); estado.grava(E); dt = time.time() - t0
        E = estado.carrega(); P = estado.valida(E); ruins = []; todos = True
        cresce = len(turno.mesa(estado.carrega()).encode('utf-8')) - m0 if eu else 0
        for k, p in E['gente'].items():
            u = atributos.uso(p)
            if any(p['atributos'][a] - u.get(a, 0) != antes[k][a] for a in TA.ANTIGOS): ruins.append(k)
            if u and k != eu: ruins.append(k)
            todos = todos and atributos.tem_doze(p)
        try: atributos.entrada(estado.carrega()); duas = False
        except SystemExit: duas = True
        explica = eu is None or all(any(x.strip().startswith(f"{a} ") and '→' in x for x in L) for a in T.ATRIBUTOS)
        par = [x for x in (E['gente'].get(eu) or {}).get('marca', {}).get('par') or []] if eu else []
        return dict(n=len(E['gente']), cresce=cresce, ruins=ruins, todos=todos, duas=duas, explica=explica, P=P, dt=dt, par=par, eu=E['gente'][eu]['nome'] if eu else None,
                    novos={a: E['gente'][eu]['atributos'][a] for a in T.ATRIBUTOS} if eu else {}, uso=atributos.uso(E['gente'][eu]) if eu else {})


def _ja_entrou(src):
    """o save `src` (só lido, numa cópia) que já tem o marco da entrada: o que ela deixou. None se ainda não entrou"""
    import atributos
    with rascunho() as d:
        shutil.copytree(src, d, dirs_exist_ok=True)
        E = estado.carrega(); W = (E.get('mundo') or {}).get('oculto') or {}
        if W.get(TA.MARCO) is None: return None
        try: atributos.entrada(estado.carrega()); duas = False
        except SystemExit: duas = True
        return dict(n=len(E['gente']), dia=W[TA.MARCO], todos=all(atributos.tem_doze(p) for p in E['gente'].values()), duas=duas, P=estado.valida(E))


def at8(n):
    out = []; ok = True
    for nome in ('ensaio', 'mundo'):
        src = os.path.join(AQUI, nome)
        if not os.path.exists(os.path.join(src, 'relogio.json')): out.append(f"{nome}/: não há save"); continue
        j = _ja_entrou(src)
        if j:                                   # (a fase 4) o save que já recebeu a entrada (o Mestre a rodou e guardou): confere-se o que ela deixou, e que a segunda recusa
            bom = j['todos'] and j['duas'] and not j['P']; ok = ok and bom
            out.append(f"{nome}/ ({j['n']} pessoas): a entrada já rodou neste save (Dia {j['dia']}); os doze em {'todos' if j['todos'] else 'NEM TODOS'}; "
                       f"a segunda vez {'recusa' if j['duas'] else 'NÃO RECUSA'}; o estado {'inteiro' if not j['P'] else 'QUEBRADO: ' + j['P'][0]}")
            continue
        r = _entrada_em(src); bom = not r['ruins'] and r['todos'] and r['duas'] and r['explica'] and not r['P'] and r['cresce'] <= TA.MESA_MAIS; ok = ok and bom
        out.append(f"{nome}/ ({r['n']} pessoas, {r['dt']:.1f}s): os seis de antes iguais em todos{'' if not r['ruins'] else ' MENOS ' + ', '.join(r['ruins'][:5])}; os doze em {'todos' if r['todos'] else 'NEM TODOS'}; "
                   f"a segunda vez {'recusa' if r['duas'] else 'NÃO RECUSA'}; {r['eu'] or 'sem personagem'}" + (f" com o uso dos dias vividos ({', '.join(f'{a} +{v}' for a, v in r['uso'].items()) or 'nenhum ponto'}) explicado {'atributo por atributo' if r['explica'] else 'PELA METADE'}" if r['eu'] else '')
                   + (f"; o ponto que espera: {' ou '.join(r['par'][0])}" if r['par'] else '') + (f"; a MESA ganhou {r['cresce']} bytes (o teto: {TA.MESA_MAIS})" if r['eu'] else '')
                   + f"; o estado {'inteiro' if not r['P'] else 'QUEBRADO: ' + r['P'][0]}")
    return [('AT8 A ENTRADA (numa cópia do ensaio/ e do mundo/: nada se escreve neles): os seis de antes iguais em todos (o personagem só ganha o uso, à parte); os seis novos nascem em todos; '
             'a segunda vez recusa; o personagem com o uso retroativo explicado ponto a ponto; a MESA ganha no máximo 0,4 KB; o estado inteiro', ' · '.join(out), ok)]


# ---------- AT10 o tempo ----------
def at10(n, sementes=(1, 2)):
    """o ano do mundo (o provas_ano, sem personagem) com a regra dos doze, contra o mesmo mundo sem o marco (os seis novos se leem 50, ninguém ganha uso): o tempo de cada um"""
    import gera, regiao
    t = {True: 0.0, False: 0.0}
    for s in sementes:
        for doze in (False, True):
            E, _ = quieto(gera.mundo, s)
            if not doze: E['mundo']['oculto'].pop(TA.MARCO, None)
            t0 = time.process_time(); quieto(regiao.anda, E, 364); t[doze] += time.process_time() - t0      # (Dia 310) o tempo do PROCESSO, e não o do relógio: com a máquina cheia, o relógio media os vizinhos (+107% num ano igual)
    r = t[True] / t[False] if t[False] else 1
    return [('AT10 O TEMPO: o ano do mundo com os doze e o uso, até 10% mais lento que o mesmo ano sem a regra',
             f"{len(sementes)} anos de cada: com a regra {t[True]:.1f}s, sem {t[False]:.1f}s ({(r - 1) * 100:+.1f}%)".replace('.', ','), r <= 1.10)]


# ---------- AT11 a AT13 O PESO NOVO FORA DA LUTA (Dia 310: projeto/etapa_310/DESENHO.md, seção 2) ----------
P50 = 5; P40 = 0; P70 = 12         # a faixa, em pontos de chance: quem tem 50 fica a até isto de hoje; quem tem 40, perde; quem tem 70 ganha ao menos isto de quem tem 50
DEGRAU = 15                        # ... e um ponto de atributo nunca vale mais que isto de uma vez (sem o meio dado, do 49 para o 50 eram 20; com ele, são 11, e o maior passo é o do 45: 14)
# o contrato pedia de 12 a 25 para o 70: o teto só cabe no teste fácil. A regra é do jogador (o bônus dobra e cada 10 põe 1d6): entre o 50 e o 70 são 11 pontos no dado, e no teste do meio da
# escada 11 pontos valem perto de 40 em cem. A prova mede e diz; o teto não é meta.


def _fixos():
    """os testes FIXOS de fora da luta (o número não vem de ninguém): (o nome, o número de ANTES do peso novo, o que soma, o número de HOJE, lido do motor)"""
    import caca, manha, provas_mundo as PM, tabelas_caca as K, tabelas_regiao as R, tabelas_fio as TF, tabelas_lacos as TL, tabelas_masmorra as TMM, tabelas_classes as TC
    E = PM.vila(3); ach = lambda c: manha.contra(E, 'eu', 'achar', c)[0]; arr = lambda c: manha.contra(E, 'eu', 'arrombar', c)[0]
    return [('o rastro', 20, 0, T.cd(K.RASTRO_BASE)), ('a coleta Comum', 20, 0, caca.coleta_base(0)), ('a coleta Incomum, de Iniciante', 28, 2, caca.coleta_base(1)), ('achar a armadilha Comum', 20, 0, ach(0)),
            ('achar a Incomum', 26, 0, ach(1)), ('arrombar no ombro a porta Comum', 32, 0, arr(0)), ('escutar à porta', 22, 0, manha.contra_escutar()), ('escapar da pedra Comum', 20, 0, T.cd(TMM.ESQUIVA[0])),
            ('o sono que derruba', 28, 0, T.cd(M.SONO_CAI[1])), ('o exame da classe', 24, 0, T.cd(TC.EXAMES['tiro']['teste'][1])), ('a mais uma poção', 28, 0, T.cd(T.ENJOO[0]) + T.ENJOO[1]),
            ('fugir de 3 na estrada', 23, 0, T.cd(R.VIAGEM['fuga']) + 3), ('investigar a frente', 24, 0, T.cd(R.INVESTIGA['contra']) + R.INVESTIGA['cat']), ('investigar o fio', 24, 0, T.cd(TF.INVESTIGA_CONTRA)),
            ('a corte', 26, 0, T.cd(TL.CORTE_CONTRA))]


def at11(n):
    """a tabela do peso novo: em cada teste fixo, a chance de antes (2d20 + atributo ÷ 10) e a de hoje, de quem tem 40, 50 e 70; e o passo de 5 em 5 pontos, sem salto"""
    antes = lambda a, mais, cd: 100 * T.chance_teste(cd - a // 10 - mais); hoje = lambda a, mais, cd: 100 * T.chance_teste(cd - T.bonus(a) - mais, a); L = []; ruins = []; salto = 0; ganhos = []
    for nome, c0, mais, c1 in _fixos():
        x = {a: (antes(a, mais, c0), hoje(a, mais, c1)) for a in (40, 50, 70)}; g = x[70][1] - x[50][1]; ganhos.append(g)
        if not (abs(x[50][1] - x[50][0]) <= P50 and x[40][1] < x[40][0] - P40 and g >= P70): ruins.append(nome)
        esc = [hoje(a, mais, c1) for a in range(40, 101)]; salto = max(salto, max(b - a for a, b in zip(esc, esc[1:]))); sobe = all(b >= a - 1e-9 for a, b in zip(esc, esc[1:]))
        if not sobe: ruins.append(nome + ' (desce)')
        L.append(f"{nome} {c0} → {c1}: " + ' '.join(f"{a} {v[0]:.0f}→{v[1]:.0f}" for a, v in x.items()))
    if salto > DEGRAU: ruins.append(f'o salto de {salto:.0f}')
    medias = [T.media_atr(a) for a in range(40, 101, 5)]; liso = all(2 <= b - a <= 3 for a, b in zip(medias, medias[1:]))
    return [('AT11 O PESO NOVO, TESTE A TESTE: em cada teste fixo de fora da luta, quem tem 50 fica a até 5 pontos de antes, quem tem 40 perde, e quem tem 70 ganha 12 ou mais de quem tem 50; subir o atributo nunca '
             f'piora, e nenhum ponto a mais vale mais de {DEGRAU} de uma vez (o meio dado: cada 5 pontos valem 2 a 3 no dado)',
             ' · '.join(L) + f". O ganho do 70 sobre o 50: de {min(ganhos):.0f} a {max(ganhos):.0f} pontos; o maior salto de um ponto de atributo: {salto:.0f}; a média do atributo de 40 a 100, de 5 em 5: "
             + ' '.join(f'{m:g}'.replace('.', ',') for m in medias) + (f". FORA: {', '.join(ruins)}" if ruins else ''), not ruins and liso and T.PESO_NOVO and not T.PESO_NA_LUTA and not T.D4_NA_LUTA)]


def at12(n):
    """a mesa diz o dado: a linha do teste (teste.diz) traz os dados do atributo e a soma dela fecha com o total; a conta escrita antes do dado (a caça, a fala) diz os mesmos dados; e o que a
    conta exata promete, o dado de verdade dá"""
    import re, teste, caca, fala, manha
    E = vila(5, doze=False); p = E['gente']['eu']; ruins = []; k = 0
    estado.aplica(E, 'gera', [['lugar', 'nasce', 'mata', dict(nome='a Mata', em='na Mata', tipo='ermo', estoque={})]], texto='o ermo da prova'); quieto(caca.povoa, E, 'mata', 'floresta', 1, vizinho='vila')
    num = lambda s: int(s.replace('−', '-'))
    for v in (22, 40, 45, 50, 57, 63, 75, 88, 100):
        p['atributos'].update({a: v for a in TA.ANTIGOS}); quer = T.dados_diz(v)
        for _ in range(max(6, n // 20)):
            r = teste.rola(E, 'a prova', 'Força', 30, mais=2, quem='eu'); l = teste.diz(E, r); k += 1; m = re.search(r': ([\d+]+) e ([\d+]+), (?:([\dd+]+) \(([\d+]+)\), )?([+−]\d+) de Força', l)
            soma = sum(int(x) for x in (m.group(1) + '+' + m.group(2) + ('+' + m.group(4) if m.group(4) else '')).split('+')) + num(m.group(5)) + 2 if m else None
            if not m or (m.group(3) or '') != quer or soma != r['total'] or f"= {r['total']}" not in l: ruins.append(f'{v}: {l}')
        E['turno']['dados'].clear()
        cv = '\n'.join(caca.ver(E, 'eu')); quer_atr = T.atr_diz(v).replace('-', '−')
        menos = lambda x: x.replace('+ −', '− ')
        if menos(f'O rastro: 2d20 + {quer_atr} contra {T.cd(20)}') not in cv or menos(f'A coleta: 2d20 + {quer_atr} (minério') not in cv or '+ −' in cv or f'{caca.coleta_base(2)} na Rara' not in cv: ruins.append(f'{v}: a caça não diz "{quer_atr}"')
        c = fala.conta(E, 'eu', None, 'medio'); f_ = fala.diz_conta(E, c); k += 1
        if (('+ ' + quer + ' ') if quer else '2d20 +') not in f_ and v >= 25: ruins.append(f'{v}: a fala não diz os dados: {f_}')
        if c['cd'] != 25 + 6 + c['vont'] or f"25 + 6 por degrau + {c['vont']} da Vontade" not in f_: ruins.append(f'{v}: a fala não diz o número: {f_}')
    # a conta exata contra o dado: a fala, a manha e a coleta pela mesma conta (tabelas.chance_teste), e o dado do mundo (tabelas.dados_rola)
    N = max(300, 4 * n); R = random.Random(310); medidos = []
    for v in (45, 50, 67, 75):
        p['atributos'].update({a: v for a in TA.ANTIGOS}); ex, contra, _ = manha.chance(E, 'eu', 'achar', cat=1); passou = 0
        for _ in range(N): passou += manha.testa(E, 'eu', 'achar', cat=1)['passou']; E['turno']['dados'].clear()
        folga = 4 * math.sqrt(ex * (1 - ex) / N) + 0.005; medidos.append(f"{v}: {_p(100 * ex)} na conta, {_p(100 * passou / N)} no dado")
        if abs(passou / N - ex) > folga: ruins.append(f'{v}: a conta e o dado não batem')
        md = sum(T.dados_rola(v, lambda f: R.randint(1, f)) for _ in range(4000)) / 4000
        if abs(md - (T.media_atr(v) - T.bonus(v))) > 0.3: ruins.append(f'{v}: o dado do mundo dá {md:.2f}')
    return [('AT12 A MESA DIZ O DADO: a linha de cada teste traz os dados do atributo (1d6 a cada 10 acima de 40, e 1d3 no 5 do meio) e a soma escrita fecha com o total; a conta mostrada antes (a caça, a coleta, a fala) '
             'diz os mesmos dados e o mesmo número; e a chance da conta é a do dado', f"{k} linhas conferidas em 9 valores de atributo; achar a Incomum: {' · '.join(medidos)} ({N} rolagens cada)" + (f". ERRADO: {' | '.join(ruins[:4])}" if ruins else ''), not ruins)]


def at13(n):
    """a fala não conta o peso em dobro (quem ouve não rola: leva metade), e a praga também: 50 contra 50 fica como antes"""
    import fala, magia_mundo, maldicao, tabelas_habilidades as H
    E = vila(6, doze=False); L = []; ruins = []; antes = {'pequeno': 22, 'medio': 28, 'grande': 34, 'absurdo': 40}
    E['gente']['otelo'] = dict(copy.deepcopy(E['gente']['eu']), nome='Otelo', jogador=False, carga={}); p, o = E['gente']['eu'], E['gente']['otelo']
    for deg, c0 in antes.items():
        x = {}
        for a, b in ((50, 50), (70, 50), (70, 70), (50, 70)):
            p['atributos']['Vontade'] = a; o['atributos']['Vontade'] = b; x[(a, b)] = (100 * T.chance_teste(c0 + b // 10 // 2 - a // 10), 100 * fala.conta(E, 'eu', 'otelo', deg)['passa'])
        if abs(x[(50, 50)][1] - x[(50, 50)][0]) > 4: ruins.append(deg)
        L.append(f"{H.FALA_DIZ[deg]}: " + ' '.join(f"{a}×{b} {v[0]:.0f}→{v[1]:.0f}" for (a, b), v in x.items()))
    p['atributos'].update(Afinidade=50); o['atributos']['Vontade'] = 50; p['maestria'] = {'pacto': 4}; fir = maldicao.firmeza(E, 'otelo'); conj = int(magia_mundo.conjuracao(E, 'eu', 'pacto', visivel=True))
    a0 = 100 * T.chance_teste(math.ceil(fir) - conj); a1 = 100 * T.chance_teste(magia_mundo.praga_contra(E, 'otelo') - conj, n=T.dados_meia(50))
    if abs(a1 - a0) > P50: ruins.append('a praga')
    return [('AT13 A FALA NÃO CONTA EM DOBRO: quem ouve não rola e leva metade do peso novo; 50 de Vontade contra 50 fica a até 4 pontos de antes em cada degrau (e a praga, a até 5)',
             ' · '.join(L) + f"; a praga de quem tem Afinidade 50 em quem tem Vontade 50: {a0:.0f}→{a1:.0f}" + (f". FORA: {', '.join(ruins)}" if ruins else ''), not ruins)]


METAS = dict(AT1=at1, AT2=at2, AT3=at3, AT4=at4, AT5=at5, AT6=at6, AT7=at7, AT8=at8, AT9=at9, AT10=at10, AT11=at11, AT12=at12, AT13=at13)


def provas(n=300, so=None):
    res = []
    for k, f in METAS.items():
        if so and k not in so: continue
        with rascunho(): res += f(n)
    return res


def main():
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    n = int(pos[0]) if pos else 300; so = op['so'].split(',') if op.get('so') else None
    print(f'BANCO DOS ATRIBUTOS (a etapa dos atributos: AT1 a AT10; o peso novo: AT11 a AT13) · N = {n}\n')
    res = provas(n, so)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} metas passam.')
    return all(p for _, _, p in res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
