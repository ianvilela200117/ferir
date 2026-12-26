#!/usr/bin/env python3
"""combina_var.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 2: DUAS PEÇAS QUE CONVERSAM (as doze combinações de luta e a ordem `juntar`).
A tabela: tabelas_efeitos_var.COMB. O desenho: projeto/etapa_variedade/areas/02_efeitos.md, seções 6 e 7. As quatro de fora da luta moram em reacoes.py.

AS LEIS NO CÓDIGO: nasce de dois efeitos acordados no mesmo corpo (`combina`), nunca se grava na peça; uma por corpo e por luta (`f['comb']`); acesa, os pais com '!' saem das cópias da luta (o número deles fica em
`v`); `dois`: o segundo pai pode estar num aliado colado, e o troco cai nos dois; peça quebrada desfaz a conversa (`_viva`).
QUEM ACENDE: o jogador com a página, só com `juntar NOME`; sem a página, o primeiro gatilho dá o sinal e, noutra luta, ela acende sozinha e a página se escreve (reacoes grava); os outros, do nível 20 para cima, no gatilho.
OS CAMPOS  f['comb_pode'] = [chaves] · f['comb'] = dict(k, v: {pai: número}, pecas: [chaves de S['itens']], com: o aliado, e o estado de cada uma) · f['comb_quer'] · f['comb_sinal'] = [chaves] · f['comb_foi'] = [chaves]
           f['comb_feriu'] = [nomes] · f['comb_fugas'] = [nomes] · f['comb_golpes'] = [rodada, quantos]"""
import sys

import ganchos as G
import tabelas as T
import tabelas_efeitos_var as V
import estados_var as EV
import efeitos_var as FX

COMB = V.COMB
NA_LUTA = tuple(k for k in COMB if k not in V.FORA)
O = 55
_L, _M, _U = FX._L, FX._M, FX._U


def pais(k): return tuple(p.strip('!') for p in COMB[k]['pais'])
def cala(k): return tuple(p[:-1] for p in COMB[k]['pais'] if p.endswith('!'))
def n_(k): return COMB[k].get('n') or {}


def _pecas(f):
    """[(o dict da fonte ou da arma, a chave da peça, os efeitos)] do corpo"""
    return [(w, w.get('item'), w.get('efeitos') or {}) for w in (f.get('arma'), f.get('arma2')) if w] + [(s, s['item'], s['efeitos']) for s in f.get('fontes') or ()]


def _onde(S, f, k):
    """(a fonte, a chave da peça, o número) do efeito k acordado neste corpo, ou None"""
    return next(((d, i, ef[k]) for d, i, ef in _pecas(f) if k in ef and (i is None or _L().inteiro(S, i))), None)


def combina(f):
    """as combinações de luta que este corpo pode acender: as que têm os dois pais nele (as de `dois` com um aliado se veem na hora). Lê, não muda nada"""
    ks = {k for _, _, ef in _pecas(f) for k in ef}
    return [k for k in NA_LUTA if set(pais(k)) <= ks]


def _aliado(S, f, k):
    """o aliado colado que traz o pai que falta (só nas de `dois`; f traz o primeiro, que é o do gatilho dele)"""
    return next((o for o in _L().de_pe(S, f['lado']) if o is not f and _L().dist(o, f) <= 1 and _onde(S, o, k)), None)


@G.em('luta.abre', O)
def _abre(S): _marca(S)


def _marca(S):
    for f in S['L']:
        if f.get('comb_olhado'): continue
        ks = combina(f); d = [k for k in NA_LUTA if COMB[k].get('dois') and k not in ks and any(_onde(S, f, p) for p in pais(k)) and any(_onde(S, o, q) for o in S['L'] if o is not f and o['lado'] == f['lado'] for q in pais(k) if not _onde(S, f, q))]
        if ks or d: f['comb_pode'] = ks + d; f['comb_olhado'] = True; S.setdefault('fxv', {}).setdefault('n', len(S['L']))


def entrou(S):
    """alguém chegou no meio: as peças dele também conversam"""
    _marca(S)
    if S.get('fxv') is not None: S['fxv']['comb_n'] = len(S['L'])


@G.em('luta.rodada', O)
def _rodada(S):
    if S.get('fxv') is not None and S['fxv'].get('comb_n') != len(S['L']): _marca(S); S['fxv']['comb_n'] = len(S['L'])


