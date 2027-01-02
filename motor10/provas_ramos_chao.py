#!/usr/bin/env python3
"""provas_ramos_chao.py — a área 10, 2ª leva: os pares prova, chao e leito. Listas, a cadeia de cada lado pelo comando com gravação, a matriz, 200 sorteados e 40 dias numa CÓPIA do save (o save não é tocado).
Uso: python3 provas_ramos_chao.py            (a prova)
     python3 provas_ramos_chao.py forca [N]  (o ganho dos lados de luta)"""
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


import luta, pessoas, ganchos as G, ramos, tabelas_ramos as TR
G.carrega(); G.registra_banco()
import ramos_chao as RC, tabelas_ramos_chao as TC, ramos_mundo as RM
MEUS = TC.FEITOS
MODS = ('ramos', 'ramos_mundo', 'ramos_chao', 'ramos_oficio', 'ramos_rua')


def pes(n, k=None, fundo=None, arma='espada', nv=20):
    p = pessoas.veste(pessoas.padrao(n, nv, molde='guerreiro'), arma=(arma, 2), armadura=('malha', 2))
    if k: p['ramo'] = dict(k=k, fundo=fundo, usos={}, par2=None); p['da_var'] = ['ramo']
    return p


def ganho(na, nb, fundo=None, N=1500, vazio=False):
    """quantos pontos em 100 de Todo Leito, em UM do grupo A, põe na chance de A vencer"""
    def lado(pre, n, k): return [pes(f'{pre}{i}', k if i == 0 else None, fundo if i == 0 else None) for i in range(n)]
    _R.seed(5); base = luta.duelos(lambda: lado('a', na, None), lambda: lado('b', nb, None), N, var=True)[0]
    _R.seed(5); com = luta.duelos(lambda: lado('a', na, 'todo_leito'), lambda: lado('b', nb, None), N, var=True)[0]
    return com - base


if sys.argv[1:2] == ['forca']:
    N = int((sys.argv[2:] or [4000])[0]); e = 100 / N ** .5 + 1
    for na, nb in ((1, 1), (2, 2), (2, 3)):
        f, r = ganho(na, nb, N=N), ganho(na, nb, 'remate', N=N)
        confere(f <= 5 + e and r <= 7 + e, f'todo_leito {na}x{nb}: Firmada {f:+} · remate {r:+}')
    sys.exit(1 if FALHAS else 0)


def umas_lutas():
    out = []
    for i in range(40):
        _R.seed(100 + i); S = luta.nova([pes('a0'), pes('a1')], [pes('b0'), pes('b1')], var=True, quieto=True)
        calado(luta.corre, S); out.append((list(S['log']), [f['pv'] for f in S['L']]))
    return out


def marca(): print(f'      [{time.time() - T0:.0f} s]')
print('C1 · as listas e o dado')
confere(set(MEUS) <= set(TR.FEITOS) and all(k in TR.TELA for k in MEUS), 'os seis lados ligados, com tela')
confere(all(TR.PARES[p][1] in TR.FEITOS and TR.PARES[p][2] in TR.FEITOS for p in ('prova', 'chao', 'leito')), 'os dois lados de cada pergunta entram juntos')
confere('flecha_so' in TR.FEITOS and 'batida' in TR.FEITOS, 'o par presa entrou inteiro (ramos_presa.py)')      # (variedade) a 3ª leva
com = umas_lutas(); guarda = {k: list(v) for k, v in G._REG.items()}
for k in list(G._REG): G._REG[k] = [x for x in G._REG[k] if x[-1].__module__ not in MODS]
sem = umas_lutas(); G._REG.clear(); G._REG.update(guarda)
confere(com == sem, '40 lutas var sem nenhum lado: log e PV iguais com e sem os ganchos da área')

# ---------- a cópia do save ----------
_TMP = tempfile.TemporaryDirectory(prefix='provas_chao_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
import estado, ato, agora, etapa_variedade, caca, tabelas_mundo as TMU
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


def cmd(*c, fome=False):
    if not fome: alimenta(le())
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): ramos.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)


def diz(ok, esperado, *c):
    r, t = cmd(*c)
    confere(r == ok and (not esperado or esperado in t), f"{' '.join(c)} → {'faz' if ok else 'recusa'}" + ('' if r == ok and (not esperado or esperado in t) else f': {t[:200]}'))
    return t


CLASSE = dict(propria_pele='boticario', pele_alheia='boticario', estaca='chamador', raiz='chamador', todo_leito='erveiro', leito_contado='erveiro')
FEITO = dict(colheu_ali={'x': 8}, noite_ali={'x': 4}, dia_ao_lado={'x': 7}, outro_provou=1)
FEITO['v:tratamentos'] = 10


