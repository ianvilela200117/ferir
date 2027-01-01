#!/usr/bin/env python3
"""provas_armas_ess.py — A ETAPA DA VARIEDADE, área 5 (armas), parte 3: A PROVA DAS 24 ESSÊNCIAS NA ARMA (armas_ess.py, tabelas_armas_ess.py).

Metas, escritas antes (areas/05_armas.md, §6 e §8):
  E1 FORMA: as 24 da lista, cada uma com lei, números de 1 a 3, defeito, cena, quer e marca; marca sem repetir; par do §8 com essência que existe.
  E2 CALADA: a arma calada é a mesma arma sem essência: a mesma luta, dado por dado.
  E3 MATRIZ: 24 essências, três níveis, várias famílias, sem exceção; toda essência fala em alguma luta.
  E4 RESPOSTA: com a resposta presente, o poder não fala.
  E5 DEFEITO: parte de chefe e núcleo cobram com número na tela; a peça dada não; o coro cala.
  E6 ORDENS: chamar, baixar, calar, acordar; `chamar tempo e ORDEM` não come a ordem que estava na fila.
  E7 FORÇA (só em `medir`): a mesma arma com e sem a essência, mesma semente, por nível.

Uso: python3 provas_armas_ess.py            (curta)
     python3 provas_armas_ess.py medir [N]  (a força por essência e nível, N lutas por medida; 200 leva uns 10 minutos)"""
import contextlib, copy, io, os, random, re, secrets, signal, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_armas_ess_'); os.environ['MOTOR10_MUNDO'] = _TMP.name

import luta, ganchos as G; G.carrega()
import essencias, tabelas_essencias as TE, tabelas_materiais as TM, tabelas_armas_ess as X, armas_ess as A, armas_var
from pessoas import padrao, veste

RES = {}; T0 = time.time()
MAOS2 = ('montante', 'lança', 'arco', 'malho', 'alabarda', 'machado')


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)


def semente(s):
    R = random.Random(s); secrets.randbelow = lambda n: R.randrange(n); secrets.choice = lambda x: R.choice(x)


def P(nome, cat, e=None, fam='espada', nv=13, onde=None, **k):
    p = veste(padrao(nome, nv, **k), arma=(fam, cat), armadura=('malha', min(cat, 5)), escudo=None if fam in MAOS2 else min(cat, 5))
    if e: p['equip']['arma']['liga_de'] = [e]
    if onde: p['equip']['arma'].update(onde)
    p['var'] = True; return p


def luta_(s, e, cat=5, fam='espada', dois=False, calar=False, A_=None, B_=None, **kw):
    semente(s)
    a = [P('Ana', cat, e, fam)] if A_ is None else A_(); b = [P('Bo', cat)] if B_ is None else B_()
    if dois and A_ is None: a.append(P('Alt', cat)); b.append(P('Bia', cat, fam='machado'))
    S = luta.nova(a, b, var=True, **kw)
    if calar:
        f = S['L'][0]; A._voz(S, f, 'calar')
    luta.corre(S); return S


# ---------------------------------------------------------------- E1
def forma():
    R = X.ARMA_ESS; erros = []
    if set(R) != set(TE.E_ORDEM) or set(A.LEI) != set(R): erros.append('a lista não é a das 24')
    for e, r in R.items():
        erros += [f'{e}: falta {c}' for c in ('f1', 'n1', 'f2', 'n2', 'f3', 'n3', 'lei', 'defeito', 'cena', 'quer', 'marca') if r.get(c) in (None, '')]
        erros += [f'{e}: n{i} torto' for i in (1, 2, 3) if isinstance(r[f'n{i}'], tuple) and not 1 <= len(r[f'n{i}']) <= 3]
        if r['lei'] not in ('sempre', 'luta', 'cada', 'uma'): erros.append(f'{e}: lei {r["lei"]}')
    if len({r['marca'] for r in R.values()}) != 24 or len({r['quer'] for r in R.values()}) != 24: erros.append('marca ou quer repetido')
    erros += [f'PAR {k}' for k in X.PAR if k[1] not in R] + [f'CHAMA {k}' for k in X.CHAMA if k not in R]
    diz('E1 as 24 com lei, números, defeito, cena, quer e marca', not erros, erros[:5] or '')


# ---------------------------------------------------------------- E2
def calada():
    ruins = []
    for e in TE.E_ORDEM:
        for cat in (3, 5):
            a = [l for l in luta_(7 + cat, e, cat, calar=True)['log']]; b = luta_(7 + cat, None, cat)['log']
            if a != b: ruins.append((e, cat, next(((x, y) for x, y in zip(a, b) if x != y), 'tamanho')))
    diz('E2 a arma calada luta como a mesma arma sem essência (48 lutas, dado por dado)', not ruins, ruins[:2] or '')


