#!/usr/bin/env python3
"""provas_passivas_matriz.py — a área 9 em matriz, pelo comando e com gravação, numa cópia do save em pasta temporária:
  M1 toda passiva × todo caminho por que se aprende (mestre com cada preço, cópia, feito, chá, o grau do corpo, o trato aceito de boca, pela carta, deixado ou herdado), até o último passo, com a passiva na pessoa e o preço cobrado;
  M2 todo verbo × cada desfecho que grava; nenhum texto cru do gravador na tela, nenhuma recusa dele engolida calada, estado.valida vazio;
  M3 todo efeito escrito em passivas.py e passivas_renda.py tem amostra aqui e é aceito pelo gravador (efeito novo sem amostra reprova).
Para montar um caso põe-se à mão (M1 a M3): o mestre, o lugar, o bolso, o corpo descansado e o passo do trato; a vaga aberta (arvore.cabe, para medir cada caminho); a ordem das ofertas nos tratos de boca; as noites e as semanas
de taverna; a conta do corpo já no limite; os sinais (PR._passo chamado direto); a quebra (PR._abre_quebra direto); a família da essência em `deixa` e o combinado do outro em `mexe` (funções trocadas); a perda da barganha
(`escolhe` posto) e o sócio da conta (socio=True). O M3 prova só que o gravador aceita a FORMA de uma amostra escrita aqui: o valor que o código monta se mede no M1, no M2 e em provas_passivas_renda.py.
M4 (o castigo não se encurta) sai da quebra montada. M5 é a vida solta: a oferta, o sinal e a quebra vêm da virada e da caixa; à mão só o corpo descansado, a prata da bolsa e a resposta `a` na caixa.
Uso: python3 provas_passivas_matriz.py"""
import ast, contextlib, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_matriz_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
_R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, ato, luta, itens, oficio, leitura, viagem, regiao, caderno, alma, mercado, etapa_variedade, ganchos as G, passivas as P, passivas_renda as PR, tabelas_passivas as TP, tabelas_passivas_renda as TR, tabelas_materiais as TM
leitura.linhas = lambda *a, **k: []; viagem._risco = lambda *a, **k: ''
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
__import__('arvore').cabe = lambda p, n: None      # a vaga tem prova própria: aqui se mede cada caminho

# o espião: toda recusa do gravador, mesmo a que alguém engole calada
RECUSAS = []; _aplica = estado.aplica
def _espia(E, tipo, ef, *a, **k):
    try: return _aplica(E, tipo, ef, *a, **k)
    except SystemExit as x:
        RECUSAS.append(f'{tipo}: {str(x.code)[:200]}'); raise
estado.aplica = _espia

FALHAS = []; CASOS = []; T0 = time.process_time()
CRUS = ('recusado, nada mudou', 'sem efeito: recusado', 'no item muda-se', 'Traceback', 'EXCEÇÃO', 'evento "')


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


SAIDAS = []


def cmd(*c):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): P.comando([str(x) for x in c])
        r = True, b.getvalue().strip()
    except SystemExit as e: r = False, str(e.code)
    except Exception:
        import traceback; r = False, 'EXCEÇÃO ' + traceback.format_exc()[-600:]
    SAIDAS.append((c, r[1])); return r


E = calado(estado.carrega); CRU = pickle.dumps(E)
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('passivas',))
EU = estado.eu(E); CASA = E['gente'][EU]['marca'].get('oficina_propria') or E['gente'][EU]['lugar']; V0 = set(estado.valida(E))
E['gente'][EU]['marca']['oficina_propria'] = CASA; E['gente'][EU]['lugar'] = CASA; estado.grava(E); BASE = pickle.dumps(estado.carrega())


class Nao(Exception): pass
def exige(ok, t):
    if not ok: raise Nao(t)


def caso(nome, fn):
    n0 = len(RECUSAS); s0 = len(SAIDAS); CASOS.append(nome); por = []
    try: fn()
    except Nao as x: por.append(str(x)[:260])
    except (Exception, SystemExit) as x:
        import traceback; por.append('EXCEÇÃO ' + (str(x) or traceback.format_exc())[-300:])
    if len(RECUSAS) > n0: por.append('o gravador recusou: ' + RECUSAS[n0][:240])
    cru = [(c, t) for c, t in SAIDAS[s0:] if any(m in t for m in CRUS)]
    if cru: por.append(f'texto cru na tela: {cru[0]}'[:260])
    if len(SAIDAS) > s0 or por:
        v = set(estado.valida(estado.carrega())) - V0
        if v: por.append(f'o mundo não vale: {sorted(v)[:2]}')
    if por: FALHAS.append(nome); print(f'  FALHA  {nome}: ' + ' | '.join(por)); sys.stdout.flush()


def le(b=None): E = pickle.loads(b or BASE); estado.da_etapa_registra(E); return E
def ap(E, *ef): _aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def guarda(E): estado.grava(E); return pickle.dumps(estado.carrega())
def ler(): return estado.carrega()
def dele(E): return E['gente'][EU]
def pas(E): return P.pas(dele(E))
def reg(E): return PR.renda(E, EU)
def sao(E): dele(E)['corpo'].update(fome=0, sono=0, cansaco=0); dele(E)['pv'] = estado.pv_max(dele(E))
def amanha(E): ap(E, ['relogio', estado.M.BLOCOS_DIA - E['relogio']['bloco']])
def peca(E, dono, *a, feito=EU, **k): it = itens.item(*a, **k); it.update(dono=dono, feito_por=feito); ap(E, ['item', 'nasce', it]); return f"i{E['itens']['seq']:04d}"
def rico(E, **bens):
    de = max((k for k, q in E['gente'].items() if q['estado'] == 'vivo' and k != EU), key=lambda k: E['gente'][k]['moedas']); ap(E, ['pessoa', de, 'moedas', 'soma', -250], ['pessoa', EU, 'moedas', 'soma', 250])
    for b, n in bens.items(): ap(E, ['pessoa', EU, 'carga.' + b.replace('_', ':'), 'soma', n])


def vizinhos(E, n=1): return PR._gente(E, CASA, (EU,))[:n] if n > 1 else PR._gente(E, CASA, (EU,))[0]


def mestre(E, K, papel=None):
    """à mão: um vivo de CASA com o papel, a mão e a regra"""
    T = TP.REGRA[K]['ganha'].get('mestre'); q = next(k for k in PR._gente(E, CASA, (EU,)) if (E['gente'][k].get('idade') or 30) >= 18); p = E['gente'][q]
    p['papel'] = papel or (T['papel'][0] if T else 'guarda')
    if T and T.get('mao'): p.setdefault('maestria', {})[T['mao'][0]] = T['mao'][1]
    m = P.pas(p); m['regra'] = {K: dict(d=1, de='prova')}; ap(E, P.poe_pas(q, m)); dele(E)['lugar'] = CASA
    return q


def torta(E, seed):
    """uma obra dele que saiu abaixo, pelo ofício"""
    for i in range(30):
        _R.seed(seed + i); calado(ap, E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in (('metal:2', 9), ('carvão', 9), ('couro:2', 3), ('madeira:2', 3))]); dele(E)['maestria']['forja'] = max(2, dele(E)['maestria'].get('forja', 0))
        calado(oficio.forjar, E, EU, itens.item('arma', 2, familia='machado'), blocos=0)
        for _ in range(6):
            for o in list(oficio.obras_de(E, EU)): sao(E); calado(oficio.continua, E, EU, o, 6)
            L = [k for k in pas(E).get('abaixo') or {} if E['itens']['itens'].get(k, {}).get('dono') == EU]
            if L: return L[0]
    raise Nao('não saiu obra abaixo para montar o caso')


# ================= M1: as regras pelo mestre =================
COM_MESTRE = [K for K, x in TP.REGRA.items() if x['ganha'].get('mestre')]


def _prepara_mestre(K):
    E = le(); sao(E); rico(E, comida=8)
    if K == 'erro_guardado': torta(E, 40); sao(E)
    q = mestre(E, K)
    if K == 'ferro_primeiro':
        i = peca(E, EU, 'armadura', 0, material='couro', feito=q)
        for k, x in E['itens']['itens'].items():
            if k != i and x.get('dono') == EU and x.get('uso') == 'veste': x['uso'] = None
        ap(E, ['item', i, 'uso', 'poe', 'veste'])
    return E, q


def _cobrado(K, E0, E, q):
    a, b = dele(E0), dele(E)
    if K in ('dor_depois', 'um_por_vez'): exige(len(b['feridas']) == len(a['feridas']) + 1, f'a ferida do preço não ficou ({len(a["feridas"])} para {len(b["feridas"])})')
    if K == 'lei_fogo': exige(b['carga'].get('comida', 0) <= a['carga'].get('comida', 0) - 2, 'a janta não saiu')
    if K == 'ferro_primeiro':
        L = {k: x.get('cat') or 0 for k, x in E0['itens']['itens'].items() if x.get('dono') == EU and x.get('tipo') in ('armadura', 'escudo') and x['dur'][0] > 0}
        q_ = [k for k in L if E['itens']['itens'][k]['dur'][0] == 0]; exige(len(q_) == 1 and L[q_[0]] == max(L.values()), f'não quebrou a melhor peça vestível: {q_}')
    if K == 'erro_guardado': exige(any(x.get('dono') == q and E0['itens']['itens'].get(k, {}).get('dono') == EU for k, x in E['itens']['itens'].items()), 'a pior peça não foi para o mestre')


