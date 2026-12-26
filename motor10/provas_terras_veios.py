#!/usr/bin/env python3
"""provas_terras_veios.py — A ETAPA DA VARIEDADE: A PROVA DOS VEIOS, DO TETO, DE QUEM VAI E DOS ACHADOS (terras_veios.py; o desenho: 13_lugares.md, §5, §6, §9, §10 e §16).      (variedade)

As metas, escritas ANTES de rodar:
  T1 O SILÊNCIO: sem o marco, a mesma viagem e a mesma semana saem idênticas byte a byte com o módulo ligado e desligado; nenhum comando nem linha dele.
  T2 A DISPUTA: do boato à cerca em 21 dias; no ano, a disputa leva de 10% a 25% do que há nos veios; calada, com direito de mina ou a meias, 0; o que falta numa boca falta na outra, sempre.
  T3 QUEM VAI: em 20.000 idas, a morte é a dita (±0,5 ponto por grau de perigo), a cura a corta ao meio, a conta fica entre 10% e 80%, e o que saiu torto soma 1; quem sumiu está vivo e se acha nos 6 dias; no sétimo, de 40% a 60% não voltam.
  T4 A FAMÍLIA: morto a mando dele, a casa bate em 2 a 5 dias, com três saídas, e cada uma faz o que diz.
  T5 OS ACHADOS: em 250 mundos de 8 viagens de 3 blocos: o primeiro é a bigorna, um a cada 3 a 5 viagens, nunca dois em 5 dias, nenhum repetido; as 28 verdades, em todas as letras, sem erro, e a viagem não anda sem resposta.
  T6 O TETO: em 3.000 pancadas ruins, nenhum teto sem o pó num bloco anterior; quem fica sozinho sempre tem saída; terra comum e quem escora, nunca; a mina do ano cai uma vez.
  T7 O ACAMPAMENTO (luta.duelos, var=True): um Raro sozinho ganha 80% ou mais; dois Incomuns, de 40% a 85%; quatro Comuns, até 25%.
  T8 O SEGREDO: nenhuma tela do jogador traz a verdade de um achado antes da hora, e o sinal só aparece a quem tem o olho.
  T9 A CONTA DO MUNDO: em cada comando e em cada dia, a prata do mundo é a mesma e `estado.valida` vazio; a virada em até 4 ms; o save cresce menos de 1 KB por semana.

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_terras_veios.py [T1 T5 ...]"""
import collections, contextlib, hashlib, io, json, os, pickle, random, re, secrets, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_terras_veios_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(413); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, peso, viagem, caixa, regiao, gente, caderno, luta, ganchos as G, etapa_variedade as V, tabelas_mundo as M, tabelas_segredo as TS, reinos as R
import terras as Z, terras_veios as X, tabelas_terras_veios as T
G.carrega()
RES = {}; T0 = time.time()
def clona(x): return pickle.loads(pickle.dumps(x, 5))
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
def h(x): return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='a prova')
def cmd(E, n, *pos, **op): r = q(Z.comando, E, estado.eu(E), [n, *pos, *(f'{k}={v}' for k, v in op.items() if v != '')]); return r[0] if isinstance(r, tuple) else r      # pela porta do jogo: terras.comando
def bloco(E, n=1): estado.aplica(E, 'tempo', [['relogio', n]], texto='passa')
def dia(E, n=1):
    for _ in range(n): bloco(E, M.BLOCOS_DIA); X.virada(E)
def aqui(E): eu = estado.eu(E); return [k for k, p in E['gente'].items() if p['lugar'] == E['gente'][eu]['lugar'] and p['estado'] == 'vivo' and k != eu and p.get('papel') != 'criança']
def amigos(E, n=50):
    eu = estado.eu(E); ap(E, ['pessoa', eu, 'moedas', 'soma', 9000], ['pessoa', eu, 'carga.comida', 'soma', 40], *[['pessoa', k, f'afeto.{eu}', 'soma', dict(a=n, r=0)] for k in aqui(E)])
def ermos(E): return [k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo']
ORIG = dict(cabe=X._cabe, serve=X._serve, result=X.resultado, enc=viagem._encontro, chance=T.ACHADO['chance'])
def solta(): X._cabe, X._serve, X.resultado, viagem._encontro = ORIG['cabe'], ORIG['serve'], ORIG['result'], ORIG['enc']; T.ACHADO['chance'] = ORIG['chance']


_B = {}
def mundo(terras=True):
    if not _B:
        E = gera.mundo(5)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); _B['cru'] = pickle.dumps(E, 5); q(V.entra, E, frentes=('reinos', 'alma', 'terras')); _B['v'] = pickle.dumps(E, 5)
    if not terras: E = pickle.loads(_B['cru']); estado.da_etapa_registra(E); return E, estado.eu(E)
    E = pickle.loads(_B['v'])
    return E, estado.eu(E)