# ---------------------------------------------------------------- E3
def matriz():
    erros = {}; viu = set(); n = 0
    for i, e in enumerate(TE.E_ORDEM):
        for cat in (2, 3, 5):
            for s, (fam, dois) in enumerate((('espada', False), ('malho', True), ('lança', True), ('arco', True))):
                try:
                    S = luta_(100 * i + 10 * cat + s, e, cat, fam, dois, tempo=['escuro'] if s == 2 else None); n += 1
                    if any(e in {k.partition('@')[0] for k in d} for d in (S.get('av_ess_viu') or {}).values()): viu.add(e)
                except (Exception, SystemExit) as x: erros[(e, type(x).__name__, str(x)[:120])] = (cat, fam)
    diz(f'E3 {n} lutas sem exceção', not erros, list(erros.items())[:3] or '')
    diz('E3 toda essência fala em alguma luta', viu == set(TE.E_ORDEM), sorted(set(TE.E_ORDEM) - viu) or '')


# ---------------------------------------------------------------- E4
def resposta():
    pegou = 0; feriu = 0; calou = []
    for seed in range(20):
        l = '\n'.join(luta_(seed, 'fogo', 5, tempo=['chuva'])['log'])
        if 'pega fogo' in l: pegou += 1
        if 'não pega em Bo' in l: feriu += 1; calou.append(l.count('não pega em Bo'))
    diz('E4 na chuva o fogo não pega, e a tela diz por quê uma vez por alvo (20 lutas)', not pegou and feriu > 5 and set(calou) == {1}, f'{feriu} lutas com a frase')


# ---------------------------------------------------------------- E5
def defeito():
    TM.MATERIAL['osso-de-prova'] = dict(nome='osso de prova', base='metal', cat=3, essencia='peso', de='chefe', defeito='pesa')
    import materiais, materiais_defeito as D_
    D_.MAT.setdefault('osso-de-prova', TM.MATERIAL['osso-de-prova'])
    def um(mais, **kw):
        S = luta_(3, None, 5, A_=lambda: [P('Ana', 5, onde=mais, **kw)])
        return '\n'.join(S['log']), S
    l, S = um(dict(materia_de='osso-de-prova', trato=dict(l='a', d=1)))
    diz('E5 a parte de chefe cobra, com o número', 'de fôlego a menos' in l, [x for x in l.split('\n') if 'cobra' in x][:2])
    sem = lambda **k: {f['nome']: f for f in luta.nova([P('Ana', 5, onde=dict(materia_de='osso-de-prova', trato=dict(l='a', d=1), **k)), P('Alt', 5)], [P('Bo', 5)], var=True)['L']}['Ana']['folmax']
    S = luta.nova([P('Ana', 5, onde=dict(materia_de='osso-de-prova', trato=dict(l='a', d=1)))], [P('Bo', 5)], var=True); A.p_abre(S); f = S['L'][0]; cheio = sem(dada=True); com = f['folmax']; A._voz(S, f, 'calar'); mudo_ = f['folmax']; A._voz(S, f, 'acordar')
    diz('E5 o peso tira do fôlego máximo a luta inteira; calada a arma, volta; acordada, tira de novo', (com, mudo_, f['folmax']) == (cheio - 1, cheio, cheio - 1), (cheio, com, mudo_, f['folmax']))
    l2, _ = um(dict(materia_de='osso-de-prova', trato=dict(l='a', d=1), dada=True))
    diz('E5 a peça dada não cobra', 'de fôlego a menos' not in l2)
    l3, _ = um(dict(nucleo_essencia='espinho'))
    diz('E5 o núcleo cobra o defeito, com o número', 'o cabo espinha: -' in l3, [x for x in l3.split('\n') if 'espinha' in x][:1])
    cobraram = []; nada = []
    provas = {'fogo': dict(tempo=['escuro']), 'gelo': {}, 'terra': {}, 'peso': {}, 'espinho': {}, 'tempo': {}, 'sangue': {}}      # a fome só cobra da 5ª rodada em diante: o duelo não chega lá
    for e, kw in provas.items():
        ok = False
        for s in range(12):
            S = luta_(s, None, 5, A_=lambda e=e: [P('Ana', 5, onde=dict(nucleo_essencia=e))], **kw)
            if any('cobra:' in x for x in S['log']): ok = True; break
        (cobraram if ok else nada).append(e)
    diz('E5 os defeitos de luta que se provocam num duelo aparecem', not nada, f'faltou: {nada}' if nada else f'{len(cobraram)} de {len(provas)}')