def por_mestre(K, meio=None):
    def fn():
        E, q = _prepara_mestre(K); E0 = pickle.loads(guarda(E)); c = ('aprende', K, f'de={q}', 'blocos=1' if meio else 'blocos=2'); ok, t = cmd(*c)
        exige(ok, 'a primeira chamada: ' + t)
        if 'Nada começou' in t: ok, t = cmd(*c); exige(ok, t)
        if meio:      # o que ele ia pagar some no meio do treino
            E = ler(); ainda = pas(E).get('aprende'); exige(ainda and ainda['falta'] > 0, 'o treino já tinha acabado antes do meio do caso'); volta = meio(E, q); estado.grava(E)
        for _ in range(20):
            if K in pas(ler())['regra']: break
            E = ler(); sao(E); estado.grava(E); ok, t = cmd(*c)
            if meio and not ok: break
        if meio:
            exige(K not in pas(ler())['regra'], 'aprendeu sem pagar'); E = ler(); volta(E); estado.grava(E)
            for _ in range(8):
                if K in pas(ler())['regra']: break
                E = ler(); sao(E); estado.grava(E); ok, t = cmd(*c)
        E = ler(); exige(K in pas(E)['regra'] and P.tem(E, dele(E), K), f'não ficou na pessoa: {t[:160]}'); _cobrado(K, E0, E, q)
    return fn


def _sem_comida(E, q):
    n = dele(E)['carga'].pop('comida', 0)
    def volta(E): dele(E)['carga']['comida'] = n
    return volta
def _sem_veste(E, q):
    L = {k: x.get('uso') for k, x in E['itens']['itens'].items() if x.get('dono') == EU and x.get('tipo') in ('armadura', 'escudo')}
    for k in L: E['itens']['itens'][k].update(dono=None, uso=None, onde=CASA)
    def volta(E):
        for k, u in L.items(): E['itens']['itens'][k].update(dono=EU, uso=u); E['itens']['itens'][k].pop('onde', None)
    return volta
def _sem_torta(E, q):
    L = [k for k in pas(E).get('abaixo') or {} if E['itens']['itens'].get(k, {}).get('dono') == EU]
    for k in L: E['itens']['itens'][k]['dono'] = None; E['itens']['itens'][k]['onde'] = CASA
    def volta(E):
        for k in L: E['itens']['itens'][k]['dono'] = EU; E['itens']['itens'][k].pop('onde', None)
    return volta


def sem_com_que(K, tira):
    def fn():
        E, q = _prepara_mestre(K); tira(E, q); guarda(E); ok, t = cmd('aprende', K, f'de={q}', 'blocos=8')
        exige(not ok and 'Nada mudou' in t and 'o preço é' in t, f'devia recusar dizendo o preço: {t[:160]}'); exige(not pas(ler()).get('aprende'), 'gastou treino sem poder pagar')
    return fn


for K in COM_MESTRE: caso(f'mestre · {K}', por_mestre(K))
for K, tira in (('lei_fogo', _sem_comida), ('ferro_primeiro', _sem_veste), ('erro_guardado', _sem_torta)):
    caso(f'mestre sem com que pagar · {K}', sem_com_que(K, tira)); caso(f'mestre, o preço some no meio · {K}', por_mestre(K, tira))


# ================= M1: a cópia =================
def por_copia(K):
    def fn():
        E = le(); sao(E); q = mestre(E, K, papel='guarda'); guarda(E)
        for d in range(3):
            E = ler(); sao(E); amanha(E) if d else None; dele(E)['lugar'] = E['gente'][q]['lugar']; estado.grava(E); ok, t = cmd('repara', q); exige(ok, 'repara: ' + t)
        for _ in range(30):
            if K in pas(ler())['regra']: break
            E = ler(); sao(E); dele(E)['lugar'] = E['gente'][q]['lugar']; estado.grava(E); ok, t = cmd('copia', K, f'de={q}', 'blocos=4'); exige(ok, 'copia: ' + t)
        E = ler(); exige(K in pas(E)['regra'] and P.tem(E, dele(E), K), 'a cópia não deu a passiva')
    return fn


for K in TP.REGRA: caso(f'cópia · {K}', por_copia(K))


# ================= M1: o feito =================
_n = [0]
def briga(E, B, seed, A=(), ordem=None):
    _n[0] += 1; arq = os.path.join(_TMP.name, f'c{_n[0]}.json'); la = os.path.join(_TMP.name, f'l{_n[0]}.json')
    with open(arq, 'w') as f: json.dump(dict(A=[dict(id=EU)] + list(A), B=B), f)
    _R.seed(seed); luta.D = luta.Dados(seed); t0 = calado(ato.luta_nova, E, arq, la)
    exige(os.path.exists(la), str(t0)); S = json.load(open(la)); S['ordens'].update({next(f for f in S['L'] if f.get('id') == EU)['nome']: ordem} if ordem else {}); calado(luta.corre, S); calado(ato.luta_fecha, E, S, la)
duro = lambda n, nv: dict(nome=n, nivel=nv, molde='guerreiro', veste=dict(arma=['espada', 'Rara'], armadura=['malha', 'Rara']))


def aprende_o_feito(K, E):
    guarda(E); ok, t = cmd('aprende', K); E = ler(); exige(ok and K in pas(E)['regra'] and P.tem(E, dele(E), K), f'o feito não vira passiva: {t[:160]}'); exige(K not in pas(E)['feito'], 'o feito ficou pendurado depois de aprendido')


def por_luta(K, cena, n=80):
    def fn():
        for s in range(n):
            E = le(); sao(E); cena(E, 100 + s)
            if P._vivo(E, EU) and K in pas(E)['feito']:
                for _ in list(dele(E)['feridas']): ap(E, ['ferida', EU, 'sara', 0])
                sao(E); return aprende_o_feito(K, E)
        raise Nao(f'o feito não nasceu em {n} lutas')
    return fn


def _da_minha_obra(E, s):
    q = vizinhos(E); i = peca(E, q, 'arma', 1, familia='espada')
    for k, x in E['itens']['itens'].items():
        if x.get('dono') == q and x.get('uso') == 'arma': x['uso'] = None
    ap(E, ['item', i, 'uso', 'poe', 'arma']); E['gente'][q]['nivel'] = 30; briga(E, [dict(id=q)], s)


caso('feito · ferro_pai', por_luta('ferro_pai', _da_minha_obra))
caso('feito · barganha_chao', por_luta('barganha_chao', lambda E, s: briga(E, [duro('Um', 30), duro('Dois', 26)], s, A=[duro('Amigo', 28), duro('Outro', 24)]), 120))
caso('feito · ferro_primeiro', por_luta('ferro_primeiro', lambda E, s: briga(E, [duro('Um', 32), duro('Dois', 26)], s, A=[duro('Amigo', 28)])))
caso('feito · dor_depois', por_luta('dor_depois', lambda E, s: briga(E, [duro('Um', 14), duro('Dois', 12)], s, A=[duro('Amigo', 40), duro('Outro', 40)]), 120))


def feito_deixa_um():
    import caca
    E = le(); veios = []
    for l in [CASA] + sorted(E['lugares']):
        for e in E['lugares'][l].get('vizinhos') or [] if E['lugares'][l].get('pop') else []:
            veios += [(l, e, b) for b in sorted(E['lugares'].get(e, {}).get('coleta') or {}) if b in ('madeira:0', 'erva:0', 'metal:0') and (e, b) not in [(x[1], x[2]) for x in veios]]
        if len(veios) >= 3: break
    for casa, erm, bem in veios[:3]:
        for _ in range(12):
            if f'{erm}@{bem}' in (pas(E).get('veios_vivos') or []): break
            sao(E); dele(E)['lugar'] = casa; ap(E, ['lugar', erm, 'coleta.' + bem, 'soma', 2 - (E['lugares'][erm].get('coleta') or {}).get(bem, 0)]); t = calado(caca.coletar, E, EU, bem, erm, 1); dele(E)['marca'].pop('caca', None)
        exige(f'{erm}@{bem}' in (pas(E).get('veios_vivos') or []), f'colher não deixou o último de {bem}: {str(t)[-200:]}')
    exige('deixa_um' in pas(E)['feito'], 'três veios deixados não dão o feito'); sao(E); dele(E)['lugar'] = CASA; aprende_o_feito('deixa_um', E)


def estrada(E, chuva=True, seed=500):
    est, outro = next((e, o) for e, o in regiao.estradas(E, CASA) if not E['lugares'][e].get('fechada')); dele(E)['lugar'] = CASA; sao(E); E['relogio']['semente'] = seed
    ceu = estado.da_etapa('ceu'); velho = ceu.nome; ceu.nome = lambda *a: 'chuva' if chuva else 'limpo'
    try:
        calado(viagem.ir, E, EU, outro)
        for _ in range(8):
            v = dele(E)['marca'].get('viagem')
            if not isinstance(v, dict) or v['fase'] != 'anda': break
            sao(E); calado(viagem.segue, E, EU)
    finally: ceu.nome = velho


