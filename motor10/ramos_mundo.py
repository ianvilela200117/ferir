"""ramos_mundo.py — MOTOR 10, ÁREA 10 (OS LADOS), parte 2: o que já foi feito, o dever e o inimigo, perder, trair, e o mundo com a mesma coisa.
Não está em ganchos.MODULOS e não pendura nada: ramos.py importa este módulo e o chama dentro dos pontos dele. As listas: tabelas_ramos_mundo.py (e tabelas_ramos.py, da parte 1).
ramos.py chama vira(E) por último na virada, mesa(E) na MESA, junta COMANDOS à tabela dele e chama os pontos de mesmo nome.
(Segunda leva: a classe que a rua dá pendura aqui os três pontos dela, no fim do arquivo.)"""
import sys, copy

import estado
import ganchos as G
import tabelas_ramos as TR
import tabelas_ramos_mundo as T


def _R():
    import ramos; return ramos


# ---------- o miúdo ----------
def hoje(E): return E['relogio']['dia']
def _g(E, pid): return E['gente'].get(pid) or {}
def _marca(E, pid): return _g(E, pid).get('marca') or {}
def _vivo(E, pid): return _g(E, pid).get('estado') == 'vivo'
def _nm(E, pid): return _g(E, pid).get('nome') or pid
def _eu(E): return estado.eu(E)
def _anos(p): return p.get('idade') if isinstance(p.get('idade'), int) else 25
def _oc(E, k): return ((E.get('mundo') or {}).get('oculto') or {}).get(k)
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', copy.deepcopy(v)]
def _pm(pid, campo, v): return ['pessoa', pid, f'marca.{campo}', 'poe', copy.deepcopy(v)]


def _ap(E, tipo, ef, texto, quem=(), onde=None):
    """um evento. Na virada (e nos pontos), a recusa não mata o dia: cala e conta (_ap.n, _ap.ultimo: a prova exige zero)"""
    ef = [x for x in ef if x]
    if not ef: return True
    try: estado.aplica(E, tipo, ef, onde=onde if onde in E['lugares'] else None, quem=list(quem), texto=texto); return True
    except SystemExit as x:
        _ap.n += 1; _ap.ultimo = f'{tipo}: {x.code}'; return False


_ap.n = 0; _ap.ultimo = ''


def _atual(E, pid, ja=()):
    """cópia funda de marca.ramo com o que `ja` já grava ({} se não há)"""
    m = _marca(E, pid).get('ramo')
    for e in ja or ():
        if e and e[:4] == ['pessoa', pid, 'marca.ramo', 'poe']: m = e[4]
    return copy.deepcopy(m) if isinstance(m, dict) else {}


def _poe_ramo(pid, m): return _pm(pid, 'ramo', m)


def _conta_marca(E, pid, ja=()):
    m = _marca(E, pid).get('ramo_conta')
    for e in ja or ():
        if e and e[:4] == ['pessoa', pid, 'marca.ramo_conta', 'poe']: m = e[4]
    return copy.deepcopy(m) if isinstance(m, dict) else {}


def _com_ele(E, pid):
    """é o personagem, ou anda com ele (só deles o mundo conta o que fazem)"""
    import gente
    eu = _eu(E)
    return bool(eu) and (pid == eu or pid in gente.companheiros(E, eu))


def recado(E, L):
    """o que o dia trouxe: fica na MESA por dois dias e não some antes de uma MESA o mostrar"""
    L = [t for t in L if t]
    if not L: return
    n = (E.get('turno') or {}).get('n', 0); novo = _recados(E); ja = {x[1] for x in novo}
    novo = novo + [[hoje(E), t, n] for t in dict.fromkeys(L) if t not in ja]
    _ap(E, 'variedade', [_poe('ramos/recado', novo[-6:])], 'o que o dia trouxe ao lado dele')


def _recados(E):
    n = (E.get('turno') or {}).get('n', 0)
    return [x for x in _oc(E, 'ramos/recado') or [] if hoje(E) - x[0] <= 2 or len(x) > 2 and x[2] >= n - 1]


def _saltos(E, a):
    import regiao
    return regiao.saltos(E, a, so_abertas=False) if a in E['lugares'] else {}


def _lug(E, pid): return estado.onde(E, pid)


def _pontas(E, x):
    """os lugares de estrada por onde se entra em x, e a quantos passos: o ermo (e o que mais não tem estrada) liga-se ao povoado vizinho"""
    import regiao
    G = regiao.grafo(E)
    if x in G: return [(x, 0)]
    return [(v, 1) for v in (E['lugares'].get(x) or {}).get('vizinhos') or [] if v in G]


def _mapa(E, a):
    """{lugar: quantas estradas a partir de a}"""
    d = {}
    for pa, c in _pontas(E, a):
        for k, n in _saltos(E, pa).items(): d[k] = min(d.get(k, 99), n + c)
    d[a] = 0
    return d


def _dist(E, a, b):
    if a == b: return 0
    m = _mapa(E, a)
    return min([m.get(b, 99)] + [m.get(pb, 99) + c for pb, c in _pontas(E, b)])


def _anda_livre(E, pid):
    """sem cela, sumiço, viagem, caça ou descida (marca.duelo não conta: é calendário)"""
    return _vivo(E, pid) and not estado.fora(E, pid)


def _perto_gente(E, pid, n=3, papeis=None, adulto=True, jogador=False):
    """os vivos a até n estradas do lugar de pid, em ordem fixa"""
    if pid not in E['gente']: return []
    d = _mapa(E, _g(E, pid)['lugar'])
    return sorted(k for k, q in E['gente'].items()
                  if k != pid and q.get('estado') == 'vivo' and (jogador or not q.get('jogador')) and d.get(q.get('lugar'), 99) <= n
                  and (not papeis or q.get('papel') in papeis) and (not adulto or _anos(q) >= 20))


# =====================================================================================================
# O QUE JÁ FOI FEITO (§5)
# =====================================================================================================
def conta(E, pid, c):
    """o contador: um número, ou {alvo: n}. marca.vistos ('v:X'), marca.ramo_conta e o que a entrada pôs em mundo.oculto['ramos/conta/PID'], somados"""
    vs = [(_marca(E, pid).get('ramo_conta') or {}).get(c), (_oc(E, f'ramos/conta/{pid}') or {}).get(c)]
    if c in T.SEGUIDAS and vs[0]: vs[1] = None      # a sequência nova já partiu do crédito (soma_ef)
    if c.startswith('v:'):
        vs.append((_marca(E, pid).get('vistos') or {}).get(c[2:]))
    vs = [v for v in vs if v]
    if any(isinstance(v, dict) for v in vs):
        out = {}
        for v in vs:
            for k, n in (v if isinstance(v, dict) else {'': v}).items(): out[k] = out.get(k, 0) + (n if isinstance(n, (int, float)) else 1)
        return out
    return int(sum(v for v in vs if isinstance(v, (int, float))))


def _maior(v): return max(v.values(), default=0) if isinstance(v, dict) else v


def fez(E, pid, k):
    """(cumpriu?, o que falta) — basta uma das alternativas do FEZ do lado"""
    frase, alts = T.FEZ[k]; L = []
    for (c, n), f in zip(alts, frase.split(' | ')):
        v = int(_maior(conta(E, pid, c)))
        if v >= n: return True, ''
        L.append(f"{f} (você tem {v} de {n})")
    return False, ', ou '.join(L)


def soma_ef(E, pid, inc, ja=()):
    """inc: {contador: n | (alvo, n)}. Só para o personagem e quem anda com ele. Devolve o efeito (marca.ramo_conta inteiro)"""
    if not inc or not _vivo(E, pid) or not _com_ele(E, pid): return []
    m = _conta_marca(E, pid, ja); antes = copy.deepcopy(m)
    for c, n in inc.items():
        if isinstance(n, tuple):
            alvo, q = n; d = m.get(c) if isinstance(m.get(c), dict) else {}
            if c in T.SEGUIDAS:
                if not d and isinstance(x := (_oc(E, f'ramos/conta/{pid}') or {}).get(c), dict): d = x      # o que a entrada creditou ali é o começo da sequência
                d = {alvo: d.get(alvo, 0)}
            d[str(alvo)] = d.get(str(alvo), 0) + q; m[c] = d
        elif isinstance(n, list): m[c] = ((m.get(c) or []) + n)[-40:]
        else: m[c] = (m.get(c) or 0) + n
    return [_pm(pid, 'ramo_conta', m)] if m != antes else []


def conta_mais(E, pid, c, n=1, ja=()):
    """(para a parte 1) um fato visto: soma ao contador"""
    return soma_ef(E, pid, {c: n}, ja)


def _fez_notado(E, pid):
    """no dia em que um FEZ dos dois lados da pergunta dele se cumpre, alguém comenta o que se vê (uma vez)"""
    par = _par(E, pid)
    if not par or not _com_ele(E, pid): return []
    m = _conta_marca(E, pid); ditos = m.get('_ditos') or []
    novos = [k for k in TR.PARES[par][1:] if k not in ditos and fez(E, pid, k)[0]]
    if not novos: return []
    m['_ditos'] = ditos + novos
    if not _ap(E, 'variedade', [_pm(pid, 'ramo_conta', m)], 'o mundo nota um jeito dele', [pid]): return []
    return [f"Alguém nota, sobre {_nm(E, pid)}: \"{TR.LADOS[k]['se_ve']}\"." for k in novos]


def _par(E, pid):
    f = getattr(_R(), 'par_de', None)
    return f(E, pid) if f else None


def lado_de_quem_pede(E, p):
    """(a encomenda do lado) o que se vê em quem tem lado e pede uma peça; None sem lado ou sem o marco"""
    x = G.vale(E) and do_mundo(E, p)
    return TR.LADOS[x['lado']]['se_ve'] if x else None


# =====================================================================================================
# OS PONTOS (a parte 1 chama cada um dentro do dela)
# =====================================================================================================
def conserto(E, pid, iid, q):
    it = E['itens']['itens'].get(iid) or {}
    ef = []
    ef += soma_ef(E, pid, {'consertos': 1})
    m = _conta_marca(E, pid, ef)
    if m.get('_luta') == hoje(E) and m.get('_lc') != hoje(E): ef += soma_ef(E, pid, {'luta_conserto': 1, '_lc': hoje(E) - m.get('_lc', 0)}, ef)
    _ap(E, 'variedade', ef, 'o conserto conta', [pid])


def obra_fechou(E, pid, iid, o):
    """a obra fechou (iid None: perdeu). Conta o que ela prova; nada muda na peça"""
    if iid is None or not _vivo(E, pid) or not _com_ele(E, pid): return []
    inc = {}; ef = []
    if o.get('tipo') == 'forjar':
        import oficio
        m0 = _conta_marca(E, pid)
        if oficio.obras_de(E, pid) or o.get('parou'):
            if m0.get('obra_direta'): m0['obra_direta'] = 0; ef.append(_pm(pid, 'ramo_conta', m0))
        else: inc['obra_direta'] = 1
        if o.get('lugar') != _marca(E, pid).get('oficina_propria'): inc['obra_fora'] = 1
        inc['obra_mesmo_fogo'] = (o.get('lugar'), 1)
        pc = o.get('peca') or {}; it = E['itens']['itens'].get(iid) or {}; n = it.get('materia_de') or pc.get('materia_de')
        combo = f"{it.get('tipo') or pc.get('tipo')}~{it.get('familia') or it.get('forma') or it.get('material') or ''}~{n or ''}"
        inc['tipo_igual'] = (combo, 1)
        ja = _conta_marca(E, pid).get('_combos') or []
        if (it.get('cat') or 0) >= 2 and combo not in ja: inc['sem_repetir'] = 1; inc['_combos'] = [combo]
    ef += soma_ef(E, pid, inc, ef)
    _ap(E, 'variedade', ef, 'a obra conta', [pid])
    return _fez_notado(E, pid)


def obra_largada(E, pid, o):
    m = _conta_marca(E, pid)
    if m.get('obra_direta'): m['obra_direta'] = 0; _ap(E, 'variedade', [_pm(pid, 'ramo_conta', m)], 'a obra largada quebra a sequência', [pid])
    return []


def peca_vendida(E, pid, iid, lid): return []


def _inimigos_de(S, f): return [b for b in S['L'] if b.get('lado') != f.get('lado')]
def _bicho(b): return b.get('especie') or b.get('bicho')


def luta_volta(E, S, f, pid, ja):
    """o que a luta prova, por lutador (efeitos no evento da luta: só marca)"""
    if pid not in E['gente'] or not _com_ele(E, pid) or f.get('estado') == 'morto': return []
    inim = _inimigos_de(S, f); meus = [b for b in S['L'] if b.get('lado') == f.get('lado') and b is not f]
    inc = {}; ef = []; venceu = S.get('fim') == f.get('lado')
    if S.get('duelo'): inc['duelo'] = 1
    else:
        do_meu = [b for b in inim if b.get('agressor') == f.get('nome')]
        vivos = [b for b in do_meu if b.get('estado') in ('rendido', 'caido') and not _bicho(b)]
        if venceu and vivos: inc['vencido_vivo'] = len(vivos)
        if venceu and inim and all(b.get('estado') in ('morto', 'caido', 'rendido') for b in inim): inc['ninguem_de_pe'] = 1
        if meus and f.get('estado') == 'pe' and all(b.get('estado') != 'pe' for b in meus): inc['saiu_ultimo'] = 1
        lugar = _g(E, pid).get('lugar'); lid = _lug(E, pid)
        if venceu and f.get('estado') == 'pe' and (E['lugares'].get(lid) or {}).get('pop') and sum(1 for q in E['gente'].values() if q.get('lugar') == lugar and q.get('estado') == 'vivo') >= 5: inc['ganhou_a_vista'] = 1
        quebrou = 0
        for b in inim:
            x = (S.get('itens') or {}).get((b.get('arma') or {}).get('item')) or {}
            if x.get('dur') and x['dur'][0] <= 0 and x.get('dono') != pid and b.get('agressor') in (None, f.get('nome')): quebrou += 1
        if quebrou: inc['quebrou_arma'] = quebrou; inc['_quebrou_dia'] = hoje(E) - _conta_marca(E, pid, ja).get('_quebrou_dia', 0)
    if venceu and f.get('estado') == 'pe' and f.get('pv', 0) < f.get('pvmax', 0) and not S.get('duelo'):      # quem se pôs na frente: saiu ferido, e a pessoa ao lado saiu inteira
        b = next((b for b in meus if b.get('id') in E['gente'] and b.get('estado') == 'pe' and b.get('pv', 0) >= b.get('pvmax', 1)), None)
        if b: inc['cobriu'] = (b['id'], 1)
    if len(meus) >= 1: inc['_luta'] = hoje(E) - _conta_marca(E, pid, ja).get('_luta', 0)
    if not S.get('duelo') and S.get('r', 9) <= 1 and any(b.get('agressor') == f.get('nome') and b.get('estado') in ('morto', 'caido') for b in inim): inc['um_golpe'] = 1
    if pid == _eu(E) and not S.get('duelo'):      # os fatos da classe que a rua dá (§10)
        if f.get('estado') == 'pe' and any(b.get('estado') == 'morto' for b in meus): inc['d_ultimo'] = 1
        if venceu and len(meus) >= 2 and all(b.get('estado') != 'morto' for b in meus): inc['d_frente'] = 1
        if any(b.get('estado') == 'caido' for b in meus): inc['d_toque'] = 1
        if venceu and meus and len(inim) >= 2 and all(b.get('estado') == 'pe' or b.get('estado') == 'rendido' for b in meus): inc['d_limpa'] = 1
    ef += soma_ef(E, pid, inc, ja)
    return ef


