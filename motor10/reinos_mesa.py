"""reinos_mesa.py — MOTOR 10, A ETAPA DA VARIEDADE: A MESA DOS CINCO, A SEMANA, BELOGAR NO MEIO E A GUERRA (área 12, seções 10 a 12; os números e os textos: tabelas_reinos_mesa.py).

Quem importa e chama é o reinos.py (este módulo não está em MODULOS). O QUE AS OUTRAS PARTES CHAMAM:
  estado_par(E, a, b) → 'aliados' | 'trato' | 'frio' | 'fecho' | 'guerra'   ·   humor(E, a, b) → h   ·   motivos(E, a, b) → [chaves]   ·   entregam(E, a, b): um dá ao outro o procurado dele?
  acende(E, a, b, motivo, quem=None, ja=()) e apaga(E, a, b, motivo, quem=None, ja=()) → efeitos (apagar um dos dois pés derruba o ultimato e acaba a guerra, no mesmo evento). `ja`: o que já vai nele
  mexe(E, a, b, n, ja=()) → efeitos: o humor do par muda n   ·   abre_lance(E, k, a, b, alvo=None, ja=()) → efeitos: um lance em curso
  coroa(E) → ('una', [casa]) | ('partida', [quem senta, quem tem o papel]) | ('regencia', [as duas])   ·   votos(E, r, L=None) → {casa: (n, sim?)}   ·   selo_ate(E, casa) → o dia em que o papel desse selo cai, ou None
  entrega_arma(E, pid, iid, fr, lado, como) → texto   ·   guerras(E) → [as que correm]   ·   empenho(E, lid) → o nó do povoado, ou None   ·   condicoes(E, lid) → as leis de Belogar que o lugar tomado guardou
  moeda_fator(E, r) → quanto a moeda do reino está valendo a mais nesta semana   ·   fatores(E, lid, bem) → [números] (reinos.py os multiplica)
Uma semana é UM evento `reino` e, no máximo, UMA notícia. A prata que anda sai de um cofre, de um caixa ou de uma bolsa, e entra noutro, no mesmo evento."""
import sys, copy
import ganchos as G
import tabelas_reinos_mesa as T
import reinos as R

HOJE = 'r_hoje'


# ==================== LER ====================
def _oc(E, k, d=None): return (E['mundo'].get('oculto') or {}).get(k, d)
def _dia(E): return E['relogio']['dia']
def chave(a, b): return '|'.join(sorted((a, b)))
def _p0(k): h, mot, _ = T.PARES[k]; return dict(h=h, mot={m: 0 for m in mot}, ult=0)
def pares(E): return _oc(E, 'reinos/pares') or {}
def par(E, a, b): k = chave(a, b); return pares(E).get(k) or (_p0(k) if k in T.PARES else dict(h=0, mot={}, ult=0))
def humor(E, a, b): return par(E, a, b)['h']
def motivos(E, a, b): return list(par(E, a, b).get('mot') or {})
def _est(p): return 'guerra' if p.get('guerra') else next(n for lim, n in T.ESTADO if p['h'] >= lim)
def estado_par(E, a, b): return 'aliados' if a == b else _est(par(E, a, b))
def entregam(E, a, b): p = par(E, a, b); return estado_par(E, a, b) in ('aliados', 'trato') or (p.get('listas') or 0) >= _dia(E)
def lances(E): return _oc(E, 'reinos/lances') or []
def _ls(E, n): return next((L for L in lances(E) if L['n'] == n), None)
def empenho(E, lid): return (_oc(E, 'reinos/empenho') or {}).get(lid)
def condicoes(E, lid): return (_oc(E, 'reinos/condicoes') or {}).get(lid) or []
def _vivo(E, k): g = E['gente'].get(k) if isinstance(k, str) else None; return g if isinstance(g, dict) and g.get('estado') == 'vivo' else None
def _nome(E, k): return E['gente'][k]['nome'] if k in E['gente'] else str(k)
def _cap(t): return t[:1].upper() + t[1:]
def _povos(E): import regiao; return [k for k in regiao.povoados(E) if E['lugares'][k].get('reino') in (None, HOJE) and (E['lugares'][k].get('pop') or 0) > 0]
def _capital(E): return next((k for k in _povos(E) if E['lugares'][k]['tipo'] == 'capital'), None)
def _outro(a, b): return b if a == HOJE else a              # o de fora, num par com Belogar
def _segredo(): import tabelas_segredo as TS; return TS.REINOS


def _beira(E, r):
    """a vila da borda (a ponte, se está aberta). Mundo sem ela: o povoado mais para o lado do reino"""
    if r == HOJE: return _capital(E)
    x = R.perto(E, r)
    if (E['lugares'].get(x) or {}).get('pop'): return x
    L = [k for k in _povos(E) if isinstance(E['lugares'][k].get('y'), (int, float))]
    if not L: return _capital(E)
    c, s = {'sul': ('y', -1), 'norte': ('y', 1), 'leste': ('x', 1), 'oeste': ('x', -1)}[{'r_orvalia': 'sul', 'r_grundar': 'norte', 'r_quitania': 'leste', 'r_mares': 'oeste'}[r]]
    return max(L, key=lambda k: (s * E['lugares'][k][c], k))


def _borda(E, r):
    """onde a guerra com r acontece: a vila da borda, do lado de cá; se ela já mudou de bandeira, o povoado de Belogar mais perto dela"""
    import regiao; b = R.borda(r) if (E['lugares'].get(R.borda(r)) or {}).get('pop') else _beira(E, r)
    if E['lugares'][b].get('reino') in (None, HOJE): return b
    s = regiao.saltos(E, b, so_abertas=False); return min(_povos(E), key=lambda k: (s.get(k, 99), k), default=b)


def _entrou(E): return _oc(E, 'entrada/reinos') or _oc(E, G.MARCO) or 0


# ==================== A FOLHA: o que UM evento muda na mesa ====================
class Folha:
    """junta o que um evento muda: os pares, os lances, as notícias e o resto dos efeitos. `sai()` devolve a lista para o estado.aplica. `ja`: os efeitos que já vão no mesmo evento"""
    def __init__(s, E, ja=()):
        s.E = E; s.ja = list(ja); s.P = {}; s.L = None; s.ef = []; s.tx = []; s.no = []; s.depois = []; s.nl = 0; s.tipo = 'reino'; s.quem = []

    def _ultimo(s, campo, senao):
        for x in reversed(s.ja):
            if list(x[:3]) == ['mundo', 'oculto', campo] and x[3] == 'poe': return x[4]
        return senao

    def par(s, a, b):
        k = chave(a, b)
        if k not in s.P: s.P[k] = copy.deepcopy(s._ultimo(f'reinos/pares.{k}', par(s.E, a, b)))
        return s.P[k]

    def lances(s):
        if s.L is None: s.L = copy.deepcopy(s._ultimo('reinos/lances', lances(s.E)))
        return s.L

    def h(s, a, b, n):
        p = s.par(a, b); p['h'] = max(-T.H['max'], min(T.H['max'], p['h'] + n)); return p

    def acende(s, a, b, m, falso=False):
        p = s.par(a, b); mot = p.setdefault('mot', {})
        if m not in mot and len(mot) >= T.H['mot_max']: m = min(mot, key=lambda x: (mot[x], x))      # já há três: o mais velho se alimenta
        elif m not in mot and falso: p['falso'] = (p.get('falso') or []) + [m]
        mot[m] = _dia(s.E)

    def apaga(s, a, b, m, quem=None):
        """tira o motivo; com menos de dois pés, o ultimato cai e a guerra acaba"""
        p = s.par(a, b)
        if m not in (p.get('mot') or {}): return False
        del p['mot'][m]
        for c in ('falso', 'ouv'):
            if m in (p.get(c) or []): p[c] = [x for x in p[c] if x != m] or None; p[c] or p.pop(c)
        if len(p['mot']) < 2:
            u = next((L for L in s.lances() if L['k'] == 'ultimato' and chave(L['a'], L['b']) == chave(a, b)), None)
            if u:
                s.L.remove(u); s.h(a, b, 1); s.diz(_lugar(s.E, u), _frase(s.E, u, T.LANCES['ultimato']['mal']) + (f": {_nome(s.E, quem)} desfez um dos motivos" if quem in s.E['gente'] else ''), longe='a guerra que vinha não vem mais')
                if quem in s.E['gente']: s.lembram(u, quem, 'desfez o motivo da guerra', 3)
            elif p.get('guerra'): s.acaba(a, b, 'um dos motivos dela se desfez' + (f", por mão de {_nome(s.E, quem)}" if quem in s.E['gente'] else ''))
        return True

    def lembram(s, L, quem, o_que, peso):
        import gente
        for q in dict.fromkeys(x for x in (_decide(s.E, L), _senhor(s.E, (coroa(s.E)[1] or [None])[0])) if x and x != quem): s.ef += gente.lembra(s.E, q, quem, o_que, peso)

    def acaba(s, a, b, porque, tregua=0, h=1):
        """a guerra do par acaba (sem mudar bandeira): a frente é barrada, a estrada abre, a conta das armas se fecha"""
        p = s.par(a, b); g = p.pop('guerra', None)
        if not g: return
        p['tregua'] = _dia(s.E) + (tregua or T.TREGUA_DIAS); p['h'] = max(-T.H['max'], min(T.H['max'], p['h'] + h)); p['ult'] = _dia(s.E)
        fr = g.get('front') or chave(a, b); s.ef += _fecha_frente(s.E, g.get('front'), porque, s.ja + s.ef); s.poe(f'reinos/armas.{fr}', None)
        if not g.get('front'): s.diz(_beira(s.E, _outro(a, b) if HOJE in (a, b) else a), f"acabou a guerra entre {T.O[a]} e {T.O[b]}: {porque}", 3, longe='dizem que a guerra acabou', tags=('batalha',))

    def poe(s, k, v): s.ef.append(['mundo', 'oculto', k, 'poe', v])
    def move(s, de, para, n):
        """n de prata de um lado a outro (um reino: o cofre; um lugar: o caixa; uma pessoa: a bolsa), nunca mais do que há. Devolve quanto foi"""
        n = int(min(n, s.tem(de)))
        if n <= 0: return 0
        for q, v in ((de, -n), (para, n)): s.ef.append(R.cofre_ef(q, v) if q in R.IDS else ['estoque', q, 'prata', 'soma', v] if q in s.E['lugares'] else ['pessoa', q, 'moedas', 'soma', v])
        return n
    def tem(s, q):
        v = R.cofre(s.E, q) if q in R.IDS else (s.E['lugares'][q].get('estoque') or {}).get('prata', 0) if q in s.E['lugares'] else s.E['gente'][q]['moedas']
        for x in s.ja + s.ef:
            if x[:4] == ['mundo', 'fora', q, 'cofre'] or list(x[:3]) == ['estoque', q, 'prata'] or list(x[:3]) == ['pessoa', q, 'moedas']: v += x[-1]
        return max(0, int(v))

    def diz(s, onde, texto, peso=2, longe=None, lados=None, tags=(), primeira=True):
        """a notícia da folha: só a primeira sai (uma por semana); as outras ficam no texto do evento"""
        s.no.append((onde, _cap(texto), peso, longe, lados, tuple(tags)))

    def sai(s):
        for k, p in s.P.items():
            if p != par(s.E, *k.split('|')) or k not in pares(s.E): s.ef.append(['mundo', 'oculto', f'reinos/pares.{k}', 'poe', p])
        if s.L is not None and s.L != lances(s.E): s.poe('reinos/lances', s.L)
        if s.nl: s.ef.append(['mundo', 'oculto', 'reinos/nl', 'soma', s.nl])
        if s.no:
            onde, tx, peso, longe, lados, tags = s.no[0]
            s.ef += R.nova(s.E, onde, tx, peso, tags, ja=s.ja + s.ef, longe=longe, lados=lados, abre=s.abre(tx))
        return s.ef

    def abre(s, tx):
        """quem lê o nome de um reino que ainda não conhecia passa a conhecê-lo"""
        import estado; eu = estado.eu(s.E)
        r = next((r for r in R.IDS if T.O[r].replace('as ', '') in tx and eu and not R.ouvido(s.E, eu, r)), None); return (r, None) if r else None

    def aplica(s, texto, onde=None):
        import estado
        ef = s.sai()
        if ef: estado.aplica(s.E, s.tipo, ef, onde=onde, quem=s.quem, texto=texto)
        for f in s.depois: f()
        return ef


def acende(E, a, b, m, quem=None, ja=()):
    if a == b or m not in T.MOTIVOS: return []
    F = Folha(E, ja); F.acende(a, b, m); return F.sai()
def apaga(E, a, b, m, quem=None, ja=()): F = Folha(E, ja); return F.sai() if F.apaga(a, b, m, quem) else []
def mexe(E, a, b, n, ja=()): F = Folha(E, ja); F.h(a, b, n); return F.sai()
def em_guerra(E, r, com=HOJE): return bool(par(E, r, com).get('guerra'))
def _fecha_frente(E, fid, porque, ja=()):
    """o mesmo que frentes.barra grava, em efeitos (para ir no evento de quem a acabou)"""
    import frentes
    f = frentes.todas(E).get(fid)
    if not f or f.get('fim'): return []
    ef = [['mundo', 'frentes', fid, 'fim', 'poe', 'barrada'], ['mundo', 'janela', 'junta', dict(dia=_dia(E), texto=f"{_cap(f['nome'])} acabou: {porque}.")]]
    ef += [['lugar', e, 'fechada', 'poe', None] for e, l in E['lugares'].items() if isinstance(l.get('fechada'), dict) and l['fechada'].get('por') == f['nome']]
    return ef + R.nova(E, f['onde'], f"{_cap(f['nome'])} acabou: {porque}", 3, ('frente', fid), ja=list(ja) + ef, longe='dizem que a guerra acabou')


# ==================== AS CASAS, A COROA ====================
def casas(E):
    """{casa: o que quer e para onde puxa}. O mundo sem as quatro do save: quem senta, quem tem o papel ou move a frente do trono, e as outras, na ordem, tomam o feitio das quatro"""
    W = E['mundo'].get('casas') or {}; viva = lambda c: (W.get(c) or {}).get('viva') and any(g.get('casa') == c and g.get('estado') == 'vivo' for g in E['gente'].values())
    if sum(c in W for c in T.CASAS_PUXAM) >= 3: return {c: d for c, d in T.CASAS_PUXAM.items() if viva(c)}
    L = [c for c in sorted(W) if W[c].get('tipo') == 'nobre' and viva(c)]; st, x = coroa(E); frente = next((str(f['dono'])[5:] for f in (E['mundo'].get('frentes') or {}).values() if f.get('molde') in ('trono', 'guerra') and str(f['dono']).startswith('casa:')), None)
    ordem = [c for c in dict.fromkeys([x[0] if x else None] + x[1:] + [frente] + L) if c in L]; return dict(zip(ordem, T.CASAS_PUXAM.values()))
def _senhor(E, c):
    L = [k for k, g in E['gente'].items() if g.get('casa') == c and g.get('estado') == 'vivo' and not g.get('jogador')] if c else []
    return max(L, key=lambda k: (E['gente'][k].get('papel') == 'senhor', E['gente'][k].get('idade') or 0, k), default=None)
def _casa_nome(E, c): return (E['mundo'].get('casas') or {}).get(c, {}).get('nome', str(c))
def _guerra_casa(E):
    """a frente da guerra pela coroa, se corre: (id, frente)"""
    return next(((k, f) for k, f in (E['mundo'].get('frentes') or {}).items() if f.get('molde') == 'guerra' and str(f['dono']).startswith('casa:') and not f.get('fim')), (None, None))
def coroa(E):
    r = ((E['mundo'].get('reinos') or {}).get(HOJE) or {}).get('casa'); cap = _capital(E); c = (E['lugares'].get(cap) or {}).get('casa'); g = _oc(E, 'reinos/regencia') or {}
    if g.get('ate') and g['ate'] >= _dia(E): return 'regencia', list(g['casas'])
    if r and c and r != c: return 'partida', [r, c]
    f = _guerra_casa(E)[1]
    if f and str(f['dono'])[5:] != r: return 'partida', [r, str(f['dono'])[5:]]
    return 'una', [r] if r else []
def selo_ate(E, casa):
    c = _oc(E, 'reinos/coroa') or {}; return c['dia'] + T.RESGATA['dias'] if c.get('dia') and casa and casa == c.get('perdeu') else None


def _dele(E, it, eu): return bool(eu) and (it.get('feito_por') == eu or __import__('estado').sinal(E, it) == eu)
def votos(E, r, L=None):
    """{casa: (o número, sim?)} do que pede o reino r, com o lance L (quem o jogador já convenceu conta)"""
    import estado, gente
    eu = estado.eu(E); ap = _oc(E, 'reinos/apoio') or {}; out = {}
    for c, d in casas(E).items():
        s = _senhor(E, c); n = d['puxa'].get(r, 0) + (T.VOTO['apoio'] if r in (ap.get(c) or {}) else 0)
        if s and eu:
            n += T.VOTO['amigo'] * (bool(L) and s in (L.get('fal') or []) and gente.afeto(E, s, eu)[0] >= T.VOTO['afeto'])
            n += T.VOTO['arma'] * any(it.get('dono') == s and it.get('uso') == 'arma' and _dele(E, it, eu) for it in E['itens']['itens'].values())
        n += (_oc(E, 'reinos/promessa') or {}).get(c, 0)
        out[c] = (n, n >= T.VOTO['sim'])
    return out
def conselho(E, r, L=None): v = votos(E, r, L).values(); return sum(s for _, s in v) * 2 > len(v) if v else False      # dois a dois, não


def _decide(E, L):
    """quem decide o lance deste lado: o senhor da vila (emprestimo), o noivo, o ferreiro, o capitão da borda; no que as casas votam, quem senta"""
    if _vivo(E, L.get('alvo')): return L['alvo']
    if L['k'] == 'emprestimo' and L.get('alvo') in E['lugares']: return _manda(E, L['alvo'])
    if HOJE in (L['a'], L['b']): return _senhor(E, (coroa(E)[1] or [None])[0]) if L['k'] in T.VOTA + ('ultimato',) else _manda(E, _beira(E, _outro(L['a'], L['b'])))
    return next((k for k in (_capitao_de(E, L['b']), _capitao_de(E, L['a'])) if k), None)
def _manda(E, lid, so_guerra=False):
    """quem manda num lugar de Belogar: o senhor da casa que mora ali, o capitão, o ancião, o guarda"""
    if lid not in E['lugares']: return None
    P = {'capitão': 0, 'senhor': 1, 'guarda': 3} if so_guerra else {'senhor': 0, 'capitão': 1, 'ancião': 2, 'guarda': 3, 'taverneiro': 4}
    L = [(P[g['papel']], -(g.get('nivel') or 0), k) for k, g in E['gente'].items() if g.get('papel') in P and g.get('lugar') == lid and g['estado'] == 'vivo' and not g.get('jogador') and not (g.get('marca') or {}).get('de_reino')]
    return min(L)[2] if L else None
def _capitao_de(E, r):
    """o capitão de um reino de fora (o que veio com a guerra, ou o da ponte aberta), ou None"""
    L = [(not (g.get('marca') or {}).get('de_reino'), k) for k, g in E['gente'].items() if g.get('papel') == 'capitão' and g['estado'] == 'vivo' and ((g.get('marca') or {}).get('de_reino') == r or (E['lugares'].get(g['lugar']) or {}).get('reino') == r)]
    return min(L)[1] if L and r in R.IDS else None


# ==================== AS PALAVRAS DO LANCE ====================
FILHO = {'r_orvalia': 'uma filha dos Serenal', 'r_quitania': 'um filho dos Trigal', 'r_grundar': 'um filho do Malho de Cima', 'r_mares': 'uma filha de Sal Branco'}
def _frase(E, L, t):
    import estado
    a, b, v = L['a'], L['b'], L.get('alvo'); lug = v if v in E['lugares'] else None
    return _cap(t.format(da=T.DO[a], db=T.DO[b], oa=T.O[a], ob=T.O[b], em_b=T.NO[b], alvo=_nome(E, v) if v in E['gente'] else E['lugares'][lug]['nome'] if lug else v or 'alguém', em_alvo=estado.em(E, lug) if lug else '', de_alvo=estado.de(E, lug) if lug else '', casa=''))
def _lugar(E, L):
    """onde a notícia do lance nasce"""
    v = L.get('alvo')
    if v in E['lugares']: return v
    if _vivo(E, v): return E['gente'][v]['lugar']
    if HOJE in (L['a'], L['b']): return _capital(E) if L['k'] in ('ultimato', 'perdao') else _beira(E, _outro(L['a'], L['b']))
    return _beira(E, L['a'])
def _toca(L): return HOJE in (L['a'], L['b'])


