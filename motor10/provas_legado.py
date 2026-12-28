#!/usr/bin/env python3
"""provas_legado.py — área 16, parte 3: OS APRENDIZES, A ESCOLA, A OBRA PÚBLICA, A ECONOMIA E O LEGADO.
Uso: python3 provas_legado.py [-v] [longa] [segundos da varredura]. A varredura só dá ok com o mínimo de comandos e de dias (40 e 150; na longa, 250 e 700). Nada toca o save: mundo gerado em memória, gravado só em pasta temporária."""
import contextlib, io, os, pickle, random, re, secrets, sys, tempfile, time
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_legado_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(163); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import ato, estado, gera, cria, peso, etapa_variedade, itens, ganchos as G
import oficina_viva as O, legado as L, tabelas_legado as T, tabelas_alma

ERROS = []; T0 = time.process_time(); V = '-v' in sys.argv
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, f'[{time.process_time() - T0:.1f}s]' if V else '', flush=True); ERROS.append(n) if not ok else None
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)

_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E); q(etapa_variedade.entra, _E, frentes=('reinos', 'terras', 'alma', 'tramas', 'oficina_viva'))
G.carrega(); EU = estado.eu(_E); _E['_novos'] = []; _B = pickle.dumps(_E)


def mundo():
    E = pickle.loads(_B); estado.da_etapa_registra(E); return E
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def P(E, k=EU): return E['gente'][k]
def m(E, k=EU): return P(E, k).get('marca') or {}
def lid(E): return P(E)['lugar']
def povo(E, l=None, menos=()):
    l = l or lid(E); return [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == l and not p.get('jogador') and k not in menos and 14 <= (p.get('idade') or 30) <= 45 and p.get('papel') != 'criança' and not (p.get('maestria') or {}).get('forja')]
def rico(E, n, k=EU):
    l = max((x for x, v in E['lugares'].items() if v.get('pop')), key=lambda x: (E['lugares'][x].get('estoque') or {}).get('prata', 0)); n = min(n, int(E['lugares'][l]['estoque']['prata']))
    ap(E, ['estoque', l, 'prata', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n])
def prata(E): import reinos; return int(round(reinos.prata_total(E)))
def carga(E, **b): ap(E, *[['pessoa', EU, 'carga.' + k.replace('_', ':'), 'soma', n] for k, n in b.items()])
def folga(E, *quem):
    """o descanso de verdade, com o relógio andando: come da carga e dorme até o corpo aguentar outra vez (e o de quem trabalha com ele)"""
    for _ in range(8):
        c = P(E)['corpo']
        if c['fome']:
            if (P(E).get('carga') or {}).get('comida', 0) < 1: carga(E, comida=6)
            q(ato.comer, E, EU, da_carga=True)
        if c['sono'] <= 1 and c['cansaco'] <= 1 and all(P(E, k)['corpo']['cansaco'] <= 1 for k in quem if P(E, k).get('corpo')): return
        try: q(ato.dormir, E, EU, 3)
        except SystemExit: q(ato.dormir, E, EU, 3, chao=True)      # sem prata para a cama, dorme-se no chão, como o jogo manda
def segue(E, cmd, quem=(), vezes=30):
    """o jogador que repete o comando até a obra acabar, descansando entre um e outro: (a última tela, quantas vezes parou). `sim` só na primeira"""
    n = 0; t = q(O.comando, E, cmd)
    while 'PAROU' in t and n < vezes:
        n += 1; folga(E, *quem); dito = re.search(r'Siga com `oficina_viva\.py ([^`]+)`', t); assert dito and 'Falta' in t, t      # segue-se o que a tela manda, ou a mesma ordem
        t = q(O.comando, E, dito[1].split() if n % 2 else [x for x in cmd if x != 'sim'])
    return t, n
_BP = []
def mundo_p():
    """o mesmo mundo uns dias depois, vivido de verdade: alguém já lhe bateu à porta. (Achar quem bate custa ao mundo dois segundos de processador, uma vez; assim paga-se uma vez só, e não em cada mundo novo)"""
    if not _BP:
        import batida; E = mundo()
        for _ in range(8):
            q(ato.passa, E, EU, 6 - E['relogio']['bloco'], 'descansar', para=False); folga(E)
            if batida._L(E, EU): break
        E['_novos'] = []; _BP.append(pickle.dumps(E))
    E = pickle.loads(_BP[0]); estado.da_etapa_registra(E); return E
def casa(E, nivel=4, cantos=()):
    x = O._novo_ox(); x['nivel'] = nivel; x['canto'] = {O.T.LADO_DE[c]: c for c in cantos}
    ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_x', 'poe', x])
    return E
def toma(E, k): ef = O.entra_ef(E, k, 'aprendiz'); assert ef, (k, O._cabe_mais_um(E, EU, 'aprendiz')); L._ap(E, ef, 'toma aprendiz')
def muda_ap(E, k, **campos):
    x = L._esc(E, EU); [a.update(campos) for a in x['L'] if a['pid'] == k]; ap(E, L._esc_ef(E, x))
def dias(E, n):
    """o relógio anda e a parte 3 recebe o dia, a semana, o mês e o ano, como o principal faz"""
    for _ in range(n):
        ap(E, ['relogio', 6]); d = E['relogio']['dia']
        L._ap(E, L.dia(E), 'dia')
        if (d - 1) % 7 == 0: L._ap(E, L.semana(E), 'semana')
        if (d - 1) % 28 == 3: L._ap(E, L.mes(E), 'mes')
        if (d - 1) % 364 == 273: L._ap(E, L.ano(E), 'ano')


# 1. as tabelas fecham
falta = set(tabelas_alma.DESEJOS) - set(T.SONHO_DE); sobra = set(T.SONHO_DE) - set(tabelas_alma.DESEJOS)
meta(1, not falta and not sobra and set(T.SONHO_DE.values()) <= set(T.SONHOS), f'{len(T.SONHO_DE)} quereres em {len(set(T.SONHO_DE.values()))} sonhos; faltam {sorted(falta)} sobram {sorted(sobra)}')

# 2. dois atos no mesmo evento contam os dois, no mestre e no aprendiz
E = casa(mundo()); k = povo(E)[0]; toma(E, k)
ef = L.viu_ef(E, 'da'); ef += L.viu_ef(E, 'cala', ef); ef += L.viu_ef(E, 'fiado', ef); ap(E, *ef)
a = L.linha(E, k)
meta(2, L._conta_viu(E, EU)[0] == dict(da=2, cala=1) and a['viu'] == dict(da=2, cala=1) and L.conduta(E, k) is None, f'mestre {L._conta_viu(E, EU)[0]}, aprendiz {a["viu"]}')

# 3. o aprendiz chega a Treinado
E = casa(mundo()); k = povo(E)[0]; toma(E, k); sem = None
for s in range(60):
    dias(E, 7)
    if L._mao(P(E, k), 'forja') >= 4: sem = s + 1; break
meta(3, sem is not None and 12 <= sem <= 45 and not estado.valida(E), f'Treinado em {sem} semanas (treino {L._pratica(P(E, k))})')

