#!/usr/bin/env python3
"""provas_reinos.py — A ETAPA DA VARIEDADE: A PROVA DOS REINOS, a parte dos registros, das cidades, do descobrir e da entrada (reinos.py, reinos_cidades.py; o desenho: 12_reinos.md, §22).      (variedade)

As metas, escritas ANTES de rodar:
  RE1 OS REGISTROS: 4 reinos de fora, 26 cidades (uma que não se visita), 13 pessoas de peso, 7 sinais; o caminho liga só cidade que existe; nenhum segredo no registro público; nenhum nome igual a gente ou lugar do mundo.
  RE2 A ENTRADA: nada nasce em Belogar, a prata fica, a ficha dele fica; sem o marco, o mundo anda igual byte a byte; com ele, o mapa, a história e a capital ficam iguais.
  RE3 O "?": com o caderno vazio, tela nenhuma diz nome de reino, cidade ou pessoa de fora; a notícia que chega escreve a página, e só ela.
  RE4 O RITMO: com 15 áreas pedindo a vez todo dia, na grande e na miúda, os quatro primeiros sinais saem em até 26 semanas, em 10 sementes. Sozinho na fila, em até 8.
  RE5 A LUTA: fora de Vau do Eco, nada muda, dado por dado; ali, 1000 duelos de mago de grau 1, os dois lados iguais, a diferença média até 3 pontos em 100.
  RE6 A PRATA: cada serviço de cidade deixa `prata_total` igual; o penhor e a peça refundida não dão lucro certo.
  RE7 O SERVIÇO: os que vendem sozinhos fazem o que dizem, e recusam sem gastar; a brasa come e morre, a sopa tira e cobra, a colheita chega, a ferida costura.
  RE8 O CUSTO: ninguém acendendo nada, passados os sinais, até 0,03 s e 1,2 KB por semana, fora o lugar que nasce; `mesa` até 200 bytes.
  RE9 OS DOIS ANOS, com tudo ligado (duas pontes e duas cidades, se a parte da vida já existe): `prata_total` igual, nenhum cofre seca, até 0,03 s e 8 KB por dia da área.

  RE10 A BANCADA E A ROTA: a mesma mão em Vale do Corvo e em Bigorna Velha, a Épica sobe até 25 pontos de chance; a melhor rota de mercado, de ida, rende até 6 de prata por bloco.
  RE11 QUEM BATE: 60 dias depois do último sinal, se ele não foi, uma pessoa de fora bate à porta dele, uma vez só.
  RE12 O PREÇO NO MUNDO INTEIRO: o motor todo por 28 dias, com duas pontes e duas cidades acesas: até 0,10 s e 8 KB a mais por dia (só os Reinos: 0,03 s; a marca agora liga as 16 áreas).

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_reinos.py [RE1 RE4 ...]      (sem nome nenhum, só as curtas; `longas`: as que esperam provas_reinos_longas.py; `tudo`: todas)
     python3 provas_reinos.py RE9 inteiro            os dois anos com o mundo inteiro andando junto (uns minutos: em segundo plano)"""
import contextlib, copy, hashlib, io, json, os, pickle, random, secrets, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_reinos_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(12); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, peso, luta, mercado, fila, itens, noticias, ganchos as G, etapa_variedade as V, nomes, tabelas_mundo as M, tabelas_segredo as TS
import reinos as R, reinos_cidades as RC, tabelas_reinos as TR
G.carrega()
RES = {}
def clona(x): return pickle.loads(pickle.dumps(x, 5))      # a cópia de um mundo, três vezes mais depressa que copy.deepcopy, e igual
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
def h(x): return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


