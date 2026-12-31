#!/usr/bin/env python3
"""provas_passivas_dons.py — a área 9: cada dom pelo que o jogo chama, com o efeito, o custo e o que o anula (nada do motor trocado por falso; só o tempo do céu é posto). Pasta temporária.
Uso: python3 provas_passivas_dons.py"""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_dons_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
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

print('um dom por vez, pelo que o jogo chama (nada trocado por falso)')
import ato, caca, oficio, viagem, itens, regiao, estado as _es
BASE = estado.carrega()
def mundo():
    estado.grava(copy.deepcopy(BASE)); E, eu = _cena(); return E, eu
def da(E, eu, K, g=3, **v):
    p = E['gente'][eu]; m = P.pas(p)
    if K in TP.VIDA: m['vida'][K] = dict(dict(n=TP.VIDA[K]['passos'][max(g, 1) - 1], g=g, u=E['relogio']['dia'], z=0), **v)
    else: m['regra'][K] = dict(d=1, **v)
    p.setdefault('marca', {})['passivas'] = m; estado.grava(E); return estado.carrega()
def vd(E, eu, K): return P.pas(E['gente'][eu])['vida'].get(K) or {}

# a Mão de um Ferro Só numa bancada pior: a tela da conta e a obra
erros = []
for g in (1, 2, 3):
    E, eu = mundo(); E['lugares'][W_vila]['oficina'] = 2; p = E['gente'][eu]; p.setdefault('maestria', {})['forja'] = 4; p['carga'] = {'metal:0': 40, 'carvão': 40, 'couro:0': 20, 'madeira:0': 20, 'comida': 10}
    E = da(E, eu, 'ferro_so', g, tipos={'espada': 12}, banca=3, fora=0)
    peca = itens.item('arma', 0, familia='espada')
    try:
        c = oficio.valor(E, eu, 0, lid=W_vila, peca=peca)
        nomes_ = [n for x in c['partes'] for n, _ in x['mais']]
        if c['oficina'] != 3 or 'a melhor bancada em que você já fez um' not in nomes_: erros.append((g, c['oficina'], nomes_))
        calado(oficio.forjar, E, eu, peca, blocos=0)
        if not oficio.obras_de(E, eu): erros.append((g, 'a obra não abriu'))
    except Exception as e: erros.append((g, __import__('traceback').format_exc()[-500:]))
confere(not erros, f'Ferro Só, numa oficina pior que a dele, nos três graus: a conta e a obra {erros}')

# o Sono de Estrada, por ato.passa
def dorme(g, onde, blocos=1):
    E, eu = mundo(); E['gente'][eu]['corpo'].update(sono=9, cansaco=12, fome=0)
    if g: E = da(E, eu, 'sono_chao', g)
    calado(ato.passa, E, eu, blocos, 'dormir', dorme=onde, texto='prova', para=False)
    c = E['gente'][eu]['corpo']; return 9 - c['sono'], 12 - c['cansaco']
sem_ch, sem_ca = dorme(0, 'chao'), dorme(0, 'cama')
confere(dorme(1, 'chao') == sem_ca and sem_ch[0] < sem_ca[0], f"Sono de Estrada g1: o chão vale a cama ({dorme(1, 'chao')} = {sem_ca}; sem o dom {sem_ch})")
confere(dorme(1, 'cama') == (sem_ca[0] - 1, sem_ca[1]), f"g1: a cama tira 1 de sono a menos ({dorme(1, 'cama')})")
a, b = dorme(3, 'chao'), dorme(3, 'chao', 2)
confere(a[0] > sem_ca[0] and a[1] > sem_ca[1] and b[0] - a[0] == sem_ca[0], f'g3: o primeiro bloco do dia no chão vale mais que a cama, e só o primeiro ({a}, {b})')

# Deixa Um: a coleta de verdade, a matéria com nome, a volta no prazo
ermo = next(v for v in BASE['lugares'][W_vila].get('vizinhos') or [] if BASE['lugares'][v].get('coleta') is not None)
def _colhe(E, eu, bem, ha):
    E['lugares'][ermo].setdefault('coleta', {})[bem] = ha; E['lugares'][ermo].setdefault('coleta_teto', {})[bem] = 40
    ef = G.junta('coleta.rendeu', E, E['gente'][eu], ermo, bem, 1, eu)
    estado.aplica(E, 'coletar', ef + [['lugar', ermo, 'coleta.' + bem, 'soma', -1]], texto='prova')
