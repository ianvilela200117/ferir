#!/usr/bin/env python3
"""provas_classes.py — MOTOR 10, A PARTE 2, FASE 4: O BANCO DAS CLASSES (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 10, as metas CL1 a CL12, e B0, B2, B3; o B1 é
o provas_ano, que o provas_mundo roda).

As lutas são as do banco (o duelo de iguais: nível 50, a mão típica do nível, tudo Raro, começando perto; espelhado: metade com a classe no lado A, metade no B), com semente
própria por linha, rodadas num pool de processos (a mesma semente dá a mesma linha). O lado sem classe é o mesmo lutador, sem a classe e sem as assinaturas. Os mundos são de
prova (o provas_mundo.vila, o gera.mundo em memória, ou uma cópia do mundo/ numa pasta de rascunho): nada toca um save de verdade.
  B0 A LUTA DE SEMPRE · B2 A CATEGORIA NÃO MUDA · B3 O ITEM DECIDE (todos juntos)
  CL1 O DEGRAU NA RÉGUA · CL2 O ITEM DECIDE · CL3 A VARIEDADE · CL4 A SEGUNDA CLASSE · CL5 A OFERTA E A PISTA · CL6 A PROVA · CL7 A ÚNICA E A LENDÁRIA · CL8 O GERADOR
  · CL9 A GENTE · CL10 O VOTO · CL11 AS MEDIDAS · CL12 A MESA
  (Fase 4, o banco das quinze) CL13 O DEGRAU PELO JOGO: num mundo de prova, só pelo jogo, o Malhador da oferta à Plena, o Temperador do exame à Firmada e o Fiel do Santuário
  da prova à Firmada · CL14 O TRIBUTO DA SEGUNDA CLASSE: os itens 3 (a marca da cena a uma classe só, na luta e na obra) e 4 (o atributo da segunda, pela subida de verdade).
  As duas são rápidas (não usam o N) e têm semente própria.

Uso: python3 provas_classes.py [N] [so=CL1,CL4]      N = lutas por linha (padrão 8.000, o do contrato, decidido antes de ver o resultado; também N=8000); as metas de contagem
     têm o tamanho do contrato (1.000 personagens, 20 sementes, um ano)

(O conserto da fase 4; o Mestre decidiu, Dia 122) a meta que o motor não pode medir (o contrato pede o que não tem gancho, ou o Mestre a aplica em cena) diz "não medida", com a
razão, e não conta como falha: a última linha diz "X de Y metas passam; N não medidas".
"""
import contextlib, copy, io, json, math, os, random, re, shutil, subprocess, sys, tempfile
import luta
import tabelas as T
import tabelas_talento as TT
import tabelas_dons as TD
import tabelas_classes as TC
import tabelas_habilidades as H
import tabelas_mundo as M
import estado, classe, teste, habilidade
from pessoas import padrao, veste
from itens import item

B0_REF = '6359ab8'          # o commit do motor de antes da fase 4 (antes do pacote A): o B0 roda as mesmas lutas nele e no de agora
R = 2                       # Raro
FOLGA = 1.5                 # a folga das classes nas bordas da faixa (seção 10)
LONGO = 2.5                 # as casas de borda: 2,5 vezes as lutas, de saída
N_PADRAO = 8000             # as lutas por linha (seção 10: "8.000 lutas por linha nas habilidades e nas classes")
SEMENTES = tuple(range(1, 21))
SIMS = 1000                 # (CL5) os personagens simulados
CAMINHO_FAM = dict(fio='espada', haste='lança', peso='martelo', tiro='arco')      # a família que dá a mão de cada caminho de arma (o banco)


def _f(x): return f'{x:+.1f}'.replace('.', ',')
def _p(x): return f'{x:.1f}%'.replace('.', ',')
def _d(x): return f'{x:.3f}'.replace('.', ',')


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def _sai(f, *a, **k):
    """roda f; devolve o texto da recusa (SystemExit) ou None"""
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e)
    return None


def gd(fam): return {TT.caminho_de(fam): 2}          # o Grande Dom da arma (o B3)


# ---------- quem luta no banco ----------
def graus(k, topo=False, segunda=False):
    """os graus das assinaturas de uma classe do núcleo. Na entrada, o grau da raridade (a Lendária: a primeira no Perito, as quatro obras da cadeia; as outras no Iniciante);
    no topo, o teto dela (a segunda classe: o tributo, no Mestre). O Fiador vem do Fiel do Santuário Pleno (a chave dele): as assinaturas do Fiel ficam, da linha, no Mestre
    na entrada e no teto no topo"""
    r = TC.CLASSES[k]; g0 = TC.entra_grau(r); out = {}
    for i, h in enumerate(r['assin']):
        t = TC.teto_assin(r, h, segunda=segunda)
        out[h] = t if topo else min(t, max(g0, TC.LENDARIA_OBRA_ATE) if (r['raridade'] == 'Lendária' and r.get('cadeia', True) and i == 0) else g0)
    if k == 'fiador':
        f = TC.CLASSES['fiel_santuario']
        for h in f['assin']: out[h] = max(out.get(h, 0), TC.teto_assin(f, h) if topo else TC.PLENA['grau'])
    return out


def _assin(k, g): return {h: v for h, v in g.items() if h in TC.CLASSES[k]['assin']}


def ficha(k, topo=False, seg=None):
    """a classe na ficha, como o classe.da_ficha a monta: as assinaturas da classe, o degrau (Recebida na entrada, Plena no topo) e a segunda (com o tributo)"""
    g = graus(k, topo); cf = TC.ficha_de(TC.CLASSES[k], _assin(k, g), 2 if topo else 0)
    if seg: cf = dict(cf, segunda=TC.ficha_de(TC.CLASSES[seg], _assin(seg, graus(seg, True, segunda=True)), 2, segunda=True))
    return cf


CHEIO = dict(arma=('gume', 'certeira', 'critico', 'medo'), armadura=('couraca', 'devolve', 'regenera', 'robusta'), escudo=('guarda', 'temivel'))


def gente(nome, k=None, topo=False, seg=None, fam='espada', cat=R, arm=None, nivel=50, clerigo=False, propria=False, comuns=None, cheio=False, preco=False, vont=None, **kw):
    """um lutador do banco: o padrao do nível, vestido (a arma e a malha da categoria; o escudo, se a arma é de uma mão), com a classe K na ficha (as assinaturas nos graus da
    entrada ou do topo); seg: a segunda classe (no topo, com o tributo); clerigo: o clérigo do banco (maça, malha, escudo e o símbolo: o Fiel e o Fiador lutam assim); propria:
    a arma da própria forja (a Mão do Mestre do Legatário); comuns: as habilidades comuns; cheio: as peças Raras com os efeitos cheios (o B3); preco: o preço da Lendária (a
    mão da arma volta um grau, 2 de maestria)"""
    arm = cat if arm is None else arm; hb = {}
    if k:
        hb.update(graus(k, topo)); kw['classe_ficha'] = ficha(k, topo, seg)
    if seg:
        for h, v in graus(seg, True, segunda=True).items(): hb[h] = max(hb.get(h, 0), v)
    for h, v in (comuns or {}).items(): hb[h] = max(hb.get(h, 0), v)
    if hb: kw['habilidades'] = hb
    if propria: kw['id'] = nome
    if vont: kw['atributos'] = {'Vontade': vont}
    if clerigo:
        import provas
        return provas.clerigo(nome, nivel, c=cat, **kw)
    if preco: kw['maestria'] = {fam: max(0, T.maestria_tipica(nivel) + TC.PRECO_LENDARIA)}
    p = padrao(nome, nivel, **kw)
    esc = arm if T.FAMILIAS[fam]['maos'] == 1 else None
    if cheio:                                       # (o B3) as peças Raras com os efeitos cheios, e o elmo da malha (o conjunto de cima também tem)
        efs = lambda xs: [dict(chave=x, cheio=True) for x in xs]
        w = item('arma', cat, familia=fam, efeitos=efs(CHEIO['arma']), **({'feito_por': nome} if propria else {}))
        return veste(p, arma=w, armadura=item('armadura', arm, material='malha', efeitos=efs(CHEIO['armadura'])), elmo=('malha', arm),
                     escudo=item('escudo', arm, efeitos=efs(CHEIO['escudo'])) if esc is not None else None)
    w = item('arma', cat, familia=fam, feito_por=nome) if propria else (fam, cat)
    return veste(p, arma=w, armadura=('malha', arm), escudo=esc)


def _lados(spec, quem):
    """os lutadores de um lado da linha (`quem`: 'com' ou 'sem'): no duelo, um; no 3 contra 3, o primeiro leva a classe, os outros dois são o lutador sem nada"""
    d = dict(spec.get(quem) or {})
    if spec.get('cena') == 'tres': return [gente(f'{quem}1', **d)] + [gente(f'{quem}{i}', **(spec.get('base') or {})) for i in (2, 3)]
    return [gente(quem, **d)]


def _prep(S, spec):
    """o Peso cheio (o B3: o pior acúmulo dos dons)"""
    if spec.get('peso3'):
        for f in S['L']:
            if (f.get('dons') or {}).get('raro') == 'peso_mao': f['peso'] = TD.PESO['max']


def _vence(spec, com_em, seed, n):
    """a vitória de quem tem (o lado 'com'), com ele no lado `com_em`; o empate e o impasse valem meio"""
    luta.semente(seed); v = 0.0
    for _ in range(n):
        A, B = (_lados(spec, 'com'), _lados(spec, 'sem')) if com_em == 'A' else (_lados(spec, 'sem'), _lados(spec, 'com'))
        S = luta.nova(A, B, quieto=True, inicio='perto'); _prep(S, spec); luta.corre(S)
        v += 1 if S['fim'] == com_em else 0 if S['fim'] in ('A', 'B') else 0.5
    return v / max(1, n)


