#!/usr/bin/env python3
"""provas_povos.py — MOTOR 10: O BANCO DE PROVAS DOS POVOS (capítulo 19; a etapa 4b e a etapa do Dia 310: projeto/etapa_310/DESENHO.md, seção 4).

A PESSOA COMUM SEGUE IGUAL (CO1 a CO4): o módulo dos povos não toca quem não tem o povo escrito (a MESA, o lutador, a ficha), e o humano escrito luta igual; as cinco lutas de
semente fixa saem iguais com a gente feita pelo caminho dos povos; o humano que nasce pelo povos.nasce tem os mesmos atributos, talentos e dons da vila de teste de hoje; o save do
jogador (numa cópia) abre, e a gente de outros povos só se acrescenta (recusa duas vezes).
A LEI NOVA (o jogador, Dia 310: "Cada coisa tem que ter uma vantagem muito grande e uma desvantagem muito grande"). A lei velha (a soma dos atributos igual à do humano, e nenhum
povo acima do Grande Dom, de 40 a 60% em toda linha) SAIU a pedido dele, e as provas dela foram reescritas com a meta nova (PO1 a PO5): de peças iguais, cada povo de 30 a 68% contra
o humano, e de 55 a 68% no caminho forte de arma dele (PO1); a arma uma categoria acima ainda decide, quem a tem vence 70% ou mais (PO2); cada povo vence os outros cinco por margem
clara na coisa dele (PO9) e perde deles por margem clara na desvantagem (PO10), nos dois pesos do atributo; os ganchos ligados nos comandos de verdade (PO11); a oferta do nascimento
diz tudo isso (PO12); o save do mundo novo, numa cópia, continua inteiro (PO13).
O CORPO, A CORAGEM E A IDADE (PO6 a PO8) seguem como eram.
As lutas são as do luta.py de verdade, com semente fixa (o mesmo número de lutas dá o mesmo resultado). O número de lutas por linha escala com N (4 × N, no mínimo 400;
a meta pede 4.000: `python3 provas_povos.py 1000`).
Os mundos são de rascunho, na memória (numa pasta temporária); os saves do jogador (ensaio/, mundo/) só são LIDOS, numa cópia.
Uso: python3 provas_povos.py [N]      (o provas_mundo.py também roda este banco)
"""
import contextlib, copy, io, os, shutil, sys, tempfile
import tabelas as T
import tabelas_povos as TP
import tabelas_talento as TT
import estado, ato, turno, teste, talento, luta, bichos, oficio, povos, caca, manha, fala, mercado, nivel, habilidade, magia_mundo, viagem, cria
import provas_mundo as PM
from itens import item
from pessoas import veste, ficha, linha, padrao

AQUI = os.path.dirname(os.path.abspath(__file__))
R = 2                       # a categoria Rara: a régua do nível 50
OUTROS = [k for k in TP.POVOS if k != TP.HUMANO]


def lutas(n): return max(400, 4 * n)
def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f): return PM.recusa(f)
def gera(E, ef, texto='prova'): return estado.aplica(E, 'gera', ef, texto=texto)
def sn(x): return 'sim' if x else 'NÃO'
def pct(x): return f"{x:.1f}".replace('.', ',')
def pct2(x): return f"{x:.2f}".replace('.', ',')


@contextlib.contextmanager
def dado_posto(margens):
    """o dado do jogador rolado de verdade, com o total posto à mão (contra + margem): para conferir o que sai quando passa e quando falha"""
    real = teste.rola; fila = list(margens)
    def posto(E, o_que, atributo, contra, mais=0, quem=None, oculto=False, dom=0, **kw):
        r = real(E, o_que, atributo, contra, mais=mais, quem=quem, oculto=oculto, dom=dom, **kw); m = fila.pop(0); r['total'] = contra + m; r['passou'] = m >= 0
        if dom: r['fez'] = r['total'] >= contra and r['total'] - dom < contra
        return r
    teste.rola = posto
    try: yield
    finally: teste.rola = real


def nasce(E, pid, nome, povo=None, nivel=10, **mais):
    """alguém nasce na vila de prova pelo caminho dos povos (os atributos de um guerreiro mais os do povo, a idade de adulto do povo)"""
    r = dict(nome=nome, nivel=nivel, atributos=dict(Força=60, Agilidade=60, Vigor=60, Vontade=50, Percepção=50, Afinidade=40), lugar='vila', **mais)
    if povo: r = povos.nasce(E, pid, r, povo)
    gera(E, [['pessoa', 'nasce', pid, r]], f'{nome} nasce')


# ---------------------------------------------------------------- A PESSOA COMUM SEGUE IGUAL ----------------------------------------------------------------
def _sem_povos(f):
    """roda f com o módulo dos povos desligado (os outros ganchos seguem)"""
    velho = estado._MODS
    try:
        estado._MODS = [m for m in estado.modulos() if m.__name__ != 'povos']; return f()
    finally: estado._MODS = velho


def _co1(n):
    import vila_teste
    R_ = {}
    E = PM.vila(); R_['a MESA da vila de prova sai igual com e sem o módulo dos povos'] = turno.mesa(E) == _sem_povos(lambda: turno.mesa(E))
    V = vila_teste.cria(talentos=True); R_['a MESA da vila de teste sai igual com e sem o módulo dos povos'] = turno.mesa(V) == _sem_povos(lambda: turno.mesa(V))
    limpos = all('tracos' not in estado.lutador(V, k) and 'coragem' not in estado.lutador(V, k) for k in V['gente'])
    R_['ninguém da vila de teste vai à luta com traço ou coragem de povo'] = limpos
    a = estado.lutador(E, 'eu'); gera(E, [['pessoa', 'eu', 'povo', 'poe', 'humano']]); b = estado.lutador(E, 'eu')
    R_['quem é humano por escrito luta igual a quem não tem o campo'] = a == b and linha(ficha(a)) == linha(ficha(b)) and 'povo_p' not in b
    ganchos = {g for r in TP.POVOS.values() for g in r['ganchos']}; X = PM.vila()['gente']['eu']
    R_[f'os {len(ganchos)} ganchos dão zero a quem não tem o povo escrito'] = all(not povos.mod(X, g, oficio='forja', metal=True, bem='metal:0', teste='gazua', familia='arco', trad='verde') for g in ganchos)
    ruim = [k for k, v in R_.items() if not v]
    return [('CO1 A PESSOA COMUM NÃO MUDA (no banco: o módulo dos povos não toca quem é humano; os três bancos de hoje, provas.py 600, provas_mundo.py e estresse.py 1500, rodam à parte)',
             ' · '.join(R_) if not ruim else 'ERRADO: ' + ' · '.join(ruim), not ruim)]


def _co2(n):
    """as cinco lutas de semente fixa (dados/semente_fixa_sem_magia.txt), com cada pessoa feita pelo caminho dos povos (povos.gerado, humano)"""
    from pessoas import defesa
    g = lambda nome, nivel, molde='guerreiro': povos.gerado(nome, nivel, TP.HUMANO, molde=molde)
    casos = [
        ('iguais', lambda: [veste(g('a', 50), arma=('espada', R), armadura=('malha', R), escudo=R)], lambda: [veste(g('b', 50), arma=('espada', R), armadura=('malha', R), escudo=R)], 'perto'),
        ('arco', lambda: [veste(g('arq', 50, 'arqueiro'), arma=('arco', R), armadura=('couro', R), arma2=('adaga', R))], lambda: [veste(g('inf', 50), arma=('espada', R), armadura=('malha', R), escudo=R)], 'longe'),
        ('lobos', lambda: [veste(g('h', 30), arma=('espada', 1), armadura=('malha', 1), escudo=1)], lambda: bichos.bando('lobo', n=4), 'perto'),
        ('cinco', lambda: [veste(g(f'a{i}', 40), arma=('lança', 1), armadura=('malha', 1)) for i in range(5)], lambda: [veste(g(f'b{i}', 40), arma=('machado', 1), armadura=('couro', 1), escudo=1) for i in range(5)], 'perto'),
        ('serpe', lambda: [veste(g(f'h{i}', 60), arma=('espada', R), armadura=('malha', R), escudo=R) for i in range(4)], lambda: [bichos.bicho('serpe')], 'perto')]
    L = []; escada = luta.ESCADA; luta.ESCADA = False       # (a parte 2, fase 1b) a escada do medo é a mudança de propósito da fase, medida no EF7: o contrato (DESENHO, B0) quer a luta de
    try:                                                  # antes "dado por dado, salvo a escada do medo"; com ela ligada, o cinco contra cinco e a serpe mudam (quem fraquejou fica acuado)
      for nome, a, b, ini in casos:
        luta.semente(777); v = []
        for _ in range(150):
            S = luta.nova(a(), b(), inicio=ini, quieto=True); luta.corre(S); v.append((S['fim'], S['r'], sum(f['pv'] for f in S['L'])))
        L.append(f"{nome} {sum(1 for x in v if x[0] == 'A')} {sum(x[1] for x in v)} {sum(x[2] for x in v)}")
    finally: luta.ESCADA = escada
    f = ficha(veste(g('x', 50), arma=('espada', R), armadura=('malha', R), escudo=R)); L.append(f"ficha {f['arma']['acerto']} {defesa(f)} {f['pvmax']} {f['folmax']}")
    ref = [x for x in open(os.path.join(AQUI, 'dados', 'semente_fixa_sem_magia.txt'), encoding='utf-8').read().split('\n') if x.strip()]
    igual = L == ref
    return [('CO2 A LUTA SEM POVO: as cinco lutas de semente fixa, com cada pessoa feita pelo caminho dos povos (humano), saem iguais às de hoje, número por número (dados/semente_fixa_sem_magia.txt; com a escada do medo desligada, como no B0 da fase 1b)',
             'iguais' if igual else 'DIFERENTES: ' + ' · '.join(L), igual)]


