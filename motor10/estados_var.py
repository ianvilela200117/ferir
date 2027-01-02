#!/usr/bin/env python3
"""estados_var.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 2: OS DOZE ESTADOS, AS DEZENOVE REAÇÕES E A ORDEM `soltar`.
As tabelas: tabelas_estados_var.py. O desenho: projeto/etapa_variedade/areas/02_efeitos.md, seção 5. As outras áreas chamam tudo isto por `reacoes`, que importa este módulo e o reexporta.

QUEM FAZ O QUÊ (a divisão da área; o porquê está em reacoes.py)
  aqui      poe esta tira toca racha nevoa pode_saltar calada fim; os estados no turno, no golpe, no passo, na tela e no caderno; quem chama `toca` no golpe e no feitiço; a ordem `soltar`.
            Pendura-se sozinho no quadro (ordem 40). Escreve em S['rx_*'] e em f['rx*'], e só ali; a luta velha não tem esses campos: lê-se sempre com .get.
  reacoes   os efeitos, as combinações, as ordens chamar/apagar/juntar. Se quiser, dá a este módulo: `doses_de(S, e)` (o que as doses dormindo ainda tirariam), `limpa_doses(S, e)`, `sombra_de(S, e)`,
            `apaga_sombra(S, e)`, `tem_fogo(S, f)` (tocha acesa) e `n_combinacoes()`. O que não houver, cala.
  marcas    `decreto(S)`.
  luta.py   perguntas que o ponto não cobre: `nao_anda(S, f)`, `anda_curto(S, f)`, `firme(S, e)`, `sai_livre(S, f)`; e `molhado(S, e)` no magia._molhado.

OS CAMPOS (tudo JSON)
  f['rx'] = {estado: [até, de, casas]} (até: o turno DELE, turnos_n, em que ainda vale; de = 'NOME' ou 'NOME:modo') · f['rx_p'] = {estado: a rodada em que pegou}
  f['rx_calejo'], f['rx_ja'] = {estado: n} · f['rx_guarda'] = dict(filetes, sangra, veneno) do gelado · f['rx_voa'] · f['rx_racha'] = {parte ou 'tudo': a última rodada}
  f['rx_r'] a rodada da última reação nele · f['rx_n'] = {reação: vezes} · f['rx_arde'] o turno até o qual a cura rende metade · f['rx_maos'] largou a arma e espera a voz · f['rx_traiu'] abriu as mãos e fechou: não lhe acreditam mais · f['rx_fim'] bateram nele assim: não se entrega mais · f['rx_podre'] (escreve a área 5)
  S['rx_nevoa'] = [casa, casas para cada lado, a última rodada, fecha] · S['rx_vistas'] = {reação: vezes} · S['rx_foi'] = [nome, essência] · S['rx_barulho'] · S['rx_dentro']
"""
import re

import ganchos as G
import tabelas_estados_var as TX

ESTADOS, REACOES = TX.ESTADOS, TX.REACOES
O = 40                      # a ordem deste módulo nos pontos: o estado e a reação falam antes dos efeitos


def _L(): import luta; return luta
def _M(): import magia; return magia


def _de_reacoes(nome, *a, senao=None):
    """o que a parte dos efeitos sabe e este módulo pergunta (ela o importa: por isso só dentro das funções)"""
    import sys
    fn = getattr(sys.modules.get('reacoes'), nome, None); r = fn(*a) if fn else None
    return senao if r is None else r


def decreto(S):
    """a chave do decreto em vigor, ou None (quem sabe é marcas_var)"""
    try: import marcas_var
    except ModuleNotFoundError as e:
        if e.name != 'marcas_var': raise
        return None
    fn = getattr(marcas_var, 'decreto', None); return fn(S) if fn else None


# ---------- os olhos ----------
_ELA = re.compile(r'\b(encharcad|gelad|cobert|pres|ceg|marcad|calad|pesad|confus|famint|fincad|ancorad|sec|expost|abert|molhad|sozinh|apanhad|acuad|pregad|aces)o\b')
_PRON = re.compile(r'\b([dn]?)ele°')
def _g(e, t):
    """o texto no gênero de quem ele fala: as palavras de _ELA, e o `ele°`, `dele°`, `nele°` que é essa pessoa (o `ele` sem a marca é outra, e fica)"""
    dela = _L()._oa(e) == 'A' or not e.get('bicho') and __import__('gente')._dela(dict(nome=e['nome'], povo=e['povo'] if isinstance(e.get('povo'), str) else None))
    t = _PRON.sub(r'\1ela' if dela else r'\1ele', t); return _ELA.sub(r'\1a', t) if dela else t


def _tem(e, t): return t in (e.get('tracos') or ())
def _est(e, k): return bool((e.get('est') or {}).get(k))
def _quem(q): return q[1].partition(':')[0]
def _modo(q): return q[1].partition(':')[2]


def _rx(S, e, k):
    """a linha do estado k em e, se ainda vale"""
    q = (e.get('rx') or {}).get(k)
    if not q or e.get('turnos_n', 0) > q[0]: return None
    if k == 'ancorado' and not ((o := _L().por_nome(S, _quem(q))) and o['estado'] == 'pe'): return None      # quem o ancorou caiu
    if k == 'faminto' and (e.get('doses') or 0) > (e.get('rx_bebeu') or 0): return None      # bebeu
    if k == 'marcado' and _na_nevoa(S, e['x']): return None
    return q


def _molhado(S, e): return any(x in S['tempo'] for x in ('chuva', 'água')) and not _tem(e, 'imaterial') and not _tem(e, 'ardente')      # pelo céu ou pela água (o magia._molhado conta também o encharcado daqui)
def _fogo(e): return bool(e.get('queimando')) or any(x[2] == 'fogo' for x in e.get('filetes') or ())
def _sangue(e): return bool(e.get('sangra') and not e.get('queimando')) or any(x[2] != 'fogo' for x in e.get('filetes') or ())
def _doses(S, e): return _de_reacoes('doses_de', S, e, senao=0)


def esta(S, e, estado):
    """o estado vale em e agora? Lê o daqui e o que já existia (o preso, o cego, o lento e o mudo da magia; a chuva; os filetes, o veneno)"""
    if not S.get('var'): return False
    if estado in ESTADOS and _rx(S, e, estado): return True
    if estado == 'preso': return bool(e.get('preso')) or _est(e, 'preso')
    if estado == 'calado': return _est(e, 'mudo')
    if estado in ('cego', 'lento'): return _est(e, estado)
    if estado == 'encharcado': return _molhado(S, e)
    if estado == 'fogo': return _fogo(e)
    if estado == 'sangue': return _sangue(e)
    if estado == 'veneno': return bool(e.get('veneno')) or bool(_doses(S, e))
    if estado == 'podridão': return e.get('rx_podre', -1) >= S['r']
    return False


# ---------- pôr e tirar ----------
def _duro(e): return _L()._chefe(e)
def _calejo(e, k): return (e.get('rx_calejo') or {}).get(k, 0) + (1 if _duro(e) else 0)


def poe(S, e, estado, rodadas, de, casas=2):
    """põe o estado em e; True se pegou. Sem dado: quem pede Firmeza testa antes. `casas`: só o ancorado (99: a corrente de uma ponta só, quem a pôs fica livre)"""
    if not S.get('var') or estado not in ESTADOS or e['estado'] != 'pe': return False
    M = _M(); de = str(de or '')
    if estado in TX.SEM_VIDA_NAO and M.sem_vida(e) or estado in TX.IMATERIAL_NAO and _tem(e, 'imaterial'): return False
    if estado == 'marcado' and _na_nevoa(S, e['x']): return False
    if (e.get('rx_p') or {}).get(estado) == S['r']: return False      # uma vez por rodada
    n = min(TX.PRAZO_MAX, int(rodadas)); q = _rx(S, e, estado); tn = e.get('turnos_n', 0); resta = q[0] - tn if q else 0
    if estado in TX.CALEJA:
        n = min(n - _calejo(e, estado), resta + (TX.PRENDE_CHEFE if _duro(e) else TX.PRENDE_MAX) - (e.get('rx_ja') or {}).get(estado, 0))
    if n <= 0:
        if estado in TX.CALEJA and int(rodadas) > 0: _L().diz(S, f"    {e['nome']} já sabe sair disso: não pega")
        return False
    e.setdefault('rx_p', {})[estado] = S['r']; r = e.setdefault('rx', {})
    if q and resta >= n and estado != 'ancorado': return True      # o que já estava é mais longo
    if (e.get('rx') or {}).get(estado): r.pop(estado)
    n = max(n, resta)
    if estado in TX.CALEJA: j = e.setdefault('rx_ja', {}); j[estado] = j.get(estado, 0) + n - resta
    for velho in [k for k in list(r) if not _rx(S, e, k)]: _sai(S, e, velho, diz=False)
    while len(e.setdefault('rx', {})) >= TX.ESTADOS_MAX: _sai(S, e, next(iter(e['rx'])))
    r = e.setdefault('rx', {}); r[estado] = [tn + n, de, int(casas)]; L = _L(); L._conta(S, 'rx_' + estado)
    m = _modo(r[estado]); L.diz(S, '    ' + _g(e, TX.PEGA[estado].format(n=e['nome'], de=_quem(r[estado]) or 'alguém', modo=TX.MODO.get(m, 'onde está'))) + f" ({n} turno{'s' if n > 1 else ''})")
    if estado == 'encharcado': _apaga(S, e)
    elif estado == 'gelado': e['reac'] = 0; _guarda(S, e); (p_ := ' e '.join(x for x, c in (('o sangue', (e.get('rx_guarda') or {}).get('filetes') or (e.get('rx_guarda') or {}).get('sangra')), ('o veneno', (e.get('rx_guarda') or {}).get('veneno'))) if c)) and L.diz(S, f"    {p_} de {e['nome']} para{'m' if ' e ' in p_ else ''} de correr")
    elif estado == 'pesado' and _tem(e, 'voa'): e['tracos'] = [t for t in e['tracos'] if t != 'voa']; e['rx_voa'] = True; L.diz(S, f"    {e['nome']} desce ao chão")
    elif estado == 'faminto': e['rx_bebeu'] = e.get('doses') or 0
    elif estado == 'calado' and e.get('canaliza') and S.get('magia'): M.perde(S, e, 'sem voz')
    if estado in ('preso', 'cego', 'calado', 'confuso', 'gelado', 'ancorado'): L._para(S, e, _g(e, f"{e['nome']} está {ESTADOS[estado]['nome']}"), so_controlado=True)
    return True


def _sai(S, e, k, ensina=True, diz=True):
    """tira a linha do estado e desfaz o que ele segurava"""
    r = e.get('rx') or {}; q = r.pop(k, None)
    if q is None: return False
    if not r: e.pop('rx', None)
    if k in TX.CALEJA:
        sobra = q[0] - e.get('turnos_n', 0); j = e.setdefault('rx_ja', {}); j[k] = max(0, j.get(k, 0) - max(0, sobra))
        if ensina: c = e.setdefault('rx_calejo', {}); c[k] = c.get(k, 0) + 1
    parado = k == 'gelado' and _devolve(e)
    if k == 'pesado' and e.pop('rx_voa', None) and not _tem(e, 'voa'): e['tracos'] = list(e.get('tracos') or ()) + ['voa']
    if k == 'faminto': e.pop('rx_bebeu', None)
    if diz and e['estado'] == 'pe': _L().diz(S, '    ' + _g(e, TX.LARGA[k].format(n=e['nome'])) + (f": {parado} volta{'m' if ' e ' in parado else ''} a correr" if parado else ''))
    return True


def tira(S, e, estado, porque=''):
    """tira um estado (o daqui, ou o igual que a magia pôs); 'tudo': os doze, os da magia, os filetes, o veneno, as doses, o exposto e o amolecido (o que cai assim não ensina); 'ruim': o mesmo, menos os bons"""
    if not S.get('var'): return False
    s = e.get('est') or {}
    if estado not in ('tudo', 'ruim'):
        foi = _sai(S, e, estado); k = 'mudo' if estado == 'calado' else estado
        if k in ('preso', 'cego', 'lento', 'mudo') and s.pop(k, None): foi = True; _L().diz(S, '    ' + _g(e, TX.LARGA[estado].format(n=e['nome'])))
        if estado == 'fogo' and _fogo(e): _apaga(S, e); foi = True
        if estado == 'sangue' and _sangue(e): _estanca(e); foi = True
        if estado == 'veneno' and (e.get('veneno') or _doses(S, e)): e['veneno'] = None; _de_reacoes('limpa_doses', S, e); foi = True
        if estado == 'podridão' and e.pop('rx_podre', None) is not None: foi = True
        return foi
    foi = False
    for k in [k for k in list(e.get('rx') or {}) if estado == 'tudo' or k not in TX.BONS]: foi = _sai(S, e, k, ensina=False) or foi
    for k in [k for k in list(s) if estado == 'tudo' or k in ('preso', 'cego', 'lento', 'mudo', 'untado', 'olhado', 'no')]: foi = bool(s.pop(k)) or foi
    if e.get('filetes') or e.get('sangra') or e.get('veneno'): foi = True
    e['filetes'] = []; e['sangra'] = None; e.pop('queimando', None); e['veneno'] = None; _de_reacoes('limpa_doses', S, e); e.pop('rx_podre', None); e.pop('rx_racha', None)
    for k in ('exposto', 'amolecido'):
        if e.get(k, -1) >= S['r']: e[k] = S['r'] - 1; foi = True
    if foi and porque: _L().diz(S, f"    {porque}: nada fica em {e['nome']}")
    return foi


