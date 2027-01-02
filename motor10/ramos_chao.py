#!/usr/bin/env python3
"""ramos_chao.py — (variedade, área 10, 2ª leva) os lados dos pares prova (Própria Pele, Pele Alheia), chao (Estaca, Raiz) e leito (de Todo Leito, Leito Contado).
Importado no fim de ramos.py: pendura os próprios pontos e traz COMANDOS (prova, estaca, raiz, leito). As listas: tabelas_ramos_chao.py."""
import sys, copy

import estado
import ganchos as G
import tabelas_ramos as TR
import tabelas_ramos_chao as TC


def _R():
    import ramos; return ramos


def _RM():
    import ramos_mundo; return ramos_mundo


# ---------- o que a parte 2 precisa saber destes lados ----------
def _liga():
    """põe nas tabelas o que mudou de jeito nestes lados, e se mete em duas funções: a conta do que já foi feito (ramos_mundo) e a virada (ramos)"""
    RM, R = _RM(), _R(); T = RM.T
    T.RESPOSTA.update(TC.RESPOSTA)
    T.CUMPRE_COM.update(estaca='ramos.py estaca ronda', raiz='ramos.py raiz guarda')      # com a ida do povoado vizinho: o `cumpre` só serve a quem já está no ermo
    if 'propria_pele' not in T.COM_MOTIVO: T.COM_MOTIVO = tuple(T.COM_MOTIVO) + ('propria_pele',)      # sem matéria com "?", o dever pula
    for k, v in TC.AJUSTE.items(): TR.LADOS[k].update(v)
    if getattr(RM, '_chao', False): return
    RM._chao = True
    conta0, virada0 = RM.conta, R.virada

    def conta(E, pid, c): return c in ('pagina_corpo', 'outro_provou') and conta_estado(E, pid, c) or conta0(E, pid, c)      # o que se lê do mundo, ou o que a lição contou

    def virada(E):
        L = virada0(E)
        return L + (_vira(E) or []) if G.vale(E) else L

    RM.conta, R.virada = conta, virada


def conta_estado(E, pid, c):
    p = E['gente'].get(pid) or {}
    if c == 'pagina_corpo': return sum(1 for k, v in (((p.get('marca') or {}).get('caderno')) or {}).items() if v and k.startswith('mat/') and k.endswith('@defeito'))
    return sum(1 for it in E['itens']['itens'].values() if it.get('feito_por') == pid and it.get('dono') not in (pid, None) and (E['gente'].get(it.get('dono')) or {}).get('estado') == 'vivo')


# ---------- o miúdo ----------
def hoje(E): return E['relogio']['dia']
def _g(E, k): return E['gente'].get(k) or {}
def _nm(E, k): return _g(E, k).get('nome') or k
def _vivo(E, k): return _g(E, k).get('estado') == 'vivo'
def _marca(E, k): return _g(E, k).get('marca') or {}
def _le(E, k, d=None): return copy.deepcopy(_R().le(E, k, d))
def _poe(k, v): return _R().poe(k, v)
def _anos(p): return p.get('idade') if isinstance(p.get('idade'), int) else 25
def _grave(E, q): return any(f.get('grave') for f in _g(E, q).get('feridas') or [])
def _nada(t): sys.exit(t.rstrip('.') + '. Nada mudou.')


def _opiniao(E, q, sobre):
    import gente
    o = gente.opiniao(E, q, sobre); return (o[0] if isinstance(o, tuple) else o) or 0


def _lembra(E, q, de, que, peso, ajudou=False):
    import gente
    return gente.lembra(E, q, de, que, peso, ajudou=ajudou)


def _com_ele(E, q):
    import gente
    eu = estado.eu(E); return bool(eu) and (q == eu or q in gente.companheiros(E, eu))


def _livre(E, eu):
    m = _marca(E, eu); s = m.get('caca')
    if estado.luta_aberta(E): _nada('há uma luta aberta')
    if m.get('viagem') or m.get('masmorra'): _nada('na estrada ou lá embaixo não dá')
    if isinstance(s, dict) and s.get('encontro'): _nada('há bicho na sua frente: resolva antes')


def _pode(E, eu, *ks, dormindo=False):
    """tem um desses lados e ele age; devolve qual"""
    R = _R(); tem = [k for k in ks if k in R._lados(E['gente'][eu])]
    if not tem: _nada('isso é de quem é ' + ' ou '.join(TR.LADOS[k]['nome'] for k in ks))
    d = R.dorme_por(E, eu, tem[0])
    if d and not (dormindo and (_marca(E, eu).get('ramo') or {}).get('dorme') == 'falta'): _nada(f'o ato dorme: {d}')      # a ronda é o próprio dever: corre-se mesmo com faltas
    _livre(E, eu)
    return tem[0]


def _pessoa_aqui(E, eu, t):
    R = _R(); q = R._pessoa(E, eu, t)
    if q == eu or estado.onde(E, q) != estado.onde(E, eu): _nada(f'{_nm(E, q)} não está aqui')
    return q


def _alvo_ef(E, eu, lid):
    """o ermo do lado: é nele que o `ramos.py cumpre` se faz"""
    R = _R(); return [R.poe_ramo(eu, dict(R.atual(E, eu), alvo=lid))]


def _ermo_livre(E, eu):
    lid = _ermo_meu(E, eu)
    return lid if lid and E['lugares'][lid].get('tipo') == 'ermo' else None


def _qual_ermo(E, eu, pos):
    """o ermo sem povoado pedido em `pos` (id ou nome: vizinho, ou aquele onde está); sem `pos`, o de onde está"""
    import caca
    if not pos: return _ermo_livre(E, eu)
    aqui = estado.onde(E, eu); s = _R()._sem(' '.join(pos))
    cand = [v for v in [aqui] + caca.ermos(E, aqui) if E['lugares'][v].get('tipo') == 'ermo']
    L = [v for v in cand if s == v or s in _R()._sem(E['lugares'][v]['nome'])]
    return L[0] if len(L) == 1 else None


