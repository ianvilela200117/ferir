"""casos.py — MOTOR 10, A ETAPA DA VARIEDADE, área 15, parte 3: OS CASOS, A MARCA DO MESTRE, QUEM PAGA (os números e o público: tabelas_casos.py; a verdade: tabelas_segredo.TRAMAS).      (variedade)
Não está em ganchos.MODULOS: quem o importa e chama é tramas.py (como alma.py faz com lacos_var.py e boca.py). Os PONTOS dele, ele mesmo pendura, aqui no fim.

O CASO anda em cinco passos: o sinal (uma pista) · o rastro (duas) · a virada (três, de fontes diferentes, ou o palpite certo) · a conta (dois ou três rumos, 28 dias) · o fim (o rumo, ou o "sem você").
O SAVE: mundo.oculto['tramas/caso/K'] = {passo, p: {N: [dia, como]}, desde, ult, disse, rumo, fim, ...} (passo 0: dorme) · 'tramas/marca/PID' = {v, p, ult, fim, ...} · 'tramas/atras/PID' = {de, desde, paga, n}
  'tramas/caiu/PID' = como caiu quem alguém pagava · 'tramas/sabem' = {degrau: 0..3} · 'tramas/fez' = {gatilho: [dia, como]}, só o que algum caso pergunta · 'tramas/casos' = os dias da última pista, da última virada
  'tramas/preco', 'tramas/torto', 'tramas/somem', 'tramas/pesos' = o que um rumo deixou correndo. O texto que ele leu está no caderno: caso/K@N.
O GATILHO é texto (tabelas_casos.CASOS e o arquivo do Mestre): `tipo:arg`, com `&` (os dois) e `|` (um basta). O de gente morta, ou de coisa que o mundo não tem, é falso, e o caso se vira com os outros.

O QUE tramas.py CHAMA: virada(E) · mesa(E) · voce(E) · retomar(E) · so_mestre(E) · efeitos_entrada(E) · COMANDOS {nome: (fn(E, eu, a), uso)} · ver(E, eu, K ou None) · mestre(E, K ou None)
O QUE AS OUTRAS ÁREAS LEEM: atras(E, pid) → None ou {'de', 'paga', 'n'} · marca_vista(E, fonte) → era a primeira? · acesos(E) · do_lugar(E, lid) · tem_fim(E, K) · contrato(E, pid) (o que ele aceitou de quem paga)"""
import re, sys
import estado, ganchos as G, caderno, fila, noticias
import tabelas_casos as T, tabelas_segredo as TS, tabelas_mundo as M

S_ = TS.TRAMAS; R = T.RITMO; CT = ('caso', 'OS CASOS')
if CT not in caderno.CAPITULOS: caderno.CAPITULOS.append(CT)


# ---------- o de sempre ----------
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _hoje(E): return E['relogio']['dia']
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _p(E, k): return E['gente'].get(k) or {}
def _vivo(E, k): return isinstance(k, str) and _p(E, k).get('estado') == 'vivo'
def _nm(E, k): return _p(E, k).get('nome', k)
def _eu(E): k = estado.eu(E); return k if k and _vivo(E, k) else None
def _nao(t): sys.exit(f'{t} Nada mudou.')
def _s(n, um, mais=None): return f'{n} {um if n == 1 else mais or um + "s"}'
def _r(E, *k): return estado.sorte(E, 'tramas|' + '|'.join(map(str, k)))
def _rf(E, *k): return estado.sorte_fixa(E, 'tramas|' + '|'.join(map(str, k)))
def _ap(E, ef, texto, tipo='variedade', onde=None, quem=()):
    if ef: estado.aplica(E, tipo, ef, onde=onde if onde in E['lugares'] else None, quem=[q for q in quem if q in E['gente']], texto=texto)
def _ap_s(E, ef, texto): _ap(E, ef, '(segredo do Mestre) ' + texto, tipo='mestre')
def _relogio(E): return _oc(E).get('tramas/casos') or {}
def _rel_ef(**k): return [_poe(f'tramas/casos.{c}', v) for c, v in k.items()]
def _lugar(E, pid): x = estado.onde(E, pid); return noticias.origem(E, x) or x
def _perto(E, a, b):
    """estradas entre dois lugares; o ermo e a masmorra contam pelo povoado de onde se sai para eles"""
    import regiao
    if a not in E['lugares'] or b not in E['lugares']: return 99
    a, b = noticias.origem(E, a) or a, noticias.origem(E, b) or b; return 0 if a == b else regiao.saltos(E, a, so_abertas=False).get(b, 99)
def _em(E, lid): return estado.em(E, lid) if lid in E['lugares'] else 'num lugar que você não conhece'
def _tramas(): return sys.modules.get('tramas')


# ---------- o ritmo da área (a chave é uma só, das três partes: tramas/ritmo) ----------
def _ritmo(E): return _oc(E).get('tramas/ritmo') or {}
def _calmo(E):
    """o dia aceita uma consequência que ele não provocou? Não com 5 perguntas abertas, nem no dia de luta, de carta de reino, de obra entregue, nem com ele caído"""
    import caixa, diretor; eu = _eu(E)
    if not eu or len(caixa.abertos(E)) >= fila.CAIXA or len((E.get('turno') or {}).get('perguntas') or []) >= 5 or diretor.caiu(E, eu) or estado.luta_aberta(E): return False
    if max((_p(E, eu).get('marca') or {}).get('luta_dia') or 0, _relogio(E).get('obra') or 0) >= _hoje(E) - 1: return False      # a virada julga o dia que acabou
    R12 = sys.modules.get('reinos'); return not (R12 and R12.saiu_sinal(E))
def _cabe(E): return _ritmo(E).get('dia') != _hoje(E) and _calmo(E)      # uma consequência por dia, contada com as outras partes da área
def _cabe_caixa(E): x = _ritmo(E).get('caixa'); return _cabe(E) and (x is None or _hoje(E) - x >= 7)
def _dia_ef(E, caixa=False): return [_poe('tramas/ritmo.dia', _hoje(E))] + ([_poe('tramas/ritmo.caixa', _hoje(E))] if caixa else [])


# ---------- os casos: o registro ----------
def existe(K, E): return T.CASOS[K]['onde'] in E['lugares']
def caso(E, K): return _oc(E).get(f'tramas/caso/{K}')
def acesos(E): return [K for K in T.CASOS if (c := caso(E, K)) and 1 <= c['passo'] <= 4]      # os que estão acordados agora
def do_lugar(E, lid): return next((K for K in acesos(E) if T.CASOS[K]['onde'] == lid), None)
def tem_fim(E, K): c = caso(E, K); return (c or {}).get('fim')
def _grava(K, c): return _poe(f'tramas/caso/{K}', c)
def _firmes(c): return [n for n, x in c['p'].items() if x[1] != 'dizem']      # as pistas que servem para dizer e para juntar
def _gat(K, n): return T.CASOS[K]['p1'] if int(n) == 1 else S_['GATILHOS'][K][int(n) - 2]
def _faltam(c): return [n for n in ('1', '2', '3', '4') if n not in c['p']]


def oficina(E):
    """de quem é a forja da rua de baixo: um ferreiro do Vale que já fechou uma Épica, sempre o mesmo; sem nenhum, o da praça"""
    L = sorted({it['feito_por'] for it in E['itens']['itens'].values() if it.get('cat', 0) >= 3 and it.get('feito_por') and _vivo(E, it['feito_por']) and _p(E, it['feito_por']).get('lugar') == 'vale_do_corvo'})
    L2 = [k for k in L if not _p(E, k).get('jogador')]
    return _rf(E, 'of').choice(L2) if L2 else L[0] if L else 'simao'
def _of(E, txt): return txt.replace('{OF}', 'a sua mesmo' if _p(E, oficina(E)).get('jogador') else 'a de ' + _nm(E, oficina(E)))
def _texto(E, K, n): return _of(E, _mpista(n)[2] if K == 'marca' else S_['TEXTOS'][K]['p'][int(n) - 1])


# ---------- os gatilhos ----------
NA_HORA = ('lugar', 'olha', 'fala', 'papel', 'mostra', 'ouve', 'obra', 'essencia', 'missao', 'sangue')      # o que se fez, e fica escrito em tramas/fez; o resto se lê do mundo
VIU = ('lugar', 'olha', 'chefe', 'item', 'obra', 'essencia', 'toque', 'fim', 'marca')
JEITO = {'enganar': 'enganado', 'curar': 'curado', 'aliar': 'aliado', 'matar': 'morto'}


def _atomos(x): return [a for alt in (x or '').split('|') for a in alt.split('&') if a]
def _voc():
    """tudo o que algum caso pergunta (o que ninguém pergunta não se escreve no save)"""
    if not _VOC:
        X = [y for c in T.CASOS.values() for y in (c['acende'], c['p1'])] + [y for L in S_['GATILHOS'].values() for y in L] + [r['pede'] for L in S_['RUMOS'].values() for r in L] + list(S_['FINS_PEDE'].values())
        X += [y for v in S_['MARCA'].values() for y in [v['porta']] + [q[1] for q in v['pistas']]] + [x[2] for x in S_['MARCA_SEM'].values()]
        _VOC.update(a for x in X for a in _atomos(x) if a.split(':')[0] in NA_HORA)
        _VOC.update(f'sangue:{a[5:]}' for x in X for a in _atomos(x) if a.startswith('ouve:'))
    return _VOC
_VOC = set()


def fez_ef(E, *toks, como=None):
    """o efeito que escreve o que ele fez (só o que algum caso pergunta, e uma vez por dia); `mostra` leva o caso: 'mostra:PID/K'"""
    F = _oc(E).get('tramas/fez') or {}; d = _hoje(E); N = {}
    for t in toks:
        c = como or ('viu' if t.split(':')[0] in VIU else 'soube'); v = F.get(t)
        if t.split('/')[0] in _voc() and not (v and v[0] == d and (v[1] == c or c == 'dizem')): N[t] = [d, c]
    return [_poe('tramas/fez', {**F, **N})] if N else []


def _chefe(E, k): return _oc(E).get(f'chefe/{k}')
def _tem_essencia(E, eu, e):
    import essencias
    return any(e == x[0] for it in E['itens']['itens'].values() if it.get('dono') == eu for x in essencias.da_peca(it))
def _item(E, nome):
    m = _oc(E).get('singular/abre')      # a chave da Única que abre (área 2): o id da peça, ou quem a tem fora do Livro
    return S_['ITENS'].get(nome) or (m if isinstance(m, str) else (m or {}).get('item') if isinstance(m, dict) else None)


def _um(E, eu, a, K=None, desde=0):
    """um gatilho só: como ele soube ('viu', 'soube', 'dizem'), ou None"""
    k, _, x = a.partition(':'); lid = None; oc = _oc(E); p = _p(E, eu); c = 'viu' if k in VIU else 'soube'
    f = (oc.get('tramas/fez') or {}).get(a + (f'/{K}' if k == 'mostra' else '')); f = f[1] if f and f[0] >= desde else None
    if k == 'obra': return next((v[1] for t, v in (oc.get('tramas/fez') or {}).items() if t.startswith('obra:') and int(t[5:]) >= int(x) and v[0] >= desde), None)
    if k in ('fala', 'papel') and not f:                    # a conversa da alma (área 14) também é conversa
        for q, v in (oc.get('alma/conv') or {}).items():
            if v[1] >= desde and v[1] > 0 and (q == x if k == 'fala' else f"{_p(E, q).get('papel')}@{_p(E, q).get('lugar')}" == x): return c
    if k == 'lugar': return c if f or estado.onde(E, eu) == x else None
    if k == 'essencia': e, _, lid = x.partition('@'); return c if f or estado.onde(E, eu) == lid and _tem_essencia(E, eu, e) else None
    if k in NA_HORA: return f
    if k == 'chefe':
        h = _chefe(E, x)
        if not isinstance(h, dict): return None
        return c if caderno.sabe(p, f'chefe/{x}') or h.get('viu') else 'soube' if h.get('sinal') or any(x in (n.get('tags') or []) and _lugar(E, eu) in n.get('chegou', {}) for n in (E['mundo'].get('noticias') or {}).values()) else None
    if k == 'fim': q, _, j = x.partition(':'); h = _chefe(E, q) or {}; e = h.get('estado'); return c if e in JEITO.values() and (not j or e == JEITO.get(j)) else None
    if k == 'pagina': return c if caderno.sabe(p, x) else None
    if k == 'item': i = _item(E, x); return c if i and (E['itens']['itens'].get(i) or {}).get('dono') == eu else None
    if k == 'dragao': return c if x in E['lugares'] and not isinstance(E['lugares'][x].get('dragao'), dict) else None
    if k == 'frente': q, _, n = x.partition('>'); h = (E['mundo'].get('frentes') or {}).get(q); return c if h and h['passo'] > int(n) else None
    if k == 'noticia': return c if any(x in (n.get('tags') or []) and _lugar(E, eu) in n.get('chegou', {}) for n in (E['mundo'].get('noticias') or {}).values()) else None
    if k == 'estacao': return c if estado.estacao(E) == x else None
    if k == 'dia': return c if _hoje(E) >= int(x) else None
    if k == 'caso': return c if any(tem_fim(E, q) for q in (T.CASOS if x == '*' else [x])) else None
    if k == 'morte': return c if x in E['gente'] and not _vivo(E, x) else None
    if k == 'toque': return c if len((p.get('marca') or {}).get('toques') or []) >= int(x) else None
    if k == 'marca': return c if (_mrec(E, eu) or {}).get('primeira') else None
    if a == 'batida': return c if (_mrec(E, eu) or {}).get('batida') else None
    if a == 'escolha': return c if (_mrec(E, eu) or {}).get('quer') else None
    return None


def como(E, eu, expr, K=None, desde=0):
    """o gatilho inteiro: o melhor `como` entre os que bastam ('' vale sempre), ou None"""
    if not expr: return 'soube'
    out = []
    for alt in expr.split('|'):
        L = [_um(E, eu, a, K, desde) for a in alt.split('&')]
        if all(L): out.append('dizem' if 'dizem' in L else 'viu' if 'viu' in L else 'soube')
    return min(out, key=('viu', 'soube', 'dizem').index) if out else None


def alcanca(E, expr):
    """ainda dá para isto acontecer? (a pessoa vive, o lugar e o bicho existem): o que não dá mais, a rua traz"""
    def um(a):
        k, _, x = a.partition(':')
        if k in ('fala', 'mostra', 'ouve'): return _vivo(E, x)
        if k == 'papel': q, _, l = x.partition('@'); return any(g.get('estado') == 'vivo' and g.get('papel') == q and g.get('lugar') == l for g in E['gente'].values())
        if k in ('lugar', 'olha', 'dragao'): return x in E['lugares']
        if k == 'essencia': return x.partition('@')[2] in E['lugares']
        if k == 'chefe': return isinstance(_chefe(E, x), dict)
        if k == 'fim': q, _, j = x.partition(':'); h = _chefe(E, q); return isinstance(h, dict) and (h.get('estado') in (None, 'vivo') or not j or h['estado'] == JEITO.get(j))
        if k in ('frente', 'noticia'): return x.partition('>')[0] in (E['mundo'].get('frentes') or {})
        if k == 'estacao': return estado.estacao(E) == x or estado.estacao(dict(E, relogio=dict(E['relogio'], dia=_hoje(E) + R['rua']))) == x      # a que ainda demora mais de um mês, a rua não espera
        if k == 'dia': return int(x) - _hoje(E) <= R['rua']
        return True
    return not expr or any(all(um(a) for a in alt.split('&')) for alt in expr.split('|'))


# ---------- a pista ----------
def _pode_pista(E): x = _relogio(E).get('pista'); return x is None or _hoje(E) - x >= R['pista']
def _da_pista(E, eu, K, n, cm, ja=()):
    """os efeitos de uma pista que chega: a página do caderno e o registro. De graça para quem já a tem"""
    c = dict(caso(E, K)); c['p'] = dict(c['p'], **{str(n): [_hoje(E), cm]}); c['ult'] = _hoje(E)
    c['passo'] = min(3, max(c['passo'], len(c['p']))) if c['passo'] < 4 else c['passo']
    return [_grava(K, c)] + caderno.aprende(E, eu, f'caso/{K}@{n}', _texto(E, K, n))
def _diz_pista(E, K, n, cm): return f"{'Dizem, e você ainda não conferiu' if cm == 'dizem' else 'Uma pista'} ({T.CASOS[K]['nome']}): {_texto(E, K, n)}"
def solta(E, eu, K, n, cm, livre=False):
    """a pista chega (um evento). `livre`: não gasta a da semana (o rumo de outro caso que a abriu). Devolve as linhas"""
    c = caso(E, K); n = str(n)
    if not c or c['passo'] == 0 or n in c['p'] and (c['p'][n][1] != 'dizem' or cm == 'dizem') or c['passo'] == 5: return []
    novo = n not in c['p']; ef = _da_pista(E, eu, K, n, cm)
    if not novo: ef[0][4]['ult'] = c['ult']
    _ap(E, ef + (_rel_ef(pista=_hoje(E)) if novo and not livre else []), f"{_nm(E, eu)} {'fica com uma pista' if novo else 'confere uma pista'}: {T.CASOS[K]['nome']}", quem=[eu], onde=estado.onde(E, eu))
    return [_diz_pista(E, K, n, cm) if novo else f"Conferido ({T.CASOS[K]['nome']}): era mesmo assim. A pista {n} já serve para dizer."] + _confere(E, eu, K)


