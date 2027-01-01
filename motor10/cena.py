#!/usr/bin/env python3
"""cena.py: MOTOR 10, A VARIEDADE, área 11, o módulo principal da CENA: o chão que se usa, a Lei do Olho, a beira, o objetivo que não é matar, o que o mundo cobra depois.
O desenho: projeto/etapa_variedade/areas/11_luta.md (§2, §3, §9). As tabelas: tabelas_cena.py. O segredo: tabelas_segredo.CENA. A fala é de `cena_fala`, que este módulo chama pelos
pontos dele (`_F`); a índole e o plano são de `indole`.

NA LUTA tudo vive em S (JSON): S['cena'] as coisas, S['parede'], S['cena_usos'], S['conta'], S['chega'], S['obj'], S['acordo'], S['degrau']. Sem essas chaves nada se rola nem se escreve.
Ordens (gastam ação): mexer COISA [em NOME | para trás] · mexer beira em NOME [puxar] · pular · trabalhar · atravessar · quero OBJETIVO.
Comandos: python3 cena.py lugar | prepara COISA | desce | paga | mestre"""
import sys, functools

import ganchos as G
import tabelas as T
import tabelas_mundo as M
import tabelas_cena as TC

try: import cena_fala
except ModuleNotFoundError as _e:
    if _e.name != 'cena_fala': raise
    cena_fala = None


def _F(nome, *a):
    fn = getattr(cena_fala, nome, None) if cena_fala else None
    return fn(*a) if fn else None


def _L(): import luta; return luta
def _U(): import unica_luta; return unica_luta
def _R(nome, *a): import reacoes; return getattr(reacoes, nome)(*a)
def _E(): import estado; return estado
def _HB(): import habilidade; return habilidade
def _oc(E): return E['mundo'].get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _mod(n):
    try: return __import__(n)
    except ModuleNotFoundError as e:
        if e.name != n: raise


def _voa(S, f): return _L()._no_ar(S, f)
def _grande(f): return bool(f.get('bicho')) and f.get('ocupa', 1) >= 3
def _forte(f): return (f.get('atributos') or {}).get('Força', 0) >= TC.FORCA_LIMPA
def _bicho_puro(f): return bool(f.get('bicho')) and not f.get('povo')


# ==================== AS COISAS DA LUTA ====================
def nova_coisa(k, d):
    """a 12, a 13 ou a 16 põem coisa nova no mesmo formato de tabelas_cena.COISA (o `registra(E)` é do quadro: o nome é outro)"""
    TC.COISA[k] = d


def poe(S, coisas):
    """['braseiro@1', dict(k='lustre', x=2, x2=0, de='B', sabe=True), ...] em S['cena']. O banco e o cenário usam a mesma"""
    lista = S.setdefault('cena', []); S.setdefault('cena_usos', {'A': 0, 'B': 0})
    for c in coisas:
        if isinstance(c, str): k, _, x = c.partition('@'); c = dict(k=k, x=int(x or 1))
        k = c['k']; d = TC.COISA[k]; x = int(c.get('x', 1))
        it = dict(id=len(lista) + 1, k=k, nome=c.get('nome') or d['nome'], x=x, n=d['usos'], est='inteira', sabe=bool(c.get('sabe')), oculta=bool(c.get('oculta')), de=c.get('de'))
        if k == 'lustre': it['x2'] = int(c['x2']) if c.get('x2') is not None else x - 2 if x >= 2 else x + 2
        if k == 'vagoneta': it['desce'] = int(c.get('desce', -1))
        if k == 'porta': it['aguenta'] = d['n']['ferro' if c.get('ferro') else 'madeira']; it['ferro'] = bool(c.get('ferro'))
        if c.get('preparo'): it['preparo'] = c['preparo']
        for q in ('gelo', 'luz', 'sinal'):
            if c.get(q): it[q] = c[q]
        lista.append(it)


def coisa(S, id):
    return next((c for c in S.get('cena') or () if c['id'] == int(id)), None)


def _casas(c):
    k, x = c['k'], c['x']
    if k == 'ponte': return (x, x + 1, x + 2)
    if k == 'atoleiro': return (x, x + 1)
    if k == 'braseiro': return tuple(c.get('casas') or (x,))
    if k == 'vespeiro': return tuple(c.get('casas') or (x - 1, x, x + 1))
    return (x,)


def _viva(S, c): return c['est'] == 'inteira' or c.get('ate', 0) >= S['r']


def na(S, x, k=None):
    """as coisas inteiras (ou ainda ardendo, zumbindo) da casa x"""
    return [c for c in S.get('cena') or () if x in _casas(c) and _viva(S, c) and (k is None or c['k'] == k)]


# ==================== QUEM BARRA ====================
def _do_fogo(f): return 'ardente' in (f.get('tracos') or ()) or any(x[0] == 'fogo' for x in (f.get('ess') or {}).get('veste') or ())


def _que_barra(S, f, nx):
    """PURA. 'parede', a coisa que não deixa f passar de f['x'] a nx (vizinha), ou None. Quem já está em cima da coisa pode SAIR dela"""
    p = S.get('parede') or {}
    if p.get('A') is not None and nx <= p['A'] or p.get('B') is not None and nx >= p['B']: return 'parede'
    a = f['x']
    for c in S.get('cena') or ():
        k, x, est = c['k'], c['x'], c['est']
        if k == 'porta':
            if c.get('tranca') and {a, nx} == {x, x + 1}: return c                      # nem quem voa
            continue
        if _voa(S, f): continue
        if k == 'ponte' and est == 'quebrada' and x <= nx <= x + 2: return c
        if c.get('barra') and nx == x and nx != a and not (_grande(f) or _forte(f)): return c
        if k == 'braseiro' and c.get('ate', 0) >= S['r'] and nx in _casas(c) and nx != a and f.get('bicho') and not _do_fogo(f): return c
        if k == 'altar' and c.get('ate', 0) >= S['r'] and abs(nx - x) <= 1 < abs(a - x) and _L().tem(f, 'sem vida') and c.get('guarda') != f['lado']: return c
    return None


def barrado(S, f, dx):
    q = _que_barra(S, f, f['x'] + dx); return q if isinstance(q, dict) else None


def veda(S, a, b):
    """nem golpe, nem tiro, nem feitiço passa: só a porta trancada"""
    return any(c['k'] == 'porta' and c.get('tranca') and (a['x'] <= c['x']) != (b['x'] <= c['x']) for c in S.get('cena') or ())


def separa(S, a, b):
    """não se alcança andando (a porta trancada, a ponte caída)"""
    return veda(S, a, b) or any(c['k'] == 'ponte' and c['est'] == 'quebrada' and (a['x'] < c['x'] + 1) != (b['x'] < c['x'] + 1) for c in S.get('cena') or ())


def atras(S, e, dx=None):
    """None | 'parede' | 'vao' | a chave da coisa: o que há na casa para onde e seria empurrado (dx None: para trás dele)"""
    dx = dx or -_L().frente(e); q = _que_barra(S, e, e['x'] + dx)
    if q: return q if q == 'parede' else q['k']
    if na(S, e['x'] + dx, 'vao'): return 'vao'
    return next((c['k'] for c in na(S, e['x'] + dx) if c.get('ate', 0) >= S['r']), None)


def tapa(S, f):
    """não há por onde fugir: parede, coisa que barra, ou alguém do outro lado na casa de trás"""
    t = f['x'] - _L().frente(f)
    return (S.get('lugar') or {}).get('sem_saida') == f['lado'] or _que_barra(S, f, t) is not None or any(e['x'] == t for e in _L().inimigos(S, f))


# ==================== A LEI DO OLHO E O PESO (as leis 1 e 2) ====================
ATA = ('preso', 'ancorado', 'enraizado', 'cego', 'confuso')


def _esta(S, f, k): return bool(_R('esta', S, f, k))


def _atento(S, f, ess, mexeu, bicho=True):
    L = _L()
    if f['chao'] or f.get('pende') or f.get('perde_turno') or f.get('atordoado') or L._nao_anda(S, f) or not bicho and f.get('bicho'): return False
    if _F('sem_olho', S, f): return False                                        # quem o insulto cegou
    if S['r'] == 1 and S.get('surpresa') == f['lado'] and not f.get('sono_viu') or any(_esta(S, f, k) for k in ATA): return False
    if ess:
        import essencias
        op = essencias.oposta(ess)
        if any(x[0] == op and x[1] >= 2 for u in ('veste', 'arma') for x in (f.get('ess') or {}).get(u) or ()): return True
    return f['nome'] in S['fila'] or f.get('olho') == S['r'] or f['nome'] in mexeu


def _saida(S, f, casas, de, ate):
    """a casa livre mais próxima fora da área (se há duas, a mais longe de `de`), ou None"""
    L = _L()
    for d in range(1, ate + 1):
        ok = [f['x'] + dx * d for dx in (1, -1) if f['x'] + dx * d not in casas and all(L._livre(S, dict(f, x=f['x'] + dx * i), f['x'] + dx * (i + 1), False) == 'sim' for i in range(d))]
        if ok: return max(ok, key=lambda x: abs(x - (f['x'] if de is None else de)))


def preve(S, casas, de=None, ess=None, mexeu=(), casas_sai=4, bicho=True):
    """PURA: (os pegos, [(quem sai da frente, para onde)]). A tela, o robô e a `pega` leem daqui"""
    casas = set(casas); pegos = []; saem = []
    for f in _L().de_pe(S):
        if f['x'] not in casas: continue
        nx = _saida(S, f, casas, de, casas_sai) if _atento(S, f, ess, mexeu, bicho) else None
        if nx is None: pegos.append(f)
        else: saem.append((f, nx))
    return pegos, saem


def pega(S, casas, de=None, ess=None, mexeu=(), casas_sai=4, bicho=True):
    pegos, saem = preve(S, casas, de, ess, mexeu, casas_sai, bicho); L = _L()
    for f, nx in saem:
        era = f['x']; f['x'] = nx; L.diz(S, f"    {f['nome']} sai da frente"); L._pisou(S, f, era, f['nome'])      # anda por si: a beira não o pega
    return [f for f in pegos if f['estado'] == 'pe']


def teto(e): return TC.TETO_CHEFE if _L()._chefe(e) or e.get('ocupa', 1) >= 3 else TC.TETO_GENTE


def quanto(S, f, e, m, p):
    """pura: o que a coisa tiraria de e"""
    return max(1, int(min(max(m * _U()._medio(S, f, e), p * e['pvmax']), teto(e) * e['pvmax'])))


def peso(S, f, e, m, p, que, queima=False):
    """a lei 2: um dano de cena por corpo por rodada (a conta é a mesma da área 7), com teto"""
    if e['estado'] != 'pe' or S['r'] in (e.get('cena_r'), e.get('el_cena')): return 0
    e['cena_r'] = e['el_cena'] = S['r']
    return _U()._fere(S, f, e, quanto(S, f, e, m, p), que, queima)


# ==================== A BEIRA, O CHÃO E A PAREDE ====================
def _por_si(S, f):
    """ele anda por si (ou um amigo o leva)? outro nome, '' ou nada: foi levado"""
    q = S.get('anda'); o = _L().por_nome(S, q) if q else None
    return bool(o and o['lado'] == f['lado'])


def _fundo(S, c):
    n = TC.FUNDO.get(c['nome'], 2 if c['k'] == 'ponte' else 1)
    if c['nome'] == 'o barranco' and 'chuva' in (S.get('tempo') or ()): n += 1
    return min(3, n)


def _derruba_cena(S, f, e, m=None):
    """vai ao chão quem pode ser derrubado"""
    if e['estado'] == 'pe' and _L()._derruba(S, f, e): e['chao'] = True


def _empurra(S, f, e, dx, n):
    HB = _HB(); L = _L()
    foi = HB._desliza(S, e, dx, n) if L._derruba(S, f, e) and not L._agarrado(S, e) else 0
    HB._bateu(S, f, e, dx, n, foi); return foi


def _tira(S, f, estado, txt=None, golpe=False, quite=False):
    """a única porta de saída da área é `indole.tira`; sem a índole (cópia sem a parte 2), o mesmo efeito, curto"""
    I = _mod('indole')
    if I and hasattr(I, 'tira'): return I.tira(S, f, estado, txt, golpe, quite)
    L = _L()
    if f['estado'] != 'pe' or S['fim']: return False
    f['estado'] = estado; f.pop('pende', None)
    if quite: f['quite'] = True
    t = txt or f"{f['nome']} " + dict(rendido='SE RENDE', saiu='sai da luta', fugiu='FOGE')[estado]
    L.diz(S, '  ' + t); L._para(S, f, t); L._fim(S); return True


def _despenca(S, f, fundo, por_querer=False):
    """a queda da beira (fora do teto da lei 2: a única)"""
    L = _L(); f.pop('pende', None); q = int(f['pvmax'] * TC.COISA['vao']['n']['fundo'][str(fundo)]); f['pv'] -= q; S['dano_r'] += q / f['pvmax']; f['caiu_em'] = fundo
    if f.get('funda') is None: f['funda'] = 0
    if f['pv'] <= 0 and not L._salva(S, f): L.diz(S, f"  {f['nome']} despenca, e não se levanta"); L._cai(S, f, 0); return
    _tira(S, f, 'saiu', f"{f['nome']} " + ('salta' if por_querer else 'despenca') + f" e some lá embaixo (−{q} de PV)")


def _pendura(S, f, c):
    """na beira, ou na ponta da ponte que caiu: não age, e alguém decide"""
    L = _L(); f['pende'] = [S['r'], c['id']]; f['reac'] = 0; L.diz(S, f"    {f['nome']} fica pendurado n{c['nome']}")
    L._para(S, f, f"{f['nome']} está pendurado n{c['nome']} (`mexer beira em {f['nome']}` iça; com `puxar`, é um deles que sai rendido)")


def _fogo_em(S, casas):
    a = (S.get('el') or {}).get('acesa') or {}
    return any(a.get(str(x), -1) >= S['r'] for x in casas) or any(o['x'] in casas and (any(x[2] == 'fogo' for x in o.get('filetes') or ()) or any(x[0] == 'fogo' for x in (o.get('ess') or {}).get('arma') or ()))
                                                               for o in _L().de_pe(S))


def _solta_estado(S, f, e, k, rod, de):
    if not _R('toca', S, f, e, {'encharcado': 'água'}.get(k, 'terra')): _R('poe', S, e, k, rod, de)


@G.em('luta.barra', 40)
def _barra(S, f, nx):
    if S.get('duelo') or not (S.get('cena') or S.get('parede')): return False
    return _que_barra(S, f, nx) is not None


@G.em('luta.pisou', 40)
def _pisou(S, f, de):
    if S.get('duelo') or not S.get('cena'): return False
    L = _L(); por_si = _por_si(S, f)
    if por_si:
        a = f.get('cena_andou') or [0, 0]
        f['cena_andou'] = [S['r'], (a[1] if a[0] == S['r'] else 0) + abs(f['x'] - de)]
    if _voa(S, f): return False
    para = False
    for c in list(S['cena']):
        k = c['k']
        if f['x'] not in _casas(c) or f['estado'] != 'pe': continue
        if c.get('barra') and (_grande(f) or _forte(f)): c['barra'] = False; L.diz(S, f"    {f['nome']} passa por cima e limpa o caminho")
        if k == 'lustre' and c.get('destroco'):
            L.diz(S, f"    os destroços seguram o passo de {f['nome']}"); para = True
        if c['oculta'] and not c.get('visto'): c['visto'] = True; L.diz(S, f"    há {TC.COISA[k]['nome']} na casa {c['x']}")
        if k == 'vao' and not por_si and c['est'] == 'inteira' and not f.get('pende'):
            if _bicho_puro(f): _despenca(S, f, _fundo(S, c)); return True
            _pendura(S, f, c); return True
        if k == 'atoleiro' and not f.get('uma_atoleiro'):
            placa = any(p.get('material') == 'placa' and L.inteiro(S, p['item']) for p in f['partes'].values())
            leve = not any(p.get('material') in ('malha', 'placa') for p in f['partes'].values()) and (f.get('atributos') or {}).get('Agilidade', 0) >= 40
            if placa or _grande(f) or (f.get('carga_n') or 0) > 0: f['uma_atoleiro'] = True; _solta_estado(S, f, f, 'preso', 1, 'o lamaçal'); para = True
            elif not leve and not _bicho_puro(f): f['uma_atoleiro'] = True; _solta_estado(S, f, f, 'lento', 1, 'o lamaçal'); para = True
        if k == 'agua' and c['est'] == 'inteira' and not f.get('uma_agua') and not por_si:
            f['uma_agua'] = True
            placa = any(p.get('material') == 'placa' for p in f['partes'].values())
            if c.get('gelo'):
                if placa or _grande(f): _solta_estado(S, f, f, 'preso', 1, 'o gelo'); _solta_estado(S, f, f, 'encharcado', 3, 'a água'); para = True
            else:
                _solta_estado(S, f, f, 'encharcado', 3, 'a água')
                if placa: f['chao'] = True; L.diz(S, f"    {f['nome']} vai ao fundo de placa e cai")
                para = True
    return para


