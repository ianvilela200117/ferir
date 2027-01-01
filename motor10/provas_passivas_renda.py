#!/usr/bin/env python3
"""provas_passivas_renda.py — a área 9, parte 2 (os combinados). Nada toca o save: a pasta do mundo é temporária.
Uso: python3 provas_passivas_renda.py          (cerca de 1 minuto)
     python3 provas_passivas_renda.py varre [N]    (N comandos de verdade sorteados, com o relógio andando)
Quanto rendem num ano: provas_passivas_ano.py. O que acontece quando falta a oficina, a pessoa ou a peça: provas_passivas_oficina.py"""
import contextlib, copy, io, json, os, pickle, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_renda_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, gera, itens, etapa_variedade, ganchos as G, caixa, mercado, ato
import passivas_renda as PR, tabelas_passivas_renda as TR

json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))      # o mesmo conteúdo, sem o recuo das linhas: gravar deixa de ser metade do tempo da prova
FALHAS = []; T0 = time.time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def poe(pid, c, v): return ['pessoa', pid, c, 'poe', v]


def mundo():
    E = calado(gera.mundo, 7)[0]; calado(etapa_variedade.entra, E, frentes=())
    viv = lambda lid: [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('lugar') == lid]
    papeis = lambda lid: {E['gente'][k].get('papel') for k in viv(lid)}
    lid = max((l for l, x in E['lugares'].items() if x.get('pop')), key=lambda l: len(papeis(l) & {'taverneiro', 'mercador', 'ferreiro', 'sacerdote', 'aprendiz', 'coureiro', 'mineiro'}) * 100 + len(viv(l)))
    eu = next(k for k in viv(lid) if E['gente'][k].get('papel') not in ('taverneiro', 'mercador', 'ferreiro', 'sacerdote', 'aprendiz', 'criança'))
    E['gente'][eu]['jogador'] = True
    rico = max(E['lugares'], key=lambda l: (E['lugares'][l].get('estoque') or {}).get('prata', 0))
    ap(E, ['estoque', rico, 'prata', 'soma', -600], ['pessoa', eu, 'moedas', 'soma', 600], poe(eu, 'marca.oficina_propria', lid), poe(eu, 'marca.oficina_paga', 8),
       poe(eu, 'marca.oficina_guarda', {'metal:0': 400, 'carvão': 400, 'comida': 100, 'madeira:0': 20}))
    # gente que faltar no lugar muda-se para ele
    for papel in ('taverneiro', 'mercador', 'sacerdote', 'aprendiz', 'ferreiro', 'mineiro'):
        if papel not in papeis(lid):
            k = next((k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('papel') == papel and k != eu), None)
            if k: ap(E, ['pessoa', k, 'lugar', 'poe', lid])
    # duas obras Raras dele e uma ferramenta, feitas por ele
    ef = []
    for i, it in enumerate((itens.item('arma', 3, familia='espada'), itens.item('arma', 2, familia='adaga'), itens.item('ferramenta', 1, forma='picareta', oficio='forja'))):
        it['dono'] = eu; it['feito_por'] = eu; ef.append(['item', 'nasce', it])
    n = E['itens']['seq']; ap(E, *ef); E['_prova'] = dict(eu=eu, lid=lid, espada=f'i{n+1:04d}', adaga=f'i{n+2:04d}', pic=f'i{n+3:04d}')
    return E


CURTA = ('mercado', 'oficina_propria', 'caixa', 'contrato', 'casos', 'passivas')
def passo_dias(E, n, inteira=False):
    """o dia passa como no jogo, pela mesma porta (ato._mundo_vira); sem `inteira`, só os módulos que tocam os combinados (o mercado, a oficina, a caixa, os contratos, as passivas): o mundo inteiro se prova em provas_passivas_save.py e na R15"""
    todos = estado.modulos
    if not inteira: estado.modulos = lambda x=None: [m for m in todos(x) if m.__name__ in CURTA]
    try:
        for _ in range(n): ap(E, ['relogio', estado.M.BLOCOS_DIA]); calado(ato._mundo_vira, E)
    finally: estado.modulos = todos


BASE = mundo(); P = BASE.pop('_prova'); EU, LID, PECA, PIC = P['eu'], P['lid'], P['espada'], P['pic']; BYTES = pickle.dumps(BASE)
def novo():
    E = pickle.loads(BYTES); estado.da_etapa_registra(E); return E


def com_de(E, papel, lid=None): return next((k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('papel') == papel and p.get('lugar') == (lid or LID) and k != EU), None)


def campos(E, K):
    """um combinado de pé, posto à mão (a prova das saídas não depende de o mundo o oferecer)"""
    d = E['relogio']['dia']
    ermo = next((e for e in E['lugares'][LID].get('vizinhos') or [] if E['lugares'][e].get('coleta')), LID)
    base = dict(mao='justo', passo=0, d=d, soube=None, idade=d, zelo=None)
    x = dict(banco=dict(com=com_de(E, 'aprendiz'), onde=LID, licoes=['fogo', 'malho'], guardadas=[]), punho=dict(com=None, onde=LID, ult=0), parte=dict(com=com_de(E, 'mercador'), onde=LID, deve={}),
             fica=dict(com=com_de(E, 'sacerdote'), onde=LID, iid=P['espada'], familia='brasa'), pe_fogo=dict(com=None, onde=LID, noites=[]),
             bigorna_rua=dict(com=com_de(E, 'ferreiro'), onde=LID, deve=0, junta=0, ult=d, queixa=d), cadeira=dict(com=None, onde=LID, taverneiro=com_de(E, 'taverneiro')),
             ouvido=dict(com=None, onde=LID, assuntos=[], vem=[], ult=0), meia=dict(com=com_de(E, 'mineiro') or com_de(E, 'taverneiro'), onde=ermo, casa=LID, bem='madeira', iid=P['pic'], fundo=0, guarda={}),
             corvo=dict(com=None, onde=LID, dias0=d, comeu=0, achados=[], dev=0, guardei=0, casa=None))[K]
    if K == 'ouvido':
        x['com'] = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('lugar') != LID and p.get('papel') == 'taverneiro' and p.get('lugar') in E['lugares']); x['onde'] = E['gente'][x['com']]['lugar']
    return dict(base, **x)


