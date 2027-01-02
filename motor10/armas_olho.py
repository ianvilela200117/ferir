"""armas_olho.py: a etapa da variedade, área 5 (armas), o OLHO: o que o inimigo faz ao reconhecer a arma, a arma com nome e a assinatura na ferida (projeto/etapa_variedade/areas/05_armas.md, §5 e §7.2).

Este módulo NÃO se pendura no quadro: armas_var o importa e chama as funções `p_PONTO` nos pontos dele (`p_virada` na virada, `le` no comando `le CORPO`). Os números estão em
tabelas_armas_olho.py. `reconhece` é pergunta (não escreve nem rola); só `p_decide`, `p_acao`, `p_turno`, `p_golpeou`, `p_cenario` e `p_depois` escrevem."""
import sys

import tabelas_armas_olho as O


def _L(): import luta; return luta
def _mod(n):
    try: return __import__(n)
    except ModuleNotFoundError as e:
        if e.name != n: raise
        return None
def _V(): return _mod('armas_var')
def _T(): return _mod('tabelas')
def _av(f): return f.setdefault('av', {})            # só onde se escreve


def _jeito(S, f):
    V = _V(); return V.jeito(S, f) if V and hasattr(V, 'jeito') else None


def _familia(S, f):
    V = _V(); return V.familia(S, _L().arma_de(S, f)) if V and hasattr(V, 'familia') else None


def _viram(S, j):
    """os nomes de quem já mostrou este jeito nesta luta (S['av_viu'], escrito por armas_var.viu)"""
    out = set()
    for k, v in (S.get('av_viu') or {}).items():
        if k == j or k.endswith('/' + j) or k.endswith('-' + j) or k.endswith(':' + j): out.update(v)
    return out


def _calada(S, f): return _L().arma_de(S, f).get('item') in ((f.get('av') or {}).get('calada') or ())


# ==================== reconhecer (5.1) ====================
def reconhece(S, f, a):
    """o quanto f sabe da arma de a: 0 nada, 1 a família, 2 o tipo e o sinal, 3 o jeito inteiro. Pergunta: não escreve, não rola"""
    if f is a or a.get('bicho') or f.get('lado') == a.get('lado'): return 0
    j = _jeito(S, a)
    if not j: return 0
    import reacoes
    L = _L()
    if reacoes.esta(S, f, 'cego') or reacoes.esta(S, f, 'confuso'): return 0
    if 'escuro' in (S.get('tempo') or ()) and not L._luz(S, f, L.arma_de(S, f)): return 0
    if f.get('bicho'):
        inst = f.get('maestria'); n = ((f.get('av') or {}).get('golpes_de') or {}).get(a['nome'], 0)
        return 1 if isinstance(inst, int) and inst >= O.BICHO_INSTINTO and n >= O.BICHO_FERIDAS else 0
    w = L.arma_de(S, f); mao = w.get('mao'); mao = f.get('maestria') if mao is None else mao; mao = mao if isinstance(mao, int) else 0
    fam = _familia(S, a)
    g = 3 if mao >= O.MAO[2] or mao >= O.MAO[1] and fam and _familia(S, f) == fam else 2 if mao >= O.MAO[1] else 1 if mao >= O.MAO[0] else 0
    if f.get('licao') and f['licao'] == fam: g = 3                       # o desafeto que traz a lição dela
    su = (a.get('ofi') or {}).get('so_uma')      # (variedade) a peça que nasceu só uma: ninguém a lê além da família
    if su and (S['itens'].get((L.arma_de(S, a) or {}).get('item')) or {}).get('id') in su: return min(g, 1)
    if g >= 3: return 3
    if a['nome'] in _viram(S, j): g = max(g, 1)                         # visto é DESTE jeito: a arma sacada depois ninguém viu
    return max(g, ((f.get('av') or {}).get('conhece') or {}).get(a['nome'] + '|' + j, 0))


# ==================== o que ele faz (5.2) ====================
def _alcanca(S, f, e):
    L = _L(); w = L.arma_de(S, f)
    if f.get('recarga') and w.get('distancia'): return False
    return f['fol'] >= w['folego'] and any(x[0] is e for x in L.alvos(S, f, w))


def _recua(S, f):
    L = _L(); tras = -L.frente(f)
    return not f.get('preso') and not L._nao_anda(S, f) and bool(L._livre(S, f, f['x'] + tras, False))


