#!/usr/bin/env python3
"""provas_forja_outros.py — MOTOR 10, variedade, área 4 parte 3. Mundo em pasta temporária (MOTOR10_MUNDO); nunca o save. `python3 provas_forja_outros.py`"""
import os, sys, tempfile, copy, json, random, contextlib, io, time
_TMP = os.environ.get('MOTOR10_MUNDO') or tempfile.mkdtemp(prefix='a04_outros_'); os.environ['MOTOR10_MUNDO'] = _TMP
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
assert os.path.realpath(_TMP) != os.path.realpath(os.path.join(AQUI, 'mundo'))
import ganchos as G, estado, ato, oficio, luta, teste, essencias, bichos, itens, materiais as M, tabelas as TB, tabelas_materiais as TM, tabelas_essencias as TE
import provas_oficio as PO, etapa_variedade, forja_alta as FA, forja_outros as F, tabelas_forja_outros as T

FALHAS = []; T0 = time.time()
def ok(c, o_que):
    if not c: FALHAS.append(o_que); print('  FALHOU:', o_que)
def secao(n): print(f'-- {n} ({time.time() - T0:.0f}s)')
def recusa(f, *a):
    try: f(*a)
    except SystemExit as x: return str(x.code)
    return None


def mat(base, cat=None, ess=None, grupo=None):
    return next(n for n, m in sorted(TM.MATERIAL.items()) if (not base or m['base'] == base) and (cat is None or m['cat'] == cat) and (ess is None or m['essencia'] == ess) and (grupo is None or m['grupo'] == grupo))


def mundo(semente=3, carga=()):
    E = PO.oficina_de_prova(semente, nivel=2, mao=4, prata=2000, carga=dict(carga))
    l = E['lugares']['vila']; l.update(botica=2, rio=True)
    base = E['gente']['eu']; base['maestria'].update(couro=4, alquimia=4, forja=4)
    for k, nome in (('tilo', 'Tilo'), ('bia', 'Bia')):
        E['gente'][k] = dict(copy.deepcopy(base), nome=nome, jogador=False, moedas=100, carga={}, maestria=dict(couro=6, alquimia=6, forja=6), marca={})
    etapa_variedade.entra(E)
    return E


def peca(E, tipo, cat, nome, dono='eu', **kw):
    it = PO.PM.item(tipo, cat, nome, dono=dono, **kw); estado.aplica(E, 'gera', [['item', 'nasce', it]], texto='peça de prova')
    return next(i for i, x in E['itens']['itens'].items() if x['nome'] == nome)


def da(E, pid, **bens): estado.aplica(E, 'gera', [['pessoa', pid, 'carga.' + k, 'soma', n] for k, n in bens.items()], onde='vila', texto='material de prova')
def carga(E, d, pid='eu'): da(E, pid, **d)
def ch(n): return M.chave(n)


# ---------- as obras ----------
COISAS = dict(flechas=('madeira', 1), gole=('erva', 1), bainha=('couro', 1), avesso=('couro', 1), tambor=('couro', 1))


def prepara(k):
    E = mundo()
    if k == 'tambor': n = mat('couro', grupo='parte', cat=1)
    elif k == 'avesso':
        base = mat('metal', cat=1); op = TE.OPOSTA[TM.MATERIAL[base]['essencia']]
        n = next(x for x, m in sorted(TM.MATERIAL.items()) if m['base'] in ('couro', 'erva') and m['essencia'] == op)
    else: n = mat(COISAS[k][0], cat=COISAS[k][1])
    iid = None
    if k == 'avesso':
        iid = peca(E, 'armadura', 1, 'Couraça de Prova', material='couro'); E['itens']['itens'][iid]['materia_de'] = mat('metal', cat=1)
    if k == 'bainha': iid = peca(E, 'arma', 1, 'Lâmina de Prova', familia='espada')
    carga(E, {ch(n): 3, f'couro:{min(2, F._cat(ch(n)))}': 4, f'madeira:{min(2, F._cat(ch(n)))}': 4, 'madeira:0': 4, f'metal:{min(2, F._cat(ch(n)))}': 4, f'erva:{min(2, F._cat(ch(n)))}': 4})
    E['gente']['eu']['maestria'].update(couro=8, alquimia=8, forja=8)
    return E, n, iid


def faz_e_fecha(E, k, n, iid, margem):
    a = [k] + ([iid] if iid else []) + [f'mat={n}']
    r = F.c_faz(E, a); oid = next(iter(oficio.obras_de(E, 'eu')), None)
    if not oid: return r, None
    o = E['itens']['obras'][oid]; estado.aplica(E, 'forjar', [['obra', oid, 'blocos', 'soma', o['pede'] - o['blocos']]], onde='vila', quem=['eu'], texto='prova: os blocos')
    era = teste.rola
    def falso(*a_, **k_):
        x = era(*a_, **k_); x['total'] = x['contra'] + margem; x['passou'] = margem >= 0; return x
    teste.rola = falso
    try: R = oficio.remata(E, oid)
    finally: teste.rola = era
    return r, R


