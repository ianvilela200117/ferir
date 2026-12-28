#!/usr/bin/env python3
"""provas_vestes.py — a área 6, parte 1 (vestes.py): as leis, a veste, a volta, a entrada. Nada toca o save: a pasta do mundo é trocada por uma temporária.
Uso: python3 provas_vestes.py            (cerca de 1 minuto)
     python3 provas_vestes.py suspeitas [N]        (as suspeitas com N pares e folga 2; em segundo plano)
     python3 provas_vestes.py grade [ESSÊNCIA...]   (a medida de força, 2000 pares por linha; lenta, em segundo plano)"""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_vestes_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, estado, gera, itens, etapa_variedade, ganchos as G, essencias as ES, tabelas_essencias as TE, tabelas_materiais as TM, tabelas_vestes as TV
import vestes as V, ato
from pessoas import padrao, veste

FALHAS = []; T0 = time.time(); NV = {3: 90, 4: 150, 5: 220}; TETO = {3: 9, 4: 11, 5: 15}


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


def P(nm, e=None, cat=3, nv=None, fam='espada', materia=None, **mais):
    arco = fam == 'arco'
    p = veste(padrao(nm, nv or NV[cat], molde='arqueiro' if arco else 'guerreiro'), arma=(fam, cat), armadura=('couro' if arco else 'malha', cat), escudo=None if arco else cat)
    p['atributos']['Vontade'] = 200                     # a sintonia não é o que se mede aqui
    a = p['equip']['armaduras'][0]
    if e: a['liga_de'] = [e]
    if materia: a['materia_de'] = materia
    p.update(mais); return p


def corre(a, b, semente=None, quieto=True, **kw):
    if semente is not None: _R.seed(semente)
    S = luta.nova(a, b, quieto=quieto, var=True, **kw); calado(luta.corre, S); return S


def medida(e, cat, n, fam='espada', **kw):
    """pontos de vitória que a essência na veste soma (em pares: a mesma semente com e sem)"""
    v = [0, 0]
    for k, ess in enumerate((None, e)):
        for i in range(n):
            S = corre([P('Ana', ess, cat)], [P('Bruno', None, cat, fam=fam)], 1000 + i, **kw)
            v[k] += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * (v[1] - v[0]) / n


def medida_materia(mat, n):
    v = [0, 0]
    for k, m in enumerate((None, mat)):
        for i in range(n):
            S = corre([P('Ana', None, 5, materia=m)], [P('Bruno', cat=5)], 1000 + i); v[k] += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return (100 * (v[1] - v[0]) / n,)


def grade(es):
    for e in es or sorted(TE.E):
        for cat in (3, 4, 5):
            print(f"{e:10s} cat {cat} teto {TETO[cat]:2d}: duelo {medida(e, cat, 2000):+.1f} · contra arco {medida(e, cat, 2000, 'arco', inicio='longe'):+.1f} · no escuro {medida(e, cat, 2000, tempo=['escuro']):+.1f}", flush=True)


# ---------- as provas
def formas():
    erros = [e for e in TE.E if e not in TV.VESTE] + [e for e, v in TV.VESTE.items() if not all(v.get(k) for k in (1, 2, 3, 'custa', 'muda', 'pede'))]
    confere(len(TV.VESTE) == 24 and not erros, f'24 linhas de veste completas {erros[:3]}')
    confere(all(x['ess'] in TE.E and x['n'] in (1, 2, 3) for x in TV.VERBOS.values()), 'os verbos da veste apontam essência e nível')
    dup = [v for v in TV.VERBOS for m in (V.FOCO, V.CORO) if m is not None and v in getattr(m, 'VERBOS', {})]
    confere(not dup, f'nenhum verbo da veste repetido no foco ou no coro {dup}')


