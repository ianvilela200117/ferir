#!/usr/bin/env python3
"""provas_terras.py — A ETAPA DA VARIEDADE: A PROVA DOS LUGARES COM REGRA (terras.py; o desenho: 13_lugares.md, §2, §3, §4, §11, §15 e §16).      (variedade)

As metas, escritas ANTES de rodar:
  A1 O AVISO: em 12.000 idas simuladas pelos 17 lugares que têm golpe ou rastro (o mar escolhe, e tem a prova dele), com companhia, preparo, hora e atos ao acaso: zero golpes, ferimentos, prisões, lutas e mortes sem o aviso mostrado num passo ANTERIOR daquela ida; e zero em quem sai no aviso. Pelo comando de verdade: `descansar 6` na galeria da vela PARA no aviso, e nenhum texto traz o aviso e o golpe juntos.
  A2 O PREPARO: na média dos lugares, golpe em 55% a 75% das idas de 3 blocos sem preparo nenhum, e em até 12% com os três certos, na média e em CADA lugar; de quem insiste mais três passos depois do primeiro golpe, morrem 15% a 30% nos lugares cujo golpe fere a companhia inteira.
  A3 NÃO SE TROCAM: a melhor companhia de um lugar (o que leva, quem vai, a hora), levada a outro, sai 20% pior ou mais em pelo menos 90% dos 153 pares.
  A4 A LOTAÇÃO: em 364 dias perseguindo tudo: 4 a 7 lugares abertos, 3 a 9 unidades de Épico para cima, no máximo 1 Lendária em cada ano (Épica é a categoria 3, Lendária a 5, e a Mítica se conta à parte); o Terceiro Sino dá em média de 4,5 a 6 golpes a quem escuta. Um ano de `tirar` de verdade (o comando, os veios do mundo, a mesma mão de mestre), em oito sementes, dá na média de 3 a 9, e nunca mais de 1 Lendária.
  A5 AS SAÍDAS: todo ato de todo lugar roda no jogo de verdade, com `estado.valida` vazio; todo preso, refém, enterrado, adormecido, deixado e chamado tem uma saída que o jogo aceita; a marca some ao sair, ao morrer e ao cair.
  A6 O MAR: as 13 respostas dos 6 encontros; até 3 blocos, um encontro no máximo; o barco não anda sem resposta.
  A7 O SEGREDO E A PRATA: nenhuma tela traz um literal do Mestre antes da hora; a prata do mundo é a mesma em cada comando; palavra errada sai limpa, em TODO comando; nenhuma tela fala do desenho ("seção 4", "área 12").
  A8 O SILÊNCIO: sem o marco, uma caçada, uma descida e uma travessia saem idênticas byte a byte com o módulo ligado e desligado.
  A9 O CUSTO: com tudo aberto, a virada em até 8 ms, o save cresce menos de 1 KB por semana, a MESA até 250 bytes.
  A10 A FORÇA (luta.duelos, var=True): o guarda do posto ganha de um homem de peça Comum em 80% ou mais, e perde para quatro Incomuns em 60% ou mais; os mortos do Campo, contra quatro de peças Incomuns: quem tomou um lado ganha em 60% a 97%; quem não respondeu tem os dois em cima, e ganha em 10% a 50%.
  A11 O QUE SE PAGA: o que a tela promete acontece, uma vez, no jogo de verdade: a ida velha não tranca os outros lugares; a licença do Sino, com e sem Bancada; as três leis do Buraco, diferentes depois de 30 dias; o que o Eco tira e o que sobe dele; o favor da coroa e a promessa do Casal; o barril e a mão no mar; os recusados do Campo; o preparo que se gasta; o silêncio de um homem só; o tempo da Areia Lenta; a pena do Sino, que começa ao subir; o ano da Lendária.

  A12 O COMANDO DE VERDADE: o que o jogador digita (`python3 terras.py ...`, num processo novo, com o save lido e gravado em disco a cada um) faz o mesmo que o comando em memória: o mundo que sai é igual, no Fundo, nas Caldeiras com obra, no refém da
     Mata, nas respostas do mar e na Vela, onde um comando gasta um bloco; e nenhum ponto tem função do `__main__`, nem a mesma função duas vezes.
  A13 NINGUÉM PASSA POR CIMA: nenhum comando de muitos blocos dá mais de um golpe; o sono nas Caldeiras conta, e para no aviso; o patamar vazio do Eco não oferece o que já foi; o lugar que acabou o diz, na página e na chegada; sem voz e sem letra, por toda porta.

  A15 O ACABAMENTO: o que ele não sabe tirar recusa antes do bloco; a chance se diz antes do dado, pela conta que rola; o `pedir` do Posto vale só naquela ida e a porta aberta diz por onde se passa; a tela não promete chance que o jogo recusa; quem o lugar pede vai até ele pelo contrato de verdade, sem preço para onde não vai e com o limite dito antes da prata; e as frases.
Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_terras.py [A1 A5 ...]"""
import concurrent.futures, contextlib, glob, hashlib, io, json, os, pickle, random, re, secrets, shutil, subprocess, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_terras_'); os.environ['MOTOR10_MUNDO'] = _TMP.name; os.environ['MOTOR10_SEM_LEITURA'] = '1'      # a tela não ensaia as cem lutas da conta (leitura.py: assim anda a bateria); a leitura tem a prova dela
_R = random.Random(713); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, peso, caca, contrato, masmorra, viagem, regiao, luta, ganchos as G, etapa_variedade as V, tabelas as T, tabelas_mundo as M, tabelas_segredo as TS, classe, reinos as R, reinos_leis as RL
import terras as Z, tabelas_terras as TT, tabelas_terras_veios as TV
G.carrega(); CONFERE = contrato.confere; contrato.confere = lambda *a, **k: None      # quem vai junto, aqui, vai: o contrato tem a prova dele
__import__('porta').P.MEDE = 40; VIRA = ato._mundo_vira, classe.fim_do_ato
def mundo_todo(sim): ato._mundo_vira, classe.fim_do_ato = VIRA if sim else (Z.virada, lambda E, pid: None)
mundo_todo(False)      # o quadro de missões de perto ensaia cada caça 40 vezes, e não 200: a porta tem a prova dela; e a virada: aqui só vira o mundo dos lugares; nem o reconhecer das classes corre a cada ato; o mundo inteiro vira na A8, no sorteio da A14 (30 dias dele) e nos processos da A12
RES = {}; T0 = time.time(); TELAS = []; PRATA = []
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
def h(x): return hashlib.sha1(json.dumps({k: v for k, v in x.items() if k != '_andou'} if isinstance(x, dict) else x, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='a prova')
def txt(r): return r if isinstance(r, str) else (r or {}).get('texto', '') if isinstance(r, dict) else r[0] if isinstance(r, tuple) else ''
def cmd(E, *a):
    p0 = R.prata_total(E); s = txt(q(Z.comando, E, estado.eu(E), list(a))); TELAS.append(s); PRATA.append((R.prata_total(E) - p0, a)); return s
def tela(E): eu = estado.eu(E); TELAS.append('\n'.join([*Z.mesa(E), *map(str, Z.voce(E)), *map(str, Z.retomar(E)), txt(q(Z.comando, E, eu, []))]))


# ---------- a companhia de mentira, e a ida sem tela ----------
ATR = ('Força', 'Vigor', 'Agilidade', 'Vontade', 'Percepção', 'Inteligência', 'Empatia', 'Astúcia', 'Carisma')
def gente(r, n=3, ferro=None, sono=None): return [dict(id=f'p{i}', nome=f'P{i}', chefe=i == 0, atr={a: r.gauss(55, 8) for a in ATR}, pv=1.0, ferro=r.choice([1, 4, 6, 9]) if ferro is None else ferro, chapa=r.random() < .6, curado=r.random() < .3, laco=r.choice([0, 5, 20, 45]), sono=r.choice([0, 1, 2, 3]) if sono is None else sono, povo='humano', picareta=i == 0) for i in range(n)]
def hora(k, r, prep, i):
    b = 1 if 'b' in prep and k == 'lingua' else 2 if 'c' in prep and k == 'campo' else r.choice([3, 4, 5]) if k == 'campo' else r.choice([1, 2, 3, 4]); return (b + (i // 3 if k == 'terceiro' else i)) % 6
SAI = {'mata': ('sai',), 'areia': ('largar', 'volta'), 'boca': ('subir',), 'fundo': ('subir',), 'terceiro': ('largar',)}      # como se sai de cada um, no aviso
def ida(k, r, prep='', atos=None, sai=False, insiste=0, g=None):
    """dict(golpes, mortos, antes: algum mal sem o aviso num passo anterior)"""
    g = g or gente(r, sono=0 if k == 'lenta' and 'b' in prep else None); prep += ''.join(x for x in Z._de_graca(k, len(g)) if x not in prep); t = dict(preparo=prep, folga=min(3, len(prep))); d = Z.DadoMudo(r); P = list(atos or Z.PLANO.get(k) or ('bloco',) * 3); antes = 0; n1 = None; i = 0; tot = len(P) if not insiste else 16
    def um(a):
        nonlocal antes
        viu = bool(t.get('aviso')); C = Z.Cena(k, t, g, d, bl=hora(k, r, prep, i), c=dict(luz=1, peso=6, rastros=r.choice([0, 0, 1, 2]) if atos else 0)); Z.passo(C, a)
        if any(o[0] in ('golpe', 'pv', 'morre', 'luta') for o in C.out) or t['fora'] and not viu: antes += not viu
        return C
    while i < tot:
        a = P[i] if i < len(P) else {'mata': 'sai', 'terceiro': 'bater', 'areia': ('ir:longe', 'volta')[i % 2]}.get(k, 'bloco'); C = um(a); i += 1
        if t.get('aviso') and sai:
            if not t['golpes']: [um(a) for a in SAI.get(k, ())]
            break
        if t['golpes'] and n1 is None: n1 = i
        if Z.para(C) or insiste and n1 is not None and i >= n1 + insiste: break
    return dict(golpes=t['golpes'], mortos=sum(1 for x in g if x.get('morto')), n=len(g), antes=antes, sino=t.get('n', 0))


COM_GOLPE = [k for k in Z.REGRA if k not in ('encruzilhada', 'casal')]
def A1():
    r = random.Random(1); ACT = {k: [a for a in ('bloco', 'bloco', 'bloco', *Z.ATOS[k], 'ir:perto', 'ir:longe', 'ir:quarta', 'arranca', 'lenha', 'luta')] for k in Z.REGRA}; mal = saiu = 0; N = 0; K = list(Z.REGRA)
    for i in range(12000):
        k = K[i % len(K)]; prep = ''.join(x for x in 'abc' if r.random() < .3); livre = r.random() < .5
        A = [r.choice(ACT[k]) for _ in range(r.randint(2, 9))] if livre else None
        if A: A = [a if ':' in a or a not in ('ir', 'lado', 'lei', 'preparo') else {'ir': 'ir:meio', 'lado': 'lado:a', 'lei': 'lei:aberta', 'preparo': 'bloco'}[a] for a in A]
        if A and k == 'campo' and i % 2: A[0] = 'lado:' + r.choice('ab')      # tomar um lado ao chegar, antes de a pergunta vir
        s = r.random() < .5; x = ida(k, r, prep, A, sai=s); N += 1; mal += x['antes']
        if s: saiu += x['golpes'] > 0 and k not in ('casal',) or x['mortos'] > 0
    diz('A1 nenhum mal sem o aviso mostrado antes', mal == 0, f'{N} idas, {mal}'); diz('A1 quem sai no aviso sai inteiro', saiu == 0, saiu)
    # o comando de vários blocos, de verdade: dormir seis na galeria da vela, em doze mundos; o segundo comando, dado depois de ler o aviso, é que pode trazer o golpe
    avi = junto = parou = golpe = 0; ruim = []
    for i in range(12):
        E = na_vela(i); eu = estado.eu(E); g0 = 0
        for vez in range(3):
            if not Z._t(E, eu) or (estado.descida(E, eu) or {}).get('fase') != 'anda': break
            viu = Z._t(E, eu).get('aviso'); s = txt(q(masmorra.descansar, E, eu, 6)); t = Z._t(E, eu) or {}; g = t.get('golpes', g0); novo = 'AVISO: ' in s; avi += novo; parou += novo and 'PAROU' in s; junto += novo and g > g0 or g > g0 and not viu or g - g0 > 1; golpe += g > g0; g0 = g; TELAS.append(s)
        ruim += estado.valida(E)[:1]
    diz('A1 `descansar 6` para no aviso, e o golpe só vem no comando seguinte', avi >= 5 and junto == 0 and golpe >= 1 and not ruim, f'{avi} avisos, {parou} paradas, {golpe} golpes, {junto} juntos')


INTEIRA = ('caldeiras', 'colo', 'vela', 'areia')      # onde o golpe é de todos e fere; nos outros o que se paga é luta, prisão, dia ou carga
def A2():
    r = random.Random(2); s = {k: sum(ida(k, r)['golpes'] > 0 for _ in range(700)) / 700 for k in COM_GOLPE + ['encruzilhada', 'casal']}; c = {k: [ida(k, r, 'abc') for _ in range(700)] for k in COM_GOLPE}; c = {k: sum(x['golpes'] > 0 for x in v) / 700 for k, v in c.items()}
    ms = sum(s[k] for k in COM_GOLPE) / len(COM_GOLPE); mc = sum(c.values()) / len(c); diz('A2 sem preparo, 55% a 75%', .55 <= ms <= .75, f'{ms:.0%} · ' + ' '.join(f'{k} {v:.0%}' for k, v in s.items())); diz('A2 com os três, até 12%, na média e em cada lugar', mc <= .12 and max(c.values()) <= .12, f'{mc:.0%} · o pior: {max(c, key=c.get)} {max(c.values()):.0%}')
    z = {}
    for k in INTEIRA: X = [x for x in (ida(k, r, insiste=3) for _ in range(500)) if x['golpes']]; z[k] = sum(x['mortos'] / x['n'] for x in X) / max(1, len(X))
    m = sum(z.values()) / len(z); diz('A2 de quem insiste, morrem 15% a 30%', .15 <= m <= .30, f'{m:.0%} · ' + ' '.join(f'{k} {v:.0%}' for k, v in z.items()))


# o que cada companhia leva, em coisas (as letras de TT.PREPARO): a letra do outro lugar vale se a companhia já a cumpre sem saber
def coisas(k):
    F = set()
    for y in TT.PREPARO[k]:
        p = y.split(' ')[0].split(':'); F.add((p[0], ':'.join(p[1:]) or y)) if p[0] not in ('diz', 'tem', 'sem') else F.add((p[0], y))
        if p[0] == 'madeira': F.add(('tem', 'tem:madeira'))
        if p[0] == 'com' and '|' in y: F |= {('com', x) for x in y[4:].split('|')}
    return F
def leva(k, para):
    F = coisas(k); return ''.join(l for l, y in zip('abc', TT.PREPARO[para]) if not y.startswith('diz') and any(x[1] and (x[1] in y or y in x[1]) and (x[0] == y.split(':')[0]) for x in F))
def A3():
    r = random.Random(3); K = list(Z.T_); cu = {}
    def custo(k, prep, de=None):
        if k in ('mar', 'encruzilhada'): return None
        if k == 'casal': return .02 + TT.CASAL['rastro'] * .5 ** len(prep)
        c = cu.get((k, prep))
        if c is None: X = [ida(k, r, prep) for _ in range(300)]; c = cu[k, prep] = .02 + sum(x['golpes'] > 0 for x in X) / 300 + 2 * sum(x['mortos'] for x in X) / 900
        return c
    pares = bons = dire = nd = 0; ruins = []
    for i, a in enumerate(K):
        for b in K[i + 1:]:
            v = []
            for x, y in ((a, b), (b, a)):
                m = custo(y, 'abc')
                if m is not None: ok = custo(y, leva(x, y)) >= 1.2 * m; v.append(ok); nd += 1; dire += ok
            pares += 1; bons += bool(v) and all(v); ruins += [f'{a}/{b}'] * (not (v and all(v)))
    diz('A3 90% dos 153 pares não se trocam', pares == 153 and bons >= .9 * pares, f'{bons} de {pares}, nos dois sentidos · {dire} de {nd} sentidos · os que se trocam: {", ".join(ruins)}')


# ---------- o mundo ----------
_B = {}
def cru():
    if 'cru' not in _B: E = gera.mundo(5)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); _B['cru'] = pickle.dumps(E, 5)
    E = pickle.loads(_B['cru']); estado.da_etapa_registra(E); return E
def entrou():
    if 'v' not in _B: E = cru(); q(V.entra, E, frentes=('reinos', 'alma')); p0 = R.prata_total(E); E = cru(); q(V.entra, E, frentes=('reinos', 'alma', 'terras')); _B['v'] = pickle.dumps(E, 5); diz('A5 a entrada: nenhuma prata, nada nele, nenhum lugar aberto, válida', R.prata_total(E) == p0 and not estado.valida(E) and not Z.conhece(E, estado.eu(E)) and not any(Z.lugar(E, k).get('aberto') for k in Z.T_))
    E = pickle.loads(_B['v']); estado.da_etapa_registra(E); return E
def aberto():
    """todas as pontes, as cidades de fora acordadas uma a uma, os dezoito abertos, três companheiros e o que levar"""
    if 'a' in _B: E = pickle.loads(_B['a']); estado.da_etapa_registra(E); return E
    E = entrou(); eu = estado.eu(E); RV = R.parte('vida'); [q(RV.abre_ponte, E, r) for r in ('r_orvalia', 'r_quitania', 'r_grundar', 'r_mares')]; ab = {}
    for k in Z.T_:
        for v in (Z.segredo('ONDE').get(k) or {}).get('vizinhos') or (['pinhal_do_ferro'] if k == 'cratera' else []):
            if not Z._pop(E, v): q(RV.acorda, E, v)
        ab[k] = q(Z.abre, E, k, eu, 'a prova', **({'perto': 'pinhal_do_ferro'} if k == 'cratera' else {}))      # a estrela cai perto de alguém: quem diz onde é a área 1
    ap(E, *[y for k in Z.T_ for y in Z.pagina_ef(E, eu, k, 'regra')]); F = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == E['gente'][eu]['lugar'] and k != eu and p.get('idade', 0) >= 18 and not estado.fora(E, k)][:3]
    ap(E, *[['pessoa', x, 'nivel', 'soma', 12] for x in [eu] + F], *[['pessoa', f, f'afeto.{eu}', 'soma', dict(a=60, r=0)] for f in F], *[['pessoa', eu, 'carga.' + b, 'soma', n] for b, n in {'comida': 60, 'pano': 4, 'remédio': 4, 'erva:0': 4, 'couro:0': 4, 'madeira:0': 8, 'madeira:1': 8, 'tocha': 6}.items()])
    E['_F'] = F; diz('A5 os dezoito abrem', all(Z.lugar(E, k).get('aberto') for k in Z.T_) and not estado.valida(E), [k for k in Z.T_ if not Z.lugar(E, k).get('aberto')]); _B['a'] = pickle.dumps(E, 5); return E
def vai(E, l, F=()):
    if not Z._pop(E, l): q(R.parte('vida').acorda, E, l)
    ap(E, *[['pessoa', x, 'lugar', 'poe', l] for x in [estado.eu(E), *F]])
def sair(E, k, prep='', F=()):
    l = Z.lid(E, k); v = (Z._povoados(E, l) or [Z.segredo('ONDE')[k]['vizinhos'][0]])[0]; vai(E, v, F); s = txt(q(caca.sair, E, estado.eu(E), l, blocos='1', com=list(F), recanto=k if Z.recanto(k) else None, preparo=prep, devagar=True)); TELAS.append(s); return s
def na_vela(sem=None):
    """ele e os três dentro da galeria da vela, sem bicho nela"""
    E = aberto(); F = E['_F']; eu = estado.eu(E); sid = Z.lid(E, 'vela')
    if sem is not None: E['relogio']['semente'] = sem
    vai(E, Z._povoados(E, sid)[0], F); q(masmorra.descer, E, eu, E['lugares'][sid]['masmorra'], com=F, luz='tocha'); d = dict(estado.descida(E, eu), sala=sid, fase='anda'); d.pop('encontro', None); ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', d], ['lugar', sid, 'bichos', 'poe', {}]); TELAS.append('\n'.join(Z._entra_sala(E, eu, sid))); return E
def volta(E): s = txt(q(caca.volta, E, estado.eu(E))); TELAS.append(s); return s
def relogio(E, b):
    n = (b - E['relogio']['bloco']) % 6
    if n: estado.aplica(E, 'tempo', [['relogio', n]], texto='passa')
def poe(E, **m): ap(E, ['pessoa', estado.eu(E), 'marca.terra', 'poe', {**Z._t(E, estado.eu(E)), **m}])
def larga_luta(E):
    x = sorted(glob.glob(os.path.join(estado.pasta(), 'lutas', '*_luta.json')), key=os.path.getmtime)
    if x and (Z._t(E, estado.eu(E)) or {}).get('luta'): q(ato.luta_larga, E, x[-1], 'a prova')


ROTEIRO = [('caldeiras', 'bc', 'despir|espera|tirar cobre-de-brasa|vestir|espera|forja|forja|sair'), ('lingua', 'abc', 'atar|espera|soltar|descer|entrega|espera'), ('colo', 'ab', 'cavar|espera|gestos vez|gritar'), ('mata', 'ac', 'plantar|deixar madeira:1|enterrar|apagar|atalho|dormir|espera'),
           ('calada', 'abc', 'costurar|espera|quebrar x|desfazer x|enterrar x|desenterrar x'), ('areia', 'ab', 'ir perto|largar|volta'), ('posto', 'abc', 'pedir|senha|verdade|enganar|render @'), ('cratera', 'abc', 'lei aberta|espera|dividir|palavra'), ('campo', 'ab', 'quem_venceu a|quem_venceu empate|paz|espera|lado a'),
           ('passo', 'b', 'cruzar|esperar|esperar|murar'), ('lenta', 'bc', 'deixar @|espera|fundo'), ('terceiro', 'ab', 'bater|escutar|bater|bater|metade boca|largar'), ('boca', 'ac', 'descer|deixar|descer|subir|buscar|devolver @|vender @'), ('casal', 'bc', 'calar|cobrar paga|trocar comida 2|esconder @|contar|espera')]
def A5():
    pau = []; feitos = set()
    for k, prep, A in ROTEIRO:
        E = aberto(); F = E['_F']; eu = estado.eu(E); relogio(E, dict(lingua=1, areia=5).get(k, 2))
        try:
            s = sair(E, k, prep, F)
            if 'NA BOCA' not in s: pau.append((k, 'não chegou', s[:80]))
            for a in A.split('|'): cmd(E, 'faz', k, *a.replace('@', F[0]).split()); feitos.add((k, a.split()[0])); larga_luta(E)
            volta(E); volta(E); tela(E)
        except Exception as e: pau.append((k, a, repr(e)[:90]))
        if estado.valida(E): pau.append((k, estado.valida(E)[:2]))
        if E['gente'][eu]['estado'] == 'vivo' and Z._t(E, eu): pau.append((k, 'a marca ficou', Z._t(E, eu)))
        for f in list(Z.ficou(E)):                                                                             # quem ficou volta
            if E['gente'][f]['estado'] == 'vivo': sair(E, k, '', []); cmd(E, 'faz', k, 'buscar', f); volta(E); volta(E)
        if any(E['gente'][f]['estado'] == 'vivo' for f in Z.ficou(E)): pau.append((k, 'ficou', Z.ficou(E)))
    falta = {(k, a) for k, *_ in ROTEIRO for a in Z.ATOS[k]} - feitos; diz('A5 os atos dos catorze ermos e recantos', not pau, pau or f'{len(feitos)} atos'); diz('A5 todo ato foi tentado', not falta - {('mata', 'buscar'), ('lingua', 'buscar')}, sorted(falta))
    # o refém da mata: outro, e ele mesmo
    E = aberto(); F = E['_F'][:2]; sair(E, 'mata', '', F); poe(E, div=9, tirou={F[0]: 9, 'eu': 0}); cmd(E, 'faz', 'mata', 'espera'); poe(E, div=11); volta(E); f = Z.ficou(E).get(F[0]); sair(E, 'mata', '', F[1:]); s = cmd(E, 'faz', 'mata', 'buscar', F[0]); ap(E, ['pessoa', 'eu', 'carga.madeira:1', 'soma', 8])
    for _ in range(12):
        if F[0] not in Z.ficou(E): break
        cmd(E, 'faz', 'mata', 'deixar', 'madeira:1')
    diz('A5 o refém da mata volta quando se paga', bool(f) and 'raiz' in s and F[0] not in Z.ficou(E) and not estado.valida(E), f); volta(E)
    E = aberto(); eu = estado.eu(E); sair(E, 'mata', '', []); poe(E, div=9, tirou={eu: 9}); cmd(E, 'faz', 'mata', 'espera'); poe(E, div=11); volta(E); d = E['relogio']['dia']; cmd(E, 'faz', 'mata', 'dormir'); volta(E); diz('A5 ele mesmo, com raiz no pulso, também sai', not Z._t(E, eu) and E['gente'][eu]['estado'] == 'vivo' and E['relogio']['dia'] >= d + 9 and not estado.valida(E), E['relogio']['dia'] - d)
    # preso na fenda; a prisão por lugar, uma por vez, com quem a desfaz
    ok = []
    for k, como, sai in (('lingua', 'preso', 'descer'), ('colo', 'enterrado', 'cavar'), ('boca', 'poco', 'buscar')):
        E = aberto(); F = E['_F'][:2]; relogio(E, 2); sair(E, k, '', F); quem = F[0] if k != 'boca' else 'eu'; poe(E, fora={quem: [como, 0]}, aviso=1, viu=1, **({'pat': 4} if k == 'boca' else {}))
        for _ in range(6):
            if not (Z._t(E, estado.eu(E)) or {}).get('fora'): break
            cmd(E, 'faz', k, sai)
        ok.append((k, not (Z._t(E, estado.eu(E)) or {}).get('fora'))); volta(E)
    diz('A5 o preso, o enterrado e o do poço saem', all(x[1] for x in ok), ok)
    E = aberto(); eu = estado.eu(E); sair(E, 'lingua', '', []); ap(E, ['pessoa', eu, 'estado', 'poe', 'morto']); q(caca.volta, E, eu, quem=eu) if 'quem' in caca.volta.__code__.co_varnames[:9] else q(caca.larga, E, eu, 'a prova'); [estado.aplica(E, 'tempo', [['relogio', 6]], texto='passa') for _ in range(2)]; Z.virada(E); diz('A5 morto lá, o mundo segue válido', not estado.valida(E), estado.valida(E)[:2])
    # o fundo, pelo barco; a vela, por dentro; a encruzilhada, na estrada
    E = aberto(); F = E['_F'][:2]; vai(E, Z.lid(E, 'fundo'), F); cmd(E, 'faz', 'fundo', 'ir', 'com=' + ','.join(F), 'preparo=a,b,c'); [cmd(E, 'faz', 'fundo', a) for a in ('descer', 'descer', 'descer', 'descer', 'puxar', 'buscar', 'subir')]; diz('A5 o fundo: desce, e o barco volta', not Z._t(E, estado.eu(E)) and not estado.valida(E))
    E = aberto(); F = E['_F']; eu = estado.eu(E); sid = Z.lid(E, 'vela'); mid = E['lugares'][sid]['masmorra']; vai(E, Z._povoados(E, sid)[0], F); q(masmorra.descer, E, eu, mid, com=F, luz='tocha'); d = dict(estado.descida(E, eu), sala=sid); ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', d]); TELAS.append('\n'.join(Z._entra_sala(E, eu, sid)))
    for a in ('preparo a,c', 'espera', 'ventilar', 'espera', 'arrastar', 'abafar', 'escorar', 'escorar', 'escorar', 'escorar'):
        cmd(E, 'faz', 'vela', *a.split()); d = dict(estado.descida(E, eu) or {}); d.pop('encontro', None)
        if d: ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', dict(d, fase='anda')])
    diz('A5 a vela: a segunda boca acaba com a regra', Z.lugar(E, 'vela').get('fim') and not estado.valida(E), estado.valida(E)[:2])
    import oficio
    E = aberto(); eu = estado.eu(E); ap(E, ['pessoa', eu, 'carga.metal:1', 'soma', 9]); sair(E, 'caldeiras', '', []); cmd(E, 'faz', 'caldeiras', 'forja'); o = q(oficio.forjar, E, eu, oficio.molde('arma', 1, 'Espada da prova', familia='espada'), blocos=0, quarto='acaso'); nao = str(q(oficio.continua, E, eu)); s = [cmd(E, 'faz', 'caldeiras', 'forja', '1') for _ in range(5)]; cmd(E, 'faz', 'caldeiras', 'sair')
    diz('A5 as Caldeiras: a obra abre, só anda pelo lugar, e ele desce', isinstance(o, dict) and 'faz caldeiras forja' in nao and any('trabalha 1 bloco' in x for x in s) and any('AVISO' in x for x in s) and not Z._t(E, eu) and Z._pop(E, E['gente'][eu]['lugar']) and not estado.valida(E), (str(o)[:60], nao[:60]))
    E = aberto(); F = E['_F']; sair(E, 'casal', 'bc', F); cmd(E, 'faz', 'casal', 'esconder', F[0]); volta(E); vai(E, 'varzea_da_nevoa'); cmd(E, 'faz', 'casal', 'contar'); d = E['relogio']['dia']; ap(E, *Z._reg_ef(E, 'campo', sai=[d + 3, 'c_orirena'], volta=[d + 9, 'c_orirena']), Z.oc_ef('fica/' + F[1], dict(k='lingua', lid=Z.lid(E, 'lingua'), como='preso', desde=d, ate=d + 2)))
    for _ in range(45): ap(E, ['relogio', 6]); q(Z.virada, E)
    diz('A5 os prazos: quem não se buscou morre, o Casal cai, o escondido sai, o Campo anda, o posto e o buraco acabam', E['gente'][F[1]]['estado'] == 'morto' and not Z.ficou(E) and all(Z.lugar(E, k).get('fim') for k in ('casal', 'posto', 'cratera')) and not Z.lugar(E, 'campo').get('volta') and not estado.valida(E), estado.valida(E)[:2])
    n0 = dict(TT.ENCRUZILHADA); c0 = TV.ACHADO['chance']; TT.ENCRUZILHADA.update(chance=1, sem_prazo=1); TV.ACHADO['chance'] = 0; ok = []
    for a in ('colher', 'deixar_ir', 'passar'):
        E = aberto(); eu = estado.eu(E); ap(E, Z.oc_ef('achado_ult', E['relogio']['dia'])); L = max((E['lugares'][e]['longe'], x, y) for x in sorted(E['lugares']) if Z._pop(E, x) for e, y in regiao.estradas(E, x) if Z._pop(E, y)); vai(E, L[1]); relogio(E, 4); q(viagem.ir, E, eu, L[2]); t = Z._t(E, eu); s = txt(q(viagem.segue, E, eu)); cmd(E, 'faz', 'encruzilhada', a); q(viagem.segue, E, eu)
        ok.append(bool(t and t['k'] == 'encruzilhada' and 'encruzilhada espera' in s and not Z._t(E, eu) and not estado.valida(E)))
    TT.ENCRUZILHADA.update(n0); TV.ACHADO['chance'] = c0; diz('A5 a encruzilhada: três escolhas, e a estrada espera', all(ok), ok)


def A6():
    todas = dict(TT.MAR); sv = TT.MAR_CHANCE, TT.MAR_VENTO; TT.MAR_CHANCE = TT.MAR_VENTO = 1.0; mal = []; n = 0; duas = 0
    for k, (sinal, esc) in todas.items():
        for l in esc:
            E = aberto(); eu = estado.eu(E); vai(E, 'barra_grande'); vai(E, 'foz_da_penha'); [TT.MAR.pop(x) for x in todas if x != k]; p0 = R.prata_total(E); s = q(RL.navega, E, eu, 'barra_grande', 0, 3, False, 'à vela'); TELAS.append(txt(s)); tr = str(q(ato.dormir, E, eu, 1))
            if 'responde' not in txt(s) or not Z._no_barco(E) or 'O barco espera' not in tr: mal.append((k, l, 'não parou'))
            cmd(E, 'responde', 'z'); r = cmd(E, 'responde', l); n += 1; duas += '`terras.py responde' in r; TT.MAR.update(todas)
            if E['gente'][eu]['estado'] == 'vivo' and E['gente'][eu]['lugar'] != 'barra_grande' or Z._t(E, eu) or estado.valida(E): mal.append((k, l, E['gente'][eu]['lugar'], estado.valida(E)[:1]))
    TT.MAR.clear(); TT.MAR.update(todas); TT.MAR_CHANCE, TT.MAR_VENTO = sv; diz('A6 as respostas do mar', not mal and n >= 13, mal or n); diz('A6 rota curta: um encontro só', duas == 0, duas)


EPICA, LENDARIA = 3, 5      # Comum 0, Incomum 1, Rara 2, Épica 3, Única 4, Lendária 5, Mítica 6
def A4():
    res = []; un = []; lend = []; mit = []; CAT = Z._cat
    for sem in range(3):
        r = random.Random(40 + sem); E = entrou(); eu = estado.eu(E); E['relogio']['semente'] = 900 + sem; ap(E, ['relogio', TT.PISTA_DE * 6]); D0 = E['relogio']['dia']
        E['mundo']['oculto']['entrada/terras'] = D0 if isinstance(E['mundo']['oculto'].get('entrada/terras'), int) else E['mundo']['oculto'].get('entrada/terras')
        casas = [k for k, l in E['lugares'].items() if l.get('pop')]
        for d in range(364):
            ap(E, ['relogio', 6]); q(Z.virada, E); a = Z._anda(E); k = a.get('k')
            if d % 20 == 0: ap(E, ['pessoa', eu, 'lugar', 'poe', r.choice(casas)])
            if a.get('espera') == 'chao': [G.junta('coleta.depois', E, eu, Z._hosp(E, k)) for _ in range(3)]
            if Z.oc(E, 'recado'): ap(E, Z.oc_ef('recado', None))
            if k and Z.lugar(E, k).get('aberto') and Z.grau(E, eu, k) != 'regra' and r.random() < .1: ap(E, *Z.pagina_ef(E, eu, k, 'regra'))
        A = [k for k in Z.T_ if Z.lugar(E, k).get('aberto')]; res.append(A)
        # o que ele traz, em cem anos sorteados: uma ida a cada catorze dias (a estrada, a volta, o descanso), dois blocos tirando antes do aviso (na Mata um só: a primeira tirada já avisa), com mão de mestre (atributo 90 e 8 de maestria, o mais que a tabela dá), e uma Lendária por ano, que é a regra do jogo
        V0 = {m: (x[0] if isinstance(x, (list, tuple)) else x) for k in A for m, x in (Z._chama('veios', 'veios_de', {}, k) or {}).items()}; [V0.setdefault(m, 3 if CAT(m) < LENDARIA else 1) for k in A for m in Z.T_[k]['da'] if CAT(m) >= EPICA and k in ('mata', 'passo', 'lenta')]
        for _ in range(100):
            V = dict(V0); n = le = mi = 0; foi = 0
            for i in range(364 // 14):
                k = r.choice(A); M_ = [m for m in V if m in Z.T_[k]['da'] and V[m] > 0 and CAT(m) >= EPICA and not (CAT(m) == LENDARIA and le >= 1)]
                if not M_ or k == 'fundo' and foi: continue
                if k == 'fundo': foi = 1; x = r.random() < .4; n += x; le += x; continue      # um bronze por ano, e só a quem chega à quinta descida
                m = r.choice(M_)
                for _ in range(1 if k == 'mata' else 2):
                    if V[m] > 0 and not (CAT(m) == LENDARIA and le >= 1) and r.random() < T.chance_teste(TT.TIRA['contra'][min(7, CAT(m))] - T.bonus(90) - 8, 90): V[m] -= 1; n += 1; le += CAT(m) == LENDARIA; mi += CAT(m) > LENDARIA
            un.append(n); lend.append(le); mit.append(mi)
    fora = sum(not 3 <= n <= 9 for n in un) / len(un); diz('A4 lugares abertos no ano: 4 a 7', all(4 <= len(x) <= 7 for x in res), [len(x) for x in res]); print('      ', res); diz('A4 Épica para cima no ano: 3 a 9 na média, e em 9 de cada 10 anos', 3 <= sum(un) / len(un) <= 9 and fora <= .10, f'média {sum(un) / len(un):.1f}; fora da faixa {fora:.1%}; com Lendária {sum(x > 0 for x in lend) / len(lend):.0%}, com Mítica {sum(x > 0 for x in mit) / len(mit):.0%} dos anos')
    # um ano de `tirar` de verdade, em oito sementes: o comando, o dado, o aviso, o teto e a conta do lugar são os do jogo
    bem = Z._bem; base = aberto(); eu = estado.eu(base); ap(base, *[['pessoa', eu, 'atributos.' + a, 'poe', 90] for a in ('Força', 'Percepção')], ['pessoa', eu, 'maestria.coleta', 'poe', 8]); conta = []; ruim = []; recusou = 0
    if Z._mod('materiais') is None: Z._bem = lambda E, m: m if ':' in m else 'metal:1'
    ap(base, *[['lugar', Z.lid(base, k), 'veios.' + m, 'poe', 3 if CAT(m) < LENDARIA else 1] for k in Z.TIRAM if k not in ('colo', 'vela', 'cratera', 'terceiro') for m in Z.T_[k]['da'] if CAT(m) >= EPICA and m not in (base['lugares'][Z.lid(base, k)].get('veios') or {})])      # sem a área 1 ninguém sabe tirar o que tem nome, e três lugares não têm veio: o veio e o que cai na carga são de mentira
    b = pickle.dumps(base, 5); 
    try:
        for sem in range(8):
            E = pickle.loads(b); estado.da_etapa_registra(E); E['relogio']['semente'] = 77 + sem; r = random.Random(45 + sem); K = [k for k in Z.TIRAM if k not in ('colo', 'vela', 'cratera', 'terceiro') and (k in res[sem % 3] or k in ('mata', 'lenta', 'passo'))]; veio = lambda k, m: (E['lugares'][Z.lid(E, k)].get('veios') or {}).get(m, 0); n = le = tenta = 0; fim = E['relogio']['dia'] + 364
            while E['relogio']['dia'] < fim - 14:
                d0 = E['relogio']['dia']; k = r.choice(K); relogio(E, 2); sair(E, k); M_ = [m for m in E['lugares'][Z.lid(E, k)].get('veios') or {} if m in Z.T_[k]['da'] and veio(k, m) > 0 and CAT(m) >= EPICA]
                for m in [r.choice(M_)] * 2 if M_ and (Z._t(E, eu) or {}).get('k') == k else []:
                    if not Z._t(E, eu) or Z._t(E, eu).get('aviso'): break
                    v0 = veio(k, m); s = cmd(E, 'faz', k, 'tirar', m); tenta += 1; x = v0 - veio(k, m); n += x; le += x * (CAT(m) == LENDARIA); recusou += 'O mundo larga uma coisa destas por ano' in s
                volta(E); volta(E)
                while E['relogio']['dia'] < d0 + 14: ap(E, ['relogio', 6]); q(Z.virada, E)
                c = E['gente'][eu]['corpo']; ap(E, *[['pessoa', eu, x, 'soma', -c[x]] for x in ('fome', 'sono', 'cansaco') if c[x]] or [['relogio', 1]]); C_ = E['gente'][eu]; C_['pv'] < estado.pv_max(C_) and ap(E, ['pessoa', eu, 'pv', 'soma', estado.pv_max(C_) - C_['pv']])
                if C_['estado'] != 'vivo': break
            conta.append((n, le, tenta)); ruim += estado.valida(E)[:1]
    finally: Z._bem = bem
    m = sum(x[0] for x in conta) / len(conta); diz('A4 um ano de `tirar` de verdade, em oito sementes: 3 a 9 de Épica para cima na média, e nunca mais de 1 Lendária', 3 <= m <= 9 and max(x[1] for x in conta) <= 1 and not ruim, f'média {m:.1f}; (unidades, Lendárias, tentativas) {conta}; {recusou} recusas do ano cheio' + ('' if Z._mod('materiais') else ' (sem a área 1: o que cai na carga é suposto)'))
    # o Buraco com a lei fechada dele: até duas Lendárias ao todo, na vaga da Lendária do ano (sem a área 1, o que cai na carga é suposto)
    bem = Z._bem
    if Z._mod('materiais') is None: Z._bem = lambda E, m: m if ':' in m else 'metal:1'
    X = []
    try:
        for cheio in (False, True):
            E = aberto(); eu = estado.eu(E); l = Z.lid(E, 'cratera'); ap(E, ['pessoa', eu, 'atributos.Força', 'poe', 90], ['pessoa', eu, 'maestria.coleta', 'poe', 8], ['lugar', l, 'veios.ferro-de-estrela', 'poe', 4], *([Z.oc_ef('lendaria', E['relogio']['dia'])] if cheio else []))
            sair(E, 'cratera', '', E['_F']); cmd(E, 'faz', 'cratera', 'lei', 'fechada'); s = ''
            for i in range(30):
                if not Z._t(E, eu) or 'já deu as duas' in s or 'por ano' in s: break
                larga_luta(E); ap(E, ['pessoa', eu, 'pv', 'soma', estado.pv_max(E['gente'][eu]) - E['gente'][eu]['pv']]); poe(E, aviso=0, conta=0, viu=0, recebeu=1); s = cmd(E, 'faz', 'cratera', 'tirar', 'ferro-de-estrela')
            X.append((4 - E['lugares'][l]['veios']['ferro-de-estrela'], Z.ano_cheio(E, 'âmbar-de-véspera') is not None, s[-90:]))
    finally: Z._bem = bem
    diz('A4 o Buraco com a lei fechada dá até duas Lendárias, e elas enchem o ano; com o ano cheio, nenhuma', X[0][:2] == (2, True) and X[1][0] == 0 and 'já deu as duas' in X[0][2] and 'por ano' in X[1][2], X)
    r = random.Random(4); X = [ida('terceiro', r, 'abc')['sino'] for _ in range(3000)]; m = sum(X) / len(X); diz('A4 o Terceiro Sino, em golpes, para quem escuta', 4.5 <= m <= 6, round(m, 2))
    # o teto do ano, por cada porta: a mão, a areia da lua cheia, o barco, a pessoa mandada; e o ano que passa
    E = aberto(); eu = estado.eu(E); d = E['relogio']['dia']; ap(E, *[Z.oc_ef('lendaria', d)], ['lugar', Z.lid(E, 'areia'), 'veios.âmbar-de-véspera', 'poe', 2]); t0 = Z._t(E, eu); relogio(E, 0); sair(E, 'areia', '', []); lua = Z._lua; Z._lua = lambda E: 'cheia'
    try: relogio(E, 1); a = cmd(E, 'faz', 'areia', 'ir', 'quarta')
    finally: Z._lua = lua
    volta(E); volta(E); vai(E, Z.lid(E, 'fundo')); z = cmd(E, 'faz', 'fundo', 'ir'); cheio = Z.ano_cheio(E, 'bronze-da-maré'); E2 = aberto(); ap(E2, *[Z.oc_ef('lendaria', 1)], ['lugar', Z.lid(E2, 'mata'), 'veios.avô-da-mata', 'poe', 1]); sair(E2, 'mata', '', []); b0 = estado.agora(E2); m = cmd(E2, 'faz', 'mata', 'tirar', 'avô-da-mata'); ap(E, *[Z.oc_ef('lendaria', E['relogio']['dia'] - 364)]); diz('A4 o ano cheio se diz antes de gastar, em cada porta, e passa', 'por ano' in a and a.startswith('SAIU') and 'por ano' in m and m.startswith('SAIU') and estado.agora(E2) == b0 and 'Quem descer agora só traz o que ouvir' in z and cheio == d and Z.ano_cheio(E, 'bronze-da-maré') is None and Z.ano_cheio(E, 'flor-da-geada') is None and not estado.valida(E), (a[:90], z[-90:]))


def _literais(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for y in x.values(): yield from _literais(y)
    elif isinstance(x, (list, tuple, set)):
        for y in x: yield from _literais(y)
def A7():
    if len(TELAS) < 100: A5(); A6()
    LEI = {x for x in _literais({k: v for k, v in TS.TERRAS.items() if k != 'POCO'}) if len(x) >= 25}      # (o que ele pega no poço, ele vê)
    F = '\n'.join(TELAS); vaza = [x for x in LEI if x in F]; E = entrou(); eu = estado.eu(E); V0 = [txt(q(Z.comando, E, eu, a)) for a in ([], ['olha', 'colo'], ['olha', 'posto'], ['faz', 'mata', 'plantar'])] + [str(Z.mesa(E)), str(Z.voce(E)), str(Z.retomar(E))]; nomes = [Z.T_[k]['nome'] for k in Z.T_ if any(Z.T_[k]['nome'] in s for s in V0)]
    diz('A7 nenhum literal do Mestre nas telas', not vaza, vaza[:3] or f'{len(LEI)} literais, {len(TELAS)} telas'); diz('A7 antes da pista, nenhum nome de lugar', not nomes, nomes)
    p = [x for x in PRATA if x[0]]; diz('A7 a prata do mundo é a mesma em cada comando', not p, p[:3] or len(PRATA)); mal = []
    import tabelas_palavras as TP; fora = sorted(set(Z.comandos()) - set(TP.PALAVRAS['terras'])); diz('A7 todo comando está na tabela das palavras', not fora, fora)
    DES = re.compile(r'seção \d|\bárea \d|\(área|§|tabelas_|\.md\b'); mundo = [x for n in ('T_', 'MEDE', 'RESPOSTA', 'CUSTA', 'MAR', 'CORES', 'BOCA') for x in _literais(getattr(Z if n == 'T_' else TT, n))]; des = [x[:80] for x in TELAS + mundo if DES.search(x)]; diz('A7 nenhuma tela fala do desenho', not des, des[:3])
    ap_ = lambda E: ap(E, ['pessoa', estado.eu(E), 'lugar', 'poe', 'varzea_da_nevoa'])
    E = None
    for c, (livres, fixas, ops, uso) in TP.PALAVRAS['terras'].items():      # a palavra a mais, em cada comando: recusa, e não gasta nada (o mundo só se refaz se algum mexer nele, e isso já é falha)
        if E is None or mal: E = aberto(); ap_(E); z = h(E)
        a = [c] + ([x for x in ('2',) if '#' in fixas] or ['zz'] * (livres if livres < 99 else 0)) + ['zz', 'qq=1']
        for b in (a, a[:-1], [c, 'qq=1']):
            try: s = txt(q(Z.comando, E, estado.eu(E), b))
            except Exception as e: mal.append((b, repr(e)[:80])); continue
            if not s.startswith('SAIU') or h(E) != z: mal.append((b, s[:60]))
    for a in (['faz'], ['faz', 'nada'], ['faz', 'colo', 'voar'], ['faz', 'colo', 'gestos', 'x', 'y'], ['faz', 'areia', 'ir', 'aqui'], ['olha'], ['olha', 'x'], ['responde'], ['responde', 'q'], ['xyz'], ['faz', 'mata', 'deixar', 'lua'], ['faz', 'cratera', 'lei', 'minha'], ['ver', 'x'], ['abre'], ['faz', 'fundo', 'ir', 'com=ninguem'], ['faz', 'mata', 'buscar', 'x'], ['faz', 'terceiro', 'metade', 'z'], ['faz', 'colo', 'gestos', 'a=b']):
        if a == ['faz']: W_ = [(x, h(x['gente'])) for x in (aberto(), entrou())]
        for E, z in W_:
            try: s = txt(q(Z.comando, E, estado.eu(E), a))
            except Exception as e: mal.append((a, repr(e)[:80])); continue
            if not s or h(E['gente']) != z: mal.append((a, s[:60]))
    diz('A7 a palavra errada sai limpa', not mal, mal[:4])


def A8():
    def anda(liga):
        global _R
        E = cru(); eu = estado.eu(E); _R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); reg = {k: list(v) for k, v in G._REG.items()}; S = []
        if not liga:
            for k in G._REG: G._REG[k] = [x for x in G._REG[k] if not x[1].__module__.startswith('terras')]
        ap(E, ['pessoa', eu, 'carga.comida', 'soma', 20], ['pessoa', eu, 'carga.tocha', 'soma', 6]); L = E['lugares']; er = next(v for v in L[E['gente'][eu]['lugar']]['vizinhos'] if L[v].get('tipo') == 'ermo')
        S.append(txt(q(caca.sair, E, eu, er, blocos='2'))); S.append(txt(q(caca.segue, E, eu))); S.append(txt(q(caca.volta, E, eu))); S.append(txt(q(caca.volta, E, eu)))
        ap(E, ['pessoa', eu, 'lugar', 'poe', L['cripta_dos_vericor']['vizinhos'][0]]); S.append(txt(q(masmorra.descer, E, eu, 'cripta_dos_vericor', luz='tocha')))
        for a in (('recuar',), ('esperar',), ('voltar',), ('sair',)): S.append(txt(q(getattr(masmorra, a[0]), E, eu)))
        if hasattr(RL, 'navega') and 'foz_da_penha' in L: ap(E, ['pessoa', eu, 'lugar', 'poe', 'foz_da_penha']); S.append(txt(q(RL.navega, E, eu, 'foz_da_penha', 0, 3, False, 'à vela')))
        G._REG.clear(); G._REG.update(reg); return h(E), h(S), S, E
    mundo_todo(True); a, b = anda(True), anda(False); mundo_todo(False); E = a[3]; diz('A8 sem o marco, byte a byte igual', a[:2] == b[:2] and all(a[2][:2]), a[0][:10]); Z.virada(E); diz('A8 sem o marco, as portas calam', Z.mesa(E) == [] and Z.voce(E) == [] and Z.acha(E, estado.eu(E)) == [] and h(E) == a[0] and txt(q(Z.comando, E, estado.eu(E), ['faz', 'colo', 'gritar'])).startswith('SAIU'), txt(q(Z.comando, E, estado.eu(E), []))[:80])


def A9():
    E = aberto(); eu = estado.eu(E); ts = []; me = 0; J = lambda: sum(len(json.dumps(v, ensure_ascii=False)) for k, v in E['mundo']['oculto'].items() if k.startswith('terras')); a = J(); p0 = R.prata_total(E)
    for d in range(182): ap(E, ['relogio', 6]); t = time.process_time(); q(Z.virada, E); ts.append(time.process_time() - t); me = max(me, len(' · '.join(Z.mesa(E)).encode()))
    sair(E, 'boca', '', E['_F']); poe(E, fora={'eu': ['poco', 0]}, aviso=1); me = max(me, len(' · '.join(Z.mesa(E)).encode())); m = 1000 * sum(ts) / len(ts); diz('A9 a virada, com tudo aberto, até 8 ms', m <= 8, f'{m:.2f} ms'); diz('A9 menos de 1 KB por semana', (J() - a) / 26 < 1000, f'{(J() - a) / 26:.0f} bytes'); diz('A9 a MESA até 250 bytes', me <= 250, me); diz('A9 meio ano sem prata nova, válido', R.prata_total(E) == p0 and not estado.valida(E), estado.valida(E)[:2])


def A10():
    from pessoas import padrao, veste
    import tabelas_criaturas as TC, criaturas
    luta.semente(7); c = Z.segredo('CUSTODIO'); r = random.Random(7)
    def H(cat, i): return veste(padrao(f'homem {i}', TC.REF[cat]), arma=('espada', cat), armadura=('malha', cat), escudo=cat)
    E = aberto(); import bichos
    def guarda(): return [estado.lutador(E, c['pid'])]
    x = luta.duelos(guarda, lambda: [H(0, 1)], 60, inicio='perto', var=True)[0]; y = luta.duelos(guarda, lambda: [H(1, i) for i in range(4)], 60, inicio='perto', var=True)[0]; diz('A10 o guarda do posto: ganha de um Comum, perde para quatro Incomuns', x >= 80 and y <= 40, (x, y))
    def mortos(n): return lambda: [bichos.bicho(b.pop('bicho'), **{x: y for x, y in b.items() if x != 'nivel'}) for b in map(dict, map(criaturas.no_cenario, criaturas.bando('esqueleto', r, n=n, cat=1)))]
    z, w = (luta.duelos(lambda: [H(1, i) for i in range(4)], mortos(n), 60, inicio='perto', var=True)[0] for n in (5, 9)); diz('A10 os mortos do Campo contra quatro Incomuns: um lado, e os dois', 60 <= z <= 97 and 10 <= w <= 50, (z, w))


def pesos(E): eu = estado.eu(E); return {k: sum(y['peso'] for y in p.get('memoria') or [] if y.get('de') == eu) for k, p in E['gente'].items()}
def dias(E, n):
    for _ in range(n): ap(E, ['relogio', 6]); q(Z.virada, E)
def A11():
    import gente, fala, maldicao, regiao, reinos_vida as RV, terras_veios as TEV
    val = lambda E: not estado.valida(E); import leitura; leitura.LIGADA = False      # a tela da luta não ensaia as cem lutas da conta (as outras áreas têm as provas delas)
    # a ida velha: no barco não se parte; e, se o mundo o levou de outro jeito, ela fecha sozinha, e o outro lugar abre
    E = aberto(); eu = estado.eu(E); F = E['_F']; l = Z.lid(E, 'fundo'); vai(E, l); cmd(E, 'faz', 'fundo', 'ir'); z = E['gente'][eu]['lugar']; s = txt(q(viagem.ir, E, eu, next(y for _, y in regiao.estradas(E, l)))); no = 'O barco está no mar' in s and E['gente'][eu]['lugar'] == z; b0 = estado.agora(E); cmd(E, 'faz', 'fundo', 'subir'); custa = estado.agora(E) - b0
    vai(E, l); cmd(E, 'faz', 'fundo', 'ir'); vai(E, Z._povoados(E, Z.lid(E, 'caldeiras'))[0]); longe = cmd(E, 'faz', 'fundo', 'descer'); s = sair(E, 'caldeiras'); diz('A11 o fundo não fica aberto para sempre, e as Caldeiras abrem', no and custa == 1 and longe.startswith('SAIU') and 'NA BOCA: as Caldeiras' in s and Z._t(E, eu)['k'] == 'caldeiras' and val(E), (no, custa, longe[:40]))
    # a licença do Terceiro Sino
    ok = []
    for quem in ('só', 'dois de fora', 'a Bancada'):
        E = aberto(); G_ = [k for k, p in sorted(E['gente'].items()) if p['lugar'] == 'candeia' and p['estado'] == 'vivo' and (p.get('marca') or {}).get('de_reino') == 'r_grundar'][:2]
        if quem == 'a Bancada': ap(E, *[['pessoa', k, f'afeto.{eu}', 'soma', dict(a=30, r=0)] for k in G_])
        sair(E, 'terceiro', '', F[:2] if quem == 'dois de fora' else []); s = cmd(E, 'faz', 'terceiro', 'bater'); s2 = cmd(E, 'faz', 'terceiro', 'bater'); antes_ = bool(E['gente'][eu]['marca'].get('detido')); volta(E); pena = bool((E['gente'][eu]['marca'].get('detido') or E['gente'][eu]['marca'].get('procurado'))) and not antes_
        ok.append(('A LEI, o Terceiro Sino' in s) == pena == (quem != 'a Bancada') and s.count('A LEI') + s2.count('A LEI') == pena and '2 golpes' in s2 and Z.lugar(E, 'terceiro')['foi'].get(eu) and val(E))
    diz('A11 o Terceiro Sino: sem Bancada é crime, uma vez; amigo de fora não vale; dois de Grundar dão licença', all(ok), ok)
    # as três leis, trinta dias depois (e o que ele não pode tirar)
    R_ = {}
    for lei in ('aberta', 'quinhão', 'fechada'):
        E = aberto(); sair(E, 'cratera', '', F); cmd(E, 'faz', 'cratera', 'lei', lei); r = Z.lugar(E, 'cratera'); ap(E, *Z._reg_ef(E, 'cratera', levou=[eu])); s = cmd(E, 'faz', 'cratera', 'tirar', 'ferro-de-estrela'); larga_luta(E); volta(E); volta(E); m0 = pesos(E); v0 = E['lugares'][r['lid']]['veios'].get('ferro-de-estrela', 0); dias(E, 29); m = pesos(E); R_[lei] = ('Uma por grupo' in s, v0 - E['lugares'][r['lid']]['veios'].get('ferro-de-estrela', 0), sum(max(0, m[k] - m0[k]) for k in m), sum(min(0, m[k] - m0[k]) for k in m), val(E))
    a, b, c = R_['aberta'], R_['quinhão'], R_['fechada']; diz('A11 as três leis deixam o mundo diferente em 30 dias', a[0] and b[0] and not c[0] and a[1] >= 3 and a[2:4] == (0, 0) and b[2] >= 9 and b[3] == 0 and c[2] == 0 and c[3] <= -9 and a[4] and b[4] and c[4], R_)
    E = aberto(); sair(E, 'cratera', '', F); cmd(E, 'faz', 'cratera', 'lei', 'fechada'); X = []
    for _ in range(14):
        X.append(cmd(E, 'faz', 'cratera', 'espera')); larga_luta(E); q(Z.virada, E); ap(E, ['relogio', 6])
        if not Z._t(E, eu): break
    i = next((i for i, x in enumerate(X) if 'A LUTA ABRE' in x), None); diz('A11 a lei fechada: cada grupo se encara, e recua ou briga, depois do aviso', any('meia-volta' in x for x in X) and i is not None and any('AVISO' in x for x in X[:i]) and val(E), (sum('meia-volta' in x for x in X), i))
    # o poço: o que tira, o que sobe, e o que se faz com isso
    ok = []; P_ = Z.segredo('POCO')
    for n in (1, 2, 3):
        _R.seed(n); E = aberto(); sair(E, 'boca', 'abc', F); [cmd(E, 'faz', 'boca', 'descer') for _ in range(n)]; cmd(E, 'faz', 'boca', 'deixar'); cmd(E, 'faz', 'boca', 'subir'); volta(E); volta(E); mk = E['gente'][eu]['marca']; D = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] in E['lugares'] and Z._e_dono(E, P_[n - 1], k)]; w = mk.get('terra_leva') == [n] and P_[n - 1]['n'] in cmd(E, 'ver') and bool(D)
        vai(E, E['gente'][D[0]]['lugar']); o = next(k for k, p in E['gente'].items() if p['lugar'] == E['gente'][eu]['lugar'] and k != eu and k not in D and p['estado'] == 'vivo'); s = cmd(E, 'faz', 'boca', 'devolver', o); w = w and P_[n - 1]['diz'] not in s and 'terra_leva' in E['gente'][eu]['marca']; m0 = pesos(E); s = cmd(E, 'faz', 'boca', 'devolver', D[0]); w = w and P_[n - 1]['diz'] in s and pesos(E)[D[0]] - m0[D[0]] >= 5 and not E['gente'][eu]['marca'].get('terra_leva')
        if n == 1: vai(E, 'varzea_da_nevoa'); s = txt(q(fala.regateia, E, eu, 'comida', 1, 'firme', True)); w = w and 'sem voz' in s and s.startswith('SAIU')
        if n == 2:
            C_ = [k for k, p in sorted(E['gente'].items()) if p['lugar'] == E['gente'][eu]['lugar'] and k != eu]; s = txt(q(contrato.contrata, E, eu, C_[0], 1)); s2 = [cmd(E, *x) for x in (['folhas'], ['mapa'], ['desenha', 'mina_da_nevoa'], ['cruza', 'a', 'b'], ['mostra', C_[0], 'mina_da_nevoa@1'], ['copia', 'mina_da_nevoa'])]; w = w and 'traço' in s and all(x.startswith('SAIU') and 'traço' in x for x in s2)
        ok.append(bool(w and val(E)))
    E = aberto(); [ap(E, ['pessoa', eu, 'marca.terra_leva', 'poe', [2]])]; vai(E, 'vau_do_eco'); k = next(k for k, p in sorted(E['gente'].items()) if p['lugar'] == 'vau_do_eco' and p.get('papel') == 'mercador' and p['moedas'] > 30); m0 = E['gente'][eu]['moedas']; cmd(E, 'faz', 'boca', 'vender', k); ok.append(E['gente'][eu]['moedas'] - m0 == P_[1]['vale'] and val(E))
    _R.seed(1); E = aberto(); sair(E, 'boca', 'abc', F); [cmd(E, 'faz', 'boca', 'descer') for _ in range(4)]; A = max(E['gente'], key=lambda k: gente.afeto(E, k, eu)[0]); a0 = gente.afeto(E, A, eu)[0]; ap(E, *Z._reg_ef(E, 'mata', aberto=0)); s = cmd(E, 'faz', 'boca', 'deixar'); ok.append(a0 > 0 and gente.afeto(E, A, eu) == (0, 0) and P_[3]['diz'] in s and val(E))
    diz('A11 o Eco cobra e paga: a voz, a letra, a venda, o nome (afeto a zero)', all(ok), ok)
    E = aberto(); ap(E, ['pessoa', eu, 'marca.terra_fica', 'poe', dict(voz=E['relogio']['dia'] + 5)]); sair(E, 'cratera', '', F); Z._luta(E, eu, 'todos'); arq = max(glob.glob(os.path.join(estado.pasta(), 'lutas', '*_luta.json')), key=os.path.getmtime); s = txt(q(ato.luta_roda, E, arq, ['Prova: segurar', 'grupo: segurar'])); diz('A11 sem voz, a ordem de luta não sai', 'a ordem não sai' in s and 'grupo' not in json.load(open(arq))['ordens'], s[:80]); larga_luta(E)
    # o Casal: a promessa e o favor
    E = aberto(); sair(E, 'casal', '', F[:2]); cmd(E, 'faz', 'casal', 'calar'); volta(E); volta(E); vai(E, 'varzea_da_nevoa'); m0 = pesos(E); cmd(E, 'faz', 'casal', 'contar'); m = pesos(E); w = [m[f] - m0[f] == TT.CASAL['jura'] for f in F[:2]] + ['deve-lhe um favor' in cmd(E, 'ver'), cmd(E, 'faz', 'casal', 'cobrar', 'pena').startswith('SAIU')]; ap(E, *RV.procura(E, eu, R.HOJE, 1, 'furto')); cmd(E, 'faz', 'casal', 'cobrar', 'pena'); w += [not (E['gente'][eu]['marca'].get('procurado') or {}).get(R.HOJE), cmd(E, 'faz', 'casal', 'cobrar', 'paga').startswith('SAIU'), val(E)]
    n = {0: 0, 1: 0}
    for i in range(24):
        for j in (0, 1)[:1 + (i < 10)]:
            E = aberto(); E['relogio']['semente'] = i; sair(E, 'casal', '', F[:2]); j and cmd(E, 'faz', 'casal', 'calar'); cmd(E, 'faz', 'casal', 'espera'); n[j] += 'não prometeu nada' in volta(E)
    diz('A11 o Casal: o favor se cobra uma vez, e a promessa cala a companhia', all(w) and 2 <= n[0] <= 12 and n[1] == 0, (w, n))
    # o mar e o Campo cobram
    todas = dict(TT.MAR); sv = TT.MAR_CHANCE, TT.MAR_VENTO; TT.MAR_CHANCE = TT.MAR_VENTO = 1.0; ok = []
    for k, l in (('calmaria', 'c'), ('homem_na_agua', 'b')):
        E = aberto(); vai(E, 'barra_grande'); vai(E, 'foz_da_penha'); [TT.MAR.pop(x) for x in todas if x != k]; q(RL.navega, E, eu, 'barra_grande', 0, 3, False, 'à vela'); m0 = pesos(E); p0 = E['gente'][eu]['moedas']; cmd(E, 'responde', l); m = pesos(E); TT.MAR.update(todas); d = p0 - E['gente'][eu]['moedas'], min(m[x] - m0.get(x, 0) for x in m); G.junta('viagem.chega', E, eu); ok.append(d == ((TT.MAR_CONTA['barril'], 0) if k == 'calmaria' else (0, -4)) and p0 - E['gente'][eu]['moedas'] == d[0] and pesos(E) == m and val(E))
    TT.MAR.clear(); TT.MAR.update(todas); TT.MAR_CHANCE, TT.MAR_VENTO = sv; diz('A11 o barril e a mão na água se pagam no cais, uma vez', all(ok), ok)
    N = []
    for c in (None, 'b'):
        E = aberto(); c and ap(E, *Z._reg_ef(E, 'campo', contra=c)); relogio(E, 3); sair(E, 'campo', 'ab', F); s1 = cmd(E, 'faz', 'campo', 'espera'); s = cmd(E, 'faz', 'campo', 'lado', 'a'); s = cmd(E, 'faz', 'campo', 'lado', 'a') if 'A LUTA ABRE' not in s and 'AVISO' in s else s; N.append(('São os que ele recusou' in s1 and 'AVISO' in s1, int((re.search(r'A LUTA ABRE: (\d+)', s) or [0, 0])[1]))); larga_luta(E); Z._acabou(E, dict(terra='campo', terra_n=1, fim='A', L=[])); N[-1] += (Z.lugar(E, 'campo').get('contra'),)
    diz('A11 os recusados do Campo voltam na frente, em maior número, uma vez', not N[0][0] and N[1][0] and N[1][1] == N[0][1] + TT.CAMPO['contra'] and N[0][2] == 'b' and N[1][2] is None, N)
    # o que se prepara
    def leva_(k, prep, F_=(), papel=0, **c):
        E = aberto(); ca = E['gente'][eu]['carga']; ap(E, ['pessoa', eu, 'marca.terras', 'poe', dict(papel=papel)], *[['pessoa', eu, 'carga.' + b, 'soma', n - ca.get(b, 0)] for b, n in c.items() if n != ca.get(b, 0)]); b0 = estado.agora(E); s = sair(E, k, prep, F_); return s, Z._t(E, eu)['preparo'], E['gente'][eu]['carga'].get('comida', 0), E['gente'][eu]['marca']['terras'].get('papel', 0), estado.agora(E) - b0
    a = leva_('cratera', 'a', F, comida=30); b = leva_('cratera', 'a', F, comida=5); c = leva_('posto', 'b', F, comida=30); z = leva_('posto', '', F, comida=30); d, e = leva_('lenta', 'c', F, papel=2), leva_('lenta', 'c', F)
    diz('A11 o preparo confere o número, gasta-o, e diz o que falta', 'a' in a[1] and a[2] == b[2] + 19 and 'a' not in b[1] and '6 de comida, e ele tem 5' in b[0] and 'b' in c[1] and c[2] == z[2] - 1 and 'c' in d[1] and d[3] == 1 and 'c' not in e[1] and 'folha' in e[0], (a[1:], b[1:], c[1:], z[1:], d[1:], e[1:]))
    a, b, c, d = leva_('colo', ''), leva_('colo', 'b'), leva_('colo', '', F), leva_('colo', 'b', F); diz('A11 o Colo: um homem só não fala, até quatro já são poucos, e combinar gestos leva 1 bloco', (a[1], b[1], c[1], d[1]) == ('bc', 'bc', 'c', 'bc') and b[4] == a[4] and d[4] == c[4] + 1, (a[1:], b[1:], c[1:], d[1:]))
    # a Areia Lenta: seis dias por um
    X = []
    for fica in (0, 1):
        E = aberto(); f = F[0]; E['relogio']['semente'] = 3; ap(E, *maldicao.poe(E, f, maldicao.molde('a praga da prova', 5, 'chaga', dict(tipo='sair', lugar='mina_da_nevoa', dias=999, visto=1)), 'lugar', 'mina_da_nevoa'))
        if fica: sair(E, 'lenta', '', [f]); cmd(E, 'faz', 'lenta', 'deixar', f); volta(E); volta(E)
        for _ in range(4): ap(E, ['relogio', 6]); maldicao.virada(E); q(Z.virada, E)
        X.append(sum(m['passo'] for m in E['gente'][f]['maldicoes']) if E['gente'][f]['estado'] == 'vivo' else 9)
    dias(E, 8); d0 = estado.agora(E); sair(E, 'lenta'); cmd(E, 'faz', 'lenta', 'buscar', f); dorme = estado.agora(E) - (E['gente'][f]['marca'].get('cena') or 0); diz('A11 na Areia Lenta a praga e a cura andam seis vezes mais devagar', X[1] < X[0] and dorme <= 16 and not Z.ficou(E) and val(E), (X, dorme))
    # o risco na parede, na conta de quem ele manda
    E = aberto(); mid = 'mina_da_nevoa'; sala = E['lugares'][mid]['niveis'][0]['salas'][0]; soma = lambda: sum(x for _, x in TEV.conta(E, F[0], 'descer', mid, 1)['partes']); a = soma(); ap(E, ['lugar', sala, 'riscos', 'poe', [dict(de=eu, dia=1, t='a de baixo tem sete')]]); b = soma(); s = cmd(E, 'manda', F[0], 'descer', mid); diz('A11 o risco na parede soma na conta de quem ele manda, e aparece', abs(b - a - .05) < 1e-9 and 'o seu risco na parede' in s, (round(b - a, 3), next((x for x in s.splitlines() if 'Chance' in x), s)[:200]))