def _pontos(spec):
    """os pontos de vitória de quem tem (espelhado: metade no lado A, metade no B) − 50"""
    n = spec['n']; s = spec['seed']
    return 100 * (_vence(spec, 'A', s, n // 2) + _vence(spec, 'B', s + 7919, n - n // 2)) / 2 - 50


def _mortos(spec):
    """(o Sangrador de Campo, o Mestre decidiu, Dia 122: sem meta) no 3 contra 3, os do lado dele mortos no fim da luta, com a classe no primeiro (ou sem ela: o mesmo lutador
    sem nada); espelhado → por luta: aliados (os dois outros), lado (os três), caídos vivos no fim, e a vitória"""
    n = spec['n']; t = dict(aliados=0.0, lado=0.0, caidos=0.0, vence=0.0)
    for com_em, sd, k in (('A', spec['seed'], n // 2), ('B', spec['seed'] + 7919, n - n // 2)):
        luta.semente(sd)
        for _ in range(k):
            A, B = (_lados(spec, 'com'), _lados(spec, 'sem')) if com_em == 'A' else (_lados(spec, 'sem'), _lados(spec, 'com'))
            S = luta.nova(A, B, quieto=True, inicio='perto'); luta.corre(S)
            meus = [f for f in S['L'] if f['lado'] == com_em]
            t['lado'] += sum(1 for f in meus if f['estado'] == 'morto'); t['aliados'] += sum(1 for f in meus if f['estado'] == 'morto' and f['nome'] != 'com1')
            t['caidos'] += sum(1 for f in meus if f['estado'] == 'caido'); t['vence'] += 1 if S['fim'] == com_em else 0 if S['fim'] in ('A', 'B') else 0.5
    return {x: v / max(1, n) for x, v in t.items()}


def _roda(spec):
    if spec.get('tipo') == 'mortos': return _mortos(spec)
    if spec.get('tipo') == 'ano': return _ano(spec['semente'])
    if spec.get('tipo') == 'impressao': return [TC.impressao(s, ()) for s in spec['sementes']]
    return _pontos(spec)


def pool(specs, seed0):
    """roda as linhas num pool de processos (cada uma com a sua semente: seed0 + 1000 × a posição); devolve os resultados na mesma ordem"""
    specs = [dict(s, seed=seed0 + 1000 * i) for i, s in enumerate(specs)]
    w = max(1, min(4, os.cpu_count() or 1, len(specs)))
    if w == 1: return [_roda(s) for s in specs]
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(max_workers=w) as ex: return list(ex.map(_roda, specs))


# ---------- CL1 O DEGRAU NA RÉGUA ----------
# as classes que o contrato mede (8.5: as marcadas (m) e (c)); as (d), "desenho, sem vitória a medir", e a Mítica e a Primordial, "por evento", ficam na lista de fora
REGUA_DUELO = (('guarda_linha', {}), ('pelejador', {}), ('anteparo', {}), ('sanhudo', {}), ('malheiro', dict(fam='martelo')), ('fiel_santuario', dict(clerigo=True)),
               ('lamina_centelha', {}), ('sangradeira', {}), ('legatario', dict(fam='martelo', propria=True)), ('fiador', dict(clerigo=True)))
SO_RIPOSTA = ('lamina_centelha',)           # a Lâmina de Centelha: o Golpe de Rito e o Passo do Raio não têm gancho na luta (só a Riposta entra)
REGUA_GRUPO = ('alferes',)                  # o 3 contra 3: o Brado, o Pendão, o Formar
SO_DUELO = (('alferes', {}),)               # escrito, fora da meta: o Alferes no duelo
# (o Mestre decidiu, Dia 122) O SANGRADOR DE CAMPO sai da régua da vitória: a classe salva quem cai, e a vitória não a mede. Fica marcado como as (d) do contrato, com a razão;
# a conta escrita, sem meta: os do lado dele mortos no fim do 3 contra 3, com a classe (na entrada e no topo) e sem ela, N_MORTOS lutas por linha, espelhadas
SO_MORTOS = ('sangrador',)
N_MORTOS = 2000
D_MESTRE = dict(sangrador='o Mestre decidiu, Dia 122: a classe salva quem cai, e a vitória não a mede')      # as fora da régua por decisão do Mestre, com a razão
# (o Mestre decidiu, Dia 122) a FALA se mede com a mesma mão para as três: a mão típica do nível da medida (nível 50, o princípio do duelo), não a mão da chave. O Tropeiro que
# ainda saia da faixa fica aceito e escrito (a Língua de Feira não muda)
NIVEL_MEDIDA = 50
FALA_ACEITA = ('tropeiro',)
REGUA_FEITIO = ('malhador', 'temperador', 'marcador', 'mestre_molde')
REGUA_FALA = ('tropeiro', 'pregoeiro', 'medianeiro')
ARMA_DIZ = dict(espada='espada', martelo='martelo da própria forja', clerigo='o clérigo de maça')
# AS CASAS DE BORDA da CL1, decididas ANTES da rodada final (pela calibração a 2.000 lutas por linha, com o Formar já no motor: a menos de 2 pontos de uma borda da faixa com
# a folga, ou de 40): medidas no modo longo (2,5 vezes as lutas, de saída; nunca uma segunda medida só da casa que reprovou). A calibração deu: o Guarda-Linha na entrada −1,0
# (a borda −0,5); o Anteparo na entrada +2,4 (+1,5); o Malheiro na entrada +4,2 (+3,5); a Lâmina de Centelha na entrada +4,5 (+3,5); a Sangradeira no topo +25,6 (+27,5);
# o Fiador na entrada +13,9 (+13,5); o Alferes no 3 contra 3, na entrada, +8,7 (+8,5); o Sangrador no 3 contra 3, na entrada, +1,8 (+3,5: ele saiu da régua, o Mestre decidiu, Dia 122)
BORDA = {('guarda_linha', False), ('anteparo', False), ('malheiro', False), ('lamina_centelha', False), ('sangradeira', True), ('fiador', False),
         ('alferes', False, 'tres')}


def _faixa(k): return TC.ESCADA[TC.CLASSES[k]['raridade']]['valor']


def _ok(k, topo, x):
    lo, hi, top = _faixa(k)
    if topo: return x <= top + FOLGA and x <= 40
    return lo - FOLGA <= x <= hi + FOLGA and x <= 40


def _diz_faixa(k, topo):
    lo, hi, top = _faixa(k)
    return f"até {top}" if topo else f"{lo} a {hi}"


def _nome(k): return TC.CLASSES[k]['nome'][:1].upper() + TC.CLASSES[k]['nome'][1:]


def _cl1_lutas(n):
    specs = []; chaves = []
    for k, kw in REGUA_DUELO + SO_DUELO:
        sem = {x: v for x, v in kw.items() if x in ('fam', 'clerigo', 'propria')}
        for t in (False, True):
            specs.append(dict(com=dict(kw, k=k, topo=t), sem=sem, n=int(n * LONGO) if (k, t) in BORDA else n)); chaves.append(('duelo', k, t))
    for k in REGUA_GRUPO:
        for t in (False, True):
            specs.append(dict(cena='tres', com=dict(k=k, topo=t), sem={}, base={}, n=int(n * LONGO) if (k, t, 'tres') in BORDA else n)); chaves.append(('tres', k, t))
    specs.append(dict(com=dict(k='legatario', fam='martelo', propria=True, preco=True), sem=dict(fam='martelo', propria=True), n=n)); chaves.append(('preco', 'legatario', False))
    for k in SO_MORTOS:                         # (o Mestre decidiu, Dia 122) a conta sem meta: os mortos do lado dele, sem a classe, na entrada e no topo
        for t in (None, False, True):
            specs.append(dict(tipo='mortos', cena='tres', com=dict(k=k, topo=t) if t is not None else {}, sem={}, base={}, n=N_MORTOS)); chaves.append(('mortos', k, t))
    return dict(zip(chaves, pool(specs, 71000)))


def _feitio():
    """o feitio de cada classe de ofício (a régua do D2: a média dos cinco ferreiros do provas_oficio.REF, exata pelo oficio.dist_efeitos) → {k: (entrada, topo, diz)}"""
    import oficio, provas_oficio as PO, tabelas_oficio as O
    base = {x[0]: PO._feitio(oficio.dist_efeitos(x[1], x[2], x[3])) for x in PO.REF}

    def ganho(pr=0, inc=0, tempera=0, so_teto=False, molde=False):
        g = []
        for nm, s, t, fc, oc in PO.REF:
            prm = min(O.PRUMO_MAX, pr + (inc if oc >= 1 else 0)); mc = oc if molde else None
            if so_teto and tempera:             # a Têmpera Certa do Iniciante ao Adepto: só na peça que sai no teto (a conta da HB10)
                d0 = oficio.dist_efeitos(s, t, fc, prumo=prm, molde_cat=mc); d1 = oficio.dist_efeitos(s, t, fc, prumo=prm, tempera=tempera, molde_cat=mc)
                v = sum((x[1] + x[2] / 2) * q for x, q in d0.items() if x[0] is not None and x[0] != t) + sum((x[1] + x[2] / 2) * q for x, q in d1.items() if x[0] == t)
            else: v = PO._feitio(oficio.dist_efeitos(s, t, fc, prumo=prm, tempera=tempera, molde_cat=mc))
            g.append(v - base[nm])
        return sum(g) / len(g)
    mq = lambda g: H.num('malho_quente', 'calor', g) // H.MALHO_PRUMO
    pc = lambda g: H.num('paciencia', 'prumo', g)
    out = {}
    ge, gt = graus('malhador')['malho_quente'], graus('malhador', True)['malho_quente']
    out['malhador'] = (ganho(mq(ge)), ganho(mq(gt)), f"o Malho Quente (prumo {mq(ge)} e {mq(gt)})")
    ge, gt = graus('temperador')['paciencia'], graus('temperador', True)['paciencia']; ml_e, ml_t = TC.FIRMADA['grau'], TC.teto_assin(TC.CLASSES['malhador'], 'malho_quente')
    so = (ganho(pc(ge), 1), ganho(pc(gt), 1))
    out['temperador'] = (ganho(pc(ge) + mq(ml_e), 1), ganho(pc(gt) + mq(ml_t), 1),
                         f"a Paciência e o Fogo Certo (na matéria Incomum ou melhor), com o Malho Quente da linha (a chave: o Malhador Firmado; sem a linha: {_d(so[0])} e {_d(so[1])})")
    out['marcador'] = (ganho(1), ganho(1), "a Peça que Canta (prumo 1, na peça que nasce encantada: a leitura de que sempre nasce)")
    tce = graus('mestre_molde')['tempera_certa']; tct = graus('mestre_molde', True)['tempera_certa']
    cj = lambda g: (H.num('tempera_certa', 'cheios', g), bool(H.num('tempera_certa', 'so_teto', g)))
    e0 = ganho(tempera=cj(tce)[0], so_teto=cj(tce)[1]); t0 = ganho(tempera=cj(tct)[0], so_teto=cj(tct)[1])
    e1 = ganho(tempera=cj(tce)[0], so_teto=cj(tce)[1], molde=True); t1 = ganho(tempera=cj(tct)[0], so_teto=cj(tct)[1], molde=True)
    out['mestre_molde'] = (max(e0, e1), max(t0, t1), f"a Têmpera Certa; o Molde (sem gancho na forja: o Mestre diz o efeito) contado como o molde da categoria da obra, o pior ({_d(e0)} e {_d(t0)} sem ele)")
    return out


def _fala():
    """a chance de fala de cada classe de fala (o teste de D3 2.6, exato pelo fala.conta: a média dos pedidos pequeno, médio e grande; quem ouve tem Vontade 50 e opinião 0).
    (O Mestre decidiu, Dia 122) as três com a mesma mão: a típica do nível da medida (T.maestria_tipica(50)), não a mão da chave → {k: (entrada, topo, diz)}"""
    import fala, provas_mundo as PM
    E = PM.vila(1); p = E['gente']['eu']; p['atributos']['Vontade'] = 50          # (SÓ NO BANCO)
    DG = ('pequeno', 'medio', 'grande')

    def ch(mao, jeito='firme', mais=0, pf=None):
        p['maestria'] = {'comércio': mao}; p['habilidades'] = {'palavra_firme': dict(grau=pf)} if pf is not None else {}
        return sum(100 * fala.conta(E, 'eu', None, d, jeito, 'negocio', mais_hab=(mais, 'o banco') if mais else 0, vont_ouvinte=50)['passa'] for d in DG) / len(DG)

    def fio(mao, g, jeito='firme', pf=None):                # o Fio da Conversa: a média da pilha, de 0 aos fios do grau (a conversa que já correu no lugar)
        nf = H.num('fio_conversa', 'fios', g); return sum(ch(mao, jeito, k * H.FIO_MAIS, pf) for k in range(nf + 1)) / (nf + 1)
    out = {}; m = T.maestria_tipica(NIVEL_MEDIDA)          # a mesma mão para as três (a da chave era 2 no Tropeiro, 4 nas outras)
    ge, gt = graus('tropeiro')['lingua'], graus('tropeiro', True)['lingua']
    out['tropeiro'] = (ch(m, mais=H.num('lingua', 'mais', ge)) - ch(m), ch(m, mais=H.num('lingua', 'mais', gt)) - ch(m), f"a Língua de Feira (+{H.num('lingua', 'mais', ge)} e +{H.num('lingua', 'mais', gt)}), mão {m}")
    ge, gt = graus('pregoeiro')['fio_conversa'], graus('pregoeiro', True)['fio_conversa']
    out['pregoeiro'] = (fio(m, ge) - ch(m), fio(m, gt) - ch(m), f"o Fio da Conversa (a média da pilha), mão {m}")
    g = graus('medianeiro'); gT = graus('medianeiro', True)
    fe, ft = fio(m, g['fio_conversa']) - ch(m), fio(m, gT['fio_conversa']) - ch(m)
    de, dt = ch(m, 'duro', pf=g['palavra_firme']) - ch(m, 'duro'), ch(m, 'duro', pf=gT['palavra_firme']) - ch(m, 'duro')
    ae, at = fio(m, g['fio_conversa'], 'duro', g['palavra_firme']) - ch(m, 'duro'), fio(m, gT['fio_conversa'], 'duro', gT['palavra_firme']) - ch(m, 'duro')
    out['medianeiro'] = ((fe + de) / 2, (ft + dt) / 2, f"a média do firme (o Fio) e do duro (a Palavra Firme): {_f(fe)} e {_f(de)} na entrada, {_f(ft)} e {_f(dt)} no topo; "
                         f"no duro com o Fio junto, {_f(ae)} e {_f(at)} (escrito), mão {m}")
    return out


def cl1(n):
    """CL1 O DEGRAU NA RÉGUA: cada classe do núcleo, na entrada e no topo, no campo dela (8.1): dentro da faixa da raridade na entrada, até a faixa de cima no topo, com a folga de
    1,5; nenhuma acima de 40. O duelo e o 3 contra 3 pelas lutas do banco; o feitio e a fala exatos (sem folga no feitio)"""
    res = _cl1_lutas(n); linhas = []; fora = []
    for k, kw in REGUA_DUELO:
        e, t = res[('duelo', k, False)], res[('duelo', k, True)]
        for top, x in ((False, e), (True, t)):
            if not _ok(k, top, x): fora.append(f"{_nome(k)} {'topo' if top else 'entrada'} {_f(x)} ({_diz_faixa(k, top)})")
        arma = 'o clérigo de maça' if kw.get('clerigo') else ARMA_DIZ.get(kw.get('fam', 'espada'), kw.get('fam'))
        if k in SO_RIPOSTA: arma += '; só a Riposta tem gancho'
        linhas.append(f"{_nome(k)} ({TC.CLASSES[k]['raridade']}, {arma}): entrada {_f(e)}{'*' if (k, False) in BORDA else ''} ({_diz_faixa(k, False)}) · topo {_f(t)}{'*' if (k, True) in BORDA else ''} ({_diz_faixa(k, True)})")
        print(f"    CL1 {linhas[-1]}", flush=True)
    for k in REGUA_GRUPO:
        e, t = res[('tres', k, False)], res[('tres', k, True)]
        for top, x in ((False, e), (True, t)):
            if not _ok(k, top, x): fora.append(f"{_nome(k)} no 3 contra 3 {'topo' if top else 'entrada'} {_f(x)} ({_diz_faixa(k, top)})")
        linhas.append(f"{_nome(k)} ({TC.CLASSES[k]['raridade']}, 3 contra 3): entrada {_f(e)}{'*' if (k, False, 'tres') in BORDA else ''} ({_diz_faixa(k, False)}) · topo {_f(t)}{'*' if (k, True, 'tres') in BORDA else ''} ({_diz_faixa(k, True)})")
        print(f"    CL1 {linhas[-1]}", flush=True)
    info = [f"{_nome(k)} no duelo: {_f(res[('duelo', k, False)])} e {_f(res[('duelo', k, True)])}" for k, _ in SO_DUELO]
    info.append(f"o Legatário na entrada com o preço (a mão do martelo um grau abaixo): {_f(res[('preco', 'legatario', False)])}")
    for k in SO_MORTOS:                         # (o Mestre decidiu, Dia 122) a conta sem meta
        m0, me, mt = (res[('mortos', k, t)] for t in (None, False, True))
        mo = lambda x: f"{_d(x['aliados'])} aliados ({_d(x['lado'])} do lado inteiro; caídos vivos no fim {_d(x['caidos'])}; vence {_p(100 * x['vence'])})"
        info.append(f"{_nome(k)} no 3 contra 3, sem meta ({D_MESTRE[k]}), os mortos do lado dele no fim, por luta ({N_MORTOS} lutas por linha): sem a classe {mo(m0)} · "
                    f"com ela na entrada {mo(me)} · no topo {mo(mt)}")
    medidas = {k for k, _ in REGUA_DUELO} | set(REGUA_GRUPO) | {k for k, _ in SO_DUELO} | set(REGUA_FEITIO) | set(REGUA_FALA)
    sem = [_nome(k) + (f" ({D_MESTRE[k]})" if k in D_MESTRE else '') for k, r in TC.CLASSES.items() if k not in medidas]
    out = [(f"CL1 O DEGRAU NA RÉGUA (o duelo e o 3 contra 3): cada classe de luta com gancho, na entrada e no topo ({n} lutas por linha, espelhadas; as casas de borda, com *, {LONGO:g} vezes isso): na faixa da raridade (8.1) na entrada, até a faixa de cima no topo, folga de 1,5; nenhuma acima de 40",
            '; '.join(linhas) + (f" · FORA DA FAIXA: {', '.join(fora)}" if fora else ' · todas na faixa') + f" || escritas, fora da meta: {'; '.join(info)}"
            + f" || FORA DA RÉGUA ({len(sem)}: o contrato as marca (d), desenho sem vitória a medir, ou por evento, a Mítica e a Primordial; e as que o Mestre tirou): {', '.join(sem)}", not fora)]
    F = _feitio(); linhas = []; fora = []
    for k in REGUA_FEITIO:
        e, t, dz = F[k]; fe, ft = TC.ESCADA[TC.CLASSES[k]['raridade']]['feitio']
        if e > fe + 1e-9 or t > ft + 1e-9: fora.append(_nome(k))
        linhas.append(f"{_nome(k)} ({TC.CLASSES[k]['raridade']}): entrada {_d(e)} (até {_d(fe)}) · topo {_d(t)} (até {_d(ft)}) [{dz}]")
    out.append(("CL1 O DEGRAU NA RÉGUA (o feitio): cada classe de ofício, na entrada e no topo, em pontos de feitio (a média dos cinco ferreiros, exata; sem folga): até 0,15 · 0,30 · 0,60 · 1,20 pela raridade, o topo uma coluna acima",
                '; '.join(linhas) + (f" · ACIMA: {', '.join(fora)}" if fora else ' · todas dentro'), not fora))
    Fa = _fala(); linhas = []; fora = []; aceitos = []
    for k in REGUA_FALA:
        e, t, dz = Fa[k]
        for top, x in ((False, e), (True, t)):
            if not _ok(k, top, x): (aceitos if k in FALA_ACEITA else fora).append(f"{_nome(k)} {'topo' if top else 'entrada'} {_f(x)} ({_diz_faixa(k, top)})")
        linhas.append(f"{_nome(k)} ({TC.CLASSES[k]['raridade']}): entrada {_f(e)} ({_diz_faixa(k, False)}) · topo {_f(t)} ({_diz_faixa(k, True)}) [{dz}]")
    out.append((f"CL1 O DEGRAU NA RÉGUA (a fala): cada classe de fala, na entrada e no topo, em pontos de chance do teste de fala (D3 2.6; exata: a média do pedido pequeno, médio e grande), na faixa com a folga de 1,5; as três com a mesma mão, a típica do nível {NIVEL_MEDIDA} (o Mestre decidiu, Dia 122)",
                '; '.join(linhas) + (f" · FORA DA FAIXA: {', '.join(fora)}" if fora else ' · na faixa' + (' as outras' if aceitos else ': todas'))
                + (f" · fora da faixa e ACEITO pelo Mestre (Dia 122: a Língua de Feira não muda): {', '.join(aceitos)}" if aceitos else ''), not fora))
    return out


# ---------- CL2 O ITEM DECIDE ----------
def cl2(n):
    specs = [dict(com=dict(k='legatario', topo=True, fam='martelo', propria=True), sem=dict(fam='martelo', cat=R + 1, arm=R), n=n),
             dict(com=dict(k='legatario', topo=True, fam='martelo', propria=True), sem=dict(fam='martelo', cat=R + 1), n=n),
             dict(com=dict(k='fiador', topo=True, clerigo=True), sem=dict(clerigo=True, cat=R + 1), n=n)]
    a, b, c = [50 - x for x in pool(specs, 72000)]
    return [(f"CL2 O ITEM DECIDE: a Lendária no topo, tudo Raro, contra o conjunto Épico sem classe: o Épico vence 60% ou mais (o desenho mediu 83,7%) ({n} lutas por linha)",
             f"o Legatário no topo (martelo da própria forja) contra o conjunto Épico: o Épico vence {_p(b)} · o Fiador no topo (o clérigo de maça) contra o clérigo de conjunto Épico: {_p(c)}"
             f" · (escrito) só o martelo Épico contra o Legatário: {_p(a)}", b >= 60 and c >= 60)]


# ---------- CL3 A VARIEDADE ----------
# (o Mestre decidiu, Dia 122) as fichas de 8.5 ganham: as Raras ou acima do núcleo com um campo só, como as fichas as dão (a meta lê o núcleo assim; o gerador não muda)
UM_CAMPO_FICHAS = ('marcador', 'medianeiro', 'bigorna_viva', 'insone_forja', 'alferes', 'gravador_nome', 'ferreiro_frio')
CAMPOS = {'batalhar', 'curar', 'convencer', 'trabalhar', 'copiar', 'mover', 'lançar'}      # os sete campos das habilidades (6.1)


def cl3(n):
    G = {s: TC.todas(s) for s in SEMENTES}
    raras = [k for k, r in TC.CLASSES.items() if TC.RAR_N[r['raridade']] >= TC.RAR_N['Rara'] and r['raridade'] != 'Primordial']
    um_campo = [_nome(k) for k in raras if len(TC.CLASSES[k]['campos']) < 2]
    ger = {}
    for s, T_ in G.items():
        for k, r in T_.items():
            if TC.RAR_N[r['raridade']] >= TC.RAR_N['Rara'] and len(r['campos']) < 2: ger[r['tipo']] = ger.get(r['tipo'], 0) + 1
    tetos = {r: TC.ESCADA[r]['dano_fixo'] for r in TC.RARIDADES if TC.ESCADA[r]['dano_fixo'] is not None}
    acima = []
    for k, r in TC.CLASSES.items():
        if r['raridade'] == 'Primordial': continue
        cf = TC.ficha_de(r, graus(k, True) if k in TC.CLASSES and TC.entra_grau(r) is not None else {}, 2)
        d = max(r['dano_fixo'], round(100 * ((cf or {}).get('passivas') or {}).get('dano_pct', 0)))
        if d > tetos[r['raridade']]: acima.append(f"{_nome(k)} {d}%")
    for s, T_ in G.items():
        for k, r in T_.items():
            cf = TC.ficha_de(r, {h: 5 for h in r['assin']}, 2)
            d = max(r.get('dano_fixo') or 0, round(100 * ((cf or {}).get('passivas') or {}).get('dano_pct', 0)))
            if d > tetos[r['raridade']]: acima.append(f"{k} (semente {s}) {d}%")
    sobra = sorted(k for k in raras if len(TC.CLASSES[k]['campos']) < 2 and k not in UM_CAMPO_FICHAS); falta = sorted(k for k in UM_CAMPO_FICHAS if k not in raras or len(TC.CLASSES[k]['campos']) >= 2)
    ruins = sorted(k for k, r in TC.CLASSES.items() if not r['campos'] or set(r['campos']) - CAMPOS)
    return [("CL3 A VARIEDADE (as famílias de estado): no mínimo o da raridade",
             "não medida (o Mestre decidiu, Dia 122): as assinaturas não dizem a família de estado que põem (nem o catálogo das habilidades nem as próprias têm o campo; a ficha da classe "
             "copia o mínimo da ESCADA), e não há o que contar", None),
            ("CL3 A VARIEDADE (os campos): (o Mestre decidiu, Dia 122: as fichas feitas à mão de 8.5 ganham, e o gerador não muda) o núcleo como as fichas o dão; nas geradas, a conta escrita, sem meta",
             f"no núcleo, {len(um_campo)} de {len(raras)} da Rara para cima com um campo só, as que as fichas dão assim: {', '.join(um_campo) or 'nenhuma'}"
             + (f" · com um campo só e fora das fichas: {', '.join(sobra)}" if sobra else '') + (f" · nas fichas e não mais com um campo só: {', '.join(falta)}" if falta else '')
             + (f" · sem campo, ou campo fora dos {len(CAMPOS)}: {', '.join(ruins)}" if ruins else '')
             + " || nas geradas, com um campo só (somadas as 20 sementes, por tipo; escrito, sem meta): " + (', '.join(f'{k} {v}' for k, v in sorted(ger.items())) or 'nenhuma'),
             not sobra and not falta and not ruins),
            ("CL3 A VARIEDADE (o dano fixo): no teto da raridade (0, 0, 3, 5, 5, 10%), no registro e na ficha no topo, no núcleo e nas geradas (20 sementes)",
             f"acima do teto: {', '.join(acima) or 'nenhuma'}", not acima)]


# ---------- CL4 A SEGUNDA CLASSE ----------
PARES = (('legatario', 'malheiro'), ('legatario', 'sanhudo'), ('legatario', 'sangradeira'), ('fiador', 'sanhudo'), ('fiador', 'malheiro'), ('sangradeira', 'sanhudo'),
         ('sangradeira', 'malheiro'), ('malheiro', 'sanhudo'), ('malheiro', 'sangradeira'))
ARMA_PRINCIPAL = dict(legatario=dict(fam='martelo', propria=True), fiador=dict(clerigo=True), malheiro=dict(fam='martelo'), sangradeira={})


def cl4(n):
    specs = []
    for a, b in PARES:
        kw = ARMA_PRINCIPAL[a]; sem = {x: v for x, v in kw.items() if x in ('fam', 'clerigo', 'propria')}
        specs.append(dict(com=dict(kw, k=a, topo=True, seg=b), sem=sem, n=n))
    res = pool(specs, 74000); pior = max(res)
    det = ' · '.join(f"{_nome(a)} + {_nome(b)}: {_f(x)}" for (a, b), x in zip(PARES, res))
    return [(f"CL4 A SEGUNDA CLASSE: o pior par no topo, com o tributo (as assinaturas da segunda no Mestre), entre iguais até 40 (o desenho mediu +34,9) ({n} lutas por linha)",
             f"{det} · o pior: {_f(pior)} (o luta.py lê só a ficha da principal: a passiva, a Chama e o Pendão da segunda não entram; dela, só as assinaturas)", pior <= 40)]


# ---------- o juiz das chaves (o banco: a linguagem do TC.COND, escrita de novo, sem o classe.cond) ----------
def _mao_b(p, c):
    m = p.get('maestria')
    if not isinstance(m, dict): return 0
    return max([m.get(f) or 0 for f in TT.MAOS[c]] + [0]) if c in TT.MAOS else (m.get(c) or 0)


def _num(x): return x if isinstance(x, (int, float)) and not isinstance(x, bool) else 0


def _cond_b(E, pid, c, k):
    p = E['gente'][pid]; mk = p.get('marca') if isinstance(p.get('marca'), dict) else {}; t = c[0]
    if t == 'mao': return _mao_b(p, c[1]) >= c[2]
    if t == 'mao_arma': return sum(1 for a in TT.MAOS if _mao_b(p, a) >= c[2]) >= c[1]
    if t == 'ou': return _cond_b(E, pid, c[1], k) or _cond_b(E, pid, c[2], k)
    if t == 'e': return _cond_b(E, pid, c[1], k) and _cond_b(E, pid, c[2], k)
    if t == 'visto':
        v = TC.VISTO[c[1]]; x = _num(mk.get(v['marca'] or f'visto_{c[1]}'))
        tr = dict(bancada='forja', bancada_couro='couro').get(c[1])
        return x + (_num((p.get('treino') or {}).get(tr)) if tr else 0) >= c[2]
    if t == 'exame': return k in (mk.get('exame') or {})
    if t == 'prova': return bool(((mk.get('ofertas') or {}).get(k) or {}).get('prova'))
    if t == 'noticia':                                  # (o conserto da fase 4) o nome no texto como palavra inteira
        nm = p.get('nome') or ''; pal = re.compile(r'(?<!\w)' + re.escape(nm) + r'(?!\w)') if nm else None
        for x in ((E.get('mundo') or {}).get('noticias') or {}).values():
            if isinstance(x, dict) and (x.get('janela') or _num(x.get('peso')) >= TC.PESO_FEITO_EPICA) and (x.get('quem') == pid or (x.get('alcunha') or {}).get('quem') == pid
                                                                                                        or (pal and pal.search(x.get('texto') or ''))): return True
        return False
    if t == 'segredo': return k in (mk.get('segredo') or {})
    if t in ('classe', 'tem'):
        for cp in (('classe', 'classe2') if t == 'classe' else ('classe',)):
            x = p.get(cp)
            if isinstance(x, dict) and x.get('chave') == c[1]: return _num(x.get('degrau')) >= c[2]
        return t == 'classe'
    if t == 'medida':
        if c[1] in (mk.get('unica') or {}): return True
        if c[1] in TC.FEITO_UNICO: return False
        d = (((E.get('mundo') or {}).get('medidas') or {}).get(c[1])) or {}
        return isinstance(d, dict) and d.get('lider') == pid
    if t == 'legado':
        ca = mk.get('cadeia'); return isinstance(ca, dict) and ca.get('classe') == k and ca.get('faltam') == 0
    if t == 'torto': return c[1] in (mk.get('torto') or {}) and c[1] in TC.tortos_vale(E['relogio']['semente'])
    if t == 'sinete_fora':                              # (o conserto da fase 4) a peça da categoria pedida ou melhor, com o sinete dele, na mão de outro vivo
        return any(isinstance(it, dict) and it.get('sinete') == pid and _num(it.get('cat')) >= c[1] and it.get('dono') not in (None, pid)
                   and (E['gente'].get(it.get('dono')) or {}).get('estado') == 'vivo' for it in E['itens']['itens'].values())
    if t == 'voto_ano':                                 # (o conserto da fase 4) um voto aceso mantido os dias pedidos (desde a classe, ou desde a penitência)
        for cp in ('classe', 'classe2'):
            x = p.get(cp); v = (x or {}).get('voto') if isinstance(x, dict) else None
            if isinstance(v, dict) and not x.get('apagada') and isinstance(v.get('desde'), int) and E['relogio']['dia'] - v['desde'] >= c[1]: return True
        return False
    return False


def _fecha_b(E, pid, k):
    r = classe.rec(E, k)
    if not r or not r.get('chaves'): return False
    ch = r['chaves']
    if not all(_cond_b(E, pid, c, k) for c in tuple(ch['numero']) + tuple(ch['feito'])): return False
    return not ch.get('segredo') or k in ((E['gente'][pid].get('marca') or {}).get('segredo') or {})


def _abertas(E, pid='eu'):
    dia = E['relogio']['dia']
    return {k: o for k, o in ((E['gente'][pid].get('marca') or {}).get('ofertas') or {}).items() if isinstance(o, dict) and o.get('dia', dia + 1) <= dia <= o.get('ate', -1)}


def _volta_b(r, dia):
    """quando a recusada volta (8.2, escrito de novo): 28 dias da Comum à Rara; a Épica, na estação seguinte; a secreta, a Única e a Lendária, nunca"""
    if r.get('secreta') or r['raridade'] in ('Única', 'Lendária', 'Mítica', 'Primordial'): return None
    if r['raridade'] == 'Épica':
        d = dia + 1
        while (d - 1) % M.ESTACAO: d += 1
        return d
    return dia + 28


# ---------- CL5 A OFERTA E A PISTA ----------
def _mundo_vila(s):
    import provas_mundo as PM
    E = PM.vila(s); quieto(estado.entrada, E, '4'); return E


def _sim(E0, i, todas):
    """um personagem ao acaso (a semente i): as mãos, o trabalho visto, os exames, os segredos, a notícia, o feito torto (SÓ NO BANCO: postos direto no mundo de prova)"""
    rr = random.Random(f'cl5|{i}'); E = copy.deepcopy(E0); p = E['gente']['eu']; m = {}
    for c in TT.CAMINHOS:
        v = rr.choices((0, 2, 4, 6, 8), (50, 20, 15, 10, 5))[0]
        if v: m[CAMINHO_FAM.get(c, c)] = v
    p['maestria'] = m; mk = {}
    for conta, d in TC.VISTO.items():
        if rr.random() < 0.3: mk[d['marca'] or f'visto_{conta}'] = rr.randint(1, 60)
    mk['exame'] = {k: 1 for k in sorted(TC.EXAMES) if rr.random() < 0.4}
    mk['segredo'] = {k: dict(como='o banco', dia=1) for k in todas if (classe.rec(E, k).get('chaves') or {}).get('segredo') and rr.random() < 0.4}
    tv = TC.tortos_vale(E['relogio']['semente'])
    if rr.random() < 0.25: mk['torto'] = {rr.choice(tv): 1}
    if rr.random() < 0.35: E['mundo'].setdefault('noticias', {})[f'banco{i}'] = dict(quem='eu', peso=3, texto=f"{p['nome']} fez o que se conta", dia=1)
    p['marca'] = mk
    return E


def cl5(n):
    E0 = _mundo_vila(1); sem = E0['relogio']['semente']
    G = TC.todas(sem, classe.cronica(E0))
    todas = [k for k, r in TC.CLASSES.items() if r.get('chaves') and r['raridade'] not in ('Mítica', 'Primordial')] + [k for k, r in G.items() if r.get('chaves')]
    c = dict(ofertas=0, abriu_sem_chave=0, nao_a_melhor=0, calou_com_chave=0, sem_palavra=0, com_palavra=0, dupla=0, volta_errada=0, voltou_cedo=0, nao_voltou=0, voltou_nunca=0,
             texto_volta=0, recusas=0)
    por = {}; exemplos = []
    for i in range(SIMS):
        E = _sim(E0, i, todas)
        quieto(classe.reconhece, E, 'eu'); ab = _abertas(E)
        fech = [k for k in todas if _fecha_b(E, 'eu', k)]
        melhor = max((TC.RAR_N[classe.rec(E, k)['raridade']] for k in fech), default=None)
        if not ab:
            if melhor is not None: c['calou_com_chave'] += 1; exemplos.append(f"#{i}: nada aberto com {fech[:3]} fechadas")
            continue
        c['ofertas'] += len(ab)
        if len(ab) != 1: c['dupla'] += 1
        K = sorted(ab)[0]; r = classe.rec(E, K); por[r['raridade']] = por.get(r['raridade'], 0) + 1
        if not _fecha_b(E, 'eu', K): c['abriu_sem_chave'] += 1; exemplos.append(f"#{i}: {K} sem as chaves")
        if TC.RAR_N[r['raridade']] != melhor: c['nao_a_melhor'] += 1; exemplos.append(f"#{i}: {K} ({r['raridade']}), a melhor fechada é {TC.RARIDADES[melhor]}")
        o0 = dict(ab[K]); quieto(classe.reconhece, E, 'eu'); ab2 = _abertas(E)        # o reconhecimento de novo: nunca duas da mesma, a aberta igual
        if ab2.get(K) != o0: c['dupla'] += 1
        E1 = copy.deepcopy(E); antes = E1['gente']['eu'].get('classe')
        if _sai(classe.aceita, E1, 'eu', K, 'agora') and E1['gente']['eu'].get('classe') == antes: c['sem_palavra'] += 1
        if _sai(classe.aceita, E1, 'eu', K, 'aceito') is None and (E1['gente']['eu'].get('classe') or E1['gente']['eu'].get('classe2') or {}).get('chave') == K: c['com_palavra'] += 1
        E2 = copy.deepcopy(E); t = quieto(classe.recusa, E2, 'eu', K); dia = E2['relogio']['dia']; c['recusas'] += 1
        vt = ((E2['gente']['eu']['marca'].get('ofertas') or {}).get(K) or {}).get('volta'); esp = _volta_b(r, dia)
        if vt != esp: c['volta_errada'] += 1; exemplos.append(f"#{i}: {K} volta {vt}, o banco diz {esp}")
        if (f"voltar no Dia {vt}" in t) != bool(vt) or (('não volta' in t) == bool(vt)): c['texto_volta'] += 1
        if vt:
            E3 = copy.deepcopy(E2); E3['relogio']['dia'] = vt - 1; quieto(classe.reconhece, E3, 'eu')
            if K in _abertas(E3): c['voltou_cedo'] += 1
            E4 = copy.deepcopy(E2); E4['relogio']['dia'] = vt; quieto(classe.reconhece, E4, 'eu')
            if K not in _abertas(E4): c['nao_voltou'] += 1; exemplos.append(f"#{i}: {K} não voltou no Dia {vt}")
        else:
            E5 = copy.deepcopy(E2); E5['relogio']['dia'] = dia + 400; quieto(classe.reconhece, E5, 'eu')
            if K in _abertas(E5): c['voltou_nunca'] += 1
    sem_pista = [k for k, r in TC.CLASSES.items() if not r.get('pista') or 'a pista:' not in classe.ver(E0, k)]
    A = _anos_cache()
    npc = sum(x['npc'] for x in A); npc_sem = [y for x in A for y in x['npc_sem']]
    erros = c['abriu_sem_chave'] + c['nao_a_melhor'] + c['calou_com_chave'] + c['dupla'] + c['volta_errada'] + c['voltou_cedo'] + c['nao_voltou'] + c['voltou_nunca'] + c['texto_volta']
    ok = not erros and c['sem_palavra'] == c['com_palavra'] == sum(por.values()) and not sem_pista and not npc_sem
    return [(f"CL5 A OFERTA E A PISTA: {SIMS} personagens ao acaso no mundo de prova (as mãos, o trabalho visto, os exames, os segredos, a notícia, o feito torto) e a gente de 20 mundos gerados num ano: a oferta só com as três chaves; nada sem o \"aceito\"; a recusa volta no prazo; nunca duas da mesma; toda classe do núcleo tem a pista",
             f"ofertas: {sum(por.values())} ({', '.join(f'{v} {k}' for k, v in sorted(por.items(), key=lambda kv: TC.RAR_N[kv[0]]))}); abertas sem as chaves (o juiz do banco): {c['abriu_sem_chave']}; "
             f"não a de raridade mais alta das fechadas: {c['nao_a_melhor']}; chaves fechadas e nada aberto: {c['calou_com_chave']}; duas da mesma (ou a aberta mexida no segundo reconhecimento): {c['dupla']}; "
             f"sem a palavra, recusado e nada entra: {c['sem_palavra']}; com o \"aceito\", entra: {c['com_palavra']}; a recusa: {c['recusas']}, o prazo errado {c['volta_errada']}, "
             f"o texto errado {c['texto_volta']}, voltou antes {c['voltou_cedo']}, não voltou no prazo {c['nao_voltou']}, voltou a que não volta {c['voltou_nunca']}; "
             f"a pista: {len(TC.CLASSES) - len(sem_pista)} de {len(TC.CLASSES)} classes do núcleo" + (f" (sem: {', '.join(sem_pista)})" if sem_pista else '')
             + f"; a gente: {npc} tomadas no ano, sem as chaves (o juiz do banco): {len(npc_sem)}" + (f" ({npc_sem[:5]})" if npc_sem else '')
             + (f" · exemplos: {'; '.join(exemplos[:6])}" if exemplos else ''), ok)]


# ---------- CL6 A PROVA ----------
def _da_classe(E, pid, k, voto=None, degrau=0):
    """a classe pelo caminho do jogo (a oferta num evento "classe", o "aceito"); o degrau (Firmada) pelo classe.degrau, com as assinaturas no Adepto e o feito de dureza 3
    postos antes (SÓ NO BANCO)"""
    lid = E['gente'][pid]['lugar']
    estado.aplica(E, 'classe', classe._oferta_ef(E, pid, k), onde=lid, quem=[pid], texto='a oferta de prova')
    quieto(classe.aceita, E, pid, k, 'aceito', voto)
    if degrau:
        for h, g in classe._assin_de(E['gente'][pid], k).items():          # (a mão do Mestre: +1 por evento)
            _mestre(E, [['pessoa', pid, f'hab.{h}', 'soma', H.MARCAS[TC.FIRMADA['grau']]]])
            for x in range(g.get('grau', 0) + 1, TC.FIRMADA['grau'] + 1): _mestre(E, [['pessoa', pid, f'hab.{h}', 'grau', x]])
        _mestre(E, [['pessoa', pid, 'marca.feito_classe', 'poe', dict(chave=k, dureza_max=TC.FIRMADA['dureza'], dia=E['relogio']['dia'], noticia=False)]])
        quieto(classe.degrau, E, pid)


def _mestre(E, ef, txt='a prova'): return estado.aplica(E, 'mestre', ef, texto=txt)


def _luta_mundo(E, aliados=(), inimigos=('Ari',), fim='A', dureza=4, pv=None, quebra=None, cenario=None):
    """uma luta de verdade do personagem (o luta_fecha a fecha): o fim, a dureza e o PV postos à mão; cenario: o arquivo de onde a luta saiu (o ato.luta_nova o põe em
    S['cenario']: a prova da luta declarada nele, só ela a fecha) (SÓ NO BANCO)"""
    import ato
    S = luta.nova([estado.lutador(E, 'eu')] + [gente(x) for x in aliados], [gente(x) for x in inimigos], quieto=True, inicio='perto')
    f = S['L'][0]
    if quebra: quieto(luta.ordem, S, quebra)
    if pv is not None: f['pv'] = max(1, int(f['pvmax'] * pv))
    S['fim'] = fim; S['dureza'] = {'A': dureza, 'B': dureza}
    if cenario: S['cenario'] = os.path.basename(cenario)
    if fim == 'B': f['estado'] = 'caido'; f['pv'] = min(f['pv'], 0)
    return quieto(ato.luta_fecha, E, S)


class _Dado:
    """(SÓ NO BANCO) o secrets do teste.rola com semente: a mesma prova dá o mesmo dado"""
    def __init__(s, seed): s.r = random.Random(seed)
    def randbelow(s, n): return s.r.randrange(n)


def _d20x_b(prof=8):
    """um d20 que rola de novo no 20 e soma (o teste.rola, escrito de novo), cortado em `prof` voltas"""
    d = {}

    def rec(acc, q, k):
        for x in range(1, 21):
            if x == 20 and k < prof: rec(acc + 20, q / 20, k + 1)
            else: d[acc + x] = d.get(acc + x, 0) + q / 20
    rec(0, 1.0, 0); return d


_PASSA = {}


def _passa_b(r):
    """a chance exata de o teste que o teste.rola rolou passar, contada de novo com os termos dele (o bônus, a pena, o mais, o dom): 2d20 que rolam de novo no 20"""
    fixo = r['bonus'] + r['pena'] + r['mais'] + (r.get('dom') or 0); c = (fixo, r['contra'])
    if c not in _PASSA:
        d = _d20x_b(); _PASSA[c] = sum(pa * pb for a, pa in d.items() for b, pb in d.items() if a + b + fixo >= r['contra'])
    return _PASSA[c]


def _mundo_runas(s):
    """(a prova do Marcador) a vila de prova da magia (a mesa de runas), depois da entrada 4: o personagem com a forja e o encanto de Treinado (a mão da chave), a essência de
    duas gravações Incomuns, quem sabe o feitiço ao lado, e as peças na mão dele: duas Incomuns que ele forjou, uma Incomum de outro, uma Comum dele (SÓ NO BANCO: postas por
    evento do Mestre e do gerador) → (E, {nome: IID})"""
    import provas_magia as PMg, encanto
    E = PMg.vila(s); quieto(estado.entrada, E, '4')
    PMg.gente(E, 'ans', 'Anselmo', tradicao='arcano', maestria={'arcano': 4, 'encanto': 2}, feiticos=['prender'])
    s0 = E['itens']['seq']; mat = encanto.essencia(1)
    pecas = (('sua', item('arma', 1, 'Lâmina de prova', familia='espada', dono='eu', feito_por='eu')), ('sua2', item('arma', 1, 'Lança de prova', familia='lança', dono='eu', feito_por='eu')),
             ('outro', item('arma', 1, 'Faca de Anselmo', familia='espada', dono='eu', feito_por='ans')), ('comum', item('arma', 0, 'Faca de prova', familia='espada', dono='eu', feito_por='eu')))
    _mestre(E, [['pessoa', 'eu', 'maestria.forja', 'poe', 4], ['pessoa', 'eu', 'maestria.encanto', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in mat.items()]
            + [['item', 'nasce', it] for _, it in pecas], 'a mesa de prova do Marcador')
    return E, {nm: f'i{s0 + i + 1:04d}' for i, (nm, _) in enumerate(pecas)}


def _grava(E, iid, sd=None, margem=None):
    """a gravação de verdade (o encanto.gravar, com quem sabe o feitiço ao lado): o dado de semente sd, ou o total posto à mão (margem) → o resultado da obra"""
    import provas_magia as PMg, encanto
    if margem is not None:
        with PMg.dado_posto([margem]): return PMg.termina(E, 'eu', quieto(encanto.gravar, E, 'eu', iid, 'prender', com='ans'))
    s0 = teste.secrets; teste.secrets = _Dado(sd)
    try: return PMg.termina(E, 'eu', quieto(encanto.gravar, E, 'eu', iid, 'prender', com='ans'))
    finally: teste.secrets = s0


def _cenario(pasta, nome, B):
    """o arquivo do cenário de uma luta (o personagem no lado A, o lado B dado) → o caminho"""
    a = os.path.join(pasta, nome)
    with open(a, 'w', encoding='utf-8') as f: json.dump(dict(A=[dict(id='eu')], B=B), f, ensure_ascii=False)
    return a


def _pv(E, k): return classe.provas(E['gente']['eu']).get(k) or {}


def _fechada(E, k): return k in (E['gente']['eu'].get('classes_fechadas') or [])


def cl6(n):
    # A PROVA ROLADA (o Marcador): declarada numa peça; a primeira gravação dela (o encanto.gravar, o teste.rola) a fecha; a chance mostrada é a exata (contada de novo, com os
    # termos do dado que rolou)
    E0, I = _mundo_runas(3); nm = E0['gente']['eu']['nome']; vezes = 400
    ch, txt, exata = classe.prova_chance(E0, 'eu', 'marcador', I['sua']); mostra = round(100 * ch)
    passou = ok_txt = ok_exata = ok_um = ok_oferta = ok_fecha = ok_reg = 0
    for t in range(vezes):
        E = copy.deepcopy(E0)
        out = quieto(classe.prova, E, 'eu', 'marcador', I['sua']); ok_txt += f"A chance exata: {mostra}%" in out
        R = _grava(E, I['sua'], 66000 + t); d = E['turno']['dados'][-1]; pe = _passa_b(d)
        ok_exata += abs(pe - ch) < 1e-5 and round(100 * pe) == mostra
        x = _pv(E, 'marcador'); ok_reg += x.get('item') == I['sua'] and x.get('chance') == round(ch, 4)
        ok_um += 'uma vez só' in (_sai(classe.prova, E, 'eu', 'marcador', I['sua2']) or '')
        if R['fim'] == 'acertou':
            passou += 1; ok_oferta += 'marcador' in _abertas(E) and x.get('fim') == 'passou'
        else:
            quieto(classe.reconhece, E, 'eu'); ok_fecha += _fechada(E, 'marcador') and 'marcador' not in _abertas(E) and x.get('fim') == 'falhou'
    fr = passou / vezes; dp = math.sqrt(max(1e-9, ch * (1 - ch)) / vezes); dentro = abs(fr - ch) <= 4 * dp
    sem_peca = 'item=IID' in (_sai(classe.prova, copy.deepcopy(E0), 'eu', 'marcador') or '')
    de_outro = f'que {nm} forjou' in (_sai(classe.prova, copy.deepcopy(E0), 'eu', 'marcador', I['outro']) or '')
    comum = f'que {nm} forjou' in (_sai(classe.prova, copy.deepcopy(E0), 'eu', 'marcador', I['comum']) or '')
    Eg = copy.deepcopy(E0); _grava(Eg, I['sua2'], margem=0); gravada = 'já tem encanto' in (_sai(classe.prova, Eg, 'eu', 'marcador', I['sua2']) or '')
    Eo = copy.deepcopy(E0); quieto(classe.prova, Eo, 'eu', 'marcador', I['sua']); _grava(Eo, I['sua2'], margem=0)
    outra_nao = not _pv(Eo, 'marcador').get('fim') and 'marcador' not in _abertas(Eo) and not _fechada(Eo, 'marcador')
    Ed = copy.deepcopy(E0); quieto(classe.prova, Ed, 'eu', 'marcador', I['sua']); od = quieto(classe.prova, Ed, 'eu', 'marcador', I['sua2'])
    de_novo = 'que não se fez, sai' in od and _pv(Ed, 'marcador').get('item') == I['sua2']
    # A PROVA DA LUTA (o Sanhudo): declarada com o cenário da luta; só a luta desse cenário a fecha; a de dureza abaixo da pedida não conta; o Malheiro (dureza 4) recusa o cenário fácil
    pasta = tempfile.mkdtemp(prefix='m10_cenarios_')
    E = _mundo_vila(4); _mestre(E, [['pessoa', 'eu', 'maestria.espada', 'poe', 6], ['pessoa', 'eu', 'maestria.cura', 'poe', 4], ['pessoa', 'eu', 'maestria.machado', 'poe', 4],
                                    ['pessoa', 'eu', 'maestria.martelo', 'poe', 4], ['pessoa', 'eu', 'maestria.forja', 'poe', 4]])
    cf = _cenario(pasta, 'fraco.json', [dict(nome='Ari', nivel=1)])
    cd = _cenario(pasta, 'duro.json', [dict(nome='Bruto', nivel=30, veste=dict(arma=['espada', 'Raro'], armadura=['malha', 'Raro']))])
    sem_cen = 'cenario=ARQ' in (_sai(classe.prova, copy.deepcopy(E), 'eu', 'sanhudo') or '')
    Ea = copy.deepcopy(E); da = quieto(classe.prova, Ea, 'eu', 'sanhudo', None, None, cf); xa = _pv(Ea, 'sanhudo')
    declara = 'está declarada' in da and xa.get('cenario') == 'fraco.json' and isinstance(xa.get('dureza'), int) and isinstance(xa.get('chance'), float)
    _luta_mundo(Ea, pv=0.2, dureza=2, cenario=cd); outra = not _pv(Ea, 'sanhudo').get('fim') and 'sanhudo' not in _abertas(Ea)
    _luta_mundo(Ea, pv=0.2, dureza=0, cenario=cf); segue = not _pv(Ea, 'sanhudo').get('fim') and 'sanhudo' not in _abertas(Ea)
    _luta_mundo(Ea, pv=0.2, dureza=2, cenario=cf); luta_passa = 'sanhudo' in _abertas(Ea) and _pv(Ea, 'sanhudo').get('fim') == 'passou'
    Eb = copy.deepcopy(E); quieto(classe.prova, Eb, 'eu', 'sanhudo', None, None, cf); _luta_mundo(Eb, fim='B', dureza=2, cenario=cf)
    luta_falha = _fechada(Eb, 'sanhudo') and _pv(Eb, 'sanhudo').get('fim') == 'falhou' and 'uma vez só' in (_sai(classe.prova, Eb, 'eu', 'sanhudo', None, None, cf) or '')
    dura = ('pede uma luta de dureza 4' in (_sai(classe.prova, copy.deepcopy(E), 'eu', 'malheiro', None, None, cf) or '')
            and _sai(classe.prova, copy.deepcopy(E), 'eu', 'malheiro', None, None, cd) is None)
    shutil.rmtree(pasta, ignore_errors=True)
    # A PROVA DO MESTRE (o Sangrador): sem a palavra, recusa; passou abre; falhou fecha
    Ec = copy.deepcopy(E); sem_dito = _sai(classe.prova, Ec, 'eu', 'sangrador') is not None
    Ec2 = copy.deepcopy(E); quieto(classe.prova, Ec2, 'eu', 'sangrador', None, True); mestre_passa = 'sangrador' in _abertas(Ec2)
    Ec3 = copy.deepcopy(E); quieto(classe.prova, Ec3, 'eu', 'sangrador', None, False); mestre_falha = _fechada(Ec3, 'sangrador')
    ok = (dentro and ok_txt == vezes and ok_exata == vezes and ok_reg == vezes and ok_um == vezes and ok_oferta == passou and ok_fecha == vezes - passou and exata
          and sem_peca and de_outro and comum and gravada and outra_nao and de_novo
          and sem_cen and declara and outra and segue and luta_passa and luta_falha and dura and sem_dito and mestre_passa and mestre_falha)
    s_ = lambda b: 'sim' if b else 'NÃO'
    return [(f"CL6 A PROVA: declarada antes; a rolada pela gravação de verdade (o teste.rola); uma vez só; a que falha fecha para sempre; a chance mostrada é a exata ({vezes} provas do Marcador; a da luta, com o cenário; a do Mestre)",
             f"o Marcador (a primeira gravação da peça Incomum da própria forja, declarada): a chance mostrada {mostra}% (a do encanto.chance_primeira: {f'{100 * ch:.2f}'.replace('.', ',')}%); "
             f"a exata contada de novo com os termos do dado que rolou bate em {ok_exata} de {vezes}; o texto a diz em {ok_txt}; a prova guarda a peça e a chance em {ok_reg}; passou {_p(100 * fr)} "
             f"(dentro de 4 desvios: {s_(dentro)}); a segunda prova recusada ('uma vez só') em {ok_um}; passou e a oferta abriu em {ok_oferta} de {passou}; falhou, fechou e não volta em {ok_fecha} de "
             f"{vezes - passou}; sem peça recusa {s_(sem_peca)}, a peça de outro {s_(de_outro)}, a Comum {s_(comum)}, a já gravada {s_(gravada)}; a gravação de outra peça não fecha {s_(outra_nao)}; "
             f"declarada de novo antes de gravar, a nova vale {s_(de_novo)} · o Sanhudo (a luta): sem o cenário recusa {s_(sem_cen)}, declarada com o cenário (a chance e a dureza) {s_(declara)}, "
             f"a luta de outro cenário não fecha {s_(outra)}, a de dureza abaixo da pedida não conta {s_(segue)}, a vitória abaixo de 1/4 abre a oferta {s_(luta_passa)}, a derrota fecha e não se "
             f"repete {s_(luta_falha)}; o Malheiro recusa o cenário de dureza abaixo de 4 e aceita o duro {s_(dura)} · o Sangrador (o Mestre): sem a palavra recusa {s_(sem_dito)}, "
             f"passou abre {s_(mestre_passa)}, falhou fecha {s_(mestre_falha)}", ok)]


# ---------- CL7 e CL11: o ano de 20 mundos ----------
def _rar(k): return TC.raridade_de(k)


def _ano(s):
    """um ano de um mundo gerado (um processo): os donos das Únicas e das Lendárias dia a dia; o sinal e a Única das medidas no fim de cada estação; as tomadas da gente
    (o classe.aceita_npc, olhado pelo juiz das chaves do banco)"""
    import gera, regiao, dons
    st = dict(semente=s, dois=[], dono_errado=[], morto_fica=[], estacoes=0, sinal_n=0, sinal_ok=0, sinal_falha=[], unica_n=0, unica_ok=0, unica_lida={}, unica_falha=[],
              passou=0, npc=0, npc_sem=[], chaves_w=set(), lend_toma=0)
    orig = classe.aceita_npc

    def espia(E, pid, k, campo='classe', tipo='classe'):
        st['npc'] += 1
        if not _fecha_b(E, pid, k): st['npc_sem'].append((s, E['relogio']['dia'], pid, k))
        return orig(E, pid, k, campo, tipo)
    classe.aceita_npc = espia
    try:
        E, _ = gera.mundo(s); dono0 = {}; mortos = {}

        def olha(E, dia):
            W = (E.get('mundo') or {}).get('classes') or {}; tem = {}
            for pid, p in E['gente'].items():
                if not (isinstance(p, dict) and p.get('estado') == 'vivo'): continue
                for cp in ('classe', 'classe2'):
                    x = p.get(cp)
                    if isinstance(x, dict) and x.get('chave') and _rar(x['chave']) in ('Única', 'Lendária'): tem.setdefault(x['chave'], []).append(pid)
            for k, ps in tem.items():
                if len(ps) > 1: st['dois'].append((dia, k, ps))
                if (W.get(k) or {}).get('dono') != ps[0]: st['dono_errado'].append((dia, k, ps[0], (W.get(k) or {}).get('dono')))
            for k, x in W.items():
                st['chaves_w'].update(x.keys() if isinstance(x, dict) else ['?'])
                d = (x or {}).get('dono')
                if d and E['gente'].get(d, {}).get('estado') != 'vivo':
                    if mortos.get(k) == d: st['morto_fica'].append((dia, k, d))
                    mortos[k] = d
                else: mortos.pop(k, None)
            if (dia - 1) % M.ESTACAO == 0 and dia > 1:
                st['estacoes'] += 1
                for med, d in TD.MEDIDAS.items():
                    reg = ((E['mundo'].get('medidas') or {}).get(med)) or {}; vals = reg.get('valores') or {}
                    if d.get('sinal') and vals:
                        st['sinal_n'] += 1; top = max(vals, key=lambda q: (vals[q], q))
                        if reg.get('lider') == top and dons.sinal(E, top, med): st['sinal_ok'] += 1
                        else: st['sinal_falha'].append((dia, med, top, reg.get('lider')))
                for med, d in TC.MEDIDAS_UNICAS.items():
                    if not d['motor']: continue
                    k = TC.unica_de(med); top = dons.lider(E, med); dn = (W.get(k) or {}).get('dono'); st['unica_n'] += 1
                    if dn != dono0.get(k) and dn and dono0.get(k): st['passou'] += 1
                    dono0[k] = dn
                    if dn == top and top: st['unica_ok'] += 1; continue
                    q = E['gente'].get(top) if top else None; r = classe.rec(E, k)
                    if not q or q.get('estado') != 'vivo': why = 'ninguém lidera'
                    elif not all(_cond_b(E, top, c, k) for c in r['chaves']['numero']): why = 'quem lidera não tem a mão'
                    elif k in (q.get('classes_fechadas') or []): why = 'fechou para quem lidera'
                    elif isinstance(q.get('classe'), dict) and TC.RAR_N.get(_rar(q['classe'].get('chave')), -1) >= TC.RAR_N['Única']: why = 'quem lidera já tem classe igual ou maior'
                    elif _num(((((q.get('marca') or {}).get('ofertas') or {}).get(k)) or {}).get('recusas')): why = 'quem lidera recusou (pela semente; a Única não volta a quem a recusou)'
                    else: why = None
                    if why: st['unica_lida'][why] = st['unica_lida'].get(why, 0) + 1
                    else: st['unica_falha'].append((dia, med, top, dn))
        ev0 = E['relogio']['eventos']
        regiao.anda(E, 364, depois=olha)
        import rivais
        riv = set(rivais.rivais(E))
        for e in E['_novos']:
            if e['id'] <= ev0: continue
            for x in e['efeitos']:
                if isinstance(x, list) and len(x) == 5 and x[0] == 'pessoa' and x[2] in ('classe', 'classe2') and x[3] == 'toma' and isinstance(x[4], dict) and _rar(x[4].get('chave')) == 'Lendária' and (x[1] in riv or (E['gente'].get(x[1]) or {}).get('rival')):
                    st['lend_toma'] += 1
    finally: classe.aceita_npc = orig
    st['chaves_w'] = sorted(st['chaves_w'])
    return st


_ANOS = []


def _anos_cache():
    if not _ANOS: _ANOS.extend(pool([dict(tipo='ano', semente=s) for s in SEMENTES], 0))
    return _ANOS


def cl7(n):
    import gera
    A = _anos_cache()
    dois = [y for x in A for y in x['dois']]; errado = [y for x in A for y in x['dono_errado']]; morto = [y for x in A for y in x['morto_fica']]
    passou = sum(x['passou'] for x in A)
    # a Lendária volta ao legado com a morte de quem a tinha: o dono morre, a virada tira o dono, e outro abre a cadeia
    E, _ = gera.mundo(2); vivos = sorted(k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and isinstance(p.get('maestria'), dict) and not p.get('classe'))
    a, b = vivos[0], vivos[1]
    estado.aplica(E, 'mestre', [['pessoa', a, 'marca.cadeia', 'poe', dict(classe='legatario', obras=['a1', 'a2', 'a3', 'a4'], faltam=0, dia=1, como='o banco')]],
                  texto='a cadeia de prova, fechada')         # (SÓ NO BANCO) as quatro obras do mestre feitas; a gente toma a Lendária no fim da cadeia (o cadeia_obra chama o aceita_npc)
    quieto(classe.aceita_npc, E, a, 'legatario'); tinha = (E['mundo']['classes'].get('legatario') or {}).get('dono') == a
    fer = [i for i, it in E['itens']['itens'].items() if isinstance(it, dict) and it.get('so_legatario') == a]      # (o conserto da fase 4) a ferramenta do mestre, só dele
    ferr = (len(fer) == 1 and E['itens']['itens'][fer[0]].get('dono') == a and E['itens']['itens'][fer[0]].get('tipo') == 'ferramenta' and not (E['gente'][a].get('marca') or {}).get('cadeia')
            and 'só aceita o legatário' in (_sai(estado.aplica, E, 'mestre', [['item', fer[0], 'dono', 'poe', b]], texto='a prova') or ''))
    estado.aplica(E, 'mestre', [['pessoa', a, 'estado', 'poe', 'morto']], texto='a morte de prova')
    quieto(classe.virada, E); sem_dono = (E['mundo']['classes'].get('legatario') or {}).get('dono') is None
    estado.aplica(E, 'mestre', [['pessoa', b, 'maestria.forja', 'poe', 8], ['pessoa', b, 'maestria.martelo', 'poe', 4]], texto='a mão de prova')
    abre = _sai(classe.cadeia, E, b, 'legatario', 'a palavra do Mestre') is None and ((E['gente'][b].get('marca') or {}).get('cadeia') or {}).get('classe') == 'legatario'
    # a Única passa pela medida: outro lidera o ranking com a mão; o "aceito" do novo (a gente: pela semente) a tira do velho, sem fechar para ele (o conserto da fase 4): A, B e A
    E, _ = gera.mundo(3); k = TC.unica_de('ranking'); dv = (E['mundo']['classes'].get(k) or {}).get('dono')
    livres = lambda: [q for q in sorted(E['gente']) if isinstance(E['gente'][q], dict) and E['gente'][q].get('estado') == 'vivo' and not E['gente'][q].get('jogador')
                      and isinstance(E['gente'][q].get('maestria'), dict) and not E['gente'][q].get('classe')]
    if not dv:
        dv = next(q for q in livres() if classe.npc_aceita(E, q, k)); quieto(classe.aceita_npc, E, dv, k)
    nv = next(q for q in livres() if q != dv and classe.npc_aceita(E, q, k))          # (SÓ NO BANCO) quem a semente deixa aceitar
    estado.aplica(E, 'mestre', [['pessoa', nv, 'maestria.espada', 'poe', 6]], texto='a mão de prova')
    tem_k = lambda q: any((E['gente'][q].get(cp) or {}).get('chave') == k for cp in ('classe', 'classe2'))
    E['mundo'].setdefault('medidas', {})['ranking'] = dict(valores={nv: 999, dv: 1}, lider=nv, desde=E['relogio']['dia'])     # (SÓ NO BANCO) quem lidera o ranking
    quieto(classe.medidas, E)
    passa = (E['mundo']['classes'].get(k) or {}).get('dono') == nv and tem_k(nv) and not tem_k(dv) and k not in (E['gente'][dv].get('classes_fechadas') or [])
    E['mundo']['medidas']['ranking'] = dict(valores={dv: 999, nv: 1}, lider=dv, desde=E['relogio']['dia'])
    aceita_dv = classe.npc_aceita(E, dv, k); quieto(classe.medidas, E); dn = (E['mundo']['classes'].get(k) or {}).get('dono')
    volta = (dn == dv and tem_k(dv) and not tem_k(nv) and k not in (E['gente'][nv].get('classes_fechadas') or [])) if aceita_dv else (dn == nv and tem_k(nv))
    ok = not dois and not errado and not morto and tinha and ferr and sem_dono and abre and passa and volta
    return [(f"CL7 A ÚNICA E A LENDÁRIA: 20 sementes, um ano: um dono de cada vez; a Única passa pela medida; a Lendária volta ao legado com a morte de quem a tinha",
             f"dias com dois donos vivos da mesma: {len(dois)}; o dono do mundo diferente de quem a tem: {len(errado)}; dono morto que fica mais de um dia: {len(morto)}; as Únicas que passaram de mão no fim da estação: {passou}"
             f" · a Lendária de prova: o dono {'sim' if tinha else 'NÃO'}, a ferramenta do mestre nasce com ele e não muda de mão {'sim' if ferr else 'NÃO'}, morto e a virada tira o dono {'sim' if sem_dono else 'NÃO'}, outro abre a cadeia {'sim' if abre else 'NÃO'}"
             f" · a Única de prova (o ranking): o novo primeiro com a mão a toma, e o velho a perde sem fechar para ele {'sim' if passa else 'NÃO'}; o velho lidera de novo e "
             + (f"a toma de volta {'sim' if volta else 'NÃO'}" if aceita_dv else f"a semente o faz recusar, e ela fica com o novo {'sim' if volta else 'NÃO'}")
             + (f" · {(dois + errado + morto)[:4]}" if dois or errado or morto else ''), ok)]


def cl11(n):
    A = _anos_cache()
    sn = sum(x['sinal_n'] for x in A); so = sum(x['sinal_ok'] for x in A); un = sum(x['unica_n'] for x in A); uo = sum(x['unica_ok'] for x in A)
    lida = {}
    for x in A:
        for k, v in x['unica_lida'].items(): lida[k] = lida.get(k, 0) + v
    falha = [y for x in A for y in x['unica_falha']] + [y for x in A for y in x['sinal_falha']]; dois = [y for x in A for y in x['dois']]
    return [(f"CL11 AS MEDIDAS: 20 sementes, um ano: o sinal e a Única com quem lidera no fim da estação; nunca dois donos",
             f"fins de estação: {sum(x['estacoes'] for x in A)}; o sinal com quem lidera: {so} de {sn}; a Única das medidas com motor (o ranking, a caça) com quem lidera: {uo} de {un}"
             f" (as outras, pela regra: {', '.join(f'{k} {v}' for k, v in sorted(lida.items())) or 'nenhuma'}); sem explicação: {len(falha)}" + (f" {falha[:4]}" if falha else '')
             + f"; dias com dois donos: {len(dois)}", so == sn and not falha and not dois)]


# ---------- CL8 O GERADOR ----------
def _lendas_b(cron):
    """as Lendárias que a crônica pede (escrito de novo): cada lenda que morreu, e cada mestre que forjou uma peça Única ou Lendária"""
    mortas = set(); mestres = set()
    for x in cron:
        t, tg, _ = TC.linha_cronica(x)
        if 'lenda' in tg and 'morte' in tg and ' morre' in t: mortas.add(t.split(' morre')[0].strip())
        if 'peça' in tg and t.startswith('O mestre ') and ' forja ' in t and t.rstrip('.').endswith(('(Única)', '(Lendária)')): mestres.add(t[len('O mestre '):].split(' forja ')[0].strip())
    return len(mortas), len(mestres)


def cl8(n):
    import gera, nomes
    P = TC.confere(SEMENTES)
    tipos = {}; lend = []; nomes_mal = []; rep = 0; tortos_ok = 0; guardado = 0; w_chaves = set()
    imp = {}
    for s in SEMENTES:
        E, _ = gera.mundo(s); cron = classe.cronica(E); G = TC.todas(s, cron)
        for r in G.values(): tipos[r['tipo']] = tipos.get(r['tipo'], 0) + 1
        nl = sum(1 for k in G if k.startswith('lenda:')); mo, me = _lendas_b((E['mundo'].get('cronica') or ()))
        lend.append((s, nl, mo + me))
        ns = [r['nome'] for r in G.values()] + [r['nome'] for r in TC.CLASSES.values()]
        rep += len(ns) - len(set(ns))
        for nm in [r['nome'] for r in G.values()]:
            if nomes.feio(nm) or nomes.famoso(nm): nomes_mal.append(nm)
        tortos_ok += list((E['mundo'].get('oculto') or {}).get('tortos') or []) == list(TC.tortos_vale(s)) and len(set(TC.tortos_vale(s))) == 12
        imp[s] = TC.impressao(s, cron)
        W = E['mundo'].get('classes') or {}
        for x in W.values(): w_chaves.update(x.keys() if isinstance(x, dict) else ['?'])
        guardado += sum(1 for x in W.values() if isinstance(x, dict) and set(x) - {'dono', 'fechada', 'ofertas'})
    A = _anos_cache()
    for x in A: w_chaves.update(x['chaves_w'])
    sem_cr = {s: TC.impressao(s, ()) for s in SEMENTES}
    outro = pool([dict(tipo='impressao', sementes=list(SEMENTES), n=0)], 0)[0]
    TC._todas.cache_clear(); de_novo = [TC.impressao(s, ()) for s in SEMENTES]
    mesma = outro == [sem_cr[s] for s in SEMENTES] == de_novo
    cruz = tipos.get('cruzada', 0) // len(SEMENTES) + len(TC.CRUZ_MAO); trio = tipos.get('trio', 0) // len(SEMENTES)
    lend_ok = all(a == b for _, a, b in lend)
    so_w = w_chaves <= {'dono', 'fechada', 'ofertas'}
    ok = not P and cruz == len(TC.pares()) == 130 and trio == len(TC.trios()) == 598 and lend_ok and len(TC.TORTOS) >= 32 and tortos_ok == len(SEMENTES) and not rep and not nomes_mal and mesma and so_w and not guardado
    return [(f"CL8 O GERADOR: 20 sementes: 130 cruzadas e 598 trios; as Lendárias são as lendas e os mestres de peça Única ou Lendária; 12 feitos tortos de um banco de 32 ou mais; nomes sem repetir, sem famoso, sem feio; a mesma semente, as mesmas classes (calculadas na hora: o mundo guarda só o que mudou)",
             f"a conferência da página (tabelas_classes.confere, 20 sementes): {'fecha' if not P else 'PROBLEMAS: ' + '; '.join(P[:5])}; as cruzadas (o núcleo e as geradas): {cruz}; os trios: {trio}; "
             f"as Lendárias da crônica = as lendas mortas e os mestres (contados de novo) em {sum(1 for _, a, b in lend if a == b)} de {len(lend)} mundos ({', '.join(f'{a}' for _, a, _ in lend)}); "
             f"o banco de feitos tortos: {len(TC.TORTOS)}, 12 do mundo iguais ao oculto em {tortos_ok} de {len(SEMENTES)}; nomes repetidos: {rep}; feios ou famosos: {len(nomes_mal)}{(' ' + ', '.join(nomes_mal[:5])) if nomes_mal else ''}; "
             f"a mesma impressão noutro processo e depois de esquecer a memória: {'sim' if mesma else 'NÃO'}; o que o mundo guarda das classes (o mundo gerado e o ano): {', '.join(sorted(w_chaves)) or 'nada'}", ok),
            ("CL8 O GERADOR (cada liga e cada molde de Lendária dentro da faixa da raridade)",
             f"não medida (o Mestre decidiu, Dia 122): as {len(TC.LIGAS)} ligas e os {len(TC.MOLDES_LENDA)} moldes de Lendária não têm gancho no motor (motor False: o Mestre os aplica em cena)", None)]


# ---------- CL9 A GENTE ----------
FAIXAS_GENTE = dict(sem=(15, 30), Comum=(45, 65), Incomum=(12, 22), Rara=(3, 8), Épica=(0.2, 1.5))


def _conta_gente(E):
    n = dict(sem=0, Comum=0, Incomum=0, Rara=0, Épica=0, Única=0, Lendária=0, outra=0); tot = 0
    for pid, p in E['gente'].items():
        if not (isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and isinstance(p.get('maestria'), dict)): continue
        tot += 1; x = p.get('classe')
        r = _rar(x['chave']) if isinstance(x, dict) and x.get('chave') else None
        n[r if r in n else ('sem' if r is None else 'outra')] += 1
    return tot, n


def cl9(n):
    import gera
    linhas = []; ok = True
    for nome_, fonte in (('o mundo gerado', 'gera'), ('o mundo de hoje (Belogar, numa cópia) depois da entrada 4', 'hoje')):
        tot = 0; soma = {}; unicas = []; lend = []
        if fonte == 'hoje':
            aqui = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix='m10_cl9_'); velho = os.environ.get('MOTOR10_MUNDO')
            try:
                shutil.copytree(os.path.join(aqui, 'mundo'), os.path.join(tmp, 'mundo')); os.environ['MOTOR10_MUNDO'] = os.path.join(tmp, 'mundo'); B = estado.carrega()
            finally:
                if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
                else: os.environ['MOTOR10_MUNDO'] = velho
                shutil.rmtree(tmp, ignore_errors=True)
        for s in SEMENTES:
            if fonte == 'gera': E, _ = gera.mundo(s)
            else:
                E = copy.deepcopy(B); E['relogio']['semente'] = s; quieto(estado.entrada, E, '4')     # (a mesma gente, outra semente: o que a entrada daria)
            t, c = _conta_gente(E); tot += t; unicas.append(c['Única']); lend.append(c['Lendária'])
            for k, v in c.items(): soma[k] = soma.get(k, 0) + v
        pct = {k: 100 * soma[k] / max(1, tot) for k in FAIXAS_GENTE}
        bom = all(a <= pct[k] <= b for k, (a, b) in FAIXAS_GENTE.items()) and max(unicas) <= 3 and max(lend) == 0 and not soma.get('outra')
        ok = ok and bom
        linhas.append(f"{nome_} ({tot} pessoas vivas em 20 sementes): " + ' · '.join(f"{'sem classe' if k == 'sem' else k} {pct[k]:.2f}% ({a} a {b})".replace('.', ',') for k, (a, b) in FAIXAS_GENTE.items())
                      + f" · Única por mundo {min(unicas)} a {max(unicas)} (até 3) · Lendária {max(lend)} (0)" + (f" · outras {soma.get('outra')}" if soma.get('outra') else ''))
    return [("CL9 A GENTE: o mundo gerado e o de hoje depois da entrada, 20 sementes: sem classe 15 a 30% · Comum 45 a 65% · Incomum 12 a 22% · Rara 3 a 8% · Épica 0,2 a 1,5% · Única 0 a 3 · Lendária 0",
             ' || '.join(linhas), ok)]


# ---------- CL10 O VOTO ----------
def cl10(n):
    # no banco: o aliado com o voto de não recuar (o robô); a ordem do grupo que o quebraria para e pergunta
    S = luta.nova([gente('Teo', controla=True), gente('Ivo', k='sanhudo')], [gente('Ari'), gente('Bia')], quieto=True, inicio='perto')
    para = _sai(luta.ordem, S, 'grupo: recuar') or ''
    quieto(luta.ordem, S, 'grupo: recuar quebra'); quebrou = bool(luta.por_nome(S, 'Ivo').get('voto_quebrou'))
    # no mundo: o personagem Sanhudo Firmado com um aliado; a ordem dele mesmo para; com "quebra", a classe apaga no fim da luta
    E = _mundo_vila(5); _mestre(E, [['pessoa', 'eu', 'maestria.espada', 'poe', 6]]); _da_classe(E, 'eu', 'sanhudo', 'nao_recua', degrau=1)
    nm = E['gente']['eu']['nome']
    S = luta.nova([estado.lutador(E, 'eu'), gente('Ivo')], [gente('Ari'), gente('Bia')], quieto=True, inicio='perto')
    para_eu = _sai(luta.ordem, S, f'{nm}: recuar') or ''
    _luta_mundo(E, aliados=('Ivo',), inimigos=('Ari', 'Bia'), dureza=2, quebra=f'{nm}: recuar quebra')
    x = E['gente']['eu'].get('classe') or {}; ap = x.get('apagada') or {}; dia = E['relogio']['dia']
    apaga = bool(ap) and ap.get('ate') == dia + TC.DIAS_PENITENCIA
    diz = f"APAGADA até o Dia {ap.get('ate')}" in classe.linha(E, 'eu') and any('APAGADA' in l for l in classe.voce(E))
    sobe = 'apagada' in (_sai(classe.degrau, E, 'eu') or '')
    # a penitência no prazo (o Mestre confirma): acende um degrau abaixo; a da luta (vencida, dureza 4): acende também
    Ep = copy.deepcopy(E); quieto(classe.penitencia, Ep, 'eu'); xp = Ep['gente']['eu'].get('classe') or {}
    pen = not xp.get('apagada') and (xp.get('degrau') or 0) == 0
    El = copy.deepcopy(E); _luta_mundo(El, dureza=TC.DUREZA_PENITENCIA); xl = El['gente']['eu'].get('classe') or {}
    pen_luta = not xl.get('apagada') and (xl.get('degrau') or 0) == 0
    # sem penitência: passado o prazo, a virada a tira (perdida e fechada); o reconhecimento não a oferece de novo; a penitência depois do prazo recusa. (O conserto da fase 4)
    # com as 6 vagas cheias de comuns, a assinatura que vira comum passa de 6: a de grau menor é esquecida, e a perda não para
    Ef = copy.deepcopy(E); Ef['relogio']['dia'] = ap.get('ate', dia) + 1
    hb0 = Ef['gente']['eu'].get('habilidades') or {}
    seis = [k for k in sorted(H.HABILIDADES) if 'mestre' in H.letras_origem(k) and not H.HABILIDADES[k].get('propria') and not H.apelao(k) and k not in hb0][:H.VAGAS]
    _mestre(Ef, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave=k, origem='mestre')] for k in seis], 'as seis comuns de prova')
    tarde = 'passou' in (_sai(classe.penitencia, Ef, 'eu') or '')
    quieto(classe.virada, Ef); pf = Ef['gente']['eu']
    perde = not (pf.get('classe') or {}).get('chave') and 'sanhudo' in (pf.get('classes_fechadas') or [])
    hb1 = pf.get('habilidades') or {}; comuns1 = [k for k, g in hb1.items() if not (isinstance(g, dict) and g.get('classe'))]
    vagas = len(comuns1) == H.VAGAS and 'sanha' in comuns1 and len(set(seis) - set(hb1)) == 1
    estado.aplica(Ef, 'mestre', [['pessoa', 'eu', 'marca.ofertas', 'poe', {}]], texto='a prova'); quieto(classe.reconhece, Ef, 'eu')
    nunca = 'sanhudo' not in _abertas(Ef) and 'nenhuma' in classe.linha(Ef, 'eu')
    ok = 'para e pergunta' in para and quebrou and 'para e pergunta' in para_eu and apaga and diz and sobe and pen and pen_luta and tarde and perde and vagas and nunca
    return [("CL10 O VOTO: a ordem que quebra para e pergunta; quebrado, apaga na hora; a penitência no prazo acende um degrau abaixo; sem ela, perdida e fechada; a mesa diz sempre",
             f"a ordem do grupo (o aliado com o voto): {'para e pergunta' if 'para e pergunta' in para else 'NÃO PARA'}, com quebra {'quebra' if quebrou else 'NÃO QUEBRA'}; a ordem do personagem: "
             f"{'para e pergunta' if 'para e pergunta' in para_eu else 'NÃO PARA'}; quebrado, apaga até o Dia {ap.get('ate')} ({TC.DIAS_PENITENCIA} dias) {'sim' if apaga else 'NÃO'}; a linha e a mesa dizem "
             f"{'sim' if diz else 'NÃO'}; apagada não sobe {'sim' if sobe else 'NÃO'}; a penitência do Mestre acende um degrau abaixo {'sim' if pen else 'NÃO'}; a da luta (vencida, dureza {TC.DUREZA_PENITENCIA}) "
             f"{'sim' if pen_luta else 'NÃO'}; depois do prazo a penitência recusa {'sim' if tarde else 'NÃO'}, a virada a tira e fecha {'sim' if perde else 'NÃO'} (com as 6 vagas cheias: a Sanha vira "
             f"comum e a comum de grau menor é esquecida, {len(comuns1)} comuns depois, {'sim' if vagas else 'NÃO'}), e não volta {'sim' if nunca else 'NÃO'}", ok)]


# ---------- CL12 A MESA ----------
def cl12(n):
    E = _mundo_vila(1); _mestre(E, [['pessoa', 'eu', 'maestria.forja', 'poe', 4]]); _da_classe(E, 'eu', 'malhador')
    li = classe.linha(E, 'eu')
    linha_ok = 'Malhador (Comum)' in li and TC.DEGRAUS[0] in li and f'para {TC.DEGRAUS[1]}:' in li and 'Adepto' in li
    quieto(classe._abre_oferta, E, 'eu', 'temperador'); me = '\n'.join(classe.mesa(E))
    oferta_ok = all(x in me for x in ('Dá:', 'Custa:', 'Deixa:', 'classe.py aceita eu temperador aceito', 'classe.py recusa eu temperador'))
    pede = bool(classe.recusa_fecha(E))
    # o SÓ O MESTRE: a cadeia e as secretas perto de abrir; nada disso na mesa do jogador
    E2 = _mundo_vila(1); tv = TC.tortos_vale(E2['relogio']['semente'])
    sec = next((k for k, r in TC.CLASSES.items() if r['secreta'] and r.get('chaves') and all(c[1] in tv for c in r['chaves']['feito'] if c[0] == 'torto')), None)
    ef = [['pessoa', 'eu', 'maestria.forja', 'poe', 8], ['pessoa', 'eu', 'maestria.martelo', 'poe', 4]]
    for c in (TC.CLASSES[sec]['chaves']['numero'] if sec else ()):
        if c[0] == 'mao': ef.append(['pessoa', 'eu', f'maestria.{CAMINHO_FAM.get(c[1], c[1])}', 'poe', max(c[2], 8 if c[1] == 'forja' else 0)])
    _mestre(E2, ef); quieto(classe.cadeia, E2, 'eu', 'legatario', 'a palavra do Mestre')
    sm = '\n'.join(classe.so_mestre(E2)); jog = '\n'.join(classe.voce(E2) + classe.mesa(E2) + classe.retomar(E2))
    nome_sec = TC.CLASSES[sec]['nome'] if sec else '?'
    cadeia_ok = 'A CADEIA de' in sm and 'o prazo vence no Dia' in sm and 'CADEIA' not in jog and 'prazo' not in jog
    sec_ok = bool(sec) and 'AS SECRETAS PERTO DE ABRIR' in sm and nome_sec in sm and nome_sec not in jog
    # (o Mestre decidiu, Dia 122) o que falta no degrau: a PRÓPRIA QUE O MOTOR NÃO CONTA (a Pele de Brasa e o Sono de Pedra do Sanhudo) não segura o degrau; a linha diz que ela
    # sobe com ele, e ela sobe no evento do degrau (Firmada: Adepto; Plena: Mestre, com o feito da classe). A contada (a Chama de Voto do Fiel do Santuário) segura, pela marca
    E3 = _mundo_vila(1); _mestre(E3, [['pessoa', 'eu', 'maestria.espada', 'poe', 6]]); _da_classe(E3, 'eu', 'sanhudo', 'nao_recua')
    nm = lambda h: H.HABILIDADES[h]['nome']; soltas = [h for h in TC.CLASSES['sanhudo']['assin'] if TC.propria_solta((h, H.HABILIDADES[h]))]
    gr = lambda E_, h: (E_['gente']['eu']['habilidades'].get(h) or {}).get('grau', 0)
    fa = '; '.join(classe._degrau_falta(E3, 'eu')[1]); l3 = classe.linha(E3, 'eu')
    solta_fora = bool(soltas) and not any(nm(h) in fa for h in soltas) and nm('sanha') in fa and all(f"{nm(h)} no {H.GRAUS[gr(E3, h)]} (sobe com o degrau)" in l3 for h in soltas)
    _sobe_contadas(E3, 'sanhudo', TC.FIRMADA['grau']); _mestre(E3, [['pessoa', 'eu', 'marca.feito_classe', 'poe', dict(chave='sanhudo', dureza_max=TC.FIRMADA['dureza'], dia=E3['relogio']['dia'], noticia=False)]])
    r1 = _sai(classe.degrau, E3, 'eu'); g1 = [gr(E3, h) for h in soltas]
    _sobe_contadas(E3, 'sanhudo', TC.PLENA['grau']); _mestre(E3, [['pessoa', 'eu', 'marca.feito_classe', 'poe', dict(chave='sanhudo', dureza_max=TC.PLENA['dureza'], dia=E3['relogio']['dia'], noticia=True)]])
    r2 = _sai(classe.degrau, E3, 'eu'); g2 = [gr(E3, h) for h in soltas]; fe2 = [len((E3['gente']['eu']['habilidades'][h].get('feitos') or [])) for h in soltas]
    alvo2 = [min(TC.PLENA['grau'], habilidade.teto_de(E3['gente']['eu'], h)) for h in soltas]
    solta_sobe = r1 is None and r2 is None and g1 == [TC.FIRMADA['grau']] * len(soltas) and g2 == alvo2 and all(f >= max(0, a - 3) for f, a in zip(fe2, alvo2)) and not estado.valida(E3)
    E4 = _mundo_vila(1); _mestre(E4, [['pessoa', 'eu', 'maestria.fé', 'poe', 4], ['pessoa', 'eu', 'maestria.espada', 'poe', 4]]); _da_classe(E4, 'eu', 'fiel_santuario', 'escudo')
    contada = f"{nm('chama_voto')} no {H.GRAUS[TC.FIRMADA['grau']]}" in '; '.join(classe._degrau_falta(E4, 'eu')[1]) and 'marcas' in classe.linha(E4, 'eu').split(nm('chama_voto'))[1].split(' · ')[0]
    ok = linha_ok and oferta_ok and pede and cadeia_ok and sec_ok and solta_fora and solta_sobe and contada
    return [("CL12 A MESA: a linha mostra a classe, o degrau e o que falta; a oferta diz o que dá, custa e deixa; as secretas perto de abrir e o prazo da cadeia, só no SÓ O MESTRE",
             f"a linha: {'sim' if linha_ok else 'NÃO'} ({li.strip()[:160]}); a oferta (Dá, Custa, Deixa e os comandos): {'sim' if oferta_ok else 'NÃO'}; o turno não fecha sem a pergunta dela: {'sim' if pede else 'NÃO'}; "
             f"o prazo da cadeia só no SÓ O MESTRE: {'sim' if cadeia_ok else 'NÃO'}; a secreta perto de abrir ({nome_sec}) só no SÓ O MESTRE: {'sim' if sec_ok else 'NÃO'}; "
             f"(o Mestre decidiu, Dia 122) a própria que o motor não conta ({', '.join(nm(h) for h in soltas)}, do Sanhudo) fora do que falta, e a linha diz que sobe com o degrau: "
             f"{'sim' if solta_fora else 'NÃO'}; sobe no degrau (Firmada {g1}, Plena {g2}, com o feito {fe2}): {'sim' if solta_sobe else 'NÃO'}; a contada (a Chama de Voto do Fiel) "
             f"segura o degrau, pela marca: {'sim' if contada else 'NÃO'}", ok)]


def _sobe_contadas(E, k, alvo):
    """(SÓ NO BANCO) as assinaturas de K que o motor conta (não as próprias soltas) no grau alvo, pela mão do Mestre: as marcas, o feito, +1 grau por evento, um por dia"""
    for h, g in sorted(classe._assin_de(E['gente']['eu'], k).items()):
        if TC.propria_solta((h, H.HABILIDADES[h])): continue
        for x in range(g.get('grau', 0) + 1, alvo + 1):
            p = E['gente']['eu']; r = p['habilidades'][h]; ef = []
            falta = habilidade.pede_marcas(p, h, x) - r.get('marcas', 0)
            if falta > 0: ef.append(['pessoa', 'eu', f'hab.{h}', 'soma', falta])
            if x >= 4 and len(r.get('feitos') or []) < x - 3: ef.append(['pessoa', 'eu', f'hab.{h}', 'feito', dict(dia=E['relogio']['dia'], como='a prova')])
            E['relogio']['dia'] += 1; _mestre(E, ef + [['pessoa', 'eu', f'hab.{h}', 'grau', x]])


# ---------- CL13 O DEGRAU PELO JOGO (Fase 4, o banco das quinze) ----------
FORA_DO_JOGO = ('mestre', 'gera', 'entrada')         # os eventos que não são do jogo: depois do nascimento do mundo de prova, nenhum


def _mundo_forja(s):
    """(o CL13) a oficina de prova do provas_oficio: a forja de Treinado (mão 4, Afinidade 75; a oficina, o fogo, a bigorna e a receita de 3), a matéria das obras, um núcleo
    Único, e Simão (forja na mão 6, quem examina), com quarenta peças da forja de Simão (as que o Ler a Peça lê); depois a entrada 4. Tudo pelo gerador, ao nascer (SÓ NO BANCO); dali
    em diante, só o jogo → (E, o id do núcleo)"""
    import provas_oficio as PO
    E = PO.oficina_de_prova(s, nivel=3, afinidade=75, mao=4, prata=5000, fogo=3, bigorna=3, receita=3)
    E['mundo']['meta'] = dict(nome='o mundo de prova')          # (como no provas_mercado) o mundo de prova com nome: a notícia corre
    at = dict(Força=50, Agilidade=50, Vigor=60, Vontade=50, Percepção=50, Afinidade=70)
    nuc = dict(tipo='nucleo', cat=4, nome='Núcleo Único de prova', dur=[1, 1], dono='eu', onde=None, de='bicho de prova', historia=[])
    ef = [['pessoa', 'nasce', 'simao', dict(nome='Simão', nivel=40, atributos=at, lugar='vila', moedas=200, maestria={'forja': 6})]]
    ef += [['pessoa', 'eu', f'carga.metal:{c}', 'soma', q] for c, q in ((0, 60), (1, 300), (2, 3))] + [['item', 'nasce', nuc]]
    estado.aplica(E, 'gera', ef, onde='vila', texto='o mundo de prova: a matéria, o núcleo Único e Simão, da forja')
    nid = next(k for k, it in E['itens']['itens'].items() if it.get('nome') == nuc['nome'])
    pecas = [item('arma', 2 + i % 2, f'Peça de Simão {i + 1}', familia='espada', dono='simao', feito_por='simao') for i in range(40)]
    estado.aplica(E, 'gera', [['item', 'nasce', x] for x in pecas], onde='vila', texto='as peças de Simão')
    quieto(estado.entrada, E, '4')
    return E, nid


def _obra13(E, peca, nucleo=None, dados=None):
    """uma obra inteira pelo jogo: o forjar, e o dia que anda (dormir e comer) até ela fechar. dados: as faces do teste do remate, postas (SÓ NA PROVA: o provas_oficio.com_dados;
    o remate é o único dado da obra)"""
    import provas_oficio as PO, oficio
    R = quieto(oficio.forjar, E, 'eu', peca, nucleo=nucleo); v = 0
    while not R['fim']:
        quieto(PO.repousa, E); v += 1
        with (PO.com_dados(*dados) if dados else contextlib.nullcontext()): R = quieto(oficio.continua, E, 'eu')
        if v > 400: raise SystemExit('a obra não fecha')
    return R


def _luta_posta(E, B, fim='A', dureza=4, usos=None, cenario=None, feriu=False):
    """uma luta do personagem com o lado B dado (o luta_fecha a fecha, como no CL6): o fim, a dureza e os usos das habilidades postos à mão; o lado B no chão se o A vence;
    feriu: quem cai foi ferido pelo personagem (a experiência da luta) (SÓ NO BANCO)"""
    import ato
    S = luta.nova([estado.lutador(E, 'eu')], B, quieto=True, inicio='perto'); f = S['L'][0]; f['hab_usos'] = dict(usos or {})
    if isinstance(f.get('arma'), dict): S.setdefault('usadas', []).append(f['arma']['item'])
    S['fim'] = fim; S['dureza'] = {'A': dureza, 'B': dureza}
    if cenario: S['cenario'] = os.path.basename(cenario)
    for g in S['L'][1:]:
        if fim == 'A': g['estado'] = 'caido'
        if feriu: g['feriram'] = [f['nome']]
    n0 = len(E['_novos']); quieto(ato.luta_fecha, E, S)
    return [x for e in E['_novos'][n0:] for x in e['efeitos'] if isinstance(x, list)]


def _tipos(E, n0): return sorted({e['tipo'] for e in E['_novos'][n0:]})


def _cl13_forja(seed):
    """o Malhador da oferta à Plena, e o Temperador do exame à Firmada: as obras (o dormir e o comer entre os blocos), a Paciência do dia, o Ler a Peça, o exame, o aceito, o degrau"""
    import provas_oficio as PO, oficio, ato
    s0 = teste.secrets; teste.secrets = _Dado(seed); R = {}
    try:
        E, nid = _mundo_forja(13); n0 = len(E['_novos']); eu = lambda: E['gente']['eu']; cl = lambda: eu().get('classe') or {}
        gh = lambda k: habilidade.grau_de((eu().get('habilidades') or {}).get(k) or {})
        k = 0
        while 'malhador' not in _abertas(E) and k < 60: _obra13(E, PO.espada(0)); k += 1
        R['oferta'] = (k, E['relogio']['dia'], 'malhador' in _abertas(E))
        quieto(classe.aceita, E, 'eu', 'malhador', 'aceito')
        k = 0
        while (cl().get('degrau') or 0) < 1 and k < 60:
            _obra13(E, PO.espada(1)); k += 1
            if not classe._degrau_falta(E, 'eu')[1]: quieto(classe.degrau, E, 'eu')
        R['firmada'] = (k, E['relogio']['dia'], cl().get('chave') == 'malhador' and cl().get('degrau') == 1)
        alvo = TC.grau_degrau(TC.CLASSES['malhador'], 'malho_quente', 2); k = 0
        while gh('malho_quente') < alvo and k < 150: _obra13(E, PO.espada(1)); k += 1
        R['malho'] = (k, E['relogio']['dia'], gh('malho_quente') >= alvo)
        F = _obra13(E, PO.espada(4), nucleo=nid, dados=([20, 20, 10], [20, 5]))
        ev = next((e for e in reversed(E['_novos']) if any(isinstance(x, list) and x[:3] == ['pessoa', 'eu', 'marca.feito_classe'] for x in e['efeitos'])), None)
        fc = (eu().get('marca') or {}).get('feito_classe') or {}
        junto = bool(ev) and any(isinstance(x, list) and x[:2] == ['mundo', 'noticias'] for x in ev['efeitos'])      # a notícia da obra no mesmo evento do feito
        r_plena = _sai(classe.degrau, E, 'eu')
        R['plena'] = (F.get('fim'), E['relogio']['dia'], fc.get('dureza_max'), bool(fc.get('noticia')), junto, r_plena is None and cl().get('degrau') == 2)
        # o Temperador: a peça Incomum da própria forja, com um efeito escolhido; o exame diante de Simão; a oferta no fim do bloco; o aceito; os dias de trabalho
        iid = next(k_ for k_, it in E['itens']['itens'].items() if it.get('dono') == 'eu' and it.get('feito_por') == 'eu' and it.get('cat', 0) >= 1 and it.get('efeitos_livres'))
        quieto(oficio.efeito, E, 'eu', iid, 'auto'); r_ex = _sai(classe.exame, E, 'eu', 'temperador', 'simao', iid)
        quieto(ato.passa, E, 'eu', 1, 'esperar'); aberta = 'temperador' in _abertas(E)
        quieto(classe.aceita, E, 'eu', 'temperador', 'aceito')
        livres = [k_ for k_, it in E['itens']['itens'].items() if it.get('dono') == 'simao']; lidas = dias = 0
        while (cl().get('degrau') or 0) < 1 and dias < 60:
            dia = E['relogio']['dia']
            if (eu().get('marca') or {}).get('paciencia') != dia: quieto(habilidade.de_dia, E, 'eu', 'paciencia')
            for _ in range(3):
                if livres: quieto(habilidade.le, E, 'eu', livres.pop(0)); lidas += 1
            _obra13(E, PO.espada(1))
            if not classe._degrau_falta(E, 'eu')[1]: quieto(classe.degrau, E, 'eu')
            while E['relogio']['dia'] == dia: quieto(PO.repousa, E)
            dias += 1
        R['temperador'] = (r_ex is None and aberta, dias, lidas, E['relogio']['dia'], cl().get('chave') == 'temperador' and cl().get('degrau') == 1)
        R['linha'] = classe.linha(E, 'eu').strip()
        R['tipos'] = _tipos(E, n0); R['valida'] = estado.valida(E)
    finally: teste.secrets = s0
    return R


def _cl13_fiel(seed):
    """o Fiel do Santuário da prova à Firmada: a prova declarada com o cenário da cripta (o morto, sem vida), a luta dele, a oferta, o aceito com o voto; as lutas do dia (o Golpe
    de Voto e a Chama de Voto), a conversa e o Penhor cumprido; o degrau"""
    import provas_mundo as PM, ato, fala
    s0 = teste.secrets; teste.secrets = _Dado(seed); luta.semente(seed); pasta = tempfile.mkdtemp(prefix='m10_cl13_'); R = {}
    try:
        E = PM.vila(14, 3000); E['mundo']['meta'] = dict(nome='o mundo de prova')
        at = dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=50, Afinidade=50)
        estado.aplica(E, 'gera', [['pessoa', 'eu', 'maestria.fé', 'poe', 4], ['pessoa', 'eu', 'maestria.espada', 'poe', 4],
                                  ['pessoa', 'nasce', 'irene', dict(nome='Irene', nivel=20, atributos=at, lugar='vila', moedas=50)]], onde='vila', texto='o mundo de prova: a fé, a espada e Irene')
        quieto(estado.entrada, E, '4'); n0 = len(E['_novos']); eu = lambda: E['gente']['eu']; cl = lambda: eu().get('classe') or {}
        arq = _cenario(pasta, 'cripta.json', [dict(nome='o Morto da Cripta', nivel=30, tracos=['sem vida'], veste=dict(arma=['espada', 'Raro'], armadura=['malha', 'Raro']))])
        ch = classe.prova_chance(E, 'eu', 'fiel_santuario', None, arq)
        r_pv = _sai(classe.prova, E, 'eu', 'fiel_santuario', None, None, arq)
        _luta_posta(E, [ato.lutador_do_cenario(E, d) for d in ato.cenario(arq)['B']], cenario=arq)
        aberta = 'fiel_santuario' in _abertas(E)
        r_ac = _sai(classe.aceita, E, 'eu', 'fiel_santuario', 'aceito', 'escudo'); dias = 0
        while (cl().get('degrau') or 0) < 1 and dias < 30:
            dia = E['relogio']['dia']
            _luta_posta(E, [gente('Ari')], usos={'golpe_voto': 3, 'chama_voto': 3})
            try: quieto(fala.conta_pedido, E, 'eu', 'irene', 'grande', 'firme'); quieto(fala.pede, E, 'eu', 'irene', 'grande', 'um favor grande', 'firme')
            except SystemExit: pass
            quieto(habilidade.penhor, E, 'eu', 'irene', 'trazer o sal'); quieto(habilidade.penhor, E, 'eu', 'irene', fecha='cumprida')
            if not classe._degrau_falta(E, 'eu')[1]: quieto(classe.degrau, E, 'eu')
            while E['relogio']['dia'] == dia: quieto(ato.dormir, E, 'eu', 3, para=False)
            while eu()['corpo']['fome'] >= 2: quieto(ato.comer, E, 'eu')
            dias += 1
        R['prova'] = (ch[1], r_pv is None, aberta, r_ac is None)
        R['fiel'] = (dias, E['relogio']['dia'], cl().get('chave') == 'fiel_santuario' and cl().get('degrau') == 1)
        R['linha'] = classe.linha(E, 'eu').strip(); R['tipos'] = _tipos(E, n0); R['valida'] = estado.valida(E)
    finally:
        teste.secrets = s0; shutil.rmtree(pasta, ignore_errors=True)
    return R


