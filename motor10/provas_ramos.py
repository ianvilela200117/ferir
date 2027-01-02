#!/usr/bin/env python3
"""provas_ramos.py — a área 10 (os lados da classe), parte 1: listas, dado intacto, cada promessa de tela, a luta pela porta de verdade, e uma CÓPIA do save.
O save não é tocado: a cópia vai para uma pasta temporária.
Uso: python3 provas_ramos.py                 (a prova curta)
     python3 provas_ramos.py longo           (a curta com as contagens inteiras)
     python3 provas_ramos.py solto [lado,lado]   (o solto, lado a lado; também vai na curta)
     python3 provas_ramos.py caminhos [lado,lado]  (os 37 feitos andados por quem ainda não é do lado, sem contador posto à mão; ~4 min)
     python3 provas_ramos.py cadeia [lado,lado]  (o dever de cada lado nascido do mundo e cumprido pelo comando; ~6 min)
     python3 provas_ramos.py forca [N]       (o ganho de cada lado de luta, N lutas por célula; ~10 min)
     python3 provas_ramos.py agua [N]        (a segunda voz na arma e na veste, por categoria; ~20 min)"""
import contextlib, copy, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
FALHAS = []; T0 = time.time(); LONGO = sys.argv[1:2] == ['longo']      # o longo: 150 lutas do Ferro e 40 dias; a curta faz 30 e 16, e o ferro entregue fica com ele e com a cadeia


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


import luta, pessoas, ganchos as G, ramos, tabelas_ramos as TR
G.carrega(); G.registra_banco()


# ---------- os lutadores de prova ----------
def pes(n, k=None, fundo=None, arma='espada', alvo=None, nv=20, cat=2, ess=None, onde='arma', couro='malha', voz=1):
    p = pessoas.veste(pessoas.padrao(n, nv, molde='guerreiro'), arma=(arma, cat), armadura=(couro, cat))
    if ess:
        for it in ([p['equip']['arma']] if onde == 'arma' else p['equip']['armaduras']): it.update(segunda=ess, segunda_n=voz, tempera=ess)
    if k:
        p['ramo'] = dict(k=k, fundo=fundo, usos={}, par2=None)
        if alvo: p['ramo']['alvo'] = alvo
        p['da_var'] = ['ramo']
    return p


def ganho(k, na, nb, fundo=None, N=1500, arma='espada', armab='espada', nv=20, couro='malha'):
    """quantos pontos em 100 o lado `k`, em UM do grupo A, põe na chance de A vencer (na contra nb)"""
    def lado(pre, n, kk, w): return [pes(f'{pre}{i}', kk if i == 0 else None, fundo if i == 0 else None, arma=w, nv=nv, couro=couro, alvo=(f'{pre}1' if kk == 'de_um' else None)) for i in range(n)]
    _R.seed(5); base = luta.duelos(lambda: lado('a', na, None, arma), lambda: lado('b', nb, None, armab), N, var=True)[0]
    _R.seed(5); com = luta.duelos(lambda: lado('a', na, k, arma), lambda: lado('b', nb, None, armab), N, var=True)[0]
    return com - base


def forca(N):
    print(f'P1.4 · ganho de cada lado de luta (Firmada ≤5, remate ≤7), {N} lutas por célula (erro ±{int(100 / N ** .5) + 1})')
    so = sys.argv[3].split(',') if len(sys.argv) > 3 else None      # `forca 2000 praca`: só um lado
    for k in [x for x in ('praca', 'ferro_partido', 'porta', 'bainha', 'de_um', 'arraial') if not so or x in so]:
        for na, nb in ((1, 1), (2, 2), (2, 3)):
            if k in ('de_um', 'arraial') and na == 1: continue
            f, r = ganho(k, na, nb, N=N), ganho(k, na, nb, 'remate', N=N)
            confere(f <= 5 + 100 / N ** .5 and r <= 7 + 100 / N ** .5, f'{k} {na}x{nb}: Firmada {f:+} · remate {r:+}')
    print('  em grade: níveis 20, 60 e 150 com couro, malha e placa, 1x1 e 2x2')
    for k in [x for x in ('praca', 'ferro_partido', 'porta', 'bainha') if not so or x in so]:
        for nv in (20, 60, 150):
            for couro in ('couro', 'malha', 'placa'):
                for n in (1, 2):
                    f, r = ganho(k, n, n, N=N, nv=nv, couro=couro), ganho(k, n, n, 'remate', N=N, nv=nv, couro=couro)
                    confere(f <= 5 + 100 / N ** .5 and r <= 7 + 100 / N ** .5, f'{k} nível {nv} {couro} {n}x{n}: Firmada {f:+} · remate {r:+}')
    print('  com a resposta em campo (pede <1):')
    confere(ganho('porta', 2, 2, N=N, armab='arco') < 2, f"porta contra arco 2x2: {ganho('porta', 2, 2, N=N, armab='arco'):+}")


def agua(N):
    import essencias as ES, tabelas_ramos as TR_, ramos_oficio
    print(f'P1.3 · a segunda voz: ganho da peça com a voz contra a mesma sem, por categoria (teto 3 · 5 · 9), {N} lutas')
    so = sys.argv[3] if len(sys.argv) > 3 else None      # `agua 600 arma3:100`: uma casa só
    for onde in ('arma', 'veste'):
        for cat, teto, nv in ((1, 3, 18), (1, 3, 40), (2, 5, 28), (2, 5, 60), (3, 9, 40), (3, 9, 100)):
            if so and so != f'{onde}{cat}:{nv}': continue
            def w(ess, n=1):
                _R.seed(7); return luta.duelos(lambda: [pes('a', nv=nv, cat=cat, ess=ess, onde=onde, voz=n)], lambda: [pes('b', nv=nv, cat=cat)], N, var=True)[0]
            base = w(None); G_ = {(e, n): w(e, n) - base - max(0, TR_.IGUAL_A_MATERIA.get((e, cat), 0) - teto) * (onde == 'arma') for e in sorted(set(ES.T.OPOSTA)) for n in ((1, 2) if onde == 'arma' and cat == 3 else (1,)) if (onde, cat, None, e, n) not in TR_.NAO_CABE}
            tres = sorted(G_.items(), key=lambda x: -x[1])[:3]
            confere(tres[0][1] <= teto + 100 / N ** .5, f'{onde} categoria {cat + 1} nível {nv}: as três maiores {tres} (teto {teto})')


if len(sys.argv) > 1 and sys.argv[1] in ('forca', 'agua'):
    (forca if sys.argv[1] == 'forca' else agua)(int(sys.argv[2]) if len(sys.argv) > 2 else (1500 if sys.argv[1] == 'forca' else 600))
    print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s'); sys.exit(1 if FALHAS else 0)


# ---------- P1.0 listas ----------
print('P1.0 · as listas')
nuc = [c for v in TR.NUCLEO_PAR.values() for c in v] if all(isinstance(v, (list, tuple, set)) for v in TR.NUCLEO_PAR.values()) else list(TR.NUCLEO_PAR)
confere(len(TR.LADOS) == 37 and len(TR.PARES) == 20 and len(nuc) == 46 and len(set(nuc)) == 46, f'37 lados ({len(TR.LADOS)}), 20 perguntas ({len(TR.PARES)}), 46 classes uma vez ({len(set(nuc))})')
import ramos as _r, re as _re
confere(not [c for c in _r._todos() if (c in _r.SO_MESTRE) == bool(_re.search(r'\b%s\b' % c, _r.__doc__))] and len(_r.__doc__.encode()) <= 2500, 'a ajuda cita todos os comandos do jogador (os do Mestre, não) e cabe em 2500 bytes')
confere(len(TR.AGUAS) == 8 and len({v[3] for v in TR.AGUAS.values()}) == 8, f'8 águas de 8 essências ({len(TR.AGUAS)}); a nona (chuva de trovão) saiu: o motor não tem esse tempo')
confere(all(k in TR.TELA and k in TR.LADOS for k in TR.FEITOS) and all(x in TR.FEITOS for p in TR.PARES_FEITOS for x in TR.PARES[p][1:3]), f'{len(TR.FEITOS)} lados feitos, cada um com tela; só as perguntas com os dois lados feitos se oferecem')


# ---------- P1.1 dado intacto ----------
def umas_lutas():
    out = []; _R.seed(3)
    for i in range(60):
        S = luta.nova([pes('a0'), pes('a1')], [pes('b0'), pes('b1', arma='arco')], var=True, quieto=False)
        calado(luta.corre, S); out.append((list(S['log']), [f['pv'] for f in S['L']]))
    return out


print('P1.1 · sem lado, o dado é o de sempre')
com = umas_lutas(); guarda = {k: list(v) for k, v in G._REG.items()}
for k in list(G._REG): G._REG[k] = [x for x in G._REG[k] if x[-1].__module__ not in ('ramos', 'ramos_mundo')]
sem = umas_lutas(); G._REG.clear(); G._REG.update(guarda)
confere(com == sem, '60 lutas var sem nenhum lado: log e PV iguais com e sem os ganchos da área')


# ---------- a cópia do save ----------
_TMP = tempfile.TemporaryDirectory(prefix='provas_ramos_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
import estado, ato, itens, oficio, agora, etapa_variedade, tabelas_mundo as TMU
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
if os.path.abspath(estado.PASTA if hasattr(estado, 'PASTA') else PASTA) != os.path.abspath(PASTA): sys.exit('a prova não está na cópia: parei.')

E = calado(estado.carrega)
V_ANTES = set(estado.valida(E))
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos'))
EU = estado.eu(E); estado.grava(E); BYTES = pickle.dumps(estado.carrega())


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def limpo():
    E = pickle.loads(BYTES); estado.da_etapa_registra(E); estado.grava(E); return E
def le(): return calado(estado.carrega)


def cmd(*c):
    """o comando como o jogador o digita, lendo e gravando a cópia"""
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): ramos.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)


def toma(lado, degrau=1, fundo=None):
    """a classe do lado, firmada, com o passado que o chama; devolve o mundo"""
    E = limpo()
    cl = {'fogo_so': 'temperador', 'aguas': 'temperador', 'fila': 'malhador', 'peca_so': 'malhador', 'arraial': 'malheiro', 'ferro_partido': 'malheiro', 'porta': 'guarda_linha', 'de_um': 'guarda_linha', 'praca': 'pelejador', 'bainha': 'pelejador'}[lado]
    ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': cl, 'via': 'mestre'}])
    ap(E, ['pessoa', EU, 'classe', 'degrau', 1], ['pessoa', EU, 'marca.ramo_conta', 'poe', {'obra_fora': 3, 'obra_mesmo_fogo': 5, 'consertos': 5, 'obra_direta': 2, 'luta_conserto': 2, 'vencido_vivo': 2, 'duelo': 2, 'cobriu': {'x': 3}, 'ninguem_de_pe': 3, 'saiu_ultimo': 1}])
    estado.grava(E)
    ok, t = cmd('escolhe', lado, 'sim')
    if not ok: confere(False, f'escolhe {lado}: {t}')
    if degrau == 2: E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E)
    return le()


def aqui_outros(E): L = E['gente'][EU]['lugar']; return [k for k, g in E['gente'].items() if g['lugar'] == L and k != EU and g['estado'] == 'vivo' and g.get('papel') != 'criança']
def limpa_valida(E, quando): v = [x for x in estado.valida(E) if x not in V_ANTES]; confere(not v, f'estado.valida sem nada novo depois de {quando}' + (f': {v[:2]}' if v else ''))


def obra(E, cat=1, fam='espada'):
    peca = oficio.molde('arma', cat, familia=fam); mat = oficio.materia_da_obra(E, EU, peca)
    ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in mat.items()])
    R = calado(oficio.forjar, E, EU, peca, 0)
    if not isinstance(R, str): estado.grava(E)
    return R


def ate_o_fim(E, oid):
    R = {}
    for _ in range(60):
        if oid not in E['itens']['obras']: break
        if E['gente'][EU].get('cansaco'): ap(E, ['pessoa', EU, 'cansaco', 'soma', -E['gente'][EU]['cansaco']])
        R = calado(oficio.continua, E, EU, oid)
        if isinstance(R, str): break
        if R.get('rubra'): R = calado(oficio.remata, E, oid, fecha=True); break      # a peça rubra espera a escolha: fecha como está
    estado.grava(E); return R


# ---------- A CADEIA: o motivo nasce do mundo, o dever abre pelo relógio (ato.passa), o comando o cumpre ----------
import ramos_mundo as RM, caca, sombra, nome_lamina, gente
PASS = {'v:gravacoes': 3, **dict(obra_inverno=2, desfez=1, veste_sua_caca=3, veste_refeita=3, ensinou=1, sem_repetir=3, colheu_ali={'x': 8}, noite_ali={'x': 4}, dia_ao_lado={'x': 7}, outro_provou=1,
            promessa_cara=1, noticia_levada=3, guardou_estranho=1, errou_e_viveu=1, pagou_podia=1, pagaram=1, provou_quebra=1, manha_para={'x': 2}, furto_justo=1, bencao_na_rua=3, um_golpe=1, saida_junto=3,
            obra_fora=3, obra_mesmo_fogo=5, consertos=5, obra_direta=2, luta_conserto=2, vencido_vivo=2, duelo=2, cobriu={'x': 3}, ninguem_de_pe=3, saiu_ultimo=1)}
PASS['v:tratamentos'] = 10
CL = dict(fila='malhador', peca_so='malhador', aguas='temperador', fogo_so='temperador', molde_rua='mestre_molde', arraial='malheiro', ferro_partido='malheiro', condicao='riscador', raspa='riscador', neve='ferreiro_frio', calor_alheio='ferreiro_frio',
          pele_inteira='curtidor', pano_velho='curtidor', porta='guarda_linha', flecha_so='mateiro', batida='mateiro', propria_pele='boticario', pele_alheia='boticario', estaca='chamador', raiz='chamador',
          fianca='tropeiro', novidade='tropeiro', todo_leito='erveiro', chave_casa='esgueiro', sem_telhado='esgueiro', selo='lamina_centelha', folha_rasgada='lamina_centelha', altar='benzedor', propria_conta='sangradeira', cobra_jura='fiel')


def fala(fn, *a):
    """o que o comando escreve na tela (impresso ou devolvido)"""
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): r = fn(*a)
        return b.getvalue() + str(r or '')
    except SystemExit as e: return b.getvalue() + 'SAIU ' + str(e.code)