# ---------- o comando de verdade ----------
_DADO = "import random, secrets\nR = random.Random(713); secrets.randbelow = lambda n: R.randrange(n); secrets.choice = lambda x: R.choice(x)\n"      # o mesmo dado desta prova, no processo novo
VE_PONTOS = """import sys, runpy, os
sys.path.insert(0, os.getcwd()); sys.argv = [sys.argv[1]]
try: runpy.run_path(sys.argv[0], run_name='__main__')
except SystemExit: pass
import ganchos as G; G.carrega()
mau = [(p, f.__qualname__) for p, L in G._REG.items() for _, f in L if f.__module__ == '__main__']; F = [(p, f.__code__.co_filename.split('/')[-1], f.__qualname__) for p, L in G._REG.items() for _, f in L]
print('PONTOS', len(F), len(mau), len(F) - len(set(F)))"""
_AMB = dict(os.environ)
def _digita(d, *a, cod=None):
    x = subprocess.run([sys.executable, *(['-c', cod] if cod else []), *a], cwd=RAIZ, env={**_AMB, 'MOTOR10_MUNDO': d, 'PYTHONPATH': os.path.join(_TMP.name, 'dado'), 'PYTHONPYCACHEPREFIX': os.path.join(_TMP.name, 'pyc'), 'PYTHONDONTWRITEBYTECODE': ''}, capture_output=True, text=True, timeout=300, preexec_fn=lambda: os.nice(8)); return (x.stdout + (('SAIU ' + x.stderr) if x.returncode else '')).strip()