def obras():
    secao('O4 cada coisa abre, falha por pouco, falha por muito, acerta')
    for k in COISAS:
        for margem, quer in ((5, 'acertou'), (-2, None), (-9, 'perdeu')):
            E, n, iid = prepara(k)
            r = recusa(faz_e_fecha, E, k, n, iid, margem)
            ok(r is None, f'{k} {margem}: {r}')
            if r: continue
            ok(not oficio.obras_de(E, 'eu'), f'{k} {margem}: a obra ficou aberta')
            v = estado.valida(E); ok(not v, f'{k} {margem}: valida {v[:2]}')
            m = F.miudo(E['gente']['eu']); pm = F.pm(E, iid) if iid else {}
            tem = bool(m.get(k) or pm.get('mao2') or pm.get('bainha'))
            ok(tem == (margem == 5 or margem == -2 and F.nivel(ch(n)) > 1 and k not in ('avesso', 'tambor')), f'{k} margem {margem}: saiu={tem}')
            if margem == -9 and iid: ok(E['itens']['itens'][iid]['dur'][0] < E['itens']['itens'][iid]['dur'][1], f'{k}: a peça não perdeu durabilidade')
    secao('O4b limites e chance')
    E, n, _ = prepara('flechas'); faz_e_fecha(E, 'flechas', n, None, 5); faz_e_fecha(E, 'flechas', n, None, 5)
    ok(sum(F.miudo(E['gente']['eu'])['flechas'].values()) == 12, 'não chegou a 12 flechas')
    ok('não cabem' in (recusa(F.c_faz, E, ['flechas', f'mat={n}']) or ''), 'a 13a flecha entrou')
    carga(E, {ch(mat('erva', cat=1)): 2})
    antes = json.dumps(E['gente']['eu']['carga'], sort_keys=True); t = F.c_faz(E, ['gole', f"mat={mat('erva', cat=1)}", 'conta'])
    ok('Chance:' in t and antes == json.dumps(E['gente']['eu']['carga'], sort_keys=True), 'a conta gastou ou não disse a chance')
    secao('O5 a chance dita é a que rola')
    E = mundo(5)
    c = F.conta(E, 'eu', 2, 'couro', 'vila'); luta.D = luta.Dados(11); N = 5000; a = p = 0
    for i in range(N):
        r = teste.rola(E, 'prova', 'Afinidade', c['contra'], mais=c['mais'], quem='eu', **oficio._bonus_lei(E['gente']['eu'], c))
        m = r['total'] - r['contra']; a += m >= 0; p += -5 < m < 0; E['turno']['dados'].clear()
    print(f"   dita {c['acerta']:.3f}/{c['pouco']:.3f}  saiu {a / N:.3f}/{p / N:.3f}")
    ok(abs(a / N - c['acerta']) <= .02 and abs(p / N - c['pouco']) <= .02, 'chance dita diferente da rolada')


# ---------- a luta ----------
def espada(ess=None): return itens.item('arma', 1, 'Lâmina', familia='espada')


def lutador(E, pid='eu'):
    d = estado.lutador(E, pid)
    return d


def monta(E, inimigo='lobo', n=1, ini_dist='perto'):
    B = [dict(bichos.bicho(inimigo), nome=f'o {inimigo} {i}') for i in range(n)]
    return luta.nova([lutador(E)], B, inicio=ini_dist, var=True, quieto=True)


def fotos(S): return json.dumps(S, sort_keys=True, default=str)


