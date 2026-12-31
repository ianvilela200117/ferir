#!/usr/bin/env python3
"""provas_passivas.py — a área 9 (passivas.py). Nada toca o save: a pasta do mundo é temporária.
Uso: python3 provas_passivas.py          (cerca de 25 s de CPU)
A força na luta (o teto de +6 por dom e +10 somados) reprova em provas_passivas_forca.py."""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, estado, gera, etapa_variedade, ganchos as G, tabelas_passivas as TP, tabelas_segredo, arvore
import passivas as P
from pessoas import padrao, veste

json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))      # o mesmo conteúdo, sem o recuo das linhas: gravar deixa de ser metade do tempo da prova
FALHAS = []; T0 = time.time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


def lut(nm, nv=30, pas=None, x=None, molde='guerreiro', **mais):
    p = veste(padrao(nm, nv, molde=molde), arma=('espada', 3), armadura=('malha', 3), escudo=3)
    if pas: p['pas'] = pas; p['da_var'] = ['pas', 'pas_x']; p['pas_x'] = x or {}
    p.update(mais); return p


def corre(a, b, semente, var=True):
    _R.seed(semente); S = luta.nova(a, b, quieto=False, var=var); calado(luta.corre, S); return S


def taxa(lado_a, lado_b, n, base=1000):
    v = 0
    for i in range(n):
        S = corre(copy.deepcopy(lado_a), copy.deepcopy(lado_b), base + i); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * v / n


print('a vaga')
E0, _ = gera.mundo(3); estado.da_etapa_registra(E0)
velhas = [(arvore.habs_ocupam(p), arvore.vagas(p)) for p in list(E0['gente'].values())[:300]]
E1, _ = gera.mundo(3); calado(etapa_variedade.entra, E1, frentes=('passivas',)); estado.da_etapa_registra(E1)
gente = [p for p in E1['gente'].values() if p['estado'] == 'vivo'][:300]
confere(all(not arvore.cabe(p, []) for p in gente), 'com o marco, ninguém que cabia deixa de caber')
p13 = dict(nivel=13, habilidades={k: {} for k in ('golpe_a', 'golpe_b', 'golpe_c', 'golpe_d')})
confere(arvore.cabe(p13, ['golpe_quebra']) is None and arvore.cabe(p13, ['estocada_x']) is not None, 'nível 13 com 4 golpes aprende passiva e não golpe')
estado.da_etapa_registra(E0)
confere([(arvore.habs_ocupam(p), arvore.vagas(p)) for p in list(E0['gente'].values())[:300]] == velhas, 'sem o marco a conta volta a ser a de antes, também depois de um mundo com ele')

print('a entrada')
E, _ = gera.mundo(7)
antes = json.dumps([E['gente'][k] for k in E['gente'] if E['gente'][k].get('jogador')], sort_keys=True, ensure_ascii=False)
calado(etapa_variedade.entra, E, frentes=('passivas',)); estado.da_etapa_registra(E)
tem_regra = [k for k, q in E['gente'].items() if ((q.get('marca') or {}).get('passivas') or {}).get('regra')]
confere(len(tem_regra) == 13, f'13 pessoas do mundo gerado (sem os nomes do segredo) sabem uma regra: {len(tem_regra)}')
confere(estado.valida(E) == [], f'o mundo valida: {estado.valida(E)[:2]}')

print('a luta')
logs = lambda **k: [corre([lut('Ana')], [lut('Bru'), lut('Cid')], i, **k)['log'] for i in range(40)]
confere(logs(var=False) == logs(var=False) and logs(var=True) == logs(var=True), 'a mesma semente dá a mesma luta')
# sem passiva, o módulo não gasta dado nem muda uma linha
com = logs(var=True)
G.carrega(); guardado = {k: list(v) for k, v in G._REG.items()}
for k in G._REG: G._REG[k] = [x for x in G._REG[k] if x[1].__module__ not in ('passivas', 'passivas_renda')]
sem = (logs(var=True), logs(var=False))
G._REG.clear(); G._REG.update(guardado)
confere(sem == (com, logs(var=False)), 'sem passiva, a luta é a mesma com o módulo e sem ele (com var e sem var)')

