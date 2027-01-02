#!/usr/bin/env python3
"""provas_ramos_oficio.py — a segunda leva dos lados de quem forja e veste (letra, frio, pele), numa CÓPIA do save (e o molde). O save não é tocado.
Uso: python3 provas_ramos_oficio.py              (a prova curta)
     python3 provas_ramos_oficio.py forca [N]    (a condição e a pele na luta, N lutas por célula)
     python3 provas_ramos_oficio.py tempera      (P1.5: Águas contra Fogo Só contra ninguém, 20 sementes de um ano: uma CONTA sobre os custos do código, não o jogo rodado)"""
import contextlib, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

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


import luta, pessoas, ganchos as G, ramos, tabelas_ramos as TR, ramos_oficio as RO, ramos_mundo as RM, tabelas_ramos_oficio as TO
G.carrega(); G.registra_banco()
TO_FEITOS = TO.FEITOS

_TMP = tempfile.TemporaryDirectory(prefix='provas_oficio_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
import estado, ato, itens, oficio, etapa_variedade, materiais, regiao, caca, agora, gente, mercado
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
if os.path.abspath(getattr(estado, 'PASTA', PASTA)) != os.path.abspath(PASTA): sys.exit('a prova não está na cópia: parei.')

E = calado(estado.carrega)
V_ANTES = set(estado.valida(E))
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos'))
EU = estado.eu(E); estado.grava(E); BYTES = pickle.dumps(estado.carrega())


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def limpo():
    E = pickle.loads(BYTES); estado.da_etapa_registra(E); estado.grava(E); return E
def le(): return calado(estado.carrega)


def descansa():
    E = le(); p = E['gente'][EU]
    if p.get('estado') == 'vivo': p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; estado.grava(E)


def cmd(*c):
    """o comando como o jogador o digita, lendo e gravando a cópia"""
    b = io.StringIO(); descansa()
    try:
        with contextlib.redirect_stdout(b): ramos.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)


CLASSE = {'molde_rua': 'mestre_molde', 'molde_quebrado': 'mestre_molde', 'condicao': 'riscador', 'raspa': 'riscador', 'neve': 'ferreiro_frio', 'calor_alheio': 'ferreiro_frio', 'pele_inteira': 'curtidor', 'pano_velho': 'curtidor'}
CONTA = {'v:gravacoes': 3, 'consertos': 5, 'obra_inverno': 2, 'desfez': 1, 'veste_sua_caca': 3, 'veste_refeita': 3, 'ensinou': 1, 'sem_repetir': 3}


def toma(lado, degrau=1, fundo=None):
    E = limpo()
    ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': CLASSE[lado], 'via': 'mestre'}])
    ap(E, ['pessoa', EU, 'classe', 'degrau', 1], ['pessoa', EU, 'marca.ramo_conta', 'poe', dict(CONTA)])
    estado.grava(E)
    ok, t = cmd('escolhe', lado, 'sim')
    if not ok: confere(False, f'escolhe {lado}: {t}')
    if degrau == 2:
        E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E)
        if fundo:
            ok, t = cmd('plena', fundo, 'sim')
            if not ok: confere(False, f'plena {lado}: {t}')
    return le()


def veste_(E, iid, uso):
    ap(E, *[['item', i, 'uso', 'poe', None] for i, it in list(E['itens']['itens'].items()) if it.get('dono') == EU and it.get('uso') == uso and i != iid], ['item', iid, 'uso', 'poe', uso])


def poe_item(E, tipo, cat, dono=None, uso=None, **k):
    it = itens.item(tipo, cat, dono=dono or EU, **k); antes = set(E['itens']['itens'])
    ap(E, ['item', 'nasce', it]); iid = next(iter(set(E['itens']['itens']) - antes))
    if uso: veste_(E, iid, uso)
    return iid


def luta_real(B, A_extra=(), noite=False, telas=False):
    """a luta pela porta do jogo: ato.luta_nova, agora.linhas e ato.luta_roda até o fim. Devolve (a luta montada, a tela, a luta no fim)"""
    E = le()
    if noite:
        while E['relogio']['bloco'] != 5: ap(E, ['relogio', 1])
        estado.grava(E)
    c = os.path.join(_TMP.name, 'c.json'); l = os.path.join(_TMP.name, 'l.json')
    json.dumps({}); open(c, 'w', encoding='utf-8').write(json.dumps(dict(inicio='colado', A=[{'id': EU}] + list(A_extra), B=B), ensure_ascii=False))
    if os.path.exists(l): os.remove(l)
    sit = luta.situacao
    if not telas: luta.situacao = lambda *a, **k: ''      # só o desenho da situação (que ensaia os próximos golpes) é poupado; a luta é a mesma
    try:
        t = calado(ato.luta_nova, E, c, l); estado.grava(E)
        if str(t).startswith('SAIU'): return None, t, None
        arq = ato._arq_luta(l); S0 = json.load(open(arq, encoding='utf-8')); tela = '\n'.join(agora.linhas(S0)) if telas else ''; S = S0
        return _roda(l, arq, S0, tela, S)
    finally: luta.situacao = sit


def _roda(l, arq, S0, tela, S):
    for i in range(40):
        if S['fim']: break
        E = le(); x = calado(ato.luta_roda, E, l, []); estado.grava(E)
        if str(x).startswith('SAIU'): return S0, x, None
        S = json.load(open(arq, encoding='utf-8'))
        if i == 0: S0 = json.load(open(arq, encoding='utf-8'))      # os ganchos de abertura correm na primeira rodada
    return S0, tela, S


def vivo_de_novo():
    E = le(); p = E['gente'][EU]; p['pv'] = estado.pv_max(p); p['feridas'] = []; estado.grava(E); return E


def gente_aqui(E, n=1):
    return [k for k, g in sorted(E['gente'].items()) if k != EU and g['estado'] == 'vivo' and g['lugar'] == E['gente'][EU]['lugar'] and (g.get('idade') or 25) >= 20][:n]


def limpa_valida(E, quando):
    v = [x for x in estado.valida(E) if x not in V_ANTES]; confere(not v, f'estado.valida sem nada novo depois de {quando}' + (f': {v[:2]}' if v else ''))


def carga(E, **k): ap(E, *[['pessoa', EU, 'carga.' + a.replace('_', ':'), 'soma', n] for a, n in k.items()])
@contextlib.contextmanager
def dado_da_raspa():
    """a raspa rola pelo acaso do mundo (semente e dia): aqui o dado fica baixo, para medir o que acontece quando sai (a chance dita é a rolada: a mesma função)"""
    era = estado.sorte
    estado.sorte = lambda E, k: type('D', (), {'random': lambda s: 0.0})() if k.startswith('ramos|raspa|') else era(E, k)
    try: yield
    finally: estado.sorte = era


def ate_parar(*c):
    """o trabalho que o corpo interrompe continua: descansa e repete o comando, como a tela manda"""
    for _ in range(4):
        ok, t = cmd(*c)
        if 'Parou em' not in t: break
        E = le(); x = E['gente'][EU]; x['corpo']['fome'] = x['corpo']['sono'] = x['corpo']['cansaco'] = 0; estado.grava(E)
    return ok, t


def dia(E, n):
    """anda n dias do mundo de verdade (a virada roda), com o personagem alimentado"""
    for _ in range(n):
        p = E['gente'][EU]
        p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; p['pv'] = estado.pv_max(p)
        calado(ato.passa, E, EU, 6, 'servico', para=False, dorme=True, texto='passa o dia')
    return E


def duelo_ganho(a, b, N):
    _R.seed(5); return luta.duelos(a, b, N, var=True)[0]