def arma(E, *Ks, **mais):
    R = dict(portas={TR.RENDE[K][1]: K for K in Ks})
    ef = []
    for K in Ks:
        R[K] = dict(campos(E, K), **mais)
        if K == 'fica': ef.append(['item', P['espada'], 'dono', 'poe', R[K]['com']])
        if K == 'meia': ef.append(['item', P['pic'], 'dono', 'poe', R[K]['com']])
    ap(E, *ef, poe(EU, 'marca.renda', R)); return R


def renda(E): return E['gente'][EU]['marca'].get('renda') or {}
PRATA = mercado.prata_do_mundo


def r1():
    print('R1 · a regra pura, um ano, 20 sementes, três combinados')
    faixa = dict(folga=((4, 8), (.7, 2.6)), justo=((7, 11), (2.2, 4)), aperto=((13, 20), (5, 8)))
    for mao, ((s0, s1), (q0, q1)) in faixa.items():
        for zelo in (False, True):
            S = Q = 0; ruim = 0
            for sem in range(200):
                rs = random.Random(sem); ult = None; R = {K: dict(mao=mao, passo=0, d=0, soube=None, idade=0) for K in ('banco', 'parte', 'meia')}; z = {K: -999 for K in R}
                for dia in range(1, 365, 7):
                    dado = {K: rs.randrange(100) for K in sorted(R)}
                    x = PR.anda(R, ult, dia, dado.get, lambda K: PR.pct(R[K], dia))
                    if x:
                        K, o = x; r = R[K]
                        if o == 'passo': r['passo'] += 1; r['d'] = dia; r['soube'] = dia; S += 1
                        else:
                            Q += 1; ruim += dia - r['soube'] < 7 or dia - (-99 if ult is None else ult) < 28; ult = dia; r.update(passo=0, soube=None, d=dia, idade=dia)
                    if zelo:
                        for K, r in R.items():
                            if r['passo'] == 1 and dia - z[K] >= TR.MAO[mao][2]: r['passo'] = 0; r['soube'] = None; z[K] = dia
            S /= 200; Q /= 200
            if not zelo: confere(s0 <= S <= s1 and q0 <= Q <= q1 and not ruim, f'{mao}: {S:.1f} sinais e {Q:.2f} quebras no ano, nenhuma sem aviso de 7 dias nem a menos de 28 da outra')
            else: confere((Q < .6 if mao != 'aperto' else 3.0 <= Q <= 4.6) and not ruim, f'{mao} com o zelo em dia: {Q:.2f} quebras')


def r3():
    print('R3 · as portas')
    E = novo(); R = arma(E, 'pe_fogo')
    confere(PR._barrado(E, EU, 'bigorna_rua', renda(E)) and 'bigorna_rua' not in [x[0] for x in PR.nasce(E, EU)] and str(calado(PR.aceita, E, EU, 'bigorna_rua')).startswith('SAIU'), 'um lado fecha o outro: nem oferta nem aceite')
    t = calado(PR.c_vira, E, EU, ['casa'], {}); confere('uma vez' in t.lower() and 'pe_fogo' in renda(E), 'vira diz o preço antes')
    calado(PR.c_vira, E, EU, ['casa'], {'sim': '1'}); R = renda(E)
    confere('pe_fogo' not in R and R['portas']['casa'] == 'bigorna_rua' and str(calado(PR.aceita, E, EU, 'bigorna_rua')).startswith('SAIU'), 'virada: 91 dias sem dar nada')
    confere(str(calado(PR.c_vira, E, EU, ['casa'], {'sim': '1'})).startswith('SAIU'), 'só uma vez')
    ap(E, poe(EU, 'marca.renda', {}))
    h = com_de(E, 'mercador'); arma(E, 'cadeira'); ef = PR.heranca(E, EU, h, [])
    confere(ef and ef[0][4]['cadeira']['passo'] == 1, 'o herdeiro recebe com passo 1')
    V = renda(E); ap(E, poe(h, 'marca.renda', dict(portas=dict(rua='ouvido'), ouvido=campos(E, 'ouvido'))))
    confere(not PR.heranca(E, EU, h, []) or 'cadeira' not in PR.heranca(E, EU, h, [])[0][4], 'a herança não põe os dois lados')
    arma(E, 'meia'); ap(E, poe(EU, 'marca.renda', dict(meia=dict(campos(E, 'meia'), com=h))))
    ef = PR.morreu(E, h, []); confere(ef and 'meia' not in ef[0][4], 'morreu o outro lado: acaba, sem saída a escolher')


def r4():
    print('R4 · as 30 saídas, com o outro lado aqui, longe e morto; e a c por prazo')
    erros = []; n = 0; t = time.time()
    longe = next(x for x in BASE['lugares'] if x != LID and BASE['lugares'][x].get('pop'))
    for K in TR.RENDE:
        for letra in 'abc':
            for como in ('aqui', 'longe', 'morto'):
                E = novo(); R = arma(E, K, passo=2, soube=1)
                if K == 'punho': ap(E, poe(EU, 'marca.renda', dict(renda(E), quem={com_de(E, 'mercador'): ['mat/x'], com_de(E, 'taverneiro'): ['mat/x']})))
                com = renda(E)[K].get('com')
                if como == 'morto':
                    if not com: continue
                    ap(E, ['pessoa', com, 'estado', 'poe', 'morto'])
                elif como == 'longe': ap(E, ['pessoa', EU, 'lugar', 'poe', longe])
                elif com and K in ('punho', 'ouvido', 'escola'): ap(E, ['pessoa', EU, 'lugar', 'poe', E['gente'][com]['lugar']])      # 'aqui': onde o outro está
                p0 = PRATA(E)
                try:
                    with contextlib.redirect_stdout(io.StringIO()): PR._abre_quebra(E, EU, K)
                    if K == 'meia' and letra == 'a' and como != 'morto':
                        for _ in range(7):
                            if 'meia' not in renda(E) or renda(E)['meia']['passo'] == 0: break
                            calado(PR.c_acaba, E, EU, ['meia', 'a'], {})
                    else:
                        t_ = calado(PR.c_acaba, E, EU, [K, letra], {})
                        if str(t_).startswith('SAIU') and como != 'longe': erros.append((K, letra, como, t_))
                    n += 1
                except Exception as ex: erros.append((K, letra, como, repr(ex)))
                if estado.valida(E) or PRATA(E) != p0: erros.append((K, letra, como, 'mundo torto' if estado.valida(E) else f'prata {PRATA(E) - p0}'))
    confere(not erros, f'{n} saídas sem erro, sem campo recusado, sem prata nova ({time.time() - t:.0f}s)' + (f': {erros[:5]}' if erros else ''))
    E = novo(); arma(E, 'cadeira', 'corvo', passo=2, soube=1); L = renda(E)
    confere(len(PR._semana.__name__) > 0 and str(calado(PR.larga_k, E, EU, 'cadeira')).startswith('SAIU'), 'no passo 2 não se larga')
    E = novo(); arma(E, 'cadeira', passo=2, soube=1); calado(PR.c_acaba, E, EU, ['cadeira', 'b'], {}); confere('cadeira' in renda(E) and renda(E)['cadeira']['passo'] == 0, 'no passo 2, antes da quebra, escolhe-se sem perder')