def toma_c(lado, degrau=1):
    """o passado que o lado pede (o que já se viveu), e o lado escolhido pelo comando: daqui em diante nada se põe nele à mão"""
    E = limpo(); ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': CL[lado], 'via': 'mestre'}])
    ap(E, ['pessoa', EU, 'classe', 'degrau', 1], ['pessoa', EU, 'marca.ramo_conta', 'poe', dict(PASS, bencao_ali={E['gente'][EU]['lugar']: 5})], ['pessoa', EU, 'moedas', 'soma', 300],
       ['pessoa', EU, 'marca.caderno.mat/ferro@defeito', 'poe', dict(d=1, t='o que cobra')])
    estado.grava(E); ok, t = cmd('escolhe', lado, 'sim')
    if not ok: confere(False, f'escolhe {lado}: {t}')
    if degrau == 2: E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E); cmd('plena', 'remate', 'sim')
    return le()


def cuida(E):
    p = E['gente'][EU]
    z = [['pessoa', EU, k, 'soma', -v] for k, v in p['corpo'].items() if k in ('fome', 'sede', 'sono', 'cansaco', 'frio') and v > 0]
    if p.get('cansaco'): z.append(['pessoa', EU, 'cansaco', 'soma', -p['cansaco']])
    if p['pv'] < estado.pv_max(p): z.append(['pessoa', EU, 'pv', 'soma', estado.pv_max(p) - p['pv']])
    if z: ap(E, *z)


def um_dia(E):
    if (E['gente'][EU]['marca'].get('unica') or {}).get('casaco') or (E['gente'][EU].get('unica') or {}).get('casaco'): fala(__import__('unica_gente').comando, 'manha', ['casaco', 'nao']); E = le()
    cuida(E); r = calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
    if isinstance(r, str): confere(False, f'o dia parou: {r[:120]}')
    estado.grava(E); return le()


def ramo(E): return E['gente'][EU]['marca'].get('ramo') or {}
def dev(E, k): d = ramo(E).get('dev'); return d if d and d.get('lado') == k else None


def ate_dever(E, k, n=140, antes=None):
    for _ in range(n):
        if dev(E, k): break
        if antes: E = antes(E)
        E = um_dia(E)
    d = dev(E, k)
    confere(bool(d), f"{k}: o dever nasce do mundo e abre pelo relógio (Dia {d['abre'] if d else '?'})")
    return E


def vai(E, lid):
    if E['gente'][EU]['lugar'] != lid: ap(E, ['pessoa', EU, 'lugar', 'poe', lid]); estado.grava(E)
    return le()


def cumprido(k, faz, de_novo=None):
    """faz = o comando do jogador: o dever fecha, sem falta"""
    ok, t = faz if isinstance(faz, tuple) else (True, faz)
    for _ in range(4):
        if not (de_novo and 'Parou' in t): break
        E = le(); cuida(E); estado.grava(E); ok, t = cmd(*de_novo)
    E = le(); t += ' '.join(x[1] for x in E['mundo']['oculto'].get('ramos/recado') or []); confere(ok and not dev(E, k) and not ramo(E).get('faltas') and 'está cumprido' in t, f'{k}: o comando cumpre o dever' + ('' if ok and not dev(E, k) and 'está cumprido' in t else f' → {t[-200:]}'))
    limpa_valida(E, f'a cadeia do lado {k}')
    d = (E['mundo'].get('caixa') or {})
    confere(not [x for x in d.values() if x.get('fim') is None and f"o dever do lado {TR.LADOS[k]['nome']}" in x.get('pede', '')], f'{k}: a carta do dever saiu da caixa junto')
    return E


def perto(E): return [q for q in aqui_outros(E) if (E['gente'][q].get('idade') or 25) >= 20]


def forja(E, cat=1, fam='espada', molde='arma', agua=False):
    peca = oficio.molde(molde, cat, material=fam) if molde == 'armadura' else oficio.molde(molde, cat, familia=fam)
    mat = oficio.materia_da_obra(E, EU, peca); ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in mat.items()]); cuida(E)
    R = calado(oficio.forjar, E, EU, peca, 0); estado.grava(E)
    if isinstance(R, str): confere(False, f'a obra não abre: {R[:120]}'); return le(), None
    if agua: cmd('agua', 'colhe'); cmd('agua', R['obra']); E = le()
    for _ in range(80):
        if R['obra'] not in E['itens']['obras']: break
        cuida(E); x = calado(oficio.continua, E, EU, R['obra'])
        if isinstance(x, str): confere(False, f'a obra parou: {x[:120]}'); break
        if x.get('rubra'): x = calado(oficio.remata, E, R['obra'], fecha=True)
        R = dict(R, **x)
        estado.grava(E); E = le()
    return le(), R.get('item')


def c_cumpre_no_alvo(k):
    E = toma_c(k); E = ate_dever(E, k); d = dev(E, k)
    if not d: return
    E = vai(E, d['onde'] or E['gente'][EU]['lugar']); cuida(E); estado.grava(E); cumprido(k, cmd('cumpre'))


def c_fila():
    E = toma_c('fila'); E = ate_dever(E, 'fila')
    gente_ = perto(E); its = []
    for i, x in sorted(E['itens']['itens'].items()):
        if x.get('dono') in gente_ and x.get('dur') and x['dur'][1] > 2 and x.get('tipo') in ('arma', 'armadura', 'ferramenta', 'escudo') and x['dono'] not in [E['itens']['itens'][j]['dono'] for j in its]: its.append(i)
    its = its[:3]; ap(E, *[['item', i, 'dur', 'soma', 2 - E['itens']['itens'][i]['dur'][0]] for i in its if E['itens']['itens'][i]['dur'][0] > 2]); cuida(E); estado.grava(E)      # a gente usou o que é dela
    r = cmd('fila'); r = cmd('fila', ','.join(E['gente'][E['itens']['itens'][i]['dono']]['nome'] for i in its)); cumprido('fila', r)


def c_aguas():
    E = toma_c('aguas'); E, i0 = forja(E, 1, agua=True); E = ate_dever(E, 'aguas')
    quem = RM._gente_da_agua(E, EU); confere(bool(quem), 'há quem more perto da água que ele mais usou')
    E, i1 = forja(E, 1, agua=True)
    if not (quem and i1): return
    q = sorted(quem)[0]; E = vai(E, E['gente'][q]['lugar']); ok = calado(nome_lamina.da, E, EU, q, i1); estado.grava(E); E = um_dia(le())
    confere(not dev(E, 'aguas') and not ramo(E).get('faltas'), f'aguas: a obra dada com `gente.py dar` cumpre o dever ({str(ok)[:80]})'); limpa_valida(E, 'as águas')


def c_fogo():
    E = toma_c('fogo_so'); ap(E, ['pessoa', EU, 'carga.carvão', 'soma', 400]); estado.grava(E); cmd('fogo', 'acende')
    E = ate_dever(le(), 'fogo_so', n=300); d = dev(E, 'fogo_so')
    if not d: return
    E = vai(E, d['onde']); cumprido('fogo_so', cmd('fogo', 'da', d['quem']))


def c_molde():
    E = toma_c('molde_rua'); E, iid = forja(E, 1)
    ok, t = cmd('molde', 'solta', iid, 'sim'); confere(ok, f'molde solta: {t[:80]}')
    E = ate_dever(le(), 'molde_rua', n=220); d = dev(E, 'molde_rua')
    if not d: return
    x = E['mundo']['oculto'].get(f'ramos/motivo/{EU}/molde_rua'); q = x[1] if x else None
    E = vai(E, E['gente'][q]['lugar']); cuida(E); estado.grava(E); cumprido('molde_rua', cmd('molde', 'diz', E['gente'][q]['nome']))


def c_ferro():
    E = toma_c('ferro_partido')
    forte = sorted((x for x in E['gente'] if x != EU and E['gente'][x]['estado'] == 'vivo' and (E['gente'][x].get('idade') or 25) >= 20), key=lambda k: -E['gente'][k]['nivel'])[:3]
    alvos = sorted((k for k in E['gente'] if k != EU and k not in forte and E['gente'][k]['estado'] == 'vivo' and estado.pecas(E, k).get('arma') and (E['gente'][k].get('idade') or 25) >= 20 and E['gente'][k]['nivel'] >= 7), key=lambda k: (E['gente'][k]['nivel'], k))
    for t_, alvo in enumerate(alvos[:8]):
        a = estado.pecas(E, alvo)['arma']; ap(E, ['item', a['id'], 'dur', 'soma', 1 - a['dur'][0]]); cuida(E); estado.grava(E)      # arma velha: parte no uso
        json.dump(dict(inicio='perto', A=[{'id': EU}] + [{'id': k} for k in forte], B=[{'id': alvo}]), open(_TMP.name + '/c.json', 'w'))
        calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/lf%d.json' % t_); S = json.load(open(_TMP.name + '/lf%d.json' % t_, encoding='utf-8'))
        n = next(x for x in S['L'] if x.get('controla'))['nome']; r = calado(ato.luta_roda, E, _TMP.name + '/lf%d.json' % t_, [f"{n}: na arma de {S['L'][-1]['nome']}"])
        for _ in range(60):
            if 'FIM: ' in str(r) or str(r).startswith('SAIU'): break
            r = calado(ato.luta_roda, E, _TMP.name + '/lf%d.json' % t_, [])
        estado.grava(E); E = le()
        if E['mundo']['oculto'].get('ramos/quebradas'): break
    confere(a['id'] in (E['mundo']['oculto'].get('ramos/quebradas') or {}) and f"ramos.py ferro {a['id']} para" in str(r), f"ferro_partido: a arma partida na luta de verdade fica anotada pelo id do mundo, e a luta diz o comando ({E['mundo']['oculto'].get('ramos/quebradas')})")
    E = ate_dever(E, 'ferro_partido')
    ok, t = cmd('ver'); confere(a['id'] in t, 'ferro_partido: `ver` diz qual arma se entrega')
    E = le(); cuida(E); estado.grava(E); q = perto(E)[0]; cumprido('ferro_partido', cmd('ferro', a['id'], 'para', q), ('ferro', a['id'], 'para', q))


def c_raspa():
    E = toma_c('raspa'); q = perto(E)[0]
    i = next(i for i, x in sorted(E['itens']['itens'].items()) if x.get('dono') == q and x.get('tipo') in estado.COM_ENCANTO and x.get('cat', 0) >= 1 and not x.get('encantos')) if any(x.get('dono') == q and x.get('tipo') in estado.COM_ENCANTO and x.get('cat', 0) >= 1 for x in E['itens']['itens'].values()) else None
    if not i:
        E, i = forja(E, 1); calado(nome_lamina.da, E, EU, q, i); estado.grava(E); E = le()
    import magia_mundo, tabelas_magia as TMG
    ap(E, ['item', i, 'encanto', 'grava', dict(feitico='seta', grau=1, feito_por=q, dia=E['relogio']['dia'])]); estado.grava(E)      # alguém lhe gravou a peça
    E = ate_dever(le(), 'raspa'); d = dev(E, 'raspa')
    if not d: return
    E = vai(E, E['gente'][d['quem']]['lugar']); cuida(E); estado.grava(E); i = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == d['quem'] and x.get('encantos'))
    r = cmd('raspa', i, 'encanto'); r = cmd('raspa', i, 'encanto', 'sim') if 'sim' in r[1] and 'está cumprido' not in r[1] else r; cumprido('raspa', r, ('raspa', i, 'encanto', 'sim'))


def c_pano():
    E = toma_c('pano_velho'); q = perto(E)[0]
    E, velha = forja(E, 1, 'couro', 'armadura')
    if not velha: return
    ap(E, ['item', velha, 'feito_por', 'poe', q], ['item', velha, 'efeito', 'junta', dict(chave='mana_armadura')]) if False else None
    ap(E, ['item', velha, 'historia', 'junta', 'peça velha']) ; estado.grava(E)
    E = le(); peca = oficio.molde('armadura', 1, material='couro'); mat = oficio.materia_da_obra(E, EU, peca); ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in mat.items()]); cuida(E)
    R = calado(oficio.forjar, E, EU, peca, 0); estado.grava(E)
    ok, t = cmd('remendo', R['obra'], velha); confere(ok, f'pano_velho: remendo: {t[:100]}')
    E = le()
    for _ in range(80):
        if R['obra'] not in E['itens']['obras']: break
        cuida(E); x = calado(oficio.continua, E, EU, R['obra']); estado.grava(E); E = le()
        if isinstance(x, str): confere(False, x[:100]); break
        if x.get('rubra'): calado(oficio.remata, E, R['obra'], fecha=True); estado.grava(E); E = le()
    E = ate_dever(E, 'pano_velho'); d = dev(E, 'pano_velho')
    if not d: return
    E = vai(E, E['gente'][d['quem']]['lugar']); cuida(E); estado.grava(E); cumprido('pano_velho', cmd('remendo', 'diz', E['gente'][d['quem']]['nome']))


def c_calor():
    c_cumpre_no_alvo('calor_alheio')


def sai_cacar(E):
    ermos = [l for l, v in E['lugares'].items() if v.get('tipo') == 'ermo' and caca.bichos_de(E, l) and l in E['lugares'][E['gente'][EU]['lugar']].get('vizinhos', [])]
    return ermos[0] if ermos else next(l for l, v in E['lugares'].items() if v.get('tipo') == 'ermo' and caca.bichos_de(E, l))


def c_pele():
    E = toma_c('pele_inteira'); E = ate_dever(E, 'pele_inteira')
    cuida(E); r = calado(caca.sair, E, EU, sai_cacar(E)); estado.grava(E); cumprido('pele_inteira', cmd('deixa'))


def c_jura():
    E = toma_c('cobra_jura'); E = ate_dever(E, 'cobra_jura'); a, b = perto(E)[:2]
    cumprido('cobra_jura', cmd('jura', f"{E['gente'][a]['nome']},{E['gente'][b]['nome']}", 'paz'))


def c_propria_pele():
    E = toma_c('propria_pele'); E = ate_dever(E, 'propria_pele')
    ap(E, ['pessoa', EU, 'carga.veludo', 'soma', 2]) if False else None
    import materiais as MT
    for n in sorted(MT.MAT):
        E = le(); ap(E, ['pessoa', EU, 'carga.' + MT.chave(n), 'soma', 1]); cuida(E); estado.grava(E)
        r = cmd('prova', n)
        if r[0]: break
    cumprido('propria_pele', r)


def c_pele_alheia():
    E = toma_c('pele_alheia'); import materiais as MT
    mats = sorted(MT.MAT)
    for n in mats:
        E = le(); x = next((q for q in perto(E) if not E['gente'][q].get('feridas')), None)
        if not x or E['mundo']['oculto'].get(f'ramos/motivo/{EU}/pele_alheia'): break
        ap(E, ['pessoa', EU, 'carga.' + MT.chave(n), 'soma', 1]); cuida(E); estado.grava(E); cmd('prova', n, 'em', E['gente'][x]['nome'])
    E = le(); confere(bool(E['mundo']['oculto'].get(f'ramos/motivo/{EU}/pele_alheia')), 'pele_alheia: quem provou se feriu, pelo comando')
    E = ate_dever(E, 'pele_alheia'); d = dev(E, 'pele_alheia')
    if not d: return
    E = vai(E, d['onde'] or E['gente'][d['quem']]['lugar']); cuida(E); estado.grava(E); cumprido('pele_alheia', cmd('cumpre'))


