#!/usr/bin/env python3
"""provas_armas_forca.py — A ETAPA DA VARIEDADE, área 5: A PROVA LONGA DA FORÇA (jeitos, respostas, essências, defeitos), toda com faixa que reprova.

As cenas nascem perto de 50% (o jeito que não acha o que virar não se mede). Cada medida compara as MESMAS sementes com e sem a coisa. `erro` = o que a sorte ainda mexe com N lutas (2 desvios).
  AFO1 as 12 famílias entre si, com o jeito dos dois lados e os dois sabendo tudo (mão 6): 35 a 65 (média das três armaduras). Exceções escritas: punho sem arma, arco e besta num duelo sem distância; e a adaga,
       que no motor de antes já ficava em 26 sem jeito nenhum: contra quem não conhece o jeito dela, 35 a 65; contra quem conhece, volta aos 20 e tantos (a resposta existe para isto).
  AFO2 arco e besta na cena DELES (distância, um da frente): 35 a 65.
  AFO3 cada jeito na cena dele: +4 a +10 (mais o erro); fora dela não passa do teto.
  AFO4 a RESPOSTA: com o outro sabendo, sobra menos de um terço do ganho (mais o erro), e o dono não se afunda.
  AFO5 a Cancela em corredor cheio (largura 2, um arqueiro atrás): golpeia, e ganha.
  AFO6 jeito e essência juntos, Épica e Lendária: a essência só até 9 / 15; as duas até 15 / 21; na cena certa e na errada.
  AFO7 cada essência na cena dela: move a vitória (Épica ou Lendária), nunca tira, nunca passa do teto.
  AFO8 a essência SOMADA ao defeito (núcleo ou parte de chefe), na cena que o provoca: o que o defeito tira, e quanto sobra.
  AFO9 o raio Lendário em duelo, malha e placa (era a E11).

Uso: python3 provas_armas_forca.py [N] [AFO3,AFO6...] [ess=fogo,gelo]  (no AFO3: ess=besta,lança, as famílias)     (N lutas por medida; sem nada, 200 e tudo: uns 15 minutos com 3 processos; ver PROCESSOS)"""
import contextlib, io, os, random, secrets, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_armas_forca_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import ganchos as G, luta, pessoas, bichos, armas_var as V, armas_olho as O, tabelas_essencias as TE
G.carrega()
N = int(next((x for x in sys.argv[1:] if x.isdigit()), 200)); SO = next((x.split(',') for x in sys.argv[1:] if x.startswith('AFO')), None); PROCESSOS = 3; SO_ESS = next((x[4:].split(',') for x in sys.argv[1:] if x.startswith('ess=')), None)
UMA = {'punho', 'adaga', 'espada', 'maça', 'machado', 'martelo', 'lança'}
FAMS = ['punho', 'adaga', 'espada', 'maça', 'machado', 'martelo', 'lança', 'montante', 'alabarda', 'malho', 'arco', 'besta']; FORA = ('punho', 'arco', 'besta')
TETO = {3: 9, 5: 15}; NIVEL = {3: 40, 5: 80}; RES = {}


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def erro(n): return 2 * 100 * (.35 / n) ** .5      # dois desvios da diferença pareada


def F(fam, n, nivel=40, cat=2, mao=6, arm='malha', esc=True, acat=None, linha=None, ess=None, onde=None, efeitos=None):
    p = pessoas.padrao(n, nivel, maestria=mao); ac = min(acat or cat, 5)
    pessoas.veste(p, arma=None if fam == 'punho' else (fam, cat), armadura=(arm, ac), escudo=min(cat, 5) if fam in UMA and esc and fam != 'punho' else None, arma2=('adaga', cat) if fam in ('arco', 'besta') else None)
    if fam == 'punho' and esc: pessoas.veste(p, arma=None, armadura=(arm, ac))
    if ess: p['equip']['arma']['liga_de'] = [ess]
    if onde: p['equip']['arma'].update(onde)
    if linha: p['linha'] = linha
    if efeitos == 'arma': p['equip']['arma']['efeitos'] = [dict(chave='vampira', valor=.10), dict(chave='brasa', valor=.2)]
    elif efeitos:
        for x in p['equip']['armaduras']: x['efeitos'] = [dict(chave='couraca', valor=.2)]
    return p