def _apaga(S, e):
    if not _fogo(e): return False
    e['filetes'] = [x for x in e['filetes'] if x[2] != 'fogo']
    if e.pop('queimando', None): e['sangra'] = None
    _L().diz(S, f"    o fogo morre em {e['nome']}"); return True


def _estanca(e):
    e['filetes'] = [x for x in e['filetes'] if x[2] == 'fogo']
    if not e.get('queimando'): e['sangra'] = None


def _guarda(S, e):
    """o sangue e o veneno do gelado param: saem do corpo para rx_guarda, inteiros, e voltam quando o gelo sai (o fogo não para)"""
    if not (_sangue(e) or e.get('veneno')): return
    g = e.setdefault('rx_guarda', dict(filetes=[], sangra=None, veneno=None)); g['filetes'] += [x for x in e['filetes'] if x[2] != 'fogo']; e['filetes'] = [x for x in e['filetes'] if x[2] == 'fogo']
    if e.get('sangra') and not e.get('queimando'): g['sangra'] = _junta(g['sangra'], e['sangra']); e['sangra'] = None
    if e.get('veneno'): g['veneno'] = _junta(g['veneno'], e['veneno']); e['veneno'] = None


def _junta(a, b): return list(b) if not a else list(a) if not b else [max(a[0], b[0]), max(a[1], b[1])]      # como o motor junta duas feridas que sangram


def _devolve(e):
    """devolve o que o gelo parava, e diz o que era ('' quando não havia nada)"""
    g = e.pop('rx_guarda', None)
    if not g: return ''
    e['filetes'] = g['filetes'] + (e.get('filetes') or [])      # inteiros: o teto de três filetes vale outra vez no próximo que abrir
    if g['sangra']:
        if e.get('sangra') and e.get('queimando'): e['filetes'].append([g['sangra'][0], g['sangra'][1], 'ferida', False])
        else: e['sangra'] = _junta(g['sangra'], e.get('sangra'))
    if g['veneno']: e['veneno'] = _junta(g['veneno'], e.get('veneno'))
    return ' e '.join([x for x, c in (('o sangue', g['filetes'] or g['sangra']), ('o veneno', g['veneno'])) if c])


def fim(S):
    """a luta fechou: o que o gelo guardava volta ANTES de o motor cobrar o veneno que sobra; quem descera volta a voar"""
    if not S.get('var'): return
    for e in S['L']:
        _devolve(e)
        if e.pop('rx_voa', None) and not _tem(e, 'voa'): e['tracos'] = list(e.get('tracos') or ()) + ['voa']


# ---------- a peça rachada e a névoa ----------
def racha(S, e, parte, rodadas=2):
    """a parte protege METADE por `rodadas`, contando esta (2: até o fim da seguinte); parte None: o corpo todo. Duas não somam; 99: até o fim da luta; 0: tira"""
    if not S.get('var'): return False
    k = parte or 'tudo'; r = e.setdefault('rx_racha', {})
    if not rodadas:
        if parte is None: r.clear()
        else: r.pop(k, None)
        if not r: e.pop('rx_racha')
        return True
    r[k] = max(r.get(k, -1), S['r'] + int(rodadas) - 1); _L()._conta(S, 'rx_racha'); return True


@G.em('luta.protecao', O)
def _racha_vale(prot, S, a, e, w, pc):
    r = e.get('rx_racha')
    if not r or pc is None: return None                      # o que está nu já não protege nada
    p = next((k for k, x in e['partes'].items() if x is pc), None)
    return prot * TX.RACHA_VALE if max(r.get('tudo', -1), r.get(p, -1)) >= S['r'] else None


def nevoa(S, x, casas, rodadas, fecha=False):
    """névoa na casa x e `casas` para cada lado, por `rodadas` contando esta. fecha: tiro e feitiço mirado não passam, em vez de só atrapalhar"""
    if not S.get('var'): return
    v = S.get('rx_nevoa')
    if v and v[2] >= S['r'] and v[3] and not fecha: return      # a névoa que fecha não se troca pela rala
    S['rx_nevoa'] = [int(x), int(casas), S['r'] + int(rodadas) - 1, bool(fecha)]
    for e in S['L']:
        if e['estado'] == 'pe' and (e.get('rx') or {}).get('marcado') and _na_nevoa(S, e['x']): _sai(S, e, 'marcado')


def _nv(S): v = S.get('rx_nevoa'); return v if v and v[2] >= S['r'] else None
def _na_nevoa(S, x): v = _nv(S); return bool(v) and abs(x - v[0]) <= v[1]


def _cruza(S, a, e):
    """entre a e e há névoa? (também se um deles está dentro)"""
    v = _nv(S)
    if not v or a is None or e is None: return False
    p, q = sorted((a['x'], e['x'])); return p <= v[0] + v[1] and q >= v[0] - v[1]


# ---------- as perguntas ----------
def nao_anda(S, f): return bool(S.get('var') and (_rx(S, f, 'preso') or _rx(S, f, 'enraizado')))
def anda_curto(S, f): return bool(S.get('var') and _rx(S, f, 'lento'))
def firme(S, e): return bool(S.get('var') and any(_rx(S, e, k) for k in ('preso', 'pesado', 'enraizado')))      # nada o derruba, empurra ou puxa
def sai_livre(S, f): return bool(S.get('var') and (_rx(S, f, 'lento') or _na_nevoa(S, f['x'])))      # sai sem dar as costas
def molhado(S, e): return bool(S.get('var') and _rx(S, e, 'encharcado'))


def _pontas(S, f):
    """as correntes que prendem f, dos dois lados: [(o outro, casas)]"""
    L = _L(); out = []
    q = _rx(S, f, 'ancorado')
    if q: out.append((L.por_nome(S, _quem(q)), q[2]))
    for o in S['L']:
        if o is not f and o['estado'] == 'pe' and (q := (o.get('rx') or {}).get('ancorado')) and q[2] < 99 and _quem(q) == f['nome'] and _rx(S, o, 'ancorado'): out.append((o, q[2]))
    return out


def pode_saltar(S, f, casa=None):
    """None, se f pode saltar (sumir, trocar de lugar) agora; senão o porquê. Quem dá salto pergunta aqui antes"""
    if not S.get('var'): return None
    if _pontas(S, f): return _g(f, 'ancorado: a corrente não deixa')
    if _rx(S, f, 'pesado'): return 'pesa demais para saltar'
    d = decreto(S)
    if d == 'ninguem_foge': return 'aqui ninguém foge, salta nem some'
    if d == 'pe_no_chao': return 'aqui ninguém muda de casa'
    try: import elementos
    except ModuleNotFoundError as e:
        if e.name != 'elementos': raise
        return None
    fn = getattr(elementos, 'fechado', None); q = fn(S, casa) if fn and casa is not None else None
    return (q if isinstance(q, str) else 'aquela casa está fechada') if q else None


def _veste(e, ess): return any(x[0] == ess for x in ((e.get('ess') or {}).get('veste') or ()))
def _metal(S, e): return any(p.get('material') in ('malha', 'placa') and _L().inteiro(S, p['item']) for p in e['partes'].values())
def _longe(S, f, a): return a is not None and _L().dist(f, a) >= 2


def _elo_longe(S, f):
    o = _L().por_nome(S, f.get('elo') or '') if isinstance(f.get('elo'), str) else None
    return bool(o) and (o['estado'] != 'pe' or _L().dist(f, o) > 6)


# o que cala o PODER da essência, como o código lê (f: quem a usa; a: quem apanha, ou, na veste, quem bate). A frase que se diz é a da tabela RESPOSTA (tabelas_materiais, área 1)
_CALA = {
    'fogo': lambda S, f, a: a and (esta(S, a, 'encharcado') or 'lama' in S['tempo']), 'gelo': lambda S, f, a: a and (_fogo(a) or _tem(a, 'ardente')) or 'calor' in S['tempo'],
    'raio': lambda S, f, a: a and (_veste(a, 'terra') or not _metal(S, a) and not esta(S, a, 'encharcado')), 'terra': lambda S, f, a: a and (_longe(S, f, a) or _tem(a, 'voa')),
    'vento': lambda S, f, a: esta(S, f, 'preso') or _rx(S, f, 'pesado') or _rx(S, f, 'enraizado'), 'peso': lambda S, f, a: not _tem(f, 'sem vida') and f['fol'] * 2 <= f['folmax'],
    'água': lambda S, f, a: a and _veste(a, 'sal') or 'calor' in S['tempo'], 'sal': lambda S, f, a: a and not _tem(a, 'sem vida') and not a['feridas'] and not _sangue(a),
    'luz': lambda S, f, a: 'neblina' in S['tempo'] or _na_nevoa(S, f['x']) or a and _na_nevoa(S, a['x']), 'sombra': lambda S, f, a: _iluminado(S, f) or a and _iluminado(S, a),
    'som': lambda S, f, a: a and (esta(S, a, 'calado') or a['chao'] and 'água' in S['tempo']), 'silêncio': lambda S, f, a: a and bool(a.get('bicho')),
    'vida': lambda S, f, a: _fogo(f) or esta(S, f, 'podridão'), 'podridão': lambda S, f, a: a and (_veste(a, 'sal') or _tem(a, 'sem vida')), 'tempo': lambda S, f, a: S['r'] > 6,
    'sorte': lambda S, f, a: a and (esta(S, a, 'preso') or a['estado'] != 'pe'), 'passagem': lambda S, f, a: bool(_pontas(S, f)) or esta(S, f, 'preso'), 'espinho': lambda S, f, a: _longe(S, f, a),
    'vazio': lambda S, f, a: a and not a.get('mana_max') and not a.get('encantos') and not _est(a, 'benzido') and not any(x.get('efeitos') for x in a.get('fontes') or ()), 'elo': lambda S, f, a: _elo_longe(S, f),
    'veneno': lambda S, f, a: a and (_tem(a, 'sem vida') or any(str(k).startswith('antídoto') for k in a.get('gastou') or ())), 'sangue': lambda S, f, a: a and any(_tem(a, t) for t in ('sem vida', 'ossos', 'imaterial')),
    'fome': lambda S, f, a: a and (_tem(a, 'sem vida') or a.get('bicho') in ('gárgula', 'golem')), 'mente': lambda S, f, a: a and (_tem(a, 'sem vida') or bool(_rx(S, a, 'confuso')) or bool(a.get('bicho') and _rx(S, a, 'faminto'))),
}


def _iluminado(S, e):
    """há luz nesta casa: a casa acesa (elementos), a marca de luz, a tocha colada"""
    ac = (S.get('el') or {}).get('acesa') or (); ac = [int(x) for x in ac] if isinstance(ac, (list, tuple, dict)) else []
    return e['x'] in ac or bool(_rx(S, e, 'marcado')) or any(o['estado'] == 'pe' and abs(o['x'] - e['x']) <= 1 and _de_reacoes('tem_fogo', S, o, senao=False) for o in S['L'])


def calada(S, f, ess, uso, alvo=None):
    """a frase curta da RESPOSTA (tabelas_materiais), se ela cala o PODER de `ess` em f agora; senão None. Não toca no defeito, não muda nada"""
    if not S.get('var') or ess not in _CALA: return None
    try: import tabelas_materiais
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return None
    R = getattr(tabelas_materiais, 'RESPOSTA', {}).get(ess)
    return R[2] if R and _CALA[ess](S, f, alvo) else None


# ---------- as reações ----------
def _terra(S, e): return _veste(e, 'terra') or bool(_rx(S, e, 'enraizado'))
def _outros(S, e, casas): return sorted((o for o in _L().de_pe(S) if o is not e and _L().dist(o, e) <= casas), key=lambda o: (_L().dist(o, e), o['nome']))
def _marcado_perto(S, e): return next((o for o in _outros(S, e, TX.CHAMARIZ_CASAS) if _rx(S, o, 'marcado')), None)
def _pulam(S, e, a=None):
    """para quem o raio pula de e: o molhado primeiro, depois o de ferro que está ombro a ombro com ele, depois os outros de ferro. Quem soltou o raio (a), só se estiver molhado"""
    c = [(o, bool(esta(S, o, 'encharcado'))) for o in _outros(S, e, TX.SALTO_CASAS) if not _terra(S, o)]
    return [o for o, _ in sorted(((o, m) for o, m in c if m or o is not a and _metal(S, o)), key=lambda x: (not x[1], x[0]['lado'] != e['lado']))][:TX.SALTO_N]