def neutro():
    """sem peça de essência: a luta sai igual, linha por linha, com e sem as vestes penduradas"""
    def bateria():
        out = []
        for i in range(40):
            kw = [{}, dict(tempo=['chuva', 'vento', 'escuro']), dict(tempo=['lama', 'calor']), dict(surpresa='B'), dict(inicio='longe')][i % 5]
            S = corre([P('Ana', cat=3)], [P('Bruno', cat=3, fam='arco' if i % 2 else 'espada')], 7000 + i, quieto=False, **kw)
            out.append((S['fim'], S['r'], S['log']))
        return out
    com = bateria(); guarda = {k: v for k, v in G._REG.items()}
    for k, v in list(G._REG.items()): G._REG[k] = [x for x in v if not x[1].__module__.startswith('vestes')]
    sem = bateria(); G._REG.clear(); G._REG.update(guarda)
    confere(com == sem, f'neutro: 40 lutas idênticas com e sem as vestes ({sum(a != b for a, b in zip(com, sem))} diferentes)')


def niveis():
    S = luta.nova([P('Ana', 'gelo', 5)], [P('Bruno', cat=5)], quieto=True, var=True); f = S['L'][0]; V.refaz(S, f)
    confere(V.nivel(S, f, 'veste', 'gelo') == 3, 'nível 3 na peça Lendária')
    f['vs_uso'] = {'veste/gelo/3': 1}; confere(V.nivel(S, f, 'veste', 'gelo') == 2, 'a lei gasta: volta a voz')
    f['vs_baixo'] = ['gelo']; confere(V.nivel(S, f, 'veste', 'gelo') == 1, 'falar baixo desce um nível')
    k = V.peca(S, f, 'veste', 'gelo'); S['itens'][k]['dur'][0] = 0; confere(V.nivel(S, f, 'veste', 'gelo') == 0, 'peça quebrada cala')
    a = json.dumps(S, sort_keys=True)
    for x in S['L']:
        G.junta('luta.opcoes', S, x); G.junta('luta.linha', S, x); G.soma('luta.fixo', S, x, 'coragem', None, None); G.passa('luta.passo', 2, S, x)
    confere(json.dumps(S, sort_keys=True) == a, 'olhar a tela não muda a luta')


def _norma(S):
    """a luta como o arquivo a guarda (json), para comparar a parada gravada com a que não parou"""
    S = json.loads(json.dumps(S)); S.pop('log', None); S.pop('falas', None)
    for f in S['L']: f.pop('log', None)
    return json.dumps(S, sort_keys=True, ensure_ascii=False)


def _joga(monta, grava):
    """a luta por paradas (corre com interativo=True), gravando e reabrindo em cada uma; devolve (o estado final, as paradas, o que passou por ela)"""
    S = monta(); paradas = 0; viu = set()
    for _ in range(200):
        r = calado(luta.corre, S, True)
        if S.get('vs_fim'): viu.add('fim parado')
        if r != 'parada' or S.get('vs_fim'): break
        paradas += 1
        if grava: S = json.loads(json.dumps(S))
        a = S['L'][0]
        if a.get('vs_uso'): viu.add('voz gasta')
        if S['r'] >= 1 and 'mexido' not in viu:
            viu.add('mexido')
            for x in S['itens'].values():
                if x.get('nome', '').startswith('marcada'): x['dur'] = [0, x['dur'][1]]; viu.add('peça quebrada')
            if a.get('vs_capa'): calado(luta.ordem, S, 'Ana: larga capa'); viu.add('capa largada')
        alvo = next((o['nome'] for o in S['L'] if o['lado'] == 'B' and o['estado'] == 'pe'), None)
        if alvo: calado(luta.ordem, S, 'Ana: atacar ' + alvo)
    return _norma(S), paradas, viu


