#!/usr/bin/env python3
"""ramos_presa.py — (variedade, área 10, 3ª leva) a pergunta `presa`: Flecha Só e Batida. Só se fala com ele pelos ganchos, por ramos.py, e por quatro linhas (variedade): luta.golpe e luta._turno (um golpe
por rodada), caca._abre (o bicho grande não se procura sozinho) e unica_oficio.surpresa (sozinho não surpreende). Os números e a tela em tabelas_ramos_presa.py."""
import copy, sys
import estado, pessoas, ganchos as G, tabelas as T, tabelas_ramos as TR, tabelas_ramos_presa as TP


def _R(): import ramos; return ramos
def _RM(): import ramos_mundo; return ramos_mundo
def _L(): import luta; return luta
def hoje(E): return E['relogio']['dia']
def _g(E, k): return E['gente'].get(k) or {}
def _nm(E, k): return _g(E, k).get('nome') or k
def _vivo(E, k): return _g(E, k).get('estado') == 'vivo'
def _marca(E, k): return _g(E, k).get('marca') or {}
def _le(E, k, d=None): return copy.deepcopy(_R().le(E, k, d))
def _poe(k, v): return _R().poe(k, v)
def _nada(t): sys.exit(t.rstrip('.') + '. Nada mudou.')
def _esp(k): return (estado.especie(k) or {}).get('nome', k)


def _liga():
    RM, R = _RM(), _R(); T_ = RM.T
    T_.CUMPRE_COM.update(TP.CUMPRE_COM)
    T_.COM_MOTIVO = tuple(T_.COM_MOTIVO) + tuple(k for k in TP.COM_MOTIVO if k not in T_.COM_MOTIVO)
    for k, v in TP.AJUSTE.items(): TR.LADOS[k].update(v)
    if getattr(RM, '_presa', False): return
    RM._presa = True; virada0 = R.virada

    def virada(E):
        L = virada0(E)
        if G.vale(E): _vira(E)
        return L
    R.virada = virada


# =====================================================================================================
# FLECHA SÓ, na luta. f['ramo']: olha = [parte, turno em que olhou, de graça], bate_r = a rodada do golpe, vazio = o último turno sem golpe, mira = a parte do golpe aberto
# =====================================================================================================
def _e_so(f): return bool(f.get('ramo') and _R()._tem(f, 'flecha_so'))
def _so(S, f): return _e_so(f) and not f['ramo'].get('soltos')      # soltos: o solto na Plena pediu `golpes soltos` (todos os golpes, sem o peso)


def parado(S, f):
    """(luta.golpe, luta._turno) quem é da Flecha Só não golpeia agora: já golpeou nesta rodada, está olhando, ou nos turnos vazios. Devolve o porquê, ou None"""
    if not _so(S, f): return None
    r = f['ramo']; o = r.get('olha')
    if o and o[1] == f['turnos_n'] and not o[2]: return 'está olhando'
    if r.get('bate_r') == S['r']: return 'já deu o golpe da rodada'
    if f['turnos_n'] <= r.get('vazio', -1): return 'está nos turnos vazios'
    return None


def golpeia(S, a):
    """(luta.golpe, linha variedade) False: este golpe não sai"""
    if parado(S, a): return False
    a['ramo_bateu_r'] = S['r']
    if _so(S, a): a['ramo']['bate_r'] = S['r']
    return True


def _pronto(S, f):
    """a parte que o golpe de agora pega, ou None"""
    o = f['ramo'].get('olha') if _so(S, f) else None
    return o[0] if o and (o[1] == f['turnos_n'] - 1 or o[2] and o[1] == f['turnos_n']) else None


@G.em('luta.dado', 70)
def _dado(j, S, a, e, w, df, bon):
    p = _pronto(S, a) if not w.get('area') else None
    if not p: return j
    r = a['ramo']; de_graca = r.pop('olha')[2]
    S['gv']['parte'] = p; r['mira'] = p; r['vazio'] = a['turnos_n'] + (TP.VAZIO_GRATIS if de_graca else TP.VAZIO)
    r['fresta'] = not de_graca
    return dict(j, total=max(j['total'], df) if not de_graca else j['total'] + TP.GRATIS_ACERTO, falha=False)