# ---------- T1 ----------
def T1():
    def anda(liga):
        global _R
        E, eu = mundo(False); _R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); reg = {k: list(v) for k, v in G._REG.items()}
        if not liga:
            for k in G._REG: G._REG[k] = [x for x in G._REG[k] if x[1].__module__ != 'terras_veios']
        S = []
        ap(E, ['pessoa', eu, 'carga.comida', 'soma', 20])
        for _ in range(3):
            e, b = regiao.estradas(E, E['gente'][eu]['lugar'])[0]; S.append(q(viagem.ir, E, eu, b)); i = 0
            while (E['gente'][eu].get('marca') or {}).get('viagem'):
                S.append(q(viagem.segue, E, eu)); i += 1
                if i > 6: break
        if liga: dia(E, 0); X.virada(E); S += [str(X.mesa_pedacos(E, eu)), str(X.voce(E)), str(X.so_mestre(E)), str(X.retomar(E))]
        else: S += ['[]'] * 4
        G._REG.clear(); G._REG.update(reg); return h(E), h(S), E
    a, b = anda(True), anda(False); E = a[2]
    diz('T1 sem o marco, byte a byte igual', a[:2] == b[:2], a[0][:10]); diz('T1 sem o marco, as portas calam', X.disputa(E, 'grutas_do_vento', 'ferro-cego') == [] and X.manda(E, 'iria', 'olhar', ermos(E)[0]) == [] and X.bateu(E, estado.eu(E), 'grutas_do_vento', 30) == [] and X.soterra(E, estado.eu(E), 'grutas_do_vento', [estado.eu(E)]) == [])


# ---------- T2 ----------
def T2():
    E, eu = mundo(); er = [k for k in ermos(E) if X._povoados(E, k)]; mats = [m for m in T.QUEM_QUER if m not in X._segredo('ESPELHO')]; r = random.Random(2); G2 = [k for k, p in E['gente'].items() if p['estado'] == 'vivo' and not p.get('jogador') and not p.get('rival')]; r.shuffle(G2); n0 = {}
    for i, l in enumerate(er):
        for m in mats:
            n0[l, m] = r.randint(2, 6)
        ap(E, ['lugar', l, 'veios', 'poe', {m: n0[l, m] for m in mats}])
    L = list(n0)[:min(len(n0), len(G2))]; t0 = {}
    for (l, m), k in zip(L, G2): ap(E, Z.oc_ef(f'disputa/{l}|{m}', dict(grau=1, quem=k, dia=1, vila=X._povoados(E, l)[0][0])))
    for d in range(1, 365, 7):
        ap(E, ['relogio', 7 * M.BLOCOS_DIA])
        for l, m in L:
            x = Z.oc(E, f'disputa/{l}|{m}')
            if x: X._corre(E, l, m, x)
        if d == 22: gr = [(Z.oc(E, f'disputa/{l}|{m}') or dict(grau=4 if not X.veio(E, l, m) else 0))['grau'] for l, m in L]
    leva = sum(n0[x] - X.veio(E, *x) for x in L) / sum(n0[x] for x in L); diz('T2 em 21 dias, a cerca', sum(g == 4 for g in gr) > .95 * len(L), f'{sum(g == 4 for g in gr)} de {len(L)} veios'); diz('T2 no ano, de 10% a 25%', .10 <= leva <= .25, f'{leva:.1%}')
    E, eu = mundo(); mat = 'ferro-da-outra-margem'; a, b = X._segredo('ESPELHO')[mat]; ap(E, ['lugar', a, 'veios', 'poe', {mat: 6}], ['lugar', b, 'veios', 'poe', {mat: 6}], *caderno.aprende(E, eu, f'lugar/{b}@{mat}', 'o veio')); X.disputa(E, b, mat); ok = X.disputa(E, a, mat) == [] and len(X._todos(E, 'disputa')) == 1
    for _ in range(40): dia(E); ok = ok and X.veio(E, a, mat) == X.veio(E, b, mat)
    ap(E, ['lugar', b, f'veios.{mat}', 'soma', -1], *X._rendeu(E, E['gente'][eu], b, mat + ':3', 1, None)); ok = ok and X.veio(E, a, mat) == X.veio(E, b, mat); diz('T2 as duas bocas contam igual, e uma briga só', ok, f'{X.veio(E, a, mat)} dos dois lados')
    S = {}
    for modo in ('calado', 'mina', 'meias'):
        E, eu = mundo(); ap(E, ['lugar', b, 'veios', 'poe', {'ferro-cego': 6}]); X.disputa(E, b, 'ferro-cego'); d = Z.oc(E, f'disputa/{b}|ferro-cego'); ap(E, Z.oc_ef(f'disputa/{b}|ferro-cego', dict(d, **{'calado': dict(calado=400), 'mina': dict(mina=400), 'meias': dict(grau=3, meias=1, calado=400)}[modo]))); dia(E, 120); ef = X._rendeu(E, E['gente'][eu], b, 'ferro-cego:3', 5, eu); S[modo] = (X.veio(E, b, 'ferro-cego'), sum(-x[4] for x in ef if x[2] == 'carga.ferro-cego:3'))
    E, eu = mundo(); w = [cmd(E, 'disputa', f'{b}@ferro-cego'), cmd(E, 'disputa', b), cmd(E, 'disputa', 'lugar-nenhum')]; ap(E, *caderno.aprende(E, eu, f'lugar/{b}@ferro-cego', 'o veio')); w.append(cmd(E, 'disputa', f'{b}@ferro-cego')); nl = E['lugares'][b]['nome']
    diz('T2 a recusa da disputa fala o nome do lugar, e "?" da matéria que ele não conhece', nl in w[0] and '(?)' in w[0] and nl in w[1] and '?' not in w[1] and 'ferro-cego' not in w[0] and b not in w[0] + w[1] + w[3] and '(ferro' in w[3].lower() and all(x.startswith('SAIU') for x in w), w)
    ap(E, ['lugar', b, 'veios', 'poe', {'ferro-cego': 6, 'chumbo-mudo': 3}]); X.disputa(E, b, 'ferro-cego'); X.disputa(E, b, 'chumbo-mudo'); [ap(E, Z.oc_ef(f'disputa/{b}|{m}', dict(Z.oc(E, f'disputa/{b}|{m}'), grau=2))) for m in ('ferro-cego', 'chumbo-mudo')]; w = [cmd(E, 'disputa'), cmd(E, 'disputa', f'{b}@?'), cmd(E, 'disputa', f'{b}@ferro-cego')]; diz('T2 com duas brigas, a tela não diz a matéria que ele não conhece, e as duas se abrem', 'chumbo' not in w[0] and f'`{b}@?`' in w[0] and f'`{b}@ferro-cego`' in w[0] and not w[1].startswith('SAIU') and '?' in w[1].split('\n')[0] and not w[2].startswith('SAIU'), w)
    diz('T2 calada, com direito ou a meias: ninguém tira; um quinto, e a metade', S == dict(calado=(6, 0), mina=(6, 1), meias=(6, 2)), S)
    E, eu = mundo(); ap(E, ['lugar', b, 'veios', 'poe', {'ferro-cego': 6}], *caderno.aprende(E, eu, f'lugar/{b}@ferro-cego', 'o veio')); X.disputa(E, b, 'ferro-cego'); v = Z.oc(E, f'disputa/{b}|ferro-cego')['vila']; ap(E, ['pessoa', eu, 'moedas', 'soma', 200]); dia(E, 16); E['gente'][eu]['lugar'] = v; p0 = R.prata_total(E); t = cmd(E, 'disputa'); r2 = cmd(E, 'disputa', 'paga'); diz('T2 pagar o acampamento: o preço dito é o cobrado', 'paliçada' in t and '40 de prata' in t and '40 de prata' in r2 and R.prata_total(E) == p0 and not estado.valida(E), r2[:60])
    dia(E, 7); ap(E, Z.oc_ef(f'disputa/{b}|ferro-cego', dict(Z.oc(E, f'disputa/{b}|ferro-cego'), grau=4, calado=0))); m0 = E['gente'][eu]['moedas']; ef = X._rendeu(E, E['gente'][eu], b, 'ferro-cego:3', 1, eu); ap(E, *ef); diz('T2 na cerca, sem licença, a multa', E['gente'][eu]['moedas'] == m0 - T.DISPUTA['multa'] and R.prata_total(E) == p0)