def _quer_golpe(S, f, e, chave):
    """o golpe é do motor (ele cobra o fôlego): guarda-se o porquê, para a frase"""
    _av(f)['porque'] = [f['turnos_n'], chave, e['nome']]; return ('golpe', e)


def resposta(S, f, a, k):
    """a resposta de f à arma de a, de chave k (o jeito ou o tipo), quando ela gasta a ação: a tupla da ação ou None. Não escreve (quem escreve é quem a leva).
    A espada, a maça, o machado, a lança, o montante e a besta se respondem no próprio golpe, com fôlego e não com a ação (`nega`)"""
    L = _L(); d = L.dist(f, a); av = f.get('av') or {}; aa = a.get('av') or {}; D = a['nome']
    faz = lambda verbo, alvo=None: ('av_olho', verbo, D, k) + ((alvo,) if alvo else ())
    w = L.arma_de(S, f)
    if k == 'punho':
        if not av.get('laco') and not f.get('sem_arma') and not w.get('nome') == 'as mãos' and w.get('item') in S['itens'] and d <= 2: return faz('lacar')
    elif k == 'adaga':
        dentro = aa.get('dentro')
        if dentro and dentro[0] == f['nome']: return faz('livrar')
    elif k == 'martelo' or k == 'martelo-de-dois-oficios':
        m = (aa.get('modo') or {}).get('martelo')
        if m and not str(m).startswith('nada') and _alcanca(S, f, a): return ('golpe', a)
    elif k == 'alabarda':
        if a['reac'] > 0 and aa.get('firme') and d > 2 and any(o is not f and o['pv'] > f['pv'] and not L.arma_de(S, o)['distancia'] for o in L.de_pe(S, f['lado'])): return faz('espera')
    elif k == 'malho':
        if aa.get('malho'):
            if d <= 1 and (a.get('preso') or a.get('chao')) and _recua(S, f): return faz('recua')      # quem ergueu não o segue: o malho racha o chão
            if _alcanca(S, f, a): return ('golpe', a)
    elif k == 'arco':
        c = aa.get('corda')
        if c and c[0] == f['nome']:
            alvo = a if _alcanca(S, f, a) else next((x[0] for x in L.alvos(S, f, w) if _alcanca(S, f, x[0])), None)
            return ('golpe', alvo) if alvo else faz('espera')
    elif k == 'quebra-lâmina':
        r = f.get('arma2')
        if r and not av.get('laco') and not f.get('sem_arma') and w is f['arma'] and w.get('golpe') != 'impacto' and (r.get('golpe') == 'impacto' or r.get('maos') == 2): return faz('sacar')
    return None


def _ferro(S, f, a, k, g):
    """o que ficou cravado nele pela arma de a: tira-se, com grau 1"""
    av = f.get('av') or {}; D = a['nome']
    if k == 'azagaia' and av.get('escudo_fora') == 'azagaia': return ('av_olho', 'livrar', D, k)
    p = av.get('preso_ferro')
    if p and p[0] == D and p[2] != 'gola': return ('av_olho', 'livrar', D, k if k in O.CONTRA else 'adaga')
    return None


def _ferido(S, f, a):
    """a essência que ele sente (grau 2): o ferido sai e deixa o inteiro na frente"""
    w = _L().arma_de(S, a); x = w.get('ess_fala'); L = _L()
    if not x or _calada(S, a) or x[0] not in O.FERIDO_ESS or f['pv'] >= O.FERIDO_PV * f['pvmax'] or L.dist(f, a) > 1 or not _recua(S, f): return None
    if not any(o is not f and L.dist(o, a) <= 1 and o['pv'] > f['pv'] for o in L.de_pe(S, f['lado'])): return None
    return ('av_olho', 'recua', a['nome'], 'ferido')


def _avisa(S, f, a):
    """grau 3: os dele, colados, sobem um grau até o fim da luta"""
    L = _L(); av = _av(f); ja = av.setdefault('avisou', [])
    if a['nome'] in ja: return
    ja.append(a['nome'])
    for o in L.de_pe(S, f['lado']):
        if o is not f and not o.get('bicho') and L.dist(o, f) <= 1 and (g := reconhece(S, o, a)) < 3: _av(o).setdefault('conhece', {})[a['nome'] + '|' + _jeito(S, a)] = g + 1