def _noite_ef(E, eu, lid, ja=()):
    """um dia de coleta ou de caça neste ermo: conta uma vez por dia"""
    if (E['lugares'].get(lid) or {}).get('tipo') != 'ermo' or _R().le(E, f'ramos/dia_ermo/{eu}') == [lid, hoje(E)]: return []
    return _RM().soma_ef(E, eu, {'noite_ali': (lid, 1)}, ja) + [_poe(f'ramos/dia_ermo/{eu}', [lid, hoje(E)])]


def _cumpre(E, eu, k, ef):
    """fecha o dever aberto de k junto com o ato; devolve as linhas"""
    e2, L = _RM().cumpre(E, eu, k, ef); ef += e2; return L


# =====================================================================================================
# A PROVA (Própria Pele, Pele Alheia)
# =====================================================================================================
def _duvida(E, p, n):
    """falta alguma coisa na página desta matéria?"""
    import materiais as M
    return not M.conhece(p, n) or not M.pagina(p, f'mat/{n}@defeito') or bool(M.MAT[n]['trato']) and M.lados(p, n) != 'ab'


def _tem_duvida(E, pid):
    import materiais as M
    p = _g(E, pid)
    na = [str(b).partition(':')[0] for b, q in (p.get('carga') or {}).items() if q >= 1] + [it.get('materia_de') for it in E['itens']['itens'].values() if it.get('dono') == pid]
    return any(n in M.MAT and _duvida(E, p, n) for n in na)


def _sabem(E, eu): return _le(E, f'ramos/sabem/{eu}') or []


def _pagina_ef(E, eu, n):
    import materiais as M
    return M.ensina_ef(E, eu, n, trato=True)


def _bem_mat(E, eu, texto):
    """(NOME da matéria, None) na carga, ou (NOME, iid) de uma peça dele"""
    import materiais as M
    it = E['itens']['itens'].get(texto)
    if it and it.get('dono') == eu:
        if it.get('materia_de') not in M.MAT: _nada(f"{it['nome']} é de matéria sem nome: não há o que provar")
        return it['materia_de'], texto
    return M._bem(E, eu, texto), None


def c_prova(E, eu, pos, op):
    import materiais as M, ato
    R = _R(); p = E['gente'][eu]
    k = _pode(E, eu, 'propria_pele', dormindo=True) if 'propria_pele' in R._lados(p) else _pode(E, eu, 'propria_pele', 'pele_alheia')      # provar é o próprio dever da Própria Pele
    if not pos: _nada('uso: ramos.py prova MATÉRIA (ou IID) | prova MATÉRIA em PESSOA | prova MATÉRIA casa')
    casa = len(pos) > 1 and pos[-1] == 'casa'
    em = pos[pos.index('em') + 1] if 'em' in pos[:-1] else None
    texto = ' '.join(pos[:pos.index('em')] if em else pos[:-1] if casa else pos)
    if k == 'propria_pele' and (em or casa): _nada('quem é da Própria Pele prova em si')
    if k == 'pele_alheia' and not (em or casa): _nada('quem é da Pele Alheia prova em outro: ramos.py prova MATÉRIA em PESSOA')
    if casa and not R.remate(E, eu, 'pele_alheia'): _nada('a casa de prova é do remate (`ramos.py plena remate`)')
    n, iid = _bem_mat(E, eu, texto)
    if iid and k != 'propria_pele': _nada('peça pronta só quem prova na própria pele lê: leve a matéria')
    if not _duvida(E, p, n): _nada(f'{M.nome_na_tela(n, p)}: não há mais "?" nesta matéria')
    gasta = [] if iid else [M._gasta(n, 1, eu)]
    fundo = R.remate(E, eu, k); r = estado.sorte(E, f'ramos|prova|{eu}|{n}')
    if k == 'propria_pele':
        if ato.passa(E, eu, 1, 'forjar', texto=f"{p['nome']} prova uma matéria na própria pele")[0] < 1: return 'Parou antes: nada provado.'
        p = E['gente'][eu]
        ef = gasta + _pagina_ef(E, eu, n) + [['pessoa', eu, 'cansaco', 'soma', TC.CANSA[fundo]]]
        diz = f' +{TC.CANSA[fundo]} de cansaço.'
        if r.randrange(TC.RISCO[fundo]) == 0:
            rem = (p.get('carga') or {}).get('remédio', 0) >= 1
            ef.append(['ferida', eu, 'abre', 'braços', not rem]); ef += [['pessoa', eu, 'carga.remédio', 'soma', -1]] if rem else []
            diz += ' A pele abre: ferida leve (o remédio segurou o pior).' if rem else ' A pele abre: ferida grave no braço.'
        L = _cumpre(E, eu, k, ef)
        R.ap(E, 'forjar', ef, f"{p['nome']} prova na própria pele", (eu,))
        return '\n'.join([f'Provado.{diz} A página abre inteira:'] + _diz_pagina(E, eu, n) + L)
    # a Pele Alheia
    if casa:
        u = _le(E, f'ramos/casa_prova/{eu}', -99)
        if hoje(E) - u < 14: _nada(f'a casa de prova dá uma página a cada 14 dias: a próxima no Dia {u + 14}')
        lid = p['marca'].get('oficina_propria') or p['lugar']
        cand = sorted(q for q, x in E['gente'].items() if q != eu and x.get('estado') == 'vivo' and x.get('lugar') == lid and _anos(x) >= 20 and not _grave(E, q) and _opiniao(E, q, eu) >= 0)
        if not cand: _nada(f"não há em {E['lugares'][lid]['nome']} quem aceite")
        q = r.choice(cand); paga = TC.PAGA_CASA
    else:
        q = _pessoa_aqui(E, eu, em); x = E['gente'][q]
        if _anos(x) < 20 or x.get('papel') == 'criança': _nada('criança não prova')
        if _grave(E, q): _nada(f'{x["nome"]} já está ferido de verdade')
        o = _opiniao(E, q, eu)
        solto = (_RM().do_mundo(E, x) or {}).get('lado') == 'propria_pele'
        if o < 0 and not solto: _nada(f'{x["nome"]} não quer nada seu')
        paga = 0 if solto or o >= 3 else TC.PAGA_PROVA
    if p['moedas'] < paga: _nada(f'faltam {paga} de prata para pagar quem prova')
    if not casa and ato.passa(E, eu, 1, 'servico', texto=f"{p['nome']} vê outro provar")[0] < 1: return 'Parou antes: nada provado.'
    p = E['gente'][eu]
    ef = gasta + _pagina_ef(E, eu, n) + ([['pessoa', eu, 'moedas', 'soma', -paga], ['pessoa', q, 'moedas', 'soma', paga]] if paga else [])
    L = [f"{_nm(E, q)} prova" + (f' (recebe {paga} de prata)' if paga else '') + '. A página abre inteira:']
    sabem = _sabem(E, eu)
    vistos = [q] + ([] if casa else sorted(w for w, x in E['gente'].items() if w not in (eu, q) and x.get('estado') == 'vivo' and estado.onde(E, w) == estado.onde(E, eu) and _anos(x) >= 20)[:1])
    ef.append(_poe(f'ramos/sabem/{eu}', (sabem + [w for w in vistos if w not in sabem])[-30:]))
    if r.randrange(TC.RISCO_OUTRO) == 0:
        ef.append(['ferida', q, 'abre', 'braços', True]); ef += _lembra(E, q, eu, 'me fez provar, e a carne abriu', -3)
        ef.append(_poe(f'ramos/motivo/{eu}/pele_alheia', [hoje(E), q, f'{_nm(E, q)} se feriu provando por você']))
        L.append(f'{_nm(E, q)} fica com ferida grave.')
    if casa: ef.append(_poe(f'ramos/casa_prova/{eu}', hoje(E)))
    R.ap(E, 'servico', ef, f"{p['nome']} aprende pela pele de {_nm(E, q)}", (eu, q))
    return '\n'.join(L + _diz_pagina(E, eu, n) + [('Quem provou não aceita mais nada da sua mão.' if len(vistos) == 1 else f'{_nm(E, vistos[1])} viu. Nenhum dos dois aceita mais nada da sua mão.')])