def _registros_da_vila():
    """os registros da gente da vila de teste, como o vila_teste.cria os monta (antes do talento)"""
    import vila_teste as VT
    out = [(pid, dict(nome=nm, nivel=nv, atributos=padrao(nm, nv, molde=mo)['atributos'], lugar='vila', grau_oficio=gr, maestria=dict(ma), treino=VT.treino_da_mao(ma), moedas=pr, sobre=so), None)
           for pid, nm, so, nv, mo, gr, ma, pr, _ in VT.GENTE]
    for k, c in VT.COMECOS.items():
        out.append(('eu', dict(nome=VT.NOMES[k], nivel=VT.NIVEL, atributos=dict(c['atributos']), lugar='vila', grau_oficio=c['grau_oficio'], maestria=dict(c['maestria']), treino=dict(c['treino']),
                               marca=dict(c['marca']), carga=dict(c['carga']), moedas=VT.PRATA, jogador=True, sobre=c['sobre']), 'fio'))
    return out


def _co3(n):
    import vila_teste as VT
    dif = []; extra = set(); tot = 0
    for s in (1, 7):
        E = estado.novo(s); V = VT.cria(semente=s, talentos=True)
        for pid, r, inc in _registros_da_vila():
            a = talento.nasce(E, pid, r, inc); b = talento.nasce(E, pid, povos.nasce(E, pid, r, TP.HUMANO), inc); tot += 1
            if a['atributos'] != b['atributos'] or a.get('talento') != b.get('talento') or a.get('dom') != b.get('dom'): dif.append(f"{r['nome']} (semente {s})")
            extra |= set(b) - set(a)
            if inc is None:
                v = V['gente'][pid]
                if v['atributos'] != b['atributos'] or v.get('talento') != b.get('talento') or (v.get('dom') or None) != (b.get('dom') or None): dif.append(f"{r['nome']} contra a vila de hoje (semente {s})")
    ok = not dif and extra <= {'povo', 'idade'}
    return [('CO3 O HUMANO QUE NASCE: pelo caminho dos povos (povos.nasce humano, depois talento.nasce), a gente da vila de teste e o personagem de cada começo nascem com os mesmos atributos, talentos e dons da vila de hoje, caminho por caminho; '
             'o registro só ganha o povo e a idade',
             f"{tot} nascimentos conferidos em duas sementes: " + ('todos iguais' if not dif else 'DIFERENTES: ' + ', '.join(dif[:6])) + f"; campos a mais: {', '.join(sorted(extra)) or 'nenhum'}", ok)]


def _co4(n):
    src = os.path.join(AQUI, 'ensaio')
    if not os.path.exists(os.path.join(src, 'relogio.json')): return [('CO4 O SAVE DO JOGADOR', 'não há save em ensaio/ para conferir', True)]
    d = tempfile.mkdtemp(prefix='m10_povos_save_'); antes = os.environ.get('MOTOR10_MUNDO')
    try:
        shutil.copytree(src, os.path.join(d, 'save')); os.environ['MOTOR10_MUNDO'] = os.path.join(d, 'save')
        E = estado.carrega(); P0 = estado.valida(E); pid = estado.eu(E); eu = E['gente'][pid]
        humano = povos.de(eu) == TP.HUMANO and 'povo' not in eu and not povos.voce(E)
        if estado.luta_aberta(E):
            return [('CO4 O SAVE DO JOGADOR (numa cópia)', f"abre: {sn(not P0)}; {eu['nome']} é humano: {sn(humano)}; a luta está aberta no save: a gente de outros povos espera ela fechar (o na_vila recusa)", not P0 and humano)]
        ja = E['lugares'].get('vila', {}).get('povos') is not None
        if ja:
            t = recusa(lambda: povos.na_vila(E)) or ''
            return [('CO4 O SAVE DO JOGADOR (numa cópia): abre, o Maro é humano, a gente de outros povos já entrou e não entra duas vezes',
                     f"abre: {sn(not P0)}; {eu['nome']} é humano: {sn(humano)}; recusa a segunda vez: {sn('duas vezes' in t)}", not P0 and humano and 'duas vezes' in t)]
        g0, i0, l0 = copy.deepcopy(E['gente']), copy.deepcopy(E['itens']['itens']), copy.deepcopy(E['lugares'])
        L = quieto(povos.na_vila, E)
        igual_g = all(E['gente'][k] == v for k, v in g0.items()); igual_i = all(E['itens']['itens'][k] == v for k, v in i0.items())
        igual_l = all({c: x for c, x in E['lugares'][k].items() if not (k == 'vila' and c == 'povos')} == v for k, v in l0.items())
        novos_g = sorted(set(E['gente']) - set(g0)); novos_i = len(set(E['itens']['itens']) - set(i0)); novos_l = sorted(set(E['lugares']) - set(l0))
        P1 = estado.valida(E); t = recusa(lambda: povos.na_vila(E)) or ''; mesa = turno.mesa(E)
        na_vila_ = eu['lugar'] == 'vila' and not estado.fora(E, pid)          # a MESA só mostra quem está aqui se o personagem está na vila
        mostra = any(f"{nm} ({s.split(',')[0]}" in mesa for _, nm, _, _, s, *_ in TP.VILA['gente']) if na_vila_ else True
        ok = not P0 and humano and igual_g and igual_i and igual_l and novos_g == sorted(x[0] for x in TP.VILA['gente']) and not novos_l and not P1 and 'duas vezes' in t and mostra
        return [('CO4 O SAVE DO JOGADOR (o ensaio/, numa cópia: nada é escrito nele): abre, o Maro é humano e o estado está inteiro; a gente de outros povos só se acrescenta (o que existia sai igual, campo por campo) '
                 'e recusa entrar duas vezes; a MESA mostra quem chegou',
                 f"abre inteiro: {sn(not P0)}; {eu['nome']} é humano: {sn(humano)}; o que existia sai igual (gente {sn(igual_g)}, peças {sn(igual_i)}, lugares {sn(igual_l)}); "
                 f"chegaram {len(novos_g)} pessoas e {novos_i} peças, nenhum lugar novo; depois: {'inteiro' if not P1 else 'QUEBRADO: ' + P1[0]}; recusa a segunda vez: {sn('duas vezes' in t)}; {len(L)} linhas contadas",
                 ok)]
    finally:
        os.environ.pop('MOTOR10_MUNDO', None)
        if antes is not None: os.environ['MOTOR10_MUNDO'] = antes
        shutil.rmtree(d, ignore_errors=True)


# ---------------------------------------------------------------- A LEI: CADA POVO CONTRA O HUMANO ----------------------------------------------------------------
def _gente(povo, nome, nivel=50, arma=R, arm=R, familia='espada', material='malha', molde='guerreiro', dom=None):
    """um combatente gerado daquele povo, vestido com peças iguais às do rival (o escudo, se a arma é de uma mão e não é de tiro)"""
    p = povos.gerado(nome, nivel, povo, molde=molde)
    if dom: p['dom'] = dict(dom)
    e = arm if T.FAMILIAS[familia]['maos'] == 1 and familia not in ('arco', 'besta') else None
    return veste(p, arma=(familia, arma), armadura=(material, arm), escudo=e)


def duelo(fa, fb, n, semente=7, **kw):
    """a vitória do lado A, em % (o empate vale meio)"""
    luta.semente(semente); va = 0
    for _ in range(n):
        S = luta.nova(fa(), fb(), quieto=True, **kw); luta.corre(S)
        va += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
    return 100 * va / n


ESPADA, ADAGA, ARCO = dict(), dict(familia='adaga', material='couro'), dict(familia='arco', material='couro', molde='arqueiro')
NIVEIS = ((5, 0), (20, 1), (50, 2))      # (o nível, a categoria das peças dos dois): o Comum, o Incomum e o Raro
LINHAS = [(f"{nome}, nível {nv}{', no escuro' if tempo else ''}", dict(kw, nivel=nv, arma=c, arm=c), ini, tempo)
          for nome, kw, ini in (('espada', ESPADA, 'perto'), ('adaga', ADAGA, 'perto'), ('arco', ARCO, 'longe')) for nv, c in NIVEIS for tempo in ((None, ['escuro']) if nv != 20 else (None,))]
FORTE_ARMA = {'elfo': ['arco'], 'meio-orc': ['maça', 'martelo', 'malho']}      # o caminho forte de arma: o tiro do elfo (o arco; a besta pede o braço que ele não tem) e o peso do meio-orc
PESADAS = ('elfo', 'pequenino', 'gnomo')      # para quem a arma pesada é a desvantagem: ela cai abaixo da faixa, e é essa a prova
_LEI = {}


def _arma(familia, nivel, cat): return dict(familia=familia, nivel=nivel, arma=cat, arm=cat, **(dict(material='couro', molde='arqueiro') if familia in ('arco', 'besta') else {}))


def _lei(n):
    """as linhas da lei, medidas uma vez por N (PO1 e PO2 leem daqui)"""
    if n in _LEI: return _LEI[n]
    N = lutas(n); res = {}
    contra = lambda pv, kw, kw2=None, ini='perto', tempo=None: duelo(lambda: [_gente(pv, pv, **kw)], lambda: [_gente(TP.HUMANO, 'o rival', **(kw2 or kw))], N, inicio=ini, tempo=tempo)
    for pv in OUTROS:
        for nome, kw, ini, tempo in LINHAS: res[(pv, nome)] = contra(pv, kw, None, ini, tempo)
        for f in FORTE_ARMA.get(pv, ()) :
            for nv, c in NIVEIS: res[(pv, 'forte', f, nv)] = contra(pv, _arma(f, nv, c), None, 'longe' if f == 'arco' else 'perto')
        if pv in PESADAS:
            for nv, c in NIVEIS: res[(pv, 'pesada', nv)] = contra(pv, _arma('malho', nv, c))
        for f in dict.fromkeys(['espada', 'arco'] + FORTE_ARMA.get(pv, [])):
            for nv, c in NIVEIS: res[(pv, 'acima', f, nv)] = contra(pv, _arma(f, nv, c), dict(_arma(f, nv, c), arma=c + 1), 'longe' if f == 'arco' else 'perto')
    res['dom'] = duelo(lambda: [_gente(TP.HUMANO, 'o do dom', dom={'fio': 2})], lambda: [_gente(TP.HUMANO, 'o gêmeo')], N, inicio='perto')
    _LEI[n] = (N, res); return _LEI[n]


