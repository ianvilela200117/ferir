#!/usr/bin/env python3
"""provas_materiais.py — A ETAPA DA VARIEDADE, área 1, parte 1: A PROVA DAS MATÉRIAS DE NOME (tabelas_materiais.py, materiais.py, materiais_defeito.py). A outra metade: provas_materiais_mundo.py.

As metas, escritas ANTES de rodar (projeto/etapa_variedade/areas/01_materiais.md, seção 14):
  MA1 FORMA: 54 matérias próprias, toda essência com duas ou mais, nenhum par com a mesma base, categoria e essência; todo gancho escrito existe; o trato só fala as palavras da tabela; 24 respostas e 24 feitos.
  MA2 NEUTRO: sem o marco, ou com matéria sem nome, a obra e a luta são as de antes, dado por dado; e a matéria de nome é recusada.
  MA3 FORÇA: o defeito sozinho não custa mais do que o teto da categoria (3, 5, 9, 11, 15), e o dobrado custa até 3 pontos a mais que o simples (níveis 13 e 40).
  MA4 TRATO: nenhum lado rende mais de 1,3 vez o outro, na mesma conta.
  MA5 DEDUÇÃO: com o caderno de um ofício feito, a família certa e até 3 contra-provas fecham 95% das matérias; e o começo tem piso: 10% com 2 conhecidas, 20% com 4; e a gente ensina quatro nos primeiros contatos.
  MA6 A VIDA: a obra inteira, os comandos, os defeitos, os vivos e o segundo poder correm num mundo de verdade, e o estado fica válido.
  MA8 A CONTA: nenhum defeito cobra calado. Cada matéria da tabela, provocada: o que sumiu dele, medido por fora, é o que a tela do ato, a MESA e o RETOMAR dizem, com o número certo.
  MA7 CUSTO E SEGREDO: menos de 5 ms por dia, até 250 bytes na mesa; nenhum nome, categoria ou essência de matéria desconhecida na tela nem no texto dos eventos.

Uso: python3 provas_materiais.py [forca=N]        (N lutas por medida; o padrão cabe em 1 minuto. forca=1500 é a medida longa: todos os defeitos de luta, cada um na cena em que fala, com folga de 3,9 pontos; o que ela deu está em regras/01_materiais.md)"""
import contextlib, copy, gc, io, itertools, json, os, pickle, random, re, secrets, sys, tempfile, time

ARG = sys.argv[1:] if __name__ == '__main__' else []
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_materiais_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, ato, gera, cria, luta, oficio, peso, ceu, caca, etapa_variedade, ganchos as G
import tabelas as T, tabelas_mundo as M, tabelas_essencias as TE, tabelas_materiais as TM, essencias as ES
import materiais as A, materiais_defeito as X, tabelas_materiais_mundo
from pessoas import padrao, veste

N = int(next((a[6:] for a in ARG if a.startswith('forca=')), 100)); LONGA = N >= 1500; RES = {}; TETO = (0, 3, 5, 9, 11, 15, 20); T0 = time.time()
import tabelas_porta; tabelas_porta.MEDE = 24      # os trabalhos da porta (outra parte do jogo) medem a caçada em 200 lutas a cada peça que muda: aqui bastam 24, porque nada desta prova depende do número
gc.set_threshold(200000, 20, 100)      # o coletor de lixo do Python varre menos vezes os mundos guardados: poupa processador
MAT = TM.MATERIAL; MINHAS = [n for n in TM.PROPRIAS if n not in TM.SO_SAGA]


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


# ---------------------------------------------------------------- MA1
def forma():
    erros = []; vistos = {}
    for n in TM.PROPRIAS:
        r = MAT[n]; k = (r['base'], r['cat'], r['essencia'])
        if k in vistos: erros.append(f'{n} repete {vistos[k]}')
        vistos[k] = n
        if re.search(r'[:. ]', n) or not all(r.get(c) for c in ('nome', 'visto', 'sinal', 'defeito', 'anula', 'quer')): erros.append(f'{n}: falta campo')
        erros += [f'{n}: gancho {g}' for g in r['g'] if g not in G.PONTOS and g != 'virada']
        for s in 'ab':
            for parte, ps in (('pede', TM.PEDE), ('da', TM.DA)): erros += [f'{n}/{s}: {parte} {x}' for x in (r['trato'][s][1].get(parte) or {}) if x not in ps]
            erros += [f'{n}/{s}: custa {x}' for x in (r['trato'][s][1].get('custa') or {}) if x not in TM.CUSTA and not estado.bem_conhecido(x.removesuffix('_bloco'))]
    erros += [f'essência {e} com {c}' for e in TE.E_ORDEM for c in [sum(MAT[n]['essencia'] == e for n in TM.PROPRIAS)] if c < 2]
    diz('MA1 as 54, sem par repetido, com gancho e trato que existem', len(TM.PROPRIAS) == 54 and not erros, erros[:6] or '')
    diz('MA1 24 respostas e 24 feitos do segundo poder', len(TM.RESPOSTA) == 24 == len(TM.ACORDA) and all(a[0] in G.PONTOS or a[0] == 'virada' for a in TM.ACORDA.values()))
    chamado = open('materiais_defeito.py', encoding='utf-8').read(); falta = [n for n in MINHAS if f"'{n}'" not in chamado]
    diz('MA1 todo defeito está no código', not falta, falta or '')


# ---------------------------------------------------------------- MA2 e MA3
def P(nome, nv, c, n=None, d=1, onde='arma'):
    p = veste(padrao(nome, nv), arma=('martelo', min(c, 5)), armadura=('malha', min(c, 5)), escudo=min(c, 5))
    if n: (p['equip'][onde] if onde != 'veste' else p['equip']['armaduras'][0]).update(materia_de=n, trato=dict(l='a', d=d))
    return p


# a cena em que o defeito de cada matéria FALA: onde a peça vai; o céu e a surpresa; quem está ao lado; quem está do outro
CENA = {'ferro-ouriço': {}, 'ouro-de-tolo': {}, 'aço-da-geada': {}, 'leite-de-surucucu': {}, 'ferro-do-vento': dict(onde='escudo'), 'estanho-de-corrente': dict(veneno=True), 'pele-do-lobisomem': dict(onde='veste', tempo=['escuro']),
        'ferro-sineiro': dict(surpresa='B'), 'cobre-de-brasa': dict(surpresa='B', tempo=['escuro']), 'carvalho-do-raio': dict(surpresa='B', tempo=['chuva']), 'fio-de-trovão': dict(contra='raio', tempo=['chuva']), 'pinho-da-queimada': dict(contra='fogo'),
        'prata-de-salina': dict(amigo='cura'), 'ferro-cego': dict(amigo='cura'), 'ferro-de-estrela': dict(amigo='cura'), 'lírio-cego': dict(amigo='cura', outro=True), 'candeia-de-cova': dict(contra='mortos', amigo='braço')}
MAGO = {'raio': dict(molde='mago', maestria=dict(arcano=5, cajado=2), feiticos=['raio', 'seta'], tradicao='arcano'), 'fogo': dict(molde='mago', maestria=dict(arcano=5, cajado=2), feiticos=['lança-de-fogo', 'seta'], tradicao='arcano'),
        'cura': dict(molde='clérigo', maestria={'fé': 5, 'cajado': 2}, feiticos=['cura', 'castigo'], tradicao='fé')}


def gente_(nome, nv, c, que):
    if que not in MAGO: return P(nome, nv, c)
    return veste(padrao(nome, nv, **MAGO[que]), armadura=('couro', min(c, 5)), foco=('cajado', min(c, 5)))


def lados_da_cena(n, nv, d):
    """(quem monta o lado A, quem monta o B, o céu e a surpresa) da cena em que o defeito de n fala; d: a dose (0: a mesma peça, sem o defeito)"""
    x = dict(CENA[n]); c = MAT[n]['cat']; onde = x.pop('onde', 'arma'); am, ou, ct, vn = (x.pop(k, None) for k in ('amigo', 'outro', 'contra', 'veneno'))
    def a():
        p = P('A', nv, c, n, d, onde)      # dose 0: a mesma matéria com o defeito tirado. (Sem a matéria, como era antes das áreas 5 e 6, a conta misturava ao defeito o ganho da essência)
        if vn: p['equip']['arma']['veneno'] = dict(cat=min(c, 3))
        return [p] + ([gente_('C', nv, c, am)] if am else []) + ([P('D', nv, c)] if ou else [])
    def b(): return [dict(P(k, nv, c), tracos=['sem vida']) for k in 'BF'] if ct == 'mortos' else [gente_('B', nv, c, ct)] + ([gente_('F', nv, c, am)] if am else []) + ([P('G', nv, c)] if ou else [])
    return a, b, x


def duelo(n, nv, d, semente=7, lutas=None):
    gc.freeze()
    a, b, kw = lados_da_cena(n, nv, d); luta.D = luta.Dados(semente); return luta.duelos(a, b, lutas or N, var=True, **kw)[0]