# ---------- acender ----------
def _sabe(f, k): return any(str(x).rpartition('/')[2] == k for x in f.get('rx_sabe') or ())


def _viva(S, f, k):
    """a combinação k está acesa em f, com as peças inteiras? Só responde: é pergunta da tela. Quem a dá por acabada é `_confere`"""
    c = f.get('comb')
    return c if c and c['k'] == k and not c.get('fim') and all(i is None or _L().inteiro(S, i) for i in c['pecas']) else None


def _confere(S):
    """(no golpe, no turno e no fim da rodada; nunca na tela) a peça que quebrou desfaz a conversa, e o nó que acabou se solta"""
    for f in S['L']:
        c = f.get('comb')
        if not c or c.get('fim'): continue
        if not _viva(S, f, c['k']): c['fim'] = True; _L().diz(S, f"    a conversa das peças de {f['nome']} se desfaz")
        elif c.get('no') and not _atado(S, f): c.pop('no')


def vez(S, f, k):
    """o gatilho de k aconteceu em f: devolve o registro da combinação acesa (acende-a agora, se é a vez dela), ou None (e o sinal, se é a primeira que ele vê)"""
    if k not in (f.get('comb_pode') or ()): return None
    if f.get('comb'): return _viva(S, f, k)
    L = _L()
    if f.get('controla') or f.get('comb_quer'):
        if f.get('comb_quer') != k:
            if _sabe(f, k): return None                      # com a página, só quando ele quer
            if k not in (f.get('comb_viu') or ()):
                if k not in f.setdefault('comb_sinal', []): f['comb_sinal'].append(k); L.diz(S, f"    {COMB[k]['sinal']}: ?"); L._para(S, f, f"{COMB[k]['sinal']}: ?", so_controlado=True)
                return None
    elif f['nivel'] < V.SABE_NIVEL: return None
    fo = [(p, _onde(S, f, p), f) for p in pais(k)]; com = None
    for i, (p, q, _) in enumerate(fo):
        if q is None:
            o = _aliado(S, f, p) if COMB[k].get('dois') else None
            if o is None: return None
            fo[i] = (p, _onde(S, o, p), o); com = o
    c = f['comb'] = dict(k=k, v={p: q[2] for p, q, _ in fo}, pecas=[q[1] for _, q, _ in fo], com=com['nome'] if com else None, r=S['r'])
    for p in cala(k):
        for quem in {id(x[2]): x[2] for x in fo}.values():
            for d, _, ef in _pecas(quem):
                if p in ef: d['efeitos'] = {a: b for a, b in ef.items() if a != p}
    f.setdefault('comb_foi', []).append(k); L._conta(S, 'comb_' + k); L._conta(S, 'comb'); S['fxv'].setdefault('comb_vistas', {})[k] = 1
    L.diz(S, f"  · as peças de {f['nome']} se falam: {COMB[k]['nome'] if _sabe(f, k) or not f.get('controla') and k in _sabe_mesa(S) else '?'} ·"); L._para(S, f, f"as peças de {f['nome']} se falam", so_controlado=True)
    return c


def _sabe_mesa(S): return {str(x).rpartition('/')[2] for o in S['L'] if o.get('controla') for x in o.get('rx_sabe') or ()}


@G.em('luta.ordem', O)
def _ordem(S, f, txt):
    p = txt.split()
    if not p or p[0] != 'juntar' and not (p[0] == 'chamar' and len(p) > 1 and FX._limpo(p[1]) == 'espelho'): return None
    if p[0] == 'chamar': return _ordem_espelho(S, f, ' '.join(p[2:]))
    d = {w for w in FX._limpo(' '.join(p[1:])).split() if w not in ('o', 'a', 'de', 'do', 'da', 'em', 'que')}; ks = [k for k in f.get('comb_pode') or () if _sabe(f, k)]
    k = [k for k in ks if d and d <= set(FX._limpo(COMB[k]['nome']).split())]
    if len(k) != 1: sys.exit('juntar o quê? ' + (', '.join(COMB[k]['nome'] for k in ks) if ks else f"{f['nome']} não conhece conversa nenhuma entre as peças que traz"))
    k = k[0]
    if f.get('comb'): sys.exit('as peças já se falaram nesta luta: é uma por corpo')
    f['comb_quer'] = k; return f"{f['nome']} deixa as peças se falarem: {COMB[k]['nome']} acende quando {COMB[k]['quando']}. Troco: {COMB[k]['troco']}"