def c_estaca():
    E = toma_c('estaca'); lid = sai_cacar(E); E = vai(E, lid); ok, t = cmd('estaca', 'finca'); confere(ok, f'estaca finca: {t[:80]}')
    E = ate_dever(le(), 'estaca'); E = vai(E, lid); cuida(E); estado.grava(E); cumprido('estaca', cmd('estaca', 'ronda'))


def c_raiz():
    E = toma_c('raiz'); import regiao
    fr = [f for f in E['mundo']['frentes'].values() if not f.get('fim') and f.get('molde') in ('guerra', 'bando', 'horda') and (f.get('passo') or 0) >= 1]
    lid = next((l for l, v in sorted(E['lugares'].items()) if v.get('tipo') == 'ermo' and any(RM._dist(E, l, f['onde']) <= 1 for f in fr)), None)
    confere(bool(lid), 'há um ermo a 1 estrada de uma frente')
    E = vai(E, lid); casa = E['gente'][EU]['lugar']; E = vai(E, next(v for v in E['lugares'][lid]['vizinhos'] if E['lugares'].get(v, {}).get('pop'))); ok, t = cmd('raiz', 'finca', lid); confere(ok, f'raiz finca: {t[:80]}')
    E = vai(le(), casa); E = ate_dever(E, 'raiz'); E = vai(E, lid); cuida(E); estado.grava(E); cumprido('raiz', cmd('raiz', 'guarda'))


def c_fianca():
    E = toma_c('fianca'); q = perto(E)[0]; ok, t = cmd('fianca', E['gente'][q]['nome']); confere(ok, f'fianca: {t[:80]}')
    E = le(); ap(E, ['pessoa', q, 'estado', 'poe', 'morto']); estado.grava(E)      # o afiançado morre no prazo
    E = ate_dever(le(), 'fianca'); d = dev(E, 'fianca')
    if not d: return
    E = vai(E, d['onde']); cuida(E); estado.grava(E); cumprido('fianca', cmd('fianca', 'paga'))


def c_novidade():
    E = toma_c('novidade'); E = ate_dever(E, 'novidade'); r = (False, '')
    for q in perto(E):
        r = cmd('troca', E['gente'][q]['nome'])
        if r[0]: r = cmd('troca', E['gente'][q]['nome'], 'sim') if 'está cumprido' not in r[1] and 'sim' in r[1] else r
        if r[0] and 'está cumprido' in r[1]: break
    cumprido('novidade', r)


def c_chave():
    E = toma_c('chave_casa'); dono = next(q for q in perto(E) if E['gente'][q].get('papel') in ('senhor', 'nobre', 'mercador', 'mestre de guilda') and gente.opiniao(E, q, EU)[0] >= 0)
    ok, t = cmd('dono', E['gente'][dono]['nome']); confere(ok, f'dono: {t[:80]}')
    E = ate_dever(le(), 'chave_casa'); d = dev(E, 'chave_casa')
    if not d: return
    E = vai(E, E['gente'][d['quem']]['lugar']); cuida(E); estado.grava(E); cumprido('chave_casa', cmd('ordem', 'cumpre') if False else cmd('ordem'))


def c_telhado():
    for z in range(80):      # o furto é dado: quem é pego recomeça do mesmo começo, até a mão sair com a prata
        E = toma_c('sem_telhado'); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); estado.grava(E); E = le(); V = perto(E); rico = max(V, key=lambda v: E['gente'][v].get('moedas', 0))
        if E['gente'][rico]['moedas'] < 100: ap(E, ['pessoa', rico, 'moedas', 'soma', 100]); estado.grava(E)
        cmd('anuncia', E['gente'][rico]['nome']); E = le()
        r = fala(sombra.furta, E, EU, rico); estado.grava(E)
        if 'é de dia' in r: calado(ato.passa, E := le(), EU, 2, 'descansar', 'nada', None, 'espera o dia', None, False); estado.grava(E); r = fala(sombra.furta, E, EU, rico); estado.grava(E)
        if any(x[2] == rico and x[3] > 0 for v in (le()['gente'][EU]['marca'].get('sombra_mao') or {}).values() for x in v): break
    confere(any(x[2] == rico and x[3] > 0 for v in (le()['gente'][EU]['marca'].get('sombra_mao') or {}).values() for x in v), f'sem_telhado: o furto anunciado sai pela manha ({z} tentativas)')
    E = um_dia(le()); E = ate_dever(E, 'sem_telhado'); d = dev(E, 'sem_telhado')
    if not d: return
    E = le(); cuida(E); estado.grava(E); pob = min((v for v in perto(E) if v != rico), key=lambda v: E['gente'][v]['moedas'])
    cumprido('sem_telhado', cmd('da', E['gente'][pob]['nome']))


def c_selo():
    E = toma_c('selo'); E = ate_dever(E, 'selo'); d = dev(E, 'selo')
    if not d: return
    E = vai(E, d['onde']); i = E['mundo']['oculto'][f'ramos/motivo/{EU}/selo']; q = d['quem']
    cuida(E); estado.grava(E); cumprido('selo', cmd('sela'))


def c_folha():
    E = toma_c('folha_rasgada'); E = ate_dever(E, 'folha_rasgada'); cumprido('folha_rasgada', cmd('viu', 'abriu_fechado'))


def c_altar():
    E = toma_c('altar'); E = ate_dever(E, 'altar', n=160); d = dev(E, 'altar')
    if not d: return
    E = vai(E, d['onde']); cuida(E); estado.grava(E); o = E['mundo']['oculto'].get(f'ramos/ordem/{EU}') or {}
    if o.get('alvo'): E = vai(E, E['gente'][o['alvo']]['lugar'])
    cumprido('altar', cmd('ordem'))


def c_conta():
    E = toma_c('propria_conta'); E = ate_dever(E, 'propria_conta'); cumprido('propria_conta', cmd('compra', E['gente'][perto(E)[0]]['nome'], '5'))


def c_leito(): c_cumpre_no_alvo('todo_leito')


def c_batida():
    E = toma_c('batida'); q = perto(E)[0]
    ap(E, *gente.lembra(E, q, EU, 'andou comigo', 3, ajudou=True)); estado.grava(E)
    E = ate_dever(um_dia(le()), 'batida'); x = E['mundo']['oculto'].get(f'ramos/motivo/{EU}/batida'); q = x[1] if x else q
    E = vai(E, E['gente'][q]['lugar']); cuida(E); estado.grava(E)
    r = calado(caca.sair, E, EU, sai_cacar(E), com=(q,))
    if 'contrata' in str(r): calado(caca.main, ['contrata', q, 'dias=1']); E = le(); r = calado(caca.sair, E, EU, sai_cacar(E), com=(q,))
    estado.grava(E); E = le(); confere(bool(E['gente'][EU]['marca'].get('caca')), f'batida: a saída abre com quem nunca caçou: {str(r)[:120]}'); cuida(E); estado.grava(E)
    out = ''
    for _ in range(6):      # o que houver à frente se deixa, e a saída volta
        E = le()
        if not E['gente'][EU]['marca'].get('caca'): break
        cuida(E); estado.grava(E)
        if E['gente'][EU]['marca']['caca'].get('fase') == 'encontro': out += fala(caca.main, ['deixar']); E = le()
        if E['gente'][EU]['marca'].get('caca'): out += fala(caca.volta, E, EU); estado.grava(E)
    cumprido('batida', out)


def c_flecha():
    E = toma_c('flecha_so'); a = estado.pecas(E, EU)['arma']; u = a['uso']; E, ad = forja(E, 1, 'adaga')      # com adaga, o golpe fere e não mata: há quem fuja ferido
    ap(E, ['item', a['id'], 'uso', 'poe', None], ['item', ad, 'uso', 'poe', u]); estado.grava(E)
    E = le()
    for _ in range(29): E = um_dia(E)      # o primeiro dever de relógio só vem 28 dias depois de o lado entrar
    ermos = [l for l in ('matagal_de_vale_do_corvo', 'baldios_de_pinhal_do_ferro', 'brejo_do_ferro', 'capoeiras_de_ponte_da_cruz', 'devesa_de_pedra_verde', 'hortas_velhas_de_castro_real') if l in le()['lugares']]
    t = 0
    for t in range(90):
        E = le(); lid = ermos[t % len(ermos)]
        if E['mundo']['oculto'].get(f'ramos/motivo/{EU}/flecha_so') or E['gente'][EU]['estado'] != 'vivo': break
        if E['gente'][EU]['marca'].get('caca'): fala(caca.main, ['fugir']); E = le()
        if E['gente'][EU]['marca'].get('caca'): fala(caca.volta, E, EU); estado.grava(E); E = le()
        v = E['lugares'][lid]['bichos']; esp = next((k for k in ('lobo', 'javali') if v.get(k, 0) >= 1), 'corça'); cuida(E)
        E = vai(E, next(x for x in E['lugares'][lid]['vizinhos'] if E['lugares'].get(x, {}).get('pop')))
        fala(caca.sair, E, EU, lid, esp); estado.grava(E); E = le(); s = E['gente'][EU]['marca'].get('caca') or {}
        if s.get('fase') == 'encontro': fala(caca.atacar, E, EU, 'perto'); estado.grava(E); E = le(); s = E['gente'][EU]['marca'].get('caca') or {}
        if estado.luta_aberta(E):
            arq = caca._arq(s)
            for _ in range(20):
                r = fala(ato.luta_roda, E, arq, [])
                if 'FIM: ' in r or 'SAIU' in r: break
            estado.grava(E); E = le(); fala(caca.segue, E, EU); estado.grava(E)
    E = le(); x = E['mundo']['oculto'].get(f'ramos/presa/{EU}'); confere(bool(x and E['mundo']['oculto'].get(f'ramos/motivo/{EU}/flecha_so')), f'flecha_so: um bicho fugiu ferido, numa caça de verdade ({t} saídas)')
    if not x: return
    for _ in range(3):
        if E['gente'][EU]['marca'].get('caca'): fala(caca.main, ['fugir']); E = le()
        if E['gente'][EU]['marca'].get('caca'): fala(caca.volta, E, EU); estado.grava(E); E = le()
    E = ate_dever(E, 'flecha_so')
    if not dev(E, 'flecha_so'): return
    out = ''
    for _ in range(40):
        E = le()
        if not dev(E, 'flecha_so'): break
        if E['gente'][EU]['marca'].get('caca'): out += fala(caca.main, ['fugir']); E = le()
        if E['gente'][EU]['marca'].get('caca'): out += fala(caca.volta, E, EU); estado.grava(E); E = le()
        cuida(E); E = vai(E, next(v for v in E['lugares'][x[1]]['vizinhos'] if E['lugares'].get(v, {}).get('pop')))
        out += fala(caca.sair, E, EU, x[1], x[0]); estado.grava(E)
        E = le()
        if (E['gente'][EU]['marca'].get('caca') or {}).get('fase') not in ('encontro', None): out += fala(caca.segue, E, EU); estado.grava(E)
    cumprido('flecha_so', out)


CADEIAS = dict(ferro_partido=c_ferro, arraial=lambda: c_cumpre_no_alvo('arraial'), porta=lambda: c_cumpre_no_alvo('porta'), fila=c_fila, aguas=c_aguas, fogo_so=c_fogo, molde_rua=c_molde, raspa=c_raspa, pano_velho=c_pano,
               calor_alheio=c_calor, pele_inteira=c_pele, cobra_jura=c_jura, propria_pele=c_propria_pele, pele_alheia=c_pele_alheia, estaca=c_estaca, raiz=c_raiz, fianca=c_fianca, novidade=c_novidade,
               todo_leito=c_leito, chave_casa=c_chave, sem_telhado=c_telhado, selo=c_selo, folha_rasgada=c_folha, altar=c_altar, propria_conta=c_conta, batida=c_batida, flecha_so=c_flecha)