def cl13(n):
    A = _cl13_forja(1300); C = _cl13_fiel(1310)
    fora = sorted((set(A['tipos']) | set(C['tipos'])) & set(FORA_DO_JOGO))
    of, fi, ma, pl, te, pv, fl = A['oferta'], A['firmada'], A['malho'], A['plena'], A['temperador'], C['prova'], C['fiel']
    ok = (of[2] and fi[2] and ma[2] and pl[0] == 'acertou' and pl[2] == TC.PLENA['dureza'] and pl[3] and pl[4] and pl[5] and te[0] and te[4]
          and all(pv[1:]) and fl[2] and not fora and not A['valida'] and not C['valida'])
    s_ = lambda b: 'sim' if b else 'NÃO'
    return [("CL13 O DEGRAU PELO JOGO (Fase 4): num mundo de prova, só pelo jogo (nenhum evento do Mestre depois do nascimento), o Malhador da oferta à Plena (o feito de dureza 5 "
             "que vira notícia: a obra Única, a notícia dela no mesmo evento), o Temperador do exame à Firmada e o Fiel do Santuário da prova à Firmada; o estado inteiro",
             f"o Malhador: a oferta depois de {of[0]} obras Comuns (Dia {of[1]}): {s_(of[2])}; Firmada depois de {fi[0]} Incomuns (Dia {fi[1]}): {s_(fi[2])}; o Malho Quente no "
             f"{H.GRAUS[TC.grau_degrau(TC.CLASSES['malhador'], 'malho_quente', 2)]} depois de {ma[0]} obras (Dia {ma[1]}): {s_(ma[2])}; a obra Única (as faces do remate postas, SÓ NA PROVA): "
             f"{pl[0]} no Dia {pl[1]}, o feito de dureza {pl[2]} que vira notícia: {s_(pl[3])}, a notícia da obra no mesmo evento: {s_(pl[4])}; Plena: {s_(pl[5])} · o Temperador: o exame "
             f"diante de Simão e a oferta: {s_(te[0])}; Firmada em {te[1]} dias de trabalho (a Paciência acesa, {te[2]} peças lidas, uma obra por dia; Dia {te[3]}): {s_(te[4])} "
             f"({A['linha'][:170]}) · o Fiel do Santuário: a chance mostrada ({pv[0]}), a prova declarada com o cenário: {s_(pv[1])}, a luta dele abre a oferta: {s_(pv[2])}, o aceito "
             f"com o voto: {s_(pv[3])}; Firmada em {fl[0]} dias (as lutas do dia, a conversa e o Penhor cumprido; Dia {fl[1]}): {s_(fl[2])} ({C['linha'][:150]}) · os eventos depois "
             f"do nascimento: {', '.join(sorted(set(A['tipos']) | set(C['tipos'])))}; fora do jogo: {', '.join(fora) if fora else 'nenhum'}; o estado inteiro: "
             f"{s_(not A['valida'] and not C['valida'])} (as lutas com o fim e a dureza postos, como no CL6)", ok)]