# ---------- o golpe ----------
@G.em('luta.golpeou', O)
def _golpeou(S, a, e, w, dano, parte):
    if S.get('fxv') is None or w.get('sombra'): return
    _confere(S); L = _L(); pa, pe = a.get('comb_pode'), e.get('comb_pode'); perto = not w.get('distancia') and not w.get('area'); livre = (S.get('gv') or {}).get('livre'); ferro = dano > 0
    if pa and ferro:
        if 'nome_que_corre' in pa and (a.get('comb_feriu') is None or e['nome'] not in a['comb_feriu']): a.setdefault('comb_feriu', []).append(e['nome'])
        if 'bate_estaca' in pa and perto and livre in (None, False, '', 'o segundo golpe') and e['chao'] and e['estado'] == 'pe' and vez(S, a, 'bate_estaca'): _prega(S, a, e)
        if (c := _viva(S, a, 'resposta_do_ferro')) and c.get('q') and e['estado'] == 'pe' and (livre == 'o segundo golpe' or a['fx_usos'].get('segundo_golpe', 0) >= ((w.get('efeitos') or {}).get('segundo_golpe') or 0)): q = c.pop('q') if livre == 'o segundo golpe' else c.pop('q') // 2; L._conta(S, 'comb_resposta_sai'); _U()._fere(S, a, e, q, 'a arma devolve o que a armadura levou')
        if 'rastro_quente' in pa and perto and not livre and e['estado'] == 'pe' and e['pv'] < e['pvmax'] * n_('rastro_quente')['resto'] and e['nome'] not in a.get('comb_rastro', ()) and (o := _rastro(S, a, w, e)):
            a.setdefault('comb_rastro', []).append(e['nome']); L._conta(S, 'ceifadora'); L.golpe(S, a, o, w, livre='a ceifadora', extra=True)      # quem sangra assim já não segura ninguém
        if 'no_dos_dois' in pa and (e.get('est') or {}).get('no') and e['estado'] == 'pe' and (a.get('comb') or {}).get('no') != e['nome'] and (c := vez(S, a, 'no_dos_dois')): c['no'] = e['nome']; L.diz(S, f"    o nó ata a voz de {e['nome']} à de {a['nome']}")
        if 'lanterna_de_caca' in pa and e['estado'] == 'pe' and 'escuro' in S['tempo'] and _presa(S, a, e, w) and (c := vez(S, a, 'lanterna_de_caca')):
            EV.poe(S, e, 'marcado', 3, a['nome']); c.setdefault('presas', []); e['nome'] in c['presas'] or c['presas'].append(e['nome'])
    if a.get('comb') and ferro and a['comb']['k'] == 'sede_antiga' or pa and 'sede_antiga' in pa: _foto(S, a)
    if e.get('comb') and (S.get('gv') or {}).get('crit') and (c := _viva(S, e, 'espelho_fundo')) and c.get('esp'): _estoura_espelho(S, e, c, 'o golpe racha o espelho')
    if not pe or not ferro or not perto or e['estado'] != 'pe' or a['estado'] != 'pe' or a is e:
        return
    pv = min(dano, dano + max(e['pv'], 0))
    if 'ferro_em_brasa' in pe and any(EV._fogo(o) for o in L.inimigos(S, e)):
        ja = (e.get('comb') or {}).get('k') == 'ferro_em_brasa'; c = vez(S, e, 'ferro_em_brasa')
        if c and (ja or c['com']):
            q = pv * c['v']['devolve'] * n_('ferro_em_brasa')['vezes']; L._conta(S, 'comb_ferro_queima')
            if EV.esta(S, a, 'encharcado'): L.diz(S, f"    a água em {a['nome']} apaga o ferro em brasa"); L._conta(S, 'comb_ferro_molhado')
            elif not EV.toca(S, e, a, 'fogo') and a['estado'] == 'pe': L._filete(S, a, max(1, int(q / 2)), 2, 'fogo', soma=True); L.diz(S, f"    {a['nome']} pega fogo na armadura de {e['nome']}"); _U()._fere(S, e, a, pv * c['v']['devolve'] * n_('ferro_em_brasa')['ja'], 'o ferro em brasa', True)
        if c: c['brilha'] = True
    if 'resposta_do_ferro' in pe:
        g = e.get('comb_golpes') or [0, 0]; g = [S['r'], g[1] + 1 if g[0] == S['r'] else 1]; e['comb_golpes'] = g; ja = (e.get('comb') or {}).get('k') == 'resposta_do_ferro'
        if (ja or g[1] >= 2) and (c := vez(S, e, 'resposta_do_ferro')):
            t = _U()._medio(S, e, a) * n_('resposta_do_ferro')['teto']; c['q'] = int(min(t, c.get('q', 0) + pv * c['v']['devolve'] * n_('resposta_do_ferro')['vezes'])); L.diz(S, f"    a arma de {e['nome']} guarda a pancada ({c['q']})")