_TOMA = {}
def toma(lado, degrau=1, fundo=None, passado=True):
    """a classe do par, firmada, com o passado que o chama, e o lado escolhido pelo comando (a segunda vez sai pronta da memória)"""
    ch = (lado, degrau, fundo, passado)
    if ch in _TOMA:
        E = pickle.loads(_TOMA[ch]); estado.da_etapa_registra(E); estado.grava(E); return E
    E = limpo(); ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': CLASSE[lado], 'via': 'mestre'}])
    ef = [['pessoa', EU, 'classe', 'degrau', 1], ['pessoa', EU, 'moedas', 'soma', 40]]
    if passado: ef += [['pessoa', EU, 'marca.ramo_conta', 'poe', FEITO], ['pessoa', EU, 'marca.caderno.mat/ferro@defeito', 'poe', dict(d=1, t='o que cobra')]]
    if lado == 'pele_alheia':
        i = next(k for k, it in E['itens']['itens'].items() if it.get('dono') not in (None, EU) and E['gente'].get(it['dono'], {}).get('estado') == 'vivo'); E['itens']['itens'][i]['feito_por'] = EU
    ap(E, *ef); estado.grava(E)
    ok, t = cmd('escolhe', lado, 'sim')
    if not ok: confere(False, f'escolhe {lado}: {t}')
    if degrau == 2:
        E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E)
        if fundo: diz(True, '', 'plena', fundo, 'sim')
    _TOMA[ch] = pickle.dumps(le()); return le()


def aqui(E): return [k for k, g in E['gente'].items() if estado.onde(E, k) == estado.onde(E, EU) and k != EU and g['estado'] == 'vivo' and (g.get('idade') or 25) >= 20 and g.get('papel') != 'criança' and not g.get('feridas')]
def limpa_valida(E, quando): v = [x for x in estado.valida(E) if x not in V_ANTES]; confere(not v, f'estado.valida sem nada novo depois de {quando}' + (f': {v[:2]}' if v else ''))
def alimenta(E):
    z = [['pessoa', EU, k, 'soma', -v] for k, v in E['gente'][EU]['corpo'].items() if k in ('fome', 'sede', 'sono', 'cansaco', 'frio') and v > 0]
    if E['gente'][EU].get('cansaco'): z.append(['pessoa', EU, 'cansaco', 'soma', -E['gente'][EU]['cansaco']])
    if z: ap(E, *z); estado.grava(E)
def dias(n):
    E = le()
    for d in range(n):
        alimenta(E)
        r = calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
        if isinstance(r, str): confere(False, f'o dia parou: {r[:120]}'); break
    estado.grava(E)
    return E
def chama_dever(E, lado):
    m = copy.deepcopy(E['gente'][EU]['marca']['ramo']); m['prox'][lado] = E['relogio']['dia']; m['ult'] = -99; ap(E, ['pessoa', EU, 'marca.ramo', 'poe', m]); estado.grava(E)
def recados(E): return ' | '.join(x[1] for x in (E['mundo'].get('oculto') or {}).get('ramos/recado') or [])


marca()
print('C2 · a cadeia de cada lado: do comando à gravação')
ramos.ap_s.n = 0
E = toma('propria_pele'); confere(ramos._lados(E['gente'][EU]) == ['propria_pele'] and E['gente'][EU]['marca']['ramo']['dev'] is None, 'propria_pele escolhida e gravada')
ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 3], ['pessoa', EU, 'carga.erva:0', 'soma', 3]); estado.grava(E)
import materiais as M
MAT = [n for n in M.MAT if M.MAT[n].get('trato')]
def mat_na_carga(E, n, q=2): ap(E, ['pessoa', EU, 'carga.' + M.chave(n), 'soma', q]); estado.grava(E)
E = le(); m1, m2 = [n for n in MAT if n != 'ferro'][:2]; mat_na_carga(E, m1)
E = le(); alimenta(E); antes = le()['gente'][EU]
t = diz(True, 'A página abre inteira', 'prova', m1); E = le(); p = E['gente'][EU]
confere(M.conhece(p, m1) and M.pagina(p, f'mat/{m1}@defeito') and p['carga'].get(M.chave(m1), 0) == antes['carga'][M.chave(m1)] - 1 and p['corpo']['cansaco'] >= antes['corpo']['cansaco'] + 2, 'abre: a página inteira, 1 unidade gasta, +2 de cansaço')
diz(False, 'não há mais "?"', 'prova', m1); diz(False, 'quem é da Própria Pele prova em si', 'prova', m1, 'em', aqui(E)[0])
m3 = None
for n in [x for x in MAT if x not in (m1, 'ferro')]:
    i = next(iter(k for k, it in E['itens']['itens'].items() if it.get('dono') == EU), None)
    m3 = n; break