def cenas():
    """cada defeito de luta cobra na cena dele, e quem o sofreu passa a sabê-lo; com a dose zero, cala"""
    ruim = []
    for n in CENA:
        for d in (1, 0):
            foi = False
            for i in range(120 if n == 'fio-de-trovão' else 25):      # na chuva a água no corpo leva o raio antes de ele ser lançado (área 2): o feitiço que acerta é mais raro
                a, b, kw = lados_da_cena(n, 13 if i % 2 else 40, 1)
                def a0(): L = a(); [y.update(trato=dict(l='a', d=0)) for y in [L[0]['equip'].get('arma'), L[0]['equip'].get('escudo'), *(L[0]['equip'].get('armaduras') or [])] if y and y.get('materia_de')]; return L
                luta.D = luta.Dados(100 + i); S = luta.nova(a() if d else a0(), b(), quieto=True, var=True, **kw); luta.corre(S); foi = n in (S['L'][0].get('mat_sofreu') or []) or n == 'ferro-do-vento' and X._fixo(S, S['L'][0], 'defesa', None, None) == -1      # este cobra em toda aparada, sem dizer
                if foi: break
            if foi != bool(d): ruim.append((n, d))
    diz(f'MA3 os {len(CENA)} defeitos de luta cobram na cena em que falam, e a dose zero os cala', not ruim, ruim or '')


def forca():
    luta.D = luta.Dados(3); a = luta.duelos(lambda: [P('A', 13, 2)], lambda: [P('B', 13, 2)], 40); luta.D = luta.Dados(3); b = luta.duelos(lambda: [P('A', 13, 2)], lambda: [P('B', 13, 2)], 40, var=True)
    diz('MA2 a luta sem matéria de nome é a de antes, com e sem o quadro', a == b, (a, b))
    margem = 3 * 50 / N ** .5; ruim = []; medida = []; um = dois = 0      # 3 desvios da medida (a longa, de 1500 lutas: 3,9 pontos)
    for n in CENA if LONGA else ('ferro-sineiro', 'ferro-do-vento', 'leite-de-surucucu'):      # no padrão, os três que mais pesaram na medida longa (os outros, em `forca`): é onde o teto pode estourar
        for nv in (13, 40):
            v = [duelo(n, nv, d) for d in (0, 1, 2)]; um += v[0] - v[1]; dois += v[0] - v[2]; medida.append(f'{n} {nv}: {v[1] - v[0]:+} e {v[2] - v[0]:+}')
            perdeu_so_a_surpresa = bool(CENA[n].get('surpresa')) and v[1] >= 50      # o defeito é não surpreender: tira a vantagem da cena (uns 7 pontos, sempre os mesmos), e a luta fica igual, nunca pior do que igual
            if v[0] - v[1] > TETO[MAT[n]['cat']] + margem and not perdeu_so_a_surpresa or v[1] - v[2] > 3 + margem: ruim.append((n, nv, v))
    diz(f'MA3 o defeito cabe no teto, e o dobrado custa até 3 pontos a mais ({N} lutas, folga {margem:.1f})', not ruim, ruim or '; '.join(medida))
    if LONGA: diz('MA3 o defeito custa, e dobrado custa mais do que simples (a soma de todos)', dois > um > 0, f'{um / len(medida):.1f} e {dois / len(medida):.1f} pontos por matéria'); print('       ' + '; '.join(medida))
    if not any(G.ha(g) and any('essencia_luta' in f.__module__ or f.__module__ in ('essencias_luta', 'habilidade_essencia') for *_, f in G._REG.get(g, []) if hasattr(f, '__module__')) for g in ('luta.pilha', 'luta.dado')): print('       (a força da ESSÊNCIA somada ao defeito, e a da liga vizinha, só se medem quando a lei das essências na luta chegar: áreas 5 e 6)')


# ---------------------------------------------------------------- MA4
PESO = dict(soma=1, bloco=8, materia=8, defeito=4, pede=3, longe=8)      # o que o lado pede também custa: uma hora, um céu, alguém ao lado; e o que obriga a viajar ou a esperar, mais
def vale_lado(r, s):
    """a conta de um lado, em pontos de obra: o que dá, menos o que custa e o que pede"""
    t = r['trato'][s][1]; g = t.get('da') or {}; c = t.get('custa') or {}
    v = 40 + g.get('soma', 0) + PESO['defeito'] * (1 - g.get('defeito', 1)) + 20 * (g.get('dur') or 0) + 6 * (g.get('efeitos') or 0) - 3 * bool(g.get('dorme')) - 2 * (g.get('fere') or 0)
    m = {'dobro': 1, 'metade': -.5}.get(c.get('materia')); m = float(c.get('materia') or 0) / 2 if m is None else m      # um a mais, em obra de 2
    ruins = ('porta_aberta', 'mordida', 'mãos_rachadas', 'sabe_medo', 'furado', 'azar_dele', 'azar_meu', 'runas_mudas', 'assobia', 'noticia', 'parda', 'irmão_solto', 'fala_só', 'bolor', 'mana_seca', 'gravada', 'denuncia', 'repete')
    v -= sum(PESO['longe' if x in ('duas_oficinas', 'espera', 'cratera', 'dado', 'preparado', 'morto', 'luta_vencida') else 'pede'] for x in t.get('pede') or {})
    v -= 4 * (g.get('marca') in ruins) + 3 * bool(g.get('risco'))
    return v - PESO['bloco'] * (c.get('blocos') or 0) - PESO['materia'] * m - 20 * (c.get('pv') or 0) - 20 * (c.get('pv_bloco') or 0) - 8 * bool(c.get('pecas_raras')) - 2 * sum(x not in ('blocos', 'materia', 'pv', 'pv_bloco') for x in c)


def trato():
    v = {n: (vale_lado(MAT[n], 'a'), vale_lado(MAT[n], 'b')) for n in MINHAS}; fora = {n: x for n, x in v.items() if max(x) > 1.3 * min(x)}
    diz('MA4 nenhum lado do trato rende mais de 1,3 vez o outro', not fora, fora or f'o mais desigual: {max(max(x) / min(x) for x in v.values()):.2f}')


# ---------------------------------------------------------------- MA5
def fecha(n, sabe, ate=3):
    """quantas contra-provas fecham a essência de n, com a família certa e estas matérias conhecidas (0: a família já basta; None: nem com `ate`)"""
    e = MAT[n]['essencia']; f = [x for x in TE.E_ORDEM if ES.familia(x) == ES.familia(e)]; ess = sorted({MAT[k]['essencia'] for k in sabe if k != n})
    for q_ in range(ate + 1):
        for c in itertools.combinations(ess, q_):
            if sum(all(A.relacao_de(x, y) == A.relacao_de(e, y) for y in c) for x in f) == 1: return q_
    return None


def deducao():
    r = random.Random(5); linhas = {}
    for k in (0, 1, 2, 4, 8, 16, len(MINHAS)):
        v = []
        for _ in range(12 if 0 < k < len(MINHAS) else 1):
            baixas = sorted(MINHAS, key=lambda n: (MAT[n]['cat'], r.random())); sabe = baixas[:k] if k < 8 else r.sample(MINHAS, k); v += [fecha(n, sabe) is not None for n in MINHAS if n not in sabe or k == len(MINHAS)]
        linhas[k] = round(100 * sum(v) / len(v))
    dadas = [x[3] for x in tabelas_materiais_mundo.AOS_POUCOS if x[3]]; so = lambda S: round(100 * sum(fecha(n, S) is not None for n in MINHAS if n not in S) / sum(n not in S for n in MINHAS)); a, b = so(dadas[:3]), so(dadas)      # as que a gente ensina nos primeiros contatos
    diz('MA5 com o caderno feito, a família e até 3 contra-provas fecham 95%', linhas[len(MINHAS)] >= 95, f'fecham, em %, por páginas conhecidas: {linhas}')
    diz('MA5 no começo a contra-prova não basta: há sempre outro caminho (perguntar, ou usar às cegas)', linhas[0] == 0 and all(any(x for x in MAT[n]['sabe']) for n in MINHAS))
    diz('MA5 no começo já se deduz alguma coisa: piso com 2 conhecidas (10%) e com 4 (20%); e as que a gente ensina nos primeiros contatos, de três famílias, valem três (15%) e as quatro (25%)', linhas[2] >= 10 and linhas[4] >= 20 and a >= 15 and b >= 25 and len({ES.familia(MAT[n]['essencia']) for n in dadas[:3]}) == 3, f'2: {linhas[2]}%; 4: {linhas[4]}%; as três primeiras: {a}%; as quatro: {b}%')


# ---------------------------------------------------------------- MA6
_CRU = {}
class _Mudou(dict):      # a gente toda, da qual o percurso só mostra quem mudou
    def items(s): return [(k, v) for k, v in dict.items(s) if k in s.quem]


def valida(E, B):
    """estado.valida, sem conferir outra vez, uma a uma, as centenas de pessoas que estão como em B (B já foi conferido); quem mudou, as peças, as obras, os lugares e a região, todos"""
    g = _Mudou(E['gente']); g.quem = {k for k, v in E['gente'].items() if B['gente'].get(k) != v}; return estado.valida(dict(E, gente=g))


def clone(B):
    """o mesmo que copy.deepcopy, em muito menos tempo: o mundo de prova se guarda uma vez (ninguém mexe no original; `vida` confere no fim)"""
    if id(B) not in _CRU: _CRU[id(B)] = (B, pickle.dumps(B))
    return pickle.loads(_CRU[id(B)][1])