E, eu = mundo(); E = da(E, eu, 'deixa_um'); _colhe(E, eu, 'metal:2', 2)
r = P.pas(E['gente'][eu])['regra']['deixa_um']; confere(f'{ermo}@metal:2' in (r.get('veios') or {}), f'Deixa Um: o veio que ficou em 1 fica guardado {r}')
E['relogio']['dia'] += 61; calado(P.virada, E)
confere(E['lugares'][ermo]['coleta']['metal:2'] == 2 and not E['lugares'][ermo].get('estoque', {}).get('metal:2'), f"60 dias depois o veio volta ao ermo ({E['lugares'][ermo]['coleta']['metal:2']})")
_colhe(E, eu, 'metal:2', 1); confere(P.tem(E, E['gente'][eu], 'deixa_um') is None and 'calado até' in '\n'.join(P.ver_linhas(E, eu, eu)), 'tirar o último cala o dom por um ano')
E['relogio']['dia'] += 365; confere(P.tem(E, E['gente'][eu], 'deixa_um') is True, 'e passado o ano ele volta')
E, eu = mundo(); E = da(E, eu, 'deixa_um')
for bem in ('metal:0', 'madeira:0', 'couro:0'): _colhe(E, eu, bem, 2)
confere('deixa_um' in P.pas(E['gente'][eu])['feito'], 'o feito: o último deixado em três veios')
import materiais_mundo as MM, tabelas_materiais as TM, teste
def _tiravel(n):
    E, eu = mundo(); E['lugares'][ermo].setdefault('veios', {})[n] = 2; estado.aplica(E, 'mestre', __import__('caderno').aprende(E, eu, f'lugar/{ermo}@{n}', 'o veio'), texto='prova'); return not MM.pode_tirar(E, eu, ermo, n)
nome_ = next(n for n, x in TM.MATERIAL.items() if x['cat'] == 2 and x['base'] == 'metal' and _tiravel(n))
E, eu = mundo(); E = da(E, eu, 'deixa_um'); E['lugares'][ermo].setdefault('veios', {})[nome_] = 2; E['lugares'][ermo].setdefault('veios_teto', {})[nome_] = 4; E['gente'][eu]['lugar'] = W_vila; estado.aplica(E, 'mestre', __import__('caderno').aprende(E, eu, f'lugar/{ermo}@{nome_}', 'o veio'), texto='prova')
for tent in range(40):
    v_ = dict(k=nome_, feito=99, feito_esc=0, esc=0, arranca=False, tirou=0)
    E['lugares'][ermo]['veios'][nome_] = 2; L_ = []; calado(MM._passo, E, eu, [], ermo, v_, L_)
    if v_['tirou']: break
r = P.pas(E['gente'][eu])['regra']['deixa_um']
confere(E['lugares'][ermo]['veios'][nome_] == 1 and f'{ermo}@{nome_}' in (r.get('veios') or {}), f"a matéria com nome, tirada no veio de verdade, também conta ({nome_}: {E['lugares'][ermo]['veios'][nome_]}, {r}, {L_})")
E['relogio']['dia'] += 61; calado(P.virada, E); confere(E['lugares'][ermo]['veios'][nome_] == 2 and estado.valida(E) == [], f"e volta no prazo ({E['lugares'][ermo]['veios'][nome_]}) {estado.valida(E)[:2]}")

# Sai com a Chuva: viagem.ir de verdade, com o céu trocado pelo tempo do próprio mundo
from unittest import mock
est, outro = next((e, o) for e, o in regiao.estradas(BASE, W_vila) if not BASE['lugares'][e].get('fechada'))
def parte_(dom, i, chuva=True):
    E, eu = mundo(); E['lugares'][est].update(bando=12, perigo=3); E['lugares'][est].pop('passa', None); E['relogio']['semente'] = 500 + i; E['relogio']['dia'] += i
    if dom: E = da(E, eu, 'sai_chuva')
    ceu = estado.da_etapa('ceu')
    with mock.patch.object(ceu, 'nome', lambda *a: 'chuva' if chuva else 'limpo'):      # o tempo que faz, não o código em prova
        out = calado(viagem.ir, E, eu, outro)
        for _ in range(8):
            v = (E['gente'][eu].get('marca') or {}).get('viagem')
            if not isinstance(v, dict) or v['fase'] != 'anda': break
            E['gente'][eu]['corpo'].update(sono=0, cansaco=0, fome=0); calado(viagem.segue, E, eu)
    return E, eu, ((E['gente'][eu].get('marca') or {}).get('viagem') or {}).get('encontro')