def r14():
    print('R14 · o fim da quebra chega à saída: 30 pela letra, 10 pelo silêncio')
    import passivas as P_; mudos = []; velha = []; n = 0
    for K in TR.RENDE:
        for letra in ('a', 'b', 'c', None):
            E = novo(); arma(E, K, passo=2, soube=1, sinal='s'); R = renda(E)
            if K == 'banco':
                it = itens.item('arma', 1, familia='adaga'); it.update(dono=R[K]['com']); ap(E, ['item', 'nasce', it]); R[K]['guardadas'] = [f"i{E['itens']['seq']:04d}"]
            if K == 'punho': R['quem'] = {com_de(E, 'mercador'): ['mat/x'], com_de(E, 'taverneiro'): ['mat/x']}
            if K == 'corvo': R[K]['achados'] = [dict(k='moeda', dono=com_de(E, 'mercador'), d=1, prata=3)]
            ap(E, poe(EU, 'marca.renda', R))
            if K == 'ouvido' and letra == 'a': ap(E, ['pessoa', EU, 'lugar', 'poe', R[K]['onde']])
            E['turno']['notas'] = []
            calado(PR._abre_quebra, E, EU, K); xid = renda(E)[K]['quebrou']; g0 = copy.deepcopy(E['gente']); i0 = copy.deepcopy(E['itens']['itens'])
            if letra == 'a' and K == 'meia':      # a letra a da galeria é cavar: responde-se com o comando
                for _ in range(6):
                    if 'meia' in renda(E) and renda(E)['meia'].get('quebrou'): t = calado(PR.c_acaba, E, EU, ['meia', 'a'], {})
            else:
                if letra: calado(caixa.responde, E, xid, letra)
                for _ in range(1 if letra else 9): ap(E, ['relogio', 6]); calado(caixa.virada, E); PR.virada(E)
                t = ' '.join(E['turno'].get('notas') or [])
            n += 1; tela = ' '.join(PR.ver(E, EU)); m_ = ' '.join(P_.mesa(E)); falta = []
            for k, q in E['gente'].items():
                if q['estado'] != g0[k]['estado'] and q['nome'] not in t: falta.append(('morreu', q['nome']))
            for i, it in E['itens']['itens'].items():
                a = i0.get(i) or {}
                if a.get('dono') == EU and (it.get('dono') != EU or it.get('dur') != a.get('dur')) and it['nome'] not in t: falta.append(('a peça', it['nome']))
                if K in ('banco', 'fica') and a.get('dono') == g0[EU]['marca'].get('renda', {}).get(K, {}).get('com', 0) and it.get('dono') not in (a.get('dono'), EU) and it['nome'] not in t: falta.append(('a peça guardada', it['nome']))
            dif = g0[EU]['moedas'] - E['gente'][EU]['moedas']
            if dif > 0 and str(dif) not in t: falta.append(('prata', dif))
            if (renda(E).get(K) or {}).get('quebrou') or estado.valida(E): falta.append('não fechou, ou o mundo não vale')
            if not t or TR.RENDE[K][0] not in t and not (K == 'meia' and letra == 'a'): falta.append('nada dito')
            if letra != 'a' or K != 'meia':
                if t.split(' (')[0][-60:] not in tela + ' '.join(E['turno']['notas']) or not m_: falta.append('fora da tela')
            if falta: mudos.append((K, letra, falta, t[:160]))
            if f'`passivas.py acaba {K} ' in m_ + ' '.join(x[1] for x in renda(E).get('notas') or []) and not (renda(E).get(K) or {}).get('quebrou'): velha.append((K, letra))
    confere(not mudos and n == 40, f'{n} fins de quebra: a tela diz a pessoa, a peça e a prata que se foram {mudos[:4]}')
    confere(not velha, f'fechada a quebra, a pergunta velha sai da tela {velha[:4]}')
    E = novo(); arma(E, 'cadeira', 'corvo', 'banco'); R = renda(E); d = E['relogio']['dia']; R['notas'] = [[d, f'nota {i}'] for i in range(4)] + [[d - 5, 'nota velha'], [d - 9, 'nota passada']]; ap(E, poe(EU, 'marca.renda', R)); t = ' '.join(PR.ver(E, EU)); m_ = P_.mesa(E)[0]
    confere(all(f'nota {i}' in t for i in range(4)) and 'nota velha' in t and 'nota passada' not in t and 'e mais 3' in m_ and len(m_.encode()) <= 230, f'várias notas no dia: a MESA diz que há mais, e `ver` mostra as de 7 dias ({m_})')


