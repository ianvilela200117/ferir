#!/usr/bin/env python3
"""nome_lamina.py — MOTOR 10, O NOME NA LÂMINA (a equipe, nome): a peça que saiu da mão do personagem continua a viver depois da venda. Os números moram no tabelas_nome.py.

  A PEÇA NO MUNDO (as de qualquer personagem do jogador, vivo ou morto: as do ferreiro morto ainda estão nas lojas, e quem nasce depois as encontra na estrada)
    A COMPRA: por semana, cada povoado com arma dele na prateleira rola 1 em 3 (no máximo 2 por semana no mundo). Compra quem luta, com a prata da bolsa dele: nenhuma prata nasce.
    O AFILHADO: python3 gente.py dar PID ITEM      ele dá a peça a quem está junto: entra em uso na hora
    O USO: a peça em uso já muda a conta do motor (rivais.chance_contra); a ronda do guarda soma a categoria da arma dele.
    O FEITO: a missão, a masmorra, o chefe, a ronda, e a FERA SOZINHA (a cada 28 dias, o dono que vive da caça enfrenta uma). Sai na notícia com o nome de quem forjou.
    A CARTA de quem ouviu e quer outra; o NÚCLEO que o aventureiro traz à bigorna dele em vez de levar à capital.
    O PREÇO: uma compra em seis cai em mão ruim (o bando da estrada), e o crime feito com ela é falado com o nome dele; quem leva três peças dele com feito chama ladrão.
  O BOATO DE GLÓRIA E O TÍTULO QUE VALE: python3 dons.py titulo NOME      uma alcunha por vez vale na luta ou no ofício; troca-se uma vez por semana, num povoado
  O ORGULHO DA OBRA: a primeira peça da vida em cada categoria dá um ponto que fica; vendida na loja ou em leilão, o ponto vai com ela
    python3 nome_lamina.py            o livro das peças dele que andam pelo mundo (só o que a notícia já trouxe)
    python3 nome_lamina.py mestre     SÓ O MESTRE: tudo, com o que ainda não se sabe
Tudo mora em mundo.oculto: `lamina` {peça: {dia, onde, como, contra, antes, depois, n, feitos, bando...}}, `lamina_conta` {as contas de tempo}, `boato` {o deste mês}; e, na pessoa, marca.titulo e marca.orgulho.
Sem o marco `entrada/nome`, nada disto acontece, e ninguém sente.
"""
import math, random, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_regiao as R
import tabelas_nome as N
import estado

MARCO = 'entrada/nome'
_USO = {'arma': 'arma', 'escudo': 'escudo', 'armadura': 'veste', 'foco': 'foco', 'amuleto': 'pescoco'}      # o que se usa, e onde
_PECA = tuple(_USO) + ('ferramenta',)       # o que conta como obra no orgulho (a poção e a gazua, não)
_ONDE_USA = {'arma': 'na mão', 'escudo': 'no braço', 'armadura': 'no corpo', 'foco': 'na mão', 'amuleto': 'no pescoço'}
_CATS = {'Comum': 'Comum', 'Incomum': 'Incomum', 'Raro': 'Rara', 'Épico': 'Épica', 'Único': 'Única', 'Lendário': 'Lendária', 'Mítico': 'Mítica', 'Primordial': 'Primordial'}


def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def vale(E): return _oc(E).get(MARCO) is not None
def _dia(E): return E['relogio']['dia']
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return isinstance(p, dict) and p.get('estado') == 'vivo'
def _rec(E, iid): x = (_oc(E).get('lamina') or {}).get(iid); return x if isinstance(x, dict) else {}
def _poe(iid, r): return ['mundo', 'oculto', f'lamina.{iid}', 'poe', r]
def _conta(E, k): return (_oc(E).get('lamina_conta') or {}).get(k)
def _faz(E, k): v = _conta(E, k); return 10 ** 6 if not isinstance(v, int) else _dia(E) - v      # há quantos dias (nunca: muitos)
def _marca(E, k): return ['mundo', 'oculto', f'lamina_conta.{k}', 'poe', _dia(E)]
def _nota(E, t, mestre=True): E['turno'].setdefault('notas', []).append(('(só o Mestre) ' if mestre else '') + t)
def _nome(E, k): return (E['gente'].get(k) or {}).get('nome') or str(k)
def _papel(q): return (R.PAPEL_ELA.get(q['papel'], q['papel']) if __import__('gente')._dela(q) else q['papel']) if q.get('papel') else 'sem papel'      # como a lista de quem está aqui diz (gente.apresenta)
def _oa(q): return 'a' if __import__('gente')._dela(q) else 'o'


def _eu_id(k): return k == 'eu' or (k.startswith('eu_') and k[3:].isdigit())
def mestre(E, k):
    """é personagem do jogador, de hoje ou de antes? (quem morre perde a marca `jogador`: o id é que diz; o cria.py os chama eu, eu_2, eu_3...; o herdeiro tem o id de sempre, e o livro o guarda)"""
    p = E['gente'].get(k) if isinstance(k, str) else None
    return isinstance(p, dict) and (bool(p.get('jogador')) or _eu_id(k) or k in (_oc(E).get('lamina_mestre') or {}))


def obras(E): return [it for it in E['itens']['itens'].values() if it.get('tipo') in _USO and mestre(E, it.get('feito_por'))]


def em_uso(E, pid):
    """as peças de um personagem do jogador que esta pessoa usa agora (as que ela mesma fez não contam): a arma primeiro, depois a melhor"""
    L = [it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('tipo') in _USO and it.get('feito_por') != pid and mestre(E, it.get('feito_por'))]
    return sorted(L, key=lambda it: (it['uso'] != 'arma', -it['cat'], it['id']))


# ---------- como se diz ----------
def _partes_nome(E, it):
    """(o artigo, o nome comum da peça, tem nome próprio?): "Alabarda de Ferord" → a, alabarda; "elmo de malha Comum" → o, elmo de malha; a de nome próprio fica com ele"""
    t = str(it['nome']); fim = f" de {_nome(E, it.get('feito_por'))}"; dela = t.endswith(fim)
    if dela: t = t[:-len(fim)]
    ws = [w for w in t.split() if w not in _CATS and w not in _CATS.values()]; comum = dela or len(ws) < len(t.split())
    n = ' '.join(ws) or t; pri = n.split()[0].lower()
    return ('a' if pri.endswith('a') or pri in ('tenaz', 'foice') else 'o'), (n.lower() if comum else n), not comum


def _com_artigo(E, it):
    """"a alabarda", "o arco", "A Fome": a peça sem dizer de quem é"""
    a, n, _ = _partes_nome(E, it); return ('' if n.split()[0] in ('A', 'O', 'As', 'Os') else a + ' ') + n


def diz_peca(E, it, eu=None, cat=False):
    """"a sua alabarda" para quem a fez (eu); "a alabarda de Ferord" para os outros. `cat`: com a categoria"""
    if 'mundo' in E: import marca_viva; it = marca_viva.vista(E, it)      # (variedade) a cópia que ninguém reconheceu passa por obra do imitado
    a, n, proprio = _partes_nome(E, it); c = T.CATS[it['cat']]; q = (' ' + (_CATS[c] if a == 'a' else c)) if cat else ''; f = it.get('feito_por')
    if proprio: return f"{_com_artigo(E, it)} ({q.strip() + ', ' if q else ''}{'da sua mão' if f == eu and eu else 'da mão de ' + _nome(E, f)})"
    return f"{a} {'sua' if a == 'a' else 'seu'} {n}{q}" if f == eu and eu else f"{a} {n}{q} de {_nome(E, f)}"


def fracao(c): return next(t for lim, t in N.FRACAO if c < lim)
def _mai(t): return t[:1].upper() + t[1:]


def leva(E, pid):
    """", com a alabarda de Ferord na mão": o nome de quem forjou, no texto da notícia do feito de quem usa a peça. '' sem o marco, se a peça é dele mesmo, ou se quem a fez jurou o Nome Calado"""
    if not vale(E): return ''
    import dons
    it = next((x for x in em_uso(E, pid) if not dons.calado(E, x['feito_por']) and not estado.raspada(E, x)), None)      # (variedade) raspada
    return f", com {diz_peca(E, it)} {_ONDE_USA[it['tipo']]}" if it else ''


def _anda(E, onde, lid):
    """em quantos dias o que houve ali se sabe aqui (a notícia anda uma estrada por dia, pelas abertas); None: não chega"""
    import noticias, regiao
    a, b = noticias.origem(E, onde), noticias.origem(E, lid); return regiao.saltos(E, a).get(b) if a and b else None


def chegou(E, onde, dia, lid): s = _anda(E, onde, lid); return s is not None and dia + s <= _dia(E)      # o que houve ali naquele dia já se sabe aqui?


# ---------- a conta: o que a peça muda em quem a usa ----------
def _como_se(E, pid, iid=None):
    """o mundo com esta pessoa inteira e descansada, e (com `iid`) como se a peça já estivesse em uso nela: uma cópia rasa, nada é gravado"""
    p = dict(E['gente'][pid]); p['pv'] = estado.pv_max(p); p['feridas'] = []; E2 = dict(E, gente={**E['gente'], pid: p})
    if iid is None: return E2
    I = E['itens']['itens']; it = I[iid]; u = _USO[it['tipo']]
    troca = {i: dict(o, uso=None) for i, o in I.items() if o.get('dono') == pid and o.get('uso') == u and i != iid and (u != 'veste' or set(o.get('cobre') or []) & set(it.get('cobre') or []))}
    troca[iid] = dict(it, dono=pid, uso=u); return dict(E2, itens=dict(E['itens'], itens={**I, **troca}))


def _chance(E, pid, fera):
    import rivais, conta
    try: return conta.chance([estado.lutador(E, pid)], rivais._bando(fera[0], fera[1], random.Random(f'{fera[0]}|{fera[1]}')))
    except (SystemExit, KeyError, ValueError, ZeroDivisionError): return 0.0


def muda(E, pid, iid):
    """(a fera, a chance antes, a chance depois): a fera da escada em que esta peça mais muda a vida desta pessoa"""
    E1, E2 = _como_se(E, pid), _como_se(E, pid, iid); L = [(f, _chance(E1, pid, f), _chance(E2, pid, f)) for f in N.FERAS]
    return max(L, key=lambda x: abs(x[2] - x[1]))


def diz_muda(r):
    """"Contra um lobo, a sós, vencia 1 em 5; agora, quase metade." ('' se a conta não mudou de palavra)"""
    f = tuple(r.get('contra') or ()); a, b = r.get('antes'), r.get('depois')
    if f not in N.FERA_DIZ or a is None or b is None or fracao(a) == fracao(b): return ''
    return f" Contra {N.FERA_DIZ[f]}, a sós, vencia {fracao(a)}; agora, {fracao(b)}."


def _duas_maos(E, pid):
    """a arma na mão desta pessoa pede as duas mãos? (o escudo não entra na conta)"""
    w = next((o for o in E['itens']['itens'].values() if o.get('dono') == pid and o.get('uso') == 'arma'), None); return w if w and T.FAMILIAS.get(w.get('familia'), {}).get('maos') == 2 else None


def _no_lugar(E, pid, it):
    """as peças que esta pessoa usa no lugar em que esta entraria (a armadura: as que cobrem a mesma parte)"""
    u = _USO[it['tipo']]; return [o for o in E['itens']['itens'].values() if o.get('dono') == pid and o.get('uso') == u and o['id'] != it['id'] and (u != 'veste' or set(o.get('cobre') or []) & set(it.get('cobre') or []))]


def _serve(E, pid, it, a, b):
    """ganhou, encomendou ou herdou: usa se a peça o melhora, ou se dá na mesma e ela é de categoria maior que a do lugar (o corte dos 5 pontos é de quem compra)"""
    return b > a or (b >= a - 0.01 and it['cat'] > max([o['cat'] for o in _no_lugar(E, pid, it)] + [-1]))


