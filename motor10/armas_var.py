#!/usr/bin/env python3
"""armas_var.py — A ETAPA DA VARIEDADE, ÁREA 5 (ARMAS): o módulo principal (projeto/etapa_variedade/areas/05_armas.md). Aqui: as regras gerais e as quatro ordens, os 12 jeitos de família,
os 8 tipos finos, a tela, as páginas, os comandos e a entrada. armas_olho.py (o que o inimigo faz) e armas_ess.py (as essências na arma) são chamados daqui: só este módulo se pendura no quadro,
e cada parte escreve p_PONTO com os argumentos do ponto.

A memória é f['av'] (JSON), criada só em quem tem o que usar. O que é pergunta (guarda, barra, fixo, opcoes, linha) não escreve.

  python3 armas_var.py desmonta IID           abre um tipo fino para ver como se faz (1 bloco, a peça perde um terço da durabilidade)
  python3 armas_var.py pergunta PID PAGINA    pergunta a quem sabe (hab/jeito-FAMILIA, hab/tipo-CHAVE, ess/E@arma) (1 bloco)
  python3 armas_var.py aplaina IID            alisa a boca do martelo de dois ofícios (1 bloco)
  python3 armas_var.py le CORPO               lê a ferida de um morto (1 bloco)
"""
import sys, math, copy, importlib, functools
import ganchos as G
import tabelas as T
import tabelas_armas_var as A

J = A.JEITO; TP = A.TIPO
PROPRIO = ('', 'a corda')          # o golpe que é do dono


def _L(): import luta; return luta


@functools.lru_cache(None)
def _mod(nome):
    try: return importlib.import_module(nome)
    except ModuleNotFoundError as e:
        if e.name != nome: raise


@functools.lru_cache(None)
def _os_tres(ponto): return [fn for m in (sys.modules[__name__], _mod('armas_olho'), _mod('armas_ess')) if m and (fn := getattr(m, 'p_' + ponto, None))]


# ---------- o contrato entre as partes ----------
def av(f): return f.setdefault('av', {})            # só onde se escreve; na pergunta: f.get('av') or {}
def aess(f): return av(f).setdefault('ess', {})
def peca(S, w): return S['itens'].get((w or {}).get('item')) or {}
def familia(S, w): return peca(S, w).get('familia')
def tipo(S, w): return peca(S, w).get('tipo_fino')


def _inteira(S, w):
    it = peca(S, w); return not it.get('dur') or it['dur'][0] > 0


def jeito(S, f, w=None, fam=None):
    """a chave do JEITO que ele tem agora (a do TIPO, se o tipo troca o jeito); None: mão < 2, peça quebrada, bicho, arma fora da mão"""
    if f.get('bicho'): return None
    w = w or _L().arma_de(S, f)
    if (w.get('mao') or 0) < 2 or not _inteira(S, w): return None
    it = peca(S, w); t = it.get('tipo_fino')
    if t in TP and TP[t]['perde']: return t
    k = it.get('familia')
    return k if k in J else None


def tem_besta(S, f):
    """o jeito da besta, mesmo descarregada e com inimigo colado (aí luta.arma_de já diz a faca)"""
    return not f.get('bicho') and not f['sem_arma'] and jeito(S, f, f['arma']) == 'besta'


def _recarrega(S, f): return J['besta']['n']['recarga'] if _colado(S, f) else 1


def tem_tipo(S, f, chave, w=None):
    if f.get('bicho'): return False
    w = w or _L().arma_de(S, f)
    return tipo(S, w) == chave and (w.get('mao') or 0) >= 2 and _inteira(S, w)


def modo(f, k, falta=None): return ((f.get('av') or {}).get('modo') or {}).get(k, falta)
def G_(a, e): return (a.get('av') or {}).get('g') or .08 * e['pvmax']
def _colado(S, f): return [e for e in _L().inimigos(S, f) if _L().dist(e, f) <= 1]
def _aliados(S, f): return [o for o in _L().de_pe(S, f['lado']) if o is not f]


def bate(S, a, e, w, livre, paga=True):
    """o golpe fora do motor: L.golpe, e quem o chama paga o fôlego e a recarga"""
    if a['estado'] != 'pe' or e['estado'] != 'pe' or S['fim']: return None
    r = _L().golpe(S, a, e, w, livre=livre)
    if paga:
        a['fol'] -= w['folego']
        if w['distancia']: a['recarga'] = w['recarga']
    return r


def fere(S, de, e, d, frase):
    """dano sem golpe; em chefe e bicho grande, até 8% do PV máximo por rodada, somado"""
    import unica_luta
    if e.get('chefe') or e.get('ocupa', 1) > 1:
        t = S.setdefault('av_teto', {}).get(e['nome'])
        if not t or t[0] != S['r']: t = S['av_teto'][e['nome']] = [S['r'], 0]
        d = min(int(d), int(.08 * e['pvmax']) - t[1])
        if d > 0: t[1] += d
    return unica_luta._fere(S, de, e, d, frase) if d > 0 else 0


def cobra_dono(S, f, k, frac):
    """o PV que a arma tira do próprio dono: para em 1, e diz o número"""
    q = min(int(round(frac * f['pvmax'])), f['pv'] - 1)
    if q <= 0: return 0
    f['pv'] -= q; S['dano_r'] += q / f['pvmax']
    import materiais_defeito as D_; D_.tirou(S, f, k, 'pv', q)
    return q


def menos_acao(S, f): f['atordoado'] = max(1, f['atordoado'])


def diz1(S, f, chave, txt):
    d = av(f).setdefault('disse', [])
    if chave not in d: d.append(chave); _L().diz(S, txt)


def viu(S, chave, quem):
    q = S.setdefault('av_viu', {}).setdefault(chave, [])
    if quem not in q: q.append(quem)


def poe1(S, e, estado, rodadas, de, casas=2):
    """nunca dois estados num golpe: S['gv']['estado']"""
    gv = S.get('gv')
    if gv is not None:
        if gv.get('estado'): return False
        gv['estado'] = estado
    import reacoes; return reacoes.poe(S, e, estado, rodadas, de, casas)


def solta_arma(S, e):
    """a única porta que derruba a arma: False com a arma laçada, com as mãos nuas e em bicho"""
    w = _L().arma_de(S, e)
    if e.get('bicho') or (e.get('av') or {}).get('laco') or e['sem_arma'] or familia(S, w) in (None, 'punho'): return False
    e['sem_arma'] = True; return True


def golpe_de(it):
    t = TP.get((it or {}).get('tipo_fino'))
    return t['golpe'] if t else T.FAMILIAS[it['familia']]['golpe']