@G.em('luta.bateu', 40)
def _bateu(S, a, e, casas, dx):
    if S.get('duelo') or not (S.get('cena') or S.get('parede')): return
    L = _L(); q = _que_barra(S, e, e['x'] + dx)
    if q:
        nome = 'a parede' if q == 'parede' else q['nome']
        peso(S, a, e, TC.BATE * min(2, casas), 0, f"{e['nome']} bate contra {nome}")
    else:
        o = next((o for o in L.de_pe(S) if o is not e and o['x'] == e['x'] + dx), None)
        if o: o['reac'] = 0; e['reac'] = 0; L.diz(S, f"    {e['nome']} esbarra em {o['nome']}: os dois perdem a reação")


def _parede(S):
    lg = S.get('lugar') or {}
    l = lg.get('sem_saida')
    if l not in ('A', 'B') or S.get('parede') or not (S.get('cena') or S.get('mundo')): return
    xs = [f['x'] for f in _L().de_pe(S, l)]
    if xs: S['parede'] = {l: min(xs) - 2 if l == 'A' else max(xs) + 2}


# ==================== O QUE CADA COISA FAZ (os dezesseis usos) ====================
def _eu_mexi(f): return (f['nome'],)


def _usa_braseiro(S, f, c, dx, alvo):
    L = _L(); el = _mod('elementos'); c['casas'] = [c['x'], c['x'] + dx]; c['ate'] = S['r'] + TC.COISA['braseiro']['n']['dura'] - 1
    for casa in c['casas']:
        if el: el.acende(S, casa, 3)
    L.diz(S, f"  {f['nome']} vira {c['nome']}: brasa pelo chão")
    for o in L.de_pe(S):
        if o['x'] in c['casas'] and o is not f and not _voa(S, o) and 'ardente' not in (o.get('tracos') or ()):
            o['el_fogo'] = S['r']; q = max(1, int(o['pvmax'] * TC.COISA['braseiro']['n']['queima'])); L._filete(S, o, q, 2, 'fogo', soma=False); L.diz(S, f"    {o['nome']} pega fogo ({q} por rodada)"); _R('toca', S, f, o, 'fogo')


def _usa_lustre(S, f, c, dx, alvo):
    L = _L(); n = TC.COISA['lustre']['n']
    if abs(f['x'] - c['x2']) > 1:                                               # de longe: o tiro na corda
        w = L.arma_de(S, f); t = rola2() + int(w.get('acerto', 0))
        L.diz(S, f"  {f['nome']} atira na corda ({t} contra {n['cd']})")
        if t < n['cd']: return
    L.diz(S, f"  {f['nome']} corta a corda: {c['nome']} desce")
    for e in pega(S, _casas_uso(S, c, dx), ess='peso', mexeu=_eu_mexi(f), bicho=False):
        peso(S, f, e, n['m'], n['p'], f"{c['nome']} cai em cima"); _derruba_cena(S, f, e)
    c['destroco'] = True
    if c.get('luz') and 'escuro' not in S['tempo']: S['tempo'].append('escuro'); L.diz(S, '    a luz era aquela: fica escuro')


def _usa_estante(S, f, c, dx, alvo):
    L = _L(); c['x'] += dx; L.diz(S, f"  {f['nome']} empurra: {c['nome']} tomba na casa {c['x']}")
    n = TC.COISA['estante']['n']
    for e in pega(S, [c['x']], de=f['x'], ess='terra', mexeu=_eu_mexi(f)):
        peso(S, f, e, n['m'], n['p'], f"{c['nome']} tomba em cima")
        _solta_estado(S, f, e, 'preso', TC.COISA['estante']['n']['preso'], c['nome'])
    c['barra'] = True


def _usa_farinha(S, f, c, dx, alvo):
    L = _L(); R = _mod('reacoes'); R.nevoa(S, c['x'], 1, 2); c['ate'] = S['r'] + 1; c['po'] = f['nome']
    L.diz(S, f"  {f['nome']} rasga {c['nome']}: o ar fica cheio")
    if _fogo_em(S, _casas_po(c)): _estoura(S, c); return
    for e in pega(S, list(_casas_po(c)), ess=ESS_USO['farinha'], mexeu=_eu_mexi(f)):
        if e['lado'] != f['lado']: _R('poe', S, e, 'cego', TC.COISA['farinha']['n']['rod'], 'o pó')


def _casas_po(c): return (c['x'] - 1, c['x'], c['x'] + 1)


def _estoura(S, c):
    L = _L(); c['est'] = 'quebrada'; c['ate'] = 0; n = TC.COISA['farinha']['n']
    f = L.por_nome(S, c.get('po') or '') or next(iter(L.de_pe(S)), None)
    if not f: return
    L.diz(S, '  O PÓ ESTOURA')
    for e in [e for e in L.de_pe(S) if e['x'] in _casas_po(c)]:
        peso(S, f, e, n['m'], n['p'], 'o estouro do pó', queima=True)


def _usa_fole(S, f, c, dx, alvo):
    L = _L(); n = TC.COISA['fole']['n']; casas = _casas_uso(S, c, dx); forja = any(x['k'] == 'braseiro' and x.get('ate', 0) >= S['r'] for x in S['cena']) or (S.get('el') or {}).get('chao') == 'oficina'
    L.diz(S, f"  {f['nome']} abre {c['nome']}: a cinza voa")
    for e in pega(S, casas, ess=ESS_USO['fole'], mexeu=_eu_mexi(f)):
        if e is f: continue
        peso(S, f, e, n['m'], n['p'], 'a cinza quente', queima=True)
        if e['estado'] != 'pe': continue
        if forja: L._filete(S, e, max(1, int(e['pvmax'] * .03)), 2, 'fogo', soma=False)
        _R('poe', S, e, 'cego', n['rod'], 'a cinza')
    for x in S['cena']:
        if x['k'] == 'braseiro' and x.get('casas'): x['casas'] = [y + 2 * dx for y in x['casas']]
    if S.get('rx_nevoa'): S['rx_nevoa'][0] += 2 * dx


def _usa_sino(S, f, c, dx, alvo):
    L = _L(); s = S.get('sino') or {}; L.diz(S, f"  {f['nome']} toca {c['nome']}")
    for o in L.de_pe(S):
        if o.get('bicho') or L.tem(o, 'sem vida') and abs(o['x'] - c['x']) <= 4: o['reac'] = 0
    t = s.get('t')
    if t == 'guarda': chama(S, 'guarda', 1, 2 if s.get('n', 0) >= 30 else TC.COISA['sino']['n']['guarda'], 'guarda', s.get('n'))
    elif t == 'reserva' and (S.get('reserva') or {}).get(f['lado']):
        chama(S, f['lado'], min(2, S['reserva'][f['lado']]), 3, 'reforço', s.get('nivel'))
    elif t == 'olham': S['testemunhas'] = True; L.diz(S, '    lanternas se acendem: gente da terra, olhando')
    elif t == 'alarme': S['alarme'] = (S.get('alarme') or 0) + 2
    else: L.diz(S, '    ninguém responde')


def _usa_esteio(S, f, c, dx, alvo):
    L = _L(); x = c['x']; n = TC.COISA['esteio']['n']
    L.diz(S, f"  {f['nome']} derruba {c['nome']}: o teto vem")
    for e in pega(S, [x - 1, x, x + 1], ess='terra', mexeu=_eu_mexi(f), casas_sai=2):
        peso(S, f, e, n['m'], n['p'], 'o teto cai'); _solta_estado(S, f, e, 'preso', 1, 'o entulho')
    c['barra'] = True