def lanca_(n, nivel, cat=2, molde='mago', trad='arcano', fs=('seta',), linha='trás'):
    m = pessoas.padrao(n, nivel, molde=molde, maestria={trad: 6}, feiticos=list(fs), tradicao=trad); pessoas.veste(m, arma=('adaga', cat), armadura=('couro', cat)); m['linha'] = linha; return m


def corre(cen, n, semente, conta=None):
    """% de vitória do lado A em n lutas da cena; conta(S) soma o que se quer ver"""
    v = c = 0
    for i in range(n):
        _R.seed(semente * 100003 + i); a, b, *kw = cen(); kw = dict(kw[0]) if kw else {}; mundo = kw.pop('cenario', None); antes = kw.pop('antes', None); S = luta.nova(a, b, var=True, **kw)
        if antes: antes(S)
        if mundo: V._cenario(dict(gente={}, itens=dict(itens={})), S, {})      # quem monta a luta do mundo é o ato: aqui só o ponto dela que tira a surpresa
        luta.corre(S)
        v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5; c += conta(S) if conta else 0
    return 100 * v / n, c / n


_J, _PT, _RC = V.jeito, V.pode_tomar, O.reconhece
def modo(m):
    """0: A luta sem o jeito · 1: com ele, e do outro lado ninguém o conhece · 2: com ele, e conhecem · None: como o jogo é"""
    V.jeito = (lambda S, f, w=None, fam=None: None if f['nome'] == 'A' else _J(S, f, w, fam)) if m == 0 else _J
    V.pode_tomar = (lambda S, f: False if f['nome'] == 'A' else _PT(S, f)) if m == 0 else _PT
    O.reconhece = (lambda S, f, a: 0 if f['lado'] == 'B' else _RC(S, f, a)) if m in (0, 1) else (lambda S, f, a: 3 if f['lado'] == 'B' and a['nome'] == 'A' and not f.get('bicho') and _J(S, a) else _RC(S, f, a)) if m == 2 else _RC


# ---------- as cenas dos jeitos (A é o dono; sem o jeito, perto de 50) ----------
def _e(n, **k): return F('espada', n, **k)
CENA = {
    'punho': lambda: ([F('punho', 'A', 72)], [F('malho', 'B', 20, cat=1)]),
    'adaga': lambda: ([F('adaga', 'A', 60)], [F('malho', 'B')]),
    'espada (placa)': lambda: ([_e('A', esc=False, nivel=48)], [_e('B', arm='placa')]),
    'maça (placa, luta longa)': lambda: ([F('maça', 'A', 14, arm='placa')], [_e('B', arm='placa')]),
    'machado (3 contra 3)': lambda: ([F('machado', 'A'), _e('A1'), _e('A2')], [_e('B%d' % i) for i in range(3)]),
    'martelo (couraça acima)': lambda: ([F('martelo', 'A', 72), _e('A1', nivel=72)], [_e('B%d' % i, arm='placa', acat=3) for i in range(2)]),
    'lança (atrás do escudo)': lambda: ([_e('A0'), F('lança', 'A', linha='trás')], [_e('B', nivel=44), _e('B1', nivel=44)]),
    'montante (cercado)': lambda: ([F('montante', 'A', 24)], [_e('B%d' % i, nivel=20, cat=1, mao=5) for i in range(4)]),
    'alabarda (guarda o mago na passagem)': lambda: ([F('alabarda', 'A', 45), lanca_('A1', 100)], [F(k, 'B%d' % i, 24, mao=4) for i, k in enumerate(('espada', 'adaga'))], dict(inicio='longe', lugar=dict(largura=2))),
    'malho (contra escudo)': lambda: ([F('malho', 'A')], [_e('B', nivel=44)]),
    'arco (contra mago)': lambda: ([F('arco', 'A'), _e('A1', nivel=10)], [lanca_('B', 170, 3, linha=None), _e('B1', nivel=10)], dict(inicio='longe')),
    'besta (deixa chegar)': lambda: ([F('besta', 'A', 80)], [_e('B', nivel=14, arm='placa')]),
    'arco na distância': lambda: ([F('arco', 'A', linha='trás'), _e('A1')], [_e('B'), _e('B1')], dict(inicio='longe')),
    'besta na distância': lambda: ([F('besta', 'A', linha='trás'), _e('A1')], [_e('B'), _e('B1')], dict(inicio='longe')),
}
CORREDOR = lambda: ([F('alabarda', 'A', 55), F('arco', 'A1', 55, linha='trás')], [F(k, 'B%d' % i, 14, mao=4) for i, k in enumerate(('espada', 'adaga', 'machado', 'espada'))], dict(inicio='longe', lugar=dict(largura=2)))


