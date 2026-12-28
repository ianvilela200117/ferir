#!/usr/bin/env python3
"""nucleos.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 3: OS NÚCLEOS (o que nasce, o que quer, e o que se faz com ele).      (variedade)
A luta: nucleos_luta.py. Os números e as frases: tabelas_nucleos.py. O segredo: tabelas_segredo.FERAS. As regras: projeto/etapa_variedade/regras/03_nucleos.md.

  python3 nucleos.py ver [ID]                  os núcleos e as peças de núcleo que você tem; com ID, as portas abertas agora (o que não se sabe é "?")
  python3 nucleos.py olha ID                   1 bloco: a essência, o sinal e o que ele quer
  python3 nucleos.py abre ID                   3, 9 ou 27 blocos e um teste: o que ele faz e o que o desfaz
  python3 nucleos.py desfaz ID                 os mesmos blocos, e o núcleo acaba: a página que nenhum outro jeito dá
  python3 nucleos.py pergunta PESSOA ESPÉCIE   santuário, botica e mestre sabem três cada um
  python3 nucleos.py oferece ID                1 bloco: até três interessados, com o que pagam e o que dizem que farão · vende ID N
  python3 nucleos.py da ID [LUGAR]             3 blocos: o lugar onde você está passa a tê-lo (em povoado, com licença de quem manda)
  python3 nucleos.py devolve ID                no lugar certo; sem prata e sem peça
  python3 nucleos.py arranca PEÇA              o núcleo sai da peça (sua, ou de quem lhe pediu)
  python3 nucleos.py acorda PEÇA [PEÇA]        1 bloco: quais dois acordam no seu corpo
  python3 nucleos.py alimenta PEÇA [...]       o que ela pede, quando não se faz sozinho
  python3 nucleos.py usa PEÇA [ALVO]           o que o poder faz fora da luta · jura PEÇA PESSOA
  python3 nucleos.py mestre · volta ESPÉCIE "o que houve" · quebrou ID      SÓ O MESTRE (o último: a promessa do núcleo dado se quebrou)

O QUE O MUNDO GUARDA (mundo.oculto)
  'nucleo/IID'   dict(humor, k (a chave, se é de chefe com nome), lid (onde o bicho morreu), dia (desde quando está nesta mão), dono, cala, ofertas, visto, noticia, tentou, forno (o dia em que foi ao ferro de uma obra: a conta dos dias parou ali), fim)
  'peca/IID'     .vontade = dict(grau, dia, agrado, acordo, dono, ult (o último agrado), toma (quantas vezes), avisa, sabe, h (o humor), lug, mortos...) · .mudo · .jurada · .longe · .fechada · .presa
  'nucleos/mortos' {LID|ESP: n} · 'nucleos/comeu' {LID: dict(esp, k, cat)} · 'nucleos/volta' {ESP: dia} · 'nucleos/paz' {ESP: até o dia} · 'nucleos/odio' · 'nucleos/recado' [dia, texto] · 'nucleos/sonho' [dia, quais]
  'despertar' e 'despertar/...'   só `desperta_ef` escreve
"""
import fnmatch, random, sys
import ganchos as G, tabelas as T, tabelas_nucleos as TN

NC = TN.NUCLEOS; AVULSOS = ('arma', 'armadura', 'escudo', 'foco', 'amuleto', 'ferramenta')


def _seg(k):
    import tabelas_segredo as TS; return TS.FERAS.get(k) or {}


def _o(E): return E['mundo'].get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _I(E): return E['itens']['itens']
def _nm(E, q): return (E['gente'].get(q) or {}).get('nome') or 'alguém'
def _pid(E, p): return p.get('id') if p.get('id') in E['gente'] else next((k for k, q in E['gente'].items() if q is p), None)
def _vivo(E, q): return (E['gente'].get(q) or {}).get('estado') == 'vivo'
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _bl(n): return f'{n} bloco' + ('' if n == 1 else 's')


# ---------- de que é, e o que vale
def _chefe(k): return _seg('CHEFE').get(k) if k and k not in NC else None


def especie_de(k):
    """a espécie da tabela que dá o poder a este núcleo (o corpo do chefe com nome; a chave de dragão, a do tipo dele); None no que não tem"""
    if k in NC: return k
    if k in TN.LE_COMO: return TN.LE_COMO[k]
    if k in TN.SO_CATEGORIA or not k: return None
    c = _chefe(k)
    if c: return especie_de(c.get('corpo')) if c.get('corpo') != k else None
    return next((e for e, d in NC.items() if any(fnmatch.fnmatch(k, x) for x in d.get('de') or ())), None)


def essencia_de(k):
    """a essência do núcleo: a do chefe com nome, se é de um; senão a da espécie"""
    c = _seg('CHEFE').get(k) if k else None
    if c and c.get('ess'): return c['ess']
    e = especie_de(k); return NC[e]['ess'] if e else None


def quer_de(k):
    """o contador que atende (a primeira palavra do `quer`): o do chefe com nome é dele"""
    import tabelas_chefes as TC
    q = getattr(TC, 'QUER', {}).get(k)
    if q: return q
    e = especie_de(k); return NC[e]['quer'].split(':')[0] if e else None


def quer_diz(k):
    e = especie_de(k); q = quer_de(k)
    if e and NC[e]['quer'].split(':')[0] == q: return NC[e]['quer']
    return next((d['quer'] for d in NC.values() if d['quer'].split(':')[0] == q), q or '')


def chave_do(E, iid):
    """a chave do núcleo deste item (núcleo solto ou peça): a do chefe com nome, se ele era de um"""
    it = _I(E).get(iid) or {}
    return it.get('nucleo_de') if it.get('tipo') != 'nucleo' else (_o(E).get('nucleo/' + iid) or {}).get('k') or it.get('de')


def _reg(E, iid): return _o(E).get('nucleo/' + iid) or {}
def _peca(E, iid): return _o(E).get('peca/' + iid) or {}
def humor_do(E, iid): return _reg(E, iid).get('humor') or (_I(E).get(iid) or {}).get('humor') or 'desperto'


def cat_de(E, iid):
    """a categoria do núcleo, como vale hoje: o que calou na mochila vale uma a menos"""
    it = _I(E)[iid]; c = it['cat'] if it.get('tipo') == 'nucleo' else min(it.get('nucleo_cat') or it['cat'], it['cat'])
    return c - 1 if it.get('tipo') == 'nucleo' and _reg(E, iid).get('cala') else c