@G.em('luta.protecao', 60)
def _protecao(prot, S, a, e, w, pc): return prot * TP.FRESTA if S.get('ramo_ha') and a.get('ramo') and a['ramo'].get('mira') and a['ramo'].get('fresta') else prot


@G.em('luta.pilha', 56)
def _pilha(S, a, e, w): return TP.mais(w) if _so(S, a) else 0


def _perde(S, e):
    if _so(S, e) and e['ramo'].get('olha'): e['ramo'].pop('olha'); _L().diz(S, f"    {e['nome']} foi tocado: o turno de olhar se perdeu")


@G.em('luta.golpeou', 62)
def _golpeou(S, a, e, w, dano, parte):
    if not S.get('ramo_ha'): return
    m = a['ramo'].pop('mira', None) if a.get('ramo') else None
    if m and dano > 0 and e.get('bicho'): e['ramo_so'] = m
    if dano > 0: _perde(S, e)


@G.em('luta.errou', 62)
def _errou(S, a, e, w):
    if S.get('ramo_ha') and a.get('ramo'): a['ramo'].pop('mira', None)


@G.em('luta.feiticou', 62)
def _feiticou(S, a, e, dano, k, elemento):
    if S.get('ramo_ha'): _perde(S, e)


def _inimigos(S, f): return [o for o in S['L'] if o['estado'] == 'pe' and o['lado'] != f['lado']]
def _gratis(S, f): return S['r'] <= 1 and bool(S.get('surpresa')) and S['surpresa'] != f['lado'] and f['ramo'].get('fundo') == 'remate' and not f['ramo']['usos'].get('so_gratis')


def _nao_olha(S, f):
    """o porquê de não poder olhar agora, ou None"""
    L = _L()
    if f['turnos_n'] < f['ramo'].get('vazio', -1): return 'ainda está nos turnos vazios'      # no último vazio já se pede para o turno que vem
    if f['ramo'].get('olha'): return 'já olhou: o golpe é no próximo turno'
    if 'neblina' in S['tempo']: return 'na neblina não se escolhe a parte'
    if any(L.dist(f, o) <= 1 for o in _inimigos(S, f)) and not _gratis(S, f): return 'há inimigo colado'
    return None


def _parte(t):
    s = _R()._sem(' '.join(t.split()))
    for nomes, p in ((('cabeca',), 'cabeça'), (('tronco', 'corpo', 'peito'), 'tronco'), (('braco', 'bracos', 'patas da frente', 'pata da frente'), 'braços'), (('perna', 'pernas', 'patas de tras', 'pata de tras'), 'pernas')):
        if s in nomes: return p
    return None


@G.em('luta.ordem', 34)
def _ordem(S, f, txt):
    s = ' '.join(txt.split())
    if _R()._sem(s) in ('golpes soltos', 'um golpe so', 'golpe so') and _e_so(f):
        if f['ramo'].get('fundo') != 'solto': _nada('quem é da Flecha Só dá um golpe por rodada (só quem ficou solto na Plena muda isso)')
        if f['ramo'].get('bate_r') == S['r'] or f['ramo'].get('olha') or f['turnos_n'] < f['ramo'].get('vazio', -1): _nada(f"{f['nome']} já está no golpe dele: na próxima rodada")
        quer = _R()._sem(s) == 'golpes soltos'
        if bool(f['ramo'].get('soltos')) == quer: _nada('já é assim')
        if not quer and f.get('ramo_bateu_r') == S['r']: _nada(f"{f['nome']} já golpeou nesta rodada: na próxima")
        if quer: f['ramo']['soltos'] = True
        else: f['ramo'].pop('soltos', None)
        return f"{f['nome']} " + ('solta os golpes: todos os da rodada, sem o peso a mais' if quer else 'volta a um golpe só por rodada, com o peso a mais')
    if _R()._sem(s).startswith('uma '): s = s[4:]      # o motor já tira o artigo
    if _R()._sem(s).split()[:1] != ['so'] or not _so(S, f): return None
    p = _parte(s[2:])
    if not p: _nada('uma só o quê? cabeça, tronco, braços ou pernas')
    q = _nao_olha(S, f)
    if q: _nada(f"{f['nome']}: {q}")
    if _gratis(S, f):
        f['ramo']['olha'] = [p, f['turnos_n'] + 1, True]; f['ramo']['usos']['so_gratis'] = True
        return f"{f['nome']} já tinha olhado: o próximo golpe é na parte escolhida ({p}), sem gastar o turno"
    S['ordens'][f['nome']] = dict(acao='var', ac=('so', p), diz='uma só ' + p, antes=S['ordens'].get(f['nome']) or {})
    return ''


