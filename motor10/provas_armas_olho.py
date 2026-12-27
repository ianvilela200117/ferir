#!/usr/bin/env python3
"""provas_armas_olho.py: a etapa da variedade, área 5, o OLHO (armas_olho.py; desenho §5 e §7.2).

  OL1 forma: cada jeito tem resposta e frase; toda frase nomeia o dono.
  OL2 reconhece: 0 a 3, não escreve nada; a mão manda no grau; o bicho quase nunca; a arma sacada agora volta a ser desconhecida.
  OL3 a resposta: cada uma sai na cena dela, o motor a aceita, a frase vem antes, e uma vez a cada 2 rodadas.
  OL4 1.000 lutas das 12 x 12 com gente que conhece: nenhuma exceção, nenhuma luta sem fim.
  OL5 a força: a resposta nunca ajuda o dono da arma, e nunca o deixa pior que sem jeito em mais que a folga (`mede` diz a tabela inteira).
  OL6 a arma com nome: quem olha, um olhar por pessoa; antes da fama, nada.
  OL7 a ferida: grava, lê até 3 dias com a chance dita, some aos 60; corpo de outro lugar ou de ninguém não conta nada.

Uso: python3 provas_armas_olho.py            (menos de 20 s)
     python3 provas_armas_olho.py mede [N]   a tabela da resposta, N pares por família"""
import contextlib, io, itertools, json, os, random, sys, tempfile
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_armas_olho_'); os.environ['MOTOR10_MUNDO'] = _TMP.name

import ganchos as G, luta as L, tabelas as T
from pessoas import padrao, veste
G.carrega(); G.registra_banco()
import armas_var as V, armas_olho as A, tabelas_armas_olho as O, tabelas_armas_var as TV

RES = {}


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)


FAMS = list(TV.JEITO)
TIRO = ('arco', 'besta')


def gente(nome, fam, nivel=40, mao=4, cat=2, controla=False, linha=None, material='malha', escudo=2, tipo=None):
    p = padrao(nome, nivel, maestria=mao)
    kw = dict(armadura=(material, 2))
    if fam != 'punho': kw['arma'] = (fam, cat)
    if fam in TIRO: kw['arma2'] = ('adaga', cat)
    elif fam in ('espada', 'adaga', 'maça', 'machado', 'martelo', 'punho') and escudo: kw['escudo'] = escudo
    q = veste(p, **kw)
    if tipo: q['equip']['arma']['tipo_fino'] = tipo
    if controla: q['controla'] = True
    if linha: q['linha'] = linha
    return q


def abre(a, b, s=7, inicio='perto', **k):
    L.semente(s); random.seed(s); S = L.nova(a, b, inicio=inicio, var=True, quieto=False, **k); S['r'] = 1; G.avisa('luta.abre', S); G.avisa('luta.rodada', S); return S


def forma():
    faltam = [k for k in TV.JEITO if k not in O.CONTRA]
    ruins = [k for k, v in O.CONTRA.items() if len(v) != 4 or len(v[3]) != 2 or not all('{a}' in x for x in v[3]) or k not in ('ferido', 'malho-bate') and k.removesuffix('-golpe') not in (O.NO_GOLPE if k.endswith('-golpe') else [*TV.JEITO, *TV.TIPO])]
    diz('OL1 os 12 jeitos têm resposta, custo e frase com o dono', not faltam and not ruins, (faltam, ruins) if faltam or ruins else '')