def p_decide(S, f, pagou):
    """a ação do robô que o que ele sabe da arma manda, ou None (o motor decide como sempre). Nesta ordem: a arma de fama que se olha; a lei já chamada; a RESPOSTA (grau 2); o jeito e
    a essência dele (p_robo)"""
    L = _L(); V = _V()
    if f.get('controla') or not S.get('var') or not V: return None
    if f.get('chao') or f['fol'] <= 0 or f.get('acuado'): return None
    E_ = _mod('armas_ess'); av = f.get('av') or {}
    if not f.get('bicho'):
        o = (S.get('av_olha') or {}).get(f['nome'])
        if o and o[0] == 'a mão' and not av.get('olhou'): return ('av_olho', 'olha', o[1], 'a mão')
    if E_ and (av.get('ess') or {}).get('agora') and hasattr(E_, 'p_robo') and (r := E_.p_robo(S, f)): return r
    if not f.get('bicho'):
        if _jeito(S, f) == 'besta' and not f.get('recarga'):                # a besta carregada não foge de quem colou: atira
            w = L.arma_de(S, f); c = [x[0] for x in L.alvos(S, f, w) if L.dist(f, x[0]) <= 1]
            if c and f['fol'] >= w['folego']: return ('golpe', min(c, key=lambda e: e['pv']))
        elif f['recarga'] > 0 and V.tem_besta(S, f) and any(L.dist(f, e) <= 1 for e in L.inimigos(S, f)): return ('av', 'recarregar')      # nem dá as costas para recarregar: o próximo virote sai com o homem encostado
        for a in sorted(L.inimigos(S, f), key=lambda e: L.dist(f, e)):
            k = _jeito(S, a)
            if not k: continue
            g = reconhece(S, f, a)
            if g >= 3: _avisa(S, f, a)
            if g >= 1 and (r := _ferro(S, f, a, k, g)): return r
            if g < 2: continue
            if g < 3 and S['r'] - (av.get('resp_r') or {}).get(a['nome'], -9) < O.CADENCIA: continue
            if S['r'] == (av.get('resp_r') or {}).get(a['nome']): continue
            r = resposta(S, f, a, k) or _ferido(S, f, a)
            if not r: continue
            if r[0] == 'golpe':                                             # o golpe é do motor: a conta da resposta e a frase saem aqui
                chave = 'arco' if k == 'arco' else 'malho-bate' if k == 'malho' else 'martelo'
                _av(f).setdefault('resp_r', {})[a['nome']] = S['r']; L.diz(S, f"  {f['nome']} {O.CONTRA[chave][3][0].format(a=a['nome'])}")
                return _quer_golpe(S, f, r[1], chave)
            return r
    for M in (V, E_):
        if M and hasattr(M, 'p_robo') and (r := M.p_robo(S, f)): return r
    return None


def p_alvo(S, f, limpos):
    """o alvo que o olhar e o que ele sabe deixam: o respeito não toca no dono com outro à mão; quem conhece o martelo vai em quem malha"""
    if f.get('controla') or f.get('bicho') or len(limpos) < 2: return None
    o = (S.get('av_olha') or {}).get(f['nome'])
    if o and o[0] == 'respeito':
        r = [x for x in limpos if x[0]['nome'] != o[1]]
        if r and len(r) < len(limpos): return min(r, key=lambda x: x[0]['pv'] / x[0]['pvmax'])
    for x in limpos:
        a = x[0]; k = _jeito(S, a)
        if not k: continue
        g = reconhece(S, f, a)
        if k == 'martelo' and g >= 2 and str(((a.get('av') or {}).get('modo') or {}).get('martelo') or 'nada') != 'nada': return x
    return None