def r15():
    print('R15 · a oficina e o aprendiz, a herança e a palavra')
    import passivas as P_, encomendas
    def b(guarda=None, **k):
        E = novo(); arma(E, 'banco', **k); ap(E, poe(EU, 'marca.oficina_guarda', guarda), poe(EU, 'marca.oficina_paga', 900)); return E
    feitas = lambda E: sum(1 for i, it in E['itens']['itens'].items() if i not in BASE['itens']['itens'] and it.get('feito_por') == renda(E)['banco']['com'])
    lev = lambda E: E['gente'][EU].get('carga', {}).get('metal:0', 0)
    E = b(); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 20]); passo_dias(E, 21, True); confere(feitas(E) >= 1 and lev(E) == 14, f'com o dono em casa, a virada inteira: {feitas(E)} peça(s) em 3 semanas, e o metal sai da carga dele ({20 - lev(E)})')
    E = b(); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 20]); t = calado(PR.c_deixa, E, EU, ['metal:0'], {'n': '6'}); passo_dias(E, 7); confere(lev(E) == 14 and renda(E)['banco']['metal'] == {'metal:0': 4}, f'o que ele deixa fica com o aprendiz, e a virada não o devolve: {t}')
    ap(E, ['pessoa', EU, 'lugar', 'poe', next(x for x in E['lugares'] if x != LID and E['lugares'][x].get('pop'))]); passo_dias(E, 14); confere(not renda(E)['banco'].get('metal') and feitas(E) >= 1 and lev(E) == 14, f'fora, ele trabalha o que ficou ({feitas(E)} peças), e a carga não é tocada')
    passo_dias(E, 7); confere(any('varre' in x[1] for x in renda(E)['notas']), 'acabou o metal: varre, e se diz')
    ap(E, ['pessoa', EU, 'lugar', 'poe', LID]); calado(PR.c_deixa, E, EU, ['metal:0'], {'n': '5'}); r = calado(PR.larga_k, E, EU, 'banco'); passo_dias(E, 1); confere('banco' in renda(E) or lev(E) == 14 and 'espera' not in renda(E), f'acabado o trato, o metal que sobrou volta ({str(r)[:120]})')
    E = novo(); h = com_de(E, 'mercador'); arma(E, 'pe_fogo', 'cadeira', 'corvo', 'punho'); E['gente'][h].update(nivel=1, habilidades={k: {} for k in [x for x in __import__('tabelas_habilidades').HABILIDADES if not __import__('arvore').eh_passiva(x)][:__import__('arvore').vagas(E['gente'][h])]}); E['gente'][h]['marca'] = {k: v for k, v in (E['gente'][h].get('marca') or {}).items() if k not in ('renda', 'passivas')}
    import arvore; ef = PR.heranca(E, EU, h, [poe(h, 'marca.oficina_propria', LID)]); x = dict(E['gente'][h], marca=dict(E['gente'][h]['marca'], renda=ef[0][4])); q = len(PR.ativos(ef[0][4])); fora = sum('não há vaga' in y[1] for y in ef[0][4].get('notas', []))
    confere(0 < q and fora and q + fora == 4 and not arvore.cabe(x, []) and arvore.cabe(x, ['renda']), f'o herdeiro recebe só o que cabe ({q} de 4), e se diz o que ficou de fora ({fora})')
    E = novo(); ap(E, poe(EU, 'marca.encomendas', dict(L=[dict(id='ec1', fase='entregue')], prox=999)));
    for _ in range(3): ap(E, *(P_._bloco(E, EU, 'nada', None) or [['relogio', 1]])); E['relogio']['dia'] += 1
    confere(P_.pas(E['gente'][EU])['vida'].get('palavra_vale', {}).get('n') == 1, 'a encomenda entregue conta como palavra cumprida, uma vez só')
    for venceu in (False, True):
        E = novo(); m = P_.pas(E['gente'][EU]); m['fiado'] = dict(lid=LID, n=5, ate=E['relogio']['dia'], **({'venceu': True} if venceu else {})); ap(E, P_.poe_pas(EU, m)); calado(P_.virada, E)
        confere(('palavra_vale' in P_.pas(E['gente'][EU])['vida']) != venceu, 'o fiado pago ' + ('depois de vencido não conta' if venceu else 'no prazo conta'))


def r5():
    print('R5 · os 11 braços dados')
    E = novo(); p = E['gente'][EU]
    for par_, k in TR.BRACOS.items():
        a, b = sorted(par_, key=lambda x: x not in TR.RENDE)
        if a not in TR.RENDE: a, b = b, a
        R = {a: dict(mao='justo'), b: dict(mao='justo')} if b in TR.RENDE else {a: dict(mao='justo')}
        if b not in TR.RENDE:
            old = PR._tem; PR._tem = lambda E, p, K: K == b
            ligado = PR.par(R, a, b, E, p); PR._tem = lambda E, p, K: None; sem = PR.par(R, a, b, E, p); PR._tem = old
        else: ligado = PR.par(R, a, b); sem = PR.par({a: R[a]}, a, b)
        confere(ligado == k and sem is None, f'{a} + {b}: {k}')
    E = novo(); arma(E, 'banco', 'meia'); ap(E, poe(EU, 'marca.oficina_guarda', None))
    passo_dias(E, 7); confere(not any('falta metal' in x[1] for x in renda(E).get('notas', [])), 'banco + meia: sem metal na oficina, o aprendiz trabalha o do veio')
    E = novo(); arma(E, 'banco'); ap(E, poe(EU, 'marca.oficina_guarda', None)); passo_dias(E, 7)
    confere(any('falta metal' in x[1] for x in renda(E).get('notas', [])), 'sem a meia, ele varre')