# ==================== O QUE CADA LANCE EXIGE, E O QUE FAZ AO CAIR ====================
def _comum(a, b): return HOJE in (a, b) or tuple(sorted((a, b))) in T.VIZINHO
def _solteiro(E):
    import estado; eu = estado.eu(E)                        # quem já tem laço com o jogador não é dado em casamento pelas costas dele
    L = [k for k, g in E['gente'].items() if g['estado'] == 'vivo' and (E['mundo']['casas'].get(g.get('casa')) or {}).get('tipo') == 'nobre' and not g.get('jogador') and not (g.get('lacos') or {}).get(eu) and (g.get('idade') or 0) >= 20 and (g.get('idade') or 0) < 50
         and 'cônjuge' not in (g.get('lacos') or {}).values() and not any((q.get('lacos') or {}).get(k) == 'cônjuge' for q in E['gente'].values() if q['estado'] == 'vivo') and not (g.get('marca') or {}).get('casou')]
    return sorted(L)
def _com_fome(E):
    import regiao
    L = [(regiao.dias_de_comida(E, k), k) for k in _povos(E) if not empenho(E, k) and E['lugares'][k]['tipo'] != 'capital']; return min(L) if L else (99, None)
def _ferreiros(E):
    import estado
    eu = estado.eu(E); return sorted(k for k, g in E['gente'].items() if g['estado'] == 'vivo' and (g.get('maestria') or {}).get('forja', 0) >= 3 and g['lugar'] in _povos(E) and (g.get('lacos') or {}).get(eu) not in ('cônjuge', 'filho', 'pai', 'mãe', 'aprendiz') and not (g.get('marca') or {}).get('foi_com'))
def procurados(E, r): return [k for k, g in E['gente'].items() if g['estado'] == 'vivo' and ((g.get('marca') or {}).get('procurado') or {}).get(r)]


def _pode(E, k, a, b):
    """{a} pode abrir o lance k com {b}? Devolve False, ou o alvo (True: sem alvo)"""
    p = par(E, a, b); h = p['h']; est = _est(p); d = _dia(E); fora = HOJE not in (a, b)
    if (est == 'guerra') != (k == 'tregua') and k not in ('refugiados', 'espia'): return False
    if k == 'caravana': return est in ('trato', 'frio') and (p.get('fecho') or [0, 0])[1] < d and (fora or _aberta(E, _outro(a, b)))
    if k == 'casamento':
        if h < 0 or (p.get('bodas') or -9999) > d - T.PERDAO_CADA: return False
        if fora: return FILHO[b]
        L = _solteiro(E); return False if a == HOJE or not L else __import__('estado').sorte(E, 'reinos|noivo').choice(L)
    if k == 'emprestimo': n, lid = _com_fome(E) if (a, b) == ('r_quitania', HOJE) else (99, None); return lid if n < T.COMIDA_POUCA else False
    if k == 'entrega': return h >= 1 and (fora or bool(procurados(E, a) and procurados(E, b))) and (p.get('listas') or 0) < d
    if k == 'fecho': return h <= -1 and h > -T.H['max'] and (p.get('fecho') or [0, 0])[1] < d
    if k == 'espia': return h <= 0
    if k == 'aliciar': L = _ferreiros(E) if b == HOJE and a in ('r_quitania', 'r_mares', 'r_grundar') and est != 'fecho' else []; return __import__('estado').sorte(E, 'reinos|mao').choice(L) if L else False
    if k == 'refugiados': return b == HOJE and (any(p_.get('guerra') for k_, p_ in pares(E).items() if a in k_.split('|')) or _oc(E, 'reinos/fome', {}).get(a, 0) >= d or R.cofre(E, a) < 600)
    if k == 'marcos': return h <= -2 and _comum(a, b)
    if k == 'ultimato': return h <= -3 and len(p.get('mot') or {}) >= 2 and (p.get('tregua') or 0) < d and _cabe_guerra(E, a, b)
    if k == 'tregua': return _quer_tregua(E, a, b)
    if k == 'perdao': return -2 <= h <= 0 and (p.get('perdao') or -9999) <= d - T.PERDAO_CADA
    return False
def _aberta(E, r): import regiao; b = _beira(E, r); return any(True for _ in regiao.estradas(E, b, abertas=True))
def _cabe_guerra(E, a, b):
    n = sum(bool(p.get('guerra')) for p in pares(E).values()) + sum(L['k'] == 'ultimato' for L in lances(E)); bel = any(p.get('guerra') for k, p in pares(E).items() if HOJE in k.split('|'))
    return n < T.GUERRA['mundo'] and (HOJE not in (a, b) or not bel and _dia(E) - _entrou(E) + T.LANCES['ultimato']['dias'] >= T.GUERRA['entrada'])
def _quer_tregua(E, a, b):
    g = par(E, a, b).get('guerra') or {}; W = _guerra(E, g.get('front') or chave(a, b)) if g else None
    if not W or 'sangue' in (g.get('usou') or {}).values(): return False
    f = W['f']; ult = max(g['desde'], g.get('bat') or 0, (f or {}).get('ult') or 0) if f or not g.get('bat') else g['desde'] + 28 * (_dia(E) - g['desde'] < 84)
    d_, a_ = pontos(E, W['fr']); return _dia(E) - ult >= 28 or d_ == a_ and d_ > 0 or not f and _dia(E) - g['desde'] >= 84


def _novo(E, F, k, a, b, alvo):
    import estado
    n = (_oc(E, 'reinos/nl') or 0) + F.nl + 1; F.nl += 1; d = _dia(E); L = dict(n=n, k=k, a=a, b=b, alvo=alvo if isinstance(alvo, str) else None, abriu=d, cai=d + T.LANCES[k]['dias'], peso=0)
    p = F.par(a, b)
    if (p.get('ve') or {}).get(b): L['peso'] -= 2; p.pop('ve')      # o espião do outro lado contou antes
    if estado.sorte(E, f'reinos|camada|{n}').randrange(_segredo()['CAMADA_CADA']) == 0: L['cam'] = 1
    if not L['alvo']: del L['alvo']
    F.lances().append(L); return L


def abre_lance(E, k, a, b, alvo=None, ja=()):
    F = Folha(E, ja); _novo(E, F, k, a, b, alvo); return F.sai()


def _bem_proprio(E, a, rs):
    """uma matéria própria de a que este mundo conhece: (bem, quantas)"""
    import estado
    V = R.parte('vida'); L = []
    for x in (__import__('tabelas_reinos_vida').PROPRIA.get(a, ()) if V or a else ()):
        try:
            c = _cat_de(E, x)
            if c is not None and c <= T.RARA and estado.bem_do_mundo(E, x if ':' in x else f'{x}:{c}'): L.append((x if ':' in x else f'{x}:{c}', c))
        except (SystemExit, KeyError, ValueError): pass
    if not L: return 'remédio', T.CARAVANA['remedio']
    b, c = rs.choice(L); return b, rs.randint(*(T.CARAVANA['rara'] if c >= T.RARA else T.CARAVANA['comum']))
def _cat_de(E, x):
    if ':' in x: return int(x.split(':')[1])
    try: import tabelas_materiais as TM
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return None
    return (TM.MATERIAL.get(x) or {}).get('cat')


def _cai(E, F, L):
    """o lance vence: o dado, e o que ele faz. A notícia vai na folha"""
    import estado, regiao, gente
    k, a, b, v = L['k'], L['a'], L['b'], L.get('alvo'); D = T.LANCES[k]; rs = estado.sorte(E, f"reinos|cai|{L['n']}"); p = F.par(a, b); d = _dia(E); toca = _toca(L); r = _outro(a, b) if toca else None; onde = _lugar(E, L)
    F.lances(); F.L = [x for x in F.L if x['n'] != L['n']]; p['ult'] = d; tags = ('lance',)
    peso = L['peso'] + _empurra(E, L, rs); peso = max(-T.ABRE['peso'], min(T.ABRE['peso'], peso)); passou = rs.randint(1, 10) + rs.randint(1, 10) + peso >= T.ABRE['contra']
    if k == 'emprestimo' and (v not in E['lugares'] or regiao.dias_de_comida(E, v) >= T.COMIDA_POUCA): passou = False      # quem já tem pão não assina
    if k in ('casamento', 'aliciar') and v and v not in FILHO.values() and not _vivo(E, v): return F.tx.append(f"o lance {L['n']} morre com quem o fazia")
    if k == 'ultimato' and len(p.get('mot') or {}) < 2: passou = False
    diz = lambda t, w=2, **kw: F.diz(onde, _frase(E, L, t), w, longe=D['longe'], tags=tags, **kw)
    falso = lambda: rs.randrange(_segredo()['FALSO']) == 0
    F.tx.append(f"o lance {L['n']} ({k}, {a} e {b}) {'cai' if passou else 'morre'}")
    if k == 'espia':
        if passou and rs.random() < .5 + .1 * peso: p.setdefault('ve', {})[a] = 1
        elif passou: F.h(a, b, -1); F.acende(a, b, 'olho', falso()); diz(D['pego'])
        else: diz(D['mal'], 1)
        return
    if k == 'ultimato' and passou and toca and b == HOJE and conselho(E, a, L):
        F.move(_capital(E), a, T.CEDE['prata']); F.apaga(a, b, min(p['mot'], key=lambda m: p['mot'][m])); F.h(a, b, 1); return diz(D['cede'], 3)
    if not passou:
        if k == 'casamento':
            F.h(a, b, -1); p['bodas'] = d
            if 'r_quitania' in (a, b): F.move(b if a == 'r_quitania' else a, 'r_quitania', T.MULTA) if not toca else F.move(_vivo(E, v) and E['gente'][v]['lugar'] or _capital(E), 'r_quitania', T.MULTA)      # lá, casamento é contrato: desfeito, paga-se a multa, e ninguém fica com raiva
            else: F.acende(a, b, 'leito', falso())
        return diz(D['mal'], 1)
    if k != 'refugiados' and not (k == 'ultimato'): diz(D['bem'])
    if k == 'caravana':
        F.h(a, b, 1)
        if toca:
            o = _beira(E, r); de = a if a != HOJE else b; bem, n = _bem_proprio(E, de, rs); F.ef.append(['estoque', o, bem, 'soma', n])
            import mercado; F.move(o, de, min(int(mercado._base(bem) * n * T.CARAVANA['paga']), F.tem(o) * T.CARAVANA['caixa']))
        else: F.move(b, a, T.CARAVANA['longe'])
        if rs.randrange(6) == 0 and {'r_orvalia', 'r_mares'} & {a, b}: F.acende(a, b, 'materia', falso())      # na carga ia coisa que um dos dois proíbe
    elif k == 'casamento':
        F.h(a, b, 2); F.apaga(a, b, 'leito'); p['bodas'] = d
        if toca and _vivo(E, v): F.ef.append(['pessoa', v, 'marca.casou', 'poe', dict(r=r, dia=d)]); F.poe(f"reinos/apoio.{E['gente'][v]['casa']}", dict((_oc(E, 'reinos/apoio') or {}).get(E['gente'][v]['casa']) or {}, **{r: d}))
    elif k == 'emprestimo':
        l = E['lugares'][v]; pop = int(l.get('pop') or 0); falta = max(0, int(pop * _come() * T.COMIDA_EMPRESTA - (l['estoque'].get('comida') or 0))); F.ef.append(['estoque', v, 'comida', 'soma', falta])
        if not L.get('livre'): F.poe(f'reinos/empenho.{v}', dict(n=max(1, pop * T.EMPENHO['por_pessoa']), de='casa_mae', desde=d, vence=d + T.EMPENHO['dias']))
        if l.get('casa'): F.poe(f"reinos/apoio.{l['casa']}", dict((_oc(E, 'reinos/apoio') or {}).get(l['casa']) or {}, r_quitania=d))
    elif k == 'entrega': F.h(a, b, 1); p['listas'] = d + T.LISTA_DIAS
    elif k == 'fecho': F.h(a, b, -1); p['fecho'] = [a, d + (L.get('dura') or T.FECHO_DIAS)]
    elif k == 'aliciar': _aliciou(E, F, L, v, a)
    elif k == 'refugiados': _refugio(E, F, L, a, rs)
    elif k == 'marcos':
        F.h(a, b, -1); F.acende(a, b, 'marco', falso())
        if toca:
            import tabelas_regiao as TR_
            e = next((x for x, _ in regiao.estradas(E, _beira(E, r))), None)
            if e: F.ef.append(['lugar', e, 'bando', 'soma', max(0, min(2, TR_.BANDO_TETO - E['lugares'][e].get('bando', 0)))])
    elif k == 'ultimato': _declara(E, F, a, b, onde, diz)
    elif k == 'tregua':
        F.acaba(a, b, 'os dois lados assinaram uma trégua de noventa dias', T.TREGUA_DIAS + (L.get('paz') or 0)); mot = p.get('mot') or {}
        if mot: F.apaga(a, b, min(mot, key=lambda m: (mot[m], m)))
    elif k == 'perdao':
        F.h(a, b, 2); p['perdao'] = d
        for q in set(procurados(E, a) + procurados(E, b)): F.ef += _alivia(E, q, (a, b))
        if toca:                                            # a vila que mudou de bandeira volta pelo tratado
            for x in [x for x, l in E['lugares'].items() if l.get('reino') == r and x == (_oc(E, 'reinos/tomado') or {}).get(r)]: F.ef += [['lugar', x, 'reino', 'poe', HOJE]]; F.poe(f'reinos/tomado.{r}', None); F.poe(f'reinos/condicoes.{x}', None)


def _come(): import tabelas_mercado as C; return C.consumo('comida')
def _alivia(E, q, rs_):
    pr = {r: dict(x) for r, x in ((E['gente'][q].get('marca') or {}).get('procurado') or {}).items() if x}
    for r in rs_:
        if r in pr:
            pr[r]['g'] = pr[r].get('g', 1) - 1
            if pr[r]['g'] <= 0: del pr[r]
    return [['pessoa', q, 'marca.procurado', 'poe', pr or None]]


def _empurra(E, L, rs):
    """o que o mundo faz por conta própria com o lance que toca Belogar: o conselho vota (±2); fora do voto, uma casa que puxa muito mexe ±1"""
    if not _toca(L): return 0
    r = _outro(L['a'], L['b']); contra = L['k'] in ('fecho', 'marcos', 'ultimato', 'espia')
    if L['k'] in T.VOTA: return (T.VOTO_PESO if conselho(E, r, L) else -T.VOTO_PESO) * (-1 if contra else 1) if L['k'] != 'fecho' else (-T.VOTO_PESO if conselho(E, r, L) else 0)
    L_ = [d['puxa'].get(r, 0) for d in casas(E).values() if abs(d['puxa'].get(r, 0)) >= 2]
    if not L_ or rs.random() < .5: return 0
    return (1 if rs.choice(L_) > 0 else -1) * (-1 if contra else 1)