def p_acao(S, f, ac):
    """faz a ação ('av_olho', verbo, DONO, chave[, alvo]): a frase sai antes"""
    if ac[0] != 'av_olho': return False
    L = _L(); V = _V(); verbo, D, k = ac[1], ac[2], ac[3]
    if verbo == 'olha':
        _av(f)['olhou'] = True; f['resguardo'] = True; L.diz(S, f"  {O.FRASE_OLHAR[k].format(o=f['nome'], d=D)}: perde a ação olhando"); return True
    _av(f).setdefault('resp_r', {})[D] = S['r']
    if k in O.CONTRA: L.diz(S, f"  {f['nome']} {O.CONTRA[k][3][0].format(a=D)}")
    if verbo == 'recua':
        S['anda'] = f['nome']; n = L._anda(S, f, -L.frente(f), recuo=True); S.pop('anda', None)
        if n: f['fol'] -= 1
        else: f['resguardo'] = True
    elif verbo == 'espera': f['resguardo'] = True
    elif not (V and hasattr(V, 'p_acao') and V.p_acao(S, f, ('av', verbo))): f['resguardo'] = True
    return True


def p_ato(S, f, ac):
    """(singular, plural) do que o inimigo vai fazer, para a tela; com {a}, o dono da arma"""
    if ac[0] == 'av_olho':
        if ac[1] == 'olha': return ('vai parar, olhando a arma de {a}', 'vão parar, olhando a arma de {a}')
        return O.CONTRA[ac[3]][3] if ac[3] in O.CONTRA else None
    p = (f.get('av') or {}).get('porque')
    if ac[0] == 'golpe' and p and p[0] == f.get('turnos_n') and ac[1].get('nome') == p[2]: return O.CONTRA[p[1]][3]
    return None


def contem(S, f):
    """o primeiro inimigo cujo jeito f conhece e que se contém no golpe: (ele, o jeito), ou None. Pergunta: não escreve"""
    V = _V()
    return next(((e, k) for e in _L().inimigos(S, f) if (k := V.jeito(S, e)) in O.NO_GOLPE and reconhece(S, f, e) >= 2), None)


def nega(S, f, a, k, frase=None):
    """quem conhece o jeito k de a (grau 2) e tem fôlego de sobra paga 1 e, até o fim da rodada, aquele jeito não vale contra ele. True se não vale. Escreve (cobra e diz) uma vez por rodada"""
    if f.get('controla') and ((f.get('av') or {}).get('modo') or {}).get('conter') != 'conter' or f.get('bicho') or f['estado'] != 'pe' or reconhece(S, f, a) < 2: return False
    q = ((f.get('av') or {}).get('nega') or {}).get(a['nome'] + '|' + k)
    if q == S['r']: return True
    if f['fol'] < O.NEGA_FOLEGO or q is not None and S['r'] - q < O.CADENCIA and reconhece(S, f, a) < 3: return False
    f['fol'] -= 1; _av(f).setdefault('nega', {})[a['nome'] + '|' + k] = S['r']
    _L().diz(S, f"    {f['nome']} {(frase or O.CONTRA.get(k + '-golpe', O.CONTRA[k])[3][0]).format(a=a['nome'])} (1 de fôlego)"); return True


def p_dado(j, S, a, e, w, df, bon):
    """o golpe em que o jeito de um dos dois ia valer: o outro, se o conhece, paga e o nega (S['gv']['nega'] diz qual)"""
    if a.get('lado') == e.get('lado') or w.get('area') or j['falha'] or w.get('fera_nua'): return j
    V = _V(); L = _L(); k = V.jeito(S, a, w); gv = S['gv']; tira = 0
    if k == 'maça' and a['fol'] <= 0 and V.teima(S, a): tira = V.perdoa(a)
    elif k == 'lança' and L.entre(S, a, e) and S['lugar'].get('alto') != a['lado'] and V._ombro(S, a, e): tira = -_T().ENTRE if j['total'] + _T().ENTRE < df <= j['total'] and not j['crit'] else 0      # paga só quando o homem da frente ainda o cobre: no golpe que passaria de qualquer jeito, guarda o fôlego
    elif k == 'espada' and V.modo(a, 'espada', 'corte') != 'corte' and (j['total'] >= df or j['crit']): tira = None
    elif k == 'malho' and V._cai_malho(S, a, w): tira = L.guarda_de(S, e)[0] or None
    elif k == 'besta' and L.dist(a, e) <= 1 and (j['total'] >= df or j['crit']): tira = None
    if tira is None or tira > 0:
        if nega(S, e, a, k):
            gv['nega'] = k
            if k == 'malho': gv['sem_guarda'] = False      # a guarda volta a contar
            return j if tira is None else dict(j, total=j['total'] - tira)
        return j
    if V.jeito(S, e) == 'montante' and (d := V.devolve_flanco(S, e, a)) and nega(S, a, e, 'montante'): gv['nega'] = 'montante'; return dict(j, total=j['total'] + d)
    return j