def na_luta():
    secao('O1 o gole entra como voz no corpo')
    fogo = mat('metal', ess='fogo') if any(m['base'] == 'metal' and m['essencia'] == 'fogo' for m in TM.MATERIAL.values()) else None
    E = mundo(); iid = peca(E, 'arma', 4, 'Brasa de Prova', familia='espada'); estado.aplica(E, 'gera', [['item', iid, 'uso', 'poe', None]], texto='p') if False else None
    for i, it in list(E['itens']['itens'].items()):
        if it.get('dono') == 'eu' and it.get('uso') == 'arma': estado.aplica(E, 'gera', [['item', i, 'uso', 'poe', None]], texto='prova')
    estado.aplica(E, 'gera', [['item', iid, 'uso', 'poe', 'arma']], texto='prova'); E['itens']['itens'][iid]['materia_de'] = fogo or mat('metal')
    ess_arma = TM.MATERIAL[E['itens']['itens'][iid]['materia_de']]['essencia']; opo = TE.OPOSTA[ess_arma]
    for gole in [(opo, 1), (opo, 2), (ess_arma, 2), ('som', 2)]:
        estado.aplica(E, 'beber', [F._poe_miudo('eu', dict(bebeu=dict(ess=gole[0], n=gole[1], dia=E['relogio']['dia'], bloco=0)))], onde='vila', texto='prova')
        S = monta(E); f = S['L'][0]; G.avisa('luta.abre', S)
        pecas = [(f['arma']['item'], S['itens'][f['arma']['item']])]
        quer = essencias.no_corpo([(k, S['itens'][k]) for k in [x for x in ([f['arma'].get('item')] + [(v or {}).get('item') for v in (f.get('partes') or {}).values()]) if x in S['itens']]], dict(gole=[gole]))
        veio = dict(f['ess'].get('veste') or []), dict(f['ess'].get('arma') or [])
        quer_ = dict(quer['usos'].get('veste', {})), dict(quer['usos'].get('arma', {}))
        print(f'   gole {gole}: arma {veio[1]} corpo {veio[0]} dormem {f["ess"]["dormem"]}')
        ok(veio == quer_ and f['ess']['dormem'] == quer['dormem'], f'gole {gole}: ficha {veio} != no_corpo {quer_}')
    secao('O2 um golpe, uma essência; a flecha toma o lugar e não escreve na arma')
    E = mundo(); w = dict(distancia=True, ess=[('gelo', 1)], item=None, golpe='ponta'); antes = copy.deepcopy(w)
    f = dict(fa_flecha=['fogo', 1]); S = dict(var=True)
    ok(F.do_golpe(S, f, w) == ('fogo', 1) and w == antes, 'flecha'); f.pop('fa_flecha'); ok(F.do_golpe(S, f, w) is None, 'o golpe seguinte não voltou ao arco')
    f = dict(fa_bainha=['sal', 2]); ok(F.do_golpe(S, f, dict(distancia=False)) == ('sal', 2) and F.do_golpe(S, f, w) is None, 'bainha')
    F._golpeou(S, f, {}, dict(distancia=False), 3, 'torso'); ok('fa_bainha' not in f, 'a bainha falou duas vezes')
    ok(F.do_golpe(dict(var=False), dict(fa_flecha=['fogo', 1]), w) is None, 'fora da etapa')
    secao('O2a a fraqueza da fera lê a essência DESTE golpe (flecha de nome e bainha), não a da arma')
    import feras
    bicho = dict(fera=dict(ess='gelo', q=None, pb=None, k='lobo'), est={}, id=None)      # o oposto do gelo é o fogo
    arco = lambda es: dict(distancia=True, ess=[(es, 1)]); lamina = lambda es: dict(distancia=False, ess=[(es, 1)], item='x')
    r = lambda f_, w_: feras._rende(dict(var=True, r=1), dict(f_), bicho, w_)
    ok(r({}, arco('fogo')) > 0 and r(dict(fa_flecha=['fogo', 1]), arco('água')) == r({}, arco('fogo')), 'flecha de fogo num arco de água rende como o arco de fogo')
    ok(r(dict(fa_flecha=['água', 1]), arco('fogo')) == r({}, arco('água')) != r({}, arco('fogo')), 'flecha de água num arco de fogo não rende como o arco de fogo')
    ok(r(dict(fa_bainha=['fogo', 1]), lamina('água')) == r({}, lamina('fogo')), 'a bainha de fogo rende como a lâmina de fogo')
    secao('O2b luta real: flecha gasta, sai do mundo na volta; bainha; verbos')
    E = mundo(); arco = peca(E, 'arma', 1, 'Arco de Prova', familia='arco')
    for i, it in list(E['itens']['itens'].items()):
        if it.get('dono') == 'eu' and it.get('uso') == 'arma': estado.aplica(E, 'gera', [['item', i, 'uso', 'poe', None]], texto='prova')
    estado.aplica(E, 'gera', [['item', arco, 'uso', 'poe', 'arma']], texto='prova')
    fl = ch(mat('madeira', cat=1)); tb = ch(mat('couro', grupo='parte', cat=1))
    estado.aplica(E, 'gera', [F._poe_miudo('eu', dict(flechas={fl: 6}, gole={'vida:1': 2}, tambor=dict(esp='lobo', cat=1, mat=tb)))], texto='prova')
    luta.D = luta.Dados(7); S = monta(E, ini_dist='longe'); f = S['L'][0]; G.avisa('luta.abre', S)
    antes = fotos(S)
    for _ in range(10): ops = G.junta('luta.opcoes', S, f)
    ok(antes == fotos(S), 'O13 olhar as opções mudou a luta')
    cores = {o['k'] for o in ops}; ok({'fa_flecha', 'fa_gole', 'fa_tambor'} <= cores, f'opções {cores}')
    nome_f = F._nome_flecha(fl); alvo = S['L'][1]['nome']
    for txt, ac0 in ((f'atirar flecha de {nome_f} em {alvo}', 'fa_flecha'), ('beber gole de vida', 'fa_gole'), ('bater o tambor', 'fa_tambor')):
        r = G.primeiro('luta.ordem', S, f, txt); ok(r is not None and S['ordens'][f['nome']]['ac'][0] == ac0, f'ordem {txt!r}: {r}')
        ok(G.algum('luta.acao', S, f, tuple(S['ordens'][f['nome']]['ac'])), f'ação {ac0}')
    ok(G.primeiro('luta.ordem', S, f, 'atirar frasco') is None and G.primeiro('luta.ordem', S, f, 'beber cura') is None, 'tomou verbo que não é dele')
    ok('fa_flecha' not in f, 'a flecha ficou acesa depois do golpe')
    ef = G.junta('luta.volta', E, S, f, 'eu', [])
    estado.aplica(E, 'mestre', [e for e in ef if e[0] in ('pessoa', 'mundo')], texto='prova: a volta')
    m = F.miudo(E['gente']['eu']); ok(m['flechas'][fl] == 5 and m['gole']['vida:1'] == 1, f'gasto: {m}')
    era = F.ressaca_vale; vestes = estado.da_etapa('vestes') is not None
    F.miudo(E['gente']['eu']).pop('ressaca', None); (E['gente']['eu'].get('marca') or {}).get('oo', {}).pop('ressaca', None)      # a volta de cima já a cobrou (com as vestes no jogo)
    try:      # a ressaca só cobra quando o gole rende (as vestes no jogo): as duas metades, e a tela diz a mesma coisa que a conta
        for ha in (False, True):
            F.ressaca_vale = lambda ha=ha: ha; ef = G.junta('luta.volta', E, S, f, 'eu', []); x = next((e[-1] for e in ef if e[0] == 'pessoa' and e[2] == 'marca.oo'), {}); t = F._gole_diz()
            ok((x.get('ressaca') == E['relogio']['dia'] + 1) == ha and ('Amanhã, a ressaca' in t) == ha and ('não deixa ressaca' in t) != ha, f'ressaca com vestes={ha}: {x} {t}')
    finally: F.ressaca_vale = era
    ok(F.ressaca_vale() == vestes, 'quem decide a ressaca não olha as vestes')
    ok(F._fixo(S, dict(fa_ressaca=True), 'coragem', None, None) == T.RESSACA, 'ressaca')
    secao('O10 tambor: lobos que saem e gente')
    saiu = tot = 0
    for i in range(120):
        luta.D = luta.Dados(100 + i); S = monta(E, n=3); f = S['L'][0]; f['fa_leva'] = dict(tambor=dict(esp='lobo', cat=1, mat=tb)); G.avisa('luta.acao', S, f, ('fa_tambor',)) if False else F._acao(S, f, ('fa_tambor',))
        tot += 3; saiu += sum(x['estado'] != 'pe' or x.get('medo') or x.get('acuado') or x.get('abalado') for x in S['L'][1:])
    print(f'   lobos abalados/fora: {saiu / tot:.0%}'); ok(.15 <= saiu / tot <= .65, f'tambor {saiu / tot:.0%}')
    luta.D = luta.Dados(1); S = luta.nova([lutador(E)], [dict(lutador(E, 'tilo'), nome='Tilo')], var=True, quieto=True); f = S['L'][0]; f['fa_leva'] = dict(tambor=dict(esp='lobo', cat=1, mat=tb))
    b = fotos(S['L'][1]); F._acao(S, f, ('fa_tambor',)); ok(fotos(S['L'][1]) == b, 'o tambor mexeu com gente')