# 4. o dia: nunca sem os sinais; quatro letras; calar é a letra b; a chance da prova é a medida
E = casa(mundo()); k = povo(E)[0]; toma(E, k)
ap(E, ['pessoa', k, 'maestria.forja', 'poe', 4]); muda_ap(E, k, sonho='passar', licoes=['fogo', 'segredo', 'erro', 'nome'], perto=2)
c0 = L.chance_dia(E, L.linha(E, k)); muda_ap(E, k, perto=3); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4]); c1 = L.chance_dia(E, L.linha(E, k))
muda_ap(E, k, pronto=E['relogio']['dia']); ap(E, ['pessoa', k, 'lugar', 'poe', lid(E)])
x = O._portas(E); cand = L.candidata(E) is None
reg = (O.oc(E).get('oficina/visita') or {}).get('aberta') or {}; cx = (E['mundo'].get('caixa') or {}).get(reg.get('xid')) or {}
meta(4, c0 == 0 and c1 > 0 and x and reg.get('tipo') == 'passa' and len(cx.get('opcoes') or {}) == 4, f'chance {c0} sem sinais, {c1} com; porta {reg.get("tipo")}, letras {list(cx.get("opcoes") or {})}')
ap(E, ['relogio', 6 * 9]); import caixa; q(caixa.virada, E); L1 = O.resolve(E); a = L.linha(E, k)
meta(5, a and a.get('passou') == 'b' and L1 and not estado.valida(E), f'silêncio: {L1[:1]}')
E2 = casa(mundo()); k = povo(E2)[0]; toma(E2, k); ap(E2, ['pessoa', k, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'maestria.forja', 'poe', 4], ['pessoa', k, 'lugar', 'poe', lid(E2)])
ch = L._chance_prova(E2, k); B2 = pickle.dumps(E2); n = 300; v = 0
for i in range(n):
    X = pickle.loads(B2); estado.da_etapa_registra(X); X['gente'][EU]['carga']['metal:0'] = 4
    y = L._esc(X, EU); r = L._prova(X, EU, k, [], y['L'][0]); v += r[0].startswith('Você vence')
meta(6, abs(v / n - ch) < .08, f'a prova: dita {round(100 * ch)}%, medida {round(100 * v / n)}%')

# 7. a prova paga e entrega; e o sinal posto na obra dele acaba por se saber
E = casa(mundo()); k = povo(E)[0]; toma(E, k); ap(E, ['pessoa', EU, 'fama', 'soma', 10])
L.resolve(E, dict(quem=k, tipo='passa'), 'c'); f0 = P(E)['fama']; soube = None
for s in range(200):
    ap(E, ['relogio', 28]); L._ap(E, L.semana(E), 'semana')
    if any(v.get('saiu') for kk, v in O.oc(E).items() if kk.startswith('oficina/assinou/')): soube = s + 1; break
meta(7, f0 == 13 and soube and P(E)['fama'] == f0 - 6 and not L.em_casa(E) and L.ditado(E, EU)[0] == 'olha_mao' and not estado.valida(E), f'fama 10->13, sabido na semana {soube}, fama {P(E)["fama"]}')


# 8. a herança: testamento, lei da terra, o livro, a arca contada e a não contada
def heranca(testa, sabe):
    E = casa(mundo(), cantos=('arca_funda',)); h, o = povo(E)[:2]; rico(E, 100)
    ap(E, ['pessoa', EU, 'herdeiro', 'poe', h], ['pessoa', EU, 'marca.caderno.mat/ferro', 'poe', dict(t='o ferro', d=1)], ['pessoa', EU, 'marca.livro', 'poe', ['mat/ferro']])
    q(L.c_conta, E, ['guarda', '40'])
    if sabe: q(L.c_conta, E, [h])
    if testa: q(L.c_testa, E, ['livro', o]); q(L.c_testa, E, ['oficina', o])
    toma(E, povo(E, menos=(h, o))[0]); antes = prata(E); l = lid(E)
    ap(E, ['pessoa', EU, 'estado', 'poe', 'morto']); L.morreu(E, EU); q(cria.herda, E)
    return E, h, o, antes, l
E, h, o, antes, l = heranca(True, True)
ok1 = m(E, o).get('oficina_propria') == l and not m(E, h).get('oficina_propria') and 'mat/ferro' in m(E, o).get('caderno', {}) and m(E, h).get('arca', {}).get('prata') == 40 and prata(E) == antes
meta(8, ok1 and not estado.valida(E) and EU in O.oc(E).get('legado', {}), f'testamento: a casa e o livro a quem foi dito; a arca contada ao herdeiro; prata {antes}->{prata(E)}')
E, h, o, antes, l = heranca(False, False)
ok2 = m(E, h).get('oficina_propria') and not m(E, h).get('arca', {}).get('prata') and m(E, EU).get('arca', {}).get('prata') == 40 and prata(E) == antes and 'mat/ferro' in m(E, h).get('caderno', {})
meta(9, ok2 and not estado.valida(E), f'sem testamento: a casa e o livro ao herdeiro; a arca não contada fica no chão e conta na prata ({antes}->{prata(E)})')

# 9b. o que se levantava em nome do morto (a obra pública, a escola em obra ou aberta, a peça a meio com o aprendiz) não some calado: a herança diz cada perda, e o que o aprendiz levava vai com ele ou fica com o herdeiro
ruins_ = []
for aberta in (False, True):
    E = casa(mundo()); h, z, prof = povo(E)[:3]; toma(E, z); y = L._esc(E, EU); leis_ = dict(entra='paga', ensina='tudo', jura='nada')
    if aberta: y['casa'] = dict(lid=lid(E), leis=leis_, prof=prof, formados=0, alunos=[], turma=1)
    else: y['obra'] = dict(lid=lid(E), feitos=7, prof=prof, leis=leis_, pagou=300)
    y['L'][0].update(obra=2, meia={'fogo': 3}); ap(E, L._esc_ef(E, y), ['pessoa', EU, 'herdeiro', 'poe', h], ['pessoa', EU, 'marca.obra_publica', 'poe', dict(k='poco', lid=lid(E), feitos=5, pagou=123)]); E['turno']['notas'] = []
    ap(E, ['pessoa', EU, 'estado', 'poe', 'morto']); L.morreu(E, EU); q(cria.herda, E); t = ' '.join(map(str, E['turno']['notas'])); x = m(E, h).get('escola') or {}
    a = next((a for a in [*(x.get('L') or []), *(x.get('fora') or [])] if a['pid'] == z), {}); nz = P(E, z)['nome']
    if '123 de prata' not in t or '5 blocos de trabalho' not in t or ('fecha com a morte' if aberta else '300 de prata e 7 blocos de trabalho') not in t: ruins_.append((aberta, 'as obras', t))
    if (a.get('obra'), a.get('meia')) != (2, {'fogo': 3}) or (a in (x.get('L') or [])) == (f'Com {nz} ficou por acabar' in t): ruins_.append((aberta, 'o aprendiz', a, t))
    if estado.valida(E): ruins_.append(estado.valida(E)[:2])
meta('9b', not ruins_, f'a morte com obra pública, escola e peça a meio: cada perda dita; erradas {ruins_[:2]}')