def _arde_preso(S, e): return next((k for k in ('preso', 'enraizado') if (q := _rx(S, e, k)) and _modo(q) in TX.QUEIMA), None)
def _filete_fogo(e): return max((x for x in e['filetes'] if x[2] == 'fogo'), key=lambda x: (x[0], x[1]), default=None)
def _duro_de_som(S, e, parte):
    pc = e['partes'].get(parte) if parte else e['partes'].get('tronco'); L = _L()
    return bool(_rx(S, e, 'gelado') or _tem(e, 'ossos') or pc and pc.get('material') == 'placa' and L.inteiro(S, pc['item']) or e.get('escudo') and L.inteiro(S, e['escudo']['item']))


def _a_favor(S, a, e):
    """quem está mais perto de e, para o lado que o vento de a sopra (até 2 casas; na mesma casa também)"""
    L = _L(); dx = 1 if e['x'] > a['x'] else -1 if e['x'] < a['x'] else L.frente(a)
    return next((o for o in _outros(S, e, 2) if (o['x'] - e['x']) * dx >= 0), None)


def _derruba(S, a, e): return not firme(S, e) and not e['chao'] and _L()._derruba(S, a, e)


# serve agora? (S, a, e, dano, parte): sem mudar nada (o robô também pergunta aqui)
_SERVE = {
    'chamariz': lambda S, a, e, d, p: d > 0 and _marcado_perto(S, e), 'salta': lambda S, a, e, d, p: d > 0 and esta(S, e, 'encharcado') and not _terra(S, e) and _pulam(S, e, a),
    'prende': lambda S, a, e, d, p: esta(S, e, 'encharcado'), 'trinca': lambda S, a, e, d, p: _rx(S, e, 'gelado'), 'derrete': lambda S, a, e, d, p: _rx(S, e, 'gelado'),
    'nevoa': lambda S, a, e, d, p: _rx(S, e, 'encharcado') and not _molhado(S, e), 'pega': lambda S, a, e, d, p: _est(e, 'untado') and not esta(S, e, 'encharcado'), 'estoura': lambda S, a, e, d, p: esta(S, e, 'veneno'), 'queima_raiz': lambda S, a, e, d, p: _arde_preso(S, e),
    'espalha': lambda S, a, e, d, p: (x := _filete_fogo(e)) and (x[1] <= 1 or _a_favor(S, a, e)), 'revela': lambda S, a, e, d, p: e.get('uni_some') or _de_reacoes('sombra_de', S, e),
    'limpa': lambda S, a, e, d, p: esta(S, e, 'veneno') or esta(S, e, 'podridão'), 'estilhaca': lambda S, a, e, d, p: _duro_de_som(S, e, p), 'nao_sai': lambda S, a, e, d, p: _rx(S, e, 'ancorado'),
    'afunda': lambda S, a, e, d, p: esta(S, e, 'encharcado') and ('água' in S['tempo'] and not esta(S, e, 'preso') or _derruba(S, a, e)), 'desnorteia': lambda S, a, e, d, p: esta(S, e, 'cego') and not _tem(e, 'sem vida'),
    'cobra': lambda S, a, e, d, p: esta(S, e, 'fogo') or esta(S, e, 'sangue') or e.get('veneno'),
}


def pronta(S, a, e, ess, dano=1, parte=None):
    """a reação que `ess`, vindo de a, faria em e agora, ou None (só olha)"""
    if not S.get('var') or e.get('rx_r') == S['r'] or e['estado'] != 'pe' and ess != 'raio': return None
    n = e.get('rx_n') or {}
    return next((k for k, R in REACOES.items() if R['toque'] == ess and k in _SERVE and n.get(k, 0) < TX.RX_LUTA and _SERVE[k](S, a, e, dano, parte)), None)


def _tira_pv(S, a, e, q, txt, queima=False):
    """o dano de uma reação: pela porta das únicas, com o teto dela, e sem disparar outra"""
    import unica_luta
    d = min(int(q), max(1, int(e['pvmax'] * (TX.RX_CHEFE if _duro(e) else TX.RX_TETO)))); era = S.get('rx_dentro'); S['rx_dentro'] = True
    try: return unica_luta._fere(S, a, e, d, txt, queima)
    finally:
        if era is None: S.pop('rx_dentro', None)
        else: S['rx_dentro'] = era


def _r_chamariz(S, a, e, d, w, p): o = _marcado_perto(S, e); _sai(S, o, 'marcado'); _tira_pv(S, a, o, d * TX.CHAMARIZ, 'o raio corre para a luz')


def _r_salta(S, a, e, d, w, p):
    L = _pulam(S, e, a); _sai(S, e, 'encharcado'); _tira_pv(S, a, e, d * TX.SALTO_NELE, 'a água leva o raio pelo corpo todo')
    for o in L: _tira_pv(S, a, o, d * TX.SALTO, f"o raio pula de {e['nome']}")


def _desguarda(S, e, porque):
    """quem a reação apanhou desarrumado fica exposto por TX.DESGUARDA rodadas, contando esta"""
    if e['estado'] == 'pe': _L()._prazo(S, e, 'exposto', TX.DESGUARDA); _L().diz(S, '    ' + _g(e, f"{porque}, {e['nome']} fica exposto"))


def _r_prende(S, a, e, d, w, p):
    _sai(S, e, 'encharcado')
    if w is not None or not S.get('magia'): poe(S, e, 'preso', 1, a['nome'] + ':gelo'); _desguarda(S, e, 'com os pés no gelo')      # no feitiço, o COMBINA da magia já prende


def _r_trinca(S, a, e, d, w, p):
    L = _L(); _sai(S, e, 'gelado'); pc = e['partes'].get(p) if p else None; placa = bool(pc and pc.get('material') == 'placa' and L.inteiro(S, pc['item']))
    if p and not (pc and L.inteiro(S, pc['item'])) and not e.get('bicho'): L._prazo(S, e, 'exposto', 1); L.diz(S, _g(e, f"    o gelo estala na carne: {e['nome']} fica exposto"))
    else: racha(S, e, None if e.get('bicho') else p, 1 if placa else 2); L.diz(S, f"    o ferro gelado racha em {e['nome']}" + (f" ({L._parte(e, p)})" if p else '') + ': vale a metade')
    if placa: _tira_pv(S, a, e, e['pvmax'] * TX.TRINCA_FERE, 'a placa gelada entra na carne')
    if w is not None and w.get('item') in S['itens']: L._gasta(S, a, w, TX.TRINCA_DUR)


def _r_derrete(S, a, e, d, w, p):
    _sai(S, e, 'gelado'); _apaga(S, e)
    if p and (pc := e['partes'].get(p)) and _L().inteiro(S, pc['item']): racha(S, e, p, TX.DEGELO_RACHA); _L().diz(S, f"    do gelo ao fogo, a peça racha em {e['nome']} ({_L()._parte(e, p)})")
    poe(S, e, 'encharcado', TX.DEGELO, a['nome'])


def _r_nevoa(S, a, e, d, w, p): _sai(S, e, 'encharcado'); _apaga(S, e); nevoa(S, e['x'], 1, 2); _L().diz(S, f"    a água ferve em {e['nome']}: névoa na casa {e['x']} e nas do lado")


def _r_pega(S, a, e, d, w, p):
    L = _L(); e['est'].pop('untado', None); _fogo_do_golpe(e); q = max(1, int(e['pvmax'] * TX.AZEITE[0])); L._filete(S, e, q, TX.AZEITE[1], 'fogo'); L.diz(S, f"    o azeite pega em {e['nome']}, e respinga")
    for o in _outros(S, e, 1):
        if not esta(S, o, 'encharcado') and not _tem(o, 'imaterial'): TX.AZEITE_PINGA and L._filete(S, o, max(1, int(q * TX.AZEITE_PINGA)), 1, 'fogo')


def _r_estoura(S, a, e, d, w, p):
    v = e.get('veneno'); q = (v[0] * v[1] if v else 0) + _doses(S, e); e['veneno'] = None; _de_reacoes('limpa_doses', S, e); _fogo_do_golpe(e); cegos = _outros(S, e, 1)
    _tira_pv(S, a, e, q * TX.ESTOURO, 'o veneno estoura', True)
    for o in cegos: poe(S, o, 'cego', 1, a['nome'])


def _r_queima_raiz(S, a, e, d, w, p): _sai(S, e, _arde_preso(S, e)); _fila_fogo(S, e)
def _fila_fogo(S, e):
    if e['estado'] == 'pe' and not esta(S, e, 'encharcado'): _L()._filete(S, e, max(1, int(e['pvmax'] * TX.TEIA_FOGO[0])), TX.TEIA_FOGO[1], 'fogo')


def _r_espalha(S, a, e, d, w, p):
    L = _L(); x = _filete_fogo(e); o = _a_favor(S, a, e)
    if x[1] <= 1: e['filetes'].remove(x); L.diz(S, f"    o vento apaga o fogo em {e['nome']}"); return
    if esta(S, o, 'encharcado'): L.diz(S, f"    o vento leva o fogo a {o['nome']}, e ele morre na água"); return
    L._filete(S, o, max(1, int(x[0] / 2)), x[1], 'fogo'); L.diz(S, f"    o vento leva o fogo de {e['nome']} a {o['nome']}")


def _r_revela(S, a, e, d, w, p): e.pop('uni_some', None); _de_reacoes('apaga_sombra', S, e); _L().diz(S, f"    a luz acha {e['nome']}"); poe(S, e, 'marcado', TX.REVELA, a['nome']); _desguarda(S, e, 'apanhado ali')


def _r_limpa(S, a, e, d, w, p): e['veneno'] = None; _de_reacoes('limpa_doses', S, e); e.pop('rx_podre', None); e['rx_arde'] = e.get('turnos_n', 0) + TX.ARDE_TURNOS; _L().diz(S, f"    o sal limpa a ferida de {e['nome']}, e arde")


def _r_estilhaca(S, a, e, d, w, p):
    L = _L(); pc = e['partes'].get(p) if p else e['partes'].get('tronco'); L.diz(S, f"    o som estala em {e['nome']}")
    if e.get('bicho') or _tem(e, 'ossos') or _rx(S, e, 'gelado'): _sai(S, e, 'gelado'); racha(S, e, None if e.get('bicho') or _tem(e, 'ossos') else p)
    if not e.get('bicho'):
        if p and pc and pc.get('material') == 'placa' and L.inteiro(S, pc['item']): racha(S, e, p, TX.SOM_RACHA); L.diz(S, f"    a placa racha em {e['nome']} ({L._parte(e, p)})")
        if pc and pc.get('material') == 'placa' and L.inteiro(S, pc['item']): L._gasta_armadura(S, e, pc['nome'], pc['item'], TX.SOM_DUR)
        if e.get('escudo') and L.inteiro(S, e['escudo']['item']): L._gasta_armadura(S, e, e['escudo']['nome'], e['escudo']['item'], TX.SOM_DUR)
    S['rx_barulho'] = S.get('rx_barulho', 0) + 1
    for o in S['L']:
        if o.get('dorme'): o['dorme'] = False; o['perde_turno'] = False; L.diz(S, f"    o estrondo acorda {o['nome']}")


def _r_nao_sai(S, a, e, d, w, p): q = _rx(S, e, 'ancorado'); o = _quem(q); _sai(S, e, 'ancorado'); poe(S, e, 'preso', 1, o + ':ferro'); _L().diz(S, f"    o salto de {e['nome']} acaba na ponta da corrente, e ela arrebenta"); _desguarda(S, e, 'com o tranco')


def _r_afunda(S, a, e, d, w, p):
    _sai(S, e, 'encharcado')
    if 'água' in S['tempo'] and not esta(S, e, 'preso'): poe(S, e, 'preso', 1, a['nome'])
    else: e['chao'] = True; e['fol'] = max(0, e['fol'] - TX.FUNDO_FOL); _L().diz(S, f"    o peso leva {e['nome']} ao chão, e tira {TX.FUNDO_FOL} de fôlego")


def _r_desnorteia(S, a, e, d, w, p): tira(S, e, 'cego'); poe(S, e, 'confuso', 1, a['nome'])