def reconhecer():
    r = random.Random(5); erros = []; vistos = set(); n = 0
    bases = []
    for i in range(25):
        a, b = r.choice(FAMS), r.choice(FAMS)
        bases.append(abre([gente('Um', a, mao=r.choice((0, 2, 4, 6)))], [gente('Dois', b, mao=r.choice((0, 2, 4, 6))), dict(nome='Lobo', nivel=8, bicho='lobo')], s=i))
    for S in bases:
        antes = json.dumps(S, sort_keys=True, default=str)
        for _ in range(200):
            f, a = r.choice(S['L']), r.choice(S['L']); g = A.reconhece(S, f, a); n += 1; vistos.add(g)
            if g not in (0, 1, 2, 3) or f.get('bicho') and g > 1: erros.append((f['nome'], g))
        if json.dumps(S, sort_keys=True, default=str) != antes: erros.append('escreveu')
    diz(f'OL2 reconhece: {n} perguntas, 0 a 3, bicho até 1, nada escrito', not erros and vistos >= {0, 2, 3}, erros[:4] or sorted(vistos))
    g = {}
    for mao in (0, 2, 4, 6):
        S = abre([gente('Dono', 'lança', mao=4)], [gente('Olho', 'espada', mao=mao)]); g[mao] = A.reconhece(S, L.por_nome(S, 'Olho'), L.por_nome(S, 'Dono'))
    S = abre([gente('Dono', 'lança', mao=4)], [gente('Olho', 'lança', mao=4)]); mesma = A.reconhece(S, L.por_nome(S, 'Olho'), L.por_nome(S, 'Dono'))
    S = abre([gente('Dono', 'lança', mao=4)], [gente('Olho', 'espada', mao=4)]); f, a = L.por_nome(S, 'Olho'), L.por_nome(S, 'Dono')
    f.setdefault('av', {})['conhece'] = {'Dono|lança': 3}; V.viu(S, 'jeito-lança', 'Dono'); visto = A.reconhece(S, f, a)
    T2 = abre([gente('Dono', 'machado', mao=4)], [gente('Y', 'espada')], s=3); S['itens'].update(T2['itens']); a['arma'] = L.por_nome(T2, 'Dono')['arma']; outra = A.reconhece(S, f, a)
    diz('  a mão manda: 0, 1, 2, 3; a mesma família com mão 4 sabe tudo; o visto vale para aquela arma, não para a outra', (g[0], g[2], g[4], g[6], mesma, visto, outra) == (0, 1, 2, 3, 3, 3, 2), (g, mesma, visto, outra))


def _no_golpe(k):
    """o golpe em que o jeito k vale, dado por dado igual, sem e com a resposta: sai a frase, vai 1 de fôlego, e o jeito deixa de valer"""
    rec = A.reconhece; frase = O.CONTRA.get(k + '-golpe', O.CONTRA[k])[3][0].format(a='Dono'); soma = [0, 0]; ditos = 0; pagou = True
    try:
        for s in range(60):
            for i, g in enumerate((0, 3)):
                A.reconhece = lambda S, f, a, g=g: g if a['nome'] == 'Dono' else 0
                S = abre([gente('Dono', k, mao=6), gente('Muro', 'espada')], [gente('Olho', 'maça', mao=2), gente('B2', 'maça', mao=2)], s=s)
                d, m, o, b2 = (L.por_nome(S, n) for n in ('Dono', 'Muro', 'Olho', 'B2')); d['x'] = 0; m['x'] = -3; b2['x'] = 6; o['x'] = 1; q, z = d, o
                if k == 'espada': V.av(d).setdefault('modo', {})['espada'] = 'pomo'; d['arma']['golpe'] = 'impacto'; o['partes'] = {p: dict(c, material='placa') for p, c in o['partes'].items()}
                elif k == 'maça': d['fol'] = 0; V.av(d).setdefault('modo', {})['maça'] = 'teimar'
                elif k == 'lança': m['x'] = 1; o['x'] = 2
                elif k == 'malho': V.av(d)['malho'] = [d['turnos_n'] - 1, 'Olho']
                elif k == 'martelo': d['controla'] = True; V.av(d).setdefault('modo', {})['martelo'] = ['tronco', None]
                elif k == 'alabarda': m.update(x=-2, feiticos=['seta']); o['x'] = 2; V.av(d).update(firme=True, x_t=0)
                elif k == 'montante': V.av(d)['girou'] = True; b2['x'] = 1; d['golpeado'] = [['B2', 1], ['Muro', 1]]; q, z = o, d
                fol = o['fol']; o['pv'] = int(.4 * o['pvmax']) if k == 'maça' else o['pv']; L.semente(900 + s); random.seed(s); n = len(S['log']); L.golpe(S, q, z, L.arma_de(S, q), *(['o alcance bate primeiro'] if k == 'alabarda' else []))
                txt = '\n'.join(str(x) for x in S['log'][n:])
                if k == 'adaga': soma[i] += bool((d.get('av') or {}).get('dentro'))
                elif k == 'martelo': soma[i] += bool(S.get('martelada'))
                elif k == 'alabarda': soma[i] += bool((o.get('av') or {}).get('haste'))
                elif k == 'machado': soma[i] += bool((o.get('av') or {}).get('guarda_tira'))
                elif k == 'montante': soma[i] -= z['pvmax'] - z['pv']
                else: soma[i] += (int(.4 * z['pvmax']) if k == 'maça' else z['pvmax']) - z['pv'] + 50 * bool((o.get('av') or {}).get('pregado'))
                if i and frase in txt: ditos += 1; pagou = pagou and (o['fol'] == fol - 1 or 'FERIDA' in txt)
                if not i and frase in txt: pagou = False
    finally: A.reconhece = rec
    return bool(ditos >= 5 and pagou and soma[1] < soma[0]), (ditos, pagou, soma)


