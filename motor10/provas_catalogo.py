#!/usr/bin/env python3
"""provas_catalogo.py — MOTOR 10: AS PROVAS DO CATÁLOGO (a equipe do Dia 310: nenhuma habilidade muda).

CT1 O FARO DE TRILHA: soma nas duas contas do rastro (o que a mesa lê e o dado são o mesmo número), enxerga no escuro sem passar do que o escuro tira, e a marca vem.
CT2 O PASSO MANSO: soma no andar escondido e no escutar; a falha por pouco não o entrega (na sala, com o dragão, na rua); do Mestre, quem não esperava ninguém perde o primeiro turno.
CT3 A MARCHA LONGA: o dia de caminho cansa menos em quem a tem e em quantos o grau deixa, uma conta por dia, nunca abaixo de zero.
CT4 A PICADA: a estrada comprida e o ermo longe encurtam pelo que a mesa disse antes; pede corte, cansa, fica aberta do Perito; não soma com o Pé de Estrada.
CT5 A MEDIDA CERTA: a leva que erra por pouco sai com a dose que se salva; a que vai bem rende a dose a mais (nunca no remédio, no elixir, nem junto da de uma única); a chance da mesa já a conta.
CT6 O TRAÇO FIEL: a gravação aguenta a parte ruim, a falha estraga menos, e `gravar ... conta` diz antes do dado; no Grão-Mestre a peça não se estraga.
CT7 O LER A PEÇA: o que o inimigo veste sai na linha dele; a mira muda no Mestre; a maldição que ninguém leu aparece antes de vestir.
CT8 O PENHOR: o "falha por" vira "sim, e você me deve"; cumprida e quebrada pesam; uma por pessoa.
CT9 O OLHO DE AVALIADOR: os três jeitos, o preço, o querer da semana e o que pesa; no negócio, soma; no Grão-Mestre, a oferta que fecha sem dado.
CT10 A VOZ DA PRAÇA: um dado para todos os que ouvem, contra o mais duro; um não cobra de todos.
CT11 A PALAVRA FIRME, O FIO E A AMEAÇA: o que muda em cada grau.
CT12 O BENZIMENTO: soma na coragem e na Firmeza de quem se benzeu, até o amanhecer (a virada incluída), e em mais ninguém.
CT13 O RISCO DO TALHO: o efeito de regra da peça alheia entra no livro, por estudo e um dado; o livro abre uma obra por mês com ele, num dos lugares dela.
CT14 NA OFICINA E NA CURA: o Malho, a Paciência, o Brio, a Têmpera, o Reparo, o Trato, a Mão que Esquenta e o Ferro em Brasa: o que muda em cada grau, na obra e no ferido.
CT15 QUEM LANÇA, QUEM VELA E QUEM TEIMA: a Mana Curta, a Mão no Rito, a Corrente, a Vigília e a Teima, em cada grau.
CT16 NA LUTA: o Romper a Linha passa para o outro lado e bate pelas costas, tantas vezes por luta; o Ler a Peça diz o que o inimigo veste; o Eco de Golpe guarda a técnica que feriu, na chance do grau.
CT17 A ÁRVORE: não vende o que nunca serve com a arma dela; diz antes da compra o que não serve com a de hoje; o nó da habilidade que a pessoa já tem sobe um grau dela, ou diz por que não.
CT18 AS ÚNICAS QUE SE SENTEM: os números que mudaram, o lobo que joga sozinho, o limo que poupa os seus, e a mesa que conta onde e quando a única volta (a medida delas é a LU2, no provas_unicas.py).
HB17 NENHUMA MUDA: cada chave do catálogo tem quem a leia (LEITOR) e, na cena mínima, com e sem ela, o número muda.
HB18 NENHUM GRAU MUDO: cada habilidade, em cada degrau, muda um número, e a tela da subida o diz.
CT19 A TELA NÃO MENTE: o `habilidade.py ver` de cada uma, a medida que não cai, o nome sem acento, o preço da única dito uma vez, o plural, e o selo e o cruzamento que avisam como os outros nós.
CT20 QUEM DIZ "DE UM MESTRE" TEM MESTRE: cada técnica de antes que promete mestre tem quem a ensine, no mundo novo e no save que recebe a entrada.

Uso: python3 provas_catalogo.py [N] [so=CT1,HB17,...]
"""
import copy, inspect, os, re, sys, importlib
import tabelas as T, tabelas_mundo as M, tabelas_habilidades as H, tabelas_catalogo as C
import estado, habilidade as HB, catalogo as CT, luta, teste
import provas_bancada as PB
from provas_bancada import quieto, recusa, prata, descansa


def _fim(nome, R): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:8]) if mau else ''), not mau)
def poe(E, pid, k, g, origem=None):
    """a pessoa com a habilidade k no grau g (a prova não mede como se chega lá)"""
    E['gente'][pid].setdefault('habilidades', {})[k] = dict(grau=g, marcas=0, origem=origem or ('legado' if g == H.GM else 'mestre'), desde=1, dia_grau=0, feitos=[dict(dia=1, como='a prova')] * max(0, g - 3), usada=None); return E


def mundo(hab=None, lugar=None):
    """o mundo da prova, com a pessoa inteira e as habilidades pedidas ({chave: grau})"""
    E, pid = PB.mundo(); descansa(E, pid)
    for k, g in (hab or {}).items(): poe(E, pid, k, g)
    if lugar: E['gente'][pid]['lugar'] = lugar
    return E, pid


def outro(E, pid, n=1):
    """n pessoas vivas do lugar, que podem andar com ela"""
    lid = E['gente'][pid]['lugar']; qs = [q for q, x in E['gente'].items() if q != pid and x['estado'] == 'vivo' and x['lugar'] == lid and x.get('idade', 30) > 15]
    if len(qs) < n:
        for q, x in E['gente'].items():
            if len(qs) >= n: break
            if q != pid and q not in qs and x['estado'] == 'vivo' and x.get('idade', 30) > 15: x['lugar'] = lid; qs.append(q)
    for q in qs[:n]: E['gente'][q]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][q]['habilidades'] = {}
    return qs[:n]


class margem:
    """com margem(m): o próximo dado do personagem sai com esta margem (a prova mede o que cada faixa faz, não a sorte)"""
    def __init__(self, m): self.m = m
    def __enter__(self):
        self.velho = teste.rola
        def rola(*a, **k): r = self.velho(*a, **k); r['total'] = r['contra'] + self.m; r['passou'] = self.m >= 0; return r
        teste.rola = rola
    def __exit__(self, *x): teste.rola = self.velho


def marcas(E, pid, k): return E['gente'][pid]['habilidades'][k]['marcas']


# ============================================================ NO CAMINHO ============================================================
def ermo_de(E, blocos):
    """(um ermo a tantos blocos, o povoado de onde se vai a ele)"""
    for k, l in E['lugares'].items():
        if l.get('tipo') == 'ermo' and l.get('longe') == blocos:
            v = next((v for v in l['vizinhos'] if (E['lugares'][v].get('pop') or 0) > 0), None)
            if v: return k, v
    sys.exit(f'o mundo da prova não tem ermo a {blocos} blocos')


def ct1(n):
    import caca, tabelas_caca as K
    R = {}
    for g in range(6):
        E, pid = mundo({'faro_trilha': g}); p = E['gente'][pid]; E0, _ = mundo(); p0 = E0['gente'][pid]
        R[f'a conta da mesa, {H.CURTO[g]}'] = caca._soma(E, p, 'rastro') - caca._soma(E0, p0, 'rastro') == H.num('faro_trilha', 'mais', g)
        R[f'no escuro, {H.CURTO[g]}'] = CT.faro(E, p, True) - CT.faro(E, p) == min(H.num('faro_trilha', 'noite', g), -K.RASTRO_ESCURO)
    er, casa = ermo_de(mundo()[0], 1); E, pid = mundo({'faro_trilha': 3}, casa); vis = caca._soma(E, E['gente'][pid], 'rastro'); r0 = None
    for i in range(30):                                     # o dado da procura leva a mesma soma que a mesa leu, e diz o nome
        F = copy.deepcopy(E); quieto(caca.sair, F, pid, er, None, 1); r0 = next((r for r in F['turno']['dados'] if 'rastrear' in r['o_que']), None)
        if r0: break
    R['o dado leva a conta da mesa'] = bool(r0) and r0['mais'] + r0['pena'] == vis; R['o dado diz o nome'] = bool(r0) and '(com o Faro de Trilha +2)' in teste.diz(F, r0)
    R['a marca vem'] = marcas(F, pid, 'faro_trilha') > 0 or H.dureza(1 - CT.chance_do(F, r0)) == 1
    # o rastro de sangue leva também
    E, pid = mundo({'faro_trilha': 5}, casa); quieto(caca.sair, E, pid, er, None, 3); s = caca.saida(E['gente'][pid]); esp = next(e for e in caca.bichos_de(E, er) if not caca._E(e)['chefe'])
    if s:
        s = dict(s, fase='procura', encontro=None, sangue=dict(especie=esp, feridos=[dict(pv=9, feridas=[])], escuro=False, vezes=0, quando=estado.agora(E))); caca._marca(E, pid, s, 'a prova'); k0 = len(E['turno']['dados']); quieto(caca.sangue, E, pid)
        r1 = next(r for r in E['turno']['dados'][k0:] if 'sangue' in r['o_que']); R['o sangue também'] = any(x[1] == 4 for x in r1.get('unica') or [])
    R['o estado fica inteiro'] = not estado.valida(E)
    return _fim('CT1 O FARO DE TRILHA', R)


def _na_masmorra(E, pid):
    import masmorra
    mid = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'masmorra' and l.get('longe') == 1); E['gente'][pid]['lugar'] = E['lugares'][mid]['vizinhos'][0]; quieto(masmorra.descer, E, pid, mid)
    return mid, E['gente'][pid]['marca']['masmorra'], [k for k, l in E['lugares'].items() if l.get('masmorra') == mid and masmorra.ocupada(E, k) and not l.get('dragao')]


def ct2(n):
    import manha, masmorra, unica_gente
    R = {}
    for t_, contra in (('escondido', 34), ('escutar', 30)):
        base = manha.chance(*mundo(), t_, contra=contra)[0]; ant = base
        for g in range(6):
            E, pid = mundo({'passo_manso': g}); ch = manha.chance(E, pid, t_, contra=contra)[0]; r = quieto(manha.testa, E, pid, t_, contra=contra)
            R[f'{t_} {H.CURTO[g]}: a mesa'] = ch >= ant and ch > base; ant = ch; R[f'{t_} {H.CURTO[g]}: o dado é o da mesa'] = abs(CT.chance_do(E, r) - ch) < 1e-9; R[f'{t_} {H.CURTO[g]}: o nome'] = f"o Passo Manso +{H.num('passo_manso', 'mais', g)}" in teste.diz(E, r)
    E, pid = mundo({'passo_manso': 3}); R['não soma no que não é calado'] = manha.chance(E, pid, 'desarmar', cat=0)[0] == manha.chance(*mundo(), 'desarmar', cat=0)[0]
    fake = lambda m: dict(quem=pid, teste='escondido', passou=m >= 0, margem=m)
    R['a falha por pouco'] = CT.por_pouco(E, fake(-2)) and not CT.por_pouco(E, fake(-3)) and not CT.por_pouco(E, fake(1)); R['sem ela, falhou é falhou'] = not CT.por_pouco(mundo()[0], fake(-1))
    # a sala que não esperava ninguém
    def sala(g, at):
        E, pid = mundo({'passo_manso': g} if g is not None else None); mid, d, salas = _na_masmorra(E, pid); s = salas[0]; E['lugares'][s]['atento'] = at; E['lugares'][mid]['alarme'] = 0; L = []
        return E, pid, quieto(masmorra._ve_quem, E, pid, s, L), L
    _, _, e4, L4 = sala(4, 0); _, _, e3, _ = sala(3, 0); _, _, e0, _ = sala(None, 0); R['do Mestre, a sala perde o primeiro turno'] = e4['surpresa'] == 'B' and any('o Passo Manso' in x for x in L4) and e3['surpresa'] is None and e0['surpresa'] is None
    R['a sala em alerta, não'] = all(sala(4, 1)[2]['surpresa'] != 'B' for _ in range(3))
    E, pid, e4, _ = sala(4, 0); E['gente'][pid]['marca']['masmorra'].update(fase='encontro', encontro=e4); R['a mesa diz'] = 'NINGUÉM OUVIU O GRUPO CHEGAR' in '\n'.join(masmorra.le_encontro(E, pid))
    E, pid = mundo({'passo_manso': 4}); L = []; R['o bicho do acaso é dele'] = CT.calado(E, pid, dict(viu='bicho', especie='lobo', n=1), L)['viu'] == 'caçador' and CT.calado(E, pid, dict(viu='eles', tipo='bicho'), L)['viu'] == 'nós' and CT.calado(E, pid, dict(viu='eles', tipo='bando'), L)['viu'] == 'eles' and len(L) == 2
    R['a falha por pouco não dá surpresa a eles'] = CT.calado_ali(E, pid, 'eles', 'A', 1, fake(-2), L) is None and CT.calado_ali(E, pid, 'eles', 'A', 1, fake(-9), L) == 'A'
    # na rua: a falha é escrita, e a que foi por pouco não tem dono
    ts = []
    for i in range(200):                                    # (cai por pouco em 8 de cada 100: com 60 a prova às vezes não via nenhuma)
        E, pid = mundo({'passo_manso': 3}); ts.append((quieto(unica_gente.escondido, E, pid), E['turno']['dados'][-1]))
    R['na rua, a falha por pouco'] = all(('pisa em falso' in t) == (-2 <= r['total'] - r['contra'] < 0) for t, r in ts) and any('pisa em falso' in t for t, r in ts)
    return _fim('CT2 O PASSO MANSO', R)


def ct3(n):
    import ato, viagem, regiao
    R = {}
    for g in (None, 0, 1, 3, 5):
        E, pid = mundo({'marcha_longa': g} if g is not None else None); qs = outro(E, pid, 3); casa = E['gente'][pid]['lugar']; d0 = E['relogio']['dia']; CT.disse(E)
        quieto(ato.passa, E, pid, 3, 'viagem', esforco='leve', com=qs, uso='estrada'); c = [E['gente'][q]['corpo']['cansaco'] for q in [pid] + qs]; L = CT.disse(E)
        n_ = H.num('marcha_longa', 'cansaco', g) if g is not None else 0; qt = H.num('marcha_longa', 'quantos', g) if g is not None else 0
        R[f"{H.CURTO[g] if g is not None else 'sem'}: três blocos no dia, cansaço {c}"] = c == [3 - n_ if i == 0 and g is not None or 0 < i <= qt else 3 for i in range(4)] and (bool(L) == (g is not None)) and (g is None or f'−{n_} de cansaço' in L[0])
    E, pid = mundo({'marcha_longa': 5}); quieto(ato.passa, E, pid, 1, 'viagem', esforco='leve', uso='estrada'); R['nunca abaixo de zero'] = E['gente'][pid]['corpo']['cansaco'] == 0 and not estado.valida(E)
    m0 = marcas(E, pid, 'marcha_longa'); quieto(ato.passa, E, pid, 1, 'viagem', esforco='leve', uso='estrada'); R['a marca é uma por dia'] = marcas(E, pid, 'marcha_longa') - m0 <= 2
    E, pid = mundo({'marcha_longa': 5}); quieto(ato.passa, E, pid, 2, 'esperar', esforco='leve'); R['só no caminho a pé'] = E['gente'][pid]['corpo']['cansaco'] == 2
    return _fim('CT3 A MARCHA LONGA', R)