def guardar_e_reabrir():
    """a luta parada no meio, gravada e reaberta, fica igual à que não passou pelo arquivo: f['ess'], os usos, a capa largada, a peça quebrada e a parada do fim"""
    ruins = 0; paradas = 0; viu = set(); casos = ('gelo', 'terra', 'raio', 'passagem', 'sorte', 'tempo', 'água', 'elo', 'sangue', 'vida', 'tempo', 'tempo')
    for i, e in enumerate(casos):
        def monta():
            _R.seed(300 + i); a = P('Ana', e, 5, controla=True, id='ana'); e2 = P('x', 'fome', 5)['equip']['armaduras'][0]
            for j, x in enumerate(a['equip']['armaduras']): x['id'] = f'iana{j}'
            S = luta.nova([a], [P('Bruno', 'fome', 5, nv=280 if i >= 10 else None)], quieto=False, var=True); f = S['L'][0]; V.refaz(S, f)
            if i % 3 == 0: f['vs_capa'] = dict(id='capa', esconde=[])
            k = f['partes']['tronco']['item']
            if i % 4 == 1 and k in S['itens']: S['itens'][k]['nome'] = 'marcada ' + S['itens'][k]['nome']
            return S
        a, n, v1 = _joga(monta, False); b, m, v2 = _joga(monta, True)
        ruins += a != b or n != m; paradas += m; viu |= v2 - {'mexido'}
    confere(paradas >= 40, f'as lutas param de verdade antes de acabar ({paradas} paradas gravadas e reabertas)')
    confere({'voz gasta', 'capa largada', 'peça quebrada', 'fim parado'} <= viu, f'passou por voz gasta, capa largada, peça quebrada e a parada do fim: {sorted(viu)}')
    confere(not ruins, f'gravar e reabrir em cada parada não muda nada ({ruins} de {len(casos)} diferentes)')


SALVAM = ('veste/gelo/3', 'veste/vida/3', 'veste/sorte/2', 'veste/sorte/3', 'veste/elo/3', 'veste/sangue/3')


def salvamento():
    S = luta.nova([P('Ana', 'gelo', 5)], [P('Bruno', cat=5)], quieto=True, var=True); f = S['L'][0]; V.refaz(S, f)
    f['fx_usos']['imortal'] = 1; confere(not V._cai(S, f, 10), 'quem já foi salvo hoje não é salvo de novo pela roupa')
    total = 0; duas = 0
    for par in (('gelo', 'sorte'), ('sorte', 'sangue'), ('gelo', 'vida')):
        for i in range(16):
            _R.seed(900 + i); a = P('Ana', par[0], 5, nv=150); a['equip']['armaduras'] += P('x', par[1], 5)['equip']['armaduras'][1:2] or []
            if len(a['equip']['armaduras']) > 1: a['equip']['armaduras'][1]['liga_de'] = [par[1]]
            a['equip']['escudo'] = dict(a['equip'].get('escudo') or {}, liga_de=[par[1]]) if a['equip'].get('escudo') else a['equip'].get('escudo')
            S = corre([a], [P('Bruno', cat=5, nv=260)], quieto=False); u = S['L'][0].get('vs_uso') or {}
            q = sum(u.get(k, 0) for k in SALVAM); total += q; duas += q > 1
    confere(total > 5 and not duas, f'com duas peças que salvam, nunca salvam duas vezes ({total} salvamentos em 48 lutas perdidas, {duas} em dobro)')


def defeito():
    chefe = next((k for k, m in TM.MATERIAL.items() if m.get('de') == 'chefe'), None)
    confere(chefe is not None, 'há matéria de parte de chefe na tabela')
    ess = TM.MATERIAL[chefe]['essencia']
    pecas = [dict(tipo='armadura', cat=5, materia_de=chefe)]
    confere(V.custas(pecas).get(ess), f'a parte de chefe cobra o custa da essência dela ({ess})')
    confere(not V.custas([dict(tipo='arma', cat=5, materia_de=chefe), dict(tipo='foco', cat=5, materia_de=chefe)]), 'a arma e o foco não são cobrados aqui também (cada um na sua área)')
    S = corre([P('Ana', None, 5, materia=chefe)], [P('Bruno', cat=5)], 11, quieto=False); f = S['L'][0]
    confere((f.get('vs_custa') or {}).get(ess), f'na luta, a ficha sabe o que cobra: {f.get("vs_custa")}')
    com = sum(medida_materia(chefe, 80))
    confere(com <= TETO[5] + 6, f'a força da matéria de chefe ({chefe}) com o custa somado, contra a peça comum: {com:+.1f} (teto {TETO[5]}, folga 6)')
    S = corre([P('Ana', 'gelo', 5, materia=None)], [P('Bruno', cat=5)], 11)
    confere(not S['L'][0].get('vs_custa'), 'peça comum de essência não cobra custa de chefe')


