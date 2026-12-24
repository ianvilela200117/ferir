#!/usr/bin/env python3
"""provas_dons.py — MOTOR 10, A PARTE 2, FASE 3: O BANCO DOS DONS E DO NÍVEL (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 10, as metas DN1 a DN8 e NV1 a NV6, e B0,
B2, B3; a variante A do nível, a resposta 3a).

As lutas são as do banco (o duelo de iguais: nível 50, a mão típica do nível, tudo Raro, começando perto; espelhado: metade com o dom no lado A, metade no B), com semente
própria por linha, rodadas num pool de processos (a mesma semente dá a mesma linha). Os mundos são de prova (provas_mundo.vila, numa pasta de rascunho): nada toca um save de
verdade. O B1 (o ano) é o provas_ano, que o provas_mundo roda.
  B0 A LUTA DE SEMPRE: as mesmas lutas ao acaso, sem nada novo, no motor de antes desta fase (o commit B0_REF, tirado do git) e no de agora: iguais, dado por dado.
  B2 A CATEGORIA NÃO MUDA · B3 O ITEM DECIDE
  DN1 O DOM DE NASCENÇA · DN2 O DOM DE FEITO · DN3 A JURA · DN4 O PÉ SALVA, NÃO VENCE · DN5 O QUE CRESCE TEM TETO · DN6 A SORTE DE NASCER E O DESPERTAR · DN7 O ESCONDIDO SE MOSTRA
  · DN8 O FEITO PRIMEIRO · NV1 O RITMO · NV2 O MUNDO FAZ SENTIDO · NV3 A SUBIDA NÃO VENCE O ITEM · NV4 OS PONTOS · NV5 A LENDÁRIA NÃO SOBE · NV6 A LEI DO VALOR VÊ TUDO O QUE ELE SOBE (o Dia 310: antes, "a escada não anda")
  (o conserto da fase 3) DN9 O FARDO SE PAGA (o Sangue Largo de quem trabalha a jornada) · DN10 OS VÍCIOS DE LUTA (três juntos, até +5)

Uso: python3 provas_dons.py [N] [so=DN1,NV3]      N = lutas por linha (padrão 4.000: o do desenho, ±1,6); as outras metas escalam com ele (as de contagem têm o tamanho do contrato)
"""
import contextlib, io, json, os, random, shutil, subprocess, sys, tempfile
import luta
import tabelas as T
import tabelas_talento as TT
import tabelas_dons as TD
import tabelas_oficio as O
import estado, dons, nivel
from pessoas import padrao, veste
from itens import item

B0_REF = '3afa184'          # o commit do motor de antes da fase 3 (as fases 1a, 1b e 2 juntadas): o B0 roda as mesmas lutas nele e no de agora
R = 2                       # Raro
FOLGA = 1.6                 # a folga do dom de nascença sobre o Grande Dom no mesmo cenário (o desenho: "até o Grande Dom no mesmo cenário, +1,6")
NIVEIS = (10, 20, 50, 150)
FAM = 'espada'


def _f(x): return f'{x:+.1f}'.replace('.', ',')
def _p(x): return f'{x:.1f}%'.replace('.', ',')


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def gd(fam=FAM): return {TT.caminho_de(fam): 2}          # o Grande Dom da arma (+2 no acerto, +1 na Defesa): a régua de um grau (7.1)


# ---------- quem luta no banco ----------
def gente(nome, nivel=50, cat=R, arm=None, fam=FAM, esc=True, sl=False, mais_at=None, base_nivel=None, propria=False, nua=False, mago=None, **kw):
    """um lutador do banco: o padrao do nível, vestido (a arma e a malha da categoria; o escudo, se a arma é de uma mão). `sl`: o Sangue Largo de quem nasce (os pontos do nível
    que já tem, até +20); `mais_at`: pontos de subida postos à mão; `base_nivel`: os atributos de outro nível (o 5 que subiu até o 40 com os pontos postos à mão); `propria`: a arma é
    da própria forja (a Mão que Fez); `nua`: sem arma (o Punho de Malho); `mago`: os feitiços de quem lança (o arcano, com o cajado da categoria)"""
    if mago:
        p = padrao(nome, nivel, molde='mago', maestria={'arcano': 6, 'cajado': 2}, feiticos=list(mago), tradicao='arcano', **kw)
        return veste(p, armadura=('couro', R if arm is None else arm), foco=('cajado', cat))
    p = padrao(nome, base_nivel or nivel, **kw)
    if base_nivel: p['nivel'] = nivel
    if mais_at: p['atributos'] = {a: v + mais_at.get(a, 0) for a, v in p['atributos'].items()}
    if sl:
        m = dons.sangue_nasce(p); p['atributos'] = {a: v + m.get(a, 0) for a, v in p['atributos'].items()}
    a = cat if arm is None else arm
    e = a if (esc and not nua and T.FAMILIAS[fam]['maos'] == 1) else None
    if propria: p['id'] = nome
    arma = None if nua else item('arma', cat, familia=fam, feito_por=nome) if propria else (fam, cat)
    return veste(p, arma=arma, armadura=('malha', a), escudo=e)


def _lados(spec, quem):
    """os lutadores de um lado da linha (`quem`: 'com' ou 'sem'): no duelo, um; no 3 contra 3, o primeiro leva o que a linha mede"""
    nv = spec.get('nivel_' + quem, spec.get('nivel', 50)); kw = {**(spec.get('base') or {}), **(spec.get(quem) or {})}
    if spec.get('cena') == 'tres': return [gente(f'{quem}1', nv, **kw)] + [gente(f'{quem}{i}', nv, **(spec.get('base') or {})) for i in (2, 3)]
    return [gente(quem, nv, **kw)]


def _prep(S, spec):
    """o que a linha põe na luta montada: o Peso cheio (o pior acúmulo), a masmorra (o que Voltou do Fundo)"""
    if spec.get('peso3'):
        for f in S['L']:
            if (f.get('dons') or {}).get('raro') == 'peso_mao': f['peso'] = TD.PESO['max']
    if spec.get('masmorra'): S['masmorra'] = 'm'
    if spec.get('caido3'):                          # o cenário da Última Guarda: o terceiro de cada lado já caiu (firme no chão: não morre), e a jura vale a luta inteira
        for f in S['L']:
            if f['nome'].endswith('3'): f['estado'] = 'caido'; f['pv'] = min(f['pv'], 0); f['chao'] = True; f['morte'][0] = 3


def _vence(spec, com_em, seed, n):
    """a vitória de quem tem (o lado 'com'), com ele no lado `com_em`; o empate e o impasse valem meio"""
    luta.semente(seed); v = 0.0
    kw = dict(inicio=spec.get('inicio', 'perto'), tempo=list(spec.get('tempo') or []))
    if spec.get('cena') == 'surpresa': kw['surpresa'] = com_em                  # o surpreendido é quem tem (o Sono de Lebre: nunca é surpreendido)
    for _ in range(n):
        A, B = (_lados(spec, 'com'), _lados(spec, 'sem')) if com_em == 'A' else (_lados(spec, 'sem'), _lados(spec, 'com'))
        S = luta.nova(A, B, quieto=True, **kw); _prep(S, spec); luta.corre(S)
        v += 1 if S['fim'] == com_em else 0 if S['fim'] in ('A', 'B') else 0.5
    return v / max(1, n)