def _junto(f, c, x, z):
    """a arma f com a essência x: na cena certa do jeito, ou na errada (couro, um só, sem escudo), ou em duelo contra escudo"""
    v = NIVEL[c]; k = dict(cat=c, mao=5)
    if z == 'duelo': return [F(f, 'A', v, ess=x, **k)], [_e('B', nivel=v, **k)]
    if z == 'errada': return [F(f, 'A', v, ess=x, **k)], [F('lança', 'B', v, arm='couro', esc=False, **k)]
    if f == 'machado': return [F(f, 'A', v, ess=x, **k), _e('A1', nivel=v, **k)], [_e('B', nivel=v, **k), _e('B1', nivel=v, **k)]
    if f == 'adaga': return [F(f, 'A', int(v * 1.3), ess=x, **k)], [F('malho', 'B', v, **k)]
    if f in ('montante', 'malho', 'alabarda'): return [F(f, 'A', int(v * .4), ess=x, **k)], [_e('B', nivel=v, **k)]
    return [F(f, 'A', v, ess=x, esc=f != 'espada', **k)], [_e('B', nivel=v, arm='placa' if f == 'espada' else 'malha', **k)]


# ---------- as cenas das essências (a arma de A com ou sem ela) ----------
def cena_ess(k, c, com):
    v = NIVEL[c]; e, _, outra = k.partition('/'); x = e if com else None; m = lambda q: max(1, int(v * q)); A = lambda q=1, **y: F(y.pop('fam', 'espada'), 'A', m(q), **{**dict(cat=c, mao=5, ess=x), **y}); f = lambda fam, n, q=1, **y: F(fam, n, m(q), **{**dict(cat=c, mao=5), **y})
    tres = lambda l: [f('espada', l), f('maça', l + '1'), f('lança', l + '2')]
    if outra == 'placa': return [A()], [f('espada', 'B', arm='placa')]
    if k == 'silêncio/mago': return [A(1.2)], [f('espada', 'B', .3), lanca_('M', m(2), c, fs=('lança-de-fogo', 'seta'), linha=None)]
    if k == 'fome/peça': return [A()], [f('espada', 'B', .9, efeitos='arma')]
    if k == 'podridão/peça': return [A()], [f('espada', 'B', .9, efeitos='armadura')]
    if e in ('fogo', 'raio'): return [A()] + tres('A')[1:], tres('B')
    if e == 'gelo': return [A(.85), f('malho', 'A1')], [f('espada', 'B'), f('maça', 'B1')]
    if k == 'terra/grupo': return [A()] + tres('A')[1:], tres('B')
    if e == 'terra': return [A(.6)], [f('espada', 'B%d' % i, .35 if c < 5 else .5, mao=2, cat=c - 1) for i in range(3)], dict(lugar=dict(largura=2))
    if e in ('peso', 'água'): return [A(arm='placa')], [f('espada', 'B', arm='placa')]
    if e == 'sal': return [A(1.4)], [bichos.bicho('trasgo', 'B', nivel=m(1.1), cat=c)]
    if e == 'luz': return [A(), f('lança', 'A1'), f('maça', 'A2')], [f('espada', 'B'), f('lança', 'B1'), f('maça', 'B2')], dict(tempo=['escuro'])
    if e in ('sombra', 'fome'): return [A(1.2)], [f('espada', 'B%d' % i, .3 if c < 5 else .42, mao=2, cat=c - 1) for i in range(3)]
    if e == 'som': return [A()], [f('espada', 'B', arm='placa')]
    if e == 'silêncio': return [A()], [f('espada', 'B', arm='placa')]
    if e == 'vazio': return [A()], [lanca_('B', m(4), c, 'clérigo', 'divino', ('bênção', 'castigo', 'cura'), linha=None)]
    if e == 'vida': return [A(), f('maça', 'A1'), f('lança', 'A2')], [f('espada', 'B%d' % i, .6) for i in range(4)]
    if e == 'podridão': return [A(arm='couro')], [f('espada', 'B', arm='couro')]
    if e == 'tempo': return [A(), f('espada', 'A1')], [f('espada', 'B'), f('espada', 'B1')]
    if e == 'passagem': return [f('espada', 'A1'), f('maça', 'A2'), A(1, linha='trás')], [f('espada', 'B'), f('maça', 'B1'), f('lança', 'B2')], dict(lugar=dict(largura=2))
    if e == 'espinho': return [A(.6)], [f('arco', 'B')]
    if e == 'elo': return [A(), f('maça', 'A1')], [f('espada', 'B'), f('maça', 'B1')]
    if e == 'mente': return [A(arm='couro')], [f('espada', 'B', .9, arm='placa')]
    return [A()], [f('espada', 'B')]


