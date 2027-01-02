#!/usr/bin/env python3
"""vestes_foco.py — A ETAPA DA VARIEDADE, área 6, parte 2: o FOCO (a hora e as linhas), a FERRAMENTA na bancada e o QUE DEIXA ATRAVESSAR. Tabelas: tabelas_vestes_foco.py. Prova: provas_vestes_foco.py.
Módulo sem `main`: vestes.py o importa no topo e chama. Não importar vestes no topo (círculo)."""
import functools, math, sys
import ganchos as G
import tabelas as T
import tabelas_vestes_foco as TF

VERBOS = TF.VERBOS
SEM_FIM = 10 ** 6


def _V(): import vestes; return vestes
def _L(): import luta; return luta
def _M(): import magia; return magia
def _TM(): import tabelas_magia; return tabelas_magia
def _es(): import essencias; return essencias
def _est(): import estado; return estado
def _X(): import materiais_defeito; return materiais_defeito
def _A(): import materiais; return materiais


_T7 = []


def _t7(nome, meu):
    """a tabela da área 7, se ela existe. O import que falha é caro e a luta pergunta a cada feitiço: tenta uma vez só"""
    if not _T7:
        try: import tabelas_elementos as X
        except ModuleNotFoundError as e:
            if e.name != 'tabelas_elementos': raise
            X = None
        _T7.append(X)
    return meu if _T7[0] is None else getattr(_T7[0], nome, meu)


@functools.lru_cache(None)
def ess_do_feitico(k):
    """as essências do feitiço (para o foco): da área 7 se ela existe"""
    d = _t7('ESS_FEITICOS', TF.FEITICO_ESS_LOCAL)      # {essência: feitiços}; a FEITICO_ESS dela é o avesso {feitiço: essência}, e só serve aos feitiços novos, que se registram lá
    r = tuple(e for e, nomes in d.items() if k in (nomes.split() if isinstance(nomes, str) else nomes))
    return r or tuple(x for x in (_t7('FEITICO_ESS', {}).get(k),) if x)


def de_fogo(k): return 'fogo' in ess_do_feitico(k) or (_TM().FEITICOS.get(k) or {}).get('elem') == 'fogo'


def pao(k):
    sem = _t7('SEM', None)
    return k in (TF.PAO_LOCAL if sem is None else tuple(sem) + ('unha-da-noite',))


# ====================================================================================================== O FOCO: a leitura
def _focos(S, f):
    """as essências do foco na mão. A luta vai sempre junto: antes da 1ª rodada a ficha ainda não tem f['ess'], e quem lê a ficha sozinha não vê o foco"""
    return [x[0] for x in (_V()._ess(S, f).get('foco') or ())]
def _tem_foco(S): return any(_focos(S, f) for f in S['L'])


def lin(S, f, e, alvo=None, resposta=True):
    """o nível que VALE na linha do foco: o de vestes.nivel, descendo até um nível que o código faz (o que não tem linha fala no de baixo)"""
    if e not in _focos(S, f): return 0
    n = _V().nivel(S, f, 'foco', e, alvo=alvo, resposta=resposta)
    if n == 3 and (e == 'passagem' or e == 'raio' and not f.get('vs_tempestade')): n = 2      # a lei que na luta não pode falar (o caminho é do mundo; a tempestade já se foi, ou nunca se guardou) devolve a voz
    while n > 0 and n not in TF.FOCO[e]: n -= 1
    return n


def firme(S, f, alvo):
    """a Firmeza de tudo o que é do foco: a conta de vestes.firmeza_x com a CATEGORIA do foco que está na mão"""
    return _V().firmeza_x(S, f, _chave_foco(S, f), alvo)


def chance(S, f, alvo):
    """a fração das vezes em que pega (a mesma conta do dado). Não rola nem escreve"""
    return _V().chance_2d20(2 + 4 * int(S['itens'][_chave_foco(S, f)].get('cat', 0)), _M().firmeza(S, alvo))


def _chave_foco(S, f): k = f.get('foco'); return k if isinstance(k, str) and k in S['itens'] else None


def custa(S, f, e):
    """o `custa` do FOCO vale (mesmo sem usar) quando a essência vem de parte de chefe (não dada) ou de núcleo no próprio foco; a matéria de nome comum cobra o defeito DELA (materiais_defeito)"""
    if e not in _focos(S, f): return False
    k = _chave_foco(S, f); it = S['itens'].get(k) if k else None
    if not it or it.get('gasto') or (it.get('dur') or [1])[0] <= 0: return False
    import tabelas_materiais as TMat
    m = TMat.MATERIAL.get(it.get('materia_de'))
    if m and m.get('de') == 'chefe' and not it.get('dada') and m.get('essencia') == e: return bool(_A().dose(it))
    return _es()._nucleo(it) == e


def cobra(S, f, e, o_que, q, diz):
    """o defeito do foco, cobrado e dito com o número; na luta vai para f['mat_conta'] (a volta põe na conta do mundo)"""
    k = _chave_foco(S, f)
    if not k or q <= 0: return
    it = S['itens'][k]; X = _X(); n = it.get('materia_de')
    _L().diz(S, f"    o foco de {f['nome']} cobra: {diz}")
    if n in X.MAT: X.sofreu(S, f, n, o_que, q, k, True)
    else: X.tirou(S, f, k, o_que, q, True)


def _q(S, a):
    """o lutador dito por um verbo: o próprio dict ou o nome"""
    if isinstance(a, dict): return a
    return _L().por_nome(S, a) if a else None


def _escuro(S): return bool(S.get('masmorra') or 'escuro' in S['tempo'])


def _hora_de(S, f, e):
    """('boa'|'má'|'', frase) da essência e, agora. Condição sem dado é falsa, nunca exceção"""
    L = _L(); M = _M(); h = TF.HORA.get(e)
    if not h: return '', ''
    T_ = S['tempo']; pe = L.de_pe(S); perto = [o for o in pe if o is not f and L.dist(f, o) <= 6]; inim = L.inimigos(S, f); noite = _escuro(S) or bool(f.get('vs_noite'))
    meus = [o for o in pe if o['lado'] == f['lado'] and o is not f]
    def re_(o, k): import reacoes; return reacoes.esta(S, o, k)
    boa = ma = False
    if e == 'fogo': boa = any(re_(o, 'fogo') for o in perto + [f]); ma = 'chuva' in T_ or re_(f, 'encharcado')
    elif e == 'gelo': boa = 'neve' in T_ or any(re_(o, 'encharcado') for o in perto); ma = 'calor' in T_ or any(re_(o, 'fogo') for o in perto + [f] if L.dist(f, o) <= 2)
    elif e == 'raio': boa = 'chuva' in T_ or any(re_(o, 'encharcado') for o in perto); ma = bool(S.get('masmorra'))
    elif e == 'terra': boa = f.get('vs_x') == f['x'] and f.get('vs_x0', f['x']) == f['x']; ma = 'água' in T_
    elif e == 'vento': boa = 'vento' in T_; ma = bool(S.get('masmorra'))
    elif e == 'peso': boa = any('voa' in (o.get('tracos') or ()) or any(p.get('material') == 'placa' for p in (o.get('partes') or {}).values()) for o in perto); ma = f['fol'] * 2 <= f['folmax']
    elif e == 'água': boa = 'chuva' in T_ or 'água' in T_ or 'lama' in T_ or any(re_(o, 'fogo') for o in perto); ma = 'calor' in T_
    elif e == 'sal': boa = any(M.sem_vida(o) or o['feridas'] for o in perto + [f]); ma = re_(f, 'encharcado')
    elif e == 'luz': boa = noite; ma = 'neblina' in T_
    elif e == 'sombra': boa = noite; ma = not noite and 'neblina' not in T_ and not S.get('masmorra')
    elif e == 'som': boa = len([o for o in inim if not M.sem_vida(o)]) >= 3; ma = re_(f, 'calado')
    elif e == 'vida': boa = any(o['pv'] * 2 < o['pvmax'] for o in meus); ma = re_(f, 'fogo')
    elif e == 'podridão': boa = any(o['estado'] == 'morto' for o in S['L']); ma = bool(f.get('vs_bento'))
    elif e == 'passagem': boa = len([o for o in inim if L.dist(f, o) <= 1]) >= 2; ma = re_(f, 'preso') or re_(f, 'ancorado')
    elif e == 'espinho': boa = any(L.dist(a, b) <= 1 for i, a in enumerate(inim) for b in inim[i + 1:]); ma = not any(L.dist(f, o) <= 2 for o in perto)
    elif e == 'vazio': boa = bool(S.get('campo')) or any(o.get('canaliza') for o in pe); ma = bool((f.get('est') or {}).get('bencao'))
    elif e == 'elo': boa = len([o for o in meus if L.dist(f, o) <= 3]) >= 2; ma = not meus
    elif e == 'veneno': boa = any(o.get('veneno') for o in perto); ma = bool(perto) and all(M.sem_vida(o) for o in perto)
    elif e == 'fome': boa = any((o.get('est') or {}).get('bencao') or (o.get('est') or {}).get('guarda') for o in inim); ma = False
    elif e == 'mente': boa = any(o.get('moral') in ('medo', 'quebrado', 'abalado') or re_(o, 'confuso') for o in perto); ma = bool(perto) and all(o.get('bicho') or M.sem_vida(o) for o in perto)
    if ma: return 'má', h[1]                     # má vence boa
    return ('boa', h[0]) if boa else ('', '')


def hora(S, f):
    """(essência, 'boa'|'má'|'', a frase) da primeira essência do foco que está no nível da hora, ou None. Não escreve nada"""
    for e in _focos(S, f):
        if TF.HORA.get(e) and lin(S, f, e, resposta=False) == 1: return (e, *_hora_de(S, f, e))
    return None


def mana(S, f):
    """{feitiço: Mana a menos} que o foco dá agora: 1; 2 na hora boa; nada na má. Não escreve. O pão paga pela hora do foco, qualquer que seja. `custo` segura o mínimo de 1 e o truque"""
    out = {}; sorte = custa(S, f, 'sorte') and not f.get('vs_sortec')
    for e in _focos(S, f):
        if not TF.HORA.get(e) or lin(S, f, e, resposta=False) != 1: continue
        h = _hora_de(S, f, e)[0]; d = 0 if h == 'má' else 2 if h == 'boa' else 1
        if e in TF.HORA_CURTA: d = 0 if f.get('vs_hora_gasta') else max(0, d - 1)      # (medida) o que mais se lança paga menos desconto, e uma vez por luta
        if d:
            for k in f.get('feiticos') or ():
                if (q := d if e in ess_do_feitico(k) else 0 if not pao(k) or e in TF.SEM_PAO else d if e in TF.HORA_CURTA else d - 1) > 0: out[k] = max(out.get(k, 0), q)      # (medida, com a área 7: +7 a +9 no Incomum, teto 3) a seta custa 2: o pão só desconta na hora boa, e 1
    if sorte:                                    # o custa da sorte: o primeiro feitiço da luta custa 1 a mais
        for k in f.get('feiticos') or (): out[k] = out.get(k, 0) - 1
    if (k := f.get('vs_aprendido')): out[k] = out.get(k, 0) - 1      # mente 3: o que se aprendeu olhando custa 1 a mais
    return out


def poe_mana(S, f):
    """f['vs_mana'] refeito dos livros dos donos (a lenha: f['fogd']; o foco: f['vs_hora']): quem não tem foco de essência nem ganha o campo"""
    novo = mana(S, f)
    if not novo and not f.get('vs_hora'): return
    f['vs_hora'] = novo; m = {}
    for campo in ('fogd', 'vs_hora'):
        for k, d in (f.get(campo) or {}).items(): m[k] = m.get(k, 0) + d
    f['vs_mana'] = {k: d for k, d in m.items() if d}


# ====================================================================================================== O FOCO: as contas do lançar
def solta(S, f, x):
    """o feitiço que saiu do ar (suspenso, guardado, engolido, a segunda vez): sem Mana (o motor tira f['uni_boca']). O alvo que caiu: some, com a linha que o diz"""
    L = _L(); M = _M(); k = x['k']; alvo = x.get('alvo')
    a = L.por_nome(S, alvo) if alvo else None
    if alvo and (a is None or a['estado'] == 'morto' or a['estado'] != 'pe' and (_TM().FEITICOS.get(k) or {}).get('tipo') not in ('cura', 'volta')):
        L.diz(S, f"  o feitiço {M.nome(k)} de {f['nome']} se perde: {alvo} não está mais de pé"); return False
    f['vs_soltando'] = True; antes = f.get('uni_boca'); f['uni_boca'] = k
    try: M.lanca(S, f, k, alvo, casa=x.get('casa'))
    finally:
        f.pop('vs_soltando', None); f.pop('uni_boca', None)
        if antes: f['uni_boca'] = antes
    return True


def _custo(f, k): return _M().custo(f, k)


def antes(S, f, txt):
    """`suspender`, `arriscar` e `poupar em A, B`: ditos antes, sem ação, valem para o próximo feitiço do mesmo turno. None: não é nosso (o motor responde)"""
    p = txt.strip().split(' ', 1); v = p[0].lower(); resto = p[1] if len(p) > 1 else ''
    if v == 'suspender' and lin(S, f, 'gelo') < 2: return None
    if v == 'poupar' and lin(S, f, 'fogo') < 3: return None
    if v == 'arriscar' and 'sorte' not in _focos(S, f): return None
    if v not in ('suspender', 'arriscar', 'poupar'): return None
    if v != 'poupar' and resto: _V().sobrou(resto)
    d = dict(v=v, t=f['turnos_n'] + 1)
    if v == 'poupar':
        L_ = [o for _, o in _V().nomes_ditos(S, resto)]
        if not L_ or any(x is None for x in L_): sys.exit('poupar em quem? (`poupar em NOME, NOME`, com nomes que estão na luta). Nada mudou.')
        d['nomes'] = [x['nome'] for x in L_]
    f['vs_pre'] = d
    _L().diz(S, f"  {f['nome']} " + dict(suspender='vai segurar o próximo feitiço no ar (o que tem alvo)', arriscar='arrisca o próximo feitiço: metade das vezes dobra, metade falha e a Mana se vai',
                                         poupar=f"manda o fogo poupar {', '.join(d.get('nomes', []))}")[v])
    return ''


def _pre(f, v): d = f.get('vs_pre'); return d if d and d['v'] == v and f['turnos_n'] <= d['t'] else None


def _zona(S, tipo, casa, r=None): return next((z for z in S.get('vs_lugar') or () if z[0] == tipo and abs(z[1] - casa) <= z[2] and (S['r'] if r is None else r) <= z[3] and _zona_viva(S, z)), None)


def _zona_viva(S, z):
    """a zona ainda vale? O sal, enquanto o dono não sai da casa; a cerca, enquanto o foco que a abriu está inteiro na mão dele; todas, enquanto ele está de pé. Não escreve (quem diz que caiu é o `fecha`)"""
    d = _L().por_nome(S, z[4])
    if not d or d['estado'] != 'pe': return False
    if z[0] == 'cerca': k = _chave_foco(S, d); return k is not None and k == (z[5] if len(z) > 5 else k) and S['itens'][k]['dur'][0] > 0
    return d['x'] == z[1] if z[0] == 'sal' else True


def _recusa_lugar(S, f, k, ordem=False):
    """o porquê de o feitiço k não sair daqui com este foco, ou None. Não escreve. ordem=True: a pergunta de quem escreve a ordem ANTES do turno: a rodada é a em que ele vai agir, a corrida deste turno ainda não houve, e o que o foco
    cobra só se diz a quem o conhece (sem isso, um porquê só)"""
    TM = _TM().FEITICOS.get(k) or {}; t = TM.get('tipo'); r = S['r'] + (0 if not ordem or f['nome'] in S['fila'] else 1)
    for tp, diz in (('silêncio', 'ali nenhuma palavra sai'), ('vazio', 'ali nada se lança')):
        if _zona(S, tp, f['x'], r): return diz
    if t in ('salto', 'chamar', 'ermo') and _zona(S, 'sal', f['x'], r): return 'ali nada salta nem é chamado'
    q = next((x for x in (('terra', t == 'salto', 'o foco de terra não deixa saltar'), ('peso', not ordem and abs(f['x'] - f.get('vs_x0', f['x'])) >= 2, 'o foco pesa: quem correu 2 casas não lança'),
                          ('silêncio', k == 'bênção', 'o foco de silêncio não abençoa'), ('vida', TM.get('veneno') or 'podridão' in ess_do_feitico(k), 'o foco de vida não lança o que apodrece ou envenena'),
                          ('vazio', t in ('bencao', 'chamar', 'ermo'), 'o foco de vazio não abençoa nem chama')) if x[1] and custa(S, f, x[0])), None)
    if q: return q[2] if not ordem or _V()._conhece_uso(f, 'foco', q[0]) else 'o foco não deixa este feitiço sair: ?'
    return None


