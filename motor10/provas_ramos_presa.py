#!/usr/bin/env python3
"""provas_ramos_presa.py — a pergunta `presa` (Flecha Só, Batida), numa CÓPIA do save. O save não é tocado.
Uso: python3 provas_ramos_presa.py              (a prova, até 60 s)
     python3 provas_ramos_presa.py forca [N]    (a força e a resposta: pontos em 100, N lutas por célula, o mesmo dado dos dois lados)
     python3 provas_ramos_presa.py batida [N]   (só a Batida)
     python3 provas_ramos_presa.py leito [N]    (de Todo Leito com a resposta)
     python3 provas_ramos_presa.py valor        (a CONTA de um ano dos pares prova, chao e leito sobre os custos que o código cobra)"""
import contextlib, copy, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
FALHAS = []; T0 = time.time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


import luta, pessoas, ganchos as G, ramos, ramos_mundo as RM, ramos_presa as RP, tabelas_ramos as TR, tabelas_ramos_presa as TP
G.carrega(); G.registra_banco()


def pes(n, k=None, fundo=None, arma='espada', nv=20, cat=2, **mais):
    p = pessoas.veste(pessoas.padrao(n, nv, molde='guerreiro', **mais), arma=(arma, cat), armadura=('malha', cat))
    if k: p['ramo'] = dict(k=k, fundo=fundo, usos={}, par2=None); p['da_var'] = ['ramo']
    return p


def ganho(k, na, nb, fundo=None, N=1500, arma='espada', borda=None, casas=None, armas_a=None, bateu=False, **kw):
    """quantos pontos em 100 o lado `k`, em UM do grupo A, põe na chance de A vencer"""
    def roda(com):
        _R.seed(5); v = 0
        for i in range(N):
            a = [pes(f'a{j}', k if com and j == 0 else None, fundo, (armas_a or [arma] * na)[j]) for j in range(na)]
            S = luta.nova(a, [pes(f'b{j}') for j in range(nb)], quieto=True, var=True, **kw)
            if com and k == 'batida': RP.posta(S, 'A', *((borda, casas) if borda or casas else RP.casas_do_robo(S, 'A')))
            if com and bateu: S['L'][0]['ramo']['usos']['bateu'] = True
            luta.corre(S); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
        return 100 * v / N
    return roda(True) - roda(False)


def forca(N, so=None):
    e = 142 / N ** .5      # dois desvios da diferença de duas medidas
    print(f'  erro de ±{e:.1f}')
    for arma in () if so else ('espada', 'arco', 'lança', 'machado'):
        for na, nb in ((1, 1), (2, 2), (2, 3)):
            f, r, s = ganho('flecha_so', na, nb, N=N, arma=arma), ganho('flecha_so', na, nb, 'remate', N=N, arma=arma, surpresa='B'), ganho('flecha_so', na, nb, N=N, arma=arma, inicio='colado')
            confere(f <= 5 + e and r <= 7 + e and s <= 1 + e, f'flecha_so {arma} {na}x{nb}: Firmada {f:+.1f} · remate, com surpresa {r:+.1f} · resposta (chegar colado) {s:+.1f}')
    for armas, casas in ((['espada'] * 2, {'a1': 3}), (['espada', 'arco'], None), (['arco'] * 2, None), (['espada'] * 3, {'a1': 3, 'a2': 3}), (['espada', 'espada', 'arco'], {'a1': 3}), (['espada', 'arco', 'arco'], {'a1': 3, 'a2': 3}), (['espada', 'espada', 'arco'], {'a1': 3, 'a2': 3})):
        n = len(armas); f = [ganho('batida', n, n, N=N, armas_a=armas, casas=casas, **kw) for kw in (dict(inicio='perto'), dict(inicio='longe'), dict(inicio='perto', surpresa='B'))]
        confere(max(f) <= 5 + e, f'batida {"+".join(armas)} contra {n}: começando perto {f[0]:+.1f} · longe {f[1]:+.1f} · perto, com surpresa {f[2]:+.1f} · resposta (surpresa dele, ou Batida do outro lado): 0, ninguém muda de casa')


def leito(N):
    """de Todo Leito: a resposta é ele ter batido (usos.bateu): o inimigo já não o poupa"""
    e = 142 / N ** .5
    for na, nb in ((2, 2), (2, 3)):
        s = ganho('todo_leito', na, nb, N=N, bateu=True); confere(s <= 1 + e, f'todo_leito {na}x{nb}, com a resposta (ele já bateu): {s:+.1f} (erro ±{e:.1f})')


