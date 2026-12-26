#!/usr/bin/env python3
"""essencias.py — MOTOR 10, A ETAPA DA VARIEDADE: a conta das essências (a tabela: tabelas_essencias.py; o contrato: projeto/etapa_variedade/CONTRATO.md, seção 1).

  python3 essencias.py            a lista, com a oposta e a família
  python3 essencias.py fogo       o que a essência faz em cada uso (SÓ O MESTRE: o jogador vê pelo caderno)
"""
import sys
import tabelas_essencias as T

VOZES = 3          # o corpo aguenta três essências acordadas; a quarta dorme


def nivel(cat):
    """o nível da essência numa coisa desta categoria: 0 nenhum, 1 sussurro, 2 voz, 3 lei"""
    c = int(cat or 0); return 0 if c <= 0 else 1 if c <= 2 else 2 if c <= 4 else 3


def oposta(e): return T.OPOSTA[e]
def familia(e): return T.DA_FAMILIA[e]
def vizinhas(e): return tuple(x for x in T.FAMILIAS[T.DA_FAMILIA[e]] if x != e)
def nome(e): return T.E[e]['nome']


def uso_da_peca(it):
    """arma, veste (armadura, escudo, amuleto), ferramenta, foco; None no que não tem"""
    return {'arma': 'arma', 'armadura': 'veste', 'escudo': 'veste', 'amuleto': 'veste', 'ferramenta': 'ferramenta', 'foco': 'foco'}.get((it or {}).get('tipo'))


def _material(n):
    try: import tabelas_materiais as TM
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return None
    return TM.MATERIAL.get(n)


def _nucleo(it):
    if it.get('nucleo_essencia') in T.E: return it['nucleo_essencia']      # o que a peça gravou ao nascer vale antes da espécie
    try: import nucleos
    except ModuleNotFoundError as e:
        if e.name != 'nucleos': raise
        return None
    f = getattr(nucleos, 'essencia_de', None); return f(it.get('nucleo_de')) if f and it.get('nucleo_de') else None


def _vozes(it):
    """as essências de um casamento de matérias (liga que começa por `casa-`): quem sabe a conta é a área dos materiais"""
    try: import materiais
    except ModuleNotFoundError as e:
        if e.name != 'materiais': raise
        return None
    f = getattr(materiais, 'vozes', None); return f(it) if f else None


def da_peca(it):
    """as essências de uma peça, LIDAS dos campos dela (materia_de, liga, liga_de, segunda, nucleo_de), nunca gravadas: [(essência, nível, de onde)]. O nível é o da peça, sem passar
    do do material. De mais de uma origem com a mesma essência fica a maior. A peça gasta (`gasto`, posto por quem a lê do mundo) é só metal.
    A peça sem cuidado (`sem_cuidado`, posto na cópia por materiais.vista quando oficina_viva.sem_cuidado(E, iid) diz) desce um nível em cada essência dela.
    O que muda depois de nascida (segundo poder, têmpera) chega por `materiais.vista(E, it)`, que devolve uma CÓPIA da peça já com esses campos."""
    if not isinstance(it, dict) or it.get('gasto'): return []
    out = {}
    def poe(e, n, de):
        if e in T.E and n > 0 and n > out.get(e, (0, ''))[0]: out[e] = (n, de)
    n = nivel(it.get('cat')) - (1 if it.get('sem_cuidado') else 0)
    v = _vozes(it) if str(it.get('liga') or '').startswith('casa-') else None
    if v is not None:
        for e, q in v: poe(e, min(n, q), 'liga')
    else:
        m = _material(it.get('materia_de'))
        if m: poe(m['essencia'], min(n, nivel(m['cat'])), 'matéria')
        for e in it.get('liga_de') or []: poe(e, n, 'liga')          # a liga grava as essências que nasceram dela (forja_alta)
    if it.get('segunda'): poe(it['segunda'], min(n, it.get('segunda_n', 2)), 'segundo poder')      # o segundo poder revelado: nunca passa da voz
    x = _nucleo(it)
    if x: poe(x, nivel(it.get('nucleo_cat') or it.get('cat')) - (1 if it.get('sem_cuidado') else 0), 'núcleo')
    return [(e, *v) for e, v in out.items()]


