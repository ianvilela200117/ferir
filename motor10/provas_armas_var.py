#!/usr/bin/env python3
"""provas_armas_var.py — A ETAPA DA VARIEDADE, área 5, parte 1: a prova de armas_var.py (as ordens, os 12 jeitos, os 8 tipos, a tela, a forja, o dia, a entrada).

Uso: python3 provas_armas_var.py [forca]     (sem nada: as cenas dirigidas e a porta, menos de 1 minuto; `forca`: também as medidas de força, uns 10 minutos)"""
import collections, contextlib, io, json, os, random, re, secrets, sys, tempfile

sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(sys.path[0])
_TMP = tempfile.TemporaryDirectory(prefix='provas_armas_var_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import ganchos as G, luta, pessoas, itens, estado, tabelas as T, tabelas_armas_var as A, armas_var as V
G.carrega()
LONGA = sys.argv[1:] == ['forca']; RES = {}
UMA = {'punho', 'adaga', 'espada', 'maça', 'machado', 'martelo', 'lança'}
FAMS = ['punho', 'adaga', 'espada', 'maça', 'machado', 'martelo', 'lança', 'montante', 'alabarda', 'malho', 'arco', 'besta']
GUERRA = ['espada', 'maça', 'machado', 'martelo', 'lança', 'montante', 'alabarda', 'malho']


def diz(nome, ok, mais=''):
    RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)


def faz(fam, n, tf=None, mao=6, nivel=60, cat=2, arm='malha', esc=True, reserva=None):
    p = pessoas.padrao(n, nivel, maestria=mao)
    if fam == 'punho': pessoas.veste(p, arma=None, armadura=(arm, cat))
    else: pessoas.veste(p, arma=(fam, cat), armadura=(arm, cat), escudo=cat if fam in UMA and esc else None, arma2=reserva or (('adaga', cat) if fam in ('arco', 'besta') else None))
    if tf: p['equip']['arma']['tipo_fino'] = tf
    return p


def cena(a, b, casas=None, **kw):
    """uma luta montada: a lista de cada lado; casas = {nome: casa}"""
    kw.setdefault('inicio', 'perto')
    S = luta.nova(a, b, var=True, **kw); G.avisa('luta.abre', S) if False else None
    for f in S['L']:
        if casas and f['nome'] in casas: f['x'] = casas[f['nome']]
    return S


def quem(S, n): return luta.por_nome(S, n)


def ordem(S, txt):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return luta.ordem(S, txt)
        except SystemExit as e: return 'SAIU ' + str(e)


def log(S): return '\n'.join(str(x) for x in S['log'])


def forma():
    campos = ('nome', 'tipo', 'ordem', 'sinal', 'faz', 'ruim', 'resposta', 'quer', 'n', 'cena')
    ruins = [k for d in (A.JEITO, A.TIPO) for k, v in d.items() if any(c not in v for c in campos if c not in ('tipo', 'ordem') or d is A.JEITO)] + [k for k, v in A.TIPO.items() if any(c not in v for c in ('familia', 'golpe', 'perde', 'mais'))]
    fonte = ''.join(open(f, encoding='utf-8').read() for f in ('armas_var.py', 'armas_olho.py', 'armas_ess.py') if os.path.exists(f))
    soltos = sorted({n for d in (A.JEITO, A.TIPO) for v in d.values() for n in v['n'] if f"'{n}'" not in fonte and f"n.get('{n}')" not in fonte})
    diz('AV1 a forma: 12 jeitos, 8 tipos, todo campo, todo número lido', len(A.JEITO) == 12 and len(A.TIPO) == 8 and not ruins and not set(soltos) - {'noite'}, (ruins, soltos) if ruins or soltos else '')


def _semmim():
    antes = {k: list(v) for k, v in G._REG.items()}
    for k in list(G._REG): G._REG[k] = [x for x in G._REG[k] if x[1].__module__ != 'armas_var']
    return antes


def intacto():
    def lutas():
        out = []
        for i in range(60):
            _R.seed(100 + i); r = random.Random(i)
            S = cena([faz(r.choice(FAMS), 'A', mao=0)], [faz(r.choice(FAMS), 'B', mao=0)], inicio=r.choice(['perto', 'longe']))
            luta.corre(S); out.append(json.dumps(S, sort_keys=True, ensure_ascii=False))
        return out
    com = lutas(); antes = _semmim(); sem = lutas(); G._REG.clear(); G._REG.update(antes)
    dif = sum(1 for x, y in zip(com, sem) if x != y)
    diz('AV2 mão 0: a luta é igual, byte a byte, com e sem o módulo', dif == 0, f'{dif} de 60 diferentes')


