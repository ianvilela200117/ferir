#!/usr/bin/env python3
"""provas_vestes_foco.py — área 6, parte 2: o foco, a ferramenta e os passos ruins. Uso: python3 provas_vestes_foco.py [forca=N]

Metas: F1 forma · F2 neutro (foco sem essência: luta igual, dado por dado, com e sem o módulo) · F3 Mana: tela = robô = lançar, mínimo 1 · F4 salvar e abrir no meio: mesma luta
F5 toda essência de foco e todo verbo correm sem exceção · F6 força do foco contra a mesma peça sem essência, com e sem custa · F7 ferramenta: perguntar não escreve, teto +3 · F8 passos: peça/pobre/limpa, não mata"""
import contextlib, copy, io, json, os, random, re, secrets, sys, tempfile, time
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_vestes_foco_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import estado, gera, cria, peso, luta, magia, oficio, etapa_variedade, ganchos as G
import tabelas as T, tabelas_essencias as TE, tabelas_materiais as TM, tabelas_magia
import essencias as ES, vestes, vestes_foco as F, tabelas_vestes_foco as TF
from pessoas import padrao, veste
ARG = sys.argv[1:]; N = int(next((a[6:] for a in ARG if a.startswith('forca=')), 14)); RES = {}; T0 = time.time(); G.carrega()


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)


MATERIA = {}
for n, r in sorted(TM.MATERIAL.items(), key=lambda x: -x[1].get('cat', 0)):
    if r.get('essencia') and r.get('de') != 'chefe': MATERIA.setdefault((r['essencia'], r['cat']), n); MATERIA.setdefault((r['essencia'], None), n)


def mago(nome, e=None, cat=2, nv=30, custa=False, feiticos=None, **mais):
    fs = feiticos or ['seta', 'lança-de-fogo', 'raio', 'cura', 'bênção', 'escudo']
    p = veste(padrao(nome, nv, molde='mago', maestria=dict(arcano=5, cajado=2), feiticos=fs, tradicao='arcano', **mais), armadura=('couro', min(cat, 3)), foco=('cajado', cat))
    if e:
        it = p['equip']['foco']
        if custa or ES.nivel(min(cat, TM.MATERIAL[MATERIA[(e, None)]]['cat'])) < ES.nivel(cat): it['nucleo_essencia'] = e; it['nucleo_de'] = it.get('nucleo_de') or 'prova'
        else: it['materia_de'] = MATERIA.get((e, cat)) or MATERIA[(e, None)]
    return p


def nova(a, b, **kw):
    kw.setdefault('quieto', True); return luta.nova(a, b, var=True, **kw)


def aberta(a, b, **kw):
    """a luta montada como no começo da 1ª rodada"""
    S = calado(nova, a, b, **kw); G.avisa('luta.abre', S) if False else calado(G.avisa, 'luta.abre', S); return S


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)


def forma():
    ruim = [k for s in TF.FEITICO_ESS_LOCAL.values() for k in s.split() if k not in tabelas_magia.FEITICOS]
    ruim += [f'HORA {e}' for e in TE.E_ORDEM if e not in TF.HORA] + [f'FOCO {e}' for e in TE.E_ORDEM if e not in TF.FOCO] + [f'FERR {e}' for e in TE.E_ORDEM if e not in TF.FERRAMENTA]
    ruim += [f'verbo {v}' for v, x in TF.VERBOS.items() if x['n'] not in TF.FOCO[x['ess']]]
    ruim += [f'passo {k} sem peça' for k, r in TF.PASSOS.items() if not r['ess']]
    import tabelas_terras
    ruim += [f'área 13 {k}' for k in tabelas_terras.VESTE.values() if k not in TF.PASSOS]
    diz('F1 forma', not ruim, ruim[:6] or '')


def _corrida(semente, a, b, n=20):
    luta.D = luta.Dados(semente); return luta.duelos(a, b, n, var=True)