def forca(N):
    import tabelas_ramos_oficio as TO_
    print(f'força · a condição na arma (noite, no escuro) contra a mesma sem, {N} lutas (erro ±{int(100 / N ** .5) + 1}); teto 5')

    def pes(n, cond=False, cat=2, pele=False, nv=20):
        p = pessoas.veste(pessoas.padrao(n, nv, molde='guerreiro'), arma=('espada', cat), armadura=('couro', cat))
        if cond: p['ofi'] = dict(cond={p['equip']['arma'].get('id'): dict(k='noite', alvo=None)}); p['da_var'] = ['ofi']
        if pele: p['ofi'] = dict(pele='lobo'); p['da_var'] = ['ofi']
        return p
    for cat, nv in ((1, 18), (2, 28), (3, 40)):
        def um(c): return duelo_ganho(lambda: [pes('a', c, cat, nv=nv)], lambda: [pes('b', False, cat, nv=nv)], N)
        def noite(c):
            _R.seed(5); return luta.duelos(lambda: [pes('a', c, cat, nv=nv)], lambda: [pes('b', False, cat, nv=nv)], N, var=True, tempo=['escuro'])[0]
        d = noite(True) - noite(False); confere(d <= 5 + 100 / N ** .5, f'categoria {cat + 1}, dentro da condição: {d:+}')
        f = um(True) - um(False); confere(f < 2, f'categoria {cat + 1}, fora da condição (a resposta): {f:+}')
    print('  pele de lobo num de dois, contra dois lobos e contra dois javalis:')
    for esp in ('lobo', 'javali'):
        def g(pele): return duelo_ganho(lambda: [pes('a0', pele=pele, nv=8, cat=1), pes('a1', nv=8, cat=1)], lambda: [{'nome': f'{esp} {i}', 'nivel': 0, 'bicho': esp} for i in range(2)], N)
        d = g(True) - g(False); confere(d <= 5 + 100 / N ** .5, f'{esp}: {d:+}')


