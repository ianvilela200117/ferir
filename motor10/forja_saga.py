#!/usr/bin/env python3
"""forja_saga.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 4 (parte 2): A SAGA DA MÍTICA (as tabelas: tabelas_forja_saga.py; as regras: regras/04_saga.md).
Não é módulo principal: forja_alta o importa no topo (os ganchos entram com ele) e chama c_saga, remata, vira, morreu e linhas_*.

  python3 forja_alta.py saga                                    o quadro: as sete portas, o rumor, a chance
  python3 forja_alta.py saga abre arma FAMÍLIA | armadura MATERIAL | escudo
  python3 forja_alta.py saga porta materia NOME | nucleo IID | fogo K | lugar K | saber mestre PID|peca IID|erro|nucleo | preco K [paga=PID] | palavra K [ALVO]
  python3 forja_alta.py saga fogo K [...]                       como se pega o fogo K, o que custa e o que se apaga
  python3 forja_alta.py saga acende [paciencia] · saga vigia a|b · saga guarda PID
  python3 forja_alta.py saga velho conta|manda · saga despista · saga rival junta|vende|atrasa|rouba
  python3 forja_alta.py saga desfaz IID [sim] · saga conselho IID · saga cumpre IID
O que gasta, rola ou não volta só se faz com `vai` no fim (fogo, laje, saber, despista, acende): sem ele, só mostra.
"""
import sys, copy

import ganchos as G
import tabelas_forja_saga as TS


def _E():
    import estado; return estado


def _A():
    import forja_alta; return forja_alta


def _O():
    import oficio; return oficio


def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _dia(E): return E['relogio']['dia']
def _I(E): return E['itens']['itens']
def _P(E, q): return E['gente'].get(q) or {}
def _vivo(E, q): return _P(E, q).get('estado') == 'vivo'
def _nm(E, q): return _P(E, q).get('nome') or str(q)
def _lug(E, lid): return (E['lugares'].get(lid) or {}).get('nome', lid)
def _seg(k):
    import tabelas_segredo as SG; return SG.OFICIOS.get(k) or {}


# ---------- o registro ----------
def reg(E, pid): return copy.deepcopy(_oc(E).get('saga/' + pid) or {})


def saga(E, pid):
    r = reg(E, pid); return r if r and r.get('estado') != 'fim' else None


def _grava(pid, r): return _poe('saga/' + pid, r)


def _apl(E, ef, texto, tipo='servico', onde=None, quem=()):
    return _E().aplica(E, tipo, ef, onde=onde, quem=list(quem), texto=texto)


def gasto(E, que, k):
    """o fogo ou o lugar já deu a Mítica dele: o id da peça ('perdida' se não sobrou), ou None"""
    x = _oc(E).get(f'mitica/{que}/{k}')
    return (x.get('iid') or 'perdida') if isinstance(x, dict) else None


def _gasta_ef(E, fogo, lugar, iid):
    v = dict(iid=iid, dia=_dia(E)); return [_poe('mitica/fogo/' + fogo, v), _poe('mitica/lugar/' + lugar, dict(v))]


def onde(E, k):
    """o lugar de forja K neste mundo, ou None"""
    if k in ('rocha', 'sinos'):
        lid = _seg('SAGA_LUGARES').get(k); return lid if lid in E['lugares'] else None
    if k in ('caldeiras', 'cratera'):
        try: import terras
        except ModuleNotFoundError: return None
        return terras.lid(E, k)
    return None


def _depois(E, ef):
    """o mundo como ficaria com estes efeitos, sem gravar nada: a chance dita antes sai daqui, da mesma conta() que rola depois"""
    e = _E(); n = e._ensaio(E, ef)
    for x in ef: e._um(n, x)
    return {**E, **n}


def _obra(E, pid):
    return next((copy.deepcopy(o) for o in E['itens'].get('obras', {}).values() if o.get('quem') == pid and o.get('oo') == 'saga'), None)


def _guarda_ali(E, o):
    q = o.get('guarda'); return bool(q and q != o['quem'] and _vivo(E, q) and _E().onde(E, q) == o['lugar'])


def _mitica(E, it):
    import marcas_var; return marcas_var.mitica(E, it)


def _minha_peca(E, pid, iid):
    it = _I(E).get(iid or '')
    if not it or it.get('dono') != pid: sys.exit('diga uma peça sua. Nada mudou.')
    m = _mitica(E, it)
    if not (m and (m.get('fogo') or it.get('cat', 0) >= 6)): sys.exit(f"{it['nome']} não é peça de saga. Nada mudou.")
    return it, m


def _queimou(E, pid): return bool((_P(E, pid).get('marca') or {}).get('saber_queimado'))


# ---------- os preços ----------
def pesos(E, pid):
    """{preço: (o peso, o que seria tomado)}; peso zero fica de fora"""
    import tabelas_povos as TP
    e = _E(); p = E['gente'][pid]; m = p.get('marca') or {}; out = {}
    vida = (TP.POVOS.get(p.get('povo') or 'humano') or TP.POVOS['humano'])['vida']; fim = vida[-1]; idade = (p.get('idade') or vida[1]) + (m.get('anos_a_mais') or 0)
    out['anos'] = (10 * max(0, fim - idade) / fim, None)
    mao = max([int(v) for v in (p.get('maestria') or {}).values()] or [0])
    if not m.get('mao_perdida'): out['mao'] = (min(10, mao + 2), None)
    out['nome'] = ((p.get('fama') or 0) / 10, None)
    if not m.get('saber_queimado'): out['saber'] = (min(10, _O().mao(p, 'forja') + 1), None)
    L = []
    for q, x in E['gente'].items():
        if q == pid or x.get('estado') != 'vivo': continue
        a = ((x.get('afeto') or {}).get(pid) or {}).get('a', 0)
        if pid in (x.get('lacos') or {}) and x['lacos'][pid] not in ('rival', 'inimigo'): a = max(a, 40)
        if a: L.append((a, q))
    if L:
        a, q = max(L); out['quem'] = (a / 10, q)
    pecas = [(it['cat'], i) for i, it in _I(E).items() if it.get('dono') == pid and pid in (it.get('feito_por'), it.get('sinete')) and it.get('cat', 0) >= 4 and it.get('tipo') != 'nucleo']
    if pecas:
        c, i = max(pecas); out['obra'] = (2 * c, i)
    return {k: v for k, v in out.items() if v[0] > 0}


def tres_precos(E, pid):
    """os três de maior peso (no empate, a ordem da tabela)"""
    w = pesos(E, pid); ordem = list(TS.PRECOS)
    return sorted(w, key=lambda k: (-w[k][0], ordem.index(k)))[:3]


def _precos_pagos(P):
    """o preço da porta e o da sexta vigília, se houve"""
    return [x for x in ((P.get('preco') or {}).get('v'), (P.get('preco') or {}).get('mais')) if x]


def _outro_preco(E, pid, o):
    """o preço a mais que a sexta vigília pede: o mais pesado dos que sobraram, ou None"""
    return next((x for x in tres_precos(E, pid) if x != o['saga']['portas']['preco']['v']), None)


def _preco_diz(E, pid, k, dita=None):
    x = dita or pesos(E, pid).get(k, (0, None))[1]; d = TS.PRECOS[k]; t = d['diz']
    if k == 'quem' and x: t += f' ({_nm(E, x)})'
    if k == 'obra' and x in _I(E): t += f" ({_I(E)[x]['nome']}, {x})"
    return f"{t}: {d['faz']}"


def _paga_ef(E, pid, k, paga=None, iid_obra=None, ja=()):
    """(efeitos, texto) de o preço sair. Confere antes: o que não há para tomar não se cobra duas vezes"""
    q = paga or pid; p = E['gente'][q]; m = p.get('marca') or {}; t = f"{_nm(E, q)} paga {TS.PRECOS[k]['diz']}"
    if k == 'anos': return [['pessoa', q, 'marca.anos_a_mais', 'poe', (m.get('anos_a_mais') or 0) + TS.ANOS_PRECO]], t + f': {TS.ANOS_PRECO} anos a mais no corpo'
    if k == 'mao': return [['pessoa', q, 'marca.mao_perdida', 'poe', _dia(E)]], t + ': sem escudo, arma de duas mãos −12, −4 na técnica da forja'
    if k == 'nome':
        f = (p.get('fama') or 0); n = (f + 1) // 2
        return ([['pessoa', q, 'fama', 'soma', -n]] if n else []), t + f': a fama cai {n}'
    if k == 'saber': return [['pessoa', q, 'marca.saber_queimado', 'poe', _dia(E)]], t + ': nada acima da Épica, nunca mais'
    if k == 'quem':
        x = pesos(E, pid).get('quem', (0, None))[1]
        if not x: sys.exit('não há quem o esqueça. Nada mudou.')
        a = ((E['gente'][x].get('afeto') or {}).get(pid) or {}); av = a.get('a', 0)
        ef = [_poe(f'saga_esqueceu/{x}', dict(de=pid, a=av, dia=_dia(E)))]
        if a: ef.append(['pessoa', x, f'afeto.{pid}', 'soma', dict(a=-av, r=-a.get('r', 0))])
        if pid in (E['gente'][x].get('lacos') or {}): ef.append(['pessoa', x, f'lacos.{pid}', 'poe', None])
        return ef, t + f': {_nm(E, x)} não se lembra de gostar dele (afeto −{av})'
    if k == 'obra':
        x = iid_obra or pesos(E, pid).get('obra', (0, None))[1]
        if not x or x not in _I(E): sys.exit('não há obra para pôr no fogo. Nada mudou.')
        if nao := _A().ocupada_nao(E, x): sys.exit(nao)      # a peça que está numa obra, ou com outro, não vai ao fogo
        return [['item', x, 'some']], t + f": {_I(E)[x]['nome']} entra no fogo e não volta"
    sys.exit('esse preço não há. Nada mudou.')


# ---------- a conta ----------
def acumulada(quarto='acaso', un=()):
    """{(a soma dos quatro dados, quantos abriram em 1, a obra-prima): chance}, da mesma conta que rola (un: o dado que já se sabe)"""
    O = _O(); tot = {}
    for (uns, prima), g in O._acumula(quarto, None, False, un).items():
        a = [sum(x) for x in zip(*g.values())]; ant = 0.0
        for i, v in enumerate(a):
            k = (i, uns, prima); tot[k] = tot.get(k, 0) + v - ant; ant = v
    return tot


def fim(total, uns):
    O = _O()
    if uns >= O.O.UNS_PERDE: return 'solta'
    f = TS.CD - total
    if f <= 0: return 'muda' if uns >= O.O.UNS_CAI else 'nasce'
    return 'muda' if f <= TS.MUDA else 'menor' if f <= TS.MENOR else 'solta'


def _comum(total, uns, vintes, teto, fc, n20=0):
    """o que os dados dão pela lei da obra comum: (a categoria ou None, quantos efeitos, tosca). Todo castigo da saga passa por aqui: nunca sai melhor do que a obra comum daria"""
    O = _O(); x = O._resolve(total, uns, vintes, teto, fc); return x['cat'], O.conta_efeitos(x, n20)['livres'], x['tosca']


def _solta(c, total, uns, vintes, n20=0):
    """o que sobra quando ela se solta, pela conta de uma Única comum: o que as portas deram, e o que a matéria da Lendária vale a mais, foram-se com o que ia nela. O pior entre isto e a Única de três efeitos"""
    cat, n, tosca = _comum(total - c['foi_se'], uns, vintes, min(TS.CAT - 1, c['teto']), -1 if c['ferramenta_cat'] is None else c['ferramenta_cat'], n20); return cat, min(n, TS.EFEITOS_SOLTA), tosca


def conta_morta(E, pid, o):
    """a conta da obra cujo fogo morreu: a de uma Lendária comum, com a mesma matéria, sem nada do que as portas e as vigílias davam. c['chances']: a chance de cada categoria (None: a matéria se perde)"""
    O = _O(); quarto = o.get('quarto') or 'acaso'; viva = conta(E, pid, o); q = {}
    c = O.valor(E, pid, TS.CAT, o['oficio'], o['lugar'], quarto, None, dict(o['peca'])); c['sobe'] = viva['soma'] - c['soma']
    for (i, uns, prima), p in acumulada(quarto, c.get('un_d') or ()).items():
        k = _morta(c, c['soma'] + i, uns, O.O.VINTES_PRIMA if prima else 0)[0]; q[k] = q.get(k, 0) + p
    c['chances'] = q; return c


def _morta(c, total, uns, vintes, n20=0):
    """o que sai do fogo morto: o pior entre o que uma Lendária comum daria com estes dados e o que a obra viva daria com os mesmos (se ela se soltava, solta-se): deixar o fogo morrer nunca é melhor do que o guardar"""
    cat, n, tosca = _comum(total, uns, vintes, min(TS.CAT, c['teto']), -1 if c['ferramenta_cat'] is None else c['ferramenta_cat'], n20)
    if cat == TS.CAT and fim(total + c['sobe'], uns) == 'solta': cat = TS.CAT - 1
    return cat, min(n, 4 if cat == TS.CAT else TS.EFEITOS_SOLTA), tosca


def _cats_diz(q):
    """{categoria ou None: chance} em palavras, da maior para a perda"""
    F = _O().FEM; f = lambda x: f"{round(100 * x, 1):g}%".replace('.', ',')
    return ' · '.join([f"{F[k]} {f(q[k])}" for k in sorted((k for k in q if k is not None), reverse=True) if q[k] >= .0005] + ([f"a matéria se perde {f(q[None])}"] if q.get(None, 0) >= .0005 else []))


def morta_diz(E, pid, o):
    c = conta_morta(E, pid, o); falta = max(0, c['blocos'] - o['blocos'])
    return f"{falta} blocos até o fim, os que uma Lendária comum pede, e a chance dela: {_cats_diz(c['chances'])}. Só saindo Lendária o núcleo fica nela; senão, ela sai vazia e ele se solta"


def corpo_diz(c):
    """a pena do corpo que está na chance dita, ou ''"""
    return f"(O corpo de quem bate tira {-c['pena']} desta conta: vale o corpo do último bloco, na hora dos dados; descansado, ou curado, a chance sobe.)" if c.get('pena') else ''


def conta(E, pid, o):
    """a conta da saga: a da obra Lendária de sempre, sem o teto dela, e por cima o que as portas e as vigílias deram (até +68 no que vem de fora). c['saga']: a chance de cada fim"""
    O = _O(); quarto = o.get('quarto') or 'acaso'
    c = O.valor(E, pid, TS.CAT, o['oficio'], o['lugar'], quarto, None, dict(o['peca']))      # (a cópia: a conta não pergunta se a obra já está aberta, e a dita antes é a rolada)
    c['soma_comum'] = c['soma']      # (com o teto da Lendária: a da obra comum)
    if c.get('corte'):
        t = next(x for x in c['partes'] if x['parte'] == 'tecnica'); t['mais'] = [m for m in t['mais'] if m[0] != 'o teto da Lendária']; t['soma'] += c['corte']; c['soma'] += c['corte']; c['corte'] = 0
    sobra = TS.TETO - max(0, c.get('fa_extra') or 0); cortou = 0; comum = c['soma_comum']
    for parte, nome, n in o.get('saga_mais') or []:
        if n > 0: m = min(n, max(0, sobra)); cortou += n - m; n = m; sobra -= n
        O.na_parte(c, parte, nome, n); c['soma'] += n
    for k, letra in o.get('vig') or []:
        if letra == 'a':
            n = min(TS.CUSTA, max(0, sobra)); cortou += TS.CUSTA - n; sobra -= n
            O.na_parte(c, quarto, f'a vigília d{TS.VIGILIAS[k][0]}'.replace('da o ', 'do ').replace('da a ', 'da '), n); c['soma'] += n
    c['foi_se'] = max(0, c['soma'] - comum) + max(0, _A().parcela(E, TS.CAT, o['peca'])[0] - _A().parcela(E, TS.CAT - 1, o['peca'])[0])
    q = dict.fromkeys(('nasce', 'muda', 'menor', 'solta'), 0.0); v = {}
    for (i, uns, prima), p in acumulada(quarto, c.get('un_d') or ()).items():
        k = fim(c['soma'] + i, uns); q[k] += p
        if k == 'solta': x = _solta(c, c['soma'] + i, uns, O.O.VINTES_PRIMA if prima else 0)[0]; v[x] = v.get(x, 0) + p
    c['saga'] = q; c['vazia'] = v; c['saga_corte'] = cortou; return c


def chance_diz(q):
    return ' · '.join(f"{n} {round(100 * q[k], 1):g}%".replace('.', ',') for k, n in (('nasce', 'nasce'), ('muda', 'nasce muda'), ('menor', 'sai Lendária'), ('solta', 'solta-se')))