# ---------- CL14 O TRIBUTO DA SEGUNDA CLASSE (os itens 3 e 4) ----------
def _aprende_b(E, k, origem, grau=0, marcas=None):
    """(SÓ NO BANCO) a habilidade posta pela mão do Mestre: a origem, o grau e as marcas"""
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave=k, origem=origem, **({'grau': grau} if grau else {}))]], f'{habilidade.nome(k)} de prova')
    falta = (marcas or 0) - E['gente']['eu']['habilidades'][k].get('marcas', 0)
    if falta > 0: _mestre(E, [['pessoa', 'eu', f'hab.{k}', 'soma', falta]], 'as marcas de prova')


def _mundo_tributo(s, seg='sanhudo', voto2='nao_recua', forca=None):
    """(o CL14) a vila de prova: o Fiel do Santuário Pleno (o voto do escudo) e a segunda classe (seg), postos pelo Mestre (SÓ NO BANCO: o tributo é o que se mede); as
    assinaturas: o Golpe de Voto no Perito com as marcas do Mestre (sem feito), a Chama de Voto no Adepto, as da segunda no Adepto; o Tranco (de um mestre, não é assinatura) no
    Adepto. forca: a Força posta ao nascer (o teto 100)"""
    E = _mundo_vila(s)
    if forca is not None: E['gente']['eu']['atributos']['Força'] = forca          # (o gerador: o atributo não tem verbo no gravador)
    _mestre(E, [['pessoa', 'eu', 'maestria.fé', 'poe', 4], ['pessoa', 'eu', 'maestria.espada', 'poe', 6],
                ['pessoa', 'eu', 'classe', 'toma', dict(chave='fiel_santuario', via='gera', voto='escudo')], ['pessoa', 'eu', 'classe', 'degrau', 1], ['pessoa', 'eu', 'classe', 'degrau', 2]],
            'o Fiel do Santuário Pleno de prova')
    if seg: _mestre(E, [['pessoa', 'eu', 'classe2', 'toma', dict(chave=seg, via='gera', voto=voto2)]], 'a segunda classe de prova')
    p = E['gente']['eu']
    _aprende_b(E, 'golpe_voto', 'classe:fiel_santuario', 3, habilidade.pede_marcas(p, 'golpe_voto', 4))
    _aprende_b(E, 'chama_voto', 'classe:fiel_santuario', 2)
    for h in (TC.CLASSES[seg]['assin'] if seg else ()):
        if not TC.propria_solta((h, H.HABILIDADES[h])): _aprende_b(E, h, f'classe:{seg}', 2)
    _aprende_b(E, 'tranco', 'mestre', 2)
    return E