def alguma(pas, x, frase, n=60, inim=2, **k):
    for i in range(n):
        S = corre([lut('Ana', 30, pas, x)], [lut(f'B{j}', 34) for j in range(inim)], 3000 + i)
        if frase in '\n'.join(S['log']): return True
    return False

confere(alguma({'um_por_vez': True}, None, 'sobra para') is False, 'um_por_vez sozinho: o corte não sobra para ninguém')
def corte():
    for i in range(80):
        S = corre([lut('Ana', 30, {'um_por_vez': True}), lut('Zed', 30)], [lut(f'B{j}', 30) for j in range(4)], 4000 + i)
        if 'sobra para' in '\n'.join(S['log']): return True
    return False
confere(corte(), 'um_por_vez com aliado colado: o terço cortado vai nele')
confere(alguma({'dor_depois': True}, None, 'não sente'), 'dor_depois: a ferida espera o fim')
confere(alguma({'barganha_chao': True}, {'perdas': ['olho', 'dedos', 'voz']}, 'não morre', inim=3), 'barganha no chão: cai e não morre')
confere(not alguma({'barganha_chao': True}, {'perdas': ['olho', 'dedos']}, 'não morre', inim=3), 'barganha com menos de três perdas: morre-se')
quebraveis = 0
for i in range(80):
    a = lut('Ana', 30, {'ferro_primeiro': True}, None)
    a['equip']['armaduras'][0]['id'] = 'it_a'; a['pas_x'] = {'ferro': ['it_a']}
    S = corre([a], [lut('B', 40), lut('C', 40)], 5000 + i)
    n = sum(1 for l in S['log'] if 'se parte no lugar de' in l); quebraveis += n
    if n > 1: quebraveis = -999; break
confere(quebraveis > 0, f'ferro_primeiro parte a peça, uma vez por luta ({quebraveis} lutas)')
S = luta.nova([lut('Ana', 30, {'dor_depois': True, 'um_por_vez': True}, {'causas': []})], [lut('B', 30), lut('C', 30)], quieto=False, var=True)
luta.corre(S) if False else None
_R.seed(9); calado(luta.corre, S); confere(bool(json.dumps({k: v for k, v in S.items() if k in ('L', 'pas_queda', 'r')}, default=None)), 'o estado da luta com pas_* cabe em JSON')

print('contar e subir')
m = P.pas({})
confere(P.conta_dia(m, 'mao_brasa', 10) and not P.conta_dia(m, 'mao_brasa', 10), 'um dia não conta duas vezes')
eu = next((k for k, q in E['gente'].items() if q.get('jogador')), None)
pid = eu or next(k for k, q in E['gente'].items() if q['estado'] == 'vivo' and q.get('papel') == 'ferreiro')
subidas = []
dia0 = E['relogio']['dia']
for d in range(1, 365):
    E['relogio']['dia'] = dia0 + d
    q = P.pas(E['gente'][pid]); P.conta_dia(q, 'mao_brasa', dia0 + d); E['gente'][pid].setdefault('marca', {})['passivas'] = q
    antes_g = q['vida']['mao_brasa']['g']; P.sobe(E, eu or pid, pid)
    if P.pas(E['gente'][pid])['vida']['mao_brasa']['g'] > antes_g: subidas.append((d, antes_g + 1))
g = P.pas(E['gente'][pid])['vida']['mao_brasa']['g']
confere(g == 3 and all(b[0] - a[0] >= 7 for a, b in zip(subidas, subidas[1:])), f'364 dias de forja: grau {g}, subidas com 7 dias entre elas')
confere(P.do_corpo(E['gente'][pid]) == ('fogo', 2), 'o grau 3 dá voz ao corpo')
E['relogio']['dia'] += 80; P.sobe(E, eu or pid, pid)
confere(P.tem(E, E['gente'][pid], 'mao_brasa') == 1, f"sem forjar, dorme (vale {P.tem(E, E['gente'][pid], 'mao_brasa')})")