@G.em('luta.acao', 51)
def _acao(S, f, ac):
    if not ac or ac[0] != 'so': return False
    po = S['ordens'].get(f['nome'])
    if po and list(po.get('ac') or []) == list(ac):
        if po.get('antes'): S['ordens'][f['nome']] = po['antes']
        else: S['ordens'].pop(f['nome'])
    if not _so(S, f): return True
    q = _nao_olha(S, f) or ('já golpeou' if f['ramo'].get('bate_r') == S['r'] else None)
    if q: _L().diz(S, f"  {f['nome']} não olha: {q}"); return True
    f['ramo']['olha'] = [ac[1], f['turnos_n'], False]; f['var_mais'] = 1 if f['fol'] > 0 else 0
    _L().diz(S, f"  {f['nome']} fica parado, olhando ({ac[1]})"); return True


def _melhor(S, f):
    """a parte que o robô escolhe: a menos protegida do inimigo mais perto; a cabeça no empate"""
    o = min(_inimigos(S, f), key=lambda x: _L().dist(f, x)); P = o.get('partes') or {}
    return min(('cabeça', 'tronco', 'braços', 'pernas'), key=lambda p: (P.get(p) or {}).get('cat', -1))


@G.em('luta.turno', 56)
def _turno(S, f):
    if not _so(S, f): return
    o = f['ramo'].get('olha')
    if o and o[1] < f['turnos_n'] - 1: f['ramo'].pop('olha')      # passou o turno do golpe: olhou à toa
    if not f.get('controla') and _gratis(S, f) and _inimigos(S, f): f['ramo']['olha'] = [_melhor(S, f), f['turnos_n'], True]; f['ramo']['usos']['so_gratis'] = True


@G.em('luta.decide', 46)
def _decide(S, f, pagou):
    if not _so(S, f): return None
    ini = _inimigos(S, f)
    if not ini: return None
    if parado(S, f): return ('folego',) if f['fol'] < f['folmax'] else ('espera',)
    if pagou or _pronto(S, f) or _nao_olha(S, f): return None
    L = _L(); w = L.arma_de(S, f); perto = min(L.dist(f, o) for o in ini); passo = T.PASSO * T.ACOES
    if f['turnos_n'] <= f['ramo'].get('vazio', -1) or f.get('chao') or f.get('sem_arma'): return None
    if w.get('distancia'): return None      # quem atira ganha mais atirando: o turno de olhar é para a parte que se quer inteira
    return ('so', _melhor(S, f)) if 1 + T.PASSO < perto <= w['alcance'] + passo + T.PASSO else None      # ninguém o toca neste turno, e no próximo ele alcança


@G.em('luta.alvo', 61)
def _alvo(S, f, limpos):
    """quem pensa vai em quem está olhando: tocado, ele perde o turno"""
    if not S.get('ramo_ha') or f.get('bicho') or 'sem vida' in (f.get('tracos') or ()): return None
    return next((x for x in limpos if _so(S, x[0]) and x[0]['ramo'].get('olha')), None)


@G.em('luta.opcoes', 56)
def _opcoes(S, f):
    if not f.get('ramo') or not _R()._tem(f, 'flecha_so') or not _inimigos(S, f): return []
    q = _nao_olha(S, f)
    return [dict(k='ramo/flecha_so', nome='uma só', ordem='uma só cabeça', faz=f'o golpe deste turno vai nessa parte, com +{TP.GRATIS_ACERTO} no acerto' if _gratis(S, f) else 'o golpe do próximo turno não erra, vai nessa parte e acha a fresta; depois, 2 turnos sem golpe', preco='sem gastar o turno' if _gratis(S, f) else '1 turno parado', pode=not q, porque=q or '')]


@G.em('luta.linha', 56)
def _linha(S, f):
    if not _so(S, f): return []
    r = f['ramo']; n = r.get('vazio', -1) - f['turnos_n']
    return [f"olhando ({r['olha'][0]})"] if r.get('olha') else [f"{n} turno{'s' if n > 1 else ''} sem golpe"] if n > 0 else []