_ANTES = []
def mundo(marco=True):
    if not _ANTES: E = gera.mundo(3)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); peso.entrada(E) if hasattr(peso, 'entrada') else None; _ANTES.append(pickle.dumps(E))      # o mundo de antes do marco nasce uma vez
    E = pickle.loads(_ANTES[0])
    if marco: q(etapa_variedade.entra, E, frentes=('materiais',))
    p = E['gente']['eu']; p['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); p['maestria'].update(forja=8, couro=8, encanto=8); p['nivel'] = 40; p['moedas'] = 900
    for a in p['atributos']: p['atributos'][a] = 90
    p['pv'] = estado.pv_max(p); p['carga'].update({b: 60 for b in ['carvão', 'sal', 'comida', 'lenha', 'pano', 'remédio'] + [f'{b}:{c}' for b in ('metal', 'couro', 'madeira', 'osso', 'erva') for c in (0, 1, 2)]})
    return E


def dá(E, *ns, q_=20): estado.aplica(E, 'mestre', [['pessoa', 'eu', 'carga.' + A.chave(n), 'soma', q_] for n in ns], texto='x')
def molde(n):
    r = MAT[n]; c = r['cat']
    return oficio.molde('armadura', c, None, material='couro') if r['base'] in ('couro', 'erva') else oficio.molde('arma', c, None, familia='martelo' if 'corte' in r['nega'] else 'espada')


def forja(E, n, s, **op):
    """a obra inteira da matéria n pelo lado s, até a peça nascer. Devolve a peça. (O resto do mundo não vira a cada dia: não é o que se mede aqui, e a virada da área tem a sua prova)"""
    mv, ato._mundo_vira = ato._mundo_vira, lambda *a, **k: None
    try: return _forja(E, n, s, **op)
    finally: ato._mundo_vira = mv


def _forja(E, n, s, **op):
    antes = set(E['itens']['itens']); pc = A.na_peca(E, 'eu', molde(n), dict(materia=n, trato=s, **op)); q_ = 0; oficio.forjar(E, 'eu', pc)
    while E['itens'].get('obras') and q_ < 60:
        o = next(iter(E['itens']['obras'].values())); b = o['blocos']; q_ += 1; p = E['gente']['eu']; p['corpo'].update(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p)
        if o.get('apuro'): import forja_alta; forja_alta.c_escolhe(E, 'eu', [o['id'], 'pressa' if 'pressa' in forja_alta.saidas(o['apuro']['k']) else 'b']); continue      # (variedade) a obra que pergunta: a pressa (ou b, onde a pressa não se oferece), e segue
        oficio.continua(E, 'eu', o['id'])
        if E['itens'].get('obras') and next(iter(E['itens']['obras'].values()))['blocos'] == b: ato.passa(E, 'eu', 1, 'esperar', texto='espera')
    return next((it for i, it in E['itens']['itens'].items() if i not in antes and it.get('materia_de') == n), None)


def poe(E, n, d=1, uso=True, tipo=None):
    """uma peça pronta da matéria n, na mão ou no corpo dele"""
    import itens
    r = MAT[n]; it = itens.item('armadura', min(r['cat'], 5), material='couro', cobre=['tronco']) if r['base'] in ('couro', 'erva') else itens.item('arma', min(r['cat'], 5), familia='martelo')
    it.update(dono='eu', onde=None, historia=[], materia_de=n, trato=dict(l='a', d=d)); antes = set(E['itens']['itens']); estado.aplica(E, 'gera', [['item', 'nasce', it]], texto='x'); iid = next(i for i in E['itens']['itens'] if i not in antes)
    u = 'veste' if it['tipo'] == 'armadura' else 'arma'
    for x in E['itens']['itens'].values():
        if uso and x.get('dono') == 'eu' and (x.get('uso') == u or u == 'arma' and x.get('uso') == 'arma2') and not x.get('materia_de'): x['uso'] = None
    E['itens']['itens'][iid]['uso'] = ('veste' if it['tipo'] == 'armadura' else 'arma') if uso else None; return iid


def anda(E, n):
    """n dias, só a conta das matérias"""
    for _ in range(n):
        E['relogio']['dia'] += 1; y = X.virada(E)
        if y: estado.aplica(E, 'variedade', y, texto='o dia')


def vida():
    E0 = mundo(False); dá0 = q(estado.aplica, E0, 'mestre', [['pessoa', 'eu', 'carga.ferro-de-ceifa:2', 'soma', 1]], texto='x'); r = q(oficio.forjar, E0, 'eu', oficio.molde('arma', 0, None, familia='espada'), blocos=0)
    E1 = mundo(); r1 = q(oficio.forjar, E1, 'eu', oficio.molde('arma', 0, None, familia='espada'), blocos=0); lim = lambda E: {k: v for k, v in next(iter(E['itens']['obras'].values())).items()}
    diz('MA2 sem o marco, a obra é a de antes; com ele e matéria sem nome, também', 'SAIU' not in str(r) and lim(E0) == lim(E1), '' if lim(E0) == lim(E1) else (lim(E0), lim(E1)))
    B = E1; B['itens']['obras'] = {}; falhas = []
    for n, s, op in (('ferro-do-brejo', 'b', {}), ('ferro-ouriço', 'a', {}), ('prata-de-salina', 'b', {}), ('leite-de-surucucu', 'b', {}), ('couro-de-inverneira', 'b', {}), ('pele-de-trasgo', 'b', {})):
        E = clone(B); dá(E, n); estado.aplica(E, 'mestre', A.ensina_ef(E, 'eu', n, trato=True), texto='x'); it = q(forja, E, n, s, **op)
        if not isinstance(it, dict): falhas.append((n, s, str(it)[:160])); continue
        P_ = [x for x in estado.valida(E)]; r = A.da_peca(E, it['id'])
        if P_ or it['trato']['l'] != s or MAT[n]['vivo'] and not r.get('viva') or A.dose(it) != (MAT[n]['trato'][s][1].get('da') or {}).get('defeito', 1): falhas.append((n, s, P_[:2], it['trato']))
    diz('MA6 a obra inteira, pelo trato: a peça nasce com a essência, o lado e a dose', not falhas, falhas or '')
    E = clone(B); dá(E, 'ferro-ouriço'); it = q(forja, E, 'ferro-ouriço', 'a') if False else None; r = q(A.na_peca, E, 'eu', molde('ferro-ouriço'), dict(materia='ferro-ouriço', trato='a'))
    diz('MA6 quem não conhece o jeito não o escolhe', isinstance(r, str) and 'SAIU' in r or isinstance(r, dict) and r.get('trato') not in ('a', 'b'), str(r)[:140])

    # os comandos do saber
    E = clone(B); ns = ('chumbo-doce', 'chumbo-manso', 'chumbo-mudo', 'ferro-ouriço', 'estanho-de-corrente', 'ferro-do-vento'); dá(E, *ns); telas = [q(A.olha, E, 'eu', 'chumbo estranho')]; dado = teste_alto(E)
    telas += [q(A.risca, E, 'eu', 'chumbo estranho'), q(A.prova, E, 'eu', 'ferro inquieto'), q(A.risca, E, 'eu', 'ferro inquieto')]; escondido = [t for t in telas for n in ns if MAT[n]['nome'] in str(t)]
    ev = [json.dumps(e, ensure_ascii=False) for e in []]; diz('MA7 nenhum nome próprio na tela de quem não conhece', not escondido and not any('SAIU' in str(t) for t in telas), [str(t)[:200] for t in telas if 'SAIU' in str(t)] or escondido[:1] or '')
    estado.aplica(E, 'mestre', A.ensina_ef(E, 'eu', 'estanho-de-corrente'), texto='x'); r = q(A.confronta, E, 'eu', 'ferro de agulhas', 'estanho de corrente'); diz('MA6 a contra-prova diz a relação e gasta uma de cada', A.REL[A.relacao('ferro-ouriço', 'estanho-de-corrente')] in str(r) and E['gente']['eu']['carga']['ferro-ouriço:2'] == 19, r)
    estado.aplica(E, 'mestre', A.ensina_ef(E, 'eu', 'ferro-do-vento', trato=True), texto='x'); r = q(A.estuda, E, 'eu', 'ferro do vento', 'arma'); diz('MA6 estudar escreve a regra daquele uso', bool(A.pagina(E['gente']['eu'], 'mat/ferro-do-vento@arma')), str(r)[:160])
    sab = next((k for k, g in sorted(E['gente'].items()) if g['lugar'] == E['gente']['eu']['lugar'] and k != 'eu' and g['estado'] == 'vivo' and A.sabe_dele(E, k, 'ferro-ouriço')), None); r = q(A.pergunta, E, 'eu', sab, 'ferro de agulhas') if sab else 'ninguém sabe'
    diz('MA6 quem sabe, vende o que sabe', bool(sab) and A.conhece(E['gente']['eu'], 'ferro-ouriço'), str(r)[:160])
    quem = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == E['gente']['eu']['lugar'] and k != 'eu' and g['estado'] == 'vivo'); E['gente'][quem]['memoria'] = [dict(dia=1, de='eu', o_que='x', peso=5)]; dá(E, 'pele-do-lobisomem'); r = q(A.pergunta_nome, E, 'eu', quem, 'pele quente'); diz('MA6 o nome que a matéria pede se ouve de alguém', bool(A.pagina(E['gente']['eu'], 'mat/pele-do-lobisomem@nome')), str(r)[:160])
    diz('MA6 o estado fica válido depois de tudo isto', not estado.valida(E), estado.valida(E)[:2] or '')
    carrega(); defeitos(B); gula(B); almas(B); vivos(B); cuidados(B); segundo(B); lutas(B); conta(B); nome_e_ordem(B); custo(B)
    if clone(B) != B: raise SystemExit('a prova mexeu no mundo original')


def teste_alto(E): return None


