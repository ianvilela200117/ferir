#!/usr/bin/env python3
"""efeitos_var.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 2: OS EFEITOS NOVOS DAS PEÇAS NA LUTA, E AS ORDENS `chamar` E `apagar`.
Os números e os textos: tabelas_efeitos_var.py. O desenho: projeto/etapa_variedade/areas/02_efeitos.md, seção 2. Quem importa é reacoes.py (o módulo principal), que reexporta o que as outras áreas chamam.

A MARCA: S['fxv'] só nasce se alguém na luta traz um efeito novo ou um par que conversa (combina_var). Sem ela, todo gancho daqui sai na primeira linha, sem dado e sem escrever nada: a luta é a de sempre.
OS CAMPOS (tudo JSON, sempre com .get)
  f['fxv'] = dict(g: o dano do último golpe que feriu; n: {efeito: usos nesta luta}; modo: {efeito: escolha do dono}; e o estado de cada efeito)
     guarda = [modo, [[alvo, dano]...]] · arpeu = [alvo, até (turnos_n dele), g] · puxou = a rodada em que a corrente puxou · passou_r · costas · prende = quem ficou com a arma presa · aceso · carga (trovão) · caiu (na vida da peça) · conta = {ate, por}
     sombra = o turno dele em que ela some · sem_sombra · pensa = o próximo feitiço fica · acorda = as doses acordam no turno dele · comeu = {hab, de}
  e['doses_var'] = {dono: [quanto cada uma tira]} · e['fxv_lido'] = {coisa: quantas vezes ele já a usara; None: já a gastou} · e['fxv_lido_por'] = o lado que leu · e['fxv_fogo_r'] · e['fxv_voa'] · e['fxv_lanc'] = {feitiço: vezes}
  S['fxv'] = dict(n: quantos lutadores já foram olhados; chao: [[casa, a última rodada, dono]...]; atraso: {nome: quanto}; riscado: {feitiço: quem}; vivo: o feitiço que pensa; barulho; vistos: {efeito: 1})
"""
import sys

import ganchos as G
import tabelas as T
import tabelas_efeitos_var as V
import estados_var as EV

NOVOS = V.NOVOS
O = 50


def _L(): import luta; return luta
def _M(): import magia; return magia
def _U(): import unica_luta; return unica_luta


def n_(k): return NOVOS[k]['n']
def nome(k): return NOVOS[k]['nome']


# ---------- quem tem o quê ----------
def fontes(S, f, k):
    """(a chave da peça em S['itens'] ou None, a categoria) da peça que dá o efeito k a f agora, ou None: a arma na mão, ou a peça vestida que vale"""
    if not f.get('fxv'): return None
    L = _L(); w = L.arma_de(S, f)
    if k in (w.get('efeitos') or ()) and (w.get('item') is None or L.inteiro(S, w['item'])): return w.get('item'), w.get('cat') or 0
    s = L._fonte(S, f, k)
    return (s['item'], (S['itens'].get(s['item']) or {}).get('cat', 0)) if s else None


def tem(S, f, k): return bool(f.get('fxv')) and fontes(S, f, k) is not None
def fx(f): return f.setdefault('fxv', {})
def usos(f, k): return ((f.get('fxv') or {}).get('n') or {}).get(k, 0)
def usou(S, f, k): n = fx(f).setdefault('n', {}); n[k] = n.get(k, 0) + 1; viu(S, k); _L()._conta(S, 'fxv_' + k)
def viu(S, k): S['fxv'].setdefault('vistos', {})[k] = 1
def g_de(f, alvo): return (f.get('fxv') or {}).get('g') or max(1, int(alvo['pvmax'] * V.SEM_GOLPE))
def _novos_de(f):
    for w in (f.get('arma'), f.get('arma2')):
        yield from (k for k in ((w or {}).get('efeitos') or ()) if k in NOVOS)
    for s in f.get('fontes') or (): yield from (k for k in s['efeitos'] if k in NOVOS)


def marca(S):
    """põe a marca em quem traz efeito novo; a luta em que ninguém traz fica sem S['fxv']"""
    ha = False
    for f in S['L']:
        if any(True for _ in _novos_de(f)): fx(f).setdefault('g', 0); ha = True
    if ha or S.get('fxv') is not None: S.setdefault('fxv', {})['n'] = len(S['L'])
    return ha


def entrou(S, f):
    """alguém chegou no meio da luta (o motor chama): se traz efeito novo, vale desde já, mesmo que ninguém tivesse nenhum. O morto que se ergue não traz a conta, a sombra nem a carga de quando vivia"""
    if _L().tem(f, 'sem vida'): [f.pop(k, None) for k in ('fxv', 'doses_var', 'comb', 'comb_pode', 'comb_sinal', 'rx', 'rx_guarda', 'rx_maos', 'rx_fim', 'rx_racha')]
    if any(True for _ in _novos_de(f)): marca(S)


def resiste(S, f, e, cat, mais=0):
    """a peça contra a Firmeza: 2d20 + 2 + 4 × categoria (a conta das maldições). True: ele resistiu"""
    L = _L(); j = L.D.d(20) + L.D.d(20) + 2 + 4 * cat + mais; fz = _M().firmeza(S, e); L.diz(S, f"    a peça de {f['nome']}: {j} contra a Firmeza {L._n(fz)} de {e['nome']}, {'não pega' if j < fz else 'pega'}")
    return j < fz


def solta(S, f, e, d, txt, queima=False):
    """a soltura: tira PV sem ser golpe, nunca mais que 3/4 do PV máximo (1/3 no chefe e no bicho grande)"""
    return _U()._fere(S, f, e, min(int(d), max(1, int(e['pvmax'] * (V.SOLTA_CHEFE if _L()._chefe(e) else V.SOLTA_TETO)))), txt, queima)


def _de(f): return f"{f['nome']}"
def _agua(S, f): return any(x in S['tempo'] for x in ('chuva', 'água')) or EV.esta(S, f, 'encharcado')
def _escuro(S, f): L = _L(); return 'escuro' in S['tempo'] and not L._luz(S, f, L.arma_de(S, f))
def _grande(S, a, b): return a.get('ocupa', 1) > b.get('ocupa', 1)


# ---------- o que estados_var pergunta ----------
def doses_de(S, e): return sum(sum(v) for v in (e.get('doses_var') or {}).values())
def limpa_doses(S, e): return e.pop('doses_var', None)
def sombra_de(S, e): return bool((e.get('fxv') or {}).get('sombra'))
def tem_fogo(S, f): return bool((f.get('fxv') or {}).get('aceso'))


def apaga_sombra(S, e):
    x = e.get('fxv') or {}
    if not x.pop('sombra', None): return False
    x['sem_sombra'] = True; _L().diz(S, EV._g(e, f"    a sombra de {e['nome']} se desfaz antes da hora: ele° fica sem sombra até o amanhecer")); _L()._conta(S, 'fxv_sombra_desfeita'); return True


# ---------- a luta abre; a rodada ----------
@G.em('luta.abre', O)
def _abre(S):
    if not marca(S): return
    for f in S['L']:
        if S.get('surpresa') and S['surpresa'] != f['lado'] and f['estado'] == 'pe' and tem(S, f, 'le_na_ferida'):
            S['surpresa'] = None; _L().diz(S, f"  a lâmina de {f['nome']} clareia: não há emboscada"); viu(S, 'le_na_ferida'); break


@G.em('luta.rodada', O)
def _rodada(S):
    if S.get('fxv') is None: return                          # (quem chega no meio com um efeito novo acorda isto na hora: `entrou`)
    if S['fxv'].get('n') != len(S['L']): marca(S)
    for n, q in (S['fxv'].get('atraso') or {}).items():
        f = _L().por_nome(S, n)
        if f: f['ini_mod'] -= q
    S['fxv']['devolve_ini'] = S['fxv'].pop('atraso', {})
    _pensa_sai(S)


# ---------- o turno do dono ----------
@G.em('luta.turno', O)
def _turno(S, f):
    if S.get('fxv') is None: return
    L = _L(); _desamarra(S); _le_cobra(S, f)
    if f.get('fxv_voa') and not EV.esta(S, f, 'ancorado'): _voa_volta(f)
    x = f.get('fxv')
    if not x: return
    if (c := x.get('comeu')) and (f.get('hab_feitas') or []).count(c['hab']) >= n_('come_o_nome')['usos']: (f.get('hab') or {}).pop(c['hab'], None)      # o que a peça comeu tem uso contado
    if x.get('arpeu'): _puxa(S, f, x)
    if x.get('aceso'):
        for k in ('preso', 'enraizado'):
            q = (f.get('rx') or {}).get(k)
            if q and q[1].partition(':')[2] in ('teia', 'raiz', ''): EV.tira(S, f, k); L.diz(S, f"    o que prendia {f['nome']} pega fogo")
        if _agua(S, f): apaga(S, f, 'a água apaga')
    r = not f.get('controla')
    if r: _robo_livre(S, f, x)
    if x.pop('acorda', None): _acorda(S, f)
    if f['estado'] == 'pe' and x.get('sombra'): _sombra_bate(S, f, x)


def _robo_livre(S, f, x):
    """o que quem o jogador não comanda chama sem gastar ação"""
    L = _L(); perto = [e for e in L.inimigos(S, f) if L.dist(e, f) <= max(1, L.arma_de(S, f)['alcance'])]
    if tem(S, f, 'golpe_guardado') and not usos(f, 'golpe_guardado'):
        g = x.get('guarda')
        if not g and perto and f['pv'] > f['pvmax'] * 0.35: x['guarda'] = ['guarda', []]; viu(S, 'golpe_guardado'); L.diz(S, f"  a lâmina de {f['nome']} zune baixo: guarda o que acertar")
        elif g and g[0] == 'guarda' and g[1] and (len(g[1]) >= n_('golpe_guardado')['solta'] or f['pv'] < f['pvmax'] * 0.4): g[0] = 'solta'; L.diz(S, f"  {f['nome']} vai soltar o que a lâmina guardou")
    if tem(S, f, 'dose_que_espera') and not usos(f, 'dose_que_espera'):
        al = [(e, sum((e.get('doses_var') or {}).get(f['nome'], ()))) for e in L.inimigos(S, f)]; al = [(e, q) for e, q in al if q]
        if al and (any(q >= e['pv'] for e, q in al) or max(len(e['doses_var'][f['nome']]) for e, _ in al) >= n_('dose_que_espera')['ate'] or f['pv'] < f['pvmax'] * 0.35): x['acorda'] = True
    if tem(S, f, 'conta_aberta') and not usos(f, 'conta_aberta') and f['pv'] < f['pvmax'] * n_('conta_aberta')['robo']: _abre_conta(S, f)
    if tem(S, f, 'feitico_que_pensa') and not usos(f, 'feitico_que_pensa'): x['pensa'] = True
    if tem(S, f, 'tocha_viva') and not x.get('aceso') and not _agua(S, f) and f['pv'] > f['pvmax'] * 0.4 and any(L.dist(e, f) <= 3 for e in L.inimigos(S, f)) and not any(L.dist(o, f) <= n_('tocha_viva')['casas'] for o in L.de_pe(S, f['lado']) if o is not f and not o.get('fxv')): acende(S, f)
    if tem(S, f, 'risca_feitico') and not porque(S, f, 'risca_feitico') and (k := _robo_risca(S, f)): _risca(S, f, k)