def p_golpeou(S, a, e, w, dano, parte):
    """conta o que se viu (o bicho aprende apanhando) e anota a essência que feriu por último (a ferida)"""
    if a.get('lado') == e.get('lado') or a.get('bicho'): return
    if dano > 0 and (S.get('gv') or {}).get('nega') == 'montante' and _av(e).pop('girou', None) and e['estado'] == 'pe': _L().diz(S, f"    o giro de {e['nome']} para: está cercado como qualquer um, até golpear de novo")
    if e.get('bicho'):
        if dano > 0 and _jeito(S, a): c = _av(e).setdefault('golpes_de', {}); c[a['nome']] = c.get(a['nome'], 0) + 1
        return
    x = w.get('ess_fala')
    if not x or w.get('item') not in S['itens'] or w.get('item') in ((a.get('av') or {}).get('calada') or ()):
        if (e.get('av') or {}).get('ferida') and dano > 0: e['av'].pop('ferida')      # o último que feriu não assina: a ferida é a dele
        return
    it = S['itens'][w['item']]
    _av(e)['ferida'] = [x[0], x[1], it.get('id'), it.get('familia'), a['nome']]


# ==================== a arma com nome (5.3) ====================
def _fama(E, a, it):
    """esta arma tem nome? e os feitos dela"""
    import nome_lamina as N
    fs = N._rec(E, it.get('id')).get('feitos') or []
    return (len(fs) >= O.FEITOS_FAMA or bool(a.get('titulo')) or it.get('cat', 0) >= O.UNICA), fs


def _sabe(E, S, a, f, fs):
    """a notícia chegou a quem olha?"""
    import estado, nome_lamina as N
    pid, dono = f.get('id'), a.get('id')
    if pid not in E['gente']:
        return estado.sorte_fixa(E, f"armas_var|olha|{dono or a['nome']}|{f['nome']}").random() < O.BANDO_SABE
    lid = E['gente'][pid].get('lugar')
    if fs: return any(x.get('onde') in E['lugares'] and N.chegou(E, x['onde'], x.get('dia', 0), lid) for x in fs)
    return dono in E['gente'] and E['gente'][dono].get('lugar') == lid


def _olhar(E, S, a, it, f):
    """que olhar esta pessoa tem para aquela arma (um só), ou None"""
    pid = f.get('id'); p = E['gente'].get(pid) or {}; aid = a.get('id')
    dele = [o.get('id') for o in S['L'] if o['lado'] == a['lado'] and o.get('id')]
    if p:
        meu = [x for x in E['itens']['itens'].values() if x.get('dono') == pid and x.get('uso') and x.get('feito_por') in dele]
        amigo = False
        if aid in E['gente']:
            import fala; amigo = fala.opiniao(E, pid, aid) >= O.OPINIAO
        if meu or amigo: return 'a mão'
    papel = str(p.get('papel') or '')
    mao = f.get('maestria') if isinstance(f.get('maestria'), int) else 0
    if 'guarda' in papel or mao >= O.MAO[2]: return 'respeito'
    w = S['itens'].get((f.get('arma') or {}).get('item')) or {}
    if (f.get('lider') or 'mercen' in papel or (p.get('marca') or {}).get('rival')) and w.get('cat', 0) < it.get('cat', 0): return 'cobiça'
    if f.get('nivel', 0) < a.get('nivel', 0) and min(f.get('coragem', 0), f.get('vontade_b', 0)) < 0: return 'medo'
    return None