MEMORIA = """import sys, os, io, json, contextlib
sys.path.insert(0, os.getcwd()); import estado, ganchos, terras, ato, caca, masmorra, viagem, reinos_leis, porta, noticias, classe, gente
ganchos.carrega(); L = json.loads(sys.argv[1])
for i in range(0, len(L), 4):
    P = []
    for d, a in L[i:i + 4]:
        p = os.fork(); P.append(p)
        if not p:
            os.environ['MOTOR10_MUNDO'] = d; E = estado.carrega(); open(d + '/tela', 'w', encoding='utf-8').write(terras.comando(E, estado.eu(E), a)[0])
            with contextlib.redirect_stdout(io.StringIO()): estado.grava(E)      # (o que as peças e as novidades dizem ao gravar é da tela do comando, e não desta saída)
            os._exit(0)
    [os.waitpid(p, 0) for p in P]"""      # o mesmo comando pelo módulo importado, como as outras provas o chamam (um filho limpo para cada): o caminho que o do terminal tem de repetir
def _cadeia(x):
    """uma fila de comandos sobre um save em disco, cada um num processo novo: [(o comando, a tela, a cópia do save de antes, a de depois)]"""
    d, A = x; R_ = []
    for i, a in enumerate(A): shutil.copytree(d, f'{d}_{i}'); s = _digita(d, *a); R_.append((a, s, f'{d}_{i}', shutil.copytree(d, f'{d}_{i}d')))
    return R_
