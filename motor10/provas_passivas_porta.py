#!/usr/bin/env python3
"""provas_passivas_porta.py — a área 9, cada passiva da porta ao efeito, numa cópia do save: aprende-se pelo comando (o feito nasce da luta, a lição do mestre), o dom do corpo se conta pelo que o jogo chama
(a luta por ato.luta_nova e luta_fecha, o bloco por ato.passa, a missão, a dose), o mundo é gravado e relido, e o efeito prometido se vê na luta aberta ou no estado gravado. Nenhum campo da passiva é posto à mão.
Uso: python3 provas_passivas_porta.py"""
import contextlib, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_porta_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
_R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, ato, luta, itens, oficio, leitura, missoes, viagem, regiao, etapa_variedade, ganchos as G, passivas as P, passivas_renda as PR, tabelas_passivas as TP
leitura.linhas = lambda *a, **k: []; viagem._risco = lambda *a, **k: ''      # as chances que a tela ensaia: aqui ninguém as lê, e custam segundos por luta
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))      # o mesmo conteúdo, sem o recuo das linhas
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)      # a fera do quadro de missões, que a virada ensaia em dezenas de lutas (outra área): sem isto, 40% do tempo é dela
FALHAS = []; T0 = time.process_time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        try: r = fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)
    return r if r is not None else b.getvalue()


def cmd(*c):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): P.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)


E = calado(estado.carrega); CRU = pickle.dumps(E)
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('passivas',))
EU = estado.eu(E); CASA = E['gente'][EU]['marca'].get('oficina_propria') or E['gente'][EU]['lugar']; V0 = set(estado.valida(E)); estado.grava(E); BASE = pickle.dumps(estado.carrega())


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def le(b=None): E = pickle.loads(b or BASE); estado.da_etapa_registra(E); return E
def relido(E): estado.grava(E); return estado.carrega()
def dele(E): return E['gente'][EU]
def pas(E): return P.pas(dele(E))
def sao(E): dele(E)['corpo'].update(fome=0, sono=0, cansaco=0)
def amanha(E): ap(E, ['relogio', estado.M.BLOCOS_DIA - E['relogio']['bloco']])
def peca(E, dono, *a, **k): it = itens.item(*a, **k); it.update(dono=dono, feito_por=EU); ap(E, ['item', 'nasce', it]); return f"i{E['itens']['seq']:04d}"
def rico(E, n=250): de = max((k for k, q in E['gente'].items() if q['estado'] == 'vivo' and k != EU), key=lambda k: E['gente'][k]['moedas']); ap(E, ['pessoa', de, 'moedas', 'soma', -n], ['pessoa', EU, 'moedas', 'soma', n])


_n = [0]
def briga(E, B, seed, A=(), ordem=None):
    """a luta pela porta do jogo: ato.luta_nova, corre, ato.luta_fecha. Devolve (a luta como abriu, a luta no fim, a tela)"""
    _n[0] += 1; arq = os.path.join(_TMP.name, f'c{_n[0]}.json'); la = os.path.join(_TMP.name, f'l{_n[0]}.json')
    with open(arq, 'w') as f: json.dump(dict(A=[dict(id=EU)] + list(A), B=B), f)
    _R.seed(seed); luta.D = luta.Dados(seed); t0 = calado(ato.luta_nova, E, arq, la)
    if not os.path.exists(la): raise RuntimeError(t0)
    abriu = json.load(open(la)); S = json.load(open(la)); S['ordens'].update({lutador(S)['nome']: ordem} if ordem else {}); t = calado(luta.corre, S); fim = calado(ato.luta_fecha, E, S, la); return abriu, S, ' '.join(map(str, (t0, t, S.get('log') or '', fim, E['turno'].get('notas'))))
duro = lambda n, nv: dict(nome=n, nivel=nv, molde='guerreiro', veste=dict(arma=['espada', 'Rara'], armadura=['malha', 'Rara']))
homem = lambda n, nv=10, arma=('espada', 'Comum'), **k: dict(dict(nome=n, nivel=nv, molde='guerreiro', veste=dict(arma=list(arma), armadura=['couro', 'Comum'])), **k)
def lutador(S): return next(f for f in S['L'] if f.get('id') == EU)