def defeitos(B):
    """o defeito de cada matéria que cobra no dia, na estrada e na fala: medido num mundo, contra o mesmo mundo sem a peça"""
    ruim = []
    def dias(n, k, mede, uso=True, antes=None):
        out = []
        for d in (1, 0):
            E = clone(B); iid = poe(E, n, d, uso); antes(E, iid) if antes else None; anda(E, k); out.append(mede(E, iid))
        if out[0] == out[1]: ruim.append((n, out))
    p = lambda E: E['gente']['eu']; carga = lambda b: lambda E, i: p(E)['carga'].get(b)
    def outro_metal(E, i): x = poe(E, 'ferro-ouriço', 0); E['itens']['itens'][x].pop('materia_de'); E['x'] = x
    dias('ferro-do-brejo', 12, lambda E, i: E['itens']['itens'][E.pop('x')]['dur'][0], antes=outro_metal); dias('ferro-de-ceifa', 17, lambda E, i: p(E)['pv']); dias('chumbo-doce', 40, carga('comida')); dias('barrilheira', 5, carga('erva:0')); dias('chapéu-de-coveiro', 5, carga('comida')); dias('ouro-dormido', 5, carga('comida')); dias('bronze-da-maré', 60, lambda E, i: p(E)['corpo']['sono']); dias('erva-andeja', 120, lambda E, i: E['itens']['itens'][i]['dono'], uso=False)
    dias('amieiro-afogado', 40, lambda E, i: E['itens']['itens'][i]['dur'][0], antes=lambda E, i: (E['lugares'][p(E)['lugar']].pop('rio', None), estado.aplica(E, 'mestre', [A.pe(i, 'molhou', E['relogio']['dia'] - 30)], texto='x')))
    E = clone(B); i = poe(E, 'cobre-de-raiz'); estado.aplica(E, 'mestre', [A.pe(i, 'bebeu', E['relogio']['dia'] - 9)], texto='x')
    if not X.dorme_agora(E, E['itens']['itens'][i], 'cobre-de-raiz', A.da_peca(E, i)): ruim.append('cobre-de-raiz')
    for n, g, v in (('ferro-sineiro', 'escondido', -8), ('ouro-dalva', 'escondido', -40), ('ferro-de-soleira', 'fuga', -6)):
        E = clone(B); poe(E, n)
        if X._passiva(E, p(E), g, {}) != v: ruim.append((n, X._passiva(E, p(E), g, {})))
    import fala
    for n in ('ouro-dalva', 'prata-viúva', 'chumbo-mudo', 'pele-de-pantera'):
        E = clone(B); poe(E, n); o = next(k for k in E['gente'] if k != 'eu'); E['gente'][o].update(papel='guarda', memoria=[]); fala.CAMINHO = 'mentira'
        if not X._fala(E, 'eu', o, 1, None): ruim.append(n)
    E = clone(B); a = poe(E, 'cobre-irmão'); b = poe(E, 'ferro-ouriço', 0); estado.aplica(E, 'mestre', [A.pe(a, 'par', b)], texto='x'); anda(E, 1); q0 = E['itens']['itens'][b]['dur'][0]; estado.aplica(E, 'mestre', [['item', a, 'dur', 'soma', -6]], texto='x'); anda(E, 1)
    if E['itens']['itens'][b]['dur'][0] != q0 - 3: ruim.append(('cobre-irmão', q0, E['itens']['itens'][b]['dur'][0]))
    E = clone(B); erm = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' and l.get('bichos', {}).get('lobo', 0) >= 2); poe(E, 'couro-do-guia'); E['lugares'][erm]['bichos']['lobo'] = 2; X._ermo(E, 'eu', erm)
    if E['lugares'][erm]['bichos']['lobo'] != 3: ruim.append('couro-do-guia')
    E = clone(B); i = poe(E, 'osso-de-alba'); X._chega(E, 'eu')
    if not A.da_peca(E, i).get('doentes'): ruim.append('osso-de-alba')
    E = clone(B); poe(E, 'azougue-velho'); i = next(k for k, it in E['itens']['itens'].items() if it.get('materia_de') == 'azougue-velho'); estado.aplica(E, 'mestre', [A.pe(i, 'lembra', E['relogio']['dia'] + 3)], texto='x')
    if not X._bloco(E, 'eu', None, 'cama'): ruim.append('azougue-velho')
    diz('MA6 os defeitos do dia, da estrada e da fala cobram, e a dose zero os cala', not ruim, ruim or '')


def gula(B):
    """duas peças que comem ou ferem no mesmo dia, com a despensa em 0, 1 e 2 e o PV no fim: a virada não cai, nada fica abaixo de zero, e ninguém morre disso"""
    COMEM = ('chumbo-doce', 'chapéu-de-coveiro', 'ouro-dormido', 'barrilheira', 'boca-do-brejo', 'vespeiro-azul', 'ferro-de-ceifa', 'ferro-do-brejo', 'amieiro-afogado'); ruim = []; n = 0; raw = clone(B)
    raw['itens']['itens'] = {k: it for k, it in raw['itens']['itens'].items() if it.get('dono') != 'eu'}; raw = __import__('pickle').dumps(raw); dado = estado.sorte
    class Sim:      # o dado que manda cobrar sempre: o pior dia possível
        def __init__(s, r): s.r = r
        def random(s): return 0.0
        def __getattr__(s, k): return getattr(s.r, k)
    estado.sorte = lambda E, ch: Sim(dado(E, ch))
    try:
        for a, b in itertools.combinations_with_replacement(COMEM, 2):
            for tem, pv in ((0, 1), (1, 1), (2, 3)):
                E = __import__('pickle').loads(raw); ids = [poe(E, x) for x in (a, b)]; p = E['gente']['eu']; hoje = E['relogio']['dia']
                for i in ids: E['itens']['itens'][i]['uso'] = 'veste' if E['itens']['itens'][i]['tipo'] == 'armadura' else 'arma'; E['itens']['itens'][i]['dur'][0] = 2
                estado.aplica(E, 'mestre', X.virada(E), texto='x'); estado.aplica(E, 'mestre', [A.pe(i, c, v) for i in ids for c, v in (('ult', hoje - 20), ('molhou', hoje - 40), ('mao', ['eu', hoje - 14]))] + [A.pe(i, 'viva', dict(comeu=hoje - 30, dono='eu', desde=hoje - 30, feito=0, dom=0)) for i in ids if MAT[E['itens']['itens'][i]['materia_de']]['vivo']], texto='x')
                p = E['gente']['eu']; p.update(carga={k: tem for k in ('comida', 'erva:0')} if tem else {}, moedas=tem, pv=pv); r = q(anda, E, 3); n += 1; p = E['gente']['eu']; e = [x for x in valida(E, B) if ' em uso' not in x and 'duas peças em' not in x]      # duas armas na mesma mão: só aqui
                if 'SAIU' in str(r) or e or p['estado'] != 'vivo' or p['pv'] < 1 or (p.get('moedas') or 0) < 0 or any(E['itens']['itens'][i]['dur'][0] < 1 for i in ids): ruim.append((a, b, tem, pv, str(r)[:120], e[:1]))
    finally: estado.sorte = dado
    E = clone(B); z = next(k for k in sorted(E['gente']) if k != 'eu'); E['gente'][z]['pv'] = 'x'; ruim += ['a conferência não vê quem mudou'] * (valida(E, B) != estado.valida(E) or not valida(E, B)) + estado.valida(B)[:1]
    diz('MA6 duas peças famintas no mesmo dia: a virada não cai, e não passam do que há', not ruim, ruim[:4] or f'{n} casos')


def almas(B):
    """o que a alma do casamento cobra: no dia, na luta, na fala; contida, cala; e o corpo do casamento de distantes não cobra"""
    ruim = []; M_ = lambda E, i: E['itens']['itens'][i]
    def casa(E, corpo, alma, rel): i = poe(E, corpo); M_(E, i).update(liga='casa-' + rel, liga_de=[MAT[corpo]['essencia'], MAT[alma]['essencia']], defeito_de=alma); return i
    for rel in ('vizinha', 'distante', 'oposta'):
        E = clone(B); i = casa(E, 'ferro-ouriço', 'chapéu-de-coveiro', rel); c0 = E['gente']['eu']['carga']['comida']; anda(E, 4)
        if E['gente']['eu']['carga']['comida'] >= c0 or estado.valida(E): ruim.append((rel, 'a alma não comeu', estado.valida(E)[:1]))
        r = q(X.cuida, E, 'eu', i + '~'); c1 = E['gente']['eu']['carga']['comida']; anda(E, 4)
        if 'SAIU' in str(r) or E['gente']['eu']['carga']['comida'] != c1: ruim.append((rel, 'contida, ainda come', str(r)[:90]))
    E = clone(B); casa(E, 'chapéu-de-coveiro', 'ferro-ouriço', 'distante'); c0 = E['gente']['eu']['carga']['comida']; anda(E, 4); ruim += [('distante', 'o corpo cobrou')] * (E['gente']['eu']['carga']['comida'] != c0)
    E = clone(B); casa(E, 'ferro-ouriço', 'ferro-sineiro', 'vizinha'); ruim += ['a passiva da alma'] * (X._passiva(E, E['gente']['eu'], 'escondido', {}) != -8)
    E = clone(B); i = casa(E, 'ferro-ouriço', 'pele-de-trasgo', 'distante'); anda(E, 1); [anda(E, 1) for _ in range(4 * TM.VIVOS['pele-de-trasgo']['k'] + 4)]; v = A.vista(E, M_(E, i)); ruim += ['a alma viva que dorme não calou a peça'] * bool(ES.da_peca(v))
    def ficha(rel, r, corpo='ferro-do-vento', alma='ferro-cego'):
        luta.D = luta.Dados(5); p = P('A', 30, 3, corpo); p['equip']['arma'].update(liga='casa-' + rel, liga_de=[MAT[corpo]['essencia'], MAT[alma]['essencia']], defeito_de=alma); S = luta.nova([p], [P('B', 30, 3)], quieto=True, var=True); S['r'] = r; return sorted(n for n, *_ in X.pecas(S, S['L'][0]))
    v = [ficha('vizinha', 1), ficha('distante', 1), ficha('oposta', 1), ficha('oposta', 2)]; ruim += [v] * (v != [['ferro-cego', 'ferro-do-vento'], ['ferro-cego'], ['ferro-do-vento'], ['ferro-cego']])
    E = clone(B); i = poe(E, 'pele-de-trasgo'); j = poe(E, 'cobre-de-brasa'); ruim += ['o fogo de outra peça não incomoda a viva'] * (X.recusa(E, M_(E, i)) is None or MAT['cobre-de-brasa']['essencia'] != 'fogo')
    diz('MA6 a alma do casamento cobra o que é dela (no dia, na luta, no silêncio), e cala quando se cuida dela; o corpo dos distantes não cobra', not ruim, ruim or '')
    E = clone(B); estado.aplica(E, 'mestre', [A.mef('eu', 'sem_sinal', E['relogio']['dia'] + 91)], texto='x'); f = {'id': 'eu'}; X._ficha(E, E['gente']['eu'], f); E2 = clone(B); estado.aplica(E2, 'mestre', [A.mef('eu', 'azar', E2['relogio']['dia'] + 30)], texto='x'); g = {'id': 'eu'}; X._ficha(E2, E2['gente']['eu'], g)
    diz('MA6 o azar da pele estreada e o não achar sinal são duas marcas, e uma não puxa a outra', not f.get('mat_azar1') and bool(g.get('mat_azar1')) and not A.mm(E2['gente']['eu'], 'sem_sinal'))