# ---------- T3 ----------
def T3():
    E, eu = mundo(); amigos(E); k = next(x for x in aqui(E) if E['gente'][x]['papel'] == 'lavrador'); er = {p: next(x for x in ermos(E) if E['lugares'][x].get('perigo') == p) for p in (1, 2, 3) if any(E['lugares'][x].get('perigo') == p for x in ermos(E))}; r = random.Random(3); L = []; ok = True
    for p, l in er.items():
        for se in T.SE:
            c = X.conta(E, k, 'buscar', l, se=se); d = X.conta(E, k, 'buscar', l, se=se, cura=True); n = 20000 // (3 * len(er)); m = sum(X.resultado(r, c, se) == 'morreu' for _ in range(n)) / n; ok = ok and abs(m - c['morre']) < .006 and abs(d['morre'] - c['morre'] / 2) < 1e-9; L.append(f'perigo {p} {se} {m:.1%}')
    diz('T3 a morte dita é a morte havida; a cura a corta ao meio', ok, ' · '.join(L)); diz('T3 o torto soma 1', all(abs(sum(v['torto'].values()) - 1) < 1e-9 for v in T.SE.values()))
    ps = [X.conta(E, x, o, l, nv, se, dz, f, f, c, pr)['p'] for x in aqui(E)[:12] for o in T.ORDEM for l in er.values() for nv in (0, 3) for se in T.SE for dz in T.DIZ for f in (0, 1) for c in (1, 5) for pr in (0, 3)]; diz('T3 a conta entre 10% e 80%', min(ps) >= .10 - 1e-9 and max(ps) <= .80 + 1e-9, f'{len(ps)} contas, de {min(ps):.0%} a {max(ps):.0%}')
    base = pickle.dumps(E, 5); alvo = er[min(er)]; p0 = R.prata_total(E); t = cmd(E, 'manda', k, 'olhar', alvo); diz('T3 a conta sai antes, e nada acontece', 'Chance' in t and 'Não volta mais' in t and 'Custa' in t and not X._todos(E, 'manda') and h(E) == h(pickle.loads(base)))
    # a tela diz as três faixas de quem volta, e elas são as do dado; e diz por que a soma não fecha no chão e no teto
    ruim = []; ND = 6000; por = lambda x: float(x.replace(',', '.')) / 100; viu = set(); lim = {}
    for se in T.SE:
        for o, a in (('olhar', alvo), ('buscar', er[max(er)])):
            F = pickle.loads(base); s = cmd(F, 'manda', k, o, a, se=se); c = X.conta(F, k, o, a, se=se, cat=X._que_bem(F, eu, a, None)[2] if o == 'buscar' else 0); C_ = collections.Counter(X.resultado(r, c, se) for _ in range(ND)); vol = ND - C_['morreu']
            g = re.search(r'Chance: (\d+)%.*Não volta mais: ([\d.]+)%\. .*com metade: (\d+)%\.(?: Se der errado \((\d+)%\))?', s, re.S)
            if not g: ruim.append(s[:200]); continue
            dito = [por(x or '0') for x in g.groups()]; foi = [C_['trouxe'] / vol, C_['morreu'] / ND, C_['meia'] / vol, 1 - (C_['trouxe'] + C_['meia']) / vol]; viu.add(se)
            if max(abs(x - y) for x, y in zip(dito, foi)) > .025 or 'primeiro' not in s: ruim.append((se, o, dito, [round(x, 3) for x in foi]))
    A_, B_ = X._mandar()['entre']
    for p_, no in ((-.60, 'chao'), (.0, 'meio'), (.9, 'teto')):
        v0 = X._mandar()['base']; X._mandar()['base'] = v0 + p_
        try: s = cmd(pickle.loads(base), 'manda', k, 'olhar', alvo)
        finally: X._mandar()['base'] = v0
        so = sum(int(x.replace('−', '-').replace('+', '')) for x in re.findall(r'([+−]\d+) ', s.split('Chance')[1].split('\n')[0])); tot = int(re.search(r'Chance: (\d+)%', s)[1]); lim[no] = (tot, so, 'o mínimo é 10%' in s, 'o máximo é 80%' in s)
    diz('T3 a tela diz a metade um dia tarde, o que dá errado, e que a morte cai primeiro', not ruim and viu == set(T.SE), ruim[:2]); diz('T3 a soma que passa do limite diz o limite', lim['chao'][0] == 10 > lim['chao'][1] and lim['chao'][2:] == (True, False) and lim['meio'][0] == lim['meio'][1] and lim['meio'][2:] == (False, False) and lim['teto'][0] == 80 < lim['teto'][1] and lim['teto'][2:] == (False, True), lim)
    ok = True; onde = {}
    for res in ('trouxe', 'meia', 'nada', 'ferido', 'sumiu', 'morreu'):
        for o in ('olhar', 'riscar', 'buscar', 'guardar', 'trazer', 'descer'):
            E = pickle.loads(base); X.resultado = lambda r, c, se: res; l = next(x for x, y in E['lugares'].items() if y.get('tipo') == 'masmorra') if o == 'descer' else alvo; a = next(x for x in aqui(E) if x != k) if o == 'trazer' else l; t = cmd(E, 'manda', k, o, a, 'vai', leva='remédio:1' if 0 else '')
            if t.startswith('SAIU'): ok = False; onde[res, o] = t; continue
            E['turno']['notas'] = []
            for z in range(9):
                bloco(E, 3 * M.BLOCOS_DIA); X.virada(E)
                ok = ok and R.prata_total(E) == p0
            ok = ok and not estado.valida(E) and not X._todos(E, 'manda') and not X._todos(E, 'sumiu') and bool(E['turno']['notas']) and (E['gente'][k]['estado'] == 'morto') == (res == 'morreu' or res == 'sumiu' and E['gente'][k]['estado'] == 'morto')
    solta(); diz('T3 as seis ordens, os seis fins: a prata, a conta do mundo, e ninguém fica fora para sempre', ok, onde or '')
    E = pickle.loads(base); X.resultado = lambda r, c, se: 'sumiu'; cmd(E, 'manda', k, 'olhar', alvo, 'vai'); s = None; i = 0
    while not s and i < 30: dia(E); i += 1; s = Z.oc(E, f'sumiu/{k}')
    ok = True
    for j in range(T.PROCURA + 1):
        F = clona(E); dia(F, j); F['gente'][eu]['lugar'] = alvo; t = cmd(F, 'busca', k); ok = ok and 'vive' in t and F['gente'][k]['estado'] == 'vivo' and not estado.fora(F, k) and not estado.valida(F)
        if j == T.PROCURA: ok = ok or 'já não' in t
    solta(); diz('T3 quem sumiu se acha vivo nos seis dias', ok)
    E = pickle.loads(base); viv = [x for x, p in E['gente'].items() if p['estado'] == 'vivo' and x != eu][:200]; m = 0
    for x in viv: ap(E, *X._some_ef(E, x, alvo)); X._some_dia7(E, x, dict(onde=alvo, dia=1, de=None)); m += E['gente'][x]['estado'] == 'morto'
    diz('T3 no sétimo dia, a metade', .40 <= m / len(viv) <= .60, f'{m} de {len(viv)}')
    E = pickle.loads(base); c = {}
    for kk in [x for x in Z.REGRA if x not in T.SEM_GOLPE]:
        for se in ('volta', 'insiste'): c[kk, se] = [X._a_regra(E, k, kk, dict(ordem='buscar', se=se, prep=0), random.Random(i)) for i in range(20)]
    diz('T3 o lugar com regra pega quem insiste, e solta quem volta no aviso', any(x for v, w in c.items() if v[1] == 'insiste' for x in w) and not any(x in ('ferido', 'sumiu') for v, w in c.items() if v[1] == 'volta' for x in w if v[0] in ('lingua', 'caldeiras')), {v[0]: sum(bool(x) for x in w) for v, w in c.items() if v[1] == 'insiste' and any(w)}); r = [q(X.COMANDOS[n][0], E, estado.eu(E), [], dict(xis='1')) for n in ('manda', 'fora', 'responde')]; diz('T3 a opção que não existe recusa', all(x.startswith('SAIU não entendi') for x in r))
    E = pickle.loads(base); ap(E, ['pessoa', k, 'marca.terra_foi', 'poe', {alvo: 2}]); c = X.conta(E, k, 'olhar', alvo); t2 = cmd(E, 'manda', k, 'olhar', alvo); diz('T3 quem já foi conhece o lugar, e na terceira pede o dobro', any(x[0] == 'conhece o lugar' for x in c['partes']) and 'pede o dobro' in t2)