def p_cenario(E, S, C):
    """a luta do mundo montada: quem conhece a fama da arma do outro, e a obra do jogador na mão do inimigo"""
    import estado
    L = _L(); eu = estado.eu(E)
    for a in S['L']:
        if a.get('bicho'): continue
        it = S['itens'].get((a.get('arma') or {}).get('item'))
        if not it or it.get('id') not in E['itens']['itens']: continue
        it = dict(E['itens']['itens'][it['id']], cat=it.get('cat', 0))
        if a['lado'] == 'B' and estado.sinal(E, it) == eu: S.setdefault('av_sua', {})[a['nome']] = a['arma']['item']      # a linha diz o que a MARCA diz; a conta do Malhar lê feito_por
        fama, fs = _fama(E, a, it)
        if not fama: continue
        for f in L.de_pe(S, L.outro(a['lado'])):
            if f.get('bicho') or f.get('controla') or f['nome'] in (S.get('av_olha') or {}) or not _sabe(E, S, a, f, fs): continue
            o = _olhar(E, S, a, it, f)
            if not o: continue
            S.setdefault('av_olha', {})[f['nome']] = [o, a['nome']]
            L.diz(S, f"  {O.FRASE_OLHAR[o].format(o=f['nome'], d=a['nome'])}")
            if o == 'medo': f['medo_fontes']['armas_var'] = O.MEDO_BASE + O.MEDO_CAT * it.get('cat', 0)
            elif o == 'cobiça' and not f.get('cacado'): f['cacado'] = a['nome']


def p_linha(S, f):
    """o que se vê em quem está do outro lado"""
    out = []
    if f.get('controla'): return out
    o = (S.get('av_olha') or {}).get(f['nome'])
    if o: out.append({'medo': f'com medo da arma de {o[1]}', 'cobiça': f'quer a arma de {o[1]}', 'respeito': f'não quer cruzar com {o[1]}', 'a mão': f'olha a arma de {o[1]}'}[o[0]])
    k = (S.get('av_sua') or {}).get(f['nome']); it = S['itens'].get(k)
    if it and (f.get('arma') or {}).get('item') == k: out.append(f"a arma é obra sua: {it['dur'][0]} de {it['dur'][1]}")
    return out


# ==================== a assinatura na ferida (7.2) ====================
_K = 'armas_var/morto/'
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}


def p_virada(E):
    """efeitos: as feridas de mais de FERIDA_DIAS dias saem do caderno do mundo"""
    hoje = E['relogio']['dia']
    return [['mundo', 'oculto', k, 'poe', None] for k, r in sorted(_oc(E).items()) if k.startswith(_K) and r and hoje - r.get('dia', 0) > O.FERIDA_DIAS]


def virada(E):
    """o dia vira: armas_var chama"""
    import estado
    if (ef := p_virada(E)): estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) as feridas velhas somem')


def p_depois(E, S):
    """grava a assinatura de todo morto por gente com arma de essência acordada; e o Mestre fica sabendo de quem reparou no jeito de erguer o malho"""
    import estado
    ef = []; hoje = E['relogio']['dia']; novos = []
    for f in S['L']:
        pid = f.get('id'); q = (f.get('av') or {}).get('ferida')
        if pid not in E['gente'] or E['gente'][pid]['estado'] != 'morto' or not q or f.get('agressor') != q[4]: continue
        it = E['itens']['itens'].get(q[2]) or {}
        r = dict(ess=q[0], nivel=q[1], iid=q[2], fam=q[3], dia=hoje, lugar=estado.onde(E, pid), nuc=it.get('nucleo_de'), lido={})
        ef.append(['mundo', 'oculto', _K + pid, 'poe', r]); novos.append(pid)
    if ef:
        ef += [x for x in p_virada(E) if x[2][len(_K):] not in novos]
        estado.aplica(E, 'variedade', ef, texto='as feridas da luta')
    _erguer(E, S)
    return []


def _erguer(E, S):
    import estado, tabelas_segredo as SG
    R = SG.ARMAS.get('erguer'); eu = estado.eu(E)
    if not R or _oc(E).get('armas_var/erguer'): return
    me = next((f for f in S['L'] if f.get('id') == eu), None)
    if not me or me['nome'] not in _viram(S, 'malho'): return
    for f in S['L']:
        p = E['gente'].get(f.get('id'))
        if not p or f.get('id') == eu or p.get('estado') != 'vivo': continue
        if not (p.get('povo') == R['povo'] and (p.get('idade') or 0) > R['idade'] or p['nome'].split()[0] in R['nomes']): continue
        estado.aplica(E, 'variedade', [['mundo', 'oculto', 'armas_var/erguer', 'poe', dict(viu=f['id'], dia=E['relogio']['dia'])]], texto='(segredo do Mestre) um olhar na luta')
        E['turno'].setdefault('notas', []).append(f"(só o Mestre) {p['nome']}, ao ver o malho no alto, diz (uma vez só, e não junto de outra pista na mesma semana): \"{R['frase']}\"")
        return