def _po1(n):
    N, res = _lei(n); out = []; faixa = lambda xs: f"de {pct(min(xs))} a {pct(max(xs))}%"
    linhas = [x[0] for x in LINHAS]
    fora = [f"{pv} {nome} {pct(res[(pv, nome)])}%" for pv in OUTROS for nome in linhas if not 30 <= res[(pv, nome)] <= 68]
    out.append(('PO1a CADA POVO CONTRA O HUMANO DE PEÇAS IGUAIS: espada, adaga e arco, de dia e no escuro, níveis 5, 20 e 50 (a lei nova do Dia 310: de 30 a 68% em toda linha; era de 40 a 60%, e o jogador pediu a diferença grande)',
                ' · '.join(f"{pv} {faixa([res[(pv, x)] for x in linhas])}" for pv in OUTROS) + f" · o Grande Dom contra o gêmeo: {pct(res['dom'])}% ({N} lutas por linha)" + (' · FORA DA FAIXA: ' + ', '.join(fora) if fora else ''), not fora))
    fortes = {pv: {(f, nv): res[(pv, 'forte', f, nv)] for f in fs for nv, _ in NIVEIS} for pv, fs in FORTE_ARMA.items()}
    fora = [f"{pv} {f} no nível {nv} {pct(v)}%" for pv, d in fortes.items() for (f, nv), v in d.items() if not 55 <= v <= 68]
    out.append(('PO1b O CAMINHO FORTE DE ARMA contra o humano, a mesma arma, níveis 5, 20 e 50: o elfo no arco e o meio-orc na maça, no martelo e no malho (de 55 a 68%)',
                ' · '.join(f"{pv}: " + ', '.join(f"{f} " + ' / '.join(pct(d[(f, nv)]) for nv, _ in NIVEIS) for f in FORTE_ARMA[pv]) for pv, d in fortes.items()) + f" ({N} lutas por linha)" + (' · FORA DA FAIXA: ' + ', '.join(fora) if fora else ''), not fora))
    pes = {pv: [res[(pv, 'pesada', nv)] for nv, _ in NIVEIS] for pv in PESADAS}; esp = {pv: [res[(pv, f'espada, nível {nv}')] for nv, _ in NIVEIS] for pv in PESADAS}
    out.append(('PO1c A ARMA PESADA NA MÃO DE QUEM NÃO TEM BRAÇO (o malho; o elfo, o pequenino e o gnomo): sai da faixa por baixo, até 35%, e pelo menos 5 pontos abaixo da espada na mesma mão: é a desvantagem deles',
                ' · '.join(f"{pv} {' / '.join(pct(x) for x in pes[pv])}% (a espada: {' / '.join(pct(x) for x in esp[pv])}%)" for pv in PESADAS), all(x <= 35 and x <= y - 5 for pv in PESADAS for x, y in zip(pes[pv], esp[pv]))))
    return out


def _po2(n):
    N, res = _lei(n); ch = [(k[0], k[2], k[3], v) for k, v in res.items() if isinstance(k, tuple) and k[1] == 'acima']; mx = max(ch, key=lambda x: x[3])
    return [('PO2 A ARMA UMA CATEGORIA ACIMA AINDA DECIDE, contra qualquer povo, na mesma arma (a espada, o arco, e o caminho forte de cada um), níveis 5, 20 e 50: quem a tem vence 70% ou mais (o povo, até 30%; era até 15%, com a lei velha)',
             ' · '.join(f"{pv} {pct(max(v for p, _, _, v in ch if p == pv))}%" for pv in OUTROS) + f" (o pior caso de cada um; o maior: {mx[0]}, {mx[1]}, nível {mx[2]}; {N} lutas por linha)", mx[3] <= 30)]


def _po3(n):
    N = lutas(n); r = {}
    for nome, f in (('humano', lambda: [_gente(TP.HUMANO, 'o humano')]), ('anão', lambda: [_gente('anão', 'o anão')]), ('o Grande Dom', lambda: [_gente(TP.HUMANO, 'o do dom', dom={'fio': 2})])):
        r[nome] = duelo(f, lambda: [bichos.bicho('aranha')], N, inicio='perto')
    ok = r['humano'] + 3 <= r['anão'] <= 95
    return [('PO3 O VENENO: o anão (resiste a veneno, e mais duro) contra a aranha-de-toca, nível 50, espada, malha e escudo Raros: 3 pontos ou mais acima do humano, e a aranha ainda morde (até 95%; a lei velha o prendia ao Grande Dom mais 2)',
             ' · '.join(f"{k} {pct(v)}%" for k, v in r.items()) + f" ({N} lutas por linha)", ok)]


# ---------------------------------------------------------------- OS ATRIBUTOS, OS CAMINHOS FORTES, O CORPO, A CORAGEM, A IDADE ----------------------------------------------------------------
def _po4(n):
    import vila_teste as VT, tabelas_magia as TM, tabelas_regiao as RG, atributos
    E = estado.novo(1); ruins = []; conta = 0; baixo = 99
    bases = [(f'começo {k}', dict(c['atributos'])) for k, c in VT.COMECOS.items()] + [(f'berço {k}', dict(b[3])) for k, b in RG.BERCOS.items()]
    bases += [(f'molde {m} nível {nv}', padrao('x', nv, molde=m)['atributos']) for m in list(T.MOLDES) + list(TM.MOLDES) for nv in (1, 5, 50, 150)]
    for pv, reg in TP.POVOS.items():
        for nome, at in bases:
            r = povos.nasce(E, 'x', dict(nome='x', atributos=at), pv); conta += 1; baixo = min(baixo, min(r['atributos'].values()))
            if any(r['atributos'][a] != max(TP.ATRIBUTO_MIN, v + reg['mods'].get(a, 0)) for a, v in at.items()): ruins.append(f'{pv} ({nome})')
    novos = []                                              # os seis novos (o campo à parte, mods_novos): a mesma pessoa, com e sem o povo
    for pv, reg in TP.POVOS.items():
        for i in range(40):
            q = dict(nome='x', nivel=10, papel='ferreiro'); a, _ = atributos.novos(E, f'n{i}', q); b, _ = atributos.novos(E, f'n{i}', dict(q, povo=pv))
            if any(b[k] - a[k] != reg['mods_novos'].get(k, 0) for k in a): novos.append(f'{pv} {i}')
    W = PM.vila(); igual = []
    for pv in TP.POVOS:
        pid = 'p_' + pv.replace('-', '_'); r = dict(nome=pid, nivel=50, atributos={a: v for a, v in padrao(pid, 50, molde='mago')['atributos'].items() if a in T.ATRIBUTOS[:6]}, lugar='vila', feiticos=['seta'], tradicao='arcano', maestria={'arcano': 4, 'arco': 4})
        gera(W, [['pessoa', 'nasce', pid, povos.nasce(W, pid, r, pv)]]); d = estado.lutador(W, pid); g = povos.gerado(pid, 50, pv, molde='mago', maestria={'arcano': 4, 'arco': 4}, feiticos=['seta'], tradicao='arcano')
        fd, fg = (ficha(veste(dict(x, equip={}), arma=('arco', 1), armadura=('couro', 1))) for x in (d, g))
        igual.append(all(g['atributos'][a] == v for a, v in d['atributos'].items()) and all(d.get(k) == g.get(k) for k in ('tracos', 'coragem', 'povo_p'))
                     and all(fd.get(k) == fg.get(k) for k in ('mana_max', 'pvmax', 'def_fixa', 'furia_p', 'povo_conj')) and all(fd['arma'][k] == fg['arma'][k] for k in ('acerto', 'mult', 'fmult')))
    gente = [k for k, g in TP.GENTE.items() if any(pv not in TP.POVOS or not 0 <= q <= 1 for pv, q in g.items()) or sum(g.values()) > 1 + 1e-9]
    gente += ['a vila de teste'] if sum(TP.VILA['povos'].values()) > 1 + 1e-9 or any(pv not in TP.POVOS for pv in TP.VILA['povos']) else []
    ok = not ruins and not novos and baixo >= TP.ATRIBUTO_MIN and all(igual) and not gente
    return [('PO4 OS ATRIBUTOS: cada um dos seis é o do começo, do berço ou do molde mais o do povo, e os seis novos, os do dado mais os do povo (a soma zero saiu, a pedido do jogador), do nível 1 ao 150, sem ninguém abaixo do mínimo; '
             'o lutador de quem nasceu com o povo leva os mesmos números da pessoa gerada daquele povo (os atributos, os traços, a Mana, o acerto e o dano do tiro, a fúria)',
             f"{conta} nascimentos: " + ('certos em todos' if not ruins else 'ERRADOS: ' + ', '.join(ruins[:5])) + f"; os seis novos: {'certos' if not novos else 'ERRADOS: ' + ', '.join(novos[:5])}"
             + f"; o menor atributo: {baixo}; o lutador igual à pessoa gerada: {sn(all(igual))}; a gente de cada lugar (a página) soma até 1: " + (sn(True) if not gente else 'NÃO: ' + ', '.join(gente)), ok)]