def tenta(b, cena, n=40, seed=100):
    """a mesma cena até n vezes, do mesmo estado gravado: a primeira que dá o que se procura"""
    for i in range(n):
        E = le(b); estado.grava(E); r = cena(E, seed + i)
        if r: return r
    return None


print('P1 · as treze regras: o comando, a gravação, o efeito')
FEZ = {}
def aprende(K, antes=None):
    """a passiva pelo comando, com o mestre do mundo ou pelo feito que o jogo escreveu; devolve o estado gravado"""
    T = TP.REGRA[K]['ganha']; me = T.get('mestre'); E = le(antes); sao(E); rico(E)
    q = next((k for k in sorted(E['gente']) if me and k != EU and P._vivo(E, k) and E['gente'][k].get('papel') in me['papel'] and P._tem_regra(E, k, K) and (not me['mao'] or (E['gente'][k].get('maestria') or {}).get(me['mao'][0], 0) >= me['mao'][1])), None)
    if K in pas(E)['feito']: estado.grava(E); r = [cmd('aprende', K)]
    elif q:
        ap(E, ['pessoa', EU, 'carga.comida', 'soma', 6]) if K == 'lei_fogo' else None; dele(E)['lugar'] = E['gente'][q]['lugar']; estado.grava(E); r = [cmd('aprende', K, f'de={q}', 'blocos=8') for _ in range(4)]
    else: estado.grava(E); r = [cmd('aprende', K)]
    E = estado.carrega(); ok = K in pas(E)['regra']; FEZ[K] = pickle.dumps(E) if ok else None
    if not ok: confere(False, f'{K} se aprende pelo comando: {r[-1][1][:160]}')
    return FEZ[K]


def viz(E): return next(k for k in PR._gente(E, CASA, (EU,)) if (E['gente'][k].get('nivel') or 1) >= 3)
# o Ferro não Mata o Pai: ferido pela obra da própria mão, e vivo
def da_peca(E, s):
    q = viz(E); i = peca(E, q, 'arma', 1, familia='espada'); [ap(E, ['item', k, 'uso', 'poe', None]) for k, x in E['itens']['itens'].items() if x.get('dono') == q and x.get('uso') == 'arma']; ap(E, ['item', i, 'uso', 'poe', 'arma']); E['gente'][q]['nivel'] = 30; return briga(E, [dict(id=q)], s)
def colhe(K, cena, n=60):
    def f(E, s): cena(E, s); return pickle.dumps(E) if K in pas(E)['feito'] and P._vivo(E, EU) else None
    b = tenta(None, f, n)
    if not b: confere(False, f'o feito de {K} nasce da luta'); return None
    return aprende(K, b)
def sara(E): [ap(E, ['ferida', EU, 'sara', 0]) for _ in list(dele(E)['feridas'])]
def cura(b): E = le(b); sara(E); dele(E)['pv'] = estado.pv_max(dele(E)); sao(E); return pickle.dumps(relido(E))
if b := colhe('ferro_pai', da_peca):
    b = cura(b); quedas = [0, 0]
    for s in range(24):
        E = le(b); a, S, t = da_peca(E, 700 + s); f = lutador(S)
        if f['estado'] != 'pe' and not any(f"{f['nome']} {x} até cair" in t for x in ('sangra', 'queima')): quedas[0] += 1; quedas[1] += 'ferro não mata o pai' in t and P._vivo(relido(E), EU)
    confere(quedas[0] >= 2 and quedas[0] == quedas[1] and lutador(a)['pas'].get('ferro_pai'), f'ferro_pai: das {quedas[0]} vezes que a obra dele o derrubou, caiu firme e vivo em {quedas[1]}')
forte = [duro('Bruto', 40), duro('Bruta', 36)]
if b := colhe('barganha_chao', lambda E, s: briga(E, [duro('Um', 30), duro('Dois', 26)], s, A=[duro('Amigo', 28), duro('Outro', 24)]), 90):
    def f(E, s):
        a, S, t = briga(E, forte, s); m = pas(relido(E)); return (E, m, t) if m.get('escolhe') else None
    r = tenta(cura(b), f, 60)
    if r:
        E, m, t = r; vivo = P._vivo(E, EU); K = m['escolhe']['L'][0]; c = cmd('perde', K); E = estado.carrega(); confere(vivo and c[0] and K in pas(E)['perdeu'], f'barganha_chao: não morreu, e o preço se paga pelo comando: {c[1][:90]}')
    else: confere(False, 'barganha_chao: o golpe que mata cobra a barganha')