# ---------- o defeito na cena que o provoca. (terra, silêncio, vida e mente cobram fora da vitória: a fuga, o brado, o trato e o sono; a linha e o número delas estão na E5b e na E12 de provas_armas_ess.py) ----------
DEFEITO = {'fogo': 'escuro', 'gelo': 'duelo', 'raio': 'raio', 'vento': 'duelo', 'peso': 'duelo', 'água': 'raio', 'sal': 'cura', 'luz': 'surpresa', 'sombra': 'sol', 'som': 'surpresa', 'podridão': 'cura', 'tempo': 'duelo', 'sorte': 'duelo', 'passagem': 'grupo', 'espinho': 'duelo',
           'vazio': 'cura', 'elo': 'grupo', 'veneno': 'duelo', 'sangue': 'duelo', 'fome': 'duelo'}
import tabelas_materiais as TM, materiais_defeito as MD
for _k in DEFEITO: TM.MATERIAL['osso-' + _k] = MD.MAT['osso-' + _k] = dict(nome='osso de prova', base='metal', cat=3, essencia=_k, de='chefe', defeito='x')


def cena_defeito(k, c, m):
    v = NIVEL[c]; y = dict(cat=c, mao=5); peca = dict(materia_de='osso-' + k, trato=dict(l='a', d=1)); onde = {'nada': None, 'essência': dict(peca, dada=True), 'junto': peca, 'defeito': dict(nucleo_essencia=k)}[m]
    q = DEFEITO[k]; bebe = dict(efeitos=[dict(chave='vampira', valor=.15)])      # quem bebe a vida do outro se cura a cada golpe: é nisso que o sal e a podridão cobram
    if k in ('sal', 'podridão'): onde = {**bebe, **(onde or {})}
    a = [F('espada', 'A', v, onde=onde, **y)]; b = [_e('B', nivel=v, **y)]
    if q == 'escuro': return a, b, dict(tempo=['escuro'])
    if q == 'sol': return a, b, dict(tempo=['calor'])
    if q == 'raio': return [F('espada', 'A', v, onde=onde, arm='couro', esc=False, **y), _e('A1', nivel=v, **y)], [_e('B', nivel=int(v * .7), **y)] + [lanca_('M%d' % i, int(v * (2.2 if c < 5 else 3.5)), c, fs=('raio',)) for i in (0, 1, 2)], dict(inicio='longe')
    if k == 'passagem': return a + [_e('A1', nivel=v, **y)], [_e('B', nivel=int(v * .4), **y), _e('B1', nivel=int(v * .4), **y)], dict(antes=lambda S: S['L'][0].update(pv=int(.24 * S['L'][0]['pvmax'])))
    if k == 'elo': return a + [_e('A%d' % i, nivel=1, cat=1) for i in (1, 2)], b + [_e('B1', nivel=int(v * .2), **y)]
    if k == 'fome': return a, b, dict(antes=lambda S: [f.update(pv=3 * f['pv'], pvmax=3 * f['pvmax']) for f in S['L']])
    if k == 'podridão': return [_e('A1', nivel=v, onde=bebe, **y)] + a, b + [_e('B1', nivel=v, **y)]
    if k == 'sal': return a, b
    if k == 'vazio': return a + [lanca_('A1', v, c, 'clérigo', 'divino', ('bênção',))], b + [_e('B1', nivel=int(v * .3), **y)]
    if q == 'surpresa': return a, [_e('B', nivel=int(v * 1.5), **y)], dict(surpresa='B', cenario=True)
    if q == 'cura': return a + [lanca_('A1', v, c, 'clérigo', 'divino', ('cura', 'bênção'))], b + [_e('B1', nivel=int(v * .5), **y)]
    if q == 'grupo': return a + [_e('A1', nivel=int(v * .6), **y)], b + [_e('B1', nivel=int(v * .6), **y)]
    return a, b