# ---------- T4 ----------
def T4():
    E, eu = mundo(); amigos(E); k = next(x for x in aqui(E) if len(X._casa(E, x)) and E['gente'][x]['papel'] == 'lavrador'); alvo = ermos(E)[0]; X.resultado = lambda r, c, se: 'morreu'; cmd(E, 'manda', k, 'olhar', alvo, 'vai'); p0 = R.prata_total(E); d = c = None
    for _ in range(30):
        dia(E)
        if E['gente'][k]['estado'] == 'morto' and d is None: d = E['relogio']['dia']
        c = next(((x, y) for x, y in caixa.abertos(E) if 'a seu mando' in y['pede']), None)
        if c: break
    solta(); dd = E['relogio']['dia'] - (d or 0); diz('T4 a casa bate em 2 a 5 dias, com três saídas', c and T.FAMILIA['vem'][0] <= dd <= T.FAMILIA['vem'][1] and len(c[1]['opcoes']) == 3, f'{dd} dias')
    x = X._casa(E, k)[0]; A, B, C = clona(E), clona(E), clona(E); m = A['gente'][eu]['moedas']; q(caixa.responde, A, c[0], 'a'); custo = int(re.search(r'pagar (\d+)', c[1]['opcoes']['a'])[1]); diz('T4 pagar: o soldo dito, e a prata não some', A['gente'][eu]['moedas'] == m - custo and R.prata_total(A) == p0, f'{custo} de prata')
    q(caixa.responde, B, c[0], 'b'); ok = 'prometeu' in cmd(B, 'fora'); B2 = clona(B); B['gente'][eu]['lugar'] = alvo; ok = ok and 'cabe na manta' in cmd(B, 'busca', k) and 'prometeu' not in cmd(B, 'fora'); a0 = gente.afeto(B2, x, eu)[0]; dia(B2, 16); diz('T4 ir buscar: cumpre-se lá; e a promessa esquecida custa', ok and gente.afeto(B2, x, eu)[0] <= a0 and not Z.oc(B2, f'corpo/{k}'))
    a0 = gente.afeto(C, x, eu)[0]; q(caixa.responde, C, c[0], 'c'); diz('T4 não abrir: a casa inteira fecha a porta', gente.afeto(C, x, eu)[0] <= a0 - 20 and (C['gente'][x]['lugar'] != C['gente'][eu]['lugar'] or 'fechou a porta' in cmd(C, 'manda', x, 'olhar', alvo)))