def feito_sai_chuva():
    E = le()
    for i in range(30):
        if 'sai_chuva' in pas(E)['feito']: break
        E['lugares'][CASA]['pop'] = E['lugares'][CASA].get('pop') or 1; estrada(E, True, 500 + i)
        v = dele(E)['marca'].get('viagem')
        if isinstance(v, dict): dele(E)['marca'].pop('viagem')
    exige('sai_chuva' in pas(E)['feito'], 'três viagens de chuva não dão o feito'); sao(E); aprende_o_feito('sai_chuva', E)


def feito_fiel():
    E = le(CRU); calado(etapa_variedade.entra, E, frentes=('alma', 'passivas')); dele(E)['marca']['oficina_propria'] = CASA
    nos = next(l for l in sorted(E['lugares'], key=lambda l: l != CASA) if E['lugares'][l].get('pop') and alma.novelos(E, l)); dele(E)['lugar'] = nos; calado(alma.m_novelo, E, EU, [nos, 'c', 'pagou do seu'], {}); calado(P.virada, E)
    exige('fiel_balanca' in pas(E)['feito'], 'o terceiro caminho não dá o feito'); aprende_o_feito('fiel_balanca', E)


def por_cha():
    E = le(); sao(E); q = mestre(E, 'sonho_ferro'); ap(E, ['pessoa', EU, 'carga.erva:2', 'soma', 2]); guarda(E); ok, t = cmd('repara', q); exige(ok, t)
    n = dele(ler())['carga']['erva:2']; ok, t = cmd('aprende', 'sonho_ferro'); E = ler(); exige(ok and P.tem(E, dele(E), 'sonho_ferro'), t); exige(dele(E)['carga'].get('erva:2', 0) == n - 1 and dele(E)['corpo']['cansaco'] >= 2, 'o chá não cobrou a erva e o enjoo')


caso('feito · deixa_um', feito_deixa_um); caso('feito · sai_chuva', feito_sai_chuva); caso('feito · fiel_balanca', feito_fiel); caso('chá · sonho_ferro', por_cha)


# ================= M1: o corpo (a virada sobe, seca e acorda) =================
def corpo(K, g):
    def fn():
        E = le(); sao(E); m = pas(E); T = TP.VIDA[K]; d = E['relogio']['dia']
        m['passado'] = d; m['vida'] = {K: dict(n=T['passos'][g - 1], g=g - 1, u=d, z=0, pronta=d - 40)}; ap(E, P.poe_pas(EU, m)); calado(P.virada, E); guarda(E); E = ler()
        exige(pas(E)['vida'][K]['g'] == g and P.tem(E, dele(E), K) == g, f'não subiu ao grau {g}: {pas(E)["vida"][K]}'); ok, t = cmd('ver'); exige(ok and T['nome'] in t, t[:100])
        if g == 3: ok, t = cmd('corpo', T['essencia']); exige(ok, 'corpo: ' + t)
    return fn


def seca_acorda(K):
    def fn():
        E = le(); sao(E); m = pas(E); T = TP.VIDA[K]; d = E['relogio']['dia']
        m['passado'] = d; m['vida'] = {K: dict(n=T['passos'][1], g=2, u=d - (T['seca'] or 0) - 1, z=0)}; ap(E, P.poe_pas(EU, m)); calado(P.virada, E)
        exige(pas(E)['vida'][K]['z'] == 1 and P.tem(E, dele(E), K) == 1, 'não dormiu'); m = pas(E); m['vida'][K].update(u=d, acorda=3); ap(E, P.poe_pas(EU, m)); calado(P.virada, E); guarda(E)
        exige(P.tem(ler(), dele(ler()), K) == 2, 'não acordou')
    return fn


for K in TP.VIDA:
    for g in (1, 2, 3): caso(f'corpo · {K} grau {g}', corpo(K, g))
    if TP.VIDA[K]['seca']: caso(f'corpo dorme e acorda · {K}', seca_acorda(K))


# ================= M1: os tratos =================
RENDE = [K for K in TR.RENDE if K != 'fica']
TRATO = {}