def chance(precisa, n6=0, meio=0):
    """a chance de 2d20 (o 20 rola de novo e soma) mais os dados do atributo darem `precisa` ou mais: a mesma conta do teste.rola"""
    import tabelas as T
    def soma(a, b):
        c = {}
        for x, p in a.items():
            for y, q in b.items(): c[x + y] = c.get(x + y, 0) + p * q
        return c
    d20 = {v + 20 * i: (1 / 20) ** (i + 1) for i in range(5) for v in range(1, 20)}
    d = soma(d20, d20)
    for _ in range(n6): d = soma(d, {v: 1 / T.DADO_ATR for v in range(1, T.DADO_ATR + 1)})
    for _ in range(meio): d = soma(d, {v: 1 / T.DADO_MEIO for v in range(1, T.DADO_MEIO + 1)})
    return min(1.0, sum(p for x, p in d.items() if x >= precisa))


def _conta_leitura(E, p):
    """(bônus do atributo, pena do corpo, mão de forja, d6, meio dado, a chance)"""
    import estado, corpo, pessoas, tabelas as T
    v = p['atributos']['Percepção']; b = T.bonus(v); pena = corpo.pena(p, estado.agora(E)); mao = pessoas._maestria(p, O.OFICIO_LER); n6, meio = T.dados_atr(v), T.meio_dado(v)
    return b, pena, mao, n6, meio, chance(O.LER_CONTRA - b - pena - mao, n6, meio)


def _sem_acento(t):
    import magia; return magia._sem_acento(str(t).lower()).strip()


def _corpo(E, pid, nome):
    """(id do morto, registro) do corpo de que se fala, ou recusa sem contar nada"""
    import estado
    q = _sem_acento(nome); aqui = estado.onde(E, pid)
    L = [(k[len(_K):], r) for k, r in _oc(E).items() if k.startswith(_K) and r and r.get('lugar') == aqui]
    for m, r in sorted(L, key=lambda x: -x[1]['dia']):
        p = E['gente'].get(m)
        if p and (q == m.lower() or q == _sem_acento(p['nome']) or q == _sem_acento(p['nome']).split()[0]):
            if E['relogio']['dia'] - r['dia'] > O.LER_ATE: sys.exit(f"o corpo de {p['nome']} já não diz nada: passaram mais de {O.LER_ATE} dias")
            return m, r
    sys.exit(f'não há aqui corpo de "{nome}" com ferida que se leia')


def _marca(ess):
    M = _mod('tabelas_armas_ess'); r = (getattr(M, 'ARMA_ESS', None) or {}).get(ess) if M else None
    return (r or {}).get('marca') or O.MARCA_SEM_TABELA


def _diz_leitura(E, p, m, r, margem):
    """as linhas do que o corpo conta a quem passou por `margem`"""
    import caderno
    morto = E['gente'][m]['nome']
    if margem < 0: return [f'No corpo de {morto} você não vê mais que o corte. Morreu, e é o que se pode dizer.']
    ess = r['ess']
    if ess == 'silêncio' and r.get('nivel', 0) >= 3: return [f'O corpo de {morto} não diz nada: morreu, e é tudo.']
    out = [f"No corpo de {morto}: {_marca(ess)}." + (f" É {ess}." if caderno.sabe(p, 'ess/' + ess) else ' O que fez aquilo, você não sabe: ?')]
    if ess == 'tempo': out.append('A hora em que ele morreu não bate: há meio dia de erro nela.')
    it = E['itens']['itens'].get(r.get('iid')) or {}
    if margem >= O.LER_FAMILIA and r.get('fam'): out.append(f"A arma era da família: {r['fam']}.")
    mk = it.get('feito_por')
    if margem >= O.LER_MAO and mk in E['gente']:
        import estado
        s = estado.sinal(E, it); eu = p is E['gente'].get(estado.eu(E))
        conhece = any(x.get('feito_por') == mk and x.get('id') != it.get('id') and (E['gente'].get(x.get('dono')) is p) for x in E['itens']['itens'].values())
        if s and s in E['gente'] and (conhece or E['gente'][s] is p and eu): out.append('A mão que forjou aquilo é a sua.' if E['gente'][s] is p else f"Você já viu essa mão: é de {E['gente'][s]['nome']}.")
    return out