if sys.argv[1:2] == ['leito']: leito(int((sys.argv[2:] or [4000])[0])); sys.exit(1 if FALHAS else 0)
if sys.argv[1:2] == ['batida']: forca(int((sys.argv[2:] or [4000])[0]), so='batida'); sys.exit(1 if FALHAS else 0)
if sys.argv[1:2] == ['forca']: forca(int((sys.argv[2:] or [4000])[0])); sys.exit(1 if FALHAS else 0)

# ---------- a cópia do save ----------
_TMP = tempfile.TemporaryDirectory(prefix='provas_presa_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
import estado, ato, agora, etapa_variedade, caca, gente, corpo, mercado, tabelas_mundo as TMU, tabelas_oficio as TO, tabelas_ramos_chao as TC
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
if os.path.abspath(getattr(estado, 'PASTA', PASTA)) != os.path.abspath(PASTA): sys.exit('a prova não está na cópia: parei.')
E = calado(estado.carrega)
V_ANTES = set(estado.valida(E))
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos'))
EU = estado.eu(E); estado.grava(E); BYTES = pickle.dumps(estado.carrega())


def valor():
    """P: um ano de quem forja, nos dois lados de cada pergunta. É uma CONTA sobre os custos que o código cobra (TC, corpo, mercado), não o jogo rodado. O ano base é baixo de propósito: UMA obra Comum por dia
    (quem ganha mais vê a diferença cair). O que se supõe está escrito em cada linha."""
    lid = E['gente'][EU]['lugar']; pr = lambda b: mercado.preco(E, lid, b); er = caca.ermos(E, lid)[0]; ida = caca.longe(E, er)
    bloco = TO.preco(0) - 3 * pr('metal:0'); base = 364 * bloco; grave = TMU.FERIDA_DIAS[1]
    parado = TMU.PESADOS_SEM_REPOUSO - 1      # ferido, só sara em dia de até 1 bloco pesado: o dia de uma obra não se perde
    print(f'  ano base {base:.0f} de prata; o bloco vale {bloco:.1f}; ferida grave pede {grave} dias de repouso (com {parado} bloco pesado por dia ainda conta)')
    n = 13      # uma matéria a cada 28 dias: o dever da Própria Pele
    propria = lambda remedio: -n * (bloco + 1 * bloco) - n / TC.RISCO[False] * (pr('remédio') if remedio else grave * bloco * .25)      # o bloco, o cansaço (1 bloco de descanso) e a ferida: o remédio, ou 1/4 do trabalho enquanto sara
    alheia = -n * (bloco + TC.PAGA_PROVA) - n / TC.RISCO_OUTRO * 2 * bloco - min(30, 2 * n) / 39 * 26 * .25 * TO.preco(0)      # o bloco, a paga, a visita a quem se feriu, e o freguês que some (26 encomendas por ano; a obra vai ao balcão por 1/4 a menos)
    un = max(pr('madeira:0') if 'madeira:0' in E['lugares'][lid].get('estoque', {}) else 2, pr('erva:0'))
    estaca = 52 * TC.ESTACA_QUANTO[False] * un - 13 * (2 + 2 * ida) * bloco * .5 - 4 * (1 + 2 * ida) * bloco * .5      # o monte; a ronda e recolher 4 vezes (blocos da tarde: metade do que vale o bloco da forja)
    saidas = 13; ac = caca.acaso(E, er, EU)
    raiz = saidas * 2 * ac * 7 * bloco * .25 - 2 * (2 + 2 * ida) * bloco * .5 - saidas * un      # o encontro que não houve (uma ferida leve); a guarda 2 vezes por ano; a erva que não se tira dali
    todo = -4 * 1 * bloco; contado = -4 * 1 * bloco * .5      # 4 chamados de 1 bloco · 4 doentes por ano: trabalha-se no mesmo lugar; meio bloco de trato a cada um
    for par, a, b, x, y in (('prova (com remédio na carga)', 'Própria Pele', 'Pele Alheia', propria(True), alheia), ('prova (sem remédio)', 'Própria Pele', 'Pele Alheia', propria(False), alheia), ('chao', 'Estaca', 'Raiz', estaca, raiz), ('leito', 'de Todo Leito', 'Leito Contado', todo, contado)):
        d = 100 * abs(x - y) / base; confere(d < 15, f'{par}: {a} {x:+.0f}, {b} {y:+.0f} de prata no ano · diferença {d:.1f}% do ano')


if sys.argv[1:2] == ['valor']: valor(); sys.exit(1 if FALHAS else 0)


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def limpo(): E = pickle.loads(BYTES); estado.da_etapa_registra(E); estado.grava(E); return E
def le(): return calado(estado.carrega)
def descansa(E):
    z = [['pessoa', EU, k, 'soma', -v] for k, v in E['gente'][EU]['corpo'].items() if k in ('fome', 'sede', 'sono', 'cansaco', 'frio') and v > 0]
    if z: ap(E, *z); estado.grava(E)


def roda(fn, *c):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): r = fn(*c)
        return True, (b.getvalue() + (r if isinstance(r, str) else (r or {}).get('texto', '') if isinstance(r, dict) else '')).strip()
    except SystemExit as e: return False, str(e.code)