def marcas():
    secao('O8b a marca muda alguma coisa, e a mais barata é a de fábrica')
    E = mundo(9); v = dict(n=2, nsai=2)
    r = {m: F._marca(E, 'eu', 'tilo', dict(v, marca=m), None, True) for m in T.MARCA}
    ok(not r['dele'][0] and ['pessoa', 'eu', 'fama', 'soma', 1] in r['sua'][0] and r['duas'][0] and r['duas'][0] != r['sua'][0], f'{r}')
    ok(not F._marca(E, 'eu', 'tilo', dict(v, marca='sua', nsai=1), None, True)[0], 'sem fama se saiu abaixo')
    ok(min(T.MARCA, key=T.MARCA.get) == 'dele', 'a de fábrica é a mais barata')
    for m, (ef, _t) in r.items():
        if ef: estado.aplica(E, 'mestre', ef, texto='prova: a marca')


def medidas():
    secao('O3 força medida: o mesmo lutador, com e sem (luta.duelos var=True)')
    E = mundo(9); E['gente']['eu']['nivel'] = 12; base = lutador(E)
    import estados_var as V, collections
    C = collections.Counter(); era = V.toca
    def t_(S, a, e, ess, *k, **kw): C[(a['nome'], ess)] += 1; return era(S, a, e, ess, *k, **kw)
    d = dict(base, fa_bainha=['fogo', 2], da_var=['fa_bainha']); outro = dict(copy.deepcopy(base), nome='Outro', id='bia'); V.toca = t_
    try:
        for s_ in range(40):
            luta.D = luta.Dados(s_); S = luta.nova([copy.deepcopy(d)], [copy.deepcopy(outro)], var=True, quieto=True); luta.corre(S)
    finally: V.toca = era
    n = sum(v for (q, e), v in C.items() if e == 'fogo'); print(f'   bainha em 40 lutas reais: {n} golpes com fogo (no máximo 1 por luta)'); ok(1 <= n <= 40, f'bainha: {n}')
    for nome, extra in (('nada', {}), ('bainha fogo 2', dict(fa_bainha=['fogo', 2])), ('gole vida 2', dict(fa_gole=[('vida', 2)]))):
        luta.D = luta.Dados(5); d = dict(base, **extra, da_var=list(extra))
        print(f"   {nome}: {luta.duelos(lambda: [copy.deepcopy(d)], lambda: [copy.deepcopy(outro)], 200, var=True)} (vitória %, rodadas)")
    teto(mundo(9))


PENDENTE = []


def teto(E):
    """o corpo inteiro (arco de fogo, flecha oposta, gole, bainha na segunda mão) não passa de 1,6 vez o ganho da melhor peça sozinha. Só vale com as áreas 5 e 6 (elas dão força à essência)"""
    import importlib.util as iu, pessoas
    def arqueiro(partes):
        def f():
            p = pessoas.padrao('a', 12); pessoas.veste(p, arma=('arco', 'Raro'), armadura=('couro', 'Raro'))
            w = p['equip']['arma'] if 'equip' in p else p['arma']
            if 'arco' in partes: w['materia_de'] = next(x for q in (2, 3, 1) if (x := next((n for n, m in sorted(TM.MATERIAL.items()) if m['cat'] == q and m['essencia'] == 'fogo'), None)))
            extra = dict(flecha=dict(fa_flecha=['água', 2]), gole=dict(fa_gole=[('vida', 2)]), bainha=dict(fa_bainha=['gelo', 2]))
            for k in partes: p.update(extra.get(k, {}))
            p['da_var'] = ['fa_' + k for k in partes if k != 'arco']
            return [p]
        return f
    def alvo():
        p = pessoas.padrao('b', 12); pessoas.veste(p, arma=('arco', 'Raro'), armadura=('couro', 'Raro')); return [p]
    tem = bool(iu.find_spec('armas_var') and iu.find_spec('vestes'))
    def vence(partes):
        luta.D = luta.Dados(16); return luta.duelos(arqueiro(partes), alvo, 600 if tem else 100, var=True)[0]      # sem as áreas 5 e 6 nada disto rende: só se confere que corre
    nada = vence(()); um = {k: vence((k,)) - nada for k in ('arco', 'flecha', 'gole', 'bainha')}; tudo = vence(tuple(um)) - nada
    print(f'   ganho em pontos de vitória: cada um sozinho {um}; tudo junto {tudo}')
    for x, y in (((dict(a=0, b=0), 0, True), False), ((dict(a=10, b=4), 21, True), False), ((dict(a=10, b=4), 15, True), True), ((dict(a=0, b=0), 0, False), None)): ok(_teto_cobra(*x)[0] is y, f'o juiz do teto errou em {x}')
    r, diz = _teto_cobra(um, tudo, tem)
    if r is None: PENDENTE.append(diz)
    else: ok(r, diz)


def _teto_cobra(um, tudo, tem):
    """o teto de 1,6: None = falta a área 5 ou a 6 e não há o que medir; com as duas, ou a conta corre e cabe, ou a prova FALHA (conta que dá zero não é medida)"""
    m = max(um.values())
    if not tem: return None, 'teto de 1,6 do corpo inteiro (arco e flecha opostos): falta a área 5 ou a 6; com as duas no jogo, esta linha vira falha se a conta não correr'
    if m <= 0: return False, f'as áreas 5 e 6 estão no jogo e a medida do corpo inteiro não correu: nenhuma peça sozinha rende nada ({um})'
    return tudo <= 1.6 * m + 4, f'o corpo inteiro rende {tudo} contra {m} da melhor peça (teto 1,6; 4 de folga do dado)'


def limpa_igual():
    secao('O12 marco sem nada desta parte: luta byte a byte igual à luta sem os ganchos dela')
    E = mundo(4)
    def corre():
        luta.D = luta.Dados(77); S = monta(E, n=2)
        for _ in range(30):
            if S['fim']: break
            luta.corre(S)
        return fotos(S)
    a = corre(); tirados = {}
    for pt, L in list(G._REG.items()):
        if any(x[1].__module__ == 'forja_outros' for x in L): tirados[pt] = L; G._REG[pt] = [x for x in L if x[1].__module__ != 'forja_outros']
    b = corre(); G._REG.update(tirados); ok(bool(tirados), 'não achou os ganchos da parte')
    ok(a == b, 'a luta mudou só por a parte existir')