# =====================================================================================================
# P1.5: Águas contra Fogo Só
# =====================================================================================================
def tempera(sementes=20):
    import mercado, tabelas_oficio as O
    import ramos as R_
    E = limpo(); lid = E['gente'][EU]['lugar']; L = E['lugares']

    def estrada(a):
        c = regiao.caminho(E, lid, a) if a != lid else []
        return None if c is None else sum(L[e]['longe'] for e, _ in c)

    def viagem_ate(agua):
        """blocos só de ida até a água"""
        k = TR.AGUAS[agua][1]
        if agua == 'pia': return 0 if L[lid].get('santuario') else min((estrada(v) for v, x in L.items() if x.get('santuario') and estrada(v) is not None), default=None)
        if k not in L: return None
        if L[k].get('pop'): return estrada(k)
        vil = [(estrada(v) + caca.longe(E, k)) for v in L[k].get('vizinhos') or [] if (L.get(v) or {}).get('pop') and estrada(v) is not None]
        return min(vil, default=None)
    D = {a: viagem_ate(a) for a in TR.AGUAS}; D = {a: d for a, d in D.items() if d is not None}
    print('  blocos de ida até cada água, saindo de casa:', D)
    preco = {0: O.preco(0), 1: O.preco(1), 2: O.preco(2)}; blocos = {c: O.blocos_da_obra(c, 'acaso', None) for c in (0, 1, 2)}
    carvao = mercado.preco(E, lid, 'carvão:0') if 'carvão:0' in L[lid].get('estoque', {}) else mercado.preco(E, lid, 'carvão')
    carvao = carvao[0] if isinstance(carvao, tuple) else carvao
    print(f'  carvão a {carvao} de prata; obras {preco} de prata, {blocos} blocos; 4 blocos pesados de trabalho por dia')
    DIA = 4

    def ano(qual, seed, sem_pia=False, vale_carvao=carvao):
        r = random.Random(seed); dia_ = 0; usado = 0; valor = 0; gasto_prata = 0; barril = None; pia_dia = -99; prox_dever = 91; devidos = []; prox_panela = None
        aberturas = []
        def gasta(n):
            nonlocal dia_, usado
            while n > 0:
                k = min(n, DIA - usado); usado += k; n -= k
                if usado >= DIA: dia_ += 1; usado = 0
        while dia_ < 364:
            cat = r.choices((0, 1, 2), (2, 5, 3))[0]
            est = ['primavera', 'verão', 'outono', 'inverno'][dia_ // 91 % 4]
            if qual == 'fogo_so' and est == 'inverno' and (prox_panela is None or dia_ >= prox_panela): gasta(1); prox_panela = dia_ + 14; aberturas.append(dia_)
            gasta(blocos[cat])
            if qual == 'aguas' and cat >= 1:
                if not barril or barril[0] <= 0 or barril[1] < dia_:
                    op = []
                    for a, d in D.items():
                        if a == 'degelo' and est not in ('inverno', 'primavera'): continue
                        if a == 'brejo' and est == 'inverno': continue
                        if a == 'charneca' and r.random() > 0.3: continue
                        if a == 'pia':
                            if sem_pia: continue
                            espera = max(0, pia_dia + 28 - dia_)
                        else: espera = 0
                        vai = 2 * d + (2 if a in ('salmoura', 'brejo') else 1)
                        usos = min(R_.BARRIL, 1 + max(R_.BARRIL_DIAS, TR.AGUAS[a][4]) * DIA // max(1, blocos[1] + blocos[2]))
                        op.append(((vai + espera * DIA) / usos, vai, espera, a))
                    if not op: dia_ = 999; break
                    _, vai, espera, a = min(op)
                    if espera: gasta(espera * DIA)      # a obra espera a água: é o que o código faz
                    gasta(vai)
                    if a == 'pia': pia_dia = dia_
                    barril = [R_.BARRIL, dia_ + max(R_.BARRIL_DIAS, TR.AGUAS[a][4])]
                barril[0] -= 1
            if dia_ >= 364: break
            valor += preco[cat]
            if qual == 'aguas' and dia_ >= prox_dever and cat >= 1:      # o dever: uma obra Incomum ou maior DADA
                valor -= preco[cat]; prox_dever = dia_ + 91; aberturas.append(dia_)
        if qual == 'fogo_so': gasto_prata = 364 * vale_carvao
        return valor - gasto_prata, aberturas

    for nome, extra in (('com a Pia em casa', {}), ('sem a Pia (sacerdote não deixa)', dict(sem_pia=True))):
        V = {q: [] for q in ('nenhum', 'aguas', 'fogo_so')}; junto = []
        for s in range(sementes):
            for q in V:
                v, ab = ano(q, s, **extra); V[q].append(v)
                junto += [b - a for a, b in zip(ab, ab[1:]) if q == 'aguas' and b - a < 14]
        m = {q: sum(x) / len(x) for q, x in V.items()}
        dif = abs(m['aguas'] - m['fogo_so']) / max(m['aguas'], m['fogo_so'])
        print(f"  {nome}: sem lado {m['nenhum']:.0f} · Águas {m['aguas']:.0f} ({100 * m['aguas'] / m['nenhum']:.0f}%) · Fogo Só {m['fogo_so']:.0f} ({100 * m['fogo_so'] / m['nenhum']:.0f}%) · diferença {100 * dif:.1f}%")
        confere(dif < 0.15 and m['aguas'] <= 1.15 * m['nenhum'] and m['fogo_so'] <= 1.15 * m['nenhum'], f'P1.5 {nome}: menos de 15% entre os dois, e nenhum acima de 1,15 de quem não escolheu')
        confere(not junto, f'P1.5 {nome}: nenhum dever das Águas a menos de 14 dias do outro')


if len(sys.argv) > 1 and sys.argv[1] in ('forca', 'tempera'):
    forca(int(sys.argv[2]) if len(sys.argv) > 2 else 2000) if sys.argv[1] == 'forca' else tempera()
    print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s'); sys.exit(1 if FALHAS else 0)


# ---------- as provas ----------
print('P0 · listas e o dado')
confere(all(k in TR.FEITOS and k in TR.TELA and k in __import__('tabelas_ramos_mundo').FEZ and k in __import__('tabelas_ramos_mundo').DEVERES for k in TO_FEITOS), 'os 8 lados ligados, com tela, FEZ e dever')
confere(all(p in TR.PARES_FEITOS for p in ('molde', 'letra', 'frio', 'pele')), 'molde, letra, frio e pele se perguntam')


def umas_lutas():
    out = []; _R.seed(3)
    for i in range(40):
        a = [pessoas.veste(pessoas.padrao(f'a{j}', 20, molde='guerreiro'), arma=('espada', 2), armadura=('couro', 2)) for j in range(2)]
        S = luta.nova(a, [{'nome': f'lobo {j}', 'nivel': 0, 'bicho': 'lobo'} for j in range(3)], var=True, quieto=False)
        calado(luta.corre, S); out.append((list(S['log']), [f['pv'] for f in S['L']]))
    return out


com = umas_lutas(); guarda = {k: list(v) for k, v in G._REG.items()}
for k in list(G._REG): G._REG[k] = [x for x in G._REG[k] if x[-1].__module__ != 'ramos_oficio']
sem = umas_lutas(); G._REG.clear(); G._REG.update(guarda)
confere(com == sem, '40 lutas sem lado nenhum: log e PV iguais com e sem os ganchos desta leva')

print('P1 · a Condição')
E = toma('condicao'); P = E['gente'][EU]
confere(ramos.lado(P) == 'condicao', 'escolhe condicao pelo comando')
iid = poe_item(E, 'arma', 2, familia='espada', uso='arma'); estado.grava(E)
ok, t = cmd('condicao', iid, 'noite'); confere(ok and 'Confirme' in t, f'condicao sem sim só conta: {t[:80]}')
ok, t = cmd('condicao', iid, 'noite', 'sim'); E = le(); confere(ok and RO._reg(E, iid).get('cond', {}).get('k') == 'noite', f'grava: {t[:80]}')
ok, t = cmd('condicao', iid, 'defende', 'sim'); confere(not ok and 'não sai' in t, f'uma por peça: {t[:60]}')
E = le(); F = estado.lutador(E, EU)
confere(F.get('ofi', {}).get('cond', {}).get(iid, {}).get('k') == 'noite', 'a condição chega à ficha de luta pelo registro da peça')


def luta_com(F, tempo=()):
    S = luta.nova([F], [pessoas.veste(pessoas.padrao('b', 10, molde='guerreiro'), arma=('espada', 1))], var=True, quieto=True, tempo=list(tempo))
    f = S['L'][0]; G.avisa('luta.abre', S) if 'ofi' not in S else None
    return S, f


import copy
fraco = [dict(nome='Rato', nivel=8, veste=dict(arma=['adaga', 'Comum'], armadura=['couro', 'Comum']))]
S0, tela, _ = luta_real(copy.deepcopy(fraco), noite=True, telas=True); f = S0['L'][0]
confere(f.get('ofi', {}).get('cond', {}).get(iid, {}).get('k') == 'noite' and 'escuro' in (S0.get('tempo') or []), 'luta de noite por ato.luta_nova: a condição está na luta')
confere(G.soma('luta.fixo', S0, f, 'acerto', f['arma'], S0['L'][1]) >= 2 and 'ORDENS DE AGORA' in tela, '  dentro: +2 no acerto, e a tela da luta abre')
vivo_de_novo(); E = le(); ap(E, ['relogio', (7 - E['relogio']['bloco']) % 6 or 6]); estado.grava(E)
S0, tela, _ = luta_real(copy.deepcopy(fraco)); f = S0['L'][0]
confere(G.soma('luta.fixo', S0, f, 'acerto', f['arma'], S0['L'][1]) == 0 and not f['arma'].get('efeitos') and f['arma']['item'] in f.get('av', {}).get('calada', []), 'de dia (a resposta): nada no acerto, sem efeito, essência calada')
vivo_de_novo()
venda = lambda E, a: G.primeiro('venda.recusa', E, EU, iid, a)
E = le(); quem = next(k for k, g in E['gente'].items() if k != EU and g['estado'] == 'vivo' and g['lugar'] == E['gente'][EU]['lugar'] and (g.get('idade') or 25) >= 20)
confere('leia a condição' in str(venda(E, quem)), 'dever: não se entrega sem ler'); confere('loja' in str(venda(E, E['gente'][EU]['lugar'])), 'a loja não leva peça com condição')
ok, t = cmd('condicao', 'diz', iid, quem); E = le(); confere(ok and venda(E, quem) is None, f'lida a condição, entrega-se: {t[:70]}')
ok, t = cmd('condicao', 'cala', iid, quem, 'sim'); E = le(); confere(ok and ramos.atual(E, EU).get('faltas') == 1, 'calar de propósito é falta')
confere(G.primeiro('obra.recusa', E, EU, dict(tipo='gravar', item=iid)) is not None, 'fecha: peça com condição não recebe encanto'); limpa_valida(E, 'a condição')
E = toma('condicao', 2, 'remate'); iid = poe_item(E, 'arma', 2, familia='espada', uso='arma'); estado.grava(E); cmd('condicao', iid, 'noite', 'sim')
E = le(); ap(E, ['relogio', (7 - E['relogio']['bloco']) % 6 or 6]); estado.grava(E)
S0, tela, S = luta_real(copy.deepcopy(fraco)); E = le()
confere(bool(S and S['fim']) and materiais.vista(E, E['itens']['itens'][iid]).get('gasto'), 'remate: um golpe fora da condição, numa luta de verdade, cala a peça para sempre')

print('P2 · a Raspa')
E = toma('raspa'); nome_mat = next(n for n, r in materiais.MAT.items() if r.get('defeito') and r.get('cat') == 1 and r.get('base') == 'metal')
iid = poe_item(E, 'arma', 1, familia='espada', materia_de=nome_mat); estado.grava(E)
confere(G.primeiro('obra.recusa', E, EU, dict(tipo='gravar', item=iid)) is not None, 'fecha: não grava mais nada')
ok, t = cmd('raspa', iid, 'defeito'); confere(ok and '%' in t, f'diz a chance: {t[:90]}')
saiu = False
with dado_da_raspa(): ok, t = ate_parar('raspa', iid, 'defeito', 'sim'); E = le()
saiu = ok and 'Saiu:' in t
confere(saiu and materiais.vista(E, E['itens']['itens'][iid]).get('ramo', {}).get('tirado') == 'defeito' and materiais.dose(materiais.vista(E, E['itens']['itens'][iid])) == 0, f'o defeito sai (dose 0): {t[:60]}')
limpa_valida(E, 'a raspa')
# a raspagem pedida que não sai: o trabalho feito cumpre o dever, e a mesma peça não volta a ser pedida antes de 28 dias
E = toma('raspa'); q_ = next(k for k, x in sorted(E['gente'].items()) if x.get('lugar') == E['gente'][EU]['lugar'] and k != EU and x.get('estado') == 'vivo' and (x.get('idade') or 25) >= 20)
iid = poe_item(E, 'arma', 1, familia='espada', materia_de=nome_mat); ap(E, ['item', iid, 'dono', 'poe', q_]); x_ = RO.a_raspar(E, EU, q_)
confere(bool(x_) and x_[0]['id'] == iid and iid in RO._motivo(E, EU, 'raspa')[1] + iid * (RO.a_raspar(E, EU)[0]['id'] != iid), f"o pedido diz a peça e o comando: {RO._motivo(E, EU, 'raspa')[1][:120]}")
m = RM._atual(E, EU); m['dev'] = dict(lado='raspa', abre=1, vence=E['relogio']['dia'] + 7, quem=q_, onde=E['gente'][EU]['lugar'], alvo=E['gente'][EU]['lugar']); ap(E, RM._poe_ramo(EU, m)); confere(iid in RM._com(E, EU, 'raspa'), 'a tela do dever diz a peça'); estado.grava(E)
ch_ = RO._chance_raspa; RO._chance_raspa = lambda *a: 0.0
try: ok, t = ate_parar('raspa', iid, 'defeito', 'sim')
finally: RO._chance_raspa = ch_
E = le(); m = RM._atual(E, EU); confere(ok and 'Não saiu' in t and not m.get('dev') and not m.get('faltas') and RO.a_raspar(E, EU, q_) is None, f'não saiu, o dever está cumprido, e ele não pede a mesma peça: {t[:120]}')
E = toma('raspa', 2, 'remate'); iid = poe_item(E, 'arma', 1, familia='espada'); iid2 = poe_item(E, 'arma', 1, familia='adaga')
ap(E, ['item', iid, 'encanto', 'grava', dict(feitico=next(k for k, v in __import__('tabelas').FEITICOS.items() if v['grau'] == 1), grau=1, feito_por=EU, dia=E['relogio']['dia'])]); estado.grava(E)
with dado_da_raspa(): ok, t = ate_parar('raspa', iid, 'encanto', 'sim'); E = le()
confere(not E['itens']['itens'][iid].get('encantos') and RO._carrega(E, EU), f'tira o encanto e fica na mão: {t[:80]}')
F = estado.lutador(E, EU); confere(F.get('ofi', {}).get('leva'), 'quem carrega o tirado: −1 de Defesa na luta (a conta da ficha)')
ok, t = cmd('raspa', iid2, 'encanto', 'sim'); confere(not ok, f'uma coisa de cada vez: {t[:70]}')
ok, t = cmd('raspa', 'poe', iid2); E = le(); confere(ok and E['itens']['itens'][iid2].get('encantos') and not RO._carrega(E, EU), f'remate: põe noutra peça: {t[:60]}')
limpa_valida(E, 'a raspa com remate')

print('P3 · a Obra de Neve')


def ate_estacao(E, q):
    while estado.estacao(E) != q: ap(E, ['relogio', 6])
    return E


E = toma('neve'); confere(estado.estacao(E) == 'primavera', 'o save está na primavera')
confere('degelo' in str(G.primeiro('obra.recusa', E, EU, dict(tipo='forjar', oficio='forja', peca={}))), 'fecha: na primavera não se abre obra de forja')
ok, t = cmd('neve', 'arma', 'Incomum', 'familia=espada', 'sim'); confere(not ok and 'inverno' in t, f'fora do inverno: {t[:60]}')
E = ate_estacao(E, 'inverno'); P = E['gente'][EU]; P.setdefault('maestria', {})['forja'] = max(4, P.get('maestria', {}).get('forja', 0)); estado.grava(E)
metal = dict(E['gente'][EU].get('carga', {}))
ok, t = cmd('neve', 'arma', 'Incomum', 'familia=espada'); confere(ok and 'NÃO SE VENDE' in t and not RO._obras_neve(le(), EU), f'antes de fazer, a tela diz que não se vende: {t[:60]}')
ok, t = cmd('neve', 'arma', 'Incomum', 'familia=espada', 'sim'); E = le(); neves = RO._obras_neve(E, EU)
confere(ok and neves and E['gente'][EU].get('carga', {}) == metal, f'abre sem matéria nenhuma: {t[:90]}')
if neves:
    oid = neves[0]['id']
    for i in range(6):
        if oid not in E['itens'].get('obras', {}): break
        p = E['gente'][EU]; p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; estado.grava(E); calado(oficio.continua, E, EU, oid); estado.grava(E); E = le()
    feitas = [i for i, it in E['itens']['itens'].items() if it.get('feito_por') == EU and RO._reg(E, i).get('derrete')]
    confere(bool(feitas), 'a obra fecha e a peça diz o dia em que derrete')
    if feitas:
        iid = feitas[0]; it = E['itens']['itens'][iid]
        v = materiais.vista(E, it); confere(('gelo' in [e for e, *_ in __import__('essencias').da_peca(v)]) or v.get('tempera') == 'gelo', 'nasce com voz de gelo')
        quem = gente_aqui(E)[0]
        E2 = le(); st = pickle.dumps(E2); vm = calado(mercado.vender_peca, E2, EU, iid); confere('só se dá' in str(vm), f'porta 1, a loja, pelo comando de venda: {str(vm)[:90]}')
        portas = {'pessoa/encomenda/feira': quem, 'leilão e praça': E2['gente'][EU]['lugar']}
        confere(all('só se dá' in str(G.primeiro('venda.recusa', E2, EU, iid, v)) for v in portas.values()), 'porta 2: toda porta do ponto venda.recusa recusa')
        import encomendas, reinos_leis, reacoes, forja_alta, casos
        confere(encomendas.serve(E2, EU, iid) is not None, 'porta 3: encomenda não leva')
        t1 = str(calado(reinos_leis._penhor_teto, E2, EU, 'peca:' + iid)); confere('derrete' in t1, f'porta 4: não serve de penhor no cordão: {t1[:60]}')
        t2 = reacoes._fiado_ef(E2, EU, E2['itens']['itens'][iid], quem, 1); confere(t2[0] is None and 'só se dá' in t2[1], 'porta 5: o fiado com a palavra não aceita')
        confere('só se dá' in str(calado(__import__('unica_gente').vendavel, E2, EU, iid, quem)), 'porta 6: as vendas das únicas (leilão, corda, medida)')
        prata = E2['gente'][EU]['moedas']
        with RO.presente(iid): confere('diga o dia' in str(G.primeiro('venda.recusa', E2, EU, iid, quem)), 'dever: dar sem dizer o dia não passa')
        ok, t = cmd('neve', 'diz', iid, quem); E = le()
        adulto = next(k for k in gente_aqui(E, 9) if E['gente'][k].get('papel') != 'criança'); ok, t = cmd('neve', 'diz', iid, adulto); E = le()
        import nome_lamina
        dado = calado(nome_lamina.da, E, EU, adulto, iid); estado.grava(E); E = le()
        confere(E['itens']['itens'][iid]['dono'] == adulto and E['gente'][EU]['moedas'] == prata, f'de presente, pelo caminho de gente.py dar: passa, sem prata ({str(dado)[:60]})')
        ap(E, ['item', iid, 'uso', 'poe', None], ['item', iid, 'dono', 'poe', EU]); estado.grava(E); E = le()
        veste_(E, iid, 'arma'); estado.grava(E); S0, _, _ = luta_real([dict(nome='Rato', nivel=5, veste=dict(arma=['adaga', 'Comum'], armadura=['couro', 'Comum']))]); vivo_de_novo(); E = le(); F = S0['L'][0]
        confere(F.get('ofi', {}).get('neve') == [iid], 'a peça de neve está na luta de verdade')
        for i in range(3): G.passa('luta.feitico', 4, S0, S0['L'][1], F, 'seta', 'fogo')
        confere(['item', iid, 'some'] in G.junta('luta.volta', E, S0, F, EU, []), 'resposta: três golpes de fogo (pelo ponto do feitiço) derretem')
        d = RO._reg(E, iid)['derrete']; snap = pickle.dumps(E)
        ap(E, ['relogio', (d - E['relogio']['dia']) * 6]); estado.grava(E); E = dia(le(), 1); confere(iid not in E['itens']['itens'], 'resposta: no 1º dia da primavera a obra some, na virada de verdade')
        limpa_valida(E, 'o degelo')
        E = pickle.loads(snap); estado.grava(E); E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E); cmd('plena', 'remate', 'sim')
        ok, t = cmd('neve', 'guarda', iid); E = le(); confere(ok and RO._reg(E, iid)['derrete'] == d + 364, f'remate: uma dura um ano a mais: {t[:60]}')

print('P4 · o Calor Alheio')
E = toma('calor_alheio')
com_voz = next(n for n, r in materiais.MAT.items() if r.get('cat') == 2 and r.get('base') == 'metal' and r.get('essencia') == 'fogo') if any(r.get('cat') == 2 and r.get('base') == 'metal' and r.get('essencia') == 'fogo' for r in materiais.MAT.values()) else next(n for n, r in materiais.MAT.items() if r.get('cat') == 2 and r.get('base') == 'metal')
a = poe_item(E, 'arma', 2, familia='espada', materia_de=com_voz); b = poe_item(E, 'arma', 2, familia='adaga'); estado.grava(E)
confere(G.primeiro('prato.recusa', E, EU, 'caldo') is not None, 'fecha: o prato quente não faz nada')
ok, t = cmd('calor', a, 'para', b); confere(ok and 'Confirme' in t, f'conta antes: {t[:100]}')
dm = E['itens']['itens'][a]['dur'][1]
for _ in range(4):
    ok, t = cmd('calor', a, 'para', b, 'sim'); E = le()
    if 'calou' in t or not ok: break
confere(ok and materiais.vista(E, E['itens']['itens'][a]).get('gasto') and E['itens']['itens'][a]['dur'][1] == dm - dm // 2 and (materiais.vista(E, E['itens']['itens'][b]).get('tempera') == materiais.MAT[com_voz]['essencia']), f'a que deu cala e perde metade; a outra ganha a voz: {t[:60]}')
ok, t = cmd('calor', a, 'para', b, 'sim'); confere(not ok, f'peça calada não dá (a resposta): {t[:60]}')
quem = next(k for k, g in E['gente'].items() if k != EU and g['estado'] == 'vivo' and g['lugar'] == E['gente'][EU]['lugar'] and (g.get('idade') or 25) >= 20)
ap(E, ['pessoa', quem, 'marca.u_doente', 'poe', dict(desde=E['relogio']['dia'], dano=1)]); estado.grava(E)
m = ramos.atual(E, EU); m['prox'] = {'calor_alheio': E['relogio']['dia']}; m['ult'] = -99; ap(E, ramos.poe_ramo(EU, m)); estado.grava(E)
E = dia(E, 1); estado.grava(E)
ok, t = cmd('dever'); E = le(); d = ramos.atual(E, EU).get('dev')
confere(bool(d) and d['lado'] == 'calor_alheio', f'o dever vem da febre que existe no mundo: {t[:120]}')
if d:
    ok, t = cmd('cumpre'); E = le(); confere(ok and not ramos.atual(E, EU).get('dev'), f'cumpre pelo comando: {t[:60]}')
limpa_valida(E, 'o calor')
E = toma('calor_alheio', 2, 'remate'); quem = next(k for k, g in E['gente'].items() if k != EU and g['estado'] == 'vivo' and g['lugar'] == E['gente'][EU]['lugar'] and (g.get('idade') or 25) >= 20)
ap(E, ['pessoa', quem, 'marca.u_doente', 'poe', dict(desde=E['relogio']['dia'], dano=1)]); estado.grava(E)
ok, t = cmd('calor', 'tira', quem, 'sim'); E = le(); confere(ok and not E['gente'][quem]['marca'].get('u_doente') and E['gente'][EU]['marca'].get('anos_a_mais') == 1, f'remate: tira a febre por 1 ano: {t[:60]}')

print('P5 · a Pele Inteira')
E = toma('pele_inteira'); P = E['gente'][EU]
peca = oficio.molde('armadura', 1, material='couro')
confere('há até 7 dias' in str(G.primeiro('obra.recusa', E, EU, dict(tipo='forjar', oficio=oficio.oficio_de(peca), peca=peca))), 'fecha: sem carcaça fresca não corta couro')


def cacada(*c):
    b = io.StringIO(); descansa()
    try:
        with contextlib.redirect_stdout(b): caca.main(list(c))
        return True, b.getvalue()
    except SystemExit as e: return False, str(e.code)


def ida_ao_ermo():
    """sai para caçar pelo comando até haver um bicho à frente; devolve (ermo, espécie)"""
    E = le(); viz = [k for k in E['lugares'][E['gente'][EU]['lugar']].get('vizinhos') or [] if caca.bichos_de(E, k)]
    for i in range(8):
        E = le()
        if caca.saida(E['gente'][EU]): cacada('volta')
        cacada('sair', viz[i % len(viz)], 'blocos=4'); E = le(); sd = caca.saida(E['gente'][EU])
        if sd and sd.get('encontro'): return sd['ermo'], sd['encontro']['especie']
    return None, None


ermo, esp0 = ida_ao_ermo(); cacada('atacar', 'inicio=colado')
for i in range(30):
    E = le(); sd = caca.saida(E['gente'][EU])
    if not sd or RO._carcaca(E, EU): break
    ok, t = cacada('luta', 'grupo: atacar')
    if not ok: cacada('luta')
cacada('volta'); E = le(); caiu = RO._carcaca(E, EU)
confere(bool(caiu), f'o despojo de uma caçada de verdade ({esp0} {ermo}) anota o bicho morto: {caiu}')
ap(E, ['relogio', 6]); ap(E, ['mundo', 'oculto', f'ramos/carcaca/{EU}', 'poe', [['lobo', E['relogio']['dia']]]]); estado.grava(E)
confere(RO._carcaca(E, EU) == 'lobo', '(para a obra, a carcaça é de lobo)')
confere(G.primeiro('obra.recusa', E, EU, dict(tipo='forjar', oficio=oficio.oficio_de(peca), peca=peca)) is None, 'com a carcaça fresca, corta')
of = oficio.oficio_de(peca); P.setdefault('maestria', {})[of] = max(8, P.get('maestria', {}).get(of, 0)); mat = oficio.materia_da_obra(E, EU, peca); ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in mat.items()]); estado.grava(E)
antes = set(E['itens']['itens'])
for i in range(6):
    p = E['gente'][EU]; p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; estado.grava(E)
    if not E['itens'].get('obras'): O_ULT = str(calado(oficio.forjar, E, EU, peca))
    elif next(iter(E['itens']['obras'].values())).get('dados'): O_ULT = str(calado(oficio.fecha, E, EU, next(iter(E['itens']['obras']))))
    else: O_ULT = str(calado(oficio.continua, E, EU, next(iter(E['itens']['obras']))))
    estado.grava(E); E = le()
    if set(E['itens']['itens']) - antes: break
