#!/usr/bin/env python3
"""provas_passivas_caminho.py — a área 9, pelo caminho do jogo: a luta aberta e fechada pelo ato, o acampamento da viagem, a dose bebida, a peça que emudeceu, a obra e a parede (os comandos em todo lugar onde o dono pode estar: provas_passivas_renda.py, R13).
Nada posto à mão no meio do caminho: só a cena de partida. Pasta temporária. Uso: python3 provas_passivas_caminho.py"""
import contextlib, copy, io, json, os, pickle, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_caminho_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, estado, gera, etapa_variedade, ganchos as G, tabelas_passivas as TP, tabelas_passivas_renda as TR, ato, oficio, viagem, itens, regiao, mercado
import passivas as P, passivas_renda as PR, cria, peso, corpo, leitura
leitura.linhas = lambda *a, **k: []      # a tela da luta ensaia mil golpes para dizer as chances: aqui ninguém a lê, e ela custa 3 segundos por luta
viagem._risco = lambda *a, **k: ''      # idem: a chance que a tela do encontro ensaia
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))      # o mesmo conteúdo, sem o recuo das linhas: gravar deixa de ser metade do tempo da prova
FALHAS = []; T0 = time.process_time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


def diz_cmd(*c):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): P.comando(list(c))
        return True, b.getvalue()
    except SystemExit as e: return False, str(e.code)


W, _ = gera.mundo(1); calado(cria.nasce, W, 'humano', 2, 'fio', 'Prova'); calado(peso.entrada, W); calado(etapa_variedade.entra, W, frentes=('passivas',)); estado.grava(W)
VILA = max((k for k, l in W['lugares'].items() if l.get('tipo') in ('cidade', 'capital', 'vila')), key=lambda k: sum(1 for q in W['gente'].values() if q.get('lugar') == k))
E = estado.carrega(); EU = estado.eu(E); E['gente'][EU].update(lugar=VILA, moedas=500, nivel=30); E['gente'][EU]['carga'] = {'comida': 30, 'metal:0': 30, 'carvão': 30, 'madeira:0': 9}; E['gente'][EU]['atributos'] = {k: max(v, 60) for k, v in E['gente'][EU]['atributos'].items()}; E['gente'][EU]['pv'] = estado.pv_max(E['gente'][EU])
estado.grava(E); BYTES = pickle.dumps(estado.carrega())


def mundo(regra=(), vida=None, **mais):
    E = pickle.loads(BYTES); estado.da_etapa_registra(E); p = E['gente'][EU]; m = P.pas(p); d = E['relogio']['dia']
    m['regra'] = {K: dict(d=1, de='prova') for K in regra}; m['vida'] = {K: dict(n=TP.VIDA[K]['passos'][g - 1], g=g, u=d, z=0) for K, g in (vida or {}).items()}; m.update(mais)
    p.setdefault('marca', {})['passivas'] = m; return E
def guarda(E): estado.grava(E); return estado.carrega()
def pas(E): return P.pas(E['gente'][EU])
def peca(E, **k): n = E['itens']['seq'] + 1; E['itens']['seq'] = n; i = f'i{n:04d}'; E['itens']['itens'][i] = dict(itens.item(k.pop('tipo', 'arma'), k.pop('cat', 2), **{x: k.pop(x) for x in ('familia', 'material') if x in k}), id=i, **k); return i
_n = [0]
def briga(E, B, seed):
    """a luta pela porta do jogo: abre por ato.luta_nova (r = 0), corre e fecha por ato.luta_fecha"""
    _n[0] += 1; arq = os.path.join(_TMP.name, f'c{_n[0]}.json'); la = os.path.join(_TMP.name, f'l{_n[0]}.json'); json.dump(dict(A=[dict(id=EU)], B=B), open(arq, 'w')); _R.seed(seed); luta.D = luta.Dados(seed)
    calado(ato.luta_nova, E, arq, la); S = json.load(open(la)); calado(luta.corre, S)
    return S, calado(ato.luta_fecha, E, S, la)