# ---------- O SOLTO: nos 37 lados, o que estava fechado abre e o ato menor fica ----------
def solto_(so=None):
    """cada lado posto Firmado e depois `solto`: a proibição tem de valer no primeiro e cair no segundo; e o comando do ato continua a ser dele"""
    import ramos_oficio as RO, ramos_chao as RC, ramos_rua as RR, ramos_altar as RA, ramos_presa as RP, ramos_mundo as RM, mercado
    E = toma('fila'); V = aqui_outros(E); q, q2 = V[:2]; lid = E['gente'][EU]['lugar']; h = E['relogio']['dia']; P = lambda: E['gente'][EU]; It = lambda: E['itens']['itens']; O = lambda: E['mundo']['oculto']      # o evento troca os livros: lê-se de novo
    arma = next(i for i, x in It().items() if x.get('tipo') == 'arma' and x.get('dono') == EU); couro = next((i for i, x in It().items() if x.get('tipo') == 'armadura'), arma)
    ermo = next(l for l, v in E['lugares'].items() if v.get('tipo') == 'ermo'); reg0 = {k: copy.deepcopy(O().get(k)) for k in O() if k.startswith('ramos/')}
    G1 = lambda ponto, *a: G.primeiro(ponto, E, EU, *a)
    def obra_(**kw): return dict(dict(tipo='forjar', oficio='forja', cat=1, lugar=lid, pede=5, blocos=0, peca=dict(tipo='arma', familia='espada')), **kw)
    def lut(k, fundo, **kw):
        S = luta.nova([pes('a0', k, fundo), pes('a1')], [pes('b0'), pes('b1')], var=True, quieto=True); luta._comeca(S) if hasattr(luta, '_comeca') else None
        S['r'] = 2; S['ramo_ha'] = True; S['L'][0]['ramo'].update(kw); return S, S['L'][0], S['L'][1], S['L'][2]
    def rec(k, fu, ac, antes=None, **kw):
        S, a, b, e = lut(k, fu, **kw)
        if antes: antes(S, a, b, e)
        return ramos._l_recusa(S, a, ac(S, a, b, e))
    def reg(iid, **kw): O()[f'ramos/peca/{iid}'] = kw
    def reg_(iid, r): ap(E, RO._poe_reg(iid, r))
    def fecha_de(k, fu):
        """True: está fechado agora"""
        if k == 'fila': O()[f'ramos/fila/{EU}'] = h; return ramos._recusa(E, EU, obra_(cat=2))
        if k == 'peca_so': E['itens']['obras']['oX'] = obra_(id='oX', quem=EU); r = ramos._recusa(E, EU, dict(tipo='conserto', iid=arma)); del E['itens']['obras']['oX']; return r
        if k == 'aguas': return ramos._ate(5, E, EU, obra_()) < 5
        if k == 'fogo_so': O()[f'ramos/fogo/{EU}'] = dict(lid=V and E['gente'][q]['lugar'], aceso=True, mem=[], desde=h); return ramos._recusa(E, EU, obra_(lugar='outro'))
        if k == 'arraial': return rec(k, fu, lambda S, a, b, e: ('golpe', e), remendou=2)
        if k == 'ferro_partido': return ramos._venda(E, EU, arma, lid)
        if k == 'porta': return rec(k, fu, lambda *x: ('fugir',))
        if k == 'praca': return rec(k, fu, lambda S, a, b, e: ('golpe', e), lambda S, a, b, e: e.update(estado='caido'))
        if k == 'bainha': return rec(k, fu, lambda *x: ('fugir',), lambda S, a, b, e: a['ramo']['usos'].update(dele=e['nome']))
        if k == 'de_um': return rec(k, fu, lambda S, a, b, e: ('guardar', b), alvo='outro nome')
        if k == 'molde_rua': O()[f'ramos/molde/{EU}'] = [RO._tipo(obra_()['peca'])]; return RO._fecha_molde(E, EU, obra_(cat=3))
        if k == 'molde_quebrado': O()['ramos/moldes'] = {RO._comb(obra_()['peca']): dict(de=EU)}; return RO._fecha_molde(E, EU, obra_(cat=2))
        if k == 'condicao': reg_(arma, dict(cond=dict(k='noite', de=EU))); r = RO._venda(E, EU, arma, lid); reg_(arma, {}); return r
        if k == 'raspa': return RO._recusa(E, EU, dict(tipo='gravar', item=arma))
        if k == 'neve':
            e0 = estado.estacao; estado.estacao = lambda *a, **z: 'primavera'
            try: a = RO._recusa(E, EU, obra_())
            finally: estado.estacao = e0
            reg_(arma, dict(derrete=h + 50)); ap(E, RA.R().poe(f'ramos/lida/{arma}', lid)); b = RO._venda(E, EU, arma, lid); reg_(arma, {}); confere(bool(a) == bool(b), f'neve: a forja da primavera e a venda andam juntas ({a}, {b})'); return a and b
        if k == 'calor_alheio': return RO._prato(E, EU, 'x')
        if k == 'pele_inteira': return RO._recusa(E, EU, obra_(oficio='couro', peca=dict(tipo='armadura', material='couro')))
        if k == 'pano_velho': return RO._ate(5, E, EU, obra_(oficio='couro', peca=dict(tipo='armadura', material='couro'))) < 5
        if k == 'propria_pele':
            import materiais as MT
            n = next(x for x in sorted(MT.MAT) if RC._duvida(E, P(), x)); v0 = It()[arma].get('materia_de'); It()[arma]['materia_de'] = n; r = RC._venda(E, EU, arma, q); It()[arma]['materia_de'] = v0
            if v0 is None: It()[arma].pop('materia_de')
            return r
        if k == 'pele_alheia': O()[f'ramos/sabem/{EU}'] = [q]; return RC._venda(E, EU, arma, q)
        if k == 'estaca': return RC._recusa_coleta(E, EU, ermo, 'ferro:2')
        if k == 'raiz': O()[f'ramos/raiz/{EU}'] = dict(lid=ermo); return RC._recusa_coleta(E, EU, ermo, 'erva:0')
        if k == 'todo_leito':
            S, a, b, e = lut(k, fu); RC._dano(10, S, a, e, a['arma']); return S.get('ramo_manso') == e['nome']
        if k == 'leito_contado':
            P()['marca']['ramo']['leito'] = q; f0 = E['gente'][q].get('feridas'); E['gente'][q]['feridas'] = [dict(parte='braços', grave=False)]; r = RC.leito_nega(E, EU, [q2]); E['gente'][q]['feridas'] = f0 or []; return r
        if k == 'fianca':
            import materiais as MT
            n = next((x for x in sorted(MT.MAT) for c in (1, 2, 3) if MT.cobra(MT.vista(E, dict(It()[arma], materia_de=x))) and MT.dose(MT.vista(E, dict(It()[arma], materia_de=x))) > 0), None); v0 = It()[arma].get('materia_de'); It()[arma]['materia_de'] = n; r = RR._venda(E, EU, arma, lid)
            It()[arma].update(materia_de=v0) if v0 else It()[arma].pop('materia_de'); return r
        if k == 'novidade': return any(x[0] == -4 for x in RR._fala_conta(E, EU, q, 'grande', None))
        if k in ('selo', 'folha_rasgada'):
            import magia
            S, a, b, e = lut(k, fu); a['mana'] = 0 if k == 'selo' else 99; c = next((x for x in sorted(magia.T.FEITICOS) if RR._longo(x)), 'seta') if k == 'folha_rasgada' else 'seta'; return RR._vai_lancar(S, a, c, e)
        if k == 'propria_conta':
            P()['marca'].update(pv_preso=[dict(q=3, ate=999999, por='propria_conta')]); P()['marca']['ramo']['usos'] = dict(noites=1, pct=5); calado(RM.vira, E); return bool(P()['marca'].get('pv_preso'))
        if k == 'conta_alheia':
            ap(E, ['pessoa', q, f'afeto.{EU}', 'soma', dict(a=45 - RR._gosta(E, q, EU), r=0)]); calado(RM.vira, E); return RR._gosta(E, q, EU) <= 40
        if k == 'cobra_jura':
            P()['marca']['ramo_tem'] = dict(juras=[dict(a=q, b=q2, k='paz', d=h - 60, lid=lid, q=q, qd=h - 29)]); f0 = P()['marca']['ramo'].get('faltas', 0); calado(RM.vira, E); return ramo(E).get('faltas', 0) > f0
        if k == 'flecha_so':
            S, a, b, e = lut(k, fu); S['ordens'] = {}; r = calado(luta.leva, S, [f"{a['nome']}: golpes soltos"]) if a.get('controla') else calado(RP._ordem, S, a, 'golpes soltos'); RP.golpeia(S, a); x = RP.golpeia(S, a)
            if fu == 'solto': S['r'] += 1; a['ramo'].pop('soltos', None); RP.golpeia(S, a); confere(RP._pilha(S, a, e, a['arma']) > 0 and not RP.golpeia(S, a), 'flecha_so solta: sem pedir, segue o golpe único com peso')
            return not x
        if k == 'batida': return RP._so_batida(E, P())
        if k == 'chave_casa': return RA.nao_furta(E, EU)
        if k == 'sem_telhado': v0 = P()['marca'].get('oficina_propria'); P()['marca']['oficina_propria'] = lid; r = ramos.dorme_por(E, EU, k); P()['marca']['oficina_propria'] = v0; return r
        if k == 'altar':
            p0 = RA._proibida; RA._proibida = lambda *a: It()[arma]
            try: return ramos.dorme_por(E, EU, k)
            finally: RA._proibida = p0
        if k == 'adro':
            s0 = RA._santo; RA._santo = lambda *a: True
            try: return RA.nao_pega(E, EU, lid)
            finally: RA._santo = s0
        return 'sem caso'
    def poe_(k, fu):
        P()['classe'].update(chave=CL.get(k, 'malhador'), degrau=2); P()['marca']['ramo'] = dict(classe=P()['classe']['chave'], lado=k, par=TR.LADOS[k]['par'], dia=h, fundo=fu, faltas=0, dorme=None, alvo=None, dev=None, prox={}, ult=-99, seg=0, inimigo=None)
        for x in [x for x in O() if x.startswith('ramos/')]: O().pop(x)
        O().update(copy.deepcopy(reg0))
    ruins = []
    for k in so or TR.FEITOS:
        try:
            poe_(k, None); a = fecha_de(k, None); poe_(k, 'solto'); b = fecha_de(k, 'solto')
        except Exception as e: ruins.append((k, f'{type(e).__name__}: {e}')); continue
        if not a or b: ruins.append((k, f'fechado Firmado: {str(a)[:50]}; solto: {str(b)[:90]}'))
    confere(not ruins, f'{len(so or TR.FEITOS)} lados: o que fecha no Firmado abre no solto' + (f': {ruins}' if ruins else ''))
    # o ato menor: o comando de cada lado segue sendo dele depois de solto
    ruins = []
    for k in TR.FEITOS:
        c = ATO_MENOR.get(k)
        if not c: continue
        poe_(k, 'solto'); estado.grava(E); ok, t = cmd(*[{'EU': EU, 'Q': q, 'Q2': q2, 'I': arma, 'ERMO': ermo}.get(x, x) for x in c])
        if 'isso é de quem' in t or 'o ato dorme' in t or not (ok or t.rstrip().endswith('Nada mudou.')): ruins.append((k, t[:120]))
        t = cmd('ver')[1]
        if TR.SOLTO[k] not in t or 'deve:' in t: ruins.append((k, 'ver não diz o solto'))
    confere(not ruins, f'{len(ATO_MENOR)} comandos do ato menor passam soltos, e `ver` diz o que abriu' + (f': {ruins}' if ruins else ''))


ATO_MENOR = dict(fila=('fila', 'Q'), peca_so=('risca', 'o1', 'x'), aguas=('agua', 'colhe'), fogo_so=('fogo', 'acende'), arraial=('arraial',), ferro_partido=('ferro', 'I', 'para', 'Q'), de_um=('guarda', 'Q'), molde_rua=('molde', 'solta', 'I'),
                 molde_quebrado=('molde', 'outra', 'I', 'Q', 'nao'), condicao=('condicao', 'tira', 'I'), raspa=('raspa', 'I', 'encanto'), neve=('neve', 'diz', 'I', 'Q'), calor_alheio=('calor', 'I', 'para', 'I'), pele_inteira=('deixa',), pano_velho=('remendo', 'o1', 'I:x'),
                 propria_pele=('prova', 'xyz'), pele_alheia=('prova', 'xyz', 'em', 'Q'), estaca=('estaca', 'finca', 'ERMO'), raiz=('raiz', 'finca', 'ERMO'), leito_contado=('leito', 'Q'), fianca=('fianca', 'Q'), novidade=('troca', 'Q'), selo=('sela', 'I'),
                 propria_conta=('compra', 'Q', '5'), conta_alheia=('contrato', 'Q'), cobra_jura=('jura', 'Q,Q2', 'paz'), batida=('batida', 'longe'), chave_casa=('dono', 'Q'), sem_telhado=('anuncia', 'Q'), altar=('interdita', 'Q'), adro=('reparte', 'Q'))


if sys.argv[1:2] == ['solto']:
    print('o solto, lado a lado'); solto_(sys.argv[2].split(',') if len(sys.argv) > 2 else None); print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s'); sys.exit(1 if FALHAS else 0)


# ---------- OS CAMINHOS: quem AINDA NÃO é do lado chega a ele só com o que o jogo já faz; nenhum contador posto à mão ----------
def zero(k):
    """a classe Firmada e o passado em branco"""
    E = limpo(); p = E['gente'][EU]; ult = max([0] + [e.get('id', 0) for e in (E.get('eventos') or []) if isinstance(e.get('id'), int)])
    ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': CL.get(k) or next(c for par, v in TR.PARES.items() if k in v[1:3] for c in TR.NUCLEO_PAR.get(par, ())), 'via': 'mestre'}])
    ap(E, ['pessoa', EU, 'classe', 'degrau', 1], ['pessoa', EU, 'marca.ramo_conta', 'poe', {}], ['pessoa', EU, 'marca.vistos', 'poe', {}], ['pessoa', EU, 'moedas', 'soma', 500], ['pessoa', EU, 'marca.oficina_propria', 'poe', None])
    for x in list(E['mundo']['oculto']):
        if x.startswith('ramos/conta/'): ap(E, ['mundo', 'oculto', x, 'poe', None])
    for o in ('cura', 'couro', 'encanto', 'arcano', 'forja'):      # a mão que a classe já pede
        if (E['gente'][EU]['maestria'].get(o) or 0) < 4: ap(E, ['pessoa', EU, 'maestria.' + o, 'poe', 4])
    if 'seta' not in (E['gente'][EU].get('feiticos') or []): ap(E, ['pessoa', EU, 'feitico', 'aprende', 'seta'])
    cuida(E); estado.grava(E); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close(); return le()      # os eventos do caminho anterior não contam neste