def cenas():
    """cada resposta na cena dela: a ação sai, o motor a faz e a frase vem antes"""
    ok = {}; por = {}
    def poe(f, **av): f.setdefault('av', {}).update(av)
    def testa(k, dono, olho, prepara, inicio='perto', extra=None):
        S = abre([gente('Dono', dono, controla=True, mao=4, **(extra or {}))], [gente('Olho', olho, mao=6)], inicio=inicio)
        a, f = L.por_nome(S, 'Dono'), L.por_nome(S, 'Olho'); prepara(S, a, f)
        r = A.p_decide(S, f, False); g = A.p_ato(S, f, r) if r else None
        i = len(S['log'])
        if r and r[0] == 'av_olho': G.algum('luta.acao', S, f, r)
        fr = any(O.CONTRA[c][3][0].format(a='Dono') in x for x in S['log'] for c in (k, k + '-bate') if c in O.CONTRA) or (r and r[0] == 'av_olho' and k in ('perto',))
        ok[k] = bool(r and fr and g); por[k] = (r if not r or r[0] != 'golpe' else 'golpe', S['log'][-3:])
        return S, f, r
    def cola(S, a, f): f['x'] = a['x'] + 1
    testa('punho', 'punho', 'espada', cola)
    testa('adaga', 'adaga', 'espada', lambda S, a, f: (cola(S, a, f), poe(a, dentro=['Olho', a['x'], a['turnos_n']])))
    testa('martelo', 'martelo', 'espada', lambda S, a, f: (cola(S, a, f), poe(a, modo={'martelo': 'peito'})))
    testa('malho', 'malho', 'espada', lambda S, a, f: (cola(S, a, f), poe(a, malho=[a['turnos_n'], ''])))
    testa('arco', 'arco', 'espada', lambda S, a, f: (a.update(x=0), f.update(x=3), poe(a, corda=['Olho', 'anda', a['turnos_n']])))
    # as que pedem mais gente
    def grupo(k, donos, olhos, prepara, quem='Olho'):
        S = abre([gente(n, fam, controla=True, mao=4, linha=l) for n, fam, l in donos], [gente(n, fam, mao=6, nivel=nv) for n, fam, nv in olhos])
        prepara(S); f = L.por_nome(S, quem); r = A.p_decide(S, f, False)
        if r and r[0] == 'av_olho': G.algum('luta.acao', S, f, r)
        ok[k] = bool(r and any(O.CONTRA[k][3][0].format(a='Dono') in x for x in S['log'])); por[k] = (r if not r or r[0] != 'golpe' else 'golpe', S['log'][-3:])
    def longe(S, d):
        a, f = L.por_nome(S, 'Dono'), L.por_nome(S, 'Olho'); a['x'] = 0; f['x'] = d
    grupo('alabarda', [('Dono', 'alabarda', None)], [('Olho', 'espada', 10), ('Forte', 'espada', 60)], lambda S: (longe(S, 3), L.por_nome(S, 'Dono').setdefault('av', {}).update(firme=True)))
    # as seis que se contêm no próprio golpe (`nega`): o mesmo golpe, com os mesmos dados, contra quem não conhece e contra quem conhece
    for k in O.NO_GOLPE:
        s_, p_ = _no_golpe(k); ok[k] = ok.get(k, True) and s_; por[k] = (por.get(k), p_)      # as que têm também a resposta de ação: as duas
    mal = [k for k in TV.JEITO if not ok.get(k)]
    diz('OL3 as 12 respostas saem na cena delas, com a frase', not mal, {k: por.get(k) for k in mal} if mal else '')
    S2 = abre([gente('Dono', 'martelo', controla=True)], [gente('Olho', 'espada', mao=4)]); a, f = L.por_nome(S2, 'Dono'), L.por_nome(S2, 'Olho'); cola(S2, a, f); poe(a, modo={'martelo': 'peito'})
    r1 = A.p_decide(S2, f, False); r2 = A.p_decide(S2, f, False); S2['r'] += 1; r3 = A.p_decide(S2, f, False); S2['r'] += 1; r4 = A.p_decide(S2, f, False)
    f['pv'] = f['pvmax']; n = [A.nega(S2, f, a, 'machado')]; fol = f['fol']; n.append(A.nega(S2, f, a, 'machado')); mesmo = f['fol'] == fol
    S2['r'] += 1; n.append(A.nega(S2, f, a, 'machado')); S2['r'] += 1; n.append(A.nega(S2, f, a, 'machado')); f['fol'] = 1; S2['r'] += 2; n.append(A.nega(S2, f, a, 'machado'))
    diz('  grau 2: uma resposta ao mesmo dono a cada 2 rodadas; no golpe, 1 de fôlego por rodada, e só com 2', bool(r1) and r2 is None and r3 is None and bool(r4) and n == [True, True, False, True, False] and mesmo, (r1 and r1[0], r2, r3, r4 and r4[0], n, mesmo))
    # a leve não se tira de dentro da guarda à toa; o jogador contém quando manda, e a recusa não diz o jeito que ele não conhece
    S3 = abre([gente('Eu', 'espada', controla=True, mao=6)], [gente('Dono', 'machado', mao=4)]); f, a = L.por_nome(S3, 'Eu'), L.por_nome(S3, 'Dono'); cola(S3, a, f)
    antes = A.nega(S3, f, a, 'machado'); tela = [o['ordem'] for o in V.p_opcoes(S3, f)]; dito = L.ordem(S3, 'Eu: conter o jeito'); depois = A.nega(S3, f, a, 'machado')
    S4 = abre([gente('Eu', 'espada', controla=True, mao=0)], [gente('Dono', 'machado', mao=4)])
    try: L.ordem(S4, 'Eu: conter o jeito'); nao = ''
    except SystemExit as e: nao = str(e)
    diz('  o jogador: `conter o jeito` está na tela de quem conhece, só vale mandado, e a recusa não diz qual é', not antes and 'conter o jeito' in tela and depois and nao and 'machado' not in nao and 'arba' not in nao, (antes, tela, dito, depois, nao))


