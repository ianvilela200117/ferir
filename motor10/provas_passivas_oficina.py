#!/usr/bin/env python3
"""provas_passivas_oficina.py — a área 9: o trato de cada um dos dez quando falta o chão dele. Nada toca o save.
A matriz: cada trato × (perdeu a oficina por calote, penhora ou fogo; tem outra noutra vila; vendeu; o outro lado morreu; ele está preso) × (o passo, a quebra, a saída a|b|c, larga); e os fins da Peça que Fica, a ferramenta da Meia, a mão de fora e a saída do Ouvido.
Uso: python3 provas_passivas_oficina.py          (menos de 1 minuto)"""
import copy, sys
import provas_passivas_renda as B
from provas_passivas_renda import PR, TR, EU, LID, P, PIC, G, ap, poe, novo, arma, renda, calado, confere, passo_dias, com_de, estado, itens, PRATA, FALHAS, contextlib, io
import caixa, quedas, passivas as PA

LONGE = next(x for x in B.BASE['lugares'] if x != LID and B.BASE['lugares'][x].get('pop'))
MORADA = TR.DA_OFICINA


def bens(E):
    """tudo o que é dele, onde quer que esteja: a prata (na bolsa ou devida) e a matéria"""
    p = E['gente'][EU]; R = renda(E); out = {}
    for x in [p.get('carga') or {}, p['marca'].get('oficina_guarda') or {}, (R.get('banco') or {}).get('metal') or {}, (R.get('meia') or {}).get('guarda') or {}] + list((R.get('espera') or {}).values()):
        for b, n in x.items(): out[b] = out.get(b, 0) + n
    out['prata'] = out.get('prata', 0) + p['moedas'] + sum((R.get('conta') or {}).values()) + (R.get('bigorna_rua') or {}).get('deve', 0) + int(sum(v // 100 for v in ((R.get('parte') or {}).get('deve') or {}).values()))
    return {b: n for b, n in out.items() if n}


def monta(K, passo, quebrou):
    E = novo(); arma(E, K, passo=passo, soube=1 if passo else None, sinal='s' if passo else None); R = renda(E); r = R[K]
    if K == 'punho': R['quem'] = {com_de(E, 'mercador'): ['mat/x'], com_de(E, 'taverneiro'): ['mat/x']}
    if K == 'banco':
        it = itens.item('arma', 1, familia='adaga'); it.update(dono=r['com']); ap(E, ['item', 'nasce', it]); r['guardadas'] = [f"i{E['itens']['seq']:04d}"]; r['metal'] = {'metal:0': 7}
    if K == 'bigorna_rua': r['deve'] = 9; ap(E, ['pessoa', B.EU, 'moedas', 'soma', -30], ['pessoa', r['com'], 'moedas', 'soma', 30])
    if K == 'corvo': r['achados'] = [dict(k='botao', dono=com_de(E, 'mercador'), d=1, prata=0)]
    ap(E, poe(EU, 'marca.renda', R), poe(EU, 'marca.oficina_paga', 900))
    if quebrou: calado(PR._abre_quebra, E, EU, K)
    E['turno']['notas'] = []; return E


def perde(E, como):
    m = E['gente'][EU]['marca']
    if como == 'calote':      # 28 dias sem pagar, pela virada
        n = E['gente'][EU]['moedas']; ap(E, poe(EU, 'marca.oficina_paga', E['relogio']['dia'] - 40), ['pessoa', EU, 'moedas', 'soma', -n], ['estoque', LONGE, 'prata', 'soma', n]); return n
    calado(quedas.tira_oficina, E, EU, 'fogo' if como == 'fogo' else 'penhora')
    if como == 'outra': ap(E, poe(EU, 'marca.oficina_propria', LONGE), poe(EU, 'marca.oficina_paga', 900))
    return 0


def m1():
    print('O1 · a matriz: o trato × como faltou a oficina × onde ele estava (o passo 0, 1, 2, ou a quebra em aberto), e depois 35 dias')
    ruim = []; n = 0
    for K in TR.RENDE:
        for como in ('calote', 'penhora', 'fogo', 'outra'):
            if K not in MORADA and como in ('calote', 'fogo'): continue
            for passo, q in ((0, False), (1, False), (2, False), (2, True)):
                if K not in MORADA and passo != 2: continue
                E = monta(K, passo, q); n += 1; cel = (K, como, passo, q); p0 = PRATA(E); a = bens(E); xid = renda(E)[K].get('quebrou'); foi = perde(E, como); a['prata'] -= foi; antes_f = E['gente'][EU].get('fama') or 0
                if como == 'calote': E['gente'][EU]['corpo']['fome'] = 0
                ap(E, ['relogio', 6]); calado(B.ato._mundo_vira if como == 'calote' else PR.virada, E); R = renda(E); t = ' '.join(E['turno'].get('notas') or []); d = bens(E)
                if K in MORADA:
                    if K in R or 'já não é sua' not in t or TR.RENDE[K][0] not in t: ruim.append((cel, 'não acabou, ou calou', t[:200]))
                    if isinstance(xid, str) and E['mundo']['caixa'].get(xid, {}).get('fim', 1) is None: ruim.append((cel, 'a pergunta ficou aberta'))
                    if E['gente'][EU]['marca'].get('oficina_guarda') and como != 'outra': ruim.append((cel, 'a guarda ficou no ar'))
                    if como != 'calote' and any(d.get(b, 0) < v for b, v in a.items()): ruim.append((cel, 'sumiu coisa dele', a, d))
                    if K == 'banco' and not (R.get('pecas') or E['itens']['itens'][next(reversed(E['itens']['itens']))]['dono'] == EU): ruim.append((cel, 'a peça guardada sumiu'))
                elif K not in R: ruim.append((cel, 'acabou sem ter a ver com a oficina'))
                if R.get('venda') or d.get('prata', 0) > a.get('prata', 0) + 20: ruim.append((cel, 'a perda pagou', a.get('prata'), d.get('prata')))
                if como == 'outra' and (passo == 0 or q): passo_dias(E, 35)
                R = renda(E)
                if como == 'outra' and E['gente'][EU]['marca'].get('oficina_propria') != LONGE: ruim.append((cel, 'a oficina nova se foi'))
                if K in MORADA and K in R or R.get('venda') or PRATA(E) != p0 or estado.valida(E): ruim.append((cel, 'depois', estado.valida(E)[:1]))
    confere(not ruim, f'{n} casos: o trato da oficina acaba sem quebra, o que é dele espera, a oficina nova fica de pé, nada se ganha {ruim[:4]}')


def m2():
    print('O2 · antes de o dia virar: a saída, larga, zela, puxa, vira e a letra já respondida')
    ruim = []; n = 0
    for K in MORADA:
        for passo, q in ((0, False), (2, True)):
            for como in ('sem', 'outra'):
                E0 = monta(K, passo, q); ap(E0, poe(EU, 'marca.oficina_propria', None if como == 'sem' else LONGE))      # perdida por um caminho que não avisa ninguém
                for f, a in [(PR.c_acaba, [K, l]) for l in 'abc'] + [(PR.c_zela, [K]), (PR.c_puxa, [K, 'folga'])] + ([(None, [K])] if not passo else []) + [(PR.c_vira, [TR.RENDE[K][1]])]:
                    E = copy.deepcopy(E0); n += 1; m0 = E['gente'][EU]['moedas']
                    t = calado(PR.larga_k, E, EU, K) if f is None else calado(f, E, EU, a, {'sim': '1'})
                    if not str(t).startswith('SAIU') or 'já não é sua' not in str(t) or not str(t).endswith('Nada mudou.') or E['gente'][EU]['marca'].get('oficina_propria') != (None if como == 'sem' else LONGE): ruim.append((K, passo, como, a, str(t)[:120]))
                if q:
                    for l in 'abc':
                        E = copy.deepcopy(E0); n += 1; xid = renda(E)[K]['quebrou']; m0 = E['gente'][EU]['moedas']; calado(caixa.responde, E, xid, l); ap(E, ['relogio', 6]); calado(caixa.virada, E); PR.virada(E)
                        if K in renda(E) or renda(E).get('venda') or E['gente'][EU]['marca'].get('oficina_propria') != (None if como == 'sem' else LONGE) or estado.valida(E): ruim.append((K, 'letra', l, como))
                        t = calado(PR._sai, copy.deepcopy(E0), EU, K, l, {})
                        if 'já não é sua' not in str(t): ruim.append((K, '_sai', l, como, t))
    confere(not ruim, f'{n} ordens: recusa dizendo por quê, ou acaba sem tocar na outra oficina {ruim[:4]}')
    ruim = []
    for K, l in (('bigorna_rua', 'c'), ('pe_fogo', 'a'), ('pe_fogo', 'b'), ('pe_fogo', 'c')):      # vendeu, ou queimou, a oficina certa: os outros dela acabam junto, e se diz
        E = monta(K, 2, True); R = renda(E); R.update(banco=dict(B.campos(E, 'banco'), metal={'metal:0': 5}), corvo=B.campos(E, 'corvo')); ap(E, poe(EU, 'marca.renda', R)); p0 = PRATA(E); t = str(calado(PR.c_acaba, E, EU, [K, l], {})); R = renda(E)
        if set(PR.ativos(R)) & set(MORADA) or E['gente'][EU]['marca'].get('oficina_propria') or 'acaba também' not in t or bool(R.get('venda')) != (K == 'bigorna_rua') or PRATA(E) != p0 or estado.valida(E): ruim.append((K, l, list(PR.ativos(R)), t[:200]))
        if K == 'bigorna_rua':
            ap(E, poe(EU, 'marca.oficina_propria', LONGE), poe(EU, 'marca.oficina_paga', 900)); passo_dias(E, 14)
            if E['gente'][EU]['marca'].get('oficina_propria') != LONGE or not renda(E).get('venda', {}).get('resta', 0) < 150: ruim.append((K, 'vendida, e outra depois'))
    confere(not ruim, f'vendida ou queimada a oficina, os outros tratos dela acabam na hora e o comando diz quais {ruim[:3]}')


def m3():
    print('O3 · o outro lado morto, e ele preso')
    ruim = []; n = 0
    for K in TR.RENDE:
        for passo, q in ((0, False), (1, False), (2, False), (2, True)):
            E = monta(K, passo, q); com = renda(E)[K].get('com')
            if com and K != 'fica':
                n += 1; ap(E, ['pessoa', com, 'estado', 'poe', 'morto']); m0 = E['gente'][EU]['moedas']; ap(E, ['relogio', 6]); PR.virada(E); passo_dias(E, 7); R = renda(E)
                if K in R or R.get('venda') or E['gente'][EU]['marca'].get('oficina_propria') != LID or not any('morreu' in x[1] for x in R['notas']) or estado.valida(E): ruim.append((K, passo, q, 'morto'))
            E = monta(K, passo, q); n += 1; r0 = renda(E)[K]
            if q: continue
            ap(E, poe(EU, 'marca.cativo', dict(onde=LONGE, por='bando', d=E['relogio']['dia'], quem='bando'))); R = renda(E); R[K]['idade'] -= 5600; ap(E, poe(EU, 'marca.renda', R))
            for _ in range(15): ap(E, ['relogio', 6]); PR.virada(E)
            R = renda(E)
            if K in R and (R[K]['passo'] != passo or R[K].get('quebrou')): ruim.append((K, passo, 'preso', 'andou'))
            for f, a in ((PR.c_zela, [K]), (PR.c_puxa, [K, 'folga']), (PR.larga_k, None)):
                t = str(calado(f, E, EU, a, {}) if a else calado(f, E, EU, K))
                if K in R and not t.startswith('SAIU'): ruim.append((K, passo, 'preso', t[:80]))
    confere(not ruim, f'{n} casos: morto o outro, acaba e se diz; preso, nada anda, nada quebra, nada se manda {ruim[:4]}')


def m4():
    print('O4 · a Peça que Fica: todo fim desfaz o que ela dava')
    ruim = []
    for fam in ('fundo', None):
        for fim in ('larga', 'vira', 'cedo c', 'b', 'c', 'prazo', 'gasta', 'some', 'sem herdeiro'):
            for velha in (False, True):
                E = novo(); ap(E, ['pessoa', EU, 'fama', 'soma', 20]) if (E['gente'][EU].get('fama') or 0) < 20 else None
                old = PR._familia; PR._familia = lambda E, i: fam; f0 = E['gente'][EU]['fama']; r0 = E['lugares'][LID].get('resiste') or 0; t = calado(PR.c_deixa, E, EU, [P['espada']], {}); PR._familia = old; R = renda(E); r = R['fica']; g = r['com']
                if (E['lugares'][LID].get('resiste') or 0) - r0 != (fam == 'fundo') or E['gente'][EU]['fama'] - f0 != (fam is None): ruim.append((fam, fim, 'não deu'))
                if velha: r['idade'] -= 200; r['nomeada'] = True
                if fim in ('cedo c', 'b', 'c', 'prazo'): r.update(passo=2, soube=1, sinal='s')
                ap(E, poe(EU, 'marca.renda', R)); viz = PR._gente(E, LID, (g,))[0]; m0 = len([x for x in E['gente'][viz].get('memoria') or [] if 'levou de volta' in str(x)])
                if fim == 'larga': calado(PR.larga_k, E, EU, 'fica')
                elif fim == 'vira': t = calado(PR.c_vira, E, EU, ['obra'], {}); ('já era de lá' in t) == velha or ruim.append((fim, 'não avisa', t)); calado(PR.c_vira, E, EU, ['obra'], {'sim': '1'})
                elif fim == 'cedo c': tela = ' '.join(PR.ver(E, EU)); ('sem perda' in tela) != velha or ruim.append((fim, 'a tela erra', velha)); calado(PR.c_acaba, E, EU, ['fica', 'c'], {})
                elif fim in 'bc': calado(PR._abre_quebra, E, EU, 'fica'); calado(PR.c_acaba, E, EU, ['fica', fim], {})
                elif fim == 'prazo':
                    calado(PR._abre_quebra, E, EU, 'fica')
                    for _ in range(9): ap(E, ['relogio', 6]); calado(caixa.virada, E); PR.virada(E)
                elif fim == 'gasta': ap(E, ['item', P['espada'], 'dur', 'soma', 1 - E['itens']['itens'][P['espada']]['dur'][0]]); passo_dias(E, 7)
                elif fim == 'some': ap(E, ['item', P['espada'], 'dono', 'poe', EU]); passo_dias(E, 7)
                else:
                    h = com_de(E, 'mercador'); ap(E, poe(h, 'marca.renda', dict(portas=dict(obra='parte')))); ap(E, *PR.heranca(E, EU, h, []))
                    ap(E, ['pessoa', EU, 'estado', 'poe', 'morto'])
                if (E['lugares'][LID].get('resiste') or 0) != r0 or fim != 'sem herdeiro' and E['gente'][EU]['fama'] != f0 or PR.fica_de(E, LID) or (E['mundo']['oculto'].get(f"peca/{P['espada']}.fica")): ruim.append((fam, fim, velha, r0, E['lugares'][LID].get('resiste'), f0, E['gente'][EU]['fama']))
                m1_ = len([x for x in E['gente'][viz].get('memoria') or [] if 'levou de volta' in str(x)])
                if (m1_ > m0) != (velha and fim in ('larga', 'vira', 'cedo c')): ruim.append((fam, fim, velha, 'a mágoa'))
                if estado.valida(E): ruim.append((fam, fim, estado.valida(E)[:2]))
    confere(not ruim, f'nove fins, com e sem a mágoa dos 182 dias: o lugar e a fama voltam ao que eram {ruim[:4]}')


def m5():
    print('O5 · a ferramenta da Meia, a mão de fora, a saída do Ouvido, a herança')
    E = novo(); arma(E, 'meia'); r = renda(E)['meia']; forma = PR.FORMA_DE[r['bem']]
    for f_ in (forma, 'foice' if forma != 'foice' else 'picareta'): it = itens.item('ferramenta', 1, forma=f_, oficio='forja'); it.update(dono=EU, feito_por=EU); ap(E, ['item', 'nasce', it])
    n = E['itens']['seq']; boa, ma = f'i{n - 1:04d}', f'i{n:04d}'; ap(E, ['item', PIC, 'dur', 'soma', 4 - E['itens']['itens'][PIC]['dur'][0]]); E['turno']['notas'] = []
    passo_dias(E, 7); t = ' '.join(E['turno']['notas']); tela = ' '.join(PR.ver(E, EU)); confere('só aguenta mais 3 semanas' in t and 'deixa ITEM' in t and 'aguenta mais 3 semanas' in tela, 'três semanas antes de acabar, a nota e `ver` dizem quanto falta e o que fazer')
    passo_dias(E, 28); confere('sem ferramenta' in ' '.join(PR.ver(E, EU)) and E['itens']['itens'][PIC]['dur'][0] == 0, 'gasta: o veio espera, e a tela diz a saída')
    m = calado(PR.c_deixa, E, EU, [ma], {}); g0 = (E['gente'][EU]['marca'].get('oficina_guarda') or {}).get(r['bem'] + ':0', 0) + E['gente'][EU].get('carga', {}).get(r['bem'] + ':0', 0); b_ = calado(PR.c_deixa, E, EU, [boa], {})
    passo_dias(E, 7); g1 = (E['gente'][EU]['marca'].get('oficina_guarda') or {}).get(r['bem'] + ':0', 0) + E['gente'][EU].get('carga', {}).get(r['bem'] + ':0', 0); confere(str(m).startswith('SAIU') and g1 > g0 and E['itens']['itens'][PIC]['dono'] == EU and not estado.valida(E), f'outra ferramenta, por `deixa ITEM`, e ele volta a cavar ({b_})')
    E = novo(); arma(E, 'bigorna_rua'); com = renda(E)['bigorna_rua']['com']; n = E['gente'][com]['moedas']; ap(E, ['pessoa', com, 'moedas', 'soma', -n], ['pessoa', EU, 'moedas', 'soma', n], poe(EU, 'marca.oficina_paga', 9999)); m0 = E['gente'][EU]['moedas']; p0 = PRATA(E); passo_dias(E, 28); k = E['gente'][EU]['moedas'] - m0 + (renda(E).get('bigorna_rua') or {}).get('deve', 0)
    confere(k >= 12 and PRATA(E) == p0, f'o inquilino sem prata nenhuma paga com o que a loja lhe compra ({k} em 4 semanas), e a prata do mundo é a mesma')
    E = novo(); arma(E, 'cadeira', 'banco', 'pe_fogo'); R = renda(E); R['cadeira']['sem_passo_ate'] = R['banco']['sem_passo_ate'] = R['pe_fogo']['sem_passo_ate'] = 10 ** 6; z = com_de(E, 'mercador'); ap(E, poe(EU, 'marca.renda', R), ['pessoa', z, f'afeto.{EU}', 'soma', dict(a=0, r=80)])
    passo_dias(E, 75); a = [r['passo'] for r in PR.ativos(renda(E)).values()]; R = renda(E); R['cadeira'].pop('sem_passo_ate'); ap(E, poe(EU, 'marca.renda', R)); passo_dias(E, 35); confere(not any(a) and renda(E).get('cadeira', {'passo': 1})['passo'] >= 1 and not any(renda(E)[K]['passo'] for K in ('banco', 'pe_fogo')), 'quem lhe quer mal não mexe no sócio nem no ano sem sobressalto, e mexe no resto')
    ruim = []
    for tem in (LID, None, 'ali'):
        E = novo(); arma(E, 'ouvido', passo=2, soube=1); r = renda(E)['ouvido']; mora = r['onde']; ap(E, ['pessoa', EU, 'lugar', 'poe', mora], poe(EU, 'marca.oficina_propria', mora if tem == 'ali' else tem)); calado(PR._abre_quebra, E, EU, 'ouvido'); t = str(calado(PR.c_acaba, E, EU, ['ouvido', 'a'], {})); foi = E['gente'][r['com']]['lugar']
        if foi == mora or tem == LID and foi != LID or E['lugares'][foi]['nome'] not in t or estado.valida(E): ruim.append((tem, mora, foi, t))
    confere(not ruim, f'ir buscar o ouvido tira a pessoa dali, para a vila da oficina ou a mais próxima, e diz qual {ruim}')
    E = novo(); m = PA.pas(E['gente'][EU]); m['vida'] = dict(olho_fundo=dict(n=99, g=3, u=1, z=0)); ap(E, PA.poe_pas(EU, m)); t = str(calado(PA.c_boca, E, EU, [], {})); confere('descida' in t and t.endswith('Nada mudou.'), f'a boca, sem descida aberta, recusa com a frase da área ({t})')
    E = novo(); arma(E, 'banco', 'cadeira'); h = com_de(E, 'mercador'); ef = PR.heranca(E, EU, h, []); com = PR.heranca(E, EU, h, [poe(h, 'marca.oficina_propria', LID)]); confere('banco' not in ef[-1][4] and any('não é sua' in x[1] for x in ef[-1][4]['notas']) and 'banco' in com[-1][4], 'o herdeiro só recebe o trato da oficina se ficou com a oficina, e se diz')


if __name__ == '__main__':
    so = sys.argv[1:]
    for f in (m1, m2, m3, m4, m5):
        if so and f.__name__ not in so: continue
        try: f()
        except Exception as ex:
            import traceback; traceback.print_exc(); confere(False, f'{f.__name__} estourou: {ex!r}')
    print(f"{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} em {B.time.process_time():.0f}s de processador"); sys.exit(1 if FALHAS else 0)