CAT_OBRA = 3      # abaixo da Épica o núcleo não entra em obra

def com_vontade(E, it): return bool(it.get('tipo') in AVULSOS and it.get('nucleo_de') and min(it.get('nucleo_cat') or it['cat'], it['cat']) >= TN.CAT_MIN and especie_de(it['nucleo_de']) and not _peca(E, it['id']).get('mudo'))
def pecas_de(E, pid): return [it for it in _I(E).values() if it.get('nucleo_de') and it.get('dono') == pid and com_vontade(E, it)]
def na_obra(E, nid, fogo=False):
    """a obra aberta em que este núcleo está, ou None. `fogo`: só a que já teve bloco (antes do primeiro ele ainda está na mochila, e os dias contam)"""
    return next((k for k, o in (E['itens'].get('obras') or {}).items() if o.get('nucleo') == nid and (not fogo or o.get('blocos', 0) > 0)), None)


def dias_mochila(E, nid):
    """há quantos dias ele está na mochila: os que passou no ferro não contam"""
    r = _reg(E, nid); return max(0, (r.get('forno') or _dia(E)) - r.get('dia', _dia(E)))


def faltam_cala(E, nid): return max(0, TN.BRUTO['cala'] - dias_mochila(E, nid))


def entra_diz(E, nid):
    """(oficio.forjar) o núcleo que vai direto ao ferro: quanto lhe faltava para calar, e que a conta parou"""
    if nid not in _I(E) or _I(E)[nid]['cat'] < TN.CAT_MIN: return ''
    import estado; return f" (faltavam {estado.tantos(faltam_cala(E, nid), 'dia', 'dias')} para ele calar na mochila; no ferro os dias dele não contam)"


def soltos(E): return [it for it in _I(E).values() if it.get('tipo') == 'nucleo' and it['cat'] >= TN.CAT_MIN]


def humor_de(S, f):
    """(a luta) com que humor o núcleo deste corpo acorda"""
    if S.get('r', 1) > TN.FURIA_RODADAS or f.get('fera_fase') or f.get('cv_fase'): return 'em fúria'
    if not f.get('turnos_n') or f.get('veneno') and f.get('pv', 1) <= 0 and f.get('var_fim') == 'veneno': return 'dormindo'
    return 'desperto'


# ---------- a vontade
def vontade(E, iid):
    v = _peca(E, iid).get('vontade'); return dict(v) if isinstance(v, dict) else dict(grau=0, dia=_dia(E), agrado=0, acordo=0, dono=(_I(E).get(iid) or {}).get('dono'), h=(_I(E).get(iid) or {}).get('nucleo_humor') or 'desperto')


def prazo(E, iid, v=None):
    """dias desde a última vez que foi atendida até o grau subir; None no núcleo dado (não cobra dia: cobra a promessa)"""
    it = _I(E)[iid]; v = v or vontade(E, iid); h = TN.HUMOR[v.get('h') or 'desperto']['prazo']
    if h is None: return None
    q = TN.PRAZO[max(3, min(7, cat_de(E, iid)))] * h * TN.ASSENTA.get(it.get('assenta') or 'no-fogo', 1)
    if v.get('acordo'): q *= 2
    if v.get('primeiro'): q *= 2                            # o que ele pediu na bancada foi atendido (forja_alta): o primeiro prazo em dobro
    if quer_de(it['nucleo_de']) == 'comida': q /= TN.GIGANTE_DIVIDE
    return max(TN.PRAZO_MIN, int(q + .5))


def grau(E, iid): return vontade(E, iid).get('grau', 0)
def _vef(iid, v): return ['mundo', 'oculto', f'peca/{iid}.vontade', 'poe', v]


def atende_v(E, iid, v, ja=()):
    """a peça foi atendida: mexe em v (dict) e devolve os efeitos a mais (o acordo, o sonho, o contador)"""
    hoje = _dia(E); ef = []; v['dia'] = hoje; v.pop('primeiro', None); v.pop('avisa', None)
    if v['grau'] >= 4:
        if v.get('ult') == hoje: return ef
        v['seg'] = v.get('seg', 0) + 1; v['ult'] = hoje
        if v['seg'] >= TN.ACORDA_COM: v['grau'] = 1; v['seg'] = 0; v['toma'] = 0
        return ef
    if v['grau'] > 0: v['grau'] -= 1; v['ult'] = v.get('ult', hoje - TN.AGRADO_CADA); return ef
    if hoje - v.get('ult', -99) < TN.AGRADO_CADA: return ef
    v['ult'] = hoje; v['agrado'] = v.get('agrado', 0) + 1
    for n, q in TN.AGRADOS.items():
        if v['agrado'] >= q and v.get('acordo', 0) < n:
            v['acordo'] = n
            if n == 2:
                ef += desperta_ef(E, ('' if (E['gente'].get(v.get('dono')) or {}).get('jogador') else 'mundo/') + f'acordo/{iid}', -1)
                if (E['gente'].get(v.get('dono')) or {}).get('jogador'): ef += _sonho(E, iid)
    return ef


def atende_ef(E, iid, n=1, ja=()):
    """os efeitos de atender a vontade da peça (n vezes: quem chama raramente passa de 1)"""
    v = next((dict(x[4]) for x in reversed(list(ja)) if x[:3] == ['mundo', 'oculto', f'peca/{iid}.vontade']), None) or vontade(E, iid); ef = []
    for _ in range(n): ef += atende_v(E, iid, v)
    return ef + [_vef(iid, v)]


def _que_quer(E, pid, q): return [it['id'] for it in pecas_de(E, pid) if quer_de(it['nucleo_de']) == q]


def serve_ef(E, pid, q, ja=()):
    """os efeitos de `pid` ter feito `q` (um dos contadores): atende toda peça dele que pede isto. As outras áreas chamam esta"""
    return [x for i in _que_quer(E, pid, q) for x in atende_ef(E, i, ja=ja)]