def corpo_inteiro():
    """o corpo todo com três peças da mesma essência, contra a melhor peça sozinha"""
    def vence(e, n=40):
        v = [0, 0]
        for k, x in enumerate((None, e)):
            for i in range(n):
                a = P('Ana', None, 4, nv=150)
                if x:
                    for p_ in a['equip']['armaduras'][:3]: p_['liga_de'] = [x]
                S = corre([a], [P('Bruno', cat=4)], 2000 + i); v[k] += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
        return 100 * (v[1] - v[0]) / n
    melhor = max(medida(e, 4, 40) for e in ('gelo', 'fome', 'passagem', 'sorte'))
    pior = max((vence(e), e) for e in ('gelo', 'fome', 'sorte', 'peso'))
    confere(pior[0] <= 1.6 * max(melhor, TETO[4]) + 9, f'o corpo com três da mesma ({pior[1]}: {pior[0]:+.1f}) até 1,6 vez a melhor peça ({max(melhor, TETO[4]):+.1f}), folga 9')


def mundo():
    E = calado(gera.mundo, 7)[0]; calado(etapa_variedade.entra, E, frentes=('materiais', 'vestes'))
    confere(not estado.valida(E) and V.efeitos_entrada(E) == [], 'a entrada vale e a segunda vez não faz nada')
    k = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('nivel', 1) >= 3)[0]
    p = E['gente'][k]; p['jogador'] = True; p['nivel'] = 60; p['atributos']['Vontade'] = 200
    ef = [['item', x['id'], 'uso', 'poe', None] for x in E['itens']['itens'].values() if x.get('dono') == k and x.get('uso') in ('veste', 'escudo', 'pescoco', 'foco')]; n = E['itens']['seq']; meus = []
    for tipo, cat, uso, mais in (('armadura', 3, 'veste', dict(material='malha', cobre=['tronco', 'braços', 'pernas'], liga_de=['gelo'])), ('escudo', 5, 'escudo', dict(liga_de=['tempo']))):
        it = itens.item(tipo, cat, **mais); it['dono'] = k; n += 1; iid = f'i{n:04d}'; meus.append(iid); ef += [['item', 'nasce', it], ['item', iid, 'uso', 'poe', uso]]
    estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) peças de prova'); estado.grava(E)
    confere(not estado.valida(E), 'o mundo de prova vale')
    tela = calado(V.comando, ['veste']); a = json.dumps(estado.carrega()['gente'][k], sort_keys=True)
    confere(tela is None and json.dumps(estado.carrega()['gente'][k], sort_keys=True) == a, '`vestes.py veste` roda e não mexe em ninguém')
    T = str(calado(V.c_veste, estado.carrega(), [])) + ' ' + ' '.join(V.mesa(estado.carrega()))
    vaza = [x for e in ('gelo', 'tempo') for x in (TE.E[e]['nome'], TV.VESTE[e]['custa'], TV.VESTE[e][3]) if x in T]
    confere(not vaza, f'com o caderno vazio, nem a tela nem a MESA dizem essência ou defeito {vaza}')
    E = estado.carrega(); confere(len(V.mesa(E)) <= 1 and all(len(x.encode()) <= 110 for x in V.mesa(E)), f'a linha da MESA cabe: {V.mesa(E)}')
    mostra = lambda: G.junta('peca.mostra', E, E['itens']['itens'][meus[0]], k)
    escondido = mostra()
    confere(escondido and not any(TE.E['gelo']['nome'] in x or 'rachar' in x for x in escondido), f'sem página, a peça diz só o sinal: {escondido}')
    E['gente'][k]['marca'].setdefault('caderno', {})['ess/gelo@veste'] = dict(d=1, n=3, t='x')
    confere(not any('falas até rachar' in x for x in mostra()), 'com a página, a voz que não gasta a peça (gelo 2: a tabela GASTA) não conta falas')
    E['itens']['itens'][meus[0]]['cat'] = 5; confere(any('falas até rachar' in x for x in mostra()), 'a que gasta (gelo 3), com a página, diz quantas falas a peça aguenta'); E['itens']['itens'][meus[0]]['cat'] = 3
    E = estado.carrega()
    json.dump(dict(A=[dict(id=k, controla=True)], B=[dict(bicho='urso', nome='urso 1'), dict(bicho='urso', nome='urso 2')], inicio='perto'), open(_TMP.name + '/c.json', 'w'))
    _R.seed(3); calado(ato.luta_nova, E, _TMP.name + '/c.json', 'l.json'); estado.grava(E); arq = E['turno']['lutas'][-1]['arq']
    for _ in range(80):
        E = estado.carrega(); S = json.load(open(estado.arq_abre(arq), encoding='utf-8'))
        if S.get('fim') or S.get('vs_fim'): break
        vivos = [f['nome'] for f in S['L'] if f['lado'] == 'B' and f['estado'] == 'pe']
        r = calado(ato.luta_roda, E, arq, [f"{S['L'][0]['nome']}: atacar {vivos[0]}"] if vivos else []); calado(ato._contas, E, r); estado.grava(E)
    S = json.load(open(estado.arq_abre(arq), encoding='utf-8'))
    confere(bool(S.get('vs_fim')), f"a luta perdida para antes de fechar e oferece o amanhece (fim={S.get('fim')})")
    r = calado(V.comando, ['amanhece', meus[1]]); E = estado.carrega()
    confere(r is None and E['turno']['lutas'][-1]['fim'] == 'largada' and not estado.valida(E) and E['gente'][k]['estado'] == 'vivo', f'amanhece: a luta não aconteceu ({r})')
    confere(str(calado(V.comando, ['amanhece', meus[1]])).startswith('SAIU'), 'a segunda vez é recusada')
    calado(ato.dormir, E, k, 6); estado.grava(E); confere(not estado.valida(estado.carrega()), 'um dia passa sem campo recusado')