def _pontos(spec):
    """os pontos de vitória de quem tem (espelhado: metade no lado A, metade no B) − 50"""
    n = spec['n']; s = spec['seed']
    return 100 * (_vence(spec, 'A', s, n // 2) + _vence(spec, 'B', s + 7919, n - n // 2)) / 2 - 50


def _fuga(spec):
    """(DN4) o lado A recua (desde o começo, ou quando passa de metade do PV): quanto sai da luta, quanto cai ou morre, quanto vence"""
    luta.semente(spec['seed']); c = dict(saiu=0, caiu=0, venceu=0); n = spec['n']; vira = spec.get('vira')
    for _ in range(n):
        A = _lados(spec, 'com'); B = _lados(spec, 'sem'); S = luta.nova(A, B, quieto=True, inicio='perto'); a = S['L'][0]
        if vira is None: S['ordens']['grupo'] = 'recuar'
        S['comecou'] = True
        while not S['fim']:
            if not S['fila'] and S['r'] >= T.MAX_RODADAS: break
            luta.passo(S)
            if vira is not None and a['estado'] == 'pe' and a['pv'] < a['pvmax'] * vira: S['ordens']['grupo'] = 'recuar'
        if not S['fim']: S['fim'] = 'empate'
        luta._fecha_luta(S)
        if a['estado'] == 'saiu': c['saiu'] += 1
        elif a['estado'] in ('caido', 'morto'): c['caiu'] += 1
        if S['fim'] == 'A': c['venceu'] += 1
    return {k: 100 * v / max(1, n) for k, v in c.items()}


def _delta(spec):
    """os pontos que o dom dá contra um outro que não é o gêmeo (o mago de fogo): a vitória de quem tem menos a de quem não tem, contra o mesmo"""
    n = spec['n']; v = {}
    for quem in ('com', 'sem'):
        luta.semente(spec['seed']); w = 0.0
        for _ in range(n):
            S = luta.nova([gente(quem, spec.get('nivel', 50), **(spec.get(quem) or {}))], [gente('mago', spec.get('nivel', 50), mago=spec['contra'])], quieto=True, inicio=spec.get('inicio', 'perto'))
            luta.corre(S); w += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
        v[quem] = w / max(1, n)
    return 100 * (v['com'] - v['sem'])


def _roda(spec): return {'pontos': _pontos, 'fuga': _fuga, 'delta': _delta}[spec.get('tipo', 'pontos')](spec)


def pool(specs, seed0):
    """roda as linhas num pool de processos (cada uma com a sua semente: seed0 + 1000 × a posição, ou a que a linha traz: a mesma semente para o dom e o Grande Dom do mesmo
    cenário, os dados comuns que tiram da diferença o sorteio que as duas linhas dividem); devolve os resultados na mesma ordem"""
    specs = [dict(s, seed=seed0 + 1000 * s['seed_k'] if 'seed_k' in s else seed0 + 1000 * i) for i, s in enumerate(specs)]
    w = max(1, min(4, os.cpu_count() or 1, len(specs)))
    if w == 1: return [_roda(s) for s in specs]
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(max_workers=w) as ex: return list(ex.map(_roda, specs))


# ---------- DN1 O DOM DE NASCENÇA ----------
RAROS_LUTA = (('sangue_largo', 'duelo'), ('sangue_largo_fv', 'duelo'), ('peso_mao', 'tecnica'), ('peso_mao', 'roda1'), ('peso_mao', 'roda2'), ('peso_mao', 'trunfos2'), ('peso_mao', 'trunfos3'),
              ('couro_bigorna', 'duelo'), ('osso_duro', 'duelo'), ('peito_carvalho', 'duelo'), ('folego_mula', 'duelo'), ('sangue_quente', 'duelo'), ('sono_lebre', 'surpresa'), ('olho_gato', 'escuro'),
              ('voz_comando', 'tres'))
FORA_DA_META = (('peso_mao', 'trunfos5'),)      # (o conserto da fase 3) medido e mostrado, fora da meta: o ABERTO de 12.5 (os Trunfos do Grão-Mestre, três dados, no nível 150)
CENAS = {'duelo': {}, 'tecnica': dict(base=dict(habilidades={'corte_fundo': 1})), 'surpresa': dict(cena='surpresa'), 'escuro': dict(tempo=['escuro']), 'tres': dict(cena='tres'),
         'roda1': dict(base=dict(habilidades={'roda': 1}, fam='maça')), 'roda2': dict(base=dict(habilidades={'roda': 2}, fam='maça')),
         'trunfos2': dict(base=dict(habilidades={'trunfos': 2})), 'trunfos3': dict(base=dict(habilidades={'trunfos': 3})), 'trunfos5': dict(base=dict(habilidades={'trunfos': 5}))}
CENA_DIZ = {'duelo': 'o duelo', 'tecnica': 'os dois com o Corte Fundo (Aprendiz)', 'surpresa': 'surpreendido', 'escuro': 'no escuro', 'tres': 'no 3 contra 3',
            'roda1': 'os dois com a Roda do Aprendiz e maça', 'roda2': 'os dois com a Roda do Adepto e maça', 'trunfos2': 'os dois com os Trunfos do Adepto',
            'trunfos3': 'os dois com os Trunfos do Perito', 'trunfos5': 'os dois com os Trunfos do Grão-Mestre'}
_DN1 = {}


def _fam_cena(c): return (CENAS[c].get('base') or {}).get('fam', FAM)


def _raro_kw(k, nv=50):
    """o lado que tem o dom: o Sangue Largo pelo molde de quem nasce, ou (sangue_largo_fv, o pior que o par e a metade deixam) metade na Força e metade no Vigor, até +20"""
    if k == 'sangue_largo': return dict(dom_raro=k, sl=True)
    if k == 'sangue_largo_fv':
        m = min(TD.SANGUE_TETO, max(0, nv - 1)); return dict(dom_raro='sangue_largo', mais_at={'Força': m - m // 2, 'Vigor': m // 2})
    return dict(dom_raro=k)


def _nome_dn1(k): return 'o Sangue Largo (metade Força, metade Vigor)' if k == 'sangue_largo_fv' else dons.nome_raro(k)


def dn1(n):
    """DN1: cada dom raro de luta, nos níveis 10, 20, 50 e 150, no cenário dele, contra o Grande Dom no mesmo cenário (+1,6 de folga). (O conserto da fase 3) o Peso da Mão no pior
    cenário que se joga (o Corte Fundo, a Roda do Aprendiz e do Adepto com maça, os Trunfos do Adepto e do Perito) e o Sangue Largo também no pior que o par e a metade deixam; os
    Trunfos do Grão-Mestre vão à parte (fora da meta: o ABERTO de 12.5)"""
    todas = RAROS_LUTA + FORA_DA_META; cenas = sorted({c for _, c in todas}); specs = []; chaves = []; sk = {}
    for nv in NIVEIS:
        for c in cenas: sk[(c, nv)] = len(sk); specs.append(dict(CENAS[c], nivel=nv, com=dict(dom=gd(_fam_cena(c))), n=n, seed_k=sk[(c, nv)])); chaves.append(('gd', c, nv))
        for k, c in todas: specs.append(dict(CENAS[c], nivel=nv, com=_raro_kw(k, nv), n=n, seed_k=sk[(c, nv)])); chaves.append((k, c, nv))
    res = dict(zip(chaves, pool(specs, 31000))); _DN1.update(res)
    linhas = []; ok = True; fora = []
    for k, c in todas:
        vs = [(nv, res[(k, c, nv)], res[('gd', c, nv)]) for nv in NIVEIS]; bom = all(x <= g + FOLGA for _, x, g in vs)
        txt = f"{_nome_dn1(k)} ({CENA_DIZ[c]}): " + ' · '.join(f"{nv}: {_f(x)} (GD {_f(g)})" for nv, x, g in vs) + ('' if bom else ' ACIMA')
        if (k, c) in FORA_DA_META: fora.append(txt); continue
        ok = ok and bom; linhas.append(txt)
    return [(f"DN1 O DOM DE NASCENÇA: cada dom raro de luta, nos níveis 10, 20, 50 e 150, no cenário dele (o Peso no pior que se joga), até o Grande Dom no mesmo cenário +{str(FOLGA).replace('.', ',')} ({n} lutas por linha, espelhadas)",
             ' | '.join(linhas) + (' || FORA DA META (o ABERTO de 12.5, o Mestre decide): ' + ' | '.join(fora) if fora else ''), ok)]


# ---------- DN2 O DOM DE FEITO ----------
FEITOS_LUTA = (('mao_que_fez', dict(com=dict(dons_feito=['mao_que_fez'], propria=True)), 'o duelo, com a arma da própria forja'),
               ('ferro_nao_matou', dict(com=dict(dons_feito=['ferro_nao_matou'])), 'o duelo'),
               ('voz_dobra', dict(cena='tres', com=dict(dons_feito=['voz_dobra'])), 'no 3 contra 3'),
               ('maos_puxam', dict(cena='tres', com=dict(dons_feito=['maos_puxam'])), 'no 3 contra 3'),
               ('punho_malho', dict(com=dict(dons_feito=['punho_malho'], nua=True), sem=dict(fam='maça')), 'de mãos nuas contra a maça Rara'),
               ('voltou_fundo', dict(com=dict(dons_feito=['voltou_fundo']), tempo=['escuro'], masmorra=True), 'no escuro da masmorra'),
               ('lambido_fogo', dict(tipo='delta', com=dict(dons_feito=['lambido_fogo']), contra=['lança-de-fogo', 'bola-de-fogo']), 'contra o mago de fogo'))
DOM4 = 19.5                 # o dom +4 (dois graus): 69,5%, o teto do dom de feito (7.1)


def dn2(n):
    specs = [dict(s, nivel=50, n=n) for _, s, _ in FEITOS_LUTA]; res = pool(specs, 32000)
    ok = all(x <= DOM4 for x in res)
    return [(f"DN2 O DOM DE FEITO: cada dom de feito de luta, no cenário dele, até o dom +4 (69,5%: {_f(DOM4)}); medido no desenho: a Mão que Fez 57,8% ({n} lutas por linha)",
             ' · '.join(f"{dons.nome_feito(k)} ({d}): {_f(x)}" for (k, _, d), x in zip(FEITOS_LUTA, res)), ok)]


# ---------- DN3 A JURA ----------
JURAS_LUTA = (('mao_certa', {}, 'duelo'), ('corpo_pedra', {}, 'duelo'), ('ultima_guarda', dict(cena='tres', caido3=True), 'caido'),
              ('sangue_feitico', dict(com=dict(mago=['seta', 'lança-de-fogo']), sem=dict(mago=['seta', 'lança-de-fogo'])), 'mago'))
CENA_DIZ['caido'] = 'o 3 contra 3 com um caído de cada lado (o cenário dela)'


def dn3(n):
    specs = []
    for k, s, c in JURAS_LUTA:
        sp = dict(s, nivel=50, n=n); sp['com'] = dict(sp.get('com') or {}, juramento={'chave': k}); specs.append(sp)
    specs.append(dict(nivel=50, n=n, com=dict(mago=['seta', 'lança-de-fogo'], dom={'arcano': 2}), sem=dict(mago=['seta', 'lança-de-fogo'])))     # o Grande Dom do mago (o cenário da jura dele)
    specs.append(dict(cena='tres', caido3=True, nivel=50, n=n, com=dict(dom=gd())))                                                                # o Grande Dom no cenário da Última Guarda
    if ('gd', 'duelo', 50) not in _DN1: specs.append(dict(nivel=50, n=n, com=dict(dom=gd())))
    res = pool(specs, 33000); j = len(JURAS_LUTA); juras = res[:j]
    gds = dict(duelo=_DN1.get(('gd', 'duelo', 50), res[j + 2] if len(res) > j + 2 else None), mago=res[j], caido=res[j + 1])
    linhas = []; ok = True
    for (k, _, c), x in zip(JURAS_LUTA, juras):
        bom = 3 <= x <= gds[c] + FOLGA; ok = ok and bom
        linhas.append(f"{dons.nome_jura(k)} ({CENA_DIZ.get(c, 'mago contra mago')}): {_f(x)} (GD {_f(gds[c])})" + ('' if bom else ' FORA'))
    # a ordem que a quebraria: a luta PARA e pergunta (nunca recusa); "quebro" segue, e a jura quebra QUANDO O RECUO ACONTECE (o conserto); o robô nunca a quebra
    luta.semente(3303)
    S = luta.nova([gente('Teo', 50, juramento={'chave': 'corpo_pedra'}, controla=True)], [gente('Ari', 50)], quieto=True, inicio='perto')
    try: luta.ordem(S, 'Teo: recuar'); para = None
    except SystemExit as e: para = str(e)
    pergunta = bool(para) and 'A luta para e pergunta' in para and 'quebra' in para
    try:
        luta.ordem(S, 'Teo: recuar quebra'); t = S['L'][0]; pende = t.get('jura_pende') == 'recuar' and not t.get('jura_quebrou')
        S['comecou'] = True
        for _ in range(40):
            if S['fim'] or t.get('jura_quebrou'): break
            luta.passo(S)
        segue = pende and t.get('jura_quebrou') == 'recuar'
    except SystemExit: segue = False
    S3 = luta.nova([gente('Teo', 50, juramento={'chave': 'corpo_pedra'}, controla=True)], [gente('Ari', 50)], quieto=True, inicio='perto')
    luta.ordem(S3, 'Teo: recuar quebra'); luta.ordem(S3, 'Teo: atacar'); troca = not S3['L'][0].get('jura_pende') and not S3['L'][0].get('jura_quebrou')      # trocou antes de agir: a jura fica
    S2 = luta.nova([gente('Teo', 50, juramento={'chave': 'corpo_pedra'})], [gente('Ari', 50)], quieto=True, inicio='perto'); S2['ordens']['grupo'] = 'recuar'
    robo = luta._ordem_de(S2, S2['L'][0]) is None
    S4 = luta.nova([gente('Teo', 50, juramento={'chave': 'corpo_pedra'}), gente('Lia', 50)], [gente('Ari', 50)], quieto=True, inicio='perto')      # a ordem do grupo com um aliado que jurou
    try: luta.ordem(S4, 'grupo: recuar'); g_para = None
    except SystemExit as e: g_para = str(e)
    luta.ordem(S4, 'grupo: recuar fica'); fica = luta._ordem_de(S4, S4['L'][0]) is None and luta._ordem_de(S4, S4['L'][1]) == 'recuar'
    luta.ordem(S4, 'grupo: recuar quebra'); quebra_g = luta._ordem_de(S4, S4['L'][0]) == 'recuar' and S4['L'][0].get('jura_pende') == 'recuar'
    grupo = bool(g_para) and 'para e pergunta' in g_para and fica and quebra_g
    # (a conferência do Dia 59) a ordem de render-se: quem jurou o Corpo de Pedra ("nunca se rende") para e pergunta; com `quebra`, rende-se já (antes de qualquer um agir) e a jura quebra; a um bicho, ninguém se rende
    S5 = luta.nova([gente('Teo', 50, juramento={'chave': 'corpo_pedra'}, controla=True)], [gente('Ari', 50)], quieto=True, inicio='perto')
    try: luta.ordem(S5, 'Teo: render'); r_para = None
    except SystemExit as e: r_para = str(e)
    luta.ordem(S5, 'Teo: render quebra'); S5['comecou'] = True; luta.passo(S5); t5 = S5['L'][0]
    import bichos
    S6 = luta.nova([gente('Teo', 50, controla=True)], [bichos.bicho('lobo')], quieto=True, inicio='perto')
    try: luta.ordem(S6, 'Teo: render'); r_bicho = False
    except SystemExit as e: r_bicho = 'bicho' in str(e)
    render = bool(r_para) and 'para e pergunta' in r_para and t5['estado'] == 'rendido' and t5.get('jura_quebrou') == 'render' and S5['fim'] == 'B' and S5['r'] == 0 and r_bicho
    # (a conferência do Dia 59) a Mão no Rito não devolve, do longo perdido, a Mana que o feitiço pago com o sangue do braço não gastou
    import magia
    m = veste(padrao('Nara', 50, molde='mago', maestria={'arcano': 6, 'cajado': 2}, feiticos=['seta', 'raio'], tradicao='arcano', habilidades={'mao_rito': 0}, juramento={'chave': 'sangue_feitico'}), armadura=('couro', R), foco=('cajado', R))
    S7 = luta.nova([m], [gente('Ari', 50)], quieto=True, inicio='longe'); f7 = S7['L'][0]; f7['mana'] = 0
    magia.lanca(S7, f7, 'raio'); canal = bool(f7.get('canaliza'))
    if canal: magia.perde(S7, f7, 'sem teste')
    mao_rito = canal and f7['mana'] == 0 and f7['feridas'] == [['braços', False]]
    masm = _jura_masmorra()
    fora = _jura_fora()
    rd = _render_para()
    return [(f"DN3 A JURA: cada jura de luta, no cenário dela, de +3 ao Grande Dom do mesmo cenário (+{str(FOLGA).replace('.', ',')}); a ordem que a quebraria: a luta para e pergunta, nunca recusa; e o preço de fora da luta; (o conserto F) a rendição pela ordem para a luta ali ({n} lutas por linha)",
             ' · '.join(linhas) + f" | a ordem `recuar` de quem jurou o Corpo de Pedra: {'PARA E PERGUNTA' if pergunta else 'NÃO PERGUNTOU'}; com `quebra`: {'segue, e a jura quebra no recuo' if segue else 'NÃO SEGUIU'}; "
             f"a ordem trocada antes de agir guarda a jura: {'sim' if troca else 'NÃO'}; o robô que jurou não recua: {'sim' if robo else 'NÃO'}; `grupo: recuar` com um aliado que jurou: {'para e pergunta (fica · quebra)' if grupo else 'FALHOU'}; "
             f"a ordem `render` de quem jurou: {'para e pergunta; com `quebra`, rende-se já e a jura quebra; a um bicho, recusada' if render else 'FALHOU'}; "
             f"a Mão no Rito no longo pago com o braço: {'não devolve Mana' if mao_rito else 'DEVOLVEU'} | " + masm[0] + ' | ' + fora[0] + ' | ' + rd[0],
             ok and pergunta and segue and troca and robo and grupo and render and mao_rito and masm[1] and fora[1] and rd[1])]


def _render_para():
    """(o conserto F) A ORDEM DE RENDER-SE PARA A LUTA ALI: com o aliado de pé, a luta para logo depois da rendição, antes de qualquer um agir (a rodada nem abre, e ninguém golpeia o
    aliado); a parada do fraquejar não oferece o `render` contra um lado só de bichos (a ordem que a luta recusa), e oferece contra gente; a linha do rendido, na volta da luta ao
    estado, não depende do gênero ("quem se rendeu", nunca "vivo" nem "ele"). Devolve (a frase, passou)"""
    import bichos, ato, re
    para = True
    for s in range(1, 9):
        luta.semente(5500 + s)
        S = luta.nova([gente('Teo', 50, controla=True, lider=s % 2 == 0), gente('Ivo', 50)], [gente('Ari', 50), gente('Bia', 50)], quieto=True, inicio='perto')
        luta.corre(S, interativo=True); luta.ordem(S, 'Teo: render'); r = luta.corre(S, interativo=True); ivo = S['L'][1]
        para = para and S['L'][0]['estado'] == 'rendido' and S['r'] == 0 and ivo['pv'] == ivo['pvmax'] and (r == 'parada' or S['fim'])
    frases = {}
    for contra in ('lobo', 'gente'):
        B = [bichos.bicho('lobo'), bichos.bicho('lobo', nome='lobo 2')] if contra == 'lobo' else [gente('Ari', 50), gente('Bia', 50)]
        S = luta.nova([gente('Teo', 50, controla=True)], B, quieto=True, inicio='perto'); d0 = luta.d20x; luta.d20x = lambda: [1]
        try: luta._moral(S, S['L'][0], 'ferido')
        finally: luta.d20x = d0
        frases[contra] = ' '.join(x for x in S['paradas'] if 'fraquejou' in x)
    fraqueja = bool(frases['lobo']) and 'render' not in frases['lobo'] and '`Teo: render`' in frases['gente']
    E = _vila(12); S = luta.nova([estado.lutador(E, 'eu')], [gente('Ari', 50)], quieto=True, inicio='perto'); S['L'][0]['estado'] = 'rendido'; S['fim'] = 'B'
    t = quieto(ato.luta_fecha, E, S); l_r = next((l for l in t.split('\n') if 'RENDEU-SE' in l), '')
    neutro = 'quem se rendeu' in l_r and not re.search(r'\b(vivo|ele)\b', l_r)
    ok = para and fraqueja and neutro
    return (f"o `render` com o aliado de pé: {'a luta para ali, antes de qualquer um agir' if para else 'O PRÓXIMO AGIU ANTES DA PARADA'}; a parada do fraquejar contra bichos: "
            f"{'sem o render (contra gente, com)' if fraqueja else 'OFERECE O QUE A LUTA RECUSA'}; a linha do rendido: {'sem gênero' if neutro else 'COM GÊNERO: ' + l_r.strip()}", ok)


def _jura_masmorra():
    """(a conferência do Dia 59) recuar na masmorra com o Corpo de Pedra (a Cripta da Cova Velha da vila de teste): diante de quem apareceu, `recuar` e `atacar passagem` PARAM e
    perguntam (nada grava); `recuar quebra` recua, e a jura quebra no evento do recuo; o recuo da armadilha achada não pergunta. Devolve (a frase, passou)"""
    import masmorra as MS, provas_masmorra as PMS
    def prepara(fase):
        E = quieto(PMS.vila, 7); _mestre(E, [['pessoa', 'eu', 'juramento', 'poe', dict(chave='corpo_pedra', dia=1, onde='vila')]])
        quieto(MS.descer, E, 'eu', 'cripta', luz='tocha')
        d = json.loads(json.dumps(MS.descida(E['gente']['eu']))); d.update(sala='cripta_2', anterior='cripta_1', caminho=['cripta_1', 'cripta_2'], fase='anda', encontro=None)
        if fase == 'armadilha': d.update(fase='armadilha', armadilha=dict(sala='cripta_2', escondido=False, porta=False))
        MS._marca(E, 'eu', d, 'a prova')
        if fase == 'encontro': quieto(MS._encontro, E, 'eu', dict(sala='cripta_2', n={'corpo-seco': 2}, chefe=None, dragao=None, viu='eles', surpresa=None, inicio='perto', ouviu=False), [])
        return E
    E = prepara('encontro'); ev0 = E['relogio']['eventos']
    try: MS.recuar(E, 'eu'); r_para = False
    except SystemExit as x: r_para = 'QUEBRA A JURA' in str(x) and 'masmorra.py recuar quebra' in str(x)
    r_para = r_para and E['relogio']['eventos'] == ev0
    quieto(MS.recuar, E, 'eu', True); p = E['gente']['eu']
    r_quebra = not dons.jura(p) and (p.get('juramento') or {}).get('quebra', {}).get('como') == 'recuou na masmorra' and MS.descida(p)['sala'] == 'cripta_1'
    E = prepara('encontro'); ev0 = E['relogio']['eventos']
    try: MS.atacar(E, 'eu', passagem=True); p_para = False
    except SystemExit as x: p_para = 'masmorra.py atacar passagem quebra' in str(x)
    p_para = p_para and E['relogio']['eventos'] == ev0
    E = prepara('armadilha')
    try: quieto(MS.recuar, E, 'eu'); arm = dons.jura(E['gente']['eu']) == 'corpo_pedra' and MS.descida(E['gente']['eu'])['sala'] == 'cripta_1'
    except SystemExit: arm = False
    ok = r_para and r_quebra and p_para and arm
    return (f"na masmorra com o Corpo de Pedra: `recuar` diante de quem apareceu {'para e pergunta (nada grava)' if r_para else 'NÃO PERGUNTOU'}; `recuar quebra`: {'recua, e a jura quebra' if r_quebra else 'FALHOU'}; "
            f"`atacar passagem`: {'para e pergunta' if p_para else 'NÃO PERGUNTOU'}; o recuo da armadilha: {'não pergunta' if arm else 'FALHOU'}", ok)


def _jura_fora():
    """(o conserto da fase 3) o preço das juras fora da luta: fugir na estrada com o Corpo de Pedra PARA e pergunta, e `quebra` quebra; o veneno da lâmina e do feitiço não pega nele;
    a Mana do Sangue no Feitiço não volta sozinha; desfazer sem pagar é recusado, e com o ano ou o núcleo Épico, aceito (o núcleo de uma obra aberta, não). (A conferência do Dia 59) O aliado que jurou e vai junto:
    fugir para e pergunta, e `quebra` quebra a jura dele; o feitiço de fora da luta de quem jurou o Sangue no Feitiço sai com Mana 0, pago com o braço; o rito dele segue pedindo
    Mana. (O conserto E) A luz da masmorra é feitiço: o jurado sem Mana a acende, e cada bloco abre a ferida leve no braço, no evento do bloco, e a Mana fica. (O conserto F) A cura em quem
    está com o PV cheio: a recusa do jurado diz que o braço fica (a de quem paga com Mana, que a Mana fica). Devolve (a frase, passou)"""
    import magia_mundo, itens, magia
    E = _vila(9); _mestre(E, [['pessoa', 'eu', 'juramento', 'poe', dict(chave='sangue_feitico', dia=1, onde='vila')], ['pessoa', 'eu', 'idade', 'poe', 30]])
    p = E['gente']['eu']; p['tradicao'] = 'arcano'
    mana0 = magia_mundo._volta(p, 19, 0, 'leve', True, 'vila'); p0 = dict(p); p0.pop('juramento'); mana1 = magia_mundo._volta(p0, 19, 0, 'leve', True, 'vila')
    try: dons.desfaz(E, 'eu', 'como quiser'); sem = False
    except SystemExit: sem = True
    try: estado.aplica(E, 'jura', [['pessoa', 'eu', 'juramento', 'desfaz', 'à mão']], texto='a prova'); sem = False
    except SystemExit: pass
    dons.desfaz(E, 'eu', 'ano'); ano = E['gente']['eu']['idade'] == 31 and not dons.jura(E['gente']['eu'])
    E = _vila(10); _mestre(E, [['pessoa', 'eu', 'juramento', 'poe', dict(chave='mao_certa', dia=1, onde='vila')], ['item', 'nasce', itens.item('nucleo', 3, 'núcleo Épico de prova', dono='eu')]])
    nid = f"i{E['itens']['seq']:04d}"; dons.desfaz(E, 'eu', f'nucleo={nid}'); nucleo = nid not in E['itens']['itens'] and not dons.jura(E['gente']['eu'])
    import provas_oficio as PO                      # (a conferência do Dia 59) o núcleo de uma obra aberta não paga o desfaz: o comando e o evento cru recusam, e o estado fica inteiro
    E = PO.oficina_de_prova(11, nivel=3, afinidade=60, mao=4); oid, nob = PO.obra_pronta(E, 3); _mestre(E, [['pessoa', 'eu', 'juramento', 'poe', dict(chave='mao_certa', dia=1, onde='vila')]])
    try: dons.desfaz(E, 'eu', f'nucleo={nob}'); obra = False
    except SystemExit as x: obra = f'dentro da obra {oid}' in str(x)
    try: estado.aplica(E, 'jura', [['pessoa', 'eu', 'juramento', 'desfaz', 'à mão'], ['item', nob, 'some']], texto='a prova'); obra = False
    except SystemExit: pass
    obra = obra and nob in E['itens']['itens'] and bool(dons.jura(E['gente']['eu'])) and not estado.valida(E); nucleo = nucleo and obra
    # o veneno: a lâmina com a dose e o feitiço que envenena, contra quem jurou o Corpo de Pedra
    luta.semente(3305); pega = 0; pega_sem = 0
    for i in range(60):
        for jurou in (True, False):
            e = gente('Teo', 50, **({'juramento': {'chave': 'corpo_pedra'}} if jurou else {})); a = gente('Ari', 50)
            S = luta.nova([a], [e], quieto=True, inicio='perto'); A, B = S['L']
            S['magia'] = True; A['arma']['veneno'] = 0
            magia.feriu(S, A, B, A['arma'], 5, False)
            if jurou: pega += bool(B.get('veneno'))
            else: pega_sem += bool(B.get('veneno'))
    # a estrada: o Corpo de Pedra que foge
    import viagem, regiao, tabelas_regiao as RG
    from provas_regiao import com_personagem, mundo
    E = com_personagem(mundo(2)); lid = E['gente']['eu']['lugar']; e_, o_ = regiao.estradas(E, lid)[0]
    estado.aplica(E, 'mestre', [['pessoa', 'eu', 'juramento', 'poe', dict(chave='corpo_pedra', dia=1, onde=lid)], ['lugar', e_, 'bando', 'poe', 3], ['estoque', e_, 'prata', 'soma', 30]], texto='a prova')
    base, bicho = dict(RG.VIAGEM['base']), RG.VIAGEM['bicho']; RG.VIAGEM['base'] = {1: 1.0, 2: 1.0, 3: 1.0}; RG.VIAGEM['bicho'] = 0.0
    try:
        quieto(viagem.ir, E, 'eu', o_); enc = (E['gente']['eu']['marca'].get('viagem') or {}).get('fase') == 'encontro'; ev0 = E['relogio']['eventos']
        try: viagem.fugir(E, 'eu'); para = False
        except SystemExit as x: para = 'para e pergunta' in str(x) or 'QUEBRA A JURA' in str(x)
        nada = E['relogio']['eventos'] == ev0
        quieto(viagem.fugir, E, 'eu', True); quebrou = bool((E['gente']['eu'].get('juramento') or {}).get('quebra'))
        # (a conferência do Dia 59) o ALIADO que jurou e vai junto: fugir PARA e pergunta (nada rola); com `quebra`, a jura dele quebra
        E = com_personagem(mundo(2)); npc = next(k for k, x in E['gente'].items() if k != 'eu' and x.get('estado') == 'vivo' and x.get('lugar') == lid and not estado.fora(E, k))
        estado.aplica(E, 'mestre', [['pessoa', npc, 'juramento', 'poe', dict(chave='corpo_pedra', dia=1, onde=lid)], ['lugar', e_, 'bando', 'poe', 3]], texto='a prova')
        quieto(viagem.ir, E, 'eu', o_, [npc]); ev0 = E['relogio']['eventos']
        try: viagem.fugir(E, 'eu'); a_para = False
        except SystemExit as x: a_para = E['gente'][npc]['nome'] in str(x) and 'QUEBRA A JURA' in str(x)
        a_nada = E['relogio']['eventos'] == ev0
        quieto(viagem.fugir, E, 'eu', True); a_quebrou = bool((E['gente'][npc].get('juramento') or {}).get('quebra'))
    finally: RG.VIAGEM['base'] = base; RG.VIAGEM['bicho'] = bicho
    estrada = enc and para and nada and quebrou; aliado = a_para and a_nada and a_quebrou
    # (a conferência do Dia 59) o feitiço de fora da luta de quem jurou o Sangue no Feitiço: com Mana 0, a bênção sai, com a ferida leve no braço, e a Mana fica; o rito (a água benta) segue pedindo Mana
    E = _vila(11); p = E['gente']['eu']; p['tradicao'] = 'fé'; p['feiticos'] = ['bênção']
    _mestre(E, [['pessoa', 'eu', 'juramento', 'poe', dict(chave='sangue_feitico', dia=1, onde='vila')], ['pessoa', 'eu', 'voto', 'poe', dict(qual='socorro', santuario='vila', dia=1)], ['pessoa', 'eu', 'mana', 'poe', 0]])
    f0 = len(E['gente']['eu']['feridas']); quieto(magia_mundo.lancar, E, 'eu', 'bênção'); q = E['gente']['eu']
    benca = estado.mana(q) == 0 and len(q['feridas']) == f0 + 1 and q['feridas'][-1]['parte'] == 'braços' and not q['feridas'][-1]['grave'] and bool((q.get('marca') or {}).get('bencao'))
    try: magia_mundo.agua(E, 'eu', 1); rito = False
    except SystemExit as x: rito = 'Mana' in str(x)
    cheio = {}                                      # (o conserto F) a cura em quem está com o PV cheio: a recusa do jurado fala do braço, e a de quem paga com Mana, da Mana
    for jurou in (True, False):
        Ec = _vila(11); Ec['gente']['eu']['tradicao'] = 'fé'; Ec['gente']['eu']['feiticos'] = ['bênção', 'cura']
        _mestre(Ec, [['pessoa', 'eu', 'voto', 'poe', dict(qual='socorro', santuario='vila', dia=1)], ['pessoa', 'eu', 'mana', 'poe', 0 if jurou else 9]]
                + ([['pessoa', 'eu', 'juramento', 'poe', dict(chave='sangue_feitico', dia=1, onde='vila')]] if jurou else []))
        try: magia_mundo.lancar(Ec, 'eu', 'cura'); cheio[jurou] = ''
        except SystemExit as x: cheio[jurou] = str(x)
    cheio_ok = '(o braço fica)' in cheio[True] and '(a Mana fica)' in cheio[False]
    # (o conserto E) a luz da masmorra é feitiço: o jurado sem Mana a acende (pedindo); o bloco abre a ferida leve no braço, no evento do bloco, e a Mana fica; a luz segue acesa
    import masmorra as MS, provas_masmorra as PMS, tabelas_masmorra as K
    E = quieto(PMS.vila, 7); p = E['gente']['eu']; p['tradicao'] = 'arcano'; p['feiticos'] = list(p.get('feiticos') or []) + [K.LUZ_FEITICO]
    _mestre(E, [['pessoa', 'eu', 'juramento', 'poe', dict(chave='sangue_feitico', dia=1, onde='vila')], ['pessoa', 'eu', 'mana', 'poe', 0]])
    try:
        quieto(MS.descer, E, 'eu', 'cripta', luz='feitiço', quem_luz='eu'); _mestre(E, [['pessoa', 'eu', 'marca.masmorra', 'poe', dict(MS.descida(E['gente']['eu']), lances=K.LANCES_BLOCO)]])
        n0 = len(E['_novos']); f0 = len(E['gente']['eu']['feridas']); quieto(MS._bloco, E, 'eu', []); q = E['gente']['eu']
        no_bloco = [x for ev in E['_novos'][n0:] if ev['tipo'] == MS.EVENTO for x in ev['efeitos']]
        luz = estado.mana(q) == 0 and len(q['feridas']) == f0 + 1 and ['ferida', 'eu', 'abre', 'braços', False] in no_bloco and (MS.descida(q).get('luz') or {}).get('tipo') == 'feitiço'
    except SystemExit: luz = False
    ok = mana0 == 0 and mana1 > 0 and sem and ano and nucleo and pega == 0 and pega_sem > 0 and estrada and aliado and benca and rito and luz and cheio_ok
    return (f"fora da luta: a Mana do Sangue no Feitiço num bloco dormido {mana0} (sem a jura, {mana1}); desfazer sem pagar: {'recusado' if sem else 'ACEITO'}; com o ano: {'aceito (a idade +1)' if ano else 'FALHOU'}; "
            f"com o núcleo Épico: {'aceito (o núcleo some), e o de uma obra aberta, recusado (o comando e o evento cru)' if nucleo else 'FALHOU' + ('' if obra else ' (o núcleo da obra aberta pagou)')}; a lâmina envenenada pega no Corpo de Pedra em {pega} de 60 (sem a jura, em {pega_sem}); fugir na estrada com o Corpo de Pedra: "
            + ('para e pergunta, nada rola; com `quebra`, foge e a jura quebra' if estrada else f'FALHOU (encontro {enc}, parou {para}, nada mudou {nada}, quebrou {quebrou})')
            + f"; com o aliado que jurou: {'para e pergunta; com `quebra`, a jura dele quebra' if aliado else f'FALHOU (parou {a_para}, nada mudou {a_nada}, quebrou {a_quebrou})'}"
            + f"; a bênção de quem jurou o Sangue no Feitiço, com Mana 0: {'sai, com a ferida leve no braço, e a Mana fica' if benca else 'FALHOU'}; o rito dele (a água benta) com Mana 0: {'pede a Mana' if rito else 'SAIU DE GRAÇA'}"
            + f"; a cura dele em quem está com o PV cheio: {'a recusa fala do braço (sem a jura, da Mana)' if cheio_ok else 'FALHOU: ' + ' / '.join(cheio.values())}"
            + f"; a luz da masmorra dele, com Mana 0: {'acende, e o bloco abre a ferida leve no braço (a Mana fica)' if luz else 'FALHOU'}", ok)


# ---------- DN4 O PÉ SALVA, NÃO VENCE ----------
def dn4(n):
    pe = dict(dom_raro='pe_ligeiro', marca={'raro_n': 3})            # o pé das fugas que contam de 3 a 9: +1 casa no recuo, +4 no teste de fuga, −4 no golpe livre contra ele
    specs = [dict(tipo='fuga', nivel=50, n=n, com=pe), dict(tipo='fuga', nivel=50, n=n, com={}),
             dict(tipo='fuga', nivel=50, n=n, com=pe, vira=0.5), dict(tipo='fuga', nivel=50, n=n, com={}, vira=0.5)]
    c0p, c0s, vp, vs = pool(specs, 34000)
    ok = 85 <= c0p['saiu'] <= 99 and 18 <= vp['caiu'] <= 30 and abs(vp['venceu'] - vs['venceu']) <= 2
    return [(f"DN4 O PÉ SALVA, NÃO VENCE (o pé de 3 a 9 fugas): recuar desde o começo, sai da luta de 85 a 99%; recuar quando a luta vira (metade do PV), cai ou morre de 18 a 30% (sem o dom, 40,9% no desenho), e a vitória fica igual (±2) ({n} lutas por linha)",
             f"desde o começo: sai {_p(c0p['saiu'])} com o pé ({_p(c0s['saiu'])} sem) · quando vira: cai {_p(vp['caiu'])} com o pé ({_p(vs['caiu'])} sem), vence {_p(vp['venceu'])} com o pé ({_p(vs['venceu'])} sem)", ok)]


# ---------- os mundos de prova ----------
def _vila(semente=1):
    import provas_mundo as PM
    return PM.vila(semente)


def _mestre(E, ef, txt='a prova'): return estado.aplica(E, 'mestre', ef, texto=txt)


def _amanha(E): E['relogio']['dia'] += 1        # SÓ NO BANCO: o dia seguinte (o teto de 100 por dia), sem passar os blocos


# ---------- DN5 O QUE CRESCE TEM TETO ----------
def dn5(n):
    rs = random.Random(51); vidas = 1000; sl_ok = True; maior = 0; acima = 0
    caminhos = [c for c in TD.PARES]
    for v in range(vidas):                          # o Sangue Largo: 1.000 vidas de 25 a 60 subidas, pelo par de caminhos ao acaso (o ponto posto pela ordem do jogador)
        E = _vila(v + 1); at0 = sum(E['gente']['eu']['atributos'].values())
        _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'sangue_largo'], ['pessoa', 'eu', 'marca.ordem_par', 'poe', {c: TD.PARES[c][rs.randint(0, 1)] for c in caminhos}]])
        k = rs.randint(25, 60)
        for _ in range(k):
            _amanha(E); c = rs.choice(caminhos)
            ef = nivel.feito(E, 'eu', [], c, 'a prova', fixo=TD.XP_NIVEL)
            if ef: _mestre(E, ef)
        p = E['gente']['eu']; extra = sum(p['atributos'].values()) + nivel.pontos(p) - at0 - (p['nivel'] - 1)
        maior = max(maior, extra); sl_ok = sl_ok and extra == min(TD.SANGUE_TETO, k) and dons.raro_n(p) <= TD.SANGUE_TETO
        acima += sum(1 for x in p['atributos'].values() if x > TD.TETO_ATRIBUTO)
    # o pé: uma fuga que conta por dia (três tentativas por dia, em 30 dias), e o pé nunca passa de +2 casas
    pe_ok = True
    for v in range(vidas):
        E = _vila(v + 1); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'pe_ligeiro']]); d = rs.randint(10, 30)
        for _ in range(d):
            for _ in range(3):
                ef = dons.fuga_conta(E, 'eu', 4, vista=False)
                if ef: _mestre(E, ef)
            _amanha(E)
        pe_ok = pe_ok and dons.raro_n(E['gente']['eu']) == d
    casas = max(TD.pe_degrau(k)[0] for k in range(0, 5001))
    # o Peso: 1.000 lutas com a técnica de dano; nunca passa de 3, e um turno inteiro sem golpe tira todos
    viol = 0; maxp = 0; esfriou = 0; turno0 = luta._turno
    def turno(S, f):
        nonlocal viol, maxp, esfriou
        antes = f.get('peso', 0); turno0(S, f); maxp = max(maxp, f.get('peso', 0))
        if f['estado'] == 'pe' and not f.get('golpeou_t') and f.get('peso'): viol += 1
        if antes and not f.get('peso'): esfriou += 1
    luta._turno = turno
    try:
        luta.semente(5151)
        for v in range(vidas):                      # metade das lutas: quem tem o Peso recua (um turno sem golpe) quando a mão chega a 2
            S = luta.nova([gente('com', 50, dom_raro='peso_mao', habilidades={'corte_fundo': 1})], [gente('sem', 50, habilidades={'corte_fundo': 1})], quieto=True, inicio='perto'); a = S['L'][0]
            S['comecou'] = True
            while not S['fim']:
                if not S['fila'] and S['r'] >= T.MAX_RODADAS: break
                luta.passo(S)
                if v % 2 and a.get('peso', 0) >= 2: S['ordens']['grupo'] = 'recuar'
            if not S['fim']: S['fim'] = 'empate'
            luta._fecha_luta(S)
    finally: luta._turno = turno0
    grav, grav_txt = _gravador_do_nivel()
    return [("DN5 O QUE CRESCE TEM TETO (1.000 vidas de cada): o Sangue Largo para em +20; uma fuga que conta por dia, e o pé para em +2 casas; o Peso nunca passa de 3 e apaga no turno sem golpe; (o conserto) o gravador nunca deixa subir mais de um nível de uma vez; (o conserto F) e a subida do NPC fora de cena não marca a cena",
             f"o Sangue Largo: o dom deu {maior} pontos a mais no máximo (de 25 a 60 subidas; o contador {('sempre' if sl_ok else 'NEM SEMPRE')} igual ao que deu), atributos acima de 100: {acima} · "
             f"o pé: {'uma fuga por dia em todas as vidas' if pe_ok else 'MAIS DE UMA FUGA NUM DIA'}; as casas a mais, até {casas} (de 0 a 5.000 fugas) · o Peso: no máximo {maxp}; esfriou {esfriou} vezes; turnos sem golpe com Peso: {viol} · {grav_txt}",
             sl_ok and maior == TD.SANGUE_TETO and acima == 0 and pe_ok and casas <= 2 and maxp <= TD.PESO['max'] and viol == 0 and esfriou > 0 and grav)]