# ---------- T5 ----------
def T5():
    E, eu = mundo(); sem0 = E['relogio']['semente']; est = [(k, l) for k, l in E['lugares'].items() if l.get('tipo') == 'estrada' and not l.get('fora')]; tot = 0; ok1 = ok5 = okr = True; vistos = {}; r = random.Random(5); d0 = E['relogio']['dia']; ap(E, *gente.lembra(E, 'iria', eu, 'falaram', 1), ['pessoa', 'iria', f'afeto.{eu}', 'soma', dict(a=20, r=0)])
    com = E['mundo']['oculto']; limpo = {k: v for k, v in com.items() if not k.startswith('terras/achado') and not k.startswith('fila')}; base = {k: v for k, v in com.items() if k.startswith('fila')}; ef0 = X.efeitos_entrada; n = 250; idas = []; velhas = clona(E['gente'][eu]['marca'])
    for w in range(n):
        O = E['mundo']['oculto']; [O.pop(k) for k in list(O) if k.startswith('terras/') or k.startswith('fila')]; O.update(clona(base)); E['relogio'].update(semente=1000 + w, dia=20 * (w + 1), bloco=0); O.update({x[2]: x[4] for _, ef, _, _ in X.efeitos_entrada(E) for x in ef}); achou = []
        for v in range(8):
            e, l = r.choice(est); a, b = l['ponta']; E['gente'][eu]['marca']['andou'] = [e]
            for i in range(3):
                L = X._no_bloco(E, eu, dict(fase='anda', estrada=e, sai=a, para=b, feitos=i, longe=3, com=[])); x = Z.oc(E, 'achado_em')
                if L: achou.append((E['relogio']['dia'], x['k'])); vistos[x['k'], x['v']] = 1; X._ap(E, [Z.oc_ef('achado_em', None)], 'a prova')
                E['relogio']['bloco'] += 1
                if E['relogio']['bloco'] == M.BLOCOS_DIA: E['relogio'].update(bloco=0, dia=E['relogio']['dia'] + 1)
            E['relogio']['dia'] += r.randint(1, 4); E['relogio']['bloco'] = r.randint(0, 5)
        tot += len(achou); idas.append(len(achou)); ok1 = ok1 and (not achou or achou[0][1] == T.PRIMEIRO); ok5 = ok5 and all(b[0] - a[0] >= T.ACHADO['vao'] for a, b in zip(achou, achou[1:])); okr = okr and len({k for _, k in achou}) == len(achou)
    diz('T5 o primeiro é a bigorna', ok1); diz('T5 um a cada 3 a 5 viagens', 3 <= 8 * n / tot <= 5, f'um a cada {8 * n / tot:.1f}; {len(vistos)} de 28 verdades vistas'); diz('T5 nunca dois em 5 dias, nenhum repetido', ok5 and okr)
    B, eu = mundo(); ap(B, ['pessoa', eu, 'moedas', 'soma', 400], ['pessoa', eu, 'carga.comida', 'soma', 30], ['pessoa', eu, 'carga.madeira:1', 'soma', 6], ['pessoa', eu, 'carga.metal:0', 'soma', 2], ['pessoa', eu, 'carga.remédio', 'soma', 4], *gente.lembra(B, 'iria', eu, 'falaram', 1), ['pessoa', 'iria', f'afeto.{eu}', 'soma', dict(a=20, r=0)], *caderno.aprende(B, eu, 'mat/prova', 'uma página'), ['pessoa', eu, 'marca.terras', 'poe', dict(folhas={'toca_do_sal': dict(onde='carga', f=1)})])
    viagem._encontro = lambda *a, **k: None; X._cabe = lambda *a: True; X._serve = lambda E, p, v, k: X._veio_achado(E, k) is not None; T.ACHADO['chance'] = 1; lug = B['gente'][eu]['lugar']; e, b = regiao.estradas(B, lug)[0]; S = pickle.dumps(B, 5); ruim = []; feitas = 0; segura = True; vaza = []; V_ = Z.segredo('VERDADES')
    for k in T.ACHADOS:
        for v in (0, 1):
            E = pickle.loads(S); ap(E, Z.oc_ef(f'achado/{k}', v), Z.oc_ef('achado_ult', -20), *[Z.oc_ef(f'achado/{j}', [0, 0, 'a']) for j in T.ACHADOS if j != k]); p0 = R.prata_total(E); t = q(viagem.ir, E, eu, b); a = Z.oc(E, 'achado_em')
            if not a or a['k'] != k or a['v'] != v: ruim.append((k, v, 'não saiu')); continue
            f0 = viagem.minha(E, eu)['feitos']; t2 = q(viagem.segue, E, eu); segura = segura and 'espera a sua resposta' in t2 and viagem.minha(E, eu)['feitos'] == f0; vaza += [(k, v)] * (V_[k][v][0].lower() in t.lower() or (V_[k][v][1].lower() in t.lower()) != bool(a.get('viu')))
            fila = [(pickle.dumps(E, 5), ())]
            while fila:
                s, cam = fila.pop(); F = pickle.loads(s)
                for l, *_ in X._ops(F, Z.oc(F, 'achado_em')):
                    F = pickle.loads(s); r1 = cmd(F, 'responde', l); feitas += 1
                    if r1.startswith('SAIU') or 'viagem.py segue' not in r1 and not Z.oc(F, 'achado_em') or R.prata_total(F) != p0: ruim.append((k, v, cam + (l,), r1[:90])); continue
                    if Z.oc(F, 'achado_em'): fila.append((pickle.dumps(F, 5), cam + (l,))); continue
                    for z in range(10):
                        bloco(F, 7 * M.BLOCOS_DIA); F['gente'][eu]['corpo'] = dict(fome=0, sono=0, cansaco=0); X.virada(F)
                        for x, c in caixa.abertos(F): q(caixa.responde, F, x, sorted(c['opcoes'])[z % len(c['opcoes'])])
                    X.virada(F)
                    if estado.valida(F) or R.prata_total(F) != p0 or Z.oc(F, f'achado_volta/{k}') or Z.oc(F, f'deixou/{k}'): ruim.append((k, v, cam + (l,), 'a volta', estado.valida(F)[:1], R.prata_total(F) - p0))
    solta(); diz('T5 as 28 verdades, em todas as letras, na hora e na volta', not ruim, f'{feitas} respostas' if not ruim else ruim[:4]); diz('T5 a viagem não anda sem resposta', segura); diz('T8 a verdade não sai antes da hora', not vaza, vaza or '')


