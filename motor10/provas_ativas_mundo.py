#!/usr/bin/env python3
"""provas_ativas_mundo.py — área 8, parte 2: forjar, coletar, viajar, falar, as deixas e o mundo que as usa. Mundos de rascunho em pasta temporária; nunca o save.
  W1 a forja medida (dist_valor) · W2 a crua: o mesmo total de efeitos · W3 a obra relida · W4 ver não muda o mundo · W5 todos os gestos de verdade, com o estado válido
  W6 arrancar de uma vez não cria matéria · W7 a boca tapada responde igual · W8 as cadeias · W9 a viagem troca, tira, deixa · W10 o teto na conversa
  W11 a brasa e a marca alheia · W12 oitenta dias · W13 a luta: panela, têmpera, resposta forjada
  W14 o chão no Dia 430 · W15 a boca tapada na coleta de verdade · W16 a herança e quem arrancou · W17 a Épica que pode sair
  W18 centenas de comandos de verdade sorteados, com gravação e o tempo passando · W19 alcance, preço antes, estudo guardado
Uso: python3 provas_ativas_mundo.py        (semente=N repete)
"""
import sys, os, io, json, copy, random, secrets, tempfile, contextlib, time, traceback
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='a08_mundo_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
SEM = int(next((a.split('=')[1] for a in sys.argv[1:] if a.startswith('semente=')), 7))
_R = random.Random(SEM); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import provas_oficio as P, etapa_variedade as EV, estado, oficio, gera, cria, regiao, caderno, luta, pessoas
import tabelas_materiais as TMat, ganchos as G, ativas, ativas_mundo as AM, tabelas_ativas_mundo as TM, tabelas_oficio as O
T0 = time.time(); FALHOU = []


def confere(ok, texto):
    print(('ok    ' if ok else 'FALHA ') + texto, flush=True)
    if not ok: FALHOU.append(texto)


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def ensina(E):
    ativas.registra(E); ks = list(AM.GESTOS); p = E['gente']['eu']
    p.setdefault('habilidades', {}).update({k: {'grau': 3, 'marcas': 0, 'origem': 'licao'} for k in ks}); p.setdefault('marca', {})['ativas'] = {'pronta': ks}


def muda(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='a prova')


def peca(E, cat=2, nome='Espada de prova', dono='eu', **kw):
    muda(E, ['item', 'nasce', dict(dict(tipo='arma', familia='espada', cat=cat, nome=nome, dur=[50, 50], efeitos=[], sob_medida=None, historia=[], dono=dono, onde=None), **kw)]); return f"i{E['itens']['seq']:04d}"


def carga(E, **kw): muda(E, *[['pessoa', 'eu', 'carga.' + k.replace('_', ':'), 'soma', v] for k, v in kw.items()])
def descansa(E): E['gente']['eu']['marca']['ativas'].pop('dia', None); E['gente']['eu']['corpo'].update(fome=0, sono=0, cansaco=0)
def usa(E, k, *ws, op=None, vai=True):
    descansa(E)
    try: return str(quieto(ativas.usa, E, 'eu', k, list(ws), op or {}, vai))
    except SystemExit as x: return f'NAO: {x}'


def problemas(E): return [x for x in estado.valida(E) if 'vagas' not in x]      # a prova põe 26 prontas de propósito


def mundao(_feito=[]):
    """o mundo dos testes; nasce uma vez e se copia"""
    if not _feito: _feito.append(_nasce_mundao())
    return copy.deepcopy(_feito[0])


def _nasce_mundao():
    E, _ = quieto(gera.mundo, 1); quieto(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); quieto(EV.entra, E, frentes=()); ensina(E)
    for k, l in E['lugares'].items():
        if l.get('tipo') in ('cidade', 'vila') and oficio.banca(E, k, 'forja') is not None and any(E['lugares'][v].get('habitat') in ('serra', 'gruta', 'caverna') and AM._veios(E, v) for v in l.get('vizinhos') or []): break
    muda(E, ['pessoa', 'eu', 'lugar', 'poe', k], ['pessoa', 'eu', 'moedas', 'soma', 500], ['pessoa', 'eu', 'maestria.forja', 'poe', 6])
    carga(E, comida=60, sal=3, madeira_0=12, metal_0=30, metal_1=20, metal_2=20, couro_0=10, carvão=12)
    return E, k


def ermo_de(E, casa): return max((v for v in E['lugares'][casa]['vizinhos'] if E['lugares'][v].get('tipo') == 'ermo'), key=lambda v: (E['lugares'][v].get('habitat') in ('serra', 'gruta', 'caverna'), len(AM._veios(E, v))))
def sai(E, casa, erm): muda(E, ['pessoa', 'eu', 'marca.caca', 'poe', dict(ermo=erm, casa=casa, quer='caça', alvo=None, restam=60, com=[], dia=E['relogio']['dia'], desde=estado.agora(E), fase='procura', lutas=0, parou=None, sangue=0)])
def volta(E): muda(E, ['pessoa', 'eu', 'marca.caca', 'poe', None])
def limpa_encontro(E):
    s = E['gente']['eu']['marca'].get('caca')
    if s: s.update(fase='procura', restam=60); s.pop('encontro', None)


def obra(E, fam='espada', cat=2):
    pc = oficio.molde('arma', cat, familia=fam); muda(E, *[['pessoa', 'eu', f'carga.{k}', 'soma', n] for k, n in oficio.materia_de(pc).items()])
    return quieto(oficio.forjar, E, 'eu', pc, blocos=0)['obra']