def _sonho(E, iid):
    """a frase do acordo 2, em sonho, uma por capítulo"""
    S = _seg('SONHOS'); e = especie_de(_I(E)[iid]['nucleo_de']); s = _o(E).get('nucleos/sonho') or [-99, []]
    if not S or e not in S or e in s[1] or _dia(E) - s[0] < _sonho_cada(): return []
    return [_poe('nucleos/sonho', [_dia(E), s[1] + [e]]), _recado(E, f'{_I(E)[iid]["nome"]} fala no seu sonho, uma vez: "{S[e]}"' if S[e] else f'{_I(E)[iid]["nome"]} fala no seu sonho, uma vez, com uma voz que não é a dela')]


def _sonho_cada(): import tabelas_segredo as TS; return TS.FERAS.get('SONHO_CADA') or 28
def _recado(E, t): return _poe('nucleos/recado', [_dia(E), t])


# ---------- o contador do Mestre: um dono só
def desperta_ef(E, feito, n):
    """os efeitos de um feito que mexe no contador (lista vazia se nada muda). A chave é o que ACONTECEU (nasce/IID, toma/IID/dia, queima/IID, desfaz/IID, devolve/IID, acordo/IID, chefe/K...); com `mundo/`
    na frente, o que não passou pela mão do jogador, que tem teto por ano. Feito já escrito só vale se for maior, e soma a diferença. Quem lê corta em 0 e 100"""
    if not G.vale(E) or not n: return []
    o = _o(E); F = o.get('despertar/feitos') or {}; g = F.get(feito.replace('.', '-')); feito = feito.replace('.', '-')
    if isinstance(g, (int, float)):
        if abs(n) <= abs(g): return []
        q = n - g
    else: q = n
    ef = []; total = max(0, min(100, o.get('despertar') or 0))
    if feito.startswith('mundo/') and q > 0:
        A = _seg('DESPERTA'); d, s = o.get('despertar/ano') or [_dia(E), 0]
        if _dia(E) - d >= 364: d, s = _dia(E), 0
        q = max(0, min(q, A.get('ano', 15) - s)); ef.append(_poe('despertar/ano', [d, s + q]))
        if q <= 0: return []
    q = max(-total, min(100 - total, q))
    return ef + [_poe('despertar/feitos.' + feito, n)] + ([['mundo', 'oculto', 'despertar', 'soma', q]] if q else [])


def _vale(k): return (_seg('DESPERTA').get('vale') or {}).get(k, 0)
def _mundo_(E, pid): return '' if (E['gente'].get(pid) or {}).get('jogador') else 'mundo/'


# ---------- quem tem: o corpo aberto
def vem(E, lid, esp, n=None):
    """o Épico que não é chefe traz núcleo? Fixo por lugar, espécie e quantos já morreram ali: quem lê o sinal sabe antes da luta"""
    import estado
    if n is None: n = (_o(E).get('nucleos/mortos') or {}).get(f'{lid}|{esp}', 0)
    if (_seg('ENTRADA_NUC').get('certo') or {}).get(lid) == esp and _o(E).get('nucleos/certo') == lid: return True
    return estado.sorte_fixa(E, f'nucleos|{lid}|{esp}|{n}').randrange(TN.SEMPRE) == 0


def _dado_pelo_motor(k, como, cat):
    """o motor já deu um núcleo por este corpo, neste jeito de fechar?"""
    import bichos, estado
    if como in ('dragão', 'rival'): return True if como == 'dragão' else None
    if como not in ('caça', 'masmorra'): return False
    TC = bichos._tc()
    if k in getattr(TC, 'CHEFES', {}) and k not in TC.ESPECIES: return cat >= 3      # o chefe da sala: a masmorra faz o núcleo dele
    return bool(estado.especie(k)) and bichos.despojo(k, random.Random(1), cat=cat)[1] is not None      # o corpo comum: quem responde é o próprio despojo (a criatura de tabelas_criaturas, como o vampiro, não traz)


@G.em('despojo', 60)
def _despojo(E, corpos, quem, lid, como):
    """o núcleo que o motor não dá: na estrada, na guarda e na toca, sempre; na caça e na masmorra, o do corpo que a página diz que não tem. Nunca dois de um corpo"""
    import bichos, itens, estado
    ult = _o(E).get('feras/ult') or {}; ef = []; M = {}; hoje = _dia(E); dono = quem[0] if quem else None
    comeu = _o(E).get('nucleos/comeu') or {}; pia = []
    def nasce(k, cat, humor, nome):
        esp = especie_de(k); r = dict(dono=dono) if dono else dict(onde=lid, solto=True)
        it = itens.item('nucleo', cat, f'núcleo {NC[esp]["nome"]}' if not _chefe(k) else f'núcleo {estado.de_nome(_chefe(k)["nome"])}', de=k, **r)
        if dono: it['abatido'] = dono
        it['humor'] = humor; it['veio'] = lid; it['historia'].append(f'Dia {hoje}: tirado {estado.de_nome(nome)} {estado.em(E, lid)}'); ef.append(['item', 'nasce', it])      # o registro (nucleo/IID) nasce na virada, com o id de verdade: outro módulo pode pôr itens no mesmo evento
    for c in corpos:
        u = ult.get(c.get('nome')) or {}; k = u.get('chefe') if _chefe(u.get('chefe')) or u.get('chefe') in ('bolor', 'fiandeira') else c.get('chefe') if _chefe(c.get('chefe')) or c.get('chefe') in ('bolor', 'fiandeira') else None
        e0 = c.get('especie'); esp = especie_de(k) or especie_de(e0) or especie_de(c.get('chefe')); cat = c.get('cat') or 0; h = u.get('humor') or 'desperto'
        x = comeu.get(lid)
        if x and x.get('esp') == e0: nasce(x['k'], x['cat'], h, c.get('nome') or e0); ef.append(['mundo', 'oculto', f'nucleos/comeu.{lid}', 'poe', None]); comeu = {}
        if cat < TN.CAT_MIN or not esp or e0 in TN.SO_CATEGORIA: continue
        ch = f'{lid}|{e0}'; n = M.get(ch, (_o(E).get('nucleos/mortos') or {}).get(ch, 0)); M[ch] = n + 1
        d = bool(c['dado']) if 'dado' in c else _dado_pelo_motor(e0 if e0 in (bichos._tc().ESPECIES or ()) else c.get('chefe') or e0, como, cat)      # quem fechou a luta diz o que o motor deu (caca, masmorra, rivais); se não disse, faz-se a conta
        if d:                                               # o motor já o dá, sem humor nem nome de chefe: ficam escritos aqui, um por corpo, e entram quando o núcleo se batiza (_batiza)
            pia.append(dict(esp=especie_de(e0) or esp, cat=cat, humor=h, dono=dono, **({'k': k} if k else {}))); continue
        P = estado.especie(e0) or {}; certo = bool(k or c.get('chefe') or P.get('chefe') or P.get('nucleo') or str(e0).startswith(('dragão-', 'verme-')))
        if certo or vem(E, lid, e0, n): nasce(k or e0, cat, h, c.get('nome') or e0)
    for ch, n in M.items(): ef.append(_poe('nucleos/mortos.' + ch, n))
    if pia: ef.append(_poe('nucleos/pia', list(_o(E).get('nucleos/pia') or []) + pia))
    if _o(E).get('nucleos/certo') == lid and f"{lid}|{(_seg('ENTRADA_NUC').get('certo') or {}).get(lid)}" in M: ef.append(_poe('nucleos/certo', None))
    return ef


