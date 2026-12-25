#!/usr/bin/env python3
"""provas_coleta_fx.py — as provas dos EFEITOS DA FERRAMENTA DE COLETA (o jogador, Dia 417; REGRAS 38.10). Rodam na memória, numa cópia do mundo: nada se grava.
  python3 provas_coleta_fx.py [N]      N saídas por medida (150, se não disser)"""
import collections, copy, sys
import estado, caca, coleta_fx as X, contrato, itens, oficio, tabelas_oficio as O, tabelas_caca as K
from provas_coletor import cena, vira

ERMO = 'grutas_do_vento'
estado.grava = lambda *a, **k: None


def recusa(f):
    try: f()
    except SystemExit as e: return str(e)
    return None


def com(E0, fx, cat=6, bem='metal:2', cheio=None):
    """o personagem em Castro Branco, com a mão, sem bichos no ermo, com a picareta destes efeitos"""
    E, eu, k = cena(E0); p = E['gente'][eu]; p['maestria']['coleta'] = 4; p['corpo'].update(fome=0, sono=0, cansaco=0); p['feridas'] = []; E['relogio']['bloco'] = 1
    l = E['lugares'][ERMO]; l['bichos'] = {}
    for b in l['coleta_teto']: l['coleta'][b] = l['coleta_teto'][b]
    if cheio is not None: l['coleta'][bem] = cheio
    if fx is not None: estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('ferramenta', cat, forma='picareta', dono=eu), efeitos=[{'chave': f} for f in fx])]], texto='a picareta')
    return E, eu, k


def sai(E, eu, bem='metal:2', n=4):
    d0 = len(E['turno']['dados']); a = copy.deepcopy(E['gente'][eu]); c0 = dict(E['lugares'][ERMO]['coleta']); R = caca.coletar(E, eu, bem, ERMO, n); p = E['gente'][eu]
    dif = lambda x, y: {b: x.get(b, 0) - y.get(b, 0) for b in set(x) | set(y) if x.get(b, 0) != y.get(b, 0)}
    return dict(texto=R['texto'], dados=[r for r in E['turno']['dados'][d0:] if r['o_que'].startswith('tirar')], carga=dif(p['carga'], a.get('carga', {})), ermo=dif(c0, E['lugares'][ERMO]['coleta']),
                treino=p['treino'].get('coleta', 0) - a['treino'].get('coleta', 0), marca=p['marca'].get('coleta_fx'), p=p)