def _r_cobra(S, a, e, d, w, p):
    c = [(x[0] * x[1], x) for x in e['filetes']] + ([(e['sangra'][0] * e['sangra'][1], 'sangra')] if e.get('sangra') else []) + ([(e['veneno'][0] * e['veneno'][1], 'veneno')] if e.get('veneno') else [])
    q, x = max(c, key=lambda y: y[0])
    if x == 'sangra': e['sangra'] = None; e.pop('queimando', None)
    elif x == 'veneno': e['veneno'] = None
    else: e['filetes'].remove(x)
    _tira_pv(S, a, e, q * TX.COBRA, 'a conta vence toda agora')


_FAZ = {k[3:]: v for k, v in list(globals().items()) if k.startswith('_r_')}


def _fogo_do_golpe(e):
    """a reação gastou o fogo deste golpe: o filete que ele acabou de abrir não fica (é o último da lista, com o prazo inteiro)"""
    import tabelas_efeitos as TE
    if e['filetes'] and e['filetes'][-1][2] == 'fogo' and e['filetes'][-1][1] >= TE.BRASA[1]: e['filetes'].pop()


def _aconteceu(S, e, k, ess=None):
    e['rx_r'] = S['r']; n = e.setdefault('rx_n', {}); n[k] = n.get(k, 0) + 1; v = S.setdefault('rx_vistas', {}); v[k] = v.get(k, 0) + 1; L = _L(); L._conta(S, 'rx_' + k); L._conta(S, 'rx_reacoes')
    if ess: S['rx_foi'] = [e['nome'], ess]


def toca(S, a, e, ess, dano=0, w=None, parte=None):
    """a essência `ess`, de a, tocou e. Se há reação, acontece e volta a chave dela; senão None (e quem chamou põe o estado dele), e sai de e o estado que ela tira.
    w: a arma, no golpe (golpe que não feriu não toca); sem ela, é feitiço, braseiro, poço. ess também pode ser 'impacto'"""
    if not S.get('var') or S.get('rx_dentro') or w is not None and dano <= 0: return None
    if w is not None and ess in ('fogo', 'raio') and e['chao'] and ('água' in S['tempo'] or 'lama' in S['tempo']): _fogo_do_golpe(e) if ess == 'fogo' else None; return None      # caído na água ou na lama: não o acham
    k = pronta(S, a, e, ess, dano, parte); molhado_ = ess == 'fogo' and esta(S, e, 'encharcado')
    if k:
        era = {x: q for x, q in (e.get('rx') or {}).items() if ess in ESTADOS[x]['sai']}; gasta = k not in ('espalha', 'estilhaca') or bool(_rx(S, e, 'gelado')); _aconteceu(S, e, k, ess if gasta else None); _L().diz(S, f"    · {REACOES[k]['nome']} ·"); _FAZ[k](S, a, e, dano, w, parte)      # rx_foi: só a reação que gasta algo cala a fraqueza do bicho neste golpe (o som no osso e na pedra não gasta nada)
        for x, q in era.items():
            if (e.get('rx') or {}).get(x) is q: _sai(S, e, x)      # e o que esta essência desfaz sai do mesmo jeito (o que a reação acabou de pôr, fica)
        return k
    if e['estado'] != 'pe': return None
    if molhado_: _apaga(S, e)                                # na chuva não há névoa: o fogo só morre
    for x in [x for x in list(e.get('rx') or {}) if ess in ESTADOS[x]['sai']]: _sai(S, e, x)
    if ess == 'fogo' and (x := _arde_preso(S, e)): _sai(S, e, x)
    return None


def _toques(a, w):
    """as essências que este golpe leva: a de maior nível primeiro, o impacto por último"""
    ef = w.get('efeitos') or {}; out = [x[0] for x in sorted(w.get('ess') or (), key=lambda x: -x[1])]
    if ef.get('brasa') or w.get('golpe') == 'sopro' and not w.get('elem') or _tem(a, 'ardente') and not w['distancia'] or _est(a, 'acesa'): out.append('fogo')
    if w.get('elem'): out.append(w['elem'])
    if ef.get('luz'): out.append('luz')
    if w.get('golpe') == 'impacto': out.append(TX.IMPACTO)
    return list(dict.fromkeys(out))


@G.em('luta.golpeou', O)
def _golpeou(S, a, e, w, dano, parte):
    S.pop('rx_foi', None)
    if _rx(S, a, 'pesado') and not w.get('area'): a['fol'] -= 1
    _fecha_maos(S, e); _levanta_mao(S, e) if e.get('rx_maos') else None
    if dano <= 0: return
    _sai(S, e, 'confuso')                                    # a dor o traz de volta (antes do toque: o que o golpe põe agora fica)
    t_ = _toques(a, w)
    if a.get('fa_flecha') or a.get('fa_bainha'):      # (variedade) a flecha de nome e a bainha: UMA essência, no lugar da da arma
        import forja_outros
        if (v_ := forja_outros.do_golpe(S, a, w)): t_ = [v_[0]]
    for ess in t_:      # (variedade)
        if toca(S, a, e, ess, dano, w, parte): break
    if _rx(S, e, 'gelado'): _guarda(S, e)


@G.em('luta.errou', O)
def _errou(S, a, e, w):
    if _rx(S, a, 'pesado') and not w.get('area'): a['fol'] -= 1
    if w.get('rx_corpo') and (S.get('gv') or {}).get('aparado'): toca(S, a, e, w['rx_corpo'], 1, None, 'tronco')      # o escudo apara o ferro, e não o corpo que vem atrás: no molhado, o empurrão leva; no ferro gelado, o peito racha


@G.em('luta.feiticou', O)
def _feiticou(S, a, e, dano, k, elem):
    if S.get('rx_dentro'): return
    _fecha_maos(S, e); _levanta_mao(S, e) if e.get('rx_maos') else None
    _sai(S, e, 'confuso')
    if elem and not toca(S, a, e, elem, dano) and elem == 'gelo' and e['estado'] == 'pe': poe(S, e, 'gelado', ESTADOS['gelado']['dura'], a['nome'])      # o frio que feriu e não achou água cobre o ferro
    if _rx(S, e, 'gelado'): _guarda(S, e)


@G.em('luta.lancou', O)
def _lancou(S, f, k, alvo):
    """o feitiço que não fere também toca: a rajada é vento, o clarão é luz"""
    import tabelas_magia as TM
    if alvo is None or alvo is f: return
    sp = TM.FEITICOS.get(k) or {}; ess = TX.FEITICO_TOCA.get(_M()._b(k)) or sp.get('elem')
    if ess == 'vento' and S.pop('rx_nevoa', None): _L().diz(S, '    o vento leva a névoa')
    if not ess or sp.get('dado'): return
    for e in ([o for o in _L().de_pe(S, alvo['lado']) if o['x'] == alvo['x']] if sp.get('todos') else [alvo]): toca(S, f, e, ess)


# ---------- os estados no turno ----------
@G.em('luta.turno', O)
def _turno(S, f):
    L = _L(); tinha = list(f.get('rx') or {})
    if f.get('rx_fim'): f['acuado'] = False
    for k in tinha:
        if (f.get('rx') or {}).get(k) and not _rx(S, f, k): _sai(S, f, k)
    _fecha_maos(S, f)
    if f.get('rx_maos') and not esta(S, f, 'calado'):
        f.pop('rx_maos')                                     # (que a voz voltou, a saída do `calado` já disse)
        if L.sem_prisao(L.inimigos(S, f)): f['sem_arma'] = False; S['ordens'].pop(f['nome'], None) if (S['ordens'].get(f['nome']) or {}).get('acao') == 'render' else None; L.diz(S, f"    e não há a quem se render: {f['nome']} apanha a arma"); return
        L._rende(S, f, 'a voz voltou'); return
    if not f.get('rx'): return
    if _rx(S, f, 'gelado'): f['reac'] = 0; _guarda(S, f)
    q = _rx(S, f, 'faminto')
    if q:
        o = L.por_nome(S, _quem(q))
        if o and o is not f and o['estado'] == 'pe' and L.dist(o, f) <= TX.FOME_CASAS and 0 < f['fol'] < f['folmax'] and not _tem(f, 'sem vida'):
            f['fol'] -= 1; o['fol'] = min(o['folmax'], o['fol'] + 1); L.diz(S, _g(f, f"  a fome de {f['nome']} dá o fôlego dele° a {o['nome']}")); L._conta(S, 'rx_fome')
    if _rx(S, f, 'confuso'): _bate_no_perto(S, f)


def _bate_no_perto(S, f):
    """o confuso perde 1 ação e acerta quem estiver mais perto, de qualquer lado: metade do golpe médio, sem dado"""
    import unica_luta
    L = _L(); w = L.arma_de(S, f); alc = max(1, w['alcance']); perto = [o for o in L.de_pe(S) if o is not f and L.dist(o, f) <= alc]
    if L._pode_perder(f) and f['fol'] > 1: f['atordoado'] = max(1, f['atordoado'])      # quem está sem fôlego já só tem uma ação
    if not perto: L.diz(S, f"  {f['nome']} golpeia o vento"); return
    e = min(perto, key=lambda o: (L.dist(o, f), o['nome'] != f.get('agressor'), o['nome'])); L._conta(S, 'rx_no_perto')
    unica_luta._fere(S, f, e, max(1, unica_luta._medio(S, f, e, w) / 2), f"{f['nome']} não sabe quem é quem")


@G.em('luta.fecha_rodada', O)
def _fecha(S):
    L = _L()
    for f in L.de_pe(S):
        if not S.get('magia') and _est(f, 'untado'): f['est']['untado'] -= 1; f['est']['untado'] > 0 or f['est'].pop('untado')      # sem magia na luta, o prazo do azeite se conta aqui
        if f.get('medo_fontes') and any(esta(S, f, k) for k in ('cego', 'calado', 'confuso')): f['medo_fontes'] = {}; L._conta(S, 'rx_sem_medo')      # não vê, não ouve, não entende o que apavora
        if f.get('veneno') and _sangue(f) and f.get('rx_r') != S['r'] and (f.get('rx_n') or {}).get('lava', 0) < TX.RX_LUTA:
            _aconteceu(S, f, 'lava'); f['veneno'][1] -= 1; L.diz(S, f"  · {REACOES['lava']['nome']} · em {f['nome']}: menos uma rodada de veneno")
            if f['veneno'][1] <= 0: f['veneno'] = None
        r = f.get('rx_racha')
        if r:
            for k in [k for k, v in r.items() if v <= S['r']]: r.pop(k)
            if not r: f.pop('rx_racha')
    if S.get('rx_nevoa') and S['rx_nevoa'][2] <= S['r']: S.pop('rx_nevoa'); L.diz(S, '  a névoa se abre')


@G.em('luta.caiu', O)
def _caiu(S, e):
    L = _L()
    for k in list(e.get('rx') or {}): _sai(S, e, k, ensina=False, diz=False)
    e.pop('rx_maos', None)
    for o in S['L']:
        q = (o.get('rx') or {}).get('ancorado')
        if q and _quem(q) == e['nome']: _sai(S, o, 'ancorado')
    a = L.por_nome(S, e.get('agressor') or '')
    if a is not None and a is not e and a['estado'] == 'pe' and _rx(S, a, 'faminto'): a['fol'] = a['folmax']; _sai(S, a, 'faminto', diz=False); L.diz(S, f"    {a['nome']} mata a fome em {e['nome']}: o fôlego enche")


# ---------- os números que o estado mexe ----------
def _escuro_pesa(S, a, w):
    """o escuro pesa mesmo neste golpe? (quem já vê nele não ganha outra vez)"""
    L = _L(); return not (_tem(a, 'noturno') or _tem(a, 'vê no escuro') or L._luz(S, a, w) or L._raro(a) == 'olho_gato' or S.get('lenda') and L._ld(a, 'noite') or S.get('magia') and _M()._minha_sombra(S, a))


@G.em('luta.fixo', O)
def _fixo(S, f, qual, w, alvo):
    if qual != 'acerto' or not isinstance(w, dict): return 0
    import tabelas as T, tabelas_magia as TM
    tiro = bool(w.get('distancia')); v = 0; q = 'tiro' if tiro else 'acerto'
    if _rx(S, f, 'cego') and not _est(f, 'cego'): v += TM.ESTADOS['cego']['tiro' if tiro else 'golpe']
    if tiro and _rx(S, f, 'encharcado'): v += TX.TIRO_MOLHADO
    if alvo is None: return v
    if tiro and _cruza(S, f, alvo): v += TX.NEVOA_TIRO
    if not tiro and TX.IMPACTO in (w.get('golpe'), w.get('rx_corpo')) and _rx(S, alvo, 'gelado'): v += TX.GELADO_ACERTO
    m = _rx(S, alvo, 'marcado')
    if m or _rx(S, f, 'marcado'):
        for k in S['tempo']:
            if k == 'escuro' and _escuro_pesa(S, f, w) or k == 'neblina' and m: v -= T.TEMPO[k].get(q, 0)
    if m and tiro and S['lugar'].get('cobertura') == alvo['lado']: v -= T.COBERTURA
    return v