def cmd(*c): return roda(ramos.comando, list(c))
def diz(ok, esperado, *c):
    r, t = cmd(*c); bom = r == ok and esperado in t
    confere(bom, f"{' '.join(c)} → {'faz' if ok else 'recusa'}" + ('' if bom else f': {t[:220]}')); return t


_TOMA = {}
def toma(lado, degrau=1, fundo=None):
    ch = (lado, degrau, fundo)
    if ch not in _TOMA:
        E = limpo(); ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': 'monteiro', 'via': 'mestre'}])
        ap(E, ['pessoa', EU, 'classe', 'degrau', 1], ['pessoa', EU, 'marca.ramo_conta', 'poe', dict(um_golpe=1, saida_junto=3)]); estado.grava(E)
        ok, t = cmd('escolhe', lado, 'sim'); confere(ok, f'escolhe {lado} pelo comando' + ('' if ok else ': ' + t[:200]))
        if degrau == 2: E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E); diz(True, '', 'plena', fundo, 'sim')
        _TOMA[ch] = pickle.dumps(le())
    E = pickle.loads(_TOMA[ch]); estado.da_etapa_registra(E); estado.grava(E); return E


def marca(): print(f'      [{time.time() - T0:.0f} s]')
print('P1 · a lista e o dado')
confere(all(k in TR.FEITOS and k in TR.TELA for k in TP.FEITOS), 'os dois lados da pergunta entraram juntos, com tela')
def umas():
    out = []
    for i in range(40): _R.seed(100 + i); S = luta.nova([pes('a0'), pes('a1')], [pes('b0'), pes('b1')], var=True, quieto=True); calado(luta.corre, S); out.append((list(S['log']), [f['pv'] for f in S['L']]))
    return out
com = umas(); guarda = {k: list(v) for k, v in G._REG.items()}
for k in list(G._REG): G._REG[k] = [x for x in G._REG[k] if x[-1].__module__ != 'ramos_presa']
confere(com == umas(), '40 lutas sem lado nenhum: o registro e o PV iguais com e sem esta parte'); G._REG.clear(); G._REG.update(guarda)

print('P2 · Flecha Só na luta')
def duelo(fundo=None, inicio='longe', arma='espada', manda=True, **kw):
    _R.seed(3); S = luta.nova([pes('Ana', 'flecha_so', fundo, arma, controla=manda)], [pes('Bruto', nv=40)], var=True, inicio=inicio, **kw); S['mundo'] = False; return S, S['L'][0], S['L'][1]
def ordem(S, t):
    r = roda(luta.leva, S, [t]); return r