novas = [i for i in set(E['itens']['itens']) - antes if RO._reg(E, i).get('pele')]
confere(bool(novas) and RO._reg(E, novas[0])['pele'] == 'lobo', 'a veste leva a pele do lobo (ou a obra não saiu: ver acima)')
if novas:
    iid = novas[0]; veste_(E, iid, 'veste'); estado.grava(E); F = estado.lutador(E, EU)
    confere(F.get('ofi', {}).get('pele') == 'lobo', 'a pele chega à ficha')
    for esp, espera in (('lobo', False), ('javali', True)):
        vesti = 0
        for ordem in (0, 1):
            amigo = pessoas.veste(pessoas.padrao('amigo', 10, molde='guerreiro'), arma=('espada', 1))
            S = luta.nova([F, amigo] if ordem == 0 else [amigo, F], [{'nome': 'fera', 'nivel': 0, 'bicho': esp}], var=True, quieto=True)
            G.avisa('luta.abre', S) if 'ofi' not in S else None      # (a espécie testada é o alvo: duas montagens, cada ordem)
            f = next(x for x in S['L'] if x.get('bicho')); meus = [x for x in S['L'] if not x.get('bicho')]
            r = G.primeiro('luta.alvo', S, f, [(m, 0) for m in meus]); vesti += bool(r and r[0].get('ofi'))
        confere(vesti == (2 if espera else 0), f"{esp}: {'escolhe quem veste a pele' if espera else 'escolhe outro'}")