def suspeitas(n=90, folga=7):
    """o teto das que o crítico mandou medir. Na prova curta, 90 pares (folga 7): é AMOSTRA, só pega estouro grosso e não decide; a amostra que decide é `python3 provas_vestes.py suspeitas 600`, em segundo plano (folga 2)"""
    for e, cat, fam, kw in (('passagem', 3, 'espada', {}), ('sorte', 3, 'espada', {}), ('raio', 5, 'espada', {}), ('fome', 5, 'espada', {}), ('vento', 3, 'arco', dict(inicio='longe')), ('raio', 3, 'espada', {}), ('vento', 5, 'arco', dict(inicio='longe'))):
        d = medida(e, cat, n, fam, **kw)
        confere(d <= TETO[cat] + folga, f'teto de {e} (cat {cat}): {d:+.1f} (teto {TETO[cat]}, folga {folga} pela amostra de {n} pares)'); print(f'   {e} {cat} {fam}: {d:+.1f} (teto {TETO[cat]})', flush=True) if n > 90 else None


def porta():
    """a porta do jogador (provas_vestes_porta): a luta aberta como o mundo a abre, a tela de agora, cada ordem digitada como aparece"""
    import provas_vestes_porta as PO
    r = PO.varre_porta('veste'); confere(not r, f'veste, pela porta do jogador, nas 24 essências: toda ordem da tela é aceita e nenhuma que serve cai em "não agora" ({list(r.items())[:3]})')

    r = PO.gasto(); confere(not r, f'o gasto: o texto, a tabela e a cobrança dizem o mesmo nas 24 essências, na veste e no foco; o poupar cobra uma vez por feitiço ({r[:3]})')


if __name__ == '__main__':
    if sys.argv[1:2] == ['grade']: grade(sys.argv[2:]); sys.exit()
    if sys.argv[1:2] == ['suspeitas']: suspeitas(int((sys.argv[2:] or [600])[0]), 2); print(len(FALHAS), 'falhas'); sys.exit(1 if FALHAS else 0)
    for prova in (formas, neutro, niveis, guardar_e_reabrir, salvamento, defeito, mundo, suspeitas, corpo_inteiro, porta): print(prova.__name__); prova()
    print(f'\n{len(FALHAS)} falhas · {time.time() - T0:.0f} s'); sys.exit(1 if FALHAS else 0)