# ---------- T6 ----------
def T6():
    E, eu = mundo(); L = [k for k in E['lugares'] if E['lugares'][k].get('tipo') == 'ermo' and X._fechado(E, k)]; lid = L[0]; r = random.Random(6); S = pickle.dumps(E, 5); ok = True; caiu = 0; po = None; E['gente'][eu]['lugar'] = lid
    s0, d0 = X.soterra, None; X.soterra = lambda *a, **k: ['caiu']
    for _ in range(3000):
        ag = estado.agora(E); m = r.randint(0, 20); esc = r.random() < .2; x = X.bateu(E, eu, lid, m, esc)
        if x == ['caiu']: caiu += 1; ok = ok and po is not None and po < ag and m >= 10 and not esc; po = None; ap(E, Z.oc_ef(f'teto/{lid}', None))
        elif x: po = ag
        if r.random() < .6: E['relogio']['bloco'] += 1
        if E['relogio']['bloco'] >= M.BLOCOS_DIA: E['relogio'].update(bloco=0, dia=E['relogio']['dia'] + 1)
    ab = next(k for k in ermos(E) if not X._fechado(E, k)); ok2 = not any(X.bateu(E, eu, ab, 30) for _ in range(50)); X.soterra = s0; diz('T6 nenhum teto sem o pó antes', ok and caiu > 100, f'{caiu} quedas'); diz('T6 a céu aberto, ou com escora, nunca', ok2)
    import caca
    E = pickle.loads(S); E['gente'][eu]['lugar'] = lid; ap(E, ['pessoa', eu, 'marca.caca', 'poe', dict(ermo=lid, com=[], alvo='metal:1')]); E['turno']['dados'] = [dict(quem=eu, passou=False, contra=40, total=5)]; diz('T6 a terra comum nunca cai', X._depois_da_coleta(E, eu, lid) == [])
    # sozinho: a saída que sempre há
    saiu = tot = 0
    for lg in L + [k for k in E['lugares'] if E['lugares'][k].get('tipo') == 'masmorra']:
        E = pickle.loads(S); E['gente'][eu]['lugar'] = lg if E['lugares'][lg]['tipo'] == 'ermo' else E['gente'][eu]['lugar']; ap(E, Z.oc_ef('soterra', dict(lid=lg, dentro=[eu], fora=[], falta=T.SOTERRA['falta'], folego=T.SOTERRA['folego'], t=estado.agora(E), n=0, ouviram=0))); i = 0; tr = X._tranca(E)
        while X._teto(E) and i < 20: cmd(E, 'soterrado', 'cava', 'escuro'); i += 1
        tot += 1; saiu += E['gente'][eu]['estado'] == 'vivo' and i <= 9 and bool(tr) and not estado.valida(E)
    diz('T6 sozinho e longe, cavar no escuro sempre sai', saiu == tot, f'{saiu} de {tot}')
    E = pickle.loads(S); E['gente'][eu]['lugar'] = lid; ap(E, Z.oc_ef('soterra', dict(lid=lid, dentro=[eu], fora=[], falta=9, folego=12, t=estado.agora(E), n=0, ouviram=0))); i = 0
    while X._teto(E) and i < 20: cmd(E, 'soterrado', 'bate' if not i else 'cala'); i += 1
    diz('T6 bater chama gente, e calar espera', E['gente'][eu]['estado'] == 'vivo' and i <= 8, f'{i} blocos')
    E = pickle.loads(S); ks = [k for k in aqui(E)][:2]; E['gente'][eu]['lugar'] = lid; ap(E, *[['pessoa', k, 'lugar', 'poe', lid] for k in ks if 0], *[y for k in ks for y in X._some_ef(E, k, lid)], Z.oc_ef('soterra', dict(lid=lid, dentro=ks, fora=[eu], falta=9, folego=12, t=estado.agora(E), n=0, ouviram=1)), ['pessoa', eu, 'carga.madeira:1', 'soma', 9]); i = 0
    while X._teto(E) and i < 20: cmd(E, 'soterrado', 'cava', 'escora'); i += 1
    diz('T6 de fora, ele cava e tira os dois', all(E['gente'][k]['estado'] == 'vivo' and not estado.fora(E, k) for k in ks) and i <= 5, f'{i} blocos'); n = 0; mort = vv = 0; ok = True
    for s in (1, 2, 3):
        E = pickle.loads(S); E['relogio']['semente'] += s; an = 0; tm = 0.
        for d in range(364):
            b = X._teto(E); bloco(E, M.BLOCOS_DIA); X._teto_anda(E); X._mina_cai(E); a = X._teto(E)
            if a and not b: an += 1; g = a['dentro']; ok = ok and 3 <= len(g) <= 6
            if b and not a: mort += sum(E['gente'][k]['estado'] == 'morto' for k in b['dentro']); vv += len(b['dentro']); ok = ok and not any(estado.fora(E, k) for k in b['dentro'] if E['gente'][k]['estado'] == 'vivo')
        ok = ok and an == 1 and not estado.valida(E)
    diz('T6 a mina do ano: uma por ano, de 3 a 6, e acaba', ok, f'{mort} de {vv} ficaram')