def neutro():
    a = lambda: [mago('A')]; b = lambda: [mago('B')]
    com = _corrida(5, a, b, 40)
    antes = {k: list(v) for k, v in G._REG.items()}
    for k in G._REG: G._REG[k] = [x for x in G._REG[k] if x[1].__module__ != 'vestes_foco']
    nomes = {n: getattr(vestes.FOCO, n) for n in ('abre', 'turno', 'fecha', 'opcoes', 'antes')}
    for n in nomes: setattr(vestes.FOCO, n, (lambda *a, **k: []) if n == 'opcoes' else (lambda *a, **k: None))
    sem = _corrida(5, a, b, 40)
    G._REG.update(antes)
    for n, f in nomes.items(): setattr(vestes.FOCO, n, f)
    diz('F2 neutro: foco sem essência, mesmo resultado', com == sem, f'{com} {sem}')
    S = calado(nova, a(), b()); diz('F2 nenhum campo vs_ de foco sem essência', not S.get('vs_focos') and not any(k.startswith(('vs_hora', 'vs_mana')) for f in S['L'] for k in f), '')


def mana():
    erros = []; vistos = 0
    for e in TE.E_ORDEM:
        for tempo in ((), ('chuva',), ('escuro',), ('calor',)):
            S = aberta([mago('A', e, 1)], [mago('B')], **(dict(tempo=tempo) if tempo else {}))
            f = S['L'][0]; calado(F.turno, S, f); antes = json.dumps(S, sort_keys=True, default=str)
            d = F.mana(S, f); F.hora(S, f)
            if json.dumps(S, sort_keys=True, default=str) != antes: erros.append(f'{e}: perguntar escreveu')
            for k in f['feiticos']:
                q = magia.custo(f, k); c = magia.mana_de(k); vistos += q != c
                if q < 1 and c >= 1 or q != (max(1, c - d.get(k, 0)) if c > 1 else c): erros.append(f'{e} {k}: custo {q} base {c} desconto {d.get(k)}')
    diz('F3 Mana: perguntar não escreve, desconto = o da conta, mínimo 1', not erros and vistos > 10, erros[:4] or f'{vistos} descontos')


def usa_tudo():
    """cada essência de foco, cada verbo, lutas inteiras com o robô: sem exceção; salvar/abrir no meio dá a mesma luta"""
    erros = []; ditos = {}; feitos = set()
    orig = F.faz
    def espia(S, f, v, al=()):
        feitos.add(v); return orig(S, f, v, al)
    F.faz = espia
    try:
        for i, e in enumerate(TE.E_ORDEM):
            for cat in (2, 5):
                for custa in (False, True):
                    try:
                        luta.D = luta.Dados(100 + i + cat)
                        fs = ['seta', 'lança-de-fogo', 'raio', 'cura', 'bênção', 'casca', 'passo-curto', 'mordaça', 'bola-de-fogo']
                        S = calado(nova, [mago('A', e, cat, custa=custa, feiticos=fs), mago('C', e, cat, feiticos=['cura', 'seta'])], [mago('B', e, cat), mago('D')], quieto=False)
                        calado(luta.corre, S)
                        t = '\n'.join(map(str, S.get('log') or []))
                        ditos[e] = ditos.get(e, '') + t
                        json.dumps(S)
                    except Exception as x:
                        import traceback; erros.append(f'{e} {cat} {custa}: {x!r} {traceback.format_exc().splitlines()[-3].strip()}')
        # cada verbo à mão, numa luta recém-aberta
        for v, x in TF.VERBOS.items():
            try:
                S = aberta([mago('A', x['ess'], 5), mago('C')], [mago('B'), mago('D')]); f, c, b, d = S['L'][0], S['L'][1], S['L'][2], S['L'][3]; S['r'] = 1; S['quieto'] = False; S.setdefault('log', []); f['vs_tempestade'] = True; S['vs_visto'] = [['B', 'granizo']]
                if not F._pode(S, f, v): erros.append(f'{v}: não pode com categoria 5'); continue
                if v == 'devolver': c['estado'] = 'caido'; c['pv'] = 0; c['vs_caiu_r'] = 1; al = [c]
                elif v == 'erguer': b['estado'] = 'morto'; b['pv'] = 0; al = [b]
                elif v == 'esperar': b['canaliza'] = dict(nome='raio', alvo='A', casa=None); al = [b]
                elif v == 'atar': al = [b, d]
                elif v == 'juntos': al = [c, b]
                elif v == 'trocar': f['vs_sombra'] = f['x'] - 1; al = []
                else: al = [b] if x['alvos'] else []
                if v == 'apagar': b['canaliza'] = dict(nome='raio', alvo='A', casa=None)
                calado(orig, S, f, v, al); json.dumps(S)
                calado(luta.corre, S)
            except Exception as x_:
                import traceback; erros.append(f'{v}: {x_!r} {traceback.format_exc().splitlines()[-3].strip()}')
    finally: F.faz = orig
    diz('F5 24 essências (cat 2 e 5, com e sem custa) e 17 verbos sem exceção', not erros, erros[:6] or f'robô usou: {sorted(feitos)}')
    # ordens escritas
    erros = []
    for e, ordem in (('gelo', 'suspender'), ('fogo', 'poupar em C'), ('sorte', 'arriscar'), ('tempo', 'chamar guardar cura se eu cair'), ('tempo', 'chamar guardar seta se chegar B'), ('vida', 'chamar devolver em C'), ('podridão', 'chamar erguer em B')):
        try:
            S = aberta([mago('A', e, 5), mago('C')], [mago('B'), mago('D')]); f = S['L'][0]; S['r'] = 1
            if e == 'vida': S['L'][1].update(estado='caido', pv=0, vs_caiu_r=1)
            if e == 'podridão': S['L'][2].update(estado='morto', pv=0)
            r = calado(G.primeiro, 'luta.ordem', S, f, ordem)
            if r is None: erros.append(f'{ordem}: não reconhecida')
            json.dumps(S)
        except BaseException as x:
            erros.append(f'{ordem}: {x!r}')
    diz('F5 as ordens escritas do foco', not erros, erros or '')