def _gravador_do_nivel():
    """(o conserto da fase 3, 9.5) o gravador amarra o nível, a experiência e os pontos: recusa o nível +5, o nível sem os 100 fechados, os pontos sem o nível, os 120 de experiência
    num evento e o nível fora do evento do feito; aceita o feito de verdade; no teto do nível, a experiência para em 99 (o evento não cai)"""
    E = _vila(91); casos = []
    def recusa(tipo, ef):
        try: estado.aplica(E, tipo, ef, texto='a prova'); return False
        except SystemExit: return True
    casos.append(recusa('forjar', [['pessoa', 'eu', 'nivel', 'soma', 5]]))
    casos.append(recusa('luta', [['pessoa', 'eu', 'nivel', 'soma', 1], ['pessoa', 'eu', 'pontos', 'soma', 1]]))
    casos.append(recusa('luta', [['pessoa', 'eu', 'pontos', 'soma', 5]]))
    casos.append(recusa('luta', [['pessoa', 'eu', 'experiencia', 'soma', 60], ['pessoa', 'eu', 'experiencia', 'soma', 60], ['pessoa', 'eu', 'nivel', 'soma', 1], ['pessoa', 'eu', 'pontos', 'soma', 1]]))
    casos.append(recusa('comer', [['pessoa', 'eu', 'experiencia', 'soma', 99], ['pessoa', 'eu', 'experiencia', 'soma', 1], ['pessoa', 'eu', 'nivel', 'soma', 1], ['pessoa', 'eu', 'pontos', 'soma', 1]]))
    _amanha(E); ef = nivel.feito(E, 'eu', [], 'forja', 'a prova', fixo=TD.XP_NIVEL); nv0 = E['gente']['eu']['nivel']
    aceito = not recusa('forjar', ef) and E['gente']['eu']['nivel'] == nv0 + 1
    E['gente']['eu']['nivel'] = TD.TETO_NIVEL; E['gente']['eu']['experiencia'] = 90; _amanha(E)          # (SÓ NO BANCO) no teto do nível
    ef = nivel.feito(E, 'eu', [], 'forja', 'a prova', fixo=40); teto = not recusa('forjar', ef) and E['gente']['eu']['experiencia'] == TD.XP_NIVEL - 1
    # (o conserto F) a subida do NPC fora de cena (o PV que acompanha o máximo) não marca a cena: o descanso em casa que ele tinha a receber fica
    import corpo
    E = _vila(92); q = 'zeca'; _mestre(E, [['pessoa', 'nasce', q, dict(nome='Zeca', nivel=7, atributos={a: 50 for a in T.ATRIBUTOS[:6]}, lugar='vila', grau_oficio='diarista', moedas=0, maestria={})]])      # o 8 traz o quarto de PV
    _mestre(E, [['pessoa', q, 'pv', 'soma', -30], ['pessoa', q, 'experiencia', 'soma', 95]]); cena0 = E['gente'][q]['marca'].get('cena'); _mestre(E, [['relogio', 12]])
    pv0 = E['gente'][q]['pv']; _mestre(E, nivel.feito(E, q, [25], 'canone', 'a prova')); x = E['gente'][q]
    cena = x['nivel'] == 8 and x['pv'] > pv0 and x['marca'].get('cena') == cena0 and corpo.fora_de_cena(E, q) == 12 and any(y[2] == 'pv' for y in corpo.casa(E, q))
    ok = all(casos) and aceito and teto and cena
    return ok, (f"o gravador do nível: recusou {sum(casos)} de {len(casos)} eventos fora da regra (o nível +5, o nível sem os 100, os pontos sem o nível, 120 num evento, o nível num \"comer\"); "
                f"o feito de verdade {'aceito' if aceito else 'RECUSADO'}; no teto do nível, a experiência para em 99 ({'sim' if teto else 'NÃO'}); a subida do NPC fora de cena não marca a cena ({'sim' if cena else 'NÃO'})")