# 10. os ventos: o fator nunca sai de 0,6 a 1,8; sem vento o preço é o mesmo, bit a bit
import mercado, reinos
E = mundo(); lugs = [x for x in E['lugares'] if mercado.tem_mercado(E, x)]; bens = ('metal:0', 'metal:1', 'metal:2', 'carvão', 'madeira:0', 'couro:0')
base = {(x, b): mercado.preco_unit(E, x, b) if hasattr(mercado, 'preco_unit') else G.passa('materia.preco', mercado.C.base(b), E, x, b) for x in lugs for b in bens}
def preco(E, x, b): return G.passa('materia.preco', mercado.C.base(b) * 1.0, E, x, b)
base = {(x, b): preco(E, x, b) for x in lugs for b in bens}; fora = []
for kv in T.VENTOS:
    ap(E, ['mundo', 'oculto', 'oficina/vento', 'poe', {x: dict(k=kv, dia=1, ate=10 ** 6, o='espada') for x in lugs}])
    for x in lugs:
        for b in bens:
            f = preco(E, x, b) / mercado.C.base(b)
            if not .599 <= f <= 1.801 and abs(preco(E, x, b) - base[x, b]) > 1e-9: fora.append((kv, x, b, round(f, 2)))
ap(E, ['mundo', 'oculto', 'oficina/vento', 'poe', {}])
meta(10, not fora and all(preco(E, x, b) == base[x, b] for x in lugs for b in bens), f'{len(T.VENTOS)} ventos x {len(lugs)} praças x {len(bens)} bens; fora da faixa: {fora[:3]}')

# 11. a escola: três leis, a turma sai em 182 dias, e o preço cai no máximo 15%
E = casa(mundo()); h, prof = povo(E)[:2]; rico(E, 900); ap(E, ['pessoa', prof, 'maestria.forja', 'poe', 4])
y = L._esc(E, EU); y['fora'] = [dict(pid=h, lid=lid(E), dia=1, como='brasa', viu={}, vu={})]; ap(E, L._esc_ef(E, y))
antes = prata(E); txt = q(O.comando, E, ['casa', 'escola', 'funda', prof, 'precisa', 'tudo', 'nada']); so_diz = not (m(E).get('escola') or {}).get('obra') and prata(E) == antes and 'sim' in txt; txt, _n = segue(E, ['casa', 'escola', 'funda', prof, 'precisa', 'tudo', 'nada', 'sim'])
c = (m(E).get('escola') or {}).get('casa') or {}; n0 = len(c.get('alunos') or []); d0 = prata(E)
casa_ = lambda: (m(E).get('escola') or {}).get('casa') or {}
fora_ = next(l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and l != c['lid']); ap(E, ['pessoa', prof, 'lugar', 'poe', fora_]); dias(E, 9); sem_ = casa_().get('sem'); ap(E, ['pessoa', prof, 'lugar', 'poe', c['lid']]); dias(E, 1); sem_ = bool(sem_) and 'sem' not in casa_()      # quem ensina sai e volta (o mundo manda gente à estrada): a conta recomeça, e a turma perde os dias parados
dias(E, 192); c2 = (m(E).get('escola') or {}).get('casa') or {}
f = L.escola_preco(E, c.get('lid'), dict(cat=0)) if c else 1
y = L._esc(E, EU); y['casa']['formados'] = 999; ap(E, L._esc_ef(E, y)); fmax = L.escola_preco(E, c['lid'], dict(cat=1))
meta(11, so_diz and sem_ and c and c2.get('formados', 0) >= 1 and d0 == antes and abs(fmax - (1 - T.ESCOLA['teto'])) < 1e-9 and L.escola_preco(E, c['lid'], dict(cat=3)) == 1 and not estado.valida(E),
     f'turma de {n0}, formados {c2.get("formados")}, prata igual na fundação {d0 == antes}, preço {f} e no teto {fmax}')

# 12. as seis obras públicas: a prata é a mesma, a matéria sai, e a obra fica
ok, det = True, []
for k, (nome, P_, mat, blocos, muda, perde) in T.PUBLICA.items():
    E = casa(mundo_p()); rico(E, 800); l = lid(E)
    carga(E, **{b.replace(':', '_'): n for b, n in mat.items()})
    if k == 'forja_povo': E['lugares'][l]['oficina'] = 0
    antes = prata(E)
    try:
        txt = q(O.comando, E, ['casa', 'publica', k]); ok = ok and 'sim' in txt and not m(E).get('obra_publica') and prata(E) == antes; txt, paradas = segue(E, ['casa', 'publica', k, 'sim'])
    except SystemExit as x: det.append(f'{k}: recusa ({x})'); continue
    feito = f'oficina/publica/{l}' in O.oc(E)
    ok = ok and feito and prata(E) == antes and not estado.valida(E)
    det.append(f'{k}:{f"feita, {blocos} blocos em {paradas + 1} vezes" if feito else txt}{"" if prata(E) == antes else f" prata {antes}->{prata(E)}"}')
meta(12, ok and sum('feita' in d for d in det) >= 5, '; '.join(det))

# 13. sono e cuidado
E = casa(mundo()); l = lid(E); pop = E['lugares'][l]['pop']; E['lugares'][l]['estoque']['prata'] = int(2.9 * 4 * pop); a = L.sono(E, l) < 3; E['lugares'][l]['estoque']['prata'] = int(3.1 * 4 * pop) + 1
meta(13, a and L.sono(E, l) >= 3, f'sono {a} / {L.sono(E, l):.2f}')
E = casa(mundo()); calado = L.sem_cuidado(E, next(iter(E['itens']['itens'])))
import essencias, tabelas_materiais as TMAT
nome_mat = next(x for x, y in TMAT.MATERIAL.items() if y['base'] == 'metal' and y['cat'] == 3 and essencias.da_peca(dict(cat=3, tipo='arma', materia_de=x)))      # uma matéria com essência, da tabela da área 1
reg = itens.item('arma', 3, familia='espada', feito_por=EU, dia=E['relogio']['dia'], dono=EU); reg['materia_de'] = nome_mat; iid = f"i{E['itens']['seq'] + 1:04d}"; ap(E, ['item', 'nasce', reg])
nivel_ = lambda: (essencias.da_peca(estado.da_etapa('materiais').vista(E, E['itens']['itens'][iid])) or [('', 0, '')])[0][1]; n_a = nivel_()
a0 = L.sem_cuidado(E, iid); ap(E, ['relogio', 6 * (T.NUM['cuidado'] - 5)]); aviso = L.linhas_mesa(E); ap(E, ['relogio', 6 * 10]); a1 = L.sem_cuidado(E, iid); n_b = nivel_()
mat_ = L._materia_cuidado(E, E['itens']['itens'][iid]); ap(E, ['pessoa', EU, 'carga.' + mat_, 'soma', 1]); segue(E, ['casa', 'cuida', iid]); a2 = L.sem_cuidado(E, iid); n_c = nivel_()
meta(14, not calado and not a0 and a1 and not a2 and aviso and n_a == n_c == n_b + 1 and not (P(E).get('carga') or {}).get(mat_, 0) and not estado.valida(E), f'peça de {nome_mat}, com a área dos materiais de verdade: o nível da essência {n_a}, sem cuidado {n_b}, cuidada {n_c}; peça sem essência: calada; em dia {not a0}, aviso "{aviso[:1]}", emudece {a1}, cuidado devolve {not a2}')

