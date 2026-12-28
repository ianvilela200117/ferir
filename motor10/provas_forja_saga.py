#!/usr/bin/env python3
"""provas_forja_saga.py — A ETAPA DA VARIEDADE, ÁREA 4 (parte 2): A PROVA DA SAGA DA MÍTICA (forja_saga.py, tabelas_forja_saga.py; areas/04_oficios.md, seção 4).      (variedade)

As metas, escritas antes de rodar:
  S1  o dado de verdade (20 000 por linha) bate com a conta exata dentro de 1 ponto; +292 quase solta, +324 perto de 8% de nascer, +343 perto de 40%, +360 perto de 86%
  S2  a obra inteira pelo oficio.continua: para em 9, 18, 27, 36, 45, 54 e 62; não anda sem resposta; responder duas vezes recusa; nasce a peça; o save vale
  S3  a obra comum não muda (nunca 6 pela escada)
  S4  presença e modo saem sempre, para 24 x 24 essências; a partida ganha da inteira
  S5  500 fichas sorteadas: os três preços têm peso; a pessoa mostrada está viva
  S6  cada preço: o que se perde se perde no evento e sai dito
  S7  nasce, não se vende, o mesmo fogo e lugar se recusam, desfaz, volta a valer, sem chave órfã
  S8  60 anos de rival: no máximo 1 por saga dele, nunca dois fogos nem lugares, nunca antes de 2 anos sem rumor
  S9  vigília perdida uma vez: nada; duas seguidas: menor; morte no meio não derruba o dia
  S10 o quadro e as recusas não dizem o que se esconde
  S11 o raio na 1ª rodada, o fogo velho sem perder durabilidade, o medo do sopro; sem o marco, nada
  S12 varredura: centenas de comandos da saga sorteados, com gravação, relógio e mais de 5 anos, sem exceção e com o save valendo
  S14 o fogo parado pela linha de comando (2, 3, 4 e 7 blocos), o que a saga perde no meio, e o preço que se diz antes e se cobra uma vez
  S15 a varredura curta: comandos sorteados em volta da saga acesa, e a obra que fecha como está, nas Caldeiras
  S17 a chance dita é a que rola, em cada preço e em cada saída de cada vigília; o que sai é o que a tela disse
  S18 os quatro fins: a peça, o núcleo e o que a tela diz; o que se soltou se vence e abre outra saga
  S19 cada fogo e cada porta pela linha de comando: o custo e o que se apaga antes, e só isso depois
  S20 a saga inteira por comandos sorteados, com o relógio além dos prazos: nada caro sem um comando antes que o diga
  S21 em grade: deixar o fogo morrer, ou deixá-la se soltar, nunca rende mais do que a obra comum
Nada toca o save: a pasta do mundo é uma temporária. Uso: python3 provas_forja_saga.py [s1 .. s21]"""
import contextlib, copy, io, json, os, random, re, secrets, sys, tempfile, time, pickle

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_forja_saga_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(17); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import gera, estado, oficio, teste, itens, luta, pessoas, ganchos as G, etapa_variedade as V
import forja_alta as FA, forja_saga as S, tabelas_forja_saga as TS, tabelas_segredo as SG, ceu, marcas_var, essencias as ES

json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))      # o mundo temporário se grava sem recuo: o mesmo dado, na metade do tempo
FALHAS = []; T0 = time.time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


with contextlib.redirect_stdout(io.StringIO()):
    BASE, _ = gera.mundo(3); V.entra(BASE, frentes=())
PID = next(k for k, p in sorted(BASE['gente'].items()) if p['estado'] == 'vivo' and sum(1 for x in BASE['gente'].values() if x['lugar'] == p['lugar']) > 3)
estado.aplica(BASE, 'heranca', [['pessoa', PID, 'jogador', 'poe', True]], texto='prova')
LID = BASE['gente'][PID]['lugar']; OUTRO = sorted(k for k, p in BASE['gente'].items() if k != PID and p['lugar'] == LID and p['estado'] == 'vivo')[0]
LUGARES = dict(rocha=LID, sinos=LID, brejo=LID); SG.OFICIOS['SAGA_LUGARES'] = dict(LUGARES)      # no mundo de prova os lugares são o dele
ceu.nome = lambda *a, **k: 'chuva'


_PRONTOS = {}


def mundo(forte=True, **carga):
    """o mundo de prova, com o ferreiro pronto: (E, id do núcleo)"""
    k = (forte, tuple(sorted(carga.items())))
    if k in _PRONTOS: return pickle.loads(_PRONTOS[k])      # o mesmo mundo, já montado: uma cópia nova a cada chamada
    E = copy.deepcopy(BASE); p = E['gente'][PID]
    if forte:
        for a in p['atributos']: p['atributos'][a] = 100
    nid = f"i{E['itens']['seq'] + 1:04d}"
    c = {'ferro-mãe:6': 4, 'metal:2': 8, 'carvão': 30, **carga}
    estado.aplica(E, 'gera', [['pessoa', PID, 'maestria.forja', 'poe', 8], ['pessoa', PID, 'moedas', 'soma', 900], ['pessoa', PID, 'fama', 'soma', 20]]
                  + [['pessoa', PID, 'carga.' + k, 'soma', n] for k, n in c.items()]
                  + [['item', 'nasce', itens.item('nucleo', 5, 'núcleo de prova', de='elemental-do-fogo', dono=PID)]], onde=LID, texto='a oficina de prova')
    _PRONTOS[k] = pickle.dumps((E, nid)); return pickle.loads(_PRONTOS[k])


def diz(E, *a):
    try: return S.c_saga(E, list(a)), True
    except SystemExit as x: return str(x), False


def abre_tudo(E, nid, preco=None, fogo='velho'):
    d = E['gente'][PID]
    estado.aplica(E, 'gera', [['pessoa', PID, 'marca.brasa611', 'poe', 1]], onde=LID, texto='a brasa')
    for c in (('abre', 'arma', 'espada'), ('porta', 'materia', 'ferro-mãe'), ('porta', 'nucleo', nid), ('fogo', fogo, 'vai'), ('porta', 'fogo', fogo), ('porta', 'lugar', 'rocha', 'vai'), ('porta', 'lugar', 'rocha', 'vai'), ('porta', 'lugar', 'rocha', 'vai')):
        diz(E, *c)
    k = preco or S.tres_precos(E, PID)[0]
    diz(E, 'porta', 'preco', k); diz(E, 'porta', 'palavra', 'todos')
    return k


def descansa(E):
    g = E['gente'][PID]; ef = [['pessoa', PID, k, 'soma', -g[k]] for k in ('sono', 'cansaco', 'fome') if g.get(k)]
    if g['pv'] < estado.pv_max(g): ef.append(['pessoa', PID, 'pv', 'soma', estado.pv_max(g) - g['pv']])
    if ef: estado.aplica(E, 'mestre', ef, onde=LID, texto='descanso de prova')


def toca(E, respostas='b' * 7, parar=None):
    """leva a obra ao fim (ou até `parar` blocos): o resultado do último continua"""
    R = None
    for _ in range(300):
        o = S._obra(E, PID)
        if not o or (parar and o['blocos'] >= parar): return R
        k = len(o['vig'])
        if k < 7 and not o.get('forca') and o['blocos'] >= S._alvo(k):
            t, ok = diz(E, 'vigia', respostas[k])
            if not ok: diz(E, 'vigia', 'b')
            continue
        descansa(E)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                R = oficio.continua(E, PID, o['id'], blocos=parar - o['blocos'] if parar else None)
        except SystemExit: return R
    return R


def pronto(preco=None, forte=True):
    E, nid = mundo(forte); k = abre_tudo(E, nid, preco); t, ok = diz(E, 'acende', 'vai')
    return E, nid, k, t, ok


def s1():
    E, nid = mundo(); abre_tudo(E, nid)
    c = (lambda E2, o: S.conta(E2, PID, o))(*S._previa(E, PID, S.saga(E, PID)))
    base = [dict(x, soma=0, mais=[]) for x in c['partes']]
    tab = {}
    for bonus in (292, 324, 343, 360):
        q = dict.fromkeys(('nasce', 'muda', 'menor', 'solta'), 0.0)
        for (i, uns, _), p in S.acumulada('acaso').items(): q[S.fim(bonus + i, uns)] += p
        P = copy.deepcopy(base); P[0]['soma'] = bonus; n = 20000; conta = dict.fromkeys(q, 0)
        import unica_oficio
        for _ in range(n):
            E['turno']['dados'] = []
            r = teste.rola_partes(E, 'prova', P, TS.CD, quem=PID); conta[S.fim(r['total'], unica_oficio.le(r)[0])] += 1
        d = max(abs(conta[k] / n - q[k]) for k in q); tab[bonus] = q
        confere(d <= .011, f"+{bonus}: exata {S.chance_diz(q)}; o dado fica a {d * 100:.1f} ponto(s)")
    confere(tab[292]['solta'] > .7 and .04 < tab[324]['nasce'] < .14 and .3 < tab[343]['nasce'] < .5 and tab[360]['nasce'] > .8, 'as metas da escada: +292 solta, +324 ~8%, +343 ~40%, +360 ~86%')


def s2():
    E, nid, k, t, ok = pronto(preco='anos')
    if not ok: E, nid, k, t, ok = pronto()
    confere(ok, f'acende (preço {k}): {t.splitlines()[0]}')
    paradas = []
    for n in range(7):
        g = E['gente'][PID]; estado.aplica(E, 'forjar', [['obra', S._obra(E, PID)['id'], 'guarda', 'poe', OUTRO]], onde=LID, quem=[PID], texto='guarda')
        while S._obra(E, PID)['blocos'] < S._alvo(n):
            descansa(E)
            with contextlib.redirect_stdout(io.StringIO()): oficio.continua(E, PID)
        paradas.append(S._obra(E, PID)['blocos'])
        try:
            with contextlib.redirect_stdout(io.StringIO()): oficio.continua(E, PID)
            confere(False, f'andou sem resposta na vigília {n + 1}')
        except SystemExit: pass
        descansa(E)
        _, um = diz(E, 'vigia', 'a' if n in (0, 1, 2, 3, 6) else 'b'); _, dois = diz(E, 'vigia', 'b')
        if not um or dois: confere(False, f'vigília {n + 1}: responder {um}, responder de novo {dois}')
    confere(paradas == [9, 18, 27, 36, 45, 54, 62], f'as paradas: {paradas}')
    c = S.conta(E, PID, S._obra(E, PID)); R = None
    while S._obra(E, PID):
        descansa(E)
        with contextlib.redirect_stdout(io.StringIO()): R = oficio.continua(E, PID)
    it = E['itens']['itens'].get(R['item']) or {}
    confere(it.get('cat') in (4, 5, 6) and S.gasto(E, 'fogo', 'velho') and S.gasto(E, 'lugar', 'rocha'), f"nasceu cat {it.get('cat')} (soma +{c['soma']}; {S.chance_diz(c['saga'])}); fogo e lugar gastos")
    confere(not estado.valida(E) and not FA.ap_mole.caiu, f'o save vale ({estado.valida(E)[:2]})')
    _, de_novo = diz(E, 'porta', 'fogo', 'velho'); confere(not de_novo, 'depois de nascer, a porta não se abre')


def s3():
    import tabelas_oficio as O
    E, _ = mundo(); n6 = 0
    c = oficio.valor(E, PID, 5, 'forja', LID, 'acaso', None, oficio.molde('arma', 5, familia='espada'))
    for _ in range(3000):
        E['turno']['dados'] = []; r = teste.rola_partes(E, 'x', c['partes'], c['contra'], quem=PID)
        x = oficio._resolve(r['total'], 0, 0, c['teto'], -1, 0, False)
        n6 += (x['cat'] or 0) >= 6
    confere(n6 == 0 and len(O.VALOR_CD) == 6 and O.FORJA_ATE == 5, 'a escada de sempre não faz 6')