# ---------- DN6 A SORTE DE NASCER E O DESPERTAR ----------
def dn6(n):
    conta = dict(povo=0, rival=0, jogador=0); tot = 0; por_dom = {}
    for s in range(1, 21):                          # 10.000 nascidos de cada (500 por semente, 20 sementes), pela função da semente
        E = estado.novo(s)
        for i in range(500):
            base = dict(nome=f'P{i}', nivel=20, atributos={a: 50 for a in T.ATRIBUTOS[:6]}, maestria={'espada': 4} if i % 2 else {}, grau_oficio='oficial' if i % 3 == 0 else 'diarista')
            for tipo, extra in (('povo', {}), ('rival', {'rival': True}), ('jogador', {'jogador': True})):
                k = dons.rola_raro(E, f'p{s}_{i}_{tipo}', dict(base, **extra))
                if k: conta[tipo] += 1; por_dom[k] = por_dom.get(k, 0) + 1
            tot += 1
    pct = {k: 100 * v / tot for k, v in conta.items()}
    # o despertar: 1.000 vidas com as contas dos feitos ao acaso (metade nasce com dom raro): só desperta quem não tem; uma vez; ninguém com dois
    rs = random.Random(61); contas = sorted({d['desperta']['conta'] for d in TD.RAROS.values()}); despertou = 0; erros = 0
    for v in range(1000):
        E = _vila(v + 1); nasceu = rs.random() < 0.5
        if nasceu: _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', rs.choice(sorted(TD.RAROS))]])
        k0 = E['gente']['eu'].get('dom_raro'); trocas = 0; antes = k0
        for _ in range(rs.randint(20, 120)):
            ef = dons.desperta(E, 'eu', rs.choice(contas), rs.randint(1, 4), dureza=rs.randint(0, 6))
            if ef: _mestre(E, ef)
            k = E['gente']['eu'].get('dom_raro')
            if k != antes: trocas += 1; antes = k
        k = E['gente']['eu'].get('dom_raro')
        if nasceu and k != k0: erros += 1
        if not nasceu and k: despertou += 1
        if trocas > (0 if nasceu else 1): erros += 1
    # (o conserto da fase 3) o evento talento dá o Sangue Largo a quem já é alto (nível 50 e 150): os pontos um a um, dentro da metade, e o evento é aceito
    alto = []
    for nv_ in (6, 50, 150):
        E = _vila(70 + nv_); _mestre(E, [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=nv_, atributos={a: 50 for a in T.ATRIBUTOS[:6]}, lugar='vila', grau_oficio='diarista', maestria={'espada': 6}, moedas=0)]])
        orig = dons.rola_raro; dons.rola_raro = lambda E_, pid, p_=None: 'sangue_largo' if pid == 'zeca' else None
        try: quieto(dons.talento, E); z = E['gente']['zeca']; alto.append(z.get('dom_raro') == 'sangue_largo' and sum(z['atributos'].values()) - 300 == min(TD.SANGUE_TETO, nv_ - 1) and estado.valida(E) == [])
        except SystemExit: alto.append(False)
        finally: dons.rola_raro = orig
    # o Sangue Largo desperto nas carreiras do NV1 (até o Dia 365): no máximo 5% (com a regra de antes do conserto, um nível do dobro, quase todos)
    agora = {pf: sum(1 for s_ in range(300) if carreira(pf, s_).get('sl', 10 ** 6) <= 365) / 3 for pf in ('ferreiro', 'caca')}
    antes = {pf: sum(1 for s_ in range(300) if carreira(pf, s_, sl=dict(conta='nivel_dobro', n=1, desde=0)).get('sl', 10 ** 6) <= 365) / 3 for pf in ('ferreiro', 'caca')}
    ok = 1.5 <= pct['povo'] <= 2.5 and 3 <= pct['rival'] <= 5 and 3 <= pct['jogador'] <= 5 and erros == 0 and despertou > 0 and all(alto) and max(agora.values()) <= 5
    return [("DN6 A SORTE DE NASCER E O DESPERTAR: 10.000 nascidos (20 sementes): dom raro de 1,5 a 2,5% do povo, de 3 a 5% dos rivais e do personagem; 1.000 vidas com as contas dos feitos: o desperto só uma vez, só em quem não tem dom raro, ninguém com dois; "
             "(o conserto) o evento talento dá o Sangue Largo a quem já é alto, e o Sangue Largo desperto fica raro (no máximo 5% das carreiras do NV1 até o Dia 365)",
             f"o povo {_p(pct['povo'])} · os rivais {_p(pct['rival'])} · o personagem {_p(pct['jogador'])} ({len(por_dom)} dons diferentes saíram) · das 1.000 vidas, {despertou} despertaram; "
             f"erros (o nascido que mudou, o desperto duas vezes): {erros} · o talento com o Sangue Largo nos níveis 6, 50 e 150: {'aceito, um ponto por efeito, dentro da metade' if all(alto) else 'RECUSADO ' + str(alto)} · "
             f"o Sangue Largo desperto até o Dia 365: o ferreiro {_p(agora['ferreiro'])}, o que caça {_p(agora['caca'])} (com a regra de antes, {_p(antes['ferreiro'])} e {_p(antes['caca'])})", ok)]


# ---------- DN7 O ESCONDIDO SE MOSTRA ----------
def _linha_mesa(E): return ' '.join(dons.linha(E, 'eu'))


OUTROS = ('espada', 'machado', 'maça', 'lança', 'martelo', 'adaga')


def _luta_mundo(E, k, cena, i=0):
    """uma luta do personagem do mundo de prova (o lutador de verdade, estado.lutador) no cenário do dom, contra um de nível perto do dele (o nível e a arma mudam de luta a luta:
    o golpe que passa perto da ferida, o do Couro, acontece com umas e não com outras); devolve (S, o lutador dele)"""
    eu = estado.lutador(E, 'eu'); kw = dict(inicio='perto'); fam = OUTROS[i % len(OUTROS)]; nv = 1 + (7 * i) % 15
    A = [eu]; B = [gente('Ari', nv, cat=0, fam=fam)]
    if cena == 'escuro': kw['tempo'] = ['escuro']
    if cena == 'surpresa': kw['surpresa'] = 'A'
    if cena == 'tres': A = [eu, gente('Ivo', 1, cat=0), gente('Leo', 1, cat=0)]; B = [gente('Ari', nv, cat=0, fam=fam), gente('Bia', 1, cat=0), gente('Cid', 1, cat=0)]
    if cena == 'tecnica': A[0]['habilidades'] = {'corte_fundo': 1}
    S = luta.nova(A, B, quieto=True, **kw)
    if cena == 'pe': S['ordens']['grupo'] = 'recuar'
    luta.corre(S); return S, next(f for f in S['L'] if f.get('id') == 'eu' or f['nome'] == E['gente']['eu']['nome'])


def dn7(n):
    luta.semente(7070); linhas = []; ok = True
    cenas = {}
    for k_, c_ in RAROS_LUTA:                               # (o conserto) cada dom raro uma vez, no primeiro cenário dele (o Peso: o Corte Fundo)
        if k_ in TD.RAROS and k_ not in cenas: cenas[k_] = c_
    cenas['pe_ligeiro'] = 'pe'; cenas.pop('sangue_largo')
    for k, cena in sorted(cenas.items()):
        E = _vila(3); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', k]] + ([['pessoa', 'eu', 'habilidades', 'poe', {'corte_fundo': 1}]] if False else []))
        antes = dons.nome_raro(k) in _linha_mesa(E); leu = dons.ler(E, 'eu'); quando = None; sem_fez = 0
        for i in range(max(300, n // 10)):
            E['gente']['eu']['pv'] = estado.pv_max(E['gente']['eu']); E['gente']['eu']['feridas'] = []
            S, f = _luta_mundo(E, k, cena, i); ef, _ = dons.volta(E, S, f, 'eu')
            mostra = any(x[:3] == ['pessoa', 'eu', 'marca.raro_visto'] for x in ef)
            if mostra and not f.get('raro_fez'): sem_fez += 1
            if mostra: quando = i + 1; _mestre(E, [x for x in ef if x[:3] == ['pessoa', 'eu', 'marca.raro_visto']]); break
        depois = dons.nome_raro(k) in _linha_mesa(E); leu2 = dons.ler(E, 'eu')
        bom = not antes and bool(leu) and quando is not None and sem_fez == 0 and depois and not leu2; ok = ok and bom
        linhas.append(f"{dons.nome_raro(k)}: na luta {quando}" + ('' if bom else ' FALHA'))
    # o Sangue Largo se mostra na primeira subida; o desperto já nasce mostrado
    E = _vila(4); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'sangue_largo']]); antes = 'Sangue Largo' in _linha_mesa(E)
    _amanha(E); _mestre(E, nivel.feito(E, 'eu', [], 'forja', 'a prova', fixo=TD.XP_NIVEL)); sl = not antes and bool(dons.visto(E['gente']['eu'])) and 'Sangue Largo' in _linha_mesa(E)
    E = _vila(5); ef = dons.desperta(E, 'eu', 'grave', TD.RAROS['osso_duro']['desperta']['n']); _mestre(E, ef); desp = dons.visto(E['gente']['eu']) and dons.raro(E['gente']['eu']) == 'osso_duro'
    ou, ou_txt = _ourives_se_mostra(); ol, ol_txt = _liga_se_mostra(); fr, fr_txt = _frase_da_subida(); me, me_txt = _mesa_escondida(); co, co_txt = _couro_escondido()
    dd, dd_txt = _dom_que_decide_na_obra(); tr, tr_txt = _tratar_com_dom()          # (o conserto H)
    return [("DN7 O ESCONDIDO SE MOSTRA: cada dom raro de luta se mostra quando decide (ou na primeira vez que age, os que se veem), nunca antes; a mesa não o mostra antes; o `ler` o mostra; "
             "(o conserto) a Mão de Ourives na forja e o Olho de Liga na loja também; todo caminho que dá experiência diz a subida e o dom que acordou; "
             "(a conferência do Dia 59) o dom escondido fica fora dos números da mesa (a ficha, o painel da luta, a subida posta, o texto da obra, a prateleira); "
             "(o conserto E) o Couro de Bigorna escondido não se nomeia, e se mostra quando o fardo pesa; "
             "(o conserto F) nem a recusa da venda nem os dias de repouso da ferida mostram o escondido; a volta da luta e o grau que firma depois da obra dizem a conta do estado; "
             "(o conserto G) a leva da alquimia e a gravação também, e na venda a frase do Olho de Liga fecha com ponto antes da do grau; "
             "(o conserto H) a frase do dom escondido que decide a obra vem depois de ponto, o tratar de quem tem o dom da cura não dobra o ponto, e na compra que desperta o Olho de Liga "
             "a frase do dom vem antes da do grau de comércio",
             ' · '.join(linhas) + f" · o Sangue Largo na primeira subida: {'sim' if sl else 'NÃO'} · o desperto nasce mostrado: {'sim' if desp else 'NÃO'} · {ou_txt} · {ol_txt} · {fr_txt} · {me_txt} · {co_txt} · {dd_txt} · {tr_txt}",
             ok and sl and desp and ou and ol and fr and me and co and dd and tr)]


def _ourives_se_mostra():
    """(o conserto da fase 3) a MÃO DE OURIVES escondida: a conta da mesa (o prumo, a régua) não a mostra; ela entra no dado da obra e se mostra na obra em que decide ("sem o dom, ...")"""
    import oficio, provas_oficio as PO
    E = PO.oficina_de_prova(21, nivel=3, afinidade=60, mao=4); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'mao_ourives']])
    c = oficio.valor(E, 'eu', 1); mesa_ok = c['fx'].get('prumo', 0) == 0 and (c.get('dons') or {}).get('oculto') == TD.OURIVES and not (c.get('dons') or {}).get('diz')
    quando = None; antes_txt = False; frase = False
    for i in range(80):
        oid, _ = PO.obra_pronta(E, 1); R = quieto(oficio.remata, E, oid); t = R.get('texto') or ''
        if dons.visto(E['gente']['eu']): quando = i + 1; frase = 'Sem o dom' in t; break
        antes_txt = antes_txt or 'Mão de Ourives' in t
    c2 = oficio.valor(E, 'eu', 1); depois = c2['fx'].get('prumo', 0) == TD.OURIVES
    tx = _texto_da_obra()
    ok = mesa_ok and quando is not None and frase and not antes_txt and depois and tx[0]
    return ok, (f"a Mão de Ourives escondida: fora da conta da mesa ({'sim' if mesa_ok else 'NÃO'}), mostrou-se na obra {quando} com a frase do sem o dom ({'sim' if frase else 'NÃO'}), e daí a mesa a conta ({'sim' if depois else 'NÃO'}); "
                + tx[1] + ('' if ok else ' FALHA'))


def _texto_da_obra():
    """(a conferência do Dia 59) O TEXTO DO REMATE com a Mão de Ourives escondida, contra a mesma obra sem o dom, com os mesmos dados (todo par de faces na matéria e no processo, os outros dois postos, na Comum e na Incomum): nunca fala
    de lastro sem lastro; na obra em que o dom não decide (os mesmos efeitos e cheios, e ele não se mostra), o texto da mesa e a história da peça são os de sem o dom. Devolve (passou, a frase)"""
    import copy, oficio, teste, provas_oficio as PO
    faces = [[x] for x in range(1, 20)] + [[20, 5]]; falso = muda = iguais = revela = n = 0; d20x = teste.d20x
    try:
        for cat in (0, 1):
            E0 = PO.oficina_de_prova(21, nivel=3, afinidade=60, mao=4); oid, _ = PO.obra_pronta(E0, cat); lastro = bool(oficio.valor(E0, 'eu', cat)['fx'].get('lastro'))
            E1 = copy.deepcopy(E0); _mestre(E1, [['pessoa', 'eu', 'dom_raro', 'poe', 'mao_ourives']])
            for a in faces:
                for b in faces:
                    out = []
                    for Eb in (E0, E1):
                        E = copy.deepcopy(Eb); fila = [list(a), list(b), [10], [9]]; teste.d20x = lambda: fila.pop(0)
                        R = quieto(oficio.remata, E, oid); it = E['itens']['itens'].get(R['item']) if R.get('item') else None
                        out.append((next((l for l in R['texto'].split('\n') if ' forja ' in l), ''), it['historia'][-1] if it else '',
                                    (it.get('efeitos_livres'), it.get('cheios_livres')) if it else None, dons.visto(E['gente']['eu'])))
                    (l0, h0, e0, _), (l1, h1, e1, v1) = out; n += 1; revela += v1
                    falso += 'lastro' in l1 + h1 and not lastro
                    if not v1 and e0 == e1: iguais += 1; muda += (l0, h0) != (l1, h1)
    finally: teste.d20x = d20x
    ok = not falso and not muda and revela > 0 and iguais > 0
    return ok, f"o texto do remate ({n} pares de dados, na Comum e na Incomum): lastro sem lastro em {falso}; das {iguais} obras em que o dom não decide, o texto muda em {muda} (o dom se mostrou em {revela})"