@G.em('luta.pilha', O)
def _pilha(S, a, e, w): return TX.PESADO_MAIS if _rx(S, a, 'pesado') and not w.get('distancia') and not w.get('area') else 0


@G.em('luta.dano', O)
def _dano(dano, S, a, e, w):
    v = _nv(S)
    if v and v[3] and w.get('distancia') and _cruza(S, a, e) and dano > 0: _L().diz(S, '    a névoa engole o tiro'); return 0


@G.em('luta.feitico', O)
def _feitico(dano, S, a, e, k, elem):
    import tabelas_magia as TM
    if _rx(S, e, 'enraizado') and (TM.FEITICOS.get(k) or {}).get('tipo') == 'area': return int(dano * (1 + TX.FINCADO_AREA))


@G.em('luta.cura', O)
def _cura(g, S, e, de, tipo, k): return int(g * TX.ARDE_CURA) if e.get('rx_arde', -1) >= e.get('turnos_n', 0) else None


# ---------- o que o estado proíbe ----------
@G.em('luta.vai_lancar', O)
def _vai_lancar(S, f, k, alvo):
    import tabelas_magia as TM
    if esta(S, f, 'calado'): return 'está sem voz'
    v = _nv(S)
    if v and v[3] and alvo is not None and alvo is not f and _cruza(S, f, alvo): return 'a névoa engole a mira'
    if (TM.FEITICOS.get(k) or {}).get('tipo') == 'salto': return pode_saltar(S, f)


@G.em('luta.recusa', O)
def _recusa(S, f, ac):
    if _maos(S, f) and ac[0] not in ('espera', 'fugir'): return f"{f['nome']} está de mãos abertas"
    if ac[0] == 'fugir' and nao_anda(S, f): return _g(f, f"{f['nome']} está {'preso' if _rx(S, f, 'preso') else 'fincado'}: não foge")
    if _rx(S, f, 'calado') and (ac[0] in ('animar', 'dobrar') or ac[:2] == ('hab', 'brado')): return f"{f['nome']} está sem voz"
    if ac[0] == 'bebe' and len(ac) > 1 and str(ac[1]).startswith('antídoto') and (len(ac) < 3 or ac[2] in (None, f['nome'])) and (f.get('rx_guarda') or {}).get('veneno'): return f"o veneno de {f['nome']} está parado no gelo: o antídoto espera"


@G.em('luta.barra', O)
def _barra(S, f, nx):
    if nao_anda(S, f): return True                           # nem por vontade, nem levado
    for o, casas in _pontas(S, f):
        if casas < 99 and abs(nx - o['x']) > max(casas, abs(f['x'] - o['x'])): return True
    return not _tem(f, 'voa') and any(e['x'] == nx and (e.get('rx') or {}).get('enraizado') and _rx(S, e, 'enraizado') for e in _L().inimigos(S, f))


# ---------- quem não tem voz para se render ----------
def _maos(S, f):
    """ele está de mãos abertas, à espera da voz? (quem o jogador comanda deixa de estar quando recebe outra ordem, e fecha as mãos no começo do turno dele). Só responde: é pergunta de tela"""
    return bool(f.get('rx_maos')) and (not f.get('controla') or (S['ordens'].get(f['nome']) or {}).get('acao', 'render') == 'render')      # (sem ordem nenhuma, porque um decreto as guardou, continua como estava)


def _fecha_maos(S, f):
    """veio outra ordem: já não se entrega. A arma está no chão, e apanhá-la é a ação de sempre; e quem viu não acredita outra vez"""
    if f.get('rx_maos') and not _maos(S, f): f.pop('rx_maos'); f['rx_traiu'] = True; _L().diz(S, f"  {f['nome']} fecha as mãos: já não se entrega")


def _poupa(S, f):
    """quem é gente não bate em quem abriu as mãos; o bicho e o morto não sabem o que isso quer dizer"""
    return not _L().sem_prisao([f])


def _entregues(S, f): return [e for e in _L().inimigos(S, f) if _maos(S, e) and not e.get('rx_traiu')] if _poupa(S, f) else []


def _como_rendido(S, f, al, pagou):
    """a escolha de f como se os de mãos abertas já fossem prisioneiros: quem ele acerta, aonde vai e em quem lança. Só há esses de pé: espera a voz voltar"""
    L = _L()
    if len(al) == len(L.inimigos(S, f)): return ('espera',)
    for e in al: e['estado'] = 'rendido'
    try: return L._decide(S, f, pagou)
    finally:
        for e in al: e['estado'] = 'pe'


@G.em('luta.quebra', O)
def _quebra(S, f, rende):
    if f.get('rx_fim') and not f.get('controla'): return 'fica'      # (quem o jogador comanda só passa por aqui com a ordem `render`: a escolha é dele, outra vez)
    if not esta(S, f, 'calado') or not rende: return None
    if not f.get('rx_maos'): f['rx_maos'] = True; f['sem_arma'] = True; _L().diz(S, f"    {f['nome']} larga a arma e abre as mãos; não sai som"); _L()._conta(S, 'rx_maos')
    return 'fica'


def ao_render(S, f):
    """a ordem `render` de quem está sem voz: o que vai acontecer (a tela o diz na hora em que a ordem é dada), ou None"""
    if not esta(S, f, 'calado'): return None
    ini = _L().inimigos(S, f); fera = [e['nome'] for e in ini if not _poupa(S, e)]; ve = 'já fechou as mãos uma vez, e ninguém acredita: batem ' + _g(f, 'nele°') + ' como em qualquer outra pessoa' if f.get('rx_traiu') else (', '.join(fera) + (' não sabe' if len(fera) == 1 else ' não sabem') + ' o que são mãos abertas, e ' + ('bate' if len(fera) == 1 else 'batem') + ('; gente vai noutro' if len(fera) < len(ini) else '')) if fera else 'gente vai noutro alvo e deixa quem abriu as mãos em paz; o golpe perdido e o que pega em roda ainda acertam'
    return f"{f['nome']} está sem voz e não tem como dizer que se rende: larga a arma, abre as mãos e espera. Rende-se quando a voz voltar, se até lá ninguém bater {_g(f, 'nele°')} ({ve})"


def _levanta_mao(S, f):
    """bateram em quem se entregava: apanha a arma e não se entrega mais (quem o jogador comanda apanha a arma, e a luta pergunta de novo)"""
    f.pop('rx_maos', None)
    if f['estado'] != 'pe': return
    if f.get('controla'):
        f['sem_arma'] = False; m = _g(f, f"{f['nome']} abriu as mãos e bateram nele°: apanhou a arma"); _L().diz(S, f'    {m}')
        if (S['ordens'].get(f['nome']) or {}).get('acao') == 'render': S['ordens'][f['nome']] = dict(acao='segurar')
        _L()._para(S, f, m + ' (segura até nova ordem)', so_controlado=True); return
    f['sem_arma'] = False; f['rx_fim'] = True; f['acuado'] = False; _L().diz(S, f"    {f['nome']} apanha a arma: agora vai até o fim")


# ---------- a ordem `soltar` ----------
def _tem_fogo(S, f):
    w = _L().arma_de(S, f); return bool('fogo' in _toques(f, w) or _de_reacoes('tem_fogo', S, f, senao=False))


def _laco(S, f, a):
    """o estado que `soltar` tira de `a` agora, pela mão de f: (estado, None), ou (None, o porquê)"""
    r = [k for k in TX.SOLTA if _rx(S, a, k)]; so = None
    for k in r:
        if k in ('marcado', 'enraizado') and len(r) > 1 and any(x not in ('marcado', 'enraizado') for x in r): continue
        if f is a and (k in TX.SO_COM_AJUDA or k == 'preso' and _modo(_rx(S, a, k)) == 'ferro'): so = k; continue
        return k, None
    return None, (_g(a, f"{a['nome']} não se solta {'disso' if so == 'confuso' else 'do ferro'} sozinho: alguém ao lado, sim") if so else f"não há o que soltar em {a['nome']}")


def _com_fogo(S, a):
    """o que o fogo solta ou fecha em `a`: a reação, ou None"""
    return 'queima_raiz' if _arde_preso(S, a) else 'cauteriza' if _sangue(a) or (g := a.get('rx_guarda')) and (g['filetes'] or g['sangra']) else None


@G.em('luta.ordem', O)
def _ordem(S, f, txt):
    p = txt.split()
    if not p or p[0] != 'soltar': return None
    import sys
    L = _L(); p = p[1:]; fogo = p[-2:] == ['com', 'fogo']; p = p[:-2] if fogo else p; p = [x for x in p if x not in ('o', 'a', 'em')]; dito = ' '.join(p); limpo = lambda t: __import__('unicodedata').normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()
    meus = L.de_pe(S, f['lado']); a = f if not dito or limpo(dito) in ('eu', 'si') else next((o for o in meus if limpo(o['nome']) == limpo(dito)), None) or next((o for o in meus if limpo(o['nome']).startswith(limpo(dito))), None)
    if a is None: sys.exit(f'soltar quem? Do seu lado, de pé, não há "{dito}"')
    if a is not f and L.dist(a, f) > 1: sys.exit(f"{a['nome']} está longe: soltar pede estar ao lado")
    if fogo:
        if not _tem_fogo(S, f): sys.exit(f"{f['nome']} não tem fogo à mão (arma em brasa, tocha acesa, braseiro)")
        if not _com_fogo(S, a): sys.exit(f"o fogo não solta nem fecha nada em {a['nome']}")
        if a.get('rx_r') == S['r']: sys.exit(f"nesta rodada {a['nome']} já levou o que tinha de levar: na próxima")
    else:
        k, porque = _laco(S, f, a)
        if not k: sys.exit(porque)
    S['ordens'][f['nome']] = dict(acao='var', ac=['rx_soltar', a['nome'], fogo], diz='soltar' + ('' if a is f else ' ' + a['nome']) + (' com fogo' if fogo else ''))
    return ''


_VERBO = ('jogar', 'por', 'usar', 'atirar')
_COISA = {q: k for k, qs in {      # o nome inteiro da coisa, e só ele: `usar água benta` não é jogar o balde
    'balde': ('balde', 'balde de agua', 'balde com agua', 'balde cheio', 'agua', 'agua do balde'), 'gelo': ('gelo', 'gelo de poco', 'gelo de poco num saco', 'gelo do poco', 'saco', 'saco de gelo', 'saco com gelo'),
    'azeite': ('azeite', 'bilha', 'bilha de azeite', 'bilha com azeite', 'azeite da bilha'), 'tocha': ('tocha', 'tocha acesa'), 'corpo': ('corpo', 'corpo inteiro', 'corpo inteiro no golpe', 'peso', 'peso do corpo')}.items() for q in qs}
_ARTIGO = re.compile(r'^(?:o|a|os|as|um|uma|meu|minha|seu|sua)\s+')


@G.em('luta.ordem', O)
def _ordem_preparo(S, f, txt):
    """`jogar balde|gelo|azeite|tocha em ALVO` e `pôr o corpo em ALVO`: a mesma coisa que a gente do mundo faz sozinha, com o mesmo gasto"""
    limpo = lambda t: __import__('unicodedata').normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()
    p = txt.split()
    if len(p) < 2 or limpo(p[0]) not in _VERBO: return None
    t = ' '.join(p[1:]).replace(' no golpe', ''); que, _, em = re.sub(r'\s+(?:contra|sobre|no|na|nos|nas)\s+', ' em ', ' ' + t, count=1).partition(' em '); k = _COISA.get(_ARTIGO.sub('', limpo(que).strip()))
    if k is None: return None
    import sys
    L = _L(); ini = L.inimigos(S, f); em = re.sub(r'^(?:o|a|os|as)\s+', '', em.strip()); perto = [x for x in ini if L.dist(x, f) <= TX.PREPARA[k]['casas']]
    e = L._quem_e(ini, em) if em else perto[0] if len(perto) == 1 else None
    if em and e is None: sys.exit(f'não há "{em}" de pé do outro lado. De pé: ' + ', '.join(x['nome'] for x in ini))
    if (q := _nao_prepara(S, f, k, e)): sys.exit(f"{TX.PREPARA[k]['ordem']}: {q}")
    S['ordens'][f['nome']] = dict(acao='var', ac=['rx_prepara', k, e['nome'], _emenda(S, f, k, e)], diz=f"{TX.PREPARA[k]['ordem']} em {e['nome']}"); return ''      # (o último: o que a tela disse que ele emendava)