def no_corpo(pecas, corpo=None, cara=0):
    """o que as essências de tudo o que se usa dão juntas, com as duas leis do corpo.
      A LEI DAS VOZES: três essências acordadas; a quarta dorme (ficam as de maior nível; no empate, a peça que veio antes).
      A LEI DA BRIGA: opostas no mesmo corpo descem um nível cada uma (a de nível 1 cala).
    A mesma essência em várias peças não soma: vale a maior de cada uso, e conta uma voz só. Três peças ou mais com ela fazem CORO, no nível da terceira maior.
    pecas: [item] ou [(chave, item)] (a chave volta em 'de': quem gasta ou quebra é a peça que falou). A ferramenta fica fora: ela só fala na bancada.
    cara: de uma liga de opostas (`casa-oposta`) fala uma por vez: 0 o corpo, 1 a alma (rodada ímpar e par; dia e noite). As duas caras da mesma peça não brigam entre si.
    corpo: dict(voz=(essência, nível), gole=[(essência, nível)]). O GOLE é uma peça a mais no uso `veste`: ocupa voz. A VOZ DO CORPO (passiva) conta no coro e na briga, fora das três, e
    sozinha não dá efeito nenhum.
    → dict(usos={uso: {essência: nível}}, coro=[essência], coro_n={essência: nível}, dormem, brigam, de={(uso, essência): [chave, a de maior nível primeiro]})"""
    corpo = corpo or {}; todas = {}; conta = {}; ordem = []; de = {}
    def soma(k, u, e, n, vale=1):
        conta.setdefault(e, []).extend([n] * vale)
        if e not in ordem: ordem.append(e)
        d = todas.setdefault(u, {}); d[e] = max(d.get(e, 0), n); de.setdefault((u, e), []).append((n, k))
    for i, x in enumerate(pecas):
        k, it = x if isinstance(x, tuple) else (i, x)
        u = uso_da_peca(it)
        if not u or u == 'ferramenta': continue
        L = da_peca(it)
        if it.get('liga') == 'casa-oposta' and len(L) > 1: L = [x for x in L if x[0] != T.OPOSTA[L[cara][0]]]
        for e, n, _ in L: soma(k, u, e, n, 2 if it.get('liga') == 'casa-igual' else 1)
    for e, n in corpo.get('gole') or (): soma('gole', 'veste', e, n)
    maior = {e: max(d.get(e, 0) for d in todas.values()) for e in ordem}
    vivas = sorted(ordem, key=lambda e: (-maior[e], ordem.index(e)))[:VOZES]
    voz = corpo.get('voz') or (None, 0)
    if voz[0]: conta.setdefault(voz[0], []).append(voz[1])
    briga = lambda e: T.OPOSTA[e] in vivas or T.OPOSTA[e] == voz[0]
    out = {}
    for u, d in todas.items():
        for e, n in d.items():
            if e in vivas and n - briga(e) > 0: out.setdefault(u, {})[e] = n - briga(e)
    coro = {e: sorted(conta[e], reverse=True)[2] - briga(e) for e in vivas if len(conta[e]) >= 3}
    coro = {e: n for e, n in coro.items() if n > 0}
    return dict(usos=out, coro=[e for e in vivas if e in coro], coro_n=coro, dormem=[e for e in ordem if e not in vivas],
                brigam=[(e, T.OPOSTA[e]) for e in vivas if briga(e) and (e < T.OPOSTA[e] or T.OPOSTA[e] not in vivas)],
                de={ue: [k for _, k in sorted(L, key=lambda x: -x[0])] for ue, L in de.items() if ue[1] in vivas})


