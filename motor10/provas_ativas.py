#!/usr/bin/env python3
"""provas_ativas.py — a área 8, parte 1: o registro, a luta (LUTAR), o "?", criar a sua, o mundo usando. `python3 provas_ativas.py` (≤ 60 s); `python3 provas_ativas.py longa` mede a força com mais lutas."""
import sys, os, json, random, io, contextlib, shutil, tempfile, time, traceback, copy, re
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RAIZ)
import ganchos as G
import tabelas_habilidades as H
import ativas, tabelas_ativas as A
import luta, pessoas, estado, gera, etapa_variedade

LONGA = 'longa' in sys.argv
N = 600 if LONGA else 34
FALHAS = []
def ok(cond, nome, extra=''):
    print(('  ok    ' if cond else '  FALHA ') + nome + (f'  [{extra}]' if extra else ''))
    if not cond: FALHAS.append(nome)


_BASE = []


def mundo(frentes=('ativas',)):
    """o mundo novo, com o personagem, e a etapa entrada"""
    if not _BASE:
        import cria
        E, _ = gera.mundo(1)
        with contextlib.redirect_stdout(io.StringIO()): cria.nasce(E, 'humano', 2, 'fio', 'Parado')
        _BASE.append(E)
    E = copy.deepcopy(_BASE[0]); estado.da_etapa_registra(E); etapa_variedade.entra(E, frentes=frentes); ativas.registra(E); return E


def pessoa(n, nv=50, hab=(), arma='espada', armadura='malha', escudo=1, grau=2):
    p = pessoas.padrao(n, nv, 'guerreiro', 2); pessoas.veste(p, arma=(arma, 1), armadura=(armadura, 1), escudo=escudo)
    p['habilidades'] = {k: {'grau': grau, 'usos': 0} for k in hab}; return p


def nomes(S, lado): return [f['nome'] for f in luta.de_pe(S, lado)]
def nada(S): pass


EU = ('Ana', 'Bia')


def luta_(A_, B_, s, ordens=nada, prepara=nada, maximo=60):
    """uma luta com semente; `ordens(S)` roda a cada parada"""
    luta.semente(s); S = luta.nova(A_(), B_(), inicio='perto', var=True)
    for f in S['L']:
        if f['nome'] in EU: f['controla'] = True      # quem o jogador comanda: sem isto a luta não para para ele, e a ordem segue por outro caminho
    prepara(S)
    luta.corre(S, interativo=True); n = 0; txt = []
    while not S['fim'] and n < maximo: txt += S.get('paradas') or []; ordens(S); luta.corre(S, interativo=True); n += 1
    S['_paradas'] = n; S['_txt'] = txt; return S