def main(n=150):
    E0 = estado.carrega(); ok = []
    def prova(nome, vale, diz=''): ok.append(bool(vale)); print(('SIM ' if vale else 'NÃO ') + nome + (f': {diz}' if diz else ''), flush=True)
    # o sorteio
    portas = [sum(1 for k in O.COLETA_EFEITOS if O.cabe_efeito(k, c, 'foice')) for c in range(7)]; prova('dois efeitos novos por categoria, da Comum à Mítica', portas == [2, 4, 6, 8, 10, 12, 14], str(portas))
    prova('a de forja não muda (os doze de sempre)', [sum(1 for k in O.FERRAMENTA_EFEITOS if O.cabe_efeito(k, c, 'martelo')) for c in range(6)] == [6, 8, 8, 10, 10, 12])
    E, eu, k = com(E0, None); sairam = collections.Counter(); mal = 0; m = 900
    for i in range(m):
        c = i % 6; it = dict(itens.item('ferramenta', c, forma=('picareta', 'serrote', 'foice')[i % 3], dono=eu), efeitos_livres=O.efeitos_max(c), teto_efeitos=O.efeitos_max(c)); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='a peça')
        iid = f"i{E['itens']['seq']:04d}" if 'seq' in E['itens'] else max(E['itens']['itens']); oficio.sorteia(E, iid, eu); fs = [e['chave'] for e in E['itens']['itens'][iid]['efeitos']]
        ap = sum(O.apelao_de_regra(f) for f in fs); mal += len(fs) != min(O.efeitos_max(c), portas[c]) or any(not O.cabe_efeito(f, c, it['forma']) for f in fs) or ap > 1; sairam.update((c, f) for f in fs); E['itens']['itens'].pop(iid)
    prova('o sorteio só dá efeito de coleta, dentro da categoria, sem repetir', not mal and {f for _, f in sairam} == {f for f, v in O.COLETA_EFEITOS.items() if v[1] <= 5}, f'{m} peças; na Rara: ' + ', '.join(f"{f} {sairam[(2, f)] / (m / 6):.0%}" for f in O.COLETA_EFEITOS if sairam[(2, f)]))
    E, eu, k = com(E0, None); prova('efeito de forja na picareta, recusa', recusa(lambda: estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('ferramenta', 2, forma='picareta', dono=eu), efeitos=[{'chave': 'prumo'}])]], texto='x')))
    prova('efeito de coleta no martelo, recusa', recusa(lambda: estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('ferramenta', 2, forma='martelo', oficio='forja', dono=eu), efeitos=[{'chave': 'cabo_leve'}])]], texto='x')))
    prova('efeito da Lendária na Rara, recusa', recusa(lambda: estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('ferramenta', 2, forma='picareta', dono=eu), efeitos=[{'chave': 'veio_vivo'}])]], texto='x')))
    # cada um, na saída de verdade
    E, eu, k = com(E0, None); a = sai(E, eu); prova('sem ferramenta, nada muda: nenhuma marca, um dado por bloco', a['marca'] is None and a['treino'] == len(a['dados']) and all(a['ermo'].get(b) == q for b, q in a['carga'].items()))
    cans = []
    for fx in ([], ['cabo_leve']): E, eu, k = com(E0, fx, 0, 'metal:0'); sai(E, eu, 'metal:0', 2); cans.append(E['gente'][eu]['corpo']['cansaco'])
    prova('Cabo Leve: 2 blocos cansam 2 a menos', cans[0] - cans[1] == 2, str(cans))
    E, eu, k = com(E0, ['mao_que_aprende'], 1, 'metal:0'); t = sai(E, eu, 'metal:0', 4)['treino']; prova('Mão que Aprende: 4 blocos contam 6', t == 6, str(t))
    c = [];
    for fx in (['cabo_leve'], ['olho_do_veio']): E, eu, k = com(E0, fx, 1, 'metal:0', cheio=1); c.append(caca.coleta_contra(E, ERMO, 'metal:0', E['gente'][eu]))
    prova('Olho do Veio: o veio quase vazio pesa metade', c[0] - c[1] == 4, str(c))
    c = []
    for fx in ([], ['braco_de_pedra']):
        E, eu, k = com(E0, fx, 4); E['gente'][eu]['corpo']['cansaco'] = 9; E['gente'][eu]['corpo']['sono'] = 6; c.append(caca._soma(E, E['gente'][eu], 'coleta', 'metal:2'))
    prova('Braço de Pedra: a pena do corpo some do teste', c[1] - c[0] == 2, str(c))
    E, eu, k = com(E0, ['pe_na_trilha'], 2); p = E['gente'][eu]; f0 = caca._soma(E, p, 'fuga'); p['marca']['caca'] = dict(quer='coleta', alvo='metal:2'); f1 = caca._soma(E, p, 'fuga'); p['marca']['caca'] = dict(quer='caça', alvo='lobo'); f2 = caca._soma(E, p, 'fuga')
    prova('Pé na Trilha: +3 na fuga, só na coleta', (f1 - f0, f2 - f0) == (3, 0))
    b = lambda fx, i: X.acaso(dict(fx=set(fx), n=i), 0.4); prova('Passo Manso tira um quarto; Terra Calma cala os 2 primeiros blocos', abs(b(['passo_manso'], 1) - 0.3) < 1e-9 and [b(['terra_calma'], i) for i in (1, 2, 3)] == [0, 0, 0.4])
    # os de uma vez por dia e a Insistência: muitas saídas, cada uma conferida com o caderno
    T = {}; mal = collections.Counter(); usou = collections.Counter(); tot = {}
    for f in (None, 'insistencia', 'segunda_batida', 'veio_farto', 'veio_irmao', 'veio_vivo', 'golpe_certo', 'sangue_da_terra'):
        bem = 'metal:1' if f in ('sangue_da_terra', 'veio_irmao', 'veio_vivo') else 'metal:2'; tot[f] = 0
        for i in range(n):
            E, eu, k = com(E0, [f] if f else [], 6, bem); a = sai(E, eu, bem, 4); u = (a['marca'] or {}).get('usou', []); usou[f] += f in u; D = a['dados']; tot[f] += sum(a['carga'].values())
            if u.count(f) > 1: mal[f] += 1
            if f == 'segunda_batida' and len(D) != 4 + (f in u) and a['ermo'].get(bem, 0) < 6: mal[f] += 1
            if f == 'golpe_certo' and (a['carga'].get(bem, 0) < 1 or (not D[0]['passou']) != (f in u)): mal[f] += 1
            if f == 'insistencia' and any(D[j + 1]['mais'] - D[0]['mais'] != (0 if D[j]['passou'] else 3) for j in range(len(D) - 1)): mal[f] += 1
            if f == 'veio_farto' and (f in u) != any(r['total'] - r['contra'] >= 10 for r in D) and a['ermo'].get(bem, 0) < 6: mal[f] += 1
            if f == 'veio_irmao' and (a['carga'].get('metal:0', 0), a['ermo'].get('metal:0', 0)) != ((1, 1) if f in u else (0, 0)): mal[f] += 1
            if f == 'veio_vivo' and sum(a['carga'].values()) - sum(a['ermo'].values()) != 0 and f not in u: mal[f] += 1
            if f == 'veio_vivo' and f in u and not a['carga'].get(bem, 0) > a['ermo'].get(bem, 0): mal[f] += 1
            if f == 'sangue_da_terra' and (a['carga'].get('metal:2', 0) != (f in u) or sum(a['carga'].values()) != sum(a['ermo'].values())): mal[f] += 1
    prova('os outros sete fazem o que dizem, no máximo uma vez por dia', not mal and all(usou[f] for f in tot if f and f != 'insistencia'), (f'erros {dict(mal)}; ' if mal else '') + f'{n} dias cada; usou em: ' + ', '.join(f'{f} {usou[f] / n:.0%}' for f in tot if f and f != 'insistencia'))
    print('    metal Raro por dia de 4 blocos (Mítica, +5): ' + ' · '.join(f"{f or 'sem efeito'} {tot[f] / n:.2f}" for f in (None, 'insistencia', 'segunda_batida', 'veio_farto', 'golpe_certo')))
    # o segundo dia abre de novo
    E, eu, k = com(E0, ['golpe_certo'], 6); p = E['gente'][eu]; b1 = X.abre(E, p, 'metal:2', 10); X.bate(b1, lambda: dict(total=0, contra=9)); p['marca']['coleta_fx'] = X.caderno(b1); b2 = X.abre(E, p, 'metal:2', 10); b3 = X.abre(E, p, 'metal:2', 11)
    prova('no dia seguinte o caderno abre limpo', b1['usou'] == ['golpe_certo'] == b2['usou'] and b2['n'] == 2 and b3['usou'] == [] and b3['n'] == 1)
    # o coletor com a ferramenta: o que sai do ermo e o que chega à oficina
    mal = 0; tr = 0
    for i in range(25):
        E, eu, k = cena(E0); E['relogio']['semente'] = 9000 + i; E['gente'][eu]['lugar'] = 'vale_do_corvo'
        estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('ferramenta', 5, forma='picareta', dono=k), efeitos=[{'chave': f} for f in ('mao_que_aprende', 'segunda_batida', 'veio_farto', 'veio_irmao', 'terra_calma')])]], texto='a picareta')
        E['gente'][eu]['lugar'] = 'castro_branco'; contrato.coletor(E, eu, k, 'metal:2'); E['gente'][eu]['lugar'] = 'vale_do_corvo'; E['_novos'] = []
        for _ in range(8): vira(E)
        saiu = collections.Counter(); 
        for ev in E['_novos']:
            for ef in ev.get('efeitos', []):
                if ev['tipo'] == 'coletar' and ef[0] == 'lugar': saiu[ef[2][7:]] -= ef[4]
        g = (E['gente'][eu]['marca'].get('oficina_guarda') or {}); mal += dict(saiu) != g; tr += g.get('metal:2', 0)
    prova('com o coletor, o que saiu do ermo é o que chegou à oficina', not mal and tr, f'25 semanas, picareta Lendária: {tr / 25:.1f} de metal Raro por semana')
    print(f'\n{sum(ok)} de {len(ok)}'); return all(ok)


if __name__ == '__main__': sys.exit(0 if main(*map(int, sys.argv[1:2])) else 1)