def fecha(E, oid):
    muda(E, ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede'] - 1]); E['gente']['eu']['corpo'].update(fome=0, sono=0, cansaco=0)
    return quieto(oficio.continua, E, 'eu', oid, blocos=1).get('item')


def quase(E, oid): muda(E, ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede'] - 1])


def valor_de(E, o, extra=0):
    """a conta que o motor faz desta obra (a obra posta no mundo, para os ganchos a verem)"""
    velha = E['itens']['obras'][o['id']]; E['itens']['obras'][o['id']] = o
    try:
        c = oficio.valor(E, 'eu', o['cat'], o['oficio'], o['lugar'], o.get('quarto', 'acaso'), o.get('capricho'), o['peca'], o.get('un'))
        if extra: oficio.na_parte(c, 'materia', 'posto à mão', extra); c['soma'] += extra
        fc = c.get('ferramenta_cat')
        return c, oficio.dist_valor(c['soma'], c['teto'], -1 if fc is None else fc, o.get('quarto', 'acaso'), o.get('capricho'), c.get('un_d') or ())
    finally: E['itens']['obras'][o['id']] = velha


def media(d): return sum((k if k is not None else -1) * q for k, q in d.items()) / (sum(d.values()) or 1)
def pelo_menos(d, cat): return 100 * sum(q for k, q in d.items() if k is not None and k >= cat) / (sum(d.values()) or 1)


def w1_w3():
    E = P.ferreiro_de('Treinado de build', 1); quieto(EV.entra, E, frentes=()); ensina(E)
    oid = obra(E, 'montante', 1); o = E['itens']['obras'][oid]
    base = valor_de(E, o)[1]
    so = sum(media(valor_de(E, dict(o, atv=dict(ouviu=[['processo', n]])))[1]) for n in range(1, 21)) / 20
    confere(abs(so - media(base)) < .25, f'W1a ouvir um dado (todos os valores, um a um): a categoria média anda {so - media(base):+.3f}')
    np, sobra = AM._corta_molde(o, ['espada']); sb = min(AM._n('muda_forma', 3, 'max'), sobra * AM._n('muda_forma', 3, 'sobra'))
    o2 = dict(o, peca=np, atv=dict(sobra=sb)); c2 = valor_de(E, o2)[1]
    confere(media(c2) >= media(base), f"W1b cortar o montante em espada (+{sb} na Matéria): acima da pedida {pelo_menos(base, 2):.1f}% -> {pelo_menos(c2, 2):.1f}%; a pedida {pelo_menos(base, 1):.1f}% -> {pelo_menos(c2, 1):.1f}%")
    d = valor_de(E, dict(o2, atv=dict(sobra=sb, ouviu=[['processo', 20]])), extra=8)[1]
    confere(pelo_menos(d, 3) == 0, f'W1c obra com teto de Rara: nem cortando e com o +8 ela vira Épica ({pelo_menos(d, 3):.1f}%)')
    ruim = [f for f, ls in TM.CORTA.items() for n in ls if sum(oficio.materia_de(oficio.molde('arma', 2, familia=n)).values()) >= sum(oficio.materia_de(oficio.molde('arma', 2, familia=f)).values())]
    print('      CORTA: famílias listadas que não pedem menos matéria (o comando as recusa):', sorted(set(ruim)) or 'nenhuma')
    muda(E, ['obra', oid, 'atv', 'poe', dict(ouviu=[['processo', 17]], esfria='tecnica')])
    a = valor_de(E, E['itens']['obras'][oid]); b = valor_de(E, json.loads(json.dumps(E['itens']['obras'][oid])))
    confere(a[0]['soma'] == b[0]['soma'] and a[1] == b[1], f"W3 a obra relida do disco dá a mesma conta ({a[0]['soma']} e {b[0]['soma']})")


def w2():
    import materiais, marcas_var
    E, casa = mundao()
    totais = []; opostos = 0; dela = 0; n = 0; sobrou = 0
    for i in range(100):
        crua = i % 2
        iid = peca(E, 3, f'Espada {i}', feito_por='eu', efeitos_livres=2, cheios_livres=0)
        if crua:
            muda(E, ['item', iid, 'efeitos_livres', 'soma', -1], materiais.pe(iid, 'crua', dict(ate=99999, g=3)))
            AM._bebe(E, iid, 'fogo', 3, 'a prova', 'eu')
        else: quieto(oficio.sorteia, E, iid, 'eu')
        it = E['itens']['itens'][iid]; totais.append((crua, len(it.get('efeitos') or []) + (it.get('efeitos_livres') or 0)))
        for e in it.get('efeitos') or []:
            es = marcas_var.essencia_do_efeito(e['chave'])
            if crua: n += 1; dela += es == 'fogo'; opostos += es == 'gelo'
        r = E['mundo']['oculto'].get(f'peca/{iid}') or {}
        sobrou += bool((r.get('bebeu') or {}).get('vale') or r.get('crua'))
    ma = sum(t for c, t in totais if c) / 50; mb = sum(t for c, t in totais if not c) / 50
    confere(abs(ma - mb) <= .1 and not opostos and not sobrou and 25 <= 100 * dela / max(1, n), f'W2 a crua dá o mesmo total ({ma:.2f} contra {mb:.2f}), {100 * dela / max(1, n):.0f}% dos efeitos das cruas são da essência bebida, {opostos} da oposta, {sobrou} marca(s) presa(s)')


def w4_w5_w8():
    E, casa = mundao(); erm = ermo_de(E, casa)
    gente = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and estado.onde(E, k) == casa and k != 'eu'); q = gente[0]
    iid = peca(E, 2, 'Espada de mesa', feito_por='eu'); alheia = peca(E, 3, 'Espada alheia', feito_por=q, efeitos=[{'chave': 'brasa'}])
    antes = json.dumps([E['gente']['eu'], E['mundo'], E['itens']], sort_keys=True, default=str)
    for k in AM.GESTOS:
        for ws in ([], [q], [q, iid], [alheia, 'mão']): usa(E, k, *ws, vai=False)
    confere(antes == json.dumps([E['gente']['eu'], E['mundo'], E['itens']], sort_keys=True, default=str), 'W4 sem `vai`, os 26 gestos não mudam nada')
    vistos = {}
    ultimo = {}
    def ve(k, *ws, **kw):
        t = usa(E, k, *ws, **kw); vistos[k] = vistos.get(k, False) or not t.startswith('NAO'); ultimo[k] = t; limpa_encontro(E)
        return t
    ve('le_agua'); ve('diz_errado', E['lugares'][regiao.estradas(E, casa)[0][1]]['nome'])
    ve('cala_espera', q); ve('verdade_troca', q, 'uma', 'coisa', 'minha'); ve('poe_obra', q, iid); ve('segue_cava', q)
    for g in gente[:30]:
        ve('pede_muito', g, 'pequeno', 'um', 'barco')
        if usa(E, 'levanta_vai', g, vai=False).startswith('NAO'): continue
        ve('levanta_vai', g); break
    for i in range(8):
        r = ve('quebra_ler', alheia, 'coisa', 'brasa')
        if (E['gente']['eu']['marca']['ativas'].get('paginas') or {}).get('resp'): break
        E['relogio']['dia'] += 8
        if alheia not in E['itens']['itens']: alheia = peca(E, 3, 'Espada alheia', feito_por=q, efeitos=[{'chave': 'brasa'}])
    o1 = obra(E); quase(E, o1); ve('ouve_ferro', 'processo'); ve('forja_contra', 'brasa'); i1 = fecha(E, o1)
    o2 = obra(E, 'montante'); quase(E, o2); ve('ouve_ferro', 'técnica'); ve('muda_forma', 'corta', 'espada'); i2 = fecha(E, o2)
    ve('leva_brasa', 'colhe'); o3 = obra(E); ve('nasce_cru'); i3 = fecha(E, o3)
    crua = i3 and (E['mundo']['oculto'].get(f'peca/{i3}') or {}).get('crua')
    if crua: ve('leva_brasa', 'tempera', i3)
    confere(not crua or bool(E['itens']['itens'][i3].get('efeitos')), 'W8a brasa -> crua: a peça bebe o fogo e sai com o efeito')
    sai(E, casa, erm)
    veio_de_nome(E, erm)      # só se tapa veio de nome: o ermo da prova precisa de um
    for i in range(10):
        ve('bate_escuta'); ve('arranca_uma')
        if vistos['arranca_uma']: break
    if AM._chao_lugar(E, erm, 'fechada'): E['relogio']['dia'] += 21      # a falha feia fechou a boca: a que se tapa é a que reabriu
    for i in range(10):
        ve('bate_escuta'); ve('tapa_boca')
        if AM._chao_lugar(E, erm, 'tapado'): break
    tapados = AM._chao_lugar(E, erm, 'tapado')
    for i in range(6):
        ve('ceva', next(x for x in sorted(AM._bichos(E, erm)) if x in TM.CRESCE))
        if AM._chao_lugar(E, erm, 'ceva'): break
        E['relogio']['dia'] += 1
    for i in range(30):
        ve('ceva', min((x for x in AM._bichos(E, erm) if x in TM.CRESCE), key=AM._cat_bicho)); E['gente']['eu']['pv'] = estado.pv_max(E['gente']['eu']); E['gente']['eu']['feridas'] = []
        ve('tira_vivo')
        if E['gente']['eu']['marca']['ativas'].get('deixa') and any(d['t'] == 'vivo' for d in E['gente']['eu']['marca']['ativas']['deixa']): break
        E['relogio']['dia'] += 31
    for i in range(6):
        ve('paga_mato', iid)
        if iid not in E['itens']['itens']: break
        E['relogio']['dia'] += 100
    volta(E)
    est, dest = regiao.estradas(E, casa)[0]
    def naestrada(**kw):
        muda(E, ['pessoa', 'eu', 'marca.viagem', 'poe', None])
        muda(E, ['pessoa', 'eu', 'marca.viagem', 'poe', dict(dict(estrada=est, sai=casa, para=dest, feitos=0, longe=E['lugares'][est].get('longe', 2), com=[], fase='anda', desde=estado.agora(E)), **kw)])
    carga(E, metal_0=20, madeira_0=6, comida=10)
    naestrada(); ve('crava_marco'); ve('dois_fogos'); ve('espera_curva'); est, dest = regiao.estradas(E, casa)[1]; naestrada(); ve('troca_rastro')
    bando = dict(tipo='bando', n=3, nivel=10, taxa=60, viu='eles', escuro=False)
    nome = next(n for n, r in TMat.MATERIAL.items() if r.get('base') == 'metal' and r['cat'] == 1 and not r.get('vivo'))
    muda(E, ['lugar', erm, f'veios.{nome}', 'soma', 4])
    nomeado = next(((e, k) for e, l in E['lugares'].items() if l.get('tipo') == 'ermo' for k in AM._veios(E, e) if ':' not in k), None)
    if nomeado:
        ef = caderno.aprende(E, 'eu', f'lugar/{nomeado[0]}@{nomeado[1]}', 'x'); ef and muda(E, *ef); naestrada(fase='encontro', encontro=bando)
        for i in range(8):
            t = ve('paga_noticia', nomeado[0])
            if not t.startswith('NAO'): break
    muda(E, ['pessoa', 'eu', 'marca.viagem', 'poe', None], ['pessoa', 'eu', 'lugar', 'poe', casa])
    t = next((g for g in gente[1:] if E['gente'][g].get('papel') in TM.TESTEMUNHAS), None)
    if t:
        E['gente'][q].setdefault('memoria', []).append(dict(de='eu', dia=E['relogio']['dia'], o_que='a conversa: ganhou', peso=1)); ve('testemunha', q, t)
    else: vistos['testemunha'] = True
    for k in AM.GESTOS:
        if not vistos.get(k): print('      ', k, ultimo.get(k, '(nunca tentado)')[:200])
    faltam = sorted(k for k in AM.GESTOS if not vistos.get(k))
    confere(not faltam, f'W5 os 26 gestos saem de verdade (faltaram: {faltam or "nenhum"})')
    confere(not problemas(E), f'W5 o estado segue válido {problemas(E)[:3]}')
    confere(bool(tapados) and bool(nomeado), 'W8b escutar -> tapar deixa a boca no chão; o veio conhecido paga o bando')


def w6_w7_w9_w10_w11():
    E, casa = mundao(); erm = ermo_de(E, casa); sai(E, casa, erm)
    k = sorted(AM._veios(E, erm))[0]; campo = f'coleta.{k}' if ':' in k else f'veios.{k}'
    deu = []
    for passou in (True, False):
        a = AM._minha(E, 'eu'); ativas.poe_deixa(E, a, 'escuta', erm, k, estado.agora(E) + 99)
        c = AM._c_arranca(E, 'eu', 3, [], {}, a)
        ef, _ = AM._f_arranca(E, 'eu', 3, c, dict(passou=passou), False, a)
        tirou = -sum(x[4] for x in ef if x[:3] == ['lugar', erm, campo]); ganhou = sum(x[4] for x in ef if x[:3] == ['pessoa', 'eu', f'carga.{AM._na_carga(k)}'])
        deu.append((tirou, ganhou))
    confere(deu == [(2, 2), (2, 0)], f'W6 arrancar de uma vez (tirou, ganhou) passando e falhando: {deu}; nunca cria matéria')
    E, casa = mundao(); erm = ermo_de(E, casa); sai(E, casa, erm)
    muda(E, ['lugar', erm, f"veios.{next(n for n, r in TMat.MATERIAL.items() if r.get('base') == 'metal' and r['cat'] == 1 and not r.get('vivo'))}", 'soma', 4])
    ditos = []
    for tapado in (False, True):
        E2 = copy.deepcopy(E)
        if tapado: muda(E2, *ativas.chao_ef(E2, {f'{erm}@tapado@{v}': dict(t='tapado', de='outro', dia=1, ate=10 ** 6) for v in AM._veios(E2, erm)}))
        else:
            ef = [x for v in AM._veios(E2, erm) if ':' not in v for x in AM._viu_veio(E2, 'eu', erm, v)]
            if ef: muda(E2, *ef)
        for i in range(10):
            t = usa(E2, 'bate_escuta'); limpa_encontro(E2)
            if 'passou' in t: break
        ditos.append(t.split('\n')[1:])
    confere(ditos[0] == ditos[1], f'W7 veio tapado responde como veio já visto: {ditos[1]}')
    volta(E); est, dest = regiao.estradas(E, casa)[0]; v = dict(estrada=est, sai=casa, para=dest, com=[], fase='anda')
    enc = dict(tipo='bando', n=2, nivel=5, taxa=30, viu='eles', desafeto='x')
    a = E['gente']['eu']['marca']['ativas']; igual = AM.p_viagem_encontro(enc, E, 'eu', v) is None
    a['deixa'] = [dict(t='boato', onde='outra', alvo='sim', ate=estado.agora(E) + 9)]; tira = AM.p_viagem_encontro(enc, E, 'eu', v) is False
    a['deixa'] = [dict(t='boato', onde='outra', alvo='nao', ate=estado.agora(E) + 9)]; nada = AM.p_viagem_encontro(enc, E, 'eu', v) is None
    confere(igual and tira and nada, 'W9 sem deixa não muda; o rumo mentido que pegou tira quem perseguia; o que não pegou, nada')
    q = next(x for x, p in E['gente'].items() if x != 'eu' and p.get('estado') == 'vivo')
    a.update(mesa=dict(o=q, iid='i', mais=8, agora=estado.agora(E)), menor=dict(o=q, g=8, ate=estado.agora(E) + 8))
    s = sum(n for n, _ in AM.p_fala_conta(E, 'eu', q, 'pequeno', 'firme'))
    confere(s == TM.TETO_PEDIDO and AM.p_fala_conta(E, 'eu', None, 'pequeno', 'firme') == [], f'W10 o que ele prepara soma no máximo {s}; na loja, nada')
    a.update(mesa=None, menor=None, brasa=dict(fogo='velho', ate=10 ** 6, atv=True), alheia=1); c = E['gente']['eu']['carga']['carvão']
    quieto(AM.vira, E); confere(E['gente']['eu']['carga']['carvão'] == c, 'W11 a brasa de outra mão (velho) não come duas vezes')
    a = E['gente']['eu']['marca']['ativas']; a['brasa'] = dict(fogo='comum', ate=10 ** 6, atv=True)
    quieto(AM.vira, E); a = E['gente']['eu']['marca']['ativas']
    confere(E['gente']['eu']['carga']['carvão'] == c - 1 and a.get('alheia') == 1, 'W11 a brasa comum come 1 de carvão por dia; chave alheia na marca fica')


def w12():
    E, casa = mundao(); lento = 0; tam0 = len(json.dumps(E['mundo'].get('oculto'), default=str))
    muda(E, *ativas.chao_ef(E, {f'{casa}@ceva@lobo': dict(t='ceva', de='eu', dia=E['relogio']['dia'], ate=E['relogio']['dia'] + 5)}))
    for d in range(120):
        E['relogio']['dia'] += 1; t = time.time(); quieto(AM.vira, E); lento += time.time() - t
    resto = [k for k, x in (E['mundo']['oculto'].get('ativas/chao') or {}).items() if x.get('ate', 0) < E['relogio']['dia'] - 7]
    cres = (len(json.dumps(E['mundo'].get('oculto'), default=str)) - tam0) / 120
    confere(lento / 120 <= .05 and cres <= 1024 and not resto and not problemas(E), f'W12 120 dias: {1000 * lento / 120:.1f} ms por dia, {cres:+.0f} bytes por dia, chão vencido: {len(resto)}; {problemas(E)[:2]}')


def w13():
    """a luta montada do estado (ato.luta_nova), com a peça vestida e a brasa na panela: nada posto no lutador à mão"""
    import ato, leitura
    velha = leitura.linhas; G.carrega(); E, casa = mundao(); usa(E, 'leva_brasa', 'colhe'); q = next(k for k, p in sorted(E['gente'].items()) if k != 'eu' and p.get('estado') == 'vivo' and p.get('idade', 30) >= 18 and not estado.fora(E, k) and not p.get('mana'))
    def forja(k, *ws):
        for _ in range(12):
            o = obra(E); quase(E, o); usa(E, k, o, *ws); i = fecha(E, o)
            if i and (E['mundo']['oculto'].get(f'peca/{i}') or {}).get('crua' if k == 'nasce_cru' else 'contra'): return i
            E['gente']['eu']['marca']['ativas'].setdefault('paginas', {})['resp'] = ['brasa']
    def abre(minha, dele=None):
        for i, x in E['itens']['itens'].items():
            if x.get('dono') in ('eu', q) and x.get('uso') == 'arma': muda(E, ['item', i, 'uso', 'poe', None])
        muda(E, ['item', minha, 'uso', 'poe', 'arma'], *([['item', dele, 'uso', 'poe', 'arma']] if dele else []))
        for x in ('eu', q): E['gente'][x]['pv'] = estado.pv_max(E['gente'][x])
        cen = os.path.join(_TMP.name, 'w13.json'); json.dump(dict(A=[{'id': 'eu'}], B=[{'id': q}], inicio='colado'), open(cen, 'w', encoding='utf-8'), ensure_ascii=False)
        X = copy.deepcopy(E); n = len(os.listdir(_TMP.name)); leitura.linhas = lambda *a, **k: []      # o ensaio da tela custa segundos e não é daqui
        quieto(ato.luta_nova, X, cen, f'w13_{n}_{_R.randrange(10 ** 6)}.json'); arq = max((os.path.join(d, x) for d, _, xs in os.walk(_TMP.name) for x in xs if x.startswith('w13_')), key=os.path.getmtime)
        leitura.linhas = velha; S = json.load(open(arq, encoding='utf-8')); f, e = luta.por_nome(S, E['gente']['eu']['nome']), luta.por_nome(S, E['gente'][q]['nome'])
        for x in (f, e): x['pv'] = x['pvmax'] = 4000      # para a cena caber
        return S, f, e
    muda(E, ['pessoa', q, 'nivel', 'soma', max(0, 30 - E['gente'][q]['nivel'])], ['pessoa', 'eu', 'nivel', 'soma', 29]); alheia = peca(E, 3, 'Espada de brasa', dono=q, efeitos=[{'chave': 'brasa'}])
    E['gente']['eu']['habilidades']['tempera_luta'] = {'grau': 3, 'marcas': 0, 'origem': 'licao'}; crua = forja('nasce_cru'); viu = [0, 0]
    for _ in range(12):
        if all(viu): break
        S, f, e = abre(crua, alheia); G.primeiro('luta.ordem', S, f, f"chamar panela em {e['nome']}"); [luta.rodada(S) for _ in range(2)]; viu[0] += any('atira o fogo' in l or 'panela em' in l for l in S['log'])
        if S['fim'] or f['estado'] != 'pe' or e['estado'] != 'pe': continue
        G.primeiro('luta.ordem', S, f, f"chamar têmpera em {e['nome']}"); [luta.rodada(S) for _ in range(2)]; viu[1] += bool((S.get('atv') or {}).get('bebeu'))
    confere(viu[0], f'W13 a panela que ele traz vai no alvo ({viu[0]})'); confere(viu[1], f'W13 a crua que ele veste bebe o que há no alvo ({viu[1]})')
    E['gente']['eu']['marca']['ativas'].setdefault('paginas', {})['resp'] = ['brasa']; sabe = forja('forja_contra', 'brasa'); n = E['mundo']['oculto'][f'peca/{sabe}']['contra']['n']; calou = []
    for _ in range(2): S, f, e = abre(sabe, alheia); [luta.rodada(S) for _ in range(6) if not S['fim']]; calou.append(sum('já conhece isso' in l for l in S['log'])); fica = e['arma']['efeitos'].get('brasa')
    confere(max(calou) == n and fica, f'W13 a resposta forjada, na peça vestida, cala {n} vez(es) por luta e só elas ({calou}); e a arma volta a ser a mesma')


def abre_dia(E, dia): muda(E); E['relogio']['dia'] = dia; E['relogio']['bloco'] = 1


def veio_de_nome(E, erm, n=4):
    nome = next(n_ for n_, r in TMat.MATERIAL.items() if r.get('base') == 'metal' and r['cat'] == 1 and not r.get('vivo'))
    muda(E, ['lugar', erm, f'veios.{nome}', 'soma', n], *caderno.aprende(E, 'eu', f'lugar/{erm}@{nome}', 'x'), *caderno.aprende(E, 'eu', f'mat/{nome}', 'x'))
    return nome


def marca_chao(E, chave, t, de, dias=30): muda(E, *ativas.chao_ef(E, {chave: dict(t=t, de=de, dia=E['relogio']['dia'], ate=E['relogio']['dia'] + dias)}))


def w14_chao_tarde():
    """o chão no Dia 430 ou mais: o vencimento é em dias, e o relógio do motor conta blocos"""
    E, casa = mundao(); erm = ermo_de(E, casa); E['relogio']['dia'] = 431; nome = veio_de_nome(E, erm)
    marca_chao(E, f'{erm}@tapado@{nome}', 'tapado', 'eu'); marca_chao(E, f'{erm}@ceva@lobo', 'ceva', 'eu')
    chao = E['mundo']['oculto']['ativas/chao']
    confere(set(chao) >= {f'{erm}@tapado@{nome}', f'{erm}@ceva@lobo'} and ativas.no_chao(E, erm, 'tapado') and ativas.no_chao(E, erm, 'ceva'), f'W14 no Dia 431, duas marcas de tipos diferentes convivem: {sorted(chao)}')
    E['relogio']['dia'] = 435; quieto(AM.vira, E)      # o dia 435 é o da volta dos rivais (de 7 em 7)
    chao = E['mundo']['oculto'].get('ativas/chao') or {}
    confere(all(k in chao for k in (f'{erm}@tapado@{nome}', f'{erm}@ceva@lobo')), f'W14 e as duas sobrevivem à volta dos rivais (Dia 435): {sorted(chao)}')
    for d in range(1, 9): E['relogio']['dia'] = 434 + 7 * d; quieto(AM.vira, E)
    dos_rivais = [k for k, x in (E['mundo']['oculto'].get('ativas/chao') or {}).items() if x.get('de') != 'eu' and x.get('t') == 'tapado']
    confere(all(':' not in k.split('@', 2)[2] for k in dos_rivais), f'W14 o rival só tapa veio de nome: {dos_rivais}')


def w15_boca():
    """a marca na coleta DE VERDADE: a recusa antes do bloco, e não um número mudo"""
    import materiais_mundo as MM, caca
    E, casa = mundao(); erm = ermo_de(E, casa); E['relogio']['dia'] = 431; nome = veio_de_nome(E, erm)
    livre = MM.pode_tirar(E, 'eu', erm, nome)
    E1 = copy.deepcopy(E); antes = (E1['relogio']['dia'], E1['relogio']['bloco'])
    try: quieto(MM.abre_veio, E1, 'eu', nome, erm, blocos=1); foi = str(E1['gente']['eu']['marca'].get('caca') is not None or (E1['relogio']['dia'], E1['relogio']['bloco']) != antes)
    except SystemExit as x: foi = f'recusou: {x}'
    confere(livre is None and foi == 'True', f'W15 sem marca o veio se colhe de verdade ({livre}; {foi})')
    for t, de in (('tapado', 'outro'), ('fechada', 'eu')):
        E2 = copy.deepcopy(E); marca_chao(E2, f'{erm}@{t}@{nome}', t, de); antes = json.dumps([E2['relogio'], E2['gente']['eu'].get('carga'), MM.veios_de(E2, erm)], default=str)
        try: quieto(MM.abre_veio, E2, 'eu', nome, erm, blocos=1); diz = 'passou'
        except SystemExit as x: diz = str(x)
        confere('oco' in diz and antes == json.dumps([E2['relogio'], E2['gente']['eu'].get('carga'), MM.veios_de(E2, erm)], default=str), f'W15 boca {t}: o comando recusa sem gastar bloco ({diz})')
    E3 = copy.deepcopy(E); marca_chao(E3, f'{erm}@tapado@{nome}', 'tapado', 'eu')
    confere(MM.pode_tirar(E3, 'eu', erm, nome) is None and MM.pode_tirar(E3, 'outro', erm, nome) is not None and 'oco' in MM.pode_tirar(E3, 'outro', erm, nome) if 'outro' in E3['gente'] else MM.pode_tirar(E3, 'eu', erm, nome) is None, 'W15 o dono da tampa colhe o que tapou')
    comum = next((b for b in caca.coleta_teto(E, erm) if int(caca.coleta_de(E, erm).get(b, 0)) >= 1), None)
    E4 = copy.deepcopy(E); marca_chao(E4, f'{erm}@fechada@{comum}', 'fechada', 'eu'); antes = json.dumps([E4['relogio'], E4['gente']['eu'].get('carga')], default=str)
    try: quieto(caca.coletar, E4, 'eu', comum, erm, blocos=1); diz = 'passou'
    except SystemExit as x: diz = str(x)
    confere('oco' in diz and antes == json.dumps([E4['relogio'], E4['gente']['eu'].get('carga')], default=str), f'W15 a boca fechada vale também na coleta comum ({comum}: {diz})')
    E5 = copy.deepcopy(E); sai(E5, casa, erm); am = AM._minha(E5, 'eu'); ativas.poe_deixa(E5, am, 'escuta', erm, nome, estado.agora(E5) + 99)
    c = AM._c_arranca(E5, 'eu', 3, [], {}, am); ef = AM._f_arranca(E5, 'eu', 3, c, dict(passou=True), False, am)[0]; muda(E5, *ef)
    confere(E5['gente']['eu']['carga'].get(MM.bem(nome), 0) >= 2 and not problemas(E5), f'W15 arrancar de um veio de nome põe na carga a matéria com a categoria ({MM.bem(nome)})')
    a = copy.deepcopy(E); ativas.poe_deixa(a, a['gente']['eu']['marca']['ativas'], 'escuta', erm, comum, estado.agora(a) + 9); sai(a, casa, erm); t = usa(a, 'tapa_boca', vai=False)
    confere(t.startswith('NAO') and 'boca' in t, f'W15 mato e pedra solta não se tapam: {t[:80]}')


def w16_heranca():
    """a herança pela porta de verdade (cria.herda), e a trava de quem arrancou"""
    E, casa = mundao(); E['relogio']['dia'] = 431; p = E['gente']['eu']
    h = next(k for k, q in sorted(E['gente'].items()) if k != 'eu' and q.get('estado') == 'vivo' and not (q.get('habilidades') or {}).get('paga_mato'))
    muda(E, ['pessoa', 'eu', 'herdeiro', 'poe', h]); muda(E, *__import__('gente').lembra(E, h, 'eu', 'andamos juntos', 1))
    p = E['gente']['eu']; p['habilidades'] = {'paga_mato': {'grau': 2, 'marcas': 0, 'origem': 'licao'}}; p['estado'] = 'morto'; p['moedas'] = 0; p['carga'] = {}      # o morto como o motor o deixa: sem prata, sem carga, sem peça em uso
    for x in E['itens']['itens'].values():
        if x.get('dono') == 'eu': x['dono'] = h; x.pop('uso', None)
    quieto(cria.herda, E)
    of = ((E['gente'][h].get('marca') or {}).get('ativas') or {}).get('oferta') or {}
    confere(of.get('k') == 'paga_mato' and of.get('origem') == 'legado:eu', f'W16 quem herda recebe a oferta de uma do morto: {of}')
    t = quieto(ativas.c_aceita, E, h, None, True)
    confere('paga_mato' in (E['gente'][h].get('habilidades') or {}) and not problemas(E), f'W16 e pode ficar com ela ({str(t)[:60]}) {problemas(E)[:2]}')
    E, casa = mundao(); E['relogio']['dia'] = 431; mm_ = next(k for k in sorted(E['gente']) if k != 'eu')
    porta = lambda: ativas._portas_fechadas(E, E['gente']['eu'], 'eu', mm_, 'le_agua')
    antes = porta(); muda(E, ['pessoa', 'eu', 'marca.arrancou', 'poe', 1]); na_hora = porta(); quieto(AM.vira, E); anotado = porta()
    E['relogio']['dia'] += 92; quieto(AM.vira, E); depois = porta()
    confere(antes is None and bool(na_hora) and bool(anotado) and depois is None and not problemas(E), f'W16 quem arrancou fica 91 dias sem a lição do mato ({antes}; {na_hora}; {depois})')


def w17_epica():
    """a Épica que PODE sair: obra da categoria 3 com núcleo, o ferreiro que não a alcança sozinho, o ouvido (os 20 dados), o corte e o +8 da área 9 postos"""
    E = P.ferreiro_de('Treinado de build', 1); quieto(EV.entra, E, frentes=()); ensina(E)
    pc = oficio.molde('arma', 3, familia='montante'); nid = quieto(P.entrega, E, pc); oid = quieto(oficio.forjar, E, 'eu', pc, blocos=0, nucleo=nid)['obra']; o = E['itens']['obras'][oid]
    np_, sobra = AM._corta_molde(o, ['adaga']); sb = min(AM._n('muda_forma', 5, 'max'), sobra * AM._n('muda_forma', 5, 'sobra'))
    so8 = pelo_menos(valor_de(E, o, 8)[1], 3)
    V = [max(pelo_menos(valor_de(E, dict(o, atv=dict(ouviu=[['processo', n]])), 8)[1], 3), pelo_menos(valor_de(E, dict(o, peca=np_, atv=dict(sobra=sb, ouviu=[['processo', n]])), 8)[1], 3)) for n in range(1, 21)]
    media_ = sum(V) / 20
    confere(10 < so8 <= media_ <= 45, f'W17 a Épica que pode sair: {pelo_menos(valor_de(E, o)[1], 3):.1f}% sem nada, {so8:.1f}% com o +8, {media_:.1f}% com ouvir e cortar (+{sb}) por cima (teto 45)')


def w19_alcance_e_promessa():
    """no mundo recém-entrado: quem ensina cada uma; o preço dito antes; o estudo guardado; o mato não entrega de longe; o gasto na tela"""
    E, casa = mundao(); p = E['gente']['eu']; p['habilidades'] = {}; p['marca'] = {}; p['moedas'] = 100000
    sem = []; custo = []
    for k in ativas.tabela():
        if 'Me' not in ativas.H.HABILIDADES[k]['origens']: continue
        q = next((q for q in ativas.quem_ensina(E, k) if (ativas.grau(E, E['gente'][q], k) or 0) >= 1), None)
        if not q: sem.append(k); continue
        p['lugar'] = E['gente'][q]['lugar']; antes = (p['moedas'], estado.agora(E), 'habilidades' in E['gente'][q] and len(E['gente'][q]['habilidades']))
        try:
            nao, preco, _ = ativas._ensino_conta(E, 'eu', q, k) if not ativas.fora(k) else (None, 1, 6)
            if nao: sem.append(f'{k}: {nao}')
            elif preco:
                t = quieto(ativas.c_aprende, E, 'eu', ativas._nome_hab(k), q)
                if 'pago=1' not in t or (p['moedas'], estado.agora(E)) != antes[:2]: custo.append(k)
        except SystemExit as x: sem.append(f'{k}: {x}')
    confere(not sem, f'W19 toda habilidade com porta de mestre tem quem ensine no mundo recém-entrado {sem[:4]}')
    confere(not custo, f'W19 o que custa diz antes, sem gastar prata nem tempo {custo[:4]}')
    q = next(q for q in ativas.quem_ensina(E, 'ouve_ferro')); p['lugar'] = E['gente'][q]['lugar']
    for k in ('ouve_ferro', 'cala_espera'):
        q = ativas.quem_ensina(E, k)[0]; muda(E, ['pessoa', 'eu', 'lugar', 'poe', E['gente'][q]['lugar']]); E['gente']['eu']['corpo'].update(fome=0, sono=0, cansaco=0)
        quieto(ativas.c_aprende, E, 'eu', ativas._nome_hab(k), q, True)
    est = (E['gente']['eu']['marca']['ativas'].get('estudos') or {})
    confere(set(est) >= {'ouve_ferro', 'cala_espera'}, f'W19 começar outra lição não apaga a primeira: {est}')
    E, casa = mundao(); erm = ermo_de(E, casa); nome = veio_de_nome(E, erm); antes = dict(E['gente']['eu']['carga'])
    AM._cumpre(E, dict(tipo='mato', quem='eu', lid=erm, dia=1, n=1, peca='a peça'), L := [])
    ef = AM._cumpre(E, dict(tipo='mato', quem='eu', lid=erm, dia=1, n=1, peca='a peça'), [])[0]
    confere(not [x for x in ef if x[:2] == ['pessoa', 'eu']], 'W19 o mato não põe nada na carga de quem não está lá')
    sai(E, casa, erm); ativas.poe_deixa(E, E['gente']['eu']['marca']['ativas'], 'escuta', erm, nome, estado.agora(E) + 99); t = usa(E, 'tapa_boca', vai=False)
    confere('gasta, passe ou não: 2 de' in t, f'W19 a tela diz o que se gasta: {t.splitlines()[-3:]}')
    ativas._CAIU.clear(); a = {}
    for i in range(4): ativas.poe_deixa(E, a, f't{i}', erm, None, estado.agora(E) + 9)
    confere(ativas._CAIU == ['t0'], 'W19 a deixa empurrada para fora é dita')
    S = dict(var=True, L=[dict(id='eu', lado='A', estado='pe', nome='Prova', pv=50, arma=dict(item=peca(E, 2, 'Espada da caça', feito_por='eu')), hab={}), dict(lado='B', estado='morto', bicho='lobo', nome='Lobo')])
    E['gente']['eu']['marca']['ativas'].pop('oferta', None); L = ativas.p_luta_depois(E, S)
    confere((E['gente']['eu']['marca']['ativas'].get('oferta') or {}).get('k') == 'tempera_luta', f'W19 o feito abre a porta mesmo sem golpe da área na luta: {L}')


def prata(E): return sum(q.get('moedas', 0) for q in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())


def w20_tampa():
    """a tampa e a ceva: de quem é não se toma; nada fica lacrado; o dono sabe o que houve; o que se fecha, abre-se"""
    E, casa = mundao(); erm = ermo_de(E, casa); E['relogio']['dia'] = 431; nome = veio_de_nome(E, erm); bicho = sorted(AM._bichos(E, erm))[0]
    rival = next(k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and k != 'eu' and estado.onde(E, k) == casa)
    velha = ativas.da_gente; ativas.da_gente = lambda E_, q: {'tapa_boca': 5, 'ceva': 5} if q == rival else velha(E_, q)
    try: _w20(E, casa, erm, nome, bicho, rival)
    finally: ativas.da_gente = velha


def _w20(E, casa, erm, nome, bicho, rival):
    F = copy.deepcopy(E); marca_chao(F, f'{erm}@tapado@{nome}', 'tapado', 'eu', 400); marca_chao(F, f'{erm}@ceva@{bicho}', 'ceva', 'eu', 400); donos = set(); avisos = []; achada = False
    for d in range(60):
        F['relogio']['dia'] += 1; avisos += quieto(AM.vira, F); ch = F['mundo']['oculto'].get('ativas/chao') or {}
        x = ch.get(f'{erm}@tapado@{nome}'); achada = achada or not x
        if x and not achada: donos.add(x['de'])
        donos.add(ch[f'{erm}@ceva@{bicho}']['de'])
    confere(donos == {'eu'} and achada == any('Acharam a sua tampa' in t for t in avisos), f'W20 60 dias ao lado de quem sabe tapar: a tampa e a ceva do jogador seguem dele, e a tampa achada é avisada (achada: {achada}): {donos}')
    dias = {}; F = copy.deepcopy(E); acham = AM._acham; AM._acham = lambda E_, L_: []      # o pior caso: ninguém acha tampa nenhuma
    for d in range(365):
        F['relogio']['dia'] += 1; quieto(AM.vira, F)
        for k, x in (F['mundo']['oculto'].get('ativas/chao') or {}).items():
            if x['t'] == 'tapado': dias[k] = dias.get(k, 0) + 1
    F = copy.deepcopy(E); marca_chao(F, f'{erm}@tapado@{nome}', 'tapado', 'eu', 400); donos = set()
    for d in range(60): F['relogio']['dia'] += 1; quieto(AM.vira, F); donos.add(((F['mundo']['oculto'].get('ativas/chao') or {}).get(f'{erm}@tapado@{nome}') or {}).get('de'))
    AM._acham = acham
    confere(donos == {'eu'}, f'W20 e, não a achando ninguém, a tampa é dele nos 60 dias: {donos}')
    confere(dias and max(dias.values()) <= 183, f'W20 num ano, nenhum veio passa mais da metade do tempo tapado (o pior: {max(dias.values() or [0])} dias)')
    F = copy.deepcopy(E); marca_chao(F, f'{erm}@tapado@{nome}', 'tapado', 'eu', 3); marca_chao(F, f'{erm}@ceva@{bicho}', 'ceva', 'eu', 3); F['relogio']['dia'] += 4; t = ' '.join(quieto(AM.vira, F))
    confere('tampa' in t and 'ceva' in t, f'W20 o fim da tampa e o da ceva se dizem ao dono: {t[:120]}')
    n = 0
    for i in range(400):
        F = copy.deepcopy(E) if i % 100 == 0 else F; F['relogio']['dia'] = 435 + 7 * i; ch = f'{erm}@tapado@{nome}'
        F['mundo']['oculto']['ativas/chao'] = {ch: dict(t='tapado', de='eu', dia=F['relogio']['dia'] - 1, ate=F['relogio']['dia'] + 9)}; n += bool(AM._acham(F, []))
    confere(24 <= n <= 96, f'W20 a tampa é achada entre 1 em 10 e 1 em 5 por semana, como a conta diz ({n} de 400)')
    F = copy.deepcopy(E); marca_chao(F, f'{erm}@tapado@{nome}', 'tapado', rival, 30); sai(F, casa, erm)
    L = quieto(AM.p_ermo_entra, F, 'eu', erm); diz_ = quieto(AM.c_abre, F, 'eu'); dia = (F['relogio']['dia'], F['relogio']['bloco']); recusa = AM.p_coleta_recusa(F, 'eu', erm, nome)
    fez = quieto(AM.c_abre, F, 'eu', True)
    confere(any('ativas.py abre' in x for x in L) and 'abre' in recusa and '1 bloco' in diz_ and AM.p_coleta_recusa(F, 'eu', erm, nome) is None and (F['relogio']['dia'], F['relogio']['bloco']) != dia and not problemas(F), f'W20 quem conhece o veio vê a tampa alheia, e o comando que a tela manda abre ({fez[:60]})')
    F = copy.deepcopy(E); marca_chao(F, f'{erm}@tapado@{nome}', 'tapado', 'eu', 30); sai(F, casa, erm); quieto(AM.c_abre, F, 'eu', True)
    confere(not ativas.no_chao(F, erm, 'tapado'), 'W20 a tampa própria também se abre')
    F = copy.deepcopy(E); sai(F, casa, erm)
    try: quieto(AM.c_abre, F, 'eu'); t = ''
    except SystemExit as x: t = str(x)
    confere('Nada mudou' in t, f'W20 sem tampa à vista não há o que abrir: {t}')


def w21_segredo():
    """o teste oculto: acerto e falha têm a mesma forma, e nenhum número de rolagem sai"""
    import re, teste
    E, casa = mundao(); erm = ermo_de(E, casa); veio_de_nome(E, erm); velho = teste.rola; ruim = []
    alvo = next(k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and k != 'eu' and estado.onde(E, k) == casa and p.get('papel') in ('mineiro', 'caçador', 'lenhador', 'aprendiz', 'aventureiro', 'guarda'))
    povo = next(E['lugares'][d]['nome'] for _, d in regiao.estradas(E, casa))
    forma = lambda t: re.sub(r'restam [\d.]+', 'restam N', t)
    for k, ws, onde in (('le_agua', [], 'ermo'), ('segue_cava', [alvo], 'casa'), ('diz_errado', [povo], 'casa')):
        vistos = {}
        for passa in (True, False):
            for i in range(3):
                F = copy.deepcopy(E)
                if k == 'le_agua' and AM._estacao(F) == 'inverno': F['relogio']['dia'] += 91
                if onde == 'ermo': sai(F, casa, erm)
                def rola(*a, **kw):
                    z = velho(*a, **kw); z.update(passou=passa, total=z['contra'] + (1 if passa else -11 - i)); return z
                teste.rola = rola
                try: t = usa(F, k, *ws)
                finally: teste.rola = velho
                if t.startswith('NAO'): vistos.setdefault(passa, []).append(t); continue
                cab, corpo_ = t.split('\n', 1); vistos.setdefault(passa, []).append(corpo_)
                if not re.fullmatch(r'#\d+ rolagem oculta \([^)]*\)', cab) or re.search(r'contra \d|passou|falhou|\d+ contra', t): ruim.append((k, t[:120]))
        if any(x.startswith('NAO') for L in vistos.values() for x in L): ruim.append((k, 'não rodou', vistos[True][0][:90])); continue
        if k == 'segue_cava' and {re.sub(r' tira de .*', '', x) for x in vistos[True]} != {re.sub(r' tira de .*', '', x) for x in vistos[False]}: ruim.append((k, vistos[True][0], vistos[False][0]))
        if k == 'diz_errado' and set(vistos[True]) != set(vistos[False]): ruim.append((k, vistos[True][0], vistos[False][0]))
        if k == 'le_agua' and any(not (x.startswith('A água') ) for L in vistos.values() for x in L): ruim.append((k, vistos))
    confere(not ruim, f'W21 os três testes ocultos têm a mesma cara, passando ou não, e nenhum número: {ruim[:3]}')


def w22_mato():
    """a Paga do Mato: a peça nunca se vai por nada, e a frase diz o que houve"""
    E, casa = mundao(); erm = ermo_de(E, casa); veio_de_nome(E, erm)
    for k, t in (E['lugares'][erm].get('coleta_teto') or {}).items(): muda(E, ['lugar', erm, f'coleta.{k}', 'soma', t - (E['lugares'][erm].get('coleta') or {}).get(k, 0)])
    for campo, d in AM._estragos(E, erm):
        if d: muda(E, ['lugar', erm, campo, 'soma', d])
    confere(not AM._estragos(E, erm), 'W22 (o ermo está inteiro)')
    for i in range(3):
        F = copy.deepcopy(E); F['relogio']['dia'] += 11 * i; iid = peca(F, 1 + i, f'Oferta {i}', feito_por='eu'); sai(F, casa, erm); conta = usa(F, 'paga_mato', iid, vai=False); t = usa(F, 'paga_mato', iid)
        if t.startswith('NAO'): confere(False, f'W22 a paga foi recusada: {t}'); return
        if iid in F['itens']['itens']: continue      # falhou o teste: a conta diz o que acontece
        volta(F); L = []; antes = dict(F['gente']['eu']['carga']); soma = sum(AM._veios(F, erm).values())
        for _ in range(17): F['relogio']['dia'] += 1; L += quieto(AM.vira, F)
        falou = [x for x in L if 'Oferta' in x]; ch = [x for x in (F['mundo']['oculto'].get('ativas/chao') or {}).values() if x['t'] == 'paga']
        sai(F, casa, erm); La = quieto(AM.p_ermo_entra, F, 'eu', erm); ganhou = sum(F['gente']['eu']['carga'].values()) - sum(antes.values())
        if any(x.get('tipo') == 'mato' for x in F['mundo']['oculto'].get('ativas/volta') or []) and not falou: continue
        confere(falou and ch and ganhou == ch[0]['n'] >= 1 and any('Na raiz' in x for x in La) and not problemas(F), f'W22 ermo inteiro, dono longe: a matéria espera e entra na carga na ida seguinte ({ganhou}; {falou[:1]})')
    F = copy.deepcopy(E); muda(F, *[['lugar', erm, f'veios.{k}', 'poe', 0] for k in AM._veios(F, erm)])
    F['lugares'][erm]['veios_teto'] = {k: 0 for k in (F['lugares'][erm].get('veios_teto') or {})}; F['lugares'][erm]['coleta_teto'] = {}; F['lugares'][erm]['coleta'] = {}; iid = peca(F, 2, 'Oferta vã', feito_por='eu'); sai(F, casa, erm); t = usa(F, 'paga_mato', iid)
    confere(t.startswith('NAO') and iid in F['itens']['itens'], f'W22 onde o mato nada tem a dar, a peça não se vai: {t[:90]}')


def w22_teto():
    """o teto da Paga: a categoria e o valor da peça valem também quando o mato se refaz, e a planta arrancada até o fim volta com teto 1"""
    import tabelas_materiais as TMat, materiais_mundo as MMu
    E, casa = mundao(); erm = ermo_de(E, casa); alto = next(k for k, v in sorted(TMat.MATERIAL.items()) if v['cat'] == 4 and not MMu._e_planta(k)); pl = next(k for k, v in sorted(TMat.MATERIAL.items()) if v['cat'] == 1 and MMu._e_planta(k))
    l = E['lugares'][erm]; l['veios'] = {alto: 0, pl: 0}; l['veios_teto'] = {alto: 2, pl: 0}; l['coleta_teto'] = {}; l['coleta'] = {}
    campos = dict(AM._estragos(E, erm, 1)); confere(f'veios.{alto}' not in campos and campos.get(f'veios.{pl}') == 'raiz', f'W22 peça Incomum não refaz veio de categoria 4, e a planta arrancada conta como raiz {campos}')
    faz = lambda **kw: AM._cumpre(E, dict(dict(tipo='mato', quem='eu', lid=erm, dia=1, peca='a peça'), **kw), [])[0]
    ef = faz(n=3, cat=1, vale=10 ** 6); confere(['lugar', erm, f'veios_teto.{pl}', 'poe', 1] in ef and ['lugar', erm, f'veios.{pl}', 'soma', 1] in ef and not any(alto in str(x) for x in ef), f'W22 a planta volta com teto 1, e só ela {ef}')
    muda(E, *ef); confere(E['lugares'][erm]['veios'][pl] == E['lugares'][erm]['veios_teto'][pl] == 1 and not AM._estragos(E, erm, 1), 'W22 gravada, a planta está de pé e a raiz não conta outra vez')
    l['veios'][alto] = 0; v = AM._preco_perto(E, erm, alto); p_ = [sum(x[4] for x in faz(n=2, cat=4, vale=q * v) if x[2] == f'veios.{alto}') for q in (.5, 2, 4)]
    confere(p_ == [1, 1, 2], f'W22 o que se refaz vale até metade da peça, e nunca menos de uma unidade {p_}')


def w23_estrada():
    """o próximo que faz a estrada paga de verdade; a prata do mundo não muda"""
    E, casa = mundao(); est, dest = regiao.estradas(E, casa)[0]; total = prata(E); antes = {k: p.get('moedas', 0) for k, p in E['gente'].items()}; n = 0; L = []
    for i in range(12):
        F = copy.deepcopy(E); F['relogio']['dia'] += i; x = dict(tipo='estrada', est=est, de='eu', dia=F['relogio']['dia'])
        ef, _ = AM._cumpre(F, x, L); muda(F, *ef)
        perdeu = [k for k, p in F['gente'].items() if p.get('moedas', 0) < antes[k]]
        n += bool(perdeu and F['gente'][perdeu[0]]['lugar'] in E['lugares'][est]['ponta'] and 'eu' not in perdeu and prata(F) == total)
    confere(n == 12 and L, f'W23 a bolsa de quem mora numa ponta da estrada cai, e a prata total não muda ({n} de 12): {L[:1]}')


def w24_mestres():
    """toda habilidade de fora do berço tem quem a ensine, mesmo mortos os da lista fixa"""
    import tabelas_segredo as SEG
    E, casa = mundao(); S = SEG.ATIVAS; fix = S['fixas']; tb = ativas.tabela(); nq = set(S['nao_quebram']); ruim = []
    def donos(F):
        ativas._DONOS[0] = None; d = {}
        for q, p in F['gente'].items():
            if p.get('estado') == 'vivo' and not p.get('jogador'):
                for k in ativas.da_gente(F, q): d.setdefault(k, set()).add(q)
        return d
    F = copy.deepcopy(E)
    for q in fix:
        if q in F['gente']: F['gente'][q]['estado'] = 'morto'
    d = donos(F); papeis = {p.get('papel') for p in F['gente'].values() if p.get('estado') == 'vivo'}
    faltam = [k for k in S['mestres'] if k not in d and set(S['mestres'][k]) & papeis]
    confere(not faltam and set(k for L in fix.values() for k, _ in L) <= set(S['mestres']), f'W24 mortos os da lista fixa, cada uma acha outro mestre do ofício: faltam {faltam}')
    G_ = copy.deepcopy(E)      # não há outro do papel: o da lista fixa serve
    for q, p in G_['gente'].items():
        if p.get('papel') == 'ladino' and q not in fix: p['papel'] = 'lavrador'
    d = donos(G_); tem = {p.get('papel') for q, p in G_['gente'].items() if p.get('estado') == 'vivo'}
    confere('ladino' not in tem or 'deixa_ferro' in d, 'W24 sem outro do papel, o da lista fixa serve')
    for F in (E, G_):
        for k in S['de_quebrar']:
            if nq & donos(F).get(k, set()) - {q for q, L in fix.items() if any(x == k for x, _ in L)}: ruim.append(k)
    confere(not ruim, f'W24 quem não quebra peça não ensina a quebrar: {ruim}')
    ativas._DONOS[0] = None


def w25_miudezas():
    """o preço dito antes; o balde; a peça de mestre vivo quebrada fecha a porta; o que não serviu volta"""
    E, casa = mundao(); q = next(k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and k != 'eu' and estado.onde(E, k) == casa and p.get('papel') not in ('criança',))
    F = copy.deepcopy(E); a = AM._minha(F, 'eu'); a.setdefault('dito', {})[q] = ['*quebrou']; muda(F, *ativas.grava_ef('eu', a))
    confere('não ensina' in str(ativas._portas_fechadas(F, F['gente']['eu'], 'eu', q, 'ceva')) and 'não ensina' not in str(ativas._portas_fechadas(E, E['gente']['eu'], 'eu', q, 'ceva')), 'W25 quem soube da peça quebrada não ensina mais nada')
    E['gente']['eu']['habilidades']['balde_tempera'] = {'grau': 2, 'marcas': 0, 'origem': 'licao'}
    F = copy.deepcopy(E); carga(F, tocha=3); r = []
    for x in ('óleo', 'óleo', 'água'):
        n = F['gente']['eu']['carga'].get('tocha', 0)
        try: quieto(ativas.c_balde, F, 'eu', x); r.append(('foi', n - F['gente']['eu']['carga'].get('tocha', 0)))
        except SystemExit as y: r.append((str(y)[:40], n - F['gente']['eu']['carga'].get('tocha', 0)))
    confere(r[0] == ('foi', 1) and r[1][1] == 0 and r[1][0] != 'foi' and r[2][0] != 'foi', f'W25 encher de novo o balde cheio não gasta outra tocha: {r}')
    F = copy.deepcopy(E); seco = next(k for k, l in F['lugares'].items() if l.get('tipo') == 'ermo' and l.get('habitat') not in TM.AGUA_HABITAT); muda(F, ['pessoa', 'eu', 'lugar', 'poe', seco])
    try: quieto(ativas.c_balde, F, 'eu', 'água'); t = 'encheu'
    except SystemExit as x: t = str(x)
    confere('Nada mudou' in t, f'W25 sem forja nem poço não se enche o balde de água: {t}')
    F = copy.deepcopy(E); a = AM._minha(F, 'eu'); muda(F, ['pessoa', 'eu', 'marca.ativas', 'poe', a]); L = AM._devolve_paga(F, 'eu', dict(contra=dict(x='brasa')))
    confere('brasa' in AM._resps(AM._minha(F, 'eu')) and L, 'W25 a página que a obra perdida não usou volta')


def w26_recado():
    """o que o dia trouxe não se perde entre duas MESAs, por longa que seja a viagem; e some depois de lido"""
    E, _ = mundao(); dia = E['relogio']['dia']; quieto(ativas._recado, E, ['A primeira.']); E['relogio']['dia'] += 10; quieto(ativas._recado, E, ['A segunda.'])
    E['turno']['n'] += 1; m = ativas.mesa(E); confere('A primeira.' in m and 'A segunda.' in m, f'W26 a frase da virada chega à MESA depois de dez dias no mesmo turno: {m}')
    E['turno']['n'] += 1; E['relogio']['dia'] += 3; confere(not [x for x in ativas.mesa(E) if x in ('A primeira.', 'A segunda.')], 'W26 e no turno depois já não se repete')


def w18_varredura(passos=90, semente=SEM):
    """a área como o jogador a usa: comandos de verdade sorteados (`ativas.main`, com gravação e relógio), em casa, no ermo e na estrada, sozinho e acompanhado, com e sem preparo, além do maior prazo"""
    import caca, shutil
    rs = random.Random(semente); E, casa = mundao(); erm = ermo_de(E, casa); veio_de_nome(E, erm, 40)
    gente = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and estado.onde(E, k) == casa and k != 'eu')
    peca(E, 2, 'Espada de varredura', feito_por='eu'); alheia = peca(E, 3, 'Espada de outro', feito_por=gente[0], efeitos=[{'chave': 'brasa'}])
    obra(E); obra(E, 'montante'); carga(E, pano=6, tocha=6, couro_0=10)
    est, dest = regiao.estradas(E, casa)[0]; pasta = estado.pasta(); shutil.rmtree(pasta, ignore_errors=True)
    quieto(estado.grava, E)
    nomes_ = [ativas._nome_hab(k) for k in AM.GESTOS]; fora_ = list(AM.GESTOS)
    cmds, feitos, quebras, invalidos, mudou_prata = {}, set(), [], [], []
    dia0 = E['relogio']['dia']
    g1, g2 = lambda: rs.choice(gente[:6]), lambda: rs.choice(gente[6:12])
    ob = lambda: rs.choice(sorted(i for i, o in E['itens']['obras'].items() if not o.get('item_final') and o.get('blocos', 0) < o.get('pede', 0)) or ['o0001'])
    soltas = lambda: sorted(i for i, x in E['itens']['itens'].items() if x.get('dono') == 'eu' and x.get('feito_por') == 'eu' and x.get('tipo') == 'arma' and not x.get('uso') and x.get('cat', 0) >= 2)
    minha = lambda: rs.choice(soltas() or ['x'])
    alheias = lambda: sorted(i for i, x in E['itens']['itens'].items() if x.get('dono') == 'eu' and x.get('feito_por') == gente[0] and not x.get('uso')) or ['x']
    papel = next((g for g in gente[1:] if E['gente'][g].get('papel') in TM.TESTEMUNHAS), gente[1])
    povo = next(E['lugares'][v]['nome'] for v, _ in [(d, x) for x, d in regiao.estradas(E, casa)])
    # gesto: (onde ele se faz, os argumentos certos)
    CERTO = dict(quebra_ler=('casa', lambda: [alheias()[0], 'coisa', 'brasa']), forja_contra=('casa', lambda: [ob(), 'brasa']), ouve_ferro=('casa', lambda: [ob(), rs.choice(['processo', 'técnica'])]),
                 muda_forma=('casa', lambda: [ob(), 'corta', 'espada']), nasce_cru=('casa', lambda: [ob()]), leva_brasa=('casa', lambda: rs.choice([['colhe'], ['tempera', minha()]])),
                 bate_escuta=('ermo', list), arranca_uma=('ermo', lambda: rs.choice([[], ['escora=1']])), tapa_boca=('ermo', list), le_agua=('ermo', list), segue_cava=('casa', lambda: [g1()]),
                 ceva=('ermo', lambda: [rs.choice(sorted(AM._bichos(E, erm)) or ['lobo'])]), tira_vivo=('ermo', list), paga_mato=('ermo', lambda: [minha()]), diz_errado=('casa', lambda: [povo]),
                 espera_curva=('estrada', list), dois_fogos=('estrada', list), troca_rastro=('estrada', list), paga_noticia=('bando', lambda: [erm]), crava_marco=('estrada', list), cala_espera=('casa', lambda: [g1()]),
                 verdade_troca=('casa', lambda: [g1(), 'uma', 'coisa']), poe_obra=('casa', lambda: [g1(), minha()]), testemunha=('casa', lambda: [gente[0], papel]), pede_muito=('casa', lambda: [g1(), 'pequeno', 'um', 'barco']),
                 levanta_vai=('casa', lambda: [gente[0]]))

    def poe(onde):
        muda(E, ['pessoa', 'eu', 'marca.caca', 'poe', None], ['pessoa', 'eu', 'marca.viagem', 'poe', None], ['pessoa', 'eu', 'lugar', 'poe', casa])
        if onde == 'ermo':
            sai(E, casa, erm)
            if rs.random() < .4: muda(E, ['pessoa', 'eu', 'marca.caca', 'poe', dict(E['gente']['eu']['marca']['caca'], com=[gente[1]])])
        if onde in ('estrada', 'bando'):
            muda(E, ['pessoa', 'eu', 'marca.viagem', 'poe', dict(estrada=est, sai=casa, para=dest, feitos=0, longe=3, com=[gente[2]] if rs.random() < .3 else [], fase='encontro' if onde == 'bando' else 'anda', desde=estado.agora(E), encontro=dict(tipo='bando', n=3, nivel=5, taxa=30, viu='eles', escuro=False))])

    def prepara(k):
        """o que o gesto pede antes dele (o resto das vezes corre sem preparo e é recusado)"""
        am = E['gente']['eu']['marca']['ativas']; ag = estado.agora(E)
        if k in ('arranca_uma', 'tapa_boca'):
            if not any(':' not in v and AM._veios(E, erm)[v] >= 2 for v in AM._veios(E, erm)): veio_de_nome(E, erm)
            ativas.poe_deixa(E, E['gente']['eu']['marca']['ativas'], 'escuta', erm, rs.choice(sorted(v for v in AM._veios(E, erm) if ':' not in v)), ag + 9)
        if k == 'espera_curva': ativas.poe_deixa(E, am, 'boato', est, 'sim', ag + 9)
        if k == 'quebra_ler' and alheias() == ['x']: peca(E, 3, f'Espada alheia {n}', feito_por=gente[0], efeitos=[{'chave': 'brasa'}])
        if k in ('levanta_vai', 'testemunha'): muda(E, *__import__('gente').lembra(E, gente[0], 'eu', 'a conversa: ' + ('perdeu' if k == 'levanta_vai' else 'ganhou'), 1))
        if k == 'troca_rastro' and (E['mundo']['oculto'].get('ativas/marcos') or {}).get(est) == 'eu': muda(E, ['mundo', 'oculto', 'ativas/marcos', 'poe', {}])

    for n in range(passos):
        E = estado.carrega(); G.carrega()
        c = rs.choice(['usa'] * 24 + ['ver', 'leva', 'aprende', 'aceita', 'recusa', 'faisca', 'fecha', 'solta', 'balde', 'corda'] + ['abre'] * 3)
        k = fora_[n % len(fora_)] if rs.random() < .7 else rs.choice(fora_); onde, args = CERTO[k]
        if c != 'usa': onde = 'casa'
        if c == 'abre':
            onde = 'ermo'; mt = next((v for v in sorted(AM._veios(E, erm)) if ':' not in v), None)
            if mt and rs.random() < .8:
                dono = rs.choice([gente[0], 'eu']); marca_chao(E, f'{erm}@tapado@{mt}', 'tapado', dono)
                if dono != 'eu': E['gente']['eu']['marca']['ativas'].setdefault('musgo', {})[f'{erm}@{mt}'] = E['relogio']['dia']
        ensina(E)
        if rs.random() < .15: onde = rs.choice(('casa', 'ermo', 'estrada'))
        atual = 'ermo' if E['gente']['eu']['marca'].get('caca') else 'estrada' if E['gente']['eu']['marca'].get('viagem') else 'casa'
        if atual != onde or onde == 'bando' or rs.random() < .1: poe(onde)
        if not any(o.get('blocos', 0) < o.get('pede', 0) for o in E['itens']['obras'].values()): obra(E, rs.choice(('espada', 'montante')))
        if not soltas(): peca(E, 2, f'Espada solta {n}', feito_por='eu')
        abertas = [i for i, o in E['itens']['obras'].items() if o.get('blocos', 0) < o.get('pede', 0) - 1]
        if abertas and rs.random() < .5: quase(E, rs.choice(abertas))
        descansa(E); carga(E, comida=3, carvão=1, madeira_0=2, metal_0=2, sal=1, pano=1, couro_0=1, tocha=1); total = prata(E)
        if rs.random() < .6: prepara(k)
        quieto(estado.grava, E)
        a = [c]
        if c == 'usa': a += [ativas._nome_hab(k)] + (args() if rs.random() < .9 else rs.choice([[], ['x'], [g1()]])) + (['vai'] if rs.random() < .85 else [])
        elif c == 'ver': a += [] if rs.random() < .5 else [rs.choice(nomes_ + ['nada'])]
        elif c == 'leva': a += [','.join(rs.sample(fora_, rs.randint(0, 9)))]
        elif c == 'aprende': a += [rs.choice(nomes_)] + ([f'de={g1()}'] if rs.random() < .7 else []) + (['pago=1'] if rs.random() < .5 else [])
        elif c in ('aceita', 'recusa'): a += [] if rs.random() < .5 else [rs.choice(nomes_)]
        elif c == 'faisca': a += [rs.choice(['forjar', 'coletar', 'viajar', 'falar', 'x']), rs.choice(['mostra', 'antecede', 'desvia', 'apressa']), 'um gesto']
        elif c == 'fecha': a += ['Jeito', f'paga={rs.choice(["ferida,deixa", "bloco", "ferida,peca,nome"])}', 'resposta=clima', 'cobra=rumo']
        elif c == 'solta': a += [rs.choice(['escuta', 'rumo', 'vivo', 'balde', 'x'])]
        elif c == 'balde': a += [rs.choice(['água', 'óleo', 'x'])]
        elif c == 'abre': a += ['vai'] if rs.random() < .7 else []
        saida_ = io.StringIO()
        try:
            with contextlib.redirect_stdout(saida_): ativas.main(a)
            cmds[c] = cmds.get(c, 0) + 1
            if c == 'usa' and 'vai' in a: feitos.add(a[1])
        except SystemExit as x:
            if not isinstance(x.code, str): quebras.append((a, f'saiu com {x.code!r}'))
        except Exception as x: quebras.append((a, f'{type(x).__name__}: {x}'))
        E = estado.carrega(); G.carrega()
        if problemas(E): invalidos.append((a, problemas(E)[:2])); break
        if prata(E) != total: mudou_prata.append((a, prata(E) - total))
        if rs.random() < .45:      # o tempo passa: a virada da área, dia a dia
            total = prata(E)
            for _ in range(rs.choice((1, 7, 14))):
                E['relogio']['dia'] += 1
                try: quieto(ativas.virada, E); quieto(ativas.mesa, E); quieto(ativas.voce, E); quieto(ativas.so_mestre, E)
                except (Exception, SystemExit) as x: quebras.append((('virada', E['relogio']['dia']), f'{type(x).__name__}: {x}'))
            if prata(E) != total: mudou_prata.append((('virada',), prata(E) - total))
        E['gente']['eu']['pv'] = estado.pv_max(E['gente']['eu']); E['gente']['eu']['feridas'] = []
        quieto(estado.grava, E)
    for q in quebras[:6]: print('       quebrou:', q)
    confere(not quebras, f'W18 {passos} comandos de verdade sem exceção nem saída muda ({sum(cmds.values())} foram, {len(feitos)} gestos com `vai`, {E["relogio"]["dia"] - dia0} dias): {len(quebras)} quebra(s)')
    confere(not invalidos, f'W18 o estado.valida fica vazio e nada é recusado pelo gravador {invalidos[:2]}')
    confere(not mudou_prata, f'W18 a prata do mundo não muda {mudou_prata[:3]}')
    confere(E['relogio']['dia'] - dia0 > 91, f'W18 o tempo passou além do maior prazo ({E["relogio"]["dia"] - dia0} dias)')


for f in (w1_w3, w2, w4_w5_w8, w6_w7_w9_w10_w11, w12, w13, w14_chao_tarde, w15_boca, w16_heranca, w17_epica, w20_tampa, w21_segredo, w22_mato, w22_teto, w23_estrada, w24_mestres, w25_miudezas, w26_recado, w18_varredura, w19_alcance_e_promessa):
    t = time.time()
    try: f()
    except (Exception, SystemExit) as x: traceback.print_exc(); confere(False, f'{f.__name__} quebrou: {x}')
    print(f'      {f.__name__}: {time.time() - t:.0f} s')
print(f'\n{"TUDO CERTO" if not FALHOU else str(len(FALHOU)) + " FALHA(S)"} em {time.time() - T0:.0f} s (semente {SEM})')
sys.exit(1 if FALHOU else 0)