def _uma(q):
    qual, *r = q; k, n = r[0], r[-1]
    try:
        if qual == 'par': modo(None); O.reconhece = (lambda S, f, a: 0) if len(r) > 4 else _RC; return corre(lambda: ([F(k, 'A', arm=r[2])], [F(r[1], 'B', arm=r[2])]), n, 3)[0]
        if qual == 'jeito': modo(r[1]); return corre(CENA[k], n, 5, lambda S: any('A' in v for q_, v in (S.get('av_viu') or {}).items() if q_.split('-', 1)[-1] == k.split(' ')[0]))
        if qual == 'cancela': modo(r[1]); return corre(CORREDOR, n, 9, lambda S: sum('(a cancela)' in x or '(o alcance bate primeiro)' in x and x.strip().startswith('A golpeia') for x in S['log']))
        if qual == 'junto': modo(1 if r[3] else 0); return corre(lambda: _junto(k, r[1], r[2], r[4]), n, 5)[0]
        if qual == 'ess': modo(None); return corre(lambda: cena_ess(k, r[1], r[2]), n, 11, lambda S: k.split('/')[0] in ((S.get('av_ess_viu') or {}).get('A') or {}))
        if qual == 'defeito': modo(None); return corre(lambda: cena_defeito(k, r[1], r[2]), n, 13, lambda S: any(' de A cobra' in x for x in S['log']))
        if qual == 'raio': modo(None); return corre(lambda: ([F('espada', 'A', 40, 5, 0, k, ess=r[1])], [F('espada', 'B', 40, 5, 0, k)]), n, 4)[0]
    finally: modo(None)


def mede(qs):
    from concurrent.futures import ProcessPoolExecutor
    qs = [tuple(q) + (N,) for q in qs]
    with ProcessPoolExecutor(PROCESSOS) as ex: return {q[:-1]: v for q, v in zip(qs, ex.map(_uma, qs, chunksize=2))}


