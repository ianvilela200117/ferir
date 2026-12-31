"""ativas_mundo.py — A ETAPA DA VARIEDADE, ÁREA 8, parte 2: forjar, coletar, viajar, falar, as deixas e o mundo que as usa.   (variedade)

Este módulo não se pendura em ponto nenhum: `ativas.py` chama `p_<ponto>`, `GESTOS`, `vira`, `mesa_` e `voce_` daqui. Texto e números: tabelas_ativas_mundo.py.
O gesto é `GESTOS[k] = (conta, faz)`: conta(E, pid, g, ws, op, a) é PURA (dict da conta, ou dict(nao=porquê)); faz(E, pid, g, c, r, feia, a) mexe em `a` e devolve (efeitos, linhas).
"""
import copy, importlib, sys
import ganchos as G
import tabelas as T
import tabelas_ativas_mundo as TM

def _A(): return importlib.import_module('ativas')
def _mod(n):
    try: return importlib.import_module(n)
    except ModuleNotFoundError as x:
        if x.name != n: raise
        return None
def _E(): import estado; return estado
def _L(): import luta; return luta
def _agora(E): return _E().agora(E)
def _dia(E): return E['relogio']['dia']
def _lin(k):
    for d in (TM.FORJAR, TM.COLETAR, TM.VIAJAR, TM.FALAR):
        if k in d: return d[k]
def _n(k, g, campo=None):
    """o número do grau g (0 a 5) da linha k"""
    x = _lin(k)['g']
    if campo: x = x[campo]
    return x[max(0, min(int(g), len(x) - 1))]
def _minha(E, pid): return copy.deepcopy(((E['gente'][pid].get('marca') or {}).get('ativas')) or {})
def _marca(p): return ((p or {}).get('marca') or {}).get('ativas') or {}
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _nao(t): return dict(nao=t)
def _ele(E, q):
    import boca; return 'ela' if boca._dela(E['gente'][q]) else 'ele'
def _nome(E, pid): return E['gente'][pid]['nome']
def _lugar(E, lid): return E['lugares'][lid].get('nome', lid)
def _em(E, lid): return _E().em(E, lid)
def _povoado(E, lid): import regiao; return regiao.povoado(E, lid)
def _lid(E, pid): return _E().onde(E, pid)
def _vivo_aqui(E, pid, q): return q in E['gente'] and q != pid and E['gente'][q].get('estado') == 'vivo' and _E().onde(E, q) == _E().onde(E, pid)


def _mais(E, pid, cam, k, g, soma):
    import talento
    m = talento.mao_no(E['gente'][pid], cam); P = [('a mão', m)] if m else []
    if soma and _n(k, g): P.append((_lin(k)['nome'], _n(k, g)))
    return sum(v for _, v in P), P


def _base(E, pid, k, g, contra=None, soma_g=False, blocos=1, esforco='leve', uso='servico', texto='', atr=Ellipsis, gasta=(), linhas=(), quem=()):
    h = _lin(k); atr = h.get('atr') if atr is Ellipsis else atr
    mais, P = _mais(E, pid, h.get('cam', 'coleta'), k, g, soma_g) if atr else (0, [])
    if contra is None: contra = h.get('contra') if isinstance(h.get('contra'), int) else 27
    return dict(alvo=None, onde=_lid(E, pid), atr=atr, contra=contra if atr else 0, mais=mais, parcelas=P, blocos=blocos, esforco=esforco, uso=uso, gasta=list(gasta), linhas=list(linhas), quem=list(quem),
                texto=f"{_nome(E, pid)} {texto}".strip(), como=h['nome'].lower(), dureza=None)


def _passou(r): return r is None or bool(r['passou'])


# ---------- a página, a carga, a ferida ----------
def _carga(p, b): return (p.get('carga') or {}).get(b, 0) or 0
def _gasta_carga(pid, b, n): return ['pessoa', pid, f'carga.{b}', 'soma', -n]
def _na_carga(k):
    """o nome do veio (ou da peça) como se carrega: a matéria de nome vai como nome:categoria"""
    import tabelas_materiais as TMat
    return f"{k}:{TMat.MATERIAL[k]['cat']}" if k in TMat.MATERIAL else k
def _ferida(pid): return ['ferida', pid, 'abre', 'braços', False]
def _lembra(E, q, de, o_que, peso): import gente; return gente.lembra(E, q, de, o_que, peso)
def _nota(E, t): (E.get('turno') or {}).setdefault('notas', []).append(t)


# ============================================================ O ERMO ============================================================
def _saida(E, pid):
    import caca; s = caca.saida(E['gente'][pid]); return s if s and s.get('fase') == 'procura' else None


def _no_ermo(E, pid):
    s = _saida(E, pid)
    return (s['ermo'], '') if s else (None, 'é lá que se faz: no ermo, durante uma saída (`caca.py sair ERMO devagar`: para na chegada e a cada bloco)')


def _bichos(E, lid):
    import caca; return {e: q for e, q in caca.bichos_de(E, lid).items() if not (_E().especie(e) or {}).get('chefe')}


def _bicho(E, pid, esp, viu, L, margem=0):
    """põe o bicho à frente da saída (depois do bloco já pago); nunca mais cabeças do que o ermo tem"""
    import caca
    s = _saida(E, pid)
    if not s: return False
    q = _bichos(E, s['ermo'])
    if not q: L.append('O mato se calou: não há quem venha.'); return False
    if esp not in q: esp = max(sorted(q), key=lambda e: (_E().especie(e) or {}).get('cat', 0))
    n = min(q[esp], _E().sorte(E, f'ativas|bicho|{pid}|{esp}').randint(1, 3))
    R = caca._encontro(E, pid, dict(especie=esp, n=n, viu=viu, margem=margem, escuro=E['relogio']['bloco'] in _M().ESCUROS), L)
    L[:] = R['texto'].split('\n')
    return True


def _M(): import tabelas_mundo as M; return M


def _veios(E, lid):
    """{nome: quantas} dos veios de matéria de nome, e da matéria sem nome do ermo"""
    import caca
    mm = _mod('materiais_mundo')
    V = {k: n for k, n in (mm.veios_de(E, lid) if mm else {}).items() if n > 0}
    V.update({b: int(n) for b, n in caca.coleta_de(E, lid).items() if n >= 1})
    return V


def _nome_veio(E, p, k):
    mm = _mod('materiais_mundo')
    if ':' in k: return _E().nome_bem(k, p)
    import caderno
    return mm._tela(E, k, p).split(' (')[0] if caderno.sabe(p, f'mat/{k}') else mm._sinal(k)


def _viu_veio(E, pid, lid, k):
    mm = _mod('materiais_mundo')
    return mm._pagina_lugar(E, pid, lid, k) if mm and ':' not in k else []


def _veio_chave(k):
    """a chave como o chão a guarda: a matéria de nome sem a categoria (`carvalho-do-raio:2` é `carvalho-do-raio`); a sem nome (`metal:0`) inteira"""
    import tabelas_materiais as TMa
    n = str(k).partition(':')[0]
    return n if n in TMa.MATERIAL else str(k)


def _tapado(E, lid, k, pid):
    x = _oc(E).get('ativas/chao') or {}; d = x.get(f'{lid}@tapado@{_veio_chave(k)}')
    return bool(d and d.get('ate', 0) >= _dia(E) and d.get('de') != pid)


def _fechada(E, lid, k):
    d = (_oc(E).get('ativas/chao') or {}).get(f'{lid}@fechada@{_veio_chave(k)}')
    return bool(d and d.get('ate', 0) >= _dia(E))


def _chao_lugar(E, lid, t):
    return {k.split('@', 2)[2]: d for k, d in (_oc(E).get('ativas/chao') or {}).items() if k.startswith(f'{lid}@{t}@') and d.get('ate', 0) >= _dia(E)}


def _veio_dito(E, pid, lid, ws):
    """o veio que ele disse (o nome, o sinal, ou a chave da matéria sem nome), entre os que há e ele conhece"""
    import magia, caderno
    raso = lambda t: magia._sem_acento(str(t).lower()).replace('-', ' ').strip()
    quero = raso(' '.join(ws)); p = E['gente'][pid]
    for k in _veios(E, lid):
        if ':' not in k and not caderno.sabe(p, f'lugar/{lid}@{k}'): continue
        if quero and quero in (raso(k), raso(_nome_veio(E, p, k))): return k
    return None


# ============================================================ COLETAR ============================================================
def _c_bate(E, pid, g, ws, op, a):
    lid, pq = _no_ermo(E, pid)
    if not lid: return _nao(pq)
    hab = E['lugares'][lid].get('habitat')
    if hab not in ('serra', 'gruta', 'caverna', 'ruína', 'ruina', 'mina'): return _nao('a pedra só responde na serra, na gruta ou na ruína')
    p = E['gente'][pid]
    if not (p.get('arma') or any(x.get('dono') == pid and x.get('uso') and x.get('tipo') == 'arma' for x in E['itens']['itens'].values())): return _nao('é preciso ferro na mão para bater')
    c = _base(E, pid, 'bate_escuta', g, contra=27, texto='bate na pedra e escuta')
    A = _A()
    if d := A.tem_deixa(E, a, 'rumo', alvo=lid): c['mais'] += 6; c['parcelas'].append(('o rumo que a água deu', 6)); c['rumo'] = d
    c['linhas'] = [f"Até {_n('bate_escuta', g)} veio(s) que há ali e ainda não se viram; não havendo, \"oco\". A pancada anda. Falhando feio, o que mora ali vem."]
    return c


def _nao_hoje(E, pid, lid, k):
    """por que o veio escutado não se arranca hoje (a planta, a janela da matéria, o chão fechado), ou None"""
    if x := G.primeiro('coleta.recusa', E, pid, lid, k): return str(x).rstrip('.')
    if ':' in k: return None
    mm = _mod('materiais_mundo')
    if mm._e_planta(k) or mm._eh_bicho(k): return 'planta e matéria viva não se arrancam de uma vez'
    if x := __import__('terras').nao_tira(E, lid, k): return str(x).rstrip('.')
    return mm.aberta(E, lid, k, pid)[1] or None


def _f_bate(E, pid, g, c, r, feia, a):
    A = _A(); lid = c['onde']; p = E['gente'][pid]; L = []; ef = []
    if c.get('rumo'): A.gasta_deixa(a, c['rumo'])
    else: a['bateu'] = _agora(E)
    if feia:
        L.append('A pedra devolve a pancada alto demais: o que mora ali ouviu.'); _bicho(E, pid, None, 'bicho', L); return ef, L
    if not _passou(r): return ef, L + ['Só se ouve o próprio golpe.']
    import caderno
    novos = [k for k, n in _veios(E, lid).items() if ':' not in k and not caderno.sabe(p, f'lugar/{lid}@{k}') and not _tapado(E, lid, k, pid)][:_n('bate_escuta', g)]
    for k in novos:
        ef += _viu_veio(E, pid, lid, k); L.append(f"A pedra responde: {_nome_veio(E, p, k)}, {_veios(E, lid)[k]:g} unidade(s).")
    ja = sorted((k for k in _veios(E, lid) if not _tapado(E, lid, k, pid)), key=lambda k: ':' in k)      # o veio de nome antes do mato: é o que se tapa
    if not novos: L.append('A pedra responde: oco. Não há mais nada escondido ali.')
    conhece = novos + [k for k in ja if k not in novos and (':' in k or caderno.sabe(p, f'lugar/{lid}@{k}'))]
    velha = (A.tem_deixa(E, a, 'escuta', onde=lid) or {}).get('alvo'); tapa = 'tapa_boca' in (p.get('habilidades') or {})
    def vez(k):
        """o veio que se arranca hoje; depois o que só se tapa (batendo outra vez, o seguinte), antes do mato espalhado, que não tem boca"""
        if G.primeiro('coleta.recusa', E, pid, lid, k): return 5      # a boca que veio abaixo nem se tapa
        nao = bool(_nao_hoje(E, pid, lid, k))
        return (3 if nao else 2 if tapa else 1) if ':' in k else 0 if not nao else 4 if k == velha else 1 if tapa else 2
    alvo = min(conhece, key=vez, default=None)
    if alvo and (nao := _nao_hoje(E, pid, lid, alvo)): L.append(f"{_nome_veio(E, p, alvo)} não se arranca hoje: {nao}.")
    if alvo: A.poe_deixa(E, a, 'escuta', lid, alvo, _agora(E) + TM.DEIXAS['escuta'][1])
    return ef, L


def _c_arranca(E, pid, g, ws, op, a):
    lid, pq = _no_ermo(E, pid)
    if not lid: return _nao(pq)
    A = _A(); p = E['gente'][pid]
    d = A.tem_deixa(E, a, 'escuta', onde=lid)
    if not d: return _nao('falta ter escutado aquela pedra: `ativas.py usa bate_escuta`')
    k = d['alvo']; V = _veios(E, lid)
    if V.get(k, 0) < 2: return _nao('o veio não tem duas unidades para arrancar de uma vez')
    if x := G.primeiro('coleta.recusa', E, pid, lid, k): return _nao(x)
    esc = 0
    try: esc = max(0, min(2, int(op.get('escora', 0))))
    except ValueError: return _nao('escora= é um número de 0 a 2')
    if esc and _carga(p, 'madeira:0') < esc: return _nao(f'escorar gasta 1 de madeira por escora, e a carga tem {_carga(p, "madeira:0")}')
    extra = max(0, _n('arranca_uma', g) - esc)
    mm = _mod('materiais_mundo')
    if ':' not in k:
        if mm._e_planta(k) or mm._eh_bicho(k): return _nao('planta e matéria viva não se arrancam assim: morrem')
        if x := mm.pode_tirar(E, pid, lid, k): return _nao(x.rstrip('.'))
        N = mm.numero(E, pid, [], lid, k, escoras=esc); blocos = mm.blocos_de(E, N['quem'], k) + esc; atr, contra, mais = N['atributo'], N['contra'] + extra, N['mais']
    else:
        import caca
        if x := caca.coleta_pede(p, k): return _nao(str(x).rstrip('.'))
        atr = caca.K.COLETA[k.split(':')[0]]['atributo']; contra = caca.coleta_contra(E, lid, k, p) + extra; mais = caca.mao(p, 'coleta'); blocos = 1 + esc
    c = _base(E, pid, 'arranca_uma', g, contra=contra, blocos=blocos, esforco='pesado', uso='coleta', atr=atr, texto='arranca do veio de uma vez', gasta=[_gasta_carga(pid, 'madeira:0', esc)] if esc else [])
    c['mais'] = mais; c['parcelas'] = [('a mão', mais)] if mais else []; c.update(veio=k, deixa=d, esc=esc)
    c['linhas'] = [f"{_nome_veio(E, p, k)}: DUAS num teste só, com +{extra} no número. Falhando, as duas se perdem." + (' Falha feia fecha a boca.' if esc < 2 else ' Com duas escoras a boca não fecha.')]
    return c


def _tira_do_veio(E, lid, k, n):
    return ['lugar', lid, f'coleta.{k}' if ':' in k else f'veios.{k}', 'soma', -n]


def _f_arranca(E, pid, g, c, r, feia, a):
    A = _A(); lid = c['onde']; k = c['veio']; p = E['gente'][pid]; A.gasta_deixa(a, c['deixa'])
    ef = [_tira_do_veio(E, lid, k, 2)]; L = []
    if _passou(r):
        ef.append(['pessoa', pid, f'carga.{_na_carga(k)}', 'soma', 2]); L.append(f"Saem duas de {_nome_veio(E, p, k)}.")
        if ':' not in k:
            mm = _mod('materiais_mundo'); ef += mm._cru_ef(E, pid, k, 2)
            if te := _mod('terras'): ef += te.tirou_ef(E, k)
    else:
        L.append('O veio vem abaixo errado: as duas se perdem na pedra.')
        if feia and c['esc'] < 2:
            ef += A.chao_ef(E, {f'{lid}@fechada@{k}': dict(t='fechada', de=pid, dia=_dia(E), ate=_dia(E) + 20)}) + [_ferida(pid)]
            L.append('A boca fecha por 20 dias, para todos, e os braços saem feridos.')
    return ef, L


def _pedra_ou_madeira(p): return next((b for b in ('madeira:0', 'pedra de lastro') if _carga(p, b) >= 2), None)


def _c_tapa(E, pid, g, ws, op, a):
    lid, pq = _no_ermo(E, pid)
    if not lid: return _nao(pq)
    d = _A().tem_deixa(E, a, 'escuta', onde=lid)
    if not d: return _nao('falta ter escutado aquela pedra: `ativas.py usa bate_escuta`')
    if ':' in d['alvo']: return _nao('aquilo é mato e pedra solta, espalhado: não há boca que tapar')
    if x := p_coleta_recusa(E, pid, lid, d['alvo']): return _nao(x)
    b = _pedra_ou_madeira(E['gente'][pid])
    if not b: return _nao('tapar gasta 2 de madeira:0 (ou 2 de pedra de lastro), e a carga não tem')
    c = _base(E, pid, 'tapa_boca', g, contra=27, texto='tapa uma boca de veio', gasta=[_gasta_carga(pid, b, 2)])
    c.update(veio=d['alvo'], deixa=d)
    c['linhas'] = [f"Por {_n('tapa_boca', g)} dias o veio não se colhe por outra mão, e responde oco a quem bate. Tampa diz que ali vale: a cada 7 dias alguém pode achá-la (1 em 10; 1 em 5, com bom coletor por perto), abrir e tirar primeiro."]
    return c


def _f_tapa(E, pid, g, c, r, feia, a):
    A = _A(); lid = c['onde']; k = c['veio']; A.gasta_deixa(a, c['deixa'])
    if not _passou(r):
        if not feia: return [], ['A tampa fica torta: qualquer um vê.']
        import noticias
        return noticias.nova(E, lid, f"{_nome(E, pid)} andou tapando um veio {_em(E, lid)}"), ['Alguém viu, e a notícia corre com o lugar certo.']
    ate = _dia(E) + _n('tapa_boca', g)
    return A.chao_ef(E, {f'{lid}@tapado@{k}': dict(t='tapado', de=pid, dia=_dia(E), ate=ate)}), [f'Tapado, até o Dia {ate}.']


def _agua_perto(E, lid):
    if E['lugares'][lid].get('habitat') in TM.AGUA_HABITAT: return True
    return any((E['lugares'].get(v) or {}).get('habitat') in TM.AGUA_HABITAT for v in E['lugares'][lid].get('vizinhos') or [])