def _robo_risca(S, f):
    """o que o mago velho risca: a cura, depois o de área e o de dano que os outros têm; nunca o melhor dele mesmo"""
    import tabelas_magia as TM
    peso = lambda k: ({'cura': 3, 'area': 2, 'dano': 2}.get(TM.FEITICOS[k]['tipo'], 1), _M().grau(k), k); ini = _L().inimigos(S, f)
    ks = [k for k in _riscaveis(S, f) if any(k in (e.get('feiticos') or ()) for e in ini) and peso(k)[0] >= 2 and (peso(k)[1] >= 2 or S['r'] >= 3) and not (k in (f.get('feiticos') or ()) and k == max(f['feiticos'], key=peso))]
    return max(ks, key=peso) if ks else None


# ---------- Lê na Ferida ----------
def _escondido(S, e):
    """o que e ainda esconde, na ordem do que usaria primeiro: [(chave, nome, quantas vezes já usou)]"""
    out = []; M = _M()
    if S.get('hab') and e.get('hab'):
        import habilidade as H
        ja = set(e.get('hab_usos') or {}) | set(e.get('hab_feitas') or ()) | set(e.get('hab_dia') or ())
        out += [('hab:' + k, H.nome(k), 0) for k in e['hab'] if k not in ja and (k in H.H.ARTES or (H.H.HABILIDADES.get(k) or {}).get('tipo') in ('ativa', 'acesa', 'declarada'))]
    ln = e.get('fxv_lanc') or {}
    out += [('fei:' + k, M.nome(k), 0) for k in e.get('feiticos') or () if not ln.get(k) and k not in (S.get('mostrou') or {}).get(e['nome'], ())]
    out += [('poc:' + k, 'um frasco: ' + k, (e.get('gastou') or {}).get(k, 0)) for k in e.get('carga') or () if not (e.get('gastou') or {}).get(k)]
    out += [('eli:' + x['id'], 'um elixir', 0) for x in e.get('elixires') or ()]
    vistos = (S.get('fxv') or {}).get('vistos') or {}
    out += [('fx:' + k, nome(k), usos(e, k)) for k in dict.fromkeys(_novos_de(e)) if k not in vistos and NOVOS[k]['cena'] != 'fora']
    return out


def _ja_usou(e, c):
    t, k = c.split(':', 1)
    if t == 'hab': return (e.get('hab_usos') or {}).get(k, 0) + (e.get('hab_feitas') or []).count(k) + (e.get('hab_dia') or []).count(k)
    if t == 'fei': return (e.get('fxv_lanc') or {}).get(k, 0)
    if t == 'poc': return (e.get('gastou') or {}).get(k, 0)
    if t == 'eli': return 0 if any(x['id'] == k for x in e.get('elixires') or ()) else 1
    return usos(e, k)


def _le(S, a, e):
    lido = e.get('fxv_lido') or {}; q = next((x for x in _escondido(S, e) if x[0] not in lido), None)
    if not q: return
    e.setdefault('fxv_lido', {})[q[0]] = _ja_usou(e, q[0]); e['fxv_lido_por'] = a['lado']; usou(S, a, 'le_na_ferida')
    if q[0].startswith('fx:'): viu(S, q[0][3:])
    _L().diz(S, EV._g(e, f"    a ferida de {e['nome']} conta o que ele° escondia: {q[1]}"))
    if a['lado'] == 'A' and a.get('controla'): _L()._para(S, e, f"{e['nome']} escondia: {q[1]}")


def _le_cobra(S, f):
    lido = f.get('fxv_lido')
    if not lido: return
    foi = [k for k, v in lido.items() if v is not None and _ja_usou(f, k) > v]
    for k in foi: lido[k] = None
    if foi and f['fol'] > 1 and not f['perde_turno']: f['atordoado'] = max(1, f['atordoado']); _L().diz(S, EV._g(f, f"  esperavam por isso: {f['nome']} fica aberto depois do que fez")); _L()._conta(S, 'fxv_lido_cobra')


@G.em('luta.vai_lancar', 90)
def _conta_lance(S, f, k, alvo):
    if S.get('fxv') is None: return None
    d = f.setdefault('fxv_lanc', {}); d[k] = d.get(k, 0) + 1; S['fxv'].setdefault('lancados', {})[k] = 1; return None


# ---------- Arpéu ----------
def _voa_volta(e):
    if e.pop('fxv_voa', None) and 'voa' not in (e.get('tracos') or ()): e['tracos'] = list(e.get('tracos') or ()) + ['voa']


def _puxa(S, f, x):
    L = _L(); a = x['arpeu']; e = L.por_nome(S, a[0])
    if e is None or e['estado'] != 'pe': x.pop('arpeu'); return
    q = (e.get('rx') or {}).get('ancorado')
    if not q or q[1] != f['nome'] + ':arpeu' or not EV.esta(S, e, 'ancorado'):
        x.pop('arpeu'); _voa_volta(e)
        if e['turnos_n'] < a[1]: L._filete(S, e, max(1, int(a[2] * n_('arpeu')['filete'])), 2, f"arpeu:{f['nome']}", soma=False); L.diz(S, f"    o gancho sai rasgando {e['nome']}")
        return
    if L.dist(f, e) < 2: return
    m, p = (f, e) if _grande(S, e, f) else (e, f)      # quem é maior puxa o outro
    if EV.firme(S, m) or L._nao_anda(S, m): return
    nx = m['x'] + (1 if p['x'] > m['x'] else -1); larg = S['lugar'].get('largura')
    if any(o['x'] == nx for o in L.inimigos(S, m)): return
    if larg and sum(o.get('ocupa', 1) for o in L.de_pe(S, m['lado']) if o['x'] == nx) + m.get('ocupa', 1) > larg: return
    de = m['x']; m['x'] = nx; L.diz(S, f"  a corrente puxa {m['nome']} uma casa para {p['nome']}"); L._conta(S, 'fxv_arpeu_puxa'); x['puxou'] = S['r']
    G.avisa('luta.pisou', S, m, de)


def _ancora(S, a, e, w):
    x = a['fxv']
    if x.get('arpeu') and (o := _L().por_nome(S, x['arpeu'][0])) and o['estado'] == 'pe' and EV.esta(S, o, 'ancorado'): return
    if e['estado'] != 'pe' or not EV.poe(S, e, 'ancorado', 3, a['nome'] + ':arpeu', casas=12 if w.get('distancia') else n_('arpeu')['casas']): return
    x['arpeu'] = [e['nome'], e['rx']['ancorado'][0], x.get('g') or 1]; usou(S, a, 'arpeu')
    if 'voa' in (e.get('tracos') or ()): e['tracos'] = [t for t in e['tracos'] if t != 'voa']; e['fxv_voa'] = True; _L().diz(S, f"    a corrente traz {e['nome']} ao chão")


# ---------- o golpe: o que corta a zero ----------
def _seco(S, t):
    if S.get('gv') is not None: S['gv']['seco'] = t


@G.em('luta.dano', 45)
def _dano_sombra(dano, S, a, e, w): return int(dano * n_('sombra_de_pe')['dano']) if w.get('sombra') else None


@G.em('luta.dano', 46)
def _dano_conta(dano, S, a, e, w):
    """com a conta aberta, o dono cobra de quem deve: em quem não escreveu nada nesta rodada nem na passada, o golpe dele vale menos (a rodada em que a abre não conta; aberta antes da luta, a primeira)"""
    c = (a.get('fxv') or {}).get('conta')
    if not c or a is e or S['r'] <= max(c['r'], c['deve'].get(e['nome'], -9) + 1) or w.get('sombra'): return None
    _L()._conta(S, 'fxv_conta_nao_deve'); return int(dano * n_('conta_aberta')['nao_deve'])


@G.em('luta.dano', 80)
def _dano(dano, S, a, e, w):
    if S.get('fxv') is None or dano <= 0: return None
    x = a.get('fxv'); g = x.get('guarda') if x else None
    if g and g[0] == 'guarda' and not w.get('sombra') and 'golpe_guardado' in (w.get('efeitos') or ()):
        g[1].append([e['nome'], int(dano)]); _seco(S, f"a lâmina guarda o golpe ({len(g[1])})"); usos_ = len(g[1]); _L()._conta(S, 'fxv_guardados')
        if usos_ >= n_('golpe_guardado')['ate']: g[0] = 'solta'
        return 0
    y = e.get('fxv')
    if not y: return None
    if (c := y.get('conta')) and S['r'] <= c['ate']:
        c['por'][a['nome']] = c['por'].get(a['nome'], 0) + int(dano); c['deve'][a['nome']] = S['r']; _seco(S, f"escrito no escudo: {int(dano)} de {a['nome']}"); _L()._conta(S, 'fxv_conta_escrito', int(dano)); return 0
    if not w.get('area') and _cai_por_voce(S, a, e, dano): return 0
    return None


@G.em('luta.feitico', 80)
def _feitico(dano, S, a, e, k, el):
    if S.get('fxv') is None or dano <= 0: return None
    if S.get('_vivo'): dano = int(dano * (1 + n_('feitico_que_pensa')['morde']))      # o que pensa escolhe onde morder
    y = e.get('fxv')
    if not y: return dano
    if el == 'raio' and y.get('carga') and isinstance(k, str) and k in T.FEITICOS:
        q = y.pop('carga'); dano = int(dano * (1 + V.RAIO_CARGA * q)); _L().diz(S, f"    o escudo carregado de {e['nome']} chama o raio para si")
    if (c := y.get('conta')) and S['r'] <= c['ate'] and not (isinstance(k, str) and (k.startswith(V.CONTA_TXT) or k == 'o fogo')):
        n = a['nome'] if a else '?'; c['por'][n] = c['por'].get(n, 0) + int(dano); c['deve'][n] = S['r']; _L().diz(S, f"    escrito no escudo de {e['nome']}: {int(dano)} de {n}"); _L()._conta(S, 'fxv_conta_escrito', int(dano)); return 0
    return dano


# ---------- Cai por Você ----------
def _cai_por_voce(S, a, e, dano):
    k = 'cai_por_voce'; n = n_(k); q = fontes(S, e, k)
    if q is None or usos(e, k) >= n['luta'] or (e['fxv'].get('caiu') or 0) >= n['vida']: return False
    m = (e['fxv'].get('modo') or {}).get(k, 'grande')
    if m == 'nunca' or not (dano >= e['pv'] or m == 'grande' and dano >= e['pvmax'] * n['grande']): return False
    usou(S, e, k); e['fxv']['caiu'] = (e['fxv'].get('caiu') or 0) + 1; it = S['itens'].get(q[0]); L = _L(); _seco(S, f"o escudo morre no lugar de {e['nome']}")
    L.diz(S, EV._g(e, f"  o golpe era para {e['nome']}: o escudo morre no lugar dele°") + (' pela última vez' if e['fxv']['caiu'] >= n['vida'] else ''))
    if it and it['dur'][1] > 1: it['dur'][0] = max(0, it['dur'][0] - max(1, int(it['dur'][1] * n['parte'] + 0.5)))
    if it and it['dur'][0] <= 0: L._para(S, e, f"o escudo de {e['nome']} se desfaz")
    if n['braco'] and e['fol'] > 1 and L._pode_perder(e): e['atordoado'] = max(e['atordoado'], n['braco'])      # o braço dormente
    return True