def _veste(E, pid, it):
    """os efeitos de pôr a peça em uso (a que estava no lugar vai para a guarda), ou None: não cabe nele, está quebrada, ou a de agora é maldita e não larga"""
    import ato
    if it['dur'][0] <= 0 or it.get('maldita') or (it['tipo'] == 'escudo' and _duas_maos(E, pid)): return None
    if any(m.pode_vestir(E, pid, it['id']) for m in estado.modulos('pode_vestir') if it.get('dono') == pid): return None
    saem = _no_lugar(E, pid, it)
    if any(ato.presa_diz(E, pid, o) for o in saem): return None
    return [['item', o['id'], 'uso', 'poe', None] for o in saem] + [['item', it['id'], 'uso', 'poe', _USO[it['tipo']]]]


# ---------- quem luta com arma ----------
def _por_dono(E):
    D = {}
    for it in E['itens']['itens'].values():
        if it.get('dono'): D.setdefault(it['dono'], []).append(it)
    return D


def _da_casa(E):
    """quem anda com o personagem não se arma sozinho: o que ele usa é da conta do jogador"""
    import gente
    eu = estado.eu(E); return set(gente.companheiros(E, eu)) | {eu} if eu else set()


def _lutador(E, k, D):
    """a arma em uso de quem luta com arma (aventureiro, guarda, caçador, senhor...), ou None: não luta, usa foco, está fora, ou não tem arma"""
    p = E['gente'].get(k)
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or mestre(E, k) or not (p.get('rival') or p.get('papel') in N.QUEM_LUTA) or p.get('lugar') not in E['lugares'] or estado.fora(E, k): return None
    us = [it for it in D.get(k, []) if it.get('uso')]
    return None if any(it['uso'] == 'foco' for it in us) else next((it for it in us if it['uso'] == 'arma'), None)


def _quem_paga(E, k, preco):
    """de que bolsa sai a prata: a dele; se é da guarda e não a tem, a do senhor do lugar (uma vez por mês, e o senhor não fica sem nada). None: ninguém paga"""
    p = E['gente'][k]
    if p['moedas'] >= preco: return k
    if p.get('papel') not in N.SENHOR_PAGA: return None
    s = next((q for q in sorted(E['gente']) if _vivo(E, q) and E['gente'][q].get('papel') == 'senhor' and E['gente'][q]['lugar'] == p['lugar']), None)
    return s if s and E['gente'][s]['moedas'] - preco >= N.SENHOR_GUARDA and _faz(E, f'senhor_{s}') >= N.SENHOR_DIAS else None


def compradores(E, lid, it, D=None, casa=None):
    """[(já usa a família?, o quanto a chance sobe, quem, de que bolsa, a fera, antes, depois)] de quem compraria esta arma nesta loja hoje, na ordem em que o mundo escolhe"""
    import regiao, mercado
    D = _por_dono(E) if D is None else D; casa = _da_casa(E) if casa is None else casa; sal = regiao.saltos(E, lid); preco = mercado.preco_peca_em(E, lid, it); out = []      # (variedade) o preço desta praça
    for k in sorted(E['gente']):
        if k in casa or sal.get((E['gente'][k] or {}).get('lugar'), 99) > N.ALCANCE: continue
        w = _lutador(E, k, D)
        if not w or max(x['cat'] for x in D[k] if x.get('tipo') == 'arma') >= it['cat']: continue
        b = _quem_paga(E, k, preco)
        if not b: continue
        f, a, d = muda(E, k, it['id'])
        if d - a >= N.GANHO: out.append((w.get('familia') == it.get('familia') or (E['gente'][k].get('maestria') or {}).get(it.get('familia'), 0) >= 2, round(d - a, 3), k, b, f, a, d))
    return sorted(out, key=lambda x: (not x[0], -x[1], x[2]))


# ==================== A SEMANA ====================
def virada(E):
    if not vale(E): return
    eu = estado.eu(E)
    if eu and not mestre(dict(E, gente={eu: dict(E['gente'][eu], jogador=None)}), eu): estado.aplica(E, 'rival', [['mundo', 'oculto', f'lamina_mestre.{eu}', 'poe', _dia(E)]], texto=f"as peças de {_nome(E, eu)} contam, vivo ou morto")      # o herdeiro que assumiu: uma vez na vida
    _boato(E); _nucleos(E); _nega(E); _caidas(E)
    if (_dia(E) - 1) % M.SEMANA: return
    if not obras(E): return
    _usa(E); _compra(E); _bandos(E); _ladrao(E); _carta(E)


def _caidas(E):
    """quem levava uma peça dele morreu (na missão, na masmorra, na estrada): o livro guarda onde ela ficou, e a mesa o diz quando a notícia chega. A que já tem outro dono não ficou lá"""
    hoje = _dia(E); ef = []
    for it in obras(E):
        k = it.get('corpo'); m = (E['gente'].get(k) or {}).get('morte') or {}
        if not k or not it.get('solto') or it.get('dono') or mestre(E, k) or hoje - m.get('dia', -10 ** 6) > N.COMPRA_RECENTE or (_rec(E, it['id']).get('caiu') or {}).get('quem') == k: continue
        ef.append(_poe(it['id'], dict(_rec(E, it['id']), caiu=dict(dia=m['dia'], onde=it['onde'], quem=k, txt=f"morreu {estado.em(E, it['onde'])}"))))
    if ef: estado.aplica(E, 'rival', ef, texto='quem levava uma peça dele morreu')


def _usa(E):
    """quem recebeu uma peça dele (na encomenda, no presente, de herança) e luta: põe em uso, se ela é melhor para ele do que a que está na mão"""
    D = _por_dono(E); casa = _da_casa(E)
    for it in obras(E):
        k = it.get('dono')
        if not k or k in casa or it.get('uso') or it['tipo'] not in ('arma', 'escudo', 'armadura') or not _lutador(E, k, D): continue
        _, a, b = muda(E, k, it['id']); ef = _veste(E, k, it) if _serve(E, k, it, a, b) else None
        if ef: estado.aplica(E, 'rival', ef, onde=E['gente'][k]['lugar'], quem=[k], texto=f"{_nome(E, k)} passa a usar {it['nome']}"); D = _por_dono(E)


def _compra(E):
    """A COMPRA DA SEMANA: cada povoado com arma dele na prateleira rola; compra quem luta e tem a prata; e uma em seis cai em mão ruim"""
    import mercado, regiao
    hoje = _dia(E); G = {}
    for it in obras(E):
        if it['tipo'] == 'arma' and it.get('onde') and not it.get('dono') and not it.get('solto') and regiao.povoado(E, it['onde']): G.setdefault(it['onde'], []).append(it['id'])
    lugares = sorted(G); rs = estado.sorte(E, 'lamina|compra'); rs.shuffle(lugares); v = estado.da_etapa('oficina_viva') if estado.G.vale(E) else None; n = v.vendeu_na_semana(E) if v else 0; casa = _da_casa(E)      # (variedade) a venda do balcão conta no teto da semana
    for lid in lugares:
        if n >= N.COMPRA_SEMANA: break
        if rs.random() >= N.COMPRA_CHANCE: continue
        ruim = rs.random() < N.MAO_RUIM; loja = mercado.prateleira(E, lid); vistas = set(); op = []; D = _por_dono(E); L = [loja[i] for i in sorted(G[lid]) if i in loja]
        if ruim and L:
            est = max(((E['lugares'][e].get('bando') or 0, e) for e, _ in regiao.estradas(E, lid)), default=(0, None))
            if est[0] > 0: _some(E, max(L, key=lambda it: (it['cat'], it['id'])), lid, est[1]); n += 1; continue
        for it in L:
            q = (it['cat'], it.get('familia'))
            if q in vistas: continue
            vistas.add(q); c = compradores(E, lid, it, D, casa)
            if c: op.append((not c[0][0], -c[0][1], it['id'], c[0]))
        if not op: continue
        _, _, iid, (_, _, k, b, f, a, d) = min(op); it = E['itens']['itens'][iid]; preco = mercado.preco_peca_em(E, lid, it); ve = _veste(E, k, dict(it, dono=None)); p = E['gente'][k]      # (variedade)
        if ve is None: continue
        r = dict(_rec(E, iid), dia=hoje, onde=lid, como='comprada', quem=k, contra=list(f), antes=round(a, 3), depois=round(d, 3), **({'pagou': b} if b != k else {}))
        ef = [['pessoa', b, 'moedas', 'soma', -preco], ['estoque', lid, 'prata', 'soma', preco], ['item', iid, 'dono', 'poe', k]] + ve
        ef += [['item', iid, 'historia', 'junta', f"Dia {hoje}: {p['nome']} comprou {estado.em(E, lid)}, por {preco} de prata" + (f" (pagou {_nome(E, b)})" if b != k else '')], _poe(iid, r)] + ([_marca(E, f'senhor_{b}')] if b != k else [])
        estado.aplica(E, 'rival', ef, onde=lid, quem=[k] + ([b] if b != k else []), texto=f"{p['nome']} compra {it['nome']} {estado.em(E, lid)}, por {preco} de prata" + (f" (da bolsa de {_nome(E, b)})" if b != k else '')); n += 1
        __import__('ganchos').avisa('peca.revendida', E, iid, lid, preco)      # (variedade)


# ---------- O AFILHADO ----------
def _pedida(E, eu, k, it):
    """esta pessoa tem uma encomenda aberta com ele que esta peça cumpre? Devolve a frase (dada de presente, a encomenda seguia aberta, e no fim contava como não entregue), ou ''"""
    import unica_gente, encomendas
    if it.get('feito_por') != eu: return ''
    x = encomendas.aberta(E, eu); L = [x] if x and k in (x['de'], x.get('alvo')) and encomendas.serve(E, eu, it['id']) is None else []
    if not unica_gente.ja_vendida(it):
        L += [y for y in (unica_gente._u(E['gente'][eu], 'obra') or {}).get('L', []) if y.get('de') == k and y['tipo'] == it['tipo'] and it['cat'] >= y['cat'] and (not y.get('familia') or y['familia'] == it.get('familia')) and set(y.get('cobre') or []) <= set(it.get('cobre') or [])]
    return f"{_nome(E, L[0]['de'])} encomendou esta peça, {'por ' + str(L[0]['prata']) + ' de prata' if L[0].get('prata') else 'de graça'}: entrega-se {estado.em(E, L[0]['lugar'])}, com `oficio.py entrega {it['id']}` (dada de presente, a encomenda ficava sem entrega)" if L else ''


def _quem_e(E, eu, k):
    """o id desta pessoa: o próprio id, ou o nome como a mão o escreve, com ou sem acento (quem está aqui primeiro)"""
    if k in E['gente']: return k
    aqui = estado.onde(E, eu); return min((q for q in E['gente'] if _vivo(E, q) and _digita(_nome(E, q)) == _digita(k)), key=lambda q: (E['gente'][q].get('lugar') != aqui, q), default=k)