@G.em('luta.pilha', O)
def _pilha(S, a, e, w):
    """a presa que leva a luz não tem onde esconder o ponto fraco; e a Ceifadora que vem no embalo pesa mais"""
    if (S.get('gv') or {}).get('livre') == 'a ceifadora' and a.get('comb') and _viva(S, a, 'rastro_quente'): return n_('rastro_quente')['mais']
    c = _viva(S, a, 'lanterna_de_caca') if a.get('comb') else None
    return n_('lanterna_de_caca')['mais'] if c and e['nome'] in (c.get('presas') or ()) and EV.esta(S, e, 'marcado') else 0


def _presa(S, a, e, w):
    z = (w.get('efeitos') or {}).get('cacadora') or (_onde(S, a, 'cacadora') or (0, 0, None))[2]
    return bool(z) and z[1] == _L().tipo_alvo(e)


def _prega(S, a, e):
    L = _L(); t = L._chefe(e) or e.get('ocupa', 1) > a.get('ocupa', 1) or L.efeito(S, e, 'firme')
    if t: L.diz(S, f"    {e['nome']} não se deixa pregar"); return
    if EV.poe(S, e, 'preso', 1, a['nome'] + ':ferro'): a['comb']['prega'] = [e['nome'], e['turnos_n'] + 1]; EV.poe(S, a, 'preso', 1, e['nome'] + ':ferro'); L.diz(S, f"    a arma de {a['nome']} entra no chão com {e['nome']} debaixo dela"); _U()._fere(S, a, e, max(1, int(_U()._medio(S, a, e) * n_('bate_estaca')['crava'])), 'a estaca entra')


@G.em('luta.recusa', O)
def _recusa(S, f, ac):
    if S.get('fxv') is None: return None
    if ac[0] == 'levanta' and EV._rx(S, f, 'preso') and any((q := (o.get('comb') or {}).get('prega')) and q[0] == f['nome'] and f['turnos_n'] <= q[1] and o['estado'] == 'pe' for o in _L().inimigos(S, f)): return EV._g(f, f"{f['nome']} está pregado no chão: não levanta sem ajuda de quem esteja ao lado")
    if ac[0] in ('bebe', 'lanca') and _atado(S, f): return EV._g(f, f"o nó que {f['nome']} deu também é dele°") + f": não {'bebe' if ac[0] == 'bebe' else 'lança'} enquanto dura"
    return None


# ---------- O Nó dos Dois ----------
def _atado(S, f):
    """f deu o nó, e ele ainda dura? devolve o atado"""
    c = _viva(S, f, 'no_dos_dois') if f.get('comb') else None
    if not c or not c.get('no'): return None
    e = _L().por_nome(S, c['no']); return e if e and e['estado'] == 'pe' and (e.get('est') or {}).get('no') else None


@G.em('luta.vai_lancar', O)
def _vai_lancar(S, f, k, alvo):
    if S.get('fxv') is None: return None
    if _atado(S, f): return 'quem deu o nó também ficou sem voz'
    d = next((o for o in _L().inimigos(S, f) if o.get('comb') and _atado(S, o) is f), None)
    if d is None: return None
    import tabelas_magia as TM
    if (TM.FEITICOS.get(k) or {}).get('tipo') == 'area' or alvo is d or alvo is None and (TM.FEITICOS.get(k) or {}).get('tipo') in ('campo', 'chuva'): return None
    _L()._conta(S, 'comb_no_puxa'); return 'o nó puxa a palavra'


@G.em('luta.cura', O)
def _cura(g, S, e, de, tipo, k): return 0 if tipo == 'magia' and e.get('comb') and _atado(S, e) else None