def _cena_do_defeito(e):
    """a cena que cobra o defeito de e: (os companheiros, os inimigos, a luta, a linha esperada, com o número, e o que se arruma antes)"""
    g = lambda n, cat=3, nv=60, **k: P(n, cat, nv=nv, **k)
    def mago(n, molde, trad, fs): m = padrao(n, 60, molde=molde, maestria={trad: 6}, feiticos=fs, tradicao=trad); veste(m, arma=('adaga', 3), armadura=('couro', 3)); m['var'] = True; return m
    padre = lambda: [mago('Alt', 'clérigo', 'divino', ['cura', 'bênção'])]; dois = lambda: [g('Bo'), g('Bia')]; um = lambda: [g('Bo')]; so = lambda: []; tres = lambda: [g('Bo'), g('Bia'), g('Bel')]
    raio = lambda: [mago('Bo', 'mago', 'arcano', ['raio'])]; amigos = lambda: [g('Alt'), g('Aco')]; longo = lambda S: [f.update(pv=4 * f['pv'], pvmax=4 * f['pvmax']) for f in S['L']]; bebe = lambda S: [f['arma'].update(efeitos=dict(f['arma'].get('efeitos') or {}, vampira=.25)) for f in S['L'] if f['lado'] == 'A']
    fraco = lambda S: S['L'][0].update(pv=int(.2 * S['L'][0]['pvmax']))
    return {'fogo': (so, um, dict(tempo=['escuro']), r'a tocha: -[1-9]\d* na Defesa'), 'gelo': (so, um, {}, r'1 de durabilidade a mais'), 'raio': (so, raio, {}, r'o raio dói [1-9]\d* a mais'), 'água': (so, raio, {}, r'o raio dói [1-9]\d* a mais'),
            'terra': (so, um, {}, r'a fuga leva -6'), 'vento': (so, um, {}, r'-[12] na Defesa'), 'peso': (so, um, {}, r'1 de fôlego a menos'), 'sal': (so, um, {}, r'a cura rende menos: [1-9]\d* de PV', bebe),
            'vazio': (padre, tres, {}, r'a bênção dá [1-9]\d* a menos'), 'luz': (so, um, dict(surpresa='B'), r'brilha, e não há surpresa'), 'som': (so, um, dict(surpresa='B'), r'canta, e não há surpresa'), 'sombra': (so, um, dict(tempo=['calor']), r'dorme inteira'),
            'podridão': (amigos, tres, {}, r'colado, se cura 25% menos', bebe), 'tempo': (so, um, {}, r'1 ação a menos neste turno'), 'sorte': (so, um, {}, r'o próximo golpe tem -4'), 'passagem': (amigos, dois, {}, r'na casa errada', fraco),
            'espinho': (so, um, {}, r'o cabo espinha: -[1-9]\d* de PV'), 'elo': (lambda: [g('Alt', 1, 10)], dois, {}, r'o que cai ao lado dói: Alt: -[1-9]\d* de PV'), 'veneno': (amigos, tres, {}, r'se envenena \([1-9]\d* por rodada\)'),
            'sangue': (so, dois, {}, r'tem sede: a rodada passou sem ferir: -[1-9]\d* de PV'), 'fome': (amigos, tres, {}, r'come 1 de fôlego', longo)}[e]


def defeitos():
    """E5b um por um: a parte de chefe e o núcleo de cada essência, na cena que os cobra, com a linha e o número; a mesma arma dada cala. (a da mente cobra a noite: a conta sai no E12)"""
    import materiais_defeito as D_
    nada = []; falou = []
    for e in TE.E_ORDEM:
        TM.MATERIAL['osso-de-prova'] = dict(nome='osso de prova', base='metal', cat=3, essencia=e, de='chefe', defeito='x'); D_.MAT['osso-de-prova'] = TM.MATERIAL['osso-de-prova']
        for modo, onde in (('parte', dict(materia_de='osso-de-prova', trato=dict(l='a', d=1))), ('núcleo', dict(nucleo_essencia=e)), ('dada', dict(materia_de='osso-de-prova', trato=dict(l='a', d=1), dada=True))):
            arma_ = lambda: P('Ana', 3, nv=60, onde=onde)
            if e in ('silêncio', 'vida', 'mente'):
                semente(5); a = arma_(); a['controla'] = True; S = luta.nova([a, P('Alt', 3)], [P('Bo', 3)], var=True); luta.corre(S, interativo=True); f = S['L'][0]
                ok = 'pesa na língua' in str(G.primeiro('luta.recusa', S, f, ('animar',))) if e == 'silêncio' else A._viva(S['itens'][f['arma']['item']]) if e == 'vida' else bool(A.defeito(S, f, 'mente'))
            else:
                ami, ini, kw, re_, *antes = _cena_do_defeito(e); ok = False
                for s in range(200 if modo != 'dada' else 6):
                    semente(7000 + s); S = luta.nova([arma_()] + ami(), ini(), var=True, **kw)
                    if 'surpresa' in kw: armas_var._cenario(dict(gente={}, itens=dict(itens={})), S, {})
                    for x in antes: x(S)
                    luta.corre(S)
                    if m := next((x for x in S['log'] if re.search(re_, x)), None): ok = True; falou.append(m.strip()); break
            if ok != (modo != 'dada'): nada.append((e, modo))
    TM.MATERIAL.pop('osso-de-prova', None); D_.MAT.pop('osso-de-prova', None)
    diz('E5b cada defeito, da parte de chefe e do núcleo, na cena que o cobra, sai na tela com o número; o da peça dada, não', not nada, nada or f'{len(falou)} linhas')