ap(E, ['relogio', 8 * 6]); confere(RO._carcaca(E, EU) is None, 'depois de 7 dias a carcaça não serve')
estado.grava(E); ok, t = cmd('deixa'); confere(not ok and 'saída ao ermo' in t, f'o dever é no ermo: {t[:60]}')
E = le(); m = ramos.atual(E, EU); m['prox'] = {'pele_inteira': E['relogio']['dia']}; m['ult'] = -99; ap(E, ramos.poe_ramo(EU, m)); estado.grava(E); E = dia(le(), 1); estado.grava(E)
confere((ramos.atual(le(), EU).get('dev') or {}).get('lado') == 'pele_inteira', 'o dever abre sozinho na virada')
ermo, _ = ida_ao_ermo(); ok, t = cmd('deixa'); confere(bool(ermo) and ok and 'cumprido' in t, f'vai ao ermo pelo comando e deixa o bicho: {t[:80]}')
cacada('fugir'); cacada('volta')

print('P6 · o Remendo')
E = toma('pano_velho'); P = E['gente'][EU]
velha = poe_item(E, 'armadura', 1, material='couro'); peca = oficio.molde('armadura', 1, material='couro'); of = oficio.oficio_de(peca)
cabem = oficio.efeitos_que_cabem(dict(peca, cat=1, efeitos=[], efeitos_livres=1)); k = cabem[0] if cabem else None
if k: ap(E, ['item', velha, 'efeito', 'junta', dict(chave=k)])
ap(E, ['item', velha, 'dur', 'soma', -(E['itens']['itens'][velha]['dur'][0] - 1)])
P.setdefault('maestria', {})[of] = max(8, P.get('maestria', {}).get(of, 0)); mat = oficio.materia_da_obra(E, EU, peca); ap(E, *[['pessoa', EU, 'carga.' + a, 'soma', n] for a, n in mat.items()]); estado.grava(E)
antes = set(E['itens']['itens'])
calado(oficio.forjar, E, EU, peca); estado.grava(E); E = le()
for i in range(4):
    if not E['itens'].get('obras'): break
    p = E['gente'][EU]; p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; estado.grava(E); calado(oficio.continua, E, EU, next(iter(E['itens']['obras']))); estado.grava(E); E = le()