# ---------- mandar fazer, o mundo, a trégua ----------
def mandar():
    secao('O7 a peça com outro; O8 manias e sem_volta')
    E = mundo(); iid = peca(E, 'arma', 1, 'Lâmina de Prova', familia='espada'); n = mat('couro', cat=1); carga(E, {ch(n): 3, f'metal:{min(2, F._cat(ch(n)))}': 3, f'couro:{min(2, F._cat(ch(n)))}': 3})
    man = F.mania(E, 'tilo'); a = ['tilo', 'bainha', iid, f'mat={n}'] + (['olho=fica'] if man == 'mede' else [])
    prata0 = sum(p.get('moedas', 0) for p in E['gente'].values()); t = F.c_manda(E, a + ['conta']); ok('Chance:' in t and not F.pedidos(E), 'conta abriu pedido')
    t2 = F.c_manda(E, a); ok(t2 == t and '`sim`' in t and not F.pedidos(E) and 'com' not in F.pm(E, iid), 'sem o sim, o trato se fechou')
    ok(('Risco: 1 em ' in t) != ('olho=fica' in a), f'o trato não diz o risco de não voltar: {t}')
    r = recusa(F.c_manda, E, a + ['sim']); ok(r is None, f'manda: {r}')
    ok(F.pm(E, iid).get('com') == 'tilo' and not E['itens']['itens'][iid].get('uso'), 'a peça não ficou com o artesão')
    ok(FA.pode_vestir(E, 'eu', iid), 'deixou vestir a peça que está com outro')
    ok('um de cada vez' in (recusa(F.c_manda, E, ['bia', 'flechas', f'mat={n}']) or ''), 'dois pedidos')
    E2 = copy.deepcopy(E); estado.aplica(E2, 'gera', [['item', iid, 'dono', 'poe', 'bia']], texto='o ladrão'); L = F.vira(E2); ok(len(L) == 1 and 'Lâmina de Prova' in L[0] and 'já não é sua' in L[0], f'a peça roubada, calada: {L}')
    ok(F.pm(E2, iid).get('com') is None and F.pedidos(E2, vivos=False)[0][1]['fim'] == 'roubado', 'ladrão')
    E3 = copy.deepcopy(E); E3['gente']['tilo']['estado'] = 'morto'; F.vira(E3); ok(F.pedidos(E3)[0][1]['fim'] == 'morreu', 'artesão morto')
    morto(E, iid, n); mudou(E, iid, n)
    E4 = E
    nk, v = F.pedidos(E4)[0]; E4['relogio']['dia'] = v['pronto']; F.vira(E4); v = F.pedidos(E4)[0][1]; ok(v['fim'] in ('pronto', 'sem_volta'), f'virada: {v["fim"]}')
    r = recusa(F.c_manda, E4, ['tilo', 'busca']); ok(r is None, f'busca: {r}')
    ok(F.pm(E4, iid).get('com') is None and not F.pedidos(E4), 'o pedido não fechou')
    ok(sum(p.get('moedas', 0) for p in E4['gente'].values()) == prata0, 'a prata do mundo mudou')
    ok(not estado.valida(E4), f'valida {estado.valida(E4)[:2]}')
    cont = {}
    for i in range(3000): k = F.mania(E, f'p{i}'); cont[k] = cont.get(k, 0) + 1
    ok(all(.06 <= c / 3000 <= .14 for c in cont.values()) and len(cont) == 10, f'manias {cont}')
    x = sum(estado.sorte_fixa(E, f'forja_alta|volta|{i}').random() < T.SEM_VOLTA[0] for i in range(6000)) / 6000; print(f'   sem_volta {x:.1%}'); ok(.03 <= x <= .07, 'sem_volta')
    secao('o caderno guarda a mania; gente armada')
    ok(any(k == 'mao/tilo' for k in E4['gente']['eu']['marca'].get('caderno') or {}), 'sem a página da mão')
    E5 = mundo(); E5['gente']['bia']['nivel'] = 40; c = dict.fromkeys(('fa_leva', 'fa_bainha', 'fa_gole'), 0); base_ = E5['gente']['bia']
    for i in range(1200):
        E5['gente'][f'g{i}'] = base_; F_ = {}; F._armado(E5, f'g{i}', F_)
        for k in F_: c[k] += 1
    print(f'   gente de nível 40, em 1200: {c}'); ok(60 <= c['fa_leva'] <= 150 and 40 <= c['fa_bainha'] <= 120 and 30 <= c['fa_gole'] <= 100, f'armados {c}')
    secao('O7b sem volta: some aos 28 dias, com paradeiro')
    E = mundo(); n = mat('madeira', cat=1); carga(E, {ch(n): 3, f'madeira:{min(2, F._cat(ch(n)))}': 3, f'metal:{min(2, F._cat(ch(n)))}': 3})
    F.c_manda(E, ['tilo', 'flechas', f'mat={n}', 'sim'] + (['olho=fica'] if F.mania(E, 'tilo') == 'mede' else []))
    nk, v = F.pedidos(E)[0]; estado.aplica(E, 'gera', [F.poe(nk, dict(v, sem_volta=True))], texto='prova'); E['relogio']['dia'] = v['pronto']; F.vira(E)
    v = F.pedidos(E)[0][1]; ok(v['fim'] == 'sem_volta' and v['motivo'] in T.VOLTA, 'sem_volta')
    for mo in T.VOLTA:      # a linha diz o que buscar custa, até quando e o que vem depois; e buscar cobra o que ela disse
        E2 = copy.deepcopy(E); nk2, v2 = F.pedidos(E2)[0]; estado.aplica(E2, 'gera', [F.poe(nk2, dict(v2, motivo=mo))], texto='prova'); E2['gente']['eu']['moedas'] += 500; v2 = F.pedidos(E2)[0][1]
        L = ' '.join(F.linhas_voce(E2)); blo, paga = F._custa_buscar(v2); t0 = E2['relogio']['dia'] * 6 + E2['relogio']['bloco']; pr = E2['gente']['eu']['moedas']
        ok(f'Dia {v2["ate"]}' in L and 'busca' in L and 'Depois disso fica com outro' in L and (not blo or estado.tantos(blo, 'bloco') in L) and (not paga or str(paga) in L), f'a que não voltou ({mo}): {L}')
        r = recusa(F.c_manda, E2, ['tilo', 'busca']); ok(r is None and E2['relogio']['dia'] * 6 + E2['relogio']['bloco'] - t0 == blo and pr - E2['gente']['eu']['moedas'] == paga, f'buscar ({mo}) cobrou outra coisa: {r}, {blo}, {pr - E2["gente"]["eu"]["moedas"]} e {paga}')
    E['relogio']['dia'] = v['ate']; L = F.vira(E); v = F.pedidos(E, vivos=False)[0][1]; ok(v['fim'] == 'levado' and v['novo'] in E['gente'], 'não apareceu na mão de ninguém')
    ok(len(L) == 1 and E['gente'][v['novo']]['nome'] in L[0] and 'agora é de' in L[0], f'a mudança de dono, calada: {L}')


