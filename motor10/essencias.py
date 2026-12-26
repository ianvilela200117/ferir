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
    try: import nucleos
    except ModuleNotFoundError as e:
        if e.name != 'nucleos': raise
        return None
    f = getattr(nucleos, 'essencia_de', None); return f(it.get('nucleo_de')) if f and it.get('nucleo_de') else None


def da_peca(it):
    """as essências de uma peça, LIDAS dos campos dela (materia_de, liga_de, segunda, nucleo_de), nunca gravadas: [(essência, nível, de onde)]. O nível é o da peça, sem passar
    do do material. De mais de uma origem com a mesma essência fica a maior."""
    if not isinstance(it, dict): return []
    out = {}
    def poe(e, n, de):
        if e in T.E and n > 0 and n > out.get(e, (0, ''))[0]: out[e] = (n, de)
    n = nivel(it.get('cat'))
    m = _material(it.get('materia_de'))
    if m: poe(m['essencia'], min(n, nivel(m['cat'])), 'matéria')
    for e in it.get('liga_de') or []: poe(e, n, 'liga')          # a liga grava as essências que nasceram dela (forja_alta)
    if it.get('segunda'): poe(it['segunda'], min(n, 2), 'segundo poder')      # o segundo poder revelado: nunca passa da voz
    x = _nucleo(it)
    if x: poe(x, nivel(it.get('nucleo_cat') or it.get('cat')), 'núcleo')
    return [(e, *v) for e, v in out.items()]


def no_corpo(pecas):
    """o que as essências de várias peças vestidas dão juntas: {uso: {essência: nível}}, com as duas leis do corpo.
      A LEI DAS VOZES: três essências acordadas; a quarta dorme (ficam as de maior nível; no empate, a peça que veio antes).
      A LEI DA BRIGA: opostas no mesmo corpo descem um nível cada uma (a de nível 1 cala).
    A mesma essência em várias peças não soma: vale a maior de cada uso, e conta uma voz só. Três peças ou mais com ela fazem CORO (devolvido em 'coro')."""
    todas = {}; conta = {}; ordem = []
    for it in pecas:
        u = uso_da_peca(it)
        if not u: continue
        for e, n, _ in da_peca(it):
            conta[e] = conta.get(e, 0) + 1
            if e not in ordem: ordem.append(e)
            d = todas.setdefault(u, {}); d[e] = max(d.get(e, 0), n)
    maior = {e: max(d.get(e, 0) for d in todas.values()) for e in ordem}
    vivas = sorted(ordem, key=lambda e: (-maior[e], ordem.index(e)))[:VOZES]
    out = {}
    for u, d in todas.items():
        for e, n in d.items():
            if e not in vivas: continue
            if T.OPOSTA[e] in vivas: n -= 1
            if n > 0: out.setdefault(u, {})[e] = n
    return dict(usos=out, coro=[e for e in vivas if conta[e] >= 3], dormem=[e for e in ordem if e not in vivas], brigam=[(e, T.OPOSTA[e]) for e in vivas if T.OPOSTA[e] in vivas and e < T.OPOSTA[e]])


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
