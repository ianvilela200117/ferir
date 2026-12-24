#!/usr/bin/env python3
"""provas_arvore.py — A ETAPA DOS RAMOS: O BANCO DA BUILD (REGRAS 37; tabelas_arvore.py, arvore.py; as respostas do turno 42).

As metas, escritas ANTES de rodar (o duelo de iguais do banco das habilidades: nível 50, mão de Mestre, tudo Raro, espelhado):
  AR1 A RÉGUA DOS RAMOS: cada ramo de arma cheio (I, a forquilha a, III, IV; e a forquilha b) dá de +3 a +30 pontos de vitória (nenhum ramo morto, nenhum que decida sozinho).
  AR2 A ÁRVORE CHEIA (os três ramos e o selo) dá no máximo +40 pontos.
  AR3 O ITEM DECIDE: a árvore cheia contra a arma uma categoria acima (sem árvore): quem tem a arma vence em 55% ou mais.
  AR4 AS REGRAS DA COMPRA (sem dado): a forquilha fecha o irmão, o degrau pede o de baixo, a mão pede o degrau, os pontos (os da árvore primeiro, depois os livres),
      o selo pede o IV em dois ramos, o cruzamento pede o II nas duas, as vagas (4, +1 a cada 10 níveis), e nenhum nó morto (o prumo acima do teto vira cheio).
  AR6 AS ARTES NA ÁRVORE (a etapa 310, a parte 8; sem dado): 24 nós, um pequeno no II e um grande no IV de cada ramo de arma; o degrau pede o de baixo, a mão e os pontos; a Arte não fecha
      a forquilha nem abre o degrau de cima, o selo ou o cruzamento; ocupa vaga; e nasce no grau do degrau.
  AR7 O RAMO COM AS ARTES: cada ramo de arma cheio (a forquilha a) com as duas Artes dele dá até +40 pontos (a AR1 e a AR2 medem sem a Arte, e seguem com a meta de sempre).
  AR9 OS GANHOS DA MÃO SEGUEM A ARMA: trocada, perdida ou apanhada a arma no meio da luta, a Defesa, o fôlego, a iniciativa, a coragem e a Firmeza dos nós de arma são os da arma da mão;
      a luta em que ninguém troca sai igual, dado por dado.
  AR5 O GRAVADOR (num mundo de prova, cópia do save): o nó entra pelo evento "arvore", a habilidade nasce no grau do degrau, a forquilha recusada não muda nada, o estado fica inteiro.

Uso: python3 provas_arvore.py [N]       N = lutas por linha (padrão 2.000)"""
import contextlib, io, os, shutil, sys, tempfile
import luta
import tabelas as T
import tabelas_arvore as A
import arvore
from pessoas import padrao, veste

R = 2
FAM = dict(fio='espada', haste='lança', peso='martelo', tiro='arco')


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def build(arv, ramos, forq='a', selo=False, artes=False):
    """os nós e as habilidades (no grau do degrau) de quem enche estes ramos (com `artes`, também a pequena e a grande de cada um)"""
    nos, hb = [], {}
    a = A.ARVORES[arv]
    for ri in ramos:
        r = a['ramos'][ri]
        for d in (1, 2, 3, 4):
            ns = r['nos'][d]; n = ns[0] if (d != 2 or forq == 'a') else ns[1]
            nos.append(n['chave'])
            for e in n['ef']:
                if e[0] == 'hab': hb[e[1]] = max(hb.get(e[1], 0), arvore.grau_do(n['chave'], e[1]))
        for n in (r.get('artes') or {}).values() if artes else ():
            nos.append(n['chave']); hb[n['ef'][0][1]] = arvore.grau_do(n['chave'], n['ef'][0][1])
    if selo: nos.append(a['selo']['chave'])
    return nos, hb


def lado(nome, fam, nos=None, hb=None, cat=R, arm=R):
    e = arm if T.FAMILIAS[fam]['maos'] == 1 and not T.FAMILIAS[fam].get('distancia') else None
    p = padrao(nome, 50, **({'habilidades': dict(hb)} if hb else {}), **({'arvore': list(nos)} if nos else {}))
    return veste(p, arma=(fam, cat), armadura=('malha', arm), escudo=e)