S, a, b = duelo(); ok, t = ordem(S, 'Ana: uma só cabeça'); confere(ok, f'a ordem é aceita antes da luta {t[:80]}')
confere(any('uma só' in str(o.get('ordem')) for o in G.junta('luta.opcoes', S, a)), 'a opção aparece na tela')
G.avisa('luta.abre', S); S['r'] = 1; calado(luta._turno, S, a)
confere(a['ramo'].get('olha') == ['cabeça', a['turnos_n'], False] and a['x'] == 0 and RP.parado(S, a), 'olhar gasta o turno inteiro, parado'); confere('olhando' in ' '.join(G.junta('luta.linha', S, a)), 'o quadro diz que está olhando')
b['x'] = a['x'] + 1; S['r'] = 2; pv = b['pv']; i0 = len(S['log']); calado(luta._turno, S, a); golpes = [l for l in S['log'][i0:] if 'golpeia' in l]
confere(b['pv'] < pv and len(golpes) == 1 and a['ramo']['vazio'] == a['turnos_n'] + 2, f'o golpe acerta, um só: {golpes[0].strip()[:70] if golpes else S["log"][i0:]}')
confere(luta.golpe(S, a, b, luta.arma_de(S, a), livre='resposta') is None and b['pv'] < pv, 'fecha: nem resposta, nem golpe livre, no mesmo turno')
for r_ in (3, 4): S['r'] = r_; pv = b['pv']; calado(luta._turno, S, a); confere(b['pv'] == pv, f'turno vazio {r_ - 2}: nenhum golpe')
S['r'] = 5; i0 = len(S['log']); calado(luta._turno, S, a); confere(sum('golpeia' in l for l in S['log'][i0:]) == 1, 'passados os 2, volta a golpear, uma vez por rodada')
confere(not any('já deu' in p for p in S['paradas']), 'o segundo golpe calado não para a luta a cada rodada')
S, a, b = duelo(); ordem(S, 'Ana: uma só pernas'); G.avisa('luta.abre', S); S['r'] = 1; calado(luta._turno, S, a); b['x'] = 1
G.avisa('luta.golpeou', S, b, a, b['arma'], 5, 'tronco'); confere(not a['ramo'].get('olha') and any('se perdeu' in l for l in S['log']), 'defeito provocado: tocado, o turno de olhar se perde')
S, a, b = duelo(inicio='colado'); ok, t = ordem(S, 'Ana: uma só cabeça'); confere(not ok and 'colado' in t and t.endswith('Nada mudou.'), 'resposta provocada: colado, não há como olhar')
S, a, b = duelo(tempo=['neblina']); ok, t = ordem(S, 'Ana: uma só cabeça'); confere(not ok and 'neblina' in t, 'resposta: na neblina também não')
S, a, b = duelo('remate', 'perto', surpresa='B'); ok, t = ordem(S, 'Ana: uma só cabeça'); G.avisa('luta.abre', S); S['r'] = 1; b['x'] = 1; i0 = len(S['log']); calado(luta._turno, S, a)
confere(ok and sum('golpeia' in l for l in S['log'][i0:]) == 1 and a['ramo']['vazio'] == a['turnos_n'], 'remate: surpreendido o inimigo, olha de graça e golpeia no mesmo turno, sem turno vazio')
S, a, b = duelo(manda=False); G.avisa('luta.abre', S); x = [0]
for i in range(12): S, a, b = duelo(manda=False, inicio='longe'); _R.seed(i); calado(luta.corre, S); x[0] += any('olhando' in l for l in S['log'])
confere(x[0] > 0, f'o mundo usa: quem não é comandado olha sozinho ({x[0]} de 12 lutas)')
S, a, b = duelo(); G.avisa('luta.abre', S); a['ramo']['olha'] = ['cabeça', 0, False]; outro = pes('z'); r = G.primeiro('luta.alvo', S, b, [(a, 0)]); confere(r and r[0] is a, 'quem pensa vai em quem está olhando')
import chefes as H
K0 = next(k for k, v in H.C.DEIXA.items() if any(x[0] == 'olho' for x in v[0])); E = toma('flecha_so')
ap(E, ['mundo', 'oculto', 'feras/ult', 'poe', {'X': dict(jeito='corte', chefe=K0, partes={}), 'Y': dict(jeito='misto', partes={})}])
RP._depois(E, dict(mundo=True, L=[dict(nome='X', lado='B', estado='morto', chefe_k=K0, ramo_so='cabeça'), dict(nome='Y', lado='B', estado='morto', ramo_so='tronco')])); u = E['mundo']['oculto']['feras/ult']
confere(u['X']['partes'].get('olho') == 1 and u['Y']['partes'] == {'couro': 1}, 'despojo: a parte olhada do chefe não se estraga, e o bicho comum dá a unidade a mais')
marca()

print('P3 · a caça de verdade: a presa ferida, a batida, a saída')
E = le(); AQUI_ = E['gente'][EU]['lugar']; ERMO = caca.ermos(E, AQUI_)[0]
def junta(E):
    """um companheiro adulto, são, que nunca caçou, no mesmo lugar"""
    q = next(k for k, g in sorted(E['gente'].items()) if k != EU and g['estado'] == 'vivo' and g['lugar'] == AQUI_ and (g.get('idade') or 25) >= 20 and not g.get('feridas') and RP._nunca(E, k) and not g.get('rival'))
    return q