# ---------- T7 ----------
def T7():
    from pessoas import padrao, veste
    import tabelas_criaturas as TC
    E, eu = mundo(); r = random.Random(7); luta.semente(7)
    def H(c, i): return veste(padrao(f'homem {i}', TC.REF[c]), arma=('espada', c), armadura=('malha', c), escudo=c)
    def B():
        out = []
        for d in X.guarda_do_acampamento(E, 'x', 'y', dict(quem='z'), r): v = d.pop('veste'); out.append(veste(padrao(d.pop('nome'), d.pop('nivel'), molde=d.pop('molde'), **d), arma=(v['arma'][0], 0), armadura=(v['armadura'][0], 0)))
        return out
    x = {(c, n): luta.duelos(lambda: [H(c, i) for i in range(n)], B, 70, inicio='longe', var=True)[0] for c, n in ((2, 1), (1, 2), (0, 4))}
    diz('T7 o acampamento: um Raro, dois Incomuns, quatro Comuns', x[2, 1] >= 80 and 40 <= x[1, 2] <= 85 and x[0, 4] <= 25, x)
    ap(E, ['lugar', 'grutas_do_vento', 'veios', 'poe', {'ferro-cego': 6}], *caderno.aprende(E, eu, 'lugar/grutas_do_vento@ferro-cego', 'o veio')); X.disputa(E, 'grutas_do_vento', 'ferro-cego'); dia(E, 15); E['gente'][eu]['lugar'] = 'grutas_do_vento'; t = cmd(E, 'disputa', 'ataca'); d = Z.oc(E, 'disputa/grutas_do_vento|ferro-cego'); p = estado.arq_abre(d['luta']); S = json.load(open(p, encoding='utf-8')); t1 = cmd(E, 'disputa', 'acerta'); S['fim'] = 'A'; json.dump(S, open(p, 'w', encoding='utf-8')); q(ato.luta_roda, E, p, []); t2 = cmd(E, 'disputa', 'acerta'); diz('T7 o ataque abre a luta de verdade, e a vitória cala a disputa por uma estação', 'O OUTRO LADO' in t and 'não acabou' in t1 and 'lenha' in t2 and Z.oc(E, 'disputa/grutas_do_vento|ferro-cego')['calado'] > E['relogio']['dia'] + 80 and not estado.valida(E))