def s4():
    mat, nuc = ES._material, ES._nucleo; todas = list(TS.PRESENCA_DE); ruim = 0; part = 0
    I = BASE['itens']['itens']; I['x'] = dict(tipo='nucleo')
    try:
        for a in todas:
            for b in todas:
                ES._material = lambda n, a=a: dict(essencia=a); ES._nucleo = lambda it, b=b: b
                for fogo, lugar in (('velho', 'rocha'), ('fera', 'caldeiras')):
                    L, modo = S.presenca_de(BASE, PID, dict(portas=dict(materia=dict(v='m:6'), nucleo=dict(v='x'), fogo=dict(v=fogo), lugar=dict(v=lugar))))
                    ruim += not L or modo not in ('uma', 'inteira', 'partida')
                    if (FA.opostos(TS.FOGOS[fogo]['ess'], a) or FA.opostos(TS.FORJAS[lugar]['ess'], b)): part += modo != 'partida'
    finally: ES._material, ES._nucleo = mat, nuc; I.pop('x')
    confere(len(todas) == 24 and not ruim and not part, f'24 x 24: sempre sai presença e modo; a partida ganha ({ruim}, {part})')


def s5():
    E, _ = mundo(); r = random.Random(5); ruim = 0; povos = ['humano', 'anão', 'elfo', 'orc']
    import tabelas_povos as TP
    povos = [k for k in povos if k in TP.POVOS] or ['humano']; gente = [k for k in E['gente'] if k != PID]
    for _ in range(500):
        p = E['gente'][PID]; p['povo'] = r.choice(povos); p['idade'] = r.randrange(16, 58); p['fama'] = r.randrange(0, 60); p['maestria'] = dict(forja=r.randrange(6, 9)); p['marca'] = {}
        q = r.choice(gente); E['gente'][q].setdefault('afeto', {})[PID] = dict(a=r.randrange(0, 101), r=0)
        L = S.tres_precos(E, PID); w = S.pesos(E, PID)
        ruim += len(L) != 3 or any(w[k][0] <= 0 for k in L) or ('quem' in L and E['gente'][w['quem'][1]]['estado'] != 'vivo')
    confere(not ruim, '500 fichas: três preços com peso, e quem se mostra está vivo')


def s6():
    for k in TS.PRECOS:
        E, _ = mundo(); p = E['gente'][PID]
        estado.aplica(E, 'gera', [['pessoa', OUTRO, f'afeto.{PID}', 'soma', dict(a=80, r=0)]], onde=LID, texto='x')
        ob = itens.item('arma', 'Único', familia='espada'); ob['dono'] = PID; ob['feito_por'] = PID; iid = f"i{E['itens']['seq'] + 1:04d}"
        estado.aplica(E, 'gera', [['item', 'nasce', ob]], onde=LID, texto='x')
        antes = (copy.deepcopy(p.get('marca') or {}), p.get('fama'), iid in E['itens']['itens'], E['gente'][OUTRO]['afeto'][PID]['a'])
        ef, t = S._paga_ef(E, PID, k); estado.aplica(E, 'forjar', ef, onde=LID, quem=[PID], texto=t)
        p = E['gente'][PID]; depois = (p.get('marca') or {}, p.get('fama'), iid in E['itens']['itens'], (E['gente'][OUTRO].get('afeto') or {}).get(PID, {}).get('a', 0))
        confere(depois != antes and t and not estado.valida(E), f'preço {k}: {t}')


def s7():
    E, nid = mundo(); abre_tudo(E, nid)
    o = dict(S._previa(E, PID, S.saga(E, PID))[1], saga=dict(portas=S.saga(E, PID)['portas']), nucleo=nid, id='o9', vig=[])
    ef, it, t = S._nasce(E, PID, o, 'nasce'); iid = f"i{E['itens']['seq'] + 1:04d}"
    estado.aplica(E, 'forjar', [['item', 'nasce', it]] + ef + S._gasta_ef(E, 'velho', 'rocha', iid), onde=LID, quem=[PID], texto='nasce')
    it = E['itens']['itens'][iid]
    confere(it['cat'] == 6 and not estado.valida(E) and marcas_var.presencas_da(E, it), f"a Mítica nasce, vale no save e tem presença ({marcas_var.presencas_da(E, it)})")
    confere(bool(G.primeiro('venda.recusa', E, PID, iid, None)), 'não se vende')
    it['mitica']['fogo'] = 'raio'
    nao = oficio.recusa_conserto(E, PID, it, 5); paga = oficio.recusa_conserto(E, PID, it, 5, pago=True)
    confere(bool(nao) and bool(paga), f'conserto: sem o fogo, {nao}; pago, {paga}'); it['mitica']['fogo'] = 'velho'
    _, a = diz(E, 'porta', 'fogo', 'velho'); confere(not a and S._fogo_nao(E, PID, 'velho') and S._lugar_nao(E, PID, 'rocha'), 'o mesmo fogo e o mesmo lugar recusam')
    estado.aplica(E, 'gera', [['pessoa', PID, 'marca.brasa611', 'poe', 1]], onde=LID, texto='x'); diz(E, 'fogo', 'velho', 'vai')
    confere(not _ok(lambda: S.c_saga(E, ['desfaz', 'i9999'])), 'peça que não há: recusa')
    E['gente'][PID]['atributos']['Vontade'] = 100; t = ''
    E2 = copy.deepcopy(E); estado.aplica(E2, 'gera', [FA.poe(f'peca/{iid}.mudo', 1)], onde=LID, texto='o núcleo lhe foi arrancado'); descansa(E2); t2, ok2 = diz(E2, 'desfaz', iid); descansa(E); t, ok = diz(E, 'desfaz', iid)
    confere(ok and ok2 and 'o núcleo volta à sua mão' in t and 'núcleo' not in t2, f'desfazer só devolve o núcleo que ainda está nela: {t2[:120]}')
    for _ in range(5):
        descansa(E)
        t, ok = diz(E, 'desfaz', iid); confere(ok and 'sim`' in t and str(TS.DESFAZ_BLOCOS) in t and iid in E['itens']['itens'], f'desfazer diz antes o que custa: {t}'); t, ok = diz(E, 'desfaz', iid, 'sim')
        if iid not in E['itens']['itens'] or not ok: break
        if not FA.panela(E, PID): estado.aplica(E, 'gera', [['pessoa', PID, 'marca.brasa611', 'poe', 1]], onde=LID, texto='x'); diz(E, 'fogo', 'velho', 'vai')
    orf = [k for k, v in E['mundo']['oculto'].items() if v and (k == 'peca/' + iid or (k.startswith('mitica/') and v.get('iid') == iid))]
    confere(iid not in E['itens']['itens'] and not S.gasto(E, 'fogo', 'velho') and not orf and not estado.valida(E), f'desfaz: {t.splitlines()[0]} (órfãs: {orf})')


def _ok(f):
    try: f(); return True
    except SystemExit: return False


def s8():
    E, nid = mundo(); diz(E, 'abre', 'arma', 'espada'); diz(E, 'porta', 'nucleo', nid)
    q = sorted(k for k, p in E['gente'].items() if p['lugar'] != LID and p['estado'] == 'vivo')[0]
    estado.aplica(E, 'gera', [['pessoa', q, 'maestria.forja', 'poe', 8]], texto='x')
    base_oc = copy.deepcopy(E['mundo']['oculto']); base_it = copy.deepcopy(E['itens']); d0 = E['relogio']['dia']; pior = 0; n = []; cedo = 0
    for t in range(12):
        E['mundo']['oculto'] = copy.deepcopy(base_oc); E['itens'] = copy.deepcopy(base_it); E['mundo']['seq'] = dict(E['mundo'].get('seq') or {}); nasc = None
        for d in range(d0, d0 + 60 * 364, 91):
            E['relogio']['dia'] = d
            S._rival(E)
            x = E['mundo']['oculto'].get('SAGA/mundo') or {}
            if x.get('iid') and nasc is None: nasc = d - d0
        x = [k for k in E['mundo']['oculto'] if k.startswith('mitica/fogo/')]
        n.append(len(x)); pior = max(pior, len(x)); cedo += nasc is not None and nasc < TS.RIVAL_ESPERA
    confere(pior <= 1 and not cedo and not FA.ap_mole.caiu, f'60 anos: o rival faz no máximo {pior} (média {sum(n) / len(n):.2f}); nenhuma antes de 2 anos ({FA.ap_mole.porque})')


def s9():
    E, nid, k, t, ok = pronto(); toca(E, parar=3); o = S._obra(E, PID)
    def salta():
        o = E['itens']['obras'][S._obra(E, PID)['id']]; o['ult'] = estado.agora(E) - 9
        ef = G.junta('bloco', E, PID, 'nada', None)
        if ef: estado.aplica(E, 'tempo', ef, onde=LID, quem=[PID], texto='x')
        G.junta('bloco.passou', E, PID, 'nada', None, False)
    salta(); o = S._obra(E, PID)
    confere(o['perdidas'] == [0] and not o.get('forca'), 'uma vigília perdida: nada ainda')
    def telas(): return [diz(E)[0], '\n'.join(S.linhas_mesa(E)), '\n'.join(S._mostra(E, PID, S._obra(E, PID))), S.quadro(E, PID)]
    N = [x for x in (E.get('turno') or {}).get('notas') or [] if 'vigília 1 se perdeu' in x]; L = telas(); confere(len(N) == 1 and N[0].startswith('(à mesa)') and all('igília perdida: 1' in x for x in L), f'a perdida se diz na hora, no quadro, na MESA e na obra: {N} {[x[-160:] for x in L]}')
    E['itens']['obras'][o['id']].update(blocos=12, vig=[[0, 'b']]); salta(); o = S._obra(E, PID)
    confere(o.get('forca') == 'menor' and o['pede'] == oficio.O.blocos_da_obra(5) and not S._recusa(E, PID, o), 'duas seguidas: o fogo morre, e a obra pede os blocos de uma Lendária comum')
    L = telas(); confere(all('igílias perdidas: 1, 2' in x and 'o fogo morreu' in x for x in L) and all('a chance dela: Lendária' in L[i] for i in (0, 2, 3)), f'a segunda perdida: as quatro telas dizem que o fogo morreu, e a chance: {[x[-200:] for x in L]}')
    E['itens']['obras'][o['id']]['blocos'] = o['pede']
    FA.ap_mole.caiu = 0
    with contextlib.redirect_stdout(io.StringIO()): L = S.vira(E)
    it = next((x for x in E['itens']['itens'].values() if x.get('familia') == 'espada' and x.get('dono') == PID), {})
    t = '\n'.join(L); confere('fogo sem guarda' in t and '1, 2' in t and 'úcleo' in t, f'o remate forçado diz por que saiu menor, e o que houve com o núcleo: {t}')
    confere(not S._obra(E, PID) and it.get('cat', 9) <= 5 and it.get('nome') == 'Espada do Fogo Antigo' and not it.get('mitica'), f'a virada tira do fogo a que ficou pronta (cat {it.get("cat")})')
    E, nid, k, t, ok = pronto(); toca(E, parar=3)
    estado.aplica(E, 'mestre', [['pessoa', PID, 'estado', 'poe', 'morto']], onde=LID, quem=[PID], texto='morre')
    ef = S.morreu(E, PID)
    confere(FA.ap_mole(E, 'variedade', ef, texto='x') and S.reg(E, PID)['estado'] == 'fim' and not estado.valida(E), f'a morte no meio não derruba o dia ({FA.ap_mole.porque})')


def s10():
    E, nid = mundo(); L = [diz(E)[0], diz(E, 'abre', 'arma', 'espada')[0], diz(E)[0]]
    for c in (('porta', 'lugar', 'trancada'), ('porta', 'fogo', 'dragao'), ('porta', 'saber', 'mestre', 'ninguem'), ('porta', 'preco', 'anos'), ('fogo', 'x'), ('porta', 'nucleo', 'i9999'), ('acende',), ('vigia', 'a')): L.append(diz(E, *c)[0])
    t = ' '.join(L).lower(); ruins = [x for x in ('trancada', 'dolga', 'i0655', 'bordão', 'penhascos_das', 'charneca', 'brejo_do', 'traceback') if x in t]
    confere(not ruins, f'o quadro e as recusas não dizem o que se esconde ({ruins})')