def sai(E, com=(), esp='lobo', viu='caçador', n=3):
    """a saída aberta, com o bicho à frente (o que a procura acharia), pela porta do caca._encontro"""
    if E['lugares'][ERMO]['bichos'].get(esp, 0) < n: ap(E, ['lugar', ERMO, f'teto.{esp}', 'poe', 12], ['lugar', ERMO, f'bichos.{esp}', 'poe', n + 3])
    s = dict(ermo=ERMO, casa=AQUI_, quer='caça', alvo=esp, restam=3, com=list(com), dia=E['relogio']['dia'], desde=estado.agora(E), fase='procura', encontro=None, luta=None, lutas=0, parou=None, sangue=None)
    ap(E, ['pessoa', EU, 'marca.caca', 'poe', s], *[['pessoa', c, 'marca.caca', 'poe', dict(de=EU, ermo=ERMO)] for c in com]); estado.grava(E); E = le()
    ok, t = roda(caca._encontro, E, EU, dict(especie=esp, n=n, viu=viu, margem=0), []); estado.grava(E)
    if not ok: confere(False, f'o encontro não abriu: {t[:200]}')
    return le(), t


E = toma('batida'); q = junta(E); nq = E['gente'][q]['nome'].split()[0]; junta2 = next(k for k, g in sorted(E['gente'].items()) if k not in (EU, q) and g['estado'] == 'vivo' and g['lugar'] == AQUI_)
diz(False, 'só se escolhe com o bicho rastreado', 'batida', 'longe'); diz(False, 'quantas casas', 'batida', f'{q}=muito'); diz(False, 'à frente', 'batida', f'{q}=9'); diz(False, 'casas à frente', 'batida', f'{q}=-1'); diz(False, 'não sei quem é', 'batida', 'zzz=1')
ok, t = roda(caca._abre, le(), EU, 'caça', ERMO, 'pantera', None); confere(not ok and 'não sai sozinho' in t, f'fecha: sozinho não procura bicho de grau C: {t[:70]}')
E, t = sai(toma('batida')); confere(E['gente'][EU]['marca']['caca']['encontro']['viu'] == 'bicho' and 'não chega calado' in t, 'fecha: sozinho, o bicho rastreado o vê antes, e a tela diz'); diz(False, 'achou você', 'batida', 'longe')
import unica_oficio; confere(unica_oficio.surpresa(E, EU, 'B') is None, 'fecha: nem na estrada nem lá embaixo, sozinho, pega de surpresa')
E, t = sai(toma('batida', 2, 'remate'), [q]); confere(E['gente'][EU]['marca']['caca']['encontro']['viu'] == 'caçador', 'com companhia, chega calado')
diz(True, 'Batida armada', 'batida', 'perto', f'{q}=3'); diz(False, 'que ermo vizinho', 'batida', 'toca', 'nenhum'); diz(True, 'Armada', 'batida')
b_ = E = le(); D2 = next((v for v in RP._ermos_perto(E, ERMO) if v != ERMO), None)
if not D2:      # na cópia não há segundo ermo ao pé: põe-se um
    D2 = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' and k != ERMO); E['lugares'][AQUI_]['vizinhos'] = E['lugares'][AQUI_]['vizinhos'] + [D2]; E['lugares'][D2]['vizinhos'] = (E['lugares'][D2].get('vizinhos') or []) + [AQUI_]; estado.grava(E)
diz(True, 'vai para', 'batida', 'toca', D2); E = le()
E['mundo'].setdefault('frentes', {})['f98'] = dict(nome='a horda da prova', molde='horda', tipo='ameaça', forca=1, dono='covil:' + ERMO, cat=1, ult=None, passo=1, onde=AQUI_, ermo=ERMO, especie='lobo', alvo='lobo', fim=None, desde=1, passos=[f'passo {i}: a' for i in range(6)], publico='x', meta='m', barra=None)
ap(E, ['lugar', D2, 'teto.lobo', 'poe', 20], ['lugar', D2, 'bichos.lobo', 'poe', 2]); estado.grava(E); E = le(); ok, t = roda(caca.atacar, E, EU, 'perto'); confere(ok, 'a luta abre pelo caca.py' + ('' if ok else ': ' + t[:200])); estado.grava(E); E = le()
def a_luta(E): return json.load(open(caca._arq(E['gente'][EU]['marca']['caca']), encoding='utf-8'))
S = a_luta(E); cq = next(f for f in S['L'] if f.get('id') == q); eu_ = next(f for f in S['L'] if f.get('id') == EU); mB = min(f['x'] for f in S['L'] if f['lado'] == 'B')
confere(cq['x'] == mB - 2 and mB - eu_['x'] == 3 and any('a batida' in l for l in S['log']), f'abre: {nq} foi para a casa {cq["x"]}, e o bicho entra perto ({mB})')
txt = '\n'.join(agora.linhas(S)); confere(bool(txt) and 'None' not in txt, 'a tela da luta abre inteira')
for f in S['L']:
    if f['lado'] == 'B': f.update(estado='fugiu', pv=5, feridas=[['pernas', False]])