# ---------------------------------------------------------------- E6
def ordens():
    def nova(e, s=0):
        semente(s); a = P('Ana', 5, e); a['controla'] = True
        S = luta.nova([a, P('Alt', 3)], [P('Bo', 6), P('Bia', 5)], var=True); luta.corre(S, interativo=True); return S
    voltou = 0; ruins = []
    for s in range(60):
        S = nova('tempo', s); luta.ordem(S, 'Ana: atacar Bo'); era = S['ordens'].get('Ana')
        r = tenta(S, 'Ana: chamar tempo e ' + ('recuar', 'folego', 'segurar', 'atacar Bo')[s % 4])
        if r or S['ordens'].get('Ana') != era: ruins.append(('a fila mudou ao chamar', r)); continue
        for _ in range(40):
            st = luta.corre(S, interativo=True)
            if any('não houve' in l for l in S['log']):
                voltou += 1
                o = S['ordens'].get('Ana') or {}
                while o.get('acao') == 'var': o = o.get('antes') or {}
                if o.get('acao') != 'atacar' and S['L'][0]['estado'] == 'pe': ruins.append(('a ordem sumiu', o))
                break
            if st != 'parada': break
            if not S['ordens'].get('Ana'): tenta(S, 'Ana: atacar Bo')
        luta.corre(S)
    diz('E6 chamar tempo devolve a ação e a ordem da fila fica', voltou > 5 and not ruins, ruins[:2] or f'{voltou} voltas')
    ditas = []
    for e, ts in (('terra', ['chamar terra']), ('sal', ['chamar sal']), ('vida', ['chamar vida em Alt']), ('elo', ['chamar elo em Bo']), ('passagem', ['chamar passagem em Bo']), ('sombra', ['chamar sombra em Bo']),
                  ('sorte', ['chamar sorte em Bo']), ('fogo', ['baixar a voz', 'calar a arma', 'acordar a arma'])):
        S = nova(e)
        for t in ts:
            r = tenta(S, 'Ana: ' + t)
            if r and not (e == 'sorte' and 'dado' in r): ditas.append((e, t, r))
        armas_var.p_opcoes; A.p_opcoes(S, S['L'][0]); A.p_linha(S, S['L'][0])
        for _ in range(30):
            if luta.corre(S, interativo=True) != 'parada': break
            tenta(S, 'Ana: atacar Bo')
    diz('E6 os chamados e calar, baixar, acordar são aceitos e a luta acaba', not ditas, ditas[:3] or '')
    S = nova('fogo'); r = tenta(S, 'Ana: chamar fogo'); diz('E6 a voz que não se chama é recusada com a razão', 'fala sozinha' in r, r)


# ---------------------------------------------------------------- E8 a E12 (os achados dos juízes; semente fixa, relógio em cada luta)
def tenta(S, t):
    try: luta.ordem(S, t); return ''
    except SystemExit as x: return str(x)


def _abre(e, cat, pagina):
    semente(11 + cat); S = luta.nova([P('Ana', cat, e), P('Alt', cat)], [P('Bo', cat)], var=True); f = S['L'][0];
    if pagina: f['av_sabe'] = [f'ess/{e}@arma']
    return S, f


def opcoes():
    """E8 toda ordem que a tela lista sai digitada igual (ou explica); sem a página, nada diz o nome"""
    ruins = []; n = 0
    for e in TE.E_ORDEM:
        for cat in (1, 3, 5):
            for pagina in (False, True):
                S, f = _abre(e, cat, pagina); f['controla'] = True
                for _ in range(3):
                    if luta.corre(S, interativo=True) != 'parada': break
                    for o in (A.p_opcoes(S, f) if f['estado'] == 'pe' and not S['fim'] else []):
                        n += 1; C = copy.deepcopy(S); r = tenta(C, 'Ana: ' + o['ordem'])
                        if o['pode'] and r: ruins.append((e, cat, o['ordem'], r))
                        visto = ' '.join([r] + ([] if pagina else [o['nome'], o['ordem'], o['faz'], o['porque'], A.p_linha(C, C['L'][0]).__str__()]))
                        if not pagina and e not in ('tempo',) and re.search(rf'(?<![\wçãéí]){e}(?![\wçãéí])', visto.lower()) and e not in ('vida',): ruins.append((e, cat, 'diz o nome', visto[:120]))
                    tenta(S, 'Ana: atacar Bo')
    diz('E8 as ordens listadas saem digitadas iguais; sem a página a tela não diz o nome', not ruins and n > 100, ruins[:4] or f'{n} ordens digitadas')


def _relogio(seg, fn):
    def toca(*a): raise TimeoutError(f'a luta não acabou em {seg} s')
    era = signal.signal(signal.SIGALRM, toca); signal.alarm(seg)
    try: return fn()
    finally: signal.alarm(0); signal.signal(signal.SIGALRM, era)