# ---------- Conta Aberta ----------
def _abre_conta(S, f):
    usou(S, f, 'conta_aberta'); L = _L(); falta = any(L.por_nome(S, n)['lado'] != f['lado'] for n in S['fila']); f['fxv']['conta'] = dict(ate=S['r'] + n_('conta_aberta')['rodadas'] - (1 if falta else 0), por={}, r=max(1, S['r']), deve={})      # se todos os inimigos já agiram, a primeira rodada é a que vem
    L.diz(S, f"  {f['nome']} abre a conta: nada o fere, tudo se escreve"); L._para(S, f, f"{f['nome']} abriu a conta no escudo")


def cobra(S, f):
    """o fim da conta: cai inteira o que escreveram os que ainda estão de pé contra ele; o de quem caiu, fugiu ou se rendeu está pago"""
    c = f['fxv'].pop('conta'); L = _L(); dv = [(L.por_nome(S, n), q) for n, q in c['por'].items()]; vivos = [(o, q) for o, q in dv if o is not None and o['estado'] == 'pe' and o['lado'] != f['lado'] and q > 0]
    pagos = [n for n, q in c['por'].items() if q > 0 and not any(o['nome'] == n for o, _ in vivos)]
    if pagos: L.diz(S, f"  no escudo de {f['nome']} está pago o que escreveu: {', '.join(pagos)}")
    q = int(sum(q for _, q in vivos) * n_('conta_aberta')['cobra'])
    if q <= 0: L.diz(S, f"  a conta de {f['nome']} fecha sem nada a pagar"); return 0
    era = f['fx_usos'].get('imortal'); f['fx_usos']['imortal'] = 1
    try: return _U()._fere(S, max(vivos, key=lambda x: x[1])[0], f, q, V.CONTA_TXT)
    finally:
        if era is None: f['fx_usos'].pop('imortal', None)
        else: f['fx_usos']['imortal'] = era


# ---------- o golpe que feriu ----------
@G.em('luta.golpeou', O)
def _golpeou(S, a, e, w, dano, parte):
    if S.get('fxv') is None: return
    x = a.get('fxv'); y = e.get('fxv'); L = _L()
    if x and x.get('costas'): x.pop('costas')
    if w.get('sombra'): return
    if dano <= 0: return
    if x:
        x['g'] = int(dano); ef = w.get('efeitos') or {}
        if 'le_na_ferida' in ef and e['estado'] == 'pe': _le(S, a, e)
        if 'arpeu' in ef: _ancora(S, a, e, w)
        if 'dose_que_espera' in ef and e['estado'] == 'pe' and not usos(a, 'dose_que_espera') and not _M().sem_vida(e):
            q = e.setdefault('doses_var', {}).setdefault(a['nome'], [])
            if len(q) < n_('dose_que_espera')['ate']: q.append(max(1, int(dano * n_('dose_que_espera')['dose']))); viu(S, 'dose_que_espera'); L._conta(S, 'fxv_doses'); L.diz(S, f"    uma dose dorme em {e['nome']} ({len(q)})")
        g = x.get('guarda')
        if g and g[0] == 'solta' and 'golpe_guardado' in ef: _solta_guardado(S, a, e, g)
        if (c := x.get('conta')) and c['por'].get(e['nome']): c['por'][e['nome']] = int(c['por'][e['nome']] * (1 - n_('conta_aberta')['risca'])); L.diz(S, f"    {a['nome']} risca do escudo o que {e['nome']} escreveu")
    if y and e['estado'] == 'pe' and a['estado'] == 'pe': _prende_o_aco(S, a, e, w, dano)


def _solta_guardado(S, a, e, g):
    a['fxv'].pop('guarda'); usou(S, a, 'golpe_guardado')
    q = sum(v * (n_('golpe_guardado')['vezes'] if n == e['nome'] else 1) for n, v in g[1])
    if q and e['estado'] == 'pe': solta(S, a, e, q, 'os golpes guardados caem juntos')


def _larga_guardado(S, f, porque):
    g = (f.get('fxv') or {}).pop('guarda', None)
    if not g: return
    usou(S, f, 'golpe_guardado'); q = sum(v for _, v in g[1]) // 2; L = _L()
    if not q: return
    L.diz(S, EV._g(f, f"  a lâmina carregada de {f['nome']} {porque}: metade do que ela guardava cai nele°")); L._conta(S, 'fxv_guarda_perdida')
    if f['estado'] == 'pe': solta(S, f, f, q, 'a lâmina se descarrega')
    elif f['estado'] == 'caido': f['morte'][1] = min(2, f['morte'][1] + 1)


# ---------- Prende o Aço ----------
def _prende_o_aco(S, a, e, w, dano):
    k = 'prende_o_aco'
    if usos(e, k) >= n_(k)['usos'] or w.get('distancia') or w.get('area') or w.get('corpo') or a.get('bicho') or a['sem_arma'] or w is a.get('punho') or w.get('item') is None or not tem(S, e, k): return
    m = (e['fxv'].get('modo') or {}).get(k, 'grande')
    if m == 'nunca' or m == 'grande' and dano < e['pvmax'] * n_(k)['desde']: return
    if (w.get('efeitos') or {}).get('brasa') or 'fogo' in EV._toques(a, w): _L().diz(S, f"    o fogo da arma de {a['nome']} não deixa a peça segurá-la"); _L()._conta(S, 'fxv_prende_fogo'); return
    usou(S, e, k); a['sem_arma'] = True; a['uni_larga'] = 1; e['fxv']['prende'] = a['nome']; _larga_guardado(S, a, 'fica presa'); _L().diz(S, f"    a arma de {a['nome']} fica presa na couraça de {e['nome']}: 1 ação para arrancá-la"); _L()._para(S, a, f"a arma de {a['nome']} ficou presa", so_controlado=True)


def _amarrado(S, f):
    """os dois ainda estão presos pela arma? Só responde: é pergunta da tela e do passo. Quem desfaz o nó é `_desamarra`"""
    n = (f.get('fxv') or {}).get('prende'); o = _L().por_nome(S, n) if n else None
    return bool(o and o['estado'] == 'pe' and o['sem_arma'] and _L().dist(o, f) <= 1)


def _desamarra(S):
    """a arma saiu, ou um deles se afastou ou caiu: o nó acaba, e não volta por si"""
    for f in S['L']:
        if (f.get('fxv') or {}).get('prende') and not _amarrado(S, f): f['fxv'].pop('prende')


@G.em('luta.barra', O)
def _barra(S, f, nx): return bool(f.get('fxv')) and _amarrado(S, f)


# ---------- quem errou: Passa por Baixo e o Guarda-Trovão ----------
@G.em('luta.errou', O)
def _errou(S, a, e, w):
    if S.get('fxv') is None: return
    if a.get('fxv'): a['fxv'].pop('costas', None)
    y = e.get('fxv')
    if y and y.get('conta'): y['conta']['deve'][a['nome']] = S['r']      # quem tentou também deve
    if not y or e['estado'] != 'pe' or a['estado'] != 'pe' or w.get('distancia') or w.get('area'): return
    if (S.get('gv') or {}).get('aparado') and tem(S, e, 'guarda_trovao'):
        c = min(n_('guarda_trovao')['ate'], y.get('carga', 0) + 1)
        if c != y.get('carga', 0): y['carga'] = c; viu(S, 'guarda_trovao'); _L().diz(S, f"    o escudo de {e['nome']} estala ({c})")
    if not w.get('sombra') and tem(S, e, 'passa_por_baixo'): _passa(S, a, e, y)


def _passa(S, a, e, y):
    k = 'passa_por_baixo'; L = _L()
    if y.get('passou_r') == S['r'] or L.dist(a, e) > 1 or (y.get('modo') or {}).get(k) == 'nunca': return
    if e['chao'] or L._nao_anda(S, e) or EV.nao_anda(S, e) or any(x in S['tempo'] for x in ('lama', 'água')) or a['x'] == e['x']: L._conta(S, 'fxv_passa_barrado'); return
    nx = a['x'] + (1 if a['x'] > e['x'] else -1); larg = S['lugar'].get('largura')
    if larg and (any(o['x'] == nx for o in L.inimigos(S, e)) or sum(o.get('ocupa', 1) for o in L.de_pe(S, e['lado']) if o['x'] == nx) + e.get('ocupa', 1) > larg) or G.algum('luta.barra', S, e, nx): L._conta(S, 'fxv_passa_barrado'); return
    if not e.get('controla') and not larg and any(o is not a and abs(o['x'] - nx) <= 1 for o in L.inimigos(S, e)) and not any(o.get('mana_max') for o in L.inimigos(S, e)): return      # o batedor não se mete no meio deles à toa
    y['passou_r'] = S['r']; usou(S, e, k); de = e['x']; e['x'] = nx; L.diz(S, f"    {e['nome']} passa por baixo de {a['nome']} e sai do outro lado")
    if e.get('guarda'): e['reac'] = 0
    y['costas'] = a['nome']
    G.avisa('luta.pisou', S, e, de)


@G.em('luta.fixo', O)
def _fixo(S, f, qual, w, alvo):
    if S.get('fxv') is None or qual != 'acerto' or alvo is None: return 0
    x = f.get('fxv'); n = n_('le_na_ferida'); q = 0
    if (l := alvo.get('fxv_lido')) and alvo.get('fxv_lido_por') == f['lado']: q = min(n['ate'], n['sabe'] * sum(1 for v in l.values() if v is not None))      # quem o lado dele já leu, e ainda não gastou
    if x and x.get('arpeu') and x['arpeu'][0] == alvo['nome'] and x.get('puxou') == S['r'] and EV.esta(S, alvo, 'ancorado'): q += n_('arpeu')['fisga']      # vem tropeçando na corrente
    q += n_('passa_por_baixo')['acerto'] if x and x.get('costas') == alvo['nome'] else 0
    return q + (n_('compasso')['junto'] if (S['fxv'].get('junto') or {}).get(f['nome']) == S['r'] else 0)


@G.em('luta.pilha', O + 5)
def _pilha_junto(S, a, e, w): return n_('compasso')['forca'] if S.get('fxv') and (S['fxv'].get('junto') or {}).get(a['nome']) == S['r'] else 0


# ---------- Tocha Viva ----------
def acende(S, f):
    if _agua(S, f): return EV._g(f, 'está molhado: não pega fogo')
    f['fxv']['aceso'] = True; usou(S, f, 'tocha_viva'); _L().diz(S, f"  {f['nome']} se acende"); return None