# 14b. a entrada grava o que se guarda dos de antes, a partir do que o Mestre escreveu (sem o mundo já ter o registro)
E = mundo(); G_ = L._casa_quer(E); dit = G_.get('ditado') or {}; sonhos = G_.get('sonho') or {}
for k_ in dit: E['gente'][k_] = dict(E['gente'].get(EU), nome='Antigo ' + k_, estado='morto', jogador=False, morte=dict(dia=1))
ef_ = L.entrada(E); leg = next((f[4] for f in ef_ if f[2] == 'legado'), {})
meta('14b', bool(dit) and set(leg) >= set(dit) and bool(sonhos), f'{len(dit)} ditados do Mestre, {len(set(leg) & set(dit))} viram legado na entrada; {len(sonhos)} sonhos escritos à mão lidos')

# 15. VARREDURA: comandos sorteados pela porta do jogo, com o tempo passando, a gravação conferida e a prata do mundo igual em cada comando
voltas = 2000 if 'longa' in sys.argv else 220; prazo = float(next((a for a in sys.argv[1:] if a.isdigit()), 420 if 'longa' in sys.argv else 8)); T1 = time.process_time()
MIN_CMD, MIN_DIAS = (250, 700) if 'longa' in sys.argv else (40, 150)      # menos que isto não mede nada: falha
E = casa(mundo(), cantos=('arca_funda', 'balcao')); rico(E, 3000); carga(E, metal_0=40, metal_1=10, metal_2=3, madeira_0=20, madeira_1=14)
gente_ = povo(E); [toma(E, k) for k in gente_[:2]]; y = L._esc(E, EU); ap(E, L._esc_ef(E, y))
prof = gente_[2]; ap(E, ['pessoa', prof, 'maestria.forja', 'poe', 4])
ap(E, ['pessoa', gente_[0], 'maestria.forja', 'poe', 4]); muda_ap(E, gente_[0], licoes=['fogo', 'malho', 'balança', 'nome'], sonho='passar'); muda_ap(E, gente_[1], licoes=['nao', 'erro', 'segredo'], sonho='porta')
minha = f"i{E['itens']['seq'] + 1:04d}"; ap(E, ['item', 'nasce', dict(itens.item('arma', 3, familia='espada', feito_por=EU, dia=E['relogio']['dia'], dono=EU), materia_de=nome_mat)]); ap(E, ['pessoa', EU, f'carga.{nome_mat}:3', 'soma', 4])
r = random.Random(7); exc = []; prata_mudou = []; feitos = {}; O.FALHAS.clear(); d0 = E['relogio']['dia']
def alguem():
    a = [x['pid'] for x in L.em_casa(E)]
    return r.choice(a) if a and r.random() < .8 else r.choice(povo(E) or gente_)
for i in range(voltas):
    if P(E)['corpo']['cansaco'] >= 4 or P(E)['corpo']['sono'] >= 4 or P(E)['corpo']['fome'] >= 3: folga(E)
    if P(E)['estado'] != 'vivo': break
    if len(L.em_casa(E)) < 2 and povo(E) and r.random() < .3: toma(E, r.choice(povo(E)))
    falta = lambda k: r.choice([y for y in T.LICOES if y not in (L.linha(E, k) or {}).get('licoes', [])] or list(T.LICOES))
    a_, b_ = alguem(), alguem()
    cmd = r.choice([['casa', 'licao', a_, falta(a_)], ['casa', 'licao', b_, falta(b_)], ['casa', 'porta', alguem(), lid(E), r.choice(['brasa', 'prata', 'martelo'])] + ['sim'] * r.randrange(2),
                    ['casa', 'escola'], ['casa', 'escola', 'funda', prof, r.choice(['paga', 'precisa']), r.choice(['tudo', 'porta']), r.choice(['nada', 'casa'])] + ['sim'] * r.randrange(2),
                    ['casa', 'publica'], ['casa', 'publica', r.choice(list(T.PUBLICA))] + ['sim'] * r.randrange(2), ['casa', 'licao', next((x['pid'] for x in L.em_casa(E) if x.get('obra') is not None), alguem()), 'obra'], ['casa', 'cuida', r.choice(['fogo', minha])], ['casa', 'escreve'], ['casa', 'conta', 'guarda', str(r.randint(1, 30))],
                    ['casa', 'conta', 'tira', str(r.randint(1, 30))], ['casa', 'conta', alguem()], ['casa', 'testa', r.choice(list(T.TESTA)), alguem()], ['casa', 'solta', alguem()], ['ver'], ['casa', 'ver'],
                    ['responde', r.choice('abcd')], ['responde', r.choice('abcd')], ['responde', r.choice('abcd')], ['casa', 'publica', 'preco'], ['casa', 'publica', 'preco', r.choice(['segurar', 'subir', 'entregar', 'esconder', 'forjado', 'acompanhar'])]])
    antes = prata(E)
    try:
        if cmd[0] == 'responde':
            reg = (O.oc(E).get('oficina/visita') or {}).get('aberta')
            if not reg: continue
            op_ = sorted((E['mundo'].get('caixa') or {}).get(reg['xid'], {}).get('opcoes') or 'abcd'); cmd = ['responde', reg['xid'], r.choice(op_)]
        t = q(O.comando, E, cmd); feitos[cmd[1] if cmd[0] == 'casa' else cmd[0]] = feitos.get(cmd[1] if cmd[0] == 'casa' else cmd[0], 0) + 1
        if V: print(' '.join(cmd), '->', str(t)[:200])
    except SystemExit as x:
        if V: print(' '.join(cmd), 'x', x)
    except Exception as x:
        import traceback; exc.append((cmd, repr(x), traceback.format_exc().splitlines()[-3]))
    if prata(E) != antes: prata_mudou.append((cmd, antes, prata(E)))
    if i % 4 == 0:
        try:
            if i % 16 == 0: q(ato.passa, E, EU, r.choice([4, 4, 8]), 'descansar')          # o dia do jogo inteiro, de verdade
            import caixa
            for _ in range(r.choice([3, 7, 14, 28])):                   # a virada da oficina inteira (porta, semana, mês, ano), um dia por vez
                ap(E, ['relogio', 6])
                if P(E)['estado'] != 'vivo': break
                q(caixa.virada, E); O.virada(E)
        except Exception as x:
            import traceback; exc.append((['dias'], repr(x), traceback.format_exc().splitlines()[-3]))
    feitos_n = sum(feitos.values())
    if (time.process_time() - T1 > prazo or feitos_n >= (10 ** 9 if 'longa' in sys.argv else 90)) and E['relogio']['dia'] - d0 >= MIN_DIAS and feitos_n >= MIN_CMD or E['relogio']['dia'] - d0 > 800 and feitos_n >= MIN_CMD or time.process_time() - T1 > prazo * 6: break
q(L.linhas_mesa, E); q(L.linhas_voce, E); q(L.linhas_mestre, E); v = estado.valida(E)
meta(15, sum(feitos.values()) >= MIN_CMD and E['relogio']['dia'] - d0 >= MIN_DIAS and not exc and not prata_mudou and not v and not O.FALHAS and not E.get('_oficina_moles'),
     f'{sum(feitos.values())} comandos que passaram (mínimo {MIN_CMD}), {E["relogio"]["dia"] - d0} dias (mínimo {MIN_DIAS}); feitos {feitos}; exceções {exc[:2]}; prata mudou {prata_mudou[:2]}; valida {v[:2]}; recusas do gravador {O.FALHAS[:2]} {E.get("_oficina_moles", 0)}')