def monta(K):
    """o mundo com tudo o que o trato K pede (o bolso, as noites, a taverna, as obras na rua, quem queira)"""
    E = le(); sao(E); rico(E, comida=40, carvão=60, metal_0=20, madeira_0=9); d = E['relogio']['dia']; E['mundo']['oculto']['passivas/ordem'] = {k: d for k in TR.RENDE}
    R = reg(E); R['noites'] = list(range(d - 20, d)); R['tav'] = {CASA: [(d - 1) // 7 - i for i in range(4)]}; ap(E, PR._poe_renda(EU, R)); L = PR._gente(E, CASA, (EU,))
    if K == 'banco':
        a = L[1]; E['gente'][a].update(papel='aprendiz', idade=16); E['gente'][a]['lacos'] = {k: v for k, v in (E['gente'][a].get('lacos') or {}).items() if v != 'cônjuge'}
    if K == 'punho':
        fs = L[:2]; pg = [f'mat/{n}@arma' for n in sorted(TM.MATERIAL)[:2]]
        for x in pg: ap(E, *caderno.aprende(E, EU, x))
        dele(E).setdefault('maestria', {})['forja'] = max(2, dele(E)['maestria'].get('forja', 0))
        guarda(E)
        for q, x in zip(fs, pg): ok, t = cmd('ensina', q, x); exige(ok, 'ensina: ' + t); E = ler(); sao(E); estado.grava(E)
    if K == 'parte':
        E['gente'][L[0]]['papel'] = 'mercador'; dele(E)['fama'] = max(12, dele(E).get('fama') or 0)
        for q in L[1:4]: peca(E, q, 'arma', 0, familia='espada')
    if K == 'bigorna_rua':
        q = L[2]; E['gente'][q].update(papel='ferreiro'); E['gente'][q].setdefault('maestria', {})['forja'] = 2; E['gente'][q]['marca'] = {k: v for k, v in (E['gente'][q].get('marca') or {}).items() if k != 'oficina_propria'}
    if K == 'cadeira' and not any(E['gente'][k]['papel'] == 'taverneiro' for k in L): E['gente'][L[3]]['papel'] = 'taverneiro'
    if K == 'ouvido':
        q = next(k for k in sorted(E['gente']) if P._vivo(E, k) and E['gente'][k]['lugar'] != CASA and E['gente'][k].get('papel') in TR.PAPEL_OUVIDO and not E['gente'][k].get('jogador')); ap(E, ['pessoa', q, f'afeto.{EU}', 'soma', dict(a=40, r=0)])
    if K == 'meia':
        E['gente'][L[0]]['papel'] = 'lenhador'; erm = E['lugares'][CASA]['vizinhos'][0]; ap(E, ['lugar', erm, 'coleta.madeira:0', 'soma', 30 - (E['lugares'][erm].get('coleta') or {}).get('madeira:0', 0)]); peca(E, EU, 'ferramenta', 1, forma='serrote', oficio='forja'); peca(E, EU, 'ferramenta', 1, forma='serrote', oficio='forja')
    return E


def trato(K, mao='justo'):
    def fn():
        E = monta(K); guarda(E); ok, t = cmd('aceita', K, f'mao={mao}'); exige(ok, t); E = ler(); exige(isinstance(reg(E).get(K), dict) and reg(E)[K]['mao'] == mao and P.tem(E, dele(E), K), 'o trato não ficou na pessoa'); exige(reg(E)['portas'][TR.RENDE[K][1]] == K, 'a porta não virou')
        if K == 'cadeira': exige(dele(E)['moedas'] < dele(le())['moedas'] + 250, 'a rodada não saiu')
        TRATO.setdefault(K, guarda(E))
    return fn


def fica(fam):
    def fn():
        E = le(); sao(E); rico(E); L = PR._gente(E, CASA, (EU,)); E['gente'][L[0]]['papel'] = 'sacerdote'; i = peca(E, EU, 'arma', 3, familia='espada'); orig = PR._familia; PR._familia = lambda E_, i_: fam
        try:
            guarda(E); ok, t = cmd('deixa', i); exige(ok, t); E = ler(); exige(isinstance(reg(E).get('fica'), dict) and E['itens']['itens'][i]['dono'] != EU, 'a peça não ficou')
        finally: PR._familia = orig
        TRATO.setdefault('fica', guarda(E))
    return fn


for K in RENDE:
    for mao in ('justo', 'folga', 'aperto'): caso(f'trato de boca · {K} · {mao}', trato(K, mao))
for fam in (None, 'brasa', 'fundo'): caso(f'trato deixado · fica · {fam}', fica(fam))


def pela_carta(K):
    def fn():
        import caixa
        E = monta(K); d = E['relogio']['dia']; E['mundo']['oculto'].pop('passivas/ordem', None); L = PR._gente(E, CASA, (EU,))
        de = {'banco': L[1], 'bigorna_rua': L[2]}.get(K, L[0])
        if K == 'ouvido': de = next(k for k in sorted(E['gente']) if (E['gente'][k].get('afeto') or {}).get(EU) and E['gente'][k]['lugar'] != CASA and E['gente'][k].get('papel') in TR.PAPEL_OUVIDO)
        for _ in range(40):
            E['mundo']['caixa'] = {}; E['mundo']['oculto'].pop(__import__('fila')._chave(False), None)      # à mão: a caixa vazia e a fila de áreas sem ninguém na frente
            if P.oferta(E, K, de, 'um trato', 'o que custa', ''): break
            amanha(E); calado(P.virada, E); E['mundo']['oculto'].pop('passivas/ordem', None)
        exige(any(x.get('fim') is None and x['pede'].startswith(TP.NOMES[K]) for x in E['mundo']['caixa'].values()), 'a oferta não saiu: ' + str((E['mundo']['oculto'].get('passivas/ordem'), P.fechada(dele(E), K)))); xid = next(k for k, x in E['mundo']['caixa'].items() if x.get('fim') is None and x['pede'].startswith(TP.NOMES[K])); t = calado(caixa.responde, E, xid, 'a'); exige(not str(t).startswith('SAIU'), str(t))
        calado(P.virada, E); guarda(E); E = ler(); exige(isinstance(reg(E).get(K), dict) if K != 'fica' else True, 'a carta aceita não virou trato: ' + str([x[1] for x in reg(E).get('notas') or []][-1:]))
    return fn


for K in TR.RENDE: caso(f'trato pela carta · {K}', pela_carta(K))


def herdado(K):
    def fn():
        exige(K in TRATO, 'sem trato montado'); E = le(TRATO[K]); h = next(k for k in PR._gente(E, CASA, (EU,)) if k != reg(E)[K].get('com')); E['gente'][h]['marca'] = dict(E['gente'][h].get('marca') or {}, oficina_propria=CASA)
        ef = PR.heranca(E, EU, h, []); exige(ef, 'nada passou'); _espia(E, 'heranca', ef, texto='o que passa ao herdeiro'); guarda(E); exige(isinstance((ler()['gente'][h]['marca'].get('renda') or {}).get(K), dict), 'o herdeiro não recebeu')
    return fn


for K in TR.RENDE: caso(f'trato herdado · {K}', herdado(K))


# ================= M2: cada verbo dos tratos × cada desfecho =================
def onde_resolve(E, K, letra):
    r = reg(E)[K]; lid = r['onde']
    if K == 'ouvido': lid = E['gente'][r['com']]['lugar'] if letra == 'a' else CASA
    if K == 'punho': lid = E['gente'][next(k for k in reg(E)['quem'])]['lugar']
    if K == 'meia': lid = r['casa']
    if K not in ('ouvido', 'punho', 'meia') and lid not in E['lugares']: lid = CASA
    dele(E)['lugar'] = lid


def passos(K, n, quebra=False, sabe=True):
    E = le(TRATO[K]); sao(E); R = reg(E)
    for _ in range(n):
        PR._passo(E, EU, R, K, R[K]); R[K]['soube'] = E['relogio']['dia'] if sabe else E['relogio']['dia'] + 3
    ap(E, PR._poe_renda(EU, R))
    if quebra: calado(PR._abre_quebra, E, EU, K)
    return E


def saida(K, letra, quebrou):
    def fn():
        exige(K in TRATO, 'sem trato montado'); E = passos(K, 2, quebrou); onde_resolve(E, K, letra); guarda(E)
        ok, t = cmd('acaba', K, letra)
        de_pe = K == 'meia' and not quebrou and letra != 'c'
        if de_pe: exige(not ok and 'de pé' in t, t); return
        exige(ok, t)
        if K == 'meia' and letra == 'a':
            for _ in range(7):
                if not reg(ler()).get('meia', {}).get('quebrou'): break
                E = ler(); sao(E); estado.grava(E); ok, t = cmd('acaba', 'meia', 'a'); exige(ok, t)
        r = reg(ler()).get(K); exige(r is None or not r.get('quebrou') and r['passo'] < 2, f'a quebra ficou aberta: {r}'); ok, t = cmd('ver'); exige(ok, t)
    return fn


for K in TR.RENDE:
    for letra in 'abc':
        for q in (False, True): caso(f'acaba {K} {letra}' + (' quebrado' if q else ' antes de quebrar'), saida(K, letra, q))


def verbos(K):
    def larga():
        E = le(TRATO[K]); sao(E); onde_resolve(E, K, 'c'); guarda(E); ok, t = cmd('larga', K); exige(ok, t); exige(K not in reg(ler()), 'não largou')
    def puxa():
        E = le(TRATO[K]); sao(E); guarda(E)
        for mao in ('folga', 'aperto', 'justo'):
            ok, t = cmd('puxa', K, mao, *(['guarda=sim'] if K == 'banco' else [f'casa={vizinhos(ler())}'] if K == 'corvo' else [])); exige(ok, t)
    def zela(passo, sabe):
        def fn():
            E = passos(K, passo, sabe=sabe) if passo else le(TRATO[K]); sao(E); onde_resolve(E, K, 'c'); rico(E, comida=5, madeira_0=3, metal_0=3)
            if K == 'ouvido': dele(E)['lugar'] = E['gente'][reg(E)[K]['com']]['lugar']
            guarda(E); ok, t = cmd('zela', K); exige(ok, t)
        return fn
    def semana():
        E = le(TRATO[K]); E['gente'][EU]['lugar'] = CASA
        for i in range(21):
            sao(E); amanha(E); calado(P.virada, E)
            exige(not [x for x in E['turno'].get('notas') or [] if 'não se fez' in x], str(E['turno'].get('notas'))[-200:])
        guarda(E); ok, t = cmd('ver'); exige(ok, t)
    def vira():
        E = le(TRATO[K]); sao(E); onde_resolve(E, K, 'c'); guarda(E); ok, t = cmd('vira', TR.RENDE[K][1]); exige(ok, t); ok, t = cmd('vira', TR.RENDE[K][1], 'sim=1'); exige(ok, t); exige(K not in reg(ler()), 'não virou')
    def prazo():
        import caixa
        E = passos(K, 2, True); E['relogio']['dia'] += 9; calado(caixa.virada, E); calado(P.virada, E); exige(not [x for x in E['turno'].get('notas') or [] if 'não se fez' in x], str(E['turno'].get('notas'))[-200:]); guarda(E)
        r = reg(ler()).get(K); exige(r is None or not r.get('quebrou'), 'quem cala não ficou com a c')
    def carta():
        import caixa
        E = passos(K, 2, True); xid = reg(E)[K].get('quebrou'); exige(isinstance(xid, str), 'a quebra não abriu caixa'); onde_resolve(E, K, 'b'); calado(caixa.responde, E, xid, 'b'); calado(P.virada, E)
        exige(not [x for x in E['turno'].get('notas') or [] if 'não se fez' in x], str(E['turno'].get('notas'))[-200:]); guarda(E); ok, t = cmd('ver'); exige(ok, t)
    for n, f in (('larga', larga), ('puxa', puxa), ('zela', zela(0, True)), ('zela com o primeiro sinal', zela(1, True)), ('zela com o segundo a caminho', zela(2, False)), ('três semanas', semana), ('vira', vira), ('quebra, prazo vencido', prazo), ('quebra, respondida na caixa', carta)):
        caso(f'{n} · {K}', f)


for K in TR.RENDE:
    if K in TRATO: verbos(K)
    else: caso(f'verbos · {K}', lambda: exige(False, 'sem trato montado'))


def banco_licoes():
    E = le(TRATO['banco']); sao(E); dele(E)['lugar'] = CASA; a = reg(E)['banco']['com']; pg = f'mat/{sorted(TM.MATERIAL)[0]}@arma'; ap(E, *caderno.aprende(E, EU, pg)); guarda(E)
    for x in ('malho', pg):
        E = ler(); sao(E); dele(E)['lugar'] = CASA; estado.grava(E); ok, t = cmd('ensina', a, x); exige(ok, t)
    E = ler(); sao(E); dele(E)['lugar'] = CASA; dele(E)['carga']['metal:0'] = 9; estado.grava(E)
    ok, t = cmd('deixa', 'metal:0', 'n=8'); exige(ok, t); ok, t = cmd('deixa', 'metal:0', 'n=0'); exige(ok, t)


def meia_ferramenta():
    E = le(TRATO['meia']); sao(E); dele(E)['lugar'] = reg(E)['meia']['casa']; i = next(k for k, x in E['itens']['itens'].items() if x.get('dono') == EU and x.get('forma') == 'serrote' and not x.get('uso')); guarda(E); ok, t = cmd('deixa', i); exige(ok, t); exige(reg(ler())['meia']['iid'] == i, 'não trocou')


def assuntos():
    E = le(TRATO['ouvido']); sao(E); q = vizinhos(E); est = next(e for e, o in regiao.estradas(E, CASA)); com = reg(E)['ouvido']['com']
    bem = next(b for b in ('comida', 'metal:0', 'madeira:0') if mercado.preco(E, E['gente'][com]['lugar'], b) is not None); guarda(E)
    for tipo, alvo in (('pessoa', q), ('estrada', est), ('bem', bem), ('casa', CASA)):
        ok, t = cmd('assunto', tipo, alvo); exige(ok, t)
        E = ler(); R = reg(E); R['ouvido']['ult'] = 0; ap(E, PR._poe_renda(EU, R))
        for _ in range(16): sao(E); amanha(E); calado(P.virada, E)
        exige(not [x for x in E['turno'].get('notas') or [] if 'não se fez' in x], str(E['turno'].get('notas'))[-200:]); estado.grava(E)


def achado(k, o):
    def fn():
        E = le(TRATO['corvo']); sao(E); dele(E)['lugar'] = CASA; q = vizinhos(E); d = E['relogio']['dia']; E['gente'][vizinhos(E, 3)[2]]['papel'] = 'mercador'
        R = reg(E); R['corvo']['achados'] = [dict(k=k, dono=q, d=d, prata=2 if k == 'moeda' else 0)]; ap(E, PR._poe_renda(EU, R)); guarda(E); ok, t = cmd('achado', 1, o)
        nega = (k == 'dente' and o == 'usa') or (o == 'usa' and 'não tem com que pagar' in t)
        exige(ok != nega or ok, t)
    return fn


caso('ensina e metal · banco', banco_licoes); caso('troca de ferramenta · meia', meia_ferramenta); caso('quatro assuntos · ouvido', assuntos)
for k in TR.ACHADO:
    for o in ('devolve', 'guarda', 'usa'): caso(f'achado {k} {o}', achado(k, o))


def mexe(K):
    def fn():
        E = le(); sao(E); q = vizinhos(E); guarda(E); orig = P.combinado_de; o2 = PR.combinado_de; PR.combinado_de = lambda E_, p: {K: 'justo'}
        try:
            for n in range(3):
                E = ler(); sao(E); amanha(E)
                for _ in range(29 if n else 0): amanha(E)
                dele(E)['lugar'] = E['gente'][q]['lugar']; estado.grava(E); ok, t = cmd('mexe', q, f'k={K}'); exige(ok, t)
        finally: PR.combinado_de = o2
    return fn


for K in TR.MEXE: caso(f'mexe três vezes · {K}', mexe(K))


# ---------- o que a quebra tira não se apaga largando; o sinal pela estrada não se entrega; o sócio nunca rende mais ----------
def castigo(K, letra):
    def fn():
        E = passos(K, 2, True); onde_resolve(E, K, letra); guarda(E); ok, t = cmd('acaba', K, letra); exige(ok, t)
        E = ler(); i = peca(E, EU, 'arma', 1, familia='espada'); it = E['itens']['itens'][i]
        paga = lambda E_: (mercado.paga_peca(E_, EU, E_['itens']['itens'][i], CASA), PR.preco(100, E_, CASA, E_['itens']['itens'][i]))
        antes = paga(E); sao(E); onde_resolve(E, K, 'c'); guarda(E); ok, t = cmd('larga', K); exige(ok, t); E = ler(); exige(K not in reg(E), 'não largou')
        exige(paga(E) == antes, f'largar devolveu o preço: {antes} para {paga(E)}')
        if K == 'punho': exige(antes[1] < 100, 'o desconto não valia')
        else: exige(reg(E)['castigo'].get('metade' if letra == 'c' else 'velhas'), 'o que a quebra tirou se perdeu')
        if K == 'parte':      # o trato de novo, 28 dias depois: volta com o que já se perdeu
            E['relogio']['dia'] += 29; sao(E); dele(E)['lugar'] = CASA; dele(E)['fama'] = 20; guarda(E); ok, t = cmd('aceita', 'parte'); exige(ok, t); E = ler(); v = i if letra == 'b' else peca(E, EU, 'arma', 1, familia='espada')
            PR.revendida(E, v, CASA, 100); d = reg(E)['parte']['deve'].get(CASA, 0)
            if letra == 'b': velha = next(k for k, x in E['itens']['itens'].items() if x.get('feito_por') == EU and x.get('tipo') == 'arma' and int(k[1:]) <= reg(E)['castigo']['velhas']); PR.revendida(E, velha, CASA, 100); exige(reg(E)['parte']['deve'].get(CASA, 0) == d, 'a peça velha voltou a pagar')
            else: exige(0 < d < 100 * 3 * TR.MAO['justo'][0], f'a parte voltou inteira: {d}')
    return fn


def calado_sinal(K, c):
    """com o segundo sinal a caminho, a tela e a recusa são as de quem só tem o primeiro"""
    def fn():
        exige(K in TRATO, 'sem trato montado'); vistos = []
        for n in (1, 2):
            E = le(TRATO[K]); sao(E); R = reg(E); PR._passo(E, EU, R, K, R[K]); R[K]['soube'] = E['relogio']['dia']
            if n == 2: PR._passo(E, EU, R, K, R[K]); R[K]['soube'] = E['relogio']['dia'] + 3
            ap(E, PR._poe_renda(EU, R)); onde_resolve(E, K, 'c'); guarda(E); ok, t = cmd(*c); vistos.append((ok, t))
        exige(vistos[0] == vistos[1], f'entrega o que vem pela estrada: {vistos[0][1][-160:]!r} / {vistos[1][1][-160:]!r}')
    return fn


def socio():
    """o mesmo tempo, em casa e fora: o sócio nunca põe mais prata na mão dele do que o inquilino, e a bigorna segue de dois"""
    for fora in (False, True):
        for mao in TR.MAO:
            tem = {}
            for s in (False, True):
                E = le(TRATO['bigorna_rua']); R = reg(E); R['bigorna_rua'].update(mao=mao, socio=s); R['bigorna_rua']['ult'] = E['relogio']['dia']; ap(E, PR._poe_renda(EU, R)); q = R['bigorna_rua']['com']
                ap(E, ['pessoa', q, 'moedas', 'soma', 200 - E['gente'][q]['moedas']], ['estoque', CASA, 'prata', 'soma', 500]); dele(E)['lugar'] = E['lugares'][CASA]['vizinhos'][0] if fora else CASA
                c = PR._C(E, EU); PR._r_bigorna_rua(c, c.R['bigorna_rua']); tem[s] = sum(x[4] for x in c.ef if x[0] == 'pessoa' and x[1] == EU and x[2] == 'moedas') + c.R['bigorna_rua']['deve'] + 5 * any(x[2] == 'marca.oficina_paga' for x in c.ef if x[0] == 'pessoa')      # e a semana da oficina que ele cobre
                if s and not fora: exige(PR.obra_abre(E, EU, {}) == 1, 'com o sócio em casa a bigorna deixou de ser de dois')
            exige(tem[True] <= tem[False] and (tem[True] < tem[False] or tem[False] <= 5), f'o sócio rende {tem[True]} e o inquilino {tem[False]} ({mao}, fora={fora})')
    E = passos('bigorna_rua', 2, True); onde_resolve(E, 'bigorna_rua', 'a'); guarda(E); ok, t = cmd('acaba', 'bigorna_rua', 'a'); exige(ok, t); n = dele(ler())['corpo']; ok, t = cmd('larga', 'bigorna_rua'); exige(not ok and 'para sempre' in t, t)


def ja_tem():
    E = le(TRATO['fica']); E['mundo']['oculto']['passivas/ordem'] = {'fica': 1, 'bigorna_rua': 1}; guarda(E); ok, t = cmd('aceita', 'fica'); exige(not ok and 'você já tem a Peça que Fica' in t or 'já respondeu' in t, t)
    exige('você já tem a Bigorna Emprestada' == PR._barrado(le(TRATO['bigorna_rua']), EU, 'bigorna_rua', reg(le(TRATO['bigorna_rua']))), 'a frase de quem já tem')


for K, letra in (('punho', 'c'), ('parte', 'b'), ('parte', 'c')): caso(f'o castigo fica · {K} {letra}', castigo(K, letra))
for K in TR.RENDE:
    for c in (('ver',), ('larga', K), ('acaba', K, 'c'), ('zela', K)): caso(f'sinal pela estrada · {K} · {c[0]}', calado_sinal(K, c))
caso('o sócio nunca rende mais', socio); caso('você já tem', ja_tem)


# ================= M4: a peça dita, e o castigo que nem largar, nem refazer, nem esperar encurta =================
def peca_dita(como):
    def fn():
        E = le(); sao(E); rico(E); q = mestre(E, 'ferro_primeiro')
        for x in E['itens']['itens'].values():
            if x.get('dono') == EU and x.get('tipo') in ('armadura', 'escudo'): x.update(dono=None, uso=None, onde=CASA)
        boa = peca(E, EU, 'armadura', 2, material='malha', feito=q); guarda(E); c = ('aprende', 'ferro_primeiro', f'de={q}', 'blocos=4'); ok, t = cmd(*c); exige(ok and 'Nada começou' in t, t)
        ok, t = cmd(*c); exige(ok, t)
        E = ler(); ruim = peca(E, EU, 'armadura', 0, material='couro', feito=q)
        if como == 'sem uso': ap(E, ['item', ruim, 'uso', 'poe', 'veste'])
        elif como == 'dada': E['itens']['itens'][boa].update(dono=None, uso=None, onde=CASA)
        else: outra = peca(E, EU, 'armadura', 2, material='malha', feito=q); E['itens']['itens'][boa].update(dono=None, uso=None, onde=CASA)
        guarda(E)
        for _ in range(12):
            E = ler(); sao(E); estado.grava(E); ok, t = cmd(*c)
            if 'ferro_primeiro' in pas(ler())['regra'] or not ok or 'preço mudou' in t: break
        E = ler(); I = E['itens']['itens']; exige(I[ruim]['dur'][0] > 0, 'quebrou a peça pior do que a dita')
        if como == 'sem uso': exige(I[boa]['dur'][0] == 0 and 'ferro_primeiro' in pas(E)['regra'], f'devia quebrar a dita, vestida ou não: {t[:160]}'); return
        exige('ferro_primeiro' not in pas(E)['regra'], 'aprendeu pagando menos')
        if como == 'dada': exige('Rara' in t and 'Nada mudou' in t, t); return
        exige('o preço mudou' in t.lower() and I[outra]['dur'][0] > 0, f'a outra peça de mesmo nome se diz antes: {t[:200]}')
        for _ in range(8):
            E = ler(); sao(E); estado.grava(E); ok, t = cmd(*c); exige(ok, t)
            if 'ferro_primeiro' in pas(ler())['regra']: break
        E = ler(); exige(E['itens']['itens'][outra]['dur'][0] == 0 and 'ferro_primeiro' in pas(E)['regra'], f'dita a nova, o comando seguinte paga: {t[:200]}')
    return fn


for como in ('sem uso', 'dada', 'trocada'): caso(f'a peça dita · {como}', peca_dita(como))


def fins(E):
    """o que ainda se tira dele: nome -> o dia em que acaba (sem prazo: 10**6)"""
    R = reg(E); d = E['relogio']['dia']; C = R.get('castigo') or {}; F = {k: C[k] for k in ('desconto', 'calado') if C.get(k, 0) > d}
    F.update({k: 10 ** 6 for k in ('metade', 'velhas') if C.get(k)})
    if (R.get('bigorna_rua') or {}).get('socio'): F['sócio'] = 10 ** 6
    if (R.get('ouvido') or {}).get('mudo', 0) > d: F['calado o ouvido'] = R['ouvido']['mudo']
    F.update({f'sem {k}': a + 28 for k, a in (R.get('acabou') or {}).items() if a + 28 > d and not isinstance(R.get(k), dict)})
    F.update({f'porta {p}': a for p, a in (R.get('seco') or {}).items() if a > d})
    return F


def grade(K, letra, como):
    def fn():
        E = passos(K, 2, True); onde_resolve(E, K, letra); guarda(E); ok, t = cmd('acaba', K, letra); exige(ok, t)
        for _ in range(7):
            if K != 'meia' or not reg(ler()).get('meia', {}).get('quebrou'): break
            E = ler(); sao(E); estado.grava(E); cmd('acaba', K, letra)
        E = ler(); antes = fins(E); d = E['relogio']['dia']
        if como == 'sair e voltar':
            casa = dele(E)['lugar']; dele(E)['lugar'] = E['lugares'][CASA]['vizinhos'][0]; sao(E); amanha(E); calado(P.virada, E); dele(E)['lugar'] = casa; guarda(E); E = ler()
        else:
            if isinstance(reg(E).get(K), dict):
                sao(E); onde_resolve(E, K, 'c'); guarda(E); ok, t = cmd('larga', K)
                if not ok: exige('para sempre' in t or 'sinal' in t, t); return
                E = ler()
            volta = max([d + 29] + [v for n, v in fins(E).items() if n == f'sem {K}'])
            if not isinstance(reg(E).get(K), dict) and f'sem {K}' in antes: E['relogio']['dia'] = antes[f'sem {K}'] - 1; sao(E); guarda(E); ok, t = cmd('aceita', K); exige(not ok, 'refez antes do dia dito'); E = ler()
            E = ler(); E['relogio']['dia'] = volta; sao(E); dele(E)['lugar'] = CASA; guarda(E)
        depois = fins(E); d2 = E['relogio']['dia']
        menor = {n: (v, depois.get(n)) for n, v in antes.items() if v > d2 and depois.get(n, 0) < v and not (n == f'sem {K}' and isinstance(reg(E).get(K), dict))}
        exige(not menor, f'encurtou: {menor}'); ok, t = cmd('ver'); exige(ok, t)
        for n, v in fins(E).items():
            if n in ('desconto', 'calado'): exige(f'Dia {v}' in t, f'`ver` não diz {n}: {t[-300:]}')
            if n == 'metade': exige('é a metade' in t, t[-300:])
            if n == 'velhas': exige('não pagam mais parte' in t, t[-300:])
            if n == 'sócio': exige('sócio para sempre' in t and 'Zelo' not in next(x for x in t.split('\n') if '(bigorna_rua)' in x), t[-400:])
    return fn


for K in TR.RENDE:
    for letra in 'abc':
        for como in ('largar e refazer', 'sair e voltar'): caso(f'castigo · {K} {letra} · {como}', grade(K, letra, como))


def punho_calado():
    """depois de negar o discípulo, a primeira notícia não vem antes do dia dito, com trato novo ou sem"""
    for larga in (False, True):
        E = passos('punho', 2, True); sao(E); onde_resolve(E, 'punho', 'b'); guarda(E); E = ler(); dele(E)['maestria']['forja'] = max(2, dele(E)['maestria'].get('forja', 0))
        for k in [k for k in PR._gente(E, CASA, (EU,)) if k not in reg(E)['quem']][:2]: R = reg(E); R['quem'][k] = ['x']; ap(E, PR._poe_renda(EU, R))
        guarda(E); ok, t = cmd('acaba', 'punho', 'b'); exige(ok, t); E = ler(); fim = reg(E)['castigo']['calado']
        if larga:
            sao(E); guarda(E); ok, t = cmd('larga', 'punho'); exige(ok, t); E = ler(); E['relogio']['dia'] += 29; sao(E); guarda(E); ok, t = cmd('aceita', 'punho', 'mao=aperto'); exige(ok and f'antes do Dia {fim}' in t, t)
        E = ler(); ok, t = cmd('puxa', 'punho', 'aperto'); exige(ok and f'antes do Dia {fim}' in t, t); E = ler(); veio = None
        while E['relogio']['dia'] < fim + 60 and not veio:
            E['relogio']['dia'] += 1; c = PR._C(E, EU); r = c.R['punho']; u = r.get('ult'); PR._r_punho(c, r)
            if r.get('ult') != u: veio = E['relogio']['dia']
        exige(veio and veio >= fim, f'a notícia veio no dia {veio}, e o silêncio ia até {fim}')


caso('punho calado · a primeira notícia', punho_calado)


def banco_segurar():
    """segurar antes de quebrar rola o mesmo dado que depois: 4 em 10 fica (passo 1), e a conta sai da tela"""
    exige(f'{TR.BANCO_FICA} vezes em 10' in TR.QUEBRA['banco'][3], 'a frase')
    for quebrou in (False, True):
        ficou = 0; N = 300; base = guarda(passos('banco', 2, quebrou))
        for i in range(N):
            E = le(base); E['relogio']['semente'] = 7000 + i; PR._sai(E, EU, 'banco', 'c', {}); r = reg(E).get('banco')
            if r: exige(r['passo'] == 1, f'passo {r["passo"]}'); ficou += 1
        exige(abs(ficou / N - TR.BANCO_FICA / 10) < .09, f'ficou {ficou} de {N} (quebrou={quebrou})')


caso('banco · segurar', banco_segurar)


def tela_paga():
    """o número dito por `puxa` depois do sócio e do falsário é o da conta"""
    E = passos('bigorna_rua', 2, True); onde_resolve(E, 'bigorna_rua', 'a'); guarda(E); ok, t = cmd('acaba', 'bigorna_rua', 'a'); exige(ok, t)
    for mao in TR.MAO:
        E = ler(); sao(E); dele(E)['lugar'] = CASA; estado.grava(E); ok, t = cmd('puxa', 'bigorna_rua', mao); exige(ok and f'{PR.paga_bigorna(mao, True, True)} por semana que você passa fora, {PR.paga_bigorna(mao, True, False)} em casa' in t, t)
    ok, t = cmd('zela', 'bigorna_rua'); exige(not ok and 'sócio' in t and 'Nada mudou' in t, t)
    E = passos('parte', 2, True); guarda(E); ok, t = cmd('acaba', 'parte', 'c'); exige(ok, t)
    for mao, diz in (('folga', '0,75%'), ('justo', '1,5%'), ('aperto', '3%')):
        E = ler(); sao(E); estado.grava(E); ok, t = cmd('puxa', 'parte', mao); exige(ok and diz in t, t)
        E = ler(); i = peca(E, EU, 'arma', 1, familia='espada'); R = reg(E); R['parte']['deve'] = {}; R['parte'].pop('feitos', None); ap(E, PR._poe_renda(EU, R)); PR.revendida(E, i, CASA, 1000)
        exige(reg(E)['parte']['deve'][CASA] == int(1000 * PR.parte_pct(reg(E), mao)), f'a conta não é a dita: {reg(E)["parte"]["deve"]}')


caso('a tela diz o que a conta paga', tela_paga)


# ================= M5: a vida solta =================
def vida_solta():
    import caixa
    visto = dict(oferta=0, trato=0, sinal=0, quebra=0)
    for s in range(3):
        E = le(CRU); calado(etapa_variedade.entra, E, frentes=('passivas',)); E['relogio']['semente'] = 4100 + s; vistas = set()
        for _ in range(420):
            sao(E)
            if dele(E)['moedas'] < 60: rico(E)
            amanha(E); calado(caixa.virada, E); calado(P.virada, E)
            exige(not [x for x in E['turno'].get('notas') or [] if 'não se fez' in x], str(E['turno'].get('notas'))[-200:]); E['turno']['notas'] = []
            for xid, x in list(E['mundo'].get('caixa', {}).items()):
                if x.get('fim') is None and xid not in vistas and any(x['pede'].startswith(TP.NOMES[K]) for K in TR.RENDE):
                    vistas.add(xid)
                    if not any(x['pede'].startswith(f'{PR._nm(K)}: ') and isinstance(reg(E).get(K), dict) and reg(E)[K].get('quebrou') == xid for K in TR.RENDE): visto['oferta'] += 1; calado(caixa.responde, E, xid, 'a')
            A = PR.ativos(reg(E)); visto['trato'] = max(visto['trato'], len(A)); visto['sinal'] += any(r['passo'] for r in A.values()); visto['quebra'] += any(r.get('quebrou') for r in A.values())
        estado.grava(E); ok, t = cmd('ver'); exige(ok, t)
        if all(visto.values()): break
    print(f'  vida solta: {visto}'); exige(all(visto.values()), f'a virada e a caixa não trouxeram tudo: {visto}')


caso('a vida solta · oferta, sinal e quebra pela virada', vida_solta)


# ================= M2: os verbos das regras e do corpo =================
def cena(regra=(), vida=(), **bens):
    E = le(); sao(E); rico(E, comida=20, **bens); m = pas(E); d = E['relogio']['dia']; m['regra'] = {K: dict(d=1, de='prova') for K in regra}; m['vida'] = {K: dict(n=TP.VIDA[K]['passos'][g - 1], g=g, u=d, z=0, d3=d) for K, g in vida}; m['passado'] = d
    ap(E, P.poe_pas(EU, m)); dele(E)['lugar'] = CASA; return E


def v_larga():
    E = cena(('lei_fogo',)); guarda(E); ok, t = cmd('larga', 'lei_fogo'); exige(ok, t); E = ler(); E['relogio']['dia'] += 7; calado(P.virada, E); guarda(E); exige('lei_fogo' not in pas(ler())['regra'], 'não saiu')
def v_pendura_mete():
    E = cena(('erro_guardado',), (('mao_brasa', 2),)); i = torta(E, 70); sao(E); guarda(E); ok, t = cmd('pendura', i); exige(ok, t)
    E = ler(); sao(E); calado(ap, E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in (('metal:2', 9), ('carvão', 9), ('couro:2', 3), ('madeira:2', 3))]); calado(oficio.forjar, E, EU, itens.item('arma', 2, familia='machado'), blocos=0); estado.grava(E)
    o = next(iter(oficio.obras_de(E, EU))); n0 = len(dele(E)['feridas']); ok, t = cmd('mete', o); exige(ok, t); E = ler()
    for _ in range(12):
        for o in list(oficio.obras_de(E, EU)): sao(E); calado(oficio.continua, E, EU, o, 6)
    guarda(E); exige(not oficio.obras_de(ler(), EU) and len(dele(ler())['feridas']) > n0, 'a obra fechou e a mão não cobrou')
def v_travesseiro():
    E = cena(('sonho_ferro',)); i = peca(E, EU, 'arma', 1, familia='espada'); E['itens']['itens'][i]['materia_de'] = 'ferro-do-brejo'; bem = 'ferro-do-brejo:1'; ap(E, ['pessoa', EU, 'carga.' + bem, 'soma', 1]); dele(E)['corpo']['sono'] = 6; guarda(E)
    ok, t = cmd('travesseiro', bem); exige(ok, t); E = ler(); E['relogio']['dia'] += 8; dele(E)['corpo']['sono'] = 6; estado.grava(E); ok, t = cmd('travesseiro', i); exige(ok, t)
def v_troca():
    E = cena(('troca_palma',)); i = peca(E, EU, 'arma', 2, familia='espada'); ap(E, ['estoque', CASA, 'comida', 'soma', 60]); guarda(E)
    for _ in range(2): ok, t = cmd('troca', i, 'comida'); exige(ok, t)
    exige(ler()['itens']['itens'][i]['dono'] is None, 'não trocou')
def v_fia(vence):
    def fn():
        E = cena((), (('palavra_vale', 1),)); ap(E, ['estoque', CASA, 'comida', 'soma', 60]); guarda(E); ok, t = cmd('fia', 'comida', 2); exige(ok, t); E = ler()
        if vence: ap(E, ['pessoa', EU, 'moedas', 'soma', 1 - dele(E)['moedas']])
        E['relogio']['dia'] += 29; calado(P.virada, E); guarda(E); f = pas(ler()).get('fiado'); exige((f and f.get('venceu')) if vence else not f, f'o fiado: {f}')
    return fn
def v_senta():
    X = le(); sai, longa, chega = next((l, e, o) for l in sorted(X['lugares']) if X['lugares'][l].get('pop') for e, o in regiao.estradas(X, l) if X['lugares'][e]['longe'] >= 4 and not X['lugares'][e].get('fechada'))
    for i in range(40):
        E = cena(('lei_fogo',)); dele(E)['lugar'] = sai; dele(E)['corpo']['sono'] = 7; E['relogio'].update(semente=300 + i); E['lugares'][longa].update(bando=12, perigo=3); calado(viagem.ir, E, EU, chega); v = dele(E)['marca'].get('viagem') or {}
        if v.get('fase') != 'anda': continue
        dele(E)['corpo'].update(sono=9, cansaco=9); calado(viagem.acampa, E, EU, 3); v = dele(E)['marca'].get('viagem') or {}
        if (v.get('encontro') or {}).get('tipo') == 'bando':
            guarda(E); ok, t = cmd('senta'); exige(ok, t); return
    raise Nao('o bando não chegou ao fogo')
def v_volto():
    for i in range(40):
        E = cena((), (('palavra_vale', 2),)); est, outro = next((e, o) for e, o in regiao.estradas(E, CASA) if not E['lugares'][e].get('fechada')); E['lugares'][est].update(bando=12, perigo=3); E['relogio']['semente'] = 800 + i; calado(viagem.ir, E, EU, outro); v = dele(E)['marca'].get('viagem') or {}
        for _ in range(4):
            if v.get('fase') != 'anda': break
            sao(E); calado(viagem.segue, E, EU); v = dele(E)['marca'].get('viagem') or {}
        if v.get('fase') == 'encontro' and v['encontro'].get('tipo') == 'bando' and not v['encontro'].get('desafeto'):
            guarda(E); ok, t = cmd('volto'); exige(ok, t); return
    raise Nao('não houve bando na estrada')
def v_julga(contrario):
    def fn():
        E = le(CRU); calado(etapa_variedade.entra, E, frentes=('alma', 'passivas'))
        lid = next(l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and alma.novelos(E, l)); N = alma.novelos(E, lid)[0]; pr = next((k for k, ks in TP.PRINCIPIO.items() if N['k'] in ks), None)
        if not E['mundo']['oculto'].get(f'novelo/{lid}'): ap(E, ['mundo', 'oculto', f'novelo/{lid}', 'poe', dict(k=N['k'], pids=[N['papeis'][x] for x in 'ABC'], passo=0, dia=E['relogio']['dia'])])
        m = pas(E); m['regra'] = {'fiel_balanca': dict(d=1, leis={pr: 'b'} if contrario and pr else {})}; ap(E, P.poe_pas(EU, m)); dele(E)['lugar'] = lid; sao(E); guarda(E); ok, t = cmd('julga', lid, 'a'); exige(ok, t)
        if contrario and pr: ok, t = cmd('julga', lid, 'a'); exige(ok and 'perdeu' in t, t); exige('fiel_balanca' not in pas(ler())['regra'], 'não perdeu')
        else: exige(not ler()['mundo']['oculto'].get(f'novelo/{lid}'), 'o nó ficou')
    return fn
def v_boca():
    import masmorra
    E = cena((), (('olho_fundo', 2),)); mid = next(k for k, l in sorted(E['lugares'].items()) if l['tipo'] == 'masmorra' and l.get('entrada')); dele(E)['lugar'] = mid; t = calado(masmorra.descer, E, EU, mid)
    exige(masmorra.descida(dele(E)), f'não desceu: {t}'); _, d = masmorra._minha(E, EU); d['fase'] = 'anda'; ap(E, ['pessoa', EU, 'marca.masmorra', 'poe', d]); guarda(E); ok, t = cmd('boca'); exige(ok, t)
def v_perde(k):
    def fn():
        E = cena(); m = pas(E); m['escolhe'] = dict(t='perda', L=[k], d=E['relogio']['dia']); ap(E, P.poe_pas(EU, m))
        if k == 'peca': i = peca(E, EU, 'armadura', 3, material='couro'); ap(E, ['item', i, 'uso', 'poe', 'veste']) if not dele(E) else None
        if k == 'nome': ap(E, ['pessoa', vizinhos(E), f'afeto.{EU}', 'soma', dict(a=40, r=0)])
        exige(k in P._perdas_possiveis(E, EU, pas(E)), 'a perda não é possível neste caso'); guarda(E); ok, t = cmd('perde', k); exige(ok and k in pas(ler())['perdeu'], t)
    return fn
def v_repara_ver():
    E = cena(); q = mestre(E, 'um_por_vez'); guarda(E)
    for c in (('repara', q), ('ver',), ('ver', q)): ok, t = cmd(*c); exige(ok, t)


for n, f in (('larga uma regra', v_larga), ('pendura e mete', v_pendura_mete), ('travesseiro', v_travesseiro), ('troca', v_troca), ('fia e paga', v_fia(False)), ('fia e vence', v_fia(True)), ('senta', v_senta), ('volto', v_volto),
             ('julga', v_julga(False)), ('julga contra si', v_julga(True)), ('boca', v_boca), ('repara e ver', v_repara_ver)):
    caso(n, f)
for k in TP.PERDAS: caso(f'perde {k}', v_perde(k))

# ================= M3: cada efeito escrito na área é aceito =================
VERBOS = ('pessoa', 'ferida', 'estoque', 'lugar', 'item', 'mundo', 'obra', 'relogio', 'maldicao')


def _txt(n):
    if isinstance(n, ast.Constant): return str(n.value)
    if isinstance(n, ast.JoinedStr): return ''.join(str(v.value) if isinstance(v, ast.Constant) else '*' for v in n.values)
    if isinstance(n, ast.BinOp) and isinstance(n.left, ast.Constant): return str(n.left.value) + '*'
    return '*'


def formas():
    F = {}
    for arq in ('passivas.py', 'passivas_renda.py'):
        for n in ast.walk(ast.parse(open(arq, encoding='utf-8').read())):
            if isinstance(n, ast.List) and len(n.elts) >= 3 and isinstance(n.elts[0], ast.Constant) and n.elts[0].value in VERBOS:
                v = n.elts[0].value; x = n.elts
                if v == 'ferida': f = (v, _txt(x[2]))
                elif v == 'item' and len(x) == 3: f = (v, _txt(x[1]))
                elif v == 'mundo': f = (v, _txt(x[1]), _txt(x[3]) if len(x) > 3 else '')
                else: f = (v, _txt(x[2]), _txt(x[3]) if len(x) > 3 else '')
                F.setdefault(f, f'{arq}:{n.lineno}')
    return F


def amostras(E):
    """forma: (tipo do evento, o efeito)"""
    q = vizinhos(E); d = E['relogio']['dia']; i = peca(E, EU, 'armadura', 2, material='couro'); ap(E, ['pessoa', EU, 'carga.comida', 'soma', 5]); rico(E); ap(E, ['estoque', CASA, 'comida', 'soma', 5]); ap(E, ['pessoa', EU, 'cansaco', 'soma', 3], ['pessoa', EU, 'fome', 'soma', 3])
    erm = E['lugares'][CASA]['vizinhos'][0]; ap(E, ['lugar', erm, 'coleta.madeira:0', 'soma', 3 - (E['lugares'][erm].get('coleta') or {}).get('madeira:0', 0)])
    S = lambda ef, tipo='habilidade': (tipo, ef)
    p = lambda campo, op, val, **k: S(['pessoa', q if k.get('q') else EU, campo, op, val], k.get('tipo', 'habilidade'))
    A = {('pessoa', 'marca.passivas', 'poe'): p('marca.passivas', 'poe', pas(E)), ('pessoa', 'marca.renda', 'poe'): p('marca.renda', 'poe', {}, tipo='servico'), ('pessoa', 'marca.*', 'poe'): p('marca.prep_ajudante', 'poe', None, tipo='servico'),
         ('pessoa', 'carga.comida', 'soma'): p('carga.comida', 'soma', -1), ('pessoa', 'carga.*', 'soma'): p('carga.comida', 'soma', -1), ('pessoa', 'cansaco', 'soma'): p('cansaco', 'soma', -1), ('pessoa', 'sono', 'soma'): p('sono', 'soma', 1),
         ('pessoa', 'fome', 'soma'): p('fome', 'soma', -1), ('pessoa', 'mana', 'soma'): p('mana', 'soma', -1), ('pessoa', 'moedas', 'soma'): p('moedas', 'soma', -1), ('pessoa', 'idade', 'poe'): p('idade', 'poe', (dele(E).get('idade') or 30) + 2, tipo='mestre'),
         ('pessoa', 'fama', 'soma'): p('fama', 'soma', -1, tipo='mestre'), ('pessoa', 'afeto.*', 'soma'): p(f'afeto.{EU}', 'soma', dict(a=5, r=0), q=True, tipo='servico'), ('pessoa', 'lugar', 'poe'): p('lugar', 'poe', CASA, q=True, tipo='servico'),
         ('pessoa', 'papel', 'poe'): p('papel', 'poe', 'ferreiro', q=True, tipo='mestre'), ('pessoa', 'estado', 'poe'): p('estado', 'poe', 'morto', q=True, tipo='mestre'), ('pessoa', 'treino.forja', 'soma'): p('treino.forja', 'soma', 8, q=True, tipo='servico'),
         ('ferida', 'abre'): S(['ferida', EU, 'abre', 'braços', False]), ('estoque', 'comida', 'soma'): S(['estoque', CASA, 'comida', 'soma', -1], 'servico'), ('estoque', '*', 'soma'): S(['estoque', CASA, 'comida', 'soma', -1], 'venda'), ('estoque', 'prata', 'soma'): S(['estoque', CASA, 'prata', 'soma', 1], 'venda'),
         ('lugar', '*.*', 'soma'): S(['lugar', erm, 'coleta.madeira:0', 'soma', 1]), ('lugar', 'coleta.*', 'soma'): S(['lugar', erm, 'coleta.madeira:0', 'soma', -1], 'servico'), ('lugar', 'resiste', 'poe'): S(['lugar', CASA, 'resiste', 'poe', 1], 'servico'),
         ('item', 'dono', 'poe'): S(['item', i, 'dono', 'poe', q], 'servico'), ('item', 'onde', 'poe'): S(['item', i, 'onde', 'poe', CASA], 'venda'),
        ('item', 'dur', 'soma'): S(['item', i, 'dur', 'soma', -1]), ('item', 'efeito', 'tira'): None, ('item', 'nome', 'poe'): S(['item', i, 'nome', 'poe', 'a Guarda'], 'mestre'), ('item', 'nasce'): None,
         ('mundo', 'oculto', 'poe'): S(['mundo', 'oculto', 'passivas/prova', 'poe', 1]), ('mundo', 'caixa', 'fim'): None,
         ('pessoa', '*', 'soma'): p('sono', 'soma', -1), ('pessoa', 'marca.masmorra', 'poe'): p('marca.masmorra', 'poe', None, tipo='masmorra'), ('pessoa', 'marca.oficina_propria', 'poe'): p('marca.oficina_propria', 'poe', None, tipo='mestre')}
    return A, i


def m3(f, onde):
    def fn():
        E = le(); sao(E); A, i = amostras(E); exige(f in A, f'efeito sem amostra ({onde}): {f}')
        a = A[f]
        if f == ('item', 'nasce'): it = itens.item('arma', 0, familia='adaga'); it.update(dono=EU, feito_por=EU); a = ('servico', ['item', 'nasce', it])
        if f == ('item', 'efeito', 'tira'):
            it = E['itens']['itens'][i]; it['efeitos'] = it.get('efeitos') or []; ef_ = next((x for x in E['itens']['itens'].values() if x.get('efeitos')), None)
            if not ef_: return      # não há no save peça com efeito: a barganha da peça (perde peca) passa pelo gravador acima
            it['efeitos'] = [dict(ef_['efeitos'][0])]; a = ('mestre', ['item', i, 'efeito', 'tira', it['efeitos'][0]['chave']])
        if f == ('mundo', 'caixa', 'fim'):
            import caixa; L = PR._gente(E, CASA, (EU,)); caixa.nova(E, L[0], 'x', E['relogio']['dia'] + 3, {'a': 'sim', 'b': 'não'}, {'a': [], 'b': []}, 'b', 'x', tipo='caixa'); xid = next(k for k, x in E['mundo']['caixa'].items() if x.get('fim') is None); a = ('mestre', ['mundo', 'caixa', xid, 'fim', 'poe', 'a'])
        antes = [['item', i, 'dono', 'poe', None]] if f == ('item', 'onde', 'poe') else []
        _espia(E, a[0], antes + [a[1]], quem=[EU], texto='amostra'); guarda(E)
    return fn


for f, onde in sorted(formas().items()): caso(f'efeito {" ".join(f)}', m3(f, onde))

print(f'{len(CASOS)} casos, {len(FALHAS)} falham · {time.process_time() - T0:.0f}s de processador')
print('TUDO PASSOU' if not FALHAS else f'{len(FALHAS)} FALHA(S)'); sys.exit(1 if FALHAS else 0)