def luta_depois(E, S):
    L = []
    for f in S.get('L', []):
        pid = f.get('id')
        if pid and _vivo(E, pid) and _com_ele(E, pid): L += _fez_notado(E, pid)
    return L


def ermo_entra(E, pid, lid): return []


def coleta_rendeu(E, p, lid, bem, n, para): return []      # colheu_ali e noite_ali: quem os conta é ramos_chao


def bloco(E, pid, esforco, dorme): return []


def fala_conta(E, pid, ouvinte, degrau, jeito):
    """(§12) em Grundar quem é da Porta fala um degrau melhor"""
    m = _atual(E, pid); ls = (m.get('lado'), m.get('par2'))
    if ouvinte not in E['gente'] or not (ls[0] or ls[1]): return []
    import reinos
    r = reinos.reino_de(E, _g(E, ouvinte)['lugar'])
    if 'porta' in ls and r == 'r_grundar': return [(1, 'aqui sabem o que é quem não foge')]
    if 'sem_telhado' in ls and r == 'r_mares': return [(1, 'no porto ninguém tem telhado seu')]
    return []


def fala_depois(E, pid, ouvinte, ok, jeito): return []


def viagem_chega(E, pid):
    L = []; m = _atual(E, pid); d = m.get('dev')
    if d and d.get('lado') in ('porta', 'arraial') and d.get('alvo') == _g(E, pid).get('lugar'):
        ef, L = cumpre(E, pid, d['lado']); _ap(E, 'variedade', ef, 'chegou a tempo', [pid])
    return L


def missao_fim(E, mid, pid, ja): return []


def morte(E, pid): return []


def heranca(E, morto, h): return []


def venda_recusa(E, pid, iid, a_quem): return None


def passiva(E, p, gancho, ctx): return 0


def _dada_da_cidade(E, lid):
    """em cada cidade há uma pessoa que a rua pôs num lugar (§10): a mesma enquanto viver ali"""
    if (E['lugares'].get(lid) or {}).get('tipo') not in ('cidade', 'capital'): return None
    L = sorted(k for k, x in E['gente'].items() if x.get('lugar') == lid and x.get('estado') == 'vivo' and not x.get('jogador') and _anos(x) >= 20)
    return min(L, key=lambda k: estado.sorte_fixa(E, f'ramos|dada|{lid}|{k}').random(), default=None)


def gente_ver(E, pid):
    """linhas do Mestre: o lado que a pessoa tem, e o que se vê nela"""
    p = _g(E, pid)
    if not p or p.get('jogador'): return []
    L = []
    if p.get('lugar') in E['lugares'] and pid == _dada_da_cidade(E, p['lugar']):
        d = T.DADAS[sorted(T.DADAS)[estado.sorte_fixa(E, f"ramos|dada|{p['lugar']}").randrange(len(T.DADAS))]]
        L.append(f"a rua daqui já o chama de \"{d['nome']}\": quem veste um nome desses leva o que ele fecha ({d['fecha']})")
    x = do_mundo(E, p)
    if not x: return L
    return L + [f"o lado {TR.LADOS[x['lado']]['nome']}: {TR.LADOS[x['lado']]['se_ve']}; fecha: {TR.LADOS[x['lado']]['fecha']}"]


# =====================================================================================================
# O LADO DOS OUTROS (§12, 2.3)
# =====================================================================================================
def do_mundo(E, p):
    """PURA: o lado de quem não é o jogador; None se não há. grava=True: já está escrito em marca.ramo"""
    if not isinstance(p, dict) or p.get('jogador') or p.get('estado') != 'vivo' or p.get('papel') == 'criança' or _anos(p) < 20: return None
    m = (p.get('marca') or {}).get('ramo')
    if isinstance(m, dict) and m.get('lado') in TR.FEITOS: return dict(lado=m['lado'], par=m.get('par') or TR.LADOS[m['lado']]['par'], grava=True)
    nivel = p.get('nivel') or 1
    if nivel < (20 if p.get('papel') == 'ferreiro' else 30): return None
    pares = [x for x in T.PAPEL_PAR.get(p.get('papel'), ()) if any(k in TR.FEITOS for k in TR.PARES[x][1:])]
    if not pares: return None
    pid = next((k for k, q in E['gente'].items() if q is p), None) or p.get('nome')
    r = estado.sorte_fixa(E, f'ramos|lado|{pid}'); par = r.choice(pares)
    lados = [k for k in TR.PARES[par][1:] if k in TR.FEITOS]
    return dict(lado=r.choice(lados), par=par, grava=False)


def _novo_ramo(E, pid, k, par=None, classe=None):
    return dict(classe=classe, lado=k, par=par or TR.LADOS[k]['par'], dia=hoje(E), fundo=None, faltas=0, cumpriu=None, mexeu=None, usos={}, alvo=None, velho=None, inimigo=None, dorme=None, traiu=None,
                par2=None, dev=None, prox={}, ult=-99, seg=0, pede=None)