# 16. todos os ramos pela porta do jogo: os oito sonhos (sim e não), o "não", as lições, a porta, o livro, a conduta de quem saiu, o que chega depois, a chegada, a ficha
exc = []; O.FALHAS.clear(); mud = []
def tenta(nome, f):
    try: return f()
    except SystemExit as x: return f'recusa: {x}'
    except Exception as x:
        import traceback; exc.append((nome, repr(x), traceback.format_exc().splitlines()[-3].strip()))
E0 = casa(mundo()); rico(E0, 600); carga(E0, metal_0=20, metal_2=2); k = povo(E0)[0]; toma(E0, k)
ap(E0, ['pessoa', EU, 'marca.caderno.mat/ferro', 'poe', dict(t='o ferro', d=1)], ['pessoa', EU, 'marca.caderno.mat/cobre', 'poe', dict(t='o cobre', d=2)])
B0 = pickle.dumps(E0)
def novo():
    E = pickle.loads(B0); estado.da_etapa_registra(E); return E
def checa(E, nome, antes):
    if estado.valida(E): exc.append((nome, 'valida', estado.valida(E)[:2]))
    if prata(E) != antes: mud.append((nome, antes, prata(E)))
for s in T.SONHOS:
    for letra in 'ab':
        E = novo(); muda_ap(E, k, sonho=s); a0 = prata(E)
        out = tenta(s + letra, lambda: L.resolve(E, dict(quem=k, tipo='sonho'), letra)); checa(E, s + letra, a0)
        if V: print(s, letra, out)
        for dd in (28, 91, 182, 364, 455):
            ap(E, ['relogio', 6 * 91])
            a0 = prata(E); tenta('vens ' + s + letra, lambda: O._vens(E)); checa(E, 'vens ' + s + letra, a0)
for letra in 'ab':
    E = novo(); a0 = prata(E); tenta('nao' + letra, lambda: L.resolve(E, dict(quem=k, tipo='nao'), letra)); checa(E, 'nao' + letra, a0)
for letra in 'abcd':
    E = novo(); ap(E, ['pessoa', k, 'maestria.forja', 'poe', 4]); a0 = prata(E); tenta('passa' + letra, lambda: L.resolve(E, dict(quem=k, tipo='passa'), letra)); checa(E, 'passa' + letra, a0)
    for _ in range(4):
        ap(E, ['relogio', 6 * 40]); a0 = prata(E); tenta('vens passa', lambda: O._vens(E)); checa(E, 'vens passa', a0)
E = novo(); muda_ap(E, k, licoes=['fogo', 'malho', 'segredo', 'balança', 'nome'])      # as lições dadas de verdade, uma a uma, são a meta 18
folga(E); e1 = tenta('escreve', lambda: q(O.comando, E, ['casa', 'escreve'])); livro = len(m(E).get('livro') or [])
ap(E, ['pessoa', k, 'maestria.forja', 'poe', 4])
for como in ('martelo', 'prata', 'brasa'):
    E2 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E2); a0 = prata(E2); e2 = tenta('porta ' + como, lambda: q(O.comando, E2, ['casa', 'porta', k, lid(E2), como, 'sim'])); checa(E2, 'porta', a0)
    if V: print(como, e2)
portas = 'abre porta' in str(e2)
for ato_ in T.ATOS:
    E3 = pickle.loads(pickle.dumps(E2)); estado.da_etapa_registra(E3); y = L._esc(E3, EU); y['fora'][-1].update(viu={ato_: 9}, vu={ato_: 1}); ap(E3, L._esc_ef(E3, y))
    for i in range(30):
        ap(E3, ['relogio', 28]); a0 = prata(E3); tenta('conduta ' + ato_, lambda: L._ap(E3, L.semana(E3), 'semana')); checa(E3, 'conduta ' + ato_, a0)
    L._ap(E3, L.viu_ef(E3, ato_), 'x')
    for _ in range(25): L._ap(E3, L.viu_ef(E3, ato_), 'x')
    ap(E3, ['mundo', 'oculto', 'oficina/desde', 'poe', 1], ['relogio', 6 * 60]); tenta('chegou', lambda: L.chegou(E3, EU)); tenta('chegou2', lambda: L.chegou(E3, EU))
    tenta('tela', lambda: (L.linhas_voce(E3), L.linhas_mesa(E3), L.linhas_mestre(E3), L.ditado(E3, EU), G.passa('fala.conta', 0, E3, EU, k, 'médio', 'x') if False else L._fala(E3, EU, k, 'médio', 'x')))
E4 = novo(); G.junta('gente.ver', E4, k); ap(E4, ['pessoa', k, 'estado', 'poe', 'morto']); a0 = prata(E4); tenta('morreu', lambda: L.morreu(E4, k)); checa(E4, 'morreu', a0)
meta(16, not exc and not mud and not O.FALHAS and livro >= 2 and portas, f'livro {livro} páginas ({str(e1)[:40]}), porta {portas}; exceções {exc[:3]}; prata mudou {mud[:3]}; recusas {O.FALHAS[:2]}')

# 17. a fama que a tela diz é a que a ficha leva: em cada letra que mexe na fama, com fama 0, 1 e 9
ruins = []; n = mexeu = 0
for tem in (0, 1, 9):
    for tipo, sonho_, letra in (('passa', 'passar', 'a'), ('passa', 'passar', 'c'), ('sonho', 'nome_limpo', 'b'), ('sonho', 'ferro_de_matar', 'b'), ('nao', None, 'b')):
        E = casa(mundo()); g = povo(E)[0]; toma(E, g); ap(E, ['pessoa', g, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'fama', 'soma', tem - (P(E).get('fama') or 0)])
        if sonho_: muda_ap(E, g, licoes=['fogo', 'malho', 'nome'], sonho=sonho_)
        f0 = P(E).get('fama') or 0; t = ' '.join(q(L.resolve, E, dict(tipo=tipo, quem=g, k='aprendiz', eu=EU), letra) or []); d_ = (P(E).get('fama') or 0) - f0; dito = [int(x) for x in re.findall(r'[Ff]ama ([+-]\d+)', t)]; n += 1; mexeu += d_ != 0
        if sum(dito) != d_ or 0 in dito: ruins.append((tem, tipo, letra, t[:90], d_))
    E = mundo(); ap(E, ['pessoa', EU, 'fama', 'soma', tem - (P(E).get('fama') or 0)]); porta_ = L.fama_no_texto(E, EU, 'o senhor: fama -2')
    if porta_ != ('o senhor: fama igual' if tem == 0 else f'o senhor: fama -{min(tem, 2)}'): ruins.append((tem, porta_))
fixos = re.findall(r"[^\n]{20}Fama [+-]\d[^\n]{5}", open('legado.py', encoding='utf-8').read())
meta(17, not ruins and not fixos and mexeu >= 8, f'{n} letras com fama 0, 1 e 9: a tela e a ficha iguais, {mexeu} mexem; erradas {ruins[:3]}; números fixos na fonte {fixos[:2]}')

# 18. AS SETE LIÇÕES, uma a uma, com `ato.passa` de verdade, corpo comum e casa sem canto nenhum: param, dizem quanto falta, seguem de onde pararam; e o que a tela promete de cada uma acontece
def treino(E, k): return ((P(E, k).get('treino') or {}).get('forja') or 0)
def uma_semana(E):
    """a semana dos aprendizes, com a mão deles parada em Aprendiz: (o treino que cada um ganhou, as peças novas)"""
    a = {x['pid']: treino(E, x['pid']) for x in L.em_casa(E)}; its = set(E['itens']['itens']); L._ap(E, L.semana(E), 'semana'); return {k: treino(E, k) - v for k, v in a.items()}, [E['itens']['itens'][i] for i in E['itens']['itens'] if i not in its]