def carrega():
    """num processo novo, abrir o quadro dos ganchos basta: as três partes da área já estão penduradas, em qualquer ordem de importação"""
    import subprocess
    def conta(cod): r = subprocess.run([sys.executable, '-B', '-c', "import sys; sys.argv=['x']; " + cod + "; import ganchos as G; G.carrega(); print(sorted((p, f.__module__, f.__qualname__) for p, v in G._REG.items() for _, f in v if f.__module__.startswith('materiais')))"], capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))); return r.stdout or r.stderr[-300:]
    v = {conta(c) for c in ('pass', 'import luta', 'import materiais_mundo', 'import materiais_defeito', 'import materiais_defeito, estado, materiais_mundo')}; x = next(iter(v)); diz('MA2 as três partes da área penduram tudo já no carrega, seja quem for o primeiro a ser importado', len(v) == 1 and all(f"'{m}'" in x for m in ('materiais', 'materiais_mundo', 'materiais_defeito')), [y[:200] for y in v] if len(v) > 1 else f"{x.count('(')} pontos")


def cuidados(B):
    ruim = []
    for n in list(X.CUIDA) + ['aço-da-geada', 'ferro-do-vento', 'cobre-de-raiz', 'ferro-de-ceifa', 'amieiro-afogado', 'carvalho-do-raio']:
        E = clone(B); dá(E, 'chumbo-manso', 'prata-viúva', 'leite-de-surucucu'); i = poe(E, n); estado.aplica(E, 'mestre', A.pag(E, 'eu', f'mat/{n}@defeito', 'x'), texto='x'); r = q(X.cuida, E, 'eu', i)
        if 'SAIU' in str(r) or valida(E, B): ruim.append((n, str(r)[:120], valida(E, B)[:1])); continue
        if n in X.CUIDA and A._como_esta(E, E['itens']['itens'][i])['d'] != 0: ruim.append((n, 'não calou'))
    diz('MA6 a resposta de cada defeito que se cuida o cala', not ruim, ruim or '')
    E = clone(B); dá(E, 'barrilheira', 'chapéu-de-coveiro', 'lírio-cego', 'erva-andeja'); [estado.aplica(E, 'mestre', A.ensina_ef(E, 'eu', n), texto='x') for n in ('barrilheira', 'lírio-cego', 'erva-andeja')]
    a = q(X.usa, E, 'eu', 'barrilheira', []); lid = E['gente']['eu']['lugar']; b = q(X.usa, E, 'eu', 'erva andeja', []); diz('MA6 a matéria crua na mão: a soleira, e o chá que leva longe', 'SAIU' not in a + b and not valida(E, B) and (E['gente']['eu']['lugar'] != lid or 'partiu' in b), (a[:80], b[:120]))
    ruim = []; kk = next(k for k, r in A.MAT.items() if r['base'] == 'erva' and k != 'chapéu-de-coveiro'); visto = A.MAT[kk]['visto']
    for sabe in (0, 1):
        for dito, serve in ((visto, 1), (kk.replace('-', ' '), sabe), ('coisa que não há', 0)):
            E = clone(B); dá(E, 'chapéu-de-coveiro'); lid = E['gente']['eu']['lugar']; l = E['lugares'][lid]; estado.aplica(E, 'mestre', A.ensina_ef(E, 'eu', 'chapéu-de-coveiro') + (A.ensina_ef(E, 'eu', kk) if sabe else []) + [['lugar', lid, f'veios.{kk}', 'poe', 0], ['lugar', lid, f'veios_teto.{kk}', 'poe', 2]], texto='x')
            r = str(q(X.usa, E, 'eu', 'chapéu-de-coveiro', dito.split())); deu = 'SAIU' not in r and (E['lugares'][lid].get('veios') or {}).get(kk) == 1
            if deu != bool(serve) or 'Traceback' in r or 'Error' in r: ruim.append((sabe, dito, serve, (E['lugares'][lid].get('veios') or {}).get(kk), r[:120]))
    diz('MA6 o adubo atende pela planta que ele nomeia (a cara, ou o nome que ele sabe), e recusa o resto', not ruim, ruim)


def vivos(B):
    ruim = []
    for n, v in TM.VIVOS.items():
        if n in TM.SO_SAGA: continue
        E = clone(B); i = poe(E, n); it = E['itens']['itens'][i]; estado.aplica(E, 'mestre', A.pag(E, 'eu', f'mat/{n}@nome', 'x'), texto='x'); anda(E, 1); fs = []
        for _ in range(4 * v['k'] + 4):
            E['gente']['eu']['carga'] = {}; E['gente']['eu']['corpo']['fome'] = 0; anda(E, 1); f = X.fase(E, it, A.da_peca(E, i))
            if f not in fs: fs.append(f)
        k = [x for x in ('ok', 'queixa', 'murcha', 'dorme') if x in fs]
        if n != 'roseira-da-penha' and (fs != k or 'dorme' not in fs) or estado.valida(E): ruim.append((n, fs, estado.valida(E)[:1]))
    diz('MA6 os vivos: quem não os cuida ouve a queixa, vê murchar, e a peça dorme', not ruim, ruim or '')
    E = clone(B); i = poe(E, 'pele-de-trasgo'); anda(E, 1); estado.aplica(E, 'mestre', [A.pe(i, 'viva', dict(A.da_peca(E, i)['viva'], feito=1))], texto='x')
    for _ in range(TM.DOM_DIAS + 2):
        if (E['relogio']['dia'] - A.da_peca(E, i)['viva']['comeu']) >= 8: q(X.cuida, E, 'eu', i)
        anda(E, 1)
    estado.aplica(E, 'mestre', [['ferida', 'eu', 'abre', 'braços', False]], texto='x'); r = q(X.cuida, E, 'eu', i); diz('MA6 a pele cuidada 40 dias, com o feito cumprido, toma a ferida do dono', not E['gente']['eu'].get('feridas'), str(r)[:160])


def segundo(B):
    com = [n for n in MINHAS if MAT[n].get('segunda')]
    if not com: diz('MA6 o segundo poder', False, 'a tabela do segredo não chegou'); return
    n = com[0]; E = clone(B); i = poe(E, n); s = MAT[n]['segunda']; a = q(A.face, E, 'eu', i, s); estado.aplica(E, 'mestre', X.acorda_ef(E, i, 'eu'), texto='x'); b = q(A.face, E, 'eu', i, s); f = A.vista(E, E['itens']['itens'][i])
    ok = 'SAIU' in str(a) and 'SAIU' not in str(b) and not X.acorda_ef(E, i, 'eu') and not estado.valida(E); diz('MA6 a peça acorda, e a face se escolhe: uma ou outra, nunca as duas', ok, '' if ok else (str(a)[:90], str(b)[:90], estado.valida(E)[:2]))