E['itens']['itens'][i]['materia_de'] = m2; estado.grava(E)
confere(ramos.TR.LADOS['propria_pele'] and G.primeiro('venda.recusa', E, EU, i, aqui(E)[0]) is not None, 'fecha: a peça de matéria não provada não sai da mão')
diz(True, 'A página abre inteira', 'prova', i)
confere(G.primeiro('venda.recusa', le(), EU, i, aqui(E)[0]) is None, 'provada, a peça sai')
feridas = sem_rem = 0
for n in [x for x in MAT if x not in (m1, m2, 'ferro')][:14]:
    E = le(); mat_na_carga(E, n); E = le(); ap(E, ['pessoa', EU, 'carga.remédio', 'soma', -E['gente'][EU]['carga'].get('remédio', 0)]); alimenta(E); n0 = len(E['gente'][EU]['feridas']); estado.grava(E)
    ok, t = cmd('prova', n)
    if not ok: confere(False, t[:150]); break
    E = le()
    if len(E['gente'][EU]['feridas']) > n0: feridas += 1; confere('ferida grave' in t and E['gente'][EU]['feridas'][-1]['grave'], 'defeito provocado: a prova abre ferida grave'); break
confere(feridas == 1, 'o defeito sai em 14 provas')
for n in [x for x in MAT if x not in (m1, m2, 'ferro')][14:40]:
    E = le()
    if M.conhece(E['gente'][EU], n): continue
    ap(E, ['pessoa', EU, 'carga.' + M.chave(n), 'soma', 1], ['pessoa', EU, 'carga.remédio', 'soma', 1]); alimenta(E)
    for j in range(len(E['gente'][EU]['feridas']) - 1, -1, -1): ap(E, ['ferida', EU, 'sara', j])
    r0 = E['gente'][EU]['carga']['remédio']; estado.grava(E); ok, t = cmd('prova', n); E = le()
    if E['gente'][EU]['feridas']:
        confere(not E['gente'][EU]['feridas'][-1]['grave'] and E['gente'][EU]['carga'].get('remédio', 0) == r0 - 1, 'resposta provocada: com 1 remédio a ferida sai leve'); break
else: confere(False, 'a resposta não saiu')

E = toma('pele_alheia'); q = aqui(E)[0]
for x in aqui(E): pass
mat_na_carga(E, m1, 4); E = le()
import gente
ap(E, *gente.lembra(E, q, EU, 'da prova', 2, ajudou=True)); estado.grava(E); E = le()
n0 = E['gente'][EU]['moedas']; d0 = len(E['gente'][EU]['feridas'])
t = diz(True, 'A página abre inteira', 'prova', m1, 'em', q); E = le()
confere(M.conhece(E['gente'][EU], m1) and len(E['gente'][EU]['feridas']) == d0 and q in RC._sabem(E, EU), 'abre: a página sem nada no corpo dele')
confere('sabe como você aprende' in str(G.primeiro('venda.recusa', E, EU, 'qualquer', q)), 'fecha: quem provou não aceita mais nada')
for n in [x for x in MAT if x not in (m1, 'ferro')][:40]:
    E = le(); q2 = next((x for x in aqui(E) if RC._opiniao(E, x, EU) >= 0), None)
    if not q2: break
    ap(E, ['pessoa', EU, 'carga.' + M.chave(n), 'soma', 1], ['pessoa', EU, 'moedas', 'soma', 10]); alimenta(E); estado.grava(E)
    ok, t = cmd('prova', n, 'em', q2)
    if ok and 'ferida grave' in t: break
E = le(); confere('ferida grave' in t, 'defeito provocado: quem provou fica ferido')
dv = None
E = dias(3); chama_dever(E, 'pele_alheia')
for i in range(16):
    E = dias(1); dv = E['gente'][EU]['marca']['ramo'].get('dev')
    if dv: break
confere(dv and dv['lado'] == 'pele_alheia', f'o dever vem com o motivo real: {dv and dv["quem"]}')
if dv:
    E = le(); ap(E, ['pessoa', EU, 'lugar', 'poe', dv['onde']]); alimenta(E); estado.grava(E); diz(True, 'Feito', 'cumpre')
    confere(le()['gente'][EU]['marca']['ramo']['dev'] is None, 'cumprido e gravado')
E = toma('pele_alheia', 2, 'remate'); mat_na_carga(E, m2, 3)
diz(True, 'recebe 8 de prata', 'prova', m2, 'casa'); E = le(); mat_na_carga(E, MAT[5], 2)
diz(False, 'a cada 14 dias', 'prova', MAT[5], 'casa')

