#!/usr/bin/env python3
"""provas_cruzada.py — A ETAPA DA VARIEDADE, PROVA DE CONJUNTO: A MATRIZ CRUZADA (as áreas juntas no mesmo corpo).      (variedade)

Os blocos: A essência + matéria + núcleo na MESMA peça · B duas essências opostas no corpo · C nível baixo com peça alta, e o contrário · D foco de silêncio/vazio ao lado de mago amigo ·
E passiva + ativa + classe + arma na mesma conta.
Em cada casa: o mundo com todas as frentes, a peça e o resto postos pelo gravador; a luta aberta por ato.luta_nova; toda opção oferecida (agora.linhas e agora.opcoes) aceita digitada tal qual
(luta.leva, a porta do ato.luta_roda); a luta aberta jogada até o fim por ato.luta_roda; lutas por semente até o fim; e a força: o ganho de vitória COM as essências, o núcleo e o resto contra
o MESMO corpo sem nada disso (as mesmas sementes; o PV do outro lado calibrado para a luta sem nada ficar perto de 50%).
  MX1 a luta abre e vai até o fim sem exceção   MX2 toda opção oferecida é aceita   MX3 a lei da briga desce as opostas   MX4 a força não passa do teto do desenho (+15 somados)
O que passa do teto sai listado com o número, e a prova sai com erro.

Uso: python3 provas_cruzada.py          curto (até uns 60 s; poucas sementes: o número é grosso, folga de 2 desvios)
     python3 provas_cruzada.py longa    todas as casas, muitas sementes (dezenas de minutos); `longa N` muda o número de lutas por lado
     ... so=A1,D                        só as casas cujo nome começa assim
Nada é gravado no save: pasta temporária."""
import collections, contextlib, io, json, os, pickle, random, shutil, sys, tempfile, time, traceback

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI); sys.dont_write_bytecode = True
_TMP = tempfile.mkdtemp(prefix='provas_cruzada_'); os.environ['MOTOR10_MUNDO'] = _TMP
ARG = sys.argv[1:]; LONGA = 'longa' in ARG; SO = next((a[3:].split(',') for a in ARG if a.startswith('so=')), None)
N = next((int(a) for a in ARG if a.isdigit()), 400 if LONGA else 32)
TETO = 15

import provas_vestes_porta as PV      # a porta do jogador (abre, roda, o mundo em pasta temporária); na curta ela cala o ensaio de lutas que põe a conta ao lado de cada ordem
import estado, gera, cria, peso, itens, ato, agora, luta, etapa_variedade, ganchos as G, tabelas as T
import provas_troca      # só a lista das frentes
import pessoas
import tabelas_materiais as TM, tabelas_nucleos as TN, tabelas_essencias as TE, tabelas_passivas as TP, tabelas_habilidades as H, nucleos, essencias

FRENTES = provas_troca.frentes()
T0 = time.time()
_BASE = {}


# ---------- o mundo e o corpo ----------
def mundo(berco='guarda'):
    """o mundo novo com TODAS as frentes e o personagem sem peça nem nada aprendido; gerado uma vez por berço e reposto a cada casa"""
    if berco not in _BASE:
        PV._poe({}); random.seed(7)
        E = gera.mundo(7); E = E[0] if isinstance(E, tuple) else E
        b = next(i for i, x in enumerate(cria.bercos(E)) if x['molde'] == berco)
        PV.calado(cria.nasce, E, 'humano', b, 'fio', 'Prova'); PV.calado(peso.entrada, E); PV.calado(etapa_variedade.entra, E, frentes=FRENTES)
        eu = estado.eu(E)
        tira = [['item', x['id'], 'uso', 'poe', None] for x in E['itens']['itens'].values() if x.get('dono') == eu and x.get('uso')]
        if tira: PV.ev(E, tira)
        estado.grava(E); _BASE[berco] = (PV._le(), eu)
    foto, eu = _BASE[berco]; PV._poe(foto); E = estado.carrega(); G.carrega()
    return E, eu