def _ate_passos(E, lid, n):
    vis = {lid}; borda = [lid]
    for _ in range(n):
        borda = [v for x in borda for v in (E['lugares'][x].get('vizinhos') or []) if v in E['lugares'] and v not in vis]; vis.update(borda)
    return sorted(vis - {lid})


def _ermos_perto(E, lid, n): return [x for x in _ate_passos(E, lid, n) if E['lugares'][x].get('tipo') == 'ermo']


def _estacao(E): return f"{_E().estacao(E)}|{(_dia(E) - 1) // _M().ANO}"


def _turva(E, pid, lid):
    """há outra gente mexendo, hoje, no ermo de onde vem esta água? (quem está lá, ou o coletor que vai todo dia)"""
    agua = {v for v in [lid] + list(E['lugares'][lid].get('vizinhos') or []) if (E['lugares'].get(v) or {}).get('tipo') == 'ermo' and E['lugares'][v].get('habitat') in TM.AGUA_HABITAT}
    return any(p.get('estado') == 'vivo' and k != pid and (_E().onde(E, k) in agua or ((((p.get('marca') or {}).get('contrato') or {}).get('oficina') or {}).get('ermo') in agua)) for k, p in E['gente'].items())


def _c_agua(E, pid, g, ws, op, a):
    lid = _lid(E, pid)
    if not _agua_perto(E, lid): return _nao('não há água corrente que fale: brejo, serra, gruta, ou povoado vizinho de um deles')
    if _E().estacao(E) in ('inverno',): return _nao('com o gelo a água não fala')
    if (a.get('usou_em') or {}).get(f'le_agua@{lid}') == _estacao(E): return _nao('esta água já respondeu nesta estação')
    if not _ermos_perto(E, lid, _n('le_agua', g)): return _nao('não há ermo tão perto que esta água possa apontar')
    suja = _turva(E, pid, lid); c = _base(E, pid, 'le_agua', g, contra=29 + 6 * suja, texto='lê a água')
    c['linhas'] = [('Há gente a turvá-la lá em cima: +6 no número. ' if suja else '') + f"A água aponta UM ermo, a até {_n('le_agua', g)} passo(s), onde há veio bom, e nunca diz o que há nele. Pode mentir, e quem prova não sabe. Esta água só responde uma vez por estação."]
    return c


def _f_agua(E, pid, g, c, r, feia, a):
    lid = c['onde']; A = _A(); rs = _E().sorte_fixa(E, f'ativas|agua|{lid}|{_estacao(E)}')
    cand = _ermos_perto(E, lid, _n('le_agua', g))
    ricos = [x for x in cand if any(':' not in k or int(k.split(':')[1]) >= 1 for k in _veios(E, x))]
    if _passou(r): alvo = rs.choice(ricos) if ricos else None
    else: alvo = rs.choice([x for x in cand if x not in ricos] + ([None] if ricos else []) or cand)      # a mentira tem a cara da verdade: um ermo, ou o silêncio
    a.setdefault('usou_em', {})[f'le_agua@{lid}'] = _estacao(E)
    if not alvo: return [], ['A água passa e não diz nada.']
    A.poe_deixa(E, a, 'rumo', lid, alvo, _agora(E) + TM.DEIXAS['rumo'][1])
    return [], [f'A água parece dizer: {_lugar(E, alvo)}.']


def _quem_cava(E, pid, lid):
    import talento
    q = [k for k, p in E['gente'].items() if _vivo_aqui(E, pid, k) and max(talento.mao_no(p, 'coleta'), talento.mao_no(p, 'caça')) >= 2]
    return sorted(q)


def _c_segue(E, pid, g, ws, op, a):
    q = ws[0] if ws else None
    if not q or not _vivo_aqui(E, pid, q): return _nao('diga atrás de quem: `ativas.py usa segue_cava PESSOA` (alguém que está aqui)')
    contra = 27 + T.bonus(E['gente'][q]['atributos']['Percepção']) // 2
    c = _base(E, pid, 'segue_cava', g, contra=contra, soma_g=True, blocos=4, texto=f"passa o dia atrás de {_nome(E, q)}", quem=[q])
    c['alvo'] = q; c['linhas'] = [f'Custa o dia. Mostra de onde {_nome(E, q)} tira, e quanto resta; quem percebe pode levar você ao lugar errado, e a tela não diz. Se {_nome(E, q)} não cava, foi-se o dia. Falhando feio, {_nome(E, q)} sabe, e não gosta.']
    return c


def _f_segue(E, pid, g, c, r, feia, a):
    A = _A(); q = c['alvo']; lid = c['onde']; p = E['gente'][pid]
    cava = q in _quem_cava(E, pid, lid) or bool(_E().especie(E['gente'][q].get('especie') or ''))
    ermos = [(sum(_veios(E, v).values()), v) for v in _ate_passos(E, lid, 1) if _veios(E, v)]
    if not cava or not ermos: return [], [f'{_nome(E, q)} passa o dia sem cavar nada.']
    ermos.sort(key=lambda x: (-x[0], x[1]))
    v = ermos[0][1]; V = _veios(E, v); k = max(sorted(V), key=lambda x: V[x]); resta = V[k]; ok = _passou(r)
    if not ok:      # levou ao lugar errado: a fala tem a mesma cara da verdade, e só quem for lá descobre
        outros = [(w, x) for _, w in ermos for x in sorted(_veios(E, w)) if (w, x) != (v, k)]
        if outros: v, k = min(outros, key=lambda y: (_veios(E, y[0])[y[1]], y))
        resta = max(resta, _veios(E, v)[k] + 2)
    ef = _viu_veio(E, pid, v, k)
    A.poe_deixa(E, a, 'escuta', v, k, _agora(E) + TM.DEIXAS['escuta'][1])
    if feia: ef += _lembra(E, q, pid, 'me seguiu', -1)
    _nota(E, f'segue_cava: diga UMA coisa que {_nome(E, q)} faz {_em(E, v)} e não conta.' if ok else f'segue_cava: {_nome(E, q)} percebeu e o levou ao lugar errado; a tela não diz.' + (' Está à espera lá.' if feia else ''))
    return ef, [f"{_nome(E, q)} tira de {_nome_veio(E, p, k)} {_em(E, v)}: restam {resta:g}."]


def _c_ceva(E, pid, g, ws, op, a):
    lid, pq = _no_ermo(E, pid)
    if not lid: return _nao(pq)
    p = E['gente'][pid]; bich = _bichos(E, lid); esp = ' '.join(ws)
    if esp not in bich: return _nao('diga a espécie que vive ali: `ativas.py usa ceva ESPÉCIE`' + (f' (aqui vive: {", ".join(sorted(bich))})' if bich else ''))
    ja = _chao_lugar(E, lid, 'ceva').get(esp)
    if ja: return _nao("já há ceva dessa espécie posta ali" + (f", sua, até o Dia {ja['ate']}" if ja.get('de') == pid else ''))
    if _carga(p, 'comida') >= 3: gasta = _gasta_carga(pid, 'comida', 3)
    elif _carga(p, 'sal') >= 1: gasta = _gasta_carga(pid, 'sal', 1)
    else: return _nao('a ceva gasta 3 de comida, ou 1 de sal')
    c = _base(E, pid, 'ceva', g, contra=27, texto='põe uma ceva no mato', gasta=[gasta]); c['alvo'] = esp
    c['linhas'] = [f"Do 2º dia ao {_n('ceva', g)}º, quem voltar encontra sem rastrear e vê primeiro. Comida no mato é de quem acha. Falhando feio, vem outra coisa, já à espera."]
    return c


def _f_ceva(E, pid, g, c, r, feia, a):
    A = _A(); lid = c['onde']; esp = c['alvo']; L = []
    if feia:
        L.append('Veio outra coisa antes, e ela já esperava.'); _bicho(E, pid, None, 'bicho', L); return [], L
    if not _passou(r): return [], ['A ceva fica onde o vento a leva: nada vai vir.']
    ate = _dia(E) + _n('ceva', g)
    return A.chao_ef(E, {f'{lid}@ceva@{esp}': dict(t='ceva', de=pid, dia=_dia(E), ate=ate)}), [f'A ceva fica posta: de depois de amanhã até o Dia {ate}.']


def _cevas_prontas(E, lid): return sorted(e for e, d in _chao_lugar(E, lid, 'ceva').items() if _dia(E) >= d.get('dia', 0) + 2 and e in _bichos(E, lid))


def _tosas(E, lid, esp): return [d for d in (_oc(E).get('ativas/tosa') or {}).get(f'{lid}@{esp}', []) if _dia(E) - d < 28]


def _cat_bicho(esp): return (_E().especie(esp) or {}).get('cat', 0)


def _bem_cresce(esp):
    b = TM.CRESCE.get(esp)
    if b and ':' not in b:
        import materiais; b = materiais.chave(b)          # a matéria de nome se carrega como nome:categoria
    return b


def _c_tira(E, pid, g, ws, op, a):
    lid, pq = _no_ermo(E, pid)
    if not lid: return _nao(pq)
    cev = _chao_lugar(E, lid, 'ceva'); bich = _bichos(E, lid)
    esp = ' '.join(ws) if ws else next((e for e in sorted(cev) if e in bich), None)
    if esp not in cev or esp not in bich: return _nao('falta uma ceva dessa espécie posta ali: `ativas.py usa ceva ESPÉCIE`')
    bem = _bem_cresce(esp)
    if not bem: return _nao('esse bicho não tem parte que cresça de novo')
    if not _E().bem_do_mundo(E, bem): return _nao('a parte desse bicho ainda não se sabe guardar')
    if len(_tosas(E, lid, esp)) >= bich[esp]: return _nao('todas as cabeças dali já deram nestes 28 dias')
    if _dia(E) - (a.get('usou_em') or {}).get(f'tira@{lid}@{esp}', -999) < 30: return _nao('essa espécie não aceita a sua mão ali por agora')
    cabecas = 4 * max(0, min(bich[esp], 3) - 1)
    c = _base(E, pid, 'tira_vivo', g, contra=27 + 4 * _cat_bicho(esp) + cabecas, soma_g=True, texto='chega perto do bicho de mãos vazias'); c['alvo'] = esp
    c['linhas'] = ["Uma unidade de uma parte que cresce de novo, sem luta. Falhando, o bicho vem para cima; feio, ainda fere os braços." + (f' São um bando: +{cabecas} no número.' if cabecas else '')]
    return c


def _f_tira(E, pid, g, c, r, feia, a):
    A = _A(); lid = c['onde']; esp = c['alvo']; bem = _bem_cresce(esp); L = []; ef = []
    if not _passou(r):
        a.setdefault('usou_em', {})[f'tira@{lid}@{esp}'] = _dia(E)
        if feia: ef.append(_ferida(pid)); L.append('O bicho o pega.')
        _bicho(E, pid, esp, 'bicho', L); return ef, L
    t = dict(_oc(E).get('ativas/tosa') or {}); t[f'{lid}@{esp}'] = _tosas(E, lid, esp) + [_dia(E)]
    ef += [['mundo', 'oculto', 'ativas/tosa', 'poe', t], ['pessoa', pid, f'carga.{bem}', 'soma', 1]]
    A.poe_deixa(E, a, 'vivo', lid, esp, _agora(E) + TM.DEIXAS['vivo'][1])
    return ef, [f'Volta com a mão cheia: 1 de {_E().nome_bem(bem, E["gente"][pid])}, e o bicho continua no mato.']


def _minhas_pecas(E, pid): return {i: x for i, x in E['itens']['itens'].items() if x.get('dono') == pid}


def _preso_em_obra(E, iid): return any(iid in (o.get('nucleo'), o.get('item'), o.get('reforca')) for o in E['itens'].get('obras', {}).values())


def _c_paga(E, pid, g, ws, op, a):
    lid, pq = _no_ermo(E, pid)
    if not lid: return _nao(pq)
    iid = ws[0] if ws else None; it = _minhas_pecas(E, pid).get(iid)
    if not it or it.get('feito_por') != pid or it.get('cat', 0) < 1 or it.get('uso') or _preso_em_obra(E, iid):
        return _nao('o mato só aceita peça forjada por quem a deixa, Incomum ou melhor, de posse própria e não esteja vestida: `ativas.py usa paga_mato ITEM`')
    refaz = _estragos(E, lid, it['cat']); bom = _paga_bem(E, lid, it['cat'])
    if not refaz and not bom: return _nao('não há ali nada a refazer, nem matéria com que o mato pague')
    if (a.get('usou_em') or {}).get(f'paga@{lid}') == _estacao(E): return _nao('uma paga por ermo por estação')
    c = _base(E, pid, 'paga_mato', g, contra=27, texto='deixa uma peça na raiz', atr=_lin('paga_mato')['atr']); c['alvo'] = iid
    c['linhas'] = [f"{it['nome']} fica ali e não volta. Em 7 a 15 dias o mato responde: " + (f"há o que refazer ali, e ele desfaz até {_n('paga_mato', g)} estrago(s)" if refaz else f"nada ali pede conserto, e ele deixa até {_n('paga_mato', g)} de matéria, tirada do próprio ermo, à espera da sua próxima ida") + ". Falhando, a peça volta; feio, volta com um quarto a menos de durabilidade máxima, para sempre."]
    return c


def _cat_de(k):
    import tabelas_materiais as TMat
    return int(k.split(':')[1]) if ':' in k else TMat.MATERIAL[k]['cat']


def _estragos(E, lid, cat=5):
    """[(campo, quanto falta)] do que uma peça desta categoria pode refazer neste ermo; a boca fechada conta como (chave do chão, None), e a planta arrancada até o fim como (campo, 'raiz')"""
    l = E['lugares'].get(lid) or {}; out = [(f'{lid}@fechada@{k}', None) for k in _chao_lugar(E, lid, 'fechada')]
    for campo in ('veios', 'coleta'):
        for k, t in (l.get(f'{campo}_teto') or {}).items():
            if _cat_de(k) > cat: continue
            if campo == 'veios' and t <= 0 and ':' not in k and _mod('materiais_mundo')._e_planta(k): out.append((f'{campo}.{k}', 'raiz')); continue
            d = int(t - (l.get(campo) or {}).get(k, 0))
            if d >= 1: out.append((f'{campo}.{k}', d))
    return out


def _paga_bem(E, lid, cat):
    """o que o ermo dá em paga: a matéria de maior categoria que não passa da peça, e que há ali; None se não há"""
    q = [k for k, n in _veios(E, lid).items() if n >= 1 and _cat_de(k) <= cat]
    return max(sorted(q), key=lambda k: (_cat_de(k), ':' not in k)) if q else None


def _volta_junta(E, reg, ja=()):
    base = next((x[4] for x in reversed(list(ja)) if x[:3] == ['mundo', 'oculto', 'ativas/volta']), _oc(E).get('ativas/volta') or [])
    return ['mundo', 'oculto', 'ativas/volta', 'poe', (list(base) + [reg])[-40:]]