def briga(E, com=(), contra=(('Bruto', 6),), ordens=(), cen=None, dano=0, bicho=None, feit=None):
    """uma luta de verdade do mundo, do cenário à volta"""
    cuida(E); estado.grava(E); arq = _TMP.name + f'/cam{_R.randrange(10 ** 9)}'
    if feit: ap(E, ['pessoa', EU, 'mana', 'poe', 0])
    if dano: ap(E, ['pessoa', EU, 'pv', 'soma', -int(E['gente'][EU]['pv'] * dano)])
    B = [dict(bicho=bicho, nome=f'{bicho} {i}') for i in range(1, 2)] if bicho else [dict(nome=n, nivel=v, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum'])) for n, v in contra]
    json.dump(dict(dict(inicio='perto', A=[{'id': EU}] + [{'id': c} for c in com], B=B), **(cen or {})), open(arq + 'c.json', 'w'))
    r = calado(ato.luta_nova, E, arq + 'c.json', arq + '.json')
    if str(r).startswith('SAIU'): return E, str(r)
    n_ = next(x['nome'] for x in json.load(open(arq + '.json', encoding='utf-8'))['L'] if x.get('controla')); r = calado(ato.luta_roda, E, arq + '.json', [f'{n_}: {o}' for o in ordens])
    if str(r).startswith('SAIU'): ULT[0] = str(r); r = calado(ato.luta_roda, E, arq + '.json', [])
    for _ in range(80):
        if 'FIM: ' in str(r) or str(r).startswith('SAIU'): break
        r = calado(ato.luta_roda, E, arq + '.json', [])
    estado.grava(E); return le(), str(r)


def ate(k, E, passo, n=40):
    """repete o passo até o lado chamar; devolve (mundo, quantas vezes)"""
    for i in range(n):
        if RM.fez(E, EU, k)[0]: return E, i
        E = passo(E, i) or le()
    return E, n


def par_forte(E, n=1, nv=30): return sorted((x for x in E['gente'] if x != EU and E['gente'][x]['estado'] == 'vivo' and (E['gente'][x].get('idade') or 25) >= 20 and not E['gente'][x].get('feridas')), key=lambda k: (-E['gente'][k]['nivel'], k))[:n]
def traz(E, q):
    ap(E, ['pessoa', q, 'lugar', 'poe', E['gente'][EU]['lugar']]) if E['gente'][q]['lugar'] != E['gente'][EU]['lugar'] else None; estado.grava(E); return le()
def conserta(E, i=0):
    a = next(x for x in sorted(E['itens']['itens']) if E['itens']['itens'][x].get('dono') == EU and E['itens']['itens'][x]['tipo'] == 'arma'); it = E['itens']['itens'][a]
    if it['dur'][0] > it['dur'][1] - 2: ap(E, ['item', a, 'dur', 'soma', -2])
    for m in ('metal:0', 'metal', 'carvão', 'madeira:0', 'couro:0', 'metal:1'): calado(ap, E, ['pessoa', EU, 'carga.' + m, 'soma', 2])
    cuida(E); ULT[0] = str(calado(oficio.consertar, E, EU, a)); estado.grava(E); return le()
def faz_obra(cat=1, fam='espada', molde='arma'):
    def f(E, i):
        fm = fam[i % len(fam)] if isinstance(fam, tuple) else fam; return forja(E, cat, fm, molde)[0]
    return f
ULT = ['']


def w_consertos(k): return ate(k, zero(k), conserta, 6)
def w_obra(k, **kw): return ate(k, zero(k), faz_obra(**kw), 40)
def w_raras(k): return ate(k, zero(k), faz_obra(cat=2, fam=('espada', 'machado', 'adaga', 'lança', 'maça')), 40)
def w_arraial(k):
    E = zero(k); q = par_forte(E)[0]; E = traz(E, q)
    def passo(E, i): E, _ = briga(E, (q,)); E = conserta(E); return um_dia(E)
    return ate(k, E, passo, 8)
def w_luta(k, com=0, fraco=False, **kw):      # fraco: o que vai ao lado já chega ferido
    E = zero(k); qs = par_forte(E, com)
    for q in qs: E = traz(E, q)
    def passo(E, i):
        for q in qs:
            x = E['gente'][q]; z = [['ferida', q, 'sara', 0]] * len(x.get('feridas') or []) + ([['pessoa', q, 'pv', 'soma', estado.pv_max(x) - x['pv']]] if x['pv'] < estado.pv_max(x) else [])
            for e in z: ap(E, e)
        for _ in range(len(E['gente'][EU].get('feridas') or [])): ap(E, ['ferida', EU, 'sara', 0])
        if fraco: [ap(E, ['pessoa', q, 'pv', 'soma', 1 - E['gente'][q]['pv']]) for q in qs]
        b0 = pickle.dumps(E); E, ULT[0] = briga(E, qs, **kw)
        if E['gente'][EU]['estado'] != 'vivo' or any(E['gente'][q]['estado'] != 'vivo' for q in qs): E = pickle.loads(b0); estado.da_etapa_registra(E); E = um_dia(E)      # morreu: esta luta não conta; outra, do mesmo ponto, no dia seguinte
        return E
    return ate(k, E, passo, 60)
def w_gravar(k):
    import encanto
    E = zero(k); E = vai(E, next(l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and oficio.banca(E, l, 'encanto') is not None))
    def passo(E, i):
        a = next((x for x in sorted(E['itens']['itens']) if E['itens']['itens'][x].get('dono') == EU and E['itens']['itens'][x]['tipo'] == 'arma' and not E['itens']['itens'][x].get('encantos')), None)
        if not a: ap(E, ['item', next(x for x in sorted(E['itens']['itens']) if E['itens']['itens'][x]['tipo'] == 'arma' and E['itens']['itens'][x].get('dono') not in (None, EU) and not E['itens']['itens'][x].get('encantos') and E['itens']['itens'][x].get('cat', 0) >= 1), 'dono', 'poe', EU]); estado.grava(E); return le()
        for m in [f'{b}:{c}' for b in ('osso', 'erva') for c in range(3)]: ap(E, ['pessoa', EU, 'carga.' + m, 'soma', 10])
        cuida(E); ULT[0] = str(calado(encanto.gravar, E, EU, a, 'seta'))
        for _ in range(30):
            o = next((x for x, v in E['itens'].get('obras', {}).items() if v.get('quem') == EU), None)
            if not o: break
            cuida(E); ULT[0] = str(calado(oficio.continua, E, EU, o))
            if o in E['itens']['obras'] and E['itens']['obras'][o].get('dados'): calado(oficio.remata, E, o, fecha=True)
        estado.grava(E); return um_dia(le())
    return ate(k, E, passo, 12)
def w_neve(k):
    E = zero(k); n = 0
    while estado.estacao(E) != 'inverno' and n < 400: E['relogio']['dia'] += 7; n += 7
    estado.grava(E); return ate(k, le(), faz_obra(), 8)
def w_reforca(k):
    E = zero(k); a = next(x for x in sorted(E['itens']['itens']) if E['itens']['itens'][x].get('dono') == EU and E['itens']['itens'][x]['tipo'] == 'ferramenta' and E['itens']['itens'][x].get('oficio')); v = E['itens']['itens'][a]; pc = oficio.molde('ferramenta', v['cat'], oficio=v.get('forma') or v.get('familia') or v['oficio'])
    def passo(E, i):
        mat = oficio.materia_da_obra(E, EU, pc); ap(E, *[['pessoa', EU, 'carga.' + b, 'soma', n] for b, n in mat.items()]); cuida(E); R = calado(oficio.forjar, E, EU, pc, 0, reforca=a); ULT[0] = str(R)[:200]; estado.grava(E); E = le()
        if isinstance(R, str): return E
        for _ in range(60):
            if R['obra'] not in E['itens']['obras']: break
            cuida(E); x = calado(oficio.continua, E, EU, R['obra'])
            if isinstance(x, dict) and x.get('rubra'): calado(oficio.remata, E, R['obra'], fecha=True)
            estado.grava(E); E = le()
        return E
    return ate(k, E, passo, 4)
def cacada(E, lid, esp=None):
    E = vai(E, next(v for v in E['lugares'][lid]['vizinhos'] if E['lugares'].get(v, {}).get('pop'))); cuida(E); ULT[0] = fala(caca.sair, E, EU, lid, esp); estado.grava(E); E = le()
    for _ in range(6):
        s = E['gente'][EU]['marca'].get('caca') or {}
        if not s: break
        if s.get('fase') == 'encontro': fala(caca.atacar, E, EU, 'perto'); estado.grava(E); E = le()
        if estado.luta_aberta(E):
            arq = caca._arq(E['gente'][EU]['marca'].get('caca'))
            for _ in range(30):
                r = fala(ato.luta_roda, E, arq, [])
                if 'FIM: ' in r or 'SAIU' in r: break
            estado.grava(E); E = le(); fala(caca.segue, E, EU); estado.grava(E); E = le()
        if E['gente'][EU]['marca'].get('caca'): cuida(E); fala(caca.volta, E, EU); estado.grava(E); E = le()
    return E
def w_pele(k):
    E = zero(k); lid = sai_cacar(E)
    def passo(E, i):
        for _ in range(12):
            if __import__('ramos_oficio')._carcaca(E, EU): break
            E = cacada(E, lid)
        return forja(E, 1, 'couro', 'armadura')[0]
    return ate(k, E, passo, 8)
def w_ajusta(k):
    E = zero(k); E, v = forja(E, 1, 'couro', 'armadura')
    def passo(E, i):
        cuida(E); [calado(ap, E, ['pessoa', EU, 'carga.' + m, 'soma', 6]) for m in ('couro:0', 'couro:1', 'metal:0', 'metal:1', 'carvão')]; ULT[0] = str(calado(oficio.ajustar, E, EU, v, EU)); estado.grava(E); E = le()
        for _ in range(30):
            o = next((x for x, w in E['itens'].get('obras', {}).items() if w.get('quem') == EU), None)
            if not o: break
            cuida(E); ULT[0] = str(calado(oficio.continua, E, EU, o)); estado.grava(E); E = le()
        return E
    return ate(k, E, passo, 8)
def w_duelo(k, n=14):
    import duelo
    E = zero(k); duro = [0]
    def passo(E, i):
        V = sorted((q for q in E['gente'] if q != EU and E['gente'][q]['estado'] == 'vivo' and (E['gente'][q].get('idade') or 25) >= 20 and estado.pecas(E, q).get('arma') and 5 <= E['gente'][q]['nivel']), key=lambda q: (E['gente'][q]['nivel'], q)); q = V[i % len(V)]
        E = vai(E, E['gente'][q]['lugar']); cuida(E); estado.grava(E); ULT[0] = fala(duelo.desafia, E, EU, q); estado.grava(E); E = le()
        if estado.luta_aberta(E):
            arq = duelo._arq(E) if hasattr(duelo, '_arq') else estado.luta_aberta(E)
            arq = arq if isinstance(arq, str) else next(iter(arq)) if arq else None
            for _ in range(60):
                r = fala(ato.luta_roda, E, arq, [])
                if 'FIM: ' in r or 'SAIU' in r: ULT[0] = r[-200:]; break
            estado.grava(E); E = le()
        return um_dia(E)
    return ate(k, E, passo, n)
def w_companhia(k):
    E = zero(k); lid = sai_cacar(E); q = next((x for x in perto(E) if E['gente'][x].get('papel') in ('aventureiro', 'caçador', 'guarda')), perto(E)[0])
    ap(E, *gente.lembra(E, q, EU, 'andou comigo', 3, ajudou=True)); estado.grava(E)
    def passo(E, i):
        cuida(E); r = str(calado(caca.sair, E, EU, lid, com=(q,)))
        if 'contrata' in r: estado.grava(E); calado(caca.main, ['contrata', q, 'dias=7']); E = le(); r = str(calado(caca.sair, E, EU, lid, com=(q,)))
        ULT[0] = r[-200:]; estado.grava(E); E = le()
        for _ in range(6):
            if not E['gente'][EU]['marca'].get('caca'): break
            if E['gente'][EU]['marca']['caca'].get('fase') == 'encontro': fala(caca.main, ['deixar']); E = le()
            if E['gente'][EU]['marca'].get('caca'): cuida(E); fala(caca.volta, E, EU); estado.grava(E); E = le()
        return um_dia(E)
    return ate(k, E, passo, 8)
def w_fogo(k):
    import materiais as MT
    E = zero(k); L = sorted(MT.MAT)
    def passo(E, i):
        ap(E, ['pessoa', EU, 'carga.' + MT.chave(L[i]), 'soma', 1]); cuida(E); estado.grava(E); ULT[0] = str(calado(MT.prova, E, EU, L[i])); estado.grava(E); return le()
    return ate(k, E, passo, 30)
def w_da(k):
    E = zero(k)
    for v in E['itens']['itens'].values():
        if v.get('feito_por') == EU and v.get('dono') not in (None, EU): v['feito_por'] = None
    estado.grava(E); E = le(); confere(not RM.fez(E, EU, k)[0], f'{k}: nada dele está com outro')
    def passo(E, i): E, a = forja(E, 1, 'adaga'); q = perto(E)[0]; ULT[0] = str(calado(nome_lamina.da, E, EU, q, a)); estado.grava(E); return le()
    return ate(k, E, passo, 3)
def w_coleta(k):
    E = zero(k); casa = E['gente'][EU]['lugar']; lid = next(v for v in E['lugares'][casa]['vizinhos'] if E['lugares'].get(v, {}).get('tipo') == 'ermo')
    bens = list((E['lugares'][lid].get('coleta') or {}))
    def passo(E, i):
        E = vai(E, casa); b = bens[i % len(bens)]; cuida(E)
        if (E['lugares'][lid]['coleta'].get(b) or 0) < 2: ap(E, ['lugar', lid, 'coleta.' + b, 'soma', 5])
        estado.grava(E); ULT[0] = fala(caca.coletar, E, EU, b, lid); estado.grava(E); E = le()
        for _ in range(5):
            if not E['gente'][EU]['marca'].get('caca'): break
            if E['gente'][EU]['marca']['caca'].get('fase') == 'encontro': fala(caca.main, ['deixar']); E = le()
            if E['gente'][EU]['marca'].get('caca'): cuida(E); fala(caca.volta, E, EU); estado.grava(E); E = le()
        return um_dia(E)
    return ate(k, E, passo, 30)
def w_vendas(k):
    import mercado
    E = zero(k); E = vai(E, next(l for l in sorted(E['lugares'], key=lambda l: -(E['lugares'][l].get('pop') or 0))))
    def passo(E, i):
        b = ('metal:0', 'madeira:0', 'couro:0')[i % 3]; ap(E, ['pessoa', EU, 'carga.' + b, 'soma', 1]); cuida(E); ULT[0] = str(calado(mercado.vender, E, EU, b, 1)); estado.grava(E); return um_dia(le())
    return ate(k, E, passo, 20)
def w_noticia(k):
    import noticias
    E = zero(k); L = [l for l in sorted(E['lugares']) if E['lugares'][l].get('pop')][:6]
    def passo(E, i):
        import viagem
        de = E['gente'][EU]['lugar']; E = um_dia(E); para = next((v[0] for v in __import__('regiao').grafo(E)[de] if v[3]), None); ap(E, *noticias.nova(E, de, f'caiu a ponte velha {i}', 1, ('laço',), ja=[])); cuida(E); estado.grava(E)
        ULT[0] = fala(viagem.ir, E, EU, para); estado.grava(E); E = le()
        for _ in range(12):
            if not E['gente'][EU]['marca'].get('viagem'): break
            if estado.luta_aberta(E): fala(viagem.main, ['fugir']); E = le()
            cuida(E); estado.grava(E); ULT[0] = fala(viagem.main, ['segue']); E = le()
        return E
    return ate(k, E, passo, 12)
def w_trata(k):
    import magia_mundo
    E = zero(k); q = perto(E)[0]; ap(E, *gente.lembra(E, q, EU, 'me bateu na rua', -5)); estado.grava(E)
    def passo(E, i):
        if not E['gente'][q].get('feridas'): ap(E, ['ferida', q, 'abre', 'braços', False])
        ap(E, ['pessoa', EU, 'carga.remédio', 'soma', 1]); cuida(E); ULT[0] = str(calado(magia_mundo.tratar, E, EU, q)); estado.grava(E); return um_dia(le())
    return ate(k, E, passo, 14)
def w_ao_lado(k):
    E = zero(k); q = next(iter(gente.companheiros(E, EU)), None)
    if not q: q = perto(E)[0]; ap(E, ['pessoa', EU, f'lacos.{q}', 'poe', 'amigo'], ['pessoa', q, f'lacos.{EU}', 'poe', 'amigo']); estado.grava(E); E = le()      # o amigo que já andava com ele
    def passo(E, i):
        if not E['gente'][q].get('feridas'): ap(E, ['ferida', q, 'abre', 'pernas', True])
        return um_dia(E)
    return ate(k, E, passo, 16)
def w_recado(k):
    E = zero(k)
    def passo(E, i):
        ap(E, ['pessoa', EU, 'moedas', 'soma', -E['gente'][EU]['moedas']]); cuida(E); E['relogio']['bloco'] = max(1, E['relogio']['bloco']); estado.grava(E); ULT[0] = fala(sombra.recado, E, EU); estado.grava(E); return um_dia(le())
    return ate(k, E, passo, 40)
def w_furto(k):
    E = zero(k); q = next(x for x in sorted(E['gente']) if E['gente'][x].get('papel') in ('senhor', 'nobre', 'capitão') and E['gente'][x]['estado'] == 'vivo' and (E['gente'][x].get('idade') or 25) >= 20); b0 = pickle.dumps(E)
    for i in range(80):      # cada tentativa do mesmo começo: o furto é dado, e quem é pego vai preso
        E = pickle.loads(b0); estado.da_etapa_registra(E); ap(E, ['pessoa', q, 'moedas', 'soma', 100]); E = vai(E, E['gente'][q]['lugar']); cuida(E); ULT[0] = fala(sombra.furta, E, EU, q); estado.grava(E)
        if 'é de dia' in ULT[0]: calado(ato.passa, E := le(), EU, 2, 'descansar', 'nada', None, 'espera o dia', None, False); ULT[0] = fala(sombra.furta, E, EU, q); estado.grava(E)
        if any(x[3] > 0 for v in (E['gente'][EU]['marca'].get('sombra_mao') or {}).values() for x in v): break
    E = um_dia(le()); return E, i
def w_guarda(k):
    import materiais as MT
    E = zero(k); uso = {it['id'] for v in estado.pecas(E, EU).values() for it in (v if isinstance(v, list) else [v]) if it}
    for x in E['itens']['itens'].values():
        if x.get('dono') == EU and x['id'] not in uso: x.pop('materia_de', None)
    n = next(x for x in sorted(MT.MAT) if not MT.MAT[x]['vivo'] and MT.MAT[x]['cat'] == 1)
    def passo(E, i): ap(E, ['item', 'nasce', itens.item('arma', 1, dono=EU, familia='adaga', materia_de=n)]); return um_dia(E)
    return ate(k, E, passo, 3)
def w_benze(k, santo):
    import catalogo
    E = zero(k); ap(E, ['pessoa', EU, 'habilidade', 'aprende', dict(chave='benzimento', origem='classe')]) if 'benzimento' not in (E['gente'][EU].get('habilidades') or {}) else None
    E = vai(E, next(l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and (E['lugares'][l].get('santuario') is not None) == santo))
    def passo(E, i): cuida(E); ULT[0] = str(calado(catalogo.benze, E, EU, [EU])); estado.grava(E); return um_dia(le())
    return ate(k, E, passo, 10)


CAMINHOS = dict(fila=w_consertos, raspa=w_consertos, peca_so=w_obra, aguas=w_obra, fogo_so=w_obra, molde_rua=w_obra, molde_quebrado=w_raras, arraial=w_arraial, ferro_partido=lambda k: w_luta(k, contra=(('Bruto', 2),), ordens=('atacar Bruto de chapa',)), condicao=w_gravar, neve=w_neve, calor_alheio=w_reforca,
                pele_inteira=w_pele, pano_velho=w_ajusta, porta=w_luta, praca=w_luta, bainha=w_luta, de_um=lambda k: w_luta(k, 1, contra=(('Bruto', 10), ('Rato', 8))), cobra_jura=w_duelo, flecha_so=lambda k: w_luta(k, contra=(('Bruto', 1),)), batida=w_companhia, propria_pele=w_fogo,
                pele_alheia=w_da, estaca=w_coleta, raiz=w_coleta, fianca=w_vendas, novidade=w_noticia, todo_leito=w_trata, leito_contado=w_ao_lado, chave_casa=w_recado, sem_telhado=w_furto, selo=w_guarda,
                folha_rasgada=lambda k: w_luta(k, feit=True, contra=(('Bruto', 2),), ordens=('lancar seta em Bruto osso',)), altar=lambda k: w_benze(k, True), adro=lambda k: w_benze(k, False), propria_conta=lambda k: w_luta(k, 1, True, contra=(('Bruto', 8), ('Rato', 6)), dano=.6), conta_alheia=lambda k: w_luta(k, 1, True, contra=(('Bruto', 3), ('Rato', 2), ('Gume', 2))))


if sys.argv[1:2] == ['caminhos']:
    print('do zero ao chamado de cada lado, só com o que o jogo faz')
    for k_ in (sys.argv[2].split(',') if len(sys.argv) > 2 else TR.FEITOS):
        t_ = time.time(); ULT[0] = ''; n_ = len(FALHAS)
        try:
            E = zero(k_); a_ = RM.fez(E, EU, k_)[0]; E, n = CAMINHOS[k_](k_); ok, falta = RM.fez(E, EU, k_)
            confere(ok and (not a_ or k_ == 'pele_alheia'), f'{k_}: chamou depois de {n} passo(s), {time.time() - t_:.0f} s' if ok and (not a_ or k_ == 'pele_alheia') else f'{k_}: {falta} (já chamava: {a_}) · {ULT[0][-260:]}')
        except SystemExit as e: confere(False, f'{k_}: saiu: {str(e.code)[:200]}')
        except Exception as e: confere(False, f'{k_}: {type(e).__name__}: {e} @ {e.__traceback__.tb_next.tb_lineno if e.__traceback__.tb_next else ""}')
    print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s'); [print('  -', f[:200]) for f in FALHAS]; sys.exit(1 if FALHAS else 0)


if sys.argv[1:2] == ['cadeia']:
    print('a cadeia de cada lado com dever, de ponta a ponta')
    for k_ in (sys.argv[2].split(',') if len(sys.argv) > 2 else CADEIAS):
        print(f'== {k_}', flush=True)
        try: CADEIAS[k_]()
        except SystemExit as e: confere(False, f'{k_}: saiu: {str(e.code)[:200]}')
        except Exception as e: confere(False, f'{k_}: {type(e).__name__}: {e}')
    faltam = [k for k in TR.FEITOS if __import__('tabelas_ramos_mundo').DEVERES[k]['t'] != 'nunca' and k not in CADEIAS]
    confere(not faltam, f'todo lado com dever tem cadeia ({faltam})')
    print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s')
    for f in FALHAS: print('  -', f)
    sys.exit(1 if FALHAS else 0)


print('P1.2 · onde a variedade não vale, cala')
import gera
E0, _ = gera.mundo(3)
confere(not G.vale(E0) and ramos.no_nome(E0, estado.eu(E0) or next(iter(E0['gente']))) == '', 'mundo sem a entrada: o nome não ganha lado')

print('P1.7/P1.8 · as Águas: colher, forjar, dar a água, vestir, lutar')
E = toma('aguas'); ok, t = cmd('agua', 'colhe'); E = le()
b = E['gente'][EU]['marca'].get('barril')
confere(ok and b and b.get('n') == ramos.BARRIL, f'colhe na Pia: {t[:90]}')
R = obra(E); oid = R.get('obra')
confere(any('água' in str(x) for x in (R.get('texto'), ramos._mostra(E, EU, E['itens']['obras'][oid]))), 'a obra aberta diz que falta a água')
ok, t = cmd('agua', oid); E = le(); confere(ok, f'agua OBRA: {t[:80]}')
R = ate_o_fim(E, oid); E = le(); iid = R.get('item') if isinstance(R, dict) else None
v = (E['mundo']['oculto'].get(f'peca/{iid}') or {}).get('tempera')
confere(bool(iid and v and v.get('ess') == 'luz'), f'a peça saiu com a voz escondida dada pela água ({v})')
confere((E['gente'][EU]['marca'].get('barril') or {}).get('n') == ramos.BARRIL - 1, 'o barril perdeu 1 têmpera')
if iid:
    f = estado.lutador(E, EU); veste_ = json.dumps(f, ensure_ascii=False, default=str)
    ap(E, ['pessoa', EU, 'equip', 'veste', iid]) if hasattr(estado, 'nunca') else None
limpa_valida(E, 'a água')
if iid:      # o remate: a retempera dada pelo comando, com o corpo de verdade, até a peça sair do barril
    m = RM_._atual(E, EU) if (RM_ := ramos.RM) else {}; m['fundo'] = 'remate'; ap(E, ['pessoa', EU, 'classe', 'degrau', 2], RM_._poe_ramo(EU, m)); cuida(E); estado.grava(E); D0 = le()['itens']['itens'][iid]['dur'][1]; ditos = []
    for _ in range(4):
        ok, t = cmd('retempera', iid, 'sim'); ditos.append(t[:60]); E = le()
        if 'saiu do barril' in t: break
        ap(E, ['relogio', 6]); cuida(E); estado.grava(E)
    confere('saiu do barril' in t and len(ditos) <= 2 and E['itens']['itens'][iid]['dur'][1] < D0 and E['gente'][EU]['marca']['barril']['n'] == ramos.BARRIL - 2, f'retempera: o feito fica guardado e a peça sai do barril ({ditos})')

print('P1.7 · o Fogo: 1 de carvão por noite, quem fica, e o fogo apaga sem carvão')
E = toma('fogo_so'); ap(E, ['pessoa', EU, 'carga.carvão', 'soma', 3 - E['gente'][EU]['carga'].get('carvão', 0)]); estado.grava(E)
outro = aqui_outros(E)[0]
for c in (('fogo', 'ver'), ('fogo', 'fica', outro), ('fogo', 'da', outro), ('fogo', 'sozinho')):
    ok, t = cmd(*c); confere(ok or 'Nada mudou' in t, f"{' '.join(c)}: {t[:80]}")
E = le(); antes = E['gente'][EU]['carga'].get('carvão', 0); E['relogio']['dia'] += 1; calado(ramos.virada, E)
confere(antes - E['gente'][EU]['carga'].get('carvão', 0) == 1, 'a noite comeu 1 de carvão')
for _ in range(4): E['relogio']['dia'] += 1; calado(ramos.virada, E)
fg = E['mundo']['oculto'][f'ramos/fogo/{EU}']
confere(E['gente'][EU]['carga'].get('carvão', 0) == 0 and (not fg.get('aceso') or fg.get('frio', 0) > 0), f'sem carvão o fogo esfria ({fg.get("frio")}, aceso={fg.get("aceso")})')
limpa_valida(E, 'o fogo')

print('P1.7 · Peça Só: uma aberta, o risco sai, a largada 2 dias se estraga')
E = toma('peca_so'); R = obra(E, 2); oid = R.get('obra'); cab = ramos._cabem_na_obra(E, E['itens']['obras'][oid])
confere(bool(cab), 'há efeito para riscar')
if cab:
    ok, t = cmd('risca', oid, cab[0]); E = le(); confere(ok, f'risca: {t[:80]}')
    R2 = obra(E, 1, 'adaga'); confere(isinstance(R2, str), f'a segunda obra não abre: {str(R2)[:70]}')
    R = ate_o_fim(E, oid); E = le(); it = E['itens']['itens'].get(R.get('item')) if isinstance(R, dict) else None
    confere(bool(it) and cab[0] not in [e['chave'] for e in it.get('efeitos', [])], f'a peça saiu sem o efeito riscado ({cab[0]})')
E = toma('peca_so'); R = obra(E, 1); oid = R.get('obra') if isinstance(R, dict) else None
if oid:
    calado(oficio.continua, E, EU, oid, 1); E['relogio']['dia'] += 3; calado(ramos.virada, E)
    o_ = E['itens']['obras'].get(oid)
    confere(o_ is None or bool(o_.get('parou')) or bool(E['mundo']['oculto'].get('ramos/recado')), 'obra parada há 3 dias: o jogo diz')
limpa_valida(E, 'a peça só')

print('P1.7 · fila, arraial, ferro, guarda')
E = toma('fila'); gente_ = aqui_outros(E)
its = [i for i, x in E['itens']['itens'].items() if x.get('dono') in gente_ and x.get('dur') and x.get('tipo') in ('arma', 'armadura', 'ferramenta', 'escudo')][:3]
ap(E, *[['item', i, 'dur', 'soma', 2 - E['itens']['itens'][i]['dur'][0]] for i in its if E['itens']['itens'][i]['dur'][0] > 2]); estado.grava(E)
ok, t = cmd('fila'); confere(ok, f'fila: {t[:90]}')
ok, t = cmd('fila', ','.join(dict.fromkeys(E['gente'][E['itens']['itens'][i]['dono']]['nome'] for i in its))); confere(ok or 'Nada mudou' in t, f'fila NOMES: {t[:90]}')
limpa_valida(le(), 'a fila')
E = toma('arraial'); ok, t = cmd('arraial'); confere(ok or 'Nada mudou' in t, f'arraial: {t[:90]}'); limpa_valida(le(), 'o arraial')
if LONGO: c_ferro(); E = le()      # a arma parte na luta de verdade e se entrega pelo comando (também no modo cadeia)
it2 = next(i for i, x in E['itens']['itens'].items() if x.get('tipo') == 'arma'); r = ramos._venda(E, EU, it2, E['gente'][EU]['lugar']); confere(r is not None, f'o Ferro Partido não vende arma ao mercado ({r}; {E["gente"][EU]["marca"].get("ramo", {}).get("lado")})')
limpa_valida(E, 'o ferro')
E = toma('de_um'); g1 = aqui_outros(E)[0]; ok, t = cmd('guarda', g1); E = le()
confere(ok and E['gente'][EU]['marca']['ramo'].get('alvo') == g1, f'guarda: {t[:80]}'); limpa_valida(E, 'a guarda')

print('P1.8 · cada lado de luta pela porta de verdade (ato.luta_nova, agora.linhas, ordens como a tela escreve)')
ORDEM = dict(porta='fincar pé', praca='desafiar Bruto', ferro_partido='na arma de Bruto', arraial='remendar o ferro de {aliado}', bainha='atacar Bruto', de_um='atacar')
PROVA = dict(porta='finca', praca='desafio', ferro_partido='vai no ferro', de_um=None, arraial=None, bainha=None)
for lado, o in ORDEM.items():
    E = toma(lado); g1 = aqui_outros(E)[0]
    if lado == 'de_um': cmd('guarda', g1); E = le()
    C = dict(inicio='perto', A=[{'id': EU}, {'id': g1}], B=[dict(nome=n, nivel=v, veste=dict(arma=[a, 'Raro'], armadura=[r, 'Raro'])) for n, v, a, r in (('Bruto', 45, 'espada', 'malha'), ('Rato', 40, 'machado', 'couro'))])
    json.dump(C, open(_TMP.name + '/c.json', 'w'))
    calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); S = json.load(open(_TMP.name + '/l.json', encoding='utf-8'))
    eu_ = next(x for x in S['L'] if x.get('controla')); tela = '\n'.join(agora.linhas(S)); n = eu_['nome']
    o = o.format(aliado=S['L'][1]['nome'])
    if lado in ('porta', 'praca', 'ferro_partido'): confere(f'`{o}`' in tela, f'{lado}: a tela oferece `{o}`')
    r = calado(luta.leva, S, [f'{n}: {o}'])
    ok = not isinstance(r, str) or not r.startswith('SAIU')
    if lado == 'arraial': ok = ok or 'Nada mudou' in r      # ninguém com o ferro quebrado: recusa dita
    confere(ok and eu_.get('ramo', {}).get('k') == lado, f"{lado}: `{o}` aceita" + ('' if ok else f': {r[:90]}'))
    for _ in range(30):
        if S['fim']: break
        x = calado(luta.corre, S, interativo=True)
        if isinstance(x, str) and x.startswith('SAIU'): confere(False, f'{lado}: a luta quebrou: {x[:90]}'); break
        json.dumps(S, ensure_ascii=False)
    if PROVA[lado]: confere(any(PROVA[lado] in l for l in S['log']), f'{lado}: o registro diz "{PROVA[lado]}"')
    if lado == 'bainha':
        E2 = toma(lado); calado(ato.luta_nova, E2, _TMP.name + '/c.json', _TMP.name + '/l2.json'); S2 = json.load(open(_TMP.name + '/l2.json', encoding='utf-8'))
        r = calado(luta.leva, S2, [f'{n}: atacar Bruto de chapa'])
        confere(isinstance(r, str) and 'Nada mudou' in r, f'bainha: `de chapa` recusado: {str(r)[:80]}')
    confere(not isinstance(calado(ato.luta_volta, E, S) if hasattr(ato, 'luta_volta') else None, str), f'{lado}: a luta fecha sem campo recusado') if S['fim'] and hasattr(ato, 'luta_volta') else None

print('P1.9/P1.11 · cada comando em cada situação: sem exceção, toda recusa diz "Nada mudou", nada escondido vaza')
import tabelas_segredo
SEGREDO = [str(k) for k in (getattr(tabelas_segredo, 'RAMOS', None) or {}).get('GENTE', {})]
COMS = sorted(ramos._todos())
E = limpo(); V = aqui_outros(E)
ARGS = ['', 'sim', 'aguas', 'fogo_so', 'peca_so', 'porta', 'praca', 'remate', 'solto', 'colhe', 'ver', 'acende', 'sozinho', 'fica', 'da', 'come', 'para', 'luz', 'xyz', EU, V[0], V[1], E['gente'][V[0]]['nome'].split()[0], 'i1', 'i99999', next(iter(E['itens']['itens'])), 'o1']
SAIDAS = []


def sorteia():
    return [_R.choice(COMS)] + [a for a in (_R.choice(ARGS) for _ in range(_R.randrange(4))) if a]


def roda(n, quando):
    bad = []
    for _ in range(n):
        c = sorteia()
        try: ok, t = cmd(*c)
        except Exception as e: bad.append((c, f'{type(e).__name__}: {e}')); continue
        SAIDAS.append(t)
        if not ok and not t.rstrip().endswith('Nada mudou.'): bad.append((c, t[:80]))
    confere(not bad, f'{n} comandos sorteados, {quando}' + (f': {len(bad)} ruins, ex. {bad[:3]}' if bad else ''))


for lado in ('aguas', 'fogo_so', 'peca_so', 'de_um'):
    toma(lado, 2); roda(40, f'com o lado {lado}')
for marca, val in (('viagem', {'para': V[0], 'chega': 10 ** 6, 'por': 'estrada'}), ('preso', {'ate': 10 ** 6})):
    E = toma('fila'); E['gente'][EU]['marca'][marca] = val; estado.grava(E); roda(30, f'com a marca {marca}')
vaz = [t for t in SAIDAS if ' NOME' in t.replace('`na arma de NOME`', '').replace('desafiar NOME', '').replace('ferro de NOME', '') and 'uso:' not in t]
confere(not vaz, 'nenhuma saída com a palavra NOME fora de um modelo de ordem' + (f': {vaz[0][:120]}' if vaz else ''))
confere(not any(k and k in t for t in SAIDAS for k in SEGREDO), 'nenhuma saída traz chave de segredo')
limpa_valida(le(), 'os sorteios')

print('P1.10 · a cópia do save anda dia a dia com os lados ligados')
E = toma('fogo_so', 2); ap(E, ['pessoa', EU, 'carga.carvão', 'soma', 60]); estado.grava(E); n_rec = ramos.ap_s.n = 0
dia0 = E['relogio']['dia']
DIAS = 40 if LONGO else 16
for d in range(DIAS):
    z = [['pessoa', EU, k, 'soma', -v] for k, v in E['gente'][EU]['corpo'].items() if k in ('fome', 'sede', 'sono', 'cansaco', 'frio') and v > 0]      # alguém o alimenta
    if z: ap(E, *z)
    r = calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
    if isinstance(r, str): confere(False, f'o dia {d} parou: {r[:90]}'); break
    if d % 5 == 0: estado.grava(E); roda(8, f'no dia {E["relogio"]["dia"]}'); E = le()
estado.grava(E)
confere(E['relogio']['dia'] - dia0 >= DIAS - 1, f'andou {E["relogio"]["dia"] - dia0} dias')
confere(ramos.ap_s.n == 0, f'nenhum evento recusado na virada ({ramos.ap_s.n}: {getattr(ramos.ap_s, "ultimo", "")})')
for lado in ('porta', 'aguas', 'de_um'):
    E = toma(lado, 2)
    for d in range(6): calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
    txt = calado(ramos.mesa, E)
    confere(not str(txt).startswith('SAIU'), f'{lado}: 6 dias e a MESA se escreve')
    limpa_valida(E, f'os dias do lado {lado}')

print('P1.12 · os consertos: o dever com o lado dormindo, o fogo que come, o desafio, o ferro, o favor, a terceira falta, a voz')
import ramos_mundo as RM, tabelas_ramos_mundo as TM_


def marca_ramo(E, **kw): m = copy.deepcopy(E['gente'][EU]['marca']['ramo']); m.update(kw); ap(E, ['pessoa', EU, 'marca.ramo', 'poe', m]); estado.grava(E)
def dorme(E, k, **kw): marca_ramo(E, lado=k, faltas=2, dorme='falta', dev=dict(lado=k, abre=E['relogio']['dia'], vence=E['relogio']['dia'] + 20, xid=None, quem=None, onde=None), **kw)


E = toma('fila'); presos = []
for k in TR.FEITOS:
    c = TM_.CUMPRE_COM.get(k, '')
    if not c.startswith('ramos.py '): continue
    E = le(); dorme(E, k); ok, t = cmd(*c.split(' ')[1:3] if k in ('estaca', 'raiz') else c.split(' ')[1:2])
    if 'o ato dorme' in t: presos.append(k)
confere(not presos, f'dormindo com o dever aberto, o comando que o paga passa em cada lado (presos: {presos})')
E = toma('fila'); gente_ = aqui_outros(E)
its = [i for i, x in E['itens']['itens'].items() if x.get('dono') in gente_ and x.get('dur') and x['dur'][1] > 2 and x.get('tipo') in ('arma', 'armadura', 'ferramenta', 'escudo')][:2]
ap(E, *[['item', i, 'dur', 'soma', 2 - E['itens']['itens'][i]['dur'][0]] for i in its if E['itens']['itens'][i]['dur'][0] > 2]); dorme(E, 'fila')
ok, t = cmd('fila', ','.join(dict.fromkeys(E['gente'][E['itens']['itens'][i]['dono']]['nome'] for i in its))); E = le()
confere(ok and E['gente'][EU]['marca']['ramo'].get('dorme') is None, f'a fila atendida dormindo acorda o lado: {t[-90:]}')
for k, esp in (('praca', 28), ('porta', 91)):
    E = toma(k); marca_ramo(E, faltas=2, dorme='falta', dev=None, prox={}, avisos=[E['relogio']['dia']]); E = le()
    E['relogio']['dia'] += esp; calado(RM._relogio, E, EU)
    m = E['gente'][EU]['marca']['ramo']; confere(m.get('dorme') is None and m.get('faltas') == 1, f'{k} sem dever que o acorde: {esp} dias sem falta acordam ({m.get("dorme")}, {m.get("faltas")})')

E = toma('aguas'); marca_ramo(E, faltas=2, dorme='falta', dev=None)
ok, t = cmd('agua', 'colhe'); confere(ok, f'Águas dormindo, sem dever aberto: ainda se colhe ({t[:60]})')
E = le(); R = obra(E); ok, t = cmd('agua', R['obra']); confere(ok, f'e a obra ainda leva água e fecha ({t[:60]})')
E = toma('fogo_so'); marca_ramo(E, faltas=2, dorme='falta', dev=None); outro = aqui_outros(E)[0]
ok, t = cmd('fogo', 'sozinho'); confere(ok, f'fogo dormindo: ainda se cuida dele ({t[:60]})')

E = toma('fogo_so', 2); ap(E, ['pessoa', EU, 'carga.carvão', 'soma', 30]); estado.grava(E); ok, t = cmd('plena', 'remate', 'sim')
for _ in range(5):
    E = le(); R = obra(E, 2); R = ate_o_fim(E, R['obra']); E = le(); iid = R.get('item') if isinstance(R, dict) else None
    efs = [x['chave'] for x in E['itens']['itens'][iid].get('efeitos') or []] if iid else []
    if efs: break
confere(bool(efs), f'há peça Rara com efeito para o fogo comer ({efs})')
if efs:
    ok, t = cmd('fogo', 'come', iid, efs[0], 'sim'); E = le(); confere(ok and iid not in E['itens']['itens'] or E['itens']['itens'][iid].get('dono') != EU, f'o fogo come: {t[:80]}')
    for _ in range(3):
        R = obra(E, 2); R = ate_o_fim(E, R['obra']) if isinstance(R, dict) else R; E = le()
        confere(isinstance(R, dict) and bool(R.get('item')), f'a obra seguinte fecha e dá peça: {str(R)[:110]}')
        if not E['mundo']['oculto'][f'ramos/fogo/{EU}'].get('come'): break
    confere(not E['mundo']['oculto'][f'ramos/fogo/{EU}'].get('come'), 'o efeito comido entrou numa das obras seguintes')
limpa_valida(E, 'o fogo que come')

aceitos = 0; ruins = 0
for z in range(12):
    _R.seed(400 + z); E = toma('praca', 1 + z % 2); g1 = aqui_outros(E)[0]
    C = dict(inicio='perto', A=[{'id': EU}, {'id': g1}], B=[dict(nome='Bruto', nivel=20, chefe=True, veste=dict(arma=['espada', 'Raro'], armadura=['malha', 'Raro']))])
    json.dump(C, open(_TMP.name + '/c.json', 'w')); calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); S = json.load(open(_TMP.name + '/l.json', encoding='utf-8'))
    n = next(x for x in S['L'] if x.get('controla'))['nome']; calado(luta.leva, S, [f'{n}: desafiar Bruto'])
    if not S['r']: calado(luta.corre, S, interativo=True)
    if any('aceita o desafio' in l and 'não aceita' not in l for l in S['log']) and not S['fim']:
        aceitos += 1; ruins += 'duelo' not in S.get('ramo', {}) and all(x['estado'] == 'pe' for x in S['L'] if x['nome'] in (n, 'Bruto'))