def ct4(n):
    import caca, viagem, regiao, masmorra
    R = {}
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; ests = sorted(((E['lugares'][e]['longe'], e, o) for e, o in regiao.estradas(E, lid)), reverse=True); lg, est, dest = ests[0]
    for g in range(6):
        E, pid = mundo({'picada': g}); x = CT.picada(E, pid, est, lg); R[f'a estrada de {lg}, {H.CURTO[g]}'] = (isinstance(x, dict) and x['ida'] == lg - 1) == (lg >= H.num('picada', 'mata', g))
    E, pid = mundo({'picada': 3}); mesa = '\n'.join(regiao.mesa(E)); t = quieto(viagem.ir, E, pid, dest); R['a mesa diz antes'] = f'{lg} blocos, {lg - 1} abrindo a picada' in mesa; R['o caminho encurta'] = f'{lg - 1} blocos, e não {lg}' in t
    dia = 1; R['fica aberta do Perito'] = E['gente'][pid]['marca']['picadas'] == {est: dia + 7} and not estado.valida(E)
    quieto(viagem.larga, E, pid, 'a prova') if isinstance(E['gente'][pid]['marca'].get('viagem'), dict) else None
    E['gente'][pid]['lugar'] = lid; descansa(E, pid); x = CT.picada(E, pid, est, lg); R['por ela, sem cansaço'] = x['aberta'] == 8 and x['cansa'] == 0
    E, pid = mundo({'picada': 3})
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid and it.get('familia') in C.CORTA: it['familia'] = 'maça'
    x = CT.picada(E, pid, est, lg); R['sem corte, diz o que falta'] = isinstance(x, str) and 'peça de corte' in x
    er, casa = ermo_de(E, 2)
    for g in (None, 1, 2):
        E, pid = mundo({'picada': g} if g is not None else None, casa); reg = {}; ef = []; L = []; ida = CT.abre_picada(E, pid, er, 2, [], reg, ef, L); R[f"o ermo a 2, {H.CURTO[g] if g is not None else 'sem'}"] = (ida, reg.get('picada', 0), len(ef)) == {None: (2, 0, 0), 1: (2, 1, 1), 2: (1, 1, 1)}[g]
    E, pid = mundo({'picada': 2}, casa); t0 = estado.agora(E); R_ = quieto(caca.sair, E, pid, er, None, 1)
    if R_['fase'] == 'fim': R['a saída inteira leva menos'] = estado.agora(E) - t0 == 3
    er1, casa1 = ermo_de(E, 1); E, pid = mundo({'picada': 5}, casa1); R['o ermo a 1 não encurta'] = CT.picada(E, pid, er1, 1) is None
    # o Pé de Estrada vale o maior
    E, pid = mundo({'picada': 3}); E['gente'][pid]['dons_feitos'] = {}; import dons; velho = dons.feitos; dons.feitos = lambda p: ['pe_estrada'] if p.get('jogador') else velho(p)
    try: t = quieto(viagem.ir, E, pid, dest)
    finally: dons.feitos = velho
    R['não soma com o Pé de Estrada'] = 'PICADA' not in t
    return _fim('CT4 A PICADA', R)


# ============================================================ NA BANCADA ============================================================
def botica(hab=None):
    E, pid = mundo(hab); l = E['lugares'][E['gente'][pid]['lugar']]; l['botica'] = l['runas'] = 3; E['gente'][pid]['maestria']['arcano'] = 4; return E, pid


def ct5(n):
    import alquimia, oficio, bancada
    R = {}
    for g in (None, 0, 1, 3, 4, 5):
        nm = H.CURTO[g] if g is not None else 'sem'; erra = H.num('medida_certa', 'erra', g) if g is not None else 0; k = H.num('medida_certa', 'pocoes', g) if g is not None else 0
        for m in (-5, -erra - 1, -max(1, erra), 0, 5, 6):
            E, pid = botica({'medida_certa': g} if g is not None else None); a0 = dict(E['gente'][pid]['carga'])
            with margem(m): x = quieto(alquimia.fazer, E, pid, 'cura', 'Incomum')
            c = E['gente'][pid]['carga']; d1, d0 = (c.get(f'cura:{i}', 0) - a0.get(f'cura:{i}', 0) for i in (1, 0)); ok = m >= -erra; quer = (2 + (k if m >= 6 else max(0, k - 1)), 0) if ok else (0, 2) if m > -5 else (0, 0)
            R[f'{nm} por {m}: {(d1, d0)}'] = (d1, d0) == quer and x['fim'] == ('acertou' if ok else 'abaixo' if m > -5 else 'perdeu') and ('Medida Certa segura' in x['texto']) == (ok and m < 0) and not estado.valida(E)
    E, pid = botica({'medida_certa': 2}); E0, _ = botica(); k, k0 = (oficio.conta(w, pid, 1, 'alquimia') for w in (E, E0)); t = alquimia.pede(E, pid, 'cura', 'Incomum')
    R['a chance da mesa é a do dado'] = abs(k['acerta'] - oficio.chance_de(k['contra'] - k['soma'] - 2)) < 1e-9 and k['acerta'] > k0['acerta'] and f"acerta {k['acerta']:.0%}" in t and 'falha por até 2 ainda acerta: a Medida Certa' in t
    R['a mesa diz as doses'] = 'rende 2 doses (3 se passar por 6 ou mais, pela Medida Certa)' in t and 'Medida Certa' not in alquimia.pede(E0, pid, 'cura', 'Incomum'); R['o do Grão-Mestre'] = 'rende 2 doses (3 pela Medida Certa; 4 se passar por 6 ou mais)' in alquimia.pede(botica({'medida_certa': 5})[0], pid, 'cura', 'Incomum')
    R['nem o elixir nem o remédio'] = all(CT.medida(E['gente'][pid], a, c, 9)['mais'] == 0 for a, c in (('cura', 3), ('remédio', 0), ('sangue', 3))); mc = dict(mais=1, deu=0); R['nunca junto da única'] = CT.doses(3, 2, mc) == 3 and mc['deu'] == 0 and CT.doses(2, 2, dict(mais=1, deu=0)) == 3 and CT.doses(1, 2, dict(mais=1, deu=0)) == 2
    descansa(E, pid)
    with margem(7): quieto(alquimia.fazer, E, pid, 'cura', 'Incomum')
    R['a marca vem'] = marcas(E, pid, 'medida_certa') > 0 or CT._chance_obra(E['gente'][pid], E['turno']['dados'][-1], 'medida_certa') > .9
    return _fim('CT5 A MEDIDA CERTA', R)


def ct6(n):
    import encanto, oficio, bancada, itens
    cheio = quieto(_grau_cheio); R = {'o encanto da prova tem grau a perder': cheio >= 1}; arma = lambda E, pid: next(i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it['tipo'] == 'arma')
    for g in (None, 0, 2, 5):
        nm = H.CURTO[g] if g is not None else 'sem'; erra = H.num('traco_fiel', 'erra', g) if g is not None else 0; d = H.num('traco_fiel', 'dur', g) if g is not None else 5
        for m in (-7, -4, -erra or -1, 3):
            E, pid = botica({'traco_fiel': g} if g is not None else None); iid = arma(E, pid); E['itens']['itens'][iid].update(encantos=[]); d0 = E['itens']['itens'][iid]['dur'][0]
            with margem(m): x = quieto(encanto.gravar, E, pid, iid, 'escudo')
            it = E['itens']['itens'][iid]; gr = it['encantos'][0]['grau'] if it['encantos'] else None; ok = m >= -erra
            quer = cheio if ok else max(0, cheio - 1) if m > -5 else None
            R[f'gravar {nm} por {m}: grau {gr}, durabilidade {d0 - it["dur"][0]}'] = gr == quer and d0 - it['dur'][0] == (d if m <= -5 else 0) and ('Traço Fiel segura' in x['texto']) == (ok and m < 0) and not estado.valida(E)
    E, pid = botica({'traco_fiel': 3}); iid = arma(E, pid); t = encanto.gravar(E, pid, iid, 'escudo', so_conta=True)['texto']; k = CT.folga_na_conta(E['gente'][pid], oficio.conta(E, pid, E['itens']['itens'][iid]['cat'], 'encanto'), 'traco_fiel')
    R['a conta antes do dado'] = f"acerta {k['acerta']:.0%}" in t and 'falha por até 2 ainda acerta: o Traço Fiel' in t and 'tira 1 de durabilidade' in t and not E['itens'].get('obras')
    with margem(-2): x = quieto(bancada.grava_pedra, E, pid, 'seta', 'Incomum')
    R['a pedra também'] = x['fim'] == 'acertou' and E['gente'][pid]['carga'].get('pedra de seta:1') == 2 and 'Traço Fiel' in x['texto']; R['a conta da pedra'] = 'falha por até 2 ainda acerta' in bancada.grava_pedra(E, pid, 'seta', 'Incomum', so_conta=True)['texto']
    fid = next((i for i, x in E['itens']['itens'].items() if x.get('dono') == pid and x['tipo'] == 'ferramenta'), None) or PB.nasce(E, pid, 'ferramenta', 1, oficio='forja', forma='martelo'); R['a runa de ofício'] = _runa(E, pid, fid)
    R['a marca vem'] = marcas(E, pid, 'traco_fiel') > 0
    return _fim('CT6 O TRAÇO FIEL', R)


def _grau_cheio():
    import encanto
    E, q = botica(); iid = next(i for i, it in E['itens']['itens'].items() if it.get('dono') == q and it['tipo'] == 'arma'); E['itens']['itens'][iid].update(encantos=[])
    with margem(5): encanto.gravar(E, q, iid, 'escudo')
    return E['itens']['itens'][iid]['encantos'][0]['grau']


def _runa(E, pid, fid):
    import encanto, tabelas_oficio as O
    it = E['itens']['itens'][fid]; ch = next((c for c in O.FERRAMENTA_EFEITOS if not estado._efeito_erro(it, {'chave': c, 'runa': True}, novo=True) and not any(e.get('chave') == c for e in it.get('efeitos') or [])), None)
    if not ch: return False
    t = encanto.runa(E, pid, fid, ch, so_conta=True)['texto']; F = copy.deepcopy(E)
    with margem(-2): x = quieto(encanto.runa, F, pid, fid, ch)
    return x['fim'] == 'acertou' and 'Traço Fiel' in x['texto'] and 'perde 1 de durabilidade' in t and any(e.get('runa') for e in F['itens']['itens'][fid]['efeitos'])


def ct7(n):
    import ato, itens, maldicao
    R = {}
    def cena(g):
        E, pid = mundo({'ler_peca': g} if g is not None else None); iid = PB.nasce(E, pid, 'amuleto', 1); quieto(maldicao.amaldicoa_peca, E, iid, 'a praga do nó', 1, 'azar', E['gente'][pid]['lugar'])
        return E, pid, iid
    for g in (None, 0, 3, 4, 5):
        E, pid, iid = cena(g); ve = g is not None and g >= 4; j = itens._janela_mundo(E, E['itens']['itens'][iid]); r = recusa(ato.vestir, E, pid, iid); nm = H.CURTO[g] if g is not None else 'sem'
        R[f'a janela, {nm}'] = ('MALDITA' in j) == ve; R[f'antes de vestir, {nm}'] = ve == bool(r and 'MALDITA' in r and 'mesmo' in r)
        if ve: quieto(ato.vestir, E, pid, iid, None, True); R[f'com `mesmo`, veste ({nm})'] = E['itens']['itens'][iid].get('uso') == 'pescoco'
    return _fim('CT7 O LER A PEÇA FORA DA LUTA', R)


# ============================================================ NA CENA (a fala) ============================================================
def praca(hab=None):
    """o personagem na capital, e quem está ali com nome"""
    E, pid = mundo(hab); lid = E['gente'][pid]['lugar']
    return E, pid, [k for k, x in sorted(E['gente'].items()) if x.get('estado') == 'vivo' and x.get('papel') not in (None, 'criança') and x['lugar'] == lid and not x.get('jogador') and not estado.fora(E, k)]


def ct8(n):
    import fala, gente, ato
    R = {}; dia = lambda E, d: estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA * d]], texto='dias'); quais = lambda E: sum('com um preço' in y['texto'] for y in E['turno']['perguntas'])      # a pergunta do preço, e só ela
    for g in range(6):
        nm = H.CURTO[g]; s = H.num('penhor', 'segura', g); mais, menos = H.num('penhor', 'cumprida', g), H.num('penhor', 'quebrada', g)
        for m in (3, -1, 1 - s, -s, 7):
            E, pid, qs = praca({'penhor': g}); q = qs[0]; hoje = E['relogio']['dia']; pn = CT.penhor_de(E, pid, q, dict(penhor='o conserto do sino', ate=str(hoje + 3))); t = fala.conta_pedido(E, pid, q, 'medio', penhor=pn); a0 = quais(E)
            with margem(m): x, tx = quieto(fala.pede, E, pid, q, 'medio', 'que abra o portão', penhor=pn)
            aberto = q in (E['gente'][pid]['marca'].get('penhor') or {}); quer = 'bem' if m >= 6 else 'preco' if m > -s else 'nao'
            R[f'{nm} por {m}: {x["faixa"]}'] = x['faixa'] == quer and aberto == (quer == 'preco') and f'menos de {s}' in t and quais(E) == a0 and not estado.valida(E)
        E, pid, qs = praca({'penhor': g}); q = qs[0]; hoje = E['relogio']['dia']; pn = dict(o_que='o conserto do sino', ate=hoje + 3); c = fala.conta(E, pid, q, 'medio', penhor=pn); c0 = fala.conta(E, pid, q, 'medio')
        R[f'{nm}: a conta soma um'] = abs(c['passa'] + c['nao'] + c['ofende'] - 1) < 1e-9 and c['passa'] > c0['passa'] and abs(c['bem'] - c0['bem']) < 1e-9 and abs(c['ofende'] - c0['ofende']) < 1e-9
        fala.conta_pedido(E, pid, q, 'medio', penhor=pn)
        with margem(2): quieto(fala.pede, E, pid, q, 'medio', 'que abra o portão', penhor=pn)
        op = gente.opiniao(E, q, pid)[0]; F = copy.deepcopy(E); mesa_ = CT.voce(E)
        R[f'{nm}: a mesa diz'] = len(mesa_) == 1 and f'PENHOR: o conserto do sino' in mesa_[0] and f'cumprir +{mais}' in mesa_[0] and f'quebrar −{-menos}' in mesa_[0] and f'habilidade.py cumpre {q}' in mesa_[0]
        R[f'{nm}: uma por pessoa'] = 'já deve a palavra' in (recusa(CT.penhor_de, E, pid, q, dict(penhor='outra', ate=str(hoje + 2))) or '')
        G = copy.deepcopy(E); R[f'{nm}: no mesmo bloco, não se cumpre'] = 'acabou de ser dada' in (recusa(CT.cumpre, G, pid, q, 'subiu') or '') and gente.opiniao(G, q, pid)[0] == op; estado.aplica(E, 'tempo', [['relogio', 1]], texto='um bloco')
        t = quieto(CT.cumpre, E, pid, q, 'subiu ao campanário'); R[f'{nm}: cumprida'] = gente.opiniao(E, q, pid)[0] == min(10, op + mais) and not CT.voce(E) and f'+{mais}' in t and not estado.valida(E)
        for d in (3, 1): dia(F, d); quieto(CT.virada, F); R[f'{nm}: vencida {d}'] = (gente.opiniao(F, q, pid)[0] == op) if d == 3 else (gente.opiniao(F, q, pid)[0] == max(-10, op + menos) and any('A PALAVRA QUEBRADA' in x and '(à mesa)' in x for x in F['turno']['notas']) and not CT.voce(F))
    E['gente'][pid]['marca'].pop('nao', None); fala.conta_pedido(E, pid, q, 'grande', penhor=pn)
    with margem(1): quieto(fala.pede, E, pid, q, 'grande', 'outra coisa', penhor=pn)
    # a conferência: a palavra não é mina de estima (a mesma pessoa, na mesma semana: nada; no mesmo mês: 1), o morto não guarda, e quem esqueceu a habilidade cobra pelo Iniciante
    estado.aplica(E, 'tempo', [['relogio', 1]], texto='um bloco'); G = copy.deepcopy(E); a0 = gente.opiniao(G, q, pid)[0]; t = quieto(CT.cumpre, G, pid, q, 'fez'); R['a segunda na mesma semana não soma'] = 'na mesma semana não soma' in t and gente.opiniao(G, q, pid)[0] == a0 and q not in (G['gente'][pid]['marca'].get('penhor') or {}) and not estado.valida(G)
    G = copy.deepcopy(E); G['gente'][q]['estado'] = 'morto'; R['ao morto não se cumpre'] = bool(recusa(CT.cumpre, G, pid, q, 'fez')); G = copy.deepcopy(E); G['gente'][pid]['habilidades'].pop('penhor'); R['esquecida, vale o Iniciante'] = CT._palavra(G['gente'][pid])[1] == H.num('penhor', 'quebrada', 0)
    E['gente'][pid]['marca']['penhor'][q]['ate'] = E['relogio']['dia'] + 20; dia(E, C.PALAVRA_SEMANA)
    R['a segunda no mês vale 1'] = 'vale 1' in quieto(CT.cumpre, E, pid, q, 'fez'); E, pid, qs = praca(); R['sem ele, a promessa não pesa'] = 'não tem o Penhor' in (recusa(CT.penhor_de, E, pid, qs[0], dict(penhor='x', ate='9')) or '')
    E, pid, qs = praca({'penhor': 2}); R['o prazo'] = all(recusa(CT.penhor_de, E, pid, qs[0], dict(penhor='x', ate=str(a))) for a in (E['relogio']['dia'], 500, 'amanhã')) and recusa(CT.penhor_de, E, pid, qs[0], dict(ate='9')); R['a conta é a do dado'] = 'mostre' in (recusa(fala.pede, E, pid, qs[0], 'medio', 'x', penhor=pn) or '')
    return _fim('CT8 O PENHOR', R)