E = toma('estaca'); lugar = E['gente'][EU]['lugar']; ERMOS = [v for v in caca.ermos(E, lugar) if E['lugares'][v].get('tipo') == 'ermo']
confere(bool(ERMOS), f'há ermo vizinho na cópia ({lugar})')
A, B = ERMOS[0], ERMOS[-1]
ap(E, ['lugar', A, 'coleta.madeira:0', 'soma', 20]); estado.grava(E)
diz(True, 'Estaca fincada', 'estaca', 'finca', A); diz(True, 'A sua estaca', 'estaca')
E = dias(8); s = E['mundo']['oculto'][f'ramos/estaca/{EU}']
confere(sum(s['pilha'].values()) >= 1, f'abre: em 8 dias o monte tem {s["pilha"]}')
c0 = dict(le()['gente'][EU]['carga']); diz(True, 'Recolhido', 'estaca', 'recolhe'); confere(sum(le()['gente'][EU]['carga'].values()) > sum(c0.values()), 'o monte entra na carga')
E = le(); confere('Raro no chão alheio' in str(G.primeiro('coleta.recusa', E, EU, B if B != A else 'outro', 'metal:2')) and G.primeiro('coleta.recusa', E, EU, A, 'metal:2') is None, 'fecha: Raro só do seu')
def sem_ronda(E, n):
    k = f'ramos/estaca/{EU}'; ap(E, ['mundo', 'oculto', k, 'poe', dict(E['mundo']['oculto'][k], ronda=E['relogio']['dia'] - n)]); estado.grava(E)
sem_ronda(E, 34); E = dias(3); confere('arrancada' in recados(E) + '' or not E['mundo']['oculto'][f'ramos/estaca/{EU}'], 'defeito provocado: sem ronda, a estaca é arrancada')
confere(not E['mundo']['oculto'][f'ramos/estaca/{EU}'].get('lid'), 'e sumiu do estado')
E = toma('estaca'); cmd('estaca', 'finca', A); E = le(); sem_ronda(E, 34); diz(True, 'Divisa corrida', 'estaca', 'ronda'); E = dias(3)
confere(bool(E['mundo']['oculto'][f'ramos/estaca/{EU}'].get('lid')), 'resposta provocada: com a ronda, passado o prazo, ela está de pé')
E = toma('estaca'); cmd('estaca', 'finca', A); E = dias(8); k_ = f'ramos/estaca/{EU}'; m_ = sum(E['mundo']['oculto'][k_]['pilha'].values()); c0 = sum(E['gente'][EU]['carga'].values()); diz(True, 'O monte veio com você', 'estaca', 'ronda'); E = le()
confere(m_ >= 1 and sum(E['gente'][EU]['carga'].values()) >= c0 + m_ and not any(E['mundo']['oculto'][k_]['pilha'].values()), 'a ronda já traz o monte para a carga')
E = toma('estaca', 2, 'remate'); ap(E, ['lugar', A, 'coleta.madeira:0', 'soma', 20]); estado.grava(E); cmd('estaca', 'finca', A); E = dias(8)
confere(sum(E['mundo']['oculto'][f'ramos/estaca/{EU}']['pilha'].values()) >= 2, 'remate: 2 por semana')
# a estaca do mundo: um NPC vizinho que a tem leva 1 de cada 4
E = limpo(); d0 = RM.do_mundo
viz = next(k for k, g in E['gente'].items() if g['lugar'] in (E['lugares'][A].get('vizinhos') or []) and g['estado'] == 'vivo' and (g.get('nivel') or 1) >= 20 and k != EU)
RM.do_mundo = lambda E_, p_: dict(lado='estaca') if p_ is E_['gente'][viz] else d0(E_, p_)
ap(E, ['pessoa', EU, 'marca.caca', 'poe', dict(ermo=A)])
ef = RC._rendeu(E, E['gente'][EU], A, 'madeira:0', 8, EU)
confere(['pessoa', EU, 'carga.madeira:0', 'soma', -2] in ef, 'o mundo usa: de 8, 2 são de quem tem estaca ali')
ap(E, ['pessoa', EU, 'marca.caca', 'poe', None]); estado.grava(E); t = diz(True, 'no chão por 28 dias', 'estaca', 'arranca', A); E = le()
confere(not any(x[:3] == ['pessoa', EU, 'carga.madeira:0'] for x in RC._rendeu(E, E['gente'][EU], A, 'madeira:0', 8, EU)), 'resposta: arrancada, ele não leva')
RM.do_mundo = d0