def r6():
    print('R6 · a meia e a galeria')
    E = novo(); arma(E, 'meia'); r = renda(E)['meia']; bem = r['bem'] + ':0'; antes = E['lugares'][r['onde']]['coleta'].get(bem, 0); d0 = E['itens']['itens'][P['pic']]['dur'][0]
    passo_dias(E, 7); depois = E['lugares'][r['onde']]['coleta'].get(bem, 0)
    g = (E['gente'][EU]['marca'].get('oficina_guarda') or {})
    confere(antes - depois in (3, 4, 2) or depois < antes, f'o ermo desce o que saiu ({antes} → {depois})')
    confere(E['itens']['itens'][P['pic']]['dur'][0] < d0, 'a ferramenta gasta')
    vivos = 0; N = 120
    ajud = [k for k, p in sorted(BASE['gente'].items()) if p['estado'] == 'vivo' and p.get('lugar') == LID and k != EU][-6:]
    E0 = novo(); arma(E0, 'meia', passo=2, soube=1); com = renda(E0)['meia']['com']; aj = [k for k in ajud if k != com][:2]
    for i in range(N):
        rs_ar = 0
        for ar in range(1, 6):
            E0['relogio']['semente'] = 1000 + i
            if PR._sorte(E0, f'cava|{EU}|{ar}').randrange(10) >= 0:
                rs = PR._sorte(E0, f'cava|{EU}|{ar}'); rs.randrange(10)
                if rs.randrange(100) < 15 + 5 * len(aj) + 5 * PR._mao_ofi(E0['gente'][EU], 'coleta'): vivos += 1; break
    confere(.55 <= vivos / N <= .85, f'dois ajudantes e 5 blocos tiram o mineiro em {100 * vivos / N:.0f} de 100')


def r7():
    print('R7 · o ouvido')
    E = novo(); arma(E, 'ouvido'); r = renda(E)['ouvido']; lid = E['gente'][r['com']]['lugar']
    calado(PR.c_assunto, E, EU, ['casa', lid], {}); passo_dias(E, 7)
    r = renda(E)['ouvido']; confere(r['vem'] or r.get('ultimo'), 'o fato vem pela estrada')
    confere(not any(x['falso'] for x in r.get('vem', [])), 'no passo 0 é sempre verdadeiro')
    n = 0
    for i in range(60):
        rs = random.Random(i)
        a = PR.fato(E, 'bem', f'{lid}|comida', rs)[0]; b = PR._troca(E, 'bem', f'{lid}|comida', rs); n += a != b
    confere(n == 60, 'o falso diz outro número, que se confere')
    R = renda(E); R['ouvido']['vem'] = [dict(d=0, t='x', falso=True)]; ap(E, poe(EU, 'marca.renda', R))
    tela = ' '.join(PR.ver(E, EU)) + ' '.join(t for _, t in PR.candidatas(E, EU))
    confere('falso' not in tela.lower() and '%' not in tela, 'a tela nunca diz qual é falso nem a chance')


def r8():
    print('R8 · os achados, quem vem à cadeira, a peça que fica')
    erros = []
    for k in TR.ACHADO:
        for o in ('devolve', 'guarda', 'usa'):
            E = novo(); arma(E, 'corvo'); dono = com_de(E, 'mercador')
            R = renda(E); R['corvo']['achados'] = [dict(k=k, dono=dono, d=1, prata=0)]; ap(E, poe(EU, 'marca.renda', R)); p0 = PRATA(E)
            try: t = calado(PR.c_achado, E, EU, ['1', o], {})
            except Exception as ex: erros.append((k, o, repr(ex))); continue
            if estado.valida(E) or PRATA(E) != p0: erros.append((k, o, 'torto'))
            if str(t).startswith('SAIU') and not (k == 'dente' and o == 'usa'): erros.append((k, o, t))
    confere(not erros, f'8 achados × devolver, guardar, usar {erros[:4]}')
    E = novo(); arma(E, 'cadeira'); vistos = set(); erros = []
    lid_ = renda(E)['cadeira']['onde']; c = PR._C(E, EU); r = c.R['cadeira']
    for i in range(40):
        r['ultimo'] = None; PR._vem(c, r, i); vistos.add(r['ultimo'])
    confere(not vistos & {'juizo', 'fregues'}, f'sem novelo na rua e sem encomendas, ninguém vem pedir o que não há ({sorted(vistos)})')
    E['mundo']['oculto'][f'novelo/{lid_}'] = dict(passo=1, dia=E['relogio']['dia']); ap(E, poe(EU, 'marca.encomendas', dict(prox=999)))
    vistos = set()
    for i in range(90):
        E['relogio']['dia'] += 0
        c = PR._C(E, EU); r = c.R['cadeira']; r['ultimo'] = None
        try: PR._vem(c, r, i); vistos.add(r['ultimo']); c.fecha('prova')
        except Exception as ex: erros.append(repr(ex)); break
    confere(not erros and len(vistos) == 6 and not estado.valida(E), f'os 6 que vêm à cadeira ({sorted(vistos)}) {erros[:2]}')
    fams = []
    for fam in TR.FICA:
        E = novo(); arma(E, 'fica', familia=fam); passo_dias(E, 7); fams.append(not estado.valida(E))
    confere(all(fams) and set(TR.FICA) == {'fundo', 'brasa', None}, 'a peça que fica vira a semana, e a tela só promete o que acontece (fundo, brasa, as outras)')
    E = novo(); ap(E, ['pessoa', EU, 'moedas', 'soma', 0]); t = calado(PR.c_deixa, E, EU, [P['espada']], {})
    confere(not str(t).startswith('SAIU') and E['itens']['itens'][P['espada']]['dono'] != EU and PR.fica_de(E, LID), f'`deixa ITEM`: {str(t)[:90]}')
    calado(PR.larga_k, E, EU, 'fica'); confere(E['itens']['itens'][P['espada']]['dono'] == EU and not estado.valida(E), 'larga: a peça volta')


def r12():
    print('R12 · o que o testador achou')
    E = novo(); arma(E, 'cadeira', passo=2, soube=1, sinal='a cadeira estava quente'); tela = ' '.join(PR.ver(E, EU)); confere('Zelo já não volta' in tela and 'pode agora' not in tela, 'no passo 2 a tela não oferece o zelo que se recusa')
    E = novo(); arma(E, 'ouvido', passo=2, soube=1); calado(PR._abre_quebra, E, EU, 'ouvido'); t = calado(PR.c_acaba, E, EU, ['ouvido', 'a'], {}); confere(str(t).startswith('SAIU') and 'ouvido' in renda(E), f'buscar quem está longe pede estar lá ({str(t)[:60]})')
    E = novo(); c = PR._C(E, EU); d0 = E['relogio']['dia'] * 1000 + E['relogio']['bloco']; PR._blocos(E, EU, 30, 'prova'); d1 = E['relogio']['dia'] * 1000 + E['relogio']['bloco']; confere(d1 - d0 > 1000, 'o custo em blocos é cobrado inteiro, mesmo com o corpo pedindo parada')
    confere(PR._g_(E, None, 'ele') == 'ele', 'sem pessoa, o molde fica')
    k = next(k for k, p in E['gente'].items() if p.get('sexo') == 'f' or __import__('gente')._dela(p)); confere(PR._g_(E, k, 'a letra dele tremeu') == 'a letra dela tremeu', 'de uma mulher, "dela"')