homem = lambda n, nv=10, **k: dict(dict(nome=n, nivel=nv, molde='guerreiro', veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum'])), **k)

print('a luta de verdade deixa a causa, o feito e o veneno')
feridas = abertas = 0; sarou = None
for i in range(24):
    E = mundo(); S, _x = briga(E, [homem('Um', 14)], 100 + i); p = E['gente'][EU]
    if p['estado'] != 'vivo' or not p['feridas']: continue
    a = pas(E)['aberta']; feridas += len(p['feridas']); abertas += len(a)
    if sarou is None and a and all(x[3] == 'golpe:corte' for x in a):
        for k in range(200):      # o corpo sara pelo repouso do motor, e a virada conta
            E['relogio']['dia'] += 1
            if E['gente'][EU]['feridas']: estado.aplica(E, 'mestre', corpo._repouso(E['gente'][EU], EU, 1), texto='repouso')
            P._sarou(E, EU)
            if not E['gente'][EU]['feridas']: break
        sarou = (len(a), pas(E)['vida'].get('cicatriz'))
confere(feridas >= 5 and abertas == feridas, f'toda ferida que a luta deixou guarda a causa ({abertas} de {feridas})')
confere(sarou and sarou[1] and sarou[1]['n'] >= sarou[0] and sarou[1]['alvo'][0][0] == 'golpe:corte', f'a ferida sara e a Cicatriz nasce sozinha, de quem não a tinha ({sarou})')
feito = caiu = 0
for i in range(40):
    E = mundo(); iid = peca(E, familia='espada', cat=0, feito_por=EU, dono=None); _n[0] += 1; arq = os.path.join(_TMP.name, f'c{_n[0]}.json'); la = os.path.join(_TMP.name, f'l{_n[0]}.json'); q = next(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x.get('lugar') == VILA and k != EU and (x.get('nivel') or 0) >= 3 and not x.get('classe'))
    [x.update(uso=None) for x in E['itens']['itens'].values() if x.get('dono') == q and x.get('uso') in ('arma', 'arma2')]; E['itens']['itens'][iid].update(dono=q, uso='arma'); E['gente'][q]['nivel'] = 14; json.dump(dict(A=[dict(id=EU)], B=[dict(id=q)]), open(arq, 'w')); _R.seed(i); luta.D = luta.Dados(i); calado(ato.luta_nova, E, arq, la); S = json.load(open(la)); calado(luta.corre, S); calado(ato.luta_fecha, E, S, la); p = E['gente'][EU]
    causas = [x[2] for f in S['L'] if f.get('id') == EU for x in f.get('pas_feridas') or []]
    if p['estado'] == 'vivo' and causas: caiu += 1; feito += ('ferro_pai' in pas(E)['feito']) == ('golpe:corte' in causas)      # quem larga a espada e bate de mão vazia não feriu com a peça
confere(caiu >= 3 and feito == caiu, f'ferido pela peça da própria mão, e vivo: o feito do Ferro não Mata o Pai fica ({feito} de {caiu})')
ven = sem = 0
for i in range(4):
    E = mundo(); S, _x = briga(E, [homem('Tres', 12)], 700 + i); sem += (pas(E)['vida'].get('sangue_amargo') or {}).get('n', 0)
esp = next((k for k, b in __import__('tabelas_bichos').ESPECIES.items() if 'venen' in json.dumps(b, ensure_ascii=False, default=str)), None)
import bichos
for i in range(8):
    E = mundo(); S, _x = briga(E, bichos.bando(esp, random.Random(i), n=1), 800 + i); f = next(f for f in S['L'] if f.get('id') == EU)
    if f.get('pas_envenenou') and E['gente'][EU]['estado'] == 'vivo': ven += 1; sem += (pas(E)['vida'].get('sangue_amargo') or {}).get('n') != 1
confere(ven >= 1 and not sem, f'o veneno que entra na luta conta um dia do Fel no Sangue ({ven} lutas com {esp}), e a luta sem veneno não conta')

print('poupar é de quem ficou com o campo')
bons = maus = 0
for i in range(70):
    E = mundo(); S, _x = briga(E, [homem('A1', 9 + i % 8), homem('A2', 5)], 900 + i); f = next(f for f in S['L'] if f.get('id') == EU); deles = sum(1 for b in S['L'] if b['lado'] == 'B' and b['estado'] in ('caido', 'rendido')); n = (pas(E)['vida'].get('mao_poupa') or {}).get('n', 0)
    if E['gente'][EU]['estado'] != 'vivo' or not deles: continue
    if S['fim'] == 'A' and f['estado'] == 'pe': bons += n == 1
    else: maus += n != 0
confere(bons >= 5 and not maus, f'poupou quem venceu ({bons} lutas) e nunca quem perdeu ou fugiu ({maus})')

print('a dose')
E = mundo(); d0 = E['relogio']['dia']; estado.aplica(E, 'mestre', [['pessoa', EU, 'marca.doses', 'poe', dict(dia=d0, n=2)]], texto='bebeu')
for k in range(6): estado.aplica(E, 'mestre', P._bloco(E, EU, 'leve', None) or [['pessoa', EU, 'fome', 'soma', 1]], texto='b'); E['relogio']['dia'] += 1
confere(pas(E)['vida']['sangue_amargo']['n'] == 1, f"um dia de duas poções e cinco sem beber contam 1 ({pas(E)['vida']['sangue_amargo']})")

print('a peça que emudeceu')
E = mundo(); next(x for x in E['itens']['itens'].values() if x.get('dono') == EU and x.get('uso') == 'arma')['uso'] = None; iid = peca(E, familia='espada', cat=3, dono=EU, uso='arma', efeitos=[dict(chave='gume')]); estado.grava(E); E = estado.carrega()
def ef_de(E, k): eq = estado.lutador(E, k)['equip']; return [x['chave'] for x in (eq.get('arma') or {}).get('efeitos') or []]
antes = ef_de(E, EU); P.cobra(E, EU, 'peca'); estado.grava(E); E = estado.carrega(); q = next(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x.get('lugar') == VILA and k != EU and not estado.pecas(E, k)['arma'])
dele = ef_de(E, EU); E['itens']['itens'][iid]['dono'] = q; outro = ef_de(E, q); vista = estado.da_etapa('materiais').vista(E, E['itens']['itens'][iid])
confere(antes == ['gume'] and dele == outro == [] and vista.get('gasto') is True and not estado.valida(E), f'a melhor peça se cala na mão do dono e na de outro, e continua calada depois de recarregar ({antes} → {dele}, {outro}; gasto {vista.get("gasto")})')

print('o acampamento')
est, outro_ = next((e, o) for e, o in regiao.estradas(E, VILA) if not E['lugares'][e].get('fechada'))
def noite(g, i):
    E = mundo(vida={'sono_chao': g} if g else {}); E['lugares'][est].update(bando=12, perigo=5); E['relogio'].update(semente=300 + i, bloco=5)
    E['gente'][EU]['marca']['viagem'] = dict(estrada=est, sai=VILA, para=outro_, feitos=0, longe=E['lugares'][est]['longe'], com=[], fase='anda', desde=estado.agora(E)); E['gente'][EU]['corpo'].update(sono=9, cansaco=9)
    calado(viagem.acampa, E, EU, 3); enc = E['gente'][EU]['marca']['viagem'].get('encontro')
    if not enc: return None
    r = __import__('unica_oficio').surpresa(E, EU, 'A', estrada=True, gente=enc['tipo'] == 'bando', especie=enc.get('especie')); return r
vis = {g: [noite(g, i) for i in range(5)] for g in (0, 1, 2, 3)}
confere(vis[0].count('A') >= 2 and vis[1].count('A') == vis[0].count('A') and not vis[2].count('A') and not vis[3].count('A'), f"dormindo na estrada: sem o dom a surpresa pega ({vis[0].count('A')} noites), no grau 2 e no 3, nunca")
E = mundo(vida={'sono_chao': 2}); E['gente'][EU]['marca']['viagem'] = dict(fase='encontro', encontro=dict(tipo='bando', n=2)); confere(P._passiva(E, E['gente'][EU], 'surpresa', dict(estrada=True)) == 0, 'e andando, a promessa do acampamento não vale')

print('a obra e a parede')
E = mundo(vida={'mao_brasa': 2}); E['gente'][EU].setdefault('maestria', {})['forja'] = 4; E['lugares'][VILA]['oficina'] = 3; E['itens'].setdefault('obras', {}); calado(oficio.forjar, E, EU, itens.item('arma', 0, familia='espada'), blocos=0); estado.grava(E)
obra = next(iter(oficio.obras_de(E, EU)), None); a = diz_cmd('mete', 'o_nada'); b = diz_cmd('mete', obra) if obra else (False, ''); E = estado.carrega(); o = oficio.obras_de(E, EU)[obra]
def soma(o): c = dict(partes=[dict(parte='processo', soma=0, mais=[])], oficina=2); P._valor(c, E, EU, o); return c['partes'][0]['soma']
confere(not a[0] and obra in a[1] and b[0] and soma(o) == 4 and soma(dict(o, id='o_outra')) == 0, f'a mão entra na obra pedida, e só nela ({a[1][:80]!r})')
E = mundo(('erro_guardado',)); m = pas(E); d = E['relogio']['dia']; iid = peca(E, familia='espada', cat=1, dono=EU, feito_por=EU); m['abaixo'] = {iid: dict(tipo='espada', cat=1, d=d)}; m['regra']['erro_guardado']['na_parede'] = dict(iid=iid, tipo='espada', cat=1, d=d); estado.aplica(E, 'mestre', [P.poe_pas(EU, m)], texto='x')
G.junta('obra.fechou', E, EU, None, dict(id='o1', tipo='forjar', familia='espada', peca=dict(familia='espada', tipo='arma'), cat=1, fim='abaixo', lugar=VILA)); estado.grava(E); r1 = diz_cmd('pendura', iid); E = estado.carrega(); E['relogio']['dia'] += 28; estado.grava(E); r2 = diz_cmd('pendura', iid)
confere(not r1[0] and str(d + 28) in r1[1] and r2[0], f'errar também a segunda cala a parede por 28 dias, e depois volta ({r1[1][:70]!r})')

print('a palavra que o comando não conhece')
guarda(mundo()); r = [diz_cmd(*c) for c in (['ver', 'x=1'], ['zela', 'banco', 'escondido', 'y'], ['larga', 'lei_fogo', 'nome=2'])]; confere(all(not x[0] and 'não entendi' in x[1] for x in r), f'opção errada recusa ({r[0][1]!r})')
import tabelas_palavras
verbos = set(P._todos_os_comandos()); confere(verbos == set(tabelas_palavras.PALAVRAS['passivas']), f"todo verbo está na tabela e o inverso {verbos ^ set(tabelas_palavras.PALAVRAS['passivas'])}")
import re
fala = open('passivas.py').read() + open('passivas_renda.py').read() + open('tabelas_passivas_renda.py').read(); ditos = set(re.findall(r'`passivas\.py ([a-z]+)', fala)); confere(ditos <= verbos, f'todo verbo que a tela manda digitar existe {ditos - verbos}')
r = diz_cmd('acaba', 'meia', 'a', 'com=x'); confere('não entendi' not in r[1], f'`acaba meia a com=ID,ID`, que a regra ensina, passa pela porta ({r[1][:80]!r})')

print(f"\n{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} · {time.process_time() - T0:.0f}s"); sys.exit(1 if FALHAS else 0)