E = toma('raiz'); diz(True, 'é o seu ermo', 'raiz', 'finca', A); E = le()
confere(RC._paz(E, EU, A) and G.passa('ermo.acaso', 0.5, E, EU, A) == 0.0, 'abre: no seu ermo nada aparece sem ser procurado')
L_ = []; enc = G.passa('ermo.encontro', dict(viu='bicho', investe=True, persegue=True), E, EU, L_) if (E['gente'][EU]['marca'].get('caca')) else None
ap(E, ['pessoa', EU, 'marca.caca', 'poe', dict(ermo=A)]); enc = G.passa('ermo.encontro', dict(viu='bicho', investe=True, persegue=True), E, EU, L_)
confere(enc['investe'] is False and enc['persegue'] is False, 'o bicho não ataca primeiro'); ap(E, ['pessoa', EU, 'marca.caca', 'poe', None])
confere('não tira o que vive' in str(G.primeiro('coleta.recusa', E, EU, A, 'erva:0')) and G.primeiro('coleta.recusa', E, EU, A, 'metal:0') is None, 'fecha: erva e madeira de lá não')
ef = RC._rendeu(E, E['gente'][EU], A, 'metal:0', 3, EU); ap(E, *ef); confere(not RC._paz(E, EU, A) and G.passa('ermo.acaso', 0.5, E, EU, A) == 0.5, 'defeito provocado: tirou 3, a paz acaba')
E['relogio']['dia'] += 1; confere(RC._paz(E, EU, A), 'resposta: no dia seguinte, tirando pouco, a paz volta')
q = aqui(E)[0]; estado.grava(le())
t = diz(True, '', 'raiz', 'pergunta', q); confere(' está ' in t, f'pergunta ao ermo: {t[:80]}'); diz(False, 'de novo no Dia', 'raiz', 'pergunta', q)
def frente(E): E['mundo'].setdefault('frentes', {})['prova_f'] = dict(id='prova_f', nome='a praga da prova', molde='horda', tipo='ameaça', forca=1, dono='covil:' + A, cat=1, ult=E['relogio']['dia'], passo=1, onde=A, fim=None, prox=10 ** 6, desde=E['relogio']['dia'], passos=['um', 'dois', 'três'])
E = le(); frente(E); chama_dever(E, 'raiz'); dv = None
for i in range(16):
    E = le(); alimenta(E); frente(E); m = RM._atual(E, EU); dv = RM._motivo(E, EU, 'raiz', m); break
confere(dv is not None, f'há motivo: o ermo ameaçado ({dv and dv[2]})')
RM.vira(E); E['relogio']['dia'] += 15; RM.vira(E); dv = E['gente'][EU]['marca']['ramo'].get('dev'); estado.grava(E)
confere(dv and dv['lado'] == 'raiz', 'o dever vem quando o ermo é ameaçado')
if dv:
    diz(False, 'ramos.py raiz guarda', 'cumpre'); diz(True, 'Você esteve lá', 'raiz', 'guarda'); confere(le()['gente'][EU]['marca']['ramo']['dev'] is None, 'o dever do ermo cumprido pela porta de verdade')
E = toma('raiz', 2, 'remate'); cmd('raiz', 'finca', A); E = le()
import regiao
outro = next((k for k, d in regiao.saltos(E, A, False).items() if 0 < d <= 2 and E['lugares'][k].get('tipo') == 'ermo'), None)
confere(outro is None or RC._paz(E, EU, outro), f'remate: a paz vale a 2 estradas ({outro})')

E = toma('todo_leito'); confere(ramos._lados(E['gente'][EU]) == ['todo_leito'], 'todo_leito escolhido')
_LS = {}
def leito_S(fundo=None, nb=1):
    if (fundo, nb) in _LS:      # abrir uma luta custa segundos (o ensaio da leitura): a segunda vez sai pronta
        b, j = _LS[fundo, nb]; E = pickle.loads(b); estado.da_etapa_registra(E); estado.grava(E); open(_TMP.name + '/l.json', 'w').write(j); return E, json.loads(j)
    E = toma('todo_leito', 2 if fundo else 1, fundo); a = aqui(E)[0]
    C = dict(inicio='perto', A=[{'id': EU}, {'id': a}], B=[dict(nome=f'Bruto{i}', nivel=40, veste=dict(arma=['espada', 'Raro'], armadura=['malha', 'Raro'])) for i in range(nb)])
    json.dump(C, open(_TMP.name + '/c.json', 'w')); calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); S = json.load(open(_TMP.name + '/l.json', encoding='utf-8'))
    G.avisa('luta.abre', S)
    _LS[fundo, nb] = (pickle.dumps(le()), json.dumps(S)); return E, S