def morto(E0, iid, n):
    """o artesão que morre com o pedido na mão, pelo comando que a tela manda digitar"""
    def cai(E): estado.aplica(E, 'gera', [['pessoa', 'tilo', 'estado', 'poe', 'morto']], texto='prova: a morte'); F.vira(E)
    for nome in ('tilo', 'Tilo'):
        for virou in (True, False):
            E = copy.deepcopy(E0); base = dict(E['gente']['eu']['carga']); v = F.pedidos(E)[0][1]; cai(E) if virou else estado.aplica(E, 'gera', [['pessoa', 'tilo', 'estado', 'poe', 'morto']], texto='prova')
            t0 = E['relogio']['dia'] * 6 + E['relogio']['bloco']; r = recusa(F.c_manda, E, [nome, 'busca']); c = E['gente']['eu']['carga']
            ok(r is None and F.pm(E, iid).get('com') is None and not F.pedidos(E) and FA.pode_vestir(E, 'eu', iid) is None and all(c.get(b, 0) == base.get(b, 0) + q for b, q in v['materia'].items()) and E['relogio']['dia'] * 6 + E['relogio']['bloco'] - t0 == 1 and not estado.valida(E), f'busca do morto ({nome}, {virou}): {r}')
            r = recusa(F.c_manda, E, ['bia', 'bainha', iid, f'mat={n}', 'conta']); ok(r is None, f'depois do morto não se encomenda mais: {r}')
    E = copy.deepcopy(E0); cai(E); E['lugares']['longe'] = dict(E['lugares']['vila'], nome='Longe', em='em Longe'); E['gente']['eu']['lugar'] = 'longe'; r = recusa(F.c_manda, E, ['tilo', 'busca']); ok(r and 'Vila' in r and F.pm(E, iid).get('com') == 'tilo', f'buscou de longe: {r}')
    ok(any('manda tilo busca' in x and 'até o Dia' in x for x in F.linhas_voce(E)), f'a tela não diz o prazo: {F.linhas_voce(E)}')
    E['relogio']['dia'] += T.MORTO_DIAS - 1; ok(not F.vira(E) and F.pedidos(E), 'acabou antes do prazo'); E['relogio']['dia'] += 1; L = F.vira(E)
    ok(len(L) == 1 and str(T.MORTO_DIAS) in L[0] and not F.pedidos(E) and F.pm(E, iid).get('com') is None and FA.pode_vestir(E, 'eu', iid) is None and not F.vira(E) and not estado.valida(E), f'o fim do pedido do morto: {L}')
    E = copy.deepcopy(E0); nk, v = F.pedidos(E)[0]; estado.aplica(E, 'gera', [F.poe(nk, dict(v, fim='pronto', res='saiu', nsai=1))], texto='prova'); cai(E); r = recusa(F.c_manda, E, ['tilo', 'busca']); ok(r is None and F.pm(E, iid).get('bainha') and not F.pedidos(E), f'o que o morto deixou pronto: {r}')


def mudou(E0, iid, n):
    """o artesão VIVO que muda de vila com o pedido: o trabalho fica onde se combinou, a tela diz onde, e desistir tem saída"""
    prata = lambda E: sum(p.get('moedas', 0) for p in E['gente'].values())
    def muda(fim=None, eu='vila'):
        E = copy.deepcopy(E0); E['lugares']['longe'] = dict(E['lugares']['vila'], nome='Longe', em='em Longe'); nk, v = F.pedidos(E)[0]
        if fim: estado.aplica(E, 'gera', [F.poe(nk, dict(v, fim=fim, res='saiu', nsai=1, **(dict(motivo='adoeceu', ate=E['relogio']['dia'] + 28) if fim == 'sem_volta' else {})))], texto='prova')
        E['gente']['tilo']['lugar'] = 'longe'; E['gente']['eu']['lugar'] = eu; return E
    for eu in ('longe', 'vila'):
        E = muda('pronto', eu); p0 = prata(E); tela = F.linhas_mesa(E); r = recusa(F.c_manda, E, ['tilo', 'busca'])
        ok(any('na Vila' in x or 'em Vila' in x or 'Vila' in x for x in tela), f'a tela não diz onde se busca: {tela}')
        if eu == 'longe': ok(r and 'Vila' in r and 'é lá que se busca' in r and F.pm(E, iid).get('com') == 'tilo', f'longe do lugar do trato: {r}')
        else: ok(r is None and F.pm(E, iid).get('bainha') and not F.pedidos(E) and prata(E) == p0 and not estado.valida(E) and FA.pode_vestir(E, 'eu', iid) is None, f'o artesão mudou, e a peça pronta não se busca: {r}')
    r = recusa(F.c_manda, muda(), ['tilo', 'busca']); ok(r and 'ainda não está pronto' in r, f'mudou antes de acabar: {r}')
    for fim, eu, vai in ((None, 'vila', True), ('pronto', 'vila', True), (None, 'longe', False), ('sem_volta', 'vila', False)):
        E = muda(fim, eu); v = F.pedidos(E)[0][1]; c0 = dict(E['gente']['eu']['carga']); p0 = prata(E), E['gente']['eu']['moedas']; r0 = recusa(F.c_manda, E, ['tilo', 'desiste']); intacto = bool(F.pedidos(E)) and F.pm(E, iid).get('com') == 'tilo'; r = recusa(F.c_manda, E, ['Tilo', 'desiste', 'sim']); c = E['gente']['eu']['carga']
        ok(intacto and (r is None) == vai and (r0 is None) == vai and (prata(E), E['gente']['eu']['moedas']) == p0 and not estado.valida(E), f'desistir ({fim}, {eu}): {r0} / {r}')
        if vai: ok(not F.pedidos(E) and F.pm(E, iid).get('com') is None and all(c.get(b, 0) - c0.get(b, 0) == (q if fim is None else 0) for b, q in v['materia'].items()) and recusa(F.c_manda, E, ['bia', 'bainha', iid, f'mat={n}', 'conta']) is None, f'depois de desistir ({fim}) não se encomenda de novo')