_J12 = []
def A12():
    for _ in (_J12.pop() if _J12 else _a12()): pass
def _a12():
    """em dois tempos: prepara os saves e solta os processos; depois da pausa, recolhe e confere. Na prova inteira, os processos correm, de vagar (nice), enquanto as outras partes andam."""
    os.makedirs(os.path.join(_TMP.name, 'dado'), exist_ok=True); open(os.path.join(_TMP.name, 'dado', 'sitecustomize.py'), 'w').write(_DADO); casos = {}; antes = {}; T_ = 'terras.py'
    def grava(nome, E, *A):
        d = os.path.join(_TMP.name, 'a12_' + nome); E.pop('_F', None); a = os.environ['MOTOR10_MUNDO']; os.environ['MOTOR10_MUNDO'] = d; antes[nome] = estado.agora(E), Z._t(E, 'eu'), Z.ficou(E)
        try: estado.grava(E)
        finally: os.environ['MOTOR10_MUNDO'] = a
        casos[nome] = (d, [x.split() for x in A])
    def marca(d, eu): return json.load(open(d + '/gente.json', encoding='utf-8'))[eu]['marca'].get('terra')
    E = aberto(); eu = estado.eu(E); vai(E, Z.lid(E, 'fundo')); relogio(E, 0); grava('fundo', E, f'{T_} faz fundo ir preparo=a,b,c', f'{T_} faz fundo descer', f'{T_} faz fundo subir')
    E = aberto(); ap(E, ['pessoa', eu, 'carga.metal:1', 'soma', 9]); sair(E, 'caldeiras', 'bc', []); cmd(E, 'faz', 'caldeiras', 'forja'); relogio(E, 1); grava('forja', E, 'oficio.py forjar arma espada Incomum blocos=0 quarto=acaso', f'{T_} faz caldeiras forja 2', 'ato.py dormir 6')
    for i, a in enumerate(('dormir', 'deixar madeira:1')): E = aberto(); sair(E, 'mata', '', []); poe(E, div=9, tirou={eu: 9}); cmd(E, 'faz', 'mata', 'espera'); poe(E, div=11); volta(E); grava(f'mata{i}', E, f'{T_} faz mata {a}')
    grava('vela', na_vela(4), f'{T_} faz vela espera'); todas = dict(TT.MAR); sv = TT.MAR_CHANCE, TT.MAR_VENTO; TT.MAR_CHANCE = TT.MAR_VENTO = 1.0
    for k, (_, esc) in todas.items():
        E = aberto(); vai(E, 'barra_grande'); vai(E, 'foz_da_penha'); [TT.MAR.pop(x) for x in todas if x != k]; relogio(E, 0); q(RL.navega, E, eu, 'barra_grande', 0, 3, False, 'à vela'); TT.MAR.clear(); TT.MAR.update(todas); [grava(f'mar_{k}_{l}', E, f'{T_} responde {l}') for l in esc]
    TT.MAR_CHANCE, TT.MAR_VENTO = sv; p = casos['vela'][0] + '_p'; shutil.copytree(casos['vela'][0], p)
    X = concurrent.futures.ThreadPoolExecutor(4); f0 = X.submit(_digita, p, T_, cod=VE_PONTOS)      # o primeiro deixa os módulos compilados na pasta da prova; os outros o esperam
    Y = [X.submit(lambda a: (f0.result(), _digita(p, a, cod=VE_PONTOS))[1], a) for a in ('reinos.py', 'alma.py')]; Q_ = {n: X.submit(lambda c: (f0.result(), _cadeia(c))[1], c) for n, c in casos.items()}
    par = lambda: [(n, a, s, d0, d1) for n, f in Q_.items() for a, s, d0, d1 in f.result() if a[0] == T_ and a[-1] != 'dormir']      # (menos o de dormir na Mata, que vira oito dias: a A5 já o faz em memória)
    em = X.submit(lambda: _digita(p, json.dumps([[d0, a[1:]] for _, a, _, d0, _ in par()]), cod=MEMORIA))
    yield
    RR = {n: f.result() for n, f in Q_.items()}; C_ = par(); dif = [em.result()]; P = [f.result().splitlines()[-1].split() for f in [f0] + Y]; X.shutdown()
    le_ = lambda *x: open(os.path.join(*x), 'rb').read(); dif = [x for x in dif if x] + [(n, a, x) for n, a, s, d0, d1 in C_ if (x := [k for k in estado.ARQS if le_(d0, k + '.json') != le_(d1, k + '.json')] + (['a tela'] if le_(d0, 'tela').decode() not in s else []))]
    nao = [(n, a, s[-160:]) for n, L in RR.items() for a, s, _, _ in L if s.startswith('SAIU') or 'Nada mudou' in s]; fim = {}; TELAS.extend(s for L in RR.values() for _, s, *_ in L)
    for n, (d, _) in casos.items():
        os.environ['MOTOR10_MUNDO'] = d
        try: fim[n] = estado.carrega()
        finally: os.environ['MOTOR10_MUNDO'] = _TMP.name
        if (v := estado.valida(fim[n])): nao.append((n, v[:1]))
    n = sum(map(len, RR.values())); passou = {k: estado.agora(fim[k]) - antes[k][0] for k in ('fundo', 'forja', 'mata0', 'vela')}; v0, v1 = antes['vela'][1], Z._t(fim['vela'], eu); fo = [x[1] for x in RR['forja']]; m2, m3 = marca(RR['forja'][1][3], eu), Z._t(fim['forja'], eu)
    diz('A12 o comando digitado faz o que o de memória faz, com o save em disco no meio', not dif and not nao and n >= 23, (dif or nao)[:2] or f'{n} comandos'); diz('A12 nenhum ponto tem função do __main__, nem duas vezes a mesma', all(x[0] == 'PONTOS' and int(x[1]) > 100 and x[2:] == ['0', '0'] for x in P), P)
    diz('A12 o Fundo vai, desce e volta; o refém se solta dormindo, e paga deixando', passou['fundo'] == 3 and not Z._t(fim['fundo'], eu) and 'O barco volta ao porto' in RR['fundo'][-1][1] and passou['mata0'] >= 48 and not Z._t(fim['mata0'], eu) and eu not in Z.ficou(fim['mata0']) and Z.ficou(fim['mata1'])[eu]['paga'] == antes['mata1'][2][eu]['paga'] - 2, (passou, antes['mata1'][2], RR['mata1'][0][1]))
    diz('A12 as Caldeiras: abre a obra, forja dois blocos, e o sono conta', ': 2 de' in fo[1] and 'dorme' in fo[2] and m2['blocos'] == 2 and m3['blocos'] > 2, (m2, m3, [x[:200] for x in fo]))
    diz('A12 a Vela: um comando, um bloco, um passo da regra', passou['vela'] == 1 and v1['blocos'] == v0['blocos'] + 1 and v1['conta'] <= v0['conta'] + 1, (v0, v1)); M_ = {k: x for k, x in fim.items() if k.startswith('mar_')}; diz('A12 o barco anda com cada resposta', len(M_) == sum(len(x[1]) for x in todas.values()) >= 13 and all(not Z._t(x, eu) and x['gente'][eu]['lugar'] == 'barra_grande' for x in M_.values() if x['gente'][eu]['estado'] == 'vivo'), len(M_))