E, S = leito_S(); eu_ = next(x for x in S['L'] if x['id'] == EU); al = next(x for x in S['L'] if x['lado'] == eu_['lado'] and x is not eu_); ini = next(x for x in S['L'] if x['lado'] != eu_['lado'])
confere(eu_.get('ramo', {}).get('k') == 'todo_leito', 'a luta do jogador leva o lado')
eu_['arma'] = dict(eu_['arma'], nome='as mãos'); r = G.primeiro('luta.alvo', S, ini, [(eu_, 0), (al, 0)])
confere(r is not None and r[0] is al, 'abre: de mãos vazias e sem bater, o inimigo escolhe outro')
eu_['ramo']['usos']['bateu'] = True; confere(G.primeiro('luta.alvo', S, ini, [(eu_, 0), (al, 0)]) is None, 'defeito provocado: bateu, é alvo como qualquer um')
ini['pv'] = 5; G.passa('luta.dano', 999, S, eu_, ini, eu_['arma']); i2 = copy.deepcopy(ini); S2 = copy.deepcopy(S); S2['L'] = [i2 if x['nome'] == i2['nome'] else x for x in S2['L']]
luta._cai(S2, i2, 999); confere(i2['estado'] == 'caido' and max(i2['morte']) >= 3, f'fecha: o golpe dele não mata ({i2["estado"]})')
al['estado'] = 'caido'; al['morte'] = [0, 1]; al['x'] = eu_['x']
txt = '\n'.join(agora.linhas(S)); confere(f"recolher {al['nome']}" in txt or 'recolher' in str(G.junta('luta.opcoes', S, eu_)), 'a tela oferece `recolher`')
r = calado(luta.leva, S, [f"{eu_['nome']}: recolher {al['nome']}"]); confere(not (isinstance(r, str) and r.startswith('SAIU')), f'ordem aceita {str(r)[:80] if isinstance(r, str) else ""}')
calado(luta.corre, S, interativo=True)
confere(max(al['morte']) >= 3 and any('recolhe' in l for l in S['log']), 'o caído fica estável')
# o inimigo recolhido lembra
E, S = leito_S(); eu_ = next(x for x in S['L'] if x['id'] == EU); v = dict(next(x for x in S['L'] if x['lado'] != next(y for y in S['L'] if y['id'] == EU)['lado']), ramo_recolhido=EU, estado='caido'); alvo_ = aqui(E)[-1]; o3 = RC._opiniao(E, alvo_, EU)
ef_ = G.junta('luta.volta', E, dict(S, ramo_ha=True), v, alvo_, []); ap(E, *ef_) if ef_ else None; confere(RC._opiniao(E, alvo_, EU) > o3, 'o mundo usa: o inimigo recolhido lembra')
E, S = leito_S('remate'); eu_ = next(x for x in S['L'] if x['id'] == EU); al = next(x for x in S['L'] if x['lado'] == eu_['lado'] and x is not eu_)
al['estado'] = 'caido'; al['morte'] = [0, 1]; al['x'] = eu_['x']; calado(luta.leva, S, [f"{eu_['nome']}: recolher {al['nome']}"]); calado(luta.corre, S, interativo=True)
confere(any('levanta, com 1 de PV' in l for l in S['log']), 'remate: o do seu lado levanta com 1 de PV')
for i in range(2):
    E, S = leito_S(nb=2)
    for _ in range(60):
        if S['fim']: break
        x = calado(luta.corre, S, interativo=False)
        if isinstance(x, str) and x.startswith('SAIU'): confere(False, f'a luta quebrou: {x[:120]}'); break
    json.dumps(S, ensure_ascii=False)
    if S['fim'] and hasattr(ato, 'luta_fecha'):
        json.dump(S, open(_TMP.name + '/l.json', 'w')); x = calado(ato.luta_fecha, le(), S, _TMP.name + '/l.json'); 
        if str(x).startswith('SAIU'): confere(False, f'a luta não fecha: {x[:120]}'); break
limpa_valida(le(), 'as lutas de todo leito')
E = toma('todo_leito'); q = aqui(E)[0]; ap(E, ['ferida', q, 'abre', 'pernas', True]); chama_dever(E, 'todo_leito'); dv = None
for i in range(16):
    E = dias(1); dv = E['gente'][EU]['marca']['ramo'].get('dev')
    if dv: break
    if not E['gente'][q]['feridas']: ap(E, ['ferida', q, 'abre', 'pernas', True]); estado.grava(E)
confere(dv and dv['lado'] == 'todo_leito', 'o dever vem por um ferido à porta')
if dv:
    E = le(); ap(E, ['pessoa', EU, 'lugar', 'poe', dv['onde']]); alimenta(E); estado.grava(E); diz(True, 'Feito', 'cumpre')