def vence(fa, fb, n, seed):
    D0 = luta.D; luta.semente(seed); v = 0.0
    try:
        for _ in range(n):
            S = luta.nova(fa(), fb(), quieto=True, inicio='perto'); luta.corre(S)
            v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
    finally: luta.D = D0
    return v / max(1, n)


def pontos(fam, nos, hb, n, seed):
    com = lambda: [lado('com', fam, nos, hb)]; sem = lambda: [lado('sem', fam)]
    a = vence(com, sem, n // 2, seed); b = vence(sem, com, n - n // 2, seed + 7919)
    return 100 * (a + (1 - b)) / 2 - 50


def ok(c): return 'passa' if c else 'FALHA'


def ar1_ar3(N):
    out = []; seed = 4242
    for arv, fam in FAM.items():
        linhas = []
        for ri in range(3):
            for fq in 'ab':
                nos, hb = build(arv, [ri], fq); seed += 13
                v = pontos(fam, nos, hb, N, seed); linhas.append((A.ARVORES[arv]['ramos'][ri]['nome'] + f' ({fq})', v))
        bom = all(3 <= v <= 30 for _, v in linhas)
        out.append(f"  {ok(bom)}  AR1 {A.ARVORES[arv]['nome'].upper()} ({fam}): " + ' · '.join(f"{n} {v:+.1f}" for n, v in linhas))
        nos, hb = build(arv, [0, 1, 2], 'a', selo=True); seed += 13
        v = pontos(fam, nos, hb, N, seed)
        out.append(f"  {ok(v <= 40)}  AR2 {A.ARVORES[arv]['nome'].upper()} CHEIA (a forquilha a, e o selo): {v:+.1f} (até +40)")
        seed += 13
        com = lambda: [lado('arvore', fam, nos, hb)]; acima = lambda: [lado('arma', fam, cat=R + 1)]
        n3 = max(N, 8000) if N >= 1000 else N      # (a Haste fica a pouco mais de 1 ponto da meta: com 1.000 lutas o erro é de 1,6, e a linha caía por acaso)
        a = vence(acima, com, n3 // 2, seed); b = vence(com, acima, n3 - n3 // 2, seed + 7919); w = 100 * (a + (1 - b)) / 2
        out.append(f"  {ok(w >= 55)}  AR3 O ITEM DECIDE ({fam}): a arma uma acima, sem árvore, contra a árvore cheia: vence {w:.1f}% (55% ou mais; {n3} lutas)")
    return out


def ar4():
    L = []; erros = []
    p = dict(nome='Prova', nivel=12, estado='vivo', maestria={'forja': 4, 'martelo': 2}, arvore=[], habilidades={})
    def tenta(k, espera_ok):
        r = arvore.recusa(p, k)
        if (r is None) != espera_ok: erros.append(f"{k}: {'recusou: ' + r if r else 'aceitou'}")
        elif r is None:
            p['arvore'].append(k)
            for e in arvore.NOS[k]['ef']:
                if e[0] == 'hab': p['habilidades'][e[1]] = dict(grau=arvore.grau_do(k, e[1]), origem='arvore')
    tenta('forja_dura', False)            # o II sem o I
    tenta('forja_olho', True); tenta('forja_dura', True)
    tenta('forja_leve', False)            # a forquilha fechou
    tenta('forja_nucleo', False)          # o IV sem o III
    tenta('forja_reparo', True)           # o III (mão 4 = Treinado)
    tenta('forja_nucleo', False)          # o IV pede a mão de Mestre (6)
    tenta('forja_selo', False)            # o selo pede o IV em dois ramos
    tenta('x_forja_peso', False)          # o cruzamento pede o II no Peso
    tenta('peso_batida', True); tenta('peso_larga', True)
    P = arvore.pontos(p)
    if P['arvores']['forja'] != (4, 6): erros.append(f"os pontos da forja: {P['arvores']['forja']} (esperado: 4 da mão, 6 gastos)")
    if P['livres'] != (arvore.A.livres_do_nivel(12), 2 + 1): erros.append(f"os livres: {P['livres']} (esperado: {arvore.A.livres_do_nivel(12)} do nível 12 (as faixas do turno 49), 3 gastos: a forja passou 2 da mão; o peso, 3 de 4 da mão (2), 1 a mais)")
    tenta('x_forja_peso', True)
    # as vagas: nível 12 = 5 vagas; a Mão de Reparo ocupa 1
    p['habilidades'].update({f'h{i}': {} for i in range(4)})
    p['habilidades'] = {k: v for k, v in p['habilidades'].items() if not k.startswith('h')} | {k: dict(grau=0) for k in ('sanha', 'riposta', 'teima', 'brado')}
    tenta('forja_tempera', False)         # 5 de 5 vagas: a Têmpera Certa não cabe
    # nenhum nó morto: o prumo no teto vira cheio
    q = dict(nome='Q', nivel=30, estado='vivo', maestria={'forja': 8}, arvore=['forja_olho', 'forja_leve'])
    pr, sobra = arvore.prumo(q, 'forja', 5, 5)
    if (pr, sobra) != (5, 2): erros.append(f"o prumo no teto: {(pr, sobra)} (esperado: 5 e 2 cheios)")
    # (o jogador de guerra) a árvore marca com ▸ o que a compra aceita agora, e só isso
    import re
    for quem in (p, q, dict(q, nivel=60, maestria={'forja': 8, 'espada': 4})):
        m = {c: s for arv in A.ARVORES for s, c in re.findall(r'^\s+([■▸✗□]) .*?\[(\w+), ', arvore.ver_arvore(quem, arv), re.M)}; mau = [c for c, s in m.items() if (s == '▸') != (arvore.recusa(quem, c) is None)]
        if mau or len(m) < 100 or quem.get('nivel') == 60 and '▸' not in m.values(): erros.append(f'a marca ▸ de {quem["nome"]}, nível {quem["nivel"]}: {len(m)} nós lidos, {mau[:4]} fora do que a compra diz')
    L.append(f"  {ok(not erros)}  AR4 AS REGRAS DA COMPRA: " + ('a forquilha, o degrau, a mão, os pontos, o selo, o cruzamento, as vagas e o prumo que vira cheio, como escrito' if not erros else '; '.join(erros)))
    return L


def ar6():
    """AR6 AS ARTES NA ÁRVORE: os nós e as regras da compra deles"""
    import tabelas_habilidades as H
    erros = []; nos = {k: n for k, n in arvore.NOS.items() if n.get('arte')}
    H = __import__('types').SimpleNamespace(ARTES={k: H.ARTES[k] for k in H.ARTES_DE_ANTES}, HABILIDADES=H.HABILIDADES); nos = {k: n for k, n in nos.items() if n['ef'][0][1] in H.ARTES}      # (a equipe, novas) aqui, as 24 das árvores de arma; as técnicas novas têm a prova delas (AR8)
    if len(nos) != 24 or {n['ef'][0][1] for n in nos.values()} != set(H.ARTES): erros.append(f'{len(nos)} nós de Arte (esperado: as 24 da tabela)')
    for arv in FAM:
        for ri, r in enumerate(A.ARVORES[arv]['ramos']):
            a = r.get('artes') or {}
            a = {d: n for d, n in a.items() if n['ef'][0][1] in H.ARTES}      # (a equipe, novas) o degrau III é o da técnica da arma pobre (AR8)
            if {d: H.ARTES[n['ef'][0][1]]['porte'] for d, n in a.items()} != {2: 'pequena', 4: 'grande'}: erros.append(f"{r['nome']}: {a}")
    p = dict(nome='Prova', nivel=60, estado='vivo', maestria={'espada': 6}, arvore=[], habilidades={})
    def tenta(k, espera_ok):
        r = arvore.recusa(p, k)
        if (r is None) != espera_ok: erros.append(f"{k}: {'recusou: ' + r if r else 'aceitou'}")
        elif r is None:
            p['arvore'].append(k)
            for e in arvore.NOS[k]['ef']:
                if e[0] == 'hab': p['habilidades'][e[1]] = dict(grau=arvore.grau_do(k, e[1]), origem='arvore')
    um, dois, tres, quatro = (A.ARVORES['fio']['ramos'][0]['nos'][d] for d in (1, 2, 3, 4))
    tenta('arte_corte_brasa', False)                        # a Arte do II sem o I
    tenta(um[0]['chave'], True); tenta('arte_corte_brasa', True)
    tenta(tres[0]['chave'], False)                          # a Arte não é o degrau: o III ainda pede o II
    tenta(dois[0]['chave'], True)                           # nem fechou a forquilha
    tenta(dois[1]['chave'], False); tenta('arte_lamina_vento', False)      # a grande sem o III
    tenta(tres[0]['chave'], True); tenta('arte_lamina_vento', True); tenta(quatro[0]['chave'], True)      # a grande não gasta o IV do ramo
    g = {k: h['grau'] for k, h in p['habilidades'].items() if k in H.ARTES}
    if g != dict(corte_brasa=A.GRAU_DO_DEGRAU[2], lamina_vento=A.GRAU_DO_DEGRAU[4]): erros.append(f'nasceram em {g}')
    q = dict(p, arvore=['fio_corte'], habilidades={k: dict(grau=0, origem='licao') for k in list(H.HABILIDADES)[:arvore.vagas(p)]})
    if arvore.recusa(q, 'arte_corte_brasa') is None: erros.append('a Arte entrou sem vaga')
    return [f"  {ok(not erros)}  AR6 AS ARTES NA ÁRVORE: " + ('24 nós (a pequena no II, a grande no IV); o degrau, a mão, os pontos e a vaga pedidos; não fecham a forquilha nem contam como degrau; nascem no grau do degrau' if not erros else '; '.join(erros))]


def ar7(N):
    """AR7 O RAMO COM AS ARTES (até +40), e a árvore cheia com as seis (contada, não julgada: ninguém tem as vagas e a Mana para todas valerem)"""
    out = []; seed = 9191
    for arv, fam in FAM.items():
        linhas = []; ini = 200 * (.25 / N) ** .5             # a folga: dois desvios de N lutas
        for ri in range(3):
            nos, hb = build(arv, [ri], 'a', artes=True); seed += 13; linhas.append((A.ARVORES[arv]['ramos'][ri]['nome'], pontos(fam, nos, hb, N, seed)))
        nos, hb = build(arv, [0, 1, 2], 'a', selo=True, artes=True); seed += 13; v = pontos(fam, nos, hb, N, seed)
        out.append(f"  {ok(all(x <= 40 + ini for _, x in linhas))}  AR7 {A.ARVORES[arv]['nome'].upper()} ({fam}), o ramo cheio com as duas Artes dele (até +40): " + ' · '.join(f"{n} {x:+.1f}" for n, x in linhas) + f" (a árvore cheia, com as seis: {v:+.1f})")
    return out


def ar8():
    """AR8 AS TÉCNICAS NOVAS NA ÁRVORE (a equipe, novas): treze nós no degrau II dos ofícios e das tradições, quatro no III das árvores de arma; a compra pede o mesmo que a Arte pede; as das mãos nuas, sem nó"""
    import tabelas_habilidades as H, tabelas_novas as TN
    erros = []; nos = {n['ef'][0][1]: (k, n) for k, n in arvore.NOS.items() if n.get('arte') and n['ef'][0][1] in TN.ARTES_NOVAS}
    onde = {n['ef'][0][1]: (arv, ri, d) for arv, a in A.ARVORES.items() for ri, r in enumerate(a['ramos']) for d, n in (r.get('artes') or {}).items()}
    for k, h in TN.ARTES_NOVAS.items():
        if onde.get(k) != ((h['arvore'], h['ramo'], h['degrau']) if h['arvore'] else None): erros.append(f"{k} mora em {onde.get(k)}")
    if len(nos) != 17 or sorted(TN.ARTES_NOVAS[k]['degrau'] for k in nos) != [2] * 13 + [3] * 4: erros.append(f'{len(nos)} nós novos (esperado: 13 no II e 4 no III)')
    if any(k.startswith('arte_') and k[5:] in TN.GESTOS for k in arvore.NOS): erros.append('um gesto virou nó')
    for k, (no, n) in sorted(nos.items()):                  # cada um se compra pela árvore: sem o degrau de baixo, não; com ele, sim, e nasce no grau do degrau
        h = TN.ARTES_NOVAS[k]; fam = {'fio': 'adaga', 'peso': 'martelo', 'tiro': 'arco'}.get(h['arvore'], h['arvore'])
        p = dict(nome='Prova', nivel=60, estado='vivo', maestria={fam: 6}, arvore=[], habilidades={}); r = A.ARVORES[h['arvore']]['ramos'][h['ramo']]
        if arvore.recusa(p, no) is None: erros.append(f'{no}: entrou sem o degrau de baixo')
        for d in range(1, h['degrau']): p['arvore'].append(r['nos'][d][0]['chave'])
        x = arvore.recusa(p, no)
        if x: erros.append(f'{no}: recusou: {x}')
        if arvore.grau_do(no, k) != A.GRAU_DO_DEGRAU[h['degrau']]: erros.append(f'{no}: nasce no grau {arvore.grau_do(no, k)}')
    return [f"  {ok(not erros)}  AR8 AS TÉCNICAS NOVAS NA ÁRVORE: " + ('17 nós (treze no degrau II dos ofícios e das tradições, quatro no III das árvores de arma), cada um comprado com o degrau de baixo e recusado sem ele, no grau do degrau; as das mãos nuas e os gestos, sem nó' if not erros else '; '.join(erros))]


def ar9(n):
    """AR9 OS GANHOS DA MÃO SEGUEM A ARMA: a Defesa, o fôlego, a iniciativa, a coragem e a Firmeza dos nós de arma valem com a arma da família na mão, também depois de trocar de arma no meio da luta;
    e a luta em que ninguém troca (nem perde a arma, nem saca a segunda de perto) sai igual à de antes, dado por dado"""
    import unica_luta
    R_ = {}; nos = build('fio', [0, 1, 2], 'a', selo=True)[0] + [x for r in (0, 1, 2) for x in build('haste', [r], 'b')[0]]; QS = arvore.DA_MAO
    def abre(primeira, segunda):
        fam = {'espada': ('espada', R), 'lança': ('lança', R)}; p = padrao('Troca', 50, arvore=list(nos)); p = veste(p, arma=fam[primeira], arma2=fam.get(segunda), armadura=('malha', R), escudo=None)
        S = luta.nova([p], [lado('outro', 'espada')], quieto=True, inicio='longe'); return S, S['L'][0]
    def tem(S, f): luta.segue_mao(S, f); return [round(f['def_fixa'] + luta.da_mao(S, f, 'defesa'), 2), f['folmax'], f['ini_mod'] + luta.da_mao(S, f, 'ini'), f.get('coragem', 0) + luta.da_mao(S, f, 'coragem'), round(f['firmeza0'] + luta.da_mao(S, f, 'firmeza'), 2)]
    so = {w: tem(*abre(w, None)) for w in ('espada', 'lança')}; conta = {fam: [arvore.mod(dict(arvore=nos), g, fam) for g in QS] for fam in so}
    R_[f"com a espada, os nós do Fio ({conta['espada']}); com a lança, os da Haste ({conta['lança']})"] = conta['espada'] != conta['lança'] and all(sum(v) > 0 for v in conta.values())
    for a, b in (('espada', 'lança'), ('lança', 'espada')):
        S, f = abre(a, b); antes = tem(S, f); f['fol'] = f['folmax']; d = luta.defesa_de(S, f) - luta.guarda_de(S, f)[0]; unica_luta._troca_arma(S, f); la = tem(S, f); cabe = f['fol'] <= f['folmax']; d2 = luta.defesa_de(S, f) - luta.guarda_de(S, f)[0]
        unica_luta._troca_arma(S, f); R_[f'de {a} para {b} e de volta: os números são os da arma da mão'] = antes == so[a] and la == so[b] and tem(S, f) == so[a] and cabe and round(d2 - d, 2) == conta[b][0] - conta[a][0]
    S, f = abre('espada', None); f['sem_arma'] = True; caiu = tem(S, f); f['sem_arma'] = False
    R_['a arma no chão leva os ganhos dela, e apanhada os traz'] = [round(x - y, 2) for x, y in zip(so['espada'], caiu)] == conta['espada'] and tem(S, f) == so['espada']
    da_, segue_, de_ = luta.da_mao, luta.segue_mao, luta.arma_de; iguais = parados = trocaram = outros = 0
    def corre(seed, fa, fb, liga):
        D0 = luta.D; luta.semente(seed); troca = []
        def olha(S, f): w = de_(S, f); troca.append(1) if not f.get('bicho') and w is not f['arma'] else None; return w
        luta.arma_de = olha
        if not liga: luta.da_mao, luta.segue_mao = lambda S, f, q: 0, lambda S, f: None
        try: S = luta.nova(fa(), fb(), inicio='perto', quieto=True); S['quieto'] = False; luta.corre(S); return '\n'.join(S['log']), bool(troca)
        finally: luta.D = D0; luta.da_mao, luta.segue_mao, luta.arma_de = da_, segue_, de_
    for arv, fam in FAM.items():
        ns, hb = build(arv, [0, 1, 2], 'a', selo=True); perto = 'espada' if fam == 'arco' else 'arco'
        for i in range(n):
            fa = lambda: [lado('com', fam, ns, hb)]; fb = lambda: [lado('sem', perto if i % 2 else fam)]; a, t = corre(7000 + i, fa, fb, True); b, _ = corre(7000 + i, fa, fb, False)
            if not t: parados += 1; iguais += a == b
            else: trocaram += 1; outros += a != b
    R_[f'{iguais} de {parados} lutas sem troca iguais, dado por dado'] = parados >= n and iguais == parados; R_[f'das {trocaram} em que a arma da mão mudou, {outros} saem outras'] = outros > 0
    mau = [k for k, v in R_.items() if not v]
    return [f"  {ok(not mau)}  AR9 OS GANHOS DA MÃO SEGUEM A ARMA: " + ('; '.join(R_) if not mau else 'ERRADO: ' + '; '.join(mau))]


def ar5():
    import estado
    tmp = tempfile.mkdtemp(prefix='arvore_'); erros = []
    try:
        shutil.copytree(estado.pasta(), os.path.join(tmp, 'mundo'), ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl'))
        open(os.path.join(tmp, 'mundo', 'eventos.jsonl'), 'w').close()
        os.environ['MOTOR10_MUNDO'] = os.path.join(tmp, 'mundo')
        E = estado.carrega()
        pid = next(k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and not q.get('bicho') and (q.get('maestria') or {}).get('espada', 0) >= 4 and q.get('nivel', 0) >= 20)
        p = E['gente'][pid]; hb0 = dict(p.get('habilidades') or {})
        ks = ['fio_corte', 'fio_gume']
        for k in ks:
            r = arvore.recusa(E['gente'][pid], k)
            if r: erros.append(f'{k}: {r}'); continue
            quieto(estado.aplica, E, 'arvore', arvore.efeitos_poe(E, pid, k), quem=[pid], texto='prova'); estado.grava(E)
        E = estado.carrega(); p = E['gente'][pid]
        if p.get('arvore') != ks: erros.append(f"os nós gravados: {p.get('arvore')}")
        g = (p.get('habilidades') or {}).get('corte_fundo', {})
        if g.get('grau', -1) < 1 or g.get('origem') != 'arvore': erros.append(f"o Corte Fundo: {g}")
        try:
            quieto(estado.aplica, E, 'arvore', [['pessoa', pid, 'arvore', 'poe', 'fio_riposta']], quem=[pid], texto='prova')
            erros.append('a forquilha fechada foi aceita')
        except SystemExit: pass
        E = estado.carrega()
        if E['gente'][pid].get('arvore') != ks: erros.append('a recusa mudou o estado')
        v = estado.valida(E) if hasattr(estado, 'valida') else []
        if v: erros.append(f'o estado: {v[:3]}')
    finally:
        os.environ.pop('MOTOR10_MUNDO', None); shutil.rmtree(tmp, ignore_errors=True)
    return [f"  {ok(not erros)}  AR5 O GRAVADOR (um mundo de prova): " + ('o nó entra pelo evento, a habilidade nasce no grau do degrau, a forquilha fechada recusa sem mudar nada, o estado inteiro' if not erros else '; '.join(map(str, erros)))]


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 2000
    so = next((a.split('=', 1)[1].split(',') for a in sys.argv[1:] if a.startswith('so=')), None)
    print(f"O BANCO DA BUILD ({N} lutas por linha)")
    if not so or 'AR4' in so:
        for l in ar4(): print(l)
    if not so or 'AR5' in so:
        for l in ar5(): print(l)
    if not so or 'AR6' in so:
        for l in ar6(): print(l)
    if not so or 'AR8' in so:                               # (a equipe, novas)
        for l in ar8(): print(l)
    if not so or 'AR9' in so:                               # (as pequenas coisas) a troca de arma no meio da luta
        for l in ar9(max(10, min(60, N // 20))): print(l, flush=True)
    if not so or 'AR1' in so:
        for l in ar1_ar3(N): print(l, flush=True)
    if not so or 'AR7' in so:
        for l in ar7(N): print(l, flush=True)