def _diz_pagina(E, eu, n):
    import materiais as M
    p = E['gente'][eu]
    return [f'  {v.get("t")}' for k in (f'mat/{n}', f'mat/{n}@trato', f'mat/{n}@defeito') for v in [M.pagina(p, k)] if v]


@G.em('venda.recusa', 56)
def _venda(E, pid, iid, a_quem):
    if not G.vale(E) or pid not in E['gente']: return None
    R = _R(); p = E['gente'][pid]; it = E['itens']['itens'].get(iid) or {}
    if R.fecha(E, p, 'propria_pele'):
        import materiais as M
        n = it.get('materia_de')
        if n in M.MAT and _duvida(E, p, n): return 'o seu lado não passa adiante o que você ainda não provou'
    if R.fecha(E, p, 'pele_alheia') and a_quem in (R.le(E, f'ramos/sabem/{pid}') or []): return f'{_nm(E, a_quem)} sabe como você aprende: não aceita nada da sua mão'
    return None


# =====================================================================================================
# O CHÃO (Estaca, Raiz)
# =====================================================================================================
def _ermo_meu(E, eu):
    """o ermo onde ele está, ou None"""
    import caca
    lid = estado.onde(E, eu); return lid if lid in E['lugares'] and caca.e_ermo(E, lid) else None


def _vai_ao(E, eu, lid, n, texto):
    """n blocos no ermo: de lá mesmo, ou do povoado vizinho (com a ida e a volta)"""
    import caca
    aqui = estado.onde(E, eu)
    if aqui != lid:
        if lid not in caca.ermos(E, aqui): _nada(f"vá até {E['lugares'][lid]['nome']}, ou ao povoado vizinho")
        n += 2 * caca.longe(E, lid)
    import ato
    feitos, pq = ato.passa(E, eu, n, 'servico', texto=f"{E['gente'][eu]['nome']} {texto}")
    if feitos < n: _nada(f"são {n} blocos seguidos, e o corpo não chega ao fim ({pq or 'parou no meio'}): coma e durma antes de sair")


def _monte(c): return ', '.join(f'{q} de {estado.nome_bem(b)}' for b, q in (c or {}).items() if q) or 'nada'


def c_estaca(E, eu, pos, op):
    sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']; cmd = pos[0] if pos else 'ver'; R = _R(); p = E['gente'][eu]
    if cmd == 'arranca': return _arranca(E, eu, pos[1:])
    _pode(E, eu, 'estaca', dormindo=cmd in ('ronda', 'ver', 'finca')); k = f'ramos/estaca/{eu}'; s = _le(E, k) or {}
    if cmd == 'ver':
        if not s.get('lid'): return 'Você não tem estaca fincada: ramos.py estaca finca ERMO.'
        return f"A sua estaca: {E['lugares'][s['lid']]['nome']}. Última ronda no Dia {s['ronda']} (arrancada se passarem {TC.ESTACA_ARRANCA} dias). No monte: {_monte(s.get('pilha'))}."
    if cmd == 'finca':
        lid = _qual_ermo(E, eu, pos[1:])
        if not lid: _nada('a estaca se finca num ermo sem povoado, vizinho: ramos.py estaca finca ERMO')
        if s.get('lid') == lid: _nada('a sua estaca já está aqui')
        if s.get('lid') and not sim: _nada(f"a estaca de {E['lugares'][s['lid']]['nome']} sai, e o monte de lá ({_monte(s.get('pilha'))}) fica para trás: confirme com ramos.py estaca finca sim")
        _vai_ao(E, eu, lid, 1, 'finca a estaca')
        ef = [_poe(k, dict(lid=lid, desde=hoje(E), ronda=hoje(E), semana=hoje(E), pilha={}))] + _alvo_ef(E, eu, lid); L = [] if s.get('lid') else _cumpre(E, eu, 'estaca', ef)      # quem nunca fincou cumpre fincando
        R.ap(E, 'coletar', ef, f"{p['nome']} finca estaca", (eu,))
        return '\n'.join([f"Estaca fincada {estado.em(E, lid)}. Corra a divisa a cada 28 dias (ramos.py estaca ronda)."] + L)
    if not s.get('lid'): _nada('você não tem estaca fincada')
    if cmd == 'ronda':
        _vai_ao(E, eu, s['lid'], 2, 'corre a divisa')
        s = _le(E, k) or {}
        if not s.get('lid'): return 'A estaca já não estava lá.'
        pilha = {b: q for b, q in (s.get('pilha') or {}).items() if q > 0}      # a ronda já traz o monte
        ef = [_poe(k, dict(s, ronda=hoje(E), pilha={}))] + [['pessoa', eu, 'carga.' + b, 'soma', q] for b, q in pilha.items()]
        L = _cumpre(E, eu, 'estaca', ef)
        R.ap(E, 'coletar', ef, f"{p['nome']} corre a divisa", (eu,))
        return '\n'.join(['Divisa corrida: a estaca está de pé.' + (f' O monte veio com você: {_monte(pilha)}.' if pilha else '')] + L)
    if cmd == 'recolhe':
        pilha = {b: q for b, q in (s.get('pilha') or {}).items() if q > 0}
        if not pilha: _nada('o monte está vazio')
        _vai_ao(E, eu, s['lid'], 1, 'recolhe o monte da estaca')
        s = _le(E, k) or {}; pilha = {b: q for b, q in (s.get('pilha') or {}).items() if q > 0}
        if not pilha: return 'O monte já não estava lá.'
        R.ap(E, 'coletar', [['pessoa', eu, 'carga.' + b, 'soma', q] for b, q in pilha.items()] + [_poe(k, dict(s, pilha={}))], f"{p['nome']} recolhe o monte", (eu,))
        return f'Recolhido: {_monte(pilha)}.'
    _nada('uso: ramos.py estaca [finca ERMO|ronda|recolhe|arranca ERMO]')