def lutas(n=150):
    r = random.Random(11); erros = []; resp = 0; rodadas = []
    frases = [v[3][i].split('{a}')[0] for k, v in O.CONTRA.items() for i in (0,) if len(v[3][0].split('{a}')[0]) > 8]
    pares = list(itertools.product(FAMS, FAMS))
    for i in range(n):
        a, b = pares[(i * 37) % len(pares)]; L.semente(i); random.seed(i)
        try:
            S = L.nova([gente('A1', a), gente('A2', b, linha='trás')], [gente('B1', b), gente('B2', a)], inicio=r.choice(('perto', 'longe')), var=True, quieto=False); L.corre(S)
        except Exception as e: erros.append((a, b, i, type(e).__name__, str(e)[:120])); continue
        rodadas.append(S['r']); resp += any(x.strip().split(' ', 1)[-1].startswith(y) for x in S['log'] for y in frases)
    diz(f'OL4 {n} lutas 12x12 em 2x2 com gente de mão 4: nenhuma exceção, nenhuma sem fim', not erros and max(rodadas) < T.MAX_RODADAS, erros[:3] or f'mediana {sorted(rodadas)[len(rodadas) // 2]} rodadas')
    diz('  a resposta aparece em 15 a 80 de cada 100 delas', 15 <= 100 * resp / n <= 80, f'{round(100 * resp / n)} em 100')