ruins = []; quanto = {}
for lic in T.LICOES:
    E = casa(mundo_p()); k = povo(E)[0]; toma(E, k); ap(E, ['pessoa', EU, 'marca.caderno.mat/ferro', 'poe', dict(t='o ferro', d=1)], ['pessoa', k, 'lugar', 'poe', lid(E)])
    if m(E)['oficina_x']['canto'] or P(E)['corpo'].get('cansaco'): ruins.append((lic, 'a casa tem canto, ou o corpo não está descansado'))
    if lic == 'nome': muda_ap(E, k, licoes=['fogo', 'erro', 'balança'])
    pagou = prata(E); dela = len(set(m(E, k).get('caderno') or {}) & set(m(E)['caderno'])); t1 = q(O.comando, E, ['casa', 'licao', k, lic]); feitos_ = (L.linha(E, k).get('meia') or {}).get(lic, 0)
    if 'PAROU' not in t1 or not 0 < feitos_ < T.NUM['licao'] or f'{feitos_} de {T.NUM["licao"]} blocos' not in t1 or not re.search(rf'Faltam? {T.NUM["licao"] - feitos_},', t1): ruins.append((lic, 'a tela da parada', t1[:200]))
    if lic in L.linha(E, k)['licoes']: ruins.append((lic, 'aprendeu antes da hora'))
    folga(E, k); t, n_ = segue(E, ['casa', 'licao', k, lic], (k,)); quanto[lic] = n_ + 2
    x = L.linha(E, k)
    if lic not in x['licoes'] or (x.get('meia') or {}).get(lic) or 'aprende' not in t or prata(E) != pagou: ruins.append((lic, t[:200])); continue
    carga(E, metal_0=4); mc = P(E)['carga']['metal:0']; tr, pecas_ = uma_semana(E)
    if lic in ('fogo', 'segredo') and tr[k] != T.NUM['blocos_semana'] + T.NUM['por_bloco']: ruins.append((lic, 'treino', tr))
    if lic == 'malho' and not (len(pecas_) == 1 and pecas_[0]['cat'] == 0 and pecas_[0]['feito_por'] == k and pecas_[0]['dono'] == EU and mc - P(E)['carga'].get('metal:0', 0) == 2): ruins.append((lic, 'a peça da semana', pecas_, mc))
    if lic != 'malho' and pecas_: ruins.append((lic, 'peça sem a lição do malho', pecas_))
    if lic == 'segredo' and len(set(m(E, k).get('caderno') or {}) & set(m(E)['caderno'])) != dela + 1: ruins.append((lic, 'a página não passou'))
    if lic == 'balança' and not L.atende(E) or lic != 'balança' and lic != 'nome' and L.atende(E): ruins.append((lic, 'o balcão com você fora', L.atende(E)))
    if lic == 'erro' and 'obra/a_que_lamenta' not in (m(E, k).get('caderno') or {}): ruins.append((lic, 'a peça que mais lamenta não está no caderno dele'))
    if lic == 'erro':
        dur_ = lambda z: (L._nasce_peca(E, k, lid(E), None, EU, f'erro{z}', 'x')[0] or [0, 0, dict(dur=[9, 9])])[2]['dur']; import tabelas_pecas; ap(E, ['mundo', 'oculto', tabelas_pecas.MARCO, 'poe', 1]); muda_ap(E, k, licoes=[]); z_ = next((z for z in range(900) if dur_(z)[0] < dur_(z)[1]), None)      # o dado em que a obra dele sai tosca (dois 1 na mesma obra)
        muda_ap(E, k, licoes=['erro'])
        if z_ is None or dur_(z_)[0] < dur_(z_)[1]: ruins.append((lic, 'a obra tosca', z_))
    if lic == 'nao':
        com_ = O._de_la(L, 'tem_licao', E, 'nao', padrao=False); muda_ap(E, k, licoes=[])
        if not com_ or O._de_la(L, 'tem_licao', E, 'nao', padrao=False): ruins.append((lic, 'o curioso'))
    if lic == 'nome':
        muda_ap(E, k, licoes=x['licoes'] + ['malho']); carga(E, metal_0=2); _, p2 = uma_semana(E); i2 = p2 and p2[0]['id']
        if not p2 or (O.oc(E).get(f'peca/{i2}') or {}).get('sinal') != 'sinal': ruins.append((lic, 'a peça não leva o sinal dele', p2))
    if estado.valida(E): ruins.append((lic, estado.valida(E)[:2]))
meta(18, not ruins and all(v >= 2 for v in quanto.values()) and len(quanto) == 7, f'sem canto nenhum, corpo comum: vezes que o mesmo comando correu {quanto}; erradas {ruins[:4]}')

# 19. OS SONHOS: cada frase do sim e do não acontece. O da obra: os 9 blocos dos dois, guardados; feita, ele fica até você o mandar embora. Quem perde a prova fica o ano que disse
ruins = []; ate_ = {}
def sonho(s, letra, **campos):
    E = casa(mundo()); k = povo(E)[0]; toma(E, k); rico(E, 400); carga(E, metal_0=6, metal_2=1); ap(E, ['pessoa', k, 'lugar', 'poe', lid(E)]); muda_ap(E, k, sonho=s, **campos); a0 = prata(E); its = set(E['itens']['itens'])
    t = ' '.join(q(L.resolve, E, dict(quem=k, tipo='sonho'), letra)); return E, k, t, [i for i in E['itens']['itens'] if i not in its], a0
def corre(E, n):
    """n dias da oficina: o que estava marcado chega no dia"""
    for _ in range(n): ap(E, ['relogio', 6]); O._vens(E)