E = toma('leito_contado'); a1, a2 = aqui(E)[:2]; ap(E, ['ferida', a1, 'abre', 'pernas', True], ['ferida', a2, 'abre', 'braços', False]); estado.grava(E)
o2 = RC._opiniao(le(), a2, EU); diz(True, 'é o seu doente', 'leito', a1); E = le()
confere(E['gente'][EU]['marca']['ramo']['leito'] == a1 and RC._opiniao(E, a2, EU) < o2, 'gravado; o outro ferido ficou de fora e lembra')
diz(False, 'o seu leito está com', 'leito', a2)
confere('não trata mais ninguém' in str(RC.leito_nega(E, EU, [a2])) and RC.leito_nega(E, EU, [a1]) is None, 'fecha: não trata outro')
import magia_mundo
r = calado(magia_mundo.tratar, E, EU, a2)
confere('não trata mais ninguém' in str(r), f'fecha pelo comando de tratar: {str(r)[:90]}')
rep = E['gente'][a1]['feridas'][0].get('repouso') or 0
E = dias(1); f1 = E['gente'][a1]['feridas']
confere(not f1 or (f1[0].get('repouso') or 0) >= 1, f'abre: o doente ganha repouso a mais')
ap(E, ['pessoa', EU, 'lugar', 'poe', next(v for v in E['lugares'][E['gente'][EU]['lugar']]['vizinhos'])]); estado.grava(E)
if le()['gente'][a1]['feridas']:
    E = dias(1); confere('longe de' in recados(E), 'um dia longe: aviso'); E = dias(1)
    confere(E['gente'][EU]['marca']['ramo']['faltas'] >= 1 and not E['gente'][EU]['marca']['ramo'].get('leito'), 'defeito provocado: dois dias longe, falta')
E = toma('leito_contado'); a1 = aqui(E)[0]; ap(E, ['ferida', a1, 'abre', 'pernas', False]); estado.grava(E); cmd('leito', a1)
diz(False, 'quebra o dever', 'leito', 'solta'); diz(True, 'Isso conta como falta', 'leito', 'solta', 'sim')
E = toma('leito_contado'); a1 = aqui(E)[0]; ap(E, ['ferida', a1, 'abre', 'pernas', False]); estado.grava(E); cmd('leito', a1); E = le()
for j in range(len(E['gente'][a1]['feridas']) - 1, -1, -1): ap(E, ['ferida', a1, 'sara', j])
estado.grava(E); E = dias(1); m = E['gente'][EU]['marca']['ramo']
confere(not m.get('leito') and not m['faltas'], 'resposta: ficou até sarar, o leito esvazia sem falta')
E = toma('leito_contado', 2, 'remate'); a1 = aqui(E)[0]; ap(E, ['ferida', a1, 'abre', 'pernas', True]); estado.grava(E)
diz(True, 'agora é de', 'leito', 'passa', a1, EU); E = le()
confere(not any(f.get('grave') for f in E['gente'][a1]['feridas']) and any(f.get('grave') for f in E['gente'][EU]['feridas']), 'remate: a grave mudou de corpo')
diz(False, 'a cada 28 dias', 'leito', 'passa', EU, a1)
# o mundo vela
E = limpo(); q = aqui(E)[0]; RM.do_mundo = lambda E_, p_: dict(lado='leito_contado') if p_ is E_['gente'][q] else d0(E_, p_)
E['gente'][q]['nivel'] = 40; ap(E, ['ferida', EU, 'abre', 'pernas', True], *gente.lembra(E, q, EU, 'da prova', 2, ajudou=True)); estado.grava(E)
E = dias(1); confere('ao seu lado' in recados(E), f'o mundo usa: quem é do Leito Contado vela por você'); RM.do_mundo = d0
confere(ramos.ap_s.n == 0, f'nenhum evento recusado na virada ({ramos.ap_s.n}: {getattr(ramos.ap_s, "ultimo", "")})')
limpa_valida(le(), 'as cadeias')

# com duas faltas, o ato que paga o dever não pode estar trancado
E = toma('propria_pele'); m = copy.deepcopy(E['gente'][EU]['marca']['ramo']); m.update(dorme='falta', faltas=2, dev=dict(lado='propria_pele', abre=1, vence=10 ** 6, xid=None, adiou=False, aceitou=False, alvo=None, onde=None, quem=None))
ap(E, ['pessoa', EU, 'marca.ramo', 'poe', m]); mat_na_carga(E, m1, 1); diz(True, 'está cumprido', 'prova', m1)
confere(le()['gente'][EU]['marca']['ramo']['dorme'] is None, 'dormindo por faltas, provar ainda paga e acorda o lado')
marca()
print('C3 · a matriz e os sorteios: sem exceção, toda recusa diz "Nada mudou"')
def bate(c):
    try: ok, t = cmd(*c, fome=True)
    except Exception as e:
        import traceback; return (c, f'{type(e).__name__}: {e} @ {traceback.extract_tb(e.__traceback__)[-1].name}')
    if not ok and not t.rstrip().endswith('Nada mudou.'): return (c, t[:100])


E = limpo(); V = aqui(E)
LINHAS = [('prova', 'ferro'), ('prova', 'ferro', 'em', V[0]), ('prova', 'ferro', 'casa'), ('estaca',), ('estaca', 'finca', A), ('estaca', 'ronda'), ('estaca', 'recolhe'), ('estaca', 'arranca', A), ('raiz',), ('raiz', 'finca', A),
          ('raiz', 'pergunta', V[0]), ('raiz', 'guarda'), ('leito', V[0]), ('leito', 'solta'), ('leito', 'passa', V[0], EU), ('cumpre',), ('dever',), ('ver',)]