def poe_na_ficha(f, pecas, armas=(), corpo=None, cara=0):
    """a conta do corpo escrita na ficha de luta `f` (o ÚNICO lugar que a escreve; as armas e as vestes leem). pecas: [(chave, item)]; armas: [(chave, w)], os dicts de luta das armas dessas peças.
    f['ess'] = dict(arma=[(e, n)], veste=…, foco=…, coro=[(e, n)], dormem=[e], de={'uso/essência': [chaves]}); em cada arma, w['ess'] (tudo o que TOCA: reage e quebra) e
    w['ess_fala'] (a que fala: a maior das vozes acordadas, sem contar a que veio do núcleo; ou None)."""
    c = no_corpo(pecas, corpo, cara); it_de = dict(pecas)
    f['ess'] = {u: sorted(((e, n) for e, n in c['usos'].get(u, {}).items()), key=lambda x: -x[1]) for u in ('arma', 'veste', 'foco')}
    f['ess'].update(coro=[(e, c['coro_n'][e]) for e in c['coro']], dormem=c['dormem'], de={f'{u}/{e}': L for (u, e), L in c['de'].items()})
    vivas = c['usos'].get('arma', {})
    for k, w in armas:
        L = [(e, min(n, vivas[e]), d) for e, n, d in da_peca(it_de.get(k)) if e in vivas]
        w['ess'] = [(e, n) for e, n, _ in L]
        fala = sorted(((e, n) for e, n, d in L if d != 'núcleo'), key=lambda x: -x[1]); w['ess_fala'] = fala[0] if fala else None
    return f['ess']


def puxa(e, chaves_da):
    """o peso que uma essência dá a uma lista de efeitos no sorteio: a dela ×3, a vizinha ×1,5, a oposta ×0,3. chaves_da: {efeito: essência ou None}"""
    return {k: 3.0 if x == e else 0.3 if x and T.OPOSTA[e] == x else 1.5 if x in vizinhas(e) else 1.0 for k, x in chaves_da.items()}


def confere():
    """a lista fechada está certa? [erros]"""
    L = []
    if len(T.E) != 24: L.append(f'são 24 essências (há {len(T.E)})')
    for a, b in T.PARES:
        if a not in T.E or b not in T.E: L.append(f'par com essência que não existe: {a}, {b}')
    for e, r in T.E.items():
        if T.OPOSTA.get(T.OPOSTA.get(e)) != e: L.append(f'{e}: a oposta não volta')
        if e not in T.DA_FAMILIA: L.append(f'{e}: sem família')
        elif T.OPOSTA[e] in T.FAMILIAS[T.DA_FAMILIA[e]]: L.append(f'{e}: a oposta é da mesma família')
        for u in T.USOS + ('coleta',):
            if len(r[u]) != 3 or not all(r[u]): L.append(f'{e}: o uso {u} pede três níveis')
        for c in ('nome', 'verbo', 'sinal', 'defeito', 'trato', 'magia'):
            if not r[c]: L.append(f'{e}: falta {c}')
    t = [x for r in T.E.values() for u in T.USOS + ('coleta',) for x in r[u]]
    L += [f'duas casas iguais: "{x}"' for x in sorted({x for x in t if t.count(x) > 1})]
    return L


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        for e, r in T.E.items(): print(f"{e} · {r['verbo']} · contra {T.OPOSTA[e]} · {T.DA_FAMILIA[e]}")
    elif a[0] in T.E:
        r = T.E[a[0]]; print(f"{r['nome']}: {r['verbo']}. Sinal: {r['sinal']}. Defeito: {r['defeito']}. Trato: {r['trato']}. Na magia: {r['magia']}.")
        for u in T.USOS + ('coleta',): print(f"  {u}: " + ' | '.join(r[u]))
    else: sys.exit(f'essência desconhecida: "{a[0]}" (as que existem: {", ".join(T.E)})')