@G.em('luta.acao', O)
def _acao(S, f, ac):
    if ac[0] == 'rx_prepara': _faz_preparo(S, f, ac[1], _L().por_nome(S, ac[2]), (ac[3:] or [None])[0]); return True
    if ac[0] != 'rx_soltar': return False
    L = _L(); a = L.por_nome(S, ac[1]); fogo = len(ac) > 2 and ac[2]; em = f['nome'] if a is None or a is f else a['nome']
    if a is None or a['estado'] != 'pe' or L.dist(a, f) > 1: m = f"{ac[1]} já não está ao lado de {f['nome']}: não há quem soltar"; L.diz(S, '  ' + m); L._para(S, f, m, so_controlado=True); return True
    k = None
    if fogo:
        k = _com_fogo(S, a) if a.get('rx_r') != S['r'] and _tem_fogo(S, f) else None
        if k == 'cauteriza':
            L.diz(S, f"  {f['nome']} encosta o fogo na ferida" + ('' if a is f else f" de {a['nome']}")); _aconteceu(S, a, k, 'fogo'); _estanca(a)
            if a.get('rx_guarda'): a['rx_guarda'].update(filetes=[], sangra=None)
            _tira_pv(S, f, a, a['pvmax'] * TX.FERRO_PRECO, 'o ferro na ferida'); a['reac'] = 0; return True
        if k: L.diz(S, f"  {f['nome']} põe fogo no que prende {em}"); _aconteceu(S, a, k, 'fogo'); _FAZ[k](S, f, a, 0, None, None); return True
    else:
        k, _ = _laco(S, f, a)
        if k: L.diz(S, f"  {f['nome']} " + ('se solta' if a is f else f"solta {a['nome']}") + f" ({_g(a, ESTADOS[k]['nome'])})"); _sai(S, a, k, diz=False); L._conta(S, 'rx_soltou'); return True
    L.diz(S, f"  {f['nome']} não acha mais o que soltar em {em}"); return True


# ---------- quem o jogador não comanda ----------
def _de_longe(S, lado): return sum(1 for o in _L().de_pe(S, lado) if (o.get('arma') or {}).get('distancia'))
def _nevoa_ruim(S, f):
    """a névoa faz mal a quem atira: não se põe fogo no molhado quando os meus atiram tanto ou mais que os outros (e o fogo morre na água)"""
    meu, deles = _de_longe(S, f['lado']), _de_longe(S, _L().outro(f['lado'])); return meu >= deles


def _acaso(S, f, ess):
    """o aliado de f que um raio em cada alvo pegaria: f(alvo) → True se é tiro no pé"""
    if ess == 'fogo': return lambda e: pronta(S, f, e, 'fogo') == 'nevoa' and _nevoa_ruim(S, f)
    return ess == 'raio' and (lambda e: any(o['lado'] == f['lado'] for o in _pulam(S, e, f)) and esta(S, e, 'encharcado') or (o := _marcado_perto(S, e)) is not None and o['lado'] == f['lado']) or (lambda e: False)


@G.em('luta.alvo', O)
def _alvo(S, f, limpos):
    """quem leva um toque prefere o alvo já armado para ele; o que leva raio não o solta com um dos seus molhado e colado, nem o que leva fogo o gasta no molhado, se há outro"""
    t = _toques(f, _L().arma_de(S, f)); armados = [x for x in limpos if x[0].get('rx') or x[0].get('filetes') or x[0].get('veneno') or S['tempo']] if t else []
    if not armados: return None
    ruim = [_acaso(S, f, x) for x in ('raio', 'fogo') if x in t]; mal = lambda e: any(q(e) for q in ruim); bons = [x for x in armados if not mal(x[0]) and any((k := pronta(S, f, x[0], ess)) and k not in ('limpa', 'derrete', 'nevoa', 'estilhaca') for ess in t)]
    if bons: return min(bons, key=lambda x: x[0]['pv'] / x[0]['pvmax'])
    if ruim and (fora := [x for x in limpos if not mal(x[0])]) and len(fora) < len(limpos): return min(fora, key=lambda x: x[0]['pv'] / x[0]['pvmax'])


@G.em('luta.decide', O)
def _decide(S, f, pagou):
    L = _L()
    if f.get('rx_maos'): return ('espera',)
    if (al := _entregues(S, f)): return _como_rendido(S, f, al, pagou)
    if f['chao'] or f['fol'] <= 0 and not _tem(f, 'sem vida'): return None
    if f.get('bicho') and not _rx(S, f, 'preso'): return None      # o bicho só se debate para se soltar
    if _rx(S, f, 'preso') and not L.alvos(S, f, L.arma_de(S, f)) and _laco(S, f, f)[0]: return ('rx_soltar', f['nome'], False)
    if not f.get('bicho'):
        for o in L.de_pe(S, f['lado']):
            if o is f or not o.get('rx') or L.dist(o, f) > 1: continue
            q = _rx(S, o, 'preso')
            if _rx(S, o, 'confuso') or q and (_modo(q) == 'ferro' or not L.alvos(S, o, L.arma_de(S, o))):
                if _laco(S, f, o)[0] in ('confuso', 'preso'): return ('rx_soltar', o['nome'], False)
        if f.pop('rx_recua', None) and any(L.dist(e, f) <= 1 for e in L.inimigos(S, f)) and (ac := _um_passo_atras(S, f)): return ac      # molhou: sai de perto, que o raio pula
        if f.get('rx_leva') and (ac := _prepara(S, f)): return ac
    return _gela(S, f) or _encaixa(S, f) or _sem_raio(S, f) if S.get('magia') and f.get('feiticos') and not _est(f, 'mudo') else None


# ---------- armar de caso pensado (tabelas_estados_var.PREPARA): o que cada um leva, comandado ou não ----------
def _pesada(S, f): return bool(f.get('arma')) and not f['arma'].get('distancia') and not (_lancador(f) and _foco(S, f))      # quem luta de perto tem corpo para pôr no golpe; quem segura o foco, não
def _foco(S, f): return bool(f.get('focos') or f.get('foco'))
def _lancador(f):
    import tabelas_magia as TM
    return bool(f.get('mana_max')) and any((x := TM.FEITICOS.get(k) or {}).get('dado') or x.get('tipo') in ('dano', 'area', 'controle', 'empurra') for k in f.get('feiticos') or ())
def _elems(f): return {_M().elem_de(k) for k in f.get('feiticos') or ()}
def _golpe(S, f, e): import unica_luta; return unica_luta._medio(S, f, e)      # o golpe médio dele: o que se deixa de dar para armar
def _de_ferro(S, e): return _metal(S, e)
def _de_placa(S, e): return any(p.get('material') == 'placa' and _L().inteiro(S, p['item']) for p in e['partes'].values())


def _mania(g, outro, hoje):
    """o que deu nesta turma levar hoje, contra estes: um número que sai de quem são, com que armas, do dia e do bloco. Não é dado, e reabrir a mesma luta dá o mesmo; mas a mesma turma não leva sempre a mesma coisa"""
    import zlib; return zlib.crc32('|'.join([hoje] + [f"{f['nome']} {f['nivel']} {(f.get('arma') or {}).get('nome')}" for f in g] + sorted(e['nome'] for e in outro)).encode())


def _planos(S, g, maos, outro, lida):
    """o que este lado sabe armar contra estes: {o plano: [(quem leva, o quê)]}. Só entra o que tem com que se fechar, e no tempo que faz"""
    import tabelas_magia as TM
    lanc = [f for f in g if _lancador(f)]; mago = max(lanc, key=lambda f: (f['mana_max'], f['nivel']), default=None); fs = (mago or {}).get('feiticos') or (); el = _elems(mago) if mago else set()
    arde = any(_M().elem_de(k) == 'fogo' and (TM.FEITICOS.get(k) or {}).get('tipo') == 'dano' for k in fs); veneno = any((TM.FEITICOS.get(k) or {}).get('veneno') for k in fs)
    bate = [f for f in g if f is not mago and (f.get('arma') or {}).get('golpe') == TX.IMPACTO]; peso = [f for f in maos if _pesada(S, f)]; a = min(maos, key=lambda f: (f in bate, _pesada(S, f), max(_golpe(S, f, e) for e in outro))); b = next((f for f in maos if f is not a), a if mago else None)      # a coisa vai com quem não bate do jeito que aproveita; b fecha o que a armou (ao lado de quem lança, um só faz as duas)
    ferro = any(_de_ferro(S, e) for e in outro); nu = any(not _de_ferro(S, e) for e in outro); agua = all(_molhado(S, e) for e in outro); P = {}
    if ferro and (bate or peso): P['trinca'] = [(a, 'gelo')]      # o gelo vai com quem não tem o martelo (nem o corpo para pôr no golpe); não havendo outro, quem o tem joga e bate
    if agua:                                                 # chove, ou a luta é na água: o fogo morre, e o que segura e o que derruba valem mais
        if nu: P['prende'] = [(a, 'gelo')]
        if peso: P['afunda'] = []
        return P
    if {'raio', 'gelo'} & el: P['raio'] = [(f, 'balde') for f in maos]
    if arde: P['pega'] = [(a, 'azeite')]
    if veneno: P['estoura'] = [(a, 'tocha')]
    if b is None: return P
    if not arde: P['pega'] = [(a, 'azeite'), (b, 'tocha')]
    if ferro and not bate: P['derrete'] = [(a, 'gelo'), (b, 'tocha')]
    if not arde and not veneno:                              # ao lado de quem lança fogo, ou envenena, a água estragaria o que ele faz
        if nu: P['prende'] = [(b, 'balde'), (a, 'gelo')]
        if peso: P['afunda'] = [(a, 'balde')]
    return P


def leva_preparo(S, lida, hoje=''):
    """(ao abrir a luta do mundo) cada lado leva o que serve contra o outro, no tempo que faz, e entre o que serve, o que lhe deu hoje (_mania; hoje: o dia e o bloco); dos dois lados, comandado ou não: lida(f) → a palavra do ofício ('' se não se sabe). Sem dado.
    Na rua, sem quem lance e sem ninguém da estrada, só uma turma em cada TX.PREVENIDO sai de casa pronta para isso.
    Quem não tem ordem usa sozinho (_prepara); quem o jogador comanda, pela ordem `jogar COISA em ALVO` ou `pôr o corpo em ALVO`"""
    for lado in ('A', 'B'):
        g = [f for f in S['L'] if f['lado'] == lado and not f.get('bicho') and not _M().sem_vida(f)]; outro = [e for e in S['L'] if e['lado'] != lado]
        lanc = [f for f in g if _lancador(f)]; mago = max(lanc, key=lambda f: (f['mana_max'], f['nivel']), default=None); maos = [f for f in g if f['nivel'] >= TX.PREPARA_NIVEL and f is not mago]      # o de mais Mana fica atrás, com o feitiço; os outros é que preparam
        for f in maos:
            if _pesada(S, f): f['rx_leva'] = ['corpo']
        if not maos or not outro: continue
        P = _planos(S, g, maos, outro, lida); m = _mania(g, outro, hoje); estrada = sum(lida(f) in TX.DA_ESTRADA for f in maos) >= 2; agua = all(_molhado(S, e) for e in outro)
        if not lanc and not estrada and not agua and m // 64 % TX.PREVENIDO: continue
        w = TX.JEITO[('água', 'estrada na água')[estrada] if agua else 'estrada' if estrada else '']; c = [k for k in sorted(P) for _ in range(w.get(k, 1))] + [None] * (w[None] if P else 1); k = c[m % len(c)]
        if k is None: continue
        if k == 'afunda': [f.__setitem__('rx_corpo_ja', True) for f in maos if 'corpo' in (f.get('rx_leva') or ())]
        for f, c in P[k]:
            if c not in f.setdefault('rx_leva', []): f['rx_leva'].append(c)


def _da_tempo(S, f, o, e, tela=False):
    """o fecha o que f arma em e antes de e se mexer? f, se lhe sobra outra ação neste turno; um dos seus, se age depois de f e antes de e nesta rodada.
    tela: f ainda não está na vez dele. Se já agiu nesta rodada, ou ela ainda não começou, ninguém sabe quem age primeiro (_sorte), e vale"""
    if o is f: return tela or min(f.get('_ra', 2), f.get('_restam', 2)) >= 2
    if tela and _sorte(S, f): return True
    q = S['fila']; q = q[q.index(f['nome']) + 1:] if f['nome'] in q else q
    return o['nome'] in q and (e['nome'] not in q or q.index(o['nome']) < q.index(e['nome']))


def _sorte(S, f): return f['nome'] not in (S.get('fila') or ())      # (na tela) a ordem de agir da vez dele ainda não se rolou