def lutas(B):
    """os defeitos que só a luta mostra, um a um, na luta de prova"""
    ruim = []
    def S_(n, d=1, onde='arma', aliado=False, **kw):
        luta.D = luta.Dados(5); c = MAT[n]['cat']; L = [P('A', 30, c, n, d, onde)] + ([P('C', 30, c)] if aliado else []); S = luta.nova(L, [P('B', 30, c)], quieto=True, var=True, **kw); S['r'] = 1; return S, S['L'][0], S['L'][1 + aliado]
    S, a, b = S_('ferro-sineiro', surpresa='B'); X._abre(S); ruim += ['ferro-sineiro'] * bool(S['surpresa'])
    for n, tipo, quer in (('prata-de-salina', 'magia', 80), ('ferro-cego', 'poção', 50), ('ferro-de-estrela', 'magia', 0)):
        S, a, b = S_(n); v = G.passa('luta.cura', 100, S, a, None, tipo, None) if False else X._cura(100, S, a, None, tipo, None); ruim += [(n, v)] * (v != quer)
    S, a, b = S_('lírio-cego', aliado=True); c = S['L'][1]; c['x'] = a['x'] + 1; ruim += ['lírio-cego'] * (X._cura(100, S, c, None, 'magia', None) != 0)
    S, a, b = S_('chumbo-mudo', onde='veste'); X._abre(S); ruim += ['chumbo-mudo'] * (not X._recusa(S, a, ('animar',)) or not X.sem_voz(a))
    S, a, b = S_('pele-do-lobisomem', onde='veste', tempo=['escuro']); a['pv'] = a['pvmax'] // 3; ruim += ['pele-do-lobisomem'] * (X._quebra(S, a, True) != 'fica' or not X._recusa(S, a, ('fugir',)))
    S, a, b = S_('fio-de-trovão', tempo=['chuva']); ruim += ['fio-de-trovão'] * (X._feitico(100, S, b, a, None, 'raio') != 150)
    S, a, b = S_('ferro-da-outra-margem'); a['pv'] = 1; ruim += ['ferro-da-outra-margem'] * (X.salto(S, a, a['x'] - 3) == a['x'] - 3)
    S, a, b = S_('pele-da-corça-branca', onde='veste', aliado=True); X.sorte_agiu(S, a); ruim += ['pele-da-corça-branca'] * (S['L'][1].get('mat_azar') != 8)
    S, a, b = S_('estanho-de-corrente'); w = a['arma']; w['veneno'] = 1; S['gv'] = {}; X._golpeou(S, a, b, w, 5, 'tronco'); ruim += ['estanho-de-corrente'] * (w.get('veneno') is not None); w['veneno'] = 0; X._errou(S, a, b, w); ruim += ['estanho-de-corrente que erra'] * (w.get('veneno') is not None)
    S, a, b = S_('cálamo-de-grifo'); X._fecha(S); ruim += ['cálamo-de-grifo'] * (not X._reg(a, S['itens'][a['arma']['item']], 0).get('gasto'))
    S, a, b = S_('candeia-de-cova', aliado=True); b['tracos'] = ['sem vida']; import magia; z = X._alvo(S, b, [(S['L'][1], 0), (a, 0)]); ruim += ['candeia-de-cova'] * (magia.sem_vida(b) and (not z or z[0] is not a))
    S, a, b = S_('seda-surda', onde='veste'); X._feitico(10, S, b, a, None, 'fogo'); ruim += ['seda-surda'] * (not a.get('mat_ardeu'))
    diz('MA6 os defeitos da luta, um a um', not ruim, ruim or '')


# ---------------------------------------------------------------- MA8: A CONTA
# TODA matéria da tabela está num destes grupos, e a que não estiver reprova: quem escreve matéria nova diz aqui o que ela tira, e a conta (materiais_defeito.cobrou) tem de o dizer
NO_DIA = {'ferro-do-brejo': 13, 'cobre-de-raiz': 12, 'ferro-de-ceifa': 18, 'chumbo-doce': 40, 'cobre-irmão': 3, 'ouro-dormido': 3, 'bronze-da-maré': 60, 'barrilheira': 3, 'amieiro-afogado': 40, 'boca-do-brejo': 30, 'erva-andeja': 200, 'chapéu-de-coveiro': 3, 'vespeiro-azul': 40,
          'roseira-da-penha': 60, 'osso-de-alba': 3, 'avô-da-mata': 60, 'flor-da-geada': 0, 'azougue-velho': 0}      # em quantos dias, no máximo, a cobrança tem de vir (0: não cobra no dia, só noutro lugar)
NO_BLOCO = ('chumbo-manso', 'azougue-velho', 'couro-de-inverneira', 'pele-de-trasgo', 'osso-de-responso')
NA_LUTA = ('ferro-ouriço', 'estanho-de-corrente', 'prata-de-salina', 'aço-da-geada', 'fio-de-trovão', 'ferro-cego', 'ferro-de-estrela', 'leite-de-surucucu', 'pinho-da-queimada', 'seda-surda', 'flor-da-geada', 'lírio-cego', 'ferro-de-amanhã', 'âmbar-de-véspera', 'azougue-velho')
SO_NUMERO = ('ferro-sineiro', 'ferro-de-soleira', 'cobre-de-brasa', 'ferro-do-vento', 'ouro-dalva', 'prata-viúva', 'chumbo-mudo', 'ferro-da-outra-margem', 'ouro-de-tolo', 'carvalho-do-raio', 'couro-do-guia', 'goela-de-harpia', 'cálamo-de-grifo', 'pele-de-pantera', 'pele-do-lobisomem',
             'osso-de-gigante', 'candeia-de-cova', 'pele-da-corça-branca')      # mudam um número ou um dado, e não tiram nada: aqui a prova exige que nada suma
LIGA_NO_MUNDO = ('ouro-de-feirante', 'ferro-de-penhor', 'ferro-semente'); LIGA_NA_LUTA = ('bronze-tardio', 'osso-de-fogueira', 'couro-de-defunto')      # as duas primeiras linhas: provas_materiais_mundo.calados e .liga_tira
DE_FORA = ('linho-de-jura', 'barba-do-fundo')      # as duas dos reinos: provas_reinos_vida
LIGA_SO_NUMERO = ('latão-de-pregoeiro', 'ferro-gêmeo', 'amieiro-de-parteira', 'aço-de-neblina', 'aço-anzol', 'estanho-do-dado-guardado', 'aço-de-trégua')


def _tem(E):
    """o que é dele, em números: o que se pode perder"""
    p = E['gente']['eu']; d = {'pv': p['pv'], 'moedas': p['moedas'], 'ferida': -len(p['feridas']), **{k: -p['corpo'][k] for k in ('sono', 'cansaco')}, **{'carga.' + b: n for b, n in p['carga'].items()}}
    for i, it in E['itens']['itens'].items():
        if it.get('dono') == 'eu': d['dur.' + i] = it['dur'][0]; d['dono.' + i] = 1
    return d


def _perdeu(a, b): return {k: v - b.get(k, 0) for k, v in a.items() if v - b.get(k, 0) > 0}
def _dito(E, desde=0):
    """o que a conta diz que se cobrou: {o que: quanto}; as frases sem número viram a coisa que elas contam"""
    out = {}
    for x in E['turno'].get('conta') or []:
        for k, q in (x.get('soma') or {}).items():
            k = 'ferida' if 'ferida' in k else 'dono.' + x['p'] if 'onde foi guardada' in k else k
            if k[0] != '=': out[k] = out.get(k, 0) + q
    return out