com_ = sum(1 for i in range(10) if (parte_(True, i)[2] or {}).get('tipo') == 'bando'); sem_ = sum(1 for i in range(10) if (parte_(False, i)[2] or {}).get('tipo') == 'bando')
confere(com_ == 0 and sem_ >= 2, f'Sai com a Chuva: {com_} bandos em 10 partidas com chuva (sem o dom, {sem_})')
E, eu = mundo(); E['lugares'][est].update(bando=0, perigo=0); E['lugares'][est].pop('passa', None); estado.grava(E); aqui_, la_ = W_vila, outro
ceu = estado.da_etapa('ceu')
with mock.patch.object(ceu, 'nome', lambda *a: 'chuva'):
    for i in range(3):
        E['gente'][eu]['corpo'].update(sono=0, cansaco=0, fome=0); calado(viagem.ir, E, eu, la_)
        for _ in range(12):
            v = (E['gente'][eu].get('marca') or {}).get('viagem')
            if not isinstance(v, dict): break
            E['gente'][eu]['corpo'].update(sono=0, cansaco=0, fome=0); calado(viagem.segue, E, eu)
        aqui_, la_ = la_, aqui_
m = P.pas(E['gente'][eu]); confere(m.get('chuvas') == 3 and 'sai_chuva' in m['feito'], f"três viagens inteiras com tempo ruim abrem o feito ({m.get('chuvas')}, {list(m['feito'])})")

# A Lei do Fogo: o pão partido vale até o sol
E, eu = mundo(); E = da(E, eu, 'lei_fogo'); E['lugares'][est].update(bando=12, perigo=3); E['lugares'][est].pop('passa', None); E['relogio']['bloco'] = 5
v = dict(estrada=est, sai=W_vila, para=outro, feitos=0, longe=BASE['lugares'][est]['longe'] + 3, com=[], fase='encontro', desde=estado.agora(E), encontro=dict(tipo='bando', n=2, nivel=3, taxa=5, lei=True, viu='eles'))
E['gente'][eu]['marca']['viagem'] = v; E['gente'][eu]['carga'] = dict(comida=10); estado.grava(E)
r_ = diz_cmd('senta'); E = estado.carrega(); v = E['gente'][eu]['marca']['viagem']
confere(r_[0] and v['fase'] == 'anda' and v['feitos'] == 0 and v.get('lei_ate', 0) > estado.agora(E), f'senta: comem, ninguém marcha sozinho, e a lei vale até o sol {r_[1][-90:]!r}')
enc = dict(tipo='bando', n=3, nivel=4, taxa=9)
confere(viagem.encontro_var(E, eu, v, enc) is None and viagem.encontro_var(E, eu, v, dict(enc, desafeto='x')) is None, 'antes do sol, nem bando nem desafeto')
E['relogio']['dia'] += 2; confere(viagem.encontro_var(E, eu, v, enc) is not None, 'depois do sol, a estrada volta a ser estrada')

# O Cheiro Deles, pela volta da luta
def volta_(E, eu, mortos=(), inim=(), **S_):
    """a volta de uma luta montada pelo próprio motor, com o fim posto à mão: os bichos mortos, e a gente de `inim` = (nome, estado, quem feriu por último)"""
    nomes = [f'{e}{i}' for i, e in enumerate(mortos)] + [x[0] for x in inim]
    S = luta.nova([lut('Prova', 10)], [lut(n, 5) for n in (nomes or ['ninguem'])], quieto=True, var=True); S.update(fim='A', **S_)
    f, outros = S['L'][0], S['L'][1:]; f['id'] = eu
    for o, e in zip(outros, mortos): o.update(estado='morto', bicho=e)
    for o, (n, estado_, ag) in zip(outros[len(mortos):], inim): o.update(estado=estado_, agressor=ag)
    ef = G.junta('luta.volta', E, S, f, eu, [])
    if ef: estado.aplica(E, 'mestre', ef, texto='prova')
    E['relogio']['dia'] += 1