def familias():
    n3 = ('couro', 'malha', 'placa'); r = mede([('par', a, b, m) for i, a in enumerate(FAMS) for b in FAMS[i + 1:] for m in n3] + [('par', 'adaga', b, 'malha', 'não sabem') for b in FAMS if b not in FORA and b != 'adaga']); M = {}
    for i, a in enumerate(FAMS):
        for b in FAMS[i + 1:]: v = sum(r['par', a, b, m] for m in n3) / 3; M[a, b] = v; M[b, a] = 100 - v
    G9 = [f for f in FAMS if f not in FORA and f != 'adaga']; e = erro(3 * N) / 2 ** .5
    print('          ' + ' '.join(f'{b[:5]:>5}' for b in FAMS))
    for a in FAMS: print(f'{a:9} ' + ' '.join('    .' if a == b else f'{M[a, b]:5.0f}' for b in FAMS))
    med = {a: round(sum(M[a, b] for b in G9 if b != a) / (len(G9) - (a in G9)), 1) for a in FAMS}
    diz('AFO1 as oito armas de guerra, cada uma contra as outras: a média entre 35 e 65', all(35 <= med[a] <= 65 for a in G9), med)
    fora = {f'{a} x {b}': round(M[a, b]) for i, a in enumerate(G9) for b in G9[i + 1:] if not 35 - e <= M[a, b] <= 65 + e}
    diz(f'AFO1 cada par das oito entre 35 e 65 (erro {e:.0f})', not fora, fora or '')
    s = {b: r['par', 'adaga', b, 'malha', 'não sabem'] for b in G9}; m = sum(s.values()) / len(s)
    diz('AFO1 a adaga, contra quem não conhece o jeito dela: média entre 35 e 65, e par nenhum abaixo de 25; contra quem conhece, 20 ou mais', 35 - erro(N * len(s)) / 2 <= m <= 65 and min(s.values()) >= 25 - e and med['adaga'] >= 20, (round(m, 1), {b: round(v) for b, v in s.items()}, med['adaga']))
    diz('AFO1 as exceções escritas (duelo já colado: punho sem arma, arco e besta sem distância) não passam de 45', all(med[a] <= 45 for a in FORA), {a: med[a] for a in FORA})


def tiro():
    r = mede([('jeito', k, 1) for k in ('arco na distância', 'besta na distância')]); diz('AFO2 arco e besta na cena deles, com um da frente e distância: 35 a 65', all(35 <= v[0] <= 65 for v in r.values()), {k[1]: round(v[0]) for k, v in r.items()})


def jeitos():
    ks = [k for k in CENA if 'distância' not in k and (not SO_ESS or k.split(' ')[0] in SO_ESS)]; r = mede([('jeito', k, m) for k in ks for m in (0, 1, 2)]); e = erro(N); alto = []; baixo = []; resp = []; tab = {}
    for k in ks:
        b, g, s = r['jeito', k, 0][0], r['jeito', k, 1][0], r['jeito', k, 2][0]; tab[k] = (round(b, 1), round(g - b, 1), round(s - b, 1)); print(f'   {k:26} sem {b:5.1f} | jeito {g - b:+5.1f} | com resposta {s - b:+5.1f} | usado em {100 * r["jeito", k, 1][1]:.0f} de 100')
        if g - b > 10 + e: alto.append((k, tab[k]))
        if g - b < 4 - e: baixo.append((k, tab[k]))
        if s - b > max(0, g - b) / 3 + e or s - b < -10 - e: resp.append((k, tab[k]))
    diz(f'AFO3 cada jeito, na cena dele, soma de 4 a 10 (erro {e:.0f})', not alto and not baixo, (alto, baixo) if alto or baixo else '')
    m1 = sum(tab[k][1] for k in ks) / len(ks); m2 = sum(tab[k][2] for k in ks) / len(ks)
    diz('AFO4 a resposta derruba o ganho a menos de um terço, em cada um (com o erro) e na soma dos doze', not resp and m2 <= m1 / 3 + e / len(ks) ** .5, (resp, round(m1, 1), round(m2, 1)))