def _nao_sai(S, f, k, alvo, ordem=False):
    """tudo o que o foco e o lugar recusam a este feitiço, numa conta só: a ordem, a tela e a hora de lançar perguntam aqui"""
    if f.get('vs_soltando') or not (S.get('vs_lugar') or _focos(S, f) or f.get('vs_pre') or f.get('vs_aprendido')): return None
    if (pq := _recusa_lugar(S, f, k, ordem)): return pq
    if f.get('vs_aprendido') == k and lin(S, f, 'mente', resposta=False) < 3: return 'o que ele aprendeu olhando mora no foco, e o foco não responde'
    if _pre(f, 'suspender') and lin(S, f, 'gelo') >= 2:
        if alvo is None: return 'só se suspende feitiço com alvo; a Mana fica'
        if f.get('vs_solta') and not ordem: return 'já há um feitiço seu no ar; a Mana fica'
        if f['mana'] < _custo(f, k): return f'Mana que não chega para suspender ({_custo(f, k)})'
    return None


@G.em('luta.feitico_ordem', 42)
def _feitico_ordem(S, f, k, alvo): return _nao_sai(S, f, k, alvo, True)


@G.em('luta.vai_lancar', 42)
def _vai_recusa(S, f, k, alvo):
    """os lugares calados, o custa do foco e o suspender (a Mana se paga aqui e o feitiço espera)"""
    if (pq := _nao_sai(S, f, k, alvo)): return pq
    if not f.get('vs_soltando') and _pre(f, 'suspender') and lin(S, f, 'gelo') >= 2:
        q = _custo(f, k); f['mana'] -= q; f.pop('vs_pre', None); _V().gasta(S, f, 'foco', 'gelo', 2)
        f['vs_solta'] = dict(k=k, alvo=alvo['nome'], quando='turno', r=S['r'])
        return f"o gelo segura o feitiço no ar: {q} de Mana pagos, sai no começo do seu próximo turno"
    return None


@G.em('luta.vai_lancar', 60)
def _vai_arrisca(S, f, k, alvo):
    """arriscar (um dado de 2, uma vez) e o sangue no lugar da Mana: só depois de todos os que podem recusar"""
    if f.get('vs_soltando') or not _focos(S, f): return None
    d = _pre(f, 'arriscar')
    if d and 'sorte' in _focos(S, f):
        f.pop('vs_pre', None)
        q = _custo(f, k)
        if f['mana'] >= q:
            if _L().D.d(2) == 1: f['mana'] -= q; return f'a sorte falhou: {q} de Mana se foram (metade das vezes)'
            f['vs_dobro'] = k
    if lin(S, f, 'sangue') == 1:
        q = _custo(f, k)
        if f['mana'] < q:
            falta = q - f['mana']; pv = max(1, math.ceil(falta * .03 * f['pvmax']))
            if pv < f['pv']:
                f['pv'] -= pv; f['mana'] = q; S['dano_r'] += pv / f['pvmax']; f['vs_sangue_pago'] = f.get('vs_sangue_pago', 0) + pv; _V().voz_diz(S, f, 'foco', 'sangue', 1)
                _L().diz(S, f"  {f['nome']} paga {falta} de Mana com {pv} de PV ({f['pv']}/{f['pvmax']}), sem forçar o lance")
    return None


def _guarda_est(S, f):
    return {o['nome']: dict(o.get('est') or {}) for o in S['L'] if o.get('est') or o is f}


@G.em('luta.vai_lancar', 55)
def _vai_antes(S, f, k, alvo):
    """a fotografia do que os feitiços vão mexer, para as linhas que agem depois (só quem tem foco de essência)"""
    if f.get('vs_soltando') or not _focos(S, f): return None
    f.pop('vs_poupa', None); d = _pre(f, 'poupar')
    if d and de_fogo(k): f['vs_poupa'] = dict(k=k, nomes=d['nomes'])      # vai com o feitiço até ele sair, mesmo o longo, que sai no turno seguinte
    f['vs_antes'] = dict(est={n: dict(v) for n, v in _guarda_est(S, f).items()}, x=f['x'])
    return None


def _novos(S, f):
    """[(lutador, chave do estado)] o que este feitiço pôs ou esticou"""
    a = (f.get('vs_antes') or {}).get('est')
    if a is None: return []
    out = []
    for o in S['L']:
        velho = a.get(o['nome']) or {}
        for k, v in (o.get('est') or {}).items():
            if isinstance(v, int) and not isinstance(v, bool) and v > (velho.get(k) or 0): out.append((o, k))
    return out


_DIZ = {('gelo', 2): 2, ('gelo', 3): 2, ('fogo', 3): 3}