def laco():
    """E9 punho contra arco e contra besta, com arma reserva (a corda no pulso): nenhuma luta fica presa"""
    ruins = []
    for tiro in ('arco', 'besta'):
        for s in range(100):
            semente(s)
            a = [veste(padrao('Ana', 60), arma=('espada', 3), arma2=None, armadura=('malha', 3))]; a[0]['equip'].pop('arma')
            b = [veste(padrao('Bo', 60), arma=(tiro, 3), armadura=('malha', 3))]; b[0]['equip']['arma2'] = veste(padrao('x', 60), arma=('espada', 3))['equip']['arma']
            for p in a + b: p['var'] = True; p['mao'] = dict(p.get('mao') or {}, punho=6, **{tiro: 6})
            try: _relogio(5, lambda: luta.corre(luta.nova(a, b, var=True)))
            except TimeoutError: ruins.append((tiro, s))
    diz('E9 punho contra arco e besta com reserva: 200 lutas acabam, cada uma em menos de 5 s', not ruins, ruins[:5])


def pomo():
    """E10 o golpe de pomo que acerta gasta 1 de durabilidade da espada; o que erra e o de corte, não (golpes inteiros, pelo motor)"""
    foi = [0, 0, 0]; ruins = []
    for s in range(80):
        for boca in ('pomo', 'corte'):
            S, f = _abre(None, 3, False); S['r'] = 1; e = next(o for o in S['L'] if o['nome'] == 'Bo'); f['x'], e['x'] = 3, 4; armas_var.av(f).setdefault('modo', {})['espada'] = boca; f['arma']['golpe'] = 'impacto' if boca == 'pomo' else 'corte'
            w = luta.arma_de(S, f); it = S['itens'][w['item']]; era = it['dur'][0]; semente(s); pv = e['pv']; luta.golpe(S, f, e, w); feriu = e['pv'] < pv or e['estado'] != 'pe'; gastou = era - it['dur'][0]
            foi[0 if boca == 'corte' else 1 if feriu else 2] += 1
            if (boca == 'pomo' and feriu and gastou < 1) or ((boca == 'corte' or not feriu) and gastou and 'aparado' not in '\n'.join(S['log'])): ruins.append((s, boca, feriu, gastou))
    diz('E10 o pomo que acerta gasta a espada, em golpe de verdade', not ruins and foi[1] > 10 and foi[2] > 10, ruins[:3] or f'{foi[1]} acertos, {foi[2]} erros')


def consertos():
    """E13 a E15: a sorte não fala com quem já caiu; o elo da lei fala; a lei que não achou o que fazer deixa falar a voz"""
    ruins = []; pagou = crit = 0
    for s in range(60):      # cada crítico do dono cobra uma vez, e diz o número
        semente(300 + s); S = luta.nova([P('Ana', 5, nv=60, onde=dict(nucleo_essencia='sorte'))], [P('Bo', 3, nv=60)], var=True)
        for f in S['L']: f.update(pv=5 * f['pv'], pvmax=5 * f['pvmax'])      # luta longa: mais golpes
        luta.corre(S)
        c = sum('Ana golpeia' in x and 'CRÍTICO' in x and '(' not in x.split(':')[0] for x in S['log']); p = sum('a sorte se paga: o próximo golpe tem -4' in x for x in S['log']); crit += c; pagou += p
        if c != p: ruins.append((s, c, p, [x for x in S['log'] if 'CRÍTICO' in x or 'sorte se paga' in x][:4]))
    diz('E13 o defeito da sorte sai na tela a cada crítico, com o número', not ruins and crit > 10, ruins[:4] or f'{pagou} de {crit}')
    ruins = []; calou = 0; import reacoes; era = reacoes.calada; reacoes.calada = lambda *a: 'a resposta da prova'      # como se a resposta de cada uma estivesse em cena
    for k in TE.E_ORDEM:
        S, f = _abre(k, 5, True); S['r'] = 1; e = next(o for o in S['L'] if o['nome'] == 'Bo'); e['estado'] = 'caido'; e['pv'] = 0; n = len(S['log']); r = A._calou(S, f, e, k, luta.arma_de(S, f)); calou += bool(r)
        if len(S['log']) != n or not r: ruins.append((k, r, S['log'][n:]))
        e['estado'] = 'pe'; A._calou(S, f, e, k, luta.arma_de(S, f))
        if len(S['log']) != n + 1: ruins.append((k, 'de pé não disse'))
    reacoes.calada = era
    diz('E14 nenhuma essência diz que "não pega" em quem já caiu', not ruins and calou == 24, ruins[:3] or '')
    fala = {}
    for cat in (3, 5):
        for s in range(40): fala[cat] = fala.get(cat, 0) + any('batem melhor' in x for x in luta_(500 + s, 'elo', cat, dois=True, A_=lambda: [P('Ana', cat, 'elo', nv=40), P('Alt', cat, nv=40)], B_=lambda: [P('Bo', cat, nv=75), P('Bia', cat, nv=75)])['log'])      # alvos que duram: a frase só sai de quem ficou de pé
    S, f = _abre(None, 5, False); S.pop('av_elo', None); f['arma']['ess_fala'] = ['elo', 3]; A.p_turno(S, f)
    diz('E14 o elo fala na Épica e na Lendária, e na arma que acorda no meio da luta', all(v > 5 for v in fala.values()) and S.get('av_elo'), fala)
    caiu = []
    for k, sinal in (('luz', lambda S, e: __import__('reacoes').esta(S, e, 'marcado')), ('silêncio', lambda S, e: __import__('reacoes').esta(S, e, 'calado')), ('podridão', lambda S, e: (e.get('av') or {}).get('mole'))):
        S, f = _abre(k, 5, True); S['r'] = 1; f['turnos_n'] = 1; armas_var.refaz(S, f); e = next(o for o in S['L'] if o['nome'] == 'Bo'); S['gv'] = dict(crit=False, falha=False, livre=''); A.aess(f)['cegou'] = ['Bo'] * 3
        A.fala(S, f, e, luta.arma_de(S, f), 20, 'tronco')
        if not sinal(S, e): caiu.append(k)
    diz('E15 a lei que não achou o que fazer deixa falar a voz (luz, silêncio, podridão)', not caiu, caiu or '')