S['fim'] = 'A'; S['r'] = 2; luta.salva(S, caca._arq(E['gente'][EU]['marca']['caca'])); ramos.ap_s.n = 0; ok, t = roda(caca.segue, E, EU); estado.grava(E); E = le()
confere(ok and 'como você quis' in t, 'remate: quem fugiu mudou de ermo' + ('' if ok and 'como você quis' in t else ': ' + t[:900])); f98 = E['mundo']['frentes']['f98']
confere(E['lugares'][D2]['bichos'].get('lobo') == 5 and f98['ermo'] == D2, f'na contagem ({E["lugares"][D2]["bichos"].get("lobo")}), e a horda foi atrás (agora em {f98["onde"]})')
confere(ramos.ap_s.n == 0, f'nenhum evento recusado ({ramos.ap_s.n} {getattr(ramos.ap_s, "ultimo", "")})')
B3 = pickle.dumps(E); s = dict(E['gente'][EU]['marca']['caca'], fase='procura', encontro=None); ap(E, ['pessoa', EU, 'marca.caca', 'poe', s]); estado.grava(E); ok, t = roda(caca._encontro, E, EU, dict(especie='lobo', n=1, viu='caçador', margem=0), [])
confere('se ouviu' in t and E['gente'][EU]['marca']['caca']['encontro']['viu'] == 'bicho', 'defeito provocado: no resto do dia, o bicho ouviu e está à espera')
ap(E, ['pessoa', EU, 'marca.caca', 'poe', s]); E['relogio']['dia'] += 1; roda(caca._encontro, E, EU, dict(especie='lobo', n=1, viu='caçador', margem=0), []); confere(E['gente'][EU]['marca']['caca']['encontro']['viu'] == 'caçador', 'e no dia seguinte já não')
# o dever: levar quem nunca caçou e voltar
E = toma('batida'); ap(E, *gente.lembra(E, q, EU, 'da prova', 3, ajudou=True)); estado.grava(E); RP._vira(E); mo = E['mundo']['oculto'].get(f'ramos/motivo/{EU}/batida'); confere(bool(mo) and 'nunca caçou' in mo[2], f'o dever tem motivo de verdade: {mo and mo[2]}')
m = copy.deepcopy(E['gente'][EU]['marca']['ramo']); m.update(dev=dict(lado='batida', abre=1, vence=10 ** 6, xid=None, adiou=False, aceitou=False, alvo=None, onde=None, quem=mo[1] if mo else None)); ap(E, ['pessoa', EU, 'marca.ramo', 'poe', m]); estado.grava(E); diz(False, 'com=PESSOA', 'cumpre')
s = dict(ermo=ERMO, casa=AQUI_, quer='caça', alvo=None, restam=1, com=[q], dia=E['relogio']['dia'], desde=estado.agora(E), fase='procura', encontro=None, luta=None, lutas=0, parou=None, sangue=None); ap(E, ['pessoa', EU, 'marca.caca', 'poe', s], ['pessoa', q, 'marca.caca', 'poe', dict(de=EU, ermo=ERMO)]); estado.grava(E); c0 = (E['gente'][EU]['marca'].get('ramo_conta') or {}).get('saida_junto', 0)
E = le(); descansa(E); ok, t = roda(caca.volta, E, EU); estado.grava(E); E = le()
confere(ok and E['gente'][EU]['marca']['ramo']['dev'] is None and q in E['mundo']['oculto']['ramos/cacou'] and E['gente'][EU]['marca']['ramo_conta']['saida_junto'] == c0 + 1, 'voltou com quem nunca caçou: o dever cumprido, e a saída em companhia contada' + ('' if ok else ': ' + t[:200])); confere(not RP._nunca(E, q), 'a mesma pessoa não serve outra vez')
# a surpresa na luta montada à mão, as duas Batidas, a Batida do mundo
def mao(E, com, B, **k): json.dump(dict(dict(inicio='perto', A=[{'id': EU}] + [{'id': c} for c in com], B=B), **k), open(_TMP.name + '/c.json', 'w')); ok, t = roda(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); return json.load(open(_TMP.name + '/l.json', encoding='utf-8')) if ok else confere(False, t[:200])
BR = [dict(nome=f'Bruto{i}', nivel=20, veste=dict(arma=['espada', 'Comum'])) for i in range(2)]
S = mao(toma('batida'), [], BR, surpresa='B'); confere(S['surpresa'] is None, 'sozinho, a luta montada à mão também perde a surpresa')
E = toma('batida'); diz(True, 'Batida armada', 'batida', f'{q}=2'); S = mao(le(), [q], BR); confere([f['x'] for f in S['L'][:2]] == [0, 1], f'sem caça: a próxima luta do dia põe {nq} à frente, a 2 do inimigo')
E = toma('batida'); diz(True, 'Batida armada', 'batida', f'{q}=2'); S = mao(le(), [q], BR, surpresa='A'); confere([f['x'] for f in S['L'][:2]] == [0, 0], 'resposta: apanhado de surpresa, a batida não vale')
t0 = ramos._tem; ramos._tem = lambda f, k: k == 'batida' and f['nome'] == 'Bruto0' or t0(f, k); E = toma('batida'); cmd('batida', f'{q}=2'); S = mao(le(), [q], BR); confere([f['x'] for f in S['L'][:2]] == [0, 0], 'resposta: Batida do outro lado, ninguém muda de casa')
S = mao(toma('flecha_so'), [q], BR); confere([f['x'] for f in S['L'][2:]] == [3, 2], f'o mundo usa: a Batida do inimigo adianta os dele {[f["x"] for f in S["L"][2:]]}'); ramos._tem = t0
# a presa que fugiu ferida, pelo caca.py
E, t = sai(toma('flecha_so'), [], 'lobo', n=1); ok, t = roda(caca.atacar, E, EU, 'longe'); estado.grava(E); E = le(); confere(ok, 'Flecha Só: a luta da caça abre' + ('' if ok else t[:200])); S = a_luta(E); S['L'][1].update(estado='fugiu', pv=3, feridas=[['pernas', False]]); S['fim'] = 'A'; S['r'] = 2; luta.salva(S, caca._arq(E['gente'][EU]['marca']['caca'])); roda(caca.segue, E, EU); estado.grava(E); E = le(); mo = E['mundo']['oculto'].get(f'ramos/motivo/{EU}/flecha_so'); confere(bool(mo), f'a presa que fugiu ferida abre motivo: {mo and mo[2]}')
if mo:
    m = copy.deepcopy(E['gente'][EU]['marca']['ramo']); m['ult'] = -99; m['prox']['flecha_so'] = E['relogio']['dia']; ap(E, ['pessoa', EU, 'marca.ramo', 'poe', m], ['pessoa', EU, 'marca.caca', 'poe', None]); RM.vira(E); E['relogio']['dia'] += 1; RM.vira(E); dv = E['gente'][EU]['marca']['ramo'].get('dev'); confere(bool(dv) and dv['lado'] == 'flecha_so', f'o dever vem ({dv and dv["vence"] - E["relogio"]["dia"]} dias)'); estado.grava(E)
    if dv: diz(False, 'achar outra vez', 'cumpre'); ap(E, ['pessoa', EU, 'marca.caca', 'poe', dict(s, ermo=ERMO, com=[], fase='procura', encontro=None)]); ok, t = roda(caca._encontro, E, EU, dict(especie='lobo', n=1, viu='caçador', margem=0), []); confere('está cumprido' in t and E['gente'][EU]['marca']['ramo']['dev'] is None, 'achou-a outra vez: o dever cumprido')
