"""vestes_coro.py — MOTOR 10, A ETAPA DA VARIEDADE, área 6, parte 3: O CORO (a mesma essência em três peças), OS OITO CORTES, OS CONJUNTOS DE GENTE e O QUE A ROUPA DIZ.
Importado e chamado por vestes.py (o módulo principal da área). As tabelas: tabelas_vestes_coro.py; o texto da regra: projeto/etapa_variedade/regras/06_equipamentos_coro.md.

O coro não soma número a golpe, defesa nem proteção: muda quem pode fazer o quê. f['ess']['coro'] (essencias.poe_na_ficha) diz a essência e o nível da terceira peça; as contas da luta
ficam em f['vs_coro'] (JSON); as casas em S['vs_casa'] e os lugares em S['vs_chao']. Perguntar não escreve nada; dado só dentro do `if` de quem tem a coisa."""
import sys, math
import ganchos as G
import tabelas_vestes_coro as TC, tabelas_vestes_foco as TF

N = TC.NUM; COROS = TC.COROS; AVISO = TC.AVISO; CORTES = TC.CORTES; VERBOS = TC.VERBOS
MADEIRA = ('arco', 'besta', 'cajado', 'porrete', 'funda', 'clava', 'bordão')      # o que a Fome não engole


def _L(): import luta; return luta
def _estado(): import estado; return estado
def _V(): return sys.modules.get('vestes')
def _rea(): import reacoes; return reacoes


def _mod(nome):
    import estado; return estado.da_etapa(nome)


def _ess(S, f):
    V = _V(); g = getattr(V, '_ess', None)
    return g(S, f) if g else (f.get('ess') or {})


# ====================================================================================================== O CORO
def _cala(S, f, e):
    """SÓ a coluna "resposta" do coro (D2.8): o que o cala agora. Não escreve"""
    t = S.get('tempo') or ()
    el = _mod('elementos')
    if el and getattr(el, 'surdo', None) and f.get('x') is not None and el.surdo(S, f['x']): return True
    if e == 'fogo': return bool((f.get('vs_coro') or {}).get('mudo')) or 'chuva' in t or 'água' in t or bool(_rea().esta(S, f, 'encharcado'))
    if e == 'sombra': return not (f.get('vs_noite') or 'escuro' in t)
    if e == 'som': return bool(_rea().esta(S, f, 'calado'))
    if e == 'vida': return bool(f.get('veneno') or f.get('queimando') or any(x[2] == 'fogo' for x in f.get('filetes') or ()))
    if e == 'passagem': return bool(_rea().esta(S, f, 'preso') or _rea().esta(S, f, 'ancorado'))
    if e == 'luz': return 'neblina' in t
    if e == 'vento': return bool(_rea().esta(S, f, 'preso') or _rea().esta(S, f, 'enraizado') or f.get('preso'))
    if e == 'peso': return f.get('fol', 0) <= f.get('folmax', 0) / 2
    return False


def _maior(L, quer):
    """do [(essência, nível)] do coro, o que vale: o de nível maior; no empate, o que a pessoa escolheu"""
    if not L: return None
    m = max(n for _, n in L); L = [x for x in L if x[1] == m]
    return next((x for x in L if x[0] == quer), L[0])


def coro(S, f, ess=None):
    """(essência, n) do coro que vale em f AGORA, ou None. Não escreve nada"""
    if not S.get('var') or f.get('bicho'): return None
    x = _maior([(a[0], a[1]) for a in _ess(S, f).get('coro') or ()], f.get('vs_quer'))
    if not x: return None
    e, n = x
    if e in (f.get('vs_baixo') or ()): n -= 1
    if n <= 0 or (ess and e != ess) or _cala(S, f, e): return None
    return e, n


def _donos(S, ess):
    """[(f, n)] de quem está de pé com o coro `ess`"""
    out = []
    for f in S['L']:
        if f['estado'] != 'pe': continue
        c = coro(S, f, ess)
        if c: out.append((f, c[1]))
    return out


def _cv_le(f): return f.get('vs_coro') or {}


def _cv(f): return f.setdefault('vs_coro', {})


def coro_fora(E, pid):
    """(essência, n) do coro que a pessoa veste agora, fora da luta, ou None"""
    if not G.vale(E): return None
    p = E['gente'].get(pid)
    if not p: return None
    d = _corpo(E, pid)
    x = _maior([(a[0], a[1]) for a in d.get('coro') or ()], (p.get('marca') or {}).get('coro'))
    return (x[0], x[1]) if x else None


def _pecas(E, pid):
    """as peças em uso: [item]"""
    q = _estado().pecas(E, pid)
    return [x for x in [q['arma'], q['arma2'], q['escudo'], q['foco'], q['pescoco']] + q['veste'] if x]


def _inteiras(E, pid):
    esc = coberta(E, pid)
    return [it for it in _pecas(E, pid) if (it.get('dur') or [1])[0] > 0 and it.get('id') not in esc]


def _corpo(E, pid):
    V = _V(); g = getattr(V, 'corpo', None)
    if g: return g(E, pid) or {}
    import essencias as ES, materiais as A, tabelas_mundo as M
    L = [(it.get('id') or it['nome'], A.vista(E, it)) for it in _inteiras(E, pid)]
    f = {}; ES.poe_na_ficha(f, L, [], {}, 1 if E['relogio']['bloco'] in M.ESCUROS else 0); return f['ess']


def _chave_coro(S, f, e):
    """a chave em S['itens'] de uma peça que canta `e` (para a conta do que ela cobra)"""
    de = _ess(S, f).get('de') or {}
    for u in ('veste', 'arma', 'foco'):
        for k in de.get(f'{u}/{e}') or ():
            if k in S['itens']: return k
    return None


def _nome(e): return COROS[e]['nome']


def _diz(S, txt): _L().diz(S, txt)


def _lido(S, f, e):
    """quem joga pode ler o nome disto? Só se alguém que o jogador comanda tem a página, ou se a regra já se disse inteira nesta luta (a dele agiu ou cobrou). Sem isso a luta conta o que se viu, e mais nada"""
    c = _cv_le(f)
    return bool(f.get('controla') and (c.get('dito') or c.get('cobrou'))) or any(o.get('controla') and (_sabe_coro(o, e) or _cv_le(o).get('dito') == e) for o in S['L'])


def voz(S, f, e, n):
    """a regra agiu: na primeira vez da luta diz-se inteira (a quem o jogador comanda) e fica para a página"""
    c = _cv(f)
    if not c.get('dito'):
        c['dito'] = e
        v = f.setdefault('vs_viu_c', [])
        if ['coro', e, n] not in v: v.append(['coro', e, n])
        _diz(S, f"    ✦ {_nome(e)}: {TF.na_luta(TC.dito(COROS[e]['regra'], n))}" if f.get('controla') else f"    ✦ as três peças de {f['nome']} respondem juntas")


def cobra(S, f, e, o_que=None, q=0, frase='', sem=None):
    """O DEFEITO EM DOBRO (cobra uma vez por pessoa, no lugar do custa): diz-se o defeito na primeira, o número toda vez, e a conta vai para a peça (f['mat_conta']).
    `sem`: a frase para quem não tem a página (o que se viu, sem o nome da essência). Com as três peças dadas (ou tratadas), o coro não dobra: f['vs_coro_def'] diz (0 nada, 1 o simples, que é da parte 1; 2 o dobro)"""
    if f.get('vs_coro_def', 2) != 2: return False
    c = _cv(f)
    if not c.get('cobrou'):
        c['cobrou'] = e; v = f.setdefault('vs_viu_c', [])
        if ['coro-dobro', e, 1] not in v: v.append(['coro-dobro', e, 1])
        _diz(S, f"    as peças de {f['nome']} cobram em dobro: {TC.dito(COROS[e]['dobro'], (coro(S, f) or (0, 0))[1])}" if f.get('controla') else f"    as três peças de {f['nome']} cobram dele alguma coisa")
    if frase: _diz(S, f"    {frase if sem is None or _lido(S, f, e) else sem}")
    if o_que:
        import materiais_defeito as X
        k = _chave_coro(S, f, e)
        if k: X.tirou(S, f, k, o_que, q, dito=True)
    return True


def fere(S, de, e, q, porque):
    """o dano que não é golpe: o teto de chefe e a conta são os da parte 1"""
    V = _V(); g = getattr(V, 'fere', None)
    if g: return g(S, de, e, q, porque)
    L = _L(); q = int(q)
    if q <= 0 or e['estado'] != 'pe': return 0
    if L._chefe(e):
        c = e.get('vs_ch') or [0, 0]; c = c if c[0] == S['r'] else [S['r'], 0]
        q = min(q, max(0, int(.08 * e['pvmax']) - c[1])); e['vs_ch'] = [S['r'], c[1] + q]
        if q <= 0: return 0
    e['pv'] -= q; S['dano_r'] += q / e['pvmax']; e['agressor'] = de['nome'] if de else e.get('agressor')
    L.diz(S, f"    {porque}: {q} em {e['nome']} ({max(e['pv'], 0)}/{e['pvmax']})")
    if e['pv'] <= 0: L._cai(S, e, 0)
    return q


# ---------- a abertura, o turno, o fim da rodada (chamadas por vestes nos pontos de mesmo nome) ----------
def abre(S):
    L = _L()
    for f in S['L']:
        cp = f.get('vs_capa') or {}
        if cp.get('esconde') and S.get('surpresa') == f['lado']: _rea().poe(S, f, 'calado', 1, 'a capa')
        c = coro(S, f)
        if not c: continue
        e, n = c
        if e == 'gelo':
            q = N['gelo_calor'] if 'calor' in (S.get('tempo') or ()) else N['gelo']; era = f['fol']; f['fol'] = max(0, f['fol'] - q)
            voz(S, f, e, n); cobra(S, f, e, '=começou a luta sem fôlego', 1, f"{f['nome']} começa com {era - f['fol']} de fôlego a menos")
        elif e == 'espinho': _planta(S, f, n)
        elif e == 'silêncio':
            S['vs_parede'] = f['nome']; voz(S, f, e, n); _diz(S, f"    uma parede surda se fecha a 6 casas de {f['nome']}" if _lido(S, f, e) else f"    em volta de {f['nome']} as bocas mexem, e não sai som")
            cobra(S, f, e, '=não falou', 1, f"{f['nome']} não solta um som: nem brado, nem ordem")
        elif e in ('som', 'luz') and S.get('surpresa') and S['surpresa'] != f['lado']:
            S['surpresa'] = None; voz(S, f, e, n); cobra(S, f, e, '=foi ouvido antes de chegar' if e == 'som' else '=foi visto antes de chegar', 1, f"{f['nome']} não chega sem ser notado: ninguém é pego de surpresa")


def _planta(S, f, n):
    """Cerca Viva: n+1 casas de sarça, a até 4 dele, para o lado do inimigo mais perto; nunca casa ocupada nem colada num Marco"""
    L = _L(); I = L.inimigos(S, f)
    if not I: return
    o = min(I, key=lambda o: L.dist(f, o)); dx = 1 if o['x'] > f['x'] else -1 if o['x'] < f['x'] else L.frente(f)
    ocup = {x['x'] for x in S['L'] if x['estado'] == 'pe'}; marcos = [m['x'] for m, _ in _donos(S, 'terra')]
    casas = [f['x'] + dx * i for i in range(1, 5)]
    casas = [x for x in casas if x not in ocup and all(abs(x - m) != 1 for m in marcos)][:n + 1]
    if not casas: return
    C = S.setdefault('vs_casa', {})
    for x in casas: C[str(x)] = ['sarça', 999, f['nome']]
    voz(S, f, 'espinho', n); _diz(S, f"    sarça brota em {len(casas)} casa{'s' if len(casas) > 1 else ''} à frente de {f['nome']}: quem pisar fica preso")


def turno(S, f):
    c = f.get('vs_coro')
    if c is not None: c['passos'] = 0
    elif S.get('vs_casa'): _cv(f)['passos'] = 0
    if c and c.get('deve_t'):
        c['deve_t'] -= 1; f['perde_turno'] = True
        cobra(S, f, 'tempo', '=perdeu o turno que pegou emprestado', 1, f"{f['nome']} devolve o tempo: perde este turno (faltam {c['deve_t']})", f"{f['nome']} fica parado: perde este turno")


def fecha(S):
    """o fim da rodada: a ferrugem, a cheia, o fogo na casa de gelo, os prazos"""
    L = _L(); r = S['r']
    C = S.get('vs_casa')
    if C:
        fogo = {str(x['x']) for x in S['L'] if x['estado'] == 'pe' and any(y[2] == 'fogo' for y in x.get('filetes') or ())}
        for k in list(C):
            if C[k][1] <= r or k in fogo:
                if k in fogo: _diz(S, f"  o fogo {'derrete o gelo' if C[k][0] == 'gelo' else 'queima a sarça'} de uma casa")
                del C[k]
    V_ = S.get('vs_chao')
    if V_:
        for x in list(V_):
            if x[0] in ('cheia', 'roda') and (x[3] <= r or x[0] == 'roda' and ('chuva' in S['tempo'] or 'vento' in S['tempo'])):
                V_.remove(x); _diz(S, '  a água some do chão' if x[0] == 'cheia' else f"  a roda de sal de {x[4]} se apaga")
    for f, n in _donos(S, 'água'):
        if r == 4 - n and ('chuva' in S['tempo'] or 'água' in S['tempo']) and not (f.get('vs_coro') or {}).get('encheu'):
            _cv(f)['encheu'] = True; voz(S, f, 'água', n)
            S.setdefault('vs_chao', []).append(['cheia', f['x'], 3, r + 2 if 'calor' in S['tempo'] else 999, f['nome']])
            _diz(S, ('  A CHEIA: ' if _lido(S, f, 'água') else '  ') + f"o chão enche a até 3 casas de {f['nome']}")
            for o in L.de_pe(S):
                if o is not f and L.dist(o, f) <= 3: _rea().poe(S, o, 'encharcado', 2, f['nome'])
    for f, n in _donos(S, 'podridão'):
        for o in L.inimigos(S, f):
            k = o.setdefault('vs_ferrugem', {})
            k[f['nome']] = k.get(f['nome'], 0) + 1 if L.dist(f, o) <= 1 else 0
            if k[f['nome']] == N['podre_rodadas'] - n: _enferruja(S, f, o, n)
    for f in S['L']:      # o defeito do som: calado, as três peças lascam
        c = next((a for a in _ess(S, f).get('coro') or () if a[0] == 'som'), None)
        if c and f['estado'] == 'pe' and _rea().esta(S, f, 'calado') and not (f.get('vs_coro') or {}).get('rachou') and f.get('vs_coro_def', 2) == 2:
            _cv(f)['rachou'] = True; de = _ess(S, f).get('de') or {}
            for k in dict.fromkeys(k for u in ('veste', 'arma', 'foco') for k in de.get(f'{u}/som') or ()):
                it = S['itens'].get(k)
                if not it or it['dur'][0] <= 0: continue
                era = it['dur'][0]; it['dur'][0] = max(0, era - 2)
                cobra(S, f, 'som', frase=f"calado: {it['nome']}, de {f['nome']}, levou {era - it['dur'][0]} de durabilidade", sem=f"{it['nome']}, de {f['nome']}, lasca: {era - it['dur'][0]} de durabilidade")
                import materiais_defeito as X; X.tirou(S, f, k, 'dur', era - it['dur'][0], dito=True)
    for f in S['L']:      # o gelo na casa não se gasta para quem tem o coro; a água do fogo cala o fogo pela luta toda
        if f['estado'] == 'pe' and any(a[0] == 'fogo' for a in _ess(S, f).get('coro') or ()) and not (f.get('vs_coro') or {}).get('mudo') and _cala(S, f, 'fogo'):
            _cv(f)['mudo'] = True; cobra(S, f, 'fogo', '=ficou sem o fogo até o fim da luta', 1, f"a água chega em {f['nome']}: as três peças calam até o fim da luta", f"as três peças de {f['nome']} deixam de responder")