def _po5(n):
    nasc = 20000; E = estado.novo(3); linhas = []; ok = True
    um = lambda c, bom, **k: sum((talento._um(E, f'p{i}', c, **k) >= 1) if bom else (talento._um(E, f'p{i}', c, **k) <= -1) for i in range(nasc)) / nasc * 100
    for pv in OUTROS:
        fs, con = TP.POVOS[pv]['fortes'], TP.POVOS[pv]['contra']; a = [um(c, True, povo=pv) for c in fs]; lerdo = sum(um(c, False, povo=pv) for c in fs); c = um(con, False, povo=pv)
        ok = ok and all(29 <= x <= 35 for x in a) and lerdo == 0 and 20 <= c <= 25; linhas.append(f"{pv}: {' e '.join(f'{f} {pct(x)}%' for f, x in zip(fs, a))}, {con} Lerdo ou pior {pct(c)}%")
    h = um('forja', True); h2 = um('forja', True, povo=TP.HUMANO, inclinacao2='forja'); h2l = um('forja', False, povo=TP.HUMANO, inclinacao2='forja'); af = um('forja', True, povo='anão', inclinacao='forja'); dif = 0
    for i in range(2000):
        base, _ = talento._sorteia(E, f'q{i}')
        if talento._sorteia(E, f'q{i}', povo=TP.HUMANO)[0] != base: dif += 1
        for pv in OUTROS:
            t, _ = talento._sorteia(E, f'q{i}', povo=pv); fora = set(TP.POVOS[pv]['fortes']) | {TP.POVOS[pv]['contra']}
            if {k: g for k, g in t.items() if k not in fora} != {k: g for k, g in base.items() if k not in fora}: dif += 1
    ok = ok and 10.5 <= h <= 13.5 and 29 <= h2 <= 35 and h2l == 0 and 37 <= af <= 43 and dif == 0
    return [('PO5 OS CAMINHOS FORTES: nos dois do povo (três dados, vale o melhor), Jeitoso ou melhor de 29 a 35%, e nunca Lerdo nem Negado; no contra, Lerdo ou pior de 20 a 25%; a segunda inclinação do humano vale como um caminho forte; '
             'a inclinação no caminho forte soma (37 a 43%); os outros caminhos, e o humano sem ela, saem como hoje, caminho por caminho (era um caminho a favor, de 20 a 25%)',
             f"{nasc} nascimentos por povo: " + ' · '.join(linhas) + f" · o humano na forja: {pct(h)}% (hoje, 12%), com a segunda inclinação {pct(h2)}% (Lerdo: {pct(h2l)}%) · o anão com a inclinação na forja: {pct(af)}% · "
             f"2.000 nascidos conferidos nos outros caminhos: {dif} diferentes", ok)]


def _po6(n):
    E = PM.vila(); E['lugares']['vila']['oficina'] = 1; R_ = {}
    for pid, nome, pv in (('pipa', 'Pipa', 'pequenino'), ('gil', 'Gil', 'gnomo'), ('duro', 'Duro', 'anão')): nasce(E, pid, nome, pv)
    nasce(E, 'bento', 'Bento', maestria={'forja': 4})
    s0 = E['itens']['seq']
    gera(E, [['item', 'nasce', item('armadura', 0, material='malha', dono='pipa')], ['item', 'nasce', item('armadura', 0, material='couro', talhe='miúdo', dono='pipa')],
             ['item', 'nasce', item('armadura', 0, material='malha', talhe='miúdo', dono='eu')], ['item', 'nasce', item('armadura', 0, material='couro', talhe='miúdo', dono='gil')],
             ['item', 'nasce', item('armadura', 0, material='malha', dono='duro')], ['item', 'nasce', item('arma', 0, familia='espada', dono='pipa')], ['item', 'nasce', item('escudo', 0, dono='pipa')]])
    gente_pipa, miuda_pipa, miuda_eu, miuda_gil, gente_duro, espada_pipa, escudo_pipa = (f'i{s0 + k:04d}' for k in range(1, 8))
    t = recusa(lambda: ato.vestir(E, 'pipa', gente_pipa)) or ''
    R_['a armadura de gente na pequenina: recusada, com a frase'] = 'não serve no corpo de Pipa' in t and 'oficio.py ajustar' in t
    R_['a miúda no humano: recusada'] = bool(recusa(lambda: ato.vestir(E, 'eu', miuda_eu)))
    R_['a miúda na pequenina e no gnomo, a de gente no anão: servem'] = not any(recusa(lambda i=i, p=p: ato.vestir(E, p, i)) for p, i in (('pipa', miuda_pipa), ('gil', miuda_gil), ('duro', gente_duro)))
    R_['a arma e o escudo não têm corpo'] = not recusa(lambda: ato.vestir(E, 'pipa', espada_pipa)) and not recusa(lambda: ato.vestir(E, 'pipa', escudo_pipa))
    it = lambda i: E['itens']['itens'][i]          # o gravador troca o registro a cada evento: lê-se sempre de novo
    R_['o povos.serve e o pode_vestir dizem o mesmo que o gravador'] = all(povos.serve(it(i), E['gente'][p]) == estado.serve(it(i), E['gente'][p]) and (povos.pode_vestir(E, p, i) == '') == estado.serve(it(i), E['gente'][p])
                                                                           for p in ('pipa', 'gil', 'duro', 'eu') for i in (gente_pipa, miuda_pipa, miuda_eu, gente_duro, espada_pipa))
    with dado_posto([5]): quieto(oficio.ajustar, E, 'bento', gente_pipa, para='pipa')
    R_['ajustada pelo ferreiro, a de gente serve na pequenina'] = it(gente_pipa).get('talhe') == 'miúdo' and not recusa(lambda: gera(E, [['item', miuda_pipa, 'uso', 'poe', None], ['item', gente_pipa, 'uso', 'poe', 'veste']]))
    with dado_posto([5]): quieto(oficio.ajustar, E, 'bento', miuda_eu, para='eu')
    R_['e a miúda, ajustada, serve no humano'] = it(miuda_eu).get('talhe') is None and not recusa(lambda: gera(E, [['item', 'i0002', 'uso', 'poe', None], ['item', miuda_eu, 'uso', 'poe', 'veste']]))
    R_['o talhe do começo segue o corpo do povo'] = all((povos.talhe(pv) == 'miúdo') == (TP.POVOS[pv]['corpo'] == 'miúdo') for pv in TP.POVOS)
    R_['o estado está inteiro'] = not estado.valida(E)
    ruim = [k for k, v in R_.items() if not v]
    return [('PO6 O CORPO: a armadura de outro corpo é recusada ao vestir, com a frase do ferreiro; ajustada, serve; a arma e o escudo não têm corpo',
             ' · '.join(R_) if not ruim else 'ERRADO: ' + ' · '.join(ruim), not ruim)]


def _p_2d20(k):
    """a chance de dois d20 que explodem somarem k ou menos (até 20 o 20 não entra: quem tira 20 passa de 20)"""
    return sum(1 for a in range(1, 20) for b in range(1, 20) if a + b <= k) / 400


def _po7(n):
    import tabelas_bichos as TB
    cd = TB.PAVOR; foge_ate = cd - T.MORAL_QUEBRA
    conta = {}
    for pv in ('pequenino', TP.HUMANO):
        f = ficha(veste(povos.gerado('x', 50, pv), arma=('espada', R), armadura=('malha', R), escudo=R)); bon = f['vontade_b'] + f.get('coragem', 0) + T.MORAL_MAIS
        foge = _p_2d20(foge_ate - bon) * 100; fraq = (_p_2d20(cd - 1 - bon) - _p_2d20(foge_ate - bon)) * 100; conta[pv] = (foge, fraq)
    try:
        rival = (lambda: [__import__('dragoes').dragao('serra', 'jovem')]); quem = 'o dragão jovem da serra'
        d0 = rival()[0]
        if 'apavora' not in ((d0.get('bicho') or {}).get('tracos') or d0.get('tracos') or []): raise SystemExit('o jovem não apavora')      # o lutador do dragão leva os traços no bicho
    except SystemExit: rival = (lambda: [bichos.bicho('dragão')]); quem = 'o dragão do capítulo 6 (o jovem que apavora ainda não existe: frente D)'
    vezes = 2000; fugiu = abalou = 0; luta.semente(11)
    grupo = lambda: [veste(povos.gerado('Pipa', 50, 'pequenino'), arma=('espada', R), armadura=('malha', R), escudo=R)] + [veste(povos.gerado(f'h{i}', 50), arma=('espada', R), armadura=('malha', R), escudo=R) for i in range(3)]
    for _ in range(vezes):
        S = luta.nova(grupo(), rival(), inicio='perto'); luta._abre_rodada(S)          # só o começo da luta: o teste do pavor (lido no registro da luta: o que vem depois é outro susto)
        fugiu += any(x.strip().startswith(('Pipa FOGE (o pavor', 'Pipa SE RENDE (o pavor')) for x in S['log']); abalou += any(x.strip().startswith('Pipa FRAQUEJA (o pavor') for x in S['log'])
    medido = 100 * fugiu / vezes
    ok = conta['pequenino'][0] <= 6 and medido <= 6
    return [('PO7 A CORAGEM CONTRA O PAVOR: o pequenino de nível 50 (coragem +4), num grupo de quatro contra o que apavora, foge até 6% (a conta exata e 2.000 começos de luta)',
             f"a conta: o pequenino foge {pct2(conta['pequenino'][0])}% e fraqueja {pct2(conta['pequenino'][1])}%; o humano foge {pct2(conta[TP.HUMANO][0])}% e fraqueja {pct2(conta[TP.HUMANO][1])}% · "
             f"medido contra {quem}: o pequenino foge {pct(medido)}% e fraqueja {pct(100 * abalou / vezes)}%", ok)]