confere(aceitos >= 4 and not ruins, f'o desafio aceito continua de pé depois da rodada 1 ({ruins} sumiram de {aceitos})')

for fundo, teto in ((None, .18), ('remate', .24)):
    partiu = 0
    nl = 150 if LONGO else 30
    for i in range(nl):
        _R.seed(1000 + i); S = luta.nova([pes('a', 'ferro_partido', fundo, nv=150, couro='placa')], [pes('b', nv=150, couro='placa')], var=True, quieto=True); calado(luta.corre, S)
        partiu += bool(S.get('ramo', {}).get('quebradas'))
    confere(0 < partiu <= nl * teto, f'Ferro Partido contra placa no nível 150 ({fundo or "Firmada"}): partiu em {partiu} de {nl} lutas, e não em quase todas')
tela = ' '.join(TR.TELA['ferro_partido'])
confere(all(x in tela for x in (f'1/{TR.FERRO_PISO}', f'1 em {TR.FERRO_PARTIR[False]}', f'1 em {TR.FERRO_PARTIR[True]}')), 'a tela do Ferro Partido diz o piso e o dado que a tabela manda')
S = luta.nova([pes('a', 'praca', 'remate')], [pes('b')], var=True, quieto=True)
txt = ' '.join(o['faz'] for o in G.junta('luta.opcoes', S, S['L'][0]) if o['k'] == 'ramo/praca')
confere(f'+{TR.PRACA_ACERTO[True]} no acerto' in txt, f'a opção do desafio diz o número da tabela ({txt[-40:]})')