@G.em('luta.ato', 57)
def _ato(S, f, ac): return ('fica parado, escolhendo onde bater', 'ficam parados, escolhendo onde bater') if ac and ac[0] == 'so' else None


# ---------- o despojo e a presa que fugiu ferida ----------
@G.em('luta.depois', 45)
def _depois(E, S):
    """depois de feras (30) e antes do despojo: a parte olhada não se estraga; do bicho comum, a unidade a mais do jeito sai sempre"""
    L = []
    if not G.vale(E) or not S.get('mundo'): return L
    R = _R(); eu = estado.eu(E)
    if any(f.get('ramo_so') for f in S['L']):
        import chefes as H
        ult = _le(E, 'feras/ult') or {}; muda = False
        for f in S['L']:
            u = ult.get(f['nome']); p = f.get('ramo_so')
            if not p or u is None: continue
            pts = dict(u.get('partes') or {})
            if f.get('chefe_k'):
                q = H.C.GRAVE.get(p)
                if q and q not in pts and any(x[0] == q for x in H.C.DEIXA[f['chefe_k']][0]): pts[q] = 1; L.append(f"{f['nome']}: a parte que você olhou saiu inteira")
            elif not pts: pts = {'couro': 1}
            if pts != (u.get('partes') or {}): u['partes'] = pts; muda = True
        if muda: R.ap_s(E, 'variedade', [_poe('feras/ult', ult)], '(segredo do Mestre) a parte inteira')
    s = _marca(E, eu).get('caca') if eu and _vivo(E, eu) else None
    if isinstance(s, dict) and s.get('ermo') and 'flecha_so' in R._lados(_g(E, eu)):
        k = (s.get('encontro') or {}).get('especie')
        fug = [f for f in S['L'] if f['lado'] == 'B' and f['estado'] == 'fugiu' and f.get('feridas') and f['pv'] > 0]
        if k and fug and any(f['nome'] == x.get('nome') and f.get('ramo') for f in S['L'] for x in [_g(E, eu)]) and not _R().atual(E, eu).get('dev'):
            ef = [_poe(f'ramos/motivo/{eu}/flecha_so', [hoje(E), eu, f'{_esp(k)} fugiu ferido de você']), _poe(f'ramos/presa/{eu}', [k, s['ermo'], hoje(E)])]
            R.ap_s(E, 'variedade', ef, 'a presa que fugiu ferida', (eu,))
    b = _le(E, f'ramos/batida/{eu}') if eu else None
    if b and b.get('usada') and b['dia'] >= hoje(E) - 1: L += _toca(E, S, eu, b, s)
    return L


# =====================================================================================================
# A BATIDA
# =====================================================================================================
def _com(E, eu):
    """quem está com ele fora de casa (na caça, na estrada, lá embaixo)"""
    m = _marca(E, eu)
    for k in ('caca', 'viagem', 'masmorra'):
        s = m.get(k)
        if isinstance(s, dict): return [c for c in s.get('com') or [] if _vivo(E, c)]
    return None


def _so_batida(E, p): return bool(p) and _R().fecha(E, p, 'batida')


def nao_surpreende(E, pid):
    """(unica_oficio.surpresa, linha variedade) quem é da Batida e está sozinho não pega ninguém de surpresa"""
    return G.vale(E) and _vivo(E, pid) and _so_batida(E, _g(E, pid)) and not _com(E, pid)


def nao_procura(E, pid, alvo, com):
    """(caca._abre, linha variedade) o porquê de não sair à caça deste bicho, ou None"""
    import tabelas_bichos as TB
    if com or not G.vale(E) or not _so_batida(E, _g(E, pid)): return None
    g = (estado.especie(alvo) or {}).get('grau') if alvo and alvo != 'toca' else 'C' if alvo else None
    return f"quem é da Batida não sai sozinho atrás de bicho de grau C para cima ({_esp(alvo) if alvo != 'toca' else 'uma toca'}): leve alguém com `com=`. Nada mudou." if g and TB.GRAUS.index(g) >= TB.GRAUS.index('C') else None