def monta(c, com):
    """o corpo da casa `c`. com=False: as mesmas peças sem essência nem núcleo, sem passiva, ativa nem classe"""
    E, eu = mundo(c.get('berco', 'guarda')); p = E['gente'][eu]; nv = c.get('nivel', 60); cat = c.get('cat', 5)
    molde = 'mago' if c.get('berco') == 'torre' else 'guerreiro'
    q = pessoas.padrao('x', nv, molde=molde)
    p['nivel'] = nv; p['atributos'].update({k: v for k, v in q['atributos'].items() if k in p['atributos']})
    m = pessoas.T.maestria_tipica(nv) if hasattr(pessoas.T, 'maestria_tipica') else 4
    p['maestria'] = dict({k: m for k in ('espada', 'cajado', 'arcano', 'escudo', 'armadura', 'punho', 'maça', 'lança')}); p['habilidades'] = {}
    for k in ('classe', 'classe2'): p.pop(k, None)
    p['pv'] = estado.pv_max(p); p['feridas'] = []; p['corpo'] = dict(fome=0, sono=0, cansaco=0); estado.grava(E)
    pecas = dict(c.get('pecas') or {})
    pecas.setdefault('arma', {}); pecas.setdefault('veste', {})
    for slot, campos in pecas.items():
        campos = campos if com else {}
        if slot == 'arma': PV.da(E, eu, 'arma', cat, 'arma', familia='espada', **campos)
        elif slot == 'veste': PV.da(E, eu, 'armadura', cat, 'veste', nome='gibão de prova', material=c.get('mat', 'malha'), **campos); PV.da(E, eu, 'armadura', cat, 'veste', nome='elmo de prova', material='malha', cobre=['cabeça'])
        elif slot == 'foco': PV.da(E, eu, 'foco', cat, 'foco', nome='cajado de prova', forma='cajado', **campos)
        elif slot == 'amuleto': PV.da(E, eu, 'amuleto', cat, 'pescoco', nome='amuleto de prova', **campos)
    if com:
        for k in c.get('hab') or ():
            org = next(x for x in H.letras_origem(k) if x not in ('classe', 'criada'))
            PV.ev(E, [['pessoa', eu, 'habilidade', 'aprende', dict(chave=k, origem=org, grau=3)]])
        if 'corda_dois' in (c.get('hab') or ()): PV.ev(E, [['pessoa', eu, 'carga.corda', 'soma', 1]])      # a Corda de Dois pede uma corda na carga
        if c.get('pas'): PV.ev(E, [['pessoa', eu, 'marca.passivas', 'poe', c['pas']]])
        if c.get('classe'): PV.ev(E, [['pessoa', eu, 'classe', 'toma', dict(chave=c['classe'], via='mestre')]])
    e = estado.valida(E)
    assert not e, f'o mundo da casa saiu torto: {e[:3]}'
    return E, eu


def lados(c):
    nv = c.get('nivel', 60); cat = c.get('cat', 5)
    rui = dict(nome='Rui', nivel=nv, molde='guerreiro', veste=dict(arma=['espada', cat], armadura=['malha', cat]))
    ivo = dict(nome='Ivo', nivel=nv, molde='mago' if c.get('magos') else 'guerreiro', veste=dict(arma=['espada', cat], armadura=['malha', cat]))
    bia = dict(nome='Bia', nivel=nv, molde='mago' if c.get('magos') else 'guerreiro', controla=False, veste=dict(arma=['espada', cat], armadura=['malha', cat]))
    if c.get('magos'):
        for d in (bia, ivo): d['veste']['foco'] = ['cajado', cat]; d.update(feiticos=['seta', 'faísca', 'escudo'], tradicao='arcano', maestria=dict(arcano=3, cajado=3))
    if c.get('trio'): return (rui, ivo, dict(ivo, nome='Lia')), (bia, dict(bia, nome='Caio'))      # três contra três: a Conta só abre com três de pé do mesmo lado
    return ((rui, ivo), (bia,)) if c.get('dupla') else ((rui,), ())


def abre(c, com):
    E, eu = monta(c, com); inimigos, aliados = lados(c)
    arq = PV.abre(E, eu, inimigos=inimigos, aliados=aliados)
    return arq, PV.le(arq)


# ---------- as opções ----------
def oferecidas(S):
    """[(nome de quem, a ordem)] de tudo o que a tela oferece agora: as linhas escritas e as opções que podem"""
    out = []
    for f in S['L']:
        if f['lado'] != 'A' or not f.get('controla') or f['estado'] != 'pe' or S.get('fim'): continue
        L = [o['ordem'] for o in agora.opcoes(S, f) if o['pode'] and o.get('ordem')]
        out += [(f['nome'], o) for o in dict.fromkeys(L + PV.ordens_da_tela(S))]
    return out