def olhar():
    ruim = 0; salvo = 0
    for i in range(80):
        _R.seed(300 + i); r = random.Random(i); tf = r.choice(list(A.TIPO) + [None] * 8)
        fa = A.TIPO[tf]['familia'] if tf else r.choice(FAMS)
        S = cena([faz(fa, 'A', tf), faz(r.choice(FAMS), 'A2')], [faz(r.choice(FAMS), 'B'), faz(r.choice(FAMS), 'B2')], inicio=r.choice(['perto', 'longe']))
        for f in S['L']:
            if f['lado'] == 'A': f['controla'] = True
        for _ in range(r.randint(1, 4)):
            if not S['fim']: luta.rodada(S)
        x = json.dumps(S, sort_keys=True)
        for f in S['L']:
            if f['estado'] != 'pe': continue
            G.junta('luta.opcoes', S, f); G.junta('luta.linha', S, f); luta.guarda_de(S, f); G.algum('luta.barra', S, f, f['x'] + 1); luta.alvos(S, f, luta.arma_de(S, f))
        ruim += json.dumps(S, sort_keys=True) != x
        if i < 30 and not S['fim']:
            _R.seed(i); a = json.loads(x); luta.corre(a); _R.seed(i); b = json.loads(json.dumps(json.loads(x))); 
            while not b['fim']: luta.rodada(b); b = json.loads(json.dumps(b))
            salvo += a['fim'] != b['fim'] or a['r'] != b['r']
    diz('AV3 olhar a tela não muda nada (e não gasta a conta)', ruim == 0, ruim or '')
    diz('AV4 gravar e reler entre rodadas dá a mesma luta', salvo == 0, salvo or '')


def ordens_nao_somem():
    S = cena([faz('espada', 'A', reserva=('maça', 2))], [faz('malho', 'B')], casas={'A': 3, 'B': 4})
    a = quem(S, 'A'); a['controla'] = True; ruim = []
    for o in ('atacar', 'segurar', 'recuar'):
        for v in ('laçar a arma', 'largar o escudo', 'apanhar o escudo', 'sacar'):
            _R.seed(5); ordem(S, f'A: {o}')
            antes = json.dumps(S['ordens'].get('A'), sort_keys=True); r = ordem(S, f'A: {v}')
            x = S['ordens'].get('A') or {}
            if x.get('acao') == 'var' and json.dumps(x.get('antes'), sort_keys=True) != antes: ruim.append((o, v, 'perdeu a de antes'))
    diz('AV5 a ordem de arma não apaga a ordem que já estava na fila', not ruim, ruim[:3] or '')
    presos = 0; sobra = 0
    for i in range(150):
        _R.seed(900 + i); r = random.Random(i)
        S = cena([faz('punho', 'A'), faz('arco', 'A2'), faz('malho', 'A3')], [faz(r.choice(FAMS), 'B'), faz(r.choice(FAMS), 'B2')])
        for f in S['L']:
            if f['lado'] == 'A': f['controla'] = True
        n = 0
        while not S['fim'] and n < 80:
            alvo = r.choice(['B', 'B2'])
            ordem(S, r.choice([f'A: tomar a arma de {alvo}', f'A2: esticar em {alvo} se anda', f'A3: erguer o malho em {alvo}', 'A: atacar', 'A2: recuar', 'A3: segurar']))
            luta.rodada(S); n += 1
            sobra += any(f.get('_uni_mais', 0) > 1 for f in S['L'])
        presos += not S['fim']
    diz('AV6 a arma tomada, a corda e o malho com ordem na fila: nenhum laço, nenhuma ação que sobra', presos <= 3 and sobra == 0, f'{presos} sem fim, {sobra} sobras')