# ---------- Espelho Fundo ----------
@G.em('luta.feitico', 70)
def _feitico(dano, S, a, e, k, el):
    if S.get('fxv') is not None and dano > 0 and e.get('comb') and _atado(S, e) is a: _L()._conta(S, 'comb_no_parte'); return int(dano * n_('no_dos_dois')['voz'])      # a voz partida em duas
    if S.get('fxv') is None or dano <= 0 or not e.get('comb_pode') or not isinstance(k, str) or k not in T.FEITICOS: return None
    c = vez(S, e, 'espelho_fundo')
    if not c or c.get('esp'): return None
    q = int(dano * n_('espelho_fundo')['entra']); c['esp'] = [q, S['r'] + 2, a['nome']]; L = _L(); L.diz(S, f"    parte do feitiço entra no escudo de {e['nome']} e fica lá ({q})"); L._conta(S, 'comb_espelho_guarda'); return max(1, int(dano) - q)


def _devolve_espelho(S, f, e): c = f['comb']; q = c.pop('esp'); _L()._conta(S, 'comb_espelho_devolve'); _L().diz(S, f"  {f['nome']} vira o escudo para {e['nome']}"); _U()._fere(S, f, e, max(1, int(q[0] * n_('espelho_fundo')['volta'])), 'o espelho devolve')
def _estoura_espelho(S, f, c, txt): q = c.pop('esp'); a = _L().por_nome(S, q[2]) or f; _L()._conta(S, 'comb_espelho_estoura'); _U()._fere(S, a, f, max(1, int(q[0] / 2)), txt)


def _ordem_espelho(S, f, resto):
    if not f.get('comb') or not (c := _viva(S, f, 'espelho_fundo')) or not c.get('esp'): sys.exit(f"o escudo de {f['nome']} não guarda feitiço nenhum")
    L = _L(); em = resto[3:] if resto.startswith('em ') else resto; ini = L.inimigos(S, f); e = L._quem_e(ini, em) if em else ini[0] if len(ini) == 1 else None
    if e is None: sys.exit('chamar espelho em quem? ' + ', '.join(o['nome'] for o in ini))
    S['ordens'][f['nome']] = dict(acao='var', ac=['comb_espelho', e['nome']], diz=f"chamar espelho em {e['nome']}"); return ''


@G.em('luta.acao', 30)
def _acao(S, f, ac):
    if S.get('fxv') is None: return False
    L = _L()
    if ac[0] == 'rx_soltar':                                 # a corrente que arde pede duas ações
        a = L.por_nome(S, ac[1]); q = (a or {}).get('rx', {}).get('ancorado') if a else None; d = L.por_nome(S, q[1].partition(':')[0]) if q else None
        if d and d.get('comb') and (_viva(S, d, 'laco_de_fogo') or {}).get('preso') == a['nome'] and FX.tem_fogo(S, d): f['var_mais'] = 1; L._conta(S, 'comb_laco_soltar')
        return False
    if ac[0] != 'comb_espelho': return False
    e = L.por_nome(S, ac[1]); c = _viva(S, f, 'espelho_fundo') if f.get('comb') else None
    if e and e['estado'] == 'pe' and c and c.get('esp'): _devolve_espelho(S, f, e)
    else: L.diz(S, f"  o escudo de {f['nome']} já não guarda nada")
    return True


@G.em('luta.decide', O)
def _decide(S, f, pagou):
    c = f.get('comb')
    if not c or c['k'] != 'espelho_fundo' or not c.get('esp') or not _viva(S, f, 'espelho_fundo'): return None
    ini = _L().inimigos(S, f); return ('comb_espelho', min(ini, key=lambda e: (e['pv'] / e['pvmax'], e['nome']))['nome']) if ini else None


# ---------- a queda ----------
@G.em('luta.caiu', O)
def _caiu(S, e):
    if S.get('fxv') is None: return
    L = _L(); a = L.por_nome(S, e.get('agressor') or '')
    if a is None or a['estado'] != 'pe' or a['lado'] == e['lado'] or not a.get('comb_pode'): return
    if 'mao_que_poupa' in a['comb_pode'] and e['estado'] == 'caido' and not e.get('bicho') and vez(S, a, 'mao_que_poupa'): e['morte'] = [3, 0]; e['sangra'] = None; e['filetes'] = []; e['comb_poupado'] = a['nome']; _larga_as_armas(S, a)
    gv = S.get('gv') or {}; w = L.arma_de(S, a)
    if not gv.get('livre'): _rastro(S, a, w)                  # (com outro ao alcance, a Ceifadora do motor bate a seguir; sem isso, ele anda antes, e aí ela o alcança)