def _batiza(E, ef):
    """o núcleo que o motor deu ainda sem registro: o humor da luta de onde veio e, se era de um chefe com nome, a chave dele"""
    hoje = _dia(E); pia = list(_o(E).get('nucleos/pia') or [])      # {esp, cat, humor, dono, k} de cada corpo de que o motor tirou núcleo desde a última virada, na ordem em que caíram
    for it in sorted(soltos(E), key=lambda x: x['id']):
        i = it['id']; r = _o(E).get('nucleo/' + i)
        if r is not None:
            if r.get('dono') != it.get('dono'): ef.append(_poe('nucleo/' + i, {**{k: v for k, v in r.items() if k not in ('noticia', 'tentou', 'ofertas', 'forno')}, 'dono': it.get('dono'), 'dia': hoje}))
            continue
        serve = [] if it.get('humor') else [x for x in pia if x['esp'] == especie_de(it.get('de'))]
        u = next((x for x in serve if x['cat'] == it['cat'] and x.get('dono') == it.get('dono')), None) or next((x for x in serve if x['cat'] == it['cat']), None) or (serve[0] if serve else {})
        if u: pia.remove(u)
        k = u.get('k')
        ef.append(_poe('nucleo/' + i, {**dict(humor=it.get('humor') or u.get('humor') or 'desperto', dia=hoje, dono=it.get('dono')), **({'k': k} if k else {}), **({'lid': it.get('veio') or it.get('onde')} if it.get('veio') or it.get('onde') else {})}))
    if _o(E).get('nucleos/pia'): ef.append(_poe('nucleos/pia', None))
    return ef


# ---------- a obra
@G.em('obra.recusa', 50)
def _obra_recusa(E, pid, o):
    if o.get('tipo') == 'conserto': return None
    nid = o.get('nucleo')
    if nid in _I(E):
        if o.get('rancor'): return 'duas fomes na mesma lâmina: com a Sede no aço, o núcleo a parte'
        if _reg(E, nid).get('cala') and not (o.get('id') and o.get('blocos')):      # calou na mochila: para obra vale uma categoria a menos (no ferro volta a servir)
            hoje = cat_de(E, nid); cat = o.get('cat', 0); elixir = o.get('tipo') == 'leva' and cat == 3 == _I(E)[nid]['cat']
            menor = hoje < cat and (o.get('tipo') == 'forjar' and not (o.get('peca') or {}).get('materia_de'))
            if not elixir and (hoje < max(CAT_OBRA, cat - 1) or menor): return f'{_I(E)[nid]["nome"]} calou na mochila e hoje vale uma categoria a menos: não basta para esta obra' + (' (ainda serve a estudo, à venda e ao elixir Épico)' if _I(E)[nid]['cat'] == 3 else ' (serve a uma obra um degrau abaixo' + (', por cima de matéria de nome' if o.get('tipo') == 'forjar' else '') + ', e a estudo)')
    for it in pecas_de(E, pid):
        e = especie_de(it['nucleo_de']); r = _peca(E, it['id'])
        if e == 'cavaleiro-da-cova' and grau(E, it['id']) in (2, 3) and not o.get('id') and not o.get('blocos') and _atrasada(E, pid): return f'{it["nome"]} não deixa abrir obra nova: há uma palavra sua atrasada'
        if r.get('presa') == _dia(E) and o.get('id'): return 'o fogo não pega: apagou sozinho esta noite, e não há de acender hoje'
    if any(_peca(E, it['id']).get('presa') == _dia(E) for it in _I(E).values() if it.get('nucleo_de') and especie_de(it['nucleo_de']) == 'dragão-das-grutas' and (E['gente'].get(it.get('dono')) or {}).get('lugar') == E['gente'][pid]['lugar']) and o.get('id'): return 'as forjas do lugar amanheceram apagadas: hoje nada anda na bancada'
    return None


@G.em('obra.mostra', 50)
def _obra_mostra(E, pid, o):
    """o prazo do núcleo que ainda não foi ao ferro: quantos dias faltam para ele calar, e que no ferro não calam mais"""
    nid = o.get('nucleo') or (o.get('peca') or {}).get('nucleo') if o.get('previa') or not o.get('blocos') else None
    if nid not in _I(E) or _I(E)[nid].get('cat', 0) < TN.CAT_MIN or _reg(E, nid).get('cala'): return []
    falta = faltam_cala(E, nid); import estado
    return [f"{_I(E)[nid]['nome']} cala na mochila daqui a {estado.tantos(falta, 'dia', 'dias')}. Do primeiro bloco em diante os dias dele param, até a obra fechar ou ser largada."]


def _atrasada(E, pid):
    """há encomenda ou missão deste nome que passou do prazo?"""
    d = _dia(E); L = ((E['gente'][pid].get('marca') or {}).get('encomendas') or {}).get('L') or []
    return any(x.get('fase') == 'sem' and x.get('falhou') and d - (x.get('depois') or 0) < 28 or x.get('fase') == 'aberta' and x.get('ate') and x['ate'] < d for x in L if isinstance(x, dict)) or any(m.get('quem') == pid and m.get('estado') == 'tomada' and m.get('prazo') and m['prazo'] < d for m in (E['mundo'].get('missoes') or {}).values())