def _usa_mula(S, f, c, dx, alvo):
    L = _L(); x = c['x']; L.diz(S, f"  {f['nome']} espanta {c['nome']}")
    for i in range(1, 9):
        for e in pega(S, [x + dx * i], mexeu=_eu_mexi(f)):
            if e is not f: peso(S, f, e, TC.COISA['mula']['n']['m'], TC.COISA['mula']['n']['p'], 'o coice'); _derruba_cena(S, f, e); L.diz(S, f"    {e['nome']} vai ao chão")
    mo = (S.get('ind') or {}).get('mo')
    if mo in ('fome', 'divida', 'soldo') and S.get('ind'):
        lado = L.outro(f['lado']); G_ = sorted(L.de_pe(S, lado), key=lambda o: (o.get('vontade_b', 0) + o.get('coragem', 0), o['nome']))
        for o in G_[:len(G_) // 2]:
            k = (o.get('ind') or {}).get('k')
            if k == 'cao' or o.get('controla'): continue
            if k != 'sem_nada' and rola2() + o.get('vontade_b', 0) + o.get('coragem', 0) >= TC.COISA['mula']['n']['cd']: continue
            _tira(S, o, 'saiu', f"{o['nome']} corre atrás da carga")


def _usa_vespeiro(S, f, c, dx, alvo):
    L = _L(); n = TC.COISA['vespeiro']['n']; c['casas'] = [c['x'] - 1, c['x'], c['x'] + 1]; c['ate'] = S['r'] + n['rod'] - 1; c['poupa'] = f['lado']; L.diz(S, f"  {f['nome']} derruba {c['nome']}: o ar zumbe")
    for e in [e for e in L.de_pe(S) if e['x'] in c['casas'] and _picavel(S, c, e)][:n['bocas']]:
        e['reac'] = 0; L._filete(S, e, max(1, int(e['pvmax'] * n['pica'])), 2, 'veneno', soma=False); L.diz(S, f"    o enxame pica {e['nome']}")


def _picavel(S, c, e): return e['lado'] != c.get('poupa') and not _L().tem(e, 'sem vida')


def _no_enxame(S, f):
    return any(c['k'] == 'vespeiro' and c.get('ate', 0) >= S['r'] and f['x'] in _casas(c) and _picavel(S, c, f) for c in S.get('cena') or ())


def _usa_altar(S, f, c, dx, alvo):
    c['guarda'] = f['lado']; c['quem'] = f['nome']; c['casa_q'] = f['x']; c['ate'] = S['r'] + TC.COISA['altar']['n']['rod'] - 1
    _L().diz(S, f"  {f['nome']} põe a mão n{c['nome']}")


def _corre(S, c): return [c['x'] + c['desce'] * i for i in range(1, TC.COISA['vagoneta']['n']['casas'] + 1)]


def _usa_vagoneta(S, f, c, dx, alvo):
    L = _L(); n = TC.COISA['vagoneta']['n']; L.diz(S, f"  {f['nome']} tira o calço: {c['nome']} corre")
    for casa in _corre(S, c):
        p = pega(S, [casa], ess='peso', mexeu=_eu_mexi(f))
        p = [e for e in p if e is not f]
        if p:
            e = p[0]; meio = _grande(e)
            peso(S, f, e, n['m'] * (.5 if meio else 1), n['p'] * (.5 if meio else 1), f"{c['nome']} acha {e['nome']}")
            c['x'] = casa; c['barra'] = True
            if not meio and e['estado'] == 'pe': _empurra(S, f, e, c['desce'], n['empurra'])      # vale a parede, a beira, a brasa
            if not meio and e['estado'] == 'pe' and not e.get('pende'): _derruba_cena(S, f, e)
            return


def _balde(S, f, c, dx, alvo):
    L = _L(); e = alvo or f; el = _mod('elementos')
    L.diz(S, f"  {f['nome']} joga água" + (f" em {e['nome']}" if e is not f else ''))
    if not _R('toca', S, f, e, 'água'): _R('poe', S, e, 'encharcado', TC.COISA['agua']['n']['rod'], 'a água')
    e['filetes'] = [x for x in e.get('filetes') or () if x[2] != 'fogo']; e.pop('queimando', None)
    a = getattr(el, '_apaga', None)
    if a and S.get('el') is not None: a(S, e['x'], 1)
    for x in S['cena']:
        if x['k'] in ('braseiro', 'farinha') and abs(x['x'] - e['x']) <= 1 and x.get('ate'): x['ate'] = 0


USA = {'braseiro': _usa_braseiro, 'lustre': _usa_lustre, 'estante': _usa_estante, 'farinha': _usa_farinha, 'fole': _usa_fole, 'sino': _usa_sino, 'esteio': _usa_esteio, 'mula': _usa_mula,
       'vespeiro': _usa_vespeiro, 'altar': _usa_altar, 'vagoneta': _usa_vagoneta, 'agua': _balde}


def _anota_uso(S, f, c, gasta=True):
    if gasta and c['k'] != 'porta':
        c['n'] -= 1
        if c['n'] <= 0: c['est'] = 'usada'
        u = S.setdefault('cena_usos', {'A': 0, 'B': 0}); u[f['lado']] = u.get(f['lado'], 0) + 1
    if c['k'] in TC.CONTA: S.setdefault('conta_cena', []).append([c['k'], f['nome'], c['id']])
    v = S.setdefault('sabe_cena', [])
    if c['k'] not in v: v.append(c['k'])
    c['visto'] = True


def _precisa(S, f, c):
    if c['k'] == 'ponte': return 2      # as duas ações, sempre
    if c['k'] == 'esteio': return 1 if _forte(f) or _L().arma_de(S, f).get('golpe') == 'impacto' else 2
    return 1


def _corta_ponte(S, f, c):
    L = _L(); c['est'] = 'quebrada'; c['ate'] = 0; _anota_uso(S, f, c, False); S['cena_usos'][f['lado']] = S['cena_usos'].get(f['lado'], 0) + 1
    L.diz(S, f"  A CORDA ARREBENTA: {c['nome']} cai"); L._para(S, f, f"{c['nome']} caiu")
    pegos = [e for e in pega(S, _casas(c), mexeu=_eu_mexi(f)) if not _voa(S, e)]; meio = c['x'] + 1
    pegos.sort(key=lambda e: (abs(e['x'] - meio), e['nome']))      # o do meio vai com a ponte; os outros se jogam na ponta e perdem a reação
    for i, e in enumerate(pegos):
        if _bicho_puro(e): _despenca(S, e, _fundo(S, c)); continue
        pontas = sorted((c['x'] - 1, c['x'] + 3), key=lambda x: (abs(x - e['x']), (x - e['x']) * _L().frente(e)))
        e['x'] = next((x for x in pontas if _que_barra(S, dict(e, x=x - (1 if x > c['x'] else -1)), x) is None), pontas[0])
        if not i: _pendura(S, e, c)
        else: e['reac'] = 0; L.diz(S, f"    {e['nome']} se joga na ponta")


def _porta(S, f, c):
    L = _L(); x = c['x']; t = c.get('tranca'); dentro = f['x'] <= x
    if not t:
        c['tranca'] = [f['nome'], f['lado'], dentro]; c['dano'] = 0; _anota_uso(S, f, c, False); u = S.setdefault('cena_usos', {'A': 0, 'B': 0}); u[f['lado']] = u.get(f['lado'], 0) + 1; L.diz(S, f"  {f['nome']} tranca {c['nome']}"); L._para(S, f, f"{c['nome']} está trancada")
    elif t[1] == f['lado'] and dentro == t[2]:
        c['tranca'] = None; L.diz(S, f"  {f['nome']} abre {c['nome']}")
    else: _bate_porta(S, f, c, 2 if L.arma_de(S, f).get('golpe') == 'impacto' else 1)


def _bate_porta(S, f, c, q):
    """um golpe na porta trancada; cada um encostado do lado de dentro segura 1 a mais"""
    L = _L(); t = c.get('tranca')
    if not t: return
    c['dano'] = c.get('dano', 0) + q
    encosta = sum(1 for o in L.de_pe(S, t[1]) if o['x'] == (c['x'] if t[2] else c['x'] + 1))
    if c['dano'] >= c['aguenta'] + encosta:
        c['tranca'] = None; c['est'] = 'quebrada'; _anota_uso(S, f, c, False); L.diz(S, f"  {c['nome']} ARREBENTA"); L._para(S, f, f"{c['nome']} arrebentou")
    else: L.diz(S, f"    {c['nome']} range ({c['dano']}/{c['aguenta'] + encosta})")


def _usavel(S, c):
    if c['k'] == 'porta': return c['est'] == 'inteira'
    if c['k'] in ('vao', 'atoleiro'): return False
    return c['est'] == 'inteira' and c['n'] > 0


def mexe(S, f, id, dx=None, alvo=None, longe=False):
    """faz o uso (sem gastar ação; longe=True: sem conferir a distância). Devolve True se fez"""
    c = coisa(S, id)
    if not c or not _usavel(S, c) or f['estado'] != 'pe': return False
    if not longe and not _ao_alcance(S, f, c): return False
    dx = dx or _L().frente(f); k = c['k']
    if k == 'porta': _porta(S, f, c)
    elif k == 'ponte': _corta_ponte(S, f, c)
    else:
        _anota_uso(S, f, c)
        USA[k](S, f, c, dx, alvo)
    _L()._fim(S)
    return True


def _ponto(c): return c['x2'] if c['k'] == 'lustre' else c['x']


def _ao_alcance(S, f, c):
    d = abs(f['x'] - _ponto(c))
    if c['k'] == 'porta': return f['x'] in (c['x'] - 1, c['x'], c['x'] + 1, c['x'] + 2)
    if c['k'] == 'ponte': return c['x'] - 1 <= f['x'] <= c['x'] + 3
    if c['k'] == 'lustre' and _L().arma_de(S, f).get('distancia') and d <= TC.COISA['lustre']['n']['tiro']: return True
    return d <= (2 if c['k'] in OFENSIVAS else 1)      # o que se joga em alguém se alcança a duas casas: um passo de lado, o braço, o cabo da arma


# ==================== O ROBÔ ====================
def _casas_uso(S, c, dx):
    k, x = c['k'], c['x']
    if k == 'braseiro': return [x, x + dx]
    if k == 'lustre': return [x - 1, x, x + 1]
    if k == 'estante': return [x + dx]
    if k == 'fole': return [x + dx, x + 2 * dx]
    if k == 'vagoneta': return _corre(S, c)
    if k in ('esteio', 'vespeiro'): return [x - 1, x, x + 1]
    if k == 'mula': return [x + dx * i for i in range(1, 9)]
    if k == 'farinha': return [x - 1, x, x + 1]
    return [x]


OFENSIVAS = ('braseiro', 'lustre', 'estante', 'farinha', 'fole', 'esteio', 'mula', 'vagoneta', 'vespeiro')
ESS_USO = {'lustre': 'peso', 'estante': 'terra', 'fole': 'vento', 'farinha': 'vento', 'esteio': 'terra', 'vagoneta': 'peso'}      # a essência de cada uso: a oposta deixa atento (a prévia, o robô e o uso leem daqui)


def _atingidos(S, f, c, casas):
    """PURA: (quem o uso pega, [(quem sai da frente, para onde)]); a tela e o robô leem a mesma conta"""
    k = c['k']
    if k == 'vespeiro': return [e for e in _L().de_pe(S) if e['x'] in casas and _picavel(S, dict(c, poupa=f['lado']), e)][:TC.COISA[k]['n']['bocas']], []
    if k == 'braseiro' or k == 'farinha' and _fogo_em(S, casas): return [e for e in _L().de_pe(S) if e['x'] in casas and e is not f], []
    pegos, saem = preve(S, casas, de=f['x'] if k == 'estante' else None, ess=ESS_USO.get(k), mexeu=_eu_mexi(f), casas_sai=2 if k == 'esteio' else 4, bicho=k != 'lustre')
    if k == 'farinha': pegos = [e for e in pegos if e['lado'] != f['lado']]
    return pegos, saem


def _perdendo(S, f):
    """o lado dele tem menos gente de pé, ou a mesma e bem mais ferida"""
    L = _L(); m, d = L.de_pe(S, f['lado']), L.inimigos(S, f); v = lambda X: sum(o['pv'] / o['pvmax'] for o in X)
    return len(m) < len(d) or len(m) == len(d) and v(m) < .7 * v(d)


def _serve(S, f, c):
    """o que rendem as que não ferem: a ponte, a porta, o sino, o altar, a água (pura; em golpes médios, como o `_ganho`)"""
    L = _L(); k = c['k']; m, d = [o for o in L.de_pe(S, f['lado']) if o is not f], L.inimigos(S, f)
    if k == 'ponte':
        if any(o['x'] in _casas(c) for o in m + [f]): return 0
        em = [e for e in d if e['x'] in _casas(c)]; do_outro = [e for e in d if e not in em and (e['x'] < c['x']) != (f['x'] < c['x'])]
        return 1.1 * len(em) if em else .8 if len(do_outro) == len(d) and _perdendo(S, f) and all((o['x'] < c['x']) == (f['x'] < c['x']) for o in m) else 0      # derruba quem está em cima; ou, perdendo, põe o vão entre os dois
    if k == 'porta':                                                            # trancada, deixa do lado de cá menos deles do que dos seus
        if c.get('tranca') or f['x'] not in (c['x'], c['x'] + 1): return 0
        cá = lambda o: (o['x'] <= c['x']) == (f['x'] <= c['x'])
        dentro = [e for e in d if cá(e)]
        return 1.0 if all(cá(o) for o in m) and len(dentro) < len(d) and (dentro and len(dentro) <= len(m) + 1 and len(d) > len(m) or not dentro and _perdendo(S, f)) else 0
    if k == 'sino':
        s = S.get('sino') or {}
        if s.get('t') == 'reserva': return 1.0 if (S.get('reserva') or {}).get(f['lado']) else 0
        if s.get('t') == 'guarda': return 1.0 if _perdendo(S, f) else 0
        return .7 if s.get('t') == 'alarme' and f['lado'] == 'B' and _perdendo(S, f) else 0
    if k == 'altar': return 1.0 if m and f['pv'] < .4 * f['pvmax'] and len(d) >= 1 and not L.tem(f, 'sem vida') else 0
    if k == 'agua': return 1.0 if any(x[2] == 'fogo' for x in f.get('filetes') or ()) else 0
    return 0


def _ganho(S, f, c, dx):
    """o que o uso rende, em golpes médios: os inimigos pegos menos 1,2 dos amigos (pura, sem dado)"""
    L = _L(); U = _U(); k = c['k']; n = TC.COISA[k]['n']
    if k in ('sino', 'altar', 'agua', 'porta', 'ponte', 'vao', 'atoleiro'): return _serve(S, f, c)
    casas = _casas_uso(S, c, dx)
    if k == 'vagoneta':      # ela para no primeiro corpo: só o que está antes dele corre risco
        perto = min((abs(e['x'] - c['x']) for e in L.de_pe(S) if e['x'] in casas and e['lado'] != f['lado']), default=0); casas = [x for x in casas if abs(x - c['x']) <= perto]
    if k in ('fole', 'mula', 'estante', 'braseiro', 'vagoneta') and any(o['x'] in casas and o is not f and o['lado'] == f['lado'] for o in L.de_pe(S)): return 0      # o robô não faz isso com os seus na frente
    fogo = k == 'farinha' and _fogo_em(S, casas)
    pegos, _ = _atingidos(S, f, c, casas)
    if k == 'vagoneta' and pegos: pegos = [min(pegos, key=lambda e: abs(e['x'] - c['x']))]
    g = 0.0
    for e in pegos:
        if e is f: continue
        med = max(1.0, U._medio(S, f, e))
        v = .8 if k == 'farinha' and not fogo else quanto(S, f, e, n['m'], n['p']) / med if 'm' in n else e['pvmax'] * 2 * n['queima'] / med if k == 'braseiro' else 1.1
        if k in ('lustre', 'esteio', 'fole'): v += .5
        g += v if e['lado'] != f['lado'] else -1.2 * v
    return g


def usa_robo(S, f, forca=False):
    """('cena', id, 'usa', dx) ou None. forca: o plano `chao` e o bando no ponto que escolheu"""
    if not S.get('cena') or f.get('bicho') or f.get('guardado') or f.get('pende'): return None
    ja = (S.get('cena_usos') or {}).get(f['lado'], 0)
    melhor = None
    for c in S['cena']:
        if c['k'] == 'ponte' and f.get('cortou') == S['r']: continue
        meu = c.get('de') == f['lado']
        if ja >= (2 if forca else 1) or not _usavel(S, c) or c['oculta'] and not (c.get('visto') or meu): continue
        if not _ao_alcance(S, f, c): continue
        for dx in (_L().frente(f), -_L().frente(f)):
            g = _ganho(S, f, c, dx)
            corte = .5 if (meu or forca) and S['r'] <= 2 else TC.PODA_ROBO
            if g > corte and (melhor is None or g > melhor[0]): melhor = (g, c['id'], dx)
    if melhor: return ('cena', melhor[1], 'usa', melhor[2])
    return None


def _guardado_no_altar(S, f):
    """quem está com a mão na pedra e ferido fica ali: golpear acaba com a guarda"""
    return any(c['k'] == 'altar' and c.get('quem') == f['nome'] and c.get('ate', 0) >= S['r'] for c in S.get('cena') or ())


def _desbloqueia(S, f):
    """quem não tem em quem bater e tem uma coisa no caminho: bate na porta, limpa a estante, ou espera (sem isto a luta para em impasse)"""
    L = _L(); I = L.inimigos(S, f)
    if not I or f['chao'] or f['fol'] <= 0 or f.get('pende') or L._agarrado(S, f): return None
    if any(not veda(S, f, x[0]) for x in L.alvos(S, f, L.arma_de(S, f))): return None
    e = min(I, key=lambda e: L.dist(f, e)); c = barrado(S, f, 1 if e['x'] > f['x'] else -1)
    if not c: return None
    if c.get('tranca'): return ('cena', c['id'], 'usa', None)
    return ('cena', c['id'], 'limpa', None) if c.get('barra') else ('espera',)


# ==================== O SINO, O REFORÇO, O ACORDO ====================
def chama(S, lado, n, em, quem='', nivel=None):
    """reforço: entra em `em` rodadas. O dado e a conta do lugar são de quem chama"""
    S.setdefault('chega', []).append(dict(lado=lado, n=int(n), r=S['r'] + int(em), quem=quem, nivel=nivel))
    _L().diz(S, f"    ouve-se: vem gente em {em} rodadas")


def acordo(S, k, txt):
    """a luta que acaba sem dono do campo (não há saque: viagem.acerta lê S['acordo'])"""
    if S['fim']: return
    S['acordo'] = k; S['fim'] = 'impasse'; _L().diz(S, '  ' + txt)


def _entra_gente(S, lado, nivel, quem):
    from pessoas import padrao, veste, ficha
    L = _L(); n = 1 + max([int(o['nome'].rsplit(' ', 1)[1]) for o in S['L'] if o['nome'].startswith(quem + ' ') and o['nome'].rsplit(' ', 1)[1].isdigit()] or [0])
    p = veste(padrao(f'{quem} {n}', max(1, int(nivel or 3)), molde='guerreiro'), arma=('lança', T.CATS[0]), armadura=('couro', T.CATS[0]))
    f = ficha(p); meus = [o['x'] for o in L.de_pe(S, lado)] or [0 if lado == 'A' else 3]
    x = min(meus) - 1 if lado == 'A' else max(meus) + 1
    if (S.get('parede') or {}).get(lado) == x: x += 1 if lado == 'A' else -1                 # a parede está ali: entra encostado
    f['lado'] = lado; L._entra(S, f, lado, x); L.diz(S, f"  {f['nome']} chega")


def _chegam(S):
    L = _L(); resta = []
    for c in S.get('chega') or []:
        if S['r'] < c['r']: resta.append(c); continue
        if c['quem'] == 'guarda': acordo(S, 'guarda', 'A guarda entra com as lanças baixas: a luta para'); continue
        ref = (S.get('reserva') or {}).get(c['lado']) or 0
        n = min(c['n'], ref)      # ninguém nasce do nada: sem conta no lugar, não vem ninguém
        if not n: L.diz(S, '    ninguém vem'); continue
        for _ in range(n):
            _entra_gente(S, c['lado'], c['nivel'] or max((o.get('nivel', 3) for o in L.de_pe(S, c['lado'])), default=3), 'reforço')
        S['reserva'][c['lado']] = ref - n
    if S.get('chega') is not None: S['chega'] = resta


# ==================== A CONTA DA CHANCE (2d20 que explodem) ====================
@functools.lru_cache(None)
def chance2(p):
    """a chance exata de 2d20, cada um explodindo no 20 (soma e rola de novo), darem p ou mais"""
    u = {20 * n + v: (1 / 20) ** (n + 1) for n in range(6) for v in range(1, 20)}; t = {}
    for a, x in u.items():
        for b, y in u.items(): t[a + b] = t.get(a + b, 0) + x * y
    return sum(x for k, x in t.items() if k >= p)


def rola2():
    L = _L(); return sum(L.d20x()) + sum(L.d20x())


def degrau(S): return S.get('degrau', 9)


# ==================== O OBJETIVO QUE NÃO É MATAR ====================
def quer(S, k, lado='A', **mais):
    L = _L()
    if isinstance(k, dict): mais = {**k, **mais}; k = mais.pop('k'); lado = mais.pop('lado', lado)
    o = dict(k=k, lado=lado, fim=None, p=0, rod=0, r0=S['r'], **mais)
    if k == 'segurar' and o.get('linha') is None: o['linha'] = min((f['x'] for f in L.de_pe(S, lado)), default=0) if lado == 'A' else max((f['x'] for f in L.de_pe(S, lado)), default=0)
    if k == 'tirar': o.setdefault('casa0', min((f['x'] for f in L.de_pe(S, lado)), default=0))
    S['obj'] = o


def nao_quer(S, k):
    """por que não se pode trocar para este objetivo, ou None: o que se perdeu não volta, e o que a cena pôs em jogo não se desfaz por querer outra coisa"""
    o = S.get('obj') or {}
    if k in (S.get('obj_perdeu') or ()): return f"{TC.OBJ[k]['nome']}: isso já se perdeu nesta luta"
    if o.get('k') in ('toque', 'guardar') and not o.get('fim') and k != o['k']: return f"aqui a hora já escolheu: {TC.OBJ[o['k']]['nome']}"


def _perdeu(S, o, txt=''):
    o['fim'] = 'perdeu'; v = S.setdefault('obj_perdeu', [])
    if o['k'] not in v: v.append(o['k'])
    if txt: _L().diz(S, '  ' + txt)


def _cumpriu(S, o, txt):
    """o campo é seu se menos da metade deles ainda está de pé; com mais do que isso, cumprir não vence ninguém: a luta segue"""
    L = _L(); lado = L.outro(o['lado']); o['fim'] = 'feito'; L.diz(S, '  ' + txt)
    if 2 * len(L.de_pe(S, lado)) < sum(1 for f in S['L'] if f['lado'] == lado): S['fim'] = o['lado']; return True


def atras_da_linha(o, e): return (e['x'] - o['linha']) * (1 if o['lado'] == 'A' else -1) < 0


def _forca_linha(S, f, o):
    """quem quer passar de quem segura: os que sobram na frente correm (a mesma corrida do `atravessar`, uma por rodada, com o golpe de quem está colado)"""
    L = _L()
    if atras_da_linha(o, f) or f.get('atravessou') == S['r'] or f.get('acuado') or L._nao_anda(S, f): return None
    if S['r'] < TC.OBJ_FORCA or min((L.dist(f, e) for e in L.inimigos(S, f)), default=99) > 1: return None
    vez = max((x for x in L.de_pe(S, f['lado']) if not x.get('guardado')), key=lambda x: (x['pv'] / x['pvmax'], x['nome']))
    return ('cena', 'atravessa') if vez is f or any(atras_da_linha(o, x) for x in L.de_pe(S, f['lado'])) else None


def _cabe(S):
    """o que a tela oferece: até 2, além de vencer"""
    out = []
    tipo = (S.get('cena_lid') or [None, None])[1]
    out += [k for k in S.get('obj_cabe') or () if k not in out]      # o que o mundo pôs à mão nesta luta
    if tipo in (None, 'estrada', 'mina', 'cripta', 'ruína', 'toca', 'castelo', 'floresta', 'serra'): out.append('passar')
    if (S.get('lugar') or {}).get('largura') or any(c['k'] in ('porta', 'ponte') and c['est'] == 'inteira' for c in S.get('cena') or ()) or tipo == 'quintal': out.append('segurar')
    return out


def _obj_alvo(S, o):
    return next((f for f in S['L'] if f['nome'] == o.get('quem')), None)


def _objetivo(S):
    """no fim da rodada"""
    o = S.get('obj')
    if not o or o['fim'] or o['k'] == 'vencer': return
    L = _L(); k = o['k']; lado = o['lado']; meus = L.de_pe(S, lado); deles = L.de_pe(S, L.outro(lado)); frente = 1 if lado == 'A' else -1
    if k == 'passar':
        if meus and deles and all((f['x'] - max(e['x'] * frente for e in deles) * frente) * frente >= 2 for f in meus):
            o['fim'] = 'feito'; acordo(S, 'objetivo', 'Passaram todos: eles ficam para trás')
        elif S['r'] - o.get('r0', 0) >= TC.OBJ_PRAZO: _perdeu(S, o, 'não passaram: a hora de passar foi embora')
    elif k == 'segurar':
        tras = [e for e in deles if atras_da_linha(o, e)]; fica = [e for e in tras if e['nome'] in (o.get('atras') or ())]; o['atras'] = [e['nome'] for e in tras]
        if fica:
            _perdeu(S, o, f"{fica[0]['nome']} passou e ficou: a porta não segurou"); perto = sorted(meus, key=lambda f: (L.dist(f, fica[0]), f['nome']))
            fica[0]['reac'] = max(1, fica[0].get('reac') or 0)
            if perto: L._golpe_livre(S, perto[0], 'pelas costas', quem=[fica[0]])
        elif not tras:
            o['rod'] += 1
            if o['rod'] >= TC.OBJ_SEGURA: o['fim'] = 'feito'; acordo(S, 'objetivo', 'A porta segurou: eles desistem dela, e ninguém fica com o campo')
    elif k == 'guardar':
        a = _obj_alvo(S, o)
        if a and a['estado'] != 'pe': _perdeu(S, o, f"{a['nome']} caiu")
    elif k == 'vivo':
        nomes = o.get('quem') or []; fs = [f for f in S['L'] if f['nome'] in nomes]
        if any(f['estado'] == 'morto' for f in fs): _perdeu(S, o, 'um dos marcados morreu')
        elif fs and all(f['estado'] in ('rendido', 'caido') for f in fs): _cumpriu(S, o, 'os marcados estão pegos, vivos')
    elif k == 'toque':
        a = _obj_alvo(S, o)
        if a and a['estado'] != 'pe': o['fim'] = 'feito'; L.diz(S, '  quem corria não chega')
        elif a and a['x'] == o.get('x_alvo'):
            _perdeu(S, o); c = coisa(S, o['sino']) if o.get('sino') else None
            if c and _usavel(S, c): mexe(S, a, c['id'], None, None, longe=True)
            else: chama(S, a['lado'], 2, 3, 'reforço')
    elif k == 'obra':
        if o['p'] >= TC.OBJ_PONTOS:
            if o.get('fim_como') == 'A' and _cumpriu(S, o, 'A obra está feita'): return
            o['fim'] = 'feito'; acordo(S, 'objetivo', 'A obra está feita: quem está do outro lado fica de fora')
        elif S['r'] - o.get('r0', 0) >= TC.OBJ_PRAZO: _perdeu(S, o, 'a obra não ficou pronta a tempo')
    elif k == 'tirar':
        a = next((f for f in meus if f.get('cena_leva')), None)
        if not a and any(f.get('cena_leva') for f in S['L'] if f['lado'] == lado): _perdeu(S, o, 'quem levava a coisa ficou pelo caminho, e ela com ele')
        if a and (a['x'] - o['casa0']) * frente <= 0: o['fim'] = 'feito'; acordo(S, 'objetivo', 'A coisa saiu pela porta: acabou')


def _obj_linha(S):
    o = S.get('obj')
    if not o or o['k'] == 'vencer': return []
    d = TC.OBJ[o['k']]
    extra = f" {o['p']}/{TC.OBJ_PONTOS}" if o['k'] == 'obra' else f" {o['rod']}/{TC.OBJ_SEGURA}" if o['k'] == 'segurar' else ''
    fim = ' (perdido)' if o['fim'] == 'perdeu' else ' (feito)' if o['fim'] == 'feito' else ''
    return [f"quer: {d['nome']}{extra}{fim}"[:60]]


# ==================== A LUTA: OS PONTOS ====================
@G.em('luta.abre', 40)
def _abre(S):
    if S.get('duelo'): return
    _parede(S); _F('abre', S)


@G.em('luta.turno', 40)
def _turno(S, f):
    if S.get('duelo'): return
    _F('turno', S, f)
    if not (S.get('cena') or S.get('obj')): return
    L = _L()
    if f.get('controla') and L._ordem_de(S, f) == 'segurar': f['olho'] = S['r']
    v = f.pop('corte_volta', None)
    if v and v[2] == S['ordens'].get(f['nome']): segue(S, f, tuple(v[0]), v[1])
    if f.get('pende'):
        o = S['ordens'].get(f['nome']) or {}; c = coisa(S, f['pende'][1])
        if o.get('acao') == 'var' and list(o.get('ac') or ())[:2] == ['cena', 'pular']:
            L._acabou(S, f, o); _despenca(S, f, _fundo(S, c) if c else 1, por_querer=True)
        elif any(L.dist(f, e) <= 1 and not e.get('pende') for e in L.inimigos(S, f)): f['atordoado'] = 99; L.diz(S, f"  {f['nome']} se agarra à beira")
        else:
            placa = any(p.get('material') == 'placa' for p in f['partes'].values()); f.pop('pende'); f['atordoado'] = (f.get('atordoado') or 0) + (2 if placa else 1); L.diz(S, f"  {f['nome']} se iça de volta")
    for c in S.get('cena') or ():
        if c['k'] == 'vespeiro' and c.get('ate', 0) >= S['r'] and f['x'] in _casas(c) and _picavel(S, c, f): f['reac'] = 0
        if c['k'] == 'altar' and c.get('ate', 0) >= S['r'] and f['lado'] != c.get('guarda') and not L.tem(f, 'sem vida') and (f.get('altar_r') or [0])[0] != S['r']:
            f['altar_r'] = [S['r'], rola2() + f.get('vontade_b', 0) + f.get('coragem', 0) >= TC.COISA['altar']['n']['cd']]


@G.em('luta.decide', 43)
def _decide(S, f, pagou):
    if S.get('duelo'): return
    r = _F('decide', S, f, pagou)
    if r: return r
    if not (S.get('cena') or S.get('parede') or S.get('obj')): return
    L = _L()
    if f.get('pende'): return ('espera',)
    if f.get('guardado'): return ('espera',)
    o = S.get('obj')
    if f['chao'] or f['fol'] <= 0 or L._agarrado(S, f): return None
    if o and not o['fim']:
        if o['k'] == 'passar' and f['lado'] == o['lado'] and not f.get('controla') and L.inimigos(S, f): return ('espera',) if f.get('atravessou') == S['r'] else ('cena', 'atravessa')      # quem já correu não volta para bater
        if o['k'] == 'segurar' and f['lado'] != o['lado'] and not f.get('controla') and (ac := _forca_linha(S, f, o)): return ac
        if o['k'] == 'toque' and o.get('quem') == f['nome']:
            dx = 1 if o.get('x_alvo', 0) > f['x'] else -1
            if L._livre(S, f, f['x'] + dx, False) == 'sim': return ('cena', 'corre', dx)
            return None      # cortaram-lhe o caminho: briga com quem está na frente
        if o['k'] == 'obra' and f['lado'] == o['lado'] and f.get('mao_of') is not None and not f.get('controla'): return ('cena', 'trabalha')
    if not f.get('controla') and (o_ := next((o for o in L.de_pe(S, f['lado']) if o.get('pende') and L.dist(f, o) <= 1), None)): return ('cena', 'beira', o_['nome'], True)      # iça o seu que está pendurado
    if not f.get('controla') and _guardado_no_altar(S, f): return ('espera',)
    ac = usa_robo(S, f)
    if ac: return ac
    return _desbloqueia(S, f)


def sem_altar(S, f, limpos):
    """a lista sem quem o altar guarda DESTE f (pura: o teste da gente rola no turno dele)"""
    for c in S.get('cena') or ():
        if c['k'] != 'altar' or c.get('ate', 0) < S['r'] or c.get('guarda') == f['lado']: continue
        morto = _L().tem(f, 'sem vida'); falhou = (f.get('altar_r') or [0, True]) == [S['r'], False]
        if morto or falhou: limpos = [x for x in limpos if x[0]['nome'] != c.get('quem')]
    return limpos


@G.em('luta.alvo', 51)
def _alvo(S, f, limpos):
    if S.get('duelo') or not S.get('cena'): return
    resto = [x for x in sem_altar(S, f, limpos) if not veda(S, f, x[0])]
    if resto and len(resto) < len(limpos): return min(resto, key=lambda x: x[0]['pv'] / x[0]['pvmax'])


@G.em('luta.recusa', 40)
def _recusa(S, f, ac):
    if S.get('duelo'): return
    r = _F('recusa', S, f, ac)
    if r: return r
    if not S.get('cena') or ac[0] != 'golpe' or len(ac) < 2: return
    e = _L().por_nome(S, ac[1]) if isinstance(ac[1], str) else ac[1]
    if not e: return
    if veda(S, f, e): return 'há uma porta trancada entre os dois'
    if not sem_altar(S, f, [(e, 0)]): return f"a mão de {f['nome']} não se ergue contra quem está no altar"


@G.em('luta.fixo', 50)
def _fixo(S, f, qual, w, alvo):
    if S.get('duelo'): return 0
    v = _F('fixo', S, f, qual, w, alvo) or 0
    if not S.get('cena'): return v
    if qual == 'defesa' and f.get('pende'): v -= 4
    if qual == 'acerto' and _no_enxame(S, f): v -= TC.COISA['vespeiro']['n']['acerto']
    return v


def _pela_porta(S, a, e):
    c = next((c for c in S['cena'] if c['k'] == 'porta' and c.get('tranca')), None)
    if c: _bate_porta(S, a, c, 1)


@G.em('luta.dano', 60)
def _dano(d, S, a, e, w):
    if S.get('duelo'): return
    r = _F('dano', d, S, a, e, w)
    d = d if r is None else r
    if S.get('cena') and veda(S, a, e): _pela_porta(S, a, e); return 0
    return d


@G.em('luta.feitico', 60)
def _feitico(d, S, a, e, k, el):
    if S.get('duelo') or not S.get('cena'): return
    if veda(S, a, e): _pela_porta(S, a, e); return 0


@G.em('luta.vai_lancar', 60)
def _vai_lancar(S, f, k, alvo):
    if S.get('duelo') or not S.get('cena'): return
    if _no_enxame(S, f): return 'o enxame não deixa'
    if alvo and veda(S, f, alvo): return 'a porta trancada corta o feitiço'


@G.em('luta.cai', 50)
def _cai(S, e, dano):
    if S.get('duelo'): return False
    return bool(_F('cai', S, e, dano))


@G.em('luta.caiu', 50)
def _caiu(S, e):
    if S.get('duelo'): return
    _F('caiu', S, e)
    if not S.get('cena'): return
    e.pop('pende', None)
    for c in S['cena']:
        if c['k'] == 'altar' and c.get('quem') == e['nome']: c['ate'] = 0


@G.em('luta.golpeou', 50)
def _golpeou(S, a, e, w, dano, parte):
    if S.get('duelo'): return
    _F('golpeou', S, a, e, w, dano, parte)
    if not S.get('cena'): return
    for c in S['cena']:
        if c['k'] == 'altar' and c.get('quem') == a['nome'] and c.get('ate', 0) >= S['r']: c['ate'] = 0; _L().diz(S, f"    {a['nome']} golpeia do altar: a proteção acaba")
    if e.get('pende') and e['estado'] == 'pe' and S['r'] > e['pende'][0]:      # na rodada em que ficou pendurado ainda se segura: a decisão passa a ser dos outros, os amigos dele também
        c = coisa(S, e['pende'][1]); _despenca(S, e, _fundo(S, c) if c else 1)


@G.em('luta.feiticou', 50)
def _feiticou(S, a, e, dano, k, el):
    if S.get('duelo'): return
    _F('feiticou', S, a, e, dano, k, el)
    if not S.get('cena') or el != 'fogo': return
    for c in S['cena']:
        if c['k'] == 'farinha' and c['est'] == 'usada' and c.get('ate', 0) >= S['r'] and e['x'] in _casas_po(c): _estoura(S, c)


@G.em('luta.ato', 50)
def _ato(S, f, ac):
    if S.get('duelo'): return
    r = _F('ato', S, f, ac)
    if r: return r
    if ac[0] != 'cena': return
    if ac[1] == 'atravessa': return ('tenta passar', 'tentam passar')
    if ac[1] == 'corre': return ('corre para dar o alarme', 'correm para dar o alarme')
    if ac[1] == 'trabalha': return ('volta à obra', 'voltam à obra')
    c = coisa(S, ac[1]) if str(ac[1]).isdigit() else None
    if c: return (f"vai para {c['nome']}", f"vão para {c['nome']}")


@G.em('luta.fecha_rodada', 50)
def _fecha_rodada(S):
    if S.get('duelo'): return
    _F('fecha', S)
    if not (S.get('cena') or S.get('obj') or S.get('chega')): return
    L = _L()
    for f in list(S['L']):
        if f.get('pende') and f['estado'] == 'pe' and S['r'] > f['pende'][0]:
            c = coisa(S, f['pende'][1]); _despenca(S, f, _fundo(S, c) if c else 1)
    for c in S.get('cena') or ():
        k = c['k']
        if k == 'porta' and c.get('tranca') and not c.get('ferro'):
            a = (S.get('el') or {}).get('acesa') or {}
            if any(a.get(str(x), -1) >= S['r'] for x in (c['x'], c['x'] + 1)):
                f = next(iter(L.de_pe(S)), None)
                if f: _bate_porta(S, f, c, (c['aguenta'] + 2) // 3)
        elif k == 'altar' and c.get('ate', 0) >= S['r']:
            f = L.por_nome(S, c.get('quem'))
            if not f or f['estado'] != 'pe' or f['x'] != c.get('casa_q'): c['ate'] = 0
        elif k == 'vespeiro' and c.get('ate', 0) >= S['r']:
            perto = [f for f in L.de_pe(S) if _picavel(S, c, f)]
            if perto:
                meio = c['x']
                alvo = max(perto, key=lambda f: ((f.get('cena_andou') or [0, 0])[1] if (f.get('cena_andou') or [0])[0] == S['r'] else 0, -abs(f['x'] - meio)))
                dx = max(-2, min(2, alvo['x'] - meio))
                c['x'] += dx; c['casas'] = [c['x'] - 1, c['x'], c['x'] + 1]
    _chegam(S)
    _longe(S); _objetivo(S)


def _longe(S):
    """a ponte caída separa todos: ninguém alcança ninguém, e acaba sem dono"""
    L = _L()
    if S['fim'] or not any(c['k'] == 'ponte' and c['est'] == 'quebrada' for c in S.get('cena') or ()): return
    A, B = L.de_pe(S, 'A'), L.de_pe(S, 'B')
    if not A or not B or any(not separa(S, a, b) for a in A for b in B): return
    if any(_voa(S, f) or f.get('feiticos') or L.arma_de(S, f).get('distancia') for f in A + B): return
    acordo(S, 'longe', 'A ponte caiu e ninguém alcança ninguém: acaba aqui')


@G.em('luta.esconde', 50)
def _esconde(S, o):
    if S.get('duelo'): return
    _F('esconde', S, o)
    if not S.get('cena'): return
    fica = []
    for c in S['cena']:
        if c['oculta'] and not (c.get('visto') or c.get('sabe')): continue
        if c.get('de') == o['lado'] and not c.get('visto'): c = dict(c, de=None); S['cena_usos'] = dict(S.get('cena_usos') or {}); S['cena_usos'][o['lado']] = 9
        fica.append(c)
    S['cena'] = fica


def _a_vista(S, c):
    return (not c['oculta'] or c.get('visto') or c.get('sabe')) and (c['est'] == 'inteira' or c.get('ate', 0) >= S['r'] or c.get('barra') or c['k'] == 'ponte')


def _onde_diz(c):
    if c['k'] == 'porta': return f"{c['nome']} entre {c['x']} e {c['x'] + 1}" + (' (trancada)' if c.get('tranca') else '')
    if c['k'] == 'lustre' and c['est'] == 'inteira': return f"{c['nome']} na casa {c['x']} (corda na {c['x2']})"
    if c['k'] == 'ponte' and c['est'] == 'quebrada': return f"ponte caída ({c['x']} a {c['x'] + 2})"
    if c['k'] in ('braseiro', 'vespeiro') and c.get('casas') and c['est'] != 'inteira': return f"{c['nome']} nas casas {', '.join(map(str, c['casas']))}"
    if c.get('barra'): return f"casa {c['x']} barrada ({c['nome']})"
    return f"{c['nome']} na casa {c['x']}"


@G.em('luta.lugar', 50)
def _lugar(S):
    if S.get('duelo'): return []
    out = list(_F('lugar', S) or ())
    if S.get('cena'):
        for c in [c for c in S['cena'] if _a_vista(S, c)][:TC.MOSTRA]: out.append(_onde_diz(c)[:60])
        if S['r'] == 0:
            for c in [c for c in S['cena'] if c['oculta'] and not (c.get('visto') or c.get('sabe'))][:1]:
                if any((f.get('atributos') or {}).get('Percepção', 0) > 40 for f in _L().de_pe(S, 'A')): out.append(TC.COISA[c['k']]['sinal'][:60])
        for c in [c for c in S['cena'] if c.get('de') == 'B' and c['est'] == 'inteira' and not c.get('visto') and not c.get('sabe')][:1]:
            out.append(f"eles olham muito para a casa {_ponto(c)}")
    for c in (S.get('chega') or [])[:1]: out.append(f"passos: vem gente em {max(1, c['r'] - S['r'])} rodada(s)")
    return out + _obj_linha(S)


@G.em('luta.linha', 50)
def _linha(S, f):
    if S.get('duelo'): return []
    out = list(_F('linha', S, f) or ())
    if f.get('pende'): out.append('PENDURADO na beira (Defesa −4)')
    if f.get('cena_leva'): out.append('leva a coisa')
    return out


def _nomes(L_): return ', '.join(x['nome'] for x in L_)


def _previa(S, f, c, dx):
    """o que o uso faria agora, só com o que se vê (pura)"""
    casas = _casas_uso(S, c, dx); longe = ''
    if c['k'] == 'lustre' and abs(f['x'] - c['x2']) > 1 and _ao_alcance(S, f, c):
        longe = f"{round(100 * chance2(TC.COISA['lustre']['n']['cd'] - int(_L().arma_de(S, f).get('acerto', 0))))}% de acertar a corda; "
    if c['k'] in ('sino', 'altar', 'agua', 'porta', 'ponte'):
        return dict(sino='chama gente', altar='guarda quem ficar na casa', agua='encharca e apaga', porta='abre, tranca ou golpeia', ponte='cai com quem está em cima')[c['k']]
    pegos, saem = _atingidos(S, f, c, casas)
    if c['k'] == 'vagoneta' and pegos: pegos = [min(pegos, key=lambda e: abs(e['x'] - c['x']))]
    t = []
    pegos = [e for e in pegos if e is not f]; saem = [e for e, _ in saem if e is not f]
    if pegos: t.append('pega ' + ', '.join(e['nome'] + ('' if e['nome'] in S['fila'] else ' (já agiu)') for e in pegos))
    if saem: t.append(', '.join(e['nome'] for e in saem) + ' sai da frente')
    return longe + ('; '.join(t) or 'ninguém na área agora')


def _melhor(S, f):
    """a coisa que a tela oferece a f, e o lado: a que mais rende; sem isso, a primeira que ele alcança"""
    best = None
    for c in S.get('cena') or ():
        if not _a_vista(S, c) or not _usavel(S, c): continue
        for dx in (_L().frente(f), -_L().frente(f)):
            g = _ganho(S, f, c, dx) + (.01 if _ao_alcance(S, f, c) else -.5)
            if best is None or g > best[0]: best = (g, c, dx)
    return best


def _preco(S, f, c):
    """o que mexer nela custa a f, dito como o `_faz_cena` cobra"""
    falta = max(1, _precisa(S, f, c) - c.get('corte', 0))
    if c['k'] == 'ponte': return f"{falta} golpe{'s' if falta > 1 else ''} na corda" + (', um por rodada' if falta > 1 else '') + '; cada um, 1 ação e 1 de fôlego'
    if c['k'] not in OFENSIVAS: return '1 ação e 1 de fôlego'
    return ('1 de fôlego' if falta == 1 else '1 ação a mais e 2 de fôlego') + '; ainda golpeia'


def _ordem_txt(f, c, dx):
    verbo = 'mexer'
    nome = c['nome'].split(' ', 1)[1] if c['nome'].split(' ', 1)[0] in ('o', 'a', 'os', 'as') else c['nome']
    return f"{verbo} {nome}" + (' para trás' if dx != _L().frente(f) else '')


@G.em('luta.opcoes', 50)
def _opcoes(S, f):
    if S.get('duelo'): return []
    out = list(_F('opcoes', S, f) or ())
    if S.get('cena') and f['estado'] == 'pe' and not f['chao']:
        b = _melhor(S, f)
        if b and (b[1]['k'] not in OFENSIVAS or _ganho(S, f, b[1], b[2]) > 0):      # a tela não manda gastar a coisa (e o golpe) em ninguém; quem quiser, escreve `mexer`
            g, c, dx = b; sabe = c.get('sabe') or c['k'] in (S.get('sabe_cena') or ())
            longe = not _ao_alcance(S, f, c)
            out.append(dict(k=f"cena/{c['id']}", nome=c['nome'], ordem=_ordem_txt(f, c, dx), faz=(_previa(S, f, c, dx) if sabe else '?'), preco=('anda até lá, depois ' if longe else '') + _preco(S, f, c), pode=True, porque=''))
    if (S.get('cena') or S.get('lugar')) and S['r'] == 0 and f.get('controla') and degrau(S) >= 4 and not S.get('obj') and S.get('cena') is not None:
        for k in _cabe(S)[:2]:
            out.append(dict(k=f'obj/{k}', nome=TC.OBJ[k]['nome'], ordem=f'quero {k}', faz=TC.OBJ[k]['faz'], preco='de graça antes de começar', pode=True, porque=''))
    return out


# ==================== AS ORDENS ====================
def _sem(t):
    import unicodedata
    return ''.join(x for x in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(x) != 'Mn')


ARTIGOS = ('o', 'a', 'os', 'as', 'um', 'uma', 'de', 'do', 'da', 'no', 'na')
POSTURA = ('agressiva', 'agressivo', 'defensiva', 'defensivo', 'firme', 'sempre', 'quebra')


def _limpa(ws): return [w for w in ws if _sem(w) not in ARTIGOS]


def _nomes_de(c):
    base = [c['k'], c['nome'], TC.COISA[c['k']]['nome'], *TC.COISA[c['k']]['nomes'].values()]
    if c['k'] == 'vao': base += ['beira', 'poço', 'barranco', 'janela', 'sacada', 'penhasco']
    if c['k'] == 'lustre': base += ['corda', 'roda']
    if c['k'] == 'ponte': base += ['corda', 'pinguela', 'ponte']
    return {_sem(' '.join(_limpa(n.split()))) for n in base}


def _acha(S, f, ws):
    t = _sem(' '.join(_limpa(ws)))
    if not t: return None
    cand = [c for c in S.get('cena') or () if _a_vista(S, c) and (t in _nomes_de(c) or any(t in n.split() for n in _nomes_de(c)))]
    cand.sort(key=lambda c: (not _usavel(S, c), abs(_ponto(c) - f['x']), c['id']))
    return cand[0] if cand else None


def _ha(S): return ', '.join(dict.fromkeys(c['nome'] for c in S.get('cena') or () if _a_vista(S, c) and (c['k'] in ('vao', 'atoleiro') or _usavel(S, c)))) or 'nada'


def _por_ordem(S, f, ac, diz):
    S['ordens'][f['nome']] = dict(acao='var', ac=list(ac), diz=diz)


def segue(S, f, ac, diz):
    """o que não acabou numa ação volta à frente da fila de ordens"""
    if not f.get('controla'): return
    S['ordens'][f['nome']] = dict(acao='var', ac=list(ac), diz=diz, antes=S['ordens'].get(f['nome']))


def _corte_volta(S, f, ac, diz):
    """o segundo golpe na corda é da rodada que vem: até lá vale a ordem de antes, e a do corte volta sozinha se ele não mandar outra coisa"""
    if f.get('controla'): f['corte_volta'] = [list(ac), diz, S['ordens'].get(f['nome'])]


def vai_ate(S, f, x, alcance=1):
    """'chegou' | 'andou' | 'nao': uma ação de andar até a casa x"""
    L = _L()
    if abs(f['x'] - x) <= alcance: return 'chegou'
    dx = 1 if x > f['x'] else -1
    S['anda'] = f['nome']; k = L._anda(S, f, dx, recuo=dx != L.frente(f)); S.pop('anda', None)
    if not k: return 'nao'
    L.diz(S, f"  {f['nome']} vai até lá"); return 'andou'


def _acha_lutador(S, t, filtro=None):
    t = _sem(' '.join(_limpa(t)))
    L_ = [o for o in S['L'] if filtro is None or filtro(o)]
    return next((o for o in L_ if _sem(o['nome']) == t), None) or next((o for o in L_ if t and _sem(o['nome']).startswith(t)), None)


@G.em('luta.ordem', 40)
def _ordem(S, f, txt):
    if S.get('duelo'): return None
    ws = [w for w in str(txt).split()]
    while ws and _sem(ws[-1]) in POSTURA: ws.pop()
    if not ws: return _F('ordem', S, f, txt)
    v = _sem(ws[0]); resto = ws[1:]
    if v == 'pular':
        if not (f.get('pende') or any(c['k'] == 'vao' and abs(c['x'] - f['x']) <= 1 for c in S.get('cena') or ())): return _F('ordem', S, f, txt) if not S.get('cena') else sys.exit('não há beira ao lado para pular')
        _por_ordem(S, f, ('cena', 'pular'), 'pular'); return ''
    o = S.get('obj')
    if v == 'trabalhar' and o and o['k'] == 'obra':
        _por_ordem(S, f, ('cena', 'trabalha'), 'trabalhar'); return ''
    if v == 'atravessar' and o and o['k'] == 'passar':
        _por_ordem(S, f, ('cena', 'atravessa'), 'atravessar'); return ''
    if v == 'trabalhar' and S.get('var'): sys.exit('não há obra a fazer aqui. Nada mudou.')
    if v == 'tomar' and o and o['k'] == 'tirar' and ' de ' not in f' {txt} ':
        c = _acha(S, f, resto)
        if c and c['id'] == o.get('alvo'): _por_ordem(S, f, ('cena', 'tomar', c['id']), 'tomar ' + c['k']); return ''
    if v == 'quero':
        k = _sem(' '.join(_limpa(resto))) or 'vencer'
        k = next((x for x in TC.OBJ if _sem(x) == k or k in _sem(TC.OBJ[x]['nome']).split()), None)
        ok = ['vencer'] + _cabe(S)
        if not k or k not in ok: sys.exit('o que se pode querer aqui: ' + ', '.join(ok))
        if nao := nao_quer(S, k): sys.exit(nao)
        if S['r'] == 0: quer(S, k, **(S.get('obj_cabe') or {}).get(k, {})); return f"objetivo: {TC.OBJ[k]['nome']} ({TC.OBJ[k]['faz']})"
        _por_ordem(S, f, ('cena', 'quero', k), f'quero {k}'); return ''
    if v not in TC.APELIDOS: return _F('ordem', S, f, txt)
    if not S.get('cena'):
        if v == 'mexer': sys.exit('não há nada para mexer aqui')
        return _F('ordem', S, f, txt)
    puxar = bool(resto) and _sem(resto[-1]) == 'puxar'
    if puxar: resto = resto[:-1]
    nome = None; dx = None
    if len(resto) >= 2 and _sem(resto[-2]) == 'para' and _sem(resto[-1]) in ('frente', 'tras'):
        dx = _L().frente(f) if _sem(resto[-1]) == 'frente' else -_L().frente(f); resto = resto[:-2]
    if 'em' in [_sem(w) for w in resto]:
        i = [_sem(w) for w in resto].index('em'); nome = resto[i + 1:]; resto = resto[:i]
    c = _acha(S, f, resto)
    if _sem(' '.join(_limpa(resto))) == 'beira' and any(o.get('pende') and o['estado'] == 'pe' for o in S['L']): c = dict(k='vao')      # pendurado na ponta da ponte também é na beira
    if not c:
        if v != 'mexer' and _F('ordem', S, f, txt) is not None: return ''
        sys.exit(f'não há isso aqui para mexer. Há: {_ha(S)}')
    if c['k'] == 'vao':
        if not nome: sys.exit('mexer beira em NOME (quem está pendurado), com `puxar` para içar')
        e = _acha_lutador(S, nome, lambda o: o.get('pende') and o['estado'] == 'pe')
        if not e: sys.exit('não há quem pendurado com esse nome')
        _por_ordem(S, f, ('cena', 'beira', e['nome'], puxar or e['lado'] == f['lado']), f"mexer beira em {e['nome']}" + (' puxar' if puxar else '')); return ''
    if c['k'] == 'atoleiro': sys.exit('no lamaçal não se mexe: leva-se alguém até ele')
    if not _usavel(S, c): sys.exit(f"{c['nome']} já não serve. Há: {_ha(S)}")
    alvo = None
    if nome:
        alvo = _acha_lutador(S, nome, lambda o: o['estado'] == 'pe')
        if not alvo: sys.exit('não há essa pessoa de pé')
    if c['k'] == 'agua' and alvo is not None and abs(alvo['x'] - c['x']) > TC.COISA['agua']['n']['casas'] + 1: sys.exit(f"o balde não chega em {alvo['nome']}")
    _por_ordem(S, f, ('cena', c['id'], alvo['nome'] if alvo else 'usa', dx), ('mexer ' + c['k'] + (f" em {alvo['nome']}" if alvo else '') + (' para trás' if dx and dx != _L().frente(f) else '')))
    return ''


# ==================== A AÇÃO ====================
def _cansa(f): f['fol'] -= 1


def _atravessa(S, f):
    """correr para o outro lado, passando por entre eles (quem está colado bate nas costas)"""
    L = _L(); frente = L.frente(f); passo = L._passo(S, f)
    if f['chao'] or L._nao_anda(S, f) or f.get('atravessou') == S['r']: return      # uma corrida por rodada: eles têm a vez de ir atrás
    f['atravessou'] = S['r']
    col = [e for e in L.inimigos(S, f) if L.dist(f, e) <= 1]
    if col: L._golpe_livre(S, f, 'pelo flanco', quem=col)
    if f['estado'] != 'pe': return
    andou = 0
    for _ in range(passo):
        if f['estado'] != 'pe' or f['chao'] or _que_barra(S, f, f['x'] + frente) is not None: break
        de = f['x']; f['x'] += frente; andou += 1
        if L._pisou(S, f, de, f['nome']): break
    if andou: L.diz(S, f"  {f['nome']} fura a linha ({andou} casa{'s' if andou > 1 else ''})"); _cansa(f)


def _faz_cena(S, f, ac):
    L = _L(); q = ac[1]
    if q == 'pular':
        c = next((c for c in S.get('cena') or () if c['k'] == 'vao' and abs(c['x'] - f['x']) <= 1), None) or (coisa(S, f['pende'][1]) if f.get('pende') else None)
        if not c: L.diz(S, f"  {f['nome']} já não está na beira"); return
        _despenca(S, f, _fundo(S, c) if c else 1, por_querer=True); return
    if q == 'quero' and nao_quer(S, ac[2]): L.diz(S, '  ' + nao_quer(S, ac[2])); return
    if q == 'quero': quer(S, ac[2], **(S.get('obj_cabe') or {}).get(ac[2], {})); L.diz(S, f"  {f['nome']} muda o que se quer: {TC.OBJ[ac[2]]['nome']}"); return
    if q == 'atravessa': _atravessa(S, f); return
    o = S.get('obj')
    if q == 'corre':
        S['anda'] = f['nome']; dx = int(ac[2])
        if L._livre(S, f, f['x'] + dx, False) == 'sim': de = f['x']; f['x'] += dx; L._pisou(S, f, de, f['nome']); L.diz(S, f"  {f['nome']} corre")
        S.pop('anda', None); return
    if q == 'trabalha':
        if not o or o['k'] != 'obra' or o['fim']: return
        c = coisa(S, o['alvo']) if o.get('alvo') else None
        x = c['x'] if c else o.get('x', f['x'])
        r = vai_ate(S, f, x)
        if r != 'chegou': segue(S, f, ac, 'trabalhar'); return
        if f.get('pv_obra') and f['pv_obra'] - f['pv'] > .25 * f['pvmax'] and o['p'] > 0: o['p'] -= 1; L.diz(S, f"  {f['nome']} apanhou demais: o trabalho volta um ponto")
        mao = f.get('mao_of', 2); o['p'] += 3 if mao >= 6 else 2 if mao >= 3 else 1; f['pv_obra'] = f['pv']; _cansa(f)
        L.diz(S, f"  {f['nome']} trabalha na obra ({min(o['p'], TC.OBJ_PONTOS)}/{TC.OBJ_PONTOS})")
        if o['p'] < TC.OBJ_PONTOS: segue(S, f, ac, 'trabalhar')
        return
    if q == 'tomar':
        c = coisa(S, ac[2])
        if not c or not o or o['fim']: return
        if vai_ate(S, f, c['x']) != 'chegou': segue(S, f, ac, 'tomar ' + c['k']); return
        o['p'] += 1; _cansa(f)
        if o['p'] >= 2: f['cena_leva'] = True; L.diz(S, f"  {f['nome']} pega o que veio buscar")
        else: segue(S, f, ac, 'tomar ' + c['k'])
        return
    if q == 'beira':
        e = L.por_nome(S, ac[2]); puxar = ac[3]
        if not e or not e.get('pende') or e['estado'] != 'pe': return
        if L.dist(f, e) > 1:
            if vai_ate(S, f, e['x']) != 'chegou': segue(S, f, ac, f"mexer beira em {e['nome']}"); return
        if e['lado'] != f['lado'] and S['r'] <= e['pende'][0]: L.diz(S, f"  {e['nome']} ainda se segura com as duas mãos: só na rodada que vem"); f['corte_volta'] = [list(ac), f"mexer beira em {e['nome']}", S['ordens'].get(f['nome'])]; return
        _cansa(f); c = coisa(S, e['pende'][1])
        if e['lado'] == f['lado']: e.pop('pende'); L.diz(S, f"  {f['nome']} iça {e['nome']}")
        elif puxar:
            e.pop('pende'); e['deve_vida'] = True; S.setdefault('poupou', []).append([f['nome'], e['nome']]); _tira(S, e, 'rendido', f"{f['nome']} iça {e['nome']}, que se rende: deve a vida")
        else: L.diz(S, f"  {f['nome']} empurra os dedos de {e['nome']}"); _despenca(S, e, _fundo(S, c) if c else 1)
        L._fim(S); return
    c = coisa(S, q)
    if not c: return
    como = ac[2]; dx = ac[3]
    dx = int(dx) if dx is not None else L.frente(f)
    diz_ = 'mexer ' + c['k']
    if como == 'limpa':
        if c.get('barra') and abs(f['x'] - c['x']) <= 1: c['barra'] = False; _cansa(f); L.diz(S, f"  {f['nome']} limpa o caminho")
        return
    if not _usavel(S, c): L.diz(S, f"  {f['nome']} não acha o que fazer com {c['nome']}"); return
    if not _ao_alcance(S, f, c):
        r = vai_ate(S, f, _ponto(c))
        if r == 'nao': L.diz(S, f"  {f['nome']} não chega a {c['nome']}")
        else: segue(S, f, ac, diz_)
        return
    if c['k'] in ('ponte', 'esteio'):
        if c['k'] == 'ponte':                                                   # a corda pede um golpe por rodada de cada um: quem está em cima tem a vez de sair
            if f.get('cortou') == S['r']: _corte_volta(S, f, ac, diz_); return
            f['cortou'] = S['r']
        c['corte'] = c.get('corte', 0) + 1; _cansa(f)
        if c['corte'] < _precisa(S, f, c): L.diz(S, f"  {f['nome']} golpeia {c['nome']}: falta {_precisa(S, f, c) - c['corte']}" + (', na rodada que vem' if c['k'] == 'ponte' else '')); (_corte_volta if c['k'] == 'ponte' else segue)(S, f, ac, diz_); return
        mexe(S, f, c['id'], dx, None, longe=True); return
    alvo = None if como in ('usa', None) else L.por_nome(S, como)
    _cansa(f)
    if mexe(S, f, c['id'], dx, alvo, longe=True) and c['k'] in OFENSIVAS and f.get('cena_livre') != f.get('turnos_n'): f['cena_livre'] = f.get('turnos_n'); f['_livre'] = True      # mexer na coisa não custa o golpe (uma vez por turno)


@G.em('luta.acao', 50)
def _acao(S, f, ac):
    if S.get('duelo'): return False
    if ac[0] == 'cena': _faz_cena(S, f, ac); return True
    return bool(_F('acao', S, f, ac))


# ==================== O MUNDO ====================
def _mole(E, tipo, efeitos, texto, onde=None):
    """o evento do mundo, sozinho: a recusa do gravador nunca derruba a virada nem a luta (vai para o SÓ O MESTRE, e a prova exige zero)"""
    if not efeitos: return None
    try: return _E().aplica(E, tipo, efeitos, onde=onde, texto=texto)
    except SystemExit as x:
        _mole.n += 1; _mole.ultimo = str(x.code)[:200]; return None


_mole.n = 0; _mole.ultimo = ''


def _tipo(E, LID):
    l = E['lugares'].get(LID) or {}; t = l.get('tipo')
    if t in ('posto', 'estrada'): return 'estrada'
    if t in M.POVOADOS: return 'rua'
    if t == 'ermo': return l.get('habitat') or 'campo'
    if t == 'masmorra': return l.get('molde') or 'caverna'
    if t == 'sala': return (E['lugares'].get(l.get('masmorra')) or {}).get('molde') or 'caverna'
    return t or 'campo'


def lid_de(E, pid, C=None):
    """(o lugar, o tipo) onde a pessoa está agora"""
    C = C or {}; p = E['gente'][pid]; m = p.get('marca') or {}
    mz = m.get('masmorra')
    if C.get('masmorra') or isinstance(mz, dict):
        sala = (mz or {}).get('sala') or C.get('masmorra')
        if sala in E['lugares']: return sala, _tipo(E, sala)
    ermo = (m.get('caca') or {}).get('ermo')
    if ermo in E['lugares']: return ermo, _tipo(E, ermo)
    est = (m.get('viagem') or {}).get('estrada')
    if est in E['lugares']: return est, 'estrada'
    lid = p['lugar']; t = _tipo(E, lid)
    if (E['lugares'].get(lid) or {}).get('tipo') in M.POVOADOS:
        if C.get('cena_onde') in TC.ONDE: return lid, C['cena_onde']
        b = _mod('batida'); reg = b._L(E, pid) if b else None
        if reg and reg.get('fase') == 'guarda': return lid, 'quintal'
    return lid, t


def _nome_de(k, tipo):
    d = TC.COISA[k]; t = {'oficina': 'forja', 'floresta': 'mata'}.get(tipo, tipo)
    geral = 'masmorra' if tipo in ('cripta', 'ruína', 'toca', 'covil', 'mina', 'caverna', 'castelo') else 'ermo' if tipo in ('floresta', 'campo', 'serra', 'brejo') else 'cidade' if tipo == 'capital' else 'vila' if tipo in ('rua', 'quintal', 'casa') else tipo
    return d['nomes'].get(t) or d['nomes'].get(geral) or d['nome']


def do_lugar(E, LID, tipo=None):
    """até 4 coisas do lugar, sempre as mesmas, já com o que mudou. [dict(k, x, x2, nome, oculta, sinal?)]"""
    est = _E(); tipo = tipo or _tipo(E, LID); poss, ch = TC.ONDE.get(tipo, ('', 0)); poss = poss.split()
    fixas = [dict(k=f) if isinstance(f, str) else dict(f) for f in (_oc(E).get('cena/fixas') or {}).get(LID, ())]
    l = E['lugares'].get(LID) or {}
    if l.get('tipo') == 'sala':
        k = next((v for n, v in TC.SALA.items() if n in l.get('nome', '')), None)
        if k and not any(o['k'] == k for o in fixas): fixas.append(dict(k=k))
    out = list(fixas)[:4]
    for i in range(4):
        if len(out) >= 4 or not poss: break
        r = est.sorte_fixa(E, f'cena|{LID}|{i}')
        if r.random() >= (ch if i == 0 else 1 / 3):
            if i == 0 and not out: break
            continue
        resto = [(k, len(poss) - j) for j, k in enumerate(poss) if k not in [o['k'] for o in out]]
        if not resto: break
        out.append(dict(k=r.choices([k for k, _ in resto], weights=[w for _, w in resto])[0]))
    casas = est.sorte_fixa(E, f'cena|{LID}|casa').sample(range(5), 4)
    mudou = _oc(E).get(f'cena/{LID}') or {}; res = []
    for o, x in zip(out, casas):
        k = o['k']; d = TC.COISA[k]
        if (mudou.get(k) or {}).get('est') in ('quebrada', 'usada'): continue
        it = dict(o, x=o.get('x', x), nome=o.get('nome') or _nome_de(k, tipo), oculta=tipo in d['oculta_em'])
        if k == 'lustre' and it.get('x2') is None: it['x2'] = it['x'] - 2 if it['x'] >= 2 else it['x'] + 2
        res.append(it)
    return res


def _vivo(E, pid): return pid in E['gente'] and E['gente'][pid].get('estado') == 'vivo'
def _marca(E, pid, k): return (E['gente'][pid].get('marca') or {}).get(k)
def _sabe_cena(E, pid, k):
    import caderno
    if caderno.sabe(E['gente'][pid], f'hab/cena-{k}'): return True
    p = E['gente'][pid]; txt = ' '.join(str(p.get(q) or '') for q in ('molde', 'oficio', 'papel'))
    return any(o in txt and k in ks for o, ks in TC.OFICIO_SABE.items())


def aprende_ef(E, pid, chave, txt):
    """o caderno, sem repetir página que já há"""
    import caderno
    return caderno.aprende(E, pid, chave, txt)


def _degrau(E, S):
    """uma novidade por vez: a escada da entrada"""
    import fila
    oc = _oc(E); n = oc.get('cena/lutas') or 0; tem = oc.get('cena/degrau') or 0; alvo_ = TC.DEGRAU_MAX if n >= 8 else min(4, n + 1)
    alvo = min(alvo_, tem + 1)
    if alvo > tem:
        if fila.vez(E, 'cena'): S['degrau_novo'] = alvo; tem = alvo
        else: S['degrau_espera'] = True
    S['degrau'] = tem


def _sino_de(E, LID, tipo, S):
    l = E['lugares'].get(LID) or {}
    if tipo in ('cripta', 'ruína', 'mina', 'toca', 'covil', 'castelo', 'caverna') and l.get('tipo') == 'sala': return dict(t='alarme')
    if tipo in ('toca', 'covil'): return dict(t='reserva')
    pov = LID if l.get('tipo') in M.POVOADOS else next(iter(l.get('ponta') or l.get('vizinhos') or ()), None)
    p = E['lugares'].get(pov) or {}
    if l.get('tipo') in M.POVOADOS: return dict(t='guarda', n=p['guarda']) if p.get('guarda') else dict(t='olham')
    return None


@G.em('luta.cenario', 75)
def _cenario(E, S, C):
    if S.get('duelo'): return
    L = _L(); est = _E()
    meus = [f for f in S['L'] if f['lado'] == 'A' and f.get('id') in E['gente']]
    if meus:
        eu = est.eu(E); pid = next((f['id'] for f in meus if f['id'] == eu), meus[0]['id'])
        gente_B = [f for f in L.de_pe(S, 'B') if not _bicho_puro(f) and not L.tem(f, 'sem vida')]
        if gente_B: _degrau(E, S); S['lutou_gente'] = True
        else: S['degrau'] = _oc(E).get('cena/degrau') or 0
        LID, tipo = lid_de(E, pid, C); S['cena_lid'] = [LID, tipo]; dg = S['degrau']
        impostas = C.get('cena') if isinstance(C.get('cena'), list) else None
        coisas = [c for c in impostas if str(c).partition('@')[0] in TC.COISA] if impostas is not None else do_lugar(E, LID, tipo)
        if impostas is None:
            coisas = [] if dg < 1 else coisas[:1 if dg == 1 or (S.get('lugar') or {}).get('largura') == 1 else TC.MOSTRA]
            for x in (_oc(E).get('cena/preparo') or {}).get(LID, ()):
                if _dia(E) - x['dia'] > TC.PREPARO_DIAS and x['k'] != 'porta': continue
                i = next((i for i, c in enumerate(coisas) if c.get('k') == x['k']), None)
                if i is None: coisas.append(dict(k=x['k'], x=x.get('x', 2), nome=_nome_de(x['k'], tipo), sabe=True, ferro=x['k'] == 'porta', preparo='novo'))
                else: coisas[i] = dict(coisas[i], sabe=True, preparo='do lugar')      # armou-se a que já estava lá
        coisas = [dict(c) if isinstance(c, dict) else c for c in coisas]
        if (_E().estacao(E) == 'inverno' or S.get('terra') == 'geleira'):
            for c in coisas:
                if isinstance(c, dict) and c['k'] == 'agua' and tipo not in ('casa', 'taverna', 'oficina'): c['gelo'] = True
        for c in coisas:
            if isinstance(c, dict):
                if _sabe_cena(E, pid, c['k']): c['sabe'] = True
                if c['k'] == 'lustre' and tipo in ('taverna', 'cripta', 'mina'): c['luz'] = True
        if coisas:
            poe(S, coisas)
            if tipo == 'estrada' and dg >= 2 and gente_B:                       # o bando escolhe o ponto (a lei 5: conta como carta)
                preferida = next((c for c, o in zip(S['cena'], coisas) if isinstance(o, dict) and o.get('ela')), None)
                c = preferida or S['cena'][est.sorte_fixa(E, f'cena|{LID}|B').randrange(len(S['cena']))]
                if c['k'] not in ('vao', 'atoleiro', 'porta'): c['de'] = 'B'; S['cartas'] = 1
            l = E['lugares'].get(LID) or {}
            sobra = (l.get('bando') or 0) - len(gente_B) if l.get('tipo') == 'estrada' else 0
            if sobra > 0: S['reserva'] = {'B': sobra}
            s = _sino_de(E, LID, tipo, S)
            if s: S['sino'] = s
        if C.get('obj'):
            o = dict(C['obj']); quer(S, o.pop('k'), o.pop('lado', 'A'), **o)
        else: _obj_do_mundo(E, S, pid, LID, gente_B)
        for f in meus:
            if f.get('id') in E['gente']:
                of = E['gente'][f['id']].get('oficios') or {}
                if 'forja' in of: f['mao_of'] = of['forja'] if isinstance(of['forja'], int) else 2
    _F('cenario', E, S, C)


def _obj_do_mundo(E, S, pid, LID, gente_B):
    """o que o mundo põe em jogo além de vencer: a escolta (guardar), o gongo da sala (antes que toque), alguém com nome do outro lado (pegar vivo)"""
    est = _E()
    escoltados = {m.get('quem_vai') for m in (E['mundo'].get('missoes') or {}).values() if m.get('tipo') == 'escolta' and m.get('estado') == 'tomada' and m.get('quem') == pid}
    a = next((f for f in S['L'] if f['lado'] == 'A' and f.get('id') in escoltados and not f.get('controla')), None)
    if a and gente_B: a['guardado'] = True; quer(S, 'guardar', quem=a['nome']); return
    sino = next((c for c in S.get('cena') or () if c['k'] == 'sino' and c['est'] == 'inteira'), None)
    if sino and (S.get('sino') or {}).get('t') == 'alarme' and len(gente_B) >= 2 and S.get('degrau', 9) >= 4 and est.sorte_fixa(E, f'cena|toque|{LID}|{_dia(E)}').random() < 1 / 3:
        longe = max((f for f in gente_B if not f.get('lider') and not f.get('id')), key=lambda f: abs(f['x'] - sino['x']), default=None)
        if longe and abs(longe['x'] - sino['x']) >= 2: quer(S, 'toque', quem=longe['nome'], x_alvo=sino['x'], sino=sino['id']); return
    com_nome = [f['nome'] for f in gente_B if f.get('id') in E['gente']]
    if com_nome: S['obj_cabe'] = dict(vivo=dict(quem=com_nome))


@G.em('luta.volta', 75)
def _volta(E, S, f, pid, ja):
    if S.get('duelo'): return []
    ef = list(_F('volta', E, S, f, pid, ja) or ())
    if pid != _E().eu(E): return ef
    import caderno, fila
    for k in S.get('sabe_cena') or ():
        ef += aprende_ef(E, pid, f'hab/cena-{k}', TC.pagina(k))
    if S.get('lutou_gente'):
        ef.append(['mundo', 'oculto', 'cena/lutas', 'poe', (_oc(E).get('cena/lutas') or 0) + 1])
        if S.get('degrau_novo'):
            ef.append(['mundo', 'oculto', 'cena/degrau', 'poe', S['degrau_novo']]); ef += fila.marca_ef(E, 'cena', 'degrau')
        elif S.get('degrau_espera'): ef += fila.espera_ef(E, 'cena')
    return ef


def _pessoas_de(E, lids, eu):
    return sorted(k for k, p in E['gente'].items() if p.get('lugar') in lids and p.get('estado') == 'vivo' and not p.get('jogador') and k != eu)


@G.em('luta.depois', 75)
def _depois(E, S):
    if S.get('duelo'): return []
    out = list(_F('depois', E, S) or ())
    if not S.get('cena_lid'): return out
    LID, tipo = S['cena_lid']; est = _E(); eu = est.eu(E); ef = []
    mudou = dict(_oc(E).get(f'cena/{LID}') or {}); quebrou = []
    gastou = {c['k'] for c in S.get('cena') or () if c.get('preparo') and (c['est'] == 'quebrada' or c['k'] != 'porta' and (c['est'] != 'inteira' or c['n'] < TC.COISA[c['k']]['usos']))}
    if gastou:                                                  # a armação disparou: já não está armada
        prep = dict(_oc(E).get('cena/preparo') or {}); prep[LID] = [x for x in prep.get(LID) or () if x['k'] not in gastou]
        ef.append(['mundo', 'oculto', 'cena/preparo', 'poe', {k: v for k, v in prep.items() if v} or None])
    for c in S.get('cena') or ():
        k = c['k']
        if c.get('preparo') == 'novo': continue                 # era só a armação dele: nada do lugar quebrou
        if (c['est'] in ('quebrada', 'usada') and k in TC.CONSERTA) or (k == 'esteio' and c['est'] == 'usada'):
            mudou[k] = dict(est='quebrada', dia=_dia(E), quem=next((q for kk, q, i in S.get('conta_cena') or () if i == c['id']), '')); quebrou.append(c)
    if quebrou: ef.append(['mundo', 'oculto', f'cena/{LID}', 'poe', mudou])
    l = E['lugares'].get(LID) or {}
    ponte = next((c for c in quebrou if c['k'] == 'ponte'), None)
    if ponte:
        alvo = LID if l.get('tipo') == 'estrada' else TC.FECHA.get(LID)
        if alvo in E['lugares'] and not E['lugares'][alvo].get('fechada'):
            ef.append(['lugar', alvo, 'fechada', 'poe', dict(por=TC.POR_PONTE, dia=_dia(E))]); out.append(f"{E['lugares'][alvo]['nome']}: fechada até a ponte ser refeita")
    cai = [f for f in S['L'] if f.get('caiu_em') and f['lado'] != 'A' and f['estado'] == 'saiu']
    if cai:
        cai_ = [x for x in _oc(E).get('cena/caiu') or () if _dia(E) - x['dia'] <= TC.FUNDO_DIAS]
        cai_ += [dict(n=f['nome'], lid=LID, dia=_dia(E), fundo=f['caiu_em'], ind=(f.get('ind') or {}).get('k')) for f in cai]
        ef.append(['mundo', 'oculto', 'cena/caiu', 'poe', cai_]); out.append(f"{_nomes([dict(nome=f['nome']) for f in cai])}: caiu lá embaixo (`cena.py desce` enquanto é cedo)")
    _mole(E, 'variedade', ef, '(segredo do Mestre) o chão mudou', LID)
    if S.get('alarme'): _alarme(E, LID, S['alarme'])
    if eu and _vivo(E, eu) and S.get('fim') != 'B' and any(f.get('id') == eu and f['estado'] == 'pe' for f in S['L']):
        out += _cobra(E, S, LID, tipo, eu, quebrou)
    return out


def _alarme(E, sala, n):
    mz = (E['lugares'].get(sala) or {}).get('masmorra'); m = E['lugares'].get(mz) or {}
    if 'alarme' in m:
        q = min(M.ALARME_MAX, (m.get('alarme') or 0) + n) - (m.get('alarme') or 0)
        if q > 0: _mole(E, 'variedade', [['lugar', mz, 'alarme', 'soma', q]], '(segredo do Mestre) o gongo ecoou', sala)


def _quebrado(nome): return {'a': 'quebrada', 'os': 'quebrados', 'as': 'quebradas'}.get(nome.split(' ', 1)[0], 'quebrado')


def avisa(E, xid, frase):
    """o que se dirá à mesa se este pedido da área se fechar pelo padrão (`_vencidos`, na virada)"""
    _mole(E, 'variedade', [['mundo', 'oculto', 'cena/conta', 'poe', dict(_oc(E).get('cena/conta') or {}, **{xid: frase})]], '(segredo do Mestre) o que dizer quando o prazo passar')


def _vencidos(E):
    tem = _oc(E).get('cena/conta') or {}; cx = E['mundo'].get('caixa') or {}
    fechou = [k for k in tem if (cx.get(k) or {'fim': '?'}).get('fim') is not None]
    if not fechou: return
    for k in fechou:
        x = cx.get(k)
        if x and x['fim'] == x['padrao'] and x['prazo'] < _dia(E): E['turno']['notas'].append(f'(à mesa) o prazo passou: {tem[k]}')
    _mole(E, 'variedade', [['mundo', 'oculto', 'cena/conta', 'poe', {k: v for k, v in tem.items() if k not in fechou} or None]], '(segredo do Mestre) o prazo se fechou')


def _nao_pagou(E, eu, dono):
    import lacos_var
    q = min(2, max(0, E['gente'][eu].get('fama', 0)))
    return ([['pessoa', eu, 'fama', 'soma', -q]] if q else []) + list(lacos_var.farpa_ef(E, dono, 'palavra', 2))


def _conta_vencida(E):
    """o prazo da conta em trabalho: passou, vale o mesmo que não pagar"""
    eu = _E().eu(E)
    if not eu or not _vivo(E, eu): return
    d = _marca(E, eu, 'divida_cena')
    if not d or _dia(E) <= d.get('ate', _dia(E)): return
    q = min(2, max(0, E['gente'][eu].get('fama', 0))); ef = [['pessoa', eu, 'marca.divida_cena', 'poe', None]] + (_nao_pagou(E, eu, d['dono']) if _vivo(E, d.get('dono')) else [])
    if _mole(E, 'variedade', ef, 'o prazo da conta passou sem trabalho', d['lid']):
        E['turno']['notas'].append(f"(à mesa) passou o prazo de pagar {TC.COISA[d['k']]['nome']}: a conta não foi paga" + (f' (fama −{q})' if q else ''))


def _cobra(E, S, LID, tipo, eu, quebrou):
    """vem a conta: quem quebrou paga, em prata ou em ofício, ou fica marcado"""
    import caixa
    est = _E(); out = []
    nossos = {f['nome'] for f in S['L'] if f['lado'] == 'A'}
    meus = [c for c in quebrou if any(i == c['id'] and q in nossos for _, q, i in S.get('conta_cena') or ())]
    meus = [c for c in meus if not c.get('preparo') and not (c['k'] in TC.NA_OFICINA and c['k'] in (_oc(E).get('cena/fixas') or {}).get(LID, ()))]      # o que ele armou, ou é da oficina dele, ninguém cobra
    l = E['lugares'].get(LID) or {}
    lids = [LID] + list(l.get('ponta') or ())
    for c in meus[:1]:
        k = c['k']
        if k not in TC.CONTA: continue
        if k == 'braseiro' and not (tipo in ('casa', 'taverna', 'oficina') and est.sorte(E, f'cena|incendio|{LID}|{k}').randrange(TC.COISA['braseiro']['n']['incendio']) == 0): continue
        gente = _pessoas_de(E, lids, eu)
        if not gente: continue
        dono = gente[est.sorte_fixa(E, f'cena|dono|{LID}|{k}|{_dia(E)}').randrange(len(gente))]
        d = TC.CONTA[k]; nome = E['gente'][dono]['nome']; prata = d['prata']; tem = E['gente'][eu].get('moedas', 0)
        ops = {}; efs = {}
        if prata: ops['a'] = f'pagar {prata} de prata' + ('' if tem >= prata else f' (hoje você tem {tem})'); efs['a'] = [['pessoa', eu, 'moedas', 'soma', -prata], ['pessoa', dono, 'moedas', 'soma', prata]]
        if not _marca(E, eu, 'divida_cena') and not any(x.get('motivo') == 'a conta da briga' and 'b' in x['opcoes'] for _, x in caixa.abertos(E)):      # uma conta em trabalho por vez, aceita ou por aceitar: a segunda apagaria a primeira
            mat = ', '.join(f'{q} de {b}' for b, q in (d.get('materia') or {}).items())
            ops['b'] = f"pagar em trabalho ({d['blocos']} bloco{'s' if d['blocos'] > 1 else ''}{' e ' + mat if mat else ''}, em {TC.CONTA_DIAS * 4} dias; `cena.py paga`)"; efs['b'] = [['pessoa', eu, 'marca.divida_cena', 'poe', dict(k=k, lid=LID, dono=dono, blocos=d['blocos'], ate=_dia(E) + TC.CONTA_DIAS * 4)]]
        perde = min(2, max(0, E['gente'][eu].get('fama', 0)))
        ops['c'] = 'não pagar (' + (f'fama −{perde}; ' if perde else '') + 'quem cobra guarda mágoa)'
        efs['c'] = _nao_pagou(E, eu, dono)
        o_que = f"{TC.COISA[k]['nome']} {_quebrado(TC.COISA[k]['nome'])}"
        if len(ops) < 2:                                            # sem prata que a pague e já com uma conta em trabalho: não há o que escolher, e o preço se diz aqui
            if _mole(E, 'variedade', efs['c'], f'{nome} fica sem a conta: {o_que}', LID): out.append(f"{nome} não recebe por {o_que}, com a outra conta ainda por pagar" + (f': fama −{perde}, e fica a mágoa' if perde else ': fica a mágoa'))
            continue
        try: x = caixa.nova(E, dono, f'que você pague {o_que}', _dia(E) + TC.CONTA_DIAS, ops, efs, 'c', motivo='a conta da briga', tipo='caixa')
        except SystemExit as q: _mole.n += 1; _mole.ultimo = str(q.code)[:200]; x = None
        if x:
            avisa(E, x, f"{nome} ficou sem a conta: {o_que}" + (f' (fama −{perde}, e a mágoa)' if perde else ' (fica a mágoa)')); out.append(f"{nome} vai cobrar {o_que}: veja a caixa, até o Dia {_dia(E) + TC.CONTA_DIAS}")
    return out


@G.em('ermo.terra', 40)
def _terra(E, pid, lid, quer, alvo, recanto, preparo):
    """com preso na mão não se sai ao ermo (a descida pergunta o mesmo no `masmorra.descer`)"""
    r = _F('nao_leva', E, pid) if G.vale(E) else None
    return dict(recusa=r) if r else None


@G.em('viagem.chega', 50)
def _chega(E, pid): return list(_F('chega', E, pid) or ())


@G.em('bloco', 50)
def _bloco(E, pid, esforco, dorme): return list(_F('bloco_ef', E, pid, esforco, dorme) or ())


@G.em('fala.conta', 50)
def _conta_fala(E, pid, ouvinte, degrau, jeito): return list(_F('conta_fala', E, pid, ouvinte, degrau, jeito) or ())


# ==================== A VIRADA, A MESA, O MESTRE ====================
def virada(E):
    if not G.vale(E): return
    hoje = _dia(E); oc = _oc(E)
    ef = []
    for k in [k for k in oc if k.startswith('cena/') and k not in ('cena/fixas', 'cena/lutas', 'cena/degrau', 'cena/preparo', 'cena/conta', 'cena/caiu', 'cena/noticias')]:
        lid = k[5:]; d = oc[k]
        if not isinstance(d, dict): continue
        fica = {kk: v for kk, v in d.items() if not (kk in TC.CONSERTA and hoje - v.get('dia', hoje) >= TC.CONSERTA[kk])}
        if len(fica) != len(d):
            ef.append(['mundo', 'oculto', k, 'poe', fica or None])
            if 'ponte' in d and 'ponte' not in fica:
                alvo = lid if (E['lugares'].get(lid) or {}).get('tipo') == 'estrada' else TC.FECHA.get(lid)
                if alvo in E['lugares'] and (E['lugares'][alvo].get('fechada') or {}).get('por') == TC.POR_PONTE:
                    ef.append(['lugar', alvo, 'fechada', 'poe', None])
    prep = oc.get('cena/preparo') or {}
    novo = {lid: [x for x in v if hoje - x['dia'] <= TC.PREPARO_DIAS or x.get('k') == 'porta'] for lid, v in prep.items()}
    novo = {k: v for k, v in novo.items() if v}
    if novo != prep: ef.append(['mundo', 'oculto', 'cena/preparo', 'poe', novo or None])
    cai = [x for x in oc.get('cena/caiu') or () if hoje - x['dia'] <= TC.FUNDO_DIAS]
    if len(cai) != len(oc.get('cena/caiu') or ()): ef.append(['mundo', 'oculto', 'cena/caiu', 'poe', cai or None])
    _mole(E, 'variedade', ef, '(segredo do Mestre) o chão se refaz')
    _conta_vencida(E); _vencidos(E)
    _noite_armada(E)
    _noticias(E)
    n = oc.get('cena/lutas') or 0; tem = _oc(E).get('cena/degrau') or 0
    if min(TC.DEGRAU_MAX if n >= 8 else min(4, n + 1), tem + 1) > tem and n:
        import fila
        _mole(E, 'variedade', fila.espera_ef(E, 'cena'), '(segredo do Mestre) a novidade espera a vez')
    _F('dia', E)


def _noite_armada(E):
    """criança, bicho e vizinho também passam onde se armou: por noite, 1 em 20 de pegar quem não devia"""
    est = _E(); eu = est.eu(E)
    for lid, v in (_oc(E).get('cena/preparo') or {}).items():
        if not v or not eu or est.sorte(E, f'cena|arma|{lid}').randrange(20): continue
        gente = _pessoas_de(E, [lid], eu)
        if not gente: continue
        import gente as GE
        quem = gente[est.sorte(E, f'cena|arma|quem|{lid}').randrange(len(gente))]
        x = GE.lembra(E, quem, eu, 'a sua armação me pegou na noite', -2)
        ef = list(x) if isinstance(x, list) else []
        _mole(E, 'variedade', ef, f"{E['gente'][quem]['nome']} se machucou na armação", lid)


def _noticias(E):
    """as duas notícias da entrada (o ponteiro da ponte, o moleiro do cachimbo): só se ele está por perto, uma vez"""
    import noticias, fila
    est = _E(); eu = est.eu(E)
    if not eu or not _vivo(E, eu): return
    feitas = _oc(E).get('cena/noticias') or []
    for dia, lid, texto, vez in ((463, 'ponte_da_cruz', 'em Ponte da Cruz o ponteiro procura ferreiro: a corda do meio da ponte está gasta', True),
                                 (490, 'pinhal_do_ferro', 'um moleiro de fora riu do cachimbo de alguém em Pinhal do Ferro, e não explicou por quê', False)):
        if _dia(E) < dia or str(dia) in feitas or lid not in E['lugares'] or not _perto(E, E['gente'][eu]['lugar'], lid): continue
        if vez and not fila.vez(E, 'cena'): _mole(E, 'variedade', fila.espera_ef(E, 'cena'), '(segredo do Mestre) a notícia espera a vez'); continue
        ef = list(noticias.nova(E, lid, texto, peso=1))
        ef.append(['mundo', 'oculto', 'cena/noticias', 'poe', (_oc(E).get('cena/noticias') or []) + [str(dia)]])
        if vez: ef += fila.marca_ef(E, 'cena', 'ponteiro')
        _mole(E, 'noticia', ef, texto, lid)


def _perto(E, a, b):
    import regiao
    if a == b: return True
    s = regiao.saltos(E, a, so_abertas=False)
    return isinstance(s, dict) and s.get(b) is not None and (s[b] if not isinstance(s[b], (list, tuple)) else len(s[b])) <= 2


def _chao_de(E, pid):
    lid, tipo = lid_de(E, pid)
    return lid, tipo, do_lugar(E, lid, tipo)


def mesa(E):
    if not G.vale(E): return []
    L = []; eu = _E().eu(E)
    if eu and _vivo(E, eu) and (_oc(E).get('cena/degrau') or 0) >= 1:
        lid, tipo, C = _chao_de(E, eu)
        vis = [c['nome'].split(' ', 1)[-1] for c in C if not c['oculta']][:3]
        if vis: L.append('o chão aqui: ' + ', '.join(vis) + ' (`cena.py lugar`)')
    x = _F('linha_mesa', E)
    if x: L.append(x)
    L += list(getattr(_mod('indole'), 'linha_mesa', lambda E: [])(E) or ())
    out = []; n = 0
    for x in L:
        n += len(x.encode()) + 1
        if n > 250: break
        out.append(x)
    return out


def so_mestre(E):
    if not G.vale(E): return []
    L = []
    if _mole.n: L.append(f'cena: {_mole.n} evento(s) recusado(s); o último: {_mole.ultimo}')
    for x in _oc(E).get('cena/preparo') or {}: L.append(f'cena: armado em {x}')
    return L + list(_F('linhas_mestre', E) or ())


def efeitos_entrada(E):
    """a entrada no save: só o chão com nome e o contador em zero (nada toca a ficha, nenhum passado, nenhuma prata)"""
    import tabelas_segredo as TS
    fixas = {lid: [k for k in v] for lid, v in TC.FIXAS.items() if lid in E['lugares']}
    eu = _E().eu(E)
    if eu:
        of = E['gente'][eu].get('lugar')
        o = _mod('oficina_propria')
        if o and hasattr(o, 'onde'): of = o.onde(E, eu) or of
        if of in E['lugares']: fixas.setdefault(of, []); fixas[of] += [k for k in TC.NA_OFICINA if k not in fixas[of]]
    for lid, d in (TS.CENA.get('FIXAS_MESTRE') or {}).items():
        if lid in E['lugares']: fixas.setdefault(lid, []).insert(0, dict(d))
    ef = [['mundo', 'oculto', 'cena/fixas', 'poe', fixas], ['mundo', 'oculto', 'cena/lutas', 'poe', 0], ['mundo', 'oculto', 'cena/degrau', 'poe', 0]]
    ef += list(_F('efeitos_entrada', E) or ())
    return [('mestre', ef, '(segredo do Mestre) o chão tem nome', None)]


# ==================== OS COMANDOS ====================
def _c_lugar(E, eu):
    lid, tipo, C = _chao_de(E, eu)
    print(f"{E['lugares'][lid]['nome']}:")
    if not C: print('  nada que se mexa, à primeira vista'); return
    for c in C:
        k = c['k']
        if c['oculta'] and not _sabe_cena(E, eu, k):
            if E['gente'][eu].get('atributos', {}).get('Percepção', 0) > 40: print(f"  {TC.COISA[k]['sinal']}")
            continue
        print(f"  {c['nome']} (casa {c['x']})" + (f": {TC.COISA[k]['faz']}" if _sabe_cena(E, eu, k) else ': ?'))
    if (E['lugares'].get(lid) or {}).get('tipo') in M.POVOADOS and lid == E['gente'][eu]['lugar'] and not _E().fora(E, eu): print('  dá para armar (`cena.py prepara COISA`):'); print('\n'.join(_armacoes()))
    prep = (_oc(E).get('cena/preparo') or {}).get(lid)
    if prep: print('  armado por você: ' + ', '.join(TC.PREPARO[x['k']]['diz'] for x in prep))


def _armacoes():
    """cada armação com o que gasta, quanto demora e quanto dura"""
    out = []
    for k, d in TC.PREPARO.items():
        mat = ' ou '.join(', '.join(f'{n} de {b}' for b, n in g.items()) for g in [d['gasta']] + ([d['ou']] if d.get('ou') else []) if g) or 'nenhuma matéria'
        out.append(f"  {k} ({d['diz']}): {mat}; {d['blocos']} bloco{'s' if d['blocos'] > 1 else ''}; " + ('fica para sempre' if d.get('sempre') else f'vale {TC.PREPARO_DIAS} dias, ou uma luta'))
    return out


def _c_prepara(E, eu, a):
    import ato
    if not a: print('o que se arma, até duas coisas no mesmo lugar:'); print('\n'.join(_armacoes())); return
    est = _E(); est.presente(E, eu, 'armar nada')
    if len(a) != 1 or a[0] not in TC.PREPARO: sys.exit('uso: python3 cena.py prepara ' + '|'.join(TC.PREPARO))
    k = a[0]; d = TC.PREPARO[k]; p = E['gente'][eu]; lid = p['lugar']
    l = E['lugares'].get(lid) or {}
    if l.get('tipo') not in M.POVOADOS: sys.exit('só se arma em casa, na oficina ou na porta que se guarda (num povoado)')
    prep = dict(_oc(E).get('cena/preparo') or {}); v = list(prep.get(lid) or [])
    if any(x['k'] == k for x in v): sys.exit('já está armado')
    if len(v) >= 2: sys.exit('já há duas coisas armadas ali')
    opcoes = [d['gasta']] + ([d['ou']] if d.get('ou') else [])
    tira = lambda: next((t for t in (_do_saco(E['gente'][eu].get('carga') or {}, g) for g in opcoes) if t is not None), None)
    falta = ' ou '.join(', '.join(f'{n} de {b}' for b, n in g.items()) for g in opcoes)
    if tira() is None: sys.exit('falta: ' + falta)
    n, pq = ato.passa(E, eu, d['blocos'], 'trabalhar', 'leve', None, f"arma {d['diz']}", para=False)
    if n < d['blocos'] or not _vivo(E, eu): estado_grava(E); print(f'não terminou: {pq}'); return
    gasta = tira()                                                  # no caminho dos blocos a carga pode ter mudado (comeu)
    if gasta is None: estado_grava(E); print('não armou: já não há na carga ' + falta); return
    v.append(dict(k=k, dia=_dia(E), x=2)); prep[lid] = v
    ef = [['mundo', 'oculto', 'cena/preparo', 'poe', prep]] + [['pessoa', eu, f'carga.{b}', 'soma', -q] for b, q in gasta]
    est.aplica(E, 'variedade', ef, onde=lid, quem=(eu,), texto=f"{p['nome']} arma {d['diz']}")
    est.grava(E)
    gastou = ', '.join(f'{q} de {est.nome_bem(b)}' for b, q in gasta)
    print((f"armado: {d['diz']} (vale {TC.PREPARO_DIAS} dias)" if not d.get('sempre') else f"feito: {d['diz']}") + (f'; gastou {gastou}' if gastou else ''))


def estado_grava(E): _E().grava(E)


def _do_saco(carga, gasta):
    """{base: quanto} tirado da carga, da categoria menor para a maior (a matéria se guarda como `metal:1`): [(bem, quanto)], ou None se não há"""
    out = []
    for base, n in gasta.items():
        for b in sorted(x for x in carga if x.partition(':')[0] == base):
            q = min(n, int(carga[b]))
            if q > 0: out.append((b, q)); n -= q
            if not n: break
        if n: return None
    return out


def _c_desce(E, eu):
    import ato
    est = _E(); lid = lid_de(E, eu)[0]
    L_ = [x for x in _oc(E).get('cena/caiu') or () if x['lid'] == lid and _dia(E) - x['dia'] <= TC.FUNDO_DIAS]
    if not L_: sys.exit('não há quem buscar lá embaixo aqui')
    n, pq = ato.passa(E, eu, 1, 'trabalhar', 'pesado', None, 'desce atrás de quem caiu', para=False)
    if n < 1 or not _vivo(E, eu): est.grava(E); print(f'não desceu: {pq}'); return
    achou = []
    velho = _oc(E).get('presos') or {}; R_ = list(velho.get('L') or [])
    for x in L_:
        vivo = x['fundo'] < 3 or est.sorte(E, f"cena|desce|{x['n']}|{x['dia']}").randrange(3) > 0
        achou.append(f"{x['n']}: " + ('vivo, quebrado' if vivo else 'só o sangue'))
        if vivo and not any(y['n'] == x['n'] for y in R_): R_.append(dict(n=x['n'], ind=x.get('ind'), nv=1, como='caido'))
    presos = dict(dict(mo='soldo', cabo=None, estrada=None, fora=False, anda=False), **velho)
    presos.update(dia=_dia(E), bloco=E['relogio']['bloco'], lid=lid, L=R_)
    fica = [x for x in _oc(E).get('cena/caiu') or () if x not in L_]
    ef = [['mundo', 'oculto', 'cena/caiu', 'poe', fica or None]] + ([['mundo', 'oculto', 'presos', 'poe', presos]] if R_ else [])
    est.aplica(E, 'variedade', ef, onde=lid, quem=(eu,), texto='desce atrás de quem caiu'); est.grava(E)
    print('\n'.join(achou))
    if R_: print('para decidir o destino: `indole.py presos`')


def _c_paga(E, eu):
    import ato
    est = _E(); est.presente(E, eu, 'pagar em trabalho'); d = _marca(E, eu, 'divida_cena')
    if not d: sys.exit('não há conta em trabalho a pagar')
    if E['gente'][eu]['lugar'] not in [d['lid']] + list((E['lugares'].get(d['lid']) or {}).get('ponta') or ()): sys.exit(f"a conta se paga em {E['lugares'].get(d['lid'], {}).get('nome', d['lid'])}")
    mat = TC.CONTA[d['k']].get('materia') or {}
    falta = ', '.join(f'{q} de {b}' for b, q in mat.items())
    if _do_saco(E['gente'][eu].get('carga') or {}, mat) is None: sys.exit(f'falta na carga: {falta}')
    n, pq = ato.passa(E, eu, d['blocos'], 'trabalhar', 'leve', None, 'paga em trabalho o que quebrou', para=False)
    if n < d['blocos'] or not _vivo(E, eu): est.grava(E); print(f'não terminou: {pq}'); return
    bens = _do_saco(E['gente'][eu].get('carga') or {}, mat)
    if bens is None: est.grava(E); print(f'não pagou: já não há na carga {falta}'); return
    ef = [['pessoa', eu, 'marca.divida_cena', 'poe', None]] + [['pessoa', eu, f'carga.{b}', 'soma', -q] for b, q in bens]
    if d['k'] == 'ponte':
        ef.append(['pessoa', eu, 'fama', 'soma', 2])
        for k in [x for x in _oc(E) if x == f"cena/{d['lid']}" and 'ponte' in (_oc(E)[x] or {})]:
            ef.append(['mundo', 'oculto', k, 'poe', {a: b for a, b in _oc(E)[k].items() if a != 'ponte'} or None])
            alvo = k[5:] if (E['lugares'].get(k[5:]) or {}).get('tipo') == 'estrada' else TC.FECHA.get(k[5:])
            if alvo in E['lugares'] and (E['lugares'][alvo].get('fechada') or {}).get('por') == TC.POR_PONTE: ef.append(['lugar', alvo, 'fechada', 'poe', None])
    import gente as GE
    if _vivo(E, d.get('dono')): x = GE.lembra(E, d['dono'], eu, 'pagou o que quebrou', 1); ef += list(x) if isinstance(x, list) else []
    est.aplica(E, 'variedade', ef, onde=d['lid'], quem=(eu,), texto='paga em trabalho o que quebrou'); est.grava(E)
    print('pago' + (': ' + ', '.join(f'{q} de {est.nome_bem(b)}' for b, q in bens) if bens else '') + '.')


@G.na_tela
def comando(a):
    est = _E(); E = est.carrega()
    if not a or a[0] not in ('lugar', 'prepara', 'desce', 'paga', 'mestre'): sys.exit('uso: python3 cena.py lugar | prepara COISA | desce | paga | mestre')
    if not G.vale(E): sys.exit('este mundo não tem a etapa da variedade')
    if a[0] == 'mestre': print('SÓ O MESTRE'); print('\n'.join(so_mestre(E)) or 'nada'); return
    eu = est.eu(E)
    if not eu or not _vivo(E, eu): sys.exit('não há personagem vivo')
    if a[0] == 'lugar':
        if len(a) != 1: sys.exit('uso: python3 cena.py lugar')
        _c_lugar(E, eu); return
    est.sem_luta(E)
    if a[0] == 'prepara': _c_prepara(E, eu, a[1:])
    elif a[0] == 'desce':
        if len(a) != 1: sys.exit('uso: python3 cena.py desce')
        _c_desce(E, eu)
    else:
        if len(a) != 1: sys.exit('uso: python3 cena.py paga')
        _c_paga(E, eu)


if __name__ == '__main__':
    G.tela_inteira()
    import cena; cena.comando(sys.argv[1:])