E = toma('fogo_so'); g1 = aqui_outros(E)[0]; b0 = (E['relogio']['dia'], E['relogio']['bloco'])
def afeto_(E): import gente; return gente.afeto(E, g1, EU)[0]
a0 = afeto_(E); cmd('fogo', 'da', g1); a1 = afeto_(le())
for _ in range(11): cmd('fogo', 'da', g1)
E = le(); a2 = afeto_(E)
confere(a2 == a1 > a0 and (E['relogio']['dia'], E['relogio']['bloco']) != b0, f'brasa doze vezes: um favor só, e custa bloco ({a0} → {a1} → {a2})')
E = toma('fila'); marca_ramo(E, lado='propria_conta', dev=None); E = le(); ap(E, ['pessoa', EU, 'moedas', 'soma', 100]); estado.grava(E)
cmd('compra', g1, '5'); a1 = afeto_(le()); [cmd('compra', g1, '5') for _ in range(7)]; confere(afeto_(le()) == a1, f'pagar oito vezes: um favor só ({a1})')

E = toma('porta'); marca_ramo(E, faltas=3, avisos=[E['relogio']['dia']] * 2); E = le(); calado(RM._perder, E, EU); estado.grava(E)
ok, t = cmd('cumpre'); ok2, t2 = cmd('cumpre')
confere(ok and not ok2 and 'permeio' in t2, f'as duas pagas da 3ª falta não saem no mesmo dia: {t2[:80]}')
E = le(); E['relogio']['dia'] += RM.VOLTA_ENTRE; estado.grava(E); ok, t = cmd('cumpre'); E = le()
confere(ok and E['gente'][EU]['marca']['ramo'].get('perdeu') and not E['gente'][EU]['classe'].get('apagada'), f'a segunda, dias depois, traz o lado: {t[-80:]}')
marca_ramo(E, faltas=3, avisos=[E['relogio']['dia']] * 2); E = le(); calado(RM._perder, E, EU); estado.grava(E); ok, t = cmd('cumpre')
confere(not ok and 'não volta' in t, f'quem já voltou uma vez não volta de novo: {t[:80]}')