def _ermos_perto(E, lid):
    """o ermo e os que têm um povoado vizinho em comum com ele (uma estrada dali)"""
    import caca
    viz = [v for v in E['lugares'][lid].get('vizinhos') or [] if v in E['lugares']]
    return sorted({lid} | {x for v in viz for x in caca.ermos(E, v)} | {v for v in viz if caca.e_ermo(E, v)})


@G.em('ermo.encontro', 61)
def _encontro(enc, E, pid, L):
    s = _marca(E, pid).get('caca'); R = _R()
    if not isinstance(s, dict) or not enc: return enc
    a = _le(E, f'ramos/presa/{pid}')
    if a and enc.get('especie') == a[0] and s.get('ermo') == a[1] and hoje(E) > a[2] - 1 and 'flecha_so' in R._lados(_g(E, pid)):
        e2, l2 = _RM().cumpre(E, pid, 'flecha_so', [])
        if e2: R.ap_s(E, 'classe', e2 + [_poe(f'ramos/presa/{pid}', None)], 'achou a presa que fugiu ferida', (pid,)); L += l2
    if enc.get('viu') != 'caçador' or enc.get('toca'): return enc
    o = _le(E, f'ramos/ouviu/{pid}'); q = None
    if nao_surpreende(E, pid): q = 'sozinho, quem é da Batida não chega calado: o bicho viu você'
    elif o and o[0] == hoje(E) and s.get('ermo') in o[1]: q = 'a batida de hoje se ouviu até aqui: o bicho já estava à espera'
    if not q: return enc
    L.append(q[0].upper() + q[1:] + '.'); return dict(enc, viu='bicho', investe=False, persegue=False)


def _dist_B(S): a = [f['x'] for f in S['L'] if f['lado'] == 'A']; b = [f['x'] for f in S['L'] if f['lado'] == 'B']; return min(b) - max(a)


def posta(S, lado, borda, casas):
    """põe a distância (longe, perto) e as casas dos seus. `lado`: o de quem faz a batida; casas {nome: N para a frente}. Ninguém passa do inimigo nem entra onde não cabe"""
    dele = 'B' if lado == 'A' else 'A'; sinal = 1 if lado == 'A' else -1; larg = S['lugar'].get('largura') or 99
    meus = [f for f in S['L'] if f['lado'] == lado]; ini = [f for f in S['L'] if f['lado'] == dele]
    frente = (max if lado == 'A' else min)(f['x'] for f in meus); ponta = (min if lado == 'A' else max)(f['x'] for f in ini)
    if borda: d = sinal * T.INICIO[borda] - (ponta - frente); [f.__setitem__('x', f['x'] + d) for f in ini]; ponta += d
    for f in meus:
        n = max(0, min(TP.CASAS, int(casas.get(f['nome'], 0))))
        if not n: continue
        x = f['x'] + sinal * n
        if n > 0 and (ponta - x) * sinal < TP.FOLGA:      # ninguém começa a menos disto do inimigo; quem já estava mais perto fica
            x = ponta - TP.FOLGA * sinal
            if (x - f['x']) * sinal <= 0: continue
        while abs(x - f['x']) and sum(o.get('ocupa', 1) for o in meus if o is not f and o['x'] == x) + f.get('ocupa', 1) > larg: x += 1 if x < f['x'] else -1
        f['x'] = x


def _da_batida(S, lado): return [f for f in S['L'] if f['lado'] == lado and _R()._tem(f, 'batida')]
def _chefe(S, lado): return any(f['lado'] == lado and (f.get('chefe_k') or f.get('chefe')) for f in S['L'])


def casas_do_robo(S, lado):
    """a batida de quem o jogador não comanda: os companheiros dele que não atiram começam 2 à frente; o inimigo entra por onde entraria"""
    dono = _da_batida(S, lado)[0]
    return None, {f['nome']: 2 for f in S['L'] if f['lado'] == lado and f is not dono and not _L().arma_de(S, f).get('distancia')}


