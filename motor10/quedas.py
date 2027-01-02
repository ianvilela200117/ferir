#!/usr/bin/env python3
"""quedas.py — MOTOR 10, A ETAPA DA VARIEDADE, AS TRAMAS (área 15, parte 2): CAIR SEM MORRER. O cativo, a cela, a dívida em Belogar e o serviço do credor, a sequela e o arrimo, a oficina perdida, o degredo.
A regra em texto: projeto/etapa_variedade/regras/15_quedas.md. As tabelas: tabelas_quedas.py. Quem abre e chama este módulo é o tramas.py (o único da área em ganchos.MODULOS).

O QUE O tramas.py CHAMA (tudo cala sem o marco):
  comando(E, a) → texto, ou None se a palavra não é daqui (COMANDOS, e DO_MESTRE) · virada(E): uma vez por dia, DEPOIS do que a área tem de seu para a fila · mesa(E) → até 1 linha, 90 bytes
  voce(E) · retomar(E) · so_mestre(E) → linhas · efeitos_entrada(E) → [(tipo, efeitos, texto, onde)]
  prende(E, pid, onde, g, por) → LISTA de efeitos (a lei chama: tramas.prende = quedas.prende)
O QUE AS OUTRAS PARTES PODEM CHAMAR: caiu(E, pid) → a queda grave de agora ('cativo', 'cela', 'oficina', 'degredo'), ou None · no_ef(E, pid, tipo, de, valor, dias) → (efeitos, id): a dívida nova de Belogar
  leva_cativo(E, pid, por, de, onde) → linhas · bane_ef(E, pid, lid, por, dias) → efeitos · tira_oficina(E, pid, por, quem) → linhas
OS PONTOS QUE ESTE MÓDULO PENDURA SOZINHO: queda.decide ato.tranca queda.oficina bloco luta.lugar luta.opcoes luta.abre luta.cenario luta.golpeou luta.fixo luta.firmeza luta.feitico luta.linha luta.depois ficha.gente
  viagem.recusa viagem.chega viagem.encontro fala.conta missao.fim heranca peca.vendida"""
import copy, itertools, json, math, os, sys
import ganchos as G
import estado
import tabelas_quedas as Q
import tabelas_mundo as M

_DENTRO = [0]                                                # verbo desta parte rodando: a tranca se cala (ato.passa também pergunta por ela)
TERRA = 'r_hoje'
COMANDOS = ('quedas', 'cativo', 'cela', 'prende', 'entrega', 'arrimo', 'mede', 'requebra', 'servico', 'paga', 'papel', 'oficina', 'avisa', 'degredo', 'entra', 'acolhida', 'pouso', 'resgata')
DO_MESTRE = ('preso', 'solta', 'bane', 'fogo')