def _liga_se_mostra():
    """(o conserto da fase 3) o OLHO DE LIGA escondido: a conta da mesa não mostra o fardo; o primeiro olhar numa peça da loja o mostra (a leitura e o fardo, no mesmo negócio)"""
    import mercado, provas_mercado as PMc
    E = PMc.vila(22); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'olho_liga'], ['pessoa', 'eu', 'moedas', 'soma', 500]])
    pr = mercado.prateleira(E, 'vila'); iid = next(iter(sorted(pr)), None)
    if iid is None: return False, 'o Olho de Liga: a loja de prova não tem peça (FALHA)'
    it = pr[iid]; E0 = PMc.vila(22)
    mesa = mercado.parte_peca_de(E, 'eu', it, vista=True) == mercado.parte_peca_de(E0, 'eu', it, vista=True)
    R = quieto(mercado.comprar_peca, E, 'eu', iid); mostrou = dons.visto(E['gente']['eu']) and 'Olho de Liga' in R['texto']
    depois = mercado.parte_peca_de(E, 'eu', it, vista=True) < mercado.parte_peca_de(E0, 'eu', it, vista=True)
    # (a conferência do Dia 59) mostrado, a prateleira da MESA (mercado.ver) diz o preço que o negócio cobra (com o fardo) e a parte das peças desconta o fardo; escondido, a recusa por
    # falta de prata diz o preço da mesa (sem o fardo), e o dom não se mostra nela
    import math, re
    def na_mesa(E_, i):
        for l in mercado.ver(E_, 'eu'):
            m = re.search(r'^- novas, a ([\d.]+) de prata cada[^:]*:.*\b' + i + r'\b', l) or re.search(r'^- ' + i + r' .*: ([\d.]+) de prata$', l)
            if m: return int(m.group(1).replace('.', ''))
    caras = [i for i in sorted(mercado.prateleira(E, 'vila')) if math.ceil(round(mercado.valor(pr[i]) * (1 + TD.LIGA), 6)) > mercado.preco_peca(pr[i])][:3]; pratel = bool(caras)
    for i in caras: v = na_mesa(E, i); R2 = quieto(mercado.comprar_peca, E, 'eu', i); pratel = pratel and v == R2['prata'] > mercado.preco_peca(pr[i])
    pc = re.search(r'([\d,]+)% do valor pelas peças', mercado.ver(E, 'eu')[0])
    cab = bool(pc) and abs(float(pc.group(1).replace(',', '.')) - 100 * (mercado.parte_peca(E['gente']['eu'], vista=True) - TD.LIGA)) < 0.05
    E2 = PMc.vila(22); i2 = caras[0] if caras else iid; mesa2 = mercado.preco_peca(pr[i2])
    _mestre(E2, [['pessoa', 'eu', 'dom_raro', 'poe', 'olho_liga'], ['pessoa', 'eu', 'moedas', 'soma', mesa2 - E2['gente']['eu']['moedas']]])
    try: quieto(mercado.comprar_peca, E2, 'eu', i2); recusa = False
    except SystemExit as x: recusa = f'custa {mercado._m(mesa2)} de prata' in str(x) and not dons.visto(E2['gente']['eu']) and na_mesa(E2, i2) == mesa2
    # (o conserto F) a VENDA à loja sem prata, com o dom escondido: a recusa diz o número da mesa (sem o fardo), e o dom não se mostra nela
    E3 = PMc.vila(22); pc = item('arma', 1, 'Martelo de prova', familia='martelo', dono='eu'); pc['historia'] = ['a prova']
    _mestre(E3, [['pessoa', 'eu', 'dom_raro', 'poe', 'olho_liga'], ['item', 'nasce', pc]]); i3 = f"i{E3['itens']['seq']:04d}"; it3 = E3['itens']['itens'][i3]
    v_mesa = mercado.paga_peca(E3, 'eu', it3, vista=True); v_neg = mercado.paga_peca(E3, 'eu', it3)
    _mestre(E3, [['estoque', 'vila', 'prata', 'soma', min(v_neg, v_mesa) - 1 - mercado.caixa(E3, 'vila')]])
    try: quieto(mercado.vender_peca, E3, 'eu', i3); venda = False
    except SystemExit as x: venda = f"não paga {mercado._m(v_mesa)} " in str(x) and v_neg < v_mesa and not dons.visto(E3['gente']['eu'])
    recusa = recusa and venda
    # (o conserto G) a venda à loja que mostra o Olho escondido e firma o Iniciante em comércio: a frase do Olho fecha com ponto, e a do grau vem depois dela, sem colar
    import tabelas_mercado as C
    E4 = PMc.vila(22); pc = item('arma', 1, 'Martelo de prova', familia='martelo', dono='eu'); pc['historia'] = ['a prova']
    _mestre(E4, [['pessoa', 'eu', 'dom_raro', 'poe', 'olho_liga'], ['item', 'nasce', pc], ['pessoa', 'eu', 'treino.comércio', 'poe', C.COMERCIO_DIAS[2] - 1], ['estoque', 'vila', 'prata', 'soma', 1000]])
    t4 = quieto(mercado.vender_peca, E4, 'eu', f"i{E4['itens']['seq']:04d}")['texto']; ponto = dons.visto(E4['gente']['eu']) and 'pelas peças). MAESTRIA: Iniciante em comércio' in t4
    # (o conserto H) a COMPRA da 30ª peça, que desperta o Olho e firma o Iniciante em comércio: como na venda, a frase do dom que acordou vem antes, com ponto, e a do grau por último
    # (antes, '(40 de 100)) Algo acordou', sem ponto entre elas)
    E5 = PMc.vila(22); _mestre(E5, [['pessoa', 'eu', 'moedas', 'soma', 500], ['pessoa', 'eu', 'treino.comércio', 'poe', C.COMERCIO_DIAS[2] - 1],
                                    ['pessoa', 'eu', 'marca.desperta', 'poe', {'pecas': TD.RAROS['olho_liga']['desperta']['n'] - 1}]])
    pr5 = mercado.prateleira(E5, 'vila'); i5 = next((i for i in sorted(pr5) if mercado.preco_peca(pr5[i]) >= C.NEGOCIO_MIN), None)
    t5 = quieto(mercado.comprar_peca, E5, 'eu', i5)['texto'] if i5 else ''; ia, im = t5.find('. Algo acordou em '), t5.find('. MAESTRIA: Iniciante em comércio (')
    compra = (dons.raro(E5['gente']['eu']) == 'olho_liga' and E5['gente']['eu']['maestria'].get('comércio') == 2 and 0 < ia < im and 'pelas peças). MAESTRIA: Iniciante em comércio' in t5
              and t5.endswith(').') and not re.search(r'(?<!\.)\.\.(?!\.)', t5))
    ok = mesa and mostrou and depois and pratel and cab and recusa and ponto and compra
    return ok, (f"o Olho de Liga escondido: a mesa sem o fardo ({'sim' if mesa else 'NÃO'}), mostrou-se no primeiro negócio com a leitura ({'sim' if mostrou else 'NÃO'}), e daí a mesa mostra o fardo ({'sim' if depois else 'NÃO'}): "
                f"a prateleira diz o que a compra cobra ({'sim' if pratel else 'NÃO'}), e a parte das peças o desconta ({'sim' if cab else 'NÃO'}); escondido, a recusa (a compra sem moedas e a venda à loja sem prata) diz o preço da mesa e não o mostra ({'sim' if recusa else 'NÃO'}); "
                f"(o conserto G) a venda que o mostra e firma o grau de comércio fecha a frase do Olho com ponto antes da do grau ({'sim' if ponto else 'NÃO'}); "
                f"(o conserto H) a compra que o desperta e firma o grau de comércio diz o dom que acordou, com ponto, antes do grau ({'sim' if compra else 'NÃO'})" + ('' if ok else ' FALHA'))


def _mesa_escondida():
    """(a conferência do Dia 59) O DOM ESCONDIDO FICA FORA DOS NÚMEROS DA MESA: a ficha do personagem que vai à MESA (o lutador visível) com cada um dos 14 dons escondido é a de sem dom
    (o Fôlego de Mula e a pele do Couro de Bigorna contam depois de mostrados); o painel da luta mostra o fôlego sem o Fôlego de Mula escondido; o Sangue Largo do evento talento não vai
    à linha do NÍVEL como "subida posta" (os pontos de nascença são atributos, e ficam), e a primeira subida diz que ele se mostrou. Devolve (passou, a frase)"""
    import pessoas, re
    def mesa(E): return pessoas.linha(pessoas.ficha(estado.lutador(E, 'eu', visivel=True)))
    base = mesa(_vila(3)); muda = []; vis = []
    for k in sorted(TD.RAROS):
        E = _vila(3); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', k]])
        if mesa(E) != base: muda.append(dons.nome_raro(k))
    for k in ('folego_mula', 'couro_bigorna'):
        E = _vila(3); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', k], ['pessoa', 'eu', 'marca.raro_visto', 'poe', 1]]); vis.append(mesa(E) != base)
    E = _vila(3); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'folego_mula']]); luta.semente(7071)
    S = luta.nova([estado.lutador(E, 'eu')], [gente('Ari', 1, cat=0)], quieto=True, inicio='perto'); f = S['L'][0]
    m = re.search(r'fôlego\s+(\d+)/(\d+)', next((x for x in luta.situacao(S).split('\n') if f['nome'] in x), ''))
    painel = bool(m) and (int(m.group(1)), int(m.group(2))) == (f['folmax'] - TD.FOLEGO_MULA,) * 2
    E = _vila(4); E['gente']['eu']['nivel'] = 6                     # (SÓ NO BANCO) o nível 6: o evento talento traz 5 pontos de nascença com o Sangue Largo
    rr = dons.rola_raro; dons.rola_raro = lambda E_, pid, p=None: 'sangue_largo' if pid == 'eu' else rr(E_, pid, p)
    try: ef, _ = dons.talento_ef(E)
    finally: dons.rola_raro = rr
    estado.aplica(E, 'talento', ef, texto='a prova'); posta = 'subida posta' in nivel.linha(E, 'eu')
    _amanha(E); x = nivel.feito(E, 'eu', [], 'forja', 'a prova', fixo=TD.XP_NIVEL); diz = 'Sangue Largo' in nivel.diz_subida(E, 'eu', x); _mestre(E, x)
    depois = 'subida posta' in nivel.linha(E, 'eu') and 'Sangue Largo' in _linha_mesa(E)
    # (o conserto F) o Sangue Largo posto escondido pelo evento do Mestre (sem pontos de nascença) não apaga a subida que o jogador pôs
    E = _vila(4); _mestre(E, [['pessoa', 'eu', 'nivel', 'soma', 1], ['pessoa', 'eu', 'pontos', 'soma', 1], ['pessoa', 'eu', 'marca.par', 'poe', [['Força', 'Vigor']]]]); quieto(nivel.poe, E, 'eu', 'Vigor')
    l0 = nivel.linha(E, 'eu'); _mestre(E, [['pessoa', 'eu', 'dom_raro', 'poe', 'sangue_largo']], 'o segredo'); posta_mestre = 'subida posta: Vigor +1' in l0 and nivel.linha(E, 'eu') == l0
    # (o conserto F) o Osso Duro escondido não entra nos dias de repouso da linha da ferida (a MESA): 7 e 21, como sem dom; mostrado, 8 e 22; o sarar conta com ele sempre
    import turno, corpo
    def feridas(E): m = turno.mesa(E); return [l for l in m[:m.index('## SÓ O MESTRE')].split('\n') if l.startswith('Ferida')]
    fer = [['ferida', 'eu', 'abre', 'braços', False], ['ferida', 'eu', 'abre', 'pernas', True]]
    E = _vila(3); _mestre(E, fer); f_base = feridas(E)
    E = _vila(3); _mestre(E, fer + [['pessoa', 'eu', 'dom_raro', 'poe', 'osso_duro']]); f_esc = feridas(E); sara = corpo.dias_ferida(E['gente']['eu'], E['gente']['eu']['feridas'][0])
    _mestre(E, [['pessoa', 'eu', 'marca.raro_visto', 'poe', 1]]); f_vis = feridas(E)
    osso = len(f_base) == 2 and f_esc == f_base and sara == 8 and any('de 8 dias' in l for l in f_vis) and any('de 22 dias' in l for l in f_vis)
    ok = not muda and all(vis) and painel and not posta and diz and depois and posta_mestre and osso
    return ok, (f"a mesa com o dom escondido: a ficha igual à de sem dom nos 14 ({'sim' if not muda else 'MUDA: ' + ', '.join(muda)}), e mostrados o Fôlego e o Couro contam ({'sim' if all(vis) else 'NÃO'}); "
                f"o painel da luta sem o Fôlego escondido ({'sim' if painel else 'NÃO'}); o Sangue Largo do talento fora da subida posta ({'sim' if not posta else 'NÃO'}), e a 1ª subida diz que ele se mostrou "
                f"({'sim' if diz else 'NÃO'}; daí a mesa o conta: {'sim' if depois else 'NÃO'}); o Sangue Largo posto pelo Mestre sem pontos de nascença não apaga a subida de verdade ({'sim' if posta_mestre else 'NÃO'}); "
                f"o Osso Duro escondido fora dos dias de repouso da ferida, e mostrado dentro ({'sim' if osso else 'NÃO'})" + ('' if ok else ' FALHA'))


def _couro_escondido():
    """(o conserto E) O COURO DE BIGORNA SE MOSTRA QUANDO O FARDO PESA. Escondido, nada o nomeia nem diz o custo dobrado (a parte do jogador da MESA, a linha do nível, a frase da
    subida, as respostas do `poe` e do `par`) enquanto o fardo não muda o que acontece com um ponto; a subida que prende o ponto o mostra no mesmo evento (a marca, uma vez), e a
    ordem que pedia Força e não foi, também; o `poe Força` com 1 ponto grava um evento "nivel" só com a marca e diz o dom; mostrado, a recusa é a de sempre; o save velho (o ponto
    preso com o dom escondido) diz só "espera o próximo nível"; o NPC leva a marca pelo molde (o guerreiro que quer Força na forja, sim; o comum, que põe Vigor de todo jeito, não).
    Devolve (passou, a frase)"""
    import copy, turno
    def jog(E): m = turno.mesa(E); return m[:m.index('## SÓ O MESTRE')]
    def nomeia(t): return 'Couro de Bigorna' in t or 'custam dois' in t or 'custa dois' in t
    def marcas(ef, q='eu'): return [x for x in ef if x[:3] == ['pessoa', q, 'marca.raro_visto']]
    def sobe(E, cam):
        _amanha(E); ef = nivel.feito(E, 'eu', [], cam, 'a prova', fixo=TD.XP_NIVEL - nivel.experiencia(E['gente']['eu'])); t = nivel.diz_subida(E, 'eu', ef); _mestre(E, ef); return ef, t
    couro = [['pessoa', 'eu', 'dom_raro', 'poe', 'couro_bigorna']]
    E = _vila(3); _mestre(E, couro); ef1, t1 = sobe(E, 'forja'); ef2, t2 = sobe(E, 'forja')          # sem ordem, pela forja: os pontos por pôr (Força ou Vigor), o fardo não pesou
    r_par = quieto(nivel.par, E, 'eu', ['fio=Agilidade']); r_poe = quieto(nivel.poe, E, 'eu', 'Vigor')
    calado = not (marcas(ef1) or marcas(ef2) or dons.visto(E['gente']['eu'])) and not any(nomeia(x) for x in (t1, t2, r_par, r_poe, nivel.linha(E, 'eu'), jog(E)))
    n0 = E['relogio']['eventos']                                                                        # Força com 1 ponto
    try: r = quieto(nivel.poe, E, 'eu', 'Força')
    except SystemExit as x: r = f'RECUSOU CALADO: {x}'
    ev = E['_novos'][-1] if E['relogio']['eventos'] == n0 + 1 else {}
    so_marca = (ev.get('tipo') == 'nivel' and ev.get('efeitos') == [['pessoa', 'eu', 'marca.raro_visto', 'poe', E['relogio']['dia']]] and 'não aceita' in r and 'Couro de Bigorna' in r
                and nivel.pontos(E['gente']['eu']) == 1 and dons.visto(E['gente']['eu']))
    try: quieto(nivel.poe, E, 'eu', 'Força'); hoje = False
    except SystemExit as x: hoje = str(x).startswith('o Couro de Bigorna: o ponto em Força custa dois pontos') and E['relogio']['eventos'] == n0 + 1
    E = _vila(3); _mestre(E, couro); antes = nomeia(jog(E)); ef, t = sobe(E, 'fio')                    # a subida pelo fio: o ponto do par Agilidade·Força fica preso
    prende = not antes and len(marcas(ef)) == 1 and ['pessoa', 'eu', 'nivel', 'soma', 1] in ef and nivel.PRESO in t and 'há alguma coisa em' in t and nivel.PRESO in nivel.linha(E, 'eu')
    E = _vila(3); _mestre(E, couro + [['pessoa', 'eu', 'marca.ordem_par', 'poe', {'forja': 'Força'}]]); ef, t = sobe(E, 'forja')      # a ordem que pedia Força e não foi
    ordem = len(marcas(ef)) == 1 and 'há alguma coisa em' in t and nivel.pontos(E['gente']['eu']) == 1
    E = _vila(3); _mestre(E, couro + [['pessoa', 'eu', 'pontos', 'soma', 1], ['pessoa', 'eu', 'marca.par', 'poe', [['Agilidade', 'Força']]]])      # o save velho
    velho = nivel.preso(E['gente']['eu']) and 'espera o próximo nível' in nivel.linha(E, 'eu') and not nomeia(nivel.linha(E, 'eu') + jog(E))
    E = _vila(3); base = dict(nivel=10, atributos={a: 50 for a in T.ATRIBUTOS[:6]}, lugar='vila', grau_oficio='diarista', moedas=0)
    _mestre(E, [['pessoa', 'nasce', 'zeca', dict(base, nome='Zeca', maestria={})], ['pessoa', 'nasce', 'ivo', dict(base, nome='Ivo', maestria={'espada': 4})]])
    _mestre(E, [['pessoa', q, 'dom_raro', 'poe', 'couro_bigorna'] for q in ('zeca', 'ivo')]); npc = []
    for q, cam in (('zeca', 'fio'), ('ivo', 'forja'), ('zeca', 'forja')):
        E2 = copy.deepcopy(E); npc.append(len(marcas(nivel.feito(E2, q, [], cam, 'a prova', fixo=TD.XP_NIVEL), q)))
    ok = calado and so_marca and hoje and prende and ordem and velho and npc == [1, 1, 0]
    return ok, (f"o Couro de Bigorna escondido: sem nome nem custo antes de o fardo pesar (a MESA, a linha, a frase da subida, o `poe` e o `par`: {'sim' if calado else 'NÃO'}); o `poe Força` com 1 ponto, "
                f"o evento só com a marca e a frase do dom ({'sim' if so_marca else 'NÃO'}), e daí a recusa de sempre ({'sim' if hoje else 'NÃO'}); a subida que prende o ponto o mostra no mesmo evento "
                f"({'sim' if prende else 'NÃO'}); a ordem que pedia Força ({'sim' if ordem else 'NÃO'}); o save velho, sem o nome ({'sim' if velho else 'NÃO'}); o NPC pelo molde (o fio, o guerreiro na forja, "
                f"o comum na forja: {npc}, {'certo' if npc == [1, 1, 0] else 'ERRADO'})" + ('' if ok else ' FALHA'))


def _frase_da_subida():
    """(o conserto da fase 3, REGRAS 31.12) todo caminho que dá experiência diz a subida e o dom que acordou: o feito do cânone (com o Sangue Largo desperto) e o grau novo do treino"""
    import ato
    E = _vila(23); E['gente']['eu']['nivel'] = TD.RAROS['sangue_largo']['desperta'].get('desde', 1); E['gente']['eu']['experiencia'] = 60          # (SÓ NO BANCO) o nível do `desde` com 60 de experiência
    _mestre(E, [['pessoa', 'eu', 'marca.desperta', 'poe', {'nivel_dobro': TD.RAROS['sangue_largo']['desperta']['n'] - 1}]])
    t = quieto(nivel.canone, E, 'eu', 'reino', 'a prova')                    # o cânone do reino (100): fecha o nível com um feito do dobro do 40 (80), e o Sangue Largo acorda
    canone = 'SUBIU' in t and 'acordou' in t
    E = _vila(24); _mestre(E, [['pessoa', 'eu', 'treino.espada', 'soma', 400]])
    t2 = quieto(ato._sobe_maestria, E, 'eu', 'espada'); treino = 'MAESTRIA' in t2 and 'experiência' in t2
    obra, bloco, amuleto = _frase_da_obra_com_feito(), _frase_do_bloco(), _frase_do_amuleto()
    pv_luta, grau_fim = _pv_da_luta(), _grau_depois_da_obra(); calada = _sem_experiencia()
    ok = canone and treino and obra and bloco and amuleto and pv_luta and grau_fim and calada
    return ok, (f"a frase do ato: no feito do cânone, a subida e o dom que acordou ({'sim' if canone else 'NÃO'}); no grau novo do treino, a experiência ({'sim' if treino else 'NÃO'}); "
                f"(a conferência do Dia 59) na obra com o feito primeiro, uma frase só com a experiência dos dois, igual ao estado ({'sim' if obra else 'NÃO'}); no bloco da masmorra que firma o grau de manha "
                f"({'sim' if bloco else 'NÃO'}); no amuleto ({'sim' if amuleto else 'NÃO'}); (o conserto F) na volta da luta, o PV do personagem é o do estado, com o da subida ({'sim' if pv_luta else 'NÃO'}); "
                f"o grau que firma depois da obra (o Mestre na forja, no amuleto, na leva da alquimia e na gravação Épicos) sai por último, e a última conta é a do estado; com o teto do dia cheio, na mesma linha e sem o ponto dobrado ({'sim' if grau_fim else 'NÃO'}); a luta ganha que não dá experiência diz por quê ({'sim' if calada else 'NÃO'})") + ('' if ok else ' FALHA')