def _aproveita(S, f, e, k, tela=False):
    """quem, do lado de f, aproveita já o que k arma em e: (quem, a reação), ou None. Sem isso, ninguém gasta a ação"""
    L = _L(); amigos = [o for o in L.de_pe(S, f['lado']) if not o['chao'] and _da_tempo(S, f, o, e, tela)]; perto = lambda o: L.dist(o, e) <= max(1, L.arma_de(S, o)['alcance'])
    if k == 'balde':
        raio = None if any(o is not f and L.dist(o, e) <= 1 and esta(S, o, 'encharcado') for o in amigos) else next((o for o in amigos if o is not f and {'raio', 'gelo'} & _elems(o) and o.get('mana', 0) >= 2 and not _est(o, 'mudo') and 1 < L.dist(o, e) <= 8), None)
        if raio: return raio, 'salta' if 'raio' in _elems(raio) else 'prende'
        o = None if _de_ferro(S, e) else next((o for o in amigos if 'gelo' in (o.get('rx_leva') or ()) and L.dist(o, e) <= 2 and any(perto(q) for q in amigos if q is not f or o is not f)), None)
        if o: return o, 'prende'
        o = next((o for o in amigos if 'corpo' in (o.get('rx_leva') or ()) and L.dist(o, e) <= TX.CASAS_FECHA and o['fol'] > 1 and not o.get('sem_arma')), None) if not e['chao'] and not firme(S, e) else None; return (o, 'afunda') if o else None
    if k == 'gelo' and not _de_ferro(S, e): return (f, 'prende') if pronta(S, f, e, 'gelo') == 'prende' and not esta(S, e, 'preso') and any(perto(o) for o in amigos) else None      # preso e aberto: só vale a ação se alguém ainda bate nele antes de ele agir
    if k == 'gelo': o = min((o for o in amigos if (_malha(S, o) or 'corpo' in (o.get('rx_leva') or ()) and o['fol'] > 1) and L.dist(o, e) <= TX.GELA_JOGA + max(1, L.arma_de(S, o)['alcance'])), key=lambda o: (not _malha(S, o), o is f, not perto(o)), default=None); o = o and (o, 'trinca') or next(((o, 'derrete') for o in amigos if 'tocha' in (o.get('rx_leva') or ()) and L.dist(o, e) <= TX.CASAS_FECHA and not _molhado(S, e)), None); return o
    if k == 'azeite': o = next((o for o in amigos if 'tocha' in (o.get('rx_leva') or ()) and L.dist(o, e) <= TX.CASAS_FECHA or 'fogo' in _elems(o) or 'fogo' in _toques(o, L.arma_de(S, o)) and perto(o)), None); return (o, 'pega') if o else None
    return None


def _malha(S, f): return _L().arma_de(S, f).get('golpe') == TX.IMPACTO
def _gelou(S, e): return bool(_rx(S, e, 'gelado')) and not e.get('bicho')      # no ferro gelado, o corpo atrás do golpe bate como um malho
def _do_gelo(S, f, e): return not _de_ferro(S, e) and any('gelo' in (o.get('rx_leva') or ()) and _L().dist(o, e) <= 2 for o in _L().de_pe(S, f['lado']))      # o molhado está à espera do gelo de um dos seus: o corpo o derrubaria antes


def _vale_na_chuva(S, f, e):
    """na chuva e na água todos estão molhados: só põe o corpo no golpe a turma que tem esse jeito (leva_preparo), quando um dos seus está colado no outro, para bater no caído, enquanto o outro ainda aguenta. Quem levou um balde foi molhado para isto"""
    L = _L(); return bool(f.get('rx_corpo_ja')) and e['pv'] > e['pvmax'] * TX.FUNDO_PV and any(o is not f and not o['chao'] and L.dist(o, e) <= 1 for o in L.de_pe(S, f['lado']))


def _prepara(S, f, so=None, alvo=None):
    """('rx_prepara', o quê, em quem): quem leva com que armar, e tem quem aproveite; e quem leva com que tocar, no que já está armado. `so`: só com esta coisa"""
    L = _L(); ini = [e for e in L.inimigos(S, f) if not _tem(e, 'imaterial') and (alvo is None or e is alvo)]
    for k in f['rx_leva'] if so is None else (so,):
        P = TX.PREPARA[k]; al = [e for e in ini if L.dist(e, f) <= P['casas'] and (e['pv'] > e['pvmax'] * 0.15 if k == 'corpo' else _golpe(S, f, e) < e['pv'] * (TX.ARMA_GOLPE if P.get('poe') else 1))]
        if k == 'corpo': al = [e for e in al if L.dist(e, f) <= 1 and not e['chao'] and not f.get('sem_arma') and f['fol'] > 1 and (not _malha(S, f) and pronta(S, f, e, TX.IMPACTO) == 'trinca' if _gelou(S, e) else pronta(S, f, e, 'peso') and not _do_gelo(S, f, e) and (_rx(S, e, 'encharcado') or _vale_na_chuva(S, f, e)))]
        elif k == 'tocha': al = [e for e in al if not esta(S, e, 'encharcado') and pronta(S, f, e, 'fogo') in ('pega', 'estoura', 'derrete')]
        else:
            est = P['poe'][0]; al = [e for e in al if not esta(S, e, est) and not _est(e, est) and not (e.get('rx_p') or {}).get(est) == S['r'] and _aproveita(S, f, e, k, so is not None)]
            if k == 'azeite': al = [e for e in al if not esta(S, e, 'encharcado') and not _fogo(e)]
        if al: return ('rx_prepara', k, min(al, key=lambda e: (e['pv'] / e['pvmax'], e['nome']))['nome'])
    return None


def _gastou(f, k): f['rx_leva'].remove(k); f['rx_leva'] or f.pop('rx_leva')


def _ate(k): n = TX.PREPARA[k]['casas']; return f"até {n} casa{'s' if n > 1 else ''}"


def _emenda(S, f, k, e):
    """o que f põe, no mesmo turno, em cima do que ele mesmo armou com k em e: a tocha no azeite ou no gelo, o corpo no ferro gelado ou no molhado, o gelo no molhado. None: fecha-se com o golpe, ou quem aproveita é outro dos seus, ou ninguém"""
    if not _prepara(S, f, k, e): return None      # ordem dada no que não se armaria (PV no fim, já ardendo): só a coisa dita se gasta
    q = _aproveita(S, f, e, k, True); x = q and q[0] is f and dict(prende='gelo', derrete='tocha', pega='tocha', trinca='corpo', afunda='corpo').get(q[1])
    return x if x and x != k and x in (f.get('rx_leva') or ()) and not (x == 'corpo' and (q[1] == 'trinca' and _malha(S, f) or _L().dist(f, e) > 1)) else None


def _nao_prepara(S, f, k, e):
    """por que f não arma k em e agora, ou None (a ordem de quem se comanda, e a hora de a fazer): o que se vê, sem contar o que reagiria"""
    L = _L(); P = TX.PREPARA[k]
    if k not in (f.get('rx_leva') or ()): return f"{f['nome']} não tem {P['nome']} à mão" if k != 'corpo' else f"{f['nome']} não põe mais o corpo num golpe nesta luta"
    if e is None or e['estado'] != 'pe': return 'em quem?' if e is None else f"{e['nome']} já não está de pé"
    if L.dist(e, f) > P['casas']: return f"{e['nome']} está longe ({_ate(k)})"
    if _tem(e, 'imaterial'): return f"não há corpo em {e['nome']} que isso pegue"
    if k == 'corpo':
        if f.get('sem_arma'): return f"{f['nome']} está sem a arma na mão"
        if f['fol'] <= 1: return f"{f['nome']} não tem fôlego para isso"
        return _g(e, f"{e['nome']} já está no chão") if e['chao'] else None if _gelou(S, e) else f"nada tira {e['nome']} do lugar" if firme(S, e) and ('água' not in S['tempo'] or esta(S, e, 'preso')) else None if esta(S, e, 'encharcado') else _g(e, f"{e['nome']} pisa no seco: o corpo só faz mais que o golpe de sempre se ele° estiver molhado, ou com o ferro gelado")
    if k in ('azeite', 'tocha') and esta(S, e, 'encharcado'): return _g(e, f"{e['nome']} está encharcado: " + ('o azeite escorre' if k == 'azeite' else 'a tocha morre nele°'))
    if k == 'tocha': return None
    est = P['poe'][0]; return f"{e['nome']} já está assim" if esta(S, e, est) or _est(e, est) or (e.get('rx_p') or {}).get(est) == S['r'] else None


def _faz_preparo(S, f, k, e, x=None):
    L = _L(); P = TX.PREPARA[k]; q = _nao_prepara(S, f, k, e)
    if q: m = f"{f['nome']} não faz o que ia fazer: {q}"; L.diz(S, '  ' + m); L._para(S, f, m, so_controlado=True); return      # o que ele levava fica com ele
    if k != 'corpo': _gastou(f, k)
    if x in (f.get('rx_leva') or ()) and L.dist(f, e) <= TX.PREPARA[x]['casas']:      # x: a emenda que a linha da mesa disse, na hora da ordem. O que ela não disse não se gasta (quem não tem ordem escolhe na vez dele)
        era = S['ordens'].get(f['nome'])
        if not era or era.get('acao') != 'var': S['ordens'][f['nome']] = dict(acao='var', ac=['rx_prepara', x, e['nome']], diz=f"{TX.PREPARA[x]['ordem']} em {e['nome']}", antes=era)
    L._conta(S, 'rx_faz_' + k); L.diz(S, '  ' + P['diz'].format(f=f['nome'], e=e['nome']))
    if k == 'corpo':                                         # é o golpe dele, com o corpo atrás: custa 1 de fôlego a mais, e só se gasta quando derruba, ou racha o ferro gelado
        w = L.arma_de(S, f); toque, r = (TX.IMPACTO, 'trinca') if _gelou(S, e) else ('peso', 'afunda'); n = (e.get('rx_n') or {}).get(r, 0); f['fol'] -= 1; L.golpe(S, f, e, dict(w, rx_corpo=toque, acerto=w['acerto'] + TX.CORPO_ACERTO, ess=[[toque, 9]] + list(w.get('ess') or ())))
        if (e.get('rx_n') or {}).get(r, 0) > n: _gastou(f, k)
        return
    if k == 'tocha':
        if not toca(S, f, e, 'fogo', 1) and e['estado'] == 'pe' and not esta(S, e, 'encharcado'): L._filete(S, e, max(1, int(e['pvmax'] * TX.TOCHA[0])), TX.TOCHA[1], 'fogo')
        return
    est, n = P['poe']
    if est == 'untado': e.setdefault('est', {})['untado'] = n; L.diz(S, '    ' + _g(e, f"{e['nome']} fica coberto de azeite: anda pouco, e o fogo pega nele° muito mais")); return
    if k == 'gelo' and not _de_ferro(S, e) and toca(S, f, e, 'gelo', 1): return      # no molhado sem ferro, a água é que gela, e o segura; em quem está de malha ou placa, gela o ferro
    poe(S, e, est, n, f['nome'])
    if k == 'balde' and any('raio' in _elems(o) for o in L.de_pe(S, f['lado'])): f['rx_recua'] = True


def _um_passo_atras(S, f):
    L = _L(); e = min(L.inimigos(S, f), key=lambda e: L.dist(e, f)); dx = -1 if e['x'] > f['x'] else 1
    return ('anda', dx, True, None) if not L._nao_anda(S, f) and not L._nao_recua(S, f) and L._livre(S, f, f['x'] + dx, True) else None


def _gela(S, f):
    """o lançador que tem gelo o manda no de ferro que um dos seus, de martelo ou maça, alcança já ou em um passo e meio: o trinco vale mais que o dano de outro feitiço.
    O gelo posto agora vale até o fim do próximo turno do gelado: quem bate costuma bater antes de ele passar.
    Não gela o que já está gelado, preso ou molhado, nem quem já trincou o que dava"""
    import tabelas as T, tabelas_magia as TM
    M, L = _M(), _L(); r = f.get('_restam', 0); ks = [k for k in f['feiticos'] if (sp := TM.FEITICOS.get(k)) and sp['tipo'] == 'dano' and sp.get('elem') == 'gelo' and f.get('mana', 0) >= M.custo_ja(S, f, k) and TM.ACOES[T.FEITICOS[k]['grau']] <= r]
    if not ks: return None
    bate = [o for o in L.de_pe(S, f['lado']) if o is not f and not o['chao'] and not o.get('sem_arma') and L.arma_de(S, o).get('golpe') == TX.IMPACTO]
    if not bate or any(_rx(S, e, 'gelado') and any(L.dist(o, e) <= max(1, L.arma_de(S, o)['alcance']) for o in bate) for e in L.inimigos(S, f)): return None      # um de cada vez: há um gelado à espera do martelo
    k = min(ks, key=lambda k: M.custo_ja(S, f, k)); al = [e for e in L.inimigos(S, f) if _de_placa(S, e) and L.dist(f, e) <= TM.FEITICOS[k]['alc'] and not any(esta(S, e, x) for x in ('gelado', 'encharcado', 'preso')) and not _tem(e, 'imaterial')
        and (e.get('rx_n') or {}).get('trinca', 0) < TX.RX_LUTA and e['pv'] > e['pvmax'] * TX.GELA_PV and any(L.dist(o, e) <= TX.GELA_CHEGA + max(1, L.arma_de(S, o)['alcance']) for o in bate)]
    if not al: return None
    if f.get('rx_gelou') == S['r']: return None      # um por rodada: o resto da vez, o feitiço que mais fere
    f['rx_gelou'] = S['r']; L._conta(S, 'rx_gela'); return ('lanca', k, min(al, key=lambda e: (e['pv'] / e['pvmax'], e['nome']))['nome'], None, {})