def _aliciou(E, F, L, v, a):
    import estado
    g = _vivo(E, v)
    if not g: return
    if g.get('jogador'):                                    # nele não se manda: vira um pedido na caixa
        def pede():
            import caixa
            n = min(T.CONTRATO['prata'], R.cofre(E, a) // 4); d = _dia(E); sn = _senhor(E, (coroa(E)[1] or [None])[0]); import gente
            if n < 20: return
            caixa.nova(E, 'gente ' + T.DO[a], f"que ele ponha a mão a serviço {T.DO[a]} por {T.CONTRATO['dias']} dias", d + 7,
                       dict(a=f"aceita: {n} de prata hoje, e a gente {T.DO[a]} o trata como de casa; quem senta em Belogar não gosta", b='recusa com boa palavra', c='recusa em voz alta, na praça'),
                       dict(a=[['mundo', 'fora', a, 'cofre', 'soma', -n], ['pessoa', v, 'moedas', 'soma', n], ['mundo', 'oculto', 'reinos/contrato', 'poe', dict(r=a, ate=d + T.CONTRATO['dias'])]] + (gente.lembra(E, sn, v, f'pôs a mão a serviço {T.DO[a]}', -2) if sn else []), b=[],
                            c=mexe(E, a, HOJE, -1) + (gente.lembra(E, sn, v, 'recusou o ouro de fora na praça', 2) if sn else [])), 'b', motivo='sabem o que a mão dele vale')
        F.depois.append(pede); return
    de = g['lugar']; para = _beira(E, a); F.ef += [['pessoa', v, 'marca.foi_com', 'poe', dict(r=a, dia=_dia(E), de=de)]]
    if para != de: F.ef.append(['pessoa', v, 'lugar', 'poe', para])
    n = min(40, R.cofre(E, a) // 10); F.move(a, v, n)
    if not any(k != v and x['estado'] == 'vivo' and x['lugar'] == de and (x.get('maestria') or {}).get('forja', 0) >= 2 for k, x in E['gente'].items()) and (E['lugares'][de].get('oficina') or 0) > 0:
        F.ef.append(['lugar', de, 'oficina', 'soma', -1]); F.poe(f'reinos/sem_ferreiro.{de}', _dia(E))


def _refugio(E, F, L, a, rs):
    """10 a 40 pessoas da ponte (ou de mais longe) para a vila da borda, e uma delas tem nome"""
    import regiao, nomes, pessoas, talento
    b = R.borda(a) if (E['lugares'].get(R.borda(a)) or {}).get('pop') and E['lugares'][R.borda(a)].get('reino') in (None, HOJE) else _borda(E, a); pt = R.ponte(a); n = rs.randint(10, 40); l = E['lugares'][b]; pop = l.get('pop') or 1; F.diz(b, _frase(E, L, T.LANCES['refugiados']['bem']), 2, longe=T.LANCES['refugiados']['longe'])
    if (E['lugares'].get(pt) or {}).get('pop', 0) > 2 * n: F.ef.append(['lugar', pt, 'pop', 'soma', -n])
    F.ef += [['lugar', b, 'pop', 'soma', n]] + [['lugar', b, 'produz.' + k, 'poe', v] for k, v in regiao._escala_produz(l, (pop + n) / pop)]
    if rs.randrange(3) == 0: F.acende(a, HOJE, 'teto', rs.randrange(_segredo()['FALSO']) == 0)
    if (_oc(E, 'reinos/fugidos') or 0) >= 6: return          # os que têm nome param em seis: o mundo não enche de gente sem fim
    povo = 'anão' if a == 'r_grundar' else 'humano'; nome = nomes.Nomes(rs, usados=[g['nome'] for g in E['gente'].values()]).gente(povo); pid = 'fugido_' + nomes._sem_acento(nome).replace(' ', '_')
    if pid in E['gente']: return
    papel = rs.choice(T.NOME_FUGIDO); nv = rs.randint(3, 12); at = pessoas.padrao(nome, nv)['atributos']
    reg = talento.nasce(E, pid, dict(nome=nome, nivel=nv, atributos=at, lugar=b, papel=papel, povo=povo, moedas=0, idade=rs.randint(20, 50), sobre=f'{papel}; veio {T.DO[a]} com o que cabia nos braços'))
    reg['marca'] = dict(reg.get('marca') or {}, de_reino=a, fugiu=dict(dia=_dia(E), quer=rs.choice(T.QUER_FUGIDO)))
    F.ef += [['pessoa', 'nasce', pid, reg], ['mundo', 'oculto', 'reinos/fugidos', 'soma', 1]]; F.tipo = 'gera'; F.quem.append(pid)
    import estado; eu = estado.eu(E)
    if L.get('leal') and eu: F.ef += [['pessoa', pid, 'memoria', 'junta', dict(dia=_dia(E), de=eu, o_que='olhou para mim na fronteira e não disse nada', peso=3)]]


# ==================== A SEMANA ====================
def _escolhe(E, F, rs):
    """o par e o lance que se abre nesta semana, ou None"""
    ocup = any(_toca(L) for L in lances(E)); cand = []; vivos = {(L['k'], chave(L['a'], L['b'])) for L in lances(E)}
    for k in T.PARES:
        x, y = k.split('|')
        if not (R.falado(E, x) and R.falado(E, y)) or HOJE in (x, y) and ocup: continue
        op = [(c, a, b, v) for c in T.LANCES for a, b in ((x, y), (y, x)) if (c, k) not in vivos for v in [_pode(E, c, a, b)] if v]
        if op: p = par(E, x, y); cand.append((k, (1 + abs(p['h']) + 2 * len(p.get('mot') or {})) * (T.ABRE['belogar'] if HOJE in (x, y) else 1), op))
    if not cand: return None
    _, _, op = rs.choices(cand, [c[1] for c in cand])[0]; ult = _oc(E, 'reinos/ultk') or {}
    return rs.choices(op, [T.LANCES[c]['sorte'] * (.25 if _dia(E) - ult.get(c, -999) < 84 else 1) for c, *_ in op])[0]


def _se_move(E, k, rs):
    """a linha de MOVES vale nesta semana? Devolve False, ou {alvo, casa} para a frase"""
    import estado
    est = estado.estacao(E); h = lambda a, b: humor(E, a, b); um6 = lambda: rs.randrange(6) == 0
    if k == 'o_ouvidores':
        L = sorted(q for q, g in E['gente'].items() if g['estado'] == 'vivo' and g.get('feiticos') and not g.get('jogador') and g['lugar'] in _povos(E) and g.get('papel') not in ('mago', 'sacerdote')) if h('r_orvalia', HOJE) <= 0 else []
        return dict(alvo=_nome(E, rs.choice(L))) if L else False
    if k in ('o_parada', 'g_poco'): return {} if um6() else False
    if k == 'o_torre': return {} if est == 'verão' else False
    if k == 'o_corda':
        import essencias; return {} if any(_vivo(E, it.get('dono')) and it.get('materia_de') and any(e == 'vazio' for e, _, _ in essencias.da_peca(it)) for it in E['itens']['itens'].values()) else False
    if k == 'q_corrida':
        c = (R.fora(E).get('r_quitania') or {}).get('credito') or {}; x = min(c, key=lambda q: (c[q], q), default=None); return dict(casa=str(__import__('tabelas_reinos_leis').CASA.get(x, x)).replace('a casa ', '').replace('a ', '', 1), c=x) if x and c[x] < .75 else False
    if k == 'q_cobranca':
        L = [_nome(E, q) for q in sorted(E['gente']) if E['gente'][q]['estado'] == 'vivo' and not E['gente'][q].get('jogador') and (E['gente'][q].get('marca') or {}).get('nos') and E['gente'][q]['lugar'] in _povos(E)] or [E['lugares'][x]['nome'] for x, v in (_oc(E, 'reinos/empenho') or {}).items() if v and x in E['lugares']]
        return dict(alvo=rs.choice(L)) if L else False
    if k == 'g_lenha': return {} if est in ('outono', 'inverno') else False
    if k == 'g_saco': return {} if h('r_grundar', 'r_quitania') <= -2 else False
    if k == 'm_greve': return {} if _dia(E) - _entrou(E) <= 56 or um6() else False
    if k == 'm_dois_lados': return {} if any(p.get('guerra') for p in pares(E).values()) else False
    if k == 'm_remo': return {} if h('r_mares', 'r_quitania') <= -2 else False
    return False


def _faz_move(E, F, k, x):
    m = T.MOVES[k]; r = m['r']; o = _beira(E, r)
    for q, n in (m.get('h') or {}).items(): F.h(r, q, n)
    if m.get('mot'): F.acende(r, next(iter(m['h'])), m['mot'])
    if m.get('credito') and x.get('c'): c = R.fora(E)[r]['credito']; F.ef.append(['mundo', 'fora', r, 'credito', 'poe', dict(c, **{x['c']: round(max(.4, c[x['c']] + m['credito']), 2)})])
    F.poe(f'reinos/move.{k}', _dia(E)); t = m['diz'].format(alvo=x.get('alvo', 'alguém'), casa=x.get('casa', 'casa')).replace('Pinhal do Ferro', E['lugares'][o]['nome'])
    F.diz(o, t, 1, longe=m['longe'], tags=('move', k)); F.tx.append(f'a semana de fora: {k}')


def semana(E):
    """a virada da semana: UM evento, UMA notícia. O sinal da entrada (reinos.py), se saiu hoje, toma o lugar do lance"""
    import estado
    d = _dia(E)
    if d % 7 != T.SEMANA: return
    F = Folha(E); rs = estado.sorte(E, 'reinos|semana'); _anda_pares(E, F); _nos_do_lugar(E, F); _longe(E, F, rs)
    n0 = len(F.no)
    if not getattr(R, 'saiu_sinal', lambda E: False)(E) and not any(x[2] >= 3 for x in F.no): _lance_da_semana(E, F, rs)      # a guerra que acaba, ou o rei que volta, é a notícia da semana
    if len(F.no) > n0: F.no = F.no[n0:] + F.no[:n0]          # a notícia do lance vai na frente da batalha longe
    F.aplica('(segredo do Mestre) ' + ('; '.join(F.tx) or 'as terras de fora andam'))


def _lance_da_semana(E, F, rs):
    import estado
    d = _dia(E); eu = estado.eu(E)
    for L in sorted((x for x in F.lances() if x['cai'] <= d), key=lambda x: (x['cai'], x['n'])):
        if not (R.falado(E, L['a']) and R.falado(E, L['b'])): continue
        if L['k'] == 'ultimato' and _toca(L) and not L.get('esperou') and eu and _vivo(E, eu) and not conhece(E, eu, L): L['cai'] += T.GUERRA['espera']; L['esperou'] = 1; F.tx.append(f"o ultimato {L['n']} espera"); continue
        return _cai(E, F, L)
    if len(F.lances()) < T.ABRE['curso'] and rs.random() < T.ABRE['chance']:
        x = _escolhe(E, F, rs)
        if x:
            k, a, b, v = x; L = _novo(E, F, k, a, b, v); F.poe(f'reinos/ultk.{k}', d); F.diz(_lugar(E, L), _frase(E, L, T.LANCES[k]['sinal']), 3 if k == 'ultimato' else 2, longe=T.LANCES[k]['longe'], tags=('lance', f"lance/{L['n']}"))
            F.tx.append(f"abre o lance {L['n']} ({k}, {a} e {b})"); return
    M = [(k, x) for k, m in T.MOVES.items() if R.falado(E, m['r']) and all(R.falado(E, q) for q in m.get('h') or {}) and d - (_oc(E, 'reinos/move') or {}).get(k, -999) >= T.MOVE_CADA for x in [_se_move(E, k, estado.sorte(E, f'reinos|move|{k}'))] if x is not False]
    if M: _faz_move(E, F, *rs.choice(M))


def _anda_pares(E, F):
    """o humor que volta ao de partida, o motivo que ninguém alimenta, o que venceu nos pares, quem soube do que ele contou"""
    import gente
    d = _dia(E)
    for k in T.PARES:
        a, b = k.split('|')
        if not (R.falado(E, a) and R.falado(E, b)): continue      # o reino calado não anda
        p = par(E, a, b); h0 = T.PARES[k][0]; velhos = [m for m, x in (p.get('mot') or {}).items() if d - max(x, _entrou(E)) >= T.H['motivo']]
        if d - max(p.get('ult') or 0, _entrou(E)) >= T.H['deriva'] and p['h'] != h0 and not p.get('guerra') and not any(chave(L['a'], L['b']) == k for L in lances(E)): F.h(a, b, 1 if p['h'] < h0 else -1)['ult'] = d
        for m in velhos: F.apaga(a, b, m)
        for c in ('listas', 'tregua'):
            if p.get(c) and p[c] < d: F.par(a, b).pop(c, None)
        if p.get('fecho') and p['fecho'][1] < d: F.par(a, b).pop('fecho', None)
    S = _oc(E, 'reinos/soube') or []; v = [x for x in S if x['dia'] + T.SOUBE_DIAS <= d]
    if v:
        F.poe('reinos/soube', [x for x in S if x not in v] or None)
        for x in v: F.ef += gente.lembra(E, x['quem'], x['de'], 'contou o meu trato a quem perdia com ele', -2)


def _nos_do_lugar(E, F):
    """o povoado empenhado que vence: paga do caixa o que tem (até um terço), e o resto fica; quem não paga acende `letra`, e a Casa põe o cobrador dela lá. A oficina sem ferreiro que acha outro"""
    d = _dia(E)
    for lid, n in (_oc(E, 'reinos/empenho') or {}).items():
        if not n or lid not in E['lugares'] or n['vence'] > d: continue
        q = F.move(lid, 'r_quitania', min(n['n'], F.tem(lid) // 3)); resta = n['n'] - q
        if resta <= 0: F.poe(f'reinos/empenho.{lid}', None); F.tx.append(f'{lid} pagou o nó'); continue
        F.poe(f'reinos/empenho.{lid}', dict(n, n=resta, vence=d + T.EMPENHO['cada'], cobrador=n.get('cobrador') or d))
        F.acende('r_quitania', HOJE, 'letra')
        if not n.get('cobrador'): F.diz(lid, f"a Casa pôs um cobrador {__import__('estado').em(E, lid)}: a conta venceu", 2, longe='o leste manda numa vila de cá')
    for lid, dia in (_oc(E, 'reinos/sem_ferreiro') or {}).items():
        if dia and lid in E['lugares'] and (d - dia >= 84 or any(g['estado'] == 'vivo' and g['lugar'] == lid and (g.get('maestria') or {}).get('forja', 0) >= 2 for g in E['gente'].values())): F.ef.append(['lugar', lid, 'oficina', 'soma', 1]); F.poe(f'reinos/sem_ferreiro.{lid}', None)


# ==================== A GUERRA: quem luta, a conta das armas ====================
def guerras(E):
    """as guerras que correm: [dict(fr, par, fid, f, a (ataca), b (defende), g)]. par None: a guerra das casas, na capital"""
    out = []
    for k, p in pares(E).items():
        g = p.get('guerra')
        if g: out.append(dict(fr=g.get('front') or k, par=k, fid=g.get('front'), f=(E['mundo'].get('frentes') or {}).get(g.get('front')), a=g['a'], b=g['b'], g=g))
    fid, f = _guerra_casa(E)
    if fid: out.append(dict(fr=fid, par=None, fid=fid, f=f, a=str(f['dono'])[5:], b=((E['mundo']['reinos'].get(HOJE) or {}).get('casa')), g=(_oc(E, 'reinos/guerra_casa') or {}).get(fid) or dict(desde=f['desde'], a=str(f['dono'])[5:], front=fid, p=f['passo'])))
    return out
def _guerra(E, fr): return next((W for W in guerras(E) if W['fr'] == fr), None)
def _g_ef(F, W):
    """a folha guarda o que mudou na guerra W (o dict W['g'], mexido na cópia)"""
    if W['par']: F.par(*W['par'].split('|'))['guerra'] = W['g']
    else: F.poe(f"reinos/guerra_casa.{W['fid']}", W['g'])


def _conta(E, fr, lado):
    """as peças que contam: {iid: (peça, dia)}: com dono vivo, inteira, e na mão de quem luta"""
    out = {}
    for i, (c, d) in ((_oc(E, 'reinos/armas') or {}).get(fr) or {}).get(lado, {}).items():
        it = E['itens']['itens'].get(i)
        if it and (it.get('dur') or [1])[0] > 0 and _vivo(E, it.get('dono')) and not E['gente'][it['dono']].get('jogador'): out[i] = (it, d)
    return out
def soma_armas(L):
    """a soma de [(cat, dia)]: três Comuns do mesmo dia 1, duas Incomuns 1, Rara 1, Épica 2, Única 3, Lendária 4"""
    com = {}
    for c, d in L:
        if c == 0: com[d] = com.get(d, 0) + 1
    return sum(n // T.COMUNS for n in com.values()) + sum(c == 1 for c, _ in L) // T.INCOMUNS + sum(T.PONTOS_ARMA.get(c, 0) for c, _ in L)
def em_pontos(s): return next((p for lim, p in T.DEGRAU if s >= lim), 0)
def pontos(E, fr, fora=()):
    """(os da defesa, os do ataque), de 0 a 3. `fora`: as peças que não contam nesta semana"""
    return tuple(em_pontos(soma_armas([(it['cat'], d) for i, (it, d) in _conta(E, fr, l).items() if i not in fora])) for l in ('def', 'atq'))
def _reino_do_lado(W, lado): return (W['a'] if lado == 'atq' else W['b']) if W['par'] else None


def _campeao(E, W, lado):
    """quem recebe a arma e fala pelo lado: o capitão ou o senhor"""
    q = W['a'] if lado == 'atq' else W['b']
    if not W['par']: return _senhor(E, q) if lado == 'atq' else (_manda(E, W['f']['onde'], True) or _senhor(E, q))
    if q == HOJE: o = W['f']['onde'] if W['f'] else _beira(E, _outro(W['a'], W['b'])); return _manda(E, o, True) or _manda(E, o) or _manda(E, _capital(E), True)
    c = W['g'].get('cap'); return c if _vivo(E, c) else _capitao_de(E, q)


def _declara(E, F, a, b, onde, diz):
    """o ultimato caiu: a guerra. Com Belogar, uma frente na vila da borda (Grundar, não: fecha a Porta); o capitão de fora chega, se não há um"""
    import frentes, estado
    p = F.par(a, b); x = _outro(a, b) if HOJE in (a, b) else None; g = p['guerra'] = dict(desde=_dia(E), a=a, b=b); diz(T.LANCES['ultimato']['bem'], 3, lados={r: f"foi {T.O[b if r == a else a]} que quis a guerra" for r in (a, b)})
    if x in T.FORCA:
        o = _borda(E, x); cap = _capitao_de(E, x) or _nasce_capitao(E, F, x, o); g.update(a=x, b=HOJE, cap=cap)
        fid, ef = frentes.registro(E, 'fronteira', f'reino:{x}', o, alvo=cap, cat=2, forca=T.FORCA[x], ja=F.ja + F.ef); F.ef += ef; g.update(front=fid, p=0); F.tx.append(f'nasce a frente {fid}')
    elif x: g.update(a=x, b=HOJE); F.tx.append('Grundar fecha a Porta e chama os seus')


def _nasce_capitao(E, F, x, onde):
    import estado, nomes, pessoas, talento, itens, vila_teste
    rs = estado.sorte(E, f'reinos|capitao|{x}'); nome = nomes.Nomes(rs, usados=[g['nome'] for g in E['gente'].values()]).gente('humano'); pid = 'cap_' + nomes._sem_acento(nome).replace(' ', '_')
    if pid in E['gente']: return None
    onde = _beira(E, x); ma = {'espada': 4}; reg = talento.nasce(E, pid, dict(nome=nome, nivel=T.CAMPEAO['nivel'], atributos=pessoas.padrao(nome, T.CAMPEAO['nivel'])['atributos'], lugar=onde, papel='capitão', maestria=ma, treino=vila_teste.treino_da_mao(ma), moedas=0, idade=rs.randint(30, 50), sobre=f'comanda a gente {T.DO[x]} na fronteira'))
    reg['marca'] = dict(reg.get('marca') or {}, de_reino=x); s0 = E['itens']['seq'] + sum(1 for y in F.ja + F.ef if list(y[:2]) == ['item', 'nasce'])
    F.ef += [['pessoa', 'nasce', pid, reg], ['item', 'nasce', itens.item('arma', 1, f'Espada de {nome}', familia='espada', dono=pid)], ['item', 'nasce', itens.item('armadura', 1, f'Malha de {nome}', material='malha', dono=pid)], ['item', f'i{s0 + 1:04d}', 'uso', 'poe', 'arma'], ['item', f'i{s0 + 2:04d}', 'uso', 'poe', 'veste']]
    F.tipo = 'gera'; F.quem.append(pid); F.move(x, pid, 60); return pid


# ==================== A ESSÊNCIA NA GUERRA ====================
def _vista(E, it):
    m = sys.modules.get('materiais') or __import__('estado').da_etapa('materiais'); f = getattr(m, 'vista', None); return f(E, it) if f else it
def _fala(E, W, lado, usou, onde):
    """(iid, essência, cat) da maior peça Épica ou mais deste lado que ainda pode falar, ou None"""
    import essencias, estado
    L = []; cp = _campeao(E, W, lado)
    for i, (it, _) in _conta(E, W['fr'], lado).items():
        g = E['gente'][it['dono']]
        if it['cat'] < T.EPICA or it['cat'] >= T.MITICA or it['cat'] < T.LENDARIA and i in usou or not (g.get('papel') in ('capitão', 'senhor') or it['dono'] == cp): continue
        es = sorted(essencias.da_peca(_vista(E, it)), key=lambda x: (-x[1], x[2] != 'núcleo', x[0]))
        if es and _serve(E, W, lado, es[0][0], onde): L.append((it['cat'], i, es[0][0]))
    if not L: return None
    c, i, e = max(L); return i, e, c
def _serve(E, W, lado, e, onde):
    c = T.ESS_CONTA[e]; f = W['f'] or {}
    if c.get('se') == 'orvalia': return 'r_orvalia' in (W['a'], W['b']) and _reino_do_lado(W, lado) != 'r_orvalia'
    if c.get('se') == 'aliado': return bool(_aliado(E, W, lado))
    if e == 'água': return bool(W['f'] and any(isinstance(l.get('fechada'), dict) and l['fechada'].get('por') == f.get('nome') for l in E['lugares'].values()))
    if e == 'espinho': return lado == 'def' and (not W['f'] or f.get('passo', 0) >= 5)
    if e == 'sangue': return bool(((W['g'].get('perd') or {}).get(lado)))
    if e in ('peso', 'fome', 'mente', 'tempo', 'passagem') and W['f']: return f.get('passo', 0) >= 1
    return True
def _aliado(E, W, lado):
    q = _reino_do_lado(W, lado); o = _reino_do_lado(W, 'def' if lado == 'atq' else 'atq')
    return next((r for r in R.TODOS if q and r not in (q, o) and estado_par(E, q, r) == 'aliados'), None)


def _ess_da_semana(E, W, onde, rs):
    """as essências que falam na batalha que vem: {lado: (iid, essência)}, já com a lei da oposta (as duas se calam), e o número de cada lado: (def, atq)"""
    import essencias, ceu
    us = W['g'].get('usou') or {}; X = {l: _fala(E, W, l, us, onde) for l in ('def', 'atq')}; mudas = bool(X['def'] and X['atq'] and essencias.oposta(X['def'][1]) == X['atq'][1])
    N = {'def': 0, 'atq': 0}
    if not mudas:
        for l, x in X.items():
            if not x: continue
            c = T.ESS_CONTA[x[1]]; n = c.get('n', 0)
            if c.get('se') == 'chuva': n = n if ceu.nome(E, onde) in ('chuva', 'lama') else c['senao']
            if n == 'perdidas': n = min(3, (W['g'].get('perd') or {}).get(l, 0))
            if c.get('dado'): d6 = rs.randint(1, 6); n = -3 if d6 <= 2 else 0 if d6 <= 4 else 3
            if l == 'atq' and 'atq' in c: n = c['atq']
            if c.get('cresce'): n = c['cresce'][0]
            N[l] += n
    return X, mudas, N


def _resto(W, lado, d):
    """o que ainda pesa das semanas de antes (a febre, o medo, o cansaço)"""
    return sum(x['n'] for x in W['g'].get('res') or [] if x['l'] == lado and x.get('de', 0) <= d <= x['ate'] and 'n' in x)
def _parado(E, W, d):
    """nada anda nesta semana? (o gelo; a Noite Muda; o soldado sem paga; a vila que não cai)"""
    import estado
    if any(x.get('para') and x['ate'] >= d for x in W['g'].get('res') or []): return True
    if any(x.get('segura') for x in W['g'].get('res') or []) and (W['f'] or {}).get('passo') == 5: return True
    if W['par'] and W['a'] == 'r_orvalia':
        import tabelas_mundo as M; x = (d - 1) % M.ANO; return 3 * M.ESTACAO - 7 <= x < 3 * M.ESTACAO
    return False


def _ajuste(E, W, d, vespera):
    """quanto a força da frente tem de estar mudada hoje (mexeu), e quem fala na batalha de amanhã"""
    import estado
    onde = W['f']['onde']; rs = estado.sorte(E, f"reinos|ess|{W['fr']}"); X, mudas, N = _ess_da_semana(E, W, onde, rs) if vespera else ({'def': None, 'atq': None}, False, {'def': 0, 'atq': 0})
    novas = [i for l in X if X[l] and X[l][1] == 'vento' and not mudas for i, (it, x) in _conta(E, W['fr'], l).items() if d - x < 7 and i != X[l][0]]
    P = pontos(E, W['fr'], novas); lado = {}
    for l, p in zip(('def', 'atq'), P): lado[l] = max(-T.TETO_ESS, min(T.TETO_ESS, p + N[l] + _resto(W, l, d + 1)))
    ad = W['g'].get('adora')
    if ad and ad[1] not in _conta(E, W['fr'], ad[0]): lado[ad[0]] = max(-T.TETO_ESS, lado[ad[0]] - 1)      # o soldado adorava a peça, e ela não está mais
    n = lado['atq'] - lado['def']
    if W['par'] and W['a'] == 'r_orvalia' and d - (_oc(E, 'reinos/move') or {}).get('o_parada', -999) <= 14: n -= 2
    if _parado(E, W, d + 1): n = -99
    return n, X, mudas


# ==================== O DIA DA GUERRA ====================
def virada(E):
    semana(E)
    for W in guerras(E): _dia_da_guerra(E, copy.deepcopy(W))
    _coroa_anda(E); _acorda_no(E)


def _dia_da_guerra(E, W):
    """a frente andou? O que a batalha deixou; e, na véspera do dado da semana, a força certa"""
    import estado, frentes
    d = _dia(E); g = W['g']; f = W['f']; F = Folha(E)
    if W['par'] and not W['fid']:
        if HOJE in (W['a'], W['b']): _grundar(E, F, W)
        return F.aplica('(segredo do Mestre) a Porta de Grundar') if F.ef or F.P else None
    if not f: return
    if f.get('fim'): return _acabou(E, F, W)
    antes = copy.deepcopy(g); rolou = (d - f['desde']) % 7 == 0 and d != f['desde']
    if rolou or f['passo'] != g.get('p', 0):
        perdeu = 'def' if f['passo'] > g.get('p', 0) else 'atq' if f['passo'] < g.get('p', 0) else None
        _batalha_na_frente(E, F, W, perdeu); g['p'] = max(0, f['passo'] + g.pop('mexe', 0))
        if g['p'] != f['passo']: F.ef.append(['mundo', 'frentes', W['fid'], 'passo', 'poe', min(5, g['p'])]); g['p'] = min(5, g['p'])
    if _seca(E, F, W): return F.aplica(f"quem paga a guerra {f['nome']} secou")
    _forja_do_mundo(E, F, W, d)
    vesp = (d + 1 - f['desde']) % 7 == 0; n, X, mudas = _ajuste(E, W, d, vesp)
    velho = ((_oc(E, 'reinos/armas') or {}).get(W['fr']) or {}).get('mexeu', 0)
    if vesp: g['fala'] = {l: list(x[:2]) for l, x in X.items() if x and not mudas} or None; g['mudas'] = mudas and [X['def'][1], X['atq'][1]] or None
    if not vesp and rolou: g.pop('fala', None); g.pop('mudas', None)
    if n != velho: F.ef.append(['mundo', 'frentes', W['fid'], 'forca', 'soma', n - velho])
    if n != velho or 'armas' in F.__dict__:
        A = dict({'def': {}, 'atq': {}}, **((_oc(E, 'reinos/armas') or {}).get(W['fr']) or {})); A.update(F.__dict__.get('armas') or {}); A['mexeu'] = n; F.poe(f"reinos/armas.{W['fr']}", A)
    if {k: v for k, v in g.items() if v is not None} != {k: v for k, v in antes.items() if v is not None}: W['g'] = {k: v for k, v in g.items() if v is not None}; _g_ef(F, W)
    F.aplica(f"(segredo do Mestre) {f['nome']}: " + ('; '.join(F.tx) or 'a conta das armas'), onde=f['onde'])
    if W['par'] and not g.get('pediu') and f['passo'] >= 1: _encomenda(E, W)


def _acabou(E, F, W):
    """a frente fechou por fora (o sexto passo, a missão, o dono): o par sai da guerra. Com a bandeira trocada, o lugar é de lá, e o outro lado sossega"""
    f = W['f']; F.poe(f"reinos/armas.{W['fr']}", None)
    if not W['par']: F.poe(f"reinos/guerra_casa.{W['fid']}", None); return F.aplica('(segredo do Mestre) a guerra das casas acabou')
    a, b = W['par'].split('|'); p = F.par(a, b); p.pop('guerra', None); p['tregua'] = _dia(E) + T.TREGUA_DIAS; p['ult'] = _dia(E); mot = p.get('mot') or {}
    if f['fim'] == 'desfecho': p['h'] = max(p['h'], -2); F.poe(f"reinos/tomado.{W['a']}", f['onde'])
    else: F.h(a, b, 1)
    if mot: F.apaga(a, b, min(mot, key=lambda m: (mot[m], m)))
    F.aplica(f"(segredo do Mestre) {f['nome']} acabou")


def _seca(E, F, W):
    """quem luta por paga, sem paga, volta para casa"""
    if not W['par']: return False
    a = W['a']; c = R.fora(E).get(a) or {}
    if a == 'r_quitania' and (F.tem(a) < T.QUITANIA['passo'] or (c.get('credito') or {}).get('casa_mae', 1) < T.QUITANIA['credito']): pq = 'a folha de paga secou, e os soldados alugados foram para casa no meio do cerco'
    elif a == 'r_mares' and _mare_grande(E) and F.tem(a) < T.MARES['cobre']: F.move(_capital(E), a, T.MARES['casas']); pq = 'outro pagou mais: na maré grande, os portos mudaram de contrato'
    else: return False
    F.acaba(*W['par'].split('|'), pq); return True
def _mare_grande(E):
    f = getattr(R.parte('leis'), 'mare_grande', None); return bool(f(E)) if f else _dia(E) % 28 == 0


def _grundar(E, F, W):
    """a Porta fechada: um anão de nome sai de Belogar por mês; passa com o inverno"""
    import estado
    d = _dia(E); g = W['g']
    if estado.estacao(E) == 'inverno' and d - g['desde'] >= T.GRUNDAR['minimo']: return F.acaba(*W['par'].split('|'), 'o inverno fechou o que a raiva tinha fechado')
    if (d - g['desde']) % T.GRUNDAR['cada'] or d == g['desde']: return
    o = _beira(E, 'r_grundar'); L = sorted(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x.get('povo') == 'anão' and not x.get('jogador') and x['lugar'] in _povos(E) and x['lugar'] != o and x.get('papel') in ('ferreiro', 'guarda', 'capitão', 'aventureiro', 'mineiro') and not (x.get('marca') or {}).get('chamado') and not estado.fora(E, k))
    if not L: return
    q = estado.sorte(E, 'reinos|chama').choice(L); de = E['gente'][q]['lugar']; F.ef += [['pessoa', q, 'lugar', 'poe', o], ['pessoa', q, 'marca.chamado', 'poe', dict(dia=d, de=de)]]; F.quem.append(q)
    F.diz(de, f"{_nome(E, q)} fechou a porta, pôs o martelo nas costas e foi para o norte: a serra chama os seus", 2, longe='os anões estão indo embora')
def _acorda_no(E):
    """acabada a guerra com Grundar, quem a serra chamou volta para casa"""
    if em_guerra(E, 'r_grundar') or _dia(E) % 7: return
    import estado
    for q, x in list(E['gente'].items()):
        c = (x.get('marca') or {}).get('chamado')
        if c and x['estado'] == 'vivo' and not estado.fora(E, q): estado.aplica(E, 'reino', [['pessoa', q, 'marca.chamado', 'poe', None]] + ([['pessoa', q, 'lugar', 'poe', c['de']]] if c.get('de') in E['lugares'] else []), onde=c.get('de') if c.get('de') in E['lugares'] else None, quem=[q], texto=f"{x['nome']} volta do norte, e abre a porta de novo")


# ---------- a batalha ----------
def _batalha_na_frente(E, F, W, perdeu):
    """depois do dado da semana (ou do passo que andou por fora dele): a peça tomada, quem caiu, a essência que falou, as marcas comparadas"""
    import estado
    g = W['g']; f = W['f']; rs = estado.sorte(E, f"reinos|batalha|{W['fr']}"); fala = g.get('fala') or {}; onde = f['onde']
    if W['par'] and perdeu == 'def' and W['a'] == 'r_quitania': _espalha(E, F, 'r_quitania', T.QUITANIA['passo'])
    if fala or g.get('mudas'):
        us = g.setdefault('usou', {})
        for l, (i, e) in fala.items(): us[i] = e
        if g.get('mudas'): F.tx.append('as duas essências se calaram')
    ctx = dict(perdeu=perdeu, poupa=[], cala=0, sem_motivo=False, rs=rs, onde=onde)
    for l, (i, e) in fala.items(): _verbos(E, F, W, l, i, e, ctx, antes=True)
    if perdeu: _perde(E, F, W, perdeu, ctx)
    for l, (i, e) in fala.items(): _verbos(E, F, W, l, i, e, ctx, antes=False); _aprende_ess(E, F, W, l, i, e, onde)
    _marcas(E, F, W, rs, ctx)


def _espalha(E, F, r, n):
    """a folha de paga: o soldado alugado gasta na borda o que o cofre paga"""
    o = _borda(E, r); F.move(r, o, n)


def _perde(E, F, W, l, ctx):
    """o lado que perdeu: 1 em 3 de ter UMA peça tomada; quem a levava cai ferido (1 em 10, morto)"""
    rs = ctx['rs']; g = W['g']; outro = 'atq' if l == 'def' else 'def'; g.setdefault('perd', {})[l] = (g.get('perd') or {}).get(l, 0) + 1; L = _conta(E, W['fr'], l)
    if ctx.get('mesmo') in L: i = ctx['mesmo']
    elif not L or rs.randrange(T.GUERRA['tomada']): return
    else: i = rs.choices(sorted(L), [1 + L[x][0]['cat'] for x in sorted(L)])[0]
    it, dia = L[i]; q = it['dono']; g['ultimo'] = i; p = E['gente'][q]; novo = _campeao(E, W, outro); A = _armas(E, F, W['fr']); A[l].pop(i, None)
    import estado; s = estado.sinal(E, it) or it.get('feito_por'); marca = f", com a marca de {_nome(E, s)}" if s in E['gente'] else ''
    F.ef += [['item', i, 'uso', 'poe', None]] * bool(it.get('uso'))
    if novo and novo != q: A[outro][i] = [it['cat'], _dia(E)]; F.ef.append(['item', i, 'dono', 'poe', novo])
    else: F.ef += [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', ctx['onde']], ['item', i, 'solto', 'poe', True]]
    F.ef.append(['item', i, 'historia', 'junta', f"Dia {_dia(E)}: tomada de {p['nome']} na guerra, {estado.em(E, ctx['onde'])}"])
    morre = rs.randrange(T.GUERRA['morto']) == 0 or ctx.get('grave') and rs.randrange(ctx['grave']) == 0
    if l in ctx['poupa']: morre = False; fere = False
    else: fere = True
    F.diz(ctx['onde'], f"tomaram {'uma ' if it['nome'].endswith(' Comum') else ''}{it['nome']} das mãos de {p['nome']}{marca}" + (', que não se levantou' if morre else ''), 2, longe='roubaram a espada de um rei', tags=('frente', W['fid']) if W['fid'] else ())
    if morre:
        F.ef.append(['pessoa', q, 'estado', 'poe', 'morto'])
        if p.get('papel') in ('capitão', 'senhor', 'nobre') and W['par'] and not ctx['sem_motivo']: F.acende(W['a'], W['b'], 'sangue')
    elif fere:
        n = min(int(estado.pv_max(p) * T.GUERRA['ferido']), p['pv'] - 1)
        if n > 0: F.ef.append(['pessoa', q, 'pv', 'soma', -n])
        if p.get('papel') in ('capitão', 'nobre') and W['par'] and rs.randrange(T.GUERRA['refem']) == 0 and not ctx['sem_motivo']: F.acende(W['a'], W['b'], 'refem')
def _armas(E, F, fr):
    """a conta das armas que a folha vai gravar"""
    if 'armas' not in F.__dict__: x = copy.deepcopy((_oc(E, 'reinos/armas') or {}).get(fr) or {}); F.armas = {'def': x.get('def') or {}, 'atq': x.get('atq') or {}}
    return F.armas


def _verbos(E, F, W, l, iid, e, ctx, antes):
    """o que a essência faz e o que ela cobra, depois da batalha em que falou (antes: o que protege, vira ou cala vem antes da conta dos caídos)"""
    import estado, regiao, essencias
    c = T.ESS_CONTA[e]; g = W['g']; f = W['f']; rs = ctx['rs']; onde = ctx['onde']; o = 'atq' if l == 'def' else 'def'; d = _dia(E); res = g.setdefault('res', []); lug = E['lugares'][onde]; q = E['itens']['itens'][iid].get('dono'); perdeu = ctx['perdeu']; meu = lug if l == 'def' or not W['par'] else None
    if antes:
        for v in c.get('faz', ()):
            if v[0] == 'poupa': ctx['poupa'].append(l)
            elif v[0] == 'poupa_todos': ctx['poupa'] += ['def', 'atq']
            elif v[0] == 'sem_autor': ctx['sem_motivo'] = True
            elif v[0] == 'de_novo' and perdeu == l and f:
                t = rs.randint(1, 10) + rs.randint(1, 10) + pontos(E, W['fr'])[l == 'atq']; F.tx.append('a batalha perdida se luta de novo')
                if t >= 11: g['mexe'] = g.get('mexe', 0) + (-1 if l == 'def' else 1); ctx['perdeu'] = None
                if g.get('ultimo'): ctx['mesmo'] = g['ultimo']
        for v in c.get('cobra', ()):
            if v[0] == 'ferido_morre' and perdeu == l: ctx['grave'] = v[1]
        return
    if c.get('para'): res.append(dict(l=l, ate=d + c['para'], para=1, e=e))
    if c.get('dura', 1) > 1: res.append(dict(l=l, n=c['n'], de=d + 1, ate=d + 7 * (c['dura'] - 1), e=e))
    for k, n in enumerate(c.get('cresce', ())[1:], 1): res.append(dict(l=l, n=n, de=d + 7 * (k - 1) + 1, ate=d + 7 * k, e=e))
    for v in tuple(c.get('faz', ())) + tuple(c.get('cobra', ())):
        k, a = v[0], v[1] if len(v) > 1 else None
        if k == 'comida':
            n = int((lug['estoque'].get('comida') or 0) * a)
            if n: F.ef.append(['estoque', onde, 'comida', 'soma', n])
        elif k == 'estrada':                                # a estrada do lugar fecha (0: até a paz; a porta que não se abre)
            x = next((x for x, _ in regiao.estradas(E, onde, abertas=True)), None)
            if x: F.ef.append(['lugar', x, 'fechada', 'poe', dict(por=f['nome'] if f and not a else 'o gelo da guerra', dia=d)]); res.append(dict(l=l, e=e, ate=d + a if a else 10 ** 6, estrada=x, **({'segura': 1} if e == 'espinho' else {})))
            elif e == 'espinho': res.append(dict(l=l, e=e, ate=10 ** 6, segura=1))
        elif k == 'segura': pass                            # a conta é a do `estrada` do mesmo espinho
        elif k == 'fere_se_limpo' and _ceu_limpo(E, onde) and _vivo(E, q) and q not in ctx['poupa']: F.ef.append(['pessoa', q, 'pv', 'soma', -max(0, min(int(estado.pv_max(E['gente'][q]) * .2), E['gente'][q]['pv'] - 1))]) if E['gente'][q]['pv'] > 1 else None
        elif k == 'preso' and rs.random() < a and W['par'] and f and f['passo'] >= 5: F.acende(W['a'], W['b'], 'refem')
        elif k == 'quebra':
            L = {i: x for i, (x, _) in _conta(E, W['fr'], o).items() if x['cat'] <= T.RARA}
            if L: i = max(L, key=lambda i: (L[i]['cat'], i)); F.ef += [['item', i, 'dur', 'poe', [0, L[i]['dur'][1]]]] if False else [['item', i, 'dur', 'soma', -L[i]['dur'][0]]]; _armas(E, F, W['fr'])[o].pop(i, None); F.tx.append(f"{L[i]['nome']} se parte")
        elif k == 'depois': res.append(dict(l=l, n=a, de=d + 1, ate=d + 7, e=e))
        elif k == 'abre' and f:
            for x, y in E['lugares'].items():
                if isinstance(y.get('fechada'), dict) and y['fechada'].get('por') == f['nome']: F.ef.append(['lugar', x, 'fechada', 'poe', None]); res.append(dict(l=l, e=e, ate=d + 7, fecha=x))
        elif k == 'dois_sentidos': F.ef.append(['lugar', onde, 'pop', 'soma', -min(5, int((lug.get('pop') or 0) * .02))]) if (lug.get('pop') or 0) >= 50 else None
        elif k == 'produz' and (lug.get('produz') or {}).get('comida'): F.ef.append(['lugar', onde, 'produz.comida', 'poe', round(lug['produz']['comida'] * a, 4)]); res.append(dict(l=l, e=e, ate=d + v[2], volta=['produz.comida', a]))
        elif k == 'mostra' and W['par']:
            p = F.par(W['a'], W['b']); p['ouv'] = sorted(p.get('mot') or {}); x = _reino_do_lado(W, o)
            for L in F.lances():
                if x in (L['a'], L['b']): L['luz'] = 1
        elif k == 'compara': ctx['certo'] = True
        elif k == 'terceiro' and W['par']: t = next((r for r in R.IDS if r not in (W['a'], W['b']) and R.falado(E, r)), None); F.h(_reino_do_lado(W, l), t, -1) if t else None
        elif k == 'foge':
            z = next((y for _, y in regiao.estradas(E, onde) if y in _povos(E)), None)
            if z: x = E['lugares'][z]; F.ef += [['lugar', z, 'pop', 'soma', a]] + [['lugar', z, 'produz.' + b, 'poe', y] for b, y in regiao._escala_produz(x, ((x.get('pop') or 1) + a) / (x.get('pop') or 1))]; e_ = next((r for r, y in regiao.estradas(E, z)), None); import tabelas_regiao as TG; F.ef += [['lugar', e_, 'bando', 'soma', 1]] if e_ and E['lugares'][e_].get('bando', 0) < TG.BANDO_TETO else []
        elif k in ('cala', 'sem_socorro'):
            if k == 'cala' and f:
                for nid, x in (E['mundo'].get('noticias') or {}).items():
                    if x['dia'] == d and W['fid'] in (x.get('tags') or []): F.ef.append(['mundo', 'noticias', nid, 'chegou', 'poe', {x['onde']: [d + a, 0]}])
            else: res.append(dict(l=l, e=e, ate=d + 14, mudo=1))      # nem o pedido de socorro sai: a encomenda da guerra espera
        elif k == 'volta' and perdeu: g['mexe'] = g.get('mexe', 0) - (1 if perdeu == 'def' and f and f['passo'] > 0 else 0)      # os vencidos voltam: a guerra dura mais um passo
        elif k == 'peste' and rs.randrange(a) == 0 and meu: F.depois.append(lambda onde=onde: _peste(E, onde))
        elif k == 'adora': g['adora'] = [l, iid]
        elif k == 'mais_um' and f: g['mexe'] = g.get('mexe', 0) + (1 if l == 'atq' and perdeu == 'def' else -1 if l == 'def' and perdeu != 'def' and f['passo'] > 0 else 0)
        elif k == 'buscar': F.depois.append(lambda onde=onde: _buscar(E, onde))
        elif k == 'motivo_dele' and W['par']:
            t = _aliado(E, W, l); m = next(iter(sum((motivos(E, t, r) for r in R.IDS if r != t), [])), None) if t else None
            if m: F.acende(t if t != HOJE else W['a'], HOJE, m) if t != HOJE else None
        elif k == 'mot' and W['par']: F.acende(W['a'], W['b'], a)
        elif k == 'leva_comida':
            z = R.ponte(W['a']) if W['par'] else None; tem = ((E['lugares'].get(z) or {}).get('estoque') or {}).get('comida') or 0
            n = int((tem or (lug['estoque'].get('comida') or 0)) * a)
            if n and l == 'def': F.ef += ([['estoque', z, 'comida', 'soma', -n]] if tem else []) + [['estoque', onde, 'comida', 'soma', n]]; res.append(dict(l=l, e=e, ate=d + 28, come=n))
            elif n: F.ef.append(['estoque', onde, 'comida', 'soma', -int((lug['estoque'].get('comida') or 0) * a)])
        elif k == 'portao' and f and rs.random() < a: g['mexe'] = g.get('mexe', 0) + (1 if l == 'atq' else -1 if f['passo'] > 0 else 0); F.tx.append('o portão se abriu por dentro')
    F.tx.append(f'{e} falou por {l}')


def _ceu_limpo(E, onde): import ceu; return ceu.nome(E, onde) not in ('chuva', 'lama')
def _peste(E, onde):
    import frentes
    if not any(x['molde'] == 'peste' and x['onde'] == onde for x in frentes.ativas(E).values()): frentes.nasce(E, 'peste', f'lugar:{onde}', onde, cat=0, texto='a febre do arraial passou para dentro (segredo do Mestre)')
def _buscar(E, onde):
    import missoes; q = _manda(E, onde)
    if q: missoes.posta(E, q, onde, 'investigar', 'os_que_sairam', nome_alvo='um punhado de gente daqui que foi parar do outro lado da serra', tipo_ev='reino')


def _vencem(E, F, W):
    """o que a essência deixou e já venceu: a estrada que reabre, a terra que volta a dar, o que o soldado comeu"""
    d = _dia(E); g = W['g']; onde = W['f']['onde']; fica = []
    for x in g.get('res') or []:
        if x['ate'] >= d: fica.append(x); continue
        if x.get('estrada') and isinstance(E['lugares'][x['estrada']].get('fechada'), dict) and E['lugares'][x['estrada']]['fechada'].get('por') == 'o gelo da guerra': F.ef.append(['lugar', x['estrada'], 'fechada', 'poe', None])
        if x.get('fecha') and W['f']['passo'] >= 2 and not E['lugares'][x['fecha']].get('fechada'): F.ef.append(['lugar', x['fecha'], 'fechada', 'poe', dict(por=W['f']['nome'], dia=d)])
        if x.get('volta'): F.ef.append(['lugar', onde, x['volta'][0], 'poe', round((E['lugares'][onde]['produz'].get('comida') or 0) / x['volta'][1], 4)])
        if x.get('come'): F.ef.append(['estoque', onde, 'comida', 'soma', -min(x['come'], int(E['lugares'][onde]['estoque'].get('comida') or 0))])
    if len(fica) != len(g.get('res') or []): g['res'] = fica or None


def _aprende_ess(E, F, W, l, iid, e, onde):
    """a batalha com ela, contada na frente dele: a página do caderno"""
    import estado, caderno
    eu = estado.eu(E)
    if eu and _vivo(E, eu) and not estado.fora(E, eu) and E['gente'][eu]['lugar'] == onde: a, b = T.ESS_GUERRA[e]; F.ef += caderno.aprende(E, eu, f'ess/{e}@guerra', f'na guerra: {a}. Cobra: {b}')


def _marcas(E, F, W, rs, ctx):
    """peça dele nos dois lados: 1 em 4 de alguém comparar as marcas (sem sinete, 1 em 10)"""
    import estado, gente
    eu = estado.eu(E); D = {l: [it for it, _ in _conta(E, W['fr'], l).values() if _dele(E, it, eu)] for l in ('def', 'atq')} if eu else {}
    if not eu or not all(D.values()) or W['g'].get('marcas'): return
    com = all(any(estado.sinal(E, it) == eu for it in L) for L in D.values())
    if not ctx.get('certo') and rs.randrange(T.GUERRA['marca'] if com else T.GUERRA['sem_marca']): return
    W['g']['marcas'] = _dia(E); cs = [k for k in (_campeao(E, W, 'def'), _campeao(E, W, 'atq')) if k]
    for k in cs: F.ef += gente.lembra(E, k, eu, 'armou os dois lados desta guerra', -4)
    F.diz(ctx['onde'], f"puseram duas espadas lado a lado, uma de cada arraial: a marca é a mesma, e é de {_nome(E, eu)}" if com else 'puseram duas espadas lado a lado, uma de cada arraial: a mão que as bateu é a mesma', 3, longe='um ferreiro vendeu a guerra inteira')
    F.depois.append(lambda: R.crime(E, eu, 'dois_lados', viu=tuple(cs)))
    if com:
        def escrevem():
            import caixa
            de = cs[0] if cs else 'os dois capitães'; caixa.nova(E, de, 'que ele diga, por escrito, de que lado bate o martelo', _dia(E) + 7, dict(a='de Belogar' if W['par'] else 'de quem senta na cadeira', b='de nenhum: para de armar os dois', c='não responde'),
                       dict(a=gente.lembra(E, cs[0], eu, 'escolheu o nosso lado', 3) if cs else [], b=[x for k in cs for x in gente.lembra(E, k, eu, 'guardou o martelo', 1)], c=[x for k in cs for x in gente.lembra(E, k, eu, 'não respondeu à minha carta', -1)]), 'c', motivo='as duas marcas')
        F.depois.append(escrevem)


def _forja_do_mundo(E, F, W, d):
    """os outros ferreiros também armam: três Comuns a cada 28 dias de guerra; na das casas, o segundo ferreiro arma o outro lado"""
    import itens, mercado
    g = W['g']; _vencem(E, F, W); T_ = T.MUNDO_FORJA
    if (d - g['desde']) % T_['cada'] or d == g['desde']: return
    fs = sorted((k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x.get('papel') == 'ferreiro' and not x.get('jogador') and x['lugar'] in _povos(E) and (x.get('maestria') or {}).get('forja', 0) >= 4), key=lambda k: (E['lugares'][E['gente'][k]['lugar']]['tipo'] != 'capital', -E['gente'][k]['maestria']['forja'], k))
    for fr, l in zip(fs, ('def',) if W['par'] else ('def', 'atq')):
        q = _campeao(E, W, l); lid = E['gente'][fr]['lugar']; cx = E['gente'][q]['lugar'] if q else None; s0 = E['itens']['seq'] + sum(1 for y in F.ja + F.ef if list(y[:2]) == ['item', 'nasce'])
        if not q or (E['lugares'][lid]['estoque'].get('metal:0') or 0) < 3 * T_['metal'] * 2: continue
        its = [itens.item('arma', 0, familia='lança', dono=q) for _ in range(T_['n'])]; v = int(mercado.valor(its[0]) * __import__('tabelas_lacos').GUERRA_PAGA) * T_['n']
        if F.tem(cx) * T.PAGA_METADE < v: continue
        F.move(cx, fr, v); F.ef += [['estoque', lid, 'metal:0', 'soma', -T_['n'] * T_['metal']]] + [['item', 'nasce', it] for it in its]; A = _armas(E, F, W['fr'])
        for i in range(T_['n']): A[l][f'i{s0 + i + 1:04d}'] = [0, d]
        F.tx.append(f"{_nome(E, fr)} entrega três lanças")


# ---------- a guerra longe: sem frente, uma batalha a cada 14 dias ----------
def _longe(E, F, rs):
    import estado
    for W in guerras(E):
        g = copy.deepcopy(W['g']); d = _dia(E); W['g'] = g
        if not W['par'] or W['fid'] or HOJE in (W['a'], W['b']) or d - (g.get('bat') or g['desde']) < T.GUERRA['batalha']: continue
        a, b = W['a'], W['b']; r2 = estado.sorte(E, f"reinos|longe|{W['fr']}"); X, mudas, N = _ess_da_semana(E, W, _beira(E, a), r2); P = pontos(E, W['fr']); g['bat'] = d
        if not mudas:
            for l, x in X.items():
                if x: g.setdefault('usou', {})[x[0]] = x[1]
        t = {l: r2.randint(1, 10) + r2.randint(1, 10) + max(-T.TETO_ESS, min(T.TETO_ESS, P[i] + N[l] + _resto(W, l, d))) for i, l in enumerate(('def', 'atq'))}; dif = t['atq'] - t['def']; v = a if dif >= T.GUERRA['vence'] else b if -dif >= T.GUERRA['vence'] else None; F.par(a, b)['guerra'] = g
        if v:
            p = b if v == a else a; g.setdefault('ven', {})[v] = (g.get('ven') or {}).get(v, 0) + 1; l = 'def' if p == b else 'atq'; g.setdefault('perd', {})[l] = (g.get('perd') or {}).get(l, 0) + 1
            if r2.randrange(4) == 0: F.acende(a, b, 'sangue' if r2.randrange(2) else 'refem')
            F.diz(_beira(E, v), f"batalha na fronteira: {T.O[v]} {'venceram' if v == 'r_mares' else 'venceu'} a gente {T.DO[p]}", 2, longe=f"{T.O[v]} {'perderam' if v == 'r_mares' else 'perdeu'} feio", lados={p: f"a gente {T.DO[v]} fugiu, e deixou os mortos"}, tags=('batalha',))
            _perde_longe(E, F, W, l, r2)
            if g['ven'][v] >= T.GUERRA['vitorias']: F.move(p, v, int(F.tem(p) * T.GUERRA['ganha'])); F.acaba(a, b, f"{T.O[v]} {'venceram' if v == 'r_mares' else 'venceu'} três vezes", h=2); F.poe(f'reinos/fome.{p}', d + 56)
        F.tx.append(f'batalha longe ({a} e {b}): {v or "ninguém"}')
def _perde_longe(E, F, W, l, rs):
    L = _conta(E, W['fr'], l)
    if not L or rs.randrange(T.GUERRA['tomada']): return
    i = sorted(L)[rs.randrange(len(L))]; o = 'atq' if l == 'def' else 'def'; A = _armas(E, F, W['fr']); A[l].pop(i, None); q = _campeao(E, W, o); it = L[i][0]
    F.ef += [['item', i, 'uso', 'poe', None]] * bool(it.get('uso')) + ([['item', i, 'dono', 'poe', q]] if q else [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', _beira(E, W['a'])], ['item', i, 'solto', 'poe', True]])
    if q: A[o][i] = [it['cat'], _dia(E)]
    F.poe(f"reinos/armas.{W['fr']}", dict(A))


# ==================== A COROA: como fecha ====================
def _coroa_anda(E):
    """a guerra das casas acabou? Reina quem a venceu; barrada, fica quem senta. A regência que vence devolve a cadeira"""
    import estado
    feitas = _oc(E, 'reinos/coroas_vistas') or []; d = _dia(E); W = E['mundo'].get('reinos') or {}; cap = _capital(E)
    for fid, f in (E['mundo'].get('frentes') or {}).items():
        if f.get('molde') != 'guerra' or not f.get('fim') or fid in feitas or not str(f['dono']).startswith('casa:') or HOJE not in W or not cap: continue
        c = str(f['dono'])[5:]; senta = W[HOJE].get('casa'); fica = c if f['fim'] == 'desfecho' else senta; perdeu = senta if fica == c else c; g = _oc(E, 'reinos/regencia') or {}
        ef = [['mundo', 'oculto', 'reinos/coroas_vistas', 'poe', feitas + [fid]]]
        if g.get('ate', 0) >= d: return estado.aplica(E, 'reino', ef, texto='(segredo do Mestre) a guerra parou na regência')
        ef += [['mundo', 'reinos', HOJE, 'casa', 'poe', fica], ['lugar', cap, 'casa', 'poe', fica], ['mundo', 'oculto', 'reinos/coroa', 'poe', dict(casa=fica, perdeu=perdeu, dia=d)]]
        ef += R.nova(E, cap, f"{_cap(_casa_nome(E, fica))} têm a cadeira e o papel: há um selo só em Belogar", 3, ('coroa',), ja=ef, longe='dizem que há rei novo'); return estado.aplica(E, 'mestre', ef, onde=cap, texto=f"a coroa deixa de estar partida: {_casa_nome(E, fica)}")
    g = _oc(E, 'reinos/regencia') or {}
    if g.get('ate') and g['ate'] < d:
        c = W.get(HOJE, {}).get('casa'); ef = [['mundo', 'oculto', 'reinos/regencia', 'poe', None]] + ([['lugar', cap, 'casa', 'poe', c], ['mundo', 'oculto', 'reinos/coroa', 'poe', dict(casa=c, perdeu=next((x for x in g['casas'] if x != c), None), dia=d)]] if cap and c else [])
        ef += R.nova(E, cap, f"o ano da regência acabou: {_casa_nome(E, c)} voltam a sentar sozinhos", 3, ('coroa',), ja=ef); estado.aplica(E, 'mestre', ef, onde=cap, texto='a regência acaba')


def regencia(E, sim, quem=None):
    """três dos quatro assinaram: manda o mais velho por um ano, os dois selos valem, a guerra das casas para, e o par com todo reino ganha +1"""
    import estado, frentes
    st, cs = coroa(E); d = _dia(E); cap = _capital(E); velho = max(sim, key=lambda k: (E['gente'][k].get('idade') or 0, k)); F = Folha(E); F.tipo = 'mestre'; F.quem = list(sim) + [k for k in [quem] if k]
    if len(cs) < 2: cs = (cs + [E['gente'][velho].get('casa')])[:2]
    for r in R.IDS: F.h(HOJE, r, 1)
    F.poe('reinos/regencia', dict(desde=d, ate=d + T.REGENCIA['dias'], quem=velho, casas=cs, sim=list(sim))); F.poe('reinos/coroa_sim', None)
    F.diz(cap, f"os senhores assinaram: não há rei por um ano, manda {_nome(E, velho)}, e os dois selos valem", 3, longe='Belogar ficou sem rei, e ninguém morreu', tags=('coroa',)); F.aplica('a regência: os quatro assinaram', onde=cap)
    for fid, f in list(frentes.ativas(E).items()):
        if f['molde'] in ('trono', 'guerra') and str(f['dono']).startswith('casa:'): frentes.barra(E, fid, 'os quatro assinaram')
    return velho


# ==================== O PREÇO ====================
_CACHE = [None, None, None, None]
def _regras(E):
    """as regras de preço de hoje: [(lugares ou None, o que casa com o bem, fator)]. Refaz só quando o dia, os pares ou a semana mudam"""
    P = pares(E); M = _oc(E, 'reinos/move') or {}; d = _dia(E)
    if _CACHE[0] is P and _CACHE[1] is M and _CACHE[2] == (d, id(E['lugares'])): return _CACHE[3]
    import tabelas_reinos_vida as TV, regiao
    out = []
    for k, p in P.items():
        a, b = k.split('|'); g = p.get('guerra'); fe = p.get('fecho')
        if _est(p) == 'fecho' or g: out += [(x, 'proprio', set(TV.PROPRIA.get(y, ())), T.FECHO_PRECO) for x, y in ((a, b), (b, a))]
        elif fe and fe[1] >= d: out.append((b if fe[0] == a else a, 'proprio', set(TV.PROPRIA.get(fe[0], ())), T.FECHO_PRECO))
        if g and g.get('front'):
            f = (E['mundo'].get('frentes') or {}).get(g['front']) or {}
            if f.get('onde') in E['lugares']: s = regiao.saltos(E, f['onde'], so_abertas=False); out.append(({x for x, n in s.items() if n <= T.GUERRA_PERTO}, 'metal', None, T.GUERRA_METAL))
        elif g and HOJE in (a, b): out.append((HOJE, 'metal', None, T.GRUNDAR_METAL))
    for k, dia in M.items():
        m = T.MOVES.get(k) or {}
        if m.get('preco') and dia is not None and d - dia < 7 * m['dura']: L = {_beira(E, m['r']), R.borda(m['r']), R.ponte(m['r'])}; out += [(L, bem, None, f) for bem, f in m['preco'].items()]
    _CACHE[:] = [P, M, (d, id(E['lugares'])), out]; return out
def fatores(E, lid, bem):
    L = _regras(E)
    if not L: return ()
    b = bem.split(':')[0]; r = (E['lugares'].get(lid) or {}).get('reino') or HOJE
    return [f for onde, que, prop, f in L if (r == onde if isinstance(onde, str) else lid in onde) and ((bem in prop or b in prop) if que == 'proprio' else b == que)]
def moeda_fator(E, r):
    d = _dia(E); M = _oc(E, 'reinos/move') or {}; mo = {'r_orvalia': 'claro'}.get(r)
    return next((m['preco'][mo] for k, m in T.MOVES.items() if m['r'] == r and mo in (m.get('preco') or {}) and d - (M.get(k) if M.get(k) is not None else -999) < 7 * m['dura']), 1.0)


# ==================== O QUE ELE SABE, E A TELA ====================
def conhece(E, pid, L):
    """ele já ouviu este lance? (a notícia chegou aonde ele está, ou ele viu por outro jeito)"""
    if L.get('luz') or pid in (L.get('sab') or []): return True
    lid = E['gente'][pid]['lugar']; t = f"lance/{L['n']}"; import noticias
    if L['k'] == 'emprestimo' and L.get('alvo') in E['lugares'] and L['abriu'] == _oc(E, 'reinos/sinal4'): return R.ouvido(E, pid, 'r_quitania')
    return any(t in (n.get('tags') or []) and lid in n['chegou'] and n['chegou'][lid][0] <= _dia(E) for n in (E['mundo'].get('noticias') or {}).values())
def _quem(E, pid, r): return T.O[r] if R.ouvido(E, pid, r) else 'gente de um reino que ele não conhece'
def _titulo(E, pid, L):
    v = L.get('alvo'); al = _nome(E, v) if v in E['gente'] else E['lugares'][v]['nome'] if v in E['lugares'] else None
    return f"{NOME_LANCE[L['k']]}, {_quem(E, pid, L['a'])} e {_quem(E, pid, L['b'])}" + (f" ({al})" if al else '')
NOME_LANCE = {'caravana': 'caravana', 'casamento': 'casamento', 'emprestimo': 'pão emprestado', 'entrega': 'troca de procurados', 'fecho': 'ponte que fecha', 'espia': 'gente que pergunta demais', 'aliciar': 'mão de ferreiro comprada', 'refugiados': 'gente que chega', 'marcos': 'briga de divisa', 'ultimato': 'ultimato', 'tregua': 'trégua', 'perdao': 'perdão antigo'}


def _mot_ouvido(E, pid, k, m):
    p = pares(E).get(k) or {}; return m in (p.get('ouv') or [])


def pares_tela(E, pid, a):
    """a mesa dos cinco, pelo que ele ouviu"""
    L = [('A MESA DOS CINCO' if all(R.ouvido(E, pid, r) for r in R.IDS) else 'A MESA DOS REINOS') + ' (o que se diz em voz alta; o resto é "?")']; n = 0
    for k, (_, _, diz) in T.PARES.items():
        x, y = k.split('|')
        if not (R.ouvido(E, pid, x) and R.ouvido(E, pid, y)): n += 1; continue
        p = par(E, x, y); sei = [T.MOTIVOS[m][0] for m in p.get('mot') or {} if _mot_ouvido(E, pid, k, m)]; falta = len(p.get('mot') or {}) - len(sei)
        L.append(f"- {_cap(T.O[x])} e {T.O[y]}: {diz}. {_cap(T.ESTADO_DIZ[_est(p)])}. Motivos: {', '.join(sei + ['?'] * bool(falta)) or 'nenhum que se diga'}")
    if n: L.append('- ? (há mais, de que ele não ouviu falar)')
    st, cs = coroa(E); L.append('- Belogar por dentro: ' + ({'partida': 'dois selos', 'regencia': 'a regência'}.get(st, 'um selo')) + f" ({' e '.join(_casa_nome(E, c) for c in cs)}). `reinos.py coroa`")
    return '\n'.join(L)


def _quando(E, L, no=''):
    """o dia do lance, como se diz: o que já passou da hora (outro caiu na vez dele) é de qualquer dia desta semana"""
    return 'a qualquer dia desta semana' if L['cai'] < _dia(E) else f"{no}Dia {L['cai']}"
def lance_tela(E, pid, L):
    m = T.LANCES[L['k']]; O = [f"LANCE {L['n']}: {_titulo(E, pid, L)}. Acontece {_quando(E, L, 'no ')}, se ninguém mexer: {_chance_diz(E, pid, L)}.", f"  O que se vê: {_frase(E, L, m['sinal']) if R.ouvido(E, pid, L['a']) and R.ouvido(E, pid, L['b']) else _cap(m['longe'])}."]
    if L.get('viu'): O.append(f"  O que ele notou: {L['viu']}." + (f" `reinos.py lance {L['n']} prova`: dizer em voz alta." if L.get('cam') and L['viu'] != 'nada fora do lugar' else ''))
    if _toca(L) and L['k'] in T.VOTA: O.append('  As casas votam: ' + ' · '.join(_voto_diz(E, pid, c, v, L) for c, v in votos(E, _outro(L['a'], L['b']), L).items()) + '. Dois a dois, não.')
    q = _decide(E, L); ja = L.get('fez') or []; mot = par(E, L['a'], L['b']).get('mot') or {}
    if q: O.append(f"  Quem decide: {_nome(E, q)}, {__import__('estado').em(E, E['gente'][q]['lugar'])}.")
    O.append('  Ele pode (uma vez cada): ' + ' · '.join(x for x in (f"`lance {L['n']} fala favor|contra` ({_fala_chance(E, pid, q)}; ganhou, a sorte anda 2)" if 'fala' not in ja and q else '', f"`da ITEM favor|contra` (Rara 1, Épica ou melhor 2)" if 'da' not in ja and q else '', '`conta PID` (a quem perde com ele: anda 1 contra, e o outro lado sabe em 14 dias)' if 'conta' not in ja else '', '`apaga MOTIVO` · `acende MOTIVO`' if 'mot' not in ja else '', f"`olha` (Percepção contra {T.OLHA['contra']}, 1 bloco)" if not L.get('viu') else '') if x))
    if mot: O.append('  Os motivos que ele sabe: ' + (', '.join(f"{m_} ({T.MOTIVOS[m_][0]}; apaga: {T.MOTIVOS[m_][3]})" for m_ in mot if _mot_ouvido(E, pid, chave(L['a'], L['b']), m_)) or '?'))
    return '\n'.join(O)
def _chance(E, L):
    """a chance de o lance vencer, com o que ele tem hoje: o mesmo dado de _cai, e o que o mundo empurra (_empurra), somado por casos"""
    import regiao
    k, v = L['k'], L.get('alvo')
    if k == 'emprestimo' and (v not in E['lugares'] or regiao.dias_de_comida(E, v) >= T.COMIDA_POUCA) or k == 'ultimato' and len(par(E, L['a'], L['b']).get('mot') or {}) < 2: return 0.0
    M = [0]
    if _toca(L):
        P = [d['puxa'].get(_outro(L['a'], L['b']), 0) for d in casas(E).values()]; P = [x for x in P if abs(x) >= 2]; s = -1 if k in ('fecho', 'marcos', 'ultimato', 'espia') else 1
        M = [_empurra(E, L, None)] if k in T.VOTA else [0] * len(P) + [s if x > 0 else -s for x in P] or [0]
    q = lambda n: sum(a + b + n >= T.ABRE['contra'] for a in range(1, 11) for b in range(1, 11)) / 100
    return sum(q(max(-T.ABRE['peso'], min(T.ABRE['peso'], L['peso'] + x))) for x in M) / len(M)
def _chance_diz(E, pid, L):
    """o número, se ele sabe o que pesa (os dois reinos, e o que cada casa vota); senão, `?`"""
    if not (R.ouvido(E, pid, L['a']) and R.ouvido(E, pid, L['b'])): return 'hoje, a chance é ? (não conhece um dos dois)'
    if _toca(L) and L['k'] in T.VOTA and any(_voto_diz(E, pid, c, v, L).endswith('?') for c, v in votos(E, _outro(L['a'], L['b']), L).items()): return 'hoje, a chance é ? (não sabe como votam todas as casas)'
    return f'hoje, {round(100 * _chance(E, L))} em 100'
def _fala_chance(E, pid, q):
    """a conta da conversa, antes de ela se abrir; com quem está longe, só lá"""
    import estado, fala
    if estado.fora(E, pid) or estado.fora(E, q) or E['gente'][q]['lugar'] != E['gente'][pid]['lugar']: return 'a chance, só diante de quem decide'
    c = fala.conta(E, pid, q, T.FALA['degrau']); return 'não o ouve' if c['surdo'] else f"passa {round(100 * c['passa'])} em 100"
def _voto_diz(E, pid, c, v, L):
    import gente; s = _senhor(E, c); falou = s and ((E['gente'][s].get('afeto') or {}).get(pid) or s in (L.get('fal') or []))
    return f"{_casa_nome(E, c)}: {('inclina-se' if v[1] else 'resiste') if falou else '?'}"


# ==================== OS COMANDOS ====================
def _pega_lance(E, pid, t):
    L = _ls(E, int(t)) if str(t).isdigit() else None
    if not L or not conhece(E, pid, L): sys.exit(f'não há lance "{t}" que ele conheça (`reinos.py lance` mostra os que ele ouviu)')
    return copy.deepcopy(L)
def _grava_lance(F, L): F.lances(); F.L = [L if x['n'] == L['n'] else x for x in F.L]
def _uma_vez(L, k):
    if k in (L.get('fez') or []): sys.exit(f"neste lance ele já fez isso uma vez ({k}). Nada mudou.")
    L['fez'] = (L.get('fez') or []) + [k]
def _aqui(E, pid, q, o_que):
    import estado
    if not _vivo(E, q): sys.exit(f'não há quem ouça: {o_que}. Nada mudou.')
    if estado.fora(E, pid) or estado.fora(E, q) or E['gente'][q]['lugar'] != E['gente'][pid]['lugar']: sys.exit(f"{_nome(E, q)} está {estado.em(E, E['gente'][q]['lugar'])}: {o_que} é cara a cara. Nada mudou.")
def _acha(E, pid, t):
    import nome_lamina; k = nome_lamina._quem_e(E, pid, t); return k if k in E['gente'] else sys.exit(f'não há "{t}" aqui')


def _lance(E, pid, a):
    import estado
    if not a:
        L = [x for x in lances(E) if conhece(E, pid, x)]
        return 'Os lances que ele ouviu:\n' + '\n'.join(f"- {x['n']}: {_titulo(E, pid, x)}: {_quando(E, x)}" for x in L) if L else 'Nenhum lance de fora chegou aos ouvidos dele.'
    L = _pega_lance(E, pid, a[0]); v = a[1] if len(a) > 1 else None; R_ = a[2:]; estado.presente(E, pid, 'mexer num lance')
    if not v: return lance_tela(E, pid, L)
    F = Folha(E); F.quem = [pid]
    if v == 'fala': return _fala_lance(E, pid, F, L, R_)
    if v == 'da': return _da_lance(E, pid, F, L, R_)
    if v == 'conta': return _conta_lance(E, pid, F, L, R_)
    if v in ('apaga', 'acende'): return _motivo_lance(E, pid, F, L, v, R_)
    if v == 'olha': return _olha_lance(E, pid, F, L)
    if v == 'prova': return _prova_lance(E, pid, F, L)
    sys.exit(f'não entendi "{v}": fala, da, conta, apaga, acende, olha, prova. Nada mudou.')


def _sentido(R_):
    s = next((x for x in R_ if x in ('favor', 'contra')), None) or sys.exit('diga de que lado: `favor` (que o lance caia) ou `contra`. Nada mudou.'); return s, 1 if s == 'favor' else -1
def _fala_lance(E, pid, F, L, R_):
    """a conversa com quem decide: a conta primeiro (o mesmo par do fala.py), e `vai` rola. Num lance em que as casas votam, com=PID leva a conversa a outro senhor"""
    import fala
    s, n = _sentido(R_); q = next((_acha(E, pid, x[4:]) for x in R_ if x.startswith('com=')), None) or _decide(E, L); jeito = next((x[6:] for x in R_ if x.startswith('jeito=')), 'firme'); _uma_vez(L, 'fala'); _aqui(E, pid, q, 'essa conversa')
    if q != _decide(E, L) and not any(_senhor(E, c) == q for c in casas(E)): sys.exit(f"{_nome(E, q)} não decide isto. Nada mudou.")
    if 'vai' not in R_: return fala.conta_pedido(E, pid, q, T.FALA['degrau'], jeito) + f"\nSe ganhar, a sorte do lance anda {T.FALA['peso']} {'a favor' if n > 0 else 'contra'}. Para falar: `reinos.py lance {L['n']} fala {s}{' com=' + q if q != _decide(E, L) else ''} jeito={jeito} vai`."
    r, tx = fala.pede(E, pid, q, T.FALA['degrau'], f"que o trato de fora {'vá em frente' if n > 0 else 'não saia'}", jeito)
    if r['ganhou']: L['peso'] = L['peso'] + n * T.FALA['peso']; L['fal'] = (L.get('fal') or []) + [q]
    _grava_lance(F, L); F.aplica(f"{_nome(E, pid)} fala com {_nome(E, q)} do trato de fora", onde=E['gente'][pid]['lugar']); return tx + (f"\nA sorte do lance anda {T.FALA['peso']} {'a favor' if n > 0 else 'contra'}." if r['ganhou'] else '\nO lance fica como estava.')


def _peca_dele(E, pid, iid, q, cat=0, tipos=None):
    """a peça que ele vai entregar, conferida (as recusas de dar uma peça), ou sys.exit"""
    import unica_gente
    it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}". Nada mudou.')
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não é dele. Nada mudou.")
    if tipos and it['tipo'] not in tipos: sys.exit(f"{it['nome']} não serve: aqui conta {', '.join(tipos)}. Nada mudou.")
    if it['cat'] < cat: sys.exit(f"{it['nome']} é pouco: pede {('uma peça ' + _CATF[cat]) if cat < len(_CATF) else 'mais'} ou melhor. Nada mudou.")
    if it.get('maldita'): sys.exit(f"{it['nome']} tem algo de errado, e vê-se na hora: não aceitam. Nada mudou.")
    if (it.get('dur') or [1])[0] <= 0: sys.exit(f"{it['nome']} está quebrada. Nada mudou.")
    if it.get('uso'): sys.exit(f"{it['nome']} está em uso: guarde antes (`ato.py tirar {iid}`). Nada mudou.")
    if any(o.get('item') == iid for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} está numa obra aberta. Nada mudou.")
    unica_gente.vendavel(E, pid, iid, q); return it
_CATF = ('Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica')
def _passa_peca(E, pid, iid, q, como):
    """os efeitos de a peça mudar de mão, e entrar em uso se serve melhor que a de agora"""
    import nome_lamina
    it = E['itens']['itens'][iid]; tem = [o for o in E['itens']['itens'].values() if o.get('dono') == q and o.get('uso') and o['tipo'] == it['tipo']]
    ve = nome_lamina._veste(E, q, dict(it, dono=None)) if it['tipo'] in nome_lamina._USO and it['tipo'] in T.MAO and all(o['cat'] < it['cat'] for o in tem) else None
    return [['item', iid, 'dono', 'poe', q], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {_nome(E, pid)} a entregou a {_nome(E, q)}, {como}"]] + (ve or [])


def _da_lance(E, pid, F, L, R_):
    import gente
    s, n = _sentido(R_); iid = next((x for x in R_ if x not in ('favor', 'contra')), None) or sys.exit('diga a peça: `lance N da ITEM favor|contra`. Nada mudou.'); q = _decide(E, L); _uma_vez(L, 'da'); _aqui(E, pid, q, 'essa entrega'); it = _peca_dele(E, pid, iid, q, T.RARA)
    p = 2 if it['cat'] >= T.EPICA else 1; L['peso'] += n * p; F.ef += _passa_peca(E, pid, iid, q, 'pelo trato de fora') + gente.lembra(E, q, pid, f"me deu {it['nome']} pelo trato de fora", 3)
    if L['k'] == 'casamento' or 'leito' in F.par(L['a'], L['b']).get('mot', {}) and n > 0: F.apaga(L['a'], L['b'], 'leito', pid)
    _grava_lance(F, L); F.aplica(f"{_nome(E, pid)} dá {it['nome']} a {_nome(E, q)}", onde=E['gente'][pid]['lugar']); return f"{_nome(E, q)} recebe {it['nome']}. A sorte do lance anda {p} {'a favor' if n > 0 else 'contra'}."


def _conta_lance(E, pid, F, L, R_):
    q = _acha(E, pid, R_[0]) if R_ else sys.exit('diga a quem contar: `lance N conta PID`. Nada mudou.'); _uma_vez(L, 'conta'); _aqui(E, pid, q, 'contar'); c = E['gente'][q].get('casa'); r = _outro(L['a'], L['b']) if _toca(L) else L['b']
    perde = casas(E).get(c, {}).get('puxa', {}).get(r, 0) < 0 or (E['gente'][q].get('marca') or {}).get('de_reino') == L['b'] or E['gente'][q].get('papel') == 'capitão' and L['k'] in ('fecho', 'marcos', 'ultimato', 'espia', 'aliciar')
    if not perde: sys.exit(f"{_nome(E, q)} não perde nada com isto: não ouve. Nada mudou.")
    import gente; d = _decide(E, L); L['peso'] -= 1; F.ef += gente.lembra(E, q, pid, 'me contou um trato que ia contra mim', 2)
    if d and d != q: F.poe('reinos/soube', (_oc(E, 'reinos/soube') or []) + [dict(dia=_dia(E), quem=d, de=pid)])
    _grava_lance(F, L); F.aplica(f"{_nome(E, pid)} conta a {_nome(E, q)} o que se trata lá fora", onde=E['gente'][pid]['lugar']); return f"{_nome(E, q)} ouve até o fim, e sai sem beber. A sorte do lance anda 1 contra. Em {T.SOUBE_DIAS} dias o outro lado sabe quem contou."


def proibida(r, bem):
    """a matéria é proibida no reino r?"""
    b = bem.split(':')[0]
    try: import tabelas_materiais as TM
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return False
    m = TM.MATERIAL.get(b) or {}; import tabelas_reinos_leis as TL; return (m.get('lei') or {}).get(r) == 'proibido' or TL.LEI_ESSENCIA.get(r, {}).get(m.get('essencia')) == 'proibido'


def _motivo_lance(E, pid, F, L, v, R_):
    """apagar ou acender um pé, com o que cada motivo pede (tabelas_reinos_mesa.MOTIVOS). Os dois precisam ser verdade na hora: a peça, a pessoa, o lugar"""
    import estado, gente, ato
    m = R_[0] if R_ else None; a, b = L['a'], L['b']; p = par(E, a, b); g = E['gente'][pid]; lid = g['lugar']; pe = [_beira(E, r) for r in (a, b) if r != HOJE]; carga = g.get('carga') or {}; ma = g.get('marca') or {}
    if m not in T.MOTIVOS: sys.exit(f"diga o motivo: {', '.join(T.MOTIVOS)}. Nada mudou.")
    if v == 'apaga' and m not in (p.get('mot') or {}): sys.exit(f"não é por {T.MOTIVOS[m][0]} que eles brigam, ou ele não achou onde pegar. Nada mudou.")
    na = lambda: lid in pe + [R.borda(r) for r in (a, b) if r != HOJE] or sys.exit(f"isto se faz na fronteira ({' ou '.join(E['lugares'][x]['nome'] for x in pe)}). Nada mudou."); como = T.MOTIVOS[m][3 if v == 'apaga' else 2]; tx = ''
    if not como: sys.exit(f"{T.MOTIVOS[m][0]}: isso não se acende à mão. Nada mudou.")
    _uma_vez(L, 'mot'); bl = 0; cap = _manda(E, lid, True) or _capitao_de(E, _outro(a, b))
    if m == 'materia':
        na(); bem = next((x for x, n in carga.items() if n > 0 and any(proibida(r, x) for r in (a, b))), None) or sys.exit(f"ele não traz matéria que um dos dois proíba ({como}). Nada mudou.")
        F.ef += [['pessoa', pid, f'carga.{bem}', 'soma', -carga[bem]]]; tx = f"o lote de {estado.nome_bem(bem)} fica na mesa da fronteira" if v == 'apaga' else f"o lote de {estado.nome_bem(bem)} some por baixo do balcão"
        if v == 'acende': n = F.move(lid, pid, 5 * carga[bem]); F.ef.append(['estoque', lid, bem, 'soma', carga[bem]]); tx += f", e pagam {n} de prata"
    elif m == 'letra' and v == 'apaga':
        e = next((k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x.get('papel') == 'escriba' and x['lugar'] == lid), None); emp = next(((x, y) for x, y in (_oc(E, 'reinos/empenho') or {}).items() if y), None)
        if e: bl = 2; tx = f"{_nome(E, e)} lê a conta de trás para a frente, e a conta está errada"; F.ef += gente.lembra(E, e, pid, 'fez a conta comigo, e era a conta que estava errada', 1)
        elif emp and 'r_quitania' in (a, b) and g['moedas'] >= emp[1]['n']: F.move(pid, 'r_quitania', emp[1]['n']); F.poe(f'reinos/empenho.{emp[0]}', None); tx = f"ele paga {emp[1]['n']} de prata pela vila de {E['lugares'][emp[0]]['nome']}"
        else: sys.exit(f"não há escriba aqui, nem prata que chegue ({como}). Nada mudou.")
    elif m == 'letra':
        if 'r_quitania' not in (a, b) or not any((x or {}).get('vence', 10 ** 9) < _dia(E) for x in (ma.get('nos') or {}).values()): sys.exit(f"é preciso ter conta vencida no leste ({como}). Nada mudou.")
        tx = 'ele diz na porta da Casa que não paga'
    elif m == 'teto':
        q = next((k for r in (a, b) for k in procurados(E, r) if k != pid and E['gente'][k]['lugar'] == lid and not estado.fora(E, k)), None) or sys.exit(f"não há aqui quem um dos dois procure ({como}). Nada mudou.")
        if v == 'apaga': na(); F.ef += _alivia(E, q, (a, b)) + gente.lembra(E, q, pid, 'me levou à ponte', -5); tx = f"{_nome(E, q)} atravessa entre dois guardas"
        else:
            F.ef += gente.lembra(E, q, pid, 'me escondeu', 5); tx = f"{_nome(E, q)} dorme atrás da bigorna"; f = getattr(R.parte('leis'), 'escondeu_gente', None)
            if f: ef_, t_ = f(E, pid, q, max([(x or {}).get('g', 0) for x in ((E['gente'][q].get('marca') or {}).get('procurado') or {}).values()] or [1])); F.ef += ef_; tx += f'. {t_}' if t_ else ''
    elif m == 'sangue':
        _aqui(E, pid, cap, 'dizer isto'); it = next((x for x in E['itens']['itens'].values() if _dele(E, x, pid) and _vivo(E, x.get('dono')) and x['dono'] not in (pid, cap) and x['tipo'] == 'arma' and (R.reino_de(E, E['gente'][x['dono']]['lugar']) in (a, b))), None) or sys.exit(f"nenhuma arma dele está na mão de quem interesse ({como}). Nada mudou.")
        F.ef += gente.lembra(E, it['dono'], pid, 'disse o meu nome ao capitão', -5); tx = f"ele diz o nome: {_nome(E, it['dono'])}. O capitão escreve, e agradece sem olhar"
    elif m == 'leito' and v == 'apaga':
        iid = R_[1] if len(R_) > 1 else sys.exit('diga a peça do dote: `lance N apaga leito ITEM` (Rara ou melhor). Nada mudou.'); q = _decide(E, L); _aqui(E, pid, q, 'o dote'); it = _peca_dele(E, pid, iid, q, T.RARA); F.ef += _passa_peca(E, pid, iid, q, 'pelo dote que faltou') + gente.lembra(E, q, pid, 'pagou o dote que faltava', 4); tx = f"{it['nome']} paga o dote que faltou"
    elif m == 'leito':
        if L['k'] != 'casamento' or lid != _lugar(E, L): sys.exit(f"é preciso haver festa, e estar nela ({como}). Nada mudou.")
        L['peso'] -= 2; F.ef += gente.lembra(E, _decide(E, L), pid, 'estragou a minha festa', -4); tx = 'ele conta, com a taça na mão, o que ninguém devia ouvir'
    elif m == 'olho':
        _aqui(E, pid, cap, 'essa conversa'); import fala
        if 'vai' not in R_: return fala.conta_pedido(E, pid, cap, 'médio', 'firme') + f"\nPara falar: `reinos.py lance {L['n']} {v} olho vai`."
        r, t2 = fala.pede(E, pid, cap, 'médio', 'solte o homem inteiro' if v == 'apaga' else 'prenda aquele que pergunta demais', 'firme')
        if not r['ganhou']: _grava_lance(F, L); F.aplica(f"{_nome(E, pid)} fala do espião com {_nome(E, cap)}", onde=lid); return t2
        tx = t2 + '\n' + ('o homem volta calado para a terra dele, e deve um favor' if v == 'apaga' else 'levam o homem, e ele não era espião de ninguém')
    elif m == 'marco': na(); bl = 2; tx = 'debaixo do mato, a dez passos, a pedra velha: com o corte de talhadeira de quem a pôs. Ele a mostra aos dois lados'
    elif m == 'refem':
        iid = R_[1] if len(R_) > 1 else sys.exit('diga a peça do resgate: `lance N apaga refem ITEM`. Nada mudou.'); na(); q = _capitao_de(E, _outro(a, b)) or cap; _aqui(E, pid, q, 'o resgate'); it = _peca_dele(E, pid, iid, q, 1); F.ef += _passa_peca(E, pid, iid, q, 'pelo refém'); tx = f"{it['nome']} fica, e o preso atravessa a pé"
    if bl:
        f, pq = ato.passa(E, pid, bl, 'esperar', 'leve', texto='o mato da divisa' if m == 'marco' else 'a conta com o escriba')
        if f < bl: return f"{pq or 'interrompido'}: ele não acabou. O lance fica como estava."
        F.P.clear(); F.L = None
        if _ls(E, L['n']) is None: return 'quando ele acabou, o lance já tinha caído.'
    if v == 'apaga': _grava_lance(F, L); F.apaga(a, b, m, pid); fim = 'Um pé a menos.' + (' O ultimato caiu no chão.' if not any(x['n'] == L['n'] for x in F.L) and L['k'] == 'ultimato' else '')
    else: _grava_lance(F, L); F.acende(a, b, m); fim = 'Um pé a mais para a briga.'
    k = chave(a, b); q_ = F.par(a, b); q_['ouv'] = sorted(set((q_.get('ouv') or []) + ([m] if m in q_['mot'] else []))) or None; q_['ouv'] or q_.pop('ouv'); F.aplica(f"{_nome(E, pid)}: {tx.splitlines()[-1]}", onde=lid); return _cap(tx) + '. ' + fim


def _olha_lance(E, pid, F, L):
    """perguntar em volta: 1 bloco, no lugar onde a coisa acontece, um teste"""
    import teste, ato, estado
    o = _lugar(E, L)
    if E['gente'][pid]['lugar'] != o: sys.exit(f"é {estado.em(E, o)} que se vê isto. Nada mudou.")
    if L.get('viu'): sys.exit(f"ele já olhou: {L['viu']}. Nada mudou.")
    r = teste.rola(E, 'olhar o que não se diz no trato', 'Percepção', T.OLHA['contra'], quem=pid); ok = r['total'] >= r['contra']; f, pq = ato.passa(E, pid, T.OLHA['blocos'], 'esperar', 'leve', texto='ele fica por perto, e olha'); L2 = _ls(E, L['n'])
    if L2 is None: return teste.diz(E, r) + '\nEnquanto ele olhava, acabou.'
    L = copy.deepcopy(L2); S = _segredo()['CAMADA'][L['k']]; L['viu'] = (S[1] if L.get('cam') else 'nada fora do lugar') if ok else None; tx = L['viu'] or 'ele olha, e não entende o que vê'
    if L['viu'] is None: L.pop('viu')
    else:
        F = Folha(E); F.quem = [pid]; _grava_lance(F, L); p = F.par(L['a'], L['b'])
        if p.get('mot'): p['ouv'] = sorted(set((p.get('ouv') or []) + [min(p['mot'], key=lambda m: (m in (p.get('ouv') or []), m))]))
        F.aplica(f"{_nome(E, pid)} olha de perto o trato de fora", onde=o)
    return teste.diz(E, r) + '\n' + _cap(tx) + '.'


def _prova_lance(E, pid, F, L):
    """dizer em voz alta o que ele notou: o lance muda pelo que era de verdade"""
    import gente
    if not L.get('cam') or not L.get('viu') or L['viu'] == 'nada fora do lugar': sys.exit('ele não tem o que provar neste trato (`lance N olha`). Nada mudou.')
    o = _lugar(E, L)
    if E['gente'][pid]['lugar'] != o: sys.exit(f"é {__import__('estado').em(E, o)} que se diz isto. Nada mudou.")
    S = _segredo(); a, b = L['a'], L['b']; L['cam'] = 0; _grava_lance(F, L); q = _decide(E, L)
    for v in S['CAMADA_EF'][L['k']]:
        if v[0] == 'mot': F.acende(a, b, v[1])
        elif v[0] == 'apaga': F.apaga(a, b, v[1], pid)
        elif v[0] == 'morre': F.lances(); F.L = [x for x in F.L if x['n'] != L['n']]
        elif v[0] == 'livra': L['livre'] = 1
        elif v[0] == 'dura': L['dura'] = v[1]
        elif v[0] == 'raiva' and q: F.ef += gente.lembra(E, q, pid, 'contou no mercado o que era meu', -2)
        elif v[0] == 'alivia':
            for k in (procurados(E, a) + procurados(E, b))[:1]: F.ef += _alivia(E, k, (a, b)) + gente.lembra(E, k, pid, 'tirou o meu nome de uma lista', 5)
        elif v[0] == 'avisa':
            for x in F.lances(): x['luz'] = 1
        elif v[0] == 'deve' and _vivo(E, L.get('alvo')): F.ef += gente.lembra(E, L['alvo'], pid, 'avisou-me a tempo', 4)
        elif v[0] == 'leal': L['leal'] = 1
        elif v[0] == 'falso':
            p = F.par(a, b); m = next((x for x in p.get('falso') or [] if x in p['mot']), None) or min(p['mot'], key=lambda x: (-p['mot'][x], x), default=None)
            if m: F.apaga(a, b, m, pid)
        elif v[0] == 'paz': L['paz'] = v[1]
        elif v[0] == 'h': F.h(a, b, v[1])
    if any(x['n'] == L['n'] for x in F.lances()): _grava_lance(F, L)
    F.aplica(f"{_nome(E, pid)} diz em voz alta o que viu", onde=o); return f"Ele diz em voz alta: {S['CAMADA'][L['k']][0]}. Por um momento ninguém fala."


# ---------- a guerra, na mão dele ----------
def _lado(E, pid, t):
    """(guerra, lado, quem recebe) do lado que ele escreveu: um reino, `belogar`, o nome de uma casa; ou `N` da lista"""
    t = str(t or '').lower(); L = guerras(E)
    if not L: sys.exit('não há guerra que ele possa armar. Nada mudou.')
    r = R.rid(t); perto = sorted(L, key=lambda W: (not (W['f'] and W['f']['onde'] == E['gente'][pid]['lugar']), W['fr']))
    for W in perto:
        for l, q in (('def', W['b']), ('atq', W['a'])):
            nm = (_casa_nome(E, q) if not W['par'] else '').lower()
            if W['par'] and r == q or not W['par'] and t and (t == q or t.replace('os ', '') in nm or t in ('coroa', 'belogar') and l == 'def' and not any(x['par'] and HOJE in x['par'] for x in L)): return W, l, _campeao(E, W, l)
    sys.exit(f'não há lado "{t}" numa guerra que corra (`reinos.py guerra`). Nada mudou.')


def _arma(E, pid, a):
    """arma ITEM para=LADO [paga=...]: a conta, com o que o lado paga hoje e o que cada paga daria · com `vai`, entrega"""
    import estado
    kv = dict(x.split('=', 1) for x in a if '=' in x); its = [x for x in a if '=' not in x and x != 'vai']
    if not its or 'para' not in kv: sys.exit('use: `reinos.py arma ITEM [ITEM...] para=LADO [paga=prata|graca|perdao|voto|materia]` (a conta), e com `vai` no fim, a entrega. Nada mudou.')
    estado.presente(E, pid, 'entregar arma'); W, l, q = _lado(E, pid, kv['para']); como = kv.get('paga', 'prata')
    if como not in ('prata', 'graca', 'perdao', 'voto', 'materia'): sys.exit('paga=prata, graca, perdao, voto ou materia. Nada mudou.')
    if not q: sys.exit('esse lado não tem aqui quem receba. Nada mudou.')
    _aqui(E, pid, q, 'a entrega')
    for i in its: _peca_dele(E, pid, i, q, tipos=T.MAO)
    its = list(dict.fromkeys(its))
    if any(E['itens']['itens'][i]['cat'] >= T.MITICA for i in its): sys.exit('a Mítica não se soma a uma conta: `reinos.py guerra acaba ITEM`. Nada mudou.')
    if 'vai' not in a: return _arma_conta(E, pid, its, W, l, q)
    if len(its) > 1 and como not in ('prata', 'graca'): sys.exit(f'paga={como} se acerta uma peça por vez. Nada mudou.')
    return '\n'.join(entrega_arma(E, pid, i, W['fr'], l, como) for i in its)


def _caixa_do_lado(E, W, lado, q): r = _reino_do_lado(W, lado); return r if r in R.IDS else E['gente'][q]['lugar'] if W['par'] or lado == 'def' else q
def _arma_conta(E, pid, its, W, l, q):
    """antes de entregar: quanto vale, quanto o caixa do lado paga hoje, o que cada paga daria no lugar do que falta, e quantos pontos a peça soma"""
    import mercado, tabelas_lacos as TL
    F = Folha(E); r = _reino_do_lado(W, l); cx = _caixa_do_lado(E, W, l, q); I = E['itens']['itens']; tem = F.tem(cx); v = n = 0
    for i in its: x = int(mercado.valor(I[i]) * TL.GUERRA_PAGA); y = int(min(x, tem * T.PAGA_METADE)); v += x; n += y; tem -= y
    falta = v - n; ja = [(it['cat'], d) for it, d in _conta(E, W['fr'], l).values()]; p0 = em_pontos(soma_armas(ja)); s0 = soma_armas(ja); s1 = soma_armas(ja + [(I[i]['cat'], _dia(E)) for i in its]); p1 = em_pontos(s1); prox = next((lim for lim, _ in sorted(T.DEGRAU) if lim > s1), None)
    L = [f"A CONTA, com {_nome(E, q)}, por {', '.join(I[i]['nome'] for i in its)}: para a guerra, {v} de prata. O caixa deste lado paga hoje {n}" + (f' (nunca mais do que metade do que tem). Faltam {falta}.' if falta else ', e não falta nada.')]
    if falta:
        L.append('No lugar do que falta:' if len(its) == 1 else 'No lugar do que falta (uma peça por vez):')
        for c in ('perdao', 'voto', 'materia'): x = _em_vez(E, W, r, l, pid, q, c, falta); L.append(f"- `paga={c}`: " + (x[1] if x[0] is not None else f'não há ({x[1]})'))
        L.append('- `paga=prata`: só a prata de hoje; o resto se perde')
    L.append(f'- `paga=graca`: nada, e é o que {_nome(E, q)} mais lembra')
    L.append(f"As armas deste lado: a soma vai de {s0} a {s1}, e os pontos de {p0} a {p1}, de {T.TETO}" + (f' (o próximo ponto, com {prox})' if prox else '') + '. Tomada em batalha, a peça passa a valer para o outro. Para entregar: o mesmo comando com `vai`.')
    return '\n'.join(L)


def entrega_arma(E, pid, iid, fr, lado, como='prata'):
    """a peça entra na conta da guerra: a paga é 60% do valor, do caixa do lado, até metade dele; o que falta vem do jeito que ele escolheu. (Quem não é o jogador também pode chamar)"""
    import mercado, gente, tabelas_lacos as TL, estado
    W = _guerra(E, fr) or sys.exit('essa guerra já acabou. Nada mudou.'); q = _campeao(E, W, lado); it = _peca_dele(E, pid, iid, q, tipos=T.MAO)
    if it['cat'] >= T.MITICA: sys.exit('a Mítica não se soma a uma conta: `reinos.py guerra acaba ITEM`. Nada mudou.')
    F = Folha(E); F.quem = [pid, q]; v = int(mercado.valor(it) * TL.GUERRA_PAGA); r = _reino_do_lado(W, lado); cx = _caixa_do_lado(E, W, lado, q)
    A = _armas(E, F, fr); A[lado][iid] = [it['cat'], _dia(E)]; peso = 1; L = []
    F.ef += _passa_peca(E, pid, iid, q, 'para a guerra')
    if como == 'graca': peso = T.GRACA; L.append('de graça')
    else:
        n = F.move(cx, pid, min(v, F.tem(cx) * T.PAGA_METADE)) if como == 'prata' or v else 0; falta = v - n; L.append(f'{n} de prata')
        if como != 'prata':
            ef, t = _em_vez(E, W, r, lado, pid, q, como, falta)
            if ef is None: sys.exit(f'paga={como}: {t}. Nada mudou.')
            F.ef += ef; L.append('e ' + t)
        elif falta > 0: L.append(f'faltaram {falta}: o caixa deste lado não chegava')
    F.ef += gente.lembra(E, q, pid, f"armou a nossa mão com {it['nome']}", peso); enc = _oc(E, 'reinos/encomenda') or {}
    if enc.get('fr') == fr and enc.get('lado') == lado and (it['cat'] == 0 if not enc['cat'] else it['cat'] >= enc['cat']):
        enc = dict(enc, tem=enc.get('tem', 0) + 1); feito = enc['tem'] >= enc['n']; F.poe('reinos/encomenda', None if feito else enc); L.append('a encomenda está cumprida' if feito else f"{enc['tem']} de {enc['n']} da encomenda")
        if feito: F.ef += gente.lembra(E, q, pid, 'entregou as armas no prazo', 2)
    velha = dict((_oc(E, 'reinos/armas') or {}).get(fr) or {}); F.poe(f'reinos/armas.{fr}', dict(velha, **A)); antes = pontos(E, fr)
    F.aplica(f"{_nome(E, pid)} arma {_nome(E, q)} com {it['nome']}", onde=E['gente'][q]['lugar']); dp = pontos(E, fr); i = 0 if lado == 'def' else 1
    return f"{_nome(E, q)} recebe {it['nome']}: {'; '.join(L)}. As armas deste lado valem {dp[i]} de {T.TETO}" + (f' (eram {antes[i]})' if antes[i] != dp[i] else '') + '. Tomada em batalha, ela passa a valer para o outro.'
def _em_vez(E, W, r, lado, pid, q, como, falta):
    """(efeitos, a frase) do que se dá no lugar da prata que falta; (None, por quê), se ali não há o que dar"""
    import estado, mercado
    if falta <= 0: return None, 'o caixa deste lado paga tudo em prata, e não falta nada'
    if como == 'perdao':
        x = r and ((E['gente'][pid].get('marca') or {}).get('procurado') or {}).get(r)
        return (_alivia(E, pid, (r,)), f"o perdão {T.DO[r]}: {R.pena_desce(x.get('g', 1))}") if x else (None, 'este lado não o procura: não há o que perdoar')
    if como == 'voto':
        c = E['gente'][q].get('casa')
        if not c or c not in casas(E): return None, 'quem recebe não fala por casa nenhuma no conselho'
        if (_oc(E, 'reinos/promessa') or {}).get(c): return None, 'essa casa já lhe deve a palavra no próximo conselho'
        return [['mundo', 'oculto', f'reinos/promessa.{c}', 'poe', 1]], f'a palavra dos {_casa_nome(E, c)[3:]} no próximo conselho'
    o = E['gente'][q]['lugar']; bem = 'metal:0'
    if r in R.IDS: bem, _ = _bem_proprio(E, r, estado.sorte(E, 'reinos|paga'))
    n = max(0, int(min(falta / max(1, mercado._base(bem)), (E['lugares'][o]['estoque'].get(bem) or 0) if r not in R.IDS else 5))) if bem else 0
    return (([['estoque', o, bem, 'soma', -n]] if r not in R.IDS else []) + [['pessoa', pid, f'carga.{bem}', 'soma', n]], f'{n} de {estado.nome_bem(bem)}') if n else (None, 'não há matéria que chegue para isso')


def _guerra_cmd(E, pid, a):
    """guerra · guerra cobre N · guerra duelo [PID] [vai] · guerra acaba ITEM · guerra abre LEI LEI LEI"""
    import estado
    if not a: return guerra_tela(E, pid)
    estado.presente(E, pid, 'mexer na guerra'); v = a[0]; aqui = E['gente'][pid]['lugar']; W = next((copy.deepcopy(x) for x in guerras(E) if x['f'] and x['f']['onde'] == aqui), None)
    if v == 'conta': return _conta_bancada(E, pid)
    if v == 'cobre':
        W = next((x for x in guerras(E) if x['par'] and x['a'] == 'r_mares' and x['fid']), None) or sys.exit('não há contrato de guerra que se cubra. Nada mudou.'); n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 0
        if aqui not in (W['f']['onde'], _beira(E, 'r_mares')): sys.exit(f"isto se paga {estado.em(E, W['f']['onde'])}. Nada mudou.")
        if n < T.MARES['cobre'] or E['gente'][pid]['moedas'] < n: sys.exit(f"o contrato deles é de {T.MARES['cobre']}: cobrir é pôr isso na mesa, em prata. Nada mudou.")
        if not _mare_grande(E) and _dia(E) % 28 > 3: sys.exit(f"só na maré grande eles mudam de contrato: volte no Dia {_dia(E) + 28 - _dia(E) % 28}. Nada mudou.")
        F = Folha(E); F.quem = [pid]; F.move(pid, 'r_mares', n); F.acaba(*W['par'].split('|'), f'{_nome(E, pid)} cobriu o contrato'); F.aplica(f'{_nome(E, pid)} paga {n} aos portos', onde=aqui); return f'Contam a prata duas vezes, molham a mão no sal e apertam a dele. A guerra das Marés acabou. Custou {n}.'
    if not W: sys.exit('não há guerra neste lugar. Nada mudou.')
    if v == 'duelo': return _duelo(E, pid, W, a[1:])
    if v == 'acaba':
        iid = a[1] if len(a) > 1 else sys.exit('diga a peça. Nada mudou.'); it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}". Nada mudou.')
        if it['cat'] < T.MITICA or it.get('dono') != pid: sys.exit('só uma Mítica, na mão dele, acaba uma guerra sozinha. Nada mudou.')
        if _oc(E, f'mitica_guerra/{iid}'): sys.exit(f"{it['nome']} já fez isso uma vez. Nada mudou.")
        F = Folha(E); F.quem = [pid]; F.poe(f'mitica_guerra/{iid}', _dia(E)); F.ef.append(['mundo', 'oculto', 'despertar', 'soma', _segredo()['DESPERTA']['mitica_guerra']]); F.ef.append(['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: acabou uma guerra {estado.em(E, aqui)}"]); pq = f"{_nome(E, pid)} levantou {it['nome']}, e ninguém mais levantou nada"
        F.ef += [] if W['par'] else _fecha_frente(E, W['fid'], pq, F.ef); W['par'] and F.acaba(*W['par'].split('|'), pq); F.aplica(pq, onde=aqui); return f'{pq}. A guerra acabou. O preço, a peça cobra depois.'
    if v == 'abre': return _abre_portao(E, pid, W, a[1:])
    sys.exit(f'não entendi "{v}": cobre N, duelo, acaba ITEM, abre LEI LEI LEI, conta. Nada mudou.')


def guerra_tela(E, pid):
    import estado
    L = []; eu = E['gente'][pid]['lugar']
    for W in guerras(E):
        if W['par'] and not all(R.ouvido(E, pid, r) for r in (W['a'], W['b'])): continue
        f = W['f']; P = pontos(E, W['fr']); perto = f and eu == f['onde']
        if W['par'] and not f and HOJE in (W['a'], W['b']): L.append(f"GRUNDAR FECHOU A PORTA. O metal vai a uma vez e meia, e a serra chama os seus. {PARA_DIZ('r_grundar')}"); continue
        if not f: v = W['g'].get('ven') or {}; L.append(f"{_cap(T.O[W['a']])} contra {T.O[W['b']]}, longe daqui: batalhas vencidas, {v.get(W['a'], 0)} a {v.get(W['b'], 0)} (três acabam)."); continue
        import frentes
        if not perto and W['fid'] not in frentes.conhecidas(E, pid): continue
        q = {l: _campeao(E, W, l) for l in ('def', 'atq')}; sei = _oc(E, f"frente/{W['fid']}/passo") is not None; k = f['passo']; L.append(f"{f['nome'].upper()}, {estado.em(E, f['onde'])}: " + (f['passos'][k - 1] if k else 'ainda ninguém atirou a primeira pedra') + '. ' + (f"É o passo {k} de 6; o próximo: {f['passos'][k] if k < 6 else '-'}." if sei else f"O quanto falta: ? (`frentes.py investigar {W['fid']}`)"))
        for l, r in (('def', W['b']), ('atq', W['a'])): L.append(f"  {'Defende' if l == 'def' else 'Ataca'} {T.O[r] if W['par'] else _casa_nome(E, r)}" + (f", com {_nome(E, q[l])} ({estado.em(E, E['gente'][q[l]]['lugar'])})" if q[l] else '') + f": armas {P[l == 'atq'] if perto else '?'} de {T.TETO}")
        if W['par']: L.append('  ' + (PARA_DIZ(W['a']) if perto or R.sabe(E, pid, W['a']) and sei else 'O que a para: ? (indo ver)'))
        L.append(f"  `reinos.py arma ITEM para={'belogar' if W['par'] else 'coroa'}` · `guerra duelo` (o campeão de cada lado, uma vez; quem perde entrega a arma e recua {T.CAMPEAO['recua']}) · `guerra abre` (com três leis de Belogar) · apagar um dos motivos (`lance`, `pares`)" if W['par'] else '  `reinos.py arma ITEM para=coroa` ou `para=CASA` · `reinos.py coroa`: a regência')
    return '\n'.join(L) or 'Nenhuma guerra de que ele saiba.'
def PARA_DIZ(r): return f"O que {'as' if r == 'r_mares' else 'a' if r != 'r_grundar' else 'o'} para: {T.PARA[r]}."


def _conta_bancada(E, pid):
    """diante da Bancada, em Grundar: dizer por que a guerra começou"""
    W = next((x for x in guerras(E) if x['par'] and 'r_grundar' in x['par'].split('|') and HOJE in x['par'].split('|')), None) or sys.exit('não há guerra em que essa conta se faça. Nada mudou.')
    if E['lugares'][E['gente'][pid]['lugar']].get('reino') != 'r_grundar': sys.exit('isto se diz diante da Bancada, debaixo da serra. Nada mudou.')
    k = chave(HOJE, 'r_grundar'); m = [x for x in motivos(E, HOJE, 'r_grundar') if _mot_ouvido(E, pid, k, x)]
    if not m: sys.exit('perguntam por que começou, e ele ainda não sabe. Nada mudou.')
    F = Folha(E); F.quem = [pid]; F.acaba(HOJE, 'r_grundar', f"{_nome(E, pid)} contou diante da Bancada por que ela começou: {T.MOTIVOS[m[0]][0]}"); F.aplica('a Bancada ouviu', onde=E['gente'][pid]['lugar']); return 'Ouvem até o fim, e o mais velho bate duas vezes na mesa. A Porta abre.'


def _duelo(E, pid, W, R_):
    """o duelo dos campeões: quem ele armou contra o do outro lado (o dado do mundo, com a chance que o duelo.py calcula); ou ele mesmo, na luta de verdade"""
    import duelo, estado
    c = _campeao(E, W, 'atq'); g = W['g']
    if g.get('duelou'): sys.exit('os campeões já se mediram nesta guerra. Nada mudou.')
    if not c or E['gente'][c]['lugar'] != W['f']['onde'] or estado.fora(E, c): sys.exit('o campeão do outro lado não está à vista. Nada mudou.')
    q = _acha(E, pid, R_[0]) if R_ and R_[0] != 'vai' else _campeao(E, W, 'def')
    if q == pid: return f"Ele mesmo: `python3 ato.py duelo {c}`. Vencido o duelo, a frente recua {T.CAMPEAO['recua']}; perdido, anda."
    if not q or q == c or E['gente'][q]['lugar'] != W['f']['onde'] or estado.fora(E, q): sys.exit('quem ele quer pôr na liça não está aqui. Nada mudou.')
    if not any(it.get('dono') == q and it.get('uso') == 'arma' for it in E['itens']['itens'].values()): sys.exit(f"{_nome(E, q)} não tem arma na mão. Nada mudou.")
    ch = duelo.chance(E, q, c, inteiro=True)
    if 'vai' not in R_: return f"{_nome(E, q)} contra {_nome(E, c)}: vence em {duelo.diz_chance(ch)}. Quem perde entrega a arma, e o lado dele recua {T.CAMPEAO['recua']}. Uma vez por guerra: `reinos.py guerra duelo {q} vai`."
    v = estado.sorte(E, f"reinos|campeao|{W['fr']}").random() < ch; _fim_duelo(E, W, q, c, v); return f"{_nome(E, q if v else c)} vence. " + (f"A frente recua {T.CAMPEAO['recua']}." if v else 'A frente anda.')
def _fim_duelo(E, W, q, c, venceu):
    import frentes
    F = Folha(E); g = W['g']; g['duelou'] = _dia(E); f = W['f']; F.quem = [x for x in (q, c) if _vivo(E, x)]; perde, ganha = (c, q) if venceu else (q, c); n = f['passo'] + (-1 if venceu else 1) * T.CAMPEAO['recua']; n = max(0, min(5, n))
    it = next((x for x in E['itens']['itens'].values() if x.get('dono') == perde and x.get('uso') == 'arma'), None); A = _armas(E, F, W['fr'])
    if it and _vivo(E, ganha) and not E['gente'][perde].get('jogador'):
        F.ef += [['item', it['id'], 'uso', 'poe', None], ['item', it['id'], 'dono', 'poe', ganha], ['item', it['id'], 'historia', 'junta', f"Dia {_dia(E)}: {_nome(E, ganha)} a ganhou de {_nome(E, perde)} no duelo dos campeões"]]
        for l in A: A[l].pop(it['id'], None)
        if not E['gente'][ganha].get('jogador'): A['def' if venceu else 'atq'][it['id']] = [it['cat'], _dia(E)]
        F.poe(f"reinos/armas.{W['fr']}", dict((_oc(E, 'reinos/armas') or {}).get(W['fr']) or {}, **A))
    F.ef += [['mundo', 'frentes', W['fid'], 'passo', 'poe', n], ['mundo', 'frentes', W['fid'], 'ult', 'poe', _dia(E)]]; g['p'] = n; _g_ef(F, W)
    F.diz(f['onde'], f"duelo dos campeões {__import__('estado').em(E, f['onde'])}: {_nome(E, ganha)} venceu {_nome(E, perde)}, e o exército do vencido recuou", 3, longe='um homem só parou um exército', tags=('frente', W['fid'])); F.aplica('o duelo dos campeões', onde=f['onde'])


@G.em('luta.depois')
def _duelou(E, S):
    """o duelo do próprio jogador com o capitão de fora, no lugar da guerra"""
    if not R.vale(E): return None
    d = S.get('duelo') or {}; ids = d.get('ids') or []
    if len(ids) != 2 or not d.get('venceu') and not d.get('perdeu'): return []
    for W in guerras(E):
        if W['f'] and not W['g'].get('duelou') and ids[1] == _campeao(E, W, 'atq'):
            v = d.get('venceu') and next((x['id'] for x in S['L'] if x['nome'] == d['venceu']), None) == ids[0]; _fim_duelo(E, copy.deepcopy(W), ids[0], ids[1], bool(v)); return [f"O duelo dos campeões: a guerra {'recua' if v else 'anda'} {T.CAMPEAO['recua']} passos."]
    return []


def _abre_portao(E, pid, W, leis):
    """entregar o lugar com condições: três leis de Belogar continuam ali. Quem manda no lugar tem de aceitar"""
    import fala, estado
    if not W['par'] or W['f']['passo'] < 3: sys.exit('ninguém abre o portão tão cedo: só do terceiro passo em diante. Nada mudou.')
    q = _manda(E, W['f']['onde']) or sys.exit('não há quem responda pelo lugar. Nada mudou.'); vai = 'vai' in leis; leis = [x for x in leis if x != 'vai']; import tabelas_reinos_leis as TL; ok = [k for (r, k) in ((x if isinstance(x, tuple) else (None, x)) for x in _leis_de_ca(TL))]
    if len(set(leis)) != 3 or any(x not in ok for x in leis): sys.exit(f"diga três leis de Belogar que continuam ali: {', '.join(ok)}. Nada mudou.")
    _aqui(E, pid, q, 'essa conversa')
    if not vai: return fala.conta_pedido(E, pid, q, 'grande', 'firme') + f"\nSe {_nome(E, q)} aceitar, a bandeira muda hoje, sem saque, e as três leis ficam. Para falar: `reinos.py guerra abre {' '.join(leis)} vai`."
    r, tx = fala.pede(E, pid, q, 'grande', 'que o portão se abra, com três leis de pé', 'firme')
    if not r['ganhou']: return tx
    F = Folha(E); F.quem = [pid, q]; o = W['f']['onde']; F.acaba(*W['par'].split('|'), f"o portão se abriu com três leis de Belogar de pé", h=1); F.ef.append(['lugar', o, 'reino', 'poe', W['a']]); F.poe(f'reinos/condicoes.{o}', list(leis)); F.poe(f"reinos/tomado.{W['a']}", o); F.aplica(f"{E['lugares'][o]['nome']} abre o portão com condições", onde=o); return tx + f"\nO portão se abre. {E['lugares'][o]['nome']} é {T.DO[W['a']]}, e três leis de cá continuam ali."
def _leis_de_ca(TL):
    L = TL.LEI.get(HOJE) if isinstance(getattr(TL, 'LEI', None), dict) else None; return list(L) if isinstance(L, dict) else [k[1] if isinstance(k, tuple) else k for k in getattr(TL, 'LEI', {}) if not isinstance(k, tuple) or k[0] == HOJE]


def _encomenda(E, W):
    """o capitão pede armas pela caixa, uma vez por guerra: seis Comuns em 14 dias"""
    import caixa, estado
    eu = estado.eu(E); q = _campeao(E, W, 'def'); d = _dia(E)
    if not eu or not _vivo(E, eu) or not q or len(caixa.abertos(E)) >= 5 or (E['gente'][eu].get('maestria') or {}).get('forja', 0) < 1 or any(x.get('mudo') and x['ate'] >= d for x in W['g'].get('res') or []): return
    F = Folha(E); W = copy.deepcopy(W); W['g']['pediu'] = d; _g_ef(F, W); ef = F.sai(); enc = lambda k: [['mundo', 'oculto', 'reinos/encomenda', 'poe', dict(fr=W['fr'], lado='def', cat=T.PEDE[k][0], n=T.PEDE[k][1], ate=d + 7 + T.PEDE[k][2], de=q)]]
    caixa.nova(E, q, f"armas para a guerra {T.DO[W['a']]} (paga 60% do valor, do caixa daqui, até metade dele)", d + 7, dict(a=f"aceita: {T.PEDE['a'][1]} Comuns em {T.PEDE['a'][2]} dias", b=f"aceita: uma Rara, para a mão do capitão, em {T.PEDE['b'][2]} dias", c='não pode'), dict(a=enc('a'), b=enc('b'), c=[]), 'c', motivo='contaram as lanças, e faltam', mais=ef)


def _resgata(E, pid, a):
    """o papel do selo que perdeu a coroa: uma peça Rara, ou 100 de prata. Ou, com o nome de um povoado, a compra da vila que mudou de bandeira"""
    import estado
    estado.presente(E, pid, 'resgatar um papel'); ma = E['gente'][pid].get('marca') or {}; c = _oc(E, 'reinos/coroa') or {}; vila = next((x for x in (_oc(E, 'reinos/tomado') or {}).values() if a and x in E['lugares'] and a[0].lower() in (x, E['lugares'][x]['nome'].lower())), None)
    if vila:
        r = E['lugares'][vila]['reino']; preco = 5 * int(E['lugares'][vila].get('pop') or 0)
        if humor(E, HOJE, r) < 0: sys.exit(f"com o humor que há entre Belogar e {T.O[r]}, não vendem. Nada mudou.")
        if E['gente'][pid]['moedas'] < preco: sys.exit(f"{E['lugares'][vila]['nome']} custa {preco} de prata. Nada mudou.")
        F = Folha(E); F.quem = [pid]; F.move(pid, r, preco); F.ef.append(['lugar', vila, 'reino', 'poe', HOJE]); F.poe(f'reinos/tomado.{r}', None); F.poe(f'reinos/condicoes.{vila}', None); F.diz(vila, f"a bandeira voltou: {_nome(E, pid)} comprou {E['lugares'][vila]['nome']} de volta", 3, longe='um ferreiro comprou uma vila'); F.aplica('a vila volta', onde=vila); return f'Por {preco} de prata, a bandeira volta.'
    papeis = [k for k, x in (('cidadania', (ma.get('cidadania') or {}).get(HOJE)), ('senhorio', ma.get('senhorio'))) if x and x.get('selo') and x['selo'] == c.get('perdeu')]
    if not papeis: sys.exit('nenhum papel dele leva o selo de quem perdeu a cadeira. Nada mudou.')
    q = _senhor(E, c['casa']); _aqui(E, pid, q, 'o resgate'); F = Folha(E); F.quem = [pid, q]
    if a: it = _peca_dele(E, pid, a[0], q, T.RESGATA['cat']); F.ef += _passa_peca(E, pid, a[0], q, 'pelo papel'); tx = it['nome']
    else:
        if F.move(pid, E['gente'][q]['lugar'], T.RESGATA['prata']) < T.RESGATA['prata']: sys.exit(f"custa {T.RESGATA['prata']} de prata, ou uma peça Rara (`resgata ITEM`). Nada mudou.")
        tx = f"{T.RESGATA['prata']} de prata"
    for k in papeis: F.ef.append(['pessoa', pid, 'marca.' + k, 'poe', dict(ma['senhorio'], selo=c['casa']) if k == 'senhorio' else dict(ma['cidadania'], **{HOJE: dict(ma['cidadania'][HOJE], selo=c['casa'])})])
    F.aplica(f"{_nome(E, pid)} resgata o papel", onde=E['gente'][pid]['lugar']); return f"Por {tx}, {_nome(E, q)} raspa o selo velho e põe o novo."


def _coroa_cmd(E, pid, a):
    """coroa · coroa fala PID [vai]: a regência, senhor a senhor"""
    import fala, estado
    st, cs = coroa(E); S = [k for k in (_senhor(E, c) for c in casas(E)) if k]; sim = [k for k in _oc(E, 'reinos/coroa_sim') or [] if _vivo(E, k)]; g = _oc(E, 'reinos/regencia') or {}
    if not a:
        L = [{'una': 'Um selo só: ', 'partida': 'DOIS SELOS: ', 'regencia': f"A REGÊNCIA (até o Dia {g.get('ate')}): manda {_nome(E, g.get('quem'))}; valem os selos de "}[st] + ' e '.join(_casa_nome(E, c) for c in cs) + '.']
        if st == 'partida': L += [f"- {_cap(_casa_nome(E, cs[0]))} sentam na cadeira; {_casa_nome(E, cs[1])} têm o papel da capital, ou a espada na porta dela. O que um sela, o outro pode desfazer.", f"- Há um terceiro jeito: {T.REGENCIA['senhores']} dos {len(S)} senhores aceitarem que por um ano não haja rei (`reinos.py coroa fala NOME`, um a um): " + ' · '.join(f"{_nome(E, k)}, {estado.em(E, E['gente'][k]['lugar'])}{': aceitou' if k in sim else ''}" for k in S) + '.']
        if (x := selo_ate(E, ((E['gente'][pid].get('marca') or {}).get('senhorio') or {}).get('selo') or (((E['gente'][pid].get('marca') or {}).get('cidadania') or {}).get(HOJE) or {}).get('selo'))): L.append(f"- O papel dele leva o selo que perdeu: vale até o Dia {x} (`reinos.py resgata`).")
        return '\n'.join(L)
    if a[0] != 'fala' or len(a) < 2: sys.exit('use: `reinos.py coroa` ou `reinos.py coroa fala NOME`. Nada mudou.')
    if st != 'partida': sys.exit('a coroa não está partida. Nada mudou.')
    q = _acha(E, pid, a[1])
    if q not in S: sys.exit(f'{_nome(E, q)} não fala por nenhuma das casas. Nada mudou.')
    if q in sim: sys.exit(f'{_nome(E, q)} já aceitou. Nada mudou.')
    _aqui(E, pid, q, 'essa conversa')
    if 'vai' not in a: return fala.conta_pedido(E, pid, q, 'grande', 'firme') + f"\nSe aceitar, são {len(sim) + 1} de {T.REGENCIA['senhores']}. Para falar: `reinos.py coroa fala {q} vai`."
    r, tx = fala.pede(E, pid, q, 'grande', 'que por um ano não haja rei, e mande o mais velho', 'firme')
    if not r['ganhou']: return tx
    sim.append(q)
    if len(sim) >= T.REGENCIA['senhores']: return tx + f"\nOs senhores assinam. Por um ano manda {_nome(E, regencia(E, sim, pid))}, e os dois selos valem."
    estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/coroa_sim', 'poe', sim]], onde=E['gente'][pid]['lugar'], quem=[pid, q], texto=f'{_nome(E, q)} aceita um ano sem rei'); return tx + f"\n{len(sim)} de {T.REGENCIA['senhores']}."


COMANDOS = {'pares': (pares_tela, 'pares'), 'lance': (_lance, 'lance [N [fala|da|conta|apaga|acende|olha|prova]]'), 'guerra': (_guerra_cmd, 'guerra [duelo|cobre N|abre|acaba ITEM|conta]'), 'arma': (_arma, 'arma ITEM para=LADO [paga=...] [vai]'), 'coroa': (_coroa_cmd, 'coroa [fala NOME]'), 'resgata': (_resgata, 'resgata [ITEM|VILA]')}


# ==================== OS PONTOS ====================
@G.em('peca.vendida')
def _vendida(E, pid, iid, lid):
    """em ponte ou lugar em guerra, 1 em 3 de o capitão levar da loja a arma que ele vendeu: a peça entra na conta"""
    if not R.vale(E): return None
    import estado
    it = E['itens']['itens'].get(iid) or {}
    if it.get('tipo') not in T.MAO or it.get('dono') or it.get('onde') != lid or it['cat'] >= T.MITICA: return []
    for W in guerras(E):
        l = 'def' if W['f'] and W['f']['onde'] == lid else 'atq' if W['par'] and W['a'] in R.IDS and lid == R.ponte(W['a']) else None; q = _campeao(E, W, l) if l else None
        if not q or E['gente'][q]['lugar'] != lid or estado.sorte(E, f'reinos|leva|{iid}').randrange(3): continue
        F = Folha(E); F.quem = [q]; A = _armas(E, F, W['fr']); A[l][iid] = [it['cat'], _dia(E)]; import mercado; F.move(q, lid, int(mercado.valor(it) * .6)); F.ef.append(['item', iid, 'dono', 'poe', q]); F.poe(f"reinos/armas.{W['fr']}", dict((_oc(E, 'reinos/armas') or {}).get(W['fr']) or {}, **A)); F.aplica(f"{_nome(E, q)} leva {it['nome']} da loja para a guerra", onde=lid)
        return [f"{_nome(E, q)} passou na loja e levou {it['nome']}: vai para a guerra."]
    return []


@G.em('morte')
def _morreu(E, pid):
    """o nobre morto apaga o lance e o casamento que eram dele; morto na fronteira por gente do outro lado, acende `sangue`"""
    if not R.vale(E): return None
    g = E['gente'].get(pid) or {}; F = Folha(E); m = [L for L in lances(E) if L.get('alvo') == pid]; fora = (g.get('marca') or {}).get('de_reino')
    if m: F.lances(); F.L = [L for L in F.L if L.get('alvo') != pid]; F.tx.append('o lance morre com ele')
    if fora in R.IDS and g.get('papel') == 'capitão' and R.falado(E, fora): F.acende(fora, HOJE, 'sangue')
    if F.L is not None or F.P: F.aplica('(segredo do Mestre) ' + ('; '.join(F.tx) or 'um capitão de fora morreu em Belogar'))
    return []


@G.em('peca.feito')
def _feito(E, iid, que, onde):
    """a peça feita aqui que matou nobre ou capitão de fora: `sangue`"""
    if not R.vale(E): return None
    it = E['itens']['itens'].get(iid) or {}; q = E['gente'].get(it.get('dono')) or {}; r = (q.get('marca') or {}).get('de_reino')
    if r in R.IDS and 'matou' in str(que) and any(p in str(que) for p in ('capitão', 'senhor', 'nobre')):
        ef = acende(E, r, HOJE, 'sangue')
        if ef: import estado; estado.aplica(E, 'reino', ef, onde=onde if onde in E['lugares'] else None, texto='(segredo do Mestre) sangue de nobre')


# ==================== A MESA, O MESTRE, A ENTRADA ====================
def _meus(E):
    import estado
    eu = estado.eu(E); return (eu, [L for L in sorted(lances(E), key=lambda L: L['cai']) if conhece(E, eu, L)]) if eu and _vivo(E, eu) else (None, [])
def mesa(E):
    eu, L = _meus(E)
    if not eu: return []
    out = [f"Fora: {_titulo(E, eu, L[0])}, {_quando(E, L[0])}" + (f" (+{len(L) - 1})" if len(L) > 1 else '') + ' · `reinos.py lance`'] if L else []; enc = _oc(E, 'reinos/encomenda')
    if enc and enc.get('ate', 0) >= _dia(E): out.append(f"Armas para a guerra: {enc.get('tem', 0)} de {enc['n']}, até o Dia {enc['ate']}")
    return out
def retomar(E): eu, L = _meus(E); return [f"Terras de fora: {_titulo(E, eu, x)} acontece {_quando(E, x, 'no ')}, se ninguém mexer" for x in L]
def voce(E): return []
def so_mestre(E):
    out = []; P = pares(E)
    if lances(E): out.append('os lances: ' + ' · '.join(f"{L['n']} {L['k']} {L['a'][2:]}→{L['b'][2:]} Dia {L['cai']} peso {L['peso']}" + (' [NÃO É O QUE PARECE]' if L.get('cam') else '') for L in lances(E)))
    q = [f"{k.replace('r_', '')} {p['h']}" + (f" ({'+'.join(p['mot'])})" if p.get('mot') else '') + (' GUERRA' if p.get('guerra') else '') for k, p in P.items() if p.get('mot') or p.get('guerra') or abs(p['h']) >= 3]
    if q: out.append('os pares quentes: ' + ' · '.join(q))
    f = [f"{k.replace('r_', '')}: {'+'.join(p['falso'])}" for k, p in P.items() if p.get('falso')]
    if f: out.append('motivo plantado: ' + ' · '.join(f))
    return out
@G.em('gente.ver')
def _quem_fugiu(E, pid):
    if not R.vale(E): return None
    x = ((E['gente'].get(pid) or {}).get('marca') or {}).get('fugiu'); return [f"fugiu {T.DO.get(E['gente'][pid]['marca'].get('de_reino'), 'de longe')}; quer {x['quer']}"] if x else []


def efeitos_entrada(E):
    """os dez pares como a história os deixou, nenhum lance em curso; a guerra das casas que já acabou não se conta de novo"""
    vistas = [k for k, f in (E['mundo'].get('frentes') or {}).items() if f.get('molde') == 'guerra' and f.get('fim')]
    ef = [['mundo', 'oculto', 'reinos/pares', 'poe', {k: dict(h=h, mot={m: _dia(E) for m in mot}, ult=_dia(E)) for k, (h, mot, _) in T.PARES.items()}], ['mundo', 'oculto', 'reinos/lances', 'poe', []]] + ([['mundo', 'oculto', 'reinos/coroas_vistas', 'poe', vistas]] if vistas else [])
    return [('reino', ef, '(segredo do Mestre) o humor entre os cinco reinos', None)]