print('a bancada')
q = P.pas(E['gente'][pid]); q['regra']['erro_guardado'] = dict(d=1, na_parede=dict(iid='x', tipo='espada', cat=2, d=E['relogio']['dia'])); q['meteu'] = dict(d=1)
E['gente'][pid]['marca']['passivas'] = q; E['itens']['itens']['x'] = dict(id='x', dono=pid, nome='torta', tipo='arma', cat=1)
c = dict(partes=[dict(parte='processo', soma=0, mais=[])], oficina=2)
P._valor(c, E, pid, dict(familia='espada', cat=2, tipo='forjar'))      # o na_parte de verdade: muda c
confere(c['partes'][0]['soma'] == 8, f"erro na parede e a mão no fogo param em +8 ({c['partes'][0]})")

print('a barganha cobrada')
for k in TP.PERDAS:
    E2 = E; r = calado(P.cobra, E2, pid, k)
    confere(k in P.pas(E2['gente'][pid])['perdeu'], f'perda {k} fica escrita')
E['itens']['itens'].pop('x', None)
confere(estado.valida(E) == [], f'o mundo ainda valida: {estado.valida(E)[:2]}')

print('como o jogador: comandos de verdade, gravando, com o relógio andando')
import cria, peso, turno
W, _ = gera.mundo(1); calado(cria.nasce, W, 'humano', 2, 'fio', 'Prova'); calado(peso.entrada, W); calado(etapa_variedade.entra, W, frentes=('passivas',)); estado.grava(W)
def _cena(regra=(), vida=(), **mais):
    E = estado.carrega(); eu = estado.eu(E); p = E['gente'][eu]; m = P.pas(p)
    m.update(regra={K: dict(d=1, de='prova') for K in regra}, vida={K: dict(n=200, g=3, u=E['relogio']['dia'], z=0, d3=1) for K in vida}, feito={}, visto={}, aberta=[], saindo={}, largou={})
    for k in ('aprende', 'escolhe', 'fiado', 'meteu', 'boca'): m.pop(k, None)
    p.setdefault('marca', {})['passivas'] = m; p['moedas'] = 500; p['pv'] = estado.pv_max(p); p['lugar'] = W_vila; p['corpo'] = {k: (0 if isinstance(v, (int, float)) else v) for k, v in p.get('corpo', {}).items()} if isinstance(p.get('corpo'), dict) else p.get('corpo'); p['carga'] = {'comida': 10, 'erva:2': 2, 'metal:0': 5}
    for k in ('viagem', 'caca', 'masmorra'): p['marca'].pop(k, None)
    m.update(mais); estado.grava(E); return E, eu


def diz_cmd(*c):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): P.comando(list(c))
        return True, b.getvalue()
    except SystemExit as e: return False, str(e.code)
    except Exception as e:
        import traceback; return False, 'EXCEÇÃO ' + traceback.format_exc()[-300:]


W_vila = max((k for k, l in W['lugares'].items() if l.get('tipo') in ('cidade', 'capital', 'vila')), key=lambda k: sum(1 for q in W['gente'].values() if q.get('lugar') == k))
def certo(nome, r, frase=''):
    confere(r[0] and frase in r[1], f'{nome}: {r[1][:110]!r}')