def mundo():
    """E12 a fiação do mundo, num mundo de teste: a página chega à ficha da luta, o exame diz o que a arma cobra, o sono da arma que dorme, a peça podre e o conserto"""
    import gera, cria, peso, etapa_variedade, caderno, itens, ato, estado
    q = io.StringIO()
    with contextlib.redirect_stdout(q):
        E = gera.mundo(5)[0]; cria.nasce(E, 'humano', 2, 'fio', 'Prova'); peso.entrada(E); etapa_variedade.entra(E, frentes=('materiais', 'armas_var'))
    eu = estado.eu(E); lug = E['gente'][eu]['lugar']; R = {}
    def pega(**kw):
        antes = set(E['itens']['itens']); estado.aplica(E, 'variedade', [['item', 'nasce', itens.item('arma', 3, familia='espada', dono=eu, **kw)]], onde=lug, texto='nasce')
        i = (set(E['itens']['itens']) - antes).pop()
        with contextlib.redirect_stdout(q): ato.vestir(E, eu, i, None)
        return i
    iv = pega(nucleo_de='x', nucleo_essencia='vida')
    estado.aplica(E, 'variedade', caderno.aprende(E, eu, 'ess/vida@arma', 'x'), onde=lug, quem=[eu], texto='aprende')
    E['relogio']['dia'] += 20
    estado.aplica(E, 'variedade', [['mundo', 'oculto', f'armas_var/usou/{iv}', 'poe', E['relogio']['dia'] - 20], ['mundo', 'oculto', f'armas_var/podre/{iv}', 'poe', 'vampira']], texto='x')
    F = estado.lutador(E, eu)
    R['a ficha leva a página, a arma que dorme e a peça podre'] = 'ess/vida@arma' in (F.get('av_sabe') or ()) and iv in (F.get('av_dorme') or ()) and iv in (F.get('av_podre') or {})
    R['o exame diz o que o núcleo cobra'] = any('cobra de quem a empunha' in l for l in G.junta('peca.mostra', E, E['itens']['itens'][iv], eu))
    im = pega(nucleo_de='y', nucleo_essencia='mente')
    estado.aplica(E, 'variedade', [['mundo', 'oculto', f'armas_var/mente/{eu}', 'poe', [E['relogio']['dia'], im]], ['pessoa', eu, 'sono', 'soma', 9]], texto='x')
    with contextlib.redirect_stdout(q): ato.passa(E, eu, 3, 'dormir', dorme='chao', texto='dorme', para=False)
    R['o defeito da mente cobra sono, com número'] = any('de sono' in str(x.get('soma') or '') or 'sono' in (x.get('soma') or {}) for x in E['turno'].get('conta') or [])
    estado.aplica(E, 'variedade', [['item', iv, 'dur', 'soma', -5]], texto='x'); G.avisa('conserto', E, eu, iv, 5)
    R['o conserto limpa o apodrecido'] = not E['mundo']['oculto'].get(f'armas_var/podre/{iv}')
    R['o mundo segue válido'] = not estado.valida(E)
    ruins = [k for k, v in R.items() if not v]; diz('E12 a fiação do mundo (ficha, exame, sono, conserto)', not ruins, ruins or f'{len(R)} conferências')


# ---------------------------------------------------------------- o arremate (E16 a E22): cada uma falha sem o conserto
def _para(S, n='Bo'): return next(o for o in S['L'] if o['nome'] == n)