ob = next(iter(E['itens'].get('obras', {}).values()), None)
confere(bool(ob) and ob['blocos'] == ob['pede'] - 1, f"fecha: sem pedaço velho a obra para antes do último bloco ({ob and (ob['blocos'], ob['pede'])})")
if ob:
    nova_ = poe_item(E, 'armadura', 1, material='couro'); estado.grava(E)
    ok, t = cmd('remendo', ob['id'], nova_); confere(not ok and 'quebrada' in t, f'peça inteira não serve: {t[:70]}')
    ok, t = cmd('remendo', ob['id'], velha + (':' + k if k else '')); E = le(); confere(ok and E['itens']['obras'][ob['id']].get('ramo_rem'), f'separa o pedaço: {t[:80]}')
    p = E['gente'][EU]; p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; estado.grava(E); out = calado(oficio.continua, E, EU, ob['id']); estado.grava(E); E = le()
    if ob['id'] in E['itens'].get('obras', {}): out = calado(oficio.fecha, E, EU, ob['id']); estado.grava(E); E = le()
    sai = [i for i in set(E['itens']['itens']) - antes - {nova_} if RO._reg(E, i).get('remendos') is not None]
    # o sorteio pode dar à peça nova o mesmo efeito do pedaço: aí o pedaço fica com o dono, e a tela o diz
    ficou = 'o pedaço ficou com você' in str(out)
    confere(bool(sai) and (velha in E['itens']['itens']) == ficou and (ficou or not k or k in RO._chaves(E['itens']['itens'][sai[0]])), f"a velha entra na nova com o efeito ({sai and RO._chaves(E['itens']['itens'][sai[0]])}; texto: {str(out)[-150:]!r})")
    if sai:
        iid = sai[0]; veste_(E, iid, 'veste'); F = estado.lutador(E, EU)
        confere(F.get('ofi', {}).get('rem') == [iid], 'o remendo chega à ficha')
        S = luta.nova([F], [pessoas.veste(pessoas.padrao('b', 10, molde='guerreiro'), arma=('lança', 1))], var=True, quieto=True); G.avisa('luta.abre', S) if 'ofi' not in S else None
        f, e = S['L'][0], S['L'][1]; S['gv'] = dict(crit=True); pc = dict(item=next(k_ for k_, x in S['itens'].items() if x.get('id') == iid))
        confere(G.passa('luta.protecao', 2.0, S, e, f, e['arma'], pc) == 1.5 and G.passa('luta.protecao', 2.0, S, e, f, dict(e['arma'], item=None, golpe='corte'), pc) == 2.0, 'crítico de ponta acha a emenda; de corte, não (a resposta)')
limpa_valida(E, 'o remendo')

print('P6b · o mundo também usa: o lado nasce de do_mundo, sem marca posta')
E = toma('raspa'); RM = __import__('ramos_mundo'); feitos_ = {}
cands = [k for k, g in sorted(E['gente'].items()) if k != EU and g['estado'] == 'vivo' and (g.get('idade') or 25) >= 25 and g.get('papel') in ('ferreiro', 'coureiro', 'caçador') and (g.get('papel') == 'ferreiro' or not (g.get('marca') or {}).get('ramo'))]
for q in cands:      # na CÓPIA: sem o lado já escrito, para o do_mundo decidir
    if ((E['gente'][q].get('marca') or {}).get('ramo') or {}).get('lado') != 'molde_quebrado': (E['gente'][q].get('marca') or {}).pop('ramo', None)      # (o de molde_quebrado o próprio mundo já escreveu no save)
for q in cands:
    if E['gente'][q].get('nivel', 1) < 40: ap(E, ['pessoa', q, 'nivel', 'soma', 40 - E['gente'][q].get('nivel', 1)])
estado.grava(E); E = le()
for q in cands:
    k = (RM.do_mundo(E, E['gente'][q]) or {}).get('lado')
    if k in ('condicao', 'pele_inteira', 'pano_velho', 'molde_quebrado', 'molde_rua'): feitos_.setdefault(k, q)
confere(len(feitos_) >= 3, f'gente do save com lado lido pelo mundo: {sorted(feitos_)}')
for lado, campo in (('condicao', 'cond'), ('pele_inteira', 'pele'), ('pano_velho', 'rem'), ('molde_quebrado', 'so_uma')):
    q = feitos_.get(lado)
    if not q: continue
    E = le(); it1 = poe_item(E, 'arma', 2, familia='espada', dono=q); it2 = poe_item(E, 'armadura', 2, material='couro', dono=q)
    ap(E, *[['item', i, 'uso', 'poe', None] for i, it in E['itens']['itens'].items() if it.get('dono') == q and it.get('uso') in ('arma', 'veste')], ['item', it1, 'uso', 'poe', 'arma'], ['item', it2, 'uso', 'poe', 'veste']); estado.grava(E)
    F = estado.lutador(le(), q); confere(bool((F.get('ofi') or {}).get(campo)) and (lado == 'molde_quebrado' or not (le()['gente'][q].get('marca') or {}).get('ramo')), f'{lado}: quem não é o jogador leva à luta ({campo}): {q} {F.get("ofi")} {(RM.do_mundo(le(), le()["gente"][q]) or {}).get("lado")}')
limpa_valida(le(), 'o mundo')

print('P9 · o Molde na Rua')
E = toma('molde_rua', 2, 'remate'); lid = E['gente'][EU]['lugar']
confere(ramos.lado(E['gente'][EU]) == 'molde_rua', 'escolhe molde_rua pelo comando')
orig = poe_item(E, 'arma', 2, familia='machado', feito_por=EU); estado.grava(E)
confere(RO._recusa_molde(le(), EU, dict(tipo='forjar', cat=3, peca=oficio.molde('arma', 3, familia='machado'))) is None, 'antes de soltar, o molde não barra o machado Épico')
ok, t = cmd('molde', 'solta', orig); confere(ok and 'Confirme' in t, f'conta antes: {t[:100]}')
ok, t = cmd('molde', 'solta', orig, 'sim'); E = le(); confere(ok and RO._soltos(E, EU) == [['arma', 'machado']], f'solta pelo comando: {t[:60]}')
confere('é da rua' in str(RO._recusa_molde(E, EU, dict(tipo='forjar', cat=3, peca=oficio.molde('arma', 3, familia='machado')))), 'fecha: daquele tipo, nada acima da Rara')
confere(RO._recusa_molde(E, EU, dict(tipo='forjar', cat=2, peca=oficio.molde('arma', 2, familia='machado'))) is None, '  até a Rara, faz')
ferreiro = next(k for k, g in sorted(E['gente'].items()) if g.get('papel') == 'ferreiro' and g['estado'] == 'vivo' and k != EU and RO._perto(E, lid, g['lugar']))
flid = E['gente'][ferreiro]['lugar']; ap(E, ['estoque', flid, 'metal:0', 'soma', 99], ['estoque', flid, 'prata', 'soma', 500]); estado.grava(E); E = le()


def forja_mundo(E):
    antes = set(E['itens']['itens']); m0 = E['gente'][ferreiro]['estoque']['metal:0'] if 'estoque' in E['gente'][ferreiro] else E['lugares'][flid]['estoque']['metal:0']
    for i in range(6):
        calado(gente._q_forja, E, ferreiro, E['gente'][ferreiro], random.Random(i))
        novas = set(E['itens']['itens']) - antes
        if novas: break
    return sorted(novas)


def total_prata(E): return sum(g.get('moedas', 0) for g in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())