def _rastro(S, a, w, menos=None):
    """o Rastro Quente acende: com outro inimigo ao alcance, fica; senão, anda até ele. Devolve quem a Ceifadora alcança agora (menos: quem acabou de levar o golpe), ou None"""
    if 'rastro_quente' not in (a.get('comb_pode') or ()) or w['distancia'] or a['estado'] != 'pe' or S['fim']: return None
    L = _L(); perto = lambda: [x[0] for x in L.alvos(S, a, w, cerco=False) if x[0] is not menos]; al = perto(); c = None if al else _alcanca(S, a, w, menos)
    if not al and c is None or not vez(S, a, 'rastro_quente'): return None
    if not al:
        de = a['x']; a['x'] = c; a['aberto'] = max(a['aberto'], S['r'] + 1); a['reac'] = 0; L._conta(S, 'comb_rastro_anda'); L.diz(S, EV._g(a, f"    o pé de {a['nome']} já está no próximo (casa {c}): ele° sai da linha, aberto")); G.avisa('luta.pisou', S, a, de); al = perto()
    return min(al, key=lambda x: (x['pv'] / x['pvmax'], x['nome'])) if al and a['estado'] == 'pe' else None


def _alcanca(S, a, w, menos=None):
    """a casa, a até 3 daqui, de onde ele alcança outro inimigo; None se não há, ou se o chão, a prisão ou a fila não deixam"""
    L = _L()
    if a['chao'] or L._nao_anda(S, a) or EV.nao_anda(S, a) or any(x in S['tempo'] for x in ('lama', 'água')): return None
    for e in sorted((e for e in L.inimigos(S, a) if e is not menos), key=lambda e: (L.dist(a, e), e['nome'])):
        dx = 1 if e['x'] > a['x'] else -1; x = a['x']
        for _ in range(n_('rastro_quente')['casas']):
            if not L._livre(S, a, x + dx, True) in ('sim', 'contorna'): break
            x += dx
            if abs(e['x'] - x) <= max(1, w['alcance']): return x
    return None


def _larga_as_armas(S, a):
    L = _L(); ini = L.inimigos(S, a)
    if any(o.get('lider') for o in ini): L.diz(S, '    o que os comanda está de pé: ninguém larga a arma'); L._conta(S, 'comb_poupa_lider'); return
    for o in list(ini):
        if o['estado'] != 'pe' or o.get('bicho') or _M().sem_vida(o) or o.get('moral') in ('nunca', 'não testa'): continue
        if o.get('acuado') and G.primeiro('luta.quebra', S, o, True) == 'fica': continue      # sem voz: abre as mãos, e espera
        if o.get('acuado'): L._conta(S, 'comb_poupa_rende'); o['estado'] = 'rendido'; L.diz(S, f"    {o['nome']} larga a arma e se rende"); L._para(S, o, f"{o['nome']} se rendeu")
        elif o['abalado']: o['acuado'] = True; o['susto_r'] = S['r']; L.diz(S, EV._g(o, f"    {o['nome']} olha para {a['nome']} e não avança: acuado"))
        else: L._moral(S, o, 'vê que quem cai vive', cd=n_('mao_que_poupa')['cd'])
    L._fim(S)


def vive(S, e):
    """quem cai pela mão de quem tem A Mão que Poupa acesa cai vivo"""
    a = _L().por_nome(S, e.get('agressor') or '') if S.get('fxv') is not None else None
    return bool(a and a.get('comb') and not e.get('bicho') and _viva(S, a, 'mao_que_poupa'))


# ---------- o turno e o fim da rodada ----------
@G.em('luta.turno', O)
def _turno(S, f):
    if S.get('fxv') is None: return
    _confere(S); c = f.get('comb')
    if c and c['k'] == 'ferro_em_brasa' and c.get('brilha') and any(EV._fogo(o) for o in _L().inimigos(S, f)):
        EV.poe(S, f, 'marcado', 1, f['nome'])
        if c.get('com') and (o := _L().por_nome(S, c['com'])) and o['estado'] == 'pe': EV.poe(S, o, 'marcado', 1, o['nome'])
    for o in S['L']:
        if 'sede_antiga' in (o.get('comb_pode') or ()): _foto(S, o)
    x = f.get('fxv') or {}
    if x.get('aceso') and x.get('arpeu') and 'laco_de_fogo' in (f.get('comb_pode') or ()):
        e = _L().por_nome(S, x['arpeu'][0])
        if e and e['estado'] == 'pe' and EV.esta(S, e, 'ancorado') and (c := vez(S, f, 'laco_de_fogo')): c['preso'] = e['nome']; x['laco'] = True; x['dono_vezes'] = n_('laco_de_fogo')['dono']