def da(E, eu, k, iid):
    """`gente.py dar PID ITEM`: a peça muda de mão ali, de graça, e entra em uso na hora, se é melhor para quem a recebe do que a que ele tem (se não é, ele a guarda, e a mesa o diz).
    O fato bom pesa pelo valor da peça (um presente por semana conta, como na prata)"""
    import gente, mercado, dons, unica_gente, tabelas_lacos as TL
    k = _quem_e(E, eu, k); p, q = gente._junto(E, eu, k, 'dar uma peça'); it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if not vale(E): sys.exit('dar uma peça vale depois da entrada do Nome na Lâmina (`python3 etapa310.py entrada`)')
    if it.get('dono') != eu: sys.exit(f"{it['nome']} ({iid}) não é de {p['nome']}")
    if it.get('tipo') not in _USO: sys.exit(f"{it['nome']} não se usa na luta: dá-se arma, armadura, escudo, foco ou amuleto (o resto vai por conversa, e o Mestre escreve)")
    if q.get('papel') == 'criança': sys.exit(f"{q['nome']} é criança: arma e armadura, só quando crescer")
    ped = _pedida(E, eu, k, it)
    if ped: sys.exit(ped)
    with __import__('ramos_oficio').presente(iid): unica_gente.vendavel(E, eu, iid, k)      # (variedade) k: o ponto venda.recusa; presente: a obra de neve só se dá
    if any(o.get('item') == iid for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} está num ajuste aberto: feche ou largue a obra antes de dar")
    if it.get('maldita'): sys.exit(f"{it['nome']} tem algo de errado, e {q['nome']} vê na hora: não aceita")
    if it['dur'][0] <= 0: sys.exit(f"{it['nome']} está quebrada: conserte antes de dar")
    if it.get('uso'): sys.exit(f"{it['nome']} está em uso: guarde antes de dar (`ato.py tirar {iid}`)")
    dm = _duas_maos(E, k) if it['tipo'] == 'escudo' else None
    if dm: sys.exit(f"{q['nome']} luta com as duas mãos ({dm['nome']}): não usa escudo")
    naoserve = next((t for t in (m.pode_vestir(dict(E, itens=dict(E['itens'], itens={**E['itens']['itens'], iid: dict(it, dono=k)})), k, iid) for m in estado.modulos('pode_vestir')) if t), None)
    if naoserve: sys.exit(naoserve)
    hoje = _dia(E); val = mercado.valor(it); r = (q.get('afeto') or {}).get(eu) or {}; nova = hoje - (r.get('presente') or -99) >= M.SEMANA * TL.PRESENTE_SEMANA; import marca_viva; visto = marca_viva.vista(E, it).get('feito_por'); minha = mestre(E, visto); f, a, b = muda(E, k, iid)      # (variedade) vista: a cópia passa por dele
    peso = next(w for lim, w in N.DAR if val <= lim) if nova else 0; ar, n, _ = _partes_nome(E, it); cat = T.CATS[it['cat']]; que = diz_peca(E, it, eu, cat=True) if minha else f"{ar} {n} {_CATS[cat] if ar == 'a' else cat}"; serve = _serve(E, k, it, a, b); ve = _veste(E, k, dict(it, dono=None)) if serve else None; no = _no_lugar(E, k, it); presa = next((t for t in (__import__('ato').presa_diz(E, k, o) for o in no) if t), None) if serve and not ve else None
    ef = [['item', iid, 'dono', 'poe', k], ['item', iid, 'historia', 'junta', f"Dia {hoje}: {p['nome']} deu a {q['nome']} {estado.em(E, q['lugar'])}"]] + (ve or []) + (gente.lembra(E, k, eu, f"me deu {it['nome']}", peso) if peso else []) + [['pessoa', k, f'afeto.{eu}', 'presente', hoje]]
    if minha: ef.append(_poe(iid, dict({x: y for x, y in _rec(E, iid).items() if x not in ('contra', 'antes', 'depois', 'pagou')}, dia=hoje, onde=q['lugar'], como='dada', de=eu, quem=k, **(dict(contra=list(f), antes=round(a, 3), depois=round(b, 3)) if ve else {}))))
    estado.aplica(E, 'laco', ef, onde=q['lugar'], quem=[eu, k], texto=f"{p['nome']} dá {it['nome']} a {q['nome']}")
    if nova and minha and estado.G.vale(E): marca_viva._ap(E, marca_viva.fato_ef(E, iid, 'obra_dada', q['lugar'], k), 'uma obra dada', q['lugar'], [eu, k])      # (variedade) a obra dada corre na praça (uma por semana e pessoa, como o presente)
    L = [f"{q['nome']} recebe {que}" + (', e põe em uso na hora.' + diz_muda(dict(contra=f, antes=a, depois=b)) if ve else ', e guarda: ' + (presa[:1].lower() + presa[1:] if presa else f"a que tem em uso serve melhor n{'ela' if _oa(q) == 'a' else 'ele'} (contra {N.FERA_DIZ[f]}, a sós, vence {fracao(a)}; com esta, {fracao(b)})." if no and fracao(a) != fracao(b) else 'a que tem em uso já serve igual.' if no else 'luta melhor sem.'))
         + (f" {_mai(gente.gesto(E, k, eu) or 'agradece')}." if peso else ' (outro presente na mesma semana não pesa mais)')]
    if ve and minha: L.append('Daqui em diante, o que fizer com ela leva o ' + ('seu nome.' if visto == eu else f"nome de {_nome(E, visto)}.") if not dons.calado(E, visto) else 'Quem a forjou jurou o Nome Calado: o nome não anda com ela.')
    return '\n'.join(L)


# ==================== O USO E O FEITO ====================
def patrulha(E, pid):
    """a ronda do guarda soma a categoria da arma dele, se ela saiu da mão de um personagem do jogador; e, se o ferreiro contou como ela é, sabe o que procura na estrada"""
    if not vale(E): return 0
    w = next((it for it in em_uso(E, pid) if it['uso'] == 'arma'), None); lid = E['gente'][pid]['lugar']
    b = any((d := _busca(E, i, r)) is not None and _dia(E) - d < N.BUSCA_DIAS and lid in (E['lugares'][r['bando']].get('ponta') or []) for i, r in _com_bando(E))
    return (w['cat'] if w else 0) + (N.BUSCA_RONDA if b else 0)


def feito(E, ids, que, onde, txt):
    """O FEITO de quem usa uma peça dele: entra na história dela e no livro; e o ferreiro vivo ganha +1 de fama e 5 de experiência (uma vez por semana, venha de quem vier).
    `txt`: o que se fez, sem o nome de quem fez. O mesmo dia conta uma vez só (a descida que cumpre a missão); a ronda, uma vez por mês em cada peça"""
    if not vale(E): return
    import dons, nivel
    hoje = _dia(E); ef = []; quem = []
    for k in ids:
        if not _vivo(E, k): continue
        for j, it in enumerate(em_uso(E, k)):
            r = dict(_rec(E, it['id'])); fs = list(r.get('feitos') or [])
            if any(x['dia'] == hoje for x in fs) or (que == 'ronda' and any(x.get('que') == 'ronda' and hoje - x['dia'] < N.PATRULHA_CADA for x in fs)): continue
            fs.append(dict(dia=hoje, onde=onde, quem=k, txt=txt, que=que)); r.update(n=(r.get('n') or 0) + 1, feitos=fs[-N.GUARDA_FEITOS:])
            ef += [_poe(it['id'], r), ['item', it['id'], 'historia', 'junta', f"Dia {hoje}: {_nome(E, k)} {txt}"]]
            if j == 0: quem.append((it['feito_por'], k, it))
    if not ef: return
    m = next((x for x in quem if _vivo(E, x[0]) and not dons.calado(E, x[0])), None); fr = ''
    if m and _faz(E, 'fama') >= N.FEITO_DIAS:
        xp = nivel.feito(E, m[0], [], 'forja', 'o nome na lâmina', fixo=N.FEITO_XP, ja=ef); fr = nivel.frase(E, m[0], xp)
        ef += xp + dons.fama(E, m[0], N.FEITO_FAMA) + [_marca(E, 'fama')]
    estado.aplica(E, 'rival', ef, onde=onde, quem=[k for k in ids if _vivo(E, k)], texto='o nome na lâmina: ' + (f"{_nome(E, quem[0][1])} {txt}{leva(E, quem[0][1])}" if quem else txt))
    for i in dict.fromkeys(x[1] for x in ef if x[0] == 'item' and x[2] == 'historia'): __import__('ganchos').avisa('peca.feito', E, i, que, onde)      # (variedade)
    if que != 'ronda' and 'mundo' in E and estado.G.vale(E):      # (variedade) o feito de quem a usa também é fato da obra: ela pode voltar à porta
        import marca_viva
        for k in ids:
            for it in em_uso(E, k) if _vivo(E, k) else []: marca_viva._ap(E, marca_viva.fato_ef(E, it['id'], 'salvou', onde, k), 'a obra num feito', onde, [k])
    if fr: _nota(E, 'o nome dele na lâmina' + (f" ({_nome(E, m[1])} {txt})" if chegou(E, onde, hoje, estado.onde(E, m[0])) else ', longe daqui (quem foi e onde, a notícia traz)') + f": +{N.FEITO_FAMA} de fama; {fr}", mestre=False)