def ct9(n):
    import fala, gente, noticias
    R = {}
    for g in (None,) + tuple(range(6)):
        E, pid, qs = praca({'avaliador': g} if g is not None else None); q = next(k for k in qs if E['gente'][k]['papel'] in ('ferreiro', 'mercador')); nm = H.CURTO[g] if g is not None else 'sem'
        estado.aplica(E, 'mestre', gente.lembra(E, q, pid, 'achou a ovelha perdida', 3), quem=[pid], texto='a prova'); t = fala.conta_pedido(E, pid, q, 'medio')
        ve = [' · firme ' in t and 'manso ' in t and ' · duro ' in t, 'OLHO' in t and 'duro' in t and '(ofende' in t.split('AVALIADOR')[-1], 'um sim com um preço sai, em prata, por' in t, 'esta semana' in t, 'achou a ovelha' in t, 'diz sim sem dado por' in t]
        R[f'o que {nm} lê'] = ve == [g is not None and g >= i for i in range(6)] and ('OLHO DE AVALIADOR' in t) == (g is not None)
        cs = {j: fala.conta(E, pid, q, 'medio', j) for j in H.FALA_JEITOS}
        if g is not None: R[f'as três chances são as do dado ({nm})'] = all(f"{j} {fala._pct(c['passa'])}" in t for j, c in cs.items())
        with margem(2): quieto(fala.pede, E, pid, q, 'medio', 'que abra a loja cedo')
        op = E['turno']['perguntas'][-1]['opcoes']['c']; R[f'o preço na pergunta ({nm})'] = (str(CT.justo(E, pid, q, 'medio')) in op) == (g is not None and g >= 2)
        if g is not None and g < 4: R[f'a marca ({nm})'] = marcas(E, pid, 'avaliador') > 0
        E, pid, qs = praca({'avaliador': g} if g is not None else None); mv = CT.no_regateio(E['gente'][pid], 0); n_ = H.num('avaliador', 'mais', g) if g is not None else 0; R[f'no regateio ({nm})'] = (mv[0] if mv else 0) == n_
        a, b = (fala.regateia(E, pid, 'metal:0', 1, 'firme', so_conta=True), n_); R[f'a mesa do regateio ({nm})'] = (f'o Olho de Avaliador +{b}' in a) == bool(b) and 'pequeno' in a
        with margem(1): quieto(fala.regateia, E, pid, 'metal:0', 1, 'firme')
        R[f'o regateio vale ({nm})'] = fala.passos(E, pid, 'metal:0') == 1 - H.REGATEIO_SEGURA / 5 and not estado.valida(E)
    p = E['gente'][pid]; R['a Língua soma no mesmo teto'] = CT.no_regateio(p, (6, 'a Língua de Feira +6', 'lingua'))[0] == 9 and fala.conta(E, pid, qs[0], 'pequeno', caminho='negocio', mais_hab=CT.no_regateio(p, (6, 'x', 'lingua')))['hab'] == H.FALA_HAB_TETO
    E, pid, qs = praca({'avaliador': 5}); q = qs[1]; bem, k = CT.oferta_de(E, pid, q, 'medio'); E['gente'][pid]['carga'][bem] = k; lid = E['gente'][pid]['lugar']; e0 = E['lugares'][lid]['estoque'].get(bem, 0); d0 = len(E['turno']['dados'])
    quieto(CT.oferta, E, pid, q, 'medio', 'que abra a porta'); R['a oferta: sem dado, e a matéria fica no lugar'] = len(E['turno']['dados']) == d0 and E['gente'][pid]['carga'].get(bem, 0) == 0 and E['lugares'][lid]['estoque'][bem] == e0 + k and not estado.valida(E)
    R['a oferta sem a carga'] = 'a oferta é de' in (recusa(CT.oferta, E, pid, q, 'medio', 'x') or ''); R['nada compra o absurdo'] = 'absurdo' in (recusa(CT.oferta, E, pid, q, 'absurdo', 'x') or ''); E, pid, qs = praca({'avaliador': 4}); R['do Mestre, não'] = 'Grão-Mestre' in (recusa(CT.oferta, E, pid, qs[1], 'medio', 'x') or '')
    ok = 0; E, pid, qs = praca(); F = dict(E, relogio=dict(E['relogio'], bloco=0)); import tabelas_regiao as RG
    for q in qs: Q = RG.QUERER.get(E['gente'][q]['papel']); w = estado.sorte(F, f'querer|{q}').choices([a for a, _ in Q], [b for _, b in Q])[0] if Q else None; ok += w is None or CT._querer(E, q)[1] == C.QUERER_DIZ[w][1]
    R['o querer é o da virada, lido'] = ok == len(qs); R['todo querer tem palavra e preço'] = set(k for Q in RG.QUERER.values() for k, _ in Q) == set(C.QUERER_DIZ)
    return _fim('CT9 O OLHO DE AVALIADOR', R)


def ct10(n):
    import fala, gente
    R = {}
    for g in range(6):
        E, pid, qs = praca({'voz_praca': g}); teto = min(H.num('voz_praca', 'ouvem', g), len(qs)); nm = H.CURTO[g]; t = CT.praca(E, pid, qs[0], 'medio', 'que ajudem na cerca', 'todos', so_conta=True); R[f'{nm}: quantos ouvem ({teto})'] = f'{teto} ouvem, cada um com a conta dele' in t
        if len(qs) > teto: R[f'{nm}: mais que isso, não'] = 'alcança' in (recusa(CT.praca, E, pid, qs[0], 'medio', 'x', ','.join(qs[1:teto + 1]), so_conta=True) or '')
        with margem(8): x = quieto(CT.praca, E, pid, qs[0], 'medio', 'que ajudem na cerca', 'todos')
        R[f'{nm}: um dado só'] = len(E['turno']['dados']) == 1 and 'dizem sim' in x and not estado.valida(E); nt = [v for v in E['mundo']['noticias'].values() if 'falou à praça' in v['texto']]; R[f'{nm}: a notícia anda uma estrada'] = len(nt) == 1 and (len(nt[0]['chegou']) > 1 or not __import__('regiao').grafo(E).get(nt[0]['onde']))
        R[f'{nm}: uma vez por dia'] = 'já saiu hoje' in (recusa(CT.praca, E, pid, qs[0], 'pequeno', 'x', 'todos', so_conta=True) or '')
    E, pid, qs = praca({'voz_praca': 5}); cs = {k: fala.conta(E, pid, k, 'medio') for k in qs}; CT.praca(E, pid, qs[0], 'medio', 'x', 'todos', so_conta=True)
    with margem(1): x = quieto(CT.praca, E, pid, qs[0], 'medio', 'x', 'todos')
    r = E['turno']['dados'][0]; ids = list(E['gente'][pid]['marca'].get('nao') or {}); quer = {k for k in qs if r['total'] - r['mais'] + cs[k]['mais'] - cs[k]['cd'] < 0}; ofd = set(E['gente'][pid]['marca'].get('surdo') or {}); R['cada um pela conta dele'] = quer == set(ids) | ofd and 0 < len(quer) < len(qs)
    R['quem falha com um falha na frente de todos'] = all(gente.opiniao(E, k, pid)[0] <= C.PRACA_FALHA for k in qs) and 'Falhou na frente de todos' in x; R['a marca vem'] = marcas(E, pid, 'voz_praca') >= 0 and E['gente'][pid]['habilidades']['voz_praca']['usada'] == E['relogio']['dia']
    E, pid, qs = praca(); R['sem ela, um de cada vez'] = 'não tem a Voz da Praça' in (recusa(CT.praca, E, pid, qs[0], 'medio', 'x', 'todos', so_conta=True) or ''); E, pid, qs = praca({'voz_praca': 1}); R['o dado só do que se mostrou'] = 'mostre primeiro' in (recusa(CT.praca, E, pid, qs[0], 'medio', 'x', 'todos') or '')
    # a conferência: a praça paga o preço do Fio da Conversa como a conversa de um (o terceiro fio pesa em cada um que ouve; o que rompe, em quem disse não)
    def com_fio(n_, m):
        E, pid, qs = praca({'voz_praca': 0, 'fio_conversa': 5}); qs = qs[:3]; E['gente'][pid].setdefault('marca', {})['fio'] = dict(lugar=E['gente'][pid]['lugar'], dia=E['relogio']['dia'], n=n_); antes = [gente.opiniao(E, k, pid)[0] for k in qs]; CT.praca(E, pid, qs[0], 'medio', 'x', ','.join(qs[1:]), so_conta=True)
        with margem(m): t = quieto(CT.praca, E, pid, qs[0], 'medio', 'x', ','.join(qs[1:]))
        return [gente.opiniao(E, k, pid)[0] - a for k, a in zip(qs, antes)], t, estado.valida(E)
    d1, t1, v1 = com_fio(1, 15); d3, t3, v3 = com_fio(H.FIO_DEGRAU, 15); d0, t0, v0 = com_fio(1, -15); R['o terceiro fio pesa na praça'] = [b - a for a, b in zip(d1, d3)] == [-1] * 3 and 'terceiro fio pesa' in t3 and 'terceiro fio' not in t1; R['o fio que rompe pesa em quem disse não'] = all(x <= C.PRACA_FALHA - 1 for x in d0) and 'o fio rompe' in t0 and not (v0 or v1 or v3)
    return _fim('CT10 A VOZ DA PRAÇA', R)


def ct11(n):
    import fala, gente, caixa
    R = {}
    for g in (None,) + tuple(range(6)):
        s = H.num('palavra_firme', 'segura', g) if g is not None else 0; nm = H.CURTO[g] if g is not None else 'sem'; E, pid, qs = praca({'palavra_firme': g} if g is not None else None); c = fala.conta(E, pid, qs[0], 'medio', 'duro'); va = T.chance_teste(c['precisa'] - max(0, s - 1), E['gente'][pid]['atributos']['Vontade'])
        R[f'a Palavra Firme, {nm}: ofende {c["ofende"]:.0%}'] = abs(c['ofende'] - (1 - va)) < 1e-9 and all(fala._faixa(m, 'duro', c['pf']) == ('nao' if m > -s else 'ofende') for m in (-1, -2, -3, -5, -6))
        n_ = H.num('fio_conversa', 'mais', g) if g is not None else 0; E, pid, qs = praca({'fio_conversa': g} if g is not None else None); c0 = fala.conta(E, pid, qs[0], 'medio')['mais']; E['gente'][pid].setdefault('marca', {})['fio'] = dict(lugar=E['gente'][pid]['lugar'], dia=E['relogio']['dia'], n=1); c1 = fala.conta(E, pid, qs[0], 'medio')['mais']; R[f'o Fio da Conversa, {nm}: +{c1 - c0}'] = c1 - c0 == (H.FIO_MAIS + n_ if g is not None else 0)
        E, pid, qs = praca({'ameaca_surda': g} if g is not None else None); fala.conta_pedido(E, pid, qs[0], 'pequeno', 'duro', None, True); d = H.num('ameaca_surda', 'dias', g) if g is not None else 0; hoje = E['relogio']['dia']
        with margem(1): x = quieto(fala.pede, E, pid, qs[0], 'pequeno', 'que saia da frente', 'duro', None, True)[1]
        R[f'a Ameaça Surda, {nm}: {d} dias'] = CT.com_medo(E, qs[0], pid) == (hoje + d if d else 0) and (f'até o Dia {hoje + d}' in x) == bool(d)
        if g == 2:
            R['com medo, não pede'] = 'não pede nada' in (recusa(fala.da_gente, E, qs[0], 'pequeno', 'x', pid) or ''); R['com medo, não põe na caixa'] = caixa.nova(E, qs[0], 'x', hoje + 3, dict(a='sim', b='não'), {}, 'b') is None and caixa.nova(E, qs[1], 'x', hoje + 3, dict(a='sim', b='não'), {}, 'b') is not None
            velho = gente.degrau; gente.degrau = lambda *a: ('inimigo', False); v2 = estado.sorte
            class Certo:
                def __getattr__(self, k): return {'random': lambda *a: 0.0, 'choices': lambda xs, ws=None: [xs[0]], 'sample': lambda xs, k: xs[:k], 'choice': lambda xs: xs[0]}[k]
            estado.sorte = lambda *a: Certo()
            try: a = quieto(gente._inimigo_age, E, qs[0], pid); b = quieto(gente._inimigo_age, E, qs[1], pid)
            finally: gente.degrau = velho; estado.sorte = v2
            R['com medo, não arma nada'] = a is False and b is True; estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA * (d + 1)]], texto='dias'); R['e o medo passa'] = CT.com_medo(E, qs[0], pid) == 0
    return _fim('CT11 A PALAVRA, O FIO E A AMEAÇA', R)


# ============================================================ NA CASA E NA FORJA ============================================================
def ct12(n):
    import maldicao, luta as L
    R = {}
    for g in range(6):
        nm = H.CURTO[g]; b = H.num('benzimento', 'mais', g); cabem = H.num('benzimento', 'pessoas', g); E, pid, qs = praca({'benzimento': g}); f0 = {q: estado.firmeza(E, q) for q in [pid] + qs}; c0 = estado.lutador(E, pid).get('coragem', 0)
        estado.aplica(E, 'mestre', maldicao.poe(E, pid, maldicao.molde('o mal da prova', 1, 'azar', dict(tipo='perdao')), 'lugar', sabe=2), quem=[pid], texto='a prova')
        m = E['gente'][pid]['maldicoes'][0]; ch0 = maldicao.chance(E, pid, m); al = ([pid] + qs)[:min(cabem, len(qs))]; t = quieto(CT.benze, E, pid, al)
        R[f'{nm}: a Firmeza e a coragem'] = all(estado.firmeza(E, q) == f0[q] + b for q in al) and estado.lutador(E, pid).get('coragem', 0) == c0 + b and f'{b:+d}' in t; R[f'{nm}: a maldição anda menos'] = maldicao.chance(E, pid, m) < ch0
        R[f'{nm}: só quem se benzeu'] = all(estado.firmeza(E, q) == f0[q] for q in qs if q not in al); R[f'{nm}: a mesa'] = any('BENZIDOS até o amanhecer do Dia ' in x and f' ({b:+d}): você' in x for x in CT.voce(E))
        if len(qs) > cabem: R[f'{nm}: quantos cabem'] = 'alcança' in (recusa(CT.benze, copia_sem_uso(E, pid, 'benzimento'), pid, qs[:cabem + 1]) or '')
        R[f'{nm}: uma vez por dia'] = 'já saiu hoje' in (recusa(CT.benze, E, pid) or '') and not estado.valida(E); falta = M.BLOCOS_DIA - E['relogio']['bloco']
        estado.aplica(E, 'tempo', [['relogio', falta]], texto='a noite'); R[f'{nm}: ainda na virada da noite'] = E['relogio']['bloco'] == 0 and estado.firmeza(E, pid) == f0[pid] + b; estado.aplica(E, 'tempo', [['relogio', 1]], texto='a manhã'); R[f'{nm}: e acaba com ela'] = estado.firmeza(E, pid) == f0[pid]
    E, pid, qs = praca({'benzimento': 5}); q = qs[0]; E['gente'][pid].setdefault('lacos', {})[q] = 'companheiro'; t = quieto(CT.benze, E, pid); R['sem nomes, os da casa'] = E['gente'][q]['nome'] in t and CT.benzido(E, E['gente'][q]) == 4; E, pid, qs = praca(); R['quem não tem'] = 'não tem o Benzimento' in (recusa(CT.benze, E, pid) or '')
    # a conferência: a mão fraca não estica a bênção forte (nem a apaga)
    E, pid, qs = praca({'benzimento': 0}); q = qs[0]; hoje = E['relogio']['dia']; E['gente'][q].setdefault('marca', {})['benzimento'] = dict(ate=hoje * M.BLOCOS_DIA, n=4); t = quieto(CT.benze, E, pid, [q]); R['a mão fraca não estica a bênção forte'] = E['gente'][q]['marca']['benzimento'] == dict(ate=hoje * M.BLOCOS_DIA, n=4) and 'bênção mais forte' in t
    return _fim('CT12 O BENZIMENTO', R)