def aceita(S0):
    """toda ordem oferecida, escrita tal qual, numa cópia da luta: aceita (luta.leva) e joga a parada seguinte. Devolve os defeitos e quantas ordens"""
    import re
    ruins = []; foto = pickle.dumps(S0); L = oferecidas(pickle.loads(foto))
    for quem, o in L:
        if re.search(r'\b(NOME|ALIADO|INIMIGO|FEITIÇO)\b', o): ruins.append(f'ordem com buraco na tela: `{o}`'); continue
        S = pickle.loads(foto); luta.semente(11); random.seed(11)
        try: PV.calado(luta.leva, S, [f'{quem}: {o}']); PV.calado(luta.corre, S, interativo=True)
        except SystemExit as x: ruins.append(f'a tela oferece e a luta recusa: `{o}`: {x}')
        except Exception as x: ruins.append(f'`{o}` quebrou: {x!r} em {traceback.format_exc().splitlines()[-3].strip()}')
    return ruins, len(L)


def ate_o_fim(arq, R):
    """a luta aberta, jogada por ato.luta_roda até voltar ao estado; em cada parada a ordem sai do que a tela oferece (sorte fixa) ou nenhuma; as opções de até duas paradas se conferem"""
    ruins = []
    for n in range(80):
        S = PV.le(arq)
        if S.get('fim'): break
        L = oferecidas(S)
        if n in ((1, 3) if LONGA else (1,)) and L: ruins += [f"rodada {S['r']}: {x}" for x in aceita(S)[0]]
        L = [x for x in L if x[1] not in ('render', 'fugir', 'recuar') and not x[1].startswith(('render', 'fugir'))]
        o = R.choice(L) if L and R.random() < .6 else None
        try: PV.roda(arq, [f'{o[0]}: {o[1]}'] if o else [])
        except SystemExit as x:
            ruins.append(f'rodada {S["r"]}: `{o[1] if o else "(sem ordem)"}`: {x}'); break
        except Exception as x: ruins.append(f'rodada {S["r"]}: `{o[1] if o else "(sem ordem)"}` quebrou: {x!r} em {traceback.format_exc().splitlines()[-3].strip()}'); break
    else: ruins.append('a luta não acabou em 80 comandos')
    e = estado.valida(estado.carrega())
    return ruins + ([f'o mundo saiu torto da luta: {e[:3]}'] if e else [])


# ---------- a força ----------
def prepara(S, k):
    S = pickle.loads(pickle.dumps(S))
    for f in S['L']:
        f['controla'] = False
        if f['lado'] == 'B': f['pvmax'] = max(1, round(f['pvmax'] * k)); f['pv'] = f['pvmax']
    return pickle.dumps(S)


def vitorias(foto, n, ini=0):
    v = 0; erros = []; mana = [0, 0]
    for s in range(ini, ini + n):
        S = pickle.loads(foto); luta.semente(s); random.seed(s)
        try: luta.corre(S)
        except (Exception, SystemExit) as x: erros.append(f'semente {s}: {x!r} em {traceback.format_exc().splitlines()[-3].strip()}'); continue
        v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
        for i, quem in enumerate((S['L'][0]['nome'], 'Bia')):
            b = next((f for f in S['L'] if f['nome'] == quem), None)
            if b: mana[i] += (b.get('mana_max') or 0) - (b.get('mana') or 0)
    return 100 * v / max(1, n - len(erros)), erros, [m / max(1, n) for m in mana]


_K = {}
def calibra(c, S_sem):
    """o fator do PV do outro lado que deixa a luta SEM nada perto de 50% (por composição: nível, categoria, berço, quantos)"""
    chave = (c.get('berco', 'guarda'), c.get('nivel', 60), c.get('cat', 5), bool(c.get('dupla')), bool(c.get('trio')), bool(c.get('magos')), tuple(sorted(c.get('pecas') or ())), c.get('mat', 'malha'))
    if chave not in _K:
        lo, hi = .1, 10.0
        for _ in range(9 if LONGA else 5):
            k = (lo * hi) ** .5; v = vitorias(prepara(S_sem, k), 200 if LONGA else 30, 100000)[0]
            if v > 50: lo = k
            else: hi = k
        _K[chave] = (lo * hi) ** .5
    return _K[chave]