def _dente(E, pid, r, margem):
    """(efeitos, linha) do que só o corpo morto por certa arma mostra (tabelas_segredo)"""
    import tabelas_segredo as SG, caderno
    R = SG.ARMAS.get('dente'); it = E['itens']['itens'].get(r.get('iid')) or {}; p = E['gente'][pid]; o = _oc(E); hoje = E['relogio']['dia']
    if not R or not r.get('nuc') or margem < R['passa'] or (o.get('despertar') or 0) < R['despertar']: return [], None
    if hoje - (o.get('armas_var/dente') or -10 ** 6) < R['cada']: return [], None
    if it.get('feito_por') == pid and not any(k.startswith('nuc/') for k, v in ((p.get('marca') or {}).get('caderno') or {}).items() if v): return [], None
    linha = R['linha'] + (f": {r['nuc']}" if caderno.sabe(p, 'nuc/' + str(r['nuc'])) else '')
    return [['mundo', 'oculto', 'armas_var/dente', 'poe', hoje]], linha[0].upper() + linha[1:] + '.'


def le(E, pid, palavras):
    """`le CORPO [ver]`: ler a ferida de um morto de até LER_ATE dias (1 bloco). `ver` diz só a chance. Devolve o texto; quem chama grava"""
    import estado, teste, ato, ganchos as G
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    w = str(palavras).split(); so = bool(w) and w[-1].lower() == 'ver'; w = w[:-1] if so else w
    if not w: sys.exit('uso: le CORPO [ver] (o nome do morto)')
    estado.sem_luta(E)
    if (t := G.primeiro('ato.tranca', E)): sys.exit(t)
    estado.presente(E, pid, 'ler um corpo'); p = E['gente'][pid]
    m, r = _corpo(E, pid, ' '.join(w)); b, pena, mao, n6, meio, c = _conta_leitura(E, p)
    antes = (r.get('lido') or {}).get(pid)
    if antes: return '\n'.join(['Você já leu aquele corpo, e ele não diz mais nada.'] + antes)
    conta = f"Ler a ferida: Percepção e a mão de forja ({'+' if mao >= 0 else ''}{mao}) contra {O.LER_CONTRA}: {round(100 * c)}% de ver alguma coisa. Custa 1 bloco."
    if so: return conta
    ato.passa(E, pid, 1, 'servico', esforco='leve', texto=f"{p['nome']} examina o corpo de {E['gente'][m]['nome']}", para=False)
    d = teste.rola(E, 'ler a ferida', 'Percepção', O.LER_CONTRA, mais=mao, quem=pid)
    margem = d['total'] - O.LER_CONTRA
    out = _diz_leitura(E, p, m, r, margem); ef, extra = _dente(E, pid, r, margem)
    if extra: out.append(extra)
    r2 = dict(r, lido=dict(r.get('lido') or {}, **{pid: out}))
    estado.aplica(E, 'variedade', ef + [['mundo', 'oculto', _K + m, 'poe', r2]], texto=f"{p['nome']} leu um corpo")
    return '\n'.join([conta, teste.diz(E, d)] + out)


# ==================== quem faz (a ligação com a área 16) ====================
def quem_faz(E, ess, regiao):
    """os ferreiros que passaram adiante, no último ano, arma daquela essência (Rara ou melhor), e moram ao alcance do lugar `regiao`: [ids]. A guarda que lê uma ferida começa por aqui"""
    import essencias, noticias, regiao as RG
    hoje = E['relogio']['dia']; out = []
    perto = noticias.origem(E, regiao)
    alc = RG.saltos(E, perto) if perto else {}
    for it in E['itens']['itens'].values():
        mk = it.get('feito_por')
        if it.get('tipo') != 'arma' or it.get('cat', 0) < O.QUEM_FAZ_CAT or mk not in E['gente'] or it.get('dono') == mk or mk in out: continue
        if hoje - (it.get('dia') or 0) > O.VENDA_DIAS or ess not in [e for e, _, _ in essencias.da_peca(it)]: continue
        onde = noticias.origem(E, E['gente'][mk].get('lugar'))
        if onde and onde in alc and alc[onde] <= 4: out.append(mk)
    return sorted(out)