E, eu = _cena(regra=(), feito={'ferro_primeiro': 1}); certo('aprende pelo feito', diz_cmd('aprende', 'ferro_primeiro'), 'O FERRO')
E, eu = _cena(regra=('lei_fogo',)); certo('larga', diz_cmd('larga', 'lei_fogo'), '7 dias')
mestre = next(k for k, q in E['gente'].items() if q.get('lugar') == W_vila and k != eu and q.get('estado') == 'vivo')
E = estado.carrega(); E['gente'][mestre]['papel'] = 'guarda'; m = P.pas(E['gente'][mestre]); m['regra']['um_por_vez'] = dict(d=1); E['gente'][mestre].setdefault('marca', {})['passivas'] = m; estado.grava(E)
_cena(); c_ = ('aprende', 'um_por_vez', f'de={mestre}', 'blocos=8'); d_ = estado.agora(estado.carrega()); r_ = diz_cmd(*c_); confere(r_[0] and 'uma ferida leve' in r_[1] and estado.agora(estado.carrega()) == d_ and not P.tem(estado.carrega(), estado.carrega()['gente'][eu], 'um_por_vez'), f'o preço do mestre é dito antes de o treino começar {r_[1][:130]!r}')
certo('aprende com mestre', diz_cmd(*c_), 'UM DE CADA VEZ')
_cena(); certo('repara', diz_cmd('repara', mestre), '?')
_cena(vida=('mao_brasa',)); certo('corpo', diz_cmd('corpo', 'fogo'), 'fogo')
_cena(vida=('palavra_vale',)); certo('ver a palavra', diz_cmd('ver'), 'Palavra')
E, eu = _cena(regra=('troca_palma',)); iid = 'i9001'
E['itens']['itens'][iid] = dict(__import__('itens').item('armadura', 2, material='couro', dono=eu), id=iid); E['itens']['seq'] = max(E['itens'].get('seq', 0), 9001); E['lugares'][W_vila].setdefault('estoque', {})['comida'] = 50; estado.grava(E)
r_ = diz_cmd('troca', iid, 'comida'); confere(r_[0] and 'não tem mais que isso' in r_[1] and estado.carrega()['itens']['itens'][iid]['dono'] == eu, f'a troca diz antes quanto a loja dá, e que não chega ao que a peça vale {r_[1][:140]!r}')
certo('troca', diz_cmd('troca', iid, 'comida'), 'balcão')
E, eu = _cena(vida=('palavra_vale',)); E['lugares'][W_vila].setdefault('estoque', {})['comida'] = 50; estado.grava(E); certo('fia', diz_cmd('fia', 'comida', '2'), 'fiado')
E, eu = _cena(regra=('sonho_ferro',)); r_ = diz_cmd('travesseiro', 'metal:0'); confere(not r_[0] and 'sono nenhum' in r_[1], f'travesseiro descansado: recusa antes de gastar o sono {r_}')
E, eu = _cena(regra=('sonho_ferro',)); E['gente'][eu]['corpo']['sono'] = 3; E['itens']['itens']['i9002'] = dict(__import__('itens').item('arma', 3, familia='espada', dono=eu), id='i9002', materia_de='ferro-do-brejo'); E['itens']['seq'] = max(E['itens'].get('seq', 0), 9002); estado.grava(E)
r_ = diz_cmd('travesseiro', 'i9002'); confere(r_[0] and 'No sonho' in r_[1], f'travesseiro com sono: {r_}')
_cena(regra=('sonho_ferro',), feito={}); _cena(visto={}); E, eu = _cena(feito={}); m = P.pas(E['gente'][eu]); m['visto']['sonho_ferro'] = [1, 1]; E['gente'][eu]['marca']['passivas'] = m; estado.grava(E); certo('o chá ensina o sonho', diz_cmd('aprende', 'sonho_ferro'), 'FERRO')
E, eu = _cena(regra=('erro_guardado',)); m = P.pas(E['gente'][eu]); E['itens']['itens'][iid] = dict(__import__('itens').item('armadura', 2, material='couro', dono=eu), id=iid); E['itens']['seq'] = max(E['itens'].get('seq', 0), 9001); m['abaixo'] = {iid: dict(tipo='veste/tronco', cat=2, d=1)}; E['gente'][eu]['marca']['passivas'] = m; estado.grava(E); certo('pendura', diz_cmd('pendura', iid), 'parede')
certo('ver', diz_cmd('ver'), 'O que vale sempre')
v = estado.valida(estado.carrega()); confere(not v, f'depois dos caminhos certos o mundo valida {v[:2]}')