def apaga(S, f, porque=''):
    if not f['fxv'].pop('aceso', None): return
    _L().diz(S, f"  {porque + ' ' if porque else ''}{'o fogo de ' if porque else ''}{f['nome']}{'' if porque else ' se apaga'}"); _L()._conta(S, 'fxv_apagou')


def fogo_de(S, dono, e, vezes=1.0):
    """o que o fogo dele tira: a parte do PV máximo de quem queima, e nunca mais que um golpe médio do dono (o bicho enorme não arde aos pedaços)"""
    q = e['pvmax'] * n_('tocha_viva')['filete'] * vezes; return max(1, int(min(q, _U()._medio(S, dono, e) or q) if dono is not None else q))


def _queima(S, dono, e, porque):
    if e is dono or e['estado'] != 'pe' or e.get('fxv_fogo_r') == S['r']: return
    e['fxv_fogo_r'] = S['r']; n = n_('tocha_viva'); L = _L()
    if EV.toca(S, dono or e, e, 'fogo'): return
    if e['estado'] == 'pe' and not _agua(S, e): q = fogo_de(S, dono, e); L._filete(S, e, q, n['rodadas'], 'fogo', soma=False); L.diz(S, f"  {e['nome']} pega fogo {porque}"); L._conta(S, 'fxv_queimou'); solta(S, dono or e, e, q, 'o fogo', True)


def _aceso_em(S, x, casas=0):
    """quem acendeu a casa x: o dono aceso nela (ou ao lado), ou o chão que ele deixou"""
    L = _L()
    for o in L.de_pe(S):
        if (o.get('fxv') or {}).get('aceso') and abs(o['x'] - x) <= casas: return o
    for c, ate, n in S['fxv'].get('chao') or ():
        if c == x and ate >= S['r'] and 'água' not in S['tempo']: return L.por_nome(S, n)
    return None


@G.em('luta.pisou', O)
def _pisou(S, f, de):
    if S.get('fxv') is None: return None
    _desamarra(S)
    if (f.get('fxv') or {}).get('aceso'):
        c = S['fxv'].setdefault('chao', []); c[:] = [x for x in c if x[0] != de and x[1] >= S['r']] + [[de, S['r'] + 1, f['nome']]]
    o = _aceso_em(S, f['x'])
    if o is not None and o is not f: _queima(S, o, f, 'ao entrar no fogo')
    return None


@G.em('luta.agarra', O)
def _agarra(S, a, e): return bool((e.get('fxv') or {}).get('aceso'))


# ---------- Sombra de Pé ----------
def _sombra_bate(S, f, x, quantos=None):
    L = _L()
    if f['turnos_n'] > x['sombra']: x.pop('sombra'); L.diz(S, EV._g(f, f"  a sombra de {f['nome']} volta para os pés dele°")); return
    if _escuro(S, f): apaga_sombra(S, f); return
    w = L.arma_de(S, f); al = [e for e in L.inimigos(S, f) if L.dist(e, f) <= max(1, w['alcance'])]
    if not al or w['distancia'] and f['recarga']: return
    r = f['recarga']; n = n_('sombra_de_pe')
    for _ in range(n['golpes'] + (n['cercado'] if len(al) > 1 else 0) if quantos is None else quantos):
        al = [e for e in al if e['estado'] == 'pe']
        if not al or S['fim'] or f['estado'] != 'pe': break
        L._conta(S, 'fxv_sombra_golpe'); L.golpe(S, f, min(al, key=lambda e: (e['pv'] / e['pvmax'], e['nome'])), dict(w, efeitos={}, ess=[], sombra=True), livre='a sombra', extra='sombra')
    f['recarga'] = r


@G.em('luta.firmeza', O)
def _firmeza(S, e, k, fam): return n_('sombra_de_pe')['firmeza'] if (e.get('fxv') or {}).get('sem_sombra') or e.get('sem_sombra') else 0


@G.em('luta.feiticou', O)
def _feiticou(S, a, e, dano, k, el):
    if S.get('fxv') is None: return
    import tabelas_magia as TM
    if sombra_de(S, e) and isinstance(k, str) and (TM.FEITICOS.get(k) or {}).get('tipo') == 'area': apaga_sombra(S, e)


# ---------- a queda ----------
@G.em('luta.caiu', O)
def _caiu(S, e):
    if S.get('fxv') is None: return
    L = _L(); y = e.get('fxv')
    if y:
        _larga_guardado(S, e, 'cai com ele°'); y.pop('aceso', None); y.pop('conta', None); y.pop('sombra', None)
        for o in S['L']:
            if (o.get('doses_var') or {}).pop(e['nome'], None): L.diz(S, f"    as doses que dormiam em {o['nome']} morrem com {e['nome']}"); L._conta(S, 'fxv_doses_mortas')
            if o.get('doses_var') == {}: o.pop('doses_var')
        if (v := S['fxv'].get('vivo')) and v['de'] == e['nome']: S['fxv'].pop('vivo'); L.diz(S, f"  o feitiço vivo se apaga com quem o fez")
    a = L.por_nome(S, e.get('agressor') or '') if e.get('agressor') else None
    if a is not None and a['estado'] == 'pe' and a['lado'] != e['lado'] and tem(S, a, 'come_o_nome'): _come(S, a, e)


def _come(S, a, e):
    """a de menor porte que o dono não tem, de quem tem nome (gente do mundo) ou é chefe"""
    if not S.get('hab') or not a.get('hab') is not None or not (e.get('id') or L_chefe(e)): return
    import habilidade as H
    A = H.H.ARTES; ks = sorted((k for k in e.get('hab') or () if k in A and k not in (a.get('hab') or {})), key=lambda k: (A[k]['porte'] != 'pequena', A[k].get('folego', 0), k))
    if not ks: return
    a['fxv']['comeu_novo'] = dict(hab=ks[0], de=e['nome'], grau=min(2, H.grau_de(e['hab'][ks[0]]) if not isinstance(e['hab'][ks[0]], int) else e['hab'][ks[0]])); usou(S, a, 'come_o_nome')
    _L().diz(S, f"    a peça de {a['nome']} come o que {e['nome']} sabia: {H.nome(ks[0])}")


def L_chefe(e): return _L()._chefe(e)


# ---------- o fim da rodada ----------
@G.em('luta.fecha_rodada', O)
def _fecha(S):
    if S.get('fxv') is None: return
    L = _L(); _desamarra(S)
    for n, q in (S['fxv'].pop('devolve_ini', None) or {}).items():
        if (f := L.por_nome(S, n)): f['ini_mod'] += q
    n = n_('tocha_viva')
    for f in list(L.de_pe(S)):
        if f['estado'] != 'pe' or S['fxv'] is None: continue
        if not (f.get('fxv') or {}).get('aceso'):
            o = _aceso_em(S, f['x'], n['casas'])
            if o is not None and o is not f: _queima(S, o, f, 'ao pé de ' + o['nome'] if o['estado'] == 'pe' else 'no chão aceso')
    for f in list(L.de_pe(S)):
        x = f.get('fxv')
        if not x: continue
        if x.get('aceso'):
            if _agua(S, f): apaga(S, f, 'a água apaga')
            else:
                q = max(1, int(f['pvmax'] * n['dono'] * (x.get('dono_vezes') or 1))); f['pv'] -= q; S['dano_r'] += q / f['pvmax']; L.diz(S, f"  {f['nome']} arde por dentro: {q} ({max(f['pv'], 0)}/{f['pvmax']})")
                if f['pv'] <= 0 and not L._salva(S, f): L._cai(S, f, 0); continue
        if x.get('conta') and S['r'] >= x['conta']['ate']: cobra(S, f)
        if f['sem_arma'] and x.get('guarda'): _larga_guardado(S, f, 'cai da mão')
    if S['fxv'].get('chao'): S['fxv']['chao'] = [c for c in S['fxv']['chao'] if c[1] > S['r']]
    if (v := S['fxv'].get('vivo')) and v['ate'] <= S['r']: S['fxv'].pop('vivo'); L.diz(S, '  o feitiço vivo se desfaz')


@G.em('luta.fecha_rodada', 95)
def _nada_gruda(S):
    if S.get('fxv') is None: return
    for f in _L().de_pe(S):
        if f.get('fxv') and tem(S, f, 'nada_gruda') and EV.tira(S, f, 'tudo', f"a peça de {f['nome']}"): usou(S, f, 'nada_gruda')


# ---------- doses ----------
def _acorda(S, f):
    L = _L(); al = [e for e in L.inimigos(S, f) if (e.get('doses_var') or {}).get(f['nome'])]
    if not al: return
    usou(S, f, 'dose_que_espera'); L.diz(S, f"  {f['nome']} diz a palavra: as doses acordam")
    for e in al:
        q = sum(e['doses_var'].pop(f['nome']))
        if not e['doses_var']: e.pop('doses_var')
        solta(S, f, e, q, 'o veneno que dormia')


# ---------- O Feitiço que Pensa ----------
@G.em('luta.lancou', O)
def _lancou(S, f, k, alvo):
    x = f.get('fxv')
    if not x or not x.get('pensa') or alvo is None: return
    import tabelas_magia as TM
    M = _M()
    if (TM.FEITICOS.get(k) or {}).get('tipo') != 'dano' or not 1 <= M.grau(k) <= 2 or usos(f, 'feitico_que_pensa'): return
    q = fontes(S, f, 'feitico_que_pensa')
    if not q: return
    x.pop('pensa'); usou(S, f, 'feitico_que_pensa'); S['fxv']['vivo'] = dict(de=f['nome'], k=k, x=alvo['x'], desde=S['r'] + n_('feitico_que_pensa')['acorda'], ate=S['r'] + n_('feitico_que_pensa')['rodadas'], cat=q[1]); _L().diz(S, f"  o feitiço de {f['nome']} não acaba: fica vivo na casa {alvo['x']}"); _L()._para(S, f, f"o feitiço de {f['nome']} ficou vivo na casa {alvo['x']}")


def _pensa_sai(S):
    v = S['fxv'].get('vivo'); L = _L()
    if not v or S['r'] < v.get('desde', 0): return      # leva uma volta inteira a abrir os olhos: há tempo de o apagar
    f = L.por_nome(S, v['de'])
    if not f or f['estado'] != 'pe' or v['k'] in (S['fxv'].get('riscado') or {}): S['fxv'].pop('vivo'); return
    import tabelas_magia as TM
    al = [e for e in L.de_pe(S) if e is not f and abs(e['x'] - v['x']) <= TM.FEITICOS[v['k']]['alc']]
    if not al: return
    e = min(al, key=lambda e: (abs(e['x'] - v['x']), e['lado'] == f['lado'], e['nome'])); x = f['x']; L._conta(S, 'fxv_pensa_sai')
    L.diz(S, f"  o feitiço vivo da casa {v['x']} morde o mais perto: {e['nome']}"); f['x'] = v['x']; S['_vivo'] = n_('feitico_que_pensa')['mira']      # quem o fez empresta a casa ao feitiço, e nunca o lado: quem está de pé em cada lado é o que é, e a luta só acaba quando um lado acaba
    try: _M().resolve(S, f, v['k'], e['nome'], fonte=None)
    finally: f['x'] = x; S.pop('_vivo', None)
    if abs(e['x'] - v['x']) > 1: v['x'] += 1 if e['x'] > v['x'] else -1      # e anda uma casa para ele