def _f_paga(E, pid, g, c, r, feia, a):
    iid = c['alvo']; it = E['itens']['itens'][iid]; lid = c['onde']
    a.setdefault('usou_em', {})[f'paga@{lid}'] = _estacao(E)
    if not _passou(r):
        if feia:
            q = max(1, it['dur'][1] // 4)
            return [['item', iid, 'dur_max', 'soma', -q]], [f"{it['nome']} fica na raiz um instante e volta comida de ferrugem: -{q} de durabilidade máxima, para sempre."]
        return [], ['O mato não toma a peça: a peça volta.']
    dias = _E().sorte(E, f'ativas|paga|{pid}|{lid}').randint(7, 15)
    reg = dict(tipo='mato', quem=pid, lid=lid, dia=_dia(E) + dias, n=_n('paga_mato', g), cat=it.get('cat', 1), peca=it['nome'], vale=__import__('mercado').valor(it))
    return [['item', iid, 'some'], _volta_junta(E, reg)], ['A peça fica na raiz. Agora é esperar.']


# ============================================================ FORJAR ============================================================
def _obra(E, pid, ws):
    """a obra de forja aberta e no lugar dele: (obra, resto das palavras) ou (None, porquê)"""
    import oficio
    minhas = oficio.obras_de(E, pid)
    oid = ws[0] if ws and ws[0] in minhas else (next(iter(minhas)) if len(minhas) == 1 else None)
    if not oid: return None, 'não há obra aberta.' if not minhas else f'diga qual obra ({", ".join(minhas)})'
    o = minhas[oid]; resto = [w for w in ws if w != oid]
    if o.get('tipo') != 'forjar' or o.get('oficio') not in _O().VALOR_OFICIOS or o.get('oo'): return None, 'isto não se faz nessa obra'
    if o.get('dados'): return None, 'os dados dessa obra já caíram'
    if E['gente'][pid]['lugar'] != o['lugar'] or _E().fora(E, pid): return None, f"a obra está {_em(E, o['lugar'])}: é lá que se mexe nela"
    if o['blocos'] >= o['pede']: return None, 'o último martelo já caiu'
    return o, resto


def _O(): import tabelas_oficio as O; return O


def _conta_obra(E, pid, o, **kw):
    import oficio
    return oficio.valor(E, pid, o['cat'], o['oficio'], o['lugar'], o.get('quarto', 'acaso'), o.get('capricho'), o['peca'], o.get('un'))


def _z(o): return o.get('atv') or {}


MUDOS = ('ferro-cego', 'chumbo-mudo')


def _c_ouve(E, pid, g, ws, op, a):
    o, ws = _obra(E, pid, ws)
    if o is None: return _nao(ws)
    if _z(o).get('ouviu'): return _nao('o ferro dessa obra já falou')
    if o['blocos'] < o['pede'] - 1: return _nao('ainda é cedo: o ferro fala com os blocos feitos (falta só o último)')
    nomes = {'processo': 'processo', 'técnica': 'tecnica', 'tecnica': 'tecnica'}
    q = nomes.get(ws[0].lower()) if ws else None
    if not q: return _nao('diga o que ouvir: `ativas.py usa ouve_ferro processo|técnica`')
    if any(k.split(':')[0] in MUDOS for k in o.get('materia') or {}) or o['peca'].get('materia_de') in MUDOS: return _nao('este metal não fala: nada se gasta')      # (variedade)
    c = _base(E, pid, 'ouve_ferro', g, texto='encosta o ouvido no ferro', atr=None); c['alvo'] = o['id']; c['partes'] = [q] + ([{'processo': 'tecnica', 'tecnica': 'processo'}[q]] if _n('ouve_ferro', g) >= 2 else [])
    c['linhas'] = [f"Rola agora o dado de: {', '.join(c['partes'])}. O que se ouviu não se troca." + ('' if len(c['partes']) > 1 else ' A outra parte esfria: −2.')]
    return c


def _f_ouve(E, pid, g, c, r, feia, a):
    import oficio, teste
    o = oficio.obras_de(E, pid)[c['alvo']]
    v = _conta_obra(E, pid, o); ouviu = []; L = []
    for q in c['partes']:
        x = next((y for y in v['partes'] if y['parte'] == q), None)
        if x is None: continue
        d = teste.rola_parte(E, 'ouvir o ferro', x, quem=pid)
        if x.get('duas'): d = max(d, teste.rola_parte(E, 'ouvir o ferro, de novo', x, quem=pid), key=sum)
        ouviu.append([q, sum(d)]); L.append(f"Ouve-se {'o Processo' if q == 'processo' else 'a Técnica'}: o dado é {sum(d)}.")
    z = dict(_z(o), ouviu=ouviu)
    if len(ouviu) == 1: z['esfria'] = {'processo': 'tecnica', 'tecnica': 'processo'}[ouviu[0][0]]
    return [['obra', o['id'], 'atv', 'poe', z]], L


def _mat_soma(m): return sum(m.values())


def _corta_molde(o, ws):
    """(a peça nova, as unidades que sobram) do CORTA, ou o porquê"""
    import oficio
    pc = o['peca']; nova = ws[0].lower() if ws else None
    try:
        if pc['tipo'] == 'arma':
            if nova not in TM.CORTA.get(pc.get('familia'), ()): return f"de {pc.get('familia')} não sai {nova or 'nada'}" + (f" (sai: {', '.join(TM.CORTA.get(pc.get('familia'), ()))})" if TM.CORTA.get(pc.get('familia')) else '')
            np = oficio.molde('arma', o['cat'], familia=nova)
        elif pc['tipo'] == 'armadura':
            partes = [x for x in ' '.join(ws).replace(',', ' ').split()]
            if not partes or not set(partes) < set(pc.get('cobre') or []): return f"diga as partes que ficam, menos do que as de hoje ({', '.join(pc.get('cobre') or [])})"
            np = oficio.molde('armadura', o['cat'], material=pc['material'], cobre=partes)
        else: return 'só arma e armadura se cortam'
        m0 = _mat_soma(oficio.materia_de(pc)); m1 = _mat_soma(oficio.materia_de(np))
    except (SystemExit, KeyError) as x: return str(x)
    if m1 >= m0: return 'essa não pede menos matéria'
    for k in ('materia_de', 'trato', 'talhe'):
        if pc.get(k): np[k] = pc[k]
    return np, m0 - m1


def _c_muda(E, pid, g, ws, op, a):
    o, ws = _obra(E, pid, ws)
    if o is None: return _nao(ws)
    z = _z(o)
    if not z.get('ouviu'): return _nao('falta um dado ouvido: `ativas.py usa ouve_ferro`')
    if z.get('sobra') or z.get('cresce'): return _nao('essa obra já mudou de ideia uma vez')
    modo = ws[0].lower() if ws else None
    if modo not in ('corta', 'cresce'): return _nao('`ativas.py usa muda_forma corta PEÇA` ou `ativas.py usa muda_forma cresce`')
    c = _base(E, pid, 'muda_forma', g, blocos=2, esforco='pesado', texto='muda de ideia no meio da obra', atr=None); c['alvo'] = o['id']; c['modo'] = modo
    if modo == 'corta':
        if o.get('nucleo'): return _nao('obra com núcleo não se corta')
        if any(x and x[0] != '-' for x in o.get('apuros') or []): return _nao('a obra já respondeu a um apuro: não se corta mais')
        x = _corta_molde(o, ws[1:])
        if isinstance(x, str): return _nao(x)
        c['nova'], sob = x; c['sobra'] = min(_n('muda_forma', g, 'max'), sob * _n('muda_forma', g, 'sobra'))
        c['linhas'] = [f"Vira {c['nova']['nome']}: o ferro bom que sobra põe +{c['sobra']} na Matéria." + (' Há encomenda: o freguês pediu outra peça.' if o.get('fregues') else '')]
    else:
        if not any(n >= 15 for _, n in z['ouviu']): return _nao('só se cresce com um dado ouvido em 15 ou mais')
        import oficio
        alvo = min(3, _conta_obra(E, pid, o)['teto'] + 1)
        if o['cat'] >= 2 or alvo <= _conta_obra(E, pid, o)['teto']: return _nao('desta obra não se cresce')
        if oficio.mao(E['gente'][pid], 'forja') < _O().PORTA_DEGRAU: return _nao('a mão ainda não leva a peça acima do que a matéria dá')
        c['alvo_cat'] = alvo
        bem = next((k for k in o.get('materia') or {} if k.endswith(f":{o['cat']}")), None)
        if not bem: return _nao('a obra não leva matéria que se possa subir')
        alta = f"{bem.split(':')[0]}:{o['cat'] + 1}"
        if _carga(E['gente'][pid], alta) < 1: return _nao(f"crescer gasta 1 de {_E().nome_bem(alta, E['gente'][pid])}, e a carga não tem")
        c['alta'] = alta; c['gasta'] = [_gasta_carga(pid, alta, 1)]
        c['linhas'] = ['+3 blocos e o teto sobe um. Se a soma não chegar ao degrau novo, a peça nasce DUAS categorias abaixo dele.']
    return c


def _f_muda(E, pid, g, c, r, feia, a):
    import oficio
    o = oficio.obras_de(E, pid)[c['alvo']]; z = dict(_z(o))
    if c['modo'] == 'corta':
        z['sobra'] = c['sobra']
        return [['obra', o['id'], 'peca', 'poe', c['nova']], ['obra', o['id'], 'atv', 'poe', z]], [f"Agora é {c['nova']['nome']}."]
    z.update(cresce=1, alvo=c['alvo_cat'])
    return [['obra', o['id'], 'pede', 'soma', 3], ['obra', o['id'], 'atv', 'poe', z]], ['O ferro aceita mais. São três blocos a mais, e nada garante.']


def _crua_de(E, pid):
    for i, x in E['itens']['itens'].items():
        r = _oc(E).get(f'peca/{i}') or {}
        if x.get('feito_por') == pid and r.get('crua'): return i
    return next((o['id'] for o in E['itens'].get('obras', {}).values() if o.get('quem') == pid and _z(o).get('crua')), None)


def _peca_de_luta(o): return o['peca']['tipo'] in ('arma', 'armadura', 'escudo') and o['cat'] >= 1


def _c_cru(E, pid, g, ws, op, a):
    o, ws = _obra(E, pid, ws)
    if o is None: return _nao(ws)
    if not _peca_de_luta(o): return _nao('só arma, armadura ou escudo, Incomum ou melhor')
    z = _z(o)
    if z.get('crua') or z.get('contra'): return _nao('essa obra já espera outra coisa')
    if _crua_de(E, pid): return _nao('uma crua por vez')
    c = _base(E, pid, 'nasce_cru', g, blocos=0, texto='deixa uma obra crua', atr=None); c['alvo'] = o['id']
    d = _A().tem_deixa(E, a, 'vivo'); c['deixa'] = d
    c['linhas'] = [f"Nasce com um efeito a menos, por dar, e espera até {_n('nasce_cru', g)} dias pela têmpera. Crua, bate e protege 10% menos." + (' A matéria viva que ele tirou já a faz nascer bebida.' if d else '')]
    return c


def _f_cru(E, pid, g, c, r, feia, a):
    import oficio
    o = oficio.obras_de(E, pid)[c['alvo']]; z = dict(_z(o), crua=dict(g=g, dias=_n('nasce_cru', g)))
    if d := c.get('deixa'):
        _A().gasta_deixa(a, d)
        ess = (_E().especie(d['alvo']) or {}).get('essencia') or (_mod('nucleos').essencia_de(d['alvo']) if _mod('nucleos') else None) or 'vida'
        z['crua'].update(vivo=[d['onde'], d['alvo']], ess=ess, ate=d['ate'])
    return [['obra', o['id'], 'atv', 'poe', z]], ['Ela vai nascer sem cor.']


def _resps(a): return (a.get('paginas') or {}).get('resp') or []


def _efeito_ou_ess(t):
    """a chave que um texto diz: um efeito de peça de luta ou uma essência; None se nenhum"""
    import magia, tabelas_efeitos as TE, tabelas_essencias as TS
    raso = lambda x: magia._sem_acento(str(x).lower()).replace('-', ' ').replace('_', ' ').strip()
    q = raso(t)
    for e in TS.E:
        if q == raso(e): return e
    for k, v in TE.EFEITOS.items():
        nm = raso(v.get('nome', k)) if isinstance(v, dict) else raso(k)
        if q in (raso(k), nm, nm.split(' ', 1)[-1]): return k
    return None


def _cala_se(k):
    """a peça pode responder a isto? A essência, ou o efeito que age do golpe que entrou para a frente"""
    import tabelas_essencias as TS
    return k in TS.E or k in TM.CALA_GOLPE or k in TM.CALA_DEPOIS


def _nome_coisa(k):
    import tabelas_efeitos as TE
    v = TE.EFEITOS.get(k)
    return v.get('nome', k) if isinstance(v, dict) else k


def _c_quebra(E, pid, g, ws, op, a):
    import oficio
    p = E['gente'][pid]; iid = ws[0] if ws else None; it = _minhas_pecas(E, pid).get(iid)
    if not it or it.get('tipo') not in ('arma', 'armadura', 'escudo'): return _nao('diga a peça SUA que se quebra: `ativas.py usa quebra_ler ITEM mão|coisa NOME`')
    if it.get('uso'): return _nao('está no corpo: tire-a antes')
    if it.get('cat', 0) < 1 or it.get('feito_por') in (None, pid) or len(it.get('dur') or [1, 1]) and it['dur'][0] < it['dur'][1]: return _nao('precisa ser peça inteira, Incomum ou melhor, feita por outro')
    if it.get('nucleo_de'): return _nao('peça com núcleo se recusa a quebrar: arranque-o antes')
    if _preso_em_obra(E, iid) or it.get('laco') or it.get('unica') or it.get('mitica'): return _nao('essa não se quebra')
    if E['gente'][pid]['lugar'] and (_E().fora(E, pid) or oficio.banca_dele(E, pid, p['lugar'], 'forja') is None): return _nao('é na bancada que se quebra para ler')
    if _dia(E) - (a.get('usou_em') or {}).get('quebra_ler', -999) < 7: return _nao('uma vez a cada 7 dias')
    modo = ws[1].lower() if len(ws) > 1 else None
    if modo not in ('mão', 'mao', 'coisa'): return _nao('escolha ANTES: `mão` (como aquele ferreiro fecha uma peça) ou `coisa NOME` (um efeito ou essência dela)')
    k = None
    if modo == 'coisa':
        import essencias
        tem = [e.get('chave') for e in it.get('efeitos') or []] + [e for e, _, _ in essencias.da_peca(it)]
        k = _efeito_ou_ess(' '.join(ws[2:]))
        if k not in tem: return _nao('a peça não tem isso (o que ela mostra ao exame é o que se pode ler)')
        if not _cala_se(k): return _nao(f'{_nome_coisa(k)} não age pelo golpe que chega: não há o que calar nela')
    acima = max(0, it.get('cat', 0) - min(5, oficio.mao(p, 'forja') // 2))
    c = _base(E, pid, 'quebra_ler', g, contra=28 + 4 * acima, soma_g=True, blocos=2, esforco='pesado', texto=f"quebra {it['nome']} na bancada")
    c.update(alvo=iid, modo='coisa' if modo == 'coisa' else 'mao', coisa=k, feitor=it['feito_por'])
    c['linhas'] = [f"{it['nome']} SOME, passe ou não. Volta metade da matéria; falhando feio, nada volta e os braços se ferem. Quem a fez pode saber, e não gosta."]
    return c


def _f_quebra(E, pid, g, c, r, feia, a):
    import oficio
    iid = c['alvo']; it = E['itens']['itens'][iid]; p = E['gente'][pid]; L = []
    ef = [['item', iid, 'some']]; a.setdefault('usou_em', {})['quebra_ler'] = _dia(E)
    if feia: return ef + [_ferida(pid)], ['A peça estoura: os braços saem feridos, e nada volta.']
    try:
        mat = oficio.materia_de(it)
        for k, n in mat.items():
            if it.get('materia_de') or ':' in k:
                ef.append(['pessoa', pid, f'carga.{_na_carga(k)}', 'soma', (n + 1) // 2]); L.append(f"Volta {(n + 1) // 2} de {_E().nome_bem(k, p)}.")
    except (KeyError, SystemExit): pass
    f = c['feitor']; f_vivo = f in E['gente'] and E['gente'][f].get('estado') == 'vivo'
    sabe = f_vivo and _E().sorte(E, f'ativas|quebrou|{iid}').random() < 1 / 3
    if sabe: ef += _lembra(E, f, pid, 'quebrou uma peça minha para ler', -2); a.setdefault('dito', {}).setdefault(f, []).append('*quebrou')
    if not _passou(r): return ef, L + ['A peça se foi, e a página não veio.']
    pg = a.setdefault('paginas', {})
    if c['modo'] == 'mao':
        if f not in E['gente']: return ef, L + ['A mão é de quem ninguém mais sabe o nome: não há o que aprender.']
        pg.setdefault('mao', {})[f] = _dia(E) + (182 if sabe else 100000)
        import caderno
        ef += caderno.aprende(E, pid, f'hab/mao@{f}', f"como {_nome(E, f)} fecha uma peça")
        L.append(f"Agora se sabe como {_nome(E, f)} fecha uma peça.")
    else:
        pg['resp'] = sorted(set(_resps(a)) | {c['coisa']})
        import caderno
        ef += caderno.aprende(E, pid, f"hab/resp@{c['coisa']}", f"a resposta para {_nome_coisa(c['coisa'])}")
        L.append(f"Agora se sabe calar: {_nome_coisa(c['coisa'])}.")
    return ef, L


def _c_contra(E, pid, g, ws, op, a):
    o, ws = _obra(E, pid, ws)
    if o is None: return _nao(ws)
    if not _peca_de_luta(o): return _nao('só arma, armadura ou escudo, Incomum ou melhor')
    z = _z(o)
    if z.get('crua') or z.get('contra') or o.get('contra_nucleo'): return _nao('uma peça leva uma resposta, ou fica crua: uma coisa só')
    k = _efeito_ou_ess(' '.join(ws)) if ws else None
    if k and not _cala_se(k): return _nao(f'{_nome_coisa(k)} não age pelo golpe que chega: não há o que calar nela')
    if k not in _resps(a): return _nao('falta a página: quebre para ler (`ativas.py usa quebra_ler ITEM coisa NOME`)')
    c = _base(E, pid, 'forja_contra', g, texto='forja uma resposta na obra', atr=None); c.update(alvo=o['id'], coisa=k)
    c['linhas'] = [f"Por luta, as primeiras {_n('forja_contra', g)} vez(es) que {_nome_coisa(k)} agiria contra quem a leva, não age. Gasta a página e um efeito da peça."]
    return c


def _f_contra(E, pid, g, c, r, feia, a):
    import oficio
    o = oficio.obras_de(E, pid)[c['alvo']]; z = dict(_z(o), contra=dict(x=c['coisa'], n=_n('forja_contra', g)))
    a.setdefault('paginas', {})['resp'] = [x for x in _resps(a) if x != c['coisa']]
    return [['obra', o['id'], 'atv', 'poe', z]], ['A peça vai nascer sabendo dessa.']


def _acha_crua(E, iid): return (_oc(E).get(f'peca/{iid}') or {}).get('crua')


def _c_panela(E, pid, g, ws, op, a):
    import oficio
    modo = ws[0].lower() if ws else None; p = E['gente'][pid]; br = a.get('brasa')
    viva = isinstance(br, dict) and br.get('ate', 0) >= _dia(E)
    if modo == 'colhe':
        if viva: return _nao('uma brasa por vez')
        if _E().fora(E, pid) or oficio.banca_dele(E, pid, p['lugar'], 'forja') is None: return _nao('o fogo se colhe numa forja')
        if _carga(p, 'carvão') < 1: return _nao('a panela come 1 de carvão por dia, e não há nenhum na carga')
        c = _base(E, pid, 'leva_brasa', g, texto='colhe fogo numa panela', atr=None); c['modo'] = 'colhe'
        c['linhas'] = [f"Dura {_n('leva_brasa', g)} dias, comendo 1 de carvão por dia."]
        return c
    if not viva: return _nao('não há brasa na panela: `ativas.py usa leva_brasa colhe`')
    if modo == 'acende':
        o = oficio.obras_de(E, pid).get(ws[1] if len(ws) > 1 else None)
        if not o or o.get('tipo') != 'forjar': return _nao('`ativas.py usa leva_brasa acende OBRA`')
        if _E().fora(E, pid): return _nao('não se acende bancada no meio do mato')
        if p['lugar'] == o['lugar']: return _nao('ali já há o fogo dela')
        c = _base(E, pid, 'leva_brasa', g, texto='acende uma forja fora de casa', atr=None); c.update(modo='acende', alvo=o['id'])
        c['of'] = oficio.oficina(E, o['lugar']); c['linhas'] = ['A obra passa a andar aqui. A brasa se gasta.']
        return c
    if modo == 'tempera':
        iid = ws[1] if len(ws) > 1 else None
        if iid not in _minhas_pecas(E, pid) or not _acha_crua(E, iid): return _nao('`ativas.py usa leva_brasa tempera ITEM`, numa peça crua sua')
        c = _base(E, pid, 'leva_brasa', g, texto='tempera uma peça crua no fogo da panela', atr=None); c.update(modo='tempera', alvo=iid)
        c['linhas'] = ['Ela bebe fogo, e o efeito sai agora. A brasa se gasta.']
        return c
    return _nao('`ativas.py usa leva_brasa colhe` · `acende OBRA` · `tempera ITEM`')


def _f_panela(E, pid, g, c, r, feia, a):
    if c['modo'] == 'colhe':
        a['brasa'] = dict(fogo='comum', ate=_dia(E) + _n('leva_brasa', g), de=c['onde'], atv=True)
        return [], ['O fogo vai na panela.']
    a.pop('brasa', None)
    if c['modo'] == 'acende':
        import oficio
        o = oficio.obras_de(E, pid)[c['alvo']]; z = dict(_z(o))
        if c['of']: z['brasa'] = {'of': c['of']}
        return [['obra', o['id'], 'sem_banca', 'poe', True], ['obra', o['id'], 'lugar', 'poe', c['onde']], ['obra', o['id'], 'atv', 'poe', z]], ['Ali é forja, por esta obra.']
    ok = _bebe(E, c['alvo'], 'fogo', 3, 'o fogo da panela', pid)
    return [], ok


def _o_que_faltava(E, iid, dono, ef, tipo, texto, quem=()):
    """dá à crua UM efeito, o que faltava, no sorteio; os outros que a peça ainda tem por escolher seguem por escolher, e os cheios deles também. -> os efeitos em palavras"""
    import oficio
    it = E['itens']['itens'][iid]; n, ch = it.get('efeitos_livres') or 0, it.get('cheios_livres') or 0
    _E().aplica(E, tipo, ([['item', iid, 'cheios_livres', 'poe', 0]] if ch and dono else []) + [['item', iid, 'efeitos_livres', 'poe', 1 if dono else n + 1]] + ef, quem=list(quem), texto=texto)
    if not dono: return []
    feitos = oficio.sorteia(E, iid, dono)
    if n: _E().aplica(E, tipo, [['item', iid, 'efeitos_livres', 'soma', n]] + ([['item', iid, 'cheios_livres', 'poe', ch]] if ch else []), texto=f"o resto de {it['nome']} segue por escolher")
    return feitos


def _bebe(E, iid, ess, g, de, quem):
    """a crua bebe: devolve o efeito guardado e o sorteia com o puxão da essência; aplica os próprios eventos e devolve as linhas"""
    import materiais
    it = E['itens']['itens'].get(iid)
    if not it or not _acha_crua(E, iid): return []
    dono = it.get('dono') or quem
    feitos = _o_que_faltava(E, iid, dono, [materiais.pe(iid, 'bebeu', dict(ess=ess, g=g, de=de, vale=1)), materiais.pe(iid, 'crua', None)], 'habilidade', f"{it['nome']} bebe", [quem] if quem in E['gente'] else [])
    reg = dict((_oc(E).get(f'peca/{iid}') or {}).get('bebeu') or {}); reg.pop('vale', None)
    _E().aplica(E, 'habilidade', [materiais.pe(iid, 'bebeu', reg)], texto=f"{it['nome']} bebeu")
    return [f"{it['nome']} muda de cor e não volta: {' e '.join(feitos) or 'nada coube'}."]


# ---------- os pontos da obra ----------
def p_obra_valor(c, E, pid, o):
    z = _z(o)
    if not z: return c
    import oficio
    ou = [(q, n) for q, n in z.get('ouviu') or []]
    if ou:
        fx = dict(c.get('un_d') or ()); ja = dict(fx.get('fixo') or ())
        fx['fixo'] = tuple(sorted({**dict(ou), **ja}.items())); c['un_d'] = tuple(fx.items())
        if z.get('esfria'): oficio.na_parte(c, z['esfria'], 'o ferro esfriou', -2)
    if z.get('sobra'): oficio.na_parte(c, 'materia', 'só o ferro bom', z['sobra'])
    if z.get('cresce'): c['teto'] = max(c['teto'], z['alvo'])
    if z.get('brasa') and not c.get('oficina'): oficio.na_parte(c, 'processo', 'meia oficina de casa', z['brasa']['of'] // 2)
    return c


def p_obra_nasce(E, pid, o, it):
    z = _z(o)
    if z.get('cresce') and it.get('cat', 0) < z.get('alvo', 0):
        alvo = max(0, z['alvo'] - 2)
        if alvo < it['cat']:
            import itens
            forma = {k: it.get(k) for k in ('familia', 'material', 'cobre', 'talhe') if it.get(k)}
            novo = itens.item(it['tipo'], alvo, None, dono=it.get('dono'), feito_por=it.get('feito_por'), dia=it.get('dia'), **forma)
            for k in ('cat', 'nome', 'dur'): it[k] = novo[k]
            for k in ('dado', 'rd', 'bonus'):
                if k in novo: it[k] = novo[k]
            m = _O().efeitos_max(alvo)
            it['teto_efeitos'] = min(it.get('teto_efeitos', m), m)
            if (it.get('efeitos_livres') or 0) > m: it['efeitos_livres'] = m
            if (it.get('cheios_livres') or 0) > (it.get('efeitos_livres') or 0): it['cheios_livres'] = it.get('efeitos_livres') or 0
            for k in ('efeitos_livres', 'cheios_livres'):
                if not it.get(k): it.pop(k, None)
    if (z.get('crua') or z.get('contra')) and it.get('tipo') in ('arma', 'armadura', 'escudo') and it.get('cat', 0) >= 1:
        n = it.get('efeitos_livres') or 0
        if n < 1: o['atv_nada'] = True; return
        it['efeitos_livres'] = n - 1
        if it.get('cheios_livres', 0) > n - 1: it['cheios_livres'] = n - 1
        for k in ('efeitos_livres', 'cheios_livres'):
            if not it.get(k): it.pop(k, None)
    elif z.get('crua') or z.get('contra'): o['atv_nada'] = True


def p_obra_pesos(pesos, E, o, it):
    iid = next((i for i, x in E['itens']['itens'].items() if x is it), None)
    b = (_oc(E).get(f'peca/{iid}') or {}).get('bebeu') if iid else None
    if not b or not b.get('vale'): return pesos
    import tabelas_efeitos as TE, tabelas_essencias as TS
    op = TS.OPOSTA.get(b['ess']); mv = _mod('marcas_var')
    def ess(k): return mv.essencia_do_efeito(k) if mv else (TE.EFEITOS.get(k) or {}).get('ess')
    w = {k: (0 if ess(k) == op else v) for k, v in pesos.items()}; da = [k for k in w if ess(k) == b['ess']]
    resto = sum(v for k, v in w.items() if k not in da)
    if not da or not resto: return w
    parte = min(.70, .45 + .05 * b['g'])                 # a parte que a essência bebida leva do sorteio (o desenho: de 45 a 70 em 100), pouco ou muito que haja na peça
    for k in da: w[k] = parte * resto / (1 - parte) / len(da)
    return w


def _devolve_paga(E, pid, z):
    """a resposta ou a matéria viva que a peça não chegou a usar volta a quem a deu"""
    a = _minha(E, pid); L = []; cr = z.get('crua') or {}
    if z.get('contra'):
        x = z['contra']['x']; a.setdefault('paginas', {})['resp'] = sorted(set(_resps(a)) | {x}); L = [f'A página de {_nome_coisa(x)} não se gastou.']
    elif cr.get('vivo') and cr.get('ate', 0) >= _agora(E):
        _A().poe_deixa(E, a, 'vivo', cr['vivo'][0], cr['vivo'][1], cr['ate']); L = ['O que se tirou vivo não se gastou.']
    if L: _E().aplica(E, 'habilidade', _A().grava_ef(pid, a), quem=[pid], texto='o que a peça não usou volta')
    return L


def p_obra_fechou(E, pid, iid, o):
    z = _z(o)
    if not z: return []
    import materiais
    L = []
    if z.get('cresce') and o.get('sai') is not None and o['sai'] < z.get('alvo', 0):
        L.append(f"Cresceu e não fechou: nasce {E['itens']['itens'][iid]['nome'] if iid else 'nada'}.")
    if not (z.get('crua') or z.get('contra')): return L
    if not iid: return L + ['A obra se perdeu, e com ela o que se esperava dela.'] + _devolve_paga(E, pid, z)
    if o.get('atv_nada') or iid not in E['itens']['itens']: return L + ['Saiu sem efeito por dar: não há o que esperar. Nasce comum.'] + _devolve_paga(E, pid, z)
    if z.get('contra'):
        _E().aplica(E, 'habilidade', [materiais.pe(iid, 'contra', z['contra'])], quem=[pid], texto='a peça nasce com uma resposta')
        return L + [f"Ela sabe calar {_nome_coisa(z['contra']['x'])}."]
    cr = z['crua']; ate = _dia(E) + cr['dias']
    reg = dict(ate=ate, g=cr['g'], **({'vivo': cr['vivo']} if cr.get('vivo') else {}))
    _E().aplica(E, 'habilidade', [materiais.pe(iid, 'crua', reg)], quem=[pid], texto='a peça nasce crua')
    if cr.get('vivo'): return L + _bebe(E, iid, cr['ess'], _n('tempera_luta', cr['g']), f"o que ficou vivo {_em(E, cr['vivo'][0])}", pid)
    return L + [f"Nasce crua, sem cor, e espera a têmpera até o Dia {ate}."]


def p_obra_mostra(E, pid, o):
    z = _z(o); L = []
    if z.get('ouviu'):
        L.append('O ferro já falou: ' + ', '.join(f"{'o Processo' if q == 'processo' else 'a Técnica'} {n}" for q, n in z['ouviu']) + ' (esse dado não se troca; o 20 ouvido vale o número).')
        if not z.get('sobra') and not z.get('cresce'): L.append('Ainda dá para mudar de ideia: `ativas.py usa muda_forma corta PEÇA` ou `cresce`.' + (' Quem encomendou quer a peça que pediu.' if o.get('fregues') else ''))
    if z.get('crua'): L.append('Vai nascer crua.')
    if z.get('contra'): L.append(f"Vai nascer sabendo calar {_nome_coisa(z['contra']['x'])}.")
    return L


def p_peca_mostra(E, it, pid):
    iid = next((i for i, x in E['itens']['itens'].items() if x is it or x == it), None)
    r = _oc(E).get(f'peca/{iid}') or {}; L = []
    if r.get('crua'): L.append(f"Crua, até o Dia {r['crua']['ate']}: bate e protege 10% menos.")
    if r.get('contra'): L.append(f"Sabe calar: {_nome_coisa(r['contra']['x'])}.")
    if r.get('bebeu'): L.append(f"Bebeu de {r['bebeu'].get('de')}.")
    return L


# ============================================================ A LUTA ============================================================
def _atv(f): return f.setdefault('atv', {})
def _raso(t): import magia; return magia._sem_acento(str(t).lower()).strip()


def p_ficha_gente(E, p, F):
    a = _marca(p)
    br = a.get('brasa')
    if isinstance(br, dict) and br.get('ate', 0) >= _dia(E) and a.get('brasa', {}).get('atv') and 'leva_brasa' in (p.get('habilidades') or {}): F['atv_panela'] = True
    cr = []; co = []; eq = F.get('equip') or {}      # o registro do `estado.lutador`: as peças vestidas, cada uma com o seu id do Livro
    vestidas = [eq.get('arma'), eq.get('arma2'), eq.get('escudo')] + list(eq.get('armaduras') or ())
    for iid in dict.fromkeys(x['id'] for x in vestidas if isinstance(x, dict) and x.get('id')):
        r = _oc(E).get(f'peca/{iid}') or {}
        if r.get('crua'): cr.append(iid)
        if r.get('contra'): co.append([r['contra']['x'], r['contra']['n']])
    if cr:
        F['atv_crua'] = cr
        F['atv_bebe_g'] = (p.get('habilidades') or {}).get('tempera_luta', {}).get('grau')
    if co: F['atv_contra'] = co




def _crua_luta(S, f, x):
    """esta peça do lutador (a arma, a parte, o escudo) é a crua dele? Na luta a peça tem chave própria; o id do Livro está na cópia"""
    return bool(f.get('atv_crua')) and _A().do_livro(S, (x or {}).get('item')) in f['atv_crua']


def p_luta_abre(S):
    for f in S['L']:      # o escudo não passa pela proteção: a parte dele na Defesa é que perde o décimo
        if f.get('escudo') and _crua_luta(S, f, f['escudo']) and not (f.get('atv') or {}).get('escudo_cru'):
            _atv(f)['escudo_cru'] = 1; f['escudo']['bonus'] = round(f['escudo'].get('bonus', 0) * .9, 1)


def p_luta_dano(dano, S, a, e, w): return int(dano * .9) if _crua_luta(S, a, w) else dano


def p_luta_protecao(prot, S, a, e, w, pc): return max(1, prot * .9) if prot >= 1 and _crua_luta(S, e, pc) else prot


def _resta(e, x):
    n = next((n for k, n in e.get('atv_contra') or () if k == x), 0)
    return n - ((e.get('atv') or {}).get('calou') or {}).get(x, 0)


def _cala(S, e, x):
    u = _atv(e).setdefault('calou', {}); u[x] = u.get(x, 0) + 1
    _L().diz(S, f"  a peça de {e['nome']} já conhece isso: não age")


def p_luta_feitico(dano, S, a, e, k, elemento):
    if elemento and _resta(e, elemento) > 0: _cala(S, e, elemento); return 0
    return dano


def _armas_de(a): return [a.get('arma'), a.get('arma2'), a.get('punho')] + list(a.get('armas_corpo') or ())


def _tira(S, a, e, w, x):
    """o que o alvo sabe calar sai da arma até acabar tudo o que este golpe puxa (`_devolve`: o golpe seguinte, o turno seguinte ou o fim da rodada)"""
    ef = w.get('efeitos') or {}; es = [list(y) for y in w.get('ess') or []]
    if x in ef: t = dict(k=x, ef=ef[x]); w['efeitos'] = {k: v for k, v in ef.items() if k != x}
    elif any(y[0] == x for y in es): t = dict(k=x, ess=es); w['ess'] = [y for y in es if y[0] != x]
    else: return False
    t['mao'] = next((i for i, y in enumerate(_armas_de(a)) if y is w), None)
    _atv(a).setdefault('tirou', []).append(t); _cala(S, e, x); return True


def p_luta_dado(j, S, a, e, w, df, bon):
    """o golpe que vai entrar: o que ia agir do golpe para a frente. O que erra não gasta a vez"""
    _devolve(a)
    if not e.get('atv_contra') or not w or j['falha'] or not (j['crit'] or j['total'] >= df): return j
    for x, _ in e['atv_contra']:
        if _resta(e, x) <= 0 or x in TM.CALA_DEPOIS: continue
        if x == 'golpe_do_fim' and not j['crit'] or x == 'derruba' and ('derruba' in a['usou'] or e['chao']): continue
        if x == 'cacadora' and ((w.get('efeitos') or {}).get(x) or (0, None))[1] != _L().tipo_alvo(e): continue
        if _tira(S, a, e, w, x): break
    return j


def _devolve(a):
    for t in reversed((a.get('atv') or {}).pop('tirou', None) or ()):
        w = _armas_de(a)[t['mao']] if t['mao'] is not None else None      # sem mão: o golpe saiu de uma cópia, e a peça ficou como era
        if not w: continue
        if 'ef' in t: w['efeitos'] = dict(w.get('efeitos') or {}, **{t['k']: t['ef']})
        else: w['ess'] = t['ess']


def _puxaria(S, a, e, w, x):
    """o golpe extra que a peça puxaria agora (os mesmos casos do `luta._extras`)"""
    L = _L()
    if a['estado'] != 'pe' or S['fim'] or (S.get('gv') or {}).get('extra') or (S.get('gv') or {}).get('livre'): return False
    if x == 'segundo_golpe': return e['estado'] == 'pe' and a['fx_usos'].get(x, 0) < ((w.get('efeitos') or {}).get(x) or 0)
    if x == 'ceifadora': return e['estado'] in ('caido', 'morto') and bool(L.alvos(S, a, w, cerco=False))
    return not w.get('distancia') and any(o is not e and L.dist(a, o) <= 1 for o in L.inimigos(S, a))


def p_luta_golpeou(S, a, e, w, dano, parte):
    for x, _ in e.get('atv_contra') or ():
        if x in TM.CALA_DEPOIS and _resta(e, x) > 0 and _puxaria(S, a, e, w, x) and _tira(S, a, e, w, x): break


def p_luta_turno(S, f):
    for o in S['L']: _devolve(o)


def p_luta_feiticou(S, a, e, dano, k, elemento):
    if e.get('atv_crua') and elemento: _atv(e)['caiu_f'] = [S['r'], elemento]




def _fonte(S, f, e):
    """o que há de forte para a crua beber: (essência, de quê, de chefe) ou None"""
    L = _L()
    cf = (f.get('atv') or {}).get('caiu_f')
    if e is not None and e is not f:
        if any(x[2] == 'fogo' for x in e.get('filetes') or []) or _A()._quente(S, e): return ('fogo', 'o fogo em ' + e['nome'], False)
        import reacoes
        if reacoes.esta(S, e, 'gelado'): return ('gelo', 'o gelo em ' + e['nome'], False)
        if e.get('sangra') or e.get('filetes'): return ('sangue', 'o sangue de ' + e['nome'], False)
        if e.get('veneno'): return ('veneno', 'a peçonha em ' + e['nome'], False)
        ess = e.get('essencia')
        if not ess and e.get('especie') and _mod('nucleos'): ess = _mod('nucleos').essencia_de(e['especie'])
        chefe = bool(L._chefe(e))
        if ess: return (ess, e['nome'], chefe)
        if chefe: return ('sangue', e['nome'], True)
    if cf and cf[0] >= S['r'] - 1: return (cf[1], 'o feitiço que caiu nele', False)
    return None


def p_luta_ordem(S, f, txt):
    t = _raso(txt)
    if t.startswith('chamar '): t = t[7:]
    for x in (' quebra',):
        if t.endswith(x): t = t[:-len(x)]
    pal, _, resto = t.partition(' ')
    if pal not in ('tempera', 'panela'): return None
    nome = None
    if resto.startswith('em '):
        alvo = resto[3:].strip()
        nome = next((o['nome'] for o in S['L'] if _raso(o['nome']) == alvo), None) or next((o['nome'] for o in S['L'] if _raso(o['nome']).startswith(alvo)), None)
    if nome is None and pal == 'panela': sys.exit('a panela se joga em alguém: `chamar panela em NOME`')
    if pal == 'panela' and not f.get('atv_panela'): sys.exit(f"{f['nome']} não traz fogo na panela")
    if pal == 'tempera':
        if not f.get('atv_crua'): sys.exit(f"{f['nome']} não traz peça crua")
        if f.get('atv_bebe_g') is None: sys.exit(f"{f['nome']} não sabe temperar na luta")
        if (f.get('atv') or {}).get('bebeu'): sys.exit('uma têmpera por luta')
    k = 'panela' if pal == 'panela' else 'têmpera'
    S['ordens'][f['nome']] = dict(acao='var', ac=['atvm', k, nome, None], diz=f"chamar {k}" + (f' em {nome}' if nome else ''))
    return f"{f['nome']}: chamar {k}" + (f' em {nome}' if nome else '')


def p_luta_acao(S, f, ac):
    if not ac or ac[0] != 'atvm' or ac[1] not in ('panela', 'têmpera'): return False
    L = _L(); e = L.por_nome(S, ac[2]) if ac[2] else None
    A5 = _mod('armas_var')
    def volta(t):
        if A5: return A5._volta_acao(S, f, t)
        L.diz(S, f'  {t}'); return True
    if ac[1] == 'panela':
        if not f.get('atv_panela') or (f.get('atv') or {}).get('panela'): return volta('a panela está fria')
        if e is None or e['estado'] != 'pe' or L.dist(f, e) > 2: return volta('o fogo não chega lá: é a até 2 casas')
        _atv(f)['panela'] = 1; L.diz(S, f"  {f['nome']} atira o fogo da panela em {e['nome']}")
        ev = _mod('efeitos_var')
        if ev: ev._queima(S, f, e, 'da panela')
        else: L._filete(S, e, max(1, e['pvmax'] // 20), 2, 'fogo', soma=False)
        if ev and e['estado'] == 'pe' and ev._agua(S, e): L.diz(S, f"    a água em {e['nome']} come a brasa: não pega")
        if e['estado'] == 'pe' and any(x[2] == 'fogo' for x in e.get('filetes') or ()): _A()._fogo_marca(S, e)      # está quente desde já, sem esperar o golpe seguinte
        return True
    if not f.get('atv_crua') or (f.get('atv') or {}).get('bebeu'): return volta('não há o que temperar')
    x = _fonte(S, f, e)
    if not x: return volta('não há ali nada de forte para o ferro beber')
    if e is not None and e is not f and L.dist(f, e) > 1 and x[1] != 'o feitiço que caiu nele': return volta('é preciso estar colado')
    g = int(f.get('atv_bebe_g') or 0); n = _n('tempera_luta', g) + (1 if x[2] else 0)
    _atv(f)['bebeu'] = 1; f['var_mais'] = 1; f['aberto'] = S['r'] + 1
    S.setdefault('atv', {}).setdefault('bebeu', {})[f['atv_crua'][0]] = dict(ess=x[0], g=n, de=x[1], quem=f.get('id'))
    L.diz(S, f"  {f['nome']} mete o ferro no que há de forte ali: o fio muda de cor")
    return True


def p_luta_decide(S, f, pagou):
    if not f.get('atv_crua') or f.get('atv_bebe_g') is None or (f.get('atv') or {}).get('bebeu') or f.get('controla'): return None
    L = _L()
    for e in L.inimigos(S, f):
        if L.dist(f, e) <= 1 and _fonte(S, f, e): return ('atvm', 'têmpera', e['nome'], None)
    return None


def p_luta_opcoes(S, f):
    O = []
    if f.get('atv_panela') and not (f.get('atv') or {}).get('panela'):
        e = next((e for e in _L().inimigos(S, f) if _L().dist(f, e) <= 2), None)
        O.append(dict(k='panela', nome='Fogo na Panela', ordem=f"chamar panela em {e['nome']}" if e else 'chamar panela em ...', faz='fogo em quem está a até 2 casas, sem dado', preco='1 ação, a brasa', pode=bool(e), porque='' if e else 'falta: alguém a até 2 casas'))
    if f.get('atv_crua') and f.get('atv_bebe_g') is not None and not (f.get('atv') or {}).get('bebeu'):
        e = next((e for e in _L().inimigos(S, f) if _L().dist(f, e) <= 1 and _fonte(S, f, e)), None); tem = bool(e)
        O.append(dict(k='tempera', nome='Temperar na Luta', ordem=f"chamar têmpera em {e['nome']}" if e else 'chamar têmpera em ...', faz='a peça crua bebe o que há de forte ali', preco='2 ações, fica aberto', pode=tem, porque='' if tem else 'falta: algo forte colado a ele'))
    return O


def p_luta_linha(S, f): return ['fio sem cor'] if f.get('atv_crua') and not (f.get('atv') or {}).get('bebeu') else []


def p_luta_ato(S, f, ac):
    if not ac or ac[0] != 'atvm': return None
    if ac[1] == 'panela': return ('ergue uma panela de barro contra {a}', 'erguem panelas de barro contra {a}')
    if ac[1] == 'têmpera': return ('leva o ferro sem cor para perto de {a}', 'levam o ferro sem cor para perto de {a}')
    return None




def p_luta_fecha_rodada(S):
    for f in S['L']:
        _devolve(f)


def p_luta_volta(E, S, f, pid, ja):
    if not pid or pid not in E['gente'] or not (f.get('atv') or {}).get('panela'): return []
    a = _minha(E, pid)
    if not a.pop('brasa', None): return []
    if f['nome'] in ((S.get('atv') or {}).get('balde') or ()): a.pop('balde', None)      # o mesmo evento de `ativas.p_luta_volta`, que grava a marca inteira antes
    return _A().grava_ef(pid, a)


def p_luta_depois(E, S):
    L = []
    for iid, x in list(((S.get('atv') or {}).get('bebeu') or {}).items()):
        L += _bebe(E, iid, x['ess'], x['g'], x['de'], x.get('quem'))
    return L


# ============================================================ VIAJAR ============================================================
def _viagem(E, pid):
    v = (E['gente'][pid].get('marca') or {}).get('viagem'); return v if isinstance(v, dict) and v.get('estrada') else None


def _marca_viagem(E, pid, v, texto, mais=()):
    import viagem; viagem._marca(E, pid, v, texto, mais=list(mais))


def _estradas(E, lid): import regiao; return list(regiao.estradas(E, lid))


def _c_diz(E, pid, g, ws, op, a):
    lid = _E().onde(E, pid)
    if not _povoado(E, lid) or _viagem(E, pid): return _nao('o rumo se planta antes de sair, onde há quem ouça')
    import viagem
    alvo = ' '.join(ws); e, o = viagem._destino(E, lid, alvo) if alvo else (None, None)
    if not e: return _nao('diga para onde VAI DIZER que vai: `ativas.py usa diz_errado LUGAR` (' + ', '.join(_lugar(E, y) for _, y in _estradas(E, lid)) + ')')
    c = _base(E, pid, 'diz_errado', g, contra=27, soma_g=True, texto=f'diz na praça que vai a {_lugar(E, o)}')
    c.update(alvo=e, para=o); c['linhas'] = [f'Planta que vai a {_lugar(E, o)}, pela {E["lugares"][e]["nome"]}. Quem o espera vai para lá, se houver alguém; a tela não diz se há. Falhando feio, quem o espera o vê primeiro.']
    return c


def _f_diz(E, pid, g, c, r, feia, a):
    _A().poe_deixa(E, a, 'boato', c['alvo'], 'feia' if not _passou(r) and feia else ('sim' if _passou(r) else 'nao'), _agora(E) + TM.DEIXAS['boato'][1])
    return [], ['O destino está dito, e quem ouve, ouve.']


def _boatos(E, a): return [d for d in a.get('deixa') or [] if d.get('t') == 'boato' and d.get('ate', 0) >= _agora(E)]


def _c_curva(E, pid, g, ws, op, a):
    A = _A(); v = _viagem(E, pid); s = _saida(E, pid)
    lid = s['ermo'] if s else None
    isca = A.tem_deixa(E, a, 'isca')
    ceva = _cevas_prontas(E, lid) if lid else []
    boato = next((d for d in _boatos(E, a) if not v or d['onde'] == v['estrada']), None)
    if v and v.get('fase') != 'anda': return _nao('há alguma coisa à frente: resolva antes')
    if not v and not ceva: return _nao('espera-se numa curva da estrada (`viagem.py ir LUGAR devagar` para a cada bloco), ou numa ceva no mato')
    if not (boato or isca or ceva): return _nao('falta um motivo para alguém chegar: um boato, uma isca ou uma ceva')
    if v and not (boato or isca): return _nao('na estrada falta o boato ou a isca')
    c = _base(E, pid, 'espera_curva', g, contra=29, soma_g=True, blocos=0 if isca else 2, texto='senta de costas para a estrada, e ouve')
    c.update(modo='ceva' if (ceva and not v) else 'estrada', isca=isca, boato=boato, esp=ceva[0] if ceva else None, falar=op.get('falar') in ('1', 'sim'))
    c['linhas'] = ['Se alguém vier e o teste passar, você o vê primeiro.' + (' Com `falar=1`, fala antes de sacar.') + ' Não vindo ninguém, foram-se os blocos.']
    return c


def _f_curva(E, pid, g, c, r, feia, a):
    A = _A(); L = []
    for d in (c.get('isca'), c.get('boato')):
        if d: A.gasta_deixa(a, d); break
    ok = _passou(r)
    if c['modo'] == 'ceva':
        _bicho(E, pid, c['esp'], 'caçador' if ok else 'bicho', L, margem=8 if ok else 0)
        return A.chao_ef(E, {f"{c['onde']}@ceva@{c['esp']}": None}), L
    v = _viagem(E, pid); des = _mod('desafeto'); enc = None
    d = des._espera(E) if des and pid == _E().eu(E) else None
    if d: enc = des._encontro(E, pid, dict(v), d)
    elif E['lugares'][v['estrada']].get('bando'):
        import viagem
        K = viagem.R.VIAGEM; rs = _E().sorte(E, f'ativas|curva|{pid}'); l = E['lugares'][v['estrada']]
        n = max(1, min(l['bando'], rs.randint(2, 3))); lo, hi = K['nivel'].get(l.get('perigo', 1), (3, 8))
        enc = dict(tipo='bando', n=n, nivel=rs.randint(lo, hi), taxa=K['taxa_cabeca'] * len(viagem._todos(E, pid, v)) + K['taxa_salteador'] * n, viu='nós', escuro=E['relogio']['bloco'] in _M().ESCUROS)
    if not enc: return [], ['A espera acaba, e a estrada fica vazia.']
    enc['viu'] = 'nós' if ok else 'eles'
    if ok and c['falar'] and enc.get('desafeto'):
        A.poe_deixa(E, a, 'silêncio', v['estrada'], enc['desafeto'], _agora(E) + TM.DEIXAS['silêncio'][1])
        _nota(E, f"espera_curva: {_nome(E, enc['desafeto'])} é apanhado de mão vazia e responde uma pergunta (ou diz quem o mandou) antes de sacar.")
    import viagem
    _marca_viagem(E, pid, dict(v, fase='encontro', encontro=enc), f"{_nome(E, pid)} espera na curva, e alguém chega")
    return [], ['Alguém chega' + (': você o vê primeiro.' if ok else ', e já o tinha visto.'), viagem.le(E, pid)]


def _c_fogos(E, pid, g, ws, op, a):
    v = _viagem(E, pid)
    if not v or v.get('fase') != 'anda': return _nao('arma-se na estrada (`viagem.py ir LUGAR devagar` para a cada bloco), antes de acampar (`viagem.py acampa N`)')
    if _E().estacao(E) == 'inverno': return _nao('na neve não se dorme sem fogo')
    if _carga(E['gente'][pid], 'madeira:0') < 2: return _nao('o fogo falso come 2 de madeira:0')
    c = _base(E, pid, 'dois_fogos', g, blocos=0, texto='acende um fogo longe e não acende o seu', atr=None, gasta=[_gasta_carga(pid, 'madeira:0', 2)])
    c['linhas'] = [f"Vale esta noite (`viagem.py acampa N`, N os blocos de sono). Quem vier vai ao fogo falso. A chance de alguém ver o fogo é x{_n('dois_fogos', g)}, e a noite não tira cansaço."]
    return c


def _f_fogos(E, pid, g, c, r, feia, a):
    _A().poe_deixa(E, a, 'isca', _viagem(E, pid)['estrada'], str(g), _agora(E) + TM.DEIXAS['isca'][1])
    return [], ['O fogo arde longe. A noite é no escuro.']


def _c_rastro(E, pid, g, ws, op, a):
    v = _viagem(E, pid)
    if not v or v.get('fase') != 'anda': return _nao('o rastro se troca na estrada (`viagem.py ir LUGAR devagar` para a cada bloco)')
    if (_oc(E).get('ativas/marcos') or {}).get(v['estrada']) == pid: return _nao('nesta estrada os seus marcos dizem por onde você anda')
    quem = ws[0].lower() if ws else 'próximo'
    gasta = []; lid = E['lugares'][v['estrada']].get('passa')
    if quem == 'ceva':
        if not lid or not _cevas_prontas(E, lid): return _nao('não há ceva pronta no ermo desta estrada')
    elif quem == 'bicho':
        if _carga(E['gente'][pid], 'comida') < 3: return _nao('um bicho se chama com 3 de comida')
        gasta = [_gasta_carga(pid, 'comida', 3)]
    elif quem not in ('proximo', 'próximo'): return _nao('`ativas.py usa troca_rastro ceva|bicho|próximo`')
    c = _base(E, pid, 'troca_rastro', g, contra=27, texto='troca o rastro', gasta=gasta); c.update(quem_=quem, est=v['estrada'])
    c['linhas'] = [f"Por {_n('troca_rastro', g)} bloco(s), quem vem atrás segue outro. Falhando feio, quem persegue o vê primeiro por esse tempo." + (' Quem paga é o próximo que fizer esta estrada: em 3 dias, alguém perde metade da bolsa.' if quem in ('proximo', 'próximo') else '')]
    return c


def _f_rastro(E, pid, g, c, r, feia, a):
    if not _passou(r):
        if feia: a['segue'] = _agora(E) + _n('troca_rastro', g)
        return [], ['O rastro fica como estava.' + (' Pior: agora há dois.' if feia else '')]
    a['rastro'] = dict(ate=_agora(E) + _n('troca_rastro', g) + 1, est=c['est'])
    ef = []
    if c['quem_'] in ('proximo', 'próximo'):
        ef.append(_volta_junta(E, dict(tipo='estrada', de=pid, est=c['est'], dia=_dia(E) + 3)))
    return ef, ['Quem vem atrás vai atrás de outro.']


def _sabe_veio(E, p, lid):
    import caderno
    return [k for k in _veios(E, lid) if ':' not in k and caderno.sabe(p, f'lugar/{lid}@{k}')]


def _c_noticia(E, pid, g, ws, op, a):
    v = _viagem(E, pid); enc = (v or {}).get('encontro') or {}
    if not v or v.get('fase') != 'encontro' or enc.get('tipo') != 'bando' or enc.get('desafeto') or not enc.get('taxa'): return _nao('paga-se com notícia a um bando que pede pedágio')
    if enc.get('noticia'): return _nao('este bando já ouviu o que havia para dizer')
    lid = ws[0] if ws else None; p = E['gente'][pid]
    if lid not in E['lugares'] or not _sabe_veio(E, p, lid): return _nao('diga uma coisa VERDADEIRA que se pode conferir: o ermo de um veio que você conhece (`ativas.py usa paga_noticia ERMO`)')
    c = _base(E, pid, 'paga_noticia', g, contra=25, blocos=0, texto='paga o bando com notícia')
    c.update(alvo=lid, est=v['estrada'], veio=(sabe := _sabe_veio(E, p, lid))[0], tapado=(_chao_lugar(E, lid, 'tapado').get(_veio_chave(sabe[0])) or {}).get('de') == pid)
    c['linhas'] = [f"Abate {_n('paga_noticia', g)}% do pedágio de {enc['taxa']}. O mesmo desconto vale 60 dias nesta estrada. O veio dito ({_nome_veio(E, p, c['veio'])}, {_em(E, lid)}) será cavado em 7 dias" + (', e a sua tampa se abre' if c['tapado'] else '') + f". Se falhar feio, o pedágio sobe metade. Depois é `viagem.py pagar`."]
    return c


def _f_noticia(E, pid, g, c, r, feia, a):
    A = _A(); v = _viagem(E, pid); enc = dict(v['encontro'], noticia=1); ef = []
    if _passou(r):
        enc['taxa'] = int(enc['taxa'] * (100 - _n('paga_noticia', g)) / 100 * (.5 if c['tapado'] else 1))
        ef.append(_volta_junta(E, dict(tipo='veio', de=pid, lid=c['alvo'], veio=c['veio'], dia=_dia(E) + 7)))
        ef += A.chao_ef(E, {f"{c['est']}@conhecido@{pid}": dict(t='conhecido', de=pid, dia=_dia(E), ate=_dia(E) + 60, pct=_n('paga_noticia', g))})
        if c['tapado']: A.poe_deixa(E, a, 'boato', c['alvo'], 'sim', _agora(E) + TM.DEIXAS['boato'][1])
        L = [f"O bando aceita: o pedágio cai para {enc['taxa']}."]
    elif feia: enc['taxa'] = int(enc['taxa'] * 1.5); L = [f"Já sabiam disso: agora são {enc['taxa']}."]
    else: L = ['Não lhes serve: o pedágio é o mesmo.']
    _marca_viagem(E, pid, dict(v, encontro=enc), f"{_nome(E, pid)} conversa com o bando")
    return ef, L


def _c_marcos(E, pid, g, ws, op, a):
    v = _viagem(E, pid)
    if not v or v.get('fase') != 'anda': return _nao('os marcos se cravam na estrada (`viagem.py ir LUGAR devagar` para a cada bloco)')
    l = E['lugares'][v['estrada']]; n = l.get('longe', 1)
    if (l.get('marcos') or {}).get('de') == pid: return _nao('os seus marcos já estão nesta estrada')
    if _carga(E['gente'][pid], 'metal:0') < n: return _nao(f'são {n} de metal:0, um por bloco da estrada')
    c = _base(E, pid, 'crava_marco', g, blocos=1, esforco='pesado', uso='estrada', texto='crava ferro com o seu sinal nas encruzilhadas', atr=None, gasta=[_gasta_carga(pid, 'metal:0', n)])
    c['alvo'] = v['estrada']; c['linhas'] = [f"Fica, enquanto ninguém os arrancar. Nesta estrada a sua fuga ganha +{_n('crava_marco', g)}. E o seu sinal diz por onde você anda."]
    return c


def _f_marcos(E, pid, g, c, r, feia, a):
    est = c['alvo']; m = dict(_oc(E).get('ativas/marcos') or {}); m[est] = pid
    return [['lugar', est, 'marcos', 'poe', dict(de=pid, dia=_dia(E), g=g)], ['mundo', 'oculto', 'ativas/marcos', 'poe', m]], ['Os marcos estão cravados.']


def p_viagem_encontro(enc, E, pid, v):
    if not enc: return None
    a = _marca(E['gente'][pid]); est = v.get('estrada'); agora = _agora(E)
    persegue = bool(enc.get('desafeto') or enc.get('peca'))
    b = next((d for d in _boatos(E, a) if d['onde'] != est), None)
    if persegue and b:
        if b['alvo'] == 'sim': return False
        if b['alvo'] == 'feia': return dict(enc, viu='eles')
    rs = a.get('rastro')
    if persegue and rs and rs.get('est') == est and rs.get('ate', 0) >= agora: return False
    if (a.get('segue') or 0) >= agora and persegue: return dict(enc, viu='eles')
    if v.get('acampa') and any(d.get('t') == 'isca' and d.get('ate', 0) >= agora for d in a.get('deixa') or []):
        if not (enc.get('especie') and 'sem vida' in ((_E().especie(enc['especie']) or {}).get('tracos') or ())): return dict(enc, viu='nós')
    c = _chao_lugar(E, est, 'conhecido').get(pid)
    if enc.get('tipo') == 'bando' and not enc.get('desafeto') and c and enc.get('taxa') and not enc.get('conhecido'): return dict(enc, taxa=int(enc['taxa'] * (100 - c.get('pct', 50)) / 100), conhecido=1, noticia=1)
    return None


def p_viagem_chega(E, pid):
    a = _minha(E, pid)
    if not a: return []
    tem = [d for d in a.get('deixa') or [] if d.get('t') == 'boato' and _povoado_estrada(E, d.get('onde'))]
    if not (tem or a.get('rastro') or a.get('segue')): return []
    a['deixa'] = [d for d in a.get('deixa') or [] if d not in tem]; a.pop('rastro', None); a.pop('segue', None)
    _E().aplica(E, 'habilidade', _A().grava_ef(pid, a), quem=[pid], texto='o que se disse na saída fica para trás')
    return []


def _povoado_estrada(E, lid): return lid in E['lugares'] and E['lugares'][lid].get('tipo') == 'estrada'




def p_passiva(E, p, gancho, ctx):
    if not E or gancho not in ('encontro', 'fuga'): return 0
    a = _marca(p)
    if gancho == 'fuga':
        v = (p.get('marca') or {}).get('viagem')
        m = (E['lugares'].get(v.get('estrada')) or {}).get('marcos') if isinstance(v, dict) else None
        if m and E['gente'].get(m.get('de')) is p: return _n('crava_marco', m.get('g', 0))
        return 0
    if a.get('bateu') == _agora(E): return -1
    for d in a.get('deixa') or []:
        if d.get('t') == 'isca' and d.get('ate', 0) >= _agora(E) and isinstance(p.get('marca', {}).get('viagem'), dict): return 1 - _n('dois_fogos', int(d.get('alvo') or 0))
    return 0


def p_bloco(E, pid, esforco, dorme):
    p = E['gente'].get(pid)
    if not dorme or not p or not any(d.get('t') == 'isca' and d.get('ate', 0) >= _agora(E) for d in _marca(p).get('deixa') or []): return []
    import corpo
    tirou = -sum(x[4] for x in corpo.bloco(E, pid, esforco, dorme) if x[:4] == ['pessoa', pid, 'cansaco', 'soma'] and x[4] < 0)
    return [['pessoa', pid, 'cansaco', 'soma', tirou]] if tirou else []


# ============================================================ O ERMO: os pontos ============================================================
def p_coleta_recusa(E, pid, lid, k):
    """(o ponto coleta.recusa) a boca tapada ou fechada: a frase, antes de gastar o bloco. pid = quem comanda (None: o mundo); o dono da tampa colhe o que tapou"""
    if _fechada(E, lid, k): return 'ali soa oco: a boca veio abaixo, e não dá passagem até o Dia ' + str(_oc(E)['ativas/chao'][f'{lid}@fechada@{_veio_chave(k)}']['ate'])
    if _tapado(E, lid, k, pid): return 'ali soa oco: a boca não dá passagem' + (' (há uma tampa: no ermo, `ativas.py abre`)' if pid in E['gente'] and _veio_chave(k) in _musgos(E, pid, lid) else ' por estes dias')
    return None




def p_ermo_certo(E, pid, lid, escuro):
    for esp in _cevas_prontas(E, lid):
        q = _bichos(E, lid)[esp]; k = f'{lid}@ceva@{esp}'
        _E().aplica(E, 'habilidade', _A().chao_ef(E, {k: None}), texto='a ceva é comida')      # comida, some: aqui, que o encontro ainda não está na marca quando o ponto coleta.depois corre
        _COMEU.append(k); return dict(especie=esp, n=min(q, 2), viu='caçador', margem=4, escuro=escuro, ceva=k)
    return None


_COMEU = []      # a ceva comida neste bloco (o `ermo.certo` a tira do chão, e o `coleta.depois`, logo em seguida, o diz)




def p_coleta_depois(E, pid, lid):
    veio = any(k.startswith(f'{lid}@ceva@') for k in _COMEU); _COMEU.clear()
    return ['O bicho veio à ceva.'] if veio else []


def _musgos(E, pid, lid, viu=None):
    """[a chave do veio] das tampas de outra mão que ele já notou neste ermo e que seguem postas"""
    viu = _marca(E['gente'][pid]).get('musgo') or {} if viu is None else viu
    return sorted(k for k, d in _chao_lugar(E, lid, 'tapado').items() if d.get('de') != pid and viu.get(f'{lid}@{k}') == d.get('dia'))


def c_abre(E, pid, vai=False):
    """`ativas.py abre`: tira a tampa que ele notou (ou a sua). Não pede saber tapar"""
    lid, pq = _no_ermo(E, pid)
    if not lid: sys.exit(f'{pq[:1].upper() + pq[1:]}. Nada mudou.')
    alheias = _musgos(E, pid, lid); minhas = sorted(k for k, d in _chao_lugar(E, lid, 'tapado').items() if d.get('de') == pid)
    if not alheias and not minhas: sys.exit('não há aqui tampa que se veja. Nada mudou.')
    k = (alheias or minhas)[0]; p = E['gente'][pid]
    if not vai: return ('Abrir a tampa custa 1 bloco, e o veio volta a dar para quem vier. ' + ('Foi outra mão que a pôs: quem tapou pode ficar sabendo (1 em 3), e guarda como coisa tomada.' if alheias else 'A tampa é sua.')
                        + (f' Há {len(alheias)} tampas à vista: abre-se uma por vez.' if len(alheias) > 1 else '') + ' Para fazer: `ativas.py abre vai`.')
    ok, L = _A().gasta_blocos(E, pid, 1, 'leve', f"{_nome(E, pid)} abre uma boca tapada", 'coleta')
    if not ok: return '\n'.join(L)
    d = _chao_lugar(E, lid, 'tapado').get(k)
    if not d: return 'A tampa já não estava lá.'
    ef = _A().chao_ef(E, {f'{lid}@tapado@{k}': None}) + _viu_veio(E, pid, lid, k); q = d.get('de')
    if alheias:
        a = _minha(E, pid); a['musgo'] = {x: y for x, y in (a.get('musgo') or {}).items() if x != f'{lid}@{k}'}; ef += _A().grava_ef(pid, a)
        if q in E['gente'] and E['gente'][q].get('estado') == 'vivo' and _E().sorte(E, f'ativas|abriu|{q}|{lid}|{k}').random() < 1 / 3:
            lv = _E().da_etapa('lacos_var'); f = lv.farpa_ef(E, q, 'tomou', 2) if lv and p.get('jogador') else []
            ef += f or _lembra(E, q, pid, 'abriu a minha tampa', -2); _nota(E, f"abre: {_nome(E, q)} soube quem abriu a tampa {_em(E, lid)}.")
    _E().aplica(E, 'habilidade', ef, onde=lid, quem=[pid], texto=f"{_nome(E, pid)} abre uma boca tapada {_em(E, lid)}")
    return f"A tampa sai. Embaixo há {_nome_veio(E, E['gente'][pid], k)}: {_veios(E, lid).get(k, 0):g} unidade(s). Agora se colhe como outro veio qualquer."


def p_ermo_entra(E, pid, lid):
    L = []; p = E['gente'][pid]
    if _cevas_prontas(E, lid): L.append('Há sal no chão, limpo demais, ao lado de pegada.')
    import caderno
    a = _minha(E, pid); viu = dict(a.get('musgo') or {}); antes = dict(viu); ef = []
    for k, d in _chao_lugar(E, lid, 'tapado').items():
        if d.get('de') == pid: continue
        ch = f'{lid}@{k}'; sofre = bool(caderno.sabe(p, f'lugar/{ch}'))      # conhece o veio, e a pedra mente: é sofrer a tampa, e quem já sofreu uma sempre as acha
        if sofre and viu.get(ch) != d.get('dia'): _A().sofreu(E, pid, 'tapa_boca', a)
        if sofre or viu.get(ch) == d.get('dia') or (a.get('sofreu') or {}).get('tapa_boca') or _E().sorte(E, f'ativas|musgo|{pid}|{lid}|{k}').random() < 1 / 3: viu[ch] = d.get('dia')
    if _musgos(E, pid, lid, viu): L.append('Há uma pedra com o musgo de cabeça para baixo: alguém tapou uma boca (`ativas.py abre`).')
    for k, d in _chao_lugar(E, lid, 'paga').items():
        if d.get('de') == pid: ef += _recebe_paga(E, pid, d) + _A().chao_ef(E, {f'{lid}@paga@{k}': None}, ef); L.append(f"Na raiz onde ficou {d['peca']} há {d['n']} de {_nome_veio(E, p, d['bem'])}: vai para a carga.")
    if viu != antes: a['musgo'] = viu; ef += _A().grava_ef(pid, a)
    if ef: _E().aplica(E, 'habilidade', ef, onde=lid, quem=[pid], texto=f"{_nome(E, pid)} olha o chão do ermo")
    if x := _chao_lugar(E, lid, 'fechada'): L.append(f"Uma boca de veio veio abaixo por aqui: dá passagem de novo depois do Dia {max(d['ate'] for d in x.values())}.")
    return L




# ============================================================ FALAR ============================================================
def _ouvinte(E, pid, ws):
    q = ws[0] if ws else None
    if not q or not _vivo_aqui(E, pid, q): return None
    return q


def _crianca_ou_luto(E, q):
    al = _mod('alma')
    return bool(al and al.crianca(E['gente'][q])) or E['gente'][q].get('papel') == 'criança'


def _c_cala(E, pid, g, ws, op, a):
    q = _ouvinte(E, pid, ws)
    if not q: return _nao('diante de quem? `ativas.py usa cala_espera PESSOA` (alguém que está aqui)')
    if _crianca_ou_luto(E, q): return _nao('com criança e com quem está de luto o silêncio não trabalha')
    contra = 25 + T.bonus(E['gente'][q]['atributos']['Vontade']) // 2
    c = _base(E, pid, 'cala_espera', g, contra=contra, soma_g=True, texto=f'senta à frente de {_nome(E, q)} e não diz nada', quem=[q]); c['alvo'] = q
    c['linhas'] = [f'{_nome(E, q)} fala primeiro. Falhando, quem fala primeiro é você, e o pedido de hoje leva −2; feio, a conversa se fecha por hoje.']
    return c


def _f_cala(E, pid, g, c, r, feia, a):
    q = c['alvo']
    if not _passou(r):
        if feia:
            m = dict((E['gente'][pid].get('marca') or {}).get('surdo') or {}, **{q: _dia(E)})
            return [['pessoa', pid, 'marca.surdo', 'poe', m]], [f'{_nome(E, q)} se ofende e fecha a conversa por hoje.']
        a.setdefault('calou', {})[q] = _dia(E)
        return [], ['Você fala primeiro. O pedido de hoje leva −2.']
    _A().poe_deixa(E, a, 'silêncio', c['onde'], q, _agora(E) + TM.DEIXAS['silêncio'][1])
    ef = []; L = [f'{_nome(E, q)} fala primeiro.']
    al = _mod('alma')
    if al and al.de(E, q):
        ef += al._pagina(E, pid, q, 'quer')
        if al.de(E, q).get('quer_t'): L.append(f"O que {_ele(E, q)} quer: {al.de(E, q)['quer_t']}.")
    else: _nota(E, f'cala_espera: diga o que {_nome(E, q)} quer de {_nome(E, pid)}.')
    return ef, L


def _c_verdade(E, pid, g, ws, op, a):
    q = _ouvinte(E, pid, ws)
    if not q: return _nao('a quem? `ativas.py usa verdade_troca PESSOA "uma coisa verdadeira sua"`')
    dito = ' '.join(ws[1:]).strip('"“” ')
    if len(dito) < 4: return _nao('diga a verdade que dá em troca, entre aspas')
    if dito.lower() in [x.lower() for x in (a.get('dito') or {}).get(q) or []]: return _nao(f'essa {_ele(E, q)} já ouviu de você')
    d = _A().tem_deixa(E, a, 'silêncio', alvo=q)
    c = _base(E, pid, 'verdade_troca', g, contra=31, texto=f'conta uma coisa sua a {_nome(E, q)}', quem=[q], atr=None if d else 'Empatia')
    c.update(alvo=q, dito=dito[:200], deixa=d)
    alc = {1: 'sobre outra gente ou outro lugar', 2: f'até sobre {_ele(E, q)}', 3: f'até o que {_ele(E, q)} esconde'}[_n('verdade_troca', g)]
    c['linhas'] = [f"{_nome(E, q)} responde UMA pergunta com verdade, {alc}." + (' O silêncio já fez o trabalho: sem dado.' if d else '') + ' A sua verdade fica com quem ouviu, passe ou não; falhando feio, chega a quem não devia.']
    return c


def _f_verdade(E, pid, g, c, r, feia, a):
    q = c['alvo']; ef = []
    if c['deixa']: _A().gasta_deixa(a, c['deixa'])
    a.setdefault('dito', {}).setdefault(q, []).append(c['dito'])
    if not _passou(r):
        if feia: _nota(E, f"verdade_troca: {_nome(E, q)} conta hoje a quem não devia: \"{c['dito']}\".")
        return ef, [f'{_nome(E, q)} ouve, e não dá nada em troca.' + (' E os olhos procuram alguém.' if feia else '')]
    import gente
    if gente.opiniao(E, q, pid)[0] >= 1: ef += _lembra(E, q, pid, 'me contou uma coisa dele', 1)
    else: ef.append(_volta_junta(E, dict(tipo='boca', de=pid, quem=q, dito=c['dito'], dia=_dia(E) + 30)))
    al = _mod('alma')
    if al and _n('verdade_troca', g) >= 3 and al.de(E, q): ef += al._pista(E, pid, q, 'esconde', ef)
    _nota(E, f"verdade_troca: {_nome(E, q)} responde com verdade (alcance {_n('verdade_troca', g)}); pode dizer \"isso não\" uma vez.")
    return ef, [f'{_nome(E, q)} escuta, pensa, e diz: "pergunte".']


def _c_mesa(E, pid, g, ws, op, a):
    q = _ouvinte(E, pid, ws)
    if not q: return _nao('diante de quem? `ativas.py usa poe_obra PESSOA ITEM`')
    iid = ws[1] if len(ws) > 1 else None; it = _minhas_pecas(E, pid).get(iid)
    if not it or it.get('feito_por') != pid: return _nao('a peça na mesa tem de ser sua, forjada por você')
    if f'{q}|{iid}' in (a.get('usou_em') or {}): return _nao(f'essa peça {_ele(E, q)} já viu')
    melhor = max([x.get('cat', 0) for x in E['itens']['itens'].values() if x.get('dono') == q and x.get('tipo') in ('arma', 'armadura', 'escudo')] + [0])
    d = _A().tem_deixa(E, a, 'silêncio', alvo=q)
    mais = max(0, min(_n('poe_obra', g), (4 if d else 2) * (it.get('cat', 0) - melhor)))
    if not mais: return _nao(f'{_nome(E, q)} tem coisa igual ou melhor: a peça não fala')
    c = _base(E, pid, 'poe_obra', g, blocos=0, texto=f"põe {it['nome']} na mesa de {_nome(E, q)}", quem=[q], atr=None); c.update(alvo=q, iid=iid, soma=mais, deixa=d)
    c['linhas'] = [f"No próximo pedido deste bloco a peça fala: +{mais}. No \"ganha com um preço\", o preço pedido é A PEÇA."]
    return c


def _f_mesa(E, pid, g, c, r, feia, a):
    if c['deixa']: _A().gasta_deixa(a, c['deixa'])
    a['mesa'] = dict(o=c['alvo'], iid=c['iid'], mais=c['soma'], agora=_agora(E))
    a.setdefault('usou_em', {})[f"{c['alvo']}|{c['iid']}"] = _dia(E)
    return [], ['A peça está na mesa, à vista de quem estiver.']


def _testemunha_de(E, pid, oid): return f"{_E().onde(E, pid)}@testemunha@{oid}"


def _ganhou_hoje(E, pid, q):
    if (_marca(E['gente'][pid]).get('sim') or {}).get(q) == _dia(E): return True      # o sim comum não deixa memória na pessoa: fica na cabeça de quem o ganhou
    return any(m.get('de') == pid and m.get('dia') == _dia(E) and str(m.get('o_que', '')).startswith('a conversa') and 'ganhou' in str(m.get('o_que', '')) for m in E['gente'][q].get('memoria') or [])


def _c_testemunha(E, pid, g, ws, op, a):
    q = _ouvinte(E, pid, ws); t = ws[1] if len(ws) > 1 else None
    if not q or not t or not _vivo_aqui(E, pid, t) or t == q: return _nao('`ativas.py usa testemunha PESSOA TESTEMUNHA` (as duas aqui)')
    if E['gente'][t].get('papel') not in TM.TESTEMUNHAS: return _nao('testemunha é quem tem papel: sacerdote, escriba, guarda, taverneiro, ancião')
    if not _ganhou_hoje(E, pid, q): return _nao('falta um sim de hoje: primeiro o pedido ganho (`fala.py`)')
    c = _base(E, pid, 'testemunha', g, texto=f'chama {_nome(E, t)} para ouvir o combinado com {_nome(E, q)}', quem=[q, t], atr=None); c.update(alvo=q, test=t)
    c['linhas'] = [f"Enquanto {_nome(E, t)} viver aqui, o outro não falta com a palavra. Se VOCÊ faltar, pesa em dobro, e o combinado deixou de ser segredo."]
    return c


def _f_testemunha(E, pid, g, c, r, feia, a):
    q, t = c['alvo'], c['test']; A = _A()
    ef = A.chao_ef(E, {_testemunha_de(E, pid, q): dict(t='testemunha', de=pid, dia=_dia(E), ate=_dia(E) + 91, quem=t, com=q, **({'deve': dict(o_que=pn['o_que'], ate=pn['ate'])} if (pn := ((E['gente'][pid].get('marca') or {}).get('penhor') or {}).get(q)) else {}))}) + _lembra(E, q, pid, 'combinamos diante de testemunha', 1)
    n = _n('testemunha', g)
    for k in sorted(k for k in E['gente'] if _vivo_aqui(E, pid, k) and k not in (q, t))[:n]: ef += _lembra(E, k, q, f'deu a palavra a {_nome(E, pid)} diante de testemunha', 1)
    _nota(E, f"testemunha: {_nome(E, q)} NÃO falta com o combinado de hoje enquanto {_nome(E, t)} viver ali; se {_nome(E, pid)} faltar, farpa `palavra` de peso 5.")
    return ef, ['Há olhos no combinado.']


def _degrau(t):
    import tabelas_habilidades as H
    for k in H.FALA_ORDEM:
        if _raso(t) in (_raso(k), _raso(H.FALA_DIZ[k])): return k
    return None


def _c_muito(E, pid, g, ws, op, a):
    import fala, tabelas_habilidades as H
    q = _ouvinte(E, pid, ws); deg = _degrau(ws[1]) if len(ws) > 1 else None; o_que = ' '.join(ws[2:]).strip('"“” ')
    if not q or not deg or not o_que: return _nao(f'`ativas.py usa pede_muito PESSOA DEGRAU "o que você quer de verdade"` (degrau: {", ".join(H.FALA_ORDEM)})')
    if _dia(E) - (a.get('usou_em') or {}).get(f'muito@{q}', -999) < 30: return _nao('com essa pessoa, uma vez a cada 30 dias')
    grande = H.FALA_ORDEM[min(len(H.FALA_ORDEM) - 1, H.FALA_ORDEM.index(deg) + 2)]
    if grande == deg: return _nao('não há pedido maior que esse')
    if _devo_chave(pid, q) in _oc(E): return _nao(f'você ainda deve um favor a {_nome(E, q)}')      # (variedade)
    v = fala.conta(E, pid, q, grande)
    c = _base(E, pid, 'pede_muito', g, blocos=0, texto=f'pede a {_nome(E, q)} muito mais do que quer', quem=[q], atr=None)
    c.update(alvo=q, deg=deg, grande=grande, o_que=o_que[:160])
    c['linhas'] = [fala.diz_conta(E, v), f"\"Não\": o pedido menor ({H.FALA_DIZ[deg]}) leva +{_n('pede_muito', g)}, mesmo hoje. \"Sim\": é seu, e você passa a dever um favor do mesmo tamanho, com 30 dias: paga-se pela caixa, {_devo_diz(E, pid, q, grande)}. Não pagar, ou calar: {_nome(E, q)} lembra mal ({TM.DEVO[grande][3]:+d})."]      # (variedade)
    return c


def _f_muito(E, pid, g, c, r, feia, a):
    import fala, tabelas_habilidades as H
    q = c['alvo']; grande = c['grande']; fala.conta_pedido(E, pid, q, grande)
    res, txt = fala.pede(E, pid, q, grande, c['o_que'])
    velha = a.get('dia', {}); a.clear(); a.update(_minha(E, pid)); a.setdefault('dia', {}).update(velha)
    a.setdefault('usou_em', {})[f'muito@{q}'] = _dia(E); ef = []; L = [txt]
    if res['ganhou']:
        L += _devo_abre(E, pid, q, grande, ef)      # (variedade)
    elif res['faixa'] != 'ofende':
        _A().poe_deixa(E, a, 'não', c['onde'], q, _agora(E) + TM.DEIXAS['não'][1]); a['menor'] = dict(o=q, g=_n('pede_muito', g), ate=_agora(E) + 8)
        nao = dict((E['gente'][pid].get('marca') or {}).get('nao') or {}); nao.pop(q, None); ef.append(['pessoa', pid, 'marca.nao', 'poe', nao])
        L.append(f"{_nome(E, q)} diz não. Agora o pedido menor soa pequeno: +{_n('pede_muito', g)}.")
    return ef, L


# ---------- a dívida do favor (Pedir para Ouvir Não): vai à caixa, com o prazo no calendário; calar é não pagar ----------
def _devo_chave(pid, q): return f'ativas/devo/{pid}/{q}'


def _devo_diz(E, pid, q, deg):
    import catalogo
    c, s, f, _ = TM.DEVO[deg]
    return f"em prata ({catalogo.justo(E, pid, q, deg)}) ou com um dia de braço para quem emprestou (cansaço +{c}, sono +{s}, fome +{f}; só com a pessoa à frente)"


def _devo_custo(E, pid, q, deg):
    import gente
    return gente.lembra(E, q, pid, 'ficou devendo um favor e não pagou', TM.DEVO[deg][3])


def _devo_abre(E, pid, q, deg, ef):
    """anota a dívida e põe o pedido na caixa; devolve as linhas. Sem caixa (quem tem medo não cobra por ela), a virada cobra no prazo"""
    import caixa, catalogo, tabelas_habilidades as H
    key = _devo_chave(pid, q); ate = _dia(E) + 30; n = catalogo.justo(E, pid, q, deg); c, s, f, _ = TM.DEVO[deg]
    paga = ['mundo', 'oculto', key, 'poe', None]
    efs = dict(a=[['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n], paga],
               b=[['pessoa', pid, 'cansaco', 'soma', c], ['pessoa', pid, 'sono', 'soma', s], ['pessoa', pid, 'fome', 'soma', f], paga],
               c=_devo_custo(E, pid, q, deg) + [paga])
    op = dict(a=f'paga {n} de prata', b=f'dá um dia de braço (cansaço +{c}, sono +{s}, fome +{f})', c='não paga')
    reg = ['mundo', 'oculto', key, 'poe', dict(de=pid, com=q, deg=deg, ate=ate)]
    xid = caixa.nova(E, q, f'o favor que você deve ({H.FALA_DIZ[deg]})', ate, op, efs, 'c', motivo='quem emprestou a palavra quer de volta', mais=[reg])
    if not xid: ef.append(reg)
    _nota(E, f"pede_muito: {_nome(E, pid)} deve a {_nome(E, q)} um favor {H.FALA_DIZ[deg]} até o Dia {ate}.")
    onde = f' Está na caixa ({xid}): `caixa.py responde {xid} a|b|c`, a qualquer hora até lá.' if xid else ''
    return [f"É seu. E você deve a {_nome(E, q)} um favor {H.FALA_DIZ[deg]} até o Dia {ate}: sem pagar, {_nome(E, q)} lembra mal.{onde}"]


def devo_recusa(E, x, letra):
    """(materiais_mundo.carta_recusa) o dia de braço pede a pessoa à frente e corpo que aguente; o porquê, ou None"""
    e = x['efeitos'].get(letra) or []
    if not (e and e[-1][:2] == ['mundo', 'oculto'] and str(e[-1][2]).startswith('ativas/devo/')): return None
    _, _, pid, q = e[-1][2].split('/')
    if not any(y[2:3] == ['cansaco'] for y in e): return None
    p = E['gente'][pid]; o = E['gente'].get(q) or {}; est = _E()
    if o.get('estado') != 'vivo' or est.fora(E, pid) or est.fora(E, q) or est.onde(E, pid) != est.onde(E, q): return f"{o.get('nome', 'quem você deve')} não está à frente: o dia de braço se dá em pessoa"
    c = next(y[4] for y in e if y[2:3] == ['cansaco'])
    if p['corpo']['cansaco'] + c > _M().MED_MAX: return f"cansaço {p['corpo']['cansaco']}: o corpo não aguenta um dia de braço agora"
    return None


def _devo_vira(E, L):
    """o prazo passou e nada na caixa (ela encheu e não coube, ou o outro não cobra por ela): vale o não pago. Morto um dos dois, a dívida acaba"""
    import caixa
    for key, d in [(k, v) for k, v in _oc(E).items() if k.startswith('ativas/devo/')]:
        pid, q = d['de'], d['com']; p = E['gente'].get(pid) or {}; o = E['gente'].get(q) or {}
        na_caixa = [xid for xid, x in caixa.abertos(E) if any(y[:3] == ['mundo', 'oculto', key] for y in x['efeitos'].get('c') or [])]
        vivos = p.get('estado') == 'vivo' and o.get('estado') == 'vivo'
        if vivos and (na_caixa or d['ate'] >= _dia(E)): continue
        ef = [['mundo', 'oculto', key, 'poe', None]] + [['mundo', 'caixa', xid, 'fim', 'poe', 'c'] for xid in na_caixa]
        if vivos: ef += _devo_custo(E, pid, q, d['deg']); L.append(f"O prazo do favor passou sem paga: {o['nome']} não esquece.")
        elif p.get('jogador') and p.get('estado') == 'vivo' and o: L.append(f"{o['nome']} morreu: o favor que você devia acabou.")
        _E().aplica(E, 'variedade', ef, texto='a conta do favor')


def _minha_nao(E, pid): return (E['gente'][pid].get('marca') or {}).get('nao') or {}


def _preco_aberto(E, a, q):
    """a pergunta da mesa em que esta pessoa pede um preço, se ele ainda não a respondeu"""
    m = a.get('preco') or {}
    return next((x for x in (E.get('turno') or {}).get('perguntas') or () if m.get('o') == q and x.get('texto') == m.get('p')), None)


def _c_levanta(E, pid, g, ws, op, a):
    q = _ouvinte(E, pid, ws)
    if not q: return _nao('de quem? `ativas.py usa levanta_vai PESSOA`')
    d = _A().tem_deixa(E, a, 'não', alvo=q); preco = _preco_aberto(E, a, q)
    nao = ((_minha_nao(E, pid).get(q)) or {}).get('dia') == _dia(E)
    if not (d or nao or preco): return _nao('só se levanta depois de um "não" de hoje (ou de um preço que não se aceita)')
    if any(x.get('tipo') == 'vai' and x.get('de') == pid and x.get('quem') == q for x in _oc(E).get('ativas/volta') or ()): return _nao('dali ele já se levantou: agora é esperar')
    outro = any(k != q and _vivo_aqui(E, pid, k) and E['gente'][k].get('papel') == E['gente'][q].get('papel') for k in E['gente'])
    c = _base(E, pid, 'levanta_vai', g, blocos=0, texto=f'agradece a {_nome(E, q)} e vai para a porta', quem=[q], atr=None); c.update(alvo=q, deixa=d, outro=outro, preco=preco)
    c['linhas'] = [f"Em 1 a 3 dias {_nome(E, q)} pode vir atrás e aceitar por metade. Se não vier, a porta fica fechada 30 dias." + (f" Há aqui outra pessoa do mesmo ofício: a chance cai pela metade." if outro else '')]
    return c


def _f_levanta(E, pid, g, c, r, feia, a):
    q = c['alvo']; a.pop('menor', None); a.pop('preco', None)
    if c['deixa']: _A().gasta_deixa(a, c['deixa'])
    if c['preco']:      # quem se levanta não aceitou: a pergunta da mesa se fecha
        P = (E.get('turno') or {}).get('perguntas') or []; P[:] = [x for x in P if x != c['preco']]
    rs = _E().sorte(E, f'ativas|levanta|{pid}|{q}'); ch = _n('levanta_vai', g) / (2 if c['outro'] else 1)
    ok = rs.random() * 100 < ch
    return [_volta_junta(E, dict(tipo='vai', de=pid, quem=q, ok=ok, dia=_dia(E) + rs.randint(1, 3)))], [f"{_nome(E, pid)} agradece, e já está na porta."]


def _soma_fala(E, pid, ouvinte):
    a = _marca(E['gente'][pid]); P = []
    m = a.get('mesa')
    if m and m.get('o') == ouvinte and _agora(E) - m.get('agora', 0) <= 1: P.append((m['mais'], 'a obra na mesa'))
    mn = a.get('menor')
    if mn and mn.get('o') == ouvinte and mn.get('ate', 0) >= _agora(E): P.append((mn['g'], 'depois do não, o pedido é pequeno'))
    if (a.get('calou') or {}).get(ouvinte) == _dia(E): P.append((-2, 'quem falou primeiro foi você'))
    return P


def p_fala_recusa(E, pid, ouvinte, caminho, jeito):
    ate = (_marca(E['gente'].get(pid)).get('porta') or {}).get(ouvinte, 0) if ouvinte else 0
    return f"{_nome(E, ouvinte)} não ouve pedido seu até o Dia {ate}: você saiu pela porta" if ate >= _dia(E) else None


def p_fala_conta(E, pid, ouvinte, degrau, jeito):
    if not ouvinte: return []
    P = _soma_fala(E, pid, ouvinte)
    if not P: return []
    s = sum(n for n, _ in P); s2 = max(-TM.TETO_PEDIDO, min(TM.TETO_PEDIDO, s))
    if s2 != s: return [(s2, 'o que foi preparado (no teto)')]
    return P


def p_fala_depois(E, pid, ouvinte, ganhou, jeito):
    if not ouvinte or pid not in E['gente']: return []
    a = _minha(E, pid); L = []; mudou = False
    m = a.get('mesa')
    if m and m.get('o') == ouvinte:
        it = E['itens']['itens'].get(m['iid']); a.pop('mesa'); mudou = True
        L.append(f"Se for com um preço, o preço que {_nome(E, ouvinte)} pede é {it['nome'] if it else 'a peça'}.")
    mn = a.get('menor')
    if mn and mn.get('o') == ouvinte: a.pop('menor'); mudou = True
    if ganhou and 'testemunha' in (E['gente'][pid].get('habilidades') or {}): a['sim'] = dict({k: d for k, d in (a.get('sim') or {}).items() if d == _dia(E)}, **{ouvinte: _dia(E)}); mudou = True
    P = (E.get('turno') or {}).get('perguntas') or []
    if ganhou and P and 'levanta_vai' in (E['gente'][pid].get('habilidades') or {}):      # o "com um preço" que abriu pergunta: enquanto ela está aberta, dá para se levantar
        t = str(P[-1].get('texto', ''))
        if t.startswith(f"{_nome(E, ouvinte)} aceita o pedido (") and t.endswith('com um preço: qual?'): a['preco'] = dict(o=ouvinte, p=t); mudou = True
    if mudou: _E().aplica(E, 'habilidade', _A().grava_ef(pid, a), quem=[pid], texto='o que a conversa deixou')
    return L




def p_morte(E, pid):
    x = _oc(E).get('ativas/chao') or {}
    mortas = {k: None for k, d in x.items() if d.get('t') == 'testemunha' and d.get('quem') == pid}
    if not mortas: return []
    _E().aplica(E, 'habilidade', _A().chao_ef(E, mortas), texto='uma testemunha morreu')
    if any(x[k].get('de') == _E().eu(E) for k in mortas): _A()._recado(E, [f'{_nome(E, pid)} morreu, e com a testemunha foi-se quem segurava o combinado.'])
    return []


# ============================================================ O MUNDO USA ============================================================
def _cumpre(E, x, L):
    """uma pendência de ativas/volta: (efeitos, linhas na mesa)"""
    pid = x.get('de') or x.get('quem'); eu = _E().eu(E); ef = []
    if x['tipo'] == 'mato':
        lid = x['lid']; falta = x['n']; fech = {}; cabe = x.get('vale', 0) / 2      # nunca mais do que metade do que a peça valia (uma unidade, sempre)
        for campo, d in _estragos(E, lid, x.get('cat', 1)):
            if falta <= 0: break
            if d is None: fech[campo] = None; falta -= 1; continue
            k = campo.partition('.')[2]; v = max(1, _preco_perto(E, lid, k)); q = min(falta, 1 if d == 'raiz' else d, max(int(cabe / v), 0 if ef else 1))
            if q < 1: continue
            if d == 'raiz': ef.append(['lugar', lid, 'veios_teto.' + k, 'poe', 1])
            ef.append(['lugar', lid, campo, 'soma', q]); falta -= q; cabe -= q * v
        if fech: ef += _A().chao_ef(E, fech)
        k = None if ef else _paga_bem(E, lid, x.get('cat', 1)); p = E['gente'].get(pid) or {}
        if ef:
            if pid == eu: L.append(f"O mato {_em(E, lid)} se refez um pouco, onde ficou {x['peca']}.")
        elif k and p.get('estado') == 'vivo':      # a matéria sai do ermo agora, e espera por ele no chão se ele não está lá
            n = max(1, min(x['n'], int(_veios(E, lid)[k]), int(x.get('vale', 0) / 2 / max(1, _preco_perto(E, lid, k)))))
            ef.append(_tira_do_veio(E, lid, k, n)); reg = dict(t='paga', de=pid, dia=_dia(E), ate=_dia(E) + 3650, bem=k, n=n, peca=x['peca'])
            if _E().onde(E, pid) == lid: ef += _recebe_paga(E, pid, reg); fim = f"há agora {n} de {_nome_veio(E, p, k)}"
            else: ef += _A().chao_ef(E, {f"{lid}@paga@{x['dia']}": reg}); fim = f"o mato deixou {n} de {_nome_veio(E, p, k)}: espera pela sua próxima ida ao ermo"
            if pid == eu: L.append(f"Na raiz onde ficou {x['peca']}, {_em(E, lid)}, {fim}.")
        elif p.get('estado') == 'vivo': ef.append(_volta_junta(E, dict(x, dia=_dia(E) + 7)))      # nada a refazer nem a dar hoje: o mato responde depois
    elif x['tipo'] == 'veio':
        lid = x['lid']; V = (E['lugares'].get(lid) or {}).get('veios') or {}; k = x.get('veio') or next((k for k in V if V[k] >= 1), None)
        if k and V.get(k, 0) >= 1:
            n = min(2, V[k]); ef.append(['lugar', lid, f'veios.{k}', 'soma', -n])
            if pid == eu: L.append(f"O veio que você disse ao bando foi cavado: {n:g} a menos de {_nome_veio(E, E['gente'][pid], k)}, {_em(E, lid)}.")
        ch = f'{lid}@tapado@{_veio_chave(k)}'
        if k and ch in (_oc(E).get('ativas/chao') or {}): ef += _A().chao_ef(E, {ch: None})
    elif x['tipo'] == 'estrada':
        est = x['est']; cand = sorted(k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and not q.get('jogador') and q.get('moedas', 0) >= 2 and q.get('lugar') in ((E['lugares'].get(est) or {}).get('ponta') or ()))      # quem faz aquela estrada mora numa das pontas
        if cand:
            k = _E().sorte(E, f"ativas|estrada|{est}|{x['dia']}").choice(cand); n = E['gente'][k]['moedas'] // 2
            ef += [['pessoa', k, 'moedas', 'soma', -n], ['estoque', est, 'prata', 'soma', n]]
            if pid == eu: L.append(f"Na estrada {E['lugares'][est].get('nome', est)}, {_nome(E, k)} perdeu metade da bolsa a quem vinha atrás de outro.")
            _nota(E, f"troca_rastro: {_nome(E, k)} perdeu meia bolsa na estrada que era de {_nome(E, pid)}.")
    elif x['tipo'] == 'vai':
        q = x['quem']
        if pid in E['gente'] and q in E['gente'] and E['gente'][q].get('estado') == 'vivo':
            if x['ok']:
                if pid == eu: L.append(f"{_nome(E, q)} veio atrás: aceita o que ficou na mesa, por metade.")
                _nota(E, f"levanta_vai: {_nome(E, q)} aceita por metade do preço o que {_nome(E, pid)} recusou.")
            else:
                a = _minha(E, pid); a.setdefault('porta', {})[q] = _dia(E) + 30; ef += _A().grava_ef(pid, a)
                if pid == eu: L.append(f"{_nome(E, q)} não veio. Aquela porta fica fechada por um tempo.")
    elif x['tipo'] == 'boca':
        q = x['quem']
        if q in E['gente'] and E['gente'][q].get('estado') == 'vivo' and _E().sorte(E, f"ativas|boca|{q}|{x['dia']}").random() < 1 / 6:
            import noticias
            ef += noticias.nova(E, E['gente'][q]['lugar'], f"dizem que {_nome(E, pid)} contou: {x['dito']}")
    return ef, []


def _preco_perto(E, lid, k):
    """o que uma unidade vale no povoado mais perto do ermo (1, se ninguém a compra)"""
    import mercado
    mm = _mod('materiais_mundo')
    for v in [lid] + _ate_passos(E, lid, 2):
        if not _povoado(E, v): continue
        try: return (mm.preco_un(E, v, k) if ':' not in k else mercado.preco(E, v, k)) or 1
        except (KeyError, SystemExit): continue
    return 1


def _recebe_paga(E, pid, d):
    mm = _mod('materiais_mundo')
    return [['pessoa', pid, f"carga.{_na_carga(d['bem'])}", 'soma', d['n']]] + (mm._cru_ef(E, pid, d['bem'], d['n']) if mm and ':' not in d['bem'] else [])


def _caminho_de(E, k):
    import talento
    p = E['gente'][k]
    return max((talento.mao_no(p, c), c) for c in ('coleta', 'caça', 'forja', 'comércio'))


def _rival_usa(E, L):
    """de 7 em 7 dias, até 3 pessoas: tapam um veio ou põem uma ceva no ermo vizinho, com o que sabem (da_gente)"""
    A = _A(); rs = _E().sorte(E, 'ativas|mundo'); feitos = 0; muda = {}; desc = dict(_oc(E).get('ativas/descanso') or {})
    cand = [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and not _E().fora(E, k)]
    rs.shuffle(cand)
    for k in cand:
        if feitos >= 3: break
        sabe = A.da_gente(E, k)
        if not ('tapa_boca' in sabe or 'ceva' in sabe): continue
        ermos = [v for v in (E['lugares'].get(E['gente'][k]['lugar']) or {}).get('vizinhos') or [] if v in E['lugares'] and E['lugares'][v].get('tipo') == 'ermo']
        for v in sorted(ermos):
            chao = {**(_oc(E).get('ativas/chao') or {}), **muda}; livre = lambda t, x: (chao.get(f'{v}@{t}@{x}') or {}).get('ate', -1) < _dia(E)      # o que já tem marca viva, de quem for, não se toma
            nomes = sorted(x for x in _veios(E, v) if ':' not in x and livre('tapado', x) and livre('fechada', x) and desc.get(f'{v}@{x}', -1) < _dia(E))      # o rival só tapa veio de nome, e o que esteve tapado descansa o dobro do tempo
            if 'tapa_boca' in sabe and nomes:
                veio = nomes[0]; n = _n('tapa_boca', sabe['tapa_boca']); muda[f'{v}@tapado@{veio}'] = dict(t='tapado', de=k, dia=_dia(E), ate=_dia(E) + n); desc[f'{v}@{veio}'] = _dia(E) + 3 * n; feitos += 1; break
            esps = [x for x in sorted(_bichos(E, v)) if livre('ceva', x)]
            if 'ceva' in sabe and esps:
                muda[f'{v}@ceva@{esps[0]}'] = dict(t='ceva', de=k, dia=_dia(E), ate=_dia(E) + _n('ceva', sabe['ceva'])); feitos += 1; break
    return A.chao_ef(E, muda) + [['mundo', 'oculto', 'ativas/descanso', 'poe', {x: d for x, d in desc.items() if d >= _dia(E)}]] if muda else []


def _arrancam(E, L):
    """de 7 em 7 dias, na estrada que tem bando, os marcos podem ser arrancados (1 em 20): quem vive de estrada escura não os quer"""
    ef = []; m = dict(_oc(E).get('ativas/marcos') or {})
    for est, de in sorted(m.items()):
        if (E['lugares'].get(est) or {}).get('bando', 0) < 1 or _E().sorte(E, f'ativas|arranca|{est}').random() >= 1 / 20: continue
        ef.append(['lugar', est, 'marcos', 'poe', None])
        if de == _E().eu(E): L.append(f"Arrancaram os seus marcos {_em(E, est)}.")
    fora = {x[1] for x in ef}
    return ef + [['mundo', 'oculto', 'ativas/marcos', 'poe', {e: d for e, d in m.items() if e not in fora} or None]] if ef else []


def _acham(E, L):
    """de 7 em 7 dias, cada tampa pode ser achada (1 em 10; 1 em 5 com coletor de mão 4 por perto): quem acha abre, tira 1, e se era do jogador a conta corre com o nome dele"""
    import talento
    ef = []; eu = _E().eu(E)
    for ch, d in sorted((_oc(E).get('ativas/chao') or {}).items()):
        if d.get('t') != 'tapado' or d.get('dia', 0) >= _dia(E) or d.get('ate', 0) < _dia(E): continue
        lid, _, k = ch.split('@', 2); perto = set((E['lugares'].get(lid) or {}).get('vizinhos') or [])
        bom = any(q.get('lugar') in perto and q.get('estado') == 'vivo' and i != d.get('de') and not q.get('jogador') and talento.mao_no(q, 'coleta') >= 4 for i, q in E['gente'].items())
        if _E().sorte(E, f'ativas|acha|{ch}').random() >= (1 / 5 if bom else 1 / 10): continue
        ef += _A().chao_ef(E, {ch: None}, ef); n = min(1, int(_veios(E, lid).get(k, 0)))
        if n: ef.append(_tira_do_veio(E, lid, k, n))
        if d.get('de') == eu and eu:
            import noticias
            ef += noticias.nova(E, lid, f"acharam um veio tapado {_em(E, lid)}, e dizem que a mão era de {_nome(E, eu)}", ja=ef)
            L.append(f"Acharam a sua tampa {_em(E, lid)}: abriram" + (f" e tiraram {n} de {_nome_veio(E, E['gente'][eu], k)}" if n else '') + '. O veio está à vista de todos.')
    return ef


_ACABOU = dict(tapado='A sua tampa {em} cedeu: o veio está à vista de todos.', ceva='A sua ceva {em} acabou sem que ninguém voltasse a ela.', fechada='A boca que veio abaixo {em} dá passagem de novo.',
               conhecido='O acerto com o bando da estrada {nome} acabou: o pedágio volta ao preço.', testemunha='O combinado diante de testemunha {em} já não tem quem o segure.')


def _faltou(E, L):
    """a promessa empenhada diante de testemunha que venceu sem se cumprir pesa outra vez em quem a ouviu"""
    import catalogo
    for ch, d in sorted((_oc(E).get('ativas/chao') or {}).items()):
        pn = d.get('deve'); pid, q = d.get('de'), d.get('com')
        if d.get('t') != 'testemunha' or not pn or pn['ate'] >= _dia(E): continue
        ef = _A().chao_ef(E, {ch: {k: v for k, v in d.items() if k != 'deve'}}); p = E['gente'].get(pid) or {}
        cumpriu = ((p.get('marca') or {}).get('palavra') or {}).get(q, -1) >= d['dia']
        if not cumpriu and p.get('estado') == 'vivo' and (E['gente'].get(q) or {}).get('estado') == 'vivo':
            n = -catalogo._palavra(p)[1]
            if n > 0:
                ef += _lembra(E, q, pid, f"faltou diante de testemunha: {pn['o_que']}", -min(5, n))
                if p.get('jogador'): L.append(f"{_nome(E, d['quem'])} ouviu a promessa a {_nome(E, q)}, e ela venceu sem se cumprir: pesa em dobro.")
        _E().aplica(E, 'variedade', ef, texto='o combinado diante de testemunha vence')


def _vencidas(E, L):
    """o que o tempo tirou do chão; o que era do jogador se diz"""
    out = {}; eu = _E().eu(E)
    for ch, d in sorted((_oc(E).get('ativas/chao') or {}).items()):
        if d.get('ate', 0) >= _dia(E): continue
        out[ch] = None; lid = ch.split('@', 2)[0]
        if eu and d.get('de') == eu and d.get('t') in _ACABOU and lid in E['lugares']: L.append(_ACABOU[d['t']].format(em=_em(E, lid), nome=_lugar(E, lid)))
    return out


def _rival_quebra(E, L):
    """o rival que compra a melhor peça dele à venda e a quebra: a cada 91 dias, nunca no ano do quebrador da 16; a bolsa dele paga a loja"""
    ano = (_dia(E) - 1) // _M().ANO; eu = _E().eu(E)
    if not eu or _oc(E).get('oficina/quebra_ano') == ano: return []
    import talento, tabelas_segredo as S_
    fora = set((getattr(S_, 'ATIVAS', {}) or {}).get('nao_quebram') or ())
    pecas = sorted((x.get('cat', 0), i) for i, x in E['itens']['itens'].items() if x.get('feito_por') == eu and not x.get('dono') and x.get('onde') and not x.get('solto') and x.get('tipo') in ('arma', 'armadura', 'escudo') and i not in fora)
    if not pecas: return []
    cat, iid = pecas[-1]; it = E['itens']['itens'][iid]; lid = it['onde']
    fama = E['gente'][eu].get('fama', 0)
    rivais = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and k not in fora and talento.mao_no(p, 'forja') >= 3 and p.get('fama', 0) <= (fama if isinstance(fama, int) else 0))
    if not rivais: return []
    k = _E().sorte(E, f'ativas|rival|{ano}').choice(rivais)
    preco = max(1, min(E['gente'][k].get('moedas', 0), 10 * (cat + 1)))
    if E['gente'][k].get('moedas', 0) < preco: return []
    import noticias
    ef = [['pessoa', k, 'moedas', 'soma', -preco], ['estoque', lid, 'prata', 'soma', preco], ['item', iid, 'some'], ['mundo', 'oculto', 'oficina/quebra_ano', 'poe', ano]]
    ef += noticias.nova(E, lid, 'venderam a sua melhor, e não se sabe a quem', ja=ef)
    L.append(f"Venderam {it['nome']}, e não se sabe a quem.")
    return ef


def vira(E):
    """uma vez por dia (ativas.virada): cumpre o que ficou marcado, limpa o que venceu, a crua vence, o mundo usa. -> linhas para o jogador"""
    if not G.vale(E): return []
    hoje = _dia(E); L = []; est = _E(); _devo_vira(E, L); _faltou(E, L); velhas = _vencidas(E, L)      # antes de qualquer outra coisa mexer no chão
    fila = list(_oc(E).get('ativas/volta') or [])
    vence = [x for x in fila if x.get('dia', 0) <= hoje]
    if vence:
        est.aplica(E, 'variedade', [['mundo', 'oculto', 'ativas/volta', 'poe', [x for x in fila if x.get('dia', 0) > hoje] or None]], texto='o que estava marcado chega')
        for x in vence:
            ef, _ = _cumpre(E, x, L)
            if ef: est.aplica(E, 'variedade', ef, texto='o que estava marcado chega')
    ef = []
    if velhas: ef += _A().chao_ef(E, velhas)
    t = _oc(E).get('ativas/tosa')
    if t:
        novo = {k: [d for d in v if hoje - d < 28] for k, v in t.items()}; novo = {k: v for k, v in novo.items() if v}
        if novo != t: ef.append(['mundo', 'oculto', 'ativas/tosa', 'poe', novo or None])
    if ef: est.aplica(E, 'variedade', ef, texto='o mato apaga o que venceu')
    import materiais
    for key, reg in list(_oc(E).items()):
        if not key.startswith('peca/') or not isinstance(reg, dict) or not reg.get('crua'): continue
        iid = key[5:]; it = E['itens']['itens'].get(iid)
        if it and reg['crua'].get('ate', hoje) < hoje:
            feitos = _o_que_faltava(E, iid, it.get('dono'), [materiais.pe(iid, 'crua', None)], 'variedade', f"{it['nome']} deixa de esperar")
            if it.get('dono'):
                if it['dono'] == est.eu(E): L.append(f"{it['nome']} cansou de esperar: {' e '.join(feitos) or 'fica como está'}.")
    for pid, p in list(E['gente'].items()):
        a = _marca(p)
        n = (p.get('marca') or {}).get('arrancou') or 0
        if p.get('jogador') and n > a.get('arr_n', 0):      # arrancou desde a última virada: fica anotado o dia (a porta da gente do mato)
            b = _minha(E, pid); b.update(arr_n=n, arr_dia=hoje)
            est.aplica(E, 'variedade', _A().grava_ef(pid, b), quem=[pid], texto='o mato lembra do que se arrancou'); a = _marca(E['gente'][pid])
        br = a.get('brasa')
        if isinstance(br, dict) and br.get('atv') and br.get('fogo') not in ('velho', 'fera') and p.get('estado') == 'vivo':
            b = _minha(E, pid)
            if br.get('ate', 0) < hoje: b.pop('brasa'); ef_ = []
            elif _carga(p, 'carvão') >= 1: ef_ = [_gasta_carga(pid, 'carvão', 1)]
            else: b.pop('brasa'); ef_ = []
            morreu = 'brasa' not in b
            if morreu and p.get('jogador'): L.append('A brasa da panela morreu.')
            if ef_ or morreu: est.aplica(E, 'variedade', ef_ + (_A().grava_ef(pid, b) if morreu else []), quem=[pid], texto='o fogo da panela come')
    if hoje % 7 == 0:
        ef = _acham(E, L) + _arrancam(E, L)
        if ef: est.aplica(E, 'variedade', ef, texto='uma tampa é achada')
        ef = _rival_usa(E, L)
        if ef: est.aplica(E, 'variedade', ef, texto='o mato tem outras mãos')
    base = _oc(E).get('entrada/ativas')
    if base is not None and hoje > base and (hoje - base) % TM.QUEBRA_A_CADA == 0:
        ef = _rival_quebra(E, L)
        if ef: est.aplica(E, 'variedade', ef, texto='uma peça muda de mão')
    return L


def mesa_(E):
    eu = _E().eu(E)
    if not eu: return []
    a = _marca(E['gente'][eu]); P = []
    for i, x in E['itens']['itens'].items():
        r = _oc(E).get(f'peca/{i}') or {}
        if r.get('crua') and x.get('dono') == eu: P.append(f"{x['nome']} crua, até o Dia {r['crua']['ate']}")
    return P


def voce_(E, p):
    a = _marca(p); L = []
    if _resps(a): L.append('Sabe calar: ' + ', '.join(_nome_coisa(k) for k in _resps(a)))
    mao = [k for k, ate in ((a.get('paginas') or {}).get('mao') or {}).items() if ate >= _dia(E) and k in E['gente']]
    if mao: L.append('Conhece a mão de: ' + ', '.join(E['gente'][k]['nome'] for k in mao))
    return L


GESTOS = {
    'quebra_ler': (_c_quebra, _f_quebra), 'forja_contra': (_c_contra, _f_contra), 'ouve_ferro': (_c_ouve, _f_ouve), 'muda_forma': (_c_muda, _f_muda), 'nasce_cru': (_c_cru, _f_cru), 'leva_brasa': (_c_panela, _f_panela),
    'bate_escuta': (_c_bate, _f_bate), 'arranca_uma': (_c_arranca, _f_arranca), 'tapa_boca': (_c_tapa, _f_tapa), 'le_agua': (_c_agua, _f_agua), 'segue_cava': (_c_segue, _f_segue), 'ceva': (_c_ceva, _f_ceva), 'tira_vivo': (_c_tira, _f_tira), 'paga_mato': (_c_paga, _f_paga),
    'diz_errado': (_c_diz, _f_diz), 'espera_curva': (_c_curva, _f_curva), 'dois_fogos': (_c_fogos, _f_fogos), 'troca_rastro': (_c_rastro, _f_rastro), 'paga_noticia': (_c_noticia, _f_noticia), 'crava_marco': (_c_marcos, _f_marcos),
    'cala_espera': (_c_cala, _f_cala), 'verdade_troca': (_c_verdade, _f_verdade), 'poe_obra': (_c_mesa, _f_mesa), 'testemunha': (_c_testemunha, _f_testemunha), 'pede_muito': (_c_muito, _f_muito), 'levanta_vai': (_c_levanta, _f_levanta),
}