if b := colhe('ferro_primeiro', lambda E, s: briga(E, [duro('Um', 32), duro('Dois', 26)], s, A=[duro('Amigo', 28)]), 60):
    def f(E, s):
        d0 = {i: x['dur'][0] for i, x in E['itens']['itens'].items() if x.get('dono') == EU and x.get('dur')}; a, S, t = briga(E, forte, s)
        E2 = relido(E); q = [E2['itens']['itens'][i]['nome'] for i, d in d0.items() if d and i in E2['itens']['itens'] and E2['itens']['itens'][i]['dur'][0] == 0]
        return (q, t) if 'se parte no lugar de' in t and P._vivo(E2, EU) else None
    r = tenta(cura(b), f, 30); confere(r and r[0], f'ferro_primeiro: a peça se parte no lugar dele, e gravada está partida {r and r[0]}')
if b := aprende('dor_depois'):
    r = tenta(cura(b), lambda E, s: (lambda x: (len(lutador(x[1]).get('pas_dor') or []), len(dele(relido(E))['feridas'])) if 'apanha e não sente' in x[2] and P._vivo(E, EU) else None)(briga(E, [duro('Um', 32)], s)), 40)
    confere(r and r[1] >= r[0] >= 1, f'dor_depois: a leve não pesa na luta, e depois dela está aberta no estado gravado {r}')
if b := aprende('um_por_vez'):
    r = tenta(cura(b), lambda E, s: (lambda x: x[2].count('O que não coube em') or None)(briga(E, [homem(f'H{i}', 9) for i in range(5)], s, A=[homem('Amigo', 12)])), 30); confere(r, f'um_por_vez: o segundo de perto entra um terço a menos, e o que não coube vai ao aliado ({r} vezes)')


def obra(E, familia='adaga', cat=0):
    """uma obra dele na bancada, aberta pelo jogo"""
    dele(E)['lugar'] = CASA; ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in ((f'metal:{cat}', 9), ('carvão', 9), ('couro:0', 5), ('madeira:0', 5), (f'madeira:{cat or 1}', 3), (f'couro:{cat or 1}', 3), ('comida', 9))]); t = calado(oficio.forjar, E, EU, itens.item('arma', cat, familia=familia), blocos=0); return next(reversed(oficio.obras_de(E, EU)), None), t
if b := aprende('suor_reza'):
    E = le(b); sao(E); o, t = obra(E); dele(E)['mana'] = 3; E = relido(E); calado(ato.passa, E, EU, 1, 'forjar', esforco='pesado', texto='malho', para=False); E = relido(E); confere(o and dele(E)['mana'] == 5, f"suor_reza: um bloco de malho, e a Mana gravada vai de 3 a {dele(E)['mana']}")
E = le(); quem = next((k for k in sorted(E['gente']) if P._vivo(E, k) and k != EU and P._tem_regra(E, k, 'sonho_ferro')), None)
def ve(E, s): ap(E, ['pessoa', EU, 'carga.erva:2', 'soma', 2]); briga(E, [dict(id=quem)], s); return pickle.dumps(relido(E)) if P._vivo(E, EU) and 'sonho_ferro' in pas(E)['visto'] else None
if quem and (b := tenta(None, ve)) and (b := aprende('sonho_ferro', b)):      # visto em cena, e o chá
    E = le(b); dele(E)['corpo'].update(sono=6); bem = next(f'{n}:{x["cat"]}' for n, x in sorted(__import__('tabelas_materiais').MATERIAL.items()) if (__import__('essencias')._material(n) or {}).get('essencia')); ap(E, ['pessoa', EU, 'carga.' + bem, 'soma', 1]); estado.grava(E); r = cmd('travesseiro', bem); r2 = cmd('travesseiro', bem); E = estado.carrega()
    confere(r[0] and 'No sonho, duas' in r[1] and not r2[0] and dele(E)['corpo']['sono'] < 6, f'sonho_ferro: visto em cena e aprendido pelo chá; o sonho diz duas essências, uma vez por semana ({r[1][:90]!r})')