@G.em('obra.nasce', 50)
def _obra_nasce(E, pid, o, it):
    nid = o.get('nucleo'); nu = _I(E).get(nid) if nid else None
    if nu and nu['cat'] >= TN.CAT_MIN:
        r = _reg(E, nid) or next((x[4] for x in _batiza(E, []) if x[2] == 'nucleo/' + nid), {}); k = r.get('k') or nu.get('de')
        if especie_de(k):
            it['nucleo_de'] = k; it['nucleo_cat'] = min(nu['cat'], it['cat']); it['nucleo_essencia'] = essencia_de(k)
            if (r.get('humor') or 'desperto') != 'desperto': it['nucleo_humor'] = r['humor']
            if o.get('assenta'): it.setdefault('assenta', o['assenta'])
    c = o.get('contra_nucleo')
    if c and not nu and it.get('cat', 0) >= TN.CAT_MIN and _cad().sabe(E['gente'][pid], TN.SABE.format(especie_de(c) or c)): it['contra_nucleo'] = especie_de(c) or c


@G.em('obra.fechou', 50)
def _obra_fechou(E, pid, iid, o):
    it = _I(E).get(iid) if iid else None; L = []
    if o.get('tipo') == 'forjar' and o.get('fim') in ('perdeu', 'abaixo'):      # a ferramenta de hidra: a obra perdida devolve a matéria toda; a que saiu abaixo (ou o reforço que não pegou), a metade
        import oficio
        usa = {x[0] for x in oficio.ferramentas(E, pid, o.get('oficio') or 'forja').values() if x}      # só a ferramenta do ofício da obra, e em uso nela
        f = next((x for x in pecas_de(E, pid) if x['id'] in usa and especie_de(x['nucleo_de']) == 'hidra' and grau(E, x['id']) < 2), None)
        mat = {b: int(n) for b, n in (o.get('materia') or {}).items() if int(n) > 0}; quer = mat if o['fim'] == 'perdeu' else oficio.recobro(mat); falta = {b: n - int((o.get('volta') or {}).get(b, 0)) for b, n in quer.items()}; falta = {b: n for b, n in falta.items() if n > 0}      # o que o recobro (ou a Têmpera Certa) já devolveu não volta outra vez
        if f and falta:
            _aplica(E, [['pessoa', pid, 'carga.' + b, 'soma', n] for b, n in falta.items()], f"a matéria da obra que falhou volta: {f['nome']}", quem=[pid]); o['volta'] = {b: (o.get('volta') or {}).get(b, 0) + falta.get(b, 0) for b in {**(o.get('volta') or {}), **falta}}; L.append(f"{f['nome']} não deixa perder: {'a matéria' if o['fim'] == 'perdeu' else 'metade da matéria'} da obra voltou" + (' (o núcleo, não)' if o.get('nucleo') else ''))
    if not it or not it.get('nucleo_de') or o.get('nucleo_segue') or not com_vontade(E, it): return L      # o reforço de peça que já tinha núcleo: a vontade é a de antes
    q = _vale('nasce').get(cat_de(E, iid), 0) + (1 if _chefe(it['nucleo_de']) else 0)
    v = vontade(E, iid); v.update(dono=it.get('dono') or pid, h=it.get('nucleo_humor') or 'desperto', dia=_dia(E)); ef = [_vef(iid, v)] + (desperta_ef(E, f'{_mundo_(E, pid)}nasce/{iid}', q) if not (it.get('mitica') or {}) else [])
    if (o.get('pediu') or {}).get('feito') if isinstance(o.get('pediu'), dict) else o.get('pediu'): v['primeiro'] = True
    _aplica(E, ef, '(segredo do Mestre) uma peça de núcleo nasce', quem=[pid]); k = it['nucleo_de']; p = E['gente'][pid]
    if p.get('jogador'): L.append(f"{it['nome']} tem uma vontade: {_ou(p, k, 'quer', quer_diz(k))}. O que ela faz: {_ou(p, k, 'ligado', NC[especie_de(k)]['ligado'])}. O golpe que é só dela: {_ou(p, k, 'ativo', NC[especie_de(k)]['ativo'])} (`nucleos.py ver {iid}`)")
    return L


# ---------- o caderno
def _cad(): import caderno; return caderno
def _pg(k, parte=None): e = especie_de(k) or k; return f'nuc/{e}' + (f'@{parte}' if parte else '')
def sabe(p, k, parte): return _cad().sabe(p, _pg(k)) and parte in ('ess', 'sinal', 'quer') or _cad().sabe(p, _pg(k, parte)) or _cad().sabe(p, _pg(k, 'saber'))
def _ou(p, k, parte, t): return t if sabe(p, k, parte) else '?'


def aprende_ef(E, pid, k, *partes, ja=()):
    """as páginas do núcleo: '' (a essência e o que quer), ligado, ativo, saber. O texto é o que o jogador lê"""
    e = especie_de(k); d = NC[e]; ef = []; tem = {x[2] for x in ja if len(x) == 5}
    for q in partes:
        t = {'': f"o núcleo {d['nome']}: essência de {d['ess']}; {d['sinal']}. Quer {d['quer']}", 'ligado': f"o núcleo {d['nome']} faz: {d['ligado']}", 'ativo': f"o núcleo {d['nome']}, chamado: {d['ativo']}. O que o desfaz: {d['resposta']}",
             'saber': f"o núcleo {d['nome']} por dentro, até o fim: quem o abriu pode pôr na peça sem núcleo a Resposta (`contra={e}`)"}[q]
        if f'marca.caderno.{_pg(k, q or None)}' not in tem: ef += _cad().aprende(E, pid, _pg(k, q or None), t)
    return ef


def paginas(E): return len(NC)


def registra(E):
    _cad().soma_total('nuc', paginas)


_cad().soma_total('nuc', paginas)


# ---------- a ficha e a luta
def acordados(E, pid):
    """os que valem, até dois: os de `marca.nucleos` que ele veste, e só eles (escolher um cala o outro); se não veste nenhum desses, os dois primeiros que veste. Dois da mesma espécie são um só, e o calado não ocupa vaga"""
    L = [it for it in pecas_de(E, pid) if it.get('uso') and grau(E, it['id']) < 4]; quer = [i for i in (E['gente'][pid].get('marca') or {}).get('nucleos') or []]; L = [it for it in L if it['id'] in quer] or L; L.sort(key=lambda it: (quer.index(it['id']) if it['id'] in quer else 9, it['id'])); out = []; ja = set()
    for it in L:
        e = especie_de(it['nucleo_de'])
        if e not in ja: ja.add(e); out.append(it)
    return out[:TN.ACORDADOS]