def valida(E, q): v = [x for x in estado.valida(E) if x not in V_ANTES]; confere(not v, f'estado.valida sem nada novo depois de {q}' + (f': {v[:2]}' if v else ''))
valida(le(), 'as cadeias'); marca()

print('P4 · a matriz e os sorteios')
def bate(c):
    try: ok, t = cmd(*c)
    except Exception as e: import traceback; return c, f'{type(e).__name__}: {e} @ {traceback.extract_tb(e.__traceback__)[-1]}'
    return None if ok or t.rstrip().endswith('Nada mudou.') else (c, t[:100])
LINHAS = [('batida',), ('batida', 'longe'), ('batida', 'perto', f'{q}=1'), ('batida', f'{q}=2'), ('batida', 'toca', ERMO), ('cumpre',), ('dever',), ('ver',)]
import regiao
LONGE = next(k for k, d in regiao.saltos(E, AQUI_, False).items() if d >= 3)
SIT = dict(casa=None, longe=['lugar', LONGE], estrada=['marca.viagem', {'para': LONGE, 'sai': AQUI_, 'com': [], 'chega': 10 ** 6, 'por': 'estrada'}], masmorra=['marca.masmorra', {'sala': 'cripta_dos_miraves_2'}], preso=['marca.preso', {'ate': 10 ** 6}], luta=0, morto=['estado', 'morto'])
for lado in TP.FEITOS:
    ruins = []
    for nome, x in SIT.items():
        E = toma(lado, 2, 'remate')
        if x == 0: json.dump(dict(inicio='perto', A=[{'id': EU}], B=[dict(nome='Rato', nivel=10)]), open(_TMP.name + '/c.json', 'w')); calado(ato.luta_nova, E, _TMP.name + '/c.json', os.path.join(PASTA, 'luta.json'))
        elif x: (E['gente'][EU]['marca'].__setitem__(x[0][6:], x[1]) if x[0].startswith('marca.') else E['gente'][EU].__setitem__(*x)); estado.grava(E)
        ruins += [(nome, y) for y in map(bate, LINHAS) if y]
        for f in os.listdir(PASTA):
            if f.startswith('luta') and f.endswith('.json'): os.remove(os.path.join(PASTA, f))
    confere(not ruins, f'matriz {lado}: {len(LINHAS)} comandos x {len(SIT)} situações' + (f': {ruins[:3]}' if ruins else ''))
