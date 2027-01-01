#!/usr/bin/env python3
"""provas_nucleos.py — A ETAPA DA VARIEDADE, ÁREA 3: A PROVA DOS NÚCLEOS (nucleos.py, nucleos_luta.py, nucleos_mundo.py, tabelas_nucleos.py; projeto/etapa_variedade/areas/03_monstros.md, 2.8 a 2.10 e 8).      (variedade)

As metas, escritas ANTES de rodar:
  NU1 A FORÇA: o mesmo homem com e sem o núcleo (ligado + ativo), nos graus 0 e 2, na cena que o favorece e na neutra: até +9 na Épica, +11 na Única, +15 na Lendária; e nenhum passa de −9. E na cena que o favorece, cada um vale
      ao menos +2 na Épica, +3 na Única, +4 na Lendária. Mede-se em pares (a mesma semente com e sem). Quem diz é a medida LONGA, de 1000 pares ou mais, sem folga nenhuma, escrita em medidas_feras.json com a carimbada
      dos números que mediu: aqui se exige que a carimbada seja a de agora e que cada um dos 22 esteja na faixa, nas três categorias. As poucas lutas que correm aqui são só o alarme.
      O dragão da serra, a garça-velha e o cavaleiro têm de caber no teto também contra o mago de fogo de longe, o arqueiro e em três contra três.
  NU1b DOIS NO MESMO CORPO: os pares mais fortes de cada categoria, e os que valem pelo ligado, não passam de 1,6 vez o melhor dos dois, na medida longa; o segundo a falar custa ao dono o que a tela diz, o primeiro nunca; o primeiro que age,
      chamado ou pelo ligado, é a voz, e o ligado do outro cala; o cavaleiro em segundo não fala, e a tela o diz; e o vampiro em segundo só bebe o que passa do preço.
  NU1c O ENGOLE: o limite de grau sobe com a categoria, e o que passa dele acontece; engolir custa uma parte do que ESSE feitiço faria a ESTE dono, sempre menos do que ele tira, e nunca mais do que o teto; o que não fere custa um pouco por grau;
      o que sai de peça encantada conta pela peça, e não pela mão;
      quem não tem o PV não engole; o feitiço longo também se engole na hora de sair, por quem só se armou depois de ele começar, e o que não ia chegar em ninguém não se cobra; a tela diz o preço de cada feitiço já visto antes de se pagar; sem ordem, só engole o que faria mais do que custa. Mede-se numa GRADE, na medida longa: dono de couro, malha e placa, acordado na armadura que veste,
      de 90 a 130 na Épica, de 150 a 230 na Única, de 220 a 320 na Lendária; mago do nível dele, 40 e 90 acima; com e sem fome; com e sem ordem: 0,9 engole por luta ou mais de quem não tem ordem, e chamá-lo nunca com prejuízo além de dois erros.
      E, na cena que o favorece, o golem com o ativo vale mais do que só com o ligado, em cada categoria, por mais de duas vezes o erro.
  NU2 A RESPOSTA: todo ativo é negado pela peça que traz a Resposta a ele; e a essência contrária o corta.
  NU2b A ORDEM DA TELA: a ordem de cada um dos 22, copiada da tela, a luta aceita e cumpre.
  NU3 UM NÚCLEO POR CORPO, em cada jeito de fechar a luta (caça, masmorra, estrada, guarda, toca, dragão, rival): do que sempre tem, um certo, nunca zero nem dois, contado com o que o motor já dá; do que só tem de vez, perto de um em três.
  NU4 A VONTADE: o prazo de cada categoria e humor; atendida, baixa; três agrados, acordo; à beira, uma véspera; o toma tem vítima e acontece uma vez; o segundo a cala; a peça de mão alheia nasce com fome.
  NU5 OS CINCO DESTINOS, pelas funções dos comandos: forjar (a marca na peça), vender (a prata muda de mão, não nasce), estudar (os três cortes), dar a um lugar (uma regra só) e devolver.
  NU6 O MUNDO: um ano de viradas em até 0,02 s por dia de média e 3 KB por semana; o save vale, vai e volta em JSON; o contador entre 0 e 100, com o teto do mundo; sem o marco, nada; na luta sem S['var'], dado por dado a mesma.

Nada toca o save: tudo em memória, com a pasta do mundo trocada por uma temporária.
Uso: python3 provas_nucleos.py [forca|mundo] · medir CAT N [grava] [semente=S] [ESPÉCIE...] · engole CAT N [grava] [semente=S] · pares CAT N [grava] [semente=S] [A+B...] (as medidas longas, em segundo plano)     (tudo: até 1 minuto; semente fixa)"""
import contextlib, copy, io, itertools, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_nucleos_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, bichos, estado, gera, itens, etapa_variedade, ganchos as G, tabelas as T, tabelas_nucleos as TN
import nucleos as N, nucleos_luta as NL, nucleos_mundo as NM, medidas_feras as MF
from pessoas import padrao, veste

FALHAS = []; T0 = time.process_time(); NV = {3: 100, 4: 150, 5: 220}; TETO = {3: 9, 4: 11, 5: 15}; PISO = {3: 2, 4: 3, 5: 4}; TETO_CENA = {('grifo', 5): (20, 21), ('grifo', 4): (11, 19), ('grifo', 3): (9, 19)}      # (na cena dele; nela e com fome) o Mergulho só contra o arqueiro que recua a céu aberto: cair em cima de quem foge anula o arco. Passa do teto de propósito, ali e em mais lugar nenhum (a neutra segue no teto de todos): a resposta é o teto baixo e a haste firmada
NVM = {3: 60, 4: 215, 5: 310}; NVL = {3: 115, 4: 152, 5: 228}; NVP = {3: 240, 4: 300, 5: 400}; NVA = {3: 146, 4: 195, 5: 280}      # NV, o dono: na Épica, 100, que é quando a Vontade dele (60) acorda a armadura além da arma e do escudo (sintonia); com 90 ela lhe conta como Rara, e a medida mente. Os outros, o nível do mago (de longe), de quem enfrenta a lança, do mago (de perto) e do arqueiro


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


# ---------- NU1: a força
def P(nm, cat, esp=None, grau=0, fam='espada', humor='desperto', nv=None):
    p = veste(padrao(nm, nv or NV[cat], molde='arqueiro' if fam == 'arco' else 'guerreiro'), arma=(fam, cat), armadura=('couro' if fam == 'arco' else 'malha', cat), escudo=cat if fam == 'espada' else None)
    for e, w in zip((esp or '').split('+') if esp else (), (p['equip']['arma'], p['equip']['armaduras'][0])): e and w.update(nucleo_de=e, nucleo_cat=cat, nucleo_grau=grau, nucleo_humor=humor)      # 'a+b': dois no mesmo corpo
    return p


def mago(nm, cat, nv=None, sabe=('lança-de-fogo', 'seta', 'cura')): return veste(padrao(nm, nv or NV[cat], molde='mago', maestria={x: 6 for x in ('arcano', 'fé', 'verde', 'pacto', 'cajado')}, feiticos=list(sabe), tradicao='arcano'), armadura=('couro', cat), foco=('cajado', cat))


# a cena que favorece cada um. `nv`: o nível do outro em cada categoria, para que a luta sem o núcleo fique perto de meio a meio: numa luta que já está ganha (ou perdida) nada se mede.
# Quem não está aqui (serpe, dragão da serra, basilisco) rende mais de homem para homem, medido: a cena que o favorece é a neutra
NVF = 170; DOIS = dict(meus=1, deles=1); MAGO = dict(b='mago', inicio='longe', nv=NVM); ESCURO = dict(tempo=['escuro']); FRACO = dict(MAGO, b='mago fraco', nv={**NVM, 3: NVF})
CENA = {'verme-do-brejo': dict(tempo=['lama']), 'dragão-das-grutas': ESCURO, 'necromante': dict(meus=2, deles=2), 'vampiro': dict(ef='sangria'),
        'gigante': dict(fA='lança', nv=NVL), 'cavaleiro-da-cova': DOIS, 'múmia': dict(b='mago', nv=NVP), 'grifo': dict(b='arco', inicio='longe', nv=NVA), 'harpia': DOIS, 'golem-de-barro': FRACO, 'boi-de-cerro': dict(lugar=dict(sem_saida='B')), 'garça-velha': DOIS,
        'serpe-do-lodo': MAGO, 'bolor': dict(b='mago', nv=NVP), 'fiandeira': MAGO}


def corre(cat, n, esp=None, grau=0, cena=None, semente=1000, _c={}):
    """n lutas, cada uma com a semente dela: (os resultados, os usos por luta). Com e sem o núcleo correm as MESMAS sementes: a diferença se mede em pares, com um terço do ruído"""
    c = dict(cena or {}); ch = (cat, n, esp, grau, semente, json.dumps(c, sort_keys=True))
    if ch in _c: return _c[ch]
    meus = c.pop('meus', 0); deles = c.pop('deles', 0); fA = c.pop('fA', 'espada'); b_ = c.pop('b', None); mudo = c.pop('so_ligado', False); ef = c.pop('ef', None); nv = (c.pop('nv', None) or {}).get(cat); out = []; u = 0
    for i in range(n):
        _R.seed(semente + i); p = P('Eu', cat, esp, grau, fA)
        if ef: p['equip']['arma']['efeitos'] = [dict(chave=ef)]
        a = [p] + [P(f'Meu{j}', cat) for j in range(meus)]; b = [mago('Ele', cat, nv, *([('seta', 'cura')] if b_ == 'mago fraco' and cat == 3 else [('raio', 'lança-de-fogo', 'seta', 'cura')] if b_ == 'mago longo' else [])) if b_ in ('mago', 'mago fraco', 'mago longo') else P('Ele', cat, fam=b_ or 'espada', nv=nv)] + [P(f'Dele{j}', cat) for j in range(deles)]
        S = luta.nova(a, b, quieto=True, var=True, **copy.deepcopy(c))
        if mudo: NL.prepara(S); [n_.update(usos=0) for n_ in a[0].get('nuc') or luta.por_nome(S, 'Eu').get('nuc') or ()]      # só com o ligado
        luta.corre(S); out.append({'A': 1, 'B': 0}.get(S['fim'], .5)); u += (S.get('conta') or {}).get('nucleo', 0)
    if not esp or len(_c) < 400: _c[ch] = (out, u / n)
    return out, u / n


def dif(cat, n, esp, grau=0, cena=None, semente=1000):
    """(pontos a mais, o erro deles, usos por luta, quanto vence quem não o tem)"""
    a, u = corre(cat, n, esp, grau, cena, semente); b, _ = corre(cat, n, None, 0, cena, semente); d = [x - y for x, y in zip(a, b)]; m = sum(d) / n; return 100 * m, 100 * (sum((x - m) ** 2 for x in d) / n / n) ** .5, u, 100 * sum(b) / n


# os quatro que passavam do teto fora das cenas deles: o teto (e o teto virado do avesso) também contra o mago de fogo de longe, o arqueiro e em três contra três
ALEM = dict(mago=MAGO, arco=dict(b='arco', inicio='longe', nv=NVA), tres=dict(meus=2, deles=2)); TRES_CENAS = ('dragão-da-serra', 'garça-velha', 'cavaleiro-da-cova', 'hidra')
# os que calam o feitiço com o ativo: o teto também contra o mago que traz o raio, que canaliza (fora da carimbada: a cena é só deles; a linha gravada tem `longo` e `longo_fome`)
LONGO = dict(MAGO, b='mago longo'); DE_LONGO = ('serpe-do-lodo', 'golem-de-barro')
def de_longo(cat, n, e, semente=20000): return {k: round(media(cat, n, e, g, LONGO, semente)[0], 2) for k, g in (('longo', 0), ('longo_fome', 2))}
CARIMBO = lambda: MF.carimba([('nucleos_luta.py', '# ---------- a ordem e a tela')], TN.NUM, TN.FORCA, TN.RESISTE, CENA, NV, NVM, NVL, NVP, NVA, NVF, ALEM)      # o que a medida longa mediu
def na_faixa(cat, x, esp=None):
    """uma linha medida está na faixa? SEM folga: o piso na cena que o favorece; o teto nela, na neutra e com fome; e nenhuma abaixo do teto virado do avesso"""
    alto, com_fome = TETO_CENA.get((esp, cat), (TETO[cat],) * 2); v = [x['neutra']] + [x[k] for k in (*ALEM, 'longo', 'longo_fome') if k in x]
    return PISO[cat] <= x['favor'] <= alto and -TETO[cat] <= x['fome'] <= com_fome and max(v) <= TETO[cat] and min(v) >= -TETO[cat]