def _dono_npc(E, ermo, lado):
    """quem do mundo tem o lado `lado` e é de um povoado vizinho deste ermo (o menor id); None se ninguém"""
    viz = [v for v in (E['lugares'].get(ermo) or {}).get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')]
    for q in sorted(k for k, x in E['gente'].items() if x.get('lugar') in viz and x.get('estado') == 'vivo' and not x.get('jogador') and (x.get('nivel') or 1) >= 20):
        if (_RM().do_mundo(E, E['gente'][q]) or {}).get('lado') == lado: return q
    return None


def _arranca(E, eu, pos):
    _livre(E, eu); lid = _qual_ermo(E, eu, pos)
    if not lid: _nada('qual ermo? ramos.py estaca arranca ERMO')
    q = _dono_npc(E, lid, 'estaca')
    if not q or _R().le(E, f'ramos/arrancada/{lid}', 0) >= hoje(E): _nada('não há estaca alheia de pé aqui')
    _vai_ao(E, eu, lid, 1, 'arranca uma estaca')
    _R().ap(E, 'coletar', [_poe(f'ramos/arrancada/{lid}', hoje(E) + 28)] + _lembra(E, q, eu, 'arrancou a minha estaca', -3), f"{_nm(E, eu)} arranca uma estaca", (eu,))
    return f'A estaca de {_nm(E, q)} está no chão por 28 dias. Quem a fincou conhece a sua pegada.'


def _paz(E, eu, lid):
    """o ermo `lid` está em paz para este personagem (a Raiz)?"""
    R = _R()
    if not eu or not R.ativo(E, eu, 'raiz'): return False
    s = R.le(E, f'ramos/raiz/{eu}') or {}
    if not s.get('lid') or lid not in E['lugares']: return False
    if lid != s['lid']:
        if not R.remate(E, eu, 'raiz'): return False
        import regiao
        if regiao.saltos(E, s['lid'], False).get(lid, 99) > TC.RAIZ_LONGE: return False
    return not (s.get('dia') == hoje(E) and s.get('tirou', 0) > 1)


def c_raiz(E, eu, pos, op):
    sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']; cmd = pos[0] if pos else 'ver'; R = _R(); p = E['gente'][eu]
    _pode(E, eu, 'raiz', dormindo=cmd in ('guarda', 'ver')); k = f'ramos/raiz/{eu}'; s = _le(E, k) or {}
    if cmd == 'ver':
        if not s.get('lid'): return 'Você não tem raiz em ermo nenhum: ramos.py raiz finca ERMO.'
        return f"A sua raiz: {E['lugares'][s['lid']]['nome']}. " + ('Em paz hoje.' if _paz(E, eu, s['lid']) else 'Hoje se tirou demais: a paz volta amanhã.')
    if cmd == 'finca':
        lid = _qual_ermo(E, eu, pos[1:])
        if not lid: _nada('a raiz é num ermo sem povoado, vizinho: ramos.py raiz finca ERMO')
        if s.get('lid') == lid: _nada('a sua raiz já é aqui')
        if s.get('lid') and hoje(E) - s.get('desde', 0) < 91: _nada(f"a raiz não muda antes de 91 dias (Dia {s['desde'] + 91})")
        _vai_ao(E, eu, lid, 1, 'se deixa ficar no ermo')
        R.ap(E, 'coletar', [_poe(k, dict(lid=lid, desde=hoje(E), perguntou=-99, dia=0, tirou=0))] + _alvo_ef(E, eu, lid), f"{p['nome']} cria raiz", (eu,))
        return f"Agora {E['lugares'][lid]['nome']} é o seu ermo."
    if not s.get('lid'): _nada('você não tem raiz: ramos.py raiz finca ERMO')
    if cmd == 'guarda':
        d = _RM()._atual(E, eu).get('dev') or {}
        if d.get('lado') != 'raiz': _nada('o ermo não está pedindo nada agora')
        _vai_ao(E, eu, s['lid'], 2, 'guarda o ermo')
        ef = []; L = _cumpre(E, eu, 'raiz', ef)
        R.ap(E, 'coletar', ef, f"{p['nome']} guarda o ermo", (eu,))
        return '\n'.join(['Você esteve lá.'] + L)
    if cmd == 'pergunta':
        if len(pos) < 2: _nada('uso: ramos.py raiz pergunta PESSOA')
        if hoje(E) - s.get('perguntou', -99) < TC.RAIZ_PERGUNTA: _nada(f"o ermo responde de novo no Dia {s['perguntou'] + TC.RAIZ_PERGUNTA}")
        q = R._pessoa(E, eu, pos[1])
        _vai_ao(E, eu, s['lid'], 1, 'escuta o ermo')
        import regiao
        lid = estado.onde(E, q); longe = regiao.saltos(E, s['lid'], False).get(lid, 99) > 3
        R.ap(E, 'coletar', [_poe(k, dict(s, perguntou=hoje(E)))], f"{p['nome']} pergunta ao ermo", (eu,))
        return f'O ermo não sabe de {_nm(E, q)}: está longe demais.' if longe else f"{_nm(E, q)} está {estado.em(E, lid)}."
    _nada('uso: ramos.py raiz [finca ERMO|guarda|pergunta PESSOA]')


@G.em('coleta.recusa', 55)
def _recusa_coleta(E, pid, lid, bem):
    if not G.vale(E) or pid not in E['gente']: return None
    import materiais_mundo, mercado
    R = _R(); p = E['gente'][pid]; nome, _, cat = str(bem).partition(':'); cat = int(cat) if cat.isdigit() else 0
    if R.fecha(E, p, 'estaca') and cat >= 2 and lid != (R.le(E, f'ramos/estaca/{pid}') or {}).get('lid'):
        return 'o seu lado não tira com a própria mão o que é Raro no chão alheio'
    if R.fecha(E, p, 'raiz') and lid == (R.le(E, f'ramos/raiz/{pid}') or {}).get('lid') and nome in TC.VIVO_NO_ERMO:
        return 'no seu ermo você não tira o que vive'
    return None


def _tirou_ef(E, eu, lid, n):
    """a conta do dia no ermo da Raiz; e a queixa de quem tem raiz ali"""
    R = _R(); s = _le(E, f'ramos/raiz/{eu}') or {}; ef = []
    if s.get('lid') == lid and n > 0:
        ef.append(_poe(f'ramos/raiz/{eu}', dict(s, dia=hoje(E), tirou=(s.get('tirou', 0) if s.get('dia') == hoje(E) else 0) + n)))
    if n > 1 and s.get('lid') != lid and R.le(E, f'ramos/queixa/{lid}') != hoje(E) and (q := _dono_npc(E, lid, 'raiz')):
        ef += [_poe(f'ramos/queixa/{lid}', hoje(E))] + _lembra(E, q, eu, 'gastou o meu ermo', -1)
    return ef


@G.em('coleta.rendeu', 60)
def _rendeu(E, p, lid, bem, n, para):
    R = _R(); eu = estado.eu(E)
    if not G.vale(E) or not eu or para != eu or n < 1: return []
    pid = R.pid_de(E, p); ef = []
    if pid == eu:
        ef += _RM().soma_ef(E, eu, {'colheu_ali': (lid, 1)})
    ef += _noite_ef(E, eu, lid, ef)
    ef += _tirou_ef(E, eu, lid, n)
    if (_marca(E, eu).get('caca') or {}).get('ermo') == lid and (R.le(E, f'ramos/estaca/{eu}') or {}).get('lid') != lid and R.le(E, f'ramos/arrancada/{lid}', 0) < hoje(E) and (q := _dono_npc(E, lid, 'estaca')):
        soma = R.le(E, f'ramos/npc_estaca/{lid}', 0) + n
        parte = min(n, soma // 4)
        ef.append(_poe(f'ramos/npc_estaca/{lid}', soma % 4))
        if parte: ef.append(['pessoa', para, 'carga.' + bem, 'soma', -parte])
    return ef


@G.em('coleta.depois', 60)
def _depois_coleta(E, pid, lid):
    if not G.vale(E) or pid != estado.eu(E) or _R().le(E, f'ramos/arrancada/{lid}', 0) >= hoje(E): return []
    if (_R().le(E, f'ramos/estaca/{pid}') or {}).get('lid') == lid: return []
    q = _dono_npc(E, lid, 'estaca')
    return [f'  Há estaca de {_nm(E, q)} aqui: de cada 4 unidades que se tira, 1 é dele (`ramos.py estaca arranca`, dali).'] if q else []


@G.em('despojo', 60)
def _despojo(E, corpos, quem, lid, como):
    eu = estado.eu(E)
    if not G.vale(E) or not eu or not corpos or not any(_com_ele(E, q) for q in (quem if isinstance(quem, (list, tuple)) else [quem])) or lid not in E['lugares']: return []
    return _noite_ef(E, eu, lid) + _tirou_ef(E, eu, lid, len(corpos))


@G.em('ermo.acaso', 60)
def _acaso(x, E, pid, lid):
    if not G.vale(E) or not pid or not _com_ele(E, pid) or not _paz(E, estado.eu(E), lid): return x
    return 0.0


@G.em('ermo.encontro', 60)
def _encontro(enc, E, pid, L):
    if not G.vale(E) or enc.get('viu') != 'bicho' or not _com_ele(E, pid): return enc
    s = _marca(E, pid).get('caca') or {}
    if not _paz(E, estado.eu(E), s.get('ermo')): return enc
    L.append('O bicho o vê, e não vem: é o seu ermo.')
    return dict(enc, investe=False, persegue=False)


# =====================================================================================================
# O LEITO (Todo Leito, Leito Contado)
# =====================================================================================================
def _feridos_aqui(E, eu):
    return sorted(q for q, x in E['gente'].items() if q != eu and x.get('estado') == 'vivo' and x.get('feridas') and estado.onde(E, q) == estado.onde(E, eu))


def c_leito(E, eu, pos, op):
    if pos[:1] == ['solta'] and 'leito_contado' in _R()._lados(E['gente'][eu]): _livre(E, eu)      # a saída do leito vale dormindo ou acordado
    else: _pode(E, eu, 'leito_contado')
    R = _R(); p = E['gente'][eu]
    if not pos: _nada('uso: ramos.py leito PESSOA | leito solta | leito passa DE PARA')
    cmd = pos[0]; m = R.atual(E, eu); q0 = m.get('leito')
    if cmd == 'solta':
        if not q0 or not _vivo(E, q0): _nada('o seu leito está vazio')
        if 'sim' not in pos: _nada(f'largar {_nm(E, q0)} antes de sarar ' + ('deixa nele uma lembrança ruim' if R.solto(E, eu, 'leito_contado') else 'quebra o dever do lado') + ': repita com ramos.py leito solta sim')
        m.pop('leito', None); m.pop('fora', None)
        ef = [R.poe_ramo(eu, m)] + _lembra(E, q0, eu, 'me largou no meio', -3)
        ef += _RM().quebra_ef(E, eu, 'leito_contado', f'largou {_nm(E, q0)} no leito', ef)
        R.ap(E, 'classe', ef, f"{p['nome']} larga o leito", (eu, q0))
        return f'{_nm(E, q0)} fica só.' + ('' if R.solto(E, eu, 'leito_contado') else ' Isso conta como falta.')
    if cmd == 'passa':
        if not R.remate(E, eu, 'leito_contado'): _nada('passar a ferida é do remate (`ramos.py plena remate`)')
        if len(pos) < 3: _nada('uso: ramos.py leito passa DE PARA')
        u = R.le(E, f'ramos/passa/{eu}', -99)
        if hoje(E) - u < TC.PASSA_DIAS: _nada(f'uma vez a cada {TC.PASSA_DIAS} dias: de novo no Dia {u + TC.PASSA_DIAS}')
        de, para = [eu if x in ('eu', eu, p['nome']) else _pessoa_aqui(E, eu, x) for x in pos[1:3]]
        if de == para: _nada('são a mesma pessoa')
        i = next((i for i, f in enumerate(_g(E, de).get('feridas') or []) if f.get('grave')), None)
        if i is None: _nada(f'{_nm(E, de)} não tem ferida grave')
        if para != eu and not (_com_ele(E, para) or _opiniao(E, para, eu) >= 3): _nada(f'{_nm(E, para)} não aceita (anda com você, ou gosta muito de você)')
        parte = E['gente'][de]['feridas'][i]['parte']
        import ato
        if ato.passa(E, eu, 1, 'cura', texto=f"{p['nome']} passa uma ferida de um corpo a outro")[0] < 1: return 'Parou antes.'
        R.ap(E, 'cura', [['ferida', de, 'sara', i], ['ferida', para, 'abre', parte, True], _poe(f'ramos/passa/{eu}', hoje(E))], f"{_nm(E, para)} leva a ferida de {_nm(E, de)}", (eu, de, para) if len({eu, de, para}) == 3 else (de, para))
        return f'A ferida de {_nm(E, de)} agora é de {_nm(E, para)}.'
    q = _pessoa_aqui(E, eu, cmd)
    if not E['gente'][q].get('feridas'): _nada(f'{_nm(E, q)} não tem ferida')
    if q0 and _vivo(E, q0) and E['gente'][q0].get('feridas'): _nada(f'o seu leito está com {_nm(E, q0)}')
    m.update(leito=q, fora=0)
    ef = [R.poe_ramo(eu, m)] + _lembra(E, q, eu, 'ficou ao meu lado', 1, ajudou=True)
    fora = [x for x in _feridos_aqui(E, eu) if x != q][:3]
    for x in fora: ef += _lembra(E, x, eu, 'escolheu outro, e eu fiquei de fora', -1)
    R.ap(E, 'classe', ef, f"{p['nome']} toma {_nm(E, q)} no leito", (eu, q))
    return f'{_nm(E, q)} é o seu doente até sarar.' + (f" Ficou de fora, e vai lembrar: {', '.join(_nm(E, x) for x in fora)}." if fora else '')


def leito_nega(E, eu, pacientes):
    """(magia_mundo.tratar) com o leito ocupado, o do Leito Contado não trata mais ninguém"""
    if not G.vale(E) or eu not in E['gente']: return None
    R = _R(); p = E['gente'][eu]
    if not R.fecha(E, p, 'leito_contado'): return None
    q = (_marca(E, eu).get('ramo') or {}).get('leito')
    if q and _vivo(E, q) and E['gente'][q].get('feridas') and any(x != q for x in pacientes): return f'o seu leito está com {_nm(E, q)}: não trata mais ninguém até sarar (ou `ramos.py leito solta`)'
    return None


# ---------- a luta: de Todo Leito ----------
def _tem(f, k): r = f.get('ramo') or {}; return k in (r.get('k'), r.get('par2'))
def _L():
    import luta
    return luta
def _vazio(f): return (f.get('arma') or {}).get('nome') in (None, 'as mãos') or f.get('sem_arma')


@G.em('luta.alvo', 60)
def _alvo(S, f, limpos):
    if not S.get('ramo_ha') or f.get('bicho') or 'sem vida' in (f.get('tracos') or ()): return None
    poupa = [x for x in limpos if _tem(x[0], 'todo_leito') and _vazio(x[0]) and not x[0]['ramo']['usos'].get('bateu')]
    resto = [x for x in limpos if x not in poupa]
    return min(resto, key=lambda x: x[0]['pv'] / x[0]['pvmax']) if poupa and resto else None


@G.em('luta.golpeou', 60)
def _golpeou(S, a, e, w, dano, parte):
    if S.get('ramo_ha') and a.get('ramo'): a['ramo']['usos']['bateu'] = True


@G.em('luta.errou', 60)
def _errou(S, a, e, w):
    if S.get('ramo_ha') and a.get('ramo'): a['ramo']['usos']['bateu'] = True


@G.em('luta.dano', 95)
def _dano(dano, S, a, e, w):
    """golpe de Todo Leito não mata: diz a luta._cai (uma linha lá) que quem cair deste golpe fica caído"""
    if S.get('ramo_ha'): S['ramo_manso'] = e['nome'] if _tem(a, 'todo_leito') and (a.get('ramo') or {}).get('fundo') != 'solto' and not e.get('bicho') or not e.get('bicho') and _R().duelo_vence(S, a, e) else None
    return dano


@G.em('luta.caiu', 60)
def _caiu(S, e):
    if not S.get('ramo_ha') or e.get('estado') != 'caido' or e.get('bicho'): return
    a = next((x for x in S['L'] if x['nome'] == e.get('agressor')), None)
    if a and _tem(a, 'todo_leito') and (a.get('ramo') or {}).get('fundo') != 'solto': e['morte'] = [3, e['morte'][1]]; e['sangra'] = None


def _caidos(S, f):
    L = _L(); return [o for o in S['L'] if o is not f and o['estado'] == 'caido' and not o.get('bicho') and L.dist(f, o) <= 1 and max(o['morte']) < 3]


@G.em('luta.ordem', 37)
def _ordem(S, f, txt):
    t = ' '.join(txt.split()); s = t.lower()
    if not s.startswith('recolher '): return None
    if not _tem(f, 'todo_leito'): return None
    R = _R(); nome = R._sem(t[9:])
    L = _L(); cand = [o for o in S['L'] if o is not f and o['estado'] == 'caido' and not o.get('bicho') and R._sem(o['nome']).startswith(nome)]
    if len(cand) != 1: sys.exit('não há esse caído. Nada mudou.')
    o = cand[0]
    if L.dist(f, o) > 1: sys.exit(f"{o['nome']} está longe: é preciso estar colado. Nada mudou.")
    S['ordens'][f['nome']] = dict(acao='var', ac=('leito', 'recolhe', o['nome']), diz='recolher ' + o['nome'], antes=S['ordens'].get(f['nome']) or {})
    return ''


@G.em('luta.acao', 50)
def _acao(S, f, ac):
    if not ac or ac[0] != 'leito' or not S.get('ramo_ha') or not f.get('ramo'): return False
    L = _L(); o = next((x for x in S['L'] if x['nome'] == ac[2]), None)
    po = S['ordens'].get(f['nome'])
    if po and list(po.get('ac') or []) == list(ac):
        if po.get('antes'): S['ordens'][f['nome']] = po['antes']
        else: S['ordens'].pop(f['nome'])
    if not o or o['estado'] != 'caido' or L.dist(f, o) > 1: L.diz(S, f"  {f['nome']} não alcança o caído"); return True
    o['morte'] = [3, o['morte'][1]]; o['sangra'] = None; o['filetes'] = []
    if o['lado'] != f['lado']: o['ramo_recolhido'] = f.get('id') or True
    elif f['ramo'].get('fundo') == 'remate' and not f['ramo']['usos'].get('ergueu'):
        f['ramo']['usos']['ergueu'] = True; o['estado'] = 'pe'; o['pv'] = 1; o['chao'] = True; o['morte'] = [0, 0]; L.diz(S, f"  {o['nome']} levanta, com 1 de PV")
    L.diz(S, f"  {f['nome']} recolhe {o['nome']}"); return True


@G.em('luta.decide', 47)
def _decide(S, f, pagou):
    if not S.get('ramo_ha') or not f.get('ramo') or pagou or not _tem(f, 'todo_leito') or not _vazio(f): return None
    c = sorted(_caidos(S, f), key=lambda o: (o['lado'] != f['lado'], o['nome']))
    return ('leito', 'recolhe', c[0]['nome']) if c else None


@G.em('luta.ato', 56)
def _ato(S, f, ac): return ('recolhe um caído', 'recolhem os caídos') if ac and ac[0] == 'leito' else None


@G.em('luta.opcoes', 55)
def _opcoes(S, f):
    if not f.get('ramo') or not _tem(f, 'todo_leito'): return []
    c = _caidos(S, f)
    return [dict(k='ramo/todo_leito', nome='recolher', ordem=f"recolher {c[0]['nome']}", faz='o caído colado fica estável', preco='1 ação', pode=True, porque='')] if c else []


@G.em('luta.volta', 60)
def _volta(E, S, f, pid, ja):
    eu = estado.eu(E) if G.vale(E) else None
    if not eu or not S.get('ramo_ha') or f.get('ramo_recolhido') != eu or f.get('estado') == 'morto': return []
    return _lembra(E, pid, eu, 'me recolheu do chão sendo eu o inimigo', 3)


# =====================================================================================================
# A VIRADA
# =====================================================================================================
def _vira(E):
    R = _R(); eu = estado.eu(E); h = hoje(E); L = []
    if not eu or not _vivo(E, eu) or R.le(E, 'ramos/vira_chao') == h: return []
    R.ap_s(E, 'variedade', [_poe('ramos/vira_chao', h)], 'o dia do chão e do leito', (eu,))
    p = E['gente'][eu]; preso = estado.preso_ou_sumido(E, eu)
    mot = R.le(E, f'ramos/motivo/{eu}/pele_alheia')
    if mot and mot[0] < h and _vivo(E, mot[1]) and _grave(E, mot[1]): R.ap_s(E, 'variedade', [_poe(f'ramos/motivo/{eu}/pele_alheia', [h, mot[1], mot[2]])], 'ainda não sarou', (eu,))
    _vira_estaca(E, eu, L)
    _vira_leito(E, eu, L, preso)
    if 'propria_pele' in R._lados(p) and h - (R.le(E, f'ramos/motivo/{eu}/propria_pele') or [-99])[0] >= 7 and _tem_duvida(E, eu):
        R.ap_s(E, 'variedade', [_poe(f'ramos/motivo/{eu}/propria_pele', [h, eu, 'há o que provar'])], 'há o que provar', (eu,))
    # o do mundo que vela: quem é do Leito Contado, aqui, e gosta dele
    if _grave(E, eu):
        q = next((q for q in sorted(E['gente']) if q != eu and _vivo(E, q) and E['gente'][q].get('lugar') == p['lugar'] and (E['gente'][q].get('nivel') or 1) >= 20
                  and (_RM().do_mundo(E, E['gente'][q]) or {}).get('lado') == 'leito_contado' and _opiniao(E, q, eu) >= 1), None)
        if q and R.ap_s(E, 'cura', [['ferida', eu, 'repousa', 1]], f'{_nm(E, q)} vela {p["nome"]}', (eu, q)) is not None: L.append(f'{_nm(E, q)} passa a noite ao seu lado: um dia a mais de repouso')
    # o que já foi feito: o dia com o mesmo ferido ao lado (Leito Contado, seguidos)
    inc = {}
    ant = R.le(E, f'ramos/ao_lado/{eu}') or [0, None]
    junto = [q for q in _feridos_aqui(E, eu) if _com_ele(E, q)]
    if junto:
        q = ant[1] if ant[1] in junto else junto[0]
        inc['dia_ao_lado'] = (q, 1)
    ef = _RM().soma_ef(E, eu, inc) if inc else []
    if junto: ef.append(_poe(f'ramos/ao_lado/{eu}', [h, q]))
    elif ant[1]:
        m = copy.deepcopy(_marca(E, eu).get('ramo_conta') or {})
        if m.pop('dia_ao_lado', None): ef.append(['pessoa', eu, 'marca.ramo_conta', 'poe', m])
        ef.append(_poe(f'ramos/ao_lado/{eu}', [h, None]))
    if ef: R.ap_s(E, 'variedade', ef, 'onde passou o dia e com quem', (eu,))
    if L: _RM().recado(E, L)
    return []


def _vira_estaca(E, eu, L):
    R = _R(); h = hoje(E); k = f'ramos/estaca/{eu}'; s = _le(E, k)
    if not s or not s.get('lid') or 'estaca' not in R._lados(E['gente'][eu]): return
    presa = not R.solto(E, eu, 'estaca')      # solto: a ronda acabou, e a estaca fica
    lid = s['lid']; nome = E['lugares'][lid]['nome']
    s['ronda'] = max(s['ronda'], R.atual(E, eu).get('cumpriu') or 0)      # cumprir o dever no ermo é ronda
    if presa and h - s['ronda'] > TC.ESTACA_ARRANCA:
        R.ap_s(E, 'variedade', [_poe(k, {})], 'a estaca arrancada', (eu,)); L.append(f'a sua estaca em {nome} apareceu arrancada, e o monte sumiu: faltou a ronda'); return
    if presa and h - s['ronda'] == TC.ESTACA_ARRANCA - 6: L.append(f'há um mês sem ronda em {nome}: em 7 dias arrancam a estaca')
    if h - s.get('semana', h) < TC.ESTACA_DIAS or not R.ativo(E, eu, 'estaca'):
        if s != _le(E, k): R.ap_s(E, 'variedade', [_poe(k, s)], 'a ronda contada', (eu,))
        return
    viz = [v for v in E['lugares'][lid].get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')]
    gente_ = any(x.get('lugar') in viz and x.get('estado') == 'vivo' and not x.get('jogador') and _anos(x) >= 20 for x in E['gente'].values())
    tem = {b: q for b, q in (E['lugares'][lid].get('coleta') or {}).items() if isinstance(q, (int, float)) and q >= 1 and (str(b).partition(':')[2] or '0') in ('0', '1')}
    ef = []; s = dict(s, semana=h)
    if gente_ and tem:
        b = max(sorted(tem), key=tem.get); n = int(min(tem[b], TC.ESTACA_QUANTO[R.remate(E, eu, 'estaca')]))
        s['pilha'] = dict(s.get('pilha') or {}); s['pilha'][b] = s['pilha'].get(b, 0) + n; ef.append(['lugar', lid, 'coleta.' + b, 'soma', -n])
    R.ap_s(E, 'variedade', ef + [_poe(k, s)], 'o que se tira do ermo dele', (eu,))


def _vira_leito(E, eu, L, preso):
    R = _R(); m = R.atual(E, eu); q = m.get('leito')
    if not q or 'leito_contado' not in R._lados(E['gente'][eu]): return
    if not _vivo(E, q) or not E['gente'][q].get('feridas'):
        m.pop('leito', None); m.pop('fora', None)
        ef = [R.poe_ramo(eu, m)] + (_lembra(E, q, eu, 'não saiu do meu lado até eu sarar', 3, ajudou=True) if _vivo(E, q) else [])
        R.ap_s(E, 'classe', ef, 'o leito fica vazio', (eu,))
        L.append(f'{_nm(E, q)} ' + ('sarou: o leito está livre' if _vivo(E, q) else 'morreu no seu leito')); return
    if estado.onde(E, q) == estado.onde(E, eu) and R.dorme_por(E, eu, 'leito_contado') is None:
        R.ap_s(E, 'cura', [['ferida', q, 'repousa', 1]] + ([['pessoa', q, 'marca.fecha_torto', 'poe', None]] if _marca(E, q).get('fecha_torto') else []), 'o leito contado', (eu, q))
        if m.get('fora'): R.ap_s(E, 'classe', [R.poe_ramo(eu, dict(R.atual(E, eu), fora=0))], 'voltou ao leito', (eu,))
        return
    if preso or estado.preso_ou_sumido(E, q) or estado.onde(E, q) == estado.onde(E, eu): return      # quebra sem escolha não conta
    n = m.get('fora', 0) + 1
    if n < 2: R.ap_s(E, 'classe', [R.poe_ramo(eu, dict(m, fora=n))], 'longe do leito', (eu,)); L.append(f'você passou o dia longe de {_nm(E, q)}' + (', e vai lembrar' if R.solto(E, eu, 'leito_contado') else ': mais um é falta')); return
    m.pop('leito', None); m.pop('fora', None)
    ef = [R.poe_ramo(eu, m)] + _lembra(E, q, eu, 'me largou no meio', -3)
    ef += _RM().quebra_ef(E, eu, 'leito_contado', f'deixou {_nm(E, q)} no leito', ef)
    R.ap_s(E, 'classe', ef, 'o leito largado', (eu, q)); L.append(f'{_nm(E, q)} ficou sem ninguém' + ('' if R.solto(E, eu, 'leito_contado') else ': falta no dever'))


_liga()
COMANDOS = dict(prova=c_prova, estaca=c_estaca, raiz=c_raiz, leito=c_leito)