def s11():
    E, nid = mundo(); ob = itens.item('arma', 6, familia='espada'); ob['dono'] = PID; ob['uso'] = 'arma'; ob['mitica'] = dict(fogo='raio', presenca=['porta'])
    iid = f"i{E['itens']['seq'] + 1:04d}"; estado.aplica(E, 'gera', [['item', 'nasce', ob]], onde=LID, texto='x')
    for x in E['itens']['itens'].values():
        if x.get('dono') == PID and x.get('uso') == 'arma': x['uso'] = None
    E['itens']['itens'][iid]['uso'] = 'arma'
    d = estado.lutador(E, PID); confere(d.get('fa_raio') and 'fa_raio' in (d.get('da_var') or []), 'o fogo do raio vai à ficha')
    S_ = dict(L=[dict(nome='a', ini_mod=0, fa_raio=True), dict(nome='b', ini_mod=0)]); S._abre(S_); meio = S_['L'][0]['ini_mod']; S._fecha(S_)
    confere(meio == 100 and S_['L'][0]['ini_mod'] == 0, 'o raio age primeiro só na 1ª rodada')
    E['itens']['itens'][iid]['mitica']['fogo'] = 'velho'; d = estado.lutador(E, PID)
    confere(any(x.get('chave') == 'nao_quebra' for x in d['equip']['arma']['efeitos']) and not E['itens']['itens'][iid]['efeitos'], 'o fogo velho não perde durabilidade (só na cópia)')
    E['itens']['itens'][iid]['mitica']['fogo'] = 'dragao'; d = estado.lutador(E, PID)
    confere(any(x.get('chave') == 'temivel' for x in d['equip']['arma']['efeitos']), 'o sopro dá medo')
    # A FORÇA: a Mítica contra a Lendária, o mesmo braço (nível 50), 400 duelos por lado
    def faz(cat, fogo=None, nome='a'):
        def f():
            p = pessoas.padrao(nome, 50); pessoas.veste(p, arma=('espada', 'Lendário'), armadura=('malha', 'Raro'))
            a = p['equip']['arma'] if 'equip' in p else p['arma']
            a['cat'] = cat; a['dur'] = [200, 200]
            if fogo: a['efeitos'] = [dict(chave=fogo)]
            return [p]
        return f
    for rot, cat, ef in (('Lendária', 5, None), ('Mítica', 6, None), ('Mítica do sopro', 6, 'temivel')):
        v, r = luta.duelos(faz(cat, ef, 'a'), faz(5, None, 'b'), 400, var=True)
        confere(30 <= v <= 90, f'{rot} contra Lendária: vence {v}% em {r} rodadas (medida; sem presença nem efeitos escolhidos)')
    E2 = copy.deepcopy(BASE); E2['mundo']['oculto'].pop(G.MARCO, None)
    confere(S.vira(E2) == [] and not _ok(lambda: S.c_saga(E2, [])), 'sem o marco, nada')


def s12():
    import alma, rivais      # nomes de quem nasce e lutas de ermo na virada: não são da saga e comiam um terço da varredura (S2, S7 e S9 viram o dia com elas)
    era = alma.virada, rivais.virada; alma.virada = rivais.virada = lambda E, *a, **k: None
    try: _varre()
    finally: alma.virada, rivais.virada = era


def _varre():
    E, nid = mundo(); r = random.Random(12); n = 0; recusas = 0; dia0 = E['relogio']['dia']; FA.ap_mole.caiu = 0; feitos = set()
    estado.grava(E)
    def um():
        v = r.choice
        abertos = [i for i, x in E['itens']['itens'].items() if x.get('dono') == PID]
        return v([(), ('abre', v(['arma', 'armadura', 'escudo', 'x']), v(['espada', 'malha', 'x'])), ('porta', 'materia', v(['ferro-mãe', 'x', 'metal'])), ('porta', 'nucleo', v(abertos + ['i9999'])),
                  ('porta', 'fogo', v(list(TS.FOGOS) + ['x'])), ('porta', 'lugar', v(list(TS.FORJAS) + ['x']), v(['', 'vai'])), ('porta', 'saber', v(['mestre', 'peca', 'erro', 'nucleo']), v([OUTRO, PID, 'i9999']), v(['', 'vai'])),
                  ('porta', 'preco', v(list(TS.PRECOS) + ['x']), v(['', 'paga=' + OUTRO])), ('porta', 'palavra', v(list(TS.PALAVRAS) + ['x']), v([OUTRO, 'dragão', ''])),
                  ('fogo', v(list(TS.FOGOS)), v(['mao', 'fincado', 'pedir', 'aguentar', nid, OUTRO, '']), v(['vai', 'vai', 'pede', 'leva', '']), v(['vai', ''])), ('acende', v(['', 'paciencia', 'capricho']), v(['', 'vai', 'vai'])), ('vigia', v('abx')),
                  ('guarda', v([OUTRO, PID, 'x'])), ('velho', v(['conta', 'manda'])), ('despista', v(['', 'vai'])), ('rival', v(['junta', 'vende', 'atrasa', 'rouba'])), ('desfaz', v(abertos + ['x']), v(['', 'sim'])),
                  ('conselho', v(abertos + ['x'])), ('cumpre', v(abertos + ['x']), v(['sim', '']))])
    for passo in range(520):
        if passo % 90 == 0:
            if passo: E, nid = mundo(); E['relogio']['dia'] += passo * 4
            abre_tudo(E, nid, fogo='velho')
            if passo % 180 == 0: diz(E, 'acende', 'vai')
            o = S._obra(E, PID)
            if o: toca(E, 'ab' * 4, parar=None if passo == 0 else 20)      # o fogo inteiro uma vez (e em S2, S7); as outras param no meio, que é onde os verbos do fogo valem
        c = [x for x in um() if x != '']
        try: S.c_saga(E, c); n += 1; feitos.add(c[0] if c else 'quadro')
        except SystemExit: recusas += 1
        if passo % 13 == 0 and S._obra(E, PID) and E['gente'][PID]['estado'] == 'vivo':
            descansa(E)
            try:
                with contextlib.redirect_stdout(io.StringIO()): oficio.continua(E, PID, blocos=4)
            except SystemExit: pass
        if passo % 7 == 0:
            E['relogio']['dia'] += r.choice([1, 1, 30, 91])
            with contextlib.redirect_stdout(io.StringIO()): S.vira(E)
            S.linhas_mesa(E), S.linhas_voce(E), S.linhas_mestre(E), S.linhas_retomar(E)
        if passo % 40 == 0:
            estado.grava(E); E = estado.carrega()
            val = estado.valida(E)
            if val: confere(False, f'o save deixou de valer no passo {passo}: {val[:3]}'); return
    confere(not estado.valida(E) and not FA.ap_mole.caiu, f"{n} comandos feitos ({', '.join(sorted(feitos))}), {recusas} recusados, {E['relogio']['dia'] - dia0} dias ({FA.ap_mole.porque if FA.ap_mole.caiu else 'nada caiu'})")


# os duelos ensaiados e os pedidos da porta, na virada do mundo, não são da saga e comiam metade do tempo da prova (as provas deles são as da equipe deles)
import duelo, porta
duelo.virada = porta.virada = lambda E: None


def luta_de_verdade(E, C):
    import json
    """uma luta pelos comandos do jogo (ato.luta_nova, ato.luta_roda), do cenário ao fim: o texto todo"""
    import ato
    d = tempfile.mkdtemp(dir=os.environ['MOTOR10_MUNDO']); arq = os.path.join(d, 'c.json'); json.dump(C, open(arq, 'w')); luta.D = luta.Dados(5); T_ = [ato.luta_nova(E, arq, os.path.join(d, 'l.json'))]
    for _ in range(80):
        L = [l for l in E['turno']['lutas'] if not l['fim']]
        if not L: break
        T_.append(ato.luta_roda(E, L[-1]['arq'], []))
    return '\n'.join(T_)


def s13():
    """os consertos do juízo: as cinco palavras acordam a muda; o rival uma vez por semana; a carta; o sinal de quem não pode"""
    ruim = []; vera = []
    for k in TS.PALAVRAS:
        E, nid = mundo(); d0 = E['relogio']['dia']; LA = E['gente'][PID]['lugar']
        alvo = dict(alguem=OUTRO, lugar=LA, contra='o Lobo Velho').get(k)
        estado.aplica(E, 'gera', [['item', 'nasce', dict(itens.item('arma', 5, familia='espada', dono=PID), mitica=dict(fogo='velho', lugar='rocha', saber=None, preco=None, palavra=k, alvo=alvo, presenca=['porta'], modo='uma', muda=True, dado=False, quem=PID, d=d0))]], onde=LID, texto='a muda')
        iid = f"i{E['itens']['seq']:04d}"; estado.aplica(E, 'gera', [['item', iid, 'uso', 'poe', 'arma']], onde=LID, texto='na mão')
        antes = S.c_cumpre(E, PID, [iid]); falta = S.muda_falta(E, iid)
        eu = dict(id=PID, lado='A', estado='pe', pv=30, pvmax=30); o = dict(id=OUTRO, lado='A', estado='pe', pv=9, pvmax=30); ini = dict(nome='o Lobo Velho', lado='B', estado='morto')
        if k == 'calada': eu['pv'] = 5; S._ergueu(dict(), eu, ini, {}, 1, 'tronco')
        if k == 'alguem': S._caiu_ao_lado(dict(), o)
        if k == 'todos':
            vilas = [x for x, l in E['lugares'].items() if l.get('tipo') not in ('ermo', 'masmorra', 'sala', 'estrada')]
            for n in range(TS.POVOADOS):
                if n >= len(vilas): E['lugares'][f'v{n}'] = dict(E['lugares'][LID], nome=f'Vila {n}'); vilas.append(f'v{n}')
                E['gente'][PID]['lugar'] = vilas[n]; t = S.c_cumpre(E, PID, [iid, 'sim'])
        elif k in ('contra', 'lugar'):      # a luta de verdade, do comando à volta: a peça na mão acorda sozinha, e a tela diz
            descansa(E); t = luta_de_verdade(E, dict(A=[dict(id=PID)], B=[dict(bicho='lobo', nome='o Lobo Velho')])); vera.append((k, 'acorda' in t, E['gente'][PID]['estado'], estado.valida(E)[:1]))
        else:
            S._muda_depois(E, dict(fim='A', L=[eu, o, ini]))
        acordou = [x for x in E['itens']['itens'].values() if x.get('dono') == PID and x.get('cat') == 6 and (x.get('mitica') or {}).get('muda') is False]
        if not (acordou and falta and 'saga cumpre' in antes): ruim.append((k, bool(acordou), falta))
    confere(sorted(vera) == [('contra', True, 'vivo', []), ('lugar', True, 'vivo', [])], f'em luta de verdade (ato.luta_nova, ato.luta_roda) a muda acorda: {vera}')
    confere(not ruim, f'as cinco palavras acordam a muda, e a tela diz o que falta: {ruim}')
    E, nid = mundo(); abre_tudo(E, nid)
    q = OUTRO; estado.aplica(E, 'mestre', [['mundo', 'oculto', 'SAGA/mundo', 'poe', dict(quem=q, d=E['relogio']['dia'], portas=0, fim=None, da=1, contra=PID)]], texto='o rival')
    E['gente'][q]['lugar'] = E['gente'][PID]['lugar']; E['gente'][q]['moedas'] = 100
    with contextlib.redirect_stdout(io.StringIO()): S.c_rival(E, PID, ['vende'])
    x = E['mundo']['oculto']['SAGA/mundo']; repete = not _ok(lambda: S.c_rival(E, PID, ['vende'])) and not _ok(lambda: S.c_rival(E, PID, ['atrasa']))
    E['relogio']['dia'] += TS.RIVAL_ENTRE_TRATOS; E['gente'][q]['moedas'] = 0; sem = not _ok(lambda: S.c_rival(E, PID, ['vende']))
    confere(x['portas'] == 1 and repete and sem and E['mundo']['oculto']['SAGA/mundo']['portas'] == 1, f'o rival: um trato por semana ({repete}), sem prata não há venda ({sem})')
    E, nid = mundo(); E['gente'][PID]['moedas'] = 500; hoje = E['relogio']['dia']
    estado.aplica(E, 'mestre', [['mundo', 'oculto', 'saga_carta/' + PID, 'poe', dict(c='c', ate=hoje + 28, deve=200)]], texto='a carta')
    t = S._carta(E); confere(E['gente'][PID]['moedas'] == 300 and t and not S._carta(E), f'a recusa cobra uma vez: {t}')
    estado.aplica(E, 'mestre', [['item', 'nasce', itens.item('arma', 5, familia='espada', dono=PID)]], texto='a obra'); iid = f"i{E['itens']['seq']:04d}"
    estado.aplica(E, 'mestre', [['mundo', 'oculto', 'saga/' + PID, 'poe', dict(estado='fim', obra=iid, portas={})], ['mundo', 'oculto', 'saga_carta/' + PID, 'poe', dict(c='a')]], texto='a pronta')
    t = S._carta(E); confere(E['mundo']['oculto']['peca/' + iid].get('coroa') == hoje + 28 and t, f'a proteção: o primeiro uso é da coroa por 28 dias: {t}')