# ---------- o miúdo ----------
def _d(E): return E['relogio']['dia']
def _p(E, k): return (E['gente'].get(k) if isinstance(k, str) else None) or {}
def _m(E, k, q=None): m = _p(E, k).get('marca') or {}; return m if q is None else m.get(q)
def _nm(E, k): return _p(E, k).get('nome') or (E['lugares'].get(k) or {}).get('nome') or str(k)
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _eu(E): e = estado.eu(E); return e if e and _vivo(E, e) else None
def _poe(pid, campo, v): return ['pessoa', pid, 'marca.' + campo, 'poe', v]
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _ocp(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _ap(E, tipo, ef, pid, texto, onde=None): return estado.aplica(E, tipo, ef, onde=onde or (estado.onde(E, pid) if pid else None), quem=[pid] if pid else [], texto=texto) if ef else None
def _nota(E, t): E['turno'].setdefault('notas', []).append(t); _DITAS.append(t)
_DITAS = []      # as notas da queda desde que o módulo abriu: o comando que passa dias mostra na hora as dele
def _prata(E, pid, n): return [['pessoa', pid, 'moedas', 'soma', int(n)]] if int(n) else []
def _caixa_de(E, lid, n): return [['estoque', lid, 'prata', 'soma', int(n)]] if int(n) else []
def _itens(E, pid): return [(i, it) for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == pid]
def _valor(it): import mercado; return mercado.valor(it) if it.get('tipo') in ('arma', 'armadura', 'escudo', 'foco', 'amuleto') else 0
def _peca_de_casa(it): return bool(it.get('legado') or it.get('heranca'))      # a de herança não se penhora
def _mao(p, o='forja'): import oficio; return oficio.mao(p, o)
def _afeto(E, pid, eu): import gente; return gente.afeto(E, pid, eu)
def _lembra(E, pid, de, o_que, n): import gente; return gente.lembra(E, pid, de, o_que, n)
def _laco(E, a, b): return ((_p(E, a).get('lacos') or {}).get(b)) or ((_p(E, b).get('lacos') or {}).get(a))
def _sangue(E, pid): return sorted({k for k, t in (_p(E, pid).get('lacos') or {}).items() if _vivo(E, k)} | {k for k, p in E['gente'].items() if pid in (p.get('lacos') or {}) and _vivo(E, k)})
def _farpa(E, pid, k, p=3, ja=(), quem=None):
    L = estado.da_etapa('lacos_var'); return L.farpa_ef(E, pid, k, p, quem, ja) if L else []
def _aprende(E, pid, chave, t): import caderno; return caderno.aprende(E, pid, chave.replace('.', ' '), t)
def _sabe(E, pid, chave): import caderno; return bool(caderno.sabe(_p(E, pid), chave))
def _segredo(k): return (getattr(__import__('tabelas_segredo'), 'TRAMAS', None) or {}).get(k) or {}
def _num(t, nome='N'): return int(t) if str(t).isdigit() and int(t) > 0 else sys.exit(f'"{t}" não é um número de {nome}. Nada mudou.')
def _acha(E, t):
    """a pessoa viva pelo id ou pelo nome; o erro sai limpo"""
    t = str(t or '').strip(); k = t if t in E['gente'] else next((k for k, p in sorted(E['gente'].items()) if (p.get('nome') or '').lower() == t.lower()), None) or next((k for k, p in sorted(E['gente'].items()) if (p.get('nome') or '').lower().split(' ')[0] == t.lower() and t), None)
    if not k: sys.exit(f'não há a pessoa "{t}". Nada mudou.')
    if not _vivo(E, k): sys.exit(f'{_nm(E, k)} morreu. Nada mudou.')
    return k
def _diaria(E, pid, disse=True):
    import contrato
    return max(Q.PRECO['calado'], int(contrato.diaria(E, pid))) if disse else Q.PRECO['calado']
def _de_quem(E, c): return _nm(E, c['de']) if c.get('de') and c['de'] in E['gente'] else Q.PRENDE[c['por']]['nome']
def _passa(E, pid, blocos, texto, pesado=0, mais=None, com=()):
    """o tempo de quem está preso: a pão e água (a comida é dada), dorme de noite; `pesado` blocos de trabalho primeiro, nas horas de luz"""
    import ato
    _DENTRO[0] += 1; feito = i = 0
    try:
        while i < blocos and E['gente'][pid]['estado'] == 'vivo':
            b = E['relogio']['bloco']; noite = b in M.ESCUROS; trab = pesado > feito and not noite; n = 1      # os blocos seguidos do mesmo jeito vão num ato só
            while i + n < blocos and b + n < M.BLOCOS_DIA and ((b + n) in M.ESCUROS) == noite and (pesado > feito + n * trab) == trab: n += 1
            def come(k): return ([['pessoa', pid, 'fome', 'soma', M.REFEICAO]] if E['gente'][pid]['corpo']['fome'] >= 3 else []) + (mais(trab) if mais else [])
            f, _ = ato.passa(E, pid, n, 'esperar', esforco='pesado' if trab else 'nada', dorme='chao' if noite else None, texto=texto, para=False, mais=come, com=[c for c in com if _vivo(E, c)])
            feito += f if trab else 0; i += max(1, f)
    finally: _DENTRO[0] -= 1
    return E['gente'][pid]['estado'] == 'vivo'
def _rola(E, o_que, atr, contra, mais=0, quem=None):
    import teste; r = teste.rola(E, o_que, atr, contra, mais=mais, quem=quem); return r['passou'], teste.diz(E, r) if hasattr(teste, 'diz') else f"{o_que}: {r['total']} contra {contra}"
def _chance(E, pid, atr, contra, mais=0):
    import tabelas as T, corpo
    p = _p(E, pid); a = p['atributos'][atr]; return T.chance_teste(contra - T.bonus(a) - corpo.pena(p, estado.agora(E)) - mais, a)
ATR = {'agilidade': 'Agilidade', 'astucia': 'Astúcia', 'astúcia': 'Astúcia', 'forca': 'Força', 'força': 'Força'}


# ---------- as quedas graves e os freios ----------
def _cela(E, pid): x = _m(E, pid, 'detido'); return x if isinstance(x, dict) and 'viu' in x and x.get('g', 1) >= 2 else None
def _cativo(E, pid): x = _m(E, pid, 'cativo'); return x if isinstance(x, dict) and x.get('por') in Q.PRENDE else None
def _degredos(E, pid): return {k: v for k, v in (_m(E, pid, 'degredo') or {}).items() if isinstance(v, dict) and (v.get('ate') is None or v['ate'] > _d(E))}
def graves(E, pid): return [k for k, v in (('cativo', _cativo(E, pid)), ('cela', _cela(E, pid)), ('oficina', _m(E, pid, 'sem_oficina')), ('degredo', _degredos(E, pid))) if v]
def caiu(E, pid): return next(iter(graves(E, pid)), None) if G.vale(E) else None
def _hist(E, pid): return _m(E, pid, 'quedas') or {}
def _hist_ef(E, pid, **m): return [_poe(pid, 'quedas', {**_hist(E, pid), **m})]
def _pode_prender(E, pid, por, de=None):
    if _cativo(E, pid) or _cela(E, pid) or len(graves(E, pid)) >= Q.FREIO['graves']: return False
    d = _d(E); H = [x for x in _hist(E, pid).get('cativo') or [] if d - x[0] < 364]
    return len(H) < Q.FREIO['ano'] and all(d - x[0] >= (Q.FREIO['mesmo'] if x[1] == por and (x[2] == de) else Q.FREIO['entre']) for x in H)


# ==================== 7.2 O CATIVO ====================
def _tem_oficio(E, pid):
    """dá para ver que ele tem ofício: a fama, ou as peças sem uso que leva"""
    return (_p(E, pid).get('fama') or 0) >= Q.PRECO['oficio'] or sum(1 for _, it in _itens(E, pid) if not it.get('uso') and it.get('tipo') in ('arma', 'armadura', 'escudo')) >= Q.PRECO['a_venda']
def _devido(n): return int(n.get('valor', 0) + n.get('juros', 0))
def _vencidos(E, pid, dias=28): return [(i, n) for i, n in sorted((_m(E, pid, 'nos') or {}).items()) if n.get('terra') and _devido(n) and _d(E) - n['vence'] >= dias and _vivo(E, n['de'])]


def _captor(E, pid, est, enc, S=None):
    """(por, de) de quem prende, pela primeira linha que serve, ou None. Sem dado, salvo o capanga (1 em 3: o credor nem sempre alcança) e o bando que só vê o ofício, sem que o digam (1 em 4: gente guardada come, e pede vigia)"""
    if enc.get('captor') in Q.PRENDE: return enc['captor'], enc.get('captor_de')
    k = enc.get('desafeto')
    if k: x = _m(E, k, 'desafeto') or {}; return ('jurado', k) if _vivo(E, k) and ((x.get('voltas') or 0) >= 1 or _afeto(E, k, pid)[1] >= Q.VINGA['rancor']) else None
    x = _m(E, pid, 'cor')
    if x and any((E['lugares'].get(l) or {}).get('casa') not in (None, x.get('casa')) and _guerra(E, l) for l in (E['lugares'].get(est) or {}).get('ponta') or []): return 'casa', None      # a cor de um lado, na estrada do outro
    v = next((n for _, n in _vencidos(E, pid) if _p(E, n['de']).get('moedas', 0) > 0), None)
    if v and estado.sorte(E, f'quedas|dono|{pid}').randrange(3) == 0: return 'dono', v['de']
    if (E['lugares'].get(est) or {}).get('bando', 0) < 3: return None
    disse = bool(S and S.get('disse_oficio')) or _tem_oficio(E, pid) and estado.sorte(E, f'quedas|bando|{pid}').randrange(Q.PRECO['guardam']) == 0      # quem diz o ofício eles guardam sempre; de quem só parece, às vezes desconfiam, e às vezes não há quem vigie
    return ('bando', None) if disse else None


def _preco(E, pid, por, disse, de=None):
    r = Q.PRENDE[por]
    if por == 'dono': return max(Q.PRECO['minimo'], math.ceil(Q.PRECO['dono'] * sum(_devido(n) for n in (_m(E, pid, 'nos') or {}).values() if n.get('de') == de)))
    return max(Q.PRECO['minimo'], r['n'] * _diaria(E, pid, disse)) if r['n'] else 0


@G.em('queda.decide', ordem=40)
def _decide(E, pid, v, S):
    if not G.vale(E): return None
    enc = v.get('encontro') or {}; ac = S.get('acordo'); ac = ac.get('k') if isinstance(ac, dict) else ac; f = next((x for x in S['L'] if x.get('id') == pid), None)
    if enc.get('tipo') != 'bando' or not f or f['estado'] not in ('caido', 'rendido') or not _vivo(E, pid): return None
    if ac and (ac != 'objetivo' or f['estado'] != 'caido'): return None
    if not any(x['lado'] != f['lado'] and x['estado'] == 'pe' and not x.get('bicho') for x in S['L']): return None
    x = _captor(E, pid, v['estrada'], enc, S)
    if not x or not _pode_prender(E, pid, *x): return None
    junto = [q for q in v.get('com') or [] if _vivo(E, q) and any(y.get('id') == q and y['estado'] in ('caido', 'rendido') for y in S['L'])]
    return dict(onde=v['estrada'], linhas=leva_cativo(E, pid, x[0], x[1], v['estrada'], junto=junto, feitos=v.get('feitos') or 1, disse=bool(S.get('disse_oficio'))))


def leva_cativo(E, pid, por, de, onde, junto=(), feitos=1, disse=False):
    """grava o cativeiro (um evento) e devolve as linhas da mesa"""
    p = E['gente'][pid]; r = Q.PRENDE[por]; d = _d(E); cara = (p.get('fama') or 0) >= Q.PRECO['rosto']; diz = True if disse or cara else None; ef = []; tomou = []
    L = [(i, it) for i, it in _itens(E, pid) if not estado._presa(E, it)]
    if por == 'bando': x = max([y for y in L if y[1].get('uso') in ('arma', 'arma2', 'escudo', 'veste')], key=lambda y: (_valor(y[1]), y[0]), default=None); tomou = [x[0]] if x else []
    elif por == 'casa': tomou = [i for i, it in L if it.get('tipo') == 'arma']
    elif por == 'culto':
        tomou = [i for i, it in L if it.get('benta')]; n = (p.get('carga') or {}).get('remédio', 0)
        if n: ef += [['pessoa', pid, 'carga.remédio', 'soma', -n], ['estoque', onde, 'remédio', 'soma', n]]
        ef += [['item', i, 'uso', 'poe', None] for i, it in L if it.get('uso') in ('arma', 'arma2') and i not in tomou]
    for i in tomou: ef += [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', onde]]
    c = dict(por=por, de=de, onde=onde, d=d, disse=diz, preco=_preco(E, pid, por, bool(diz), de), pago=0, olhou=0, vigia=r['vigia'] + (1 if diz else 0) + _avisados(E, por), tentou=None, fez=0, falhas=0, feitos=max(1, min(8, int(feitos))), peca=tomou[0] if por == 'bando' and tomou else None)
    if por == 'casa' and tomou: c['armas'] = tomou
    if por == 'jurado': c['quer'] = _quer_jurado(E, pid, de)
    if junto: c['junto'] = list(junto)
    h = [x for x in _hist(E, pid).get('cativo') or [] if d - x[0] < 364][-5:] + [[d, por, de]]
    ef += [_poe(pid, 'cativo', c)] + _hist_ef(E, pid, cativo=h) + [_poe(q, 'cativo', dict(por=por, de=de, onde=onde, d=d, disse=True, preco=0, pago=0, olhou=0, vigia=0, com=pid)) for q in junto]
    _ap(E, 'viagem', ef, pid, f"{p['nome']} fica na mão {_dos(E, c)} {estado.em(E, onde)}", onde)
    out = [f"NÃO O MATAM. {p['nome']} fica na mão {_dos(E, c)}, {estado.em(E, onde)}" + (f", e com ele {', '.join(_nm(E, q) for q in junto)}" if junto else '') + '.']
    if tomou: out.append('Levam ' + ', '.join(E['itens']['itens'][i]['nome'] for i in tomou) + ('.' if por != 'casa' else ': devolvem na saída.'))
    return out + _cativo_diz(E, pid)
def _avisados(E, por): return Q.GUARDA['vigia'] if ((_oc(E).get('tramas/avisados') or {}).get(por) or 0) >= _d(E) else 0      # já lhes fugiu um pela mão da guarda: gente a mais à porta, e ninguém conversa
def _dos(E, c): n = _de_quem(E, c); return 'd' + n if n[:2] in ('os', 'a ', 'o ', 'as') else 'de ' + n


def _quer_jurado(E, pid, de):
    ks = ['publico', 'assiste'] + (['peca'] if any(_valor(it) for _, it in _itens(E, pid)) else []) + (['forja'] if _mao(_p(E, pid)) >= 2 else [])
    k = estado.sorte_fixa(E, f'quedas|jurado|{de}|{_d(E)}').choice(sorted(ks)); return [k, max(_itens(E, pid), key=lambda x: (_valor(x[1]), x[0]))[0] if k == 'peca' else None]


def _pesa(E, c): return any(f.get('grave') for q in c.get('junto') or [] for f in _p(E, q).get('feridas') or [])      # quem foi preso junto está ferido de verdade: atrasa a fuga
def _fuga(E, pid, atr='Agilidade'):
    """a dureza de sair (a conta inteira vai à tela)"""
    c = _cativo(E, pid); F = Q.FUGA; g = _m(E, pid, 'sinal_pele') or {}
    ferido = _pesa(E, c)
    v = max(0, c['vigia'] - (c['disse'] is None))      # na primeira noite, qualquer verbo que não seja `diz` é calar, e há menos guarda para quem se cala: a tela já conta isso, e o dado também
    return F['cd'] + F['vigia'] * v + F['falha'] * c.get('falhas', 0) - F['olhou'] * c['olhou'] + (F['forca'] if atr == 'Força' else 0) + (F['ferido'] if ferido else 0) - (F['grilhao'] if g.get('grilhao') and c.get('junto') else 0)


def _falta(c): return max(0, c['preco'] - c['pago'])
def _cativo_diz(E, pid):
    c = _cativo(E, pid); d = _d(E); fim = c['d'] + (Q.FREIO['rito'] if c['por'] == 'culto' else Q.FREIO['dias']); L = []
    if c.get('com'): return [f"{_nm(E, pid)} está preso com {_nm(E, c['com'])}: as portas abrem juntas."]
    if c.get('livre'): return [f"**A porta está aberta**: {c['livre']} `tramas.py cativo sai`"]
    L.append(f"**Cativo** {_dos(E, c)}, {estado.em(E, c['onde'])}, {'desde hoje' if d == c['d'] else 'há ' + estado.tantos(d - c['d'], 'dia')}. " + (f"O preço: {c['preco']} de prata" + (f" (pagos {c['pago']}, faltam {_falta(c)})" if c['pago'] else '') + '.' if c['preco'] else
             f"O que querem em troca: {_jurado_t(E, c)}." if c['por'] == 'jurado' else 'Não se compra a saída.') + (f" No Dia {fim} " + ('há um rito: começa solto e sem arma.' if c['por'] == 'culto' else 'soltam-no de qualquer jeito.')))
    if c.get('espera'): L.append(f"Pago, e disseram: só mais uma semana (Dia {c['espera']}).")
    if c['disse'] is None: a, b = _preco(E, pid, c['por'], True, c['de']), _preco(E, pid, c['por'], False, c['de']); L.append(f"Primeira noite: `cativo diz` (quem é: comida boa, mais um homem à porta{f', e o preço inteiro, {a} de prata' if a else ''}) ou `cativo cala` ({f'{b} de prata, e quem o reconhecer dobra' if b else 'menos um homem à porta'}).")
    if c.get('peca'): L.append(f"Pela peça tomada ({E['itens']['itens'][c['peca']]['nome']}), mais {_meia(E, c)}" + (f': {_falta(c) + _meia(E, c)} ao todo.' if c['preco'] else '.'))
    t = c.get('tentou'); pode = t is None or d - t >= Q.FREIO['tenta']
    L.append('A fuga' + ('' if pode else f" (só no Dia {t + Q.FREIO['tenta']})") + ': ' + ' · '.join(f"{a} contra {_fuga(E, pid, a)} ({round(100 * _chance(E, pid, a, _fuga(E, pid, a)))}%)" for a in ('Agilidade', 'Astúcia', 'Força')) + (f"; e {Q.FUGA['ferido']} menos se for só (`so`): quem veio junto fica" if _pesa(E, c) else '') + '.')
    if not _sem_forja(E, pid, c) and not _rachada(c): k, m = _torto(E, pid); L.append(f"Rachar por dentro o fio da arma deles (`cativo torto`): Astúcia contra {k} ({round(100 * _chance(E, pid, 'Astúcia', k, m))}%); descoberto, ferida leve, mais guarda, e longe do fogo.")
    if c.get('guarda'): L.append(f"Quem o guarda à noite: {c['guarda']['nome']}. Quer {Q.GUARDA_QUER[c['guarda']['quer']][0]}{' (já tem)' if c['guarda'].get('feito') else f" (`cativo atende`; custa: {Q.GUARDA_QUER[c['guarda']['quer']][2]})"}; {estado.tantos(c['guarda']['n'], 'dia')} de conversa, de 3.")
    if c.get('cartas'): L.append('Cartas na estrada: ' + ', '.join(f"{_nm(E, x['a'])} (Dia {x['d']})" for x in c['cartas']) + '.')
    if d - c['d'] <= 1: L.append('Cada verbo é um dia: ' + ' · '.join(f'`{k}` {v[0]}' + ('' if v[1] in ('o dia', 'a prata') else f' (custa: {v[1]})') for k, v in ((k, v) if k != 'carta' or c['preco'] else ('carta PESSOA nao_venha', ('dizer a alguém que não venha', v[1])) for k, v in Q.CATIVO.items()) if k not in ('diz', 'cala') and (k != 'aceita' or c['por'] == 'jurado') and (k != 'paga' or c['preco']) and (k != 'torto' or not _rachada(c)) and (k not in ('conversa', 'atende') or not _mudos(E, c)) and (k != 'atende' or c.get('guarda')) and (k not in ('forja', 'torto') or not _sem_forja(E, pid, c))) + '.')
    L += V.diz_atravessa(E, pid) if (V := estado.da_etapa('vestes')) is not None else []      # (variedade) a veste que atravessa parede
    return L
def _sem_forja(E, pid, c):
    """por que não há forja nem fio torto para ele ali, ou None (a tela oferece o que o comando aceita: os dois perguntam aqui)"""
    return 'não o deixam mais perto do fogo' if c.get('sem_fogo') else 'ali não há fogo nem preço que o trabalho abata' if not c['preco'] and c['por'] != 'casa' else f'{_nm(E, pid)} não tem mão de forja' if _mao(_p(E, pid)) < 1 else None
def _rachada(c): return c.get('torto') == c['fez'] // Q.FORJA['cada']      # a arma da vez já foi rachada por dentro
def _torto(E, pid): return Q.FORJA['torto'], Q.FORJA['mao'] * _mao(_p(E, pid))      # rachar o fio por dentro: a dureza e o que a mão soma (o dado e a tela leem daqui)
def _mudos(E, c): return 'quem vai ao rito não tem quem o ouça: ali ninguém fala com você' if c['por'] == 'culto' else 'já lhes fugiu um pela mão da guarda: quem guarda não abre a boca' if _avisados(E, c['por']) and not c.get('guarda') else None
def _jurado_t(E, c): k, i = c['quer']; return Q.JURADO[k].format(peca=(E['itens']['itens'].get(i) or {}).get('nome', ''))
def _meia(E, c): it = E['itens']['itens'].get(c.get('peca') or ''); return max(1, math.ceil(_valor(it) * Q.PRECO['peca'])) if it else 0


def _recebe(E, c, n):
    """para onde vai a prata que ele paga: a bolsa de quem manda, se tem nome; a do bando, na estrada; a do lugar"""
    if c.get('de') and _vivo(E, c['de']): return _prata(E, c['de'], n)
    return _caixa_de(E, c['onde'], n)
def _pagou(E, pid, c, n):
    """soma n ao que já se pagou e decide se largam. Muda c; devolve a frase"""
    c['pago'] += n
    if c['pago'] >= c['preco'] + _meia(E, c) and c.get('peca'): c['volta'] = True
    if _falta(c) or c.get('livre') or c.get('espera'): return ''
    r = Q.PRENDE[c['por']]['palavra']
    if r is None: return ''
    if r >= 6 or c.get('mais') or estado.sorte(E, f"quedas|palavra|{pid}|{c['d']}").randrange(6) < r: c['livre'] = 'contaram a prata e cortaram a corda.'; return 'O preço está pago: ' + c['livre']
    c.update(mais=True, espera=_d(E) + 7, vigia=max(0, c['vigia'] - 2)); return 'O preço está pago. "Só mais uma semana", dizem. A vigia afrouxa.'


def _sai(E, pid, como, volta=False, anda=True, extra=()):
    """o fim do cativeiro: anda até o lugar de onde veio, e a marca sai (dele e dos que caíram junto)"""
    c = copy.deepcopy(_cativo(E, pid)); p = E['gente'][pid]; eu = p.get('jogador')
    if anda and eu: _passa(E, pid, c.get('feitos', 1), f"{p['nome']} volta a pé, solto", pesado=0, com=c.get('junto') or ())
    if not _vivo(E, pid): return [f"{p['nome']} morreu na volta."]
    ef = [_poe(q, 'cativo', None) for q in [pid] + [x for x in c.get('junto') or [] if _vivo(E, x) and (_cativo(E, x) or {}).get('com') == pid]]; L = []
    for i in (c.get('armas') or []) + ([c['peca']] if c.get('peca') and (volta or c.get('volta')) else []):
        it = E['itens']['itens'].get(i)
        if it and not it.get('dono') and it.get('onde') == c['onde']: ef += [['item', i, 'onde', 'poe', None], ['item', i, 'dono', 'poe', pid]]; L.append(it['nome'])
    if c['por'] == 'dono' and _nos(E, pid):
        nos = {i: n for i, n in (_m(E, pid, 'nos') or {}).items() if not (n.get('terra') and n.get('de') == c['de'])} if not _falta(c) else {i: dict(n, pede='mao_livre', vence=_d(E) + Q.NO['chama']) if n.get('de') == c['de'] and _mao(p) >= 1 else n for i, n in _m(E, pid, 'nos').items()} if c.get('marca') else None
        if nos is not None: ef.append(_poe(pid, 'nos', nos or None)); L_dono = 'A dívida acabou junto.' if not _falta(c) else ''; como += (' ' + L_dono) if L_dono else ''
    pele = _m(E, pid, 'sinal_pele') or {}
    if c.get('marca') and not pele.get('grilhao'): ef.append(_poe(pid, 'sinal_pele', dict(pele, grilhao=dict(d=_d(E), por=c['por'], solto=False))))
    if c.get('jura') and _p(E, pid): ef.append(_poe(pid, 'jura_casa', dict(casa=next((x for l in (E['lugares'][c['onde']].get('ponta') or []) if (x := (E['lugares'].get(l) or {}).get('casa')) and l != p['lugar']), None), ate=_d(E) + Q.JURA_CASA)))
    e2, fora = _porta_do_degredo(E, pid, p['lugar']); _ap(E, 'viagem', ef + list(extra) + e2, pid, f"{p['nome']} está solto: {como}", c['onde'])
    return [f"{p['nome']} está solto, {estado.em(E, p['lugar'])} ({estado.quando(E)}): {como}{fora}" + (f" De volta: {', '.join(L)}." if L else '') + (' A argola do pulso fica.' if c.get('marca') and not pele.get('grilhao') else '')]


def _cativo_vira(E, pid):
    """o dia de quem está cativo, na virada: as cartas que voltam, quem o reconhece, quem vem buscar, o fim do prazo"""
    c = copy.deepcopy(_cativo(E, pid)); d = _d(E); ef = []; L = []; p = E['gente'][pid]; eu = p.get('jogador')
    if c.get('com'):
        if not _cativo(E, c['com']): _ap(E, 'variedade', [_poe(pid, 'cativo', None)], pid, f"{p['nome']} está solto")
        return
    if c.get('livre'): return
    if c['disse'] is None and d > c['d']: c['disse'] = False; c['vigia'] = max(0, c['vigia'] - 1)
    if c.get('de') and not _vivo(E, c['de']) and c['por'] in ('jurado', 'dono'): c['livre'] = f"{_nm(E, c['de'])} morreu, e ninguém ali sabe para que o guardavam."
    if c['disse'] is False and c['preco'] and not c.get('visto'):
        a, b = Q.PRECO['reconhece']
        if estado.sorte(E, f'quedas|rosto|{pid}').randrange(b) < a: c.update(visto=True, preco=c['preco'] * 2); L.append(f"Alguém o reconheceu. O preço dobra: {c['preco']}.")
    fica = []
    for x in c.get('cartas') or []:
        if x['d'] > d: fica.append(x); continue
        t, e2 = _responde_carta(E, pid, c, x, ef); L.append(t); ef += e2
    if c.get('cartas'): c['cartas'] = fica
    if not c.get('livre'):
        t, e2 = _vem_buscar(E, pid, c, ef); L += t; ef += e2
    if c.get('espera') and d >= c['espera'] and not c.get('livre'): c['livre'] = 'a semana passou, e cumpriram.'
    if not c.get('livre') and d - c['d'] >= Q.FREIO['dias']:
        c['livre'] = {'bando': 'largam-no na estrada, com a roupa do corpo.', 'casa': 'trocam-no por um preso deles, e ele jura não forjar contra a casa por 91 dias.', 'dono': 'cansaram de lhe dar comida: a dívida passa ao braço.', 'jurado': 'quem o guardava cansou de esperar.', 'culto': 'a porta amanhece aberta.'}[c['por']]
        if c['por'] in ('bando', 'casa', 'dono'): c['marca'] = True
        if c['por'] == 'casa': c['jura'] = True
    if not c.get('livre') and c['por'] == 'culto' and d - c['d'] >= Q.FREIO['rito'] and not c.get('rito'): c['rito'] = True; L.append('É a noite do rito. Cortam a corda e o põem de pé, sem arma: `tramas.py cativo rito`')
    if c != _cativo(E, pid): ef.append(_poe(pid, 'cativo', c))
    _ap(E, 'variedade', ef, pid, f"{p['nome']}, na mão {_dos(E, c)}: o dia passa" if not eu else '(segredo do Mestre) o dia do cativo', c['onde'])
    if eu: [_nota(E, t) for t in L]; c.get('livre') and _nota(E, f"A porta está aberta: {c['livre']} `tramas.py cativo sai`")
    elif c.get('livre'): _sai(E, pid, c['livre'], anda=False)


def _responde_carta(E, pid, c, x, ja=()):
    """`ja`: os efeitos do mesmo dia. Duas cartas juntas são duas dívidas: a segunda parte do cordão que a primeira já mudou"""
    nos = next((e[4] for e in reversed(list(ja)) if e[:3] == ['pessoa', pid, 'marca.nos']), None); q = x['a']; n = _nm(E, q)
    if not _vivo(E, q): return f'A carta a {n} voltou fechada.', []
    a, r = _afeto(E, q, pid); laco = bool(_laco(E, q, pid)); tem = max(0, _p(E, q).get('moedas', 0) - Q.CARTA['fica']); f = _falta(c)
    if not f: return f'{n} respondeu. Não havia preço a pagar.', []
    if (a >= Q.CARTA['paga'] or laco and r < 30) and tem >= f: v = f
    elif a >= Q.CARTA['parte'] and tem: v = min(f, max(1, _p(E, q)['moedas'] // 3), tem)
    elif a >= Q.CARTA['paga'] or laco: return f'{n} respondeu: não tem a prata, e pediu que esperasse. Foi a primeira porta em que bateu.', _lembra(E, q, pid, 'pediu a mim primeiro', 1)
    else: return f'{n} não respondeu. Isso também é resposta.', []
    v = min(v, _cabe_dever(E, pid, nos))
    if v < 1: return f'{n} respondeu: você já deve demais nesta terra.', []
    ef, _ = no_ef(E, pid, 'resgate', q, v, Q.CARTA['nos'], nos=nos); t = _pagou(E, pid, c, v)
    return f'{n} mandou {v} de prata (você lhe deve isso até o Dia {_d(E) + Q.CARTA["nos"]}). {t}'.strip(), ef + _prata(E, q, -v) + _recebe(E, c, v)


def _busca_quem(E, pid, c):
    """quem lhe quer bem, luta e já soube: 2 dias por estrada desde que ele sumiu (ou desde a carta)"""
    import regiao; ja = set(c.get('foram') or [])
    if not regiao.tem(E): return None
    pontas = (E['lugares'].get(c['onde']) or {}).get('ponta') or [_p(E, pid).get('lugar')]; S = {}
    for x in pontas:
        for l, n in regiao.saltos(E, x).items(): S[l] = min(n, S.get(l, 99))
    for k in sorted(E['gente']):
        p = E['gente'][k]
        if k == pid or k in ja or p.get('estado') != 'vivo' or p.get('jogador') or p.get('papel') == 'criança' or k in (c.get('proibiu') or []) or estado.fora(E, k) or k == c.get('de'): continue
        if not (_afeto(E, k, pid)[0] >= Q.BUSCA['afeto'] or _laco(E, k, pid)) or max([v for a, v in (p.get('maestria') or {}).items() if a in __import__('tabelas').FAMILIAS] + [0]) < Q.BUSCA['mao']: continue
        if p['lugar'] in S and _d(E) - c['d'] >= Q.BUSCA['dias'] * (S[p['lugar']] + 1): return k
    return None


def _vem_buscar(E, pid, c, ja=()):
    k = _busca_quem(E, pid, c)
    if not k: return [], []
    import tabelas as T; p = E['gente'][k]; r = estado.sorte(E, f'quedas|busca|{k}|{pid}'); at = max(p['atributos'][a] for a in ('Força', 'Agilidade', 'Astúcia', 'Percepção') if a in p['atributos'])
    c['foram'] = (c.get('foram') or []) + [k]; tot = r.randint(1, 20) + r.randint(1, 20) + T.bonus(at) + sum(r.randint(1, 6) for _ in range(T.dados_atr(at))); ok = tot >= Q.BUSCA['cd'] + Q.BUSCA['vigia'] * c['vigia']
    if ok:
        c.update(livre=f"{p['nome']} veio buscar, de noite, e ninguém gritou.", volta=True, marca=False); return [f"{p['nome']} VEIO BUSCAR."], []
    ef = [['ferida', k, 'abre', r.choice(['braços', 'pernas', 'tronco']), True]]; t = f"{p['nome']} veio buscar, e não conseguiu: voltou ferido."
    if r.randrange(Q.BUSCA['presa']) == 0: ef.append(_poe(k, 'cativo', dict(por=c['por'], de=c['de'], onde=c['onde'], d=_d(E), disse=True, preco=0, pago=0, olhou=0, vigia=0, com=pid))); c['junto'] = (c.get('junto') or []) + [k]; t = f"{p['nome']} veio buscar, e ficou também."
    return [t], ef


# os verbos
def _c_cativo(E, pid, a):
    c = _cativo(E, pid)
    if not c: sys.exit(f'{_nm(E, pid)} não está cativo. Nada mudou.')
    if not a: return '\n'.join(_cativo_diz(E, pid))
    v = a[0].lower(); d = _d(E); p = E['gente'][pid]
    if c.get('com'): sys.exit(f"quem decide é {_nm(E, c['com'])}. Nada mudou.")
    if v == 'sai' or c.get('livre'):
        if not c.get('livre'): sys.exit('a porta está fechada. Nada mudou.')
        return '\n'.join(_sai(E, pid, c['livre'], volta=c.get('volta')))
    if v == 'rito': return _rito(E, pid)
    if v == 'forja' and a[1:2] == ['torto']: v = 'torto'
    if v not in Q.CATIVO: sys.exit(f'`cativo` não faz "{a[0]}" (faz: {", ".join(Q.CATIVO)}). Nada mudou.')
    if c.get('rito'): sys.exit('é a noite do rito: `tramas.py cativo rito`. Nada mudou.')
    if v in ('diz', 'cala') and c['disse'] is not None: sys.exit('a primeira noite passou: já sabem o que têm de saber. Nada mudou.')
    c = copy.deepcopy(c); L = []; pes = 0; dias = 1; ef = []; texto = f"{p['nome']}, na mão {_dos(E, c)}"
    if c['disse'] is None and v != 'diz': c['disse'] = False; c['vigia'] = max(0, c['vigia'] - 1); c['preco'] = _preco(E, pid, c['por'], False, c['de'])
    if v == 'diz': c.update(disse=True, vigia=c['vigia'] + 1, preco=_preco(E, pid, c['por'], True, c['de'])); L.append(f"Disse quem é. Trazem sopa com carne, e mais um homem à porta. " + (f"O preço: {c['preco']}." if c['preco'] else ''))
    elif v == 'cala': L.append('Não disse nada. ' + (f"Para eles é um diarista: {c['preco']} de prata." if c['preco'] else ''))
    elif v == 'carta':
        if len(a) < 2: sys.exit('a quem? `cativo carta PESSOA [nao_venha]`. Nada mudou.')
        if not c['preco'] and not {'nao_venha', 'não_venha'} & set(a[2:]): sys.exit('não há preço a pedir: a carta só serve para dizer que não venham (`cativo carta PESSOA nao_venha`). Nada mudou.')
        q = _acha(E, a[1])
        if q == pid: sys.exit('a carta é para outra pessoa. Nada mudou.')
        if c.get('carta') and d - c['carta'] < Q.FREIO['carta']: sys.exit(f"uma carta a cada {Q.FREIO['carta']} dias: a próxima, no Dia {c['carta'] + Q.FREIO['carta']}. Nada mudou.")
        if q in (c.get('pedidos') or []): sys.exit(f'{_nm(E, q)} já recebeu a carta. Nada mudou.')
        n = _viagem_dias(E, c['onde'], _p(E, q)['lugar']); c.update(carta=d, pedidos=(c.get('pedidos') or []) + [q], cartas=(c.get('cartas') or []) + [dict(a=q, d=d + n)])
        if any(x in ('nao_venha', 'não_venha') for x in a[2:]): c['proibiu'] = (c.get('proibiu') or []) + [q]
        L.append(f'A carta vai a {_nm(E, q)}: a resposta, se vier, no Dia {d + n}.')
    elif v == 'paga':
        if not c['preco']: sys.exit('aqui não há preço. Nada mudou.')
        n = min(_num(a[1] if len(a) > 1 else '', 'pratas'), _falta(c) + (_meia(E, c) if c.get('peca') else 0))
        if p['moedas'] < n: sys.exit(f"{p['nome']} tem {p['moedas']} de prata. Nada mudou.")
        t = _pagou(E, pid, c, n); _ap(E, 'viagem', _prata(E, pid, -n) + _recebe(E, c, n) + [_poe(pid, 'cativo', c)], pid, f"{p['nome']} paga {n} de prata pela própria saída", c['onde'])
        return f"Pagos {n}. " + (t or f'Faltam {_falta(c)}.') + (' `tramas.py cativo sai`' if c.get('livre') else '')
    elif v == 'aceita': return _aceita(E, pid, c)
    elif v in ('forja', 'torto'):
        if (t := _sem_forja(E, pid, c)): sys.exit(t + '. Nada mudou.')
        if v == 'torto' and _rachada(c): sys.exit('esta arma já está rachada por dentro: a próxima, depois dela. Nada mudou.')
        pes = Q.FORJA['blocos']
        if v == 'torto':
            ok, t = _rola(E, 'rachar o fio por dentro', 'Astúcia', _torto(E, pid)[0], mais=_torto(E, pid)[1], quem=pid); L.append(t); c['torto'] = c['fez'] // Q.FORJA['cada']
            if ok: c['racha'] = True
            else: c.update(vigia=c['vigia'] + 2, sem_fogo=True); ef.append(['ferida', pid, 'abre', 'braços', False]); pes = 0; L.append('Descobriram. Uma ferida leve no braço, dois homens a mais à porta, e longe do fogo.')
        if pes:
            c['fez'] += 1; n = min(_falta(c), _diaria(E, pid, bool(c['disse'])))
            L.append(f"Trabalhou o dia. {n} de prata abatidos." if n else 'Trabalhou o dia.'); L.append(_pagou(E, pid, c, n)) if n else None
            if c['fez'] % Q.FORJA['cada'] == 0:
                est = c['onde']; A = dict(_oc(E).get('tramas/armou') or {}); x = dict(A.get(est) or dict(n=0, fio=0, mao=pid)); novo = min(Q.FORJA['teto'], x['n'] + 1)
                if (E['lugares'].get(est) or {}).get('tipo') == 'estrada': x.update(fio=min(novo, x['fio'] + bool(c.pop('racha', None))), n=novo, mao=pid); A[est] = x; ef.append(_ocp('tramas/armou', A)); L.append('A arma ficou pronta, e um deles a pendura no cinto.')
                else: c.pop('racha', None)
    elif v == 'olha':
        if c['olhou'] >= 3: sys.exit('já sabe o turno de cor. Nada mudou.')
        c['olhou'] += 1; L.append(f"Contou os passos da ronda: a fuga fica {Q.FUGA['olhou']} mais fácil.")
        if c['olhou'] == 2:
            k = 'lugar/' + c['onde']; t = Q.OLHA[c['por']].format(em=estado.em(E, c['onde'])); ef += _aprende(E, pid, k, t); L.append(t + (f" (`tramas.py pouso {c['onde']}`, quando sair)" if c['por'] == 'bando' else ''))
    elif v == 'conversa':
        if (t := _mudos(E, c)): sys.exit(t + '. Nada mudou.')
        g = c.get('guarda')
        if not g:
            import nomes; r = estado.sorte(E, f'quedas|guarda|{pid}'); nome = nomes.Nomes(r, usados=[x['nome'] for x in E['gente'].values()]).gente('humano').split()[0]; g = c['guarda'] = dict(nome=nome, quer=r.choice(sorted(Q.GUARDA_QUER)), n=0)
        g['n'] += 1; L.append(f"{g['nome']} fala baixo, de costas. " + (f"Quer {Q.GUARDA_QUER[g['quer']][0]}." if g['n'] == 1 else 'Conta mais um pouco.'))
        if g['n'] >= 3 and g.get('feito'): L.append(f"Esta noite {g['nome']} dorme. `cativo foge`: não se rola.")
    elif v == 'atende':
        g = c.get('guarda')
        if not g or g.get('feito'): sys.exit('não há o que atender: `cativo conversa` primeiro. Nada mudou.')
        if g['quer'] == 'anzol':                              # o ferro e um bloco de fogo: o seu metal, ou o deles, na conta
            if c.get('sem_fogo') or _mao(p) < 1: sys.exit('para o anzol é preciso mão de forja, e que o deixem perto do fogo. Nada mudou.')
            if (p.get('carga') or {}).get('metal:0', 0) >= Q.GUARDA['metal']: ef.append(['pessoa', pid, 'carga.metal:0', 'soma', -Q.GUARDA['metal']])
            elif c['preco']: c['preco'] += Q.GUARDA['ferro']; L.append(f"O ferro era deles, e deram pela falta: {Q.GUARDA['ferro']} a mais no preço.")
            else: sys.exit(f"é preciso {Q.GUARDA['metal']} de metal, e ali não há quem o fie. Nada mudou.")
            pes = Q.GUARDA['forja']
        elif g['quer'] == 'letra':                            # a letra o denuncia: diarista não escreve carta
            if not any((_m(E, pid, 'caderno') or {}).values()): sys.exit(f"{p['nome']} nunca escreveu uma linha: não há como. Nada mudou.")
            if c['preco'] and not c.get('visto') and c['disse'] is not True: c.update(visto=True, preco=c['preco'] * 2); L.append(f"Alguém viu a letra: diarista não escreve assim. O preço dobra: {c['preco']}.")
        else: g['licao'] = g.get('licao', 0) + 1              # o nome: duas noites, uma lição em cada; quem também não sabe as letras aprende junto, e leva o dobro
        novo = g['quer'] == 'nome' and not any((_m(E, pid, 'caderno') or {}).values()); falta = Q.GUARDA['juntos' if novo else 'licoes'] - g.get('licao', 0)
        if g['quer'] != 'nome' or falta <= 0: g['feito'] = True; L.append(Q.GUARDA_QUER[g['quer']][1])
        else: L.append((f"Nenhum dos dois sabe as letras. Copiam as de um saco de farinha, e discutem qual é qual." if novo else 'A primeira letra sai torta.') + f" {g['nome']} pede mais {'uma noite' if falta == 1 else f'{falta} noites'}.")
    elif v == 'foge': return _foge(E, pid, c, a[1:])
    elif v == 'espera': dias = min(_num(a[1] if len(a) > 1 else '1', 'dias'), Q.FREIO['dias'])
    L = [x for x in L if x]
    ef.append(_poe(pid, 'cativo', c)); _ap(E, 'viagem', ef, pid, texto + f': {Q.CATIVO[v][0].split(" (")[0].split(":")[0]}', c['onde'])
    n0 = len(_DITAS)
    for i in range(dias):
        _passa(E, pid, M.BLOCOS_DIA, texto, pesado=pes, com=c.get('junto') or ())
        x = _cativo(E, pid)
        if not _vivo(E, pid) or not x or x.get('livre') or x.get('rito'): break
    x = _cativo(E, pid)
    return '\n'.join([y for y in L if y] + _DITAS[n0:] + (_cativo_diz(E, pid) if x and _vivo(E, pid) else []))


def _viagem_dias(E, onde, lid):
    import regiao
    ps = (E['lugares'].get(onde) or {}).get('ponta') or [onde]; b = []
    for x in ps:
        cam = regiao.caminho(E, x, lid) if x != lid else []
        if cam is not None: b.append(sum(E['lugares'][e]['longe'] for e, _ in cam) + (E['lugares'][onde].get('longe', 2) // 2))
    return max(Q.CARTA['volta'], math.ceil(2 * min(b) / M.BLOCOS_DIA)) if b else 7


def _foge(E, pid, c, a):
    d = _d(E); atr = ATR.get((a[0] if a else 'agilidade').lower()) or sys.exit(f'foge-se com agilidade, astucia ou forca (veio "{a[0]}"). Nada mudou.'); so = 'so' in [x.lower() for x in a[1:]] or 'só' in a[1:]
    dorme = bool((c.get('guarda') or {}).get('feito') and c['guarda']['n'] >= 3)
    if c.get('tentou') is not None and d - c['tentou'] < Q.FREIO['tenta'] and not dorme: sys.exit(f"uma tentativa a cada {Q.FREIO['tenta']} noites: a próxima, no Dia {c['tentou'] + Q.FREIO['tenta']}. Nada mudou.")
    _ap(E, 'viagem', [_poe(pid, 'cativo', dict(c, tentou=d))], pid, f"{_nm(E, pid)} espera a noite", c['onde']); L = []
    if so and c.get('junto'): c = dict(c, junto=[])
    if dorme: ok = True; L.append(f"{c['guarda']['nome']} dorme, ou finge. De manhã, é a essa pessoa que vão perguntar.")
    else:
        cd = _fuga(E, pid, atr) - (Q.FUGA['ferido'] if so and _pesa(E, _cativo(E, pid)) else 0)
        ok, t = _rola(E, 'fugir' + (' arrancando o ferro' if atr == 'Força' else ''), atr, cd, quem=pid); L.append(t)
    if ok:
        deixou = _cativo(E, pid).get('junto') or [] if so else []
        ef = [e for q in deixou for e in _farpa(E, q, 'largou')]; x = dict(_cativo(E, pid), marca=False, volta=False, armas=None)
        if deixou: x['junto'] = []
        ef += [_poe(q, 'cativo', dict(_cativo(E, q), com=None, preco=Q.PRECO['minimo'], vigia=2, falhas=0, junto=None, feitos=1)) for q in deixou]
        if c['por'] == 'casa': v = estado.da_etapa('reinos_vida'); ef += v.procura(E, pid, TERRA, 1, 'fugiu da mão de uma casa') if v and hasattr(v, 'procura') else []
        if dorme: g = c['guarda']; ef += [_ocp(f"tramas/guarda/{pid}", dict(nome=g['nome'], por=c['por'], onde=c['onde'], d=d + Q.GUARDA['volta'])), _ocp('tramas/avisados', {**(_oc(E).get('tramas/avisados') or {}), c['por']: d + Q.GUARDA['avisa']})]
        _ap(E, 'viagem', [_poe(pid, 'cativo', x)] + ef, pid, f"{_nm(E, pid)} foge {estado.de(E, c['onde'])}", c['onde'])
        return '\n'.join(L + _sai(E, pid, 'fugiu, com o que vestia.'))
    x = dict(_cativo(E, pid), vigia=c['vigia'] + 2, falhas=c.get('falhas', 0) + 1); _ap(E, 'viagem', [_poe(pid, 'cativo', x), ['ferida', pid, 'abre', 'pernas', False]], pid, f"{_nm(E, pid)} tenta fugir, e o pegam", c['onde'])
    _passa(E, pid, M.BLOCOS_DIA, f'{_nm(E, pid)}, pego na fuga', com=c.get('junto') or ())
    return '\n'.join(L + ['Pegaram-no antes da cerca. Uma ferida leve na perna, e mais gente à porta.'] + (_cativo_diz(E, pid) if _cativo(E, pid) else []))


def _guarda_paga(E, pid, r):
    """o que houve com quem dormiu na noite certa: castigo, ou bate à porta de quem saiu e cobra. Só devolve (efeitos, a frase)"""
    import nomes, pessoas, talento, vila_teste; n = r['nome']; l = _p(E, pid).get('lugar'); C = Q.GUARDA['cobra']; livre = not (_cativo(E, pid) or _cela(E, pid) or estado.fora(E, pid)) and (E['lugares'].get(l) or {}).get('tipo') != 'estrada'
    if not livre or _cabe_dever(E, pid) < C or estado.sorte(E, f'quedas|guarda_paga|{pid}').randrange(2):
        return __import__('noticias').nova(E, l, f'acharam morto {estado.em(E, r["onde"])} quem devia estar acordado', 2, ('estrada',)) if l in E['lugares'] else [], f'{n}, que dormiu para você sair, foi achado de manhã e pagou por isso. Na estrada o dizem baixo.'
    q = 'guarda_' + nomes._sem_acento(n.split()[0].lower())
    while q in E['gente']: q += '_'
    rs = estado.sorte(E, f'quedas|guarda_nasce|{pid}'); ma = {'espada': 2}; nv = rs.randint(5, 9)
    reg = talento.nasce(E, q, dict(nome=n, nivel=nv, atributos=pessoas.padrao(n, nv, molde='guerreiro')['atributos'], lugar=l, grau_oficio='aprendiz', maestria=ma, treino=vila_teste.treino_da_mao(ma), moedas=0, papel='lavrador', idade=rs.randint(18, 40), sobre='guardou um preso, uma vez, e dormiu', marca={}))
    return [['pessoa', 'nasce', q, reg]] + no_ef(E, pid, 'favor', q, C, Q.GUARDA['prazo'])[0], f'{n} bate à sua porta, sem casa e sem soldo: dormiu para você sair. Pede {C} de prata até o Dia {_d(E) + Q.GUARDA["prazo"]} (`tramas.py paga`).'


def _aceita(E, pid, c):
    import dons
    if c['por'] != 'jurado': sys.exit('não há o que aceitar. Nada mudou.')
    k, i = c['quer']; de = c['de']; ef = []; L = []; p = E['gente'][pid]; lv = estado.da_etapa('lacos_var')
    if k == 'publico': ef += dons.fama(E, pid, -min(3, p.get('fama') or 0)) if p.get('fama') else []; L.append(f"Disse alto, diante da gente de {_nm(E, de)}, quem venceu. {_nm(E, de)} ouviu até o fim.")
    elif k == 'peca':
        it = E['itens']['itens'].get(i)
        if not it or it.get('dono') != pid: sys.exit('a peça já não está com você. Nada mudou.')
        ef += [['item', i, 'dono', 'poe', de]]; L.append(f"{_nm(E, de)} pesa {it['nome']} na mão, e não sorri.")
    elif k == 'forja': ef.append(_poe(pid, 'desforra', dict(a=de, ate=_d(E) + Q.DESFORRA))); L.append(f"A palavra está dada: a melhor peça da sua mão, posta nas mãos de {_nm(E, de)}, até o Dia {_d(E) + Q.DESFORRA} (`tramas.py entrega {de} ITEM`).")
    else: L.append(f'{_nm(E, de)} o leva a ver, e não diz nada. (É cena do Mestre.)')
    if k in ('publico', 'peca') and lv: ef += lv.porta_ef(E, de, 'cansou'); x = _m(E, de, 'desafeto'); ef += [_poe(de, 'desafeto', dict(x, fim='desistiu'))] if isinstance(x, dict) and not x.get('fim') else []
    _ap(E, 'viagem', ef + [_poe(pid, 'cativo', dict(c, livre='o que se pedia foi dado.'))], pid, f"{p['nome']} dá a {_nm(E, de)} o que ele quer", c['onde'])
    return '\n'.join(L + _sai(E, pid, 'o que se pedia foi dado.'))


# ---------- a luta que nasce daqui: o rito, e o pouso do bando ----------
def _abre_luta(E, pid, k, lid, B, surp=None, ini='perto'):
    import ato
    pasta = os.path.join(estado.pasta(), 'lutas'); os.makedirs(pasta, exist_ok=True); base = os.path.join(pasta, f"queda_{pid}_d{_d(E)}b{E['relogio']['bloco']}")
    com = [q for q in __import__('gente').companheiros(E, pid) if _vivo(E, q) and not estado.fora(E, q)] if k == 'pouso' else []
    json.dump(dict(inicio=ini, surpresa=surp, tempo=[], luz=True, ermo=None, A=[dict(id=pid, controla=True)] + [dict(id=q) for q in com], B=B), open(base + '_cenario.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    _ap(E, 'viagem', [_poe(pid, 'queda_luta', dict(k=k, onde=lid, dia=_d(E)))], pid, f"{_nm(E, pid)} luta {estado.em(E, lid)}", lid)
    _DENTRO[0] += 1
    try: q = ato.luta_nova(E, base + '_cenario.json', base + '_luta.json')
    finally: _DENTRO[0] -= 1
    return f"A LUTA ABRE.\n{q}\nSiga com `ato.py luta roda {estado.arq_guarda(base + '_luta.json')} \"{_nm(E, pid)}: ordem\"`"
def _gente_deles(E, n, nivel, chave, nome='salteador', armas=('espada', 'machado', 'lança')):
    r = estado.sorte(E, chave); return [dict(nome=f'{nome} {i + 1}', nivel=nivel, molde='guerreiro', veste=dict(arma=[r.choice(armas), 'Comum'], armadura=['couro', 'Comum'])) for i in range(n)]
def _rito(E, pid):
    c = _cativo(E, pid)
    if not c.get('rito'): sys.exit('não é a noite do rito. Nada mudou.')
    nv = max(5, E['gente'][pid]['nivel'] - 6); return 'Um círculo, quatro candeias, e ninguém entre você e a porta por um instante.\n' + _abre_luta(E, pid, 'rito', c['onde'], _gente_deles(E, 2, nv, f'quedas|rito|{pid}', 'encapuzado', ('adaga', 'maça') if 'maça' in __import__('tabelas').FAMILIAS else ('adaga',)))


def _c_pouso(E, pid, a):
    if not a: sys.exit('qual estrada? `pouso ESTRADA`. Nada mudou.')
    est = a[0]; l = E['lugares'].get(est) or {}
    if l.get('tipo') != 'estrada' or not _sabe(E, pid, 'lugar/' + est): sys.exit(f'não sabe onde fica o pouso {estado.de(E, est) if l else "de " + est}. Nada mudou.')
    p = estado.presente(E, pid, 'sair atrás do bando')
    if p['lugar'] not in l['ponta']: sys.exit(f"{p['nome']} teria de estar numa ponta da estrada ({', '.join(_nm(E, x) for x in l['ponta'])}). Nada mudou.")
    if not l.get('bando'): sys.exit('o pouso está vazio. Nada mudou.')
    import ato; n = min(6, math.ceil(l['bando'] / 2)); ato.passa(E, pid, 1, 'esperar', esforco='pesado', texto=f"{p['nome']} vai ao pouso do bando", para=False)
    nv = max(6, 8 + 4 * l.get('perigo', 1)); return f'O pouso está meio dormindo: {n} de pé.\n' + _abre_luta(E, pid, 'pouso', est, _gente_deles(E, n, nv, f'quedas|pouso|{est}'), surp='B')


@G.em('luta.depois', ordem=70)
def _luta_fechou(E, S):
    if not G.vale(E): return []
    pid = next((f['id'] for f in S.get('L') or () if f.get('id') in E['gente'] and E['gente'][f['id']].get('jogador')), None)
    if not pid: return []
    me = next(f for f in S['L'] if f.get('id') == pid)
    if not me.get('lado'): return []                        # a luta resumida (só quem esteve nela, sem os lados): nada aqui a ler
    L = []; ef = []; d = _d(E); venceu = S.get('fim') == me['lado']; caiu_ = lambda f, k=('morto', 'caido', 'rendido'): f.get('estado') in k
    if venceu:                                              # a arma que ele fez preso volta à mão dele
        est = S.get('q_est'); A = dict(_oc(E).get('tramas/armou') or {}); x = dict(A.get(est) or {}); ds = [f for f in S['L'] if f.get('q_arma') and caiu_(f)]
        if ds and x.get('n'):
            import itens; x['n'] = max(0, x['n'] - len(ds)); quebradas = sum(1 for f in ds if f.get('q_quebrou')); x['fio'] = max(0, min(x['n'], x.get('fio', 0) - quebradas)); A[est] = x if x['n'] else None; ef.append(_ocp('tramas/armou', {k: v for k, v in A.items() if v}))
            for f in ds[:3]:
                if f.get('q_quebrou'): continue
                fam = f['q_arma']; ef.append(['item', 'nasce', dict(itens.item('arma', 0, f'{fam} de {_nm(E, x["mao"])}, feita preso', familia=fam, dono=pid), feito_por=x['mao'], historia=[f'Dia {d}: tomada de um salteador {estado.em(E, est)}'])]); L.append(f'A {fam} feita na prisão está de volta na mão de quem a fez.')
        ds = [f['id'] for f in S['L'] if f.get('lado') != me['lado'] and f.get('id') in E['gente'] and caiu_(f, ('rendido', 'caido')) and _vivo(E, f['id']) and not _cativo(E, f['id'])] if not S.get('duelo') else []      # (área 11) o duelo já decidiu os dois; quem já está preso segue preso
        if ds: ef.append(_ocp('tramas/rendidos', dict(dia=d, onde=estado.onde(E, pid), pids=ds, caidos=[f['id'] for f in S['L'] if f.get('id') in ds and f.get('estado') == 'caido']))); L += [f"{_nm(E, k)} está na sua mão: `tramas.py prende {k}` leva em vez de largar" + (', e o pedido da caixa se fecha' if k == (S.get('desafeto') or {}).get('id') else '') + '.' for k in ds]
    x = _m(E, pid, 'queda_luta')
    if x:
        ef.append(_poe(pid, 'queda_luta', None)); vivo = _vivo(E, pid)
        if x['k'] == 'rito' and vivo and _cativo(E, pid):
            c = dict(_cativo(E, pid), livre='abriu caminho entre as candeias.' if venceu else 'acorda na beira da estrada. Eles tiveram o que queriam.', marca=not venceu); c.pop('rito', None); ef.append(_poe(pid, 'cativo', c)); L.append('`tramas.py cativo sai`')
        elif x['k'] == 'pouso':
            est = x['onde']; l = E['lugares'][est]; n = min(l.get('bando', 0), sum(1 for f in S['L'] if f.get('lado') != me['lado'] and caiu_(f)))
            if n: ef.append(['lugar', est, 'bando', 'soma', -n]); L.append(f"{estado.tantos(n, 'salteador sai', 'salteadores saem')} do bando da estrada.")
            if venceu:
                q = int((l.get('estoque') or {}).get('prata', 0))
                if q: ef += _caixa_de(E, est, -q) + _prata(E, pid, q); L.append(f'No pouso havia {q} de prata.')
                for k in [k for k, p in sorted(E['gente'].items()) if _vivo(E, k) and k != pid and (_cativo(E, k) or {}).get('onde') == est]: _ap(E, 'variedade', ef, pid, 'o que ficou do pouso', est) if ef else None; ef = []; L += liberta(E, k, pid)
            elif vivo: q = _p(E, pid)['moedas'] // 2; ef += _prata(E, pid, -q) + _caixa_de(E, est, q); L.append(f'Largam-no do lado de fora, com {q} de prata a menos.' if q else 'Largam-no do lado de fora.')
    _ap(E, 'viagem', ef, pid, 'o que a luta deixou'); return L


def liberta(E, k, por):
    """alguém tira k da mão de quem o prendeu: o favor, e o número da argola de quem soltou some"""
    c = _cativo(E, k); lv = estado.da_etapa('lacos_var'); ef = _lembra(E, k, por, 'me tirou da mão de quem me prendeu', 4); ef += lv.grato_ef(E, k, 3, 'foi me buscar', ef) if lv else []
    s = _m(E, por, 'sinal_pele') or {}
    if s.get('grilhao') and not s['grilhao'].get('solto'): ef.append(_poe(por, 'sinal_pele', dict(s, grilhao=dict(s['grilhao'], solto=True))))
    ef.append(_poe(k, 'cativo', None)); ef += _fora_da_lista(E, k); _ap(E, 'variedade', ef, k, f"{_nm(E, por)} tira {_nm(E, k)} da mão de quem o prendeu", c['onde'])
    return [f"{_nm(E, k)} está livre, e vai lembrar."]


# ---------- ao contrário: quem fica na mão dele ----------
def leva_preso(E, pid, k):
    x = _oc(E).get('tramas/rendidos') or {}; CF = __import__('cena_fala'); DF = __import__('desafeto'); q = CF.destino_de(E, k); caixa_ = q == 'caixa'      # (área 11) um corpo, um destino
    if q == 'preso' and (_cativo(E, k) or {}).get('meu') and _cativo(E, k)['de'] == pid: sys.exit(f'{_nm(E, k)} já está pres{CF._oa(E, k)} com você. Nada mudou.')
    if k not in (x.get('pids') or []) or x.get('dia', 0) < _d(E) - 1 or q not in ('mao', 'caixa'): sys.exit(f'{_nm(E, k)} não está rendid{CF._oa(E, k)} na sua mão. Nada mudou.')
    c = dict(por='casa', de=pid, onde=_p(E, pid)['lugar'], d=_d(E), disse=True, preco=max(Q.PRECO['minimo'], 7 * _diaria(E, k)), pago=0, olhou=0, vigia=3, meu=True)
    _ap(E, 'viagem', [_poe(k, 'cativo', c), *CF.fecha_ef(E, k, 'vai preso com você'), *DF.preso_ef(E, pid, k)] + _lembra(E, k, pid, 'me levou preso, e não me matou', 1), pid, f"{_nm(E, pid)} leva {_nm(E, k)} preso")
    return f"{_nm(E, k)} vai com você, de mãos atadas: come 1 por dia. `entrega {k} casa` (a família paga até {c['preco']}) · `entrega {k} solta`. Mais de 14 dias, e o senhor do lugar pergunta." + (f' Solt{CF._oa(E, k)}, devolvid{CF._oa(E, k)} ou fugid{CF._oa(E, k)}, ainda pode voltar a caçar você.' if (_m(E, k, 'desafeto') or {}).get('fim') == DF.NA_MAO else '') + (' O pedido da caixa se fechou.' if caixa_ else '')
def _livre_ef(E, pid, k, de_graca=False): return __import__('desafeto').solto_ef(E, pid, k, de_graca)      # (área 11) o desafeto que sai da mão dele segue o caminho que tinha
def _meus(E, pid): return [k for k, p in sorted(E['gente'].items()) if _vivo(E, k) and (_cativo(E, k) or {}).get('meu') and _cativo(E, k)['de'] == pid]
def _meu_vira(E, pid, k):
    c = _cativo(E, k); d = _d(E); p = _p(E, pid); ef = []
    if p['lugar'] != c['onde'] and not estado.fora(E, pid): ef.append(_poe(k, 'cativo', dict(c, onde=p['lugar'])))
    if (p.get('carga') or {}).get('comida', 0) >= 1: ef.append(['pessoa', pid, 'carga.comida', 'soma', -1])
    elif p['moedas'] >= 1: ef += _prata(E, pid, -1) + _caixa_de(E, p['lugar'], 1)
    else: e2, t2 = _livre_ef(E, pid, k); _ap(E, 'variedade', [_poe(k, 'cativo', None)] + e2, k, f"{_nm(E, k)} some na noite: não havia o que lhe dar"); _nota(E, f"{_nm(E, k)} sumiu na noite: não havia o que lhe dar de comer.{t2}"); return
    if d - c['d'] == 14:
        v = estado.da_etapa('reinos_vida'); ef += v.procura(E, pid, TERRA, 1, 'guardou um rendido em casa') if v and hasattr(v, 'procura') else []; _nota(E, f"Há 14 dias {_nm(E, k)} está pres{'a' if __import__('gente')._dela(E['gente'][k]) else 'o'} em casa de particular, e a lei perguntou.")
    _ap(E, 'variedade', ef, pid, f"{_nm(E, k)} come da mão de quem o prendeu")
    if d - c['d'] >= Q.FREIO['dias']: e2, t2 = _livre_ef(E, pid, k); _ap(E, 'variedade', [_poe(k, 'cativo', None)] + e2, k, f"{_nm(E, k)} foge"); _nota(E, f'{_nm(E, k)} fugiu esta noite.{t2}')
def _c_entrega(E, pid, a):
    if len(a) < 2: sys.exit('`entrega PESSOA casa|solta`, ou `entrega PESSOA ITEM` (a peça da desforra). Nada mudou.')
    k = _acha(E, a[0]); x = _m(E, pid, 'desforra')
    if x and x['a'] == k and a[1] in E['itens']['itens']:
        if __import__('cena_fala').destino_de(E, k) in ('caixa', 'preso', 'morto'): sys.exit(f'o destino de {_nm(E, k)} se decide por outra porta (a caixa, ou `entrega {k} casa|solta`). Nada mudou.')
        it = E['itens']['itens'][a[1]]
        if it.get('dono') != pid or it.get('tipo') not in ('arma', 'armadura', 'escudo') or it.get('feito_por') != pid: sys.exit('a palavra foi uma peça da sua mão. Nada mudou.')
        lv = estado.da_etapa('lacos_var'); m = _m(E, k, 'desafeto'); ef = [['item', a[1], 'dono', 'poe', k], _poe(pid, 'desforra', None)] + (lv.porta_ef(E, k, 'cansou') if lv else []) + ([_poe(k, 'desafeto', dict(m, fim='desistiu'))] if isinstance(m, dict) and not m.get('fim') else [])
        _ap(E, 'viagem', ef, pid, f"{_nm(E, pid)} entrega a {_nm(E, k)} a peça da desforra"); return f"{_nm(E, k)} fica com {it['nome']}. A conta entre os dois fechou."
    c = _cativo(E, k)
    if not c or not c.get('meu') or c['de'] != pid: sys.exit(f'{_nm(E, k)} não está pres{'a' if __import__('gente')._dela(E['gente'].get(k) or {}) else 'o'} com você. Nada mudou.')
    e2, t2 = _livre_ef(E, pid, k, a[1] == 'solta')
    if a[1] == 'solta': _ap(E, 'viagem', [_poe(k, 'cativo', None)] + e2 + _lembra(E, k, pid, 'me soltou sem cobrar', 3), pid, f"{_nm(E, pid)} solta {_nm(E, k)}"); return f'{_nm(E, k)} esfrega os pulsos, e vai. Sem cobrar: isso vai junto.{t2}'
    if a[1] != 'casa': sys.exit(f'"{a[1]}": é `casa` ou `solta`. Nada mudou.')
    q = max([x for x in _sangue(E, k) if x != pid and _p(E, x)['moedas'] > Q.CARTA['fica']], key=lambda x: (_p(E, x)['moedas'], x), default=None); ps = q or k; n = min(c['preco'], max(0, _p(E, ps)['moedas'] - Q.CARTA['fica']))
    _ap(E, 'viagem', [_poe(k, 'cativo', None)] + e2 + _prata(E, ps, -n) + _prata(E, pid, n) + _lembra(E, k, pid, 'me vendeu de volta à minha casa', -2), pid, f"{_nm(E, pid)} devolve {_nm(E, k)} à casa de onde veio por {n} de prata")
    return (f"{_nm(E, ps)} paga {n} de prata." if n else f'Ninguém tinha com que pagar: {_nm(E, k)} vai de graça.') + t2


# ---------- a arma que ele fez, na estrada ----------
@G.em('luta.cenario', ordem=60)
def _arma_na_mao(E, S, C):
    if not G.vale(E): return
    pid = _eu(E); v = _m(E, pid, 'viagem') if pid else None; x = _m(E, pid, 'queda_luta') if pid else None
    est = v.get('estrada') if isinstance(v, dict) and (v.get('encontro') or {}).get('tipo') == 'bando' and not (v.get('encontro') or {}).get('desafeto') else x['onde'] if x and x['k'] == 'pouso' else None
    r = (_oc(E).get('tramas/armou') or {}).get(est) if est else None
    if not r or not r.get('n'): return
    import pessoas, tabelas as T; S['q_est'] = est; n = r['n']; fio = r.get('fio', 0)
    for f in S['L']:
        if not n: break
        if f['lado'] != 'B' or f.get('bicho') or f.get('id') or not f.get('arma') or f['arma'].get('distancia') or f['arma'].get('cat') is None: continue
        w = f['arma']; it = S['itens'].get(w['item']) if isinstance(w['item'], (str, int)) else w['item']
        if not isinstance(it, dict) or not it.get('familia'): continue
        novo = min(max(it['cat'], 2), it['cat'] + 1); salto = T.BON[novo] - T.BON[it['cat']]
        w.update(cat=novo, acerto=w['acerto'] + salto, aparo=w['aparo'] + salto, mult=w['mult'] * T.MULT[novo] / T.MULT[it['cat']], nome=w['nome'] + ' (esse martelado é seu)'); it['cat'] = novo; f['q_arma'] = it['familia']; n -= 1
        if fio: f['q_fio'] = True; fio -= 1


# ==================== a luta: a sequela, o arrimo, a argola ====================
@G.em('ficha.gente')
def _na_ficha(E, p, F):
    if not G.vale(E): return
    m = p.get('marca') or {}; s = m.get('sequela') or {}
    if s:
        F['seq_q'] = {k: bool(v.get('arrimo')) for k, v in s.items() if v}
        if F['seq_q'].get('tronco') is False: F['fol_menos'] = (F.get('fol_menos') or 0) + 2
    g = (m.get('sinal_pele') or {}).get('grilhao')
    if g and not g.get('solto'): F['gri_q'] = g.get('por') or 'bando'
def range_(E, p): return -3 if G.vale(E) and (((p.get('marca') or {}).get('sequela') or {}).get('pernas') or {}).get('arrimo') else 0      # (manha.py chama) o andar escondido de quem usa a perna de mola
@G.em('luta.abre')
def _abre(S):
    for f in S['L']:
        if (f.get('seq_q') or {}).get('cabeça') is False: f['ini_mod'] = f.get('ini_mod', 0) - 2
@G.em('luta.fixo')
def _fixo(S, f, qual, w=None, alvo=None):
    s = f.get('seq_q')
    if s: return -1 if qual == 'acerto' and s.get('braços') is False or qual == 'defesa' and s.get('pernas') is False or qual == 'acerto' and s.get('cabeça') is False and S.get('r', 0) <= Q.ZONZO else (Q.MARCA_N['grilhao'] if qual == 'coragem' and f.get('gri_q') and S.get('r') == 1 and _mesmo(S, f) else 0)
    return Q.MARCA_N['grilhao'] if f.get('gri_q') and qual == 'coragem' and S.get('r') == 1 and _mesmo(S, f) else 0
_MESMO = {'bando': 'salteador', 'casa': 'soldado', 'culto': 'encapuzado', 'dono': 'salteador'}
def _mesmo(S, f): return any(e['lado'] != f['lado'] and e['nome'].lower().startswith(_MESMO.get(f['gri_q'], '?')) for e in S['L'])
@G.em('luta.golpeou', ordem=70)
def _golpe(S, a, e, w, dano, parte):
    import luta, tabelas as T
    s = e.get('seq_q')
    if s:
        if s.get('braços') and e['sem_arma'] and parte == 'braços': e['sem_arma'] = False; e['fol'] = max(0, e['fol'] - 1); luta.diz(S, f"    a luva de aro segura a arma na mão de {e['nome']}")
        if s.get('pernas') and e['chao'] and parte == 'pernas' and not e.get('q_mola'): e['chao'] = False; e['q_mola'] = True; e['fol'] = max(0, e['fol'] - Q.MOLA); luta.diz(S, f"    a mola da perna de {e['nome']} segura: fica de pé")
        if s.get('tronco') and parte == 'tronco' and not e.get('q_cinta') and e['feridas'] and list(e['feridas'][-1]) == ['tronco', True]:
            e['feridas'][-1] = ['tronco', False]; e['q_cinta'] = True; e['fol'] = min(e['folmax'], e['fol'] + abs(T.FERIDAS['tronco'][1]) - abs(T.FERIDAS['tronco'][0])); luta.diz(S, f"    a cinta de lâminas de {e['nome']} segura: a ferida é leve")
    if a.get('q_fio') and w is a.get('arma'): a['q_fio'] = False; a['q_quebrou'] = True; a['arma'] = a['punho']; luta.diz(S, f"    a arma de {a['nome']} parte pelo meio, por dentro: o fio era torto")
@G.em('luta.firmeza')
def _firme(S, e, k=None, fam=None): return 8 if (e.get('seq_q') or {}).get('cabeça') and k and (str(k).startswith(('medo', 'silêncio', 'silencio', 'grito', 'canto', 'pavor')) or fam == 'medo') else 0
@G.em('luta.feitico')
def _raio(dano, S, a, e, k, elemento=None): return dano * 1.1 if elemento == 'raio' and (e.get('seq_q') or {}).get('cabeça') else dano
@G.em('luta.linha')
def _linha(S, f):
    L = [f"{Q.SEQUELA[k]['arrimo'] if v else Q.SEQUELA[k]['nome']}" for k, v in (f.get('seq_q') or {}).items()]; return L
def _captor_da_luta(S): return next((k for k, n in (('bando', 'salteador'), ('casa', 'soldado'), ('culto', 'encapuzado')) if any(f['lado'] == 'B' and f['nome'].lower().startswith(n) for f in S['L'])), None)
@G.em('luta.lugar', ordem=60)
def _dizem(S):
    if S.get('r', 0) > 1: return []
    k = _captor_da_luta(S); me = next((f for f in S['L'] if f.get('controla')), None)
    return [f'Dizem deles: "{Q.PRENDE[k]["dizem"]}"'] if k and me and (me.get('atributos') or {}).get('Astúcia', 0) >= 60 else []
@G.em('luta.opcoes', ordem=60)
def _se_render(S, f):
    k = _captor_da_luta(S)
    return [dict(k='render_oficio', nome='Render-se dizendo o ofício', ordem='render dizendo o ofício', faz='rende-se já, e eles sabem que é gente de ofício: guardam em vez de só roubar', preco='a luta', pode=True, porque='')] if k and f.get('controla') and S.get('fim') is None and k == 'bando' else []
@G.em('luta.ordem', ordem=60)
def _ordem(S, f, txt):
    t = txt.lower().strip()
    if not t.startswith('render dizendo'): return None
    S['disse_oficio'] = True; f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = dict(acao='render'); return f"{f['nome']} se rende, e diz o ofício"


# ==================== 7.3 A CELA ====================
def _dias_da_pena(E, r, g):
    if r == TERRA: return Q.CELA_DIAS[g]
    try: return __import__('tabelas_reinos_vida').DETIDO['dias'][g]
    except ImportError: return Q.CELA_DIAS[g]
def _reino(E, onde): r = estado.da_etapa('reinos'); return r.reino_de(E, onde) if r else TERRA
def prende(E, pid, onde, g, por):
    """a lei manda prender: os EFEITOS (quem chama os aplica). Grau 1 não é cela. O fiador entra no lugar de quem ele garantiu; a terceira queda grave vira dívida"""
    if not G.vale(E): return []
    g = max(1, min(3, int(g))); d = _d(E); r = _reino(E, onde)
    if g == 1: return [_poe(pid, 'detido', dict(r=r, onde=onde, ate=d + 3, por=por, g=1, desde=d))]
    fi = next(((i, n) for i, n in sorted((_m(E, pid, 'nos') or {}).items()) if n.get('tipo') == 'fianca' and d - n['desde'] < Q.FIADOR['dias'] and _vivo(E, n['de'])), None)
    if fi and not _cela(E, fi[1]['de']) and not _cativo(E, fi[1]['de']):
        q = fi[1]['de']; nos = {k: v for k, v in _m(E, pid, 'nos').items() if k != fi[0]}; ef = [_poe(q, 'detido', dict(r=r, onde=onde, ate=d + _dias_da_pena(E, r, g), por=por, g=g, desde=d, com=None, viu=[])), _poe(pid, 'nos', nos or None)]
        _nota(E, f"{_nm(E, q)} respondeu por {_nm(E, pid)}, e é {_nm(E, q)} quem entra na cela."); return ef + _farpa(E, q, 'palavra', 5, ef)
    if len([k for k in graves(E, pid) if k != 'cela']) >= Q.FREIO['graves'] or _cativo(E, pid):
        l = E['lugares'].get(onde) or {}; q = next((k for k, p in sorted(E['gente'].items()) if _vivo(E, k) and p['lugar'] == onde and p.get('papel') in ('senhor', 'nobre', 'capitão', 'guarda', 'ancião') and k != pid), None)
        if q: _nota(E, f"A pena de {_nm(E, pid)} vira multa, em papel: já caiu demais."); return _multa(E, pid, q)
    com = _companhia(E, pid, onde); x = dict(r=r, onde=onde, ate=d + _dias_da_pena(E, r, g), por=por, g=g, desde=d, com=com, viu=[], olhou=0, falou=0)
    return [_poe(pid, 'detido', x)] + (_hist_ef(E, com[1], conta=com[0]) if com[1] and not _hist(E, com[1]).get('conta') else [])

def _multa(E, pid, q):
    """os efeitos da queda que virou papel: soma à dívida aberta com o mesmo credor (a que não tem penhor nem linha própria); sem ela, dívida nova"""
    nos = copy.deepcopy(_m(E, pid, 'nos') or {}); i = next((i for i, n in _nos(E, pid, nos).items() if n.get('de') == q and _devido(n) and not n.get('penhor') and not n.get('linha')), None)
    if not i: return no_ef(E, pid, 'multa', q, Q.FREIO['multa'], 28)[0]
    nos[i].update(valor=nos[i]['valor'] + Q.FREIO['multa'], vence=max(nos[i]['vence'], _d(E) + 28)); return [_poe(pid, 'nos', nos)]


def cepo(E, pid, lid):
    """(sombra.cepo chama) o terceiro cepo na mesma vila em 364 dias já vem como cela, grau 2: devolve o texto, ou None (e anota)"""
    if not G.vale(E): return None
    d = _d(E); H = [x for x in _hist(E, pid).get('cepos') or [] if d - x[0] < Q.CEPOS['dias']]; n = sum(1 for x in H if x[1] == lid)
    ef = _hist_ef(E, pid, cepos=H[-8:] + [[d, lid]])
    if n < Q.CEPOS['vezes'] - 1: _ap(E, 'habilidade', ef, pid, f"{_nm(E, pid)} no cepo: a vila conta", lid); return None
    _ap(E, 'habilidade', ef + [_poe(pid, 'preso', None)] + prende(E, pid, lid, 2, 'furto'), pid, f"o terceiro cepo {estado.em(E, lid)}: agora é cela", lid)
    return '\n'.join([f'É a terceira vez no cepo {estado.de(E, lid)}: a guarda nem olha para a praça.'] + _cela_diz(E, pid))


def _companhia(E, pid, onde):
    """(K, PID ou None): se há gente do mundo presa ali, é ela, com a história que ela já tem, ou a que lhe serve; senão a história sai da sorte fixa, e a pessoa nasce no primeiro dia. A mesma pessoa conta sempre a mesma; história nova, gente nova"""
    usou = _hist(E, pid).get('comp') or []
    def pode(c): return not (c == 'velho' and not any('Charneca' in str(v.get('t', '')) for v in (_m(E, pid, 'caderno') or {}).values() if v)) and not (c == 'calada' and ('calada' in usou or not any(x.startswith('caso/') and v for x, v in (_m(E, pid, 'caderno') or {}).items())))
    ks = [c for c in Q.COMPANHIA if pode(c) and c not in usou] or [c for c in Q.COMPANHIA if pode(c)]
    for k, p in sorted(E['gente'].items()):
        if k == pid or not _vivo(E, k) or (_cela(E, k) or {}).get('onde') != onde: continue
        s = _historia(E, k)
        if s and (s != 'calada' or 'calada' not in usou): return [s, k]      # quem não disse o nome só abre a porta uma vez
        if not s: return [next((c for c in ks if Q.COMPANHIA[c]['papel'] == p.get('papel')), None) or estado.sorte_fixa(E, f'quedas|cela|{pid}|{k}').choice(ks), k]
    return [estado.sorte_fixa(E, f'quedas|cela|{pid}|{_d(E)}').choice(ks), None]
def _historia(E, k): return _hist(E, k).get('conta') or (_m(E, k, 'detido') or {}).get('comp')      # a história da cela fica com a pessoa, presa ou solta


def _nasce_preso(E, pid, x):
    """quem divide a cela ganha nome: na virada do primeiro dia, ou na primeira conversa. Nunca ao ver a tela, nem num comando recusado"""
    import nomes, pessoas, talento, vila_teste
    k = x['com'][0]; r = Q.COMPANHIA[k]; rs = estado.sorte(E, f'quedas|preso|{pid}'); nome = nomes.Nomes(rs, usados=[g['nome'] for g in E['gente'].values()]).gente('humano'); q = 'preso_' + nomes._sem_acento(nome.split()[0].lower())
    while q in E['gente']: q += '_'
    nv = rs.randint(8, 18); ma = {'cura': 6} if k == 'barbeiro' else {'espada': 4} if k == 'desertor' else {}
    reg = talento.nasce(E, q, dict(nome=nome, nivel=nv, atributos=pessoas.padrao(nome, nv, molde='guerreiro')['atributos'], lugar=x['onde'], grau_oficio='oficial', maestria=ma, treino=vila_teste.treino_da_mao(ma), moedas=0, papel='curandeiro' if k == 'barbeiro' else 'guarda' if k == 'desertor' else 'ladino' if k == 'selador' else 'lavrador',
        idade=rs.randint(25, 60), sobre=r['nome'], marca=dict(detido=dict(r=x['r'], onde=x['onde'], ate=x['ate'] + 28, por='uma história comprida', g=2, desde=_d(E), com=None, viu=[], comp=k), quedas=dict(conta=k))))
    _ap(E, 'mestre', [['pessoa', 'nasce', q, reg], _poe(pid, 'detido', dict(x, com=[k, q]))], None, f"há mais alguém na cela {estado.de(E, x['onde'])}: {nome}", x['onde']); return q


def _oferta(E, pid, x):
    ks = ['cumpre', 'fiador', 'obra', 'ferro', 'troca', 'nomeia'] if x['r'] == TERRA else ['cumpre'] + [k for k in Q.CELA_REINO.get(x['r'], ()) if k != 'cumpre']
    return [k for k in ks if (not Q.CELA[k][2] or x['g'] >= 3) and (k != 'nomeia' or _crimes(E, pid)) and (k != 'obra' or _mao(_p(E, pid)) >= 1)]
def _crimes(E, pid):
    """de quem ele conhece um crime ou um segredo (o caderno, capítulo seg)"""
    al = estado.da_etapa('alma'); out = []
    for k, p in sorted(E['gente'].items()):
        if k == pid or p.get('estado') != 'vivo' or p.get('jogador'): continue
        if _sabe(E, pid, 'seg/' + k): out.append(k); continue
        s = (al.de(E, k).get('segredo') if al and pid in al._sabem(p) else None) or {}      # a alma inteira só de quem ele sabe: cada leitura percorre toda a gente
        if s.get('k') and pid in (s.get('sabe') or []): out.append(k)
    return out
def _cd_cela(E, pid, x, atr='Agilidade'):
    F = Q.FUGA_CELA; g = any(it.get('tipo') == 'gazua' for _, it in _itens(E, pid)); return F['cd'] + (E['lugares'].get(x['onde']) or {}).get('guarda', 0) // F['guarda'] - F['olhou'] * x.get('olhou', 0) + (F['forca'] if atr == 'Força' else 0) - (F['gazua'] if g else 0)
def _cela_diz(E, pid):
    x = _cela(E, pid); d = _d(E); L = [f"**Na cela** {estado.de(E, x['onde'])}, por {x['por']}: até o Dia {x['ate']} ({estado.tantos(max(0, x['ate'] - d), 'dia')})."]
    L.append('A oferta do senhor: ' + ' · '.join(f"`{k}` {Q.CELA[k][0]} (fica: {Q.CELA[k][1]})" for k in _oferta(E, pid, x)) + '.')
    c = x.get('com')
    if c: r = Q.COMPANHIA[c[0]]; L.append(f"Divide a cela com {_nm(E, c[1]) if c[1] else 'alguém'}: {r['nome']}. Pede: {r['pede']}." + (f" Dá: {r['da']}." if x.get('falou', 0) >= r['abre'] else ' Falar: `cela conversa`.') + ' O que não conta: ?')
    t = x.get('tentou'); L.append('A fuga' + (f" (só no Dia {t + Q.FUGA_CELA['dias']})" if t and d - t < Q.FUGA_CELA['dias'] else '') + ': ' + ' · '.join(f"{a} contra {_cd_cela(E, pid, x, a)} ({round(100 * _chance(E, pid, a, _cd_cela(E, pid, x, a)))}%)" for a in ('Agilidade', 'Astúcia', 'Força')) + '. `cela foge ATRIBUTO` · `cela olha` · `cela espera N`')
    if _senhor(E, x['onde']): n = _p(E, pid).get('moedas') or 0; L.append('Quem foge deixa na portaria as peças' + (f' e {n} de prata' if n else '') + ', e fica na lista dos procurados. Cumprir a pena ali, um dia, devolve tudo.')
    o = x.get('oferta')
    if o: L.append({'credor': f"{_nm(E, o['quem'])} paga a fiança de {o.get('n')} e soma ao que você deve: `cela aceita`", 'fregues': f"{_nm(E, o['quem'])} espera a resposta: `cela verdade` ou `cela desculpa`"}[o['k']])
    L += V.diz_atravessa(E, pid) if (V := estado.da_etapa('vestes')) is not None else []      # (variedade) a veste que atravessa parede
    return L


def _solta_cela(E, pid, como, limpo=True, extra=()):
    x = _cela(E, pid); p = E['gente'][pid]; ef = [_poe(pid, 'detido', None)] + list(extra); v = estado.da_etapa('reinos_vida'); R = estado.da_etapa('reinos')
    pr = _m(E, pid, 'procurado') or {}
    if limpo and x['r'] in pr: ef.append(_poe(pid, 'procurado', {k: y for k, y in pr.items() if k != x['r']} or None))
    if limpo and x['g'] >= 3 and R and x['r'] in R.IDS and v and hasattr(v, 'expulsa') and not v.cidadao(E, pid, x['r']): ef += v.expulsa(E, pid, x['r']); como += ' O reino o expulsa por um ano.'
    if limpo and (w := _m(E, pid, 'portaria')) and w.get('onde') == x['onde']: e2, _ = _portaria_volta(E, pid, w); ef += e2
    if (k := (x.get('com') or [None])[0]): ef += _hist_ef(E, pid, comp=((_hist(E, pid).get('comp') or []) + [k])[-6:])
    e2, fora = ([], '') if any(y[:3] == ['pessoa', pid, 'marca.degredo'] for y in ef) else _porta_do_degredo(E, pid, x['onde'], limpo)      # a troca abre degredo novo, com os sete dias dela
    _ap(E, 'reino', ef + e2, pid, f"{p['nome']} sai da cela {estado.de(E, x['onde'])}: {como}{fora}", x['onde']); return [f"{p['nome']} está solto {estado.em(E, _p(E, pid)['lugar'] if fora else x['onde'])}: {como}{fora}"]
def _portaria_volta(E, pid, w):
    ef = [_poe(pid, 'portaria', None)]; g = w.get('com')
    for i in w.get('itens') or []:
        it = E['itens']['itens'].get(i)
        if it and it.get('dono') == g: ef.append(['item', i, 'dono', 'poe', pid])
    n = min(w.get('prata', 0), int((E['lugares'][w['onde']].get('estoque') or {}).get('prata', 0))); return ef + _prata(E, pid, n) + _caixa_de(E, w['onde'], -n), n


def _cela_vira(E, pid):
    x = copy.deepcopy(_cela(E, pid)); d = _d(E); p = E['gente'][pid]; eu = p.get('jogador')
    if d >= x['ate']: L = _solta_cela(E, pid, 'os dias acabaram.'); eu and _nota(E, L[0]); return
    if not eu: return
    if x.get('com') and not x['com'][1]: _nasce_preso(E, pid, x); x = copy.deepcopy(_cela(E, pid))
    ef = []; c = x.get('com') or [None, None]
    if c[0] == 'barbeiro' and p['feridas'] and x.get('falou', 0) >= 1: ef.append(_poe(pid, 'tratado_dia', d))
    if c[0] == 'barbeiro' and d - x['desde'] >= Q.BARBEIRO_DIAS - (x['g'] == 2): ef += _aprende(E, pid, *Q.COMPANHIA['barbeiro']['pag'])
    g = next((k for k, q in sorted(E['gente'].items()) if _vivo(E, k) and q['lugar'] == x['onde'] and q.get('papel') == 'guarda' and _afeto(E, k, pid)[1] >= Q.PORTARIA['rancor']), None)
    if g and p['moedas'] and estado.sorte(E, f'quedas|portaria|{pid}').randrange(Q.PORTARIA['sorte'][1]) < Q.PORTARIA['sorte'][0]: n = min(Q.PORTARIA['leva'], p['moedas']); ef += _prata(E, pid, -n) + _prata(E, g, n); _nota(E, f'Na portaria, faltam {n} de prata.')
    if c[0] == 'calada' and x['ate'] - d <= 1 and not x.get('porta'): x['porta'] = True; x['ate'] = d; ef += _hist_ef(E, pid, comp=((_hist(E, pid).get('comp') or []) + ['calada'])[-6:]); _nota(E, 'De manhã a porta está aberta, e quem não disse o nome já não está. Ninguém explica.')
    if (d - x['desde']) % Q.VISITA['cada'] == 0: x, e2, t = _visita(E, pid, x, ef); ef += e2; _nota(E, t)
    if x != _cela(E, pid): ef.append(_poe(pid, 'detido', x))
    _ap(E, 'variedade', ef, pid, f"{p['nome']} na cela: o dia passa", x['onde'])


# ---------- a visita ----------
def _visita(E, pid, x, ja=()):
    """uma visita: a primeira linha que serve e ainda não veio. Devolve (o registro mudado, os efeitos, a frase)"""
    import regiao; onde = x['onde']; viu = x.get('viu') or []; perto = regiao.saltos(E, onde) if regiao.tem(E) else {onde: 0}; d = _d(E); T_ = Q.VISITA_DIZ; lv = estado.da_etapa('lacos_var')
    vem = lambda k: k not in viu and _vivo(E, k) and not _p(E, k).get('jogador') and _p(E, k).get('papel') != 'criança' and perto.get(_p(E, k).get('lugar'), 99) <= 2 and not estado.fora(E, k) and not _cela(E, k)
    x = dict(x); x.pop('oferta', None)
    def fim(k, ef, t): x['viu'] = viu + ([k] if k else []); return x, ef + (lv.visto_ef(E, k, list(ja) + ef) if lv and k else []), t
    k = next((k for k in _sangue(E, pid) if vem(k) and _afeto(E, k, pid)[1] < 30), None)
    if k: return fim(k, [['ferida', pid, 'repousa', 1]] if _p(E, pid)['feridas'] else [], T_['sangue'].format(n=_nm(E, k)) + (' Hoje a ferida repousa em dobro.' if _p(E, pid)['feridas'] else ''))
    L = [k for k in sorted(E['gente']) if vem(k)]; k = next((k for k in sorted(L, key=lambda k: -_afeto(E, k, pid)[0]) if _afeto(E, k, pid)[0] >= Q.VISITA['grato'] or lv and (lv.vinc(E, k)['grato'] or {}).get('n')), None)
    if k:
        m = _m(E, pid); ef = []; t = ''; a = m.get('oficina_paga'); of = m.get('oficina_propria')
        v = estado.da_etapa('oficina_viva') if estado.G.vale(E) else None; n = v.semana(E, pid) if v else Q.VISITA['oficina']      # (variedade) a semana da casa que cresceu
        if of and isinstance(a, int) and a <= d + 3 and _p(E, k)['moedas'] >= n: ef += _prata(E, k, -n) + _caixa_de(E, of, n) + [_poe(pid, 'oficina_paga', a + 7)]; t = ' Pagou a semana da oficina.'
        elif _p(E, pid)['feridas']: ef.append(_poe(pid, 'tratado_dia', d)); t = ' Trouxe pano limpo e tratou a ferida.'
        else: t = ' Leva o recado que você quiser.'
        return fim(k, ef, T_['grato'].format(n=_nm(E, k), x=t))
    n = Q.NO['fianca_grau'] * x['g']; k = next((q['de'] for _, q in sorted((_m(E, pid, 'nos') or {}).items()) if q.get('terra') and _devido(q) and vem(q['de']) and _p(E, q['de'])['moedas'] >= n), None)
    if k: x['oferta'] = dict(k='credor', quem=k, n=n); return fim(k, [], T_['credor'].format(n=_nm(E, k), v=n))
    k = next((q['de'] for q in (_m(E, pid, 'encomendas') or {}).get('L') or [] if q.get('de') and vem(q['de']) and isinstance(q.get('ate'), int)), None)
    if k: x['oferta'] = dict(k='fregues', quem=k); return fim(k, [], T_['fregues'].format(n=_nm(E, k), v=Q.VISITA['prazo']))
    k = next((k for k in L if _afeto(E, k, pid)[1] >= Q.VISITA['rancor']), None)
    if k: return fim(k, [], T_['rival'].format(n=_nm(E, k)))
    return fim(None, [], T_['ninguem'])


def _c_cela(E, pid, a):
    x = _cela(E, pid)
    if not x: sys.exit(f'{_nm(E, pid)} não está na cela. Nada mudou.')
    if not a: return '\n'.join(_cela_diz(E, pid))
    v = a[0].lower(); d = _d(E); p = E['gente'][pid]; lid = x['onde']; x = copy.deepcopy(x); L = []
    def grava(ef=(), t=''): _ap(E, 'reino', [_poe(pid, 'detido', x)] + list(ef), pid, t or f"{p['nome']} na cela {estado.de(E, lid)}", lid)
    def anda(n, pes=0):
        for _ in range(n):
            _passa(E, pid, M.BLOCOS_DIA, f"{p['nome']} na cela", pesado=pes)
            if not _vivo(E, pid) or not _cela(E, pid): break
        return _cela_diz(E, pid)[:1] if _vivo(E, pid) and _cela(E, pid) else [f"{p['nome']} está fora da cela ({estado.quando(E)})."]
    if v in Q.CELA and v not in _oferta(E, pid, x): sys.exit(f'isso não está na oferta ({", ".join(_oferta(E, pid, x))}). Nada mudou.')
    if v == 'cumpre': return '\n'.join(anda(max(1, x['ate'] - d)))
    if v == 'espera': return '\n'.join(anda(min(_num(a[1] if len(a) > 1 else '1', 'dias'), max(1, x['ate'] - d))))
    if v == 'fiador':
        if len(a) < 2: sys.exit('quem? `cela fiador PESSOA`. Nada mudou.')
        k = _acha(E, a[1]); af, rc = _afeto(E, k, pid)
        if k == pid or _p(E, k).get('papel') == 'criança' or estado.fora(E, k): sys.exit('essa pessoa não pode responder por ninguém. Nada mudou.')
        if not (_p(E, k).get('papel') in Q.FIADOR['cargos'] or _p(E, k)['moedas'] >= Q.FIADOR['prata']): sys.exit(f"o senhor não aceita {_nm(E, k)}: não tem cargo nem {Q.FIADOR['prata']} de prata. Nada mudou.")
        if af < Q.FIADOR['afeto'] and not _laco(E, k, pid): sys.exit(f'{_nm(E, k)} mandou dizer que não. Nada mudou.')
        ef, _ = no_ef(E, pid, 'fianca', k, 0, Q.FIADOR['dias']); return '\n'.join(_solta_cela(E, pid, f'{_nm(E, k)} respondeu por ele.', extra=ef) + [f"Se você for preso de novo antes do Dia {d + Q.FIADOR['dias']}, é {_nm(E, k)} quem entra."])
    if v == 'obra':
        k = (a[1].lower() if len(a) > 1 else 'comum'); o = Q.OBRA_CELA.get(k) or sys.exit(f'a peça é comum ou incomum (veio "{k}"). Nada mudou.')
        if _mao(p) < o['mao']: sys.exit(f"a Incomum pede mão de forja {o['mao']}. Nada mudou.")
        bem = 'metal:1' if k == 'incomum' else 'metal:0'
        if estado.livre(E, lid).get(bem, 0) < o['metal']: sys.exit('a guarda não tem metal para dar. Nada mudou.')
        x['ate'] -= o['abate']; x['obras'] = x.get('obras', 0) + 1; ef = [['estoque', lid, bem, 'soma', -o['metal']], ['pessoa', pid, 'treino.forja', 'soma', 3 * o['dias']]]
        grava(ef, f"{p['nome']} forja para a guarda {estado.de(E, lid)}"); return '\n'.join([f"A peça fica com a guarda, e {o['abate']} dias caem da pena."] + anda(o['dias'], 3))
    if v == 'ferro':
        s = dict(_m(E, pid, 'sinal_pele') or {}); s['ferro'] = dict(d=d, onde=lid); return '\n'.join(_solta_cela(E, pid, 'o ferro, a palma, e a porta aberta.', extra=[_poe(pid, 'sinal_pele', s)]))
    if v == 'troca':
        s = _senhor(E, lid); return '\n'.join(_solta_cela(E, pid, f"a pena virou degredo: {Q.BANE['troca']} dias fora, e {Q.BANE['sai']} para arrumar a casa.", extra=bane_ef(E, pid, lid, s, Q.BANE['troca'])) + ['Quem fica com a oficina? `tramas.py degredo guarda PESSOA fechada|aberta`'] * bool(_m(E, pid, 'oficina_propria')))
    if v == 'nomeia':
        cs = _crimes(E, pid); k = _acha(E, a[1]) if len(a) > 1 else sys.exit(f"quem? Você conhece o que esconde {', '.join(_nm(E, c) for c in cs)}. Nada mudou.")
        if k not in cs: sys.exit(f'de {_nm(E, k)} você não sabe nada que valha. Nada mudou.')
        n = max(0, x['ate'] - d); x['ate'] = d + math.ceil(n / 2); ef = prende(E, k, lid, 2, 'o que se soube dele') if not _cela(E, k) and not _cativo(E, k) else []
        for q in [k] + [q for q in _sangue(E, k) if q != pid and not _p(E, q).get('jogador')][:3]: ef += _farpa(E, q, 'sangue', 4, ef, k)
        grava(ef, f"{p['nome']} dá o nome de {_nm(E, k)}"); return '\n'.join([f'{_nm(E, k)} entra na manhã seguinte. Metade da sua pena caiu.'] + _cela_diz(E, pid)[:1])
    if v == 'aceita':
        o = x.get('oferta') or {}
        if o.get('k') != 'credor' or not _vivo(E, o['quem']) or _p(E, o['quem'])['moedas'] < o['n']: sys.exit('ninguém ofereceu a fiança. Nada mudou.')
        nos = copy.deepcopy(_m(E, pid, 'nos') or {}); i = next((i for i, n in sorted(nos.items()) if n.get('terra') and n['de'] == o['quem']), None)
        if i: nos[i]['valor'] += o['n']; ef = [_poe(pid, 'nos', nos)]
        else: ef = no_ef(E, pid, 'multa', o['quem'], o['n'], 91)[0]
        return '\n'.join(_solta_cela(E, pid, f"{_nm(E, o['quem'])} pagou {o['n']} de fiança.", extra=ef + _prata(E, o['quem'], -o['n']) + _caixa_de(E, lid, o['n'])) + [f"A sua dívida cresceu {o['n']}."])
    if v in ('verdade', 'desculpa'):
        o = x.get('oferta') or {}
        if o.get('k') != 'fregues': sys.exit('ninguém está esperando essa resposta. Nada mudou.')
        en = copy.deepcopy(_m(E, pid, 'encomendas') or {})
        for q in en.get('L') or []:
            if q.get('de') == o['quem'] and isinstance(q.get('ate'), int): q['ate'] += Q.VISITA['prazo']
        x.pop('oferta', None); ef = [_poe(pid, 'encomendas', en)]
        if v == 'desculpa': ef.append(_ocp(f"tramas/mentiu/{o['quem']}", d + Q.VISITA['prazo']))
        else: ef += _lembra(E, o['quem'], pid, 'disse-me a verdade, e estava preso', 1)
        grava(ef, f"{p['nome']} responde a {_nm(E, o['quem'])}"); return f"{_nm(E, o['quem'])} dá mais {Q.VISITA['prazo']} dias." + ('' if v == 'verdade' else ' Aceitou hoje.')
    if v == 'olha':
        if x.get('olhou', 0) >= 3: sys.exit('já sabe a ronda de cor. Nada mudou.')
        x['olhou'] = x.get('olhou', 0) + 1; grava(); return '\n'.join([f"A ronda, os passos, o ferrolho que range: a fuga fica {Q.FUGA_CELA['olhou']} mais fácil."] + anda(1))
    if v == 'conversa':
        c = x.get('com') or sys.exit('está só na cela. Nada mudou.')
        if not c[1]: _nasce_preso(E, pid, _cela(E, pid)); x = copy.deepcopy(_cela(E, pid)); c = x['com']
        r = Q.COMPANHIA[c[0]]; x['falou'] = n = x.get('falou', 0) + 1; ef = []; pi = (_segredo('NAO_CONTA').get(c[0]) or ('', ()))[1]
        if n <= len(pi): L.append(f'{_nm(E, c[1])} fala do tempo. Você repara: {pi[n - 1]}.')
        if n == r['abre']:
            L.append(f"{_nm(E, c[1])} dá o que tem: {r['da']}."); pg = r['pag'] if c[0] != 'barbeiro' else None
            if pg: ef += _aprende(E, pid, *pg)
            if c[0] == 'velho': ef += _aprende(E, pid, 'lugar/' + lid, f'O que o mais velho da cela conta {estado.de(E, lid)}: o muro do norte foi casa antes de ser muro.')
            if c[0] == 'desertor': ef.append(_poe(pid, 'patrulha', dict(ate=d + Q.PATRULHA_DIAS, onde=lid)))
            ef += _lembra(E, c[1], pid, 'dividiu a cela comigo', 2)
        grava(ef); return '\n'.join(L + anda(1))
    if v == 'foge':
        atr = ATR.get((a[1] if len(a) > 1 else 'agilidade').lower()) or sys.exit('foge-se com agilidade, astucia ou forca. Nada mudou.')
        if x.get('tentou') and d - x['tentou'] < Q.FUGA_CELA['dias']: sys.exit(f"uma vez por semana: a próxima, no Dia {x['tentou'] + Q.FUGA_CELA['dias']}. Nada mudou.")
        ok, t = _rola(E, 'fugir da cela', atr, _cd_cela(E, pid, x, atr), quem=pid); x['tentou'] = d; vd = estado.da_etapa('reinos_vida')
        if not ok: x['olhou'] = 0; grava((), f"{p['nome']} tenta sair da cela, e o pegam"); return '\n'.join([t, 'O ferrolho range, e a lanterna vem. Trocam a ronda: o que você sabia dela não vale mais.'] + anda(1))
        s = _senhor(E, lid); ef = []; its = [i for i, it in _itens(E, pid) if not estado._presa(E, it) and it.get('tipo') != 'gazua'] if s else []
        if s and (its or p['moedas']): ef += [['item', i, 'dono', 'poe', s] for i in its] + _prata(E, pid, -p['moedas']) + _caixa_de(E, lid, p['moedas']) + [_poe(pid, 'portaria', dict(onde=lid, com=s, itens=its, prata=p['moedas']))]
        grava((), t); ef += vd.procura(E, pid, x['r'], 2, 'fugiu da cela') if vd and hasattr(vd, 'procura') else []
        return '\n'.join([t] + _solta_cela(E, pid, 'saiu de noite, sem nada do que ficou na portaria. O nome entrou na lista.', limpo=False, extra=ef))
    sys.exit(f'`cela` não faz "{a[0]}" (faz: {", ".join(_oferta(E, pid, x))}, olha, conversa, foge, espera). Nada mudou.')
def _senhor(E, lid): return next((k for pa in ('senhor', 'nobre', 'capitão', 'ancião', 'guarda', 'sacerdote') for k, p in sorted(E['gente'].items()) if _vivo(E, k) and p['lugar'] == lid and p.get('papel') == pa and not p.get('jogador')), None)


# ==================== 7.4 A DÍVIDA EM BELOGAR ====================
def no_ef(E, pid, tipo, de, valor, dias=91, nos=None, **mais):
    """(efeitos, o id): a dívida nova. `terra`: o nó é de Belogar, e a conta de Quitânia (juro, braço, calote) não o toca. `nos`: o cordão já mudado no mesmo evento"""
    nos = dict(copy.deepcopy(_m(E, pid, 'nos') if nos is None else nos) or {}); i = _no_livre(nos); d = _d(E)
    nos[i] = dict(de=de, valor=int(valor), juros=0, juro=0, desde=d, vence=d + dias, tipo=tipo, terra=TERRA, **mais); return [_poe(pid, 'nos', nos)], i
def _no_livre(nos): return next(f'n{k}' for k in itertools.count(1) if f'n{k}' not in nos)
def _cabe_dever(E, pid, nos=None): return Q.NO['teto'] * _diaria(E, pid) - sum(_devido(n) for n in _nos(E, pid, nos).values() if not n.get('penhor'))      # o que ainda lhe fiam
def _nos(E, pid, nos=None): return {i: n for i, n in sorted(((_m(E, pid, 'nos') if nos is None else nos) or {}).items()) if isinstance(n, dict) and n.get('terra')}
def _com_no(E, pid, i, n):
    nos = dict(_m(E, pid, 'nos') or {})
    if n is None: nos.pop(i, None)
    else: nos[i] = n
    return [_poe(pid, 'nos', nos or None)]
def _abate(E, pid, i, v):
    n = dict(_m(E, pid, 'nos')[i]); n['valor'] = max(0, n['valor'] - int(v)); n.pop('chamou', None); n.pop('pede', None); n.pop('leva', None); n['vence'] = max(n['vence'], _d(E) + Q.NO['chama'])
    return _com_no(E, pid, i, n if _devido(n) else None), _devido(n)
def _o_no(E, pid, t):
    ns = _nos(E, pid); i = t if t in ns else next((k for k, n in ns.items() if t and (n['de'] == t or _nm(E, n['de']).lower() == str(t).lower())), None)
    return (i, ns[i]) if i else sys.exit(f'não há a dívida "{t}" (há: {", ".join(f"{k}, com {_nm(E, n["de"])}" for k, n in ns.items()) or "nenhuma"}). Nada mudou.')
def _no_diz(E, pid, i, n):
    pe = n.get('pede'); q = f" Pede: {Q.SERVICOS[pe]['o_que']} (custa: {Q.SERVICOS[pe]['custo']})." if pe else ''
    if pe == 'cobra': q += f" Vontade contra {Q.SERVICO['cobra_cd']} ({round(100 * _chance(E, pid, 'Vontade', Q.SERVICO['cobra_cd']))}%); se não ceder, paga só 5."
    if _devido(n) and _d(E) > n['vence'] and (k := _em_risco(E, pid, _devido(n))): q += f" Recusou {n.get('recusou', 0)} de {Q.NO['recusas']}: na última, {k[2]}."
    return f"{i}: {_devido(n)} de prata a {_nm(E, n['de'])} ({n['tipo']}), vence no Dia {n['vence']}." + (f" O papel mudou de mão: {Q.PAPEL[n['linha']][0]}; {Q.PAPEL[n['linha']][1]}." if n.get('linha') else '') + q if _devido(n) or n['tipo'] != 'fianca' else f"{i}: {_nm(E, n['de'])} respondeu por você até o Dia {n['vence']}."


def _pede(E, pid, n):
    """o serviço que o credor pede: o da linha de quem comprou o papel, senão o do papel dele; o primeiro que a mão de quem deve serve"""
    p = _p(E, pid); pa = _p(E, n['de']).get('papel'); L = list(Q.PAPEL[n['linha']][2]) if n.get('linha') else []; L += [k for k, r in Q.SERVICOS.items() if pa in r['pede'] and k not in L] + ['calar', 'leva']
    def serve(k):
        if k == 'mao_livre': return _mao(p) >= 1
        if k == 'lamina': return _mao(p) >= 1 or any(it.get('tipo') == 'arma' and not it.get('uso') for _, it in _itens(E, pid))
        if k == 'ensina': return any(v and x.split('/')[0] in ('liga', 'comb') for x, v in (_m(E, pid, 'caderno') or {}).items())
        return True
    return next(k for k in L if serve(k))


def _dividas_vira(E, pid):
    """a volta das dívidas de Belogar: o credor chama, o papel muda de mão, a recusa executa. Uma coisa por dia"""
    import caixa; d = _d(E)
    for k in sorted(x for x in _oc(E) if x.startswith('tramas/credor/')):
        r = _oc(E)[k]; _ap(E, 'mestre', [_ocp(k, None)], None, '(segredo do Mestre) a resposta ao credor'); i = r.get('i')
        if i in _nos(E, pid):
            try: _letra(E, pid, i, r['l'])
            except SystemExit: pass
    for i, n in _nos(E, pid).items():
        if n['tipo'] == 'fianca' and not _devido(n):
            if d > n['vence']: _ap(E, 'variedade', _com_no(E, pid, i, None), pid, f"{_nm(E, n['de'])} já não responde por {_nm(E, pid)}")
            continue
        morto = not _vivo(E, n['de']); atraso = d - n['vence']
        if morto or atraso >= 0 and _p(E, n['de'])['moedas'] < Q.NO['pobre'] and d % 7 == 0 or atraso >= Q.NO['muda_dias'] and d % 7 == 0 and estado.sorte(E, f'quedas|papel|{i}').randrange(Q.NO['muda'][1]) < Q.NO['muda'][0]:
            if (t := _muda_papel(E, pid, i, n)): _nota(E, t); return
            if morto: _ap(E, 'variedade', _com_no(E, pid, i, None), pid, 'o papel de um morto que ninguém quis'); _nota(E, f"{_nm(E, n['de'])} morreu, e ninguém quis o papel: a dívida acabou."); return
            continue
        if atraso <= 0: continue
        if n.get('recusou', 0) >= Q.NO['recusas']: [_nota(E, t) for t in _executa(E, pid, i)]; return
        if (n.get('chamou') is None or d - n['chamou'] >= Q.NO['chama']) and len(caixa.abertos(E)) < 5 and not graves(E, pid)[:1] in (['cativo'], ['cela']) and _espera_vez(E):
            pe = _pede(E, pid, n); s = Q.SERVICOS[pe]; rk = _em_risco(E, pid, _devido(n)); op = {'a': f'pagar {_devido(n)}', 'b': f"fazer o serviço: {s['o_que']}", 'c': 'pedir mais 28 dias', 'd': 'recusar' + (f" ({'é a última' if n.get('recusou', 0) + 1 >= Q.NO['recusas'] else 'na próxima recusa'}: {rk[2]})" if rk else '')}
            if n.get('adiou'): op.pop('c')
            if n.get('linha') == 'rancor' and pe != 'vergonha': pass
            nos = {**(_m(E, pid, 'nos')), i: dict(n, chamou=d, pede=pe)}
            caixa.nova(E, n['de'], f"o que você deve: {_devido(n)} de prata, vencidos há {estado.tantos(atraso, 'dia')}", d + 14, op, {l: [_ocp(f'tramas/credor/{i}', dict(i=i, l=l))] for l in op}, 'd', motivo=f"o serviço custa: {s['custo']}", mais=[_poe(pid, 'nos', nos), _ocp('tramas/ritmo', dict(_oc(E).get('tramas/ritmo') or {}, caixa=d))]); return
def _espera_vez(E): r = _oc(E).get('tramas/ritmo') or {}; return _d(E) - (r.get('caixa') if r.get('caixa') is not None else -99) >= 7
def _letra(E, pid, i, l):
    n = dict(_nos(E, pid)[i])
    if l == 'a':
        if _p(E, pid)['moedas'] >= _devido(n): _nota(E, _paga_no(E, pid, i)); return
        l = 'd'; _nota(E, 'A prata não estava lá.')
    if l == 'b': _nota(E, f"{_nm(E, n['de'])} espera o serviço: `tramas.py servico {i}` ({Q.SERVICOS[n.get('pede') or 'calar']['o_que']}), até o Dia {_d(E) + Q.NO['chama']}."); n['vence'] = _d(E) + Q.NO['chama']
    elif l == 'c': n.update(vence=_d(E) + Q.NO['adia'], adiou=True)
    else: n['recusou'] = n.get('recusou', 0) + 1
    _ap(E, 'variedade', _com_no(E, pid, i, n) + (_lembra(E, n['de'], pid, 'recusou pagar o que me deve', -2) if l == 'd' else []), pid, f"a dívida com {_nm(E, n['de'])}: {dict(b='serviço', c='mais prazo', d='recusa')[l]}")


def _paga_no(E, pid, i, v=None):
    n = _nos(E, pid)[i]; p = _p(E, pid); dv = _devido(n); v = min(v or dv, dv)
    if n.get('linha') == 'casa' and _d(E) - n.get('comprou', 0) < 28: sys.exit(f"{_nm(E, n['de'])} não aceita prata antes do Dia {n['comprou'] + 28}: quer serviço. Nada mudou.")
    if n.get('linha') == 'rancor' and v < dv: sys.exit(f"{_nm(E, n['de'])} só aceita a prata inteira ({dv}). Nada mudou.")
    if p['moedas'] < v: sys.exit(f"{p['nome']} tem {p['moedas']} de prata. Nada mudou.")
    ef, resta = _abate(E, pid, i, v); ef += _prata(E, pid, -v) + (_prata(E, n['de'], v) if _vivo(E, n['de']) else _caixa_de(E, p['lugar'], v))
    if not resta and n.get('linha') == 'rancor': import dons; lv = estado.da_etapa('lacos_var'); ef += dons.fama(E, pid, 2) + (lv.tira_farpa_ef(E, n['de'], 'vergonha', ef) if lv else [])
    _ap(E, 'servico', ef, pid, f"{p['nome']} paga {v} de prata a {_nm(E, n['de'])}"); return f"Pagos {v} a {_nm(E, n['de'])}. " + (f'Restam {resta}.' if resta else 'O papel é rasgado.')


def _comprador(E, pid, n, preco, menos=()):
    lids = {_p(E, pid).get('lugar'), _p(E, n['de']).get('lugar')}; G_ = [k for k, p in sorted(E['gente'].items()) if _vivo(E, k) and not p.get('jogador') and k != n['de'] and k not in menos and p['lugar'] in lids and p['moedas'] >= preco + Q.NO['pobre'] and p.get('papel') != 'criança']
    for l in Q.PAPEL:
        k = next((k for k in G_ if (l == 'rancor' and _afeto(E, k, pid)[1] >= Q.NO['rancor']) or (l == 'casa' and _p(E, k).get('papel') in ('senhor', 'nobre')) or (l == 'ofício' and _p(E, k).get('papel') in ('ferreiro', 'mestre de guilda')) or (l == 'mercado' and _p(E, k).get('papel') == 'mercador') or (l == 'amigo' and _afeto(E, k, pid)[0] >= Q.NO['amigo'])), None)
        if k: return l, k
    return None


def _muda_papel(E, pid, i, n, k=None, linha=None):
    dv = _devido(n); preco = max(1, math.floor(dv * Q.NO['venda']))
    if not k: x = _comprador(E, pid, n, preco, n.get('mao') or ()); linha, k = x if x else (None, None)
    if not k: return ''
    velho = n['de']; ef = _prata(E, k, -preco) + (_prata(E, velho, preco) if _vivo(E, velho) else _caixa_de(E, _p(E, velho).get('lugar') if _p(E, velho).get('lugar') in E['lugares'] else _p(E, k)['lugar'], preco))
    if linha == 'amigo': _ap(E, 'variedade', ef + _com_no(E, pid, i, None) + [_ocp(f'tramas/rasgou/{k}', _d(E) + 91)], pid, '(segredo do Mestre) alguém comprou o papel, e rasgou'); return f'O papel de {_nm(E, velho)} foi vendido. Quem o comprou não escreveu.'
    m = dict(n, de=k, linha=linha, mao=((n.get('mao') or []) + [velho])[-2:], comprou=_d(E), recusou=0, vence=max(n['vence'], _d(E))); [m.pop(x, None) for x in ('chamou', 'pede', 'adiou')]
    _ap(E, 'variedade', ef + _com_no(E, pid, i, m), pid, f"o papel de {_nm(E, velho)} passa a {_nm(E, k)}"); return f"Uma carta com nome novo: o que você devia a {_nm(E, velho)} ({dv}), deve agora a {_nm(E, k)}: {Q.PAPEL[linha][1]}."


def _em_risco(E, pid, dv):
    """o que a execução leva: (a peça, o que vale, a frase). A de menor valor que cobre a dívida; se nenhuma cobre, a de maior; sem peça, a oficina; sem nada, None"""
    L = [(max(1, round(_valor(it))), k) for k, it in _itens(E, pid) if not it.get('uso') and not _peca_de_casa(it) and not estado._presa(E, it) and not __import__('ramos_oficio').neve_fechada(E, k) and _valor(it) > 0]      # (variedade) a neve não paga dívida
    if L: v, k = min([x for x in L if x[0] >= dv] or [max(L)]); return k, v, f"levam {E['itens']['itens'][k]['nome']} (vale {v})"
    return (None, 0, f"levam a oficina {estado.de(E, _m(E, pid, 'oficina_propria'))}") if _m(E, pid, 'oficina_propria') else None


def _executa(E, pid, i):
    """duas recusas: a peça mais barata que cobre a dívida (ou a melhor, se nenhuma cobre), com o troco que o credor tiver; sem peça, a oficina; nunca a do corpo, a ferramenta da mão nem a de herança"""
    n = _nos(E, pid)[i]; de = n['de']; dv = _devido(n); x = _em_risco(E, pid, dv)
    if x and x[0]:
        k, v, _ = x; it = E['itens']['itens'][k]; ef, r = _abate(E, pid, i, v); sobra = max(0, v - dv); troco = min(sobra, max(0, int(_p(E, de)['moedas'])))
        if r: m = dict(_m(E, pid, 'nos')[i], valor=r, recusou=0, chamou=None, vence=_d(E) + 28); m.pop('pede', None); ef = _com_no(E, pid, i, m)
        _ap(E, 'variedade', ef + [['item', k, 'dono', 'poe', de]] + _prata(E, de, -troco) + _prata(E, pid, troco), pid, f"{_nm(E, de)} leva {it['nome']} pela dívida"); return [f"{_nm(E, de)} veio com dois homens e levou {it['nome']}, que vale {v}." + (f' Ainda faltam {r}.' if r else ' A dívida acabou.') + (f' De troco, {troco} de prata' + ('.' if troco == sobra else f', que é o que tinha: eram {sobra}.') if sobra else '')]
    if _m(E, pid, 'oficina_propria'):
        _ap(E, 'variedade', _com_no(E, pid, i, None), pid, f"{_nm(E, de)} executa a dívida"); return tira_oficina(E, pid, 'penhora', de)
    _ap(E, 'variedade', _com_no(E, pid, i, dict(n, recusou=0, chamou=_d(E))) + _lembra(E, de, pid, 'deve, e não tem o que se tome', -3), pid, f"{_nm(E, de)} não acha o que levar"); return [f'{_nm(E, de)} veio, olhou em volta, e não achou o que levar. Isso não se esquece.']


def _c_servico(E, pid, a):
    ns = _nos(E, pid)
    if not a: return '\n'.join(_no_diz(E, pid, i, n) for i, n in ns.items()) or 'Não deve nada a ninguém em Belogar.'
    i, n = _o_no(E, pid, a[0]); x = a[1:]; de = n['de']; d = _d(E); p = _p(E, pid)
    if n['tipo'] == 'fianca' and not _devido(n): sys.exit('isso é um favor, não uma dívida. Nada mudou.')
    if not _vivo(E, de): sys.exit(f'{_nm(E, de)} morreu: o papel vai a outra mão. Nada mudou.')
    k = n.get('pede') or _pede(E, pid, n); r = Q.SERVICOS[k]; ab = r['abate']; ef = []; L = []
    if k == 'leva' and n.get('leva'):
        w = n['leva']; estado.presente(E, pid, 'entregar o pacote')
        if x[:1] == ['abre']:
            if w.get('abriu'): sys.exit('já está aberto. Nada mudou.')
            t = estado.sorte_fixa(E, f'quedas|pacote|{i}|{n["desde"]}').choice(('Um maço de cartas, todas da mesma letra, nenhuma assinada.', 'Um anel de criança, embrulhado em pano de luto.', 'Sal. Só sal, e muito bem pesado.', 'A escritura de uma casa que ainda tem gente dentro.'))
            _ap(E, 'servico', _com_no(E, pid, i, dict(n, leva=dict(w, abriu=True))), pid, f"{p['nome']} abre o pacote"); return t + ' O lacre não volta ao que era.'
        if p['lugar'] != w['para']: sys.exit(f"o pacote é para {_nm(E, w['para'])}. Nada mudou.")
        if w.get('abriu'): ef += _farpa(E, de, 'palavra', 3)
        L.append('O pacote muda de mão.' + (' Viram o lacre.' if w.get('abriu') else ''))
    else:
        q = estado.presente(E, pid, 'fazer o serviço')
        if q['lugar'] != _p(E, de)['lugar']: sys.exit(f"{_nm(E, de)} está {estado.em(E, _p(E, de)['lugar'])}. Nada mudou.")
        if k == 'mao_livre':
            import ato, oficio
            if oficio.banca(E, p['lugar'], 'forja') is None: sys.exit('não há bancada ali. Nada mudou.')
            f, pq = ato.passa(E, pid, Q.SERVICO['mao'] - n.get('fez', 0), 'trabalhar', esforco='pesado', texto=f"{p['nome']} trabalha para {_nm(E, de)}, sem paga", mais=lambda _: [['pessoa', pid, 'treino.forja', 'soma', 1]]); n = _nos(E, pid)[i]; fez = n.get('fez', 0) + f
            if fez < Q.SERVICO['mao']: _ap(E, 'servico', _com_no(E, pid, i, dict(n, fez=fez, pede=k)), pid, 'o serviço fica pela metade'); return f"{fez} de {Q.SERVICO['mao']} blocos. PAROU: {pq}"
            ab = Q.SERVICO['diarias'] * _diaria(E, pid); L.append('As peças saem com o nome do outro.')
        elif k == 'lamina':
            it = E['itens']['itens'].get(x[0] if x else '') or sys.exit(f'qual arma? `servico {i} ITEM`. Nada mudou.')
            if it.get('dono') != pid or it.get('tipo') != 'arma' or estado._presa(E, it): sys.exit('é uma arma sua, na sua mão. Nada mudou.')
            ab = max(1, round(_valor(it))); ef += [['item', x[0], 'dono', 'poe', de], _ocp(f'tramas/lamina/{x[0]}', d + Q.SERVICO['lamina'])]; L.append(f"{it['nome']} fica com {_nm(E, de)}. Para quem: ?")
        elif k == 'ensina':
            pg = [z for z, v in sorted((_m(E, pid, 'caderno') or {}).items()) if v and z.split('/')[0] in ('liga', 'comb') and not _sabe(E, de, z)]
            z = x[0] if x and x[0] in pg else sys.exit(f"qual página? {', '.join(pg) or 'não há nada de novo para mostrar'}. Nada mudou.")
            ef += _aprende(E, de, z, _m(E, pid, 'caderno')[z].get('t', '')) ; ab = Q.SERVICO['ensina'][min(3, max(0, _mao(p) // 2 - 1))]; L.append(f'{_nm(E, de)} repete o gesto até acertar. Deixa de ser só seu.')
        elif k == 'leva':
            import regiao; S = [l for l, m in sorted(regiao.saltos(E, p['lugar']).items()) if 1 <= m <= 2 and regiao.povoado(E, l) and l not in _degredos(E, pid)]
            if not S: sys.exit('as estradas estão fechadas. Nada mudou.')
            w = estado.sorte(E, f'quedas|leva|{i}').choice(S); _ap(E, 'servico', _com_no(E, pid, i, dict(n, pede='leva', leva=dict(para=w))), pid, f"{p['nome']} recebe um pacote fechado de {_nm(E, de)}"); return f"Um pacote fechado, para {_nm(E, w)}: `tramas.py servico {i}` lá. Ninguém disse o que é."
        elif k == 'cobra':
            q = _acha(E, x[0]) if x else sys.exit(f"cobrar de quem? `servico {i} PESSOA` (alguém daqui). Nada mudou.")
            if q in (pid, de) or _p(E, q)['lugar'] != p['lugar'] or _p(E, q).get('papel') == 'criança' or _p(E, q)['moedas'] < 20: sys.exit(f'{_nm(E, q)} não deve nada a {_nm(E, de)}. Nada mudou.')
            ok, t = _rola(E, f'cobrar de {_nm(E, q)}', 'Vontade', Q.SERVICO['cobra_cd'], quem=pid); v = min(_p(E, q)['moedas'] - 5, estado.sorte(E, f'quedas|cobra|{q}').randint(*Q.SERVICO['cobra'])) if ok else 5; ab = max(1, v // 2); L.append(t); ef += _prata(E, q, -v) + _prata(E, de, v) + _lembra(E, q, pid, 'bateu na minha porta para cobrar por outro', -2); L.append(f'{_nm(E, q)} paga {v}, e olha para você.')
        elif k == 'calar':
            if _m(E, pid, 'calar'): sys.exit(f"você já cala por {_nm(E, _m(E, pid, 'calar')['de'])}, até o Dia {_m(E, pid, 'calar')['ate']}: uma palavra dessas de cada vez. Nada mudou.")
            ef.append(_poe(pid, 'calar', dict(de=de, ate=d + Q.SERVICO['calar'], d=d, n=min(_devido(n), ab)))); L.append(f"Você viu, e não viu. Até o Dia {d + Q.SERVICO['calar']}. Se {_nm(E, de)} souber que você contou o que esconde, a conta volta inteira.")
        elif k == 'voto':
            q = next((q for q in sorted(E['gente']) if _vivo(E, q) and q not in (pid, de) and _p(E, q)['lugar'] == p['lugar'] and not _p(E, q).get('jogador') and _afeto(E, q, pid)[0] < 40 and _p(E, q).get('papel') != 'criança'), None)
            if q: ef += _lembra(E, q, pid, 'ficou contra mim na praça', -3); L.append(f'{_nm(E, q)} perde a causa, e viu de que lado você estava.')
        elif k == 'vergonha':
            import dons, ato; ato.passa(E, pid, 1, 'esperar', texto=f"{p['nome']} serve a mesa de {_nm(E, de)}", para=False); n = _nos(E, pid)[i]; ef += dons.fama(E, pid, -min(3, p.get('fama') or 0)) if p.get('fama') else []; L.append(f'A taverna inteira olhou. {_nm(E, de)} pediu mais vinho duas vezes.')
            for q in [q for q in sorted(E['gente']) if _vivo(E, q) and _p(E, q)['lugar'] == p['lugar'] and _afeto(E, q, pid)[0] >= 30 and q != de][:4]: ef += [['pessoa', q, 'memoria', 'junta', dict(dia=d, de=de, o_que=f"fez {p['nome']} servir à mesa da casa", peso=-3)]]
    e2, resta = _abate(E, pid, i, min(_devido(n), ab)); _ap(E, 'servico', ef + e2, pid, f"{p['nome']} faz o serviço de {_nm(E, de)}: {k.replace('_', ' ')}")
    return '\n'.join(L + [f"Abateu {min(_devido(n), ab)}. " + (f'Restam {resta}.' if resta else 'O papel é rasgado.')])
def _calou(E, pid):
    """a palavra de calar: quebrou, se quem a pediu soube que ele contou (a farpa do segredo solto, da área 14, ou a praça); a conta volta. Cumprida, a pessoa lembra"""
    c = _m(E, pid, 'calar'); de = c.get('de'); d = _d(E); lv = estado.da_etapa('lacos_var')
    if not _vivo(E, de): return [_poe(pid, 'calar', None)], ''
    if any(f['k'] == 'segredo_solto' and f.get('d', 0) >= c.get('d', d) for f in (lv.vinc(E, de)['farpas'] if lv else ())):
        return [_poe(pid, 'calar', None)] + no_ef(E, pid, 'palavra', de, c.get('n') or Q.SERVICOS['calar']['abate'], 28)[0], f"{_nm(E, de)} soube que você falou. O que o silêncio pagou volta à conta: {c.get('n') or Q.SERVICOS['calar']['abate']} de prata, até o Dia {d + 28}."
    return ([_poe(pid, 'calar', None)] + _lembra(E, de, pid, 'viu, e não viu', 1), f"Os {Q.SERVICO['calar']} dias passaram: o que você calou por {_nm(E, de)} já não pesa.") if d > c['ate'] else ([], '')
def _c_paga(E, pid, a):
    if not a: return _c_servico(E, pid, [])
    i, n = _o_no(E, pid, a[0])
    if not _devido(n): sys.exit('isso é um favor, não uma dívida. Nada mudou.')
    return _paga_no(E, pid, i, _num(a[1], 'pratas') if len(a) > 1 else None)
def _c_papel(E, pid, a):
    if len(a) < 2: sys.exit('`papel NÓ PESSOA`: pedir a alguém que lhe quer bem que compre a sua dívida. Nada mudou.')
    i, n = _o_no(E, pid, a[0]); k = _acha(E, a[1]); pr = max(1, math.floor(_devido(n) * Q.NO['venda']))
    if k == pid or k == n['de'] or not _devido(n): sys.exit('não faz sentido. Nada mudou.')
    if _afeto(E, k, pid)[0] < Q.NO['amigo'] and not _laco(E, k, pid) or _p(E, k)['moedas'] < pr + Q.NO['pobre']: sys.exit(f'{_nm(E, k)} não compra esse papel ({pr} de prata). Nada mudou.')
    if _p(E, k)['lugar'] != _p(E, pid)['lugar']: sys.exit(f'{_nm(E, k)} não está aqui. Nada mudou.')
    m = dict(n, de=k, mao=((n.get('mao') or []) + [n['de']])[-2:], comprou=_d(E), recusou=0, vence=_d(E) + 91); [m.pop(x, None) for x in ('chamou', 'pede', 'adiou', 'linha')]
    _ap(E, 'servico', _com_no(E, pid, i, m) + _prata(E, k, -pr) + _prata(E, n['de'], pr), pid, f"{_nm(E, k)} compra a dívida de {_nm(E, pid)}"); return f"{_nm(E, k)} paga {pr} a {_nm(E, n['de'])}. Agora é a {_nm(E, k)} que você deve {_devido(n)}, até o Dia {m['vence']}."


# ==================== 7.5 A SEQUELA E O ARRIMO ====================
def _osso(E, pid):
    """a virada do osso: a ferida grave aberta que trabalhou fecha torto. Quem repousa nunca chega lá"""
    p = _p(E, pid); m = _m(E, pid); ft = dict(m.get('fecha_torto') or {}); on = _d(E) - 1; ab = {f['parte'] for f in p.get('feridas') or [] if f.get('grave')}
    if not ab and not ft: return
    fez = m.get('forcou') == on or m.get('luta_dia') == on or m.get('ermo_dia') == on; tratou = m.get('tratado_dia') == on; novo = dict(ft); L = []; ef = []
    for k in ab:
        n = max(0, ft.get(k, 0) + (1 if fez and not tratou else 0) - (1 if tratou else 0)); novo[k] = n; n or novo.pop(k)
        if n > ft.get(k, 0) and n >= Q.TORTO['avisa'] and p.get('jogador'): L.append(f"{_onde_doi(k)} está fechando torto ({min(n, Q.TORTO['certo'])} de {Q.TORTO['certo']}).")
    for k in [k for k in ft if k not in ab]:
        n = novo.pop(k); a, b = Q.TORTO['sorte']; s = dict(m.get('sequela') or {})
        if n >= Q.TORTO['certo'] or n >= Q.TORTO['talvez'] and estado.sorte(E, f'quedas|torto|{pid}|{k}').randrange(b) < a:
            if not s.get(k):
                s[k] = dict(d=_d(E), arrimo=None); ef.append(_poe(pid, 'sequela', s)); L.append(f"A ferida fechou, e fechou torta: {Q.SEQUELA[k]['nome']} ({_seq_num(k)}).")
            if k == 'braços' and (m.get('sinal_pele') or {}).get('ferro'): ef.append(_poe(pid, 'sinal_pele', {x: y for x, y in m['sinal_pele'].items() if x != 'ferro'} or None)); L.append('A marca do ferro já não se lê.')
    if novo != ft: ef.append(_poe(pid, 'fecha_torto', novo or None))
    _ap(E, 'variedade', ef, pid, f"o osso de {p['nome']}: " + ('; '.join(L) or 'a conta dos dias'))
    if p.get('jogador'): [_nota(E, t) for t in L]
def _onde_doi(k): return {'braços': 'O braço', 'pernas': 'A perna', 'tronco': 'A costela', 'cabeça': 'O osso da testa'}[k]
def _seq_num(k): n, v = Q.SEQUELA[k]['num']; return f"{dict(folego='fôlego').get(n, n)} {v}".replace('-', '−') + (f', e acerto −1 até a rodada {Q.ZONZO}' if k == 'cabeça' else '')


def _parte(t): t = str(t or '').lower(); return next((k for k in Q.PARTES if t and (k == t or k[:5] == t[:5].replace('bracos', 'braço') or k.replace('ç', 'c').startswith(t.replace('ç', 'c')))), None) or sys.exit(f'a parte é {", ".join(Q.PARTES)} (veio "{t}"). Nada mudou.')
def _c_arrimo(E, pid, a):
    op = dict(x.split('=', 1) for x in a if '=' in x); a = [x for x in a if '=' not in x]
    if not a: return '\n'.join(_seq_diz(E, pid) or ['Nenhum osso fechou torto.'])
    k = _parte(a[0]); q = _acha(E, op['em']) if op.get('em') else pid; p = estado.presente(E, pid, 'fazer o arrimo'); s = copy.deepcopy(_m(E, q, 'sequela') or {}); r = Q.SEQUELA[k]
    if not s.get(k): sys.exit(f"{_nm(E, q)} não tem {r['nome']}. Nada mudou.")
    if s[k].get('arrimo'): sys.exit(f"{_nm(E, q)} já usa {r['arrimo']}. Nada mudou.")
    import oficio, ato
    if _mao(p) < Q.ARRIMO['mao']: sys.exit(f"o arrimo pede mão de forja {Q.ARRIMO['mao']}. Nada mudou.")
    if oficio.banca_dele(E, pid, p['lugar'], 'forja') is None: sys.exit('não há oficina aqui. Nada mudou.')
    if q != pid:
        if _p(E, q)['lugar'] != p['lugar']: sys.exit(f'{_nm(E, q)} não está aqui. Nada mudou.')
        if not (_m(E, pid, 'sequela') or {}).get(k) and q not in (_m(E, pid, 'mediu') or []): sys.exit(f"só faz para outro quem entende por dentro: `tramas.py mede {q}` primeiro ({Q.ARRIMO['mede']} blocos). Nada mudou.")
    falta = [f'{n} de {estado.nome_bem(b)}' for b, n in r['materia'].items() if (p.get('carga') or {}).get(b, 0) < n]
    if falta: sys.exit(f"falta {', '.join(falta)} na carga. Nada mudou.")
    pr = 0 if q == pid else min(Q.ARRIMO['preco'], _num(op['por'], 'pratas') if op.get('por') and op['por'] != '0' else 0, _p(E, q)['moedas'])
    n, pq = ato.passa(E, pid, Q.ARRIMO['blocos'], 'forjar', esforco='pesado', texto=f"{p['nome']} faz {r['arrimo']}", para=False, mais=lambda _: [['pessoa', pid, 'treino.forja', 'soma', 1]])
    if n < Q.ARRIMO['blocos'] or not _vivo(E, q): return f'PAROU: {pq}. A matéria ficou.'
    s = copy.deepcopy(_m(E, q, 'sequela') or {}); s[k]['arrimo'] = dict(por=pid, d=_d(E)); ef = [['pessoa', pid, 'carga.' + b, 'soma', -x] for b, x in r['materia'].items()] + [_poe(q, 'sequela', s)] + _aprende(E, pid, 'hab/arrimo', 'O arrimo: ferro que faz o que o osso não faz mais. Mede-se com a mão, não com a régua.')
    if q != pid:
        lv = estado.da_etapa('lacos_var'); ef += _prata(E, q, -pr) + _prata(E, pid, pr)
        if not pr: ef += _lembra(E, q, pid, f"fez {r['arrimo']} para mim, e não cobrou", Q.ARRIMO['memoria']); ef += lv.grato_ef(E, q, Q.ARRIMO['favor'], r['arrimo'], ef) if lv else []
        x = _m(E, q, 'desafeto') or {}
        if lv and (x.get('de') == pid or any('feriu' in str(z.get('o_que', '')) and z.get('de') == pid for z in _p(E, q).get('memoria') or [])): ef += lv.porta_ef(E, q, 'poupado', ef)
    _ap(E, 'forjar', ef, pid, f"{p['nome']} prende {r['arrimo']} em {_nm(E, q)}"); return f"{_cap(r['arrimo'])}, em {_nm(E, q)}: {_seq_num(k).split(' ')[0]} 0, e {r['com']}. O defeito: {r['custa']}." + (f' Recebeu {pr} de prata.' if pr else '')
def _cap(t): return t[:1].upper() + t[1:]
def _c_mede(E, pid, a):
    import ato
    q = _acha(E, a[0]) if a else sys.exit('medir quem? `mede PESSOA`. Nada mudou.'); p = estado.presente(E, pid, 'medir alguém')
    if q == pid or _p(E, q)['lugar'] != p['lugar'] or estado.fora(E, q): sys.exit(f'{_nm(E, q)} não está aqui para isso. Nada mudou.')
    if not _m(E, q, 'sequela'): sys.exit(f'{_nm(E, q)} não tem osso torto. Nada mudou.')
    if _afeto(E, q, pid)[0] < Q.ARRIMO['afeto'] and not _laco(E, q, pid): sys.exit(f'{_nm(E, q)} não deixa ninguém tocar ali. Nada mudou.')
    n, pq = ato.passa(E, pid, Q.ARRIMO['mede'], 'estudar', esforco='leve', texto=f"{p['nome']} mede o corpo de {_nm(E, q)}")
    if n < Q.ARRIMO['mede']: return f'PAROU: {pq}'
    _ap(E, 'estudar', [_poe(pid, 'mediu', sorted(set((_m(E, pid, 'mediu') or []) + [q]))[-8:])], pid, f"{p['nome']} mediu {_nm(E, q)}"); return f"{_nm(E, q)}: " + ' · '.join(_seq_diz(E, q)) + f' `tramas.py arrimo PARTE em={q} [por=PRATA]`'
def _seq_diz(E, pid): return [f"{_cap(r['nome'])}: {r['sinal']}. " + (f"Com {r['arrimo']}: {r['com']}; {r['custa']}." if v.get('arrimo') else f"{_seq_num(k)}. O arrimo: {r['arrimo']} ({', '.join(f'{n} de {estado.nome_bem(b)}' for b, n in r['materia'].items())}).") for k, v in (_m(E, pid, 'sequela') or {}).items() for r in [Q.SEQUELA[k]] if v]
def _c_requebra(E, pid, a):
    k = _parte(a[0] if a else ''); s = copy.deepcopy(_m(E, pid, 'sequela') or {}); p = _p(E, pid); c = _cela(E, pid)
    if not s.get(k): sys.exit(f"não há {Q.SEQUELA[k]['nome']} para quebrar de novo. Nada mudou.")
    if not c: estado.presente(E, pid, 'quebrar o osso de novo')
    q = pid if _mao(p, 'cura') >= Q.REQUEBRA['mao'] or _sabe(E, pid, 'hab/requebra') else next((q for q, x in sorted(E['gente'].items()) if _vivo(E, q) and x['lugar'] == (c or {}).get('onde', p['lugar']) and _mao(x, 'cura') >= Q.REQUEBRA['mao'] and not estado.fora(E, q)), None)
    if not q: sys.exit(f"é preciso mão de cura {Q.REQUEBRA['mao']}, e ninguém a tem aqui. Nada mudou.")
    s.pop(k); ft = dict(_m(E, pid, 'fecha_torto') or {}); ft[k] = 0; _DENTRO[0] += 1
    try: _ap(E, 'cura', [_poe(pid, 'sequela', s or None), _poe(pid, 'fecha_torto', ft), ['ferida', pid, 'abre', k, True]], pid, f"{_nm(E, q)} quebra de novo o osso de {p['nome']}")
    finally: _DENTRO[0] -= 1
    return f"{'A própria mão' if q == pid else _nm(E, q)}, um pano nos dentes, um golpe. A ferida é grave outra vez: 21 dias de repouso de verdade a fecham reta."


# ==================== 7.6 SEM OFICINA ====================
def tira_oficina(E, pid, por, quem='lugar'):
    """a oficina se perde por outra porta que não o calote: avisa quem mais ouve (queda.oficina) e devolve as linhas"""
    lid = _m(E, pid, 'oficina_propria')
    if not lid: return []
    _ap(E, 'variedade', [_poe(pid, 'oficina_propria', None), _poe(pid, 'oficina_paga', None)], pid, f"{_nm(E, pid)} perde a oficina {estado.de(E, lid)}: {por}", lid)
    E.setdefault('_q_quem', {})[pid] = quem; G.avisa('queda.oficina', E, pid, lid, por); E['_q_quem'].pop(pid, None)
    if not _m(E, pid, 'sem_oficina'): return [f"A oficina {estado.de(E, lid)} já não é sua, e não há volta aberta: já caiu demais, e a queda virou papel (`tramas.py servico`)."]
    return [f"A oficina {estado.de(E, lid)} já não é sua ({ {'penhora': 'penhora', 'tomada': 'tomada'}.get(por, por)}). `tramas.py oficina` diz as voltas."]
@G.em('queda.oficina', ordem=40)
def _perdeu(E, pid, lid, por):
    if not G.vale(E): return
    if len(graves(E, pid)) >= Q.FREIO['graves']:             # a terceira queda não é queda: é papel
        q = _senhor(E, lid); ef = _multa(E, pid, q) if q else []; _ap(E, 'variedade', ef, pid, f"a oficina {estado.de(E, lid)} fecha, e a conta vira papel", lid); return
    q = (E.get('_q_quem') or {}).get(pid) or 'lugar'; x = dict(onde=lid, por=por, quem=q, d=_d(E), parte=0, prazo=_d(E) + Q.FOGO['dias'] if por == 'fogo' else None)
    if _torta(E, pid, por, q): x.update(fez=q, prova=f'seg/oficina-{lid}-{_d(E)}')      # só esta página devolve esta porta
    _ap(E, 'variedade', [_poe(pid, 'sem_oficina', x)], pid, f"a porta da oficina {estado.de(E, lid)} fica sem dono", lid)
    if _p(E, pid).get('jogador'): _nota(E, f"A oficina {estado.de(E, lid)} se perdeu ({por}). `tramas.py oficina`: as voltas.")
def _torta(E, pid, por, q):
    """a perda foi torta? o fogo que alguém pôs; a penhora e a tomada por quem já lhe queria mal. O calote nunca é"""
    return _vivo(E, q) and (por == 'fogo' or por in ('penhora', 'tomada') and _afeto(E, q, pid)[1] >= Q.NO['rancor'])


def _oficina_vira(E, pid):
    x = copy.deepcopy(_m(E, pid, 'sem_oficina')); d = _d(E); lid = x['onde']; p = _p(E, pid); lv = estado.da_etapa('lacos_var')
    if p.get('oficina_propria') or _m(E, pid, 'oficina_propria'): _ap(E, 'variedade', [_poe(pid, 'sem_oficina', None)], pid, f"{p['nome']} tem oficina outra vez"); return
    if x['por'] == 'fogo' and d < x['prazo']: return
    ef = []; q = x['quem']
    if not x.get('entrou') and d - x['d'] >= Q.OCUPA['dias']:
        fs = [k for k, o in sorted(E['gente'].items()) if _vivo(E, k) and not o.get('jogador') and o.get('papel') in ('ferreiro', 'aprendiz') and _mao(o) >= 1 and not estado.fora(E, k)]
        k = q if q in fs else next((k for k in fs if _p(E, k)['lugar'] == lid and _p(E, k)['papel'] == 'ferreiro' and _afeto(E, k, pid)[1] >= Q.OCUPA['rancor'] and _p(E, k)['moedas'] >= Q.OCUPA['prata']), None) \
            or next((k for k in fs if lv and any(f['k'] in ('largou', 'ausente') for f in lv.vinc(E, k)['farpas'])), None) or next((k for k in fs if _p(E, k)['lugar'] != lid and _p(E, k)['papel'] == 'ferreiro' and _p(E, k)['moedas'] >= Q.OCUPA['prata'] and _perto(E, k, lid) and not _dono_de_oficina(E, k)), None) or (q if q != 'lugar' and _vivo(E, q) else 'lugar')
        x.update(quem=k, entrou=d, achou=estado.sorte_fixa(E, f"quedas|acha|{pid}|{x['d']}").choice(sorted(Q.ACHA))); import noticias
        if k != 'lugar':
            if _p(E, k)['lugar'] != lid and k in fs: ef.append(['pessoa', k, 'lugar', 'poe', lid])
            ef += noticias.nova(E, lid, f"{_nm(E, k)} abriu a oficina que era de {p['nome']}", 2, ('oficina',), quem=k)
        if p.get('jogador'): _nota(E, f"A oficina {estado.de(E, lid)}: " + (f'{_nm(E, k)} entrou. Achou lá dentro: ?' if k != 'lugar' else 'fechada; a chave está na taverna.'))
    elif x.get('entrou') and q != 'lugar':
        if not _vivo(E, q) or _p(E, q)['lugar'] != lid and _p(E, q).get('papel') in ('ferreiro', 'aprendiz'): x.update(quem='lugar', janela=d + Q.OCUPA['janela']); p.get('jogador') and _nota(E, f"Quem estava na sua oficina {estado.de(E, lid)} já não está: por {Q.OCUPA['janela']} dias, a porta abre a quem pagar as semanas (`tramas.py oficina espera`).")
        elif d % 7 == 0 and _p(E, q)['moedas'] >= Q.OCUPA['semana']: ef += _prata(E, q, -Q.OCUPA['semana']) + _caixa_de(E, lid, Q.OCUPA['semana'])
    if x.get('desafio') and d >= x['desafio']: [_nota(E, t) for t in _julga(E, pid, x, ef)]; x = None
    if x is not None and x.get('metade') is not None and d - x['metade_d'] > Q.VOLTA['metade_dias'] and x['metade'] < Q.VOLTA['metade']: x.pop('metade'); _nota(E, 'O trato da metade venceu: os dias passaram.')
    if x is not None and x != _m(E, pid, 'sem_oficina'): ef.append(_poe(pid, 'sem_oficina', x))
    _ap(E, 'variedade', ef, None, f"a oficina que era de {p['nome']}", lid)
def _perto(E, k, lid): import regiao; return regiao.saltos(E, lid).get(_p(E, k)['lugar'], 99) <= 2 if regiao.tem(E) else False
def _dono_de_oficina(E, k): return sum(1 for q, o in E['gente'].items() if o.get('lugar') == _p(E, k)['lugar'] and o.get('papel') == 'ferreiro' and _vivo(E, q)) <= 1      # o único ferreiro do lugar não larga a praça dele
def _volta_ef(E, pid, x, **m): return [_poe(pid, 'sem_oficina', None), _poe(pid, 'oficina_propria', x['onde']), _poe(pid, 'oficina_paga', _d(E) + 7)]
def _semanas(E, x): return min(8, max(1, (_d(E) - x['d']) // 7 + (4 if x['por'] == 'calote' else 0))) * Q.OCUPA['semana'] if x['quem'] == 'lugar' or not x.get('entrou') else 5


def _julga(E, pid, x, ef):
    """o desafio na praça: as duas peças, a de maior valor fica com a porta. Muda ef"""
    q = x['quem']; it = E['itens']['itens'].get(x.get('peca') or ''); r = estado.sorte(E, f"quedas|desafio|{pid}|{x['desafio']}"); cat = it['cat'] if it else 0; n = _mao(_p(E, q)); meu = _valor(it) * (it.get('valor_obra') or 1) if it else 0
    dele = r.uniform(.75, 1.1) * _valor(dict(tipo='arma', cat=min(cat, max(0, (n - 1) // 2)), dur=[1, 1], familia='espada')) if q != 'lugar' and _vivo(E, q) else 0
    mm = (_mao(_p(E, pid)) - n) * .05 * max(meu, 1) if it else 0; venceu = bool(it) and meu + mm >= dele; import noticias; nq = _nm(E, q)
    if venceu:
        ef += _volta_ef(E, pid, x) + noticias.nova(E, x['onde'], f"{_nm(E, pid)} venceu {nq} no desafio da oficina, peça contra peça", 2, ('oficina',), quem=pid) + _lembra(E, q, pid, 'ganhou de mim a porta, na praça', -1); e2, t = _oficial_ef(E, pid, q, x['onde']); ef += e2; return [f"O desafio: a peça de {_nm(E, pid)} é a melhor. A oficina {estado.de(E, x['onde'])} volta a ser sua." + t]
    ef += [_poe(pid, 'sem_oficina', dict({k: v for k, v in x.items() if k not in ('desafio', 'peca')}, perdeu=_d(E)))] + noticias.nova(E, x['onde'], f"{nq} venceu {_nm(E, pid)} no desafio da oficina", 2, ('oficina',), quem=q); return [f"O desafio: {'não havia peça sua na praça' if not it else f'a peça de {nq} é a melhor'}. A porta fica com {nq}, que lhe oferece a metade (`oficina metade N`)."]


def _oficial_ef(E, pid, q, lid):
    """quem perdeu a porta na praça serve de oficial: é o ajudante do preparo (+2), até onde a mão dele chega, e come à mesa de quem ganhou"""
    import oficio, tabelas as T
    if not _vivo(E, q) or _p(E, q)['lugar'] != lid or _mao(_p(E, q)) < 1 or _afeto(E, q, pid)[1] >= Q.VOLTA['rancor']: return [], f' {_nm(E, q)} não fica para servir.' if _vivo(E, q) else ''
    ch = oficio.tabela_preparos()['ajudante'][1]; cat = min(len(T.CATS) - 1, max(0, (_mao(_p(E, q)) - 1) // 2)); tem = _m(E, pid, ch)
    if isinstance(tem, (int, float)) and tem >= cat: return [], f' {_nm(E, q)} oferece a mão, mas você já tem ajudante melhor, e a pessoa segue o seu caminho.'
    return [_poe(pid, ch, cat), _poe(pid, 'oficial_q', dict(quem=q, onde=lid, ate=_d(E) + Q.VOLTA['oficial'], cat=cat, antes=tem))], f" {_nm(E, q)} serve ali de oficial até o Dia {_d(E) + Q.VOLTA['oficial']}: é o seu ajudante nas obras até {T.CATS[cat]}, e come {Q.VOLTA['mesa']} de prata por semana."
def _oficial_vira(E, pid):
    import oficio; o = _m(E, pid, 'oficial_q'); q = o['quem']; d = _d(E); p = _p(E, pid); ch = oficio.tabela_preparos()['ajudante'][1]; ef = []; n = Q.VOLTA['mesa']
    fim = 'morreu' if not _vivo(E, q) else 'foi embora' if _p(E, q)['lugar'] != o['onde'] else 'cumpriu o que devia, e sai' if d > o['ate'] else 'sai: a porta já não é sua' if _m(E, pid, 'oficina_propria') != o['onde'] else ''
    if not fim and d % 7 == 0:
        if p['moedas'] >= n: ef = _prata(E, pid, -n) + _prata(E, q, n)
        else: fim = 'sai: não havia o que comer à sua mesa'
    if fim: ef = [_poe(pid, 'oficial_q', None)] + ([_poe(pid, ch, o.get('antes'))] if _m(E, pid, ch) == o['cat'] else []); _nota(E, f'O oficial da sua oficina, {_nm(E, q)}: {fim}.')
    _ap(E, 'variedade', ef, pid, 'o oficial da oficina', o['onde'])


def _espera_abre(E, x): return x['quem'] == 'lugar' and (_d(E) <= x['janela'] if x.get('janela') else x['por'] == 'calote' or bool(x.get('entrou')))
def _fia(E, pid, q): return q != 'lugar' and _afeto(E, q, pid)[1] < Q.VOLTA['rancor']
def _volta_abre(E, pid, x, k):
    """a volta está aberta hoje? A tela só oferece o que o comando não recusa (a prata, essa, a tela diz quanto é)"""
    q = x['quem']; d = _d(E)
    if k == 'refaz': return x['por'] == 'fogo' and d <= x['prazo']
    if k == 'compra' and _volta_abre(E, pid, x, 'refaz'): return False      # sem telhado não há porta para comprar: enquanto se pode refazer, é refazer
    if k == 'espera': return _espera_abre(E, x)
    if k == 'desafio': return q != 'lugar' and (bool(x.get('desafio')) or not x.get('perdeu') or d - x['perdeu'] >= 91)
    if k == 'metade': return q != 'lugar' and _mao(_p(E, pid)) >= 1 and _afeto(E, q, pid)[1] < 60
    if k == 'pergunta': return bool(x.get('prova')) and not _sabe(E, pid, x['prova'])
    return k != 'prova' or bool(x.get('prova'))
def _c_oficina(E, pid, a):
    x = copy.deepcopy(_m(E, pid, 'sem_oficina')); d = _d(E); p = _p(E, pid)
    v = a[0].lower() if a else ''
    if v == 'alheia': return _alheia(E, pid, a[1:])
    if not x: sys.exit('Não há oficina perdida a buscar. Nada mudou.')
    lid = x['onde']; q = x['quem']; nq = _nm(E, q) if q != 'lugar' else 'ninguém (o telhado caiu)' if _volta_abre(E, pid, x, 'refaz') else 'ninguém (a chave está na taverna)'
    if not v:
        L = [f"**Sem oficina** ({x['por']}, há {estado.tantos(d - x['d'], 'dia')}). {_cap(estado.em(E, lid))}, lá dentro: {nq}."]
        return '\n'.join(L + [f'- `{k}`: {t.format(s=_semanas(E, x), t=Q.VOLTA["compra"] + _semanas(E, x), dono="ao dono" if q != "lugar" else "pela porta", c=round(100 * _chance(E, pid, "Astúcia", Q.VOLTA["pergunta_cd"])))}' + (Q.VOLTA_FIADO if k == 'compra' and _fia(E, pid, q) else '') for k, t in Q.VOLTA_OFICINA.items() if _volta_abre(E, pid, x, k)])
    if v not in Q.VOLTA_OFICINA or v == 'outra': sys.exit(f'`oficina` volta por: {", ".join(k for k in Q.VOLTA_OFICINA if k != "outra")}' + (' (erguer outra: `oficina_propria.py ergue`)' if v == 'outra' else '') + '. Nada mudou.')
    estado.presente(E, pid, 'tratar da oficina')
    if p['lugar'] != lid: sys.exit(f'isso se trata {estado.em(E, lid)}. Nada mudou.')
    if v == 'refaz':
        import ato
        if x['por'] != 'fogo' or d > x['prazo']: sys.exit('não há o que refazer. Nada mudou.')
        if not x.get('vigas') and p['moedas'] < Q.FOGO['prata']: sys.exit(f"refazer custa {Q.FOGO['prata']} de prata. Nada mudou.")
        if not x.get('vigas'): x['vigas'] = 0.5; _ap(E, 'servico', _prata(E, pid, -Q.FOGO['prata']) + _caixa_de(E, lid, Q.FOGO['prata']) + [_poe(pid, 'sem_oficina', dict(x))], pid, f"{p['nome']} paga as vigas novas")      # as vigas se pagam uma vez; o que já subiu, fica
        falta = Q.FOGO['blocos'] - int(x['vigas']); n, pq = ato.passa(E, pid, falta, 'servico', esforco='pesado', texto=f"{p['nome']} refaz a oficina", para=False)
        if n < falta: _m(E, pid, 'sem_oficina') and _ap(E, 'servico', [_poe(pid, 'sem_oficina', dict(_m(E, pid, 'sem_oficina'), vigas=int(x['vigas']) + n or 0.5))], pid, 'o que já subiu da oficina'); return f'PAROU: {pq}. As vigas estão pagas: faltam {estado.tantos(falta - n, "bloco")}.'
        _ap(E, 'servico', _volta_ef(E, pid, x), pid, f"a oficina de {p['nome']} abre de novo"); return 'A oficina está de pé, com cheiro de cinza.'
    if v == 'espera':
        if q != 'lugar': sys.exit(f'{nq} ainda está lá dentro. Nada mudou.')
        if not _espera_abre(E, x): sys.exit('a porta não está aberta por essa conta. Nada mudou.')
        n = _semanas(E, x)
        if p['moedas'] < n: sys.exit(f'as semanas somam {n} de prata. Nada mudou.')
        _ap(E, 'servico', _prata(E, pid, -n) + _caixa_de(E, lid, n) + _volta_ef(E, pid, x), pid, f"{p['nome']} paga as semanas e abre a porta"); return f'Pagos {n} de prata. A porta é sua outra vez.'
    if v == 'compra':
        if not _volta_abre(E, pid, x, 'compra'): sys.exit(f"sem telhado não há porta para comprar: até o Dia {x['prazo']}, é `oficina refaz`. Nada mudou.")
        n = Q.VOLTA['compra']; s = _semanas(E, x); fiado = 'fiado' in a[1:]
        if fiado and not _fia(E, pid, q): sys.exit('fiado, não aceitam. Nada mudou.')
        if p['moedas'] < (0 if fiado else n) + s: sys.exit(f"são {n} ao dono e {s} ao lugar; {p['nome']} tem {p['moedas']}. Nada mudou.")
        ef = _volta_ef(E, pid, x) + _prata(E, pid, -s - (0 if fiado else n)) + _caixa_de(E, lid, s + (n if q == 'lugar' else 0)) + ([] if fiado or q == 'lugar' else _prata(E, q, n)); ef += no_ef(E, pid, 'oficina', q, n, 91, penhor='oficina')[0] if fiado else []
        _ap(E, 'servico', ef, pid, f"{p['nome']} compra de volta a oficina {estado.de(E, lid)}"); return f"A porta é sua outra vez." + (f' Deve {n} a {nq} até o Dia {d + 91}, com a oficina de penhor.' if fiado else '')
    if v == 'desafio':
        if q == 'lugar': sys.exit('não há com quem competir. Nada mudou.')
        if x.get('desafio'):
            i = a[1] if len(a) > 1 else ''; it = E['itens']['itens'].get(i)
            if not it or it.get('dono') != pid or it.get('feito_por') != pid or it.get('tipo') not in ('arma', 'armadura', 'escudo'): sys.exit(f"o desafio é no Dia {x['desafio']}: `oficina desafio ITEM`, uma peça da sua mão. Nada mudou.")
            _ap(E, 'servico', [_poe(pid, 'sem_oficina', dict(x, peca=i))], pid, f"{p['nome']} põe {it['nome']} na praça"); return f"{it['nome']} fica à vista até o Dia {x['desafio']}."
        if x.get('perdeu') and d - x['perdeu'] < 91: sys.exit('perdeu há pouco: a praça não vê duas vezes a mesma briga em 91 dias. Nada mudou.')
        _ap(E, 'servico', [_poe(pid, 'sem_oficina', dict(x, desafio=d + Q.VOLTA['desafio']))], pid, f"{p['nome']} desafia {nq} na praça"); return f"{nq} aceita: uma peça de cada, no Dia {d + Q.VOLTA['desafio']}. A sua: `tramas.py oficina desafio ITEM`."
    if v == 'metade':
        import ato
        if q == 'lugar' or not _mao(p): sys.exit('não há de quem ser sócio. Nada mudou.')
        if _afeto(E, q, pid)[1] >= 60: sys.exit(f'{nq} não o quer na porta. Nada mudou.')
        n = min(_num(a[1] if len(a) > 1 else '6', 'blocos'), 12, Q.VOLTA['metade'] - x.get('metade', 0)); f, pq = ato.passa(E, pid, n, 'trabalhar', esforco='pesado', texto=f"{p['nome']} trabalha na oficina que era dele", mais=lambda _: [['pessoa', pid, 'treino.forja', 'soma', 1]]); x = dict(_m(E, pid, 'sem_oficina') or x); t = x.get('metade', 0) + f
        if t >= Q.VOLTA['metade']: _ap(E, 'servico', _volta_ef(E, pid, x) + [_poe(pid, 'socio', dict(quem=q, onde=lid, d=d))] + _lembra(E, q, pid, 'somos dois nomes na porta', 2), pid, f"{p['nome']} e {nq}: dois nomes na porta"); return f'Dois nomes na porta: {p["nome"]} e {nq}. {Q.SOCIO["diz"]} de cada venda sua, aqui, fica com {nq}.'
        _ap(E, 'servico', [_poe(pid, 'sem_oficina', dict(x, metade=t, metade_d=x.get('metade_d', d)))], pid, 'o trato da metade anda'); return f"{t} de {Q.VOLTA['metade']} blocos." + (f' PAROU: {pq}' if pq else '')
    if v == 'pergunta':
        if not x.get('prova') or _sabe(E, pid, x['prova']): sys.exit('não há mais o que perguntar sobre isso. Nada mudou.')
        if x.get('perguntou') and d - x['perguntou'] < 7: sys.exit(f"já perguntou esta semana, e perguntar duas vezes avisa: do Dia {x['perguntou'] + 7} em diante. Nada mudou.")
        import ato; ato.passa(E, pid, Q.VOLTA['pergunta'], 'esperar', texto=f"{p['nome']} pergunta pela oficina", para=False); x = copy.deepcopy(_m(E, pid, 'sem_oficina') or x); f = x['fez']; ok, t = _rola(E, 'achar quem viu', 'Astúcia', Q.VOLTA['pergunta_cd'], quem=pid)
        ef = [_poe(pid, 'sem_oficina', dict(x, perguntou=_d(E)))] + (_aprende(E, pid, x['prova'], f"A oficina {estado.de(E, lid)} não se perdeu sozinha: " + {'fogo': 'viram a mão que levou a brasa', 'penhora': 'o papel da penhora tem data de depois', 'tomada': 'a ordem foi pedida, e paga'}[x['por']] + (f', e foi {_nm(E, f)}.' if _vivo(E, f) else '.')) if ok else _lembra(E, f, pid, 'anda perguntando por mim', -1) if _vivo(E, f) else [])
        _ap(E, 'servico', ef, pid, f"{p['nome']} pergunta quem ganhou com a perda"); return t + ('\nHá quem viu, e quem diga. `tramas.py oficina prova`, diante de quem manda.' if ok else '\nNinguém viu nada, e agora sabem que você pergunta.')
    if v == 'prova':
        pg = a[1] if len(a) > 1 else x.get('prova') or ''; f = x.get('fez')
        if not x.get('prova'): sys.exit('a perda foi direita: não há prova que a desfaça. Nada mudou.')
        if pg != x['prova'] or not _sabe(E, pid, pg): sys.exit('essa página não fala desta porta: falta saber como a perda foi feita (`oficina pergunta`). Nada mudou.')
        s = _senhor(E, lid) or sys.exit('não há senhor que ouça. Nada mudou.')
        if s == f: sys.exit(f'quem ouve a queixa é {_nm(E, s)}, que a fez. Nada mudou.')
        ef = _volta_ef(E, pid, x); ef += _farpa(E, f, 'sangue', 3, ef) if _vivo(E, f) else []
        _ap(E, 'servico', ef, pid, f"{p['nome']} mostra a prova a {_nm(E, s)}"); return f'{_nm(E, s)} lê duas vezes, e manda trazer a chave. A casa de quem fez isso não esquece.'


def _alheia(E, pid, a):
    import oficio
    if _m(E, pid, 'oficina_propria'): sys.exit('dono de casa não é tratado como oficial: isto é para quem não tem oficina. Nada mudou.')
    n = min(6, _num(a[0] if a else '2', 'blocos')); p = estado.presente(E, pid, 'servir na bancada alheia'); f = next((k for k, q in sorted(E['gente'].items()) if _vivo(E, k) and q['lugar'] == p['lugar'] and q.get('papel') == 'ferreiro' and k != pid and not estado.fora(E, k)), None)
    if not f: sys.exit('não há ferreiro com nome aqui. Nada mudou.')
    r = oficio.jornal(E, pid, n); c = dict(_m(E, pid, 'alheia') or {}); t = c.get(f, 0) + r['feitos']; ef = []; L = [r['texto']]
    if t >= Q.VOLTA['alheia'] and c.get(f, 0) < Q.VOLTA['alheia']:
        pg = next((z for z, v in sorted((_m(E, f, 'caderno') or {}).items()) if v and z.split('/')[0] in ('liga', 'comb') and not _sabe(E, pid, z)), None); tx = (_m(E, f, 'caderno') or {}).get(pg, {}).get('t') if pg else None
        if not pg: pg, tx = f'liga/jeito-de-{f}', f'O jeito de {_nm(E, f)}: esfria a ponta antes do fio, e não diz isso a freguês.'
        ef += _aprende(E, pid, pg, tx or f'Vista na bancada de {_nm(E, f)}.'); L.append(f'{_nm(E, f)} faz uma coisa que não conta, e desta vez você estava ao lado: {tx or pg}')
    c[f] = t; _ap(E, 'trabalhar', ef + [_poe(pid, 'alheia', c)], pid, f"{p['nome']}, na bancada de {_nm(E, f)}"); return '\n'.join(L + ([f"{t} de {Q.VOLTA['alheia']} blocos ao lado de {_nm(E, f)}."] if t < Q.VOLTA['alheia'] else []))
def _c_avisa(E, pid, a):
    import ato; x = _m(E, pid, 'sem_oficina'); en = copy.deepcopy(_m(E, pid, 'encomendas') or {}); ab = [q for q in en.get('L') or [] if isinstance(q.get('ate'), int)]
    if not x or not ab or x.get('avisou'): sys.exit('não há freguês a avisar. Nada mudou.')
    p = estado.presente(E, pid, 'avisar a freguesia'); ato.passa(E, pid, 1, 'esperar', texto=f"{p['nome']} avisa a freguesia"); en = copy.deepcopy(_m(E, pid, 'encomendas') or {})
    for q in en.get('L') or []:
        if isinstance(q.get('ate'), int): q['ate'] += Q.VISITA['prazo']
    _ap(E, 'servico', [_poe(pid, 'encomendas', en), _poe(pid, 'sem_oficina', dict(_m(E, pid, 'sem_oficina'), avisou=True))], pid, 'a freguesia sabe onde o achar'); return f"Quem encomendou sabe onde o achar, e dá mais {Q.VISITA['prazo']} dias."


# ==================== 7.7 O DEGREDO ====================
def bane_ef(E, pid, lid, por, dias): return [_poe(pid, 'degredo', {**(_m(E, pid, 'degredo') or {}), lid: dict(por=por, desde=_d(E), ate=_d(E) + dias if dias else None, guarda=None, modo=None)})]
def _degredo_ef(E, pid, lid): x = {k: v for k, v in (_m(E, pid, 'degredo') or {}).items() if k != lid}; return [_poe(pid, 'degredo', x or None)]
def _volta_do_degredo(E, pid, lid, como):
    x = (_m(E, pid, 'degredo') or {}).get(lid) or {}; import noticias; ef = _degredo_ef(E, pid, lid) + noticias.nova(E, lid, f"{_nm(E, pid)} pode voltar {estado.ao_nome(_nm(E, lid))}", 1, ('lei',), quem=pid); t = f'O degredo {estado.de(E, lid)} acabou: {como}'
    g = x.get('guarda')
    if g and _vivo(E, g): t += f' {_nm(E, g)} devolve a chave da oficina.'
    _ap(E, 'variedade', ef, pid, f"{_nm(E, pid)}: o degredo {estado.de(E, lid)} acabou"); _nota(E, t); return t
def _marco(E, pid, lid):
    """o povoado mais perto que não o baniu: por estrada aberta; se a neve fechou todas, pela fechada"""
    import regiao
    return next((l for ab in (True, False) for l, n in sorted(regiao.saltos(E, lid, ab).items(), key=lambda y: (y[1], y[0])) if n >= 1 and regiao.povoado(E, l) and l not in _degredos(E, pid)), None) if regiao.tem(E) else None
def _porta_do_degredo(E, pid, lid, leva=True, **m):
    """(efeitos, a frase) de quem sairia livre num lugar que o baniu: passado o prazo, fica fora do muro, no povoado mais perto; dentro do prazo, tem ao menos `folga` dias para sair. Sem isto a cela e o degredo se comem sem fim"""
    x = _degredos(E, pid).get(lid); d = _d(E)
    if not x: return [], ''
    y = dict({k: v for k, v in x.items() if k not in ('dentro', 'as_escondidas')}, folga=d + Q.BANE['folga'], **m); viz = _marco(E, pid, lid) if d - x['desde'] >= Q.BANE['sai'] else None; ef = [_poe(pid, 'degredo', {**_m(E, pid, 'degredo'), lid: y})]
    if not viz: return ef, f" O degredo {estado.de(E, lid)} ainda vale: tem até o Dia {max(y['folga'], x['desde'] + Q.BANE['sai'])} para sair."
    import viagem
    ef += [['pessoa', pid, 'lugar', 'poe', viz], _poe(pid, 'conheceu', sorted(viagem.conhecidos(E, pid) | {viz}))]; return ef, (' A guarda o leva até fora do muro' if leva else ' Passa o muro antes do sol') + f': o degredo {estado.de(E, lid)} ainda vale. Está {estado.em(E, viz)}.'
def _guarda_pega(E, pid, lid, g, t):
    """o banido achado dentro do muro: a cela; e, se a pena não é cela (já caiu demais, ou outro responde por ele), a rua. A multa de um degredo é uma por semana, e ninguém dorme na vila que o baniu"""
    x = _degredos(E, pid)[lid]; d = _d(E); ja = x.get('multado') is not None and d - x['multado'] < 7 and len([k for k in graves(E, pid) if k != 'cela']) >= Q.FREIO['graves']
    ef = [] if ja else prende(E, pid, lid, g, 'voltou do degredo sem licença')
    if any(y[:3] == ['pessoa', pid, 'marca.detido'] and y[4] for y in ef): _ap(E, 'reino', ef, pid, t, lid); return 'É cela: `tramas.py cela`.'
    e2, fora = _porta_do_degredo(E, pid, lid, **({'multado': d} if any(y[:3] == ['pessoa', pid, 'marca.nos'] for y in ef) else {})); _ap(E, 'reino', ef + e2, pid, t, lid); return ('Desta vez não há cela.' if ja or not ef else 'Não é cela: outro responde, ou é multa (`tramas.py servico`).') + fora
def _degredo_vira(E, pid):
    d = _d(E)
    for lid, x in list((_m(E, pid, 'degredo') or {}).items()):
        if lid not in E['lugares'] or not isinstance(x, dict): _ap(E, 'variedade', _degredo_ef(E, pid, lid), pid, 'o degredo de lugar nenhum'); continue
        if x.get('ate') is not None and d >= x['ate']: _volta_do_degredo(E, pid, lid, 'a data chegou. A vila olha uns dias antes de comprar.'); continue
        if x.get('por') and not _vivo(E, x['por']): _volta_do_degredo(E, pid, lid, 'quem baniu caiu, e os banidos voltam todos no mesmo mês.'); continue
        n = d - x['desde']; p = _p(E, pid); aqui = p['lugar'] == lid and not estado.fora(E, pid)
        if n == Q.BANE['sai'] and not x.get('guarda') and _m(E, pid, 'oficina_propria') == lid: [_nota(E, t) for t in tira_oficina(E, pid, 'tomada', x.get('por') or 'lugar')]
        if x.get('modo') == 'aberta' and x.get('guarda') and d % 7 == 0 and _vivo(E, x['guarda']): _ap(E, 'variedade', [['pessoa', x['guarda'], 'treino.forja', 'soma', 6]], x['guarda'], f"{_nm(E, x['guarda'])} toca a oficina de {p['nome']}")
        if aqui and n > Q.BANE['sai'] and d > x.get('folga', -1) and not _cela(E, pid): t = _guarda_pega(E, pid, lid, 3 if x.get('dentro') else 2, f"a guarda acha {p['nome']} dentro do muro"); _nota(E, f"A guarda o achou dentro do muro {estado.de(E, lid)}. {t}"); return
        if n > Q.BANE['sai'] and n % Q.VISITA['marco'] == 0 and not aqui and _perto(E, pid, lid):
            k = next((k for k in sorted(E['gente'], key=lambda k: (-_afeto(E, k, pid)[0], k)) if _vivo(E, k) and k != pid and _p(E, k)['lugar'] == lid and (_afeto(E, k, pid)[0] >= Q.VISITA['grato'] or _laco(E, k, pid)) and k not in (x.get('viu') or [])), None); lv = estado.da_etapa('lacos_var')
            if k: _ap(E, 'variedade', (lv.visto_ef(E, k) if lv else []) + [_poe(pid, 'degredo', {**_m(E, pid, 'degredo'), lid: dict(x, viu=(x.get('viu') or []) + [k])})], pid, f"{_nm(E, k)} vai ao marco ver {p['nome']}"); _nota(E, f'No marco, do lado de fora do muro: {_nm(E, k)} veio vê-lo, e trouxe pão de lá.')


def _c_degredo(E, pid, a):
    D = _degredos(E, pid)
    if not D: sys.exit('Não há degredo contra você. Nada mudou.')
    d = _d(E); p_l = _p(E, pid)['lugar']; lid = next((k for k in D if k in a), None) or next(iter(D)); x = D[lid]; a = [y for y in a if y != lid]
    if not a: return '\n'.join(f"**Degredo** {estado.de(E, k)}, por {_nm(E, v['por']) if v.get('por') else 'ordem do lugar'}: " + (f"até o Dia {v['ate']}" if v.get('ate') else 'sem data') + (f"; tem até o Dia {max(v['desde'] + Q.BANE['sai'], v.get('folga', 0))} para sair" if d - v['desde'] < Q.BANE['sai'] or p_l == k and d <= v.get('folga', -1) else '') + (f"; {_nm(E, v['guarda'])} guarda a oficina, {v['modo']}" if v.get('guarda') else '') + '.' for k, v in D.items()) + '\nAs voltas: ' + ' · '.join(Q.DEGREDO.values()) + f'. De noite: `tramas.py entra {lid}`.'
    v = a[0].lower()
    if v == 'guarda':
        if len(a) < 3 or a[2] not in ('fechada', 'aberta'): sys.exit('`degredo guarda PESSOA fechada|aberta`. Nada mudou.')
        k = _acha(E, a[1])
        if k == pid or _afeto(E, k, pid)[0] < Q.BANE['guarda'] and not _laco(E, k, pid): sys.exit(f'{_nm(E, k)} não aceita a chave. Nada mudou.')
        if d - x['desde'] >= Q.BANE['sai']: sys.exit('os sete dias passaram. Nada mudou.')
        _ap(E, 'servico', [_poe(pid, 'degredo', {**_m(E, pid, 'degredo'), lid: dict(x, guarda=k, modo=a[2])})], pid, f"{_nm(E, k)} fica com a chave da oficina"); return f"{_nm(E, k)} pendura a chave no pescoço. " + ('A oficina espera, e a semana sai da sua bolsa.' if a[2] == 'fechada' else 'O fogo não apaga: a mão dela vai melhorar.')
    if v == 'perdao':
        k = _acha(E, a[1]) if len(a) > 1 else sys.exit('quem pede por você? `degredo perdao PESSOA`. Nada mudou.')
        if _p(E, k).get('papel') not in Q.FIADOR['cargos'] or k == x.get('por') or _afeto(E, k, pid)[0] < Q.FIADOR['afeto']: sys.exit(f'{_nm(E, k)} não pede isso ao senhor. Nada mudou.')
        if x.get('por') and _afeto(E, x['por'], pid)[1] >= 40: sys.exit(f"{_nm(E, x['por'])} não ouve ninguém sobre isso. Nada mudou.")
        if d - x['desde'] < 28: sys.exit(f"é cedo: o senhor só ouve a partir do Dia {x['desde'] + 28}. Nada mudou.")
        _ap(E, 'servico', no_ef(E, pid, 'fianca', k, 0, Q.FIADOR['dias'])[0], pid, f"{_nm(E, k)} pede por {_nm(E, pid)}"); return _volta_do_degredo(E, pid, lid, f'{_nm(E, k)} pediu por você.')
    if v == 'culpa':
        k = _acha(E, a[1]) if len(a) > 1 else sys.exit('quem assume? `degredo culpa PESSOA`. Nada mudou.')
        if k == pid or _afeto(E, k, pid)[0] < Q.BANE['culpa'] or _p(E, k).get('papel') == 'criança' or _p(E, k)['lugar'] != lid: sys.exit(f'{_nm(E, k)} não assume isso por você. Nada mudou.')
        import regiao; fora = next((l for l, n in sorted(regiao.saltos(E, lid).items(), key=lambda y: (y[1], y[0])) if n >= 1 and regiao.povoado(E, l)), None); ef = [_poe(k, 'degredo', {lid: dict(por=x.get('por'), desde=d, ate=x.get('ate') or d + 364, guarda=None, modo=None)})] + ([['pessoa', k, 'lugar', 'poe', fora]] if fora else [])
        for q in [q for q in _sangue(E, k) if q != pid][:3]: ef += _farpa(E, q, 'outro_lado', 4, ef, k)
        _ap(E, 'servico', ef, pid, f"{_nm(E, k)} assume a culpa de {_nm(E, pid)}"); return _volta_do_degredo(E, pid, lid, f'{_nm(E, k)} assumiu a culpa em voz alta, e saiu pela porta.')
    sys.exit(f'`degredo` não faz "{a[0]}" (guarda, perdao, culpa). Nada mudou.')
def _c_entra(E, pid, a):
    lid = a[0] if a else ''; D = _degredos(E, pid)
    if lid not in D: sys.exit(f'não há degredo {"de " + lid if lid else ""}: entra-se pela porta. Nada mudou.')
    cd = Q.BANE['entra'] + E['lugares'][lid].get('guarda', 0) // 10
    _ap(E, 'viagem', [_poe(pid, 'degredo', {**_m(E, pid, 'degredo'), lid: dict(D[lid], as_escondidas=_d(E) + 7)})], pid, f"{_nm(E, pid)} decide entrar {estado.em(E, lid)} de noite")
    return f"Vá até lá como sempre (`viagem.py`): na chegada, Agilidade contra {cd} ({round(100 * _chance(E, pid, 'Agilidade', cd))}%). Passou: até o dia virar, uma coisa e uma pessoa. Pego: " + ('cela, grau 3.' if len([k for k in graves(E, pid) if k != 'cela']) < Q.FREIO['graves'] else f"multa de {Q.FREIO['multa']}, e a rua.")
@G.em('viagem.recusa', ordem=30)
def _nao_parte(E, pid, estrada=None, destino=None):
    if not G.vale(E): return None
    if _cela(E, pid) and not _DENTRO[0]: return f"{_nm(E, pid)} está na cela {estado.de(E, _cela(E, pid)['onde'])}: `tramas.py cela`"
    x = _degredos(E, pid).get(destino)
    if x and _d(E) - x['desde'] >= Q.BANE['sai'] and x.get('as_escondidas', -1) < _d(E): return f"o degredo {estado.de(E, destino)} ainda vale" + (f" até o Dia {x['ate']}" if x.get('ate') else '') + f': às claras, a guarda fecha a porta. De noite: `tramas.py entra {destino}`'
@G.em('viagem.chega', ordem=30)
def _chegou(E, pid):
    if not G.vale(E): return []
    lid = _p(E, pid)['lugar']; x = _degredos(E, pid).get(lid); L = []
    if x and x.get('as_escondidas') is not None:
        cd = Q.BANE['entra'] + E['lugares'][lid].get('guarda', 0) // 10; ok, t = _rola(E, f'entrar {estado.em(E, lid)} sem ser visto', 'Agilidade', cd, quem=pid); L.append(t); y = {k: v for k, v in x.items() if k != 'as_escondidas'}
        _ap(E, 'viagem', [_poe(pid, 'degredo', {**_m(E, pid, 'degredo'), lid: dict(y, dentro=_d(E))})], pid, f"{_nm(E, pid)} passa o muro" if ok else f"{_nm(E, pid)} chega ao muro, e há lanterna")
        L.append('Está dentro. Até o dia virar: uma coisa, uma pessoa.' if ok else 'PEGO no muro. ' + _guarda_pega(E, pid, lid, 3, f"a guarda pega {_nm(E, pid)} no muro"))
        if _p(E, pid)['lugar'] != lid: return L
    for i, n in _nos(E, pid).items():
        if (n.get('leva') or {}).get('para') == lid: L.append(f'O pacote é para cá: `tramas.py servico {i}`.')
    s = _m(E, pid, 'sem_oficina')
    if s and s['onde'] == lid and s.get('entrou') and not s.get('viu'):
        t = Q.ACHA.get(s.get('achou'), ''); _ap(E, 'variedade', [_poe(pid, 'sem_oficina', dict(s, viu=True))], pid, 'a porta da oficina velha')
        L.append(f"Na sua porta, outro nome: {_nm(E, s['quem'])}." + (f' Dizem que achou lá dentro {t}.' if t else '') if s['quem'] != 'lugar' else 'A sua oficina está fechada. A chave está na taverna.')
    return L


def _c_acolhida(E, pid, a):
    D = _degredos(E, pid); p = _p(E, pid)
    if not D: sys.exit('A acolhida é para quem foi banido. Nada mudou.')
    if _hist(E, pid).get('acolheu') == min(v['desde'] for v in D.values()): sys.exit('uma acolhida por degredo. Nada mudou.')
    estado.presente(E, pid, 'pedir acolhida'); lid, x = next(iter(D.items())); s = _senhor(E, p['lugar']); b = E['lugares'][lid].get('casa')
    if not s or _p(E, s).get('papel') not in ('senhor', 'nobre') or E['lugares'][p['lugar']].get('casa') == b or not _ate(E, p['lugar'], lid, Q.ACOLHE['estradas']): sys.exit('não há aqui senhor de outra casa que o acolha contra quem o baniu. Nada mudou.')
    if not a: return f'{_nm(E, s)} ouve quem baniu, e sorri. ' + ' · '.join(f'`acolhida {k}`: {t}' for k, t in Q.ACOLHIDA.items())
    h = _hist_ef(E, pid, acolheu=min(v['desde'] for v in D.values()))
    if a[0] == 'bancada':
        if _m(E, pid, 'oficina_propria') or E['lugares'][p['lugar']].get('oficina') is None: sys.exit('não há bancada a dar, ou já tem uma. Nada mudou.')
        _ap(E, 'servico', h + [_poe(pid, 'oficina_propria', p['lugar']), _poe(pid, 'oficina_paga', _d(E) + Q.ACOLHE['bancada']), _poe(pid, 'emprestada', dict(onde=p['lugar'], de=s, ate=_d(E) + Q.ACOLHE['bancada']))], pid, f"{_nm(E, s)} dá uma bancada a {p['nome']}"); return f"Uma bancada, até o Dia {_d(E) + Q.ACOLHE['bancada']}, sem pagar. Depois, {_nm(E, s)} pede uma coisa."
    if a[0] == 'cor':
        _ap(E, 'servico', h + [_poe(pid, 'cor', dict(casa=E['lugares'][p['lugar']].get('casa'), de=s, d=_d(E))), _poe(pid, 'degredo', {**_m(E, pid, 'degredo'), lid: dict(x, ate=None)})] + _lembra(E, s, pid, 'veste a minha cor', 3), pid, f"{p['nome']} veste a cor de {_nm(E, s)}"); return f"Veste a cor de {_nm(E, s)}. O degredo {estado.de(E, lid)} já não tem data."
    sys.exit(f'a acolhida é: {", ".join(Q.ACOLHIDA)}. Nada mudou.')
def _ate(E, a, b, n): import regiao; return regiao.saltos(E, a, so_abertas=False).get(b, 99) <= n
def _emprestada_vira(E, pid):
    x = _m(E, pid, 'emprestada')
    if _d(E) < x['ate']: return
    ef = [_poe(pid, 'emprestada', None)] + ([_poe(pid, 'oficina_propria', None), _poe(pid, 'oficina_paga', None)] if _m(E, pid, 'oficina_propria') == x['onde'] else []); ef += no_ef(E, pid, 'favor', x['de'], Q.FREIO['multa'], 0)[0] if _vivo(E, x['de']) else []
    _ap(E, 'variedade', ef, pid, 'a bancada emprestada volta ao dono'); _nota(E, f"Os {Q.ACOLHE['bancada']} dias da bancada acabaram, e {_nm(E, x['de'])} tem um pedido (`tramas.py servico`).")


# ==================== 10. A GENTE TAMBÉM CAI ====================
def _caidos(E): return [k for k in _oc(E).get('tramas/caidos') or [] if k in E['gente']]
def _fora_da_lista(E, k): L = _oc(E).get('tramas/caidos') or []; return [_ocp('tramas/caidos', [q for q in L if q != k])] if k in L else []
def _quem_cai(E):
    """[(k, a queda, onde)] de quem pode cair agora, uma por linha da tabela"""
    import regiao; L = []; eu = estado.eu(E); viz = {}
    for est, l in sorted(E['lugares'].items()):
        if l.get('tipo') == 'estrada' and l.get('bando', 0) >= Q.MUNDO_QUEDA['perigo']:
            for x in l.get('ponta') or []: viz.setdefault(x, est)
    ja = set(_caidos(E)); com = set(__import__('gente').companheiros(E, eu)) if eu else set()
    for k, p in sorted(E['gente'].items()):
        if p.get('estado') != 'vivo' or p.get('jogador') or k in ja or k in com or estado.fora(E, k) or _m(E, k, 'detido') or p.get('rival') or k.startswith('preso_'): continue
        if p.get('papel') == 'mercador' and p['lugar'] in viz and _pode_prender(E, k, 'bando'): L.append((k, 'cativo', viz[p['lugar']]))
        elif p.get('papel') == 'ferreiro' and p['moedas'] < Q.MUNDO_QUEDA['pobre'] and not _m(E, k, 'sem_oficina'): L.append((k, 'oficina', p['lugar']))
        elif p.get('papel') == 'guarda' and any(f.get('grave') for f in p.get('feridas') or []): L.append((k, 'osso', p['lugar']))
        elif p.get('papel') == 'capitão' and p['lugar'] in viz and _guerra(E, p['lugar']) and _pode_prender(E, k, 'casa'): L.append((k, 'refem', viz[p['lugar']]))
    return L
def _guerra(E, lid): import frentes; return any(f.get('molde') in ('guerra', 'trono') and lid in (f.get('onde'), f.get('alvo')) for f in frentes.ativas(E).values())


def _mundo_cai(E):
    import fila, noticias
    d = _d(E); L = _caidos(E); ult = _oc(E).get('tramas/queda_ult')
    if len(L) >= Q.FREIO['vivas'] or ult is not None and d - ult < Q.FREIO['mundo'] or d < 14: return
    xs = _quem_cai(E)
    if not xs: return
    if not fila.vez(E, 'tramas'): _ap(E, 'variedade', fila.espera_ef(E, 'tramas'), None, 'a vez das tramas'); return
    k, q, onde = estado.sorte(E, 'quedas|mundo').choice(xs); p = E['gente'][k]; ef = [_ocp('tramas/caidos', L + [k]), _ocp('tramas/queda_ult', d)] + fila.marca_ef(E, 'tramas', 'queda:' + k)
    if q in ('cativo', 'refem'):
        por = 'bando' if q == 'cativo' else 'casa'; ef.append(_poe(k, 'cativo', dict(por=por, de=None, onde=onde, d=d, disse=True, preco=max(Q.PRECO['minimo'], Q.PRENDE[por]['n'] * _diaria(E, k)), pago=0, olhou=0, vigia=Q.PRENDE[por]['vigia'])))
        t = f"{p['nome']} não chegou: está na mão de " + ('salteadores' if q == 'cativo' else 'soldados de outra casa') + f" {estado.em(E, onde)}"
    elif q == 'oficina': ef.append(_poe(k, 'sem_oficina', dict(onde=onde, por='calote', quem='lugar', d=d, parte=0, prazo=None))); t = f"{p['nome']} fechou a oficina {estado.em(E, onde)}: não havia com que pagar a semana"
    else: ef.append(_poe(k, 'fecha_torto', {next(f['parte'] for f in p['feridas'] if f.get('grave')): 1})); t = f"{p['nome']} foi ferido feio, e voltou à ronda antes do tempo"
    ef += noticias.nova(E, p['lugar'], t, 2, ('queda',), quem=k); _ap(E, 'variedade', ef, k, t, p['lugar'])
def _caidos_viram(E):
    """as quedas do mundo resolvem-se em 28 dias sem ele: paga quem lhes quer bem e tem; senão voltam com a argola, e lembram quem não pagou"""
    import noticias; d = _d(E)
    for k in _oc(E).get('tramas/caidos') or []:
        p = _p(E, k); m = p.get('marca') or {}
        if not _vivo(E, k): _ap(E, 'variedade', _fora_da_lista(E, k), None, '(segredo do Mestre) um caído a menos'); continue
        c = _cativo(E, k)
        if c:
            if d - c['d'] == 14:
                q = max([q for q in _sangue(E, k) + [q for q, a in sorted((p.get('afeto') or {}).items()) if _vivo(E, q) and (a or {}).get('a', 0) >= Q.MUNDO_QUEDA['paga']] if not _p(E, q).get('jogador')] or [None], key=lambda q: (_p(E, q).get('moedas', 0), q or ''))
                if q and _p(E, q)['moedas'] - Q.CARTA['fica'] >= c['preco']:
                    ef = _prata(E, q, -c['preco']) + _recebe(E, c, c['preco']) + [_poe(k, 'cativo', None)] + _fora_da_lista(E, k) + _lembra_npc(E, k, q, 'pagou o meu resgate', 3); _ap(E, 'variedade', ef + noticias.nova(E, p['lugar'], f"{_nm(E, q)} pagou, e {p['nome']} voltou para casa", 1, ('queda',), ja=ef, quem=k), k, f"{p['nome']} volta, com o resgate pago", p['lugar'])
            elif d - c['d'] >= Q.FREIO['dias']:
                q = next((q for q in _sangue(E, k) if not _p(E, q).get('jogador')), None); ef = [_poe(k, 'cativo', None), _poe(k, 'sinal_pele', dict(m.get('sinal_pele') or {}, grilhao=dict(d=d, por=c['por'], solto=False)))] + _fora_da_lista(E, k) + (_lembra_npc(E, k, q, 'não foi me buscar', -3) if q else [])
                _ap(E, 'variedade', ef + noticias.nova(E, p['lugar'], f"largaram {p['nome']} na estrada, com a argola no pulso. " + (f"{_nm(E, q)} não foi buscar" if q else 'Ninguém foi buscar'), 2, ('queda',), ja=ef, quem=k), k, f"{p['nome']} volta sozinho", p['lugar'])
        elif m.get('sem_oficina'):
            if d - m['sem_oficina']['d'] >= Q.FREIO['dias']:
                n = _semanas(E, m['sem_oficina']); ef = _fora_da_lista(E, k) + [_poe(k, 'sem_oficina', None)]; ok = p['moedas'] >= n; ef += _prata(E, k, -n) + _caixa_de(E, m['sem_oficina']['onde'], n) if ok else []
                _ap(E, 'variedade', ef + noticias.nova(E, p['lugar'], f"{p['nome']} " + ('acendeu a forja de novo' if ok else 'trabalha agora na forja de outro'), 1, ('queda',), ja=ef, quem=k), k, f"a oficina de {p['nome']}: a conta", p['lugar'])
        else:
            if any(f.get('grave') for f in p.get('feridas') or []) and d % 2: _ap(E, 'variedade', [_poe(k, 'forcou', d)], k, '(segredo do Mestre) a ronda com a ferida aberta')
            _osso(E, k)
            if not any(f.get('grave') for f in _p(E, k).get('feridas') or []): _ap(E, 'variedade', _fora_da_lista(E, k), None, '(segredo do Mestre) um caído a menos')
def _lembra_npc(E, k, de, t, n): return [['pessoa', k, 'memoria', 'junta', dict(dia=_d(E), de=de, o_que=t, peso=n)]]
def _c_resgata(E, pid, a):
    k = _acha(E, a[0]) if a else sys.exit('resgatar quem? `resgata PESSOA`. Nada mudou.'); c = _cativo(E, k); p = _p(E, pid)
    if not c or c.get('meu') or k == pid: sys.exit(f'{_nm(E, k)} não está na mão de ninguém. Nada mudou.')
    if not c['preco']: sys.exit('quem o prende não quer prata. Nada mudou.')
    estado.presente(E, pid, 'pagar um resgate')
    if p['lugar'] not in ((E['lugares'].get(c['onde']) or {}).get('ponta') or [c['onde']]): sys.exit(f"paga-se numa ponta da estrada: {', '.join(_nm(E, x) for x in (E['lugares'].get(c['onde']) or {}).get('ponta') or [c['onde']])}. Nada mudou.")
    n = _falta(c)
    if p['moedas'] < n: sys.exit(f"o preço é {n} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
    ef = _prata(E, pid, -n) + _recebe(E, c, n) + [_poe(k, 'cativo', None)] + _fora_da_lista(E, k); ef += _lembra(E, k, pid, 'pagou o meu resgate', 4); lv = estado.da_etapa('lacos_var'); ef += lv.grato_ef(E, k, 3, f'os {n} de prata do resgate', ef) if lv else []
    s = _m(E, pid, 'sinal_pele') or {}
    if s.get('grilhao') and not s['grilhao'].get('solto'): ef.append(_poe(pid, 'sinal_pele', dict(s, grilhao=dict(s['grilhao'], solto=True))))
    _ap(E, 'servico', ef, pid, f"{p['nome']} paga {n} de prata pelo resgate de {_nm(E, k)}"); return f"{_nm(E, k)} volta na mesma noite. Deve-lhe isso, e sabe."


# ==================== os pontos que faltam ====================
@G.em('ato.tranca', ordem=50)
def _tranca(E):
    if not G.vale(E) or _DENTRO[0]: return None
    pid = _eu(E)
    if not pid: return None
    c = _cativo(E, pid)
    if c: return f"{_nm(E, pid)} está na mão {_dos(E, c)}, {estado.em(E, c['onde'])}: `tramas.py cativo` diz o que se pode fazer. Nada mudou."      # a frase inteira, com o ponto: quem chama só a repete
    if (x := _cela(E, pid)): return f"{_nm(E, pid)} está na cela {estado.de(E, x['onde'])}: `tramas.py cela` diz o que se pode fazer. Nada mudou."
@G.em('bloco')
def _no_bloco(E, pid, esforco=None, dorme=None):
    """preso, o dia sem trabalho vale repouso (estado.fora diz ermo, e não é); com ferida grave aberta, o bloco pesado conta para o osso"""
    if not G.vale(E): return []
    p = E['gente'][pid]; ef = []; m = p.get('marca') or {}
    if m.get('cativo') and esforco != 'pesado': ef.append(_poe(pid, 'ermo_dia', None))
    if dorme == 'chao' and ((m.get('sequela') or {}).get('tronco') or {}).get('arrimo') and p['corpo']['cansaco'] > 1: ef.append(['pessoa', pid, 'cansaco', 'soma', 1])      # a cinta, vestida
    if esforco == 'pesado' and any(f.get('grave') for f in p.get('feridas') or []) and m.get('forcou') != _d(E): ef.append(_poe(pid, 'forcou', _d(E)))
    return ef
@G.em('viagem.encontro', ordem=60)
def _patrulha(enc, E, pid, v):
    x = _m(E, pid, 'patrulha') if G.vale(E) and enc else None
    return False if x and x['ate'] >= _d(E) and enc.get('tipo') in ('guarda', 'patrulha') else enc
@G.em('fala.conta', ordem=60)
def _na_fala(E, pid, ouvinte, degrau, jeito=None):
    if not G.vale(E): return []
    s = (_m(E, pid, 'sinal_pele') or {}).get('ferro')
    if s and ouvinte in E['gente'] and _afeto(E, ouvinte, pid)[0] < 40 or s and ouvinte is None:
        pa = _p(E, ouvinte).get('papel')
        if pa in ('guarda', 'escriba', 'mercador') and degrau in ('grande', 'absurdo'): return [(Q.MARCA_N['ferro_mal'], 'viu a mão ferrada')]
        if pa == 'ladino' or _m(E, ouvinte or '', 'detido'): return [(Q.MARCA_N['ferro_bem'], 'viu a mão ferrada, e reconhece')]
    return []
@G.em('missao.fim', ordem=60)
def _feito_de_fora(E, mid, pid, ja=()):
    """a missão do lugar que o baniu, cumprida de fora: a notícia vai na boca de outro, e a porta abre"""
    if not G.vale(E) or not _p(E, pid).get('jogador'): return []
    m = (E['mundo'].get('missoes') or {}).get(mid) or {}; l = _p(E, m.get('de')).get('lugar') or m.get('onde')
    if l in _degredos(E, pid): _nota(E, f'Contaram {estado.em(E, l)} o que você fez por eles, de fora: o degredo acabou.'); return _degredo_ef(E, pid, l)
    return []
@G.em('peca.vendida', ordem=59)
def _jurou(E, pid, iid, lid):
    """solto por uma casa em guerra, jurou não armar quem luta contra ela: vender arma ou armadura na praça do outro lado, com a guerra em pé, quebra a jura"""
    x = _m(E, pid, 'jura_casa') if G.vale(E) else None
    if not x or x['ate'] < _d(E) or (E['itens']['itens'].get(iid) or {}).get('tipo') not in ('arma', 'armadura', 'escudo') or (E['lugares'].get(lid) or {}).get('casa') in (None, x['casa']) or not _guerra(E, lid): return []
    v = estado.da_etapa('reinos_vida'); _ap(E, 'reino', [_poe(pid, 'jura_casa', None)] + (v.procura(E, pid, TERRA, 2, 'quebrou a jura que o soltou') if v and hasattr(v, 'procura') else []), pid, f"{_nm(E, pid)} quebra a jura: a arma serve à guerra"); return ['A arma vai para a guerra, e a jura que o soltou está quebrada: procurado.']
@G.em('peca.vendida', ordem=60)
def _metade(E, pid, iid, lid):
    x = _m(E, pid, 'socio') if G.vale(E) else None
    if not x or x['onde'] != lid or not _vivo(E, x['quem']): return []
    it = E['itens']['itens'].get(iid) or {}; n = min(_p(E, pid)['moedas'], int(_valor(it) * Q.SOCIO['parte']))
    if n < 1: return []
    _ap(E, 'venda', _prata(E, pid, -n) + _prata(E, x['quem'], n), pid, f"a parte de {_nm(E, x['quem'])}, dois nomes na porta"); return [f"A parte de {_nm(E, x['quem'])}, {Q.SOCIO['diz'].lower()}: {n} de prata."]
@G.em('heranca', ordem=70)
def _herda(E, morto, herdeiro):
    """a dívida de Belogar vai ao herdeiro, com o mesmo dono (a fiança morre com quem a pediu)"""
    if not G.vale(E) or estado.da_etapa('reinos_leis') and __import__('reinos').vale(E): return []      # as leis dos reinos já passam o cordão inteiro
    ns = {i: n for i, n in _nos(E, morto).items() if _devido(n)}
    if not ns: return []
    nos = copy.deepcopy(_m(E, herdeiro, 'nos') or {})
    for n in ns.values(): nos[_no_livre(nos)] = dict(n, d_morto=morto)
    return [_poe(herdeiro, 'nos', nos), _poe(morto, 'nos', None)]


# ==================== o que o tramas.py chama ====================
def virada(E):
    if not G.vale(E): return
    pid = _eu(E)
    for k in [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('marca') and (p['marca'].get('cativo') or p['marca'].get('detido')) and k != pid]:
        c = _cativo(E, k); x = _m(E, k, 'detido')
        if c and c.get('meu'): _meu_vira(E, pid, k) if pid == c['de'] else _ap(E, 'variedade', [_poe(k, 'cativo', None)], k, f"{_nm(E, k)} está solto")
        elif c and c.get('com'): _cativo_vira(E, k)
        elif x and 'viu' in x and _d(E) >= x['ate']: _solta_cela(E, k, 'os dias acabaram.')
        elif c and _d(E) - c['d'] >= Q.FREIO['dias'] + 1 and k not in _caidos(E): _ap(E, 'variedade', [_poe(k, 'cativo', None)], k, f"{_nm(E, k)} está solto")
    if pid:
        if (c := _cativo(E, pid)): _cativo_vira(E, pid)
        elif _cela(E, pid): _cela_vira(E, pid)
        if _vivo(E, pid):
            _osso(E, pid)
            if _m(E, pid, 'nos') or any(k.startswith('tramas/credor/') for k in _oc(E)): _dividas_vira(E, pid)
            if _m(E, pid, 'sem_oficina'): _oficina_vira(E, pid)
            if _m(E, pid, 'emprestada'): _emprestada_vira(E, pid)
            if _m(E, pid, 'degredo'): _degredo_vira(E, pid)
            _prazos(E, pid)
    if _oc(E).get('tramas/caidos'): _caidos_viram(E)
    _mundo_cai(E)
def _prazos(E, pid):
    """a desforra que não veio, a desculpa que se confere, a arma do serviço que volta em notícia, o papel que alguém rasgou, a morte pela arma feita preso"""
    import noticias; d = _d(E); O = _oc(E); x = _m(E, pid, 'desforra')
    if x and d > x['ate']: _ap(E, 'variedade', [_poe(pid, 'desforra', None)] + _farpa(E, x['a'], 'palavra', 5), pid, 'a peça da desforra não veio'); _nota(E, f"O prazo da desforra passou. {_nm(E, x['a'])} não esquece palavra.")
    for k in [k for k in O if k.startswith(('tramas/mentiu/', 'tramas/lamina/', 'tramas/rasgou/')) and isinstance(O[k], int) and O[k] <= d]:
        t, q = k.split('/')[1:3]; ef = [_ocp(k, None)]
        if t == 'mentiu' and _vivo(E, q) and estado.sorte(E, k).randrange(2): ef += _farpa(E, q, 'mentira', 3); _nota(E, f'{_nm(E, q)} soube que a desculpa não era a verdade.')
        if t == 'rasgou' and _vivo(E, q):                     # o favor grande da área 14: um troco que um dia ele pede
            lv = estado.da_etapa('lacos_var'); v = lv.vinc(E, q, ef) if lv else None
            if v and not v['favor'].get('devo'): lv._troco_ef(E, q, v); ef += lv._grava(E, q, v, ef)
            _nota(E, f'Descobre-se tarde: quem comprou a sua dívida, e a rasgou, foi {_nm(E, q)}.' + (' Um troco você deve, e um dia será pedido.' if v else ''))
        if t == 'lamina' and q in E['itens']['itens']: it = E['itens']['itens'][q]; l = _p(E, it.get('dono')).get('lugar') or _p(E, pid)['lugar']; ef += noticias.nova(E, l, f"acharam {it['nome']} ao pé de um homem que ninguém conhecia", 2, ('crime',)); G.avisa('peca.feito', E, q, 'apareceu ao pé de um morto', l)
        _ap(E, 'variedade', ef, pid, '(segredo do Mestre) uma conta com data')
    r = O.get(f'tramas/guarda/{pid}')
    if r and d >= r['d']: ef, t = _guarda_paga(E, pid, r); _ap(E, 'mestre', [_ocp(f'tramas/guarda/{pid}', None)] + ef, pid, 'quem dormiu na noite certa'); _nota(E, t)
    if _m(E, pid, 'calar'):
        ef, t = _calou(E, pid); _ap(E, 'variedade', ef, pid, 'a palavra de calar'); t and _nota(E, t)
    if _m(E, pid, 'oficial_q'): _oficial_vira(E, pid)
    if d % 28 == 0:
        for est, r in sorted((O.get('tramas/armou') or {}).items()):
            if not r or not r.get('n') or r.get('mao') != pid or estado.sorte(E, f'quedas|morto|{est}').randrange(3): continue
            ps = (E['lugares'].get(est) or {}).get('ponta') or []; q = next((k for k, p in sorted(E['gente'].items()) if _vivo(E, k) and p['lugar'] in ps and not p.get('jogador') and not _laco(E, k, pid) and p.get('papel') in ('lavrador', 'mercador', 'caçador', 'mineiro', 'taverneiro')), None)
            if q: ef = _farpa(E, q, 'mao_armada', 3); _ap(E, 'variedade', ef + noticias.nova(E, _p(E, q)['lugar'], f'mataram na estrada um irmão de {_nm(E, q)}, com arma nova e boa', 2, ('estrada',), ja=ef), pid, f'uma arma feita preso mata {estado.em(E, est)}'); _nota(E, f'Na estrada mataram um irmão de {_nm(E, q)}. A arma era nova, e o martelado, dizem, era seu.'); break
def _corta(t, n=90):
    b = t.encode()[:n]; return t if len(t.encode()) <= n else b[:n - 3].decode(errors='ignore').rstrip() + '…'
def mesa(E):
    """uma linha, até 90 bytes: a queda de agora"""
    pid = _eu(E) if G.vale(E) else None
    if not pid: return []
    c = _cativo(E, pid); x = _cela(E, pid); s = _m(E, pid, 'sem_oficina'); D = _degredos(E, pid); t = ''
    if c: t = f"**Cativo** {_dos(E, c)}: " + ('a porta está aberta' if c.get('livre') else (f'faltam {_falta(c)}; ' if c['preco'] else '') + f'fuga contra {_fuga(E, pid)}')
    elif x: t = f"**Na cela** até o Dia {x['ate']}: `tramas.py cela`"
    elif D: k = next(iter(D)); t = f"**Degredo** {estado.de(E, k)}" + (f" até o Dia {D[k]['ate']}" if D[k].get('ate') else ', sem data')
    elif s: t = f"**Sem oficina** ({s['por']}): `tramas.py oficina`"
    elif (f := {k: n for k, n in (_m(E, pid, 'fecha_torto') or {}).items() if n >= Q.TORTO['avisa']}): k = max(f, key=lambda k: f[k]); t = f"{_onde_doi(k)} está fechando torto ({min(f[k], 7)} de 7)"
    else:
        v = [n for n in _nos(E, pid).values() if _devido(n) and n['vence'] <= _d(E)]
        if v: t = f"Deve {_devido(v[0])} a {_nm(E, v[0]['de'])}: venceu (`tramas.py servico`)"
    return [_corta(t)] if t else []
def voce(E, pid=None):
    pid = pid or (_eu(E) if G.vale(E) else None)
    if not G.vale(E) or not pid: return []
    m = _m(E, pid); L = list(_seq_diz(E, pid)); s = m.get('sinal_pele') or {}
    L += [f"{_cap(Q.MARCAS[k]['nome'])}: {Q.MARCAS[k]['fecha'] if not s[k].get('solto') else 'o peso saiu dela, a marca fica'}; {Q.MARCAS[k]['abre']}." for k in Q.MARCAS if s.get(k)]
    return L + [_no_diz(E, pid, i, n) for i, n in _nos(E, pid).items()]
def retomar(E):
    pid = _eu(E) if G.vale(E) else None
    if not pid: return []
    if _cativo(E, pid): return _cativo_diz(E, pid)[:2]
    if _cela(E, pid): return _cela_diz(E, pid)[:2]
    return [f"Caídos do mundo que ele pode buscar: {', '.join(_nm(E, k) for k in _caidos(E) if _cativo(E, k))}."] if any(_cativo(E, k) for k in _caidos(E)) else []
def so_mestre(E):
    """o que só o Mestre lê: o defeito de quem divide a cela, o captor de verdade, o que o ocupante achou"""
    if not G.vale(E): return []
    pid = _eu(E); L = []
    if not pid: return L
    x = _cela(E, pid); c = _cativo(E, pid)
    if x and x.get('com'): r = _segredo('NAO_CONTA').get(x['com'][0]); L += [f"A cela: {_nm(E, x['com'][1]) if x['com'][1] else x['com'][0]}: {r[0]}"] if r else []
    if c and (o := _oculto(E, pid, c)): L.append('O captor não é quem parece: ordem de fora. Sinais: ' + '; '.join(o) + '.')
    return L
def _oculto(E, pid, c):
    r = _segredo('CAPTOR_OCULTO')
    if not r or c['por'] not in r.get('por', ()) or not any(k.startswith('caso/') and v for k, v in (_m(E, pid, 'caderno') or {}).items()): return None
    a, b = r['chance']; return r['sinais'] if estado.sorte_fixa(E, f"quedas|oculto|{pid}|{c['d']}").randrange(b) < a else None
def efeitos_entrada(E):
    """a entrada: nada cai no jogador. O mundo começa com ninguém caído; a primeira queda da gente espera a vez da fila"""
    return [('mestre', [_ocp('tramas/caidos', [])], '(segredo do Mestre) as quedas', None)] if _oc(E).get('tramas/caidos') is None else []


def _c_quedas(E, pid, a):
    L = []; c = _cativo(E, pid); x = _cela(E, pid)
    if c: L += _cativo_diz(E, pid)
    if x: L += _cela_diz(E, pid)
    if _m(E, pid, 'sem_oficina'): L.append(_c_oficina(E, pid, []))
    if _degredos(E, pid): L.append(_c_degredo(E, pid, []))
    L += voce(E, pid); G_ = [k for k in _caidos(E) if _vivo(E, k)]
    for k in G_:
        q = _cativo(E, k)
        if q: L.append(f"{_nm(E, k)} está na mão {_dos(E, q)}, {estado.em(E, q['onde'])}, há {estado.tantos(_d(E) - q['d'], 'dia')}: {_falta(q)} de prata (`tramas.py resgata {k}`), ou ir buscar.")
        elif _m(E, k, 'sem_oficina'): L.append(f"{_nm(E, k)} fechou a oficina {estado.em(E, _m(E, k, 'sem_oficina')['onde'])}.")
    ms = _meus(E, pid)
    if ms: L += [f"Preso com você: {_nm(E, k)} (Dia {_cativo(E, k)['d']}); `entrega {k} casa|solta`" for k in ms]
    return '\n'.join(L) or 'Ninguém caiu, que se saiba. Você está de pé.'
VERBOS = dict(quedas=_c_quedas, cativo=_c_cativo, cela=_c_cela, arrimo=_c_arrimo, mede=_c_mede, requebra=_c_requebra, servico=_c_servico, paga=_c_paga, papel=_c_papel, oficina=_c_oficina, avisa=_c_avisa, degredo=_c_degredo, entra=_c_entra, acolhida=_c_acolhida, pouso=_c_pouso,
              resgata=_c_resgata, entrega=_c_entrega, prende=lambda E, pid, a: leva_preso(E, pid, _acha(E, a[0])) if a else sys.exit('prender quem? `prende PESSOA`. Nada mudou.'))


def comando(E, a):
    """o texto do comando, ou None se a palavra não é desta parte. Erro de uso: sys.exit limpo"""
    if not a or a[0] not in COMANDOS + DO_MESTRE: return None
    if not G.vale(E): sys.exit('isto é da etapa da variedade, e este mundo ainda não tem o marco dela. Nada mudou.')
    a = [str(x) for x in a]
    if a[0] in DO_MESTRE: return _do_mestre(E, a[0], a[1:])
    pid = _eu(E) or sys.exit('não há personagem vivo. Nada mudou.')
    if a[0] not in ('cativo', 'cela', 'quedas', 'servico', 'paga') and (t := _tranca(E)): sys.exit(t)      # preso, só o que é da prisão (e a conta do que se deve)
    if a[0] in ('servico', 'paga') and len(a) > 1 and (t := _tranca(E)): sys.exit(t)
    if a[0] == 'requebra' or a[0] in ('cativo', 'cela') and len(a) > 1: estado.luta_aberta(E) and sys.exit(estado.luta_diz(E))
    return VERBOS[a[0]](E, pid, a[1:])


def _do_mestre(E, v, a):
    op = dict(x.split('=', 1) for x in a if '=' in x); a = [x for x in a if '=' not in x]; pid = _acha(E, a[0]) if a else sys.exit(f'`{v} PESSOA ...`. Nada mudou.')
    if v == 'preso':
        por = op.get('por'); onde = op.get('onde') or estado.onde(E, pid); de = _acha(E, op['de']) if op.get('de') else None
        if por == 'cela':
            if onde not in E['lugares']: sys.exit(f'não há o lugar "{onde}". Nada mudou.')
            _ap(E, 'mestre', prende(E, pid, onde, int(op['g']) if str(op.get('g')).isdigit() else 2, op.get('motivo', 'ordem do senhor')), pid, f'{_nm(E, pid)} é preso', onde); return '\n'.join(_cela_diz(E, pid)) if _cela(E, pid) else 'A pena virou papel, ou foi grau 1.'
        if por not in Q.PRENDE: sys.exit(f'por= {", ".join(Q.PRENDE)} ou cela. Nada mudou.')
        if onde not in E['lugares']: sys.exit(f'não há o lugar "{onde}". Nada mudou.')
        if not _pode_prender(E, pid, por, de): sys.exit('os freios não deixam: já caiu demais, ou há pouco tempo. Nada mudou.')
        if por in ('jurado', 'dono') and not de: sys.exit(f'por={por} pede de=PESSOA. Nada mudou.')
        _ap(E, 'mestre', [_poe(pid, k, None) for k in ('viagem', 'caca', 'masmorra') if _m(E, pid, k)], pid, 'a saída acaba ali'); return '\n'.join(leva_cativo(E, pid, por, de, onde))
    if v == 'solta':
        t = ' '.join(a[1:]) or 'por ordem de alguém.'
        if _cela(E, pid): return '\n'.join(_solta_cela(E, pid, t))
        if _cativo(E, pid): return '\n'.join(_sai(E, pid, t, volta=True))
        if _degredos(E, pid): return _volta_do_degredo(E, pid, next(iter(_degredos(E, pid))), t)
        sys.exit(f'{_nm(E, pid)} não está preso. Nada mudou.')
    if v == 'bane':
        lid = a[1] if len(a) > 1 else ''; n = int(a[2]) if len(a) > 2 and a[2].isdigit() else 91
        if lid not in E['lugares']: sys.exit(f'não há o lugar "{lid}". Nada mudou.')
        if len(graves(E, pid)) >= Q.FREIO['graves']: sys.exit('já caiu duas vezes: a terceira queda é dívida. Nada mudou.')
        _ap(E, 'mestre', bane_ef(E, pid, lid, _senhor(E, lid), n), pid, f'{_nm(E, pid)} é banido {estado.de(E, lid)} por {n} dias'); return f"Banido {estado.de(E, lid)} por {n} dias; {Q.BANE['sai']} para arrumar a casa: `tramas.py degredo guarda PESSOA fechada|aberta`."
    lid = _m(E, pid, 'oficina_propria') or sys.exit(f'{_nm(E, pid)} não tem oficina. Nada mudou.'); tira_oficina(E, pid, 'fogo', _acha(E, op['de']) if op.get('de') else 'lugar'); x = _m(E, pid, 'sem_oficina')      # `fogo PESSOA de=QUEM`: o fogo que alguém pôs
    if not x: return 'O fogo levou o telhado, e a conta virou papel: já caiu demais.'
    x = dict(x, prazo=_d(E) + Q.FOGO['dias']); _ap(E, 'mestre', [_poe(pid, 'sem_oficina', x)], pid, 'o prazo do fogo', lid)
    return f"O fogo levou o telhado. {Q.FOGO['blocos']} blocos e {Q.FOGO['prata']} de prata a refazem até o Dia {x['prazo']} (`tramas.py oficina refaz`)."