def _marcas_de(efs, k): return sum(x[4] for x in efs if len(x) == 5 and x[:3] == ['pessoa', 'eu', f'hab.{k}'] and x[3] == 'soma')


def _obra_tributo(seg):
    """(o item 3 na obra: o habilidade.marca_obra, no evento do remate) a oficina do CL13 com o Mestre de Molde Pleno (a Têmpera Certa no Perito, que vale fora do teto) e, se
    seg, a Insone da Forja de segunda (o Malho Quente e a Paciência no Adepto), postos pelo Mestre (SÓ NO BANCO); a Paciência e a Têmpera acesas, uma obra Incomum pelo jogo, com o
    mesmo dado → (os efeitos das habilidades na obra, o estado inteiro)"""
    import provas_oficio as PO
    s0 = teste.secrets; teste.secrets = _Dado(1401)
    try:
        E, _ = _mundo_forja(13)
        _mestre(E, [['pessoa', 'eu', 'classe', 'toma', dict(chave='mestre_molde', via='gera', voto=None)], ['pessoa', 'eu', 'classe', 'degrau', 1], ['pessoa', 'eu', 'classe', 'degrau', 2]],
                'o Mestre de Molde Pleno de prova')
        _aprende_b(E, 'tempera_certa', 'classe:mestre_molde', 3)
        if seg:
            _mestre(E, [['pessoa', 'eu', 'classe2', 'toma', dict(chave='insone_forja', via='gera', voto=None)]], 'a Insone da Forja de segunda, de prova')
            for k in ('malho_quente', 'paciencia'): _aprende_b(E, k, 'classe:insone_forja', 2)
        for k in ('paciencia', 'tempera_certa'):
            if k in E['gente']['eu']['habilidades']: quieto(habilidade.de_dia, E, 'eu', k)
        n0 = len(E['_novos']); _obra13(E, PO.espada(1))
        return [x for e in E['_novos'][n0:] for x in e['efeitos'] if isinstance(x, list) and len(x) == 5 and str(x[2]).startswith('hab.')], not estado.valida(E)
    finally: teste.secrets = s0