def cenas():
    # a arma tomada: cai atrás, o dono vai buscar
    ok = 0
    for i in range(40):
        _R.seed(i); S = cena([faz('punho', 'A', nivel=80)], [faz('espada', 'B', nivel=30, mao=0)], casas={'A': 3, 'B': 4})
        a, b = quem(S, 'A'), quem(S, 'B'); b['chao'] = True
        if V.p_acao(S, a, ['av', 'tomar', 'B', 'arma']) and b['sem_arma']:
            c = b['av']['arma_em']; b['x'] = c; b['chao'] = False; ok = V.busca(S, b) == ('av', 'pega') and V.p_acao(S, b, ['av', 'pega']) and not b['sem_arma']; break
    diz('AV7 tomar a arma: cai longe, e o dono a apanha na casa dela', ok)
    # a cancela fecha a passagem e bate em quem sai
    S = cena([faz('alabarda', 'A')], [faz('espada', 'B')], casas={'A': 3, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B')
    V.av(a).update(firme=True, x_t=3); f1 = V.p_barra(S, b, 3); r0 = a['reac']; b['x'] = 6; V.p_pisou(S, b, 5)
    diz('AV8 a Cancela: parada, fecha a casa e golpeia quem sai do alcance', f1 and a['reac'] == r0 - 1 and 'A golpeia B (a cancela)' in log(S), log(S)[-120:] if r0 == a['reac'] else '')
    # a adaga por dentro
    S = cena([faz('adaga', 'A', esc=False)], [faz('malho', 'B'), faz('espada', 'B2')], casas={'A': 3, 'B': 4, 'B2': 4}); a, a2, b = quem(S, 'A'), quem(S, 'B2'), quem(S, 'B')
    V.av(a)['dentro'] = ['B', 3, 4]; w = luta.arma_de(S, b)
    diz('AV9 a adaga dentro da guarda: a arma grande bate -4 nela e +3 nos outros colados', V.p_fixo(S, b, 'acerto', w, a) == -4 and V.p_fixo(S, a2, 'acerto', luta.arma_de(S, a2), a) == 3, (V.p_fixo(S, b, 'acerto', w, a), V.p_fixo(S, a2, 'acerto', luta.arma_de(S, a2), a)))
    # o malho erguido não é aparado
    import armas_olho; ap = {0: 0, 4: 0}; mudo = 0; cobrou = 0; golpes = 0; rc = armas_olho.reconhece
    try:
        for mao in (0, 4):      # B não conhece o jeito · B conhece
            armas_olho.reconhece = (lambda S, f, a: 0) if not mao else rc
            for i in range(300):
                _R.seed(i); S = cena([faz('malho', 'A')], [faz('espada', 'B', mao=mao)], casas={'A': 3, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B'); fol = b['fol']
                V.av(a)['malho'] = [a['turnos_n'] - 1, 'B']; n = len(S['log']); luta.golpe(S, a, b, luta.arma_de(S, a)); t = ' '.join(map(str, S['log'][n:])); golpes += 1; ap[mao] += 'aparado' in t; mudo += 'aparado' in t and 'por baixo do cabo' not in t; cobrou += 'por baixo do cabo' in t and b['fol'] < fol
    finally: armas_olho.reconhece = rc
    diz('AV10 o malho erguido nunca é aparado por quem não conhece o jeito; quem conhece paga 1 de fôlego e a tela diz', ap[0] == 0 and mudo == 0 and ap[4] and cobrou >= ap[4], f'{ap} aparos, {mudo} sem a frase, em {golpes}')
    # malhar a peça: nunca abaixo de 1; a feita pela própria mão vale pela segunda
    S = cena([faz('martelo', 'A')], [faz('espada', 'B', arm='placa')]); a, b = quem(S, 'A'), quem(S, 'B'); a['controla'] = True; V.av(a).setdefault('modo', {})['martelo'] = ['tronco', None]
    w = luta.arma_de(S, a); k = b['partes']['tronco']['item']; S['gv'] = {}
    import armas_olho; rc = armas_olho.reconhece; armas_olho.reconhece = lambda S, f, a: 0      # B não conhece o jeito (a resposta de quem conhece: OL3)
    try:
        for _ in range(30): V._malha(S, a, b, w)
    finally: armas_olho.reconhece = rc
    diz('AV11 malhar: a peça perde durabilidade e nunca passa de 1', S['itens'][k]['dur'][0] == 1 and 'a peça racha' in log(S))
    # a arma não protege menos que um quarto
    S = cena([faz('besta', 'A')], [faz('espada', 'B', arm='placa')], casas={'A': 3, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B'); S['gv'] = dict(crit=False)
    pc = b['partes']['tronco']; w = dict(a['arma']); base = pc['rd'] * T.MATRIZ['ponta'][pc['material']]
    p = V._protecao(base, S, a, b, w, pc)
    diz('AV12 a besta à queima-roupa: a proteção cai a sete décimos e não passa de um quarto', base / 4 - 1e-9 <= p < base, (round(base, 2), round(p, 2)))
    # a corda corta o feitiço
    vez = corta = 0
    for i in range(60):
        _R.seed(i); m = pessoas.padrao('M', 30, molde='mago', maestria={'arcano': 6}, feiticos=['seta'], tradicao='arcano'); pessoas.veste(m, arma=('adaga', 0), armadura=('couro', 0))
        S = cena([faz('arco', 'A', nivel=80)], [m], inicio='longe'); a, b = quem(S, 'A'), quem(S, 'M'); V.av(a)['corda'] = ['M', 'lanca', a['turnos_n']]; mana = b.get('mana')
        r = V.p_vai_lancar(S, b, 'seta', a)
        vez += 1; corta += bool(r); 
        if r and b.get('mana') != mana: vez = -999
        if 'corda' in (a.get('av') or {}): vez = -999
    diz('AV13 a corda esticada: a flecha sai antes do feitiço, uma vez só, e a Mana fica', vez > 0 and corta > vez // 3, f'{corta} de {vez}')
    # a sonda: a chance dita é a que rola
    errou = []
    for fam in ('espada', 'martelo', 'alabarda'):
        S = cena([faz(fam, 'A')], [faz('espada', 'B')], casas={'A': 3, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B'); x = json.dumps(S, sort_keys=True)
        c = V.chance_golpe(S, a, b, a['punho']); assert json.dumps(S, sort_keys=True) == x
        hit = 0; _R.seed(3)
        for i in range(600):
            s = json.loads(x); n = len(s['log']); r = luta.golpe(s, quem(s, 'A'), quem(s, 'B'), dict(quem(s, 'A')['punho']), livre='na mão'); hit += bool(r)
        if c is None or abs(hit / 6 - 100 * (c if c <= 1 else c / 100)) > 7: errou.append((fam, c, hit / 6))
    diz('AV14 a chance que a tela diz é a que o dado rola (não gasta dado ao perguntar)', not errou, errou or '')
    # os tipos: cada um faz a sua coisa
    S = cena([faz('adaga', 'A', 'quebra-lâmina', esc=False)], [faz('espada', 'B', esc=False)], casas={'A': 3, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B'); S['gv'] = dict(aparado=True)
    V.p_errou(S, b, a, luta.arma_de(S, b)); t1 = b['sem_arma'] and b['av'].get('presa_dentes') == 'A' and V.p_acao(S, b, ['av', 'livrar']) and not b['sem_arma']
    S = cena([faz('lança', 'A', 'azagaia', reserva=('adaga', 2))], [faz('espada', 'B')], casas={'A': 1, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B'); _R.seed(2)
    V.p_acao(S, a, ['av', 'arremessar', 'B']); t2 = a['sem_arma'] and a['av'].get('arma_em') == b['x'] and (b.get('av') or {}).keys() & {'preso_ferro', 'escudo_fora'} or ('erra' in log(S) and a['sem_arma'])
    S = cena([faz('besta', 'A', 'besta-de-soleira')], [faz('espada', 'B')], casas={'A': 2, 'B': 5}); a, b = quem(S, 'A'), quem(S, 'B')
    V.p_acao(S, a, ['av', 'armar', 3]); b['x'] = 3; V.p_pisou(S, b, 4); t3 = 'pisa o gancho' in log(S) and not S['av_casa']
    diz('AV15 quebra-lâmina prende, azagaia voa e fica, a soleira atira em quem pisa', t1 and t2 and t3, (bool(t1), bool(t2), bool(t3)))


def consertos():
    """o que os juízes acharam, medido na coisa inteira (a ação, e não a conta)"""
    ruim = []; tab = []
    for fam in ('punho', 'espada', 'adaga'):      # `tomar`: 2.000 ações de cada, contra a chance que a tela disse
        for esc, nb, mb in ((False, 20, 2), (True, 60, 6)):
            _R.seed(1); S = cena([faz(fam, 'A', esc=False)], [faz('espada', 'B', nivel=nb, mao=mb, esc=esc)], casas={'A': 5, 'B': 6}); S['r'] = 1; a, b = quem(S, 'A'), quem(S, 'B'); a['controla'] = True; b['atordoado'] = 1
            c = 100 * V.chance_tomar(S, a, b); h = 0; x = json.dumps(S); dita = str(V.p_ordem(S, a, 'tomar a arma de B')); m = re.search(r'Chance (\d+)', dita); n = 2000 if fam == 'punho' or not esc else 500
            for i in range(n):
                _R.seed(i); s = json.loads(x); s['log'] = []; V.p_acao(s, quem(s, 'A'), ['av', 'tomar', 'B', 'arma']); h += 'fecha no ar' not in log(s)
            tab.append((fam, 'com escudo' if esc else 'sem', round(c, 1), round(100 * h / n, 1)))
            if abs(c - 100 * h / n) > 3 or not m or abs(int(m[1]) - c) > 1: ruim.append(tab[-1])
    diz('AV26 tomar a arma: a chance dita é a rolada, a 3 pontos (mãos nuas, espada, adaga)', not ruim, ruim or tab)
    # a gola: a ordem que a tela oferece não é recusada; a que não pode se diz com o porquê
    ruim = []
    for forte in (False, True):
        S = cena([faz('espada', 'A')], [faz('alabarda', 'B', 'gola-de-ronda')], casas={'A': 3, 'B': 4}); a, b = quem(S, 'A'), quem(S, 'B'); a['controla'] = True; S['r'] = 1; a['atributos']['Força'] = b['atributos']['Força'] + (5 if forte else -5); V.av(a)['preso_ferro'] = ['B', 1, 'gola']
        o = next((q for q in V.p_opcoes(S, a) if q['ordem'] == 'livrar'), None); r = str(ordem(S, 'A: livrar'))
        if not o or o['pode'] != forte or r.startswith('SAIU') == forte or not forte and o['porque'] not in r: ruim.append((forte, o, r))
    diz('AV27 livrar da gola: oferecido só a quem tem a Força, e a recusa é a mesma frase da tela', not ruim, ruim or '')
    # o mangual não surpreende ninguém
    S = cena([faz('maça', 'A', 'mangual')], [faz('espada', 'B')], surpresa='B'); era = S.get('surpresa'); V.p_cenario({}, S, {}); S2 = cena([faz('maça', 'A')], [faz('espada', 'B')], surpresa='B'); V.p_cenario({}, S2, {})
    diz('AV28 com um mangual na mão não há surpresa, e a tela diz', era == 'B' and not S.get('surpresa') and S2.get('surpresa') == 'B' and bool(log(S)), log(S)[-90:])
    # a haste com um dos seus atrás: o ferido ao chegar fica na ponta; sozinha, não
    seg = [0, 0]
    for i in range(60):
        for j in (0, 1):
            _R.seed(i); S = cena([faz('alabarda', 'A', nivel=80)] + ([faz('arco', 'A2')] if j else []), [faz('espada', 'B', nivel=20, mao=0)], casas={'A': 3, 'A2': 1, 'B': 6}); S['r'] = 1; a, b = quem(S, 'A'), quem(S, 'B'); V.av(a).update(firme=True, x_t=3)
            S['anda'] = 'B'; luta._anda(S, b, -1); luta._anda(S, b, -1); S.pop('anda'); seg[j] += b['estado'] == 'pe' and 'segura B na ponta' in log(S) and b['x'] == 5
    diz('AV29 a haste que guarda alguém segura na ponta quem ela fere ao chegar; sozinha, não', seg[1] > 15 and seg[0] == 0, seg)
    # as três medidas da força, na versão curta e de semente fixa (a de verdade, com faixa estreita, é a provas_armas_forca.py)
    m = {}
    for x in GUERRA:
        v = 0
        for i in range(60): _R.seed(5000 + i); S = luta.nova([faz(x, 'A', nivel=40)], [faz('espada' if i % 2 else 'maça', 'B', nivel=40)], var=True); luta.corre(S); v += S['fim'] == 'A'
        m[x] = round(100 * v / 60)
    diz('AV31 as oito armas de guerra contra espada e maça, 60 lutas de semente fixa: nenhuma foge (22 a 78)', all(22 <= q <= 78 for q in m.values()), m)
    haste = 0
    for i in range(30): _R.seed(7000 + i); S = luta.nova([faz('alabarda', 'A', nivel=55), dict(faz('arco', 'A2', nivel=55), linha='trás')], [faz('espada', 'B%d' % j, nivel=14, mao=2) for j in range(4)], var=True, inicio='longe', lugar=dict(largura=2)); luta.corre(S); haste += sum('segura' in l and 'na ponta' in l for l in S['log'])
    diz('AV32 a Cancela em corredor cheio, na mão do robô: finca o pé e segura gente na ponta', haste >= 15, f'{haste} em 30 lutas')
    # nenhuma função solta: tudo o que os quatro arquivos definem alguém chama
    import glob
    fontes = {f: open(f, encoding='utf-8').read() for f in glob.glob('*.py')}; todas = '\n'.join(t_ for f, t_ in fontes.items() if not f.startswith('provas')); soltas = []
    for f in ('armas_var.py', 'armas_olho.py', 'armas_ess.py'):
        for n in re.findall(r'(?m)^def (\w+)', fontes[f]):
            if not n.startswith('p_') and len(re.findall(rf'\b{n}\b', todas)) < 2 and not re.search(rf'(?m)^@.*\ndef {n}\b', fontes[f]): soltas.append((f, n))
    diz('AV30 nenhuma função da área fica sem quem a chame', not soltas, soltas)
    S = cena([faz('espada', 'A')], [faz('espada', 'B')], casas={'A': 3, 'B': 4}); a = quem(S, 'A'); a['controla'] = True; o1 = next(o for o in V.p_opcoes(S, a) if o['ordem'].startswith('empunhar')); r = _sai(V.p_ordem, S, a, o1['ordem']); o2 = next(o for o in V.p_opcoes(S, a) if o['ordem'].startswith('empunhar'))
    diz('AV33 trocada a boca neste turno, a tela não a oferece de novo: diz por quê', o1['pode'] and not str(r).startswith('SAIU') and not o2['pode'] and 'por turno' in o2['porque'] and str(_sai(V.p_ordem, S, a, o2['ordem'])).startswith('SAIU'), (o1, r, o2))


def porta():
    """as ordens: toda recusa vem sem gastar nada; o que a mão não sabe não se conta"""
    S = cena([faz('espada', 'A', mao=0)], [faz('espada', 'B')]); a = quem(S, 'A'); ordem(S, 'A: sacar'); x = json.dumps(S, sort_keys=True); ruim = []      # (a primeira ordem faz o motor criar as chaves dele)
    for o in ('empunhar ponta', 'teimar', 'malhar o peito', 'erguer o malho', 'esticar em B se lança', 'gatilho preso', 'atravessar', 'arremessar em B', 'armar casa 3', 'tomar a arma de B', 'sacar', 'livrar'):
        r = ordem(S, f'A: {o}')
        if not str(r).startswith('SAIU'): ruim.append((o, r))
        elif any(v['nome'] in str(r) for v in A.JEITO.values()) or any(k in str(r) for k in A.TIPO): ruim.append((o, 'conta', r))
    diz('AV16 quem não sabe é recusado, sem gastar e sem ouvir o nome do jeito', not ruim and json.dumps(S, sort_keys=True) == x, ruim[:3] or '')


def mundo():
    import gera, cria, peso, etapa_variedade, caderno, oficio
    with contextlib.redirect_stdout(io.StringIO()):
        E = gera.mundo(5)[0]; cria.nasce(E, 'humano', 2, 'fio', 'Prova'); peso.entrada(E)
        eu = estado.eu(E); x = json.dumps(E['gente'][eu], sort_keys=True)
        sem = V.efeitos_entrada(E)
        etapa_variedade.entra(E, frentes=('materiais', 'armas_var'))
    nasc = [it for it in E['itens']['itens'].values() if it.get('tipo_fino') or it.get('da_parede')]
    diz('AV17 a entrada: nada antes do marco; uma coisa por vez; a ficha do jogador intacta', sem == [] and len(nasc) >= 1 and json.dumps(E['gente'][eu], sort_keys=True) == x and not estado.valida(E), [it.get('tipo_fino') for it in nasc])
    for _ in range(90):
        E['relogio']['dia'] += 1
        with contextlib.redirect_stdout(io.StringIO()): V.virada(E)
    tipos = {it.get('tipo_fino') for it in E['itens']['itens'].values()} - {None}
    diz('AV18 as outras coisas saem nas viradas, sem repetir', {'gola-de-ronda', 'bico-de-corvo', 'sabre'} <= tipos and not estado.valida(E), tipos)
    I = E['itens']['itens'].values(); dadas = [it for it in I if it.get('tipo_fino') in ('gola-de-ronda', 'sabre') or it.get('materia_de') and it['tipo'] == 'arma' and it.get('dono') != eu]; donos = [it['dono'] for it in dadas]
    diz('AV18b as armas da entrada estão na mão de quem as leva, um de cada, e as velhas guardadas', len(dadas) >= 3 and all(it.get('uso') == 'arma' for it in dadas) and len(set(donos)) == len(donos)
        and all(sum(1 for q in I if q.get('dono') == d and q.get('uso') == 'arma') == 1 for d in donos), [(it['nome'], it.get('dono'), it.get('uso')) for it in dadas])
    guardas = sorted(k for k, p in E['gente'].items() if p.get('papel') == 'guarda' and p.get('estado') == 'vivo')
    tem = 0
    for i, g in enumerate(guardas * 8):
        it = itens.item('arma', 1, familia='alabarda', dono=g, nome=f'vara {i}')
        estado.aplica(E, 'variedade', [['item', 'nasce', it]], onde=E['gente'][g]['lugar'], texto='nasce')
    tem = sum(1 for it in E['itens']['itens'].values() if it.get('tipo_fino') == 'gola-de-ronda' and str(it.get('nome', '')).startswith('vara'))
    diz('AV19 arma nova do mundo nasce de tipo fino cerca de 1 em 5, e só de quem o usa', .08 * len(guardas) * 8 < tem < .35 * len(guardas) * 8, f'{tem} de {len(guardas) * 8}')
    # a forja: sem a página, a mesma recusa do nome que não existe
    p1 = dict(tipo='arma', familia='espada', cat=1)
    a, b = (str(_sai(V.na_peca, E, eu, p1, dict(tipo=t))) for t in ('sabre', 'nada-disso'))
    diz('AV20 forjar um tipo sem a página: a mesma resposta do que não existe', a == b and a.startswith('SAIU'), a[:90])
    estado.aplica(E, 'variedade', caderno.aprende(E, eu, 'hab/tipo-sabre', 'x'), onde=E['gente'][eu]['lugar'], quem=[eu], texto='aprende')
    x = V.na_peca(E, eu, p1, dict(tipo='sabre')); mat = V._obra_materia({'metal:1': 2}, E, eu, dict(tipo='arma', familia='martelo', tipo_fino='bico-de-corvo', cat=1))
    obra = dict(tipo='forjar', peca=x, pede=4); V._obra_abre(E, eu, obra, []); it = dict(tipo='arma', familia='espada'); V._obra_nasce(E, eu, obra, it)
    diz('AV21 com a página: a obra pede 1 bloco e a matéria a mais, e a peça nasce do tipo', x.get('tipo_fino') == 'sabre' and mat['metal:1'] == 3 and obra['pede'] == 5 and it.get('tipo_fino') == 'sabre')
    # o dia: desmontar, perguntar, aplainar
    gola = next(k for k, i in E['itens']['itens'].items() if i.get('tipo_fino') == 'gola-de-ronda')
    E['itens']['itens'][gola].update(dono=eu, uso=None); estado.grava(E)      # sai da mão do guarda para a bolsa de quem a vai desmontar
    def cmd(*a):
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            try: V.main(list(a))
            except SystemExit as e: return 'SAIU ' + str(e)
        return f.getvalue()
    r1 = cmd('desmonta', gola); E2 = estado.carrega()
    diz('AV22 desmonta: 1 bloco, um terço da durabilidade dito com número, a página no caderno', 'perde' in r1 and 'durabilidade' in r1 and caderno.sabe(E2['gente'][eu], 'hab/tipo-gola-de-ronda') and not estado.valida(E2), r1[:100])
    r2 = [cmd('desmonta', gola), cmd('desmonta', 'i9999'), cmd('pergunta', 'ninguem', 'hab/jeito-arco'), cmd('aplaina', gola), cmd('aplaina'), cmd('bobagem', 'x')]
    diz('AV23 toda recusa diz que nada mudou', all(str(x).startswith('SAIU') for x in r2) and json.dumps(estado.carrega(), sort_keys=True) == json.dumps(E2, sort_keys=True), [x[:40] for x in r2 if not str(x).startswith('SAIU')])
    k = next(k for k, p in E2['gente'].items() if k != eu and p.get('estado') == 'vivo' and not p.get('jogador'))
    E2['gente'][k]['lugar'] = E2['gente'][eu]['lugar']; E2['gente'][k]['maestria'] = {'arco': 6}; estado.grava(E2)
    r3 = cmd('pergunta', k, 'hab/jeito-arco'); E3 = estado.carrega()
    diz('AV24 perguntar a quem tem mão 4: a página, e 1 bloco', caderno.sabe(E3['gente'][eu], 'hab/jeito-arco') and A.JEITO['arco']['nome'] in r3, r3[:80])
    m = E3['itens']['itens']; kk = next(k for k in m if m[k].get('tipo') == 'arma'); m[kk] = dict(m[kk], familia='martelo', tipo_fino='martelo-de-dois-oficios', dono=eu, cat=2)
    out = V.ferramenta(E3, eu, {'martelo': None}); diz('AV25 o martelo de dois ofícios é martelo de forja uma categoria abaixo, sem efeito', out['martelo'] and out['martelo'][1]['cat'] == 1 and not out['martelo'][1]['efeitos'])


def _sai(fn, *a):
    try: return fn(*a)
    except SystemExit as e: return 'SAIU ' + str(e)


# ---------- a força ----------
def mede(fa, fb, n, **kw):
    kw.setdefault('inicio', 'perto'); _R.seed(1); return luta.duelos(fa, fb, n=n, var=True, **kw)[0]


def forca():
    OFF = set(); j = V.jeito
    V.jeito = lambda S, f, w=None, fam=None: None if f['nome'] in OFF else j(S, f, w, fam)
    def com_sem(a, b, n=200, **kw):
        OFF.clear(); c = mede(a, b, n, **kw); OFF.add('A'); s = mede(a, b, n, **kw); OFF.clear(); return c, s
    um = lambda f, n, **k: (lambda: [faz(f, n, **k)])
    C = {'maça (placa)': (um('maça', 'A', arm='placa'), um('espada', 'B', arm='placa')), 'machado (3x3 com escudo)': (lambda: [faz('machado', 'A'), faz('lança', 'A2'), faz('espada', 'A3')], lambda: [faz('espada', 'B'), faz('espada', 'B2'), faz('maça', 'B3')]),
         'adaga (contra malho)': (um('adaga', 'A'), um('malho', 'B')), 'malho (contra escudo)': (um('malho', 'A'), um('espada', 'B')), 'lança (2x2)': (lambda: [faz('machado', 'A0'), faz('lança', 'A')], lambda: [faz('espada', 'B'), faz('espada', 'B2')]),
         'espada sem escudo': (um('espada', 'A', esc=False), um('espada', 'B')), 'besta': (um('besta', 'A'), um('espada', 'B')), 'arco': (um('arco', 'A'), um('espada', 'B')), 'punho': (um('punho', 'A'), um('malho', 'B')), 'alabarda': (um('alabarda', 'A'), um('espada', 'B'))}
    for k, (a, b) in C.items():
        c, s = com_sem(a, b); diz(f'AF1 {k}: o jeito não derruba (com {c}, sem {s})', c >= s - 5 and c <= s + 16)
    tot = collections.defaultdict(list)
    for i, x in enumerate(GUERRA):
        for y in GUERRA[i + 1:]:
            for arm in ('couro', 'malha', 'placa'):
                r = mede(um(x, 'A', arm=arm), um(y, 'B', arm=arm), 40); tot[x].append(r); tot[y].append(100 - r)
    m = {k: round(sum(v) / len(v)) for k, v in tot.items()}
    diz('AF2 as oito armas de guerra entre si, com o jeito dos dois lados: 35 a 65', all(35 <= v <= 65 for v in m.values()), m)
    V.jeito = j
    for tp, opp in (('bico-de-corvo', 'espada'), ('sabre', 'espada'), ('mangual', 'maça'), ('gola-de-ronda', 'espada'), ('martelo-de-dois-oficios', 'espada'), ('azagaia', 'espada'), ('quebra-lâmina', 'espada'), ('besta-de-soleira', 'espada')):
        fam = A.TIPO[tp]['familia']; kw = dict(inicio='longe') if tp == 'azagaia' else {}
        c, s = mede(um(fam, 'A', tf=tp), um(opp, 'B'), 200, **kw), mede(um(fam, 'A'), um(opp, 'B'), 200, **kw)
        diz(f'AF3 {tp} contra a arma comum da família: tipo {c}, comum {s}', abs(c - s) <= 15)


if __name__ == '__main__':
    for fn in (forma, intacto, olhar, ordens_nao_somem, cenas, consertos, porta, mundo): fn()
    if LONGA: forca()
    print(f"\n{sum(RES.values())} de {len(RES)} ok"); sys.exit(0 if all(RES.values()) else 1)