def _vila_nova(povo, semente=1):
    """a vila nova com o personagem de outro povo, como o vila_teste.py PASTA povo= fará: povos.nasce, depois talento.nasce; as peças do começo no talhe do povo"""
    E = estado.novo(semente)
    E['lugares']['vila'] = dict(nome='a Vila de Prova', em='na Vila de Prova', tipo='vila', cama=True, estoque=dict(comida=2000, prata=2000))
    r = dict(nome='Pipa', nivel=5, atributos=dict(Força=70, Agilidade=60, Vigor=70, Vontade=50, Percepção=50, Afinidade=40), lugar='vila', grau_oficio='diarista',
             maestria={'espada': 2}, treino={'espada': 40}, moedas=30, jogador=True)
    r = talento.nasce(E, 'eu', povos.nasce(E, 'eu', r, povo), 'fio')
    estado.aplica(E, 'gera', [['pessoa', 'nasce', 'eu', r]], texto='o personagem nasce')
    tl = povos.talhe(povo); s0 = E['itens']['seq']
    estado.aplica(E, 'gera', [['item', 'nasce', item('arma', 0, 'Espada de Pipa', familia='espada', dono='eu')], ['item', 'nasce', item('armadura', 0, 'Malha de Pipa', material='malha', dono='eu', **({'talhe': tl} if tl else {}))]], texto='as peças')
    estado.aplica(E, 'gera', [['item', f'i{s0 + 1:04d}', 'uso', 'poe', 'arma'], ['item', f'i{s0 + 2:04d}', 'uso', 'poe', 'veste']], texto='veste')
    return E


def _po8(n):
    R_ = {}; E = estado.novo(5); fora = []
    for pv, r in TP.POVOS.items():
        a, _, mx = r['vida']
        for i in range(200):
            x = povos.nasce(E, f'p{i}', dict(nome='x', atributos=dict(padrao('x', 5)['atributos'])), pv)['idade']
            if not a < x <= a + TP.IDADE_DADO or x > mx: fora.append(f'{pv} {x}')
    R_['quem nasce agora tem a idade de adulto do povo mais um d10'] = not fora
    W = PM.vila(); nasce(W, 'nena', 'Nena', 'pequenino')
    R_['o gravador recusa a idade acima do povo'] = bool(recusa(lambda: gera(W, [['pessoa', 'nena', 'idade', 'poe', TP.POVOS['pequenino']['vida'][2] + 1]])))
    q = copy.deepcopy(W); q['gente']['nena']['idade'] = TP.POVOS['pequenino']['vida'][2] + 1
    R_['o valida acusa quem vive mais que o povo'] = any('não vive' in x for x in estado.valida(q))
    import vila_teste as VT
    V = VT.cria(talentos=True); quieto(povos.na_vila, V)
    R_['a gente de outros povos da vila de teste tem idade de vivo'] = all(V['gente'][k]['idade'] <= TP.POVOS[V['gente'][k]['povo']]['vida'][2] for k, *_ in TP.VILA['gente']) and not estado.valida(V)
    ok_novo = []
    for pv in TP.POVOS:
        N_ = _vila_nova(pv); eu = N_['gente']['eu']; a = TP.POVOS[pv]['vida'][0]; m = turno.mesa(N_)
        ok_novo.append(eu.get('povo') == pv and a < eu['idade'] <= a + TP.IDADE_DADO and not estado.valida(N_) and f"Do povo dos {TP.PLURAL[pv]}, {eu['idade']} anos" in m
                       and (N_['itens']['itens']['i0002'].get('talhe') == povos.talhe(pv)))
    R_['a vila nova com o personagem de cada povo: o povo, a idade, as peças do corpo dele, a linha do Você'] = all(ok_novo)
    ruim = [k for k, v in R_.items() if not v]
    return [('PO8 A IDADE: ninguém vivo passa do máximo do povo; a vila nova dá ao personagem a idade de adulto do povo (mais um d10)',
             ' · '.join(R_) if not ruim else 'ERRADO: ' + ' · '.join(ruim) + (f" ({', '.join(fora[:4])})" if fora else ''), not ruim)]


# ---------------------------------------------------------------- A VANTAGEM E A DESVANTAGEM DE CADA UM (a etapa do Dia 310) ----------------------------------------------------------------
@contextlib.contextmanager
def peso(novo):
    """as contas com o peso do atributo velho (÷ 10) ou o novo (5 + (A − 50) ÷ 5 e 1d6 a cada 10 acima de 40): o povo tem de valer nos dois"""
    velho = T.PESO_NOVO; T.PESO_NOVO = novo
    try: yield
    finally: T.PESO_NOVO = velho


def _seis():
    """os seis povos lado a lado: a mesma pessoa mediana (os doze em 50, nível 5, mão nenhuma), cada uma com o seu povo; e o Aldric, sem povo escrito, por ouvinte e dono do lugar"""
    E = PM.vila(); mercado.funda(E, 'vila', 400); E['lugares']['vila'].update(runas=1, oficina=1)
    for pv, r in TP.POVOS.items():
        pid = _pid(pv); gera(E, [['pessoa', 'nasce', pid, povos.nasce(E, pid, dict(nome=pv, nivel=5, atributos={a: 50 for a in T.ATRIBUTOS[:6]}, lugar='vila'), pv)]])
        E['gente'][pid]['atributos'].update({a: 50 + r['mods_novos'].get(a, 0) for a in T.ATRIBUTOS[6:]})      # os seis novos em 50, sem dado: a comparação é só do povo
    return E


def _pid(pv): return 'x_' + pv.replace('-', '_')


def _passa(E, atr, gancho, **k):
    """a chance de cada povo num teste do atributo com o gancho dele (o 2d20 que explode, a conta exata), contra o número em que o humano fica mais perto da metade"""
    gs = {pv: E['gente'][_pid(pv)] for pv in TP.POVOS}
    f = lambda pv, c: oficio.chance_de(c - T.bonus(gs[pv]['atributos'][atr]) - povos.mod(gs[pv], gancho, **k), T.dados_atr(gs[pv]['atributos'][atr]))
    return _meio(f)


def _meio(f, faixa=range(0, 90)):
    c = min(faixa, key=lambda c: abs(f(TP.HUMANO, c) - 0.5)); return {pv: 100 * f(pv, c) for pv in TP.POVOS}


def _quatro_partes(E):
    """a obra de metal pela conta do contrato da forja (DESENHO.md, 1.1): quatro dados que explodem, os nove atributos por 5 + (A − 50) ÷ 5 (a Sorte dobra), e o gancho do povo em cada uma das
    três partes de trabalho. A chance de cada um contra o total em que o humano fica na metade"""
    b = lambda a: 5 + (int(a) - 50) // 5; D = {0: 1.0}; um = {20 * v + x: 0.05 ** (v + 1) for v in range(4) for x in range(1, 20)}      # um d20 que rola de novo no 20 (até quatro voltas)
    for _ in range(4):
        N_ = {}
        for k, v in D.items():
            for x, w in um.items(): N_[k + x] = N_.get(k + x, 0) + v * w
        D = N_
    soma = {}
    for pv in TP.POVOS:
        p = E['gente'][_pid(pv)]; a = p['atributos']; soma[pv] = sum(b(a[x]) for x in ('Percepção', 'Inteligência', 'Vigor', 'Sabedoria', 'Força', 'Agilidade', 'Sorte', 'Sorte')) + 3 * povos.mod(p, 'obra', oficio='forja', metal=True)
    return _meio(lambda pv, c: sum(w for t, w in D.items() if t + soma[pv] >= c), range(30, 160))


def _dano(familia, ferido=False, nivel=20, cat=1):
    """o dano esperado de um golpe (a chance de acertar × o multiplicador × a força) de cada povo com esta arma, contra a Defesa em que o humano acerta perto da metade; em vezes o do humano.
    `ferido`: a média da luta inteira, metade dela abaixo de metade do PV (a fúria)"""
    F = {pv: ficha(_gente(pv, pv, **{k: v for k, v in _arma(familia, nivel, cat).items()})) for pv in TP.POVOS}; df = F[TP.HUMANO]['arma']['acerto'] + 21; out = {}
    for pv, f in F.items():
        w = f['arma']; v = luta.chance(df - w['acerto']) * w['mult'] * w['fmult']; fu = f.get('furia_p')
        out[pv] = (v + luta.chance(df - w['acerto'] - fu[0]) * w['mult'] * w['fmult'] * (1 + fu[1])) / 2 if fu and ferido and not w['distancia'] else v
    return {pv: v / out[TP.HUMANO] for pv, v in out.items()}


MARGEM, MARGEM_X = 10, 1.10      # a margem clara: 10 pontos de chance, ou 10% do número (o dano, o PV, a Mana, a experiência)


def _coisas(E):
    """{(o povo, a coisa): (os números de todos, em pontos de chance (True) ou em vezes)}, o que cada povo faz melhor que os outros cinco"""
    enc = _meio(lambda pv, c: oficio.conta(E, _pid(pv), 0, 'encanto', contra=c)['acerta'], range(8, 60))
    mana = {pv: estado.mana_max(E['gente'][_pid(pv)]) for pv in TP.POVOS}; xp = {pv: nivel.ganho(E, _pid(pv), fixo=40) for pv in TP.POVOS}
    k = next(iter(habilidade.H.HABILIDADES)); mc = {pv: habilidade.pede_marcas({}, k, 3) / habilidade.pede_marcas(E['gente'][_pid(pv)], k, 3) for pv in TP.POVOS}      # (a pressa: em vezes a de quem não tem povo)
    esc = _meio(lambda pv, c: manha.chance(E, _pid(pv), 'escondido', contra=c)[0])
    return {('anão', 'a obra de metal'): (_quatro_partes(E), True), ('elfo', 'o tiro (o dano da flecha)'): (_dano('arco'), False), ('elfo', 'o rastro'): (_passa(E, 'Percepção', 'rastro'), True),
            ('meio-orc', 'o dano na luta (a espada)'): (_dano('espada', True), False), ('meio-orc', 'o dano na luta (o malho)'): (_dano('malho', True), False),
            ('pequenino', 'a fuga'): (_passa(E, 'Agilidade', 'fuga'), True), ('pequenino', 'andar escondido'): (esc, True),
            ('gnomo', 'o encanto'): (enc, True), ('gnomo', 'a Mana'): (mana, False), ('gnomo', 'abrir fechadura'): (_passa(E, 'Agilidade', 'manha', teste='gazua'), True),
            ('humano', 'a experiência'): (xp, False), ('humano', 'as marcas de habilidade (a pressa)'): (mc, False)}