# ---------- as portas ----------
def _molde(E, r):
    O = _O(); k = dict(familia=r.get('familia'), material=r.get('material'))
    return O.molde(r['tipo'], TS.CAT, **{a: b for a, b in k.items() if b})


def _peca(E, r):
    pc = _molde(E, r); m = (r['portas'].get('materia') or {}).get('v')
    if m: pc['materia_de'] = m.partition(':')[0]
    return pc


def _custo_materia(E, pid, r):
    """{chave: quantidade} da matéria da obra, com a matéria de nome escolhida"""
    return _O().materia_da_obra(E, pid, _peca(E, r))


def _nucleo_ok(E, pid, iid):
    it = _I(E).get(iid or '')
    if not it or it.get('tipo') != 'nucleo' or it.get('dono') != pid: return 'o núcleo tem de ser seu, e estar com você'
    chefe = 'chefe' in str(it.get('de') or '') or (it.get('de') or '') in _chefes()
    if it['cat'] < (3 if chefe else 4): return 'núcleo pequeno: pede um de categoria Única para cima (de quem tem nome, Épica)'
    if any(o.get('nucleo') == iid for o in E['itens'].get('obras', {}).values()): return 'esse núcleo já está numa obra'


def _chefes():
    try:
        import tabelas_chefes as C; return set(getattr(C, 'CHEFES', {}))
    except ImportError: return set()


def _lugar_nao(E, pid, k):
    if k not in TS.FORJAS or not onde(E, k): return 'não se conhece lugar assim'
    if gasto(E, 'lugar', k): return f"{TS.FORJAS[k]['nome']}: este lugar já foi dado uma vez"


def _fogo_nao(E, pid, k):
    if k not in TS.FOGOS: return 'não há fogo assim'
    if gasto(E, 'fogo', k): return f"{TS.FOGOS[k]['nome']}: este fogo já foi dado uma vez"
    b = _A().panela(E, pid)
    if not b or b.get('fogo') != k: return f"ele não leva esse fogo na panela (`forja_alta.py saga fogo {k}`)"


def _preco_nao(E, pid, pr):
    """por que o preço dito já não se pode pagar, ou None: quem ia pagar morreu, saiu dali, esfriou ou já não tem o que dar; a obra mudou de mão; ou não há mais o que tomar"""
    q = pr.get('paga'); e = _E(); nq = _nm(E, q) if q else ''
    if q:
        if not _vivo(E, q): return f'{nq} ia pagar, e morreu'
        if e.onde(E, q) != e.onde(E, pid): return f'{nq} ia pagar, e não está aqui'
        if ((_P(E, q).get('afeto') or {}).get(pid) or {}).get('a', 0) < TS.AFETO_PAGA: return f'{nq} já não quer pagar por ele (afeto menor que {TS.AFETO_PAGA})'
        if pr['v'] == 'mao' and (_P(E, q).get('marca') or {}).get('mao_perdida'): return f'{nq} já não tem a mão esquerda'
        return None
    if pr['v'] == 'obra': return None if (_I(E).get(pr.get('obra')) or {}).get('dono') == pid else 'a obra que ia ao fogo já não é dele'
    return None if pr['v'] in pesos(E, pid) else 'já não há disso para tomar dele'


def _falta_materia(E, pid, r):
    """o que falta da matéria da obra, em palavras; '' se nada"""
    p = E['gente'][pid]; c = p.get('carga') or {}
    return ', '.join(f"{q - c.get(b, 0)} de {_E().nome_bem(b, p)}" for b, q in _custo_materia(E, pid, r).items() if c.get(b, 0) < q)


def _porta_nao(E, pid, r, k):
    """por que a porta `k`, já aberta, não vale hoje (o que a abria já não está), ou None. O quadro, a chance e o acender leem todos daqui"""
    P = r['portas']; x = P[k]; v = x['v']
    if k == 'materia': return f'falta {q}' if (q := _falta_materia(E, pid, r)) else None
    if k == 'nucleo': return _nucleo_ok(E, pid, v)
    if k == 'fogo': return _fogo_nao(E, pid, v)
    if k == 'lugar': return _lugar_nao(E, pid, v)
    if k == 'preco': return None if r.get('pago') else _preco_nao(E, pid, x)
    if k == 'palavra':
        if v == 'alguem' and not _vivo(E, x.get('alvo')): return f"{_nm(E, x.get('alvo'))} morreu"
        if v == 'calada' and (P.get('lugar') or {}).get('v') == 'sinos': return 'no Chão dos Sinos a palavra não se cala'
    return None


def abertas(E, pid, r):
    """as portas que valem hoje (com o fogo aceso, todas: o que as abria está na obra)"""
    return {k: v for k, v in r['portas'].items() if r['estado'] == 'acesa' or not _porta_nao(E, pid, r, k)}


def presenca_de(E, pid, r):
    """(as presenças, o modo): a da essência da matéria e a do núcleo; a do saber nucleo não se escolhe; opostos fazem a partida (as duas)"""
    import essencias as ES
    P = r['portas']; it = _I(E).get((P.get('nucleo') or {}).get('v'))
    em = (ES._material(P['materia']['v'].partition(':')[0]) or {}).get('essencia') if P.get('materia') else None
    en = ES._nucleo(it) if it else None
    em = em if em in TS.PRESENCA_DE else None; en = en if en in TS.PRESENCA_DE else None
    fogo = (P.get('fogo') or {}).get('v'); lugar = (P.get('lugar') or {}).get('v')
    ef = TS.FOGOS[fogo]['ess'] if fogo else None; el = TS.FORJAS[lugar]['ess'] if lugar else None
    A = _A(); L = list(dict.fromkeys(TS.PRESENCA_DE[x] for x in (em, en) if x))
    if A.opostos(ef, em) or A.opostos(el, en): return (L or ['porta']), 'partida'
    if em and em == en: return L, 'inteira'
    if (P.get('saber') or {}).get('v') == 'nucleo' and en: return [TS.PRESENCA_DE[en]], 'uma'
    return (L[:1] or ['porta']), 'uma'


def saga_mais(E, pid, r):
    """o que as portas abertas põem na conta: [[parte, nome, n]]"""
    A = _A(); P = r['portas']; out = []
    fogo = (P.get('fogo') or {}).get('v'); lugar = (P.get('lugar') or {}).get('v'); mat = (P.get('materia') or {}).get('v'); nid = (P.get('nucleo') or {}).get('v')
    import essencias as ES
    em = (ES._material(mat.partition(':')[0]) or {}).get('essencia') if mat else None
    en = ES._nucleo(_I(E)[nid]) if nid in _I(E) else None
    def casa(a, b): return TS.CASA_FAMILIA if a and b and A.familia(a) == A.familia(b) else TS.BRIGA if A.opostos(a, b) else 0
    if fogo:
        out.append(['processo', TS.FOGOS[fogo]['nome'], TS.FOGO_MAIS])
        n = casa(TS.FOGOS[fogo]['ess'], em)
        if n: out.append(['processo', 'o fogo e a matéria ' + ('casam' if n > 0 else 'brigam'), n])
    if lugar:
        out.append(['processo', TS.FORJAS[lugar]['nome'], TS.LUGAR_MAIS])
        n = casa(TS.FORJAS[lugar]['ess'], en)
        if n: out.append(['processo', 'o lugar e o núcleo ' + ('casam' if n > 0 else 'brigam'), n])
    mao = _O().mao(E['gente'][pid], r.get('oficio') or 'forja')
    if mao < TS.MAO_CHEIA: out.append(['processo', 'o braço que ainda não é inteiro', TS.PENA_MAO])
    s = (P.get('saber') or {}).get('v')
    if s: out.append(['tecnica', TS.SABERES[s], TS.SABER[s]])
    if P.get('preco'): out.append(['materia', 'o que foi pago', TS.PRECO])
    return out


def _sabe_mat(E, pid, v):
    import materiais; return materiais.conhece(E['gente'][pid], v.partition(':')[0])


def _sabe_nuc(E, pid, iid):
    import nucleos, essencias as ES
    k = (_oc(E).get('nucleo/' + iid) or {}).get('k') or (_I(E).get(iid) or {}).get('de')
    return bool(k and nucleos.especie_de(k) and nucleos.sabe(E['gente'][pid], k, 'ess'))


def _num(n): return f'+{n}' if n >= 0 else f'−{-n}'


def parcelas_diz(E, pid, r):
    """as linhas do que cada porta aberta soma, da briga e do casamento, e de como a peça nasce; "?" no que ele não sabe"""
    P = abertas(E, pid, r); r = dict(r, portas=P); L = []; mat = (P.get('materia') or {}).get('v'); nid = (P.get('nucleo') or {}).get('v')
    par = dict(fogo=('o fogo e a matéria', bool(mat) and _sabe_mat(E, pid, mat), mat, 'a matéria'), lugar=('o lugar e o núcleo', bool(nid) and _sabe_nuc(E, pid, nid), nid, 'o núcleo'))
    ditos = [f'{nome} {_num(n)}' for _parte, nome, n in saga_mais(E, pid, r) if not (nome.startswith(par['fogo'][0]) and not par['fogo'][1] or nome.startswith(par['lugar'][0]) and not par['lugar'][1])]
    for k, (t, sabe, outro, q) in par.items():
        if k in P and outro and not sabe: ditos.append(f'{t}: ? (se casam {_num(TS.CASA_FAMILIA)}, se brigam {_num(TS.BRIGA)}; ele não conhece a essência d{q[0]} {q[2:]})')
    if ditos: L.append('O que as portas somam: ' + ' · '.join(ditos) + '.')
    if all(k in P for k in ('materia', 'nucleo', 'fogo', 'lugar')):
        pres, modo = presenca_de(E, pid, r)
        L.append('Como ela nasce: ' + (TS.MODO_DIZ[modo if len(pres) > 1 or modo != 'partida' else 'partida1'] if par['fogo'][1] and par['lugar'][1] else '? (depende da essência da matéria e da do núcleo)') + '.')
    return L


def _acende_ef(E, pid, r, quarto='acaso'):
    """(o que acender muda na conta e na mão dele, o texto do preço). A prévia e o acender de verdade usam os mesmos efeitos"""
    P = r['portas']; p = E['gente'][pid]; pr = P['preco']; pc = _peca(E, r); mat = _custo_materia(E, pid, r)
    ef_p, t_p = ([], 'o preço já estava pago') if r.get('pago') else _paga_ef(E, pid, pr['v'], pr.get('paga'), pr.get('obra'))
    b = copy.deepcopy((p.get('marca') or {}).get('ativas') or {}); b.pop('brasa', None)
    o = dict(quem=pid, lugar=onde(E, P['lugar']['v']), tipo='outro', oo='saga', nome='a Mítica', sem_banca=True, oficio=_O().oficio_de(pc), peca=pc, cat=TS.CAT, blocos=0, pede=TS.BLOCOS, materia=mat,
             nucleo=P['nucleo']['v'], quarto=quarto, saga_mais=saga_mais(E, pid, r), vig=[], perdidas=[], saga=dict(portas=copy.deepcopy(P), pago=pr.get('paga') or pid))
    return [['pessoa', pid, 'carga.' + bb, 'soma', -n] for bb, n in mat.items()] + [['pessoa', pid, 'marca.ativas', 'poe', b]] + ef_p + [['obra', 'abre', o]], t_p


def _previa(E, pid, r, quarto='acaso'):
    """(o mundo e a obra como ficariam com o fogo aceso, com o preço já pago): conta() disto é a chance que o quadro diz"""
    E2 = _depois(E, _acende_ef(E, pid, r, quarto)[0]); return E2, _obra(E2, pid)


def _rumor_ef(E, pid, r, n=1):
    r['rumor'] = max(0, min(7, r.get('rumor', 0) + n)); r['rumor_d'] = _dia(E)


def _testemunha(E, pid):
    e = _E(); lid = e.onde(E, pid); com = set(((_P(E, pid).get('marca') or {}).get('viagem') or {}).get('com') or [])
    return any(q != pid and q not in com and x.get('estado') == 'vivo' and e.onde(E, q) == lid for q, x in E['gente'].items())


def _abre_porta(E, pid, r, k, v, texto, mais=(), **extra):
    era = r['portas'].get(k)
    if era and era['v'] == v and all(era.get(a) == b for a, b in extra.items()) and not _porta_nao(E, pid, r, k): sys.exit(f'a porta d{TS.PORTA_NOME[k]} já está aberta assim. Nada mudou.'.replace('da o ', 'do ').replace('da a ', 'da '))
    viu = _testemunha(E, pid) and k not in r.setdefault('viu', [])      # cada porta só faz falar uma vez, por mais que se troque
    r['portas'][k] = dict(v=v, d=_dia(E), **extra)
    if viu: r['viu'].append(k); _rumor_ef(E, pid, r)
    _apl(E, list(mais) + [_grava(pid, r)], f"{_nm(E, pid)}: {texto}", onde=_E().onde(E, pid), quem=[pid])
    P = abertas(E, pid, r); falta = [x for x in TS.PORTAS if x not in P]; L = [texto + '.'] + (['Alguém viu: o rumor cresce.'] if viu else []) + parcelas_diz(E, pid, r)
    if falta in ([], [TS.SEM_PORTA]): L += ['Já se pode acender (`forja_alta.py saga acende`)' + (', com o saber ou sem ele.' if falta else '.'), acende_diz(E, pid, r)]
    else: L.append(f"Falta, a seguir: {TS.PORTA_NOME[falta[0]]}.")
    return '\n'.join(L)


def _conhece(E, pid, r, lid):
    """ele já sabe onde fica este lugar de forja? (a página dele, ou a porta que já abriu lá)"""
    import caderno
    return caderno.sabe(E['gente'][pid], 'lugar/' + lid) or onde(E, (r['portas'].get('lugar') or {}).get('v')) == lid