# ---------- Risca o Feitiço ----------
@G.em('luta.vai_lancar', O)
def _vai_lancar(S, f, k, alvo): return 'alguém riscou essa palavra' if S.get('fxv') and k in (S['fxv'].get('riscado') or ()) else None


def _risca(S, f, k):
    M = _M(); L = _L(); usou(S, f, 'risca_feitico'); S['fxv'].setdefault('riscado', {})[k] = f['nome']; L.diz(S, f"  {f['nome']} risca {M.nome(k)} no ar: ninguém mais lança isso até o fim"); M.acaba_campo(S, k) if (S.get('campo') or {}).get(k) else None
    for o in S['L']:
        if k in (o.get('feiticos') or ()): o['feiticos'] = [x for x in o['feiticos'] if x != k]; o.setdefault('fxv_riscados', []).append(k)
        if k in (o.get('fxv_lanc') or ()) and o['lado'] != f['lado'] and o['estado'] == 'pe' and o['fol'] > 1: o['atordoado'] = max(o['atordoado'], n_('risca_feitico')['tropeca'])      # quem o tinha na boca tropeça nele
        c = o.get('canaliza')
        if c and (c.get('k') if isinstance(c, dict) else c[0] if isinstance(c, (list, tuple)) else c) == k: M.perde(S, o, 'a palavra foi riscada')
    if (v := S['fxv'].get('vivo')) and v['k'] == k: S['fxv'].pop('vivo'); L.diz(S, '  o feitiço vivo se apaga')


def _riscaveis(S, f):
    """os feitiços que ele já viu: lançados nesta luta, ou escritos no caderno dele"""
    r = (S['fxv'].get('riscado') or {}); return [k for k in dict.fromkeys(list(S['fxv'].get('lancados') or ()) + list(f.get('fxv_paginas') or ())) if k not in r and k in T.FEITICOS]


# ---------- Troca de Casa, Água Passada, Guarda-Trovão, Compasso ----------
def _solto(S, x):
    EV.tira(S, x, 'preso'); x['agarrado'] = None
    for o in S['L']:
        if o.get('agarrado') == x['nome']: o['agarrado'] = None


def _troca(S, f, o, cat):
    L = _L(); usou(S, f, 'troca_de_casa')
    for q in (o, f):
        if EV.esta(S, q, 'ancorado') or EV.esta(S, q, 'enraizado') or q['preso'] is True and q is o and o['lado'] != f['lado']:
            if not EV.toca(S, f, q, 'passagem'): L.diz(S, f"    {q['nome']} não sai do lugar")
            L._conta(S, 'fxv_troca_presa'); return
    pq = EV.pode_saltar(S, f, o['x']) or EV.pode_saltar(S, o, f['x'])
    if pq or o['lado'] != f['lado'] and (_grande(S, o, f) or resiste(S, f, o, cat, n_('troca_de_casa')['mais'])): L.diz(S, f"  {f['nome']} e {o['nome']} não trocam de lugar" + (f': {pq}' if pq else '')); L._conta(S, 'fxv_troca_falhou'); return
    a, b = f['x'], o['x']; _solto(S, f); _solto(S, o); f['x'], o['x'] = b, a; L.diz(S, f"  num piscar, {f['nome']} está na casa {b} e {o['nome']} na casa {a}")
    if o['lado'] != f['lado']: o['aberto'] = max(o['aberto'], S['r'] + 1); L.diz(S, EV._g(o, f"    {o['nome']} chega sem saber onde está: aberto"))
    if o['lado'] != f['lado'] and n_('troca_de_casa')['tonto'] and o['fol'] > 1 and L._pode_perder(o): o['atordoado'] = max(o['atordoado'], n_('troca_de_casa')['tonto'])
    G.avisa('luta.pisou', S, f, a); G.avisa('luta.pisou', S, o, b)


def males(S, e):
    """quanto mal há em e: (o que os filetes, o sangue e o veneno ainda tiram, quantos estados ruins)"""
    q = sum(x[0] * x[1] for x in e.get('filetes') or ()) + (e['sangra'][0] * e['sangra'][1] if e.get('sangra') else 0) + (e['veneno'][0] * e['veneno'][1] if e.get('veneno') else 0) + doses_de(S, e)
    return q, sum(1 for k in (e.get('rx') or ()) if k not in EV.TX.BONS and EV._rx(S, e, k)) + sum(1 for k in ('preso', 'cego', 'lento', 'mudo', 'untado', 'olhado', 'no') if (e.get('est') or {}).get(k))


def _passa_agua(S, f, de, e, cat):
    L = _L(); M = _M(); usou(S, f, 'agua_passada'); pega = f if resiste(S, f, e, cat, n_('agua_passada')['mais']) else e; L._conta(S, 'fxv_agua_volta' if pega is f else 'fxv_agua_foi')
    fi = [list(x) for x in de.get('filetes') or ()]; sg, vn, vc, ds = de.get('sangra'), de.get('veneno'), de.get('veneno_cat', 0), de.get('doses_var')
    rx = {k: list(q) for k, q in (de.get('rx') or {}).items() if k not in EV.TX.BONS and EV._rx(S, de, k)}; tn = de.get('turnos_n', 0); es = {k: v for k, v in (de.get('est') or {}).items() if k in ('preso', 'cego', 'lento', 'mudo', 'untado', 'olhado', 'no') and v}
    L.diz(S, f"  {f['nome']} passa a mão em {de['nome']}, e o mal vai para {pega['nome']}")
    if pega is de: return
    EV.tira(S, de, 'ruim')
    for q, n, fo, sa in fi: L._filete(S, pega, q, n, fo, True, sa)
    if not M.sem_vida(pega):
        if sg: pega['sangra'] = EV._junta(pega.get('sangra'), sg)
        if vn: pega['veneno'] = EV._junta(pega.get('veneno'), vn); pega['veneno_cat'] = max(pega.get('veneno_cat', 0), vc)
        if ds: pega.setdefault('doses_var', {}).update({n: v for n, v in ds.items() if n != pega['nome']})
    for k, q in rx.items(): EV.poe(S, pega, k, max(1, q[0] - tn), q[1], q[2])
    s = pega.setdefault('est', {})
    for k, v in es.items(): s[k] = max(s.get(k) or 0, v) if not isinstance(v, bool) else v


def _trovao(S, f, e):
    L = _L(); n = n_('guarda_trovao'); c = f['fxv'].pop('carga', 0); usou(S, f, 'guarda_trovao'); q = int(g_de(f, e) * n['dano'] * c)
    if EV.esta(S, f, 'encharcado'): L.diz(S, EV._g(f, f"  o escudo molhado de {f['nome']} descarrega no braço dele°")); solta(S, f, f, q, 'a carga cai em quem a segura'); return
    L.diz(S, f"  {f['nome']} encosta o escudo em {e['nome']}: o trovão sai"); d = solta(S, f, e, q, 'o trovão do escudo')
    k = EV.toca(S, f, e, 'raio', d) if e['estado'] == 'pe' else None
    if k in ('salta', 'chamariz'): return
    o = next((o for o in EV._outros(S, e, 1) if o is not f and EV._metal(S, o)), None)
    if o is not None and d: solta(S, f, o, d * n['salto'], f"o trovão corre no ferro de {e['nome']}")


def molhado_descarrega(S, f):
    """quanto do trovão do escudo cai no próprio f, se o soltar agora molhado; 0 se está seco"""
    return int(g_de(f, f) * n_('guarda_trovao')['dano'] * ((f.get('fxv') or {}).get('carga') or 0)) if EV.esta(S, f, 'encharcado') else 0


def _apressaveis(S, f):
    L = _L(); return [o for o in (L.por_nome(S, n) for n in S['fila']) if o and o is not f and o['lado'] == f['lado'] and o['estado'] == 'pe' and L.dist(o, f) <= n_('compasso')['casas'] and not EV.esta(S, o, 'calado')]


def _ouvem(S, f):
    """quem o compasso pode apressar, se for batido na próxima vez de f: os que ainda agem depois dele nesta rodada; e, antes de a rodada abrir ou se f já agiu, todos os seus que o ouvem"""
    L = _L(); fila = S['fila']; depois = fila[fila.index(f['nome']) + 1:] if f['nome'] in fila else None
    return [o for o in L.de_pe(S, f['lado']) if o is not f and L.dist(o, f) <= n_('compasso')['casas'] and not EV.esta(S, o, 'calado') and (depois is None or o['nome'] in depois)]


def _compasso(S, f, primeiro):
    L = _L(); al = [o['nome'] for o in _apressaveis(S, f)]; al.sort(key=lambda n: n != primeiro); usou(S, f, 'compasso')
    if not al: L.diz(S, f"  {f['nome']} bate o compasso, e ninguém está ali para ouvir"); return
    S['fila'] = al + [n for n in S['fila'] if n not in al]; a = S['fxv'].setdefault('atraso', {}); a.update({n: V.ATRASO for n in al}); S['fxv']['barulho'] = 1; S['fxv']['junto'] = {n: S['r'] for n in al + [f['nome']]}
    L.diz(S, f"  {f['nome']} marca o compasso no escudo: {', '.join(al)} agem já")


# ---------- por que não, agora ----------
def porque(S, f, k, alvo=None):
    """a razão de o efeito não poder ser chamado agora, ou None"""
    L = _L(); q = fontes(S, f, k); x = f.get('fxv') or {}; n = NOVOS[k]['n']
    if q is None: return f"{f['nome']} não tem {nome(k)} acordado na mão nem no corpo"
    if k == 'golpe_guardado': return 'o ciclo já se fechou nesta luta' if usos(f, k) else 'a lâmina já vai soltar no próximo que acertar' if (x.get('guarda') or [''])[0] == 'solta' else None
    if k == 'dose_que_espera': return 'a palavra já foi dita nesta luta' if usos(f, k) else None if any((e.get('doses_var') or {}).get(f['nome']) for e in L.inimigos(S, f)) else 'não há dose dormindo em ninguém'
    if k == 'tocha_viva': return None if x.get('aceso') else EV._g(f, 'está molhado: não pega fogo') if _agua(S, f) else None
    if k == 'compasso': return 'o compasso já foi batido o que dava' if usos(f, k) >= n['usos'] else None if _ouvem(S, f) else 'ninguém do seu lado está perto para ouvir'
    if k == 'guarda_trovao': return 'o escudo não tem carga' if not x.get('carga') else 'em quem?' if alvo is None else f"{alvo['nome']} não está ao lado" if L.dist(alvo, f) > 1 else None
    if k == 'conta_aberta': return 'a conta já foi aberta nesta luta' if usos(f, k) else None
    if k == 'risca_feitico': return 'já riscou nesta luta' if usos(f, k) >= n['usos'] else None if _riscaveis(S, f) else 'ainda não viu feitiço nenhum que possa riscar'
    if k == 'sombra_de_pe': return 'a sombra só se levanta uma vez por dia' if usos(f, k) or x.get('sem_sombra') or f.get('sem_sombra') else 'no escuro sem luz a sombra não vem' if _escuro(S, f) else None
    if k == 'troca_de_casa': return 'já trocou o que dava nesta luta' if usos(f, k) >= n['usos'] else 'com quem?' if alvo is None else f"{alvo['nome']} está longe (até {n['casas']} casas)" if L.dist(alvo, f) > n['casas'] else 'é maior: não troca' if alvo['lado'] != f['lado'] and _grande(S, alvo, f) else None
    if k == 'agua_passada':
        if usos(f, k) >= n['usos']: return 'a água já passou nesta luta'
        if not any(sum(males(S, o)) for o in L.de_pe(S, f['lado']) if L.dist(o, f) <= n['casas']): return 'ninguém ao alcance tem mal para passar'
        return 'em quem?' if alvo is None or alvo['lado'] == f['lado'] else f"{alvo['nome']} está longe" if L.dist(alvo, f) > n['casas'] else None
    if k == 'feitico_que_pensa': return 'o feitiço já ficou vivo uma vez' if usos(f, k) else None
    if k in ('cai_por_voce', 'prende_o_aco', 'passa_por_baixo'): return None
    return f'{nome(k)} vale sozinho: não se chama'