def _piores(E):
    """{(o povo, a coisa): (os números, em pontos ou em vezes)}, o que cada povo faz pior que os outros cinco"""
    pede = _meio(lambda pv, c: fala.conta(E, _pid(pv), 'eu', 'medio', vont_ouvinte=50, mais_hab=(28 - c, 'x'))['passa'], range(0, 57))      # o número contra é fixo: o que varia aqui é a soma
    cj = {pv: magia_mundo.conjuracao(E, _pid(pv), 'verde') + 10 for pv in TP.POVOS}; preco = {pv: 1 / mercado.compra_vezes(E, _pid(pv)) for pv in TP.POVOS}
    pv_ = {pv: T.pv_max(E['gente'][_pid(pv)]['atributos']['Vigor'], 5) for pv in TP.POVOS}
    return {('anão', 'a fuga'): (_passa(E, 'Agilidade', 'fuga'), True), ('anão', 'colher erva'): (_passa(E, 'Percepção', 'coleta', bem='erva:0'), True), ('anão', 'a Conjuração do verde (mais 10)'): (cj, False),
            ('elfo', 'o PV'): (pv_, False), ('meio-orc', 'o pedido'): (pede, True), ('meio-orc', 'a prata na loja'): (preco, None),
            ('pequenino', 'a arma pesada (o dano do malho)'): (_dano('malho'), False), ('gnomo', 'tirar metal'): (_passa(E, 'Força', 'coleta', bem='metal:0'), True), ('gnomo', 'tirar madeira'): (_passa(E, 'Força', 'coleta', bem='madeira:0'), True)}


def _tabela(ds, melhor):
    """confere cada linha (o dono dela na frente, ou atrás, de todos os outros, pela margem clara) e a escreve"""
    L = []; ruim = []
    for (dono, coisa), (v, pontos) in ds.items():
        fora = [x for pv, x in v.items() if pv != dono]; seg = max(fora) if melhor else min(fora)
        ok = ((v[dono] - seg) if melhor else (seg - v[dono])) >= MARGEM if pontos else (v[dono] > seg if melhor else v[dono] < seg) if pontos is None else (v[dono] >= seg * MARGEM_X - 1e-9 if melhor else v[dono] * MARGEM_X <= seg + 1e-9)
        diz = (lambda x: pct(x) + '%') if pontos else (lambda x: pct2(x))
        L.append(f"{dono}, {coisa}: {diz(v[dono])} contra {diz(seg)}"); ruim += [] if ok else [f'{dono}, {coisa}']
    return L, ruim


def _po9(n):
    E = _seis(); out = []
    for novo in (False, True):
        with peso(novo):
            C = _coisas(E); L, ruim = _tabela(C, True)
            hum = [c for (dono, c), (v, pontos) in C.items() if dono != TP.HUMANO and not ((max(v.values()) - v[TP.HUMANO] >= MARGEM) if pontos else max(v.values()) >= v[TP.HUMANO] * MARGEM_X - 1e-9)]
        out.append((f"PO9{'b' if novo else 'a'} CADA POVO É O MELHOR NA COISA DELE, por margem clara sobre o segundo dos outros cinco (10 pontos de chance, ou 10% do número), com o peso {'novo' if novo else 'velho (÷ 10)'} do atributo: a mesma pessoa mediana, só o povo muda (a conta exata)",
                    ' · '.join(L) + ('' if not ruim else ' · SEM MARGEM: ' + '; '.join(ruim)), not ruim))
        if novo: fim = hum
        else: fim0 = hum
    fim += fim0; T_ = TP.POVOS[TP.HUMANO]
    out.append(('PO9c O HUMANO PAGA A PRESSA: nas coisas dos outros cinco ele nunca é o melhor (sempre 10 pontos ou 10% atrás do dono), nenhum atributo acima, nenhum traço, cego no escuro, e nenhum caminho forte de sangue',
                ('atrás em todas' if not fim else 'ENCOSTA EM: ' + '; '.join(fim)) + f"; atributos {T_['mods'] or 'nenhum'}, traços {T_['tracos'] or 'nenhum'}, caminhos fortes {T_['fortes'] or 'nenhum'}", not fim and not T_['mods'] and not T_['mods_novos'] and not T_['tracos'] and not T_['fortes']))
    return out


def _po10(n):
    E = _seis(); out = []
    for novo in (False, True):
        with peso(novo): L, ruim = _tabela(_piores(E), False)
        out.append((f"PO10{'b' if novo else 'a'} CADA POVO É O PIOR NA DESVANTAGEM DELE, por margem clara sob o penúltimo (10 pontos, ou 10% do número; na loja, o que paga mais caro), com o peso {'novo' if novo else 'velho (÷ 10)'} do atributo",
                    ' · '.join(L) + ('' if not ruim else ' · SEM MARGEM: ' + '; '.join(ruim)), not ruim))
    return out


class _Parou(Exception): pass


@contextlib.contextmanager
def _espia(comeca):
    """para no primeiro teste do dado cujo nome começa assim, antes do dado: guarda o que se somava (o `mais`)"""
    real = teste.rola; visto = []
    def olha(E, o_que, atributo, contra, mais=0, **k):
        if o_que.startswith(comeca): visto.append(mais); raise _Parou()
        return real(E, o_que, atributo, contra, mais=mais, **k)
    teste.rola = olha
    try: yield visto
    finally: teste.rola = real


def _soma_no_dado(faz, comeca, pv):
    """a diferença do `mais` do dado de verdade, no comando de verdade, entre a mesma pessoa com e sem o povo (só o campo: os atributos são os mesmos)"""
    r = []
    for p in (pv, None):
        E, f = faz()
        if p: E['gente']['eu']['povo'] = p
        with _espia(comeca) as visto:
            try: quieto(f, E)
            except _Parou: pass
        if not visto: return None
        r.append(visto[0])
    return r[0] - r[1]