# ---------- as casas ----------
def material(ess, base, cat):
    """a matéria de nome desta essência: da base pedida se há, a de maior categoria que não passa da peça"""
    L = [(k, v) for k, v in TM.MATERIAL.items() if v['essencia'] == ess and v['cat'] <= cat]
    da = [x for x in L if x[1]['base'] == base] or L
    return max(da, key=lambda x: (x[1]['cat'], x[0]))[0] if da else None


def triplas():
    """A: cada núcleo com uma matéria e uma liga de outras essências, na mesma peça"""
    esp = list(TN.NUCLEOS); outras = [e for e in TE.E_ORDEM if material(e, 'metal', 5)]; out = []
    slots = ('arma', 'veste')
    for i, k in enumerate(esp):
        for j, slot in enumerate(slots):
            if not LONGA and j != i % 2: continue
            en = nucleos.essencia_de(k)
            ms = [e for e in outras if e != en]; em = ms[(i * 3 + j) % len(ms)]
            el = [e for e in TE.E_ORDEM if e not in (en, em, TE.OPOSTA[en], TE.OPOSTA[em])][(i * 5 + j) % 20]
            campos = dict(materia_de=material(em, 'metal', 5), liga_de=[el], nucleo_de=k, nucleo_cat=5, nucleo_essencia=en)
            out.append(dict(nome=f'A{i:02d} {slot}: {k}({en}) + {campos["materia_de"]}({em}) + liga {el}', pecas={slot: campos}))
    return out if LONGA else out[::2] + out[1:6:2]


def opostas():
    out = []
    for i, (a, b) in enumerate(TE.PARES):
        out.append(dict(nome=f'B{i:02d} arma {a} × veste {b}', pecas=dict(arma=dict(liga_de=[a]), veste=dict(liga_de=[b])), briga=(a, b)))
        if LONGA: out.append(dict(nome=f'B{i:02d} arma {b} × veste {a}', pecas=dict(arma=dict(liga_de=[b]), veste=dict(liga_de=[a])), briga=(a, b)))
    return out


def niveis():
    out = []
    es = TE.E_ORDEM if LONGA else ('fogo', 'sangue', 'vazio', 'tempo')
    for i, e in enumerate(es):
        for nome, nv, cat in (('nível 3, peça Primordial', 3, 7), ('nível 150, peça Incomum', 150, 1)):
            out.append(dict(nome=f'C{i:02d} {nome}: {e}', nivel=nv, cat=cat, pecas=dict(arma=dict(liga_de=[e]), veste=dict(liga_de=[e]))))
    return out


def focos():
    out = []
    for i, e in enumerate(('silêncio', 'vazio')):
        for cat in ((1, 3, 5, 7) if LONGA else (5,)):
            out.append(dict(nome=f'D{i} foco de {e} cat {cat} (liga), com mago amigo', berco='torre', cat=cat, dupla=True, magos=True, pecas=dict(foco=dict(liga_de=[e]))))
        k = 'fiandeira' if e == 'silêncio' else 'golem-de-barro'
        out.append(dict(nome=f'D{i} foco de {e} (núcleo {k}) cat 5, com mago amigo', berco='torre', cat=5, dupla=True, magos=True, pecas=dict(foco=dict(nucleo_de=k, nucleo_cat=5, nucleo_essencia=e))))
        out.append(dict(nome=f'D{i} três peças de {e} (coro) cat 5, com mago amigo', berco='torre', cat=5, dupla=True, magos=True, pecas=dict(foco=dict(liga_de=[e]), veste=dict(liga_de=[e]), amuleto=dict(liga_de=[e]))))
    return out


def vida(k, g=3): return dict(g=g, n=TP.VIDA[k]['passos'][g - 1], z=0, d3=1)