def copia_sem_uso(E, pid, k): F = copy.deepcopy(E); F['gente'][pid]['habilidades'][k]['usada'] = None; return F


class soma:
    """com soma(x): a obra de quatro partes fecha com este total (a prova mede o que a peça leva, não a sorte)"""
    def __init__(self, x): self.x = x
    def __enter__(self):
        self.velho = teste.rola_partes
        def rola(*a, **k):
            r = self.velho(*a, **k); d = self.x - r['total']; r['total'] = self.x; r['partes'][0]['soma'] += d; r['partes'][0]['mais'] += d; r['passou'] = True
            for z in r['partes']: z['dado'] = [9] if z['dado'][0] in (1, 19, 20) else z['dado']
            return r
        teste.rola_partes = rola
    def __exit__(self, *x): teste.rola_partes = self.velho


def ct13(n):
    import oficio, tabelas_oficio as O, tabelas_efeitos as TE
    R = {}
    def estuda(E, pid, iid, m, **k):
        for _ in range(9):
            descansa(E, pid)
            with margem(m): t = quieto(CT.talho, E, pid, iid, **k)
            if 'PASSA' in t or 'FALHA' in t: return t
        return t
    E0, pid = mundo({'risco_talho': 0}); iid = PB.nasce(E0, pid, 'arma', 3, familia='espada', efeitos=[{'chave': 'brasa'}, {'chave': 'gume'}, {'chave': 'expoe'}]); rara = PB.nasce(E0, pid, 'arma', 2, familia='espada', efeitos=[{'chave': 'gume'}]); comum = PB.nasce(E0, pid, 'arma', 1, familia='espada', efeitos=[{'chave': 'expoe'}]); antes = 0
    for g in range(6):
        E = copy.deepcopy(E0); poe(E, pid, 'risco_talho', g); t = CT.talho(E, pid, iid, so_conta=True); nm = H.CURTO[g]; p = E['gente'][pid]; mais = g + oficio.mao(p, 'forja'); ch = T.chance_teste(T.cd(28 + 18) - T.bonus(p['atributos'][C.RISCO_ATRIBUTO]) - mais, p['atributos'][C.RISCO_ATRIBUTO])
        R[f'{nm}: a chance da mesa ({ch:.0%})'] = f'{round(100 * ch)}% de riscar' in t and ch > antes; antes = ch
        estuda(E, pid, iid, 2); p = E['gente'][pid]; R[f'{nm}: entra no livro'] = p['talhos'] == ['brasa'] and 'Brasa' in CT.talhos(E, pid) and not estado.valida(E); r = E['turno']['dados'][-1]; R[f'{nm}: a chance é a do dado'] = r['mais'] == mais and r['contra'] == T.cd(46)
    E = copy.deepcopy(E0); poe(E, pid, 'risco_talho', 5); t1, t2, t3 = (estuda(E, pid, iid, -1) for _ in range(3)); R['três tentativas, e a que falha ensina'] = '+3 na próxima' in t1 and E['turno']['dados'][-1]['mais'] == 5 + oficio.mao(E['gente'][pid], 'forja') + 6 and 'não ensina mais nada' in t3 and 'já tentou 3 vezes' in (recusa(CT.talho, E, pid, iid) or ''); R['e nada no livro'] = not E['gente'][pid].get('talhos')
    E = copy.deepcopy(E0); poe(E, pid, 'risco_talho', 2); R['o efeito que se pede'] = 'Expõe' in CT.talho(E, pid, iid, 'expõe', True) if TE.chave('expõe') == 'expoe' else 'Expõe' in CT.talho(E, pid, iid, 'expoe', True); R['o de número não se risca'] = 'não tem efeito de regra' in (recusa(CT.talho, E, pid, rara) or ''); R['nem a peça de baixo'] = 'Rara' in (recusa(CT.talho, E, pid, comum) or '') or 'Raro' in (recusa(CT.talho, E, pid, comum) or '')
    q = next(k for k, x in E['gente'].items() if k != pid and x['estado'] == 'vivo' and x['lugar'] != E['gente'][pid]['lugar']); E['itens']['itens'][iid]['dono'] = q; R['a peça de quem está longe'] = 'não está à mão' in (recusa(CT.talho, E, pid, iid) or ''); E['itens']['itens'][iid]['dono'] = pid
    estuda(E, pid, iid, 2); peca = oficio.molde('arma', 3, familia='espada'); nu = PB.nasce(E, pid, 'nucleo', 3) if O.pede_nucleo(3) else None; p = E['gente'][pid]; E1 = copy.deepcopy(E)
    def forja(F, total, ch='brasa', pc=None, nuc=None):
        F['gente'][pid]['maestria']['forja'] = 4; F['lugares'][F['gente'][pid]['lugar']]['oficina'] = 4; descansa(F, pid); x = quieto(oficio.forjar, F, pid, pc or peca, 0, molde=ch, nucleo=nuc)
        while True:
            descansa(F, pid)
            with soma(total): y = quieto(oficio.continua, F, pid, x['obra'])
            if y.get('fim'): return x, y, F['itens']['itens'].get(y['item']) if y.get('item') else None
    R['a conta antes da obra'] = 'O LIVRO DE TALHOS: se a peça sair Épica ou acima, nasce com Brasa' in quieto(oficio.pede, E, pid, peca, molde='brasa'); cd3 = O.VALOR_CD[3]; cheia = O.VALOR_CD[4] - 1
    x, y, it = forja(E, cd3, nuc=nu); R['a Épica no fio não sai lisa'] = it and it['cat'] == 3 and [e['chave'] for e in it['efeitos']] == ['brasa'] and 'sem ele, saía lisa' in y['texto'] and 'O LIVRO DE TALHOS' in x['texto'] and not estado.valida(E)
    R['uma vez por mês'] = 'já abriu obra neste mês' in (recusa(oficio.forjar, E, pid, peca, 0, molde='brasa', nucleo=PB.nasce(E, pid, 'nucleo', 3)) or '') and 'volta no Dia' in CT.talhos(E, pid)
    F = copy.deepcopy(E1); x, y, it = forja(F, cheia, nuc=nu); G = copy.deepcopy(E1); G['gente'][pid]['talhos'] = []; x0, y0, it0 = forja(G, cheia, ch=None, nuc=nu)
    R['ocupa um dos lugares'] = (it.get('efeitos_livres') or 0) == (it0.get('efeitos_livres') or 0) - 1 and [e['chave'] for e in it['efeitos']] == ['brasa'] and it['teto_efeitos'] == it0['teto_efeitos'] and 'num desses lugares' in y['texto'] and not estado.valida(F)
    F = copy.deepcopy(E1); x, y, it = forja(F, cd3 - 1, nuc=nu); R['saiu abaixo, não pega'] = it and it['cat'] < 3 and not it['efeitos'] and 'não pega' in y['texto']; F = copy.deepcopy(E1); poe(F, pid, 'risco_talho', 5)
    for _ in range(3): F['gente'][pid]['marca']['talhos_mes'] = dict(brasa=CT._usos_mes(F, F['gente'][pid], 'brasa')[0] + [F['relogio']['dia']]) if _ else {}
    R['o Grão-Mestre, três'] = len(CT._usos_mes(F, F['gente'][pid], 'brasa')[0]) == 2 and CT.talho_abre(F, pid, peca, 'forja', 'brasa') == 'brasa'; F['gente'][pid]['habilidades'].pop('risco_talho'); R['sem a habilidade, o livro não abre'] = 'só se abre com o Risco' in (recusa(CT.talho_abre, F, pid, peca, 'forja', 'brasa') or '')
    F = copy.deepcopy(E1); R['a porta da categoria vale'] = bool(recusa(oficio.forjar, F, pid, oficio.molde('arma', 1, familia='espada'), 0, molde='brasa')); R['o molde de quem não o tem'] = 'MOLDE DE MESTRE' in (recusa(oficio.forjar, F, pid, peca, 0, molde='escancara', nucleo=nu) or '')
    # a conferência: o talho na peça que volta à bigorna (o que ela já tem; a cheia); a peça de quem não gosta de você; o livro de quem esqueceu a habilidade
    v = lambda *ks, **k: dict(nome='a espada', efeitos=[dict(chave=x) for x in ks], teto_efeitos=len(ks), **k); R['no reforço, o que ela já tem'] = 'já tem Brasa' in (recusa(CT.talho_reforco, v('brasa'), 'brasa', 3) or ''); cheia_ = ['atar', 'derruba', 'expoe', 'leve', 'fio_manso', 'tina', 'x'][:O.efeitos_max(3)]
    R['no reforço, a peça cheia'] = 'não há lugar' in (recusa(CT.talho_reforco, v(*cheia_), 'brasa', 3) or '') and 'não há lugar' in (recusa(CT.talho_reforco, v(*cheia_[1:], efeitos_livres=1), 'brasa', 3) or '') and recusa(CT.talho_reforco, v(*cheia_[1:]), 'brasa', 3) is None
    F = copy.deepcopy(E1); F['itens']['itens'][iid].update(teto_efeitos=5); F['gente'][pid].setdefault('marca', {})['laco'] = {iid: dict(n=PB.B.LACO[2] if hasattr(PB, 'B') else 60, grau=3, forte=0)}; F['gente'][pid]['maestria']['forja'] = 4; F['lugares'][F['gente'][pid]['lugar']]['oficina'] = 4; descansa(F, pid); sobe = oficio.molde('arma', 4, familia='espada'); nn = PB.nasce(F, pid, 'nucleo', 4)
    R['e o forjar o diz antes de abrir'] = 'já tem Brasa' in (recusa(oficio.forjar, F, pid, sobe, 0, molde='brasa', nucleo=nn, reforca=iid) or '') and not F['itens'].get('obras')
    F = copy.deepcopy(E0); poe(F, pid, 'risco_talho', 2); lid = F['gente'][pid]['lugar']; q = next(k for k, x in F['gente'].items() if k != pid and x['estado'] == 'vivo' and x['lugar'] == lid and not x.get('jogador')); F['itens']['itens'][iid]['dono'] = q; import gente
    estado.aplica(F, 'mestre', gente.lembra(F, q, pid, 'quebrou o portão', -4), quem=[pid], texto='a prova'); R['quem não gosta dele não empresta'] = 'não empresta' in (recusa(CT.talho, F, pid, iid, None, True) or '') and not F['turno']['dados']
    for i in (1, 2): estado.aplica(F, 'mestre', gente.lembra(F, q, pid, f'salvou o filho {i}', 4), quem=[pid], texto='a prova')
    R['quem gosta, empresta'] = 'de riscar' in quieto(CT.talho, F, pid, iid, None, True)
    F = copy.deepcopy(E1); F['gente'][pid]['habilidades'].pop('risco_talho'); R['o livro de quem esqueceu diz que está fechado'] = 'fechado' in CT.talhos(F, pid) and 'por mês' not in CT.talhos(F, pid)
    return _fim('CT13 O RISCO DO TALHO', R)


def _obra_pronta(E, pid, peca, falta=1, **k):
    """a obra da peça, aberta, a `falta` blocos do fim (a matéria dela já saiu da carga)"""
    import oficio
    x = quieto(oficio.forjar, E, pid, peca, 0, **k); o = E['itens']['obras'][x['obra']]; o['blocos'] = o['pede'] - falta; return x['obra']