def _sem_experiencia():
    """(o jogador de guerra) a luta ganha sem experiência diz por quê: o inimigo era pouco, o dia já deu o que cabe, ou quem o feriu foi outro; a que dá, e o duelo, nada dizem"""
    def diz(nivel_dele=1, meu=1, hoje=0, feri=True, duelo=False):
        E = _vila(27); p = E['gente']['eu']; p['nivel'] = meu; p['jogador'] = True
        if hoje: _mestre(E, [['pessoa', 'eu', 'marca.xp_dia', 'poe', [E['relogio']['dia'], hoje]]])
        S = luta.nova([estado.lutador(E, 'eu')], [gente('Ari', nivel_dele, cat=0)], inicio='perto', quieto=True); f = next(x for x in S['L'] if x['lado'] == 'A'); e = next(x for x in S['L'] if x['lado'] == 'B')
        e['estado'] = 'morto'; e['pv'] = 0; e['feriram'] = [f['nome']] if feri else ['Outro']; S['fim'] = 'A'
        if duelo: S['duelo'] = {'x': 1}
        return next((x for x in dons.volta(E, S, f, 'eu')[1] if x.startswith('sem experiência')), '')
    return 'era pouco para o nível 9' in diz(1, 9) and 'o que cabe num dia' in diz(1, 1, hoje=TD.XP_DIA) and 'não foi a mão de' in diz(1, 1, feri=False) and not diz(1, 1) and not diz(1, 1, feri=False, duelo=True)


def _pv_da_luta():
    """(o conserto F) a luta que fecha o nível do personagem (o 7 ao 8: o quarto de PV) volta ao estado: a linha "NOME: PV N" diz o PV que o estado guarda depois do evento (o da luta
    mais o da subida), e não o da luta"""
    import ato
    E = _vila(26); E['gente']['eu']['nivel'] = 7; E['gente']['eu']['experiencia'] = 95          # (SÓ NO BANCO)
    S = luta.nova([estado.lutador(E, 'eu')], [gente('Ari', 8, cat=0)], quieto=True, inicio='perto'); f, e = S['L']
    f['pv'] = f['pvmax'] - 40; f['feriram'] = [e['nome']]; e['feriram'] = [f['nome']]; e['pv'] = e['pvmax'] // 2; e['estado'] = 'fugiu'; e['agressor'] = f['nome']; S['r'] = 3; S['fim'] = 'A'
    pv_luta = f['pv']; t = quieto(ato.luta_fecha, E, S); q = E['gente']['eu']
    l_pv = next((l for l in t.split('\n') if l.strip().startswith(q['nome'] + ': PV')), '')
    return q['nivel'] == 8 and q['pv'] > pv_luta and l_pv.strip() == f"{q['nome']}: PV {q['pv']}"


def _grau_depois_da_obra():
    """(o conserto F) a obra Épica que firma o Mestre (o grau que pede o feito) no remate: na forja, no amuleto e (o conserto G) na leva da alquimia e na gravação do encanto. A frase da obra (a
    experiência dela, a conta do evento da obra) vem antes, e a do grau (que firma depois, com a conta de agora) por último; a última conta que se lê é a do estado. Antes, o grau saía antes e a
    última conta era a velha"""
    import re, oficio, alquimia, encanto, provas_oficio as PO, tabelas_oficio as O
    ok = True
    for of, obra in (('forja', 'peça'), ('encanto', 'peça'), ('alquimia', 'leva'), ('encanto', 'gravação')):
        for xp in (40, 90, None):                   # (a junção ao jogo) None: o teto do dia já cheio; sem a frase da experiência, o grau vai na mesma linha, sem o ponto dobrado
            if of == 'forja': E = PO.oficina_de_prova(21, nivel=4, afinidade=90, mao=4); peca = PO.espada(3)
            else:
                E = PO.oficina_de_prova(5, nivel=3, afinidade=90, mao=0); peca = oficio.molde('amuleto', 3, 'Amuleto de prova') if obra == 'peça' else None      # (o conserto G) a leva Épica de cura; a espada Épica em que se grava a luz
                estado.aplica(E, 'gera', [['pessoa', 'eu', f'maestria.{of}', 'poe', 4], ['lugar', 'vila', O.BANCA[of], 'poe', 4]] + ([['item', 'nasce', item('arma', 3, familia='espada', dono='eu')]] if obra == 'gravação' else []), texto='a prova')
            iid = f"i{E['itens']['seq']:04d}"
            _mestre(E, [['pessoa', 'eu', 'treino.' + of, 'poe', O.OFICIO_BLOCOS[6] + 5]] + ([['pessoa', 'eu', 'feitico', 'aprende', 'luz']] if obra == 'gravação' else [])); E['gente']['eu']['nivel'] = 5; E['gente']['eu']['experiencia'] = xp if xp is not None else 40      # (SÓ NO BANCO)
            if xp is None: E['gente']['eu'].setdefault('marca', {})['xp_dia'] = [E['relogio']['dia'], TD.XP_DIA]      # (SÓ NO BANCO) o teto do dia já cheio
            nid = None
            if O.pede_nucleo(3): estado.aplica(E, 'gera', [['item', 'nasce', dict(tipo='nucleo', cat=3, nome='Núcleo Épico de prova', dur=[1, 1], dono='eu', onde=None, de='bicho de prova', historia=[])]], texto='o núcleo'); nid = f"i{E['itens']['seq']:04d}"
            if obra != 'gravação': estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in (oficio.materia_da_obra(E, 'eu', peca) if peca else alquimia.materia_leva('cura', 3)).items()], onde='vila', texto='a matéria')
            R = (quieto(oficio.forjar, E, 'eu', peca, blocos=0, nucleo=nid) if peca else quieto(alquimia.fazer, E, 'eu', 'cura', 3, blocos=0, nucleo=nid) if obra == 'leva'
                 else quieto(encanto.gravar, E, 'eu', iid, 'luz', blocos=0, nucleo=nid))
            _mestre(E, [['obra', R['obra'], 'blocos', 'poe', E['itens']['obras'][R['obra']]['pede'] if obra == 'gravação' else O.blocos(3)]])
            with PO.com_dados(*[[20, 20]] * 4): R = quieto(oficio.remata, E, R['obra'])
            t = R['texto']; q = E['gente']['eu']; contas = re.findall(r'\((\d+) de 100\)', t); i_m = t.find(f'MAESTRIA: Mestre em {of}')
            if xp is None: ok = ok and q['maestria'].get(of) == 6 and i_m >= 0 and not contas and nivel.experiencia(q) == 40 and not re.search(r'(?<!\.)\.\.(?!\.)', t); continue
            ok = ok and q['maestria'].get(of) == 6 and len(contas) >= 2 and int(contas[-1]) == nivel.experiencia(q) and i_m > t.find('de experiência (') >= 0
    return ok


@contextlib.contextmanager
def _na_cd(m=0):
    """(o conserto H) SÓ NA PROVA: o dado de verdade é rolado e anotado, e as faces são postas (comuns, de 2 a 18: nenhum dado especial) para o total dar a CD + m, com o dom escondido
    dentro: com m menor que o dom, sem ele a obra sairia pior (o dom decide)"""
    import teste
    real, quatro = teste.rola, teste.rola_partes
    def rola(E_, o_que, atributo, contra, mais=0, quem=None, oculto=False, dom=0, rotulo=None, **kw):
        r = real(E_, o_que, atributo, contra, mais=mais, quem=quem, oculto=oculto, dom=dom, rotulo=rotulo, **kw); r.pop('d4', None)      # (o peso) as faces postas: sem os d4
        f = max(4, min(36, contra + m - (r['bonus'] + r['pena'] + mais + dom))); r['dados'] = [[f // 2], [f - f // 2]]
        r['total'] = f + r['bonus'] + r['pena'] + mais + dom; r['passou'] = r['total'] >= contra
        if dom: r['fez'] = r['total'] >= contra and r['total'] - dom < contra
        return r
    def rola_partes(*a, **kw):                              # (o Dia 310) a obra de quatro partes: o mesmo, repartido pelos quatro dados
        r = quatro(*a, **kw); dom = r.get('dom', 0); P = r['partes']; f = max(8, min(72, r['contra'] + m - dom - sum(x['mais'] for x in P)))
        for i, x in enumerate(P): x['dado'] = [f // 4 + (i < f % 4)]; x['soma'] = x['dado'][0] + x['mais']; x.pop('outro', None)
        r['dados'] = [x['dado'] for x in P]; r['total'] = sum(x['soma'] for x in P) + dom; r['passou'] = r['total'] >= r['contra']
        if dom: r['fez'] = r['passou'] and r['total'] - dom < r['contra']
        return r
    teste.rola, teste.rola_partes = rola, rola_partes
    try: yield
    finally: teste.rola, teste.rola_partes = real, quatro


def _dom_que_decide_na_obra():
    """(o conserto H) O DOM ESCONDIDO QUE DECIDE A OBRA, nas quatro (a forja, o amuleto, a leva da alquimia e a gravação do encanto; as Incomuns, com o Grande Dom escondido e o dado na
    CD: sem o dom, a obra sairia pior), no remate que firma o Treinado (o grau sem feito): o dom decide; a frase dele vem depois de '. ' (antes, na forja, no amuleto e na leva, colava na
    linha da obra sem ponto: 'i0003 Foi o dom'); nenhum ponto dobrado; e o grau sai certo: com o teto do dia cheio (sem a frase da experiência), na mesma linha, logo depois da frase do
    dom; com a experiência normal, por último, numa linha só dele. Devolve (passou, a frase)"""
    import re, oficio, alquimia, encanto, talento, provas_oficio as PO, tabelas_oficio as O
    res = []; dd = re.compile(r'(?<!\.)\.\.(?!\.)')
    for of, obra, nome in (('forja', 'peça', 'a forja'), ('encanto', 'peça', 'o amuleto'), ('alquimia', 'leva', 'a leva'), ('encanto', 'gravação', 'a gravação')):
        bons = []
        for xp in (40, None):                       # None: o teto do dia já cheio
            E = PO.oficina_de_prova(5, nivel=3, afinidade=90, mao=0); quem = E['gente']['eu']['nome']
            peca = PO.espada(1) if of == 'forja' else oficio.molde('amuleto', 1, 'Amuleto de prova') if obra == 'peça' else None
            estado.aplica(E, 'gera', [['pessoa', 'eu', f'maestria.{of}', 'poe', 2], ['lugar', 'vila', O.BANCA[of], 'poe', 4]] + ([['item', 'nasce', item('arma', 1, familia='espada', dono='eu')]] if obra == 'gravação' else []), texto='a prova')
            iid = f"i{E['itens']['seq']:04d}"
            _mestre(E, [['pessoa', 'eu', 'treino.' + of, 'poe', O.OFICIO_BLOCOS[4] + 5], ['pessoa', 'eu', 'dom', 'poe', {of: 2}]] + ([['pessoa', 'eu', 'feitico', 'aprende', 'luz']] if obra == 'gravação' else []))
            E['gente']['eu']['nivel'] = 5; E['gente']['eu']['experiencia'] = 40          # (SÓ NO BANCO)
            if xp is None: E['gente']['eu'].setdefault('marca', {})['xp_dia'] = [E['relogio']['dia'], TD.XP_DIA]      # (SÓ NO BANCO) o teto do dia já cheio
            mat = oficio.materia_da_obra(E, 'eu', peca) if peca else alquimia.materia_leva('cura', 1) if obra == 'leva' else encanto.essencia(1)
            estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in mat.items()], onde='vila', texto='a matéria')
            R = (quieto(oficio.forjar, E, 'eu', peca, blocos=0) if peca else quieto(alquimia.fazer, E, 'eu', 'cura', 1, blocos=0) if obra == 'leva'
                 else quieto(encanto.gravar, E, 'eu', iid, 'luz', blocos=0))
            _mestre(E, [['obra', R['obra'], 'blocos', 'poe', E['itens']['obras'][R['obra']]['pede']]])
            with _na_cd(0): R = quieto(oficio.remata, E, R['obra'])
            t = R['texto']; ls = t.split('\n'); lo = next((l for l in ls if 'Foi o dom' in l), ''); g = f"MAESTRIA: Treinado em {of}"
            grau = (lo == ls[-1] and lo.endswith(f"nas mãos de {quem}. {g}") if xp is None
                    else lo.endswith(f"nas mãos de {quem}.") and ls[-1].startswith(g + ' (') and sum('MAESTRIA' in l for l in ls) == 1)
            bons.append(bool(R.get('rolagem')) and talento.decidiu(R['rolagem']) and E['gente']['eu']['maestria'].get(of) == 4 and t.count('Foi o dom') == 1 and '. Foi o dom' in t
                        and not dd.search(t) and grau and (xp is not None or nivel.experiencia(E['gente']['eu']) == 40))
        res.append((nome, bons))
    ok = all(all(b) for _, b in res)
    return ok, ("(o conserto H) o dom escondido que decide a obra (a experiência normal / o teto do dia cheio): a frase do dom depois de ponto, sem ponto dobrado, e o grau por último, numa "
                "linha só dele, ou na mesma linha, logo depois do dom: " + ', '.join(f"{nome} {'/'.join('sim' if x else 'NÃO' for x in b)}" for nome, b in res) + ('' if ok else ' FALHA'))


def _tratar_com_dom():
    """(o conserto H) O TRATAR DE QUEM TEM O DOM DA CURA: a frase do dom fecha com ponto, e nem o fim da saída nem o grau de cura que firma ('. MAESTRIA') põem outro (antes, 'é um dom..' e
    'é um dom.. MAESTRIA'): no tratar em que o dom se mostra, no que firma o Treinado em cura e no de depois de mostrado. Devolve (passou, a frase)"""
    import re, magia_mundo as MM, provas_magia as PMg, tabelas_magia_mundo as W, tabelas_mundo as TMu, talento
    dd = re.compile(r'(?<!\.)\.\.(?!\.)'); res = []
    for caso in ('mostra', 'grau', 'visto'):
        E = PMg.vila(prata=300)
        PMg.gente(E, 'cur', 'Celsa', maestria={'cura': W.TRATAR_MAO[0]}, carga={'remédio': 2}, dom={'cura': 1}, **({'marca': {'dom_visto': 1}} if caso == 'visto' else {}))
        if caso == 'grau':                          # os blocos de cura a um do grau seguinte (o tratar soma 1 bloco de treino.cura)
            g = min(k for k in TMu.MAESTRIA_BLOCOS if k > W.TRATAR_MAO[0])
            _mestre(E, [['pessoa', 'cur', 'treino.cura', 'poe', talento.pede(E['gente']['cur'], 'cura', TMu.MAESTRIA_BLOCOS, g) - 1]], 'os blocos')
        E['gente']['eu']['pv'] -= 30; _mestre(E, [['ferida', 'eu', 'abre', 'braços', False]], 'ferido')          # (SÓ NO BANCO)
        t = quieto(MM.tratar, E, 'cur', 'eu'); fim = f"é um dom. MAESTRIA de Celsa: {T.MAESTRIAS[g]} em cura (" if caso == 'grau' else 'é um dom.'
        res.append(bool(talento.visto(E['gente']['cur'])) and not dd.search(t) and t.endswith('.') and (fim in t and E['gente']['cur']['maestria'].get('cura') == g if caso == 'grau' else t.endswith(fim)))
    ok = all(res)
    return ok, (f"(o conserto H) o tratar de quem tem o dom da cura fecha a frase do dom com um ponto só (no que o mostra, no que firma o grau de cura, no de depois): "
                + '/'.join('sim' if x else 'NÃO' for x in res) + ('' if ok else ' FALHA'))


def _bate(t, q, nv0):
    """(a conferência do Dia 59) a frase da subida diz o que o estado ficou: a experiência que fica e o nível novo"""
    return f"de experiência ({nivel.experiencia(q)} de {TD.XP_NIVEL}); ★ SUBIU AO NÍVEL {q['nivel']}" in t and q['nivel'] == nv0 + 1


def _frase_da_obra_com_feito():
    """(a conferência do Dia 59) a obra que fecha o feito primeiro (o Fogo Guardado: a peça de 4 efeitos), no nível 5 com 40: a frase é uma só, com a experiência da obra e a do feito
    (+80), e bate com o estado depois do evento (o nível 6 com 20); antes, dizia '+40 (80 de 100)'"""
    import oficio
    E = _vila(next(s for s in range(25, 400) if dons.feito_aberto(_vila(s), 'fogo_guardado')))
    E['gente']['eu']['nivel'] = 5; E['gente']['eu']['experiencia'] = 40          # (SÓ NO BANCO) o caso dos conferentes
    ef = []; t = oficio._dons_da_obra(E, 'eu', 'forja', 'vila', dict(cat=1, efeitos=[], efeitos_livres=4), None, {}, ef)
    g = sum(x[4] for x in ef if x[:3] == ['pessoa', 'eu', 'experiencia']); estado.aplica(E, 'forjar', ef, onde='vila', quem=['eu'], texto='a prova')
    return 'O Fogo Guardado' in t and t.startswith(f"+{g} de experiência") and g == 80 and _bate(t, E['gente']['eu'], 5)


def _frase_do_bloco():
    """(a conferência do Dia 59) o bloco da descida que firma o Iniciante de manha (o treino de quem procurou) e fecha o nível: a saída diz o grau e a subida"""
    import talento, masmorra as MS, provas_masmorra as PMs, tabelas_mundo as TMu, tabelas_masmorra as K
    E = PMs.vila(31); E['gente']['eu']['nivel'] = 5                         # (SÓ NO BANCO) o nível em que o Iniciante (10) dá 40
    quieto(MS.descer, E, 'eu', 'cripta', luz='tocha', quem_luz='eu'); p = E['gente']['eu']
    _mestre(E, [['pessoa', 'eu', 'experiencia', 'soma', 95 - nivel.experiencia(p)], ['pessoa', 'eu', 'treino.manha', 'poe', talento.pede(p, 'manha', TMu.MAESTRIA_BLOCOS, 2) - 1],
                ['pessoa', 'eu', 'marca.masmorra', 'poe', dict(MS.descida(p), treino=['eu'], lances=K.LANCES_BLOCO)]])
    L = []; quieto(MS._bloco, E, 'eu', L); t = ' '.join(L)
    return 'MAESTRIA: ' in t and 'em manha' in t and _bate(t, E['gente']['eu'], 5)


def _frase_do_amuleto():
    """(a conferência do Dia 59) o amuleto Comum (a obra de peça do encanto, pelo oficio._remata_forja) que fecha o nível: a saída diz a subida"""
    import oficio, provas_oficio as PO
    E = PO.oficina_de_prova(5, nivel=3, afinidade=70, mao=0); estado.aplica(E, 'gera', [['pessoa', 'eu', 'maestria.encanto', 'poe', 4], ['lugar', 'vila', 'runas', 'poe', 3]], texto='a prova')
    E['gente']['eu']['nivel'] = 5; E['gente']['eu']['experiencia'] = 95       # (SÓ NO BANCO)
    R = quieto(PO.obra_de, E, oficio.molde('amuleto', 0, 'Amuleto de prova'), [15], [15])
    return R.get('fim') == 'acertou' and _bate(R['texto'], E['gente']['eu'], 5)


# ---------- DN8 O FEITO PRIMEIRO ----------
def dn8(n):
    iguais = True; sete = True; cron = True
    for s in range(1, 2001):
        a = TD.feitos_vale(s); b = TD.feitos_vale(s); c = TD.feitos_cronica(s)
        iguais = iguais and a == b; sete = sete and len(a) == len(set(a)) == 7 and all(k in TD.FEITOS for k in a)
        cron = cron and set(c) <= set(a) and TD.FEITOS_CRONICA[0] <= len(c) <= TD.FEITOS_CRONICA[1]
    recusa = 0; segundo = 0; tres = 0; mundos = 0; terceiro_ok = True
    for s in range(1, 401):                         # os mundos de rascunho: o dono, o segundo, o terceiro
        E = _vila(s); abertos = [k for k in dons.feitos_vale(E) if dons.feito_aberto(E, k)]
        if len(abertos) < 3: continue
        mundos += 1
        _mestre(E, [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=10, atributos={a: 50 for a in T.ATRIBUTOS[:6]}, lugar='vila', grau_oficio='diarista', maestria={}, moedas=0)]])
        k1, k2, k3 = abertos[:3]
        for k in (k1, k2, k3):
            _amanha(E); ef = dons.feito(E, 'eu', k, 'vila')
            if ef: _mestre(E, ef)
        p = E['gente']['eu']; tres += len(dons.feitos(p)) > 2
        terceiro_ok = terceiro_ok and len(dons.feitos(p)) == 2 and (E['mundo'].get('feitos') or {}).get(k3, {}).get('dom') is False
        if dons.feito(E, 'zeca', k1, 'vila'): segundo += 1
        try:                                        # o evento que forçasse o segundo dono (fora do evento do Mestre, que corrige à mão): recusado
            estado.aplica(E, 'luta', [['mundo', 'feitos', k1, 'poe', dict(quem='zeca', dia=E['relogio']['dia'], ev=E['relogio']['eventos'] + 1, dom=True)], ['pessoa', 'zeca', 'dons_feito', 'junta', k1]], texto='a prova')
        except SystemExit: recusa += 1
        try: _mestre(E, [['pessoa', 'eu', 'dons_feito', 'junta', k3]]); tres += 1         # nem o evento do Mestre põe um terceiro dom de feito
        except SystemExit: pass
    ok = iguais and sete and cron and segundo == 0 and recusa == mundos and tres == 0 and terceiro_ok and mundos > 0
    return [("DN8 O FEITO PRIMEIRO (2.000 mundos de rascunho): a mesma semente dá os mesmos 7 (a crônica fecha 1 ou 2 deles); o feito com dono recusa o segundo; ninguém com 3",
             f"a mesma semente, os mesmos 7: {'sim' if iguais and sete else 'NÃO'}; a crônica dentro deles: {'sim' if cron else 'NÃO'} · em {mundos} mundos com três feitos abertos: o segundo a fazer não ganhou em "
             f"{mundos - segundo} (o evento que o forçasse foi recusado em {recusa}); com três feitos, ninguém tem 3 dons ({tres} com 3), e o terceiro dá a fama, não o dom: {'sim' if terceiro_ok else 'NÃO'}", ok)]