E = toma('aguas'); cmd('agua', 'colhe'); E = le()
peca = oficio.molde('arma', 2, familia='espada'); peca = dict(peca, materia_de=next(k for k, v in __import__('materiais').MAT.items() if v.get('essencia') == 'som'))
v = ramos._voz(E, peca, 2, 'luz', 1, 'agua-pia'); txt = ramos._diz_voz(E, dict(peca, cat=2), v)
confere('quem fala no golpe é' in txt, f'arma com matéria de nome: a tela diz qual voz fala ({txt[:90]})')

print('P1.13 · o que nasce na luta e no mundo chega até o comando')
E = toma_c('ferro_partido')
if not LONGO: marca_ramo(E, prox={'ferro_partido': E['relogio']['dia']}, ult=-99); E = le()      # a curta já começa no dia da cobrança
for _ in range(31 if LONGO else 4): E = um_dia(E)
confere(not dev(E, 'ferro_partido') and not ramo(E).get('faltas'), 'ferro_partido: sem arma partida que se possa entregar, o dever não abre')
E = toma_c('arraial', 2); g1 = perto(E)[0]; a = estado.pecas(E, g1).get('arma') or next(x for k in perto(E) for x in [estado.pecas(E, k).get('arma')] if x and (g1 := k))
ap(E, ['item', a['id'], 'dur', 'soma', -a['dur'][0]]); estado.grava(E)
json.dump(dict(inicio='longe', A=[{'id': EU}, {'id': g1}], B=[dict(nome='Rato', nivel=30, veste=dict(armadura=['placa', 'Raro']))]), open(_TMP.name + '/c.json', 'w'))
calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/lr.json'); S = json.load(open(_TMP.name + '/lr.json', encoding='utf-8'))
r = fala(ato.luta_roda, E, _TMP.name + '/lr.json', [f"{S['L'][0]['nome']}: remendar o ferro de {S['L'][1]['nome']}"])
for _ in range(40):
    if 'FIM: ' in r or r.startswith('SAIU'): break
    r = fala(ato.luta_roda, E, _TMP.name + '/lr.json', [])
S = json.load(open(_TMP.name + '/lr.json', encoding='utf-8'))
confere(any('remenda o ferro de' in x for x in S['log']) or bool((S.get('ramo') or {}).get('volta_zero')), 'arraial: a arma quebrada se põe de pé na luta')
confere(E['itens']['itens'][a['id']]['dur'][0] == 0, f"arraial: acabada a luta ela volta a sucata no mundo ({E['itens']['itens'][a['id']]['dur']})")
S = luta.nova([pes('a', 'ferro_partido', 'remate')], [pes('b')], var=True, quieto=True)
op = [o for o in G.junta('luta.opcoes', S, S['L'][0]) if o['ordem'].startswith('medir o ferro de ')]
confere(bool(op) and 'medir o ferro de NOME' in ' '.join(TR.TELA['ferro_partido']) and 'medir o ferro de' in ramos.__doc__, 'o remate do Ferro Partido diz a ordem `medir o ferro de` na tela, na ajuda e nas opções')
perdeu = golpes = 0
for z in range(10):
    _R.seed(700 + z); S = luta.nova([pes('a', 'praca'), pes('a2')], [pes('b'), pes('b2')], var=True, quieto=False); S['ordens'] = S.get('ordens') or {}
    S['L'][0]['controla'] = True; calado(luta.leva, S, ['a: desafiar b'])
    S['L'][2]['cacado'] = 'a2'; calado(luta.corre, S)
    if 'aceita o desafio' in ' '.join(S['log']) and not any('não aceita' in x for x in S['log']):
        perdeu += sum(1 for x in S['log'] if x.strip().startswith(('a não se mete', 'b não se mete', 'a só tem o desafiado', 'b só tem o desafiado')))
        golpes += sum(1 for x in S['log'] if x.strip().startswith('b golpeia a'))
confere(perdeu == 0 and golpes > 0, f'os dois do desafio vão um no outro: {perdeu} vezes perdidas, {golpes} golpes do desafiado')
E = le(); ermo = next(k for k, v in E['lugares'].items() if v.get('tipo') == 'ermo' and any(E['lugares'].get(x, {}).get('pop') for x in v.get('vizinhos') or []))
confere(RM._dist(E, ermo, next(x for x in E['lugares'][ermo]['vizinhos'] if E['lugares'].get(x, {}).get('pop'))) == 1, 'o ermo está a 1 do povoado vizinho (o dever do Enraizado nasce)')
confere(all(ramos._agua_lugar(E, k) for k in TR.AGUAS), 'cada água tem lugar')
E = toma('aguas'); ap(E, ['item', next(i for i, x in E['itens']['itens'].items() if x.get('feito_por') == EU) if any(x.get('feito_por') == EU for x in E['itens']['itens'].values()) else next(iter(E['itens']['itens'])), 'feito_por', 'poe', EU]) if False else None
cmd('agua', 'colhe'); E = le(); E, iid = forja(E, 1, agua=True)
confere(bool(RM._gente_da_agua(E, EU)), f'a Água da Pia tem gente perto: o dever das Águas se pode cumprir')

print('P1.14 · a volta 3: o desafio fechado, o vencido vivo, o seu e o próximo, o ferro de reserva, o dever por guerra, a causa do fogo, a tela da escolha')
def arena(A, B, seed=1): _R.seed(seed); S = luta.nova(A, B, var=True, quieto=True, inicio='perto'); S['quieto'] = False; S['r'] = 1; G.avisa('luta.abre', S); return S, {f['nome']: f for f in S['L']}
def no_duelo(fundo=None, seed=1):
    S, N = arena([pes('a', 'praca', fundo), pes('a2')], [pes('b'), pes('b2')], seed); S.setdefault('ramo', {})['duelo'] = dict(a='a', b='b', ate=9); [f.update(x=0) for f in S['L'][:2]]; [f.update(x=1) for f in S['L'][2:]]; return S, N
S, N = no_duelo(); pv = {n: f['pv'] for n, f in N.items()}; w = lambda f: luta.arma_de(S, f)
for a_, e_ in (('a2', 'b'), ('b2', 'a'), ('a', 'b2'), ('b', 'a2')):
    for _ in range(25): luta.golpe(S, N[a_], N[e_], w(N[a_]), livre='a prova')
confere(all(N[n]['pv'] == pv[n] for n in N) and S['ramo'].get('duelo'), 'no desafio nenhum golpe de fora entra, nem sai, nem em reação, e o duelo segue')
for _ in range(25): luta.golpe(S, N['a'], N['b'], w(N['a']))
confere(N['b']['pv'] < pv['b'], 'e os dois se batem')
S, N = no_duelo(); RC = lambda f, *ac: G.primeiro('luta.recusa', S, N[f], ac)
confere(RC('a2', 'golpe', N['b']) and RC('a2', 'lanca', 'seta', 'b', None, {}) and RC('a2', 'var', 'x', 'b') and RC('a2', 'rx_prepara', 'balde', 'b', None) and RC('b2', 'rx_prepara', 'balde', 'a', None) and RC('a', 'golpe', N['b2']) and RC('a', 'rx_prepara', 'balde', 'b2', None), 'a ação de fora se recusa: golpe, feitiço, ação combinada; e a de quem está dentro contra os de fora')
confere(not RC('a', 'golpe', N['b']) and not RC('a2', 'golpe', N['b2']) is None and not RC('a2', 'fugir'), 'o golpe dos dois passa, e fugir não se barra')
vivos = mortos = 0
for z in range(30):
    S, N = no_duelo('remate', z); N['b']['pv'] = 1
    for _ in range(12):
        if N['b']['estado'] == 'pe': luta.golpe(S, N['a'], N['b'], luta.arma_de(S, N['a']))
    vivos += N['b']['estado'] == 'caido' and S['ramo'].get('venceu') == ['a', 'b']; mortos += N['b']['estado'] == 'morto'
confere(vivos >= 25 and not mortos, f'o vencido do remate cai vivo ({vivos} de 30, {mortos} mortos)')
for fundo in (None, 'remate'):
    S, N = arena([pes('a', 'bainha', fundo), pes('a2')], [pes('b'), pes('b2')]); [f.update(x=0) for f in S['L'][:2]]; [f.update(x=1) for f in S['L'][2:]]
    for n in ('b', 'b2'):
        for _ in range(40):
            p0 = N[n]['pv']; luta.golpe(S, N['a'], N[n], luta.arma_de(S, N['a']))
            if N[n]['pv'] < p0: break
        if n == 'b': N['b']['estado'] = 'caido'
    confere(N['a']['ramo']['usos'].get('dele') == ('b2' if fundo else 'b'), f"Bainha ({fundo or 'Firmada'}): caído o seu, o dele é {N['a']['ramo']['usos'].get('dele')}")
S, N = arena([pes('a', 'ferro_partido', 'remate')], [pes('b')]); ew = luta.arma_de(S, N['b']); it = S['itens'][ew['item']]; c0 = ew['cat']; m0 = ew['mult']; ramos._parte_o_ferro(S, N['a'], N['b'], ew, it); d1 = luta.arma_de(S, N['b'])
confere(it['dur'][0] == 0 and d1['cat'] == c0 - 1 and d1['mult'] < m0 and S['ramo']['quebradas'], f"a arma parte e a de reserva é uma categoria abaixo ({c0} → {d1['cat']})")

def frente(E, lid): ap(E, ['mundo', 'frentes', 'fprova', 'poe', dict(nome='O Bando da Prova', molde='bando', onde=lid, passo=1, desde=E['relogio']['dia'], ult=E['relogio']['dia'], prox=E['relogio']['dia'] + 90)]); estado.grava(E); return le()
for k in ('porta', 'arraial'):
    E = toma(k); casa = E['gente'][EU]['marca'].get('oficina_propria') or E['gente'][EU]['lugar']; ap(E, ['pessoa', EU, 'lugar', 'poe', casa]) if E['gente'][EU]['lugar'] != casa else None
    m = copy.deepcopy(E['gente'][EU]['marca']['ramo']); E['mundo'].setdefault('frentes', {}); E['mundo']['frentes'] = {'fprova': dict(nome='O Bando da Prova', molde='bando', onde=casa, passo=1)}
    mot = RM._motivo(E, EU, k, m); confere(bool(mot) and mot[3] == 'fprova', f'{k}: a guerra que chega chama'); m['guerras'] = {k: ['fprova']}
    confere(RM._motivo(E, EU, k, m) is None, f'{k}: a mesma guerra não chama duas vezes')
    for negou, quer in ((False, 0), (True, 1)):
        E = toma(k); casa = E['gente'][EU]['lugar']; h = E['relogio']['dia']
        marca_ramo(E, faltas=0, avisos=[], dev=dict(lado=k, abre=h - 9, vence=h - 1, xid=None, quem=perto(E)[0], onde=casa, alvo=casa, **({'negou': True} if negou else {}))); E = le(); calado(RM._relogio, E, EU)
        m = E['gente'][EU]['marca']['ramo']; confere(m.get('faltas', 0) == quer and not m.get('dev'), f"{k}: vencido o prazo com ele no lugar, {'quem disse não falta' if negou else 'estar lá cumpre'} ({m.get('faltas')} faltas)")
confere(set(TM_.FALTOU) == set(TR.LADOS) and all(len(v) < 90 for v in TM_.FALTOU.values()), 'os 37 dizem a falta em frase curta')
confere(all(ramos._prazo_meia(k) == (TM_.DEVERES[k]['t'] == 'cada') for k in TR.FEITOS), 'o remate só promete metade do prazo a quem tem prazo')
for carvao, alguem, causa in ((0, True, 'duas noites sem carvão'), (5, False, 'duas noites sem ninguém.'), (0, False, 'sem ninguém e sem carvão')):
    E = toma('fogo_so'); ap(E, ['pessoa', EU, 'carga.carvão', 'soma', carvao - E['gente'][EU]['carga'].get('carvão', 0)]); estado.grava(E); v0 = ramos._vigia; ramos._vigia = lambda *a: alguem; L = []
    for _ in range(2): E['relogio']['dia'] += 1; calado(ramos._vira_fogo, E, EU, L)
    ramos._vigia = v0; confere(causa in (L[-1] + '.' if L else ''), f'o fogo diz a causa certa: {L[-1:]}')
E = le(); T_ = {k: '\n'.join(ramos._antes_do_sim(E, EU, k)) for k in TR.FEITOS}
confere(all('põe contra você' in t and 'Três faltas' in t for t in T_.values()) and all(TR.SEGUNDA_VOZ in T_[k] for k in ('aguas', 'fogo_so')) and 'de carvão' in T_['fogo_so'] and T_['aguas'].count('\n   ') >= 4, 'a tela antes do sim: o inimigo, as três faltas, a segunda voz, o carvão que há, as águas uma por linha')
_R.seed(9); S = luta.nova([pes('a'), pes('a2')], [pes('b')], var=True, quieto=True); S['mundo'] = True; S.pop('ramo_ha', None); S['_lanca'] = dict(fonte=None, forcado=True); G.avisa('luta.lancou', S, S['L'][0], 'seta', None)
confere((S.get('ramo') or {}).get('sangrou') == {'a': True}, 'quem não é de lado nenhum e lança no osso: a luta guarda, mesmo com os elementos ligados')
ruins = []      # a lição de quem perdeu o lado vale em todos os lados: depois dela o lado chama
for k in TR.FEITOS:
    E = zero(k); q = perto(E)[0]; ap(E, ['pessoa', q, 'marca.ramos_velhos', 'poe', [k]], *gente.lembra(E, q, EU, 'ajudou', 5, ajudou=True)); estado.grava(E)
    if RM.fez(E, EU, k)[0]: continue
    ok, t = cmd('licao', q); E = le()
    if not ok or not RM.fez(E, EU, k)[0]: ruins.append((k, t[:90]))
confere(not ruins, f'a lição abre os 37 ({ruins[:3]})')
solto_()

print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s')
for f in FALHAS: print('  -', f)
sys.exit(1 if FALHAS else 0)