def ct14(n):
    """os degraus de quem trabalha e de quem cura"""
    import oficio, magia_mundo as MM, tabelas_oficio as O
    R = {}; peca = oficio.molde('arma', 1, familia='espada'); cans = lambda E, q: E['gente'][q]['corpo']['cansaco']
    E0, pid, qs = praca(); lid = E0['gente'][pid]['lugar']; q = qs[0]
    for x in E0['gente'].values():                          # ninguém olha, até a prova pôr quem olhe
        if x is not E0['gente'][pid] and x['lugar'] == lid and isinstance(x.get('maestria'), dict): x['maestria'].pop('forja', None); x.pop('rival', None)
    V0 = estado.valida(E0)
    def um(E, **k): oid = _obra_pronta(E, pid, peca, **k); descansa(E, pid); E['gente'][pid]['corpo']['cansaco'] = 4; y = quieto(oficio.continua, E, pid, oid, blocos=1); return cans(E, pid) - 4, y
    nu = um(copy.deepcopy(E0), falta=3)[0]
    for g in range(6):
        nm = H.CURTO[g]; E = copy.deepcopy(E0); poe(E, pid, 'malho_quente', g); descansa(E, pid); cal = min(H.num('malho_quente', 'calor', g), 6); quieto(HB.esquenta, E, pid, 'o', 0, 6)
        R[f'{nm}: o Malho cansa a cada tantos'] = cans(E, pid) == cal // H.num('malho_quente', 'cansa_a_cada', g)
        E = copy.deepcopy(E0); poe(E, pid, 'paciencia', g); E['gente'][pid]['marca']['paciencia'] = E['relogio']['dia']; F = copy.deepcopy(E); meio = um(E, falta=3)[0]; fim, y = um(F); R[f'{nm}: a Paciência, no bloco e no fim'] = meio == nu - 1 and fim == nu - 1 - H.num('paciencia', 'folga', g) and y['fim'] is not None and estado.valida(F) == V0
        E = copy.deepcopy(E0); poe(E, pid, 'brio', g); R[f'{nm}: o Brio sem ninguém olhando'] = HB.alivio(E, pid, 'forja') == 0 and HB.trabalho(E, pid)['prumo'] == 0; E['gente'][q].setdefault('maestria', {})['forja'] = 6
        R[f'{nm}: o Brio olhado'] = um(copy.deepcopy(E), falta=3)[0] == nu - H.num('brio', 'alivio', g) and HB.trabalho(E, pid)['prumo'] == H.num('brio', 'prumo', g) and E['gente'][q]['nome'] in HB.trabalho(E, pid)['diz']; poe(E, pid, 'paciencia', 5); R[f'{nm}: e a Paciência, até o bloco inteiro'] = HB.alivio(E, pid, 'forja') == min(2, 1 + H.num('brio', 'alivio', g))
        E = copy.deepcopy(E0); poe(E, pid, 'tempera_certa', g); E['gente'][pid]['marca']['tempera_certa'] = E['relogio']['dia']; E['gente'][pid]['habilidades']['tempera_certa']['usada'] = None; sv = H.num('tempera_certa', 'salva', g); oid = _obra_pronta(E, pid, peca); mat = dict(E['itens']['obras'][oid]['materia']); c0 = dict(E['gente'][pid]['carga']); descansa(E, pid)
        with soma(5): y = quieto(oficio.continua, E, pid, oid)
        volta = {k: v - c0.get(k, 0) for k, v in E['gente'][pid]['carga'].items() if k in mat and v != c0.get(k, 0)}; R[f'{nm}: a Têmpera e a obra perdida'] = y.get('sai') is None and y['item'] is None and volta == CT.devolve(mat, sv) and ('a Têmpera Certa devolve' in y['texto']) == bool(sv) and (E['gente'][pid]['habilidades']['tempera_certa']['usada'] == E['relogio']['dia']) == bool(sv) and sum(volta.values()) <= sum(mat.values())
        E = copy.deepcopy(E0); E['gente'][pid]['habilidades'] = {}; b0 = oficio._conserta_bloco(E, pid, 'forja') if hasattr(oficio, '_conserta_bloco') else None; poe(E, pid, 'reparo', g); R[f'{nm}: o Reparo por bloco'] = HB.reparo(E, pid) == H.num('reparo', 'bloco', g) > O.CONSERTO_BLOCO
        # a cura
        E = copy.deepcopy(E0); p = E['gente'][pid]; p.setdefault('maestria', {})['cura'] = 6; p.setdefault('carga', {})['remédio'] = 5; descansa(E, pid); descansa(E, q); E['gente'][q]['feridas'] = []; estado.aplica(E, 'mestre', [['ferida', q, 'abre', 'braços', False]], texto='a prova'); F = copy.deepcopy(E); poe(F, pid, 'trato', g); quieto(MM.tratar, E, pid, q); quieto(MM.tratar, F, pid, q)
        rep = lambda X: X['gente'][q]['feridas'][0]['repouso'] if X['gente'][q]['feridas'] else 99; R[f'{nm}: o Trato'] = cans(E, pid) - cans(F, pid) == (1 if H.num('trato', 'leve', g) else 0) and rep(F) - rep(E) == H.num('trato', 'dias', g)
        E = copy.deepcopy(E0); poe(E, pid, 'esquenta', g); b = dict(feridas=[dict(grave=False)]); R[f'{nm}: a Mão que Esquenta'] = sum(e[4] for i in range(12) for e in HB.marca_tratar(E, pid, b, dict(n=i, dias=0), None, marca=False) if e[2] == 'cansaco') == 12 // H.num('esquenta', 'cansa_a_cada', g)
        E = copy.deepcopy(E0); poe(E, pid, 'ferro_brasa', g); descansa(E, pid); descansa(E, q); E['gente'][q]['feridas'] = []; estado.aplica(E, 'mestre', [['ferida', q, 'abre', 'braços', False]], texto='a prova'); t = quieto(HB.ferro, E, pid, q); lv = H.num('ferro_brasa', 'leve', g); R[f'{nm}: o Ferro em Brasa'] = cans(E, q) - cans(E, pid) == H.num('ferro_brasa', 'cansa', g) and E['gente'][q]['feridas'][0]['repouso'] == M.FERIDA_DIAS[0] - lv and ('meio dia' in t) == (lv < 1) and ('+1 de cansaço' in t) == bool(H.num('ferro_brasa', 'cansa', g)) and estado.valida(E) == V0
    E = copy.deepcopy(E0); x = E['gente'][q]; ls = []         # (o jogador de ofício) a mesa dizia "trata ferida" de quem a grave recusa: o ferido comprava o remédio para ouvir não
    for m in (2, 4): x.setdefault('maestria', {})['cura'] = m; ls.append(' '.join(l for l in MM.mesa(E) if x['nome'] in l and 'trata' in l))
    R[f'a mesa diz até que ferida cada um trata ({ls})'[:200]] = 'ferida leve' in ls[0] and 'a grave pede' in ls[0] and 'ferida, também a grave' in ls[1]
    # (o jogador de ofício) a ferida grave: ninguém do mundo tinha a mão dela. O curandeiro velho a trata, a mesa diz quem e onde, e `tratar eu` é o personagem de hoje (o id "eu" é o do primeiro)
    E = copy.deepcopy(E0); x = E['gente'][q]; x.setdefault('maestria', {})['cura'] = 2; x.setdefault('carga', {})['remédio'] = 3; E['gente'][pid]['feridas'] = []; estado.aplica(E, 'mestre', [['ferida', pid, 'abre', 'braços', True]], texto='a prova'); descansa(E, q)
    for k, z in E['gente'].items():
        if k not in (pid, q) and z.get('lugar') == lid and isinstance(z.get('maestria'), dict): z['maestria'].pop('cura', None)
    x['nivel'] = MM.W.TRATA_GRAVE_NIVEL - 1; nao = recusa(MM.tratar, E, q, pid) or ''; longe = ' '.join(MM.mesa(E)); x['nivel'] += 1; aqui = ' '.join(MM.mesa(E)); poe(E, q, 'esquenta', 0); E['gente'][q]['habilidades']['esquenta']['marcas'] = 999; n0 = len(E['turno']['notas']); dito = quieto(MM.tratar, E, q, 'eu'); fr = E['gente'][pid]['feridas'][0]; F = copy.deepcopy(E0); F['gente'][pid].pop('jogador'); F['gente'][q]['jogador'] = True
    R['a ferida grave: o curandeiro novo a recusa, e a mesa diz onde mora o mais perto que a trata'] = 'ferida grave pede mão de cura de Treinado' in nao and 'a sua ferida grave, ninguém daqui a trata: o mais perto é ' in longe and ' de estrada)' in longe
    R['... o velho a trata, e a mesa o diz'] = 'ferida, também a grave' in aqui and 'ninguém daqui a trata' not in aqui and fr['repouso'] > 0 and not [y for y in estado.valida(E) if y not in V0]; R['a habilidade de quem trata sobe, e só o Mestre lê'] = '★' not in dito and any(x['nome'] in l and '★ A MÃO QUE ESQUENTA SOBE' in l for l in E['turno']['notas'][n0:]); R['a linha da ferida diz que dia conta como repouso'] = sum('conta o dia sem luta, sem ermo nem estrada' in l for l in __import__('turno')._voce(E)) == 1; R['`eu` é o personagem de hoje'] = MM._junto(F, q, 'eu') == q == estado.pessoa_dita(F, 'eu') == __import__('alquimia')._junto(F, q, 'eu')
    return _fim('CT14 NA OFICINA E NA CURA', R)


def ct15(n):
    """os degraus de quem lança, e a Vigília"""
    import provas, magia, luta as L
    R = {}; mago = lambda h: provas.mago('a', sabe=('seta', 'bola-de-fogo'), habilidades=h)
    def S_(h, longe=8): S = L.nova([mago(h)], [provas.mago('b', sabe=('seta',))], quieto=True, inicio='longe'); return S, L.por_nome(S, 'a')
    def gasta(h, vezes=7):
        L.semente(5); S, f = S_(h); f['mana'] = f['mana_max'] = 99; out = []
        for _ in range(vezes): m0 = f['mana']; f['turnos_n'] = f.get('turnos_n', 0) + 1; magia.lanca(S, f, 'seta', 'b'); out.append(m0 - f['mana'])
        return out
    nu = gasta({})
    for g in range(6):
        nm = H.CURTO[g]; mn, vz = H.num('mana_curta', 'menos', g), H.num('mana_curta', 'vezes', g); v = gasta({'mana_curta': g}); R[f'{nm}: a Mana Curta'] = v == [max(0, x - mn) if i < vz else x for i, x in enumerate(nu)]
        S, f = S_({'mao_rito': g}); f['mana_max'] = 99; f['mana'] = 10; f['canaliza'] = dict(nome='bola-de-fogo', trad='arcano', fonte=None); magia.perde(S, f, 'a prova'); R[f'{nm}: a Mão no Rito devolve'] = f['mana'] == 10 + int(T.FEITICOS['bola-de-fogo']['mana'] * H.num('mao_rito', 'devolve', g)); R[f'{nm}: e adianta'] = [magia._cedo(S, f) for _ in range(4)].count(True) == H.num('mao_rito', 'cedo', g)
        for ac in ('golpe', 'anda'): S, f = S_({'corrente': g}); [HB.lancou(S, f) for _ in range(9)]; cheia = f['corrente']; HB.acao(S, f, (ac, 'b', None)); R[f'{nm}: a Corrente quebra no {ac}'] = cheia == H.num('corrente', 'pilha', g) and f['corrente'] == H.num('corrente', 'fica', g)
        S, f = S_({'corrente': g}); [HB.lancou(S, f) for _ in range(9)]; f['perde_turno'] = 1; f['controla'] = True; HB.comeco(S, f); R[f'{nm}: e no atordoado'] = f['corrente'] == H.num('corrente', 'fica', g)
        esp = lambda x, h=None: __import__('provas_habilidades').lado(x, h, 'espada')
        for d in range(1, 5):
            S = L.nova([esp('v', {'vigilia': g}), esp('c')], [esp('b')], quieto=True); v, c = L.por_nome(S, 'v'), L.por_nome(S, 'c'); v['x'] = 0; c['x'] = d; v['reac'] = 1; c['estado'] = 'caido'; c['morte'] = [0, 0]; HB.caiu(S, c); vela = d <= H.num('vigilia', 'casas', g); R[f'{nm}: a Vigília a {d}'] = (c['morte'][0] == 3) == vela and (v.get('vela') or 0) == (H.num('vigilia', 'defesa', g) if vela else 0)
            if vela and d == 1: a1 = HB.defesa_mais(S, v) if hasattr(HB, 'defesa_mais') else None
        # a Teima: abaixo de metade do PV, acerto a mais; e, caído, mais no dado da morte (na rodada e no fecho da luta), e a tela o diz
        S, q = _na_luta([esp('a', {'teima': g})], [esp('b')]); a, b = q('a'), q('b'); b['reac'] = 0; w = L.arma_de(S, a); quer = H.num('teima', 'morte', g); fs = []
        for pv in (.9, .4, .3): a['pv'] = int(a['pvmax'] * pv); fs.append(HB.golpe_antes(S, a, b, w, None, False)['mais'])
        S['quieto'] = False; S['log'].clear(); a['pv'] = 0; a['estado'] = 'caido'; a['morte'] = [0, 0]; HB.caiu(S, a); D0 = L.D; vs = []
        try:
            for v in (T.MORTE_CD - quer, T.MORTE_CD - quer - 1):
                class Dado: d = staticmethod(lambda n_, v=v: v)
                L.D = Dado; a['morte'] = [0, 0]; a['estado'] = 'caido'; S['r'] += 1; L._fecha_rodada(S); vs.append(list(a['morte']))
        finally: L.D = D0
        R[f'{nm}: a Teima'] = fs == [0] + [H.num('teima', 'acerto', g)] * 2 and vs == [[1, 0], [0, 1]] and any(f'teima com a morte: +{quer}' in str(x) for x in S['log']) == bool(quer)
    return _fim('CT15 QUEM LANÇA, QUEM VELA E QUEM TEIMA', R)


# ============================================================ NA LUTA ============================================================
def _na_luta(ls, rs, inicio='colado', **k):
    """uma luta parada: (S, quem se pede pelo nome)"""
    S = luta.nova(ls, rs, quieto=True, inicio=inicio, **k)
    for f in S['L']: f['turnos_n'] = 1; f['_ra'] = 2
    return S, lambda nm: luta.por_nome(S, nm)


def ct16(n):
    """o Romper a Linha, o Ler a Peça e o Eco de Golpe, em cada grau"""
    import provas_habilidades as PH, itens
    from pessoas import padrao, veste
    R = {}; k = 'romper_linha'; esp = lambda nm, h=None: PH.lado(nm, h, 'espada')
    for g in range(6):
        nm = H.CURTO[g]; luta.semente(11 + g); S, q = _na_luta([esp('a', {k: g})], [esp('b'), PH.arqueiro('c')]); a, b, c = q('a'), q('b'), q('c'); a['controla'] = True; a['x'], b['x'], c['x'] = 0, 1, 3; b['reac'] = 0
        fol0 = a['fol']; vai = CT.romper_nao(S, a, 'b') is None; HB.arte_faz(S, a, k, 'b', None); R[f'{nm}: passa para o outro lado'] = vai and a['x'] == 2 and a.get('costas') == 'b' and a['fol'] < fol0 and luta.dist(a, c) == 1
        p1 = HB.golpe_antes; hg = {}
        def antes(*x, **y): z = p1(*x, **y); hg.update(z if isinstance(z, dict) else {}); return z
        HB.golpe_antes = antes
        try: luta.golpe(S, a, b, luta.arma_de(S, a))
        finally: HB.golpe_antes = p1
        R[f'{nm}: o próximo golpe entra pelas costas'] = hg.get('pena', 0) >= C.COSTAS and not a.get('costas'); usos = 1
        while CT.romper_nao(S, a, 'b') is None and usos < 9: a['fol'] = a.get('folmax', 99) or 99; b['pv'] = b['pvmax']; b['estado'] = 'pe'; a['pv'] = a['pvmax']; a['x'], b['x'] = 0, 1; HB.arte_faz(S, a, k, 'b', None); usos += 1
        R[f'{nm}: tantos por luta'] = usos == H.num(k, 'usos', g) and CT.romper_nao(S, a, 'b')[0] == 'nao'
        # o Ler a Peça
        ob = itens.item('arma', 3, familia='espada', efeitos=[{'chave': 'gume', 'cheio': True}])
        S, q = _na_luta([esp('a', {'ler_peca': g})], [veste(padrao('b', 50), arma=ob, armadura=('malha', 3))]); a, b = q('a'), q('b'); a['controla'] = True; t = CT.le_pecas(S, b)
        R[f'{nm}: lê a peça'] = 'espada Épica' in t and 'malha Épica' in t and (' de ' in t.split('LÊ:')[1].split(':')[0]) == (g >= 1) and ('gume' in t.lower()) == (g >= 2) and ('cheio' in t) == (g >= 3) and (f"pede −{H.num('ler_peca', 'mira', g)}" in t); R[f'{nm}: e mira a fresta por menos'] = HB.fresta(S, a, luta.arma_de(S, a)) == -H.num('ler_peca', 'mira', g) > T.MIRA_ACERTO
    S, q = _na_luta([esp('a')], [esp('b')]); R['sem a habilidade, nada'] = CT.le_pecas(S, q('b')) == '' and HB.fresta(S, q('a'), luta.arma_de(S, q('a'))) is None
    # quem não passa: o que é maior, o corredor cheio
    S, q = _na_luta([esp('a', {k: 3})], [esp('b')]); q('b')['ocupa'] = 2; R['não passa por quem é maior'] = CT.romper_nao(S, q('a'), 'b')[0] == 'nao'; S, q = _na_luta([esp('a', {k: 3})], [esp('b')]); q('a')['chao'] = True; R['nem do chão'] = CT.romper_nao(S, q('a'), 'b')[0] == 'espera'
    # o robô: rompe para chegar a quem atira atrás do homem da frente, vai nele, e não volta; sem ninguém que atire, não rompe
    for nm, atras in (('o arqueiro', PH.arqueiro('c')), ('outro de espada', esp('c'))):
        S, q = _na_luta([esp('a', {k: 5}), esp('a2')], [esp('b'), atras]); a, b, c = q('a'), q('b'), q('c'); a['x'], q('a2')['x'], b['x'], c['x'] = 0, 0, 1, 4; a['fol'] = a['folmax'] = 40; r = CT.romper_robo(S, a, [b, c], True)
        if nm == 'o arqueiro':
            a['x'] = 2; ac = luta._decide(S, a, True); R['o robô rompe para ir ao arqueiro, vai nele e não volta'] = r == ('b', None) and ac[0] == 'anda' and ac[1] == 1 and ac[3] is c and CT.romper_robo(S, a, [b, c], True) is None
            S['ordens']['grupo'] = 'segurar'; ac = luta._decide(S, a, True); a['x'] = 0; a.pop('cacado'); R['com a ordem de segurar, não larga a linha'] = CT.romper_robo(S, a, [b, c], True) is None and ac[:2] == ('golpe', b)
        else: R['sem quem atire atrás, o robô não rompe'] = r is None and not a.get('cacado')
    # o Eco: a chance do grau, o dobro para quem feriu duas vezes, e a técnica que entra no Iniciante
    for g in range(6):
        for vezes in (1, 2):
            E, pid = mundo({'eco_golpe': g}); pega = 0; m = 600
            for d in range(m):
                E['relogio']['dia'] = 1 + d; f = dict(id=pid, eco={'golpe_quebra': vezes}, estado='pe'); E['turno']['notas'] = []; quieto(CT.eco, E, dict(L=[f]), [pid])
                if 'golpe_quebra' in E['gente'][pid]['habilidades']: pega += 1; E['gente'][pid]['habilidades'].pop('golpe_quebra'); E['gente'][pid]['marca'].pop('eco', None)
            ch = min(1, H.num('eco_golpe', 'chance', g) * vezes); R[f'{H.CURTO[g]}: o Eco, ferido {vezes} ({pega / m:.0%} de {ch:.0%})'] = abs(pega / m - ch) <= 3 * (ch * (1 - ch) / m) ** .5 + .005 and any(f'{round(100 * ch)}%' in x and x.startswith('(só o Mestre)') for x in E['turno']['notas'])
    E, pid = mundo({'eco_golpe': 5}); fr = []; E['gente'][pid]['marca']['eco'] = ['a', 'b', 'c']
    for d in range(60): E['relogio']['dia'] = 1 + d; fr += quieto(CT.eco, E, dict(L=[dict(id=pid, eco={'golpe_quebra': 2}, estado='pe')]), [pid])
    R['no máximo três'] = not fr; E['gente'][pid]['marca']['eco'] = []
    for d in range(60): E['relogio']['dia'] = 1 + d; fr += quieto(CT.eco, E, dict(L=[dict(id=pid, eco={'golpe_quebra': 2}, estado='pe')]), [pid])
    R['a mesa lê, uma vez'] = len(fr) == 1 and '1 de 3 que o eco ensina' in fr[0] and HB.grau_de(E['gente'][pid]['habilidades']['golpe_quebra']) == 0; f = dict(hab={'sanha': 1}, hab_usos={}); [CT.ecoa(f, x) for x in ('sanha', 'golpe_quebra', 'golpe_quebra', None)]; R['o corpo guarda o que não sabe'] = f['eco'] == {'golpe_quebra': 2}
    return _fim('CT16 NA LUTA: ROMPER, LER E ECOAR', R)