else: confere(False, f'sonho_ferro: quem o tem no mundo, e o chá ({quem})')
if b := aprende('troca_palma'):
    E = le(b); dele(E)['lugar'] = CASA; bem = max((k for k in E['lugares'][CASA]['estoque'] if k in ('comida', 'lenha', 'metal:0', 'madeira:0')), key=lambda k: E['lugares'][CASA]['estoque'][k]); i = peca(E, EU, 'arma', 2, familia='espada'); estado.grava(E); n0 = dele(E)['carga'].get(bem, 0); r = [cmd('troca', i, bem) for _ in range(2)]; E = estado.carrega()
    confere(r[1][0] and dele(E)['carga'].get(bem, 0) > n0 and E['itens']['itens'][i]['dono'] is None, f'troca_palma: dito o preço, a segunda vez troca: {r[1][1][:80]}')
def torta(E, s):
    _R.seed(s); peca(E, EU, 'arma', 0, familia='adaga'); obra(E, 'machado', 2)
    for _ in range(12):
        for o in list(oficio.obras_de(E, EU)): sao(E); calado(oficio.continua, E, EU, o, 6)
    return pickle.dumps(relido(E)) if [i for i in pas(E).get('abaixo') or {} if E['itens']['itens'].get(i, {}).get('dono') == EU] else None
b = tenta(None, torta, 40); confere(b, 'erro_guardado: a obra que sai abaixo fica guardada na memória dele')
if b and (b := aprende('erro_guardado', b)) and (b := tenta(b, torta, 40, 300)):      # a primeira torta ficou na parede do mestre: é o preço; a segunda é a dele
    E = le(b); L = [i for i in pas(E).get('abaixo') or {} if E['itens']['itens'].get(i, {}).get('dono') == EU]
    r = cmd('pendura', L[0]) if L else (False, 'não há obra torta'); confere(r[0], f'erro_guardado: {r[1][:120]}')
if b := aprende('deixa_um'):
    E = le(b); erm = E['lugares'][CASA]['vizinhos'][0]; bem = next(k for k in ('madeira:2', 'erva:2', 'metal:2', 'couro:2')); ap(E, ['lugar', erm, 'coleta.' + bem, 'soma', 2 - (E['lugares'][erm].get('coleta') or {}).get(bem, 0)]); ef = G.junta('coleta.rendeu', E, dele(E), erm, bem, 1, EU); estado.aplica(E, 'coletar', ef + [['lugar', erm, 'coleta.' + bem, 'soma', -1]], texto='colhe')
    E = relido(E); E['relogio']['dia'] += 61; calado(P.virada, E); E = relido(E); confere(E['lugares'][erm]['coleta'][bem] == 2, f'deixa_um: o último que ficou volta em 60 dias ({bem}, {erm})')
est, outro = next((e, o) for e, o in regiao.estradas(le(), CASA) if not le()['lugares'][e].get('fechada'))
def estrada(b, seed, chuva=None):
    """parte de verdade, de onde ele mora"""
    E = le(b); dele(E)['lugar'] = CASA; sao(E); E['lugares'][est].update(bando=12, perigo=5); E['lugares'][est].pop('passa', None); E['relogio']['semente'] = seed; ceu = estado.da_etapa('ceu'); velho = ceu.nome
    if chuva is not None: ceu.nome = lambda *a: 'chuva' if chuva else 'limpo'      # o tempo que faz, não o código em prova
    try:
        calado(viagem.ir, E, EU, outro); enc = None
        for _ in range(8):
            v = dele(E)['marca'].get('viagem'); enc = (v or {}).get('encontro')
            if not isinstance(v, dict) or v['fase'] != 'anda': break
            sao(E); calado(viagem.segue, E, EU)
    finally: ceu.nome = velho
    return relido(E), enc
if b := aprende('sai_chuva'):
    n = [sum((estrada(x, 500 + i, True)[1] or {}).get('tipo') == 'bando' for i in range(8)) for x in (b, None)]; confere(n[0] == 0 and n[1] >= 1, f'sai_chuva: com chuva, {n[0]} bandos em 8 partidas (sem ela, {n[1]})')