def tenta(E, eu):
    """o que ele acabou de fazer abre alguma pista? Uma por semana, contadas todas: a que não coube fica feita, e chega na semana que vem. Devolve as linhas"""
    L = []; C = []; d = _hoje(E)
    if not eu: return L
    for K in acesos(E):
        c = caso(E, K)
        if c['passo'] > 3: continue
        for n in [x for x, v in c['p'].items() if v[1] == 'dizem']:
            cm = como(E, eu, _gat(K, n), K, c['desde'])
            if cm and cm != 'dizem': L += solta(E, eu, K, n, cm)
        c = caso(E, K); trava = (c.get('trava') or 0) > d and len(c['p']) >= 2
        for n in _faltam(c):
            cm = None if trava else como(E, eu, _gat(K, n), K, c['desde'])
            if cm: C.append((cm == 'dizem', c['ult'], K, n, cm))
    for v, n in _mfaltam(E, eu):
        cm = como(E, eu, _mpista(f'{v}.{n}')[1], 'marca')
        if cm: C.append((cm == 'dizem', _mrec(E, eu).get('ultp') or 0, 'marca', f'{v}.{n}', cm))
    if C and _pode_pista(E):
        _, _, K, n, cm = min(C)
        L += _msolta(E, eu, n, cm) if K == 'marca' else solta(E, eu, K, n, cm)
    return L


# ---------- a virada, e o fim ----------
def _confere(E, eu, K):
    """com três pistas a verdade sai (uma virada a cada 28 dias: a outra espera)"""
    c = caso(E, K); x = _relogio(E).get('virada')
    if c['passo'] > 3 or len(c['p']) < 3 or x is not None and _hoje(E) - x < R['virada']: return []
    return _vira(E, eu, K)
def _vira(E, eu, K, mais=()):
    c = dict(caso(E, K), passo=4, conta=_hoje(E) + R['conta']); c.update(dict(mais)); t = _of(E, S_['TEXTOS'][K]['virada'])
    _ap(E, [_grava(K, c)] + _rel_ef(virada=_hoje(E)) + caderno.aprende(E, eu, f'caso/{K}@v', t), f"{_nm(E, eu)} entende o que houve: {T.CASOS[K]['nome']}", quem=[eu], onde=estado.onde(E, eu))
    return [f"A VIRADA ({T.CASOS[K]['nome']}): {t}", f"O que fazer, até o Dia {c['conta']}:"] + _rumos(E, eu, K)