def _sala_funda(E, pid): import estado; return (E['lugares'].get(estado.fora(E, pid) or '') or {}).get('tipo') == 'sala'


@G.em('ficha.gente')
def _ficha(E, p, F):
    pid = F.get('id') or _pid(E, p)
    if pid not in E['gente']: return
    L = pecas_de(E, pid)
    if not L and not any(it.get('nucleo_de') for it in _I(E).values() if it.get('dono') == pid and it.get('uso')): return
    F['nuc'] = []
    for it in acordados(E, pid):
        v = vontade(E, it['id']); g = v.get('grau', 0)
        if g >= 4 or _peca(E, it['id']).get('longe', 0) > __import__('estado').agora(E) or g == 3 and especie_de(it['nucleo_de']) == 'grifo' and _sala_funda(E, pid): continue
        n = nucleos_luta.ficha(it['nucleo_de'], cat_de(E, it['id']), g, v.get('h') or 'desperto', it['id'], it.get('assenta') or 'no-fogo', [q for q in ('ligado', 'ativo') if sabe(p, it['nucleo_de'], q)])
        if n: F['nuc'].append(n)


@G.em('luta.cenario', 60)
def _cenario(E, S, C):
    """o bicho que comeu um núcleo largado no mato luta com ele"""
    hoje = _dia(E); od = {k for k, d in (_o(E).get('nucleos/odio') or {}).items() if (d or 0) > hoje}
    for it in (S.get('itens') or {}).values():              # a que a serpe do lodo comeu: por trinta dias, o encanto dela não está
        if it.get('encantos') and (_peca(E, it.get('id')).get('apagada') or 0) > hoje: it['encantos'] = []
    for f in S['L'] if od else ():                          # a espécie que viu o seu queimar não foge dele
        if nucleos_luta._especie(f) in od and any((E['gente'].get(o.get('id')) or {}).get('jogador') for o in S['L']): f['moral'] = 'firme'
    co = _o(E).get('nucleos/comeu')
    if not co: return
    lid = S.get('fera_ermo') or C.get('ermo') or next((E['gente'][f['id']].get('marca', {}).get('caca', {}).get('ermo') for f in S['L'] if f.get('id') in E['gente'] and isinstance((E['gente'][f['id']].get('marca') or {}).get('caca'), dict)), None); x = co.get(lid)
    if not x: return
    f = next((f for f in S['L'] if x['esp'] in ((f.get('bicho') or {}).get('especie') if isinstance(f.get('bicho'), dict) else f.get('bicho'), f.get('especie'), (f.get('fera') or {}).get('k'))), None)
    n = f and nucleos_luta.ficha(x['k'], x['cat'])
    if n: f['nuc'] = (f.get('nuc') or []) + [n]; S['nuc'] = True; S['nuc_ok'] = True


@G.em('luta.volta', 60)
def _volta(E, S, f, pid, ja):
    """o que a luta deixou: o que atendeu a vontade, o ativo usado com fome, o que se aprendeu, o salvamento do dia"""
    ef = []; p = E['gente'][pid]; mine = pecas_de(E, pid)
    if f.get('nuc_salvou'): import dons; ef += dons.gasta(E, pid, 'ferro_nao_matou', ja=ja)
    for n in f.get('nuc') or ():
        if n.get('iid') in _I(E): ef += aprende_ef(E, pid, n['k'], *(['ligado'] if n.get('lig') else []), *(['ativo'] if n.get('visto') else []))
    if not mine: return ef
    ini = [o for o in S['L'] if o['lado'] != f['lado']]; ganhou = f['estado'] in ('pe', 'rendido', 'caido', 'fugiu')
    fez = set()
    if any(o.get('bicho') and o['estado'] in ('morto', 'caido') for o in ini) and ganhou: fez.add('caça')
    if any(o['estado'] in ('fugiu', 'rendido') or o.get('acuado') for o in ini): fez.add('medo')
    if len(f['feridas']) > f['feridas_antes'] or any((S['itens'].get(k) or {}).get('id') in {i['id'] for i in mine} and S['itens'][k]['dur'][0] <= 0 for k in S['itens']): fez.add('corte')
    if any(not o.get('bicho') and (len(o['feridas']) > o['feridas_antes'] or o['estado'] == 'morto') for o in ini) and f['turnos_n']: fez.add('sangue')
    for it in mine:
        i = it['id']; q = quer_de(it['nucleo_de']); v = vontade(E, i); mexeu = False
        if i in (f.get('nuc_usou') or []) and v['grau'] == 2: v.update(grau=3, avisa=_dia(E)); mexeu = True; ef += _avisa(E, it)
        if q in fez and (q != 'caça' or any(o.get('bicho') and o['estado'] in ('morto', 'caido') and (o.get('cat_corpo') or 0) >= cat_de(E, i) - 2 for o in ini)): ef += atende_v(E, i, v); mexeu = True
        if mexeu: ef.append(_vef(i, v))
    return ef


# ---------- no corpo e na estrada
def _hab(E, pid):
    """o que é o lugar onde ele está: o habitat, o tipo, o molde da masmorra"""
    import estado
    l = E['lugares'].get(estado.onde(E, pid)) or {}; m = E['lugares'].get(l.get('masmorra')) or l
    s = {l.get('habitat'), l.get('tipo'), m.get('tipo'), m.get('molde')}
    if any((q.get('marca') or {}).get('u_doente') for q in E['gente'].values() if q.get('lugar') == E['gente'][pid]['lugar'] and q.get('estado') == 'vivo') and not estado.fora(E, pid): s.add('doente')
    return s - {None}