E, eu = mundo()
for e in ('rato', 'lobo', 'javali', 'corvo', 'urso', 'aranha'): volta_(E, eu, mortos=(e,))
confere(vd(E, eu, 'cheiro_deles').get('n') == 1, f"seis espécies diferentes não são seis da mesma ({vd(E, eu, 'cheiro_deles')})")
for _ in range(5): volta_(E, eu, mortos=('lobo', 'rato'))
volta_(E, eu, mortos=('urso',)); v_ = vd(E, eu, 'cheiro_deles')
confere(v_['alvo'] in ('lobo', 'rato') and v_['n'] == v_['por'][v_['alvo']] == max(v_['por'].values()) and v_['por']['urso'] == 2, f'o alvo é a mais morta, e n é a contagem dela ({v_})')

# A Mão que Solta e a que Acaba
morto = lambda nome, por: (nome, 'morto', por)
rendido = lambda nome: (nome, 'rendido', None)
def maos(): E, eu = mundo(); E = da(E, eu, 'mao_poupa', 3, n=20, u=0); E = da(E, eu, 'mao_matou', 2, n=10, u=0); return E, eu
E, eu = maos(); volta_(E, eu, inim=[morto('um', 'Prova')] + [rendido(f'r{i}') for i in range(4)])
v_, k_ = vd(E, eu, 'mao_poupa'), vd(E, eu, 'mao_matou')
confere((v_['g'], v_['n']) == (3, 20), f'um morto armado tira 1 e os quatro poupados contam 1 ({v_})')
confere(k_['n'] == 10 + 1 - 4, f"cada vida poupada desconta 1 da mão que acaba ({k_['n']})")
E, eu = maos(); volta_(E, eu, inim=[morto('um', None)]); confere(vd(E, eu, 'mao_poupa')['n'] == 20 and vd(E, eu, 'mao_matou')['n'] == 10, 'morte sem mão conhecida não entra na conta dele')
E, eu = maos(); G.avisa('vencido', E, eu, 'fulano', 'matou_caido', W_vila); confere(vd(E, eu, 'mao_poupa')['n'] == 19, 'matar caído tira 1')
G.avisa('vencido', E, eu, 'outro', 'matou_rendido', W_vila); v_ = vd(E, eu, 'mao_poupa'); confere((v_['n'], v_['g']) == (0, 0), f'matar rendido apaga ({v_})')
E, eu = maos(); volta_(E, eu, inim=[morto('um', 'Prova')], rendido_morto=[dict(por='Prova', nome='um')]); confere(vd(E, eu, 'mao_poupa')['g'] == 0, 'o rendido morto na luta aberta também apaga')
confere('rendido' in TP.VIDA['mao_poupa']['custa'][0] and 'Vontade' not in ' '.join(TP.VIDA['mao_matou']['custa']), 'a tela diz o custo que há, e não o que ninguém cobra')

# o travesseiro, a barganha
E, eu = mundo(); E = da(E, eu, 'sonho_ferro'); E['gente'][eu]['corpo']['sono'] = 6; E['gente'][eu]['carga'] = {'ferro-do-brejo:1': 1}; estado.grava(E)
r_ = diz_cmd('travesseiro', 'ferro-do-brejo:1'); confere(r_[0] and __import__('essencias').nome('podridão') in r_[1], f'o sonho traz a essência principal da matéria {r_[1][:110]!r}')
listas = set()
for k in sorted(BASE['gente'])[:80]:
    if BASE['gente'][k]['estado'] == 'vivo': listas.add(tuple(P._perdas_possiveis(BASE, k, P.pas(BASE['gente'][k]))[:3]))
confere(len(listas) > 3, f'a barganha sorteia três perdas, não sempre as mesmas ({len(listas)} listas)')

print(f"\n{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} · {time.time() - T0:.0f}s"); sys.exit(1 if FALHAS else 0)