def _faz_de(x): return [f.split(':') for f in x]
def metade(faz, cedo=True):
    """o que o rumo cobra de quem disse certo antes: à metade, para baixo, a prata que sai, os blocos, os dias fora, o preço, o feitiço torto e a mágoa; de quem ia e não voltava, o último não vai; a dívida, a comida e as semanas de um peso, também. (A tela escreve o número já à metade, com o que seria ao lado: `_conta_do_rumo`)"""
    if not cedo: return list(faz)
    out = []; vao = [f for f in faz if f.startswith('some:') and f.endswith(':0')]
    for f in faz:
        x = f.split(':')
        if f in vao[-1:]: continue
        if x[0] in ('some', 'torto') and x[-1] != '0' or x[0] in ('tarefa', 'no', 'comida', 'peso', 'gasta') or x[0] == 'preco' or x[0] == 'prata' and x[1] == 'eu': x[-1] = str(int(x[-1]) // 2)
        elif x[0] in ('opina', 'laco') and x[-1].startswith('-'): x[-1] = '-' + str(int(x[-1][1:]) // 2)
        if x[-1] in ('-0', '0') and not f.endswith(':0'): continue
        out.append(':'.join(x))
    return out


def _perde(E, faz):
    """quem perde, na tela: os nomes, e nada mais"""
    N = []
    for x in _faz_de(faz):
        if x[0] in ('some', 'farpa') or x[0] == 'laco' and x[-1].startswith('-'):
            k = oficina(E) if x[1] == 'OF' else x[1]
            if _vivo(E, k) and not _p(E, k).get('jogador') and _nm(E, k) not in N: N.append(_nm(E, k))
        elif x[0] == 'opina' and x[-1].startswith('-') and x[1] in E['lugares']: N.append(f'a gente {estado.de(E, x[1])}')
    return N


def _obra_do_rumo(E, eu, n, para, qual=None):
    """a obra dele que este rumo leva: feita por ele, na mão dele, da categoria pedida, que não esteja penhorada, nem noutra obra, nem na bancada de outro. A um lugar não serve arma, armadura nem escudo. A mais barata, se ele não disser qual"""
    import mercado
    P = {x.get('penhor') for x in ((_p(E, eu).get('marca') or {}).get('nos') or {}).values()}; I = E['itens']['itens']
    L = [i for i, it in I.items() if it.get('dono') == eu and it.get('feito_por') == eu and (it.get('cat') or 0) >= n and i not in P and not __import__('forja_alta').ocupada_nao(E, i) and not __import__('ramos_oficio').e_neve(E, i) and (para in E['gente'] or it.get('tipo') not in ('arma', 'armadura', 'escudo'))]
    return (qual if qual in L else None) if qual else min(L, key=lambda i: (I[i]['cat'], mercado.valor(I[i]), i), default=None)
def _leva(E, eu, F, qual=None):
    """o que um rumo tira dele em coisa (a obra, a que vem em troca, a matéria da carga): (o que a tela diz, o que falta, os efeitos). A prata e a dívida têm a conta delas"""
    L = []; falta = []; ef = []; I = E['itens']['itens']
    for v, *a in _faz_de(F):
        if v == 'gasta':
            b, n = a[0].replace('=', ':'), int(a[1]); tem = int((_p(E, eu).get('carga') or {}).get(b, 0)); L.append(f'Gasta {n} de {b} da carga')
            if tem < n: falta.append(f'trazer {n} de {b} na carga (você tem {tem})')
            else: ef.append(['pessoa', eu, f'carga.{b}', 'soma', -n])
        elif v == 'peca':
            n, para = int(a[0]), a[1]; vem = _item(E, a[2]) if len(a) > 2 else None; i = _obra_do_rumo(E, eu, n, para, qual); it = I.get(i) or {}; gente = para in E['gente']
            if not i: falta.append((f'outra peça que não {qual}: ' if qual else '') + f"uma obra feita por você, {T.CAT[n]} ou melhor, na sua mão" + ('' if gente else ' (arma, armadura e escudo não servem), que vai e não volta'))
            if gente and not _vivo(E, para): falta.append(f'{_nm(E, para)}, que já não vive')
            elif gente and estado.onde(E, para) != estado.onde(E, eu): falta.append(f'estar com {_nm(E, para)}')
            if len(a) > 2 and (I.get(vem) or {}).get('dono') != para: falta.append('o que se queria em troca: já não está com quem o tinha')
            elif i: L.append(f"Leva {it['nome']} ({i})" + (f", e traz {I[vem]['nome']}" if vem else ', e não volta') + '; outra: `peca=ID`')
            if i:
                h = f"Dia {_hoje(E)}: {_nm(E, eu)} "; ef += [['item', i, 'uso', 'poe', None]] * bool(it.get('uso'))
                ef += [['item', i, 'historia', 'junta', h + f'a deu a {_nm(E, para)}' + (f" por {I[vem]['nome']}" if vem in I else '')], ['item', i, 'dono', 'poe', para]] if gente else [['item', i, 'some']]
                if vem in I: ef += [['item', vem, 'uso', 'poe', None]] * bool(I[vem].get('uso')) + [['item', vem, 'historia', 'junta', h + f"a trocou com {_nm(E, para)} por {it['nome']}"], ['item', vem, 'dono', 'poe', eu]]
    return L, falta, ef


PARTES = {'tarefa': r'(\d+|uma|duas|três) (noite|tarde|bloco)s?', 'some': r'(\d+) dias', 'torto': r'(\d+) dias', 'preco': r'(\d+) dias', 'comida': r'(\d+) dias de comida', 'gasta': r'(\d+) de \w+', 'prata': r'(\d+) de prata'}      # onde, no texto do preço, está o número que cada verbo tira
def _conta_do_rumo(r, F):
    """o preço de um rumo com o que se paga de verdade: a metade já feita, e o que seria ao lado. (o texto, o que caiu e não tem número nele)"""
    t = r['cobra']; calado = []; novo = {f.rpartition(':')[0]: f.rpartition(':')[2] for f in F}
    for f in r['faz']:
        k, _, n = f.rpartition(':'); v = k.split(':')[0]; m = novo.get(k)
        if m == n: continue
        x = re.search(PARTES[v], t) if v in PARTES and m is not None else None
        if x and t[x.end():].startswith(' (seriam'): continue      # duas coisas no mesmo prazo: já está escrito
        if x: t = t[:x.start()] + (estado.tantos(int(m), 'bloco') if v == 'tarefa' else x.group(0).replace(x.group(1), m)) + f' (seriam {n})' + t[x.end():]
        elif v == 'peso': calado.append(f'por {m} vezes, e não {n}')
        elif v in ('laco', 'opina'): calado.append('a mágoa cai à metade' if m is not None else 'e não fica mágoa')
    return t, list(dict.fromkeys(calado))


def _rumos(E, eu, K):
    c = caso(E, K); L = []
    for i, r in enumerate(S_['RUMOS'][K]):
        cd = bool(c.get('cedo') and r['cedo']); F = metade(r['faz'], cd); q = _perde(E, F); s = _so_um(E, K, r); cobra, cai = _conta_do_rumo(r, F); lv, fl, _ = _leva(E, eu, F); f = '; '.join(([] if como(E, eu, r['pede'], K, c['desde']) else [_falta(E, eu, r['pede'], K, c['desde'])]) + fl) or None
        L.append(f"  {'abc'[i]}) {r['tela']}. Cobra: {cobra}" + (f'. Por ter dito antes: {"; ".join([r["cedo"]] + cai)}' if cd else '') + ''.join(f'. {x}' for x in _divida_diz(E, F, r['faz']) + lv) + (f". Perde: {', '.join(q)}" if q else '') + '. E depois: ?'
                 + (' (só dá para uma vez)' if r.get('so_um') and not s else '') + (f' [fechado: {s}]' if s else f' [falta: {f}]' if f else ''))
    return L + [f'  (`tramas.py decide {K} LETRA`)']
def _divida_diz(E, F, antes=()):
    """o tamanho da dívida que um rumo deixa: quanto (e quanto seria, se caiu à metade), a quem, até quando (sem juro: regra 7.4)"""
    era = {a[0]: a[1] for v, *a in _faz_de(antes) if v == 'no'}
    return [f"Fica a dever {n} de prata a {_nm(E, k)}, sem juro, por {T.NO_DIAS} dias" + (f', e seriam {era[a[0]]}' if era.get(a[0], a[1]) != a[1] else '') + ' (`tramas.py paga`)' for v, *a in _faz_de(F) if v == 'no' for k, n in [(_segura(E, a[0]), int(a[1]))] if k]
def _so_um(E, K, r):
    x = _oc(E).get(f"tramas/so_um/{r.get('so_um')}") if r.get('so_um') else None
    return f"foi gasto com {T.CASOS[x[0]]['nome']}, e outro só no Dia {x[2] + R['so_um']}" if x and x[0] != K and _hoje(E) - x[2] < R['so_um'] else None


def _falta(E, eu, expr, K, desde):
    """o que falta para o rumo, em palavras: nunca o que ele não tem como saber (o fim que o bicho tem de ter vai sem dizer qual)"""
    import itens
    def diz(a):
        k, _, x = a.partition(':'); l = x.partition('@')[2] or x
        q, _, j = x.partition(':'); h = _chefe(E, q) if k == 'fim' else None; J = {a.split(':')[2] for r in S_['RUMOS'].get(K, ()) for a in _atomos(r['pede']) if a.startswith(f'fim:{q}:')} if j else ()
        return T.FALTA.get(k, '?').format(a=estado.ao_nome(E['lugares'][l]['nome']) if k == 'lugar' else '', bicho=(h or {}).get('nome') if isinstance(h, dict) and _um(E, eu, f'chefe:{q}') == 'viu' and h.get('nome') else 'o bicho', jeito=' (cada caminho pede o seu, e um fecha o outro: ?)' if len(J) > 1 else ' (e não serve qualquer um: ?)' if J else '', em=_em(E, l), gente=_nm(E, x), papel=x.partition('@')[0], cat=T.CAT[min(int(x), 6)] if k == 'obra' else '', estacao=x)
    alts = [[a for a in alt.split('&') if not _um(E, eu, a, K, desde)] for alt in expr.split('|')]; alt = min(alts, key=len)
    return ' e '.join(dict.fromkeys(diz(a) for a in alt)) if alt else None


def _frente(E, f, onde):
    """a frente viva de um verbo: pelo id, ou a do molde mais perto do lugar do caso"""
    import frentes
    F = frentes.ativas(E)
    if re.fullmatch(r'f\d+', f): return f if f in F else None
    return min((k for k, x in F.items() if x.get('molde') == f), key=lambda k: (_perto(E, onde, F[k]['onde']), k), default=None)
def _anda(E, fid, n, porque):
    import frentes
    for _ in range(abs(n)):
        if fid not in frentes.ativas(E): return
        frentes.passo(E, fid, porque) if n > 0 else frentes.recua(E, fid, porque)
def desperta(E, chave, n, ja=()):
    """o contador da serra é da área 3; sem ela, nada"""
    try: import nucleos
    except ModuleNotFoundError as e:
        if e.name != 'nucleos': raise
        return []
    f = getattr(nucleos, 'desperta_ef', None); return f(E, chave, n) if f else []
def _some_ef(E, k, dias):
    """sai do mundo por uns dias (viva, e `estado.fora` a dá por fora); 0: não volta"""
    if not _vivo(E, k) or _p(E, k).get('jogador') or estado.fora(E, k): return []
    ate = _hoje(E) + dias if dias else None
    return [['pessoa', k, 'marca.some', 'poe', dict(onde=_p(E, k)['lugar'], ate=ate, caso=1)]] + ([_poe(f'tramas/somem.{k}', ate)] if ate else [])
def _comida_ef(E, lid, dias):
    """dias de comida que saem dos celeiros mais cheios e entram no deste lugar: nada nasce"""
    import regiao, tabelas_mercado as C
    if lid not in E['lugares']: return []
    q = round((E['lugares'][lid].get('pop') or 0) * C.consumo('comida') * dias); ef = []
    for l in sorted((l for l in regiao.povoados(E) if l != lid and (E['lugares'][l].get('estoque') or {}).get('comida', 0) > 0), key=lambda l: (-regiao.dias_de_comida(E, l), l)):
        n = min(q, int(E['lugares'][l]['estoque']['comida'] // 2))
        if n > 0: ef += [['estoque', l, 'comida', 'soma', -n], ['estoque', lid, 'comida', 'soma', n]]; q -= n
        if q <= 0: break
    return ef
def _bolsa(E, k): return int(_p(E, k).get('moedas') or 0) if k in E['gente'] else int((E['lugares'].get(k, {}).get('estoque') or {}).get('prata', 0))
def _paga_ef(E, de, para, n):
    """prata de uma bolsa a outra, até onde a de quem paga for (nunca nasce)"""
    n = min(n, _bolsa(E, de)); g = lambda k, q: ['pessoa', k, 'moedas', 'soma', q] if k in E['gente'] else ['estoque', k, 'prata', 'soma', q]
    return [g(de, -n), g(para, n)] if n > 0 and (para in E['lugares'] or _vivo(E, para)) else []
def _no_ef(E, eu, de, n):
    """a dívida de um rumo: N de prata, com quem segura o papel. É dívida de Belogar (quedas.no_ef: sem juro, com os serviços e as voltas de lá), e não letra de Quitânia"""
    import quedas
    de = _segura(E, de); return quedas.no_ef(E, eu, 'assinada', de, n, T.NO_DIAS)[0] if de else []
def _segura(E, de):
    """o credor; o que ainda não nasceu deixa o papel com quem o assinaria"""
    de = de if _vivo(E, de) else S_['ANTES'].get(f'no:{de}', de); return de if _vivo(E, de) else None
def _pagina_ef(E, eu, k, senao):
    x = S_['PAGINAS'].get(k, senao); r, _, a = k.partition('@')
    if r.startswith('reino/') and (R12 := sys.modules.get('reinos')) and R12.vale(E): return R12.aprende(E, eu, r[6:], a or None, x)
    return caderno.aprende(E, eu, k, x)


def faz(E, chave, L, quem, onde, nome, cedo=False, qual=None):
    """os verbos de um rumo, na mão de quem o cumpriu (o personagem, ou o rival que fechou: o que é só do personagem cala). Um evento para o que cabe junto; a frente anda pelo caminho dela. Devolve linhas"""
    import gente
    eu = quem if quem and _p(E, quem).get('jogador') else None; ef = []; F = []; out = []; so_dele = ('tarefa', 'pagina', 'pista', 'peso', 'marca', 'no', 'degrau', 'desce', 'peca', 'gasta', 'indaga')
    A = lambda: getattr(sys.modules.get('alma'), 'farpa_ef', None)
    for x in _faz_de(metade(L, cedo)):
        v, a = x[0], x[1:]; k = oficina(E) if a and a[0] == 'OF' else a[0] if a else None
        if v in so_dele and not eu: continue
        if v in ('laco', 'some', 'farpa') and (not _vivo(E, k) or _p(E, k).get('jogador')): continue
        if v in ('passo', 'barra'): F.append((v, k, int(a[1]) if v == 'passo' else 0))
        elif v == 'laco' and quem: ef += gente.lembra(E, k, quem, nome, int(a[1]))
        elif v == 'indaga': ef.append(_poe('tramas/indaga', (_oc(E).get('tramas/indaga') or []) + [[k, oficina(E) if a[1] == 'OF' else a[1], _hoje(E) + int(a[2]), onde, nome.rpartition('(')[2].rstrip(')')]]))
        elif v == 'farpa' and quem: ef += (A()(E, k, a[1], quem=None, ja=ef) if A() and eu else []) or gente.lembra(E, k, quem, nome, -3)
        elif v == 'opina' and quem and k in E['lugares']:
            for q in sorted((q for q, g in E['gente'].items() if g.get('estado') == 'vivo' and g.get('lugar') == k and q != quem), key=lambda q: (-(_p(E, q).get('nivel') or 0), q))[:T.LIMITE['gente']]: ef += gente.lembra(E, q, quem, nome, int(a[1]))
        elif v == 'some': ef += _some_ef(E, k, int(a[1]))
        elif v == 'preco':
            b = k.replace('=', ':')
            if a[1] in E['lugares'] and int(a[3]): ef.append(_poe('tramas/preco', {**(_oc(E).get('tramas/preco') or {}), f'{b}@{a[1]}': [float(a[2]), _hoje(E) + int(a[3])]}))
        elif v == 'comida': ef += _comida_ef(E, k, int(a[1]))
        elif v == 'prata': d, pa, n = (quem if a[0] == 'eu' else a[0]), (quem if a[1] == 'eu' else a[1]), int(a[2]); ef += _paga_ef(E, d, pa, n) if d and pa else []
        elif v == 'acorda': ef += desperta(E, chave, int(k))
        elif v == 'pagina': ef += _pagina_ef(E, eu, k, nome)
        elif v == 'pista':
            K2, n = k.split('.'); c2 = caso(E, K2)
            if c2 and 1 <= c2['passo'] <= 3: F.append(('pista', K2, n))
            elif not tem_fim(E, K2): ef.append(_poe(f'tramas/guarda.{K2}', sorted({*((_oc(E).get('tramas/guarda') or {}).get(K2) or []), n})))
        elif v == 'marca': F.append(('marca', k, 0))
        elif v == 'tarefa': F.insert(0, ('tarefa', None, int(k)))
        elif v == 'desce': ef += sabe_ef(E, int(k), 1, ja=ef)
        elif v == 'degrau': ef += degrau_ef(E, eu, int(k))
        elif v == 'no': ef += _no_ef(E, eu, k, int(a[1]))
        elif v in ('peca', 'gasta'): ef += _leva(E, eu, [':'.join(x)], qual)[2]
        elif v == 'torto' and k in E['lugares']: ef.append(_poe(f'tramas/torto.{k}', _hoje(E) + int(a[1])))
        elif v == 'peso': b = k.replace('=', ':'); ef.append(_poe('tramas/pesos', (_oc(E).get('tramas/pesos') or []) + [dict(b=b, n=int(a[1]), d=int(a[2]), v=int(a[3]), prox=_hoje(E) + int(a[2]), onde=onde)]))
    juntos = []                                             # dois efeitos sobre a mesma chave num evento só: vale o último, e ele já leva o de antes
    for e in ef:
        if e[:3] == ['mundo', 'oculto', 'tramas/preco'] and (y := next((z for z in juntos if z[:3] == e[:3]), None)): y[4] = {**y[4], **e[4]}
        else: juntos.append(e)
    _ap_s(E, juntos, f'o que fica de "{nome}"')
    for v, k, n in F:
        if v == 'tarefa':
            import ato; ato.passa(E, eu, n, 'trabalhar', esforco='leve', texto=f'{_nm(E, eu)} trabalha nisto: {nome}', para=False); out.append(f'{_s(n, "bloco")} de trabalho.')
        elif v == 'pista': out += solta(E, eu, k, n, 'soube', livre=True)
        elif v == 'marca': out += _mabre(E, eu, k)
        elif v == 'barra':
            import frentes
            if (f := _frente(E, k, onde)): frentes.barra(E, f, nome)
        else:
            f = _frente(E, k, onde)
            if f: _anda(E, f, n, nome)
            elif n > 0 and not re.fullmatch(r'f\d+', k): import frentes; frentes.nasce(E, k, f'lugar:{onde}', onde)
    return out


def _fecha(E, K, fim, quem=None, rua='', mais=()):
    c = dict(caso(E, K), passo=5, fim=[fim, _hoje(E), quem]); c['rumo'] = fim if fim != 'sem' else None
    c = {k: v for k, v in c.items() if k in ('passo', 'p', 'desde', 'ult', 'disse', 'rumo', 'fim') and v is not None}; ef = [_grava(K, c)] + list(mais)
    if rua: ef += noticias.nova(E, T.CASOS[K]['onde'], rua[0].upper() + rua[1:], 2, ('caso', K), ja=ef)
    _ap(E, ef, f"acaba: {T.CASOS[K]['nome']}", onde=T.CASOS[K]['onde'], quem=[quem] if quem else [])


def _sem_voce(E, K):
    t, L = S_['TEXTOS'][K]['sem_voce']; eu = _eu(E); L = L[(caso(E, K).get('andou') or 0):]
    _fecha(E, K, 'sem', None, t); faz(E, f'mundo/trama/{K}', L, eu, T.CASOS[K]['onde'], f"o que ninguém fez em {T.CASOS[K]['nome']}"); return [t]


def _rival_perto(E, K):
    """quem fecharia o caso no lugar dele: o rival vivo, a duas estradas ou menos, com nível acima do caso"""
    c = T.CASOS[K]; return max((k for k, p in E['gente'].items() if p.get('rival') and p.get('estado') == 'vivo' and (p.get('nivel') or 0) > c['nivel'] and _perto(E, c['onde'], p.get('lugar')) <= 2), key=lambda k: (E['gente'][k]['nivel'], k), default=None)
def _rival_fecha(E, K, k):
    r = S_['RUMOS'][K][0]; _fecha(E, K, r['k'], k, f"{_nm(E, k)} foi ao fundo daquilo ({T.CASOS[K]['nome'].lower()}), e acabou" + (f": {r['rua']}" if r['rua'] else ''))
    faz(E, f"trama/{K}/{r['k']}", r['faz'], k, T.CASOS[K]['onde'], f"o que {_nm(E, k)} fez em {T.CASOS[K]['nome']}")


# ---------- os comandos do caso ----------
def _K(x):
    k = (x or '').strip().lower()
    if k in T.CASOS: return k
    import tabelas_unicas as U
    L = [c for c, v in T.CASOS.items() if U.sem_acento(k).replace('_', ' ') in U.sem_acento(v['nome'])] if len(k) > 3 else []
    return L[0] if len(L) == 1 else None
def _aceso(E, x):
    K = _K(x); c = caso(E, K) if K else None
    if not c or c['passo'] == 0: _nao(f'"{x}" não é um caso que você conheça (`tramas.py ver`).')      # nunca diz se existe
    return K, c
def _quem(E, eu, x):
    """o id da pessoa, pelo id ou pelo nome que a tela mostra (a busca de quedas._acha; de dois com o nome, o vivo que está aqui)"""
    t = str(x).strip().lower()
    if x in E['gente'] or not t: return x
    L = [k for k, p in sorted(E['gente'].items()) if t in ((n := (p.get('nome') or '').lower()), n.split(' ')[0])]
    return min(L, key=lambda k: (not _vivo(E, k) or k == eu, estado.onde(E, k) != estado.onde(E, eu), _p(E, k)['nome'].lower() != t)) if L else x
def _gente_aqui(E, eu, x):
    k = _quem(E, eu, x)
    if not _vivo(E, k) or k == eu: _nao(f'não há "{x}" com quem falar.')
    if estado.onde(E, k) != estado.onde(E, eu): _nao(f'{_nm(E, k)} não está aqui.')
    return k


def c_olha(E, eu, a):
    """1 bloco: olhar o lugar. Percepção contra 24, com a Inteligência por cima"""
    import ato, teste, atributos
    lid = estado.onde(E, eu); f = estado.fora(E, eu)
    if f and estado.viajante(E, eu): _nao('na estrada não há o que olhar com calma.')
    if a: _nao('`olha` não leva mais nada: olha o lugar onde você está.')
    if _relogio(E).get('olhou') == [_hoje(E), lid]: _nao(f'você já olhou tudo o que havia hoje, {_em(E, lid)}. Amanhã de novo.')
    if (t := G.primeiro('ato.tranca', E)): sys.exit(t)                          # preso, não gasta o dado do dia
    r = teste.rola(E, 'olhar o lugar', 'Percepção', T.OLHA['contra'], mais=atributos.por_cima(E, _p(E, eu), 'Inteligência')); quase = not r['passou'] and r['total'] >= T.OLHA['contra'] - T.OLHA['perto']
    ef = _rel_ef(olhou=[_hoje(E), lid]) + (fez_ef(E, f'olha:{lid}', como='viu' if r['passou'] else 'dizem') if r['passou'] or quase else []); pg = _olha_paga(E, eu, lid) if r['passou'] else []
    antes = _hoje(E); ato.passa(E, eu, 1, 'investigar', esforco='leve', texto=f'{_nm(E, eu)} olha com calma, {_em(E, lid)}', mais=lambda i: ef + [y for y in pg if isinstance(y, list)] if i == 0 else [])
    L = tenta(E, eu) if _vivo(E, eu) else []; L += [y for y in pg if isinstance(y, str)]
    if not L and (r['passou'] or quase) and any(f'olha:{lid}' in _atomos(_gat(K, n)) for K in acesos(E) for n in _faltam(caso(E, K))): L = ['Viu uma coisa fora do lugar, e ainda não sabe o que é. Há de fazer sentido daqui a uns dias.']
    return '\n'.join([f"Olhou ({r['total']} contra {T.OLHA['contra']}): " + ('' if L else 'nada que não estivesse sempre ali.' if r['passou'] or quase else 'nada. Amanhã de novo.')] + L)


def c_mostra(E, eu, a):
    """mostrar uma pista a alguém: 0 bloco, uma pessoa por dia"""
    if len(a) != 3: _nao('é `mostra CASO N PESSOA` (ou `mostra marca V.N PESSOA`).')
    estado.presente(E, eu, 'mostrar'); K, n = a[0], a[1]
    if K == 'oferta': return _mostra_oferta(E, eu, a[2])
    if K != 'marca': K, c = _aceso(E, K); tem = n in c['p']
    else: tem = n in ((_mrec(E, eu) or {}).get('p') or {})
    if not tem: _nao(f'você não tem essa pista ({n}).')
    if _relogio(E).get('mostrou') == _hoje(E): _nao('já mostrou a alguém hoje: uma pessoa por dia, ou a rua inteira fica sabendo.')
    pid = _gente_aqui(E, eu, a[2]); pp = _p(E, pid).get('papel'); atom = f'mostra:{pid}'
    _ap(E, fez_ef(E, f'{atom}/{K}', f'fala:{pid}', f"papel:{pp}@{_p(E, pid).get('lugar')}") + _rel_ef(mostrou=_hoje(E)) + [['pessoa', pid, 'marca.sabe_caso', 'poe', [K, n]]] + metal_ef(E, eu, pid), f'{_nm(E, eu)} mostra a {_nm(E, pid)} o que achou', quem=[eu, pid], onde=estado.onde(E, eu))
    G_ = [_gat(K, i) for i in _faltam(caso(E, K))] if K != 'marca' else [_mpista(f'{v}.{i}')[1] for v, i in _mfaltam(E, eu)]
    era = any(atom in _atomos(g) for g in G_); L = tenta(E, eu)
    if L: return '\n'.join([f'{_nm(E, pid)} olha, e demora a responder.'] + L)
    if era: return f'{_nm(E, pid)} olha, e demora a responder. "Deixe-me pensar nisto uns dias."'
    L = [g for g in G_ if 'mostra:' in g or 'fala:' in g]; q = next((T.QUEM_SABE.get(_p(E, x.split(':')[1]).get('papel')) for g in L for x in _atomos(g) if x.startswith(('mostra:', 'fala:')) and _vivo(E, x.split(':')[1])), None)
    if pp == 'escriba' and _detalhe(K, n): return f'{_nm(E, pid)} passa o dedo devagar. "Já vi este jeito. Noutro papel, de outra gente." Não lembra onde.'
    return f'{_nm(E, pid)} vira aquilo na mão e devolve. ' + (f'"Isto é coisa {q}."' if q else '"Não sei. Nunca vi."') + f' Agora {_nm(E, pid)} também sabe que você anda atrás disto.'


def suspeitas(E, K): L = list(S_['TEXTOS'][K]['suspeitas']); _rf(E, 'susp', K).shuffle(L); return L
def _certa(K, s): return s[1] == S_['TEXTOS'][K]['suspeitas'][0][1]
def _alvo(E, K, s):
    """a pessoa que a suspeita acusa (o grupo vira alguém dele no lugar do caso), ou None se é bicho ou coisa"""
    if s[0] != 'gente': return None
    if s[1] in E['gente']: return s[1] if _vivo(E, s[1]) else None
    pp = s[1].rstrip('s'); return next((k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and p.get('papel') == pp and p.get('lugar') == T.CASOS[K]['onde']), None)


def c_diz(E, eu, a):
    """dizer em voz alta o que ele acha que houve, a uma pessoa: uma vez por caso, com duas pistas conferidas"""
    import gente, tabelas_lacos as TL
    op = {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a if '=' in x}; a = [x for x in a if '=' not in x]
    if not a: _nao('é `diz CASO LETRA a=PESSOA`.')
    estado.presente(E, eu, 'dizer o que acha'); K, c = _aceso(E, a[0])
    if c['passo'] > 3: _nao('isto já não é palpite: você sabe.')
    if c.get('disse'): _nao(f"você já disse o que achava, a {_nm(E, c['disse'][0])}. Uma vez por caso.")
    if len(_firmes(c)) < 2: _nao('com menos de duas pistas conferidas é só conversa: o que dizem na rua não basta.')
    L = suspeitas(E, K)
    if len(a) > 1 and 'a' not in op: aqui = [k for k, p in sorted(E['gente'].items()) if k != eu and _vivo(E, k) and estado.onde(E, k) == estado.onde(E, eu)]; _nao(f"falta a quem: a=PESSOA ({'aqui estão: ' + ', '.join(aqui[:12]) + (f', e mais {len(aqui) - 12}' if len(aqui) > 12 else '') if aqui else 'e aqui não há ninguém a quem dizer'}).")
    if len(a) < 2: return f"{T.CASOS[K]['nome']}: o que você acha que é?\n" + '\n'.join(f"  {'abc'[i]}) {s[2]} ({s[0]})" for i, s in enumerate(L)) + f"\nCerto, a verdade sai já e o fim custa menos. Errado, alguém paga por isso. Uma vez só: `tramas.py diz {K} LETRA a=PESSOA`"
    i = 'abc'.find(a[1].lower()) if len(a[1]) == 1 else next((j for j, s in enumerate(L) if a[1].lower() == s[1]), -1)
    if i < 0: _nao('a suspeita é a, b ou c.')
    s = L[i]; q = _gente_aqui(E, eu, op['a']); pq = _p(E, q); certo = _certa(K, s); alvo = _alvo(E, K, s); d = _hoje(E); r = _r(E, 'diz', K); ef = []; out = [f'Você diz a {_nm(E, q)}: "{s[2]}".']
    c = dict(c, disse=[q, s[1], d]); amigo = gente.afeto(E, q, eu)[0] >= TL.AMIGO or gente.opiniao(E, q, eu)[0] >= 5
    if q == alvo and not certo: amigo = False
    papel = 'rival' if pq.get('rival') else 'guarda' if pq.get('papel') in ('capitão', 'guarda') else 'escriba' if pq.get('papel') == 'escriba' else 'ama' if amigo else ''
    if papel == 'guarda' and alvo and alvo != q: ef += _some_ef(E, alvo, T.VIGIA); out.append(f'{_nm(E, q)} não pergunta duas vezes: por {T.VIGIA} dias, {_nm(E, alvo)} vai ficar onde a guarda o veja.')
    if certo:
        if papel == 'rival': c['corre'] = [q, d + T.CORRE]; out.append(f'{_nm(E, q)} escuta bem demais. Não vai esperar por você: {T.CORRE} dias, se tanto.')
        ef += gente.lembra(E, q, eu, 'apostou em mim', 2)
        _ap(E, [_grava(K, c)] + ef, f"{_nm(E, eu)} diz a {_nm(E, q)} o que acha: {T.CASOS[K]['nome']}", quem=[eu, q], onde=estado.onde(E, eu)); return '\n'.join(out + ['Era isso.'] + _vira(E, eu, K, dict(cedo=True)))
    c['trava'] = d + R['trava']
    if alvo:
        if papel != 'ama': ef.append(_poe('tramas/acusou', (_oc(E).get('tramas/acusou') or []) + [[alvo, q, d + r.randint(2, R['acusa']), K]]))
        else: out.append(f'{_nm(E, q)} fecha a porta antes de responder. "Não repita isso lá fora." E não vai repetir.')
    else: c['sozinho'] = d + R['sozinho']; out.append('A notícia sai antes de você. Amanhã haverá gente com tocha atrás disso.')
    if papel == 'escriba': ef += gente.lembra(E, alvo, eu, 'deixou por escrito uma coisa que eu não fiz', -2) if alvo else []; out.append(f'{_nm(E, q)} escreve a frase inteira, com a data. O que está escrito não se desdiz.')
    _ap(E, [_grava(K, c)] + ef, f"{_nm(E, eu)} diz a {_nm(E, q)} o que acha: {T.CASOS[K]['nome']}", quem=[eu, q], onde=estado.onde(E, eu))
    return '\n'.join(out + ['Ninguém contradiz você. Mas a coisa não encaixa, e por uns dias ninguém lhe conta mais nada.'])


def _detalhe(K, n): return S_['TEXTOS'][K]['s'][int(n) - 1] if K in T.CASOS else 'metal' if K == 'metal' else _mpista(n)[3]
def _tem_firme(E, eu, K, n):
    if K == 'metal': return caderno.sabe(_p(E, eu), f'caso/metal@{n}')
    c = (_mrec(E, eu) if K == 'marca' else caso(E, K)) or {}; x = (c.get('p') or {}).get(n); return bool(x) and x[1] != 'dizem'


def c_junta(E, eu, a):
    """pôr duas pistas lado a lado, no caderno: 1 bloco. A tela não diz o que há para juntar, nem se há"""
    import ato
    if len(a) != 4: _nao('é `junta CASO N CASO N`: duas pistas do caderno, de histórias diferentes.')
    estado.presente(E, eu, 'sentar com o caderno'); X = []
    for K, n in ((a[0], a[1]), (a[2], a[3])):
        K = K if K in ('marca', 'metal') else _K(K) or K
        if K not in T.CASOS and K not in ('marca', 'metal') or not _tem_firme(E, eu, K, n): _nao(f'você não tem essa pista conferida no caderno ({K} {n}).')
        X.append((K, n))
    if X[0][0] == X[1][0] and (X[0][0] != 'metal' or X[0] == X[1]): _nao('as duas são da mesma história.')
    if (_relogio(E).get('junta') or 0) > _hoje(E): _nao(f"a sua cabeça ainda está cheia da última vez: só no Dia {_relogio(E)['junta']}.")
    s = _detalhe(*X[0]); s = s if s and s == _detalhe(*X[1]) else None
    if s and caderno.sabe(_p(E, eu), f'caso/junto@{s}'): _nao('isso você já juntou.')
    J = S_['JUNTA'].get(s); ef = caderno.aprende(E, eu, f'caso/junto@{s}', J['frase']) if J else _rel_ef(junta=_hoje(E) + R['junta'])
    if s == 'metal' and all(_tem_firme(E, eu, 'metal', i) for i in '12') and _tem_firme(E, eu, 'marca', '2.3'): ef += caderno.aprende(E, eu, 'caso/metal@nomes', S_['METAL_NOMES'])
    ato.passa(E, eu, 1, 'investigar', esforco='nada', texto=f'{_nm(E, eu)} põe duas páginas lado a lado', mais=lambda i: ef if i == 0 else [])
    if not J: return 'Não encaixa. Você fecha o caderno, e só volta a isto daqui a uma semana.'
    return '\n'.join([J['frase']] + ([S_['METAL_NOMES']] if caderno.sabe(_p(E, eu), 'caso/metal@nomes') and s == 'metal' else []) + faz(E, f'trama/junto/{s}', (J['abre'],), eu, estado.onde(E, eu), J['frase']))


def c_decide(E, eu, a):
    qual = next((x[5:] for x in a if x.startswith('peca=')), None); a = [x for x in a if not x.startswith('peca=')]
    if len(a) != 2: _nao('é `decide CASO LETRA [peca=ID]` (ou `decide marca passa|devolver|matar|forjar`, `decide oferta entrega|rompe`).')
    estado.presente(E, eu, 'decidir')
    if a[0] == 'marca': return _mdecide(E, eu, a[1])
    if a[0] == 'oferta': return _decide_oferta(E, eu, a[1])
    K, c = _aceso(E, a[0])
    if c['passo'] != 4: _nao('ainda não há o que decidir: você não sabe o que houve.' if c['passo'] < 4 else 'esse já acabou.')
    L = S_['RUMOS'][K]; i = 'abc'.find(a[1].lower()) if len(a[1]) == 1 else next((j for j, r in enumerate(L) if r['k'] == a[1].lower()), -1)
    if not 0 <= i < len(L): _nao(f"os rumos são {', '.join('abc'[:len(L)])}.")
    r = L[i]; s = _so_um(E, K, r); cd = bool(c.get('cedo') and r['cedo']); F = metade(r['faz'], cd)
    if s: _nao(f'esse caminho está fechado: {s}.')
    if not como(E, eu, r['pede'], K, c['desde']): _nao(f"falta {_falta(E, eu, r['pede'], K, c['desde'])}.")
    sai = sum(int(x[3]) for x in _faz_de(F) if x[0] == 'prata' and x[1] == 'eu')
    if sai > _bolsa(E, eu): _nao(f'custa {sai} de prata, e você tem {_bolsa(E, eu)}.')
    lv, fl, _ = _leva(E, eu, F, qual)
    if fl: _nao(f"falta {'; '.join(fl)}.")
    mais = []
    if r.get('so_um'): mais = [_poe(f"tramas/so_um/{r['so_um']}", [K, r['k'], _hoje(E)])] + _sem_a_vez(E, eu, K, r)
    _fecha(E, K, r['k'], eu, r['rua'], mais); ch = next((x.split(':')[1] for x in _atomos(r['pede']) if x.startswith('fim:')), None)
    t = faz(E, f'chefe/{ch}' if ch else f"trama/{K}/{r['k']}", r['faz'], eu, T.CASOS[K]['onde'], f"{r['tela']} ({T.CASOS[K]['nome'].lower()})", cd, qual)
    return '\n'.join([f"{T.CASOS[K]['nome']}: {r['tela']}. Feito."] + ([f"Por ter dito antes: {r['cedo']}."] if cd else []) + [x + '.' for x in _divida_diz(E, F) + [y.split('; outra:')[0] for y in lv]] + t + ([f'Na rua: {r["rua"]}.'] if r['rua'] else ['Na rua, nada.']) + ['E depois: ?'])
def _sem_a_vez(E, eu, K, r):
    """quem esperava pela mesma coisa e ficou sem ela lembra, com o nome do caso"""
    import gente; ef = []
    for K2, L in S_['RUMOS'].items():
        if K2 == K or tem_fim(E, K2) or not any(x.get('so_um') == r['so_um'] for x in L): continue
        k = next((x.split(':')[1] for g in S_['GATILHOS'][K2] for x in _atomos(g) if x.startswith(('fala:', 'mostra:')) and _vivo(E, x.split(':')[1])), None)
        if k: ef += gente.lembra(E, k, eu, f"havia uma vez só, e não foi para nós ({T.CASOS[K2]['nome'].lower()})", -2)
    return ef


# ---------- 5. A MARCA DO MESTRE ----------
def _mrec(E, pid): return _oc(E).get(f'tramas/marca/{pid}') if pid else None
def _mgrava(pid, m): return _poe(f'tramas/marca/{pid}', m)
def _mpista(vn): v, n = str(vn).split('.'); return S_['MARCA'][int(v)]['pistas'][int(n) - 1]
def marca_cabe(E, pid):
    """a marca só existe para quem tem o fio do aprendiz que traiu, com a camada 3 aberta (e para quem a herdou)"""
    import fio
    f = fio.de(E, pid); return bool(f) and f.get('tipo') == 'mestre' and (f.get('erro') or {}).get('k') == 'aprendiz' and (f.get('abertas') or 0) >= T.MARCA_R['fio']
def _mfaltam(E, eu):
    m = _mrec(E, eu)
    if not m or m.get('fim') or m['v'] >= T.MARCA_R['viradas']: return []
    v = m['v'] + 1; return [(v, i) for i in (1, 2, 3) if f'{v}.{i}' not in m['p']] if v in S_['MARCA'] else []
def _msolta(E, eu, vn, cm, livre=False):
    m = _mrec(E, eu)
    if not m or m.get('fim') or vn in m['p'] and (m['p'][vn][1] != 'dizem' or cm == 'dizem'): return []
    novo = vn not in m['p']; m = dict(m, p=dict(m['p'], **{vn: [_hoje(E), cm]}), ultp=_hoje(E)); v, i = vn.split('.')
    _ap(E, [_mgrava(eu, m)] + caderno.aprende(E, eu, f'caso/marca@{v}-{i}', _mpista(vn)[2]) + (_rel_ef(pista=_hoje(E)) if novo and not livre else []), f'{_nm(E, eu)} fica com uma pista da marca', quem=[eu], onde=estado.onde(E, eu))
    return [f"{'Dizem' if cm == 'dizem' else 'Uma pista'} (a marca do mestre): {_mpista(vn)[2]}"] + _mconfere(E, eu)
def _mabre(E, eu, v):
    """uma pista de uma virada da marca, mesmo que ainda não esteja na vez: fica guardada"""
    m = _mrec(E, eu); n = next((i for i in (1, 2, 3) if m and f'{v}.{i}' not in m['p']), None); return _msolta(E, eu, f'{v}.{n}', 'soube', livre=True) if n else []


def _mporta(E, eu, v):
    """a porta da virada: um feito dele. A do inimigo que caiu cedo passa para a oficina dele"""
    x = S_['MARCA'][v]['porta']; sem = S_['MARCA_SEM'].get(v)
    if como(E, eu, x, 'marca'): return True
    f = (E['mundo'].get('frentes') or {}).get(sem[1]) if sem else None
    return bool(sem and (not _vivo(E, sem[0]) or f and f.get('fim')) and como(E, eu, sem[2]))
def _mpronta(E, eu):
    m = _mrec(E, eu)
    if not m or m.get('fim') or m['v'] >= T.MARCA_R['viradas']: return False
    v = m['v'] + 1; return all(f'{v}.{i}' in m['p'] for i in (1, 2, 3)) and (m.get('ult') is None or _hoje(E) - m['ult'] >= R['marca']) and _mporta(E, eu, v)
def _mconfere(E, eu):
    """as duas primeiras viradas correm sozinhas (o que cobram está dito); da terceira em diante, a porta só se passa sabendo o preço (`decide marca passa`)"""
    return _mvira(E, eu) if _mpronta(E, eu) and _mrec(E, eu)['v'] < 2 else []
def _mvira(E, eu):
    m = dict(_mrec(E, eu)); v = m['v'] + 1; x = S_['MARCA'][v]; m.update(v=v, ult=_hoje(E)); L = [f"A MARCA DO MESTRE, {v} de 7, {x['nome']}: {x['virada'] or 'agora há três coisas a fazer com ela, e só uma se faz.'}"]
    ef = caderno.aprende(E, eu, f'caso/marca@{v}', x['virada'] or x['nome']); V = []
    for y in (x['da'], x['cobra']):
        k, _, a = y.partition(':')
        if k == 'duvida': m['duvida'] = _hoje(E) + int(a)
        elif k == 'escolha': m['tres'] = _hoje(E)
        elif k == 'caminho': m['caminho'] = a
        elif k == 'sabem': n, q = a.split(':'); ef += sabe_ef(E, int(n), int(q))
        elif k == 'acorda': ef += desperta(E, 'batida', int(a))
        elif k in ('pagina', 'passo'): V.append(y)
    _ap(E, [_mgrava(eu, m)] + ef, f'{_nm(E, eu)} entende mais um pedaço da marca', quem=[eu], onde=estado.onde(E, eu)); return L + faz(E, f'trama/marca/{v}', V, eu, _p(E, eu)['lugar'], 'a marca do mestre')


def _mdecide(E, eu, x):
    m = _mrec(E, eu)
    if not m: _nao('não há o que decidir sobre isso.')
    if m.get('fim'): _nao('isso já acabou.')
    if x == 'passa':
        if not _mpronta(E, eu): _nao('falta alguma coisa: ?')
        return '\n'.join(_mvira(E, eu))
    F = S_['FINS_MARCA'].get(x) or _nao('os fins são: ' + ', '.join(S_['FINS_MARCA']) + '.' if m['v'] >= 6 else 'falta alguma coisa: ?')
    if m['v'] < 6: _nao('falta alguma coisa: ?')
    if m['v'] == 6:
        _ap(E, [_mgrava(eu, dict(m, quer=x))], f'{_nm(E, eu)} já sabe o que quer da marca', quem=[eu]); return f"Você já sabe o que quer. Pede: {F['pede']}. Tira: {F['tira']}." + ''.join('\n' + y for y in tenta(E, eu))
    if (o := _oc(E).get('tramas/marca_fim')): _nao(f"{_nm(E, o[1])} já escolheu por todos, no Dia {o[2]}.")
    if not como(E, eu, S_['FINS_PEDE'][x], 'marca'): _nao(f"pede {F['pede']}.")
    MP = S_['MARCA_PAPEIS']; ini = MP['inimigo']; outra = None
    if x == 'forjar':
        import gente
        outra = ini if _vivo(E, ini) and como(E, eu, f'ouve:{ini}') and not como(E, eu, f'sangue:{ini}') else next((k for k, p in sorted(E['gente'].items()) if p.get('papel') == 'ferreiro' and p.get('estado') == 'vivo' and k != eu and estado.onde(E, k) == estado.onde(E, eu) and gente.opiniao(E, k, eu)[0] <= -4), None)
        if not outra: _nao('falta a outra mão na obra: a de quem se falou com você, ou a de quem odeia você, na mesma forja.')
    ef = [_mgrava(eu, dict(m, fim=[x, _hoje(E), outra])), _poe('tramas/marca_fim', [x, eu, _hoje(E)])]
    if x == 'devolver': i = _item(E, 'bordao'); ef += [['item', i, 'uso', 'poe', None]] * bool(E['itens']['itens'][i].get('uso')) + [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', estado.onde(E, eu)]] + desperta(E, 'trama/marca/devolver', -100)
    _ap(E, ef + noticias.nova(E, _lugar(E, eu), f'{_nm(E, eu)} fez com a marca o que ninguém tinha feito', 3, ('marca',), ja=ef), f'{_nm(E, eu)} acaba o que o mestre começou', quem=[eu], onde=estado.onde(E, eu)); faz(E, f'trama/marca/{x}', (f"barra:{MP['serra']}",), eu, _p(E, eu)['lugar'], 'a marca do mestre')
    return f"Feito. Fica: {F['da']}. Vai embora: {F['tira']}."


def marca_vista(E, fonte):
    """uma área soltou a primeira marca (fonte: herarina, falsario, mao-leve, sucata): era a primeira? As que vêm depois viram pista da virada 2 ou da 3, ou eco. Só esta função escreve em tramas/marca de fora"""
    eu = _eu(E)
    if not G.vale(E) or not eu: return False
    m = _mrec(E, eu)
    if not m:
        if not marca_cabe(E, eu): return False
        m = dict(v=0, p={}, ult=None, fim=None)
    if not m.get('primeira'): _ap_s(E, [_mgrava(eu, dict(m, primeira=[fonte, _hoje(E)]))], 'a primeira marca foi vista'); tenta(E, eu); return True
    if fonte in [m['primeira'][0]] + (m.get('eco') or []): return False
    n = next((x for x in S_['FONTE_MARCA'].get(fonte, ()) if x not in m['p']), None); _ap_s(E, [_mgrava(eu, dict(m, eco=(m.get('eco') or []) + [fonte]))], 'a marca aparece de novo')
    if n: _msolta(E, eu, n, 'viu', livre=True)
    return False


def c_ouve(E, eu, a):
    """ouvir o lado dele: 1 bloco, sem arma e sem pergunta que acuse, no mesmo lugar e em paz"""
    import ato, gente
    if len(a) != 1: _nao('é `ouve PESSOA`.')
    estado.presente(E, eu, 'ouvir alguém'); pid = _gente_aqui(E, eu, a[0]); L = []
    if como(E, eu, f'sangue:{pid}') and not _tregua(E, pid): _nao(f'entre você e {_nm(E, pid)} já correu sangue: antes, só com trégua.')
    if gente.opiniao(E, pid, eu)[0] <= -8: _nao(f'{_nm(E, pid)} não fica na mesma sala que você.')
    if (_relogio(E).get('ouviu') or {}).get(pid): _nao(f'{_nm(E, pid)} já contou o lado dele.')
    ato.passa(E, eu, 1, 'fala', esforco='nada', texto=f'{_nm(E, eu)} ouve {_nm(E, pid)} até o fim', mais=lambda i: fez_ef(E, f'ouve:{pid}', f'fala:{pid}') + [_poe('tramas/casos.ouviu', {**(_relogio(E).get('ouviu') or {}), pid: _hoje(E)})] + gente.lembra(E, pid, eu, 'ouviu até o fim, e não perguntou de quem era a culpa', 1) if i == 0 else [])
    if _vivo(E, eu): L = tenta(E, eu)
    return '\n'.join([f'{_nm(E, pid)} fala, e você não interrompe.'] + (L or ['Não disse nada que você já não soubesse. Mas disse.']))
def _tregua(E, pid): f = getattr(sys.modules.get('lacos_var'), 'em_tregua', None); return bool(f and f(E, pid))


# ---------- 6. QUEM PAGA ----------
def _atr(E, pid): return _oc(E).get(f'tramas/atras/{pid}')
def atras(E, pid):
    """quem paga a esta pessoa: {'de', 'desde', 'paga', 'n'} (n = o degrau DELA, 1 a 4), ou None. É o mandante da área 14, e nenhum outro"""
    if G.vale(E) and (o := contrato(E, pid)) and _vivo(E, o['de']): return dict(de=o['de'], desde=o['d'], paga=o['paga'], n=S_['OFERTA'][o['i']]['degrau'] - 1)      # quem aceitou a encomenda está na escada
    x = _atr(E, pid) if G.vale(E) else None; return x if x and _vivo(E, x.get('de')) and _vivo(E, pid) else None
def degrau_de(E, pid):
    for n, q in S_['QUEM_PAGA'].items():
        if pid == q['quem'] or isinstance(q['quem'], tuple) and pid in q['quem']: return n
    return (_atr(E, pid) or {}).get('n') or next((x['n'] + 1 for k, x in _todos(E) if x.get('de') == pid), None)
def _todos(E): return [(k[13:], v) for k, v in _oc(E).items() if k.startswith('tramas/atras/')]
def de_cima(E, n):
    """a pessoa viva do degrau n da escada do save (o 1 é quem recebe da voz), ou None"""
    q = (S_['QUEM_PAGA'].get(n) or {}).get('quem')
    if q == 'sorte': return next((k for k, x in _todos(E) if x.get('n') == 1 and _vivo(E, k)), None)
    return next((k for k in (q if isinstance(q, tuple) else (q,)) if _vivo(E, k)), None)


def dono_gente(E, f):
    """a pessoa que manda numa frente (o dono; a cabeça da casa ou da guilda), ou None"""
    d = str(f.get('dono')); k, _, v = d.partition(':')
    if d in E['gente']: return d if _vivo(E, d) else None
    if k not in ('casa', 'guilda'): return None
    return max((q for q, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get(k) == v and not p.get('jogador')), key=lambda q: (_p(E, q).get('papel') in ('senhor', 'mestre de guilda'), _p(E, q).get('nivel') or 0, q), default=None)
def _conhecem(E, a, b): return b in (_p(E, a).get('lacos') or {}) or a in (_p(E, b).get('lacos') or {}) or bool(_p(E, a).get('casa')) and _p(E, a).get('casa') == _p(E, b).get('casa') or bool(_p(E, a).get('guilda')) and _p(E, a).get('guilda') == _p(E, b).get('guilda')
def _patrao(E, pid):
    """quem teria prata e distância para pagar a este: o mais rico a até 3 estradas, sem laço que a rua saiba"""
    import regiao; S = regiao.saltos(E, _p(E, pid)['lugar'], so_abertas=False)
    return max((k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and k != pid and not p.get('jogador') and (p.get('moedas') or 0) >= T.ATRAS['minimo'] and S.get(p.get('lugar'), 99) <= T.ATRAS['longe'] and not _conhecem(E, k, pid) and not atras(E, k)
                and p.get('papel') != 'criança'), key=lambda k: (E['gente'][k]['moedas'], k), default=None)
def _escada_ef(E, ja=()):
    """quem está por trás das frentes que ainda não têm resposta: a escada do save, ou 45 em 100 e o resto é só ambição. Uma vez por dono"""
    import frentes; ef = []; d = _hoje(E); Q = S_['QUEM_PAGA']; visto = set(k for k, _ in _todos(E)) | set(_oc(E).get('tramas/caiu') or {})
    def poe(k, de, paga, n): ef.append(_poe(f'tramas/atras/{k}', dict(de=de, desde=d, paga=paga, n=n) if de else dict(de=None))); visto.add(k)
    for n in (2, 3):
        for k in (Q[n]['quem'] if n == 2 else (Q[3]['quem'],)):
            if _vivo(E, k) and k not in visto and (n == 3 or Q[2]['frente'][k] in frentes.ativas(E)) and _vivo(E, Q[n + 1]['quem']): poe(k, Q[n + 1]['quem'], Q[n]['paga'], n)
    voz = next((k for k in Q[2]['quem'] if k in visto and (_atr(E, k) or {}).get('de') or any(e[2] == f'tramas/atras/{k}' and e[4].get('de') for e in ef)), None)
    if voz and Q[2]['quem'][0] == voz and not any(x.get('n') == 1 and _vivo(E, k) for k, x in _todos(E)):
        import gente; L = [k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and p.get('lugar') == _p(E, voz)['lugar'] and p.get('papel') in ('aventureiro', 'ladino') and p.get('guilda') in (None, _p(E, voz).get('guilda')) and 15 <= (p.get('nivel') or 0) <= 45
                           and k not in visto and k != voz and not p.get('jogador') and _eu(E) and gente.opiniao(E, k, _eu(E))[0] <= 2 and _eu(E) not in (p.get('lacos') or {}) and gente.afeto(E, k, _eu(E))[0] < 20]
        if L: poe(_rf(E, 'mao', d // 91).choice(L), voz, Q[1]['paga'], 1)
    for fid, f in frentes.ativas(E).items():
        if f.get('molde') not in T.ATRAS['tipos']: continue
        k = dono_gente(E, f)
        if not k or k in visto or k == _eu(E): continue
        r = _rf(E, 'atras', k); de = _patrao(E, k) if r.randrange(100) < T.ATRAS['chance'] else None; poe(k, de, r.randint(*T.ATRAS['paga']), 2)
    return ef


def frente_de(E, pid):
    import frentes; p = _p(E, pid); D = {pid} | {f'{k}:{p[k]}' for k in ('casa', 'guilda') if p.get(k)}      # só as que podem ser dele
    return next((fid for fid, f in frentes.ativas(E).items() if str(f.get('dono')) in D and dono_gente(E, f) == pid), None)
def sabe_ef(E, n, q, ja=()):
    """o degrau n fica sabendo mais dele (0 nada · 1 um ferreiro · 2 o nome · 3 quem ele ama)"""
    if not de_cima(E, n) and not any(x.get('n') == n - 1 for _, x in _todos(E)): return []
    S = next((e[4] for e in reversed(list(ja)) if e[:3] == ['mundo', 'oculto', 'tramas/sabem']), None) or _oc(E).get('tramas/sabem') or {}; v = max(0, min(3, S.get(str(n), 0) + q))
    return [_poe('tramas/sabem', {**S, str(n): v})] if v != S.get(str(n), 0) else []
def degrau_ef(E, eu, n):
    k = de_cima(E, n); return caderno.aprende(E, eu, f'caso/degrau{n}', f"Quem está por trás de quem paga: {_nm(E, k)}." if k else 'Há alguém por trás de quem paga. Tem letra bonita, e ainda não tem cara.')
def provas(E, eu, pid): return sum(caderno.sabe(_p(E, eu), f'caso/paga-{pid}@{i}') for i in range(1, T.DERRUBA['provas'] + 1))
def prova_ef(E, eu, pid, como_='viu'):
    """mais uma prova de que alguém lhe paga (três bastam para expor)"""
    n = provas(E, eu, pid) + 1
    if n > T.DERRUBA['provas'] or not atras(E, pid): return []
    return caderno.aprende(E, eu, f'caso/paga-{pid}@{n}', f'{_nm(E, pid)} {T.PAGA_T} (Dia {_hoje(E)}, {como_}).')
def _olha_paga(E, eu, lid):
    """no dia da paga, quem olha vê a bolsa mudar de mão"""
    if _hoje(E) % 7 != T.ATRAS['semana']: return []
    k = next((k for k, x in _todos(E) if atras(E, k) and _p(E, k).get('lugar') == lid and provas(E, eu, k) < T.DERRUBA['provas']), None)
    return prova_ef(E, eu, k) + [f"É dia de paga, e uma bolsa muda de mão: {_nm(E, k)} {T.PAGA_T}. ({provas(E, eu, k) + 1} de {T.DERRUBA['provas']} provas)"] if k else []


def _caiu(E, pid): return (_oc(E).get('tramas/caiu') or {}).get(pid)
def _cai_ef(E, pid, jeito, x, **k):
    """o degrau caiu, do jeito que caiu: quem pagava sai do registro, e fica escrito o que ele vai fazer"""
    C = T.CAI[jeito]; r = dict(c=jeito, d=_hoje(E), de=x['de'], n=x['n'], paga=x['paga'], fid=frente_de(E, pid), nivel=_p(E, pid).get('nivel') or 1, volta=_hoje(E) + C['volta'] if C['volta'] else None, **k)
    if r['fid']: r['molde'] = (E['mundo']['frentes'][r['fid']]).get('molde'); r['onde'] = E['mundo']['frentes'][r['fid']]['onde']
    return [_poe(f'tramas/atras/{pid}', None), _poe('tramas/caiu', {**(_oc(E).get('tramas/caiu') or {}), pid: {a: b for a, b in r.items() if b is not None}})]


def c_derruba(E, eu, a):
    import gente, tabelas_lacos as TL
    if len(a) != 2 or a[1] not in T.COMO_CAI: _nao('é `derruba PESSOA comprar|expor|virar|quitar`.')
    estado.presente(E, eu, 'mexer com quem paga'); j = T.COMO_CAI[a[1]]
    pid = _quem(E, eu, a[0])
    if not _vivo(E, pid) or pid == eu: _nao(f'não há "{a[0]}".')
    x = atras(E, pid)
    if not provas(E, eu, pid) or not x: _nao(f'você não sabe de ninguém que pague a {_nm(E, pid)}.')
    _gente_aqui(E, eu, pid)                                 # comprar, expor, virar e quitar: cara a cara
    fid = frente_de(E, pid); n = x['n'] + 1; C = T.CAI[j]; ef = _cai_ef(E, pid, j, x); L = []; D = T.DERRUBA; sabe = C['sabe']
    if j == 'comprou':
        q = D['comprar'] * x['paga']
        if _bolsa(E, eu) < q: _nao(f'pede {q} de prata por semana, e a primeira agora.')
        ef += _paga_ef(E, eu, pid, q); ef[1][4][pid]['semana'] = q; L = [f"{_nm(E, pid)} conta a prata duas vezes. {q} por semana, até o Dia {_hoje(E) + D['comprar_dias']}; na semana em que faltar, volta para quem pagava antes."]
    elif j == 'expôs':
        lid = estado.onde(E, eu); m = next((k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and p.get('papel') in ('senhor', 'capitão') and k != pid and p.get('lugar') == lid and not estado.fora(E, k)), None) or _nao('é diante de quem manda, em público: um senhor ou um capitão, no lugar (e que não seja quem recebe).')
        if provas(E, eu, pid) < D['provas']:                # faltou prova: a exposição é a dele
            f = getattr(sys.modules.get('alma'), 'farpa_ef', None); ef = (f(E, pid, 'vergonha') if f else []) or gente.lembra(E, pid, eu, 'me acusou na praça, e não tinha como provar', -3); ef += sabe_ef(E, n, 2) + gente.lembra(E, m, eu, 'acusou sem prova, na minha frente', -2)
            _ap(E, ef, f'{_nm(E, eu)} acusa {_nm(E, pid)} em público, e faltam provas', quem=[eu, pid, m], onde=lid); return f'Faltava uma prova, e foi ela que perguntaram. {_nm(E, pid)} sai da praça de cabeça alta. Quem paga agora sabe o seu nome.'
        ef += _quebra_calar(E, eu, pid)
        L = [f'{_nm(E, m)} olha as três coisas, uma por uma. Em volta de {_nm(E, pid)} a praça se abre, e ninguém chega perto: {C["diz"]}.']; ef += noticias.nova(E, lid, f'{_nm(E, eu)} mostrou na praça quem pagava a {_nm(E, pid)}', 2, ('paga',), ja=ef)
    elif j == 'virou':
        if not _alavanca(E, eu, pid): _nao(f'{_nm(E, pid)} não tem por que ouvir. Falta saber o que lhe pesa, e ter feito alguma coisa por isso; sem ameaça.')
        L = [f'{_nm(E, pid)} não diz que sim. Diz a que horas passa a próxima carroça: até o Dia {_hoje(E) + M.SEMANA}, o que vinha não anda. Continua a receber de quem recebia: {C["sobra"]}.']
    else:
        q = D['quitar'] * x['paga']
        if _bolsa(E, eu) < q: _nao(f'o que {_nm(E, pid)} deve a quem paga são {q} de prata, de uma vez.')
        ef += _paga_ef(E, eu, x['de'], q); L = [f'{q} de prata, e o papel muda de mão. {_nm(E, pid)} o lê, e não sabe onde pôr as mãos. {C["diz"].capitalize()}.']
    ef += gente.lembra(E, pid, eu, {'comprou': 'paga melhor do que ele', 'expôs': 'me tirou tudo na frente de todos', 'virou': 'resolveu o que ninguém resolveu', 'quitou': 'pagou o que eu devia, e não pediu nada'}[j], {'comprou': 1, 'expôs': -4, 'virou': 3, 'quitou': 4}[j])
    ef += sabe_ef(E, n, sabe)
    _ap(E, ef, f'{_nm(E, eu)} mexe com quem paga a {_nm(E, pid)}', quem=[eu, pid], onde=estado.onde(E, eu))
    if fid and j == 'expôs': _anda(E, fid, -2, 'o patrão largou a corda')
    if fid and j == 'quitou': _anda(E, fid, -1, 'ninguém paga mais por isto')
    return '\n'.join(L)
def _quebra_calar(E, eu, pid):
    """quem prometeu calar por esta pessoa (o serviço de uma dívida) e a expõe na praça: a conta que o silêncio pagou volta"""
    c = (_p(E, eu).get('marca') or {}).get('calar') or {}
    if c.get('de') != pid: return []
    import quedas; return [['pessoa', eu, 'marca.calar', 'poe', None]] + quedas.no_ef(E, eu, 'palavra', pid, c.get('n') or 1, 28)[0]
def _alavanca(E, eu, pid):
    """ele sabe o que move esta pessoa, e fez alguma coisa por ela? (com a área 14: uma parte da alma que está na alavanca, e a opinião dela; sem ela, um favor grande)"""
    import gente; o = gente.opiniao(E, pid, eu)[0]; A = sys.modules.get('alma')
    if A and hasattr(A, 'alavanca') and A.de(E, pid): return o >= 3 and any(A.sabe_parte(E, eu, pid, x[0]) for x in A.alavanca(E, pid))
    return o >= 5


def freio(E, fid, f):
    """o que uma frente tem de vencer a mais: a de quem ele comprou, a da mão enquanto dura o contrato, a de quem perdeu o patrão"""
    k = dono_gente(E, f) if f.get('molde') in T.ATRAS['tipos'] else None; c = _caiu(E, k) if k else None; o = _oc(E).get('tramas/oferta') or {}
    if c and c.get('semana') or o.get('sim') and not o.get('fim') and k and ((_atr(E, k) or {}).get('n') or 9) <= 2: return T.DERRUBA['freio']
    if c and c['c'] == 'virou' and avisado(c, _hoje(E)): return T.DERRUBA['freio']
    return {'expôs': 2, 'quitou': 3}.get((c or {}).get('c'), 0)
def avisado(c, d):
    """a semana depois de cada aviso de quem virou (o primeiro é no dia em que virou): o golpe que vinha encontra a porta guardada, e a frente não anda"""
    return d > c['d'] and (d - c['d'] - 1) % T.DERRUBA['aviso'] < M.SEMANA


def _contrata(E, pid, c):
    """o de cima arranja outro: alguém que já vive no mundo, sem laço com ele nem com o personagem, do nível do que caiu para cima. A frente recomeça na mão do novo"""
    import frentes, gente; eu = _eu(E)
    if not _vivo(E, c['de']) or not c.get('molde'): return None
    alvo = c['nivel'] + T.CAI[c['c']]['nivel']; onde = c['onde']
    L = [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') in ('aventureiro', 'ladino', 'capitão') and k != c['de'] and not _atr(E, k) and not _caiu(E, k) and not frente_de(E, k) and _perto(E, onde, p.get('lugar')) <= T.ATRAS['longe'] and not _conhecem(E, k, c['de'])
         and (not eu or gente.afeto(E, k, eu)[0] < 20 and eu not in (p.get('lacos') or {}))]
    if not L: return None
    k = min(L, key=lambda k: (abs((_p(E, k).get('nivel') or 1) - alvo), k)); molde = 'bando' if c['molde'] in ('fio', 'trono', 'guerra', 'guilda') else c['molde']; m = {'bando': {'estrada': _estrada(E, onde)}}.get(molde, {})
    fid = frentes.nasce(E, molde, k, onde, **m); _ap_s(E, [_poe(f'tramas/atras/{k}', dict(de=c['de'], desde=_hoje(E), paga=c['paga'], n=c['n']))], f'{_nm(E, c["de"])} contrata outro: {_nm(E, k)}')
    if (n := T.CAI[c['c']].get('passo')): _anda(E, fid, n, 'quem veio já sabe o serviço')      # no lugar de um morto vem quem não perde tempo
    return fid
def _estrada(E, lid): import regiao; L = sorted(e for e, _ in regiao.estradas(E, lid)); return L[0] if L else None


# ---------- a oferta: a encomenda honesta ----------
def contrato(E, pid):
    """o que ele aceitou fazer para quem paga, enquanto dura: {'de', 'paga', 'prazo', 'i'}, ou None"""
    o = _oc(E).get('tramas/oferta') or {}; return o if o.get('sim') and not o.get('fim') and o.get('eu') == pid else None
def _oferta(E, eu):
    """uma por ano, na ordem: sai se há quem encomende, com prata para um terço da paga"""
    import caixa
    o = _oc(E).get('tramas/oferta') or {}; i = o.get('i', -1) + 1; d = _hoje(E)
    if i >= len(S_['OFERTA']) or o.get('sim') and not o.get('fim') or d - o.get('d', _relogio(E).get('nasceu') or d) < T.OFERTA_R['cada']: return False
    x = S_['OFERTA'][i]; de = de_cima(E, x['degrau'])
    if not de or min(x['paga'], _bolsa(E, de)) < x['paga'] / 3: return False
    paga = min(x['paga'], _bolsa(E, de)); pede, sim, nao = (t.format(obra=x['obra'], paga=paga, prazo=T.OFERTA_R['prazo']) for t in T.OFERTA_T); base = dict(i=i, d=d, de=de, paga=paga, eu=eu)
    ef = {l: [_poe('tramas/letra/oferta', l)] for l in 'ab'}
    return bool(caixa.nova(E, _p(E, eu)['lugar'], pede, d + 14, {'a': sim, 'b': nao}, ef, 'b', motivo='a carta é boa, e ninguém conhece quem a assina', mais=[_poe('tramas/oferta', base)] + _dia_ef(E, True) + fila.marca_ef(E, 'tramas', 'oferta')))
def _l_oferta(E, eu, l):
    o = dict(_oc(E).get('tramas/oferta') or {})
    if l != 'a' or not o or not _vivo(E, o['de']): return
    ef = _paga_ef(E, o['de'], eu, o['paga']); q = ef[1][4] if ef else 0; _ap(E, ef + [_poe('tramas/oferta', dict(o, sim=1, paga=q, prazo=_hoje(E) + T.OFERTA_R['prazo']))], f'{_nm(E, eu)} recebe {q} de prata adiantados por uma encomenda', quem=[eu])
    K = next((k for k in acesos(E) if caso(E, k)['passo'] <= 3), None); _sozinho(E, K) if K else None
def _entrega_oferta(E, eu, iid, o):
    c = contrato(E, eu); it = E['itens']['itens'].get(iid) or {}
    if not c or c.get('peca') or it.get('cat', -1) < S_['OFERTA'][c['i']]['cat'] or o.get('tipo') not in ('forjar', 'outro') or it.get('tipo') == 'arma': return []
    return [f"Serve para a encomenda paga adiantada (`tramas.py decide oferta entrega` leva {it['nome']})."] if _ap_s(E, [_poe('tramas/oferta.serve', iid)], 'a peça serve para a encomenda') is None else []
def _decide_oferta(E, eu, x):
    c = contrato(E, eu) or _nao('você não aceitou encomenda de ninguém.'); O = S_['OFERTA'][c['i']]
    if x == 'entrega':
        i = c.get('serve'); it = E['itens']['itens'].get(i) or {}
        if it.get('dono') != eu: _nao(f"falta a peça: {O['obra']}, {T.CAT[O['cat']]} ou melhor, da sua mão.")
        _ap(E, ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', i, 'dono', 'poe', c['de']], _poe('tramas/oferta', dict(c, fim='entregue', sabe=_hoje(E) + T.OFERTA_R['fim']))], f'{_nm(E, eu)} entrega a encomenda', quem=[eu]); return f"Entregue. O homem honesto agradece, conta as {'grades' if c['i'] == 0 else 'dobras do pano'} e vai embora sem olhar para trás."
    if x in ('rompe', 'romper'):
        if _bolsa(E, eu) < c['paga']: _nao(f"romper é devolver tudo: {c['paga']} de prata.")
        _ap(E, _paga_ef(E, eu, c['de'], c['paga']) + [_poe('tramas/oferta', dict(c, fim='rompeu'))] + sabe_ef(E, O['degrau'], 1), f'{_nm(E, eu)} devolve a paga da encomenda', quem=[eu]); return f"{c['paga']} de prata de volta, e um aperto de mão frio."
    _nao('é `decide oferta entrega` ou `decide oferta rompe`.')
def _mostra_oferta(E, eu, x):
    c = contrato(E, eu) or _nao('você não tem contrato para mostrar.'); pid = _gente_aqui(E, eu, x)
    if _p(E, pid).get('papel') != 'escriba' and not caderno.sabe(_p(E, eu), 'caso/junto@' + S_['OFERTA_JUNTO']): return f'{_nm(E, pid)} lê até o fim. "Está tudo certo. Certo demais, talvez. Eu mostraria a quem lê papel o dia inteiro."'
    k = de_cima(E, S_['OFERTA'][c['i']]['degrau']); _ap(E, caderno.aprende(E, eu, 'caso/contrato', 'O nome no contrato é de um homem que só empresta o nome. Quem paga é outro, e não costuma pagar por coisa honesta.'), f'{_nm(E, eu)} manda ler o contrato', quem=[eu, pid]); return f'{_nm(E, pid)} põe o dedo no nome do intermediário. "Este só empresta o nome. Quem paga é outro, e não costuma pagar por coisa honesta." Romper custa {c["paga"]} de prata.'


# ---------- a virada do dia ----------
def _sozinho(E, K):
    """o caso anda um passo sem ele: a primeira coisa do "sem você", antes da hora"""
    c = caso(E, K); L = S_['TEXTOS'][K]['sem_voce'][1]; n = c.get('andou') or 0
    if n >= len(L) - 1 and n: return
    _ap_s(E, [_grava(K, {**{a: b for a, b in c.items() if a != 'sozinho'}, 'andou': n + 1})], f"o caso anda sem ele: {T.CASOS[K]['nome']}"); faz(E, f'mundo/trama/{K}', L[n:n + 1], _eu(E), T.CASOS[K]['onde'], T.CASOS[K]['nome'])


def _acorda(E, eu):
    """o caso que acorda: com menos de dois acesos, um cujo sinal já existe, com a vez na fila de todos. Primeiro o do lugar dele, depois os de perto, depois o que espera há mais tempo. Devolve True se quer e não pode"""
    x = _relogio(E); n = x.get('quantos') or 0      # o primeiro duas semanas depois da entrada, os seguintes cada vez mais espaçados
    if len(acesos(E)) >= R['acesos'] or not _pode_pista(E) or _hoje(E) - (x.get('acorda') or x.get('nasceu') or _hoje(E)) < R['acorda'][min(n, len(R['acorda']) - 1)]: return False
    A = {k: y for y, _, k in (_tramas().agenda(E, 'caso') if hasattr(_tramas(), 'agenda') else ())}      # os que o Mestre marcou não acordam antes da data, e vencida a data vão à frente
    L = []; onde = _lugar(E, eu); d = _hoje(E); n0 = n
    for K, x in T.CASOS.items():
        c = caso(E, K)
        if not existe(K, E) or A.get(K, d) > d or c and (c['passo'] or c.get('volta', 0) > d) or not como(E, eu, x['acende']) and not (c or {}).get('volta'): continue
        s = _perto(E, onde, x['onde']); cm = como(E, eu, x['p1'], K)
        if s > R['perto'] and not cm: continue               # de longe, só o que já chegou a ele
        L.append((0 if K in A else 1, A.get(K, 0), 0 if s == 0 else 1 if s <= R['perto'] else 2, (_oc(E).get('tramas/espera') or {}).get(K, d), K, cm))
    novos = {k: d for *_, k, _ in L if k not in (_oc(E).get('tramas/espera') or {})}
    if novos: _ap_s(E, [_poe('tramas/espera', {**(_oc(E).get('tramas/espera') or {}), **novos})], 'há casos à espera')
    if not L: return False
    if not fila.vez(E, 'tramas') or not _calmo(E): return True
    *_, K, cm = min(L, key=lambda x: x[:5]); v = caso(E, K) or {}; c = dict(passo=1, p=dict(v.get('p') or {}), desde=v.get('desde', d), ult=d, disse=v.get('disse'), rumo=None, fim=None)
    g = (_oc(E).get('tramas/guarda') or {}).get(K) or []; ef = [_grava(K, c)]
    for n in ['1'] + list(g):
        if n not in c['p']: c['p'][n] = [d, (cm or 'dizem') if n == '1' else 'soube']; ef += caderno.aprende(E, eu, f'caso/{K}@{n}', _texto(E, K, n))
    c['passo'] = min(3, len(c['p'])); ef += [_poe(f'tramas/guarda.{K}', None)] if g else []; W = {k: x for k, x in (_oc(E).get('tramas/espera') or {}).items() if k != K}
    _ap(E, ef + [_poe('tramas/espera', W or None)] + _rel_ef(pista=d, acorda=d, quantos=n0 + 1) + fila.marca_ef(E, 'tramas', K), f"na rua: {T.CASOS[K]['ouve']}", quem=[eu], onde=T.CASOS[K]['onde']); return False


def _anda_casos(E, eu):
    """a vida dos casos acesos: o tempo sem ele, o rival que corre, o palpite errado, a conta que vence. O que é consequência sai um por dia"""
    d = _hoje(E)
    for K in acesos(E):
        c = caso(E, K); x = T.CASOS[K]
        if c.get('corre') and d >= c['corre'][1] and c['passo'] == 4:
            k = c['corre'][0]; _ap_s(E, [_grava(K, {a: b for a, b in c.items() if a != 'corre'})], 'o rival correu')
            if _vivo(E, k) and _r(E, 'corre', K).randrange(T.RIVAL_FECHA[1]) < T.RIVAL_FECHA[0]: _rival_fecha(E, K, k); continue
            c = caso(E, K)
        if c.get('sozinho') and d >= c['sozinho']: _sozinho(E, K); c = caso(E, K)
        if c['passo'] == 4:
            if d > c['conta'] and _cabe(E): _sem_voce(E, K); _ap_s(E, _dia_ef(E), 'a conta do caso venceu')
            continue
        q = d - c['ult']
        if c['passo'] == 1:
            if q >= x['sem']: _ap_s(E, [_grava(K, dict(passo=0, p=c['p'], desde=c['desde'], ult=c['ult'], volta=d + R['volta'], **({'disse': c['disse']} if c.get('disse') else {})))], f"o caso dorme: {x['nome']}")
            continue
        if q >= x['sem'] and _cabe(E):
            k = _rival_perto(E, K)
            if k and _r(E, 'rival', K).randrange(T.RIVAL_FECHA[1]) < T.RIVAL_FECHA[0]: _rival_fecha(E, K, k)
            else: _sem_voce(E, K)
            _ap_s(E, _dia_ef(E), 'um caso acaba sem ele')
        elif q >= x['sem'] // 2 and not c.get('meio') and _cabe(E):
            ef = [_grava(K, dict(c, meio=d))]; t = f"{x['ouve'][0].upper() + x['ouve'][1:]}: ainda se fala nisso {_em(E, x['onde'])}, e já dizem que {x['dizem']}"
            _ap(E, ef + _dia_ef(E) + noticias.nova(E, x['onde'], t, 2, ('caso', K), ja=ef), f"o caso continua sem ele: {x['nome']}", onde=x['onde'])
    if eu and _pode_pista(E) and _cabe(E):                   # a pista da semana: o que ele já fez, ou o que a rua traz
        n = _relogio(E).get('pista'); L = tenta(E, eu)
        if _relogio(E).get('pista') != n: _ap_s(E, _dia_ef(E), 'a pista da semana'); _nota(E, L); return
        _nota(E, L); L = _rua(E, eu)
        if L: _ap_s(E, _dia_ef(E), 'a rua trouxe uma pista'); _nota(E, L)
    for K in acesos(E):
        if eu and caso(E, K)['passo'] == 3: _nota(E, _confere(E, eu, K))
    if eu and _mrec(E, eu): _nota(E, _mconfere(E, eu))


def _nota(E, L):
    """o que chegou a ele na virada do dia: vai à tela do ato que o virou"""
    if L and isinstance(E.get('turno'), dict): E['turno'].setdefault('notas', []).extend(L)


def _rua(E, eu):
    """28 dias sem pista nova: a próxima vem pela rua, como `dizem`. Uma por conferir de cada vez, por caso; as que já não têm como chegar, a rua traz mesmo assim"""
    d = _hoje(E); onde = _lugar(E, eu)
    for K in sorted(acesos(E), key=lambda k: caso(E, k)['ult']):
        c = caso(E, K); f = _faltam(c)
        if c['passo'] > 2 or not f or d - c['ult'] < R['rua'] or (c.get('trava') or 0) > d or _perto(E, onde, T.CASOS[K]['onde']) > R['perto']: continue
        viva = [n for n in f if alcanca(E, _gat(K, n))]
        if viva and any(v[1] == 'dizem' for v in c['p'].values()): continue
        return solta(E, eu, K, next((n for n in f if n not in viva), f[0]), 'dizem')
    m = _mrec(E, eu); f = _mfaltam(E, eu)
    if m and f and m.get('primeira') and d - (m.get('ultp') or m['primeira'][1]) >= R['rua']:
        viva = [x for x in f if alcanca(E, _mpista('%s.%s' % x)[1])]
        if not viva or not any(v[1] == 'dizem' and k.startswith(f"{m['v'] + 1}.") for k, v in m['p'].items()): v, n = next((x for x in f if x not in viva), f[0]); return _msolta(E, eu, f'{v}.{n}', 'dizem')
    return []


def _fonte_viva(E, eu, m):
    """quem solta a marca hoje, das fontes de FONTE_MARCA: a da área 14 e a da área 3, lidas do registro delas; e, se nenhuma a soltou no prazo, a rua. As das áreas 9 e 16 chamam marca_vista elas mesmas (o que cada uma é está no arquivo do Mestre)"""
    ja = [m['primeira'][0]] + (m.get('eco') or []) if m.get('primeira') else []; c = _oc(E).get('alma/copia') or {}; k = c.get('de')
    if k in S_['FONTE_MARCA'] and k not in ja and _lugar(E, eu) == c.get('lid'): return k
    k = next((k for k in S_['FONTE_MARCA'] if k not in ja and como(E, eu, f'fim:{k}')), None)
    if k: return k
    return 'rua' if not ja and _hoje(E) - (m.get('desde') or _relogio(E).get('nasceu') or 0) >= T.MARCA_R['espera'] and _cabe(E) else None
def _anda_marca(E, eu):
    import caixa, frentes, gente
    m = _mrec(E, eu); d = _hoje(E); MP = S_['MARCA_PAPEIS']
    if not m:
        if eu and marca_cabe(E, eu): _ap_s(E, [_mgrava(eu, dict(v=0, p={}, ult=None, fim=None, desde=d))], 'a marca do mestre começa a contar')
        return
    if not m.get('fim') and (f := _fonte_viva(E, eu, m)): marca_vista(E, f); return
    if m.get('fim') or not m.get('tres') or m.get('escolheu'): return
    l = _oc(E).get('tramas/letra/marca')
    if l:
        pede, F = MP['opcoes'][l]; _ap_s(E, [_poe('tramas/letra/marca', None)], 'a escolha')
        cabe = como(E, eu, pede, 'marca') and sum(int(x[3]) for x in _faz_de(F) if x[0] == 'prata') <= _bolsa(E, eu)
        if not cabe: _nota(E, ['O que você escolheu ainda não se cumpre: a pergunta volta.']); _ap_s(E, [_mgrava(eu, dict(m, pediu=None))], 'a escolha não coube'); return
        _ap_s(E, [_mgrava(eu, dict(m, escolheu=[l, d]))] + ([['pessoa', eu, 'fama', 'soma', -min(T.MARCA_R['fama'], _p(E, eu).get('fama') or 0)]] if l == 'c' and _p(E, eu).get('fama') else []), 'ele escolhe o que fazer da chave'); faz(E, 'trama/marca/tres', F, eu, _p(E, eu)['lugar'], 'o que ele fez da chave'); return
    if not m.get('pediu') and _cabe_caixa(E):
        t, O = T.ESCOLHA; ef = {l: [_poe('tramas/letra/marca', l)] for l in O}
        if caixa.nova(E, _p(E, eu)['lugar'], t, d + 28, O, ef, 'd', motivo='enquanto você não escolhe, o outro anda dobrado', mais=[_mgrava(eu, dict(m, pediu=d))] + _dia_ef(E, True)): m = _mrec(E, eu)
    if d > m['tres'] and (d - m['tres']) % T.MARCA_R['dobro'] == 0 and MP['frente'] in frentes.ativas(E): frentes.passo(E, MP['frente'], 'ele demora a escolher')


def _anda_paga(E, eu):
    """a paga da semana sai da bolsa de quem paga; o que cada queda deixou correndo; o que o de cima sabe; a pergunta; a oferta"""
    import caixa, gente
    d = _hoje(E); ef = []; sem = d % 7 == T.ATRAS['semana']
    if d % 7 == 0 or not _todos(E): ef += _escada_ef(E)
    gasto = {}; pode = lambda k: min(_bolsa(E, k) - T.ATRAS['minimo'], _bolsa(E, k) // T.ATRAS['folha']) - gasto.get(k, 0)      # ninguém se arruína para pagar a outro: um vinte avos da bolsa por semana, e nada abaixo de 60; o resto fica a dever
    if sem:
        for k, x in _todos(E):
            if not x.get('de'): continue
            if not _vivo(E, k): continue
            if not _vivo(E, x['de']):                         # o de cima morreu: o cargo passa a quem o herda, ou a corda fica solta
                h = _herdeiro_do_cargo(E, x['de']); ef.append(_poe(f'tramas/atras/{k}', dict(x, de=h) if h else dict(de=None))); continue
            q = min(x['paga'], pode(x['de']))
            if q > 0: ef += [['pessoa', x['de'], 'moedas', 'soma', -q], ['pessoa', k, 'moedas', 'soma', q]]; gasto[x['de']] = gasto.get(x['de'], 0) + q
        for k, c in (_oc(E).get('tramas/caiu') or {}).items():      # quem virou continua a receber de quem recebia, para o outro não perceber
            q = min(c['paga'], pode(c['de'])) if c['c'] == 'virou' and _vivo(E, k) and _vivo(E, c['de']) else 0
            if q > 0: ef += [['pessoa', c['de'], 'moedas', 'soma', -q], ['pessoa', k, 'moedas', 'soma', q]]; gasto[c['de']] = gasto.get(c['de'], 0) + q
    _ap_s(E, ef, 'quem paga, paga'); C = dict(_oc(E).get('tramas/caiu') or {})
    for k, c in list(C.items()):
        novo = c; D = T.DERRUBA
        if c['c'] == 'comprou' and sem and d > c['d']:
            if d >= c['volta'] or not eu or not _vivo(E, k) or _bolsa(E, eu) < c['semana']: _volta(E, k, c, C); _nota(E, [f'{_nm(E, k)} voltou para quem pagava antes.'] if eu and _vivo(E, k) else []); continue
            _ap(E, _paga_ef(E, eu, k, c['semana']), f"{_nm(E, eu)} paga a semana de {_nm(E, k)}: {c['semana']} de prata", quem=[eu, k])
        elif c['c'] == 'virou' and d > c['d'] and (d - c['d']) % D['aviso'] == 0:
            r = _r(E, 'virou', k)
            if not _vivo(E, k): C.pop(k); _ap_s(E, [_poe('tramas/caiu', C or None)], 'o que virou morreu'); continue
            if r.randrange(D['descobre']) == 0 and _vivo(E, c['de']):
                C.pop(k); foge = not eu or r.randrange(2) == 0 or _querido(E, k, eu)      # gente de quem ele gosta foge; nunca morre daqui
                _ap_s(E, [_poe('tramas/caiu', C or None)] + ([['pessoa', k, 'lugar', 'poe', _p(E, eu)['lugar']]] if foge and eu and not estado.fora(E, k) else _some_ef(E, k, 0)), f'descobriram {_nm(E, k)}')
                _nota(E, [f'{_nm(E, k)} bate à sua porta, sem bagagem: descobriram.' if foge and eu else f'Ninguém mais vê {_nm(E, k)}.']); continue
            f = (E['mundo'].get('frentes') or {}).get(c.get('fid')) or {}
            if eu and not f.get('fim') and f.get('passo', 9) < len(f.get('passos') or []): _nota(E, [f"{_nm(E, k)}: " + r.choice(T.AVISA).format(x=f['passos'][f['passo']]) + T.AVISA_FIM.format(d=d + M.SEMANA)])
        elif c['c'] in ('matou', 'expôs') and c.get('volta') and d >= c['volta']:
            C.pop(k); _ap_s(E, [_poe('tramas/caiu', C or None)], 'o de cima procura outro'); _contrata(E, k, c)
        elif c['c'] == 'quitou' and c.get('volta') and d >= c['volta'] and _cabe_caixa(E):
            C[k] = {a: b for a, b in c.items() if a != 'volta'}; _pergunta(E, eu, c['n'] + 1, T.CONVERSA, 'conversa', [_poe('tramas/caiu', C)])
    if eu:
        S = _oc(E).get('tramas/sabem') or {}; feitas = _oc(E).get('tramas/pergunta') or {}; n = next((n for n in S if S[n] >= 3 and d - feitas.get(n, -9999) >= T.SABE['desce'] and de_cima(E, int(n))), None)
        if n and _cabe_caixa(E): _pergunta(E, eu, int(n), T.PERGUNTA, 'sabem', [_poe('tramas/pergunta', {**feitas, n: d})])
        for l in [x for x in _oc(E) if x.startswith('tramas/letra/') and x != 'tramas/letra/marca']: v = _oc(E)[l]; _ap_s(E, [_poe(l, None)], 'a resposta se cumpre'); _letra(E, eu, l[13:], v)
        o = _oc(E).get('tramas/oferta') or {}
        if o.get('sabe') and d >= o['sabe'] and _cabe(E):
            x = S_['OFERTA'][o['i']]; q = {a: b for a, b in o.items() if a not in ('sabe', 'serve')}; _ap(E, [_poe('tramas/oferta', q)] + _dia_ef(E) + noticias.nova(E, _lugar(E, eu), f"A encomenda que saiu da forja de {_nm(E, eu)} ({x['obra']}): {x['fim']}", 2, ('paga',)), 'sabe-se para que era a encomenda')
        elif o.get('sim') and not o.get('fim') and d > o.get('prazo', d):
            _ap(E, _paga_ef(E, eu, o['de'], o['paga']) + [_poe('tramas/oferta', dict(o, fim='venceu'))] + sabe_ef(E, S_['OFERTA'][o['i']]['degrau'], 1), 'a encomenda venceu sem a peça, e a paga volta', quem=[eu]); _nota(E, ['O homem honesto vem buscar a prata da encomenda que não saiu.'])


def _querido(E, k, eu): import gente, tabelas_lacos as TL; return bool(eu) and (eu in (_p(E, k).get('lacos') or {}) or k in (_p(E, eu).get('lacos') or {}) or gente.afeto(E, k, eu)[0] >= TL.AMIGO)
def _quem_ama(E, eu):
    import gente; L = [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and k != eu and _querido(E, k, eu)]; return max(L, key=lambda k: (gente.afeto(E, k, eu)[0], k), default=None)
def _herdeiro_do_cargo(E, m):
    p = _p(E, m); return max((k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and not q.get('jogador') and q.get('lugar') == p.get('lugar') and q.get('papel') == p.get('papel')), key=lambda k: (_p(E, k).get('nivel') or 0, k), default=None) if p.get('papel') in ('senhor', 'mestre de guilda', 'capitão') else None
def _volta(E, k, c, C):
    f = (E['mundo'].get('frentes') or {}).get(c.get('fid')) or {}; solta = [['mundo', 'frentes', c['fid'], 'ult', 'poe', _hoje(E)]] if f and not f.get('fim') else []      # o tempo parado não vira pressão: a frente recomeça de onde estava
    C.pop(k, None); _ap_s(E, [_poe('tramas/caiu', C or None)] + solta + ([_poe(f'tramas/atras/{k}', dict(de=c['de'], desde=_hoje(E), paga=c['paga'], n=c['n']))] if _vivo(E, k) and _vivo(E, c['de']) else []), f'{_nm(E, k)} volta para quem pagava')
def _pergunta(E, eu, n, texto, k, mais):
    """a pergunta educada: chega sempre ANTES de qualquer coisa a quem ele ama, com 14 dias"""
    import caixa; q = de_cima(E, n) or next((x['de'] for _, x in _todos(E) if x.get('n') == n - 1 and _vivo(E, x.get('de'))), None); g = _quem_ama(E, eu); t, a, b = texto; conhece = caderno.sabe(_p(E, eu), f'caso/degrau{n}') and q
    if not q: _ap_s(E, mais, 'ninguém para perguntar'); return
    return caixa.nova(E, _p(E, eu)['lugar'], t.format(quem=_nm(E, q) if conhece else 'alguém que não assina', gente=_nm(E, g) if g else 'todos os seus'), _hoje(E) + T.SABE['prazo'], {'a': a, 'b': b}, {l: [_poe(f'tramas/letra/{k}', [l, n, g])] for l in 'ab'}, 'b', motivo='veio num papel dobrado, sem pressa', mais=list(mais) + _dia_ef(E, True))
def _indaga(E, eu):
    """o silêncio que um rumo cobrou: no dia, quem guarda o lugar (ou quem o rumo diz) pergunta, e o personagem responde pela caixa. Calar é o padrão, e também tem preço"""
    import caixa; L = _oc(E).get('tramas/indaga') or []; x = next((x for x in L if x[2] <= _hoje(E)), None)
    if not x or not eu or not _cabe_caixa(E): return
    k, de, _, lid, caso_ = x; mais = [_poe('tramas/indaga', [y for y in L if y is not x] or None)]
    q = k if k in E['gente'] and _vivo(E, k) and k != eu else max((g for g, p in E['gente'].items() if p.get('estado') == 'vivo' and g not in (eu, de) and p.get('lugar') == lid and p.get('papel') != 'criança' and not estado.fora(E, g)), key=lambda g: (_p(E, g).get('papel') in ('guarda', 'capitão', 'senhor'), _p(E, g).get('nivel') or 0, g), default=None)
    if not q: _ap_s(E, mais, 'ninguém para perguntar'); return
    t, a, b = T.INDAGA; caixa.nova(E, q, t.format(quem=_nm(E, q), caso=caso_), _hoje(E) + T.INDAGA_R['prazo'], {'a': a.format(de='quem foi' if de == eu else _nm(E, de)), 'b': b}, {l: [_poe(f'tramas/letra/indaga-{de}', [l, q, de])] for l in 'ab'}, 'b', motivo='calar desgosta quem pergunta; contar, quem confiou' if de != eu else 'calar desgosta quem pergunta; contar também, e menos', mais=mais + _dia_ef(E, True))
def _l_indaga(E, eu, l, q, de):
    import gente; f = getattr(sys.modules.get('alma'), 'farpa_ef', None); R_ = T.INDAGA_R; ef = []
    if l == 'b': ef = gente.lembra(E, q, eu, 'perguntei o que houve, e ficou calado', R_['cala']) if _vivo(E, q) else []
    elif de == eu: ef = gente.lembra(E, q, eu, 'era da própria forja, e disse', R_['sua']) if _vivo(E, q) else []
    else:
        ef = gente.lembra(E, q, eu, 'perguntei o que houve, e me contou', R_['conta']) if _vivo(E, q) else []
        if _vivo(E, de): ef += (f(E, de, 'segredo_solto', quem=None, ja=ef) if f else []) or gente.lembra(E, de, eu, 'contou o que eu pedi que calasse', -3)
    _ap_s(E, ef, 'a resposta de quem calava'); _nota(E, [f'{_nm(E, q)} ouviu o nome de {_nm(E, de)}, e a esta hora ele já corre.' if l == 'a' and de != eu else f'{_nm(E, q)} ouviu, e não disse nada.' if l == 'a' else f'{_nm(E, q)} esperou a resposta até o fim, e foi embora sem ela.'])
def _letra(E, eu, k, v):
    if k.startswith('indaga-'): return _l_indaga(E, eu, *v)
    if k == 'oferta': return _l_oferta(E, eu, v)
    l, n, g = v; S = _oc(E).get('tramas/sabem') or {}
    if l == 'a': _ap_s(E, [_poe('tramas/sabem', {**S, str(n): max(0, S.get(str(n), 0) - (2 if k == 'sabem' else 1))})] + ([_poe('tramas/palavra', dict(n=n, ate=_hoje(E) + 182))] if k == 'sabem' else []), 'ele deu a palavra')
    elif k == 'sabem':                                      # a recusa é o começo da briga: quem ele ama sai da cidade por uns dias, assustado e vivo, e a mão anda
        _ap_s(E, _some_ef(E, g, 28) if g else [], 'a briga começa'); f = next((frente_de(E, q) for q, x in _todos(E) if atras(E, q) and frente_de(E, q)), None); _anda(E, f, 1, 'ele não deu a palavra') if f else None
        if g: _nota(E, [f'{_nm(E, g)} fechou a casa e foi passar uns dias longe. Não disse com medo de quê.'])


def _anda_sobras(E, eu):
    """o que um rumo deixou correndo: quem volta, a acusação que chega, o preço que passou, o peso de uma lasca ou de uma noite"""
    import gente
    oc = _oc(E); d = _hoje(E); ef = []
    for k, ate in (oc.get('tramas/somem') or {}).items():
        if d >= ate: m = (_p(E, k).get('marca') or {}).get('some'); ef += [_poe(f'tramas/somem.{k}', None)] + ([['pessoa', k, 'marca.some', 'poe', None]] if isinstance(m, dict) and m.get('caso') and _vivo(E, k) else [])
    for ch in ('tramas/preco', 'tramas/torto'):
        x = oc.get(ch) or {}; y = {k: v for k, v in x.items() if (v[1] if isinstance(v, list) else v) > d}
        if x and x != y: ef.append(_poe(ch, y or None))
    A = oc.get('tramas/acusou') or []; ja = [x for x in A if x[2] <= d]
    if ja and eu:
        f = getattr(sys.modules.get('alma'), 'farpa_ef', None)
        for alvo, q, _, K in ja: ef += (f(E, alvo, 'vergonha', quem=None, ja=ef) if f else []) or gente.lembra(E, alvo, eu, 'disse de mim uma coisa que eu não fiz', -3)
        _nota(E, [f'{_nm(E, x[0])} já sabe o que você disse a {_nm(E, x[1])}.' for x in ja if _vivo(E, x[0])])
    if ja: ef.append(_poe('tramas/acusou', [x for x in A if x[2] > d] or None))
    P = oc.get('tramas/pesos') or []; Q = []; car = {}; N = []
    for x in P:
        if x['b'] == 'noite' and eu and _p(E, eu).get('lugar') == x['onde'] and estado.onde(E, eu) in (x['onde'], (estado.descida(E, eu) or {}).get('sala')): x = dict(x, foi=d)      # o dia virou com ele ali: a noite do mês está dada
        if d < x['prox'] or not eu: Q.append(x); continue
        x = dict(x, v=x['v'] - 1, prox=d + x['d'])
        if x['b'] == 'noite':
            if x.get('foi', -1) <= d - x['d']: ef.append(['pessoa', eu, 'sono', 'soma', T.NOITE['sono']]); N.append('O mês passou sem a noite prometida. Você acorda mais de uma vez com a mesma batida de porta.')
        else:
            tem = (_p(E, eu).get('carga') or {}).get(x['b'], 0) - car.get(x['b'], 0)
            if tem >= x['n']: ef.append(['pessoa', eu, f"carga.{x['b']}", 'soma', -x['n']]); car[x['b']] = car.get(x['b'], 0) + x['n']
            elif (_p(E, eu).get('carga') or {}).get('sal', 0) - car.get('sal', 0) >= x['n']: ef.append(['pessoa', eu, 'carga.sal', 'soma', -x['n']]); car['sal'] = car.get('sal', 0) + x['n']      # aceita sal quando não há ferro (a página dela diz)
            else:
                i = next((i for i, it in E['itens']['itens'].items() if it.get('dono') == eu and it.get('uso') == 'arma'), None); q = min(5, max(0, E['itens']['itens'][i]['dur'][0] - 1)) if i else 0
                if q: ef.append(['item', i, 'dur', 'soma', -q])
                _nota(E, ['A lasca não achou ferro na carga, e mordeu a peça que você traz na mão.' if q else 'A lasca não achou ferro, e passou a noite a estalar.'])
        if x['v'] > 0: Q.append(x)
    if P != Q: ef.append(_poe('tramas/pesos', Q or None))
    _ap_s(E, ef, 'o que ficou correndo'); _nota(E, N) if N else None


def virada(E):
    """o dia virou. Uma vez por dia, chame quem chamar"""
    if not G.vale(E): return
    if E.get('_casos_dia') == (_hoje(E), id(E['mundo'])): return
    E['_casos_dia'] = (_hoje(E), id(E['mundo'])); eu = _eu(E)
    if not _relogio(E).get('nasceu'): _ap_s(E, _rel_ef(nasceu=_hoje(E)), 'os casos começam a contar')
    _anda_sobras(E, eu); _anda_paga(E, eu); _indaga(E, eu)
    if not eu: return
    if _acorda(E, eu): _ap_s(E, fila.espera_ef(E, 'tramas'), 'um caso espera a vez')
    elif _hoje(E) % 7 == 3 and _cabe_caixa(E) and fila.vez(E, 'tramas'): _oferta(E, eu)
    _anda_casos(E, eu); _anda_marca(E, eu)


# ---------- as telas ----------
def _curto(E, K):
    c = caso(E, K); d = _hoje(E); n = len(c['p'])
    return f"{T.CASOS[K]['nome']} ({'a conta, até o Dia ' + str(c['conta']) if c['passo'] == 4 else _s(n, 'pista') + ', há ' + _s(d - c['ult'], 'dia') if d > c['ult'] else _s(n, 'pista') + ', hoje'})"
def mesa(E):
    """até 90 bytes (dois casos, ou um e o nome do outro)"""
    if not G.vale(E) or not acesos(E): return []
    L = sorted(acesos(E), key=lambda k: (-(caso(E, k)['passo'] == 4), -caso(E, k)['ult'])); t = 'Casos: ' + ' · '.join(_curto(E, k) for k in L)
    for x in (t, 'Casos: ' + ' · '.join([_curto(E, L[0])] + [T.CASOS[k]['nome'] for k in L[1:]]), 'Casos: ' + _curto(E, L[0]) + (' · mais 1' if len(L) > 1 else '')):
        if len(x.encode()) <= 90: return [x]
    return [f'Casos: {len(L)} abertos (`tramas.py ver`)']
def voce(E):
    if not G.vale(E): return []
    eu = _eu(E); d = _hoje(E); L = []; m = _mrec(E, eu) or {}
    for K in acesos(E):
        c = caso(E, K)
        if c['passo'] == 4 and c['conta'] - d <= 7: L.append(f"{T.CASOS[K]['nome']}: {'faltam ' + _s(c['conta'] - d, 'dia') if c['conta'] > d else 'é hoje'} para decidir (`tramas.py ver {K}`)")
    if (m.get('duvida') or 0) > d: L.append(f"a sua marca está em dúvida até o Dia {m['duvida']}: antes de vender, uma conversa na praça")
    for x in _oc(E).get('tramas/pesos') or []:
        if x['b'] == 'noite' and x['prox'] - d <= 7 and x.get('foi', -1) <= x['prox'] - x['d']: L.append(f"a noite deste mês, {_em(E, x['onde'])}: até o Dia {x['prox'] - 1}")
    if (o := contrato(E, eu)): L.append(f"a encomenda paga adiantada vence no Dia {o['prazo']}")
    return L
def retomar(E):
    return [f"Casos abertos: {' · '.join(_curto(E, k) for k in acesos(E))} (`tramas.py ver`)"] if G.vale(E) and acesos(E) else []


def ver(E, eu, K=None):
    """sem K: a lista do que está aberto, a marca e quem paga; com K: o caso inteiro, como ele o sabe"""
    p = _p(E, eu)
    if K == 'marca': return ver_marca(E, eu)
    if K:
        K, c = _aceso(E, K); x = T.CASOS[K]; L = [f"{x['nome']} ({_em(E, x['onde'])})" + ('' if c['passo'] == 5 else f". Todo mundo conclui: {x['dizem']}.")]
        L += [f"  {n}) [{c['p'][n][1]}, Dia {c['p'][n][0]}] {_texto(E, K, n)}" for n in sorted(c['p'])]
        if c['passo'] == 5:
            r = next((r for r in S_['RUMOS'][K] if r['k'] == c['fim'][0]), None); L.append(f"  Acabou no Dia {c['fim'][1]}: " + (S_['TEXTOS'][K]['sem_voce'][0] if not r else r['tela'] if c['fim'][2] == eu else f"{_nm(E, c['fim'][2])} chegou antes" + (f" ({r['rua']})" if r['rua'] else '')).rstrip('.') + '.')
        elif c['passo'] == 4: L += [f"  A virada: {_of(E, S_['TEXTOS'][K]['virada'])}", f"  Até o Dia {c['conta']}:"] + _rumos(E, eu, K)
        else:
            q = [T.QUEM_VE[x['fontes'][int(n) - 1]] for n in _faltam(c)]; L.append(f"  Falta uma coisa: ? (talvez {'ajudem' if len(set(q[:2])) > 1 else 'ajude'}: {', '.join(dict.fromkeys(q[:2]))})")
            if c.get('disse'): L.append(f"  Você disse o que achava a {_nm(E, c['disse'][0])}, no Dia {c['disse'][2]}, e não era.")
            elif len(_firmes(c)) >= 2: L.append(f"  Já dá para dizer o que acha, uma vez só: `tramas.py diz {K}`")
        return '\n'.join(L)
    L = [_curto(E, k) + f': `tramas.py ver {k}`' for k in acesos(E)]; F = [k for k in T.CASOS if tem_fim(E, k)]
    if F: L.append('Acabados: ' + ' · '.join(T.CASOS[k]['nome'] for k in F))
    if (_mrec(E, eu) or {}).get('p'): L.append('A marca do mestre: `tramas.py ver marca`')
    L += [f"{_nm(E, k)} {T.PAGA_T}: {provas(E, eu, k)} de {T.DERRUBA['provas']} provas; quem paga: {_nm(E, x['de']) if caderno.sabe(p, 'caso/degrau%d' % (x['n'] + 1)) else '?'} (`tramas.py derruba {k} comprar|expor|virar|quitar`: comprar são {T.DERRUBA['comprar'] * x['paga']} por semana, quitar são {T.DERRUBA['quitar'] * x['paga']} de uma vez)" for k, x in _todos(E) if atras(E, k) and provas(E, eu, k)]
    return '\n'.join(L) or 'Nada aberto que você saiba.'
def ver_marca(E, eu):
    m = _mrec(E, eu)
    if not m or not m['p'] and not m['v']: return 'Da marca do mestre você ainda não sabe nada além do que o fio diz (`fio.py ver`).'
    L = [f"A marca do mestre: {m['v']} de ?"] + [f"  {v}. {S_['MARCA'][v]['virada'] or S_['MARCA'][v]['nome']}" for v in range(1, m['v'] + 1)]
    L += [f"  {k}) [{x[1]}, Dia {x[0]}] {_mpista(k)[2]}" for k, x in sorted(m['p'].items()) if int(k.split('.')[0]) > m['v']]
    if m.get('fim'): return '\n'.join(L + [f"  Acabou no Dia {m['fim'][1]}: {m['fim'][0]}."])
    if _mpronta(E, eu): x = S_['MARCA'][m['v'] + 1]; L.append(f"  Há uma porta aberta. Passar cobra: {_cobra_diz(x['cobra'])}. (`tramas.py decide marca passa`)")
    elif m['v'] < 7 and all(f"{m['v'] + 1}.{i}" in m['p'] for i in (1, 2, 3)): L.append('  Falta coragem de alguma coisa: ?')
    if m['v'] >= 6: L.append('  ' + ' · '.join(f"{k}: pede {f['pede']}" for k, f in S_['FINS_MARCA'].items()) + ' (`tramas.py decide marca FIM`)')
    i = S_['MARCA_PAPEIS']['inimigo']
    if _vivo(E, i) and not como(E, eu, f'ouve:{i}') and m['v'] >= 1: L.append(f'  {_nm(E, i)}: ainda não se falaram (`tramas.py ouve {i}`, no mesmo lugar e em paz)')
    return '\n'.join(L)
def _cobra_diz(x): k = x.partition(':')[0]; return {'acorda': 'alguma coisa muito longe ouve a batida', 'duvida': 'duas semanas de dúvida sobre as suas peças', 'sabem': 'alguém fica sabendo de você'}.get(k, x or 'escolher, e fechar as outras duas')


def mestre(E, K=None):
    """a verdade: do caso, ou uma linha por caso aceso (SÓ O MESTRE)"""
    if K:
        K = _K(K) or _nao('não há esse caso.'); c = caso(E, K); t = S_['TEXTOS'][K]
        return '\n'.join([f"SÓ O MESTRE. {T.CASOS[K]['nome']} [{K}], passo {c['passo'] if c else 'nenhum'}", f"a verdade: {_of(E, t['verdade'])}"] + [f"  pista {n} [{_gat(K, n)}]{' (morta: a rua traz)' if not alcanca(E, _gat(K, n)) else ''} s={t['s'][n - 1]}: {_texto(E, K, n)}" for n in (1, 2, 3, 4)]
                         + [f"a certa: {t['suspeitas'][0][2]}", f"a virada: {_of(E, t['virada'])}", f"sem você: {t['sem_voce'][0]}"] + [f"  {r['k']}: {r['tela']} (pede {r['pede'] or 'nada'}; {', '.join(r['faz'])}); depois: {r['depois']}" for r in S_['RUMOS'][K]])
    eu = _eu(E); m = _mrec(E, eu) or {}; L = so_mestre(E) + [f"{_nm(E, k)} [{k}] recebe {x['paga']} por semana de {_nm(E, x['de'])} (degrau {x['n']}: quer {T.DEGRAUS[x['n'] - 1]['quer']}; {T.DEGRAUS[x['n'] - 1]['razao']}; costuma: {', '.join(T.DEGRAUS[x['n'] - 1]['faz'])})" for k, x in _todos(E) if atras(E, k)] + [f"{_nm(E, k)} [{k}] {c['c']} no Dia {c['d']}: {T.CAI[c['c']]['diz']}" for k, c in (_oc(E).get('tramas/caiu') or {}).items()]
    return '\n'.join(['SÓ O MESTRE'] + L + ([f"o que sabem dele: {_oc(E)['tramas/sabem']}"] if _oc(E).get('tramas/sabem') else []) + ([f"a marca: {m['v']} de 7; a porta: {S_['MARCA'][m['v'] + 1]['porta']}"] if m and m['v'] < 7 else []) + ([f'esperam: {", ".join(_oc(E)["tramas/espera"])}'] if _oc(E).get('tramas/espera') else []))
def so_mestre(E):
    """até duas linhas: a verdade do caso que está mais perto dele, e quem paga a quem ali perto"""
    if not G.vale(E) or not _eu(E): return []
    eu = _eu(E); on = _lugar(E, eu); L = []; A = sorted(acesos(E), key=lambda k: (_perto(E, on, T.CASOS[k]['onde']), -caso(E, k)['passo']))
    if A:
        K = A[0]; c = caso(E, K); n = next((n for n in _faltam(c) if alcanca(E, _gat(K, n))), None); L.append(f"caso {K}, passo {c['passo']}: {_of(E, S_['TEXTOS'][K]['verdade'])}" + (f'. Próxima pista: {_gat(K, n)}' if n and c['passo'] < 4 else ''))
    k = next((k for k, x in _todos(E) if atras(E, k) and _p(E, k).get('lugar') == on), None)
    if k: x = atras(E, k); L.append(f"quem paga: {_nm(E, x['de'])} dá {x['paga']} por semana a {_nm(E, k)}" + (f"; {contrato(E, eu)['i'] + 1}ª oferta aceita" if contrato(E, eu) else ''))
    f = next((K for K in T.CASOS if (y := tem_fim(E, K)) and _hoje(E) - y[1] <= 28 and y[0] != 'sem'), None)
    if f and len(L) < 2: L.append(f"depois de {T.CASOS[f]['nome']}: {next(r['depois'] for r in S_['RUMOS'][f] if r['k'] == tem_fim(E, f)[0])}")
    return L


def na_pauta(E, cand, perto):
    """(diretor.pauta) o caso aceso mais perto entra com o peso de uma frente do mesmo passo, e à frente dela no empate. Só lê"""
    import peso
    A = [(perto.get(noticias.origem(E, T.CASOS[k]['onde']) or T.CASOS[k]['onde'], 99), -caso(E, k)['passo'], k) for k in acesos(E)]; A = [x for x in A if x[0] <= 2]
    if not A: return cand
    d, _, K = min(A); c = caso(E, K); r = _hoje(E) - c['ult'] <= 7; n = c['passo']; W = peso.TL.DIRETOR
    ch = (-(W['passo'] * n + W['forca'] * 3 + W['perto'] * (peso.TL.PERTO - d) + W['recente'] * r), '') if peso.vale(E) else (0 if r else 1, d, -n, '')
    return sorted(cand + [(ch, r, d, False, f'caso/{K}', dict(nome=f"o caso {T.CASOS[K]['nome']} ({'a conta' if n == 4 else _s(len(c['p']), 'pista')}, a {_s(d, 'estrada')} daqui)"))], key=lambda x: x[0])


# ---------- a entrada no save, e os comandos ----------
def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] para o tramas.efeitos_entrada somar aos dele: a marca de quem a tem, e quem paga hoje. Nenhuma prata, e nada na ficha do personagem"""
    eu = _eu(E); ef = _rel_ef(nasceu=_hoje(E)) + (_escada_ef(E)) + ([_mgrava(eu, dict(v=0, p={}, ult=None, fim=None))] if eu and marca_cabe(E, eu) and not _mrec(E, eu) else [])
    return [('mestre', ef, '(segredo do Mestre) os casos, a marca e quem paga', None)]


COMANDOS = {'olha': (c_olha, 'olha'), 'mostra': (c_mostra, 'mostra CASO N PESSOA'), 'diz': (c_diz, 'diz CASO [LETRA a=PESSOA]'), 'junta': (c_junta, 'junta CASO N CASO N'), 'decide': (c_decide, 'decide CASO LETRA [peca=ID]'),
            'ouve': (c_ouve, 'ouve PESSOA'), 'derruba': (c_derruba, 'derruba PESSOA comprar|expor|virar|quitar')}


# ---------- os pontos ----------
def _e_ele(E, pid): return G.vale(E) and pid == _eu(E)
def _chega(E, pid, lid):
    toks = [f'lugar:{lid}'] + [a for a in _voc() if a.startswith('essencia:') and a.endswith('@' + lid) and _tem_essencia(E, pid, a[9:].split('@')[0])]
    _ap_s(E, fez_ef(E, *toks), 'onde ele esteve'); return tenta(E, pid)


@G.em('viagem.chega', ordem=70)
def _chegou(E, pid): return _chega(E, pid, _p(E, pid)['lugar']) if _e_ele(E, pid) else []
@G.em('ermo.entra', ordem=70)
def _entrou(E, pid, lid): return _chega(E, pid, lid) if _e_ele(E, pid) else []


@G.em('fala.depois', ordem=70)
def _falou(E, pid, ouvinte, ok, jeito):
    if not _e_ele(E, pid): return []
    lid = _p(E, pid)['lugar']; m = _mrec(E, pid) or {}; ef = []
    if ok and (m.get('duvida') or 0) > _hoje(E): ef.append(_mgrava(pid, dict(m, fiou=[lid, _hoje(E)])))
    if ouvinte: ef += fez_ef(E, f'fala:{ouvinte}', f"papel:{_p(E, ouvinte).get('papel')}@{_p(E, ouvinte).get('lugar')}") + metal_ef(E, pid, ouvinte)
    _ap_s(E, ef, 'com quem ele falou'); return tenta(E, pid) if ouvinte else []
def metal_ef(E, eu, pid):
    """quem viveu a compra de metal lá longe conta-a, e fica no caderno como pista solta"""
    for i, (l, L) in enumerate(S_['FALA_METAL']):
        if pid in L and _p(E, pid).get('lugar') == l: return caderno.aprende(E, eu, f'caso/metal@{i + 1}', S_['METAL'][i])
    return []


@G.em('fala.conta', ordem=70)
def _ferreiro_de_la(E, pid, ouvinte, degrau, jeito):
    """depois da quarta virada, o nome dele abre a boca de quem forja na serra dos anões"""
    m = _mrec(E, pid) if G.vale(E) and ouvinte else None
    if not m or m['v'] < 4 or _p(E, ouvinte).get('papel') != 'ferreiro': return []
    R12 = sys.modules.get('reinos'); return [(T.MARCA_R['ferreiro'], 'o seu nome está na pedra')] if R12 and R12.vale(E) and R12.reino_de(E, _p(E, ouvinte).get('lugar')) == S_['MARCA_PAPEIS']['reino'] else []


@G.em('obra.fechou', ordem=70)
def _obra(E, pid, iid, o):
    if not _e_ele(E, pid) or not iid: return []
    c = (E['itens']['itens'].get(iid) or {}).get('cat', 0); _ap_s(E, _rel_ef(obra=_hoje(E)) + fez_ef(E, *[f'obra:{n}' for n in range(1, c + 1)]), 'a obra que ele fechou'); return _entrega_oferta(E, pid, iid, o) + tenta(E, pid)


@G.em('missao.trama', ordem=70)
def _missao_do_caso(E, reg):
    """um caso aceso põe a pista dele numa missão do lugar: uma por quadro, e só a que ainda falta"""
    if not G.vale(E): return []
    K = do_lugar(E, reg.get('onde')); c = caso(E, K) if K else None
    if not c or c['passo'] > 2 or reg.get('de') not in E['gente'] or any((m.get('caso') or [None])[0] == K and m['estado'] in ('aberta', 'tomada') for m in (E['mundo'].get('missoes') or {}).values()): return []
    f = [n for n in _faltam(c) if n != '1']; return [('caso', [K, f[0]])] if f else []
@G.em('missao.fim', ordem=70)
def _missao_feita(E, mid, pid, ja):
    if not _e_ele(E, pid): return []
    m = E['mundo']['missoes'][mid]; ef = fez_ef(E, f"missao:{m['tipo']}@{m['onde']}"); x = m.get('caso'); c = caso(E, x[0]) if x else None
    if c and 1 <= c['passo'] <= 3 and x[1] not in c['p'] and not (len(c['p']) >= 2 and (c.get('trava') or 0) > _hoje(E)): ef += _da_pista(E, pid, x[0], x[1], 'soube') + _rel_ef(pista=_hoje(E)); _nota(E, [_diz_pista(E, x[0], x[1], 'soube')])
    return ef


@G.em('luta.depois', ordem=70)
def _da_luta(E, S):
    """o sangue entre ele e quem podia falar; a mão vencida e viva conta quem lhe paga; e quem matou"""
    if not G.vale(E): return []
    eu = _eu(E); f = next((x for x in S['L'] if x.get('id') == eu), None) if eu else None; L = []; ef = []
    if not f: return []
    for x in S['L']:
        k = x.get('id')
        if k not in E['gente'] or x.get('lado') == f.get('lado'): continue
        ef += fez_ef(E, f'sangue:{k}')
        if x.get('estado') != 'morto' and _vivo(E, k) and atras(E, k) and S.get('fim') == f.get('lado'):
            y = prova_ef(E, eu, k, 'contou, vencido')
            if y: ef += y; L.append(f"{_nm(E, k)}, no chão, diz sem que lhe perguntem: não foi ideia dele. {provas(E, eu, k) + 1} de {T.DERRUBA['provas']} provas de que alguém paga.")
        elif x.get('estado') == 'morto' and x.get('agressor') == f.get('nome'):
            c = _caiu(E, k)
            if c and c['c'] == 'matou' and not c.get('meu'): ef += [_poe('tramas/caiu', {**_oc(E)['tramas/caiu'], k: dict(c, meu=1)})] + sabe_ef(E, c['n'] + 1, 1)
            elif _atr(E, k) and _atr(E, k).get('de'): ef += _cai_ef(E, k, 'matou', _atr(E, k), meu=1) + sabe_ef(E, _atr(E, k)['n'] + 1, 1); L.append(f"Na bolsa de {_nm(E, k)} há uma moeda que não é daqui.")
    _ap_s(E, ef, 'o que a luta deixou para quem paga'); return L


@G.em('morte', ordem=70)
def _morreu(E, pid):
    """morreu quem recebia (de qualquer mão): o de cima responde; morreu quem pagava: quem recebia dele fica sem prata, e as frentes deles perdem dois passos"""
    if not G.vale(E): return []
    x = _atr(E, pid)
    if x and x.get('de') and not _caiu(E, pid): _ap_s(E, _cai_ef(E, pid, 'matou', x), 'caiu um degrau de quem paga')
    SB = _oc(E).get('tramas/sabem') or {}; em = lambda n: (S_['QUEM_PAGA'].get(int(n)) or {}).get('quem'); n = next((n for n in SB if pid == em(n) or isinstance(em(n), tuple) and pid in em(n)), None)
    if n and not de_cima(E, int(n)): _ap_s(E, [_poe('tramas/sabem', {k: v for k, v in SB.items() if k != n} or None)], 'o que ele sabia morreu com ele')
    L = [k for k, y in _todos(E) if y.get('de') == pid and _vivo(E, k)]
    if L and not _herdeiro_do_cargo(E, pid):
        _ap_s(E, [_poe(f'tramas/atras/{k}', dict(de=None)) for k in L], 'caiu quem pagava')
        for k in L:
            f = frente_de(E, k)
            if f: _anda(E, f, -2, 'quem pagava morreu')
    return []


@G.em('materia.preco', ordem=70)
def _preco(preco, E, lid, bem):
    oc = _oc(E); x = (oc.get('tramas/preco') or {}).get(f'{bem}@{lid}')
    if x and x[1] > _hoje(E): preco *= x[0]
    S = oc.get('tramas/sabem')
    if S and any(v >= 2 and (k := de_cima(E, int(n))) and _p(E, k).get('lugar') == lid for n, v in S.items()):      # quem manda ali o conhece pelo nome: só para ele, só com ele na praça
        e = _eu(E)
        if e and _p(E, e).get('lugar') == lid and not estado.fora(E, e): preco *= T.SABE['caro']
    return preco


@G.em('luta.cenario', ordem=70)
def _torto(E, S, C):
    if not G.vale(E) or not (x := _oc(E).get('tramas/torto')): return
    C = C if isinstance(C, dict) else {}; eu = _eu(E); lid = next((l for l in (C.get('lugar'), C.get('ermo')) if isinstance(l, str) and l in E['lugares']), None) or (estado.onde(E, eu) if eu else None)      # no cenário, `lugar` é quase sempre o TERRENO (um registro: largura, luz), e não o nome do lugar
    if lid and (x.get(lid) or x.get(noticias.origem(E, lid)) or 0) > _hoje(E): S['torto'] = 1
@G.em('luta.vai_lancar', ordem=30)
def _nao_sai(S, f, k, alvo):
    if not S.get('torto'): return None
    import luta; return 'a magia falha no ar deste lugar, e a Mana fica' if luta.D.d(T.LIMITE['feitico']) == 1 else None


@G.em('peca.mostra', ordem=70)
def _desta_mao(E, it, pid):
    if not G.vale(E) or not caderno.sabe(_p(E, pid), 'caso/marca'): return []
    return ['Desta mão você já viu: falta-lhe a pressa. A marca é a do mestre, e a peça não é.'] if it.get('falsa_de') == 'martelo' or it.get('marca_de') == 'aprendiz' else []
@G.em('venda.recusa', ordem=70)
def _duvida(E, pid, iid, a_quem):
    """a virada 1 cobra 14 dias em que a mão dele está em dúvida: antes de vender obra sua, uma conversa boa na praça, no mesmo dia"""
    m = _mrec(E, pid) or {}; d = _hoje(E)
    if (m.get('duvida') or 0) <= d or (E['itens']['itens'].get(iid) or {}).get('feito_por') != pid or m.get('fiou') == [_p(E, pid)['lugar'], d]: return None
    return f"leva a sua marca, e até o Dia {m['duvida']} ninguém sabe se é mesmo sua: antes, fale com alguém da praça hoje e seja bem ouvido (`fala.py`)"


@G.em('gente.ver', ordem=70)
def _do_mestre(E, pid):
    if not G.vale(E): return []
    x = atras(E, pid); L = [f"recebe {x['paga']} por semana de {_nm(E, x['de'])}"] if x else []; s = (_p(E, pid).get('marca') or {}).get('sabe_caso')
    if s and (s[0] == 'marca' or s[0] in T.CASOS and not tem_fim(E, s[0])): L.append(f"viu uma pista ({s[0]} {s[1]}): o que faz com ela é a alma que diz")
    return L
@G.em('heranca', ordem=70)
def _herda(E, morto, herdeiro):
    """a marca vai a quem é do sangue ou da bancada, com as viradas feitas; a de outra mão começa do zero. O que sabem dele segue o nome"""
    m = _mrec(E, morto); t = (_p(E, morto).get('lacos') or {}).get(herdeiro)
    if not G.vale(E) or not m: return []
    ef = [_poe(f'tramas/marca/{morto}', None)]
    return ef + ([_mgrava(herdeiro, {k: v for k, v in m.items() if k not in ('duvida', 'fiou')})] if t in ('filho', 'irmão', 'pai', 'mãe', 'parente', 'aprendiz') else [])
@G.em('frente.contra')
def _freia(E, fid, f): return freio(E, fid, f)