def caidos():
    """E16 nenhuma frase de efeito sai de quem já caiu: cada essência em cada nível, e cada jeito, num golpe em quem está no chão morto"""
    ruins = []
    def golpe(S, f, e, fn):
        e['estado'] = 'caido'; e['pv'] = 0; e['chao'] = True; S['gv'] = dict(crit=True, falha=False, livre=''); n = len(S['log']); fn()
        return [x.strip() for x in S['log'][n:] if 'Bo' in x and 'cai' not in x.lower()]
    for k in TE.E_ORDEM:
        for m in (1, 2, 3):
            S, f = _abre(k, 5, True); e = _para(S); S['r'] = 1; f['turnos_n'] = 1; f['x'], e['x'] = 3, 4; f['controla'] = True; A.aess(f)['atravessa'] = True; e['av'] = dict(ferido={'Alt': 1})
            if r := golpe(S, f, e, lambda: A.LEI[k](S, f, e, luta.arma_de(S, f), 20, 'tronco', m, 5)): ruins.append((k, m, r))
    for fam, tf in (('lança', None), ('martelo', None), ('azagaia', 'azagaia'), ('bico', 'bico-de-corvo'), ('adaga', None), ('machado', None)):
        semente(3); a = P('Ana', 3, fam=dict(azagaia='lança', bico='martelo').get(fam, fam)); a['controla'] = True
        if tf: a['equip']['arma']['tipo_fino'] = tf
        S = luta.nova([a, P('Alt', 3)], [P('Bo', 3)], var=True); f, o, e = S['L']; S['r'] = 1; f['turnos_n'] = 1; f['x'], o['x'], e['x'] = 2, 3, 4
        if fam == 'martelo': armas_var.av(f).setdefault('modo', {})['martelo'] = ['tronco', None]
        def bate_():
            if tf == 'azagaia': S['gv']['livre'] = 'o arremesso'
            armas_var.p_golpeou(S, f, e, luta.arma_de(S, f), 20, 'tronco')
        if r := golpe(S, f, e, bate_): ruins.append((fam, r))
    diz('E16 nenhuma frase de efeito sai de quem já caiu (24 essências nos 3 níveis e os jeitos que marcam o alvo)', not ruins, ruins[:5])


def frases():
    """E17 os números e os nomes das linhas da sorte e do tempo; o chamado do tempo diz que a ação a mais não conta"""
    S, f = _abre('tempo', 5, True); f['controla'] = True; S['r'] = 1; armas_var.refaz(S, f); luta.ordem(S, 'Ana: chamar tempo e atacar bo'); r = ' '.join(S['log'][-2:])
    diz('E17 o tempo diz o nome da pessoa (não o digitado) e que a ação a mais não conta', 'Ana faz: atacar Bo' in r and 'a ação a mais não conta' in r and ' ele ' not in r, r)
    S, f = _abre('passagem', 3, True); f['controla'] = True; S['r'] = 1; armas_var.refaz(S, f); luta.ordem(S, 'Ana: chamar passagem em bo'); diz_ = S['ordens']['Ana']['diz']
    diz('E17 a ordem repetida leva o nome da pessoa', diz_ == 'chamar passagem em Bo', diz_)
    vistos = []
    for s in range(40):
        S, f = _abre('sorte', 3, True); semente(s); S['r'] = 1; armas_var.refaz(S, f); A.aess(f)['sorte'] = True; e = _para(S); f['x'], e['x'] = 3, 4; luta.golpe(S, f, e, luta.arma_de(S, f)); vistos += [x for x in S['log'] if 'rola de novo' in x]
    diz('E17 o dado da sorte sai como os outros números (sem ".0")', vistos and not any(re.search(r'\d\.\d', x) for x in vistos), vistos[:2])


def mao_do_mundo():
    """E18 quem o jogador não comanda usa a passagem (atravessa no nível baixo, atira no alto) fora do corredor; e não ergue o malho em quem já entrou por baixo"""
    uso = {}
    for cat, k in ((2, 'aparece do outro lado'), (3, 'a arma atirada')):
        for s in range(30):
            semente(900 + s); S = luta.nova([P('Ana', cat, 'passagem', nv=30), P('Alt', cat, nv=30)], [P('Bo', cat, nv=30), P('Bia', cat, nv=30)], var=True, inicio='longe' if s % 2 else 'perto'); luta.corre(S)
            uso[k] = uso.get(k, 0) + sum(k in x for x in S['log'])
    diz('E18 a passagem na mão do mundo é usada no 2 contra 2 (10 ou mais em 30 lutas, por nível)', len(uso) == 2 and min(uso.values()) >= 10, uso)
    semente(4); b = veste(padrao('Bo', 30, maestria=6), arma=('espada', 3), escudo=3, armadura=('malha', 3)); S = luta.nova([P('Ana', 3, fam='malho', nv=30)], [b], var=True); f, e = S['L']; f['x'], e['x'] = 3, 4; antes = armas_var.p_robo(S, f); e.setdefault('av', {})['nega'] = {'Ana|malho': -20}; S['r'] = 30; depois = armas_var.p_robo(S, f)
    diz('E18 o malho não sobe mais contra quem já entrou por baixo dele', antes and antes[1] == 'erguer' and not (depois and depois[1] == 'erguer'), (antes, depois))


def paginas():
    """E19 a vida devolve mais na Lendária que na Épica; terra e elo dizem que servem em grupo"""
    diz('E19 a vida devolve mais na Lendária que na Épica', A.val('vida', 2, 5) >= 1.5 * A.val('vida', 2, 3), (A.val('vida', 2, 3), A.val('vida', 2, 5)))
    diz('E19 a página da terra e a do elo dizem que servem em grupo', all('Serve em grupo' in A.pagina_txt(k, n) for k in ('terra', 'elo') for n in (1, 2, 3)) and 'Serve em grupo' not in A.pagina_txt('fogo', 1))