p0 = total_prata(E); n1 = forja_mundo(E); it = E['itens']['itens'][n1[0]]
confere(len(n1) == 1 and it.get('familia') == 'machado' and it['cat'] == 0 and RO._reg(E, n1[0]).get('copia_de') == EU and total_prata(E) == p0, f'o ferreiro do mundo faz a peça dele pelo molde: uma só, Comum, machado, sem prata nova ({it["nome"]})')
n2 = forja_mundo(E); confere(len(n2) == 1 and not RO._reg(E, n2[0]).get('copia_de'), 'na mesma quinzena não há outra cópia (uma a cada 28 dias)')
for i in range(2):
    ap(E, ['relogio', 28 * 6]); forja_mundo(E)
confere(ramos.le(E, f'ramos/copias_n/{EU}') == 3 and any(k.startswith('mao/molde-') for k in E['gente'][EU]['marca'].get('caderno', {})), 'a 3ª cópia ensina quem a fez (página no caderno)')
fama0 = E['gente'][EU].get('fama', 0); estado.grava(E); G.avisa('peca.feito', E, n1[0], 'ronda', lid); G.avisa('peca.feito', E, n1[0], 'ronda', lid); confere(E['gente'][EU].get('fama', 0) == fama0 + 1, 'dois feitos com a cópia: +1 de fama')
# o remate: alguma cópia volta melhor
for i in range(20):
    ap(E, ['relogio', 28 * 6], ['estoque', flid, 'metal:0', 'soma', 3]); forja_mundo(E)
    if ramos.le(E, f'ramos/jeito/{EU}'): break
confere(bool(ramos.le(E, f'ramos/jeito/{EU}')), 'remate: uma cópia volta melhor e mostra o jeito')
c = oficio.valor(E, EU, 1, peca=oficio.molde('arma', 1, familia='machado')); c2 = G.passa('obra.valor', c, E, EU, dict(tipo='forjar', peca=oficio.molde('arma', 1, familia='machado')))
confere(any('mostrou' in nm for y in c2['partes'] for nm, _ in y['mais']), '  +2 no Processo na próxima obra desse tipo')
# o dever: a cópia falha na mão de quem a comprou
estado.grava(E); E = le(); m = ramos.atual(E, EU); m['prox'] = {'molde_rua': E['relogio']['dia']}; m['ult'] = -99; m['dev'] = None; ap(E, ramos.poe_ramo(EU, m)); estado.grava(E)
E = le(); ap(E, ['relogio', 8 * 6]); estado.grava(E); p0 = total_prata(le())
E = dia(le(), 2); estado.grava(E); E = le(); d = ramos.atual(E, EU).get('dev')
confere(bool(d) and d['lado'] == 'molde_rua', f'o dever abre com a cópia que falhou ({ramos.le(E, f"ramos/motivo/{EU}/molde_rua")})')
if d:
    q = d['quem']; cp = next((i for i, it in E['itens']['itens'].items() if it.get('dono') == q and RO._reg(E, i).get('copia_de') == EU), None)
    ap(E, ['pessoa', EU, 'lugar', 'poe', E['gente'][q]['lugar']], ['pessoa', EU, 'carga.metal:0', 'soma', 3]); estado.grava(E); snap = pickle.dumps(le())
    for i in range(3):
        ok, t = cmd('molde', 'refaz', cp)
        if not ok or 'Parou' not in t: break
    E = le(); confere(ok and cp and E['itens']['itens'][cp]['dur'][0] == E['itens']['itens'][cp]['dur'][1] and not ramos.atual(E, EU).get('dev'), f'refaz de graça e cumpre: {t[:70]}')
    E = pickle.loads(snap); estado.grava(E); ok, t = cmd('molde', 'diz', q); E = le(); confere(ok and not ramos.atual(E, EU).get('dev'), f'ou diz quem errou e cumpre: {t[:70]}')
# o defeito e a resposta na luta: 1 em 6
vivo_de_novo(); E = le(); veste_(E, orig, 'arma'); estado.grava(E); achou = sem = 0
for i in range(8):
    S0, _, _ = luta_real([dict(nome=f'Bando{i}{j}', nivel=6, veste=dict(arma=['machado', 'Comum'], armadura=['couro', 'Comum'])) for j in range(3)]); vivo_de_novo()
    f = S0['L'][0]
    for b in S0['L'][1:]:
        v = G.soma('luta.fixo', S0, b, 'acerto', b['arma'], f)
        if (b.get('ofi') or {}).get('copia'): achou += v >= 1
        else: sem += 1
    if achou: break
confere(bool(achou) and sem > 0 and any('conhece o molde' in l for l in S0['log']), f'defeito: um inimigo com machado conhece o molde (+1) e os outros não ({achou}/{sem})')
S0, _, _ = luta_real([dict(nome=f'Lan{j}', nivel=6, veste=dict(arma=['lança', 'Comum'], armadura=['couro', 'Comum'])) for j in range(6)]); vivo_de_novo()
confere(not any((b.get('ofi') or {}).get('copia') for b in S0['L']), '  com outra arma na mão deles, ninguém conhece')
limpa_valida(le(), 'o molde na rua')

print('P10 · o Molde Quebrado')
E = toma('molde_quebrado', 2, 'remate'); P = E['gente'][EU]
mt = next(n for n, r in materiais.MAT.items() if r.get('cat') == 2 and r.get('base') == 'metal' and not r.get('trato') and not r.get('pede'))
peca = oficio.molde('arma', 2, familia='espada', material=None); peca['materia_de'] = mt
P.setdefault('maestria', {})['forja'] = max(8, P.get('maestria', {}).get('forja', 0)); mat = oficio.materia_da_obra(E, EU, peca); ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in mat.items()]); estado.grava(E); E = le()
antes = set(E['itens']['itens']); obs0 = set(E['itens'].get('obras', {}))
for d in range(12):      # a matéria precisa ser conhecida antes da obra, e a pedra diz uma coisa por dia
    calado(materiais.risca, E, EU, mt); r = calado(oficio.forjar, E, EU, peca)
    if not isinstance(r, str): estado.grava(E); break
    E['relogio']['dia'] += 1
novas_ob = set(le()['itens'].get('obras', {})) - obs0
for i in range(30):
    E = le(); obs = [o for k, o in E['itens'].get('obras', {}).items() if k in novas_ob]; p = E['gente'][EU]; p['corpo']['fome'] = p['corpo']['sono'] = p['corpo']['cansaco'] = 0; estado.grava(E)
    if not obs: break
    if obs[0].get('apuro'):
        import forja_alta
        E = le(); x = calado(forja_alta.c_escolhe, E, EU, [obs[0]['id'], 'a' if 'a' in forja_alta.saidas(obs[0]['apuro']['k']) else 'b']); estado.grava(E); continue
    calado(oficio.fecha if obs[0].get('dados') else oficio.continua, E, EU, obs[0]['id']); estado.grava(E)
E = le(); nova_ = [i for i in set(E['itens']['itens']) - antes if E['itens']['itens'][i].get('feito_por') == EU and E['itens']['itens'][i].get('materia_de') == mt]      # (o mundo também faz peças nesses dias)
comb = RO._comb(peca)
confere(any(v.get('de') == EU for v in RO._fechadas(E).values()), f'a obra Rara fecha o molde ({list(RO._fechadas(E))})')
ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', n] for k, n in mat.items()]); estado.grava(E); t = str(calado(oficio.forjar, le(), EU, peca)); confere('não se faz mais' in t, f'fecha: a mesma combinação nunca mais, na forja de verdade: {t[:90]}')
E = le(); confere(RO._recusa_molde(E, EU, dict(tipo='forjar', cat=0, peca=peca)) is None, '  abaixo da Rara, o molde não barra')
if nova_:
    iid = nova_[0]; it = E['itens']['itens'][iid]
    confere(RO._reg(E, iid).get('so_uma'), 'nasce só uma')
    confere('não se conserta' in str(oficio.recusa_conserto(E, EU, it, 1)), 'fecha: não se conserta (pela porta do conserto)')
    veste_(E, iid, 'arma'); estado.grava(E)
    S0, _, _ = luta_real([dict(nome='Perito', nivel=40, maestria=20, veste=dict(arma=['espada', 'Rara'], armadura=['couro', 'Comum']))]); vivo_de_novo()
    import armas_olho
    confere(armas_olho.reconhece(S0, S0['L'][1], S0['L'][0]) <= 1 and iid in S0['L'][0].get('ofi', {}).get('so_uma', []), 'na luta, um mestre de espada não lê dela mais que a família')
    E = le(); q = gente_aqui(E)[0]
    ok, t = cmd('molde', 'outra', iid, q, 'ha'); confere(not ok and 'Confirme' in t, f'mentir pergunta antes: {t[:70]}')
    ok, t = cmd('molde', 'outra', iid, q, 'nao'); confere(ok and 'não há outra' in t, f'a verdade: {t[:60]}')
    ok, t = cmd('molde', 'outra', iid, q, 'ha', 'minto'); E = le(); confere(ok and ramos.atual(E, EU).get('faltas') == 1, f'mentir é falta: {t[:60]}')