def contas():
    """E: passiva + ativa + classe + arma na mesma conta"""
    golpe = (('conta_tres', 'bate_dois'), ('canta_golpe', 'eu_disse'), ('corda_dois', 'recolhe_corda'), ('balde_tempera', 'choque_tempera'), ('deixa_ferro', 'arranca_ferro'), ('toma_mal', 'cobra_junto'))
    pas = (dict(regra=dict(um_por_vez=dict(d=1)), vida={}), dict(regra=dict(dor_depois=dict(d=1)), vida=dict(mao_matou=vida('mao_matou'))), dict(regra={}, vida=dict(cicatriz=dict(vida('cicatriz'), alvo=[['golpe', 'corte']] * 3))),
           dict(regra=dict(ferro_primeiro=dict(d=1)), vida={}), dict(regra={}, vida=dict(voto_velho=vida('voto_velho'))), dict(regra=dict(ferro_pai=dict(d=1)), vida=dict(sangue_amargo=vida('sangue_amargo'))))
    classes = ('pelejador', 'anteparo', 'sanhudo', 'malheiro', 'sangrador', 'lamina_centelha')
    ess = ('sangue', 'som', 'terra', 'gelo', 'peso', 'veneno'); out = []
    for i, par in enumerate(golpe):
        for j in ((0, 2, 4) if LONGA else (0,)):
            k = (i + j) % len(classes)
            out.append(dict(nome=f'E{i}{j} arma {ess[k]} + {"/".join(par)} + {"/".join(list(pas[k]["regra"]) + list(pas[k]["vida"]))} + classe {classes[k]}', trio=True, hab=par, pas=pas[k], classe=classes[k],
                            pecas=dict(arma=dict(liga_de=[ess[k]], materia_de=material(ess[k], 'metal', 5)) if material(ess[k], 'metal', 5) else dict(liga_de=[ess[k]]))))
    return out


def casas():
    A, B, C, D, E = triplas(), opostas(), niveis(), focos(), contas()
    if LONGA: return A + B + C + D + E
    return A[::4][:3] + [B[i] for i in (3, 7)] + C[:2] + D[1:2] + D[-1:] + E[:2] + E[3:4]      # a curta: uma amostra de cada bloco (a longa corre todas)


def roda_casa(c, R):
    r = dict(nome=c['nome'], ruins=[], ofertas=0)
    try:
        arq_s, S_sem = abre(c, False)
        k = calibra(c, S_sem); base = prepara(S_sem, k)
        arq, S = abre(c, True)
        x, r['ofertas'] = aceita(S); r['ruins'] += x
        com = prepara(S, k)
        if c.get('briga'):
            Z = pickle.loads(com); luta.semente(1); PV.calado(luta.passo, Z); f = next(f for f in Z['L'] if f['lado'] == 'A' and f['nome'] not in ('Bia',))
            veio = {e: n for u, L in (f.get('ess') or {}).items() if u in ('arma', 'veste') for e, n in L}
            if any(veio.get(e, 0) > 2 for e in c['briga']): r['ruins'].append(f'MX3 a lei da briga: opostas no corpo e uma ficou em {veio}')
        vs, e1, ms = vitorias(base, N); vc, e2, mc = vitorias(com, N)
        r.update(sem=vs, com=vc, ganho=vc - vs, mana=(ms, mc) if c.get('magos') else None); r['ruins'] += e1[:2] + e2[:2]
        r['ruins'] += ate_o_fim(arq, R)
    except (Exception, SystemExit) as x:
        r['ruins'].append(f'a casa quebrou: {x!r} em ' + ' | '.join(l.strip() for l in traceback.format_exc().splitlines() if l.strip().startswith('File'))[-400:])
    return r


def partes(c, k, n):
    """o ganho de cada pedaço da casa: a casa inteira menos ele (as mesmas sementes; positivo = o pedaço ajuda)"""
    def vale(x):
        _, S = abre(x, True); return vitorias(prepara(S, k), n, 50000)[0]
    tudo = vale(c); out = []
    for slot, campos in (c.get('pecas') or {}).items():
        for campo in [x for x in ('materia_de', 'liga_de', 'nucleo_de') if campos.get(x)]:
            fora = {a: b for a, b in campos.items() if a != campo and not (campo == 'nucleo_de' and a.startswith('nucleo_'))}
            out.append(f"{slot}.{campo}={campos[campo]}: {tudo - vale(dict(c, pecas=dict(c['pecas'], **{slot: fora}))):+.0f}")
    for x in ('hab', 'pas', 'classe'):
        if c.get(x): out.append(f'{x}: {tudo - vale({a: b for a, b in c.items() if a != x}):+.0f}')
    return '; '.join(out)