@G.em('luta.lancou', 45)
def _lancou(S, f, k, alvo):
    L = _L(); M = _M()
    if S.get('vs_focos') is None and not _focos(S, f): return
    if f.get('vs_dentro'): return
    TM = _TM().FEITICOS.get(k) or {}; t = TM.get('tipo')
    if not f.get('vs_soltando'):
        S['vs_visto'] = [x for x in S.get('vs_visto') or () if x[0] != f['nome']] + [[f['nome'], k]]      # o último de cada um (mente 3 aprende do último que viu)
    if custa(S, f, 'sorte') and not f.get('vs_sortec'): f['vs_sortec'] = True; cobra(S, f, 'sorte', 'mana', 1, 'o primeiro feitiço da luta custou 1 de Mana a mais'); poe_mana(S, f)
    _temperado(S, f, k, alvo)
    if not _focos(S, f): return
    if not f.get('vs_soltando') and (f.get('vs_poupa') or {}).get('k') == k:      # o poupar acaba com o feitiço que o levou, e a peça só paga se alguém foi poupado de fato: uma vez por feitiço, tenha poupado quantos tiver
        if f.pop('vs_poupa').get('foi'): _V().gasta(S, f, 'foco', 'fogo', 3)
        if (f.get('vs_pre') or {}).get('v') == 'poupar': f.pop('vs_pre')
    es = ess_do_feitico(k)
    if not f.get('vs_hora_gasta') and (f.get('vs_hora') or {}).get(k, 0) > 0 and any(e in TF.HORA_CURTA and lin(S, f, e, resposta=False) == 1 and (e in es or pao(k)) for e in _focos(S, f)):
        f['vs_hora_gasta'] = True; poe_mana(S, f)      # o desconto curto saiu neste feitiço: não há outro na luta
    for e in _focos(S, f):                      # o foco que responde diz-se (e a volta ensina a página)
        n = lin(S, f, e, resposta=False)
        m = 1 if n == 1 and e not in ('tempo', 'sangue') else _DIZ.get((e, n))      # a hora, e os verbos de antes do feitiço (sem isto ninguém os acharia); as outras vozes dizem-se onde agem: feitiço que não as toca não ensina nada
        if m and (e in es or pao(k)): _V().voz_diz(S, f, 'foco', e, m)
    # ---- o que dura o que dura
    for o, q in _novos(S, f):
        if 'terra' in es and lin(S, f, 'terra') >= 2 and (k in ('casca', 'escudo', 'muralha-de-luz')): o['est'][q] = SEM_FIM; _V().voz_diz(S, f, 'foco', 'terra', 2); L.diz(S, f"    a parede de {f['nome']} fica até o fim da luta")
        elif o['est'][q] < SEM_FIM:
            if lin(S, f, 'tempo') == 1: o['est'][q] += 1; _V().voz_diz(S, f, 'foco', 'tempo', 1); L.diz(S, f"    o tempo de {f['nome']}: dura uma rodada a mais em {o['nome']}")
            if custa(S, f, 'vento') and o['est'][q] > 1: o['est'][q] -= 1; cobra(S, f, 'vento', '=o estado que ele pôs dura uma rodada a menos', 1, f"o estado em {o['nome']} dura 1 rodada a menos")
    if t == 'salto' and lin(S, f, 'passagem') == 2:
        era = f['vs_antes']['x']; junto = next((o for o in L.de_pe(S, f['lado']) if o is not f and abs(o['x'] - era) <= 1 and o['x'] != f['x']), None)
        if junto:
            nx = next((x for x in (f['x'] - 1, f['x'] + 1, f['x']) if L._livre(S, junto, x, False) == 'sim'), None)
            if nx is not None: junto['x'] = nx; _V().voz_diz(S, f, 'foco', 'passagem', 2); L.diz(S, f"    {junto['nome']} passa junto (casa {nx})")
    if custa(S, f, 'passagem') and t == 'salto' and f['pv'] * 4 < f['pvmax']:
        nx = f['x'] + 1
        if L._livre(S, f, nx, False) == 'sim': f['x'] = nx; cobra(S, f, 'passagem', '=saiu uma casa errada', 1, f'sai uma casa errada (casa {nx})')
    if custa(S, f, 'raio') and 'raio' in es and any(p.get('material') in ('placa', 'malha') for p in (f.get('partes') or {}).values()):
        q = max(1, int(.05 * f['pvmax'])); _V().fere(S, None, f, q, 'o raio passa por quem o lançou'); cobra(S, f, 'raio', 'pv', q, f'{q} de PV pelo metal no corpo')
    if custa(S, f, 'luz') and _escuro(S): f['vs_exposto'] = S['r']; cobra(S, f, 'luz', '=ficou à vista no escuro: -1 de Defesa', 1, '-1 de Defesa até o seu turno')
    if custa(S, f, 'som') and f.get('vs_exposto') != S['r']: f['vs_exposto'] = S['r']; cobra(S, f, 'som', '=fez barulho: -1 de Defesa', 1, '-1 de Defesa até o seu turno')
    if custa(S, f, 'fome') and 'fome' in es: f['fol'] -= 1; cobra(S, f, 'fome', '=tirou 1 de fôlego dele', 1, '1 de fôlego')
    if custa(S, f, 'fogo') and 'fogo' in es and S.get('masmorra'):
        L._filete(S, f, 2, 2, 'fogo'); cobra(S, f, 'fogo', '=pegou fogo: 2 por 2 rodadas', 2, 'o fogo pega em quem o lançou (2 por 2 rodadas)')
    if lin(S, f, 'elo') >= 2 and t in ('bencao', 'escudo', 'amparo') and alvo:
        viz = next((o for o in L.de_pe(S, alvo['lado']) if o is not alvo and L.dist(o, alvo) <= 1), None)
        postos = [q for o, q in _novos(S, f) if o is alvo]
        if viz and postos:
            for q in postos:
                viz.setdefault('est', {})[q] = max(viz['est'].get(q) or 0, max(1, int(alvo['est'][q] * .6)) if alvo['est'][q] < SEM_FIM else alvo['est'][q])
            _V().voz_diz(S, f, 'foco', 'elo', 2); L.diz(S, f"    o elo de {f['nome']} leva o mesmo a {viz['nome']}, por 60% do prazo")
    if t == 'bencao' and custa(S, f, 'elo') and alvo: f['vs_elo'] = alvo['nome']
    if lin(S, f, 'vida') == 2 and t == 'cura' and alvo and alvo['feridas'] and alvo['nome'] not in (f.get('vs_fechou') or ()):
        f.setdefault('vs_fechou', []).append(alvo['nome']); _V().voz_diz(S, f, 'foco', 'vida', 2)
        i = next((i for i, w in enumerate(alvo['feridas']) if not w[1]), None)
        if i is not None: w = alvo['feridas'].pop(i); L.diz(S, f"    a ferida leve de {alvo['nome']} ({w[0]}) sara")
        else: alvo['feridas'][0][1] = False; L.diz(S, f"    a ferida grave de {alvo['nome']} ({alvo['feridas'][0][0]}) vira leve")
    if f.pop('vs_dobro', None) == k:
        L.diz(S, f"  a sorte dobra: {M.nome(k)} de novo, sem Mana"); solta(S, f, dict(k=k, alvo=alvo['nome'] if alvo else None))
    if f.get('vs_repete') and not f.get('vs_soltando') and k in _TM().FEITICOS and T.FEITICOS[k]['grau'] < _M().GRAU5:      # vale até o próximo feitiço, saia ele quando sair (o longo sai no turno seguinte)
        f.pop('vs_repete')
        L.diz(S, f"  o tempo repete: {M.nome(k)} sai outra vez, pela metade da Mana")
        meio = max(1, _custo(f, k) // 2)
        if f['mana'] >= meio: f['mana'] -= meio; solta(S, f, dict(k=k, alvo=alvo['nome'] if alvo else None))
        else: L.diz(S, f"    falta Mana ({meio}) e não sai")
        if custa(S, f, 'tempo') and f['mana'] > 1: q = f['mana'] // 2; f['mana'] -= q; cobra(S, f, 'tempo', 'mana', q, f'{q} de Mana (metade da que sobrou)')


def _temperado(S, f, k, alvo):
    """o que o veneno 3 fez nele: o próximo feitiço que ele lança o adoece"""
    q = f.pop('vs_temperado', None)
    if not q: return
    L = _L(); t = (_TM().FEITICOS.get(k) or {}).get('tipo')
    for o in [f] + ([alvo] if alvo and t in ('cura', 'bencao', 'amparo') and alvo is not f else []):
        if o['estado'] != 'pe': continue
        n = max(1, int(.05 * o['pvmax'])); ant = o['veneno'] or [0, 0]; o['veneno'] = [max(n, ant[0]), max(3, ant[1])]
        L.diz(S, f"    o tempero de {q} adoece {o['nome']}: veneno, {o['veneno'][0]} por rodada, 3 rodadas")


@G.em('luta.feitico', 50)
def _feitico(dano, S, a, e, k, el):
    """o que corta o dano de um feitiço: o poupar (fogo), o engolir (fome), o convencer (mente), o custa da sombra"""
    if dano <= 0: return None
    L = _L(); era = dano
    if a and a.get('vs_juntos'): dano = int(dano * 1.6); L.diz(S, f"    os dois no mesmo feitiço: {era} vira {dano}"); era = dano
    d = a.get('vs_poupa') if a else None
    if d and d['k'] == k and e['nome'] in d['nomes']:
        d['foi'] = True; L.diz(S, f"    o fogo poupa {e['nome']}"); return 0
    if a is not e and _focos(S, e) and lin(S, e, 'fome') == 3 and a and a['lado'] != e['lado'] and not e.get('vs_solta') and k in _TM().FEITICOS:
        _V().voz_diz(S, e, 'foco', 'fome', 3); _V().gasta(S, e, 'foco', 'fome', 3); e['vs_solta'] = dict(k=k, alvo=a['nome'], quando='turno', r=S['r'])
        fica = dano // 2; L.diz(S, f"    o foco de {e['nome']} come metade do feitiço ({dano} vira {fica}), e o cospe de volta no turno dele"); return fica
    if a and a is not e and a['lado'] != e['lado'] and _focos(S, e) and k in _TM().FEITICOS and dano >= .05 * e['pvmax'] and lin(S, e, 'gelo') == 3:
        _V().voz_diz(S, e, 'foco', 'gelo', 3); _V().gasta(S, e, 'foco', 'gelo', 3); S.setdefault('vs_gelado', []).append([e['x'], S['r'] + 2, dano - dano // 2, a['nome'], k])
        L.diz(S, f"    metade do feitiço congela no ar sobre a casa {e['x']}: {dano // 2} agora, e {dano - dano // 2} no fim da rodada {S['r'] + 2}, em quem estiver nela"); return dano // 2
    if a and _focos(S, a):
        M = _M()
        if lin(S, a, 'mente', alvo=e) >= 2 and e is not a and e['pv'] * 3 < e['pvmax'] and not e.get('bicho') and not M.sem_vida(e) and a['lado'] != e['lado'] and e['nome'] not in (a.get('vs_tentou') or ()):
            a.setdefault('vs_tentou', []).append(e['nome']); _V().voz_diz(S, a, 'foco', 'mente', 2)
            if firme(S, a, e):
                e['estado'] = 'rendido'; L.diz(S, f"    {e['nome']} se rende"); 
                if custa(S, a, 'mente'): n = min(2, a['mana']); a['mana'] -= n; cobra(S, a, 'mente', 'mana', n, f'{n} de Mana (o sonho do outro)')
                L._fim(S); return 0
        if custa(S, a, 'sombra') and not _escuro(S) and not a.get('vs_noite') and 'neblina' not in S['tempo']:
            tira = max(1, int(dano * .1)); cobra(S, a, 'sombra', '=o feitiço saiu mais fraco ao sol', 1, f'ao sol, {tira} a menos de dano'); return dano - tira
    return dano if a and a.get('vs_juntos') else None


def _atado(S, a, e, dano):
    """o atar (sangue 3): o outro sente metade; nunca em cadeia"""
    x = e.get('vs_atado')
    if not x or S['r'] > x[1] or dano <= 0 or S.get('vs_atando'): return
    o = _L().por_nome(S, x[0])
    if not o or o['estado'] != 'pe': return
    S['vs_atando'] = True
    try: _V().fere(S, a, o, dano // 2, f"o laço de sangue leva metade a {o['nome']}")
    finally: S.pop('vs_atando', None)


@G.em('luta.feiticou', 50)
def _feiticou(S, a, e, dano, k, el):
    L = _L(); M = _M()
    _atado(S, a, e, dano)
    if not _focos(S, a) or a.get('vs_dentro') or dano <= 0: return
    if k not in _TM().FEITICOS: return      # o ponto também chega com o TEXTO de uma reação (o raio que pula, o veneno que estoura): não é feitiço dele
    es = ess_do_feitico(k); t = _TM().FEITICOS[k]['tipo']
    if lin(S, a, 'vento', alvo=e) == 3 and t == 'dano':
        for i, o in enumerate([o for o in L.de_pe(S) if o is not e and o is not a and L.dist(o, e) <= 1]):
            if not i: _V().voz_diz(S, a, 'foco', 'vento', 3)
            _V().fere(S, a, o, dano // 2, f'o vento leva o feitiço a {o["nome"]}')
    if 'raio' in es and lin(S, a, 'raio', alvo=e) >= 2:
        o = min((o for o in L.inimigos(S, a) if o is not e and L.dist(o, e) <= 3), key=lambda o: (L.dist(o, e), o['nome']), default=None)
        if o: _V().voz_diz(S, a, 'foco', 'raio', 2); _V().fere(S, a, o, dano if S.get('vs_tempest') else dano // 2, f'o raio salta para {o["nome"]}' + (', inteiro debaixo da tempestade' if S.get('vs_tempest') else ''))
    if e['estado'] != 'pe': return
    if lin(S, a, 'peso', alvo=e) == 2 and not e['chao'] and a.get('vs_derrubou') != a['turnos_n']:
        a['vs_derrubou'] = a['turnos_n']
        if firme(S, a, e) and L._derruba(S, a, e): e['chao'] = True; _V().voz_diz(S, a, 'foco', 'peso', 2); L.diz(S, f"    o peso de {a['nome']} derruba {e['nome']}")
    if 'fome' in es and lin(S, a, 'fome') == 1 and a.get('vs_fome_t') != a['turnos_n']:
        a['vs_fome_t'] = a['turnos_n']
        e['fol'] -= 1; a['fol'] = min(a['folmax'], a['fol'] + 1); L.diz(S, f"    a fome de {a['nome']} tira 1 de fôlego de {e['nome']}")
    if pao(k) and a.get('vs_pao') != a['turnos_n']:
        fo = [x for x in _focos(S, a) if TF.HORA.get(x)]
        if fo:
            a['vs_pao'] = a['turnos_n']
            import reacoes; reacoes.toca(S, a, e, 'sombra' if k == 'unha-da-noite' else fo[0], dano=dano)


@G.em('luta.cura', 55)
def _cura(g, S, e, de, tipo, k):
    """o sal (metade em quem tem ferida aberta), o veneno (enjoo) e a água 2 (a cura pega dois)"""
    if not de or g <= 0: return None
    pago = e.get('vs_sangue_pago') if tipo == 'magia' else 0
    if pago and custa(S, e, 'sangue'):              # o PV pago em sangue não volta por magia
        cabe = max(0, e['pvmax'] - pago - e['pv'])
        if g > cabe: cobra(S, e, 'sangue', 'cura', g - cabe, f'{g - cabe} de cura que o sangue pago não aceita'); g = cabe
        if not _focos(S, de): return g
    elif not _focos(S, de): return None
    if de.get('vs_dentro'): return None
    L = _L(); g0 = -1 if pago else g
    if custa(S, de, 'sal') and e['feridas']: tira = g - g // 2; g //= 2; cobra(S, de, 'sal', 'cura', tira, f'{tira} de cura perdidos na ferida aberta')
    if custa(S, de, 'veneno') and tipo == 'magia': e['fol'] -= 1; cobra(S, de, 'veneno', f"=enjoo: 1 de fôlego de {e['nome']}", 1, f"1 de fôlego de {e['nome']} (enjoo)")
    if tipo == 'magia' and lin(S, de, 'água') == 2 and k in ('cura', 'cura-em-roda'):
        o = min((o for o in L.de_pe(S, e['lado']) if o is not e and o['pv'] < o['pvmax'] and L.dist(o, e) <= 3), key=lambda o: (o['pv'] / o['pvmax'], o['nome']), default=None)
        if o:
            _V().voz_diz(S, de, 'foco', 'água', 2); parte = max(1, g * 2 // 3); de['vs_dentro'] = True
            try: n = L._cura(S, o, parte, de, tipo, k)
            finally: de.pop('vs_dentro', None)
            L.diz(S, f"    a água leva a cura a {o['nome']} (+{n}); {e['nome']} recebe dois terços"); g = parte
    return g if g != g0 else None


@G.em('luta.dano', 47)
def _dano(dano, S, a, e, w):
    """a sorte roubada: os críticos dele ferem metade em quem roubou"""
    if dano <= 0 or e.get('vs_roubou') != a['nome'] or not (S.get('gv') or {}).get('crit'): return None
    _L().diz(S, f"    a sorte é de {e['nome']}: o crítico de {a['nome']} fere metade"); return dano // 2


@G.em('luta.golpeou', 63)
def _golpeou(S, a, e, w, dano, parte):
    _atado(S, a, e, dano)
    _gatilho(S, e, 'se me acertarem')


@G.em('luta.pisou', 55)
def _pisou(S, f, de):
    """a chegada solta o feitiço guardado; a cerca cobra quem sai"""
    L = _L()
    if S.get('vs_focos'):
        for o in S['L']:
            g = o.get('vs_guarda')
            if g and g['gatilho'] == f"se chegar {f['nome']}" and o['lado'] != f['lado'] and L.dist(o, f) <= 1: _dispara(S, o)
    for z in list(S.get('vs_lugar') or ()):
        if z[0] == 'cerca' and abs(de - z[1]) <= z[2] < abs(f['x'] - z[1]) and _zona_viva(S, z):
            d = L.por_nome(S, z[4])
            L.diz(S, f"    {f['nome']} sai da cerca de {d['nome']}: perde a ação")
            _V().fere(S, d, f, max(1, int(.3 * _V().G_(S, d, f))), f"a cerca morde {f['nome']}"); f['var_deve'] = f.get('var_deve', 0) + 1
    return None


@G.em('luta.barra', 55)
def _barra(S, f, nx):
    z = next((z for z in S.get('vs_lugar') or () if z[0] == 'sal' and _zona_viva(S, z) and S['r'] <= z[3] and abs(nx - z[1]) <= z[2] < abs(f['x'] - z[1])), None)
    return z is not None and z[4] != f['nome'] and bool(f.get('chamado')) or None


@G.em('luta.recusa', 55)
def _recusa(S, f, ac):
    if ac and ac[0] == 'fugir' and _zona(S, 'cerca', f['x']): return f"{f['nome']} não foge: a cerca de espinho fecha"
    if ac and ac[0] == 'lanca' and ac[1] in _TM().FEITICOS and (pq := _nao_sai(S, f, ac[1], _q(S, ac[2]))): return f"{f['nome']} não lança {_M().nome(ac[1])}: {pq}"
    return None


@G.em('luta.passo', 55)
def _passo(passo, S, f):
    d = f.get('vs_dobrado')
    if d and S['r'] <= d: return min(passo, 1)
    return None


@G.em('luta.fixo', 52)
def _fixo(S, f, qual, w, alvo):
    """o que o custa do foco tira da conta: o dedo dormente, o foco que acusa"""
    n = 0
    if qual == 'acerto' and custa(S, f, 'gelo'): n -= 1
    if qual == 'defesa' and f.get('vs_exposto') == S['r']: n -= 1
    return n or None


@G.em('luta.caiu', 55)
def _caiu(S, e):
    """o caído: a hora dele se marca; o suspenso se perde; o elo cobra; o guardado `se eu cair` sai"""
    if not S.get('vs_focos'): return
    e['vs_caiu_r'] = S['r']
    if e.pop('vs_solta', None): _L().diz(S, f"    o feitiço que {e['nome']} tinha no ar se perde")
    for o in S['L']:
        if o.get('vs_elo') == e['nome'] and o['estado'] == 'pe' and custa(S, o, 'elo'):
            o.pop('vs_elo'); q = max(1, int(.1 * o['pvmax'])); _V().fere(S, None, o, q, f"o elo de {o['nome']} sente a queda"); cobra(S, o, 'elo', 'pv', q, f'{q} de PV (caiu quem levava a bênção)')
    _gatilho(S, e, 'se eu cair')
    if e.get('vs_erguido') and e['estado'] in ('caido', 'morto'): _volta_morto(S, e)


def _gatilho(S, f, qual):
    g = f.get('vs_guarda')
    if g and g['gatilho'] == qual: _dispara(S, f)


def _dispara(S, f):
    g = f.pop('vs_guarda'); era = f['estado']
    _L().diz(S, f"  o feitiço guardado de {f['nome']} sai ({g['gatilho']})")
    if era != 'pe': f['estado'] = 'pe'
    try: solta(S, f, g)
    finally:
        if era != 'pe' and f['estado'] == 'pe':
            f['estado'] = era
            if era == 'caido' and f['pv'] > 0: _M()._firma(S, f)      # a cura que sai na queda: o que o motor faz com a cura em quem caiu


def _volta_morto(S, e):
    d = e.pop('vs_erguido'); e['lado'] = d[0]; e['estado'] = 'morto'; e['pv'] = min(e['pv'], 0); e['tracos'] = [t for t in e.get('tracos') or () if t != 'sem vida' or d[2]]
    _L().diz(S, f"    {e['nome']} volta a ser um morto")


def volta_erguidos(S):
    for e in S['L']:
        if e.get('vs_erguido'): _volta_morto(S, e)


@G.em('luta.volta', 10)
def _volta_antes(E, S, f, pid, ja):
    """o erguido volta a ser morto ANTES de o mundo receber a luta"""
    volta_erguidos(S); return []


def _espinho2(S, f):
    L = _L()
    donos = [o for o in L.de_pe(S) if o is f or o['lado'] != f['lado']]
    for d in donos:
        if not _focos(S, d) or lin(S, d, 'espinho') != 2: continue
        for o in ([f] if d is not f else L.inimigos(S, d)):
            if o['lado'] != d['lado'] and L.dist(d, o) <= 3:
                import reacoes
                if ['foco', 'espinho', 2] not in (d.get('vs_viu') or []): _V().voz_diz(S, d, 'foco', 'espinho', 2)
                reacoes.poe(S, o, 'ancorado', 1, d['nome'], casas=3)


def abre(S):
    """quem tem foco de essência: a hora, a Mana. Chamada por vestes em luta.abre"""
    if not _tem_foco(S): return
    S['vs_focos'] = True
    for f in S['L']:
        if not _focos(S, f): continue
        poe_mana(S, f)
        if S.get('surpresa') == f['lado'] and _chao_diz(S, f):      # terra 3: não há emboscada em quem o chão avisa (o motor deixa agir quem tem `sono_viu`)
            _V().voz_diz(S, f, 'foco', 'terra', 3)
            for o in S['L']:
                if o['lado'] == f['lado']: o['sono_viu'] = True


def _chao_diz(S, f): return 'água' not in S['tempo'] and lin(S, f, 'terra') == 3


def turno(S, f):
    """o começo do turno de f (luta.turno, depois da fogueira): o que estava no ar sai, a hora se lê, a sombra se desfaz"""
    L = _L()
    if not S.get('vs_focos'):
        if not _focos(S, f): return
        S['vs_focos'] = True
    d = f.get('vs_pre')
    if d and f['turnos_n'] > d['t']: f.pop('vs_pre')
    if f.get('vs_dobrado') and S['r'] <= f['vs_dobrado']:
        f['fol'] -= 2; L.diz(S, f"  {f['nome']} está dobrado pelo peso: perde 2 de fôlego")
    x = f.get('vs_solta')
    if x and x.get('quando') == 'turno' and S['r'] > x['r'] or x and x.get('quando') == 'turno' and x['k'] and f.pop('vs_pronta', False):
        f.pop('vs_solta'); solta(S, f, x)
        if f['estado'] != 'pe' or S['fim']: return
    if f.get('vs_atado') and S['r'] > f['vs_atado'][1]: f.pop('vs_atado')
    f.pop('vs_exposto', None)
    _espinho2(S, f)
    if _focos(S, f):
        if any(o.get('uni_some') and o['lado'] != f['lado'] for o in S['L']) and _chao_diz(S, f):
            for o in L.de_pe(S, L.outro(f['lado'])):      # (os inimigos à vista não trazem quem some)
                if o.get('uni_some') and L.dist(f, o) <= 20: o.pop('uni_some'); _V().voz_diz(S, f, 'foco', 'terra', 3); L.diz(S, f"    o chão diz a {f['nome']} onde {o['nome']} pisa (casa {o['x']})")
        if lin(S, f, 'luz') == 3:
            M = _M()
            for q, v in list((S.get('campo') or {}).items()):
                if v.get('poe') == 'escuro': _V().voz_diz(S, f, 'foco', 'luz', 3); L.diz(S, f"  a luz de {f['nome']} desfaz a sombra, sem Mana"); M.acaba_campo(S, q)
        h = hora(S, f)
        if h and h[1] and f.get('vs_hora_dita') != [h[0], h[1]]:
            f['vs_hora_dita'] = [h[0], h[1]]; L.diz(S, f"  hora {h[1]} {'do' if h[0] in ('fogo', 'gelo', 'raio', 'vento', 'sal', 'peso', 'som', 'veneno', 'sangue', 'vazio', 'sorte', 'tempo', 'elo', 'espinho', 'silêncio') else 'da'} {h[0]}: {h[2]}")
        poe_mana(S, f)


def fecha(S):
    """o fim da rodada: zonas vencidas, erguidos cujo dono caiu, a Mana relida"""
    if not S.get('vs_focos'): return
    L = _L()
    for z in list(S.get('vs_lugar') or ()):
        if S['r'] < z[3] and _zona_viva(S, z): continue
        S['vs_lugar'].remove(z); L.diz(S, f"  {dict(cerca='a cerca de espinho', sal='o lugar fechado', silêncio='o lugar calado', vazio='o vazio')[z[0]]} de {z[4]} cai" + (': o foco já não a segura' if z[0] == 'cerca' and (L.por_nome(S, z[4]) or {}).get('estado') == 'pe' else ''))
    for x in list(S.get('vs_gelado') or ()):
        if S['r'] < x[1]: continue
        S['vs_gelado'].remove(x); al = [o for o in L.de_pe(S) if o['x'] == x[0]]
        L.diz(S, f"  o feitiço congelado cai na casa {x[0]}" + ('' if al else ': não há ninguém nela'))
        for o in al: _V().fere(S, L.por_nome(S, x[3]), o, x[2], f"{_M().nome(x[4])}, que estava no ar, pega {o['nome']}")
    if S.get('vs_tempest') and S['r'] >= S['vs_tempest'][0]:
        if S.pop('vs_tempest')[1] and 'chuva' in S['tempo']: S['tempo'].remove('chuva')
        L.diz(S, '  a tempestade se gasta')
    for e in S['L']:
        d = e.get('vs_erguido')
        if d and ((o := L.por_nome(S, d[1])) is None or o['estado'] != 'pe' or S['fim']): _volta_morto(S, e)
    for f in S['L']:
        if _focos(S, f): poe_mana(S, f)


# ====================================================================================================== OS VERBOS
def _pode(S, f, v):
    """f pode dizer o verbo agora? (o nível que vale e, se gasta, o uso)"""
    x = VERBOS[v]; return lin(S, f, x['ess']) >= x['n']


def _gasta(S, f, v): x = VERBOS[v]; V = _V(); V.voz_diz(S, f, 'foco', x['ess'], x['n']); V.gasta(S, f, 'foco', x['ess'], x['n'])


def _nao(S, f, txt, v=None):
    """o verbo que na hora não teve em quem agir: nada se gasta, e a ação volta (a ordem já recusa antes; isto é a cena que mudou entre a ordem e a vez)"""
    volta = bool(f.get('controla') and v and VERBOS[v]['acao'] and S.get('r'))
    if volta: f['_uni_mais'] = f.get('_uni_mais', 0) + 1
    _L().diz(S, f"  {txt}: nada se gasta" + (', e a ação volta' if volta else '')); return True


def _sabe_dano(S, q, e, f=None):
    """o melhor feitiço de dano que q alcança em e (com os 60% a mais do elo 3): (grau, dado médio, chave) ou None"""
    M = _M(); FE = _TM().FEITICOS; L = _L(); out = []
    if q.get('foco') is None or M.ve(q, 'mudo') or L._rea('esta', S, q, 'calado'): return None
    for k in q.get('feiticos') or ():
        sp = FE.get(k) or {}
        if sp.get('tipo') != 'dano' or T.FEITICOS[k]['grau'] >= M.GRAU5 or L.dist(q, e) > max(1, int(sp['alc'] * 1.6)): continue
        n, _, d = str(sp['dado']).partition('d'); out.append((T.FEITICOS[k]['grau'], int(n) * (int(d.partition('+')[0]) + 1) / 2, k))
    return max(out) if out else None


def _junta(S, f, o, e):
    """elo 3: (quem lança, o feitiço, a Mana de f, a Mana do outro), ou o porquê (texto)"""
    melhor = max(((x, q) for q in (f, o) if (x := _sabe_dano(S, q, e))), key=lambda y: y[0][:2], default=None)
    if not melhor: return f"nem {f['nome']} nem {o['nome']} tem feitiço de dano que chegue a {e['nome']}"
    (_, _, k), q = melhor; c = _custo(q, k); a = min(f.get('mana') or 0, math.ceil(c / 2)); b = min(o.get('mana') or 0, c - a); a = c - b
    if a > (f.get('mana') or 0): return f'os dois juntos não têm os {c} de Mana'
    return q, k, a, b


def _em(S, f, v, o):
    """o porquê de o verbo não ir em o, ou None. Não escreve nada"""
    if o is None: return 'não há essa pessoa na luta'
    n = o['nome']; inimigo = o['lado'] != f['lado']
    if v == 'devolver':
        if inimigo or o['estado'] != 'caido' or o.get('vs_caiu_r', -9) < S['r'] - 1: return f'{n} não caiu nesta rodada nem na anterior, ou não é dos seus'
        if o.get('fx_usos', {}).get('imortal') or o.get('salvo_dia') or o.get('vs_dia'): return f'{n} já gastou o salvamento do dia'
        return None
    if v == 'erguer': return None if o['estado'] == 'morto' and not o.get('vs_erguido') else f'{n} não é um morto desta luta'
    if o['estado'] != 'pe': return f'{n} não está de pé'
    if v == 'atar': return None
    if v == 'juntos': return None if o is not f else 'juntos é com outro dos seus'
    if not inimigo: return f'{n} é do seu lado'
    if v == 'esperar' and not o.get('canaliza'): return f'{n} não está no meio de palavra nenhuma'
    if v == 'calar' and _L()._rea('esta', S, o, 'calado'): return f'{n} já está sem voz'
    if v == 'dobrar' and o.get('vs_dobrado', -1) >= S['r']: return f'{n} já está dobrado'
    if v == 'temperar' and o.get('vs_temperado'): return f'o próximo feitiço de {n} já está temperado'
    return None


def _em_curso(S, f):
    """água 3: (o campo do outro lado, quem deles canaliza)"""
    L = _L(); return (next((q for q, v in (S.get('campo') or {}).items() if (L.por_nome(S, v['quem']) or {}).get('lado') != f['lado']), None), next((o for o in L.inimigos(S, f) if o.get('canaliza')), None))


def _minha_zona(S, f, tipo): return any(z[0] == tipo and z[4] == f['nome'] and S['r'] <= z[3] and _zona_viva(S, z) for z in S.get('vs_lugar') or ())


def _porque(S, f, v, A):
    """o porquê de o verbo não dar AGORA, com estes alvos (lutadores), ou None. A mesma conta serve à tela, à ordem, ao robô e à hora de fazer. Não escreve nada nem rola"""
    n = f['nome']; x = VERBOS[v]; L = _L()
    if not _pode(S, f, v): return f'{n}: o foco não responde agora'
    if v == 'trocar' and not S['r']: return 'a luta ainda não começou'      # antes da rodada 1 ninguém anda
    if len(A) < x['alvos']: return f'{n} não acha em quem'
    for o in A[:x['alvos']]:
        if (pq := _em(S, f, v, o)): return pq
    if v == 'devolver' and (f.get('mana') or 0) < 4: return f'{n} não tem os 4 de Mana'
    if v == 'apagar' and not any(_em_curso(S, f)): return f'{n} não acha nada em curso para apagar'
    if v in ('fechar', 'calar o lugar', 'abrir o vazio', 'cercar') and _minha_zona(S, f, dict({'fechar': 'sal', 'calar o lugar': 'silêncio', 'abrir o vazio': 'vazio', 'cercar': 'cerca'})[v]): return f'{n} já tem o lugar fechado'
    if v == 'marcar':
        if not _escuro(S) and 'clarão' in S['tempo']: return 'há luz demais na casa'
        if f.get('vs_sombra') == f['x']: return f'a sombra de {n} já está nesta casa'
    if v == 'trocar':
        nx = f.get('vs_sombra')
        if nx is None or nx == f['x']: return f'{n} não tem sombra marcada em outra casa'
        if f.get('vs_trocou') == f['turnos_n']: return f'{n} já trocou neste turno'
        import reacoes
        pq = reacoes.pode_saltar(S, f, nx) or ('' if L._livre(S, f, nx, False) == 'sim' else 'a casa está cheia')
        if pq: return f'{n} não volta à sombra ({pq})'
    if v == 'atar' and A[0] is A[1]: return f'{n} precisa de dois diferentes'
    if v == 'juntos':
        if A[0]['lado'] != f['lado'] or A[1]['lado'] == f['lado']: return 'diga primeiro o aliado e depois o inimigo (`em ALIADO e INIMIGO`)'
        if isinstance(r := _junta(S, f, A[0], A[1]), str): return r
    if v == 'repetir':
        if f.get('vs_repete'): return f'{n} já deixou dito que o próximo se repete'
        if not f.get('feiticos'): return f'{n} não tem feitiço que repetir'
    if v == 'tempestade':
        if S.get('masmorra') or S['lugar'].get('largura'): return 'debaixo de teto não chove'
        if S.get('vs_tempest'): return 'a tempestade já está solta'
    if v == 'dizer' and f.get('vs_dito'): return 'o dado já está dito'
    if v == 'aprender':
        u = _viu_lancar(S, f)
        if not u: return f'{n} não viu ninguém lançar'
        if u[1] in (f.get('feiticos') or ()): return f'{n} já sabe {_M().nome(u[1])}'
        if not f.get('mana_max'): return f'{n} não tem Mana'
        if T.FEITICOS[u[1]]['grau'] > 3: return f'{_M().nome(u[1])} é de grau alto demais para aprender olhando'
    if v == 'guardar' and f.get('vs_guarda'): return 'já há um feitiço guardado'
    return None


def _viu_lancar(S, f):
    """mente 3: [quem, feitiço] do último lance que ele viu outro fazer, ou None"""
    return next((x for x in reversed(S.get('vs_visto') or ()) if x[0] != f['nome']), None)


def serve_agora(S, f, v):
    """há em quem (ou no quê) usar o verbo agora? É o que a tela oferece e o que `chamar foco` escolhe"""
    if not _pode(S, f, v): return False
    if v == 'guardar': return not f.get('vs_guarda') and guarda_padrao(S, f) is not None
    k = VERBOS[v]['alvos']; G_ = S['L']
    if not k: return _porque(S, f, v, []) is None
    if k == 1: return any(_porque(S, f, v, [o]) is None for o in G_)
    boas = [o for o in G_ if _em(S, f, v, o) is None]
    return any(_porque(S, f, v, [a, b]) is None for a in boas for b in boas)


def aceita(S, f, v, o):
    """este lutador serve de alvo do verbo? (a ordem confere o nome por aqui: o caído e o morto entram quando é deles que o verbo trata)"""
    return _em(S, f, v, o) is None


def recusa_verbo(S, f, v, al):
    """(a ordem) o porquê, dito ANTES do turno: a ação não se perde"""
    if v == 'guardar': return None if serve_agora(S, f, v) else 'já há um feitiço guardado' if f.get('vs_guarda') else f"{f['nome']} não tem feitiço que caiba guardar agora (nem a Mana dele)"
    return _porque(S, f, v, [_q(S, a) for a in al])


def conhece(f, ess, n): return f'{ess}/{n}' in (f.get('vs_sabe_foco') or ()) or any(x[0] == 'foco' and x[1] == ess and x[2] == n for x in f.get('vs_viu') or ())


def guarda_padrao(S, f):
    """tempo 2: o que `chamar foco` guarda sozinho, e a ordem inteira que a tela escreve: [feitiço, a hora, o alvo], ou None. O escudo ou a cura para quando o acertarem; senão o dano para quando o mais perto chegar"""
    M = _M(); L = _L(); FE = _TM().FEITICOS; ks = [k for k in f.get('feiticos') or () if k in FE and T.FEITICOS[k]['grau'] < M.GRAU5 and (f.get('mana') or 0) >= _custo(f, k)]
    for t in ('escudo', 'cura'):
        k = max((k for k in ks if FE[k]['tipo'] == t and not FE[k].get('area') and FE[k].get('poe', 'guardado') == 'guardado'), key=lambda k: T.FEITICOS[k]['grau'], default=None)
        if k: return [k, 'se me acertarem', f['nome']]
    o = min((o for o in L.inimigos(S, f) if L.dist(f, o) > 1), key=lambda o: (L.dist(f, o), o['nome']), default=None)
    k = max((k for k in ks if FE[k]['tipo'] == 'dano'), key=lambda k: T.FEITICOS[k]['grau'], default=None)
    return [k, f"se chegar {o['nome']}", o['nome']] if k and o else None


def faz(S, f, verbo, alvos=()):
    """faz o verbo na ação de f. True: foi nosso (mesmo que não tenha dado)"""
    if verbo not in VERBOS: return False
    if verbo == 'guardar': return _guarda(S, f, list(alvos or ()))
    L = _L(); M = _M(); A = [_q(S, a) for a in (alvos or ())]; a = A[0] if A else None; n = f['nome']
    if (pq := _porque(S, f, verbo, A)): return _nao(S, f, pq, verbo)
    if verbo == 'dobrar':
        _gasta(S, f, verbo)
        if not firme(S, f, a): L.diz(S, f"  {a['nome']} aguenta o peso"); return True
        import reacoes; reacoes.poe(S, a, 'pesado', 3, n); a['vs_dobrado'] = S['r'] + 3; L.diz(S, f"  {a['nome']} dobra: 1 casa por vez, por 3 rodadas")
    elif verbo == 'apagar':
        campo, o = _em_curso(S, f)
        _gasta(S, f, verbo)
        if campo: M.acaba_campo(S, campo)
        if o: o['canaliza'] = None; L.diz(S, f"  a água apaga o que {o['nome']} canalizava")
        casa = o['x'] if o else min((e['x'] for e in L.inimigos(S, f)), key=lambda x: abs(x - f['x']), default=f['x'])
        import reacoes
        for q in L.de_pe(S):
            if q['x'] == casa: reacoes.poe(S, q, 'encharcado', 2, n)
    elif verbo == 'fechar':
        _gasta(S, f, verbo); S.setdefault('vs_lugar', []).append(['sal', f['x'], 6, SEM_FIM, n]); L.diz(S, f"  {n} fecha o lugar: enquanto não sair da casa {f['x']}, nada salta nem é chamado a até 6 casas")
    elif verbo == 'marcar':
        f['vs_sombra'] = f['x']; _V().voz_diz(S, f, 'foco', 'sombra', 3); L.diz(S, f"  {n} deixa a sombra na casa {f['x']} (`chamar trocar` leva de volta a ela)")
    elif verbo == 'trocar':
        nx = f['vs_sombra']; f['vs_trocou'] = f['turnos_n']; _gasta(S, f, verbo); de = f['x']; f['x'] = nx; f['vs_sombra'] = None; L.diz(S, f"  {n} volta à sua sombra (casa {nx})"); L._pisou(S, f, de, n)
    elif verbo == 'esperar':
        _gasta(S, f, verbo); c = a['canaliza']; a['canaliza'] = None; q = M.mana_de(c['nome'], c.get('cheio')); a['mana'] = min(a.get('mana_max') or q, a['mana'] + q); L.diz(S, f"  o feitiço de {a['nome']} para no ar; a Mana fica com ele (+{q})")
    elif verbo == 'calar':
        _gasta(S, f, verbo); f['vs_calou'] = S['r']
        if firme(S, f, a): import reacoes; reacoes.poe(S, a, 'calado', 1, n); L.diz(S, f"  {a['nome']} se cala")
        else: L.diz(S, f"  {a['nome']} resiste")
    elif verbo in ('calar o lugar', 'abrir o vazio'):
        _gasta(S, f, verbo); tp, raio = ('silêncio', 4) if verbo == 'calar o lugar' else ('vazio', 3)
        S.setdefault('vs_lugar', []).append([tp, f['x'], raio, S['r'] + 3, n]); L.diz(S, f"  {n}: nada se lança a até {raio} casas da casa {f['x']}, por 3 rodadas (nem ele)")
    elif verbo == 'devolver':
        q = min(f['mana'], max(4, math.ceil(f['mana'] / 2)))
        _gasta(S, f, verbo); f['mana'] -= q; a.setdefault('fx_usos', {})['imortal'] = 1; a['vs_salvou'] = 'vida'
        a['estado'] = 'pe'; a['morte'] = [0, 0]; a['pv'] = max(1, int(.2 * a['pvmax'])); L.diz(S, f"  {n} devolve {a['nome']}: de pé com {a['pv']} de PV ({q} de Mana)")
    elif verbo == 'erguer':
        _gasta(S, f, verbo); a['vs_erguido'] = [a['lado'], n, 'sem vida' in (a.get('tracos') or ())]; a['lado'] = f['lado']; a['estado'] = 'pe'; a['pv'] = a['pvmax'] // 2; a['feridas'] = []; a['morte'] = [0, 0]
        a['tracos'] = list(a.get('tracos') or ()) + ['sem vida']; L.diz(S, f"  {a['nome']} se levanta e luta por {n} até o fim da luta")
        if custa(S, f, 'podridão'):
            for o in L.de_pe(S, f['lado']):
                if o is not f and o is not a: o['fol'] -= 1
            cobra(S, f, 'podridão', '=a gente dele viu', 1, 'os seus perdem 1 de fôlego')
    elif verbo == 'roubar a sorte':
        _gasta(S, f, verbo)
        if firme(S, f, a): f['vs_roubou'] = a['nome']; L.diz(S, f"  {n} leva a sorte de {a['nome']}: os críticos dele ferem metade em {n}")
        else: L.diz(S, f"  {a['nome']} segura a própria sorte")
    elif verbo == 'cercar':
        _gasta(S, f, verbo); S.setdefault('vs_lugar', []).append(['cerca', f['x'], 4, SEM_FIM, n, _chave_foco(S, f)]); L.diz(S, f"  o mato fecha um campo de 4 casas em volta da casa {f['x']}: quem sair perde a ação")
        if custa(S, f, 'espinho'): q = max(1, int(.02 * f['pvmax'])); f['pv'] -= q; cobra(S, f, 'espinho', 'pv', q, f'{q} de PV ao abrir a cerca')
    elif verbo == 'temperar':
        _gasta(S, f, verbo); a['vs_temperado'] = n; L.diz(S, f"  {n} tempera o próximo feitiço de {a['nome']}")
    elif verbo == 'atar':
        b = A[1]; _gasta(S, f, verbo)
        for q in (a, b):
            if q['lado'] != f['lado'] and not firme(S, f, q): L.diz(S, f"  {q['nome']} não se deixa atar"); return True
        a['vs_atado'] = [b['nome'], S['r'] + 2]; b['vs_atado'] = [a['nome'], S['r'] + 2]; L.diz(S, f"  {a['nome']} e {b['nome']} ficam atados por 2 rodadas: um sente metade do que o outro leva")
    elif verbo == 'repetir':
        _gasta(S, f, verbo); f['vs_repete'] = True; L.diz(S, f"  {n}: o próximo feitiço que ele lançar sai duas vezes, a segunda pela metade da Mana")
    elif verbo == 'tempestade':
        _gasta(S, f, verbo); f.pop('vs_tempestade', None); f['vs_trovejou'] = True; nova = 'chuva' not in S['tempo']
        if nova: S['tempo'].append('chuva')
        S['vs_tempest'] = [S['r'] + 5, nova]; L.diz(S, f"  {n} abre a mão e a tempestade guardada sai: chove por 5 rodadas, e o raio que salta não perde força")
    elif verbo == 'dizer':
        _gasta(S, f, verbo); f['vs_dito'] = 18; L.diz(S, f"  {n} diz o dado antes de ele cair: o próximo lance começa num 18")
    elif verbo == 'aprender':
        de, k = _viu_lancar(S, f); era = f.get('vs_aprendido'); _gasta(S, f, verbo); f['feiticos'] = [x for x in f['feiticos'] or () if x != era] + [k]; f['vs_aprendido'] = k; poe_mana(S, f)
        L.diz(S, f"  {n} aprende {M.nome(k)} de tanto olhar {de}: {_custo(f, k)} de Mana (1 a mais), enquanto o foco estiver na mão" + (f'; larga {M.nome(era)}' if era else ''))
    elif verbo == 'juntos':
        e = A[1]; q, k, ma, mb = _junta(S, f, a, e); _gasta(S, f, verbo); f['mana'] = (f.get('mana') or 0) - ma; a['mana'] = (a.get('mana') or 0) - mb; a['var_deve'] = a.get('var_deve', 0) + 1
        L.diz(S, f"  {n} e {a['nome']} falam a mesma palavra: {M.nome(k)}, pela boca de {q['nome']} (Mana: {ma} de {n} e {mb} de {a['nome']}; {a['nome']} paga 1 ação)")
        longe = L.dist(q, e) > max(1, _TM().FEITICOS[k]['alc']); era = S.get('_vivo'); q['vs_juntos'] = True      # `_vivo`: o alvo dito vale mesmo além do alcance de um só
        if longe: S['_vivo'] = era or 1
        try: solta(S, q, dict(k=k, alvo=e['nome']))
        finally:
            q.pop('vs_juntos', None)
            if longe: S.pop('_vivo') if era is None else S.update(_vivo=era)
    return True


def _guarda(S, f, x):
    """tempo 2, na ação dele: [feitiço, a hora, o alvo] (sem nada dito, o padrão): a Mana sai agora"""
    if (pq := _porque(S, f, 'guardar', [])): return _nao(S, f, pq, 'guardar')
    x = x or guarda_padrao(S, f); q = _custo(f, x[0]) if x else 0
    if not x: return _nao(S, f, f"{f['nome']} não tem o que guardar", 'guardar')
    if (f.get('mana') or 0) < q: return _nao(S, f, f"{f['nome']} não tem os {q} de Mana para guardar {_M().nome(x[0])}", 'guardar')
    f['mana'] -= q; _gasta(S, f, 'guardar'); f['vs_guarda'] = dict(k=x[0], alvo=x[2], gatilho=x[1]); S['vs_focos'] = True
    _L().diz(S, f"  {f['nome']} guarda {_M().nome(x[0])} ({q} de Mana): sai {x[1]}"); return True


@G.em('luta.ordem', 31)
def _ordem_guardar(S, f, txt):
    """`chamar guardar FEITIÇO se me acertarem | se chegar NOME | se eu cair` (tempo 2): conferida inteira aqui; a ação e a Mana saem na vez dele. Sem feitiço dito, quem escolhe é o guarda_padrao (vestes._ordem)"""
    p = txt.strip().split()
    if len(p) < 3 or p[0].lower() != 'chamar' or p[1].lower() != 'guardar' or lin(S, f, 'tempo') < 2: return None
    try: return _guardar_dito(S, f, txt, p)
    except SystemExit:
        if conhece(f, 'tempo', 2): raise
        sys.exit(_V().MUDO)


def _guardar_dito(S, f, txt, p):
    resto = ' '.join(p[2:]); M = _M(); L = _L(); g = None
    for chave in (' se me acertarem', ' se eu cair', ' se chegar '):
        if chave in ' ' + resto:
            nome, q = (' ' + resto).split(chave, 1)
            if q.strip() and chave != ' se chegar ': _V().sobrou(q.strip())
            gat = chave.strip() + (' ' + q.strip() if chave == ' se chegar ' else ''); g = (nome.strip(), gat)
            break
    if not g: sys.exit('guardar o quê, e quando? `chamar guardar FEITIÇO se me acertarem | se chegar NOME | se eu cair`. Nada mudou.')
    k = next((k for k in f.get('feiticos') or () if T.chave_nome(M.nome(k)) == T.chave_nome(g[0]) or T.chave_nome(k) == T.chave_nome(g[0])), None)
    if not k: sys.exit(f'{f["nome"]} não sabe "{g[0]}". Nada mudou.')
    if T.FEITICOS[k]['grau'] >= M.GRAU5: sys.exit(f'{M.nome(k)} é grande demais para guardar. Nada mudou.')
    if g[1].startswith('se chegar '):
        o = L._quem_e(S['L'], g[1][10:])
        if not o: sys.exit(f'não há "{g[1][10:]}" na luta. Nada mudou.')
        g = (g[0], 'se chegar ' + o['nome']); alvo = o['nome']
    elif _TM().FEITICOS[k]['tipo'] in M.HOSTIS: sys.exit('feitiço contra alguém se guarda para `se chegar NOME`. Nada mudou.')
    else: alvo = f['nome']
    if f.get('vs_guarda'): sys.exit('já há um feitiço guardado. Nada mudou.')
    q = _custo(f, k)
    if f['mana'] < q: sys.exit(f'Mana que não chega: {q} pedidos, {f["mana"]} tidos. Nada mudou.')
    S['ordens'][f['nome']] = dict(acao='var', ac=['vs', 'guardar', [k, g[1], alvo]], diz=txt); return ''


# ---------- o dado dito (sorte 3) e o que se deve a ele no dia seguinte ----------
class _Dita:
    """o dado da luta com o primeiro d20 já dito"""
    def __init__(self, d, n): self._d, self._n = d, n
    def d(self, k):
        if k == 20 and self._n: n, self._n = self._n, None; return n
        return self._d.d(k)
    def __getattr__(self, a): return getattr(self._d, a)


def _lance(j, S, f, rola):
    L = _L(); n = f.pop('vs_dito', None)
    if n:
        era = L.D; L.D = _Dita(era, n)
        try: j2 = rola()
        finally: L.D = era
        L.diz(S, f"    o dado estava dito: {n}, e o lance dá {L._n(j2['total'])}"); return j2
    if f.pop('vs_azar', None):
        j2 = rola(); f['vs_azar_foi'] = True; pior = min(j, j2, key=lambda x: x['total'])
        L.diz(S, f"    o dado de ontem se paga: {L._n(j['total'])} e {L._n(j2['total'])}, fica o pior ({L._n(pior['total'])})"); return pior
    return None


@G.em('luta.dado', 44)
def _dado_dito(j, S, a, e, w, df, bon):
    if not (a.get('vs_dito') or a.get('vs_azar')): return None
    L = _L(); return _lance(j, S, a, lambda: L.jogada(bon, L.faixa_critico(w)))


@G.em('luta.lance', 44)
def _lance_dito(j, S, f, e, k, bon):
    if not (f.get('vs_dito') or f.get('vs_azar')): return None
    return _lance(j, S, f, lambda: _M().jogada(bon))


def texto(e, n):
    """a linha do foco como o jogador a lê: sem os códigos da tabela"""
    t = TF.FOCO.get(e, {}).get(n)
    if not t: return ''
    if t.startswith('hora'):
        h = TF.HORA[e]
        t = (f"o primeiro feitiço da essência na luta custa 1 de Mana a menos quando {h[0]}; fora disso, nada a menos" if e in TF.HORA_CURTA else f"o feitiço da essência custa 1 de Mana a menos; 2 quando {h[0]}; nada a menos quando {h[1]}") + t[4:]
    return TF.dito(t)


def texto_tool(e, n):
    t = TF.FERRAMENTA.get(e, {}).get(n)
    return TF.dito(t) if t else ''


def opcoes(S, f):
    """as opções de tela do foco: só páginas sabidas (f['vs_sabe_foco'], escrito em ficha.gente) e que servem agora. A ordem escrita é a que se digita inteira"""
    out = []; sabe = f.get('vs_sabe_foco') or ()
    for v, x in VERBOS.items():
        if f'{x["ess"]}/{x["n"]}' not in sabe or not serve_agora(S, f, v): continue
        al = [] if v == 'guardar' else _V()._alvo_de(S, f, v)
        if al is None: continue
        ordem = f'chamar {v}{_V()._em_nomes(al)}'
        if v == 'guardar': g = guarda_padrao(S, f); ordem = f'chamar guardar {_M().nome(g[0])} {g[1]}'
        out.append(dict(k='vs:' + v, nome=v, ordem=ordem, faz=TF.na_luta(texto(x['ess'], x['n'])), preco='1 ação' if x['acao'] else 'sem ação', pode=True, porque='', ess=x['ess'], uso='foco', n=x['n'], pede={'repetir': 'fere', 'dizer': 'lance'}.get(v)))
    for v in ('suspender', 'arriscar', 'poupar'):
        e, n = dict(suspender=('gelo', 2), arriscar=('sorte', 1), poupar=('fogo', 3))[v]
        if any(f'{e}/{m}' in sabe for m in range(n, 4)) and lin(S, f, e) >= n:
            quem = min(_L().de_pe(S, f['lado']), key=lambda o: (o is f, _L().dist(f, o), o['nome']))['nome']      # poupar: o amigo mais perto, ou ele mesmo
            out.append(dict(k='vs:' + v, nome=v, pede=dict(suspender='alvo', arriscar='lance', poupar='fogo')[v], ordem=v + (f' em {quem}' if v == 'poupar' else ''), faz=TF.na_luta(texto(e, n)), preco='sem ação', pode=True, porque='', ess=e, uso='foco', n=n))
    V = _V(); m = V._chamaveis(S, f, 'foco')
    if m and not conhece(f, VERBOS[m[0]]['ess'], VERBOS[m[0]]['n']): out += V._puxa(S, f, 'foco', 'o foco')
    return out


def _foge_do_gelo(S, f):
    """gelo 3: quem não é comandado sai da casa em que o feitiço congelado vai cair nesta rodada ou na próxima"""
    if not any(x[0] == f['x'] and x[1] - S['r'] <= 1 for x in S.get('vs_gelado') or ()): return None
    L = _L()
    if L._nao_anda(S, f): return None
    d = next((d for d in (-L.frente(f), L.frente(f)) if L._livre(S, f, f['x'] + d, d == L.frente(f)) == 'sim'), None)
    return ('anda', d, d != L.frente(f), None) if d is not None else None


def _derruba(S, f, k, o):
    """o feitiço de dano, no dado médio, derruba este alvo? (a conta do magia._dano, sem crítico nem pilha; não rola nem escreve)"""
    M = _M(); FE = _TM().FEITICOS; q = FE[k].get('dado')
    if not q: return False
    n, d = map(int, q.split('d')); c = (S['itens'].get(_chave_foco(S, f)) or {}).get('cat', 0)
    return n * (d + 1) / 2 * _TM().K * T.MULT[c] / M.guarda(S, o)[0] >= max(1, o['pv'])


PRIMEIRO = ('esperar', 'apagar', 'devolver', 'juntos', 'tempestade')      # o que vale a ação mesmo com o golpe final na mão


def _robo(S, f, fora=()):
    """quando o robô usa um verbo do foco: (verbo, alvos) ou None. Gente do mundo. O que pede Firmeza só se tenta com chance que preste (a mesma conta do dado)"""
    L = _L(); inim = L.inimigos(S, f)
    if not inim: return None
    M = _M(); FE = _TM().FEITICOS; perto = min(inim, key=lambda o: (L.dist(f, o), o['nome'])); canal = next((o for o in inim if o.get('canaliza')), None); d = L.dist(f, perto)
    meus = L.de_pe(S, f['lado']); mana_ = f.get('mana') or 0; sei = [k for k in f.get('feiticos') or () if k in FE]; dano = lambda k: FE[k]['tipo'] == 'dano' and T.FEITICOS[k]['grau'] < M.GRAU5; dano2 = lambda k: k in FE and dano(k)
    acaba = any(dano(k) and mana_ >= _custo(f, k) and any(L.dist(f, o) <= FE[k]['alc'] and _derruba(S, f, k, o) for o in inim) for k in sei)      # quem pode acabar com alguém agora não gasta a ação noutra coisa
    for v, x in VERBOS.items():
        if v in fora or not _pode(S, f, v) or acaba and x['acao'] and v not in PRIMEIRO or v == 'calar' and f.get('vs_calou') == S['r']: continue
        al = None
        if v == 'esperar': al = [canal] if canal else None
        elif v == 'apagar': al = [] if canal else None
        elif v in ('calar', 'dobrar', 'roubar a sorte', 'temperar'):
            c = [o for o in inim if (bool(o.get('feiticos')) if v in ('calar', 'temperar') else v != 'dobrar' or not o.get('feiticos') and not L.arma_de(S, o)['distancia'] and L.dist(f, o) >= 2) and (v == 'temperar' or chance(S, f, o) >= .4)]
            o = max(c, key=lambda o: (o['pvmax'], o['nome']), default=None)
            if o and S['r'] <= 2 and (v != 'roubar a sorte' or o['pvmax'] >= 2 * f['pvmax'] or not any(dano(k) and d <= FE[k]['alc'] for k in sei)): al = [o]      # (a sorte do outro só vale a ação contra quem é muito maior, ou com ninguém ao alcance)
        elif v == 'devolver': al = next(([o] for o in S['L'] if _em(S, f, v, o) is None), None)
        elif v == 'erguer': al = next(([o] for o in S['L'] if _em(S, f, v, o) is None and not o.get('bicho')), None)
        elif v in ('calar o lugar', 'abrir o vazio'): al = [] if any(o.get('feiticos') and L.dist(f, o) <= 3 for o in inim) and not any(o.get('feiticos') for o in meus) else None
        elif v == 'cercar': al = [] if len([o for o in inim if L.dist(f, o) <= 4]) >= 2 and f['pv'] * 2 < f['pvmax'] else None
        elif v == 'fechar': al = [] if any('passo-curto' in (o.get('feiticos') or ()) or 'chamar' in (o.get('feiticos') or ()) for o in inim) else None
        elif v == 'atar': al = inim[:2] if S['r'] == 1 and len(inim) >= 2 and all(chance(S, f, o) >= .6 for o in inim[:2]) else None
        elif v in ('repetir', 'dizer'):      # só com o feitiço à mão: o alvo ao alcance e a Mana das duas metades
            al = [] if any(dano(k) and d <= FE[k]['alc'] and mana_ >= _custo(f, k) + (_custo(f, k) // 2 if v == 'repetir' else 0) for k in sei) else None
        elif v == 'tempestade': al = [] if any('raio' in ess_do_feitico(k) and dano(k) for k in sei) and len(inim) >= 2 else None
        elif v == 'aprender':
            u = _viu_lancar(S, f); al = [] if u and dano2(u[1]) and T.FEITICOS[u[1]]['grau'] > max((T.FEITICOS[k]['grau'] for k in sei if dano(k)), default=0) else None
        elif v == 'juntos': al = next(([o, perto] for o in meus if o is not f and not o.get('controla') and _porque(S, f, v, [o, perto]) is None), None)
        elif v == 'marcar': al = [] if d >= 3 and f.get('vs_sombra') is None else None
        elif v == 'trocar': al = [] if d <= 1 and f.get('vs_sombra') is not None and abs(f['vs_sombra'] - perto['x']) >= 3 else None
        elif v == 'guardar': al = guarda_padrao(S, f) if S['r'] == 1 and d >= 3 and not f.get('vs_guarda') and not any(o.get('feiticos') or L.arma_de(S, o)['distancia'] for o in inim) else None      # (medida com a área 7: -8,5 entre magos) só enquanto eles ainda andam: contra quem fere de longe a ação e a Mana fazem falta
        if al is None or v != 'guardar' and _porque(S, f, v, al): continue
        return v, al if v == 'guardar' else [o['nome'] for o in al]
    return None


ROBO = {v: (lambda v: lambda S, f: (_robo(S, f) or (None,))[0] == v)(v) for v in VERBOS}


@G.em('luta.decide', 46)
def _decide(S, f, pagou):
    """quem o jogador não comanda usa o foco (a tupla é a da parte 1: ('vs', verbo, alvos))"""
    if not S.get('vs_focos') or f.get('controla') or not _focos(S, f): return None
    if (x := _foge_do_gelo(S, f)): return x
    fez = []
    while (r := _robo(S, f, fez)):
        if VERBOS[r[0]]['acao']: return ('vs', r[0], r[1])
        fez.append(r[0]); faz(S, f, r[0], r[1])      # o que não custa ação se faz já, e a escolha segue
    return None


# ====================================================================================================== A FERRAMENTA NA BANCADA
def na_bancada(E, pid, of, lid=None):
    """{essência: (nível, iid)} das ferramentas que a pessoa usa neste ofício (opostas descem um; o jogo conta uma vez)"""
    import oficio, tabelas_oficio as O
    if of not in O.FERRAMENTA_OFICIOS: return {}
    A = _A(); ES = _es(); out = {}; vistos = set()
    for x in oficio.ferramentas(E, pid, of).values():
        if not x or x[0] in vistos: continue
        vistos.add(x[0])
        for e, n, _ in ES.da_peca(A.vista(E, x[1])):
            if n > out.get(e, (0,))[0]: out[e] = (n, x[0])
    for e in list(out):
        o = ES.oposta(e)
        if e in out and o in out and out[e][0] >= 0:
            a, b = out[e], out.pop(o)
            if a[0] > 1: out[e] = (a[0] - 1, a[1])
            else: out.pop(e)
            if b[0] > 1: out[o] = (b[0] - 1, b[1])
    return out


def lin_tool(E, pid, of, e, ban=None):
    """(nível que vale, iid) da essência na bancada: o maior nível com linha no código"""
    x = (ban if ban is not None else na_bancada(E, pid, of)).get(e)
    if not x: return 0, None
    n = x[0]
    while n > 0 and n not in TF.FERRAMENTA[e]: n -= 1
    return n, x[1]


def custa_tool(E, pid, of, ban=None):
    """{essência: iid} das ferramentas cujo `custa` vale (parte de chefe não dada, ou núcleo)"""
    import tabelas_materiais as TMat; A = _A(); out = {}
    for e, (_, iid) in (ban if ban is not None else na_bancada(E, pid, of)).items():
        it = E['itens']['itens'].get(iid)
        if not it: continue
        v = A.vista(E, it); m = TMat.MATERIAL.get(v.get('materia_de'))
        if (m and m.get('de') == 'chefe' and not v.get('dada') and A.dose(v) and m.get('essencia') == e) or _es()._nucleo(v) == e: out[e] = iid
    return out


def soma(c, E, pid, o, parte, n, nome):
    """o que a ferramenta soma à conta (na mesa e no dado): nunca passa de +3 ao total; no Processo, dentro de PROCESSO_TETO"""
    import oficio, tabelas_essencias as TE
    ja = c.setdefault('vs_f', 0); n = max(-9, min(n, 3 - ja))
    if parte == 'processo':
        A = _A(); a, b = TE.PROCESSO_TETO; t = A.soma_do_trato(E, pid, o) if (o.get('peca') or {}).get('trato') else 0
        n = max(a - t, min(n, b - t))
    c['vs_f'] = ja + max(0, n); oficio.na_parte(c, parte, nome, n); return c


def anula(c, parte='processo'):
    """o 1 do dado desta parte não conta nos uns: a mesa (un_d) e o dado (partes) leem os dois"""
    x = next((y for y in c['partes'] if y['parte'] == parte), None)
    if not x: return c
    x['anula'] = True; u = dict(c.get('un_d') or ()); u['anula'] = tuple(sorted({*u.get('anula', ()), parte})); c['un_d'] = tuple(u.items()); return c


def _ceu(E, lid):
    import ceu
    return ceu.nome(E, lid)


def _base(b):
    A = _A(); n = str(b).partition(':')[0]
    m = A.MAT.get(n) if hasattr(A, 'MAT') else None
    return (m or {}).get('base') or n


def _marca(E, pid): return (E['gente'][pid].get('marca') or {})
def _vs(E, pid): return dict(_marca(E, pid).get('vs_banca') or {})


def _ban(E, pid, o):
    import oficio
    of = o.get('oficio')
    if not of: return None, None
    ban = na_bancada(E, pid, of, o.get('lugar'))
    return (of, ban) if ban else (of, None)


def _nome_tool(E, pid, e, cobra=''):
    """o nome da soma na conta da obra: a essência só com a página dela (a conta é da mesa, e a mesa não diz o que ele não sabe)"""
    if any(_V().sabe(E, pid, e, 'ferramenta', n) for n in (1, 2, 3)): return f'o que a ferramenta de {e} cobra' if cobra else f'a ferramenta de {e}'
    return 'a ferramenta cobra: ?' if cobra else 'a ferramenta: ?'


@G.em('obra.valor', 60)
def _valor(c, E, pid, o):
    of, ban = _ban(E, pid, o)
    if not ban: return None
    p = o.get('peca') or {}; fam = p.get('familia'); tipo = p.get('tipo'); miuda = tipo in ('amuleto', 'gazua') or fam == 'adaga'; mat = o.get('materia') or {}
    ajuda = any(k == 'ajudante' for y in c['partes'] for k, _ in y['mais'])
    L = lambda e: lin_tool(E, pid, of, e, ban)[0]
    if L('gelo') == 1: anula(c, 'materia')
    if L('raio') == 2: anula(c)
    if L('tempo') == 3 and o.get('vs_mao'):
        for q in ('materia', 'processo', 'tecnica'): soma(c, E, pid, o, q, 1, _nome_tool(E, pid, 'tempo') + ' (a mão de cima)')
    if ajuda and L('som') == 2: soma(c, E, pid, o, 'tecnica', 2, 'o martelo dá o compasso')
    if ajuda and L('elo') == 1: soma(c, E, pid, o, 'paciencia', 2, _nome_tool(E, pid, 'elo') + ' (com o ajudante)')
    if L('mente') == 1 and _vs(E, pid).get('ultima') == _assinatura(o): c['fx_mais'] = dict(c.get('fx_mais') or {}, prumo=(c.get('fx_mais') or {}).get('prumo', 0) + 1)
    metal = any(_base(b) == 'metal' for b in mat); couro = any(_base(b) in ('couro', 'madeira') for b in mat)
    for e, (parte, n, cond) in TF.BOM_CONTA.items():
        if not L(e): continue
        if cond and not dict(metal=metal, couro_madeira=couro, sozinho=not ajuda, outra=_vs(E, pid).get('ultima') != _assinatura(o), arma=tipo == 'arma', sem_nucleo=not o.get('nucleo'))[cond]: continue
        soma(c, E, pid, o, parte, n, _nome_tool(E, pid, e))
    for e, iid in custa_tool(E, pid, of, ban).items():
        if e not in TF.CUSTA_CONTA: continue
        parte, n, cond = TF.CUSTA_CONTA[e]
        if cond == 'couro_madeira' and not any(_base(b) in ('couro', 'madeira') for b in mat): continue
        if cond == 'miuda' and not miuda: continue
        if cond == 'ajudante' and not ajuda: continue
        if cond == 'repete' and _vs(E, pid).get('ultima') != _assinatura(o): continue
        if cond == 'nucleo' and not o.get('nucleo'): continue
        if cond == 'sozinho' and ajuda: continue
        soma(c, E, pid, o, parte, n, _nome_tool(E, pid, e, 'cobra'))
    return c


def _assinatura(o): p = o.get('peca') or {}; return f"{p.get('tipo')}/{p.get('familia') or p.get('forma') or p.get('material')}"


@G.em('obra.materia', 55)
def _materia(mat, E, pid, peca):
    """o custa da fome: come 1 de metal a mais em toda obra"""
    import oficio
    of = oficio.oficio_de(peca); ban = na_bancada(E, pid, of)
    if not ban or 'fome' not in custa_tool(E, pid, of, ban): return None
    k = next((k for k in mat if _base(k) == 'metal'), None)
    return None if k is None else dict(mat, **{k: mat[k] + 1})


@G.em('obra.abre', 55)
def _abre(E, pid, o, ef):
    of, ban = _ban(E, pid, o)
    if not ban: return
    d = 0; cus = custa_tool(E, pid, of, ban)
    if lin_tool(E, pid, of, 'peso', ban)[0] == 1 and o['pede'] >= 9: d -= 1
    if 'gelo' in cus and o['pede'] >= 9: d += 1
    if 'água' in cus and _ceu(E, o['lugar']) != 'chuva': d += 1
    if 'passagem' in cus and _est().sorte(E, f"vestes|martelo|{cus['passagem']}").randint(1, 12) == 1: d += 1
    if d: o['pede'] = max(1, o['pede'] + d); o['vs_blocos'] = d


@G.em('obra.recusa', 55)
def _recusa_obra(E, pid, o):
    if o.get('tipo') == 'conserto': return None
    of, ban = _ban(E, pid, o)
    if not ban or 'raio' not in custa_tool(E, pid, of, ban): return None
    if _ceu(E, o.get('lugar') or E['gente'][pid]['lugar']) == 'chuva': return 'sob chuva ninguém forja com esta ferramenta: o raio procura o martelo'
    return None


@G.em('obra.ate', 55)
def _ate(n, E, pid, o):
    """o custa do tempo: no dia seguinte a uma obra fechada, um bloco a menos"""
    of, ban = _ban(E, pid, o)
    if not ban or 'tempo' not in custa_tool(E, pid, of, ban) or n <= 0 or _vs(E, pid).get('fechou') != E['relogio']['dia'] - 1: return None
    return n - 1


@G.em('obra.bloco', 55)
def _bloco_obra(E, pid, o, i):
    of, ban = _ban(E, pid, o)
    if not ban: return []
    L = lambda e: lin_tool(E, pid, of, e, ban)[0]; cus = custa_tool(E, pid, of, ban); ef = []
    cansa = lambda n: ef.append(['pessoa', pid, 'cansaco', 'soma', n])
    if L('fogo') == 2 and not o.get('vs_dobrou') and o['pede'] >= 3 and o['blocos'] + 2 <= o['pede']:
        ef += [['obra', o['id'], 'vs_dobrou', 'poe', True], ['obra', o['id'], 'blocos', 'soma', 1]]
    if L('vento') == 1 and E['gente'][pid].get('cansaco', 0) > 0: cansa(-1)
    if L('tempo') == 1 and not o.get('vs_folga') and E['gente'][pid].get('cansaco', 0) > 0:
        ef.append(['obra', o['id'], 'vs_folga', 'poe', True]); cansa(-1)
    X = _X()
    for e in ('terra', 'espinho'):
        if e in cus: cansa(1); it = E['itens']['itens'][cus[e]]; X.cobrou(E, dict(it, dono=pid), 'cansaco', 1)
    return ef


@G.em('obra.nasce', 55)
def _nasce(E, pid, o, it):
    of, ban = _ban(E, pid, o)
    if not ban: return
    cus = custa_tool(E, pid, of, ban); mat = o.get('materia') or {}
    if lin_tool(E, pid, of, 'sombra', ban)[0]: it.pop('sinete', None); it.setdefault('historia', []).append('saiu da forja sem sinal de mão')
    if 'sal' not in cus and lin_tool(E, pid, of, 'sal', ban)[0] and it.get('dur') and any(_base(b) == 'metal' for b in mat):
        mais = max(1, it['dur'][1] // 10); it['dur'] = [it['dur'][0] + mais, it['dur'][1] + mais]
    if 'sal' in cus and it.get('dur') and any(_base(b) in ('couro', 'madeira') for b in mat):
        tira = max(1, it['dur'][1] // 10); it['dur'] = [max(1, it['dur'][0] - tira), it['dur'][1] - tira]; it.setdefault('historia', []).append(f'ressecou na forja: {tira} de durabilidade a menos')


@G.em('obra.fechou', 55)
def _fechou(E, pid, iid, o):
    """o que a ferramenta ensina, o que anota para o `custa`, e o corte na mão"""
    of, ban = _ban(E, pid, o)
    if not ban or o.get('tipo') not in ('forjar', 'ajustar', 'outro'): return []
    L = []; ef = []; dia = E['relogio']['dia']; V = _V()
    ef.append(['pessoa', pid, 'marca.vs_banca', 'poe', dict(_vs(E, pid), ultima=_assinatura(o), fechou=dia)])
    for e in ban:
        n = lin_tool(E, pid, of, e, ban)[0]
        if n and not V.sabe(E, pid, e, 'ferramenta', n): ef += V.ensina_ef(E, pid, e, 'ferramenta', n); L.append(f"O martelo se mostra: {texto_tool(e, n)}.")
    cus = custa_tool(E, pid, of, ban)
    tec = next((r for r in ((o.get('dados') or {}).get('partes') or []) if r.get('parte') == 'tecnica'), None)
    if 'sangue' in cus and tec and tec.get('dado') == [1]:
        ef.append(['ferida', pid, 'abre', 'braços', False]); L.append('A ferramenta cortou a mão: ferida leve no braço.'); _X().cobrou(E, dict(E['itens']['itens'][cus['sangue']], dono=pid), '=abriu nele uma ferida nos braços', 1)
    if ef: _aplica(E, pid, ef, 'a oficina')
    return L


def _aplica(E, pid, ef, texto, tipo='servico'):
    _est().aplica(E, tipo, ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{E['gente'][pid]['nome']}: {texto}")


@G.em('obra.mostra', 55)
def _mostra(E, pid, o):
    of, ban = _ban(E, pid, o)
    if not ban: return []
    V = _V(); L = []
    for e in ban:
        n = lin_tool(E, pid, of, e, ban)[0]
        if not n: continue
        if V.sabe(E, pid, e, 'ferramenta', n): L.append(f"Na bancada: {texto_tool(e, n)}.")
        else: L.append('Na bancada: ?' if n == 1 else 'O martelo quer outra coisa: ?')
    for e, iid in custa_tool(E, pid, of, ban).items():
        if V.sabe(E, pid, e, 'ferramenta', 1): L.append(f"Cobra: {TF.dito(TF.FERRAMENTA[e]['custa'])}.")
    if 'luz' in ban and lin_tool(E, pid, of, 'luz', ban)[0] == 1 and V.sabe(E, pid, 'luz', 'ferramenta', 1):
        A = _A()
        for b in o.get('materia') or {}:
            r = A.MAT.get(str(b).partition(':')[0])
            if r and r.get('defeito'): L.append(f"A luz mostra o defeito do {_est().nome_bem(b, E['gente'][pid])}: {r['defeito']}.")
    return L


# ====================================================================================================== OS PASSOS RUINS
class Passou(dict):
    """{pid: (modo, custo, frase)}; modo 'peça' | 'pobre' | 'limpa'. Verdadeiro só se TODOS passam de peça (a área 13 testa `w and w != 'pobre'`)"""
    def __bool__(self): return len(self) > 0 and all(x[0] == 'peça' for x in self.values())


def _cortes(E, pid):
    """os cortes que a pessoa usa: os das peças em uso e o da que veste por cima"""
    est = _est(); out = set(); p = est.pecas(E, pid)
    for it in [p['arma'], p['arma2'], p['escudo'], p['foco'], p['pescoco']] + p['veste']:
        if it and it.get('corte') and (it.get('dur') or [1])[0] > 0: out.add(it['corte'])
    k = _marca(E, pid).get('por_cima'); it = E['itens']['itens'].get(k) if k else None
    if it and it.get('dono') == pid and it.get('corte'): out.add(it['corte'])
    return out


def _materias(E, pid):
    p = _est().pecas(E, pid)
    return {it.get('materia_de') for it in p['veste'] if (it.get('dur') or [1])[0] > 0}


def _peca(E, pid, k):
    """o que da pessoa isenta do perigo k, ou ''"""
    r = TF.PASSOS[k]
    if set(r['cortes']) & _cortes(E, pid): return 'causa do corte da peça'
    if set(r['materias']) & _materias(E, pid): return 'causa da matéria da peça'
    V = _V()
    for e in r['ess']:
        if V.na_pele(E, pid, e, r['partes']) > 0: return 'causa da essência vestida'
    return ''


def _quanto(r, forte):
    cus = dict(r['custa']); return {q: v * forte for q, v in cus.items()}


def _diz_custo(E, pid, cus):
    p = E['gente'][pid]; L = []
    if 'cansaco' in cus: L.append(f"cansaço +{cus['cansaco']}")
    if 'pv' in cus: L.append(f"{max(1, int(cus['pv'] * p['pvmax']))} de PV ({int(cus['pv'] * 100)}% do máximo)")
    return ' e '.join(L)


def _sem_custo(E, pid): return E['gente'][pid].get('pvmax') is None


def _pvmax(E, pid):
    return int(E['gente'][pid].get('pvmax') or __import__('pessoas').ficha(_est().lutador(E, pid))['pvmax'])


def _sabe_passo(E, pid, k): import caderno as C; return bool(pid) and C.sabe(E['gente'][pid], f'hab/passo-{k}')


def _ensina_passo(E, pid, k):
    """[efeitos] da página do passo ruim (o que passa sem pagar), a quem joga: passou com a peça, ou alguém dali contou"""
    if not pid or not E['gente'][pid].get('jogador') or _sabe_passo(E, pid, k): return []
    import caderno as C; r = TF.PASSOS[k]; return C.aprende(E, pid, f'hab/passo-{k}', f"{_cap(r['nome'])}: {r['sinal']}. Passa sem pagar: {r['peca']}.")


def quem_e_dali(E, lid):
    """[pid] de quem conhece o lugar: a gente que mora nele ou, sem gente nele, a do povoado mais perto por onde se chega"""
    est = _est(); eu = est.eu(E); ja = {lid}; roda = [lid]; Ls = E['lugares']; mora = {}
    for q, p in E['gente'].items():
        if q != eu and p.get('estado') == 'vivo' and not est.fora(E, q): mora.setdefault(p.get('lugar'), []).append(q)
    while roda:
        if (achou := sorted(q for x in roda for q in mora.get(x, ()))): return achou
        prox = []
        for x in roda:
            l = Ls.get(x) or {}
            for y in [*(l.get('ponta') or ()), *(l.get('vizinhos') or ()), *([l['passa']] if l.get('passa') else [])] + [k for k, z in Ls.items() if isinstance(z, dict) and (x in (z.get('vizinhos') or ()) or x in (z.get('ponta') or ()) or z.get('passa') == x)]:
                if y in Ls and y not in ja: ja.add(y); prox.append(y)
        roda = prox
    return []


def conta_passo(E, pids, k, forte=1, cego=False):
    """[(pid, modo, custo, frase)] a conta por pessoa ANTES de ir: 'peça' (nada), 'pobre' (gasta um bem) ou 'limpa' (paga). Não grava nada. `cego`: a conta de quem não tem a página, sem dizer que peça isenta (nem que alguma isenta)"""
    r = TF.PASSOS[k]; est = _est(); out = []; grupo_pago = None
    carga = {p: dict(E['gente'][p].get('carga') or {}) for p in pids}
    if k == 'ouvido' and not cego and any(_peca(E, p, k) == 'causa da essência vestida' for p in pids):     # silêncio em um basta
        return [(p, 'peça', {}, 'passa calado') for p in pids]
    for pid in pids:
        nome = E['gente'][pid]['nome']; o_que = '' if cego else _peca(E, pid, k)
        if o_que: out.append((pid, 'peça', {}, f'{nome}: passa sem pagar, por {o_que}')); continue
        pb = r['pobre']
        if pb and forte < 2:
            bem, n, por = pb
            if por == 'grupo':
                if grupo_pago: out.append((pid, 'pobre', {}, f'{nome}: vai no {est.nome_bem(bem)} do grupo')); continue
                dono = next((q for q in [pid] + pids if carga[q].get(bem, 0) >= n), None)
                if dono: carga[dono][bem] -= n; grupo_pago = dono; out.append((pid, 'pobre', dict(bem={bem: n}, de=dono), f"{nome}: o grupo gasta {n} de {est.nome_bem(bem)} de {E['gente'][dono]['nome']}")); continue
            elif carga[pid].get(bem, 0) >= n:
                carga[pid][bem] -= n; out.append((pid, 'pobre', dict(bem={bem: n}, de=pid), f'{nome}: gasta {n} de {est.nome_bem(bem)}')); continue
        cus = _quanto(r, forte)
        if 'pv' in cus: cus = dict(cus, pvn=max(1, int(cus['pv'] * _pvmax(E, pid))))
        txt = f"cansaço +{cus['cansaco']}" if 'cansaco' in cus else f"{cus['pvn']} de PV"
        out.append((pid, 'limpa', cus, f'{nome}: de cara limpa, {txt}'))
    return out


def passa(E, pids, k):
    """por pessoa, a porta por onde passa (a peça, o jeito pobre ou de cara limpa). Verdadeiro só se todos passam de peça"""
    if k not in TF.PASSOS: return Passou()
    return Passou({p: (m, c, f) for p, m, c, f in conta_passo(E, pids, k)})


def _ermo_ou_estrada(E, l): return bool(l) and not l.get('pop')


def perigo(E, lid):
    """(k, forte) | None: o perigo deste lugar agora. Nenhum nos lugares da área 13; um só por lugar"""
    est = _est(); l = E['lugares'].get(lid)
    if not l: return None
    k = None; forte = 1
    g = l.get('regra')
    if isinstance(g, dict) and g.get('k') in TF.PASSOS: k, forte = g['k'], g.get('forte', 1)
    import terras
    t13 = terras.regra(E, lid) is not None
    if not k and not t13:
        v = (E['mundo'].get('oculto') or {}).get(f'vestes/passo/{lid}')
        if isinstance(v, dict) and v.get('k') in TF.PASSOS:
            k, forte = v['k'], v.get('forte', 1)
            if v.get('noite') and E['relogio']['bloco'] not in __import__('tabelas_mundo').ESCUROS: k = None
    if not k and not l.get('pop'):
        c = _ceu(E, lid)
        if c == 'chuva':
            import ceu, tabelas_mundo as M
            agora = est.agora(E)
            if all(ceu.nome(E, lid, t) == 'chuva' for t in (agora - M.BLOCOS_DIA, agora - 2 * M.BLOCOS_DIA) if t >= 0) and agora >= 2 * M.BLOCOS_DIA: k = 'chuva'
        elif c == 'calor': k = 'calor'
    return (k, forte) if k else None


def _grupo(E, pid):
    m = _marca(E, pid); g = [pid]
    for q in ('viagem', 'caca', 'masmorra'):
        s = m.get(q)
        if isinstance(s, dict): g += [c for c in s.get('com') or () if c in E['gente']]
    return [c for c in dict.fromkeys(g) if E['gente'][c]['estado'] == 'vivo']


def cobra_passo(E, pid, lid, pids=None):
    """aplica o passo de UM bloco: cada um com o nome e o número. O de PV nunca mata: para em 1"""
    x = perigo(E, lid)
    if not x: return []
    k, forte = x; r = TF.PASSOS[k]; pids = pids or _grupo(E, pid); ef = []; L = []
    for q, modo, cus, frase in conta_passo(E, pids, k, forte):
        L.append(frase)
        if modo == 'pobre' and cus:
            ef += [['pessoa', cus['de'], 'carga.' + b, 'soma', -n] for b, n in cus['bem'].items()]
        elif modo == 'limpa':
            if 'cansaco' in cus: ef.append(['pessoa', q, 'cansaco', 'soma', cus['cansaco']])
            if 'pvn' in cus:
                p = E['gente'][q]; atual = p.get('pv') if p.get('pv') is not None else _pvmax(E, q)
                tira = max(0, min(cus['pvn'], atual - 1))
                if tira: ef.append(['pessoa', q, 'pv', 'soma', -tira])
                if tira < cus['pvn']: L[-1] += f' (para em 1 de PV: {tira})'
    eu = _est().eu(E)
    if eu in pids and any(m == 'peça' for _, m, _, _ in conta_passo(E, pids, k, forte)): ef += _ensina_passo(E, eu, k)
    if ef: _aplica(E, pid, ef, f"atravessa {r['nome']}")
    return [f"{_cap(r['nome'])}: {r['sinal']}."] + L if L else []


def _cap(s): return s[:1].upper() + s[1:]


def _visto(E, pid, lid): return lid in (_marca(E, pid).get('vs_visto') or {})


def _marca_visto(E, pid, lid):
    _aplica(E, pid, [['pessoa', pid, 'marca.vs_visto', 'poe', dict(_marca(E, pid).get('vs_visto') or {}, **{lid: E['relogio']['dia']})]], 'vê o que o lugar pede')


def _aviso(E, pid, lid, k, forte, pids, como='por bloco na estrada; uma vez a cada entrada no ermo ou na masmorra'):
    r = TF.PASSOS[k]
    L = [f"{_cap(r['sinal'])}: {r['nome']}. Antes de cobrar, a conta ({como}):"]
    sabe = _sabe_passo(E, _est().eu(E), k)
    L += [f"  {fr}" for _, _, _, fr in conta_passo(E, pids, k, forte, cego=not sabe)]
    pobre = f"; o jeito pobre: {r['pobre'][1]} de {_est().nome_bem(r['pobre'][0])}" if r['pobre'] and forte < 2 else ''
    L.append(f"  quem passa sem pagar: {r['peca']}{pobre}." if sabe else f"  quem passa sem pagar: ? (o que alguém veste pode mudar esta conta){pobre}.")
    return L


def _chega(E, pid, lid, v=None):
    """o ponto do ermo e da estrada: a 1ª vez num lugar só mostra o preço (e a estrada para); dali em diante cobra"""
    if E['gente'][pid]['estado'] != 'vivo': return []
    x = perigo(E, lid)
    if not x: return []
    pids = _grupo(E, pid)
    if _visto(E, pid, lid): return cobra_passo(E, pid, lid, pids)
    _marca_visto(E, pid, lid)
    if all(m == 'peça' for _, m, _, _ in conta_passo(E, pids, x[0], x[1])): return cobra_passo(E, pid, lid, pids)      # ninguém paga: diz-se por quê, e a página fica
    if v is not None and v.get('feitos', 0) >= v.get('longe', 1):       # a estrada já andou toda: não há o que preparar nem parar; a conta fica dita para a próxima
        L = _aviso(E, pid, lid, x[0], x[1], pids, 'por bloco de estrada')
        return [L[0].replace('Antes de cobrar, a conta', 'Da próxima vez que passar por ali, a conta')] + L[1:]
    if v is not None: v['parou'] = f"o caminho pede preparo ({TF.PASSOS[x[0]]['nome']})"
    return _aviso(E, pid, lid, x[0], x[1], pids, 'por bloco de estrada' if v is not None else 'uma vez a cada entrada')


@G.em('viagem.bloco', 60)
def _viagem_bloco(E, pid, v): return _chega(E, pid, v.get('estrada'), v)


@G.em('ermo.entra', 60)
def _ermo_entra(E, pid, lid): return _chega(E, pid, lid)


def dia_ef(E, pid): return []          # nada do foco nem da bancada se repete a cada bloco


def volta_ef(E, S, f, pid, ja):
    """a volta: a tempestade que se soltou, o dado que se pagou e o feitiço que se aprendeu (o custa do foco vai por f['mat_conta'], que a parte 1 cobra)"""
    k = f.get('foco'); iid = (S['itens'].get(k) or {}).get('id') if isinstance(k, str) else None; ef = []; mk = E['gente'][pid].get('marca') or {}
    if f.get('vs_trovejou'):
        if E['gente'][pid].get('jogador'): ef.append(['pessoa', pid, 'marca.vs_tempestade', 'poe', None])
        elif iid in E['itens']['itens']: ef += _V().usa_ef(E, iid, 'mundo/raio/3', ja)
    if f.get('vs_azar_foi'): ef.append(['pessoa', pid, 'marca.vs_azar', 'poe', E['relogio']['dia']])
    if (a := f.get('vs_aprendido')) and iid in E['itens']['itens'] and mk.get('vs_aprendido') != dict(k=a, iid=iid): ef.append(['pessoa', pid, 'marca.vs_aprendido', 'poe', dict(k=a, iid=iid)])
    return ef


def _foco_mundo(E, pid):
    """(iid, {essência: nível}) do foco que a pessoa leva na mão, no mundo; (None, {}) sem ele"""
    ES = _es()
    for it, v in _V()._pecas_de(E, pid):
        if ES.uso_da_peca(v) == 'foco': return it['id'], {e: n for e, n, _ in ES.da_peca(v)}
    return None, {}


@G.em('ficha.gente', 75)
def _ficha(E, p, F):
    """o que a luta precisa do mundo: a noite, e as páginas do foco que o jogador sabe (só de quem tem foco)"""
    if not G.vale(E) or not p.get('jogador') and not any(it.get('dono') == p.get('id') and it.get('uso') == 'foco' for it in E['itens']['itens'].values()): return
    import tabelas_mundo as M
    F['vs_noite'] = E['relogio']['bloco'] in M.ESCUROS
    V = _V(); pid = p.get('id') or F.get('id'); mk = p.get('marca') or {}
    if pid in E['gente']:
        iid, lv = _foco_mundo(E, pid)
        if lv.get('raio') == 3 and (mk.get('vs_tempestade') == iid if p.get('jogador') else not V.usado(E, iid, 'mundo/raio/3', TF.VEZ_CEU)): F['vs_tempestade'] = True      # a gente do mundo não perde temporal: a dela só espera os 30 dias
        if lv.get('sorte') == 3 and mk.get('vs_azar') != E['relogio']['dia'] and V.usado(E, iid, 'foco/sorte/3', 2) and not V.usado(E, iid, 'foco/sorte/3', 1): F['vs_azar'] = True
        a = mk.get('vs_aprendido')
        if lv.get('mente') == 3 and isinstance(a, dict) and a.get('iid') == iid and a.get('k') in T.FEITICOS and a['k'] not in (F.get('feiticos') or ()): F['feiticos'] = list(F.get('feiticos') or ()) + [a['k']]; F['vs_aprendido'] = a['k']
    if p.get('jogador'):
        pid = p.get('id') or _est().eu(E)
        F['vs_sabe_foco'] = [f'{e}/{n}' for e in TF.FOCO for n in (1, 2, 3) if n in TF.FOCO[e] and V.sabe(E, pid, e, 'foco', n)]


# ====================================================================================================== A ENTRADA E OS COMANDOS
def entrada_ef(E):
    """os passos ruins nos ermos de hoje, por nome; o que não existe se pula"""
    out = []; ef = []
    for nome, k in TF.ONDE_HOJE:
        for lid, l in E['lugares'].items():
            if nome.lower() in str(l.get('nome', '')).lower():
                ef.append(['mundo', 'oculto', f'vestes/passo/{lid}', 'poe', dict(k=k, forte=1, **({'noite': True} if nome == 'Coval do Vento' else {}))])
    # o passo que não achou o seu nome neste mundo vai pelo chão: um ermo (ou masmorra) que se pareça, senão um ermo qualquer, sempre o mesmo para o mesmo mundo
    import terras
    ja = {x[2].split('/')[-1] for x in ef}; feitos = {x[4]['k'] for x in ef}
    livres = sorted(q for q, l in E['lugares'].items() if l.get('tipo') in ('ermo', 'masmorra') and not l.get('pop') and q not in ja and terras.regra(E, q) is None)
    for k, palavras in TF.ONDE_PARECE:
        if k in feitos or not livres: continue
        cabem = [q for q in livres if any(w in str(E['lugares'][q].get('nome', '')).lower() for w in palavras)] or [q for q in livres if E['lugares'][q].get('tipo') == 'ermo'] or livres
        q = cabem[_est().sorte_fixa(E, f'vestes|passo|{k}').randrange(len(cabem))]; livres.remove(q)
        ef.append(['mundo', 'oculto', f'vestes/passo/{q}', 'poe', dict(k=k, forte=1)])
    if ef: out.append(('gera', ef, '(segredo do Mestre) os lugares que pedem preparo', None))
    return out


def _args(a):
    op = dict(x.split('=', 1) for x in a if '=' in x); return [x for x in a if '=' not in x], op


def _meu(E, pid, iid):
    it = E['itens']['itens'].get(iid)
    if not it or it.get('dono') != pid: sys.exit(f'não há peça sua "{iid}". Nada mudou.')
    return it


def c_caminho(E, a):
    """`vestes.py caminho LUGAR [com=ID,ID] [pergunta=ID]`: a conta por pessoa antes de ir (não grava). Do lugar que ele nunca viu cobrar, nada se conta: pergunta-se a quem é dali (1 bloco)"""
    pos, op = _args(a); est = _est(); pid = est.pessoa_dita(E, op.get('quem')); ps = lambda q: E['gente'][q]
    if not pos: sys.exit('uso: `vestes.py caminho LUGAR [com=ID,ID] [pergunta=ID]`. Nada mudou.')
    nome = ' '.join(pos).lower(); lid = next((k for k, l in E['lugares'].items() if k == nome or str(l.get('nome', '')).lower() == nome), None)
    if not lid: sys.exit(f'não há o lugar "{" ".join(pos)}". Nada mudou.')
    vao = [c for c in dict.fromkeys((op.get('com') or '').split(',')) if c and c != pid]
    if (errado := next((c for c in vao if c not in E['gente']), None)): sys.exit(f'não há ninguém com o id "{errado}". Nada mudou.')
    pids = [pid] + vao; o_lugar = E['lugares'][lid]['nome']; contou = []
    if (q := op.get('pergunta')):
        import ato, gente
        p = est.presente(E, pid, 'perguntar do caminho')
        if q not in E['gente'] or q == pid or ps(q)['estado'] != 'vivo' or est.onde(E, q) != est.onde(E, pid): sys.exit(f'não há aqui "{q}" a quem perguntar. Nada mudou.')
        if q not in quem_e_dali(E, lid): sys.exit(f"{ps(q)['nome']} não é dali e não sabe. {_dali(E, pid, lid)} Nada mudou.")
        if gente.opiniao(E, q, pid)[0] < 0: sys.exit(f"{ps(q)['nome']} não gosta de {p['nome']} e não conta. Nada mudou.")
        x = perigo(E, lid)
        n, pq = ato.passa(E, pid, 1, 'servico', esforco='leve', com=(q,), texto=f"{p['nome']} pergunta a {ps(q)['nome']} do caminho", mais=lambda i: [['pessoa', pid, 'marca.vs_contado', 'poe', dict(_marca(E, pid).get('vs_contado') or {}, **{lid: E['relogio']['dia']})]] + (_ensina_passo(E, pid, x[0]) if x else []))
        if not n: sys.exit(f'a conversa não aconteceu: {pq}. Nada mudou.')
        contou = [f"{ps(q)['nome']} conta (1 bloco):"]
    eu = est.eu(E)
    if E['gente'][eu].get('lugar') != lid and not _visto(E, eu, lid) and lid not in (_marca(E, eu).get('vs_contado') or {}): return f"{_cap(o_lugar)}: ? Ele nunca viu o que aquele chão pede de quem passa. {_dali(E, pid, lid)}"
    x = perigo(E, lid)
    return '\n'.join(contou + (_aviso(E, pid, lid, x[0], x[1], pids) if x else ['Ali, hoje, ninguém cobra pela roupa que veste.']))


def _dali(E, pid, lid):
    """onde achar quem conhece o lugar (e quem deles está aqui)"""
    est = _est(); L = quem_e_dali(E, lid)
    if not L: return 'Ninguém mora perto: só indo ver.'
    aqui = [q for q in L if est.onde(E, q) == est.onde(E, pid)]
    if aqui: return f"Pergunte a quem é dali: {', '.join(E['gente'][q]['nome'] + ' (' + q + ')' for q in aqui[:3])}, com `vestes.py caminho {lid} pergunta={aqui[0]}` (1 bloco)."
    return f"Pergunte a quem é dali, {est.em(E, E['gente'][L[0]]['lugar'])}, com `vestes.py caminho {lid} pergunta=ID` (1 bloco)."


def _nega_lei(E, pid, ess, q):
    """a recusa da lei do foco: o porquê só a quem tem a página"""
    sys.exit(q if _V().sabe(E, pid, ess, 'foco', 3) else 'nada no que ele leva na mão responde a isso agora. Nada mudou.')


def _lei_do_foco(E, a, ess, o_que):
    op = _args(a)[1]; est = _est(); pid = est.pessoa_dita(E, op.get('quem')); p = est.presente(E, pid, o_que); iid, lv = _foco_mundo(E, pid)
    if lv.get(ess) != 3: _nega_lei(E, pid, ess, 'nada no que ele leva na mão responde a isso. Nada mudou.')
    return pid, p, iid, op, [] if _V().sabe(E, pid, ess, 'foco', 3) else _V().ensina_ef(E, pid, ess, 'foco', 3)


def c_guarda(E, a):
    """`vestes.py guarda` (raio 3): o temporal que está no céu entra no foco; uma vez a cada 30 dias"""
    pid, p, iid, op, ensina = _lei_do_foco(E, a, 'raio', 'guardar a tempestade'); V = _V(); lid = _est().onde(E, pid)
    nega = lambda q: _nega_lei(E, pid, 'raio', q)
    if (p.get('marca') or {}).get('vs_tempestade') == iid: nega('o foco já está cheio de tempestade. Nada mudou.')
    if V.usado(E, iid, 'mundo/raio/3', TF.VEZ_CEU): nega(f'o foco ainda não aceita outra (uma vez a cada {TF.VEZ_CEU} dias). Nada mudou.')
    if _ceu(E, lid) != 'chuva': nega('não chove aqui agora: sem temporal não há o que guardar. Nada mudou.')
    _aplica(E, pid, V.usa_ef(E, iid, 'mundo/raio/3') + [['pessoa', pid, 'marca.vs_tempestade', 'poe', iid]] + ensina, 'guarda a tempestade no foco')
    return f"{p['nome']} ergue o foco e o trovão entra nele. Está guardado: na luta a céu aberto, `chamar tempestade` solta."


def c_marca(E, a):
    """`vestes.py marca` (passagem 3): uma das duas pontas do caminho; um bloco"""
    pid, p, iid, op, ensina = _lei_do_foco(E, a, 'passagem', 'marcar o chão'); lid = p['lugar']; tem = [x for x in (p.get('marca') or {}).get('vs_marcas') or [] if x in E['lugares']]
    if lid in tem: _nega_lei(E, pid, 'passagem', 'a marca já está aqui. Nada mudou.')
    novo = (tem + [lid])[-2:]; est = _est()
    __import__('ato').passa(E, pid, 1, 'servico', esforco='leve', texto=f"{p['nome']} marca um pedaço de chão {est.de(E, lid)}", mais=lambda i: [['pessoa', pid, 'marca.vs_marcas', 'poe', novo]] + ensina)
    fora = [x for x in tem if x not in novo]
    return f"A marca fica {est.em(E, lid)} (um bloco)." + (f" A que estava {est.em(E, fora[0])} se apaga: são duas." if fora else '') + (f" O caminho está pronto: `vestes.py abre`, de {est.em(E, novo[0])} a {est.em(E, novo[1])}, ou de volta." if len(novo) == 2 else ' Falta a outra ponta.')


def c_abre(E, a):
    """`vestes.py abre [com=ID,ID]` (passagem 3): do lugar marcado onde está ao outro"""
    pid, p, iid, op, ensina = _lei_do_foco(E, a, 'passagem', 'abrir o caminho'); V = _V(); est = _est(); lid = p['lugar']; tem = [x for x in (p.get('marca') or {}).get('vs_marcas') or [] if x in E['lugares']]
    nega = lambda q: _nega_lei(E, pid, 'passagem', q)
    if lid not in tem or len(tem) < 2: nega('o caminho se abre de um lugar marcado para o outro: faltam as duas marcas, ou ele não está numa delas (`vestes.py marca`). Nada mudou.')
    if V.usado(E, iid, 'mundo/passagem/3', TF.VEZ_CEU): nega(f'o caminho ainda não se abre outra vez (uma vez a cada {TF.VEZ_CEU} dias). Nada mudou.')
    teto = est.mana_max(p) or 0
    if not teto or (p.get('mana') if p.get('mana') is not None else teto) * 2 < teto: nega('o caminho leva a Mana toda, e pede ao menos metade dela. Nada mudou.')
    vao = [pid] + [c for c in dict.fromkeys((op.get('com') or '').split(',')) if c and c != pid]
    if len(vao) > 6: sys.exit('passam seis, contando quem abre. Nada mudou.')
    for c in vao[1:]:
        if c not in E['gente'] or E['gente'][c]['estado'] != 'vivo' or est.onde(E, c) != lid: sys.exit(f'"{c}" não está aqui com ele. Nada mudou.')
    para = next(x for x in tem if x != lid); import gente
    for c in vao:                                                   # o caminho não é fuga: o detido, o expulso e o cartaz seguram aqui como na estrada
        if c != pid and est.fora(E, c): sys.exit(f"{E['gente'][c]['nome']} não está livre para ir. Nada mudou.")
        if (nao := G.primeiro('viagem.recusa', E, c, lid, para)): sys.exit(f'{nao} Nada mudou.')
    atras = min(((gente.opiniao(E, k, pid)[0], k) for k, q in E['gente'].items() if k not in vao and q['estado'] == 'vivo' and q.get('lugar') == lid and est.onde(E, k) == lid and not est.fora(E, k) and not q.get('papel') and not q.get('jogador')), default=(0, None))
    atras = atras[1] if atras[0] <= -5 else None; todos = vao + ([atras] if atras else [])
    __import__('ato').passa(E, pid, 1, 'servico', esforco='leve', texto=f"{p['nome']} abre um caminho {est.de(E, lid)}", com=vao[1:], para=False)
    if E['gente'][pid]['estado'] != 'vivo': return 'O caminho não se abriu.'
    est.aplica(E, 'viagem', [['pessoa', pid, 'mana', 'poe', 0]] + V.usa_ef(E, iid, 'mundo/passagem/3') + ensina + [['pessoa', c, 'lugar', 'poe', para] for c in todos], onde=lid, quem=todos, texto=f"{p['nome']} abre um caminho {est.de(E, lid)} para {E['lugares'][para]['nome']}")
    return f"O chão marcado se dobra, e do outro lado está {E['lugares'][para]['nome']}: {', '.join(E['gente'][c]['nome'] for c in vao)} {'passa' if len(vao) == 1 else 'passam'} (um bloco, a Mana toda; outra vez, só daqui a {TF.VEZ_CEU} dias)." + (f" {E['gente'][atras]['nome']}, que não gosta dele, viu o caminho aberto e passou atrás." if atras else '')


def c_entrega(E, a):
    """`vestes.py entrega BEM PID`: passa o que o jeito pobre gasta da sua carga para a do companheiro"""
    pos, op = _args(a); est = _est(); pid = est.pessoa_dita(E, op.get('quem'))
    if len(pos) < 2: sys.exit('uso: `vestes.py entrega BEM PID`. Nada mudou.')
    bem, para = ' '.join(pos[:-1]), pos[-1]
    if para not in E['gente'] or para == pid or E['gente'][para]['estado'] != 'vivo': sys.exit('para quem? Nada mudou.')
    est.presente(E, pid, 'entregar')
    if E['gente'][para]['lugar'] != E['gente'][pid]['lugar']: sys.exit(f"{E['gente'][para]['nome']} não está aqui. Nada mudou.")
    bem = next((b for b in E['gente'][pid].get('carga') or {} if b == bem or est.nome_bem(b) == bem), None)
    if not bem or E['gente'][pid]['carga'][bem] < 1: sys.exit('você não leva isso. Nada mudou.')
    est.aplica(E, 'servico', [['pessoa', pid, 'carga.' + bem, 'soma', -1], ['pessoa', para, 'carga.' + bem, 'soma', 1]], onde=E['gente'][pid]['lugar'], quem=[pid, para], texto=f"{E['gente'][pid]['nome']} entrega {est.nome_bem(bem)} a {E['gente'][para]['nome']}")
    return f"Passou 1 de {est.nome_bem(bem)} a {E['gente'][para]['nome']}."


def c_come(E, a):
    """`vestes.py come IID`: a ferramenta de fome come uma peça velha e se conserta inteira"""
    pos, op = _args(a)
    return _lavra(E, ['fome'] + pos + ([f"quem={op['quem']}"] if 'quem' in op else []) + [x for x in a if x == 'sim'])


def c_lavra(E, a): return _lavra(E, a)


PEDE_LAVRA = dict(luz=3, vida=2, sangue=1, fome=1, tempo=3)


def _lavra(E, a):
    """sem a página, nem a recusa nem o aviso contam efeito, custo ou condição: uma frase só para cada, igual nas cinco. O `sim` continua pedido antes de qualquer gasto"""
    pos, op = _args(a); e = next((x for x in pos if x in PEDE_LAVRA), None)
    pid = _est().pessoa_dita(E, op.get('quem'))
    if not e or _V().sabe(E, pid, e, 'ferramenta', PEDE_LAVRA[e]): return _lavra_conta(E, a)
    import copy
    try: r = _lavra_conta(E if 'sim' in pos else copy.deepcopy(E), a)
    except SystemExit: sys.exit('a ferramenta não responde a isso agora. Nada mudou.')
    return r if 'sim' in pos else '? A ferramenta parece responder a isso. Não se sabe o que faz nem o que cobra: o que você apontar pode se perder, e pode custar do seu corpo. Diga `sim` para tentar.'


def _lavra_conta(E, a):
    """`vestes.py lavra ESSÊNCIA [IID|OBRA] [sim] [quem=ID]`: sem `sim`, diz o que gasta; com `sim`, faz"""
    pos, op = _args(a); sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']; est = _est(); pid = est.pessoa_dita(E, op.get('quem')); est.presente(E, pid, 'trabalhar na bancada')
    if not pos or pos[0] not in PEDE_LAVRA: sys.exit('uso: `vestes.py lavra ESSÊNCIA [IID|OBRA] [sim]`. Nada mudou.')
    e = pos[0]; alvo = pos[1] if len(pos) > 1 else None; p = E['gente'][pid]
    ban = {}
    for of in ('forja', 'couro'):
        for k, v in na_bancada(E, pid, of).items():
            if v[0] > ban.get(k, (0,))[0]: ban[k] = v
    n, iid = lin_tool(E, pid, 'forja', e, ban)
    pede = PEDE_LAVRA[e]
    if n < pede: sys.exit('o martelo não responde. Nada mudou.')
    V = _V(); dia = E['relogio']['dia']
    ensina = lambda: [] if V.sabe(E, pid, e, 'ferramenta', pede) else V.ensina_ef(E, pid, e, 'ferramenta', pede)
    if e == 'luz':
        it = _meu(E, pid, alvo) if alvo else sys.exit('qual peça? Nada mudou.')
        if V.usado(E, iid, 'lavra/luz/3', TF.VEZ_TOOL): sys.exit('a ferramenta já leu uma história: espere. Nada mudou.')
        if not sim: return f"Ler a história de {it['nome']} gasta o uso da ferramenta por {TF.VEZ_TOOL} dias. Diga `sim` para fazer."
        _aplica(E, pid, V.usa_ef(E, iid, 'lavra/luz/3') + ensina(), 'lê uma peça')
        return '\n'.join([f"{it['nome']}:"] + [f'  {h}' for h in (it.get('historia') or ['ninguém anotou nada'])])
    if e == 'vida':
        it = _meu(E, pid, alvo) if alvo else sys.exit('qual peça? Nada mudou.')
        falta = it['dur'][1] - it['dur'][0]
        if falta <= 0: sys.exit(f"{it['nome']} não precisa de conserto. Nada mudou.")
        if V.usado(E, iid, 'lavra/vida/2', 1): sys.exit('hoje a ferramenta já consertou. Nada mudou.')
        q = max(1, falta // 2)
        import oficio
        if (nao := oficio.recusa_conserto(E, pid, it, q)): sys.exit(str(nao))
        if not sim: return f"Conserta {q} pontos de {it['nome']} sem matéria; uma por dia. Diga `sim` para fazer."
        _aplica(E, pid, [['item', alvo, 'dur', 'soma', q]] + V.usa_ef(E, iid, 'lavra/vida/2') + ensina(), f'conserta {it["nome"]}')
        G.avisa('conserto', E, pid, alvo, q)
        return f"{it['nome']}: +{q} de durabilidade ({E['itens']['itens'][alvo]['dur'][0]}/{it['dur'][1]})."
    if e == 'fome':
        it = _meu(E, pid, alvo) if alvo else sys.exit('qual peça velha? Nada mudou.')
        tool = E['itens']['itens'][iid]; falta = tool['dur'][1] - tool['dur'][0]
        if alvo == iid or it.get('uso') or it['tipo'] == 'nucleo' or it.get('encantos') or it.get('nome_proprio'): sys.exit('essa peça a ferramenta não come. Nada mudou.')
        if falta <= 0: sys.exit('a ferramenta está inteira. Nada mudou.')
        if not sim: return f"A ferramenta come {it['nome']} (some para sempre) e volta inteira (+{falta}). Diga `sim` para fazer."
        _aplica(E, pid, [['item', alvo, 'some'], ['item', iid, 'dur', 'soma', falta]] + ensina(), f"a ferramenta come {it['nome']}")
        return f"{it['nome']} sumiu; a ferramenta voltou inteira (+{falta})."
    o = E['itens'].get('obras', {}).get(alvo)
    if not o or o['quem'] != pid: sys.exit('qual obra sua? Nada mudou.')
    if e == 'sangue':
        usos = dict(_marca(E, pid).get('vs_sangue') or {}); hoje = usos.get('d') == dia and usos.get('n', 0) or 0
        pv = max(1, int(.10 * _pvmax(E, pid))); atual = p.get('pv') if p.get('pv') is not None else _pvmax(E, pid)
        if hoje >= 2 or o['blocos'] + 1 > o['pede'] - 1 or atual <= pv: sys.exit('o sangue não basta, o dia acabou ou a obra já está no fim. Nada mudou.')
        if not sim: return f"Um bloco a mais por {pv} de PV ({hoje + 1} de 2 hoje). Diga `sim` para fazer."
        _aplica(E, pid, [['pessoa', pid, 'pv', 'soma', -pv], ['obra', alvo, 'blocos', 'soma', 1], ['pessoa', pid, 'marca.vs_sangue', 'poe', dict(d=dia, n=hoje + 1)]] + ensina(), 'paga um bloco com sangue')
        return f"A obra {alvo} andou 1 bloco; você pagou {pv} de PV."
    if V.usado(E, iid, 'lavra/tempo/3', 'V'): sys.exit('a ferramenta do tempo já fez isso na vida dela. Nada mudou.')
    if o.get('vs_mao'): sys.exit('esta obra já tem. Nada mudou.')
    if not sim: return f"Uma vez na vida da ferramenta: a obra {alvo} se forja com a mão de cima (+1 em Matéria, Processo e Técnica). Diga `sim` para fazer."
    _aplica(E, pid, [['obra', alvo, 'vs_mao', 'poe', True]] + V.usa_ef(E, iid, 'lavra/tempo/3') + ensina(), 'a ferramenta dá um grau')
    return f"A obra {alvo} agora se forja com a mão de cima."