def A13():
    import oficio, contrato as CT, fala; val = lambda E: not estado.valida(E)
    def inteiro(E): eu = estado.eu(E); C_ = E['gente'][eu]; c = C_['corpo']; ef = [['pessoa', eu, x, 'soma', -c[x]] for x in ('fome', 'sono', 'cansaco') if c[x]] + ([['pessoa', eu, 'pv', 'soma', estado.pv_max(C_) - C_['pv']]] if C_['pv'] < estado.pv_max(C_) else []); ef and ap(E, *ef)
    def bancada(sem, **m):
        E = aberto(); eu = estado.eu(E); E['relogio']['semente'] = sem; ap(E, ['pessoa', eu, 'carga.metal:1', 'soma', 30]); sair(E, 'caldeiras', '', []); cmd(E, 'faz', 'caldeiras', 'forja'); m and poe(E, **m); return E, eu
    # um golpe por comando, em tudo o que leva muitos blocos
    mal = []; bate = 0
    def um(E, eu, f, nome):
        nonlocal bate
        a = Z._t(E, eu) or {}; s = f(); b = Z._t(E, eu) or {}; d = b.get('golpes', 0) - a.get('golpes', 0); bate += d
        if d > 1 or d and not a.get('aviso'): mal.append((nome, d, s[-200:]))
        return s
    F6 = []
    for sem in range(4):
        E, eu = bancada(50 + sem); q(oficio.forjar, E, eu, oficio.molde('armadura', 1, 'Couraça da prova', material='placa', cobre=['tronco']), blocos=0, quarto='acaso')
        for _ in range(5):
            if not Z._t(E, eu): break
            inteiro(E); F6.append(um(E, eu, lambda: cmd(E, 'faz', 'caldeiras', 'forja', '6'), 'forja'))
    n6 = bate
    for k in ('caldeiras', 'colo', 'passo', 'lenta', 'lingua'):
        for sem in range(2):
            E = aberto(); eu = estado.eu(E); E['relogio']['semente'] = 70 + sem; l = Z.lid(E, k); vai(E, (Z._povoados(E, l) or [Z.segredo('ONDE')[k]['vizinhos'][0]])[0]); um(E, eu, lambda: txt(q(caca.sair, E, eu, l, blocos='6', recanto=k if Z.recanto(k) else None)), 'caça ' + k)
    diz('A13 nenhum comando de muitos blocos dá mais de um golpe, nem golpe sem aviso num comando anterior', not mal and n6 >= 4, mal[:2] or f'{len(F6)} forjas de seis blocos, {n6} golpes; {bate - n6} na caça'); diz('A13 a forja diz por que parou, e quanto faltava', any('PAROU: o lugar bateu; resta' in x for x in F6) and any('PAROU: o lugar avisou; resta' in x for x in F6), F6[:1])
    # o sono nas Caldeiras
    E, eu = bancada(61, conta=1); t0 = Z._t(E, eu); s1 = txt(q(ato.dormir, E, eu, 7, True)); u1 = ato.ultima_linha(E, eu); t1 = Z._t(E, eu); g = 0; X = []
    for _ in range(3): a = Z._t(E, eu).get('golpes', 0); X.append(txt(q(ato.dormir, E, eu, 7, True)) + q(ato.ultima_linha, E, eu)); g = max(g, (Z._t(E, eu) or {}).get('golpes', 0) - a)
    TELAS.extend([s1, u1, *X]); n = int(re.search(r'dorme (\d+) bloco', s1)[1]); diz('A13 o sono nas Caldeiras conta bloco a bloco, para no aviso, e o golpe o interrompe', t1['blocos'] == t0['blocos'] + n and n < 7 and t1.get('aviso') and not t1['golpes'] and 'PAROU' in s1 and 'o lugar avisou' in s1 and 'AVISO' in u1 and g == 1 and any('o lugar bateu' in x for x in X) and val(E), (n, t1, s1[-160:], u1[:160]))
    E, eu = bancada(61, conta=2, aviso=1); g0 = Z._t(E, eu).get('golpes', 0); ato.passa(E, eu, 6, 'dormir', dorme='chao', para=False); w = Z._t(E, eu).get('golpes', 0) == g0; cmd(E, 'faz', 'caldeiras', 'sair'); s = txt(q(ato.dormir, E, eu, 2, True)); diz('A13 cair no sono não passa do aviso; longe dali, dormir é só dormir', w and not Z._t(E, eu) and 'o lugar' not in s and val(E), s)
    # o patamar vazio do Eco
    E = aberto(); eu = estado.eu(E); ap(E, *Z._reg_ef(E, 'boca', foi=[1])); sair(E, 'boca', '', E['_F']); s = [cmd(E, 'faz', 'boca', a) for a in ('descer', 'deixar', 'descer', 'deixar', 'descer')]; diz('A13 o Eco: o patamar vazio não oferece nada', 'Não há mais nada aqui' in s[0] and 'faz boca deixar' not in s[0] and 'Já não há nada' in s[1] and 'faz boca deixar' in s[2] and 'faz boca deixar' not in s[4], s)
    # o lugar que acabou
    ok = []
    for k in TT.FIM:
        E = aberto(); eu = estado.eu(E); d = E['relogio']['dia']; ap(E, *(Z._reg_ef(E, k, fim=d) if k != 'caldeiras' else [['mundo', 'oculto', 'mitica/lugar/caldeiras', 'poe', d]])); p = Z.pagina(E, eu, k); A = Z.fim_diz(E, k, True)
        if k == 'vela': sid = Z.lid(E, k); vai(E, Z._povoados(E, sid)[0]); q(masmorra.descer, E, eu, E['lugares'][sid]['masmorra'], luz='tocha'); x = dict(estado.descida(E, eu), sala=sid, fase='anda'); x.pop('encontro', None); ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', x]); s = '\n'.join(Z._entra_sala(E, eu, sid))
        elif k == 'fundo': vai(E, Z.lid(E, k)); s = cmd(E, 'faz', k, 'ir'); A = 'Naquele mar não toca mais nada'
        else: l = Z.lid(E, k); vai(E, (Z._povoados(E, l) or [Z.segredo('ONDE').get(k, {}).get('vizinhos', [None])[0]])[0]); s = txt(q(caca.sair, E, eu, l, blocos='1')); TELAS.append(s)
        c = cmd(E, 'faz', k, 'espera') if k != 'fundo' else ''; TELAS.append(p); ok.append((k, 'Acabou' in p and TT.FIM[k][0] in p and 'Preparo' not in p and (k == 'caldeiras' or f'no Dia {d}:' in p) and A in s and not Z._t(E, eu) and (k == 'fundo' or 'Acabou' in c)))
    E = aberto(); diz('A13 o lugar que acabou o diz, na página e a quem chega; o que ainda manda, não', all(x[1] for x in ok) and not any('Acabou' in Z.pagina(E, estado.eu(E), k) for k in Z.T_) and {k for k in Z.T_ if re.search(rf"_reg_ef\(E, '{k}'[^\n]*?fim=", open(Z.__file__, encoding='utf-8').read())} <= set(TT.FIM), ok)
    # sem voz e sem letra: cada porta por onde se pede
    E = aberto(); eu = estado.eu(E); vai(E, 'varzea_da_nevoa'); k = next(x for x, p in sorted(E['gente'].items()) if p['lugar'] == 'varzea_da_nevoa' and x != eu and p['estado'] == 'vivo' and not estado.fora(E, x)); D = E['relogio']['dia'] + 5
    def tenta(): return [str(q(f)) for f in (lambda: fala.conta(E, eu, k, 'medio', 'firme', 'negocio'), lambda: fala.conta(E, eu, k, 'medio'), lambda: CT.contrata(E, eu, k, 1, 'firme', True), lambda: CT.contrata(E, eu, k, 1), lambda: CT.coletor(E, eu, k, 'madeira:0'), lambda: CT.favor(E, eu, k, 1, 'a prova'))]
    a0 = pickle.dumps(E, 5); a = tenta(); E = pickle.loads(a0); ap(E, ['pessoa', eu, 'marca.terra_fica', 'poe', dict(voz=D)]); z = h(E['gente']); b = tenta()[:2]; E = pickle.loads(a0); ap(E, ['pessoa', eu, 'marca.terra_fica', 'poe', dict(letra=D)]); c = tenta(); diz('A13 sem voz não se fala preço, sem letra não se assina, e o resto passa', not any('sem voz' in x or 'traço' in x for x in a) and b[0].startswith('SAIU Preço se fala') and 'sem voz' in b[1] and not b[1].startswith('SAIU') and all('traço' in x for x in c[2:5]) and not any('traço' in x for x in c[:2] + c[5:]), (a, b, c))