def _enferruja(S, f, o, n):
    """Ferrugem Vizinha: o lugar mais grosso de o perde um quarto da proteção até o fim da luta, e lasca (o conserto). A peça Comum não perde; peça de sal não apodrece"""
    import tabelas as T
    if any(a[0] == 'sal' for a in _ess(S, o).get('veste') or ()): return
    if f['nome'] in (o.get('vs_roido') or ()): return
    L = [(k, w) for k, w in (o.get('partes') or {}).items() if w.get('cat', 0) > 0 and S['itens'].get(w.get('item'), {}).get('dur', [0])[0] > 0]
    if not L: return
    k, w = max(L, key=lambda x: x[1]['cat']); item = w['item']; c = w['cat']
    o['partes'][k] = dict(w, rd=w['rd'] * N['podre_rd'])      # um lugar do corpo, o mais grosso
    o.setdefault('vs_roido', []).append(f['nome'])
    it = S['itens'][item]; q = max(1, it['dur'][1] // 4); era = it['dur'][0]
    voz(S, f, 'podridão', n)
    _L()._gasta_armadura(S, o, it['nome'], item, min(q, max(0, era - 1)))
    _diz(S, f"    a ferrugem de {f['nome']} rói {it['nome']}, de {o['nome']}: um quarto a menos de proteção ali, e {era - it['dur'][0]} de durabilidade")


# ---------- os pontos da luta ----------
@G.em('luta.pisou', 58)
def _pisou(S, f, de):
    """as casas (gelo, sarça, cheia), o Marco e a roda que o vivo abre"""
    if not (S.get('vs_casa') or S.get('vs_chao') or S.get('vs_coro_campo') or any((o.get('ess') or {}).get('coro') for o in S['L'])): return False
    L = _L(); anda = S.get('anda') == f['nome']; para = False; voa = L._no_ar(S, f)
    if anda and (S.get('vs_casa') or f.get('vs_coro') is not None): c = _cv(f); c['passos'] = c.get('passos', 0) + abs(f['x'] - de)
    g = coro(S, f, 'gelo')
    if g and anda and not voa:
        C = S.setdefault('vs_casa', {}); C[str(de)] = ['gelo', S['r'] + g[1] + 1, f['nome']]; voz(S, f, 'gelo', g[1])
    x = (S.get('vs_casa') or {}).get(str(f['x']))
    if x and not voa:
        if x[0] == 'gelo' and x[2] != f['nome'] and anda and (f.get('vs_coro') or {}).get('passos', 0) >= 2 and not _prego(f):
            _rea().poe(S, f, 'lento', 1, x[2]); _diz(S, f"    {f['nome']} escorrega no gelo de {x[2]} e para"); para = True
        elif x[0] == 'sarça' and x[2] != f['nome']:
            del S['vs_casa'][str(f['x'])]; _rea().poe(S, f, 'preso', 1, x[2]); _diz(S, f"    a sarça de {x[2]} agarra {f['nome']}"); para = True
    for z in list(S.get('vs_chao') or ()):
        if z[0] == 'cheia' and abs(f['x'] - z[1]) <= z[2] and f['nome'] != z[4] and not voa: _rea().poe(S, f, 'encharcado', 2, z[4])
        elif z[0] == 'roda' and abs(f['x'] - z[1]) <= z[2] and f['nome'] != z[4] and not _morto_vivo(f) and anda:
            S['vs_chao'].remove(z); _diz(S, f"    {f['nome']} pisa na linha de sal e a abre")
    if anda and not voa:
        for m, n in _donos(S, 'terra'):
            if m['lado'] != f['lado'] and L.dist(f, m) == 1:
                voz(S, m, 'terra', n); _diz(S, ('    O MARCO: ' if _lido(S, m, 'terra') else '    ') + f"{f['nome']} para ao lado de {m['nome']}: por ali não se passa"); para = True; break
    return para


def _morto_vivo(f): return any(t in (f.get('tracos') or ()) for t in ('sem vida', 'espírito', 'imaterial'))
def _prego(f): return 'prego' in (f.get('vs_cortes') or ())


@G.em('luta.barra', 62)
def _barra(S, f, nx):
    """a roda de sal: sem vida e espírito não entram"""
    Z = S.get('vs_chao')
    if not Z or not _morto_vivo(f): return False
    for z in Z:
        if z[0] != 'roda' or abs(nx - z[1]) > z[2]: continue
        o = _L().por_nome(S, z[4])
        if o and o['estado'] == 'pe' and o['x'] == z[1] and o['lado'] != f['lado']: return True
    return False


@G.em('luta.passo', 62)
def _passo(p, S, f):
    if coro(S, f, 'terra'): return min(p, 1)
    Z = S.get('vs_chao')
    if Z and any(z[0] == 'cheia' and abs(f['x'] - z[1]) <= z[2] and z[4] != f['nome'] for z in Z): p = min(p, 1)
    if 'feltro' in (f.get('vs_cortes') or ()) and ('chuva' in S['tempo'] or 'água' in S['tempo']): p = max(1, p - 1)
    return p


@G.em('luta.recusa', 66)
def _recusa(S, f, ac):
    """é pergunta: a tela também a faz"""
    if ac[0] == 'fugir' and coro(S, f, 'terra'): return f"{f['nome']} não sai do lugar: o Marco não foge (tirar uma das três peças cala o coro)" if _lido(S, f, 'terra') else f"o pé de {f['nome']} não sai do chão: ? (algo no que veste)"
    o = S.get('vs_parede')
    if o and (ac[0] == 'animar' or ac[0] == 'hab' and 'brado' in str(ac[1])):
        d = _L().por_nome(S, o)
        if d and d['estado'] == 'pe' and _L().dist(d, f) <= 6: return 'dentro da Parede Surda não há brado nem ordem' if _lido(S, d, 'silêncio') else 'a boca mexe, e o som não sai: aqui não há brado nem ordem'
    return None


@G.em('luta.quebra', 40)
def _quebra(S, f, rende):
    """a coragem quebrou: o Marco e o Enxoval ficam"""
    if coro(S, f, 'terra'): return 'fica'
    if (f.get('conjunto') or '') == 'enxoval': return 'fica'
    return None


@G.em('luta.fixo', 66)
def _fixo(S, f, qual, w, alvo):
    q = 0
    if qual == 'defesa':
        import tabelas as T
        if f.get('ess') and w and w.get('distancia') and 'escuro' in (S.get('tempo') or ()) and coro(S, f, 'fogo') and f.get('vs_coro_def', 2) == 2: q -= 4
        flancos = min(T.FLANCO_MAX, sum(1 for n, _ in f.get('golpeado') or () if not alvo or n != alvo['nome']))
        if flancos:
            if f.get('conjunto') == 'parelhos' and _par_colado(S, f): q += T.FLANCO * flancos
            if 'fenda' in (f.get('vs_cortes') or ()): q -= T.FLANCO
    elif qual == 'coragem' and f.get('conjunto') == 'enxoval': q += 8
    return q


def _par_colado(S, f):
    p = f.get('vs_par')
    if not p: return None
    return next((o for o in _L().de_pe(S, f['lado']) if o.get('id') == p and _L().dist(o, f) <= 1), None)


@G.em('luta.protecao', 66)
def _protecao(prot, S, a, e, w, pc):
    return prot      # o coro não soma número à proteção (D3.5): o ponto fica para a ordem da parte


@G.em('luta.dado', 62)
def _dado(j, S, a, e, w, df, bon):
    L = _L(); c = a.get('vs_coro') or {}; j = dict(j)
    if S.get('vs_dobra') == a['nome']: j['crit'] = True; j['falha'] = False; j['total'] = max(j['total'], df); return j
    # o arco fechado, a Paga na Veia e o aparar da Carona somam à jogada o que a guarda dava
    mais = 0
    if e.get('vs_sem') == S['r']: mais = L.guarda_de(S, e)[0]
    if c.get('veia'):
        _cv(a).pop('veia', None); mais = max(mais, L.guarda_de(S, e)[0])
    if coro(S, e, 'vento'):
        g = min(N['vento_aparo'], L.guarda_de(S, e)[0])
        if g and df - g <= j['total'] < df and not j['falha']: mais = max(mais, g); cobra(S, e, 'vento', '=aparou pior', 1, f"o vento atrapalha o aparar de {e['nome']}: até {g} a menos", f"{e['nome']} apara tarde: {g} a menos")
    if mais: j['total'] += mais
    if c.get('pessimos') and not j['falha']:
        _cv(a)['pessimos'] -= 1; j.update(falha=True, crit=False)
        cobra(S, a, 'sorte', '=pagou a sorte com um dado péssimo', 1, f"a sorte de {a['nome']} volta: dado péssimo (devem {a['vs_coro']['pessimos']})", f"a mão de {a['nome']} falha feio: dado péssimo")
        if c.get('aposta'): _cv(a)['errou'] = e['nome']; _cv(a).pop('aposta', None)
        return j
    so = coro(S, a, 'sorte')
    if so: _cv(a)['falta'] = df - bon
    if c.get('aposta') and not (e['preso'] or e['estado'] != 'pe'):
        _cv(a).pop('aposta', None)
        if not j['falha'] and (j['total'] >= df or j['crit']): j['crit'] = True; _diz(S, f"    a Dobra de {a['nome']} pega: crítico" if _lido(S, a, 'sorte') else f"    o golpe de {a['nome']} pega em cheio: crítico")
        else: _cv(a)['errou'] = e['nome']
    elif so and j['crit']:
        k = _cv(a); k['pessimos'] = k.get('pessimos', 0) + N['pessimos']
        cobra(S, a, 'sorte', None, 0, f"o dado excelente de {a['nome']} deixa {k['pessimos']} péssimo{'s' if k['pessimos'] > 1 else ''} à espera", f"{a['nome']} olha a própria mão, desconfiado")
    return j


@G.em('luta.errou', 62)
def _errou(S, a, e, w):
    L = _L(); c = a.get('vs_coro') or {}
    alvo = c.pop('errou', None) if c else None
    if alvo and e['nome'] == alvo and a['estado'] == 'pe':
        _diz(S, (f"    a Dobra de {a['nome']} falha" if _lido(S, a, 'sorte') else f"    {a['nome']} erra e se abre inteiro") + f": {e['nome']} ganha um golpe livre, crítico")
        S['vs_dobra'] = e['nome']; L._golpe_livre(S, a, 'a Dobra', quem=[e]); S.pop('vs_dobra', None)
    if (S.get('gv') or {}).get('falha') and coro(S, a, 'veneno') and a.get('vs_coro_def', 2) == 2:
        perto = sorted((o for o in L.de_pe(S) if o is not a and not _morto_vivo(o)), key=lambda o: (L.dist(a, o), o['nome']))[:2]
        for o in perto:
            if o.get('veneno'): continue
            o['veneno'] = [max(1, o['pvmax'] // 25), 3]
            cobra(S, a, 'veneno', None, 0, f"o erro de {a['nome']} envenena {o['nome']}: {o['veneno'][0]} de PV por rodada, 3 rodadas")


@G.em('luta.dano', 46)
def _dano(dano, S, a, e, w):
    """a Manga de Morder (metade do primeiro bote) e a Máscara de Bico (o bafo pela metade). Só corta"""
    if e.get('bicho'): return dano
    C = e.get('vs_cortes') or ()
    if 'prego' in C: (S.get('gv') or {}).update(vs_chao0=e['chao'])
    if e.get('vs_manga') == 'oferecida' and a.get('bicho') and w and not w.get('area') and dano > 0:
        (S.get('gv') or {}).update(vs_manga=True); return dano // 2
    if 'bico' in C and w and w.get('golpe') == 'sopro': return dano // 2
    return dano


@G.em('luta.agarra', 40)
def _agarra(S, a, e): return e.get('vs_manga') == 'oferecida' and bool(a.get('bicho'))


@G.em('luta.golpeou', 62)
def _golpeou(S, a, e, w, dano, parte):
    L = _L(); gv = S.get('gv') or {}
    if 'prego' in (e.get('vs_cortes') or ()) and e['chao'] and gv.get('vs_chao0') is False: e['chao'] = False; _diz(S, f"    a Bota de Prego segura {e['nome']} de pé")
    if gv.get('vs_manga') and e['estado'] == 'pe' and a['estado'] == 'pe':
        e['vs_manga'] = 'presa'; e['vs_boca'] = a['nome']
        _rea().poe(S, a, 'preso', 3, e['nome'], casas=TC.BOCA_PRESA); _diz(S, f"    a boca de {a['nome']} fica presa na manga de {e['nome']}")
    if dano > 0 and e['estado'] == 'pe':
        # Fecha o Arco: ferido pelo dono e DEPOIS por um amigo, na mesma rodada
        m = e.get('vs_arco')
        if m and m[0] == S['r'] and a['nome'] != m[1]:
            d = L.por_nome(S, m[1])
            if d and d['lado'] == a['lado'] and e.get('vs_sem') != S['r'] and not any(x[0] == 'terra' for x in _ess(S, e).get('veste') or ()):
                e['vs_sem'] = S['r']; e['reac'] = 0; _diz(S, f"    {'O ARCO FECHA em ' + e['nome'] if _lido(S, d, 'raio') else 'um estalo corre por ' + e['nome']}: não apara nem dá golpe livre até o fim da rodada")
        c = coro(S, a, 'raio')
        if c: voz(S, a, 'raio', c[1]); e['vs_arco'] = [S['r'], a['nome']]
    # A Bigorna
    c = coro(S, e, 'peso')
    if c and e['estado'] == 'pe' and dano < .03 * e['pvmax'] and (e.get('vs_coro') or {}).get('usos', 0) < 2 * c[1]:
        k = _cv(e); q = min(N['bigorna'], max(0, a.get('fol', 0)))
        if q:
            voz(S, e, 'peso', c[1]); a['fol'] -= q; k['usos'] = k.get('usos', 0) + 1; _diz(S, f"    {'A Bigorna (' + str(k['usos']) + ' de ' + str(2 * c[1]) + '): o' if _lido(S, e, 'peso') else 'o'} golpe volta nos braços de {a['nome']}, −{q} de fôlego")
    # o gelo quebradiço: o impacto lasca a peça atingida
    if w and w.get('golpe') == 'impacto' and coro(S, e, 'gelo') and e.get('vs_coro_def', 2) == 2:
        pc = e['partes'].get(parte)
        if pc and S['itens'][pc['item']]['dur'][0] > 0:
            era = S['itens'][pc['item']]['dur'][0]; L._gasta_armadura(S, e, pc['nome'], pc['item'], 2); q = era - S['itens'][pc['item']]['dur'][0]
            if q:
                cobra(S, e, 'gelo', frase=f"o frio trinca {pc['nome']}, de {e['nome']}: {q} de durabilidade a mais")
                import materiais_defeito as X; X.tirou(S, e, pc['item'], 'dur', q, dito=True)
    # Só a Minha Mão
    c = coro(S, a, 'veneno')
    if c and e['estado'] == 'pe' and e.get('veneno') and not e.get('vs_veneno_de') and not _morto_vivo(e) and dano > 0:
        e['veneno'][1] *= 2; e['vs_veneno_de'] = a['nome']; voz(S, a, 'veneno', c[1]); _diz(S, f"    o veneno de {a['nome']} agarra em {e['nome']}: dobra o prazo ({e['veneno'][1]} rodadas)")
    # o elo: o que fere um tira um quarto do mesmo do outro
    if dano >= 4 and not S.get('vs_no_elo'):
        o = _ligado(S, e)
        if o:
            S['vs_no_elo'] = True
            dn = e if coro(S, e, 'elo') else o
            if dn.get('vs_coro_def', 2) == 2:
                q = fere(S, a, o, dano // 4, f"o laço leva a dor de {e['nome']} a {o['nome']}" if _lido(S, dn, 'elo') else f"a dor de {e['nome']} passa a {o['nome']}")
                if q: cobra(S, dn, 'elo', 'pv' if o is dn else None, q)
            S.pop('vs_no_elo', None)


def _ligado(S, e):
    """o outro da Linha de Casa que está na mesma luta, de pé, ou None"""
    for d, _ in _donos(S, 'elo'):
        p = d.get('vs_linha')
        if not p: continue
        o = next((o for o in _L().de_pe(S, d['lado']) if o.get('id') == p and o is not d), None)
        if o and e is d: return o
        if o and e is o: return d
    return None


def linha(S, e):
    """a Linha de Casa salva quem ia cair: True se e fica de pé com 1 (quem tem o coro paga um quarto do PV máximo). Gasta o salvamento do dia dos dois"""
    if e.get('vs_dia') or e.get('salvo_dia') or (e.get('fx_usos') or {}).get('imortal') or e.get('ferro_usou'): return False
    for d, n in _donos(S, 'elo'):
        if d is e or d.get('vs_linha') != e.get('id') or not e.get('id') or d['lado'] != e['lado'] or not d.get('vs_linha_pode') or (d.get('vs_coro') or {}).get('linha') or d.get('vs_dia') or d.get('salvo_dia'): continue
        q = max(1, d['pvmax'] // 4)
        if d['pv'] <= q: continue
        voz(S, d, 'elo', n); d['pv'] -= q; S['dano_r'] += q / d['pvmax']; _cv(d)['linha'] = True
        e['pv'] = 1
        for x in (d, e): x['vs_dia'] = True; x.setdefault('fx_usos', {})['imortal'] = 1
        lido = _lido(S, d, 'elo'); _diz(S, f"    ✦ {'Linha de Casa: ' if lido else ''}{d['nome']} paga {q} de PV, e {e['nome']} fica de pé com 1")
        _L()._para(S, e, f"{'a Linha de Casa' if lido else d['nome']} segurou {e['nome']} de pé ({d['nome']} pagou {q} de PV)")
        return True
    return False


@G.em('luta.cai', 74)
def _cai(S, e, dano): return linha(S, e)


@G.em('luta.caiu', 62)
def _caiu(S, e):
    """os Parelhos: um cai, o outro fica confuso"""
    if e.get('conjunto') != 'parelhos' or not e.get('vs_par'): return
    o = next((o for o in _L().de_pe(S, e['lado']) if o.get('id') == e['vs_par']), None)
    if o and not (o.get('vs_coro') or {}).get('par_caiu'):
        _cv(o)['par_caiu'] = True
        if _rea().poe(S, o, 'confuso', 1, e['nome']): _diz(S, f"    o par de {o['nome']} caiu")


@G.em('luta.bateu', 62)
def _bateu(S, a, e, casas, dx):
    c = coro(S, e, 'vento')
    if c and casas > 0 and e['estado'] == 'pe' and e.get('vs_coro_def', 2) == 2:
        q = fere(S, a, e, int(e['pvmax'] * .05 * casas), (f"leve como vento, {e['nome']}" if _lido(S, e, 'vento') else e['nome']) + ' é jogado contra o que o parou')
        if q: cobra(S, e, 'vento', 'pv', q)


@G.em('luta.feiticou', 62)
def _feiticou(S, a, e, dano, k, elemento):
    if elemento != 'raio' or dano <= 0 or S.get('vs_raio'): return
    L = _L(); S['vs_raio'] = True
    if coro(S, e, 'raio') and e.get('vs_coro_def', 2) == 2:
        for o in L.de_pe(S, e['lado']):
            if o is not e and L.dist(o, e) <= 1:
                q = fere(S, a, o, dano // 4, f"o raio de {e['nome']} salta para {o['nome']}, colado")
                if q: cobra(S, e, 'raio', None)
    for z in S.get('vs_chao') or ():
        if z[0] == 'cheia' and abs(e['x'] - z[1]) <= z[2]:
            d = L.por_nome(S, z[4])
            if d and d is not e and d['estado'] == 'pe' and d.get('vs_coro_def', 2) == 2:
                q = fere(S, a, d, dano, f"o raio corre pela água até {d['nome']}")
                if q: cobra(S, d, 'água', 'pv', q)
    S.pop('vs_raio', None)


@G.em('luta.feitico_ordem', 44)
def _ralo_dito(S, f, k, alvo):
    """o Ar Ralo de quem é do seu lado, e só a quem já sabe dele: a Mana que não chega para o dobro diz-se na ordem"""
    L = _L(); d = next((d for d, n in _donos(S, 'vazio') if d['lado'] == f['lado'] and L.dist(d, f) <= 3 and (_sabe_coro(f, 'vazio') or _cv_le(d).get('dito'))), None)
    if d is None or f.get('uni_boca') == k: return None
    q = __import__('magia').custo(f, k); return f"o ar está ralo: pede {2 * q} de Mana, o dobro, e há {f.get('mana', 0)}" if q > 0 and f.get('mana', 0) < 2 * q else None


@G.em('luta.vai_lancar', 44)
def _vai_lancar(S, f, k, alvo):
    """Ar Ralo: a até 3 casas de quem tem o coro de vazio a magia custa o dobro (cobra-se a mais aqui)"""
    if f.get('vs_soltando'): return None
    L = _L(); D = [(d, n) for d, n in _donos(S, 'vazio') if L.dist(d, f) <= 3]
    if not D: return None
    import magia
    mais = magia.custo(f, k)
    if mais <= 0: return None
    if f.get('mana', 0) < 2 * mais: return (f'o ar está ralo: o feitiço pede {2 * mais} de Mana, o dobro' if _lido(S, D[0][0], 'vazio') else 'o feitiço não junta: a Mana não chega') + f', e {f["nome"]} tem {f.get("mana", 0)}'
    voz(S, D[0][0], 'vazio', D[0][1]); f['mana'] -= mais; _diz(S, ('    Ar Ralo: ' if _lido(S, D[0][0], 'vazio') else '    ') + f"{f['nome']} paga {mais} de Mana a mais")
    return None


@G.em('luta.cura', 62)
def _cura(g, S, e, de, tipo, k):
    if g <= 0: return g
    if tipo in ('poção', 'magia') and coro(S, e, 'vazio') and e.get('vs_coro_def', 2) == 2:
        cobra(S, e, 'vazio', '=a cura não pegou', 1, f"{g} de cura somem no vazio de {e['nome']}", f"a cura não pega em {e['nome']}"); return 0
    if tipo in ('poção', 'magia') and coro(S, e, 'sal') and e.get('vs_coro_def', 2) == 2:
        n = max(1, g // 2)
        if n < g: cobra(S, e, 'sal', 'cura', g - n, f"o sal bebe a cura: {e['nome']} recebe {n} em vez de {g}", f"a cura pega mal: {e['nome']} recebe {n} em vez de {g}")
        return n
    if tipo == 'mão' and de is not None and de is not e and k != 'seiva' and coro(S, e, 'espinho') and e.get('vs_coro_def', 2) == 2:
        q = min(g, max(0, de['pv'] - 1))
        if q: de['pv'] -= q; S['dano_r'] += q / de['pvmax']; cobra(S, e, 'espinho', None, 0, f"os espinhos de {e['nome']} ferem {de['nome']} ({q} de PV)", f"{de['nome']} se fere ao tocar {e['nome']} ({q} de PV)")
    return g


# ---------- o que se pede na luta ----------
def _q(S, x):
    """o lutador pedido: o próprio dict, o nome dele, ou None"""
    if isinstance(x, dict): x = x.get('nome')
    return _L().por_nome(S, x) if x else None


def _amigos(S, f): return [o for o in _L().de_pe(S, f['lado']) if o is not f]


def _fogos(S):
    """quem está em chamas: [(lutador, o fogo)]; o fogo mora nos filetes e no sangue que queima"""
    out = []
    for o in _L().de_pe(S):
        x = next((y for y in o.get('filetes') or () if y[2] == 'fogo'), None)
        if x: out.append((o, ['filete', x]))
        elif o.get('queimando') and o.get('sangra'): out.append((o, ['sangra', o['sangra']]))
    return out


def _come_o_que(S, f):
    """o que a Fome engole: a arma de ferro largada por quem caiu: [(o caído, a chave)]"""
    import tabelas as T
    out = []
    for o in S['L']:
        if o is f or o['estado'] == 'pe': continue
        w = o.get('arma') or {}; k = w.get('item'); it = S['itens'].get(k)
        if not it or it['dur'][0] <= 0 or it.get('id') in (f.get('vs_comeu') or ()) or k in (f.get('vs_comeu') or ()): continue
        if (it.get('familia') or '') in MADEIRA or it.get('unica') or it.get('mitica') or it.get('cat', 0) >= 5 or it.get('nome_proprio'): continue
        out.append((o, k))
    return out


MUDO = 'as três peças não respondem agora'


def _nega(S, f, al):
    """o porquê de a ordem `coro` não sair agora (texto), ou (None, plano). Sem a página, o porquê é um só: não conta efeito, custo nem condição"""
    porque, p = _conta(S, f, al)
    c = coro(S, f)
    return (MUDO if porque and c and not _sabe_coro(f, c[0]) else porque), p


def nao_serve(S, f, v):
    """(vestes._ordem) o porquê de a ordem da capa e da manga não valer agora, ou None: perguntado antes de o turno gastar. A quem não tem a peça, uma resposta só"""
    C = f.get('vs_cortes') or (); nada = f"nada no que {f['nome']} veste responde a isso"
    if v == 'larga capa': return None if (f.get('vs_capa') or {}).get('esconde') else 'a capa não cobre nada: não há o que acordar' if 'legua' in C else nada
    if v == 'oferece braço':
        if 'morder' not in C: return nada
        if f.get('vs_manga'): return 'o braço já está oferecido' if f['vs_manga'] == 'oferecida' else 'já há uma boca presa na manga: `chamar soltar manga` a solta'
        return None if any(o.get('bicho') for o in _L().inimigos(S, f)) else 'não há bicho de pé que morda'
    if v == 'soltar manga': return None if f.get('vs_manga') == 'presa' else 'nenhuma boca está presa na manga' if 'morder' in C else nada
    return None


def _conta(S, f, al):
    c = coro(S, f)
    if not c: return (MUDO if _ess(S, f).get('coro') else f"nada no que {f['nome']} veste responde a isso"), None      # calado pela resposta: sem contar que há resposta
    e, n = c; L = _L(); info = COROS[e]; k = f.get('vs_coro') or {}
    if not info['v']: return f"o coro de {e} não se pede: age sozinho", None
    if info['usos'] and k.get('usos', 0) >= info['usos'](n): return 'as três peças já deram o que tinham nesta luta', None
    al = [x for x in (_q(S, a) for a in al) if x]
    if e == 'fogo':
        F = _fogos(S)
        de = al[0] if al else next((o for o, _ in F if o['lado'] == f['lado'] and L.dist(f, o) <= 4), None)
        x = next((x for o, x in F if o is de), None)
        if not x: return 'não há fogo num corpo a até 4 casas para mandar', None
        if L.dist(f, de) > 4: return f"{de['nome']} está a mais de 4 casas", None
        para = al[1] if len(al) > 1 else next((o for o in sorted(L.inimigos(S, f), key=lambda o: L.dist(de, o)) if o is not de and L.dist(de, o) <= 3), None)
        if not para or para is de or L.dist(de, para) > 3: return f"não há a quem passar o fogo a até 3 casas de {de['nome']}", None
        return None, (e, n, de, para, x)
    if S['r'] == 0 and e in ('vento', 'som', 'tempo'): return 'a luta ainda não começou', None      # antes da rodada 1 ninguém anda nem joga
    if e == 'vento':
        a = al[0] if al else next((o for o in _amigos(S, f) if L.dist(f, o) <= 1), None)
        if not a or a is f or a['lado'] != f['lado'] or L.dist(f, a) > 1: return 'não há amigo colado para levar', None
        return None, (e, n, a)
    if e == 'sal':
        if f.get('vs_sal', 0) - k.get('sal', 0) < 1: return 'a roda pede 1 sal na carga', None
        if 'chuva' in S['tempo'] or 'vento' in S['tempo']: return 'a chuva e o vento levam o sal antes de a roda fechar', None
        if any(z[0] == 'roda' and z[4] == f['nome'] for z in S.get('vs_chao') or ()): return 'a roda já está riscada', None
        return None, (e, n)
    if e == 'luz':
        a = al[0] if al else max(L.inimigos(S, f), key=lambda o: o['pvmax'], default=None)
        if not a or a['lado'] == f['lado']: return 'não há em quem apontar', None
        return None, (e, n, a)
    if e == 'som':
        if k.get('som_r') == S['r']: return 'um grito por rodada', None
        anda = lambda o: L.inimigos(S, o) and min(L.dist(o, i) for i in L.inimigos(S, o)) > 1
        a = al[0] if al else next((o for o in sorted(_amigos(S, f), key=lambda o: o['nome']) if L.dist(f, o) <= 6 and not _rea().esta(S, o, 'calado') and anda(o)), None)
        if not a or a is f or a['lado'] != f['lado'] or L.dist(f, a) > 6 or _rea().esta(S, a, 'calado') or not anda(a): return 'nenhum amigo que o ouça (a até 6 casas) e tenha para onde andar', None
        return None, (e, n, a)
    if e == 'vida':
        if al: a = al[0]
        else: a = next((o for o in S['L'] if o is not f and o['lado'] == f['lado'] and o['estado'] == 'caido' and L.dist(f, o) <= 1), None) or next((o for o in sorted(_amigos(S, f), key=lambda o: o['pv'] / o['pvmax']) if L.dist(f, o) <= 1 and o['pv'] < o['pvmax']), None)
        if not a or a is f or a['lado'] != f['lado'] or a['estado'] not in ('pe', 'caido') or L.dist(f, a) > 1: return 'não há amigo colado (de pé ou caído) a quem dar', None
        if a['estado'] == 'pe' and a['pv'] >= a['pvmax']: return f"{a['nome']} está inteiro: não há o que dar", None
        q = min(int(f['pvmax'] * .1 * n), f['pv'] - 1, a['pvmax'] - max(0, a['pv']))
        if q < 1: return f"{f['nome']} não tem PV que dar", None
        return None, (e, n, a, q)
    if e == 'tempo':
        a = al[0] if al else max(_amigos(S, f), key=lambda o: o['pvmax'], default=None)
        if not a or a['lado'] != f['lado'] or a is f or a['estado'] != 'pe' or (S['fila'] and S['fila'][0] == a['nome']): return 'não há amigo de pé a quem emprestar o dia', None
        return None, (e, n, a)
    if e == 'sorte': return (None, (e, n)) if not k.get('aposta') else ('a aposta já está feita', None)
    if e == 'sangue':
        q = max(1, int(f['pvmax'] * .08))
        if f['pv'] <= q: return f"a veia pede {q} de PV, e {f['nome']} não os tem", None
        if k.get('veia'): return 'já está pago: o próximo golpe passa', None
        return None, (e, n, q)
    if e == 'fome':
        C = _come_o_que(S, f)
        if al: C = [x for x in C if x[0] is al[0]]
        if not C: return 'não há ferro largado no campo para comer', None
        return None, (e, n, C[0])
    if e == 'passagem':
        if k.get('mao_r') == S['r']: return 'uma vez por rodada', None
        am = [al[0]] if al else _amigos(S, f)
        a = next((o for o in am if o['lado'] == f['lado'] and o['estado'] == 'pe' and bool(o.get('sem_arma')) != bool(f.get('sem_arma'))), None)
        if not a: return 'não há mão vazia de um lado e arma do outro para passar', None
        return None, (e, n, a)
    return 'as três peças não respondem agora', None


def faz(S, f, verbo, alvos):
    """as ordens de `coro`, `larga capa`, `oferece braço` e `soltar manga` (chamadas por vestes). True se a fez"""
    L = _L(); alvos = list(alvos or ())
    if (pq := nao_serve(S, f, verbo)): _diz(S, f"  {pq}"); return True      # (a cena mudou entre a ordem e a vez)
    if verbo == 'larga capa':
        f['vs_capa'] = None; f['var_deve'] = f.get('var_deve', 0) + 1
        _diz(S, f"  {f['nome']} larga a capa: o que ela cobria acorda (custa uma ação)")
        V = _V()
        if V and hasattr(V, 'refaz'): V.refaz(S, f)
        return True
    if verbo == 'oferece braço': f['vs_manga'] = 'oferecida'; _diz(S, f"  {f['nome']} oferece a manga: o próximo bote de bicho vai nela"); return True
    if verbo == 'soltar manga':
        o = L.por_nome(S, f.pop('vs_boca', None))
        if o: _rea().tira(S, o, 'preso')
        f['vs_manga'] = None; _diz(S, f"  {f['nome']} solta a boca da manga"); return True
    if verbo != 'coro': return False
    porque, p = _nega(S, f, alvos)
    if porque: _diz(S, f"  {porque}"); return True
    e, n = p[0], p[1]; k = _cv(f); info = COROS[e]
    voz(S, f, e, n)
    if info['usos']: k['usos'] = k.get('usos', 0) + 1
    meu = _lido(S, f, e); resto = f" ({info['usos'](n) - k['usos']} por usar)" if info['usos'] and e not in ('tempo', 'luz') and meu else ''
    if e == 'fogo':
        _, _, de, para, (onde, x) = p
        if onde == 'filete': de['filetes'].remove(x); q, rod = x[0], x[1]
        else: q, rod = x[0], x[1]; de['sangra'] = None; de.pop('queimando', None)
        _diz(S, f"  {f['nome']} manda o fogo de {de['nome']} para {para['nome']}: {q} por rodada, {rod} rodada{'s' if rod > 1 else ''}{resto}")
        L._filete(S, para, q, rod, 'fogo'); _rea().toca(S, f, para, 'fogo')
    elif e == 'vento':
        a = p[2]; I = L.inimigos(S, f)
        if not I: return True
        o = min(I, key=lambda o: L.dist(f, o)); dx = 1 if o['x'] > f['x'] else -1
        if f['pv'] < f['pvmax'] / 3: dx = -dx
        passos = 0
        for _ in range(L._passo(S, f)):
            if f['estado'] != 'pe' or a['estado'] != 'pe' or L._nao_anda(S, f) or L._livre(S, f, f['x'] + dx, True) != 'sim' or L._livre(S, a, a['x'] + dx, True) != 'sim': break
            if L.dist(f, o) <= 1 and dx == (1 if o['x'] > f['x'] else -1): break
            d0, d1 = f['x'], a['x']; f['x'] += dx; a['x'] += dx; passos += 1
            para = L._pisou(S, f, d0, f['nome']); para = L._pisou(S, a, d1, a['nome']) or para
            if para: break
        _diz(S, f"  {f['nome']} leva {a['nome']} junto, {passos} casa{'s' if passos != 1 else ''}, sem golpe livre em nenhum{resto}")
    elif e == 'sal':
        k['sal'] = k.get('sal', 0) + 1; S.setdefault('vs_chao', []).append(['roda', f['x'], 1, 999, f['nome']])
        _diz(S, f"  {f['nome']} gasta 1 sal e risca a roda" + (': sem vida e espírito não entram nas casas ao lado enquanto ficar parado' if meu else ' no chão'))
    elif e == 'luz':
        a = p[2]; _rea().poe(S, a, 'marcado', 99, f['nome']); _rea().poe(S, f, 'marcado', 99, a['nome'])
        guarda = sorted({x[0] for u in ('arma', 'veste', 'foco') for x in (a.get('ess') or {}).get(u) or ()})
        _diz(S, f"  {f['nome']} aponta {a['nome']}" + ('' if not f.get('controla') else f": a luz mostra {guarda[0]} no que {a['nome']} leva" if guarda else f": a luz não acha nada escondido no que {a['nome']} leva"))      # a quem aponta, uma coisa só; do outro lado ninguém a ouve
        cobra(S, f, 'luz', '=ficou marcado para o outro lado', 1, f"e {f['nome']} fica marcado para eles")
    elif e == 'som':
        a = p[2]; k['som_r'] = S['r']; I = L.inimigos(S, a); andou = 0
        if I:
            o = min(I, key=lambda o: L.dist(a, o)); dx = 1 if o['x'] > a['x'] else -1
            for _ in range(2):
                if a['estado'] != 'pe' or L._nao_anda(S, a) or L.dist(a, o) <= 1 or L._livre(S, a, a['x'] + dx, True) != 'sim': break
                d0 = a['x']; a['x'] += dx; andou += 1
                if L._pisou(S, a, d0, a['nome']): break
        _diz(S, f"  {f['nome']} grita: {a['nome']} anda {andou} casa{'s' if andou != 1 else ''} agora, sem golpe livre{resto}")
    elif e == 'vida':
        _, _, a, q = p; f['pv'] -= q; S['dano_r'] += q / f['pvmax']
        g = L._cura(S, a, q, None, 'mão', 'seiva')
        _diz(S, f"  {f['nome']} dá a seiva: {q} de PV dele, {g} em {a['nome']}")
        if g > 0:
            a['pv'] = max(0, a['pv']) + g
            if a['estado'] == 'caido': a['estado'] = 'pe'; a['morte'] = [0, 0]; _diz(S, f"  {a['nome']} se levanta ({a['pv']}/{a['pvmax']})")
    elif e == 'tempo':
        a = p[2]; S['fila'].insert(0, a['nome']); k['deve_t'] = k.get('deve_t', 0) + 2
        _diz(S, f"  {f['nome']} empresta o dia: {a['nome']} joga outra vez, já")
        cobra(S, f, 'tempo', None, 0, f"{f['nome']} vai perder os 2 turnos seguintes", f"{f['nome']} fica mais velho de repente")
    elif e == 'sorte':
        k['aposta'] = True; _diz(S, f"  {f['nome']} dobra a aposta: o próximo golpe é crítico se acertar; se errar, o alvo devolve um crítico{resto}" if meu else f"  {f['nome']} aposta tudo no próximo golpe")
    elif e == 'sangue':
        q = p[2]; f['pv'] -= q; S['dano_r'] += q / f['pvmax']; k['veia'] = True
        _diz(S, f"  {f['nome']} paga {q} de PV na veia: aparar e escudo não valem contra o próximo golpe dele{resto}" if meu else f"  {f['nome']} abre a própria veia: {q} de PV")
    elif e == 'fome': _come(S, f, n, p[2])
    elif e == 'passagem': _passa_mao(S, f, p[2])
    return True


def _come(S, f, n, alvo):
    import tabelas as T
    L = _L(); o, k = alvo; it = S['itens'][k]; cat = max(1, it.get('cat', 0))
    it['dur'][0] = 0; o['sem_arma'] = True; f.setdefault('vs_comeu', []).append(it.get('id') or k)
    _diz(S, f"  {f['nome']} come {it['nome']}: some para sempre")
    pc = [(x.get('item'), x.get('nome')) for x in list((f.get('partes') or {}).values()) + [f.get('arma') or {}, f.get('escudo') or {}] if x.get('item') in S['itens']]
    gasta = [(S['itens'][i]['dur'][0] / S['itens'][i]['dur'][1], i, nm) for i, nm in pc if 0 < S['itens'][i]['dur'][0] < S['itens'][i]['dur'][1]]
    if gasta:
        _, i, nm = min(gasta, key=lambda x: (x[0], x[1])); S['itens'][i]['dur'][0] = S['itens'][i]['dur'][1]; _diz(S, f"    {nm} volta inteira")
    teto = max(0, int(f['pvmax'] * T.CURA_TETO) - f.get('curado', 0))
    g = min(f['pvmax'] - f['pv'], teto, int(f['pvmax'] * (2 + n) * cat / 100))
    g = L._cura(S, f, g, f, 'corpo', 'fome', teto)
    if g > 0: f['pv'] += g; f['curado'] = f.get('curado', 0) + g; S['dano_r'] -= g / f['pvmax']; _diz(S, f"    {f['nome']} se refaz: +{g} ({f['pv']}/{f['pvmax']})")


def _passa_mao(S, f, a):
    L = _L(); k = _cv(f); k['mao_r'] = S['r']
    da, rec = (a, f) if f.get('sem_arma') else (f, a)
    if L.D.d(3) == 1 and f.get('vs_coro_def', 2) == 2:
        perto = sorted((o for o in L.de_pe(S) if o is not da and o is not rec and not o.get('bicho')), key=lambda o: (L.dist(rec, o), o['nome']))
        if perto and L.dist(rec, perto[0]) <= L.dist(da, rec):
            rec = perto[0]; cobra(S, f, 'passagem', '=viu a arma cair na mão errada', 1, f"a arma vai à mão de quem estava mais perto: {rec['nome']}")
    for x in (da, rec):
        if 'vs_arma0' not in x: x['vs_arma0'] = x.get('arma')
    rec['arma'] = dict(da['arma']); rec['sem_arma'] = False; da['sem_arma'] = True
    _diz(S, f"  {da['nome']} passa a arma a {rec['nome']}, sem ação e sem distância")


def desfaz(S):
    """a arma que passou de mão volta ao dono no fim da luta"""
    for x in S['L']:
        if 'vs_arma0' in x: x['arma'] = x.pop('vs_arma0')


def _sabe_coro(f, e): return e in (f.get('vs_sabe_coro') or ())


def opcoes(S, f):
    """as opções da tela. É pergunta: nada se escreve. Sem a página, só o sinal de que há alguma coisa"""
    out = []; c = coro(S, f)
    if c and COROS[c[0]]['v']:
        e, n = c; info = COROS[e]; porque, p = _nega(S, f, [])
        sabe = _sabe_coro(f, e)
        if porque and not sabe: c = None      # sem a página, o que não serve agora não aparece: "não agora" já contava que há condição
    if c and COROS[c[0]]['v']:
        quem = [] if porque or not sabe or not info['v'][1] else [p[2]['nome'], p[3]['nome']] if e == 'fogo' else [p[2][0]['nome']] if e == 'fome' else [p[2]['nome']]
        ordem = ' '.join(['coro'] + [' e '.join(quem)]).strip()
        nome = _nome(e) if sabe else 'as três respondem: ?'
        out.append(dict(k='vs:coro', nome=nome, ordem=ordem, faz=TF.na_luta(TC.dito(info['regra'], n)) if sabe else 'as três peças puxam para o mesmo lado', preco=('uma ação' if info['v'][0] else 'sem gastar ação') if sabe else '?', pode=not porque, porque=porque or ''))
    if f.get('vs_capa') and f['vs_capa'].get('esconde'): out.append(dict(k='vs:larga capa', nome='largar a capa', ordem='larga capa', faz='o que ela cobre acorda', preco='uma ação', pode=True, porque=''))
    C = f.get('vs_cortes') or ()
    if 'morder' in C and not f.get('vs_manga') and any(o.get('bicho') for o in _L().inimigos(S, f)): out.append(dict(k='vs:oferece braço', nome='oferecer o braço', ordem='chamar oferece braço', faz='o próximo bote vai na manga: metade do dano, e a boca fica presa', preco='sem gastar ação', pode=True, porque=''))
    if f.get('vs_manga') == 'presa': out.append(dict(k='vs:soltar manga', nome='soltar a manga', ordem='chamar soltar manga', faz='larga a boca presa', preco='sem gastar ação', pode=True, porque=''))
    return out


def linhas_luta(S, f):
    """pedaços para a linha do quadro"""
    L = []; c = coro(S, f)
    if c and _lido(S, f, c[0]): L.append(f"coro: {_nome(c[0])} ({c[1]})")
    if (f.get('vs_coro') or {}).get('deve_t') and (f.get('controla') or _lido(S, f, 'tempo')): L.append(f"deve {f['vs_coro']['deve_t']} turno(s)")
    if (f.get('vs_coro') or {}).get('pessimos') and (f.get('controla') or _lido(S, f, 'sorte')): L.append(f"deve {f['vs_coro']['pessimos']} dado(s) péssimo(s)")
    if f.get('vs_manga') == 'presa': L.append('boca presa na manga')
    return L


@G.em('luta.linha', 66)
def _linha(S, f): return linhas_luta(S, f)


def _robo(S, f):
    """o robô só pede quando a conta está na mesa (D3.6)"""
    c = coro(S, f)
    if not c or not COROS[c[0]]['v']: return False
    porque, p = _nega(S, f, [])
    if porque: return False
    e = c[0]; L = _L()
    if e == 'tempo': return any(o['pv'] < o['pvmax'] / 5 and L.dist(o, p[2]) <= 1 for o in L.inimigos(S, f))
    if e == 'sangue': return f['pv'] > f['pvmax'] / 2 and bool(L.alvos(S, f, L.arma_de(S, f))) and any(L.guarda_de(S, x[0])[0] >= 3 for x in L.alvos(S, f, L.arma_de(S, f)))
    if e == 'fome': return f['pv'] < f['pvmax'] / 2
    if e == 'vida': return p[2]['estado'] == 'caido' or (p[2]['pv'] < p[2]['pvmax'] / 3 and f['pv'] > f['pvmax'] / 2)
    if e == 'sorte': x = (f.get('vs_coro') or {}).get('falta'); return x is not None and L.chance(x) >= N['sorte_robo'] and bool(L.alvos(S, f, L.arma_de(S, f)))
    if e == 'vento': return p[2]['pv'] < p[2]['pvmax'] / 3 and f['pv'] >= f['pvmax'] / 3
    if e == 'sal': return any(_morto_vivo(o) for o in L.inimigos(S, f))
    return True


ROBO = {'coro': _robo}


@G.em('luta.ordem', 34)
def _ordem(S, f, txt):
    """`coro [NOME [e NOME]]` (ou `chamar coro ...`): os alvos são opcionais, e o caído também se nomeia"""
    p = txt.strip().split()
    if p and p[0].lower() == 'chamar': p = p[1:]
    if not p or p[0].lower() != 'coro': return None
    c = coro(S, f)
    if not c: q = _nega(S, f, [])[0]; sys.exit(q if q == MUDO else f"{q}. Nada mudou.")
    if not COROS[c[0]]['v']: sys.exit(f"o coro de {c[0]} não se pede: age sozinho" if _sabe_coro(f, c[0]) else MUDO)
    vivos = [o for o in S['L'] if o['estado'] in ('pe', 'caido')]; al = []; ditos = _V().nomes_ditos(S, ' '.join(p[1:])); cabe = COROS[c[0]]['v'][1]
    if len(ditos) > cabe: _V().sobrou(' e '.join(x for x, _ in ditos[cabe:])) if _sabe_coro(f, c[0]) else sys.exit(MUDO)
    for nome, o in ditos:
        if o not in vivos: sys.exit(f'não há "{nome}" no campo. Há: {", ".join(o["nome"] for o in vivos)}')
        al.append(o['nome'])
    porque, _ = _nega(S, f, al)
    if porque: sys.exit(porque)
    if not COROS[c[0]]['v'][0]: faz(S, f, 'coro', al); return ''
    S['ordens'][f['nome']] = dict(acao='var', ac=['vs', 'coro', al], diz=txt); return ''


@G.em('luta.decide', 46)
def _decide(S, f, pagou):
    if f.get('bicho') or not (f.get('ess') or {}).get('coro') or not _robo(S, f): return None
    if COROS[coro(S, f)[0]]['v'][0]: return ('vs', 'coro', [])
    faz(S, f, 'coro', []); return None


# ====================================================================================================== AS VESTES: capa, cortes
def por_cima(E, pid):
    """a peça de por cima da pessoa (marca.por_cima), se existe, está inteira e é dela; senão None"""
    iid = ((E['gente'].get(pid) or {}).get('marca') or {}).get('por_cima')
    it = E['itens']['itens'].get(iid) if isinstance(iid, str) else None
    return it if it and it.get('dono') == pid and it.get('corte') in CORTES and (it.get('dur') or [1])[0] > 0 else None


def coberta(E, pid):
    """o que a capa cobre (dorme a essência, o coro e o brasão; a proteção segue): set(iid)"""
    cp = por_cima(E, pid) if G.vale(E) else None
    if not cp or cp['corte'] != 'legua': return set()
    return {it['id'] for it in _estado().pecas(E, pid)['veste'] if it.get('id') and set(it.get('cobre') or ()) & {'tronco', 'braços'}}


def cortes_de(E, pid):
    """as chaves dos cortes que a pessoa veste agora (a por cima e as de armadura)"""
    if not G.vale(E): return []
    out = [it['corte'] for it in _estado().pecas(E, pid)['veste'] if it.get('corte') in CORTES and (it.get('dur') or [1])[0] > 0 and CORTES[it['corte']]['tipo'] == 'armadura']
    cp = por_cima(E, pid)
    return out + ([cp['corte']] if cp else [])


def _remendos(E, it):      # (variedade) os consertos que a peça leva: os dela e os que vieram da obra de que nasceu
    return it.get('remendos', 0) + ((E['mundo'].get('oculto') or {}).get(f"peca/{it.get('id')}") or {}).get('remendos', 0)


def _brasao(E, it):
    return it.get('brasao') or ((E['mundo'].get('oculto') or {}).get(f"peca/{it.get('id')}") or {}).get('brasao')


def _donos_de_brasao(E):
    """{nome em minúsculas: ('casa', id) | ('reino', id)} do que há no mundo para se gravar: a casa nobre de pé e o reino"""
    import reinos
    d = {}
    for k, c in (E['mundo'].get('casas') or {}).items():
        if c.get('viva') and c.get('tipo') == 'nobre':
            n = c['nome'].lower(); d[n] = d[n.partition(' ')[2] or n] = d['casa ' + (n.partition(' ')[2] or n)] = ('casa', k, c['nome'])
    for r in reinos.TODOS:
        n = reinos.nome(E, r)
        if n and n != r: d[n.lower()] = ('reino', r, n)
    return d


def _direito(E, pid, brasao):
    """a farda só vale para quem é dela: da casa; ou, no reino, quem lhe serve de arma (guarda, soldado, capitão) no chão dele"""
    x = _donos_de_brasao(E).get(str(brasao).lower())
    if not x: return False
    p = E['gente'][pid]
    if x[0] == 'casa': return p.get('casa') == x[1]
    import reinos
    return p.get('papel') in ('guarda', 'soldado', 'capitão') and reinos.reino_de(E, p.get('lugar')) == x[1]


# ====================================================================================================== OS CONJUNTOS DE GENTE
def _desta_area(E, pid):
    """O NEUTRO: sem peça com essência, corte ou brasão no corpo, a roupa não diz nada e não há conjunto (luta e fala de antes, dado por dado)"""
    import essencias as ES, materiais as A
    return por_cima(E, pid) is not None or any(it.get('corte') or _brasao(E, it) or ES.da_peca(A.vista(E, it)) for it in _pecas(E, pid))


def _dia_da_1a(it):
    h = (it.get('historia') or [''])[0]
    return h.split(':')[0] if h.startswith('Dia ') else None


def _par(E, pid):
    """(o outro, a peça dele) dos Parelhos: uma peça de cada, da mesma mão e do mesmo dia"""
    meus = {(it.get('feito_por'), _dia_da_1a(it)) for it in _pecas(E, pid) if it.get('feito_por') and _dia_da_1a(it)}
    if not meus: return None
    for it in E['itens']['itens'].values():
        q = it.get('dono')
        if q and q != pid and it.get('uso') and (it.get('feito_por'), _dia_da_1a(it)) in meus and (E['gente'].get(q) or {}).get('estado') == 'vivo': return q, it
    return None


def _morto_de(E, pid):
    """o morto de quem a pessoa veste três peças, ou None"""
    ids = {it.get('id') for it in _pecas(E, pid)}
    for q, p in E['gente'].items():
        if p.get('estado') == 'morto' and len(ids & set((p.get('morte') or {}).get('vestia') or ())) >= 3: return q
    return None


def conjunto(E, pid):
    """a chave do conjunto de gente que se reconhece no que a pessoa usa (o primeiro da tabela), ou None"""
    if not G.vale(E) or pid not in E['gente'] or not _desta_area(E, pid): return None
    P = [it for it in _pecas(E, pid) if (it.get('dur') or [1])[0] > 0]
    if len(P) < 2: return None
    if len(P) >= 3:
        if _morto_de(E, pid): return 'morto'
        b = [x for x in (_brasao(E, it) for it in P) if x]
        if any(b.count(x) >= 3 and _direito(E, pid, x) for x in set(b)): return 'farda'
        f = [it.get('feito_por') for it in P if it.get('feito_por')]
        for q in set(f):
            g = E['gente'].get(q)
            if f.count(q) >= 3 and g and g.get('estado') == 'vivo' and q != pid: return 'mao'
        if _enxoval(E, pid, P): return 'enxoval'
    if _par(E, pid): return 'parelhos'
    if len(P) >= 3:
        d = [it.get('de_onde') for it in P if it.get('de_onde')]
        if any(d.count(x) >= 3 for x in set(d)): return 'ermo'
        baixas = [it for it in P if it.get('cat', 0) <= 1]
        if len(baixas) >= 3 and sum(1 for it in baixas if _remendos(E, it) >= 3) >= 3 and not any(it.get('cat', 0) >= 3 for it in P): return 'remendado'
    return None


def _enxoval(E, pid, P):
    """[nomes] de três que deram, ou []: a última linha de troca de dono é de presente"""
    quem = []
    nomes = {p['nome']: q for q, p in E['gente'].items()}
    for it in P:
        for h in reversed(it.get('historia') or []):
            t = h.split(': ', 1)[-1]
            n = t.split(' deu a ')[0] if ' deu a ' in t else t.split(' a entregou a ')[0] if ' a entregou a ' in t else None
            if n and n in nomes and nomes[n] != pid: quem.append(nomes[n]); break
            if ' vendeu ' in t or ' comprou ' in t: break
    return list(dict.fromkeys(quem)) if len(set(quem)) >= 3 else []


# ====================================================================================================== O QUE A ROUPA DIZ
def _terra(E, lid):
    """as linhas de DIZ que valem no lugar: ['aldeia' ...]"""
    l = E['lugares'].get(lid) or {}; R = _mod('reinos'); r = R.reino_de(E, lid) if R else None
    tipo = l.get('tipo') or ''
    out = ['guerra']
    if r == 'r_orvalia': out += ['lume'] if 'lume' in (l.get('nome') or '').lower() else ['orvalia']
    elif r == 'r_quitania': out += ['quitania'] + (['penhor'] if 'penhor' in (l.get('nome') or '').lower() else [])
    elif r == 'r_grundar': out += ['mina'] if tipo in ('masmorra', 'sala') or 'mina' in (l.get('nome') or '').lower() else ['grundar']
    elif r == 'r_mares': out += ['mares']
    else:
        out.append('corte' if tipo in ('capital', 'cidade', 'quartel', 'castelo') else 'aldeia')
    return out


def _ess_vistas(E, pid):
    """{essência} das peças que se veem na pessoa (a capa esconde o tronco e os braços)"""
    import materiais as A, essencias as ES
    esc = coberta(E, pid); return {x[0] for it in _pecas(E, pid) if it.get('id') not in esc and (it.get('dur') or [1])[0] > 0 for x in ES.da_peca(A.vista(E, it))}


def _leitor(E, pid):
    """de quem é o caderno que vale para se ler `pid`: o dele, se é quem joga; do resto do mundo, o de quem joga"""
    return pid if (E['gente'].get(pid) or {}).get('jogador') else _estado().eu(E) or pid


def _motivo(E, pid, sinal, motivo):
    """o motivo como se pode ler: o sinal que só a essência mostra pede a página dela"""
    q = _leitor(E, pid); V = _V()
    if sinal == 'coro_fundo': c = coro_fora(E, pid); return motivo if c and _sabe(E, q, c[0]) else TC.ALGO
    es = [e for e in TC.SINAL_ESS.get(sinal, ()) if e in _ess_vistas(E, pid)]
    return motivo if all(V.conhecida(E, q, e) for e in es) else TC.ALGO


def sinais(E, pid):
    """o que se VÊ na pessoa: {sinal}. A capa esconde o tronco e os braços, nunca o elmo, a arma e a bota"""
    esc = coberta(E, pid); q = _estado().pecas(E, pid); vis = [it for it in _pecas(E, pid) if it.get('id') not in esc and (it.get('dur') or [1])[0] > 0]
    arm = [it for it in q['veste'] if it.get('id') not in esc and it.get('corte') not in ('legua', 'avental')]
    C = cortes_de(E, pid); O = E['mundo'].get('oculto') or {}; p = E['gente'][pid]; s = set()
    mat = {it.get('material') for it in arm}
    if any(_remendos(E, it) for it in vis): s.add('remendo')
    if 'avental' in C: s.add('avental')
    if 'couro' in mat: s.add('couro')
    if mat and mat <= {'couro'}: s.add('so_couro')
    if any(it.get('material') == 'placa' for it in arm): s.add('placa')
    if any(it.get('material') == 'placa' and 'cabeça' in (it.get('cobre') or ()) for it in arm): s.add('elmo')
    if any(_brasao(E, it) for it in vis): s.add('brasao')
    cj = conjunto(E, pid)
    if cj in ('farda', 'mao', 'remendado'): s.add(cj)
    if cj == 'morto': s.add('defunto')
    if 'legua' in C:
        s.add('capa')
        if (por_cima(E, pid) or {}).get('dur', [0, 0])[0] >= (por_cima(E, pid) or {}).get('dur', [0, 1])[1]: s.add('capa_limpa')
    if set(C) & set(TC.MASCARAS): s.add('mascara')
    if 'fole' in C: s.add('fole')
    es = _ess_vistas(E, pid)
    if es & {'som', 'luz'}: s.add('soa')
    if 'elo' in es: s.add('elo')
    if 'silêncio' in es: s.add('mudo')
    c = coro_fora(E, pid)
    if c and c[0] in ('terra', 'som', 'peso'): s.add('coro_fundo')
    if any(it.get('feito_por') for it in vis): s.add('autor')
    if vis and not any(it.get('feito_por') for it in vis): s.add('sem_autor')
    if any(it.get('feito_por') == pid and it.get('dur') and it['dur'][0] < it['dur'][1] for it in vis): s.add('propria')
    if any(' deu a ' in h or ' a entregou a ' in h for it in vis for h in (it.get('historia') or [])[-1:]): s.add('dada')
    if not any('pés' in (it.get('cobre') or ()) or 'pernas' in (it.get('cobre') or ()) for it in q['veste']): s.add('descalco')
    if (p.get('carga') or {}).get('corda'): s.add('corda')
    com = [x for x in ((p.get('marca') or {}).get('com') or []) if x in E['gente']]
    if com and any(_brasao(E, it) and any(_brasao(E, o) == _brasao(E, it) for x in com for o in _pecas(E, x)) for it in vis): s.add('igual')
    return s


def tracos(E, pid, lid=None, ouvinte=None):
    """[(n, 'a capa limpa')] do que a roupa diz no lugar (e a este ouvinte). Não lê eventos.jsonl. Um sinal só conta uma vez: o de maior peso"""
    if not G.vale(E) or pid not in E['gente']: return []
    if not _desta_area(E, pid): return []
    lid = lid or E['gente'][pid]['lugar']; s = sinais(E, pid); out = {}
    papel = (E['gente'].get(ouvinte) or {}).get('papel') if ouvinte else None
    for t in _terra(E, lid):
        for sinal, n, papeis, motivo in TC.DIZ[t]['sinais']:
            if sinal not in s or (papeis and papel not in papeis): continue
            if sinal not in out or abs(n) > abs(out[sinal][0]): out[sinal] = (n, _motivo(E, pid, sinal, motivo))
    return sorted(out.values(), key=lambda x: (-x[0], x[1]))


def _custas_fala(E, pid, ouvinte, jeito, lid):
    """os defeitos que falam: o coro (sombra, silêncio) e os da veste (vestes.VESTE_FALA), com o número. Sem a página, o número é o mesmo e o motivo é "algo na roupa\""""
    out = []; c = coro_fora(E, pid); p = E['gente'][pid]; V = _V(); TVF = getattr(V, 'VESTE_FALA', None) or __import__('tabelas_vestes').VESTE_FALA
    import tabelas_mundo as M
    noite = E['relogio']['bloco'] in M.ESCUROS
    conhece = any(m.get('de') == pid for m in (E['gente'].get(ouvinte) or {}).get('memoria') or []) if ouvinte else False
    if c and c[0] == 'sombra' and ouvinte and _def_coro(E, pid, 'sombra') == 2: out.append((-4, 'a sombra comprida' if _sabe_dobro(E, _leitor(E, pid), 'sombra') else TC.ALGO))
    if c and c[0] == 'silêncio' and conhece and _def_coro(E, pid, 'silêncio') == 2: out.append((-4, 'sem voz: só gesto' if _sabe_dobro(E, _leitor(E, pid), 'silêncio') else TC.ALGO))
    f = getattr(V, 'custas', None)
    if f:
        import materiais as A
        q = f([A.vista(E, it) for it in _inteiras(E, pid)], coro_fora(E, pid) or ())
        for e, (n, quando, frase) in TVF.items():
            d = q.get(e, 0)
            if not d or d >= 2 or not ouvinte: continue
            if quando == 'noite' and not noite or quando == 'mentira' and jeito != 'mentira': continue
            v = int(round(n * d))
            if v: out.append((v, frase if V.conhecida(E, _leitor(E, pid), e) else TC.ALGO))
    return out


def _def_coro(E, pid, e):
    """0, 1 ou 2: quanto o defeito do coro `e` cobra desta pessoa (peças dadas e tratadas)"""
    V = _V(); f = getattr(V, 'custas', None)
    if not f: return 2
    import materiais as A
    return f([A.vista(E, it) for it in _inteiras(E, pid)], (e, 1)).get(e, 0)


@G.em('fala.conta', 60)
def _fala(E, pid, ouvinte, degrau, jeito):
    """o maior e o menor traço da roupa (um de cada), de −3 a +3; com o costume da área 12, a soma fica entre −4 e +4. Os defeitos que falam vêm por fora, com o número deles"""
    if not G.vale(E) or not ouvinte or ouvinte not in E['gente'] or pid not in E['gente']: return []
    lid = E['gente'][ouvinte]['lugar']
    L = tracos(E, pid, lid, ouvinte)
    out = []
    pos = max((x for x in L if x[0] > 0), default=None, key=lambda x: x[0]); neg = min((x for x in L if x[0] < 0), default=None, key=lambda x: x[0])
    out = [x for x in (pos, neg) if x]
    cj = conjunto(E, pid); dito = []
    if cj == 'morto':
        m = _morto_de(E, pid); q = E['gente'][ouvinte]
        if m and (m in (q.get('lacos') or {}) or any(x.get('de') == m for x in q.get('memoria') or [])):
            import tabelas_mundo as M
            velado = E['relogio']['bloco'] in M.ESCUROS or set(cortes_de(E, pid)) & set(TC.MASCARAS)
            dito.append((2, f"o tomam por {E['gente'][m]['nome']}") if velado else (-3, f"as peças de {E['gente'][m]['nome']}, à luz"))
    elif cj == 'farda' and E['gente'][ouvinte].get('papel') in ('guarda', 'soldado', 'capitão'): dito.append((2, 'a farda'))
    elif cj == 'remendado' and E['gente'][ouvinte].get('papel') in ('mercador', 'mercadora', 'nobre'): dito.append((-2, 'o remendado: passa por ele sem olhar'))
    out += dito
    R = _mod('reinos'); base = 0
    if R:
        try: base = sum(v for v, _ in R._fala(E, pid, ouvinte, degrau, jeito))
        except (KeyError, AttributeError): base = 0
    soma = sum(v for v, _ in out); alvo = max(-3, min(3, soma)); alvo = max(-4 - min(base, 0), min(4 - max(base, 0), alvo))
    sobra = soma - alvo
    while sobra and out:
        i = max(range(len(out)), key=lambda i: out[i][0] * (1 if sobra > 0 else -1)); v, t = out[i]
        if (sobra > 0 and v <= 0) or (sobra < 0 and v >= 0): break
        d = min(abs(sobra), abs(v)) * (1 if sobra > 0 else -1); out[i] = (v - d, t); sobra -= d
    if 'bico' in cortes_de(E, pid): out.append((-3, 'o bico abafa a fala'))
    return [x for x in out if x[0]] + _custas_fala(E, pid, ouvinte, jeito, lid)


@G.em('fala.recusa', 60)
def _fala_recusa(E, pid, ouvinte, caminho, jeito):
    if not G.vale(E) or pid not in E['gente']: return None
    c = coro_fora(E, pid)
    if not c: return None
    e = c[0]
    if e == 'silêncio' and ouvinte and _def_coro(E, pid, e) == 2 and not any(m.get('de') == pid for m in (E['gente'].get(ouvinte) or {}).get('memoria') or []):
        return 'a voz não sai, e quem não o conhece não entende o gesto: tire uma das três peças, ou fale com quem o conhece' if _sabe_dobro(E, _leitor(E, pid), e) else f'a boca mexe, e não sai som: {TC.ALGO} (?)'
    if e == 'luz' and caminho == 'mentira' and ouvinte and _def_coro(E, pid, e) == 2: return 'a mentira não passa: a luz na roupa o entrega a quem o vê' if _sabe_dobro(E, _leitor(E, pid), e) else f'a mentira não passa: {TC.ALGO} (?)'
    return None


@G.em('fala.depois', 62)
def _depois_da_fala(E, pid, ouvinte, ok, jeito):
    """o defeito do coro que acabou de cobrar na conversa abre a página dele a quem joga"""
    if not G.vale(E) or not ouvinte or pid not in E['gente'] or not E['gente'][pid].get('jogador') or ouvinte not in E['gente']: return []
    c = coro_fora(E, pid)
    if not c or c[0] not in ('sombra', 'silêncio') or _def_coro(E, pid, c[0]) != 2: return []
    ef = _ensina_dobro(E, pid, c[0])
    if not ef: return []
    _passa(E, pid, ef, f"{E['gente'][pid]['nome']} percebe o que as três cobram na conversa"); return [f"As três cobram: {TC.dito(COROS[c[0]]['dobro'], c[1])}."]


@G.em('passiva', 62)
def _passiva(E, p, gancho, ctx):
    """ninguém o pega de tocaia: o feltro sempre; a Sombra Comprida, de noite e no escuro da masmorra. O prego cala os dois"""
    if E is None or gancho != 'surpresa' or not G.vale(E): return 0
    pid = next((k for k, v in E['gente'].items() if v is p), None)
    if not pid: return 0
    import tabelas_mundo as M
    C = cortes_de(E, pid); c = coro_fora(E, pid)
    if 'prego' in C: return 0
    if 'feltro' in C: return 1
    return int(bool(c and c[0] == 'sombra' and (E['relogio']['bloco'] in M.ESCUROS or (E['lugares'].get(p.get('lugar')) or {}).get('tipo') in ('masmorra', 'sala'))))


@G.em('viagem.chega', 62)
def _chega(E, pid):
    """o primeiro olhar: uma linha, só se a roupa muda alguma coisa, e só se ele trocou de roupa desde a última vez ali"""
    if not G.vale(E) or pid not in E['gente']: return []
    p = E['gente'][pid]; lid = p['lugar']; L = tracos(E, pid, lid)
    if not L: return []
    cj = conjunto(E, pid); novo = _agiu_ja(E, pid, cj) if cj in ('farda', 'morto') else []
    sig = f"{lid}|" + ','.join(t for _, t in L)
    if (p.get('marca') or {}).get('vs_olhar') == sig: return []
    _estado().aplica(E, 'servico', [['pessoa', pid, 'marca.vs_olhar', 'poe', sig]], texto=f"{p['nome']} é olhado ao chegar")
    v, t = max(L, key=lambda x: abs(x[0]))
    return [f"  A gente de {E['lugares'][lid]['nome']} olha {t} antes do rosto" + (f" (bem visto, +{v})" if v > 0 else f" (mal visto, {v})") + '.'] + novo


@G.em('comida.racao', 60)
def _racao(E, pid):
    """vida come por dois, fome por três"""
    if not G.vale(E) or pid not in E['gente']: return None
    c = coro_fora(E, pid)
    if not c or c[0] not in ('vida', 'fome') or _def_coro(E, pid, c[0]) != 2: return None
    q = 2 if c[0] == 'vida' else 3; tem = (E['gente'][pid].get('carga') or {}).get('comida', 0)
    if tem < 1: return None
    q = min(q, tem); _cobrou(E, pid, c[0], 'carga.comida', q - 1)
    return q, _ensina_dobro(E, pid, c[0])


def _peca_do_coro(E, pid, e):
    import essencias as ES, materiais as A
    return next((it for it in _inteiras(E, pid) if any(x[0] == e for x in ES.da_peca(A.vista(E, it)))), None)


def _ensina_dobro(E, pid, e):
    """[efeitos] da página do defeito em dobro, na primeira vez que ele cobra de quem joga (na luta quem a abre é volta_ef)"""
    if not E['gente'][pid].get('jogador') or _sabe_dobro(E, pid, e): return []
    import caderno as C; return C.aprende(E, pid, f'comb/coro-{e}', f"{_nome(e)} cobra em dobro: {TC.dito(COROS[e]['dobro'])}." if _sabe(E, pid, e) else f"As três cobram: {TC.dito(COROS[e]['dobro'])}.")


def _cobrou(E, pid, e, o_que, q):
    """o defeito em dobro cobrado no dia: entra na conta da peça (só a do jogador se lê)"""
    it = _peca_do_coro(E, pid, e)
    if it and q:
        import materiais_defeito as X; X.cobrou(E, dict(it, dono=pid), o_que, q)


# ====================================================================================================== ficha e volta
@G.em('ficha.gente', 75)
def _ficha(E, p, F):
    """o que a luta precisa saber do mundo: a escolha do coro, a Linha, o sal, os cortes, o conjunto, a dívida, o que já se sabe"""
    if not G.vale(E): return
    pid = F.get('id')
    if not pid or pid not in E['gente']: return
    m = p.get('marca') or {}; sabidas = [k.split('@')[0].split('/')[1] for k, v in (m.get('caderno') or {}).items() if v and k.startswith('ess/') and k.endswith('@coro')]
    if sabidas: F['vs_sabe_coro'] = sabidas      # também a quem não veste coro: é o que deixa ler o do outro
    if not _pecas(E, pid) and not por_cima(E, pid): return
    C = cortes_de(E, pid)
    if C: F['vs_cortes'] = C
    cp = por_cima(E, pid); esc = coberta(E, pid)
    if cp and esc: F['vs_capa'] = dict(id=cp['id'], esconde=sorted(esc))
    cj = conjunto(E, pid)
    if cj:
        F['conjunto'] = cj
        if cj == 'parelhos': F['vs_par'] = _par(E, pid)[0]
    c = coro_fora(E, pid)
    if not c: return
    import tabelas_mundo as M
    e = c[0]; F['vs_quer'] = e; F['vs_coro_def'] = _def_coro(E, pid, e)
    if E['relogio']['bloco'] in M.ESCUROS: F['vs_noite'] = True
    if e == 'sal': F['vs_sal'] = (p.get('carga') or {}).get('sal', 0)
    if e == 'elo':
        L = m.get('linha_de_casa') or {}
        if L.get('com'):
            F['vs_linha'] = L['com']; F['vs_linha_pode'] = E['relogio']['dia'] - L.get('usou', -999) >= 84 // c[1]
    d = (m.get('deve_coro') or {}).get('tempo', 0)
    if d: F['vs_coro'] = dict(deve_t=d)


def volta_ef(E, S, f, pid, ja):
    """os efeitos do coro na volta ao mundo (chamada por vestes em luta.volta)"""
    desfaz(S)
    if not G.vale(E) or pid not in E['gente']: return []
    p = E['gente'][pid]; k = f.get('vs_coro') or {}; m = p.get('marca') or {}; ef = []; dia = E['relogio']['dia']; vivo = f['estado'] != 'morto'
    if k.get('sal'):
        q = min(k['sal'], (p.get('carga') or {}).get('sal', 0))
        if q: ef.append(['pessoa', pid, 'carga.sal', 'soma', -q])
    if vivo and (k.get('deve_t') or (m.get('deve_coro') or {}).get('tempo')): ef.append(['pessoa', pid, 'marca.deve_coro', 'poe', {'tempo': k.get('deve_t', 0)}])
    cj = f.get('conjunto')
    if cj and (f.get('vs_conj_agiu') or cj in ('parelhos', 'enxoval')): ef += _agiu(E, pid, cj)
    if k.get('linha') and m.get('linha_de_casa'): ef.append(['pessoa', pid, 'marca.linha_de_casa', 'poe', dict(m['linha_de_casa'], usou=dia)])
    if p.get('jogador'):
        import caderno as C
        for v in f.get('vs_viu_c') or []:
            if v[0] == 'coro': ef += C.aprende(E, pid, f"ess/{v[1]}@coro", f"{_nome(v[1])}: {TC.dito(COROS[v[1]]['regra'], v[2])}. Cala: {COROS[v[1]]['resposta']}.")
            elif v[0] == 'coro-dobro' and not C.sabe(p, f"comb/coro-{v[1]}"): ef += C.aprende(E, pid, f"comb/coro-{v[1]}", f"{_nome(v[1])} cobra em dobro: {TC.dito(COROS[v[1]]['dobro'])}.")
    viu = lambda e: [] if ['coro-dobro', e, 1] in (f.get('vs_viu_c') or []) else _ensina_dobro(E, pid, e)
    if vivo and coro_fora(E, pid):
        e = coro_fora(E, pid)[0]
        if e == 'sal' and len(f.get('feridas') or []) > f.get('feridas_antes', 0) and _def_coro(E, pid, e) == 2:
            ef += [['pessoa', pid, 'cansaco', 'soma', 1]] + viu(e); _cobrou(E, pid, e, 'cansaco', 1)
        if e == 'mente' and _def_coro(E, pid, e) == 2:
            mortos = sum(1 for o in S['L'] if o['estado'] == 'morto' and not o.get('bicho') and o.get('agressor') == f['nome'] and o['lado'] != f['lado'])
            if mortos: ef += [['pessoa', pid, 'cansaco', 'soma', 2 * mortos]] + viu(e); _cobrou(E, pid, e, 'cansaco', 2 * mortos)
    return ef


def depois(E, S):
    """a peça comida sai do Livro, num evento só, depois de fechada a luta"""
    ef = []; L = []
    for f in S['L']:
        for iid in f.get('vs_comeu') or []:
            it = E['itens']['itens'].get(iid)
            if it: ef.append(['item', iid, 'some']); L.append(f"  {it['nome']} foi comida: não volta.")
    if ef: _estado().aplica(E, 'servico', ef, texto='o que foi comido some')
    return L


@G.em('luta.depois', 62)
def _depois(E, S): return depois(E, S)


# ====================================================================================================== o dia
def dia_ef(E, pid, *a, **k):
    """o que o coro cobra por dia (uma vez por dia, a quem anda em cena): os efeitos"""
    if not G.vale(E) or pid not in E['gente']: return []
    p = E['gente'][pid]; m = p.get('marca') or {}; dia = E['relogio']['dia']
    if p.get('estado') != 'vivo' or m.get('vs_coro_dia') == dia: return []
    c = coro_fora(E, pid)
    if not c or _def_coro(E, pid, c[0]) != 2: return []
    e = c[0]; ef = []
    if e == 'podridão':
        q = min(1, (p.get('carga') or {}).get('comida', 0))
        if q: ef.append(['pessoa', pid, 'carga.comida', 'soma', -q]); _cobrou(E, pid, e, 'carga.comida', q)
    elif e == 'sangue':
        u = m.get('luta_dia', m.get('vs_sangue_desde'))
        if u is None: ef.append(['pessoa', pid, 'marca.vs_sangue_desde', 'poe', dia])
        elif dia - u >= 3:
            pm = _estado().pv_max(p); q = min(int(pm * .1), p['pv'] - int(math.ceil(pm / 2)))
            if q > 0: ef.append(['pessoa', pid, 'pv', 'soma', -q]); _cobrou(E, pid, e, 'pv', q)
    elif e == 'peso' and _estado().viagem(E, pid): ef.append(['pessoa', pid, 'cansaco', 'soma', 2]); _cobrou(E, pid, e, 'cansaco', 2)
    if any(x[2] != 'marca.vs_sangue_desde' for x in ef): ef += _ensina_dobro(E, pid, e)
    if ef: ef.append(['pessoa', pid, 'marca.vs_coro_dia', 'poe', dia])
    return ef


# ---------- quem ensina os cortes que não se copiam da rua ----------
MESTRES = ('ferreiro', 'coureiro')


def _ensinam(E, k):
    """[pid] de quem, vivo, sabe cortar `k` e o ensina"""
    return [q for q, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('lugar') in E['lugares'] and k in ((p.get('marca') or {}).get('vs_ensina') or ())]


def _reparte(E):
    """[efeitos]: cada corte que não se copia da rua e que ninguém vivo ensina passa a ser de um ferreiro ou coureiro do mundo: de preferência do reino de quem joga, e quem ainda não ensina outro. Quem é, só a sorte fixa do mundo sabe"""
    import reinos
    est = _estado(); eu = est.eu(E); casa = reinos.reino_de(E, E['gente'][eu]['lugar']) if eu else None; ef = []
    tem = {q: list((p.get('marca') or {}).get('vs_ensina') or ()) for q, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') in MESTRES and p.get('lugar') in E['lugares'] and not est.fora(E, q)}
    for k in CORTES:
        if CORTES[k]['copia'] or _ensinam(E, k) or not tem: continue
        q = min(sorted(tem), key=lambda q: (reinos.reino_de(E, E['gente'][q]['lugar']) != casa, len(tem[q]), est.sorte_fixa(E, f'vestes|corte|{k}|{q}').random()))
        tem[q].append(k); ef = [x for x in ef if x[1] != q] + [['pessoa', q, 'marca.vs_ensina', 'poe', list(tem[q])]]
    return ef


def entrada_ef(E):
    """(vestes.efeitos_entrada) os cortes que não se copiam da rua ganham quem os ensine"""
    ef = _reparte(E); return [('gera', ef, '(segredo do Mestre) quem sabe os cortes', None)] if ef else []


def semana_ef(E):
    """a virada da semana: morto o último que sabia um corte, outro o tinha aprendido"""
    return _reparte(E)


@G.em('peca.vendida', 62)
def _vendida(E, pid, iid, lid):
    """o Enxoval: quem deu sabe que a peça foi vendida"""
    if not G.vale(E): return []
    it = E['itens']['itens'].get(iid) or {}; nomes = {p['nome']: q for q, p in E['gente'].items()}; ef = []
    for h in reversed(it.get('historia') or []):
        t = h.split(': ', 1)[-1]
        n = t.split(' deu a ')[0] if ' deu a ' in t else t.split(' a entregou a ')[0] if ' a entregou a ' in t else None
        if n:
            q = nomes.get(n)
            if q and q != pid:
                import gente; ef = gente.lembra(E, q, pid, 'vendeu o que eu lhe dei', -2)
            break
    if not ef: return []
    _estado().aplica(E, 'servico', ef, texto='quem deu soube da venda')
    return [f"  Quem lhe deu essa peça vai saber que você a vendeu."]


@G.em('ermo.encontro', 62)
def _ermo(enc, E, pid, L):
    """a Pele da Terra: os bichos daquele ermo não atacam primeiro"""
    if not G.vale(E) or conjunto(E, pid) != 'ermo' or enc.get('viu') != 'bicho' or not enc.get('investe'): return enc
    d = [it.get('de_onde') for it in _pecas(E, pid)]; onde = E['gente'][pid]['marca'].get('caca', {}).get('ermo')
    if d.count(onde) < 3: return enc
    L.append('  O bicho rodeia, mede as peles no seu corpo, e não ataca primeiro.')
    L += _agiu_ja(E, pid, 'ermo')
    return dict(enc, investe=False, persegue=False)


@G.em('viagem.encontro', 62)
def _estrada(enc, E, pid, v):
    if not G.vale(E) or not enc or enc.get('tipo') != 'bando' or conjunto(E, pid) != 'remendado': return enc
    _agiu_ja(E, pid, 'remendado')
    return False


@G.em('gente.ver', 62)
def _ver(E, pid):
    if not G.vale(E) or pid not in E['gente']: return []
    L = linhas_mesa(E, pid); eu = _estado().eu(E); out = ['a veste: ' + ' · '.join(L)] if L else []
    novos = [k for k in (E['gente'][pid].get('marca') or {}).get('vs_ensina') or () if k in CORTES and eu and not _conhece_corte(E, eu, k)] if eu and eu != pid and _estado().onde(E, pid) == _estado().onde(E, eu) else []
    return out + (['ensina a cortar: ' + ', '.join(CORTES[k]['nome'] for k in novos) + ' (`vestes.py aprende`)'] if novos else [])


@G.em('obra.nasce', 62)
def _nasce(E, pid, o, it):
    """o corte e o brasão que a obra trazia entram na peça (e o reforço não os perde)"""
    if not G.vale(E): return
    v = E['itens']['itens'].get(o.get('reforca')) or {}
    for k in ('corte', 'brasao'):
        x = o.get(k) or (_brasao(E, v) if k == 'brasao' and v else v.get(k))
        if x: it.setdefault(k, x)
    if v and (r_ := _remendos(E, v)): it.setdefault('remendos', r_)      # (variedade) o reforço leva os remendos: a peça nova nasce com outro número
    c = CORTES.get(it.get('corte'))
    if c and c['tipo'] == 'por_cima': it.update(cobre=[], uso=None, efeitos=[]); [it.pop(x, None) for x in ('efeitos_livres', 'cheios_livres', 'degrau')]      # nenhum efeito agiria nela
    onde = (E['gente'][pid].get('marca') or {}).get('vs_ermo')
    if onde and it.get('material') == 'couro' and not o.get('reforca'): it.setdefault('de_onde', onde)


@G.em('conserto', 62)
def _remendo(E, pid, iid, q):
    """cada conserto fica na peça (o conjunto do Remendado conta três)"""
    if not G.vale(E) or iid not in E['itens']['itens']: return
    n = ((E['mundo'].get('oculto') or {}).get(f'peca/{iid}') or {}).get('remendos', 0)
    _estado().aplica(E, 'servico', [['mundo', 'oculto', f'peca/{iid}.remendos', 'poe', n + 1]], texto='a peça leva mais um remendo')


@G.em('ermo.entra', 62)
def _no_ermo(E, pid, lid):
    """o último ermo em que a pessoa andou: a peça de couro que ela forjar leva o nome dele; e a Pele da Terra se reconhece lá"""
    if not G.vale(E) or pid not in E['gente']: return []
    if (E['gente'][pid].get('marca') or {}).get('vs_ermo') != lid: _estado().aplica(E, 'servico', [['pessoa', pid, 'marca.vs_ermo', 'poe', lid]], quem=[pid], texto='(segredo do Mestre) o último ermo')
    return []


def _agiu(E, pid, k):
    """os efeitos da página do conjunto, na primeira vez que ele age"""
    if not E['gente'].get(pid, {}).get('jogador') or _sabe_conj(E, pid, k): return []
    import caderno as C
    return C.aprende(E, pid, f'comb/roupa-{k}', f"{TC.CONJ[k]['nome']}: {TC.CONJ[k]['regra']}. O preço: {TC.CONJ[k]['defeito']}.")


def _agiu_ja(E, pid, k):
    ef = _agiu(E, pid, k)
    if ef: _estado().aplica(E, 'servico', ef, quem=[pid], texto=f"{E['gente'][pid]['nome']} percebe o que as peças fazem juntas")
    return [f"  {TC.CONJ[k]['nome']}: {TC.CONJ[k]['regra']}."] if ef else []


@G.em('luta.fecha_rodada', 62)
def _uma_mao(S):
    """De Uma Mão Só: a peça quase rachada toma um décimo da mais inteira, uma vez por luta"""
    V = _V()
    for f in S['L']:
        if f.get('conjunto') != 'mao' or f.get('vs_mao_usada') or f['estado'] != 'pe' or V is None: continue
        P = [(k, S['itens'][k]) for k in V._chaves(f) if k in S['itens'] and S['itens'][k].get('dur')]
        fraca = next((x for x in P if 0 < x[1]['dur'][0] <= max(1, x[1]['dur'][1] // 10)), None)
        if not fraca: continue
        forte = max((x for x in P if x[0] != fraca[0]), key=lambda x: x[1]['dur'][0], default=None)
        if not forte: continue
        q = min(max(1, forte[1]['dur'][1] // 10), forte[1]['dur'][0] - 1, fraca[1]['dur'][1] - fraca[1]['dur'][0])
        if q <= 0: continue
        forte[1]['dur'] = [forte[1]['dur'][0] - q, forte[1]['dur'][1]]; fraca[1]['dur'] = [fraca[1]['dur'][0] + q, fraca[1]['dur'][1]]
        f['vs_mao_usada'] = True; f['vs_conj_agiu'] = True
        _diz(S, f"    {fraca[1]['nome']} toma {q} de durabilidade de {forte[1]['nome']}")


@G.em('manha.mais', 62)
def _manha_corte(E, p, teste):
    pid = next((k for k, v in E['gente'].items() if v is p), None)
    if not pid: return 0
    C = cortes_de(E, pid)
    if teste == 'escondido': return -3 if 'prego' in C else 2 if 'feltro' in C else 0
    return -2 if teste in ('gazua', 'desarmar') and 'fole' in C else 0


@G.em('ficha.peca', 62)
def _corte_protege(it, w):
    """o corte de armadura protege uma categoria abaixo (na Comum, três quartos)"""
    c = CORTES.get((it or {}).get('corte'))
    if not c or c['tipo'] != 'armadura' or 'rd' not in w: return
    import tabelas as T
    n = w.get('cat', it.get('cat', 0))
    w['rd'] = w['rd'] * (T.RD[n - 1] / T.RD[n] if n > 0 else .75)


@G.em('obra.mostra', 62)
def _mostra(E, pid, o):
    if not G.vale(E): return []
    L = []; k = o.get('corte')
    if k in CORTES: L.append(f"  Corte: {CORTES[k]['nome']}. {CORTES[k]['faz']}." + (' Protege uma categoria abaixo.' if CORTES[k]['tipo'] == 'armadura' else f' Sem proteção: vai por cima, {TC.SEM_EFEITO}.') + f" O preço dela: {CORTES[k]['defeito']}.")
    if o.get('brasao'): L.append(f"  Brasão: {o['brasao']}.")
    pe = o.get('peca') or {}
    if o.get('materia') and pe.get('tipo') in ('armadura', 'arma', 'escudo', 'amuleto', 'foco'):
        import tabelas_materiais as TM, materiais as A
        ess = [TM.MATERIAL[b.split(':')[0]]['essencia'] for b in o['materia'] if b.split(':')[0] in TM.MATERIAL]
        ja = [x for it in _inteiras(E, o['quem']) for x in __import__('essencias').da_peca(A.vista(E, it))]
        import vestes as V
        for e in ess[:1]:
            if sum(1 for x in ja if x[0] == e) >= 2: L.append(f"  Seria a terceira de {e}: {_nome(e)}." if _sabe(E, pid, e) else f"  Seria a terceira peça {'de ' + e if V.conhecida(E, pid, e) else 'igual'} no corpo de quem a usar: o que três fazem juntas, você ainda não sabe.")      # sem a página, nem o nome da essência
    return L


def _sabe(E, pid, e):
    import caderno as C
    return C.sabe(E['gente'][pid], f'ess/{e}@coro')


def aviso(E, pid, iid):
    """a frase ao vestir a peça que fecha o coro (o sinal, sem número nem nome da regra), ou None. Vestir o conjunto também avisa"""
    if not G.vale(E): return None
    c = coro_fora(E, pid); L = []
    if c:
        import essencias as ES, materiais as A
        it = E['itens']['itens'].get(iid)
        if it and any(x[0] == c[0] for x in ES.da_peca(A.vista(E, it))) and not _sabe(E, pid, c[0]):
            L.append(f"Ao vestir: {AVISO[c[0]]}. As três respondem: ?")
        elif it and _sabe(E, pid, c[0]) and any(x[0] == c[0] for x in ES.da_peca(A.vista(E, it))): L.append(f"As três respondem: {_nome(c[0])}.")
    cj = conjunto(E, pid)
    if cj and iid in {it.get('id') for it in _pecas(E, pid)}:
        L.append(f"Estas têm alguma coisa: ?" if not _sabe_conj(E, pid, cj) else f"{TC.CONJ[cj]['nome']}: {TC.CONJ[cj]['regra']}.")
    return ' '.join(L) or None


def _sabe_conj(E, pid, k):
    import caderno as C
    return C.sabe(E['gente'][pid], f'comb/roupa-{k}')


def linhas_mesa(E, pid):
    """[pedaço curto] para a linha da MESA; nada, se não há o que dizer. Só o que se sabe"""
    if not G.vale(E) or pid not in E['gente']: return []
    L = []; c = coro_fora(E, pid)
    if c: L.append(f"coro de {c[0]}" if _sabe(E, _leitor(E, pid), c[0]) else 'três peças respondem: ?')
    cp = por_cima(E, pid)
    if cp: L.append(CORTES[cp['corte']]['nome'].lower())
    t = tracos(E, pid)
    if t:
        v, m = max(t, key=lambda x: abs(x[0])); L.append(f"aqui: {m} {v:+d}".replace('-', '−'))
    return L


def linhas_cortes(E, pid):
    """(vestes.c_veste) uma linha por corte vestido, uma para a peça de por cima, e o que dorme debaixo dela"""
    if not G.vale(E): return []
    L = []; cp = por_cima(E, pid); esc = coberta(E, pid); It = E['itens']['itens']
    for it in _estado().pecas(E, pid)['veste']:
        c = CORTES.get(it.get('corte'))
        if c and c['tipo'] == 'armadura' and (it.get('dur') or [1])[0] > 0: L.append(f"- {it['nome']} ({it['id']}), {c['nome']}: {c['faz']}. O preço dela: {c['defeito']}; e protege uma categoria abaixo.")
    if cp: c = CORTES[cp['corte']]; L.append(f"- por cima, {cp['nome']} ({cp['id']}), {c['nome']}: {c['faz']}. O preço dela: {c['defeito']}.")
    if esc: L.append('  dormem debaixo dela: ' + ', '.join(sorted(f"{It[i]['nome']} ({i})" for i in esc)) + ' (protegem, e a essência não fala: `vestes.py cobre nada` as acorda)')
    return L


def linhas_mestre(E):
    """SÓ O MESTRE: os coros que há no mundo"""
    if not G.vale(E): return []
    eu = _estado().eu(E)
    return [f"coro: {p['nome']} {c[0]} {c[1]}" for q, p in E['gente'].items() if q != eu and p.get('estado') == 'vivo' and (c := coro_fora(E, q))][:3]


# ====================================================================================================== OS COMANDOS
def _args(E, a):
    """(a pessoa, o resto) de `... quem=ID`"""
    q = next((x[5:] for x in a if x.startswith('quem=')), None)
    pid = q or _estado().eu(E)
    if pid not in E['gente']: sys.exit(f'não há ninguém com o id "{pid}"')
    return pid, [x for x in a if not x.startswith('quem=')]


def _passa(E, pid, ef, texto):
    if ef: _estado().aplica(E, 'servico', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=texto)


def c_coro(E, a):
    """`coro [ESSÊNCIA [NOME]]`: o que as três fazem; escolher entre dois coros; na Linha de Casa e no Sonho Trocado, a pessoa"""
    pid, a = _args(E, a); p = E['gente'][pid]; c = coro_fora(E, pid)
    if not c: return 'Nada em você responde em três.'
    d = _corpo(E, pid); todos = dict((x[0], x[1]) for x in d.get('coro') or ())
    V = _V()
    if a and a[0] in todos and a[0] != c[0] and V.conhecida(E, pid, a[0]):
        _passa(E, pid, [['pessoa', pid, 'marca.coro', 'poe', a[0]]], f"{p['nome']} escolhe o coro")
        return f"Agora é o coro de {a[0]} que responde." if _sabe(E, pid, a[0]) else 'Agora são as outras três que respondem.'
    e, n = c; info = COROS[e]
    if a and a[0] in COROS and (a[0] != e or not V.conhecida(E, pid, e)): sys.exit('não há em você três peças que respondam assim')
    alvo = a[1:] if a and a[0] == e else a
    if alvo and _sabe(E, pid, e) and e == 'elo': return _liga(E, pid, ' '.join(alvo))
    if alvo and _sabe(E, pid, e) and e == 'mente': return _sonha(E, pid, ' '.join(alvo), n)
    if not _sabe(E, pid, e): return f"As três respondem: ? ({AVISO[e]}). Só usando se sabe o quê."
    return f"{info['nome']} (nível {n}): {TC.dito(info['regra'], n)}.\n  Cala: {info['resposta']}." + (f"\n  Em dobro cobra: {TC.dito(info['dobro'], n)}." if _sabe_dobro(E, pid, e) else '\n  O que cobra: ?')


def _sabe_dobro(E, pid, e):
    import caderno as C
    return C.sabe(E['gente'][pid], f'comb/coro-{e}')


def _quem(E, pid, nome):
    import estado
    eu_l = estado.onde(E, pid); n = nome.strip().lower()
    L = [q for q, p in E['gente'].items() if q != pid and p.get('estado') == 'vivo' and estado.onde(E, q) == eu_l and (q == nome or p['nome'].lower() == n)]
    if len(L) != 1: sys.exit(f'não há aqui ninguém chamado "{nome}"')
    return L[0]


def _liga(E, pid, nome):
    q = _quem(E, pid, nome); p = E['gente'][pid]; L = (p.get('marca') or {}).get('linha_de_casa') or {}; dia = E['relogio']['dia']
    if L.get('com') == q: return f"A linha com {E['gente'][q]['nome']} já está dada."
    if L.get('com') and dia - L.get('dia', 0) < 28: sys.exit(f"a linha só se troca depois de 28 dias (faltam {28 - (dia - L.get('dia', 0))})")
    import gente
    if gente.degrau(E, q, pid) not in ('amigo', 'amigo do peito') and pid not in (E['gente'][q].get('lacos') or {}): sys.exit(f"{E['gente'][q]['nome']} não quer a linha: ela é de comum acordo, com quem já é amigo ou de casa")
    _passa(E, pid, [['pessoa', pid, 'marca.linha_de_casa', 'poe', dict(com=q, dia=dia)]] + gente.lembra(E, q, pid, 'deu a mim a linha de casa', 1), f"{p['nome']} liga a linha de casa")
    return f"Você sabe agora onde {E['gente'][q]['nome']} está e se está ferido."


def _sonha(E, pid, nome, n):
    import estado, tabelas_mundo as M, gente
    p = E['gente'][pid]; dia = E['relogio']['dia']
    if E['relogio']['bloco'] not in M.ESCUROS: sys.exit('sonha-se de noite, sob o mesmo teto')
    q = _quem(E, pid, nome); x = E['gente'][q]
    s = (p.get('marca') or {}).get('vs_sonho') or [0, 0]; sem = (dia - 1) // 7
    s = s if s[0] == sem else [sem, 0]
    if s[1] >= n: sys.exit(f'nesta semana você já sonhou o que podia ({n})')
    al = _mod('alma'); d = al.de(E, q) if al else {}
    t = d.get('quer_t') or d.get('teme_t')
    ef = [['pessoa', pid, 'marca.vs_sonho', 'poe', [sem, s[1] + 1]]] + gente.lembra(E, q, pid, 'sonhou uma coisa sua que não era dela', 0)
    _passa(E, pid, ef, f"{p['nome']} dorme sob o mesmo teto que {x['nome']}")
    if not t: return f"Você dorme, e não vem nada de {x['nome']}."
    return f"Você sonha o que {x['nome']} " + ('quer' if d.get('quer_t') else 'teme') + f": {t}."


def c_escuta(E, a):
    """um bloco com as três: diz QUANDO o coro age"""
    pid, a = _args(E, a); c = coro_fora(E, pid)
    if not c: sys.exit('não há três peças respondendo juntas em você')
    e, n = c; import caderno as C
    if C.sabe(E['gente'][pid], f'ess/{e}@coro'): return f"{COROS[e]['nome']}: {TC.dito(COROS[e]['regra'], n)}."
    import ato
    ato.passa(E, pid, 1, 'servico', esforco='leve', texto=f"{E['gente'][pid]['nome']} fica um bloco com as três, à escuta", mais=lambda i: C.aprende(E, pid, f'ess/{e}@coro', f"{COROS[e]['nome']}: {TC.dito(COROS[e]['regra'], n)}. Cala: {COROS[e]['resposta']}.") if i == 0 else [])
    return f"{COROS[e]['nome']}: {TC.dito(COROS[e]['regra'], n)}.\n  Cala: {COROS[e]['resposta']}."


def c_corta(E, a):
    """`corta OBRA CORTE`: o corte da peça, antes do primeiro bloco"""
    pid, a = _args(E, a)
    import oficio
    obras = oficio.obras_de(E, pid)
    sei = [k for k in CORTES if _conhece_corte(E, pid, k)]; diz = f"Os que você sabe: {' '.join(sei)}. Os outros se aprendem com quem os corta, onde houver ferreiro ou coureiro: `vestes.py aprende`. Cortar pede {_mao_dita(E, pid)}"
    if len(a) < 2: sys.exit('use: vestes.py corta OBRA CORTE' + (f" (obras abertas: {' '.join(obras)})" if obras else ' (não há obra sua aberta)') + f'. {diz}. Nada mudou.')
    if a[-1] not in sei + ['nada']: sys.exit(f'você não sabe cortar "{a[-1]}". {diz}. Nada mudou.')
    oid, k = a[0], a[-1]; o = obras.get(oid)
    if not o: sys.exit(f'não há obra sua "{oid}"' + (f" (as abertas: {' '.join(obras)})" if obras else ''))
    if k == 'nada':
        if not o.get('corte'): return 'Essa obra não tem corte.'
        if o.get('blocos', 0): sys.exit('o corte se escolhe antes do primeiro bloco, e não se muda. Nada mudou.')
        _passa(E, pid, [['obra', oid, 'corte', 'poe', None]], f"{E['gente'][pid]['nome']} desiste do corte"); return 'A obra volta a ser a peça de sempre, sem corte.'
    c = CORTES[k]; pe = o.get('peca') or {}
    if o.get('tipo') != 'forjar' or pe.get('tipo') != 'armadura': sys.exit('corta-se uma peça de armadura que se está fazendo')
    if o.get('blocos', 0): sys.exit('o corte se escolhe antes do primeiro bloco, e não se muda')
    if oficio.mao(E['gente'][pid], o.get('oficio', 'forja')) < TC.MAO_CORTE: sys.exit(f"o corte pede {_mao_dita(E, pid)}. Nada mudou.")
    if c['tipo'] == 'armadura' and set(pe.get('cobre') or ()) != {c['parte']}: sys.exit(f"{c['nome']} se corta numa peça que cobre só {c['parte']}")
    if c['tipo'] == 'por_cima' and pe.get('material') != 'couro': sys.exit(f"{c['nome']} se faz de couro")
    if c['tipo'] == 'por_cima':      # o que a obra já leva e ali não agiria: não se perde calado
        leva = [d for x, d in ((o.get('nucleo'), 'um núcleo'), (o.get('molde') or o.get('talho'), 'um efeito já escolhido'), (o.get('un'), 'uma única da classe'), (pe.get('alma'), 'uma segunda matéria'), (o.get('reforca'), 'uma peça para reforçar')) if x]
        if leva: sys.exit(f"{c['nome']} vai por cima e {TC.SEM_EFEITO}: esta obra leva {' e '.join(leva)}, que se perderia. Nada mudou.")
    _passa(E, pid, [['obra', oid, 'corte', 'poe', k]], f"{E['gente'][pid]['nome']} escolhe o corte")
    return f"{c['nome']}: {c['faz']}. O preço dela: {c['defeito']}." + (' Protege uma categoria abaixo da que sair.' if c['tipo'] == 'armadura' else f' Vai por cima: não protege, {TC.SEM_EFEITO}.') + f' Até o primeiro bloco, `vestes.py corta {oid} nada` desfaz.'


def _mao_dita(E, pid):
    import oficio
    return f"mão {TC.MAO_CORTE} no ofício da peça (a sua: couro {oficio.mao(E['gente'][pid], 'couro')}, forja {oficio.mao(E['gente'][pid], 'forja')})"


def _conhece_corte(E, pid, k):
    """os que se veem na rua copiam-se logo; os outros pedem a página (c_aprende), a peça na mão ou o dono dela por perto"""
    if CORTES[k]['copia']: return True
    import caderno as C, estado
    if C.sabe(E['gente'][pid], f'hab/corte-{k}'): return True
    l = estado.onde(E, pid)
    return any(it.get('corte') == k and (it.get('dono') == pid or it.get('dono') in E['gente'] and estado.onde(E, it['dono']) == l) for it in E['itens']['itens'].values())


def c_cobre(E, a):
    """`cobre IID|nada`: o que vai por cima"""
    pid, a = _args(E, a); p = E['gente'][pid]
    meus = [k for k, it in E['itens']['itens'].items() if it.get('dono') == pid and (CORTES.get(it.get('corte')) or {}).get('tipo') == 'por_cima']
    if not a: sys.exit('use: vestes.py cobre IID|nada' + (f" (as suas: {' '.join(meus)})" if meus else ' (você não tem peça de por cima)'))
    if a[0] == 'nada':
        if not (p.get('marca') or {}).get('por_cima'): return 'Você não leva nada por cima.'
        _passa(E, pid, [['pessoa', pid, 'marca.por_cima', 'poe', None]], f"{p['nome']} tira o que levava por cima"); return 'Você tira a peça de cima: o que ela cobria acorda.'
    it = E['itens']['itens'].get(a[0])
    if a[0] not in meus: sys.exit(f'"{a[0]}" não é uma peça de por cima sua' + (f" (as suas: {' '.join(meus)})" if meus else ''))
    _passa(E, pid, [['pessoa', pid, 'marca.por_cima', 'poe', a[0]]], f"{p['nome']} veste por cima: {it['nome']}")
    c = CORTES[it['corte']]; return f"{c['nome']}: {c['faz']}. O preço: {c['defeito']}."


def c_aprende(E, a):
    """`aprende [CORTE] [de=PID] [servico] [sim]`: os cortes que não se copiam da rua. Sem corte, quem ali ensina, ou onde está quem ensina; com ele, o preço e o tempo; com `sim`, a lição (retoma de onde parou)"""
    import ato, estado, gente, tabelas_mundo as M, caderno as C
    pid, a = _args(E, a); de = next((x[3:] for x in a if x.startswith('de=')), None); a = [x for x in a if '=' not in x]; sim = 'sim' in a; serve = 'servico' in a or 'serviço' in a; dito = ' '.join(x for x in a if x not in ('sim', 'servico', 'serviço')).lower()
    p = estado.presente(E, pid, 'aprender um corte'); onde = estado.onde(E, pid); O = E['gente']; ali = lambda q: q != pid and O[q].get('estado') == 'vivo' and estado.onde(E, q) == onde
    falta = [k for k in CORTES if not CORTES[k]['copia'] and not _conhece_corte(E, pid, k)]
    if not dito:
        L = []
        for k in falta:
            for q in _ensinam(E, k):
                if ali(q): L.append(f"- {O[q]['nome']} corta {CORTES[k]['nome']}: {CORTES[k]['faz']}. O preço e o tempo: `vestes.py aprende {k}`")
        diz = next((q for q, x in sorted(O.items()) if x.get('papel') in MESTRES and ali(q) and gente.opiniao(E, q, pid)[0] > -3), None)
        if diz:      # gente do ofício sabe quem corta o quê
            for k in falta:
                q = next((q for q in _ensinam(E, k) if not ali(q)), None)
                if q and not any(ali(x) for x in _ensinam(E, k)): L.append(f"- {O[diz]['nome']} conta: {CORTES[k]['nome']} é com {O[q]['nome']}, {estado.em(E, O[q]['lugar'])}.")
        if L: return 'Os cortes que não se copiam de ver na rua:\n' + '\n'.join(L)
        return 'Você já sabe todos os cortes.' if not falta else 'Aqui ninguém corta roupa de luta: pergunte onde houver ferreiro ou coureiro.'
    k = next((k for k in CORTES if dito in (k, CORTES[k]['nome'].lower())), None)
    if k and _conhece_corte(E, pid, k): sys.exit(f"{CORTES[k]['nome']} você já sabe cortar: `vestes.py corta OBRA {k}`. Nada mudou.")
    q = next((q for q in (_ensinam(E, k) if k else ()) if ali(q) and (de is None or q == de)), None)
    if not q: sys.exit(f'ninguém aqui ensina a cortar "{dito}": `vestes.py aprende` diz quem ensina. Nada mudou.')
    m = O[q]; op = gente.opiniao(E, q, pid)[0]; preco = M.SALARIO[m.get('grau_oficio', 'diarista')]; au = ((p.get('marca') or {}).get('vs_aula') or {}).get(k) or dict(licao=0, serv=0); nome = CORTES[k]['nome']
    if op <= -3: sys.exit(f"{m['nome']} quer mal a {p['nome']} e não ensina, nem por prata. Nada mudou.")
    livre = op >= 1; paga_li = [False if livre or i < au['serv'] else True for i in range(TC.AULA)]; pagas = 0 if serve else sum(paga_li[au['licao']:]); servicos = 0 if livre or not serve else max(0, TC.AULA_SERVICO - au['serv']); licoes = TC.AULA - au['licao']
    conta = f"{m['nome']} ensina a cortar {nome}: {CORTES[k]['faz']}. O defeito: {CORTES[k]['defeito']}. Cortar pede {_mao_dita(E, pid)}. "
    custo = 'de graça, pela estima' if livre else f"{servicos} blocos de serviço na oficina e {licoes} de lição, sem prata" if serve else f"{preco} de prata por bloco de lição ({pagas * preco} no que falta); ou, sem prata, {TC.AULA_SERVICO} blocos de serviço antes: `vestes.py aprende {k} servico`"
    if not sim: return conta + f"Pede {licoes + servicos} bloco{'s' if licoes + servicos > 1 else ''} de trabalho pesado ao lado de {m['nome']}, e {custo}. Para ir: `vestes.py aprende {k}{' servico' if serve else ''} sim`."
    if pagas:
        cabe = M.JORNADA - ato.jornada(E, q)
        if cabe < 1: sys.exit(f"{m['nome']} já deu a jornada de hoje ({M.JORNADA} blocos pagos): amanhã ensina. Nada mudou.")
        if p.get('moedas', 0) < preco: sys.exit(f"a lição custa {preco} de prata por bloco, e {p['nome']} tem {p.get('moedas', 0)}; sem prata, `vestes.py aprende {k} servico`. Nada mudou.")
        licoes = min(licoes, cabe + sum(1 for x in paga_li[au['licao']:] if not x), p['moedas'] // preco + sum(1 for x in paga_li[au['licao']:] if not x))
    era = dict(au)

    def mais(i):
        T_ = dict((E['gente'][pid].get('marca') or {}).get('vs_aula') or {}); a_ = T_[k] = dict(T_.get(k) or era)      # uma conta por corte: começar outro não apaga este
        if i < servicos: a_['serv'] += 1; return [['pessoa', pid, 'marca.vs_aula', 'poe', T_]]
        ef = []
        if not livre and a_['licao'] >= a_['serv']: ef = [['pessoa', pid, 'moedas', 'soma', -preco], ['pessoa', q, 'moedas', 'soma', preco], ['pessoa', q, 'marca.jornada_dia', 'poe', E['relogio']['dia']], ['pessoa', q, 'marca.jornada', 'poe', ato.jornada(E, q) + 1]]
        a_['licao'] += 1; fim = a_['licao'] >= TC.AULA
        if fim: T_.pop(k)
        return ef + [['pessoa', pid, 'marca.vs_aula', 'poe', T_ or None]] + (C.aprende(E, pid, f'hab/corte-{k}', f"{nome}, com {m['nome']}: {CORTES[k]['faz']}. O preço dela: {CORTES[k]['defeito']}. Corta-se com `vestes.py corta OBRA {k}`.") if fim else [])
    estado.em_cena(E, q); prata = p.get('moedas', 0)
    n, pq = ato.passa(E, pid, servicos + licoes, 'servico', esforco='pesado', mais=mais, com=(q,), texto=f"{p['nome']} aprende com {m['nome']} a cortar {nome}")
    p = E['gente'][pid]
    if _conhece_corte(E, pid, k): return f"{p['nome']} aprendeu a cortar {nome} com {m['nome']} (pagou {prata - p.get('moedas', 0)} de prata). Numa obra de armadura aberta: `vestes.py corta OBRA {k}`."
    return f"{p['nome']} e {m['nome']} ficam {n} bloco{'s' if n != 1 else ''} em {nome}, e falta para acabar" + (f' (pagou {prata - p["moedas"]} de prata)' if prata != p['moedas'] else '') + (f': {pq}' if pq else '') + f". O que se fez fica: `vestes.py aprende {k}{' servico' if serve else ''} sim` retoma."


def c_brasao(E, a):
    """`brasao IID CASA|REINO [sim]`: gravar numa peça já feita o brasão de uma casa nobre de pé ou de um reino (um bloco)"""
    pid, a = _args(E, a); sim = 'sim' in a; a = [x for x in a if x != 'sim']
    if len(a) < 2: sys.exit('use: vestes.py brasao IID CASA (o nome de uma casa ou de um reino)')
    it = E['itens']['itens'].get(a[0]); ha = _donos_de_brasao(E); dono = ha.get(' '.join(a[1:]).lower())
    if not dono: sys.exit(f"não há casa nem reino com o nome \"{' '.join(a[1:])}\". Há: {', '.join(dict.fromkeys(x[2] for x in ha.values()))}. Nada mudou.")
    casa = dono[2]
    if not it or it.get('dono') != pid: sys.exit(f'"{a[0]}" não é uma peça sua')
    if it.get('tipo') not in ('armadura', 'escudo', 'amuleto'): sys.exit('brasão se grava em armadura, escudo ou amuleto')
    if _brasao(E, it): sys.exit(f"{it['nome']} já traz um brasão")
    import ato, estado
    if not sim: return f"Gravar o brasão {estado.de_nome(casa)} em {it['nome']} custa 1 bloco e não se desfaz. Três peças com ele fazem farda só em quem é da casa, ou serve o reino de arma: {E['gente'][pid]['nome']} {'pode vesti-la' if _direito(E, pid, casa) else 'não é, e para ele não vale'}. Para gravar: `vestes.py brasao {' '.join(a)} sim`. Nada mudou."
    k = f"peca/{a[0]}"
    ato.passa(E, pid, 1, 'servico', esforco='leve', texto=f"{E['gente'][pid]['nome']} grava o brasão {estado.de_nome(casa)} em {it['nome']}", mais=lambda i: [['mundo', 'oculto', f'{k}.brasao', 'poe', casa]] if i == 0 else [])
    return f"O brasão {estado.de_nome(casa)} está em {it['nome']}. Três peças com ele fazem farda só em quem é da casa, ou serve o reino de arma."