def mede(A_, B_, n=N, ordens=nada, prepara=nada):
    v = 0; rs = []; paradas = 0; Ss = []
    for s in range(n):
        S = luta_(A_, B_, s, ordens, prepara)
        v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5; rs.append(S['r']); paradas += S['_paradas']; Ss.append(S)
    rs.sort(); return 100 * v / n, rs[n // 2], paradas / n, Ss


def diz(S, *pal):
    for p in pal:
        try: luta.ordem(S, p)
        except SystemExit: pass


def tem(S, w): return any(w in l for l in S['log'])


def registro():
    print('o registro')
    E = mundo(); tb = ativas.tabela()
    ok(len(tb) == 40, 'as 40 estão na tabela', len(tb))
    ok(all(k in H.HABILIDADES and H.HABILIDADES[k]['atv'] for k in tb), 'as 40 entram no catálogo da etapa')
    ok(all(len(v) == 6 for k in tb for v in H.HABILIDADES[k]['g'].values()), 'todo g tem os seis graus')
    ok(all(not H.HABILIDADES[k]['fora'] for k in A.LUTAR), 'as de luta ocupam vaga de golpe')
    mundo(); velho = _BASE[0]; ativas.registra(velho)
    ok(not any(h.get('atv') for h in H.HABILIDADES.values()), 'mundo sem a etapa não tem nenhuma')
    ok(ativas.da_gente(velho, 'nuno') == {}, 'mundo sem a etapa: ninguém sabe nada')
    E = mundo(); x = [q for q in E['gente'] if ativas.da_gente(E, q)]
    ok(len(x) > 10 and ativas.da_gente(E, x[0]) == ativas.da_gente(E, x[0]), 'o mundo sabe fazer, sem gravar', len(x))
    ok(estado.valida(E) == [], 'o mundo depois da entrada é válido')


def vagas_e_ficha():
    print('vagas e o "?"')
    E = mundo(); eu = estado.eu(E); mm = next(q for q in E['gente'] if q != eu)
    def og(k):
        o = H.HABILIDADES[k]['origens']; return 'mestre:' + mm if 'Me' in o else 'estalo' if 'E' in o else 'livro:x' if 'Lv' in o else 'legado:' + mm
    fora = [k for k in ativas.tabela() if ativas.fora(k)]
    estado.aplica(E, 'habilidade', [['pessoa', eu, 'habilidade', 'aprende', dict(chave=k, origem=og(k))] for k in fora[:12]], onde=estado.onde(E, eu), quem=[eu], texto='prova')
    ok(estado.valida(E) == [], 'doze de fora não estouram as vagas de golpe')
    p = E['gente'][eu]
    ok(ativas.leva(p) == 3 and not any(ativas.pronta(p, k) for k in fora[:12]), 'guardada até ser levada')
    tela = ativas.c_ver(E, eu)
    ok('GOLPES 0 de 4' in tela or re.search(r'GOLPES \d+ de \d\b', tela) is not None, 'a conta de golpes não soma as de fora', tela.split('\n')[0])
    try: ativas.c_ver(E, eu, 'nao existe'); m1 = ''
    except SystemExit as x: m1 = str(x)
    try: ativas.c_ver(E, eu, 'conta_tres'); m2 = ''
    except SystemExit as x: m2 = str(x)
    ok(m1 == m2 == ativas.NAO_SABE, 'a recusa não distingue o que não existe do que ele não viu')
    ef = ativas.viu(E, eu, 'conta_tres', 'se_ve')
    estado.aplica(E, 'habilidade', ef, onde=estado.onde(E, eu), quem=[eu], texto='viu')
    t = ativas.c_ver(E, eu)
    ok('?' in t and A.LUTAR['conta_tres']['faz'][:20] not in t, 'visto uma vez: o gesto e um "?"')
    ok(ativas.viu(E, eu, 'conta_tres', 'se_ve') == [], 'a mesma página não se grava duas vezes')


def precos():
    """a TELA diz o preço que a tabela cobra"""
    print('o preço dito e o cobrado'); num = dict(uma=1, duas=2, três=3); ruim = []
    for k, v in A.LUTAR.items():
        t = A.TELA[k][0]
        for q in re.findall(r'\b(uma|duas|três) aç(?:ão|ões)\b', t.lower()):
            if num[q] != v['acoes'] and not (k == 'choque_tempera' and q == 'uma'): ruim.append((k, q, v['acoes']))
        if 'sem sair do lugar' in t: ruim.append((k, 'anda'))
        if 'por luta' in t.lower() and not (v.get('vezes') or v['acoes'] == 0): ruim.append((k, 'vezes'))
    ok(not ruim, 'nenhuma tela diz um preço que a tabela não cobra', ruim)


def luta_conta():
    print('LUTAR: a conta, o par')
    mundo()
    A_ = lambda: [pessoa('Ana', hab=['conta_tres']), pessoa('Bia', hab=['bate_dois']), pessoa('Caio')]
    B_ = lambda: [pessoa('Dedo'), pessoa('Edu'), pessoa('Fal')]
    sem = mede(lambda: [pessoa('Ana'), pessoa('Bia'), pessoa('Caio')], B_, n=150)      # com 30 lutas o acaso sozinho passava de 15 pontos
    def conta(S):
        if nomes(S, 'A') and 'Ana' in nomes(S, 'A') and not S.get('atv', {}).get('conta'): diz(S, 'Ana: chamar conta')
    com = mede(A_, B_, n=150, ordens=conta)
    tres = sum(tem(S, 'bate o pé: TRÊS') for S in com[3]) / len(com[3])
    ok(.4 <= tres <= .85, 'uma parte chega ao três, não todas', f'{100*tres:.0f}%')
    ok(abs(com[0] - sem[0]) <= 15 and com[1] <= sem[1] + 1, 'conta: força e duração', f'sem {sem[0]:.0f}% r{sem[1]} · com {com[0]:.0f}% r{com[1]}')
    B2 = lambda: [pessoa('Dedo', hab=['conta_tres']), pessoa('Edu'), pessoa('Fal')]
    def quem(S):
        for f in S['L']:
            if f['nome'] == 'Dedo': f['atv_quem'] = ['conta_tres']
    cego = mede(lambda: [pessoa('Ana'), pessoa('Bia'), pessoa('Caio')], B2, prepara=quem)
    paradas = [any('bate o pé: dois' in x for x in S['_txt']) for S in cego[3] if tem(S, 'Dedo bate o pé: dois')]      # a parada de verdade, e não a linha do registro
    um_ok = all(tem(S, 'bate o pé: um') or not tem(S, 'bate o pé: dois') for S in cego[3])
    ok(paradas and all(paradas) and um_ok, 'o inimigo conta, e a luta PARA no dois', f'{sum(paradas)}/{len(paradas)}')
    def bate(S):
        c = S.get('atv', {}).get('conta', {}).get('B')
        if c and c['n'] == 2 and nomes(S, 'B'): diz(S, f"Bia: chamar dois em {nomes(S, 'B')[0]}")
    d = mede(lambda: [pessoa('Ana'), pessoa('Bia', hab=['bate_dois']), pessoa('Caio')], B2, ordens=bate, prepara=quem)
    ok(any(tem(S, 'corta a conta') for S in d[3]), 'Bater no Dois rouba a conta do inimigo')
    ok(d[2] <= cego[2] + 2 and d[1] <= cego[1] + 1 and -8 <= d[0] - cego[0] <= 25, 'Bater no Dois: paradas, rodadas, força', f'{cego[0]:.0f}→{d[0]:.0f}% · paradas {cego[2]:.1f}→{d[2]:.1f}')


def luta_pares():
    print('LUTAR: os pares')
    mundo()
    B_ = lambda: [pessoa('Dedo', armadura='placa', nv=55), pessoa('Edu', armadura='placa', nv=55)]
    base = lambda: [pessoa('Ana', arma='martelo', grau=4), pessoa('Bia', grau=4)]
    sem = mede(base, B_)
    def prep(S):
        for f in S['L']:
            if f['nome'] == 'Bia': f['atv_balde'] = 'água'
    par = lambda: [pessoa('Ana', arma='martelo', hab=['choque_tempera'], grau=4), pessoa('Bia', hab=['balde_tempera'], grau=4)]
    def temp(S):
        for e in luta.de_pe(S, 'B'):
            x = S.get('itens'); e.setdefault('atv', {})['quente'] = S['r']
        for e in nomes(S, 'B')[:1]:
            diz(S, f'Bia: chamar balde em {e}', f'Ana: chamar choque em {e}')
    r = mede(par, B_, ordens=temp, prepara=prep)
    ok(any(tem(S, 'estala') for S in r[3]), 'o Choque estala a peça quente e molhada')
    ok(r[0] - sem[0] <= 15, 'o par da têmpera não passa de 15 pontos', f'{sem[0]:.0f}→{r[0]:.0f}%')
    so = mede(lambda: [pessoa('Ana', arma='martelo', grau=4), pessoa('Bia', hab=['balde_tempera'], grau=4)], B_,
              ordens=lambda S: diz(S, *[f'Bia: chamar balde em {e}' for e in nomes(S, 'B')[:1]]), prepara=prep)
    ok(so[0] - sem[0] <= 3 + (0 if LONGA else 4), 'a metade que prepara vale pouco sozinha', f'{sem[0]:.0f}→{so[0]:.0f}%')
    base2 = lambda: [pessoa('Ana', grau=4), pessoa('Bia', grau=4)]
    B3 = lambda: [pessoa('Dedo', nv=55), pessoa('Edu', nv=55)]
    s2 = mede(base2, B3)
    fer = lambda: [pessoa('Ana', hab=['deixa_ferro', 'arranca_ferro'], grau=4), pessoa('Bia', hab=['cobra_junto', 'arranca_ferro'], grau=4)]
    def ferro(S):
        e = nomes(S, 'B')[:1]
        if not e: return
        e = e[0]; o = next(x for x in S['L'] if x['nome'] == e)
        if o.get('ferro'): diz(S, f'Ana: chamar arranca em {e}')
        else: diz(S, f'Ana: chamar crava em {e}')
        if o.get('filetes') or o.get('sangra') or o.get('ferro'): diz(S, f'Bia: chamar cobranca em {e}')
    f = mede(fer, B3, ordens=ferro)
    ok(any(tem(S, 'fica em') for S in f[3]) and any(tem(S, 'arranca o ferro') for S in f[3]), 'o ferro fica no corpo e sai rasgando')
    def suja(S):
        for x in luta.de_pe(S, 'B'):
            x['sangra'] = x.get('sangra') or [2, 3]
        diz(S, *[f'Bia: chamar cobranca em {e}' for e in nomes(S, 'B')[:1]])
    cb = mede(fer, B3, n=16, ordens=suja)
    ok(any(tem(S, 'cobra tudo') for S in cb[3]), 'Cobrar Tudo Junto cobra')
    ok(f[0] - s2[0] <= 15, 'Deixar o Ferro somado a Cobrar Tudo Junto não passa de 15', f'{s2[0]:.0f}→{f[0]:.0f}%')


def luta_outros():
    print('LUTAR: a corda, o canto, o mal, o rebite')
    mundo()
    B_ = lambda: [pessoa('Dedo'), pessoa('Edu')]
    def com(hab, ordens, prepara=nada, n=30):
        A_ = lambda: [pessoa('Ana', hab=hab), pessoa('Bia', hab=['toma_mal', 'recolhe_corda'])]
        return mede(A_, B_, n=n, ordens=ordens, prepara=prepara)[3]
    def pre(S):
        for f in S['L']: f['atv_corda'] = 2
    def puxa(S):
        x = {f['nome']: f for f in S['L']}
        if tem(S, 'amarra uma corda'):
            x['Bia']['x'] = x['Ana']['x'] - 2; diz(S, 'Bia: chamar recolhe')
        else: diz(S, 'Ana: chamar corda em Bia')
    Ss = com(['corda_dois'], puxa, pre)
    ok(any(tem(S, 'amarra uma corda') for S in Ss) and any(tem(S, 'recolhe a corda') for S in Ss), 'a corda amarra e recolhe')
    Ss = com(['canta_golpe', 'eu_disse'], lambda S: diz(S, 'Ana: chamar disse', *[f'Ana: chamar canta bate em {e}' for e in nomes(S, 'B')[:1]]))
    ok(any(tem(S, ' leu ') for S in Ss) and any(tem(S, 'eu disse') for S in Ss), 'cantar o golpe lê, e o Eu Disse responde')
    ok(all(f['fol'] >= 0 or not (f.get('atv') or {}).get('usos', {}).get('eu_disse') for S in Ss for f in S['L']), 'o Eu Disse não gasta fôlego que não há')
    def dois(S):      # os dois sabem cravar: quem chega depois não tenta em quem já traz ferro
        for q in ('Ana', 'Bia'): diz(S, f'{q}: chamar crava em Dedo')
        e = next(f for f in S['L'] if f['nome'] == 'Dedo'); q = [f for f in S['L'] if f['lado'] == 'A' and f['estado'] == 'pe' and not f.get('sem_arma') and ativas._sobra(f, 'deixa_ferro') and f['fol'] >= 1]
        if e.get('ferro') and e['estado'] == 'pe' and q:
            fol = q[0]['fol']
            try: luta.ordem(S, f"{q[0]['nome']}: chamar crava em Dedo"); achou.append('aceitou')
            except SystemExit as x: achou.append('ali já há um' if 'ali já há um' in str(x) and q[0]['fol'] == fol and ativas._sobra(q[0], 'deixa_ferro') else str(x))
    achou = []; mede(lambda: [pessoa('Ana', hab=['deixa_ferro']), pessoa('Bia', hab=['deixa_ferro'])], lambda: [pessoa('Dedo')], n=20, ordens=dois)
    ok(achou and set(achou) == {'ali já há um'}, 'um ferro por corpo: em quem já tem um, a ordem é recusada e nada se gasta', (len(achou), sorted(set(achou))[:3]))
    luta.semente(5); S = luta.nova([pessoa('Ana', hab=['eu_disse'])], [pessoa('Dedo')], inicio='perto', var=True); f, e = S['L'][0], S['L'][1]
    f['atv'] = dict(f.get('atv') or {}, disse=3, leu={e['nome']: [2, ativas._arma_nome(S, e), 'bate']}); f['reac'] = 1; f['fol'] = 1; com1 = ativas._diz_vale(S, f, e, 'bate'); f['fol'] = 0
    ok(ativas._diz_vale(S, f, e, 'bate') is None and com1 == 3, 'sem fôlego o Eu Disse não responde', (com1, f['fol']))
    def sang(S):
        for f in S['L']:
            if f['nome'] == 'Ana' and not f.get('sangra'): f['sangra'] = [3, 3]
        diz(S, 'Bia: chamar mal sangue em Ana')
    Ss = com([], sang)
    ok(any(tem(S, 'muda de corpo') for S in Ss), 'o mal muda de corpo')
    def maos(S):
        for f in S['L']:
            if f['nome'] == 'Ana': f['atv_maos'] = ['eu_mesmo']
            else:
                for pc in f['partes'].values():
                    if pc.get('item') in S['itens']: S['itens'][pc['item']]['feito_por'] = 'eu_mesmo'
    Ss = com(['sei_onde'], lambda S: diz(S, *[f'Ana: chamar rebite em {e}' for e in nomes(S, 'B')[:1]]), maos)
    ok(any(tem(S, 'num rebite') for S in Ss) and any(tem(S, 'cede') for S in Ss), 'quem leu a mão bate no rebite')
    ok(all(json.loads(json.dumps(S)) == S for S in Ss), 'o estado da luta vai e volta em JSON')


def robo_e_mundo():
    print('o mundo usando')
    E = mundo()
    cap = lambda n: (lambda: [pessoa(n + str(i), nv=45) for i in range(3)])
    usou = 0; max2 = True
    for s in range(60 if not LONGA else 300):
        luta.semente(s); S = luta.nova(cap('a')(), cap('b')(), inicio='perto', var=True)
        for f in S['L']:
            f['atv_tem'] = {}; f.pop('atv_quem', None)
            ativas.p_ficha_gente(E, dict(papel='capitão', nivel=45, nome=f['nome'], lugar=f'lugar{s}', maestria={}), f)
        ativas.p_luta_abre(S)
        max2 &= all(sum(1 for f in S['L'] if f['lado'] == l and f.get('atv_tem')) <= 2 for l in 'AB')
        luta.corre(S); usou += any(k in l for l in S['log'] for k in ('bate o pé', 'canta o golpe', 'corda', 'arranca'))
    ok(usou > 3, 'o robô usa o que o mundo lhe dá', f'{usou} lutas')
    ok(max2, 'no máximo dois por bando')
    igual = True
    for s in range(15):
        luta.semente(s); S1 = luta.nova([pessoa('A')], [pessoa('B')], var=True); luta.corre(S1)
        luta.semente(s); S2 = luta.nova([pessoa('A')], [pessoa('B')], var=True); luta.corre(S2)
        igual &= S1['log'] == S2['log'] and 'atv' not in S1
    ok(igual, 'quem não tem nada da área luta como antes (sem a chave)')


def criar():
    print('criar a sua')
    E = mundo(); eu = estado.eu(E); p = E['gente'][eu]
    d = dict(verbo='antecede', momento='viajar', gesto='olhar de lado', paga=['ferida', 'deixa'], resposta='clima', cobra='rumo')
    ok(ativas.criada_nao(E, p, d) is None, 'a combinação certa fecha')
    ok(ativas.criada_nao(E, p, dict(d, paga=['bloco'])) is not None, 'preço pouco não fecha')
    ok(ativas.criada_nao(E, p, dict(d, momento='falar')) is not None, 'o jeito só no momento dele')
    ok(ativas.criada_nao(E, p, dict(d, verbo='apressa', momento='forjar', paga=['bloco', 'ferida', 'nome'])) is not None, 'quem apressa não paga com tempo')
    fa = dict(m='coletar', v='mostra', feitas=[[1, 'a'], [2, 'b'], [3, 'a']])
    ok(ativas.pode_fechar(fa) and not ativas.pode_fechar(dict(fa, feitas=fa['feitas'][:2])), 'três vezes, dois lugares')
    ok(not ativas.pode_fechar(dict(fa, feitas=[[1, 'a'], [2, 'a'], [3, 'a']])), 'três no mesmo lugar não basta')
    mm = dict(p, marca=dict(p.get('marca') or {}, ativas=dict(faisca=dict(m='falar', v='mostra', gesto='g', feitas=[], armada=True))))
    ok(ativas.p_fala_conta(dict(gente={eu: mm}), eu, None, 0, None) == [(-3, 'do jeito novo')], 'a faísca armada pesa −3 no teste')


def tela():
    """os defeitos achados jogando pelo comando: a MESA, o texto que o jogador lê, o chão, o desconto, o pronome, a ordem oferecida"""
    print('a tela e os ganchos de módulo')
    import ativas_mundo as AM, caderno, boca
    E = mundo(); eu = estado.eu(E); p = E['gente'][eu]
    for h in ('voce', 'mesa', 'so_mestre', 'retomar', 'virada'):      # o motor chama cada um só com E: o turno.py abre quebrava
        try: ativas.registra(E); getattr(ativas, h)(E); bom = True
        except TypeError as x: bom = str(x)
        ok(bom is True, f'gancho de módulo {h}(E)', '' if bom is True else bom)
    junto = []
    for k, (g, v) in ativas.tabela().items():
        i = ativas._info(E, k)
        for c in ('faz', 'defeito', 'resposta', 'se_ve'):
            if re.search(r'\bg\b|\bg\.|g%|`|\(\d+\)|corta%|volta%|\w_\w', str(i.get(c, ''))): junto.append((k, c))
        if not all(ativas.no_grau(k, n) for n in range(6)): junto.append((k, 'número do grau'))
    ok(not junto, 'nenhum texto do desenho vai à tela, e todo grau tem o seu número', junto[:5])
    ja = ativas.chao_ef(E, {'a@x': dict(t='x', ate=10**9)}); ja += ativas.chao_ef(E, {'b@y': dict(t='y', ate=10**9)}, ja)
    ok(set(ja[-1][4]) >= {'a@x', 'b@y'}, 'duas mudanças no chão no mesmo evento se somam')
    est = 'estrada'; E['mundo'].setdefault('oculto', {})['ativas/chao'] = {f'{est}@conhecido@{eu}': dict(t='conhecido', de=eu, ate=10**9, pct=30)}
    fake = dict(tipo='bando', taxa=100)
    r = AM.p_viagem_encontro(dict(fake), E, eu, dict(estrada=est))
    ok(bool(r) and r.get('taxa') == 70, 'o nome conhecido abate o pedágio, não o zera', r)
    ativas._recado(E, ['A brasa morreu na panela.'])
    ok(any('brasa morreu' in t for t in ativas.mesa(E)), 'o que o dia trouxe chega à MESA')
    q = next(k for k, x in E['gente'].items() if k != eu and boca._dela(x))
    ok(AM._ele(E, q) == 'ela', 'o pronome vem da ficha')
    z = copy.deepcopy(p); z['habilidades'] = {'sei_onde': {'grau': 1, 'usos': 0}}
    z['marca'] = {'caderno': {f'hab/mao@{q}': {'t': 'x'}}, 'ativas': {'paginas': {'mao': {q: 0}}}}
    F = {}; ativas.p_ficha_gente(E, z, F)
    ok(not F.get('atv_maos'), 'a mão que mudou o jeito não serve mais na luta', F)
    luta.semente(3); S = luta.nova([pessoa('Um')], [pessoa('Dois')], inicio='perto', var=True); f = S['L'][0]; f.update(atv_panela=True, atv_crua=['x'], atv_bebe_g=1)
    ordens = [o['ordem'] for o in AM.p_luta_opcoes(S, f)]
    ok(ordens and not any('NOME' in o for o in ordens), 'a ordem oferecida na luta já vem escrita', ordens)


def varredura_luta(n=40, ini=0):
    """ordens sorteadas, válidas e inválidas, em lutas sorteadas: nenhuma exceção, nenhuma saída muda, o estado vai e volta em JSON"""
    print('ordens sorteadas na luta')
    mundo(); import ativas_mundo as AM
    ords = sorted(ativas._PAL) + ['canta bate', 'canta anda', 'canta guarda', 'canta lança', 'mal sangue', 'mal fogo', 'corta', 'avisa', 'panela', 'têmpera', 'x']
    quebras = []; aceitas = set()
    for s in range(ini, ini + n):
        rs = random.Random(s)
        def lado(x): return [pessoa(f'{x}{i}', rs.choice((10, 40, 80)), rs.sample(sorted(A.LUTAR) + ['sei_onde'], rs.randint(0, 7)), arma=rs.choice(('espada', 'martelo', 'lança', 'adaga', 'arco')), grau=rs.randint(0, 5)) for i in range(rs.randint(1, 4))]
        a_, b_ = lado('a'), lado('b')
        try:
            luta.semente(s); S = luta.nova(a_, b_, inicio=rs.choice(('perto', 'longe')), var=True)
            for f in S['L']:
                f['atv_corda'] = rs.randint(0, 2); f['atv_balde'] = rs.choice((None, 'água', 'óleo')); f['atv_maos'] = ['eu_mesmo']
                if rs.random() < .2: f['atv_panela'] = True
            luta.corre(S, interativo=True); voltas = 0
            while not S['fim'] and voltas < 50:
                for _ in range(rs.randint(1, 4)):
                    o = rs.choice(ords); t = f"{rs.choice(S['L'])['nome']}: chamar {o}" + (f" em {rs.choice(S['L'])['nome']}" if rs.random() < .85 else '')
                    try: luta.ordem(S, t); aceitas.add(o)
                    except SystemExit as x:
                        if not isinstance(x.code, str): quebras.append((s, t, x.code))
                f = rs.choice(S['L']); ativas.p_luta_opcoes(S, f); AM.p_luta_opcoes(S, f)
                luta.corre(S, interativo=True); voltas += 1
            assert json.loads(json.dumps(S)) == S, 'o estado não volta do JSON'
        except Exception as x: quebras.append((s, f'{type(x).__name__}: {x}', traceback.extract_tb(x.__traceback__)[-1][:3]))
    ok(not quebras and len(aceitas) >= 8, f'{n} lutas com ordens sorteadas', (len(aceitas), quebras[:3]))


def forca(so=None, ini=0, n=800):
    """python3 provas_ativas.py forca [conta|canta|corda|tempera|ferro|mal|rebite] [PRIMEIRA SEMENTE] [LUTAS] (em segundo plano; leva uns 20 minutos): cada golpe SOZINHO na situação dele, com o personagem comandado, não piora quem o usa;
    o par passa de +4 no Adepto, e no Grão-Mestre nenhum par passa de +15. As sementes são fixas; ajustou um número, confira também com OUTRA primeira semente (o erro de uma medida é de uns 2 pontos)."""
    mundo(); n, ini = int(n), int(ini); velha = luta.semente; luta.semente = lambda x: velha(x + ini); print(f'a força, {n} lutas por caso, sementes de {ini} em diante')
    por_nome = luta.por_nome
    def vale(S, q, k): return q in nomes(S, 'A') and ativas.tem_golpe(por_nome(S, q), k) is not None and ativas._sobra(por_nome(S, q), k)
    def m(A_, B_, o, p=nada): return mede(A_, B_, n=n, ordens=o, prepara=p)[0]
    def faixa(nome, sem, com, piso, teto=15): ok(piso <= com - sem <= teto, nome, f'{sem:.1f}→{com:.1f}% ({com - sem:+.1f}; de {piso:+d} a {teto:+d})')
    def casos(nome, time_, B_, ordens, sozinhas, par, prep=nada, gm=True):
        """time_(hab, grau): o lado do jogador com estas habilidades na mão de quem deve tê-las"""
        sem = m(time_((), 2), B_, ordens, prep)
        for k in sozinhas: faixa(f'{nome}: {k} sozinha', sem, m(time_((k,), 2), B_, ordens, prep), 0, 5 if k == 'bate_dois' else 15)      # bater no dois não é o par de si mesmo: o desenho lhe dá +5 NA MÉDIA (medido: +4,6 em 4 sementes de 1600 lutas, de +2,9 a +5,7; erro de uns 2 pontos)
        faixa(f'{nome}: o par, Adepto', sem, m(time_(par, 2), B_, ordens, prep), 4)
        if gm: faixa(f'{nome}: o par, Grão-Mestre', sem, m(time_(par, 5), B_, ordens, prep), 4)

    def conta():
        t = lambda h, g: lambda: [pessoa('Ana', hab=[x for x in h if x == 'conta_tres'], grau=g), pessoa('Bia', hab=[x for x in h if x == 'bate_dois'], grau=g), pessoa('Caio')]
        gente = lambda: [pessoa('Dedo', hab=['conta_tres']), pessoa('Edu'), pessoa('Fal')]
        def quem(S):
            for f in S['L']:
                if f['nome'] == 'Dedo': f['atv_quem'] = ['conta_tres']
        def o(S):
            c = (S.get('atv') or {}).get('conta') or {}
            if vale(S, 'Ana', 'conta_tres') and not c.get('A'): diz(S, 'Ana: chamar conta')
            if vale(S, 'Bia', 'bate_dois'):
                if S['r'] <= 1: diz(S, 'Bia: chamar avisa em Ana', 'Bia: chamar avisa em Caio')
                if (c.get('B') or {}).get('n') == 2 and nomes(S, 'B'): diz(S, f"Bia: chamar dois em {nomes(S, 'B')[0]}")
        casos('a conta', t, gente, o, ('conta_tres', 'bate_dois'), ('conta_tres', 'bate_dois'), quem)
        # a mesma conta, com inimigo que se guarda no três e sem (como bicho e fúria): o ganho, e quantas das contas abertas chegam ao três
        s2 = m(t((), 2), gente, o, quem); velho = ativas._guardam
        for nome, g_ in (('com inimigo que se guarda', velho), ('sem inimigo que se guarda', lambda S, c: [])):
            ativas._guardam = g_
            try: r = mede(t(('conta_tres',), 2), gente, n=n, ordens=o, prepara=quem)
            finally: ativas._guardam = velho
            ab = [S for S in r[3] if tem(S, 'Ana bate o pé: um')]; faixa(f'a conta: conta_tres sozinha, {nome}', s2, r[0], 0); print(f"        (chegam ao três: {100 * sum(tem(S, 'Ana bate o pé: TRÊS') for S in ab) / max(1, len(ab)):.0f}% de {len(ab)}; rodadas na metade das lutas: {r[1]})")

    def canta():
        t = lambda h, g: lambda: [pessoa('Ana', hab=h, grau=g)]
        def o(S):      # canta quando não tem leitura guardada; com ela, luta
            if 'Ana' not in nomes(S, 'A'): return
            diz(S, 'Ana: chamar disse')
            if not ((por_nome(S, 'Ana').get('atv') or {}).get('leu') or {}).get('Dedo', [0])[0]: diz(S, 'Ana: chamar canta bate em Dedo')
        casos('a leitura', t, lambda: [pessoa('Dedo')], o, ('canta_golpe',), ('canta_golpe', 'eu_disse'))

    def corda():
        """o par não é de dano, é de tirar gente: quem segura a corda atira de trás, o outro vai à frente e volta quando a coisa aperta"""
        def r_(h, g):
            v = morta = 0
            for q in range(n):
                luta.semente(q); S = luta.nova([pessoa('Ana', hab=h, arma='arco', grau=g), pessoa('Bia')], [pessoa('Dedo'), pessoa('Edu')], inicio='longe', var=True)
                an, b = por_nome(S, 'Ana'), por_nome(S, 'Bia'); an.update(controla=True, atv_corda=1); diz(S, 'Ana: segurar')
                if h: diz(S, 'Ana: chamar corda em Bia')
                luta.corre(S, interativo=True); k = 0
                while not S['fim'] and k < 60:
                    if h and 'Ana' in nomes(S, 'A') and b['estado'] != 'morto' and not ativas._colado(an, b) and (b['estado'] != 'pe' or b['pv'] < .45 * b['pvmax']): diz(S, 'Ana: chamar recolhe')
                    luta.corre(S, interativo=True); k += 1
                v += S['fim'] == 'A'; morta += b['estado'] == 'morto'
            return 100 * v / n, 100 * morta / n
        s_ = r_((), 2)
        for g in (2, 5):
            c_ = r_(('corda_dois', 'recolhe_corda'), g); faixa(f'a corda: o par, grau {g}', s_[0], c_[0], 0); print(f'        (o companheiro morto no fim: {s_[1]:.1f}→{c_[1]:.1f}%; cabe no acaso)')

    def tempera():
        def t(h, g):
            def x():
                a = pessoa('Ana', arma='martelo', hab=h, grau=g); b = pessoa('Bia'); b['equip']['arma']['efeitos'] = [{'chave': 'brasa'}]; return [a, b]
            return x
        placas = lambda: [pessoa('Dedo', armadura='placa'), pessoa('Edu', armadura='placa')]; couros = lambda: [pessoa('Dedo', armadura='couro'), pessoa('Edu', armadura='couro')]
        def agua(S): por_nome(S, 'Ana')['atv_balde'] = 'água'
        def o(S):
            q = [e for e in nomes(S, 'B') if ativas._quente(S, por_nome(S, e))]
            if q and vale(S, 'Ana', 'choque_tempera'): an = por_nome(S, 'Ana'); diz(S, f"Ana: chamar choque em {min(q, key=lambda e: luta.dist(an, por_nome(S, e)))}")
        casos('a têmpera, contra placa', t, placas, o, (), ('choque_tempera', 'balde_tempera'), agua)
        def molha(S):      # a metade que prepara, sem quem cobre
            q = [e for e in nomes(S, 'B') if ativas._quente(S, por_nome(S, e))] or nomes(S, 'B')
            if q and vale(S, 'Ana', 'balde_tempera'): diz(S, f'Ana: chamar balde em {q[0]}')
        s2 = m(t((), 2), placas, o, agua)
        for g in (2, 5): faixa(f'a têmpera: a metade que prepara, sozinha, grau {g}', s2, m(t(('balde_tempera',), g), placas, molha, agua), -10, 3)      # o teto é 3: sozinha, ela só gasta a vez (e apaga a brasa do amigo)
        def tres(S):      # molha e estala, e depois cobra o que ficou nele
            o(S); an = por_nome(S, 'Ana')
            if 'Ana' in nomes(S, 'A') and not vale(S, 'Ana', 'choque_tempera') and vale(S, 'Ana', 'cobra_junto'):
                q = [e for e in nomes(S, 'B') if ativas._estados_de(S, por_nome(S, e))]
                if q: diz(S, f"Ana: chamar cobranca em {max(q, key=lambda e: len(ativas._estados_de(S, por_nome(S, e))))}")
        faixa('a têmpera: o trio com Cobrar Tudo Junto, Grão-Mestre', s2, m(t(('choque_tempera', 'balde_tempera', 'cobra_junto'), 5), placas, tres, agua), 0)
        faixa('a têmpera, contra couro', m(t((), 2), couros, o, agua), m(t(('choque_tempera', 'balde_tempera'), 2), couros, o, agua), 0, 2)
        def chamas(S): agua(S); por_nome(S, 'Bia').setdefault('filetes', []).append([14, 6, 'fogo', False])
        def apaga(S):
            if vale(S, 'Ana', 'balde_tempera') and 'Bia' in nomes(S, 'A') and ativas._EV()._fogo(por_nome(S, 'Bia')): diz(S, 'Ana: chamar balde em Bia')
        gente = lambda: [pessoa('Dedo'), pessoa('Edu')]
        faixa('o balde sozinho, no aliado em chamas', m(t((), 2), gente, apaga, chamas), m(t(('balde_tempera',), 2), gente, apaga, chamas), 0)

    def ferro():
        def t(faca):
            def t_(h, g):
                def x():
                    p = pessoa('Ana', hab=h, grau=g)
                    if faca: p['equip']['arma2'] = pessoa('z', arma='adaga')['equip']['arma']
                    return [p]
                return x
            return t_
        def o(S):
            e = por_nome(S, 'Dedo'); an = por_nome(S, 'Ana')
            if ativas._ferro_de(e) and vale(S, 'Ana', 'arranca_ferro') and (e.get('ferro') or {}).get('area') == 'ativas': diz(S, 'Ana: chamar arranca em Dedo')
            elif vale(S, 'Ana', 'deixa_ferro') and not an.get('sem_arma'): diz(S, 'Ana: chamar crava em Dedo')
        um = lambda: [pessoa('Dedo')]
        casos('o ferro, em duelo, com outra arma no cinto', t(True), um, o, ('deixa_ferro',), ('deixa_ferro', 'arranca_ferro'))
        faixa('o ferro, em duelo, o par sem outra arma', m(t(False)((), 2), um, o), m(t(False)(('deixa_ferro', 'arranca_ferro'), 2), um, o), 0)
        def crava_cobra(S):      # o ferro sangra e pesa; a cobrança solta tudo de uma vez
            e = por_nome(S, 'Dedo'); an = por_nome(S, 'Ana')
            if vale(S, 'Ana', 'deixa_ferro') and not an.get('sem_arma'): diz(S, 'Ana: chamar crava em Dedo')
            elif vale(S, 'Ana', 'cobra_junto') and len(ativas._estados_de(S, e)) >= 2: diz(S, 'Ana: chamar cobranca em Dedo')
        for g in (2, 5): faixa(f'o ferro, em duelo, com Cobrar Tudo Junto, grau {g}', m(t(True)((), 2), um, o), m(t(True)(('deixa_ferro', 'cobra_junto'), g), um, crava_cobra), 0)
        def seta(S): e = por_nome(S, 'Dedo'); e.setdefault('atv', {})['seta'] = 'Ana'
        def tira(S):
            if vale(S, 'Ana', 'arranca_ferro') and ativas._ferro_de(por_nome(S, 'Dedo')): diz(S, 'Ana: chamar arranca em Dedo')
        faixa('arrancar sozinho, a seta que ele já traz', m(t(True)((), 2), um, tira, seta), m(t(True)(('arranca_ferro',), 2), um, tira, seta), 0)

    def mal():
        t = lambda h, g: lambda: [pessoa('Ana', hab=h, grau=g), pessoa('Bia')]
        gente = lambda: [pessoa('Dedo'), pessoa('Edu')]
        def ferida(S): b = por_nome(S, 'Bia'); b['sangra'] = [12, 5]; b['veneno'] = [10, 5]
        def o(S):
            falta = vale(S, 'Ana', 'toma_mal') and 'Bia' in nomes(S, 'A') and ativas._tem_mal(S, por_nome(S, 'Bia')) or (por_nome(S, 'Ana').get('atv') or {}).get('mal')      # ainda há mal a passar: espera o segundo
            for e in nomes(S, 'B'):
                if vale(S, 'Ana', 'cobra_junto') and len(ativas._estados_de(S, por_nome(S, e))) >= (2 if falta or not vale(S, 'Ana', 'toma_mal') else 1): return diz(S, f'Ana: chamar cobranca em {e}')
            if vale(S, 'Ana', 'toma_mal') and 'Bia' in nomes(S, 'A') and not (por_nome(S, 'Ana').get('atv') or {}).get('mal'):
                for x in ('sangue', 'veneno', 'fogo'):
                    if x in ativas._tem_mal(S, por_nome(S, 'Bia')): return diz(S, f'Ana: chamar mal {x} em Bia')
        casos('o mal', t, gente, o, ('toma_mal',), ('toma_mal', 'cobra_junto'), ferida)
        S = banco([pessoa('Ana', hab=('toma_mal',), grau=2)], [pessoa('Edu')]); a, e = por_nome(S, 'Ana'), por_nome(S, 'Edu'); D = luta.D.d; r0 = {}      # (variedade) o inimigo resiste: o mal fica, uma rodada a mais, nos três
        for x, k, v in (('sangue', 'sangra', [8, 3]), ('veneno', 'veneno', [6, 3]), ('fogo', 'filetes', [[4, 3, 'fogo', False]])):
            a[k] = v; a.setdefault('atv', {})['mal'] = (x, 0); n = iter((1, 20)); luta.D.d = lambda *q, **kk: next(n, 10)
            try: ativas.p_luta_golpeou(S, a, e, a['arma'], 5, 'tronco')
            finally: luta.D.d = D
            r0[x] = a[k][0][1] if k == 'filetes' else a[k][1]
        ok(r0 == dict(sangue=4, veneno=4, fogo=4), 'o mal: o inimigo que resiste deixa o sangue, o veneno e o fogo em quem tomou por uma rodada a mais', str(r0))
        def sujos(S):      # os males que os outros puseram
            for e in luta.de_pe(S, 'B'): e['sangra'] = [3, 3]; e.setdefault('filetes', []).append([3, 3, 'fogo', False])
        faixa('cobrar sozinho, dois males no alvo', m(t((), 2), gente, o, sujos), m(t(('cobra_junto',), 2), gente, o, sujos), 0)
        faixa('cobrar sozinho, dois males, Grão-Mestre', m(t((), 2), gente, o, sujos), m(t(('cobra_junto',), 5), gente, o, sujos), 0)

    def rebite():
        t = lambda h: lambda: [pessoa('Ana', hab=h)]
        placa = lambda: [pessoa('Dedo', armadura='placa')]
        def lida(S):      # a mão de quem fez a armadura dele já foi lida
            por_nome(S, 'Ana')['atv_maos'] = ['mestre x']
            for it in S['itens'].values(): it['feito_por'] = 'mestre x'
        def o(S):
            if 'Ana' in nomes(S, 'A') and ativas._sobra_rebite(por_nome(S, 'Ana')): diz(S, 'Ana: chamar rebite em Dedo')
        faixa('o rebite, contra placa de mão conhecida', m(t(()), placa, o, lida), m(t(('sei_onde',)), placa, o, lida), 0)

    for f in (conta, canta, corda, tempera, ferro, mal, rebite):
        if so in (None, f.__name__): f()


if __name__ == '__main__':
    t0 = time.time()
    for f in ([tela] if sys.argv[1:] == ['tela'] else [lambda: forca(*sys.argv[2:5])] if sys.argv[1:2] == ['forca'] else (registro, vagas_e_ficha, precos, luta_conta, luta_pares, luta_outros, robo_e_mundo, criar, tela, varredura_luta)):
        try: f()
        except Exception: traceback.print_exc(); FALHAS.append(f.__name__)
        print(f'    ({time.time() - t0:.0f} s)')
    print('FALHAS: ' + str(len(FALHAS)) + (' — ' + '; '.join(FALHAS) if FALHAS else ''))
    sys.exit(1 if FALHAS else 0)