_E0 = {}
def mundo(s=5, entra=True, frentes=('reinos',)):
    if s not in _E0: _E0[s] = gera.mundo(s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    E = clona(_E0[s])
    if entra: V.entra(E, frentes=frentes)
    else: estado.da_etapa_registra(E)
    return E, estado.eu(E)
def dia(E, n=1, inteiro=False):
    """passa n dias: o mundo inteiro, ou só a notícia e os reinos (o bastante para o ritmo, cem vezes mais barato)"""
    for _ in range(n):
        estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia')
        if inteiro: q(ato._mundo_vira, E)
        else: noticias.virada(E); R.virada(E)
def descansa(E, pid): p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p)
def acende(E, cid):
    """a cidade existe: pela parte da vida, ou à mão, com o mesmo registro"""
    if cid in E['lugares']: return cid
    f = getattr(R.parte('vida'), 'acorda', None)
    if f: q(f, E, cid)
    if cid not in E['lugares']:
        x = TR.nasce(cid); g = x.pop('gente'); pop = x.pop('pop'); x.pop('id'); n = min(pop, R.cofre(E, x['reino']) // 2)
        estado.aplica(E, 'gera', [['lugar', 'nasce', cid, dict(x, desc=TR.CID[cid]['cheiro'])]], texto='a cidade da prova'); mercado.funda(E, cid, pop, prata=n); estado.aplica(E, 'reino', [R.cofre_ef(x['reino'], -n)], texto='do cofre')
    return cid
def vai(E, pid, cid): acende(E, cid); E['gente'][pid]['lugar'] = cid; descansa(E, pid); return cid


# ---------- RE1 ----------
def re1():
    F = TR.FORA; vis = [c for c in TR.CID.values() if c['visita']]
    diz('RE1 as contas: 4 reinos, 26 cidades (25 que se visitam), 13 pessoas, 7 sinais', (len(F), len(TR.CID), len(vis), len(TR.GENTE), len(TR.SINAIS)) == (4, 26, 25, 13, 7), (len(F), len(TR.CID), len(vis), len(TR.GENTE), len(TR.SINAIS)))
    ruim = [x for L in TR.CAMINHO.values() for a, b, _ in L for x in (a, b) if x not in TR.CID] + [g for g, x in TR.GENTE.items() if x['onde'] not in TR.CID] + [r for r in F if TR.PRIMEIRA[r] not in TR.ACORDA]
    liga = [r for r, L in TR.CAMINHO.items() if {x for a, b, _ in L for x in (a, b)} != {c['id'] for c in vis if c['reino'] == r}]
    diz('RE1 o caminho liga todas as cidades do reino, e só elas', not ruim and not liga, (ruim, liga))
    pub = json.dumps([F, TR.CIDADES, TR.GENTE, TR.HISTORIA, [str(v) for v in TR.PAGINA.values()], TR.SINAIS], ensure_ascii=False, default=str).lower(); S = TS.REINOS
    frases = [v['t'] for v in S['SEGREDO'].values()] + [p for v in S['SEGREDO'].values() for p in v['p']] + list(S['SEGREDO_CIDADE'].values()) + list(S['PESSOA'].values()) + [str(v.get(k)) for v in S['OCULTO'].values() for k in ('segredo', 'vergonha', 'mentira') if v.get(k)] + [v['t'] for v in S['SEGREDO_PONTE'].values()]
    vaza = [f for f in frases if f.lower() in pub]; diz('RE1 nenhum segredo no registro público', not vaza, len(vaza))
    E, _ = mundo(entra=False); fam = {str(x).split(' ')[0].lower() for x in getattr(nomes, 'FAMOSOS', ())}; g = {p['nome'].lower() for p in E['gente'].values()} | {l['nome'].lower() for l in E['lugares'].values() if l.get('nome')}
    arq = os.path.join(RAIZ, 'mundo')
    for n in ('gente.json', 'lugares.json'):
        if os.path.exists(os.path.join(arq, n)):
            d = json.load(open(os.path.join(arq, n), encoding='utf-8')); d = d.get('gente', d.get('lugares', d)); g |= {str(x.get('nome')).lower() for x in d.values() if isinstance(x, dict)}
    rep = [n for n in [c['nome'] for c in TR.CIDADES.values()] + [x['nome'] for x in TR.GENTE.values()] if n.lower() in g or n.split(' ')[0].lower() in fam and ' ' not in n]; diz('RE1 nenhum nome repetido com o mundo, o save e os famosos', not rep, rep)
    diz('RE1 todo serviço da tabela tem cidade, e toda cidade sem serviço cala', set(RC.SERVICO) | set(RC.FORA_DE_USO) | {'marulho'} == set(TR.CID) and all('SÓ AQUI' not in TR.pagina_txt(TR.CID[c]['reino'], 'cid_' + c) for c in RC.FORA_DE_USO))


# ---------- RE2 ----------
def re2():
    import mapa, historia_publica as HP, rivais
    A, pid = mundo(entra=False); B, _ = mundo(entra=False); da = h(A['gente'][pid]); p0 = mercado.prata_do_mundo(A); ng, nl, ni = len(A['gente']), len(A['lugares']), len(A['itens']['itens'])
    E, _ = mundo(); ev = [k for k in E['mundo']['fora']]
    diz('RE2 a entrada: quatro registros, e nada mais em Belogar', sorted(ev) == sorted(R.IDS) and (len(E['gente']), len(E['lugares']), len(E['itens']['itens'])) == (ng, nl, ni) and mercado.prata_do_mundo(E) == p0 and h(E['gente'][pid]) == da and R.prata_total(E) == p0 + 4 * TR.COFRE)
    bruto = len(json.dumps(dict(fora=E['mundo']['fora'], oc={k: v for k, v in E['mundo']['oculto'].items() if k.startswith(('fora/', 'reinos/'))}), ensure_ascii=False).encode()); diz('RE2 o que a entrada põe no save: até 6 KB', bruto <= 6000, f'{bruto} bytes')
    diz('RE2 o mapa, a história e a capital são os de antes', mapa.gera(A) == mapa.gera(E) and HP.escreve(A) == HP.escreve(E) and G.passa('capital', 'vale_do_corvo', E) == 'vale_do_corvo')
    acende(E, 'bigorna_velha'); m1 = mapa.gera(E); h1 = HP.escreve(E); diz('RE2 com uma cidade de fora acesa, o mapa e a tabela dos lugares também', m1 == mapa.gera(A) and 'Bigorna' not in h1, 'mapa' if m1 != mapa.gera(A) else '')
    diz('RE2 a capital de Belogar é uma só', G.passa('capital', 'bigorna_velha', E) == next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'))
    reg = {k: list(v) for k, v in G._REG.items()}; out = []
    for ligado in (True, False):
        X = clona(B); estado.da_etapa_registra(X); G._REG.clear(); G._REG.update(reg if ligado else {})
        dia(X, 6, True); out.append(h({k: v for k, v in X.items() if k != 'versao'}))
    G._REG.clear(); G._REG.update(reg); diz('RE2 sem o marco, seis dias iguais byte a byte com e sem os ganchos', out[0] == out[1])


# ---------- RE3 ----------
def _nomes(): return [f['nome'] for f in TR.FORA.values()] + [c['nome'] for c in TR.CIDADES.values() if c['nome'] not in ('Lanterna', 'Candeia', 'Trigais', 'Juramento')] + [g['nome'] for g in TR.GENTE.values()] + ['Mealheiro', 'Hurdum']
def re3():
    E, pid = mundo(); tela = R.ver(E, pid) + '\n'.join(R.mesa(E) + R.voce(E)); C = [q(R.comando, E, pid, ['ver', x]) for x in ('orvalia', 'grundar', 'xyz', 'mares')]
    diz('RE3 caderno vazio: nenhum nome de fora na tela', not [n for n in _nomes() if n in tela], [n for n in _nomes() if n in tela]); diz('RE3 perguntar o nome não o confirma: a recusa é a mesma', len({c.replace(x, '') for c, x in zip(C, ('orvalia', 'grundar', 'xyz', 'mares'))}) == 1, C[0])
    antes = [R.sabe(E, pid, r) for r in R.IDS]; n = 0
    while n < 250 and not all(R.sabe(E, pid, r) for r in R.IDS): dia(E); n += 1
    diz('RE3 os quatro nomes chegam a ele pela notícia', not any(antes) and all(R.sabe(E, pid, r) for r in R.IDS), f'{n} dias; ' + ' · '.join(f"{TR.FORA[r]['nome']} no {E['gente'][pid]['marca']['caderno'][R.pagina(r)]['d']}" for r in R.IDS if R.sabe(E, pid, r)))
    t = R.ver(E, pid, 'r_grundar'); diz('RE3 ouviu o nome e nada mais: quem manda e o que creem ainda são "?"', '?' in t and 'Hurdum' not in t and 'Malho' not in t)
    dia(E, 200); V_ = R._oc(E, 'reinos/versao') or {}; diz('RE3 a conversa que morreu sai do save', all(k in (E['mundo'].get('noticias') or {}) for k, v in V_.items() if v), len(V_))
    E, pid = mundo(); ef = R.nova(E, 'castro_real' if 'castro_real' in E['lugares'] else next(iter(E['lugares'])), 'a batalha foi aqui', 1, longe='a batalha foi grande', lados={'r_mares': 'a batalha foi deles'}); estado.aplica(E, 'reino', ef, texto='x'); nid = ef[1][2]; nn = dict(E['mundo']['noticias'][nid], _nid=nid)
    acende(E, 'foz_da_penha'); diz('RE3 a mesma notícia muda com a distância e com a terra', [noticias.diz(E, dict(nn, _lid=l), s) for l, s in (('vale_do_corvo', 1), ('vale_do_corvo', 5), ('foz_da_penha', 2))] == ['a batalha foi aqui', 'dizem que a batalha foi grande', 'a batalha foi deles'])


# ---------- RE4 ----------
def re4():
    pior = 0; bom = 0; fora_fila = 0
    for s in range(1, 11):
        for cheio in (True, False):
            E = dict(relogio=dict(semente=s, dia=1, bloco=0), lugares=clona(_leve()['lugares']), gente={}, itens=dict(itens={}, obras={}), turno=dict(perguntas=[], respondidas=[], lutas=[]), mundo=dict(clona(_leve()['mundo']), oculto={G.MARCO: 1, 'entrada/reinos': 1}))
            E['mundo']['fora'] = {r: dict(nome=TR.FORA[r]['nome'], cofre=TR.COFRE, sabido=[], acordou=None) for r in R.IDS}; E['mundo']['oculto']['reinos/sinal'] = 1; O = E['mundo']['oculto']; areas = [f'a{i}' for i in range(15)]; rr = random.Random(s); d4 = None; f0 = 0
            ap = estado.aplica; estado.aplica = _mini
            try:
                for d in range(2, 400):
                    E['relogio']['dia'] = d
                    ordem = areas[:]; rr.shuffle(ordem)
                    if cheio:
                        for mi in (False, True):
                            for a in ordem: _mini(E, '', fila.marca_ef(E, a, 'x', mi) if fila.vez(E, a, mi) else fila.espera_ef(E, a, mi))
                    a = O['reinos/sinal']; R._semana(E)
                    if O['reinos/sinal'] > a and a <= 4 and not O['reinos/saiu']['fila']: f0 += 1
                    if O['reinos/sinal'] > 4: d4 = d; break
            finally: estado.aplica = ap
            sem = (d4 or 9999) / 7
            if cheio: pior = max(pior, sem); fora_fila += f0
            else: bom = max(bom, sem)
    diz('RE4 com 15 áreas na fila, os quatro primeiros saem em até 26 semanas', pior <= 26, f'{pior:.1f} semanas no pior de 10; {fora_fila} de 40 saíram por fora da fila, depois de {R.ESPERA_MAX} semanas de espera'); diz('RE4 sozinho na fila, em até 8', bom <= 8, f'{bom:.1f}')
_LEVE = []
def _leve():
    if not _LEVE: E, _ = mundo(entra=False); _LEVE.append(E)
    return _LEVE[0]
def _mini(E, tipo, ef, **k):
    for x in ef:
        if x[:2] == ['mundo', 'oculto']:
            a, _, b = x[2].partition('.')
            if b: E['mundo']['oculto'].setdefault(a, {})[b] = x[4]
            else: E['mundo']['oculto'][a] = x[4]


# ---------- RE5 ----------
def re5():
    from pessoas import padrao, veste
    def mago(nm): return veste(padrao(nm, 25, molde='mago', maestria={'arcano': 3, 'cajado': 1}, feiticos=['seta', 'faísca', 'escudo'], tradicao='arcano'), armadura=('couro', 1), foco=('cajado', 1))
    def um(sem, dobra, a=mago, b=mago):
        S = luta.nova([a('Ana')], [b('Bia')], var=True); luta.semente(sem)
        if dobra: S['dobra'] = True
        q(luta.corre, S); return S
    n = 1000; c = {True: [0, 0], False: [0, 0]}; igual = 0; eco = 0; um1 = 0
    for i in range(n):
        for d in (False, True):
            S = um(i, d); c[d][0] += S['fim'] == 'A'; c[d][1] += S['fim'] == 'B'
            if d: t = ' '.join(map(str, S['log'])); eco += t.count('o eco repete') + t.count('o eco devolve'); um1 += t.count('a casa o engole')
            elif i < 60: igual += [str(x) for x in S['log']] == _sem(um, i)
    dif = abs(c[True][0] - c[False][0]) / n * 100; lados = abs(c[True][0] - c[True][1]) / n * 100
    diz('RE5 fora de Vau do Eco, 60 lutas iguais dado por dado, com e sem o módulo', igual == 60, igual); diz('RE5 em Vau do Eco, 1000 duelos de mago: a diferença média até 3 pontos', dif <= 3 and eco > 100 and um1 > 100, f'{dif:.1f}; Ana {c[True][0]}, Bia {c[True][1]} (fora dali {c[False]}); o 6 falou {eco} vezes, o 1 {um1}')
    from pessoas import veste as v
    gu = lambda nm: v(padrao(nm, 25), arma=('espada', 1), armadura=('malha', 1), escudo=1); w = {d: sum(um(5000 + i, d, mago, gu)['fim'] == 'A' for i in range(500)) / 5 for d in (False, True)}
    diz('RE5 mago contra guerreiro: o eco move até 5 pontos', abs(w[True] - w[False]) <= 5, f'{w[False]:.1f} -> {w[True]:.1f}')
def _sem(um, i):
    reg = {k: list(v) for k, v in G._REG.items()}
    for k in ('luta.vai_lancar', 'luta.feitico', 'luta.lancou', 'luta.lugar', 'luta.cenario'): G._REG[k] = [x for x in G._REG.get(k, []) if not x[1].__module__.startswith('reinos')]
    try: S = um(i, False); return [str(x) for x in S['log']]
    finally: G._REG.clear(); G._REG.update(reg)


# ---------- RE6 e RE7 ----------
def _rico(E, pid):
    estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', 3000]] + [['pessoa', pid, 'carga.' + b, 'soma', n] for b, n in (('carvão', 5), ('metal:0', 20), ('metal:1', 6), ('sal', 9))] + [['pessoa', pid, 'maestria.forja', 'poe', 4]], texto='a prova o faz rico')
def re67():
    E, pid = mundo(); L = []; ruins = []
    def faz(cid, a, espera=None, prep=None):
        vai(E, pid, cid); prep and prep(); P0 = R.prata_total(E); t = q(RC.servico, E, pid, a.split()) ; igual = abs(R.prata_total(E) - P0) < 1e-6; ok = isinstance(t, str) and not t.startswith('SAIU') and igual and (espera is None or espera()); L.append((cid, ok))
        if not ok: ruins.append((cid, a, str(t)[:160], 'prata' if not igual else ''))
        return t
    acende(E, 'mealha'); estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', 3000]], texto='x'); _rico(E, pid); m = lambda: E['gente'][pid]['marca']; p = E['gente'][pid]
    vis = [c for c in RC.SERVICO if RC.pronto(c)]; mudos = []
    for c in vis: vai(E, pid, c); x = h([E['gente'], E['itens'], E['mundo']]); t = q(RC.servico, E, pid, []); mudos += [c] if not isinstance(t, str) or t.startswith('SAIU') or h([E['gente'], E['itens'], E['mundo']]) != x else []
    diz('RE7 perguntar o preço não gasta nada, em toda cidade', not mudos, mudos)
    poe = lambda k, v: estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.' + k, 'poe', v]], texto='prova')
    faz('altafonte', 'dizimo', prep=lambda: poe('tom', dict(g=3, com=None, dia=1)), espera=lambda: m().get('doze') is not None)
    faz('lume_de_baixo', '5', prep=lambda: poe('claros', [[8, -60]]), espera=lambda: sum(x[0] for x in m()['claros']) == 8 and m()['claros'][-1][1] == E['relogio']['dia']); faz('barra_branca', 'vai')
    faz('mealha', p['nome']); faz('trigais', 'vale_do_corvo'); faz('porta_da_neve', p['nome']); faz('fornalha_do_meio', 'leva', espera=lambda: m().get('brasa611')); faz('candeia', 'come', espera=lambda: m().get('sopa')); faz('livro_de_pedra', p['nome'])
    antes = set(E['itens']['itens']); faz('penhor_da_ribeira', '1', espera=lambda: len(set(E['itens']['itens']) - antes) == 1); iid = next(iter(set(E['itens']['itens']) - antes)); faz('poco_do_eco', iid)
    custo = RC._vencidas(E)[0][2]; vende = [q(mercado.paga_peca, E, pid, E['itens']['itens'][iid]) if hasattr(mercado, 'paga_peca') else None]
    c0 = dict(p.get('carga') or {}); faz('escoria', iid, espera=lambda: iid not in E['itens']['itens']); mat = {k: v - c0.get(k, 0) for k, v in E['gente'][pid]['carga'].items() if v > c0.get(k, 0)}; vm = sum((mercado.C.base(k) or 0) * v for k, v in mat.items()); diz('RE6 arrematar e refundir não dá lucro', vm < custo, f'pagou {custo}, matéria vale {vm:.0f}')
    faz('cordame', 'faz', espera=lambda: m().get('furadas') == 9, prep=lambda: mais_sal(E, 'cordame'))
    estado.aplica(E, 'mestre', [['ferida', pid, 'abre', 'braços', True]], texto='x'); faz('porto_manco', 'costura', espera=lambda: not any(x['grave'] for x in E['gente'][pid]['feridas']) and m().get('mao_de_aco')); q2 = q(RC.servico, E, pid, ['costura']); faz('porto_manco', 'mao', espera=lambda: not m().get('mao_de_aco'))
    diz('RE6 e RE7 cada serviço faz o que diz, e a prata total fica', not ruins, ruins or f'{len(L)} serviços: ' + ', '.join(c for c, _ in L)); diz('RE7 sem a paga, recusa sem gastar', isinstance(q2, str) and q2.startswith('SAIU'))
    # o que não cabe na lista: o Pomar, a jura de linho, o rio
    viz = next(k for k, z in E['gente'].items() if k != pid and z['lugar'] == 'vale_do_corvo' and z['estado'] == 'vivo'); import gente, tabelas as T, fala
    estado.aplica(E, 'mestre', [['pessoa', pid, 'tradicao', 'poe', 'arcano']] + [['pessoa', pid, 'maestria.arcano', 'poe', 6]] + gente.lembra(E, viz, pid, 'tirou o filho dele do poço', 5), texto='prova')
    E['gente'][pid]['atributos'].update({k: 60 for k in E['gente'][pid]['atributos']}); f = next(k for k, v in T.FEITICOS.items() if v['de'] == 'arcano' and v['grau'] == 1 and k not in (E['gente'][pid].get('feiticos') or [])); vai(E, pid, 'pomar_dos_sete'); g0 = E['gente'][pid]['moedas']; t = ''
    for _ in range(9): descansa(E, pid); t = q(RC.servico, E, pid, [f, viz] if not m().get('pomar') else [f])
    diz('RE7 o Pomar ensina sem prata, e a lembrança vai', f in (E['gente'][pid].get('feiticos') or []) and E['gente'][pid]['moedas'] == g0 and m()['estranha'].get(viz, 0) > E['relogio']['dia'] and RC._estranha(E, pid, viz, 'grande', None)[0][0] < 0, t[:140])
    vai(E, pid, 'juramento'); E['gente'][viz]['lugar'] = 'juramento'; tem = RC.pronto('juramento'); P0 = R.prata_total(E)
    if tem: estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.' + R.chave_bem('linho-de-jura'), 'soma', 1]], texto='x')
    t1 = q(RC.servico, E, pid, [viz, 'nunca', 'vender', 'arma', 'ao', 'norte']); ok = R.prata_total(E) == P0 and ('atam o linho' in t1 if tem else 'por enquanto' in t1)
    if not tem: estado.aplica(E, 'mestre', [['mundo', 'oculto', 'reinos/juras', 'poe', {'1': dict(a=pid, b=viz, o='nunca vender arma ao norte', dia=E['relogio']['dia'])}]], texto='a jura, à mão: a matéria é da área 1')
    t2 = q(RC.quebra_jura, E, pid, ['1', viz])
    diz('RE7 a jura de linho ata e cobra', ok and (E['gente'][viz]['marca'].get('fio') or 0) == E['relogio']['dia'] + 14 and not R._oc(E, 'reinos/juras'), (t1[:60], t2[:60])); S = dict(L=[dict(id=viz, folmax=20, fol=20)]); RC._fio(E, S, None); diz('RE7 e o fio tira um quarto do fôlego na luta', S['L'][0]['folmax'] == 15); E['gente'][viz]['lugar'] = 'vale_do_corvo'
    import ceu; ch = ceu.nome; vai(E, pid, 'foz_da_penha'); d = next(k for k in RC.RIO if k in E['lugares']); E['gente'][pid]['carga'] = {}; poe('furadas', 9); ceu.nome = lambda *a, **k: 'limpo'; t1 = q(RC.servico, E, pid, [d]); ceu.nome = lambda *a, **k: 'chuva'; b0 = E['relogio']['dia'] * 6 + E['relogio']['bloco']; t2 = q(RC.servico, E, pid, [d]); ceu.nome = ch
    diz('RE7 o rio só sobe com chuva, e leva', t1.startswith('SAIU') and E['gente'][pid]['lugar'] == d and E['relogio']['dia'] * 6 + E['relogio']['bloco'] - b0 == RC.RIO[d] and m()['furadas'] == 6, (t1[:60], t2[:80]))
    estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.carvão', 'soma', 2]], texto='x')
    if R.parte('leis') and any(x.get('doze_nao') is None for x in (m(),)):
        k = 'dizimo'; vai(E, pid, 'altafonte'); poe('lei_dorme', {'mao_aberta': E['relogio']['dia'] + 9}); diz('RE7 a lei adormecida não pune, e a outra sim', q(R.crime, E, pid, 'mao_aberta', valor=5) == [] and q(R.crime, E, pid, 'sem_registro') not in ([], None)); poe('procurado', None); poe('detido', None)
    # a brasa: posta, dura 28 dias, e o fogo volta ao que era
    vai(E, pid, 'vale_do_corvo'); era = E['lugares']['vale_do_corvo']['preparo'].get('fogo'); poe('brasa611', E['relogio']['dia']); q(RC.poe_brasa, E, pid, []); meio = E['lugares']['vale_do_corvo']['preparo']['fogo']; dia(E, 29); fim = E['lugares']['vale_do_corvo']['preparo']['fogo']; diz('RE7 a brasa sobe o fogo da oficina por 28 dias, e só', (meio, fim) == (4, era), (era, meio, fim))
    poe('brasa611', E['relogio']['dia']); E['gente'][pid]['carga'].pop('carvão', None); dia(E); E['relogio']['bloco'] = 0; x = RC._bloco(E, pid, 'nada', None); diz('RE7 a brasa sem carvão morre', ['pessoa', pid, 'marca.brasa611', 'poe', None] in x, x)
    c1 = E['lugares']['vale_do_corvo']['estoque']['comida']; dia(E, 40); diz('RE7 a colheita comprada chega, e a vila lembra', E['lugares']['vale_do_corvo']['estoque']['comida'] in (c1 + 90, c1 + 180) and any('trigo' in str(x.get('o_que')) for k, z in E['gente'].items() if z.get('lugar') == 'vale_do_corvo' for x in z.get('memoria') or []))
    descansa(E, pid); poe('sopa', E['relogio']['dia']); x = RC._bloco(E, pid, 'pesado', None); diz('RE7 a sopa tira o cansaço do primeiro bloco pesado', ['pessoa', pid, 'cansaco', 'soma', -2] in x); dia(E, 7); diz('RE7 e cobra no sétimo dia', not m().get('sopa') and E['gente'][pid]['corpo']['cansaco'] == 2)
def mais_sal(E, lid): estado.aplica(E, 'mestre', [['estoque', lid, 'sal', 'soma', 60]], texto='x')


# ---------- RE8 e RE9 ----------
NASCE_ = [0]      # os bytes de lugar e gente nascendo, na última medida
def _pesa(E, n, inteiro=False):
    t0 = 0.0; b = 0; ap = estado.aplica; NASCE_[0] = 0
    def conta(E, tipo, ef, **k):
        nonlocal b
        x = ap(E, tipo, ef, **k)
        if x and tipo == 'gera': NASCE_[0] += len(json.dumps(ef, ensure_ascii=False).encode())
        if x: b += len(json.dumps(dict(tipo=tipo, ef=ef, texto=k.get('texto')), ensure_ascii=False).encode())
        return x
    for _ in range(n):
        ap(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia')
        if inteiro: estado_vira(E)
        else: noticias.virada(E)
        estado.aplica = conta; t = time.time()
        try: R.virada(E)
        finally: estado.aplica = ap
        t0 += time.time() - t
    return t0 / n, b / n
def estado_vira(E):
    """o dia do mundo sem os reinos (medidos à parte)"""
    v = R.virada; R.virada = lambda E: None
    try: q(ato._mundo_vira, E)
    finally: R.virada = v
def re8():
    E, pid = mundo(); dia(E, 84); s, b = _pesa(E, 252); b, ng = b - NASCE_[0] / 252, NASCE_[0] / 252; mx = max((len('\n'.join(R.mesa(E)).encode()), 0)); diz('RE8 nada aceso, depois dos sinais: até 0,03 s por dia e 1,2 KB por semana (sem contar a ponte que um lance faz nascer)', s <= 0.03 and b * 7 <= 1200, f'{s * 1000:.1f} ms e {b * 7:.0f} bytes por semana, mais {ng * 7:.0f} de nascimentos'); diz('RE8 a mesa cabe em 200 bytes', mx <= 200, mx)
INTEIRO = 'INTEIRO' in [x.upper() for x in sys.argv[1:]]
def re9():
    if not all(R.parte(x) for x in ('leis', 'mesa', 'vida')): diz('RE9 as quatro partes estão aqui (o resto do RE9 mede com as que há)', False, 'faltam: ' + ', '.join(x for x in ('leis', 'mesa', 'vida') if not R.parte(x)))
    E, pid = mundo(); vai(E, pid, 'vale_do_corvo'); f = getattr(R.parte('vida'), 'abre', None) or getattr(R.parte('vida'), 'abre_ponte', None)
    if f:
        for r in ('r_orvalia', 'r_grundar'): q(f, E, r)
    diz('RE9 as duas pontes nasceram', all((E['lugares'].get(R.ponte(r)) or {}).get('pop') for r in ('r_orvalia', 'r_grundar')))
    for c in ('vau_do_eco', 'porta_da_neve'): acende(E, c)
    P0 = R.prata_total(E); mn = {r: R.cofre(E, r) for r in R.IDS}; T_ = B_ = 0; quebra = None; mesa = 0
    acesas = []
    for d in range(728):
        if d % 14 == 0: E['gente'][pid]['lugar'] = ('vau_do_eco', 'porta_da_neve')[d // 14 % 2]; acesas.append(len([1 for c in ('vau_do_eco', 'porta_da_neve', R.ponte('r_orvalia'), R.ponte('r_grundar')) if (E['lugares'].get(c) or {}).get('pop')]))      # ele vai e vem: nada dorme
        a = R.prata_total(E); s, b = _pesa(E, 1, INTEIRO); T_ += s; B_ += b; descansa(E, pid); z = R.prata_total(E)
        if abs(z - a) > 1e-6 and quebra is None: quebra = (d, a, z)
        mesa = max(mesa, len('\n'.join(R.mesa(E)).encode()))
        for r in R.IDS: mn[r] = min(mn[r], R.cofre(E, r))
    diz('RE9 dois anos com tudo ligado: a prata total é a mesma', quebra is None, quebra or f'{P0:.0f}'); diz('RE9 nenhum cofre seca', min(mn.values()) > 0, {r: (round(mn[r]), round(R.cofre(E, r))) for r in R.IDS})
    diz('RE9 o custo por dia: até 0,03 s e 8 KB', T_ / 728 <= 0.03 and B_ / 728 <= 8000, f'{T_ / 728 * 1000:.1f} ms e {B_ / 728:.0f} bytes (só os eventos da área: o do mercado das quatro acesas mede-o o VI9 de provas_reinos_vida.py); mesa até {mesa}; acesas: de {min(acesas)} a 4'); e = estado.valida(E); diz('RE9 o mundo continua são', not e and mesa <= 200, e[:3])


def re10():
    import oficio
    E, pid = mundo(); p = E['gente'][pid]; estado.aplica(E, 'mestre', [['pessoa', pid, 'maestria.forja', 'poe', 4]], texto='x'); ch = {}
    for l in ('vale_do_corvo', 'bigorna_velha'): vai(E, pid, l); c = q(oficio.conta, E, pid, 3); ch[l] = 100 * oficio.chances(c['mais'] + c['afinidade'], c['contra'])[0]
    d = ch['bigorna_velha'] - ch['vale_do_corvo']; diz('RE10 a Épica na forja mestra: até 25 pontos a mais', 0 <= d <= 25, {k: round(v, 1) for k, v in ch.items()})
    pior = (0, ''); quantas = 0; bens = [b for b in list(M.BENS) + [f'{m}:{c}' for m in M.MATERIAS for c in (0, 1)]]
    for r in R.IDS:
        cs = [TR.PRIMEIRA[r]] + [c for c in ('bigorna_velha', 'penhor_da_ribeira', 'lume_de_baixo', 'barra_grande') if TR.CID[c]['reino'] == r]
        for c in dict.fromkeys(cs):
            acende(E, c); a = R.borda(r); blocos = 5 + {'r_orvalia': 3, 'r_quitania': 2, 'r_grundar': 4, 'r_mares': 3}[r]
            for x, y in ((a, c), (c, a)):
                for b in bens:
                    for n in (5, 20, 60):
                        if E['lugares'][x]['estoque'].get(b, 0) < n: continue
                        p['lugar'] = x; cu = q(mercado.custa, E, x, b, n, pid); p['lugar'] = y; pg = q(mercado.paga, E, pid, b, n, y)
                        cu, pg = [z[0] if isinstance(z, (tuple, list)) else z for z in (cu, pg)]
                        if isinstance(cu, (int, float)) and isinstance(pg, (int, float)): quantas += 1; pior = max(pior, ((pg - cu) / blocos, f'{n} {b} de {x} a {y}: {cu} -> {pg}'))
    diz('RE10 a melhor rota de mercado: até 6 de prata por bloco', pior[0] <= 6 and quantas > 200, f'{pior[0]:.1f} ({pior[1]}), em {quantas} trocas')
def re11():
    E, pid = mundo(); n = 0
    while n < 500 and not R._oc(E, 'reinos/bateu'): dia(E); n += 1
    cx = [x for x in (E['mundo'].get('caixa') or {}).values()] if isinstance(E['mundo'].get('caixa'), dict) else list(E['mundo'].get('caixa') or []); mine = [x for x in cx if x and 'de longe' in str(x)]; b = R._oc(E, 'reinos/bateu'); w = R._oc(E, 'reinos/saiu')['dia']; dia(E, 120)
    diz('RE11 quem bate, bate uma vez, 60 dias ou mais depois do último sinal', bool(b) and b - w >= 60 and len(mine) == 1 and R._oc(E, 'reinos/bateu') == b, (w, b, len(mine)))


def re12():
    """o preço no mundo inteiro: 28 dias do motor todo, sem a etapa e com duas pontes e duas cidades acesas (o que elas produzem, comem e vendem também conta)"""
    out = []
    for lig in (False, True):
        E, pid = mundo(entra=lig); lug = 'vale_do_corvo'
        if lig:
            for r in ('r_orvalia', 'r_grundar'): q(R.parte('vida').abre_ponte, E, r) if R.parte('vida') else None
            for c in ('vau_do_eco', 'porta_da_neve'): acende(E, c)
        ap = estado.aplica; b = [0]
        def conta(E, tipo, ef, **k):
            x = ap(E, tipo, ef, **k)
            if x: b[0] += len(json.dumps(dict(tipo=tipo, ef=ef, texto=k.get('texto'), onde=k.get('onde'), quem=k.get('quem')), ensure_ascii=False).encode())
            return x
        estado.aplica = conta; t = time.process_time()
        try: P0 = R.prata_total(E) if lig else 0; dia(E, 28, True); fica = not lig or abs(R.prata_total(E) - P0) < 1e-6
        finally: estado.aplica = ap
        out.append(((time.process_time() - t) / 28, b[0] / 28, fica))
    (t0, b0, _), (t1, b1, fica) = out
    diz('RE12 o mundo inteiro, com duas pontes e duas cidades: com a etapa inteira ligada, até 0,10 s e 8 KB a mais por dia, e a prata fica', t1 - t0 <= .10 and b1 - b0 <= 8000 and fica, f'{t0 * 1000:.0f} -> {t1 * 1000:.0f} ms; {b0:.0f} -> {b1:.0f} bytes ({b1 - b0:.0f} a mais); prata {"igual" if fica else "MUDOU"}')


LONGAS = ('RE5', 'RE9', 'RE12')      # os 1000 duelos, os dois anos e o mundo inteiro
if __name__ == '__main__':
    pede = [x.upper() for x in sys.argv[1:] if x.upper() != 'INTEIRO']; pede = list(LONGAS) if pede == ['LONGAS'] else pede; t = time.time()
    for n, f in (('RE1', re1), ('RE2', re2), ('RE3', re3), ('RE4', re4), ('RE5', re5), ('RE6', re67), ('RE8', re8), ('RE9', re9), ('RE10', re10), ('RE11', re11), ('RE12', re12)):
        if (n in pede or 'TUDO' in pede) if pede else n not in LONGAS: t1 = time.time(); f(); print(f'       ({n}: {time.time() - t1:.1f} s)', flush=True)
    print(f"{sum(RES.values())} de {len(RES)} certas em {time.time() - t:.0f} s" + ('' if all(RES.values()) else ' · FALHARAM: ' + '; '.join(k for k, v in RES.items() if not v))); sys.exit(0 if all(RES.values()) else 1)