# o defeito: a obra perdida também leva o molde
p2 = oficio.molde('arma', 2, familia='adaga'); E = le(); calado(RO._fechou_molde, E, EU, None, dict(tipo='forjar', cat=2, peca=p2))
confere(RO._comb(p2) in RO._fechadas(E), 'defeito: errou o dado, foi-se (a combinação fecha mesmo sem peça)')
# o remate
outro = poe_item(E, 'arma', 2, familia='maça', materia_de=mt, feito_por=gente_aqui(E)[0]); estado.grava(E)
p3 = dict(tipo='arma', familia='maça', materia_de=mt)
confere(RO._recusa_molde(le(), gente_aqui(le())[0], dict(tipo='forjar', cat=2, peca=p3)) is None, 'antes, os outros fazem')
ok, t = cmd('molde', 'quebra', outro); confere(ok and '8 blocos' in t, f'remate, conta antes: {t[:80]}')
for i in range(6):
    ok, t = cmd('molde', 'quebra', outro, 'sim')
    if not ok or 'Parou' not in t: break
E = le(); confere(ok and 'não se faz mais' in str(RO._recusa_molde(E, gente_aqui(E)[0], dict(tipo='forjar', cat=2, peca=p3))), f'quebrado: ninguém faz aquela combinação ({t[:60]})')
limpa_valida(E, 'o molde quebrado')

print('P7 · matriz comando x estado, e comandos sorteados')
CMDS = [('molde',), ('molde', 'solta', 'i0001'), ('molde', 'refaz', 'i0001'), ('molde', 'diz', 'eu_3'), ('molde', 'quebra', 'i0001'), ('molde', 'outra', 'i0001', 'eu_3', 'nao'), ('condicao', 'i0001', 'noite'), ('condicao', 'diz', 'i0001', 'eu_3'), ('raspa',), ('raspa', 'i0001', 'defeito'), ('raspa', 'poe', 'i0001'), ('neve', 'arma', 'Incomum', 'familia=espada'), ('neve', 'guarda', 'i0001'), ('neve', 'diz', 'i0001', 'eu_3'),
        ('calor', 'i0001', 'para', 'i0002'), ('calor', 'tira', 'eu_3'), ('deixa',), ('remendo', 'o0001', 'i0001'), ('remendo', 'devolve', 'i0001'), ('remendo', 'diz', 'eu_3'), ('ver',), ('dever',), ('cumpre',), ('plena', 'remate'), ('plena', 'solto')]
def estados(E):
    vila = next(k for k, v in E['lugares'].items() if v.get('pop') and k != E['gente'][EU]['lugar'])
    yield 'casa', []
    yield 'longe', [['pessoa', EU, 'lugar', 'poe', vila]]
    yield 'estrada', [['pessoa', EU, 'marca.viagem', 'poe', dict(estrada='x', sai=vila, para=vila, feitos=0, longe=3, com=[], fase='anda', desde=0)]]
    yield 'descida', [['pessoa', EU, 'marca.masmorra', 'poe', dict(mid='x', sala='x', com=[], fase='anda')]]
    yield 'preso', [['pessoa', EU, 'marca.preso', 'poe', dict(onde=E['gente'][EU]['lugar'], ate=E['relogio']['dia'] + 9)]]
    yield 'morto', [['pessoa', EU, 'estado', 'poe', 'morto']]
ruins = []; total = 0
DONO = dict(molde='molde_rua', condicao='condicao', raspa='raspa', neve='neve', calor='calor_alheio', deixa='pele_inteira', remendo='pano_velho')
dono = lambda c: 'molde_quebrado' if c[:2] in (('molde', 'quebra'), ('molde', 'outra')) else DONO.get(c[0], 'raspa')
for lado in TO_FEITOS:
    E = toma(lado, 2); base = pickle.dumps(E)
    for nome, ef in list(estados(E)) + [('luta aberta', None)]:
        for c in [x for x in CMDS if dono(x) == lado]:
            E = pickle.loads(base); estado.da_etapa_registra(E)
            try:
                if ef is None: E.setdefault('turno', {}).setdefault('lutas', []).append(dict(arq='x', fim=None))
                elif ef: ap(E, *ef)
            except SystemExit: break
            estado.grava(E); total += 1
            try: cmd(*c)
            except Exception as x: ruins.append((lado, nome, c, repr(x)))
confere(not ruins, f'{total} pares comando x estado sem exceção' + (f': {ruins[:3]}' if ruins else ''))
r = random.Random(2); ruins = []
E = toma('raspa', 2, 'remate'); ids = [poe_item(E, 'arma', 1, familia='espada'), poe_item(E, 'armadura', 1, material='couro')]; estado.grava(E); base = pickle.dumps(le())
for lado in TO_FEITOS:
    E = toma(lado, 2); ids = [poe_item(E, 'arma', 1, familia='espada'), poe_item(E, 'armadura', 1, material='couro'), 'i9999']; ap(E, ['pessoa', EU, 'carga.couro:0', 'soma', 20]); estado.grava(E)
    gente_ = [k for k, g in E['gente'].items() if g['lugar'] == E['gente'][EU]['lugar']][:6]
    for i in range(25):
        v = r.choice(['molde', 'condicao', 'raspa', 'neve', 'calor', 'deixa', 'remendo', 'ver', 'dever', 'cumpre'])
        pos = [r.choice(ids + gente_ + ['solta', 'refaz', 'quebra', 'outra', 'noite', 'nome', 'defeito', 'encanto', 'para', 'diz', 'cala', 'guarda', 'poe', 'tira', 'sim', 'arma', 'Rara', 'o0001', ids[1] + ':x']) for _ in range(r.randrange(0, 4))]
        try: cmd(v, *pos, *(['sim'] if r.random() < .5 else []))
        except Exception as x: ruins.append((lado, v, pos, repr(x)))
    limpa_valida(le(), f'25 comandos sorteados ({lado})')
confere(not ruins, '200 comandos sorteados sem exceção' + (f': {ruins[:3]}' if ruins else ''))

print('P8 · 40 dias na cópia do save, o personagem como é (e sem prata e sem metal)')
for lado, pobre in (('raspa', False), ('molde_rua', True)):
    E = toma(lado, 2, 'remate')
    if pobre:
        p = E['gente'][EU]
        ap(E, ['pessoa', EU, 'moedas', 'soma', -p['moedas']], *[['pessoa', EU, 'carga.' + k, 'soma', -v] for k, v in p.get('carga', {}).items() if k.startswith('metal')]); estado.grava(E)
    n0 = ramos.ap_s.n; RM = __import__('ramos_mundo'); m0 = RM._ap.n
    try: E = dia(le(), 40); estado.grava(E); ok = True
    except (Exception, SystemExit) as x: ok = False; print('   ', repr(x))
    confere(ok and ramos.ap_s.n == n0 and RM._ap.n == m0, f"40 dias com o lado {lado}{' sem prata nem metal' if pobre else ''}: nenhum evento recusado ({ramos.ap_s.ultimo} {RM._ap.ultimo})")
    limpa_valida(le(), f'40 dias ({lado})')

print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s'); sys.exit(1 if FALHAS else 0)