if b := aprende('lei_fogo'):
    r = None; X = le(); sai, longa, chega = next((l, e, o) for l in sorted(X['lugares']) if X['lugares'][l].get('pop') for e, o in regiao.estradas(X, l) if X['lugares'][e]['longe'] >= 4 and not X['lugares'][e].get('fechada'))
    for i in range(30):
        E = le(b); dele(E)['lugar'] = sai; sao(E); dele(E)['corpo']['sono'] = 7; ap(E, ['pessoa', EU, 'carga.comida', 'soma', 40]); E['relogio'].update(semente=300 + i); E['lugares'][longa].update(bando=12, perigo=5); calado(viagem.ir, E, EU, chega); v = dele(E)['marca'].get('viagem') or {}
        if v.get('fase') != 'anda': continue
        dele(E)['corpo'].update(sono=9, cansaco=9); calado(viagem.acampa, E, EU, 3); v = dele(E)['marca'].get('viagem') or {}
        if (v.get('encontro') or {}).get('tipo') == 'bando':
            estado.grava(E); r = cmd('senta'); E = estado.carrega(); v = dele(E)['marca']['viagem']
            if r[0]: break
    confere(r and r[0] and v['fase'] == 'anda' and v.get('lei_ate', 0) > estado.agora(E), f'lei_fogo: o bando chega ao fogo, senta e come, e a lei fica gravada até o sol ({r and r[1][:90]!r})')
import alma
E = le(CRU); calado(etapa_variedade.entra, E, frentes=('alma', 'passivas')); nos = next((l for l in sorted(E['lugares'], key=lambda l: l != CASA) if E['lugares'][l].get('pop') and alma.novelos(E, l)), None)
if nos:
    dele(E)['lugar'] = nos; calado(alma.m_novelo, E, EU, [nos, 'c', 'pagou do seu'], {}); calado(P.virada, E); b = aprende('fiel_balanca', pickle.dumps(relido(E)))
    if b:
        E = le(b); L = [l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and alma.novelos(E, l)]; ok = None
        for l in L:
            N = alma.novelos(E, l)[0]
            if not E['mundo']['oculto'].get(f'novelo/{l}'): ap(E, ['mundo', 'oculto', f'novelo/{l}', 'poe', dict(k=N['k'], pids=[N['papeis'][x] for x in 'ABC'], passo=0, dia=E['relogio']['dia'])])      # o nó vai à rua
            if E['mundo']['oculto'].get(f'novelo/{l}'): dele(E)['lugar'] = l; estado.grava(E); ok = cmd('julga', l, 'a'); E = estado.carrega(); break
        confere(ok and ok[0] and not E['mundo']['oculto'].get(f'novelo/{l}'), f'fiel_balanca: o terceiro caminho dá o feito, e a sentença fecha o nó na hora ({ok and ok[1][:70]!r})')
else: confere(False, 'há um nó de gentes no mundo')
confere(sum(1 for v in FEZ.values() if v) == len(TP.REGRA), f'aprendidas pelo comando: {sum(1 for v in FEZ.values() if v)} de {len(TP.REGRA)} {[K for K in TP.REGRA if not FEZ.get(K)]}')

print('P2 · os onze dons do corpo: a conta pelo que o jogo faz, o grau pela virada, o efeito')
def vive(K, dia, ate=None, limite=400):
    """dias de vida até o primeiro grau: `dia(E, i)` é o que ele faz no dia; a virada da área conta e sobe"""
    E = le(); n = 0
    for i in range(limite):
        sao(E); sara(E) if K != 'cicatriz' else None; dele(E)['pv'] = estado.pv_max(dele(E)); dia(E, i); n = i + 1
        if not P._vivo(E, EU): return None, n
        amanha(E); calado(P.virada, E)
        if (pas(E)['vida'].get(K) or {}).get('g'): return relido(E), n
    return None, n
def mostra(K, ok, texto): confere(ok, f'{K}: {texto}')
def bloco(E, *a, **k): return calado(ato.passa, E, EU, *a, texto='prova', para=False, **k)
fogo = [dict(nome='Dragonete', bicho='dragão', nivel=8)]
def dia_forja(E, i):
    if not oficio.obras_de(E, EU): obra(E)
    bloco(E, 1, 'forjar', esforco='pesado')