ARGS = ['', 'longe', 'perto', 'toca', 'sim', ERMO, LONGE, EU, q, f'{q}=1', f'{q}=-1', f'{q}=-9', f'{q}=', '=3', '=', 'eu=2', f'{nq}=4', 'xyz=1', 'x==1', 'remate']
for lado in TP.FEITOS:
    toma(lado, 2, 'remate'); ruins = [x for x in (bate([_R.choice(['batida', 'batida', 'batida', 'cumpre', 'dever', 'ver'])] + [a for a in (_R.choice(ARGS) for _ in range(_R.randrange(4))) if a]) for _ in range(100)) if x]
    confere(not ruins, f'100 sorteados com {lado}' + (f': {ruins[:3]}' if ruins else ''))
OR = ['uma só cabeça', 'uma so patas de trás', 'uma só', 'uma só nariz', 'atacar', 'recuar', 'fôlego']; ruins = []
for i in range(40):
    S, a, b = duelo('remate' if i % 2 else None, _R.choice(['longe', 'perto', 'colado']), _R.choice(['espada', 'arco', 'besta']), surpresa=_R.choice([None, 'B']))
    for _ in range(25):
        if S['fim']: break
        try:
            ordem(S, 'Ana: ' + _R.choice(OR)); calado(luta.corre, S, interativo=True); json.dumps(S, ensure_ascii=False); agora.linhas(S)
        except Exception as e: ruins.append(f'{type(e).__name__}: {e}'); break
confere(not ruins, '40 lutas com ordens sorteadas, a tela lida a cada parada' + (f': {ruins[:3]}' if ruins else '')); valida(le(), 'os sorteios'); marca()

print('P5 · 40 dias')
for nome, pobre, lado in (('como é', False, 'batida'), ('sem prata e sem metal', True, 'flecha_so')):
    E = toma(lado)
    if pobre: ap(E, ['pessoa', EU, 'moedas', 'soma', -E['gente'][EU]['moedas']], *[['pessoa', EU, 'carga.' + k, 'soma', -v] for k, v in E['gente'][EU]['carga'].items() if k.startswith('metal') and v])
    ramos.ap_s.n = 0; d0 = E['relogio']['dia']
    for d in range(40):
        descansa(E); r = calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
        if isinstance(r, str): confere(False, f'o dia parou: {r[:120]}'); break
    estado.grava(E); confere(ramos.ap_s.n == 0 and E['relogio']['dia'] - d0 >= 40 and not str(calado(ramos.mesa, E)).startswith('SAIU'), f'{nome}, {lado}: {E["relogio"]["dia"] - d0} dias, {ramos.ap_s.n} eventos recusados {getattr(ramos.ap_s, "ultimo", "")[:80]}'); valida(E, 'os dias')

print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s')
for f in FALHAS: print('  -', f)
sys.exit(1 if FALHAS else 0)