# ---------- T9 ----------
def T9():
    E, eu = mundo(); amigos(E); a = aqui(E); er = ermos(E); p0 = R.prata_total(E); ap(E, ['lugar', 'grutas_do_vento', 'veios', 'poe', {'ferro-cego': 6, 'azougue-velho': 4}]); X.disputa(E, 'grutas_do_vento', 'ferro-cego'); X.disputa(E, 'grutas_do_vento', 'azougue-velho'); tam = lambda: len(json.dumps(X._oculto(E), ensure_ascii=False).encode()) + sum(len(json.dumps((p.get('marca') or {}).get(k), ensure_ascii=False)) for p in E['gente'].values() for k in ('some', 'terra_foi') if (p.get('marca') or {}).get(k)); b0 = tam(); ts = []; ok = True; ap(E, ['pessoa', eu, 'moedas', 'soma', 20000]); p0 = R.prata_total(E); morr = 0; linha = 0
    for d in range(364):
        if d % 20 == 0:
            for k in a:
                if len(X._fora_ja(E, eu)) >= 2: break
                if E['gente'][k]['estado'] == 'vivo': cmd(E, 'manda', k, _R.choice(['olhar', 'buscar', 'riscar']), _R.choice(er), 'vai', se=_R.choice(['volta', 'insiste', 'larga']))
        bloco(E, M.BLOCOS_DIA); t = time.perf_counter(); X.virada(E); ts.append(time.perf_counter() - t); linha = max(linha, len(' · '.join(X.mesa_pedacos(E, eu)).encode()))
        for x, c in caixa.abertos(E): q(caixa.responde, E, x, _R.choice(sorted(c['opcoes'])))
        if d % 13 == 0: ok = ok and R.prata_total(E) == p0 and not estado.valida(E)
    ts.sort(); diz('T9 um ano com gente fora e veio disputado: a prata e a conta do mundo', ok and R.prata_total(E) == p0 and not estado.valida(E)); diz('T9 a virada em até 4 ms', sum(ts) / len(ts) < .004, f'média {1000 * sum(ts) / len(ts):.2f} ms, a pior {1000 * ts[-1]:.0f} ms'); diz('T9 o save cresce menos de 1 KB por semana', (tam() - b0) / 52 < 1024, f'{(tam() - b0) / 52:.0f} bytes por semana; os pedaços da MESA, até {linha} bytes')


TODAS = dict(T1=T1, T2=T2, T3=T3, T4=T4, T5=T5, T6=T6, T7=T7, T9=T9)
if __name__ == '__main__':
    for n in ([x for x in sys.argv[1:] if x in TODAS] or TODAS):
        t = time.time(); TODAS[n](); solta(); print(f'       ({n}: {time.time() - t:.1f} s)', flush=True)
    ruim = [k for k, v in RES.items() if not v]; print(f'\n{len(RES) - len(ruim)} de {len(RES)} certas em {time.time() - T0:.0f} s' + (f'; FALHAM: {ruim}' if ruim else '')); sys.exit(bool(ruim))