# ============================================================ NA ÁRVORE ============================================================
def ct17(n):
    """a árvore diz antes da compra o que não serve; não vende o que nunca serviria; e o nó da habilidade que a pessoa já tem sobe um grau dela, até o teto do nó"""
    import arvore, tabelas_arvore as A, tabelas_talento as TT, talento
    R = {}; armas = lambda arv: [f for f in TT.MAOS.get(arv, ())]
    def com_arma(fam, hab=None, nivel=100):
        E, pid = mundo(hab); p = E['gente'][pid]; p['nivel'] = nivel; [it.update(uso=None) for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') in ('arma', 'arma2', 'escudo', 'foco')]
        if fam: iid = PB.nasce(E, pid, 'arma', 1, familia=fam); E['itens']['itens'][iid]['uso'] = 'arma'
        return E, pid
    # nenhuma árvore de arma vende o que nunca serve com a arma dela (o Tranco na Haste)
    for arv in ('fio', 'haste', 'peso', 'tiro'):
        W = {f: com_arma(f) for f in armas(arv)}; ks = [k for k, x in arvore.NOS.items() if x.get('arvore') == arv]
        ruins = [k for k in ks if all(arvore.nao_serve(E, pid, k) for E, pid in W.values())]; R[f'{arv}: todo nó serve com alguma arma dela' + (f' ({ruins})' if ruins else '')] = not ruins and len(ks) > 15
    import provas_habilidades as PH
    for fam in ('lança', 'alabarda'): E, pid = com_arma(fam); S, q = _na_luta([PH.lado('a', {'tranco': 3}, fam)], [PH.lado('b', None, 'espada')]); R[f'o Tranco serve: {fam}'] = arvore.nao_serve(E, pid, 'haste_tranco') == '' and bool(HB.arma_ok(S, q('a'), 'tranco', luta.arma_de(S, q('a'))))
    E, pid = com_arma('espada'); s = arvore.nao_serve(E, pid, 'haste_tranco'); tela = lambda: arvore.ver_arvore(E['gente'][pid], 'haste', lambda k: arvore.nao_serve(E, pid, k)); t0 = tela(); s1 = arvore.nao_serve(E, pid, 'haste_ponta')
    R['com a espada, a árvore diz que não'] = 'a espada' in s and 'lança' in s and 'martelo' in s and s in t0; de = {m.group(1): l for l in t0.split('\n') for m in [re.search(r'\[(\w+), \d pt', l)] if m and 'SELO' not in l}      # a linha de cada nó
    R['a razão que se repete vai uma vez, no alto'] = '  * com a sua arma de hoje, a espada, os nós com esta marca não servem: pedem lança ou alabarda' in t0 and s1 not in t0; R['e cada nó dela leva a marca'] = len(de) > 15 and all((' *' in l[-5:]) == (arvore.nao_serve(E, pid, k) == s1) for k, l in de.items())
    E['gente'][pid]['arvore'] = ['haste_tranco']; R['o que ele já tem não se avisa'] = s not in tela()
    E, pid = com_arma('espada'); R['o nó de fora da luta serve sempre'] = not any(arvore.nao_serve(E, pid, k) for k in ('alq_paciencia', 'forja_paciencia') if k in arvore.NOS)
    R['a alquimia vende a Medida Certa'] = arvore.NOS['alq_paciencia']['ef'] == [('hab', 'medida_certa')]
    # o nó repetido: sobe um grau, até um acima do que ele dá, e nunca além do Mestre
    k = 'peso_tranco'; d = arvore.grau_do(k, 'tranco')
    for g in (None,) + tuple(range(6)):
        E, pid = com_arma('martelo', {'tranco': g} if g is not None else None); p = E['gente'][pid]; p.setdefault('maestria', {})['martelo'] = 8; p.setdefault('arvore', []); nm = H.CURTO[g] if g is not None else 'sem'; tto = arvore._teto_talento(p, 'tranco'); teto = min(4, d + 1, 9 if tto is None else tto)
        quer = d if g is None else max(g, min(teto, max(d, g + 1))); tela = arvore.ver_arvore(p, 'peso', lambda k: ''); r = arvore.recusa(p, k); linha = next(l for l in tela.split('\n') if f'[{k},' in l)
        if g is not None and quer == g:                     # no teto do nó: ele se recusa com a razão; onde os acertos já entraram (arvore.marcas_do), soma as marcas dele, e a tela diz quantas
            if not hasattr(arvore, 'marcas_do'): R[f'{nm}: a recusa diz por quê'] = bool(r) and 'já tem o Tranco de Luta no ' + H.GRAUS[g] in r and 'não a leva além' in linha; continue
            m0 = p['habilidades']['tranco'].get('marcas', 0); quieto(estado.aplica, E, 'arvore', arvore.efeitos_poe(E, pid, k), quem=[pid], onde=p['lugar'], texto='a prova'); x = E['gente'][pid]['habilidades']['tranco']; topo = 'o mais que você alcança' in linha
            R[f'{nm}: no teto do nó, as marcas dele somam'] = r is None and x['grau'] == g and (topo or f"ganha {arvore.marcas_do(k, 'tranco')} marcas" in linha and x.get('marcas', 0) > m0); continue
        R[f'{nm}: a tela diz antes'] = (f'nasce {H.GRAUS[d]}' in linha) if g is None else f'sobe do {H.GRAUS[g]} ao {H.GRAUS[quer]}' in linha
        quieto(estado.aplica, E, 'arvore', arvore.efeitos_poe(E, pid, k), quem=[pid], onde=p['lugar'], texto='a prova'); q = E['gente'][pid]; R[f'{nm}: e faz ({r})'] = r is None and q['habilidades']['tranco']['grau'] == quer and not [x for x in estado.valida(E) if pid in x and 'tranco' in x]
    return _fim('CT17 A ÁRVORE', R)


# ============================================================ AS ÚNICAS ============================================================
def ct18(n):
    """as únicas que não se sentiam: os números da tabela, o lobo que joga sozinho, o limo que não derruba os seus, e a mesa que conta onde e quando a única volta"""
    import unica, unica_luta as UL, tabelas_unicas as U, provas_unicas_luta as PL
    R = {}; N = lambda k, c: tuple(U.HABS[k]['numeros'][g].get(c) for g in U.GRAUS)
    R['o Convite'] = N('convite', 'usos') == (1, 2, 2) and N('convite', 'defesa') == (-3, -3, -3) and N('convite', 'golpe_livre') == (.8, .8, .8) and N('convite', 'acerto') == (0, 0, 1); R['a Meia-Volta'] = N('meia_volta', 'defesa_contra') == (3, 4, 5) and N('meia_volta', 'acerto_depois') == (4, 5, 6)
    R['a Hora'] = N('hora_emprestada', 'usos') == (1, 2, 3) and not any(N('hora_emprestada', 'acoes_depois')); R['o Refrão'] = N('refrao', 'conjuracao') == (3, 4, 6); R['o Limo'] = N('limo_na_pedra', 'derruba') == (11, 12, 13) and N('limo_na_pedra', 'mana_custa') == (2, 2, 2)
    R['os dados passam no conferidor'] = not U.confere()
    # o texto diz o número: o que mudou de número não ficou com a frase velha
    R['o texto diz os usos'] = all('na Plena' in U.HABS[k]['limite'] or 'Firmada' in U.HABS[k]['limite'] or ' / ' in U.HABS[k]['limite'] or 'depois' in U.HABS[k]['limite'] or 'Plena' in U.HABS[k]['faz'] for k in PL.mediveis() if U.HABS[k]['quando'] != 'passiva' and (U.numeros_luta(U.HABS[k], 2).get('usos') or 0) > (U.numeros_luta(U.HABS[k], 0).get('usos') or 0))
    # a Pele do lobo: vale sozinho contra quem sangra, caiu ou perdeu metade do PV, e só contra esse
    luta.semente(5); S, f = PL.monta(dict(eu='espada', meus=[], deles=['espada'], ermo=['lobo', 'urso', 'javali'], inicio='colado'), 'pele_emprestada', 1); e = next(x for x in S['L'] if x['lado'] != f['lado']); n1 = unica.luta_n(f, 'pele_emprestada'); UL._pele(S, f, 'pele_emprestada', n1, 'ordem', como='lobo'); ac = n1['opcoes']['lobo']['acerto']
    R['inteiro e sozinho: nada'] = UL.lobo(S, f, e) == 0; e['pv'] = e['pvmax'] // 2; R['com metade do PV'] = UL.lobo(S, f, e) == ac; e['pv'] = e['pvmax']; e['chao'] = True; R['no chão'] = UL.lobo(S, f, e) == ac; e['chao'] = False; e['filetes'].append([4, 3, 'corte', False]); R['sangrando'] = UL.lobo(S, f, e) == ac; e['filetes'].clear(); R['e volta ao nada'] = UL.lobo(S, f, e) == 0
    # o Limo: o inimigo escorrega, os seus não
    luta.semente(6); S, f = PL.monta(dict(eu='mago:verde', meus=['espada'], deles=['espada', 'espada'], inicio='perto'), 'limo_na_pedra', 2); a = next(x for x in S['L'] if x['nome'] == 'Seu2'); e = next(x for x in S['L'] if x['lado'] != f['lado']); UL._arma_chao(S, f, 'limo_na_pedra', unica.luta_n(f, 'limo_na_pedra'), [a['x'], e['x']]); UL.pisa(S, a); UL.pisa(S, e); R['o limo pega o inimigo'] = bool(e['chao']); R['e não os seus'] = not a['chao'] and not a['carga']
    # o Troco: o golpe vale o que o texto diz (três guardados na Plena, 1,75 vez; um, 1,25 vez); no grupo da TÉCNICA, o que passa de +40% se perdia
    def troco(q, sem):
        luta.semente(sem); S, f = PL.monta(PL.cena('troco'), 'troco', 2); e = next(x for x in S['L'] if x['lado'] != f['lado']); f['x'], e['x'] = 0, 1; e['pv'] = e['pvmax'] = 90000; f['uni_troco0'] = 0; f['uni_levou'] = ['Outro1'] * q; UL._troco(S, f, 'troco', unica.luta_n(f, 'troco'), 'ordem', alvo=e); return 90000 - e['pv']
    q = [(a, b) for a, b in ((troco(1, s), troco(3, s)) for s in range(24)) if a > 12 and b]; R['o Troco vale o que diz'] = len(q) >= 5 and all(abs(b / a - 1.75 / 1.25) < 0.12 for a, b in q)
    def pega(g, casa):
        luta.semente(3); S, f = PL.monta(dict(PL.cena('troco'), deles=['espada', 'espada']), 'troco', g); es = [x for x in S['L'] if x['lado'] != f['lado']]; f['x'], es[0]['x'], es[1]['x'] = 0, 1, casa; f['uni_troco0'] = 0; f['uni_levou'] = ['Outro1'] * 4; S['quieto'] = False; S['log'].clear()
        UL._troco(S, f, 'troco', unica.luta_n(f, 'troco'), 'ordem', alvo=es[0]); return sum(f"golpeia {e['nome']}" in str(x) for e in es for x in S['log'])
    R['o Troco pega o segundo homem só na Plena e só ao alcance'] = [pega(0, 1), pega(1, 1), pega(2, 1), pega(2, 5)] == [1, 1, 2, 1]
    # a Rente à Orelha: o amigo inteiro fica na frente; o mais ferido troca de lugar, e só depois do golpe (a haste não bate colada)
    def orelha(pv):
        luta.semente(3); S, f = PL.monta(dict(eu='lança', meus=['espada'], deles=['espada']), 'rente_a_orelha', 2); a, e = next(x for x in S['L'] if x['nome'] == 'Seu2'), next(x for x in S['L'] if x['lado'] != f['lado']); f['x'], a['x'], e['x'] = 0, 1, 2; a['pv'] = int(a['pvmax'] * pv); S['quieto'] = False; S['log'].clear(); UL._golpeia(S, f, 'rente_a_orelha', unica.luta_n(f, 'rente_a_orelha'), [e])
        t = [str(x) for x in S['log']]; b, z = next((i for i, x in enumerate(t) if 'golpeia' in x), 99), next((i for i, x in enumerate(t) if 'troca de lugar' in x), None); return (f['x'], a['x']), b, z
    (a, _, z), (b, i, j) = orelha(1), orelha(.4); R['a Rente à Orelha: inteiro, o amigo fica'] = a == (0, 1) and z is None; R['e o ferido troca, depois do golpe'] = b == (1, 0) and j is not None and j > i
    # o Nome no Caderno: na Recebida, o nome paga pelo que tira do dono e de quem está colado; na Plena, de qualquer um dos seus
    def caderno(g, x):
        luta.semente(4); S, f = PL.monta(dict(eu='mago:pacto', meus=['espada'], deles=['espada']), 'nome_no_caderno', g); a, e = next(o for o in S['L'] if o['nome'] == 'Seu2'), next(o for o in S['L'] if o['lado'] != f['lado']); f['x'], a['x'], e['x'] = 0, x, x + 1; n = unica.luta_n(f, 'nome_no_caderno'); pv = e['pv']
        f['uni_caderno_dos'] = 2 if 'todos' in n['conta'] else 'aliados' in n['conta']; f['uni_caderno'] = [e['nome'], n['paga'], n['teto_do_pv_por_rodada'], e['turnos_n'] + 3, 0, S['r']]; UL._paga_conta(S, e, a, 20); return pv - e['pv']
    R['o Caderno: colado, metade; longe, nada'] = (caderno(0, 1), caderno(0, 4)) == (10, 0); R['e na Plena, tudo, e de todos'] = (caderno(2, 1), caderno(2, 4)) == (20, 20)
    # o Sino no Ar: o robô (e a gente do mundo) espera o morto chegar perto de bater
    luta.semente(5); S, f = PL.monta(PL.cena('sino_no_ar'), 'sino_no_ar', 0); es = [x for x in S['L'] if x['lado'] != f['lado']]; al = [x for x in S['L'] if x['lado'] == f['lado'] and x is not f]; n = unica.luta_n(f, 'sino_no_ar'); quer = lambda: UL.JUIZO['sino_no_ar'](S, f, n, es, al, al, None) is not None
    f['x'] = 0; [x.update(x=1) for x in al]; [x.update(x=5) for x in es]; R['o Sino: o morto longe, espera'] = not quer(); [x.update(x=3) for x in es]; R['perto, toca'] = quer()
    # a Fala no Adro: 28 dias por lugar, e a mesa conta
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; outro_ = next(l for l, x in E['lugares'].items() if (x.get('pop') or 0) > 0 and l != lid); o = U.HABS['fala_no_adro']; nn = o['numeros']['recebida']; E['relogio']['dia'] = 40; ms = E['gente'][pid].setdefault('marca', {}); R['a Fala no Adro: 28 dias'] = N('fala_no_adro', 'a_cada_dias') == (28, 28, 28) and '28 dias' in o['limite']
    ms['unicas'] = {f'fala_no_adro@{outro_}': [24, 1]}; t = CT.quando_volta(E, pid, o, nn); R['a mesa conta por lugar'] = t == f' · pronta {estado.em(E, lid)}; {estado.em(E, outro_)}, daqui a 12 dias'; ms['unicas'][f'fala_no_adro@{lid}'] = [40, 1]; t = CT.quando_volta(E, pid, o, nn); R['e aqui também'] = t.startswith(f' · {estado.em(E, lid)}, daqui a 28 dias; ') and 'pronta' not in t
    ms['unicas'] = {f'fala_no_adro@{lid}': [12, 1]}; R['no dia certo, volta'] = 'pronta' in CT.quando_volta(E, pid, o, nn) and unica._no_limite(E, pid, o, nn, lid) is None; ms['unicas'] = {f'fala_no_adro@{lid}': [13, 1]}; R['e não antes'] = 'daqui a 1 dia' in CT.quando_volta(E, pid, o, nn) and unica._no_limite(E, pid, o, nn, lid) is not None
    o = U.HABS['marca_mae']; nn = o['numeros']['recebida']; ms['unicas'] = {}; R['a da estação, inteira: nada a dizer'] = CT.quando_volta(E, pid, o, nn) == ''; ms['unicas'] = {'marca_mae': [0, 1]}; R['gasta, diz o dia'] = 'volta no Dia 92, daqui a 52 dias' in CT.quando_volta(E, pid, o, nn); ms.pop('unicas')
    o = U.HABS['encomenda_rei']; R['a Encomenda do Rei: o dia em que pode vir'] = 'no Dia 42, daqui a 2 dias' in CT.quando_volta(E, pid, o, o['numeros']['recebida'])
    # a regra nova da LU2 pega a que não cresce, e só ela
    R['a LU2 acusa a que não cresce'] = bool(PL.nao_cresce(dict(k='chama_reino', p=[11.9, 14.6]))) and not PL.nao_cresce(dict(k='chama_reino', p=[11.9, 15.0])) and not PL.nao_cresce(dict(k='convite', p=[2.0, -.1]))
    return _fim('CT18 AS ÚNICAS QUE SE SENTEM', R)


def ct19(n):
    """A TELA NÃO MENTE: o `habilidade.py ver` de cada uma (a de gesto e a de mãos nuas diziam o texto do Romper e "dano +130%"), a medida que não cai de um grau ao outro, o nome dito sem acento, o preço da única
    dito uma vez só, o plural de quem tem o nome no plural, e a árvore que marca também o selo e o cruzamento"""
    import arvore, agora, novas, tabelas_unicas as U, provas_luta_cli as LC, tabelas_arvore as A, unicodedata
    R = {}; sa = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn'); ks = list(H.HABILIDADES); ver = {k: HB.ver(k) for k in ks}; gs = [k for k in ks if H.HABILIDADES[k].get('gesto')]
    ruim = [k for k in ks if re.search(r'DESENHO|\bHB\d|TÉCNICA|contrato|—|[ :]-\d', ver[k])]; R[f'nenhuma fala a língua de quem fez o motor {ruim[:4]}'] = not ruim
    outras = [k for k in ks if k in H.ARTES and k != 'romper_linha' and 'não é de árvore nenhuma' in ver[k]]; R[f'só o Romper diz o texto do Romper {outras[:4]}'] = not outras and 'de um mestre' in ver['romper_linha'].split('\n')[2]
    R['os nove gestos: pela mão, a parte do golpe e quem ensina'] = len(gs) == 9 and all('ninguém o ensina' in ver[k] and 'mão 0 ou 1' in ver[k] and '+1' + str(round(100 * H.ARTES[k]['g']['dano'][0]))[1:] + '%' not in ver[k] for k in gs if 'dano' in H.ARTES[k]['g'])
    R['a Hora Certa: 130% do golpe'] = f"{round(100 * H.ARTES['hora_certa']['g']['dano'][0])}%" in ver['hora_certa'] and '+130%' not in ver['hora_certa']; R['a Guarda Fechada: o fôlego que volta'] = 'de fôlego de volta' in ver['guarda_fechada'] and 'Mana' not in ver['guarda_fechada']
    med = {k: [float(x.replace(',', '.').replace('−', '-')) for x in re.findall(r'[+−]\d+,\d', next((l for l in ver[k].split('\n') if '  a medida (' in l), ''))] for k in ks}
    R['a medida não cai de um grau ao outro'] = sum(bool(v) for v in med.values()) > 50 and all(len(v) == 6 and v == sorted(v) for v in med.values() if v); R['e a que nunca caía fica como era'] = H.medida((1, 2, 2, 5)) == [1, 2, 2, 5] and H.medida((1, 5, 3, 6)) == [1, 4, 4, 6]
    nomes = lambda k: {H.HABILIDADES[k]['nome'], H.HABILIDADES[k]['nome'].split(' ', 1)[1], H.HABILIDADES[k]['nome'].upper()}
    mudos = [x for k in ks for y in nomes(k) for x in (y, sa(y)) if H.chave(x) != k]; R[f'o nome sem acento, com o artigo ou sem ele {mudos[:3]}'] = not mudos
    # a única: o que a frase já cobra não se cobra de novo no fim da linha
    S, f = LC._cena('ultima_martelada'); l = next(x for x in agora.linhas(S) if '`fazer rebite' in x); R['o Rebite: −2 no acerto, uma vez'] = l.count('−2 no acerto') == 1 and l.endswith('sem gastar ação, resta 1')
    R['o efeito com o número do preço não o apaga'] = agora.sem_dobro('acerta menos: −2 no acerto por 1 turno. É a pata', '1 ação, −2 no acerto, resta 1') == '1 ação, −2 no acerto, resta 1' and agora.sem_dobro('colado: 2 de Mana, sem ação, 1 vez por luta: cega', 'sem gastar ação, 2 de Mana, resta 1') == 'resta 1' and agora.sem_dobro('12 de Mana, 1 vez por luta: cega', '2 de Mana') == '2 de Mana'
    dobra = []; q = 0
    for k in list(U.HABS)[:: 1 if n >= 100 else 6]:
        try: S, f = LC._cena(k)
        except (SystemExit, KeyError, ValueError, StopIteration): continue      # (a que não tem cena de luta)
        for x in agora.linhas(S):
            if '`fazer ' in x and 'por luta' in x: q += 1; x.count('sem gastar ação') > 1 and dobra.append(k)
    R[f'nenhuma única diz duas vezes que não gasta ação ({q}) {dobra[:3]}'] = q > 5 and not dobra
    # a árvore
    E, pid = mundo(); p = E['gente'][pid]; velho = p.get('talento'); p.update(nivel=60, arvore=[], habilidades={}); p['maestria'] = dict(p['maestria'], espada=8, arco=8); p['talento'] = dict(velho or {}, fio=-2, tiro=-2)
    t = arvore.trancadas(p, ['fio_trunfos']); t2 = arvore.trancadas(p, ['arte_duas_setas']); t3 = arvore.trancadas(p, ['fio_sanha']); R[f'os Trunfos nascem, a Sanha nasce ({t} | {t2})'] = 'os Trunfos nascem Adepto' in t and (not t2 or 'as Duas Setas nascem' in t2) and 'a Sanha nasce Adepto' in t3
    p['talento'] = velho; serve = lambda k: 'com a sua arma de hoje, X, este nó não serve: pede Y' if k in ('fio_selo', 'x_forja_fio') else ''; tela = arvore.ver_arvore(p, 'fio', serve); fim = tela.split('  cruzamentos: ')[1].split('\n')[0]
    R['o selo e o cruzamento avisam da arma de hoje, e dizem se se compram'] = tela.count('este nó não serve') == 2 and all(c in '□▸■' for c in (y.strip()[0] for y in fim.split(' · '))); p['arvore'] = ['x_forja_fio']; R['e o que já é seu não avisa'] = '■ ' + next(c['nome'] for c in A.CRUZAMENTOS if c['chave'] == 'x_forja_fio') in arvore.ver_arvore(p, 'fio', lambda k: 'não serve' if k == 'x_forja_fio' else '') and 'não serve' not in arvore.ver_arvore(p, 'fio', lambda k: 'não serve' if k == 'x_forja_fio' else '')
    return _fim('CT19 A TELA NÃO MENTE', R)


# ============================================================ HB17 e HB18 ============================================================
LE = ('num', 'n', 'g', 'vale')      # as funções que dão o número de uma habilidade (tabelas_habilidades.num, habilidade.n, .g, .vale)
SO_PELO_GRAU = {                # os números que a tela mostra e o código lê pelo grau (gr >= 2), e não pelo campo: a prova confere que os dois dizem a mesma coisa
    ('roda', 'fecho'): 2, ('roda', 'abrir'): 3, ('roda', 'guarda'): 5, ('bigorna', 'firme'): 2, ('ferro_brasa', 'luta'): 2, ('manter', 'segura'): None, ('estanca', 'firma'): 4, ('avaliador', 've'): None, ('palavra_firme', 'nao_ofende'): 2}
PELA_CONSTANTE = {('roda', 'entra'): 'RODA_ENTRA'}                                                                # os que moram numa constante do catálogo (a prova confere que é a mesma lista)
PELA_VARIAVEL = {('tranco', 'acerto'), ('corte_fundo', 'acerto'), ('rasteira', 'acerto'), ('traco_fiel', 'erra'), ('medida_certa', 'erra')}      # e os que ele lê com a chave numa variável (a declarada; a folga)


def leitores():
    """(a chave: as funções do motor que pedem um número dela; os pares (chave, campo) pedidos), lidos do próprio código, módulo por módulo"""
    import ast, glob
    quem, par = {}, set()
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '*.py'))):
        m = os.path.basename(f)[:-3]
        if m.startswith(('provas', 'tabelas')): continue
        for fn in ast.walk(ast.parse(open(f, encoding='utf-8').read())):
            if not isinstance(fn, ast.FunctionDef): continue
            for c in ast.walk(fn):
                if not isinstance(c, ast.Call) or (c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, 'id', None)) not in LE: continue
                cs = [x.value for a in c.args for x in ast.walk(a) if isinstance(x, ast.Constant) and isinstance(x.value, str)]
                for k in cs:
                    if k in H.HABILIDADES: quem.setdefault(k, set()).add(f'{m}.{fn.name}'); par |= {(k, x) for x in cs}
    return quem, par