def guarda(S, f, b, p):
    """(luta.guarda_de) o que a arma do outro fez à guarda de f. Pura."""
    L = _L(); a = f.get('av') or {}; w = L.arma_de(S, f); esc = f.get('escudo')
    com_escudo = p is not w
    if com_escudo and (a.get('escudo_fora') or modo(f, 'espada', 'corte') != 'corte' and jeito(S, f, w) == 'espada'): b, p, com_escudo = w['aparo'], w, False
    m = (S.get('martelada') or {}).get(esc['item']) if esc and com_escudo else None
    if m:
        if m[1] >= 2: b, p = w['aparo'], w
        elif S['r'] <= m[2]: b = max(w['aparo'], b // 2)
    q = a.get('guarda_tira')
    if q and S['r'] <= q[1]: b = max(0, b - q[0])
    return b, p


def gb(S, e, g):
    """(luta._golpe) a guarda que conta para o APARO deste golpe"""
    gv = S.get('gv') or {}
    if gv.get('sem_guarda'): return 0
    if gv.get('sem_escudo'): return _L().arma_de(S, e)['aparo']
    return g


def manso(S, e, w):
    """a gola de ronda deixa caído e vivo"""
    return tipo(S, w) == 'gola-de-ronda'


def av_calado(S, motivo):
    """(luta._moral; a lei do silêncio, armas_ess) a queda que não se ouve"""
    return motivo in ('lider_caiu', 'metade_caiu') and S.get('av_calado') is not None and S.get('av_calado_r', S['r']) == S['r']


def teima(S, f):
    """a maça que bate cansada: sem fôlego, o golpe sai mesmo assim"""
    w = _L().arma_de(S, f)
    if jeito(S, f, w) != 'maça': return False
    if f.get('controla'): return modo(f, 'maça') == 'teimar'
    return f['pv'] >= f['pvmax'] / 4 and any(e['pv'] < e['pvmax'] * J['maça']['n']['ate'] for e in _colado(S, f))


def perdoa(f):
    """o acerto que a maça cansada não perde: o do fôlego e o dos braços feridos"""
    return T.SEM_FOLEGO - sum(T.FERIDAS['braços'][1 if g else 0] for p, g in f['feridas'] if p == 'braços')


def devolve_flanco(S, f, alvo):
    """a Defesa que o giro do montante de f devolve contra este que bate"""
    if not (f.get('av') or {}).get('girou') or f['fol'] <= 0 or f['preso'] or (S['lugar'].get('largura') or 9) <= 2: return 0
    return J['montante']['n']['cada'] * min(J['montante']['n']['homens'], sum(1 for n, _ in f['golpeado'] if n != alvo['nome']))


def busca(S, f):
    """(luta._decide) a arma que está longe da mão: vai até ela, e apanha só na casa onde está"""
    L = _L(); c = (f.get('av') or {}).get('arma_em')
    if c is None or f['chao']: return None
    if f['x'] == c: return ('av', 'pega')
    o = S['ordens'].get(f['nome']) if f.get('controla') else None
    if (f.get('arma2') and not (f.get('av') or {}).get('laco')) or L._nao_anda(S, f) or (o and o.get('acao') not in ('atacar', 'segurar')): return None
    s = 1 if c > f['x'] else -1
    return ('anda', s, True, None) if L._livre(S, f, f['x'] + s, True) else None


def refaz(S, f):
    """a conta do corpo, depois de sacar, calar, acordar, tomar, pegar (§6.4). Só age em quem tem essência numa peça"""
    if (v := _mod('vestes')) and hasattr(v, 'refaz'): return v.refaz(S, f)
    if f.get('bicho'): return
    import essencias, materiais
    w = _L().arma_de(S, f); a = f.get('av') or {}; ks = []
    for k in [w.get('item'), (f.get('escudo') or {}).get('item'), *[x.get('item') for x in (f.get('partes') or {}).values() if x], *[x.get('item') for x in f.get('fontes') or []]]:
        if isinstance(k, str) and k in S['itens'] and k not in ks and (S['itens'][k].get('dur') or [1])[0] > 0: ks.append(k)
    outras = {x.get('item') for x in (f.get('arma'), f.get('arma2')) if x} - {w.get('item')}
    ps = [(k, dict(it, gasto=True) if k == w.get('item') and k in (a.get('calada') or []) else it) for k in ks if k not in outras for it in [materiais.vista(None, S['itens'][k], f)]]
    if not any(essencias.da_peca(it) for _, it in ps) and 'ess' not in f: return
    for x in (f.get('arma'), f.get('arma2')):
        if x and x.get('item') in S['itens'] and not x.get('fera_nua'): x['ess'] = []; x['ess_fala'] = None
    ws = [(w['item'], w)] if w.get('item') in S['itens'] and not w.get('fera_nua') else []
    essencias.poe_na_ficha(f, ps, ws, cara=(S['r'] + 1) % 2)
    if f.get('av') is not None: f['av']['conta_de'] = w.get('item')


# ---------- a chance, pela mesma conta que rola ----------
class _Sonda(Exception): pass


class _Meio:
    """o dado que não se gasta: o dado do atributo só se conta (a chance o soma depois, face por face); o resto cai no meio"""
    def __init__(self): self.atr = 0
    def d(self, n):
        if n != T.DADO_ATR: return (n + 1) // 2
        self.atr += 1; return 0


def _soma_dados(a, b):
    c = {}
    for x, p in a.items():
        for y, q in b.items(): c[x + y] = c.get(x + y, 0) + p * q
    return c


def chance_dado(falta, atr=0, faixa=(20, T.CRIT_OUTRO), explode=True):
    """a chance exata do dado do golpe (luta.jogada): 2d20 que explodem, mais os dados do atributo; dois 1 erram sempre, e o crítico acerta sempre (sem `explode`, nem um nem outro: a mão certa, o cego)"""
    extra = {0: 1.0}
    for _ in range(atr): extra = _soma_dados(extra, {v: 1 / T.DADO_ATR for v in range(1, T.DADO_ATR + 1)})
    um = {(v, v): .05 for v in range(1, 20 if explode else 21)}
    if explode: um.update({(20, 20 * i + v): .05 ** (i + 1) for i in range(1, 4) for v in range(1, 20)})
    r = 0
    for (a, x), p in um.items():
        for (b, y), q in um.items():
            if (a, b) == (1, 1): continue
            if explode and max(a, b) >= faixa[0] and min(a, b) >= faixa[1]: r += p * q; continue
            r += p * q * sum(z for v, z in extra.items() if x + y + v >= falta)
    return min(1.0, r)


def chance_golpe(S, a, e, w, livre='na mão', antes=None):
    """a chance de o golpe de a em e chegar, pela conta do próprio motor (numa cópia). `antes(c, x)` faz na cópia o MESMO que a ação faz antes de bater (o fôlego que se paga, a pena): é a função que a ação usa"""
    L = _L(); c, x = G.de_lado(S, a); y = next(o for o in c['L'] if o['nome'] == e['nome'])
    if antes: antes(c, x)
    c['av_sonda'] = True; D = L.D; m = L.D = _Meio()
    try: L.golpe(c, x, y, dict(w), livre=livre)
    except _Sonda as s: df, bon = s.args
    else: return None
    finally: L.D = D
    certa = L._jura(x) == 'mao_certa'; perto = L.TD.JURAS['mao_certa']['janela'] if certa else L.TE.PONTA_CERTA if (w.get('efeitos') or {}).get('ponta_certa') and 'ponta_certa' not in x['usou'] else 0
    return chance_dado(df - bon - perto, m.atr, L.faixa_critico(w), not (certa or (x.get('est') or {}).get('cego')))


def _vai_tomar(S, f):
    """o que a mão que toma paga e perde ANTES do golpe: a tela, a ordem e a ação passam por aqui (a chance dita é a rolada)"""
    f['fol'] -= 1; a = av(f); a['mudo'] = True
    if familia(S, _L().arma_de(S, f)) not in (None, 'punho'): a['mais'] = J['punho']['n']['pena']


def chance_tomar(S, f, e): return chance_golpe(S, f, e, f['punho'], 'na mão', _vai_tomar)


# ---------- o que se usa no meio da luta ----------
def _dentro_de(S, a):
    """o inimigo em cuja guarda a adaga a está (vale enquanto os dois não mudam de casa e ele está de pé), ou None"""
    q = (a.get('av') or {}).get('dentro')
    if not q or a['estado'] != 'pe' or a['x'] != q[1]: return None
    e = _L().por_nome(S, q[0])
    return e if e and e['estado'] == 'pe' and e['x'] == q[2] else None


def fechada(S, e):
    a = e.get('av') or {}
    return e['estado'] == 'pe' and not e['chao'] and e['reac'] > 0 and bool(a.get('firme')) and a.get('x_t') == e['x'] and jeito(S, e) == 'alabarda'


def guarda_alguem(S, f):
    """há um dos seus, de pé, atrás dele?"""
    L = _L(); tras = -L.frente(f)
    return any((o['x'] - f['x']) * tras > 0 for o in _aliados(S, f))


def _ombro(S, a, e):
    """há um aliado de pé entre a lança e o alvo?"""
    return any(min(a['x'], e['x']) < o['x'] < max(a['x'], e['x']) for o in _aliados(S, a))


def _cai_malho(S, a, w, livre=None):
    q = (a.get('av') or {}).get('malho'); gv = S.get('gv') or {}
    return bool(q and a['turnos_n'] > q[0] and not (gv.get('livre') if livre is None else livre) and not gv.get('extra') and jeito(S, a, w) == 'malho')


def _solta_gola(S, a):
    q = (a.get('av') or {}).pop('gola', None)
    if q:
        _L().diz(S, f"  a gola de {a['nome']} solta {q[0]}")
        e = _L().por_nome(S, q[0])
        if e and ((e.get('av') or {}).get('preso_ferro') or [None, None, None])[2] == 'gola': _desferra(S, e)


def _desferra(S, e):
    """tira o ferro que está no corpo de e"""
    q = (e.get('av') or {}).pop('preso_ferro', None)
    if (e.get('ferro') or {}).get('area') == 'armas': e.pop('ferro')
    return q


def _ferro(S, e, a, w, o_que):
    if e.get('ferro'): return False
    e['ferro'] = dict(de=a['nome'], iid=w.get('item'), area='armas'); av(e)['preso_ferro'] = [a['nome'], w.get('item'), o_que]; return True


def _apanha(S, f):
    f['sem_arma'] = False; f.pop('atv_fora', None); av(f).pop('arma_em', None); _L().diz(S, f"  {f['nome']} apanha a arma"); refaz(S, f)


# ---------- os ganchos do quadro ----------
@G.em('ficha.peca')
def _peca(it, w):
    t = TP.get(it.get('tipo_fino'))
    if not t or 'dado' not in w: return
    w['golpe'] = t['golpe']; n = t['n']
    if 'dano' in n and it['tipo_fino'] != 'gola-de-ronda': w['mult'] *= n['dano']
    if it['tipo_fino'] == 'azagaia': w['alcance'] = 1; w['haste'] = False
    if it['tipo_fino'] == 'quebra-lâmina' and it['dur'][0] > 0: w['aparo'] = T.BON[w['cat']] + 2


@G.em('luta.abre', 20)
def _abre_conta(S):
    for f in S['L']: refaz(S, f)


@G.em('luta.abre', 55)
def _abre(S):
    for fn in _os_tres('abre'): fn(S)


def p_abre(S):
    for f in S['L']:
        k = jeito(S, f)
        if k in ('alabarda', 'sabre'): a = av(f); a['x_t'] = f['x']; a['firme'] = True
        if k == 'besta': f['arma']['atira_colado'] = True


@G.em('luta.rodada', 20)
def _rodada_conta(S):
    if S['r'] > 1:
        for f in S['L']: refaz(S, f)


@G.em('luta.rodada', 55)
def _rodada(S):
    for fn in _os_tres('rodada'): fn(S)


@G.em('luta.fecha_rodada', 55)
def _fecha(S):
    for fn in _os_tres('fecha_rodada'): fn(S)


def p_fecha_rodada(S):
    if S.get('av_casa'): S['av_casa'] = [c for c in S['av_casa'] if c[4] > S['r']]


@G.em('luta.turno', 55)
def _turno(S, f):
    for fn in _os_tres('turno'): fn(S, f)


def p_turno(S, f):
    L = _L(); w = L.arma_de(S, f); k = jeito(S, f, w); a = f.get('av')
    if a is None:
        if k is None: return
        a = av(f)
    if 'ess' in f and 'conta_de' in a and a['conta_de'] != w.get('item'): refaz(S, f)
    if k in ('alabarda', 'sabre'): a['firme'] = a.get('x_t') == f['x']; a['x_t'] = f['x']
    if k == 'alabarda' and a['firme'] and (S['lugar'].get('largura') or 99) <= J[k]['n']['passagem'] and guarda_alguem(S, f) and f['turnos_n'] % 2 == 0: f['reac'] += 1      # na passagem estreita, com um dos seus atrás, a haste volta a tempo de mais um
    for x in ('barba', 'girou', 'gt'): a.pop(x, None)
    if k == 'besta': f['arma']['atira_colado'] = True
    q = a.get('corda')
    if q and f['turnos_n'] > q[2]: a.pop('corda'); L.diz(S, f"  {f['nome']} solta a corda: {q[0]} fez outra coisa (a ação e o fôlego se foram)")
    q = a.get('malho')
    if q:
        o = S['ordens'].get(f['nome']) if f.get('controla') else None
        if f['chao'] or f['sem_arma'] or o and o.get('acao') not in ('atacar', 'var') or f['turnos_n'] - q[0] >= 2:
            a.pop('malho')
            if f['turnos_n'] - q[0] >= 2: f['fol'] -= 1; L.diz(S, f"  o malho de {f['nome']} racha o chão: ninguém ao alcance (menos 1 de fôlego)")
            else: L.diz(S, f"  {f['nome']} baixa o malho: a ação e o fôlego se foram")
    q = a.get('gola')
    if q:
        e = L.por_nome(S, q[0])
        import reacoes
        if not e or e['estado'] != 'pe' or L.dist(e, f) > 1 or q[1] <= 0 or not reacoes.esta(S, e, 'preso'): _solta_gola(S, f)
        else: q[1] -= 1; menos_acao(S, f); L.diz(S, f"  {f['nome']} segura {e['nome']} na gola (custa 1 ação)"); reacoes.poe(S, e, 'preso', 1, f['nome'])
    q = a.get('preso_ferro')
    if q and q[2] == 'azagaia':
        import reacoes; reacoes.poe(S, f, 'lento', 1, q[0])
    q = a.get('preso_bico')
    if q:
        e = L.por_nome(S, q)
        if e and e['estado'] == 'pe' and L.dist(e, f) > 1: a.pop('preso_bico'); f['sem_arma'] = True; f['atv_fora'] = True; L.diz(S, f"  {e['nome']} recuou com o bico dentro: o martelo de {f['nome']} vai junto")
        else:
            a.pop('preso_bico'); menos_acao(S, f); L.diz(S, f"  {f['nome']} puxa o bico de {q} (custa 1 ação)")
    if k == 'espada' and not f.get('controla') and (vis := L.inimigos(S, f)):
        m = _boca(S, f, min(vis, key=lambda e: (L.dist(e, f), e['nome']))); a.setdefault('modo', {})['espada'] = m
        a.setdefault('golpe0', f['arma']['golpe']); f['arma']['golpe'] = A.BOCAS[m] if m != 'corte' else a['golpe0']
    if a.get('escudo_fora') == 'chao' and not f.get('controla') and not any(jeito(S, e) == 'machado' for e in L.inimigos(S, f)): a.pop('escudo_fora')


@G.em('luta.decide', 45)
def _decide(S, f, pagou):
    for fn in _os_tres('decide'):
        r = fn(S, f, pagou)
        if r is not None: return r


@G.em('luta.alvo', 45)
def _alvo(S, f, limpos):
    for fn in _os_tres('alvo'):
        r = fn(S, f, limpos)
        if r is not None: return r


@G.em('luta.ato', 45)
def _ato(S, f, ac):
    for fn in _os_tres('ato'):
        r = fn(S, f, ac)
        if r is not None: return r


def p_robo(S, f):
    """o que quem o jogador não comanda faz com o jeito dele: uma tupla do motor, ou None. Não escreve. (os MODOS, que não são ação, saem em teima, em _boca e em _malha)"""
    L = _L(); w = L.arma_de(S, f); k = jeito(S, f, w); a = f.get('av') or {}
    if f.get('chao') or f.get('acuado'): return None
    if a.get('presa_dentes') or a.get('preso_ferro') and (a['preso_ferro'][2] != 'gola' or _forte(S, f, a['preso_ferro'][0])): return ('av', 'livrar')
    if f['sem_arma'] and f.get('arma2') and a.get('arma_em') is not None and not a.get('laco'): return ('av', 'sacar')
    if f['fol'] < 1: return None
    perto = _colado(S, f)
    if f['punho'].get('mao', 0) >= 2 and pode_tomar(S, f):
        for e in perto:
            if not motivo_tomar(S, f, e) and familia(S, L.arma_de(S, e)) not in (None, 'punho') and (e['chao'] or not f['arma'].get('cat')): return ('av', 'tomar', e['nome'], 'arma')
    if k == 'malho' and not a.get('malho') and not _dentro_dele(S, f):
        for e in perto:
            if (e['chao'] or e['preso'] or e['atordoado'] or e['fol'] <= 0) and not _passou_por_baixo(f, e) and not (e.get('av') or {}).get('gelo') and e['pv'] > e['pvmax'] * .3: return ('av', 'erguer', e['nome'])      # no que não revida já; o preso no gelo leva o golpe agora, que trinca
        if len(perto) == 1 and f['fol'] > w['folego'] + 1 and f['pv'] > f['pvmax'] * .35 and not _gelo_dos_seus(S, f):      # e no que apara com escudo, um só: a guarda dele é o que o malho no alto passa por cima
            e = perto[0]
            if e.get('escudo') and not _passou_por_baixo(f, e) and L.guarda_de(S, e)[1] is e['escudo'] and e['pv'] > e['pvmax'] * .35 and not (e.get('av') or {}).get('gelo'): return ('av', 'erguer', e['nome'])
    if k == 'alabarda' and S['r'] <= 12 and guarda_alguem(S, f) and a.get('firme') and not any(L.dist(f, e) <= w['alcance'] for e in L.inimigos(S, f)):
        tras = -L.frente(f)      # com gente de tiro ou de feitiço atrás dele, e inimigo que ainda vem de perto, finca o pé: quem anda, abre
        if any((o['x'] - f['x']) * tras > 0 and (L.arma_de(S, o)['distancia'] or o.get('feiticos')) for o in _aliados(S, f)) and any(not L.arma_de(S, e)['distancia'] and not e.get('feiticos') for e in L.inimigos(S, f)): return ('espera',)
    if k == 'arco' and not a.get('corda') and not f['recarga']:      # só em quem ainda vai agir nesta rodada: na outra, ele pode agir depois da corda solta
        ainda = [e for e in L.inimigos(S, f) if e['nome'] in (S.get('fila') or ())]
        for e in ainda:
            if e.get('feiticos') and e.get('mana', 0) > 0 and any(x[0] is e for x in L.alvos(S, f, w)): return ('av', 'esticar', e['nome'], 'lanca')
        vem = [e for e in ainda if not L.arma_de(S, e)['distancia'] and not e.get('feiticos') and not e['chao'] and not e['preso'] and L.arma_de(S, e)['alcance'] < L.dist(f, e) <= L.arma_de(S, e)['alcance'] + T.PASSO]
        if len(vem) == 1 and f['fol'] > w['folego'] + 1 and any(x[0] is vem[0] for x in L.alvos(S, f, w)): return ('av', 'esticar', vem[0]['nome'], 'anda')      # um só, que chega nele no próximo turno: a flecha o para no primeiro passo
    if k == 'azagaia' and not f['sem_arma'] and f.get('arma2') and not a.get('laco'):
        n = TP['azagaia']['n']
        for e in L.inimigos(S, f):
            if n['de'] <= L.dist(f, e) <= n['ate'] and f.get('escudo'): return ('av', 'arremessar', e['nome'])
    return None


def _gelo_dos_seus(S, f):
    """um dos seus gela para o martelo dele: o malho bate já no que o gelo prende (o trinco), e não sobe"""
    import tabelas_magia as TM
    return any((TM.FEITICOS.get(k) or {}).get('elem') == 'gelo' and TM.FEITICOS[k]['tipo'] == 'dano' and o.get('mana', 0) > 0 for o in _aliados(S, f) for k in o.get('feiticos') or ())


def _dentro_dele(S, f):
    """o inimigo que está dentro da guarda de f, ou None: com ele ali, o malho não sobe"""
    return next((e for e in _L().inimigos(S, f) if _dentro_de(S, e) is f), None)


def _contido(S, f, e, k):
    """e conhece o jeito k de f e o conteve há pouco: quem não é comandado não insiste"""
    return any(k_ == f['nome'] + '|' + k and S['r'] - r_ <= 4 for k_, r_ in ((e.get('av') or {}).get('nega') or {}).items())


def _passou_por_baixo(f, e):
    """e já entrou por baixo do cabo do malho de f nesta luta: quem não é comandado não o ergue mais contra ele"""
    return f['nome'] + '|malho' in ((e.get('av') or {}).get('nega') or {})


def _boca(S, f, e):
    """a boca da espada que o que não é comandado escolhe contra e"""
    if f['pv'] < f['pvmax'] / 3: return 'corte'
    if _contido(S, f, e, 'espada'): return 'corte'      # ele já fechou os braços contra isto: não insiste
    esc = f.get('escudo')
    if esc and not (f.get('av') or {}).get('escudo_fora') and esc['bonus'] >= f['arma']['aparo']: return 'corte'      # com o escudo no braço, não o troca por uma boca
    pc = e['partes'].get('tronco')
    return {'malha': 'ponta', 'placa': 'pomo'}.get(pc['material'], 'corte') if pc and _L().inteiro(S, pc['item']) else 'corte'


def _forte(S, e, dono):
    d = _L().por_nome(S, dono)
    return bool(d) and e['atributos']['Força'] > d['atributos']['Força'] if e.get('atributos') and d and d.get('atributos') else False


def _porque_gola(S, f, dono):
    """por que a gola não se força: a mesma frase na tela e na recusa"""
    e = _L().por_nome(S, dono); n = [int(x['atributos']['Força']) for x in (f, e) if x and x.get('atributos')]
    return f"a gola de {dono} só cede a quem tem mais Força que ele" + (f" (a sua é {n[0]})" if len(n) == 2 else '') + f": fira quem segura, ou um dos seus pode `soltar {f['nome']}`"


def pode_tomar(S, f):
    """as mãos nuas, ou arma de uma mão sem escudo"""
    w = _L().arma_de(S, f)
    return familia(S, w) in (None, 'punho') or w['maos'] == 1 and not f.get('escudo') and not w['distancia']


def motivo_tomar(S, f, e):
    """por que NÃO se toma nada deste inimigo agora (texto), ou ''"""
    L = _L()
    if e.get('bicho'): return 'bicho não tem o que tomar'
    if L.dist(f, e) > 1: return f"{e['nome']} não está colado"
    if e['nome'] in ((f.get('av') or {}).get('tomou') or ()): return f"já tentou em {e['nome']} nesta luta"
    if not (e['chao'] or e['atordoado'] or e['preso'] or e['fol'] <= 0 or ((f.get('av') or {}).get('errou_em_mim') or {}).get(e['nome'], -9) >= S['r'] - 1):
        return f"{e['nome']} está inteiro: só de quem está no chão, tonto, preso, sem fôlego, ou errou na sua guarda"
    return ''


# ---------- as ordens ----------
def _acento(t):
    import magia; return magia._sem_acento(t.lower())


@G.em('luta.ordem', 30)
def _ordem(S, f, txt):
    for fn in _os_tres('ordem'):
        r = fn(S, f, txt)
        if r is not None: return r


def _quem(S, f, nome, lado='B'):
    L = _L(); gente = L.inimigos(S, f) if lado == 'B' else _aliados(S, f)
    e = next((x for x in gente if _acento(x['nome']) == nome), None) or next((x for x in gente if nome and _acento(x['nome']).startswith(nome)), None)
    return e or sys.exit(f"não há \"{nome}\" de pé {'do outro lado' if lado == 'B' else 'do seu lado'}. De pé: {', '.join(x['nome'] for x in gente) or 'ninguém'}")


def _acao(S, f, ac, diz_):
    antes = S['ordens'].get(f['nome'])
    while antes and antes.get('acao') == 'var': antes = antes.get('antes')
    if ac[1] == 'erguer' and ac[2]: antes = dict(acao='atacar', alvo=ac[2], antes=None)
    S['ordens'][f['nome']] = dict(acao='var', ac=ac, diz=diz_, antes=antes)
    return f"{f['nome']}: {diz_} (na próxima ação dele)"


def p_ordem(S, f, txt):
    L = _L(); p = _acento(txt).split()
    while p and p[-1] in ('quebra', 'sempre', 'defensiva', 'agressiva', 'firme'): p.pop()
    if not p: return None
    v, r = p[0], [x for x in p[1:] if x not in ('o', 'a', 'os', 'as')]
    w = L.arma_de(S, f); k = jeito(S, f, w); a = f.get('av') or {}; frase = ' '.join([v, *r])
    def precisa(j):
        if k != j and not (j == 'martelo' and k == 'martelo-de-dois-oficios'): sys.exit(f"{f['nome']}: a mão ainda não sabe: ?")
    def alvo(i=1): return _quem(S, f, ' '.join(r[i:]))['nome'] if r[i:] else sys.exit(f'em quem? `{f["nome"]}: {v} em {_um_nome(S, f)}`')
    if v == 'sacar' and not r:
        if not f.get('arma2'): sys.exit(f"{f['nome']} não tem arma de reserva")
        if a.get('laco'): sys.exit(f"{f['nome']} laçou a arma no pulso: não larga nem saca outra nesta luta")
        return _acao(S, f, ['av', 'sacar'], 'sacar')
    if v == 'livrar' and not r:
        if not (a.get('presa_dentes') or a.get('preso_ferro') or a.get('escudo_fora') == 'azagaia' or a.get('preso_bico') or any(_dentro_de(S, e) is f for e in L.inimigos(S, f))): sys.exit(f"nada preso em {f['nome']} para livrar")
        q = a.get('preso_ferro')
        if q and q[2] == 'gola' and not _forte(S, f, q[0]): sys.exit(f"{f['nome']}: {_porque_gola(S, f, q[0])}")
        return _acao(S, f, ['av', 'livrar'], 'livrar')
    if v == 'lacar':
        if f['sem_arma']: sys.exit(f"{f['nome']}: a arma não está na mão")
        if familia(S, w) in (None, 'punho'): sys.exit('mãos nuas não se laçam')
        if a.get('laco'): sys.exit('a arma já está laçada')
        return _acao(S, f, ['av', 'lacar'], 'laçar a arma')
    if v == 'largar' and r[:1] == ['escudo']:
        if not f.get('escudo') or a.get('escudo_fora'): sys.exit(f"{f['nome']} não tem escudo no braço")
        av(f)['escudo_fora'] = 'chao'; return f"{f['nome']} larga o escudo (sem ação): a guarda passa a ser só a da arma"
    if v == 'apanhar' and r[:1] == ['escudo']:
        if a.get('escudo_fora') != 'chao': sys.exit('não há escudo no chão')
        return _acao(S, f, ['av', 'apanhar'], 'apanhar o escudo')
    if v == 'largar' and r and a.get('gola') and _acento(a['gola'][0]).startswith(' '.join(r)):
        _solta_gola(S, f); return f"{f['nome']} solta a gola"
    if v == 'tomar' and r[:1] in (['arma'], ['frasco']):
        if f['punho'].get('mao', 0) < 2: sys.exit(f"{f['nome']}: a mão ainda não sabe: ?")
        if not pode_tomar(S, f): sys.exit('para tomar, as mãos nuas ou uma arma de uma mão sem escudo')
        e = _quem(S, f, ' '.join(r[2:] if r[1:2] == ['de'] else r[1:]))
        if m := motivo_tomar(S, f, e): sys.exit(m)
        c = chance_tomar(S, f, e)
        return _acao(S, f, ['av', 'tomar', e['nome'], r[0]], f"tomar {r[0]} de {e['nome']}") + (f". Chance {_pct(c)}; errando, ele bate de graça" if c is not None else '')
    if v == 'empunhar' and r and r[0] in A.BOCAS:
        precisa('espada')
        if a.get('troca_t') == f['turnos_n']: sys.exit('uma troca de boca por turno')
        x = av(f); x['troca_t'] = f['turnos_n']; x.setdefault('modo', {})['espada'] = r[0]
        x.setdefault('golpe0', f['arma']['golpe']); f['arma']['golpe'] = A.BOCAS[r[0]] if r[0] != 'corte' else x['golpe0']
        return f"{f['nome']} empunha de {r[0]}" + ('' if r[0] == 'corte' else f": −{-J['espada']['n']['defesa']} na Defesa e o escudo não apara enquanto estiver assim")
    if frase in ('conter jeito', 'nao conter jeito'):
        o_ = _mod('armas_olho')
        if v == 'conter' and not (o_ and o_.contem(S, f)): sys.exit(f"{f['nome']} não conhece jeito nenhum aqui que se contenha no golpe")
        av(f).setdefault('modo', {})['conter'] = v; return f"{f['nome']}: " + ('contém o jeito que conhece, quando ele vier (1 de fôlego por rodada; precisa de 2)' if v == 'conter' else 'guarda o fôlego: não contém jeito nenhum')
    if v in ('teimar', 'respirar') and not r:
        precisa('maça'); av(f).setdefault('modo', {})['maça'] = v
        return f"{f['nome']}: " + (f"teima (cada ponto de fôlego que faltar custa {round(100 * J['maça']['n']['pv'])}% do PV máximo)" if v == 'teimar' else 'respira quando o fôlego acaba')
    if v == 'malhar' and r:
        precisa('martelo')
        if r[0] == 'nada': av(f).setdefault('modo', {}).pop('martelo', None); return f"{f['nome']} volta a bater no homem"
        qual = {'bracos': 'braços'}.get(r[0], r[0])
        if qual not in A.FAMILIA_PALAVRA: sys.exit('malhar: o escudo, a arma, o elmo, o peito, os braços ou as pernas (ou `malhar nada`)')
        x = r[2:] if r[1:2] == ['em'] else r[1:]
        av(f).setdefault('modo', {})['martelo'] = [A.FAMILIA_PALAVRA[qual], _quem(S, f, ' '.join(x))['nome'] if x else None]
        return f"{f['nome']} vai malhar {r[0]}: o homem leva {round(100 * J['martelo']['n']['dano'])}% do dano, a peça perde {round(100 * J['martelo']['n']['dur'])}%"
    if v == 'erguer' and r[:1] == ['malho']:
        precisa('malho')
        if a.get('malho'): sys.exit('o malho já está no alto')
        if (q := _dentro_dele(S, f)): sys.exit(f"{f['nome']}: com {q['nome']} dentro da guarda, o malho não sobe (`livrar`)")
        return _acao(S, f, ['av', 'erguer', alvo(2) if r[1:2] == ['em'] else None], 'erguer o malho') + f". 1 de fôlego; −{-J['malho']['n']['defesa']} na Defesa até cair"
    if v == 'esticar' and r:
        precisa('arco')
        if len(r) < 4 or r[0] != 'em' or r[-2] != 'se' or r[-1] not in ('lanca', 'anda'): sys.exit(f'`{f["nome"]}: esticar em {_um_nome(S, f)} se lança` (ou `se anda`)')
        e = _quem(S, f, ' '.join(r[1:-2]))
        return _acao(S, f, ['av', 'esticar', e['nome'], r[-1]], f"esticar em {e['nome']} se {'lança' if r[-1] == 'lanca' else 'anda'}") + '. 1 de fôlego; se ele fizer outra coisa, foi-se'
    if v == 'gatilho' and r in (['preso'], ['solto']):
        precisa('besta'); av(f).setdefault('modo', {})['besta'] = r[0]
        return f"{f['nome']}: gatilho {r[0]}" + (' (só atira quando alguém colar)' if r == ['preso'] else '')
    if v == 'recarregar' and not r and f.get('arma') and tem_besta(S, f):
        if f['recarga'] <= 0: sys.exit(f"{f['nome']}: a besta já está carregada")
        return _acao(S, f, ['av', 'recarregar'], 'recarregar') + f". {_recarrega(S, f)} {'ação' if _recarrega(S, f) == 1 else 'ações'}"
    if v == 'carregar' and r[:2] == ['besta', 'de']:
        o = _quem(S, f, ' '.join(r[2:]), 'A')
        if not tem_besta(S, o) or o['recarga'] <= 0: sys.exit(f"a besta de {o['nome']} não pede a sua mão agora")
        if L.dist(f, o) > 1: sys.exit(f"{o['nome']} não está colado em você")
        return _acao(S, f, ['av', 'carregar', o['nome']], f"carregar a besta de {o['nome']}")
    if frase in ('atravessar', 'nao atravessar'):
        precisa('sabre'); av(f).setdefault('modo', {})['sabre'] = frase; return f"{f['nome']}: {frase}"
    if v == 'arremessar' and r:
        precisa('azagaia')
        if a.get('laco'): sys.exit(f"{f['nome']} laçou a arma no pulso: não a atira nesta luta")
        n = TP['azagaia']['n']; e = _quem(S, f, ' '.join(r[1:] if r[0] == 'em' else r))
        if not n['de'] <= L.dist(f, e) <= n['ate']: sys.exit(f"a azagaia voa de {n['de']} a {n['ate']} casas; {e['nome']} está a {L.dist(f, e)}")
        c = chance_golpe(S, f, e, dict(w, alcance=n['ate']), 'o arremesso')
        return _acao(S, f, ['av', 'arremessar', e['nome']], f"arremessar em {e['nome']}") + (f". Chance {_pct(c)}" if c is not None else '') + '; a arma fica lá'
    if v == 'armar' and r[:1] == ['casa'] and r[-1].isdigit():
        precisa('besta-de-soleira'); n = int(r[-1])
        if a.get('laco'): sys.exit(f"{f['nome']} laçou a arma no pulso: não a larga nesta luta")
        if abs(n - f['x']) > 1: sys.exit(f"só até 1 casa de você (você está na {f['x']})")
        if f['recarga'] > 0: sys.exit('a besta está descarregada')
        return _acao(S, f, ['av', 'armar', n], f"armar na casa {n}") + f". 2 ações; o primeiro que pisar, de qualquer lado, leva o virote com +{TP['besta-de-soleira']['n']['acerto']}"
    return None


def _pct(x):
    import leitura; return leitura.pct(x)


def _um_nome(S, f):
    """o exemplo de uma ordem que pede alguém: o nome de quem está do outro lado, nunca a palavra no lugar dele"""
    L = _L(); return min(L.inimigos(S, f), key=lambda e: (L.dist(f, e), e['nome']), default=f)['nome']


def ordens_da_etapa(S, f, dito=''):
    k = jeito(S, f); o = J.get(k, TP.get(k) or {}).get('ordem') if k else None
    return ', sacar, livrar, laçar a arma, largar o escudo' + (f"; com a arma na mão: {o.replace('NOME', _um_nome(S, f))}" if o else '') + (f'; tomar a arma de {_um_nome(S, f)}' if f['punho'].get('mao', 0) >= 2 else '')


# ---------- as ações ----------
@G.em('luta.acao', 55)
def _acao_faz(S, f, ac):
    for fn in _os_tres('acao'):
        if fn(S, f, ac): return True
    return False


def _volta_acao(S, f, txt):
    """a ação que não pôde volta, UMA vez por turno: na segunda recusa do mesmo turno ela vira espera (sem isto, quem insiste na mesma coisa trava a luta)"""
    L = _L(); L.diz(S, f"  {txt}"); L._para(S, f, txt, so_controlado=True); x = av(f)
    if x.get('volta_t') == f['turnos_n']: f['resguardo'] = True; return True
    x['volta_t'] = f['turnos_n']; f['_uni_mais'] = f.get('_uni_mais', 0) + 1; return True


def p_acao(S, f, ac):
    if ac[0] != 'av': return False
    L = _L(); v = ac[1]; w = L.arma_de(S, f); a = av(f)
    if v == 'pega': _apanha(S, f); return True
    if v == 'sacar':
        if not f.get('arma2') or a.get('laco'): return _volta_acao(S, f, f"{f['nome']} não tem o que sacar")
        if a.get('presa_dentes') or a.get('arma_em') is not None: f['sem_arma'] = False; f.pop('atv_fora', None); a.pop('presa_dentes', None); a.pop('arma_em', None)
        f['arma'], f['arma2'] = f['arma2'], f['arma']; f['recarga'] = 0; f['sem_arma'] = False
        for x in ('malho', 'corda', 'dentro', 'modo'): a.pop(x, None)
        if 'golpe0' in a: f['arma2']['golpe'] = a.pop('golpe0')
        L.segue_mao(S, f); L.diz(S, f"  {f['nome']} saca: {f['arma']['nome']}"); a['sacou'] = f['arma'].get('item'); refaz(S, f)
        if jeito(S, f) == 'besta': f['arma']['atira_colado'] = True
        return True
    if v == 'livrar':
        if a.pop('presa_dentes', None): f['sem_arma'] = False; f.pop('atv_fora', None); L.diz(S, f"  {f['nome']} livra a arma dos dentes")
        elif q := _desferra(S, f):
            L.diz(S, f"  {f['nome']} livra-se: {q[2]}")
            o = L.por_nome(S, q[0])
            if q[2] in ('bico', 'azagaia') and o:
                d = max(1, int(G_(o, f) / 5)); L._filete(S, f, d, 2 if q[2] == 'bico' else 3, o['nome']); L.diz(S, f"    o ferro sai e abre um filete de {d} por rodada em {f['nome']}")
            if q[2] == 'gola' and o and o.get('av'): _solta_gola(S, o)
        elif a.get('escudo_fora') == 'azagaia': a.pop('escudo_fora'); L.diz(S, f"  {f['nome']} arranca a azagaia do escudo")
        elif a.pop('preso_bico', None): L.diz(S, f"  {f['nome']} puxa o bico")
        else:
            q = next((e for e in L.inimigos(S, f) if _dentro_de(S, e) is f), None)
            if not q: return _volta_acao(S, f, f"nada preso em {f['nome']}")
            av(q).pop('dentro'); q['av']['fora_ate'] = q['turnos_n'] + J['adaga']['n']['fora']; L.diz(S, f"  {f['nome']} tira {q['nome']} de dentro da guarda")
        return True
    if v == 'lacar':
        if f['sem_arma']: return _volta_acao(S, f, f"{f['nome']} não tem a arma na mão para laçar")
        a['laco'] = True; L.diz(S, f"  {f['nome']} laça a arma no pulso"); return True
    if v == 'apanhar': a.pop('escudo_fora', None); L.diz(S, f"  {f['nome']} apanha o escudo"); return True
    if v == 'tomar':
        e = L.por_nome(S, ac[2])
        if not e or e['estado'] != 'pe' or motivo_tomar(S, f, e) or f['fol'] < 1: return _volta_acao(S, f, f"não há o que tomar de {ac[2]} agora")
        a.setdefault('tomou', []).append(e['nome']); viu(S, 'jeito-punho', f['nome']); _vai_tomar(S, f)
        r = bate(S, f, e, f['punho'], 'na mão', paga=False); a.pop('mudo', None); a.pop('mais', None)
        if not r:
            L.diz(S, f"  a mão de {f['nome']} fecha no ar"); L._golpe_livre(S, f, 'na mão errada', quem=[e]); return True
        x = r['e']
        if ac[3] == 'arma':
            if not solta_arma(S, x): L.diz(S, f"  a arma não sai da mão de {x['nome']}" + (' (está laçada)' if (x.get('av') or {}).get('laco') else '')); return True
            c = f['x'] + J['punho']['n']['casas'] * L.frente(f)
            larg = S['lugar'].get('sem_saida')
            av(x)['arma_em'] = c if not larg else f['x']; x['atv_fora'] = True
            L.diz(S, f"  {f['nome']} toma a arma de {x['nome']}: ela cai na casa {av(x)['arma_em']}")
        else:
            bens = [b for b, n in (x.get('carga') or {}).items() if n > 0 and b.split(':')[0] in ('cura', 'mana', 'poção', 'veneno', 'frasco-fogo', 'frasco-ácido')] or [b for b, n in (x.get('carga') or {}).items() if n > 0 and b.startswith(('cura', 'frasco'))]
            if not bens and x.get('doses'): x['doses'] -= 1; f['doses'] = f.get('doses', 0) + 1; L.diz(S, f"  {f['nome']} toma uma dose de {x['nome']}")
            elif not bens: L.diz(S, f"  a mão de {f['nome']} não acha frasco nenhum em {x['nome']}")
            else:
                b = sorted(bens)[-1]; x['carga'][b] -= 1; f.setdefault('carga', {}); f['carga'][b] = f['carga'].get(b, 0) + 1; L.diz(S, f"  {f['nome']} toma um frasco de {x['nome']}")
        return True
    if v == 'erguer':
        if jeito(S, f, w) != 'malho' or f['fol'] < 1 or _dentro_dele(S, f): return _volta_acao(S, f, f"{f['nome']} não consegue erguer o malho agora")
        f['fol'] -= 1; a['malho'] = [f['turnos_n'], ac[2] or '']; viu(S, 'jeito-malho', f['nome']); L.diz(S, f"  {f['nome']} ergue o malho sobre a cabeça, e fica"); return True
    if v == 'esticar':
        if jeito(S, f, w) != 'arco' or f['fol'] < 1 or f['recarga']: return _volta_acao(S, f, f"{f['nome']} não consegue esticar a corda agora")
        f['fol'] -= 1; a['corda'] = [ac[2], ac[3], f['turnos_n']]; viu(S, 'jeito-arco', f['nome']); L.diz(S, f"  {f['nome']} estica a corda em {ac[2]}, e não solta"); return True
    if v == 'recarregar':
        if not tem_besta(S, f) or f['recarga'] <= 0: return _volta_acao(S, f, f"a besta de {f['nome']} não pede recarga agora")
        n = _recarrega(S, f); f['recarga'] = max(0, f['recarga'] - 1); f['var_mais'] = n - 1; L.diz(S, f"  {f['nome']} recarrega a besta" + (f' com o inimigo colado (custa {n} ações)' if n > 1 else '')); return True
    if v == 'carregar':
        o = L.por_nome(S, ac[2])
        if not o or o['estado'] != 'pe' or o['recarga'] <= 0 or L.dist(f, o) > 1: return _volta_acao(S, f, f"a besta de {ac[2]} já não pede a sua mão")
        o['recarga'] -= 1; L.diz(S, f"  {f['nome']} carrega a besta de {o['nome']}"); return True
    if v == 'arremessar':
        e = L.por_nome(S, ac[2]); n = TP['azagaia']['n']
        if a.get('laco') or jeito(S, f, w) != 'azagaia' or not e or e['estado'] != 'pe' or not n['de'] <= L.dist(f, e) <= n['ate']: return _volta_acao(S, f, f"a azagaia de {f['nome']} não alcança {ac[2]} agora")
        a['voa'] = True; viu(S, 'tipo-azagaia', f['nome'])
        bate(S, f, e, dict(w, alcance=n['ate']), 'o arremesso'); a.pop('voa', None)
        if f['estado'] == 'pe': f['sem_arma'] = True; f['atv_fora'] = True; a['arma_em'] = e['x']
        return True
    if v == 'armar':
        if a.get('laco') or jeito(S, f, w) != 'besta-de-soleira' or f['recarga'] or abs(ac[2] - f['x']) > 1: return _volta_acao(S, f, f"{f['nome']} não consegue armar a besta agora")
        S.setdefault('av_casa', []).append([ac[2], f['nome'], w.get('item'), 'soleira', 999])
        f['sem_arma'] = True; f['atv_fora'] = True; a['arma_em'] = ac[2]; a['soleira_w'] = copy.copy(w); viu(S, 'tipo-besta-de-soleira', f['nome'])
        f['var_mais'] = 1; L.diz(S, f"  {f['nome']} arma a besta na casa {ac[2]}"); return True
    return False


# ---------- os números ----------
@G.em('luta.fixo', 55)
def _fixo(S, f, qual, w, alvo): return sum(fn(S, f, qual, w, alvo) or 0 for fn in _os_tres('fixo'))


def p_fixo(S, f, qual, w, alvo):
    L = _L(); a = f.get('av') or {}; v = 0
    if qual == 'acerto':
        wm = w or L.arma_de(S, f); k = jeito(S, f, wm); v += a.get('mais', 0)
        if alvo is not None and _dentro_de(S, alvo) is f:
            wf = L.arma_de(S, f); fam = familia(S, wf); pesada = wf['maos'] == 2 or wf.get('haste') or fam and T.FAMILIAS.get(fam, {}).get('peso') == 'pesada'
            n = J['adaga']['n']; v += n['media'] if f.get('bicho') and f.get('ocupa', 1) > 1 or not pesada and T.FAMILIAS.get(fam, {}).get('peso') == 'media' else n['pesada'] if pesada else 0
        if alvo is not None and (d := _dentro_de(S, alvo)) is not None and d is not f and L.dist(f, alvo) <= 1: v += J['adaga']['n']['outros']
        if k == 'arco' and S.get('av_corda') == f['nome']: v += J['arco']['n']['mira']
        if teima(S, f) if f['fol'] <= 0 else False:
            v += perdoa(f)
        q = a.get('barba')
        if q and q[1] == f['turnos_n'] and alvo is not None and alvo['nome'] != q[0]: v -= 4
        if k == 'lança' and alvo is not None and L.entre(S, f, alvo) and S['lugar'].get('alto') != f['lado'] and _ombro(S, f, alvo): v -= T.ENTRE
        larg = S['lugar'].get('largura')
        if larg and larg <= 2:
            if k == 'montante': v += J['montante']['n']['aperto']
            if k == 'mangual': v -= 4
        if any(o['x'] == f['x'] and jeito(S, o) == 'montante' and (o.get('av') or {}).get('girou') for o in _aliados(S, f)): v += J['montante']['n']['aliado']
        q = a.get('preso_ferro')
        if q and q[2] == 'bico': v += TP['bico-de-corvo']['n']['pena']
        q = (S.get('martelada') or {}).get(L.arma_de(S, f).get('item'))
        if q: v += J['martelo']['n']['arma']
    elif qual == 'defesa':
        k = jeito(S, f); wf = L.arma_de(S, f)
        if k == 'espada' and modo(f, 'espada', 'corte') != 'corte': v += J['espada']['n']['defesa']
        if a.get('malho'): v += J['malho']['n']['defesa']
        if f['fol'] <= 0 and teima(S, f): v += J['maça']['n']['guarda']
        if a.get('aberto') is not None and a['aberto'] >= f['turnos_n']: v += J['lança']['n']['aberto']
        if alvo is not None:
            if _cai_malho(S, alvo, L.arma_de(S, alvo), ''): v -= L.guarda_de(S, f)[0]
            if jeito(S, alvo) == 'mangual' and (g := L.guarda_de(S, f))[1] is not wf: v -= g[0] - wf['aparo']
            if k == 'montante': v += devolve_flanco(S, f, alvo)
    return v


@G.em('luta.pilha', 55)
def _pilha(S, a, e, w): return sum(fn(S, a, e, w) or 0 for fn in _os_tres('pilha'))


def p_pilha(S, a, e, w):
    if a['fol'] < w['folego'] and (S.get('gv') or {}).get('nega') != 'maça' and teima(S, a) and w is _L().arma_de(S, a): return J['maça']['n']['pilha']      # sem braço para segurar, o peso cai inteiro
    return J['malho']['n']['pilha'] * (.5 if (S.get('gv') or {}).get('nega') == 'malho' else 1) if _cai_malho(S, a, w) else 0


@G.em('luta.dado', 10)
def _dado_guarda(j, S, a, e, w, df, bon):
    if S.get('av_sonda'): raise _Sonda(df, bon)
    gv = S['gv']
    if _cai_malho(S, a, w): gv['sem_guarda'] = True; gv['malho'] = True
    fam = peca(S, w).get('familia')
    if fam and T.FAMILIAS.get(fam, {}).get('peso') == 'pesada' and jeito(S, e) == 'sabre' and _L().guarda_de(S, e)[1] is _L().arma_de(S, e): gv['sem_guarda'] = True      # o sabre não apara arma pesada (o escudo apara)
    if jeito(S, a, w) == 'mangual' and e.get('escudo'): gv['sem_escudo'] = True; viu(S, 'tipo-mangual', a['nome'])


@G.em('luta.dado', 50)
def _dado(j, S, a, e, w, df, bon):
    for fn in _os_tres('dado'):
        r = fn(j, S, a, e, w, df, bon)
        if r is not None: j = r
    return j


@G.em('luta.protecao', 90)
def _protecao(prot, S, a, e, w, pc):
    if not pc: return prot
    if S['gv'].get('nega') == 'espada': prot *= max(1, T.MATRIZ['corte'].get(pc['material'], 1) / T.MATRIZ.get(w['golpe'], {}).get(pc['material'], 1))      # quem conhece fechou os braços sobre a junta: a ponta e o pomo acham o que o corte acharia
    fs = [x for fn in _os_tres('fator') for x in (fn(S, a, e, w, pc) or ())]
    if not fs: return prot
    b = pc['rd'] * T.MATRIZ.get(w['golpe'], {}).get(pc['material'], 1) / (2 if S['gv']['crit'] and not _L().tem(e, 'couraça') else 1)
    return max(.01, min([prot] + [max(T.NU, b / 4 if p is None else 0, b * x) for x, p in fs]))


def p_fator(S, a, e, w, pc):
    out = []
    if w['distancia'] and jeito(S, a, w) == 'besta' and _L().dist(a, e) <= 1 and (S.get('gv') or {}).get('nega') != 'besta': viu(S, 'jeito-besta', a['nome']); out.append((J['besta']['n']['protecao'], None))
    if tem_tipo(S, a, 'bico-de-corvo', w) and pc['material'] in ('malha', 'placa'): out.append((TP['bico-de-corvo']['n']['protecao' if pc['material'] == 'malha' else 'placa'], None))
    return out


@G.em('luta.dano', 70)
def _dano(dano, S, a, e, w):
    for fn in _os_tres('dano'):
        r = fn(dano, S, a, e, w)
        if r is not None: dano = r
    return dano


def p_dano(dano, S, a, e, w):
    x = a.get('av') or {}
    if x.get('mudo'): return 0
    if x.get('meio'): return dano * TP['mangual']['n']['volta']
    gv = S.get('gv') or {}; k = jeito(S, a, w)
    if k == 'gola-de-ronda' and _agarra(S, a, e, w): return dano * TP['gola-de-ronda']['n']['dano']
    if k == 'espada' and modo(a, 'espada') == 'pomo': return dano * J['espada']['n']['pomo']
    if _peca_malhada(S, a, e, w): return dano * J['martelo']['n']['dano']
    return dano


def _agarra(S, a, e, w):
    """este golpe de gola fecha? Gente do tamanho dele ou menor, sem outro ferro no corpo; quem o jogador não comanda só agarra com um dos seus de pé (sozinho, segurar é não bater)"""
    gv = S.get('gv') or {}
    return not (gv.get('livre') or gv.get('extra') or gv.get('estado') or (a.get('av') or {}).get('gola') or e.get('ferro')) and e.get('ocupa', 1) <= a.get('ocupa', 1) and bool(a.get('controla') or _aliados(S, a))


# ---------- o martelo ----------
def _peca_malhada(S, a, e, w):
    """(a parte, o dict da peça vestida, a chave) que este golpe de a malha em e, ou None"""
    L = _L(); gv = S.get('gv') or {}
    if jeito(S, a, w) not in ('martelo', 'martelo-de-dois-oficios') or gv.get('livre') or gv.get('extra'): return None
    m = modo(a, 'martelo')
    if not a.get('controla'):
        pc = e['partes'].get('tronco')
        m = ['tronco', None] if (w.get('mao') or 0) >= 4 and pc and pc.get('cat', 0) > w['cat'] and ((S.get('martelada') or {}).get(pc.get('item')) or [0, 0])[1] < 2 and (_aliados(S, a) or e['pv'] > e['pvmax'] * .6) else None
    if not m or m[1] and m[1] != e['nome']: return None
    q = m[0]
    if q == 'escudo': pc = e.get('escudo'); k = pc and pc['item']
    elif q == 'arma': pc = L.arma_de(S, e); k = pc.get('item') if familia(S, pc) not in (None, 'punho') and not e['sem_arma'] else None
    else: pc = e['partes'].get(q); k = pc and pc['item']
    if not k or k not in S['itens'] or S['itens'][k]['dur'][0] <= 0: return None
    if e.get('bicho') and (S.get('martelada') or {}).get(k): return None
    return q, pc, k


def _malha(S, a, e, w):
    L = _L(); r = _peca_malhada(S, a, e, w)
    if not r or e['estado'] != 'pe': return      # quem já caiu não leva efeito nem frase
    if (o_ := _mod('armas_olho')) and o_.nega(S, e, a, 'martelo'): return      # quem conhece gira o corpo na batida
    q, pc, k = r; it = S['itens'][k]; n = J['martelo']['n']; M = S.setdefault('martelada', {})
    antes = M.get(k); vezes = (antes[1] if antes else 0) + 1
    if not antes and a.get('id') and it.get('feito_por') == a['id']: vezes = 2; L.diz(S, f"    {a['nome']} sabe onde esta peça trinca: a primeira já vale pela segunda")
    M[k] = ['malhar', vezes, S['r'] + 1]; viu(S, 'jeito-martelo', a['nome'])
    d = it['dur'][0]; it['dur'][0] = max(1, d - math.ceil(n['dur'] * it['dur'][1]))
    L.diz(S, f"    o golpe é na peça: {it['nome']} de {e['nome']} perde {d - it['dur'][0]} de durabilidade ({it['dur'][0]} de {it['dur'][1]})")
    if vezes > 2 or e.get('bicho') and antes: return
    if q == 'arma':
        if vezes == 1: L.diz(S, f"    a arma de {e['nome']} fica torta: {n['arma']} no golpe até o fim da luta")
        elif solta_arma(S, e): L.diz(S, f"    a arma cai da mão de {e['nome']}")
    elif q == 'escudo': L.diz(S, f"    o escudo de {e['nome']} " + ('conta metade' if vezes == 1 else 'não conta mais'))
    else:
        import reacoes; reacoes.racha(S, e, q, 2 if vezes == 1 else 99); L.diz(S, f"    a peça racha em {e['nome']}" + ('' if vezes == 1 else ' e fica rachada'))


# ---------- o golpe feito ----------
@G.em('luta.golpeou', 55)
def _golpeou(S, a, e, w, dano, parte):
    for fn in _os_tres('golpeou'): fn(S, a, e, w, dano, parte)


def p_golpeou(S, a, e, w, dano, parte):
    L = _L(); gv = S.get('gv') or {}; livre = gv.get('livre') or ''; proprio = not gv.get('extra') and livre in PROPRIO
    k = jeito(S, a, w); ea = e.get('av') or {}
    if dano >= J['malho']['n']['quebra'] * e['pvmax'] and ea.pop('malho', None): L.diz(S, f"    o golpe derruba o malho dos braços de {e['nome']}: a ação e o fôlego se foram")
    if dano >= .10 * e['pvmax'] and ea.get('gola'): _solta_gola(S, e)
    if livre == 'o arremesso':
        if dano > 0 and e['estado'] == 'pe' and _ferro(S, e, a, w, 'azagaia'): import reacoes; reacoes.poe(S, e, 'lento', 2, a['nome']); L.diz(S, f"    a azagaia fica na carne de {e['nome']}: lento até `livrar`")
        return
    if proprio and k in ('espada', 'montante'): viu(S, 'jeito-' + k, a['nome'])
    if proprio and dano > 0 and not livre:
        x = a.get('av')
        if x is not None or k:
            x = av(a); x['g'] = dano
    if dano > 0 and k == 'alabarda': _na_ponta(S, a, e, livre)
    if not proprio: return
    x = a.get('av') or {}
    if _cai_malho(S, a, w):
        x.pop('malho'); L.diz(S, f"    o malho cai: ninguém o apara")
        if dano > 0 and e['estado'] == 'pe':
            import habilidade
            if habilidade._move(S, a, e): habilidade._desliza(S, e, L.frente(a), 1)
    if k == 'montante': av(a)['girou'] = True
    if k == 'adaga':
        d = x.get('dentro')
        if d and d[0] != e['nome'] and dano > 0: av(a).pop('dentro')
        if dano > 0 and e['estado'] == 'pe' and L.dist(a, e) <= 1 and a.get('turnos_n', 0) >= x.get('fora_ate', 0):
            if (not d or d[0] != e['nome']) and (o_ := _mod('armas_olho')) and o_.nega(S, e, a, 'adaga'): av(a)['fora_ate'] = a.get('turnos_n', 0) + J['adaga']['n']['fora']; return      # quem conhece dá o passo atrás junto com ele: não entra, e perde a vez como quem foi tirado
            av(a)['dentro'] = [e['nome'], a['x'], e['x']]; viu(S, 'jeito-adaga', a['nome']); diz1(S, a, 'dentro', f"    {a['nome']} passa para dentro da guarda de {e['nome']}")
    if k == 'maça': _cansa(S, a, w)
    if k == 'espada' and modo(a, 'espada') == 'pomo': _pomo_gasta(S, a, w)
    if k in ('martelo', 'martelo-de-dois-oficios'): _malha(S, a, e, w)
    if tipo(S, w) == 'martelo-de-dois-oficios': av(a)['bateu_boca'] = w.get('item')
    if k == 'lança' and dano > 0 and e['estado'] == 'pe' and not livre and gv.get('nega') != 'lança' and _ombro(S, a, e): av(e)['pregado'] = S['r'] + 1; viu(S, 'jeito-lança', a['nome']); L.diz(S, f"    {e['nome']} fica pregado: não contorna nem passa até o fim da rodada {S['r'] + 1}")
    if k == 'bico-de-corvo' and dano > 0 and e['estado'] == 'pe':
        pc = e['partes'].get(parte)
        if pc and pc['material'] in ('malha', 'placa') and L.inteiro(S, pc['item']) and _ferro(S, e, a, w, 'bico'):
            av(a)['preso_bico'] = e['nome']; viu(S, 'tipo-bico-de-corvo', a['nome']); L.diz(S, f"    o bico FICA em {e['nome']}: {TP['bico-de-corvo']['n']['pena']} no golpe dele")
    if k == 'gola-de-ronda' and e['estado'] == 'pe' and _agarra(S, a, e, w):
        if poe1(S, e, 'preso', 1, a['nome']):
            av(a)['gola'] = [e['nome'], TP['gola-de-ronda']['n']['turnos']]; _ferro(S, e, a, w, 'gola'); viu(S, 'tipo-gola-de-ronda', a['nome']); L.diz(S, f"    a gola fecha no pescoço de {e['nome']}")
    if x.get('gola') and e['estado'] == 'pe' and e['nome'] == x['gola'][0] and e['pv'] < e['pvmax'] / 2: L._moral(S, e, 'ferido_grave')
    if k == 'sabre' and dano > 0 and not livre and modo(a, 'sabre') != 'nao atravessar' and x.get('x_t') is not None and a['x'] != x['x_t']:
        nx = e['x'] + L.frente(a); import reacoes
        if e['estado'] == 'pe' and reacoes.pode_saltar(S, a, nx) and L._livre(S, a, nx, False) == 'sim':
            de = a['x']; a['x'] = nx; viu(S, 'tipo-sabre', a['nome']); L.diz(S, f"    {a['nome']} atravessa e sai do outro lado de {e['nome']}")
            if not any(n == a['nome'] for n, _ in e['golpeado']): e['golpeado'].append([a['nome'], False])
            L._pisou(S, a, de, anda=a['nome'])


def _pomo_gasta(S, a, w):
    """o pomo: a própria lâmina na mão, 1 de durabilidade por golpe que acerta"""
    it = peca(S, w); k = w.get('item'); antes = (it.get('dur') or [0])[0]
    _L()._gasta(S, a, w, 1)
    if it.get('dur') and it['dur'][0] < antes:
        import materiais_defeito as D_; D_.tirou(S, a, k, 'dur', antes - it['dur'][0])


def _cansa(S, a, w):
    """a maça que teima: cada ponto de fôlego que falta custa PV, em vez de parar para respirar"""
    falta = w['folego'] - max(0, a['fol'])
    if falta > 0 and teima(S, a):
        cobra_dono(S, a, w.get('item'), J['maça']['n']['pv'] * falta); a['fol'] += falta; x = av(a); x['teimou'] = x.get('teimou', 0) + 1; viu(S, 'jeito-maça', a['nome'])


@G.em('luta.errou', 55)
def _errou(S, a, e, w):
    for fn in _os_tres('errou'): fn(S, a, e, w)


def p_errou(S, a, e, w):
    L = _L(); gv = S.get('gv') or {}; livre = gv.get('livre') or ''; proprio = not gv.get('extra') and livre in PROPRIO
    ap = gv.get('aparado')
    if e['punho'].get('mao', 0) >= 2 and not e.get('bicho') and pode_tomar(S, e): av(e).setdefault('errou_em_mim', {})[a['nome']] = S['r']
    if ap and jeito(S, a, w) == 'alabarda': _na_ponta(S, a, e, livre)      # aparou, mas a haste já o parou
    if livre == 'o arremesso':
        if ap and e.get('escudo') and not (e.get('av') or {}).get('escudo_fora'): av(e)['escudo_fora'] = 'azagaia'; L.diz(S, f"    a azagaia crava no escudo de {e['nome']}: ele não conta até `livrar`")
        return
    k = jeito(S, a, w)
    if k == 'mangual' and livre != 'a bola que volta' and (gv.get('falha') or gv.get('falta', 0) >= TP['mangual']['n']['erro']): _bola(S, a, w)
    if not proprio: return
    x = a.get('av') or {}
    if _cai_malho(S, a, w): x.pop('malho'); L.diz(S, "    o malho cai no chão")
    if k == 'montante': av(a)['girou'] = True
    if k == 'maça': _cansa(S, a, w)
    if k == 'machado' and ap:
        av(a)['barba'] = [e['nome'], a['turnos_n']]; viu(S, 'jeito-machado', a['nome'])
        if (o_ := _mod('armas_olho')) and o_.nega(S, e, a, 'machado'): pass      # quem conhece a barba gira o braço e a solta: a guarda fica, e o machado ficou preso ali do mesmo jeito
        else:
            fl = _mod('armas_ess').fala_de(S, a, w) or ('', 0)      # o tempo e, da voz para cima, o vento já dão a vez a mais
            q = J['machado']['n']['teto_voz' if fl[0] == 'tempo' or (fl[0] == 'vento' and fl[1] >= 2) else 'teto']
            av(e)['guarda_tira'] = [q, S['r']]; L.diz(S, f"    a barba do machado prende e puxa: a guarda de {e['nome']} cai até {q} até o fim da rodada")
    if ap and jeito(S, e) == 'quebra-lâmina' and L.guarda_de(S, e)[1] is L.arma_de(S, e):
        we = L.arma_de(S, e); x = av(e); fam = familia(S, w)
        if w['maos'] == 1 and w['golpe'] in ('corte', 'ponta') and fam and T.FAMILIAS.get(fam, {}).get('peso') != 'pesada':
            if x.get('dentes_r') != S['r'] and x.get('dentes', 0) < TP['quebra-lâmina']['n']['luta'] and solta_arma(S, a):
                x['dentes_r'] = S['r']; x['dentes'] = x.get('dentes', 0) + 1; a['atv_fora'] = True; av(a)['presa_dentes'] = e['nome']; viu(S, 'tipo-quebra-lâmina', e['nome'])
                L.diz(S, f"    os dentes de {e['nome']} prendem a arma de {a['nome']}: `livrar`, ou sacar outra")
        else: L._gasta(S, e, we, 2); L.diz(S, f"    a arma grande passa pelos dentes: a quebra-lâmina de {e['nome']} perde 2 de durabilidade")


def _na_ponta(S, a, e, livre):
    """a haste fincada, com um dos seus atrás: quem ela alcança ao chegar (ferido ou aparando) não passa da ponta nesta rodada"""
    if livre != 'o alcance bate primeiro' or e['estado'] != 'pe' or not (a.get('av') or {}).get('firme') or a['av'].get('x_t') != a['x'] or not guarda_alguem(S, a): return
    if (o_ := _mod('armas_olho')) and o_.nega(S, e, a, 'alabarda'): a['reac'] = 0; return      # quem conhece levanta a haste com o braço e passa por baixo, e ela não volta a tempo de outro
    av(e)['haste'] = [S['r'], a['nome']]; viu(S, 'jeito-alabarda', a['nome']); _L().diz(S, f"    a haste de {a['nome']} segura {e['nome']} na ponta: não chega mais perto nesta rodada")


def _bola(S, a, w):
    """a bola que volta: metade de um golpe no aliado colado mais perto, ou em quem a roda"""
    L = _L(); gente = sorted((o for o in _aliados(S, a) if L.dist(o, a) <= 1), key=lambda o: (L.dist(o, a), o['nome']))
    viu(S, 'tipo-mangual', a['nome'])
    if gente:
        L.diz(S, f"    a bola dá a volta e procura {gente[0]['nome']}"); av(a)['meio'] = True
        L.golpe(S, a, gente[0], w, livre='a bola que volta'); av(a).pop('meio', None)
    else:
        q = min(int(G_(a, a) * TP['mangual']['n']['volta']), a['pv'] - 1)
        if q > 0:
            a['pv'] -= q; S['dano_r'] += q / a['pvmax']; L.diz(S, f"    a bola dá a volta e acerta o próprio {a['nome']}: {q} ({a['pv']}/{a['pvmax']})")


@G.em('luta.caiu', 55)
def _caiu(S, e):
    for fn in _os_tres('caiu'): fn(S, e)


def p_caiu(S, e):
    L = _L(); x = e.get('av')
    if x:
        for k in ('malho', 'corda', 'dentro'): x.pop(k, None)
        if x.get('gola'): _solta_gola(S, e)
    culpado = L.por_nome(S, e.get('agressor') or '')
    if not culpado or culpado['estado'] != 'pe' or culpado['lado'] == e['lado']: return
    for o in L.de_pe(S, e['lado']):
        if o is e or jeito(S, o) != 'lança' or not min(o['x'], culpado['x']) < e['x'] < max(o['x'], culpado['x']): continue
        w = L.arma_de(S, o); a = av(o)
        if a.get('vingou') == S['r'] or not any(y[0] is culpado for y in L.alvos(S, o, w, cerco=False)): continue
        if (o_ := _mod('armas_olho')) and o_.nega(S, culpado, o, 'lança', o_.O.SAI_DA_VINGANCA): continue
        a['vingou'] = S['r']; a['aberto'] = o['turnos_n']; viu(S, 'jeito-lança', o['nome']); L.diz(S, f"    caiu o da frente: a lança de {o['nome']} responde, e ele fica aberto")
        bate(S, o, culpado, w, 'a lança que vinga', paga=False)


@G.em('luta.pisou', 55)
def _pisou(S, f, de):
    r = False
    for fn in _os_tres('pisou'): r = bool(fn(S, f, de)) or r
    return r


def p_pisou(S, f, de):
    L = _L(); para = False
    for e in list(L.inimigos(S, f)):
        if fechada(S, e) and abs(de - e['x']) <= J['alabarda']['n']['alcance'] < abs(f['x'] - e['x']):
            e['reac'] -= 1; viu(S, 'jeito-alabarda', e['nome']); bate(S, e, f, L.arma_de(S, e), 'a cancela', paga=False)
            if f['estado'] != 'pe': return True
    for c in list(S.get('av_casa') or ()):
        if c[3] == 'soleira' and c[0] == f['x']:
            S['av_casa'].remove(c); dono = L.por_nome(S, c[1]); w = ((dono or {}).get('av') or {}).get('soleira_w')
            if not w: continue
            L.diz(S, f"  {f['nome']} pisa o gancho da soleira: o virote sai")
            x = av(dono); x['mais'] = TP['besta-de-soleira']['n']['acerto']; est = dono['estado']; dono['estado'] = 'pe'
            L.golpe(S, dono, f, dict(w, alcance=99), livre='a soleira'); dono['estado'] = est; x.pop('mais', None)
            if f['estado'] != 'pe': return True
    if S.get('anda') == f['nome']:
        for a in L.inimigos(S, f):
            q = (a.get('av') or {}).get('corda')
            if not q or q[0] != f['nome'] or q[1] != 'anda' or a['sem_arma']: continue
            w = L.arma_de(S, a)
            if not w['distancia'] or not any(x[0] is f for x in L.alvos(S, a, w)): continue
            av(a).pop('corda'); pv = f['pv']; L.diz(S, f"  {f['nome']} dá o primeiro passo: a corda de {a['nome']} solta"); _da_corda(S, a, f, w)
            if f['pv'] < pv or f['estado'] != 'pe': para = True
    return para


@G.em('luta.barra', 55)
def _barra(S, f, nx): return any(fn(S, f, nx) for fn in _os_tres('barra'))


def p_barra(S, f, nx):
    L = _L()
    if L._no_ar(S, f): return False
    q = (f.get('av') or {}).get('haste')
    if q and q[0] == S['r'] and (o := L.por_nome(S, q[1])) and o['estado'] == 'pe' and abs(nx - o['x']) < L.dist(f, o): return True      # seguro na ponta da haste
    q = (f.get('av') or {}).get('pregado')
    for e in L.inimigos(S, f):
        if e['x'] == nx and (fechada(S, e) or q is not None and q >= S['r']): return True
    return False


@G.em('luta.bateu', 55)
def _bateu(S, a, e, casas, dx):
    for fn in _os_tres('bateu'): fn(S, a, e, casas, dx)


@G.em('luta.vai_lancar', 65)
def _vai_lancar(S, f, k, alvo):
    for fn in _os_tres('vai_lancar'):
        r = fn(S, f, k, alvo)
        if r is not None: return r


def _da_corda(S, a, e, w):
    """a flecha que esperava sai, já mirada"""
    S['av_corda'] = a['nome']
    try: return bate(S, a, e, w, 'a corda')
    finally: S.pop('av_corda', None)


def p_vai_lancar(S, f, k, alvo):
    L = _L()
    for a in L.inimigos(S, f):
        q = (a.get('av') or {}).get('corda')
        if not q or q[0] != f['nome'] or q[1] != 'lanca' or a['estado'] != 'pe' or a['sem_arma']: continue
        w = L.arma_de(S, a)
        if not w['distancia'] or not any(x[0] is f for x in L.alvos(S, a, w)): continue
        av(a).pop('corda'); pv = f['pv']; r = _da_corda(S, a, f, w)
        if f['estado'] != 'pe' or r and r['e'] is f and pv - f['pv'] >= J['arco']['n']['pv'] * f['pvmax']:
            L.diz(S, f"    a flecha chegou antes: o feitiço de {f['nome']} não sai (a Mana fica)"); return 'a flecha chegou antes'


@G.em('luta.feitico', 55)
def _feitico(dano, S, a, e, k, elemento):
    for fn in _os_tres('feitico'):
        r = fn(dano, S, a, e, k, elemento)
        if r is not None: dano = r
    return dano


@G.em('luta.feiticou', 55)
def _feiticou(S, a, e, dano, k, elemento):
    for fn in _os_tres('feiticou'): fn(S, a, e, dano, k, elemento)


@G.em('luta.cura', 70)
def _cura(g, S, e, de, tipo_, k):
    for fn in _os_tres('cura'):
        r = fn(g, S, e, de, tipo_, k)
        if r is not None: g = r
    return g


@G.em('luta.recusa', 50)
def _recusa(S, f, ac):
    for fn in _os_tres('recusa'):
        r = fn(S, f, ac)
        if r is not None: return r


def p_recusa(S, f, ac):
    if ac[0] == 'golpe' and modo(f, 'besta') == 'preso' and jeito(S, f) == 'besta' and _L().dist(f, ac[1]) > 1: return f"{f['nome']} guarda o virote: o gatilho está preso"


# ---------- a tela ----------
@G.em('luta.linha', 55)
def _linha(S, f): return [x for fn in _os_tres('linha') for x in (fn(S, f) or ())]


def p_linha(S, f):
    a = f.get('av')
    if not a: return []
    out = []
    if d := _dentro_de(S, f): out.append(f"dentro da guarda de {d['nome']}")
    if a.get('malho'): out.append('malho no alto')
    if a.get('corda'): out.append(f"a corda em {a['corda'][0]}")
    if a.get('gola'): out.append(f"gola em {a['gola'][0]}")
    if a.get('preso_ferro'): out.append({'azagaia': 'azagaia na carne', 'bico': 'bico cravado', 'gola': 'na gola'}[a['preso_ferro'][2]])
    if a.get('presa_dentes'): out.append('arma presa nos dentes')
    if a.get('arma_em') is not None: out.append(f"arma na casa {a['arma_em']}")
    if a.get('escudo_fora'): out.append('escudo no chão' if a['escudo_fora'] == 'chao' else 'azagaia no escudo')
    if jeito(S, f) == 'besta' and not f['recarga']: out.append('virote pronto' + (', gatilho preso' if modo(f, 'besta') == 'preso' else ''))
    if a.get('laco'): out.append('arma laçada')
    if a.get('guarda_tira') and S['r'] <= a['guarda_tira'][1]: out.append(f"guarda -{a['guarda_tira'][0]}")
    if a.get('haste') and a['haste'][0] == S['r']: out.append(f"seguro na haste de {a['haste'][1]}")
    return out


@G.em('luta.opcoes', 55)
def _opcoes(S, f):
    out = [x for fn in _os_tres('opcoes') for x in (fn(S, f) or ())]
    return sorted(out, key=lambda o: not o['pode'])[:3]


def _op(k, nome, ordem, faz, preco): return dict(k='av/' + k, nome=nome, ordem=ordem, faz=faz, preco=preco, pode=True, porque='')


def p_opcoes(S, f):
    """até 3 linhas: só o que cabe agora, com o custo e a chance. Olhar não muda nada"""
    L = _L(); w = L.arma_de(S, f); k = jeito(S, f, w); a = f.get('av') or {}; vis = L.inimigos(S, f); perto = _colado(S, f); out = []
    if f.get('bicho') or not vis: return []
    if f['recarga'] > 0 and perto and tem_besta(S, f): out.append(_op('besta', J['besta']['nome'], 'recarregar', 'o virote volta à calha com o inimigo colado; sem isto, a mão que sobra luta com a faca', f"{_recarrega(S, f)} ações"))
    if a.get('presa_dentes') or a.get('preso_ferro') or a.get('escudo_fora') == 'azagaia':
        out.append(_op('livrar', 'livrar', 'livrar', 'tira o que a arma do outro deixou em você', '1 ação')); q = a.get('preso_ferro')
        if q and q[2] == 'gola' and not a.get('presa_dentes') and not _forte(S, f, q[0]): out[-1].update(pode=False, porque=_porque_gola(S, f, q[0]))
    alvo = min(vis, key=lambda e: L.dist(e, f))
    if f['punho'].get('mao', 0) >= 2 and pode_tomar(S, f):
        e = next((e for e in perto if not motivo_tomar(S, f, e) and familia(S, L.arma_de(S, e)) not in (None, 'punho')), None)
        if e: c = chance_tomar(S, f, e); out.append(_op('tomar', 'tomar a arma', f"tomar a arma de {e['nome']}", 'sem dano; errando, ele bate de graça' + (f'; chance {_pct(c)}' if c is not None else ''), '1 ação e 1 de fôlego'))
    if k == 'espada':
        m = modo(f, 'espada', 'corte'); b = 'corte' if m != 'corte' else 'ponta'
        out.append(_op('espada', J[k]['nome'], f'empunhar {b}', f"ponta acha o elo da malha; pomo amassa placa (7/10); fora do corte, {J[k]['n']['defesa']} na Defesa e sem escudo. Agora: {m}", 'sem ação'))
        if a.get('troca_t') == f['turnos_n']: out[-1].update(pode=False, porque='uma troca de boca por turno')
    elif k == 'maça': out.append(_op('maça', J[k]['nome'], 'respirar' if modo(f, 'maça') == 'teimar' else 'teimar', f"sem fôlego, o golpe sai; cada ponto que falta custa {round(100 * J[k]['n']['pv'])}% do PV máximo", 'sem ação'))
    elif k in ('martelo', 'martelo-de-dois-oficios'): out.append(_op('martelo', J['martelo']['nome'], f"malhar o peito em {alvo['nome']}", f"{round(100 * J['martelo']['n']['dano'])}% do dano no homem; a peça perde {round(100 * J['martelo']['n']['dur'])}% e racha", 'sem ação'))
    elif k == 'malho' and not a.get('malho') and not _dentro_dele(S, f): out.append(_op('malho', J[k]['nome'], f"erguer o malho em {alvo['nome']}", f"o golpe do próximo turno não se apara (só quem conhece o jeito o apara) e fere +{round(100 * J[k]['n']['pilha'])}%; até lá {J[k]['n']['defesa']} na Defesa", '1 ação e 1 de fôlego'))
    elif k == 'arco' and not a.get('corda'):
        m = next((e for e in vis if e.get('feiticos')), None)
        out.append(_op('arco', J[k]['nome'], f"esticar em {(m or alvo)['nome']} se {'lança' if m else 'anda'}", 'a flecha espera essa coisa dele; se não vier, perdeu', '1 ação e 1 de fôlego'))
    elif k == 'besta': out.append(_op('besta', J[k]['nome'], 'gatilho solto' if modo(f, 'besta') == 'preso' else 'gatilho preso', 'preso: guarda o virote para quem colar (a 1 casa, a proteção conta sete décimos)', 'sem ação'))
    elif k == 'sabre': out.append(_op('sabre', 'sabre', 'não atravessar' if modo(f, 'sabre') != 'nao atravessar' else 'atravessar', 'andou e feriu, passa para o outro lado do alvo', 'sem ação'))
    elif k == 'azagaia':
        n = TP[k]['n']; e = next((e for e in vis if n['de'] <= L.dist(f, e) <= n['ate']), None)
        if e: c = chance_golpe(S, f, e, dict(w, alcance=n['ate']), 'o arremesso'); out.append(_op('azagaia', 'azagaia', f"arremessar em {e['nome']}", 'fica na carne ou no escudo; a arma fica lá' + (f'; chance {_pct(c)}' if c is not None else ''), '1 ação'))
    elif k == 'besta-de-soleira' and not f['recarga']: out.append(_op('soleira', TP[k]['nome'], f"armar na casa {f['x'] + L.frente(f)}", 'o primeiro que pisar leva o virote', '2 ações'))
    elif k in ('adaga', 'lança', 'montante', 'alabarda', 'machado'): out.append(dict(_op(k, J[k]['nome'], '', J[k]['faz'].split(':')[0].split('. ')[0], 'sozinho'), pode=False, porque='age sozinho'))
    elif k is None and familia(S, w) in J and (w.get('mao') or 0) < 2: out.append(dict(_op('?', '?', '', J[familia(S, w)]['sinal'], ''), pode=False, porque='a mão ainda não sabe: ?'))
    if (o_ := _mod('armas_olho')) and (q := o_.contem(S, f)):
        sim = modo(f, 'conter') == 'conter'; nm = 'não conter o jeito' if sim else 'conter o jeito'
        out.append(_op('conter', nm, nm, 'guarda o fôlego: não contém jeito nenhum' if sim else f"contra {q[0]['nome']}: {o_.O.CONTRA.get(q[1] + '-golpe', o_.O.CONTRA[q[1]])[1]}", 'sem ação' if sim else '1 de fôlego por rodada, quando o golpe vier'))
    if f.get('arma2') and not a.get('laco') and (f['sem_arma'] or k is None): out.append(_op('sacar', 'sacar', 'sacar', 'a reserva vem à mão', '1 ação'))
    return out


@G.em('luta.esconde', 55)
def _esconde(S, o):
    for fn in _os_tres('esconde'): fn(S, o)


def p_esconde(S, o):
    q = (o.get('av') or {}).get('corda')
    if q: q[1] = '?'


@G.em('luta.cenario', 65)
def _cenario(E, S, C):
    for fn in _os_tres('cenario'): fn(E, S, C)


def p_cenario(E, S, C):
    """o mangual faz barulho: o lado que o leva na mão não surpreende ninguém"""
    if not S.get('surpresa'): return
    f = next((f for f in S['L'] if f['lado'] != S['surpresa'] and not f.get('bicho') and tipo(S, _L().arma_de(S, f)) == 'mangual'), None)
    if f: S['surpresa'] = None; _L().diz(S, f"  a corrente do mangual de {f['nome']} se ouve antes dele: não há surpresa")


# ---------- a volta ao mundo ----------
def _pagina_texto(chave):
    q, k = chave.split('-', 1); x = J.get(k) if q == 'jeito' else TP.get(k)
    if not x: return None
    return f"{x['nome']}: {x['faz']}. Ruim: {x['ruim']}. O que a cala: {x['resposta']}."


@G.em('luta.volta', 55)
def _volta(E, S, f, pid, ja): return [x for fn in _os_tres('volta') for x in (fn(E, S, f, pid, ja) or ())]


def p_volta(E, S, f, pid, ja):
    import estado, caderno
    ef = []; a = f.get('av') or {}; L = _L(); p = E['gente'].get(pid) or {}
    for k, m in (S.get('martelada') or {}).items():
        iid = (S['itens'].get(k) or {}).get('id')
        if iid in E['itens']['itens'] and (S['itens'].get(k) or {}).get('dono') == pid: ef.append(['mundo', 'oculto', f'peca/{iid}.usou', 'poe', E['relogio']['dia']])
    if a.get('teimou', 0) >= 3: ef.append(['pessoa', pid, 'cansaco', 'soma', 1]); E['turno']['notas'].append(f"{p.get('nome')}: a maça teimou {a['teimou']} golpes, +1 de cansaço")
    iid = (S['itens'].get(a.get('bateu_boca')) or {}).get('id')
    if iid in E['itens']['itens']: ef.append(['mundo', 'oculto', f'armas_var/boca/{iid}', 'poe', E['relogio']['dia']])
    if p.get('jogador'):
        vezes = dict((p.get('marca') or {}).get('av_viu') or {}); mudou = False
        for chave, quem in (S.get('av_viu') or {}).items():
            outros = [n for n in quem if n != f['nome']]
            if not outros or caderno.sabe(p, 'hab/' + chave) or not (t := _pagina_texto(chave)): continue
            inimigo = any((o := L.por_nome(S, n)) and o['lado'] != f['lado'] for n in outros)
            vezes[chave] = vezes.get(chave, 0) + 1; mudou = True
            if inimigo or vezes[chave] >= 2: ef += caderno.aprende(E, pid, 'hab/' + chave, t)
        if mudou: ef.append(['pessoa', pid, 'marca.av_viu', 'poe', vezes])
    return ef


@G.em('ficha.gente', 55)
def _ficha_gente(E, p, F):
    for fn in _os_tres('ficha'): fn(E, p, F)


@G.em('conserto')
def _no_conserto(E, pid, iid, q):
    for fn in _os_tres('conserto'): fn(E, pid, iid, q)


@G.em('bloco')
def _no_bloco(E, pid, esforco, dorme): return [x for fn in _os_tres('bloco') for x in (fn(E, pid, esforco, dorme) or ())]


@G.em('luta.depois', 55)
def _depois(E, S): return [x for fn in _os_tres('depois') for x in (fn(E, S) or ())]


# ---------- a forja, a peça, o mercado ----------
def _sabe(E, pid, chave):
    import caderno; return caderno.sabe(E['gente'][pid], chave)


NAO_SABE = 'você não sabe fazer feitio com esse nome: ?'      # a mesma para o que existe e o que não existe


def na_peca(E, pid, pc, op):
    """(o forjar) tipo=CHAVE: recusa antes de gastar; sem a página, a mesma frase do nome que não existe"""
    t = op.get('tipo')
    if not t or not G.vale(E): return pc
    sabidos = [k for k in TP if _sabe(E, pid, 'hab/tipo-' + k)]
    if t not in TP or t not in sabidos: sys.exit(NAO_SABE + (f" (os que você sabe: {', '.join(sabidos)})" if sabidos else ''))
    if pc.get('tipo') != 'arma' or pc.get('familia') != TP[t]['familia']: sys.exit(f"{t} é um feitio de {TP[t]['familia']}: `forjar arma {TP[t]['familia']} CATEGORIA tipo={t}`")
    return dict(pc, tipo_fino=t)


def _fino(o): return TP.get(((o or {}).get('peca') or {}).get('tipo_fino'))


@G.em('obra.recusa')
def _obra_recusa(E, pid, o):
    if o.get('tipo') == 'forjar' and _fino(o) and not _sabe(E, pid, 'hab/tipo-' + o['peca']['tipo_fino']): return NAO_SABE


@G.em('obra.materia')
def _obra_materia(mat, E, pid, pc):
    t = TP.get((pc or {}).get('tipo_fino'))
    if not t or not t['mais']: return mat
    out = dict(mat)
    for base, n in t['mais'].items():
        k = next((b for b in out if b.startswith(base + ':')), None) or f"{base}:{min(2, pc.get('cat', 0))}"
        out[k] = out.get(k, 0) + n
    return out


@G.em('obra.abre')
def _obra_abre(E, pid, o, ef):
    if o.get('tipo') == 'forjar' and _fino(o): o['pede'] += 1


@G.em('obra.nasce')
def _obra_nasce(E, pid, o, it):
    if _fino(o) and it.get('tipo') == 'arma': it['tipo_fino'] = o['peca']['tipo_fino']


@G.em('obra.valor')
def _obra_valor(c, E, pid, o):
    import oficio
    m = oficio.ferramentas(E, pid, 'forja').get('martelo') if c is not None else None
    if m and m[1].get('tipo_fino') == 'martelo-de-dois-oficios' and (E['mundo'].get('oculto') or {}).get(f'armas_var/boca/{m[0]}'):
        oficio.na_parte(c, 'tecnica', 'a boca marcada do martelo', TP['martelo-de-dois-oficios']['n']['obra'])
    return c


def ferramenta(E, pid, out):
    """(oficio.ferramentas) o martelo de dois ofícios é martelo de uma categoria abaixo, se não há melhor"""
    if not G.vale(E): return out
    for k, it in sorted(E['itens']['itens'].items()):
        if it.get('tipo_fino') == 'martelo-de-dois-oficios' and it.get('dono') == pid and it['dur'][0] > 0:
            c = dict(it, cat=max(0, it['cat'] - 1), efeitos=[])
            if out['martelo'] is None or out['martelo'][1]['cat'] < c['cat']: out['martelo'] = (k, c)
    return out


@G.em('obra.fechou')
def _obra_fechou(E, pid, iid, o):
    import estado, caderno
    it = E['itens']['itens'].get(iid) or {}
    if it.get('tipo') != 'arma' or not _sabe_quem(E, pid): return []
    fam = it.get('familia'); ef = []; L = []
    if fam in J and sum(1 for x in E['itens']['itens'].values() if x.get('feito_por') == pid and x.get('familia') == fam) >= 3:
        ef += caderno.aprende(E, pid, 'hab/jeito-' + fam, _pagina_texto('jeito-' + fam))
        if ef: L.append(f"Três {fam} das suas mãos: você entende {J[fam]['nome']} por dentro (o caderno).")
    if fam == 'martelo' and not _sabe(E, pid, 'hab/tipo-martelo-de-dois-oficios'):
        e = caderno.aprende(E, pid, 'hab/tipo-martelo-de-dois-oficios', _pagina_texto('tipo-martelo-de-dois-oficios'))
        ef += e; L.append('Com o martelo novo na mão, vem a ideia de um cabo comprido: o martelo de dois ofícios (o caderno).')
    if ef: estado.aplica(E, 'variedade', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{E['gente'][pid]['nome']} aprende com o que forjou")
    return L


def _sabe_quem(E, pid): return bool((E['gente'].get(pid) or {}).get('jogador'))


@G.em('peca.mostra')
def _mostra(E, it, pid):
    if it.get('tipo') != 'arma' or pid not in E['gente']: return []
    L = []; t = TP.get(it.get('tipo_fino')); fam = it.get('familia'); p = E['gente'][pid]
    mao = (p.get('maestria') or {}).get(fam, 0) if isinstance(p.get('maestria'), dict) else p.get('maestria') or 0
    if t:
        L.append(_pagina_texto('tipo-' + it['tipo_fino']) if _sabe(E, pid, 'hab/tipo-' + it['tipo_fino']) else f"{t['sinal']}: ?")
    if fam in J and not (t and t['perde']):
        x = J[fam]
        L.append(_pagina_texto('jeito-' + fam) if _sabe(E, pid, 'hab/jeito-' + fam) else f"{x['nome']}: {x['faz']}" if mao >= 2 else f"{x['sinal']}: ?")
    if (m := _mod('armas_ess')): L += m.p_mostra(E, it, pid)
    return L


def quem_faz(E, ess, regiao):
    f = getattr(_mod('armas_olho'), 'quem_faz', None); return f(E, ess, regiao) if f else []


# ---------- o mundo com a mesma arma ----------
def nasce_do_mundo(E, it):
    """(o gravador) 1 em 5 das armas novas do mundo nasce de um tipo fino que serve ao dono; só ao nascer, e por sorte fixa"""
    import estado
    if it.get('tipo') != 'arma' or it.get('tipo_fino') or it.get('obra') or it.get('feito_por') or it.get('materia_de') or (E['gente'].get(it.get('dono')) or {}).get('jogador'): return
    papel = (E['gente'].get(it.get('dono')) or {}).get('papel')
    cabem = [k for k, t in TP.items() if t['familia'] == it.get('familia') and papel in A.SERVE[k]]
    if not cabem: return
    r = estado.sorte_fixa(E, f"armas_var|tipo|{it.get('dono')}|{it.get('familia')}|{it.get('nome')}|{E['relogio']['dia']}")
    if r.random() < .2: it['tipo_fino'] = r.choice(sorted(cabem))


# ---------- a entrada ----------
def efeitos_entrada(E):
    """as coisas à vista, uma por vez (fila.vez): devolve a primeira que falta; as outras saem na virada"""
    if not G.vale(E): return []
    import estado, fila, itens
    feitas = (E['mundo'].get('oculto') or {}).get('armas_var/entrada') or []
    eu = estado.eu(E)
    if not eu: return []
    lid = E['gente'][eu]['lugar']
    I = E['itens']['itens']; dela = {}
    for x in I.values():
        if x.get('dono') and (x.get('uso') in ('arma', 'escudo') or x.get('tipo') == 'arma'): dela.setdefault(x['dono'], []).append(x)
    def um(*papeis):
        """um só por pessoa: quem já tem arma de tipo fino ou de matéria fica de fora; antes os daqui, antes quem não larga arma melhor do que a que ganha, nem arma de tiro (a mão dele é dela)"""
        c = [k for k, p in E['gente'].items() if p.get('papel') in papeis and p.get('estado') == 'vivo' and not p.get('jogador') and not any(x.get('tipo_fino') or x.get('materia_de') for x in dela.get(k, ()))]
        return min(c, key=lambda k: (E['gente'][k]['lugar'] != lid, any(x.get('uso') == 'arma' and (x.get('cat', 0) > 1 or x.get('familia') in ('arco', 'besta')) for x in dela.get(k, ())), k), default=None)
    obras = (('gola', lambda: ('arma', 1, 'alabarda', um('guarda', 'capitão'), dict(tipo_fino='gola-de-ronda'), 'na casa da guarda, um guarda leva uma vara com uma argola aberta, de espinhos por dentro')),
             ('bico', lambda: ('arma', 0, 'martelo', um('taverneiro'), dict(tipo_fino='bico-de-corvo'), 'na parede de uma taverna, um martelo com um bico curvo, que o dono não vende por prata')),
             ('brasa', lambda: ('arma', 1, 'espada', um('guarda', 'aventureiro'), _de_essencia(), 'um freguês traz à cinta uma espada que não é como as outras')),
             ('sabre', lambda: ('arma', 1, 'espada', um('mercador', 'caçador'), dict(tipo_fino='sabre'), 'um guarda de caravana passa com uma espada que alguém entortou de propósito')))
    for k, faz in obras:
        if k in feitas: continue
        tp, cat, fam, dono, mais, frase = faz()
        if not dono: continue
        if not fila.vez(E, 'armas_var'):
            ef = fila.espera_ef(E, 'armas_var')
            return [('variedade', ef, '(segredo do Mestre) as armas esperam a vez', None)] if ef else []
        it = itens.item(tp, cat, familia=fam, dono=dono, **mais)
        if k == 'bico': it['da_parede'] = True
        else:      # à vista é na mão: a que nasce vai para o uso, e o que ela tira dali se guarda
            guarda_ = [['item', i, 'uso', 'poe', None] for i, x in sorted(I.items()) if x.get('dono') == dono and (x.get('uso') == 'arma' or x.get('uso') == 'escudo' and T.FAMILIAS[fam].get('maos') == 2)]
        onde = E['gente'][dono]['lugar']
        ef = (guarda_ if k != 'bico' else []) + [['item', 'nasce', it]] + ([['item', f"i{E['itens']['seq'] + 1:04d}", 'uso', 'poe', 'arma']] if k != 'bico' else []) + [['mundo', 'oculto', 'armas_var/entrada', 'poe', list(feitas) + [k]]] + fila.marca_ef(E, 'armas_var', k)
        return [('variedade', ef, frase, onde)]
    return []


def _de_essencia():
    import tabelas_materiais as TM
    m = sorted(k for k, r in TM.MATERIAL.items() if r.get('base') == 'metal' and r.get('essencia') and r.get('cat') == 1 and not r.get('de'))
    return dict(materia_de=m[0]) if m else {}


# ---------- o dia ----------
def virada(E):
    if not G.vale(E): return
    import estado
    for tipo_, ef, texto, lugar in (efeitos_entrada(E) if (E['mundo'].get('oculto') or {}).get('entrada/armas_var') is not None else []):
        estado.aplica(E, tipo_, ef, onde=lugar, texto=texto)
    for m in ('armas_olho', 'armas_ess'):
        if f := getattr(_mod(m), 'virada', None): f(E)


def _junta(nome, E):
    if not G.vale(E): return []
    return [x for m in ('armas_olho', 'armas_ess') for f in [getattr(_mod(m), nome, None)] if f for x in (f(E) or ())]


def mesa(E): return _junta('mesa', E)
def voce(E): return _junta('voce', E)
def so_mestre(E): return _junta('so_mestre', E)
def retomar(E): return _junta('retomar', E)


# ---------- os comandos ----------
def _bloco(E, pid, texto):
    import ato; ato.passa(E, pid, 1, 'servico', esforco='leve', texto=texto, para=False)


def _minha(E, pid, iid):
    it = E['itens']['itens'].get(iid)
    return it if it and it.get('dono') == pid else sys.exit(f'você não tem a peça "{iid}". Nada mudou.')


def desmonta(E, pid, iid):
    import estado, caderno
    it = _minha(E, pid, iid); k = it.get('tipo_fino'); nome = E['gente'][pid]['nome']
    if k not in TP: sys.exit(f"{it['nome']} é do feitio comum: não há o que aprender desmontando. Nada mudou.")
    if _sabe(E, pid, 'hab/tipo-' + k): sys.exit('você já sabe como isto se faz. Nada mudou.')
    q = max(1, it['dur'][1] // 3)
    ef = [['item', iid, 'dur', 'soma', -min(q, it['dur'][0])]] + caderno.aprende(E, pid, 'hab/tipo-' + k, _pagina_texto('tipo-' + k))
    estado.aplica(E, 'variedade', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{nome} desmonta {it['nome']}")
    _bloco(E, pid, f"{nome} desmonta {it['nome']}")
    linhas = [f"{it['nome']} perde {q} de durabilidade.", _pagina_texto('tipo-' + k)]
    if it.get('da_parede'):
        import tabelas_segredo as SG
        t = (getattr(SG, 'ARMAS', None) or {}).get('raspado')
        if t: linhas.append(t)
    return '\n'.join(linhas)


def pergunta(E, pid, quem, pagina):
    import estado, caderno
    q = E['gente'].get(quem) or sys.exit(estado.falta_pessoa(quem)); p = E['gente'][pid]
    if q.get('lugar') != p['lugar'] or q.get('estado') != 'vivo' or quem == pid: sys.exit(f"{q.get('nome', quem)} não está aqui para responder. Nada mudou.")
    if pagina.startswith('ess/'):
        f = getattr(_mod('armas_ess'), 'ensina', None)
        if not f: sys.exit('ninguém aqui sabe disso. Nada mudou.')
        return f(E, pid, quem, pagina)
    chave = pagina.removeprefix('hab/')
    t = _pagina_texto(chave) if '-' in chave else None
    nao = f"{q['nome']} não sabe contar isso. Nada mudou."
    if not t: sys.exit(nao)
    cls, k = chave.split('-', 1); fam = k if cls == 'jeito' else TP[k]['familia']
    m = q.get('maestria'); mao = m.get(fam, 0) if isinstance(m, dict) else m or 0
    dono = cls == 'tipo' and any(x.get('dono') == quem and x.get('tipo_fino') == k for x in E['itens']['itens'].values())
    if mao < 4 and not dono: sys.exit(nao)
    if _sabe(E, pid, 'hab/' + chave): sys.exit('você já tem essa página. Nada mudou.')
    estado.aplica(E, 'variedade', caderno.aprende(E, pid, 'hab/' + chave, t), onde=p['lugar'], quem=[pid, quem], texto=f"{q['nome']} conta a {p['nome']} um jeito de arma")
    _bloco(E, pid, f"{p['nome']} ouve {q['nome']}")
    return t


def aplaina(E, pid, iid):
    import estado
    it = _minha(E, pid, iid)
    if not (E['mundo'].get('oculto') or {}).get(f'armas_var/boca/{iid}'): sys.exit(f"a boca de {it['nome']} está lisa. Nada mudou.")
    estado.aplica(E, 'variedade', [['mundo', 'oculto', f'armas_var/boca/{iid}', 'poe', None]], onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{E['gente'][pid]['nome']} aplaina a boca do martelo")
    _bloco(E, pid, f"{E['gente'][pid]['nome']} aplaina o martelo")
    return f"A boca de {it['nome']} fica lisa (1 bloco)."


def main(a):
    import estado
    if not a: print(__doc__); return
    n = dict(desmonta=2, pergunta=3, aplaina=2, le=2)
    if a[0] not in n or len(a) != n[a[0]] and not (a[0] == 'le' and len(a) > 2): sys.exit('uso: armas_var.py desmonta IID | pergunta PID PÁGINA | aplaina IID | le CORPO [ver]. Nada mudou.')
    E = estado.carrega(); G.carrega(); pid = estado.eu(E) or sys.exit('não há personagem vivo')
    if not G.vale(E): sys.exit('este mundo ainda não tem isto. Nada mudou.')
    estado.sem_luta(E)
    if nao := G.primeiro('ato.tranca', E): sys.exit(nao)
    if a[0] == 'desmonta': out = desmonta(E, pid, a[1])
    elif a[0] == 'pergunta': out = pergunta(E, pid, a[1], a[2])
    elif a[0] == 'aplaina': out = aplaina(E, pid, a[1])
    else:
        f = getattr(_mod('armas_olho'), 'le', None) or sys.exit('ninguém sabe ler feridas aqui. Nada mudou.')
        out = f(E, pid, ' '.join(a[1:]))
    estado.grava(E); print(out)


if __name__ == '__main__':
    import armas_var as _eu; G.na_tela(_eu.main)(sys.argv[1:])