def _po11(n):
    """os ganchos ligados: em cada ponto de conta do motor, a mesma pessoa com e sem o povo escrito difere pelo número da página"""
    import provas_caca as PC, tabelas_habilidades as TH
    R_ = {}; G = lambda pv, g: TP.POVOS[pv]['ganchos'][g]
    def mata(**k): return PC.mundo(1, 'serra', 1, materia={'metal:0': 40, 'madeira:0': 40, 'erva:0': 40}, **k)
    R_['o rastro (caca.sair)'] = _soma_no_dado(lambda: (mata(), lambda E: caca.sair(E, 'eu', 'mata', None, 1)), 'rastrear', 'elfo') == G('elfo', 'rastro')
    for pv, bem in (('anão', 'metal'), ('anão', 'erva'), ('gnomo', 'metal'), ('gnomo', 'madeira')):
        R_[f'a coleta de {bem} do {pv} (caca.coletar)'] = _soma_no_dado(lambda: (mata(), lambda E: caca.coletar(E, 'eu', bem + ':0', 'mata', 1)), 'tirar', pv) == G(pv, 'coleta')[bem]
    E = mata(); a = caca.coleta_conta(E, 'eu', 'mata', 'metal:0'); E['gente']['eu']['povo'] = 'anão'; b = caca.coleta_conta(E, 'eu', 'mata', 'metal:0'); R_['a conta da coleta (caca.coleta_conta) o vê'] = b[0] > a[0] and b[1] > a[1]
    def bicho():
        E = mata(); E['gente']['eu']['marca']['caca'] = dict(ermo='mata', alvo=None, restam=1, com=[], fase='encontro', sangue=None, parou=None, encontro=dict(especie='lobo', n=1, viu='bicho', persegue=True, escuro=False))
        return E, lambda E: caca.fugir(E, 'eu')
    for pv in ('pequenino', 'anão'): R_[f'a fuga do bicho do {pv} (caca.fugir)'] = _soma_no_dado(bicho, 'fugir', pv) == G(pv, 'fuga')
    tot = {}
    for pv in ('pequenino', 'anão', None):                  # a fuga da estrada: o dado do mundo é o mesmo (a mesma chave): só o povo muda o total
        E = PC.mundo(1); E['lugares']['est'] = dict(nome='a Estrada', em='na Estrada', tipo='ermo', estoque={})
        E['gente']['eu']['marca']['viagem'] = dict(sai='vila', estrada='est', com=[], feitos=1, fase='encontro', encontro=dict(tipo='bicho', especie='lobo', n=1))
        if pv: E['gente']['eu']['povo'] = pv
        real = viagem._luta_abre; viagem._luta_abre = lambda *a, **k: ''
        try: t = quieto(viagem.fugir, E, 'eu')
        finally: viagem._luta_abre = real
        tot[pv] = int(t.split('(Agilidade ')[1].split(' ')[0])
    R_['a fuga da estrada (viagem.fugir)'] = all(tot[pv] - tot[None] == G(pv, 'fuga') for pv in ('pequenino', 'anão'))
    # a fala, o ensino, a loja, a experiência, as marcas, o encanto, a Mana, a Conjuração
    E = PM.vila(); mercado.funda(E, 'vila', 400); E['lugares']['vila']['runas'] = 1; nasce(E, 'bento', 'Bento'); nasce(E, 'grug', 'Grug', 'meio-orc'); p = E['gente']['eu']
    def com(pv, f):
        velho = p.pop('povo', None)
        if pv: p['povo'] = pv
        try: return f()
        finally:
            p.pop('povo', None)
            if velho: p['povo'] = velho
    # (a revisão do Dia 310) A OFERTA E A CONTA DIZEM O MESMO: do ESTRANHO (o Bento ainda não o conhece: nem laço, nem memória) o meio-orc paga só o "em todo pedido"; de quem o CONHECE, mais o da
    # opinião. Antes o pedido cobrava os dois de todo ouvinte (−6), e a oferta dizia −4 e "2 a menos de quem o conhece"
    f0, f1 = (com(x, lambda: fala.conta(E, 'eu', 'bento', 'medio')) for x in (None, 'meio-orc')); so_fala = G('meio-orc', 'fala'); so_op = G('meio-orc', 'opiniao'); quer = so_fala + so_op; oferta_ = ' '.join(povos.oferta('meio-orc'))
    do_povo = lambda c: [x for x in c['habs'] if 'do povo (meio-orc' in x]; sn = povos._sinal
    conhece = lambda q: 'eu' in (E['gente'][q].get('lacos') or {}) or q in (p.get('lacos') or {}) or any(m.get('de') == 'eu' for m in E['gente'][q].get('memoria') or [])      # a regra, escrita aqui à parte: um laço, ou uma memória dele
    R_[f'o pedido ao ESTRANHO (fala.conta): {so_fala}, o "em todo pedido" da oferta, e só ele, na conta e no que vai ao dado'] = (f1['soma'] - f0['soma'] == so_fala == f1['mais'] - f0['mais'] and do_povo(f1) == [f"{sn(so_fala)} do povo (meio-orc: a gente desconfia)"]
                                                                                                                  and f"{sn(so_fala)} do povo (meio-orc" in fala.diz_conta(E, f1) and f1['opiniao'] == f0['opiniao'] == 0 and f"{sn(so_fala)} em todo pedido" in oferta_ and not conhece('bento'))
    g1 = com('meio-orc', lambda: fala.conta(E, 'eu', 'grug', 'medio'))
    R_['entre gente do mesmo povo a desconfiança não pesa (nem a linha do povo aparece), e a oferta diz que o pedido pesa "a gente de outro povo"'] = (g1['soma'] == com(None, lambda: fala.conta(E, 'eu', 'grug', 'medio'))['soma'] and not do_povo(g1)
                                                                                                                                           and f"{sn(so_fala)} em todo pedido a gente de outro povo" in oferta_ and '(entre os seus, não)' in oferta_)
    k = next(x for x, r in TH.HABILIDADES.items() if 'Me' in r['origens'] and r['teto'] == 'normal'); E['gente']['bento']['habilidades'] = {k: dict(grau=3, marcas=80, origem='uso', desde=1, dia_grau=None, feitos=[])}
    kf = next(x for x, r in TH.HABILIDADES.items() if 'Me' in r['origens'] and r['teto'] == 'fraco' and not TH.apelao(x)); nasce(E, 'dora', 'Dora'); E['gente']['dora']['habilidades'] = {kf: dict(grau=3, marcas=80, origem='uso', desde=1, dia_grau=None, feitos=[])}
    real = ato.passa
    def ensinou(mestre='bento', k=k):
        """o mestre aceita ensinar? (para no primeiro bloco de treino: só a porta da opinião interessa)"""
        ato.passa = lambda *a, **q: (_ for _ in ()).throw(_Parou()); bolsa = p['moedas']; p['moedas'] = 0      # (a etapa 310, a parte 7) sem prata: quem ele não estima pagaria a lição
        try: quieto(habilidade.ensina, E, 'eu', mestre, k); return True
        except _Parou: return True
        except SystemExit as x: return 'não estima' not in str(x) and str(x)
        finally: ato.passa = real; p['moedas'] = bolsa
    R_['o ensino de quem NÃO o conhece: a opinião 0 que basta ao humano basta ao meio-orc (não há opinião a descontar)'] = (TH.ENSINA_OPINIAO['fraco'] == 0 and not conhece('dora')
                                                                                                                 and com(None, lambda: ensinou('dora', kf)) is True and com('meio-orc', lambda: ensinou('dora', kf)) is True)
    E['gente']['bento']['memoria'] = [dict(de='eu', o_que='x', peso=3, dia=1)]      # daqui em diante o Bento o CONHECE (tem memória dele), e gosta dele
    c0, c1 = (com(x, lambda: fala.conta(E, 'eu', 'bento', 'medio')) for x in (None, 'meio-orc'))
    import unica_gente                                      # com a cara de outro (a Outra Cara), o pedido rola sem a opinião que têm dele: nem ela entra, nem o que se desconta dela
    with unica_gente._modo(unica_gente.FALA, opina=lambda E_, ouvinte, pid_, v: 0): m1 = com('meio-orc', lambda: fala.conta(E, 'eu', 'bento', 'medio'))
    R_[f'o pedido a quem o CONHECE: {quer} (os {so_fala} de todo pedido e os {so_op} da opinião, cada um na sua linha), e a oferta diz os dois; com a cara de outro (a Outra Cara), só os {so_fala}'] = (c1['soma'] - c0['soma'] == quer == c1['mais'] - c0['mais'] and conhece('bento')
        and m1['opiniao'] == 0 and do_povo(m1) == [f"{sn(so_fala)} do povo (meio-orc: a gente desconfia)"]
        and do_povo(c1) == [f"{sn(so_fala)} do povo (meio-orc: a gente desconfia)", f"{sn(so_op)} do povo (meio-orc: a opinião de quem o conhece vale menos)"] and all(x in fala.diz_conta(E, c1) for x in do_povo(c1))
        and c1['opiniao'] == c0['opiniao'] == 3 and f"a opinião de quem o conhece vale {-so_op} a menos no pedido e no ensino" in oferta_)
    E['gente']['bento']['memoria'][0]['peso'] = TH.ENSINA_OPINIAO['normal']      # agora o estima só o bastante para ensinar um humano
    d1 = com('meio-orc', lambda: fala.conta(E, 'eu', 'bento', 'medio'))
    R_['quem gosta POUCO dele (opinião +1) o atende como o estranho, e nunca pior: o desconto come a opinião boa, até zero'] = d1['opiniao'] == TH.ENSINA_OPINIAO['normal'] < -so_op and d1['soma'] == f1['soma']
    R_['o ensino: a opinião que basta ao humano não basta ao meio-orc (habilidade.ensina)'] = com(None, ensinou) is True and com('meio-orc', ensinou) is False
    R_['a loja (mercado.compra_vezes e a peça da prateleira)'] = abs(com('meio-orc', lambda: mercado.compra_vezes(E, 'eu')) - com(None, lambda: mercado.compra_vezes(E, 'eu')) - G('meio-orc', 'preco')) < 1e-9 \
        and com('meio-orc', lambda: mercado.preco_peca_de(E, 'eu', item('arma', 1, familia='espada'))) > com(None, lambda: mercado.preco_peca_de(E, 'eu', item('arma', 1, familia='espada'))) and 'a loja desconfia' in com('meio-orc', lambda: '\n'.join(mercado.ver(E, 'eu')))
    R_['a experiência do humano (nivel.ganho: 40 vira 50, e o teto do dia fica)'] = com('humano', lambda: nivel.ganho(E, 'eu', fixo=40)) == 50 and com(None, lambda: nivel.ganho(E, 'eu', fixo=40)) == 40 and com('humano', lambda: nivel.ganho(E, 'eu', fixo=1000)) == com(None, lambda: nivel.ganho(E, 'eu', fixo=1000))
    R_['as marcas do humano (habilidade.pede_marcas: 10 viram 8)'] = com('humano', lambda: habilidade.pede_marcas(p, k, 1)) == 8 and com(None, lambda: habilidade.pede_marcas(p, k, 1)) == 10
    e0, eg, eo = (com(x, lambda: oficio.conta(E, 'eu', 1, 'encanto')) for x in (None, 'gnomo', 'meio-orc')); E['lugares']['vila']['botica'] = 1; fj = [com(x, lambda: oficio.conta(E, 'eu', 1, 'alquimia'))['mais'] for x in (None, 'gnomo')]
    R_['o encanto (oficio.conta: só no encanto)'] = eg['mais'] - e0['mais'] == G('gnomo', 'encanto') and eo['soma'] - e0['soma'] == G('meio-orc', 'encanto') and eg['acerta'] > e0['acerta'] > eo['acerta'] and fj[0] == fj[1]
    R_['a Mana do gnomo (estado.mana_max e o lutador)'] = com('gnomo', lambda: estado.mana_max(p)) - com(None, lambda: estado.mana_max(p)) == G('gnomo', 'mana') and com('gnomo', lambda: estado.lutador(E, 'eu')['mana_max']) == com('gnomo', lambda: estado.mana_max(p))
    R_['a Conjuração do verde do anão, fora da luta e nela'] = com('anão', lambda: magia_mundo.conjuracao(E, 'eu', 'verde')) - com(None, lambda: magia_mundo.conjuracao(E, 'eu', 'verde')) == G('anão', 'conjura')['verde'] \
        and com('anão', lambda: magia_mundo.conjuracao(E, 'eu', 'arcano')) == com(None, lambda: magia_mundo.conjuracao(E, 'eu', 'arcano')) and _conj_na_luta('verde') == G('anão', 'conjura')['verde'] and _conj_na_luta('arcano') == 0
    # os dois que a FORJA chama: provados sozinhos
    a, g = dict(povo='anão'), dict(povo='gnomo'); R_["povos.mod(p, 'obra', oficio=, metal=): só na obra de metal do anão"] = povos.mod(a, 'obra', oficio='forja', metal=True) == povos.mod(a, 'obra', oficio='forja') == G('anão', 'obra')['metal'] > 0 \
        and povos.mod(a, 'obra', oficio='couro', metal=False) == povos.mod(a, 'obra', oficio='forja', metal=False) == povos.mod(a, 'obra', oficio='couro') == povos.mod(g, 'obra', oficio='forja', metal=True) == povos.mod({}, 'obra', oficio='forja', metal=True) == 0
    # a fúria e a arma pesada, na ficha e na luta
    f = ficha(_gente('meio-orc', 'o orc')); f['pv'] = f['pvmax']; w = f['arma']; cheio = luta._furia(f, w); f['pv'] = f['pvmax'] // 2 - 1; R_['a fúria: só abaixo de metade do PV, e só de perto'] = not cheio and luta._furia(f, w) and not luta._furia(f, dict(w, distancia=True)) and not luta._furia(ficha(_gente(TP.HUMANO, 'h')), w)
    luta.semente(3); S = luta.nova([_gente('meio-orc', 'Grug')], [_gente(TP.HUMANO, 'o rival')], inicio='perto'); quieto(luta.corre, S); R_['a luta diz a fúria uma vez'] = sum('a FÚRIA de Grug' in x for x in S['log']) == 1
    q = povos.gerado('p', 20, 'pequenino'); q['atributos']['Força'] = 80; h = dict(q, povo_p=None); ap, ah = (ficha(veste(dict(x), arma=('malho', 1)))['arma'] for x in (q, h)); ep, eh = (ficha(veste(dict(x), arma=('espada', 1)))['arma'] for x in (q, h))
    R_['a arma pesada pede 10 de Força a mais ao pequenino (−2 no acerto, +1 de fôlego), e a espada não'] = ap['acerto'] == ah['acerto'] - TP.POVOS['pequenino']['ganchos']['peso_pesado'] // T.FALTA_ACERTO and ap['folego'] == ah['folego'] + 1 and ep['acerto'] == eh['acerto']
    ruim = [k for k, v in R_.items() if not v]
    return [('PO11 OS GANCHOS LIGADOS (povos.mod): em cada ponto de conta do motor, no comando de verdade, a mesma pessoa com e sem o povo escrito difere pelo número da página, e a mesa o diz',
             f"{len(R_)} pontos: " + (' · '.join(R_) if not ruim else 'ERRADO: ' + ' · '.join(ruim)), not ruim)]