def _de_luta(k):
    """a cena de luta em que o robô usa a habilidade k: (f(hab) → quem a tem, f() → o outro lado, como começa)"""
    import provas_habilidades as PH, provas
    L1 = PH.lado; arq = PH.arqueiro; fracos = lambda q: [L1(f'b{i}', None, 'espada', cat=1, arm=1, nivel=30) for i in range(q)]; mg = lambda nm, h=None: provas.mago(nm, sabe=('seta', 'lança-de-fogo', 'raio', 'escudo'), **({'habilidades': dict(h)} if h else {}))
    tres = lambda pre, h=None: [L1(f'{pre}{i}', h if i == 0 else None, 'espada') for i in range(3)]; h = H.ARTES.get(k); fam = PH.DUELO.get(k)
    if k == 'romper_linha': return (lambda x: [L1('a', x, 'espada'), arq('a2')]), (lambda: [L1('b', None, 'espada'), arq('b2')]), 'perto'
    if h and h.get('so_em'):                                 # (a técnica que pede o outro já ferido, caído ou preso: os dois lados da conta levam o Corte Fundo, que o deixa sangrando)
        return (lambda x: [L1('a', dict(x or {}, corte_fundo=3), 'espada')]), (lambda: [L1('b', None, 'espada')]), 'perto'
    if h and h.get('armas') and set(h['armas']) != set(C.PERTO) and h['armas'][0] in ('adaga', 'punho', 'besta'):      # (a técnica de uma arma só)
        w = h['armas'][0]; duro = dict(arm=3) if 'prot' in h['g'] or k == 'faca_costela' else {}      # (a Faca na Costela: o robô a guarda para a armadura melhor que a adaga)
        if w == 'besta': return (lambda x: [dict(PH.veste(PH.padrao('a', 50, molde='arqueiro'), arma=('besta', 2), arma2=('adaga', 2), armadura=('couro', 2)), **({'habilidades': dict(x)} if x else {}))]), (lambda: [L1('b', None, 'espada')]), 'longe'
        return (lambda x: [L1('a', x, w)]), (lambda: [L1('b', None, 'espada' if w == 'adaga' else w, **duro)]), 'perto'
    if h:
        fam = {None: 'espada', 'fio': 'espada', 'haste': 'lança', 'peso': 'martelo', 'tiro': None}.get(h.get('arvore'), 'espada'); varios = h['alvo'] not in ('um', 'si')
        if fam is None: return (lambda x: [arq('a', x)]), (lambda: [L1(f'b{i}', None, 'espada') for i in range(3 if varios else 1)]), 'longe'
        if varios: fam = {'fio': 'montante', 'haste': 'alabarda', 'peso': 'malho'}.get(h.get('arvore'), fam)
        return (lambda x: [L1('a', x, fam)]), (lambda: fracos(4) if varios else [L1('b', None, fam)]), 'longe' if 'ponta' in h['g'] else 'perto'
    if fam: return (lambda x: [L1('a', x, fam)]), (lambda: [L1('b', None, fam)]), 'perto'
    if k == 'golpe_quebra': return (lambda x: [L1('a', x, 'martelo')]), (lambda: [L1('b', None, 'martelo', arm=3)]), 'perto'
    if k == 'rasteira': return (lambda x: [L1('a', x, 'lança')]), (lambda: [L1('b', None, 'lança')]), 'perto'
    if k == 'varrida': return (lambda x: [L1('a', x, 'montante')]), (lambda: fracos(3)), 'perto'
    if k == 'manter': return (lambda x: [L1('a', x, 'lança')]), (lambda: [L1('b', None, 'espada')]), 'longe'
    if k == 'mira_firme': return (lambda x: [arq('a', x)]), (lambda: [dict(PH.veste(PH.padrao('b', 50, molde='arqueiro'), arma=('arco', 2), arma2=('adaga', 2), armadura=('couro', 3)))]), 'longe'
    if k == 'golpe_voto': return (lambda x: [provas.clerigo('a', **({'habilidades': dict(x)} if x else {}))]), (lambda: [L1('b', None, 'espada')]), 'perto'
    if k == 'pe_lebre': return (lambda x: [arq('a', x)]), (lambda: [L1('b', None, 'espada')]), 'longe'
    if k in ('corrente', 'mao_rito', 'mana_curta'): return (lambda x: [mg('a', x)]), (lambda: [mg('b')]), 'longe'
    if k in ('vigilia', 'sopro_volta'): return (lambda x: tres('a', x)), (lambda: tres('b')), 'perto'
    return None