def panelas():
    secao('O11b a panela pergunta a quem come, e a luta abre sem quem comeu')
    n = next(x for x, m in sorted(TM.MATERIAL.items()) if m['essencia'] in T.TREGUA_ESS); fatos = lambda sobre, p: [dict(dia=1, de=sobre, o_que='história velha', peso=x) for x in ([p] if abs(p) <= 5 else [p + 5, -5]) if x]
    for quem, sobre, p, senta in (('tilo', 'eu', -9, False), ('tilo', 'eu', T.TREGUA_RAIVA, False), ('tilo', 'eu', T.TREGUA_RAIVA + 1, True), ('tilo', 'bia', -9, False), ('bia', 'tilo', 5, True)):
        E = mundo(); carga(E, {ch(n): 2, 'comida': 8, 'lenha': 2}); E['gente'][quem]['memoria'] = fatos(sobre, p); era = json.dumps(E['gente']['eu'], sort_keys=True); a = ['tregua', 'tilo', 'bia', f'mat={n}']
        conta = F.c_faz(E, a + ['conta']); ok(F.c_faz(E, a) == conta and ('`sim`' in conta) == senta and json.dumps(E['gente']['eu'], sort_keys=True) == era and not F._registros(E, 'tregua/'), 'sem o sim, a panela se fez'); r = recusa(F.c_faz, E, a + ['sim']); ok((r is None) == senta and ('Não come' in conta) != senta, f'{quem} de {sobre} a {p}: {r}')
        if not senta: ok(quem.capitalize() in r and json.dumps(E['gente']['eu'], sort_keys=True) == era and not F._registros(E, 'tregua/'), f'a recusa gastou ou não disse quem: {r}')
    E = mundo(); carga(E, {ch(n): 2, 'comida': 8, 'lenha': 2}); E['gente']['caio'] = dict(copy.deepcopy(E['gente']['bia']), nome='Caio'); F.c_faz(E, ['tregua', 'tilo', f'mat={n}', 'sim'])
    d = tempfile.mkdtemp(dir=_TMP); arq = os.path.join(d, 'c.json')
    def abre(C): json.dump(C, open(arq, 'w')); return ato.luta_nova(E, arq, os.path.join(d, 'l.json'))
    r = recusa(abre, dict(A=[dict(id='eu')], B=[dict(id='tilo')])); ok(r and 'mesma panela' in r and not [l for l in E['turno'].get('lutas') or [] if not l['fim']], f'só quem comeu: {r}')
    luta.D = luta.Dados(4); t = abre(dict(A=[dict(id='eu')], B=[dict(id='tilo'), dict(id='bia'), dict(id='caio')])); S = json.load(open(os.path.join(_TMP, E['turno']['lutas'][-1]['arq']))); nomes = sorted(f['nome'] for f in S['L'])
    ok(nomes == sorted(['Bia', 'Caio', E['gente']['eu']['nome']]) and 'De fora desta luta' in t and 'Tilo' in t.split('\n')[0], f'o bando abre sem quem comeu: {nomes} {t[:120]}')


def mundo_anda():
    secao('O11 trégua e O9 borra')
    E = mundo(); n = next(x for x, m in sorted(TM.MATERIAL.items()) if m['essencia'] in T.TREGUA_ESS)
    carga(E, {ch(n): 2, 'comida': 8, 'lenha': 2})
    r = recusa(F.c_faz, E, ['tregua', 'tilo', f'mat={n}', 'sim']); ok(r is None, f'panela: {r}')
    C = dict(A=[dict(id='eu')], B=[dict(id='tilo')]); ok(F.tregua_nega(E, C), 'a trégua não barrou')
    ok(F.tregua_nega(E, dict(A=[dict(id='eu')], B=[dict(id='bia')])) is None, 'barrou quem não comeu')
    pv = E['gente']['eu']['pv']; F.c_quebra(E, []); ok(F.tregua_nega(E, C) is None and E['gente']['eu']['pv'] < pv, 'quebra')
    ok(not estado.valida(E), 'valida trégua')
    E = mundo(); estado.aplica(E, 'gera', [F._poe_miudo('eu', dict(borra={'vida': 3}))], texto='prova'); pv = E['gente']['eu']['pv']; aviso = ' '.join(F.linhas_voce(E)); L = F.vira(E); ok(f'{100 * T.ESTOURO:.0f}%' in aviso and any('estoura' in x and 'de PV' in x for x in L), f'o jarro que estoura: o aviso antes e o recado depois: {aviso} {L}')
    ok(E['gente']['eu']['pv'] < pv and E['gente']['eu']['pv'] >= 1 and not F.miudo(E['gente']['eu']).get('borra'), 'o jarro não estourou')
    estado.aplica(E, 'gera', [F._poe_miudo('eu', dict(borra={'vida': 1}))], texto='prova'); F.c_abre(E, ['rio']); E['relogio']['dia'] += 14; F.vira(E)
    ok(all(v.get('fim') for _k, v in F._registros(E, 'borra/')), 'a borra do rio não chegou')
    ok(not estado.valida(E), 'valida borra')


