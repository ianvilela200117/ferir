#!/usr/bin/env python3
"""armas_ess.py — A ETAPA DA VARIEDADE, ÁREA 5 (ARMAS), parte 3: AS 24 ESSÊNCIAS NA ARMA (o desenho: projeto/etapa_variedade/areas/05_armas.md, §6 e §8; a tabela: tabelas_armas_ess.py).

Não se pendura em ponto nenhum: o armas_var o importa e chama as funções `p_PONTO`, com os argumentos do ponto, depois das do jeito (parte 1) e do olho (parte 2).
QUAL essência a arma fala já vem contado em w['ess_fala'] (essencias.poe_na_ficha, pela conta do corpo do armas_var.refaz). Aqui mora o que ela FAZ, a porta única
das leis (`fala`), o defeito genérico (parte de chefe e núcleo; o da matéria de nome é da área 1) e as ordens `chamar`, `calar`, `baixar` e `acordar`.

Nada aqui escreve em quem não tem essência na arma: a luta sem ela é a de antes. Dado: só luta.D, por quem tem a coisa. Nada em variável de módulo."""
import sys, math, re

import ganchos as G
import tabelas as T
import tabelas_armas_ess as X

ESS = X.ARMA_ESS
NADA = 'nada'      # o que a lei devolve quando não achou o que fazer neste golpe
POSTURA = ('firme', 'agressiva', 'defensiva', 'quebra')


def _L(): import luta; return luta
def _A(): import armas_var; return armas_var
def _H(): import habilidade; return habilidade


def _mod(nome):
    import importlib
    try: return importlib.import_module(nome)
    except ModuleNotFoundError as e:
        if e.name != nome: raise
        return None


def _sem_acento(t):
    import magia; return magia._sem_acento(t)


# ---------- o registro de cada um (f['av']['ess']) ----------
def _le(f): return (f.get('av') or {}).get('ess') or {}
def aess(f): return f.setdefault('av', {}).setdefault('ess', {})
def _gv(S): return S.get('gv') or {}
def _dono(S):
    """este golpe é do dono, no turno dele (lei 1)?"""
    gv = _gv(S); return not gv.get('extra') and (not gv.get('livre') or gv['livre'] in X.DO_DONO)


def _num(v): return int(math.floor(v + .5))


def val(k, m, cat):
    """o número da essência k no nível m numa arma desta categoria"""
    t = ESS[k][f'n{m}']
    return t[max(0, min(len(t) - 1, int(cat or 1) - (1, 3, 5)[m - 1]))] if isinstance(t, tuple) else t


def arma(S, f): return _L().arma_de(S, f)
def _peca(S, w): return S['itens'].get(w.get('item')) or {}
def calada(f, w): return w.get('item') in ((f.get('av') or {}).get('calada') or ())
def _cat(S, f, w=None): return _peca(S, w or arma(S, f)).get('cat') or 1
def sabe(f, k): return f"ess/{k}@arma" in (f.get('av_sabe') or ())
def _nm(f, k): return k if sabe(f, k) else 'a arma'      # sem a página, nenhuma tela, recusa ou erro diz o nome
def _dorme(S, f, w): return w.get('item') in (f.get('av_dorme') or ()) and not _le(f).get('acordou_sangue')


def _antes(S, f):
    """antes do primeiro golpe a conta do corpo ainda não foi feita: faz-se numa cópia (perguntar não muda nada)"""
    if S['r'] > 0 or 'ess' in f or f.get('bicho'): return S, f
    c, o = G.de_lado(S, f); _A().refaz(c, o); return c, o


def fala_de(S, f, w=None):
    """(essência, nível) que a arma de f fala AGORA, ou None. Pura (a tela também pergunta): conta a voz baixada, a arma calada, a que dorme, a liga com virtude, o sol e a casa surda"""
    w = w or arma(S, f)
    if f.get('fa_flecha') or f.get('fa_bainha') and _gv(S).get('quem') == f['nome']:      # a flecha de nome e a bainha: UMA essência, no lugar da da arma, só no golpe delas (a arma calada ou adormecida não cala o que não é dela)
        import forja_outros
        if (v := forja_outros.do_golpe(S, f, w)): return tuple(v)
    x = w.get('ess_fala')
    if not x or w.get('fera_nua') or calada(f, w) or _dorme(S, f, w): return None
    k, n = x
    if _peca(S, w).get('liga') in X.LIGA_VIRTUDE or _peca(S, w).get('materia_de') in X.LIGA_VIRTUDE: return None      # lei 9
    if k == 'sombra' and _sol(S) and defeito(S, f, 'sombra', w): return None
    if _le(f).get('baixa') == w.get('item') and n > 1: n -= 1
    return k, n


def _sol(S): return 'calor' in S['tempo'] and 'escuro' not in S['tempo'] and not S.get('masmorra') and not S['lugar'].get('largura')
def jeito(S, f, w=None): return _A().jeito(S, f, w)
def par(S, f, w, k):
    """o que o §8 diz do jeito (ou do tipo fino) de f com a essência k, ou None"""
    it = _peca(S, w)
    for j in (it.get('tipo_fino'), jeito(S, f, w)):
        if j and (j, k) in X.PAR: return X.PAR[(j, k)]
    return None


def da_familia(S, w, k): return X.FAMILIA.get((_A().familia(S, w), k))


# ---------- o defeito de verdade ----------
def generico(S, f, w=None):
    """[(essência, matéria ou None, dose, chave)] do que a arma da mão cobra pela linha genérica: parte de chefe tirada e essência de núcleo. A matéria de nome de coleta é da área 1"""
    w = w or arma(S, f); k = w.get('item'); it = S['itens'].get(k)
    if not it or f.get('bicho') or calada(f, w) or not (it.get('materia_de') or it.get('nucleo_de') or it.get('nucleo_essencia')): return []
    import essencias, materiais
    coro = {x[0] for x in (f.get('ess') or {}).get('coro') or ()}; m = it.get('materia_de'); out = []
    MT = _mod('tabelas_materiais'); r = MT.MATERIAL.get(m) if MT and m else None
    if r and r.get('de') == 'chefe' and not it.get('dada') and materiais.cobra(it): out.append((r['essencia'], m, materiais.dose(it), k))
    x = essencias._nucleo(it)
    if x and not it.get('dada') and x not in {y[0] for y in out}: out.append((x, None, 1, k))
    return [y for y in out if y[0] not in coro and y[2] > 0]


def _leve(y): return _num((1 if y[1] is None else 2) * y[2])      # o vento na Defesa: a parte de chefe cobra 2; o núcleo sozinho, que só toca e não fala, 1 (com 2 custava 10 pontos de vitória, e nenhum outro núcleo cobra mais de 5)


def defeito(S, f, ess, w=None): return next((y for y in generico(S, f, w) if y[0] == ess), None)


def cobrei(S, f, y, o_que, quanto, frase=None):
    """toda perda passa aqui: o número na tela e a conta da luta (materiais_defeito). o_que '=texto' não tem número: a frase sai uma vez por luta"""
    import materiais_defeito as D_
    _, m, _, k = y
    if o_que[0] == '=':
        if o_que in (_le(f).get('disse') or ()): return
        aess(f).setdefault('disse', []).append(o_que); _L().diz(S, f"    a arma de {f['nome']} cobra: {frase or o_que[1:]}")
    elif frase: _L().diz(S, f"    a arma de {f['nome']} cobra: {frase}")
    (D_.sofreu(S, f, m, o_que, quanto, k, dito=bool(frase)) if m else D_.tirou(S, f, k, o_que, quanto, dito=bool(frase)))


def _tira_pv(S, f, y, frac, frase):
    """a arma tira PV do dono: para em 1"""
    q = min(max(0, f['pv'] - 1), max(1, _num(f['pvmax'] * frac * y[2])))
    if q <= 0: return 0
    f['pv'] -= q; S['dano_r'] += q / f['pvmax']; cobrei(S, f, y, 'pv', q, f"{frase}: -{q} de PV ({f['pv']}/{f['pvmax']})"); return q


# ---------- o que se viu (as páginas) ----------
def _viu(S, quem, k, n, resposta=False):
    d = S.setdefault('av_ess_viu', {}).setdefault(quem['nome'], {})
    d[k + ('@resposta' if resposta else '')] = max(n, d.get(k + ('@resposta' if resposta else ''), 0))


def _viu_todos(S, a, e, k, n):
    _viu(S, a, k, n); _viu(S, e, k, n)


def _calou(S, a, e, k, w):
    """lei 4: a RESPOSTA cala o poder. Diz uma vez por alvo, e ensina a resposta"""
    import reacoes
    q = reacoes.calada(S, a, k, 'arma', e)
    if not q: return False
    if e['estado'] != 'pe': return True      # quem já caiu não ensina a resposta: a voz só se cala
    if f"{k}/{e['nome']}" not in (_le(a).get('cal') or ()): aess(a).setdefault('cal', []).append(f"{k}/{e['nome']}"); _L().diz(S, f"    {X.FALA_CURTA[k]}, e não pega em {e['nome']}: {q}"); _viu(S, a, k, 1, True)
    return True


def _pronto(S, a, k, m):
    """lei 5: o nível de cima, se ainda pode falar; senão o de baixo"""
    if m < 3: return m
    u = _le(a); lei = ESS[k]['lei']
    if k in X.CHAMA and 3 in X.CHAMA[k]: return 3
    if lei == 'luta' and (u.get('usos') or {}).get(k, 0) >= val(k, 3, _cat(S, a)): return 2
    if lei == 'cada' and S['r'] - (u.get('cada') or {}).get(k, -99) < val(k, 3, _cat(S, a)): return 2
    return 3


def _usa(S, a, k):
    u = aess(a); d = u.setdefault('usos', {}); d[k] = d.get(k, 0) + 1; u.setdefault('cada', {})[k] = S['r']
    import materiais_defeito as D_; D_.usou(S, a, k)


def _cada_alvo(S, a, e, k, casas):
    """uma vez a cada `casas` rodadas por alvo"""
    d = aess(a).setdefault('alvo', {}); c = f"{k}/{e['nome']}"
    if S['r'] - d.get(c, -99) < casas: return False
    d[c] = S['r']; return True


def _poe1(S, e, estado, rodadas, de): return _A().poe1(S, e, estado, rodadas, de)


def _outros(S, a, e, casas=1, lados=None):
    L = _L()
    return sorted((o for o in L.de_pe(S) if o is not e and o is not a and L.dist(o, e) <= casas and (lados is None or o['lado'] == lados)), key=lambda o: (L.dist(o, e), o['nome']))


def _diz(S, k, t): _L().diz(S, f"    {X.FALA_CURTA[k]}: {t}")