def _lutas(k, com, n=10):
    """n lutas da cena de k, com e sem ela, as mesmas sementes: (o que sobrou de cada lado, quantas vezes ela agiu)"""
    a, b, ini = _de_luta(k); out = []; usos = 0
    for i in range(n):
        luta.semente(9000 + i); S = luta.nova(a({k: 4} if com else None), b(), quieto=True, inicio=ini); luta.corre(S); out.append((S['fim'], S['r'], round(sum(max(0, f['pv']) for f in S['L'])), sum(f.get('mana') or 0 for f in S['L']))); usos += sum((f.get('hab_usos') or {}).get(k, 0) for f in S['L'])
    return out, usos


def _cenas_do_mundo():
    """{chave: f(E, pid, ouvinte) → o número que a habilidade muda} das que agem fora da luta: a cena mínima, a mesma pessoa com ela (no Perito) e sem ela"""
    import fala, mercado
    faixas = lambda c: tuple(round(c[x], 6) for x in ('passa', 'bem', 'preco', 'nao', 'ofende'))
    conta = lambda jeito='firme', cam=None, **k: (lambda E, pid, q: faixas(fala.conta(E, pid, q, 'medio', jeito, cam, **k)))
    def fio(E, pid, q): E['gente'][pid]['marca']['fio'] = dict(lugar=estado.onde(E, pid), dia=E['relogio']['dia'], n=2); return faixas(fala.conta(E, pid, q, 'medio'))
    def lingua(E, pid, q): alvo = next(iter(mercado.prateleira(E, E['gente'][pid]['lugar']))); return 0 if recusa(fala._regateio, E, pid, alvo, 1, 'firme') else fala._regateio(E, pid, alvo, 1, 'firme')[4]
    def malho(E, pid, q): quieto(HB.esquenta, E, pid, 'o', 0, 4); return HB.trabalho(E, pid)['prumo']
    def hoje(k): return lambda E, pid, q: (E['gente'][pid]['marca'].update({k: E['relogio']['dia']}), HB.trabalho(E, pid))[1]
    def brio(E, pid, q): E['gente'][q].setdefault('maestria', {})['forja'] = 6; return HB.trabalho(E, pid)['prumo'], HB.alivio(E, pid, 'forja')
    def esq(E, pid, q): E['gente'][pid]['marca']['esquenta'] = dict(dia=E['relogio']['dia'], n=1, ate=estado.agora(E) + 1); return HB.esquenta_pilha(E, pid)['dias']
    def sem_erro(f): return lambda *a: (lambda e: 0 if e else 1)(recusa(f, *a))
    def benze(E, pid, q): recusa(CT.benze, E, pid); return estado.firmeza(E, pid)
    def talho(E, pid, q): return 0 if recusa(CT.talho, E, pid, PB.nasce(E, pid, 'arma', 2, familia='espada', efeitos=[{'chave': 'expoe'}]), None, True) else 1
    def olho(E, pid, q):
        E['gente'][pid]['nivel'] = 60                       # com vaga de sobra para o que o estalo acender
        hb = E['gente'][pid]['habilidades']; fam = next(f for f, ks in H.ESTALO_LISTA.items() if any(k not in hb and 'E' in H.HABILIDADES[k]['origens'] for k in ks))
        S = dict(L=[], usadas=['x'], itens={'x': dict(familia=fam)}, dureza={'A': 3}); f = dict(estado='pe', arma=dict(item='x', nome='a espada'), lado='A', id=pid); quieto(HB.estalo, E, S, f, pid); return next((d.get('chance') or d.get('contra') for d in reversed(E['turno']['dados']) if 'estalo' in d['o_que']), None)
    def eco(E, pid, q): quieto(CT.eco, E, dict(L=[dict(id=pid, eco={'sanha': 2}, estado='pe')]), [pid]); return sum('o Eco de Golpe' in x for x in E['turno']['notas'])
    def marcha(E, pid, q): import ato; descansa(E, pid); quieto(ato.passa, E, pid, 2, 'viagem', esforco='leve', uso='estrada'); return E['gente'][pid]['corpo']['cansaco']
    def corta(E, pid, q): import regiao; lg, est = max((E['lugares'][e]['longe'], e) for e, o in regiao.estradas(E, E['gente'][pid]['lugar'])); x = CT.picada(E, pid, est, lg); return x['ida'] if isinstance(x, dict) else lg
    def praca_(E, pid, q): qs = outro(E, pid, 3); t = []; return 0 if recusa(lambda: t.append(quieto(CT.praca, E, pid, qs[0], 'medio', 'a prova', ','.join(qs), so_conta=True))) else len(qs)
    def ferido(E, pid, q):
        import provas_habilidades as PH
        luta.semente(3); S, qm = _na_luta([PH.lado('a', {k: r for k, r in E['gente'][pid]['habilidades'].items() if k in ('estanca', 'ferro_brasa')}, 'espada')], [PH.lado('b', None, 'espada')]); a = qm('a'); a['x'], qm('b')['x'] = 0, 9; a['pv'] = a['pvmax'] // 2
        for t in (5, 4, 3): luta._filete(S, a, t, 5, 'efeito')
        return S, a
    def estanca(E, pid, q): S, a = ferido(E, pid, q); luta._ata(S, a, None); return a['pv'], luta._filetes_rodada(a)
    def ferro(E, pid, q): S, a = ferido(E, pid, q); HB.faz(S, a, ('hab', 'ferro_brasa', None)) if 'ferro_brasa' in (a.get('hab') or {}) else luta._ata(S, a, None); return luta._filetes_rodada(a)
    def penhor(E, pid, q): x = recusa(CT.penhor_de, E, pid, q, dict(penhor='a prova', ate='9')); return 0 if x else faixas(fala.conta(E, pid, q, 'medio', penhor=CT.penhor_de(E, pid, q, dict(penhor='a prova', ate='9'))))
    def ler(E, pid, q): import provas_habilidades as PH; S, qm = _na_luta([PH.lado('a', E['gente'][pid]['habilidades'], 'espada')], [PH.lado('b', None, 'espada')]); return HB.fresta(S, qm('a'), luta.arma_de(S, qm('a')))
    p = lambda f: (lambda E, pid, q: f(E['gente'][pid]))
    return dict(estanca=estanca, ferro_brasa=ferro, esquenta=esq, trato=lambda E, pid, q: HB.trato(E, pid)['dias'], benzimento=benze, fio_conversa=fio, lingua=lingua,
                palavra_firme=conta('duro'), voz_praca=praca_, avaliador=p(lambda x: CT.no_regateio(x, 0)), ameaca_surda=conta('duro', ameaca=True), penhor=penhor, malho_quente=malho, paciencia=lambda E, pid, q: (E['gente'][pid]['marca'].update(paciencia=E['relogio']['dia']), HB.alivio(E, pid, 'forja'))[1],
                tempera_certa=hoje('tempera_certa'), brio=brio, reparo=lambda E, pid, q: HB.reparo(E, pid), ajuste_fino=lambda E, pid, q: HB.ajuste(E, pid), ler_peca=ler, faro_trilha=lambda E, pid, q: CT.faro(E, E['gente'][pid]), traco_fiel=p(lambda x: CT.estrago(x, 5)), medida_certa=p(lambda x: CT.folga(x, 'medida_certa')),
                colher_jeito=p(lambda x: HB.chance_copia(x, 'corte_fundo')), olho_luta=olho, risco_talho=talho, eco_golpe=eco, picada=corta, passo_manso=p(lambda x: CT.passo(x, 'escondido')), marcha_longa=marcha)


def hb17(n):
    """nenhuma muda: cada chave tem quem a leia no código, cada número da tela é lido, e na cena mínima a mesma pessoa com ela e sem ela dá número diferente"""
    quem, par = leitores(); mau = []; tot = 0; mundo_ = _cenas_do_mundo(); sem_cena = []
    for k, h in H.HABILIDADES.items():
        if h.get('gesto'): continue
        tot += 1
        if k not in H.ARTES:
            if not quem.get(k): mau.append(f'{k}: ninguém a lê')
            for c in h['g']:
                if (k, c) in par or (k, c) in PELA_VARIAVEL: continue
                if (k, c) in PELA_CONSTANTE:
                    if tuple(getattr(H, PELA_CONSTANTE[(k, c)])) != tuple(h['g'][c]): mau.append(f'{k}.{c}: a tela diz um número e o código lê outro')
                    continue
                if (k, c) not in SO_PELO_GRAU: mau.append(f'{k}.{c}: número que ninguém lê'); continue
                d = SO_PELO_GRAU[(k, c)]
                if d is not None and [bool(x) for x in h['g'][c]] != [g >= d for g in range(6)]: mau.append(f'{k}.{c}: a tela diz um grau e o código lê outro')
        if k in mundo_:
            def um(com): E, pid = mundo({k: 3} if com else None); q = outro(E, pid, 1)[0]; return mundo_[k](E, pid, q)
            a, b = um(True), um(False)
            if a == b: mau.append(f'{k}: com e sem, o mesmo número ({str(a)[:60]})')
        elif _de_luta(k):
            (a, us), (b, _) = _lutas(k, True), _lutas(k, False)
            if a == b: mau.append(f'{k}: com e sem, a mesma luta')
            elif not us: mau.append(f'{k}: a luta muda, mas o uso não se conta')
        else: sem_cena.append(k)
    return ('HB17 NENHUMA MUDA', f"{tot} habilidades" + (f" · ERRADO: {' · '.join(mau[:12])}" if mau else ': todas têm quem as leia, e na cena delas o número muda') + (f" · SEM CENA: {', '.join(sem_cena)}" if sem_cena else ''), not mau and not sem_cena)


def hb18(n):
    """nenhum grau mudo: em cada degrau do catálogo (fora os gestos, que não têm grau), um número diferente, e a frase da subida diz qual"""
    mudos = []; calados = []; tot = 0
    for k, h in H.HABILIDADES.items():
        if h.get('gesto'): continue
        for g in range(1, 6):
            tot += 1
            if C.mudo(h['g'], g): mudos.append(f'{k} {H.CURTO[g]}')
            elif not HB._abre(k, g): calados.append(f'{k} {H.CURTO[g]}')
    # a conferência: nenhum degrau tira o que o de baixo dava (um número que sobe com o grau não desce em nenhum), e a frase não tropeça ("lê também: e a durabilidade")
    peso = lambda v: float(v) if isinstance(v, (bool, int, float)) else (v[0] * v[1] if isinstance(v[0], float) else v[0] * (v[1] + 1) / 2) if isinstance(v, tuple) else (lambda m: int(m[1]) * (int(m[2]) + 1) / 2 if m else None)(re.fullmatch(r'(\d+)d(\d+)', str(v)))
    for k, h in H.HABILIDADES.items():
        if h.get('gesto'): continue
        for c, v in h['g'].items():
            x = [peso(y) for y in v]
            if None not in x and sorted(x) != x and sorted(x, reverse=True) != x: mudos.append(f'{k}.{c} sobe e desce')
        calados += [f'{k} {H.CURTO[g]} (tropeça)' for g in range(1, 6) if ': e ' in C.diz(h, k, g - 1, g)]
    import tabelas_build as TB; vazias = [k for k, (c, _) in TB.FAZ_NUM.items() if c not in H.HABILIDADES[k]['g']]      # a frase da oferta que lê um número que o catálogo já não tem
    return ('HB18 NENHUM GRAU MUDO', f"{tot} degraus: mudos {mudos[:8] or 'nenhum'} · que a tela não diz {calados[:8] or 'nenhum'} · frases da oferta sem o número que prometem: {vazias or 'nenhuma'}", not mudos and not calados and not vazias)


def ct20(n):
    """(a conferência) a técnica de antes cuja tela diz "de um mestre" tem mestre: no mundo novo e no save que recebe a entrada"""
    import etapa310, gera, mestres, mercado
    R = {}; mau = []; um = []
    for s in (3, 7, 11):
        E, _ = quieto(gera.mundo, s); R[f'o mundo {s} já nasce com eles, e inteiro'] = mestres.vale(E) and not estado.valida(E)
        q = {k: len(mestres.ensinam(E, k)) for k in mestres.antigas()}; mau += [f'{k} (mundo {s})' for k, v in q.items() if not v]; um += [k for k, v in q.items() if v == 1]
    R[f"das {len(q)} técnicas, em três mundos, nenhuma sem quem a ensine" + (f': {mau[:6]}' if mau else '')] = not mau
    A = copy.deepcopy(E); A['mundo']['oculto'].pop(mestres.MARCO)
    for i, p in A['gente'].items():
        for k, r in list((p.get('habilidades') or {}).items()):
            if k in mestres.antigas() and isinstance(r, dict) and r.get('origem') == 'mestre' and not p.get('jogador'): p['habilidades'].pop(k)
    hb = {i: set(p.get('habilidades') or {}) for i, p in A['gente'].items()}; p0 = mercado.prata_do_mundo(A); ev = etapa310.das_frentes(A, lambda t, ef, x, l=None: estado.aplica(A, t, ef, onde=l, texto=x))
    ganho = [len(set(p.get('habilidades') or {}) - hb[i]) for i, p in A['gente'].items() if i in hb]
    R['no save, entra sozinha, uma vez, sem prata nova, e cada pessoa ganha uma no máximo, sem perder nada'] = ev == {'mestres': 2} and mercado.prata_do_mundo(A) == p0 and not estado.valida(A) and max(ganho) == 1 and all(h <= set(A['gente'][i].get('habilidades') or {}) for i, h in hb.items()) and all(mestres.ensinam(A, k) for k in mestres.antigas())
    R['a segunda vez recusa'] = 'não roda duas vezes' in (recusa(mestres.efeitos_entrada, A) or '')
    return ('CT20 QUEM DIZ "DE UM MESTRE" TEM MESTRE', f"{len(q)} técnicas de antes (com um mestre só em algum mundo: {len(set(um))}) · " + ' · '.join(('' if v else 'ERRADO: ') + k for k, v in R.items()), all(R.values()))


PROVAS = dict(CT1=ct1, CT2=ct2, CT3=ct3, CT4=ct4, CT5=ct5, CT6=ct6, CT7=ct7, CT8=ct8, CT9=ct9, CT10=ct10, CT11=ct11, CT12=ct12, CT13=ct13, CT14=ct14, CT15=ct15, CT16=ct16, CT17=ct17, CT18=ct18, CT19=ct19, CT20=ct20, HB17=hb17, HB18=hb18)


def mede_romper(n):
    """a medida do Romper na cena dele (dois de espada, e um o tem, contra o homem da frente e o arqueiro atrás dele), nos seis graus: a vitória a mais de quem o tem, em pontos. É a tupla de tabelas_catalogo.MEDIDO_ROMPER"""
    import provas_habilidades as PH
    vence = lambda hb, m: 100 * PH.vence(lambda: [PH.lado('a', hb, 'espada'), PH.lado('a2', None, 'espada')], lambda: [PH.lado('b', None, 'espada'), dict(PH.arqueiro('b2'), linha='trás')], m, 91001, inicio='longe')
    sem = vence(None, 2 * n); out = []
    for g in range(6): out.append(round(vence({'romper_linha': g}, n) - sem, 1)); print(f"  {H.CURTO[g]} {out[-1]:+.1f}", flush=True)
    print(f'MEDIDO_ROMPER = {tuple(out)}      ({n} lutas por grau, {2 * n} sem ele: {sem:.1f}% de vitória)')


def provas(n, so=None):
    ok = tot = 0
    for nome, f in PROVAS.items():
        if so and nome not in so: continue
        tot += 1
        try: t, deu, passa = f(n)
        except SystemExit as e: t, deu, passa = nome, f'saiu: {e}', False
        except Exception as e:
            import traceback; t, deu, passa = nome, f'quebrou: {type(e).__name__}: {e} ({traceback.extract_tb(e.__traceback__)[-1].lineno})', False
        print(f"  {'passa' if passa else 'FALHA'}  {t}: {deu}", flush=True); ok += passa
    print(f"\n{ok} de {tot} provas passam."); return ok == tot


if __name__ == '__main__':
    a = sys.argv[1:]; so = next((x[3:].split(',') for x in a if x.startswith('so=')), None); n = next((int(x) for x in a if x.isdigit()), 200)
    if 'mede=romper' in a: mede_romper(n); sys.exit(0)
    sys.exit(0 if provas(n, so) else 1)
