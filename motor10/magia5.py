#!/usr/bin/env python3
"""magia5.py — MOTOR 10, A PARTE 2, FASE 5b: A MAGIA DE GRAU 5 ENTRA NO MUNDO (o desenho: projeto/etapa_magia5/DESENHO.md, 8; os números: tabelas_magia_mundo.GRAU5,
ESCRITOS5 e MARCO5; a regra: o capítulo 36, rascunho em projeto/etapa_magia5/regras_magia5.md; o banco: provas_magia5.py).

OS CINCO ESCRITOS DE GRAU 5 vão aos tesouros que o mundo já tem, PELA SEMENTE, em oculto (onde está cada um, só o SÓ O MESTRE vê): o covil da calamidade (o dragão que não é
jovem), o fundo da masmorra mais funda, o tesouro do dragão jovem, os túmulos da crônica (as criptas) e, se faltar lugar, os outros fundos (a masmorra mais funda primeiro).
Cada lugar recebe um escrito; a semente escolhe qual escrito vai a qual lugar. NINGUÉM VIVO GANHA UM GRAU 5.
No mundo de verdade, SÓ PELA ENTRADA (uma vez por save; a segunda recusa): o marco no mundo.oculto e os escritos, num evento só ("entrada").
A saída inteira vai a saidas/entrada_magia5.txt (SÓ O MESTRE). O jogador sabe que a magia de grau 5 existe e que ninguém vivo a ensina; onde estão os escritos, ele descobre
por boato, pelo `ler` ou achando.

  python3 magia5.py entrada           (o Mestre, uma vez) a entrada da magia de grau 5 neste save
  python3 magia5.py ver               SÓ O MESTRE: os escritos de grau 5 e onde estão (ou onde a semente os poria, antes da entrada)
"""
import os, sys
import tabelas as T
import tabelas_magia_mundo as W
import estado


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(W.MARCO5) is not None


# ---------- os lugares (LEITURA do 8: "os tesouros que o mundo já tem") ----------
def _salas(E):
    """{masmorra: [salas]} do mundo"""
    S = {}
    for k, l in sorted(E['lugares'].items()):
        if isinstance(l, dict) and l.get('tipo') == 'sala' and l.get('masmorra') in E['lugares']: S.setdefault(l['masmorra'], []).append(k)
    return S


def _fundo(E, ss):
    """a sala do fundo de uma masmorra: a do dragão; senão a do chefe mais fundo (o nível, a categoria); senão a mais funda e mais forte"""
    L = E['lugares']; chave = lambda s: (L[s].get('nivel') or 1, L[s].get('cat') or 0, s)
    d = [s for s in ss if isinstance(L[s].get('dragao'), dict)]
    if d: return max(d, key=chave)
    c = [s for s in ss if L[s].get('chefe')]
    return max(c or ss, key=chave)


def lugares5(E):
    """as salas onde os escritos vão, na ordem do desenho (8): o covil da calamidade, o fundo da masmorra mais funda, o dragão jovem, as criptas, os outros fundos.
    Devolve [(sala, porquê)], até os cinco escritos (menos, se o mundo tem menos masmorras)"""
    L = E['lugares']; S = _salas(E); fundo = {m: _fundo(E, ss) for m, ss in S.items()}
    funda = lambda m: (max(L[s].get('nivel') or 1 for s in S[m]), max(L[s].get('cat') or 0 for s in S[m]), m)
    dr = lambda m: L[fundo[m]].get('dragao') if isinstance(L[fundo[m]].get('dragao'), dict) else None
    velhos = sorted([m for m in S if dr(m) and dr(m).get('idade') != 'jovem' and dr(m).get('idade') != 'filhote'], key=lambda m: (-(L[fundo[m]].get('cat') or 0), m))
    jovens = sorted([m for m in S if dr(m) and m not in velhos], key=lambda m: (-(L[fundo[m]].get('cat') or 0), m))
    outras = sorted([m for m in S if not dr(m)], key=funda, reverse=True)
    criptas = [m for m in outras if L[m].get('molde') == 'cripta']
    ordem = [(m, 'o covil da calamidade') for m in velhos] + [(m, 'o fundo da masmorra mais funda') for m in outras[:1]] + [(m, 'o tesouro do dragão jovem') for m in jovens] \
        + [(m, 'o túmulo da crônica') for m in criptas] + [(m, 'o fundo de outra masmorra') for m in outras]
    vistos = set(); out = []
    for m, pq in ordem:
        if m in vistos: continue
        vistos.add(m); out.append((fundo[m], pq))
    return out[:len(W.ESCRITOS5)]


def plano(E):
    """[(feitiço, sala, porquê)]: a semente embaralha os escritos sobre os lugares (função pura da semente: o mesmo save, o mesmo plano)"""
    ls = lugares5(E); fs = sorted(W.ESCRITOS5); r = estado.sorte_fixa(E, W.MARCO5); r.shuffle(fs)
    return [(f, ls[i % len(ls)][0], ls[i % len(ls)][1]) for i, f in enumerate(fs)] if ls else []