def _sobe_dias(E, dias):
    """(o item 4) um dia de luta por subida: a luta vencida contra três que o personagem feriu (40 de experiência cada, pela régua; o teto do evento e do dia, 100: um nível), e
    o dia que anda → [(o nível, a Força, a Afinidade, os pontos por pôr, marca.tributo_pontos, marca.par)]. A dureza 2: a vencida de dureza 4 acenderia a classe apagada (a
    penitência da luta), e a apagada é uma das conferências"""
    import ato
    out = []
    for _ in range(dias):
        dia = E['relogio']['dia']; _luta_posta(E, [gente(x) for x in ('Ari', 'Bia', 'Cid')], dureza=2, feriu=True)
        p = E['gente']['eu']; mk = p.get('marca') or {}
        out.append((p['nivel'], p['atributos']['Força'], p['atributos']['Afinidade'], p.get('pontos', 0), mk.get('tributo_pontos'), [list(y) for y in mk.get('par') or []]))
        while E['relogio']['dia'] == dia: quieto(ato.dormir, E, 'eu', 3, para=False)
        while E['gente']['eu']['corpo']['fome'] >= 2: quieto(ato.comer, E, 'eu')
    return out


def cl14(n):
    import copy as cp, nivel
    s0 = teste.secrets; teste.secrets = _Dado(1400); luta.semente(1400); ok = {}; L = []
    try:
        # O ITEM 3, na luta (o habilidade.volta, no evento da luta): a marca da cena às assinaturas da classe mais usada; no empate, a primeira; a que não é assinatura, sempre
        E0 = _mundo_tributo(14); g = lambda E_, k: habilidade.grau_de(E_['gente']['eu']['habilidades'][k])
        mc = lambda E_, k, u, d=4: habilidade.marca_cena(d, u, True, k, g(E_, k))
        cenas = (('a segunda mais usada', {'golpe_voto': 1, 'sanha': 2, 'tranco': 1}, ('golpe_voto',)),
                 ('a primeira mais usada', {'golpe_voto': 2, 'chama_voto': 1, 'sanha': 2}, ('sanha',)),
                 ('o empate (fica a primeira)', {'golpe_voto': 2, 'sanha': 2}, ('sanha',)),
                 ('só a segunda', {'sanha': 3, 'tranco': 1}, ()),
                 ('só a primeira', {'golpe_voto': 1, 'chama_voto': 2}, ()))
        certas = 0; diz = []
        for nm_, u, cortadas in cenas:
            E = cp.deepcopy(E0); efs = _luta_posta(E, [gente('Ari')], usos=u)
            dadas = {k: _marcas_de(efs, k) for k in u}; quer = {k: 0 if k in cortadas else mc(E0, k, u[k]) for k in u}
            certas += dadas == quer and all(quer[k] > 0 for k in u if k not in cortadas) and not estado.valida(E)
            diz.append(f"{nm_}: {', '.join(f'{habilidade.nome(k)} {v}' for k, v in dadas.items())}")
        ok['luta'] = certas == len(cenas)
        L.append(f"o item 3 na luta (dureza 4, vencida; o Fiel do Santuário e o Sanhudo de segunda): {certas} de {len(cenas)} cenas certas ({'; '.join(diz)})")
        # o feito não é cortado: a luta de dureza 5 vencida com o Golpe de Voto (do lado menos usado), com as marcas do Mestre já feitas: sem marca, com o feito
        E = cp.deepcopy(E0); efs = _luta_posta(E, [gente('Ari')], dureza=5, usos={'golpe_voto': 1, 'sanha': 2})
        fe = [x for x in efs if len(x) == 5 and x[:4] == ['pessoa', 'eu', 'hab.golpe_voto', 'feito']]
        ok['feito'] = _marcas_de(efs, 'golpe_voto') == 0 and len(fe) == 1 and _marcas_de(efs, 'sanha') == mc(E0, 'sanha', 2, 5) and not estado.valida(E)
        L.append(f"o feito não é cortado (dureza 5): o Golpe de Voto sem marca e com o feito: {'sim' if ok['feito'] else 'NÃO'}")
        # a segunda apagada (o voto quebrado), ou uma classe só: nada sai; a luta marca como sempre
        E = cp.deepcopy(E0); _mestre(E, [['pessoa', 'eu', 'classe2', 'apaga', dict(dia=E['relogio']['dia'], motivo='a prova')]])
        ap = habilidade.tributo_fora(E['gente']['eu'], {'golpe_voto': 1, 'sanha': 2}); efs = _luta_posta(E, [gente('Ari')], usos={'golpe_voto': 1, 'tranco': 1})
        E1 = _mundo_tributo(14, seg=None); efs1 = _luta_posta(E1, [gente('Ari')], usos={'golpe_voto': 1, 'chama_voto': 2, 'tranco': 1})
        ok['sem_tributo'] = (not ap and _marcas_de(efs, 'golpe_voto') == mc(E0, 'golpe_voto', 1) and not habilidade.tributo_fora(E1['gente']['eu'], {'golpe_voto': 1, 'chama_voto': 2})
                             and all(_marcas_de(efs1, k) == mc(E1, k, u) for k, u in (('golpe_voto', 1), ('chama_voto', 2), ('tranco', 1))) and not estado.valida(E) and not estado.valida(E1))
        L.append(f"a segunda apagada, ou uma classe só: nada sai: {'sim' if ok['sem_tributo'] else 'NÃO'}")
        # o item 3 na obra: a Têmpera Certa (do Mestre de Molde, a primeira) e o Malho Quente e a Paciência (da Insone da Forja, a segunda, mais usada): a Têmpera é gasta, sem marca
        (e2, v2), (e1, v1) = _obra_tributo(True), _obra_tributo(False); usada = lambda efs: any(x[2] == 'hab.tempera_certa' and x[3] == 'usada' for x in efs)
        ok['obra'] = (_marcas_de(e2, 'tempera_certa') == 0 and usada(e2) and _marcas_de(e2, 'malho_quente') > 0 and _marcas_de(e2, 'paciencia') > 0
                      and _marcas_de(e1, 'tempera_certa') > 0 and usada(e1) and v1 and v2)
        L.append(f"o item 3 na obra (o Mestre de Molde e a Insone da Forja de segunda): a Têmpera Certa gasta e sem marca ({_marcas_de(e2, 'tempera_certa')}; sem a segunda, "
                 f"{_marcas_de(e1, 'tempera_certa')}), o Malho Quente {_marcas_de(e2, 'malho_quente')}, a Paciência {_marcas_de(e2, 'paciencia')}: {'sim' if ok['obra'] else 'NÃO'}")
        # O ITEM 4, pela subida de verdade (a experiência da luta; um nível por dia, o teto do dia): o Sanhudo leva a Força, o 2º e o 4º ponto, primeiro e sozinho (no jogador, sem a ordem)
        E = cp.deepcopy(E0); f0 = E['gente']['eu']['atributos']['Força']; nv0 = E['gente']['eu']['nivel']; s4 = _sobe_dias(E, 4)
        par = list(nivel.par_de(nivel.caminho_da_arma('espada')))
        forca = [x[1] - f0 for x in s4]; conta = [x[4] for x in s4]; pend = [x[3] for x in s4]
        ok['sanhudo'] = ([x[0] - nv0 for x in s4] == [1, 2, 3, 4] and forca == [0, 1, 1, 2] and conta == [1, 2, 3, 4] and pend == [1, 1, 2, 2]
                         and all(y == par for y in s4[-1][5]) and nivel.postos(E['gente']['eu']).get('Força', 0) == 2 and not estado.valida(E))
        L.append(f"o item 4 (o Sanhudo, a Força): quatro subidas pela luta; a Força +{'/+'.join(map(str, forca))}, a conta {conta}, os pontos do par por pôr {pend}: "
                 f"{'sim' if ok['sanhudo'] else 'NÃO'}")
        # o Marcador leva a Afinidade; a segunda que a tabela não escreve (o Malheiro), a apagada e a classe só: nada vai ao tributo
        Em = _mundo_tributo(14, seg='marcador', voto2=None); a0 = Em['gente']['eu']['atributos']['Afinidade']; sm = _sobe_dias(Em, 2)
        ok['marcador'] = [x[2] - a0 for x in sm] == [0, 1] and [x[4] for x in sm] == [1, 2] and not estado.valida(Em)
        nada = []
        for nm_, Ex in (('o Malheiro', _mundo_tributo(14, seg='malheiro', voto2=None)), ('a apagada', cp.deepcopy(E0)), ('a classe só', _mundo_tributo(14, seg=None))):
            if nm_ == 'a apagada': _mestre(Ex, [['pessoa', 'eu', 'classe2', 'apaga', dict(dia=Ex['relogio']['dia'], motivo='a prova')]])
            fx = Ex['gente']['eu']['atributos']['Força']; sx = _sobe_dias(Ex, 2)
            nada.append(nivel.tributo_atributo(Ex['gente']['eu']) is None and all(x[4] is None for x in sx) and sx[-1][1] == fx and sx[-1][3] == 2
                        and all(y == par for y in sx[-1][5]) and not estado.valida(Ex))
        ok['nada'] = all(nada)
        # o teto 100: a Força em 100, o ponto do tributo fica no par do caminho (não se perde); a conta anda
        Et = _mundo_tributo(14, forca=100); st = _sobe_dias(Et, 2)
        ok['teto'] = st[-1][1] == 100 and [x[4] for x in st] == [1, 2] and st[-1][3] == 2 and all(y == par for y in st[-1][5]) and not estado.valida(Et)
        L.append(f"o Marcador leva a Afinidade (+{'/+'.join(str(x[2] - a0) for x in sm)}): {'sim' if ok['marcador'] else 'NÃO'}; o Malheiro de segunda, a segunda apagada e a "
                 f"classe só: nada ao tributo ({', '.join('sim' if x else 'NÃO' for x in nada)}); a Força em 100: o ponto fica no par ({'sim' if ok['teto'] else 'NÃO'})")
    finally: teste.secrets = s0
    falhas = [k for k, v in ok.items() if not v]
    return [("CL14 O TRIBUTO DA SEGUNDA CLASSE (Fase 4, os itens 3 e 4): a marca da cena (a luta e a obra) vai às assinaturas da classe mais usada nela (no empate, a primeira; a que não é "
             "assinatura, sempre; o feito não é cortado; com a segunda apagada ou uma classe só, nada sai); metade dos pontos de subida desde a segunda vai ao atributo dela (o "
             "Sanhudo, a Força; o Marcador, a Afinidade), primeiro e sozinho, e o que o teto não leva fica no par; a classe que a tabela não escreve, a apagada e a classe só: nada",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; {'; '.join(L)}", not falhas)]


# ---------- B0, B2, B3 ----------
def b0(n):
    """B0 A LUTA DE SEMPRE (fase 4): as lutas de hoje, sem nada novo (gente, bichos e magia, ao acaso, com semente fixa), no motor de antes da fase 4 (B0_REF) e no de agora,
    com a escada do medo ligada: iguais, dado por dado"""
    import provas
    aqui = os.path.dirname(os.path.abspath(__file__)); k = max(300, n // 10); tmp = tempfile.mkdtemp(prefix='m10_b0f4_')
    try:
        raiz = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=aqui, capture_output=True, text=True).stdout.strip()
        if not raiz: return [('B0 A LUTA DE SEMPRE (fase 4)', f'fora do git (sem o motor de antes, {B0_REF}): não conferido', False)]
        arq = subprocess.run(['git', 'archive', B0_REF, 'motor10'], cwd=raiz, capture_output=True)
        if arq.returncode: return [('B0 A LUTA DE SEMPRE (fase 4)', f'sem o motor de antes no git ({B0_REF}): não conferido', False)]
        subprocess.run(['tar', '-x', '-C', tmp], input=arq.stdout, check=True)
        script = os.path.join(tmp, 'b0_lutas.py'); open(script, 'w', encoding='utf-8').write(provas._B0_SCRIPT.replace("if hasattr(luta, 'ESCADA'): luta.ESCADA = False\n", ''))
        res = {}
        for nome_, pasta in (('antes', os.path.join(tmp, 'motor10')), ('agora', aqui)):
            sai = os.path.join(tmp, f'{nome_}.json')
            r = subprocess.run([sys.executable, script, pasta, str(k), sai], capture_output=True, text=True)
            if r.returncode: return [('B0 A LUTA DE SEMPRE (fase 4)', f'o motor {nome_} quebrou: {r.stderr[-300:]}', False)]
            res[nome_] = json.load(open(sai, encoding='utf-8'))
        dif = [a['i'] for a, b in zip(res['antes'], res['agora']) if a['h'] != b['h']]
    finally: shutil.rmtree(tmp, ignore_errors=True)
    return [(f'B0 A LUTA DE SEMPRE (fase 4): {k} lutas ao acaso sem nada novo (gente, bichos e magia), no motor de antes da fase 4 ({B0_REF}) e no de agora, com a escada do medo ligada: iguais, dado por dado',
             f'{k - len(dif)} de {k} lutas iguais, linha por linha' + (f'; DIFERENTES: {dif[:10]}' if dif else ''), not dif)]


# ---------- CL15 OS CONSERTOS DA REVISÃO (a assinatura fora da mãe; a linha do fim do ato) ----------
def _cl15_curtidor(seed):
    """o Curtidor sem forja (a mão de Leigo e o talento Negado na forja; o couro na mão de Treinado e Prodígio): a classe pela oferta e o aceito; o Ajuste Fino sobe só pelo
    jogo (o ajuste de couraças de couro Épicas, uma por ajuste; o dormir e o comer entre os blocos) até o grau que a Plena pede (o Perito: a Comum para nele). Antes do conserto,
    o caminho dele era a forja: a mão de Leigo não deixava passar do Adepto"""
    import provas_oficio as PO, oficio, talento
    s0 = teste.secrets; teste.secrets = _Dado(seed); R = {}
    try:
        E = PO.oficina_de_prova(seed, nivel=3, afinidade=70, mao=0, prata=3000); E['mundo']['meta'] = dict(nome='o mundo de prova')
        pecas = [item('armadura', 3, f'Couraça de prova {i + 1}', material='couro', dono='eu') for i in range(40)]
        estado.aplica(E, 'gera', [['pessoa', 'eu', 'maestria.couro', 'poe', 4], ['pessoa', 'eu', 'talento', 'poe', {'forja': -2, 'couro': 2}]] + [['item', 'nasce', x] for x in pecas],
                      onde='vila', texto='o mundo de prova: o couro sem a forja, e as couraças')
        quieto(estado.entrada, E, '4'); _da_classe(E, 'eu', 'curtidor'); n0 = len(E['_novos'])
        eu = lambda: E['gente']['eu']; gh = lambda: habilidade.grau_de((eu().get('habilidades') or {}).get('ajuste_fino') or {})
        alvo = min(TC.grau_degrau(TC.CLASSES['curtidor'], 'ajuste_fino', 2), habilidade.teto_de(eu(), 'ajuste_fino'))
        ids = sorted(k for k, it in E['itens']['itens'].items() if str(it.get('nome', '')).startswith('Couraça de prova')); k = 0
        while gh() < alvo and ids and k < 40:
            R_ = quieto(oficio.ajustar, E, 'eu', ids.pop(0)); v = 0
            while not R_['fim']:
                quieto(PO.repousa, E); v += 1; R_ = quieto(oficio.continua, E, 'eu')
                if v > 100: raise SystemExit('o ajuste não fecha')
            k += 1
        p = eu(); antes = talento.mao_no(p, 'forja') < H.MAO_DO_GRAU[3] and H.TETO_TALENTO.get(talento.grau(p, 'forja')) == TC.FIRMADA['grau']
        R = dict(ajustes=k, dia=E['relogio']['dia'], grau=gh(), alvo=alvo, caminho=habilidade.caminho_hab(p, 'ajuste_fino'), antes=antes, tipos=_tipos(E, n0), valida=estado.valida(E))
    finally: teste.secrets = s0
    return R


def _cl15_runeiro(seed):
    """o Runeiro sem forja (a mão de Leigo e o talento Negado na forja; o encanto na mão de Treinado e Prodígio): a classe pela oferta e o aceito; o Ler a Peça sobe só pelo jogo
    (quatro peças Épicas de Simão lidas por dia, e a Única dele quando as marcas do Mestre estão feitas: o feito de dureza 5) até o grau que a Plena pede (o Mestre). Antes do
    conserto, o caminho dele era a forja: a mão de Leigo e o Negado não deixavam passar do Adepto"""
    import provas_oficio as PO, provas_mundo as PM, talento
    s0 = teste.secrets; teste.secrets = _Dado(seed); R = {}
    try:
        E = PM.vila(seed, 3000); E['mundo']['meta'] = dict(nome='o mundo de prova')
        at = dict(Força=50, Agilidade=50, Vigor=60, Vontade=50, Percepção=50, Afinidade=70)
        estado.aplica(E, 'gera', [['pessoa', 'eu', 'maestria.encanto', 'poe', 4], ['pessoa', 'eu', 'talento', 'poe', {'forja': -2, 'encanto': 2}],
                                  ['pessoa', 'nasce', 'simao', dict(nome='Simão', nivel=40, atributos=at, lugar='vila', moedas=200, maestria={'forja': 6})]], onde='vila',
                      texto='o mundo de prova: o encanto sem a forja, e Simão')
        pecas = [item('arma', 3, f'Peça de Simão {i + 1}', familia='espada', dono='simao', feito_por='simao') for i in range(120)]
        pecas.append(item('arma', 4, 'A Única de Simão', familia='espada', dono='simao', feito_por='simao'))
        estado.aplica(E, 'gera', [['item', 'nasce', x] for x in pecas], onde='vila', texto='as peças de Simão')
        quieto(estado.entrada, E, '4'); _da_classe(E, 'eu', 'runeiro'); n0 = len(E['_novos'])
        eu = lambda: E['gente']['eu']; rl = lambda: (eu().get('habilidades') or {}).get('ler_peca') or {}; gh = lambda: habilidade.grau_de(rl())
        alvo = min(TC.grau_degrau(TC.CLASSES['runeiro'], 'ler_peca', 2), habilidade.teto_de(eu(), 'ler_peca'))
        ids = sorted(k for k, it in E['itens']['itens'].items() if it.get('dono') == 'simao' and it.get('cat') == 3)
        unica = next(k for k, it in E['itens']['itens'].items() if it.get('nome') == 'A Única de Simão'); dias = lidas = 0
        while gh() < alvo and dias < 60:
            dia = E['relogio']['dia']
            if unica and rl().get('marcas', 0) >= habilidade.pede_marcas(eu(), 'ler_peca', 4): quieto(habilidade.le, E, 'eu', unica); unica = None; lidas += 1
            for _ in range(4):
                if ids: quieto(habilidade.le, E, 'eu', ids.pop(0)); lidas += 1
            while E['relogio']['dia'] == dia: quieto(PO.repousa, E)
            dias += 1
        p = eu(); antes = talento.mao_no(p, 'forja') < H.MAO_DO_GRAU[3] and H.TETO_TALENTO.get(talento.grau(p, 'forja')) == TC.FIRMADA['grau']
        R = dict(dias=dias, lidas=lidas, dia=E['relogio']['dia'], grau=gh(), alvo=alvo, caminho=habilidade.caminho_hab(p, 'ler_peca'), feitos=len(rl().get('feitos') or []),
                 antes=antes, tipos=_tipos(E, n0), valida=estado.valida(E))
    finally: teste.secrets = s0
    return R


def _cli(arq, args):
    """(SÓ NO BANCO) o comando rodado como da mesa (`python3 ARQ ARGS`), no mesmo processo (o que o banco pôs à mão vale nele): a saída inteira"""
    import runpy, signal
    sg = signal.getsignal(signal.SIGPIPE) if hasattr(signal, 'SIGPIPE') else None; velho = sys.argv; sys.argv = [arq] + list(args); buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            try: runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), arq), run_name='__main__')
            except SystemExit: pass
    finally:
        sys.argv = velho
        if sg is not None: signal.signal(signal.SIGPIPE, sg)
    return buf.getvalue()