def corredor():
    global N; n0 = N; N = 3 * n0      # o ganho é pequeno: três vezes as lutas
    try: a, b, c = mede([('cancela', 'x', m) for m in (0, 1, 2)]).values(); e = erro(N)
    finally: N = n0
    g, r = b[0] - a[0], c[0] - a[0]; diz(f'AFO5 a Cancela em corredor cheio: a haste bate, o ganho vai de 4 a 10, e quem a conhece o derruba (erro {e:.0f})', b[1] > a[1] and max(2, 4 - e) <= g <= 10 + e and r <= max(0, g) / 3 + e, f'sem {a[0]:.1f} ({a[1]:.1f} golpes de haste por luta), com {b[0]:.1f} ({b[1]:.1f}), com a resposta {c[0]:.1f}')


def juntos():
    pares = [(f, 'vento') for f in ('espada', 'machado', 'maça', 'malho', 'montante', 'alabarda', 'adaga')] + [('machado', x) for x in ('peso', 'fogo', 'raio')] + [('adaga', x) for x in ('espinho', 'veneno', 'mente')] + [('espada', 'raio'), ('malho', 'gelo')]
    pares = [q for q in pares if not SO_ESS or q[1] in SO_ESS or q[0] in SO_ESS]
    r = mede([('junto', f, c, x, j, z) for f, e_ in pares for c in (3, 5) for x in (None, e_) for j in (0, 1) for z in ('certa', 'errada')]); e = erro(N); fora = []
    for f, x in pares:
        for c in (3, 5):
            for z in ('certa', 'errada'):
                b = r['junto', f, c, None, 0, z]; s = r['junto', f, c, x, 0, z] - b; d = r['junto', f, c, x, 1, z] - b; print(f'   {f:9} {x:8} cat {c} {z:6} sem nada {b:5.1f} | essência {s:+5.1f} | jeito e essência {d:+5.1f}')
                if s > TETO[c] + e or d > TETO[c] + 6 + e: fora.append((f, x, c, z, round(s, 1), round(d, 1)))
    diz(f'AFO6 a essência sozinha até 9 / 15, com o jeito até 15 / 21 (Épica / Lendária; erro {e:.0f})', not fora, fora)
    if not SO_ESS or {'tempo', 'vento', 'machado'} & set(SO_ESS): machado()


def machado():
    """o machado com o tempo e com o vento em duelo contra escudo, onde a barba e a vez a mais se somavam (800 lutas ou mais)"""
    global N; n0 = N; N = max(N, 800)
    try: r = mede([('junto', 'machado', c, x, j, 'duelo') for c in (3, 5) for x in (None, 'tempo', 'vento') for j in (0, 1)]); e = erro(N)
    finally: N = n0
    g = {(x, c): round(r['junto', 'machado', c, x, 1, 'duelo'] - r['junto', 'machado', c, None, 0, 'duelo'], 1) for c in (3, 5) for x in ('tempo', 'vento')}
    diz(f'AFO6 machado com tempo e com vento, em duelo contra escudo: até 15 / 21 (erro {e:.0f})', all(v <= TETO[c] + 6 + e for (x, c), v in g.items()), g)


def essencias_():
    global N; n0 = N; N = max(N, 2400)      # o erro (2 desvios) tem de ficar menor que a meta de 2,5
    try: _essencias()
    finally: N = n0