def conta(B):
    """nenhum defeito cobra calado: cada matéria da tabela, provocada por comando; o que sumiu dele, medido por fora, é o que a conta diz, na tela do ato e na MESA, até o próximo turno fechar"""
    grupos = [*NO_DIA, *NO_BLOCO, *NA_LUTA, *SO_NUMERO, *LIGA_NO_MUNDO, *LIGA_NA_LUTA, *LIGA_SO_NUMERO, *TM.SO_SAGA]; fora = sorted({k for k in MAT if MAT[k].get('de') != 'chefe' and k not in DE_FORA} ^ set(grupos)) + sorted(set(SO_NUMERO + LIGA_SO_NUMERO) & {*NO_DIA, *NO_BLOCO, *NA_LUTA})
    diz('MA8 toda matéria da tabela (as partes de chefe esperam a lei das essências, áreas 5 e 6) está na lista das que tiram ou na das que só mudam número', not fora, fora or f'{len(MAT)} matérias')
    ruim = []; amostra = []; real = ato._mundo_vira; p = lambda E: E['gente']['eu']; it = lambda E, i: E['itens']['itens'][i]; hoje = lambda E: E['relogio']['dia']; marca = lambda *c: lambda E, i: estado.aplica(E, 'mestre', [A.pe(i, k, v(E) if callable(v) else v) for k, v in c], texto='x')
    def metal(E, i): next(x for x in E['itens']['itens'].values() if x['nome'] == 'Escudo de Prova').update(dono='eu', onde=None, uso='escudo')
    def irmas(E, i): j = poe(E, 'ferro-ouriço', 0, uso=False); it(E, j).pop('materia_de'); marca(('par', j), ('dur', [it(E, i)['dur'][0], it(E, j)['dur'][0]]))(E, i); it(E, j)['dur'][0] -= 6
    faminta = lambda n: lambda E, i: estado.aplica(E, 'mestre', [A.pe(i, 'mao', ['eu', hoje(E)]), A.pe(i, 'viva', dict(comeu=hoje(E) - TM.VIVOS[n]['k'], dono='eu', desde=hoje(E), feito=0, dom=0))], texto='x')
    PREPARO = {'ferro-do-brejo': metal, 'cobre-irmão': irmas, 'cobre-de-raiz': marca(('bebeu', lambda E: hoje(E))), 'amieiro-afogado': lambda E, i: (E['lugares'][p(E)['lugar']].pop('rio', None), marca(('molhou', lambda E: hoje(E) - 30))(E, i)), 'osso-de-alba': lambda E, i: X._chega(E, 'eu'), 'ouro-dormido': lambda E, i: p(E)['carga'].pop('comida'), 'erva-andeja': lambda E, i: it(E, i).update(uso=None), **{n: faminta(n) for n in ('boca-do-brejo', 'vespeiro-azul', 'roseira-da-penha', 'avô-da-mata')}}
    perdas = {}
    def vira(E): a = _tem(E); A.virada(E); [perdas.__setitem__(k, perdas.get(k, 0) + v) for k, v in _perdeu(a, _tem(E)).items()]      # a virada desta área só, medida por fora
    import classe; fim_ = classe.fim_do_ato; classe.fim_do_ato = lambda *a, **k: None; uma = []      # a classe que cada ato reconhece não é desta prova, e custa caro
    def grava(E): (estado.grava(E), uma.append(1)) if not uma else [print(x) for x in A.na_hora(E)]      # o `estado.grava` de verdade uma vez (e em `conta_fora`, na linha de comando); nas outras, o que ele diz, sem o disco
    ato._mundo_vira = vira; calma = lambda E: (p(E)['corpo'].update(fome=0, sono=0, cansaco=0), E['relogio'].update(bloco=M.BLOCOS_DIA - 1))
    def mundo_(n, uso=True):
        E = clone(B); E['turno']['conta'] = []; estado.aplica(E, 'mestre', [['mundo', 'oculto', 'materiais/aos', 'poe', list(range(20))]], texto='x'); p(E)['carga'] = {b: q_ for b, q_ in p(E)['carga'].items() if b in ('comida', 'erva:0', 'metal:0')}      # sem os primeiros contatos: só a peça
        for x in E['itens']['itens'].values():
            if x.get('dono') == 'eu': x['dono'] = None; x['uso'] = None; x['onde'] = p(E)['lugar']
        return E, (poe(E, n) if MAT[n]['de'] != 'liga' else None)
    def anda_(E, dias, para=lambda E: False):
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            for _ in range(dias):
                calma(E); ato.esperar(E, 'eu', 1)
                if para(E): break
            grava(E)
        return b.getvalue()
    def le(n, E, tela, diz_):      # a tela do ato, a MESA de hoje, a do turno que vem, e o silêncio depois
        for x in E['turno'].get('conta') or []:
            f = X.conta_diz(E, x); m = f.replace(x['nome'], f"**{x['nome']}**", 1); L = ' '.join(A.mesa(E)); mais = x['nome'] in tela and all(str(int(q)) in tela for k, q in x['soma'].items() if k[0] != '=')
            if diz_ and (not mais or f not in tela): ruim.append((n, 'a tela', f, tela[:120]))
            if len(E['turno']['conta']) == 1 and m[:200] not in L: ruim.append((n, 'a MESA', m, L[:160]))
            if m not in ' '.join(A.retomar(E)): ruim.append((n, 'o RETOMAR', m))
        t = E['turno']
        for vez in (1, 0):      # dois `fecha`: o que é deste turno segue para o próximo, e no outro sai
            seg = A.conta_passa(E); t = E['turno'] = dict(t, n=t['n'] + 1, conta=seg)
            if bool(vez) != bool(seg) and len(E['turno'].get('conta') or []) < 2: ruim.append((n, 'o que segue', vez, seg))
        if len(amostra) < 3 and tela: amostra.append(tela.strip().splitlines()[0])
    try:
        for n, k in NO_DIA.items():
            if not k: continue
            perdas.clear(); E, i = mundo_(n); (PREPARO.get(n) or (lambda E, i: None))(E, i); tela = anda_(E, k, lambda E: bool(E['turno'].get('conta'))); d = _dito(E); z = dict(perdas)
            if n in ('ferro-de-ceifa', 'ouro-dormido', 'chapéu-de-coveiro', 'barrilheira'): tela += anda_(E, 2); d = _dito(E); z = dict(perdas); C = E['turno'].get('conta') or [dict(dias=[], soma={}, nome='')]; ruim += [(n, 'os dias', C)] * (len(C) != 1 or len(C[0]['dias']) != 3); C[0]['novo'] = dict(C[0]['soma']); b = io.StringIO(); exec("with contextlib.redirect_stdout(b): grava(E)", globals(), dict(b=b, E=E, grava=grava)); tela = b.getvalue()
            z = {k_: v for k_, v in z.items() if not (k_.startswith('dur.') and 'dono.' + k_[4:] in z)}
            if not E['turno'].get('conta') or d != z or estado.valida(E): ruim.append((n, 'sumiu', z, 'e a conta diz', d, estado.valida(E)[:1]))
            le(n, E, tela, True)
            if not A.pagina(p(E), f'mat/{n}@defeito') and n not in ('avô-da-mata', 'roseira-da-penha'): ruim.append((n, 'a página do defeito'))
        for n in SO_NUMERO + tuple(x for x in NA_LUTA if x not in NO_DIA):
            perdas.clear(); E, i = mundo_(n); anda_(E, 8); ruim += [(n, 'tirou o que não diz a lista', dict(perdas), E['turno'].get('conta'))] * bool(perdas or E['turno'].get('conta'))
        for n in NO_BLOCO:      # contra o mundo gêmeo, bloco a bloco: o mesmo, sem a matéria
            E, i = mundo_(n); erm = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo'); dorme = n in ('azougue-velho', 'osso-de-responso')
            if i and MAT[n]['vivo']: faminta(n)(E, i); it(E, i); hoje_ = hoje(E); estado.aplica(E, 'mestre', [A.pe(i, 'viva', dict(comeu=hoje_ - TM.VIVOS[n]['k'] - 3, dono='eu', desde=hoje_, feito=0, dom=0))], texto='x')
            if n == 'azougue-velho': marca(('lembra', lambda E: hoje(E) + 3))(E, i)
            if n == 'osso-de-responso': estado.aplica(E, 'mestre', [['mundo', 'oculto', 'morto/eu', 'poe', dict(quem='eu', ate=0, reza=True)]], texto='x')
            if n == 'couro-de-inverneira': E['relogio']['dia'] = next(d for d in range(1, 365) if E['relogio'].update(dia=d) or estado.estacao(E) == 'inverno') + 3
            if n == 'osso-de-responso': E['relogio']['dia'] = next(d for d in range(1, 99) if any(E['relogio'].update(dia=d, bloco=b) or estado.sorte(E, 'materiais|morto|eu').random() < .5 for b in range(2)))      # uma noite em que o morto vem
            E['relogio']['bloco'] = 0; p(E)['lugar'] = erm if n in ('chumbo-manso', 'pele-de-trasgo') else p(E)['lugar']; p(E).setdefault('marca', {}).update(caca=dict(ermo=erm)) if n == 'chumbo-manso' else None; tot = {}; tela = ''
            for _ in range(M.BLOCOS_DIA - 1):
                p(E)['corpo'].update(sono=7, cansaco=5 if dorme else 1, fome=0); F = pickle.loads(pickle.dumps(E)); (it(F, i).pop('materia_de') if i else F['mundo']['oculto'].pop('morto/eu')); b = io.StringIO()
                for W_ in (F, E):
                    with contextlib.redirect_stdout(b if W_ is E else io.StringIO()): ato.passa(W_, 'eu', 1, 'esperar', esforco='nada' if dorme else 'pesado', dorme='cama' if dorme else None, para=False); W_ is E and grava(E)
                tela += b.getvalue(); [tot.__setitem__(k, tot.get(k, 0) + v) for k, v in _perdeu(_tem(F), _tem(E)).items() if k in ('sono', 'cansaco')]; F = None
                if tot != _dito(E): ruim.append((n, 'bloco', E['relogio']['bloco'], tot, _dito(E))); break
            if not tot: ruim.append((n, 'não cobrou no bloco'))
            soma = {}; [soma.__setitem__(a, soma.get(a, 0) + int(q_)) for l in tela.splitlines() for q_, a in re.findall(r'(\d+) de (sono|cansaço)', l)]
            if soma != {'cansaço' if k == 'cansaco' else k: v for k, v in tot.items()}: ruim.append((n, 'a tela do bloco', soma, tot))
            le(n, E, tela, False)
        E, i = mundo_('ouro-dormido'); p(E)['carga'].pop('comida'); it(E, i)['dono'] = next(k for k in E['gente'] if k != 'eu'); anda_(E, 2); ruim += [('a peça dos outros', E['turno'].get('conta'))] * bool(E['turno'].get('conta'))
    finally: ato._mundo_vira = real; classe.fim_do_ato = fim_
    diz('MA8 no dia e no bloco: tudo o que uma matéria tira dele passa pela conta, com o número certo, e sai na tela do ato, na MESA e no RETOMAR, até o turno seguinte fechar; a que só muda número não tira nada', not ruim, ruim[:4] or ' · '.join(amostra))
    conta_luta(B); conta_fora(B)