# ---------- NV1 O RITMO ----------
MISTURA = ((51, (0.45, 0.45, 0.10, 0, 0, 0)), (131, (0.15, 0.45, 0.32, 0.08, 0, 0)), (356, (0.05, 0.30, 0.45, 0.15, 0.05, 0)), (10 ** 6, (0.0, 0.20, 0.45, 0.25, 0.08, 0.02)))
BLOCOS = (1, 3, 9, 27, 81, 243)
INIMIGOS = ((10, 0), (20, 1), (25, 1), (35, 1), (50, 2), (45, 2), (55, 2), (55, 2), (90, 3), (100, 3), (150, 4), (8, 0), (15, 1), (45, 2), (20, 1), (100, 3), (10, 0), (90, 3), (22, 1),
            (50, 2), (55, 2), (40, 2), (60, 2), (55, 2), (100, 3), (6, 0), (12, 0), (20, 1), (30, 1))      # os bichos, as criaturas e os salteadores do motor: (nível, conjunto)
GRAUS_VIDA = dict(ferreiro=((60, 2), (100, 6), (150, 4), (200, 4), (290, 8), (320, 4)), caca=((55, 2), (70, 4), (110, 6), (160, 2), (200, 4), (260, 4), (330, 8), (360, 6)))


def carreira(perfil, seed, dias=900, sl=None):
    """uma carreira de Ferord desde o Dia 35, nível 5 (o modelo do desenho, D4 2.2; com a régua, os níveis e os tetos de verdade: tabelas_dons). A forja segue a escada de 10.8 (a obra
    inteira em 70%, uma abaixo em 25%, perdida em 5%); ele veste o que forja e só luta com quem a peça dele vence; os graus novos vêm nos dias da escada; o lugar novo, às vezes.
    (O conserto da fase 3) `marcos['sl']`: o dia em que o Sangue Largo despertaria (o nível fechado pelo maior feito do dia, pela regra de `sl`, a de agora se None)"""
    sl = sl or TD.RAROS['sangue_largo']['desperta']; sl_n = 0
    r = random.Random(seed); nv = 5; x = 0; marcos = {}; primeira = set(); lugares = 0
    forja = dict(ferreiro=0.75, caca=0.50)[perfil]; luta_p = dict(ferreiro=0.10, caca=0.30)[perfil]; viaja = dict(ferreiro=0.02, caca=0.05)[perfil]
    for dia in range(35, 35 + dias):
        feitos = []; fixo = 0
        if r.random() < forja:
            mx = next(m for d, m in MISTURA if dia < d); p_obra = 3.5 / sum(a * b for a, b in zip(mx, BLOCOS)); k = int(p_obra) + (1 if r.random() < p_obra - int(p_obra) else 0)
            for _ in range(k):
                c = r.choices(range(6), mx)[0]; u = r.random(); c = c if u < 0.70 else max(0, c - 1) if u < 0.95 else None
                if c is None: continue
                feitos.append(TD.NIVEL_OBRA[c] * (2 if c not in primeira and c >= TD.PRIMEIRA_DESDE else 1)); primeira.add(c)
        if r.random() < luta_p:
            g = 1 if dia < 70 else 2 if dia < 160 else 3 if dia < 380 else 4; cand = [(a, c) for a, c in INIMIGOS if c <= g]
            for _ in range(r.randint(1, 3)): a, c = r.choice(cand); feitos.append(a * 2 ** (c - g))
        if lugares < 15 and r.random() < viaja: lugares += 1; fixo += TD.LUGAR_NOVO
        feitos += [TD.NIVEL_GRAU[g] for d, g in GRAUS_VIDA[perfil] if d == dia]
        x += min(TD.XP_DIA, sum(TD.xp(f, nv) for f in feitos) + fixo)
        while x >= TD.XP_NIVEL:
            x -= TD.XP_NIVEL
            if nv >= sl.get('desde', 0) and feitos and max(feitos) >= 2 * nv: sl_n += 1
            nv += 1
            if sl_n >= sl['n'] and 'sl' not in marcos: marcos['sl'] = dia
        for alvo in (10, 20, 40):
            if nv >= alvo and alvo not in marcos: marcos[alvo] = dia
    return marcos