def diz(nome, ok, *det): ruins.append((nome, *det)) if not ok else None
E, k, t, _, _ = sonho('obra', 'a'); diz('obra a: o metal', not P(E)['carga'].get('metal:2'), t); diz('obra a: aberta', L.linha(E, k).get('obra') == 0 and not L.linha(E, k).get('fica'))
t1 = q(O.comando, E, ['casa', 'licao', k, 'obra']); diz('obra a: para e diz', 'PAROU' in t1 and re.search(r'Faltam? \d', t1), t1); folga(E, k); t, n_ = segue(E, ['casa', 'licao', k, 'obra'], (k,)); ate_['obra'] = n_ + 2
diz('obra a: feita', 'refeita' in t and L.linha(E, k).get('fica') is True and L.linha(E, k).get('obra') is None, t)
muda_ap(E, k, sonho='porta'); t = ' '.join(q(L.resolve, E, dict(quem=k, tipo='sonho'), 'b')); diz('fica: quem deu a palavra não vai', L.linha(E, k) and 'fica' in t, t)
ap(E, *O.vem_ef(E, E['relogio']['dia'] + 1, 'p:vai', dict(pid=k))); corre(E, 3); diz('fica: nem quando chega o dia de ir', L.linha(E, k))
q(O.comando, E, ['casa', 'solta', k]); diz('fica: até você o mandar embora', not L.linha(E, k))
E, k, t, _, _ = sonho('obra', 'b'); d_ = E['relogio']['dia']; diz('obra b', any('bra' in str(f) for f in P(E, k).get('feridas') or [P(E, k).get('ferida')]) and L.linha(E, k)['erra'] == d_ + 28 and uma_semana(E)[0][k] == 0, t, P(E, k).get('feridas'))
E, k, t, _, _ = sonho('passar', 'a', licoes=['fogo', 'malho', 'nome'], perto=2); ap(E, ['pessoa', k, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'maestria.forja', 'poe', 4]); c1 = L.chance_dia(E, L.linha(E, k)); muda_ap(E, k, paz=False); diz('passar a', L.linha(E, k)['perto'] == 3 and c1 == 2 * L.chance_dia(E, L.linha(E, k)) > 0, c1)
E, k, t, _, _ = sonho('passar', 'b'); g0 = uma_semana(E)[0][k]; ap(E, ['relogio', 6 * 57]); diz('passar b', g0 == 0 and uma_semana(E)[0][k] > 0, g0)
E, k, t, _, a0 = sonho('porta', 'a'); m0 = P(E)['moedas']; ap(E, ['pessoa', k, 'maestria.forja', 'poe', 0]); corre(E, 365); diz('porta a: volta em um ano', P(E)['moedas'] == m0 + 150 and prata(E) == a0, P(E)['moedas'] - m0); e_ = q(O.comando, E, ['casa', 'porta', k, lid(E), 'brasa']); diz('porta a: abre quando quiser', 'abre porta' in e_, e_)
E, k, t, _, a0 = sonho('porta', 'a'); ap(E, ['pessoa', k, 'moedas', 'soma', -P(E, k)['moedas']], ['estoque', lid(E), 'prata', 'soma', P(E, k)['moedas']]); m0 = P(E)['moedas']; corre(E, 366); diz('porta a: se ele os tiver', P(E)['moedas'] == m0 and any(v[1] == 'p:paga' for v in (O.oc(E).get('oficina/dilema') or {}).get('vem') or []), P(E)['moedas'] - m0)
E, k, t, _, _ = sonho('porta', 'b'); diz('porta b', not L.linha(E, k), t)
E, k, t, _, _ = sonho('nao_quer', 'a'); f0 = P(E).get('fama') or 0; foi = not L.linha(E, k); corre(E, 183); diz('nao_quer a: vai e volta um dia', foi and (P(E).get('fama') or 0) == f0 + 1, t)
E, k, t, _, _ = sonho('nao_quer', 'b'); diz('nao_quer b', L.linha(E, k)['amargo'] and uma_semana(E)[0][k] == 0)
E, k, t, novas, _ = sonho('ferro_de_matar', 'a'); mm = P(E)['carga'].get('metal:0', 0); pv0 = str(P(E, k).get('feridas')); pop0 = E['lugares'][lid(E)]['pop']; nt = len(E['_novos']); corre(E, 28); diz('ferro_de_matar a', mm == 4 and len(novas) == 1 and E['itens']['itens'][novas[0]]['dono'] == k and (str(P(E, k).get('feridas')) != pv0 or E['lugares'][lid(E)]['pop'] == pop0 - 1), t, mm, novas)
E, k, t, _, _ = sonho('arado', 'a'); com = (E['lugares'][lid(E)].get('produz') or {}).get('comida'); base_ = (mundo()['lugares'][lid(E)].get('produz') or {}).get('comida'); muda_ap(E, k, licoes=['malho']); _, p_ = uma_semana(E); diz('arado a', (not base_ or abs(com / base_ - 1.02) < .001) and p_ and p_[0]['tipo'] == 'ferramenta', com, base_, p_)
E, k, t, novas, _ = sonho('arado', 'b'); diz('arado b', len(novas) == 1 and E['itens']['itens'][novas[0]]['dono'] == EU and E['itens']['itens'][novas[0]]['dur'][0] == E['itens']['itens'][novas[0]]['dur'][1] and P(E)['carga'].get('metal:0') == 4 and not L.linha(E, k), t)
E, k, t, novas, _ = sonho('ferro_de_matar', 'b'); diz('ferro_de_matar b: a arma existe, é dele, e saiu do seu metal', P(E)['carga'].get('metal:0', 0) == 4 and len(novas) == 1 and E['itens']['itens'][novas[0]]['dono'] == k == E['itens']['itens'][novas[0]]['feito_por'] and E['itens']['itens'][novas[0]]['nome'] in t and not estado.valida(E), t, novas)
E = casa(mundo()); k = povo(E)[0]; toma(E, k); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', -P(E)['carga'].get('metal:0', 0)], ['pessoa', EU, 'fama', 'soma', 5]); muda_ap(E, k, sonho='ferro_de_matar'); its = set(E['itens']['itens']); t = ' '.join(q(L.resolve, E, dict(quem=k, tipo='sonho'), 'b')); diz('ferro_de_matar b, sem metal: nem arma nem fama', set(E['itens']['itens']) == its and P(E)['fama'] == 5 and 'não acha' in t, t)
diz('nome_limpo: ninguém compra nada', not re.search(r'compra', T.SONHOS['nome_limpo'][2]))
E, k, t, _, _ = sonho('nome_limpo', 'a'); diz('nome_limpo a', any('nome de verdade' in str(P(E, g).get('memoria')) for g in povo(E, menos=(k,))), t)
E = casa(mundo()); k = povo(E)[0]; toma(E, k); carga(E, metal_0=4); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 8], ['pessoa', k, 'lugar', 'poe', lid(E)]); d_ = E['relogio']['dia']; t = ' '.join(q(L.resolve, E, dict(quem=k, tipo='passa'), 'd')); diz('a prova ganha', 'fica um ano' in t and L.linha(E, k)['fica_ate'] >= d_ + 364, t)
ap(E, *O.vem_ef(E, d_ + 30, 'p:vai', dict(pid=k))); corre(E, 200); a_ = L.linha(E, k); corre(E, 170); diz('fica um ano, e depois vai', a_ and not L.linha(E, k), a_)
for visto_ in range(T.SINAL_VIU + 1):      # quem quer ficar: a recusa só diz o querer depois de ele o ter visto
    E = casa(mundo()); k = povo(E)[0]; toma(E, k); fl_ = next(l_ for l_, v_ in sorted(E['lugares'].items()) if v_.get('pop') and l_ != lid(E)); muda_ap(E, k, sonho='ficar', visto=visto_); r_ = []
    for mao_ in (0, 4):
        ap(E, ['pessoa', k, 'maestria.forja', 'poe', mao_])
        try: q(O.comando, E, ['casa', 'porta', k, fl_]); r_.append('')
        except SystemExit as x_: r_.append(str(x_))
    diz(f'a porta de quem quer ficar, visto {visto_}', all(r_) and all(('quer ficar' in x_) == (visto_ >= T.SINAL_VIU) for x_ in r_) and (visto_ >= T.SINAL_VIU or 'não tem mão' in r_[0]), r_)
meta(19, not ruins, f'a obra em {ate_["obra"]} vezes; promessas que não se cumpriram {ruins[:4]}')