# ---------- A14: a área usada como o jogador a usa, pelo comando de verdade ----------
def _nomes():
    """nome que o módulo chama e ninguém define (o que só estoura no dia em que alguém chega lá)"""
    import symtable, builtins
    out = []
    for f in ('terras', 'terras_passado', 'terras_veios', 'tabelas_terras', 'tabelas_terras_passado', 'tabelas_terras_veios'):
        st = symtable.symtable(open(os.path.join(RAIZ, f + '.py'), encoding='utf-8').read(), f, 'exec'); tem = set(st.get_identifiers()); fila = [st]
        while fila: t = fila.pop(); fila += t.get_children(); out += [(f, t.get_name(), x.get_name()) for x in t.get_symbols() if x.is_global() and x.get_name() not in tem and not hasattr(builtins, x.get_name())]
    return out
def _golpes(E, eu, f, nome, mal):
    """roda f, e guarda em `mal` o golpe (ou a luta que o lugar abre) que veio sem o aviso num comando ANTERIOR, ou dois no mesmo"""
    a = dict(Z._t(E, eu) or {}); s = f(); b = Z._t(E, eu) or {}; d = b.get('golpes', 0) - a.get('golpes', 0) if a and b.get('desde') == a.get('desde') and b.get('k') == a.get('k') else 0
    if d > 1 or (d or a and ('O GOLPE' in s or 'A LUTA ABRE' in s)) and not a.get('aviso'): mal.append((nome, d, s[-200:]))
    return s