# =====================================================================================================
# O DEVER (§7.1; o relógio do plano 0.6)
# =====================================================================================================
def _periodo(k, m):
    p = T.DEVERES[k].get('p', 28)
    if m.get('fundo') == 'remate' and T.DEVERES[k]['t'] == 'cada': p = 45 if p == 91 else max(14, p // 2)
    return p


def _lados_de(m): return [k for k in (m.get('lado'), m.get('par2')) if k in TR.FEITOS]


def comeca_ef(E, pid, ja=()):
    """o lado entrou: arma o primeiro dever de relógio, zera as faltas e põe os campos do relógio"""
    m = _atual(E, pid, ja)
    if not m.get('lado'): return []
    m.update(faltas=0, seg=0, dev=None, ult=m.get('ult', -99), dorme=None, prox={})
    for k in _lados_de(m):
        if T.DEVERES[k]['t'] != 'nunca': m['prox'][k] = hoje(E) + _periodo(k, m)
    c = _g(E, pid).get('classe') if isinstance(_g(E, pid).get('classe'), dict) else None
    if 'porta' in _lados_de(m) and c and c.get('voto') == 'nao_recua':      # (§7.5) o voto de não recuar e a Porta são o mesmo não
        recado(E, ['O seu voto de não recuar e o lado da Porta dizem o mesmo não: quem já vive o lado não paga duas vezes (o Mestre pode largar o voto sem penitência).'])
    return [_poe_ramo(pid, m)]


def quebra_ef(E, pid, k, o_que, ja=()):
    """um dever `nunca` quebrado por querer: conta falta"""
    m = _atual(E, pid, ja)
    if k not in _lados_de(m) or m.get('fundo') == 'solto': return []
    return _falta_ef(E, pid, m, k, o_que)


def _falta_ef(E, pid, m, k, o_que):
    """a falta: 1ª dita por alguém, 2ª adormece, 3ª perde (na virada)"""
    m['faltas'] = m.get('faltas', 0) + 1; m['seg'] = 0
    m['avisos'] = (m.get('avisos') or []) + [hoje(E)]
    n = m['faltas']
    quem = next((_nm(E, q) for q in _perto_gente(E, pid, 1)), 'Alguém')
    if n == 1: t = f"{quem} diz na sua cara: \"{o_que}\". Foi a primeira falta com o lado {TR.LADOS[k]['nome']}: na terceira ele se perde."
    elif n == 2: m['dorme'] = 'falta'; t = f"{quem} não olha para você: \"{o_que}\". Segunda falta: o que o lado {TR.LADOS[k]['nome']} abre fica dormindo até você cumprir o próximo dever (o comando dele passa; `ramos.py dever` diz a outra saída). A próxima o tira."
    else: t = f"Terceira falta ({o_que}): o lado {TR.LADOS[k]['nome']} se perde."
    recado(E, [t])
    return [_poe_ramo(pid, m)]


def carta_ef(E, d):
    """o dever que veio por carta e já não está aberto: a carta sai da caixa junto (sem efeito de opção nenhuma)"""
    xid = (d or {}).get('xid'); x = ((E.get('mundo') or {}).get('caixa') or {}).get(xid) if xid else None
    return [['mundo', 'caixa', xid, 'fim', 'poe', 'a']] if x and x.get('fim') is None else []


def cumpre(E, pid, k, ja=()):
    """o dever de k foi cumprido (o ato que o cumpre chama). Devolve (efeitos, linhas)"""
    m = _atual(E, pid, ja)
    if k not in _lados_de(m) or m.get('fundo') == 'solto': return [], []
    d = m.get('dev') if (m.get('dev') or {}).get('lado') == k else None
    t = T.DEVERES[k]['t']
    if t == 'nunca' or (t == 'vem' and not d): return [], []
    L = []; carta = carta_ef(E, d)
    if d:
        m['dev'] = None; m['seg'] = m.get('seg', 0) + 1
        if m['seg'] >= 2 and m.get('faltas'): m['faltas'] -= 1; m['seg'] = 0; L.append('Dois deveres seguidos cumpridos: uma falta se apaga.')
        if m.get('dorme') == 'falta': m['dorme'] = None; L.append(f"O que o lado {TR.LADOS[k]['nome']} abre acorda.")
    elif hoje(E) + 7 < m.get('prox', {}).get(k, 0): return [], []      # cedo demais: não há o que cumprir ainda
    if t == 'cada': m.setdefault('prox', {})[k] = hoje(E) + _periodo(k, m)
    m['cumpriu'] = hoje(E)
    if k in ('porta', 'todo_leito', 'fianca', 'altar', 'fila'): m['pagou'] = hoje(E)
    if 'pagou' in m and m['pagou'] == hoje(E) and _marca(E, pid).get('cidadania'): L.append('Este feito paga também o dever de cidadão, se você mandar dizer o nome: jura REINO nome (até 14 dias).')
    return [_poe_ramo(pid, m)] + carta, [f"O dever do lado {TR.LADOS[k]['nome']} está cumprido."] + L


def paga_cidadao(E, pid):
    """(para reinos_vida) um dever que paga o de cidadão: cumprido nos últimos 14 dias e não usado"""
    m = _atual(E, pid)
    return bool(m.get('pagou') and hoje(E) - m['pagou'] <= 14)


def usa_cidadao_ef(E, pid, ja=()):
    m = _atual(E, pid, ja); m.pop('pagou', None); return [_poe_ramo(pid, m)] if m else []


def _dito(E, pid, k):
    """o motivo posto por quem fez o ato, ou pelo Mestre (`viu motivo`): vale 7 dias ('cada': 28)"""
    d = _oc(E, f'ramos/motivo/{pid}/{k}')
    if d and d[0] >= hoje(E) - (28 if T.DEVERES[k]['t'] == 'cada' else 7) and _vivo(E, d[1]): return d[1], _g(E, d[1])['lugar'], d[2]
    return None


def _motivo(E, pid, k, m):
    """(a pessoa que pede, o lugar, a frase) se há motivo REAL no estado para o dever que vem; senão None"""
    p = _g(E, pid); casa = _marca(E, pid).get('oficina_propria') or p['lugar']; h = hoje(E)
    ja = (m.get('guerras') or {}).get(k) or []      # a mesma guerra chama uma vez só
    frentes = [dict(f, fid=i) for i, f in (E['mundo'].get('frentes') or {}).items() if i not in ja and not f.get('fim') and f.get('molde') in ('guerra', 'bando', 'horda') and (f.get('passo') or 0) >= 1]

    def gente(lid, papeis=None):
        return sorted(q for q, x in E['gente'].items() if x.get('lugar') == lid and x.get('estado') == 'vivo' and not x.get('jogador') and _anos(x) >= 20 and (not papeis or x.get('papel') in papeis))

    if k == 'fogo_so' and estado.estacao(E) == 'inverno':
        L = gente(casa)
        if L: q = estado.sorte(E, f'ramos|fogo|{pid}').choice(L); return q, casa, f'{_nm(E, q)} vem com uma panela pedir fogo'
    if k == 'arraial':
        f = next((f for f in frentes if _dist(E, p['lugar'], f['onde']) <= 2), None)
        if f:
            L = gente(f['onde'], ('capitão', 'guarda')) or gente(f['onde'])
            if L: return L[0], f['onde'], f"{f['nome']} chama ferreiro", f['fid']
    if k == 'porta':
        f = next((f for f in frentes if f['onde'] == casa), None)
        L = gente(casa)
        if f and L: return L[0], casa, f"{f['nome']} chega onde você mora", f['fid']
    if k in ('calor_alheio', 'todo_leito'):      # um ferido de verdade: onde ele está (todo leito) ou a até 1 estrada (o calor)
        raio = 1 if k == 'calor_alheio' else 0
        q = next((q for q, x in sorted(E['gente'].items()) if q != pid and x.get('estado') == 'vivo' and not x.get('jogador') and x.get('feridas') and _dist(E, p['lugar'], x.get('lugar')) <= raio), None)
        if q: return q, _g(E, q)['lugar'], f"{_nm(E, q)} está ferido e pede que você vá"
    if k == 'raiz':
        a = m.get('alvo')
        f = next((f for f in frentes if a in E['lugares'] and _dist(E, a, f['onde']) <= 1), None)
        if f:
            L = _perto_gente(E, pid, 3)
            if L: return L[0], a, f"{f['nome']} chega perto do seu mato", f['fid']
    return None


def no_alcance(E, pid, m):
    if not _vivo(E, pid) or estado.preso_ou_sumido(E, pid): return False
    if any(f.get('grave') for f in _g(E, pid).get('feridas') or [] if isinstance(f, dict)): return False
    d = m.get('dev') or {}
    return not (d.get('onde') and _dist(E, _lug(E, pid), d['onde']) > 6)


def _dever_abre(E, pid, m):
    """um dever por vez, 14 dias entre duas aberturas: a única porta por onde um dever abre"""
    h = hoje(E)
    if m.get('dev') or not m.get('lado') or m.get('fundo') == 'solto' or m.get('perde') or not no_alcance(E, pid, m): return None
    import caixa
    if h - m.get('ult', -99) < 14 or not _anda_livre(E, pid) or len(caixa.abertos(E)) >= 5: return None
    quer = []
    for k in _lados_de(m):
        d = T.DEVERES[k]
        if d['t'] == 'cada' and h >= m.get('prox', {}).get(k, h) - 7:
            if k in T.COM_MOTIVO and not _dito(E, pid, k): continue      # sem motivo no mês, o dever pula
            if k == 'ferro_partido' and not __import__('ramos').armas_partidas(E, h - 28): continue      # sem arma partida no mês que se possa entregar, o dever pula
            quer.append((m.get('prox', {}).get(k, h), k, None))
        elif d['t'] == 'vem' and h >= m.get('prox', {}).get(k, h):
            a = _dito(E, pid, k) or _motivo(E, pid, k, m)
            if a: quer.append((h, k, a))
    return min(quer, key=lambda x: (x[0], x[1]), default=None)


ESTAR_LA = ('porta', 'arraial')      # o dever é estar lá: quem cala não recusou


def _abre_dever(E, pid, m, x):
    """abre o dever escolhido: (efeitos, recado)"""
    vence0, k, mot = x; h = hoje(E); d = T.DEVERES[k]; nome = TR.LADOS[k]['nome']
    if d['t'] == 'vem':
        q, onde, frase = mot[:3]
        import caixa
        prazo = h + T.PRAZO_VEM.get(k, 7)
        ef = {l: [_poe('ramos/letra/dever', dict(letra=l, dia=h))] for l in ('a', 'b', 'c')}
        xid = caixa.nova(E, q, f'o dever do lado {nome}: {frase}', prazo, dict(a='vou cumprir' + (f" ({T.CUMPRE_COM.get(k) or 'ramos.py cumpre'})" if k != 'raspa' else ''), b='não vou (conta falta)', c='peço mais 7 dias'), ef, 'a' if k in ESTAR_LA else 'b', 'o seu lado')
        if not xid: return [], []
        m = _atual(E, pid); m['ult'] = h; m['dev'] = dict(lado=k, abre=h, vence=prazo, xid=xid, adiou=False, aceitou=False, alvo=onde, onde=onde, quem=q)
        if len(mot) > 3: m['guerras'] = dict(m.get('guerras') or {}, **{k: ((m.get('guerras') or {}).get(k) or [])[-5:] + [mot[3]]})
        return [_poe_ramo(pid, m)], []
    prazo = max(h + 7, vence0)
    m = copy.deepcopy(m); m['ult'] = h; m['dev'] = dict(lado=k, abre=h, vence=prazo, xid=None, adiou=False, aceitou=False, alvo=None, onde=None, quem=None)
    como = T.CUMPRE_COM.get(k) or 'ramos.py cumpre'
    if k == 'aguas': m['dev']['tinha'] = _obras_dadas(E, pid, _gente_da_agua(E, pid))
    if k == 'estaca' and _sem_estaca(E, pid): return [_poe_ramo(pid, m)], [f"O dever do lado {nome} vence no Dia {prazo}: você ainda não fincou estaca. Fincar já cumpre (`ramos.py estaca finca ERMO`)."]
    return [_poe_ramo(pid, m)], [f"O dever do lado {nome} vence no Dia {prazo}: {TR.LADOS[k]['o']} ({como})."]


def _gente_da_agua(E, pid):
    """quem mora perto da água que o personagem mais usou nas obras dele; () se ainda não temperou"""
    usadas = {}
    for it in E['itens']['itens'].values():
        if it.get('feito_por') == pid:
            de = str(((_oc(E, f"peca/{it.get('id')}") or {}).get('tempera') or {}).get('de') or '')
            if de.startswith('agua-') and de[5:] in TR.AGUAS: usadas[de[5:]] = usadas.get(de[5:], 0) + 1
    if not usadas: return ()
    import ramos
    vilas = []
    for lid in ramos._agua_lugar(E, max(sorted(usadas), key=usadas.get)):      # a Pia é a de qualquer santuário
        l = E['lugares'][lid]
        vilas += [lid] if l.get('pop') else [v for v in l.get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')]
    return tuple(q for q, x in E['gente'].items() if x.get('lugar') in vilas and x.get('estado') == 'vivo' and not x.get('jogador'))


def _obras_dadas(E, pid, quem):
    return sorted(str(k) for k, it in E['itens']['itens'].items() if it.get('feito_por') == pid and (it.get('cat') or 0) >= 1 and it.get('dono') in quem)


def _agua_serve(E, pid):
    """o dever das Águas: uma obra dele, Incomum ou maior, chegou à mão de gente da água depois que o dever abriu"""
    m = _atual(E, pid); d = m.get('dev')
    if not d or d.get('lado') != 'aguas': return
    if set(_obras_dadas(E, pid, _gente_da_agua(E, pid))) - set(d.get('tinha') or []):
        ef, L = cumpre(E, pid, 'aguas'); _ap(E, 'variedade', ef, 'a água recebe o que é dela', [pid]); recado(E, L)


def _letra_dever(E, pid):
    x = _oc(E, 'ramos/letra/dever'); m = _atual(E, pid); d = m.get('dev')
    if not x: return
    ef = [_poe('ramos/letra/dever', None)]
    if d and d.get('xid') is not None:
        l = x.get('letra')
        if l == 'a': d['aceitou'] = True; d['vence'] = max(d['vence'], hoje(E) + 7); ef.append(_poe_ramo(pid, m))
        elif l == 'c':
            if d.get('adiou'): ef.append(_poe_ramo(pid, m))
            else: d['adiou'] = True; d['vence'] += 7; ef.append(_poe_ramo(pid, m))
        elif l == 'b': d['vence'] = hoje(E) - 1; d['negou'] = True; ef.append(_poe_ramo(pid, m))
    _ap(E, 'variedade', ef, 'a resposta sobre o dever', [pid])


def _espera(m):
    """quanto o lado dorme sem dever que o acorde: quem só tem 'nunca fazer' paga guardando a regra"""
    return ACORDA_NUNCA if all(T.DEVERES[k]['t'] == 'nunca' for k in _lados_de(m)) else ACORDA_SEM_DEVER


ACORDA_NUNCA = 28; ACORDA_SEM_DEVER = 91


def _sem_ferro_a_dar(E, pid):
    """nenhuma arma registrada segue quebrada, nem está (consertada) na mão do próprio personagem"""
    import ramos
    I = E['itens']['itens']
    return not ramos.armas_partidas(E) and not any(i in I and I[i].get('dono') == pid for i in (_oc(E, 'ramos/quebradas') or {}))


def _sem_estaca(E, pid): return not (_oc(E, f'ramos/estaca/{pid}') or {}).get('lid')


def _com(E, pid, k):
    d = _atual(E, pid).get('dev') or {}
    if k == 'raspa' and d.get('lado') == k and (x := __import__('ramos_oficio').a_raspar(E, pid, d.get('quem'))): return f"ramos.py raspa {x[0]['id']} {x[1]}, em {(E['lugares'].get(_g(E, d['quem']).get('lugar')) or {}).get('nome', 'casa do dono')}"
    return 'você ainda não fincou: `ramos.py estaca finca ERMO` já cumpre' if k == 'estaca' and _sem_estaca(E, pid) else T.CUMPRE_COM.get(k) or 'ramos.py cumpre'


def _faltou(E, pid, k, d):
    if k in ESTAR_LA and d.get('negou'): return 'chamaram, e você disse que não ia'
    if k == 'estaca' and _sem_estaca(E, pid): return 'você diz que tem terra e ainda não fincou estaca nenhuma'
    return T.FALTOU[k]


def _relogio(E, pid):
    """o relógio do dever, uma vez por dia"""
    m = _atual(E, pid)
    if not m.get('lado') or m.get('perde') or m.get('fundo') == 'solto': return
    h = hoje(E)
    if not no_alcance(E, pid, m):                       # cela, ferida grave, longe demais: o relógio para
        d = m.get('dev')
        if d: d['vence'] += 1
        for k in list(m.get('prox') or {}): m['prox'][k] += 1
        _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o relógio do dever para', [pid]); return
    d = m.get('dev')
    if d:
        if h > d['vence']:
            k = d['lado']
            if k in ESTAR_LA and not d.get('negou') and _lug(E, pid) == d.get('alvo'):      # estava lá quando venceu: é isso que o lado pede
                ef, L = cumpre(E, pid, k); _ap(E, 'variedade', ef, 'estava lá', [pid]); recado(E, ['Você estava lá quando chegaram. ' + ' '.join(L)]); return
            morto = d.get('quem') in E['gente'] and not _vivo(E, d['quem']); nada = k == 'raspa' and not d.get('negou') and not __import__('ramos_oficio').a_raspar(E, pid, d.get('quem'))
            m['dev'] = None
            if (morto or nada) and not d.get('negou'):      # quem pedia morreu, ou já não há o que tirar: ninguém cobra
                _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o dever passa sem falta', [pid]); recado(E, [(f"{_nm(E, d['quem'])} morreu" if morto else 'Não há mais o que tirar daquela peça') + f": o dever do lado {TR.LADOS[k]['nome']} passa sem falta."]); return
            if T.DEVERES[k]['t'] == 'cada': m.setdefault('prox', {})[k] = h + _periodo(k, m)
            if k == 'ferro_partido' and _sem_ferro_a_dar(E, pid):      # a arma sumiu do mundo, ou o dono a consertou: ninguém cobra o que não há
                _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o dever passa sem falta', [pid]); recado(E, [f"Não sobrou arma partida para entregar: o dever do lado {TR.LADOS[k]['nome']} passa sem falta."]); return
            _ap(E, 'variedade', _falta_ef(E, pid, m, k, _faltou(E, pid, k, d)), 'o dever venceu', [pid])
        elif h == d['vence'] and not d.get('xid'):
            recado(E, [f"Hoje vence o dever do lado {TR.LADOS[d['lado']]['nome']} ({_com(E, pid, d['lado'])})."])
        return
    if m.get('dorme') == 'falta' and m.get('avisos') and h - max(m['avisos']) >= _espera(m):      # sem dever que o acorde, o tempo sem falta faz as vezes dele
        m['dorme'] = None; m['faltas'] = max(0, m.get('faltas', 0) - 1); m['seg'] = 0
        _ap(E, 'variedade', [_poe_ramo(pid, m)], 'a falta esfria', [pid]); recado(E, [f"{_espera(m)} dias sem faltar: o que o seu lado abre acorda, e uma falta se apaga."]); return
    x = _dever_abre(E, pid, m)
    if x:
        ef, L = _abre_dever(E, pid, m, x)
        _ap(E, 'variedade', ef, 'o lado cobra', [pid]); recado(E, L)


# =====================================================================================================
# O INIMIGO (§7.2)
# =====================================================================================================
def INIMIGO(E, pid, k):
    """quem pode ser o inimigo do lado k, agora: a primeira linha com alguém vivo a até 3 estradas. Nunca nasce gente"""
    nome = TR.LADOS[k]['inimigo']; perto = _perto_gente(E, pid, 3)
    if nome == 'outro_lado':
        outro = [x for x in TR.PARES.get(TR.LADOS[k]['par'], (None,))[1:] if x != k]
        L = [q for q in perto if (do_mundo(E, _g(E, q)) or {}).get('lado') in outro]
        if L: return L
    if nome == 'dono_da_outra':
        L = sorted({it.get('dono') for it in E['itens']['itens'].values() if it.get('feito_por') == pid and (it.get('cat') or 0) >= 2} & set(perto))
        if L: return L
    if nome == 'grande_que_quebrou':
        L = [q for q in perto if _g(E, q).get('papel') in ('senhor', 'nobre', 'capitão')]
        if L: topo = max(_g(E, q).get('nivel') or 1 for q in L); return [q for q in L if (_g(E, q).get('nivel') or 1) == topo]
    if nome == 'quem_quer_o_alvo':
        a = _atual(E, pid).get('alvo')
        import gente
        L = [q for q in perto if a in E['gente'] and gente.afeto(E, q, a)[1] >= 20]
        if L: return L
    for papeis in T.PAPEIS_INIMIGO.get(nome, ()):
        L = [q for q in perto if _g(E, q).get('papel') in papeis]
        if L: return L
    return []


def _escolhe_inimigo(E, pid, k):
    L = INIMIGO(E, pid, k)
    if not L: return None
    try:
        import lacos_var
        r = lacos_var.rival_de(E)
    except (ImportError, AttributeError, KeyError): r = None
    return r if r in L else estado.sorte_fixa(E, f'ramos|inimigo|{pid}|{k}').choice(L)


def _inimigo_anda(E, pid, campo='inimigo', k_campo='lado'):
    m = _atual(E, pid); k = m.get(k_campo)
    if k not in TR.LADOS or m.get('fundo') == 'solto' or m.get('perde') or m.get('troca'): return
    h = hoje(E); x = m.get(campo)
    if x and not _vivo(E, x['pid']):                    # morreu: o filho herda uma vez, ou some
        filho = next((q for q, t in sorted((_g(E, x['pid']).get('lacos') or {}).items()) if t in ('filho', 'filha') and _vivo(E, q)), None)
        m[campo] = None if not filho or x.get('herdou') else dict(pid=filho, passo=0, d=h + 28, herdou=True)
        _ap(E, 'variedade', [_poe_ramo(pid, m)], '(segredo do Mestre) o inimigo do lado morreu', [pid]); return
    if not x:
        q = _escolhe_inimigo(E, pid, k)
        if not q: return
        m[campo] = dict(pid=q, passo=0, d=h + estado.sorte(E, f'ramos|passo|{pid}').randint(28, 56))
        _ap(E, 'variedade', [_poe_ramo(pid, m)], f'(segredo do Mestre) {_nm(E, q)} sabe do lado', [pid]); return
    if x['passo'] >= 3 or h < x['d']: return
    import gente
    q = x['pid']
    motivo = m.get('faltas') or m.get('cumpriu') or gente.afeto(E, q, pid)[1] >= 20 or m.get('usos')
    if not motivo: return
    x['passo'] += 1; x['d'] = h + estado.sorte(E, f'ramos|passo|{pid}').randint(28, 56); ef = [_poe_ramo(pid, m)]
    if x['passo'] == 1:
        recado(E, ['Alguém anda medindo o que você faz. Para saber quem: ramos.py sinal (1 bloco).'])
    elif x['passo'] == 2:      # a resposta própria do lado, fora da luta, uma vez
        e2, texto = _resposta(E, pid, k, q); ef += e2
        recado(E, [texto])
    else:
        import caixa
        opc = dict(a='encará-lo', b='dar-lhe razão (conta uma falta)', c='propor uma troca: cada um deixa de fazer uma coisa por um ano')
        e2 = {l: [_poe('ramos/letra/inimigo', dict(letra=l, campo=campo, dia=h))] for l in opc}
        if not caixa.nova(E, q, f"resolver o que há entre vocês, por causa do lado {TR.LADOS[k]['nome']}", h + 7, opc, e2, 'a', 'o seu lado'): return
        try:
            import lacos_var
            ef += lacos_var._semana_ef(E)
        except (ImportError, AttributeError): pass
    _ap(E, 'variedade', ef, '(segredo do Mestre) o inimigo do lado anda', [pid])


def _resposta(E, pid, k, q):
    """o que o inimigo faz com a fraqueza do lado k: (efeitos, recado). O que não há para estragar vira boca na praça"""
    import gente
    que, frase = T.RESPOSTA[k]; frase = frase.format(q=_nm(E, q)); p = _g(E, pid)
    if que in ('arma', 'veste'):
        tipo = ('arma',) if que == 'arma' else ('armadura',)
        it = next(((i, x) for i, x in sorted(E['itens']['itens'].items()) if x.get('dono') == pid and x.get('uso') and x.get('tipo') in tipo and (x.get('dur') or [0])[0] > 1), None)
        if it:
            n = min(3, it[1]['dur'][0] - 1)
            return [['item', it[0], 'dur', 'soma', -n]], f"{frase}: {it[1]['nome']} perde {n} de durabilidade."
    if que == 'carvao' or (que == 'fogo' and not (_oc(E, f'ramos/fogo/{pid}') or {}).get('quem')):
        n = min(5, (p.get('carga') or {}).get('carvão', 0))
        if n: return [['pessoa', pid, 'carga.carvão', 'soma', -n]], (f"{frase.split(' levou')[0]} molha o seu carvão: {n} se perdem." if que == 'fogo' else f"{frase}: {n} de carvão se perdem.")
    elif que == 'fogo':
        f = _oc(E, f'ramos/fogo/{pid}')
        return [_poe(f'ramos/fogo/{pid}', dict(f, quem=None))], f"{frase}: diga de novo quem fica (ramos.py fogo fica PESSOA)."
    if que == 'barril':
        b = _marca(E, pid).get('barril')
        if b: return [_pm(pid, 'barril', dict(b, n=b['n'] - 1) if b['n'] > 1 else None)], f"{frase}: uma têmpera se perde."
    if que == 'obra':
        o = next((o for _, o in sorted((E['itens'].get('obras') or {}).items()) if o.get('quem') == pid and o.get('tipo') == 'forjar' and o.get('ramo_d') is not None), None)
        if o: return [['obra', o['id'], 'ramo_d', 'poe', o['ramo_d'] - 1]], f"{frase}: a obra {o['id']} perde um dia de folga (um dia sem bloco nela a para)."
    if que == 'cansaco': return [['pessoa', pid, 'cansaco', 'soma', 1]], f"{frase}: 1 de cansaço."
    if que == 'gente':
        com = gente.companheiros(E, pid)
        if com: return gente.lembra(E, com[0], pid, 'o que me disseram de você', -1), f"{frase}: {_nm(E, com[0])} pensa um pouco pior de você."
    lid = _g(E, q)['lugar']; ef = []
    viz = [v for v in _perto_gente(E, q, 0) if v != pid][:2]
    for v in viz: ef += gente.lembra(E, v, pid, 'o que disseram de você', -1)
    import noticias
    ef += noticias.nova(E, lid, f"andam falando de {_nm(E, pid)}", 1, ('laço',), ja=ef)
    onde = f"em {E['lugares'][lid]['nome']}"
    return ef, (f"{frase}. " if que == 'boca' else '') + (f"Alguém trabalha contra o seu lado: {onde}" if que != 'boca' else f"Fala-se mal de você {onde}") + (f"; {len(viz)} pessoas passam a pensar um pouco pior." if viz else '.')


def _letra_inimigo(E, pid):
    x = _oc(E, 'ramos/letra/inimigo')
    if not x: return
    ef = [_poe('ramos/letra/inimigo', None)]; m = _atual(E, pid); c = x.get('campo', 'inimigo'); i = m.get(c)
    if i:
        import gente
        q = i['pid']; k = m.get('lado')
        if x['letra'] == 'b':
            m[c] = None; ef += gente.lembra(E, q, pid, 'me deu razão', 2); ef.append(_poe_ramo(pid, m))
            _ap(E, 'variedade', ef, 'dar razão', [pid]); m = _atual(E, pid)
            _ap(E, 'variedade', _falta_ef(E, pid, m, k, 'você deu razão a quem cobrava o seu lado'), 'a razão custa uma falta', [pid])
            recado(E, [f"{_nm(E, q)} fica lhe devendo um favor."]); return
        if x['letra'] == 'c':
            m['troca'] = dict(ate=hoje(E) + 364, o=f"{_nm(E, q)} deixa de falar de você; você deixa de usar o seu lado contra a gente de {_nm(E, q)}", quem=q); m[c] = None
            recado(E, [f"A troca: {m['troca']['o']}. Quem quebrar perde o lado."]); ef.append(_poe_ramo(pid, m))
        else: recado(E, [f"Você vai encarar {_nm(E, q)}. A cena é sua: o jeito de vencer é o dele (duelo, conversa ou obra)."])
    _ap(E, 'variedade', ef, 'a resposta ao inimigo do lado', [pid])


def _troca_vence(E, pid):
    m = _atual(E, pid); t = m.get('troca')
    if t and (hoje(E) >= t['ate'] or not _vivo(E, t.get('quem'))):
        m.pop('troca'); _ap(E, 'variedade', [_poe_ramo(pid, m)], 'a troca acabou', [pid]); recado(E, ['A troca feita com quem cobrava o seu lado acabou.'])


# =====================================================================================================
# PERDER (§8)
# =====================================================================================================
def _classe(E, pid): return _g(E, pid).get('classe') if isinstance(_g(E, pid).get('classe'), dict) else None


def _perde_ramo(E, pid, m, porque):
    """o lado vai a ramos_velhos; a classe fica"""
    velhos = list(_marca(E, pid).get('ramos_velhos') or []) + [k for k in _lados_de(m) if k not in (_marca(E, pid).get('ramos_velhos') or [])]
    ef = [_pm(pid, 'ramos_velhos', velhos), _poe_ramo(pid, {})]
    return ef


def _perder(E, pid):
    m = _atual(E, pid); h = hoje(E); c = _classe(E, pid)
    if not m.get('lado'): return
    p = m.get('perde')
    if p:
        if not c: _ap(E, 'classe', _perde_ramo(E, pid, m, p['por']), 'o lado se perde', [pid]); return
        if not c.get('apagada'):        # acendeu por outro caminho (a penitência): volta sem o lado
            _ap(E, 'classe', _perde_ramo(E, pid, m, p['por']), 'o lado não volta', [pid]); recado(E, [f"A classe acendeu por outro caminho: o lado {TR.LADOS[p['k']]['nome']} não volta com ela."]); return
        if h >= p['volta']:
            ef = [['pessoa', pid, 'classe', 'acende', True]] + _perde_ramo(E, pid, m, p['por'])
            if _ap(E, 'classe', ef, 'a classe acende um degrau abaixo, sem o lado', [pid]): recado(E, [f"A classe acende um degrau abaixo, e o lado {TR.LADOS[p['k']]['nome']} não volta."])
        return
    if m.get('faltas', 0) >= 3 and len(m.get('avisos') or []) >= 2:
        k = m['lado']
        if not c or c.get('apagada'): return
        carta = carta_ef(E, m.get('dev'))
        m['perde'] = dict(por='falta', volta=h + 28, k=k, faz=0 if m.get('perdeu') else 2, degrau=c.get('degrau', 0)); m['dev'] = None
        ef = carta + [['pessoa', pid, 'classe', 'apaga', dict(motivo='faltou ao lado', ate=h + 35)], _poe_ramo(pid, m)]
        if _ap(E, 'classe', ef, 'o lado se perde por falta', [pid]):
            recado(E, [f"A classe se apaga: você faltou três vezes ao lado {TR.LADOS[k]['nome']}. " + (f"Já voltou uma vez: agora o lado não volta, e em 28 dias a classe acende um degrau abaixo." if m.get('perdeu') else
                       f"Volta em 28 dias UMA vez, se cumprir o dever duas vezes (ramos.py cumpre), com {VOLTA_ENTRE} dias entre as duas; senão acende um degrau abaixo e sem o lado.")])
        return
    _desuso(E, pid, m, c)
    _corpo(E, pid)


VOLTA_ENTRE = 7      # dias entre os dois cumprimentos que trazem de volta o lado perdido


def _volta_perdida(E, pid, m):
    """cumprir em dobro depois da 3ª falta"""
    p = m['perde']
    if hoje(E) < p.get('ult', -999) + VOLTA_ENTRE: _nada(f"a segunda paga pede {VOLTA_ENTRE} dias de permeio: a partir do Dia {p['ult'] + VOLTA_ENTRE}")
    p['faz'] -= 1; p['ult'] = hoje(E)
    if p['faz'] > 0: return [_poe_ramo(pid, m)], [f"Uma das duas está paga. Falta mais {p['faz']} (ramos.py cumpre), entre o Dia {hoje(E) + VOLTA_ENTRE} e o Dia {p['volta']}."]
    c = _classe(E, pid); k = p['k']; m.pop('perde'); m['faltas'] = 0; m['avisos'] = []; m['dorme'] = None; m['perdeu'] = hoje(E)
    ef = [['pessoa', pid, 'classe', 'acende', True]]
    if p.get('degrau'): ef.append(['pessoa', pid, 'classe', 'degrau', p['degrau']])
    return ef + [_poe_ramo(pid, m)], [f"A classe acende, com o degrau de antes e o lado {TR.LADOS[k]['nome']}."]


def _treino(E, pid, c):
    import classe
    maes = classe.ficha_de(E, c['chave']).get('maes') or () if c else ()
    t = _g(E, pid).get('treino') or {}
    return sum(v for k, v in t.items() if k in maes and isinstance(v, (int, float))), sum(v for k, v in t.items() if k not in maes and isinstance(v, (int, float)))


def _desuso(E, pid, m, c):
    """182 dias sem o treino do caminho mudar, com o de outro mudando: o ato dorme; aos 364, um degrau abaixo"""
    if not c: return
    meu, resto = _treino(E, pid, c); h = hoje(E); x = m.get('mexeu')
    if not x or len(x) < 3 or x[0] != meu:
        m['mexeu'] = [meu, h, resto]
        if m.get('dorme') == 'desuso': m['dorme'] = None; recado(E, ['A mão lembrou: o que o seu lado abre acorda.'])
        _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o ofício se mexe', [pid])
        return
    if resto <= x[2]: return      # ninguém mais treinou: é só descanso
    d = h - x[1]
    if d >= 364 and m.get('desc') != x[1]:
        m['desc'] = x[1]; m['mexeu'] = [meu, h, resto]; m.pop('aviso_desuso', None)
        ef = [['pessoa', pid, 'classe', 'apaga', dict(motivo='o ofício parado', ate=h + 1)], ['pessoa', pid, 'classe', 'acende', True], _poe_ramo(pid, m)]
        if c.get('degrau', 0) >= 1 and not c.get('apagada') and _ap(E, 'classe', ef, 'um ano sem o ofício: um degrau abaixo', [pid]): recado(E, ['Um ano sem o seu ofício: a classe desceu um degrau.'])
        return
    for marco, txt in ((182, 'O que o seu lado abre dorme: meio ano sem o ofício. Volta treinando 7 dias só nele.'), (154, 'Um conhecido o trata pelo ofício novo.'), (91, 'A mão procurou, e não achou.')):
        if d >= marco and (m.get('aviso_desuso') or 0) < marco:
            m['aviso_desuso'] = marco
            if marco >= 182: m['dorme'] = 'desuso'
            recado(E, [txt]); _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o ofício parado', [pid]); return


def _corpo(E, pid):
    """sequela sem arrimo na mão, no olho ou na perna: o ato dorme; com o arrimo, acorda"""
    m = _atual(E, pid); s = _marca(E, pid).get('sequela') or {}
    mal = any(k in ('braços', 'mãos', 'pernas', 'cabeça', 'braço', 'mão', 'olho', 'perna') and not (v or {}).get('arrimo') for k, v in s.items())
    if mal and not m.get('dorme'):
        m['dorme'] = 'corpo'; _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o corpo não deixa', [pid]); recado(E, ['O corpo não deixa: o que o seu lado abre dorme até haver um arrimo.'])
    elif not mal and m.get('dorme') == 'corpo':
        m['dorme'] = None; _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o arrimo devolve a mão', [pid]); recado(E, ['Com o arrimo, o que o seu lado abre acorda.'])


def _viu_velho(E, pid):
    """classe fora da linha do lado: o lado acaba sem castigo"""
    m = _atual(E, pid); c = _classe(E, pid)
    if not m.get('lado') or not m.get('classe') or not c or c['chave'] == m['classe'] or m.get('perde'): return
    import classe
    a, b = classe.ficha_de(E, m['classe']), classe.ficha_de(E, c['chave'])
    if a and b and classe._mesma_linha(a, b): return
    _ap(E, 'variedade', _perde_ramo(E, pid, m, 'outra classe'), 'o lado fica para trás', [pid]); recado(E, [f"Outra vida, outro ofício: o lado {TR.LADOS[m['lado']]['nome']} fica para trás, sem castigo."])


# =====================================================================================================
# TRAIR (§9)
# =====================================================================================================
def _outro_do_par(m):
    par = m.get('par'); k = m.get('lado')
    if par not in TR.PARES: return None
    return next((x for x in TR.PARES[par][1:] if x != k), None)


def _vitima(E, pid, comprador):
    import gente
    L = sorted(q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and not x.get('jogador') and q != comprador and gente.afeto(E, q, pid)[0] >= 20 and _anos(x) >= 20)
    return estado.sorte_fixa(E, f'ramos|vitima|{pid}').choice(L) if L else None


def _oferta_trai(E, pid):
    m = _atual(E, pid); i = m.get('inimigo') or {}
    if m.get('par') not in T.TRAI or not i or i.get('passo', 0) < 2 or m.get('traiu') or m.get('par2') or m.get('perde') or _oc(E, 'ramos/oferta'): return
    h = hoje(E)
    if h - (_oc(E, 'ramos/oferta_dia') or -999) < 182 or _outro_do_par(m) is None: return
    q = i['pid']; v = _vitima(E, pid, q)
    if not v or not _vivo(E, q): return
    comprador = q if _g(E, q).get('moedas', 0) >= 20 else next((k for k in _perto_gente(E, pid, 3, ('mercador', 'nobre', 'senhor')) if _g(E, k).get('moedas', 0) >= 20 and k != v), None)
    if not comprador: return
    preco = min(80, max(20, _g(E, comprador)['moedas'] // 2)); ato, alcunha = T.TRAI[m['par']]
    of = dict(quem=comprador, vitima=v, preco=preco, par=m['par'], dia=h, prazo=h + 7)
    import caixa
    opc = dict(a=f'aceitar (ramos.py trai)', b='recusar')
    e2 = {l: [_poe('ramos/letra/trai', dict(letra=l, dia=h))] for l in opc}
    if not _ap(E, 'variedade', [_poe('ramos/oferta', of), _poe('ramos/oferta_dia', h)], '(segredo do Mestre) uma oferta', [pid]): return
    if not caixa.nova(E, comprador, f"por {preco} de prata, que você faça o que o seu lado proíbe, contra {_nm(E, v)}: {ato}", h + 7, opc, e2, 'b', 'o seu lado'):
        _ap(E, 'variedade', [_poe('ramos/oferta', None)], 'a oferta não coube', [pid])


def _letra_trai(E, pid):
    x = _oc(E, 'ramos/letra/trai')
    if x:
        ef = [_poe('ramos/letra/trai', None)]
        if x.get('letra') == 'b': ef.append(_poe('ramos/oferta', None))
        _ap(E, 'variedade', ef, 'a resposta à oferta', [pid])
    of = _oc(E, 'ramos/oferta')
    if of and (hoje(E) > of['prazo'] or not _vivo(E, of['vitima']) or not _vivo(E, of['quem'])):
        _ap(E, 'variedade', [_poe('ramos/oferta', None)], 'a oferta caiu', [pid]); recado(E, ['A proposta que lhe fizeram caiu.'])


# =====================================================================================================
# O MUNDO COM A MESMA COISA (§12) E A FILA DOS SINAIS
# =====================================================================================================
def _lado_nm(k): return TR.LADOS[k]['nome']


def _mundo(E, pid):
    """a cada 28 dias: no máximo um passo de um vivo de nível 30+ a até 3 estradas"""
    h = hoje(E); desde = _oc(E, 'ramos/desde')
    if desde is None or h == desde or (h - desde) % 28: return
    r = estado.sorte(E, 'ramos|mundo')
    cand = [(q, x) for q in _perto_gente(E, pid, 3) for x in [do_mundo(E, _g(E, q))] if x]
    if not cand: return
    import noticias
    rival = None
    try:
        import lacos_var
        rival = lacos_var.rival_de(E)
    except (ImportError, AttributeError, KeyError): pass
    meu = _atual(E, pid)
    if rival and _vivo(E, rival) and meu.get('lado') and not (_marca(E, rival).get('ramo')) and _outro_do_par(meu):
        k = _outro_do_par(meu); _ap(E, 'variedade', [_poe_ramo(rival, _novo_ramo(E, rival, k))] + noticias.nova(E, _g(E, rival)['lugar'], f'{_nm(E, rival)} tomou um caminho: agora é {_lado_nm(k)}', 2, ('laço',)), f'(segredo do Mestre) o rival toma o lado que ele recusou', [rival]); return
    q, x = r.choice(cand); k = x['lado']; lid = _g(E, q)['lugar']
    tipo = r.choices(['firma', 'dever', 'falta', 'trai', 'perda'], [6, 3, 2, 1, 1])[0]
    m = _marca(E, q).get('ramo')
    if not m or tipo == 'firma':
        if not m: ef = [_poe_ramo(q, _novo_ramo(E, q, k, x['par']))]; txt = f'{_nm(E, q)} fez-se {_lado_nm(k)}'; peso = 1
        else: ef = []; txt = f'{_nm(E, q)} cumpriu o que {_lado_nm(k)} pede'; peso = 1
    else:
        m = copy.deepcopy(m)
        if tipo == 'dever': ef = []; txt = f'{_nm(E, q)} cumpriu o que {_lado_nm(k)} pede'; peso = 1
        elif tipo == 'falta': m['faltas'] = min(2, m.get('faltas', 0) + 1); ef = [_poe_ramo(q, m)]; txt = f'{_nm(E, q)} faltou ao que {_lado_nm(k)} pede'; peso = 1
        elif tipo == 'trai':
            if not _oc(E, 'ramos/trai') and not _oc(E, 'alma/trai') and not m.get('traiu'): _arma_trai(E, q)
            return
        else:
            ef = [_poe_ramo(q, {})]; velhos = list((_marca(E, q).get('ramos_velhos') or [])) + [k]; ef.append(_pm(q, 'ramos_velhos', velhos)); txt = f'{_nm(E, q)} já não é {_lado_nm(k)}'; peso = 2
    ef += noticias.nova(E, lid, txt, peso, ('laço',), ja=ef)
    if ef: _ap(E, 'variedade', ef, f'(segredo do Mestre) o mundo dos lados anda: {tipo}', [q], lid)


def _sinais_dias():
    import tabelas_segredo
    return (getattr(tabelas_segredo, 'RAMOS', None) or {}).get('SINAIS') or dict(sinal2=(14, 28), sinal3=(28, 42), ato=(42, 56))


def _arma_trai(E, q):
    """o mundo trai com três sinais: o primeiro agora, os outros em 14 a 28 e 28 a 42 dias, o ato em 42 a 56"""
    if _oc(E, 'ramos/trai') or _oc(E, 'alma/trai') or not _vivo(E, q): return False
    m = _marca(E, q).get('ramo') or {}; h = hoje(E); lid = _g(E, q)['lugar']
    par = m.get('par') or TR.LADOS[m.get('lado') or 'porta']['par']
    L = [k for k in _perto_gente(E, q, 0) if _g(E, k).get('papel') in ('sacerdote', 'curandeiro', 'taverneiro', 'ancião')] or _perto_gente(E, q, 0)
    if not L: return False
    v = estado.sorte_fixa(E, f'ramos|trai|{q}').choice(L); r = estado.sorte(E, f'ramos|trai|{q}')
    S = _sinais_dias()
    rec = dict(quem=q, par=par, vitima=v, passo=1, d=h + r.randint(*S['sinal2']), d3=h + r.randint(*S['sinal3']), ato=h + r.randint(*S['ato']), vistos=[])
    _ap(E, 'variedade', [_poe('ramos/trai', rec)], '(segredo do Mestre) o primeiro sinal', [q], lid)
    _sinal(E, rec, 0)
    return True


SINAL = ('{n} faz uma coisa que não é do seu jeito.', 'Na hora em que {n} sempre está, quem está é outro.', '{n} diz que esteve num lugar ontem; quem estava lá não o viu.')


def _sinal(E, rec, i):
    eu = _eu(E)
    if not eu or not _vivo(E, rec['quem']) or _dist(E, _g(E, eu)['lugar'], _g(E, rec['quem'])['lugar']) > 1: return      # o sinal que ninguém vê não conta
    recado(E, [SINAL[i].format(n=_nm(E, rec['quem']))])
    rec['vistos'] = (rec.get('vistos') or []) + [i]
    _ap(E, 'variedade', [_poe('ramos/trai', rec)], '(segredo do Mestre) o sinal foi visto', [rec['quem']])


def _trai_mundo(E, pid):
    t = _oc(E, 'ramos/trai')
    if not t: return
    t = copy.deepcopy(t); h = hoje(E); q = t['quem']
    if not _vivo(E, q) or not _vivo(E, t['vitima']): _ap(E, 'variedade', [_poe('ramos/trai', None)], 'o relógio parou', [pid]); return
    if h < t['d']: return
    if t['passo'] < 3:
        i = t['passo']; t['passo'] += 1; t['d'] = max(t['d3'], h + 14) if t['passo'] == 2 else max(t['ato'], h + 14)
        _ap(E, 'variedade', [_poe('ramos/trai', t)], '(segredo do Mestre) outro sinal', [q]); _sinal(E, t, i); return
    m = copy.deepcopy(_marca(E, q).get('ramo') or {})
    ato, alcunha = T.TRAI.get(t['par'], T.TRAI['aco'])
    ef = []
    if m.get('lado'): m['par2'] = _outro_do_par(dict(m, par=t['par'])); m['traiu'] = dict(de=m['lado'], dia=h, quem=t['vitima']); m['fundo'] = 'traiu'; ef.append(_poe_ramo(q, m))
    ef.append(_poe('ramos/trai', None))
    import noticias, gente
    ef += noticias.nova(E, _g(E, q)['lugar'], f"{_nm(E, q)} traiu quem contava com ele ({_nm(E, t['vitima'])}): agora o chamam de \"{alcunha}\"", 3, ('laço', 'traição'), ja=ef)
    ef += gente.lembra(E, t['vitima'], q, 'me traiu', -3)
    _ap(E, 'variedade', ef, '(segredo do Mestre) a traição', [q, t['vitima']])


def _fila_item(E, pid, item):
    """um passo da fila: True se andou (ou não pode andar nunca: pula)"""
    _, que, quem, outro = item
    import fila
    if que == 'firma' or que == 'sem_sombra' or que == 'encomenda':
        cands = [quem, outro]
        if isinstance(quem, str): cands = [(quem, 'aguas')]
        for c in cands:
            if not c: continue
            q, k = c
            if not _vivo(E, q) or k not in TR.FEITOS: continue
            if que == 'firma':
                if _marca(E, q).get('ramo'): return True
                return _ap(E, 'variedade', [_poe_ramo(q, _novo_ramo(E, q, k))] + fila.marca_ef(E, 'ramos', que), f'(segredo do Mestre) {_nm(E, q)} toma o seu lado', [q])
            if que == 'sem_sombra':
                if _dist(E, _g(E, pid)['lugar'], _g(E, q)['lugar']) > 3: return False
                if not _ap(E, 'variedade', fila.marca_ef(E, 'ramos', que), '(segredo do Mestre) a lâmina sem sombra', [q]): return False
                recado(E, [f"{_nm(E, q)} tem na banca uma lâmina que não faz sombra."]); return True
            if not _ap(E, 'variedade', fila.marca_ef(E, 'ramos', que), '(segredo do Mestre) a encomenda', [q]): return False
            recado(E, [f"{_nm(E, q)} pergunta por alguém que faça o que não se faz em qualquer forja."]); return True
        return True
    if que == 'panela':
        casa = _g(E, pid)['lugar']
        pobres = sorted(_perto_gente(E, pid, 0), key=lambda q: _g(E, q).get('moedas', 0))
        if estado.estacao(E) != 'inverno' or not pobres: return True
        q = pobres[0]
        if not _ap(E, 'variedade', fila.marca_ef(E, 'ramos', que), '(segredo do Mestre) a panela', [q]): return False
        recado(E, [f"{_nm(E, q)} anda com uma panela à porta de quem tem fogo."]); return True
    if que == 'sinal1':
        for c in (quem, outro):
            if not c: continue
            q, k = c
            if k not in TR.FEITOS or not _vivo(E, q) or _oc(E, 'alma/trai') or _oc(E, 'ramos/trai'): continue
            if not _marca(E, q).get('ramo') and not _ap(E, 'variedade', [_poe_ramo(q, _novo_ramo(E, q, k))], f'(segredo do Mestre) o lado de {_nm(E, q)}', [q]): return False
            if not _arma_trai(E, q): return True
            _ap(E, 'variedade', fila.marca_ef(E, 'ramos', que), '(segredo do Mestre) o primeiro sinal', [q]); return True
        return not (_oc(E, 'alma/trai'))
    return True


def _fila(E, pid):
    """a fila das novidades da área: o texto e a ordem em tabelas_segredo.RAMOS['FILA']"""
    import tabelas_segredo, fila
    F = (getattr(tabelas_segredo, 'RAMOS', None) or {}).get('FILA') or []
    desde = _oc(E, 'ramos/desde')
    if desde is None: return
    n = _oc(E, 'ramos/fila_n') or 0
    if n >= len(F) or hoje(E) - desde < F[n][0]: return
    if not fila.vez(E, 'ramos'):
        _ap(E, 'variedade', fila.espera_ef(E, 'ramos'), '(segredo do Mestre) os lados esperam a vez', [pid]); return
    if _fila_item(E, pid, F[n]): _ap(E, 'variedade', [_poe('ramos/fila_n', n + 1)], '(segredo do Mestre) a fila dos lados anda', [pid])


# =====================================================================================================
# O QUE O MUNDO FAZ COM A MESMA COISA (§12), A LEI (§8), DOIS NO GRUPO (§7.4) E A LIÇÃO
# =====================================================================================================
def _agua_cobicada(E, pid):
    """(§12) no terceiro barril da estação, quem bebe daquela água cobra 14 dias antes (uma vez por estação)"""
    m = _atual(E, pid); b = _marca(E, pid).get('barril')
    if 'aguas' not in _lados_de(m) or not b: return
    est = hoje(E) // 91; x = _oc(E, f'ramos/colhas/{pid}') or {}
    if x.get('ate') == b['ate']: return
    n = x.get('n', 0) + 1 if x.get('est') == est else 1
    ef = [_poe(f'ramos/colhas/{pid}', dict(ate=b['ate'], n=n, est=est))]
    if n == 3 and (m.get('prox') or {}).get('aguas'):
        m['prox']['aguas'] -= 14; ef.append(_poe_ramo(pid, m)); recado(E, ['Quem bebe da sua água reparou: três barris numa estação. A cobrança vem 14 dias antes.'])
    _ap(E, 'variedade', ef, 'a água tem dono', [pid])


def _lei(E, pid):
    """(§8) na terra do reino que proíbe o lado: a primeira chegada é aviso; depois o que ele abre dorme enquanto estiver ali"""
    import reinos
    m = _atual(E, pid)
    if not m.get('lado'): return
    r = reinos.reino_de(E, _lug(E, pid)); x = T.LEI_LADO.get(r)
    proibido = bool(x) and any(k in x[0] for k in _lados_de(m))
    if not proibido:
        if m.get('dorme') == 'lei' or m.get('insiste'):
            if m.get('dorme') == 'lei': m['dorme'] = None; recado(E, ['Fora daquela terra, o que o seu lado abre acorda.'])
            m.pop('insiste', None); _ap(E, 'variedade', [_poe_ramo(pid, m)], 'saiu da terra que proíbe', [pid])
        return
    av = m.get('lei_aviso') or []
    if r not in av:
        m['lei_aviso'] = av + [r]; _ap(E, 'variedade', [_poe_ramo(pid, m)], 'o marco da estrada avisa', [pid])
        recado(E, ['O marco da estrada avisa: nesta terra o seu lado é proibido. A partir de amanhã o que ele abre dorme aqui (ramos.py lei insiste, se for fazer assim mesmo).'])
    elif not m.get('dorme') and m.get('insiste') != r:
        m['dorme'] = 'lei'; _ap(E, 'variedade', [_poe_ramo(pid, m)], 'a terra proíbe o lado', [pid])


def c_lei(E, eu, pos, op):
    _pronto(E, eu); m = _atual(E, eu)
    if m.get('dorme') != 'lei': _nada('aqui a lei não segura o seu lado')
    import reinos, reinos_leis
    r = reinos.reino_de(E, _lug(E, eu))
    if not pos or pos[0] != 'insiste' or 'sim' not in pos: return 'Fazer assim mesmo: o que o lado abre volta a agir nesta terra, e a lei do reino cobra como crime (quem viu, conta). Para isso: ramos.py lei insiste sim.'
    m['dorme'] = None; m['insiste'] = r
    _ap(E, 'reino', [_poe_ramo(eu, m)], f'{_nm(E, eu)} insiste contra a lei do lugar', [eu])
    L = reinos_leis.crime(E, eu, T.LEI_LADO[r][1], viu=_perto_gente(E, eu, 0)[:3])
    return '\n'.join(['Feito: o lado age aqui de novo, até você sair desta terra.'] + list(L or []))


def _compra_falta(E, pid):
    """(§12) Orvália compra a primeira falta de quem já deve no cordão de Quitânia: a falta some, o nó sobe 10. Uma vez por ano"""
    x = _oc(E, 'ramos/letra/compra'); m = _atual(E, pid); nos = dict(_marca(E, pid).get('nos') or {})
    if x:
        ef = [_poe('ramos/letra/compra', None)]
        if x.get('letra') == 'a' and m.get('faltas') and nos:
            i = sorted(nos)[0]; nos[i] = dict(nos[i], valor=nos[i]['valor'] + 10); m['faltas'] -= 1
            if m.get('dorme') == 'falta' and m['faltas'] < 2: m['dorme'] = None
            ef += [_pm(pid, 'nos', nos), _poe_ramo(pid, m)]; recado(E, ['Orvália pagou por você: a falta some, e o seu nó sobe 10.'])
        _ap(E, 'variedade', ef, 'a resposta a quem compra faltas', [pid]); return
    h = hoje(E)
    if m.get('faltas') != 1 or not nos or h - (_oc(E, f'ramos/comprou/{pid}') or -999) < 364: return
    q = next(iter(_perto_gente(E, pid, 3, ('mago', 'escriba', 'mercador'))), None)
    if not q: return
    import caixa
    opc = dict(a='sim: a falta some, e o meu nó sobe 10', b='não'); e2 = {l: [_poe('ramos/letra/compra', dict(letra=l, dia=h))] for l in opc}
    if caixa.nova(E, q, 'em nome de Orvália, comprar a sua falta com o lado', h + 7, opc, e2, 'b', 'o seu lado'):
        _ap(E, 'variedade', [_poe(f'ramos/comprou/{pid}', h)], 'a oferta pela falta', [pid])


def _opostos(E, a, b):
    """(o par, o lado de a, o lado de b) se são lados opostos da mesma pergunta"""
    def l(k):
        if k == _eu(E): m = _atual(E, k); return (m.get('lado'), m.get('par'))
        x = do_mundo(E, _g(E, k)) or {}; return (x.get('lado'), x.get('par'))
    la, pa = l(a); lb, pb = l(b)
    for par in (pa, pb):
        if par in TR.PARES and la and lb and {la, lb} == set(TR.PARES[par][1:]): return par, la, lb
    return None


def _discussao(E, pid):
    """(§7.4) dois lados opostos no mesmo grupo: a cada 14 dias juntos, uma discussão com a pergunta do par; calar três vezes, um vai embora"""
    import gente
    x = _oc(E, 'ramos/letra/par')
    if x:
        ef = [_poe('ramos/letra/par', None)]; a, b, letra = x['a'], x['b'], x['letra']
        if _vivo(E, a) and _vivo(E, b):
            if letra in ('a', 'b'):
                s, o = (a, b) if letra == 'a' else (b, a)
                if s != pid: ef += gente.lembra(E, s, pid, 'ficou do meu lado', 1)
                if o != pid: ef += gente.lembra(E, o, pid, 'ficou contra mim', -1)
            else:
                k = f'ramos/par/{a}+{b}'; y = _oc(E, k) or {}; cal = y.get('calou', 0) + 1
                ef.append(_poe(k, dict(y, calou=cal)))
                vai = b if b != pid else a
                if cal >= 3 and vai != pid and vai in gente.companheiros(E, pid):
                    ef += [['pessoa', pid, f'lacos.{vai}', 'poe', None], ['pessoa', vai, f'lacos.{pid}', 'poe', None]] + gente.lembra(E, vai, pid, 'calou quando eu precisava de resposta', -2)
                    recado(E, [f"{_nm(E, vai)} junta as coisas e vai: três vezes você calou."])
        _ap(E, 'variedade', ef, 'a discussão do grupo', [pid]); return
    if any('dois dos seus' in y.get('motivo', '') for _, y in __import__('caixa').abertos(E)): return
    com = [k for k in gente.companheiros(E, pid) if estado.onde(E, k) == _lug(E, pid)]
    todos = [pid] + com
    for i, a in enumerate(todos):
        for b in todos[i + 1:]:
            o = _opostos(E, a, b)
            if not o: continue
            k = f'ramos/par/{a}+{b}'; y = _oc(E, k) or {}
            if y.get('visto') == hoje(E): continue
            n = y.get('dias', 0) + 1
            if n < T.DIAS_DISCUSSAO: _ap(E, 'variedade', [_poe(k, dict(y, dias=n, visto=hoje(E)))], 'dois lados no mesmo grupo', [pid]); continue
            par, la, lb = o; import caixa
            quem = b if b != pid else a
            na = _nm(E, a) if a != pid else 'você'; opc = dict(a=f"{na}: {TR.LADOS[la]['nome']}", b=f"{_nm(E, b)}: {TR.LADOS[lb]['nome']}", c='calar')
            e2 = {l: [_poe('ramos/letra/par', dict(letra=l, a=a, b=b))] for l in opc}
            if caixa.nova(E, quem, f"de que lado você fica? {TR.PARES[par][0]}", hoje(E) + 7, opc, e2, 'c', 'dois dos seus discutem'):
                _ap(E, 'variedade', [_poe(k, dict(y, dias=0, visto=hoje(E)))], 'a discussão começa', [pid])
            return


def c_licao(E, eu, pos, op):
    """a lição de quem perdeu o lado: vale o FEZ inteiro dele (4 blocos)"""
    _pronto(E, eu)
    if not pos: _nada('uso: ramos.py licao PESSOA [LADO]')
    q = _R()._pessoa(E, eu, pos[0])
    if q == eu or not _R().aqui(E, eu, q): _nada(f'{_nm(E, q)} não está aqui para ensinar')
    velhos = [k for k in _marca(E, q).get('ramos_velhos') or [] if k in TR.FEITOS]
    if len(pos) > 1: velhos = [k for k in velhos if k == pos[1]]
    if not velhos: _nada(f'{_nm(E, q)} não tem lado perdido para ensinar')
    import gente
    if gente.opiniao(E, q, eu)[0] < 1: _nada(f'{_nm(E, q)} não conta isso a quem mal conhece (a opinião de {_nm(E, q)} sobre você precisa ser 1 ou mais)')
    k = velhos[0]; meu = _atual(E, eu)
    if meu.get('traiu') and meu.get('par') in TR.PARES and k in TR.PARES[meu['par']][1:]: _nada(f'{_nm(E, q)} não ensina quem traiu')
    if fez(E, eu, k)[0]: _nada(f"você já fez o que o lado {TR.LADOS[k]['nome']} pede")
    c, n = T.FEZ[k][1][0]
    gasto = _gasta(E, eu, 4, f"ouve de {_nm(E, q)} o que custou o lado {TR.LADOS[k]['nome']}")
    if c.startswith('v:'): v = dict(_marca(E, eu).get('vistos') or {}); v[c[2:]] = n; ef = [_pm(eu, 'vistos', v)]
    else:
        m = _conta_marca(E, eu); m[c] = {f'licao-{q}': n} if c in T.SEGUIDAS or isinstance(m.get(c), dict) else n; ef = [_pm(eu, 'ramo_conta', m)]
    estado.aplica(E, 'servico', ef, quem=[eu, q], texto=f'{_nm(E, q)} conta o que custou')
    return f"{_nm(E, q)} conta o que o lado {TR.LADOS[k]['nome']} lhe custou, e o que ele fecha: {TR.TELA[k][1]}{gasto}. Agora você pode escolher esse lado quando a sua classe o perguntar."


# =====================================================================================================
# A CLASSE QUE A RUA DÁ (§10): marca.dada = {K: {passo 1..3, onde, dia, visto, base, limpa, fez}}; uma viva por vez
# =====================================================================================================
def _fatos(E, pid, K):
    d = T.DADAS[K]
    if d['c']: return conta(E, pid, d['c'])
    por = {}
    for it in E['itens']['itens'].values():
        q = it.get('dono')
        if it.get('feito_por') == pid and it.get('tipo') in ('arma', 'escudo') and q != pid and _vivo(E, q): lid = _g(E, q)['lugar']; por[lid] = por.get(lid, 0) + 1
    return max(por.values(), default=0)


def dada(E, pid):
    """(o nome, o passo, 'veste'|None) da classe que a rua deu, ou None"""
    D = _marca(E, pid).get('dada') or {}
    K = next((k for k, x in D.items() if k in T.DADAS and x.get('passo')), None)
    return (K, D[K]['passo'], D[K].get('fez')) if K else None


def _casa(E, pid): return _marca(E, pid).get('oficina_propria') or _g(E, pid)['lugar']


def _armadas(E, pid): return sum(1 for it in E['itens']['itens'].values() if it.get('feito_por') == pid and it.get('tipo') in ('arma', 'escudo') and it.get('dono') not in (pid, None))


def _jurou_calado(E, pid): return 'Nome Calado' in str(_g(E, pid).get('dons') or '') or 'nome_calado' in str(_g(E, pid).get('dons') or '')


def _dadas(E, pid):
    h = hoje(E); D = copy.deepcopy(_marca(E, pid).get('dada') or {}); K = next((k for k in D if k in T.DADAS and D[k].get('passo')), None)
    neg = D.get('_nega') or []
    if not K:
        cand = [(f / T.DADAS[k]['n'], k, f) for k in sorted(T.DADAS) for f in [_fatos(E, pid, k)] if f - (D.get('_base') or {}).get(k, 0) >= T.DADAS[k]['n'] and k not in neg]
        if not cand: return
        _, K, f = max(cand); lid = _casa(E, pid)
        D[K] = dict(passo=1, onde=lid, dia=h, visto=f, fez=None, limpa=conta(E, pid, 'd_limpa'), armadas=_armadas(E, pid))
        q = next(iter(_perto_gente(E, pid, 0)), None)
        recado(E, [f"{_nm(E, q) if q else 'Alguém'} o chama, na cara, de \"{T.DADAS[K]['nome']}\"."])
        _ap(E, 'variedade', [_pm(pid, 'dada', D)], 'a boca dá um nome', [pid]); return
    x = D[K]; f = _fatos(E, pid, K); d = T.DADAS[K]
    if K == 'na_frente' and x.get('fez') == 'veste' and _lug(E, pid) != x['onde'] and any(not fr.get('fim') and fr.get('onde') == x['onde'] and fr.get('passo', 0) >= 1 for fr in (E['mundo'].get('frentes') or {}).values()):
        import gente
        ef = []
        for c in gente.companheiros(E, pid): ef += gente.lembra(E, c, pid, 'foi embora com o perigo à porta', -2)
        D.pop(K); D['_base'] = dict(D.get('_base') or {}, **{K: f})
        recado(E, [f"Você saiu com o perigo à porta: ninguém mais o chama de \"{d['nome']}\"."]); _ap(E, 'variedade', ef + [_pm(pid, 'dada', D)], 'o nome se desfaz', [pid]); return
    if f > x.get('visto', 0):
        x['visto'] = f; x['dia'] = h
        teto = 1 if _jurou_calado(E, pid) or not any(q for q in E['gente'] if q != pid and _g(E, q).get('lugar') == x['onde'] and _vivo(E, q)) else 3
        if x['passo'] < teto:
            x['passo'] += 1
            if x['passo'] == 2: recado(E, [f"Em {E['lugares'][x['onde']]['nome']} já o tratam como \"{d['nome']}\": {d['rua']}. Responda quando quiser: ramos.py dada veste|nega (calar deixa como está)."])
        _ap(E, 'variedade', [_pm(pid, 'dada', D)], 'a rua anda', [pid]); return
    if h - x['dia'] >= 91 and x.get('fez') != 'veste':
        x['passo'] -= 1; x['dia'] = h
        if not x['passo']: D.pop(K); D['_base'] = dict(D.get('_base') or {}, **{K: f}); recado(E, [f"Ninguém mais o chama de \"{d['nome']}\"."])
        _ap(E, 'variedade', [_pm(pid, 'dada', D)], 'o nome esfria', [pid])


def dada_mesa(E):
    """o que `ramos.py ver` diz sobre o nome da rua"""
    eu = _eu(E); x = dada(E, eu) if eu else None
    if not x: return []
    K, passo, fz = x; d = T.DADAS[K]; onde = E['lugares'].get((_marca(E, eu)['dada'][K]).get('onde'), {}).get('nome', '?')
    if fz == 'veste': return [f"A rua: você é {d['nome']} (veste). {d['veste']}. Fecha: {d['fecha']}."]
    if passo == 1: return [f"A rua: alguém o chama de \"{d['nome']}\"."]
    return [f"A rua: em {onde} o tratam como \"{d['nome']}\" ({d['rua']}). Veste (1 bloco, diante de gente): {d['veste']}; fecha para sempre: {d['fecha']}. Nega: {d['nega']}. (ramos.py dada veste|nega)"]


def c_dada(E, eu, pos, op):
    _pronto(E, eu); x = dada(E, eu)
    if not x: _nada('a rua ainda não lhe deu nome nenhum')
    K, passo, fz = x; d = T.DADAS[K]; D = copy.deepcopy(_marca(E, eu)['dada'])
    if pos and pos[0] == 'segura': return _segura(E, eu, K, fz)
    if not pos or pos[0] not in ('veste', 'nega'): return '\n'.join(dada_mesa(E))
    if fz == 'veste': _nada('você já vestiu esse nome: não se tira')
    if passo < 2: _nada('por ora é só a boca de um: não há o que responder')
    lid = _lug(E, eu)
    gentes = [q for q in E['gente'] if q != eu and _vivo(E, q) and _anda_livre(E, q) and estado.onde(E, q) == lid]
    if len(gentes) < 2: _nada('isso se diz diante de gente: duas pessoas ou mais')
    if pos[0] == 'veste':
        if 'sim' not in pos: return f"Vestir \"{d['nome']}\" é para sempre: {d['veste']}; fecha: {d['fecha']}; nenhum outro nome da rua vem depois. Para fazer: ramos.py dada veste sim."
        _gasta(E, eu, 1, f"aceita em público o nome de {d['nome']}")
        D = copy.deepcopy(_marca(E, eu)['dada']); D[K]['fez'] = 'veste'
        estado.aplica(E, 'servico', [_pm(eu, 'dada', D)], quem=[eu], texto=f"{_nm(E, eu)} veste o nome de {d['nome']}")
        return f"Feito. Agora você é {d['nome']}. {d['veste']}."
    h = hoje(E); g = D[K]
    if K == 'ultimo' and conta(E, eu, 'd_limpa') <= g.get('limpa', 0): _nada(f"negar esse nome é um feito, não uma frase: {d['nega']}")
    if K == 'armeiro' and (h - g.get('desde', g['dia']) < 91 or _armadas(E, eu) > g.get('armadas', 0)): _nada(f"negar esse nome é um feito: {d['nega']}")
    blocos = dict(na_frente=2, toque=1).get(K, 0)
    if blocos: _gasta(E, eu, blocos, 'diz na frente de todos o que não fará')
    D = copy.deepcopy(_marca(E, eu)['dada']); D.pop(K); D['_nega'] = (D.get('_nega') or []) + [K]
    import gente
    ef = [_pm(eu, 'dada', D)]
    for q in sorted(gentes)[:2]: ef += gente.lembra(E, q, eu, 'não quis ser o que precisávamos', -1)
    estado.aplica(E, 'servico', ef, quem=[eu], texto=f"{_nm(E, eu)} nega o nome de {d['nome']}")
    return f"Feito: ninguém mais o chama de \"{d['nome']}\", e duas pessoas daqui lembram que você não quis."


def _segura(E, eu, K, fz):
    """(o Ferro da Terra vestido) o não dele segura a frente que ronda o lugar"""
    if K != 'armeiro' or fz != 'veste': _nada('isso é de quem vestiu o Ferro da Terra')
    onde = _marca(E, eu)['dada'][K]['onde']; h = hoje(E)
    if h - (_oc(E, f'ramos/segura_em/{eu}') or -999) < 91: _nada('o seu não já foi dito nesta estação')
    fid = next((k for k, f in sorted((E['mundo'].get('frentes') or {}).items()) if not f.get('fim') and f.get('onde') == onde), None)
    if not fid: _nada('não há frente rondando o lugar')
    estado.aplica(E, 'servico', [_poe(f'ramos/segura/{fid}', h + 14), _poe(f'ramos/segura_em/{eu}', h)], quem=[eu], texto=f'{_nm(E, eu)} diz que não arma ninguém para isso')
    return f"Feito: sem o seu ferro, {E['mundo']['frentes'][fid]['nome']} não anda por 14 dias."


@G.em('frente.anda', 60)
def _frente_segura(E, fid, f):
    return -1 if G.vale(E) and (_oc(E, f'ramos/segura/{fid}') or 0) > hoje(E) else 0


@G.em('luta.fixo', 60)
def _dada_coragem(S, f, qual, w=None, alvo=None):
    return 2 if qual == 'coragem' and f.get('lado') in (S.get('dada_frente') or ()) else 0


@G.em('ficha.gente', 60)
def _dada_ficha(E, p, F):
    if E is None or not G.vale(E) or not p.get('jogador'): return
    x = ((p.get('marca') or {}).get('dada') or {})
    for K, v in x.items():
        if K in T.DADAS and isinstance(v, dict) and (v.get('fez') == 'veste'):
            est = None
            if K == 'toque': est = E['relogio']['dia'] // 91 + 1
            if K != 'toque' or v.get('usou') != est: F['ramo_dada'] = dict(k=K, est=est)


@G.em('luta.abre', 60)
def _dada_abre(S):
    S['dada_frente'] = [f['lado'] for f in S['L'] if (f.get('ramo_dada') or {}).get('k') == 'na_frente']


@G.em('luta.caiu', 60)
def _dada_caiu(S, e):
    """quem é dos seus cai e vive: ao lado do que Voltou sempre; com a Mão que Livra, uma vez por estação, onde estiver"""
    if e.get('bicho') or e.get('especie') or e.get('estado') not in ('caido', 'morto') or e.get('ramo_salvo_dada'): return
    for f in S['L']:
        x = f.get('ramo_dada') or {}
        if f is e or f.get('lado') != e.get('lado') or f.get('estado') != 'pe': continue
        if x.get('k') == 'ultimo' and abs(f.get('x', 0) - e.get('x', 0)) <= 1 or x.get('k') == 'toque' and not f.get('ramo_dada_usou'):
            if x['k'] == 'toque': f['ramo_dada_usou'] = True
            e['ramo_salvo_dada'] = True; e['estado'] = 'caido'; e['morte'] = [3, 0]
            S.setdefault('log', [])
            import luta
            luta.diz(S, f"    {e['nome']} fica caído e vivo: {f['nome']} não deixa")
            return


@G.em('luta.volta', 60)
def _dada_volta(E, S, f, pid, ja):
    if not f.get('ramo_dada_usou') or (f.get('ramo_dada') or {}).get('k') != 'toque' or not G.vale(E): return []
    D = copy.deepcopy(_marca(E, pid).get('dada') or {})
    for e in ja or ():
        if e and e[:4] == ['pessoa', pid, 'marca.dada', 'poe']: D = copy.deepcopy(e[4])
    if 'toque' in D: D['toque']['usou'] = hoje(E) // 91 + 1; return [_pm(pid, 'dada', D)]
    return []


# =====================================================================================================
# A VIRADA, A MESA, O MESTRE, A ENTRADA
# =====================================================================================================
def _saiu_da_cela(E, pid):
    preso = bool(estado.preso_ou_sumido(E, pid)); m = _conta_marca(E, pid)
    if preso and not m.get('_preso'): _ap(E, 'variedade', soma_ef(E, pid, {'_preso': 1}), 'preso', [pid])
    elif not preso and m.get('_preso'):
        m['_preso'] = 0; m['saiu_da_cela'] = (m.get('saiu_da_cela') or 0) + 1; _ap(E, 'variedade', [_pm(pid, 'ramo_conta', m)], 'saiu da cela', [pid])


def vira(E):
    """a virada do dia, na ordem de 2.9. Devolve [] (o que o jogador precisa ver vai para o recado e para a caixa)"""
    eu = _eu(E)
    if not eu or not _vivo(E, eu): return []
    h = hoje(E)
    if _oc(E, 'ramos/vira2') == h: return []
    if not _ap(E, 'variedade', [_poe('ramos/vira2', h)], 'o dia dos lados', [eu]): return []
    passos = (lambda: (_letra_dever(E, eu), _letra_inimigo(E, eu), _letra_trai(E, eu)),
              lambda: _saiu_da_cela(E, eu),
              lambda: recado(E, _fez_notado(E, eu)),
              lambda: _viu_velho(E, eu),
              lambda: _troca_vence(E, eu),
              lambda: _agua_serve(E, eu),
              lambda: _agua_cobicada(E, eu),
              lambda: _lei(E, eu),
              lambda: _relogio(E, eu),
              lambda: _inimigo_anda(E, eu),
              lambda: _atual(E, eu).get('par2') and _inimigo_anda(E, eu, 'inimigo2', 'par2'),
              lambda: _perder(E, eu),
              lambda: _oferta_trai(E, eu),
              lambda: _trai_mundo(E, eu),
              lambda: _mundo(E, eu),
              lambda: _compra_falta(E, eu),
              lambda: _discussao(E, eu),
              lambda: _dadas(E, eu),
              lambda: _fila(E, eu))
    for f in passos:
        try: f()
        except SystemExit as x: _ap.n += 1; _ap.ultimo = str(x.code)
    return []


def mesa(E):
    """o recado com mais de um dia que a MESA ainda não mostrou (os de ontem e de hoje, ramos.mesa já os lê; o corte em 250 bytes é dela)"""
    return [x[1] for x in _recados(E) if hoje(E) - x[0] > 1]


def mestre(E):
    eu = _eu(E); L = []
    if not eu: return L
    m = _atual(E, eu)
    if m.get('lado'):
        i = m.get('inimigo')
        L.append(f"lado {m['lado']}; faltas {m.get('faltas', 0)}; dever {(m.get('dev') or {}).get('lado')}; inimigo {_nm(E, i['pid']) + ' passo ' + str(i['passo']) if i else None}")
    t = _oc(E, 'ramos/trai')
    if t: L.append(f"trai: {_nm(E, t['quem'])} contra {_nm(E, t['vitima'])}, sinal {t['passo']}, vistos {len(t.get('vistos') or [])}")
    return L


def entrada(E):
    """os lados dos nomes de tabelas_segredo.RAMOS['GENTE'] (em marca.ramo DELES)"""
    import tabelas_segredo
    GT = (getattr(tabelas_segredo, 'RAMOS', None) or {}).get('GENTE') or {}; out = []
    for q, (k, extra) in sorted(GT.items()):
        if _vivo(E, q) and k in TR.FEITOS and not _marca(E, q).get('ramo'):
            out.append(('entrada', [_poe_ramo(q, _novo_ramo(E, q, k))], f'(segredo do Mestre) {_nm(E, q)} já tem o seu lado', _g(E, q)['lugar']))
    return out


# =====================================================================================================
# OS COMANDOS (dever, cumpre, trai, dada, sinal, viu, mestre)
# =====================================================================================================
def _nada(msg): sys.exit(msg.rstrip('.') + '. Nada mudou.')


def _pronto(E, eu):
    if not _vivo(E, eu) or estado.preso_ou_sumido(E, eu): _nada('você não pode agora')
    if estado.viagem(E, eu) or estado.descida(E, eu): _nada('na estrada ou lá embaixo não dá: termine antes')
    if any(not x.get('fim') for x in (E.get('turno') or {}).get('lutas') or []): _nada('há uma luta aberta')


def _gasta(E, pid, n, texto):
    if n <= 0: return ''
    import ato
    feitos, pq = ato.passa(E, pid, n, 'servico', texto=texto)
    if feitos < n: sys.exit(f"o ato parou em {feitos} de {n} blocos{': ' + pq if pq else ''}.")
    return f' ({estado.tantos(n, "bloco")})'


def c_dever(E, eu, pos, op):
    m = _atual(E, eu)
    if not m.get('lado'): return 'Você não tem lado. Sem lado não há dever.'
    if m.get('fundo') == 'solto' and not m.get('perde'): return 'Você está solto: não há dever, e nada do que fizer conta falta.'
    L = []
    for k in _lados_de(m):
        x = TR.LADOS[k]; t = T.DEVERES[k]['t']
        if t == 'nunca': L.append(f"{x['nome']}: nunca {x['o']}. Quem faz sabendo conta falta.")
        else:
            como = _com(E, eu, k)
            L.append(f"{x['nome']}: {x['o']} ({como})")
    d = m.get('dev')
    if m.get('perde'): L.append(f"A classe apagada: cumpra duas vezes até o Dia {m['perde']['volta']}, com {VOLTA_ENTRE} dias entre as duas (faltam {m['perde']['faz']})." if m['perde'].get('faz') else f"A classe apagada: o lado não volta; no Dia {m['perde']['volta']} ela acende um degrau abaixo.")
    elif d: L.append(f"Aberto: {TR.LADOS[d['lado']]['nome']}, vence no Dia {d['vence']}" + (f" em {E['lugares'][d['onde']]['nome']}" if d.get('onde') in E['lugares'] else '') + '.')
    else: L.append('Nenhum dever aberto agora.')
    if m.get('faltas'): L.append(f"Faltas: {m['faltas']} de 3.")
    if m.get('dorme') == 'falta':
        L.append(f"O ato dorme: acorda ao cumprir o dever aberto (o comando dele passa); sem dever nenhum, {_espera(m)} dias sem nova falta acordam e apagam uma.")
    return '\n'.join(L)


def c_cumpre(E, eu, pos, op):
    _pronto(E, eu); m = _atual(E, eu)
    if not m.get('lado'): _nada('você não tem lado, logo não há dever')
    d = m.get('dev'); perde = m.get('perde')
    if not d and not perde: _nada('não há dever aberto agora (veja ramos.py dever)')
    if perde and not perde.get('faz'): _nada('o lado já voltou uma vez: agora não volta')
    k = perde['k'] if perde else d['lado']
    if (k not in T.CUMPRE or k in T.CUMPRE_COM and 'ramos.py cumpre' not in T.CUMPRE_COM[k]) and not perde: _nada(f"este dever se cumpre fazendo: {T.CUMPRE_COM.get(k, 'o ato que ele pede')}")
    onde, blocos = T.CUMPRE.get(k, ('aqui', 2)); p = _g(E, eu); lid = _lug(E, eu)
    alvo = (d or {}).get('onde'); quem = (d or {}).get('quem')
    if onde == 'alvo' and not perde and alvo and alvo in E['lugares'] and lid != alvo: _nada(f"quem pede está em {E['lugares'][alvo]['nome']}: vá até lá (viagem.py)")
    if onde == 'ermo' and not perde:
        seu = m.get('alvo') if (E['lugares'].get(m.get('alvo')) or {}).get('tipo') == 'ermo' else None
        if seu and lid != seu: _nada(f"isso se faz em {E['lugares'][seu]['nome']}")
        if not seu and (E['lugares'].get(lid) or {}).get('tipo') != 'ermo': _nada('isso se faz num ermo')
    gasto = _gasta(E, eu, blocos, f"{p['nome']} cumpre o dever do lado")
    ef = []
    dest = quem if quem and _vivo(E, quem) and quem != eu else next((q for q in _perto_gente(E, eu, 0)), None)
    if dest:
        import gente
        ef += gente.lembra(E, dest, eu, 'cumpriu comigo o que devia', 1)
    if perde:
        m = _atual(E, eu)
        e2, L = _volta_perdida(E, eu, m)
        ef += e2
        _ap(E, 'classe', ef, f"{p['nome']} paga a falta ao lado", [eu])
    else:
        e2, L = cumpre(E, eu, k, ef); ef += e2
        _ap(E, 'servico', ef, f"{p['nome']} cumpre o dever do lado", [eu])
    return '\n'.join([f"Feito{gasto}."] + L)


def c_sinal(E, eu, pos, op):
    _pronto(E, eu); m = _atual(E, eu); i = m.get('inimigo')
    if not i or i.get('passo', 0) < 1: _nada('ninguém anda medindo o que você faz, que se saiba')
    _gasta(E, eu, 1, 'pergunta quem anda medindo o que ele faz')
    return f"Perguntando, você chega a um nome: {_nm(E, i['pid'])}."


def c_trai(E, eu, pos, op):
    _pronto(E, eu); m = _atual(E, eu)
    if pos and pos[0] == 'impede': return _impede(E, eu, pos[1:])
    of = _oc(E, 'ramos/oferta')
    if not of: _nada('ninguém lhe ofereceu nada')
    q, v, preco = of['quem'], of['vitima'], of['preco']
    ato, alcunha = T.TRAI[of['par']]
    if not pos or pos[0] != 'sim':
        o = _outro_do_par(m)
        return (f"{_nm(E, q)} oferece {preco} de prata para você {ato}, contra {_nm(E, v)}. Você ganha o que o lado {TR.LADOS[o]['nome']} abre ({TR.LADOS[o]['abre']}), e leva os DOIS deveres e os DOIS inimigos. "
                f"Além da paga: {T.ALEM_DIZ[T.TRAI_ALEM[of['par']]]}. Quem é de um dos dois lados não anda mais com você. Perde para sempre o remate. Vão chamá-lo de \"{alcunha}\". Não tem volta. Para fazer: ramos.py trai sim.")
    o = _outro_do_par(m)
    if not o or m.get('traiu') or m.get('par2'): _nada('essa oferta não vale para você')
    if not _vivo(E, v) or not _vivo(E, q): _nada('a pessoa da oferta já não está')
    if _g(E, q).get('moedas', 0) < preco: _nada(f'{_nm(E, q)} não tem os {preco} de prata agora')
    m['par2'] = o; m['traiu'] = dict(de=m['lado'], dia=hoje(E), quem=v); m['fundo'] = 'traiu'; m.setdefault('prox', {})[o] = max(hoje(E) + 14, m.get('prox', {}).get(m['lado'], 0) + 14)
    ef = [['pessoa', q, 'moedas', 'soma', -preco], ['pessoa', eu, 'moedas', 'soma', preco], _poe_ramo(eu, m), _poe('ramos/oferta', None)]
    try:
        import lacos_var
        ef += lacos_var.farpa_ef(E, v, 'largou', 4, ja=ef)
    except (ImportError, AttributeError, KeyError): pass
    import noticias
    ef += noticias.nova(E, _g(E, v)['lugar'], f"{_nm(E, eu)} traiu {_nm(E, v)}: agora o chamam de \"{alcunha}\"", 3, ('laço', 'traição'), ja=ef)
    e2, paga = _alem(E, eu, of, ef); ef += e2
    e2, foram = _nao_lida(E, eu, of['par'], {q, v}); ef += e2
    estado.aplica(E, 'servico', ef, quem=[eu, q, v], texto=f"{_nm(E, eu)} trai {_nm(E, v)} por {preco} de prata")
    return f"Feito. {_nm(E, q)} paga {preco} de prata. Agora você é também {TR.LADOS[o]['nome']}, e o chamam de \"{alcunha}\". {_nm(E, v)} não esquece." + paga + foram


def _alem(E, eu, of, ja):
    """o que o traidor leva além do preço (§9). Toda prata sai de uma bolsa e entra noutra, no mesmo evento"""
    import gente
    tipo = T.TRAI_ALEM[of['par']]; q, v = of['quem'], of['vitima']; lid = _g(E, eu)['lugar']
    if tipo == 'prata':
        c = next((k for k in _perto_gente(E, eu, 3, ('mercador', 'nobre', 'senhor')) if k not in (q, v) and _g(E, k).get('moedas', 0) >= 20), None)
        if c:
            n = min(of['preco'], _g(E, c)['moedas'])
            return [['pessoa', c, 'moedas', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]], f" {_nm(E, c)} paga mais {n} pela mesma coisa."
    if tipo == 'peca':
        L = sorted(((x.get('cat') or 0, i) for i, x in E['itens']['itens'].items() if x.get('dono') == v and x.get('tipo') in ('arma', 'armadura', 'escudo')), reverse=True)
        if L:
            i = L[0][1]
            return [['item', i, 'uso', 'poe', None], ['item', i, 'dono', 'poe', eu]], f" A melhor peça de {_nm(E, v)} passa à sua mão: {E['itens']['itens'][i]['nome']}."
    if tipo == 'favor':
        c = next(iter(k for k in _perto_gente(E, eu, 3, ('senhor', 'nobre')) if k != v), None)
        if c: return gente.lembra(E, c, eu, 'fez por mim o que ninguém faria', 3), f" {_nm(E, c)} passa a lhe dever um favor."
    if tipo == 'fregues':
        L = [k for k in _perto_gente(E, eu, 0) if k not in (q, v)][:3]; ef = []
        for k in L: ef += gente.lembra(E, k, eu, 'ficou do nosso lado', 1)
        if L: return ef, f" {len(L)} pessoas daqui passam a pensar melhor de você."
    if tipo == 'taxa':
        cid = _marca(E, eu).get('cidadania') or {}
        if cid: return [_pm(eu, 'cidadania', {r: dict(x, deve=x.get('deve', hoje(E)) + 364) for r, x in cid.items()})], ' O que você devia como cidadão é adiado um ano.'
    return [], ''


def _nao_lida(E, eu, par, fora):
    """quem é de qualquer dos dois lados do par não anda com o traidor, e pensa pior dele"""
    import gente
    lados = set(TR.PARES[par][1:]); ef = []; foram = []
    com = gente.companheiros(E, eu)
    for k in sorted(set(_perto_gente(E, eu, 3, adulto=False)) | set(com)):
        if k in fora or (do_mundo(E, _g(E, k)) or {}).get('lado') not in lados: continue
        if k in com:
            foram.append(_nm(E, k)); ef += [['pessoa', eu, f'lacos.{k}', 'poe', None], ['pessoa', k, f'lacos.{eu}', 'poe', None]] + gente.lembra(E, k, eu, 'traiu o que era nosso', -3)
        elif len(ef) < 40: ef += gente.lembra(E, k, eu, 'traiu o que era nosso', -2)
    return ef, (f" {', '.join(foram)} não anda mais com você." if foram else '')


def _impede(E, eu, pos):
    """mostrar ao traidor a vítima: empatia contra 26 (a mesma conta para a chance dita e a rolada)"""
    t = _oc(E, 'ramos/trai')
    if not t or not t.get('vistos') or len(t['vistos']) < 2: _nada('não há sinais bastantes do que alguém pretende')
    q, v = t['quem'], t['vitima']
    if _dist(E, _g(E, eu)['lugar'], _g(E, q)['lugar']) or _lug(E, eu) != _lug(E, q): _nada(f'{_nm(E, q)} não está aqui')
    import atributos
    bonus = (atributos.le(E, _g(E, eu), 'Empatia') - 50) // 5
    chance = max(0, min(100, (20 + bonus - 26 + 1) * 5))
    if not pos or pos[0] != 'sim': return f"Mostrar a {_nm(E, q)} quem vai sofrer com o que pretende: 1 bloco, {chance}% de ele desistir (d20 {bonus:+d} contra 26). Para tentar: ramos.py trai impede sim."
    if _oc(E, f'ramos/impediu/{q}') == hoje(E): _nada('ele já não quer ouvir hoje')
    _gasta(E, eu, 1, 'mostra a quem vai trair quem vai sofrer')
    d = estado.sorte(E, f'ramos|impede|{q}').randint(1, 20)
    if d + bonus >= 26 or d == 20 and chance > 0:
        import gente
        estado.aplica(E, 'servico', [_poe('ramos/trai', None)] + gente.lembra(E, q, eu, 'me parou a tempo', 3), quem=[eu, q], texto=f'{_nm(E, q)} desiste')
        return f"d20={d} {bonus:+d}: {_nm(E, q)} olha, e desiste. Fica lhe devendo."
    estado.aplica(E, 'servico', [_poe(f'ramos/impediu/{q}', hoje(E))], quem=[eu, q], texto='não ouviu')
    return f"d20={d} {bonus:+d}: {_nm(E, q)} escuta, e não muda."


def c_viu(E, eu, pos, op):
    """SÓ O MESTRE: o que só a cena sabe. viu CONTADOR [N] [quem=PID] · viu motivo LADO PID FRASE · viu venceu"""
    q = next((x[5:] for x in pos if x.startswith('quem=')), None) or op.get('quem') or eu; pos = [x for x in pos if not x.startswith('quem=')]
    uso = 'viu CONTADOR [N] [quem=PID] · viu motivo LADO PID FRASE · viu venceu'
    if not pos: _nada(uso)
    c = pos[0]
    if c == 'motivo':
        if len(pos) < 3 or pos[1] not in TR.LADOS or not _vivo(E, pos[2]): _nada(uso)
        frase = ' '.join(pos[3:]) or f'{_nm(E, pos[2])} pede'
        _ap(E, 'mestre', [_poe(f'ramos/motivo/{q}/{pos[1]}', [hoje(E), pos[2], frase])], '(segredo do Mestre) há motivo', [q])
        return 'SÓ O MESTRE: o motivo está posto; o dever abre na virada, se o relógio deixar.'
    if c == 'venceu':
        m = _atual(E, q)
        if not m.get('inimigo'): _nada('não há inimigo do lado')
        m['inimigo'] = None; _ap(E, 'mestre', [_poe_ramo(q, m)], '(segredo do Mestre) o inimigo do lado foi vencido', [q])
        return 'SÓ O MESTRE: o inimigo saiu; outro pode se levantar depois.'
    conts = {x for _, alts in T.FEZ.values() for x, _ in alts if not x.startswith('v:')} | set(T.VIU_CUMPRE)
    if c not in conts: _nada('contador desconhecido: ' + ', '.join(sorted(conts)))
    if not _com_ele(E, q): _nada('só se conta o que faz o personagem ou quem anda com ele')
    n = int(pos[-1]) if len(pos) > 1 and pos[-1].isdigit() else 1
    ef = soma_ef(E, q, {c: (_lug(E, q), n) if c in T.SEGUIDAS else n}); _ap(E, 'mestre', ef, f'(segredo do Mestre) visto: {c}', [q])
    L = _fez_notado(E, q); recado(E, L)
    if c in T.VIU_CUMPRE:
        e2, L2 = cumpre(E, q, T.VIU_CUMPRE[c]); _ap(E, 'mestre', e2, '(segredo do Mestre) o dever do lado foi cumprido', [q]); L += L2
    return f'SÓ O MESTRE: {c} +{n}.' + ''.join('\n' + x for x in L)


def c_mestre(E, eu, pos, op): return 'SÓ O MESTRE\n' + '\n'.join(mestre(E) or ['nada a dizer'])


COMANDOS = dict(dever=c_dever, cumpre=c_cumpre, trai=c_trai, sinal=c_sinal, viu=c_viu, mestre=c_mestre, dada=c_dada, licao=c_licao, lei=c_lei)