SEMENTES = 3      # a medida longa é a média de três sementes (S, S + 100.000, S + 200.000): perto da borda, uma só muda o veredito
def media(cat, n, esp, grau=0, cena=None, semente=20000):
    """(pontos, erro, usos, sem ele, os pontos de cada semente): n pares ao todo, um terço em cada semente"""
    m = -(-n // SEMENTES); X = [dif(cat, m, esp, grau, cena, semente + 100000 * i) for i in range(SEMENTES)]; q = lambda i: sum(x[i] for x in X) / SEMENTES
    return q(0), sum(x[1] ** 2 for x in X) ** .5 / SEMENTES, q(2), q(3), [round(x[0], 1) for x in X]


def do_ativo(cat, n, e, cena, semente):
    """(quanto o ativo sozinho soma, o erro): o mesmo homem com o núcleo inteiro e só com o ligado, em pares"""
    m = -(-n // SEMENTES); d = [x - y for i in range(SEMENTES) for x, y in zip(*(corre(cat, m, e, 0, c, semente + 100000 * i)[0] for c in (cena, dict(cena, so_ligado=True))))]; q = sum(d) / len(d); return 100 * q, 100 * sum((x - q) ** 2 for x in d) ** .5 / len(d)


# dois núcleos acordados no mesmo corpo: os mais fortes de cada categoria, uns com os outros, e a cena em que os dois têm o que fazer (contrato, capítulo 3: até 1,6 vez o melhor dos dois)
PARES = {**{x: None for x in ('hidra+elemental-do-fogo', 'hidra+dragão-da-serra', 'hidra+serpe', 'hidra+garça-velha', 'hidra+lobisomem', 'garça-velha+espectro', 'garça-velha+dragão-da-serra', 'garça-velha+serpe', 'garça-velha+bolor', 'bolor+basilisco')},
         'cavaleiro-da-cova+garça-velha': DOIS, 'fiandeira+serpe-do-lodo': MAGO, 'golem-de-barro+serpe-do-lodo': MAGO, 'golem-de-barro+fiandeira': MAGO,
         'golem-de-barro+grifo': MAGO, 'golem-de-barro+múmia': MAGO, 'golem-de-barro+garça-velha': FRACO, 'dragão-das-grutas+serpe': ESCURO, 'dragão-das-grutas+hidra': ESCURO, 'dragão-das-grutas+elemental-do-fogo': ESCURO}      # os seis últimos: um deles vale pelo LIGADO
def cabe(x): return x['soma'] <= 1.6 * x['melhor']


def medir_pares(cat, n, ps, semente=20000, grava=False):
    """a medida longa dos dois juntos, SEM folga"""
    fora = []; car = CARIMBO()
    for p in ps or PARES:
        c = PARES[p]; t, et, u, _, ts = media(cat, n, p, 0, c, semente); (b, eb, qual) = max((*media(cat, n, e, 0, c, semente)[:2], e.strip('+') + (' na roupa' if e[0] == '+' else '')) for e in (*p.split('+'), '+' + p.split('+')[1]))      # (variedade) o segundo anda na roupa, e a roupa com essência tem voz: o melhor dos dois mede-se também no lugar onde está
        x = dict(soma=round(t, 2), erro=round(et, 2), melhor=round(b, 2), erro_melhor=round(eb, 2), qual=qual, usos=round(u, 2), n=-(-n // SEMENTES) * SEMENTES, semente=semente, cada=ts); fora += [] if cabe(x) else [p]
        print(f"{p:34} juntos {t:+5.1f} ±{et:.1f}   o melhor, {qual}, {b:+5.1f} ±{eb:.1f}: 1,6 dele dá {1.6 * b:+5.1f}{'' if cabe(x) else '   PASSOU'}"); sys.stdout.flush(); grava and MF.grava(f'pares/{cat}', car, {p: x}, so=True)
    print('passou: ' + (', '.join(fora) or 'nenhum')); return bool(fora)


def forca(n=40):
    print('NU1 a força (o mesmo homem com e sem o núcleo; em pares, a mesma semente com e sem)')
    for cat in (3, 4, 5):
        m = MF.le(f'nucleos/{cat}'); L = m.get('linhas') or {}; fora = [e for e in TN.NUCLEOS if e in L and not na_faixa(cat, L[e], e)]; mudo = [e for e, x in L.items() if x['usos'] <= 0 and e != 'dragão-das-grutas']      # o dela, na cena do escuro, é o ligado
        confere(m.get('carimbo') == CARIMBO() and set(L) == set(TN.NUCLEOS) and all(x['n'] >= 1000 and len(x['cada']) >= 3 for x in L.values()) and all(k in L.get(e, {}) for e in TRES_CENAS for k in ALEM) and all(k in L.get(e, {}) for e in DE_LONGO for k in ('longo', 'longo_fome')), f'a medida longa da {T.CATS[cat]} é a dos números de agora, a média de três sementes, com 1000 pares ou mais em cada um dos 22 (senão: `python3 provas_nucleos.py medir {cat} 1500 grava`)')
        if L: med = sum(x['favor'] for x in L.values()) / len(L); confere(not fora and not mudo and PISO[cat] <= med <= TETO[cat], f"na {T.CATS[cat]}, sem folga nenhuma, cada um vale de {PISO[cat]} a {TETO[cat]} na cena que o favorece, e nenhum passa de {TETO[cat]} na neutra nem com fome (o dragão da serra, a garça, o cavaleiro e a hidra, nem contra o mago, o arqueiro e em três contra três; a serpe-do-lodo e o golem, nem contra o mago do raio); média {med:+.1f} ({', '.join(fora + mudo) or 'os 22'})"); print('      ' + ' · '.join(f"{e} {x['favor']:+.1f}" for e, x in L.items()))
        m = MF.le(f'pares/{cat}'); L = m.get('linhas') or {}; fora = [p for p, x in L.items() if not cabe(x)]
        confere(m.get('carimbo') == CARIMBO() and set(L) == set(PARES) and not fora and all(x['n'] >= 1000 and len(x['cada']) >= 3 for x in L.values()), f"dois núcleos no mesmo corpo, na {T.CATS[cat]}: nenhum par passa de 1,6 vez o melhor dos dois ({', '.join(fora) or 'os ' + str(len(PARES))}; senão: `python3 provas_nucleos.py pares {cat} 1500 grava`)"); print('      ' + ' · '.join(f"{p} {x['soma']:+.1f} de {1.6 * x['melhor']:.1f}" for p, x in L.items()))
    L = (MF.le('nucleos/3').get('linhas') or {}); solta = []      # o alarme: poucas lutas, agora, contra o que está escrito
    for e in TN.NUCLEOS:
        f, ef, *_ = dif(3, n, e, 0, CENA.get(e)); x = L.get(e)
        if x and abs(f - x['favor']) > 3.5 * (max(ef, 100 / n) ** 2 + x['erro'] ** 2) ** .5: solta.append(f"{e} {f:+.1f}, e o escrito é {x['favor']:+.1f}")
    confere(not solta, f'o alarme: {n} lutas de cada um, agora, não desmentem o que está escrito ({"; ".join(solta) or "nenhum"})')


def medir(cat, n, es, semente=20000, grava=False):
    """a conta longa, SEM folga: sai com erro se algum ficar fora. Com `grava`, fica escrita em medidas_feras.json (os números, o N e a semente)"""
    fora = []; car = CARIMBO(); L = {}
    for e in es or TN.NUCLEOS:
        c = CENA.get(e); f, ef, u, b, fs = media(cat, n, e, 0, c, semente); x, ex, *_ = media(cat, n, e, 0, None, semente) if c else (f, ef); g, eg, *_ = media(cat, n, e, 2, c, semente)
        L[e] = dict(favor=round(f, 2), erro=round(ef, 2), neutra=round(x, 2), erro_neutra=round(ex, 2), fome=round(g, 2), erro_fome=round(eg, 2), usos=round(u, 2), sem=round(b, 1), n=-(-n // SEMENTES) * SEMENTES, semente=semente, cada=fs)
        if e in TRES_CENAS: L[e].update({k: round(media(cat, n, e, 0, z, semente)[0], 2) for k, z in ALEM.items()})
        if e in DE_LONGO: L[e].update(de_longo(cat, n, e, semente))
        if e == 'golem-de-barro': L[e].update(zip(('ativo', 'erro_ativo'), (round(v, 2) for v in do_ativo(cat, n, e, c, semente))))
        ok = na_faixa(cat, L[e], e); fora += [] if ok else [e]
        print(f'{e:20} favor {f:+5.1f} ±{ef:.1f}   neutra {x:+5.1f} ±{ex:.1f}   com fome {g:+5.1f} ±{eg:.1f}   usos {u:.2f}   sem ele {b:.0f}%   (de {PISO[cat]} a {TETO[cat]}){''.join(f"   {k} {L[e][k]:+.1f}" for k in (*ALEM, 'longo', 'longo_fome') if k in L[e])}{"" if ok else "   FORA"}{f"   o ativo sozinho {L[e]['ativo']:+.1f} ±{L[e]['erro_ativo']:.1f}" if 'ativo' in L[e] else ""}'); sys.stdout.flush()
        if grava: MF.grava(f'nucleos/{cat}', car, {e: L[e]}, so=True)
    print('fora: ' + (', '.join(fora) or 'nenhum')); return bool(fora)


# o Engole, na grade: (o nível do dono), o que o mago tem a mais, a vontade e a armadura. O mago da Épica vai sem a lança, que passa do grau dele
DONO = {3: (90, 100, 130), 4: (150, 200, 230), 5: (220, 260, 300, 320)}; GRADE = lambda cat: itertools.product(DONO[cat], (0, 40, 90), (0, 2), ('couro', 'malha', 'placa'))
def do_golem(cat, dono, mais, grau, mat, quieto=True):
    """(S, o dono, o mago): o dono acordado em tudo o que veste e com força para isso"""
    p = veste(padrao('Eu', dono), arma=('espada', cat), armadura=(mat, cat), escudo=cat); at = p['atributos']; at['Vontade'] = max(60, at['Vontade']); at['Força'] = max(T.MATERIAIS[mat]['pede'], at['Força']); p['equip']['arma'].update(nucleo_de='golem-de-barro', nucleo_cat=cat, nucleo_grau=grau)
    S = luta.nova([p], [mago('Ele', cat, dono + mais, *([('seta', 'cura')] if cat == 3 else []))], var=True, quieto=quieto, inicio='longe'); NL.prepara(S); return S, *S['L']


def engole(cat, n, cel, modo, semente):
    """[(o resultado, os usos)] de n lutas numa casa da grade. modo: 'so' (só o ligado), 'robo' (sem ordem) ou 'ordem' (engole tudo o que couber)"""
    out = []
    for i in range(n):
        _R.seed(semente + i); S, f, _ = do_golem(cat, *cel); f['nuc'][0]['usos'] *= modo != 'so'
        if modo == 'ordem': f['nuc'] = [Sempre(f['nuc'][0])]
        luta.corre(S); out.append(({'A': 1, 'B': 0}.get(S['fim'], .5), (S.get('conta') or {}).get('nucleo', 0)))
    return out


class Sempre(dict):
    """o núcleo de quem dá a ordem de novo a cada uso: está sempre armado"""
    def __getitem__(self, k): return 'sim' if k == 'armado' else dict.__getitem__(self, k)


def medir_engole(cat, n, semente=20000, grava=False):
    """a medida longa da grade: em cada casa, os usos sem ordem e quanto o ativo soma ao ligado, sem e com ordem (em pares, a mesma semente)"""
    L = {}; car = CARIMBO()
    for cel in GRADE(cat):
        so = [a for a, _ in engole(cat, n, cel, 'so', semente)]; x = {}; robo = engole(cat, n, cel, 'robo', semente); igual = engole(cat, min(n, 100), cel, 'ordem', semente) == robo[:100]      # cem lutas com ordem, uma a uma iguais às do robô: ele já engolia tudo, e as outras não se repetem
        for m, r in (('robo', robo), ('ordem', robo if igual else engole(cat, n, cel, 'ordem', semente))):
            d = [a - b for (a, _), b in zip(r, so)]; q = sum(d) / n; u = sum(y for _, y in r) / n; x[m] = [round(100 * q, 1), round(100 * (sum((y - q) ** 2 for y in d) / n / n) ** .5, 1), round(u, 2)]
        k = f"{cel[0]}+{cel[1]} {cel[3]}{' com fome' if cel[2] else ''}"; L[k] = dict(x, n=n); print(f'{k:24} só o ligado vence {100 * sum(so) / n:3.0f}%   ' + '   '.join(f'{m} {v[0]:+5.1f} ±{v[1]:.1f}, {v[2]:.2f} por luta' for m, v in x.items()) + ('' if engole_bom(L[k]) else '   FORA')); sys.stdout.flush()
    grava and MF.grava(f'engole/{cat}', car, L); fora = [k for k, x in L.items() if not engole_bom(x)]; print('fora: ' + (', '.join(fora) or 'nenhum')); return bool(fora)


def engole_bom(x): return x['robo'][2] >= .9 and all(x[m][0] >= -2 * x[m][1] for m in ('robo', 'ordem'))


def _bruto(S, m, f, k, de):
    """o que o magia._dano tira com o dado do meio, e o ligado do golem, em fração do PV"""
    _, c, v, _, fm = luta.magia.conj(S, m, k, de); dado = luta.magia.TM.FEITICOS[k]['dado']; n, d = map(int, dado.split('d')); x = _R.randrange; _R.randrange = lambda z: z // 2 - 1      # o dado do meio, para baixo
    try: return min(luta.magia._dano(S, m, f, dado, c, v, fm, False) * TN.NUM['escorre'], TN.NUM['escorre_teto'] * f['pvmax']) / f['pvmax'] - 1e-9
    finally: _R.randrange = x


def longo():
    """NU1c: o feitiço longo na Lendária, do começo à saída, pela mesma porta da luta"""
    ok = []
    def abre(k='raio', alvo='Eu', casa=None, arma=False, longe=4):
        _R.seed(5); S, f, m = do_golem(5, 260, 40, 0, 'malha', quieto=False); f['controla'] = True; q = f['nuc'][0]; q.update(visto=True); m['feiticos'].append(k); m['x'] = f['x'] + luta.frente(f) * longe; q['armado'] = 'sim' if arma else None
        luta.magia.lanca(S, m, k, alvo, f['x'] + casa if casa is not None else None); return S, f, m, q
    def solta(S, f, m): pv = f['pv']; n = len(S['log']); luta.magia.comeco(S, m); return pv - f['pv'], ' '.join(S['log'][n:])
    S, f, m, q = abre(); diz = next(o['preco'] for o in NL._opcoes(S, f)); calado(luta.ordem, S, 'Eu: chamar Engole'); linha = ' '.join(NL._linha(S, f)); armou = q['armado']; d, t = solta(S, f, m); frase = f'raio de Ele, {d} de PV'
    ok.append(bool(armou and d > 0 and frase in diz and frase in linha and 'o engole' in t and 'raio: ' not in t and q['usos'] == TN.USOS[5] - 1 and not q['armado'] and not m['canaliza']))      # armado durante: paga o que a tela disse, e o raio não chega
    S, f, m, q = abre(arma=True); d = f['pvmax'] - f['pv']; ok.append(d > 0 and not m['canaliza'] and q['usos'] == TN.USOS[5] - 1 and solta(S, f, m)[0] == 0)      # armado antes: engole no começo, e não paga de novo
    S, f, m, q = abre(); d, t = solta(S, f, m); ok.append('o engole' not in t and q['usos'] == TN.USOS[5])      # sem armar, o raio sai
    S, f, m, q = abre(); q['armado'] = 'sim'; m['x'] = f['x'] + luta.frente(f) * 12; d, t = solta(S, f, m); ok.append(d == 0 and q['usos'] == TN.USOS[5] and bool(q['armado']))      # saiu do alcance: não há o que engolir, e o uso fica
    for k, casa, pega in (('tremor', 0, True), ('inverno', 1, True), ('tremor', 2, False)):      # o que se joga numa casa: só conta se pegar nele, ou em quem está colado
        S, f, m, q = abre(k, None, casa); longo_ = bool(m['canaliza']); q['armado'] = 'sim'; t = solta(S, f, m)[1]; ok.append(longo_ and ('o engole' in t) == pega == (q['usos'] < TN.USOS[5]))
    confere(all(ok), f'o raio na Lendária: armado enquanto o outro canaliza, o Engole o pega na saída pelo preço que a tela disse; armado antes, no começo e uma vez só; o que ia sair fora do alcance, ou numa casa longe, não se cobra ({ok})')


def contra():
    """NU1d: tudo o que promete algo contra feitiço, com o feitiço de agora, o longo, o cheio e o que se joga numa casa, pela porta da luta (magia.lanca e magia.comeco)"""
    print('NU1d o que promete contra feitiço'); import magia, feras, chefes
    FORMAS = {'agora': ('seta', None, False), 'longo': ('raio', None, False), 'cheio': ('lança-de-fogo', None, True), 'casa': ('bola-de-fogo', 0, True)}
    def monta(alvo, seed=3, bicho=None, cat=4):
        _R.seed(seed); a = mago('Mago', cat, sabe=('seta', 'raio', 'lança-de-fogo', 'bola-de-fogo', 'cura', 'guarda', 'círculo-santo', 'rajada'))
        S = luta.nova([a], bichos.bando(bicho, n=1) if bicho else [P('Ele', cat, alvo)], var=True, quieto=False, inicio='longe'); NL.prepara(S); feras._veste(S); m = luta.por_nome(S, 'Mago'); f = next(x for x in S['L'] if x['lado'] == 'B')
        f['x'] = m['x'] + 4; m.update(mana=99, mana_max=99); f['pvmax'] = f['pv'] = 4000; return S, m, f
    def solta(S, m): return magia.comeco(S, m) if m.get('canaliza') else None
    def lance(S, m, f, forma, meio=None):
        k, casa, cheio = FORMAS[forma] if forma in FORMAS else forma; n = len(S['log']); pv = f['pv']
        magia.lanca(S, m, k, None if casa is not None else f['nome'], f['x'] if casa is not None else None, cheio=cheio); longo_ = bool(m.get('canaliza')); meio and meio(); solta(S, m); return pv - f['pv'], ' '.join(map(str, S['log'][n:])), longo_
    def par(alvo, forma, poe, tira=None, bicho=None):
        """a mesma semente sem e com a proteção, numa em que o feitiço pega: ((dano, log), (dano, log))"""
        for s in range(80):
            S, m, f = monta(alvo, s, bicho); tira and tira(S, f); r = _R.getstate(); a = lance(S, m, f, forma)
            if a[0] <= 0: continue
            S, m, f = monta(alvo, s, bicho); poe(S, f); _R.setstate(r); return a, lance(S, m, f, forma), S, f
        raise AssertionError((alvo, forma, bicho, 'nunca pega'))
    ok = {}; longos = []
    # o Engole e o Papo Cheio: armado ou aberto antes e durante a canalização
    for forma in FORMAS:
        for quem in ('golem-de-barro', 'serpe-do-lodo'):
            for quando in ('antes', 'durante'):
                S, m, f = monta(quem, cat=5); n = f['nuc'][0]; n['visto'] = True; f['controla'] = True
                diz = ''
                def poe():
                    nonlocal diz
                    if quem == 'golem-de-barro': n.update(armado='sim')
                    else: NL._papo(S, f, n, None); diz = NL._papo_diz(S, f, n)
                longo_ = forma != 'agora'
                if quando == 'durante' and not longo_: continue
                quando == 'antes' and poe(); d, t, l = lance(S, m, f, forma, poe if quando == 'durante' else None); longos.append(l == (longo_ and quando == 'durante'))
                pago = f['pvmax'] - f['pv']; ok[f'{quem} {forma} {quando}'] = ('o engole' in t) and d == pago and ': ' + str(d) + ' em Ele' not in t and not m['canaliza'] and (pago > 0) == (quem == 'golem-de-barro' or longo_) and (quem == 'golem-de-barro' or f['nuc_papo']['q'] == 1 and pago == int(f['pvmax'] * NL._papo_custo(S, m, f, FORMAS[forma][0])) and (quando == 'antes' or not longo_ or f'{d} de PV' in diz))
    S, m, f = monta('serpe-do-lodo', cat=5); n = f['nuc'][0]; m['x'] = f['x'] - 12; d, t, l = lance(S, m, f, 'longo', lambda: NL._papo(S, f, n, None)); ok['papo longe'] = 'o engole' not in t
    # a Boca de Lodo: o encanto que sai de peça e a bênção, curtos e longos
    for k, fonte in (('seta', 0), ('raio', 0), ('guarda', None), ('círculo-santo', None)):
        for perto in (True, False):
            S, m, f = monta('serpe-do-lodo'); NL._mostra(f['nuc'][0]); m['x'] = f['x'] - (2 if perto else 9); m['encantos'] = [dict(cat=3, grau=2, item=m['partes']['tronco']['item'], feitico=k, carregado=True, nome='anel', idx=0)]; f['reac'] = f['reacoes']; m['reac'] = m['reacoes']
            if not perto: m['x'] = f['x'] - 6
            n = len(S['log']); magia.lanca(S, m, k, f['nome'] if fonte is not None and perto else None, fonte=fonte); solta(S, m); t = ' '.join(map(str, S['log'][n:]))
            if fonte is None or perto: ok[f"boca {k} {'perto' if perto else 'longe'}"] = ('bebe' in t) == perto
    S, m, f = monta('serpe-do-lodo'); m['x'] = f['x'] - 9; m['encantos'] = [dict(cat=3, grau=2, item=m['partes']['tronco']['item'], feitico='seta', carregado=True, nome='anel', idx=0)]; m.update(var_lance={'seta': [0, False, None]}); ok['encanto longe'] = NL._boca(S, m, 'seta', dict(f, x=f['x'] + 6)) is None and 'o encanto' in str(NL._boca(S, m, 'seta', f))
    S, m, f = monta('serpe-do-lodo'); m['x'] = f['x'] - 9; n = len(S['log']); magia.lanca(S, m, 'círculo-santo'); m['x'] = f['x'] - 1; solta(S, m); ok['boca chegou durante'] = 'bebe a bênção' in ' '.join(map(str, S['log'][n:])) and not (m.get('est') or {}).get('guardado')
    # o que corta o dano: a mesma semente sem e com
    def liga(S, f): NL._mostra(f['nuc'][0]); f['nuc'][0]['usos'] = 0 if f['nuc'][0]['esp'] == 'golem-de-barro' else f['nuc'][0]['usos']
    def apaga(S, f): f['nuc'] = []
    for forma in FORMAS:
        a, b, S, f = par('golem-de-barro', forma, liga, apaga); ok[f'escorre {forma}'] = b[0] < a[0] and 'a magia escorre' in b[1]
        def pedra(S, f): apaga(S, f); NL._poe(f, 'pedra', 9)
        a, b, *_ = par('basilisco', forma, pedra, apaga); ok[f'pedra {forma}'] = b[0] < a[0]
        if forma in ('cheio', 'casa'):
            a, b, S, f = par('dragão-da-serra', forma, liga, apaga); ok[f'sangue quente {forma}'] = b[0] < a[0]; NL._turno(S, f); G.avisa('luta.rodada', S); ok[f'o filete não pega {forma}'] = not any(x[2] == 'fogo' for x in f['filetes'])
        for s in range(80):
            S, m, f = monta('garça-velha', s, cat=5); n = f['nuc'][0]; f['pvmax'] = f['pv'] = 400; d, t, l = lance(S, m, f, forma)
            if d >= 80: break
        n['armado'] = 'sim'; pv = f['pv']; NL._desdiz(S); ok[f'desdiz {forma}'] = f['pv'] - pv == int(d * TN.NUM['desdiz'][5] * min(1, NL._forca(n)) * TN.NUM['desdiz_feitico'][5])
    # o que corta a canalização e o que se ia lançar
    for quem in ('harpia', 'múmia', 'fiandeira'):
        for forma in ('longo', 'cheio', 'casa'):
            S, m, f = monta(quem, cat=5); m['x'] = f['x'] - 2; n = f['nuc'][0]; m['atributos'] = dict(m['atributos'], Vigor=1, Vontade=1)
            def corta(): NL.FAZ[quem](S, f, n, 'Mago')
            d, t, l = lance(S, m, f, forma, corta); ok[f'{quem} corta {forma}'] = d == 0 and not m['canaliza'] and 'PERDE O FEITIÇO' in t
            m['atordoado'] = 0; m['chao'] = False; d, t, l = lance(S, m, f, 'agora'); ok[f'{quem} cala {forma}'] = d == 0 and 'não lança' in t
    # o canteiro e o golem na cura
    for quem in ('bolor', 'golem-de-barro'):
        S, m, f = monta(quem); f['pv'] = pv = 100; NL._mostra(f['nuc'][0]); quem == 'bolor' and NL._area(S, 'canteiro', [m['x']], 2, f, f['nuc'][0]); m['pvmax'] = 4000; m['pv'] = 100
        if quem == 'bolor': magia.lanca(S, m, 'cura', 'Mago'); ok['canteiro cura'] = m['pv'] == 100
        else:      # a mesma cura com o ligado e depois de ele já ter escorrido: o que a essência vazio da peça tira à parte (armas_ess) fica fora da conta
            c = [G.passa('luta.cura', 10000, S, f, m, 'magia', 'cura') for _ in range(2)]; ok['golem cura'] = c[1] > 0 and abs(c[0] / c[1] - TN.NUM['escorre']) < .002
    # as feras
    def nada(S, f): f['fera'] = None
    for forma in FORMAS:
        for bicho, que in (('serpe-do-lodo', 'come-magia'), ('poça-espelho', 'intocável'), ('boi-de-cerro', 'muralha')):
            a, b, S, f = par(None, forma, lambda S, f: None, nada, bicho); ok[f'{que} {forma}'] = b[0] < a[0] if que == 'muralha' else b[0] <= 0 and ('engole o feitiço' if que == 'come-magia' else 'se perde') in b[1]
    for bicho, forma, marca in (('corça', 'longo', 'turno'), ('dragão-da-serra-adulto', 'cheio', 'arde'), ('dragão-da-serra-adulto', 'casa', 'arde'), ('grifo', ('rajada', None, False), 'chão')):
        bom = []
        for s in range(60):
            S, m, f = monta(None, s, bicho); f['ocupa'] = 1; d, t, l = lance(S, m, f, forma)
            if 'PEGA' not in t and d <= 0: continue
            bom.append(not f['atordoado'] and not f['perde_turno'] if marca == 'turno' else not f.get('queimando') and not any(x[2] == 'fogo' for x in f['filetes']) if marca == 'arde' else not f['chao'])
            if len(bom) == 8: break
        ok[f'teima {bicho} {marca}'] = bool(bom) and all(bom)
    for forma in FORMAS:
        for s in range(80):
            S, m, f = monta(None, s, 'garça-velha'); d, t, l = lance(S, m, f, forma)
            if d > 0: break
        S['r'] = 2; G.avisa('luta.fecha_rodada', S); ok[f'a fera desdiz {forma}'] = f['pv'] == 4000
        S, m, f = monta('hidra'); feras._poe(S, m, 'calado', 1, 'preparo'); d, t, l = lance(S, m, f, forma); ok[f'preparo sem voz {forma}'] = d == 0 and 'está sem voz' in t
        if forma != 'agora':
            S, m, f = monta('hidra'); d, t, l = lance(S, m, f, forma, lambda: feras._poe(S, m, 'calado', 1, 'quebra')); ok[f'quebra sem voz corta {forma}'] = d == 0 and not m['canaliza'] and 'PERDE O FEITIÇO' in t
    # os chefes
    def teto(S, f): f['conj'] = {'segura-teto': 3}
    def manco(S, f): f['conj'] = {'trovao-manco': 2}
    a, b, *_ = par('hidra', 'casa', teto); ok['segura-teto na casa'] = b[0] < a[0]
    a, b, *_ = par('hidra', 'longo', manco); ok['trovão no raio longo'] = b[0] < a[0]
    d6 = chefes._D().d
    for forma in FORMAS:
        S, m, f = monta('hidra'); S['cv_mare'] = True; chefes._D().d = lambda n: 1 if n == 6 else d6(n)
        try: d, t, l = lance(S, m, f, forma)
        finally: chefes._D().d = d6
        ok[f'maré {forma}'] = d == 0 and 'se desfaz' in t and not m['canaliza']
    ruim = [k for k, v in ok.items() if not v]; confere(not ruim and all(longos), f"o que a tela promete contra feitiço acontece, nas {len(ok)} contas ({ruim or 'todas'}{'' if all(longos) else '; o longo não canalizou'})")


def sobras():
    """NU1e: a Boca de Lodo (a poção, o que se joga numa casa, o cheio, a tela), o preço do papo com pouco PV, e o calado das feras com a área 2"""
    print('NU1e a Boca de Lodo, o papo sem sangue e o calado'); import magia, feras, agora, types; ok = {}
    def monta(seed=3, dono='serpe-do-lodo'):
        _R.seed(seed); a = mago('Mago', 5, sabe=('seta', 'raio', 'escudo', 'cura', 'guarda', 'bola-de-fogo')); a['controla'] = True; e = P('Eu', 5, dono); e['controla'] = True
        S = luta.nova([e, a], [mago('Ele', 5)], var=True, quieto=False); NL.prepara(S); f, m, x = (luta.por_nome(S, n) for n in ('Eu', 'Mago', 'Ele')); m['x'] = f['x']; x['x'] = f['x'] + luta.frente(f) * 6; m.update(mana=99, mana_max=99); return S, f, m, x
    for n, come in (('cura', True), ('fúria', False), ('mana', False), ('guarda', False)):
        S, f, m, x = monta(); f['carga'] = {f'{n}:3': 1}; f['pv'] = f['pvmax'] // 3; magia.bebe(S, f, f'{n}:3'); ok[f'bebe {n}'] = any('bebe antes' in str(t) for t in S['log']) == come
    ok['o texto diz'] = 'poção de cura, bênção e encanto' in TN.NUCLEOS['serpe-do-lodo']['ligado']
    S, f, m, x = monta(); m.update(var_lance={'bola-de-fogo': [0, False, f['x']]}); ok['encanto em casa'] = 'o encanto' in str(NL._boca(S, m, 'bola-de-fogo', None)); m['var_lance']['bola-de-fogo'][2] = f['x'] + 9; ok['encanto em casa longe'] = NL._boca(S, m, 'bola-de-fogo', None) is None
    n_ = len(S['log']); magia.lanca(S, m, 'escudo', cheio=True); ok['escudo cheio'] = 'bebe a bênção' in str(S['log'][n_:])
    def tela(S, m): m['feiticos'] = ['guarda', 'seta']; f = luta.por_nome(S, 'Eu'); f.update(feiticos=['guarda'], mana=9, mana_max=9); return {q['nome']: {o['ordem'].split(' sempre')[0].split()[1]: 'bebe isto a até 2 casas' in o['preco'] for o in agora.opcoes(S, q) if o['ordem'].startswith('lancar') and o['pode']} for q in (f, m)}
    S, f, m, x = monta(); t = tela(S, m); ok['a tela avisa'] = t['Eu'] == {'guarda': True} and t['Mago'].get('guarda') is True and t['Mago'].get('seta') is False
    S, f, m, x = monta(); f['nuc'][0].update(sabe=[], lig=False); ok['sem saber, não avisa'] = not any(v for q in tela(S, m).values() for v in q.values())
    for cat in (3, 5):
        for pv in (60, 2, 1):
            for segunda in (False, True):
                _R.seed(5); S = luta.nova([P('Eu', cat, 'hidra+serpe-do-lodo' if segunda else 'serpe-do-lodo')], [mago('Ele', 5, sabe=('raio',))], var=True, quieto=False, inicio='longe'); NL.prepara(S); f, m = S['L']; n = f['nuc'][-1]; m['x'] = f['x'] + 3; m.update(mana=99, mana_max=99); q = int(f['pvmax'] * TN.NUM['segunda_voz']) if segunda else 0; segunda and NL.gasta(S, f, f['nuc'][0])
                f['pv'] = pv + q; magia.lanca(S, m, 'raio', 'Eu'); diz = NL._papo_diz(S, f, n, True); NL._papo(S, f, n, None); magia.comeco(S, m); ok[f'papo sem sangue {cat} {pv} {segunda}'] = f['estado'] == 'pe' and f['pv'] == 1 and f', {pv + q - 1} de PV' in diz
    ok['o livro do papo'] = 'nunca derruba' in TN.NUCLEOS['serpe-do-lodo']['ativo']
    era = dict(feras._MODS)
    try:
        for pega in (False, True):
            S, f, m, x = monta(); magia.lanca(S, x, 'raio', 'Eu'); feras._MODS['reacoes'] = types.SimpleNamespace(poe=lambda *a: pega); feras._poe(S, x, 'calado', 1, 'quebra'); ok[f'calado com a área 2 ({pega})'] = bool(x.get('canaliza'))      # quem corta, quando pega, é ela
    finally: feras._MODS.clear(); feras._MODS.update(era)
    ruim = [k for k, v in ok.items() if not v]; confere(not ruim, f'a Boca de Lodo só bebe a poção que cura e a tela avisa a ordem que ela beberia; o papo não derruba e a tela diz o que sai; o calado que não pega não corta o feitiço ({ruim or len(ok)})')


def grade():
    """NU1c na grade: o que vale por construção, em cada casa; o que está escrito; e umas poucas lutas de agora"""
    ruim = []; n = 0
    for cat in (3, 4, 5):
        for cel in GRADE(cat):
            _R.seed(2); S, f, m = do_golem(cat, *cel); q = f['nuc'][0]
            m['encantos'] = [dict(cat=c, grau=2, item=m['partes']['tronco']['item']) for c in (1, cat)]      # a mão, a peça fraca e a da categoria dele
            for k, de in [(k, None) for k in T.FEITICOS] + [(k, i) for k in ('seta', 'espinho', 'lança-de-fogo', 'bola-de-fogo', 'raio') for i in (0, 1)]:
                m['var_lance'] = {k: [de, False, None]}; d = NL._doi(S, m, f, k); c = NL._preco(S, m, f, k, q); n += 1
                if T.FEITICOS[k]['grau'] > TN.NUM['engole_grau'][cat]: continue
                if de is not None: x = _bruto(S, m, f, k, de); ruim += [(cat, cel, k, de, round(d, 3), round(x, 3))] * (not x <= d <= 2.6 * (x + 1 / f['pvmax']))      # e a conta é a da peça: do dano seco ao que ele ainda queima e tira do turno
                q.update(usos=1, armado=None); f['pv'] = f['pvmax']; foi = bool(NL._vai_lancar(S, m, k, f)); pago = f['pvmax'] - f['pv']
                if (c != min(TN.NUM['engole_teto'], (TN.NUM['engole_custa'][cat] + (TN.NUM['engole_longo'] if NL._longo(m, k) else 0)) * d) or not foi or pago != int(f['pvmax'] * c) or c >= d) if d else (foi or c != TN.NUM['engole_minimo'] * T.FEITICOS[k]['grau']): ruim.append((cat, cel, k, round(d, 2), round(c, 2), foi))
    confere(not ruim and n > 5000, f'em cada casa da grade, qualquer feitiço que fira e caiba no limite custa menos do que faria, e quem não tem ordem o engole; o que não fere, nunca ({ruim[:3] or n})')
    L = {c: MF.le(f'engole/{c}') for c in (3, 4, 5)}; X = [x for m in L.values() for x in (m.get('linhas') or {}).values()]; fora = [f'{c}: {k}' for c, m in L.items() for k, x in (m.get('linhas') or {}).items() if not engole_bom(x)]
    faixa = f"de {min(x['robo'][2] for x in X)} vez por luta para cima, e chamá-lo soma de {min(x['ordem'][0] for x in X):+.1f} a {max(x['ordem'][0] for x in X):+.1f}" if X else ''
    confere(all(m.get('carimbo') == CARIMBO() and len(m['linhas']) == len(list(GRADE(c))) for c, m in L.items()) and min(x['n'] for x in X) >= 500 and not fora, f"e na medida longa, nas {len(X)} casas: sem ordem ele engole {faixa}, nunca com prejuízo além de dois erros ({', '.join(fora) or 'nenhuma fora'}; senão: `python3 provas_nucleos.py engole CAT 900 grava`)")
    us = [sum(y for _, y in engole(cat, 12, (dono, d, g, 'malha'), 'robo', 77000)) / 12 for cat in (3, 4, 5) for dono in DONO[cat][:: len(DONO[cat]) - 1] for d in (0, 90) for g in (0, 2)]; confere(min(us) >= .9, f'e nas lutas de agora também: o menor, {min(us):.2f} por luta')


def respostas():
    print('NU2 a resposta'); ok = []
    for e in TN.NUCLEOS:
        _R.seed(9); b = P('Ele', 3); b['equip']['escudo']['contra_nucleo'] = e; S = luta.nova([P('Eu', 3, e)], [b, P('Outro', 3)], var=True, quieto=False); NL.prepara(S); f = luta.por_nome(S, 'Eu'); n = f['nuc'][0]; n0 = len(S.get('log') or [])
        ok.append(NL.gasta(S, f, n) is False and n['usos'] == 0 and luta.por_nome(S, 'Ele')['nuc_contra_foi'] == [e]); n['usos'] = 1; ok.append(NL.gasta(S, f, n) is True)
    confere(all(ok), 'a peça que traz a Resposta nega o ativo de cada um dos 22, uma vez por luta, e só uma')
    cala = {'dragão-da-serra': 'água', 'elemental-do-fogo': 'água', 'bolor': 'fogo', 'fiandeira': 'som', 'serpe-do-lodo': 'elo', 'boi-de-cerro': 'vento'}; x = []
    for e, es in cala.items():
        for com in (0, 1):
            _R.seed(4); b = P('Ele', 3)
            if com: b['equip']['arma']['essencia'] = es; b['equip']['arma']['essencia_de'] = es
            S = luta.nova([P('Eu', 3, e)], [b, P('Outro', 3)], var=True, quieto=True); NL.prepara(S); f = luta.por_nome(S, 'Eu'); q = luta.por_nome(S, 'Ele')
            if com: luta.arma_de(S, q)['ess'] = [[es, 2]]
            q['x'] = f['x'] + luta.frente(f); pv = q['pv']; NL.FAZ[e](S, f, f['nuc'][0], 'Ele'); r = (q['pv'], q['chao'], bool(S.get('nuc_area')), NL._muda(S), bool(f.get('nuc_papo')), f.get('nuc_acende', -1) >= S['r'], bool(q.get('filetes')))
            x.append((e, com, r, pv))
    par = {e: [r for a, c, r, pv in x if a == e] for e in cala}; confere(all(v[0] != v[1] for v in par.values()), f'e a essência contrária, na mão do outro, corta o que ele faz ({", ".join(e for e, v in par.items() if v[0] == v[1]) or "os seis provados"})')


def vozes():
    """o segundo núcleo a falar sai do PV do dono, e a tela o diz antes; e o Engole: até onde vai, o que passa e quanto custa, em cada categoria"""
    print('NU1b a segunda voz, e NU1c o Engole'); ok = []; en = []; so = []; lig = []; cav = []; beb = []
    for cat in (3, 4, 5):
        _R.seed(2); S = luta.nova([P('Eu', cat, 'hidra+serpe')], [mago('Ele', cat)], var=True, quieto=False); NL.prepara(S); f = luta.por_nome(S, 'Eu'); a, b = f['nuc']; a['usos'] = b['usos'] = 9; v = []; preco = lambda: [o['preco'] for o in NL._opcoes(S, f)]; antes = preco()
        for n in (a, a, b, a, b): pv = f['pv']; NL.gasta(S, f, n); v.append(pv - f['pv'])
        q = int(f['pvmax'] * TN.NUM['segunda_voz']); diz = ['é a segunda voz' in x for x in preco()]; f['pv'] = q; sem = NL.nega(S, f, a) is None and 'segunda voz' in str(NL.nega(S, f, b)); f['pv'] = q + 1; ok.append(v == [0, 0, q, 0, q] and q > 0 and diz == [False, True] and all('nesta luta o ligado do outro cala, e chamar o outro custa 20% do PV' in x for x in antes) and sem and NL.nega(S, f, b) is None and any('segunda voz' in str(x) for x in S['log']))
        S = luta.nova([P('Eu', cat, 'golem-de-barro')], [mago('Ele', cat)], var=True, quieto=False); NL.prepara(S); f, m = S['L']; f['nuc'][0]['armado'] = 'sim'; lim = TN.NUM['engole_grau'][cat]; x = []
        for g in range(1, 6):
            k = next(k for k, z in T.FEITICOS.items() if z.get('grau') == g); q = int(f['pvmax'] * NL._preco(S, m, f, k, f['nuc'][0]))
            for pv in (f['pvmax'], q): f['nuc'][0].update(usos=1, armado='sim'); f['pv'] = pv; t = NL._vai_lancar(S, m, k, f); x.append((bool(t), pv - f['pv'], f['nuc'][0]['usos']) == ((True, q, 0) if g <= lim and pv > q else (False, 0, 1)))
        f['nuc'][0].update(usos=1, armado=None, visto=True); f['pv'] = f['pvmax']; S['mostrou'] = {}; tela = lambda: next(o['preco'] for o in NL._opcoes(S, f)); antes = tela(); NL._vai_lancar(S, m, 'seta', f); d = f['pvmax'] - f['pv']; f['nuc'][0].update(usos=1, armado='sim'); f['pv'] = f['pvmax']; diz = f"seta de Ele, {d} de PV"      # a tela: a regra antes de ver; visto, o preço dele
        so.append('de Ele' not in antes and 'do que o feitiço faria a você' in antes and d > 0 and diz in tela() and any(diz in y for y in NL._linha(S, f)))
        en.append((lim, all(x), ((MF.le(f'nucleos/{cat}').get('linhas') or {}).get('golem-de-barro') or {}).get('usos', 0)))
        for quem, outro in (('golem-de-barro', 'verme-do-brejo'), ('verme-do-brejo', 'golem-de-barro')):      # quem fala fica com o ligado, e cala o do outro
            S = luta.nova([P('Eu', cat, f'{quem}+{outro}')], [P('Ele', cat)], var=True, quieto=True); NL.prepara(S); f = luta.por_nome(S, 'Eu'); acesos = lambda: [bool(NL.ligado(S, f, x)) for x in (quem, outro)]; a = acesos(); S2 = copy.deepcopy(S); NL.gasta(S, f, f['nuc'][0]); b = acesos(); NL.gasta(S, f, f['nuc'][1]); c = acesos(); S = S2; f = luta.por_nome(S, 'Eu'); NL._mostra(NL.ligado(S, f, quem)); pv = f['pv']; d = acesos(); NL.gasta(S, f, f['nuc'][1]); lig.append((a, b, c, d) == ([True, True], [True, False], [True, False], [True, False]) and pv - f['pv'] == int(f['pvmax'] * TN.NUM['segunda_voz']))      # o ligado que agiu também é a voz: o ativo do outro paga
        eu = P('Eu', cat, 'serpe+cavaleiro-da-cova'); eu['controla'] = True; S = luta.nova([eu, P('Meu', cat)], [P('Ele', cat)], var=True, quieto=True); NL.prepara(S); f = luta.por_nome(S, 'Eu'); s, c = f['nuc']; antes = preco(); NL.gasta(S, f, s); o = NL._opcoes(S, f)[1]
        cav.append('e o outro não fala' in antes[0] and 'se o outro agir antes, chamado ou pelo ligado, este não segura a queda' in antes[1] and 'segunda voz' not in o['preco'] and not o['pode'] and 'na queda não há sangue' in o['porque'] and 'na queda não há sangue' in str(calado(luta.ordem, S, 'Eu: chamar Até o Fim')) and NL.armado(S, f, 'cavaleiro-da-cova') is None)
        for antes_, frac in itertools.product((False, True), (.15, .4)):      # o golpe pequeno e o grande, com ele em primeiro e em segundo
            S = luta.nova([P('Eu', cat, 'elemental-do-fogo+vampiro')], [P('Ele', cat)], var=True, quieto=True); NL.prepara(S); f, e = S['L']; antes_ and NL.gasta(S, f, f['nuc'][0]); f['pv'] = pv = f['pvmax'] // 2; e['sangra'] = 5; n = f['nuc'][1]; NL._golpeou(S, f, e, f['arma'], int(f['pvmax'] * frac), 'tronco'); beb.append((n['usos'] == TN.USOS[cat] - (0 if antes_ and frac < .2 else 1), f['pv'] > pv or antes_ and frac < .2 and f['pv'] == pv))
    tt = []
    for cat in (3, 4, 5):      # o golem em segunda voz: o número da tela é o total que sai do PV, e o "não há PV" olha o total
        _R.seed(2); S = luta.nova([P('Eu', cat, 'hidra+golem-de-barro')], [mago('Ele', cat)], var=True, quieto=False); NL.prepara(S); f, m = S['L']; h, g = f['nuc']; NL.gasta(S, f, h); g.update(visto=True, armado='sim'); f['pv'] = f['pvmax']; S['mostrou'] = {'Ele': ['seta']}
        diz = NL._precos(S, f, g); foi = bool(NL._vai_lancar(S, m, 'seta', f)); pago = f['pvmax'] - f['pv']; base = int(f['pvmax'] * NL._preco(S, m, f, 'seta', g))
        g.update(usos=1, armado='sim'); f['pv'] = pago; curto = NL._precos(S, f, g); tt.append(foi and pago == base + int(f['pvmax'] * TN.NUM['segunda_voz']) and f"seta de Ele, {pago} de PV com a segunda voz" == diz and '(não há PV para isso)' in curto and not NL._vai_lancar(S, m, 'seta', f) and g['usos'] == 1)
    confere(all(tt), f'com o golem em segunda voz, a tela diz o total que se paga, e avisa quando o PV não chega a ele ({tt})')
    fm = []
    for cat in (3, 4, 5):      # com fome a conta é a mesma, sem o ligado: o que piora é o braço
        for g in (0, 2):
            _R.seed(2); S = luta.nova([P('Eu', cat, 'golem-de-barro', g)], [mago('Ele', cat)], var=True, quieto=False); NL.prepara(S); f, m = S['L']; f['nuc'][0]['armado'] = 'sim'; pr = NL._preco(S, m, f, 'seta', f['nuc'][0]); NL._vai_lancar(S, m, 'seta', f); d = f['pvmax'] - f['pv']; fm.append(d == int(f['pvmax'] * pr) and NL._dano(100, S, f, m, f['arma']) == (100 * (1 + TN.NUM['engole_peso']) if g else None) and NL._feitico(100, S, f, m, 'seta', None) == (90 if g else None) and any('pesa no braço de Eu' in x for x in S['log']) == bool(g))
    confere(all(fm), 'engolir custa o que a conta diz, com e sem fome; com fome, a luta diz que pesou, e o golpe e o feitiço de quem engoliu saem um décimo mais fracos no dano')
    dz = []
    for cat in (3, 4, 5):
        for fam in ('espada', 'arco'):
            _R.seed(6); S = luta.nova([P('Eu', cat, 'garça-velha')], [P('Ele', cat, fam=fam)], var=True, quieto=True); NL.prepara(S); f, q = S['L']; d = f['pvmax'] // 2; f['pv'] -= d; NL._golpeou(S, q, f, q['arma'], d, 'tronco'); f['nuc'][0]['armado'] = 'sim'; pv = f['pv']; NL._desdiz(S); dz.append(f['pv'] - pv == int(d * TN.NUM['desdiz'][cat] * min(1, NL._forca(f['nuc'][0])) * (TN.NUM['desdiz_tiro'][cat] if fam == 'arco' else 1)))
    confere(all(dz) and TN.NUM['desdiz_tiro'][3] < 1, 'o Desdiz devolve do golpe de perto a parte inteira; do tiro, na Épica, um décimo a menos')
    fx = []; ar = []
    for cat in (3, 4):
        for duro in (0, 99):      # quem aguenta tudo e quem não aguenta nada
            _R.seed(6); S = luta.nova([P('Eu', cat, 'múmia')], [mago('Ele', cat)], var=True, quieto=True); NL.prepara(S); f, q = S['L']; q['x'] = f['x'] + luta.frente(f); q['calejo_m']['cabeca'] = duro; NL._faixa(S, f, f['nuc'][0], 'Ele'); fx.append(bool(NL._st(q, 'preso') and NL._st(q, 'calado')))
        _R.seed(6); S = luta.nova([P('Eu', cat, 'garça-velha')], [mago('Ele', cat)], var=True, quieto=True); NL.prepara(S); f, q = S['L']; d = f['pvmax'] // 2; f['pv'] -= d; f['feridas'].append(['tronco', False]); f['sangra'] = [d // 5, 5]; NL._anota(S, q, f, d, feit=True); f['nuc'][0]['armado'] = 'sim'; NL._desdiz(S); ar.append((len(f['feridas']), bool(f['sangra'])))
    confere(fx == [True, False, True, True] and ar == [(0, True), (0, False)], f'a Faixa, na Épica, se aguenta na resistência, e da Única para cima não; e o Desdiz do feitiço tira a ferida, mas na Épica o fogo dela continua a arder ({fx} {ar})')
    um = []
    for x in itertools.permutations(NL.CALAM, 2):
        S = luta.nova([P('Eu', 5, '+'.join(x))], [mago('Ele', 5)], var=True, quieto=True); NL.prepara(S); f = luta.por_nome(S, 'Eu'); a, b = f['nuc']; t = [o['preco'] for o in NL._opcoes(S, f)]; NL.gasta(S, f, a); um.append(not NL.ligado(S, f, x[0]) and not NL.ligado(S, f, x[1]) and all('a única vez dos dois' in y for y in t) and 'uma voz só' in str(NL.nega(S, f, b)) and 'uma voz só' in str(NL.nega(S, f, a)))
    confere(all(um), 'os três que calam feitiço são uma voz só: no mesmo corpo, nenhum tem o ligado e falam uma vez por luta, um ou o outro, e a tela o diz antes')
    confere(all(ok), 'com dois no corpo, o primeiro a falar é de graça e o outro custa o PV que a tela diz, cada vez, e sem esse PV não fala')
    confere(all(lig), 'dois no corpo: o primeiro que age, chamado ou pelo ligado, é a voz: fica com tudo; o ligado do outro cala, e o ativo dele se paga')
    confere(all(cav), 'o cavaleiro da cova em segundo não fala: a tela o diz antes de o outro falar e depois, e a ordem recusa')
    confere(all(a and b for a, b in beb), 'o vampiro em segundo só bebe o que passa do preço da segunda voz, e guarda o uso; em primeiro, bebe do golpe pequeno também')
    at = [(MF.le(f'nucleos/{c}').get('linhas') or {}).get('golem-de-barro') or {} for c in (3, 4, 5)]
    confere(all(so), 'a tela diz a regra do preço do Engole antes, e o PV que custa cada feitiço já visto, ao armar e depois de armado')
    confere(all(x.get('ativo', 0) > 2 * x.get('erro_ativo', 1) for x in at), f"e na medida longa o Engole sozinho, tirado o ligado, soma {', '.join(str(x.get('ativo')) for x in at)}")
    confere([x[0] for x in en] == sorted({x[0] for x in en}) and all(x[1] for x in en) and all(x[2] >= .9 for x in en), f'o Engole pega até o grau {", ".join(str(x[0]) for x in en)}, custa o que a conta diz, e deixa passar o maior e o que o dono não tem PV para pagar; na medida longa acontece {", ".join(str(x[2]) for x in en)} vez por luta')


def arremate():
    """o que os juízes deixaram: o erguido sem o que o núcleo dele deixou por fazer, o robô contra quem luta de longe, e o livro com as frases da tabela"""
    print('o erguido, o robô e o livro'); ok = []
    for e, resto in (('hidra', dict(nuc_extra=2)), ('serpe-do-lodo', dict(nuc_papo=dict(ate=99, q=4)))):
        _R.seed(6); S = luta.nova([P('Eu', 4, 'necromante'), P('Meu', 4)], [P('Ele', 4, e), mago('Outro', 4)], var=True, quieto=True); NL.prepara(S); f, q = luta.por_nome(S, 'Eu'), luta.por_nome(S, 'Ele'); w = q['arma']; alc = w['alcance']
        q.update(estado='morto', pv=0, nuc_cresce=99, **copy.deepcopy(resto)); w.update(alcance=alc + 1, nuc_alc=1); NL._de_pe(S, f, f['nuc'][0], 'Ele'); x = luta.por_nome(S, 'Ele, de pé')
        ok.append([k for k in x if k.startswith('nuc')] == ['nuc_de_pe'] and x['arma']['alcance'] == alc); NL._vai_lancar(S, luta.por_nome(S, 'Outro'), 'seta', x); luta.corre(S); ok.append(bool(S['fim']))
    confere(all(ok), 'o erguido não leva nada do núcleo que era dele (a ferida por brotar, o papo aberto, o Cresce), e a luta chega ao fim')
    br = []
    for cat, fam in ((3, 'espada'), (3, 'arco'), (4, 'arco'), (5, 'arco')):
        _R.seed(6); S = luta.nova([P('Eu', cat, 'hidra')], [P('Ele', cat, fam=fam)], var=True, quieto=True); NL.prepara(S); f, q = S['L']; f['feridas'].append(['tronco', True]); NL._brota(S, q, f, q['arma']); br.append((f['nuc_extra'], f['feridas'][-1][1]))
    confere(br == [(2, False), (0, False), (2, False), (2, False)], 'na Épica a ferida de tiro não fica grave, mas não brota golpe; a de perto, e a de tiro da Única para cima, brotam dois')
    r = []
    for e in ('serpe', 'dragão-da-serra'):
        for b in ([mago('Ele', 4)], [P('Ele', 4, fam='arco')], [mago('Ele', 4), P('Outro', 4)]):
            _R.seed(7); S = luta.nova([P('Eu', 4, e)], b, var=True, quieto=True); NL.prepara(S); f = luta.por_nome(S, 'Eu')
            for i, o in enumerate(x for x in S['L'] if x is not f): o['x'] = f['x'] + luta.frente(f) * (i + 1)
            r.append(bool(NL.QUANDO[e](S, f, f['nuc'][0])))
    confere(r == [False, False, True] * 2, 'sem ordem, contra quem lança ou atira, o Bafo e o Sopro só saem pegando dois ou mais')
    livro = open(os.path.join(AQUI, 'projeto/etapa_variedade/regras/03_nucleos.md'), encoding='utf-8').read(); fora = [f'{e}: {c}' for e, d in TN.NUCLEOS.items() for c in ('sinal', 'ligado', 'ativo', 'resposta', 'ferr', 'quer', 'cobra', 'toma', 'quem', 'dado', 'paga', 'devolve') if d[c] not in livro]
    confere(not fora, f'cada frase de NUCLEOS está no livro das regras ({", ".join(fora) or "todas"})')
    E, pid = mundo(); p = E['gente'][pid]; a, b = (nasce(E, pid, k, tipo='arma') for k in ('serpe', 'hidra')); [E['itens']['itens'][i].update(uso=u) for i, u in ((a, 'arma'), (b, 'armadura'))]; NM.virada(E); antes = NM.ver(E, pid)
    p.setdefault('marca', {})['nucleos'] = [a]; t = NM.ver(E, pid).split('\n')
    confere('calada' not in antes and [('calada: você escolheu outras' in x) for x in t if x.startswith((a + ' ', b + ' '))] == [x.startswith(b + ' ') for x in t if x.startswith((a + ' ', b + ' '))] and 'calada' in NM.ver(E, pid, b) and 'calada' not in NM.ver(E, pid, a), 'a peça vestida que a escolha calou diz que está calada, na lista e no `ver`')
    del p['marca']['nucleos']; q = [nasce(E, pid, k, tipo='arma') for k in ('serpe', 'basilisco')]; [E['itens']['itens'][i].update(uso=u) for i, u in zip(q, ('elmo', 'botas'))]; NM.virada(E); ac = [x['id'] for x in NM._N().acordados(E, pid)]; t = [x for x in NM.ver(E, pid).split('\n') if x.split(' ')[0] in (a, b, *q)]
    confere(len(t) == 4 and len(ac) == 2 and all(('não acorda' in x) == (x.split(' ')[0] not in ac) and ('não acorda' in NM.ver(E, pid, x.split(' ')[0])) == (x.split(' ')[0] not in ac) for x in t) and any('só duas por corpo' in x for x in t), 'sem escolha, a peça vestida além das duas diz que não acorda, na lista e no `ver`')
    N = NM._N(); diz = lambda i: (next(x for x in NM.ver(E, pid).split('\n') if x.startswith(i + ' ')), NM.ver(E, pid, i))
    fora = next(i for i in (a, q[0]) if i not in ac)      # as duas serpes: a segunda é do mesmo bicho
    ok = [all('já há uma deste bicho acordada' in t and 'só duas' not in t for t in diz(fora))]
    v = N.vontade(E, a); v['grau'] = 4; N._o(E)[f'peca/{a}'] = dict(N._peca(E, a), vontade=v); ac = [x['id'] for x in N.acordados(E, pid)]      # a calada larga a vaga
    ok += [N.grau(E, a) == 4, a not in ac and len(ac) == 2, all('não acorda em você: três agrados' in t for t in diz(a)) and 'está calado' not in diz(a)[0]]
    bl = E['relogio']['bloco']
    nao = str(calado(NM.acorda, E, pid, a))
    ok.append('está calada: três agrados' in nao and E['relogio']['bloco'] == bl)
    confere(all(ok), f'a peça do mesmo bicho de uma acordada diz esse motivo; a calada não ocupa vaga, e a tela diz que está calada ({ok})')


def tela():
    """cada um dos 22, pela mesma tela que o jogador lê: a ordem que aparece é copiada à letra (e em minúsculas), a luta a aceita, e quem a deu a cumpre"""
    print('NU2b a ordem da tela'); import agora; ruim = []; feito = []
    for e in TN.NUCLEOS:
        for perto in (True, False):
            _R.seed(3); a = P('Eu', 3, e); a['controla'] = True; S = luta.nova([a], [P('Ele', 3), P('Outro', 3)], var=True, quieto=False); NL.prepara(S); f = luta.por_nome(S, 'Eu'); q = luta.por_nome(S, 'Ele'); q['x'] = f['x'] + luta.frente(f) * (1 if perto else 9); luta.por_nome(S, 'Outro')['x'] = f['x'] + luta.frente(f) * 9
            if perto and e == 'necromante': luta.por_nome(S, 'Outro').update(estado='morto', pv=0)
            if perto: f.setdefault('nuc_bateu', {})['Ele'] = S['r']
            cru = next(o for o in G.junta('luta.opcoes', S, f) if o['k'] == 'nucleo:' + e); o = next(o for o in agora.opcoes(S, f) if o['k'] == 'nucleo:' + e)
            if cru['pode'] != o['pode'] or perto and not o['pode']: ruim.append((e, perto, cru['ordem'], o['porque'])); continue
            if not o['pode']: continue
            for od in (o['ordem'], o['ordem'].lower()):
                S2 = copy.deepcopy(S)
                if str(calado(luta.ordem, S2, f'Eu: {od}')).startswith('SAIU'): ruim.append((e, od))
            if perto and '`' + o['ordem'] + '`' not in '\n'.join(agora.linhas(S)): ruim.append((e, 'não está na tela'))
            if perto and e not in NL.ARMADOS: u = luta.por_nome(S2, 'Eu')['nuc'][0]; calado(luta.rodada, S2); u = next(n for x in S2['L'] if x['nome'] == 'Eu' for n in x['nuc']); feito.append(e) if u['visto'] or u['usos'] == 0 else ruim.append((e, 'mandado, e não fez'))
    confere(not ruim and len(feito) == len(TN.NUCLEOS) - len(NL.ARMADOS), f'os 22 ativos: a ordem escrita na tela é a que a luta aceita, com o alvo pelo nome, e o que se manda acontece ({ruim[:4] or "todos"})')


# ---------- o mundo de prova
def mundo(s=7, marco=True):
    E = calado(gera.mundo, s)[0]
    if marco: calado(etapa_variedade.entra, E, frentes=('nucleos',))
    pid = sorted(k for k, p in E['gente'].items() if p.get('rival') and p['estado'] == 'vivo' and not p.get('tradicao') and p['nivel'] >= 20)[0]; p = E['gente'][pid]; p['jogador'] = True; p.pop('rival', None)
    p.setdefault('maestria', {})['forja'] = 6; return E, pid


class Vivo:
    """os itens de agora: o motor troca o dicionário a cada evento"""
    def __init__(s, E): s.E = E
    def __getitem__(s, i): return s.E['itens']['itens'][i]
    def __contains__(s, i): return i in s.E['itens']['itens']
    def values(s): return s.E['itens']['itens'].values()


def nasce(E, dono, k, cat=3, tipo='nucleo', **kw):
    n = f"i{E['itens']['seq'] + 1:04d}"; it = itens.item(tipo, cat, f'{tipo} de prova', dono=dono, **(dict(de=k) if tipo == 'nucleo' else dict(familia='espada') if tipo == 'arma' else dict(oficio=kw.get('oficio') or 'forja') if tipo == 'ferramenta' else {}))
    if tipo != 'nucleo': it.update(nucleo_de=k, nucleo_cat=cat)
    it.update(kw); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='prova'); return n


def corpos():
    print('NU3 um núcleo por corpo'); E, pid = mundo(); lid = next(k for k, l in E['lugares'].items() if l['tipo'] == 'ermo'); TC = bichos._tc(); ruim = []
    def motor(k, como, cat):
        """o que o motor dá sozinho, pela mesma função que cada jeito de fechar chama"""
        if como in ('caça', 'masmorra'): return cat >= 3 if k in TC.CHEFES and k not in TC.ESPECIES else int(bichos.despojo(k, random.Random(1), cat=cat)[1] is not None)
        return int(como == 'dragão' or como == 'rival dado')
    for como in ('caça', 'masmorra', 'estrada', 'guarda', 'toca', 'dragão', 'rival', 'rival dado'):
        for k, cat in [('serpe', 3), ('hidra', 4), ('vampiro', 3), ('dragão-da-serra-adulto', 3), ('verme-do-brejo-velho', 4)] + ([('necromante', 3)] if como != 'caça' else []):
            if como == 'dragão' and not k.startswith(('dragão', 'verme')) or k.startswith(('dragão', 'verme')) and como in ('caça', 'masmorra', 'toca', 'guarda'): continue
            c = dict(especie=k, cat=cat, nome='o bicho', **({'dado': True} if como == 'rival dado' else {})); m = sum(1 for x in bichos.despojo_mais(E, [c], [pid], lid, como.split()[0]) if x[:2] == ['item', 'nasce']) + motor(k, como, cat)
            if m != 1: ruim.append((como, k, m))
        for k in ('lobo', 'urso'):
            if sum(1 for x in bichos.despojo_mais(E, [dict(especie=k, cat=1, nome='x')], [pid], lid, como.split()[0]) if x[:2] == ['item', 'nasce']): ruim.append((como, k))
    for como in ('caça', 'masmorra'):                        # e toda espécie de Épica para cima, contada com o retorno do próprio bichos.despojo
        for k in sorted({*bichos.TB.ESPECIES, *TC.ESPECIES, *__import__('tabelas_feras').ESPECIES}):
            e = estado.especie(k)
            if e['cat'] < 3 or not N.especie_de(k): continue
            m = sum(1 for x in bichos.despojo_mais(E, [dict(especie=k, cat=e['cat'], nome='o bicho')], [pid], lid, como) if x[:2] == ['item', 'nasce']) + motor(k, como, e['cat']); quer = 1 if e.get('nucleo') or e.get('chefe') else int(N.vem(E, lid, k, 0))
            if m != quer: ruim.append((como, k, m, quer))
    confere(not ruim, f'do que sempre tem, um certo em cada jeito, contado com o do motor; do bicho comum, nenhum {ruim or ""}')
    q = [N.vem(E, l, 'basilisco', i) for l in list(E['lugares'])[:40] for i in range(20)]; confere(.27 < sum(q) / len(q) < .40, f'do que só tem de vez, {sum(q)} em {len(q)} (um em três), e perguntar de novo não muda: {q == [N.vem(E, l, "basilisco", i) for l in list(E["lugares"])[:40] for i in range(20)]}')
    ef = bichos.despojo_mais(E, [dict(especie='serpe', cat=3, nome='a serpe')], [], lid, 'estrada'); it = ef[0][2]; confere(it['solto'] and it['onde'] == lid and it['dono'] is None, 'sem ninguém no campo, ele fica no chão, solto')
    fecha_de_verdade()
    E0, p0 = mundo(marco=False); confere(bichos.despojo_mais(E0, [dict(especie='serpe', cat=3, nome='a')], [p0], lid, 'estrada') == [], 'no mundo sem o marco, nada')


def fecha_de_verdade():
    """a caça e a masmorra pelas funções do jogo, do encontro ao fim: o corpo comum, o chefe da sala e o que o motor sabe dar. Conta-se o que ficou no Livro"""
    import caca, masmorra, provas_caca as PC
    r = {}; TC = bichos._tc(); conta = lambda E: sum(i['tipo'] == 'nucleo' for i in E['itens']['itens'].values())
    def pronto(E, pid): PC.cacador(E, pid, nivel=320, cat=5, kit='espada', mao=8); p = E['gente'][pid]; p['atributos'] = {k: 220 for k in p['atributos']}; p['pv'] = estado.pv_max(p)
    for esp in ('vampiro', 'serpe', 'basilisco'):
        E, pid = mundo(); E['mundo']['oculto'].pop('nucleos/certo', None); lid = caca.ermos(E, E['gente'][pid]['lugar'])[0]; E['lugares'][lid]['bichos'][esp] = 2; E['lugares'][lid].setdefault('teto', {})[esp] = 2; pronto(E, pid); calado(caca.sair, E, pid, lid, None, 4)
        caca._marca(E, pid, dict(caca.saida(E['gente'][pid]), fase='encontro', encontro=dict(especie=esp, n=1, viu='caçador', margem=20, escuro=False, investe=False, persegue=False)), 'prova'); n0 = conta(E); calado(caca.atacar, E, pid)
        for _ in range(40):
            s = caca.saida(E['gente'][pid])
            if not s or s['fase'] != 'luta': break
            calado(caca.luta_roda, E, pid, [])
        r['caça', esp] = (2 - E['lugares'][lid]['bichos'].get(esp, 0), conta(E) - n0, int(N.vem(E, lid, esp, 0)) if esp == 'basilisco' else 1)
    for esp, chefe in (('vampiro', None), ('serpe', None), ('esqueleto', 'vampiro'), ('esqueleto', 'necromante')):
        E, pid = mundo(); mid = next(k for k, l in sorted(E['lugares'].items()) if l['tipo'] == 'masmorra'); lid = next(l for l in E['lugares'] if E['lugares'][l].get('pop') and mid in str(masmorra.masmorras(E, l))); E['gente'][pid]['lugar'] = lid; pronto(E, pid); calado(masmorra.descer, E, pid, mid)
        d = json.loads(json.dumps(estado.descida(E, pid))); sid = d['sala']; l = E['lugares'][sid]; l['bichos'] = {esp: 1}; l['chefe'] = dict(qual=chefe, vivo=True) if chefe else None; n0 = conta(E)
        masmorra._marca(E, pid, dict(d, fase='encontro', encontro=dict(sala=sid, onde=sid, n={esp: 1}, chefe=chefe, dragao=None, viu='grupo', inicio='perto', surpresa=None)), 'prova'); x = calado(masmorra.atacar, E, pid)
        for _ in range(40):
            d = estado.descida(E, pid)
            if not d or d['fase'] != 'luta': break
            x = calado(masmorra.luta_roda, E, pid, [])
        l = E['lugares'][sid]; r['masmorra', 'o chefe ' + chefe if chefe else esp] = (int(not (l['chefe'] or {}).get('vivo')) if chefe else 1 - (l.get('bichos') or {}).get(esp, 0), conta(E) - n0, 1)
    confere(all(v[0] == 1 and v[1] == v[2] for v in r.values()), 'fechadas de verdade: ' + ', '.join(f"{a}/{b} {v[1]} de {v[2]}{'' if v[0] == 1 else ' (NÃO MORREU)'}" for (a, b), v in r.items()))


def fome():
    print('NU4 a vontade'); E, pid = mundo(); p = E['gente'][pid]; i = nasce(E, pid, 'serpe', tipo='arma'); NM.virada(E); I = Vivo(E)
    confere([N.prazo(E, i, dict(grau=0, h=h)) for h in ('desperto', 'dormindo', 'em fúria', 'dado')] == [28, 56, 14, None] and N.prazo(E, i, dict(h='desperto', acordo=1)) == 56, 'o prazo da Épica: 28 dias, 56 dormindo ou de acordo, 14 em fúria, nenhum no dado')
    dias = {}
    for _ in range(130):
        E['relogio']['dia'] += 1; v0 = N.vontade(E, i); NM.virada(E); v = N.vontade(E, i)
        if v['grau'] != v0['grau'] or v.get('toma') != v0.get('toma'): dias[E['relogio']['dia']] = (v['grau'], v.get('toma', 0))
    d = list(dias.items()); confere([x[1] for x in d] == [(1, 0), (2, 0), (3, 0), (2, 1), (3, 1), (4, 2)] and d[3][0] == d[2][0] + 1, f'sozinha: inquieta, com fome, à beira, toma na noite seguinte, à beira, toma, e cala ({[x[0] for x in d]})')
    F = (E['mundo']['oculto'].get('despertar/feitos') or {}); confere(sum(1 for k in F if k.startswith('toma/' + i)) == 2, 'e cada toma conta uma vez no contador')
    v = N.vontade(E, i); [N.atende_v(E, i, v) or E['relogio'].__setitem__('dia', E['relogio']['dia'] + 1) for _ in range(3)]; confere(v['grau'] == 1, 'três agrados a acordam, inquieta')
    v.update(grau=0); a = []
    for _ in range(6): E['relogio']['dia'] += 3; N.atende_v(E, i, v); a.append(v['acordo'])
    confere(a == [0, 0, 1, 1, 1, 2], f'o acordo com três agrados, o segundo com seis ({a})')
    v = N.vontade(E, i); E['mundo']['oculto']['peca/' + i]['vontade'] = dict(v, grau=0, dono='outro'); NM.virada(E); confere(N.grau(E, i) == 3, 'tomada de outra mão, nasce à beira')
    mudo = []
    for g in (1, 2, 3):
        E2, p2 = mundo(); j = nasce(E2, p2, 'hidra', tipo='arma'); E2['mundo']['oculto']['peca/' + j] = dict(vontade=dict(grau=g - 1, dia=E2['relogio']['dia'] - 99, agrado=0, acordo=0, dono=p2, h='desperto')) if g < 3 else dict(vontade=dict(grau=0, dia=E2['relogio']['dia'], agrado=0, acordo=0, dono='outro', h='desperto')); NM.virada(E2); t = ' '.join(NM.mesa(E2)); mudo.append((g, N.grau(E2, j), N.quer_diz('hidra')[:20] in t, N.sabe(E2['gente'][p2], 'hidra', 'quer')))
    confere(all(a == b and c == d for a, b, c, d in mudo) and any(c for *_, c, d in mudo), f'o que ela quer só vai à mesa com a página escrita no caderno, em qualquer grau {[x for x in mudo if x[2] != x[3]] or ""}')
    q = nasce(E, pid, 'grifo', tipo='arma', nucleo_humor='dado'); NM.virada(E)
    for _ in range(60): E['relogio']['dia'] += 1; NM.virada(E)
    confere(N.grau(E, q) == 0, 'o dado não cobra dia nenhum'); calado(NM.quebrou, E, q); confere(N._peca(E, q).get('mudo') and not N.com_vontade(E, I[q]), 'e, quebrada a promessa, apaga')
    ruim = []
    for e in TN.NUCLEOS:                                     # o toma de cada um, com o save conferido
        j = nasce(E, pid, e, tipo='arma'); E['mundo']['oculto']['peca/' + j] = dict(vontade=dict(grau=3, dia=E['relogio']['dia'], agrado=0, acordo=0, dono=pid, h='desperto', avisa=E['relogio']['dia'] - 1)); NM.virada(E); r = E['mundo']['oculto'].get('nucleos/recado') or [0, '']
        if 'se serviu' not in r[1] or [x for x in estado.valida(E) if 'maestria' not in x]: ruim.append((e, r[1][:60], estado.valida(E)[:1]))
        if j in I: estado.aplica(E, 'mestre', [['item', j, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + j, None)
    confere(not ruim, f'cada um dos 22 toma, e o save vale {ruim[:2] or ""}')


def na_mao():
    """o que os núcleos somam e cobram fora da luta, pelo caminho do jogo: a cura recusada, o bloco da noite, a encomenda jurada; e o que é da cena sai dito na tela"""
    import ato, magia_mundo as MM; E, pid = mundo(); I = Vivo(E); p = E['gente'][pid]; lid = p['lugar']; fome = lambda i, g: E['mundo']['oculto'].setdefault('peca/' + i, {}).update(vontade=dict(grau=g, dia=E['relogio']['dia'], agrado=0, acordo=0, dono=pid, h='desperto'))
    q = sorted(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid and not x.get('jogador'))[0]; Q = E['gente'][q]; Q.update(lugar=lid, papel='curandeiro'); Q.setdefault('maestria', {}).update(cura=8); Q.setdefault('carga', {})['remédio'] = 9; p.update(moedas=9000)
    estado.aplica(E, 'mestre', [['ferida', pid, 'abre', 'braços', False]], texto='prova'); r = {}
    for e in ('necromante', 'bolor'):
        i = nasce(E, pid, e, tipo='arma')
        for g in (0, 2): fome(i, g); r[e, g] = (N.nao_cura(E, q, pid, 'fé') is not None, N.nao_cura(E, q, pid, 'ofício') is not None); r['tratar', e, g] = str(calado(MM.tratar, copy.deepcopy(E), q, pid, 'sim'))
        estado.aplica(E, 'mestre', [['item', i, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + i, None)
    confere(r['necromante', 0] == r['bolor', 0] == (False, False) and r['necromante', 2] == (True, False) and r['bolor', 2] == (False, True) and 'não recebe' in r['tratar', 'bolor', 2] and 'não recebe' not in r['tratar', 'bolor', 0], 'com fome, o necromante recusa a mão da fé e o bolor faz o curandeiro fechar a porta; quietos, não')
    i, j = nasce(E, pid, 'golem-de-barro', tipo='arma'), nasce(E, pid, 'fiandeira', tipo='arma'); I[i]['uso'] = 'arma'; I[j]['uso'] = 'arma2'; X = copy.deepcopy(E); X['relogio']['bloco'] = 1; a = {x['id'] for x in N.acordados(X, pid)}; calado(NM.acorda, X, pid, i); b = [x['id'] for x in N.acordados(X, pid)]; X['itens']['itens'][i]['uso'] = None
    confere(a == {i, j} and b == [i] and [x['id'] for x in N.acordados(X, pid)] == [j], 'acordar uma só cala a outra que você veste; sem vestir nenhuma das escolhidas, volta a valer o que está no corpo')
    for x in (i, j): estado.aplica(E, 'mestre', [['item', x, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + x, None)
    i = nasce(E, pid, 'vampiro', tipo='ferramenta'); fome(i, 0); s = []
    for g, b, uso in ((0, 5, ('bancada', 'forja')), (0, 0, ('bancada', 'forja')), (0, 5, None), (2, 5, ('bancada', 'forja')), (0, 2, ('bancada', 'forja'))):
        X = copy.deepcopy(E); X['mundo']['oculto']['peca/' + i]['vontade']['grau'] = g; X['relogio']['bloco'] = b; X['gente'][pid]['corpo'].update(sono=1, fome=0, cansaco=0); X['gente'][pid]['pv'] = estado.pv_max(p); calado(ato.passa, X, pid, 1, 'trabalhar', esforco='leve', uso=uso); s.append(X['gente'][pid]['corpo']['sono'] - 1)
    confere(s == [0, 0, 1, 1, 1], f'o vampiro na ferramenta: o bloco da noite na bancada não dá sono; de dia, à toa ou com fome, dá {s}')
    i = nasce(E, pid, 'cavaleiro-da-cova', tipo='ferramenta'); fome(i, 0); h = E['relogio']['dia']; enc = lambda **k: estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.encomendas', 'poe', dict(L=[dict(dict(id='h1', mod='nome', de=q, lugar=lid, prata=9, fase='aberta', ate=h + 20), **k)])]], texto='prova'); L = lambda: E['gente'][pid]['marca']['encomendas']['L'][0]
    enc(); NM.virada(E); a = L()['ate'] - h; NM.virada(E); b = L()['ate'] - h; m0 = len(Q.get('memoria') or []); enc(jurada=True, fase='sem', falhou=True, depois=h + 9); NM.virada(E); NM.virada(E); m1 = len(E['gente'][q].get('memoria') or []); confere((a, b, m1 - m0) == (30, 30, 1), f'a encomenda jurada ganha metade a mais de prazo, uma vez (20 dias viram {a}), e falhar pesa outra vez em quem pediu ({m1 - m0})')
    ruim = []
    for e in TN.NUCLEOS:                                     # o que não tem conta nem comando diz de quem é
        for fer in (False, True):
            j = nasce(E, pid, e, tipo='ferramenta' if fer else 'arma'); fome(j, 0); estado.aplica(E, 'mestre', [x for x in N.aprende_ef(E, pid, e, '', 'ligado')], texto='prova') if not N.sabe(E['gente'][pid], e, 'ligado') else None; t = calado(NM.ver, E, pid, j); u = str(calado(NM.usa, copy.deepcopy(E), pid, j)); cena = e in (TN.CENA_FERR if fer else TN.CENA_LIGADO)
            if (TN.DA_CENA in t.split('na bancada:' if fer else 'faz:')[1].split('\n')[0]) != cena or (TN.DA_CENA in u) != cena or cena and 'acontece (' in u: ruim.append((e, fer))
            estado.aplica(E, 'mestre', [['item', j, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + j, None)
    confere(not ruim, f'os {len(TN.CENA_FERR)} poderes de ferramenta e os {len(TN.CENA_LIGADO)} ligados que são da cena dizem na tela que o Mestre julga, e só eles {ruim or ""}')


def livro_da_fome():
    """o que o livro promete da fome é o que a medida longa diz, com folga nas bordas: quem bate mais, quem perde em cada categoria e quem fica abaixo de não ter núcleo"""
    t = open(os.path.join(AQUI, 'projeto/etapa_variedade/regras/03_nucleos.md'), encoding='utf-8').read(); L = {c: MF.le(f'nucleos/{c}').get('linhas') or {} for c in (3, 4, 5)}; ruim = []
    lista = lambda que: {e.strip() for e in t.split(f'- **{que}:** ')[1].split('.')[0].split(',')}; dif_ = lambda c, e: L[c][e]['fome'] - L[c][e]['favor']
    perde = {c: lista(f'Perde com a fome, na {n}') for c, n in ((3, 'Épica'), (4, 'Única'), (5, 'Lendária'))}; mais = lista('Bate mais com fome'); zero = lista('Com fome, na Épica, pior do que núcleo nenhum')
    for e in TN.NUCLEOS:
        d = {c: dif_(c, e) for c in L}; ruim += [(e, c, round(d[c], 1)) for c in L if not (d[c] < -1.5 if e in perde[c] else d[c] > -4)]
        if e in mais and not (min(d.values()) > -.5 and sum(d.values()) / 3 > .5): ruim.append((e, 'bate mais', d))
        if not (L[3][e]['fome'] < 1 if e in zero else L[3][e]['fome'] > -1): ruim.append((e, 'pior que nenhum', L[3][e]['fome']))
    confere(not ruim and not (mais | zero | set().union(*perde.values())) - set(TN.NUCLEOS), f'o que o livro diz da fome na luta é o que a medida longa mediu: {len(mais)} batem mais, e os que perdem estão ditos em cada categoria ({ruim or "todos"})')


def cresce():
    """nenhum número de NUM piora de uma categoria para a outra. O sentido de cada um: o que é preço ou conta contra quem usa cresce ao contrário"""
    NUM = dict(TN.NUM, sopro={c: v * TN.FORCA[c] for c, v in TN.NUM['sopro'].items()})      # o sopro se lê já com a força da categoria, que o multiplica na luta
    ruim = [k for k, v in NUM.items() if isinstance(v, dict) and (lambda x: x != sorted(x, reverse=k in TN.MENOR_E_MELHOR))([v[c] for c in sorted(v)])]; sem = [k for k in TN.MENOR_E_MELHOR if k not in TN.NUM]
    confere(not ruim and not sem, f'nenhum número do núcleo piora quando a categoria sobe ({", ".join(ruim + sem) or "nenhum"}; {sum(isinstance(v, dict) for v in TN.NUM.values())} mudam com ela)')


def destinos():
    print('NU5 os cinco destinos'); import mercado, teste
    E, pid = mundo(); E['gente'][pid]['moedas'] = 5000; a = {k: nasce(E, pid, k) for k in ('serpe', 'hidra', 'vampiro', 'dragão-da-serra')}; NM.virada(E); d0 = teste.d20x; I = Vivo(E)
    def descansa():
        p = E['gente'][pid]
        p['corpo'].update(fome=0, sono=0, cansaco=0)
        E['relogio']['bloco'] = 1; p['carga'] = dict(p.get('carga') or {}, comida=60); p['pv'] = estado.pv_max(p)
    descansa()
    try:
        teste.d20x = lambda: [19]; confere('essência: ?' in NM.ver(E, pid, a['serpe']), 'antes de olhar, a mesa só tem o sinal, e "?"'); t1 = calado(NM.olha, E, pid, a['serpe']); confere('essência: veneno' in t1 and 'faz: ?' in t1, 'o primeiro corte: a essência e o que quer'); descansa()
        E['mundo']['oculto']['nucleo/' + a['serpe']]['lido'] = 2; t2 = NM.ver(E, pid, a['serpe']); confere(f"`abre` 3 blocos (falta 1)" in t2 and f"`desfaz` 3 blocos, e" in t2, 'o estudo parado no meio diz na tela quanto falta'); E['mundo']['oculto']['nucleo/' + a['serpe']].pop('lido')
        t2 = calado(NM.abre, E, pid, a['serpe']); confere('faz: Cria' in t2 and a['serpe'] in I, 'o segundo: o que faz e o que o desfaz, e o núcleo fica'); descansa(); t3 = calado(NM.abre, E, pid, a['serpe'], True); descansa()
        if a['serpe'] in I: t3 = calado(NM.abre, E, pid, a['serpe'], True); descansa()
        confere(a['serpe'] not in I and N._cad().sabe(E['gente'][pid], 'nuc/serpe@saber'), 'o terceiro: o núcleo acaba, e fica a página da Resposta')
        calado(NM.oferece, E, pid, a['hidra']); descansa(); s0 = mercado.prata_do_mundo(E); L = N._reg(E, a['hidra']).get('ofertas') or []; m0 = E['gente'][pid]['moedas']; calado(NM.vende, E, pid, a['hidra'], '1'); s1 = mercado.prata_do_mundo(E); confere(1 <= len(L) <= 3 and abs(s1 - s0) < 1e-6 and I[a['hidra']]['dono'] == L[0]['quem'] and E['gente'][pid]['moedas'] >= m0, f'vender: {len(L)} interessados, e a prata do mundo é a mesma')
        lid = E['gente'][pid]['lugar']; descansa(); t = calado(NM.dar, E, pid, a['vampiro']); confere(NM.no_lugar(E, lid) == 'vampiro' and a['vampiro'] not in I, f'dar a um lugar, com licença: {t.splitlines()[-1][:70]}'); descansa(); confere('já tem dono' in calado(NM.dar, E, pid, a['dragão-da-serra']), 'um lugar aceita um só')
        confere('não é o lugar' in calado(NM.devolve, E, pid, a['dragão-da-serra']), 'devolver pede o lugar dele'); E['mundo']['oculto']['nucleo/' + a['dragão-da-serra']]['lid'] = lid
        E['lugares'][lid].update(pop=0); r = calado(NM.devolve, E, pid, a['dragão-da-serra']); E['lugares'][lid].update(pop=400); confere(r.startswith('Devolvido') and 'dragão-da-serra' in E['mundo']['oculto']['nucleos/paz'], 'e, no lugar, a espécie lhe dá um ano de paz')
        g = nasce(E, pid, 'gigante', tipo='arma'); NM.virada(E); descansa(); r = calado(NM.arranca, E, pid, g); confere(N._peca(E, g).get('mudo') and not N.com_vontade(E, I[g]) and any(x['tipo'] == 'nucleo' and x['de'] == 'gigante' and N.humor_do(E, x['id']) == 'em fúria' for x in I.values()), f'arrancar: a peça cala, e o núcleo volta em fúria')
        n = nasce(E, pid, 'lobisomem'); NM.virada(E); it = itens.item('arma', 3, 'x', familia='espada', dono=pid); G.avisa('obra.nasce', E, pid, dict(nucleo=n, tipo='forjar', cat=3), it); confere(it.get('nucleo_de') == 'lobisomem' and it.get('nucleo_essencia') == 'fome' and it.get('nucleo_cat') == 3, 'forjar: a peça leva o núcleo, a categoria e a essência')
        it = itens.item('arma', 3, 'x', familia='espada', dono=pid); G.avisa('obra.nasce', E, pid, dict(contra_nucleo='serpe', tipo='forjar', cat=3), it); confere(it.get('contra_nucleo') == 'serpe', 'e, com a página, a peça sem núcleo leva a Resposta')
    finally: teste.d20x = d0
    confere(not [x for x in estado.valida(E) if 'maestria' not in x], 'o save vale depois de tudo')
    for _ in range(230): E['relogio']['dia'] += 1; NM.virada(E)
    confere(not any((v or {}).get('fim') for k, v in E['mundo']['oculto'].items() if k.startswith('nucleo/') and isinstance(v, dict) and v.get('fim', {}).get('dia', 999) < E['relogio']['dia'] - 1), 'e o que se vendeu chegou ao fim, com notícia'); confere(not [x for x in estado.valida(E) if 'maestria' not in x], 'o save vale')
    E, pid = mundo(); fs = []
    for como in ('forja', 'cofre', 'queima', 'elixir', 'crime', 'lugar'):
        q = sorted(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid and (x.get('rival') if como == 'forja' else True))[3]; i = nasce(E, q, 'hidra'); NM.virada(E); E['mundo']['oculto']['nucleo/' + i]['fim'] = dict(como=como, quem=q, de=pid, dia=E['relogio']['dia'] + 1); n0 = len(E['mundo']['noticias'])
        for _ in range(95 if como == 'cofre' else 1): E['relogio']['dia'] += 1; NM.virada(E)
        if len(E['mundo']['noticias']) <= n0 and como not in ('forja', 'crime', 'cofre') or [x for x in estado.valida(E) if 'maestria' not in x]: fs.append((como, estado.valida(E)[:1]))
    confere(not fs, f'os seis fins do comprador acontecem, e o save vale {fs or ""}')


def perda():
    """a ferramenta de hidra devolve a obra perdida, pelo caminho do jogo: o que entrou, e nem um a mais, com o recobro, com a Têmpera Certa e sem nenhum; e só a ferramenta daquele ofício"""
    import oficio, teste; import chefes; d0 = teste.d20x; out = {}; trio = {}; nsp = oficio.O.NADA_SE_PERDE
    for nm, of, fx, doma in (('sozinha', 'forja', [], 'hidra'), ('com recobro', 'forja', [dict(chave='recobro')], 'hidra'), ('com a Têmpera Certa', 'forja', [], 'hidra'), ('a de couro, numa espada', 'couro', [], 'hidra'), ('o recobro, sem núcleo', 'forja', [dict(chave='recobro')], None), ('a que sai abaixo', 'forja', [], 'hidra'), ('o trio de Ontem, só', 'forja', [], None), ('o trio e o recobro', 'forja', [dict(chave='recobro')], None), ('o trio e a hidra', 'forja', [], 'hidra'), ('o trio, a hidra e o recobro', 'forja', [dict(chave='recobro')], 'hidra'), ('o trio e a Têmpera Certa', 'forja', [], None)):
        E, pid = mundo(); E['gente'][pid]['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); f = nasce(E, pid, doma or 'hidra', tipo='ferramenta', oficio=of, forma='jogo', efeitos=fx, nome=f'jogo de {of}')
        if not doma: [E['itens']['itens'][f].pop(k) for k in ('nucleo_de', 'nucleo_cat')]
        for _ in range(3 * ('trio' in nm)): x = nasce(E, pid, 'hidra', tipo='ferramenta', oficio='couro', forma='jogo', efeitos=[], nome='jogo de couro'); [E['itens']['itens'][x].pop(k) for k in ('nucleo_de', 'nucleo_cat')]; E['itens']['itens'][x]['conjunto'] = 'mestre-ontem'
        NM.virada(E); p = E['gente'][pid]; p['carga'] = dict(metal=0, **{f'metal:{c}': 40 for c in range(5)}, comida=40); peca = oficio.molde('arma', 2, familia='espada'); v0 = oficio.valor
        if 'Têmpera' in nm: p['habilidades']['tempera_certa'] = dict(uso=0, grau=2, dia=1, origem='prova', usada=None); p.setdefault('marca', {})['tempera_certa'] = E['relogio']['dia']; oficio.valor = lambda *a, **k: (lambda c: dict(c, hab=dict(c.get('hab') or {}, salva=.5)))(v0(*a, **k))
        try:
            teste.d20x = lambda: [-200]; oficio.O.NADA_SE_PERDE = nsp if 'abaixo' in nm else 99      # hoje a ferramenta Épica já não deixa perder: a perda aqui é forçada, para o dia em que deixar
            R = calado(oficio.forjar, E, pid, peca, blocos=0); oid = R['obra'] if isinstance(R, dict) else None; antes = dict(E['gente'][pid]['carga']); entrou = sum((E['itens']['obras'][oid]['materia'] if oid else {}).values())
            for _ in range(25):
                if oid not in E['itens']['obras']: break
                q = E['gente'][pid]; q['corpo'].update(fome=0, sono=0, cansaco=0); R = calado(oficio.continua, E, pid, oid)
            volta_ = lambda: sum(E['gente'][pid]['carga'].get(k, 0) - antes.get(k, 0) for k in antes if k.startswith('metal')); so = volta_(); ab = str(calado(chefes.ontem, E, pid)) if 'trio' in nm else ''; voltou = volta_(); trio[nm] = (so, voltou, ab.startswith('SAIU')) if 'trio' in nm else None; out[nm] = (R.get('fim') if isinstance(R, dict) else R, entrou, voltou)
        finally: teste.d20x = d0; oficio.valor = v0; oficio.O.NADA_SE_PERDE = nsp
    ok = all(v[0] == ('abaixo' if 'abaixo' in k else 'perdeu') and v[1] > 1 for k, v in out.items()) and out['a que sai abaixo'][2] == (out['a que sai abaixo'][1] + 1) // 2 and all(out[k][1] == out[k][2] for k in ('sozinha', 'com recobro', 'com a Têmpera Certa')) and out['a de couro, numa espada'][2] == 0 and 0 < out['o recobro, sem núcleo'][2] < out['o recobro, sem núcleo'][1]
    confere(ok, 'a obra perdida e a ferramenta de hidra: ' + '; '.join(f'{k}, entraram {v[1]} e voltaram {v[2]}' + ('' if v[0] in ('perdeu', 'abaixo') else f' ({v[0]})') for k, v in out.items()))
    t = {k: v for k, v in trio.items() if v}; confere(len(t) == 5 and all(out[k][1] == v[1] and v[2] == (v[0] == v[1]) for k, v in t.items()) and any(0 < v[0] < v[1] for v in t.values()) and any(v[0] == 0 for v in t.values()), 'e o trio de Mestre Ontem devolve só o que ainda faltava (o que já tinha voltado, e o total; o saldo é sempre zero): ' + '; '.join(f'{k}, {v[0]} de {out[k][1]}, depois {v[1]}' + (', e nada a desfazer' if v[2] else '') for k, v in t.items()))


def vida():
    print('NU6 o mundo'); E, pid = mundo()
    for k in ('serpe', 'cavaleiro-da-cova'): nasce(E, pid, k, tipo='arma')
    for q in sorted(k for k, x in E['gente'].items() if x.get('rival') and k != pid)[:3]: nasce(E, q, 'vampiro', tipo='arma')
    NM.virada(E); n = 364; t = time.process_time(); b0 = len(json.dumps(E['mundo'], ensure_ascii=False)); ev = [0]; ap = estado.aplica
    def conta(E_, tipo, ef, *a, **k): ev[0] += len(json.dumps(ef, ensure_ascii=False).encode()); return ap(E_, tipo, ef, *a, **k)
    estado.aplica = conta; m = 0
    try:
        for _ in range(n): E['relogio']['dia'] += 1; NM.virada(E); m = max(m, sum(len(x.encode()) for x in NM.mesa(E)))
    finally: estado.aplica = ap
    dt = (time.process_time() - t) / n; confere(dt <= .02, f'um ano de viradas: {dt * 1000:.1f} ms por dia'); confere(ev[0] / 52 <= 3072, f'e {ev[0] / 52:.0f} bytes de efeitos por semana'); confere(m <= 2 * TN.MESA + 12, f'a linha da MESA tem até {m} bytes')
    o = E['mundo']['oculto']; confere(0 <= (o.get('despertar') or 0) <= 100 and (o.get('despertar/ano') or [0, 0])[1] <= 15, f"o contador fica entre 0 e 100 ({o.get('despertar')}), e o do mundo sozinho em até 15 por ano ({(o.get('despertar/ano') or [0, 0])[1]})")
    confere(not [x for x in estado.valida(E) if 'maestria' not in x], 'o save vale'); E2 = json.loads(json.dumps({k: v for k, v in E.items() if k != '_novos'})); confere(all(N.vontade(E2, i) == N.vontade(E, i) for i, x in E['itens']['itens'].items() if x.get('nucleo_de')) and NM.mesa(E2) == NM.mesa(E) and NM.so_mestre(E2) == NM.so_mestre(E), 'vai e volta em JSON e diz o mesmo')
    a = json.dumps(N.desperta_ef(E, 'nasce/x', 2)); E['mundo']['oculto']['despertar/feitos'] = {'nasce/x': 2}; confere('"soma", 2' in a and N.desperta_ef(E, 'nasce/x', 1) == [] and ['mundo', 'oculto', 'despertar', 'soma', 3] in N.desperta_ef(E, 'nasce/x', 5), 'o contador: o feito novo soma; o repetido, só a diferença, e só se for maior')
    E0, p0 = mundo(marco=False); nasce(E0, p0, 'serpe', tipo='arma'); x = json.dumps(E0['mundo'], sort_keys=True, ensure_ascii=False); NM.virada(E0); confere(x == json.dumps(E0['mundo'], sort_keys=True, ensure_ascii=False) and NM.mesa(E0) == [] and N.bloco(E0, p0, 'nada', True) == [] and N.desperta_ef(E0, 'x', 1) == [], 'no mundo sem o marco, nada')
    def seca(esp): _R.seed(2); S = luta.nova([P('Eu', 3, esp)], [P('Ele', 3)], quieto=True); luta.corre(S); return (S['fim'], S['r'], [(f['nome'], f['pv'], f['feridas']) for f in S['L']])
    confere(seca('serpe') == seca(None), "e a luta sem S['var'] é, dado por dado, a mesma")
    # a luta do mundo: o que se fez nela atende a vontade, e o que se viu vai ao caderno
    i = nasce(E, pid, 'hidra', tipo='arma'); [E['itens']['itens'][k].update(uso=None) for k, x in E['itens']['itens'].items() if x.get('dono') == pid and x.get('uso') == 'arma']; E['itens']['itens'][i]['uso'] = 'arma'; NM.virada(E); E['mundo']['oculto']['peca/' + i]['vontade'].update(grau=1)
    _R.seed(1); S = luta.nova([estado.lutador(E, pid)], [bichos.bicho('lobo')], var=True, quieto=True); f = S['L'][0]; ok = [n['esp'] for n in f.get('nuc') or ()]; f['feridas'].append(['braços', False]); f['nuc'][-1]['visto'] = True if f.get('nuc') else None; ef = N._volta(E, S, f, pid, []); estado.aplica(E, 'mestre', ef, texto='prova')
    confere('hidra' in ok and N.grau(E, i) == 0 and N.sabe(E['gente'][pid], 'hidra', 'ativo'), f'a luta do mundo: a ficha leva o núcleo {ok}, o corte a atende, e o ativo visto vai ao caderno')


if __name__ == '__main__':
    G.carrega(); a = sys.argv[1:]
    if a[:1] == ['engole']: sys.exit(medir_engole(int(a[1]), int(a[2]), next((int(x[8:]) for x in a if x.startswith('semente=')), 20000), 'grava' in a))
    if a[:1] in (['medir'], ['pares']): sm = next((int(x[8:]) for x in a if x.startswith('semente=')), 20000); sys.exit((medir if a[0] == 'medir' else medir_pares)(int(a[1]), int(a[2]), [x for x in a[3:] if x != 'grava' and '=' not in x], sm, 'grava' in a))
    if not a or a[0] == 'mundo': respostas(); vozes(); longo(); contra(); sobras(); grade(); livro_da_fome(); tela(); corpos(); fome(); na_mao(); cresce(); destinos(); perda(); vida(); arremate()
    if not a or a[0] == 'forca': forca()
    print(f'{"TUDO PASSA" if not FALHAS else str(len(FALHAS)) + " FALHA(S): " + "; ".join(FALHAS)}   ({time.process_time() - T0:.0f} s de processador)'); sys.exit(bool(FALHAS))
