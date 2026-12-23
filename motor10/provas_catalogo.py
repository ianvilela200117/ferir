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
CT15 QUEM LANÇA E QUEM VELA: a Mana Curta, a Mão no Rito, a Corrente e a Vigília, em cada grau.
HB17 NENHUMA MUDA: cada chave do catálogo tem quem a leia (LEITOR) e, na cena mínima, com e sem ela, o número muda.
HB18 NENHUM GRAU MUDO: cada habilidade, em cada degrau, muda um número, e a tela da subida o diz.
Uso: python3 provas_catalogo.py [N] [so=CT1,HB17,...]
"""
import copy, inspect, os, sys, importlib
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
    E, pid, e4, _ = sala(4, 0); E['gente'][pid]['marca']['masmorra'].update(fase='encontro', encontro=e4); R['a mesa diz'] = 'NÃO OUVIRAM' in '\n'.join(masmorra.le_encontro(E, pid))
    E, pid = mundo({'passo_manso': 4}); L = []; R['o bicho do acaso é dele'] = CT.calado(E, pid, dict(viu='bicho', especie='lobo', n=1), L)['viu'] == 'caçador' and CT.calado(E, pid, dict(viu='eles', tipo='bicho'), L)['viu'] == 'nós' and CT.calado(E, pid, dict(viu='eles', tipo='bando'), L)['viu'] == 'eles' and len(L) == 2
    R['a falha por pouco não dá surpresa a eles'] = CT.calado_ali(E, pid, 'eles', 'A', 1, fake(-2), L) is None and CT.calado_ali(E, pid, 'eles', 'A', 1, fake(-9), L) == 'A'
    # na rua: a falha é escrita, e a que foi por pouco não tem dono
    ts = []
    for i in range(60):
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
    R = {}; dia = lambda E, d: estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA * d]], texto='dias')
    for g in range(6):
        nm = H.CURTO[g]; s = H.num('penhor', 'segura', g); mais, menos = H.num('penhor', 'cumprida', g), H.num('penhor', 'quebrada', g)
        for m in (3, -1, 1 - s, -s, 7):
            E, pid, qs = praca({'penhor': g}); q = qs[0]; hoje = E['relogio']['dia']; pn = CT.penhor_de(E, pid, q, dict(penhor='o conserto do sino', ate=str(hoje + 3))); t = fala.conta_pedido(E, pid, q, 'medio', penhor=pn); a0 = len(E['turno']['perguntas'])
            with margem(m): x, tx = quieto(fala.pede, E, pid, q, 'medio', 'que abra o portão', penhor=pn)
            aberto = q in (E['gente'][pid]['marca'].get('penhor') or {}); quer = 'bem' if m >= 6 else 'preco' if m > -s else 'nao'
            R[f'{nm} por {m}: {x["faixa"]}'] = x['faixa'] == quer and aberto == (quer == 'preco') and f'menos de {s}' in t and len(E['turno']['perguntas']) == a0 and not estado.valida(E)
        E, pid, qs = praca({'penhor': g}); q = qs[0]; hoje = E['relogio']['dia']; pn = dict(o_que='o conserto do sino', ate=hoje + 3); c = fala.conta(E, pid, q, 'medio', penhor=pn); c0 = fala.conta(E, pid, q, 'medio')
        R[f'{nm}: a conta soma um'] = abs(c['passa'] + c['nao'] + c['ofende'] - 1) < 1e-9 and c['passa'] > c0['passa'] and abs(c['bem'] - c0['bem']) < 1e-9 and abs(c['ofende'] - c0['ofende']) < 1e-9
        fala.conta_pedido(E, pid, q, 'medio', penhor=pn)
        with margem(2): quieto(fala.pede, E, pid, q, 'medio', 'que abra o portão', penhor=pn)
        op = gente.opiniao(E, q, pid)[0]; F = copy.deepcopy(E); mesa_ = CT.voce(E)
        R[f'{nm}: a mesa diz'] = len(mesa_) == 1 and f'PENHOR: o conserto do sino' in mesa_[0] and f'cumprir +{mais}' in mesa_[0] and f'quebrar −{-menos}' in mesa_[0] and f'habilidade.py cumpre {q}' in mesa_[0]
        R[f'{nm}: uma por pessoa'] = 'já deve a palavra' in (recusa(CT.penhor_de, E, pid, q, dict(penhor='outra', ate=str(hoje + 2))) or '')
        t = quieto(CT.cumpre, E, pid, q, 'subiu ao campanário'); R[f'{nm}: cumprida'] = gente.opiniao(E, q, pid)[0] == min(10, op + mais) and not CT.voce(E) and f'+{mais}' in t and not estado.valida(E)
        for d in (3, 1): dia(F, d); quieto(CT.virada, F); R[f'{nm}: vencida {d}'] = (gente.opiniao(F, q, pid)[0] == op) if d == 3 else (gente.opiniao(F, q, pid)[0] == max(-10, op + menos) and any('A PALAVRA QUEBRADA' in x and '(à mesa)' in x for x in F['turno']['notas']) and not CT.voce(F))
    E['gente'][pid]['marca'].pop('nao', None); fala.conta_pedido(E, pid, q, 'grande', penhor=pn)
    with margem(1): quieto(fala.pede, E, pid, q, 'grande', 'outra coisa', penhor=pn)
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
        R[f'o regateio vale ({nm})'] = fala.passos(E, pid, 'metal:0') >= 1 and not estado.valida(E)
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
        R[f'{nm}: só quem se benzeu'] = all(estado.firmeza(E, q) == f0[q] for q in qs if q not in al); R[f'{nm}: a mesa'] = any(f'benzidos até o amanhecer ({b:+d}): você' in x for x in CT.voce(E))
        if len(qs) > cabem: R[f'{nm}: quantos cabem'] = 'alcança' in (recusa(CT.benze, copia_sem_uso(E, pid, 'benzimento'), pid, qs[:cabem + 1]) or '')
        R[f'{nm}: uma vez por dia'] = 'já saiu hoje' in (recusa(CT.benze, E, pid) or '') and not estado.valida(E); falta = M.BLOCOS_DIA - E['relogio']['bloco']
        estado.aplica(E, 'tempo', [['relogio', falta]], texto='a noite'); R[f'{nm}: ainda na virada da noite'] = E['relogio']['bloco'] == 0 and estado.firmeza(E, pid) == f0[pid] + b; estado.aplica(E, 'tempo', [['relogio', 1]], texto='a manhã'); R[f'{nm}: e acaba com ela'] = estado.firmeza(E, pid) == f0[pid]
    E, pid, qs = praca({'benzimento': 5}); q = qs[0]; E['gente'][pid].setdefault('lacos', {})[q] = 'companheiro'; t = quieto(CT.benze, E, pid); R['sem nomes, os da casa'] = E['gente'][q]['nome'] in t and CT.benzido(E, E['gente'][q]) == 4; E, pid, qs = praca(); R['quem não tem'] = 'não tem o Benzimento' in (recusa(CT.benze, E, pid) or '')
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
    return _fim('CT15 QUEM LANÇA E QUEM VELA', R)


# ============================================================ HB17 e HB18 ============================================================
def hb18(n):
    """nenhum grau mudo: em cada degrau do catálogo (fora os gestos, que não têm grau), um número diferente, e a frase da subida diz qual"""
    mudos = []; calados = []; tot = 0
    for k, h in H.HABILIDADES.items():
        if h.get('gesto'): continue
        for g in range(1, 6):
            tot += 1
            if C.mudo(h['g'], g): mudos.append(f'{k} {H.CURTO[g]}')
            elif not HB._abre(k, g): calados.append(f'{k} {H.CURTO[g]}')
    return ('HB18 NENHUM GRAU MUDO', f"{tot} degraus: mudos {mudos[:8] or 'nenhum'} · que a tela não diz {calados[:8] or 'nenhum'}", not mudos and not calados)


PROVAS = dict(CT1=ct1, CT2=ct2, CT3=ct3, CT4=ct4, CT5=ct5, CT6=ct6, CT7=ct7, CT8=ct8, CT9=ct9, CT10=ct10, CT11=ct11, CT12=ct12, CT13=ct13, CT14=ct14, CT15=ct15, HB18=hb18)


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
    sys.exit(0 if provas(n, so) else 1)