E, n = vive('mao_brasa', dia_forja); mostra('mao_brasa', E and lutador(briga(E, [homem('Um')], 1)[0])['pas'].get('mao_brasa') == 1, f'{n} dias de forja, e a luta abre com o dom')
def tres(E, i):
    dele(E)['lugar'] = CASA; ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in (('metal:0', 4), ('carvão', 4), ('couro:0', 2), ('madeira:0', 2))]); calado(oficio.forjar, E, EU, itens.item('arma', 0, familia='adaga'), blocos=9)
    for _ in range(3):
        for o in list(oficio.obras_de(E, EU)): sao(E); calado(oficio.continua, E, EU, o, 6)
E, n = vive('ferro_so', tres, limite=60)
if E: v = pas(E)['vida']['ferro_so']; mostra('ferro_so', v['g'] == 1 and v.get('tipos'), f'{n} dias de obras do mesmo tipo: {v}'[:200])
else: mostra('ferro_so', False, 'não subiu com as obras')
import caca
def missao(E, i):
    for mid, m in sorted(E['mundo']['missoes'].items(), key=lambda x: x[1].get('prazo') or 0):
        if m['estado'] != 'aberta' or m.get('tipo') != 'entrega' or mid in FEITAS or m.get('trama') or not (m.get('colhe') or m.get('leva') and P._vivo(E, m['de'])): continue
        FEITAS.add(mid); dele(E)['lugar'] = m['onde']; a = calado(missoes.toma, E, EU, mid)
        if m.get('colhe'): calado(caca.coletar, E, EU, m['alvo'], m.get('ermo'), 4)
        else: dele(E)['lugar'] = E['gente'][m['de']]['lugar']
        DIZ.append((a, calado(missoes.entrega, E, EU, mid)))
        if E['mundo']['missoes'][mid]['estado'] == 'cumprida': return
    calado(missoes.virada, E)
DIZ = []; FEITAS = set(); E, n = vive('palavra_vale', missao, limite=60)
if E: dele(E)['lugar'] = CASA; m0 = dele(E)['carga'].get('comida', 0); estado.grava(E); r = cmd('fia', 'comida', '2'); E = estado.carrega(); mostra('palavra_vale', r[0] and dele(E)['carga'].get('comida', 0) == m0 + 2 and pas(E).get('fiado'), f'{n} missões entregues, e a loja fia: {r[1][:90]!r}')
else: mostra('palavra_vale', False, f'não subiu {str(DIZ)[:900]}')
def apanha(E, i):
    if dele(E)['feridas']: sara(E); return
    if i % 2 == 0: briga(E, [duro('Um', 24)], 40 + i)
E = None
for t in range(4):
    _t = t; E, n = vive('cicatriz', lambda E, i: apanha(E, i + 97 * _t), limite=30)
    if E: break
if E:
    a = briga(E, [homem('Um', 13, (dict(corte='espada', ponta='lança', contusão='maça', impacto='maça').get(pas(E)['vida']['cicatriz']['alvo'][-1][0].split(':')[1], 'maça'), 'Comum'))], 5)[0]; x = lutador(a); mostra('cicatriz', x['pas'].get('cicatriz') == 1 and x['pas_x'].get('causas'), f"{n} dias, feridas saradas, e a luta abre com a causa lembrada {x['pas_x'].get('causas')}")
    S = json.loads(json.dumps(a)); f = lutador(S); c0 = P._fixo(S, f, 'coragem'); [e.update(estado='morto') for e in S['L'] if e['lado'] == 'B']; mostra('cicatriz', c0 == P._fixo(S, f, 'coragem') - 2, 'e o custo se cobra: a coragem dele leva −2 com a causa de pé à frente')
else: mostra('cicatriz', False, 'não subiu')
E, n = vive('mao_matou', lambda E, i: briga(E, [homem(f'V{j}', 2) for j in range(2)], 60 + i), limite=90); mostra('mao_matou', E and lutador(briga(E, [homem('Um')], 1)[0])['pas'].get('mao_matou'), f'{n} dias de luta')
def solta(E, s):      # a luta em que alguém se rende e ninguém morre pela mão dele
    n0 = (pas(E)['vida'].get('mao_poupa') or {}).get('n', 0); dele(E)['pv'] = estado.pv_max(dele(E)); sara(E); sao(E); briga(E, [homem(f'V{j}', 10) for j in range(3)], s, A=[homem(x, 20) for x in ('Amigo', 'Outro', 'Mais')], ordem=dict(acao='segurar'))
    if not P._vivo(E, EU) or (pas(E)['vida'].get('mao_poupa') or {}).get('n', 0) <= n0: return None
    amanha(E); calado(P.virada, E); return pickle.dumps(relido(E))