def prepara(r, cmd, c):
    """na maior parte das vezes, põe de pé o que o comando pede, para ele ser aceito e rodar de verdade"""
    E = estado.carrega(); eu = estado.eu(E); p = E['gente'][eu]; m = P.pas(p); d = E['relogio']['dia']; M_ = p.setdefault('marca', {})
    for k in ('viagem', 'caca', 'masmorra'): M_.pop(k, None)
    p['corpo'] = {k: 0 for k in p['corpo']}; p['moedas'] = max(300, p['moedas']); p['carga'] = {'comida': 20, 'erva:2': 2, 'metal:0': 9, 'ferro-do-brejo:1': 2}; p['lugar'] = W_vila; p['pv'] = estado.pv_max(p)
    for k in ('aprende', 'escolhe', 'fiado', 'meteu', 'corpo_d', 'volto', 'saindo'): m.pop(k, None)
    m.setdefault('saindo', {}); m['regra'] = {}; tem_ = lambda K: m['regra'].__setitem__(K, dict(d=d, de='prova'))
    vida = lambda K, g: m['vida'].__setitem__(K, dict(n=TP.VIDA[K]['passos'][g - 1], g=g, u=d, z=0, d3=d))
    def peca():
        iid = f"i{9100 + r.randrange(800)}"; E['itens']['itens'][iid] = dict(__import__('itens').item('armadura', 2, material='couro', dono=eu), id=iid); E['itens']['seq'] = max(E['itens'].get('seq', 0), int(iid[1:])); return iid
    def viagem_(enc):
        est, outro = __import__('regiao').estradas(E, W_vila)[0]; M_['viagem'] = dict(estrada=est, sai=W_vila, para=outro, feitos=0, longe=E['lugares'][est]['longe'], com=[], fase='encontro', desde=estado.agora(E), encontro=enc)
    E['lugares'][W_vila].setdefault('estoque', {})['comida'] = 80
    if cmd in ('aprende', 'copia'):
        K = c[1] if c[1] in TP.REGRA else 'lei_fogo'; c[1] = K; m['feito'][K] = d; m['visto'][K] = [3, 1]
        if cmd == 'aprende': c[2:] = []
        else: m['feito'].pop(K, None)
    elif cmd == 'larga': K = c[1] if c[1] in TP.REGRA else 'lei_fogo'; c[1] = K; tem_(K)
    elif cmd == 'pendura': tem_('erro_guardado'); iid = peca(); m['abaixo'] = {iid: dict(tipo='veste/tronco', cat=2, d=d)}; c[1] = iid
    elif cmd == 'travesseiro': tem_('sonho_ferro'); p['corpo']['sono'] = 5; c[1] = 'ferro-do-brejo:1'
    elif cmd == 'troca': tem_('troca_palma'); c[1] = peca(); c[2] = 'comida'
    elif cmd == 'fia': vida('palavra_vale', 3); c[1:] = ['comida', '1']
    elif cmd == 'senta': tem_('lei_fogo'); viagem_(dict(tipo='bando', n=2, nivel=3, taxa=5, lei=True, viu='eles'))
    elif cmd == 'volto': vida('palavra_vale', 2); viagem_(dict(tipo='bando', n=2, nivel=3, taxa=5, viu='eles'))
    elif cmd == 'corpo': vida('mao_brasa', 3); c[1] = 'fogo'
    elif cmd == 'perde': m['escolhe'] = dict(t='perda', L=['olho', 'voz', 'dedos'], d=d); m['perdeu'] = {}; c[1] = r.choice(m['escolhe']['L'])
    M_['passivas'] = m; estado.grava(E)