def r10():
    print('R10 · aceitar de verdade, o fogo, a parte, o mexe, o mundo')
    E = novo(); ap(E, poe(EU, 'marca.renda', dict(noites=list(range(1, 15)))))
    t = calado(PR.aceita, E, EU, 'pe_fogo'); confere('pe_fogo' in renda(E), f'pe_fogo pelas 14 noites: {str(t)[:60]}')
    ap(E, ['ferida', EU, 'abre', 'braços', False]); PR_ef = PR.bloco(E, EU, 'nada', 'cama'); ap(E, *PR_ef)
    confere(renda(E)['pe_fogo'].get('fogo') == E['relogio']['dia'], 'o fogo come o carvão na noite'); r0 = E['gente'][EU]['feridas'][0]['repouso']; passo_dias(E, 1)
    confere(E['gente'][EU]['feridas'][0]['repouso'] >= r0 + 1, 'a ferida ganha um dia de repouso')
    ap(E, ['pessoa', EU, 'cansaco', 'soma', 3]); E['itens'].setdefault('obras', {})['o_prova'] = dict(quem=EU); e = PR.bloco(E, EU, 'pesado', None); E['itens']['obras'].pop('o_prova'); confere(any(x[2:] == ['cansaco', 'soma', -2] for x in e), 'o primeiro bloco da obra não cansa')
    for K in ('bigorna_rua', 'corvo', 'banco'):
        E = novo()
        if K == 'bigorna_rua':
            f = com_de(E, 'ferreiro'); ap(E, poe(f, 'marca.oficina_propria', None))
        if K == 'banco':
            a = com_de(E, 'aprendiz'); ap(E, poe(a, 'idade', 16)) if a else None
            ap(E, ['pessoa', a, f'afeto.{EU}', 'soma', dict(a=60, r=0)]) if a else None
        t = calado(PR.aceita, E, EU, K); confere(K in renda(E) and not estado.valida(E), f'aceita {K}: {str(t)[:70]}')
    E = novo(); arma(E, 'parte'); v = PRATA(E); PR.revendida(E, P['adaga'], LID, 100)
    confere(renda(E)['parte']['deve'][LID] == 300, '3% de 100 ficam devidos (em centésimos)')
    PR.chega(E, EU); confere(renda(E)['parte']['deve'][LID] < 300 or E['lugares'][LID]['estoque'].get('prata', 0) < 100, 'recebe quando passa na loja'); confere(PRATA(E) == v, 'sem prata nova')
    it = E['itens']['itens'][P['adaga']]; R = renda(E); R['parte']['mao'] = 'aperto'; ap(E, poe(EU, 'marca.renda', R)); confere(PR.preco(100, E, LID, it) == 87.5, 'no aperto a loja paga 5 pontos a menos')
    E = novo(); d = [(k, PR.combinado_de(E, k)) for k in E['gente']]; tipos = {K for _, x in d for K in x}
    confere({'parte', 'ouvido', 'meia', 'fica'} <= tipos and PR.combinado_de(E, EU) == {}, f'a gente do mundo tem os mesmos ({sorted(tipos)})')
    alvo = next(k for k, x in d if 'parte' in x); ap(E, ['pessoa', alvo, 'lugar', 'poe', LID])
    for i in range(3):
        t = calado(PR.c_mexe, E, EU, [alvo], {'k': 'parte'}); E['relogio']['dia'] += 28
    confere('Quebrou' in str(t) and not estado.valida(E), 'mexe: no terceiro passo, quebra')
    a = calado(PR.c_mexe, E, EU, ['ninguem_x'], {}); b = calado(PR.c_mexe, E, EU, [next(k for k, p in E['gente'].items() if p.get('lugar') != LID)], {})
    confere(a == b, 'quem não há e quem não está dão a mesma frase')


def r11():
    print('R11 · junto com passivas.py: a oferta, a letra, a tela e o comando de verdade')
    import passivas as P
    E = novo(); ap(E, poe(EU, 'marca.renda', dict(noites=list(range(1, 15))))); calado(P.virada, E)
    ab = [(k, x) for k, x in caixa.abertos(E) if x.get('motivo') == 'um trato']
    confere(ab and 'Sono ao Pé do Fogo' in ab[0][1]['pede'], f"a virada oferece o trato na caixa: {ab[0][1]['pede'][:70] if ab else None}")
    if ab: calado(caixa.responde, E, ab[0][0], 'a'); passo_dias(E, 1); confere('pe_fogo' in renda(E), 'a letra a fecha o combinado')
    t = '\n'.join(P.ver_linhas(E, EU, EU))
    confere('Sono ao Pé do Fogo' in t and 'AS CINCO PORTAS' in t, '`ver` mostra o trato e as portas')
    estado.grava(E); t = calado(P.comando, ['puxa', 'pe_fogo', 'folga']); confere(renda(estado.carrega())['pe_fogo']['mao'] == 'folga', f'`passivas.py puxa` grava: {t}')
    calado(P.comando, ['larga', 'pe_fogo']); E = estado.carrega(); confere('pe_fogo' not in renda(E) and not estado.valida(E), '`passivas.py larga` de um combinado')
    for x in PR.COMANDOS:
        if x != 'larga_k' and x not in __import__('tabelas_palavras').PALAVRAS['passivas']: confere(False, f'verbo fora de tabelas_palavras: {x}')