def _cl15_ditos():
    """a linha do fim do ato (O MUNDO RECONHECE) no comando que anda o tempo e não fecha com a última linha: a viagem (`viagem.py ir`, como da mesa, num mundo gerado de prova,
    na estrada sem bando), com o fim do ato posto à mão (SÓ NO BANCO: a oferta que abriria, uma vez); a frente investigada e a lição e o estudo da classe dizem a mesma linha no
    fim do comando (o código deles)"""
    import provas_regiao as PR, regiao, tabelas_regiao as TR
    d = tempfile.mkdtemp(prefix='m10_cl15_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    real = classe.fim_do_ato; linha = 'O MUNDO RECONHECE A PROVA: a linha do fim do ato'; ditas = []; base, bicho = dict(TR.VIAGEM['base']), TR.VIAGEM['bicho']
    try:
        E = PR.com_personagem(PR.mundo(2)); lid = E['gente']['eu']['lugar']; e, o = regiao.estradas(E, lid)[0]
        estado.aplica(E, 'mestre', [['lugar', e, 'bando', 'poe', 0], ['lugar', e, 'passa', 'poe', None]], texto='a estrada sem bando (a prova)'); estado.grava(E)
        TR.VIAGEM['base'] = {1: 0.0, 2: 0.0, 3: 0.0}; TR.VIAGEM['bicho'] = 0.0
        classe.fim_do_ato = lambda E_, quem=None, degrau=False: [] if ditas else (ditas.append(1) or [linha])
        out = _cli('viagem.py', ['ir', o]); E2 = estado.carrega()
        chegou = E2['gente']['eu']['lugar'] == o
    finally:
        classe.fim_do_ato = real; TR.VIAGEM['base'] = base; TR.VIAGEM['bicho'] = bicho
        shutil.rmtree(d, ignore_errors=True)
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
    codigo = {f: 'ato.ditos(E)' in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f), encoding='utf-8').read() for f in ('frentes.py', 'classe.py', 'viagem.py')}
    linhas = out.rstrip().splitlines()
    return dict(viagem=bool(linhas) and linhas[-1] == linha and out.count(linha) == 1, chegou=chegou, codigo=codigo)