# ==================== AS 24, no golpe que acerta ====================
# cada uma: (S, a, e, w, dano, parte, m, cat). m = o nível que fala. `e` pode já ter caído: quem precisa dele de pé confere.
# a lei (m == 3) que não achou o que fazer neste golpe devolve NADA: a porta deixa falar a voz (o nível 2) no lugar dela
def _fogo(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe': return
    L = _L(); q = max(1, _num(val('fogo', m, cat) * _A().G_(a, e))); n = 3 if m == 3 else 2
    L._filete(S, e, q, n, 'fogo', soma=m == 3 and sum(1 for x in e['filetes'] if x[2] == 'fogo') < 2); _diz(S, 'fogo', f"{e['nome']} pega fogo ({q} por rodada, {n} rodadas)")
    if m >= 2 and aess(a).get('pulou') != S['r']:
        o = next(iter(_outros(S, a, e, 1, e['lado'])), None)
        if o: aess(a)['pulou'] = S['r']; L._filete(S, o, max(1, q // 2), n, 'fogo', soma=False); _L().diz(S, f"    o fogo pula em {o['nome']} ({max(1, q // 2)} por rodada)")


def _gelo(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe': return
    if m == 1:
        if _cada_alvo(S, a, e, 'gelo', val('gelo', 1, cat)) and _poe1(S, e, 'lento', 1, a['nome']): _diz(S, 'gelo', f"o frio entra em {e['nome']}")
        return
    if S['r'] > (e.get('av') or {}).get('mao_fria', -1):      # a mão gelada apara pior
        q = X.MAO_FRIA; av_ = e.setdefault('av', {}); av_['mao_fria'] = S['r'] + 1; t_ = av_.get('guarda_tira')
        av_['guarda_tira'] = [q + (t_[0] if t_ and S['r'] <= t_[1] else 0), S['r'] + 1]; _diz(S, 'gelo', f"a mão de {e['nome']} gela: -{q} na guarda até o fim da próxima rodada")
    u = aess(a); p = u.get('par'); u['par'] = [e['nome'], S['r']]
    if p and p[0] == e['nome'] and S['r'] - p[1] <= 1:
        if _poe1(S, e, 'preso', val('gelo', 2, cat), a['nome'] + ':gelo'):
            u.pop('par'); e.setdefault('av', {})['gelo'] = [a['nome'], val('gelo', 3, cat) if m == 3 else 0, e.get('turnos_n', 0) + val('gelo', 2, cat)]
            _diz(S, 'gelo', f"o segundo golpe prende {e['nome']}")
    elif _cada_alvo(S, a, e, 'gelo', val('gelo', 1, cat)): _poe1(S, e, 'lento', 1, a['nome'])


def _trinca(S, a, e, w, dano, parte):
    """gelo 3: o preso no gelo que leva impacto, de qualquer um, racha a parte (uma vez)"""
    q = (e.get('av') or {}).get('gelo')
    if not q or not q[1] or dano <= 0 or w.get('golpe') != 'impacto' or e['estado'] != 'pe' or e.get('turnos_n', 0) > q[2]: return
    import reacoes
    e['av']['gelo'] = None; reacoes.racha(S, e, parte, q[1]); _L().diz(S, f"    o gelo trinca: {_L()._parte(e, parte)} de {e['nome']} racha por {q[1]} rodadas")


def _salta(S, a, e, frac, todos=False):
    """o raio pula para alguém a 1 casa do alvo: metal ou molhado primeiro"""
    import reacoes, estados_var as EV
    c = _outros(S, a, e, X.SALTO if todos else 1, e['lado']) or (_outros(S, a, e, 1, None) if todos else [])      # os seus, só colados no alvo e sem inimigo ao alcance do salto
    c = [o for o in c if todos and (reacoes.esta(S, o, 'encharcado') or EV._metal(S, o)) or not todos]
    c.sort(key=lambda o: (o['lado'] == a['lado'], not reacoes.esta(S, o, 'encharcado'), not EV._metal(S, o)))
    if not c: return False
    q = max(1, _num(frac * _A().G_(a, e))); _A().fere(S, a, c[0], q, 'o raio salta'); return True


def _raio(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if dano <= 0: return
    if m == 1:
        if _gv(S).get('crit'): _salta(S, a, e, val('raio', 1, cat))
        return
    u = aess(a)
    if u.get('saltou') != S['r'] and _salta(S, a, e, val('raio', m, cat), todos=True): u['saltou'] = S['r']
    if m == 3 and e['estado'] == 'pe' and not e['sem_arma'] and (_peca(S, arma(S, e)).get('familia') in X.METAL) and e['nome'] not in u.setdefault('largou', []) and (_gv(S).get('crit') or not L._chefe(e)):
        u['largou'].append(e['nome']); _choque(S, e)      # uma tentativa por inimigo na luta, pegue ou não


def _choque(S, e):
    """o choque da lei do raio: quem leva segura a arma com 2d20 mais a mão que tem nela; não chegando, larga"""
    L = _L()
    if (e.get('av') or {}).get('laco'): return
    m = arma(S, e).get('mao') or 0; q = L.D.d(20) + L.D.d(20); df = X.CHOQUE
    if q + m >= df: L.diz(S, f"    o choque corre pelo braço de {e['nome']}, e a mão segura ({q} + {m} contra {df})")
    elif _A().solta_arma(S, e): L.diz(S, f"    o choque faz {e['nome']} largar a arma ({q} + {m} contra {df})")


def _terra(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe' or aess(a).get('empurrou') == a['turnos_n']: return
    L = _L(); H = _H(); dx = 1 if e['x'] > a['x'] else -1 if e['x'] < a['x'] else L.frente(a)
    bate = L._livre(S, e, e['x'] + dx, False) != 'sim'      # parede, coisa ou gente: a mesma conta de quem empurra (a `largura` é quantos cabem lado a lado, não o fim do chão)
    dos_meus = any(o['lado'] == a['lado'] and o['x'] == e['x'] + dx for o in L.de_pe(S))      # empurrar em cima de um dos seus derruba os dois: quem não é comandado não o faz
    if dos_meus and not a.get('controla'): return
    if not (m >= 2 and bate or w['alcance'] > arma(S, e)['alcance'] or arma(S, e).get('distancia') and w.get('distancia')): return      # quem empurra escolhe: só quando lhe serve
    aess(a)['empurrou'] = a['turnos_n']
    if not H._move(S, a, e): return
    k = H._desliza(S, e, dx, val('terra', 1, cat))
    if k: _diz(S, 'terra', f"{e['nome']} é empurrado {k} casa")
    elif m >= 2 and e['estado'] == 'pe' and not H._desliza.parou:
        q = max(1, _num(val('terra', 2, cat) * _A().G_(a, e)))
        for o in [e] + [o for o in L.de_pe(S) if o is not e and o['x'] == e['x'] + dx]:
            _A().fere(S, a, o, q, 'o encontrão')
            if o['estado'] != 'pe': continue
            if not o['chao'] and L._derruba(S, a, o): o['chao'] = True; L.diz(S, f"    {o['nome']} vai ao chão")


def _vento(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if m != 1 or dano <= 0 or w.get('distancia') or par(S, a, w, 'vento') == 'sem_recuo' and a.get('av', {}).get('atravessou') == a['turnos_n']: return
    colados = [o for o in L.inimigos(S, a) if L.dist(o, a) <= 1]
    if not (aess(a).get('sair') if a.get('controla') else colados and w['alcance'] > max(arma(S, o)['alcance'] for o in colados)): return      # o que não é comandado só sai quando alcança mais que quem ficou
    u = aess(a); q = u.get('recuos') or [0, 0]
    if q[0] == a['turnos_n'] and q[1] >= val('vento', 1, cat) or L._nao_anda(S, a) or a['chao']: return
    nx = a['x'] - L.frente(a)
    if L._livre(S, a, nx, False) != 'sim': return
    u['recuos'] = [a['turnos_n'], q[1] + 1 if q[0] == a['turnos_n'] else 1]; de = a['x']; a['x'] = nx
    _diz(S, 'vento', f"{a['nome']} sai 1 casa sem golpe livre"); L._pisou(S, a, de, anda=a['nome'])


def _peso(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if e['estado'] != 'pe': return
    if m >= 2:      # a lei não desaprende a voz: o aço dele gasta do mesmo jeito
        pc = e['partes'].get(parte)
        if pc and L.inteiro(S, pc['item']): L._gasta_armadura(S, e, pc['nome'], pc['item'], val('peso', 2, cat)); _diz(S, 'peso', f"a peça de {e['nome']} perde {val('peso', 2, cat)} de durabilidade")
    if m == 3 and dano > 0:
        if e['chao']: e.setdefault('av', {})['fica'] = e['turnos_n'] + 1; _diz(S, 'peso', f"{e['nome']} não se levanta no próximo turno")
        else: _poe1(S, e, 'pesado', val('peso', 3, cat), a['nome'])


def _agua(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe': return
    if m == 3:
        s = e.get('est') or {}; q = max((x for x in X.BOM if s.get(x)), key=lambda x: (s[x] if isinstance(s[x], int) else 0, x), default=None)
        if q:
            s.pop(q); _usa(S, a, 'água'); _diz(S, 'água', f"lava em {e['nome']} o que ardia ou guardava ({ {'benzido': 'a bênção', 'casca': 'a pele de casca', 'acesa': 'a arma acesa', 'guardado': 'o escudo mágico', 'seiva': 'a seiva', 'furia': 'a fúria'}[q]})"); return
        return NADA
    if m == 1: _poe1(S, e, 'encharcado', val('água', 1, cat), a['nome'])


def _sal(S, a, e, w, dano, parte, m, cat):
    if m == 2 and dano > 0 and e['estado'] == 'pe' and not (e.get('av') or {}).get('sal'):
        e.setdefault('av', {})['sal'] = True; _diz(S, 'sal', f"a ferida de {e['nome']} não fecha com magia nesta luta")


def _luz(S, a, e, w, dano, parte, m, cat):
    if e['estado'] != 'pe' or dano <= 0: return
    if m == 3:
        u = aess(a); v = u.setdefault('cegou', [])
        if _gv(S).get('crit') or e['nome'] not in v and len(v) < val('luz', 3, cat):
            if _poe1(S, e, 'cego', 1, a['nome']): v.append(e['nome']); _diz(S, 'luz', f"{e['nome']} é cegado"); return
        return NADA
    if m == 2: _poe1(S, e, 'marcado', val('luz', 2, cat), a['nome'])


def _sombra(S, a, e, w, dano, parte, m, cat): return      # o 1 é o primeiro golpe (p_dado, p_fixo); o 2, quem derruba (p_caiu); o 3, o chamado


def _som(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if e['estado'] != 'pe': return
    import reacoes, estados_var as EV
    if m == 3 and EV._duro_de_som(S, e, parte):
        pc = e['partes'].get(parte)
        if pc and L.inteiro(S, pc['item']): L._gasta_armadura(S, e, pc['nome'], pc['item'], val('som', 3, cat))
        if e['nome'] not in aess(a).setdefault('rachou', []): aess(a)['rachou'].append(e['nome']); reacoes.racha(S, e, parte, 2); _diz(S, 'som', f"{L._parte(e, parte)} de {e['nome']} racha")
        return
    if m >= 2:
        if dano > 0 and e['estado'] == 'pe':
            q = max(1, _num(val('som', 2, cat) * _A().G_(a, e))); _A().fere(S, a, e, q, 'o golpe ecoa')
            if e['estado'] == 'pe': reacoes.toca(S, a, e, 'som', q)
    elif parte == 'cabeça' and dano > 0: _zune(S, a, e, w, cat)


def _zune(S, a, e, w, cat):
    _L()._carga(S, e, w, 'cabeca', val('som', 1, cat), e['partes'].get('cabeça'), False, False); _diz(S, 'som', f"a cabeça de {e['nome']} zune")


def _silencio(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe': return
    if m == 3: return NADA      # a lei é de quem cai (p_caiu): em quem fica de pé, fala a voz
    if m == 2 and _cada_alvo(S, a, e, 'silêncio', val('silêncio', 2, cat)) and _poe1(S, e, 'calado', 2, a['nome']): _diz(S, 'silêncio', f"{e['nome']} fica sem voz")
    if m != 1: return
    e.setdefault('av', {})['sem_grito'] = e.get('turnos_n', 0) + val('silêncio', 1, cat); _diz(S, 'silêncio', f"{e['nome']} não grita nem anima ninguém")


def _vida(S, a, e, w, dano, parte, m, cat):
    L = _L(); it = _peca(S, w)
    if dano <= 0: return
    if m == 2 and it.get('dur') and 0 < it['dur'][0] < it['dur'][1]: it['dur'][0] += 1
    if m >= 2:      # a voz e a lei: o golpe que fere fecha um pouco quem está pior, ele ou o colado nele
        o = min([a] + [x for x in L.de_pe(S, a['lado']) if x is not a and L.dist(x, a) <= 1], key=lambda x: x['pv'] / x['pvmax']); g = min(o['pvmax'] - o['pv'], _num(val('vida', 2, cat) * min(dano, _A().G_(a, e) * 2)))
        g = L._cura(S, o, g, a, 'peça', 'vampira') if g > 0 else 0
        if g > 0: o['pv'] += g; _diz(S, 'vida', f"{o['nome']} fecha {g} de PV ({o['pv']}/{o['pvmax']})")
    q = aess(a).pop('curar', None)
    if q:
        o = L.por_nome(S, q[0])
        if o and o['estado'] == 'pe':
            g = min(o['pvmax'] - o['pv'], max(1, _num(X.CURA_LEI * _A().G_(a, e)))); g = L._cura(S, o, g, a, 'peça', 'vampira'); o['pv'] += g; o['sangra'] = None; o['filetes'] = [x for x in o['filetes'] if x[2] == 'fogo']
            _diz(S, 'vida', f"{o['nome']}: +{g} de PV ({o['pv']}/{o['pvmax']}), e o sangue estanca")


def _podridao(S, a, e, w, dano, parte, m, cat):
    L = _L(); pc = e['partes'].get(parte)
    if e['estado'] == 'pe' and pc and L.inteiro(S, pc['item']):
        q = val('podridão', 1, cat) * (2 if pc.get('material') == 'couro' else 1); L._gasta_armadura(S, e, pc['nome'], pc['item'], q); _diz(S, 'podridão', f"a peça de {e['nome']} perde {q} de durabilidade")
    if dano <= 0 or e['estado'] != 'pe': return
    if m >= 2:      # a couraça amolece: cada golpe que fere faz tudo o que ele veste proteger menos, até três vezes (p_fator)
        r_ = e.setdefault('av', {}).setdefault('mole', [0, 0]); r_[1] = max(r_[1], val('podridão', 2, cat))
        if r_[0] < X.MOLE: r_[0] += 1; _diz(S, 'podridão', f"o que {e['nome']} veste amolece: protege {_num(100 * r_[0] * r_[1])}% menos (couro, o dobro)")
    if m == 2: e.setdefault('av', {})['podre_ate'] = e.get('turnos_n', 0) + X.PODRE; e['rx_podre'] = True; _diz(S, 'podridão', f"a ferida de {e['nome']} não se ata e a cura vale metade por {X.PODRE} turnos")
    if m == 3: return None if _apodrece(S, a, e, parte, 'podre') else NADA


def _come_de(S, e, parte, da_arma=False):
    """(o item, a chave do efeito) que se pode tirar da peça atingida de e: nunca apelão; só os que o motor lê na hora (o dict da peça na luta)"""
    import tabelas_efeitos as TE
    ws = [arma(S, e)] if da_arma else [e['partes'].get(parte), e.get('escudo'), arma(S, e)] + list(e.get('fontes') or [])
    for x in ws:
        if not x: continue
        for k in sorted(x.get('efeitos') or ()):
            if (TE.EFEITOS.get(k) or {}).get('forca') != 'apelão' and (TE.EFEITOS.get(k) or {}).get('tipo') != 'regra' or (TE.EFEITOS.get(k) or {}).get('forca') in ('fraco', 'normal'): return x, k
    return None


def _apodrece(S, a, e, parte, que):
    q = _come_de(S, e, parte)
    if not q: return False
    import tabelas_efeitos as TE
    x, k = q; iid = x.get('item'); nome = (TE.EFEITOS.get(k) or {}).get('nome') or k
    for o in [e.get('arma'), e.get('arma2'), e.get('escudo')] + list((e.get('partes') or {}).values()) + list(e.get('fontes') or []):
        if o and o.get('item') == iid and k in (o.get('efeitos') or {}): o['efeitos'] = {a_: b for a_, b in o['efeitos'].items() if a_ != k}
    e.setdefault('av', {}).setdefault('podre', []).append([iid, k]); _usa(S, a, 'podridão'); _diz(S, 'podridão', f"{nome} da peça de {e['nome']} apodrece: dorme até o conserto"); return True


def _tempo(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe' or m < 2: return
    u = aess(a); d = u.setdefault('atrasou', {})
    if S['r'] - d.get(e['nome'], -9) >= 2: d[e['nome']] = S['r']; e.setdefault('av', {})['atrasa'] = S['r'] + 1; _diz(S, 'tempo', f"{e['nome']} age por último na próxima rodada")


def _sorte(S, a, e, w, dano, parte, m, cat): return      # a sorte mexe nos dados (p_dado)


def _passagem(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if m != 1 or dano <= 0 or e['estado'] != 'pe' or w.get('distancia') or L.dist(a, e) > 2 or L._nao_anda(S, a) or a['chao']: return
    if not (aess(a).get('atravessa') if a.get('controla') else any(o['x'] == e['x'] + L.frente(a) for o in L.inimigos(S, a)) or _cerca(S, a, e)): return
    u = aess(a); q = u.get('passou') or 0
    if q >= val('passagem', 1, cat): return
    import reacoes
    nx = e['x'] + L.frente(a)
    if reacoes.pode_saltar(S, a, nx) or L._livre(S, a, nx, False) != 'sim': return
    u['passou'] = q + 1; de = a['x']; a['x'] = nx; _diz(S, 'passagem', f"{a['nome']} aparece do outro lado de {e['nome']}"); L._pisou(S, a, de, anda=a['nome'])


def _cerca(S, a, e):
    """(o robô) um dos seus está colado em e do lado de cá: atravessando, e fica entre os dois"""
    L = _L(); return any(o is not a and L.dist(o, e) <= 1 and (o['x'] - e['x']) * L.frente(a) <= 0 for o in L.de_pe(S, a['lado']))


def _espinho(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe': return
    if m == 2 and dano >= X.ESPINHO_FUNDO * e['pvmax'] and _cada_alvo(S, a, e, 'espinho', val('espinho', 2, cat)) and _poe1(S, e, 'ancorado', 1, a['nome']): _diz(S, 'espinho', f"{e['nome']} fica preso ao dono")
    if m == 3: e.setdefault('av', {})['espinho'] = [S['r'] + 2, val('espinho', 3, cat), a['nome'], None, 0]; _diz(S, 'espinho', f"o espinho fica em {e['nome']}: cada casa que andar tira {_num(100 * val('espinho', 3, cat))}% do PV máximo (`arrancar espinho` tira)")


def livra(S, f):
    """(`arrancar espinho`) tira o espinho que ficou"""
    if (f.get('av') or {}).get('espinho'): f['av'].pop('espinho'); _L().diz(S, f"  {f['nome']} arranca o espinho")


def _vazio(S, a, e, w, dano, parte, m, cat):
    if e['estado'] != 'pe': return
    if dano > 0 and e.get('mana'):
        q = min(e['mana'], val('vazio', min(m, 2), cat)); e['mana'] -= q; d = max(1, _num(X.OCO_DOI * q * e['pvmax'])) if m >= 2 else 0; _diz(S, 'vazio', f"{e['nome']} perde {q} de Mana")
        if d: _A().fere(S, a, e, d, 'o oco da Mana')
        if e['estado'] != 'pe': return
    if m == 2:
        s = e.get('est') or {}; u = aess(a); q = next((x for x in X.PROTEGE if s.get(x)), None)
        if q and u.get('quebrou') != S['r']: s.pop(q); u['quebrou'] = S['r']; _diz(S, 'vazio', f"a proteção mágica de {e['nome']} se parte")
    if m == 3 and dano > 0 and (e.get('av') or {}).get('oco_t', -9) < e.get('turnos_n', 0) - 1:
        e.setdefault('av', {})['oco'] = e.get('turnos_n', 0) + 1; e['av']['oco_t'] = e['turnos_n'] + 1; _usa(S, a, 'vazio'); _diz(S, 'vazio', f"nenhuma magia sai de {e['nome']} nem entra nele até o próximo turno dele"); return
    if m == 3: return NADA


def _elo(S, a, e, w, dano, parte, m, cat):
    if m < 2 or dano <= 0 or e['estado'] != 'pe': return
    d = e.setdefault('av', {}).setdefault('ferido', {})
    outro = next((n for n, r in d.items() if n != a['nome'] and r >= S['r'] - 1), None)
    if outro: e['av']['elo'] = [a['nome'], outro, S['r'] + 1]; _diz(S, 'elo', f"{a['nome']} e {outro} batem melhor em {e['nome']}")


def _veneno(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if dano <= 0 or e['estado'] != 'pe' or L.tem(e, 'sem vida'): return
    fino = m == 3 and da_familia(S, w, 'veneno')      # a adaga já fere muitas vezes por turno: a lei nela tem dose e teto menores, e entra uma vez por turno
    if fino:
        if aess(a).get('veneno_t') == a['turnos_n']: return
        aess(a)['veneno_t'] = a['turnos_n']
    g = _A().G_(a, e); q = max(1, _num(val('veneno', 1 if fino else m, cat) * g)); ant = e.get('veneno') or [0, 0]
    if m == 1: e['veneno'] = [max(q, ant[0]), max(2, ant[1])]
    else: e['veneno'] = [max(ant[0], min(ant[0] + q, _num((X.DOSE_MENOR if fino else .4 if m == 2 else .6) * g))), 3]
    _diz(S, 'veneno', f"{e['nome']} envenenado ({e['veneno'][0]} por rodada, {e['veneno'][1]} rodadas)")
    if m == 3: e.setdefault('av', {})['espalha'] = True


def _sangue(S, a, e, w, dano, parte, m, cat):
    L = _L()
    if dano <= 0: return
    if m == 1 and e['estado'] == 'pe' and not L.tem(e, 'sem vida'):
        q = max(1, _num(val('sangue', 1, cat) * _A().G_(a, e))); e.setdefault('av', {})['sangue'] = [q, 2, False]; _diz(S, 'sangue', f"{e['nome']} sangra {q} por rodada em que andar ou bater (2)")
    if m == 3 and not (w.get('efeitos') or {}).get('vampira'):
        g = min(a['pvmax'] - a['pv'], _num(val('sangue', 3, cat) * dano))
        g = L._cura(S, a, g, a, 'peça', 'vampira') if g > 0 else 0
        if g > 0: a['pv'] += g; _diz(S, 'sangue', f"{a['nome']} bebe {g} de PV ({a['pv']}/{a['pvmax']})")


def _fome(S, a, e, w, dano, parte, m, cat):
    if dano <= 0 or e['estado'] != 'pe': return
    u = aess(a)
    if m == 1 and u.get('comeu_r') != S['r']:
        u['comeu_r'] = S['r']; q = val('fome', 1, cat); e['fol'] = max(0, e['fol'] - q); _diz(S, 'fome', f"{e['nome']} perde {q} de fôlego")
        if cat >= 2: a['fol'] = min(a['folmax'], a['fol'] + q)
    if m == 3:
        x = _come_de(S, e, parte, da_arma=True)
        if x:
            o, k = x; import tabelas_efeitos as TE
            w_e = arma(S, e); v = w_e['efeitos'][k]; w_e['efeitos'] = {a_: b for a_, b in w_e['efeitos'].items() if a_ != k}; w['efeitos'] = {**w['efeitos'], k: v}; _usa(S, a, 'fome')
            _diz(S, 'fome', f"{a['nome']} come {(TE.EFEITOS.get(k) or {}).get('nome') or k} da arma de {e['nome']}, até o fim da luta")


def _mente(S, a, e, w, dano, parte, m, cat):
    if m == 2: aess(a).setdefault('li', {}).pop(e['nome'], None)
    if m == 3 and dano > 0 and e['estado'] == 'pe': e['reac'] = 0; e.setdefault('av', {})['hesita'] = [a['nome'], e.get('turnos_n', 0), val('mente', 3, cat)]; _diz(S, 'mente', f"{e['nome']} hesita: sem reação até o turno dele")


LEI = {'fogo': _fogo, 'gelo': _gelo, 'raio': _raio, 'terra': _terra, 'vento': _vento, 'peso': _peso, 'água': _agua, 'sal': _sal, 'luz': _luz, 'sombra': _sombra, 'som': _som, 'silêncio': _silencio,
       'vida': _vida, 'podridão': _podridao, 'tempo': _tempo, 'sorte': _sorte, 'passagem': _passagem, 'espinho': _espinho, 'vazio': _vazio, 'elo': _elo, 'veneno': _veneno, 'sangue': _sangue, 'fome': _fome, 'mente': _mente}


# ---------- a porta única das leis 1 a 6 ----------
def fala(S, a, e, w, dano, parte, ess=None):
    if not _dono(S) or e.get('nucleo_oposto') or w.get('area'): return
    x = ess or fala_de(S, a, w)
    if not x: return
    k, n = x
    if S.get('rx_foi') == [e['nome'], k]: return                        # lei 3: a reação já foi o prêmio
    if _calou(S, a, e, k, w): return                                    # lei 4
    m = _pronto(S, a, k, n)                                             # lei 5
    if m >= 3 and k in X.CHAMA and 3 in X.CHAMA[k] and k != 'passagem': m = 2      # a lei que se chama carrega a voz no golpe
    cat = _peca(S, w).get('cat') or w.get('cat') or 1
    if LEI[k](S, a, e, w, dano, parte, m, cat) == NADA: m = 2; LEI[k](S, a, e, w, dano, parte, 2, cat)
    _viu_todos(S, a, e, k, m)


# ==================== OS PONTOS DA LUTA ====================
def _alcance(S, f):
    """o vento na voz: corta 1 casa mais longe (e volta ao que era se a voz cala)"""
    if f.get('bicho'): return
    w = arma(S, f); longe = not w.get('distancia') and fala_de(S, f, w) == ('vento', 2)
    if longe and w.get('alc0') is None: w['alc0'] = w['alcance']; w['alcance'] += 1
    elif not longe and w.get('alc0') is not None: w['alcance'] = w.pop('alc0')


def p_abre(S):
    L = _L()
    for f in S['L']:
        if (ja := f.get('av_podre')):
            import tabelas_efeitos as TE
            ditos = set()
            for o in [f.get('arma'), f.get('arma2'), f.get('escudo')] + list((f.get('partes') or {}).values()) + list(f.get('fontes') or []):
                iid = (S['itens'].get((o or {}).get('item')) or {}).get('id')
                if o and iid in ja and ja[iid] in (o.get('efeitos') or {}):
                    o['efeitos'] = {a: b for a, b in o['efeitos'].items() if a != ja[iid]}
                    if iid not in ditos: ditos.add(iid); L.diz(S, f"  {(TE.EFEITOS.get(ja[iid]) or {}).get('nome') or ja[iid]} da peça de {f['nome']} está podre: dorme até o conserto")
        if f.get('bicho'): continue
        _alcance(S, f); w = arma(S, f); x = fala_de(S, f, w)
        if w.get('item') in (f.get('av_dorme') or ()): L.diz(S, f"  a arma de {f['nome']} dorme (7 dias ou mais sem uso nem óleo): sem voz até ela ferir alguém")
        if x and x[0] == 'vida' and x[1] == 2 and 0 < (_peca(S, w).get('dur') or [9])[0] <= 3: w['efeitos'] = {**(w.get('efeitos') or {}), 'nao_quebra': 1}
        if x and x[0] == 'elo' and x[1] == 1 and w.get('banho') and w['banho'].get('n'): w['banho']['n'] += val('elo', 1, _peca(S, w).get('cat'))
        if x and x[0] == 'elo' and x[1] >= 2: S['av_elo'] = True
        for y in generico(S, f, w):
            if y[0] in ('peso', 'terra'): _carrega(S, f, y)
            elif y[0] == 'espinho': _tira_pv(S, f, y, .02, 'o cabo espinha')
            elif y[0] == 'sombra' and _sol(S): cobrei(S, f, y, '=sol', 0, 'sob este sol ela dorme inteira: a essência não fala nesta luta')


def _carrega(S, f, y):
    """o defeito que dura a luta: o peso tira do fôlego MÁXIMO (do atual só, o fôlego que se toma no começo do turno devolvia no ato), a terra tira da fuga. Fica escrito, para voltar com a arma calada"""
    c = f.setdefault('av', {}).setdefault('carga', {})
    if y[0] in c: return
    if y[0] == 'peso':
        q = min(f['folmax'] - 1, _num(y[2]) or 1)
        if q <= 0: return
        c['peso'] = q; f['folmax'] -= q; f['fol'] = min(f['fol'], f['folmax']); cobrei(S, f, y, '=fol', 0, f"pesa: {q} de fôlego a menos a luta inteira (máximo {f['folmax']})")
    else: c['terra'] = q = _num(6 * y[2]); f['sola'] = f.get('sola', 0) - q; cobrei(S, f, y, '=sola', 0, f"pesa de ficar: a fuga leva -{q}")


def _descarrega(f):
    """a arma calada não cobra: volta o que o defeito tirava"""
    c = (f.get('av') or {}).pop('carga', None) or {}
    if 'peso' in c: f['folmax'] += c['peso']
    if 'terra' in c: f['sola'] = f.get('sola', 0) + c['terra']


def p_rodada(S):
    for f in S['L']:
        if (f.get('av') or {}).get('atrasa') == S['r'] and f['estado'] == 'pe': f['ini_mod'] = f.get('ini_mod', 0) - 100; f['av']['atrasado'] = True


def p_fecha_rodada(S):
    L = _L()
    for f in S['L']:
        a = f.get('av')
        if not a: continue
        if a.pop('atrasado', None): f['ini_mod'] = f.get('ini_mod', 0) + 100
        q = a.get('sangue')
        if q:
            if q[2] and f['estado'] == 'pe': q[1] -= 1; q[2] = False; L.diz(S, f"  {f['nome']} sangra pela ferida que andou: {q[0]}"); _pv(S, f, q[0])
            elif f['estado'] == 'pe': a.pop('sangue'); L.diz(S, f"  a ferida de {f['nome']} estanca")
            if a.get('sangue') and q[1] <= 0: a.pop('sangue')
        if f['estado'] != 'pe' or f.get('bicho'): continue
        u = a.get('ess') or {}
        for y in generico(S, f):
            if y[0] == 'sangue' and u.get('feriu_r') != S['r']: _tira_pv(S, f, y, .01, 'tem sede: a rodada passou sem ferir')
            elif y[0] == 'fome' and S['r'] >= 5 and u.get('feriu_r') != S['r'] and f['fol'] > 0: f['fol'] -= 1; cobrei(S, f, y, f"=fome{S['r']}", 0, 'tem fome, e come 1 de fôlego')
    for c in S.get('av_casa') or ():
        if c[3] == 'acesa' and c[4] >= S['r']:
            for o in L.de_pe(S):
                if o['x'] == c[0]: _queima_casa(S, o)


def _pv(S, f, q):
    """PV que a ferida aberta tira, no fim da rodada"""
    f['pv'] -= q; S['dano_r'] += q / f['pvmax']; _L().diz(S, f"    {f['nome']} perde {q} ({max(f['pv'], 0)}/{f['pvmax']})")
    if f['pv'] <= 0: _L()._cai(S, f, 0)


def _queima_casa(S, o):
    q = max(1, _num(.05 * o['pvmax'])); _L().diz(S, f"  a casa acesa queima {o['nome']}: {q}"); _pv(S, o, q)


def p_turno(S, f):
    L = _L(); a = f.get('av')
    if a is not None:
        u = a.get('ess') or {}
        if u.get('uni') is not None and u['uni'] != f['turnos_n']: f.pop('_uni_mais', None); u.pop('uni')
        if u.pop('sumiu', None): f.pop('uni_some', None)
        if a.get('hesita') and a['hesita'][1] != f['turnos_n'] - 1: a.pop('hesita')
    if f.get('bicho') or f['estado'] != 'pe': return
    w = arma(S, f); x = fala_de(S, f, w)
    for y in generico(S, f, w):
        if y[0] == 'tempo' and f['turnos_n'] == 3: _A().menos_acao(S, f); cobrei(S, f, y, '=tempo', 0, 'o que o tempo deu, cobra: 1 ação a menos neste turno')
    if x and x == ('mente', 1): aess(f)['mente'] = True
    if x and x[0] == 'elo' and x[1] >= 2: S['av_elo'] = True      # a arma sacada ou acordada no meio da luta também conta
    _alcance(S, f); p_turno_robo(S, f)


def _uma_a_mais(S, f, frase):
    if f.get('perde_turno') or f.get('atordoado') or f['fol'] <= 0: return
    f['_uni_mais'] = f.get('_uni_mais', 0) + 1; aess(f)['uni'] = f['turnos_n']; _L().diz(S, f"  {f['nome']}: {frase} (uma ação a mais)")


def p_dado(j, S, a, e, w, df, bon):
    """o dado do golpe: sorte, sombra, mente. Só mexe em quem tem a coisa"""
    L = _L(); u = _le(a); v = _le(e); x = fala_de(S, a, w) if _dono(S) else None; k, m = x or (None, 0)
    if _dono(S) and (x or u): aess(a)['bateu'] = [S['r'], e['nome']]; u = aess(a)
    if x == ('sombra', 1) and not u.get('s1') and not _calou(S, a, e, k, w):
        aess(a)['s1'] = True; _gv(S)['sem_guarda'] = True; L.diz(S, f"    a lâmina escurece: o golpe de {a['nome']} não se apara")
    if x == ('mente', 1) and not w.get('area') and not _calou(S, a, e, k, w):
        d = aess(a).setdefault('cai', {}); c = e['nome']; marca = S['r'] if (_peca(S, w).get('cat') or 1) >= 2 else 0
        if d.get(c) != marca: d[c] = marca; _gv(S)['parte'] = fraca(S, e)
    if not w.get('area') and not e.get('bicho') and (gs := generico(S, e)):      # o que a arma tira da Defesa se diz no primeiro golpe que o sente (a conta é a do p_fixo)
        for y in gs:
            if y[0] == 'fogo' and 'escuro' in S['tempo']: cobrei(S, e, y, '=fogo', 0, f"no escuro quem a leva é a tocha: {_tocha(y, False)} na Defesa ({_tocha(y, True)} contra tiro)")
            elif y[0] == 'vento' and _leve(y): cobrei(S, e, y, '=vento-def', 0, f"leve demais para segurar: -{_leve(y)} na Defesa")
    if (q := _bencao_oca(S, a, w)) and not w.get('area'): cobrei(S, a, defeito(S, a, 'vazio', w), '=bencao', 0, f"oco dos dois lados: a bênção dá {q} a menos no acerto")
    passa = lambda q: not q['falha'] and (q['total'] >= df or q['crit'])
    def rola(): return L.jogada(bon, L.faixa_critico(w))
    if _dono(S) and u:
        if u.get('sorte') and not w.get('area'):
            aess(a).pop('sorte')
            if not passa(j): j = rola(); L.diz(S, f"    a sorte vira: {a['nome']} rola de novo ({L._n(j['total'])})")
            else: L.diz(S, "    a sorte estava guardada à toa: o golpe já acertava")
        if (q := u.get('troca')) and q[1] is not None and not u.get('dar') is None:
            d = aess(a).pop('dar'); j = dict(total=d[0] + bon, crit=d[1], falha=d[2]); aess(a).pop('troca', None); L.diz(S, f"    o dado trocado: {a['nome']} rola o que saiu para {q[0]} ({L._n(j['total'])})")
        aess(a)['ultimo'] = [j['total'] - bon, bool(j['crit']), bool(j['falha'])]
    # a sorte dos outros contra este golpe
    for o in ([e] if e.get('av') else []):
        q = _le(o)
        if q.get('sorte_em') == a['nome'] and passa(j) and not w.get('area'):
            aess(o).pop('sorte_em'); j = rola(); L.diz(S, f"    a sorte de {o['nome']} faz {a['nome']} rolar de novo ({L._n(j['total'])})")
        if q.get('troca') and q['troca'][0] == a['nome'] and q['troca'][1] is not None and q.get('dar') is None:
            meu = q['troca'][1]; aess(o)['dar'] = [j['total'] - bon, bool(j['crit']), bool(j['falha'])]; j = dict(total=meu[0] + bon, crit=meu[1], falha=meu[2]); L.diz(S, f"    o dado trocado: {a['nome']} rola o de {o['nome']} ({L._n(j['total'])})")
    if _dono(S) and j['crit'] and not w.get('area') and (y := defeito(S, a, 'sorte', w)) and _num(4 * y[2]):
        q = aess(a); q['deve4'] = True; q['pagou'] = q.get('pagou', 0) + 1; cobrei(S, a, y, f"=sorte{q['pagou']}", 0, f"a sorte se paga: o próximo golpe tem -{_num(4 * y[2])}")
    return j


def _bencao_oca(S, f, w=None):
    """o que o defeito do vazio tira da bênção que f leva"""
    if not (f.get('est') or {}).get('benzido') or not (y := defeito(S, f, 'vazio', w)): return 0
    import tabelas_magia as TM_
    return _num(TM_.ESTADOS['benzido']['acerto'] * .5 * min(1, y[2]))


def _tocha(y, tiro):
    """o que o defeito do fogo tira da Defesa no escuro (negativo): parte da pena que o escuro dava a quem bate"""
    return _num(T.TEMPO['escuro']['tiro' if tiro else 'acerto'] * X.TOCHA * min(1, y[2]))


def fraca(S, e):
    """a parte menos coberta de e (nua primeiro)"""
    L = _L()
    def prot(p):
        pc = e['partes'].get(p); return pc['rd'] if pc and L.inteiro(S, pc['item']) else 0
    return min(dict.fromkeys(T.ONDE.values() if isinstance(T.ONDE, dict) else T.ONDE), key=prot)


def _surdo(S, e): import reacoes; return reacoes.esta(S, e, 'calado')


def p_fixo(S, f, qual, w, alvo):
    """é pergunta: não escreve"""
    v = 0; u = _le(f)
    if qual == 'acerto':
        if u.get('deve4'): v -= _num(4 * (defeito(S, f, 'sorte', w) or (0, 0, 1))[2])
        if u.get('acordou') == 1: v += 2
        v -= _bencao_oca(S, f, w)
        x = fala_de(S, f, w)
        if x and alvo:
            k, m = x; cat = _peca(S, w).get('cat') or 1
            if k == 'peso' and (alvo.get('escudo') or arma(S, alvo).get('aparo')) and not w.get('distancia') and par(S, f, w, k) != 'sem_acerto': v += val('peso', 1, cat)
            elif k == 'sombra' and m == 1 and not u.get('s1'): v += val('sombra', 1, cat)
            elif k == 'vento' and m == 2 and not w.get('distancia') and w.get('alc0') is not None and _L().dist(f, alvo) == w['alcance'] > w['alc0'] and not _pesada(S, w): v += val('vento', 2, cat)
            elif k == 'luz' and 'escuro' in S['tempo']: v += _num(-T.TEMPO['escuro']['tiro' if w.get('distancia') else 'acerto'] * val('luz', 1, cat))
            elif k == 'mente' and m == 2: v += min(6, (u.get('li') or {}).get(alvo['nome'], 0) * val('mente', 2, cat))
            elif k == 'silêncio' and (u.get('costas') or m >= 2 and _surdo(S, alvo)): v += X.SEM_OUVIR
        if alvo and (q := (alvo.get('av') or {}).get('elo')) and f['nome'] in q[:2] and q[2] >= S['r']: v += X.ELO_ACERTO
    elif qual == 'defesa':
        if alvo and 'escuro' in S['tempo'] and (y := defeito(S, f, 'fogo')): v += _tocha(y, (w or {}).get('distancia'))
        if (y := defeito(S, f, 'vento')): v -= _leve(y)
        q = (f.get('av') or {}).get('hesita')
        if q and alvo and alvo['nome'] == q[0]: v -= q[2]
    return v


def p_pilha(S, a, e, w):
    v = 0; x = fala_de(S, a, w); u = _le(a)
    if x:
        k, m = x; cat = _peca(S, w).get('cat') or 1
        if k == 'sangue' and m >= 2 and u.get('curou') != a['turnos_n']:
            r = a['pv'] / a['pvmax']; v += val('sangue', 2, cat) * (3 if r < .25 else 2 if r < .5 else 1 if r < .75 else 0)
        elif k == 'fome' and m >= 2: v += val('fome', 2, cat) * min(3, u.get('mortos', 0))
    if (q := (e.get('av') or {}).get('elo')) and a['nome'] in q[:2] and q[2] >= S['r']: v += val('elo', 2, _peca(S, w).get('cat') or 3)
    return v


def _pesada(S, w): return w.get('maos') == 2 or T.FAMILIAS.get(_A().familia(S, w), {}).get('peso') == 'pesada'


def p_fator(S, a, e, w, pc):
    out = []
    if (r := (e.get('av') or {}).get('mole')): out.append((1 - min(X.MOLE_TETO, r[0] * r[1] * (2 if pc.get('material') == 'couro' else 1)), 0))
    return out + _fator_sombra(S, a, e, w)


def _fator_sombra(S, a, e, w):
    if _le(a).get('sombra_em') == e['nome'] and _dono(S):
        x = fala_de(S, a, w)
        if x and x[0] == 'sombra' and x[1] == 3: return [(val('sombra', 3, _peca(S, w).get('cat')), None)]
    return []


def p_dano(dano, S, a, e, w): return dano


def p_golpeou(S, a, e, w, dano, parte):
    u = _le(a)
    if (e.get('av') or {}).get('gelo'): _trinca(S, a, e, w, dano, parte)
    if _dono(S):
        if u:
            for k in ('sombra_em', 'costas'): u.pop(k, None)
            if u.get('acordou') == 1: u['acordou'] = 2
            if u.pop('deve4', None) and _gv(S).get('crit') and defeito(S, a, 'sorte', w): u['deve4'] = True
        if dano > 0 and e['lado'] != a['lado']:
            if u or w.get('ess_fala'): aess(a)['feriu_r'] = S['r']
            if a.get('av_dorme'): aess(a)['acordou_sangue'] = True
        if (a.get('av') or {}).get('sangue'): a['av']['sangue'][2] = True
    fala(S, a, e, w, dano, parte)
    if S.get('av_elo') and dano > 0 and _dono(S): e.setdefault('av', {}).setdefault('ferido', {})[a['nome']] = S['r']


def p_errou(S, a, e, w):
    L = _L(); gv = _gv(S)
    if (a.get('av') or {}).get('sangue') and _dono(S): a['av']['sangue'][2] = True
    if gv.get('aparado'):
        for f, o in ((a, e), (e, a)):
            y = defeito(S, f, 'gelo')
            if y: L._gasta(S, f, arma(S, f), 1); cobrei(S, f, y, 'dur', 1, 'o metal frio é frágil: 1 de durabilidade a mais')
    if _dono(S) and (a.get('av') or w.get('ess_fala')):
        u = aess(a); x = fala_de(S, a, w)
        u.pop('sombra_em', None); u.pop('costas', None)
        if u.get('deve4'): u.pop('deve4')
        if gv.get('falha') and (y := defeito(S, a, 'veneno', w)):
            q = max(1, _num(.08 * a['pvmax'] * y[2])); ant = a.get('veneno') or [0, 0]; a['veneno'] = [max(q, ant[0]), 2]
            cobrei(S, a, y, f"=veneno{S['r']}", 0, f"a mão descuidada: {a['nome']} se envenena ({q} por rodada)")
        if x:
            k, m = x; cat = _peca(S, w).get('cat') or 1
            if k == 'mente' and m == 2: d = u.setdefault('li', {}); d[e['nome']] = d.get(e['nome'], 0) + 1
            if k == 'peso' and m >= 2 and gv.get('aparado'):
                q = val('peso', 2, cat)
                if e.get('escudo'): L._gasta_armadura(S, e, e['escudo']['nome'], e['escudo']['item'], q)
                else: L._gasta(S, e, arma(S, e), q)
                _diz(S, 'peso', f"o que {e['nome']} usou para aparar perde {q} de durabilidade")
            if k == 'som' and gv.get('aparado') and e.get('escudo') and e['estado'] == 'pe' and not _calou(S, a, e, k, w): _zune(S, a, e, w, cat)
            if k == 'água' and m >= 2 and gv.get('aparado') and e['estado'] == 'pe' and par(S, a, w, k) != 'sem_passe' and not _calou(S, a, e, k, w):
                q = max(1, _num(val('água', 2, cat) * _A().G_(a, e))); _A().fere(S, a, e, q, 'o golpe aparado escorre')
        _tempo_volta(S, a, w)
    # quem erra o do vento: o contragolpe
    x = fala_de(S, e)
    if x and x[0] == 'vento' and x[1] == 3 and e['estado'] == 'pe' and a['estado'] == 'pe' and not gv.get('livre') and not gv.get('extra') and not w.get('distancia') and L.dist(a, e) <= 1 and not e['sem_arma']:
        u = aess(e); q = u.get('contra') or [0, 0]; n = q[1] if q[0] == S['r'] else 0; we = arma(S, e)
        curto = _pesada(S, we) or da_familia(S, we, 'vento')
        if curto and u.get('contra_r', -9) == S['r'] - 1: n = 9      # a arma pesada não volta a tempo na rodada seguinte
        if n < (1 if curto else val('vento', 3, _peca(S, we).get('cat'))) and not we.get('distancia'):
            u['contra_r'] = S['r']
            u['contra'] = [S['r'], n + 1]; _viu_todos(S, e, a, 'vento', 3); L.golpe(S, e, a, we, livre='o vento', extra=True)


def p_caiu(S, e):
    L = _L()
    for o in L.de_pe(S, e['lado']):
        if o is not e and L.dist(o, e) <= 1 and (y := defeito(S, o, 'elo')): _tira_pv(S, o, y, .05, f"o que cai ao lado dói: {e['nome']}")
    a = L.por_nome(S, e.get('agressor') or '')
    if not a or a is e or a['estado'] != 'pe' or not _dono(S) or _le(a).get('bateu') != [S['r'], e['nome']]: return
    w = arma(S, a); x = fala_de(S, a, w)
    if not x: return
    k, m = x; cat = _peca(S, w).get('cat') or 1
    if S.get('rx_foi') == [e['nome'], k] or _calou(S, a, e, k, w): return
    if k == 'fogo' and m == 3: _acende(S, e['x'], 2, a['nome']); _diz(S, 'fogo', f"a casa onde {e['nome']} caiu fica acesa: 5% do PV máximo a quem entrar ou terminar ali")
    elif k == 'sombra' and m == 2: a['uni_some'] = True; aess(a)['sumiu'] = True; _diz(S, 'sombra', f"{a['nome']} some: ninguém mira nele até ele agir")
    elif k == 'vida' and m == 1:
        g = min(a['pvmax'] - a['pv'], _num(val('vida', 1, cat) * a['pvmax'])); g = L._cura(S, a, g, a, 'peça', 'vampira') if g > 0 else 0
        if g > 0: a['pv'] += g; _diz(S, 'vida', f"{a['nome']} fecha {g} de PV ({a['pv']}/{a['pvmax']})")
    elif k == 'fome' and m >= 2: aess(a)['mortos'] = _le(a).get('mortos', 0) + 1; _diz(S, 'fome', f"{a['nome']} engorda com o que caiu (+{_num(100 * val('fome', 2, cat))}%)")
    elif k == 'silêncio' and m == 3 and _pronto(S, a, k, 3) == 3: _usa(S, a, k); S['av_calado'] = e['nome']; S['av_calado_r'] = S['r']; aess(a)['costas'] = True; _diz(S, 'silêncio', f"{e['nome']} cai sem som: ninguém percebe")


def _acende(S, x, rodadas, dono):
    E = _mod('elementos')
    if E and hasattr(E, 'acende'): return E.acende(S, x, rodadas)      # a casa que arde é da Magia: a água e a chuva a apagam
    S.setdefault('av_casa', []).append([x, dono, None, 'acesa', S['r'] + rodadas - 1])


def p_pisou(S, f, de):
    """f entrou na casa; True para o passo"""
    L = _L(); proprio = S.get('anda') == f['nome']; a = f.get('av') or {}; casas = abs(f['x'] - de)
    if a.get('sangue') and proprio: a['sangue'][2] = True
    if (q := a.get('espinho')) and f['estado'] == 'pe' and casas:
        if q[0] >= S['r']:
            dano = max(1, _num(q[1] * f['pvmax'])) * casas; teto = max(1, _num(.33 * (a.get('g') or .08 * f['pvmax'])))
            feito = q[4] if q[3] == f['turnos_n'] else 0; dano = max(0, min(dano, teto - feito))
            if dano: q[3] = f['turnos_n']; q[4] = feito + dano; L.diz(S, f"  o espinho rasga {f['nome']}: {dano}"); _pv(S, f, dano)
        else: a.pop('espinho')
    for c in S.get('av_casa') or ():
        if c[3] == 'acesa' and c[4] >= S['r'] and c[0] == f['x'] and f['estado'] == 'pe': _queima_casa(S, f)
    if f['estado'] != 'pe': return True
    if proprio:
        for h in L.inimigos(S, f):
            x = fala_de(S, h) if h.get('ess') else None
            if not x or x[0] != 'espinho' or h['chao'] or not (abs(de - h['x']) <= 1 < L.dist(f, h)) or f['estado'] != 'pe': continue
            w = arma(S, h); u = aess(h); q = u.get('saida') or [0, 0]; n = q[1] if q[0] == S['r'] else 0
            if w.get('distancia') or h['reac'] > 0 and par(S, h, w, 'espinho') != 'um_por_saida' or n >= val('espinho', 1, _peca(S, w).get('cat')) or par(S, h, w, 'espinho') == 'um_por_saida' and h['reac'] > 0: continue
            u['saida'] = [S['r'], n + 1]; _diz(S, 'espinho', f"{h['nome']} ainda pega quem se afasta"); L.golpe(S, h, f, w, livre='o espinho', extra=True)
        x = fala_de(S, f) if f.get('ess') else None
        if x and x[0] == 'tempo' and f['turnos_n'] == 1 and not _le(f).get('uni') and not L._arrancada(S, f): _uma_a_mais(S, f, 'o golpe chega antes')
        if (y := defeito(S, f, 'passagem')) and f['pv'] < f['pvmax'] * .25 and not a.get('torto'):
            nx = f['x'] + (1 if L.D.d(2) == 1 else -1)
            if L._livre(S, f, nx, False) == 'sim': f['x'] = nx; cobrei(S, f, y, f"=passagem{S['r']}", 0, 'ele cai na casa errada')
    elif (y := defeito(S, f, 'vento')) and de != f['x'] and not a.get('levado'):
        nx = f['x'] + (1 if f['x'] > de else -1)
        if L._livre(S, f, nx, False) == 'sim': aess(f); f['av']['levado'] = True; antes = f['x']; f['x'] = nx; cobrei(S, f, y, f"=vento{S['r']}", 0, 'leve demais, o empurrão leva 1 casa a mais'); L._pisou(S, f, antes, anda=''); f['av'].pop('levado')
    return f['estado'] != 'pe'


def p_barra(S, f, nx):
    if not S.get('av_casa'): return False
    L = _L()
    return (L.tem(f, 'sem vida') or L.tem(f, 'imaterial')) and any(c[3] == 'sal' and c[0] == nx and c[4] >= S['r'] for c in S['av_casa'])


def p_vai_lancar(S, f, k, alvo):
    for o in (f, alvo):
        if o and (o.get('av') or {}).get('oco', -1) >= o.get('turnos_n', 0): return 'nenhuma magia sai nem entra ali agora'
    return None


def p_feitico(dano, S, a, e, k, el):
    if el == 'raio':
        for ess in ('raio', 'água'):
            if (y := defeito(S, e, ess)):
                q = _num(dano * .25 * y[2])
                if q > 0: cobrei(S, e, y, f"=raio{S['r']}", 0, f"o raio dói {q} a mais")
                return dano + q
    return dano


def p_feiticou(S, a, e, dano, k, el):
    if e.get('ess') and dano > 0 and e['lado'] != a['lado']:
        x = fala_de(S, e)
        if x and x[0] == 'elo' and x[1] == 3: aess(e)['feitico'] = [dano, el]


def p_cura(g, S, e, de, tipo, k):
    """o PV que entra em e"""
    L = _L(); a = e.get('av') or {}
    if a.get('oco', -1) >= e.get('turnos_n', 0): return 0
    if a.get('sal') and tipo in ('magia', 'poção', 'peça', 'corpo'): return 0
    v = g
    if a.get('podre_ate', -1) >= e.get('turnos_n', 0): v *= .5
    for y in generico(S, e) if not e.get('bicho') else ():
        if y[0] == 'sal': v *= 1 - .2 * min(1, y[2])
        elif y[0] == 'vazio' and tipo in ('poção', 'magia'): v *= 1 - .5 * min(1, y[2])
        else: continue
        cobrei(S, e, y, 'cura', max(0, _num(g - v)), f"a cura rende menos: {max(0, _num(g - v))} de PV se perdem")
    for o in L.de_pe(S, e['lado']):
        if o is not e and L.dist(o, e) <= 1 and (y := defeito(S, o, 'podridão')):
            antes = v; v *= 1 - .25 * min(1, y[2]); cobrei(S, o, y, '=podre', 0, f"cheira: {e['nome']}, colado, se cura 25% menos") if _num(antes - v) else None
    if de is not None and de is not e and a.get('espalha') and L.dist(de, e) <= 1 and e.get('veneno'):
        q = max(1, e['veneno'][0] // 2); ant = de.get('veneno') or [0, 0]; de['veneno'] = [max(q, ant[0]), 2]; a.pop('espalha'); L.diz(S, f"    {de['nome']} se envenena ao acudir {e['nome']} ({q} por rodada)")
    if e.get('ess') and v > 0: aess(e)['curou'] = e.get('turnos_n', 0)
    return max(0, _num(v))


def p_recusa(S, f, ac):
    """é pergunta: não escreve"""
    a = f.get('av') or {}
    if ac[0] == 'levanta' and a.get('fica', -1) >= f['turnos_n']: return f"{f['nome']} não se levanta: o peso o segura no chão"
    if ac[0] == 'atar' and len(ac) > 1:
        o = _L().por_nome(S, ac[1]) if isinstance(ac[1], str) else ac[1]
        if o and (o.get('av') or {}).get('podre_ate', -1) >= o.get('turnos_n', 0): return f"a ferida de {o['nome']} não se ata: está podre"
    if ac[0] == 'animar' or ac[0] == 'hab' and str(ac[1]).startswith(X.SEM_FOGO):
        if a.get('sem_grito', -1) >= f['turnos_n']: return f"{f['nome']} não consegue gritar"
        if defeito(S, f, 'silêncio'): return f"a arma pesa na língua de {f['nome']}: sem brado enquanto ela estiver na mão"
    return None


def p_bateu(S, a, e, casas, dx): return


def p_cenario(E, S, C):
    """luz e som não fazem surpresa: o lado surpreendido é o outro"""
    if not S.get('surpresa'): return
    L = _L()
    for f in S['L']:
        if f['lado'] != S['surpresa'] and not f.get('bicho') and any(y[0] in ('luz', 'som') for y in generico(S, f)):
            L.diz(S, f"  a arma de {f['nome']} cobra: {'brilha' if defeito(S, f, 'luz') else 'canta'}, e não há surpresa"); S['surpresa'] = None; return


# ==================== AS ORDENS ====================
def _qual(S, f, dito):
    d = _sem_acento(dito.strip().lower())
    return next((k for k in ESS if _sem_acento(k) == d), None)


def p_ordem(S, f, txt):
    pal = txt.lower().split()
    if S['r'] == 0 and 'ess' not in f and pal[:1] and pal[0] in ('chamar', 'calar', 'baixar', 'acordar'): _A().refaz(S, f)
    while pal and pal[-1] in POSTURA: pal.pop()
    if not pal: return None
    v = _sem_acento(pal[0]); resto = [p for p in pal[1:] if p not in ('a', 'o')]
    w = arma(S, f)
    if v == 'arrancar' and resto in (['espinho'], ['o', 'espinho']):
        if not (f.get('av') or {}).get('espinho'): sys.exit(f"{f['nome']}: não há espinho cravado")
        if S['r'] == 0: return None
        S['ordens'][f['nome']] = dict(acao='var', ac=['av_ess', 'arranca'], diz='arrancar o espinho'); return f"{f['nome']}: arrancar o espinho (1 ação)"
    if v in ('calar', 'baixar', 'acordar') and resto[:1] == [{'calar': 'arma', 'baixar': 'voz', 'acordar': 'arma'}[v]] and len(resto) == 1:
        x = w.get('ess_fala') or (calada(f, w) and ('', 1))
        if not x: sys.exit(f"{f['nome']}: a arma não pede nada")
        pq = _porque_voz(S, f, w, v, x[1])
        if pq: sys.exit(f"{f['nome']}: {pq}")
        if S['r'] == 0: return _voz(S, f, v)
        S['ordens'][f['nome']] = dict(acao='var', ac=['av_ess', v], diz=' '.join(pal)); return f"{f['nome']}: {' '.join(pal)} (1 ação)"
    if v != 'chamar' or len(pal) < 2: return None
    i = 2 if pal[1:3] == ['a', 'arma'] else 1
    if pal[i:i + 1] == ['arma']:      # a ordem de quem não sabe o que a arma quer: `chamar a arma`
        x = fala_de(S, f, w)
        if not x: sys.exit(f"{f['nome']}: a arma não pede nada agora")
        pal = ['chamar', x[0], *pal[i + 1:]]; txt = ' '.join(pal)
    alvo = None; dito = pal[1]
    if 'em' in pal[2:] and pal[1] != 'tempo':
        i = pal.index('em', 2); dito = ' '.join(pal[1:i]); alvo = ' '.join(pal[i + 1:])
    elif len(pal) > 2 and pal[1] != 'tempo': dito = ' '.join(pal[1:])
    k = _qual(S, f, dito)
    x = fala_de(S, f, w)
    if not k or not x or x[0] != k: return None      # não é desta arma: quem vier depois responde
    n = x[1]; nm = _nm(f, k)
    if k not in X.CHAMA or not any(q <= n for q in X.CHAMA[k]) or k == 'vento' and n > 1: sys.exit(f"{f['nome']}: essa voz não se chama, fala sozinha")
    if k == 'tempo': return _chama_tempo(S, f, txt)
    nivel = max(q for q in X.CHAMA[k] if q <= n); acao, quer = X.CHAMA[k][nivel]; L = _L()
    if k == 'passagem' and nivel == 2 and par(S, f, w, k) == 'volta': sys.exit(f"{f['nome']}: a arma já se atira e volta sozinha, não há o que chamar")
    o = None
    if alvo:
        o = L._quem_e([q for q in S['L'] if q['estado'] == 'pe'], alvo)
        if not o: sys.exit(f'não há de pé quem se chame "{alvo}"')
    if quer and not o: sys.exit(f"{f['nome']}: chamar {nm} em quem? (`chamar {nm} em {f['nome'] if k == 'vida' else _A()._um_nome(S, f)}`)")
    if quer is False and o: sys.exit(f"{f['nome']}: esse chamado não pede alvo")
    if o is not None and k != 'vida' and o['lado'] == f['lado']: sys.exit(f"{f['nome']}: {o['nome']} é dos seus")
    if o is not None and k == 'vida' and o['lado'] != f['lado']: sys.exit(f"{f['nome']}: essa voz só vai para os seus")
    pq = _porque_nao(S, f, k, nivel, o)
    if pq: sys.exit(f"{f['nome']}: {pq}")
    if not acao: return _chama_livre(S, f, k, nivel, o)
    diz_ = f"chamar {nm}" + (f" em {o['nome']}" if o else '')      # o nome da pessoa, não o digitado
    S['ordens'][f['nome']] = dict(acao='var', ac=['av_ess', 'chama', k, o['nome'] if o else None, nivel], diz=diz_); return f"{f['nome']}: {diz_} (1 ação)"


def _porque_voz(S, f, w, v, n):
    """por que calar, baixar ou acordar NÃO se pode agora (a mesma conta na tela e na recusa); n: o nível cheio da voz"""
    baixa = _le(f).get('baixa') == w.get('item')
    if v == 'calar':
        if calada(f, w): return 'a arma já está calada'
        if n == 3 and f['pv'] < f['pvmax'] * .5: return 'a arma não se cala agora, com o dono ferido abaixo da metade'
    if v == 'acordar' and not calada(f, w) and not baixa: return 'a arma já está acordada'
    if v == 'baixar' and (n < 2 or baixa or calada(f, w)): return 'a voz já está no mais baixo'
    return ''


def _pronto_chamado(S, f, k):
    u = _le(f); lei = ESS[k]['lei']; n = val(k, 3, _cat(S, f))
    if lei == 'luta' and (u.get('usos') or {}).get(k, 0) >= n: return 'a arma já se gastou nesta luta'
    if lei == 'uma' and (u.get('usos') or {}).get(k, 0) >= 1: return 'uma vez por luta, e já foi'
    if lei == 'cada' and S['r'] - (u.get('cada') or {}).get(k, -99) < n: return f"a arma ainda espera ({n} rodadas entre uma vez e outra)"
    return None


def _porque_nao(S, f, k, nivel, o=None, tela=False):
    """por que o chamado não sai agora, ou ''. É pergunta: a tela e a recusa usam a mesma conta. `tela`: a tela conta também o que ainda pode mudar até a ação dele (a distância,
    o feitiço que falta): a ordem isso aceita, e a ação explica. Nenhuma frase diz o nome da essência"""
    u = _le(f); L = _L()
    if k == 'sorte':
        if (u.get('usos') or {}).get('sorte', 0) >= val('sorte', nivel, _cat(S, f)): return 'a arma já se gastou nesta luta'
        if o is None and u.get('sorte'): return 'já está chamado'
        if o is not None and nivel == 3 and not u.get('ultimo'): return 'ainda não há dado guardado: golpeie primeiro'
        return ''
    if nivel == 3 and ESS[k]['lei'] in ('luta', 'cada', 'uma') and (pq := _pronto_chamado(S, f, k)): return pq
    if k == 'tempo' and u.get('tempo'): return 'já está chamado'
    if k == 'sombra' and u.get('sombra_em'): return 'já está chamado'
    if k == 'vida' and u.get('curar'): return 'já está chamado'
    if k == 'elo' and tela:
        if not u.get('feitico'): return 'a arma ainda não tem o que devolver'
        if o is not None and L.dist(f, o) > 8: return f"{o['nome']} está longe demais"
    if k == 'passagem' and nivel >= 2:
        w = arma(S, f); alc = val('passagem', nivel, _cat(S, f))
        if w.get('distancia'): return 'não com arma de tiro na mão'
        if nivel == 3 and u.get('atirou') == S['r']: return 'uma vez por rodada, e já foi'
        if tela and o is not None and L.dist(f, o) > alc: return f"{o['nome']} está fora do alcance ({alc} casas)"
    return ''


def _voz(S, f, v):
    w = arma(S, f); k = w.get('item'); a = f.setdefault('av', {})
    if w.get('alc0') is not None: w['alcance'] = w.pop('alc0')
    f.setdefault('ess', {})      # sem isto a conta do corpo, numa arma que só tinha a essência calada, não se escreve, e a voz volta no começo da luta
    if v == 'baixar': aess(f)['baixa'] = k; txt = f"{f['nome']} baixa a voz da arma (um nível abaixo)"
    elif v == 'calar':
        a.setdefault('calada', []).append(k); txt = f"{f['nome']} cala a arma: some o poder, o defeito e o sinal"
        _descarrega(f); _A().refaz(S, f)
    else:
        a['calada'] = [q for q in a.get('calada') or () if q != k]; u = aess(f); u.pop('baixa', None); _A().refaz(S, f)
        for y in generico(S, f, w):
            if y[0] in ('peso', 'terra'): _carrega(S, f, y)
        if not u.get('acordou'): u['acordou'] = 1; txt = f"{f['nome']} acorda a arma: o primeiro golpe tem +2"
        else: txt = f"{f['nome']} acorda a arma"
    _alcance(S, f)
    if S['r'] == 0: return txt
    _L().diz(S, '  ' + txt); return True


def _chama_livre(S, f, k, nivel, o):
    u = aess(f); n_ = f['nome']; s = sabe(f, k)
    def diz_(t): return f"{n_}: {t}" if s else f"{n_}: a arma atende" + (f" (contra {o['nome']})" if o else '')
    if k == 'vento': u['sair'] = not u.get('sair'); return diz_('sai 1 casa depois de ferir' if u['sair'] else 'fica onde fere') + ('' if s else (' (ligado)' if u['sair'] else ' (desligado)'))
    if k == 'passagem': u['atravessa'] = not u.get('atravessa'); return diz_('aparece do outro lado de quem fere' if u['atravessa'] else 'fica onde fere') + ('' if s else (' (ligado)' if u['atravessa'] else ' (desligado)'))
    if k == 'sombra': _usa(S, f, k); u['sombra_em'] = o['nome']; return diz_(f"o próximo golpe em {o['nome']} vai na sombra (a proteção cai)")
    if k == 'sorte':
        _usa(S, f, k)
        if o is None: u['sorte'] = True; return diz_('guarda a sorte para o próximo golpe (rola de novo se errar)')
        if nivel == 2: u['sorte_em'] = o['nome']; return diz_(f"chama a sorte contra {o['nome']}: o próximo golpe de {o['nome']} que acertar rola de novo")
        u['troca'] = [o['nome'], u['ultimo']]; u.pop('dar', None); return diz_(f"troca o dado: {o['nome']} rola o que foi de {n_} ({_L()._n(u['ultimo'][0])}), e {n_} o de {o['nome']}")
    return None


def _chama_tempo(S, f, txt):
    """valida a ORDEM numa cópia; guarda só o texto"""
    nm = _nm(f, 'tempo')
    resto = txt.strip().partition(' ')[2].strip()
    resto = resto.partition(' ')[2].strip() if _sem_acento(resto.lower()).startswith('tempo') else resto
    if resto.startswith('e '): resto = resto[2:].strip()
    if not resto or resto == 'e': sys.exit(f"{f['nome']}: chamar {nm} e o quê? (`chamar {nm} e recuar`)")
    pq = _porque_nao(S, f, 'tempo', 3)
    if pq: sys.exit(f"{f['nome']}: {pq}")
    if _sem_acento(resto.lower()).startswith('chamar'): sys.exit(f"{f['nome']}: um chamado não chama outro")
    for x in S['L']: resto = re.sub(rf"(?i)(?<!\w){re.escape(x['nome'])}(?!\w)", x['nome'], resto)      # o nome da pessoa, não o digitado
    if f['lado'] == 'A':
        c, o = G.de_lado(S, f); _L().ordem(c, f"{o['nome']}: {resto}")
    aess(f)['tempo'] = resto
    return f"{f['nome']}: " + (f"se o próximo golpe errar, volta a ação e {f['nome']} faz" if sabe(f, 'tempo') else 'a arma guarda a ordem') + f": {resto} (dito antes, de graça; a ação a mais não conta)"


def _tempo_volta(S, a, w):
    u = _le(a); t = u.get('tempo')
    if not t or a['estado'] != 'pe' or a['chao'] or a.get('_a_mais') or _gv(S).get('livre') or _gv(S).get('extra'): return
    x = fala_de(S, a, w)
    if not x or x[0] != 'tempo' or x[1] < 3: return
    L = _L(); aess(a).pop('tempo'); _usa(S, a, 'tempo'); a['fol'] += w['folego']; a['_uni_mais'] = a.get('_uni_mais', 0) + 1; u = aess(a); u['uni'] = a['turnos_n']
    L.diz(S, f"  o golpe não houve: a ação e o fôlego de {a['nome']} voltam, e {a['nome']} faz: {t}")
    if not a.get('controla'): u['agora'] = t; return
    era = S['ordens'].get(a['nome'])
    try: L.ordem(S, f"{a['nome']}: {t}")
    except SystemExit as e: L.diz(S, f"    (não pode agora: {e})"); return
    n = S['ordens'].get(a['nome'])
    if n is not None and n is not era and not L.de_uma_vez(n): S['ordens'][a['nome']] = dict(acao='var', ac=['av_ess', 'agora', n.get('acao'), n.get('alvo')], diz=t, antes=era)


def _agora(S, f, acao, alvo):
    L = _L(); f['recarga'] = 0
    if acao == 'recuar':
        if L._anda(S, f, -L.frente(f), recuo=True): f['fol'] -= 1; L.diz(S, f"  {f['nome']} recua")
        else: f['resguardo'] = True
    elif acao == 'folego':
        g = L.rola(T.TOMA_FOLEGO[0]) + T.TOMA_FOLEGO[1]; f['fol'] = min(f['folmax'], max(f['fol'], 0) + g); f['resguardo'] = True; L.diz(S, f"  {f['nome']} toma fôlego ({f['fol']}/{f['folmax']})")
    elif acao == 'atacar':
        w = arma(S, f); al = [x[0] for x in L.alvos(S, f, w)]; o = L.por_nome(S, alvo) if isinstance(alvo, str) else None
        o = o if o in al else (al[0] if al else None)
        if o: _A().bate(S, f, o, w, 'o golpe da ordem')
        else:
            r = L._rumo(S, f, w)
            if r and L._anda(S, f, r): f['fol'] -= 1; L.diz(S, f"  {f['nome']} avança")
            else: f['resguardo'] = True
    else: f['resguardo'] = True


def p_acao(S, f, ac):
    if ac[0] != 'av_ess': return False
    L = _L(); v = ac[1]
    if v == 'arranca': livra(S, f); return True
    if v == 'agora': _agora(S, f, ac[2], ac[3] if len(ac) > 3 else None); return True
    if v in ('calar', 'baixar', 'acordar'): _voz(S, f, v); return True
    k, alvo, nivel = ac[2], ac[3], ac[4]; w = arma(S, f); x = fala_de(S, f, w); o = L.por_nome(S, alvo) if alvo else None
    if not x or x[0] != k or (alvo and (not o or o['estado'] != 'pe')):
        antes = f.get('_uni_mais', 0); _A()._volta_acao(S, f, f"{f['nome']}: o chamado não vale mais")
        if f.get('_uni_mais', 0) > antes: aess(f)['uni'] = f['turnos_n']
        return True
    cat = _peca(S, w).get('cat') or 1
    if k == 'terra':
        _usa(S, f, k); _diz(S, k, f"{f['nome']} bate no chão")
        for q in [q for q in L.de_pe(S) if q is not f and L.dist(q, f) <= 1]:
            em_pe = not q['chao']; L._carga(S, q, w, 'pernas', 8, q['partes'].get('pernas'), False, False)
            if em_pe and q['estado'] == 'pe': _A().fere(S, f, q, max(1, _num((X.TOMBO if q['chao'] else X.ABALO) * q['pvmax'])), 'o tombo' if q['chao'] else 'o tremor')      # quem cai se machuca mais; quem fica de pé leva o tremor nas pernas
    elif k == 'sal':
        _usa(S, f, k); x_ = f['x'] + L.frente(f); S.setdefault('av_casa', []).append([x_, f['nome'], w.get('item'), 'sal', S['r'] + 2]); _diz(S, k, f"{f['nome']} risca a casa à frente: morto e espírito não passam por 3 rodadas")
    elif k == 'vida': _usa(S, f, k); aess(f)['curar'] = [o['nome']]; _diz(S, k, f"o próximo golpe de {f['nome']} que ferir cura {o['nome']}")
    elif k == 'elo':
        q = _le(f).get('feitico')
        if not q or L.dist(f, o) > 8: L.diz(S, f"  {f['nome']}: a arma não guarda feitiço nenhum"); return True
        _usa(S, f, k); aess(f).pop('feitico'); _A().fere(S, f, o, max(1, q[0] // 2), 'o que ela guardou sai')
    elif k == 'passagem':
        alc = val('passagem', nivel, cat)
        if L.dist(f, o) > alc or w.get('distancia') or (nivel == 3 and _le(f).get('atirou') == S['r']): L.diz(S, f"  {f['nome']} não alcança {o['nome']} ({alc} casas)"); f['resguardo'] = True; return True
        aess(f)['atirou'] = S['r']
        w2 = dict(w, distancia=nivel == 2, alcance=alc, acerto=w['acerto'])
        _A().bate(S, f, o, w2, 'a arma atirada')
    return True


# ==================== O ROBÔ ====================
def p_robo(S, f):
    """a ação que quem não é comandado faz com a essência, ou None. Não escreve"""
    L = _L()
    if (f.get('av') or {}).get('espinho') and f['fol'] >= 1 and f['pv'] < f['pvmax'] * .5: return ('av_ess', 'arranca')
    if (t := _le(f).get('agora')): return ('av_ess', 'agora', 'recuar' if 'recuar' in t else 'folego' if 'fôlego' in t or 'folego' in t else 'atacar', None)
    if f.get('bicho') or not f.get('ess') or f['chao'] or f['fol'] < 2: return None
    w = arma(S, f); x = fala_de(S, f, w)
    if not x or x[1] < 2 or (x[1] < 3 and x[0] not in ('passagem',)): return None
    k, n = x
    if k in X.CHAMA and n == 3 and ESS[k]['lei'] in ('luta', 'cada') and _pronto_chamado(S, f, k): return None
    colados = [o for o in L.inimigos(S, f) if L.dist(o, f) <= 1]
    if k == 'terra' and len(colados) >= 2 and not any(o is not f and L.dist(o, f) <= 1 for o in L.de_pe(S, f['lado'])): return ('av_ess', 'chama', k, None, 3)
    if k == 'vida':
        o = next((o for o in L.de_pe(S, f['lado']) if o is not f and o['pv'] < o['pvmax'] * .5), None)
        if o and not _le(f).get('curar'): return ('av_ess', 'chama', k, o['nome'], 3)
    if k == 'sal' and any(L.tem(o, 'sem vida') or L.tem(o, 'imaterial') for o in colados) and not any(c[3] == 'sal' and c[4] >= S['r'] for c in S.get('av_casa') or ()): return ('av_ess', 'chama', k, None, 3)
    if k == 'elo' and _le(f).get('feitico'):
        o = next(iter(L.inimigos(S, f)), None)
        if o and L.dist(f, o) <= 8: return ('av_ess', 'chama', k, o['nome'], 3)
    if k == 'passagem' and not colados and not L.alvos(S, f, w) and not w.get('distancia') and not (n == 2 and par(S, f, w, k)):
        o = next((o for o in sorted(L.inimigos(S, f), key=lambda o: (o.get('mana') or 0) <= 0) if L.dist(f, o) <= val('passagem', n, _peca(S, w).get('cat'))), None)
        if o and _le(f).get('atirou') != S['r']: return ('av_ess', 'chama', k, o['nome'], n)
    return None


def p_alvo(S, f, limpos):
    """(quem não é comandado) o alvo que uma essência, a dele ou a de um dos seus, pôs em jogo: o preso no gelo que o impacto trinca; o que um dos seus feriu agora, para quem tem o elo. Não escreve"""
    if f.get('controla') or f.get('bicho') or len(limpos) < 2: return None
    if arma(S, f).get('golpe') == 'impacto':
        for x in limpos:
            if (q := (x[0].get('av') or {}).get('gelo')) and q[1] and x[0].get('turnos_n', 0) <= q[2]: return x
    if S.get('av_elo') and (v := fala_de(S, f)) and v[0] == 'elo' and v[1] >= 2:
        for x in limpos:
            if any(n != f['nome'] and r >= S['r'] - 1 for n, r in ((x[0].get('av') or {}).get('ferido') or {}).items()): return x
    return None


def p_turno_robo(S, f):
    """(no luta.turno de quem não é comandado) o chamado de graça: sorte, sombra, tempo"""
    w = arma(S, f); x = fala_de(S, f, w)
    if not x or f.get('controla') or f.get('bicho'): return
    k, n = x; u = _le(f)
    al = [q[0] for q in _L().alvos(S, f, w)]
    if not al: return
    if k == 'sorte' and not u.get('sorte') and (u.get('usos') or {}).get('sorte', 0) < val('sorte', n, _cat(S, f)): _chama_livre(S, f, k, 1, None); _L().diz(S, f"  {f['nome']} guarda a sorte")
    elif k == 'sombra' and n == 3 and not u.get('usos', {}).get('sombra') and (o := max(al, key=lambda o: sum(p['rd'] for p in o['partes'].values()))): _chama_livre(S, f, k, 3, o); _L().diz(S, f"  a lâmina de {f['nome']} escurece na direção de {o['nome']}")
    elif k == 'tempo' and n == 3 and not u.get('tempo') and _pronto_chamado(S, f, 'tempo') is None: aess(f)['tempo'] = 'folego' if f['fol'] < 3 else 'atacar'


# ==================== A TELA ====================
def p_opcoes(S, f):
    """toda ordem listada sai digitada igual, ou a recusa explica. Sem a página, a ordem é `chamar a arma` e nada diz o nome"""
    S, f = _antes(S, f); w = arma(S, f); L = _L()
    if not w.get('ess_fala') and not calada(f, w): return []
    if calada(f, w): return [dict(k='av_ess_acordar', nome='acordar a arma', ordem='acordar a arma', faz='volta o poder, o defeito e o sinal; o primeiro golpe tem +2', preco='de graça' if S['r'] == 0 else '1 ação', pode=True, porque='')]
    x = fala_de(S, f, w)
    if not x: return []
    k, n = x; out = []; s = sabe(f, k); cheio = w['ess_fala'][1]
    preco = 'de graça' if S['r'] == 0 else '1 ação'
    niveis = [q for q in X.CHAMA.get(k, {}) if q <= n and not (k == 'vento' and n > 1)]
    if niveis and not (k == 'passagem' and max(niveis) == 2 and par(S, f, w, k) == 'volta'):
        nv = max(niveis); acao, quer = X.CHAMA[k][nv]; nm = _nm(f, k); ordem = f'chamar {nm}'; o = None
        if k == 'tempo': ordem += ' e recuar'
        elif quer:
            if k == 'vida': o = min([q for q in L.de_pe(S, f['lado'])], key=lambda q: (q['pv'] / q['pvmax'], q['nome']), default=None)
            else: o = min(L.inimigos(S, f), key=lambda q: (L.dist(f, q), q['nome']), default=None)
            ordem += f" em {o['nome']}" if o else ''
        pq = 'ninguém ao alcance' if quer and not o else _porque_nao(S, f, k, nv, o, tela=True)
        out.append(dict(k='av_ess_chamar', nome=f'chamar {nm}' if s else 'a arma pede alguma coisa: ?', ordem=ordem, faz=ESS[k][f'f{nv}'].replace('`', '') if s else '?',
                        preco=('1 ação' if acao else 'de graça') if s else '?', pode=not pq, porque=pq))
    for v, ordem, faz in (('calar', 'calar a arma', 'some o poder, o defeito e o sinal'), ('baixar', 'baixar a voz', 'a arma fala um nível abaixo')):
        if v == 'baixar' and cheio < 2: continue
        pq = _porque_voz(S, f, w, v, cheio)
        out.append(dict(k='av_ess_' + v, nome=ordem, ordem=ordem, faz=faz, preco=preco, pode=not pq, porque=pq))
    return sorted(out, key=lambda o: not o['pode'])[:3]


def p_linha(S, f):
    u = _le(f); a = f.get('av') or {}; L_ = []
    if a.get('calada'): L_.append('arma calada')
    if u.get('baixa'): L_.append('voz baixa')
    for tem, k, txt in ((u.get('sorte'), 'sorte', 'sorte guardada'), (u.get('troca') and u['troca'][1], 'sorte', f"dado guardado: {_L()._n((u.get('troca') or [0, [0]])[1][0])}"),
                        (u.get('tempo'), 'tempo', f"tempo chamado: {u.get('tempo')}"), (u.get('sombra_em'), 'sombra', f"a sombra de {u.get('sombra_em')}")):
        if tem: L_.append(txt if sabe(f, k) else 'a arma guarda alguma coisa')
    if u.get('mente') and (al := _L().inimigos(S, f)): L_.append(f"vê o fraco de {al[0]['nome']}: {fraca(S, al[0])}")
    if a.get('oco', -1) >= f.get('turnos_n', 0): L_.append('sem magia')
    if a.get('sal'): L_.append('a ferida não fecha com magia')
    if a.get('podre_ate', -1) >= f.get('turnos_n', 0): L_.append('ferida podre')
    if a.get('espinho'): L_.append('espinho cravado (`arrancar espinho`)')
    return L_


def p_esconde(S, o):
    """na cópia da leitura: o que o inimigo ainda não mostrou"""
    u = (o.get('av') or {}).get('ess')
    if u:
        for k in ('tempo', 'sorte', 'sorte_em', 'troca', 'sombra_em', 'curar', 'sair', 'atravessa'): u.pop(k, None)


# ==================== O MUNDO ====================
def pagina_txt(k, n):
    r = ESS[k]; return f"{k} na arma, {X.PAGINA_NIVEL[n]}: {r[f'f{n}']}. O preço: {r['defeito']}." + (f" {r['grupo']}." if r.get('grupo') else '')


def p_ficha(E, p, F):
    """o registro de luta: o que a peça de quem luta já sabe, o que apodreceu e o que dorme"""
    mc = p.get('marca') or {}; lv = mc.get('caderno') or {}; hoje = E['relogio']['dia']; oc = (E.get('mundo') or {}).get('oculto') or {}
    if (r := sorted(k for k, v in lv.items() if v and k.startswith('ess/') and k.partition('@')[2].startswith('arma'))): F['av_sabe'] = r
    podre = {}; dorme = []
    for it in _pecas(F):
        iid = it.get('id')
        if not iid: continue
        if (q := oc.get(f'armas_var/podre/{iid}')): podre[iid] = q
        if it.get('tipo') == 'arma' and (u := oc.get(f'armas_var/usou/{iid}')) is not None and hoje - u >= 7 and _viva(it): dorme.append(it.get('item') or iid)
    if podre: F['av_podre'] = podre
    if dorme: F['av_dorme'] = dorme


def _viva(it):
    """a arma de parte de chefe ou de núcleo cuja essência é a vida (o defeito dela é de quem trata)"""
    import essencias
    MT = _mod('tabelas_materiais'); r = MT.MATERIAL.get(it.get('materia_de')) if MT else None
    return bool(r and r.get('de') == 'chefe' and r['essencia'] == 'vida' and not it.get('dada')) or essencias._nucleo(it) == 'vida'


def _pecas(F):
    eq = F.get('equip') or {}
    return [it for it in [eq.get(k) for k in ('arma', 'arma2', 'escudo', 'foco', 'amuleto')] + list(eq.get('armaduras') or []) if it]


def p_volta(E, S, f, pid, ja):
    """o que volta ao mundo: as páginas do que viu, o que apodreceu, o uso da arma viva, o que a mente aprendeu"""
    ef = []; p = E['gente'][pid]; hoje = E['relogio']['dia']; O = lambda k, v: ['mundo', 'oculto', k, 'poe', v]
    w = arma(S, f); it = S['itens'].get(w.get('item')) or {}; iid = it.get('id')
    if iid and it.get('tipo') == 'arma' and _viva(it) and (w.get('item') not in (f.get('av_dorme') or ()) or _le(f).get('acordou_sangue')): ef.append(O(f'armas_var/usou/{iid}', hoje))
    for chave, k in (f.get('av') or {}).get('podre') or ():
        q = (S['itens'].get(chave) or {}).get('id')
        if q: ef.append(O(f'armas_var/podre/{q}', k))
    if iid and defeito(S, f, 'mente', w) and (f['feridas'][f.get('feridas_antes', 0):] and any(g for _, g in f['feridas'][f.get('feridas_antes', 0):]) or any(o.get('agressor') == f['nome'] and o['estado'] == 'morto' and not o.get('bicho') for o in S['L'])): ef.append(O(f'armas_var/mente/{pid}', [hoje, iid]))
    if f['estado'] == 'morto' or not (f.get('controla') or p.get('jogador')): return ef
    import caderno
    for chave, n in sorted(((S.get('av_ess_viu') or {}).get(f['nome']) or {}).items()):
        k, _, resp = chave.partition('@')
        if resp:
            import tabelas_materiais as TM
            ef += caderno.aprende(E, pid, f'ess/{k}@resposta', f"{k}, o que a cala: {TM.RESPOSTA[k][2]}.")
        else:
            sfx = 'arma' if n == 1 else f'arma{n}'
            ef += caderno.aprende(E, pid, f'ess/{k}@{sfx}', pagina_txt(k, n))
            if n > 1: ef += caderno.aprende(E, pid, f'ess/{k}@arma', pagina_txt(k, 1))
    return ef


def p_conserto(E, pid, iid, q):
    """o conserto acorda o que apodreceu"""
    if ((E.get('mundo') or {}).get('oculto') or {}).get(f'armas_var/podre/{iid}'):
        import estado
        estado.aplica(E, 'variedade', [['mundo', 'oculto', f'armas_var/podre/{iid}', 'poe', None]], texto='o que tinha apodrecido na peça volta')


def p_bloco(E, pid, esforco, dorme_):
    """mente: depois de ferida grave ou de matar gente, a noite rende metade do sono"""
    q = ((E.get('mundo') or {}).get('oculto') or {}).get(f'armas_var/mente/{pid}')
    if not dorme_ or not q or E['relogio']['dia'] - q[0] > 1: return []
    import materiais_defeito as D_, tabelas_mundo as M
    it = (E['itens'].get('itens') or {}).get(q[1])
    if not it or it.get('dono') != pid: return []
    n = min(E['gente'][pid]['corpo']['sono'], -(M.SONO_CAMA if dorme_ == 'cama' else M.SONO_CHAO) // 2 + (dorme_ == 'cama'))      # metade do que o bloco tira (de 3, 2; de 2, 1)
    if n <= 0: return []
    D_.cobrou(E, it, 'sono', n)
    return [['pessoa', pid, 'sono', 'soma', n]]


def p_mostra(E, it, pid):
    """ao examinar uma arma: a essência que ele conhece, o que faz, e o que o corpo vestido faria com ela (antes de vestir)"""
    import essencias, caderno
    L = []; p = E['gente'].get(pid) or {}
    if it.get('tipo') != 'arma': return L
    ps = essencias.da_peca(it)
    for k, n, de in ps:
        if de == 'núcleo':      # o núcleo só toca na arma (o poder dele é da peça); o que ele COBRA de quem a empunha é daqui
            if not it.get('dada'): L.append(f"O núcleo na lâmina cobra de quem a empunha: {ESS[k]['defeito']}." if caderno.sabe(p, f'ess/{k}@arma') else 'O núcleo na lâmina cobra alguma coisa: ?')
            continue
        if caderno.sabe(p, f'ess/{k}@arma'):
            L.append(f"Na arma: {ESS[k][f'f{n if n == 1 or caderno.sabe(p, f'ess/{k}@arma{n}') else 1}']}." + (f" {ESS[k]['grupo']}." if ESS[k].get('grupo') else ''))
        else: L.append('A lâmina quer alguma coisa: ?')
    if ps and not it.get('uso') == 'arma' and it.get('dono') == pid:
        todas = [x for x in (E['itens'].get('itens') or {}).values() if x.get('dono') == pid and x.get('uso') and x.get('tipo') != 'arma' and (x.get('dur') or [1])[0] > 0]
        sem = essencias.no_corpo([('nova', it)]); com = essencias.no_corpo([('nova', it)] + [(x.get('id'), x) for x in todas])
        for k, n in (sem['usos'].get('arma') or {}).items():
            q = (com['usos'].get('arma') or {}).get(k, 0)
            if q < n: L.append(f"Com o que você veste, a voz da arma {'cala' if not q else 'cai um degrau'}: vestir pode desarmar.")
    return L


def ensina(E, pid, quem, pagina):
    """(armas_var.pergunta) `ess/E@arma`: conta quem traz a essência numa arma sua ou já tem a página (1 bloco). Quem não sabe e o nome que não existe: a mesma frase"""
    import estado, caderno, essencias
    q = E['gente'][quem]; p = E['gente'][pid]; k = pagina.removeprefix('ess/').partition('@')[0]
    nao = f"{q['nome']} não sabe contar isso. Nada mudou."
    if k not in ESS or pagina != f'ess/{k}@arma': sys.exit(nao)
    tem = any(x.get('dono') == quem and x.get('tipo') == 'arma' and k in {y[0] for y in essencias.da_peca(x)} for x in E['itens']['itens'].values())
    if not tem and not caderno.sabe(q, pagina): sys.exit(nao)
    if caderno.sabe(p, pagina): sys.exit('você já tem essa página. Nada mudou.')
    t = pagina_txt(k, 1)
    estado.aplica(E, 'variedade', caderno.aprende(E, pid, pagina, t), onde=p['lugar'], quem=[pid, quem], texto=f"{q['nome']} fala a {p['nome']} do que uma lâmina quer")
    _A()._bloco(E, pid, f"{p['nome']} ouve {q['nome']}")
    return t