def A14():
    import oficio, improviso, magia_mundo as MM, unica, terras_passado as TP
    val = lambda E: not estado.valida(E); diz('A14 nenhum módulo da área chama nome que não existe', not _nomes(), _nomes())
    # a Boca até o patamar 4: sozinho, com um na corda, com três lá dentro
    mal = []; conta = {}; ruim = []; feito = None
    for nome, n, prep in (('só', 0, ''), ('corda', 1, 'ab'), ('três', 3, '')):
        c = conta[nome] = dict(nome=0, poço=0, saiu=0)
        for sem in range(5):
            E = aberto(); eu = estado.eu(E); E['relogio']['semente'] = sem; sair(E, 'boca', prep, E['_F'][:n]); [_golpes(E, eu, lambda: cmd(E, 'faz', 'boca', 'descer'), nome, mal) for _ in range(4)]
            for _ in range(8):
                t = Z._t(E, eu)
                if t.get('fora') or t.get('subiu'): break
                _golpes(E, eu, lambda: cmd(E, 'faz', 'boca', 'espera'), nome, mal)
            if eu in Z._t(E, eu)['fora']: c['poço'] += 1; s = cmd(E, 'faz', 'boca', 'buscar'); ruim += [] if ' desce e diz o nome dele' in s and 'Alguém' not in s else [s[-120:]]
            c['nome'] += Z.perdeu(E, eu, 'nome'); volta(E); c['saiu'] += not Z._t(E, eu); ruim += estado.valida(E)[:1]
            if nome == 'só' and Z.perdeu(E, eu, 'nome'): feito = E
    diz('A14 no patamar 4, sozinho perde-se o nome; com alguém na corda ou lá dentro, é essa pessoa quem desce', not mal and not ruim and conta['só'] == dict(nome=5, poço=0, saiu=5) and all(conta[x]['nome'] == 0 and conta[x]['poço'] >= 3 and conta[x]['saiu'] == 5 for x in ('corda', 'três')), (conta, mal[:2], ruim[:2]))
    # sem o nome: a Mana e as passivas dormem, na luta e fora dela; alguém que o quer bem acaba com isso, ou o prazo
    E = feito; eu = estado.eu(E); p = E['gente'][eu]; f, g = E['_F'][:2]; b = pickle.dumps(E, 5); classe = dict(chave='x', nome='x'); F_ = lambda: estado.lutador(E, eu); dorme = estado.mana(p) == 0 and unica.acesas(dict(p, classe=classe)) == [] and F_().get('sem_nome') and bool(Z._nao_lanca(None, F_(), None, None)); nao = txt(q(MM.lancador, E, eu, 'curar')); tela_ = cmd(E); tinha = estado.mana(p, dorme=False)
    vai(E, p['lugar'], [f, g]); ap(E, ['pessoa', g, f'afeto.{eu}', 'soma', dict(a=-60, r=0)]); frio = cmd(E, 'faz', 'boca', 'buscar', g); h0 = h(E); so = cmd(E, 'faz', 'boca', 'buscar'); a0 = estado.agora(E); quer = cmd(E, 'faz', 'boca', 'buscar', f); custou = estado.agora(E) - a0; volta_ = not Z.perdeu(E, eu, 'nome') and estado.mana(E['gente'][eu]) >= tinha > 0 and unica.acesas(dict(E['gente'][eu], classe=classe)) == [classe] and not F_().get('sem_nome')
    E2 = pickle.loads(b); estado.da_etapa_registra(E2); dias(E2, TT.BOCA[3]['perde'] + 1); diz('A14 sem o nome, a Mana e as passivas dormem; quem o quer bem lho diz (1 bloco), ou passa o prazo', dorme and 'próprio nome' in nao and 'o nome dele, até o Dia' in tela_ and frio.startswith('SAIU') and so.startswith('SAIU') and custou == 1 and volta_ and not (E2['gente'][eu]['marca'].get('terra_fica') or {}).get('nome') and val(E) and val(E2), (dorme, nao, frio[:90], quer[:90], custou))
    # a bancada armada: cada bloco conta uma vez, seja ele de forja, de tirar, de esperar ou de sono
    mal = []; bate = 0; P_ = []
    for sem in range(2):
        for a in (('tirar', 'cobre-de-brasa'), ('espera',), ('forja',), ('forja', '6'), None):
            E = aberto(); eu = estado.eu(E); E['relogio']['semente'] = sem; ap(E, ['pessoa', eu, 'carga.metal:1', 'soma', 30]); sair(E, 'caldeiras', '', []); cmd(E, 'faz', 'caldeiras', 'forja'); q(oficio.forjar, E, eu, oficio.molde('armadura', 1, 'Couraça da prova', material='placa', cobre=['tronco']), blocos=0, quarto='acaso'); sem or P_.append(txt(q(caca.volta, E, eu)))
            for _ in range(5):
                if not Z._t(E, eu): break
                s = _golpes(E, eu, (lambda: cmd(E, 'faz', 'caldeiras', *a)) if a else (lambda: txt(q(ato.dormir, E, eu, 2))), a or 'dormir', mal); P_ += re.findall(r'restava[m]? (\d+)', s) if a == ('forja', '6') else []
            bate += (Z._t(E, eu) or {}).get('golpes', 0)
    diz('A14 com a bancada armada, nenhum golpe sem o aviso num comando anterior, nem dois num só; a forja diz só o que a obra ainda pede; `caca.py volta` aponta a saída', not mal and bate > 8 and all(int(x) <= 3 for x in P_ if x.isdigit()) and any('faz caldeiras sair' in x for x in P_), (bate, mal[:2], sorted(set(P_))[:4]))
    # a areia, o sino, e quem morre lá dentro
    E = aberto(); eu = estado.eu(E); sair(E, 'areia', '', []); a0 = estado.agora(E), h(E); A = [cmd(E, 'faz', 'areia', x) for x in ('largar', 'volta')]; diz('A14 fora da areia, `largar` e `volta` recusam sem gastar', all(x.startswith('SAIU Ele não está na areia') for x in A) and (estado.agora(E), h(E)) == a0, A)
    # o Sino sem licença: a pena espera em cima, começa inteira no dia em que ele sobe, e enquanto dura ele não desce, não caça e não embarca
    E = aberto(); eu = estado.eu(E); sair(E, 'terceiro'); s = cmd(E, 'faz', 'terceiro', 'bater'); la = not E['gente'][eu]['marca'].get('detido'); dias(E, 5); v = volta(E); x = E['gente'][eu]['marca'].get('detido') or {}; d = E['relogio']['dia']; z = h(E); N = [sair(E, 'terceiro'), txt(q(caca.sair, E, eu, next(y for y in E['lugares'][E['gente'][eu]['lugar']]['vizinhos'] if E['lugares'][y].get('tipo') == 'ermo'), blocos='1'))]; dias(E, 1)
    diz('A14 o Terceiro Sino sem licença: a pena se diz uma vez, no futuro, sem falar de aviso; começa inteira ao subir, e segura quem quer partir', la and 'começa quando ele subir: 3 dias detido' in s and 'aviso' not in s.lower() and s.count('A pena') == 1 and x.get('ate') == d + 3 and f"A pena começa agora: detido em Candeia até o Dia {d + 3}" in v and all(y.startswith('SAIU') and 'não parte' in y and 'reinos.py solta' in y for y in N) and val(E), (s, v[:200], x, N))
    # o Campo: de dia, e antes da pergunta, ninguém tem lado; depois dela, a tela diz que é luta antes de a luta abrir
    mal = []; abriu = 0; S_ = []
    for hora_ in range(6):
        for com in (0, 3):
            for prep in ('', 'ab'):
                E = aberto(); eu = estado.eu(E); E['relogio']['semente'] = 30 + hora_; relogio(E, hora_); s0 = sair(E, 'campo', prep, E['_F'][:com]); b0 = estado.agora(E); s = _golpes(E, eu, lambda: cmd(E, 'faz', 'campo', 'lado', 'ab'[com // 3]), 'lado ao chegar', mal); mal += [] if s.startswith('SAIU') and 'perguntou' in s and estado.agora(E) == b0 and '|lado ' not in s0 else [(hora_, com, prep, s[:120])]
                for a in ('espera', 'lado a', 'lado a'):
                    if (Z._t(E, eu) or {}).get('luta'): break
                    s = _golpes(E, eu, lambda: cmd(E, 'faz', 'campo', *a.split()), a, mal); S_.append(s)
                abriu += 'A LUTA ABRE' in s; larga_luta(E)
    E = aberto(); ap(E, *Z._reg_ef(E, 'campo', contado=1)); relogio(E, 3); sair(E, 'campo', '', E['_F']); s = [cmd(E, 'faz', 'campo', *a.split()) for a in ('espera', 'lado a')]; diz('A14 o Campo: `lado` só vale para quem foi perguntado, a luta vem depois do aviso, e os mortos que já ouviram não perguntam mais', not mal and abriu >= 8 and any('luta contra o outro' in x for x in S_) and 'De quem és' not in s[0] and s[1].startswith('SAIU'), (mal[:3], abriu, s))
    # o ato que não teria efeito recusa antes de cobrar o bloco; a maré se espera; o preparo diz o que gasta
    mal = []
    for k, prep, m, A in (('colo', '', {}, 'cavar'), ('lingua', '', {}, 'descer'), ('boca', 'a', dict(pat=2, subiu=1, aviso=1), 'descer'), ('boca', 'a', {}, 'subir'), ('terceiro', '', dict(caiu=1), 'escutar'), ('passo', 'b', {}, 'cruzar')):
        E = aberto(); eu = estado.eu(E); relogio(E, 2); sair(E, k, prep, E['_F'][:1]); m and poe(E, **m); z = h(E); s = cmd(E, 'faz', k, A); mal += [] if s.startswith('SAIU') and s.endswith('Nada mudou.') and h(E) == z else [(k, A, s[:120])]
    E = aberto(); vai(E, Z.lid(E, 'fundo')); cmd(E, 'faz', 'fundo', 'ir'); poe(E, fim=1); z = h(E)
    for A in ('descer', 'puxar', 'buscar'): s = cmd(E, 'faz', 'fundo', A); mal += [] if s.startswith('SAIU') and h(E) == z else [('fundo', A, s[:120])]
    E = na_vela(3); z = h(E); s = cmd(E, 'faz', 'vela', 'arrastar'); mal += [] if s.startswith('SAIU') and h(E) == z else [('vela', 'arrastar', s[:120])]; diz('A14 o ato sem efeito recusa sem gastar bloco', not mal, mal[:3])
    ok = []
    for hora_ in range(6):
        E = aberto(); eu = estado.eu(E); relogio(E, hora_); s = sair(E, 'areia', 'c', []); falta = int((re.search(r'baixa daqui a (\d) bloco', s) or [0, 0])[1]); [cmd(E, 'faz', 'areia', 'espera') for _ in range(falta)]; ok.append(E['relogio']['bloco'] in TT.AREIA['janela'] and 'Desce-se' not in cmd(E, 'faz', 'areia', 'ir', 'perto') and bool(Z._t(E, eu).get('faixa')) and ('gastou 4 de prata' in s) and cmd(E, 'faz', 'areia', 'espera').startswith('SAIU'))
    p = cmd(E, 'olha', 'areia'); diz('A14 a Areia diz quantos blocos faltam, e a maré se espera; o preparo diz o preço na página e o que gastou na saída', all(ok) and '(gasta 4 de prata)' in p and '(gasta 1 de madeira Comum)' in p, (ok, p[-300:]))
    # com gente na corda, o nome de quem a segura também serve
    E = aberto(); eu = estado.eu(E); F = E['_F']; sair(E, 'boca', '', F[:1]); poe(E, fora={eu: ['poco', 0]}, aviso=1, viu=1, pat=4); z = h(E); a = cmd(E, 'faz', 'boca', 'buscar', F[1]); b = h(E) == z; c = cmd(E, 'faz', 'boca', 'buscar', F[0]); diz('A14 na Boca, com gente na corda: o nome dela serve, e o de outro ensina o comando', a.startswith('SAIU Quem segura a corda é') and 'sem nome' in a and b and 'desce e diz o nome dele' in c and not Z._t(E, eu)['fora'], (a, c))
    E = aberto(); eu = estado.eu(E); F = E['_F'][:1]; sair(E, 'caldeiras', '', F); s = ''
    for _ in range(40):
        p = E['gente'][eu]
        if p['estado'] != 'vivo': break
        p['pv'] > 1 and ap(E, ['pessoa', eu, 'pv', 'soma', 1 - p['pv']]); s0 = s; s = cmd(E, 'faz', 'caldeiras', 'espera')
    m = E['gente'][eu]['marca']; diz('A14 quem morre lá dentro foi avisado no comando de antes, fecha a saída, solta quem foi junto, e a tela conta', E['gente'][eu]['estado'] == 'morto' and not m.get('caca') and not m.get('terra') and not estado.fora(E, F[0]) and 'morreu no Dia' in s and 'o próximo golpe mata' in s0 and 'Prova' in s0.split('Com o PV que ')[-1] and val(E), (s0[-200:], s[-200:]))
    # a página do cruzamento abre o que ela ensina; sem ela, nada
    W = Z.segredo('VIGIA'); E = aberto(); eu = estado.eu(E); r0 = cmd(E, 'olha', W['nomes'][0]); r1 = cmd(E, 'olha', 'lugar-nenhum'); b0 = TP.sabe_boca(E, eu, W['mid'], W['boca']); ap(E, *TP._pagina_ef(E, eu, W['pagina'], 'a prova')); vai(E, W['de']); a0 = estado.agora(E); sala = next(s for n in E['lugares'][W['mid']]['niveis'] for s in n['salas'] if isinstance(E['lugares'][s].get('dragao'), dict)); v = []
    for d in (300, 100, 20): E['lugares'][sala]['dragao']['dorme_ate'] = E['relogio']['dia'] + d; v.append(cmd(E, 'olha', W['nomes'][0]))
    diz('A14 a página do cruzamento abre o que ela ensina; sem ela, o nome é o de lugar nenhum', r0.split('?')[1] == r1.split('?')[1] and not b0 and TP.sabe_boca(E, eu, W['mid'], W['boca']) and all(W['faixas'][i][1] in v[i] for i in range(3)) and estado.agora(E) - a0 == 18 and val(E))
    # por outra boca não se cai na sala armada sem a ver: o chão armado para o grupo na soleira, e dali se sai inteiro
    ok = []; O_ = aberto(); B_ = [(m, k) for m, l in sorted(O_['lugares'].items()) if l.get('tipo') == 'masmorra' for k in sorted(l.get('bocas') or {})]
    livre = TP._posto_livre, TP._contrapeso; TP._posto_livre = TP._contrapeso = lambda E: True      # o guarda do posto já deixou passar, e no corredor vem peso igual
    for m, k in B_:
        E = aberto(); eu = estado.eu(E); b = E['lugares'][m]['bocas'][k]; de = b['de']; ap(E, *TP.boca_ef(E, eu, m, k), ['lugar', b['sala'], 'armadilhas', 'poe', [dict(tipo='pedra', cat=3, onde='chão')]]); vai(E, de if E['lugares'][de]['tipo'] != 'ermo' else E['lugares'][de]['vizinhos'][0]); pv = E['gente'][eu]['pv']
        s = txt(q(masmorra.descer, E, eu, m, boca=k)); d = estado.descida(E, eu)
        if s.startswith('SAIU'): ok.append((m, k, s[:90])); continue
        z = d and d['fase'] == 'armadilha' and 'PAROU: ' in s and E['gente'][eu]['pv'] == pv; q(masmorra.sair, E, eu); ok.append((m, k, bool(z and '`masmorra.py sair`' in s and '`voltar`' not in s and not estado.descida(E, eu) and E['gente'][eu]['pv'] == pv and val(E))))
    TP._posto_livre, TP._contrapeso = livre; diz('A14 quem chega por outra boca vê o chão armado antes de pisar, e pode sair dali', len(ok) == len(B_) == 11 and all(x[2] is True for x in ok), [x for x in ok if x[2] is not True] or len(ok))
    mundo_todo(True); dias_ = [30]      # o mundo inteiro vira nos primeiros 30 dias (um sono de um mês); o segundo mês dormido era a metade do tempo desta parte, e ali vira o dos lugares
    ato._mundo_vira = lambda *a, **k: (dias_.append(dias_.pop() - 1) or VIRA[0](*a, **k)) if dias_[0] > 0 else Z.virada(*a, **k)
    try: _sorteio()
    finally: mundo_todo(False)


def _sorteio(n=160, base=9000):
    """comandos sorteados em todos os lugares, só e acompanhado, com e sem preparo, com o relógio a correr além do maior prazo: nada estoura, nada é recusado pelo estado, a prata é a mesma, e o golpe só depois do aviso"""
    K = [k for k in Z.T_ if Z.ATOS.get(k) and k != 'encruzilhada']; mal = []; ruim = []; valeu = 0; feitos = set(); sem = base
    def arg(E, k, a, r, F):
        y = (Z.ATOS[k].get(a) or (0, a))[1].partition(' ')[2].strip('[]'); return [] if not y else [r.choice(y.split('|'))] if '|' in y and y[0].islower() else [r.choice(list(Z.T_[k]['da']) or ['x'])] if 'MAT' in y else ['comida', '2'] if y.startswith('BEM') else [r.choice(('1', '6'))] if y == 'N' else [r.choice(F or [estado.eu(E)])]
    while n > 0:
        sem += 1; r = random.Random(sem); k = K[sem % len(K)]; E = na_vela(sem) if k == 'vela' else aberto(); eu = estado.eu(E); E['relogio']['semente'] = sem; F = E['_F'][:r.choice((0, 1, 3))]; ap(E, ['pessoa', eu, 'carga.metal:1', 'soma', 12]); hist = [k]
        for i in range(20):
            p = E['gente'][eu]
            if p['estado'] != 'vivo': break
            if not Z._t(E, eu) and not estado.fora(E, eu):
                if i: k = r.choice([x for x in K if x != 'vela' and Z.lid(E, x) in E['lugares'] and Z._povoados(E, Z.lid(E, x))]); hist.append(k)
                g = [x for x in F if E['gente'][x]['estado'] == 'vivo' and not estado.fora(E, x)]; prep = r.choice(('', '', 'a', 'bc', 'abc'))
                if k == 'fundo': vai(E, Z.lid(E, k), g); cmd(E, 'faz', k, 'ir', *(['com=' + ','.join(g)] if g else []), *(['preparo=' + ','.join(prep)] if prep else []))
                elif k != 'vela': sair(E, k, prep, g)
            z = r.random(); t = Z._t(E, eu) or {}; k = t.get('k') if Z.ATOS.get(t.get('k')) else k; fase = (p['marca'].get('caca') or {}).get('fase'); d = (estado.descida(E, eu) or {}).get('fase')
            if fase not in (None, 'procura'): c, f = ('deixar',), lambda: txt(q(caca.deixar, E, eu))
            elif d not in (None, 'anda'): c, f = ('recuar',), lambda: txt(q(masmorra.recuar, E, eu))
            elif i == 0 and k == 'campo': c = ('faz', k, 'lado', r.choice('ab')); f = lambda: cmd(E, *c)      # antes de alguém perguntar
            elif z < .74: a = r.choice([x.split(' ')[0] for x in Z._atos(k, t) + ['lado a'] * (k == 'campo')] + (['espera'] * 2 if k not in Z.SEM_ESPERA else []) + (['tirar'] if k in Z.TIRAM else [])); c = ('faz', k, a, *(arg(E, k, a, r, F) if a != 'tirar' else [r.choice(list(Z.T_[k]['da']) or ['x'])])); f = lambda: cmd(E, *c)
            elif z < .82: c, f = ('dormir',), lambda: txt(q(ato.dormir, E, eu, 3))
            elif z < .90: c, f = ('volta',), lambda: volta(E)
            elif z < .95: c = ('olha', r.choice(list(Z.T_))); f = lambda: cmd(E, *c)
            else: c = ('tempo',); f = lambda: estado.aplica(E, 'tempo', [['relogio', r.choice((1, 6, 40, 200))]], texto='passa') and ''
            hist.append(c); n -= 1; p0 = R.prata_total(E)
            try: s = _golpes(E, eu, f, (sem, c), mal) if c[0] != 'tempo' else f()
            except Exception as e: ruim.append((sem, repr(e)[:100], hist[-5:])); break
            if 'recusado, nada mudou' in s: ruim.append((sem, s[:120], hist[-4:]))
            if not s.startswith('SAIU'): valeu += 1; feitos.add(c[:3])
            if c[0] in ('faz', 'olha') and R.prata_total(E) != p0: ruim.append((sem, 'a prata', hist[-3:]))
            if (Z._t(E, eu) or {}).get('luta'): larga_luta(E)
        ruim += [(sem, x, hist[-6:]) for x in estado.valida(E)[:1]]; m = E['gente'][eu]['marca']
        if E['gente'][eu]['estado'] != 'vivo' and (m.get('caca') or m.get('terra')): ruim.append((sem, 'morto, e a ida aberta', hist[-4:]))
        if json.loads(json.dumps(E['gente'][eu])) != E['gente'][eu]: ruim.append((sem, 'o disco muda a ficha', hist[-4:]))
    diz('A14 comandos sorteados nos lugares todos: nenhuma exceção, nada recusado pelo estado, a prata igual', not ruim and valeu >= 75, f'{valeu} comandos, {len(feitos)} diferentes · {ruim[:3]}'); diz('A14 e nenhum golpe sem o aviso num comando anterior', not mal, mal[:3])


def A15():
    import corpo, re
    pct = lambda s, x: int((re.search(x + r' (\d+)%', s) or [0, -1])[1])
    import teste; R_ = []; rola0 = teste.rola; teste.rola = lambda *a, **k: R_.append(rola0(*a, **k)) or R_[-1]
    def rolou(E): r = R_.pop() if R_ else None; R_.clear(); return r and round(100 * T.chance_teste(r['contra'] - r['bonus'] - r['pena'] - r['mais'], E['gente'][r['quem']]['atributos'][r['atributo']]))
    # matéria que ninguém sabe tirar: a recusa vem antes do bloco e do dado
    E = aberto(); eu = estado.eu(E); ap(E, ['lugar', Z.lid(E, 'cratera'), 'veios.ferro-de-estrela', 'poe', 2]); sair(E, 'cratera'); z = h(E); n = len(E['turno']['dados']); s = cmd(E, 'faz', 'cratera', 'tirar', 'ferro-de-estrela')
    diz('A15 o que ele não sabe tirar recusa antes do bloco e do dado', bool(Z._mod('materiais')) or ('não sabe tirar' in s and h(E) == z and len(E['turno']['dados']) == n), s)
    # a chance antes do dado, pela conta que rola: tirar, a areia, o posto
    bem = Z._bem
    if Z._mod('materiais') is None: Z._bem = lambda E, m: m if ':' in m else 'metal:1'
    try:
        E = aberto(); eu = estado.eu(E); ap(E, ['lugar', Z.lid(E, 'calada'), 'veios', 'poe', {'metal:1': 2}]); Z.T_['calada']['da']['metal:1'] = 'veio'; a = sair(E, 'calada'); cmd(E, 'faz', 'calada', 'tirar', 'metal:1'); X = [(pct(a, r'MATÉRIA`\):'), rolou(E))]
    finally: Z._bem = bem; Z.T_['calada']['da'].pop('metal:1', None)
    E = aberto(); eu = estado.eu(E); relogio(E, 0); a = sair(E, 'areia', '', []); s = cmd(E, 'faz', 'areia', 'ir', 'longe'); v = volta(E); X.append((pct(s, r'volta`\):'), rolou(E)))
    aviso = 'custa tudo o que vocês carregam' in s and 'não custa nada' not in s and 'de longe' in a
    for ato_ in ('verdade', 'enganar', 'senha', 'pedir'):
        E = aberto(); a = sair(E, 'posto'); cmd(E, 'faz', 'posto', ato_); X.append((pct(a, ato_), rolou(E)))
    for k_, a_, x in (('terceiro', 'escutar', r'escutar`\):'),):
        E = aberto(); a = sair(E, k_); cmd(E, 'faz', k_, a_); X.append((pct(a, x), rolou(E)))
    grau = Z.grau; Z.grau = lambda E, p, k: ''      # a página ainda em branco: é quando `olha` rola
    E = aberto(); a = sair(E, 'calada'); cmd(E, 'olha', 'calada'); X.append((pct(a, 'entender:'), rolou(E))); Z.grau = grau
    E = aberto(); vai(E, Z.lid(E, 'fundo')); a = cmd(E, 'faz', 'fundo', 'ir'); s = cmd(E, 'faz', 'fundo', 'descer'); X.append((pct(a, r'descer`\):'), rolou(E)))
    E = aberto(); eu = estado.eu(E); sair(E, 'cratera', '', E['_F']); a = cmd(E, 'faz', 'cratera', 'lei', 'fechada'); ap(E, *Z._reg_ef(E, 'cratera', chegou=['um bando', E['relogio']['dia']])); cmd(E, 'faz', 'cratera', 'espera'); X.append((pct(a, 'meia-volta:'), rolou(E)))
    teste.rola = rola0
    diz('A15 depois de um toque do sino, a chance do seguinte está dita', 'descer`):' in s or 'buscar`):' in s, s[-200:])
    # a chance não promete o que o jogo recusa: o ano cheio, e a parte já levada pela lei
    bem = Z._bem
    if Z._mod('materiais') is None: Z._bem = lambda E, m: m if ':' in m else 'metal:1'
    try:
        E = aberto(); eu = estado.eu(E); ap(E, ['lugar', Z.lid(E, 'cratera'), 'veios', 'poe', {'ferro-de-estrela': 3}]); sair(E, 'cratera', '', E['_F']); antes = cmd(E, 'faz', 'cratera'); ap(E, Z.oc_ef('lendaria', E['relogio']['dia'])); cheio = cmd(E, 'faz', 'cratera')
        ap(E, Z.oc_ef('lendaria', None), *Z._reg_ef(E, 'cratera', lei=['aberta', eu], levou=[eu])); levou = cmd(E, 'faz', 'cratera')
    finally: Z._bem = bem
    diz('A15 a chance de tirar não aparece quando o jogo vai recusar', pct(antes, r'MATÉRIA`\):') >= 0 and all(pct(x, r'MATÉRIA`\):') < 0 for x in (cheio, levou)) and 'por ano' in cheio and 'a dele já saiu' in levou, (antes[-90:], cheio[-120:], levou[-120:]))
    diz('A15 a chance se diz antes de cada dado, e é a que rola (tirar, a areia, o posto, a pedra, olhar, o sino, o buraco)', all(x == y and x >= 0 for x, y in X), X)
    diz('A15 o aviso da areia diz o que correr custa', aviso, s)
    # a porta do posto
    def abre(como):
        for sem in range(20):
            E = aberto(); eu = estado.eu(E); E['relogio']['semente'] = sem; ap(E, *[['pessoa', eu, 'atributos.' + x, 'poe', 95] for x in ('Carisma', 'Astúcia')]); sair(E, 'posto'); s = cmd(E, 'faz', 'posto', como)
            if Z._t(E, eu).get('aberta'): return E, eu, s
        raise AssertionError(como)
    como_ = '`masmorra.py descer ruinas_da_garca boca=c`'; mortos = ('senha', 'verdade', 'enganar', 'pedir', 'render')
    E, eu, s = abre('pedir'); m = cmd(E, 'faz', 'posto'); r = cmd(E, 'faz', 'posto', 'render', E['_F'][0]); volta(E); E2 = E; f = q(masmorra.descer, E2, eu, 'ruinas_da_garca', boca='c'); a = sair(E2, 'posto')
    w = [como_ in s and 'só nesta ida' in s, not any(x in m for x in mortos), r.startswith('SAIU A porta já está aberta'), str(f).startswith('SAIU'), 'verdade' in a and not Z._t(E2, eu).get('aberta')]
    E, eu, s = abre('pedir'); d = txt(q(masmorra.descer, E, eu, 'ruinas_da_garca', boca='c')); w += [(estado.descida(E, eu) or {}).get('boca') == 'c', not E['gente'][eu]['marca'].get('caca') and not Z._t(E, eu), not estado.valida(E)]
    E, eu, s = abre('enganar'); w += [como_ in s and 'só nesta ida' not in s]; volta(E); a = sair(E, 'posto'); w += [como_ in a and not any(x in a.split('Dá para:')[-1] for x in mortos)]; volta(E); d = txt(q(masmorra.descer, E, eu, 'ruinas_da_garca', boca='c')); w += [(estado.descida(E, eu) or {}).get('boca') == 'c']
    diz('A15 o Posto: o `pedir` vale só naquela ida; aberta, a tela diz por onde se passa, e os atos mortos saem', all(w), (w, d[:200]))
    # quem o lugar pede aceita ir até ele, e só até ele (o contrato de verdade)
    E = aberto(); eu = estado.eu(E); aqui = E['gente'][eu]['lugar']; l = Z.lid(E, 'campo'); vai(E, Z._povoados(E, l)[0]); aqui = E['gente'][eu]['lugar']
    k = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != eu and k not in E['_F'] and (p.get('idade') or 0) >= 18 and contrato.mao(p) < 2 and not p.get('rival') and not estado.fora(E, k))
    ap(E, ['pessoa', k, 'lugar', 'poe', aqui], ['pessoa', k, 'papel', 'poe', 'escriba'], ['pessoa', eu, 'moedas', 'soma', 500]); E2 = cru(); q(V.entra, E2, frentes=('terras',))
    longe_ = str(q(CONFERE, E, eu, [k], 4, onde='pinhal_do_ferro')); perto = str(q(CONFERE, E, eu, [k], 4, onde=l))
    diz('A15 antes da prata: aonde ele não vai, nenhum preço; aonde vai, o preço com o limite', 'a mais lado nenhum' in longe_ and 'de prata' not in longe_ and 'de prata por dia' in perto and 'é só para' in perto, (longe_, perto))
    m0 = E['gente'][eu]['moedas']; s0 = txt(q(contrato.contrata, E, eu, k, 4))
    diz('A15 o contrato só para um lugar se mostra antes: a primeira chamada não paga nem assina', 'só para' in s0 and E['gente'][eu]['moedas'] == m0 and not contrato.contrato(E, k), s0)
    s = txt(q(contrato.contrata, E, eu, k, 4)); c = contrato.contrato(E, k) or {}; contrato.confere = CONFERE
    try:
        fora = q(CONFERE, E, eu, [k], 4, onde='pinhal_do_ferro'); dentro = q(CONFERE, E, eu, [k], 4, onde=l); v = txt(q(caca.sair, E, eu, l, blocos='1', com=[k], devagar=True, preparo='a', recanto='campo' if Z.recanto('campo') else None))
    finally: contrato.confere = lambda *a, **k: None
    ap(E, ['pessoa', k, 'marca.contrato', 'poe', None])
    diz('A15 quem tem o papel que o lugar pede aceita ir a ele pelo contrato, e só a ele', l in c.get('so', ()) and 'O contrato é só para' in s and dentro is None and 'a mais lado nenhum' in str(fora) and not v.startswith('SAIU') and contrato._nao_serve(E, eu, k) and contrato._nao_serve(E, eu, k, False) and contrato.so_ali(E, eu, k), (s[-160:], fora, dentro, v[:160]))
    sem = contrato.so_ali(E2, estado.eu(E2), next(iter(E2['gente']))); ap(E, ['pessoa', k, 'papel', 'poe', 'criança'])
    diz('A15 sem ler a página, e criança, ninguém entra por esta porta', not sem and not contrato.so_ali(E, eu, k), sem)
    mid = 'mina_da_nevoa'; ap(E, ['pessoa', k, 'papel', 'poe', 'ferreiro'], ['pessoa', eu, 'marca.desceu', 'poe', [mid]])
    diz('A15 o olho que uma masmorra já vista pede também entra', mid in contrato.so_ali(E, eu, k), contrato.so_ali(E, eu, k))
    # textos
    E = aberto(); eu = estado.eu(E); relogio(E, 2); sair(E, 'colo', '', E['_F']); poe(E, fora={E['_F'][0]: ['enterrado', 0]}, aviso=1, viu=1); cava = Z._cava; Z._cava = lambda C: None; s = volta(E); Z._cava = cava
    diz('A15 com prazo nenhum, a saída diz que ele morre', 'deixa ali agora o deixa morto' in s and '0 dias' not in s, s)
    E = aberto(); eu = estado.eu(E); ap(E, ['pessoa', eu, 'marca.terra_fica', 'poe', dict(nome=E['relogio']['dia'] + 5)]); s = cmd(E, 'faz', 'boca', 'buscar'); a = sair(E, 'mata', '', []); poe(E, div=-20); t = cmd(E, 'faz', 'mata', 'atalho'); b = sair(aberto(), 'terceiro')
    diz('A15 as frases: o ponto na recusa, sem dois-pontos em dobro, a mata pelo nome, o crime do Sino na chegada', '`. Nada mudou.' in s and 'de graça: o que' not in a and 'nada sai de graça, e o que' in a and '_' not in t and 'o primeiro golpe já é crime' in b, (s, t, a[:300], b[:300]))


def A16():
    """a chance dita é de ato que se pode fazer agora"""
    E = aberto(); eu = estado.eu(E); l = Z.lid(E, 'campo'); vai(E, l); ap(E, ['pessoa', eu, 'marca.terra', 'poe', dict(k='campo', lid=l, conta=0, folga=0, blocos=0, preparo='', com=[], limpa=1, fora={}, perg=1)])
    a = Z.chances(E, eu); poe(E, fora={eu: ['preso', 0]}); b = Z.chances(E, eu); poe(E, fora={}, luta='todos'); c = Z.chances(E, eu)
    diz('A16 preso fora, ou com a luta do lugar aberta, a tela não dá chance de ato recusado; e diz que o bloco pode baixá-la', 'Mentir o empate' in a and 'pode baixar' in a and 'Mentir' not in b and c == '', (a, b, c))


if __name__ == '__main__':
    quais = sys.argv[1:] or ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8', 'A9', 'A10', 'A11', 'A12', 'A13', 'A14', 'A15', 'A16']
    for n in quais:
        t = time.time(); c = time.process_time(); _R.seed(713)
        if n == quais[0] != 'A12' in quais: _J12.append(_a12()); next(_J12[0]); _R.seed(713)
        globals()[n](); print(f'       {n}: {time.time() - t:.1f} s ({time.process_time() - c:.1f} de processador)', flush=True)
    ruim = [k for k, v in RES.items() if not v]; print(f"\n{len(RES) - len(ruim)} de {len(RES)} · {time.time() - T0:.0f} s ({time.process_time():.0f} s de processador)"); sys.exit(1 if ruim else 0)