def c_porta(E, pid, a):
    r = saga(E, pid)
    if not r: sys.exit('nenhuma saga aberta (`forja_alta.py saga abre arma|armadura|escudo ...`). Nada mudou.')
    if r['estado'] == 'acesa': sys.exit('o fogo está aceso: as portas fecharam. Nada mudou.')
    if not a or a[0] not in TS.PORTAS: sys.exit(f"as portas: {', '.join(TS.PORTAS)}. Nada mudou.")
    k, resto = a[0], a[1:]; p = E['gente'][pid]; op = dict(x.split('=', 1) for x in resto if '=' in x); vai = 'vai' in resto; resto = [x for x in resto if '=' not in x and x != 'vai']; v = resto[0] if resto else None
    e = _E()
    if k == 'materia':
        import materiais, tabelas_materiais as TM
        if not resto: sys.exit('diga a matéria: `forja_alta.py saga porta materia NOME`. Nada mudou.')
        L = [x for x in materiais.qual(E, pid, resto) if (p.get('carga') or {}).get(x, 0) > 0]
        if not L: sys.exit('ele não leva essa matéria. Nada mudou.')
        n = L[0].partition(':')[0]; t = TM.MATERIAL[n]
        if t['cat'] < TS.CAT and t.get('de') != 'chefe': sys.exit('a saga pede matéria de nome de categoria Lendária (ou a parte de quem tem nome). Nada mudou.')
        r2 = dict(r, portas=dict(r['portas'], materia=dict(v=L[0])))
        if falta := _falta_materia(E, pid, r2): sys.exit(f'falta matéria para a obra: {falta}. Nada mudou.')
        return _abre_porta(E, pid, r, k, L[0], f'a matéria é {e.nome_bem(L[0], p)}')
    if k == 'nucleo':
        if nao := _nucleo_ok(E, pid, v): sys.exit(nao + '. Nada mudou.')
        outro = (r['portas'].get('nucleo') or {}).get('v') not in (None, v); conta_ = r.get('noites') or (r['portas'].get('saber') or {}).get('v') == 'nucleo'
        if outro and conta_:      # o que se dormiu, dormiu-se com o outro
            perde = f"as {r.get('noites', 0)} noites dormidas com o outro núcleo não contam para este" + (', e a porta do saber se fecha' if (r['portas'].get('saber') or {}).get('v') == 'nucleo' else '')
            if not vai: return f'Trocar de núcleo: {perde}. Para fazer: `forja_alta.py saga porta nucleo {v} vai`.'
            r['noites'] = 0
            if (r['portas'].get('saber') or {}).get('v') == 'nucleo': r['portas'].pop('saber')
        return _abre_porta(E, pid, r, k, v, f"o núcleo é {_I(E)[v]['nome']}" + (f'; {perde}' if outro and conta_ else ''))
    if k == 'fogo':
        if nao := _fogo_nao(E, pid, v): sys.exit(nao + '. Nada mudou.')
        return _abre_porta(E, pid, r, k, v, f"o fogo é {TS.FOGOS[v]['nome']}")
    if k == 'lugar':
        if nao := _lugar_nao(E, pid, v): sys.exit(nao + '. Nada mudou.')
        if e.onde(E, pid) != onde(E, v): sys.exit(f"é preciso estar lá ({_lug(E, onde(E, v))}). Nada mudou." if _conhece(E, pid, r, onde(E, v)) else 'não é aqui. Nada mudou.')
        if v == 'rocha' and not r.get('laje'):
            import teste
            if not vai: return f"Antes, achar a laje do alto: {TS.LAJE['blocos']} blocos, e Percepção contra {TS.LAJE['cd']} ({_pct(chance_teste(E, pid, 'Percepção', TS.LAJE['cd']))}); não achando, os blocos se perdem, e pode-se procurar outra vez. Para fazer: `forja_alta.py saga porta lugar rocha vai`."
            T_ = teste.rola(E, 'achar a laje', 'Percepção', TS.LAJE['cd'], quem=pid)
            import ato
            r['laje'] = bool(T_['passou']); _apl(E, [_grava(pid, r)], f'{_nm(E, pid)} procura a laje', tipo='investigar', onde=onde(E, v), quem=[pid])
            ato.passa(E, pid, TS.LAJE['blocos'], 'investigar', esforco='leve', para=False, texto=f'{_nm(E, pid)} procura a laje')
            if not _vivo(E, pid): return f'{_nm(E, pid)} morreu no meio disto.'
            if not T_['passou']: return f"{teste.diz(E, T_)}\nNão achou a laje ({TS.LAJE['blocos']} blocos). Pode procurar outra vez."
            r = saga(E, pid)
        if v == 'sinos' and e_bloco(E) not in _noite(): sys.exit('o sino que responde só toca à noite: volte à noite. Nada mudou.')
        return _abre_porta(E, pid, r, k, v, f"o lugar é {TS.FORJAS[v]['nome']}; a lei dele: {TS.FORJAS[v]['lei']}")
    if k == 'saber':
        return _saber(E, pid, r, resto, vai)
    if k == 'preco':
        if 'fogo' not in abertas(E, pid, r) and not r.get('pago'): sys.exit('o preço só o fogo diz: abra o fogo antes. Nada mudou.')
        if r.get('pago') and 'preco' in r['portas']: sys.exit(f"o preço já foi pago ({TS.PRECOS[r['portas']['preco']['v']]['diz']}), e fica valendo: não se troca. Nada mudou.")
        L = tres_precos(E, pid)
        if v not in L: sys.exit('o fogo pede um destes: ' + ' | '.join(f'{x} ({_preco_diz(E, pid, x)})' for x in L) + '. Nada mudou.')
        paga = op.get('paga')
        if paga and paga != pid:
            if v not in TS.PODE_OUTRO: sys.exit('esse preço é só dele. Nada mudou.')
            a_ = ((_P(E, paga).get('afeto') or {}).get(pid) or {}).get('a', 0)
            if not _vivo(E, paga) or e.onde(E, paga) != e.onde(E, pid) or a_ < TS.AFETO_PAGA: sys.exit(f'só paga por ele quem está ali e lhe tem afeto {TS.AFETO_PAGA} ou mais. Nada mudou.')
            if nao := _preco_nao(E, pid, dict(v=v, paga=paga)): sys.exit(nao + '. Nada mudou.')
        return _abre_porta(E, pid, r, k, v, f"o preço dito é {TS.PRECOS[v]['diz']} " + ('(já está pago, da obra que se soltou: acender não cobra outro)' if r.get('pago') else '(sai quando o fogo acender)'), paga=paga if paga and paga != pid else None,
                           obra=pesos(E, pid).get('obra', (0, None))[1] if v == 'obra' else None)
    if k == 'palavra':
        if v not in TS.PALAVRAS: sys.exit('as palavras: ' + ' | '.join(f'{a}: {b}' for a, b in TS.PALAVRAS.items()) + '. Nada mudou.')
        alvo = None
        if v == 'alguem':
            alvo = resto[1] if len(resto) > 1 else None
            if not _vivo(E, alvo) or e.onde(E, alvo) != e.onde(E, pid) and not ((_P(E, pid).get('lacos') or {}).get(alvo)): sys.exit('diga uma pessoa que está ali, ou de laço: `saga porta palavra alguem ID`. Nada mudou.')
        if v == 'lugar': alvo = e.onde(E, pid)
        if v == 'contra':
            alvo = ' '.join(resto[1:]) or None
            if not alvo: sys.exit('contra quem: `saga porta palavra contra ALVO`. Nada mudou.')
        if v == 'calada' and (r['portas'].get('lugar') or {}).get('v') == 'sinos': sys.exit('no Chão dos Sinos a palavra não se cala. Nada mudou.')
        return _abre_porta(E, pid, r, k, v, f"a palavra: {TS.PALAVRAS[v]}. Se a peça nascer muda, ela acorda quando: {TS.MUDA_PEDE[v]}", alvo=alvo)


def e_bloco(E): return E['relogio']['bloco']


def _noite():
    import tabelas_mundo as M; return M.ESCUROS


def _saber(E, pid, r, a, vai=False):
    e = _E(); k = a[0] if a else None; x = a[1] if len(a) > 1 else None; lid = e.onde(E, pid)
    if k not in TS.SABERES: sys.exit(f"o saber se aprende de quatro jeitos, e cada um soma na obra: `saga porta saber mestre ID` ({_num(TS.SABER['mestre'])}; {TS.MESTRE_BLOCOS} blocos com quem tem mão {TS.MAO_DO_MESTRE}) | `peca IID` ({_num(TS.SABER['peca'])}; {TS.PECA_BLOCOS} blocos com uma peça dessas) | `erro` ({_num(TS.SABER['erro'])}; os erros que alguém contou) | `nucleo` ({_num(TS.SABER['nucleo'])}; {TS.NOITES} noites dormidas com ele, com a porta do núcleo aberta: {r.get('noites', 0)} até aqui). Vale um só. Nada mudou.")
    if k == 'erro':
        if not r.get('erros'): sys.exit('ele não sabe os erros de ninguém. Nada mudou.')
        return _abre_porta(E, pid, r, 'saber', k, f'o saber: {TS.SABERES[k]}')
    if k == 'nucleo':
        if 'nucleo' not in r['portas']: sys.exit('o núcleo primeiro. Nada mudou.')
        if r.get('noites', 0) < TS.NOITES: sys.exit(f"o núcleo ainda conta: {r.get('noites', 0)} de {TS.NOITES} noites dormidas com ele. Nada mudou.")
        return _abre_porta(E, pid, r, 'saber', k, f'o saber: {TS.SABERES[k]}')
    import ato
    if k == 'peca':
        it = _I(E).get(x or '')
        if not it or not _mitica(E, it).get('presenca') or it.get('cat', 0) < 6: sys.exit('diga uma peça dessas, ali com ele: `saga porta saber peca IID`. Nada mudou.')
        d = it.get('dono')
        if it.get('onde') != lid and (not d or e.onde(E, d) != lid): sys.exit('ela não está aqui. Nada mudou.')
        if (r['portas'].get('saber') or {}).get('peca') == x: sys.exit('a porta do saber já está aberta assim. Nada mudou.')
        if not vai: return f"Estudar {it['nome']}: {TS.PECA_BLOCOS} blocos de uma vez (parando antes, eles se perdem), e o saber soma {_num(TS.SABER[k])}. Para fazer: `forja_alta.py saga porta saber peca {x} vai`."
        n, pq = ato.passa(E, pid, TS.PECA_BLOCOS, 'investigar', esforco='leve', texto=f"{_nm(E, pid)} estuda {it['nome']}")
        if not _vivo(E, pid): return f'{_nm(E, pid)} morreu no meio disto.'
        if n < TS.PECA_BLOCOS: return f'Parou ({pq}) antes de entender: {n} de {TS.PECA_BLOCOS} blocos; comece de novo.'
        return _abre_porta(E, pid, saga(E, pid), 'saber', k, f"o saber: {TS.SABERES[k]} ({it['nome']})", peca=x)
    if k == 'mestre':
        q = _P(E, x)
        if x == pid or not _vivo(E, x) or e.onde(E, x) != lid or _O().mao(q, 'forja') < TS.MAO_DO_MESTRE: sys.exit('essa pessoa não ensina isto (ou não está aqui). Nada mudou.')
        ja = (r.get('mestre') or {}).get(x, 0)
        if (r['portas'].get('saber') or {}).get('de') == x: sys.exit('a porta do saber já está aberta assim. Nada mudou.')
        if not vai: return f"Aprender com {_nm(E, x)}: {TS.MESTRE_BLOCOS - ja} blocos{f' (já fez {ja})' if ja else ''}; o que se faz fica feito, e no fim o saber soma {_num(TS.SABER[k])}. Para fazer: `forja_alta.py saga porta saber mestre {x} vai`."
        n, pq = ato.passa(E, pid, TS.MESTRE_BLOCOS - ja, 'investigar', esforco='leve', texto=f'{_nm(E, pid)} aprende com {_nm(E, x)}', com=(x,))
        if not _vivo(E, pid): return f'{_nm(E, pid)} morreu no meio disto.'
        r = saga(E, pid); r.setdefault('mestre', {})[x] = ja + n
        if ja + n < TS.MESTRE_BLOCOS:
            _apl(E, [_grava(pid, r)], f'{_nm(E, pid)} aprende com {_nm(E, x)}', quem=[pid])
            return f'{ja + n} de {TS.MESTRE_BLOCOS} blocos com {_nm(E, x)}' + (f'. Parou: {pq}.' if pq else '.')
        return _abre_porta(E, pid, r, 'saber', k, f"o saber: {TS.SABERES[k]} ({_nm(E, x)})", de=x)


# ---------- os fogos ----------
def _dura_diz(k): d = TS.FOGOS[k]; return f"come {d['come']} de carvão por dia e {d['mata']}" if d.get('come') else d['mata']


def _apaga_diz(E, pid, k, volta=False):
    """o que acender o fogo `k` apaga na panela (ela leva um só), dito antes; '' se nada"""
    b = _A().panela(E, pid); era = (b or {}).get('fogo')
    if not era: return ''
    if era == k: return f"A panela já leva {TS.FOGOS[k]['nome']}: só recomeça a contagem dos dias dele." if not volta else ''
    if era not in TS.FOGOS: return 'O fogo que está na panela se apaga.'
    porta = '' if volta or ((saga(E, pid) or {}).get('portas') or {}).get('fogo', {}).get('v') != era else ', e a porta do fogo se fecha'
    return f"A panela leva um fogo só: {TS.FOGOS[era]['nome']}, que está nela, se apaga{porta}; outro, {TS.FOGOS[era]['outro']}."


def _so_diz(E, pid, k, custa, cmd):
    """o que pegar o fogo `k` custa, quanto dura e o que se apaga: a tela antes do `vai`"""
    nm = TS.FOGOS[k]['nome']; return f"{custa}. {nm[0].upper() + nm[1:]} na panela: {_dura_diz(k)}. " + (x + ' ' if (x := _apaga_diz(E, pid, k)) else '') + f'Para fazer: `forja_alta.py saga fogo {cmd} vai`.'


def _acende_panela(E, pid, k, ef, texto, mais_diz=''):
    A = _A(); d = TS.FOGOS[k]; era = (A.panela(E, pid) or {}).get('fogo')
    ef = list(ef) + A.acende_ef(E, pid, k, d.get('dias') or 1, ja=ef)
    pg = A.ensina_pg(E, pid, 'fogo', k, f"{d['nome']}: dá: {d['diz_da']}; nega: {d['diz_nega']}; {d['mata']}.")
    _apl(E, ef + pg, texto, onde=_E().onde(E, pid), quem=[pid])
    return texto + f". Está na panela: {_dura_diz(k)}." + mais_diz + (f" E {TS.FOGOS[era]['nome']}, que estava nela, se apagou." if era in TS.FOGOS and era != k else '')


def chance_teste(E, pid, atr, contra):
    """a chance do teste.rola desta pessoa, pela mesma conta: 2d20, o bônus, os dados do atributo, o meio dado e a pena"""
    import tabelas as T, corpo
    p = E['gente'][pid]; v = p['atributos'][atr]; precisa = contra - T.bonus(v) - corpo.pena(p, _E().agora(E)); n = T.dados_atr(v)
    def c(x):
        O = _O(); tot = {0: 1.0}
        for _ in range(n):
            t2 = {}
            for s, w in tot.items():
                for f in range(1, 7): t2[s + f] = t2.get(s + f, 0) + w / 6
            tot = t2
        return sum(w * O.chance_de(x - s) for s, w in tot.items())
    return (sum(c(precisa - f) for f in (1, 2, 3)) / 3) if T.meio_dado(v) else c(precisa)


def _pct(x): return f'{round(100 * x)}%'


def _dano(E, pid, frac):
    """(efeitos, pv tirado, morre) de perder esta fração do PV máximo"""
    p = E['gente'][pid]; e = _E(); mx = e.pv_max(p); n = max(1, round(frac * mx))
    if p['pv'] - n <= 0: return [['pessoa', pid, 'estado', 'poe', 'morto']], n, True
    return [['pessoa', pid, 'pv', 'soma', -n]], n, False