def _cmd(mod, *a):
    """um comando de verdade (o main do módulo, com carga e gravação): (feito, o texto, o mundo depois)"""
    import runpy
    b = io.StringIO(); a = [str(x) for x in a]; era = sys.argv
    try:
        with contextlib.redirect_stdout(b):
            if hasattr(mod, 'main'): mod.main(a)
            else: sys.argv = [mod.__name__ + '.py', *a]; runpy.run_path(mod.__file__, run_name='__main__')
        return True, b.getvalue(), estado.carrega()
    except SystemExit as x: return x.code in (0, None), b.getvalue() + str(x), estado.carrega()
    finally: sys.argv = era


def s14():
    """o fogo parado, pela linha de comando: 2, 3, 4 e 7 blocos, na primeira e na segunda vigília, com e sem guarda; e tudo de que a saga depende, perdido no meio, tem saída"""
    import ato; ruim = []; n = 0; visto = set()
    def arma(blocos, perdidas=(), guarda=False, hora=0):
        E, nid, k, t, ok = pronto(); oid = S._obra(E, PID)['id']; v = blocos // TS.VIGILIA; descansa(E)
        ef = [['obra', oid, 'blocos', 'poe', blocos], ['obra', oid, 'vig', 'poe', [[i, 'b'] for i in range(v)]], ['obra', oid, 'perdidas', 'poe', list(perdidas)], ['obra', oid, 'ult', 'poe', estado.agora(E)], ['pessoa', PID, 'carga.comida', 'soma', 30]]
        estado.aplica(E, 'gera', ef + ([['obra', oid, 'guarda', 'poe', OUTRO]] if guarda else []), onde=LID, texto='no meio da vigília')
        E['relogio']['bloco'] = hora; E['itens']['obras'][oid]['ult'] = estado.agora(E); estado.grava(E); return E, oid
    for vig in (0, 1):
        for parado in (2, 3, 4, 7):
            for guarda in (False, True):
                E, oid = arma(3 + 9 * vig, range(vig), guarda, 1 if parado < 5 else 2); n += 1; perde = parado > TS.PARADO and not guarda; onde_ = (vig + 1, parado, 'guarda' if guarda else 'só')
                ok, t, E = _cmd(ato, 'esperar', parado); o = S._obra(E, PID); q = diz(E)[0]
                if not ok or estado.valida(E) or perde != (f'vigília {vig + 1} se perdeu' in t) or not o or perde and ('o fogo morreu' if vig else 'o fogo morre') not in t or perde and '% ·' not in t: ruim.append((*onde_, 'esperar', t[-300:]))
                if perde != bool(vig in (o.get('perdidas') or [])) or perde and f'vigília {vig + 1} se perdeu' not in ' '.join((E.get('turno') or {}).get('notas') or []): ruim.append((*onde_, 'a perda não é a que a tela diz', o and o.get('perdidas')))
                morta = bool(perde and vig)
                if morta != bool(o.get('forca')) or morta and ('o fogo morreu' not in q or o['pede'] != oficio.O.blocos_da_obra(5)): ruim.append((*onde_, 'o quadro não diz', q[-300:]))
                if morta: estado.aplica(E, 'gera', [['obra', oid, 'blocos', 'poe', o['pede'] - (2 if guarda or parado == 3 else 1)]], onde=LID, texto='x')
                antes = o['blocos'] if not morta else o['pede'] - (2 if guarda or parado == 3 else 1); fecha = morta and antes == o['pede'] - 1
                descansa(E); estado.grava(E); ok2, t, E = _cmd(oficio, 'continua', oid, 'blocos=1'); visto.add('o fogo morto anda e fecha' if fecha else 'continua anda')
                o = S._obra(E, PID); saiu = [x for x in E['itens']['itens'].values() if x.get('dono') == PID and x.get('nome') == 'Espada do Fogo Antigo']
                if not ok2 or 'recusado' in t or estado.valida(E) or bool(o) == fecha or fecha and len(saiu) > 1 or fecha and any(x['cat'] > 5 for x in saiu) or o and o['blocos'] != antes + 1: ruim.append((*onde_, 'a volta ao fogo', t[-300:], o and o['blocos']))
                if fecha and 'Foi o fogo sem guarda' not in t: ruim.append((*onde_, 'o porquê', t[-300:]))
    E, oid = arma(12, [0], True); ok, t, E = _cmd(ato, 'esperar', 5); E['gente'][OUTRO]['lugar'] = next(k for k in E['lugares'] if k != LID); estado.grava(E)
    ok, t, E = _cmd(ato, 'esperar', 2); o = S._obra(E, PID)
    if not o or o.get('forca') or 1 in o['perdidas']: ruim.append(('quem guardou saiu, e o tempo que guardou contou como parado', o))
    confere(not ruim and visto == {'o fogo morto anda e fecha', 'continua anda'}, f'{n} paradas pela linha de comando (2, 3, 4 e 7 blocos; 1ª e 2ª vigília; com e sem guarda): a perda é a que a tela diz, e a volta anda ou fecha com o porquê: {ruim[:2]} {sorted(visto)}')
    # o que a saga perde no meio: cada recusa diz a saída, e a saída funciona
    ruim = []; longe = next(k for k, l in sorted(BASE['lugares'].items()) if k != LID and l.get('pop'))
    for caso in ('longe', 'longe na pergunta', 'núcleo vendido', 'mão menor', 'céu limpo', 'preço some', 'fogo dado', 'lugar dado', 'guarda morto'):
        E, oid = arma(9 if 'pergunta' in caso else 12, (), 'guarda' in caso); o = S._obra(E, PID); era = ceu.nome
        if 'longe' in caso: E['gente'][PID]['lugar'] = longe
        if 'pergunta' in caso: estado.aplica(E, 'gera', [['obra', oid, 'vig', 'poe', []]], texto='x')
        if caso == 'núcleo vendido': estado.aplica(E, 'gera', [['item', o['nucleo'], 'dono', 'poe', OUTRO]], texto='x')
        if caso == 'mão menor': E['gente'][PID]['maestria']['forja'] = 4
        if caso == 'fogo dado': E['mundo']['oculto']['mitica/fogo/velho'] = dict(iid=None, dia=1)
        if caso == 'lugar dado': E['mundo']['oculto']['mitica/lugar/rocha'] = dict(iid=None, dia=1)
        if caso == 'preço some': E['gente'][PID]['fama'] = 0
        if caso == 'guarda morto':
            E['gente'][OUTRO].update(estado='morto', moedas=0, carga={})
            for x in E['itens']['itens'].values():
                if x.get('dono') == OUTRO: x.update(uso=None, dono=PID)
        estado.grava(E)
        try:
            if caso == 'céu limpo': ceu.nome = lambda *a, **k: 'limpo'
            if 'pergunta' in caso:
                ok, t = diz(E, 'vigia', 'a')[::-1]
                if ok or not all(x in t for x in (oid, estado.em(E, LID), f'larga {oid}')): ruim.append((caso, t))
            ok, t, E = _cmd(oficio, 'continua', oid, 'blocos=1')
        finally: ceu.nome = era
        if not ok and f'larga {oid}' not in t or 'recusado' in t: ruim.append((caso, 'sem saída', t[-300:]))
        ok, t, E = _cmd(oficio, 'larga', oid)
        if not ok or S._obra(E, PID) or 'se apaga para sempre' not in t or estado.valida(E): ruim.append((caso, 'larga', t[-300:], estado.valida(E)[:2]))
    confere(not ruim, f'a saga que perde no meio pessoa, núcleo, lugar, mão, céu, fogo ou preço: a recusa diz a saída, e larga solta: {ruim[:2]}')
    # o preço: dito antes, cobrado uma vez
    ruim = []
    for k in ('anos', 'nome', 'mao'):
        E, nid = mundo(); E['gente'][PID]['fama'] = 95 if k == 'nome' else 5; abre_tudo(E, nid, k)
        if S.saga(E, PID)['portas'].get('preco', {}).get('v') != k: ruim.append((k, 'o fogo não o pede')); continue
        q = diz(E)[0]; ok = all(x in q for x in ('Acender gasta 2 de', TS.PRECOS[k]['faz'], 'não voltam')); diz(E, 'acende', 'vai'); o = S._obra(E, PID); estado.grava(E); foto = lambda E: (E['gente'][PID].get('fama'), {a: b for a, b in E['gente'][PID]['marca'].items() if a in ('anos_a_mais', 'mao_perdida')}); f1 = foto(E)
        antes = diz(E)[0]; _, t, E = _cmd(oficio, 'larga', o['id']); r = S.saga(E, PID); troca = diz(E, 'porta', 'preco', next(x for x in S.tres_precos(E, PID) if x != k)); q2 = diz(E)[0]; t2 = diz(E, 'acende', 'vai')[0]
        if not (ok and 'o preço pago não volta, e fica valendo' in antes and 'não cobra outro' in t and r['pago'] and not troca[1] and 'já está pago' in q2 and S._obra(E, PID) and foto(E) == f1 and not estado.valida(E)): ruim.append((k, ok, t, troca, t2[:200], f1, foto(E)))
    E, nid = mundo(); abre_tudo(E, nid); r = S.saga(E, PID); r['portas']['preco'].update(v='anos', paga=OUTRO); E['mundo']['oculto']['saga/' + PID] = r; E['gente'][OUTRO]['afeto'] = {}; t = diz(E, 'acende', 'vai')[0]
    if 'preço se fechou' not in t or S._obra(E, PID): ruim.append(('quem ia pagar já não quer, e pagou', t))
    E, nid = mundo(); abre_tudo(E, nid); diz(E, 'acende', 'vai'); oid = S._obra(E, PID)['id']; estado.aplica(E, 'gera', [['obra', oid, 'blocos', 'poe', 54], ['obra', oid, 'vig', 'poe', [[i, 'b'] for i in range(5)]]], texto='x')
    x = S._outro_preco(E, PID, S._obra(E, PID)); t = '\n'.join(S._mostra(E, PID, S._obra(E, PID)))
    if TS.PRECOS[x]['faz'] not in t: ruim.append(('a sexta vigília não diz qual preço', t))
    confere(not ruim, f'o preço se diz antes, cobra-se uma vez só, e a porta dele confere outra vez ao acender: {ruim[:2]}')