SIT = dict(casa=[], longe=[['pessoa', EU, 'lugar', 'poe', next(k for k, d in regiao.saltos(E, E['gente'][EU]['lugar'], False).items() if d >= 3)]], estrada=[['pessoa', EU, 'marca.viagem', 'poe', {'para': V[0], 'chega': 10 ** 6, 'por': 'estrada'}]],
           masmorra=[['pessoa', EU, 'marca.masmorra', 'poe', {'sala': 'cripta_dos_miraves_2'}]], preso=[['pessoa', EU, 'marca.preso', 'poe', {'ate': 10 ** 6}]], luta=None, morto=[['pessoa', EU, 'estado', 'poe', 'morto']])
DE = dict(propria_pele=('prova',), pele_alheia=('prova',), estaca=('estaca', 'cumpre'), raiz=('raiz',), todo_leito=('dever', 'ver', 'cumpre'), leito_contado=('leito',))
for lado in MEUS:
    bad = []; MEU = [c for c in LINHAS if c[0] in DE[lado]]
    for nome, ef in SIT.items():
        E = toma(lado, 2)
        if nome == 'luta':
            C = dict(inicio='perto', A=[{'id': EU}], B=[dict(nome='Rato', nivel=10)]); json.dump(C, open(_TMP.name + '/c.json', 'w'))
            calado(ato.luta_nova, E, _TMP.name + '/c.json', os.path.join(PASTA, 'luta.json'))
        elif ef:
            for e in ef:
                if nome == 'morto': E['gente'][EU]['estado'] = 'morto'
                elif nome in ('estrada', 'masmorra', 'preso'): E['gente'][EU]['marca'][e[2][6:]] = e[4]
                else: ap(E, e)
            estado.grava(E)
        bad += [x for x in (bate(c) for c in MEU) if x]
        for f in os.listdir(PASTA):
            if f.startswith('luta') and f.endswith('.json'): os.remove(os.path.join(PASTA, f))
    confere(not bad, f'matriz {lado}: {len(MEU)} comandos x {len(SIT)} situações' + (f': {len(bad)} ruins, ex. {bad[:3]}' if bad else ''))
COMS = ['prova', 'estaca', 'raiz', 'leito', 'cumpre', 'dever', 'ver']
ARGS = ['', 'sim', 'ferro', 'carvalho', 'em', 'casa', 'paga', 'finca', 'ronda', 'recolhe', 'arranca', 'pergunta', 'solta', 'passa', 'eu', 'xyz', A, B, EU, V[0], V[1], E['gente'][V[0]]['nome'].split()[0], 'i99999', next(iter(E['itens']['itens']))]
for lado in MEUS:
    E = toma(lado, 2); mat_na_carga(E, 'ferro' if 'ferro' in M.MAT else m1)
    bad = [x for x in (bate([_R.choice(COMS)] + [a for a in (_R.choice(ARGS) for _ in range(_R.randrange(4))) if a]) for _ in range(34)) if x]
    confere(not bad, f'34 sorteados com {lado}' + (f': {len(bad)} ruins, ex. {bad[:3]}' if bad else ''))
limpa_valida(le(), 'os sorteios')

marca()
print('C4 · 40 dias na cópia, o personagem como é e sem prata nem metal')
for nome, pobre in (('como é', False), ('sem prata e sem metal', True)):
    for lado in (('estaca',) if not pobre else ('raiz',)):
        E = toma(lado, 1); 
        if pobre: ap(E, ['pessoa', EU, 'moedas', 'soma', -E['gente'][EU]['moedas']], *[['pessoa', EU, 'carga.' + k, 'soma', -v] for k, v in E['gente'][EU]['carga'].items() if k.startswith('metal') and v])
        estado.grava(E)
        if lado == 'estaca': cmd('estaca', 'finca', A)
        if lado == 'raiz': cmd('raiz', 'finca', A)
        ramos.ap_s.n = 0; d0_ = le()['relogio']['dia']; E = dias(40)
        txt = calado(ramos.mesa, E)
        confere(ramos.ap_s.n == 0 and not str(txt).startswith('SAIU') and E['relogio']['dia'] > d0_, f'{nome}, {lado}: {E["relogio"]["dia"] - d0_} dias, recusados {ramos.ap_s.n} {getattr(ramos.ap_s, "ultimo", "")[:80]}')
        limpa_valida(E, f'os dias de {lado}')

print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s')
for f in FALHAS: print('  -', f)
sys.exit(1 if FALHAS else 0)