def salva():
    difs = []
    for i, e in enumerate(('gelo', 'tempo', 'fogo', 'sal', 'espinho', 'fome', 'vida', 'podridão')):
        def monta():
            luta.D = luta.Dados(40 + i); S = calado(nova, [mago('A', e, 3), mago('C')], [mago('B', e, 3), mago('D')], quieto=False); return S
        def fim(S): return [(f['nome'], f['pv'], f['mana'], f['estado'], f.get('vs_uso')) for f in S['L']] + [S.get('fim'), S['r']]
        a = monta(); calado(luta.corre, a); A = fim(a)
        b = monta(); b = json.loads(json.dumps(b)); calado(luta.corre, b); B = fim(b)
        if A != B: difs.append(e)
    diz('F4 salvar e abrir: a mesma luta', not difs, difs or '')


# ---------- a força, em pares espelhados ----------
TETO = {1: 3, 2: 5, 3: 9, 4: 11, 5: 15}; NIVEL = {1: 30, 2: 60, 3: 90, 4: 150, 5: 220}      # o nível de quem costuma ter a peça (o mesmo da prova da veste)


def par(e, cat, n, modo, dois=False, sem=7, nv=None, **kw):
    """pontos de vitória do foco com a essência contra o mesmo foco sem ela: metade de cada lado (quem começa pesa), com os mesmos dados. modo: 'limpo' (a essência de núcleo, sem cobrar nada), 'custa' (o núcleo com o defeito da essência) ou 'materia' (a matéria de nome, com o defeito dela)"""
    era = F.custa
    if modo == 'limpo': F.custa = lambda *x: False
    q = nv or NIVEL[cat]; com = lambda nm: [mago(nm, e, cat, nv=q, custa=modo != 'materia')] + ([mago(nm + '2', None, cat, nv=q)] if dois else []); seco = lambda nm: [mago(nm, None, cat, nv=q)] + ([mago(nm + '2', None, cat, nv=q)] if dois else [])
    try: _R.seed(sem); luta.D = luta.Dados(sem); a = luta.duelos(lambda: com('A'), lambda: seco('B'), n // 2, var=True, **kw)[0]; _R.seed(sem); luta.D = luta.Dados(sem); b = luta.duelos(lambda: seco('A'), lambda: com('B'), n // 2, var=True, **kw)[0]
    finally: F.custa = era
    return (a + 100 - b) / 2 - 50


def forca():
    """cada suspeita em pares espelhados, sem o defeito e com ele (a amostra grande: provas_vestes_vozes.py forca 800); o elo, que vive de companhia, também em dupla"""
    linhas = []; pior = []; n = N * 8
    casos = (('gelo', 2, False), ('gelo', 5, False), ('elo', 5, True), ('tempo', 3, False), ('tempo', 5, False), ('fome', 1, False), ('fome', 5, False), ('peso', 3, False), ('peso', 5, False), ('mente', 3, False), ('vento', 3, False), ('sorte', 5, False))
    for e, cat, dois in casos if 'longa' in ARG else casos[1::2]:      # a curta mede metade; a `longa`, todos
        a, b = par(e, cat, n, 'limpo', dois), par(e, cat, n, 'custa', dois); linhas.append(f"{e}{cat}{' em dupla' if dois else ''}: limpo {a:+.1f} com o defeito {b:+.1f} (teto +{TETO[cat]})")
        if max(a, b) > TETO[cat] + 3 or a < -4: pior.append(linhas[-1])
    diz(f'F6 força do foco ({n} duelos cada, metade de cada lado; folga 3)', not pior, pior or '; '.join(linhas))


def mundo():
    E = gera.mundo(5); E = E[0] if isinstance(E, tuple) else E; calado(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); calado(peso.entrada, E); etapa_variedade.entra(E, frentes=('vestes',)); estado.grava(E); E = estado.carrega(); G.carrega()
    eu = estado.eu(E); p = E['gente'][eu]
    import itens, ceu
    def peca(tipo, mat, uso, **mais):
        it = itens.item(tipo, TM.MATERIAL[mat]['cat'], f'peça de {mat}', efeitos=[], materia_de=mat, **mais); it.update(id=f'pv{len(E["itens"]["itens"])}', dono=eu, uso=uso); E['itens']['itens'][it['id']] = it; return it['id']
    erros = []
    ws = [k for k, l in E['lugares'].items() if F.perigo(E, k)]
    diz('F8 a entrada põe lugares com preço', ws, [E['lugares'][k]['nome'] for k in ws][:8])
    if ws:
        lid = ws[0]; k = F.perigo(E, lid)[0]; antes = json.dumps(E['gente'][eu], sort_keys=True)
        c = F.conta_passo(E, [eu], k); F.passa(E, [eu], k)
        if json.dumps(E['gente'][eu], sort_keys=True) != antes: erros.append('perguntar o passo escreveu')
        p = E['gente'][eu]; p['pv'] = 1
        for kk in TF.PASSOS:
            E['mundo'].setdefault('oculto', {})['vestes/passo/' + lid] = dict(k=kk, forte=2)
            for _ in range(4): F.cobra_passo(E, eu, lid)
            if E['gente'][eu]['estado'] != 'vivo' or (E['gente'][eu].get('pv') or 1) < 1: erros.append(f'{kk} matou')
        bad = estado.valida(E)
        if bad: erros.append(f'valida {bad[:2]}')
    diz('F8 passos: perguntar não grava; cobrar nunca mata; estado válido', not erros, erros[:4] or '')
    import terras
    pids = [eu]; r = F.passa(E, pids, 'calor'); diz('F8 sem peça, `passa` não é verdadeiro (área 13)', not r, dict(r))
    # a ferramenta: cada essência na forja, perguntar não escreve e o total não passa de +3
    erros = []; responde = 0; peca_ = dict(tipo='arma', familia='espada', cat=2, material='metal', cobre=[])
    ferr = [n for n, x in E['itens']['itens'].items() if x.get('dono') == eu and x.get('tipo') == 'ferramenta']
    import tabelas_oficio as O
    for e in TE.E_ORDEM:
        for cat in (1, 3):
            if (e, cat) not in MATERIA: continue
            for n in list(E['itens']['itens']):
                if n.startswith('pv'): del E['itens']['itens'][n]
            try:
                mat = MATERIA[(e, cat)]
                it = dict(tipo='ferramenta', oficio='forja', forma='martelo', nome='martelo de prova', cat=cat, dur=[30, 30], efeitos=[], historia=[], materia_de=mat, onde=None, id='pv1', dono=eu, uso='martelo'); E['itens']['itens']['pv1'] = it
                of = 'forja'; ban = F.na_bancada(E, eu, of); responde += bool(ban)
                o = dict(quem=eu, lugar=E['gente'][eu]['lugar'], tipo='forjar', oficio=of, peca=peca_, cat=2, blocos=0, pede=12, materia={'metal:1': 3}, nucleo=None, id='ob1', previa=True)
                c0 = dict(cat=2, partes=[dict(parte=q, nome=q, mais=[], soma=0) for q in ('materia', 'processo', 'tecnica', 'acaso')])
                a = G.passa('obra.valor', copy.deepcopy(c0), E, eu, o); b = G.passa('obra.valor', copy.deepcopy(c0), E, eu, o)
                if a != b: erros.append(f'{e}{cat}: perguntar duas vezes muda')
                if a.get('vs_f', 0) > 3: erros.append(f'{e}{cat}: passou de +3')
                G.avisa('obra.abre', E, eu, dict(o), []); G.junta('obra.bloco', E, eu, o, 0); G.junta('obra.mostra', E, eu, o); G.passa('obra.materia', {'metal:1': 3}, E, eu, peca_); G.primeiro('obra.recusa', E, eu, o); G.passa('obra.ate', 3, E, eu, o)
            except Exception as x:
                import traceback; erros.append(f'{e}{cat}: {x!r} {traceback.format_exc().splitlines()[-3].strip()}')
    diz('F7 ferramenta: 24 essências, pergunta estável, teto +3', not erros and responde > 20, erros[:5] or f'{responde} respondem na bancada')


def varre(n=80):
    """comandos de verdade num mundo gravado em pasta temporária: bancada, passos, entrega, come e luta, com o relógio a passar um ano e meio"""
    import ato, itens
    E = gera.mundo(7)[0]; calado(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); calado(peso.entrada, E); etapa_variedade.entra(E, frentes=('vestes',)); eu = estado.eu(E)
    p = E['gente'][eu]; p['moedas'] = 5000; p['maestria'].update(forja=6, couro=6)
    p['carga'].update({'metal:1': 60, 'carvão': 90, 'comida': 90, 'couro:1': 30, 'madeira:1': 30, 'corda': 6, 'lenha': 12, 'pano': 6, 'remédio': 6, 'água benta': 6})
    def poe(iid, **x): E['itens']['itens'][iid] = dict(dict(id=iid, efeitos=[], historia=[], onde=None, dono=eu, dur=[20, 30]), **x)
    ess = list(TE.E_ORDEM); R = random.Random(3); eu_lid = p['lugar']
    def troca():
        for iid, forma, uso in (('pv1', 'martelo', None), ('pv2', 'tenaz', None)):
            e = R.choice(ess); poe(iid, tipo='ferramenta', oficio='forja', forma=forma, nome=f'{forma} de prova', cat=R.choice((1, 3, 5)), uso=uso, materia_de=MATERIA[(e, None)])
            if R.random() < .5: E['itens']['itens'][iid]['nucleo_essencia'] = e; E['itens']['itens'][iid]['nucleo_de'] = 'prova'
    troca(); poe('pv3', tipo='arma', familia='adaga', nome='adaga velha', cat=1, uso=None, mao=1, dano='1d4')
    estado.grava(E); ruim = []; feitos = {}; ok = {}; lugares = [k for k in E['lugares'] if F.perigo(E, k)] or [eu_lid]; comp = next(k for k, q in E['gente'].items() if not q.get('jogador') and q['estado'] == 'vivo')
    dia0 = E['relogio']['dia']
    acoes = {
        'forjar': lambda: oficio.main(['forjar', 'arma', 'espada', R.choice(('Comum', 'Incomum')), 'blocos=1']), 'continua': lambda: oficio.main(['continua', 'blocos=1']), 'larga': lambda: oficio.main(['larga', R.choice(sorted(estado.carrega()['itens'].get('obras') or ['o0001']))]), 'ver': lambda: oficio.main(['ver']),
        'caminho': lambda: vestes.comando(['caminho', estado.carrega()['lugares'][R.choice(lugares)]['nome']]), 'entrega': lambda: vestes.comando(['entrega', R.choice(('corda', 'lenha', 'pano', 'nada')), comp]),
        'lavra': lambda: vestes.comando(['lavra', R.choice(('luz', 'vida', 'sangue', 'fome', 'tempo')), R.choice(('pv1', 'pv3', 'x9', *(estado.carrega()['itens'].get('obras') or [])))] + R.choice(([], ['sim'], ['sim']))),
        'come': lambda: vestes.comando(['come', 'pv3', 'sim']), 'veste': lambda: vestes.comando(['veste'])}
    for i in range(n):
        E = estado.carrega(); p = E['gente'][eu]; p['corpo'] = {x: 0 for x in p['corpo']}; p['pv'] = estado.pv_max(p); p['feridas'] = []
        for b in ('comida', 'metal:1', 'metal:0', 'couro:1', 'carvão', 'corda', 'lenha', 'pano'): p['carga'][b] = max(p['carga'].get(b, 0), 8)
        if i % 8 == 0: troca()
        if i % 20 == 19:
            E['relogio']['dia'] += R.choice((1, 1, 29, 31, 92))
            if 'pv3' not in E['itens']['itens']: poe('pv3', tipo='arma', familia='adaga', nome='adaga velha', cat=1, uso=None, mao=1, dano='1d4')
        if i % 7 == 3:
            lid = R.choice(lugares)
            try: calado(G.junta, 'ermo.entra', E, eu, lid); calado(G.junta, 'viagem.bloco', E, eu, dict(estrada=lid, com=[]))
            except Exception as x: ruim.append(('passo', repr(x)[:150]))
        estado.grava(E)
        nome = R.choice(list(acoes)); feitos[nome] = feitos.get(nome, 0) + 1
        try: calado(acoes[nome]); ok[nome] = ok.get(nome, 0) + 1
        except SystemExit as x:
            if os.environ.get('VER'): print(nome, str(x)[:200])
            if 'efeito [' in str(x): ruim.append((nome, str(x)[:200]))
        except Exception as x:
            import traceback; ruim.append((nome, repr(x)[:120], traceback.format_exc().splitlines()[-3].strip()))
    E = estado.carrega(); ruim += estado.valida(E)[:3]
    diz(f'F9 {n} comandos em {E["relogio"]["dia"] - dia0} dias: sem exceção, sem campo recusado, estado válido', not ruim, ruim[:4] or ' '.join(f'{k} {ok.get(k, 0)}/{v}' for k, v in sorted(feitos.items())))


def porta():
    import provas_vestes_porta as PO
    r = PO.varre_porta('foco'); diz('F10 foco pela porta do jogador, nas 24 essências: toda ordem da tela é aceita', not r, list(r.items())[:3])
    r, v = PO.junto(PO.JUNTO[1:3]); diz('F11 a ordem que não gasta ação, digitada como a tela a escreve, age e o feitiço sai no mesmo turno', not r and len(v) >= 3, r[:3] or v)
    r, n = PO.nao_lanca(PO.CALADO[:1] + PO.CALADO[2:4], (True,)); diz('F12 feitiço que a tela oferece sai: o lugar calado e o foco que o recusariam dizem-no antes', not r and n > 5, r[:3] or n)


if __name__ == '__main__':
    for fn in (forca, varre) if 'longa' in ARG else (porta, forma, neutro, mana, usa_tudo, salva, forca, mundo, varre):
        c = time.process_time()
        try: fn()
        except Exception:
            import traceback; traceback.print_exc(); diz(fn.__name__ + ' quebrou', False)
        print(f'   ({fn.__name__}: {time.process_time() - c:.0f} s de processador)', flush=True)
    print(f"{sum(RES.values())}/{len(RES)} em {time.time() - T0:.0f} s")
    sys.exit(0 if all(RES.values()) else 1)