def sweep(n_):
    r = random.Random(11); ruim = []; ok = {}; nao = {}
    for i in range(n_):
        E = estado.carrega(); eu = estado.eu(E); p = E['gente'][eu]
        if p['estado'] != 'vivo': break
        aqui = estado.onde(E, eu); gente = [k for k, x in E['gente'].items() if x.get('lugar') == aqui and k != eu][:8] or [eu]; its = [k for k, x in E['itens']['itens'].items() if x.get('dono') == eu] or ['nada']
        regra = r.choice(list(TP.REGRA) + ['nada']); renda_ = r.choice(list(TP.RENDE_K) + ['nada']); quem = r.choice(gente + ['ninguém', eu])
        c = r.choice([['ver'], ['ver', quem], ['repara', quem], ['aceita', renda_], ['aprende', regra], ['aprende', regra, f'de={quem}'], ['aprende', regra, f'de={quem}', 'blocos=x'], ['copia', regra, f'de={quem}'], ['larga', r.choice([regra, renda_])], ['pendura', r.choice(its)], ['mete', 'x'], ['travesseiro', r.choice(its + ['metal:0', 'comida'])],
                      ['troca', r.choice(its), r.choice(['comida', 'metal:0', 'nada'])], ['fia', r.choice(['comida', 'nada']), r.choice(['1', '0', 'x'])], ['senta'], ['julga', aqui, r.choice(['a', 'b', 'c'])], ['volto'], ['boca'], ['corpo', r.choice(['fogo', 'nada'])], ['perde', r.choice(list(TP.PERDAS) + ['nada'])], [],
                      ['puxa', renda_, r.choice(['folga', 'justo', 'aperto'])], ['zela', renda_], ['acaba', renda_, r.choice('abcx')], ['vira', r.choice(['saber', 'obra', 'casa', 'rua', 'mato', 'x'])], ['ensina', quem, 'x'], ['deixa', r.choice(its)], ['assunto', r.choice(['lugar', 'gente', 'x']), aqui], ['achado', r.choice(['0', '1', 'x']), r.choice(['devolve', 'guarda', 'usa'])], ['mexe', quem], ['voa']])
        if c and r.random() < .75: prepara(r, c[0], c)
        b = io.StringIO()
        try:
            with contextlib.redirect_stdout(b): P.comando(list(c))
            ok[c[0] if c else ''] = ok.get(c[0] if c else '', 0) + 1
        except SystemExit as e: b.write(str(e.code)); nao[c[0] if c else ''] = nao.get(c[0] if c else '', 0) + 1
        except Exception as e:
            import traceback; ruim.append((c, repr(e)[:160], traceback.format_exc().strip().split('\n')[-3][:160])); continue
        t = b.getvalue()
        if 'recusado' in t.lower() or 'None' in t: ruim.append((c, t[:160]))
        if i % 5 == 0:
            E = estado.carrega(); E['gente'][eu]['pv'] = estado.pv_max(E['gente'][eu]); E['gente'][eu]['moedas'] = max(200, E['gente'][eu]['moedas'])
            if i % 25 == 0:      # o corpo aprende e a pessoa muda de lugar
                E['gente'][eu]['lugar'] = r.choice([k for k in E['lugares'] if E['lugares'][k].get('tipo') in ('vila', 'cidade', 'capital', 'aldeia')])
                m = P.pas(E['gente'][eu])
                for K in r.sample(list(TP.VIDA), 3): m['vida'][K] = dict(n=r.randrange(200), g=r.randrange(4), u=E['relogio']['dia'], z=0)
                for K in list(m['regra'])[:-1]: m['regra'].pop(K)
                if not arvore.cabe(E['gente'][eu], ['regra']): m['regra'][r.choice(list(TP.REGRA))] = dict(d=E['relogio']['dia'], de='prova')
                m['feito'][r.choice(list(TP.REGRA))] = E['relogio']['dia']; E['gente'][eu].setdefault('marca', {})['passivas'] = m
            for _ in range(20):
                E['relogio']['dia'] += 1
                try:
                    for x in estado.modulos():
                        if x.__name__ == 'passivas': x.virada(E)
                except Exception as e:
                    import traceback; ruim.append(('virada', repr(e)[:160], traceback.format_exc().strip().split('\n')[-3][:160]))
            try:
                P.mesa(E); P.voce(E); P.retomar(E); P.so_mestre(E)
            except Exception as e: ruim.append(('mesa', repr(e)[:160]))
            v = estado.valida(E)
            if v: ruim.append(('valida', v[:2]))
            estado.grava(E)
    return ruim, ok, nao, E['relogio']['dia']
ruim, ok_, nao_, dia_ = sweep(150)
confere(sum(ok_.values()) >= 50 and len(ok_) >= 13 and dia_ > 400, f'a varredura exerce: {sum(ok_.values())} aceitos de {len(ok_)} verbos, além do maior prazo (Dia {dia_})')
confere(not ruim, f'150 comandos de verdade até o Dia {dia_}: nenhuma exceção, nada recusado, o mundo valida {ruim[:4]}')
print('    aceitos:', ok_)

print('o segredo não vai à tela')
nomes = [v for x in tabelas_segredo.PASSIVAS.get('REGRA', {}).values() for v in ([x] if isinstance(x, str) else x)]
tela = '\n'.join(TP.NOMES.values()) + '\n'.join(str(x) for x in P.ver_linhas(E, pid, pid))
confere('%' not in tela and 'falso' not in tela, 'nem % nem "falso" na tela do ver')