def r13():
    print('R13 · onde ele está × todo comando: de fora, só o que não pede a presença dele')
    import passivas as P, regiao
    est_, longe = regiao.estradas(BASE, LID)[0]; C = P._todos_os_comandos(); erros = []; feitos = set(); n = 0
    alvo = next(k for k in PR._gente(BASE, LID, (EU,)) if PR.combinado_de(BASE, k))
    def cena(K, passo, quebra, regra=(), vida=(), **mais):
        E = novo()
        if K: arma(E, K, passo=passo, soube=1 if passo else None)
        p = E['gente'][EU]; p.setdefault('carga', {}).update({'comida': 20, 'metal:0': 5, 'madeira:0': 5, 'erva:2': 2, 'ferro-do-brejo:1': 1}); p['corpo'].update(sono=4, cansaco=4); m = P.pas(p)
        for x in regra: m['regra'][x] = dict(d=1)
        for x in vida: m['vida'][x] = dict(n=200, g=3, u=E['relogio']['dia'], z=0, d3=1)
        m.update(mais); p['marca']['passivas'] = m
        if K == 'corvo': p['marca']['renda']['corvo']['achados'] = [dict(k='anel', dono=com_de(E, 'mercador'), d=1, prata=0)]
        if quebra: calado(PR._abre_quebra, E, EU, K)
        return E
    casos = [(['puxa', K, 'folga'], (K, 0, 0), {}) for K in TR.RENDE] + [(['zela', K], (K, 1, 0), {}) for K in TR.RENDE] + [(['larga', K], (K, 0, 0), {}) for K in TR.RENDE] + [(['vira', TR.RENDE[K][1], 'sim=1'], (K, 0, 0), {}) for K in TR.RENDE]
    casos += [(['acaba', K, l], (K, 2, q), {}) for K in TR.RENDE for l in 'abc' for q in (0, 1)] + [(['achado', '1', o], ('corvo', 0, 0), {}) for o in ('devolve', 'guarda', 'usa')]
    casos += [(['deixa', PECA], (None, 0, 0), {}), (['assunto', 'casa', LID], ('ouvido', 0, 0), {}), (['mexe', alvo], (None, 0, 0), {}), (['repara', alvo], (None, 0, 0), {}), (['ver'], ('banco', 0, 0), {}), (['travesseiro', 'ferro-do-brejo:1'], (None, 0, 0), dict(regra=['sonho_ferro'])),
              (['aprende', 'sai_chuva'], (None, 0, 0), dict(feito={'sai_chuva': 1})), (['larga', 'lei_fogo'], (None, 0, 0), dict(regra=['lei_fogo'])), (['fia', 'comida', '1'], (None, 0, 0), dict(vida=['palavra_vale'])), (['corpo', 'fogo'], (None, 0, 0), dict(vida=['mao_brasa'])),
              (['perde', 'olho'], (None, 0, 0), dict(escolhe=dict(t='perda', L=['olho', 'voz', 'dedos'], d=1)))]
    livres = {('ver',), ('corpo', 'fogo'), ('perde', 'olho'), ('larga', 'lei_fogo')}      # o que é só do corpo e da cabeça dele
    for onde in ('casa', 'longe', 'estrada', 'cativo'):
        for c, (K, passo, q), k in casos:
            def poe_em():
                E = cena(K, passo, q, **k); p = E['gente'][EU]
                if onde == 'longe': p['lugar'] = longe
                if onde == 'estrada': p['marca']['viagem'] = dict(estrada=est_, sai=LID, para=longe, feitos=0, longe=3, com=[], fase='anda', desde=estado.agora(E))
                if onde == 'cativo': p['marca']['cativo'] = dict(onde=longe, de=None, ate=99)
                return E
            E = poe_em()
            p0 = PRATA(E); dele = {i for i, x in E['itens']['itens'].items() if x.get('dono') == EU}
            try: t = calado(C[c[0]], E, EU, [x for x in c[1:] if '=' not in x], dict(x.split('=') for x in c[1:] if '=' in x))
            except Exception as ex: erros.append((onde, c, repr(ex)[:120])); continue
            n += 1
            if str(t).startswith('SAIU'):
                if 'recusad' in t: erros.append((onde, c, t[:120]))
                continue
            feitos.add((onde, c[0]))
            if PRATA(E) != p0 or (onde != 'longe' and estado.valida(E) and not estado.valida(poe_em())): erros.append((onde, c, 'mundo torto', PRATA(E) - p0, estado.valida(E)[:1]))
            if onde in ('estrada', 'cativo') and tuple(c) not in livres and not (c[0] == 'acaba' and c[2] == 'c'): erros.append((onde, c, 'aceito de fora'))
            if onde != 'casa' and {i for i, x in E['itens']['itens'].items() if x.get('dono') == EU} - dele: erros.append((onde, c, 'a peça veio de longe para a mão dele'))
    confere(not erros and len({v for o, v in feitos if o == 'casa'}) >= 13, f'{n} comandos, em casa, noutra vila, na estrada e preso: nada se faz de onde não se pode, nada vem de longe {erros[:4]}')
    E = novo(); arma(E, 'cadeira', passo=2, soube=1); calado(PR._abre_quebra, E, EU, 'cadeira'); xid = renda(E)['cadeira']['quebrou']; p = E['gente'][EU]; p['lugar'] = longe
    calado(caixa.responde, E, xid, 'b'); PR.virada(E); L = [x[1] for x in renda(E).get('notas', [])]
    confere('cadeira' in renda(E) and any('de longe, só a saída c' in t for t in L), f'a letra respondida de longe não some calada: ele fica sabendo até quando pode ir ({L[-1:]})')
    E = novo(); arma(E, 'banco', passo=2, soube=E['relogio']['dia'] + 5); t = ' '.join(PR.ver(E, EU)); confere('Sinal: nenhum' in t and 'acaba banco' not in t, 'o segundo sinal que ainda vem pela estrada não muda a tela')
    E = novo(); arma(E, 'meia', passo=2, soube=1, sinal='uma escora estalou'); t = ' '.join(PR.ver(E, EU)); calado(PR.c_acaba, E, EU, ['meia', 'c'], {}); confere('sem perda' in t and E['itens']['itens'][PIC]['dono'] == EU, 'a tela diz as saídas antes, e "sem perda" é sem perda: a ferramenta volta')