def nv1(n):
    med = {}
    for perfil in ('ferreiro', 'caca'):
        ms = [carreira(perfil, s) for s in range(300)]
        for alvo in (10, 20, 40):
            ds = sorted(m.get(alvo, 10 ** 6) for m in ms); med[(perfil, alvo)] = ds[len(ds) // 2]
    f10, f20, c20, c40 = med[('ferreiro', 10)], med[('ferreiro', 20)], med[('caca', 20)], med[('caca', 40)]
    ok = 55 <= f10 <= 75 and 160 <= f20 <= 220 and 100 <= c20 <= 130 and 330 <= c40 <= 400
    diz = lambda d: f"Dia {d}" if d < 10 ** 6 else 'não chega'
    return [("NV1 O RITMO (300 carreiras de Ferord, a variante A, desde o Dia 35 no nível 5, com a régua de verdade): o ferreiro chega ao 10 entre os Dias 55 e 75 e ao 20 entre 160 e 220; o que caça, ao 20 entre 100 e 130 e ao 40 entre 330 e 400",
             f"o ferreiro: 10 no {diz(f10)}, 20 no {diz(f20)} · o que caça: 10 no {diz(med[('caca', 10)])}, 20 no {diz(c20)}, 40 no {diz(c40)} (a mediana)", ok)]


# ---------- NV2 O MUNDO FAZ SENTIDO ----------
PAPEIS = (('aprendiz', 'a obra Comum', (5,), ('aprendiz',)), ('ferreiro de vila', 'a Incomum e a Rara', (10, 20), ('ferreiro',)),
          ('guarda', 'o salteador, de peça igual', (6, 30), ('guarda',)), ('caçador', 'a corça e o javali, o lobo às vezes', (4, 10, 20), ('caçador',)),
          ('capitão e senhor', 'o veterano, o dono da frente', (25, 45), ('capitão', 'senhor')), ('veterano', 'o bicho de grau C, de peça igual', (40, 60), ('veterano',)),
          ('Lenda', 'o grau B e A, de peça igual', (90, 150), ('Lenda',)))


def para(D):
    """o nível em que quem vive de feitos de nível D para (a régua: de 1, um feito por vez, até não dar mais nada)"""
    nv = 1; x = 0
    while nv < 1000:
        g = TD.xp(D, nv)
        if g <= 0: return nv
        x += g
        while x >= TD.XP_NIVEL: x -= TD.XP_NIVEL; nv += 1
    return nv


def nv2(n):
    import tabelas_regiao as RG
    faixa = {k: v[0] for k, v in RG.PAPEL.items()}; faixa.update({diz: nv for _, nv, _, _, diz in RG.RIVAIS})
    linhas = []; ok = True
    for nome_, o_que, Ds, mundo in PAPEIS:
        tetos = [para(D) for D in Ds]; dentro = all(1.5 * D < t <= 1.5 * D + 1 for D, t in zip(Ds, tetos))
        meds = [(faixa[m][0] + faixa[m][1]) / 2 for m in mundo if m in faixa]; cabe = all(md <= max(tetos) for md in meds)
        ok = ok and dentro and cabe
        linhas.append(f"{nome_} ({o_que}, {'–'.join(str(d) for d in Ds)}): para no {'–'.join(str(t) for t in tetos)}; o mundo gerado, mediana {', '.join(str(round(m)) for m in meds)}" + ('' if dentro and cabe else ' FORA'))
    return [("NV2 O MUNDO FAZ SENTIDO: quem vive de feitos de nível D para logo acima de 1,5 × D (a régua); a mediana de cada papel no mundo gerado cabe no teto dos feitos dele",
             ' · '.join(linhas), ok)]


# ---------- NV3, NV4 e B3: o item decide ----------
PIOR_TEC = (('o Corte Fundo', dict(habilidades={'corte_fundo': 1})), ('a Roda do Aprendiz com maça', dict(habilidades={'roda': 1}, fam='maça')),
            ('os Trunfos do Perito', dict(habilidades={'trunfos': 3})))      # (o conserto da fase 3) o Peso enchendo pela técnica de cada jeito que se joga (a Roda: o fecho)


def nv34(n):
    m4 = dict(maestria=4); fv = {'Força': 10, 'Vigor': 10}      # o Sangue Largo +20 no pior que o par e a metade deixam (metade Força, metade Vigor)
    specs = [dict(nivel_com=40, nivel_sem=5, com=dict(m4), sem=dict(m4), n=n),                                              # NV4: o 40 pelo molde contra o 5
             dict(nivel_com=40, nivel_sem=5, com=dict(m4, base_nivel=5, mais_at={'Vigor': 18, 'Força': 17}), sem=dict(m4), n=n),   # NV4: o pior que o par e a metade deixam
             dict(nivel_com=40, nivel_sem=5, com=dict(m4), sem=dict(m4, cat=R + 1, arm=R), n=n)]                              # NV3: o 40 contra o 5 de arma uma acima
    for _, tec in PIOR_TEC:                                 # o pior acúmulo de dons (o Grande Dom, o Peso que enche pela técnica, o Sangue Largo +20 metade Força, metade Vigor), com cada técnica
        pior = dict(tec, dom=gd(tec.get('fam', FAM)), dom_raro='peso_mao', mais_at=fv)
        specs += [dict(nivel=50, com=dict(pior, cat=R - 1, arm=R), sem=dict(tec), n=n),          # NV3: com a arma uma abaixo
                  dict(nivel=50, com=dict(pior), sem=dict(tec, cat=R + 1), n=n),                 # B3: contra o conjunto uma acima
                  dict(nivel=50, com=dict(pior), sem=dict(tec, cat=R + 2), n=n)]                 # B3: contra o conjunto duas acima
    res = [50 + x for x in pool(specs, 35000)]; a, b, c = res[:3]; trios = [res[3 + 3 * i: 6 + 3 * i] for i in range(len(PIOR_TEC))]
    d = max(t[0] for t in trios); e = max(t[1] for t in trios); f = max(t[2] for t in trios)
    det = ' · '.join(f"{nm}: {_p(t[0])}, o Épico vence {_p(100 - t[1])}, o Único {_p(100 - t[2])}" for (nm, _), t in zip(PIOR_TEC, trios))
    # ninguém acima de 100 pela subida: quem já está no 99 e sobe muitas vezes (o personagem pela ordem, o NPC pelo molde)
    acima = 0
    for s in range(1, 41):
        E = _vila(s)
        _mestre(E, [['pessoa', 'eu', 'atributos.Força', 'poe', 99], ['pessoa', 'eu', 'atributos.Vigor', 'poe', 99],
                    ['pessoa', 'eu', 'marca.ordem_par', 'poe', {c: TD.PARES[c][0] for c in TD.PARES}]])
        for _ in range(30):
            _amanha(E); ef = nivel.feito(E, 'eu', [], 'forja', 'a prova', fixo=TD.XP_NIVEL)
            if ef: _mestre(E, ef)
        acima += sum(1 for v in E['gente']['eu']['atributos'].values() if v > TD.TETO_ATRIBUTO)
    return [(f"NV3 A SUBIDA NÃO VENCE O ITEM: o 40 contra o 5 de arma uma acima, até 15% (medido 11,6%); o pior acúmulo de dons (o Grande Dom, o Peso da Mão enchendo pela técnica de dano, o Sangue Largo +20 metade Força e metade Vigor), com a técnica que mais o enche, com a arma uma abaixo, até 15% (medido 11,4%) ({n} lutas por linha)",
             f"o 40 contra o 5 de arma Épica: {_p(c)} · o pior acúmulo com a arma Incomum, contra o igual de arma Rara, no pior das técnicas: {_p(d)} ({det})", c <= 15 and d <= 15),
            (f"NV4 OS PONTOS: o 40 contra o 5 de 55 a 70% (medido 60,8% pelo molde, 66,9% no pior que se deixa); ninguém acima de 100 pela subida ({n} lutas por linha)",
             f"o 40 pelo molde: {_p(a)} · o 40 com metade no Vigor e metade na Força (o pior que o par e a metade deixam): {_p(b)} · atributos acima de 100 em 40 vidas que sobem 30 vezes do 99: {acima}",
             55 <= a <= 70 and 55 <= b <= 70 and acima == 0),
            (f"B3 O ITEM DECIDE (os dons): o topo do sistema (o Grande Dom, o Peso da Mão com a técnica de dano e o Sangue Largo +20), no pior das técnicas, contra o conjunto uma categoria acima, sem nada: o de cima vence 60% ou mais; contra o conjunto DUAS acima, 85% ou mais ({n} lutas por linha)",
             f"no pior das técnicas, o conjunto Épico vence {_p(100 - e)} · o Único vence {_p(100 - f)}", 100 - e >= 60 and 100 - f >= 85)]


# ---------- B2, NV5 e NV6: a forja ----------
def _ferreiro(E, mao, afin, oficina=3, alcance=None, dom_forja=0):
    ef = [['lugar', 'vila', 'oficina', 'poe', oficina], ['pessoa', 'eu', 'maestria.forja', 'poe', mao]]
    if alcance is not None: ef += [['lugar', 'vila', 'preparo', 'poe', dict(fogo=alcance, bigorna=alcance)], ['pessoa', 'eu', 'marca.prep_receita', 'poe', alcance], ['pessoa', 'eu', 'marca.prep_ajudante', 'poe', alcance]]
    if dom_forja: ef += [['pessoa', 'eu', 'dom', 'poe', {'forja': dom_forja}], ['pessoa', 'eu', 'marca.dom_visto', 'poe', 1]]
    _mestre(E, ef); E['gente']['eu']['atributos']['Afinidade'] = afin


def _com_dons(E, raro='mao_ourives', jura_=True, fogo=True):
    """o ferreiro com todos os dons de prumo que cabem numa pessoa: o dom raro (a Mão de Ourives, ou a Fome de Crescer acesa na forja), a Jura do Ferro Dado, o Fogo Guardado"""
    ef = [['pessoa', 'eu', 'dom_raro', 'poe', raro]]
    if raro == 'fome_crescer': ef.append(['pessoa', 'eu', 'marca.desejo', 'poe', dict(caminho='forja', frase='a peça que ninguém fez', dia=1)])
    if jura_: ef.append(['pessoa', 'eu', 'juramento', 'poe', dict(chave='ferro_dado', dia=1, onde='vila')])
    if fogo:
        k = 'fogo_guardado'; ef += [['mundo', 'feitos', k, 'poe', dict(quem='eu', dia=E['relogio']['dia'], ev=E['relogio']['eventos'] + 1, dom=True)], ['pessoa', 'eu', 'dons_feito', 'junta', k]]
    estado.aplica(E, 'mestre', ef, texto='os dons do ferreiro de prova')


def b2(n):
    import oficio
    dif = 0.0; casos = 0
    for soma in range(20, 341, 5):                  # a régua da faixa com o prumo de cada dom (e de todos juntos, no teto de 5): a categoria igual à do dist_valor
        for teto in range(0, 6):
            ref = oficio.dist_valor(soma, teto)
            for pr in sorted({TD.OURIVES, TD.FOME_PRUMO, TD.JURAS['ferro_dado']['prumo'], TD.FEITOS['fogo_guardado']['prumo'], O.PRUMO_MAX}):
                d = oficio.dist_efeitos(soma, teto, prumo=min(O.PRUMO_MAX, pr)); cat = {}
                for k, q in d.items(): cat[k[0]] = cat.get(k[0], 0) + q
                dif = max(dif, max(abs(cat.get(c, 0) - ref.get(c, 0)) for c in set(cat) | set(ref))); casos += 1
    iguais = 0; vez = 0; prumos = set()                 # a conta da Lei do Valor de verdade (oficio.valor): com os dons e sem, o mesmo total, o mesmo teto, as mesmas chances
    for raro in ('mao_ourives', 'fome_crescer'):
        for mao, afin, cat in ((2, 40, 1), (4, 60, 2), (6, 80, 3), (8, 100, 5)):
            E0 = _vila(1); _ferreiro(E0, mao, afin); E1 = _vila(1); _ferreiro(E1, mao, afin); _com_dons(E1, raro)
            c0 = oficio.valor(E0, 'eu', cat); c1 = oficio.valor(E1, 'eu', cat); vez += 1; prumos.add(c1['fx'].get('prumo', 0))
            iguais += c0['soma'] == c1['soma'] and c0['teto'] == c1['teto'] and c0['chances'] == c1['chances']
    laco_ok = 0; laco_n = 0                         # o Laço de Núcleo: +1 na conta dos efeitos (no teto; a sobra enche); a saída (a categoria) é a mesma
    for total in range(40, 420, 11):
        for teto in range(0, 6):
            x = oficio._resolve(total, 0, 0, teto, -1)
            if x['cat'] is None or x.get('salva'): continue
            a = oficio.conta_efeitos(x); b = oficio.conta_efeitos(x, laco=1); laco_n += 1
            laco_ok += b['n'] == a['n'] + 1 and b['livres'] + b['cheios'] >= a['livres'] + a['cheios'] and b['livres'] <= b['teto']
    return [("B2 A CATEGORIA NÃO MUDA (os dons da forja): com o prumo de cada dom (a Mão de Ourives, a Fome de Crescer, a Jura do Ferro Dado, o Fogo Guardado; todos juntos no teto de 5), a chance de cada categoria igual à do dist_valor (diferença até 1e−12, sem exceção); na conta de verdade, o mesmo total, o mesmo teto, as mesmas chances; o Laço de Núcleo só soma efeito",
             f"{casos} casos da régua: a diferença máxima {dif:.1e} · a conta de verdade com os dons (o prumo {', '.join(str(x) for x in sorted(prumos))}): igual à sem os dons em {iguais} de {vez} · o Laço de Núcleo: +1 na conta dos efeitos, no teto, em {laco_ok} de {laco_n} saídas",
             dif <= 1e-12 and iguais == vez and laco_ok == laco_n)]


def nv5(n):
    import oficio, provas_oficio as PO
    E = PO.ferreiro_de('melhor possível'); v0 = oficio.valor(E, 'eu', 5); _com_dons(E); v1 = oficio.valor(E, 'eu', 5); s, c = v0['chances'].get(5, 0), v1['chances'].get(5, 0)
    a0, a1 = PO._resumo(v0['soma'], v0['teto'], v0['ferramenta_cat'])['efeitos'], oficio.efeitos_de(v1)['efeitos']
    return [("NV5 A LENDÁRIA NÃO SOBE: o melhor ferreiro possível (a mão Lendária, os atributos em 100, as ferramentas Lendárias, a melhor oficina, o preparo todo; a meta do Dia 310), agora com todos os dons de prumo, faz a Lendária de 60 a 85% (e igual ao de sem os dons: o prumo é só dos efeitos)",
             f"com os dons: {_p(100 * c)} (sem: {_p(100 * s)}); a mesma soma ({v1['soma']:+d}); o prumo dos dons {v1['fx'].get('prumo', 0)} (só nos efeitos: {a0:.2f} → {a1:.2f} por obra)".replace('.', ','),
             0.60 <= c <= 0.85 and v1['chances'] == v0['chances'] and v1['soma'] == v0['soma'] and a1 > a0)]


def nv6(n):
    """(o Dia 310: a promessa virou do avesso, a pedido do jogador: "nos outros saves até a Sorte que eu upava contava") antes, a Afinidade da subida não entrava na Lei do Valor"""
    import oficio, provas_oficio as PO, tabelas_oficio as TO
    casos = 0; ruins = []; magia_vê = magia_casos = 0
    b = lambda v: 5 + (v - 50) // 5                                            # (a régua da obra, escrita aqui de novo)
    for mao in (0, 4, 8):
        for base in (40, 55, 70):
            for k in (5, 12, 25):
                for atr in PO.NOVE:
                    for cat in (0, 3):
                        for of in ('forja', 'couro'):
                            for q in TO.QUARTOS:
                                c = {}
                                for como in ('sem', 'berço', 'subida', 'uso'):       # o mesmo valor, por três caminhos: nasceu assim, a subida pôs, o uso pôs
                                    E = _vila(1); _ferreiro(E, mao, 50); PO.doze(E, {atr: base + (0 if como == 'sem' else k)}); p = E['gente']['eu']
                                    if como in ('subida', 'uso'): p.setdefault('marca', {})['postos' if como == 'subida' else 'uso'] = {atr: k}
                                    c[como] = oficio.valor(E, 'eu', cat, of, quarto=q)
                                conta = sum(a == atr for x in c['sem']['partes'] for a, _, _ in x['atributos']); casos += 1        # em quantos lugares das quatro partes ele entra (2 no que é em dobro)
                                if not (c['berço']['soma'] == c['subida']['soma'] == c['uso']['soma'] == c['sem']['soma'] + conta * (b(base + k) - b(base)) and c['berço']['chances'] == c['subida']['chances'] == c['uso']['chances']): ruins.append((mao, base, k, atr, cat, of, q))
                for of in ('encanto', 'alquimia'):
                    E2 = _vila(1); _ferreiro(E2, mao, base + k); E2['gente']['eu'].setdefault('marca', {})['postos'] = {'Afinidade': k}; E3 = _vila(1); _ferreiro(E3, mao, base)
                    magia_casos += 1; magia_vê += oficio.conta(E2, 'eu', 0, of)['soma'] - oficio.conta(E3, 'eu', 0, of)['soma'] == (base + k) // 10 - base // 10
    entra = {atr for of in ('forja', 'couro') for cat in (0, 3) for q in TO.PARTES + TO.QUARTOS for atr in TO.atributos_da_parte(q, of, cat)}
    return [("NV6 A LEI DO VALOR VÊ TUDO O QUE ELE SOBE: os nove atributos da obra contam igual venham do berço, da subida (marca.postos) ou do uso (marca.uso), na forja e no couro (a mesma soma, as mesmas chances), e cada um soma o que a régua dele diz; no encanto e na alquimia, a Afinidade de agora também",
             f"{casos} contas (a mão de 0 a 8, o atributo de 40 a 70 e de 5 a 25 pontos a mais, com e sem núcleo, o acaso e a paciência): {len(ruins)} erradas" + (f' ({ruins[:2]})' if ruins else '') + f"; os que entram: {', '.join(x for x in PO.NOVE if x in entra)}; no encanto e na alquimia, a subida conta em {magia_vê} de {magia_casos}",
             not ruins and entra == set(PO.NOVE) and magia_vê == magia_casos)]


# ---------- DN9 O FARDO SE PAGA (o conserto da fase 3) ----------
def _vive(semente, grau, sl, dias=90, renda=None):
    """o robô que trabalha a jornada do grau dele (ou ganha só `renda` de prata por dia, como o mudo do provas_ano) e come o que a fome pede: (vivo no fim, a maior fome, o dia em que acabou)"""
    import ato, tabelas_mundo as M
    E = _vila(semente, ); _mestre(E, [['pessoa', 'eu', 'grau_oficio', 'poe', grau]] + ([['pessoa', 'eu', 'dom_raro', 'poe', 'sangue_largo']] if sl else []))
    fome = 0; quieto(ato.passa, E, 'eu', (M.BLOCOS_DIA - E['relogio']['bloco']) % M.BLOCOS_DIA, 'esperar', para=False) if E['relogio']['bloco'] else None      # o dia começa na meia-noite
    def come():
        nonlocal fome
        fome = max(fome, E['gente']['eu']['corpo']['fome'])
        while E['gente']['eu']['corpo']['fome'] >= 3 and E['gente']['eu']['moedas'] >= 1: quieto(ato.comer, E, 'eu')
    for d in range(dias):
        try:
            quieto(ato.dormir, E, 'eu', 2, para=False); come()
            if renda is None: quieto(ato.trabalhar, E, 'eu', 2)
            else: quieto(ato.passa, E, 'eu', 2, 'trabalhar', esforco='pesado', mais=lambda i: [['estoque', 'vila', 'prata', 'soma', -1], ['pessoa', 'eu', 'moedas', 'soma', 1]] if i < renda else [], para=False)
            come(); quieto(ato.passa, E, 'eu', M.BLOCOS_DIA - E['relogio']['bloco'], 'esperar', para=False); come()
        except SystemExit: return E['gente']['eu']['estado'] == 'vivo' and False, fome, d + 1
        if E['gente']['eu']['estado'] != 'vivo': return False, fome, d + 1
    return True, fome, dias


def dn9(n):
    """DN9 (o conserto da fase 3) O FARDO DO SANGUE LARGO SE PAGA: o robô que trabalha a jornada (de aprendiz, e de diarista) e come o que a fome pede vive 90 dias com o Sangue Largo
    (a fome a cada bloco pede duas refeições por dia); o que ganha só 2 de prata por dia (o mudo do provas_ano) não vive: é o fardo, medido de frente"""
    res = {}
    for grau in ('aprendiz', 'diarista'):
        for sl in (True, False): res[(grau, sl)] = _vive(81, grau, sl)
    mudo = _vive(82, 'diarista', True, renda=2)
    ok = all(res[(g, True)][0] and res[(g, True)][1] < 7 for g in ('aprendiz', 'diarista')) and all(res[(g, False)][0] for g in ('aprendiz', 'diarista'))
    diz = lambda r: f"vive os 90 dias (a fome chegou a {r[1]})" if r[0] else f"NÃO VIVE (parou no dia {r[2]}, a fome a {r[1]})"
    return [("DN9 O FARDO SE PAGA (o conserto da fase 3): o robô que trabalha a jornada e come o que a fome pede vive 90 dias com o Sangue Largo; o que ganha só 2 de prata por dia, não (o fardo, de frente)",
             f"o aprendiz com o Sangue Largo: {diz(res[('aprendiz', True)])} (sem: {diz(res[('aprendiz', False)])}) · o diarista com o Sangue Largo: {diz(res[('diarista', True)])} (sem: {diz(res[('diarista', False)])}) · "
             f"o de 2 de prata por dia com o Sangue Largo (como o mudo): {diz(mudo)}", ok)]


def dn10(n):
    """DN10 (o conserto da fase 3) OS VÍCIOS DE LUTA, TRÊS JUNTOS, ATÉ +5 (7.9; tabelas_dons.VICIO_LUTA_MAX): o corte limpo, o cabo comprido e o pé plantado juntos, perto e longe,
    com espada e com lança, contra o igual sem vício"""
    tres = ['corte_limpo', 'cabo_comprido', 'pe_plantado']; specs = []; nomes = []
    for fam in ('espada', 'lança'):
        for ini in ('perto', 'longe'): specs.append(dict(nivel=50, inicio=ini, base=dict(fam=fam), com=dict(vicios=tres), n=n)); nomes.append(f"{fam}, {ini}")
    res = pool(specs, 36000); ok = all(x <= TD.VICIO_LUTA_MAX for x in res)
    return [(f"DN10 OS VÍCIOS DE LUTA (o conserto da fase 3): o corte limpo, o cabo comprido e o pé plantado juntos, até +{TD.VICIO_LUTA_MAX} ({n} lutas por linha)",
             ' · '.join(f"{nm}: {_f(x)}" for nm, x in zip(nomes, res)), ok)]


# ---------- B0 A LUTA DE SEMPRE ----------
def b0(n):
    """B0 A LUTA DE SEMPRE (fase 3): as lutas de hoje, sem nada novo (gente, bichos e magia, ao acaso, com semente fixa), no motor de antes da fase 3 (B0_REF) e no de agora,
    com a escada do medo ligada: iguais, dado por dado"""
    import provas
    aqui = os.path.dirname(os.path.abspath(__file__)); k = max(300, n // 10); tmp = tempfile.mkdtemp(prefix='m10_b0f3_')
    try:
        raiz = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=aqui, capture_output=True, text=True).stdout.strip()
        if not raiz: return [('B0 A LUTA DE SEMPRE (fase 3)', f'fora do git (sem o motor de antes, {B0_REF}): não conferido', False)]      # (a conferência do Dia 59) antes do git archive: com cwd='' ele quebrava (FileNotFoundError)
        arq = subprocess.run(['git', 'archive', B0_REF, 'motor10'], cwd=raiz, capture_output=True)
        if arq.returncode: return [('B0 A LUTA DE SEMPRE (fase 3)', f'sem o motor de antes no git ({B0_REF}): não conferido', False)]
        subprocess.run(['tar', '-x', '-C', tmp], input=arq.stdout, check=True)
        script = os.path.join(tmp, 'b0_lutas.py'); open(script, 'w', encoding='utf-8').write(provas._B0_SCRIPT.replace("if hasattr(luta, 'ESCADA'): luta.ESCADA = False\n", ''))
        res = {}
        for nome_, pasta in (('antes', os.path.join(tmp, 'motor10')), ('agora', aqui)):
            sai = os.path.join(tmp, f'{nome_}.json')
            r = subprocess.run([sys.executable, script, pasta, str(k), sai], capture_output=True, text=True)
            if r.returncode: return [('B0 A LUTA DE SEMPRE (fase 3)', f'o motor {nome_} quebrou: {r.stderr[-300:]}', False)]
            res[nome_] = json.load(open(sai, encoding='utf-8'))
        # (fase 5b) a luta COM magia muda pelo desenho (a régua dos 24 e o robô: DESENHO da magia 5, 3 e 5.3); a que se confere dado por dado é a luta SEM magia
        sem = sum(1 for x in res['agora'] if not x.get('mg'))
        dif = [a['i'] for a, b in zip(res['antes'], res['agora']) if a['h'] != b['h'] and not b.get('mg')]
        dif_mg = [a['i'] for a, b in zip(res['antes'], res['agora']) if a['h'] != b['h'] and b.get('mg')]
    finally: shutil.rmtree(tmp, ignore_errors=True)
    return [(f'B0 A LUTA DE SEMPRE (fase 3): {k} lutas ao acaso sem nada novo (gente, bichos e magia), no motor de antes da fase 3 ({B0_REF}) e no de agora, com a escada do medo ligada: as SEM magia iguais, dado por dado (as com magia mudam pela régua da fase 5b: contadas, não julgadas)',
             f'{sem - len(dif)} de {sem} lutas sem magia iguais, linha por linha' + (f'; DIFERENTES: {dif[:10]}' if dif else '') + f'; com magia: {k - sem - len(dif_mg)} de {k - sem} iguais (a régua nova)', not dif)]


METAS = (('B0', b0), ('DN1', dn1), ('DN2', dn2), ('DN3', dn3), ('DN4', dn4), ('DN5', dn5), ('DN6', dn6), ('DN7', dn7), ('DN8', dn8), ('DN9', dn9), ('DN10', dn10), ('NV1', nv1), ('NV2', nv2), ('NV3', nv34),
         ('NV5', nv5), ('NV6', nv6), ('B2', b2))


def main():
    a = sys.argv[1:]; n = int(a[0]) if a and a[0].isdigit() else 4000
    so = next((x.split('=', 1)[1].split(',') for x in a if x.startswith('so=')), None)
    os.environ['MOTOR10_MUNDO'] = tempfile.mkdtemp(prefix='m10_dons_')          # os mundos de prova: numa pasta de rascunho (nada toca um save de verdade)
    print(f'BANCO DOS DONS E DO NÍVEL (a parte 2, fase 3, com o conserto: B0, B2, B3, DN1 a DN10, NV1 a NV6; a variante A) · {n} lutas por linha\n', flush=True)
    ok = tot = 0
    for nome_, f in METAS:
        if so and nome_ not in so and not (nome_ == 'NV3' and ('NV4' in so or 'B3' in so)): continue
        try: res = quieto(f, n)
        except (SystemExit, Exception) as e:
            import traceback; res = [(f'{nome_}', f'A PROVA QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()}', False)]
        for nm, deu, passa in res:
            ok += passa; tot += 1; print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f'\n{ok} de {tot} metas passam.')
    return ok == tot


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