def main():
    R = random.Random(5); L = [c for c in casas() if not SO or c['nome'].startswith(tuple(SO))]
    print(f'{len(L)} casas, {N} lutas por lado; frentes: {len(FRENTES)}', flush=True)
    feitas = []
    for c in L:
        t = time.time(); r = roda_casa(c, R); feitas.append(r)
        print(f"{r['nome']}: " + (f"sem {r['sem']:.0f} com {r['com']:.0f} ganho {r['ganho']:+.0f}" if 'ganho' in r else 'SEM MEDIDA') + (f" · Mana gasta (sem → com): o dono {r['mana'][0][0]:.1f} → {r['mana'][1][0]:.1f}, a Bia {r['mana'][0][1]:.1f} → {r['mana'][1][1]:.1f}" if r.get('mana') else '')
              + f" · {r['ofertas']} ordens · {time.time() - t:.1f}s" + ('' if not r['ruins'] else f"   DEFEITO: {r['ruins'][0][:300]}"), flush=True)
    # o teto: a folga é 2 desvios de uma diferença de duas proporções perto de 50%
    folga = 0 if LONGA else 200 * (.5 / N) ** .5
    acima = sorted((r for r in feitas if r.get('ganho', 0) > TETO), key=lambda r: -r['ganho'])[:None if LONGA else 1]
    if acima:
        print(f'\nacima de +{TETO}: medindo de novo com {4 * N} lutas e outras sementes')
        for r in acima:
            c = next(c for c in L if c['nome'] == r['nome']); _, S_sem = abre(c, False); k = calibra(c, S_sem); base = prepara(S_sem, k); _, S = abre(c, True); com = prepara(S, k)
            n2 = 4 * N if LONGA else 2 * N
            r['conf'] = vitorias(com, n2, 50000)[0] - vitorias(base, n2, 50000)[0]; r['nconf'] = n2
    passa = [r for r in acima if r['conf'] > TETO + (0 if LONGA else folga / 2 ** .5)]
    grossos = [r for r in feitas if 'sem' in r and not 20 <= r['sem'] <= 80]
    ruins = [r for r in feitas if r['ruins']]
    print('\n== RESUMO')
    print(f"{'ok    ' if not ruins else 'FALHA '} MX1/MX2/MX3 {len(feitas) - len(ruins)} de {len(feitas)} casas sem defeito; {sum(r['ofertas'] for r in feitas)} ordens da primeira tela aceitas e jogadas")
    for r in ruins:
        for x in list(dict.fromkeys(r['ruins']))[:4]: print(f"   {r['nome']}: {x[:500]}")
    print(f"{'ok    ' if not passa else 'FALHA '} MX4 teto +{TETO}: {len(passa)} casa(s) acima (folga {folga if not LONGA else 0:.0f})")
    for r in sorted(acima, key=lambda r: -r['conf']): print(f"   {'PASSA' if r in passa else 'no ruído'}  {r['nome']}: {r['ganho']:+.1f} ({N} lutas), {r['conf']:+.1f} ({r['nconf']} lutas)")
    baixo = sorted((r for r in feitas if r.get('ganho', 0) < -10), key=lambda r: r['ganho'])
    if baixo: print('   o que PIORA o dono em mais de 10:'); [print(f"   {r['nome']}: {r['ganho']:+.1f}") for r in baixo]
    if LONGA:
        print('   de onde vem (a casa inteira menos cada pedaço):')
        for r in [x for x in passa] + baixo[:8]:
            c = next(c for c in L if c['nome'] == r['nome']); _, S_sem = abre(c, False); print(f"   {r['nome']}: " + partes(c, calibra(c, S_sem), 2 * N), flush=True)
    if grossos: print(f"   {len(grossos)} casa(s) com a luta sem nada fora de 20–80% (a medida ali é fraca): " + '; '.join(f"{r['nome'][:3]} {r['sem']:.0f}%" for r in grossos))
    for b in 'ABCDE':
        g = [r['ganho'] for r in feitas if r['nome'].startswith(b) and 'ganho' in r]
        if g: print(f'   bloco {b}: {len(g)} casas, ganho médio {sum(g) / len(g):+.1f}, de {min(g):+.1f} a {max(g):+.1f}')
    print(f'{time.time() - T0:.0f} s')
    return 1 if ruins or passa else 0


if __name__ == '__main__':
    try: rc = main()
    finally: shutil.rmtree(_TMP, ignore_errors=True)
    sys.exit(rc)