def _conj_na_luta(trad):
    """a diferença da Conjuração na luta (magia.conj) do anão para a mesma pessoa sem o povo"""
    import magia
    fe = next(k for k, r in T.FEITICOS.items() if r['de'] == trad); v = []
    for pv in ('anão', None):
        p = padrao('m', 20, molde='mago', maestria={trad: 4}); p.update(feiticos=[fe], tradicao=trad)
        if pv: p['povo_p'] = pv
        S = luta.nova([veste(p, arma=('adaga', 0))], [_gente(TP.HUMANO, 'o rival')], inicio='perto', quieto=True); v.append(magia.conj(S, S['L'][0], fe)[0])
    return v[0] - v[1]


def _po12(n):
    """a oferta do nascimento: o jogador lê, de cada povo, a vantagem, a desvantagem, os números dos doze e os caminhos fortes; e o texto sai dos números da página"""
    R_ = {}; faltam = []
    for pv, r in TP.POVOS.items():
        t = '\n'.join(povos.oferta(pv)); bem, mal = povos.diz_ganchos(pv)
        quer = [r['vantagem'][0], r['desvantagem'][0], r['frase']] + [f"{a} {povos._sinal(v)}" for a, v in {**r['mods'], **r['mods_novos']}.items()] + [povos._caminho(c) for c in r['fortes']] + bem + mal + ([povos._caminho(r['contra'])] if r['contra'] else [])
        faltam += [f'{pv}: {x}' for x in quer if x not in t]
        ns = sum(len(v) if isinstance(v, dict) else 1 for v in r['ganchos'].values()) + len(r['tracos']) + bool(r['coragem']) + (r['corpo'] == 'miúdo')
        if len(bem) + len(mal) != ns: faltam.append(f'{pv}: {ns} coisas, {len(bem) + len(mal)} ditas')
        if not bem or not (mal or r['desvantagem'][1]): faltam.append(f'{pv}: sem os dois lados')
    R_['cada povo com os dois lados, os números e os caminhos, e tudo o que ele soma'] = not faltam
    E = _mundo_novo(); o = cria.ofertas(E); quieto(cria.perguntas, E); q = E['turno']['perguntas'][0]
    R_['o cria.ofertas mostra os seis inteiros'] = all('\n'.join('   ' + x for x in povos.oferta(pv)[1:]) in o for pv in TP.POVOS) and all(f"{cria.LETRAS[i]}) {TP.POVOS[pv]['frase'] and pv}: {TP.POVOS[pv]['frase']}" in o for i, pv in enumerate(TP.POVOS))
    R_['a pergunta do povo diz os dois lados'] = all(TP.POVOS[pv]['vantagem'][0].lower() in str(q) and TP.POVOS[pv]['desvantagem'][0].lower() in str(q) for pv in TP.POVOS)
    R_['a segunda inclinação só do humano'] = bool(recusa(lambda: cria.nasce(E, 'anão', 0, 'fio', 'X', 'forja'))) and not recusa(lambda: cria.nasce(E, 'humano', 0, 'fio', 'Prova', 'forja'))
    m = turno.mesa(E); R_['a MESA do nascido diz a vantagem e a desvantagem'] = f"Do povo dos humanos, {E['gente']['eu']['idade']} anos. " in m and 'a experiência rende 25% a mais' in m and not estado.valida(E)
    ruim = [k for k, v in R_.items() if not v]
    return [('PO12 A OFERTA DO NASCIMENTO: cada povo com a vantagem, a desvantagem, os números dos doze e os caminhos fortes, e o texto sai dos números (nenhuma coisa que ele soma fica por dizer)',
             ' · '.join(R_) + f"; a oferta dos seis: {sum(len(x) for pv in TP.POVOS for x in povos.oferta(pv))} letras" if not ruim else 'ERRADO: ' + ' · '.join(ruim) + (': ' + ', '.join(faltam[:5]) if faltam else ''), not ruim)]


def _mundo_novo():
    """um mundo do gerador, sem personagem (o do banco da região)"""
    import provas_regiao as PR
    return PR.mundo(3)


def _po13(n):
    """O SAVE DO MUNDO NOVO, numa cópia: abre inteiro, ninguém muda de número, os ganchos valem na hora, e alguém de cada povo nasce nele"""
    src = os.path.join(AQUI, 'mundo')
    if not os.path.exists(os.path.join(src, 'relogio.json')): return [('PO13 O SAVE DO MUNDO NOVO', 'não há save em mundo/ para conferir', True)]
    d = tempfile.mkdtemp(prefix='m10_povos_mundo_'); antes = os.environ.get('MOTOR10_MUNDO')
    try:
        shutil.copytree(src, os.path.join(d, 'save'), ignore=shutil.ignore_patterns('saidas', 'lutas')); os.environ['MOTOR10_MUNDO'] = os.path.join(d, 'save')
        E = estado.carrega(); P0 = estado.valida(E); vivos = {k: p for k, p in E['gente'].items() if p['estado'] == 'vivo'}; outros = {k: p for k, p in vivos.items() if povos.de(p) != TP.HUMANO}
        faixa = [k for k, p in outros.items() if p['pv'] > estado.pv_max(p) or estado.mana(p) > estado.mana_max(p) or (isinstance(p.get('idade'), int) and p['idade'] > TP.POVOS[p['povo']]['vida'][2])]
        vale = all(estado.lutador(E, k).get('povo_p') == p['povo'] for k, p in outros.items()); mesa = turno.mesa(E); nasceram = []; tortos = []
        if not any(p.get('jogador') and p['estado'] == 'vivo' for p in E['gente'].values()) and not estado.luta_aberta(E):
            for i, pv in enumerate(TP.POVOS):
                X = copy.deepcopy(E); r = recusa(lambda: cria.nasce(X, pv, i % len(cria.bercos(X)), 'fio', 'Prova', 'forja' if pv == TP.HUMANO else None)); P = estado.valida(X); nasceram.append(pv)
                if r or P or f"Do povo dos {TP.PLURAL[pv]}" not in turno.mesa(X): tortos.append(f'{pv}: {r or P[:1] or "a mesa não o diz"}')
        ok = not P0 and not faixa and vale and mesa and not tortos
        return [('PO13 O SAVE DO MUNDO NOVO (o mundo/, numa cópia: nada é escrito nele): abre inteiro; a gente viva de outros povos segue na faixa do PV, da Mana e da idade, e o que o povo soma vale nela na hora; e, com a cadeira vaga, alguém de cada povo nasce nele com o estado inteiro',
                 f"inteiro: {sn(not P0)}" + (f' ({P0[0]})' if P0 else '') + f"; {len(vivos)} vivos, {len(outros)} de outros povos, fora da faixa: {len(faixa)}; o povo na luta deles: {sn(vale)}; nasceram: {', '.join(nasceram) or 'ninguém (o personagem vive)'}" + (f"; TORTOS: {'; '.join(tortos)}" if tortos else ''), bool(ok))]
    finally:
        os.environ.pop('MOTOR10_MUNDO', None)
        if antes is not None: os.environ['MOTOR10_MUNDO'] = antes
        shutil.rmtree(d, ignore_errors=True)


# ---------------------------------------------------------------- o banco ----------------------------------------------------------------
METAS = (_co1, _co2, _co3, _co4, _po1, _po2, _po3, _po4, _po5, _po6, _po7, _po8, _po9, _po10, _po11, _po12, _po13)


def provas(n=300):
    """as metas dos povos: a lista de (nome, o que deu, passa). Roda num MOTOR10_MUNDO temporário (nada se grava em mundo nenhum)"""
    d = tempfile.mkdtemp(prefix='m10_povos_'); antes = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d; res = []
    try:
        for f in METAS:
            try: res += f(n)
            except SystemExit as x: res.append((f.__name__.strip('_').upper(), f'RECUSADO NO MEIO: {x}', False))
    finally:
        os.environ.pop('MOTOR10_MUNDO', None)
        if antes is not None: os.environ['MOTOR10_MUNDO'] = antes
        shutil.rmtree(d, ignore_errors=True)
    return res


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print(f'BANCO DE PROVAS DOS POVOS (a etapa 4b e a do Dia 310; {lutas(n)} lutas por linha)\n')
    res = provas(n)
    for nome, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nome}: {deu}")
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} provas passam.')
    return all(p for _, _, p in res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