def s15(n=70, sem=7, conta=None):
    """a varredura: comandos de verdade sorteados em volta da saga acesa, em quatro lugares e quatro fogos, com e sem guarda, com a gente saindo, morrendo e esfriando: sem exceção, sem campo recusado, prata igual, valida vazio, e toda recusa da bancada com saída"""
    import ato, terras, traceback; R = random.Random(sem); v = R.choice; ruim = []; feitos = 0; fins = {}; fora = 0; E = None; era = ceu.nome; vidas = 0
    def novo():
        E, nid = mundo(); E = copy.deepcopy(E); estado.aplica(E, 'gera', [['mundo', 'oculto', 'entrada/terras', 'poe', 1]], texto='x'); terras.abre(E, 'caldeiras', PID, 'prova', perto=LID); estado.aplica(E, 'gera', terras.pagina_ef(E, PID, 'caldeiras', 'regra'), texto='x'); p = E['gente'][PID]
        LUGARES['sinos'] = next(k for k, l in sorted(E['lugares'].items()) if l.get('pop') and k != LID); SG.OFICIOS['SAGA_LUGARES'] = dict(LUGARES); p['fama'] = v((5, 60, 95)); p['carga']['comida'] = 60; fogo = v(('velho', 'fera', 'raio', 'frio')); lug = v(('rocha', 'rocha', 'caldeiras', 'caldeiras', 'sinos'))
        estado.aplica(E, 'gera', [['pessoa', PID, 'marca.brasa611', 'poe', 1]] + FA.acende_ef(E, PID, fogo, 60), texto='x'); ceu.nome = lambda *a, **k: 'chuva'
        for c in (('abre', 'arma', 'espada'), ('porta', 'materia', 'ferro-mãe'), ('porta', 'nucleo', nid), ('porta', 'fogo', fogo)): diz(E, *c)
        if lug == 'caldeiras': l = terras.lid(E, 'caldeiras'); p = E['gente'][PID]; p['lugar'] = E['gente'][OUTRO]['lugar'] = l; p['marca']['terra'] = dict(k='caldeiras', lid=l, conta=0, folga=0, blocos=0, preparo='', com=[], limpa=1, fora={}, mora=LID)
        if lug == 'sinos': E['gente'][PID]['lugar'] = E['gente'][OUTRO]['lugar'] = LUGARES['sinos']; E['relogio']['bloco'] = 5
        for _ in range(4): diz(E, 'porta', 'lugar', lug, 'vai')
        k = v(S.tres_precos(E, PID)); diz(E, 'porta', 'preco', k, *(['paga=' + OUTRO] if k in TS.PODE_OUTRO and R.random() < .4 else [])); diz(E, 'porta', 'palavra', 'todos'); diz(E, 'acende', 'vai'); R.random() < .6 and diz(E, 'guarda', OUTRO); o = S._obra(E, PID)
        if o and R.random() < .7: b = v((9, 27, 45, 54)); estado.aplica(E, 'gera', [['obra', o['id'], 'blocos', 'poe', b], ['obra', o['id'], 'vig', 'poe', [[i, 'b'] for i in range(b // 9 - 1)]], ['obra', o['id'], 'ult', 'poe', estado.agora(E)]], texto='x')
        descansa(E); estado.grava(E); return E, nid, fogo, lug
    try:
        for i in range(n):
            if not E or fora > 3 or E['gente'][PID]['estado'] != 'vivo': E, nid, fogo, lug = novo(); fora = 0; vidas += 1
            o = copy.deepcopy(S._obra(E, PID)); alvo = v((OUTRO, OUTRO, PID, 'x'))
            if o:
                k = len(o['vig']); oid = o['id']; anda = [(terras, 'faz', 'caldeiras', 'forja', R.randint(1, 9))] * 8 if lug == 'caldeiras' else [(oficio, 'continua', oid, f'blocos={R.randint(1, 9)}')] * 8
                c = v(anda + [(oficio, 'continua', oid)] * 2 + [(ato, 'esperar', R.randint(1, 5))] * 4 + [(ato, 'dormir', R.randint(1, 8))] * 2 + [(ato, 'comer', 'carga'), (FA, 'saga', 'guarda', alvo), (FA, 'saga'), (oficio, 'ver'), (FA, 'ver')] + [(oficio, 'larga', oid)] * (R.random() < .3))
                if k < 7 and not o.get('forca') and o['blocos'] >= S._alvo(k) and R.random() < .8: c = (FA, 'saga', 'vigia', v('aab'))
            else: fora += 1; c = v([(FA, 'saga', 'acende', 'vai')] * 4 + [(FA, 'saga'), (FA, 'saga', 'porta', 'saber', 'erro'), (FA, 'saga', 'acende'), (FA, 'saga', 'porta', 'preco', v(list(TS.PRECOS))), (FA, 'saga', 'porta', 'lugar', lug, 'vai'), (FA, 'saga', 'fogo', v(list(TS.FOGOS)), v(('vai', nid, 'x')), v(('vai', 'x'))), (FA, 'saga', 'porta', 'nucleo', nid), (FA, 'saga', 'rival'), (FA, 'saga', 'despista', 'vai')])
            if o and R.random() < .1:
                q = v(('sai', 'esfria', 'núcleo', 'ele sai', 'volta', 'morre'))
                if q == 'sai': E['gente'][OUTRO]['lugar'] = LUGARES['sinos'] if lug != 'sinos' else LID
                elif q == 'esfria': E['gente'][OUTRO]['afeto'] = {}
                elif q == 'núcleo': d_ = v((OUTRO, PID)); E['itens']['itens'][o['nucleo']]['dono'] = d_ if E['gente'][d_]['estado'] == 'vivo' else PID      # um morto não fica com nada
                elif q == 'ele sai' and lug != 'caldeiras': E['gente'][PID]['lugar'] = LUGARES['sinos'] if lug != 'sinos' else LID
                elif q == 'volta': E['gente'][PID]['lugar'] = o['lugar']; E['gente'][OUTRO]['lugar'] = o['lugar'] if E['gente'][OUTRO]['estado'] == 'vivo' else E['gente'][OUTRO]['lugar']
                elif q == 'morre':
                    for x in E['itens']['itens'].values():
                        if x.get('dono') == OUTRO: x.update(uso=None, dono=PID)
                    E['gente'][PID]['moedas'] += E['gente'][OUTRO]['moedas']; E['gente'][OUTRO].update(estado='morto', moedas=0, carga={})
                estado.grava(E)
            ceu_ = 'chuva' if R.random() < .8 else v(('limpo', 'vento', 'calor')); ceu.nome = era if ceu_ == 'limpo' else (lambda *a, **k: ceu_); p0 = V.prata(E); r = (i, lug, fogo, c[1:])
            try: ok, t, E = _cmd(*c)
            except BaseException: ruim.append((r, traceback.format_exc()[-700:])); E = None; continue
            feitos += ok; tirado = o and (E['itens']['itens'].get(o['nucleo']) or {}).get('dono') == OUTRO; z = [x for x in estado.valida(E) if not (tirado and x == f"o núcleo da obra {o['id']} não está na mão de quem forja")]      # esse, foi a prova que o tirou da mão dele
            if 'recusado' in t or 'Traceback' in t: ruim.append((r, t[-300:]))
            if not ok and c[1] == 'continua' and 'larga' not in t: ruim.append((r, 'sem saída', t[-300:]))
            if abs(V.prata(E) - p0) > 1e-6 or z: ruim.append((r, 'prata' if not z else z[:2], t[-300:])); E = None; continue
            if o and not S._obra(E, PID): f = (c[1], S.reg(E, PID).get('fim'), bool(o.get('forca') or 'Foi o fogo sem guarda' in t)); fins[f] = fins.get(f, 0) + 1; fora = 2
            if i % 4 == 3: descansa(E); E['gente'][PID]['carga']['comida'] = 60; estado.grava(E)
    finally: ceu.nome = era
    if conta is not None: conta.update(fins=fins, vidas=vidas)
    confere(not ruim and feitos > n // 3 and FA.ap_mole.caiu == 0, f'{n} comandos sorteados ({feitos} feitos, {vidas} sagas, {sum(fins.values())} fechadas), quatro lugares e quatro fogos: sem exceção, sem campo recusado, prata igual, valida vazio, toda recusa com saída: {ruim[:2]}')
    # nas Caldeiras, a obra que fecha como está também sai do fogo pelo comando
    if n > 100: return
    ruim = []
    for por in ('continua', 'faz'):
        for _ in range(60):
            E, nid, fogo, lug = novo()
            if lug == 'caldeiras' and S._obra(E, PID): break
        o = S._obra(E, PID); oid = o['id']; estado.aplica(E, 'gera', [['obra', oid, 'blocos', 'poe', 12], ['obra', oid, 'pede', 'poe', 12], ['obra', oid, 'forca', 'poe', 'menor'], ['obra', oid, 'vig', 'poe', [[0, 'b']]], ['obra', oid, 'perdidas', 'poe', [0, 1]]], texto='x'); descansa(E); estado.grava(E); ceu.nome = era
        ok, t, E = _cmd(oficio, 'continua', oid) if por == 'continua' else _cmd(terras, 'faz', 'caldeiras', 'forja', 1)
        if not ok or S._obra(E, PID) or 'Foi o fogo sem guarda' not in t or estado.valida(E): ruim.append((por, ok, t[-300:]))
    confere(not ruim, f'nas Caldeiras, a obra de fogo morto sai da bigorna por `continua` e por `faz caldeiras forja`: {ruim[:2]}')


def s16():
    """a peça que está numa obra não vai ao fogo como preço nem se desfaz; e a que troca de id (a palavra cumprida) leva a obra com ela"""
    ruim = []
    E, nid = mundo(); estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('arma', 5, familia='espada', dono=PID), feito_por=PID, dur=[3, itens.item('arma', 5, familia='espada')['dur'][1]])]], texto='x'); iid = f"i{E['itens']['seq']:04d}"
    oid = oficio.ajustar(E, PID, iid, blocos=0)['obra']
    for nome, f in (('o preço', lambda: S._paga_ef(E, PID, 'obra', None, iid)), ('desfazer', lambda: (E['itens']['itens'][iid].update(mitica=dict(fogo='velho', lugar='rocha')), S.desfaz(E, PID, iid, sim=True)))):
        try: f(); ruim.append((nome, 'passou'))
        except SystemExit as x:
            if oid not in str(x): ruim.append((nome, str(x)))
    E['itens']['itens'][iid]['mitica'] = dict(fogo='velho', lugar='rocha', muda=True, palavra='calada')
    novo, ef = S.troca_peca(E, iid, lambda x: x.update(cat=6)); estado.aplica(E, 'mestre', ef, texto='x')
    if E['itens']['obras'][oid]['item'] != novo or estado.valida(E): ruim.append(('a obra não seguiu a peça', E['itens']['obras'][oid]['item'], novo, estado.valida(E)[:2]))
    confere(not ruim, f'a peça numa obra não vai ao fogo por baixo dela, e a que troca de id leva a obra: {ruim[:2]}')


def _foto(E, pid=PID):
    """o que alguém tem, para comparar o que a tela disse com o que saiu"""
    p = E['gente'][pid]; m = p.get('marca') or {}
    return dict(pv=p['pv'], moedas=p['moedas'], fama=p.get('fama') or 0, carga={k: n for k, n in (p.get('carga') or {}).items() if n}, itens=sorted(i for i, x in E['itens']['itens'].items() if x.get('dono') == pid), panela=(FA.panela(E, pid) or {}).get('fogo'),
                brasa=m.get('brasa611'), mao=m.get('mao_perdida'), anos=m.get('anos_a_mais'), saber=m.get('saber_queimado'), hora=estado.agora(E))


def _saga_da(E): return S.chance_diz(S.conta(E, PID, S._obra(E, PID))['saga'])


def s17():
    """a chance dita é a que rola: em cada preço, com cada pagador e nos dois dados, a do quadro é a da obra acabada de acender; e cada saída de cada vigília cobra e soma o que disse"""
    ruim = []; n = 0
    def gente(E, k):
        estado.aplica(E, 'gera', [['pessoa', OUTRO, f'afeto.{PID}', 'soma', dict(a=90, r=0)], ['item', 'nasce', dict(itens.item('arma', 5, familia='espada', dono=PID), feito_por=PID)], ['pessoa', PID, 'fama', 'soma', 60]], onde=LID, texto='x')
        ob = f"i{E['itens']['seq']:04d}"; w = S.pesos; S.pesos = lambda E, pid: {**w(E, pid), k: (99, w(E, pid)[k][1])} if k in w(E, pid) else w(E, pid); return ob, w      # o preço da vez entra nos três
    for k in TS.PRECOS:
        for paga in ((None, OUTRO) if k in TS.PODE_OUTRO else (None,)):
            for q in ('acaso', 'paciencia'):
                E, nid = mundo(); ob, w = gente(E, k)
                try:
                    abre_tudo(E, nid, k)
                    if paga: diz(E, 'porta', 'preco', k, 'paga=' + paga)
                    if S.saga(E, PID)['portas']['preco'] != dict(S.saga(E, PID)['portas']['preco'], v=k, paga=paga): ruim.append((k, paga, 'a porta')); continue
                    quadro = diz(E)[0]; antes = diz(E, 'acende', *([q] if q == 'paciencia' else []))[0]; f0 = _foto(E); t, ok = diz(E, 'acende', *([q] if q == 'paciencia' else []), 'vai'); c = _saga_da(E); n += 1
                finally: S.pesos = w
                f1 = _foto(E); pagou = _foto(E, paga) if paga else f1
                if not ok or c not in quadro or c not in antes or c not in t or TS.PRECOS[k]['faz'] not in antes: ruim.append((k, paga, q, c, quadro[-700:]))
                if (k == 'mao') != bool(pagou['mao']) or (k == 'anos') != bool(pagou['anos']) or paga and (f1['mao'] or f1['anos']) or (k == 'obra') != (ob not in f1['itens']) or (k == 'saber') != bool(f1['saber']) or (f1['fama'] < f0['fama']) != (k == 'nome'): ruim.append((k, paga, 'o que saiu não é o preço', f0, f1))
    confere(not ruim and n == 16, f'{n} casos (os seis preços, quem paga, os dois dados): a chance do quadro e a do `acende` são as da obra acesa, e só sai o preço dito: {ruim[:1]}')
    ruim = []; n = 0; viu = set()
    for quem in ('guarda', 'só', 'pobre'):
        for k in range(7):
            for x5 in (tuple(TS.PRECOS) if k == 5 else (None,)):
                for letra in 'ab':
                    E, nid = mundo(); ob, w = gente(E, x5 or 'anos')
                    try:
                        S.pesos = w; abre_tudo(E, nid, 'nome' if x5 != 'nome' else 'anos')
                        r = S.saga(E, PID); r['portas']['preco'] = dict(v='nome' if x5 != 'nome' else 'anos', d=1, paga=None, obra=None); E['mundo']['oculto']['saga/' + PID] = r; diz(E, 'porta', 'palavra', 'alguem', OUTRO); diz(E, 'acende', 'vai')
                        if x5: S.pesos = lambda E, pid: {a: b for a, b in w(E, pid).items() if a in (x5, 'nome')}
                        oid = S._obra(E, PID)['id']; estado.aplica(E, 'gera', [['obra', oid, 'blocos', 'poe', S._alvo(k)], ['obra', oid, 'vig', 'poe', [[i, 'b'] for i in range(k)]]] + ([['obra', oid, 'guarda', 'poe', OUTRO]] if quem == 'guarda' else []), onde=LID, texto='x')
                        if quem == 'pobre':
                            p = E['gente'][PID]; estado.aplica(E, 'mestre', [['pessoa', PID, 'carga.' + b, 'soma', -m] for b, m in p['carga'].items() if m and b != 'comida'] + ([['pessoa', PID, 'moedas', 'soma', -p['moedas']]] if p['moedas'] else []) + [['pessoa', PID, 'pv', 'soma', 2 - p['pv']], ['pessoa', PID, 'fama', 'soma', 1 - (p.get('fama') or 0)]], texto='x')
                            if k == 0: [E['gente'][z].update(lugar=next(l for l in E['lugares'] if l != LID)) for z in E['gente'] if z != PID and E['gente'][z]['lugar'] == LID]
                        tela = diz(E, 'vigia')[0]; linha = next(l for l in tela.split('\n') if l.startswith(f'  {letra}) ')); f0 = _foto(E); g0 = _foto(E, OUTRO); s0 = S.conta(E, PID, S._obra(E, PID))['soma']
                        pede = S._quem_pede(E, PID, S._obra(E, PID)); rancor = lambda: (((E['gente'].get(pede) or {}).get('afeto') or {}).get(PID) or {}).get('r', 0); r0 = rancor(); t, ok = diz(E, 'vigia', letra); n += 1
                    finally: S.pesos = w
                    f1 = _foto(E); g1 = _foto(E, OUTRO)
                    if not ok:
                        viu.add(('não dá', k))
                        if 'hoje não dá' not in linha or f0 != f1: ruim.append((quem, k, letra, 'recusou sem dizer', linha, t))
                        continue
                    s1_ = S.conta(E, PID, S._obra(E, PID))['soma']; c = _saga_da(E); mudou = {a for a in f0 if f0[a] != f1[a]}
                    if 'hoje não dá' in linha or c not in linha or c not in t: ruim.append((quem, k, letra, 'a chance', linha, c))
                    if letra == 'a' and (f'{S._num(s1_ - s0)} na obra' if s1_ != s0 else 'não muda a soma') not in linha: ruim.append((quem, k, 'a soma', s1_ - s0, linha))
                    espera = set() if letra == 'b' else {0: set() if pede else {'fama'}, 1: {'carga'}, 2: {'carga'}, 3: {'moedas'}, 4: set(), 5: {dict(anos='anos', mao='mao', nome='fama', saber='saber', obra='itens').get(x5)} - {None}, 6: {'pv'}}[k]
                    if mudou != espera or letra == 'b' and g0 != g1: ruim.append((quem, k, letra, x5, 'saiu', mudou, 'e a tela dizia', linha))
                    for a, b0, b1 in (('pv', f0['pv'], f1['pv']), ('fama', f0['fama'], f1['fama'])):
                        if a in mudou and k != 5 and str(b0 - b1) not in linha: ruim.append((k, a, b0 - b1, linha))
                    if k == 0 and letra == 'a' and pede and (E['gente'][pede]['nome'] not in linha or rancor() != r0 + 15 or pede == OUTRO): ruim.append((k, 'quem pede', pede, linha))
                    if k == 5 and letra == 'a': viu.add((x5, s1_ - s0)); (TS.PRECOS[x5]['faz'] in linha and S._obra(E, PID)['saga']['portas']['preco'].get('mais') == x5) or ruim.append((x5, 'o preço', linha))
    confere(not ruim and ('mao', -2) in viu and ('não dá', 1) in viu and ('não dá', 3) in viu, f'{n} respostas (as sete vigílias, a e b, os seis preços da sexta, com guarda, só e sem nada): sai o que a pergunta disse, com a soma e a chance dela; a mão esquerda na sexta dá −2, e a tela o diz: {ruim[:2]}')


def s18():
    """os quatro fins (e o quinto, a vigília perdida): o que a tela diz, o que a peça tem, onde está o núcleo; e o que se soltou se vence, volta e abre outra saga"""
    ruim = []; visto = set(); era = S.fim; comum = S._comum
    for esp in ('elemental-do-fogo', 'lobisomem', 'serpe', 'dragão-da-serra', 'sem-espécie'):
        for f in ('nasce', 'muda', 'menor', 'solta', 'forca'):
            if f != 'solta' and esp not in ('serpe', 'dragão-da-serra'): continue
            E, nid = mundo(); E['itens']['itens'][nid]['de'] = esp; p = E['gente'][PID]; p['fama'] = 95; abre_tudo(E, nid, 'nome'); antes = diz(E, 'acende')[0]; diz(E, 'acende', 'vai'); o = S._obra(E, PID)
            estado.aplica(E, 'gera', [['obra', o['id'], 'blocos', 'poe', TS.BLOCOS], ['obra', o['id'], 'vig', 'poe', [[i, 'b'] for i in range(7)]]] + ([['obra', o['id'], 'forca', 'poe', 'menor']] if f == 'forca' else []), onde=LID, texto='x')
            bichos = {l: dict(x.get('bichos') or {}) for l, x in E['lugares'].items()}; S.fim = (lambda t, u: 'menor') if f == 'forca' else lambda t, u: f
            S._comum = lambda *a: (5, 1, False) if f == 'forca' else (4, 3, False)
            try:
                with contextlib.redirect_stdout(io.StringIO()): R = oficio.remata(E, o['id'])
            finally: S.fim = era; S._comum = comum
            it = E['itens']['itens'][R['item']]; t = R['texto']; solto = {l: x['bichos'] for l, x in E['lugares'].items() if (x.get('bichos') or {}) != bichos[l]}; cat = dict(nasce=6, muda=5, menor=5, solta=4, forca=5)[f]; nuc = {k: it.get(k) for k in ('nucleo_de', 'nucleo_cat', 'nucleo_essencia', 'assenta', 'nucleo_humor') if it.get(k)}
            diz_ = dict(nasce='nasceu inteira', muda='nasceu muda', menor='saiu Lendária', solta='saiu vazia', forca='Foi o fogo sem guarda')[f]
            if it['cat'] != cat or diz_ not in t or nid in E['itens']['itens'] or estado.valida(E) or S.saga(E, PID): ruim.append((esp, f, it['cat'], t[-400:], estado.valida(E)[:2]))
            if bool(it.get('mitica')) != (f in ('nasce', 'muda')) or bool((it.get('mitica') or {}).get('muda')) != (f == 'muda') or bool(marcas_var.presencas_da(E, it)) != (f == 'nasce'): ruim.append((esp, f, 'a marca', it.get('mitica')))
            if p['nome'] in str(it['historia']): ruim.append((f, 'o nome foi o preço, e a peça o diz', it['historia']))
            if f != 'solta':
                if nuc.get('nucleo_de') != esp or 'ficou nela' not in t or solto: ruim.append((esp, f, 'o núcleo', nuc, solto, t[-300:]))
                continue
            v = FA.vivas(E, PID).get(o['id'])
            if nuc or 'tem uma vontade' in t or 'golpe que é só dela' in t: ruim.append((esp, 'saiu com o núcleo dentro', nuc, t[-300:]))
            if esp in ('sem-espécie', 'dragão-da-serra'):
                visto.add('não se acha')
                if v or solto or 'o núcleo se perdeu' not in t or 'se soltar, se perde' not in antes: ruim.append((esp, v, solto, t[-300:]))
                continue
            if 'volta a ser bicho' not in antes or not v or solto != {v['ermo']: {**bichos[v['ermo']], v['esp']: bichos[v['ermo']].get(v['esp'], 0) + 1}} or E['lugares'][v['ermo']]['nome'] not in t or f"Dia {v['ate']}" not in t or 'não cobra outro' not in t: ruim.append((esp, v, solto, t[-500:])); continue
            fa = oficio_falha(E, o['id'])
            if E['lugares'][v['ermo']]['nome'] not in fa or 'janela' in fa.lower(): ruim.append((esp, 'a tela da falha', fa))
            E['gente'][PID]['lugar'] = v['ermo']; L = FA._fugiu_morto(E, dict(L=[dict(id=PID, lado='A', estado='pe'), dict(bicho=v['esp'], lado='B', estado='morto')])); volta = [i for i, x in E['itens']['itens'].items() if x.get('tipo') == 'nucleo' and x.get('dono') == PID]
            if not L or len(volta) != 1 or FA.vivas(E, PID).get(o['id']): ruim.append((esp, 'vencê-lo não devolveu', L, volta)); continue
            E['gente'][PID]['lugar'] = LID; a, ok = diz(E, 'abre', 'arma', 'espada'); b, ok2 = diz(E, 'porta', 'nucleo', volta[0]); x, troca = diz(E, 'porta', 'preco', 'anos')
            if not (ok and ok2) or '[x] o preço: o nome' not in a or 'não cobra outro' not in a or troca: ruim.append((esp, 'a outra saga', a[-500:], b, x))
            visto.add('volta e abre outra')
    # o fogo morto e a que se solta, quando os dados dão menos: a peça é a dos dados, e nenhuma se os dados perdem a matéria
    for morta in (False, True):
        for dados, cat in (((4, 3, False), 4), ((3, 0, False), 3), ((0, 0, True), 0), ((None, 0, False), None)):
            E, nid = mundo(); E['itens']['itens'][nid]['de'] = 'serpe'; abre_tudo(E, nid); diz(E, 'acende', 'vai'); o = S._obra(E, PID); estado.aplica(E, 'gera', [['obra', o['id'], 'blocos', 'poe', TS.BLOCOS], ['obra', o['id'], 'vig', 'poe', [[i, 'b'] for i in range(7)]]] + ([['obra', o['id'], 'forca', 'poe', 'menor']] if morta else []), onde=LID, texto='x')
            S.fim = lambda t, u: 'solta' if dados[0] != 5 else 'menor'; S._comum = lambda *a: dados; n0 = len(E['itens']['itens'])
            try:
                with contextlib.redirect_stdout(io.StringIO()): R = oficio.remata(E, o['id'])
            finally: S.fim = era; S._comum = comum
            it = E['itens']['itens'].get(R['item']) if R['item'] else None; livres = (it or {}).get('efeitos_livres') or 0
            if (it or {}).get('cat') != cat or livres != dados[1] or len(E['itens']['itens']) != n0 - (it is None) or estado.valida(E) or not FA.vivas(E, PID).get(o['id']) or S.saga(E, PID) or (it is None) != ('matéria se perdeu' in R['texto']) or it and oficio.FEM[cat] not in R['texto']: ruim.append((morta, dados, it, R['texto'][-400:], estado.valida(E)[:2]))
    confere(not ruim and visto == {'não se acha', 'volta e abre outra'}, f'os quatro fins e o do fogo sem guarda: a peça, o núcleo e o quadro são os que a tela diz; o que se soltou anda no ermo, vence-se, volta e abre outra saga com o preço pago: {ruim[:1]}')


def oficio_falha(E, oid): return FA.c_falha(E, PID, [oid])


def s19():
    """os fogos, as portas e o que gasta, pela linha de comando: sem `vai` nada muda e a tela diz o custo e o que se apaga; com `vai` sai só isso. E o quadro depois"""
    ruim = []; n = 0; morto = None
    def novo(panela):
        nonlocal morto
        E, nid = mundo(); p = E['gente'][PID]; estado.aplica(E, 'gera', [['item', 'nasce', itens.item('nucleo', 4, 'núcleo vivo', de='elemental-do-fogo', dono=PID)], ['item', 'nasce', itens.item('nucleo', 4, 'núcleo de serpe da serra', de='dragão-da-serra', dono=PID)]] + ([] if (p.get('marca') or {}).get('brasa611') else [['pessoa', PID, 'marca.brasa611', 'poe', 1]]), onde=LID, texto='x')
        for c in (('abre', 'arma', 'espada'), ('porta', 'nucleo', nid)): diz(E, *c)
        if panela: estado.aplica(E, 'gera', FA.acende_ef(E, PID, panela, 9), texto='x'); diz(E, 'porta', 'fogo', panela)
        morto = sorted(k for k, q in E['gente'].items() if q['lugar'] == LID and k not in (PID, OUTRO) and q['estado'] == 'vivo')[0]; q = E['gente'][morto]; q.update(estado='morto', morte=dict(dia=E['relogio']['dia'], onde=LID), moedas=0, carga={}); q.setdefault('afeto', {})[PID] = dict(a=70, r=0)
        for x in E['itens']['itens'].values():
            if x.get('dono') == morto: x.update(uso=None, dono=OUTRO)
        E['lugares'][LID]['dragao'] = dict(nome='x'); E['relogio']['bloco'] = 5; E['turno'].setdefault('dados', []); estado.grava(E); s = E['itens']['seq']; return E, nid, f'i{s - 1:04d}', f'i{s:04d}'
    era = estado.valida; import teste as T2; rc, ro = T2.rola_cem, T2.rola
    try:
        T2.rola_cem = lambda E, *a, **k: dict(rc(E, *a, **k), passou=True)
        def rola(E, *a, **k): x = ro(E, *a, **k); x['passou'] = True; return x
        T2.rola = rola
        for panela in (None, 'velho', 'raio'):
            for c, gasta in ((('velho',), 'brasa'), (('raio', 'mao'), 'hora'), (('raio', 'fincado'), 'hora'), (('fera', 'VIVO'), 'itens'), (('dragao', 'SERPE'), 'itens'), (('dragao', 'pedir'), 'moedas'), (('dragao', 'aguentar'), 'pv'), (('frio',), 'hora'), (('pira', 'MORTO', 'leva'), 'fama'), (('pira', 'MORTO', 'pede'), None)):
                E, nid, vivo, serpe = novo(panela); c = [dict(VIVO=vivo, SERPE=serpe, MORTO=morto).get(x, x) for x in c]; k = c[0]; f0 = _foto(E); n += 1
                ok, t, E = _cmd(FA, 'saga', 'fogo', *c); f1 = _foto(E); r0 = copy.deepcopy(S.saga(E, PID))
                if not ok or f0 != f1 or 'vai`' not in t or panela and panela != k and not ('se apaga' in t and TS.FOGOS[panela]['nome'] in t and TS.FOGOS[panela]['outro'] in t and 'porta do fogo se fecha' in t): ruim.append((panela, c, 'antes', t))
                ok, t, E = _cmd(FA, 'saga', 'fogo', *c, 'vai'); f2 = _foto(E); mudou = {a for a in f1 if f1[a] != f2[a]} - {'panela', 'hora', 'carga'}; q = diz(E)[0]
                if not ok or f2['panela'] != k or mudou - {gasta} or gasta in ('itens', 'moedas', 'pv', 'fama', 'brasa') and gasta not in mudou: ruim.append((panela, c, 'depois', ok, mudou, t))
                if panela and panela != k and (f"{TS.FOGOS[panela]['nome']}, que estava nela, se apagou" not in t or '[ ] o fogo: fechou-se' not in q or '[x] o fogo' in q): ruim.append((panela, c, 'o quadro', t, q))
                if gasta == 'itens' and 'não volta' not in t: ruim.append((c, 'não diz que acabou', t))
    finally: T2.rola_cem, T2.rola = rc, ro
    E, nid, vivo, serpe = novo(None); ok, t, E = _cmd(FA, 'saga', 'fogo', 'fera', nid, 'vai')
    if ok or nid not in E['itens']['itens'] or 'é o núcleo da obra' not in t: ruim.append(('queimou o núcleo da porta', t))
    E['itens']['itens'][nid]['dono'] = OUTRO; q = diz(E)[0]; t, ok = diz(E, 'acende')
    if '[ ] o núcleo: fechou-se' not in q or 'o núcleo: o núcleo' in q: ruim.append(('o quadro de um núcleo que se foi', q))
    confere(not ruim and n == 30, f'{n} trocas de fogo pela linha de comando: antes, o custo e o que se apaga, e nada muda; depois, só isso saiu, e o quadro fecha a porta: {ruim[:1]}')
    # as portas: o rumor uma vez por porta, a laje e o saber só com `vai`, o lugar sem nome de longe, as parcelas no quadro
    ruim = []; E, nid = mundo(); diz(E, 'abre', 'arma', 'espada'); t, ok = diz(E, 'porta', 'lugar', 'rocha'); f0 = estado.agora(E)
    if '2 blocos' not in t or '%' not in t or 'rocha' in S.saga(E, PID)['portas'] or f0 != estado.agora(E): ruim.append(('a laje', t))
    for _ in range(12):
        t, ok = diz(E, 'porta', 'lugar', 'rocha', 'vai')
        if 'lugar' in S.saga(E, PID)['portas']: break
    um = S.saga(E, PID)['rumor']; [diz(E, 'porta', 'lugar', 'rocha', 'vai') for _ in range(3)]; diz(E, 'porta', 'palavra', 'todos'); diz(E, 'porta', 'palavra', 'lugar'); diz(E, 'porta', 'palavra', 'todos')
    if um != 1 or S.saga(E, PID)['rumor'] != 2 or diz(E, 'porta', 'palavra', 'todos')[1]: ruim.append(('o rumor', um, S.saga(E, PID)['rumor']))
    E, nid = mundo(); diz(E, 'abre', 'arma', 'espada'); E['gente'][PID]['lugar'] = longe = next(k for k, l in sorted(E['lugares'].items()) if k not in LUGARES.values() and l.get('pop'))
    for l in ('rocha', 'sinos'):
        t, ok = diz(E, 'porta', 'lugar', l, 'vai')
        if ok or 'não é aqui' not in t or E['lugares'][S.onde(E, l)]['nome'] in t: ruim.append(('de longe', t))
    E, nid = mundo(); abre_tudo(E, nid, fogo='velho'); estado.aplica(E, 'gera', FA.acende_ef(E, PID, 'raio', 9), texto='x'); t = diz(E, 'porta', 'fogo', 'raio')[0]; q0 = diz(E)[0]
    if '?' not in q0 or 'a matéria brigam' in q0: ruim.append(('disse o que ele não sabe', q0))
    import caderno, nucleos
    estado.aplica(E, 'gera', caderno.aprende(E, PID, 'mat/ferro-mãe', 'x') + nucleos.aprende_ef(E, PID, 'elemental-do-fogo', ''), texto='x'); q = diz(E)[0]
    if not all(x in q for x in ('o Fogo Caído +10', 'a Rocha dos Penhascos +10', 'o fogo e a matéria brigam −6', 'o que foi pago +12', 'partida')): ruim.append(('as parcelas', q))
    c = S.saga_mais(E, PID, S.saga(E, PID)); E2, o = S._previa(E, PID, S.saga(E, PID)); z = S.conta(E2, PID, dict(o, saga_mais=[]))['soma']; y = S.conta(E2, PID, o)
    if y['soma'] - z != sum(x[2] for x in c) - y['saga_corte']: ruim.append(('as parcelas não são a soma', y['soma'] - z, c))
    t = diz(E, 'porta', 'saber')[0]
    if not all(S._num(x) in t for x in TS.SABER.values()): ruim.append(('o saber', t))
    f0 = _foto(E); E['gente'][OUTRO].setdefault('maestria', {})['forja'] = 8
    for c in (('porta', 'saber', 'mestre', OUTRO), ('despista',), ('acende',)):
        t, ok = diz(E, *c)
        if not ok or _foto(E) != f0 or 'vai`' not in t or S._obra(E, PID): ruim.append((c, t))
    estado.aplica(E, 'gera', [['item', 'nasce', itens.item('nucleo', 5, 'outro', de='serpe', dono=PID)]], texto='x'); i2 = f"i{E['itens']['seq']:04d}"; r = S.saga(E, PID); r['noites'] = 14; E['mundo']['oculto']['saga/' + PID] = r; diz(E, 'porta', 'saber', 'nucleo'); t, ok = diz(E, 'porta', 'nucleo', i2); r1 = S.saga(E, PID); diz(E, 'porta', 'nucleo', i2, 'vai'); r2 = S.saga(E, PID)
    if '14 noites' not in t or r1['noites'] != 14 or 'saber' not in r1['portas'] or r2['noites'] or 'saber' in r2['portas']: ruim.append(('trocar de núcleo', t, r2))
    confere(not ruim, f'as portas: a laje, o saber, o despiste e o acender só com `vai`; o rumor uma vez por porta; de longe, sem o nome do lugar; as parcelas do quadro somam o que a conta soma: {ruim[:1]}')


def s21():
    """em grade (mão, atributos, ferramenta, fogo, dado, bloco em que o fogo morre): a obra de fogo morto nunca rende mais, por bloco e pela mesma matéria, do que a Lendária comum; e a que se solta, nunca mais, em chance, do que uma Única comum"""
    ruim = []; n = 0; O = oficio.O; ch = lambda q, k: sum(p for a, p in q.items() if a is not None and a >= k)
    # a lei: para todo total e todo dado especial, o castigo é o pior entre ele e o que a obra comum daria
    for t in [*range(60, 340, 7), *(c + d for c in O.VALOR_CD for d in (-1, 0, 1, 19, 20))]:
        for uns in range(4):
            for vin in (0, 1, 2, 3):
                for fc in (-1, 2, 3, 4):
                    x = oficio._resolve(t, uns, vin, 5, fc); cat, liv, _ = S._comum(t, uns, vin, 5, fc, vin); y = S._solta(dict(foi_se=20, teto=5, ferramenta_cat=fc), t, uns, vin, vin); w = oficio._resolve(t - 20, uns, vin, 4, fc)['cat']; n += 1
                    if cat != x['cat'] or liv > oficio.conta_efeitos(x, vin)['livres'] or y[0] != w or y[1] > TS.EFEITOS_SOLTA or (y[0] or 0) > 4: ruim.append((t, uns, vin, fc, cat, x['cat'], y, w))
    confere(not ruim, f'{n} totais e dados: o castigo é o pior entre ele e o que a obra comum daria: {ruim[:2]}')
    ruim = []; n = 0; pior = 0; E, nid = mundo(); base = copy.deepcopy(E); import tabelas_materiais as TM
    m4 = next(k for k, m in sorted(TM.MATERIAL.items()) if m['cat'] == 4 and m['base'] == 'metal'); vistos = set()
    for mao in (6, 8):
        for at in (30, 60, 80, 100, 130, 170):
            for ferr in (True, False):
                for fogo in ('velho', 'raio'):
                    for quarto in ('acaso', 'paciencia') if at == 100 else ('acaso',):
                        E = copy.deepcopy(base); p = E['gente'][PID]; p['maestria']['forja'] = mao; p['atributos'].update({k: at for k in p['atributos']})
                        if ferr: estado.aplica(E, 'mestre', [['item', 'nasce', dict(itens.item('ferramenta', 4, oficio='forja', dono=PID), feito_por=PID)]], texto='x')
                        r = dict(d=1, estado='portas', tipo='arma', familia='espada', material=None, oficio='forja', rumor=0, rumor_d=1, degraus=[], portas=dict(materia=dict(v='ferro-mãe:6'), nucleo=dict(v=nid), fogo=dict(v=fogo), lugar=dict(v='rocha'), saber=dict(v='mestre'), preco=dict(v='nome', paga=None, obra=None), palavra=dict(v='todos')))
                        pc = S._peca(E, r); o = dict(quem=PID, lugar=LID, oficio='forja', peca=pc, quarto=quarto, saga_mais=S.saga_mais(E, PID, r), vig=[], blocos=0, saga=dict(portas=r['portas']), oo='saga', tipo='outro')
                        o['vig'] = [[k, 'a'] for k in range(7)] if at in (80, 100) else []
                        com = oficio.valor(E, PID, 5, 'forja', LID, quarto, None, dict(pc)); morta = S.conta_morta(E, PID, o); viva = S.conta(E, PID, o); vistos.add(round(viva['saga']['solta'], 1)); n += 1; ch(morta['chances'], 5) > viva['saga']['nasce'] + viva['saga']['muda'] + viva['saga']['menor'] + 1e-9 and ruim.append(('o fogo morto dá mais Lendária do que o vivo', mao, at, viva['saga'], morta['chances']))
                        for bloco in (10, 12, 17, 28, 44, 62):      # (a segunda vigília perdida seguida: do décimo bloco em diante)
                            pede = max(bloco, morta['blocos'])
                            for k in (3, 4, 5):
                                a = ch(morta['chances'], k) / pede; b = ch(com['chances'], k) / com['blocos']; n += 1
                                if a > b + 1e-12: ruim.append((mao, at, fogo, quarto, bloco, k, a, b))
                        u = oficio.valor(E, PID, 4, 'forja', LID, quarto, None, dict(pc, cat=4, materia_de=m4)); a = ch(viva['vazia'], 4); b = ch(u['chances'], 4); n += 1; pior = max(pior, a - b)
                        if a > b + 1e-9: ruim.append(('solta', mao, at, ferr, fogo, quarto, a, b))
    confere(not ruim and len(vistos) > 4, f'{n} casos em grade: largar o fogo rende, por bloco e pela mesma matéria, no máximo o da Lendária comum (e gasta ainda o fogo, o lugar e o preço); a Única vazia da que se solta não sai com mais chance do que uma Única comum (a maior folga: {pior:.3f}): {ruim[:3]}')
    # o quadro, a última porta e o `acende` abrem também quando quase não há chance de ela se soltar, e quando é certa
    ruim = []; era = S.fim
    for f in ('nasce', 'muda', 'menor', 'solta'):
        E, nid = mundo(); S.fim = lambda t, u: f
        try:
            abre_tudo(E, nid); telas = [diz(E), diz(E, 'acende')]
            if not all('Se acendesse hoje' in t and ('Se se soltar, sai vazia' in t) == (f == 'solta') for t, _ in telas): ruim.append((f, telas))
        except Exception as x: ruim.append((f, repr(x)))
        finally: S.fim = era
    confere(not ruim, f'o quadro e o `acende` abrem com qualquer chance de se soltar, de nenhuma a certa: {str(ruim[:1])[:600]}')


def s20(n=35, sem=5, conta=None):
    """a saga inteira por comandos de verdade, de abrir a portas, fogo, vigílias e fim, só e acompanhado, com e sem preparo, e com o relógio além do maior prazo: nada caro sai num comando que outro, antes, não tenha dito"""
    import ato, traceback; R = random.Random(sem); v = R.choice; ruim = []; feitos = avisos = vidas = 0; E = None; era = ceu.nome; fins = {}; passo = 0
    CARO = dict(moedas='prata', fama='fama', pv='PV', mao='mão', anos='anos', saber='saber', brasa='brasa', itens='', carga='', panela='apaga')
    def caro(a, b):
        L = [k for k in ('moedas', 'fama', 'pv') if b[k] < a[k] - (0 if k != 'pv' or a['hora'] == b['hora'] else a['pv'] * .1)] + [k for k in ('mao', 'anos', 'saber') if a[k] != b[k]] + (['brasa'] if a['brasa'] and not b['brasa'] else []) + (['itens'] if set(a['itens']) - set(b['itens']) else [])
        return L + (['carga'] if any(b['carga'].get(k, 0) < m for k, m in a['carga'].items() if k != 'comida') else []) + (['panela'] if a['panela'] and a['panela'] != b['panela'] else []) + (['hora'] if b['hora'] - a['hora'] > 1 else [])
    def novo():
        E, nid = mundo(); so = R.random() < .4; cru = R.random() < .3; p = E['gente'][PID]; estado.aplica(E, 'gera', [['pessoa', PID, 'marca.brasa611', 'poe', 1], ['pessoa', PID, 'carga.carvão', 'soma', 30], ['item', 'nasce', itens.item('nucleo', 4, 'núcleo vivo', de='elemental-do-fogo', dono=PID)], ['pessoa', OUTRO, f'afeto.{PID}', 'soma', dict(a=v((0, 90)), r=0)]], onde=LID, texto='x')
        E['gente'][OUTRO].setdefault('maestria', {})['forja'] = 8; p['fama'] = v((0, 2, 60))
        if so: E['gente'][OUTRO]['lugar'] = next(k for k in sorted(E['lugares']) if k != LID)
        if cru: p['carga'] = dict(comida=60)
        elif R.random() < .7: k_ = v(('velho', 'frio', 'raio')); estado.aplica(E, 'gera', FA.acende_ef(E, PID, k_, 60), texto='x'); abre_tudo(E, nid, v((None, 'nome', 'anos', 'mao')), k_)
        E['turno'].setdefault('dados', []); estado.grava(E); return E, nid
    try:
        for i in range(n):
            if not E or E['gente'][PID]['estado'] != 'vivo' or passo > 45: E, nid = novo(); passo = 0; vidas += 1
            passo += 1; ceu.nome = era if R.random() < .2 else (lambda *a, **k: 'chuva'); r = S.saga(E, PID); o = S._obra(E, PID); nucs = [k for k, x in E['itens']['itens'].items() if x.get('dono') == PID and x.get('tipo') == 'nucleo'] or ['i9999']; mit = [k for k, x in E['itens']['itens'].items() if x.get('mitica')]
            falta = [k for k in TS.PORTAS if r and k not in S.abertas(E, PID, r)] if r and not o else []
            porta = dict(materia=['materia', 'ferro-mãe'], nucleo=['nucleo', v(nucs)], fogo=['fogo', (FA.panela(E, PID) or {}).get('fogo') or 'velho'], lugar=['lugar', v(('rocha', 'rocha', 'rocha', 'sinos'))], saber=['saber', *v((['mestre', OUTRO], ['erro'], ['nucleo'], ['peca', v(mit or ['i9'])], []))], preco=['preco', v(list(TS.PRECOS)), *v(([], ['paga=' + OUTRO]))], palavra=['palavra', *v((['todos'], ['alguem', OUTRO], ['lugar'], ['calada']))])
            fogo = ['fogo', *v((['velho'], ['raio', 'mao'], ['raio', 'fincado'], ['fera', v(nucs)], ['frio'], ['dragao', v(nucs)], ['pira', OUTRO, 'leva']))]
            if not r: c = ['abre', *v((['arma', 'espada'], ['escudo']))]
            elif o: k = len(o['vig']); c = ['vigia', v('aab')] if k < 7 and o['blocos'] >= S._alvo(k) and not o.get('forca') else v(([], ['guarda', OUTRO], ['desfaz', v(mit or ['i9'])]))
            elif falta and falta != ['saber'] and R.random() < .75:      # a que falta, na ordem; o fogo, se não o tem na panela
                k = next(x for x in falta if x != 'saber'); c = fogo if k == 'fogo' and not (FA.panela(E, PID) or {}).get('fogo') else ['porta', *porta[k]]
            else: c = v([['porta', *porta[v(falta)]]] * 6 + [fogo, fogo, ['despista'], ['velho', v(('conta', 'manda'))], ['rival', v(('junta', 'vende', 'atrasa', 'rouba'))], []]) if falta and falta != ['saber'] else v([['acende'], ['acende', 'paciencia'], fogo, ['porta', *porta[v(TS.PORTAS)]]])
            if mit and R.random() < .2: c = [v(('conselho', 'cumpre', 'desfaz')), v(mit)]
            E['relogio']['bloco'] = v((1, 2, 5, 5)); estado.grava(E); a0 = _foto(E); p0 = V.prata(E); id_ = (i, tuple(c))
            try:
                antes = _cmd(FA, 'saga')[1] + (_cmd(FA, 'saga', 'vigia')[1] if c[:1] == ['vigia'] else ''); ok, t, E = _cmd(FA, 'saga', *c); a1 = _foto(E); L = caro(a0, a1)
                if c[:1] == ['vigia']:
                    linha = next((l for l in antes.split('\n') if l.startswith(f'  {c[1]}) ')), ''); L = [k for k in L if CARO.get(k, '?') not in linha or k in ('itens', 'carga') and not re.search(r'fogo|carvão|obra', linha)]
                elif c[:1] == ['rival']: L = [k for k in L if k != 'hora']
                if L: ruim.append((id_, 'caro sem aviso', L, t[-300:]))
                fim = 'vai' if 'vai`' in t else 'sim' if ok and c[:1] in (['desfaz'], ['cumpre']) and 'sim' in t else None
                if fim:
                    if a0 != a1: ruim.append((id_, 'a tela que só mostra mexeu', t[-300:]))
                    avisos += 1; antes += t; ok, t, E = _cmd(FA, 'saga', *c, fim); a2 = _foto(E); L = [k for k in caro(a1, a2) if k == 'hora' and 'bloco' not in antes or k in ('moedas', 'fama', 'pv', 'mao', 'brasa') and CARO[k].lower() not in antes.lower() or k == 'panela' and 'apaga' not in antes and 'sai da panela' not in antes]
                    if L: ruim.append((id_, 'saiu o que não disse', L, antes[-400:], t[-300:]))
                feitos += ok; o = S._obra(E, PID)
                if 'recusado' in t or 'Traceback' in t: ruim.append((id_, t[-300:]))
                if o and not o.get('forca') and R.random() < .8:      # a obra anda: até a pergunta que vem, ou até o fim
                    k = len(o['vig']); estado.aplica(E, 'gera', [['obra', o['id'], 'blocos', 'poe', max(o['blocos'], S._alvo(k) if k < 7 else TS.BLOCOS - 1)], ['obra', o['id'], 'ult', 'poe', estado.agora(E)]], texto='x'); descansa(E); estado.grava(E); k == 7 and [_cmd(oficio, 'continua', o['id'])]
                elif R.random() < .15: E['relogio']['dia'] += v((8, 30, 70, 400)); descansa(E); E['gente'][PID]['carga']['comida'] = 60; estado.grava(E); _cmd(ato, 'dormir', 4)
                E = estado.carrega(); z = estado.valida(E)
                if z or abs(V.prata(E) - p0) > 1e-6: ruim.append((id_, z[:2] or 'prata', t[-200:])); E = None; continue
                if r and not S.saga(E, PID): f = S.reg(E, PID).get('fim'); fins[f] = fins.get(f, 0) + 1
                descansa(E); E['gente'][PID]['pv'] = estado.pv_max(E['gente'][PID]) if E['gente'][PID]['estado'] == 'vivo' else 0; estado.grava(E)
            except Exception: ruim.append((id_, traceback.format_exc()[-900:])); E = None
    finally: ceu.nome = era
    if conta is not None: conta.update(fins=fins, vidas=vidas, ruim=ruim, avisos=avisos, feitos=feitos)
    confere(not ruim and feitos > n // 5 and avisos, f'{n} passos sorteados da saga inteira ({feitos} feitos, {avisos} com aviso antes, {vidas} vidas): sem exceção nem campo recusado, prata igual, valida vazio, e nada caro sem um comando antes que o diga: {ruim[:2]}')


for nome in (sys.argv[1:] or [f's{i}' for i in range(1, 22)]):
    print(f'{nome.upper()} ({time.time() - T0:.0f}s)'); FA.ap_mole.caiu = 0; SG.OFICIOS['SAGA_LUGARES'] = dict(LUGARES)
    globals()[nome]()
print(f"\n{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} em {time.time() - T0:.0f}s")
sys.exit(1 if FALHAS else 0)