def fera(E, pid):
    """A FERA SOZINHA (o gancho do rivais._r_caca): a cada 28 dias, o dono de uma peça dele que vive da caça vai atrás da maior fera do ermo vizinho que a ousadia dele aceita, com a chance
    da conta do motor. Devolve True se foi: nesta semana não rola a morte da caça comum"""
    if not vale(E) or not em_uso(E, pid) or _faz(E, f'fera_{pid}') < N.FERA_CADA: return False
    import rivais, caca, noticias, dons
    p = E['gente'][pid]; ous = R.RIVAL['ousadia'][rivais.faixa(p)]; alvos = []
    for e in caca.ermos(E, p['lugar']):
        for esp in sorted(caca.bichos_de(E, e)):
            s = estado.especie(esp) or {}
            if s.get('chefe') or s.get('povo') or {'sem vida', 'imaterial'} & set(s.get('tracos') or ()): continue
            B = rivais._bando(esp, 1, estado.sorte(E, f'lamina|fera|{pid}|{esp}')); nv = rivais.nivel_alvo(B[0])
            if nv < max(N.FERA_NIVEL, p['nivel'] / 2): continue
            c = rivais.chance_contra(E, [pid], B)
            if c >= ous: alvos.append((nv, e, esp, c, B))
    if not alvos: return False
    nv, e, esp, c, B = max(alvos, key=lambda x: x[:3]); rs = estado.sorte(E, f'lamina|fera|{pid}'); nb = str(B[0].get('nome') or 'o ' + esp); bicho = ('uma ' if nb.startswith('a ') else 'um ') + nb.split(' ', 1)[-1]
    if rs.random() < c:
        txt = f"matou a sós {bicho} {estado.em(E, e)}"
        ef = [_marca(E, f'fera_{pid}'), ['lugar', e, f'bichos.{esp}', 'soma', -1]] + rivais._xp_plano(E, [pid], B, 'a fera sozinha') + dons.fama(E, pid, 1)
        ef += noticias.nova(E, e, f"{p['nome']} {txt}{leva(E, pid)}", 1, ('rival',), ja=ef, quem=pid)
        estado.aplica(E, 'rival', ef, onde=e, quem=[pid], texto=f"{p['nome']} {txt}"); feito(E, [pid], 'fera', e, txt)
        v = int(min(rs.randint(*R.RIVAL['caca_rende']), E['lugares'][p['lugar']]['estoque'].get('prata', 0) * 0.02))
        if v > 0: estado.aplica(E, 'rival', [['estoque', p['lugar'], 'prata', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], ['estoque', p['lugar'], 'couro:0', 'soma', 2]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} vende o que caçou")
        return True
    us = em_uso(E, pid); ef = [_marca(E, f'fera_{pid}')]
    if rs.random() < N.FERA_MORRE:
        t = f"{p['nome']} morreu {estado.em(E, e)}: foi a sós atrás de {bicho}"
        ef += [['pessoa', pid, 'lugar', 'poe', e], ['pessoa', pid, 'estado', 'poe', 'morto']] + [_poe(it['id'], dict(_rec(E, it['id']), caiu=dict(dia=_dia(E), onde=e, quem=pid, txt=f"morreu {estado.em(E, e)}, atrás de {bicho}"))) for it in us]
        ef += noticias.nova(E, e, t, 2, ('morte', 'rival'), ja=ef)
    else:
        t = f"{p['nome']} volta ferid{_oa(p)} {estado.de(E, e)}: {bicho} foi demais"
        ef += [['pessoa', pid, 'pv', 'soma', -int(p['pv'] * rs.uniform(*N.FERA_DANO))], ['ferida', pid, 'abre', rs.choice(T.PARTES), False]]
        ef += [_poe(it['id'], dict(_rec(E, it['id']), perdeu=dict(dia=_dia(E), onde=e, quem=pid, txt=f"foi a sós atrás de {bicho} {estado.em(E, e)} e voltou ferid{_oa(p)}"))) for it in us[:1]]
    estado.aplica(E, 'rival', ef, onde=e, quem=[pid], texto=t); return True


# ==================== A CARTA E O NÚCLEO ====================
def nome_em(E, eu, lid):
    """o nome deste ferreiro já se diz neste lugar? (algum feito com peça dele, ou alcunha boa, cuja notícia chegou lá)"""
    if any(chegou(E, x['onde'], x['dia'], lid) for it in obras(E) if it.get('feito_por') == eu for x in _rec(E, it['id']).get('feitos') or []): return True
    return any(a.get('boa') and a.get('onde') in E['lugares'] and chegou(E, a['onde'], a.get('dia', 0), lid) for a in (E['gente'][eu].get('alcunhas') or []))


def _quer(E, k, it, us, dele):
    """[(tipo, família, categoria, o que cobre, como se diz)] do que esta pessoa pediria. Quem só ouviu: a arma da família dela, da categoria da que fez o feito (se a dela é pior). Quem a usa: o
    que ainda lhe falta da mesma mão (a armadura do tronco, o escudo de quem luta com uma mão, e a arma de uma categoria acima)"""
    tem = lambda f: max([y['cat'] for y in us if f(y)] + [-1]); c = it['cat']; w = next(y for y in us if y.get('uso') == 'arma')
    if not dele: return [('arma', w['familia'], c, None, '')] if tem(lambda y: y.get('tipo') == 'arma') < c else []
    L = [('armadura', None, c, ['tronco'], 'quer uma armadura da mesma mão')] if estado.corpo_de(E['gente'][k]) == 'gente' and tem(lambda y: y.get('tipo') == 'armadura' and 'tronco' in (y.get('cobre') or ['tronco'])) < c else []
    if T.FAMILIAS[it['familia']]['maos'] == 1 and tem(lambda y: y.get('tipo') == 'escudo') < c: L.append(('escudo', None, c, None, 'quer um escudo da mesma mão'))
    return L + ([('arma', it['familia'], c + 1, None, f"quer {'uma' if it['familia'].endswith('a') else 'um'} ainda melhor, da mesma mão")] if c < N.CARTA_CAT else [])


def _carta(E):
    """A CARTA: um feito com a peça dele chegou aonde ele está; quem a usa, ou alguém que luta e ouviu, pede uma da mesma mão (a encomenda que o motor já tem: 0,9 do valor, 42 dias, uma aberta
    por vez). Quem pede tem a prata na bolsa, e a mesma pessoa só escreve de novo depois de meio ano"""
    import unica_gente, encomendas, regiao, noticias, dons
    eu = estado.eu(E)
    if not _vivo(E, eu) or dons.calado(E, eu) or _faz(E, 'carta') < N.CARTA_CADA or not unica_gente._sem_encomenda(E, eu) or encomendas.aberta(E, eu): return
    aqui = noticias.origem(E, estado.onde(E, eu)); sal = regiao.saltos(E, aqui) if aqui else {}; hoje = _dia(E); fs = []
    for it in obras(E):
        if it.get('feito_por') != eu or it['tipo'] != 'arma' or it['cat'] > N.CARTA_CAT: continue
        fs += [(x['dia'], it['id'], x) for x in _rec(E, it['id']).get('feitos') or [] if hoje - x['dia'] <= N.FEITO_RECENTE and x.get('onde') in E['lugares'] and chegou(E, x['onde'], x['dia'], aqui)]
    D = _por_dono(E); casa = _da_casa(E)
    for _, iid, x in sorted(fs, key=lambda y: (-y[0], y[1])):
        it = E['itens']['itens'][iid]; op = []
        for k in sorted(E['gente']):
            w = None if k in casa else _lutador(E, k, D)
            if not w or w.get('familia') not in T.FAMILIAS or _faz(E, f'carta_{k}') < N.CARTA_DE_NOVO: continue
            lid = E['gente'][k]['lugar']; dele = k == x['quem']
            if sal.get(lid, 99) > N.CARTA_LONGE or not (dele or chegou(E, x['onde'], x['dia'], lid)): continue
            q = next((q for q in _quer(E, k, it, D[k], dele) if E['gente'][k]['moedas'] >= math.ceil(unica_gente.encomenda_vale(*q[:4]) * N.CARTA_PAGA)), None)
            if q: op.append((not dele, q[1] != it['familia'], sal[lid], k, q))
        if not op: continue
        _, _, _, k, (tipo, fam, cat, cobre, como) = min(op, key=lambda y: y[:4]); lid = E['gente'][k]['lugar']
        xid = unica_gente._encomenda(E, eu, lid, tipo, fam, cat, N.CARTA_PAGA, N.CARTA_PRAZO, falha=N.CARTA_FALHA, fama=0, de=k, livre=True, cobre=cobre)
        if not xid: return
        pede = E['mundo']['caixa'][xid]['pede']; pede = 'um ' + pede[4:] if tipo == 'arma' and pede.startswith('uma ') and not fam.endswith('a') else pede      # ("um arco", e não "uma arco")
        por = f"escreve {estado.de(E, lid)}: " + (f"{x['txt']} com {diz_peca(E, it, eu)}, e {como}" if k == x['quem'] else f"ouviu que {_nome(E, x['quem'])} {x['txt']} com {diz_peca(E, it, eu)}") + '; entrega-se lá, com `oficio.py entrega ITEM`'
        estado.aplica(E, 'caixa', [['mundo', 'caixa', xid, 'motivo', 'poe', por], ['mundo', 'caixa', xid, 'pede', 'poe', pede], _marca(E, 'carta'), _marca(E, f'carta_{k}')], quem=[eu], texto=f"a carta de {_nome(E, k)}")
        return


def _capital(E):
    cap = __import__('ganchos').passa('capital', next((k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'), None), E)      # (variedade)
    return max(((q.get('maestria') or {}).get('forja', 0) for q in E['gente'].values() if isinstance(q, dict) and q.get('papel') == 'ferreiro' and q.get('estado') == 'vivo' and q.get('lugar') == cap), default=0)


def nucleo(E, pid, nid):
    """O NÚCLEO QUE BATE À PORTA (o gancho do rivais.escolhe, antes do plano da forja na capital): quem leva um núcleo ao ferreiro da capital procura antes o personagem, se a mão dele é igual ou melhor e o nome já chegou lá.
    Devolve True enquanto espera a resposta (ou a peça); False: vai à capital, como sempre. Cada núcleo se oferece uma vez"""
    if not vale(E): return False
    import unica_gente, encomendas, regiao, noticias, dons, caixa, mercado, itens
    x = (_oc(E).get('lamina_nucleo') or {}).get(nid)
    if isinstance(x, dict): return x.get('xid') in dict(caixa.abertos(E)) or x.get('ate') is not None
    eu = estado.eu(E); p = E['gente'][pid]; nu = E['itens']['itens'][nid]; w = _lutador(E, pid, _por_dono(E))
    if not _vivo(E, eu) or not w or w.get('familia') not in T.FAMILIAS or p.get('tradicao') or dons.calado(E, eu): return False
    if (E['gente'][eu].get('maestria') or {}).get('forja', 0) < max(4, _capital(E)) or not nome_em(E, eu, p['lugar']) or not unica_gente._sem_encomenda(E, eu) or encomendas.aberta(E, eu): return False
    aqui = noticias.origem(E, estado.onde(E, eu))
    if not aqui or regiao.saltos(E, p['lugar']).get(aqui, 99) > N.NUCLEO_LONGE: return False
    if any(a.get('tipo') == 'furto' and not a.get('boa') and (a.get('onde') not in E['lugares'] or chegou(E, a['onde'], a.get('dia', 0), p['lugar'])) for a in _alcunhas(E['gente'][eu])): return False      # onde já o chamam de ladrão, ninguém deixa um núcleo com ele
    cat = nu['cat']; paga = int(min(p['moedas'], mercado.valor(itens.item('arma', cat, familia=w['familia'])) * R.RIVAL['forja_paga'])); hoje = _dia(E); oid = unica_gente._novo_obra(E, eu); L = (unica_gente._u(E['gente'][eu], 'obra') or {}).get('L', [])
    fem = _CATS[T.CATS[cat]] if w['familia'].endswith('a') else T.CATS[cat]; um = 'uma' if w['familia'].endswith('a') else 'um'
    reg = dict(id=oid, lugar=p['lugar'], de=pid, tipo='arma', familia=w['familia'], cat=cat, cobre=None, prata=paga, ate=hoje + N.NUCLEO_PRAZO, falha=N.NUCLEO_FALHA, fama=0)
    a = [unica_gente._poe(eu, 'obra', dict(L=L + [reg])), ['item', nid, 'dono', 'poe', eu], ['item', nid, 'historia', 'junta', f"Dia {hoje}: {p['nome']} o deixou com {_nome(E, eu)}, para {um} {w['familia']}"],
         ['mundo', 'oculto', f'lamina_nucleo.{nid}', 'poe', dict(quem=pid, eu=eu, id=oid, dia=hoje, ate=hoje + N.NUCLEO_PRAZO, cat=cat, familia=w['familia'])]]
    xid = caixa.nova(E, pid, f"{um} {w['familia']} {fem} com {nu['nome']}, que fica com você até lá: {paga} de prata na entrega, em {N.NUCLEO_PRAZO} dias", hoje + 7,
                     dict(a=f'aceita o núcleo e a obra (sai {fem} ou não serve)', b='diz não: o núcleo vai à capital'), dict(a=a, b=[]), 'b', motivo='o seu nome chegou lá antes do nome do ferreiro da capital; quem fica com núcleo alheio e não entrega ganha fama de ladrão')
    if not xid: return False
    estado.aplica(E, 'rival', [['mundo', 'oculto', f'lamina_nucleo.{nid}', 'poe', dict(quem=pid, eu=eu, xid=xid, dia=hoje)]], quem=[pid], texto=f"{p['nome']} oferece {nu['nome']} a {_nome(E, eu)}"); return True


def _nucleos(E):
    """a carta de quem morreu, ou já não tem o núcleo (o leilão da capital), não vale mais. O núcleo aceito: entregue a peça, a conta fecha; passou o prazo, o núcleo volta ao dono, se ainda está
    inteiro; se não está, é furto, e todo mundo fica sabendo"""
    import dons, gente, unica_gente, caixa
    for nid, x in sorted((_oc(E).get('lamina_nucleo') or {}).items()):
        if not isinstance(x, dict) or x.get('fim'): continue
        eu, k, hoje = x['eu'], x['quem'], _dia(E); it = E['itens']['itens'].get(nid); fecha = ['mundo', 'oculto', f'lamina_nucleo.{nid}', 'poe', dict(quem=k, eu=eu, dia=x['dia'], fim=True)]
        if x.get('ate') is None:
            if x.get('xid') in dict(caixa.abertos(E)) and not (_vivo(E, k) and it and it.get('dono') == k):
                estado.aplica(E, 'caixa', [fecha, ['mundo', 'caixa', x['xid'], 'fim', 'poe', 'b']], quem=[eu] if _vivo(E, eu) else [], texto=f"a carta de {_nome(E, k)} sobre o núcleo não vale mais"); _nota(E, f"chega recado: {_nome(E, k)} já não tem o núcleo que oferecia, e a carta não vale mais", mestre=False)
            continue
        aberta = any(y.get('id') == x['id'] and y.get('de') == k and y.get('ate') == x['ate'] for y in (unica_gente._u(E['gente'].get(eu) or {}, 'obra') or {}).get('L', []))      # a encomenda sai da lista quando a peça é entregue, ou quando o prazo passa
        feita = not aberta and (hoje <= x['ate'] or any(o.get('feito_por') == eu and h.startswith(f"Dia {x['ate']}: ") and ' entregou a encomenda ' in h for o in E['itens']['itens'].values() for h in o.get('historia') or []))
        if feita or not _vivo(E, k): estado.aplica(E, 'rival', [fecha], quem=[], texto='a obra do núcleo alheio se fecha'); continue
        if hoje <= x['ate'] and _vivo(E, eu): continue
        if it and it.get('dono') == eu and not any(o.get('nucleo') == nid for o in E['itens'].get('obras', {}).values()):
            estado.aplica(E, 'rival', [fecha, ['item', nid, 'dono', 'poe', k], ['item', nid, 'historia', 'junta', f"Dia {hoje}: volta a {_nome(E, k)}, sem a peça"]], onde=E['gente'][k]['lugar'], quem=[k], texto=f"{_nome(E, k)} busca de volta {it['nome']}"); continue
        ef = [fecha]
        if _vivo(E, eu) and not (it and it.get('dono') == k):
            f = E['gente'][eu].get('fama') or 0; ef += gente.lembra(E, k, eu, 'ficou com o meu núcleo e não me deu a peça', N.NUCLEO_FURTO[0]) + ([['pessoa', eu, 'fama', 'soma', max(N.NUCLEO_FURTO[1], -f)]] if f > 0 and not dons.calado(E, eu) else [])
            ef += dons.alcunha(E, eu, 'furto', E['gente'][k]['lugar'], ja=ef, viram=[k], texto=f"{_nome(E, eu)} ficou com o núcleo de {_nome(E, k)}")
        estado.aplica(E, 'rival', ef, onde=E['gente'][k]['lugar'], quem=[k] + ([eu] if _vivo(E, eu) else []), texto=f"{_nome(E, k)} espera a peça do núcleo, e ela não vem")


# ==================== A MÃO RUIM E O LADRÃO ====================
_DO_BANDO = ('bando', 'viram', 'some', 'crime', 'perg', 'visto')      # o que o livro guarda enquanto a peça está com o bando
def _some(E, it, lid, est, de=None):
    """a peça vai parar na mão do bando de uma estrada (sumiu da prateleira, ou foi tomada de quem a levava)"""
    hoje = _dia(E); r = dict(_rec(E, it['id']), bando=est, some=dict(dia=hoje, onde=lid, de=de)); r.pop('viram', None)
    volta = []
    if de and it.get('uso'):                                 # quem perde a que usava volta à que tinha guardada (primeiro a da mão que ele tem)
        I = E['itens']['itens']; ma = E['gente'][de].get('maestria') or {}; E1 = dict(E, itens=dict(E['itens'], itens={**I, it['id']: dict(it, dono=None, uso=None)}))
        op = sorted((o for o in I.values() if o.get('dono') == de and o.get('tipo') == it['tipo'] and not o.get('uso') and o['id'] != it['id'] and (it['tipo'] != 'armadura' or set(o.get('cobre') or []) & set(it.get('cobre') or []))), key=lambda o: (-ma.get(o.get('familia'), 0), -o['cat'], o['id']))
        volta = next((v for v in (_veste(E1, de, o) for o in op) if v), [])
    como = f"tomada de {_nome(E, de)}, à noite, {estado.em(E, lid)}" if de else f"sumiu da prateleira {estado.de(E, lid)}"
    estado.aplica(E, 'rival', ([['item', it['id'], 'dono', 'poe', None]] if de else []) + volta + [['item', it['id'], 'onde', 'poe', est], ['item', it['id'], 'historia', 'junta', f"Dia {hoje}: {como}"], _poe(it['id'], r)],
                  onde=lid, quem=[de] if de else [], texto=f"{it['nome']}: {como}")


def _busca(E, iid, r):
    """o dia em que ele contou ao guarda como é a peça, se foi depois que ela sumiu desta vez; None: não contou"""
    d = (_oc(E).get('lamina_busca') or {}).get(iid); return d if isinstance(d, int) and d >= (r.get('some') or {}).get('dia', 0) else None


def _com_bando(E): return [(iid, r) for iid, r in sorted((_oc(E).get('lamina') or {}).items()) if isinstance(r, dict) and r.get('bando') and isinstance(E['itens']['itens'].get(iid), dict) and E['itens']['itens'][iid].get('onde') == r['bando']]


def viu(E, enc):
    """(o gancho do viagem.anda) o bando do encontro traz a peça dele: daqui em diante ele sabe com quem ela está. Os efeitos"""
    iid = (enc or {}).get('peca'); r = _rec(E, iid) if iid else {}; return [_poe(iid, dict(r, visto=_dia(E)))] if r.get('bando') else []


def _sabe(E, r):
    """o que ele já sabe da peça que está com o bando: '' (só que ela sumiu), 'visto' (viu-a na mão de um deles, na estrada) ou 'crime' (a notícia do crime chegou, ou o guarda veio perguntar)"""
    eu = estado.eu(E); s = (r.get('some') or {}).get('dia', 0)
    if not r.get('bando') or not _vivo(E, eu): return ''
    if r.get('crime', -1) >= s and (r.get('perg', -1) >= s or chegou(E, r['bando'], r['crime'], estado.onde(E, eu))): return 'crime'
    return 'visto' if r.get('visto', -1) >= s else ''


def sumida(E, it):
    """(o gancho do itens.py: a janela e a lista) a peça que está com o bando: a mesa só diz que ela sumiu, de onde e quando, até ele saber mais; o resto é segredo do Mestre.
    {historia (só o que ele sabe), diz, curto}, ou None"""
    r = _rec(E, it.get('id')) if vale(E) else {}; x = r.get('some') or {}
    if not r.get('bando') or it.get('onde') != r['bando']: return None
    hs = list(it.get('historia') or []); i = max((j for j, h in enumerate(hs) if h.startswith(f"Dia {x.get('dia')}: ") and (': sumiu da prateleira ' in h or ': tomada de ' in h)), default=len(hs) - 1); s = _sabe(E, r); com = f"com o bando {estado.de(E, r['bando'])}"
    return dict(historia=hs if s == 'crime' else hs[:i + 1], diz=f"Está {com}" if s else 'Sumiu: ninguém sabe quem a tem', curto=com if s else 'sumiu')


def _volta(E, iid, r, lid, quem=None):
    """os efeitos da peça que sai da mão do bando: fica com quem a tomou (e em uso, se é melhor para ele), ou volta à prateleira do lugar"""
    it = E['itens']['itens'][iid]; hoje = _dia(E); r2 = {k: v for k, v in r.items() if k not in _DO_BANDO}; ve = None
    if quem:
        f, a, b = muda(E, quem, iid); ve = _veste(E, quem, dict(it, dono=None)) if b - a >= N.GANHO else None
        if ve: r2.update(dia=hoje, onde=lid, como='tomada', quem=quem, contra=list(f), antes=round(a, 3), depois=round(b, 3))
    h = f"Dia {hoje}: " + (f"{_nome(E, quem)} a tomou do bando da estrada" if quem else 'achada na estrada, depois que o bando se foi') + ('' if ve else f"; volta à prateleira {estado.de(E, lid)}")
    return ([['item', iid, 'dono', 'poe', quem]] + ve if ve else [['item', iid, 'onde', 'poe', lid]]) + [['item', iid, 'historia', 'junta', h], _poe(iid, r2)], bool(ve)


def ronda(E, pid, est, n):
    """(o gancho do gente._q_patrulha) a ronda venceu e tirou n do bando: a peça que estava com eles pode vir junto. `n`: quantos caíram"""
    if not vale(E): return
    feito(E, [pid], 'ronda', est, f"tirou {estado.tantos(n, 'salteador', 'salteadores')} {estado.de(E, est)}")
    import gente, noticias
    for iid, r in _com_bando(E):
        if r['bando'] != est: continue
        sobra = E['lugares'][est].get('bando') or 0
        if estado.sorte(E, f'lamina|ronda|{iid}').random() >= n / max(1, n + sobra): continue
        it = E['itens']['itens'][iid]; lid = E['gente'][pid]['lugar']; ef, fica = _volta(E, iid, r, lid, pid)
        ef += noticias.nova(E, lid, f"{_nome(E, pid)} tomou dos salteadores {diz_peca(E, it)}", 1, ('estrada',), ja=ef, quem=pid if __import__('dons').calado(E, it['feito_por']) is False else it['feito_por'])
        if _busca(E, iid, r) is not None and _vivo(E, it['feito_por']):
            for q in [pid] + list(r.get('viram') or []): ef += gente.lembra(E, q, it['feito_por'], 'ajudou a tirar a arma dele da mão do bando', -N.CRIME_PESO) if _vivo(E, q) else []
        estado.aplica(E, 'rival', ef, onde=lid, quem=[pid], texto=f"{_nome(E, pid)} toma {it['nome']} do bando {estado.de(E, est)}" + ('' if fica else ': volta à prateleira'))


def _bandos(E):
    """a semana da peça que está com o bando: se o bando acabou, ela aparece; se não, o crime feito com ela, falado com o nome de quem a forjou"""
    import noticias, gente, caixa, dons
    for iid, r in _com_bando(E):
        est = r['bando']; it = E['itens']['itens'][iid]; f = it['feito_por']; rs = estado.sorte(E, f'lamina|crime|{iid}'); lid = noticias.origem(E, est)
        if (E['lugares'][est].get('bando') or 0) <= 0:
            ef, _ = _volta(E, iid, r, lid); estado.aplica(E, 'rival', ef, onde=lid, texto=f"{it['nome']} aparece {estado.em(E, lid)}"); continue
        if rs.random() >= N.CRIME_CHANCE or _faz(E, 'crime') < N.CRIME_CADA or dons.calado(E, f) or estado.raspada(E, it): continue      # (variedade) raspada: o bando fere, e ninguém sabe de quem é a arma
        pontas = [x for x in E['lugares'][est].get('ponta') or [] if x in E['lugares']]; lid = rs.choice(pontas) if pontas else lid; eu = estado.eu(E); ef = [_marca(E, 'crime')]
        viram = [k for k in sorted(E['gente']) if _vivo(E, k) and E['gente'][k].get('lugar') == lid and E['gente'][k].get('papel') and not mestre(E, k)] if _vivo(E, f) else []
        rs.shuffle(viram); viram = viram[:N.CRIME_LEMBRAM]
        for q in viram: ef += gente.lembra(E, q, f, 'a arma dele está na mão do bando', N.CRIME_PESO)
        g = next((k for k in sorted(E['gente']) if _vivo(E, k) and E['gente'][k].get('papel') in ('capitão', 'guarda') and E['gente'][k].get('lugar') in pontas and k != eu), None) if _vivo(E, f) and f == eu else None
        ef += [_poe(iid, dict(r, viram=viram, crime=_dia(E), **({'perg': _dia(E)} if g else {}))), ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: na mão do bando, sangrou um carreteiro {estado.em(E, est)}"]]
        ef += noticias.nova(E, est, f"salteadores sangraram um carreteiro {estado.em(E, est)}: a arma era {diz_peca(E, it)}", 2, ('estrada', 'crime'), ja=ef)
        estado.aplica(E, 'rival', ef, onde=est, quem=viram, texto=f"o bando {estado.de(E, est)} fere com {it['nome']}")
        if g:
            fm = _partes_nome(E, it)[0] == 'a'; su, mi, el = ('sua', 'minha', 'ela') if fm else ('seu', 'meu', 'ele')
            caixa.nova(E, g, f"saber se é {su} {_com_artigo(E, it)} que o bando {estado.de(E, est)} usa: feriram um carreteiro com {el}", _dia(E) + 7,
                       dict(a=f'é {mi}: conta o peso e o corte d{el} (por {N.BUSCA_DIAS} dias a ronda sabe o que procura, +{N.BUSCA_RONDA})', b=f'nega que seja {su}' + (f' (o seu sinete está n{el}: ninguém acredita, e o guarda não esquece)' if estado.sinal(E, it) else ' (metade das vezes acreditam, e o lugar esquece; se não, o guarda não esquece)')),      # (variedade)
                       dict(a=[['mundo', 'oculto', f'lamina_busca.{iid}', 'poe', _dia(E)]] + gente.lembra(E, g, eu, 'ajudou a achar a arma do bando', 1), b=[['mundo', 'oculto', f'lamina_nega.{iid}', 'poe', dict(quem=g, dia=_dia(E))]]), 'b', motivo='a peça é da sua mão; o bando é da estrada')


def _nega(E):
    """ele negou: o dado do mundo diz se o guarda acreditou (com o sinete na peça, nunca). Acreditou: ele o diz no lugar, e quem lembrava do mal esquece"""
    import gente
    for iid, x in sorted((_oc(E).get('lamina_nega') or {}).items()):
        it = E['itens']['itens'].get(iid) or {}; g = x.get('quem'); eu = it.get('feito_por'); ef = [['mundo', 'oculto', f'lamina_nega.{iid}', 'poe', None]]
        if not _vivo(E, g): estado.aplica(E, 'rival', ef, texto='quem perguntou da arma do bando morreu: ninguém acredita nem desacredita'); continue
        cre = not estado.sinal(E, it) and estado.sorte(E, f'lamina|nega|{iid}').random() < N.NEGA_CRE      # (variedade) estado.sinal: o sinal raspado não o entrega
        if not cre and _vivo(E, eu): ef += gente.lembra(E, g, eu, 'negou que a arma fosse dele, e era', N.NEGA_PESO)
        if cre and _vivo(E, eu) and _rec(E, iid).get('viram'):      # (negar também tem o lado bom: senão contar era sempre melhor)
            for q in _rec(E, iid)['viram']: ef += gente.lembra(E, q, eu, 'a arma do bando não era dele, disse o guarda', -N.CRIME_PESO) if _vivo(E, q) else []
            ef.append(_poe(iid, dict(_rec(E, iid), viram=[])))
        estado.aplica(E, 'rival', ef, quem=[g], texto=f"{_nome(E, g)} {'acredita' if cre else 'não acredita'} que a arma não era dele")
        if _vivo(E, eu): _nota(E, f"{_nome(E, g)} {'acreditou' if cre else 'não acreditou'} quando ele negou a arma do bando", mestre=False)


def _ladrao(E):
    """quem anda com três peças dele, todas com feito, chama ladrão: uma some à noite e vai para o bando de uma estrada dali"""
    import regiao
    D = {}
    for it in obras(E):
        k = it.get('dono')
        if k and _vivo(E, k) and not mestre(E, k) and (_rec(E, it['id']).get('n') or 0) >= 1 and not estado.fora(E, k): D.setdefault(k, []).append(it)
    for k, L in sorted(D.items()):
        rs = estado.sorte(E, f'lamina|ladrao|{k}')
        if len(L) < N.LADRAO_PECAS or rs.random() >= N.LADRAO_CHANCE: continue
        lid = E['gente'][k]['lugar']; est = max(((E['lugares'][e].get('bando') or 0, e) for e, _ in regiao.estradas(E, lid)), default=(0, None))
        soltas = [it for it in L if not estado._presa(E, it)]; soltas = [it for it in soltas if not it.get('uso') or it['uso'] != 'veste'] or soltas      # (a maldita que não larga a mão, o ladrão não leva)
        if est[0] > 0 and soltas: _some(E, max(soltas, key=lambda it: (it['cat'], it['id'])), lid, est[1], de=k)


# ---------- a peça na mão do bando, no encontro da estrada (viagem.py) ----------
def no_encontro(E, est, enc):
    """(o gancho do viagem._encontro) o bando que fecha o caminho traz a peça dele? A chance é a parte do bando que está ali"""
    if not vale(E): return enc
    for iid, r in _com_bando(E):
        if r['bando'] == est and estado.sorte(E, f'lamina|encontro|{iid}').random() < enc['n'] / max(1, E['lugares'][est].get('bando') or 1): return dict(enc, peca=iid)
    return enc


def diz_encontro(E, enc):
    it = E['itens']['itens'].get(enc.get('peca') or ''); return f"; um deles traz {diz_peca(E, it, estado.eu(E), cat=True)}" if it else ''


def arma_bando(E, enc, B):
    """(o gancho do viagem._luta_abre) o primeiro da frente luta com ela: a família e a categoria dela"""
    it = E['itens']['itens'].get(enc.get('peca') or '')
    if not it or it.get('tipo') != 'arma' or not B: return
    tiro = bool(T.FAMILIAS[it['familia']].get('distancia')); b = next((x for x in B if (x.get('molde') == 'arqueiro') == tiro), B[0])
    b['molde'] = 'arqueiro' if tiro else 'guerreiro'; b['veste']['arma'] = [it['familia'], T.CATS[it['cat']]]; b.pop('linha', None); enc['peca_com'] = b['nome']
    if tiro: b['linha'] = 'trás'


def toma(E, pid, enc, S, L):
    """(o gancho do viagem.acerta) o campo é dele, e quem trazia a peça caiu: ela volta. Devolve os efeitos"""
    iid = enc.get('peca'); it = E['itens']['itens'].get(iid or ''); r = _rec(E, iid)
    if not it or it.get('dono') or it.get('onde') != r.get('bando') or not _vivo(E, pid): return []
    f = next((x for x in S['L'] if x['lado'] == 'B' and x['nome'] == enc.get('peca_com')), None); ar = _partes_nome(E, it)[0]
    if f is not None and f['estado'] not in ('morto', 'caido', 'rendido'): L.append(f"Quem levava {diz_peca(E, it, pid)} fugiu com el{'a' if ar == 'a' else 'e'}."); return []
    L.append(f"{_mai(diz_peca(E, it, pid))} ({iid}) estava na mão de um deles: agora é de {_nome(E, pid)} (guardad{ar}).")
    return [['item', iid, 'dono', 'poe', pid], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {_nome(E, pid)} a tomou dos salteadores {estado.em(E, r['bando'])}"], _poe(iid, {k: v for k, v in r.items() if k not in _DO_BANDO})]


# ==================== O TÍTULO QUE VALE ====================
def _alcunhas(p): return [a for a in p.get('alcunhas') or [] if isinstance(a, dict) and a.get('nome')]


def _x_da_mata(nome):
    """o X de "Mata-X": (as chaves do corpo que contam, como se diz no plural), ou None quando o X é o nome de uma pessoa"""
    x = nome[5:] if nome.startswith('Mata-') else ''
    if x in N.TITULO_X: return N.TITULO_X[x]
    import dons, tabelas_criaturas as TC, tabelas_bichos as TB
    ks = tuple(k for k in dict.fromkeys(list(TB.ESPECIES) + list(TC.ESPECIES)) if (estado.especie(k) or {}).get('nome') and dons.alvo_mata(None, estado.especie(k)['nome']) == x)
    if any(str(k).startswith('dragão') for k in ks): return N.TITULO_X['Serpe']
    return (ks, _plural(estado.especie(ks[0]))) if ks else None


def _plural(s):
    """o nome da espécie no plural (o da tabela, ou o da regra: lobo, lobos; lobisomem, lobisomens; o de duas palavras, a primeira)"""
    p = s.get('plural') or ' '.join([s['nome'].split()[0] + 's'] + s['nome'].split()[1:]); return p[:-2] + 'ns' if p.endswith('ms') else p


def efeito(a):
    """o que esta alcunha boa faz enquanto é o título que vale: {faz, diz, e o que a conta lê}; None: a ruim, ou a que não vale na luta nem no ofício (a da crônica)"""
    if not a or not a.get('boa'): return None
    q = N.TITULOS.get(a.get('tipo'))
    if a.get('tipo') == 'feito':
        import tabelas_dons as TD
        q = N.TITULO_FEITO.get(next((k for k, d in TD.FEITOS.items() if d['alcunha'].lower() == a['nome'].lower() or d['alcunha'][:1].upper() + d['alcunha'][1:] == a['nome']), None))
    x = _x_da_mata(a['nome']) if q == 'mata' else None
    if q == 'mata' and x is None: q = 'coragem'
    if q == 'tecnica':
        of = a.get('oficio'); return dict(faz=q, oficio=of, diz=f"+{N.TITULO_TECNICA} " + N.TITULO_OFICIO.get(of, N.TITULO_OFICIO[None]))
    if q == 'mata': return dict(faz=q, mata=list(x[0]), n=N.TITULO_DANO, x=x[1], diz=f"+{round(100 * N.TITULO_DANO)}% de dano contra {x[1]}; em troca, vão primeiro em quem leva o título")
    if q == 'armadilha': return dict(faz=q, diz=f'+{N.TITULO_ARMADILHA} para achar armadilha')
    if q == 'coragem': return dict(faz=q, diz=f'+{N.TITULO_CORAGEM} de coragem na luta')
    return None


def titulo(E, p):
    """(a alcunha que vale, o que ela faz) do personagem, ou (None, None): sem o marco, sem escolha, ou a alcunha escolhida já não é dele"""
    t = (p.get('marca') or {}).get('titulo') if isinstance(p, dict) else None
    if not isinstance(t, dict) or not vale(E): return None, None
    a = next((x for x in _alcunhas(p) if x['nome'] == t.get('nome')), None); e = efeito(a)
    return (a, e) if e else (None, None)


def reconhece(E, p):
    """a fraqueza: com um título em uso, é reconhecido. −2 em se esconder e em fugir, onde o nome já chegou"""
    a, e = titulo(E, p)
    if not e: return 0
    pid = next((k for k, q in E['gente'].items() if q is p), None) or estado.eu(E); aqui = estado.onde(E, pid) if pid else p.get('lugar')
    return N.TITULO_RECONHECE if a.get('onde') not in E['lugares'] or chegou(E, a['onde'], a.get('dia', 0), aqui) else 0


def tecnica(E, pid, oficio):
    """o +1 da alcunha de obra, nas obras do ofício que a deu (a do feito primeiro: na forja e no couro)"""
    _, e = titulo(E, E['gente'].get(pid)); return N.TITULO_TECNICA if e and e['faz'] == 'tecnica' and oficio in ((e['oficio'],) if e.get('oficio') else ('forja', 'couro')) else 0


def armadilha(E, pid):
    _, e = titulo(E, E['gente'].get(pid)); return N.TITULO_ARMADILHA if e and e['faz'] == 'armadilha' else 0


def na_luta(E, pid):
    """o que o título leva à luta (estado.lutador; a pessoas.ficha o copia): {'coragem': 2} ou {'mata': as chaves, 'n': o dano a mais}; None: nada"""
    a, e = titulo(E, E['gente'].get(pid))
    if not e or e['faz'] not in ('mata', 'coragem'): return None
    return dict(nome=a['nome'], coragem=N.TITULO_CORAGEM) if e['faz'] == 'coragem' else dict(nome=a['nome'], mata=e['mata'], n=e['n'])


def contra(f, e):
    """(luta.py) o lutador f tem o título que mata o que `e` é?"""
    ks = (f.get('titulo') or {}).get('mata')
    if not ks: return False
    import luta
    return e.get('bicho') in ks or e.get('povo') in ks or ('dragão' in ks and luta.tipo_alvo(e) == 'dragão')


def dano(a, e): return a['titulo']['n'] if contra(a, e) else 0.0


def _digita(s):
    """o nome da alcunha como a mão o escreve: sem acento, sem traço, sem o artigo da frente ("mata lobo", "ferreiro da unica")"""
    import re, tabelas_unicas as TU
    return re.sub(r'^(o|a|os|as) ', '', re.sub(r'[^a-z0-9]+', ' ', TU.sem_acento(s)).strip())


def troca(E, pid, nome):
    """`dons.py titulo NOME`: a alcunha que passa a valer (uma por vez; `nenhum` larga)"""
    import regiao
    if not vale(E): sys.exit('o título vale depois da entrada do Nome na Lâmina (`python3 etapa310.py entrada`)')
    p = E['gente'][pid]; boas = [(a, efeito(a)) for a in _alcunhas(p)]; boas = [(a, e) for a, e in boas if e]; larga = _digita(nome) in ('nenhum', 'nenhuma'); t = (p.get('marca') or {}).get('titulo') or {}
    a, e = next(((a, e) for a, e in boas if _digita(a['nome']) == _digita(nome)), (None, None))
    if not larga and not e:
        ruim = next((x for x in _alcunhas(p) if _digita(x['nome']) == _digita(nome)), None)
        sys.exit((f'"{ruim["nome"]}" não vale como título' + (': é alcunha ruim' if not ruim.get('boa') else ': o nome corre, mas não muda a luta nem o ofício') if ruim else f"{p['nome']} não tem a alcunha \"{nome}\"") + '. As que valem: ' + ('; '.join(f"{x['nome']} ({y['diz']})" for x, y in boas) or 'nenhuma ainda'))
    if larga and not t.get('nome'): sys.exit(f"{p['nome']} não usa título nenhum")
    if e and t.get('nome') == a['nome']: sys.exit(f"{a['nome']} já é o título que vale")
    if estado.fora(E, pid) or not regiao.povoado(E, p['lugar']): sys.exit('o título se troca num povoado, onde há quem o repita')
    if t.get('dia') is not None and _dia(E) - t['dia'] < N.TITULO_TROCA: sys.exit(f"troca-se uma vez a cada {N.TITULO_TROCA} dias: de novo, no Dia {t['dia'] + N.TITULO_TROCA}")
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.titulo', 'poe', dict(nome=None if larga else a['nome'], dia=_dia(E))]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} " + ('deixa o título' if larga else f"passa a ser chamado de {a['nome']}"))
    return f"{p['nome']} deixa o título: ninguém o reconhece por ele." if larga else f"O título que vale: {a['nome']}: {e['diz']}. O preço: {abs(N.TITULO_RECONHECE)} a menos em se esconder e em fugir onde o nome já chegou."


def linha_titulo(E, pid):
    """(o gancho do dons.linha) o título que vale, com o que dá e o que custa; ou, se nenhum vale, as alcunhas que podem valer. [] se não há alcunha que sirva"""
    if not vale(E): return []
    p = E['gente'][pid]; a, e = titulo(E, p)
    if e: return [f"TÍTULO: {a['nome']} ({e['diz']}; {abs(N.TITULO_RECONHECE)} a menos em se esconder e em fugir onde o nome já chegou)"]
    import regiao
    boas = [(x, efeito(x)) for x in _alcunhas(p)] if p.get('jogador') and not estado.fora(E, pid) and regiao.povoado(E, p['lugar']) else []; boas = [(x, y) for x, y in boas if y]      # (na estrada não se troca: a linha espera o povoado)
    return ['TÍTULO: nenhum vale agora. Pode valer: ' + '; '.join(f"{x['nome']} ({y['diz'].split(';')[0]})" for x, y in boas) + ' (`dons.py titulo NOME`, num povoado)'] if boas else []


# ==================== O BOATO DE GLÓRIA ====================
def _bo(E): x = _oc(E).get('boato'); return x if isinstance(x, dict) else {}


def _boato(E):
    """um boato por mês sobre UM dos feitos primeiros que ainda estão abertos no mundo: a pista com a fonte. Às vezes um rival também ouviu, e corre: no prazo, o dado diz se ele fez primeiro"""
    import dons, regiao
    eu = estado.eu(E); b = _bo(E); hoje = _dia(E)
    if b.get('k') and not b.get('fim'):
        if not dons.feito_aberto(E, b['k']): q = (dons.feitos_mundo(E).get(b['k']) or {}).get('quem') or 'fechou'; b = dict(b, fim=q, fim_dia=hoje, fim_onde=(E['gente'].get(q) or {}).get('lugar')); estado.aplica(E, 'rival', [['mundo', 'oculto', 'boato', 'poe', b]], texto='o boato deixou de ser boato')
        elif b.get('corre') and hoje >= b['ate']:
            k = b['corre']; ok = _vivo(E, k) and estado.sorte(E, f"boato|corre|{k}|{b['k']}").random() < N.BOATO_CONSEGUE; ef = dons.feito(E, k, b['k'], E['gente'][k]['lugar']) if ok else []
            b = dict(b, corre=None, **(dict(fim=k, fim_dia=hoje, fim_onde=E['gente'][k]['lugar']) if ef else {})); estado.aplica(E, 'rival', ef + [['mundo', 'oculto', 'boato', 'poe', b]], onde=E['gente'][k]['lugar'] if _vivo(E, k) else None, quem=[k] if _vivo(E, k) else [], texto=f"{_nome(E, k)} " + ('foi, e fez primeiro' if ef else 'foi atrás do boato e voltou de mãos vazias'))
    if not _vivo(E, eu): return
    if b.get('eu') != eu: estado.aplica(E, 'rival', [['mundo', 'oculto', 'boato', 'poe', dict(eu=eu, dia=hoje - N.BOATO_CADA + N.BOATO_PRIMEIRO)]], texto='o que se conta por aí'); return      # o personagem de hoje ainda não ouviu nenhum: o primeiro vem dali a uns dias
    if hoje - b['dia'] < N.BOATO_CADA or estado.fora(E, eu) or not regiao.povoado(E, E['gente'][eu]['lugar']): return
    ditos = b.get('ditos') or {}; abertos = [k for k in dons.feitos_vale(E) if k in N.BOATOS and dons.feito_aberto(E, k) and hoje - ditos.get(k, -10 ** 6) >= N.BOATO_DE_NOVO]; rs = estado.sorte(E, 'boato')
    if not abertos: return                                   # o que ele já ouviu só se conta de novo meses depois
    k = rs.choice(sorted(abertos)); novo = dict(eu=eu, dia=hoje, k=k, onde=E['gente'][eu]['lugar'], ditos={**ditos, k: hoje})
    if N.TITULO_FEITO.get(k) != 'tecnica' and rs.random() < N.BOATO_CORRE:
        import rivais
        sal = regiao.saltos(E, E['gente'][eu]['lugar']); casa = _da_casa(E); cs = [q for q in sorted(rivais.rivais(E)) if q not in casa and sal.get(E['gente'][q]['lugar'], 99) <= N.CARTA_LONGE and len(dons.feitos(E['gente'][q])) < dons.TD.FEITOS_POR_PESSOA]
        if cs: novo.update(corre=rs.choice(cs), ate=hoje + rs.randint(*N.BOATO_CORRE_DIAS)); novo['quem'] = novo['corre']
    estado.aplica(E, 'rival', [['mundo', 'oculto', 'boato', 'poe', novo]], onde=novo['onde'], quem=[eu], texto='um boato corre a taverna')


def diz_boato(E, sempre=False):
    """o boato deste mês, dito por alguém (na mesa, por uma semana; `sempre`: no `dons.py ver`). Se alguém fez primeiro, ele só o sabe quando a notícia chega: até lá, o boato segue como estava"""
    b = _bo(E)
    if not vale(E) or b.get('eu') != estado.eu(E) or b.get('k') not in N.BOATOS: return ''
    if b.get('fim'):
        if b['fim'] == b['eu'] or b['fim'] not in E['gente']: return ''
        s = _anda(E, b['fim_onde'], estado.onde(E, b['eu'])) if b.get('fim_onde') in E['lugares'] else 0; d = _dia(E) - b.get('fim_dia', 0)
        if s is not None and d >= s: return N.BOATO_FECHOU.format(nome=_nome(E, b['fim'])) if sempre or d - s <= N.BOATO_MESA else ''
    if _dia(E) - b['dia'] > N.BOATO_MESA and not sempre: return ''
    quem, t = N.BOATOS[b['k']]; return f"{quem} {t}" + (' ' + N.BOATO_RIVAL.format(nome=_nome(E, b['quem'])) if b.get('quem') and (b.get('corre') or b.get('fim')) else '')


# ==================== O ORGULHO DA OBRA ====================
def _org(p): x = (p.get('marca') or {}).get('orgulho'); return x if isinstance(x, dict) else {}


_DA_PARTE = dict(materia='da MATÉRIA', processo='do PROCESSO', tecnica='da TÉCNICA', acaso='do ACASO', paciencia='da PACIÊNCIA')


def orgulho(E, pid, it, r, x, ef, ref=None, partes=None):
    """(o gancho do oficio.py, no fim da obra) O ORGULHO: a primeira peça da vida em cada categoria (da Rara para cima) dá pontos que ficam, no atributo da parte que saiu melhor no dado; cada
    obra-prima, um (até cinco). Vinte na vida. Põe os efeitos em ef e devolve a frase da mesa ('' se não é o caso). `r`: o dado da obra; `x`: o que saiu (a obra-prima); `ref`: a peça
    que o reforço gastou (o orgulho dela passa à nova); `partes`: as quatro, com os atributos (a obra de um dado só, do amuleto e do foco, não as tem: vale o atributo do dado)"""
    p = E['gente'][pid]
    if not p.get('jogador') or not vale(E) or it.get('tipo') not in _PECA: return ''
    o = _org(p); pecas = {k: [list(y) for y in v] for k, v in (o.get('pecas') or {}).items()}; cats = list(o.get('cats') or []); primas = o.get('primas') or 0; tot = o.get('total') or 0; iid = f"i{E['itens']['seq'] + 1:04d}"; mudou = False; txt = ''
    if ref and ref in pecas: pecas[iid] = pecas.pop(ref); mudou = True
    prim = it['cat'] in N.ORGULHO and it['cat'] not in cats and not any(y.get('feito_por') == pid and y['cat'] == it['cat'] and y.get('tipo') in _PECA for y in E['itens']['itens'].values())
    if prim: cats.append(it['cat']); mudou = True
    prima = bool(x.get('sobe') or x.get('mais_efeito')) and primas < N.ORGULHO_PRIMAS; n = min(N.ORGULHO_TETO - tot, (N.ORGULHO[it['cat']] if prim else 0) + (N.ORGULHO_PRIMA if prima else 0))
    q, at = _atributo(p, r, partes) if n > 0 else (None, None)
    if at:
        n = min(n, _teto_at() - p['atributos'][at]); tot += n; primas += bool(prima); mudou = True; pecas[iid] = pecas.get(iid, []) + [[at, n]]; ef.append(['pessoa', pid, f'atributos.{at}', 'orgulho', n])
        c = _CATS[T.CATS[it['cat']]]; abre = f"A primeira {c} da sua vida" + (', e obra-prima' if prima else '') if prim else f"Obra-prima ({primas} de {N.ORGULHO_PRIMAS} que contam)"
        txt = f"{abre}. " + (f"O melhor dado foi o {_DA_PARTE.get(q, q)}: " if q else '') + f"{at} +{n} (o ORGULHO: {tot} de {N.ORGULHO_TETO})." + (' É a peça que o fez: vendida' if prim else ' Vendida') + (' em leilão' if it['cat'] > M.PECA_LOJA_ATE else ' na loja ou em leilão') + ', o ponto vai com ela; em uso, guardada ou dada, fica.'      # (do Épico para cima, a loja não compra)
    if mudou: ef.append(['pessoa', pid, 'marca.orgulho', 'poe', dict(pecas=pecas, cats=sorted(cats), primas=primas, total=tot)])
    return txt


def _teto_at(): import tabelas_dons as TD; return TD.TETO_ATRIBUTO


def _atributo(p, r, partes=None):
    """(a parte, o atributo) que leva o ponto: da parte que saiu melhor no dado (empatou: a de soma maior; pela soma sozinha, a matéria Rara ganharia sempre), o menor dos dois atributos dela
    (o que ela treina), se ainda sobe; senão o outro; senão a parte seguinte"""
    cabe = lambda a: a in p['atributos'] and p['atributos'][a] < _teto_at()
    if not isinstance(r.get('partes'), list): return None, r.get('atributo') if cabe(r.get('atributo')) else None
    at = {q['parte']: [a[0] for a in sorted(q['atributos'], key=lambda t: t[1])] for q in partes or []}
    for q in sorted(r['partes'], key=lambda y: (-sum(y.get('dado') or [0]), -y['soma'])):
        a = next((a for a in at.get(q['parte'], []) if cabe(a)), None)
        if a: return q['parte'], a
    return None, None


def vendida(E, pid, iid, ef):
    """(o gancho do mercado.vender_peca, e o do leilão, unica_gente._leilao) o orgulho vai embora com a peça vendida. Põe os efeitos em ef e devolve a frase ('' se a peça não guardava nada)"""
    p = E['gente'][pid]; o = _org(p); L = (o.get('pecas') or {}).get(iid)
    if not L or not vale(E): return ''
    tira = {}                                                # (nunca abaixo de 1: o atributo que caiu por outra causa não trava a venda)
    for at, n in L: tira[at] = min(tira.get(at, 0) + n, max(0, p['atributos'][at] - 1))
    ef += [['pessoa', pid, f'atributos.{at}', 'orgulho', -n] for at, n in tira.items() if n]
    ef.append(['pessoa', pid, 'marca.orgulho', 'poe', dict(o, pecas={k: v for k, v in o['pecas'].items() if k != iid})])
    return 'O orgulho foi com ela: ' + (', '.join(f"{at} −{n}" for at, n in tira.items() if n) or 'nada mais havia dele') + '.'


def voce(E):
    """a linha do ORGULHO (em "Você"): quanto já tem; e, no povoado, qual peça ainda na mão dele o leva embora se for à loja"""
    eu = estado.eu(E)
    if not vale(E) or not _vivo(E, eu): return []
    o = _org(E['gente'][eu])
    if not o.get('total'): return []
    import regiao
    I = E['itens']['itens']; tem = sum(n for L in (o.get('pecas') or {}).values() for _, n in L); loja = not estado.fora(E, eu) and regiao.povoado(E, E['gente'][eu]['lugar']); meus = [f"{I[i]['nome']} ({i}): {', '.join(f'{a} +{n}' for a, n in L)}" for i, L in (o.get('pecas') or {}).items() if (I.get(i) or {}).get('dono') == eu and I[i]['cat'] <= M.PECA_LOJA_ATE] if loja else []
    return [f"ORGULHO: +{tem} de {N.ORGULHO_TETO}" + (f" (na vida já ganhou {o['total']})" if tem != o['total'] else '') + (' · vai embora se a loja comprar: ' + '; '.join(meus[:3]) if meus else '')]


# ==================== A MESA ====================
def _linhas(E, eu, tudo=False):
    """[(o dia, o texto)] do que as peças dele fizeram e a notícia já trouxe até onde ele está (`tudo`: sem olhar a notícia nem o prazo)"""
    import dons, noticias, regiao
    hoje = _dia(E); aqui = noticias.origem(E, estado.onde(E, eu)) if eu else None; sal = regiao.saltos(E, aqui) if aqui else {}; out = []; I = E['itens']['itens']; G = E['gente']
    def sabe(x, dias):
        if tudo: return True
        s = sal.get(noticias.origem(E, x.get('onde'))); return s is not None and x['dia'] + s <= hoje and hoje - x['dia'] <= dias + s
    for iid, r in (_oc(E).get('lamina') or {}).items():
        it = I.get(iid)
        if not isinstance(r, dict) or not isinstance(it, dict) or it.get('tipo') not in _USO or (dons.calado(E, it.get('feito_por')) and not tudo): continue
        nm = diz_peca(E, it, eu); minha = it.get('feito_por') == eu
        if r.get('dia') and r.get('quem') in G and r.get('como') in ('comprada', 'dada', 'tomada') and r['quem'] != eu and sabe(r, N.COMPRA_RECENTE):
            q = G[r['quem']]; quem = f"{q['nome']} ({_papel(q)}, nível {q['nivel']})"
            como = {'comprada': f"comprou {estado.em(E, r['onde'])}", 'dada': 'recebeu de ' + ('você' if r.get('de', eu) == eu else _nome(E, r['de'])), 'tomada': 'tomou do bando da estrada'}[r['como']]
            out.append((r['dia'], f"Dia {r['dia']}: {quem} {como} {diz_peca(E, it, eu, cat=True)}." + diz_muda(r)))
        for x in r.get('feitos') or []:
            if sabe(x, N.FEITO_RECENTE): out.append((x['dia'], f"Dia {x['dia']}: {_nome(E, x['quem'])} {x['txt']}, com {nm}." + (f" Dizem o seu nome {estado.em(E, noticias.origem(E, x['onde']) or aqui)}." if minha and x.get('que') != 'ronda' and x['quem'] != eu else '')))
        for c in ('perdeu', 'caiu'):
            x = r.get(c)
            if isinstance(x, dict) and sabe(x, N.COMPRA_RECENTE): out.append((x['dia'], f"Dia {x['dia']}: {_nome(E, x['quem'])} {x['txt']}." + (f" {_mai(nm)} ficou lá." if c == 'caiu' and it.get('onde') == x['onde'] else '')))
        x = r.get('some')
        if not tudo and _sabe(E, r) == 'visto': out += [(r['visto'], f"Dia {r['visto']}: um salteador {estado.de(E, r['bando'])} levava {nm}.")] if hoje - r['visto'] <= N.COMPRA_RECENTE else []      # (viu com os olhos dele: não espera a notícia)
        elif isinstance(x, dict) and r.get('bando') and sabe(x, N.COMPRA_RECENTE): out.append((x['dia'], f"Dia {x['dia']}: {nm} sumiu " + (f"de {_nome(E, x['de'])}, {estado.em(E, x['onde'])}" if x.get('de') else f"da prateleira {estado.de(E, x['onde'])}") + ('. Ninguém sabe quem levou.' if tudo or not _sabe(E, r) else f". Está com o bando {estado.de(E, r['bando'])}.")))
    return sorted(out, key=lambda y: -y[0])


_DE_OUTRO = (' ficou com o corpo de ', ' vendida no leilão da capital a ')      # o que a história diz da peça que passou de uma mão a outra longe dele: do dono novo, só a notícia fala
def _alheias(E, eu, tudo=False):
    """as peças dele na mão de gente viva: [(a peça, quem, quantos feitos, está aqui?)]; as de quem está aqui primeiro, depois as de feito, depois as melhores. Só as que ele sabe onde
    andam: quem a leva está aqui, ou foi ele que a pôs naquela mão (a encomenda, o presente), ou a notícia da compra ou de um feito DESTE dono já chegou (`tudo`: todas)"""
    import noticias, regiao
    lid = estado.onde(E, eu) if eu else None; aqui = noticias.origem(E, lid) if lid else None; sal = regiao.saltos(E, aqui) if aqui else {}; L = []
    for it in obras(E):
        k = it.get('dono')
        if not k or k == eu or not _vivo(E, k) or mestre(E, k): continue
        r = _rec(E, it['id']); perto = E['gente'][k].get('lugar') == lid and not estado.fora(E, k)
        deu = it.get('feito_por') == eu and (r.get('quem') == k if r.get('como') == 'dada' else not r.get('como') and not any(y in h for h in it.get('historia') or [] for y in _DE_OUTRO))      # foi ele que a pôs nesta mão
        if tudo or perto or deu or any((s := sal.get(noticias.origem(E, o))) is not None and d + s <= _dia(E) for d, o in
                             ([(r['dia'], r.get('onde'))] if r.get('como') in ('comprada', 'dada', 'tomada') and r.get('quem') == k else []) + [(x['dia'], x.get('onde')) for x in r.get('feitos') or [] if x['quem'] == k]): L.append((it, k, r.get('n') or 0, perto))
    return sorted(L, key=lambda z: (not z[3], -z[2], -z[0]['cat'], z[0]['nome'], z[0]['id']))


def _une(L): return ', '.join(L[:-1]) + (' e ' if len(L) > 1 else '') + L[-1] if L else ''


def _diz_alheias(E, eu, al, ate=3):
    """"Em mão alheia (14). Aqui: Celão (2 feitos), com a sua alabarda; Sebastião, com a alabarda de Ferord": quem está no lugar, que se encontra na cena; se ninguém está, a de mais feito"""
    D = {}
    for it, k, n, perto in al: D.setdefault((k, perto), []).append((it, n))
    G = [x for x in D.items() if x[0][1]] or list(D.items())[:1]; P = []
    for (k, _), L in G[:ate]:
        n = sum(x[1] for x in L); td = [diz_peca(E, it, eu) for it, _ in L]; ds = [d + (f' ({td.count(d)})' if td.count(d) > 1 else '') for d in dict.fromkeys(td)]; P.append(_nome(E, k) + (f" ({estado.tantos(n, 'feito')})" if n else '') + ', com ' + _une(ds[:3]) + (f" (e mais {len(ds) - 3})" if len(ds) > 3 else ''))
    resto = len(D) - min(len(G), ate)
    return f"Em mão alheia ({len(al)})" + ('. Aqui: ' if al[0][3] else ': ') + '; '.join(P) + (f". Com mais {estado.tantos(resto, 'pessoa')}: `nome_lamina.py`" if resto else '')


def mesa(E):
    """SUAS PEÇAS NO MUNDO: até três linhas, só o que a notícia já trouxe até onde ele está. E, quando há, o boato do mês"""
    eu = estado.eu(E)
    if not vale(E) or not _vivo(E, eu): return []
    out = []
    if not estado.fora(E, eu):
        al = _alheias(E, eu); L = [t for _, t in _linhas(E, eu)[:N.MESA_LINHAS - (1 if al else 0)]]
        if al: L.append(_diz_alheias(E, eu, al))
        if L: out += ['**SUAS PEÇAS NO MUNDO**'] + ['- ' + t for t in L]
    b = diz_boato(E)
    return out + ([f'**O que se conta:** {b}'] if b else [])


def so_mestre(E):
    if not vale(E): return []
    L = [f"{E['itens']['itens'][i]['nome']} ({i}) está com o bando {estado.de(E, r['bando'])}" for i, r in _com_bando(E)]; b = _bo(E)
    if b.get('corre'): L.append(f"{_nome(E, b['corre'])} corre atrás do boato até o Dia {b['ate']}")
    return ['as peças dele: ' + '; '.join(L)] if L else []


def livro(E, tudo=False):
    eu = estado.eu(E); L = [('- ' + t) for _, t in _linhas(E, eu, tudo)]
    al = [f"- {diz_peca(E, it, eu, cat=True)} [{it['id']}]: com {_nome(E, k)} ({_papel(E['gente'][k])}, {estado.em(E, E['gente'][k]['lugar'])})" + (f"; {estado.tantos(n, 'feito')}" if n else '') + ('' if it.get('uso') else '; guardad' + _partes_nome(E, it)[0]) for it, k, n, _ in _alheias(E, eu, tudo)]
    corpo = (['O QUE FIZERAM'] + L if L else []) + (['NA MÃO DE QUEM'] + al if al else []) + (so_mestre(E) if tudo else [])
    return '\n'.join((['SÓ O MESTRE (também o que a notícia ainda não trouxe)'] if tudo else []) + corpo) if corpo else 'nada chegou aqui, ainda, das suas peças que andam pelo mundo.'


# ==================== A ENTRADA ====================
def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)]: só o marco. Nada nasce, nada muda de mão no dia: a primeira compra vem com a semana"""
    return [('entrada', [['mundo', 'oculto', MARCO, 'poe', _dia(E)]], 'a entrada do Nome na Lâmina: as peças dele passam a ganhar dono, os feitos levam o nome de quem forjou, a alcunha vale, e a primeira de cada categoria fica no corpo', None)]


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a_ = sys.argv[1:]
    if a_ and a_[0] not in ('mestre',): print(__doc__); sys.exit()
    E_ = estado.carrega(); print(livro(E_, tudo=bool(a_)))