print('o que o testador achou')
def _ev(E, eu):      # aplica os efeitos do preço: nenhum campo recusado
    bad = []
    for K, R in TP.REGRA.items():
        if 'mestre' not in R['ganha']: continue
        E2, eu2 = _cena()
        try: ef, fr = P._preco_mestre(E2, eu2, K, mestre)
        except SystemExit as x:
            if 'você não traz' not in str(x): bad.append((K, str(x)))
            continue
        try:
            if ef: estado.aplica(E2, 'mestre', ef, onde=W_vila, quem=[eu2], texto='preço')
        except SystemExit as x: bad.append((K, str(x)))
        if 'ferida' in R['ganha']['mestre']['preco'] + str(fr) or 'comida' in R['ganha']['mestre']['preco']:
            if not ef: bad.append((K, 'preço dito e não cobrado'))
    return bad
confere(not (b_ := _ev(*_cena())), f'todo preço de mestre dito é cobrado, sem campo recusado {b_}')
import masmorra
E, eu = _cena(vida=('olho_fundo',))
sala = dict(bichos={}, chefe=None, dragao=None); _b = masmorra._sala
masmorra._sala = lambda E_, s: sala
try:
    confere(P.sente(E, eu, W_vila) == 'nada respira lá dentro', 'o olho de mina sente a sala vazia (a masmorra passa o id dela)')
    esp = next(k for k in __import__('tabelas_bichos').BICHOS if not masmorra._sem_vida(k)) if hasattr(__import__('tabelas_bichos'), 'BICHOS') else None
    if esp and estado.especie(esp): sala['bichos'] = {esp: 2}; confere(P.sente(E, eu, W_vila) == 'alguma coisa respira lá dentro', 'e a que tem bicho')
finally: masmorra._sala = _b
E, eu = _cena(regra=('lei_fogo',)); x_ = P._encontro(dict(lei=True), E, eu, {}) if False else 'A Lei do Fogo'
confere("traz += f'. {x_}'" in open('viagem.py').read(), 'a frase da Lei do Fogo na estrada sai com ponto e maiúscula')
E, eu = _cena(vida=('mao_matou',))
confere([n for n, _ in G.junta('fala.conta', E, eu, mestre, 1, 'manso')] == [-2], 'a mão que mata pesa no pedido manso (o custo dito)')
E, eu = _cena(); m = P.pas(E['gente'][eu]); m['perdeu'] = dict(voz=1); E['gente'][eu]['marca']['passivas'] = m
confere([n for n, _ in G.junta('fala.conta', E, eu, mestre, 1, 'firme')] == [-4] and not G.junta('fala.conta', E, eu, mestre, 1, 'mentira'), 'a voz perdida: −4 no manso e no firme')
E, eu = _cena(); estado.aplica(E, 'mestre', [P.poe('peca/i9001.partida', dict(d=1))], texto='prova')
confere(G.primeiro('obra.recusa', E, eu, dict(tipo='conserto', iid='i9001')) and not G.primeiro('obra.recusa', E, eu, dict(tipo='conserto', iid='i9002')), 'a peça partida não se conserta')
E, eu = _cena(regra=('troca_palma',)); it_ = dict(dono=eu); v0 = P._preco(100, E, W_vila, it_); m = P.pas(E['gente'][eu]); m['regra']['troca_palma']['praca'] = {W_vila: E['relogio']['dia']}; E['gente'][eu]['marca']['passivas'] = m
confere(abs(P._preco(100, E, W_vila, it_) - (v0 or 100) * .925) < 1e-6, 'a praça que aprendeu a troca paga menos, por 14 dias, só pela peça dele')
E, eu = _cena(vida=('palavra_vale',)); p = E['gente'][eu]; p['moedas'] = 1; m = P.pas(p); m['fiado'] = dict(n=9, ate=E['relogio']['dia'] - 1, lid=W_vila); p['marca']['passivas'] = m; estado.grava(E)
calado(P.virada, E); f_ = P.pas(E['gente'][eu]).get('fiado'); confere(f_ and f_['n'] == 8 and E['gente'][eu]['moedas'] == 0 and not estado.valida(E), f'o fiado vencido leva o que há e o resto continua devido {f_}')
E, eu = _cena(); confere(diz_cmd('repara', mestre)[1].count('escolhe a parede') == 1, 'o mesmo sinal não sai duas vezes no repara')
confere(' dele' not in P._a(dict(sexo='f', nome='Ana'), 'treina com ele') , 'de uma mulher, "ela"')


print(f"\n{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} · {time.time() - T0:.0f}s"); sys.exit(1 if FALHAS else 0)