def _essencias():
    ks = list(TE.E_ORDEM) + ['sombra/placa', 'silêncio/mago', 'terra/grupo', 'fome/peça', 'podridão/peça']; ks = [k for k in ks if not SO_ESS or k.split('/')[0] in SO_ESS]; r = mede([('ess', k, c, x) for k in ks for c in (3, 5) for x in (0, 1)]); e = erro(N); alto = []; menos = []; zero = []; d = {}
    for k in ks:
        g = [r['ess', k, c, 1][0] - r['ess', k, c, 0][0] for c in (3, 5)]; d.setdefault(k.split('/')[0], []).extend(g)
        print(f'   {k:14} Épica {r["ess", k, 3, 0][0]:5.1f} {g[0]:+5.1f} | Lendária {r["ess", k, 5, 0][0]:5.1f} {g[1]:+5.1f} | fala em {100 * r["ess", k, 5, 1][1]:.0f} de 100')
        alto += [(k, c, round(q, 1)) for c, q in zip((3, 5), g) if q > TETO[c] + e]; menos += [(k, c, round(q, 1)) for c, q in zip((3, 5), g) if q < -e]
    zero = [(k, [round(q, 1) for q in g]) for k, g in d.items() if max(g) < 2.5]
    diz(f'AFO7 nenhuma essência passa do teto nem tira vitória na cena dela (erro {e:.0f})', not alto and not menos, (alto, menos) if alto or menos else '')
    diz('AFO7 toda essência move a vitória na cena dela (2,5 ou mais, Épica ou Lendária)', not zero, zero)


def defeitos():
    ks = [k for k in DEFEITO if not SO_ESS or k in SO_ESS]; r = mede([('defeito', k, c, m) for k in ks for c in (3, 5) for m in ('nada', 'essência', 'defeito', 'junto')]); e = erro(N); ruim = []; bom = []; mudo = []
    for k in ks:
        for c in (3, 5):
            b = r['defeito', k, c, 'nada'][0]; s, d, j = (r['defeito', k, c, m][0] - b for m in ('essência', 'defeito', 'junto')); q = 100 * r['defeito', k, c, 'junto'][1]; print(f'   {k:9} cat {c} sem nada {b:5.1f} | essência {s:+5.1f} | só o defeito {d:+5.1f} | as duas {j:+5.1f} | cobrou em {q:.0f} de 100 lutas')
            if q < 3 and k != 'veneno': mudo.append((k, c, q))      # o do veneno pede dois 1 no mesmo golpe: a linha dele está na E5b
            if j > TETO[c] + e or j < -8 - e: ruim.append((k, c, round(s, 1), round(j, 1)))
            if d > e: bom.append((k, c, round(d, 1)))
    diz('AFO8 a cena de cada defeito o provoca mesmo: a linha com o número sai', not mudo, mudo)
    diz(f'AFO8 na cena que provoca o defeito, a arma de chefe não passa do teto nem perde mais de 8 (erro {e:.0f}); defeito nenhum ajuda', not ruim and not bom, (ruim, bom) if ruim or bom else '')


def raio():
    r = mede([('raio', m, x) for m in ('malha', 'placa') for x in (None, 'raio')]); g = [r['raio', m, 'raio'] - r['raio', m, None] for m in ('malha', 'placa')]
    diz('AFO9 o raio na arma Lendária soma no máximo 15 (mais 4 de erro), e soma', max(g) <= 19 and max(g) > 0, f'malha {g[0]:+.1f}, placa {g[1]:+.1f}')


if __name__ == '__main__':
    t = time.time()
    for k, fn in (('AFO1', familias), ('AFO2', tiro), ('AFO3', jeitos), ('AFO5', corredor), ('AFO6', juntos), ('AFO7', essencias_), ('AFO8', defeitos), ('AFO9', raio)):
        if not SO or k in SO or k == 'AFO3' and 'AFO4' in SO: fn()
    print(f'\n{sum(RES.values())} de {len(RES)} ok, {N} lutas por medida, {time.time() - t:.0f} s'); sys.exit(0 if all(RES.values()) else 1)