def _foto(S, a):
    """quanto os filetes de sangue de a vão tirar nesta rodada (o fim da rodada gasta os que vencem antes de este módulo falar)"""
    fo = f"sangria:{a['nome']}"; a['comb_foto'] = {e['nome']: [sum(x[0] for x in e['filetes'] if x[2] == fo), sum(1 for x in e['filetes'] if x[2] == fo) + (1 if e.get('sangra') and e.get('agressor') == a['nome'] and not e.get('queimando') else 0), e['sangra'][0] if e.get('sangra') and not e.get('queimando') else 0] for e in _L().inimigos(S, a)}


@G.em('luta.fecha_rodada', 49)
def _fecha(S):
    if S.get('fxv') is None: return
    L = _L(); _confere(S)
    for f in list(L.de_pe(S)):
        p = f.get('comb_pode')
        if not p or f['estado'] != 'pe': continue
        if 'sede_antiga' in p: _sede(S, f)
        if 'carne_de_bigorna' in p: _carne(S, f)
        if 'nome_que_corre' in p: _corre_o_nome(S, f)
        c = f.get('comb')
        if not c: continue
        x = f.get('fxv') or {}
        if c['k'] == 'laco_de_fogo' and x.get('laco'):
            e = L.por_nome(S, c.get('preso') or '')
            if not x.get('aceso') or not e or e['estado'] != 'pe' or not EV.esta(S, e, 'ancorado'): x.pop('laco'); x.pop('dono_vezes', None); c.pop('preso', None)
            else: L._conta(S, 'comb_laco_queima'); FX._queima(S, f, e, 'pela corrente'); e['estado'] == 'pe' and not FX._agua(S, e) and L._filete(S, e, FX.fogo_de(S, f, e, n_('laco_de_fogo')['mais']), 2, f"corrente:{f['nome']}", soma=False)      # a corrente arde por si
        if c['k'] == 'espelho_fundo' and c.get('esp') and S['r'] >= c['esp'][1]: _estoura_espelho(S, f, c, 'o prazo do espelho acaba')


def _sede(S, f):
    L = _L(); ft = f.pop('comb_foto', None) or {}; dois = any(q[1] >= 2 for q in ft.values()); c = _viva(S, f, 'sede_antiga') if f.get('comb') else None
    if not c:
        if not dois or not (c := vez(S, f, 'sede_antiga')): return
    q = sum(x[0] + x[2] for x in ft.values())
    if q <= 0: f['fol'] -= 1; L.diz(S, f"  a arma de {f['nome']} tem sede, e ninguém sangra: 1 de fôlego"); L._conta(S, 'comb_sede_seca'); return
    teto = max(0, int(f['pvmax'] * T.CURA_TETO) - f.get('curado', 0)); g = min(f['pvmax'] - f['pv'], teto, int(q * c['v']['vampira'] * n_('sede_antiga')['vezes'])); g = L._cura(S, f, g, f, 'peça', 'vampira', teto)
    if g > 0: f['pv'] += g; f['curado'] = f.get('curado', 0) + g; S['dano_r'] -= g / f['pvmax']; L.diz(S, f"  o sangue dos outros corre para {f['nome']} (+{g}: {f['pv']}/{f['pvmax']})"); L._conta(S, 'comb_sede_cura', g)


def _carne(S, f):
    L = _L(); q = (1 if f.get('veneno') or f.get('doses_var') else 0) + len(f.get('filetes') or ()) + (1 if f.get('sangra') else 0); ruins = [k for k in ('gelado', 'lento', 'pesado', 'encharcado') if EV._rx(S, f, k)]
    c = _viva(S, f, 'carne_de_bigorna') if f.get('comb') else None
    if not c and (q + len(ruins) < 2 or not (c := vez(S, f, 'carne_de_bigorna'))): return
    if q + len(ruins) < 1: return
    L._conta(S, 'comb_carne_fecha')
    for _ in range(n_('carne_de_bigorna')['males']):
        if f.get('veneno') or f.get('doses_var'): EV.tira(S, f, 'veneno')
        elif f.get('filetes') or f.get('sangra'):
            x = max(f['filetes'], key=lambda x: (x[0] * x[1], x[2]), default=None)
            if x is None or f.get('sangra') and f['sangra'][0] * f['sangra'][1] > x[0] * x[1]: f['sangra'] = None; f.pop('queimando', None)
            else: f['filetes'].remove(x)
        elif ruins: EV.tira(S, f, ruins.pop(0))
        else: break
    L.diz(S, f"  a carne de {f['nome']} fecha com casca escura")
    teto = max(0, int(f['pvmax'] * T.CURA_TETO) - f.get('curado', 0)); g = min(f['pvmax'] - f['pv'], teto, int(f['pvmax'] * (c['v'].get('regenera') or 0) * n_('carne_de_bigorna')['meia'])); g = L._cura(S, f, g, f, 'peça', 'regenera', teto) if g > 0 else 0
    if g > 0: f['pv'] += g; f['curado'] = f.get('curado', 0) + g; S['dano_r'] -= g / f['pvmax']