@G.em('luta.cenario', 60)
def _cenario(E, S, C):
    if not G.vale(E) or S.get('duelo') or C.get('duelo'): return
    R = _R(); eu = estado.eu(E); A = [f for f in S['L'] if f['lado'] == 'A']; f = next((x for x in A if x.get('id') == eu), None)
    if f and len(A) == 1 and S.get('surpresa') == 'B' and _so_batida(E, _g(E, eu)): S['surpresa'] = None; S['log'].append(f"  sozinho, {f['nome']} não pega ninguém de surpresa")
    k = f'ramos/batida/{eu}'; b = _le(E, k); outro = bool(_da_batida(S, 'B')) and sum(x['lado'] == 'B' for x in S['L']) > 1
    vale = b and not b.get('usada') and b['dia'] == hoje(E) and f and len(A) > 1 and b['onde'] == (_ermo_de(E, eu) or estado.onde(E, eu)) and S.get('surpresa') != 'A' and R.ativo(E, eu, 'batida')
    if vale and outro: S['log'].append('  do outro lado também há gente da Batida: as bordas ficam como estavam'); R.ap_s(E, 'variedade', [_poe(k, None)], 'a batida desfeita', (eu,)); return
    if vale:
        borda = None if _chefe(S, 'B') else b.get('borda')
        posta(S, 'A', borda, {_nm(E, q): n for q, n in b.get('casas', {}).items()})
        S['log'].append('  a batida: ' + ('o chefe não corre, e entra por onde quer; ' if b.get('borda') and not borda else f'o bicho entra {borda}; ' if borda else '') + 'cada um no seu lugar')
        ef = [_poe(k, dict(b, usada=True, quem=[x['id'] for x in A if x.get('id')]))]; er = _ermo_de(E, eu); ef.append(_poe(f'ramos/ouviu/{eu}', [hoje(E), _ermos_perto(E, er)])) if er else None
        R.ap_s(E, 'variedade', ef, 'a batida', (eu,)); return
    if outro and S.get('surpresa') != 'B' and not (f and R.ativo(E, eu, 'batida')):
        posta(S, 'B', *casas_do_robo(S, 'B')); S['log'].append(f"  {_da_batida(S, 'B')[0]['nome']} escolheu o lugar de cada um dos seus")