def r9():
    print('R9 · o custo')
    E = novo(); arma(E, 'banco', 'meia', 'corvo'); passo_dias(E, 1); n = E['relogio']['eventos']; PR.virada(E); confere(E['relogio']['eventos'] == n, 'um dia parado não grava nada dos combinados')
    E = novo(); t = time.time(); [PR.virada(E) for _ in range(2000)]; confere((time.time() - t) / 2000 < .001, 'sem combinado, o dia não custa nada')
    E = novo(); E['mundo']['oculto'].pop(G.MARCO); confere(PR.combinado_de(E, EU) == {} and PR.nasce(E, EU) == [] and PR.bloco(E, EU, 'nada', 'cama') == [] and PR.chega(E, EU) == [], 'sem o marco, tudo calado')


OUTRA = next(x for x in BASE['lugares'] if x != LID and BASE['lugares'][x].get('pop'))
def varre(N=300):
    print(f'VARREDURA · {N} comandos sorteados')
    rs = random.Random(3); E = novo(); erros = []; ok = 0; recusa = 0
    arma(E, 'cadeira', 'corvo')
    pids = [k for k, p in E['gente'].items() if p.get('lugar') == LID][:8] + ['nao_ha', EU]; itensx = [P['espada'], P['adaga'], P['pic'], 'i9999']
    d0 = E['relogio']['dia']
    for i in range(N):
        cmd = rs.choice(sorted(PR.COMANDOS) + ['aceita'] * 4 + ['dias'] * 3)
        K = rs.choice(list(TR.RENDE) + ['nada'])
        pos = dict(puxa=[K, rs.choice(['folga', 'justo', 'aperto', 'x'])], zela=[K], acaba=[K, rs.choice('abcx')], vira=[rs.choice(list(TR.PORTA_LADOS) + ['x'])], ensina=[rs.choice(pids), rs.choice(['malho', 'mat/ferro-do-brejo', 'x'])],
                   deixa=[rs.choice(itensx)], assunto=[rs.choice(['pessoa', 'estrada', 'bem', 'casa', 'x']), rs.choice(pids + [LID, 'comida', 'x'])], achado=[rs.choice('1269'), rs.choice(['devolve', 'guarda', 'usa', 'x'])], mexe=[rs.choice(pids)], larga_k=[K]).get(cmd, [])
        if rs.random() < .05: pos = []
        op = {'sim': '1'} if rs.random() < .2 else {'mando': 'comida'} if rs.random() < .2 else {}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                if cmd == 'dias' and rs.random() < .25:      # a oficina se perde, e volta ou se ergue noutra vila
                    if E['gente'][EU]['marca'].get('oficina_propria'): __import__('quedas').tira_oficina(E, EU, rs.choice(('fogo', 'penhora')))
                    ap(E, poe(EU, 'marca.oficina_propria', rs.choice((LID, OUTRA, None))), poe(EU, 'marca.oficina_paga', E['relogio']['dia'] + 7))
                if cmd == 'dias': (lambda k: passo_dias(E, k, k == 1))(rs.choice((1, 7, 30)))
                elif cmd == 'aceita': PR.aceita(E, EU, K, op)
                elif cmd == 'larga_k': PR.larga_k(E, EU, pos[0] if pos else K)
                else: PR.COMANDOS[cmd](E, EU, pos, op)
            ok += 1
        except SystemExit as x:
            recusa += 1
            if 'recusado' in str(x): erros.append((cmd, pos, str(x)[:200]))
        except Exception as x:
            import traceback; erros.append((cmd, pos, repr(x), traceback.format_exc()[-500:])); break
        if i % 20 == 19:
            v = estado.valida(E) or [K for K, r in PR.ativos(renda(E)).items() if PR._sem_teto(E, EU, K, r) and r['d'] < E['relogio']['dia'] - 1]
            if v: erros.append((cmd, pos, v[:2])); break
            estado.grava(E); E = estado.carrega()
        if i % 25 == 0 and not renda(E).get('cadeira') and E['gente'][EU]['estado'] == 'vivo':
            ap(E, ['pessoa', EU, 'fome', 'soma', -E['gente'][EU]['corpo']['fome']]) if E['gente'][EU]['corpo']['fome'] else None
            K2 = rs.sample(list(TR.PORTA_LADOS), 3); R = renda(E)
            for porta in K2:
                K3 = R.get('portas', {}).get(porta) or rs.choice(TR.PORTA_LADOS[porta])
                if K3 not in R:
                    try: x = campos(E, K3)
                    except StopIteration: continue
                    if x.get('com', 1) is None and K3 in ('banco', 'parte', 'meia', 'bigorna_rua', 'fica'): continue
                    R[K3] = x; R.setdefault('portas', {})[porta] = K3
                    if K3 == 'fica' and E['itens']['itens'][P['espada']]['dono'] == EU: ap(E, ['item', P['espada'], 'dono', 'poe', x['com']])
                    if K3 == 'meia' and E['itens']['itens'][P['pic']]['dono'] == EU: ap(E, ['item', P['pic'], 'dono', 'poe', x['com']])
            ap(E, poe(EU, 'marca.renda', R))
    confere(not erros and not estado.valida(E), f'{ok} feitos, {recusa} recusas limpas, {E["relogio"]["dia"] - d0} dias' + (f': {erros[:3]}' if erros else ''))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['varre']: varre(int(a[1]) if len(a) > 1 else 300)
    else:
        for f in (r1, r3, r5, r6, r7, r8, r10, r11, r12, r13, r9, r4, r14, r15): 
            try: f()
            except Exception as ex:
                import traceback; traceback.print_exc(); confere(False, f'{f.__name__} estourou: {ex!r}')
        varre(110)
        E_ = dict(gente=dict(a=dict(nome='Águeda', povo=None), b=dict(nome='Nuno', povo=None)))      # (variedade)
        confere(PR._g_(E_, 'a', 'fazer dele sócio') == 'fazer dela sócia' and PR._g_(E_, 'b', 'fazer dele sócio') == 'fazer dele sócio', 'de uma mulher a tela diz sócia')
    print(f'{len(FALHAS)} falha(s) em {time.time() - T0:.0f}s'); [print('  ' + x) for x in FALHAS]; sys.exit(1 if FALHAS else 0)