def tela():
    """E20 a tela de verdade: a luta aberta como o mundo abre (ato.luta_nova, r=0) e lida por agora.linhas: o que está como possível é aceito digitado tal qual, o "não agora" não serve, NOME não aparece"""
    import gera, cria, peso, etapa_variedade, itens, ato, estado, agora, json
    q = io.StringIO()
    with contextlib.redirect_stdout(q):
        E0 = gera.mundo(5)[0]; cria.nasce(E0, 'humano', 2, 'fio', 'Prova'); peso.entrada(E0); etapa_variedade.entra(E0, frentes=('materiais', 'armas_var'))
    eu = estado.eu(E0); lug = E0['gente'][eu]['lugar']; ruins = []; n = 0; conter = 0
    cen = os.path.join(_TMP.name, 'tela.json'); arq = os.path.join(_TMP.name, 'tela_luta.json')
    json.dump(dict(A=[dict(id='eu'), dict(nome='Alt', nivel=12, veste=dict(arma=['espada', 'Raro']))], B=[dict(nome='Bo', nivel=10, veste=dict(arma=['espada', 'Raro'], escudo='Raro', armadura=['malha', 'Raro'])), dict(nome='Bia', nivel=10, veste=dict(arma=['arco', 'Raro']))]), open(cen, 'w'))
    for fam, mais in (('espada', {}), ('malho', {}), ('lança', dict(tipo_fino='azagaia')), ('espada', dict(nucleo_de='x', nucleo_essencia='passagem')), ('espada', dict(nucleo_de='x', nucleo_essencia='sorte')), ('espada', dict(nucleo_de='x', nucleo_essencia='vida'))):
        E = copy.deepcopy(E0); E['gente'][eu]['maestria'] = {fam: 6, 'punho': 6}; antes = set(E['itens']['itens'])
        estado.aplica(E, 'variedade', [['item', 'nasce', itens.item('arma', 3, familia=fam, dono=eu, **mais)]], onde=lug, texto='nasce')
        with contextlib.redirect_stdout(q): ato.vestir(E, eu, (set(E['itens']['itens']) - antes).pop(), None)
        if os.path.exists(arq): os.remove(arq)
        with contextlib.redirect_stdout(q): ato.luta_nova(E, cen, arq)
        S = json.load(open(ato._arq_luta(arq), encoding='utf-8')); f = next(x for x in S['L'] if x.get('controla'))
        for ligado in (False, True):
            if ligado:
                if not any(o['k'] == 'av/conter' for o in agora.opcoes(S, f)): break
                luta.ordem(S, f"{f['nome']}: conter o jeito")
            txt = '\n'.join(agora.linhas(S))
            if re.search(r'\bNOME\b', txt): ruins.append((fam, 'NOME'))
            if ligado: conter += '`não conter o jeito` não conter o jeito: guarda o fôlego' in txt
            for o in agora.opcoes(S, f):
                if not o['k'].startswith('av') or not o['ordem']: continue
                n += 1; r = tenta(copy.deepcopy(S), f"{f['nome']}: {o['ordem']}")
                if bool(r) == o['pode']: ruins.append((fam, o['ordem'], o['pode'], r or o['porque']))
    diz('E20 a tela aberta como o mundo abre: possível é aceito, "não agora" não serve, NOME não aparece', not ruins and n > 8, ruins[:4] or f'{n} ordens')
    diz('E20 o `conter` ligado diz, no nome e na descrição, que desliga', conter > 0, conter)


# ---------------------------------------------------------------- E7
def medir(n):
    print('essência  nível  duelo(sem->com)  2x2(sem->com)  ganho médio  teto')
    teto = {2: 5, 3: 9, 5: 15}; fora = []
    for e in TE.E_ORDEM:
        for cat, nivel in ((2, 1), (3, 2), (5, 3)):
            r = []
            for dois in (False, True):
                v = []
                for com in (None, e):
                    q = 0
                    for s in range(n):
                        S = luta_(1000 + s, com, cat, dois=dois); q += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
                    v.append(100 * q / n)
                r.append(v)
            g = sum(b - a for a, b in r) / 2
            if g > teto[cat] + 3 or g < -4: fora.append((e, nivel, round(g, 1)))
            print(f'{e:9} {nivel}  {r[0][0]:5.1f} -> {r[0][1]:5.1f}   {r[1][0]:5.1f} -> {r[1][1]:5.1f}   {g:+6.1f}   {teto[cat]}', flush=True)
    print('fora do teto (folga 3) ou abaixo de -4:', fora)


if __name__ == '__main__':
    if sys.argv[1:2] == ['medir']: medir(int((sys.argv[2:] or [200])[0]))
    else:
        for fn in (forma, calada, matriz, resposta, defeito, defeitos, ordens, opcoes, laco, pomo, consertos, mundo, caidos, frases, mao_do_mundo, paginas, tela): fn()
        print(f"{sum(RES.values())}/{len(RES)} em {time.time() - T0:.0f} s"); sys.exit(0 if all(RES.values()) else 1)