def varre():
    secao('O14 varredura: comandos certos e tortos, gravando e relendo, com o relógio andando')
    r = random.Random(2026); E = mundo(8); luta.D = luta.Dados(3)
    ms = [mat('madeira', cat=1), mat('erva', cat=1), mat('couro', cat=1), mat('couro', grupo='parte', cat=1), next(x for x, m in sorted(TM.MATERIAL.items()) if m['essencia'] in T.TREGUA_ESS), 'coisa-que-não-há']
    iid = peca(E, 'arma', 1, 'Lâmina de Prova', familia='espada')
    bens = {ch(m): 40 for m in ms[:-1]}; bens.update({f'{b}:{c}': 80 for b in ('couro', 'madeira', 'metal', 'erva') for c in (0, 1, 2)}); bens.update(comida=200, lenha=60)
    carga(E, bens)
    n = dict(feito=0, recusado=0, erro=0, dias=E['relogio']['dia']); porques = {}; porcmd = {}
    for i in range(320):
        if i % 45 == 44:      # um dos dois artesãos morre (às vezes com o pedido na mão), e outro de mesmo nome toma o lugar mais tarde
            x = r.choice(['tilo', 'bia']); vivo = E['gente'][x]['estado'] == 'vivo'; estado.aplica(E, 'gera', [['pessoa', x, 'estado', 'poe', 'morto' if vivo else 'vivo']], texto='prova')
        if i % 25 == 12: E['lugares'].setdefault('longe', dict(E['lugares']['vila'], nome='Longe', em='em Longe', estoque={})); E['gente'][r.choice(['tilo', 'bia'])]['lugar'] = r.choice(['longe', 'vila'])      # o artesão muda de vila
        if i % 60 == 30: E['gente'][r.choice(['tilo', 'bia'])]['memoria'] = [dict(dia=1, de='eu', o_que='briga', peso=-4)] * r.choice([0, 2])
        cmd = r.choice(['c_faz'] * 6 + ['c_manda'] * 3 + ['c_da', 'c_quebra', 'c_abre', 'segue'])
        m = r.choice(ms); m = {'flechas': ms[0], 'gole': ms[1], 'bainha': ms[2], 'tambor': ms[3], 'tregua': ms[4]}.get(k0, m) if (k0 := r.choice(list(T.OUTROS))) and r.random() < .8 else m; k = k0 if r.random() < .9 else 'nada'; q = r.choice(['tilo', 'bia'] * 4 + ['ninguém'])
        a = dict(c_faz=[k] + r.choice([[], [iid], [q]]) + r.choice([[f'mat={m}']] * 7 + [[]]) + r.choice([[], ['conta'], ['sim'], ['sim']]),
                 c_manda=[q] + r.choice([['busca'], ['busca'], ['desiste'], ['desiste', 'sim'], ['flechas', f'mat={ms[0]}'], ['gole', f'mat={ms[1]}'], [k, f'mat={m}'], [k, iid, f'mat={m}'], [k]]) + r.choice([[], ['prazo=já'], ['olho=fica'], ['marca=x']]) + r.choice([[], ['sim'], ['sim'], ['sim']]),
                 c_da=r.choice([['flechas', q], ['gole', q], ['tambor', q], []]), c_quebra=[], c_abre=r.choice([['rio'], ['enterrar'], ['gole', 'de', 'vida'], ['gole', 'de', 'sombra'], []]), segue=[])[cmd]
        try:
            if cmd == 'segue':
                for oid in list(oficio.obras_de(E, 'eu')):
                    with contextlib.redirect_stdout(io.StringIO()): oficio.continua(E, 'eu', oid)
                    if oid in oficio.obras_de(E, 'eu') and r.random() < .2: oficio.larga(E, 'eu', oid)
                ato.passa(E, 'eu', 8, 'esperar', para=False)
                if r.random() < .6: E['relogio']['dia'] += r.randint(1, 30)
                F.vira(E); FA.virada(E)
                p = E['gente']['eu']
                p['corpo'].update(fome=0, sono=0, cansaco=0); p['pv'] = max(p['pv'], 20); p['moedas'] = max(p['moedas'], 500)
            else:
                t = getattr(F, cmd)(E, a); ok(isinstance(t, str) and 'mat=' not in t.split('\n')[0], f'{cmd} {a}: {t!r}'[:200])
                G.junta('peca.mostra', E, E['itens']['itens'][iid], 'eu'); F.linhas_voce(E); F.linhas_mesa(E); F.linhas_mestre(E)
            n['feito'] += 1; porcmd[cmd] = porcmd.get(cmd, 0) + 1
        except SystemExit as x:
            n['recusado'] += 1; porques[str(x.code)[:60]] = porques.get(str(x.code)[:60], 0) + 1
            if 'campo' in str(x.code) or 'não entrou' in str(x.code) or 'use [' in str(x.code): ok(False, f'{cmd} {a}: {x.code}')
        except Exception as x:
            n['erro'] += 1; ok(False, f'{cmd} {a}: {type(x).__name__}: {x}')
        if i % 40 == 39:
            with contextlib.redirect_stdout(io.StringIO()): estado.grava(E)
            E = estado.carrega(); G.carrega()
    v = estado.valida(E); n['dias'] = E['relogio']['dia'] - n['dias']
    print(f"   {n}; obras abertas {len(oficio.obras_de(E, 'eu'))}; pedidos {len(F.pedidos(E, vivos=False))}")
    print('     feitos por comando:', porcmd)
    for a_, b_ in sorted(porques.items(), key=lambda z: -z[1])[:12]: print('     ', b_, a_)
    ok(not v, f'valida {v[:3]}'); ok(n['dias'] > 119, 'o relógio não passou dos prazos'); ok(n['erro'] == 0, 'exceção')


if __name__ == '__main__':
    for f in (obras, na_luta, marcas, medidas, limpa_igual, mandar, panelas, mundo_anda, varre):
        try: f()
        except (Exception, SystemExit) as x:
            import traceback; traceback.print_exc(); ok(False, f'{f.__name__}: {x}')
    for p in PENDENTE: print('PENDENTE (não medido):', p)
    print(f"\n{'TUDO PASSOU' + (' (com PENDENTE acima)' if PENDENTE else '') if not FALHAS else f'{len(FALHAS)} FALHAS'} em {time.time() - T0:.0f}s")
    sys.exit(1 if FALHAS else 0)