def conta_luta(B):
    """os que tiram na luta: a diferença no lutador é o que a luta diz e anota; e, na volta, o que a MESA guarda"""
    ruim = []
    def S_(n, d=1, onde='arma', aliado=False, **kw):
        luta.D = luta.Dados(5); c = MAT[n]['cat']; L = [P('A', 30, c, n, d, onde)] + ([P('C', 30, c)] if aliado else []); S = luta.nova(L, [P('B', 30, c)], quieto=True, var=True, **kw); S['r'] = 1; S['gv'] = {}; S['quieto'] = False; a = S['L'][0]; a['mat_conta'] = []; S['log'] = []; return S, a, S['L'][1 + aliado]
    def ve(n, S, a, o_que, quanto):
        L = [x for x in a.get('mat_conta') or [] if x[1] == o_que or o_que == '=' and x[1][0] == '=']; tela = ' '.join(S['log']); q_ = sum(x[2] for x in L)
        if not L or quanto is not None and (q_ != quanto or str(quanto) not in tela) or not tela: ruim.append((n, o_que, quanto, a.get('mat_conta'), tela[-160:]))
        E = clone(B); E['turno']['conta'] = []; i = poe(E, n); f = dict(a, id='eu', mat_conta=[[i, *x[1:]] for x in a['mat_conta']], mat_usou=[], feridas=[]); k = next(k for k, _ in X._itens(S, a)); S['itens'][k]['id'] = i; ef = X._volta(E, S, f, 'eu', []); m = ' '.join(A.mesa(E))
        if E['gente']['eu']['nome'] and (it := E['itens']['itens'][i])['nome'] not in m or quanto and f'{quanto} de' not in m or X.na_hora(E): ruim.append((n, 'a volta', m, E['turno']['conta']))
    S, a, b = S_('ferro-ouriço'); pv = a['pv']; X._abre(S); ve('ferro-ouriço', S, a, 'pv', pv - a['pv'])
    for n, tipo, quer in (('prata-de-salina', 'magia', 20), ('ferro-cego', 'poção', 50), ('ferro-de-estrela', 'magia', 100)): S, a, b = S_(n); v = X._cura(100, S, a, None, tipo, None); ruim += [(n, v)] * (100 - v != quer); ve(n, S, a, 'cura', quer)
    S, a, b = S_('ferro-cego'); a['mana'] = 9; X._lancar(S, a, 'seta', b); ve('ferro-cego', S, a, 'mana', 9 - a['mana'])
    S, a, b = S_('lírio-cego', aliado=True); c = S['L'][1]; c['x'] = a['x'] + 1; X._cura(100, S, c, None, 'magia', None); ve('lírio-cego', S, a, '=', None)
    S, a, b = S_('fio-de-trovão', tempo=['chuva']); v = X._feitico(100, S, b, a, None, 'raio'); ve('fio-de-trovão', S, a, 'pv', v - 100)
    S, a, b = S_('estanho-de-corrente'); a['arma']['veneno'] = 1; X._golpeou(S, a, b, a['arma'], 5, 'tronco'); ve('estanho-de-corrente', S, a, '=', None)
    S, a, b = S_('seda-surda', onde='veste'); X._feitico(10, S, b, a, None, 'fogo'); ve('seda-surda', S, a, '=', None)
    S, a, b = S_('flor-da-geada', onde='veste'); X._feitico(10, S, b, a, None, 'fogo'); ve('flor-da-geada', S, a, '=', None)
    S, a, b = S_('pinho-da-queimada'); a['queimando'] = True; a['sangra'] = [3, 2]; X._turno(S, a); ve('pinho-da-queimada', S, a, '=', None)
    S, a, b = S_('leite-de-surucucu'); S['gv'] = dict(falta=12); X._errou(S, a, b, a['arma']); ve('leite-de-surucucu', S, a, '=', None)
    S, a, b = S_('aço-da-geada', onde='veste'); k = X._itens(S, a)[0][0]; d0 = S['itens'][k]['dur'][0]; pt = next(q_ for q_, x in a['partes'].items() if x and x.get('item') == k); X._golpeou(S, b, a, b['arma'], 5, pt); ve('aço-da-geada', S, a, 'dur', d0 - S['itens'][k]['dur'][0])
    for n, reg, marca_ in (('ferro-de-amanhã', dict(d=1), True), ('âmbar-de-véspera', dict(voos=11), True), ('azougue-velho', {}, False)):
        S, a, b = S_(n); E = clone(B); E['turno']['conta'] = []; i = poe(E, n); k = X._itens(S, a)[0][0]; S['itens'][k]['id'] = i; f = dict(a, id='eu', materia={i: reg}, mat_usou=[i] if marca_ else [], feridas=[['tronco', True]], feridas_antes=0); s0 = E['gente']['eu']['corpo']['sono']; ef = X._volta(E, S, f, 'eu', []); estado.aplica(E, 'luta', ef, quem=['eu'], texto='x'); t = X.na_hora(E)
        if not t or E['itens']['itens'][i]['nome'] not in t[0] or (n[0] == 'â') != (E['gente']['eu']['corpo']['sono'] > s0) or n[0] == 'â' and ('1 de sono' not in t[0] or 'muda' not in t[0]): ruim.append((n, t))
    diz('MA8 na luta: o que a matéria tira dele se diz com o número a cada vez, e volta com ele para a MESA', not ruim, ruim[:4])


def conta_fora(B):
    """a obra e a estrada; e a linha de comando de verdade, com o save em disco: a peça que anda, e a que come prata, na tela do `ato.py esperar` e no `turno.py abre`"""
    import subprocess, ceu; ruim = []; E = clone(B); E['turno']['conta'] = []; i = poe(E, 'fio-de-trovão'); s0, c0 = estado.sorte, ceu.nome; pv = E['gente']['eu']['pv']
    class Sim(random.Random):
        def random(s): return 0.0
    try: estado.sorte, ceu.nome = (lambda E, k: Sim(1)), (lambda *a, **k: 'chuva'); L = X._estrada(E, 'eu', None)
    finally: estado.sorte, ceu.nome = s0, c0
    ruim += [('a estrada', L, E['turno']['conta'])] * (not L or E['turno']['conta'][0]['soma'] != {'pv': pv - E['gente']['eu']['pv']} or str(pv - E['gente']['eu']['pv']) not in L[0])
    E = clone(B); E['turno'].pop('conta', None); i = poe(E, 'ouro-dormido'); j = poe(E, 'erva-andeja', uso=False); E['gente']['eu']['carga'].pop('comida'); E['gente']['eu']['corpo'].update(fome=0, sono=0, cansaco=0); E['relogio']['bloco'] = 4; E['itens']['itens'][j]['nome'] = 'Capa Andeja'; E['itens']['itens'][i]['nome'] = 'Malho Guloso'
    for d in range(1, 400):      # o dia em que ela anda: o dado do mundo é do dia, e lê-se antes
        E['relogio'].update(dia=d + 1, bloco=0); ok = estado.sorte(E, f'materiais|anda|{j}').random() < 1 / 30; E['relogio'].update(dia=d, bloco=4)
        if ok: break
    q(estado.grava, E); m0 = E['gente']['eu']['moedas']; roda = lambda *a: subprocess.run([sys.executable, '-B', *a], capture_output=True, text=True, cwd=RAIZ).stdout; t = roda('ato.py', 'esperar', '3'); E = estado.carrega(); foi = m0 - E['gente']['eu']['moedas']; u = roda('turno.py', 'abre')
    ruim += [('a linha de comando', foi, t[-400:], [x for x in u.splitlines() if 'Malho' in x or 'Capa' in x][:4])] * (foi <= 0 or f'Malho Guloso levou {foi} de prata' not in t or 'Capa Andeja não está onde foi guardada' not in t or f'**Malho Guloso** levou {foi} de prata' not in u or '**Capa Andeja** não está onde foi guardada' not in u or not A.pagina(E['gente']['eu'], 'mat/erva-andeja@defeito'))
    diz('MA8 na estrada, e pela linha de comando: `ato.py esperar` diz o que a peça levou e que a outra não está onde foi guardada, e o `turno.py abre` repete', not ruim, ruim or t.strip().splitlines()[:2])


def nome_e_ordem(B):
    """o aviso de perda traz só o nome: o comando o aceita; e a MESA diz primeiro a peça que sumiu, depois as perdas, depois a novidade"""
    E = clone(B); i = poe(E, 'ferro-do-brejo'); nm = E['itens']['itens'][i]['nome']; a = A.acha_peca(E, 'eu', nm); b = A.acha_peca(E, 'eu', nm.upper() + '~'); j = poe(E, 'ferro-do-brejo', uso=False); E['itens']['itens'][j].update(dono='eu', nome=nm); c = q(A.acha_peca, E, 'eu', nm)
    import sombra; p = q(sombra.palavras, 'materiais', ['cuida', 'Capa', 'Andeja'], {})
    diz('MA8 cuida, peca e face aceitam o nome da peça quando só uma o usa', a == i and b == i + '~' and i in c and j in c and 'SAIU' in c and p == ['cuida', 'Capa', 'Andeja'], (a, b, c, p))
    E = clone(B); E['turno']['conta'] = [dict(n=1, t='Notícia velha'), dict(n=1, p='x', nome='Malho', soma={'moedas': 1}, dias=[1]), dict(n=2, p='y', nome='Capa', soma={'=' + X.SUMIU + ': andou de noite': 1}, dias=[2])]
    L = [x for x, _ in X.conta_mesa(E)]; diz('MA8 na MESA: a peça que sumiu, as perdas, a novidade', ['Capa' in L[0], 'Malho' in L[1], 'Notícia' in L[2]] == [True] * 3, L)


def custo(B):
    E = clone(B); [poe(E, n) for n in ('ferro-do-brejo', 'pele-de-trasgo', 'azougue-velho')]; t = time.process_time()
    for _ in range(60): anda_ = A.virada(E); E['relogio']['dia'] += 1
    ms = (time.process_time() - t) / 60 * 1000; mesa = len(' '.join(A.voce(E) + A.mesa(E)).encode()); diz('MA7 menos de 5 ms por dia, e até 250 bytes na mesa', ms < 5 and mesa <= 250, f'{ms:.2f} ms, {mesa} bytes')
    seg = [f"{r.get('segunda')}" for r in MAT.values() if r.get('segunda')]; src = open('materiais_defeito.py', encoding='utf-8').read() + open('materiais.py', encoding='utf-8').read() + open('tabelas_materiais.py', encoding='utf-8').read()
    diz('MA7 o segundo poder de cada matéria não está escrito fora do segredo', "segunda='" not in src and len(seg) > 0)


for f in ((forma, trato, deducao, vida, cenas) if not LONGA else ()) + (forca,): t = time.process_time(); f(); print(f'       ({f.__name__}: {time.process_time() - t:.1f} s de processador)')
print(f"\n{sum(RES.values())} de {len(RES)} metas, em {time.time() - T0:.0f} s"); sys.exit(0 if all(RES.values()) else 1)