def _encaixa(S, f):
    """o lançador que tem, para um deles que já está armado, o elemento que faz a reação, e o alcança: esse feitiço antes dos outros (o molhado e o estilhaço, o untado e o fogo). Uma vez por rodada; nunca onde a reação volta nos seus"""
    import tabelas as T, tabelas_magia as TM
    if f.get('rx_encaixou') == S['r'] or not (S['tempo'] or any(o.get('rx') or o.get('est') or o.get('filetes') or o.get('veneno') for o in S['L'])): return None
    M, L = _M(), _L(); r = f.get('_restam', 0); c = []
    for k in f['feiticos']:
        sp = TM.FEITICOS.get(k) or {}; el = M.elem_de(k)
        if sp.get('tipo') != 'dano' or not el or f.get('mana', 0) < M.custo_ja(S, f, k) or TM.ACOES[T.FEITICOS[k]['grau']] > r: continue
        ruim = _acaso(S, f, el)
        c += [(e['pv'] / e['pvmax'], M.custo_ja(S, f, k), e['nome'], k) for e in L.inimigos(S, f) if L.dist(e, f) <= sp['alc'] and (M._b(k) != 'raio' or L.dist(e, f) > 1) and pronta(S, f, e, el) in TX.ENCAIXA and not esta(S, e, 'preso') and not (ruim and ruim(e))]
    if not c: return None
    f['rx_encaixou'] = S['r']; L._conta(S, 'rx_encaixa'); _, _, n, k = min(c); return ('lanca', k, n, None, {})


def _sem_raio(S, f):
    """o lançador que ia soltar o raio onde ele volta nos seus, ou o fogo onde ele só faz a névoa que cega os seus, escolhe outro feitiço (ou nenhum)"""
    M = _M(); fs = f['feiticos']; raios = [k for k in fs if M.elem_de(k) in ('raio', 'fogo')]
    if not raios or not (S['tempo'] or any(o.get('rx') for o in S['L'])): return None
    ac = M.escolhe(S, f); e = _L().por_nome(S, ac[2]) if ac and ac[0] == 'lanca' and ac[1] in raios and ac[2] else None
    if e is None or not _acaso(S, f, x := M.elem_de(ac[1]))(e): return None
    f['feiticos'] = [k for k in fs if M.elem_de(k) != x]
    try: ac = M.escolhe(S, f)
    finally: f['feiticos'] = fs
    _L()._conta(S, 'rx_poupa'); return ac or ('espera',)


# ---------- a tela ----------
def _sabe(S):
    """as reações que esta mesa conhece: as páginas de quem o jogador comanda, e o que já se viu nesta luta"""
    k = set(S.get('rx_vistas') or ())
    for f in S['L']:
        if f.get('controla'): k |= {str(x).rpartition('/')[2] for x in f.get('rx_sabe') or ()}
    return k


def _arma_o_que(S, estado, sabe=None):
    A = TX.ARMA.get(estado)
    if not A: return ''
    sabe = _sabe(S) if sabe is None else sabe; ss = [t for t, k in A if k in sabe]
    return ' [' + ', '.join(ss + (['?'] if len(ss) < len(A) else [])) + ']'


@G.em('luta.linha', O)
def _linha(S, f):
    out = []; sabe = None
    for k in list(f.get('rx') or {}):
        q = _rx(S, f, k)
        if not q: continue
        if sabe is None: sabe = _sabe(S)
        n = q[0] - f.get('turnos_n', 0); m = TX.MODO.get(_modo(q), '')
        out.append(_g(f, ESTADOS[k]['nome']) + (f' {m}' if m and k == 'preso' else f' a {_quem(q)}' if k == 'ancorado' else '') + (f", {n} turno{'s' if n > 1 else ''}" if n > 0 else ', passa agora') + _arma_o_que(S, k, sabe))
    if _maos(S, f): out.append('de mãos abertas, sem voz')
    if f.get('controla') and (q := [f"{TX.PREPARA[k]['nome']} ({_ate(k)})" for k in f.get('rx_leva') or () if k != 'corpo']): out.append('à mão: ' + ', '.join(q))
    r = f.get('rx_racha')
    if r: ps = [p for p, v in r.items() if v >= S['r']]; out += ['rachado: ' + ', '.join('tudo' if p == 'tudo' else p for p in ps) + ' (protege a metade)'] if ps else []
    return out


@G.em('luta.lugar', O)
def _lugar(S):
    v = _nv(S); out = [f"névoa na casa {v[0]}" + (f" e {v[1]} para cada lado" if v[1] else '')] if v else []
    return out + (['todos encharcados' + _arma_o_que(S, 'encharcado')] if any(x in S['tempo'] for x in ('chuva', 'água')) else [])


@G.em('luta.opcoes', O)
def _opcoes(S, f):
    """o que mais aperta, nele ou em quem está colado; e o que leva para armar: primeiro o que já tem quem o aproveite, depois o que só faz o que faz, e por fim o que agora não dá, com o porquê"""
    return _opcao_solta(S, f) + _opcao_prepara(S, f)


def _para_que(S, f, k, e):
    """(a reação que k faria ou prepararia já em e, por quem), ou None: o mesmo que move quem não tem ordem"""
    if k == 'corpo': return ('trinca' if _gelou(S, e) else 'afunda', f)
    if k == 'tocha': return (pronta(S, f, e, 'fogo'), f)
    q = _aproveita(S, f, e, k, True); return (q[1], q[0]) if q else None


def _opcao_prepara(S, f):
    """uma linha por coisa que ele leva. O corpo no golpe só aparece quando há um molhado (ou de ferro gelado) ao alcance: no seco, é o golpe de sempre"""
    L = _L(); leva = f.get('rx_leva') or ()
    if not leva or f['chao'] or f['fol'] <= 0 or _maos(S, f): return []
    sabe = _sabe(S); ini = sorted(L.inimigos(S, f), key=lambda e: (L.dist(e, f), e['pv'] / e['pvmax'], e['nome'])); ja, so, nao = [], [], []
    for k in leva:
        P = TX.PREPARA[k]; linha = dict(k='rx_prepara', nome=P['rotulo'], ordem='', faz=P['faz'], preco='1 ação' + ('; 1 de fôlego a mais' if k == 'corpo' else ', uma vez nesta luta'), pode=True, porque='')
        ac = _prepara(S, f, k); e = L.por_nome(S, ac[2]) if ac else next((e for e in ini if not _nao_prepara(S, f, k, e)), None)
        if e is None:
            if k != 'corpo' and ini: nao.append(dict(linha, faz='', preco='', pode=False, porque=_nao_prepara(S, f, k, ini[0]) or 'não há em quem'))
            continue
        linha['ordem'] = f"{P['ordem']} em {e['nome']}"
        if k == 'corpo' and ('trinca' if _gelou(S, e) else 'afunda') in sabe: linha['faz'] = P['faz_gelado' if _gelou(S, e) else 'faz_sabe']
        if ac:
            r, quem = _para_que(S, f, k, e); nome = REACOES[r]['nome'] if r in sabe else '?'
            if k != 'corpo': linha['faz'] = f"{'já há em ' + e['nome'] + ' o que ela pegue' if k == 'tocha' or r == 'prende' and k == 'gelo' else f['nome'] + (' emenda com ' + TX.PREPARA[x]['nome'] if (x := _emenda(S, f, k, e)) else ' emenda com o golpe' if k == 'azeite' or _malha(S, f) else ' aproveita depois, com o peso do corpo') if quem is f else quem['nome'] + (' aproveita, se agir antes de ' + e['nome'] if _sorte(S, f) else ' aproveita já')}: {nome}; " + P['faz']      # primeiro o que serve agora: a tela corta o fim
            ja.append(linha)
        else: linha['faz'] = linha['faz'] if k == 'corpo' else ('só isto, que não há nele o que ela acenda mais: ' if k == 'tocha' else 'só isto, que ninguém dos seus aproveita agora: ') + P['faz']; so.append(linha)
    return ja + so + nao


def _opcao_solta(S, f):
    """uma linha por corpo que ele pode soltar (ele, e os seus que estão colados), o que mais aperta primeiro; com fogo na mão, a do fogo; e o que só sai com ajuda, com o porquê"""
    L = _L(); perto = [f] + [o for o in L.de_pe(S, f['lado']) if o is not f and L.dist(o, f) <= 1]; fogo, vale, nao = [], [], []
    for a in perto:
        q = '' if a is f else ' ' + a['nome']
        if _tem_fogo(S, f):
            k = _com_fogo(S, a) if a.get('rx_r') != S['r'] else None
            if k == 'queima_raiz' or k and L._filetes_rodada(a) >= a['pvmax'] * 0.04:
                fogo.append(dict(k='rx_soltar', nome=('O fogo na ferida' if k == 'cauteriza' else 'Queimar o que prende') + q, ordem=f'soltar{q} com fogo', faz='fecha todo o sangue, até o que não se ata' if k == 'cauteriza' else 'solta na hora, e deixa queimando',
                                 preco='1 ação' + ('; dói, e nesta rodada quem o leva não reage' if k == 'cauteriza' else ''), pode=True, porque=''))
        if not a.get('rx'): continue
        k, porque = _laco(S, f, a); linha = dict(k='rx_soltar', nome='Soltar' + ('-se' if a is f else q), ordem='soltar' + q, faz='', preco='1 ação', pode=True, porque='')
        if k: vale.append((k in ('marcado', 'enraizado', 'encharcado'), TX.SOLTA.index(k), a is not f, len(vale), dict(linha, faz='tira: ' + _g(a, ESTADOS[k]['nome']))))
        elif any(_rx(S, a, x) for x in TX.SOLTA): nao.append(dict(linha, ordem='', preco='', pode=False, porque=porque))
    return fogo + [x[-1] for x in sorted(vale, key=lambda x: x[:4])] + nao


@G.em('luta.ato', O)
def _ato(S, f, ac):
    if _rx(S, f, 'confuso'): return ('não sabe quem é quem: ?', 'não sabem quem é quem: ?')
    if _maos(S, f): return ('está de mãos abertas e não luta', 'estão de mãos abertas e não lutam')
    if ac[0] == 'rx_prepara': return ('levanta alguma coisa contra {a}', 'levantam alguma coisa contra {a}') if ac[1] != 'corpo' else None
    if ac[0] == 'rx_soltar': return ('se solta', 'se soltam') if ac[1] == f['nome'] else ('solta {a}', 'soltam {a}')


# ---------- depois da luta: a página, o barulho ----------
def pagina(k):
    """o que se escreve no caderno em `comb/CHAVE`: o que se viu, sem número"""
    return f"{REACOES[k]['nome']}: {TX.VISTO[k]}."


def paginas_do_que_reage(E): return len(REACOES)      # quantas páginas `comb/` são desta parte (o "faltam N" do caderno)


@G.em('luta.volta', O)
def _volta(E, S, f, pid, ja):
    """uma página por luta, a mais forte das que viu e não tinha, na mão de quem o jogador comanda"""
    v = S.get('rx_vistas')
    p = (E.get('gente') or {}).get(pid)
    if not v or not p or not (f.get('controla') or p.get('jogador')): return []
    import caderno
    k = next((k for k in TX.FORTE if k in v and not caderno.sabe(p, 'comb/' + k)), None)
    if not k: return []
    tem = sum(caderno.sabe(p, 'comb/' + x) for x in REACOES) + 1
    return caderno.aprende(E, pid, 'comb/' + k, pagina(k) + f" ({tem} de {len(REACOES)} do que reage)")


@G.em('luta.depois', O)
def _depois(E, S):
    """o estilhaço se ouve: na masmorra, o alarme sobe 1 (uma vez por luta)"""
    if not S.pop('rx_barulho', 0) or not isinstance(S.get('masmorra'), str): return []
    import estado, masmorra
    if S['masmorra'] not in E.get('lugares', {}): return []
    ef = masmorra._alarme_ef(E, S['masmorra'], 1)
    if ef: estado.aplica(E, 'variedade', ef, onde=S['masmorra'], texto='o estrondo correu pelos corredores')
    return ['O estrondo correu pelos corredores: alguém lá dentro ouviu.'] if ef else []


import caderno as _caderno      # no fim: o caderno só pede o quadro e as tabelas dele
_caderno.soma_total('comb', paginas_do_que_reage)