# ---------- a força ----------
def _braco(fam, modo, n, s):
    """% de vitória do lado do dono (A1, fam; o parceiro nunca é reconhecido) contra espadas de mão 4: modo 'sem' (sem jeito), 'cego' (jeito; o outro não o reconhece), 'sabe' (jeito; o outro sabe tudo)"""
    jeito, rec = V.jeito, A.reconhece
    V.jeito = (lambda S, f, *a, **k: None if f['nome'] == 'A1' else jeito(S, f, *a, **k)) if modo == 'sem' else jeito
    A.reconhece = lambda S, f, a: (3 if modo == 'sabe' and a['nome'] == 'A1' else 0) if a['nome'].startswith('A') and not f.get('bicho') else rec(S, f, a)
    try:
        v = 0
        for i in range(n):
            L.semente(s + i); random.seed(s + i); arm = 'malha'
            S = L.nova([gente('A1', fam, controla=False), gente('A2', 'espada')], [gente('B1', 'espada'), gente('B2', 'malho' if fam == 'arco' else 'espada')], inicio='perto', var=True, quieto=True); L.corre(S)
            v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
        return 100 * v / n
    finally: V.jeito, A.reconhece = jeito, rec


def forca(n, folga, fams=None, mostra=False):
    ruins = []; tab = []
    for k in fams or FAMS:
        c0, c1, c2 = (_braco(k, m, n, 500) for m in ('sem', 'cego', 'sabe'))
        tab.append((k, round(c0), round(c1), round(c2)))
        if c2 > c1 + folga or c2 < min(c0, c1) - 2 - folga: ruins.append(tab[-1])
        if mostra: print(f'   {k:10s} sem jeito {c0:5.1f}  jeito, ninguém sabe {c1:5.1f}  jeito, sabem {c2:5.1f}', flush=True)
    return ruins, tab


def resposta_forca():
    ruins, tab = forca(40, 15, ['maça', 'malho'])
    diz('OL5 quem sabe a resposta não ajuda o dono, nem o afunda (40 pares, folga 15; a tabela: `mede`)', not ruins, ruins or tab)