def c_fogo(E, pid, a):
    e = _E(); A = _A(); p = E['gente'][pid]; lid = e.onde(E, pid); vai = 'vai' in a; a = [q for q in a if q != 'vai']; k = a[0] if a else None; x = a[1] if len(a) > 1 else None
    if k not in TS.FOGOS: sys.exit('os fogos que se contam: ' + '; '.join(f"{q}: {d['boato']}" for q, d in TS.FOGOS.items()) + '. Nada mudou.')
    if gasto(E, 'fogo', k): sys.exit(f"{TS.FOGOS[k]['nome']}: este fogo já foi dado uma vez. Nada mudou.")
    e.presente(E, pid, 'pegar fogo') if not e.fora(E, pid) else None
    d = TS.FOGOS[k]
    if k == 'velho':
        if not (p.get('marca') or {}).get('brasa611'): sys.exit('ele não leva brasa nenhuma do fogo que nunca se apagou: é preciso trazê-la de onde ele ainda arde. Nada mudou.')
        if not vai: return _so_diz(E, pid, k, 'A brasa que ele guarda passa para a panela da obra; dali não volta a servir a uma oficina', k)
        return _acende_panela(E, pid, k, [['pessoa', pid, 'marca.brasa611', 'poe', None]], f"{_nm(E, pid)} leva o fogo antigo na panela")
    if k == 'raio':
        import ceu
        if lid not in (onde(E, 'rocha'), onde(E, 'sinos')): sys.exit('o raio não cai onde ele quer: não é aqui. Nada mudou.')
        if ceu.nome(E, lid) != 'chuva' or e_bloco(E) not in _noite(): sys.exit('só com chuva e no escuro o raio vem. Nada mudou.')
        if x not in ('mao', 'fincado'): sys.exit('`saga fogo raio mao` (25% por bloco de o raio vir; na mão, Agilidade 32 ou perde 45% do PV) ou `saga fogo raio fincado` (finca e afasta: 8%). Nada mudou.')
        ch = .25 if x == 'mao' else 1 / 12
        _, n0, mata = _dano(E, pid, .45)
        aviso = f'1 bloco de espera, e o raio vem em {_pct(ch)}' + (f"; vindo, Agilidade contra 32 ({_pct(chance_teste(E, pid, 'Agilidade', 32))}): falhando, perde {n0} de PV (45%; ele tem {p['pv']})" + (', e morre' if mata else ', e guarda o fogo na mesma') if x == 'mao' else '; fincado e longe, não fere')
        if not vai: return _so_diz(E, pid, k, aviso[0].upper() + aviso[1:], f'raio {x}')
        import teste, ato
        r = teste.rola_cem(E, 'o raio cai no ferro erguido', ch, quem=pid); t = []
        caiu = r['passou']
        if caiu and x == 'mao':
            T_ = teste.rola(E, 'segurar o raio', 'Agilidade', 32, quem=pid); t.append(teste.diz(E, T_))
            if not T_['passou']:
                ef2, n, morre = _dano(E, pid, .45); t.append(f'perde {n} de PV' + (': morre' if morre else ''))
                _apl(E, ef2, f"{_nm(E, pid)} {'morre' if morre else 'se queima'} segurando o raio", onde=lid, quem=[pid])
                if morre: return f'{aviso}.\n' + '\n'.join(t)
        ato.passa(E, pid, 1, 'investigar', esforco='leve', texto=f'{_nm(E, pid)} espera o raio')
        if not _vivo(E, pid): return f'{_nm(E, pid)} morreu no meio disto.'
        if not caiu:
            return f'{aviso}.\n' + '\n'.join(t + ['O raio não veio (1 bloco).'])
        return f'{aviso}.\n' + '\n'.join(t + [_acende_panela(E, pid, k, [], f'o raio caiu, e {_nm(E, pid)} guardou o fogo')])
    if k == 'frio':
        if lid != (_seg('SAGA_LUGARES') or {}).get('brejo'): sys.exit('a luz fria não vem aqui. Nada mudou.')
        if e_bloco(E) not in _noite(): sys.exit('só de noite. Nada mudou.')
        chs = [chance_teste(E, pid, 'Vontade', c) for c in (28, 30, 32)]; um = chs[0] * chs[1] * chs[2]
        uma = sum((1 - chs[i]) * chs[(i + 1) % 3] * chs[(i + 2) % 3] for i in range(3))
        aviso = f'andar de costas 3 blocos, Vontade contra 28, 30 e 32: pega o fogo {_pct(um)}; olha uma vez e a luz some {_pct(uma)}; olha duas ou mais e perde 30% do PV{" (hoje isso o mata)" if _dano(E, pid, .30)[2] else ""} {_pct(max(0, 1 - um - uma))}'
        if not vai: return _so_diz(E, pid, k, aviso[0].upper() + aviso[1:], k)
        import teste, ato
        R = [teste.rola(E, f'andar de costas ({i + 1})', 'Vontade', c, quem=pid) for i, c in enumerate((28, 30, 32))]; falhas = sum(not q['passou'] for q in R); t = [teste.diz(E, q) for q in R]
        ato.passa(E, pid, 3, 'investigar', esforco='leve', texto=f'{_nm(E, pid)} anda de costas no brejo', para=False)
        if not _vivo(E, pid): return f'{_nm(E, pid)} morreu no meio disto.'
        if falhas == 0: return f'{aviso}.\n' + '\n'.join(t + [_acende_panela(E, pid, k, [], f'{_nm(E, pid)} trouxe a luz fria')])
        if falhas == 1: return f'{aviso}.\n' + '\n'.join(t + ['Olhou para trás uma vez: a luz se foi.'])
        ef, n, morre = _dano(E, pid, .30); _apl(E, ef, f'o brejo cobra de {_nm(E, pid)}', tipo='investigar', onde=lid, quem=[pid])
        return f'{aviso}.\n' + '\n'.join(t + [f'Olhou duas vezes ou mais: perde {n} de PV' + (', e morre.' if morre else '.')])
    if k in ('fera', 'dragao') and x and x in _I(E):
        it = _I(E)[x]; de = str(it.get('de') or '')
        if it.get('tipo') != 'nucleo' or it.get('dono') != pid or not (de == 'elemental-do-fogo' if k == 'fera' else 'dragão' in de): sys.exit('esse não é o núcleo que guarda esse fogo. Nada mudou.')
        if _O().banca(E, lid, 'forja') is None: sys.exit('o núcleo só se abre numa forja. Nada mudou.')
        if any(o.get('nucleo') == x for o in E['itens'].get('obras', {}).values()): sys.exit('esse núcleo está numa obra. Nada mudou.')
        if ((saga(E, pid) or {}).get('portas') or {}).get('nucleo', {}).get('v') == x: sys.exit(f"{it['nome']} é o núcleo da obra que ele junta: queimado, a porta do núcleo se fechava. Abra-a com outro antes (`forja_alta.py saga porta nucleo IID`), ou queime outro. Nada mudou.")
        if not vai: return _so_diz(E, pid, k, f"{it['nome']} ({x}) se gasta na forja, e não volta", f'{k} {x}')
        return _acende_panela(E, pid, k, [['item', x, 'some']], f"{_nm(E, pid)} põe {it['nome']} na forja e tira o fogo: o núcleo se gastou, e não volta")
    if k == 'fera':
        try:
            import chefes; tem = chefes.fogo(E, pid)
        except ImportError: tem = False
        if not tem: sys.exit('não há aqui fogo com nome: pede um núcleo do fogo vivo (`saga fogo fera IID`) posto numa forja. Nada mudou.')
        if not vai: return _so_diz(E, pid, k, 'O fogo com nome vem de graça', k)
        return _acende_panela(E, pid, k, [], f'{_nm(E, pid)} leva o fogo vivo da forja dele')
    if k == 'dragao':
        L = E['lugares'][lid]; dr = L.get('dragao')
        if not dr or dr.get('morto'): sys.exit('não há dragão aqui: pede um dragão vivo, ou o núcleo de um (`saga fogo dragao IID`). Nada mudou.')
        if x == 'pedir':
            preco = max(1, int(p.get('moedas') or 0) // 3)
            if int(p.get('moedas') or 0) < 3: sys.exit('ele não tem prata que um dragão olhe. Nada mudou.')
            if not vai: return _so_diz(E, pid, k, f'Pedir custa um terço da prata dele: {preco}', 'dragao pedir')
            return _acende_panela(E, pid, k, [['pessoa', pid, 'moedas', 'soma', -preco], ['estoque', lid, 'prata', 'soma', preco]], f'{_nm(E, pid)} pede o sopro e paga {preco} de prata')
        if x == 'aguentar':
            ef, n, morre = _dano(E, pid, .75)
            if not vai: return _so_diz(E, pid, k, f"Aguentar o sopro tira {n} de PV (75%), e ele tem {p['pv']}: " + ('morre' if morre else 'sai vivo'), 'dragao aguentar')
            if morre: _apl(E, ef, f'o sopro mata {_nm(E, pid)}', onde=lid, quem=[pid]); return f'O sopro tira {n} de PV, e ele morre.'
            return _acende_panela(E, pid, k, ef, f'{_nm(E, pid)} aguenta o sopro ({n} de PV)')
        sys.exit('`saga fogo dragao pedir` (um terço da prata) ou `saga fogo dragao aguentar` (75% do PV). Nada mudou.')
    if k == 'pira':
        q = _P(E, x); m = q.get('morte') or {}
        if not x or q.get('estado') != 'morto' or not m or _dia(E) - m.get('dia', -99) > 3 or m.get('onde') != lid: sys.exit('pede a pira de um morto de até 3 dias, aqui: `saga fogo pira ID pede|leva`. Nada mudou.')
        af = ((q.get('afeto') or {}).get(pid) or {}).get('a', 0)
        if af < 40 and not (p.get('lacos') or {}).get(x): sys.exit('o fogo só vem da pira de quem gostava dele. Nada mudou.')
        como = a[2] if len(a) > 2 else None; perde = min(3, p.get('fama') or 0)
        if como == 'leva' and not vai: return _so_diz(E, pid, k, f'Levar escondido: a fama cai {perde}', f'pira {x} leva')
        if como == 'pede' and not vai and not _oc(E).get('saga_pira/' + x): return _so_diz(E, pid, k, f"Pedir à família: Empatia contra 30 ({_pct(chance_teste(E, pid, 'Empatia', 30))}), uma vez só; se disser não, resta levar escondido", f'pira {x} pede')
        if como == 'leva': return _acende_panela(E, pid, k, [['pessoa', pid, 'fama', 'soma', -perde]] if perde else [], f"{_nm(E, pid)} leva escondido o fogo da pira de {_nm(E, x)}", f' Levado escondido: a fama cai {perde}.')
        if como != 'pede': sys.exit(f"a família deixa? `saga fogo pira {x} pede` (Empatia contra 30: {_pct(chance_teste(E, pid, 'Empatia', 30))}) ou `... leva` (escondido: fama −{perde}). Nada mudou.")
        if _oc(E).get('saga_pira/' + x): sys.exit('a família já respondeu. Nada mudou.')
        import teste
        T_ = teste.rola(E, f'pedir o fogo da pira de {_nm(E, x)}', 'Empatia', 30, quem=pid)
        if not T_['passou']:
            _apl(E, [_poe('saga_pira/' + x, _dia(E))], f'a família de {_nm(E, x)} diz não', onde=lid, quem=[pid])
            return teste.diz(E, T_) + '\nA família diz não. Resta levar escondido.'
        return teste.diz(E, T_) + '\n' + _acende_panela(E, pid, k, [], f"a família de {_nm(E, x)} dá o fogo da pira")


# ---------- acender e a obra ----------
def _chances_hoje(E, pid, r):
    """as linhas da chance se acendesse hoje, com o preço já pago, sem vigília paga: o quadro, a última porta e o `acende` dizem a mesma"""
    L = []; vazia = ''
    for q, t in (('acaso', '`saga acende`, o dado solto'), ('paciencia', '`saga acende paciencia`, o dado da paciência')):
        E2, o = _previa(E, pid, r, q); c = conta(E2, pid, o); L.append(f"Se acendesse hoje ({t}): {chance_diz(c['saga'])}")
        if q == 'acaso' and c['saga']['solta'] >= .0005: vazia = f"Se se soltar, sai vazia, e pela conta de uma Única comum: {_cats_diz({a: b / c['saga']['solta'] for a, b in c['vazia'].items()})}."
    if vazia: L.append(vazia)
    if x := corpo_diz(c): L.append(x)
    if c['saga_corte']: L.append(f"O que vem de fora soma no máximo {TS.TETO}: {c['saga_corte']} das portas não contam.")
    if 'preco' in r['portas'] and r['portas']['preco']['v'] == 'mao' and not r['portas']['preco'].get('paga') and not r.get('pago'): L.append('(A chance já conta a mão que ele paga ao acender.)')
    return L


def _nao_acende(E, pid, r):
    """por que ele não acende hoje, ainda que as portas estejam abertas, ou None: o quadro o diz, e o `acende` o cobra"""
    xc = _oc(E).get('saga_carta/' + pid)
    if isinstance(xc, dict) and xc.get('c') == 'c' and xc.get('ate', 0) > _dia(E): return f"o fiscal do reino não deixa acender até o Dia {xc['ate']}."
    if _O().mao(E['gente'][pid], _O().oficio_de(_peca(E, r))) < TS.MAO: return 'Seu braço ainda não segura isto. As portas esperam.'
    return 'ele já pagou com o saber: nada acima da Épica.' if _queimou(E, pid) else None


def c_acende(E, pid, a):
    r = saga(E, pid); e = _E()
    if not r: sys.exit('nenhuma saga aberta. Nada mudou.')
    if r['estado'] == 'acesa': sys.exit('o fogo já está aceso (`oficio.py continua`). Nada mudou.')
    if 'capricho' in a: sys.exit('a Mítica não aceita capricho. Nada mudou.')
    quarto = 'paciencia' if 'paciencia' in a else 'acaso'; P = r['portas']
    falta = [TS.PORTA_NOME[k] for k in TS.PORTAS if k not in P and k != TS.SEM_PORTA]
    if falta: sys.exit(f"falta: {', '.join(falta)}. Nada mudou.")
    fechou = [(k, x) for k in TS.PORTAS if k in P and (x := _porta_nao(E, pid, r, k))]      # (cada porta confere outra vez: o que se perdeu no caminho fecha)
    if fechou: sys.exit(' '.join(f"A porta d{TS.PORTA_NOME[k]} se fechou: {x}.".replace('da o ', 'do ').replace('da a ', 'da ') for k, x in fechou) + ' Abra-a de novo. Nada mudou.')
    lid = onde(E, P['lugar']['v'])
    if nao := _nao_acende(E, pid, r): sys.exit(nao + ' Nada mudou.')
    if _obra(E, pid): sys.exit('já há uma obra dessas aberta. Nada mudou.')
    if e.onde(E, pid) != lid: sys.exit(f'é lá que se acende: {_lug(E, lid)}. Nada mudou.')
    if 'vai' not in a: return '\n'.join([acende_diz(E, pid, r)] + _chances_hoje(E, pid, r) + [f"Para acender: `forja_alta.py saga acende{' paciencia' if quarto == 'paciencia' else ''} vai`."])
    ef, t_p = _acende_ef(E, pid, r, quarto); r.pop('pago', None)
    nome_f = TS.FOGOS[P['fogo']['v']]['nome']
    r['estado'] = 'acesa'
    r['rumor'] = 7; r['rumor_d'] = _dia(E)      # a coluna de luz: acender leva o rumor ao máximo, em qualquer lugar
    ef = ef + [_grava(pid, r)]
    import noticias
    ef += noticias.nova(E, lid, f'uma coluna de luz subiu {e.em(E, lid)}', peso=3, janela=True, ja=ef)
    _apl(E, ef, f"{_nm(E, pid)} acende {nome_f} {e.em(E, lid)}: {t_p}", tipo='forjar', onde=lid, quem=[pid])
    o = _obra(E, pid)
    return (f"{t_p}.\n{nome_f} está aceso {e.em(E, lid)}. A obra {o['id']}: {TS.BLOCOS} blocos, sete vigílias. {chance_diz(conta(E, pid, o)['saga'])} (antes das vigílias).\n"
            f"Uma coluna de luz: em sete dias os reinos sabem.\nTrabalhe (`oficio.py continua {o['id']}`) e tenha quem guarde o fogo (`forja_alta.py saga guarda ID`): "
            f"parado mais de {TS.PARADO} blocos no meio de uma vigília, sem guarda, ela se perde; duas seguidas e o fogo morre: ela passa a pedir os {conta_morta(E, pid, o)['blocos']} blocos de uma Lendária comum, com a chance dela, sem nada do que as portas deram.\n" + larga_diz(E, o))


def _alvo(k): return TS.VIGILIA * (k + 1) if k < 6 else TS.BLOCOS - 1 if k == 6 else TS.BLOCOS


@G.em('obra.ate', 41)
def _ate(n, E, pid, o):
    if o.get('oo') != 'saga' or o.get('forca'): return n
    return max(0, min(n, _alvo(len(o.get('vig') or [])) - o['blocos']))


@G.em('obra.bloco', 41)
def _obra_bloco(E, pid, o, i):
    return [['obra', o['id'], 'ult', 'poe', _E().agora(E) + 1]] if o.get('oo') == 'saga' else []


@G.em('obra.recusa', 41.5)
def _recusa(E, pid, o):
    if o.get('tipo') in ('conserto', 'ajustar'):      # o conserto da peça de categoria 6 (mão e fogo) é a forja_alta quem pergunta, com o pode_consertar daqui
        it = _I(E).get(o.get('item') or o.get('iid') or '')
        if it and _queimou(E, pid) and (it.get('cat', 0) >= 6 or _mitica(E, it).get('fogo')): return 'ele pagou com o saber: não põe mais a mão nela'
        return None
    if o.get('tipo') == 'forjar' and not o.get('oo'):
        if o.get('cat', 0) > 3 and _queimou(E, pid): return 'ele pagou com o saber de fazer outra: nada acima da Épica'
        return None
    if o.get('oo') != 'saga' or not o.get('id') or o.get('forca'): return None
    k = len(o.get('vig') or [])
    if k < 7 and o['blocos'] >= _alvo(k): return f'a vigília pergunta, e espera a sua resposta: `forja_alta.py saga vigia a|b`'
    lug = ((o.get('saga') or {}).get('portas') or {}).get('lugar', {}).get('v')
    if lug == 'rocha':
        import ceu
        t = ceu.nome(E, o['lugar'])
        if t and t not in ('vento', 'chuva', 'neve'): return f"a lei da Rocha: {TS.FORJAS['rocha']['lei']} (o céu está {t})"
    if lug == 'caldeiras' and not _guarda_ali(E, o): return f"a lei das Caldeiras: {TS.FORJAS['caldeiras']['lei']} (`forja_alta.py saga guarda ID`)"
    if _O().mao(E['gente'][pid], o['oficio']) < TS.MAO: return 'Seu braço ainda não segura isto.'
    return None


@G.em('obra.mostra', 41)
def _mostra(E, pid, o):
    if o.get('oo') != 'saga' or not o.get('id'): return []
    k = len(o.get('vig') or []); L = []
    if k < 7 and o['blocos'] >= _alvo(k) and not o.get('forca'):
        n, per, a, b = TS.VIGILIAS[k]; ca = cb = conta(E, pid, o); q = _quem_pede(E, pid, o) if k == 0 else None
        if q: per = f'{_nm(E, q)} pede outro nome para a peça'
        elif k == 0: per = 'uma voz pede outro nome para a peça, e não há ninguém ali'
        try:
            ef, t = _saida(E, pid, o, k, 'a'); E2 = _depois(E, ef); ca = conta(E2, pid, _obra(E2, pid)); n_ = ca['soma'] - cb['soma']
            a = f"{a}: {'; '.join(t)} ({f'{_num(n_)} na obra' if n_ else 'não muda a soma'}: {chance_diz(ca['saga'])})"
        except SystemExit as x: a = f"{a}: hoje não dá, {str(x).replace(' Nada mudou.', '')}"
        L += [f"A VIGÍLIA {k + 1} de 7, {n}: {per}.", f"  a) {a}", f"  b) {b} ({chance_diz(cb['saga'])})", f"  `forja_alta.py saga vigia a|b`"]
        if x := corpo_diz(cb): L.append(x)
        if x := perdidas_diz(E, pid, o): L.append(x[0].upper() + x[1:] + '.')
        return L + [larga_diz(E, o)]
    elif not o.get('forca'): L.append(f"A próxima pergunta vem aos {_alvo(k)} blocos. " + ('Há quem guarde o fogo.' if _guarda_ali(E, o) else 'Ninguém guarda o fogo.'))
    if (x := perdidas_diz(E, pid, o)): L.append(x[0].upper() + x[1:] + '.')
    c = conta_morta(E, pid, o) if o.get('forca') else conta(E, pid, o)
    L += [morta_diz(E, pid, o)[0].upper() + morta_diz(E, pid, o)[1:] + '.' if o.get('forca') else chance_diz(c['saga'])] + ([x] if (x := corpo_diz(c)) else [])
    return L + [larga_diz(E, o)]


@G.em('obra.largada', 41)
def _largada(E, pid, o):
    if o.get('oo') != 'saga': return []
    P = (o.get('saga') or {}).get('portas') or {}; r = saga(E, pid)
    if not r: return []
    fogo = P.get('fogo', {}).get('v'); r['estado'] = 'portas'
    if o.get('volta'):
        era = (_A().panela(E, pid) or {}).get('fogo'); diz_era = f" ({TS.FOGOS[era]['nome']}, que estava nela, se apagou)" if era in TS.FOGOS and era != fogo else ''; ef = _A().acende_ef(E, pid, fogo, TS.FOGOS[fogo].get('dias') or 1); r['pago'] = True
        _apl(E, ef + [_grava(pid, r)], 'a obra se larga antes da primeira martelada', tipo='forjar', quem=[pid])
        return [f"O fogo volta à panela{diz_era}. O que foi pago ({TS.PRECOS[P['preco']['v']]['diz']}) não volta, e fica valendo: acender outra vez não cobra outro preço."]
    for k in ('materia', 'nucleo', 'fogo', 'preco'): r['portas'].pop(k, None)
    _apl(E, [_poe('mitica/fogo/' + fogo, dict(iid=None, dia=_dia(E))), _grava(pid, r)], 'a obra se larga com o fogo aceso', tipo='forjar', quem=[pid])
    return [f"{TS.FOGOS[fogo]['nome']} se apaga para sempre. O que foi pago não volta. O lugar espera."]


def larga_diz(E, o):
    """o que largar esta obra devolve e o que leva, dito antes de largar"""
    P = (o.get('saga') or {}).get('portas') or {}; L_ = f"Largar (`oficio.py larga {o['id']}`): "
    if not o.get('blocos'): return L_ + 'antes da primeira martelada, a matéria, o núcleo e o fogo voltam; o preço pago não volta, e fica valendo para acender outra vez.' + (' ' + x if (x := _apaga_diz(E, o['quem'], P['fogo']['v'], volta=True)) else '')
    return L_ + f"a matéria e o preço pago se perdem, e {TS.FOGOS[P['fogo']['v']]['nome']} se apaga para sempre; o núcleo volta à sua mão, e o lugar espera."


def c_guarda(E, pid, a):
    o = _obra(E, pid); e = _E(); q = a[0] if a else None
    if not o: sys.exit('não há obra acesa. Nada mudou.')
    if q == pid or not _vivo(E, q) or e.onde(E, q) != o['lugar'] or _A().crianca(_P(E, q)):
        L = [f"{x['nome']} ({k})" for k, x in sorted(E['gente'].items()) if k != pid and x.get('estado') == 'vivo' and not x.get('jogador') and e.onde(E, k) == o['lugar'] and not _A().crianca(x)]
        sys.exit(f"quem guarda está vivo, crescido, ao pé do fogo ({e.em(E, o['lugar'])}), e não é quem bate. Podem: {', '.join(L[:8]) + (f' e mais {len(L) - 8}' if len(L) > 8 else '') if L else 'ninguém, hoje'}. Nada mudou.")
    if _P(E, q).get('jogador'): sys.exit('não. Nada mudou.')
    _apl(E, [['obra', o['id'], 'guarda', 'poe', q]], f'{_nm(E, q)} fica de guarda ao fogo', tipo='forjar', onde=o['lugar'], quem=[pid, q])
    return f'{_nm(E, q)} guarda o fogo: enquanto estiver ali, nenhuma vigília se perde.'


def _quem_pede(E, pid, o):
    """quem pede outro nome na primeira vigília: alguém dali que não seja o guarda, nem a pessoa da palavra, nem quem pagou por ele, se houver outro; None se não há ninguém"""
    e = _E(); P = (o.get('saga') or {}).get('portas') or {}; seus = (o.get('guarda'), (P.get('palavra') or {}).get('alvo'), (P.get('preco') or {}).get('paga'))
    L = sorted((q in seus, q) for q in E['gente'] if q != pid and _vivo(E, q) and e.onde(E, q) == o['lugar'] and not _P(E, q).get('jogador'))
    return L[0][1] if L else None


def _saida(E, pid, o, k, letra):
    """(efeitos, o que se paga, em palavras) desta resposta à vigília `k`: a pergunta a mostra, e o `vigia` a cobra"""
    e = _E(); p = E['gente'][pid]; porta = (o.get('saga') or {}).get('portas') or {}; ef = []; t = []
    if letra == 'a':
        if k == 0:
            q = _quem_pede(E, pid, o); n = min(2, p.get('fama') or 0)
            if q: ef.append(['pessoa', q, f'afeto.{pid}', 'soma', dict(a=0, r=15)]); t.append(f'{_nm(E, q)}: rancor +15')
            else: ef += [['pessoa', pid, 'fama', 'soma', -n]] if n else []; t.append(f'a fama cai {n}')
        elif k == 1:
            b = porta['materia']['v']
            if (p.get('carga') or {}).get(b, 0) < 1: sys.exit(f'não há mais {e.nome_bem(b, p)} na carga. Nada mudou.')
            ef.append(['pessoa', pid, 'carga.' + b, 'soma', -1]); t.append(f'1 de {e.nome_bem(b, p)} vai ao fogo')
        elif k == 2:
            if (p.get('carga') or {}).get('carvão', 0) < 2: sys.exit('não há 2 de carvão na carga. Nada mudou.')
            ef.append(['pessoa', pid, 'carga.carvão', 'soma', -2]); t.append('2 de carvão')
        elif k == 3:
            if (p.get('moedas') or 0) < 20: sys.exit('não há 20 de prata. Nada mudou.')
            ef += [['pessoa', pid, 'moedas', 'soma', -20], ['estoque', o['lugar'], 'prata', 'soma', 20]]; t.append('20 de prata ficam ali')
        elif k == 4: t.append('ele responde à voz')
        elif k == 5:
            x = _outro_preco(E, pid, o)
            if not x: sys.exit('não sobrou preço nenhum para pagar. Nada mudou.')
            ef2, t2 = _paga_ef(E, pid, x); ef += ef2; t.append(f"{t2} ({TS.PRECOS[x]['faz']})")
            s = copy.deepcopy(o['saga']); s['portas']['preco']['mais'] = x; ef.append(['obra', o['id'], 'saga', 'poe', s])      # a marca do segundo preço também fica na peça
        else:
            for q in [pid] + ([o['guarda']] if _guarda_ali(E, o) else []):
                n = min(max(1, round(.25 * e.pv_max(E['gente'][q]))), max(0, E['gente'][q]['pv'] - 1))
                if n: ef.append(['pessoa', q, 'pv', 'soma', -n])
                t.append(f'{_nm(E, q)} perde {n} de PV')
    else: t.append(TS.VIGILIAS[k][3])
    return ef + [['obra', o['id'], 'vig', 'poe', list(o.get('vig') or []) + [[k, letra]]]], t


def c_vigia(E, pid, a):
    o = _obra(E, pid); e = _E(); letra = a[0] if a else None
    if not o: sys.exit('não há vigília nenhuma. Nada mudou.')
    k = len(o.get('vig') or [])
    if o.get('forca') or k >= 7 or o['blocos'] < _alvo(k): sys.exit('o fogo não perguntou nada ainda. Nada mudou.')
    if e.onde(E, pid) != o['lugar']: sys.exit(_O()._com_saida(E, o['id'], f"a obra {o['id']} está {e.em(E, o['lugar'])}: é ao pé do fogo que se responde"))
    if letra is None: return '\n'.join(_mostra(E, pid, o))
    if letra not in ('a', 'b'): sys.exit('responda a ou b. Nada mudou.')
    ef, t = _saida(E, pid, o, k, letra)
    ef.append(['obra', o['id'], 'ult', 'poe', e.agora(E)])
    _apl(E, ef, f"{_nm(E, pid)} responde à vigília {k + 1}", tipo='forjar', onde=o['lugar'], quem=[pid])
    o = _obra(E, pid)
    return f"Vigília {k + 1}: {'; '.join(t)}. {chance_diz(conta(E, pid, o)['saga'])}\nSegue: `oficio.py continua {o['id']}`."


@G.em('bloco', 41)
def _bloco(E, pid, esforco, dorme):
    """as noites do núcleo, e o fogo guardado: enquanto há guarda ali, o fogo não fica parado"""
    if not G.vale(E): return []
    r = saga(E, pid)
    if not r: return []
    ef = []; e = _E()
    if r['estado'] == 'portas' and dorme and r['portas'].get('nucleo') and (_I(E).get(r['portas']['nucleo']['v']) or {}).get('dono') == pid and r.get('noite_d') != _dia(E) and r.get('noites', 0) < TS.NOITES:
        r['noites'] = r.get('noites', 0) + 1; r['noite_d'] = _dia(E); ef.append(_grava(pid, r))
    if r['estado'] != 'acesa': return ef
    o = _obra(E, pid)
    if o and not o.get('forca') and o.get('ult') is not None and _guarda_ali(E, o): ef.append(['obra', o['id'], 'ult', 'poe', e.agora(E) + 1])
    return ef


@G.em('bloco.passou', 41)
def _vigilia_perde(E, pid, esforco, dorme, para):
    """a vigília que se perde sem guarda. Conta-se DEPOIS do bloco parado, em evento próprio, e nunca no evento de um bloco trabalhado: ali a obra anda, e o que ela pede não pode encolher no mesmo passo.
    Olha a obra, e não quem agiu: o tempo passa para o fogo, aja quem agir"""
    if not G.vale(E): return []
    e = _E(); A = _A()
    for o in [copy.deepcopy(o) for o in E['itens'].get('obras', {}).values() if o.get('oo') == 'saga']:
        if o.get('forca') or o.get('ult') is None or _guarda_ali(E, o): continue
        k = len(o.get('vig') or []); v = o['blocos'] // TS.VIGILIA; perd = list(o.get('perdidas') or []); q = o['quem']
        if o['blocos'] >= _alvo(k) or not o['blocos'] % TS.VIGILIA or v in perd or e.agora(E) - o['ult'] <= TS.PARADO: continue
        perd.append(v); caiu = v - 1 in perd; ef = [['obra', o['id'], 'perdidas', 'poe', perd]]
        if caiu: ef += [['obra', o['id'], 'forca', 'poe', 'menor'], ['obra', o['id'], 'pede', 'poe', max(o['blocos'], conta_morta(E, q, o)['blocos'])]]
        if A.ap_mole(E, 'forjar', ef, onde=o['lugar'], quem=[q], texto=f'a vigília {v + 1} da obra {o["id"]} se perde: o fogo ficou parado e sem guarda') and _P(E, q).get('jogador'):
            t = f"A vigília {v + 1} se perdeu: o fogo ficou parado e sem guarda. " + (f"É a segunda seguida, e o fogo morreu: o que as portas deram foi-se com ele. {morta_diz(E, q, o)} (`oficio.py continua {o['id']}`)." if caiu else f"A chance hoje: {chance_diz(conta(E, q, o)['saga'])}. Mais uma seguida, e o fogo morre: {morta_diz(E, q, o)}. Para não a perder: quem guarde o fogo (`forja_alta.py saga guarda ID`), ou não parar mais de {TS.PARADO} blocos no meio de uma vigília.")
            E['turno'].setdefault('notas', []).append('(à mesa) ' + t); E.setdefault('_disse', []).append(t)      # a nota fica com o turno; o comando que deixou o fogo parado também o diz, no fim dele
    return []


def perdidas_diz(E, pid, o):
    """as vigílias que esta obra já perdeu, para a linha da obra, o quadro e a MESA; '' se nenhuma"""
    perd = sorted(o.get('perdidas') or [])
    if not perd: return ''
    t = ('vigília perdida: ' if len(perd) == 1 else 'vigílias perdidas: ') + ', '.join(str(v + 1) for v in perd)
    if o.get('forca'): return t + ' (duas seguidas, sem guarda: o fogo morreu, e ela já não nasce Mítica)'
    return t + (f' (perder a {perd[-1] + 2} também mata o fogo: {morta_diz(E, pid, o)})' if o['blocos'] // TS.VIGILIA <= perd[-1] + 1 else ' (só duas seguidas matam o fogo)')


# ---------- o que nasce ----------
def _nome_peca(E, r_portas, pc):
    base = pc.get('familia') or ('escudo' if pc.get('tipo') == 'escudo' else 'armadura')
    return f"{base[:1].upper() + base[1:]} {TS.FOGOS[r_portas['fogo']['v']]['epiteto']}"


def _nasce(E, pid, o, f, cat=None, tosca=False):
    """(efeitos, o registro do item ou None, o texto): o que sai do fim `f`; `cat`, a categoria que os dados deram à que se solta (None: a matéria se perde)"""
    import itens
    P = (o.get('saga') or {}).get('portas') or {}; pc = o['peca']; nid = o.get('nucleo'); nu = _I(E).get(nid) or {}; dono = pid; dia = _dia(E); morto = f" Foi o fogo sem guarda: {perdidas_diz(E, pid, o)}." if o.get('forca') else ''
    mat = pc.get('materia_de'); kw = {k: pc[k] for k in ('familia', 'material', 'cobre', 'talhe') if pc.get(k) and (k != 'talhe' or pc['tipo'] == 'armadura')}
    fogo = P['fogo']['v']; lugar = P['lugar']['v']; nome = _nome_peca(E, P, pc)
    if f == 'solta' and cat is None: return [['item', nid, 'some']] if nu else [], None, f'A matéria se perdeu no fogo, e o que ia nela se soltou.{morto}'
    cat = 6 if f == 'nasce' else 5 if f in ('muda', 'menor') else min(TS.CAT - 1, cat)
    it = itens.item(pc['tipo'], cat, nome, **kw); it['dono'] = dono
    if tosca: it['dur'][0] = max(1, int(it['dur'][1] * _O().O.TOSCA))
    if mat: it['materia_de'] = mat
    ef = []
    if f != 'solta' and nu:
        it['nucleo_de'] = nu.get('de'); it['assenta'] = 'no-fogo'
        if nu.get('essencia'): it['nucleo_essencia'] = nu['essencia']
    if f in ('nasce', 'muda'):
        pres, modo = presenca_de(E, pid, dict(portas=P))
        it['mitica'] = dict(fogo=fogo, lugar=lugar, saber=(P.get('saber') or {}).get('v'), preco=P['preco']['v'], palavra=P['palavra']['v'], alvo=P['palavra'].get('alvo'),
                            presenca=pres, modo=modo, muda=f == 'muda', dado=False, quem=P['preco'].get('paga') or pid, d=dia, **({'preco_mais': P['preco']['mais']} if P['preco'].get('mais') else {}))
    if nu: ef.append(['item', nid, 'some'])
    fundiu = f" {nu['nome']} ficou nela." if nu and f != 'solta' else ''
    frase = dict(nasce='nasceu inteira', muda='nasceu muda', menor='saiu Lendária, sem o que se queria', solta=f"saiu vazia, {_O().FEM[cat]}{' e tosca' if tosca else ''}: o que ia nela se soltou")[f]
    quem = 'foi feita' if 'nome' in _precos_pagos(P) else f'{_nm(E, pid)} a fez'      # o nome foi o preço: a peça não o diz
    it.setdefault('historia', []).append(f"Dia {dia}: {quem} {_E().em(E, o['lugar'])}, com {TS.FOGOS[fogo]['nome']}; {frase}")
    return ef, it, f"{it['nome']} {frase}." + morto + fundiu


def remata(E, o, fecha=False):
    """os blocos fecharam: os quatro dados de uma vez, e a peça"""
    import teste, unica_oficio
    pid = o['quem']; e = _E(); morta = bool(o.get('forca')); c = conta_morta(E, pid, o) if morta else conta(E, pid, o)
    r = teste.rola_partes(E, 'a obra sem o fogo dela' if morta else 'a Mítica', c['partes'], c['contra'] if morta else TS.CD, quem=pid, dom=c['oculto'])
    uns, vintes, _, n20 = (0, 0, 0, 0) if r.get('posto_a_mao') else unica_oficio.le(r)
    if morta:      # o fogo morreu: os dados de uma Lendária comum, com os blocos dela; o pior entre o castigo (a Lendária sem presença) e o que eles derem
        cat, livres, tosca = _morta(c, r['total'], uns, vintes, n20); f = 'menor' if cat == TS.CAT else 'solta'
    else: f = fim(r['total'], uns); cat, livres, tosca = _solta(c, r['total'], uns, vintes, n20) if f == 'solta' else (None, 4, False)
    P = (o.get('saga') or {}).get('portas') or {}; fogo = P['fogo']['v']; lugar = P['lugar']['v']
    iid = f"i{E['itens']['seq'] + 1:04d}"
    ef_n, it, txt = _nasce(E, pid, o, f, cat, tosca)
    if it: G.avisa('obra.nasce', E, pid, dict(o, nucleo=None) if f == 'solta' else o, it)      # a que se solta sai vazia: ninguém lhe põe o núcleo
    if f in ('nasce', 'muda'):
        it['nucleo_cat'] = TS.NUCLEO_CAT[f]; it['efeitos_livres'] = 5
    elif it and livres: it['efeitos_livres'] = livres
    iid = iid if it else None
    ef = [['obra', o['id'], 'fecha']] + ([['item', 'nasce', it]] if it else []) + ef_n + _gasta_ef(E, fogo, lugar, iid)
    s = reg(E, pid); s['estado'] = 'fim'; s['obra'] = iid; s['fim'] = f
    if f == 'solta':
        ef2, reg_, sai = _A().solta_bicho_ef(E, pid, o['id'], o['lugar'], o.get('nucleo')); ef += ef2; s['pago'] = True
        if reg_: txt += ' ' + _A()._onde_fugiu(E, reg_) + f" Vencido, o núcleo volta à sua mão (`oficio.py falha {o['id']}` lembra onde)" + (f"; {', '.join(sai)} se perdeu: ele guarda {_A().TF.FALHAS_VIVAS} coisas dessas" if sai else '') + '.'
        else: txt += ' O que estava no núcleo se foi, e não há onde o procurar: o núcleo se perdeu.'
        if 'saber' in _precos_pagos(P): txt += ' O saber foi o preço: outra dessas ele não abre.'
        else: txt += f" O preço da porta ({TS.PRECOS[P['preco']['v']]['diz']}) fica valendo: outra saga não cobra outro."
        try:
            import nucleos; ef += nucleos.desperta_ef(E, f"solta/{o['id']}", _seg('DESPERTA_OFICIOS').get('mitica_solta', 0))
        except ImportError: pass
    ef.append(_grava(pid, s))
    if f == 'muda':
        try:
            import nucleos; ef += nucleos.desperta_ef(E, f'nasce/{iid}', _seg('DESPERTA_OFICIOS').get('mitica_muda', 0))
        except ImportError: pass
    e.aplica(E, 'forjar', ef, onde=o['lugar'], quem=[pid], texto=f"{_nm(E, pid)} tira a obra do fogo: {txt}")
    O = _O()
    if it and hasattr(O, '_escolhe_ao_nascer'):
        x = O._escolhe_ao_nascer(E, pid, iid, o)
        if isinstance(x, str) and x: txt += '\n' + x
    linhas = [teste.diz(E, r), txt]
    if f == 'muda': linhas.append(f"Muda: não dá presença até {TS.MUDA_PEDE[P['palavra']['v']]} (`forja_alta.py saga cumpre {iid}`).")
    if it and it.get('mitica'): linhas.append(f"{TS.FOGOS[fogo]['nome']}: {TS.FOGOS[fogo]['diz_da']}; nega: {TS.FOGOS[fogo]['diz_nega']}.")
    linhas.append(f"{TS.FOGOS[fogo]['nome']} e {TS.FORJAS[lugar]['nome']} foram dados: não voltam a servir.")
    return dict(fim='acertou' if f == 'nasce' else 'abaixo' if it else 'perdeu', item=iid, rolagem=r, sai=it['cat'] if it else None, texto='\n'.join(linhas))


def troca_peca(E, iid, muda, ja=()):
    """a peça vira outra (a categoria muda: nasce de novo, com o que o mundo guardava): (o id novo, efeitos)"""
    import tabelas as T
    it = copy.deepcopy(_I(E)[iid]); it.pop('id', None); era = it['cat']; muda(it); _A().teto_segue(it, era)
    frac = it['dur'][0] / max(1, it['dur'][1]); it['dur'] = [max(0, round(T.DUR[it['cat']] * frac)), T.DUR[it['cat']]]
    novo = f"i{E['itens']['seq'] + 1:04d}"
    obras = [['obra', k, c, 'poe', novo] for k, o in (E['itens'].get('obras') or {}).items() for c in ('item', 'reforca') if o.get(c) == iid]      # a obra aberta nesta peça segue com ela, pelo id novo
    return novo, [['item', 'nasce', it], ['item', iid, 'some']] + obras + _A().muda_iid(E, iid, novo, ja=ja, fora=())


def muda_falta(E, iid):
    """o que falta à muda para acordar, em palavras; '' se ela não é muda"""
    m = _mitica(E, _I(E)[iid])
    if not m.get('muda'): return ''
    k = m.get('palavra') or 'calada'; alvo = m.get('alvo'); quem = (E['gente'].get(alvo) or E['lugares'].get(alvo) or {}).get('nome') or alvo
    txt = TS.MUDA_PEDE[k] + (f' ({quem})' if quem else '')
    if k == 'todos': txt += f": {len(_A().pm(E, iid).get('povos') or [])} de {TS.POVOADOS} até aqui"
    return f'Muda: não dá presença até {txt}.'


def cumpre_ef(E, iid):
    """a palavra se cumpriu: a muda acorda (Mítica); a `contra` já acordada vira Lendária de vez. (efeitos, texto)"""
    it = _I(E)[iid]; m = _mitica(E, it)
    if m.get('muda'):
        def muda(x): x['cat'] = 6; x['mitica'] = dict(m, muda=False, cumprida=True); x['nucleo_cat'] = 6; x.setdefault('historia', []).append(f'Dia {_dia(E)}: a palavra se cumpriu, e ela acordou')
        novo, ef = troca_peca(E, iid, muda)
        try:
            import nucleos; ef += nucleos.desperta_ef(E, f'nasce/{iid}', _seg('DESPERTA_OFICIOS').get('mitica_acorda', 0))
        except ImportError: pass
        return ef, f"{it['nome']} acorda ({novo})."
    def muda(x): x['cat'] = 5; x.pop('mitica', None); x.setdefault('historia', []).append(f'Dia {_dia(E)}: a palavra se cumpriu; o que havia a mais foi-se com ela')
    novo, ef = troca_peca(E, iid, muda)
    ef = [z for z in ef if not (z[:3] == ['mundo', 'oculto', f'peca/{novo}'])] + [_poe(f'peca/{novo}', {a: b for a, b in _A().pm(E, iid).items() if a not in ('mitica', 'presenca')})]
    return ef, f"{it['nome']} cumpriu a palavra: é Lendária de vez ({novo})."


def c_cumpre(E, pid, a):
    it, m = _minha_peca(E, pid, a[0] if a else None); iid = a[0]
    if it.get('cat', 0) < 5 or not (m.get('muda') or m.get('palavra') == 'contra' and not m.get('cumprida')): sys.exit('ela não tem palavra por cumprir. Nada mudou.')
    if 'sim' not in a:
        diz = muda_falta(E, iid) or f"A palavra dela é contra {m.get('alvo')}."
        return f'{diz} Se a cena a cumpriu (o Mestre confere): `forja_alta.py saga cumpre {iid} sim`.'
    if m.get('muda') and m.get('palavra') == 'todos':
        e = _E(); lid = e.onde(E, pid); l = E['lugares'].get(lid) or {}; povos = list(_A().pm(E, iid).get('povos') or [])
        if l.get('tipo') in ('ermo', 'masmorra', 'sala', 'estrada'): sys.exit('aqui não há povoado que peça por ela. Nada mudou.')
        if lid in povos: sys.exit('este povoado já foi atendido: leve-a a outro. Nada mudou.')
        povos.append(lid)
        if len(povos) < TS.POVOADOS:
            _apl(E, [_poe('peca/' + iid, dict(_A().pm(E, iid), povos=povos))], f"{it['nome']} atende {l.get('nome', lid)}", tipo='mestre', quem=[pid])
            return f"{l.get('nome', lid)} foi atendido: {len(povos)} de {TS.POVOADOS}."
    ef, t = cumpre_ef(E, iid); _apl(E, ef, f'a palavra se cumpre: {t}', tipo='mestre', quem=[pid]); return t


# o jogo vê a luta: quem ergueu a peça quase morto, quem caiu, quem venceu onde
@G.em('luta.golpeou', 96)
def _ergueu(S, a, e, w, dano, parte):
    if a.get('pv', 0) < .25 * a.get('pvmax', 0): a['fa_ergueu'] = True


@G.em('luta.caiu', 96)
def _caiu_ao_lado(S, e): e['fa_caiu'] = True


@G.em('luta.depois', 96)
def _muda_depois(E, S):
    if not G.vale(E): return []
    L = []; lutou = {f['id']: f for f in S.get('L') or [] if f.get('id')}
    for iid, it in list(_I(E).items()):
        f = lutou.get(it.get('dono'))
        if not f or f.get('estado') == 'morto' or not it.get('uso') or it.get('cat', 0) != 5: continue
        m = _mitica(E, it)
        if not m.get('muda'): continue
        k = m.get('palavra') or 'calada'; alvo = m.get('alvo'); venceu = S.get('fim') == f.get('lado')
        outros = [g for g in S['L'] if g is not f]
        ok = (k == 'calada' and f.get('fa_ergueu')
              or k == 'lugar' and venceu and _E().onde(E, f['id']) == alvo
              or k == 'alguem' and any(g.get('id') == alvo and g.get('lado') == f.get('lado') and g.get('fa_caiu') and g.get('estado') != 'morto' for g in outros)
              or k == 'contra' and venceu and any(g.get('lado') != f.get('lado') and alvo in (g.get('id'), g.get('nome'), g.get('bicho')) for g in outros))
        if not ok: continue
        ef, t = cumpre_ef(E, iid); _apl(E, ef, f'a palavra se cumpre: {t}', tipo='variedade', quem=[f['id']])
        if _P(E, f['id']).get('jogador'): L.append(t)
    return L


def c_conselho(E, pid, a):
    it, m = _minha_peca(E, pid, a[0] if a else None)
    if m.get('fogo') != 'pira': sys.exit('ela não tem a quem perguntar. Nada mudou.')
    x = _A().pm(E, a[0])
    if _dia(E) - x.get('conselho', -99) < 28: sys.exit(f"o morto já respondeu: de novo em {_E().tantos(28 - (_dia(E) - x['conselho']), 'dia')}. Nada mudou.")
    _apl(E, [_poe('peca/' + a[0], dict(x, conselho=_dia(E)))], f"{_nm(E, pid)} pergunta ao morto que está em {it['nome']}", quem=[pid])
    return 'O morto responde uma coisa, a que sabia em vida (o Mestre conta).'


def _esqueceram(E, m): return [(k, v) for k, v in list(_oc(E).items()) if k.startswith('saga_esqueceu/') and isinstance(v, dict) and v.get('de') == m.get('quem') and _vivo(E, k.split('/', 1)[1])]


def c_desfaz(E, pid, a): return desfaz(E, pid, a[0] if a else None, sim='sim' in a[1:])



def desfaz(E, pid, iid, sim=False):
    e = _E(); it = _I(E).get(iid or '')
    if it is None: sys.exit('não há essa peça. Nada mudou.')
    m = _mitica(E, it); d = it.get('dono'); fogo = m.get('fogo'); lugar = m.get('lugar')
    if not fogo or it.get('cat', 0) < 5: sys.exit('ela não se desfaz assim. Nada mudou.')
    if _queimou(E, pid): sys.exit('ele pagou com o saber: não desfaz. Nada mudou.')
    if nao := _A().ocupada_nao(E, iid): sys.exit(nao)      # a peça numa obra (gravação, ajuste) não se desfaz por baixo dela
    if d and d != pid and _vivo(E, d) and ((_P(E, d).get('afeto') or {}).get(pid) or {}).get('a', 0) < TS.AFETO_PAGA: sys.exit('o dono não concorda. Nada mudou.')
    lid = onde(E, lugar)
    if not lid or e.onde(E, pid) != lid: sys.exit('só se desfaz onde nasceu. Nada mudou.')
    b = _A().panela(E, pid)
    if not b or b.get('fogo') != fogo: sys.exit('só se desfaz no fogo em que nasceu, na panela. Nada mudou.')
    if not sim: return f"Desfazer {it['nome']}: {TS.DESFAZ_BLOCOS} blocos de trabalho pesado de uma vez (parando antes, eles se perdem), e a peça deixa de existir, com a matéria dela. O fogo e o lugar voltam a poder dar{', e o núcleo volta à sua mão' if _A().tem_nucleo(E, it) else ''}{', e quem o esqueceu se lembra' if _esqueceram(E, m) else ''}. Os anos e a mão pagos não voltam. `forja_alta.py saga desfaz {iid} sim` faz."
    import ato, itens
    n, pq = ato.passa(E, pid, TS.DESFAZ_BLOCOS, 'forjar', esforco='pesado', texto=f"{_nm(E, pid)} desfaz {it['nome']}")
    if not _vivo(E, pid): return f'{_nm(E, pid)} morreu no meio disto.'
    if n < TS.DESFAZ_BLOCOS: return f'Parou ({pq}) antes do fim: {n} de {TS.DESFAZ_BLOCOS} blocos; a peça fica como estava.'
    it = _I(E)[iid]
    ef = [['item', iid, 'some'], _poe('peca/' + iid, None), _poe('mitica/fogo/' + fogo, None), _poe('mitica/lugar/' + lugar, None)]
    t = f"{it['nome']} volta a ser o que era. O fogo e o lugar voltam a poder dar"
    if _A().tem_nucleo(E, it):      # o que já lhe arrancaram não volta outra vez
        nu = itens.item('nucleo', 5, f"núcleo de {it['nome']}", de=it['nucleo_de'], dono=pid)
        if it.get('nucleo_humor'): nu['humor'] = it['nucleo_humor']
        ef.append(['item', 'nasce', nu]); t += '; o núcleo volta'
    for k, v in _esqueceram(E, m):
        q = k.split('/', 1)[1]; ef += [['pessoa', q, f"afeto.{v['de']}", 'soma', dict(a=v.get('a', 0), r=0)], _poe(k, None)]; t += f'; {_nm(E, q)} se lembra'
    try:
        import nucleos; ef += nucleos.desperta_ef(E, f'desfaz/{iid}', _seg('DESPERTA_OFICIOS').get('mitica_desfaz', 0))
    except ImportError: pass
    _apl(E, ef, t, tipo='forjar', onde=lid, quem=[pid])
    return t + '. Os anos e a mão pagos não voltam.'


# ---------- o que a peça faz no corpo e na luta ----------
def _fogo_de(E, it): return _mitica(E, it).get('fogo') if it and it.get('id') in _I(E) else None


@G.em('ficha.gente', 41)
def _ficha(E, p, F):
    if not G.vale(E): return
    eq = F.get('equip') or {}; pid = F.get('id'); m = p.get('marca') or {}
    if m.get('mao_perdida'):
        import tabelas as T
        eq['escudo'] = None
        fam = (eq.get('arma') or {}).get('familia')
        if fam and (T.FAMILIAS.get(fam) or {}).get('maos') == 2: F['pena'] = F.get('pena', 0) + TS.PENA_MAO
    pecas = [eq.get(k) for k in ('arma', 'arma2', 'escudo')] + list(eq.get('armaduras') or [])
    for c in pecas:
        fogo = _fogo_de(E, c)
        if not fogo: continue
        c['fa_fogo'] = fogo; extra = dict(velho='nao_quebra', dragao='temivel').get(fogo)
        if extra and not any(x.get('chave') == extra for x in c.get('efeitos') or []): c['efeitos'] = list(c.get('efeitos') or []) + [dict(chave=extra)]
        if fogo == 'raio': F['fa_raio'] = True
        if fogo == 'fera': F['fa_acesa'] = True
        teto = (E['lugares'].get(p.get('lugar')) or {}).get('tipo') in ('sala', 'masmorra') and not _E().fora(E, pid)
        if (fogo == 'raio' and teto) or (fogo == 'frio' and e_bloco(E) == 3):
            c['cat'] = max(0, c['cat'] - 1)
            if fogo == 'frio': c['efeitos'] = []


@G.em('ficha.peca', 41)
def _ficha_peca(it, w):
    if it.get('fa_fogo'): w['fa_fogo'] = it['fa_fogo']


@G.em('luta.abre', 41)
def _abre(S):
    q = [f for f in S.get('L') or [] if f.get('fa_raio')]
    if len(q) == 1: q[0]['ini_mod'] = q[0].get('ini_mod', 0) + 100; q[0]['fa_raio_posto'] = True


@G.em('luta.fecha_rodada', 41)
def _fecha(S):
    for f in S.get('L') or []:
        if f.pop('fa_raio_posto', None): f['ini_mod'] -= 100


@G.em('luta.cenario', 41)
def _cenario(E, S, C):
    if not G.vale(E) or not isinstance(C.get('tempo'), list) or 'escuro' not in C['tempo']: return
    if any(f.get('fa_acesa') for f in (S or {}).get('L') or []): C['tempo'].remove('escuro')


@G.em('presenca.recusa', 41)
def _presenca_nao(E, pid, iid, k):
    it = _I(E).get(iid) or {}; m = _mitica(E, it) if it else {}
    coroa = _A().pm(E, iid).get('coroa') if it else None
    if coroa and coroa > _dia(E): return f"o primeiro uso de {it['nome']} é do reino: a presença só a partir do Dia {coroa}"
    if m.get('fogo') == 'frio' and e_bloco(E) == 3: return f"{it['nome']} ao meio-dia é ferro comum"
    if m.get('palavra') == 'lugar' and m.get('alvo') and m['alvo'] != E['gente'][pid]['lugar']: return f"{it['nome']} só faz presença {_E().em(E, m['alvo'])}"


@G.em('presenca.cada', 41)
def _presenca_cada(dias, E, pid, iid):
    it = _I(E).get(iid) or {}; m = _mitica(E, it) if it else {}
    if m.get('modo') == 'inteira' or (m.get('palavra') == 'lugar' and m.get('alvo') == E['gente'][pid]['lugar']): return min(dias, 14)
    return dias


@G.em('venda.recusa', 41)
def _venda(E, pid, iid, a_quem):
    if not G.vale(E): return None
    it = _I(E).get(iid) or {}
    if it.get('cat', 0) == 6 and it.get('tipo') != 'nucleo': return f"{it['nome']} não se vende: ninguém tem o preço dela, e ela não vai por prata"
    return None


@G.em('obra.valor', 41)
def _valor(c, E, pid, o):
    m = (E['gente'].get(pid) or {}).get('marca') or {}
    if m.get('mao_perdida') and c.get('oficio') == 'forja': _O().na_parte(c, 'tecnica', 'a mão que falta', -2 if m.get('prep_ajudante') else -4)
    return c


def pode_consertar(E, pid, it):
    """True, ou o porquê de esta peça de categoria 6 não ir ao conserto nesta mão"""
    fogo = _mitica(E, it).get('fogo')
    if _O().mao(E['gente'][pid], _O().oficio_de(it)) < TS.MAO_CHEIA: return f"{it['nome']} pede mão de grau {TS.MAO_CHEIA}"
    if fogo == 'velho' or not fogo: return True
    b = _A().panela(E, pid)
    return True if b and b.get('fogo') == fogo else f"{it['nome']} pede o fogo em que nasceu, na panela"


# ---------- o mundo ----------
def vira(E):
    """a virada da saga: o rumor, os fogos que comem, a obra que sai menor, os preços que andam, o rival. -> linhas para o jogador"""
    if not G.vale(E): return []
    A = _A(); L = []; e = _E(); hoje = _dia(E)
    O_ = _oc(E)
    for pid, p in list(E['gente'].items()):
        b = ((p.get('marca') or {}).get('ativas') or {}).get('brasa')
        if not isinstance(b, dict) or b.get('fogo') not in ('velho', 'fera') or p.get('estado') != 'vivo' or b.get('ate', 0) < hoje - 1: continue
        come = TS.FOGOS[b['fogo']]['come']; a = copy.deepcopy(p['marca']['ativas'])
        if (p.get('carga') or {}).get('carvão', 0) >= come:
            a['brasa']['ate'] = hoje + 1; ef = [['pessoa', pid, 'carga.carvão', 'soma', -come], ['pessoa', pid, 'marca.ativas', 'poe', a]]
        else:
            a.pop('brasa'); ef = [['pessoa', pid, 'marca.ativas', 'poe', a]]
            if p.get('jogador'): L.append(f"{TS.FOGOS[b['fogo']]['nome']} morreu de fome: faltou carvão ({come} por dia).")
        A.ap_mole(E, 'variedade', ef, quem=[pid], texto='o fogo da panela come')
    for k in sorted(k for k in O_ if k.startswith('saga/')):
        pid = k.split('/', 1)[1]; r = reg(E, pid)
        if not r or r.get('estado') == 'fim' or not _vivo(E, pid): continue
        L += _vira_saga(E, pid, r)
    for iid, it in list(_I(E).items()):
        m = it.get('mitica') or (A.pm(E, iid).get('mitica') if O_.get('peca/' + iid) else None)
        if not m or iid not in _I(E): continue
        d = it.get('dono')
        precos = (m.get('preco'), m.get('preco_mais'))
        if 'anos' in precos and d and _vivo(E, d):
            x = A.pm(E, iid); u = x.get('u_presenca')
            if u is not None and u != x.get('anos_dia'):
                mm = (E['gente'][d].get('marca') or {}).get('anos_a_mais') or 0
                A.ap_mole(E, 'variedade', [['pessoa', d, 'marca.anos_a_mais', 'poe', mm + 1], _poe('peca/' + iid, dict(x, anos_dia=u))], quem=[d], texto='a presença leva um ano')
                if E['gente'][d].get('jogador'): L.append(f"A presença de {it['nome']} levou um ano dele.")
        if 'nome' in precos and hoje - m.get('d', hoje) == 91 and m.get('quem') and E['gente'].get(m['quem'], {}).get('jogador'):
            A.ap_mole(E, 'variedade', [['item', iid, 'historia', 'junta', f'Dia {hoje}: outro diz que a fez']], texto='outro diz que a fez')
            L.append(f"Na praça, outro diz que fez {it['nome']}.")
    L += _carta(E)
    L += _rival(E)
    return L


def _vira_saga(E, pid, r):
    A = _A(); L = []; hoje = _dia(E); e = _E(); ele = bool(_P(E, pid).get('jogador')); mudou = False; ef = []
    o = _obra(E, pid)
    if r['estado'] == 'acesa' and o and o.get('forca') and o['blocos'] >= o['pede'] and (_I(E).get(o.get('nucleo')) or {}).get('dono') == pid:      # o núcleo que mudou de mão não vai ao fogo: resta largar, e o `continua` o diz
        try:
            F = _O().remata(E, o['id'])
            if ele: E.setdefault('_disse', []).append(F['texto'])
            return [F['texto']] if ele else []
        except SystemExit as x: A.ap_mole.caiu += 1; A.ap_mole.porque = str(x)
        return []
    if r['estado'] == 'portas' and r.get('rumor', 0) > 0 and hoje - r.get('rumor_d', hoje) >= 60:
        r['rumor'] -= 1; r['rumor_d'] = hoje; mudou = True
    ja = r.setdefault('degraus', [])
    d = next((n for n in range(1, r.get('rumor', 0) + 1) if n not in ja), None)
    if d is not None and ele:
        t = TS.RUMOR[d]; feito = True
        if d == 3:
            c = _P(E, pid).get('carga') or {}
            import materiais
            alvo = sorted((b for b, n in c.items() if n > 0 and b.partition(':')[0] in materiais.MAT), key=lambda b: (-materiais.MAT[b.partition(':')[0]]['cat'], b))
            o_guard = o and _guarda_ali(E, o)
            if alvo and not o_guard: ef.append(['pessoa', pid, 'carga.' + alvo[0], 'soma', -1]); t += f" Levou 1 de {e.nome_bem(alvo[0], _P(E, pid))}."
            else: t += ' Não levou nada.'
        if d == 4:
            import caixa
            C = TS.CARTA; ate = hoje + TS.CARTA_PRAZO
            x = caixa.nova(E, e.onde(E, pid), f'uma resposta sobre a obra: proteção, juramento ou recusa (sem resposta até o Dia {ate}, vale a proteção)', ate,
                           dict(a=f"aceitar a proteção: o primeiro uso é da coroa ({C['dias']} dias sem presença depois de pronta)",
                                b=f"jurar que não a usa contra o reino: quando ficar pronta o reino cobra {C['jurar']} de prata (sem ela, {C['dias']} dias sem presença)",
                                c=f"recusar: o fiscal leva {C['recusar']} de prata (o que houver), e com o fogo apagado não se acende por {C['dias']} dias"),
                           dict(a=[_poe('saga_carta/' + pid, dict(c='a'))], b=[_poe('saga_carta/' + pid, dict(c='b'))], c=[_poe('saga_carta/' + pid, dict(c='c', ate=hoje + C['dias'], deve=C['recusar']))]), 'a')
            feito = x is not None
        if feito: ja.append(d); mudou = True; L.append(f'Rumor: {t}')
    if mudou: A.ap_mole(E, 'variedade', ef + [_grava(pid, r)], quem=[pid], texto='o que se ouve da obra chega')
    return L


def _carta(E):
    """o que a resposta à carta cobra: o fiscal (na virada seguinte) e, com a peça pronta, a coroa e o juramento"""
    L = []; A = _A(); hoje = _dia(E); C = TS.CARTA
    for k, x in list(_oc(E).items()):
        if not k.startswith('saga_carta/') or not isinstance(x, dict) or x.get('pago'): continue
        pid = k.split('/', 1)[1]; p = E['gente'].get(pid) or {}; r = reg(E, pid) or {}; eu = p.get('jogador'); tem = int(p.get('moedas') or 0)
        if x.get('c') == 'c' and x.get('deve'):
            v = min(x['deve'], tem)
            A.ap_mole(E, 'variedade', ([['pessoa', pid, 'moedas', 'soma', -v]] if v else []) + [_poe(k, dict(x, deve=0, pago=True))], quem=[pid], texto='o fiscal do reino passa')
            if eu: L.append(f'O fiscal do reino passa pela recusa: leva {v} de prata.')
            continue
        iid = r.get('obra') if r.get('estado') == 'fim' else None
        if not iid or iid not in _I(E): continue
        preso = x.get('c') == 'a'; ef = []; nome = _I(E)[iid]['nome']
        if x.get('c') == 'b':
            if tem >= C['jurar']: ef.append(['pessoa', pid, 'moedas', 'soma', -C['jurar']]); t = f"O reino cobra o juramento: {C['jurar']} de prata."
            else: preso = True; t = f"O reino cobra o juramento e você não tem {C['jurar']} de prata: "
        else: t = ''
        if preso: ef.append(_poe('peca/' + iid, dict(A.pm(E, iid), coroa=hoje + C['dias']))); t += f"o primeiro uso de {nome} é da coroa, até o Dia {hoje + C['dias']}."
        A.ap_mole(E, 'variedade', ef + [_poe(k, dict(x, pago=True))], quem=[pid], texto='o reino cobra a carta')
        if eu and t: L.append(t[0].upper() + t[1:])
    return L


# ---------- o rival ----------
def _rival_escolhe(E, pid):
    cfg = _seg('RIVAL'); e = _E(); lid = _P(E, pid).get('lugar'); mao = cfg.get('mao', 6); O = _O()
    L = []
    for q, x in E['gente'].items():
        if q == pid or x.get('estado') != 'vivo' or x.get('jogador') or x.get('lugar') == lid: continue
        if ((x.get('afeto') or {}).get(pid) or {}).get('a', 0) >= 40 or pid in (x.get('lacos') or {}): continue
        m = O.mao(x, 'forja')
        if m >= mao: L.append((m, e.sorte_fixa(E, 'SAGA|rival|' + q).random(), q))
    return max(L)[2] if L else None


def _rival(E):
    A = _A(); e = _E(); hoje = _dia(E); x = copy.deepcopy(_oc(E).get('SAGA/mundo'))
    sagas = [(k.split('/', 1)[1], v) for k, v in _oc(E).items() if k.startswith('saga/') and isinstance(v, dict) and _P(E, k.split('/', 1)[1]).get('jogador')]
    if not x or x.get('fim') is not None:
        if x and hoje - x['fim'] < TS.ENTRE_SAGAS: return []
        novo = next(((pid, v) for pid, v in sagas if v.get('estado') != 'fim' and v.get('portas') and v.get('d') != (x or {}).get('da')), None)
        if not novo: return []
        q = _rival_escolhe(E, novo[0])
        if q: A.ap_mole(E, 'variedade', [_poe('SAGA/mundo', dict(quem=q, d=hoje, portas=0, fim=None, da=novo[1].get('d'), contra=novo[0]))], texto='(segredo do Mestre) alguém começa a juntar as portas dele')
        return []
    q = x['quem']; pid = x.get('contra')
    if not _vivo(E, q): A.ap_mole(E, 'variedade', [_poe('SAGA/mundo', dict(x, fim=hoje))], texto='(segredo do Mestre) o rival morre com a obra por fazer'); return []
    rumor3 = any(v.get('rumor', 0) >= 3 for p, v in sagas if p == pid)
    if (hoje - x['d']) % TS.CADA_RIVAL or hoje == x['d'] or (hoje - x['d'] < TS.RIVAL_ESPERA and not rumor3): return []
    if e.sorte(E, 'SAGA|rival|porta').random() >= .5: return []
    x['portas'] = min(6, x['portas'] + 1)
    if x['portas'] < 6: A.ap_mole(E, 'variedade', [_poe('SAGA/mundo', x)], texto='(segredo do Mestre) o rival abre uma porta'); return []
    fogos = [f for f in TS.FOGOS if not gasto(E, 'fogo', f)]; lugares = [l for l in TS.FORJAS if onde(E, l) and not gasto(E, 'lugar', l)]
    if not fogos or not lugares: A.ap_mole(E, 'variedade', [_poe('SAGA/mundo', dict(x, fim=hoje))], texto='(segredo do Mestre) o rival não acha com que acender'); return []
    R = e.sorte(E, 'SAGA|rival|fim'); fogo = fogos[R.randrange(len(fogos))]; lugar = lugares[R.randrange(len(lugares))]; s = R.random()
    f = 'nasce' if s < .25 else 'muda' if s < .65 else 'menor'
    import itens
    cat = 6 if f == 'nasce' else 5
    it = itens.item('arma', cat, f"Espada {TS.FOGOS[fogo]['epiteto']}", familia='espada'); it['dono'] = q
    if f != 'menor': it['mitica'] = dict(fogo=fogo, lugar=lugar, saber=None, preco=None, palavra=None, alvo=None, presenca=[TS.PRESENCA_DE[TS.FOGOS[fogo]['ess']]], modo='uma', muda=f == 'muda', dado=False, quem=q, d=hoje)
    it['historia'] = [f'Dia {hoje}: {_nm(E, q)} a fez']
    iid = f"i{E['itens']['seq'] + 1:04d}"; lid = onde(E, lugar)
    import noticias
    ef = [['item', 'nasce', it]] + _gasta_ef(E, fogo, lugar, iid) + [_poe('SAGA/mundo', dict(x, fim=hoje, iid=iid))]
    ef += noticias.nova(E, lid, f'uma coluna de luz subiu {e.em(E, lid)}', peso=3, janela=True, ja=ef)
    if not A.ap_mole(E, 'variedade', ef, onde=lid, texto=f'uma coluna de luz sobe {e.em(E, lid)}'): return []
    return [f'Uma coluna de luz, longe: outro acendeu {e.em(E, lid)}.']


def c_rival(E, pid, a):
    x = _oc(E).get('SAGA/mundo') or {}; e = _E(); q = x.get('quem'); como = a[0] if a else None; r = saga(E, pid)
    if not q or x.get('fim') is not None or not _vivo(E, q) or e.onde(E, q) != e.onde(E, pid) or not r: sys.exit('não há rival aqui. Nada mudou.')
    if como not in ('junta', 'vende', 'atrasa', 'rouba'): sys.exit(f'{_nm(E, q)} junta as portas dele. Um trato a cada {TS.RIVAL_ENTRE_TRATOS} dias, 1 bloco: `saga rival junta` (a saga dele acaba, e ele abre a você a porta do saber) | `vende` (ele paga {100 * x.get('portas', 0) + 100} de prata para ouvir uma porta sua, e fica uma porta mais perto) | `atrasa` (Astúcia contra {TS.RIVAL_CD[0]}, {_pct(chance_teste(E, pid, 'Astúcia', TS.RIVAL_CD[0]))}: ele perde 1 porta) | `rouba` (Agilidade contra {TS.RIVAL_CD[1]}, {_pct(chance_teste(E, pid, 'Agilidade', TS.RIVAL_CD[1]))}: ele perde 2). Quem falha ao atrasar ou roubar é percebido: rancor +{TS.RIVAL_RANCOR}. Nada mudou.')
    if _dia(E) - x.get('trato_d', -999) < TS.RIVAL_ENTRE_TRATOS: sys.exit(f"já houve trato com {_nm(E, q)} esta semana: de novo no Dia {x['trato_d'] + TS.RIVAL_ENTRE_TRATOS}. Nada mudou.")
    x2 = dict(x, trato_d=_dia(E))
    if como == 'junta' and r['estado'] == 'acesa': sys.exit('o fogo está aceso: as portas fecharam, e o saber dele já não entra. Nada mudou.')
    if como == 'junta':
        ef = [_poe('SAGA/mundo', dict(x2, fim=_dia(E))), _grava(pid, dict(r, portas=dict(r['portas'], saber=dict(v='mestre', d=_dia(E), de=q))))]
        t = f'{_nm(E, q)} segura a tenaz com ele: o saber de mestre se abre, e a saga dele acaba'
    elif como == 'vende':
        ja = list(x.get('vendidas') or []); resta = [k for k in r.get('portas') or {} if k not in ja]
        if not resta: sys.exit('você não tem porta aberta que ainda não tenha contado. Nada mudou.')
        if x.get('portas', 0) >= 6: sys.exit(f'{_nm(E, q)} não quer mais nenhuma porta. Nada mudou.')
        v = 100 * x.get('portas', 0) + 100
        if int(_P(E, q).get('moedas') or 0) < v: sys.exit(f'{_nm(E, q)} não tem os {v} de prata. Nada mudou.')
        ef = [_poe('SAGA/mundo', dict(x2, portas=x.get('portas', 0) + 1, vendidas=ja + resta[:1])), ['pessoa', q, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]]; t = f'{_nm(E, q)} paga {v} de prata para ouvir como você abriu uma porta (ele fica uma porta mais perto)'
    else:
        atr, cd = ('Astúcia', TS.RIVAL_CD[0]) if como == 'atrasa' else ('Agilidade', TS.RIVAL_CD[1])
        import teste
        T_ = teste.rola(E, f'{como} o rival', atr, cd, quem=pid)
        ef = [_poe('SAGA/mundo', dict(x2, portas=max(0, x.get('portas', 0) - (1 if como == 'atrasa' else 2)), d=_dia(E)))] if T_['passou'] else [_poe('SAGA/mundo', x2), ['pessoa', q, f'afeto.{pid}', 'soma', dict(a=0, r=TS.RIVAL_RANCOR)]]
        t = teste.diz(E, T_) + ('\nO rival se atrasa' if T_['passou'] else f'\n{_nm(E, q)} percebe: rancor +{TS.RIVAL_RANCOR}')
    _apl(E, ef, f'{_nm(E, pid)} trata com o rival', quem=[pid, q])
    import ato
    ato.passa(E, pid, 1, 'investigar', esforco='leve', texto=f'{_nm(E, pid)} trata com o rival', para=False)
    return t + '. (1 bloco)'


# ---------- a morte ----------
def morreu(E, pid):
    """(forja_alta, no ponto morte) o que a morte de pid deixa na saga e nas peças: os efeitos"""
    ef = []; A = _A(); r = reg(E, pid)
    if r and r.get('estado') != 'fim':
        h = _P(E, pid).get('herdeiro')
        if r['estado'] == 'acesa':
            fogo = (r['portas'].get('fogo') or {}).get('v'); lugar = (r['portas'].get('lugar') or {}).get('v')
            if fogo: ef.append(_poe('mitica/fogo/' + fogo, dict(iid=None, dia=_dia(E))))
            if lugar: ef.append(_poe('mitica/lugar/' + lugar, dict(iid=None, dia=_dia(E))))
        elif h and _vivo(E, h) and not saga(E, h):
            x = copy.deepcopy(r); x['portas'] = {k: v for k, v in x['portas'].items() if k not in ('saber', 'preco', 'palavra')}; x['estado'] = 'portas'; [x.pop(z, None) for z in ('pago', 'noites', 'noite_d', 'mestre')]      # o preço é de quem o pagou
            ef.append(_grava(h, x))
        ef.append(_grava(pid, dict(r, estado='fim')))
    nome = _P(E, pid).get('nome'); it_ja = []
    for iid, it in list(_I(E).items()):
        if it.get('cat', 0) < 5: continue
        m = _mitica(E, it)
        if m.get('palavra') == 'alguem' and m.get('alvo') == pid: ef.append(_poe('peca/' + iid, dict(A.pm(E, iid), dorme=_dia(E) + 91)))
        if m.get('palavra') == 'contra' and m.get('alvo') in (pid, nome) and not it_ja:
            x, _ = cumpre_ef(E, iid); ef += x; it_ja.append(iid)
    return ef


# ---------- o quadro e a linha de comando ----------
def c_abre(E, pid, a):
    if saga(E, pid): sys.exit('já há uma saga aberta. Nada mudou.')
    if _queimou(E, pid): sys.exit('ele pagou com o saber de fazer outra. Nada mudou.')
    ant = reg(E, pid)
    import tabelas as T, itens
    tipo = a[0] if a else None; x = a[1] if len(a) > 1 else None
    if tipo not in ('arma', 'armadura', 'escudo') or (tipo == 'arma' and x not in itens.FAMILIAS) or (tipo == 'armadura' and x not in itens.MATERIAIS):
        sys.exit(f"`saga abre arma FAMÍLIA` ({', '.join(itens.FAMILIAS)}), `saga abre armadura MATERIAL` ({', '.join(itens.MATERIAIS)}) ou `saga abre escudo`. Nada mudou.")
    r = dict(d=_dia(E), estado='portas', tipo=tipo, familia=x if tipo == 'arma' else None, material=x if tipo == 'armadura' else None, portas={}, rumor=0, rumor_d=_dia(E), degraus=[])
    r['oficio'] = _O().oficio_de(_molde(E, r))
    if ant.get('pago'):      # o preço da que se soltou: a porta dele já vem aberta, com o que de fato se pagou
        r['pago'] = True
        if (ant.get('portas') or {}).get('preco'): r['portas']['preco'] = {a: b for a, b in ant['portas']['preco'].items() if a != 'mais'}
    _apl(E, [_grava(pid, r)], f'{_nm(E, pid)} começa a juntar o que uma obra dessas pede', quem=[pid])
    return 'A saga está aberta. Sete portas; as três primeiras: a matéria, o núcleo, o fogo.\n' + quadro(E, pid)


def acende_diz(E, pid, r):
    """o que acender leva, dito antes de acender"""
    p = E['gente'][pid]; P = r['portas']; paga = P['preco'].get('paga')
    return (f"Acender gasta {', '.join(f'{n} de {_E().nome_bem(b, p)}' for b, n in _custo_materia(E, pid, r).items())}; "
            + ('o preço já está pago' if r.get('pago') else f"cobra o preço na hora ({_preco_diz(E, pid, P['preco']['v'], P['preco'].get('obra'))}{f'; quem paga é {_nm(E, paga)}' if paga else ''})")
            + '; o fogo sai da panela para a obra; e o rumor vai a 7. Feita a obra, o fogo e o lugar não voltam, saia o que sair; o núcleo fica na peça, ' + ('ou, se ela se soltar, volta a ser bicho num ermo, e só vencendo-o ele volta.' if _A().foge(E, P['nucleo']['v'], onde(E, P['lugar']['v'])) else 'ou, se ela se soltar, se perde: desse bicho não há outro que ande nos ermos.'))


def quadro(E, pid):
    r = saga(E, pid); e = _E(); p = E['gente'][pid]
    if not r:
        return 'Nenhuma saga. Abre-se com `forja_alta.py saga abre arma FAMÍLIA | armadura MATERIAL | escudo`.'
    P = abertas(E, pid, r); L = [f"A MÍTICA de {p['nome']}: {r.get('familia') or r['tipo']}" + (' (o fogo morreu)' if (_obra(E, pid) or {}).get('forca') else ' (o fogo está aceso)' if r['estado'] == 'acesa' else '')]
    nomeadas = max(3, len(P) + 1); n = 0
    for k in TS.PORTAS:
        n += 1
        if k in P:
            v = P[k]['v']
            d = e.nome_bem(v, p) if k == 'materia' else (_I(E).get(v) or {}).get('nome', 'o núcleo') if k == 'nucleo' else TS.FOGOS[v]['nome'] if k == 'fogo' else TS.FORJAS[v]['nome'] if k == 'lugar' \
                else TS.SABERES[v] if k == 'saber' else TS.PRECOS[v]['diz'] if k == 'preco' else TS.PALAVRAS[v]
            L.append(f"  [x] {TS.PORTA_NOME[k]}: {d}" + (' (já está pago: acender não cobra outro)' if k == 'preco' and r.get('pago') and r['estado'] == 'portas' else ''))
        elif k in r['portas']: L.append(f"  [ ] {TS.PORTA_NOME[k]}: fechou-se ({_porta_nao(E, pid, r, k)})")
        else: L.append(f"  [ ] {TS.PORTA_NOME[k]}" if n <= nomeadas else '  [ ] ?')
    if 'fogo' in P and 'preco' not in P and r['estado'] == 'portas':
        L.append('  O fogo pede um destes: ' + ' | '.join(f'{x} ({_preco_diz(E, pid, x)})' for x in tres_precos(E, pid)))
    if r['estado'] == 'portas': L += ['  ' + x for x in parcelas_diz(E, pid, r)]
    L.append(f"  o que se ouve: {r.get('rumor', 0)} de 7" + (' (cada porta que se abre com gente por perto soma 1; acender leva a 7)' if r['estado'] == 'portas' else ''))
    o = _obra(E, pid)
    if o: c = conta_morta(E, pid, o) if o.get('forca') else conta(E, pid, o)
    if o: L += [f"  a obra {o['id']}: {o['blocos']} de {o['pede']} blocos, {len(o.get('vig') or [])} de 7 vigílias{'; ' + x if (x := perdidas_diz(E, pid, o)) else ''}. " + (morta_diz(E, pid, o)[0].upper() + morta_diz(E, pid, o)[1:] + '.' if o.get('forca') else chance_diz(c['saga'])) + (' ' + x if (x := corpo_diz(c)) else ''), '  ' + larga_diz(E, o)]
    elif all(k in P for k in TS.PORTAS if k != TS.SEM_PORTA):
        mao = _O().mao(p, r.get('oficio') or 'forja')
        if mao < TS.MAO: L.append('  Seu braço ainda não segura isto. As portas esperam.')
        else:
            if nao := _nao_acende(E, pid, r): L.append(f'  Hoje não se acende: {nao}')
            try: L += ['  ' + x for x in _chances_hoje(E, pid, r)] + ['  ' + acende_diz(E, pid, r)]
            except SystemExit as x: L.append(f'  Hoje não se acende: {x}')
            if mao < TS.MAO_CHEIA: L.append(f'  Aviso: com mão {mao} a obra paga {TS.PENA_MAO}.')
    return '\n'.join(L)


def c_velho(E, pid, a):
    r = saga(E, pid); q = a[0] if a else None
    if not r or 2 not in r.get('degraus', []) or r.get('velho'): sys.exit('ninguém perguntou nada. Nada mudou.')
    if q not in ('conta', 'manda'): sys.exit('`saga velho conta|manda`. Nada mudou.')
    r['velho'] = q
    if q == 'conta': r['erros'] = True; _rumor_ef(E, pid, r)
    _apl(E, [_grava(pid, r)], f"{_nm(E, pid)} {'conta o que falta' if q == 'conta' else 'manda o velho embora'}", quem=[pid])
    return 'O velho ouve, e conta três erros que viu (`saga porta saber erro`). O rumor sobe.' if q == 'conta' else 'O velho vai embora, e os três erros com ele.'


def c_despista(E, pid, a):
    r = saga(E, pid)
    if not r or not r.get('rumor'): sys.exit('não há rastro a apagar. Nada mudou.')
    if r.get('despistou') == len(r['portas']): sys.exit('já tentou: só depois de outra porta. Nada mudou.')
    if 'vai' not in a: return f"Espalhar uma história torta: Astúcia contra 30 ({_pct(chance_teste(E, pid, 'Astúcia', 30))}); passando, o rumor cai 1; falhando, não há outra tentativa até outra porta. Para fazer: `forja_alta.py saga despista vai`."
    import teste
    T_ = teste.rola(E, 'despistar', 'Astúcia', 30, quem=pid); r['despistou'] = len(r['portas'])
    if T_['passou']: r['rumor'] -= 1
    _apl(E, [_grava(pid, r)], f'{_nm(E, pid)} espalha uma história torta', tipo='investigar', quem=[pid])
    return teste.diz(E, T_) + ('\nO rumor cai 1.' if T_['passou'] else '\nNinguém engoliu.')


CMDS = dict(abre=c_abre, porta=c_porta, fogo=c_fogo, acende=c_acende, vigia=c_vigia, guarda=c_guarda, velho=c_velho, despista=c_despista, rival=c_rival, desfaz=c_desfaz, conselho=c_conselho, cumpre=c_cumpre)


def c_saga(E, a):
    if not G.vale(E): sys.exit('nada disso aqui. Nada mudou.')
    pid = _E().eu(E)
    if not pid or not _vivo(E, pid): sys.exit('não há quem faça. Nada mudou.')
    if not a: return quadro(E, pid)
    fn = CMDS.get(a[0])
    if not fn: sys.exit('os verbos da saga: ' + ', '.join(CMDS) + '. Nada mudou.')
    return fn(E, pid, list(a[1:]))


def linhas_mesa(E):
    pid = _E().eu(E); r = saga(E, pid) if pid else None
    if not r: return []
    o = _obra(E, pid)
    if o: k = len(o.get('vig') or []); return [f"a obra grande pergunta: saga vigia a|b" if k < 7 and o['blocos'] >= _alvo(k) and not o.get('forca') else f"{'a obra grande, de fogo morto' if o.get('forca') else 'o fogo da obra grande'}: {o['blocos']}/{o['pede']}" + ('' if _guarda_ali(E, o) or o.get('forca') else ', sem guarda') + ('; ' + x if (x := perdidas_diz(E, pid, o)) else '')]
    return [f"a Mítica: {len(abertas(E, pid, r))} de 7 portas"]


def linhas_voce(E):
    pid = _E().eu(E); m = (_P(E, pid).get('marca') or {}) if pid else {}; L = []
    if m.get('anos_a_mais'): L.append(f"Leva {_E().tantos(m['anos_a_mais'], 'ano')} a mais no corpo.")
    if m.get('mao_perdida'): L.append('A mão esquerda foi paga: sem escudo, arma de duas mãos −12, −4 na técnica da forja.')
    if m.get('saber_queimado'): L.append('Pagou o saber: nada acima da Épica.')
    b = _A().panela(E, pid) if pid else None
    if b and b.get('fogo') in TS.FOGOS: L.append(f"Na panela: {TS.FOGOS[b['fogo']]['nome']} ({TS.FOGOS[b['fogo']]['mata']}).")
    return L


def linhas_mestre(E):
    L = []; x = _oc(E).get('SAGA/mundo')
    if x and x.get('fim') is None: L.append(f"saga: {_nm(E, x['quem'])} junta as portas dele ({x['portas']} de 6)")
    for k, v in _oc(E).items():
        if k.startswith('saga/') and v.get('estado') != 'fim': L.append(f"saga de {_nm(E, k.split('/', 1)[1])}: {len(v.get('portas') or {})} portas, rumor {v.get('rumor', 0)}, degraus {v.get('degraus')}")
    return L


def linhas_retomar(E):
    pid = _E().eu(E)
    return [x + ' (`forja_alta.py saga`)' for x in linhas_mesa(E)] if pid else []


@G.em('obra.fechou', 90)
def _voz(E, pid, iid, o):
    """a quinta vigília: respondida, o núcleo nasce pedindo mais (grau 2); calada, grau 1"""
    if o.get('oo') != 'saga' or not iid or iid not in _I(E) or not _I(E)[iid].get('nucleo_de'): return []
    v = next((l for k, l in o.get('vig') or [] if k == 4), None)
    if not v: return []
    import nucleos
    x = nucleos.vontade(E, iid); x['grau'] = 2 if v == 'a' else 1
    _apl(E, [_poe('peca/' + iid, dict(_A().pm(E, iid), vontade=x))], '(segredo do Mestre) a voz que falou na forja', tipo='forjar', quem=[pid])
    return ['O que falou na forja fica inquieto.' if v == 'a' else 'O que falou na forja se cala, quase de todo.']