# ---------- a ordem `chamar` e a ordem `apagar` ----------
def _limpo(t): return ' '.join(T.chave_nome(t).split())


def qual(dito, chaves):
    """o efeito que estas palavras dizem, entre estes: todas as palavras no nome dele, e só um"""
    p = set(_limpo(dito).split()) - {'o', 'a', 'de', 'do', 'da', 'por', 'que', 'no', 'na', 'meu', 'minha'}
    ks = [k for k in chaves if p and p <= set(_limpo(nome(k)).split())] or [k for k in chaves if p and all(any(w.startswith(q[:5]) for w in _limpo(nome(k)).split()) for q in p)]
    return ks[0] if len(ks) == 1 else None


MODOS = {'cai_por_voce': (('mortal', 'mortal'), ('grande', 'grande'), ('nunca', 'nunca')), 'prende_o_aco': (('sempre', 'sempre'), ('grande', 'grande'), ('nunca', 'nunca')), 'passa_por_baixo': (('sempre', 'sempre'), ('nunca', 'nunca'))}
MODO_DE_CASA = {'cai_por_voce': 'grande', 'prende_o_aco': 'grande', 'passa_por_baixo': 'sempre'}      # o que vale enquanto o dono não diz outra coisa
SOZINHOS = ('le_na_ferida', 'arpeu', 'come_o_nome', 'nada_gruda')      # os de luta que não se chamam nem têm escolha


def _corta(txt, *seps):
    for s in seps:
        if s in txt: a, b = txt.split(s, 1); return a.strip(), b.strip()
    return txt.strip(), ''


@G.em('luta.ordem', O)
def _ordem(S, f, txt):
    p = txt.split()
    if not p or p[0] not in ('chamar', 'apagar'): return None
    if p[0] == 'apagar': return _ordem_apagar(S, f, ' '.join(p[1:]))
    if len(p) > 1 and _limpo(p[1]).startswith(('decreto', 'espelho')): return None      # o decreto é das marcas; o espelho, das combinações
    if S.get('fxv') is None or f.get('nuc_fera'): return None      # com a fera solta, quem responde é o núcleo
    L = _L(); resto, modo = _corta(' '.join(p[1:]), ':'); dito, em = _corta(resto, ' em ', ' contra ', ' com ')
    meus = [k for k in dict.fromkeys(_novos_de(f)) if NOVOS[k]['cena'] != 'fora']
    if not meus: return None
    mesmo = resto.endswith(' assim mesmo')
    if mesmo: resto = resto[:-len(' assim mesmo')]; dito, em = _corta(resto, ' em ', ' contra ', ' com ')
    if modo == '' and (m := next((w for w in ('nunca', 'sempre') if dito.endswith(' ' + w)), None)): dito, modo = dito[:-len(m)].strip(), m
    k = qual(dito, meus)
    if k is None and f.get('nuc'): return None      # pode ser o núcleo: ele fala por último e recusa com a lista inteira
    if k is None: sys.exit(f"{f['nome']} pode chamar: {', '.join(nome(k) for k in meus) or 'nada'}")
    if k in MODOS:
        m = next((v for w, v in MODOS[k] if w in modo), None)
        if not m: sys.exit(f"{nome(k)}: diga quando: " + ' | '.join(w for w, _ in MODOS[k]))
        fx(f).setdefault('modo', {})[k] = m; return f"{nome(k)} de {f['nome']}: {'só o golpe mortal' if m == 'mortal' else 'qualquer golpe grande' if m == 'grande' else m}"
    alvo = None
    if em and k != 'risca_feitico':
        alvo = L._quem_e([o for o in S['L'] if o['estado'] == 'pe'], L._solta_artigo(S, em, f) if callable(getattr(L, '_solta_artigo', None)) else em) or L._quem_e([o for o in S['L'] if o['estado'] == 'pe'], em)
        if alvo is None: sys.exit(f'não há de pé quem se chame "{em}"')
    if alvo is None and k == 'guarda_trovao': c = [o for o in L.inimigos(S, f) if L.dist(o, f) <= 1]; alvo = c[0] if len(c) == 1 else None
    pq = porque(S, f, k, alvo)
    if pq: sys.exit(f"{nome(k)}: {pq}")
    x = fx(f)
    if k == 'golpe_guardado':
        g = x.setdefault('guarda', ['guarda', []])
        if g[1]: g[0] = 'solta'; return f"a lâmina de {f['nome']} vai soltar {len(g[1])} no próximo que acertar"
        viu(S, k); return f"a lâmina de {f['nome']} guarda o que acertar"
    if k == 'dose_que_espera': x['acorda'] = True; return EV._g(f, f"{f['nome']} vai dizer a palavra no turno dele°")
    if k == 'conta_aberta': _abre_conta(S, f); return ''
    if k == 'feitico_que_pensa': x['pensa'] = True; return f"o próximo feitiço de dano de {f['nome']} (grau 1 ou 2) fica vivo"
    extra = None
    if k == 'risca_feitico':
        ks = _riscaveis(S, f); extra = T.acha_feitico((em or modo).split())[0] if em or modo else ks[0] if len(ks) == 1 else None
        if extra not in ks: sys.exit('riscar qual? Já viu: ' + ', '.join(_M().nome(x) for x in ks))
        _risca(S, f, extra); return ''
    if k == 'agua_passada': extra = _mais_mal(S, f)['nome']
    if k == 'guarda_trovao' and (d := molhado_descarrega(S, f)):
        if not mesmo: sys.exit(f"{nome(k)}: {EV._g(f, f['nome'] + ' está encharcado')}, e o escudo molhado descarrega em quem o segura: uns {d} em {f['nome']}, nada em {alvo['nome']}. Espere secar, ou, se é isso que quer: `{f['nome']}: chamar {nome(k)} em {alvo['nome']} assim mesmo`")
        extra = 'assim mesmo'
    if k == 'tocha_viva': return _ordem_apagar(S, f, 'tocha') if x.get('aceso') else acende(S, f) or ''
    S['ordens'][f['nome']] = dict(acao='var', ac=['fxv', k, alvo['nome'] if alvo else None, extra], diz=f"chamar {nome(k)}" + (f" em {alvo['nome']}" if alvo else '') + (' assim mesmo' if extra == 'assim mesmo' else ''))
    return ''


def _mais_mal(S, f): L = _L(); return max((o for o in L.de_pe(S, f['lado']) if L.dist(o, f) <= n_('agua_passada')['casas']), key=lambda o: (males(S, o)[0] / o['pvmax'] + 0.15 * males(S, o)[1], o is f))


def _apagaveis(S, f):
    """[(o que, alvo ou None, porque não)] o que f pode apagar daqui"""
    L = _L(); out = []; x = f.get('fxv') or {}; w = L.arma_de(S, f)
    if x.get('aceso'): out.append(('tocha', f, 'não se apaga com alguém na corrente' if x.get('laco') else None))
    for e in L.inimigos(S, f):
        if sombra_de(S, e): out.append(('sombra', e, None if L.dist(e, f) <= 1 or w['distancia'] and not f['recarga'] and L.dist(e, f) <= w['alcance'] else 'está longe'))
    v = (S.get('fxv') or {}).get('vivo')
    if v: out.append(('feitiço', None, None if abs(v['x'] - f['x']) <= max(1, w['alcance']) else 'está longe'))
    return out


def _ordem_apagar(S, f, dito):
    if S.get('fxv') is None: return None
    oq, em = _corta(dito, ' em ', ' de '); q = _limpo(oq); L = _L(); al = _apagaveis(S, f)
    t = next((a for a in al if (q.startswith('sombra') and a[0] == 'sombra' and (not em or a[1] is L._quem_e(L.de_pe(S), em))) or q.startswith('feitico') and a[0] == 'feitiço' or q.split()[:1] and q.split()[0] in ('tocha', 'me', 'fogo') and a[0] == 'tocha'), None)
    if t is None:
        al = [a for a in al if a[0] not in DE_APAGAR or resposta_sabida(S, DE_APAGAR[a[0]])]
        if not al: return None
        sys.exit('apagar o quê? ' + ', '.join(a[0] + (f" em {a[1]['nome']}" if a[1] and a[1] is not f else '') for a in al))
    if t[2]: sys.exit(f'apagar {t[0]}: {t[2]}')
    S['ordens'][f['nome']] = dict(acao='var', ac=['fxv_apaga', t[0], t[1]['nome'] if t[1] else None], diz=f"apagar {t[0]}" + (f" em {t[1]['nome']}" if t[1] and t[1] is not f else ''))
    return ''


# ---------- a ação ----------
@G.em('luta.acao', O)
def _acao(S, f, ac):
    if ac[0] == 'fxv_apaga': _apaga_acao(S, f, ac); return True
    if ac[0] != 'fxv': return False
    L = _L(); k = ac[1]; alvo = L.por_nome(S, ac[2]) if ac[2] else None; q = fontes(S, f, k); pq = 'já não está de pé' if alvo and alvo['estado'] != 'pe' else porque(S, f, k, alvo)
    if pq: L.diz(S, f"  {f['nome']} não consegue: {nome(k)}: {pq}"); return True
    if k == 'compasso': _compasso(S, f, ac[2])
    elif k == 'guarda_trovao':
        if (d := molhado_descarrega(S, f)) and ac[3:4] != ['assim mesmo'] and ac[3:4] != ('assim mesmo',): m = EV._g(f, f"{f['nome']} se molhou e segura a carga: solta agora, uns {d} cairiam nele°"); L.diz(S, '  ' + m); L._para(S, f, m, so_controlado=True); return True      # (molhou depois da ordem: a carga fica no escudo)
        _trovao(S, f, alvo)
    elif k == 'sombra_de_pe':
        usou(S, f, k); f['fxv']['sombra'] = f['turnos_n'] + n_(k)['rodadas']; it = S['itens'].get(q[0]) or {}; L.diz(S, EV._g(f, f"  a sombra de {f['nome']} se levanta ao lado dele°")); L._para(S, f, f"a sombra de {f['nome']} se levantou")
        if it.get('id'): f['efeitos_gastos'].append([it['id'], k])
        _sombra_bate(S, f, f['fxv'], n_(k)['abre'])       # ao se levantar ela ainda não bate: há uma volta inteira para a apagar
    elif k == 'troca_de_casa': _troca(S, f, alvo, q[1])
    elif k == 'agua_passada': _passa_agua(S, f, L.por_nome(S, ac[3] or '') or _mais_mal(S, f), alvo, q[1])
    return True