def cl15(n):
    A = _cl15_curtidor(1500); B = _cl15_runeiro(1510); C = _cl15_ditos()
    fora = sorted((set(A['tipos']) | set(B['tipos'])) & set(FORA_DO_JOGO))
    ok = (A['grau'] >= A['alvo'] == 3 and A['caminho'] == 'couro' and A['antes'] and B['grau'] >= B['alvo'] == 4 and B['caminho'] == 'encanto' and B['feitos'] >= 1 and B['antes']
          and not fora and not A['valida'] and not B['valida'] and C['viagem'] and C['chegou'] and all(C['codigo'].values()))
    s_ = lambda b: 'sim' if b else 'NÃO'
    return [("CL15 OS CONSERTOS DA REVISÃO (Fase 4): a assinatura cujo caminho do catálogo não é mãe da classe segue a mãe dela: o Curtidor e o Runeiro sem forja (a mão de Leigo e "
             "o Negado nela) sobem o Ajuste Fino e o Ler a Peça só pelo jogo ao grau que a Plena pede; e a linha do fim do ato (O MUNDO RECONHECE) sai no fim da viagem, da frente e "
             "da lição",
             f"o Curtidor: o Ajuste Fino no {H.GRAUS[A['grau']]} (a Plena pede o {H.GRAUS[A['alvo']]}) depois de {A['ajustes']} ajustes (Dia {A['dia']}), pelo caminho {A['caminho']} "
             f"(pela forja, parava no Adepto: {s_(A['antes'])}) · o Runeiro: o Ler a Peça no {H.GRAUS[B['grau']]} (a Plena pede o {H.GRAUS[B['alvo']]}) em {B['dias']} dias, {B['lidas']} "
             f"peças lidas, {B['feitos']} feito (Dia {B['dia']}), pelo caminho {B['caminho']} (pela forja, parava no Adepto: {s_(B['antes'])}) · os eventos depois da classe: "
             f"{', '.join(sorted(set(A['tipos']) | set(B['tipos'])))}; fora do jogo: {', '.join(fora) if fora else 'nenhum'}; o estado inteiro: {s_(not A['valida'] and not B['valida'])} · "
             f"a viagem (viagem.py ir, como da mesa) diz a linha do fim do ato no fim, uma vez: {s_(C['viagem'])} (chegou: {s_(C['chegou'])}); no código da frente, da classe e da "
             f"viagem: {', '.join(f for f, v in C['codigo'].items() if v) or 'nenhum'}", ok)]


OBRA = (('malhador', {}), ('temperador', {}), ('temperador', dict(fora=True)), ('marcador', {}), ('mestre_molde', {}))


def b2(n):
    import oficio, provas_dons as PD, tabelas_oficio as O
    dif = 0.0; casos = 0
    confs = [dict(prumo=p) for p in range(1, O.PRUMO_MAX + 1)] + [dict(tempera=t) for t in (1, 2, 3)] + [dict(molde_cat=c) for c in range(6)]
    confs += [dict(prumo=p, tempera=3, molde_cat=c) for p in (2, 5) for c in (0, 3)] + [dict(lastro=True, prumo=p) for p in (3, 5)] + [dict(prumo=5, tempera=3, lastro=True, fagulha=True)]
    for soma in range(-10, 201, 3):                 # a régua: o prumo, a têmpera e o molde de todas as classes de ofício ligadas (e o lastro da Primordial; tudo junto, a Mítica)
        for teto in range(0, 6):
            ref = oficio.dist_valor(soma, teto)
            for kw in confs:
                d = oficio.dist_efeitos(soma, teto, **kw); cat = {}
                for k, q in d.items(): cat[k[0]] = cat.get(k[0], 0) + q
                dif = max(dif, max(abs(cat.get(c, 0) - ref.get(c, 0)) for c in set(cat) | set(ref))); casos += 1
    iguais = 0; vez = 0; prumos = set(); foras = 0
    for k, op in OBRA:                              # a conta de verdade (oficio.valor) com a classe e sem ela: o mesmo total, o mesmo teto, as mesmas chances
        for mao, afin, cat in ((4, 60, 1), (6, 80, 2), (8, 100, 3)):
            E0 = PD._vila(1); PD._ferreiro(E0, mao, afin); E1 = PD._vila(1); PD._ferreiro(E1, mao, afin)
            _da_classe(E1, 'eu', k)
            if op.get('fora'):                      # (SÓ NO BANCO) a casa dele tem sede longe daqui: fora da própria oficina
                E1['mundo'].setdefault('casas', {})['cx_banco'] = dict(nome='a casa de prova', sede='longe', viva=True); E1['gente']['eu']['casa'] = 'cx_banco'
            c0 = oficio.valor(E0, 'eu', cat); c1 = oficio.valor(E1, 'eu', cat); vez += 1; prumos.add((c1.get('fx') or {}).get('prumo', 0))
            foras += bool(op.get('fora')) and bool((classe.oficio_classe(E1, 'eu', 'forja', cat) or {}).get('fora'))
            iguais += c0['soma'] == c1['soma'] and c0['teto'] == c1['teto'] and c0['chances'] == c1['chances']
    return [("B2 A CATEGORIA NÃO MUDA (as classes de ofício): com o prumo, a têmpera e o molde de todas as classes de ofício ligadas (a fraqueza do Temperador, a Mítica, a Primordial), a chance de cada categoria igual à do dist_valor (soma −10 a 200, teto 0 a 5; diferença até 1e−12, sem exceção); na conta de verdade, o mesmo total, o mesmo teto, as mesmas chances",
             f"{casos} casos da régua: a diferença máxima {dif:.1e} · a conta de verdade com a classe (o Malhador, o Temperador na oficina e fora dela, o Marcador, o Mestre de Molde; o prumo {', '.join(str(x) for x in sorted(prumos))}): "
             f"igual à sem a classe em {iguais} de {vez} (o Temperador fora da oficina visto em {foras} de 3)", dif <= 1e-12 and iguais == vez and foras == 3)]


def b3(n):
    tudo = dict(k='legatario', topo=True, fam='martelo', propria=True, cheio=True, dom=gd('martelo'), dom_raro='peso_mao', vont=100)
    V = (('o Legatário no topo e o Sanhudo de segunda, a Roda e as comuns Trunfos, Golpe de Quebra e Tranco', dict(tudo, seg='sanhudo', comuns=dict(trunfos=5, golpe_quebra=5, tranco=5))),
         ('o Legatário no topo e o Malheiro de segunda, a Roda e as comuns Sanha, Tranco e Rito da Veia', dict(tudo, seg='malheiro', comuns=dict(sanha=5, tranco=5, rito_veia=5))))
    specs = [dict(com=dict(k='legatario', topo=True, fam='martelo', propria=True, vont=100), sem=dict(fam='martelo', cat=R + 1, vont=100), n=n)]
    for _, v in V:
        specs += [dict(com=v, sem=dict(fam='martelo', cat=R + 1, vont=100), n=n, peso3=True), dict(com=v, sem=dict(fam='martelo', cat=R + 2, vont=100), n=n, peso3=True)]
    res = [50 - x for x in pool(specs, 73000)]; so = res[0]; um = min(res[1::2]); dois = min(res[2::2])
    det = ' · '.join(f"{nm}: o Épico vence {_p(res[1 + 2 * i])}, o Único {_p(res[2 + 2 * i])}" for i, (nm, _) in enumerate(V))
    return [(f"B3 O ITEM DECIDE (fase 4, todos juntos): as peças Raras com os efeitos cheios, três habilidades comuns no Grão-Mestre, o Peso cheio e o Grande Dom, a Lendária no topo e uma segunda: um sistema sozinho, o de cima vence 60%; todos juntos, 35% ou mais; contra o conjunto DUAS acima, 85% ou mais ({n} lutas por linha)",
             f"um sistema sozinho (a Lendária no topo) contra o conjunto Épico: o Épico vence {_p(so)} · todos juntos, no pior: o Épico vence {_p(um)}, o Único {_p(dois)} ({det})", so >= 60 and um >= 35 and dois >= 85)]


METAS = (('B0', b0), ('CL1', cl1), ('CL2', cl2), ('CL3', cl3), ('CL4', cl4), ('CL5', cl5), ('CL6', cl6), ('CL7', cl7), ('CL8', cl8), ('CL9', cl9), ('CL10', cl10), ('CL11', cl11),
         ('CL12', cl12), ('CL13', cl13), ('CL14', cl14), ('CL15', cl15), ('B2', b2), ('B3', b3))


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    n = next((int(x.split('=', 1)[1]) for x in a if x.startswith('N=')), None) or next((int(x) for x in a if x.isdigit()), N_PADRAO)
    so = next((x.split('=', 1)[1].split(',') for x in a if x.startswith('so=')), None)
    os.environ['MOTOR10_MUNDO'] = tempfile.mkdtemp(prefix='m10_classes_')          # os mundos de prova: numa pasta de rascunho (nada toca um save de verdade)
    print(f'BANCO DAS CLASSES (a parte 2, fase 4: B0, B2, B3, CL1 a CL15) · {n} lutas por linha (decidido antes de ver o resultado)\n', flush=True)
    ok = tot = nao = 0
    for nome_, f in METAS:
        if so and nome_ not in so: continue
        try: res = quieto(f, n) if nome_ != 'CL1' else f(n)
        except (SystemExit, Exception) as e:
            import traceback; res = [(f'{nome_}', f'A PROVA QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()}', False)]
        for nm, deu, passa in res:
            if passa is None: nao += 1; print(f"  ----   {nm}: {deu}", flush=True); continue          # não medida: não conta como falha
            ok += passa; tot += 1; print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f'\n{ok} de {tot} metas passam; {nao} não medidas.')
    return ok == tot


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