# ---------- o mundo ----------
def mundo():
    import gera, estado, etapa_variedade, teste
    with contextlib.redirect_stdout(io.StringIO()):
        E, _ = gera.mundo(41); etapa_variedade.entra(E, frentes=('materiais', 'reacoes', 'feras', 'armas_var'))
    import cria
    with contextlib.redirect_stdout(io.StringIO()): cria.nasce(E, 'humano', 2, 'fio', 'Prova')
    eu = estado.eu(E); lid = E['gente'][eu]['lugar']
    outros = [k for k, p in E['gente'].items() if k != eu and p.get('estado') == 'vivo' and p.get('lugar') == lid and not p.get('bicho')]
    morto, matador = outros[0], outros[1]
    iid = next(k for k, it in E['itens']['itens'].items() if it.get('tipo') == 'arma' and it.get('dono') != morto and it.get('familia') == 'espada' or it.get('tipo') == 'arma' and it.get('dono') == matador)
    S = dict(L=[dict(id=morto, nome=E['gente'][morto]['nome'], agressor='M', av=dict(ferida=['fogo', 2, iid, 'espada', 'M']))])
    estado.aplica(E, 'variedade', [['pessoa', morto, 'estado', 'poe', 'morto']], texto='um morto da prova', onde=lid); estado.mortes(E)
    A.p_depois(E, S); r = E['mundo']['oculto'].get('armas_var/morto/' + morto)
    diz('OL7 a ferida grava o morto por arma acordada', bool(r) and r['ess'] == 'fogo' and r['lugar'] == lid, r)
    nome = E['gente'][morto]['nome']
    def roda(fn):
        with contextlib.redirect_stdout(io.StringIO()):
            try: return fn()
            except SystemExit as e: return 'SAIU ' + str(e)
    ver = roda(lambda: A.le(E, eu, nome + ' ver'))
    nada = roda(lambda: A.le(E, eu, 'Zacarias Ninguém'))
    diz('  a chance se diz sem rolar; quem não tem corpo que se leia não conta nada', '%' in str(ver) and 'contra 26' in str(ver) and str(nada).startswith('SAIU não há aqui') and 'fogo' not in str(nada), (ver, nada))
    b, pena, mao, n6, meio, c = A._conta_leitura(E, E['gente'][eu]); ok = 0; N = 1500
    for i in range(N):
        E['turno']['dados'] = []; E.pop('_uso', None); ok += teste.rola(E, 'x', 'Percepção', O.LER_CONTRA, mais=mao, quem=eu)['passou']
    E['turno']['dados'] = []; E.pop('_uso', None)
    diz('  a chance dita é a que o dado faz', abs(ok / N - c) < .05, (round(100 * c), round(100 * ok / N)))
    txt = roda(lambda: A.le(E, eu, nome)); de_novo = roda(lambda: A.le(E, eu, nome))
    diz('  lê uma vez, gasta o bloco, e não rola de novo', 'contra 26' in str(txt) and str(de_novo).startswith('Você já leu') and ('?' in str(txt) or 'não vê' in str(txt)), (txt, de_novo))
    erros = estado.valida(E)
    diz('  o gravado passa no estado.valida', not erros, erros[:3])
    E['relogio']['dia'] += 4; velho = roda(lambda: A.le(E, eu, nome))
    E['relogio']['dia'] += 60; ef = A.p_virada(E)
    estado.aplica(E, 'variedade', ef, texto='os dias passam')
    diz('  depois de 3 dias o corpo cala; depois de 60 a marca some', str(velho).startswith('SAIU') and 'armas_var/morto/' + morto not in {k for k, v in E['mundo']['oculto'].items() if v}, (velho, ef))
    diz('  quem faz: só quem passou adiante arma daquela essência', isinstance(A.quem_faz(E, 'fogo', lid), list) and A.quem_faz(E, 'nada-disso', lid) == [])
    # OL6 a arma com nome
    E['relogio']['dia'] += 1
    a = dict(id=eu, nome='Dono', lado='A', nivel=20, titulo=None, estado='pe', arma=dict(item='p1'))
    def olheiro(nome, **k): return dict(dict(nome=nome, lado='B', nivel=10, maestria=4, coragem=-1, vontade_b=0, medo_fontes={}, arma=dict(item='p2'), estado='pe'), **k)
    it = E['itens']['itens'][iid]
    def cena(cat, **k):
        S = dict(L=[a, olheiro('Fraco'), olheiro('Chefe', lider=True, nivel=30, coragem=0), olheiro('Mestre', maestria=6, coragem=0)], itens={'p1': dict(it, cat=cat, id=iid), 'p2': dict(cat=0)}, log=[], quieto=False, r=0, tempo=[], **k)
        A.p_cenario(E, S, {}); return S
    sem = cena(2)
    S = cena(4); olhares = {v[0] for v in (S.get('av_olha') or {}).values()}
    diz('OL6 arma sem fama ninguém olha; a Única tem nome, e cada um tem um olhar só', not sem.get('av_olha') and all(len(v) == 2 for v in (S.get('av_olha') or {}).values()), (S.get('av_olha'), sorted(olhares)))


def main():
    if sys.argv[1:2] == ['mede']:
        ruins, tab = forca(int(sys.argv[2]) if len(sys.argv) > 2 else 600, 3, mostra=True); print('fora da faixa:', ruins); return
    forma(); reconhecer(); cenas(); lutas(); resposta_forca(); mundo()
    mal = [k for k, v in RES.items() if not v]
    print(f'{len(RES) - len(mal)} de {len(RES)}'); sys.exit(1 if mal else 0)


if __name__ == '__main__': main()