def _morre_vivo(S):
    """o feitiço vivo foi morto: quem o fez sente na carne (e nunca cai disso)"""
    v = S['fxv'].pop('vivo'); L = _L(); d = L.por_nome(S, v['de'])
    if d and d['estado'] == 'pe': q = min(d['pv'] - 1, int(d['pvmax'] * n_('feitico_que_pensa')['sente'])); d['pv'] -= max(0, q); L.diz(S, f"    {d['nome']} sente o feitiço morrer: {max(0, q)} ({d['pv']}/{d['pvmax']})")


def _apaga_acao(S, f, ac):
    L = _L(); t = next((a for a in _apagaveis(S, f) if a[0] == ac[1] and (a[1] is None or a[1]['nome'] == ac[2])), None)
    if t is None or t[2]: L.diz(S, f"  {f['nome']} não acha mais o que apagar"); return
    if ac[1] == 'tocha': apaga(S, f)
    elif ac[1] == 'sombra': L.diz(S, f"  {f['nome']} pisa a sombra de {t[1]['nome']}"); apaga_sombra(S, t[1])
    else:
        v = S['fxv']['vivo']; d = n_('feitico_que_pensa')['defesa']; df = d[0] + d[1] * v['cat']; w = L.arma_de(S, f); j = L.jogada((w.get('acerto') or 0)); f['fol'] -= w['folego']
        ok = j['total'] >= df or j['crit']; L.diz(S, f"  {f['nome']} golpeia o feitiço vivo: {L._n(j['total'])} contra {df}, {'ele se apaga' if ok else 'erra'}"); L._conta(S, 'fxv_pensa_morto' if ok else 'fxv_pensa_errou')
        if ok: _morre_vivo(S)


@G.em('luta.lancou', 60)
def _contra_feitico(S, f, k, alvo):
    v = (S.get('fxv') or {}).get('vivo')
    if v and k in T.FEITICOS and _M()._b(k) in ('desfazer', 'contra-feitiço') and v['de'] != f['nome']: _L().diz(S, '    e o feitiço vivo se desfaz'); _L()._conta(S, 'fxv_pensa_morto'); _morre_vivo(S)


# ---------- quem o jogador não comanda ----------
def _firme(f): return f.get('lider') or f.get('moral') in ('firme', 'nunca', 'não testa') or f['nivel'] >= V.SABE_MAGO and bool(f.get('mana_max'))


def _conta_de(S, e): c = (e.get('fxv') or {}).get('conta'); return bool(c) and S['r'] <= c['ate']


def _sai_da_conta(S, f, al):
    """diante da conta aberta, quem sabe não escreve: recua uma casa, se há para onde, ou se cobre e espera o prazo"""
    L = _L(); dx = -1 if al[0]['x'] > f['x'] else 1
    return ('anda', dx, True, None) if not L._nao_anda(S, f) and not L._nao_recua(S, f) and L._livre(S, f, f['x'] + dx, True) else ('espera',)


@G.em('luta.decide', O)
def _decide(S, f, pagou):
    if S.get('fxv') is None or f['estado'] != 'pe' or f['chao']: return None
    L = _L(); ini = L.inimigos(S, f)
    if not ini: return None
    if _firme(f):                                            # quem sabe o que está vendo apaga o que o outro acendeu
        for oq, e, pq in _apagaveis(S, f):
            if pq or oq == 'tocha': continue
            if oq == 'sombra' or S['fxv']['vivo']['de'] not in [o['nome'] for o in L.de_pe(S, f['lado'])]: return ('fxv_apaga', oq, e['nome'] if e else None)
        al = [e for e in ini if L.dist(e, f) <= max(1, L.arma_de(S, f)['alcance'])]
        if al and all(_conta_de(S, e) for e in al) and not (f.get('fxv') or {}).get('conta'): L._conta(S, 'fxv_conta_espera'); return _sai_da_conta(S, f, al)
    x = f.get('fxv')
    if not x: return None
    perto = [e for e in ini if L.dist(e, f) <= 1]; nn = lambda k: not porque(S, f, k) and fontes(S, f, k)
    if x.get('carga', 0) >= n_('guarda_trovao')['robo'] and perto and tem(S, f, 'guarda_trovao') and not EV.esta(S, f, 'encharcado') and f.get('fxv', {}).get('g'):
        e = max(perto, key=lambda e: (sum(1 for o in EV._outros(S, e, 1) if o['lado'] == e['lado']) - 2 * sum(1 for o in EV._pulam(S, e) if o['lado'] == f['lado'] and EV.esta(S, e, 'encharcado')), e['pv'])); return ('fxv', 'guarda_trovao', e['nome'], None)
    if nn('sombra_de_pe') and perto and not x.get('sombra'): return ('fxv', 'sombra_de_pe', None, None)
    if nn('compasso'):
        al = _apressaveis(S, f); fila = S['fila']; ult = max((fila.index(o['nome']) for o in al), default=-1)
        if len(al) >= 2 and sum(1 for n in fila[:ult] if L.por_nome(S, n)['lado'] != f['lado']) >= 1 and any(L.dist(o, e) <= max(1, L.arma_de(S, o)['alcance']) for o in al for e in ini): return ('fxv', 'compasso', None, None)
    if tem(S, f, 'agua_passada') and usos(f, 'agua_passada') < n_('agua_passada')['usos']:
        d = _mais_mal(S, f); q, m = males(S, d); al = [e for e in ini if L.dist(e, f) <= n_('agua_passada')['casas'] and e['pv'] > e['pvmax'] * 0.1]
        if al and (q >= d['pvmax'] * 0.12 or m >= 2 or m and q): return ('fxv', 'agua_passada', min(al, key=lambda e: (_M().firmeza(S, e), e['nome']))['nome'], d['nome'])
    if tem(S, f, 'troca_de_casa') and usos(f, 'troca_de_casa') < n_('troca_de_casa')['usos'] and not EV.pode_saltar(S, f): return _robo_troca(S, f, ini, perto)
    return None


def _robo_troca(S, f, ini, perto):
    """o lançador apertado troca com quem luta; quem luta de escudo, com quem está apertado e não aguenta"""
    L = _L(); al = [o for o in L.de_pe(S, f['lado']) if o is not f and 0 < L.dist(o, f) <= n_('troca_de_casa')['casas'] and not EV.pode_saltar(S, o)]
    aperto = lambda x: sum(1 for e in ini if abs(e['x'] - x) <= 1); fraco = lambda o: bool(o.get('mana_max')) or o['arma']['distancia']
    if fraco(f) and perto:
        c = [o for o in al if not fraco(o) and aperto(o['x']) < aperto(f['x'])]
        if c: return ('fxv', 'troca_de_casa', min(c, key=lambda o: (aperto(o['x']), -o['pv'], o['nome']))['nome'], None)
    if not fraco(f):
        c = [o for o in al if fraco(o) and aperto(o['x']) > aperto(f['x']) and (o['pv'] < o['pvmax'] or aperto(o['x']) > 1)]
        if c: return ('fxv', 'troca_de_casa', min(c, key=lambda o: (o['pv'] / o['pvmax'], o['nome']))['nome'], None)
        meus = [o for o in L.de_pe(S, f['lado']) if o is not f and not fraco(o) and L.dist(o, f) <= 1]      # traz o lançador deles para o meio dos seus, e fica onde ele estava
        c = [e for e in ini if fraco(e) and 2 <= L.dist(e, f) <= n_('troca_de_casa')['casas'] and not _grande(S, e, f) and not EV.pode_saltar(S, e)]
        if c and meus and f['pv'] > f['pvmax'] * 0.4: return ('fxv', 'troca_de_casa', min(c, key=lambda e: (_M().firmeza(S, e), e['nome']))['nome'], None)
    return None


@G.em('luta.alvo', O)
def _alvo(S, f, limpos):
    x = f.get('fxv')
    if S.get('fxv') is None or len(limpos) < 2: return None
    if _firme(f) and any(_conta_de(S, l[0]) for l in limpos) and (q := [l for l in limpos if not _conta_de(S, l[0])]): return q[0]
    if not x: return None
    c = x.get('conta')
    if c and c['por']: q = max(limpos, key=lambda l: c['por'].get(l[0]['nome'], 0)); return q if c['por'].get(q[0]['nome']) else None      # a quem mais escreveu
    g = x.get('guarda')
    if g and g[1]: return next((l for l in limpos if l[0]['nome'] == g[1][-1][0]), None)
    return None


# ---------- a tela ----------
@G.em('luta.linha', O)
def _linha(S, f):
    if S.get('fxv') is None: return []
    out = []; x = f.get('fxv') or {}; L = _L()
    if S['r'] == 0 and f.get('controla') and (q := [nome(k) for k in dict.fromkeys(_novos_de(f)) if k in SOZINHOS]): out.append('vale sozinho: ' + ', '.join(q))      # na abertura, o que ele traz e não se manda
    if (g := x.get('guarda')): out.append(f"a lâmina leva {len(g[1])} golpe{'s' if len(g[1]) != 1 else ''}" + (', e vai soltar' if g[0] == 'solta' else ''))
    if x.get('aceso'): out.append(EV._g(f, 'aceso'))
    if x.get('carga'): out.append(f"o escudo estala ({x['carga']})")
    if (c := x.get('conta')): out.append(f"conta aberta até a rodada {c['ate']}: " + (', '.join(f'{n} {q}' for n, q in c['por'].items() if q) or 'nada escrito'))
    if x.get('sombra'): out.append(EV._g(f, f"a sombra luta com ele° ({max(0, x['sombra'] - f['turnos_n'])} turnos)") + ('' if f['lado'] == 'A' or f.get('controla') or resposta_sabida(S, 'sombra_de_pe') else '; o que a desfaz: ?'))
    if x.get('sem_sombra') or f.get('sem_sombra'): out.append('sem sombra')
    if x.get('caiu'): out.append(EV._g(f, f"o escudo já morreu {x['caiu']} de {n_('cai_por_voce')['vida']} vezes por ele°"))
    if x.get('pensa') and f.get('controla'): out.append('o próximo feitiço fica vivo')
    if (d := f.get('doses_var')): out.append(f"{sum(len(v) for v in d.values())} dose(s) dormindo")
    if (l := f.get('fxv_lido')) and f['lado'] == 'B': out.append('escondia: ' + ', '.join(_lido_nome(f, k) for k in l))
    if f['lado'] == 'B' and not f.get('controla'):
        v = S['fxv'].get('vistos') or {}; out += [V.SINAL[k] + ': ?' for k in dict.fromkeys(_novos_de(f)) if k not in v and k in V.SINAL][:1]
    return out