def _corre_o_nome(S, f):
    L = _L(); fug = f.setdefault('comb_fugas', []); novos = [e for e in S['L'] if e['lado'] != f['lado'] and e['estado'] == 'fugiu' and e['nome'] not in fug]
    if not novos: return
    fug += [e['nome'] for e in novos]; novos = [e for e in novos if e['nome'] in (f.get('comb_feriu') or ()) or (f.get('comb') or {}).get('k') == 'nome_que_corre' or e.get('agressor') == f['nome']]
    if not novos or not (c := vez(S, f, 'nome_que_corre')): return
    cd = c['v']['medo'] or 0
    if cd: c['contou'] = c.get('contou', 0) + len(novos)
    for e in novos:
        for o in L.de_pe(S, e['lado']):
            if abs(o['x'] - e['x']) <= n_('nome_que_corre')['casas'] and not EV.esta(S, o, 'calado') and not EV.esta(S, o, 'cego') and cd: o['medo_fontes'][f"nome:{f['nome']}"] = cd + n_('nome_que_corre')['cd']; L._conta(S, 'comb_nome_medo')
    for o in L.de_pe(S, f['lado']):
        if o is not f and L.dist(o, f) <= 1 and cd > 4: o['medo_fontes'][f"nome:{f['nome']}"] = max(o['medo_fontes'].get(f"nome:{f['nome']}", 0), cd - 4)
    L.diz(S, EV._g(novos[0], f"  {novos[0]['nome']} corre, e o nome de {f['nome']} corre com ele°"))


# ---------- a tela ----------
@G.em('luta.linha', O)
def _linha(S, f):
    c = f.get('comb')
    if not c or c.get('fim'): return [f"vai juntar: {COMB[f['comb_quer']]['nome']}"] if f.get('comb_quer') and not c else []
    s = COMB[c['k']]['nome'] if c['k'] in _sabe_mesa(S) else 'as peças se falam: ?'; q = c.get('esp')
    return [s + (f" (um feitiço no escudo: {q[0]}, até a rodada {q[1]})" if q else f" (a arma guarda {c['q']})" if c.get('q') else '')]


@G.em('luta.opcoes', O)
def _opcoes(S, f):
    c = f.get('comb')
    if c and c.get('esp') and _viva(S, f, 'espelho_fundo'): e = next(iter(_L().inimigos(S, f)), None); return [dict(k='comb_espelho', nome='O espelho', ordem=f"chamar espelho em {e['nome']}", faz=f"devolve {int(c['esp'][0] * n_('espelho_fundo')['volta'])}", preco='1 ação', pode=True, porque='')] if e else []
    if c or f.get('comb_quer'): return []
    return [dict(k='comb_juntar', nome=COMB[k]['nome'], ordem=f"juntar {COMB[k]['nome']}", faz=f"quando {COMB[k]['quando']}: {COMB[k]['faz']}", preco=COMB[k]['troco'], pode=True, porque='') for k in f.get('comb_pode') or () if _sabe(f, k)]      # (todas as que ele conhece: escolher é dele, e é uma por luta)


def fim(S):
    """a luta acabou com a arma ainda carregada: ela perde 3 de durabilidade"""
    if S.get('fxv') is None: return
    for f in S['L']:
        c = f.get('comb')
        if c and c['k'] == 'resposta_do_ferro' and c.get('q'):
            it = S['itens'].get(f['arma'].get('item'))
            if it: it['dur'][0] = max(0, it['dur'][0] - 3); _L().diz(S, f"  a arma de {f['nome']} fica com a pancada guardada: perde 3 de durabilidade")