# 20. AS ESCOLHAS PESAM: cada resposta à requisição custa e dá o que a tela disse antes, e cada jura da escola faz a sua coisa quando a turma sai
import reinos_mesa as RM, quedas
ruins = []; achou = 0; ficou = 0
def vento_(k, metal=30):
    E = casa(mundo()); d_ = E['relogio']['dia']; ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', metal - P(E)['carga'].get('metal:0', 0)], ['mundo', 'oculto', 'oficina/vento', 'poe', {lid(E): dict(k=k, dia=d_, ate=d_ + 40, o=None)}])
    if not quedas._senhor(E, lid(E)): ap(E, ['pessoa', povo(E)[-1], 'papel', 'poe', 'capitão'])
    return E
E = vento_('requisicao'); t = q(O.comando, E, ['casa', 'publica', 'preco']); s_ = quedas._senhor(E, lid(E)); diz('a tela diz o custo das três', all(x in t for x in ('entregar (', 'esconder (1 em 5', 'o dobro', 'forjado (3 blocos', P(E, s_)['nome'])), t)
t = q(O.comando, E, ['casa', 'publica', 'preco', 'entregar']); import fala; c_ = fala.conta(E, EU, s_, 'médio'); diz('entregar: 1 em 10, e um favor do senhor que a fala conta', P(E)['carga'].get('metal:0') == 27 and (m(E).get('favor') or {}).get(s_) == E['relogio']['dia'] and P(E, s_)['nome'] in t and 'nó a favor' in str(c_), t, c_)
for semente in range(24):
    E = vento_('requisicao'); ap(E, ['relogio', 6 * semente]) if semente else None; v_ = dict(E['mundo']['oculto']['oficina/vento']); v_[lid(E)]['ate'] += 60; ap(E, ['mundo', 'oculto', 'oficina/vento', 'poe', v_]); t = q(O.comando, E, ['casa', 'publica', 'preco', 'esconder']); n_ = P(E)['carga'].get('metal:0'); achou += n_ == 24; ficou += n_ == 30; diz('esconder: tudo ou o dobro', n_ in (24, 30) and ('dobro' in t) == (n_ == 24) and not m(E).get('favor'), n_, t)
diz('esconder: às vezes acham', achou and ficou > achou, achou, ficou)
E = vento_('requisicao'); t0 = estado.agora(E); f0 = P(E).get('fama') or 0; t = q(O.comando, E, ['casa', 'publica', 'preco', 'forjado']); diz('forjado: 3 blocos e o nome', estado.agora(E) - t0 == T.NUM_FORJA == 3 and P(E)['carga'].get('metal:0') == 27 and (P(E).get('fama') or 0) == f0 + 1 and not estado.valida(E), t, estado.agora(E) - t0)
E = vento_('requisicao', 2); k = povo(E)[0]; toma(E, k); muda_ap(E, k, licoes=['malho'])      # a semana vira no meio dos 3 blocos, e o aprendiz do malho gasta 2: o do senhor já está separado
while E['relogio']['dia'] % 7: ap(E, ['relogio', 6])
ap(E, ['relogio', 5 - E['relogio']['bloco']]) if E['relogio']['bloco'] < 5 else None; v_ = dict(E['mundo']['oculto']['oficina/vento']); v_[lid(E)]['ate'] += 60; ap(E, ['mundo', 'oculto', 'oficina/vento', 'poe', v_]); d_ = E['relogio']['dia']; f0 = P(E).get('fama') or 0
try: t = q(O.comando, E, ['casa', 'publica', 'preco', 'forjado'])
except SystemExit as x_: t = f'RECUSA {x_}'
diz('forjado: a semana no meio não o faz falhar', t.startswith('Você entrega já batido') and E['relogio']['dia'] == d_ + 1 and P(E)['carga'].get('metal:0', 0) < 2 and (P(E).get('fama') or 0) == f0 + 1 and not estado.valida(E), t, P(E)['carga'].get('metal:0'))
E = vento_('requisicao'); ap(E, ['relogio', 42]); L._requisicao_semana(E, EU); diz('calar: leva, e ninguém fica devendo', P(E)['carga'].get('metal:0') == 27 and not m(E).get('favor'))
E = vento_('fome_de_ferro'); t = q(O.comando, E, ['casa', 'publica', 'preco']); diz('fome de ferro: a tela diz o que cada uma custa', all(f'{x} (' in t for x in T.RESPOSTAS_VENTO['fome_de_ferro']), t)
def turma(jura, guerra, semente=0):
    E = casa(mundo()); al = povo(E)[:4]; d_ = E['relogio']['dia']; ap(E, ['pessoa', al[3], 'maestria.forja', 'poe', 4], ['pessoa', EU, 'fama', 'soma', 5]); [ap(E, ['relogio', 6]) for _ in range(semente)]
    if guerra: F = RM.Folha(E); RM._declara(E, F, 'r_quitania', RM.HOJE, None, lambda *a, **k: None); F.aplica('(segredo do Mestre) a guerra da prova')
    est = E['lugares'][lid(E)]['estoque']; ap(E, ['estoque', lid(E), 'metal:0', 'soma', 40 - est.get('metal:0', 0)]); y = L._esc(E, EU); y['casa'] = dict(lid=lid(E), leis=dict(entra='precisa', ensina='porta', jura=jura), prof=al[3], formados=0, alunos=al[:3], turma=E['relogio']['dia'] - 181); ap(E, L._esc_ef(E, y)); E['turno']['notas'] = []; its = set(E['itens']['itens']); a0 = prata(E); z0 = dict((E['mundo']['oculto'].get(f'oficina/praca/{lid(E)}') or {}).get('diz') or {})
    dias(E, 1); return E, [E['itens']['itens'][i] for i in E['itens']['itens'] if i not in its], prata(E) == a0 and not estado.valida(E), z0
for g_ in (False, True):
    E, novas, bem_, _ = turma('nada', g_); W_ = RM.guerras(E); F = RM.Folha(E); L_ = [(F.tem(RM._caixa_do_lado(E, W_[0], l, RM._campeao(E, W_[0], l))), l) for l in ('def', 'atq')] if g_ else []
    diz('nada: sem guerra, nada; com guerra, três lanças ao lado mais rico', bem_ and (not novas if not g_ else len(novas) == 3 and {x['dono'] for x in novas} == {RM._campeao(E, W_[0], max(L_)[1])} and RM.soma_armas([(it_['cat'], d2) for it_, d2 in RM._conta(E, W_[0]['fr'], max(L_)[1]).values()]) >= 1 and any('três lanças' in n_ for n_ in E['turno']['notas'])), g_, len(novas), bem_, L_, E['turno']['notas'])
quebrou = 0
for semente in range(12):
    E, novas, bem_, z0 = turma('casa', True, semente); z1 = (E['mundo']['oculto'].get(f'oficina/praca/{lid(E)}') or {}).get('diz') or {}; q_ = any('quebrou a jura' in n_ for n_ in E['turno']['notas']); quebrou += q_
    diz('casa: não arma ninguém; a praça diz que responde; quebrada, custa fama', bem_ and not novas and z1.get('responde', 0) > z0.get('responde', 0) and P(E)['fama'] == 5 - q_, novas, z0, z1, P(E)['fama'], E['turno']['notas'])
diz('casa: quebra-se às vezes', 0 < quebrou < 12, quebrou)
meta(20, not ruins, f'requisição: achado {achou} de 24; jura quebrada {quebrou} de 12; erradas {ruins[:3]}')

print(f'\n{len(ERROS)} falha(s) em {time.process_time() - T0:.1f} s de processador' + (f': {ERROS}' if ERROS else ''))
sys.exit(1 if ERROS else 0)