b = BASE; n = 0; E = None
while b and n < 5 and not E:
    b = tenta(b, solta, 60, 1000 * n + 160); n += 1
    if b and pas(le(b))['vida']['mao_poupa']['n'] >= TP.VIDA['mao_poupa']['passos'][0]:      # chegou à conta: um dom novo por vez, a virada o dá
        E = le(b)
        for _ in range(30):
            if pas(E)['vida']['mao_poupa'].get('g'): break
            amanha(E); calado(P.virada, E)
        E = relido(E) if pas(E)['vida']['mao_poupa'].get('g') else None; break
if E:
    r = tenta(pickle.dumps(E), lambda E, s: (lambda S: sum(1 for b in S['L'] if b['lado'] == 'B' and b['estado'] == 'rendido') or None)(briga(E, [homem(f'V{j}', 5) for j in range(3)], s)[1]), 20); mostra('mao_poupa', r, f'{n} dias de luta, e quem fugiria se rende ({r})')
else: mostra('mao_poupa', False, 'não subiu')
E, n = vive('sono_chao', lambda E, i: bloco(E, 1, 'dormir', dorme='chao'))
def dormiu(E, o): dele(E)['corpo'].update(sono=9, cansaco=12, fome=0); bloco(E, 1, 'dormir', dorme=o); E = relido(E); return dele(E)['corpo']['sono']
if E: b = pickle.dumps(E); x = (dormiu(le(b), 'chao'), dormiu(le(), 'cama'), dormiu(le(), 'chao')); mostra('sono_chao', x[0] == x[1] < x[2], f'{n} noites, e o chão descansa como a cama (sono que fica: {x})')
else: mostra('sono_chao', False, 'não subiu')
def mina(E, i): dele(E)['lugar'] = next(k for k, l in E['lugares'].items() if l['tipo'] in ('masmorra', 'mina', 'gruta')); bloco(E, 1, 'esperar')
E, n = vive('olho_fundo', mina); mostra('olho_fundo', E and pas(E)['vida']['olho_fundo']['g'] == 1 and P.tem(E, dele(E), 'olho_fundo') == 1, f'{n} dias debaixo da terra')
import alquimia, bichos
def bebe(E, i): dele(E)['pv'] = 5; ap(E, ['pessoa', EU, 'carga.cura:0', 'soma', 2]); [DIZ.append(calado(alquimia.beber, E, EU, 'cura:0')) for _ in range(2)]; bloco(E, 1, 'descansar', esforco='descanso')
E, n = vive('sangue_amargo', bebe); mostra('sangue_amargo', E and P.rende_fora(E, dele(E), 'poção')[0] == .8 if hasattr(P, 'rende_fora') else bool(E), f'{n} dias de duas poções, e a poção rende 20% a menos {str(DIZ[-1:])[:120] if not E else ""}')
lobo = 'lobo'
E, n = vive('cheiro_deles', lambda E, i: briga(E, bichos.bando(lobo, random.Random(i), n=1), 260 + i), limite=40); mostra('cheiro_deles', E and lutador(briga(E, [homem('Um')], 1)[0])['pas_x'].get('especie') == lobo, f'{n} dias de caça a {lobo}, e a luta abre com a espécie lembrada')
def voto(E, i):
    if not P._voto_aceso(dele(E)): DIZ.append(calado(__import__('dons').jura_faz, E, EU, 'nome_calado'))
    bloco(E, 1, 'esperar')
E, n = vive('voto_velho', voto); mostra('voto_velho', E and lutador(briga(E, [homem('Um')], 1)[0])['pas'].get('voto_velho'), f'{n} dias de voto {str(DIZ[-1:])[:200] if not E else ""}')
E = estado.carrega(); confere(not set(estado.valida(E)) - V0, 'o mundo vale no fim')

print(f"{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} · {time.process_time() - T0:.0f}s de processador"); sys.exit(1 if FALHAS else 0)