def bloco(E, pid, esforco, dorme):
    if not G.vale(E): return []
    ef = []; p = E['gente'][pid]; b = E['relogio']['bloco']; import estado
    L = pecas_de(E, pid)
    if dorme and any(especie_de(it['nucleo_de']) == 'harpia' and grau(E, it['id']) in (2, 3) for q in E['gente'] if q != pid and E['gente'][q].get('lugar') == p.get('lugar') and _vivo(E, q) and estado.fora(E, q) == estado.fora(E, pid) for it in (pecas_de(E, q) if E['gente'][q].get('jogador') or q in (p.get('lacos') or {}) else ())):
        ef.append(['pessoa', pid, 'cansaco', 'soma', 1])
    if not L: return ef
    H = None
    for it in L:
        i = it['id']; e = especie_de(it['nucleo_de']); q = quer_de(it['nucleo_de']); g = grau(E, i)
        if q in ('altura', 'espera', 'mato', 'fundo'):
            H = H if H is not None else _hab(E, pid)
            if q == 'altura' and 'serra' in H or q == 'espera' and esforco == 'nada' and not dorme and 1 <= b <= 4 and (H & {'brejo', 'rio', 'costa'} or E['lugares'].get(p['lugar'], {}).get('agua') and not estado.fora(E, pid)) \
               or q == 'mato' and b == 5 and not dorme and 'ermo' in H or q == 'fundo' and b == 5 and H & {'sala', 'masmorra', 'caverna'}:
                if vontade(E, i).get('dia') != _dia(E) or g: ef += atende_ef(E, i, ja=ef)
        if g in (2, 3):
            if e == 'verme-do-brejo' and not dorme and estado.viajante(E, pid): ef.append(['pessoa', pid, 'cansaco', 'soma', 1])
            if e == 'lobisomem' and dorme: ef.append(['pessoa', pid, 'sono', 'soma', 1])
            if e == 'múmia' and 'masmorra' in (H if H is not None else _hab(E, pid)): ef += _tributo(E, pid, i)
        if e == 'vampiro' and dorme and g < 2 and it.get('uso') and i in {x['id'] for x in acordados(E, pid)}:
            import tabelas_mundo as M; x = int(estado.pv_max(p) * M.CURA_BLOCO)
            if p['pv'] < estado.pv_max(p): ef.append(['pessoa', pid, 'pv', 'soma', x if b in (0, 5) else -min(x // 2, max(0, p['pv'] - 1))])
    return ef


def ferramenta_viva(E, pid, esp):
    """a ferramenta do ofício dele com o núcleo desta espécie, se ele responde (quieto ou inquieto); None sem ela"""
    return next((it for it in pecas_de(E, pid) if it['tipo'] == 'ferramenta' and especie_de(it['nucleo_de']) == esp and grau(E, it['id']) < 2), None)


def sem_sono(E, pid, dorme):
    """o vampiro na ferramenta: um bloco por noite na bancada não dá sono"""
    import tabelas_mundo as M
    if dorme or E['relogio']['bloco'] not in M.ESCUROS or not G.vale(E): return []
    it = ferramenta_viva(E, pid, 'vampiro'); noite = _dia(E) - (E['relogio']['bloco'] == 0)      # a madrugada ainda é da noite de ontem
    if not it or _peca(E, it['id']).get('noite') == noite: return []
    return [['pessoa', pid, 'sono', 'soma', -M.SONO_ACORDADO], _poe(f"peca/{it['id']}.noite", noite)]


def nao_cura(E, quem, paciente, como):
    """o porquê de o núcleo com fome não deixar que curem quem o leva, ou None: o necromante recusa a mão da fé e a do santuário; o bolor, o curandeiro (`como`: "fé" ou "ofício")"""
    if not G.vale(E) or quem == paciente: return None
    p, q = E['gente'][paciente], E['gente'][quem]
    for it in pecas_de(E, paciente):
        if grau(E, it['id']) not in (2, 3): continue
        e = especie_de(it['nucleo_de'])
        if e == 'necromante' and (como == 'fé' or q.get('papel') in ('sacerdote', 'benzedeira')): return f"{it['nome']} não deixa: a bênção escorre de {p['nome']} como água em pena, enquanto a peça tiver fome"
        if e == 'bolor' and como == 'ofício' and not q.get('jogador'): return f"{q['nome']} não recebe {p['nome']}: há mofo no pano e no hálito, e o curandeiro fecha a porta enquanto a peça tiver fome"
    return None


def _tributo(E, pid, i):
    """a múmia com fome: metade da prata achada na masmorra fica na sala"""
    import estado
    v = vontade(E, i); p = E['gente'][pid]; n = p['moedas']; a = v.get('moedas'); sid = estado.onde(E, pid)
    if a is None or n < a: v['moedas'] = n; return [_vef(i, v)]
    q = (n - a) // 2
    if q <= 0: return []
    v['moedas'] = n - q; return [['pessoa', pid, 'moedas', 'soma', -q], ['estoque', sid, 'prata', 'soma', q], _vef(i, v)]


@G.em('passiva')
def _passiva(E, p, gancho, ctx=None):
    """os ligados que somam numa conta do mundo: o faro, a brasa do acampamento, o que vê de cima"""
    if E is None or gancho not in ('rastro', 'escuro_estrada', 'surpresa'): return 0
    pid = _pid(E, p)
    if not pid: return 0
    tem = {especie_de(it['nucleo_de']): it for it in acordados(E, pid) if grau(E, it['id']) < 2}
    if gancho == 'rastro' and 'lobisomem' in tem: return 5
    if gancho == 'escuro_estrada' and 'elemental-do-fogo' in tem: return 1
    return 1 if gancho == 'surpresa' and 'grifo' in tem and not _sala_funda(E, pid) else 0


@G.em('viagem.recusa')
def _nao_anda(E, pid, estrada, destino):
    i = next((it for it in pecas_de(E, pid) if _peca(E, it['id']).get('parado') == _dia(E)), None)
    return f"{i['nome']} não deixa partir hoje: os pés pesam como na lama (amanhã, sim)" if i else None


@G.em('venda.recusa')
def _fechada(E, pid, iid, a_quem):
    if (oid := na_obra(E, iid)): return f'ele está na obra {oid} (`oficio.py larga {oid}` o solta)'
    i = next((it for it in pecas_de(E, pid) if (_peca(E, it['id']).get('fechada') or 0) > _dia(E)), None)
    return f"a mochila não abre: {i['nome']} a fechou até o Dia {_peca(E, i['id'])['fechada']}" if i else None


@G.em('viagem.encontro', 70)
def _paz(enc, E, pid, v):
    """a espécie a quem ele devolveu um núcleo não o ataca primeiro, por um ano; a que viu o seu queimar não perdoa"""
    pz = _o(E).get('nucleos/paz')
    if not pz or not isinstance(enc, dict) or not (E['gente'].get(pid) or {}).get('jogador'): return None
    e = especie_de(enc.get('especie') or enc.get('alvo')); return False if e and (pz.get(e) or 0) > _dia(E) else None


@G.em('viagem.chega')
def _ouve(E, pid):
    """a harpia: ao chegar, o que falam dele ali, e de um estranho; o grifo diz o que havia na estrada"""
    it = next((x for x in acordados(E, pid) if especie_de(x['nucleo_de']) == 'harpia' and grau(E, x['id']) < 2), None)
    if not it: return []
    lid = E['gente'][pid]['lugar']; M = [(abs(m['peso']), m['peso'], q['nome'], m['o_que']) for k, q in E['gente'].items() if q.get('lugar') == lid and q['estado'] == 'vivo' and k != pid for m in q.get('memoria') or [] if m.get('de') == pid]
    O = [(m['dia'], q['nome'], _nm(E, m['de']), m['o_que']) for k, q in E['gente'].items() if q.get('lugar') == lid and q['estado'] == 'vivo' and k != pid for m in q.get('memoria') or [] if m.get('de') not in (pid, None) and m.get('de') in E['gente']]
    L = [f"{it['nome']} repete, baixinho, o que se diz de você ali: {max(M)[2]}: \"{max(M)[3]}\""] if M else []
    return L + ([f"E de um estranho: {max(O)[1]} sobre {max(O)[2]}: \"{max(O)[3]}\""] if O else [])


@G.em('fala.conta')
def _fala(E, pid, ouvinte, degrau, jeito):
    out = []; q = E['gente'].get(ouvinte) or {}
    for it in pecas_de(E, pid):
        if grau(E, it['id']) not in (2, 3) and _peca(E, it['id']).get('muda') != _dia(E): continue
        e = especie_de(it['nucleo_de']); x = TN.FALA.get(e); v = vontade(E, it['id'])
        if e == 'fiandeira' and _peca(E, it['id']).get('muda') == _dia(E): out.append((-20, 'você está sem voz')); continue
        if not x or grau(E, it['id']) not in (2, 3): continue
        if e == 'dragão-da-serra' and (ouvinte is None or degrau == 'perdão') or e == 'necromante' and (q.get('papel') in ('sacerdote', 'benzedeira', 'curandeiro') or q.get('tradicao') == 'fé') or e in ('basilisco', 'bolor') and jeito == 'manso' \
           or e == 'fiandeira' and v.get('falou') != _dia(E): out.append((x, f"{it['nome']} {dict([('dragão-da-serra', 'não solta a prata'), ('necromante', 'cheira a cova'), ('basilisco', 'faz desviar o olho'), ('bolor', 'cheira a mofo'), ('fiandeira', 'engoliu o primeiro pedido')])[e]}"))
    return out


@G.em('fala.depois')
def _falou(E, pid, ouvinte, ok, jeito):
    for i in _que_quer(E, pid, 'boca fechada') + [it['id'] for it in pecas_de(E, pid) if especie_de(it['nucleo_de']) == 'fiandeira']:
        v = vontade(E, i)
        if v.get('falou') != _dia(E): v['falou'] = _dia(E); _aplica(E, [_vef(i, v)], '(segredo do Mestre) ele falou hoje', quem=[pid])
    return []


@G.em('coleta.rendeu')
def _pedra(E, p, lid, bem, n, para):
    pid = _pid(E, p); return serve_ef(E, pid, 'pedra') if pid and str(bem).startswith('metal') else []


@G.em('missao.fim')
def _palavra(E, mid, pid, ja): return serve_ef(E, pid, 'palavra', ja=ja)


@G.em('heranca')
def _heranca(E, morto, herdeiro):
    """na mão do herdeiro a peça segue no acordo que tinha"""
    ef = []
    for it in _I(E).values():
        if it.get('nucleo_de') and it.get('dono') in (morto, None, herdeiro) and _peca(E, it['id']).get('vontade', {}).get('dono') == morto: ef.append(_vef(it['id'], dict(vontade(E, it['id']), dono=herdeiro, dia=_dia(E))))
    return ef


@G.em('peca.mostra')
def _mostra(E, it, pid):
    k = it.get('nucleo_de'); p = E['gente'].get(pid) or {}; e = especie_de(k); ap = [f"o encanto dela está apagado até o Dia {_peca(E, it['id'])['apagada']}"] if it.get('id') and (_peca(E, it['id']).get('apagada') or 0) > _dia(E) else []
    if not e or it.get('tipo') not in AVULSOS: return ap + [f"traz a Resposta ao núcleo {NC[it['contra_nucleo']]['nome']}: uma vez por luta, o que ele chama não acontece"] if it.get('contra_nucleo') in NC else ap
    if not com_vontade(E, it): return ap + ['o núcleo dela foi arrancado: ficou a voz da essência, e mais nada'] if _peca(E, it['id']).get('mudo') else ap
    g = grau(E, it['id']); return ap + [f"tem um núcleo {NC[e]['nome']}: {NC[e]['sinal']}. Está {TN.GRAUS[g]}" + (f'. Quer {_ou(p, k, "quer", quer_diz(k))}' if g else '') + (' (é um dos dois que acordam em você)' if it.get('dono') == pid and it['id'] in [x['id'] for x in acordados(E, pid)] else '')]


@G.em('gente.ver')
def _gente_ver(E, pid): return [f"{it['nome']} [{it['id']}]: núcleo {NC[especie_de(it['nucleo_de'])]['nome']}, {TN.GRAUS[grau(E, it['id'])]}" for it in pecas_de(E, pid)]


def _aplica(E, ef, texto, onde=None, quem=(), tipo='variedade'): import estado, feras; return estado.aplica(E, feras.tipo_do_ato(E, tipo, quem, texto), ef, onde=onde, quem=list(quem), texto=texto) if ef else None


def _cat_serve(E, it, x): return x.get('cat', 0) >= cat_de(E, it['id']) - 1
def _avisa(E, it): return nucleos_mundo._avisa_ef(E, it, dict(vontade(E, it['id']), grau=3))


import nucleos_luta      # a parte da luta: pendura-se no quadro sozinha
import nucleos_mundo      # a virada, o que ela toma, a venda, os destinos e os comandos
from nucleos_mundo import virada, mesa, so_mestre, retomar, efeitos_entrada, no_lugar      # noqa: E402  o motor os chama por este módulo


def main(a=None): return nucleos_mundo.main(a)


if __name__ == '__main__': __import__('nucleos').main()