def _lido_nome(f, c):
    t, k = c.split(':', 1)
    if t == 'hab': import habilidade; return habilidade.nome(k)
    return _M().nome(k) if t == 'fei' else nome(k) if t == 'fx' else 'um elixir' if t == 'eli' else k


@G.em('luta.lugar', O)
def _lugar(S):
    if S.get('fxv') is None: return []
    out = []; q = sorted({c[0] for c in S['fxv'].get('chao') or () if c[1] >= S['r']})
    if q: out.append('chão aceso na casa ' + ', '.join(map(str, q)))
    if (v := S['fxv'].get('vivo')): out.append(f"um feitiço vivo ({_M().nome(v['k'])}) na casa {v['x']}, até a rodada {v['ate']}" + ('' if (_L().por_nome(S, v['de']) or {}).get('lado') == 'A' or resposta_sabida(S, 'feitico_que_pensa') else '; o que o mata: ?'))
    if (r := S['fxv'].get('riscado')): out.append('riscado: ' + ', '.join(_M().nome(k) for k in r))
    return out


@G.em('luta.esconde', O)
def _esconde(S, o):
    """na cópia que a mesa lê do outro lado: some o efeito novo que ainda não se viu"""
    if S.get('fxv') is None or o.get('controla') or o['lado'] == 'A': return
    v = S['fxv'].get('vistos') or {}; some = [k for k in _novos_de(o) if k not in v]
    if not some and not o.get('comb_pode'): return
    for ch in ('arma', 'arma2'):
        if o.get(ch) and o[ch].get('efeitos'): o[ch] = dict(o[ch], efeitos={k: q for k, q in o[ch]['efeitos'].items() if k not in some})
    o['fontes'] = [dict(s, efeitos={k: q for k, q in s['efeitos'].items() if k not in some}) for s in o.get('fontes') or ()]; o.pop('comb_pode', None)


def resposta_sabida(S, k):
    """o que cala este efeito já se descobriu? A página da resposta no caderno de quem se comanda, ou a resposta vista nesta luta. Antes disso a mesa só dá o sinal"""
    return any(k in (o.get('fxv_resp') or ()) for o in S['L'] if o.get('controla')) or any(q == k and (S.get('conta') or {}).get(c) for c, q in V.RESPOSTA_VISTA.items())


DE_APAGAR = {'sombra': 'sombra_de_pe', 'feitiço': 'feitico_que_pensa'}


def _de_casa(k, m): return {'mortal': 'só o golpe mortal', 'grande': 'qualquer golpe grande', 'sempre': 'sempre', 'nunca': 'nunca'}[m]


@G.em('luta.opcoes', O)
def _opcoes(S, f):
    """tudo o que as peças dele têm para mandar: o que pode agora, com a ordem exata; e o que não pode, com o porquê (a tela do celular mede quanto cabe). Olhar não muda nada"""
    x = f.get('fxv')
    if S.get('fxv') is None: return []
    L = _L(); out = []; ini = L.inimigos(S, f); perto = [e for e in ini if L.dist(e, f) <= 1]
    def op(k, ordem, faz, preco): out.append(dict(k='fxv_' + k, nome=nome(k), ordem=ordem, faz=faz, preco=preco, pode=True, porque='', curto=V.CURTO.get(k, '') if S['r'] < 1 else ''))      # (curto: na abertura, o que ele faz e quanto custa, mesmo sem lugar na tela)
    for k in dict.fromkeys(_novos_de(f)) if x else ():
        if NOVOS[k]['cena'] == 'fora' or k in SOZINHOS: continue
        if k in MODOS:
            if fontes(S, f, k) is None or k == 'cai_por_voce' and (usos(f, k) >= n_(k)['luta'] or (x.get('caiu') or 0) >= n_(k)['vida']) or k == 'prende_o_aco' and usos(f, k) >= n_(k)['usos']: continue      # já não há o que escolher nesta luta
            m = (x.get('modo') or {}).get(k, MODO_DE_CASA[k]); outros = [w for w, v in MODOS[k] if v != m]
            op(k, f"chamar {nome(k).lower()}: {outros[-1]}", f"vale sozinho, e agora é: {_de_casa(k, m)}. Muda para: {' | '.join(outros)}", 'sem ação'); out[-1].update(sem_conta=True, curto=f"vale sozinho: {_de_casa(k, m)}" + ''.join(f'; ou `: {w}`' for w in outros[:-1]) if S['r'] < 1 else ''); continue      # calá-lo não é conselho: vai para o fim da tela, com o que vale agora
        if k == 'golpe_guardado' and (x.get('guarda') or [0, 1])[1] == [] or k == 'feitico_que_pensa' and x.get('pensa') or k == 'dose_que_espera' and x.get('acorda'): continue      # já está mandado: a linha dele diz
        al = perto[0] if perto else None; t = al if k == 'guarda_trovao' else next((e for e in ini if L.dist(e, f) <= n_(k)['casas']), None) if k == 'agua_passada' else None
        if k == 'troca_de_casa': t = next((o for o in L.de_pe(S) if o is not f and not porque(S, f, k, o)), None)
        if (pq := porque(S, f, k, t)):
            pq = {'em quem?': 'não há inimigo ao alcance' if k == 'agua_passada' else 'não há ninguém colado', 'com quem?': f"não há com quem trocar a até {n_(k).get('casas')} casas"}.get(pq, pq)
            out.append(dict(k='fxv_' + k, nome=nome(k), ordem='', faz='', preco='', pode=False, porque=pq)); continue
        if k == 'golpe_guardado': g = x.get('guarda'); op(k, 'chamar golpe guardado', f"soltar os {len(g[1])} golpes no próximo que acertar (o dobro em quem os levaria)" if g else 'o que acertar fica na lâmina, até 3', 'sem ação')
        elif k == 'dose_que_espera': op(k, 'chamar dose', f"acorda o que dorme neles: {sum(sum((e.get('doses_var') or {}).get(f['nome'], ())) for e in ini)}", 'sem ação, uma vez')
        elif k == 'tocha_viva': op(k, 'apagar tocha' if x.get('aceso') else 'chamar tocha viva', 'apagar o próprio fogo' if x.get('aceso') else f"queima quem estiver a {n_(k)['casas']} casa, amigo também", 'apagar: 1 ação' if x.get('aceso') else 'sem ação; 2,5% do PV por rodada')
        elif k == 'compasso': op(k, 'chamar compasso', 'agem logo depois, e batem mais: ' + ', '.join(o['nome'] for o in _ouvem(S, f)) + ' (quem já tiver agido na rodada, não)', '1 ação; na rodada seguinte agem por último')
        elif k == 'guarda_trovao' and (d := molhado_descarrega(S, f)): op(k, f"chamar guarda-trovão em {al['nome']}", '', '1 ação'); out[-1].update(pode=False, porque=f"o escudo está molhado: uns {d} cairiam em {f['nome']}")
        elif k == 'guarda_trovao': op(k, f"chamar guarda-trovão em {al['nome']}", f"perto de {int(g_de(f, al) * n_(k)['dano'] * x['carga'])} em {al['nome']}, e toca raio", '1 ação')
        elif k == 'conta_aberta': op(k, 'chamar conta aberta', f"por {n_(k)['rodadas']} rodadas nenhum golpe nem feitiço fere {f['nome']}; no fim, um terço do que não riscou cai junto; quem não bate em {f['nome']} apanha menos", 'sem ação, uma vez')
        elif k == 'risca_feitico': ks = _riscaveis(S, f); op(k, f"chamar risca o feitiço: {_M().nome(ks[0])}", 'ninguém mais o lança, de lado nenhum' + (f"; ou: {', '.join(_M().nome(q) for q in ks[1:])}" if ks[1:] else ''), 'sem ação, uma vez')
        elif k == 'sombra_de_pe': op(k, 'chamar sombra de pé', f"do próximo turno em diante, {n_(k)['golpes']} golpes por turno ({n_(k)['golpes'] + n_(k)['cercado']} com mais de um inimigo ao alcance), por {n_(k)['rodadas']} turnos", '1 ação, uma vez por dia')
        elif k == 'troca_de_casa': op(k, f"chamar troca de casa em {t['nome']}", 'os dois trocam de lugar', '1 ação')
        elif k == 'agua_passada': d = _mais_mal(S, f); op(k, f"chamar água passada em {t['nome']}", f"o mal de {d['nome']} vai para {t['nome']} (ou para {f['nome']}, se {t['nome']} resistir)", '1 ação')
        elif k == 'feitico_que_pensa': op(k, 'chamar feitiço que pensa', 'o próximo feitiço de dano (grau 1 ou 2) fica vivo', 'sem ação')
    for oq, e, pq in _apagaveis(S, f):
        if not pq and oq != 'tocha' and resposta_sabida(S, DE_APAGAR[oq]): out.insert(0, dict(k='fxv_apaga', nome='Apagar ' + oq, ordem='apagar ' + oq + (f" em {e['nome']}" if e else ''), faz='a sombra se desfaz' if oq == 'sombra' else 'um golpe no feitiço vivo', preco='1 ação', pode=True, porque=''))
    return out


@G.em('luta.ato', O)
def _ato(S, f, ac):
    x = f.get('fxv') or {}
    if ac and ac[0] == 'fxv':
        k = ac[1]; t = dict(compasso=('ergue o escudo para bater', 'erguem o escudo para bater'), guarda_trovao=('chega com o escudo estalando', 'chegam com o escudo estalando'), tocha_viva=('cheira a fumaça, e abre os braços', 'cheiram a fumaça, e abrem os braços'),
                            sombra_de_pe=('tem uma sombra que não acompanha a luz', 'têm sombras que não acompanham a luz'), risca_feitico=('levanta um dedo e procura uma palavra no ar', 'levantam um dedo e procuram uma palavra no ar'))
        return t.get(k)
    if ac and ac[0] == 'fxv_apaga': return ('olha para o chão, e não para {a}', 'olham para o chão, e não para {a}')
    if x.get('guarda') and x['guarda'][1]: return (f"mira {{a}} com a lâmina que leva {len(x['guarda'][1])} golpes", f"miram {{a}} com a lâmina que leva {len(x['guarda'][1])} golpes")
    return None


# ---------- a luta fecha ----------
def fim(S):
    if S.get('fxv') is None: return
    for f in S['L']:
        _voa_volta(f)
        if (f.get('fxv') or {}).get('conta') and f['estado'] == 'pe': f['fxv'].pop('conta')      # a luta acabou com a conta aberta: não há mais quem cobre
        if (r := f.pop('fxv_riscados', None)): f['feiticos'] = list(f.get('feiticos') or ()) + [k for k in r if k not in (f.get('feiticos') or ())]