def _ermos_da_toca(E, lid):
    """para onde se leva o que foge: os ermos dos povoados vizinhos deste, e os dos povoados a uma estrada deles"""
    import caca, regiao
    viz = [v for v in E['lugares'][lid].get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')]
    return sorted((set(_ermos_perto(E, lid)) | {x for v in viz for w, n in regiao.saltos(E, v, False).items() if n <= 1 for x in caca.ermos(E, w)}) - {lid})


def _ermo_de(E, eu): s = _marca(E, eu).get('caca'); return s.get('ermo') if isinstance(s, dict) else None


def c_batida(E, eu, pos, op):
    R = _R(); p = _g(E, eu); m = _marca(E, eu); op = [tuple(x.rsplit('=', 1)) for x in pos if '=' in x]; pos = [x for x in pos if '=' not in x]
    if not p or not _vivo(E, eu): _nada('quem morreu não faz batida')
    if 'batida' not in R._lados(p): _nada('isso é de quem é da Batida')
    d = R.dorme_por(E, eu, 'batida')
    if d: _nada(f'o ato dorme: {d}')
    if estado.luta_aberta(E): _nada('a batida se arma antes da luta')
    if m.get('preso'): _nada('preso não se arma batida')
    k = f'ramos/batida/{eu}'; b = _le(E, k); b = b if b and b['dia'] == hoje(E) and not b.get('usada') else None
    onde = _ermo_de(E, eu) or estado.onde(E, eu)
    if b and b['onde'] != onde: b = None
    if not pos and not op: return 'Armada: ' + (f"o bicho entra {b['borda']}; " if b.get('borda') else '') + (', '.join(f'{_nm(E, q)} {n:+}' for q, n in b['casas'].items()) or 'os seus onde estariam') + (f"; quem fugir vai para {E['lugares'][b['toca']]['nome']}" if b.get('toca') else '') + '.' if b else 'Nenhuma batida armada hoje aqui: `ramos.py batida [longe|perto] [NOME=N]`.'
    if pos and pos[0] == 'toca':
        if not R.remate(E, eu, 'batida'): _nada('levar o que foge para outro ermo é o remate da Batida')
        if not b: _nada('arme antes a batida: `ramos.py batida [longe|perto] [NOME=N]`')
        er = _ermo_de(E, eu)
        if not er: _nada('isso é para o bicho que foge: só na caça, no ermo')
        s = R._sem(' '.join(pos[1:])); L = [v for v in _ermos_da_toca(E, er) if s and (s == v or s in R._sem(E['lugares'][v]['nome']))]
        if len(L) != 1: _nada('que ermo vizinho? ' + (', '.join(E['lugares'][v]['nome'] for v in _ermos_da_toca(E, er)) or 'não há outro perto daqui'))
        R.ap_s(E, 'variedade', [_poe(k, dict(b, toca=L[0]))], 'a saída da batida', (eu,)); return f"O que fugir da batida vai para {E['lugares'][L[0]]['nome']}."
    if pos and (pos[0] not in ('longe', 'perto') or len(pos) > 1): _nada('uso: ramos.py batida [longe|perto] [NOME=N], ou `batida toca ERMO`')
    enc = (m.get('caca') or {}).get('encontro') if isinstance(m.get('caca'), dict) else None
    for c in ('caca', 'viagem', 'masmorra'):
        s = m.get(c)
        if isinstance(s, dict) and isinstance(s.get('encontro'), dict) and s['encontro'].get('viu') not in ('caçador', 'nós'): _nada('foi o outro lado que achou você: a batida é para a luta que você procura')
    if pos and not enc: _nada('a distância só se escolhe com o bicho rastreado à frente (`caca.py`); sem isso, só as casas dos seus: `ramos.py batida NOME=N`')
    if pos and enc.get('toca'): _nada('da toca ninguém é levado para fora: só as casas dos seus')
    com = _com(E, eu)
    perto = com if com is not None else [q for q in E['gente'] if q != eu and _vivo(E, q) and estado.onde(E, q) == estado.onde(E, eu)]
    if not perto: _nada('batida pede ao menos um companheiro com você')
    casas = {}
    for nome, n in op:
        s = R._sem(str(nome)); L = [q for q in perto if s and (s in (R._sem(q), R._sem(_nm(E, q))) or R._sem(_nm(E, q)).split()[0] == s)]
        if len(L) != 1: _nada(f'não sei quem é "{nome}" entre os que estão com você')
        try: v = int(str(n))
        except ValueError: _nada(f'{_nm(E, L[0])}: quantas casas? de 0 a {TP.CASAS}')
        if not 0 <= v <= TP.CASAS: _nada(f'cada um vai até {TP.CASAS} casas à frente de onde estaria')
        casas[L[0]] = v
    n = dict(dia=hoje(E), onde=onde, borda=pos[0] if pos else None, casas=casas)
    if b and b.get('toca'): n['toca'] = b['toca']
    if R.ap_s(E, 'variedade', [_poe(k, n)], 'arma a batida', (eu,)) is None: _nada('o registro não deixou')
    return 'Batida armada' + (f': o bicho entra {pos[0]}' if pos else '') + (' (' + ', '.join(f'{_nm(E, q)} {v:+}' for q, v in casas.items()) + ')' if casas else '') + '. Vale hoje, para ' + ('este bicho' if enc else 'a próxima luta aqui') + '; depois dela, no resto do dia os bichos de perto ouvem você chegar.'


def _toca(E, S, eu, b, s):
    """o remate: quem fugiu muda de ermo na contagem, e a horda daquele bicho vai com ele"""
    R = _R(); dest = b.get('toca'); k = f'ramos/batida/{eu}'; R.ap_s(E, 'variedade', [_poe(k, None)], 'a batida acabou', (eu,))
    if not dest or not isinstance(s, dict) or dest not in E['lugares'] or S.get('fim') != 'A': return []
    er = s['ermo']; esp = (s.get('encontro') or {}).get('especie'); n = sum(f['lado'] == 'B' and f['estado'] == 'fugiu' for f in S['L'])
    quantos = n; teto = (E['lugares'][dest].get('teto') or {}).get(esp); ha = (E['lugares'][dest].get('bichos') or {}).get(esp, 0); aqui = (E['lugares'][er].get('bichos') or {}).get(esp, 0)
    n = int(min(n, aqui, (teto - ha) if teto is not None else n))
    if not esp or n < 1: return []
    nome = E['lugares'][dest]['nome']; ef = [['lugar', er, f'bichos.{esp}', 'soma', -n], ['lugar', dest, f'bichos.{esp}', 'soma', n]]; L = [f"{n} {_esp(esp)}{'s' if n > 1 else ''}: o que fugiu foi para {nome}, como você quis"]
    vila = next((v for v in E['lugares'][dest].get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')), None)
    for fid, f in sorted((E['mundo'].get('frentes') or {}).items()):
        if f.get('fim') or f.get('molde') != 'horda' or f.get('ermo') != er or esp not in (f.get('especie'), f.get('alvo')) or not vila: continue
        ef.append(['mundo', 'frentes', fid, 'poe', dict(copy.deepcopy(f), ermo=dest, onde=vila, publico=f"{str(f['passos'][min(f.get('passo') or 0, len(f['passos']) - 1)]).split(':')[0]} {estado.em(E, vila)}")]); L.append(f"{f['nome'][:1].upper() + f['nome'][1:]} foi atrás: agora é {estado.em(E, vila)} que ela bate")
    frase = f"{n} {'foi' if n == 1 else 'foram'} para {nome}, como você quis." + (' ' + '. '.join(L[1:]) + '.' if L[1:] else '') + ('' if n == quantos else f' {quantos - n} não couberam lá, e seguem no ermo.')
    return L if R.ap_s(E, 'variedade', ef + [_poe(f'ramos/foi/{eu}', [estado.agora(E), frase])], 'a batida levou o bicho para outro ermo', (eu,)) is not None else []


def foi(E, pid):
    """(caca.acerta, linha variedade) para onde foi o que fugiu desta luta, ou None"""
    x = _le(E, f'ramos/foi/{pid}')
    if x: _R().ap_s(E, 'variedade', [_poe(f'ramos/foi/{pid}', None)], 'dito', (pid,))
    return x if x and estado.agora(E) - x[0] <= 1 else None


# ---------- a volta do ermo: a companhia, e quem nunca caçou ----------
def _nunca(E, q): return not ((_g(E, q).get('treino') or {}).get('caça') or 0) and q not in (_le(E, 'ramos/cacou') or []) and (_g(E, q).get('idade') or 25) >= 12


@G.em('ermo.sai', 20)
def _sai(E, pid, ermo):
    s = _marca(E, pid).get('caca'); R = _R()
    if not G.vale(E) or pid != estado.eu(E) or not isinstance(s, dict): return None
    com = [c for c in s.get('com') or [] if _vivo(E, c)]
    if not com: return None
    ef = _RM().soma_ef(E, pid, {'saida_junto': 1}); L = []
    novos = [c for c in com if _nunca(E, c)]
    if s.get('quer') == 'caça' and novos:
        if 'batida' in R._lados(_g(E, pid)) and len(com) == len(s['com']):
            e2, L = _RM().cumpre(E, pid, 'batida', ef); ef += e2
        ef.append(_poe('ramos/cacou', ((_le(E, 'ramos/cacou') or []) + novos)[-200:]))
    if ef: R.ap_s(E, 'variedade', ef, 'a saída com companhia', (pid,))
    if L: _RM().recado(E, L)
    return None


def _vira(E):
    """o motivo do dever da Batida: há com ele, ou perto e gostando dele, quem nunca caçou"""
    R = _R(); eu = estado.eu(E)
    if not eu or not _vivo(E, eu) or 'batida' not in R._lados(_g(E, eu)): return
    k = f'ramos/motivo/{eu}/batida'; a = R.le(E, k)
    if a and hoje(E) - a[0] < 7 and _vivo(E, a[1]) and _nunca(E, a[1]): return
    import gente
    q = next((q for q in gente.companheiros(E, eu) if _nunca(E, q)), None) or next((q for q in sorted(E['gente']) if q != eu and _vivo(E, q) and _g(E, q).get('lugar') == _g(E, eu).get('lugar') and _nunca(E, q) and (_g(E, q).get('idade') or 25) >= 16 and (gente.opiniao(E, q, eu)[0] or 0) >= 1), None)
    if q: R.ap_s(E, 'variedade', [_poe(k, [hoje(E), q, f'{_nm(E, q)} nunca caçou'])], 'quem nunca caçou', (eu,))
    elif a: R.ap_s(E, 'variedade', [_poe(k, None)], 'não há quem levar', (eu,))


_liga()
COMANDOS = dict(batida=c_batida)