# ---------- A ENTRADA ----------
def entrada(E):
    """o evento de entrada da magia de grau 5: o marco e os cinco escritos nas salas, pela semente. Devolve (evento, linhas da saída inteira)"""
    from itens import item, cat_escrito
    O_ = (E.get('mundo') or {}).get('oculto') or {}
    if not (E.get('mundo') or {}).get('meta'): sys.exit('este mundo não tem região: a fase 5b é do mundo novo')
    if O_.get(W.MARCO5) is not None: sys.exit(f"a entrada da magia de grau 5 já rodou neste save (Dia {O_[W.MARCO5]}): não roda duas vezes")
    pl = plano(E)
    if not pl: sys.exit('este mundo não tem masmorra nem covil: não há onde pôr os escritos')
    dia = E['relogio']['dia']; ef = [['mundo', 'oculto', W.MARCO5, 'poe', dia]]
    for f, sala, _ in pl:
        ef.append(['item', 'nasce', item('escrito', cat_escrito([f]), W.ESCRITOS5[f], feiticos=[f], onde=sala)])
    ev = estado.aplica(E, 'entrada', ef, texto='a entrada da magia de grau 5: os cinco escritos vão aos tesouros que o mundo já tem (segredo do Mestre); ninguém vivo sabe um grau 5')
    I = E['itens']['itens']; L = E['lugares']
    O = ['A ENTRADA DA MAGIA DE GRAU 5 (SÓ O MESTRE: o jogador sabe que a magia de grau 5 existe e que ninguém vivo a ensina; onde estão os escritos, ele descobre por boato, '
         'pelo `ler` ou achando)', f"Dia {dia}, evento {ev['id'] if ev else '?'}. O marco: mundo.oculto['{W.MARCO5}'].", '', 'OS CINCO ESCRITOS (Únicos, um feitiço cada; a semente escolheu qual vai a qual lugar):']
    for f, sala, pq in pl:
        iid = next((i for i in sorted(I) if I[i].get('tipo') == 'escrito' and I[i].get('feiticos') == [f] and I[i].get('onde') == sala), '?')
        m = L[sala].get('masmorra')
        O.append(f"  {iid} {W.ESCRITOS5[f]} ({T.CATS[cat_escrito([f])]}; ensina {W.NOMES5[f]}, {T.FEITICOS[f]['de']}): {L[sala]['nome']}, {estado.em(E, m) if m in L else ''} ({sala}; {pq})")
    sabem = [p['nome'] for p in E['gente'].values() if isinstance(p, dict) and any(T.FEITICOS.get(k, {}).get('grau', 0) >= W.GRAU5_GRAU for k in p.get('feiticos') or [])]
    O += ['', f"QUEM SABE UM GRAU 5: {', '.join(sabem) if sabem else 'ninguém (como o desenho manda)'}.",
          'A PORTA (quem acha um escrito): a mão Lendária na tradição e o feito de tradição (o Mestre põe marca.feito5_TRADICAO); 486 blocos de estudo, vezes o talento.']
    return ev, O


def ver(E):
    """os escritos de grau 5 e onde estão (SÓ O MESTRE)"""
    I = E['itens']['itens']; L = E['lugares']
    if not vale(E):
        return 'A MAGIA DE GRAU 5 (SÓ O MESTRE): a entrada ainda não rodou. A semente poria:\n' + '\n'.join(f"  {W.ESCRITOS5[f]}: {L[s]['nome']} ({s}; {pq})" for f, s, pq in plano(E))
    out = [f"A MAGIA DE GRAU 5 (SÓ O MESTRE; a entrada rodou no Dia {E['mundo']['oculto'][W.MARCO5]}):"]
    for i in sorted(I):
        it = I[i]
        if it.get('tipo') == 'escrito' and any(T.FEITICOS.get(k, {}).get('grau', 0) >= W.GRAU5_GRAU for k in it.get('feiticos') or []):
            onde = E['gente'][it['dono']]['nome'] if it.get('dono') in E['gente'] else f"{L[it['onde']]['nome']} ({it['onde']})" if it.get('onde') in L else '?'
            out.append(f"  {i} {it['nome']}: {onde}")
    sabem = [f"{p['nome']} ({', '.join(T.nome_feitico(k) for k in p['feiticos'] if T.FEITICOS.get(k, {}).get('grau', 0) >= W.GRAU5_GRAU)})" for p in E['gente'].values()
             if isinstance(p, dict) and any(T.FEITICOS.get(k, {}).get('grau', 0) >= W.GRAU5_GRAU for k in p.get('feiticos') or [])]
    out.append(f"  quem sabe um grau 5: {', '.join(sabem) if sabem else 'ninguém'}")
    return '\n'.join(out)


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if not a or a[0] not in ('entrada', 'ver'): print(__doc__); return
    E = estado.carrega()
    if a[0] == 'entrada':
        ev, O = entrada(E); estado.grava(E)
        os.makedirs(os.path.join(estado.pasta(), 'saidas'), exist_ok=True)
        arq = os.path.join(estado.pasta(), 'saidas', 'entrada_magia5.txt'); open(arq, 'w', encoding='utf-8').write('\n'.join(O) + '\n')
        print(f"a entrada da magia de grau 5: feita (evento {ev['id'] if ev else '?'}). A saída inteira (SÓ O MESTRE): {arq}")
    else: print(ver(E))


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
