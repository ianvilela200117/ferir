#!/usr/bin/env python3
"""provas_habilidades.py — MOTOR 10, A PARTE 2, FASE 2: O BANCO DAS HABILIDADES E DA FALA (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 10, as metas HB1 a HB13, e B0, B2, B3).

As lutas são as do banco (o duelo de iguais: nível 50, mão de Mestre, tudo Raro, começando perto; espelhado: metade com a habilidade no lado A, metade no B), com semente própria
(à parte dos outros blocos). Os mundos são de prova (provas_mundo.vila, numa pasta de rascunho): nada toca um save de verdade. O B1 (o ano) é o provas_ano, que o provas_mundo roda.
  B0 A LUTA DE SEMPRE: as mesmas lutas ao acaso, sem habilidade, no motor de antes desta fase (o commit B0_REF, tirado do git) e no de agora: iguais, dado por dado.
  HB1 A RÉGUA (cada habilidade de luta em cada grau, 8.000 lutas por linha) · HB2 O ITEM DECIDE · HB3 A PILHA · HB4 O CONTROLE NÃO TRAVA · HB5 O RITMO · HB6 OS FREIOS
  · HB7 A FALA, A CONTA · HB8 A ESCOLHA DO JOGADOR · HB9 A MINA · HB10 A FORJA (e o B2) · HB11 COPIAR E O ESTALO · HB12 A MESA E A ORDEM · HB13 LANÇAR · B3 O ITEM DECIDE.
  (Fase 4) As nove assinaturas de ofício e de fala (o Ajuste Fino, o Ler a Peça, a Mão de Reparo, o Risco do Talho, o Traço Fiel, a Medida Certa, o Olho de Avaliador, a Voz da
  Praça, o Penhor): HB14 NADA MUDA SEM ELAS (antes e agora, dado por dado) · HB15 O GANCHO DE CADA UMA · HB16 A SUBIDA PELO JOGO (o feito da dureza 5 e o Mestre). Rápidas.
  (Fase 4) As seis de campo, de luta, de cópia e de fé (o Faro de Trilha, o Passo Manso, a Picada, o Olho de Luta, o Colher o Jeito, o Benzimento) e o tributo da segunda
  classe (os itens 3 e 4): HB17 NADA MUDA SEM ELAS (antes e agora, dado por dado) · HB18 O GANCHO DE CADA UMA (e o tributo) · HB19 A SUBIDA PELO JOGO. Rápidas.
  (Fase 4) As quinze juntas, grau a grau (cada uma registrada pela mão do Mestre numa origem de teto 5; cada cena pelo caminho de verdade, num mundo de prova, com o dado de
  semente fixa ou posto): HB20 A RÉGUA DAS QUINZE (o número do catálogo em cada grau, no gancho) · HB21 A MARCA PELO JOGO, GRAU A GRAU (a marca da 6.2, uma por cena, no evento
  da cena, nunca 0) · HB22 OS FREIOS DAS QUINZE (uma marca por cena; sem conta dobrada entre dois ganchos da mesma cena; um grau por dia) · HB23 NADA MUDA SEM ELAS, AS QUINZE (o
  número de quem não a tem; os comandos recusam antes do dado; a mesma cena, igual ao lado de quem tem as quinze). Rápidas.

Uso: python3 provas_habilidades.py [N] [so=HB1,HB7]      N = lutas por linha da HB1 (padrão 8.000, o do contrato); as outras metas escalam com ele
     hb1=CHAVE,...   só essas habilidades na HB1 (a mesma semente do banco inteiro: a linha sai igual)
"""
import contextlib, io, json, math, os, random, shutil, statistics, subprocess, sys, tempfile
import luta
import tabelas as T
import tabelas_habilidades as H
import tabelas_efeitos as TE
import tabelas_talento as TT
import habilidade, estado, teste, fala
from pessoas import padrao, veste
from itens import item

FOLGA = 1.5                 # a folga das habilidades nas bordas da faixa (seção 10)
B0_REF = 'b431264'          # o commit do motor de antes da fase 2 (a fase 1b no save): o B0 roda as mesmas lutas nele e no de agora
R = 2


def _f(x): return f'{x:+.1f}'.replace('.', ',')


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


# ---------- as lutas do banco ----------
def lado(nome, hab, fam, cat=R, arm=R, nivel=50, esc=True, **kw):
    e = arm if (esc and T.FAMILIAS[fam]['maos'] == 1) else None
    return veste(padrao(nome, nivel, **({'habilidades': dict(hab)} if hab else {}), **kw), arma=(fam, cat), armadura=('malha', arm), escudo=e)


def vence(faz_a, faz_b, n, seed, **kw):
    D0 = luta.D; luta.semente(seed); v = 0.0
    try:
        for _ in range(n):
            S = luta.nova(faz_a(), faz_b(), quieto=True, **{**dict(inicio='perto'), **kw}); luta.corre(S)
            v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
    finally: luta.D = D0
    return v / max(1, n)


def pontos(hab, fam, n, seed, **kw):
    """os pontos de vitória da habilidade no duelo de iguais, espelhado: (a vitória de quem tem, metade em cada lado) − 50"""
    com = lambda: [lado('com', hab, fam)]; sem = lambda: [lado('sem', None, fam)]
    a = vence(com, sem, n // 2, seed, **kw); b = vence(sem, com, n - n // 2, seed + 7919, **kw)
    return 100 * (a + (1 - b)) / 2 - 50


def delta(faz_com, faz_sem, faz_contra, n, seed, **kw):
    return 100 * (vence(faz_com, faz_contra, n, seed, **kw) - vence(faz_sem, faz_contra, n, seed, **kw))


# ---------- HB1 A RÉGUA ----------
DUELO = dict(roda='martelo', sanha='espada', trunfos='espada', tranco='martelo', corte_fundo='espada', riposta='espada', bigorna='espada', brado='espada', teima='espada', rito_veia='espada')


def _cenas(k, g, n, seed):
    """os pontos das habilidades medidas fora do duelo de iguais (o cenário de cada uma: 6.7)"""
    hb = {k: g}
    if k == 'golpe_quebra':          # contra a armadura uma acima: a vitória com ela − sem ela, contra o mesmo lado
        return delta(lambda: [lado('a', hb, 'martelo')], lambda: [lado('a', None, 'martelo')], lambda: [lado('b', None, 'martelo', arm=R + 1)], n, seed)
    if k == 'rasteira': return pontos(hb, 'lança', n, seed)
    if k == 'varrida':               # um contra três mais fracos
        tres = lambda: [lado(f'b{i}', None, 'espada', cat=1, arm=1, nivel=30) for i in range(3)]
        return delta(lambda: [lado('a', hb, 'montante')], lambda: [lado('a', None, 'montante')], tres, n, seed)
    if k == 'manter':                # a lança contra a espada, de longe
        return delta(lambda: [lado('a', hb, 'lança')], lambda: [lado('a', None, 'lança')], lambda: [lado('b', None, 'espada')], n, seed, inicio='longe')
    if k == 'mira_firme':            # o duelo de arqueiros, de longe, o outro de couro uma acima (onde a fresta vale: o robô não mira, DESENHO 12.4)
        arq = lambda nm, h, arm=R: [veste(padrao(nm, 50, molde='arqueiro', **({'habilidades': h} if h else {})), arma=('arco', R), arma2=('adaga', R), armadura=('couro', arm))]
        return delta(lambda: arq('a', hb), lambda: arq('a', None), lambda: arq('b', None, arm=R + 1), n, seed, inicio='longe')
    if k in ('golpe_voto', 'golpe_voto@maldito'):      # o clérigo de maça contra o igual vivo (o teto normal) e contra o MALDITO de verdade (a peça maldita na mão: magia.maldito;
        import provas                                  # o dobro, o teto forte). O "sem vida" de antes não é maldito (o magia.maldito não o conta): a casa media o vivo
        cl = lambda h: [provas.clerigo('c', **({'habilidades': {'golpe_voto': g}} if h else {}))]
        maldita = dict(nome='a praga do fio', cat=R, tipo='míngua', condicao={'tipo': 'nunca'}) if k.endswith('@maldito') else None
        outro = lambda: [veste(padrao('m', 50), arma=item('arma', R, familia='espada', **({'maldita': maldita} if maldita else {})), armadura=('malha', R), escudo=R)]
        return delta(lambda: cl(hb), lambda: cl(None), outro, n, seed)
    if k == 'estanca':               # o três contra três: um dos três ata e cura
        tres = lambda pre, h: [lado(f'{pre}{i}', h if i == 0 else None, 'espada') for i in range(3)]
        return delta(lambda: tres('a', hb), lambda: tres('a', None), lambda: tres('b', None), n, seed)
    return None


FORA_DO_DUELO = ('golpe_quebra', 'rasteira', 'varrida', 'manter', 'mira_firme', 'golpe_voto', 'golpe_voto@maldito', 'estanca')
TETO_CENA = {'golpe_voto@maldito': 'forte'}          # o Golpe de Voto contra o maldito: o teto forte (6.7: "normal; forte contra o maldito")
# AS CASAS DE BORDA, decididas ANTES de rodar (pelas medidas da construção e do conserto: a menos de 2 pontos do teto da faixa + 1,5): medidas no modo longo (2,5 vezes as
# lutas, de saída; nunca uma segunda medida só da casa que reprovou). Assim o acaso de 8.000 lutas (±0,6 a um desvio) não reprova a casa que está dentro.
BORDA = {('roda', 0), ('roda', 2), ('trunfos', 0), ('trunfos', 2), ('riposta', 5), ('rito_veia', 2), ('rito_veia', 4), ('rito_veia', 5), ('golpe_quebra', 4), ('golpe_quebra', 5),
         ('mira_firme', 3), ('mira_firme', 4), ('mira_firme', 5), ('golpe_voto', 5)}       # (o conserto, a 20.000 e 40.000 lutas: a Roda I +4,5 e Ad +10,4; os Trunfos I +5,0 e Ad +9,7; a Riposta GM +10,3; o Rito Ad +10,2, M +20,2, GM +20,7; o Golpe de Voto GM +10,0)
LONGO = 2.5


def banda(k, g):
    """a força que o grau g deixa nesta casa (6.2), pelo teto dela (a cena contra o maldito tem o teto forte)"""
    kk = k.split('@')[0]; t = TETO_CENA.get(k, H.HABILIDADES[kk]['teto']); f = H.FORCA_DO_GRAU[g] or t
    return TE.FORCA_PONTOS[f if TE.FORCAS.index(f) <= TE.FORCAS.index(t) else t]


HB1_SO = None


def hb1(n):
    """HB1 A RÉGUA: cada habilidade de luta em cada grau, MEDIDA UMA VEZ, com o mesmo N para todas as casas, decidido antes de ver o resultado (n lutas no duelo; n/2 lutas pareadas
    nas cenas próprias, que medem com e sem ela contra o mesmo lado): dentro da força que o grau deixa (6.2: I até 5, Ap e Ad até 10, P e M até 20, GM até o teto dela; a folga
    de 1,5), nenhuma acima de 40 — é isso que passa ou reprova, pela leitura do DESENHO 12.4. E a distância às medidas (m) da tabela de 6.7 (do rascunho): escrita, casa por casa,
    em todas as que têm medida (as do duelo e as de cena própria). Pela letra (a tabela a ±1,5 também reprova), o banco diz se passaria."""
    linhas = []; fora_banda = []; fora_tabela = []; i = 0
    for k in list(DUELO) + list(FORA_DO_DUELO):
        i += 1
        if HB1_SO and k not in HB1_SO and k.split('@')[0] not in HB1_SO: continue      # `hb1=CHAVE,...`: só essas (a semente de cada uma é a mesma do banco inteiro)
        kk = k.split('@')[0]; h = H.HABILIDADES[kk]; vals = []
        med = h.get('medido') if '@' not in k else None
        for g in range(6):
            sd = 61000 + 100 * i + g; n0 = n if k in DUELO else max(400, n // 2)
            if (k, g) in BORDA: n0 = int(n0 * LONGO)          # a casa de borda: o modo longo, decidido antes
            v = pontos({k: g}, DUELO[k], n0, sd) if k in DUELO else _cenas(k, g, n0, sd)
            if v > banda(k, g) + FOLGA or v > 40: fora_banda.append(f"{nome(kk)}{' (contra o maldito)' if '@' in k else ''} {H.CURTO[g]} {_f(v)} (até {banda(k, g)})")
            if med and h['mede'] == 'm' and abs(v - med[g]) > FOLGA: fora_tabela.append(f"{nome(kk)} {H.CURTO[g]} {_f(v)} (o rascunho {_f(med[g])})")
            vals.append(_f(v) + ('*' if (k, g) in BORDA else ''))
        cena = 'contra o maldito' if '@' in k else DUELO.get(k, 'cena própria')
        linhas.append(f"{nome(kk)} ({cena}): " + ' · '.join(vals) + (f" [o rascunho: {' · '.join(_f(x) for x in med)}{', remede' if h['mede'] == 'remede' else ''}]" if med else f" ({h['mede']})"))
        print(f"    HB1 {linhas[-1]}", flush=True)
    ok = not fora_banda                                     # (DESENHO 12.4) passa pela faixa do grau; a tabela de 6.7 a ±1,5 vai escrita (pela letra, reprova)
    return [(f"HB1 A RÉGUA: cada habilidade de luta em cada grau, medida uma vez com o N decidido antes ({n} lutas por casa no duelo; {max(400, n // 2)} pareadas nas cenas próprias; as casas de borda, marcadas com *, {LONGO:g} vezes isso), na força que o grau deixa (I até 5, Ap e Ad até 10, P e M até 20, GM até o teto dela; a folga de 1,5) e nunca acima de 40 (a leitura do DESENHO 12.4); e a distância às medidas (m) do rascunho (6.7)",
             ('; '.join(linhas)) + (f" · FORA DA FAIXA: {', '.join(fora_banda)}" if fora_banda else ' · todas na faixa do grau')
             + (f" · a mais de 1,5 das medidas (m) do rascunho: {len(fora_tabela)} casas ({', '.join(fora_tabela)}): pela letra da HB1 (a tabela a ±1,5), REPROVA" if fora_tabela else ' · todas as (m) a ±1,5 do rascunho: pela letra, passa também'), ok)]


def nome(k): return habilidade.nome(k)


# ---------- HB2 e B3 O ITEM DECIDE ----------
TOPO = dict(roda=5, trunfos=5, riposta=5)


def hb2(n):
    """HB2 O ITEM DECIDE: a Roda, os Trunfos e a Riposta no Grão-Mestre (martelo Raro) contra o martelo uma acima sem nada, e contra o conjunto uma acima (o de cima vence 60% ou mais);
    e o B3 da fase: contra o conjunto DUAS acima (85% ou mais)"""
    nn = max(2000, n // 2); com = lambda: [lado('com', TOPO, 'martelo')]
    arma = 100 - 100 * vence(com, lambda: [lado('e', None, 'martelo', cat=R + 1)], nn, 62001)
    conj = 100 - 100 * vence(com, lambda: [lado('e', None, 'martelo', cat=R + 1, arm=R + 1)], nn, 62002)
    dois = 100 - 100 * vence(com, lambda: [lado('e', None, 'martelo', cat=R + 2, arm=R + 2)], nn, 62003)
    iguais = pontos(TOPO, 'martelo', nn, 62004)
    return [(f"HB2 O ITEM DECIDE: a Roda, os Trunfos e a Riposta no Grão-Mestre, martelo Raro, contra o martelo Épico sem nada e contra o conjunto Épico (o de cima vence 60% ou mais; o contrato mediu 70,3 e 79,2)",
             f"entre iguais as três juntas valem {_f(iguais)} (abaixo de 40); o martelo Épico vence {arma:.1f}%; o conjunto Épico, {conj:.1f}%".replace('.', ','), arma >= 60 and conj >= 60 and iguais < 40),
            (f"B3 O ITEM DECIDE (fase 2): o topo das habilidades contra o conjunto uma acima (60% ou mais) e DUAS acima (85% ou mais)",
             f"uma acima vence {conj:.1f}%; duas acima, {dois:.1f}%".replace('.', ','), conj >= 60 and dois >= 85)]


# ---------- HB3 A PILHA ----------
def hb3(n):
    """HB3 A PILHA: o grupo TÉCNICA em 10.000 golpes nunca passa de +40% (a Roda no topo com o Golpe de Voto: 30% + 30%); a segunda acesa apaga a primeira; os dados rolam o maior
    entre o fecho, o crítico e o Golpe do Fim, nunca mais de 4; o dado somado (o trunfo, o Rito) entra uma vez e não dobra no crítico; o teto da pilha (EF4: nunca mais de 7 vezes)"""
    import provas
    med = []; xs = []; orig = habilidade.dado_extra; tec_max = [0.0]; tec_o = habilidade.tecnica
    def conta_x(S, a, e, w, j, hg):
        x = orig(S, a, e, w, j, hg); xs.append((j['crit'], x, len(hg.get('_x', []))))
        hg.setdefault('_x', []).append(1); return x
    def tec(S, a, e, w):
        t = tec_o(S, a, e, w); tec_max[0] = max(tec_max[0], min(TE.PILHA['tecnica'], t)); return t
    habilidade.dado_extra = conta_x; habilidade.tecnica = tec
    D0 = luta.D; luta.semente(63001); golpes = 0
    try:
        while golpes < 10000:
            a = provas.clerigo('a', habilidades=dict(roda=5, golpe_voto=5, trunfos=5)); b = provas.clerigo('b', habilidades=dict(roda=5, golpe_voto=5, rito_veia=5))
            S = luta.nova([a], [b], quieto=True, inicio='perto'); S['mede'] = med; luta.corre(S); golpes = len(med)
    finally: luta.D = D0; habilidade.dado_extra = orig; habilidade.tecnica = tec_o
    duas = lado('x', dict(roda=5, sanha=5), 'martelo'); S = luta.nova([duas], [lado('y', None, 'martelo')], quieto=True); f = luta.por_nome(S, 'x')
    habilidade.acende(S, f, 'roda'); um = f['acesa']; habilidade.acende(S, f, 'sanha'); dois_ = f['acesa']
    mult = max((m['mult'] for m in med), default=1); vz = max((m['vezes'] for m in med), default=1); teto = max((m['final'] / m['hoje'] for m in med if m['hoje'] > 0), default=0)
    duplo = sum(1 for c, x, k in xs if k > 0)
    ok = mult <= 1 + TE.PILHA['tecnica'] + 1e-9 and tec_max[0] <= TE.PILHA['tecnica'] + 1e-9 and vz <= TE.DADOS_MAX and teto <= TE.TETO_PILHA + 1e-9 and um == 'roda' and dois_ == 'sanha' and duplo == 0
    return [("HB3 A PILHA: a TÉCNICA nunca acima de +40% (a Roda no topo, o Golpe de Voto e o trunfo juntos, 10.000 golpes); a segunda acesa apaga a primeira; os dados nunca mais de 4 vezes; o dado somado uma vez por golpe (não dobra no crítico); o teto da pilha (×7)",
             f"{golpes} golpes: a TÉCNICA no máximo +{100 * tec_max[0]:.0f}% (o fator da pilha {mult:.2f}); os dados no máximo {vz} vezes; o golpe no máximo {teto:.2f} vezes o de hoje; o dado somado duas vezes num golpe: {duplo}; acender a Sanha com a Roda acesa: fica {dois_}".replace('.', ','), ok)]


# ---------- HB4 O CONTROLE NÃO TRAVA ----------
def hb4(n):
    """HB4 O CONTROLE NÃO TRAVA: o Tranco (o do Mestre e o do Grão-Mestre) e o fecho tranco da Roda no topo, contra o igual e contra o chefe: em cada 3 turnos seguidos, o alvo age em 2"""
    nn = max(300, n // 10); res = []; ok = True
    for nome_, hb, fecho in (('o Tranco do Mestre', dict(tranco=4), None), ('o Tranco do Grão-Mestre', dict(tranco=5), None), ('o fecho tranco da Roda no topo', dict(roda=5, tranco=5), 'tranco')):
        for chefe in (False, True):
            D0 = luta.D; luta.semente(64001 + len(res)); turnos = 0; perd = 0; ruim = 0
            try:
                for _ in range(nn):
                    a = lado('a', hb, 'martelo'); b = lado('b', None, 'martelo', **({'moral': 'firme'} if chefe else {}))
                    S = luta.nova([a], [b], quieto=True, inicio='perto'); S['mede_turnos'] = {}
                    if fecho: luta.por_nome(S, 'a')['fecho_tipo'] = fecho
                    luta.corre(S); t = S['mede_turnos'].get('b', []); turnos += len(t); perd += sum(t)
                    ruim += sum(1 for i in range(len(t) - 2) if sum(t[i:i + 3]) >= 2)
            finally: luta.D = D0
            res.append(f"{nome_} contra {'o chefe' if chefe else 'o igual'}: {100 * perd / max(1, turnos):.0f}% dos turnos perdidos, {ruim} janelas com 2 perdidos")
            ok = ok and ruim == 0
    return [("HB4 O CONTROLE NÃO TRAVA: o Tranco (do Mestre e do Grão-Mestre) e o fecho tranco no topo, contra o igual e contra o chefe: em cada 3 turnos seguidos, o alvo age em 2 (as faixas de EF5)", '; '.join(res), ok)]


# ---------- HB5 O RITMO e HB6 OS FREIOS (o simulador de marcas) ----------
def vida_marcas(rs, dias, lutas_semana=3, durezas=((2, 0.3), (3, 0.5), (4, 0.2)), usa3=0.8, talento=0, k='roda', portas=False, so_d1=False):
    """o simulador do grau: uma vida de `dias` dias com tantas cenas por semana (a marca da cena; um grau por dia; o talento; sem as portas da mão e do feito). Devolve o dia de cada grau."""
    g = 0; m = 0; chegou = {0: 0}; vz = TT.vezes(talento); teto = H.TETO_TALENTO.get(talento, H.GM)
    for dia in range(1, dias + 1):
        if rs.random() < lutas_semana / 7:
            d = 1 if so_d1 else rs.choices([x for x, _ in durezas], [p for _, p in durezas])[0]
            m += habilidade.marca_cena(d, 3 if rs.random() < usa3 else 1, False, k, g)
        if g < min(H.GM, teto) and m >= math.ceil(round(H.MARCAS[g + 1] * vz, 6)): g += 1; chegou[g] = dia
    return chegou, g


def hb5(n):
    """HB5 O RITMO: o simulador de marcas, os perfis de 6.2 (sem as portas da mão e do feito): o aventureiro (3 lutas por semana) chega a Adepto do dia 10 ao 30, a Perito do 40 ao 90,
    a Mestre do 120 ao 220"""
    rs = random.Random(65001); vs = [vida_marcas(rs, 2000)[0] for _ in range(400)]
    med = {g: statistics.median([v.get(g, 9999) for v in vs]) for g in range(1, 6)}
    um = [vida_marcas(rs, 4000, lutas_semana=1)[0] for _ in range(200)]; med1 = {g: statistics.median([v.get(g, 9999) for v in um]) for g in range(1, 6)}
    ok = 10 <= med[2] <= 30 and 40 <= med[3] <= 90 and 120 <= med[4] <= 220
    return [("HB5 O RITMO: o aventureiro (3 lutas por semana; dureza 2, 3 e 4 em 30, 50 e 20% das cenas; usada 3 vezes em 8 de 10): Adepto do dia 10 ao 30, Perito do 40 ao 90, Mestre do 120 ao 220 (sem as portas)",
             'o aventureiro: ' + ' · '.join(f"{H.GRAUS[g]} no dia {med[g]:.0f}" for g in range(1, 6)) + '; quem luta uma vez por semana: ' + ' · '.join(f"{H.CURTO[g]} {med1[g]:.0f}" for g in range(1, 6)), ok)]


def mundo_de_prova():
    """a vila de prova (provas_mundo.vila) com o personagem e um mercador com nome (quem ouve)"""
    import provas_mundo as PM
    E = PM.vila(); at = dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=50, Afinidade=50)
    estado.aplica(E, 'gera', [['pessoa', 'nasce', 'otelo', dict(nome='Otelo', nivel=20, atributos=at, lugar='vila', moedas=200, papel='mercador', maestria={'comércio': 4})]], texto='o mercador da prova')
    E['lugares']['vila']['pop'] = 400
    return E


def _mestre(E, ef, txt='a prova'): return estado.aplica(E, 'mestre', ef, texto=txt)


def hb6(n):
    """HB6 OS FREIOS: o farm (só dureza 1) para no Adepto; nunca dois graus num dia; sem a mão ou o feito, não sobe; o Negado para no Adepto (no simulador e no gravador)"""
    rs = random.Random(66001); ok = {}
    ok['farm'] = all(vida_marcas(rs, 2000, lutas_semana=21 / 7 * 7, so_d1=True)[1] == 2 for _ in range(100))
    ok['negado'] = all(vida_marcas(rs, 4000, talento=-2)[1] <= 2 for _ in range(100)) and all(vida_marcas(rs, 6000, talento=-1)[1] <= 4 for _ in range(50))
    E = mundo_de_prova()
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='roda', origem='legado')], ['pessoa', 'eu', 'hab.roda', 'soma', 600]], 'a Roda de prova')
    um = habilidade.sobe(E, 'eu'); dois = habilidade.sobe(E, 'eu'); g1 = E['gente']['eu']['habilidades']['roda']['grau']
    ok['um_por_dia'] = g1 == 1 and len(um) == 1 and not any('SOBE' in x for x in dois)
    duas = PM_recusa(lambda: estado.aplica(E, 'habilidade', [['pessoa', 'eu', 'hab.roda', 'grau', 2], ['pessoa', 'eu', 'hab.roda', 'grau', 3]], texto='dois graus'))
    ok['dois_no_evento'] = bool(duas)
    for d in range(1, 4):
        _mestre(E, [['relogio', 6]], 'um dia passa'); habilidade.sobe(E, 'eu')
    g = E['gente']['eu']['habilidades']['roda']['grau']
    ok['sem_mao'] = g == 2 and 'falta a mão' in habilidade.falta_para(E, 'eu', 'roda')       # o Perito pede a mão de Iniciante no peso
    _mestre(E, [['pessoa', 'eu', 'maestria.martelo', 'poe', 4], ['relogio', 6]]); habilidade.sobe(E, 'eu'); _mestre(E, [['relogio', 6]]); habilidade.sobe(E, 'eu')
    g = E['gente']['eu']['habilidades']['roda']['grau']
    ok['sem_feito'] = g == 3 and 'falta o feito' in habilidade.falta_para(E, 'eu', 'roda')
    ok['verbo_sem_feito'] = bool(PM_recusa(lambda: estado.aplica(E, 'habilidade', [['pessoa', 'eu', 'hab.roda', 'grau', 4]], texto='sem o feito')))
    ok['mestre_sem_feito'] = bool(PM_recusa(lambda: _mestre(E, [['pessoa', 'eu', 'hab.roda', 'grau', 4]], 'o Mestre sobe sem o feito')))      # o grau do evento do Mestre também é conferido
    # o gravador (9.5): o verbo no tipo de evento dele, a marca de 0 a 6 por cena, um feito por cena
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='teima', origem='licao')]], 'a Teima de prova')
    ok['marca_no_tipo'] = bool(PM_recusa(lambda: estado.aplica(E, 'compra', [['pessoa', 'eu', 'hab.teima', 'soma', 2]], texto='a marca na compra')))
    ok['marca_ate_6'] = bool(PM_recusa(lambda: estado.aplica(E, 'habilidade', [['pessoa', 'eu', 'hab.teima', 'soma', 500]], texto='500 marcas'))) and \
        bool(PM_recusa(lambda: estado.aplica(E, 'luta', [['pessoa', 'eu', 'hab.teima', 'soma', 4], ['pessoa', 'eu', 'hab.teima', 'soma', 3]], texto='duas marcas na cena')))
    ok['um_feito'] = bool(PM_recusa(lambda: estado.aplica(E, 'luta', [['pessoa', 'eu', 'hab.teima', 'feito', dict(dia=1, como='x')]] * 2, texto='dois feitos'))) and \
        bool(PM_recusa(lambda: estado.aplica(E, 'habilidade', [['pessoa', 'eu', 'hab.teima', 'feito', dict(dia=1, como='x')]], texto='o feito fora da cena')))
    ok['aprende_no_tipo'] = bool(PM_recusa(lambda: estado.aplica(E, 'compra', [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='brado', origem='licao')]], texto='nasce na compra')))
    ok['marca_na_cena'] = not PM_recusa(lambda: estado.aplica(E, 'luta', [['pessoa', 'eu', 'hab.teima', 'soma', 6]], texto='a marca da luta'))
    ok['estado'] = not estado.valida(E)
    import copy                                             # os invariantes: o Mestre e o Grão-Mestre sem o feito, e acima do teto do talento, o valida pega
    E2 = copy.deepcopy(E); E2['gente']['eu']['habilidades']['teima'].update(grau=3, marcas=999); E2['gente']['eu']['habilidades']['roda'].update(grau=4, marcas=999)
    ok['valida_feito'] = any('pede o feito' in x for x in estado.valida(E2))
    falhas = [k for k, v in ok.items() if not v]
    return [("HB6 OS FREIOS: o farm (só dureza 1) para no Adepto; nunca dois graus num dia (nem dois num evento); sem a mão ou sem o feito, não sobe, nem pelo evento do Mestre (a mesa diz o que falta); o Negado para no Adepto e o Lerdo no Mestre; o gravador recusa o verbo fora do tipo de evento dele, a marca acima de 6 numa cena e o segundo feito; o valida pega o grau sem o feito",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; a Roda de prova: {habilidade.grau_diz(E['gente']['eu']['habilidades']['roda']['grau'])}, {habilidade.falta_para(E, 'eu', 'roda')}", not falhas)]


def PM_recusa(f):
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()): f()
    except SystemExit as e: return str(e) or 'recusado'
    return None


# ---------- HB7 A FALA, A CONTA e HB8 A ESCOLHA DO JOGADOR ----------
def _exata(c):
    """as faixas pela conta exata do 2d20 que explode (independente da mesa: enumera os dois dados e a explosão até 3 vezes); o duro ofende em toda falha (a Palavra Firme do
    Mestre, só a partir de 5)"""
    um = {}
    for a in range(1, 21):
        if a < 20: um[a] = um.get(a, 0) + 1 / 20
        else:
            for b in range(1, 21):
                if b < 20: um[20 + b] = um.get(20 + b, 0) + 1 / 400
                else:
                    for c_ in range(1, 21): um[40 + c_] = um.get(40 + c_, 0) + 1 / 8000
    s2 = {}
    for x, p in um.items():
        for y, q in um.items(): s2[x + y] = s2.get(x + y, 0) + p * q
    m = lambda lim: sum(p for s, p in s2.items() if s + c['soma'] - c['cd'] >= lim)
    passa = m(0); bem = m(H.FALA_BEM)
    ofende = 0 if c['jeito'] == 'manso' else (1 - m(-(H.FALA_PALAVRA_FIRME - 1)) if c.get('pf') else 1 - passa) if c['jeito'] == 'duro' else 1 - m(-H.FALA_OFENDE + 1)
    return dict(bem=bem, preco=passa - bem, nao=1 - passa - ofende, ofende=ofende, passa=passa)


def _margem(m):
    """o teste.rola de prova que dá a margem pedida (a faixa conferida sem o acaso): o dado de verdade rola, e o total é posto"""
    orig = teste.rola
    def r(E, o_que, atributo, contra, mais=0, quem=None, **k):
        x = orig(E, o_que, atributo, contra, mais=mais, quem=quem, **k); x['total'] = contra + m; x['passou'] = m >= 0; return x
    return orig, r


def _pede(E, deg, o_que, jeito='firme', margem=None, ouvinte='otelo', **kw):
    """o pedido de prova, nos dois passos da resposta 5a (a conta à mesa, e depois o dado); com `margem`, a faixa sai sem o acaso"""
    quieto(fala.conta_pedido, E, 'eu', ouvinte, deg, jeito)
    if margem is None: return quieto(fala.pede, E, 'eu', ouvinte, deg, o_que, jeito, **kw)
    orig, r = _margem(margem); teste.rola = r
    try: return quieto(fala.pede, E, 'eu', ouvinte, deg, o_que, jeito, **kw)
    finally: teste.rola = orig


def hb7(n):
    """HB7 A FALA, A CONTA: a chance da mesa contra a exata (o firme e o duro); 400 rolagens com o teste.rola nas faixas a 4 desvios; o manso nunca ofende; o duro que falha ofende
    sempre (a Palavra Firme do Mestre salva quem falha por menos de 5); a memória só pelas faixas, uma linha por conversa, SOMANDO as falas do dia; o "não" vale no dia; as
    habilidades de fala até +8; nenhum dado de fala do personagem sem o `fala.py pede`, e o pede só depois da conta mostrada (a resposta 5a)"""
    E = mundo_de_prova(); ok = {}; L_ = []
    for deg in H.FALA_ORDEM:
        c = fala.conta(E, 'eu', 'otelo', deg); x = _exata(c); cd = fala.conta(E, 'eu', 'otelo', deg, 'duro'); xd = _exata(cd)
        ok[f'exata_{deg}'] = all(abs(c[k] - x[k]) < 0.005 for k in ('bem', 'preco', 'nao', 'ofende')) and all(abs(cd[k] - xd[k]) < 0.005 for k in ('bem', 'preco', 'nao', 'ofende'))
        L_.append(f"{H.FALA_DIZ[deg]} passa {fala._pct(c['passa'])} (exata {fala._pct(x['passa'])}; duro: passa {fala._pct(cd['passa'])}, ofende {fala._pct(cd['ofende'])})")
    c = fala.conta(E, 'eu', 'otelo', 'pequeno'); conta_ = dict(bem=0, preco=0, nao=0, ofende=0); man = 0; nn = 400
    for i in range(nn):
        r = teste.rola(E, 'a prova da fala', c['atributo'], c['cd'], mais=c['mais'], quem='eu'); conta_[fala._faixa(r['total'] - r['contra'], 'firme')] += 1
        rm = teste.rola(E, 'a prova do manso', 'Vontade', c['cd'] - 4, mais=c['mais'], quem='eu'); man += fala._faixa(rm['total'] - rm['contra'], 'manso') == 'ofende'
    E['turno']['dados'].clear()
    for k in conta_:
        p = c[k]; sd = math.sqrt(max(p * (1 - p), 1e-9) / nn); ok[f'rola_{k}'] = abs(conta_[k] / nn - p) <= 4 * sd + 1e-9
    ok['manso'] = man == 0
    # o 2º passo sem o 1º: recusado (a resposta 5a: a chance à mesa antes do dado)
    d0 = len(E['turno']['dados'])
    ok['conta_antes'] = bool(PM_recusa(lambda: fala.pede(E, 'eu', 'otelo', 'pequeno', 'sem mostrar'))) and len(E['turno']['dados']) == d0
    # o duro que falha ofende sempre; a memória soma na linha do dia (o manso ganho, +1; o duro que ofende, −3: fica −2, numa linha só)
    R1, _ = _pede(E, 'pequeno', 'um favor', 'manso', margem=8)
    R2, _ = _pede(E, 'grande', 'um favor grande', 'duro', margem=-3)
    linhas = [m for m in E['gente']['otelo'].get('memoria') or [] if m.get('de') == 'eu' and m.get('dia') == E['relogio']['dia']]
    import gente
    ok['duro_ofende'] = R1['faixa'] == 'bem' and R2['faixa'] == 'ofende'
    ok['uma_linha_soma'] = len(linhas) == 1 and linhas[0]['peso'] == -2 and gente.opiniao(E, 'otelo', 'eu')[0] == -2
    ok['ofendido_nao_ouve'] = bool(PM_recusa(lambda: fala.conta_pedido(E, 'eu', 'otelo', 'medio')))
    _mestre(E, [['relogio', 6]], 'um dia passa')
    # o "não" vale no dia: o mesmo degrau ou menor, recusado; o maior, pode
    R3, _ = _pede(E, 'medio', 'um empréstimo', 'firme', margem=-3)
    ok['nao_no_dia'] = R3['faixa'] == 'nao' and bool(PM_recusa(lambda: fala.conta_pedido(E, 'eu', 'otelo', 'pequeno'))) and not PM_recusa(lambda: fala.conta_pedido(E, 'eu', 'otelo', 'grande'))
    E['turno'].pop('fala_vista', None)
    # a Palavra Firme do Mestre: o duro que falha por menos de 5 não ofende; por 5 ou mais, ofende
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='palavra_firme', origem='classe:Medianeiro', grau=4, feitos=[dict(dia=1, como='a prova')])], ['relogio', 6]])
    fx = []
    for mg in (-1, -4, -5, -12):
        _mestre(E, [['relogio', 6], ['pessoa', 'otelo', 'memoria', 'poe', []]], 'um dia passa (e Otelo esquece: cada caso parte da opinião 0)'); R_, _ = _pede(E, 'pequeno', f'o duro {mg}', 'duro', margem=mg); fx.append(R_['faixa'])
    ok['palavra_firme'] = fx == ['nao', 'nao', 'ofende', 'ofende']
    cpf = fala.conta(E, 'eu', 'otelo', 'pequeno', 'duro'); ok['palavra_firme_conta'] = abs(cpf['ofende'] - _exata(cpf)['ofende']) < 0.005
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='fio_conversa', origem='classe:Pregoeiro', grau=5, feitos=[dict(dia=1, como='a prova')] * 2)],
                ['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='ameaca_surda', origem='classe:Cinza', grau=5, feitos=[dict(dia=1, como='a prova')] * 2)],
                ['pessoa', 'eu', 'marca.fio', 'poe', dict(lugar='vila', dia=E['relogio']['dia'], n=3)]])
    c8 = fala.conta(E, 'eu', 'otelo', 'pequeno', 'duro', ameaca=True, mais_hab=(5, 'a Língua de Feira +5'))
    ok['teto_8'] = c8['hab'] == H.FALA_HAB_TETO
    d0 = len(E['turno']['dados'])
    for i in range(50): quieto(fala.da_gente, E, 'otelo', 'pequeno', 'vender o sal mais caro')
    ok['so_pede'] = not any(r['quem'] == 'eu' for r in E['turno']['dados'][d0:])
    ok['estado'] = not estado.valida(E)
    falhas = [k for k, v in ok.items() if not v]
    return [("HB7 A FALA, A CONTA: a chance da mesa contra a exata (o firme e o duro); 400 rolagens com o teste.rola nas faixas a 4 desvios; o manso nunca ofende; o duro que falha ofende sempre (a Palavra Firme do Mestre salva quem falha por menos de 5); a memória só pelas faixas, uma linha por conversa, somando; o \"não\" vale no dia; as habilidades de fala até +8; nenhum dado de fala do personagem sem o fala.py pede, e o pede só depois da conta mostrada",
             f"Ferord-de-prova (Vontade 50, opinião 0) a quem ouve com Vontade 50: {' · '.join(L_)}; 400 rolagens do pequeno: bem {conta_['bem']}, com preço {conta_['preco']}, não {conta_['nao']}, ofende {conta_['ofende']} "
             f"(a conta: {100 * c['bem']:.0f}/{100 * c['preco']:.0f}/{100 * c['nao']:.0f}/{100 * c['ofende']:.0f}%); o manso ofendeu {man} vezes; a Palavra Firme do Mestre no duro que falha por 1, 4, 5 e 12: {', '.join(fx)}; {sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else ''), not falhas)]


def hb8(n):
    """HB8 A ESCOLHA DO JOGADOR: 200 falas da gente no personagem: nenhuma muda o estado dele sem a resposta; a mesa sempre diz o preço de recusar"""
    E = mundo_de_prova(); antes = json.dumps(E['gente']['eu'], sort_keys=True); diz = 0; passou = 0
    for i in range(200):
        R_, txt = quieto(fala.da_gente, E, 'otelo', H.FALA_ORDEM[i % 4], f'o pedido {i}')
        diz += 'recusar' in txt; passou += R_['passou']
        E['turno']['perguntas'].clear()
    depois = json.dumps(E['gente']['eu'], sort_keys=True)
    return [("HB8 A ESCOLHA DO JOGADOR: 200 falas da gente no personagem: nenhuma muda o estado dele sem a resposta; a mesa sempre diz o preço de recusar",
             f"200 falas ({passou} convenceram): o personagem {'não mudou' if antes == depois else 'MUDOU'}; o preço de recusar dito em {diz} de 200", antes == depois and diz == 200)]


# ---------- HB9 A MINA ----------
def hb9(n):
    """HB9 A MINA: FORJAR PARA A LOJA com a Língua de Feira no Grão-Mestre (o ferreiro de loja do provas_mercado regateia uma vez por loja por dia, antes de vender): as faixas de hoje"""
    import provas_mercado as PMe, mercado
    orig = mercado.vender_peca; orig_cria = None
    import vila_teste
    orig_cria = vila_teste.cria
    def cria(*a, **k):
        E = orig_cria(*a, **k)
        estado.aplica(E, 'mestre', [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='lingua', origem='classe:Tropeiro', grau=5, feitos=[dict(dia=1, como='a prova')] * 2)]], texto='a Língua de Feira no topo')
        return E
    def vende(E, pid, iid):
        lid = E['gente'][pid]['lugar']
        if ((E['gente'][pid].get('marca') or {}).get('regateio_dia') or {}).get(lid) != E['relogio']['dia']:
            if not PM_recusa(lambda: fala.regateia(E, pid, iid, 2, so_conta=True)): PM_recusa(lambda: fala.regateia(E, pid, iid, 2))      # os dois passos (a resposta 5a)
        return orig(E, pid, iid)
    mercado.vender_peca = vende; vila_teste.cria = cria
    try:
        sementes = max(PMe.MINA_SEMENTES, n // 400); media = lambda X: sum(X) / len(X)
        Rr = {nome_: [quieto(PMe.ferreiro_de_loja, s, cats) for s in range(1, sementes + 1)] for nome_, cats in (('só peças Comuns', (0,)), ('Comuns e Incomuns', (0, 1)))}
    finally: mercado.vender_peca = orig; vila_teste.cria = orig_cria
    m5 = {k: media([V['rende'][0] for V in vs]) for k, vs in Rr.items()}; p5 = {k: max(V['rende'][0] for V in vs) for k, vs in Rr.items()}; m30 = {k: media([V['rende'][1] for V in vs]) for k, vs in Rr.items()}
    todas = [V for vs in Rr.values() for V in vs]; fecha = all(V['prata'] and V['inteiro'] and V['vivo'] for V in todas)
    certo = max(m5.values()) <= PMe.MINA_COMECO[0] and max(p5.values()) <= PMe.MINA_COMECO[1] and max(m30.values()) <= PMe.MINA_DEPOIS and fecha
    return [(f"HB9 A MINA: FORJAR PARA A LOJA NÃO É MINA com a Língua de Feira no Grão-Mestre (regateia uma vez por loja por dia, antes de vender): nos {PMe.MINA_DIAS[0]} primeiros dias, em média no máximo {PMe.MINA_COMECO[0]} por dia e no pior {PMe.MINA_COMECO[1]}; depois, no máximo {PMe.MINA_DEPOIS}",
             f"{sementes} vilas por escada. " + ' · '.join(f"{k}: {m5[k]:.2f} por dia (o pior {p5[k]:.2f}), {m30[k]:.2f} depois".replace('.', ',') for k in Rr) + f"; a prata {'fecha' if fecha else 'NÃO FECHA'}", certo)]


# ---------- HB10 A FORJA (e o B2) ----------
def hb10(n):
    """HB10 A FORJA: a chance de cada categoria com as habilidades de trabalho ligadas (o prumo de todas as fontes até 5, a têmpera até 3) igual à do oficio.dist_valor (diferença 0, o B2);
    cada uma dentro do teto de feitio da força do grau (fraco 0,15 · normal 0,30 · forte 0,60), na média dos cinco ferreiros (a régua da FJ7)"""
    import oficio, tabelas_oficio as O, provas_oficio as PO
    dif = 0.0; casos = 0
    for soma in range(-10, 201, 3):
        for teto in range(0, 6):
            ref = oficio.dist_valor(soma, teto)
            for pr, tp in ((5, 0), (3, 3), (5, 3), (2, 1)):
                d = oficio.dist_efeitos(soma, teto, prumo=pr, tempera=tp); cat = {}
                for k, q in d.items(): cat[k[0]] = cat.get(k[0], 0) + q
                dif = max(dif, max(abs(cat.get(c, 0) - ref.get(c, 0)) for c in set(cat) | set(ref))); casos += 1
    base = {x[0]: PO._feitio(oficio.dist_efeitos(x[1], x[2], x[3])) for x in PO.REF}
    def ganho(**kw): g = [PO._feitio(oficio.dist_efeitos(s, t, fc, **kw)) - base[nm] for nm, s, t, fc, oc in PO.REF]; return sum(g) / len(g)
    def ganho_teto(tp):                     # a Têmpera Certa do Iniciante e do Aprendiz: só na peça que sai no teto
        g = []
        for nm, s, t, fc, oc in PO.REF:
            d0 = oficio.dist_efeitos(s, t, fc); d1 = oficio.dist_efeitos(s, t, fc, tempera=tp)
            f0 = sum((k[1] + k[2] / 2) * q for k, q in d0.items() if k[0] is not None and k[0] != t); f1 = sum((k[1] + k[2] / 2) * q for k, q in d1.items() if k[0] == t)
            g.append(f0 + f1 - base[nm])
        return sum(g) / len(g)
    linhas = []; dentro = True
    for k in ('malho_quente', 'paciencia', 'brio', 'tempera_certa'):
        vs = []
        for g in range(6):
            if k == 'malho_quente': v = ganho(prumo=H.num(k, 'calor', g) // H.MALHO_PRUMO)
            elif k in ('paciencia', 'brio'): v = ganho(prumo=H.num(k, 'prumo', g))
            else: v = ganho_teto(H.num(k, 'cheios', g)) if H.num(k, 'so_teto', g) else ganho(tempera=H.num(k, 'cheios', g))
            teto = O.FORCA_FEITIO[H.forca_do_grau(k, g)]             # a força que o grau deixa (6.2), nunca acima da dela (o teto da habilidade)
            dentro = dentro and v <= teto + 1e-9 and v >= -1e-9; vs.append(v)
        linhas.append(f"{nome(k)}: " + ' · '.join(f"{v:+.2f}" for v in vs).replace('.', ','))
    return [("HB10 A FORJA: com as de trabalho ligadas (o prumo até 5, a têmpera até 3), a chance de cada categoria igual à do dist_valor (B2: diferença até 1e−12); cada uma, grau a grau, no teto de feitio da força do grau (fraco 0,15 · normal 0,30 · forte 0,60; a média dos cinco ferreiros)",
             f"{casos} casos: a diferença máxima {dif:.1e}; a régua de feitio por grau (I·Ap·Ad·P·M·GM): {'; '.join(linhas)}", dif <= 1e-12 and dentro)]


# ---------- HB11 COPIAR E O ESTALO ----------
def hb11(n):
    """HB11 COPIAR E O ESTALO: a chance de colher o jeito de 5 a 90%; três tentativas e fecha; a cópia para no Mestre; o estalo em 4 a 8% das lutas (dureza 2 e 3), nunca dois na mesma semana"""
    E = mundo_de_prova(); ok = {}; p = E['gente']['eu']
    chs = []
    for mao in (0, 2, 4, 6, 8):
        for k in ('teima', 'riposta', 'sanha'):
            for cj in (None, 0, 5):
                q = dict(p, maestria={'espada': mao}, habilidades=({'colher_jeito': {'grau': cj}} if cj is not None else {})); chs.append(habilidade.chance_copia(q, k))
    ok['faixa'] = min(chs) >= 0.05 - 1e-9 and max(chs) <= 0.90 + 1e-9
    _mestre(E, [['pessoa', 'eu', 'copia.teima', 'soma', 1]] * 3)
    ok['tres'] = bool(PM_recusa(lambda: _mestre(E, [['pessoa', 'eu', 'copia.teima', 'soma', 1]])))
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='riposta', origem='copia')], ['pessoa', 'eu', 'hab.riposta', 'soma', 600], ['pessoa', 'eu', 'maestria.espada', 'poe', 8]])
    ok['para_no_mestre'] = habilidade.teto_de(E['gente']['eu'], 'riposta') == 4 and bool(PM_recusa(lambda: _mestre(E, [['pessoa', 'eu', 'hab.riposta', 'grau', 5]])))
    ok['apelao'] = bool(PM_recusa(lambda: _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='roda', origem='copia')]])))
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'esquece', 'riposta']])
    S = luta.nova([lado('eu', None, 'espada')], [lado('x', None, 'espada')], quieto=True); f = luta.por_nome(S, 'eu'); f['id'] = 'eu'; S['usadas'] = [f['arma']['item']]
    estalos = []; rolou = 0; nn = 1000; primeiro = None; G0 = teste.GERADOR_CEM; teste.GERADOR_CEM = random.Random(69001)      # (o banco) o dado de cem com semente fixa: a meta reproduzível
    try:
        while rolou < nn:                                   # uma luta por dia; conta só as lutas em que o estalo pode sair (fora da trava da semana: a rolagem acontece)
            S['dureza'] = dict(A=3 if rolou % 2 else 2, B=3); d0 = len(E['turno']['dados'])
            ef, frase, so_m = habilidade.estalo(E, S, f, 'eu')
            rolou += len(E['turno']['dados']) - d0
            if ef:
                novas = [x[4]['chave'] for x in ef if x[2] == 'habilidade']; estalos.append(E['relogio']['dia'])
                if primeiro is None: primeiro = novas
                _mestre(E, ef, 'o estalo de prova'); _mestre(E, [['pessoa', 'eu', 'habilidade', 'esquece', k] for k in novas])
            _mestre(E, [['relogio', 6]], 'um dia'); E['turno']['dados'].clear(); E['_novos'].clear()
    finally: teste.GERADOR_CEM = G0
    taxa = len(estalos) / max(1, rolou); semana = all(b - a >= H.ESTALO_SEMANA for a, b in zip(estalos, estalos[1:]))
    ok['estalo'] = 0.04 <= taxa <= 0.08; ok['semana'] = semana and bool(estalos)
    ok['olho_no_primeiro'] = bool(primeiro) and 'olho_luta' in primeiro
    # o estalo da gente do mundo é segredo (6.4): à mesa, no máximo "algo acendeu em X", sem o nome; o nome vai ao SÓ O MESTRE
    E2 = mundo_de_prova(); _mestre(E2, [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=20, atributos=dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=50, Afinidade=50), lugar='vila', moedas=0, papel='guarda', maestria={'espada': 4})]])
    S2 = luta.nova([lado('eu', None, 'espada'), lado('Zeca', None, 'espada')], [lado('x', None, 'espada')], quieto=True); g_ = luta.por_nome(S2, 'Zeca'); g_['id'] = 'zeca'
    luta.por_nome(S2, 'eu')['id'] = 'eu'; S2['usadas'] = [g_['arma']['item']]; S2['dureza'] = dict(A=3, B=3); sec = None; G0 = teste.GERADOR_CEM; teste.GERADOR_CEM = random.Random(69002)
    try:
        for _ in range(400):
            ef2, mesa2, so2 = habilidade.estalo(E2, S2, g_, 'zeca')
            if ef2: sec = (ef2, mesa2, so2); break
            _mestre(E2, [['relogio', 6]], 'um dia')
    finally: teste.GERADOR_CEM = G0
    ok['segredo'] = bool(sec) and not any(habilidade.nome(x[4]['chave']).lower() in sec[1].lower() for x in sec[0] if x[2] == 'habilidade') and 'só o Mestre' in sec[2] and 'Zeca' in sec[1]
    # o LEGADO (6.5): a peça de um mestre morto usada em 5 lutas de verdade ensina a técnica dela (do legado: até o Grão-Mestre), no evento da luta; quem já a tem por origem
    # igual ou maior (a classe), não (e a luta não é recusada por isso); o legado com técnica que não nasce de legado é recusado no item
    E3 = mundo_de_prova(); arma = next(i for i, it in E3['itens']['itens'].items() if it.get('dono') == 'eu' and it.get('uso') == 'arma')
    ok['legado_item'] = bool(PM_recusa(lambda: _mestre(E3, [['item', arma, 'legado', 'poe', dict(tecnica='sanha', de='o velho Bramo')]])))
    _mestre(E3, [['item', arma, 'legado', 'poe', dict(tecnica='roda', de='o velho Bramo')]], 'a peça do mestre morto')
    Sx = dict(mundo=True, usadas=[arma]); fx = dict(estado='pe'); antes = []
    for i in range(H.LEGADO_LUTAS):
        antes.append('roda' in (E3['gente']['eu'].get('habilidades') or {}))
        estado.aplica(E3, 'luta', habilidade.legado_luta(E3, Sx, fx, 'eu'), texto=f'a luta {i + 1} com a peça do mestre')
    rg = (E3['gente']['eu'].get('habilidades') or {}).get('roda') or {}
    ok['legado'] = not any(antes) and str(rg.get('origem', '')).startswith('legado') and bool(Sx.get('hab_mesa')) and not estado.valida(E3)
    _mestre(E3, [['pessoa', 'eu', 'habilidade', 'esquece', 'roda'], ['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='roda', origem='classe:Malhador')]], 'a Roda da classe')
    ef3 = habilidade.legado_luta(E3, Sx, fx, 'eu')
    ok['legado_classe'] = not any(x[2] == 'habilidade' for x in ef3) and not PM_recusa(lambda: estado.aplica(E3, 'luta', ef3, texto='mais uma luta com a peça'))
    # (Dia 59, a resposta 1c) O MESTRE ENSINA (6.5; REGRAS 29.6): sem a estima (+3 na fraca), recusa; com o pedido de ensino ganho (a marca ensino_aceito, posta pelo Mestre
    # depois do pedido), ensina; a marca de outro mestre não serve; os blocos juntos (10, o teto fraco), e no último a habilidade nasce, com a origem do mestre, e a marca sai
    E4 = mundo_de_prova(); at4 = dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=50, Afinidade=50)
    _mestre(E4, [['pessoa', 'nasce', 'zeca', dict(nome='Zeca', nivel=20, atributos=at4, lugar='vila', moedas=0, papel='ferreiro', maestria={'forja': 6})],
                 ['pessoa', 'zeca', 'habilidade', 'aprende', dict(chave='reparo', origem='mestre', grau=3)]], 'o mestre da prova')
    sem = PM_recusa(lambda: habilidade.ensina(E4, 'eu', 'zeca', 'reparo'))
    _mestre(E4, [['pessoa', 'eu', 'marca.ensino_aceito', 'poe', dict(mestre='otelo', chave='reparo', dia=E4['relogio']['dia'])]], 'a marca de outro')
    outro = PM_recusa(lambda: habilidade.ensina(E4, 'eu', 'zeca', 'reparo'))
    _mestre(E4, [['pessoa', 'eu', 'marca.ensino_aceito', 'poe', dict(mestre='zeca', chave='reparo', dia=E4['relogio']['dia'])]], 'o pedido de ensino ganho')
    for _ in range(8):                                      # (SÓ NO BANCO) o corpo descansado antes de cada jornada de ensino: a prova é a conta dos blocos, não o cansaço
        if 'reparo' in (E4['gente']['eu'].get('habilidades') or {}): break
        cp4 = E4['gente']['eu']['corpo']; ef4 = [['pessoa', 'eu', m, 'soma', -cp4[m]] for m in ('fome', 'sono', 'cansaco') if cp4.get(m)]
        if ef4: _mestre(E4, ef4, 'descansado')
        if PM_recusa(lambda: habilidade.ensina(E4, 'eu', 'zeca', 'reparo')): break          # recusado (o código sem o pedido de ensino): a conferência cai, sem quebrar a prova
    r4 = (E4['gente']['eu'].get('habilidades') or {}).get('reparo') or {}; m4 = E4['gente']['eu'].get('marca') or {}
    ok['ensino'] = (bool(sem) and 'estima' in sem and bool(outro) and str(r4.get('origem', '')).startswith('mestre:zeca') and (m4.get('ensino') or {}).get('n') == H.ENSINA_BLOCOS['fraco']
                    and m4.get('ensino_aceito') is None and not estado.valida(E4))
    ok['estado'] = not estado.valida(E)
    falhas = [k for k, v in ok.items() if not v]
    return [("HB11 COPIAR E O ESTALO (E O LEGADO): a chance de colher o jeito de 5 a 90%; três tentativas e fecha; a cópia para no Mestre (e o apelão não se copia); o estalo em 4 a 8% das lutas de verdade em que pode sair (dureza 2 e 3), nunca dois na mesma semana; o primeiro estalo traz o Olho de Luta; o estalo da gente do mundo só no SÓ O MESTRE; a peça do legado ensina na 5ª luta de verdade (e não a quem já tem a técnica por origem igual ou maior); (Dia 59) o mestre ensina a quem estima, ou a quem ganhou o pedido de ensino (a marca de outro mestre não serve), e a habilidade nasce no último bloco junto",
             f"a chance de 5 a 90%: de {100 * min(chs):.0f}% a {100 * max(chs):.0f}%; o estalo em {f'{100 * taxa:.1f}'.replace('.', ',')}% de {rolou} lutas em que podia sair (a conta: 6%, metade com dureza 2 e metade com 3; o dado de cem com semente fixa), {len(estalos)} estalos, {'nunca' if semana else 'DOIS'} na mesma semana; o primeiro trouxe {', '.join(habilidade.nome(k) for k in (primeiro or []))}; {sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else ''), not falhas)]


# ---------- HB12 A MESA E A ORDEM ----------
def hb12(n):
    """HB12 A MESA E A ORDEM: a linha (grau, marcas, a de luta), o quadro (batidas, pontos, trunfos), a ordem errada recusada antes do dado com a frase, o trunfo nunca para a luta"""
    E = mundo_de_prova(); ok = {}
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='sanha', origem='mestre')], ['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='malho_quente', origem='licao')], ['pessoa', 'eu', 'hab.sanha', 'soma', 4]])
    lin = habilidade.mao(E, 'eu'); ok['linha'] = 'Iniciante' in lin and 'marcas' in lin and 'de luta' in lin and 'vagas' in lin
    luta.semente(67001)
    a = lado('Aldric', dict(roda=3, trunfos=3, sanha=2), 'martelo', controla=True); b = lado('Bruto', dict(sanha=3), 'espada')
    S = luta.nova([a], [b], inicio='colado'); S['comecou'] = True
    erradas = ['Aldric: fazer riposta', 'Aldric: fazer brado', 'Aldric: fazer sanha defensiva', 'Aldric: trunfo=ameaca', 'Aldric: fazer voo', 'Aldric: atacar Bruto bigorna']
    log0 = list(S['log']); st0 = luta.D.r.getstate(); frases = [PM_recusa(lambda o=o: luta.ordem(S, o)) for o in erradas]
    ok['recusa'] = all(frases) and luta.D.r.getstate() == st0 and S['log'] == log0
    luta.ordem(S, 'Aldric: fazer roda em Bruto'); luta.ordem(S, 'Aldric: trunfo=tranco se carga>=6, senão dano')
    paradas = []
    while luta.corre(S, interativo=True) == 'parada':
        paradas += S['paradas']
        if S['r'] >= 2 and 'Roda' in luta.situacao(S): ok['quadro'] = True
        if S['fim']: break
    paradas += S['paradas']; q = luta.situacao(S)
    ok.setdefault('quadro', 'batidas' in q or 'trunfos' in q)
    ok['trunfo_nao_para'] = not any('trunfo' in x and 'acabaram' not in x for x in paradas)
    ok.update(_hb12_ordem())
    falhas = [k for k, v in ok.items() if not v]
    return [("HB12 A MESA E A ORDEM: a linha mostra grau, marcas e a de luta; o quadro mostra batidas, pontos e trunfos; a ordem errada é recusada antes do dado, com a frase (também os trunfos acabados e a Sanha, acesa ou armada, com a postura defensiva ou a bigorna); o trunfo nunca para a luta; refazer a Roda não zera as batidas; o Sopro de Volta é de dia (duas lutas no mesmo dia); a Guarda de Bigorna conta o uso (e toda habilidade do duelo, usada, conta o uso); o `fazer mira sempre` mira e atira até a ordem mudar; o Golpe de Voto de quem o jogador comanda só com a ordem; a Mão que Estanca do Mestre firma o caído e a do Grão-Mestre o levanta",
             f"a linha: «{lin[:150]}…»; as recusas: «{(frases[0] or '')[:70]}» · «{(frases[2] or '')[:70]}»; {sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else ''), not falhas)]


def _hb12_ordem():
    """as conferências novas da HB12 (o conserto da fase 2): cada uma numa luta pequena, sem dado de verdade (as recusas vêm antes do dado)"""
    ok = {}
    def luta_de(ha, hb_=None, fa='martelo', fb='espada', **kw):
        a = lado('Aldric', ha, fa, controla=True); b = lado('Bruto', hb_, fb, **kw); S = luta.nova([a], [b], inicio='colado', quieto=True); S['comecou'] = True
        return S, luta.por_nome(S, 'Aldric')
    S, f = luta_de(dict(trunfos=3)); f['trunfos'][0] = 0
    ok['trunfos_acabados'] = bool(PM_recusa(lambda: luta.ordem(S, 'Aldric: trunfo=dano'))) and not PM_recusa(lambda: luta.ordem(S, 'Aldric: trunfo=nao'))
    S, f = luta_de(dict(sanha=3, bigorna=3), fa='espada'); habilidade.acende(S, f, 'sanha')
    ok['sanha_postura'] = all(PM_recusa(lambda o=o: luta.ordem(S, o)) for o in ('Aldric: atacar Bruto defensiva', 'Aldric: atacar Bruto bigorna', 'Aldric: segurar defensiva'))
    S, f = luta_de(dict(sanha=3, bigorna=3), fa='espada'); luta.ordem(S, 'Aldric: fazer sanha')
    ok['sanha_armada'] = bool(PM_recusa(lambda: luta.ordem(S, 'Aldric: atacar Bruto bigorna')))
    S, f = luta_de(dict(roda=5)); luta.ordem(S, 'Aldric: fazer roda em Bruto'); f['batidas'] = 5; f['roda_entrou'] = True
    luta.ordem(S, 'Aldric: fazer roda em Bruto fecho=tranco')
    ok['roda_refeita'] = f['batidas'] == 5 and f['roda_entrou'] and f['fecho_tipo'] == 'tranco'
    E = mundo_de_prova()                                    # o Sopro de Volta é de dia: gasto numa luta de hoje, a luta seguinte do mesmo dia não o tem
    _mestre(E, [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave='sopro_volta', origem='classe:Sangrador', grau=2)], ['pessoa', 'eu', 'hab.sopro_volta', 'usada', E['relogio']['dia']]])
    d = estado.lutador(E, 'eu'); S = luta.nova([d, lado('Ali', None, 'espada')], [lado('B', None, 'espada')], quieto=True); f = luta.por_nome(S, d['nome'])
    x = luta.por_nome(S, 'Ali'); x['estado'] = 'caido'; x['caiu_r'] = 1; x['x'] = f['x']
    ok['sopro_de_dia'] = 'sopro_volta' in f['hab_dia'] and habilidade.decide(S, f, {}, False) is None
    luta.semente(67011); S, f = luta_de(None, dict(bigorna=3), fb='espada'); S['quieto'] = True; luta.corre(S)
    ok['bigorna_usos'] = (luta.por_nome(S, 'Bruto').get('hab_usos') or {}).get('bigorna', 0) > 0
    import provas
    luta.semente(67012); gastos = []
    for ordem in (None, 'fazer voto sempre'):               # o Golpe de Voto de quem o jogador comanda: sem a ordem, nunca gasta a Mana; com ela, gasta
        c = provas.clerigo('Aldric', habilidades={'golpe_voto': 3}, controla=True); S = luta.nova([c], [lado('Bruto', None, 'espada')], inicio='colado', quieto=True); S['comecou'] = True
        luta.ordem(S, 'Aldric: atacar Bruto'); f = luta.por_nome(S, 'Aldric')
        if ordem: luta.ordem(S, f'Aldric: {ordem}')
        for _ in range(4):
            if S['fim'] or luta.corre(S, interativo=True) != 'parada': break
        gastos.append((f.get('hab_usos') or {}).get('golpe_voto', 0))
    ok['voto_ordem'] = gastos[0] == 0 and gastos[1] > 0
    luta.semente(67013); sem_uso = []                    # cada habilidade de luta do duelo, usada pelo robô, conta o uso (a marca e o grau vêm dele: 6.2)
    for k, fam in DUELO.items():
        for _ in range(3):
            S = luta.nova([lado('a', {k: 3}, fam)], [lado('b', None, fam)], quieto=True); luta.corre(S)
            if (luta.por_nome(S, 'a').get('hab_usos') or {}).get(k, 0) > 0: break
        else: sem_uso.append(k)
    ok['usos_contam'] = not sem_uso
    luta.semente(67014); miras = []                      # `fazer mira` sem `sempre` mira uma vez; com `sempre`, mira e atira até a ordem mudar (6.4)
    for ordem in ('fazer mira', 'fazer mira sempre'):
        S = luta.nova([lado('Aldric', dict(mira_firme=2), 'arco', controla=True, molde='arqueiro')], [lado('Bruto', None, 'espada')], inicio='longe', quieto=True); S['comecou'] = True
        luta.ordem(S, 'Aldric: atacar Bruto'); luta.ordem(S, f'Aldric: {ordem}'); f = luta.por_nome(S, 'Aldric')
        for _ in range(8):
            if S['fim'] or luta.corre(S, interativo=True) != 'parada': break
        miras.append((f.get('hab_feitas') or []).count('mira_firme'))          # as vezes que mirou (a ação)
    ok['mira_sempre'] = miras[0] == 1 and miras[1] >= 2
    for gr, quer in ((4, 'firma'), (5, 'levanta')):           # a Mão que Estanca: do Mestre, o caído colado fica firme; no Grão-Mestre, levanta
        S = luta.nova([lado('Aldric', dict(estanca=gr), 'espada', controla=True), lado('Ali', None, 'espada')], [lado('Bruto', None, 'espada')], inicio='longe', quieto=True); S['comecou'] = True
        f = luta.por_nome(S, 'Aldric'); x = luta.por_nome(S, 'Ali'); x['estado'] = 'caido'; x['pv'] = 0; x['x'] = f['x']; x['morte'] = [0, 1]
        luta.ordem(S, 'Aldric: atar Ali'); ac = luta._decide(S, f, False); luta._ata(S, f, ac[1])
        ok[f'estanca_{quer}'] = (x['morte'][0] >= 3 and x['estado'] == 'caido') if quer == 'firma' else (x['estado'] == 'pe' and x['pv'] > 0)
    return ok


# ---------- HB13 LANÇAR ----------
def hb13(n):
    """HB13 LANÇAR: A Corrente, A Mão no Rito e A Mana Curta no mago contra mago (o do banco, de longe), por grau: na força do grau (6.2) e no teto delas (A Corrente forte; as outras
    normal); a Conjuração no teto de +8"""
    import provas, magia
    nn = max(1000, n // 4); linhas = []; dentro = True
    for k in ('corrente', 'mao_rito', 'mana_curta'):
        vs = []
        for g in range(6):
            sabe = ('seta', 'lança-de-fogo', 'raio', 'escudo')
            com = lambda: [provas.mago('a', sabe=sabe, habilidades={k: g})]; sem = lambda: [provas.mago('a', sabe=sabe)]; contra = lambda: [provas.mago('b', sabe=sabe)]
            v = delta(com, sem, contra, nn, 68001 + 10 * g + len(linhas) * 100, inicio='longe'); vs.append(v)
            dentro = dentro and v <= H.pontos_do_grau(k, g) + FOLGA
        linhas.append(f"{nome(k)}: " + ' · '.join(_f(v) for v in vs))
    m = provas.mago('a', sabe=('seta',), habilidades={'corrente': 5}); S = luta.nova([m], [provas.mago('b')], quieto=True); f = luta.por_nome(S, 'a')
    c0 = magia.conj(S, f, 'seta')[0]; f['corrente'] = 6; c1 = magia.conj(S, f, 'seta')[0]
    teto = c1 - c0 <= TE.FIXO_TETO
    return [("HB13 LANÇAR: A Corrente, A Mão no Rito e A Mana Curta no mago contra mago (de longe), por grau, na força do grau e no teto delas (a Corrente forte; as outras normal); a Conjuração no teto de +8",
             f"{'; '.join(linhas)} (a vitória com ela − sem ela, {nn} lutas por linha); a Corrente cheia soma {c1 - c0:g} na Conjuração", dentro and teto)]


# ---------- (Fase 4) HB14 a HB16: AS NOVE ASSINATURAS DE OFÍCIO E DE FALA ----------
F4_REF = 'c03393a'          # o motor de antes dos ganchos destas nove (a fase 4 das classes, revista): a HB14 roda as mesmas obras e falas nele e no de agora

_HB14_SCRIPT = r"""
import sys, os, json, random, tempfile, shutil, contextlib, io
os.chdir(sys.argv[1]); sys.path.insert(0, sys.argv[1]); saida = sys.argv[2]
d = tempfile.mkdtemp(prefix='m10_hb14_'); os.environ['MOTOR10_MUNDO'] = d
import estado, teste, oficio, fala, alquimia, encanto, noticias, itens
import provas_oficio as PO, provas_magia as PMg, provas_habilidades as PH
class Dado:
    def __init__(s, seed): s.r = random.Random(seed)
    def randbelow(s, n): return s.r.randrange(n)
teste.secrets = Dado(1414)
out = []
def faz(nome, f):
    try:
        with contextlib.redirect_stdout(io.StringIO()): r = f()
        out.append([nome, r.get('texto') if isinstance(r, dict) else r])
    except SystemExit as e: out.append([nome, 'RECUSA: ' + str(e)])
def fim(nome, E):
    out.append([nome + ': os eventos', [[e.get('tipo'), e.get('efeitos'), e.get('texto'), e.get('quem'), e.get('onde')] for e in E['_novos']]])
    out.append([nome + ': o estado', {k: E[k] for k in estado.ARQS}])
    out.append([nome + ': os dados', E['turno']['dados']])
E = PO.ferord(prata=300)
estado.aplica(E, 'gera', [['item', 'nasce', itens.item('arma', 1, 'Martelo de prova', familia='martelo', dono='eu')]], onde='vila', texto='o martelo de prova')
mid = f"i{E['itens']['seq']:04d}"
faz('ver', lambda: '\n'.join(oficio.ver(E, 'eu')))
faz('ajustar 1', lambda: oficio.ajustar(E, 'eu', mid))
faz('ajustar 2', lambda: oficio.ajustar(E, 'eu', mid))
estado.aplica(E, 'mestre', [['item', mid, 'dur', 'soma', -9]], texto='o martelo gasto')
ch = oficio._materia_conserto(E['itens']['itens'][mid])
estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + ch, 'soma', 6]], onde='vila', texto='a matéria do conserto')
faz('consertar 1', lambda: oficio.consertar(E, 'eu', mid, pontos=4))
faz('consertar 2', lambda: oficio.consertar(E, 'eu', mid))
faz('tenaz', lambda: PO.obra_de(E, PO.tenaz()))
fim('a forja', E)
for j in ('manso', 'firme', 'duro'):
    E = PH.mundo_de_prova()
    for deg in ('pequeno', 'medio', 'grande', 'absurdo'):
        faz(f'conta {deg} {j}', lambda: fala.conta_pedido(E, 'eu', 'otelo', deg, j))
        faz(f'pede {deg} {j}', lambda: fala.pede(E, 'eu', 'otelo', deg, f'o pedido {deg} {j}', j)[1])
    faz('noticia', lambda: estado.aplica(E, 'fala', noticias.nova(E, 'vila', f'Aldric fez a prova {j}', 1, ('prova',), quem='eu') + [['pessoa', 'eu', 'moedas', 'soma', 1]], onde='vila', quem=['eu'], texto='a notícia') or 'ok')
    fim(f'a fala ({j})', E)
E = PMg.vila(1, botica=2)
estado.aplica(E, 'mestre', [['pessoa', 'eu', 'maestria.alquimia', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in alquimia.materia_leva('cura', 0).items()]
              + [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in alquimia.materia_leva('remédio', 0).items()], texto='a alquimista de prova')
faz('pede cura', lambda: alquimia.pede(E, 'eu', 'cura', 0))
faz('leva cura', lambda: PMg.termina(E, 'eu', alquimia.fazer(E, 'eu', 'cura', 0)))
faz('leva cura 2', lambda: PMg.termina(E, 'eu', alquimia.fazer(E, 'eu', 'cura', 0)))
faz('leva remédio', lambda: PMg.termina(E, 'eu', alquimia.fazer(E, 'eu', 'remédio', 0)))
fim('a alquimia', E)
E = PMg.vila(1, runas=2)
PMg.gente(E, 'ans', 'Anselmo', tradicao='arcano', maestria={'arcano': 4, 'encanto': 2}, feiticos=['prender'])
s0 = E['itens']['seq']; mat = encanto.essencia(1)
estado.aplica(E, 'mestre', [['pessoa', 'eu', 'maestria.forja', 'poe', 4], ['pessoa', 'eu', 'maestria.encanto', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in mat.items()]
              + [['item', 'nasce', itens.item('arma', 1, f'Lâmina de prova {i}', familia='espada', dono='eu', feito_por='eu')] for i in (1, 2)], texto='a mesa de prova')
for i in (1, 2):
    iid = f'i{s0 + i:04d}'
    faz(f'chance {i}', lambda: encanto.chance_primeira(E, 'eu', iid))
    faz(f'grava {i}', lambda: PMg.termina(E, 'eu', encanto.gravar(E, 'eu', iid, 'prender', com='ans')))
fim('o encanto', E)
json.dump(out, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, default=str, sort_keys=True)
shutil.rmtree(d, ignore_errors=True)
"""


def hb14(n):
    """HB14 NADA MUDA SEM ELAS (fase 4): quem não tem nenhuma das nove vê o motor de antes, dado por dado. As mesmas obras e falas, com o dado de semente fixa (o secrets do
    teste.rola posto), no motor de antes dos ganchos (F4_REF, tirado do git) e no de agora: o ajuste (duas vezes), o conserto, a forja, os pedidos (os quatro degraus, os três
    jeitos), a notícia de quem fala, as levas e as gravações. Iguais: os textos, os eventos, os dados e o estado no fim"""
    aqui = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix='m10_hb14f_')
    nm = 'HB14 NADA MUDA SEM ELAS (fase 4)'
    try:
        raiz = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=aqui, capture_output=True, text=True).stdout.strip()
        arq = subprocess.run(['git', 'archive', F4_REF, 'motor10'], cwd=raiz, capture_output=True) if raiz else None
        if not raiz or arq.returncode: return [(nm, f'sem o motor de antes no git ({F4_REF}): não conferido', False)]
        subprocess.run(['tar', '-x', '-C', tmp], input=arq.stdout, check=True)
        script = os.path.join(tmp, 'hb14.py'); open(script, 'w', encoding='utf-8').write(_HB14_SCRIPT)
        res = {}
        for nome_, pasta in (('antes', os.path.join(tmp, 'motor10')), ('agora', aqui)):
            sai = os.path.join(tmp, f'{nome_}.json')
            r = subprocess.run([sys.executable, script, pasta, sai], capture_output=True, text=True, env=dict(os.environ, TMPDIR=tmp))
            if r.returncode: return [(nm, f'o motor {nome_} quebrou: {r.stderr[-300:]}', False)]
            res[nome_] = json.load(open(sai, encoding='utf-8'))
    finally: shutil.rmtree(tmp, ignore_errors=True)
    a, b = res['antes'], res['agora']
    dif = [x[0] for x, y in zip(a, b) if x != y] + (['(o número de passos)'] if len(a) != len(b) else [])
    passos = [x for x in b if not x[0].endswith((': os eventos', ': o estado', ': os dados'))]
    dados = sum(len(x[1]) for x in b if x[0].endswith(': os dados')); recusas = sum(1 for x in passos if isinstance(x[1], str) and x[1].startswith('RECUSA'))
    return [(f"{nm}: quem não tem nenhuma das nove vê o motor de antes ({F4_REF}), dado por dado: as mesmas obras e falas, com o dado de semente fixa, nos dois motores (o ajuste duas vezes, "
             f"o conserto, a forja, os pedidos nos quatro degraus e nos três jeitos, a notícia de quem fala, as levas, as gravações): os textos, os eventos, os dados e o estado no fim",
             f"{len(passos)} passos ({recusas} recusas do mundo, iguais), {dados} dados: " + ('iguais, texto por texto e evento por evento' if not dif else f"DIFERENTES: {', '.join(dif[:8])}"), not dif)]


def _hab(E, k, pid='eu'): return (E['gente'][pid].get('habilidades') or {}).get(k) or {}
def _marcas(E, k, pid='eu'): return _hab(E, k, pid).get('marcas', 0)


def _aprende(E, k, origem, grau=0, mao=None, marcas=None):
    """a habilidade de prova, pela mão do Mestre (o grau ao nascer; a mão no caminho; com `marcas`, as marcas postas)"""
    ef = [['pessoa', 'eu', 'habilidade', 'aprende', dict(chave=k, origem=origem, **({'grau': grau} if grau else {}))]]
    ef += [['pessoa', 'eu', f'maestria.{c}', 'poe', v] for c, v in (mao or {}).items()]
    _mestre(E, ef, f'{habilidade.nome(k)} de prova')
    if marcas is not None and marcas != _marcas(E, k): _mestre(E, [['pessoa', 'eu', f'hab.{k}', 'soma', marcas - _marcas(E, k)]], 'as marcas de prova')


def _nasce(E, pid, nome, lugar='vila', **mais):
    at = dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=50, Afinidade=50)
    estado.aplica(E, 'gera', [['pessoa', 'nasce', pid, dict(nome=nome, nivel=20, atributos=at, lugar=lugar, moedas=50, **mais)]], texto=f'{nome} nasce para a prova')


def _peca(E, cat, nome_, dono, **kw):
    estado.aplica(E, 'gera', [['item', 'nasce', item('arma', cat, nome_, familia=kw.pop('familia', 'espada'), dono=dono, **kw)]], texto='a peça de prova')
    return f"i{E['itens']['seq']:04d}"


def _descansa(E, pid='eu'): E['gente'][pid]['corpo'].update(fome=0, sono=0, cansaco=0)      # SÓ NO BANCO: a prova é da bancada, não do corpo


def _ultimo(E): return E['_novos'][-1]['tipo'] if E['_novos'] else None


def hb15(n):
    """HB15 O GANCHO DE CADA UMA (fase 4): cada uma das nove faz o que a linha do catálogo e o D3 dizem, onde o motor já age (o ajuste, o conserto, a gravação, a leva, o pedido)
    ou pelo comando curto (ler, talhar, apregoar, empenhar), e marca pela regra 6.2 (uma marca por cena, a dureza da cena, +1 com 3 usos, menos o desconto do grau), no tipo de
    evento da cena; o dado posto à mão (a faixa sem o acaso)"""
    import oficio, encanto, alquimia, noticias, gente, regiao, provas_oficio as PO, provas_magia as PMg, provas_regiao as PR
    ok = {}; mc = habilidade.marca_cena
    # o AJUSTE FINO: mais no teste (e menos blocos do Aprendiz em diante); a marca pela chance de não acertar; refazer o ajuste que a peça já tem não marca
    E = PO.ferord(prata=300); mid = _peca(E, 1, 'Martelo de prova', 'eu', familia='martelo')
    c0 = oficio.conta_ajuste(E, 'eu', 1); _aprende(E, 'ajuste_fino', 'mestre'); c1 = oficio.conta_ajuste(E, 'eu', 1)
    ok['ajuste_conta'] = c1['fino'] == H.num('ajuste_fino', 'teste', 0) and c1['soma'] == c0['soma'] + c1['fino'] and c1['acerta'] == oficio.chances(c1['soma'], c1['contra'])[0] \
        and 'o Ajuste Fino' in oficio.ajuste_chance(E, 'eu', mid)
    with PMg.dado_posto([0]): R = PMg.termina(E, 'eu', quieto(oficio.ajustar, E, 'eu', mid))
    m1 = _marcas(E, 'ajuste_fino')
    ok['ajuste_marca'] = R['fim'] == 'acertou' and m1 == mc(H.dureza(1 - c1['acerta']), 1, True, 'ajuste_fino', 0) > 0 and 'o Ajuste Fino 1' in R['texto'] and _ultimo(E) == 'ajustar'
    _descansa(E)
    with PMg.dado_posto([0]): PMg.termina(E, 'eu', quieto(oficio.ajustar, E, 'eu', mid))
    ok['ajuste_refeito'] = _marcas(E, 'ajuste_fino') == m1
    ok['ajuste_inteiro'] = not estado.valida(E)
    # a MÃO DE REPARO: o bloco do conserto; a cena é o conserto do dia (a dureza da obra que ele serve; os blocos somam: com 3, +1; o que o dia já deu sai da conta)
    E = PO.ferord(prata=300); mid = _peca(E, 1, 'Martelo de prova', 'eu', familia='martelo')
    _aprende(E, 'reparo', 'mestre'); d = H.dureza(oficio._errar_conserto(E, 'eu', 1, 'forja', 'vila'))
    ch = oficio._materia_conserto(E['itens']['itens'][mid]); estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + ch, 'soma', 9]], onde='vila', texto='a matéria do conserto')
    blocos = 0; dadas = []
    for _ in range(3):
        _mestre(E, [['item', mid, 'dur', 'soma', -3]], 'o martelo gasto'); _descansa(E)
        R = quieto(oficio.consertar, E, 'eu', mid); blocos += R['feitos']; dadas.append(_marcas(E, 'reparo'))
    cc = (E['gente']['eu'].get('marca') or {}).get('conserto_cena') or {}
    ok['reparo_bloco'] = oficio.conserto_bloco(E, 'eu') == H.num('reparo', 'bloco', 0)
    ok['reparo_marca'] = blocos == 3 and dadas == [mc(d, k, False, 'reparo', 0) for k in (1, 2, 3)] and cc.get('usos') == 3 and cc.get('dadas') == dadas[-1] and _ultimo(E) == 'consertar'
    ok['reparo_inteiro'] = not estado.valida(E)
    E = PO.ferord(prata=300); mid = _peca(E, 1, 'Martelo de prova', 'eu', familia='martelo')
    # o LER A PEÇA: lê à vista pelo grau (o Iniciante, a categoria); a janela do dia marca a peça nova de outro (a dureza pela categoria), num evento da forja
    _nasce(E, 'otelo', 'Otelo'); rara = _peca(E, 2, 'Espada de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}, {'chave': 'gume'}])
    _aprende(E, 'ler_peca', 'classe:runeiro'); t = quieto(habilidade.le, E, 'eu', rara); m = _marcas(E, 'ler_peca')
    ok['le_ve'] = 'a categoria: Raro' in t and 'a durabilidade:' not in t and 'ainda não lê' in t
    ok['le_marca'] = m == mc(3, 1, True, 'ler_peca', 0) and _ultimo(E) == 'forjar'
    t2 = quieto(habilidade.le, E, 'eu', rara); t3 = quieto(habilidade.le, E, 'eu', mid)
    ok['le_janela'] = _marcas(E, 'ler_peca') == m and 'já a leu antes' in t2 and 'é sua' in t3
    # o RISCO DO TALHO: a chance à mesa sem rolar; o efeito de regra entra no livro de talhos; recusa o de número, a peça abaixo do Raro e o que já está no livro
    _aprende(E, 'risco_talho', 'classe:mestre_molde'); ch_ = habilidade._talho_confere(E, 'eu', rara, 'derruba')[5]
    ok['talho_recusa'] = bool(PM_recusa(lambda: habilidade.talho(E, 'eu', rara, 'gume'))) and bool(PM_recusa(lambda: habilidade.talho(E, 'eu', mid, 'derruba'))) \
        and 'O RISCO DO TALHO' in habilidade.talho_chance(E, 'eu', rara, 'derruba')
    _descansa(E)
    with PMg.dado_posto([0]): quieto(habilidade.talho, E, 'eu', rara, 'derruba')
    p = E['gente']['eu']
    ok['talho_livro'] = 'derruba' in (p.get('talhos') or []) and ((p.get('marca') or {}).get('talho') or {}).get(rara) == 1 \
        and _marcas(E, 'risco_talho') == mc(H.dureza(1 - ch_), 1, True, 'risco_talho', 0) and bool(PM_recusa(lambda: habilidade.talho_chance(E, 'eu', rara, 'derruba')))
    ok['ler_talho_inteiro'] = not estado.valida(E)
    # o TRAÇO FIEL: a gravação que erra por até N sai inteira (o grau de quem sabe); sem ele, a mesma margem sai abaixo
    E = PMg.vila(1, runas=2); PMg.gente(E, 'ans', 'Anselmo', tradicao='arcano', maestria={'arcano': 4, 'encanto': 2}, feiticos=['prender'])
    s0 = E['itens']['seq']; mat = encanto.essencia(1)
    _mestre(E, [['pessoa', 'eu', 'maestria.forja', 'poe', 4], ['pessoa', 'eu', 'maestria.encanto', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in mat.items()]
            + [['item', 'nasce', item('arma', 1, f'Lâmina de prova {i}', familia='espada', dono='eu', feito_por='eu')] for i in (1, 2)], 'a mesa de prova')
    a, b = f'i{s0 + 1:04d}', f'i{s0 + 2:04d}'
    with PMg.dado_posto([-1]): PMg.termina(E, 'eu', quieto(encanto.gravar, E, 'eu', a, 'prender', com='ans'))
    _aprende(E, 'traco_fiel', 'classe:riscador')
    with PMg.dado_posto([-1]): R = PMg.termina(E, 'eu', quieto(encanto.gravar, E, 'eu', b, 'prender', com='ans'))
    ga = [e['grau'] for e in E['itens']['itens'][a].get('encantos') or []]; gb = [e['grau'] for e in E['itens']['itens'][b].get('encantos') or []]
    ok['traco_segura'] = len(ga) == len(gb) == 1 and gb[0] == ga[0] + 1 and 'o Traço Fiel segura o traço' in R['texto'] and _marcas(E, 'traco_fiel') > 0 and _ultimo(E) == 'encantar'
    ok['encanto_inteiro'] = not estado.valida(E)
    # a MEDIDA CERTA: a leva de poção rende mais (do Adepto: +1); a marca pela chance da leva
    E = PMg.vila(1, botica=2)
    _mestre(E, [['pessoa', 'eu', 'maestria.alquimia', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in alquimia.materia_leva('cura', 0).items()], 'a alquimista de prova')
    def leva():
        antes = dict(E['gente']['eu'].get('carga') or {}); _descansa(E)
        with PMg.dado_posto([0]): R = PMg.termina(E, 'eu', quieto(alquimia.fazer, E, 'eu', 'cura', 0))
        dep = E['gente']['eu'].get('carga') or {}
        return R, sum(q - antes.get(k, 0) for k, q in dep.items() if q > antes.get(k, 0))
    R0, d0 = leva(); _aprende(E, 'medida_certa', 'classe:boticario', grau=2); R1, d1 = leva()
    ok['medida_rende'] = d1 == d0 + H.num('medida_certa', 'pocoes', 2) == d0 + 1 and 'a Medida Certa: +1' in R1['texto'] and _marcas(E, 'medida_certa') > H.MARCAS[2] and _ultimo(E) == 'alquimia'
    ok['alquimia_inteira'] = not estado.valida(E)
    # o OLHO DE AVALIADOR: a conta à mesa leva o que ele vê, grau a grau; conta como usado no pedido (a marca da cena da fala)
    E = mundo_de_prova(); t0 = fala.diz_conta(E, fala.conta(E, 'eu', 'otelo', 'medio'))
    _aprende(E, 'avaliador', 'classe:boticario'); t1 = fala.diz_conta(E, fala.conta(E, 'eu', 'otelo', 'medio'))
    _pede(E, 'medio', 'o preço do sal', margem=0); fc = (E['gente']['eu'].get('marca') or {}).get('fala_cena') or {}
    ok['avaliador_ve'] = 'Avaliador' not in t0 and 'O Olho de Avaliador (Iniciante) vê: o degrau certo' in t1 and 'a CD por dentro' not in t1
    ok['avaliador_marca'] = _marcas(E, 'avaliador') > 0 and (fc.get('usos') or {}).get('avaliador') == 1
    E2 = mundo_de_prova(); _aprende(E2, 'avaliador', 'classe:boticario', grau=3); t3 = fala.diz_conta(E2, fala.conta(E2, 'eu', 'otelo', 'medio', 'duro'))
    ok['avaliador_perito'] = 'a opinião de Otelo' in t3 and 'a CD por dentro' in t3 and 'do jeito duro' in t3 and 'o querer da semana' not in t3
    # o PENHOR: a promessa empenhada a quem está aqui; cumprida, quem ouviu lembra bem e a cena marca; quebrada, lembra mal
    _aprende(E, 'penhor', 'classe:fiel_santuario'); quieto(habilidade.penhor, E, 'eu', 'otelo', 'trazer o sal')
    ok['penhor_abre'] = 'otelo' in ((E['gente']['eu'].get('marca') or {}).get('penhor') or {}) and bool(PM_recusa(lambda: habilidade.penhor(E, 'eu', 'otelo', 'outra coisa')))
    d_ = ((E['gente']['eu'].get('marca') or {}).get('penhor') or {})['otelo']['dureza']
    v0 = gente.opiniao(E, 'otelo', 'eu')[0]; quieto(habilidade.penhor, E, 'eu', 'otelo', fecha='cumprida'); v1 = gente.opiniao(E, 'otelo', 'eu')[0]; m = _marcas(E, 'penhor')
    quieto(habilidade.penhor, E, 'eu', 'otelo', 'pagar a dívida'); quieto(habilidade.penhor, E, 'eu', 'otelo', fecha='quebrada'); v2 = gente.opiniao(E, 'otelo', 'eu')[0]
    ok['penhor_fecha'] = v1 - v0 == H.num('penhor', 'cumprida', 0) and v2 - v1 == H.num('penhor', 'quebrada', 0) and m == mc(d_, 1, True, 'penhor', 0) > 0 \
        and _marcas(E, 'penhor') == m and not (E['gente']['eu'].get('marca') or {}).get('penhor')
    ok['fala_inteira'] = not estado.valida(E) and not estado.valida(E2)
    # a VOZ DA PRAÇA (num mundo gerado, com estradas): um dado só para todos os que ouvem (até 3 no Iniciante; ao menos 2); a conta antes; uma vez por dia; a notícia anda uma estrada
    E = PR.com_personagem(PR.mundo(1)); lid = E['gente']['eu']['lugar']; dia = E['relogio']['dia']; ids = []
    for k in sorted(E['gente']):
        q = E['gente'][k]
        if k == 'eu' or not isinstance(q, dict) or q.get('estado') != 'vivo' or q.get('jogador') or estado.onde(E, k) != lid: continue
        try:
            if not quieto(fala.conta, E, 'eu', k, 'medio')['surdo']: ids.append(k)
        except SystemExit: pass
    _aprende(E, 'voz_praca', 'licao'); dois = ','.join(ids[:2])
    ok['praca_quem'] = len(ids) >= 4 and bool(PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'x', ','.join(ids[:4]), so_conta=True))) \
        and bool(PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'x', ids[0], so_conta=True))) and bool(PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'o preço do sal', dois)))
    quieto(fala.praca, E, 'eu', 'medio', 'o preço do sal', dois, so_conta=True)
    espera = mc(H.dureza(1 - max(fala.conta(E, 'eu', k, 'medio')['passa'] for k in ids[:2])), 2, True, 'voz_praca', 0)      # a dureza de quem decide a metade (a dois, o mais fácil: a revisão da fase 4); um uso por quem ouve
    with PMg.dado_posto([0]): t = quieto(fala.praca, E, 'eu', 'medio', 'o preço do sal', dois)
    p = E['gente']['eu']; nv = E['mundo']['noticias'][max(E['mundo']['noticias'])]
    viz = {y for y, _e, _b, ab in regiao.grafo(E).get(noticias.origem(E, lid), []) if ab}
    ok['praca_pregao'] = 'A praça se convence: 2 de 2' in t and _hab(E, 'voz_praca').get('usada') == dia and (p.get('marca') or {}).get('praca') == dict(dia=dia, lugar=lid) \
        and _marcas(E, 'voz_praca') == espera > 0
    ok['praca_noticia'] = 'pregão' in nv['tags'] and nv.get('quem') == 'eu' and bool(viz) and all(nv['chegou'].get(y) == [dia, 1] for y in viz)
    ok['praca_dia'] = bool(PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'de novo', dois, so_conta=True)))
    ok['praca_inteira'] = not estado.valida(E)
    falhas = [k for k, v in ok.items() if not v]
    return [("HB15 O GANCHO DE CADA UMA (fase 4): o Ajuste Fino (o teste e a marca do ajuste; o refeito não marca) · a Mão de Reparo (o bloco; a cena do conserto do dia) · o Ler a Peça "
             "(o que lê pelo grau; a janela do dia, num evento da forja) · o Risco do Talho (a chance antes, o livro de talhos, as recusas) · o Traço Fiel (a gravação que erra por pouco sai "
             "inteira) · a Medida Certa (a leva rende mais) · o Olho de Avaliador (a conta à mesa, grau a grau; usado no pedido) · o Penhor (cumprida e quebrada) · a Voz da Praça "
             "(um dado para todos; a conta antes; uma vez por dia; a notícia anda uma estrada); cada uma marca pela 6.2 no tipo de evento da cena; o estado inteiro",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else ''), not falhas)]


def _limiar(E, k, origem, mao):
    """(a HB16) o Perito com as marcas do Mestre menos uma e a mão do Mestre no caminho (SÓ NO BANCO: o Mestre os põe): falta só a cena de dureza 5"""
    _aprende(E, k, origem, grau=3, mao=mao); _aprende_marcas = habilidade.pede_marcas(E['gente']['eu'], k, 4) - 1
    _mestre(E, [['pessoa', 'eu', f'hab.{k}', 'soma', _aprende_marcas - _marcas(E, k)]], 'as marcas de prova')


def _subiu(E, k): r = _hab(E, k); return r.get('grau') == 4 and len(r.get('feitos') or []) == 1


def hb16(n):
    """HB16 A SUBIDA PELO JOGO (fase 4): o Mestre (o grau que a Plena da classe pede, ou o teto se é menor) sai do jogo: com as marcas e a mão, uma cena de dureza 5 vencida com a
    habilidade dá o feito, no evento da cena, e ela sobe. As nove, cada uma pelo caminho dela: a obra que remata (o Ajuste Fino; a Medida Certa; o Traço Fiel), a cena do dia (a
    Mão de Reparo; o Ler a Peça), a fala (o Olho de Avaliador; o Penhor cumprido; a Voz da Praça, um dado para dois) e o comando com dado (o Risco do Talho). E a marca de cada uma
    das nove numa cena de dureza 5 vencida, grau a grau até o Mestre: nunca 0"""
    import oficio, alquimia, encanto, provas_oficio as PO, provas_magia as PMg
    ok = {}; L = []
    E = PO.ferord(prata=300); _nasce(E, 'otelo', 'Otelo')
    _limiar(E, 'ajuste_fino', 'mestre', {})
    cat = next(c for c in range(1, len(T.CATS)) if H.dureza(1 - oficio.conta_ajuste(E, 'eu', c)['acerta']) >= H.FEITO_DUREZA)
    pc = _peca(E, cat, 'Martelo de prova', 'eu', familia='martelo')
    with PMg.dado_posto([0]): R = PMg.termina(E, 'eu', quieto(oficio.ajustar, E, 'eu', pc))
    ok['ajuste_fino'] = _subiu(E, 'ajuste_fino') and 'SOBE' in R['texto']; L.append(f"o Ajuste Fino: o ajuste de uma peça {oficio.FEM[cat]}")
    _limiar(E, 'reparo', 'mestre', {})
    cat = next(c for c in range(len(T.CATS)) if c < len(oficio.O.MAO_DA_OBRA) and oficio.mao(E['gente']['eu']) >= oficio.O.MAO_DA_OBRA[c]
               and H.dureza(oficio._errar_conserto(E, 'eu', c, 'forja', 'vila')) >= H.FEITO_DUREZA)
    pc = _peca(E, cat, 'Espada gasta de prova', 'eu'); it = E['itens']['itens'][pc]
    _mestre(E, [['item', pc, 'dur', 'soma', -3]], 'a peça gasta'); estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + oficio._materia_conserto(it), 'soma', 3]], onde='vila', texto='a matéria')
    _descansa(E); R = quieto(oficio.consertar, E, 'eu', pc)
    ok['reparo'] = _subiu(E, 'reparo') and _ultimo(E) == 'habilidade' and 'SOBE' in R['texto']; L.append(f"a Mão de Reparo: o conserto de uma peça {oficio.FEM[cat]}")
    _limiar(E, 'ler_peca', 'classe:marcador', {})
    cat = next(c for c in range(len(T.CATS)) if min(H.FEITO_DUREZA, c + 1) >= H.FEITO_DUREZA)
    pc = _peca(E, cat, 'Lâmina de Otelo', 'otelo'); t = quieto(habilidade.le, E, 'eu', pc)
    ok['ler_peca'] = _subiu(E, 'ler_peca') and 'SOBE' in t and _ultimo(E) == 'habilidade'; L.append(f"o Ler a Peça: a leitura de uma peça {oficio.FEM[cat]} de outro")
    _limiar(E, 'risco_talho', 'classe:mestre_molde', {})
    pc = _peca(E, 2, 'Espada boa de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}])
    if H.dureza(1 - habilidade._talho_confere(E, 'eu', pc, 'derruba')[5]) < H.FEITO_DUREZA: pc = _peca(E, 4, 'Espada única de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}])
    _descansa(E)
    with PMg.dado_posto([0]): t = quieto(habilidade.talho, E, 'eu', pc, 'derruba')
    ok['risco_talho'] = _subiu(E, 'risco_talho') and 'SOBE' in t; L.append(f"o Risco do Talho: o estudo de uma peça {oficio.FEM[E['itens']['itens'][pc]['cat']]}")
    ok['forja_inteira'] = not estado.valida(E)
    E = PMg.vila(1, botica=2); _limiar(E, 'medida_certa', 'classe:boticario', {'alquimia': 4})
    cat = next(c for c in range(len(T.CATS)) if H.dureza(1 - oficio.conta(E, 'eu', c, 'alquimia')['acerta']) >= H.FEITO_DUREZA)
    nuc = [['item', 'nasce', dict(tipo='nucleo', cat=cat, nome='Núcleo de prova', dur=[1, 1], dono='eu', onde=None, de='bicho de prova', historia=[])]] if oficio.O.pede_nucleo(cat) else []
    _mestre(E, [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in alquimia.materia_leva('cura', cat).items()] + nuc, 'a matéria da leva')
    with PMg.dado_posto([0]): R = PMg.termina(E, 'eu', quieto(alquimia.fazer, E, 'eu', 'cura', cat, nucleo=f"i{E['itens']['seq']:04d}" if nuc else None))
    ok['medida_certa'] = _subiu(E, 'medida_certa'); L.append(f"a Medida Certa: a leva de cura {oficio.FEM[cat]}")
    ok['alquimia_inteira'] = not estado.valida(E)
    E = PMg.vila(1, runas=2); PMg.gente(E, 'ans', 'Anselmo', tradicao='arcano', maestria={'arcano': 4, 'encanto': 2}, feiticos=['prender'])
    _limiar(E, 'traco_fiel', 'classe:marcador', {'encanto': 4}); lid = E['gente']['eu']['lugar']
    ks = {c: oficio.conta(E, 'eu', c, 'encanto', lid) for c in range(len(T.CATS))}      # a dureza da gravação: a chance de não gravar inteiro, com o Traço Fiel
    cat = next(c for c in range(len(T.CATS)) if H.dureza(1 - oficio.chance_de(ks[c]['contra'] - ks[c]['soma'] - encanto.traco_fiel(E, 'eu'))) >= H.FEITO_DUREZA)
    s0 = E['itens']['seq']; nuc = [['item', 'nasce', dict(tipo='nucleo', cat=cat, nome='Núcleo de prova', dur=[1, 1], dono='eu', onde=None, de='bicho de prova', historia=[])]] if oficio.O.pede_nucleo(cat) else []
    _mestre(E, [['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in encanto.essencia(cat).items()]
            + [['item', 'nasce', item('arma', cat, 'Lâmina boa de prova', familia='espada', dono='eu', feito_por='eu')]] + nuc, 'a peça e a essência')
    with PMg.dado_posto([0]): R = PMg.termina(E, 'eu', quieto(encanto.gravar, E, 'eu', f'i{s0 + 1:04d}', 'prender', com='ans', nucleo=f'i{s0 + 2:04d}' if nuc else None))
    ok['traco_fiel'] = _subiu(E, 'traco_fiel') and 'SOBE' in R['texto'] and _ultimo(E) == 'habilidade'; L.append(f"o Traço Fiel: a gravação numa peça {oficio.FEM[cat]}")
    ok['encanto_inteiro'] = not estado.valida(E)
    E = mundo_de_prova(); _limiar(E, 'avaliador', 'classe:boticario', {'alquimia': 4})      # (a revisão da fase 4) a do Boticário segue a mãe dele, a alquimia (a lista do gerador)
    deg = next(g for g in H.FALA_ORDEM if H.dureza(1 - fala.conta(E, 'eu', 'otelo', g)['passa']) >= H.FEITO_DUREZA)
    R, t = _pede(E, deg, 'o pedido de prova', margem=0)
    ok['avaliador'] = _subiu(E, 'avaliador') and R['ganhou']; L.append(f"o Olho de Avaliador: um pedido {H.FALA_DIZ[deg]}")
    ok['fala_inteira'] = not estado.valida(E)
    E = mundo_de_prova(); _limiar(E, 'penhor', 'classe:fiel_santuario', {'fé': 4})      # o penhor que paga o pedido de dureza 5 do dia guarda a dureza dele; cumprido, é a cena vencida
    deg = next(g for g in H.FALA_ORDEM if H.dureza(1 - fala.conta(E, 'eu', 'otelo', g)['passa']) >= H.FEITO_DUREZA)
    _pede(E, deg, 'o pedido de prova', margem=0); quieto(habilidade.penhor, E, 'eu', 'otelo', 'pagar o pedido com trabalho')
    d_ = ((((E['gente']['eu'].get('marca') or {}).get('penhor') or {}).get('otelo')) or {}).get('dureza'); t = quieto(habilidade.penhor, E, 'eu', 'otelo', fecha='cumprida')
    ok['penhor'] = d_ == H.FEITO_DUREZA and _subiu(E, 'penhor') and 'SOBE' in t; L.append(f"o Penhor: a promessa que pagou um pedido {H.FALA_DIZ[deg]}, cumprida")
    E2 = mundo_de_prova(); _nasce(E2, 'bruna', 'Bruna'); _limiar(E2, 'voz_praca', 'classe:pregoeiro', {'comércio': 4})      # o pregão: a dureza de quem decide a metade (a dois, o mais fácil)
    deg = next(g for g in H.FALA_ORDEM if H.dureza(1 - max(fala.conta(E2, 'eu', k, g)['passa'] for k in ('bruna', 'otelo'))) >= H.FEITO_DUREZA)
    quieto(fala.praca, E2, 'eu', deg, 'o pregão de prova', 'bruna,otelo', so_conta=True)
    with PMg.dado_posto([0]): t = quieto(fala.praca, E2, 'eu', deg, 'o pregão de prova', 'bruna,otelo')
    ok['voz_praca'] = _subiu(E2, 'voz_praca') and 'A praça se convence: 2 de 2' in t and 'SOBE' in t; L.append(f"a Voz da Praça: um pregão {H.FALA_DIZ[deg]} a dois")
    ok['penhor_praca_inteira'] = not estado.valida(E) and not estado.valida(E2)
    nunca0 = {k: [habilidade.marca_cena(H.FEITO_DUREZA, 1, True, k, g) for g in range(5)] for k in F4_NOVE}
    ok['marca_nunca_0'] = all(min(v) > 0 for v in nunca0.values())
    falhas = [k for k, v in ok.items() if not v]
    return [("HB16 A SUBIDA PELO JOGO (fase 4): com as marcas do Mestre menos uma e a mão, uma cena de dureza 5 vencida dá o feito no evento da cena, e a habilidade sobe ao Mestre, "
             "as nove: a obra que remata (o Ajuste Fino; a Medida Certa, num evento da alquimia; o Traço Fiel, num do encanto), a cena do dia (a Mão de Reparo; o Ler a Peça, num evento da "
             "forja), a fala (o Olho de Avaliador; o Penhor cumprido; a Voz da Praça, um dado para dois) e o comando com dado (o Risco do Talho); e a marca das nove numa cena de dureza 5 "
             "vencida, do Iniciante ao Mestre, nunca 0",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; as cenas: {'; '.join(L)}; a marca da dureza 5 vencida (I·Ap·Ad·P·M): "
             + ' · '.join(f"{'·'.join(map(str, v))} ({', '.join(habilidade.nome(k) for k in F4_NOVE if tuple(nunca0[k]) == v)})" for v in sorted({tuple(x) for x in nunca0.values()})), not falhas)]


F4_NOVE = ('ajuste_fino', 'ler_peca', 'reparo', 'risco_talho', 'traco_fiel', 'medida_certa', 'avaliador', 'voz_praca', 'penhor')


# ---------- (Fase 4) HB17 a HB19: AS SEIS ASSINATURAS DE CAMPO, DE LUTA, DE CÓPIA E DE FÉ ----------
F4B_REF = '3bcbb65'         # o motor de antes dos ganchos destas seis (as nove de ofício e de fala já ligadas): a HB17 roda as mesmas saídas, descidas, lutas e viradas nele e no de agora
F4_SEIS = ('faro_trilha', 'passo_manso', 'picada', 'olho_luta', 'colher_jeito', 'benzimento')

_HB17_SCRIPT = r"""
import sys, os, json, random, tempfile, shutil, contextlib, io
os.chdir(sys.argv[1]); sys.path.insert(0, sys.argv[1]); saida = sys.argv[2]
d = tempfile.mkdtemp(prefix='m10_hb17_'); os.environ['MOTOR10_MUNDO'] = d
import estado, teste, luta, ato, caca, maldicao, habilidade, nivel, vila_teste
import masmorra as MS, provas_caca as PC, provas_masmorra as PMS
class Dado:
    def __init__(s, seed): s.r = random.Random(seed)
    def randbelow(s, n): return s.r.randrange(n)
out = []
def faz(nome, f):
    try:
        with contextlib.redirect_stdout(io.StringIO()): r = f()
        out.append([nome, r.get('texto') if isinstance(r, dict) else r])
    except SystemExit as e: out.append([nome, 'RECUSA: ' + str(e)])
def limpa():
    for x in os.listdir(d):
        q = os.path.join(d, x); shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
def evs(E):
    p = os.path.join(d, 'eventos.jsonl')
    return ([json.loads(l) for l in open(p, encoding='utf-8')] if os.path.exists(p) else []) + list(E['_novos'])
def fim(nome, E):
    out.append([nome + ': os eventos', [[e.get('tipo'), e.get('efeitos'), e.get('texto'), e.get('quem'), e.get('onde')] for e in evs(E)]])
    out.append([nome + ': o estado', {k: E[k] for k in estado.ARQS}])
    out.append([nome + ': os dados', E['turno']['dados']])
limpa(); teste.secrets = Dado(1717); luta.semente(1717)
E = PC.mundo(semente=2, habitat='floresta', perigo=3)
estado.aplica(E, 'mestre', [['lugar', 'mata', 'longe', 'poe', 4]], texto='o ermo longe')
R = {}
def sai(q, f):
    R['r'] = f(); return R['r']
faz('sair', lambda: sai(1, lambda: caca.sair(E, 'eu', 'mata', alvo='corça', blocos=3)))
faz('encerra', lambda: PC.encerra(E, 'eu', R.get('r')))
faz('coletar', lambda: sai(2, lambda: caca.coletar(E, 'eu', 'madeira:0', 'mata', blocos=2)))
faz('encerra a coleta', lambda: PC.encerra(E, 'eu', R.get('r')))
fim('o ermo', E)
limpa(); teste.secrets = Dado(1718); luta.semente(1718)
with PMS.dado_semente(1718):
    E = PMS.vila(8)
    faz('descer', lambda: MS.descer(E, 'eu', 'cripta', com=[], ordem=['eu'], luz='tocha', quem_luz='eu'))
    vz = MS._viz(E, MS.descida(E['gente']['eu'])['sala'])
    faz('escutar', lambda: MS.escutar(E, 'eu', vz[0]))
    faz('ir escondido', lambda: MS.ir(E, 'eu', vz[0], escondido=True))
    fim('a descida à mão', E)
limpa(); teste.secrets = Dado(1719); luta.semente(1719)
with PMS.dado_semente(1719):
    E = PMS.vila(3)
    faz('o robô desce', lambda: json.dumps(PMS.desce(E, 'eu', []), sort_keys=True))
    fim('a descida do robô', E)
limpa(); teste.secrets = Dado(1720); luta.semente(1720)
E = vila_teste.cria(semente=1); estado.grava(E)
arq_c, arq_l = os.path.join(d, 'cen.json'), os.path.join(d, 'luta.json')
json.dump(dict(inicio='perto', A=[dict(id='eu')], B=[dict(nome='o lobo grande', nivel=12, molde='comum'), dict(nome='o outro lobo', nivel=12, molde='comum')]), open(arq_c, 'w', encoding='utf-8'))
faz('luta nova', lambda: ato.luta_nova(E, arq_c, arq_l))
for i in range(80):
    if json.load(open(arq_l, encoding='utf-8'))['fim']: break
    faz(f'roda {i}', lambda: ato.luta_roda(E, arq_l, [])); estado.grava(E)
fim('a luta', E)
limpa(); teste.secrets = Dado(1721); luta.semente(1721)
E = vila_teste.cria(semente=1); estado.grava(E)
estado.aplica(E, 'mestre', [['pessoa', 'bento', 'habilidade', 'aprende', dict(chave='teima', origem='licao')], ['pessoa', 'eu', 'marca.vistas', 'poe', {'teima': 3}]], texto='a técnica vista')
faz('a chance da cópia', lambda: habilidade.copia_chance(E, 'eu', 'teima', 'bento'))
faz('a cópia', lambda: habilidade.copia(E, 'eu', 'teima', 'bento'))
fim('a cópia', E)
limpa(); teste.secrets = Dado(1722); luta.semente(1722)
E = vila_teste.cria(semente=1); estado.grava(E)
for q in ('eu', 'dalva'): estado.aplica(E, 'mestre', [['maldicao', q, 'poe', maldicao.registro(dict(nome='a Prova', cat=3, tipo='míngua', condicao=dict(tipo='cumprir')), 'feitiço')]], texto='a maldição')
for i in range(8): faz(f'espera {i}', lambda: json.dumps(ato.passa(E, 'eu', 1, 'esperar', texto='espera')))
fim('a virada', E)
limpa(); teste.secrets = Dado(1723); luta.semente(1723)
E = vila_teste.cria(semente=1); estado.grava(E)
for i in range(3):
    E['relogio']['dia'] += 1
    for q in ('eu', 'bento'): faz(f'o feito {i} de {q}', lambda: nivel.canone(E, q, 'reino', 'faz um feito'))
fim('a subida de nível', E)
json.dump(out, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, default=str, sort_keys=True)
shutil.rmtree(d, ignore_errors=True)
"""


def hb17(n):
    """HB17 NADA MUDA SEM ELAS (fase 4, as seis): quem não tem nenhuma das seis vê o motor de antes, dado por dado. As mesmas cenas, com o dado de semente fixa, no motor de antes
    dos ganchos destas seis (F4B_REF, tirado do git) e no de agora: a saída de caça e a de coleta (o rastro, a ida e a volta pela mata), a descida à mão (o escutar e o andar
    escondido) e a do robô, uma luta do cenário (sem a chave "emboscada"), a cópia sem o Colher o Jeito, a virada da maldição sem bênção e a subida de nível sem a segunda
    classe. Iguais: os textos, os eventos, os dados e o estado no fim"""
    aqui = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix='m10_hb17f_')
    nm = 'HB17 NADA MUDA SEM ELAS (fase 4, as seis)'
    try:
        raiz = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=aqui, capture_output=True, text=True).stdout.strip()
        arq = subprocess.run(['git', 'archive', F4B_REF, 'motor10'], cwd=raiz, capture_output=True) if raiz else None
        if not raiz or arq.returncode: return [(nm, f'sem o motor de antes no git ({F4B_REF}): não conferido', False)]
        subprocess.run(['tar', '-x', '-C', tmp], input=arq.stdout, check=True)
        script = os.path.join(tmp, 'hb17.py'); open(script, 'w', encoding='utf-8').write(_HB17_SCRIPT)
        res = {}
        for nome_, pasta in (('antes', os.path.join(tmp, 'motor10')), ('agora', aqui)):
            sai = os.path.join(tmp, f'{nome_}.json')
            r = subprocess.run([sys.executable, script, pasta, sai], capture_output=True, text=True, env=dict(os.environ, TMPDIR=tmp))
            if r.returncode: return [(nm, f'o motor {nome_} quebrou: {r.stderr[-300:]}', False)]
            res[nome_] = json.load(open(sai, encoding='utf-8'))
    finally: shutil.rmtree(tmp, ignore_errors=True)
    a, b = res['antes'], res['agora']
    dif = [x[0] for x, y in zip(a, b) if x != y] + (['(o número de passos)'] if len(a) != len(b) else [])
    passos = [x for x in b if not x[0].endswith((': os eventos', ': o estado', ': os dados'))]
    dados = sum(len(x[1]) for x in b if x[0].endswith(': os dados')); evs = sum(len(x[1]) for x in b if x[0].endswith(': os eventos'))
    recusas = sum(1 for x in passos if isinstance(x[1], str) and x[1].startswith('RECUSA'))
    return [(f"{nm}: quem não tem nenhuma das seis vê o motor de antes ({F4B_REF}), dado por dado: as mesmas cenas, com o dado de semente fixa, nos dois motores (a saída de caça e a de "
             f"coleta, a descida à mão e a do robô, uma luta do cenário, a cópia, a virada da maldição, a subida de nível): os textos, os eventos, os dados e o estado no fim",
             f"{len(passos)} passos ({recusas} recusas do mundo, iguais), {evs} eventos, {dados} dados: " + ('iguais, texto por texto e evento por evento' if not dif else f"DIFERENTES: {', '.join(dif[:8])}"), not dif)]


class _Dado:
    """(SÓ NO BANCO) o dado de semente fixa no lugar do secrets do teste: a mesma prova sai igual em toda rodada"""
    def __init__(s, seed): s.r = random.Random(seed)
    def randbelow(s, n): return s.r.randrange(n)


def _seis_mundo():
    """a vila de teste inteira (vila_teste: Maro e oito vizinhos), gravada na pasta de rascunho"""
    import vila_teste
    E = quieto(vila_teste.cria, semente=1); estado.grava(E); return E


def _da(E, pid, k, origem, grau=0, feitos=0, marcas=None, mao=None):
    """a habilidade de prova em qualquer pessoa, pela mão do Mestre (o grau e os feitos ao nascer; as marcas e a mão postas)"""
    fe = [dict(dia=1, como='a prova')] + [dict(dia=1, como='a prova', diante='Otelo')] * max(0, feitos - 1) if feitos else []
    ef = [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=origem, **({'grau': grau} if grau else {}), **({'feitos': fe} if fe else {}))]]
    ef += [['pessoa', pid, f'maestria.{c}', 'poe', v] for c, v in (mao or {}).items()]
    _mestre(E, ef, f'{habilidade.nome(k)} de prova')
    if marcas is not None and marcas != _marcas(E, k, pid): _mestre(E, [['pessoa', pid, f'hab.{k}', 'soma', marcas - _marcas(E, k, pid)]], 'as marcas de prova')


def _evs(E):
    """os eventos do mundo de prova: o que já foi gravado no arquivo e o que ainda não foi"""
    p = os.path.join(estado.pasta(), 'eventos.jsonl')
    return ([json.loads(l) for l in open(p, encoding='utf-8')] if os.path.exists(p) else []) + list(E['_novos'])


def _soma_hab(evs, pid, k, tipo=None):
    """as marcas que os eventos deram a esta habilidade (de um tipo de evento, se dito)"""
    return sum(x[4] for e in evs if tipo in (None, e['tipo']) for x in e['efeitos'] if isinstance(x, list) and len(x) == 5 and x[:4] == ['pessoa', pid, f'hab.{k}', 'soma'])


def _ermo(semente=2, longe=4, **kw):
    import provas_caca as PC
    E = quieto(PC.mundo, semente=semente, habitat='floresta', perigo=3, **kw)
    if longe: _mestre(E, [['lugar', 'mata', 'longe', 'poe', longe]], 'o ermo longe')
    return E


def _saida(E, pid='eu', com=(), alvo='corça', blocos=1, coleta=False):
    """uma saída ao ermo pelo caca.py de verdade, fechada sem lutar (provas_caca.encerra): (a linha da ida, o texto da volta)"""
    import caca, provas_caca as PC
    R = quieto(caca.coletar, E, pid, 'madeira:0', 'mata', blocos=blocos, com=list(com)) if coleta else quieto(caca.sair, E, pid, 'mata', alvo=alvo, blocos=blocos, com=list(com))
    ida = R['texto'].split('\n')[0]; R = PC.encerra(E, pid, R)
    return ida, (R or {}).get('texto', '')


def _luta_hab(E, usos=None, dureza=4, fim='A', mexe=None, aberta=False):
    """uma luta do personagem posta à mão (o luta_fecha a fecha, como a HB15 e o provas_classes): a dureza, o fim e os usos das habilidades postos; devolve os eventos dela.
    `aberta`: a luta está aberta no caderno do turno, como a do mundo (ato.luta_nova), e fecha por ele"""
    import ato, provas_classes as PCl
    S = luta.nova([estado.lutador(E, 'eu')], [PCl.gente('Ari')], quieto=True, inicio='perto')
    f = S['L'][0]; f['hab_usos'] = dict(usos or {})
    if isinstance(f.get('arma'), dict): S.setdefault('usadas', []).append(f['arma']['item'])
    S['fim'] = fim; S['dureza'] = {'A': dureza, 'B': dureza}
    if mexe: mexe(S, f)
    arq = os.path.join(estado.pasta(), 'lutas', 'prova_luta.json') if aberta else None
    if arq: E['turno']['lutas'].append(dict(arq=estado.arq_guarda(arq), fim=None))
    n0 = len(E['_novos']); quieto(ato.luta_fecha, E, S, arq)
    return E['_novos'][n0:]


@contextlib.contextmanager
def _cem_posto(passou=True):
    """(SÓ NO BANCO) o d100 rolado de verdade, com o resultado posto à mão: a cópia pega (ou não) sem depender da sorte"""
    real = teste.rola_cem
    def posto(*a, **k):
        r = real(*a, **k); r['passou'] = passou; return r
    teste.rola_cem = posto
    try: yield
    finally: teste.rola_cem = real


def hb18(n):
    """HB18 O GANCHO DE CADA UMA (fase 4, as seis): o efeito do catálogo onde o motor já roda a ação, e a marca de 6.2, uma por cena: o Faro de Trilha (+N no rastro e no
    sangue; a saída é a cena), o Passo Manso (+N no andar escondido e no escutar; a cena é o dia na masmorra; o oculto vai ao SÓ O MESTRE; a emboscada do Mestre é surpresa), a
    Picada (a blocos de mata custam b, na ida e na volta; sem comitiva abaixo do Perito; a trilha do Mestre fica no ermo), o Olho de Luta (a janela do estalo é a cena; a classe
    apagada dorme), o Colher o Jeito (a tentativa é a cena, no evento do treino) e o Benzimento (`benze`: +N na coragem e na Firmeza contra maldição por um dia; marca quando
    serve: a coragem testada na luta e a virada). O gravador aceita as marcas nas cenas novas e a HB6 segue; e o tributo da segunda classe (itens 3 e 4)"""
    import caca, manha, masmorra as MS, maldicao, ato, nivel, pessoas, provas_masmorra as PMS, provas_caca as PC, provas_classes as PCl
    import tabelas_classes as TC, tabelas_mundo as M
    ok = {}; L = []; dado0 = teste.secrets
    try:
        # o FARO DE TRILHA: o +N do grau no rastro; a saída com ele rola o mesmo dado, com o +N, e marca uma vez (no evento da saída)
        E = _ermo(); p = E['gente']['eu']; vals = []
        for g in range(6):
            p['habilidades'] = {'faro_trilha': dict(grau=g, marcas=0, origem='classe:monteiro', classe=True)}       # (SÓ NO BANCO: o registro na ficha, para ler o número)
            vals.append(caca.faro(p))
        p['habilidades'] = {}; ok['faro_numeros'] = tuple(vals) == tuple(H.HABILIDADES['faro_trilha']['g']['mais']) and caca.faro(p) == 0
        rs = []
        for tem in (False, True):
            E = _ermo(); teste.secrets = _Dado(1801)
            if tem: _da(E, 'eu', 'faro_trilha', 'classe:monteiro')
            _saida(E, blocos=3); ev = _evs(E)
            rs.append(([x for x in E['turno']['dados'] if str(x.get('o_que', '')).startswith('rastrear')], _soma_hab(ev, 'eu', 'faro_trilha'), _soma_hab(ev, 'eu', 'faro_trilha', 'cacar'), estado.valida(E)))
        (d0, _, _, v0), (d1, m1, mc1, v1) = rs
        ok['faro_dado'] = bool(d0) and [x['dados'] for x in d0[:1]] == [x['dados'] for x in d1[:1]] and d1[0]['total'] - d0[0]['total'] == 1
        ok['faro_marca'] = 1 <= m1 <= H.MARCA_MAX and m1 == mc1 and not v0 and not v1
        L.append(f"o Faro de Trilha: +{'·+'.join(map(str, vals))} no rastro; a saída de prova marca {m1} (num evento da caça)")
        # o PASSO MANSO: o +N no andar escondido e no escutar (só nestes); a marca do escutar é do SÓ O MESTRE, e a cena é o dia na masmorra (a 3ª escuta: +1)
        p = E['gente']['eu']; vals = []
        for g in range(6):
            p['habilidades'] = {'passo_manso': dict(grau=g, marcas=0, origem='classe:esgueiro', classe=True)}
            vals.append((manha._passo(p, 'escondido'), manha._passo(p, 'escutar'), manha._passo(p, 'gazua')))
        p['habilidades'] = {}
        ok['passo_numeros'] = [v[0] for v in vals] == list(H.HABILIDADES['passo_manso']['g']['mais']) and all(v[0] == v[1] and v[2] == 0 for v in vals)
        with PMS.pasta(), PMS.dado_semente(1802):
            E = PMS.vila(3); _da(E, 'eu', 'passo_manso', 'classe:esgueiro')
            quieto(MS.descer, E, 'eu', 'cripta', com=[], ordem=['eu'], luz='tocha', quem_luz='eu'); vz = MS._viz(E, MS.descida(E['gente']['eu'])['sala'])
            for _ in range(3): quieto(MS.escutar, E, 'eu', vz[0])
            ev = _evs(E); m = _soma_hab(ev, 'eu', 'passo_manso', 'masmorra'); c = (E['gente']['eu'].get('marca') or {}).get('passo_cena') or {}
            notas = [x for x in E['turno']['notas'] if x.startswith('(só o Mestre)') and 'Passo Manso' in x]
            ok['passo_cena'] = m == c.get('dadas') and c.get('usos') == 3 and m == habilidade.marca_cena(c.get('dureza', 0), 3, False, 'passo_manso', 0) and bool(notas) and not estado.valida(E)
        L.append(f"o Passo Manso: +{'·+'.join(str(v[0]) for v in vals)} no escondido e no escutar; três escutas no mesmo dia da cripta marcam {m} (uma cena; ao SÓ O MESTRE)")
        # a emboscada: com o Passo Manso no Mestre, o outro lado é surpreendido (e a luta conta um uso); abaixo dele, a surpresa do cenário; o id de fora, recusado antes do dado
        C = dict(A=[dict(id='eu')], B=[dict(nome='o bandido')], surpresa=None, emboscada='eu')
        E = _seis_mundo(); g3 = habilidade.emboscada(E, C)
        _da(E, 'eu', 'passo_manso', 'classe:torto:sete_dias_masmorra', grau=4, feitos=1); g4 = habilidade.emboscada(E, C)
        rec = PM_recusa(lambda: habilidade.emboscada(E, dict(C, emboscada='zeca')))
        ok['emboscada'] = g3 == (None, None) and g4 == ('eu', 'B') and bool(rec) and habilidade.emboscada(E, dict(A=C['A'], B=C['B'], surpresa='A')) == (None, 'A')
        # a PICADA: a ida e a volta pela conta do grau (a blocos de mata custam b); a comitiva só do Perito em diante; a marca no fim da saída; a trilha do Mestre fica, e serve a outro
        custos = [caca._mata(tuple(H.num('picada', 'mata', g)), 0, 4) + caca._mata(tuple(H.num('picada', 'mata', g)), 4, 4) for g in range(6)]
        E = _ermo(); _da(E, 'eu', 'picada', 'licao'); ida, volta = _saida(E)
        ev = _evs(E); mp = _soma_hab(ev, 'eu', 'picada', 'cacar')
        E2 = _ermo(); PC.cacador(E2, 'ana', nome='Ana'); _da(E2, 'eu', 'picada', 'licao'); ida2, _ = _saida(E2, com=['ana'])
        E3 = _ermo(); _da(E3, 'eu', 'picada', 'classe:chamador_ermo', grau=4, feitos=1, mao={'caça': 4}); _saida(E3); tr = E3['lugares']['mata'].get('trilha')
        E4 = _ermo(); _mestre(E4, [['lugar', 'mata', 'trilha', 'poe', dict(por='otelo', dia=1)]], 'a trilha de outro'); ida4, _ = _saida(E4)
        ok['picada'] = (custos == [6, 6, 6, 6, 6, 4] and '3 blocos de ida' in ida and 'a Picada: 4 blocos de mata custam 3' in ida and mp > 0 and '4 blocos de ida' in ida2
                        and isinstance(tr, dict) and tr.get('por') == 'eu' and '3 blocos de ida' in ida4 and 'a trilha do ermo' in ida4
                        and not any(estado.valida(x) for x in (E, E2, E3, E4)))
        L.append(f"a Picada: ida e volta de 4 e 4 custam {'·'.join(map(str, custos))} (I a GM); a saída de prova marca {mp}; a trilha do Mestre fica e serve a quem vem depois")
        # o OLHO DE LUTA: a janela do estalo é a cena (a marca no evento da luta); a classe apagada dorme (sem marca e sem o +N do estalo)
        E = _seis_mundo(); _mestre(E, [['pessoa', 'eu', 'classe', 'toma', dict(chave='eco_ferida', via='gera')]]); _da(E, 'eu', 'olho_luta', 'classe:eco_ferida')
        m_ol = _soma_hab(_luta_hab(E), 'eu', 'olho_luta', 'luta'); m_ol1 = _soma_hab(_luta_hab(E, dureza=1), 'eu', 'olho_luta')
        _mestre(E, [['pessoa', 'eu', 'classe', 'apaga', dict(dia=E['relogio']['dia'], motivo='a prova')]]); m_ol2 = _soma_hab(_luta_hab(E), 'eu', 'olho_luta')
        ok['olho'] = m_ol == habilidade.marca_cena(4, 1, True, 'olho_luta', 0) > 0 and m_ol1 == 0 and m_ol2 == 0 and habilidade.acordada(E['gente']['eu'], 'olho_luta') is None
        L.append(f"o Olho de Luta: a janela de uma luta de dureza 4 marca {m_ol} (dureza 1: {m_ol1}; a classe apagada: {m_ol2})")
        # o COLHER O JEITO: +5% por grau na chance; a tentativa marca, no evento do treino (pegue ou não)
        E = _seis_mundo(); _mestre(E, [['pessoa', 'bento', 'habilidade', 'aprende', dict(chave='teima', origem='licao')], ['pessoa', 'eu', 'marca.vistas', 'poe', {'teima': 3}]])
        c0 = habilidade.chance_copia(E['gente']['eu'], 'teima'); _da(E, 'eu', 'colher_jeito', 'mestre'); c1 = habilidade.chance_copia(E['gente']['eu'], 'teima')
        n0 = len(_evs(E))
        with _cem_posto(False): t = quieto(habilidade.copia, E, 'eu', 'teima', 'bento')
        ev = _evs(E)[n0:]; mcj = _soma_hab(ev, 'eu', 'colher_jeito', 'treinar')
        ok['colher'] = round(c1 - c0, 6) == H.num('colher_jeito', 'chance', 0) and mcj == habilidade.marca_cena(H.dureza(1 - c1), 1, False, 'colher_jeito', 0) > 0 \
            and _soma_hab(ev, 'eu', 'colher_jeito', 'habilidade') == 0 and 'Colher o Jeito marca' in t and not estado.valida(E)
        L.append(f"o Colher o Jeito: a chance {round(100 * c0)}% → {round(100 * c1)}%; a tentativa marca {mcj} (num evento do treino)")
        # o BENZIMENTO: as recusas, o +N na Firmeza e na coragem (a ficha da luta e o grupo do novo, até +8), um dia só; quem benzeu marca quando serve (a luta e a virada)
        E = _seis_mundo(); sem = PM_recusa(lambda: habilidade.benze(E, 'bento', ['eu']))
        _da(E, 'bento', 'benzimento', 'classe:benzedor'); f0 = estado.firmeza(E, 'eu')
        dois = PM_recusa(lambda: habilidade.benze(E, 'bento', ['eu', 'dalva'])); quieto(habilidade.benze, E, 'bento', ['eu'])
        de_novo = PM_recusa(lambda: habilidade.benze(E, 'bento', ['dalva'])); f1 = estado.firmeza(E, 'eu')
        F = pessoas.ficha(estado.lutador(E, 'eu')); S = luta.nova([estado.lutador(E, 'eu')], [PCl.gente('Ari')], quieto=True, inicio='perto')
        cor = luta._fixo(S, S['L'][0], 'coragem')
        ev_l = _luta_hab(E, fim='B', mexe=lambda S_, f_: f_.update(testou=['ferido_grave']))
        m_bz = _soma_hab(ev_l, 'bento', 'benzimento', 'luta'); quem_l = next((e.get('quem') for e in ev_l if e['tipo'] == 'luta'), [])
        quieto(ato.passa, E, 'eu', M.BLOCOS_DIA, 'esperar', texto='espera'); f2 = estado.firmeza(E, 'eu')
        ok['benze'] = (bool(sem) and bool(dois) and bool(de_novo) and f1 - f0 == 1 and F.get('benzimento') == 1 and cor == 1 and f2 == f0
                       and m_bz == habilidade.marca_cena(4, 1, False, 'benzimento', 0) and 'bento' in quem_l and not estado.valida(E))
        E = _seis_mundo(); _da(E, 'bento', 'benzimento', 'classe:benzedor')
        _mestre(E, [['maldicao', 'eu', 'poe', maldicao.registro(dict(nome='a Prova', cat=2, tipo='míngua', condicao=dict(tipo='cumprir')), 'feitiço')]])
        quieto(habilidade.benze, E, 'bento', ['eu']); dz = H.dureza(maldicao.chance(E, 'eu', maldicao.minhas(E['gente']['eu'])[0]))
        for _ in range(M.BLOCOS_DIA): quieto(ato.passa, E, 'eu', 1, 'esperar', texto='espera')
        ev = _evs(E); m_vir = _soma_hab(ev, 'bento', 'benzimento', 'virada')
        nv = [x for x in E['turno']['notas'] if x.startswith('(só o Mestre) Bento') and 'Benzimento' in x]
        ok['benze_virada'] = m_vir == habilidade.marca_cena(dz, 1, False, 'benzimento', 0) > 0 and bool(nv) and not estado.valida(E)
        L.append(f"o Benzimento: Firmeza {f0:g} → {f1:g} (no dia seguinte, {f2:g}); a coragem +{cor}; a luta em que quem foi benzido testou a coragem marca {m_bz} a quem benzeu; a virada, {m_vir}")
        # o GRAVADOR: a marca e o feito nas cenas novas, e (o conserto da fase 4) cada tipo novo só com a assinatura dele (estado.HAB_DO_TIPO: a Riposta no "treinar", a marca
        # do Faro na "virada", recusadas); a HB6 segue (o feito no "habilidade" e a marca na "compra", recusados)
        E = _seis_mundo()
        for k_ in sorted({x for ks in estado.HAB_DO_TIPO.values() for x in ks} | {'riposta'}): _da(E, 'eu', k_, 'classe:monteiro')
        soma = lambda t_, k_: PM_recusa(lambda: estado.aplica(E, t_, [['pessoa', 'eu', f'hab.{k_}', 'soma', 1]], texto='a prova'))
        fe = lambda t_, k_: PM_recusa(lambda: estado.aplica(E, t_, [['pessoa', 'eu', f'hab.{k_}', 'feito', dict(dia=1, como='a prova')]], texto='a prova'))
        certa = [(t_, k_) for t_, ks in estado.HAB_DO_TIPO.items() for k_ in ks if not soma(t_, k_)]
        alheia = [t_ for t_ in estado.HAB_DO_TIPO if 'não entra em evento' in (soma(t_, 'riposta') or '')]
        ok['gravador'] = (len(certa) == sum(len(ks) for ks in estado.HAB_DO_TIPO.values()) and len(alheia) == len(estado.HAB_DO_TIPO) and bool(fe('habilidade', 'faro_trilha'))
                          and bool(PM_recusa(lambda: estado.aplica(E, 'compra', [['pessoa', 'eu', 'hab.faro_trilha', 'soma', 1]], texto='x')))
                          and not fe('virada', 'benzimento') and bool(fe('virada', 'faro_trilha')) and bool(soma('treinar', 'faro_trilha'))
                          and bool(PM_recusa(lambda: estado.aplica(E, 'virada', [['pessoa', 'eu', 'hab.riposta', 'usada', 1]], texto='x'))) and not estado.valida(E))
        # o TRIBUTO, o item 3: a marca da cena vai às assinaturas de uma classe só, a mais usada (no empate, a primeira); uma classe só, ou a outra apagada, nada muda
        E = _seis_mundo()
        _mestre(E, [['pessoa', 'eu', 'classe', 'toma', dict(chave='chamador_ermo', via='gera')], ['pessoa', 'eu', 'classe', 'degrau', 1], ['pessoa', 'eu', 'classe', 'degrau', 2]])
        _mestre(E, [['pessoa', 'eu', 'classe2', 'toma', dict(chave='eco_ferida', via='gera')]])
        for k, c in (('chamar_fera', 'chamador_ermo'), ('olho_luta', 'eco_ferida'), ('teima', 'eco_ferida')): _da(E, 'eu', k, f'classe:{c}')
        tf = lambda u: sorted(habilidade.tributo_fora(E['gente']['eu'], u))
        t3 = [tf({'chamar_fera': 1, 'olho_luta': 1}), tf({'chamar_fera': 1, 'teima': 2, 'olho_luta': 1}), tf({'chamar_fera': 3, 'teima': 1}), tf({'teima': 2}), tf({'chamar_fera': 2, 'roda': 5})]
        hb_l = sorted({x[2] for e in _luta_hab(E, {'chamar_fera': 1, 'teima': 2}) for x in e['efeitos'] if isinstance(x, list) and len(x) == 5 and x[:2] == ['pessoa', 'eu']
                       and str(x[2]).startswith('hab.') and x[3] == 'soma'})
        ok['tributo_3'] = t3 == [['olho_luta'], ['chamar_fera'], ['teima'], [], []] and hb_l == ['hab.olho_luta', 'hab.teima']
        # o TRIBUTO, o item 4: metade dos pontos de subida, desde que a segunda entra, vai ao atributo dela (o Sanhudo: a Força), primeiro e sozinho
        E = _seis_mundo()
        _mestre(E, [['pessoa', 'bento', 'classe', 'toma', dict(chave='malheiro', via='gera', voto=None)], ['pessoa', 'bento', 'classe', 'degrau', 1], ['pessoa', 'bento', 'classe', 'degrau', 2]])
        sem2 = nivel.tributo_atributo(E['gente']['bento'])
        _mestre(E, [['pessoa', 'bento', 'classe2', 'toma', dict(chave='sanhudo', via='gera', voto='nao_recua')]])
        b = E['gente']['bento']; nv0 = b['nivel']; fs = []
        for _ in range(15):                                 # (SÓ NO BANCO: o dia anda à mão, um feito do cânone por dia, até dois níveis)
            if len(fs) >= 2: break
            E['relogio']['dia'] += 1; quieto(nivel.canone, E, 'bento', 'reino', 'faz um feito'); b = E['gente']['bento']
            while b['nivel'] - nv0 > len(fs): fs.append((nivel.postos(b).get('Força', 0), (b.get('marca') or {}).get('tributo_pontos'), sum(nivel.postos(b).values())))
        ok['tributo_4'] = (sem2 is None and nivel.tributo_atributo(b) == 'Força' and len(fs) == 2 and fs[1][1] == fs[1][2] and fs[1][0] >= fs[1][1] // 2 >= 1
                           and not estado.valida(E))
        L.append(f"o tributo: a classe menos usada não marca ({t3[1]} fora quando a outra usou 3 contra 1); o Sanhudo leva a Força: depois de dois níveis, "
                 f"{fs[-1][0] if fs else 0} dos {fs[-1][2] if fs else 0} pontos nela")
    finally: teste.secrets = dado0
    falhas = [k for k, v in ok.items() if not v]
    return [("HB18 O GANCHO DE CADA UMA (fase 4, as seis): o número do catálogo em cada grau onde a ação já roda (o rastro, o escondido e o escutar, a ida e a volta pela mata, a chance "
             "da cópia, a Firmeza e a coragem de quem foi benzido), a marca de 6.2 uma por cena e no evento da cena (a saída, o dia na masmorra, a janela do estalo, a tentativa, a luta e a virada), "
             "a emboscada do Mestre, o `benze` e as recusas dele, o gravador nas cenas novas (a HB6 segue) e o tributo da segunda classe (itens 3 e 4)",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; {'; '.join(L)}", not falhas)]


def hb19(n):
    """HB19 A SUBIDA PELO JOGO (fase 4, as seis): o grau que a Plena das classes delas pede (o Perito do Esgueiro e do Benzedor, Comuns; o Mestre do Monteiro, do Chamador do Ermo e
    do Eco de Ferida) sai do jogo: com as marcas do grau menos uma e a mão, uma cena com a habilidade dá a marca que falta (e, para o Mestre, a cena de dureza 5 vencida dá o feito,
    no evento da cena), e ela sobe. Cada uma pelo caminho dela: o rastro (o Faro de Trilha), a escuta (o Passo Manso), a saída que venceu uma luta dura (a Picada), a luta (o Olho
    de Luta), a tentativa que pega com pouca chance (o Colher o Jeito) e a virada (o Benzimento)"""
    import caca, masmorra as MS, maldicao, ato, provas_masmorra as PMS
    import tabelas_classes as TC, tabelas_mundo as M
    ok = {}; L = []; dado0 = teste.secrets

    def limiar(E, pid, k, origem, g, mao):
        _da(E, pid, k, origem, grau=g - 1, mao=mao); _mestre(E, [['pessoa', pid, f'hab.{k}', 'soma', habilidade.pede_marcas(E['gente'][pid], k, g) - 1 - _marcas(E, k, pid)]], 'as marcas')
    pede = {k: min(TC.PLENA['grau'], TC.teto_assin(c, k)) for k, c in (('passo_manso', 'esgueiro'), ('benzimento', 'benzedor'), ('faro_trilha', 'monteiro'), ('picada', 'monteiro'),
                                                                        ('olho_luta', 'eco_ferida'), ('colher_jeito', 'eco_ferida'))}
    try:
        teste.secrets = _Dado(1901)                         # o dado de semente fixa: a meta sai igual em toda rodada
        # o Faro de Trilha: o rastro de um bicho arisco que rareou (o basilisco, quase sumido), por quem tem pouca Percepção: dureza 5; o dado posto passa
        at = dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=10, Afinidade=40)
        E = _ermo(fauna={'basilisco': 100}, atributos=at); _mestre(E, [['lugar', 'mata', 'bichos.basilisco', 'poe', 1]], 'quase sumido')
        limiar(E, 'eu', 'faro_trilha', 'classe:monteiro', pede['faro_trilha'], {'caça': 4})
        with PMS.dado_posto([0]): ida, volta = _saida(E, alvo='basilisco')
        r = _hab(E, 'faro_trilha'); ok['faro_trilha'] = r.get('grau') == pede['faro_trilha'] and len(r.get('feitos') or []) == 1 and not estado.valida(E)
        # o Passo Manso: a escuta na cripta dá a marca que falta (ao SÓ O MESTRE)
        with PMS.pasta(), PMS.dado_semente(1901):
            E = PMS.vila(3); limiar(E, 'eu', 'passo_manso', 'classe:esgueiro', pede['passo_manso'], {'manha': 2})
            quieto(MS.descer, E, 'eu', 'cripta', com=[], ordem=['eu'], luz='tocha', quem_luz='eu'); quieto(MS.escutar, E, 'eu', MS._viz(E, MS.descida(E['gente']['eu'])['sala'])[0])
            ok['passo_manso'] = _hab(E, 'passo_manso').get('grau') == pede['passo_manso'] and any('SOBE' in x for x in E['turno']['notas']) and not estado.valida(E)
        # a Picada: a saída em que quem comanda venceu uma luta de dureza 5 (s.dura, posta à mão como a luta acabada a põe) fecha com o feito
        E = _ermo(); limiar(E, 'eu', 'picada', 'classe:monteiro', pede['picada'], {'caça': 4})
        with PMS.dado_posto([0]): R = quieto(caca.sair, E, 'eu', 'mata', alvo='corça', blocos=1)     # o rastro passa: a saída para no encontro (sem rastro, ela volta sozinha)
        s = caca.saida(E['gente']['eu'])
        if s: E['gente']['eu']['marca']['caca'] = dict(s, dura=H.FEITO_DUREZA)      # (SÓ NO BANCO: o que o caca.acerta põe depois da luta vencida)
        import provas_caca as PC
        PC.encerra(E, 'eu', R); r = _hab(E, 'picada')
        ok['picada'] = r.get('grau') == pede['picada'] and len(r.get('feitos') or []) == 1 and not estado.valida(E)
        # o Olho de Luta: a luta de dureza 5 vencida, com a arma, de pé
        E = _seis_mundo(); _mestre(E, [['pessoa', 'eu', 'classe', 'toma', dict(chave='eco_ferida', via='gera')]])
        limiar(E, 'eu', 'olho_luta', 'classe:eco_ferida', pede['olho_luta'], {'espada': 4, 'martelo': 4, 'machado': 4, 'lança': 4})
        _luta_hab(E, dureza=H.FEITO_DUREZA, aberta=True); r = _hab(E, 'olho_luta')       # a luta aberta no caderno, como a do mundo: a subida no fim dela entra
        ok['olho_luta'] = r.get('grau') == pede['olho_luta'] and len(r.get('feitos') or []) == 1 and not estado.luta_aberta(E) and not estado.valida(E)
        # o Colher o Jeito: pegar com 20% ou menos (a técnica de um caminho em que a mão é nada: o Estancar, da cura, forte) é a cena de dureza 5; a mão de Treinado na arma
        E = _seis_mundo(); _mestre(E, [['pessoa', 'bento', 'habilidade', 'aprende', dict(chave='estanca', origem='mestre')], ['pessoa', 'eu', 'marca.vistas', 'poe', {'estanca': 3}]])
        limiar(E, 'eu', 'colher_jeito', 'mestre', pede['colher_jeito'], {'espada': 4})
        ch = habilidade.chance_copia(E['gente']['eu'], 'estanca')
        with _cem_posto(True): quieto(habilidade.copia, E, 'eu', 'estanca', 'bento')
        r = _hab(E, 'colher_jeito')
        ok['colher_jeito'] = (H.dureza(1 - ch) >= H.FEITO_DUREZA and r.get('grau') == pede['colher_jeito'] and len(r.get('feitos') or []) == 1 and 'estanca' in E['gente']['eu']['habilidades']
                              and not estado.valida(E))
        # o Benzimento: a virada da maldição de quem foi benzido dá a marca que falta (ao SÓ O MESTRE)
        E = _seis_mundo(); limiar(E, 'bento', 'benzimento', 'classe:benzedor', pede['benzimento'], {'fé': 2})
        _mestre(E, [['maldicao', 'eu', 'poe', maldicao.registro(dict(nome='a Prova', cat=2, tipo='míngua', condicao=dict(tipo='cumprir')), 'feitiço')]])
        quieto(habilidade.benze, E, 'bento', ['eu'])
        for _ in range(M.BLOCOS_DIA): quieto(ato.passa, E, 'eu', 1, 'esperar', texto='espera')
        ok['benzimento'] = _hab(E, 'benzimento', 'bento').get('grau') == pede['benzimento'] and not estado.valida(E)
    finally: teste.secrets = dado0
    falhas = [k for k, v in ok.items() if not v]
    return [("HB19 A SUBIDA PELO JOGO (fase 4, as seis): com as marcas do grau que a Plena pede menos uma e a mão, uma cena com a habilidade a faz subir (o Mestre pede a cena de dureza "
             "5 vencida, que dá o feito no evento dela): o rastro difícil, a escuta, a saída da luta dura, a luta (aberta no caderno do turno, como a do mundo: a subida no fim dela entra), a cópia de pouca chance e a virada",
             f"{sum(ok.values())} de {len(ok)} sobem" + (f" (falham: {', '.join(falhas)})" if falhas else '') + "; o grau que a Plena pede: "
             + ', '.join(f"{habilidade.nome(k)} {H.GRAUS[g]}" for k, g in pede.items()), not falhas)]


# ---------- (Fase 4) HB20 a HB23: AS QUINZE, GRAU A GRAU (a régua, a marca pelo jogo, os freios e o B0) ----------
F4_QUINZE = F4_NOVE + F4_SEIS
TORTO = 'classe:torto:vinte_golpes'     # (SÓ NO BANCO) a origem de uma classe torta, de teto 5 para qualquer habilidade: o registro de prova em qualquer grau, pela mão do Mestre


def _no_grau(E, pid, k, g, marcas=None):
    """(SÓ NO BANCO) a habilidade no grau g, pela mão do Mestre: esquece a de antes (se há) e aprende no grau, pela origem de uma classe torta (o teto 5 para qualquer uma), com
    os feitos que o grau pede (g − 3); com `marcas`, as marcas postas. g None: ninguém a aprende (a pessoa sem ela)"""
    if g is None:
        if _OUTRO['on'] is not None: _darci(E, pid, _OUTRO['on'])
        return
    if k in (E['gente'][pid].get('habilidades') or {}): _mestre(E, [['pessoa', pid, 'habilidade', 'esquece', k]], 'a prova esquece')
    _da(E, pid, k, TORTO, grau=g, feitos=max(0, g - 3), marcas=marcas)


@contextlib.contextmanager
def _rolas(margens=()):
    """(SÓ NO BANCO) guarda o r de cada teste.rola da cena; os primeiros com o total posto à mão (contra + margem, como o dado_posto), os outros como rolarem"""
    real = teste.rola; fila = list(margens); vistos = []

    def r_(E, o_que, atributo, contra, mais=0, quem=None, oculto=False, dom=0, **kw):
        r = real(E, o_que, atributo, contra, mais=mais, quem=quem, oculto=oculto, dom=dom, **kw)
        if fila:
            m = fila.pop(0); r['total'] = contra + m; r['passou'] = m >= 0
            if dom: r['fez'] = r['total'] >= contra and r['total'] - dom < contra
        vistos.append(r); return r
    teste.rola = r_
    try: yield vistos
    finally: teste.rola = real


def _hab_efs(evs, pid, k):
    """as marcas que os eventos deram a esta habilidade, uma por efeito: [(o tipo do evento, as marcas)]"""
    return [(e['tipo'], x[4]) for e in evs for x in e['efeitos'] if isinstance(x, list) and len(x) == 5 and x[:4] == ['pessoa', pid, f'hab.{k}', 'soma']]


def _fecha(E, pid, k, n0, esp, tipo, **mais):
    """o fim de uma cena de prova: os eventos dela, as marcas que deu à habilidade (e em que tipo de evento), o que a regra 6.2 espera"""
    ev = _evs(E)[n0:]; efs = _hab_efs(ev, pid, k)
    return dict(mais, E=E, pid=pid, k=k, ev=ev, m=sum(x[1] for x in efs), n=len(efs), tipos=sorted({x[0] for x in efs}), esp=esp, tipo=tipo, inteiro=not estado.valida(E))


def _mc(d, usos, venceu, k, g): return habilidade.marca_cena(d, usos, venceu, k, g) if g is not None else 0


# as cenas: cada uma pelo caminho de verdade (o comando ou a ação de sempre), num mundo de prova; g é o grau (None: quem não a tem)
def _c_ajuste(g, marcas=None, cat=3):
    """o AJUSTE FINO: um ajuste de uma peça Épica dele (a cena: o ajuste, no evento do ajuste; a dureza, pela chance de não acertar)"""
    import oficio, provas_oficio as PO, provas_magia as PMg
    E = PO.ferord(prata=300); pc = _peca(E, cat, 'Martelo de prova', 'eu', familia='martelo'); _no_grau(E, 'eu', 'ajuste_fino', g, marcas)
    n0 = len(_evs(E))
    with _rolas([0]) as rs: R = PMg.termina(E, 'eu', quieto(oficio.ajustar, E, 'eu', pc))
    return _fecha(E, 'eu', 'ajuste_fino', n0, _mc(H.dureza(habilidade.errar_de(rs[-1])), 1, R.get('fim') == 'acertou', 'ajuste_fino', g), 'ajustar', txt=R.get('texto', ''), r=rs[-1])


def _c_reparo(g, marcas=None, vezes=1):
    """a MÃO DE REPARO: o conserto de uma peça dele na bancada, `vezes` no mesmo dia (a cena: o conserto do dia; a dureza, a da obra que ele serve; os usos, os blocos)"""
    import oficio, provas_oficio as PO
    import tabelas_oficio as O
    E = PO.ferord(prata=300); p = E['gente']['eu']
    cat = max(c for c in range(len(O.MAO_DA_OBRA)) if O.MAO_DA_OBRA[c] is not None and oficio.mao(p, 'forja') >= O.MAO_DA_OBRA[c])
    pc = _peca(E, cat, 'Martelo de prova', 'eu', familia='martelo'); _no_grau(E, 'eu', 'reparo', g, marcas)
    ch = oficio._materia_conserto(E['itens']['itens'][pc]); estado.aplica(E, 'gera', [['pessoa', 'eu', 'carga.' + ch, 'soma', 30]], onde='vila', texto='a matéria do conserto')
    d = H.dureza(oficio._errar_conserto(E, 'eu', cat, 'forja', 'vila')); n0 = len(_evs(E)); n = 0; L = []
    for _ in range(vezes):
        _mestre(E, [['item', pc, 'dur', 'soma', -3]], 'o martelo gasto'); _descansa(E)
        R = quieto(oficio.consertar, E, 'eu', pc); n += R['feitos']; L.append(R['texto'])
    return _fecha(E, 'eu', 'reparo', n0, _mc(d, n, False, 'reparo', g), 'consertar', txt='\n'.join(L), d=d, usos=n, cat=cat)


def _c_ler(g, marcas=None, cats=(3,), rele=False):
    """o LER A PEÇA: lê as peças de Otelo, que ele nunca leu (a cena: a janela do dia, num evento da forja; a dureza pela categoria; cada peça nova, um uso); `rele`: lê a primeira de novo"""
    import provas_oficio as PO
    E = PO.ferord(prata=300); _nasce(E, 'otelo', 'Otelo')
    ids = [_peca(E, c, f'Espada de Otelo {i + 1}', 'otelo', efeitos=[{'chave': 'derruba'}]) for i, c in enumerate(cats)]
    _no_grau(E, 'eu', 'ler_peca', g, marcas); n0 = len(_evs(E))
    L = [quieto(habilidade.le, E, 'eu', i) for i in ids + (ids[:1] if rele else [])]
    return _fecha(E, 'eu', 'ler_peca', n0, _mc(min(H.FEITO_DUREZA, max(cats) + 1), len(ids), True, 'ler_peca', g), 'forjar', txt='\n'.join(L), ids=ids)


def _c_talho(g, marcas=None):
    """o RISCO DO TALHO: o estudo de uma peça Única de Otelo (a cena: o estudo; a dureza, pela chance de não passar; o dado posto passa)"""
    import provas_oficio as PO
    E = PO.ferord(prata=300); _nasce(E, 'otelo', 'Otelo')
    iid = _peca(E, 4, 'Espada de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}, {'chave': 'gume'}]); _no_grau(E, 'eu', 'risco_talho', g, marcas)
    ch = habilidade._talho_confere(E, 'eu', iid, 'derruba')[5]; _descansa(E); n0 = len(_evs(E))
    with _rolas([0]): t = quieto(habilidade.talho, E, 'eu', iid, 'derruba')
    return _fecha(E, 'eu', 'risco_talho', n0, _mc(H.dureza(1 - ch), 1, True, 'risco_talho', g), 'forjar', txt=t, ch=ch)


def _c_traco(g, marcas=None, margem=-1, dom=0):
    """o TRAÇO FIEL: a gravação do Prender numa lâmina dele (a cena: a gravação; a dureza, pela chance de não gravar inteiro, com ele); o dado posto erra por `margem`.
    (O conserto da fase 4) `dom`: o dom escondido no encanto, posto pela mão do Mestre (a dureza é a da conta à mesa, sem ele; `visto`: ele se mostrou)"""
    import talento
    import encanto, oficio, provas_magia as PMg
    E = PMg.vila(1, runas=2); PMg.gente(E, 'ans', 'Anselmo', tradicao='arcano', maestria={'arcano': 4, 'encanto': 2}, feiticos=['prender'])
    s0 = E['itens']['seq']; mat = encanto.essencia(1)
    _mestre(E, [['pessoa', 'eu', 'maestria.forja', 'poe', 4], ['pessoa', 'eu', 'maestria.encanto', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in mat.items()]
            + [['item', 'nasce', item('arma', 1, 'Lâmina de prova', familia='espada', dono='eu', feito_por='eu')]], 'a mesa de prova')
    a = f'i{s0 + 1:04d}'; _no_grau(E, 'eu', 'traco_fiel', g, marcas); fiel = H.num('traco_fiel', 'erra', g) if g is not None else 0
    if dom: _mestre(E, [['pessoa', 'eu', 'dom', 'poe', {'encanto': dom}]], 'o dom escondido de prova')
    n0 = len(_evs(E))
    with _rolas([margem]) as rs: R = PMg.termina(E, 'eu', quieto(encanto.gravar, E, 'eu', a, 'prender', com='ans'))
    r = rs[-1]; p_in = oficio.chance_de(r['contra'] - r['bonus'] - r['pena'] - r['mais'] - fiel)      # (o conserto da fase 4) sem o dom escondido: a conta à mesa
    return _fecha(E, 'eu', 'traco_fiel', n0, _mc(H.dureza(1 - p_in), 1, margem >= -fiel, 'traco_fiel', g), 'encantar', txt=R.get('texto', ''),
                  graus=[e['grau'] for e in E['itens']['itens'][a].get('encantos') or []], visto=talento.visto(E['gente']['eu']), dom_r=r.get('dom') or 0)


def _c_medida(g, marcas=None, cat=1):
    """a MEDIDA CERTA: uma leva de cura Incomum (a cena: a leva; a dureza, pela chance de não acertar); quantas doses ela rende"""
    import alquimia, provas_magia as PMg
    E = PMg.vila(1, botica=2)
    _mestre(E, [['pessoa', 'eu', 'maestria.alquimia', 'poe', 4]] + [['pessoa', 'eu', 'carga.' + k, 'soma', 2 * q] for k, q in alquimia.materia_leva('cura', cat).items()], 'a alquimista de prova')
    _no_grau(E, 'eu', 'medida_certa', g, marcas); antes = dict(E['gente']['eu'].get('carga') or {}); _descansa(E); n0 = len(_evs(E))
    with _rolas([0]) as rs: R = PMg.termina(E, 'eu', quieto(alquimia.fazer, E, 'eu', 'cura', cat))
    dep = E['gente']['eu'].get('carga') or {}
    return _fecha(E, 'eu', 'medida_certa', n0, _mc(H.dureza(habilidade.errar_de(rs[-1])), 1, R.get('fim') == 'acertou', 'medida_certa', g), 'alquimia', txt=R.get('texto', ''),
                  doses=sum(q - antes.get(k, 0) for k, q in dep.items() if q > antes.get(k, 0)))


def _c_avaliador(g, marcas=None, quem=('otelo',), degrau='grande'):
    """o OLHO DE AVALIADOR: os pedidos do dia no mesmo lugar (a cena da fala; a dureza, a maior; um uso por pedido); o dado posto passa por 0"""
    E = mundo_de_prova()
    for o in quem[1:]: _nasce(E, o, o.capitalize())
    _no_grau(E, 'eu', 'avaliador', g, marcas); cs = [fala.conta(E, 'eu', o, degrau) for o in quem]; n0 = len(_evs(E))
    L = [str(_pede(E, degrau, 'o preço do sal', margem=0, ouvinte=o)) for o in quem]
    return _fecha(E, 'eu', 'avaliador', n0, _mc(max(H.dureza(1 - c['passa']) for c in cs), len(cs), False, 'avaliador', g), 'fala', txt='\n'.join(L))


def _c_voz(g, marcas=None):
    """a VOZ DA PRAÇA: o pregão a dois (a cena da fala: a dureza de quem decide a metade, a dois o mais fácil (o conserto da fase 4; antes, a do mais difícil), um uso por quem
    ouve; a de dia que vence soma 1); a conta antes; o dado posto passa por 0"""
    E = mundo_de_prova(); _nasce(E, 'ines', 'Inês'); _nasce(E, 'rui', 'Rui'); _no_grau(E, 'eu', 'voz_praca', g, marcas)
    quieto(fala.praca, E, 'eu', 'medio', 'o preço do sal', 'ines,rui', so_conta=True); cs = [fala.conta(E, 'eu', o, 'medio') for o in ('ines', 'rui')]; n0 = len(_evs(E))
    with _rolas([0]): t = quieto(fala.praca, E, 'eu', 'medio', 'o preço do sal', 'ines,rui')
    return _fecha(E, 'eu', 'voz_praca', n0, _mc(H.dureza(1 - max(c['passa'] for c in cs)), 2, 'A praça se convence' in t, 'voz_praca', g), 'fala', txt=t)


def _c_penhor(g, marcas=None):
    """o PENHOR: o pedido grande a Otelo (a dureza da conversa de hoje), a promessa empenhada e cumprida (a cena: a promessa cumprida, com a dureza guardada)"""
    E = mundo_de_prova(); _no_grau(E, 'eu', 'penhor', g, marcas)
    c = fala.conta(E, 'eu', 'otelo', 'grande'); _pede(E, 'grande', 'o preço do sal', margem=0); n0 = len(_evs(E))
    L = [quieto(habilidade.penhor, E, 'eu', 'otelo', 'trazer o sal'), quieto(habilidade.penhor, E, 'eu', 'otelo', fecha='cumprida')]
    return _fecha(E, 'eu', 'penhor', n0, _mc(H.dureza(1 - c['passa']), 1, True, 'penhor', g), 'fala', txt='\n'.join(L))


def _rastros(rs): return [r for r in rs if str(r.get('o_que', '')).startswith(('rastrear', 'seguir o sangue'))]


def _c_faro(g, marcas=None, blocos=3, semente=2001, longe=4):
    """o FARO DE TRILHA: uma saída de caça ao basilisco, que quase sumiu da mata, por quem tem pouca Percepção (a cena: a saída; cada rastro, um uso; a dureza, a maior), com o
    dado de semente fixa"""
    E = _ermo(longe=longe, fauna={'basilisco': 100}, atributos=dict(Força=50, Agilidade=50, Vigor=50, Vontade=50, Percepção=10, Afinidade=40))
    _mestre(E, [['lugar', 'mata', 'bichos.basilisco', 'poe', 1]], 'quase sumido'); _no_grau(E, 'eu', 'faro_trilha', g, marcas); n0 = len(_evs(E)); teste.secrets = _Dado(semente)
    with _rolas() as rs: ida, volta = _saida(E, alvo='basilisco', blocos=blocos)
    rr = _rastros(rs)
    return _fecha(E, 'eu', 'faro_trilha', n0, _mc(max([H.dureza(habilidade.errar_de(r)) for r in rr] or [0]), len(rr), False, 'faro_trilha', g), 'cacar', txt=ida + '\n' + volta, rr=rr)


def _escutas(rs): return [r for r in rs if 'escut' in str(r.get('o_que', ''))]


def _c_passo(g, marcas=None, vezes=1, semente=2002):
    """o PASSO MANSO: o escutar na cripta, `vezes` no mesmo dia (a cena: o dia na masmorra; cada escuta, um uso; a dureza, a maior), com o dado de semente fixa"""
    import masmorra as MS, provas_masmorra as PMS
    with PMS.pasta(), PMS.dado_semente(semente):
        E = PMS.vila(3); _no_grau(E, 'eu', 'passo_manso', g, marcas)
        quieto(MS.descer, E, 'eu', 'cripta', com=[], ordem=['eu'], luz='tocha', quem_luz='eu'); vz = MS._viz(E, MS.descida(E['gente']['eu'])['sala']); n0 = len(_evs(E))
        with _rolas() as rs:
            for _ in range(vezes): quieto(MS.escutar, E, 'eu', vz[0])
        rr = _escutas(rs)
        return _fecha(E, 'eu', 'passo_manso', n0, _mc(max([H.dureza(habilidade.errar_de(r)) for r in rr] or [0]), len(rr), False, 'passo_manso', g), 'masmorra', rr=rr,
                      notas=[x for x in E['turno']['notas'] if 'Passo Manso' in x])


def _c_picada(g, marcas=None):
    """a PICADA: uma saída à mata a 4 blocos (a cena: a saída, no evento que a fecha; a dureza, o perigo 3 do ermo; os usos, os blocos de mata da ida e da volta)"""
    E = _ermo(); _no_grau(E, 'eu', 'picada', g, marcas); n0 = len(_evs(E))
    ida, volta = _saida(E)
    return _fecha(E, 'eu', 'picada', n0, _mc(3, 4 + 4, True, 'picada', g), 'cacar', txt=ida + '\n' + volta)


def _c_olho(g, marcas=None, usos=None):
    """o OLHO DE LUTA: uma luta de dureza 4 vencida, com a arma, de pé (a cena: a luta; a janela do estalo é um uso, ou os usos que a luta contou, o maior)"""
    E = _seis_mundo(); _no_grau(E, 'eu', 'olho_luta', g, marcas); n0 = len(_evs(E))
    _luta_hab(E, usos=usos)
    return _fecha(E, 'eu', 'olho_luta', n0, _mc(4, max(1, (usos or {}).get('olho_luta', 0)), True, 'olho_luta', g), 'luta')


def _c_colher(g, marcas=None, pega=False):
    """o COLHER O JEITO: a tentativa de copiar a Teima de Bento, vista três vezes (a cena: a tentativa; a dureza, pela chance de não pegar), no evento do treino"""
    E = _seis_mundo(); _mestre(E, [['pessoa', 'bento', 'habilidade', 'aprende', dict(chave='teima', origem='licao')], ['pessoa', 'eu', 'marca.vistas', 'poe', {'teima': 3}]])
    _no_grau(E, 'eu', 'colher_jeito', g, marcas); ch = habilidade.chance_copia(E['gente']['eu'], 'teima'); n0 = len(_evs(E))
    with _cem_posto(pega): t = quieto(habilidade.copia, E, 'eu', 'teima', 'bento')
    return _fecha(E, 'eu', 'colher_jeito', n0, _mc(H.dureza(1 - ch), 1, pega, 'colher_jeito', g), 'treinar', txt=t, ch=ch)


def _luta_de(E, ids, dureza=4, fim='A', testou=()):
    """uma luta de quem está em `ids` (o lado A) contra Ari, posta à mão como a _luta_hab (o luta_fecha a fecha): os de `testou` testaram a coragem"""
    import ato, provas_classes as PCl
    S = luta.nova([estado.lutador(E, i) for i in ids], [PCl.gente('Ari')], quieto=True, inicio='perto')
    for f in S['L']:
        if f.get('id') in testou: f['testou'] = ['ferido_grave']
        if f.get('id') in ids and isinstance(f.get('arma'), dict): S.setdefault('usadas', []).append(f['arma']['item'])
        f['hab_usos'] = {}
    S['fim'] = fim; S['dureza'] = {'A': dureza, 'B': dureza}
    n0 = len(E['_novos']); quieto(ato.luta_fecha, E, S, None)
    return E['_novos'][n0:]


def _c_benze(g, marcas=None, alvos=('eu',)):
    """o BENZIMENTO: Bento benze; a luta de dureza 4, vencida, em que os benzidos testaram a coragem (a cena: a luta; um uso por benzido que testou), a marca a quem benzeu"""
    E = _seis_mundo(); _no_grau(E, 'bento', 'benzimento', g, marcas); t = quieto(habilidade.benze, E, 'bento', list(alvos)) if g is not None else ''; n0 = len(_evs(E))
    _luta_de(E, list(alvos), testou=alvos)
    return _fecha(E, 'bento', 'benzimento', n0, _mc(4, len(alvos), True, 'benzimento', g), 'luta', txt=t)


CENAS = dict(ajuste_fino=_c_ajuste, reparo=_c_reparo, ler_peca=_c_ler, risco_talho=_c_talho, traco_fiel=_c_traco, medida_certa=_c_medida, avaliador=_c_avaliador,
             voz_praca=_c_voz, penhor=_c_penhor, faro_trilha=_c_faro, passo_manso=_c_passo, picada=_c_picada, olho_luta=_c_olho, colher_jeito=_c_colher, benzimento=_c_benze)


def _cena(k, g, **kw):
    """a cena de prova da habilidade k no grau g, numa pasta de rascunho própria e com o dado de semente fixa (a meta sai igual em toda rodada)"""
    import provas_magia as PMg
    dado0 = teste.secrets
    try:
        with PMg.pasta():
            teste.secrets = _Dado(2000 + F4_QUINZE.index(k)); luta.semente(2000 + F4_QUINZE.index(k))
            return CENAS[k](g, **kw)
    finally: teste.secrets = dado0


_OUTRO = dict(on=None)      # (SÓ NO BANCO) a HB23: quem não tem a habilidade faz a cena ao lado de Darci (que nasce nas duas rodadas; na segunda, com as quinze no Grão-Mestre)


def _darci(E, pid, tudo):
    """(a HB23) Darci nasce onde está quem faz a cena; com `tudo`, tem as quinze no Grão-Mestre (o registro de prova, pela mão do Mestre)"""
    _nasce(E, 'darci', 'Darci', lugar=E['gente'][pid]['lugar'])
    if tudo:
        for k in F4_QUINZE: _da(E, 'darci', k, TORTO, grau=H.GM, feitos=H.GM - 3)


def hb20(n):
    """HB20 A RÉGUA DAS QUINZE (fase 4): cada uma das quinze, em cada grau do Iniciante ao Grão-Mestre, dá o número da linha do catálogo onde o motor a aplica, lido no gancho de
    verdade (o registro posto pelo Mestre numa origem de teto 5; o dado de semente fixa): o + e os blocos do ajuste; o bloco do conserto; o que a leitura mostra; o + do talho; o
    erro que a gravação perdoa (e a margem exata em que ela sai inteira); as doses da leva; o que o Olho de Avaliador mostra; quantos ouvem o pregão; o que a promessa pesa,
    cumprida e quebrada (a memória corta em −5); o + do rastro e do escondido e do escutar (e no dado da saída e da escuta); a conta da mata, com e sem comitiva; a chance do
    estalo; a chance da cópia; o + da bênção na Firmeza e na coragem, e quantos ela cobre"""
    import oficio, encanto, alquimia, caca, manha, gente, provas_oficio as PO, provas_magia as PMg, provas_caca as PC, provas_classes as PCl
    import tabelas_mundo as M, tabelas_dons as TDn
    G = list(range(H.GM + 1)); num = lambda k, c: [H.num(k, c, g) for g in G]; R_ = {}; dado0 = teste.secrets
    try:
        with PMg.pasta():
            teste.secrets = _Dado(2020)
            # o AJUSTE FINO: o + no teste do ajuste; os blocos a menos (no mínimo 1)
            E = PO.ferord(prata=300); b0 = oficio.ajuste_blocos(E, 'eu', 5); v = []
            for g in G: _no_grau(E, 'eu', 'ajuste_fino', g); v.append((oficio.conta_ajuste(E, 'eu', 5)['fino'], oficio.ajuste_blocos(E, 'eu', 5)))
            R_['ajuste_fino'] = (v, [(H.num('ajuste_fino', 'teste', g), max(1, b0 - H.num('ajuste_fino', 'blocos', g))) for g in G])
            # a MÃO DE REPARO: os pontos de um bloco de conserto (vale a melhor fonte)
            E = PO.ferord(prata=300); b0 = oficio.conserto_bloco(E, 'eu'); v = []
            for g in G: _no_grau(E, 'eu', 'reparo', g); v.append(oficio.conserto_bloco(E, 'eu'))
            R_['reparo'] = (v, [max(b0, x) for x in num('reparo', 'bloco')])
            # o LER A PEÇA: as linhas que a leitura mostra, somando grau a grau (a categoria · a durabilidade · os efeitos · o cheio e o sinete · a maldição e o encanto · o poder de lenda)
            E = PO.ferord(prata=300); _nasce(E, 'otelo', 'Otelo'); iid = _peca(E, 3, 'Espada de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}]); v = []
            LE = (('a categoria:',), ('a durabilidade:',), ('os efeitos:',), ('o cheio:', 'o sinete:'), ('a maldição:', 'o encanto:'), ('o poder de lenda:',))
            for g in G:
                _no_grau(E, 'eu', 'ler_peca', g); t = quieto(habilidade.le, E, 'eu', iid)
                v.append([all(x in t for x in xs) for xs in LE] + [('(o que ainda não lê:' in t) == (g < H.GM)])
            R_['ler_peca'] = (v, [[i <= g for i in G] + [True] for g in G])
            # o RISCO DO TALHO: o + do grau no dado do estudo (por cima da mão de forja)
            iid = _peca(E, 4, 'Espada Única de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}, {'chave': 'gume'}]); v = []
            for g in G: _no_grau(E, 'eu', 'risco_talho', g); v.append(habilidade._talho_confere(E, 'eu', iid, 'derruba')[6] - oficio.mao(E['gente']['eu'], 'forja'))
            R_['risco_talho'] = (v, num('risco_talho', 'mais'))
            # o TRAÇO FIEL: o erro que a gravação perdoa; a gravação que erra por N sai inteira, e a que erra por N + 1, não
            cheio = _cena('traco_fiel', None, margem=0)['graus']; v = []
            for g in G:
                fiel = H.num('traco_fiel', 'erra', g)
                v.append((encanto.traco_fiel(_cena('traco_fiel', g)['E'], 'eu'), _cena('traco_fiel', g, margem=-fiel)['graus'] == cheio, _cena('traco_fiel', g, margem=-fiel - 1)['graus'] == cheio))
            R_['traco_fiel'] = (v, [(x, True, False) for x in num('traco_fiel', 'erra')])
            # a MEDIDA CERTA: as doses a mais da leva (a de poção: 2 + N); a conta à mesa diz o mesmo
            d0 = _cena('medida_certa', None)['doses']; v = []
            for g in G:
                c = _cena('medida_certa', g); mc_ = alquimia.medida_certa(c['E'], 'eu')
                v.append((c['doses'] - d0, mc_, (f"(a Medida Certa: +{mc_}" in alquimia.pede(c['E'], 'eu', 'cura', 1)) == (mc_ > 0)))
            R_['medida_certa'] = (v, [(x, x, True) for x in num('medida_certa', 'pocoes')])
            # o OLHO DE AVALIADOR: o que a conta à mesa mostra, somando grau a grau (o degrau certo · a opinião · a CD por dentro · o querer da semana · o fato de maior peso)
            E = mundo_de_prova(); v = []
            for g in G:
                _no_grau(E, 'eu', 'avaliador', g); t = fala.diz_conta(E, fala.conta(E, 'eu', 'otelo', 'medio'))
                v.append([x in t for x in ('vê: o degrau certo', 'a opinião de Otelo', 'a CD por dentro', 'o querer da semana de Otelo', 'o fato de maior peso que Otelo guarda')])
            R_['avaliador'] = (v, [[True, g >= 2, g >= 3, g >= 4, g >= 5] for g in G])
            # a VOZ DA PRAÇA: quantos ouvem o pregão (o teto passa; um a mais, recusado antes do dado); 24 pessoas de nome na praça
            E = mundo_de_prova(); qs = [f'q{i:02d}' for i in range(1, 25)]; v = []
            for q in qs: _nasce(E, q, f'Ouvinte {q[1:]}')
            for g in G:
                _no_grau(E, 'eu', 'voz_praca', g); t = min(H.num('voz_praca', 'ouvem', g), len(qs)); nd = len(E['turno']['dados'])
                passa = not PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'o preço do sal', ','.join(qs[:t]), so_conta=True))
                mais1 = PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'o preço do sal', ','.join(qs[:t + 1]), so_conta=True)) if t < len(qs) else 'alcança até'
                v.append(t if passa and 'alcança até' in str(mais1) and len(E['turno']['dados']) == nd else -1)
            R_['voz_praca'] = (v, [min(x, len(qs)) for x in num('voz_praca', 'ouvem')])
            # o PENHOR: o que quem ouviu lembra, cumprida e quebrada (pelo grau de quando foi empenhada; a memória corta em −5)
            E = mundo_de_prova(); v = []
            for g in G:
                _no_grau(E, 'eu', 'penhor', g); d = []
                for fecha in ('cumprida', 'quebrada'):
                    q = f'p{g}{fecha[0]}'; _nasce(E, q, 'Quem ouve'); v0 = gente.opiniao(E, q, 'eu')[0]
                    quieto(habilidade.penhor, E, 'eu', q, 'trazer o sal'); quieto(habilidade.penhor, E, 'eu', q, fecha=fecha); d.append(gente.opiniao(E, q, 'eu')[0] - v0)
                v.append(tuple(d))
            R_['penhor'] = (v, [(H.num('penhor', 'cumprida', g), max(-M.MEMORIA_PESO, H.num('penhor', 'quebrada', g))) for g in G])
            # o FARO DE TRILHA: o + no rastro; na saída de prova, o mesmo dado sai com o + (o primeiro rastro)
            r0 = _cena('faro_trilha', None)['rr'][0]; v = []
            for g in G:
                c = _cena('faro_trilha', g); r = c['rr'][0]
                v.append((caca.faro(c['E']['gente']['eu']), r['total'] - r0['total'] if r['dados'] == r0['dados'] else None))
            R_['faro_trilha'] = (v, [(x, x) for x in num('faro_trilha', 'mais')])
            # o PASSO MANSO: o + no andar escondido e no escutar (e nada na gazua); na cripta, o mesmo dado da escuta sai com o +
            r0 = _cena('passo_manso', None)['rr'][0]; v = []
            for g in G:
                c = _cena('passo_manso', g); r = c['rr'][0]; p = c['E']['gente']['eu']
                v.append((manha._passo(p, 'escondido'), manha._passo(p, 'escutar'), manha._passo(p, 'gazua'), r['total'] - r0['total'] if r['dados'] == r0['dados'] else None))
            R_['passo_manso'] = (v, [(x, x, 0, x) for x in num('passo_manso', 'mais')])
            # a PICADA: a conta da mata (a blocos custam b) sem comitiva; com comitiva, só do Perito em diante
            E = _ermo(); PC.cacador(E, 'ana', nome='Ana'); v = []
            for g in G: _no_grau(E, 'eu', 'picada', g); v.append((caca.picada(E, 'eu', 'mata'), caca.picada(E, 'eu', 'mata', ['ana'])))
            R_['picada'] = (v, [((tuple(x), True), (tuple(x), True) if g >= caca.PICADA_GRUPO_DESDE else (None, False)) for g, x in zip(G, num('picada', 'mata'))])
            # o OLHO DE LUTA: a chance do estalo, na luta de dureza 3 e na de 2 (a rolagem oculta: o d100 posto não pega)
            E = _seis_mundo(); v = []
            for g in G:
                _no_grau(E, 'eu', 'olho_luta', g); cap = []
                for d in (3, 2):
                    S = luta.nova([estado.lutador(E, 'eu')], [PCl.gente('Ari')], quieto=True, inicio='perto'); f = S['L'][0]
                    S.setdefault('usadas', []).append(f['arma']['item']); S['dureza'] = {'A': d, 'B': d}
                    real = teste.rola_cem; teste.rola_cem = lambda E_, o_que, ch, **kw: (cap.append(round(ch, 6)), dict(passou=False))[1]
                    try: habilidade.estalo(E, S, f, 'eu')
                    finally: teste.rola_cem = real
                v.append(tuple(cap))
            R_['olho_luta'] = (v, [(round(H.ESTALO[3] + x, 6), round(H.ESTALO[2] + x, 6)) for x in num('olho_luta', 'estalo')])
            # o COLHER O JEITO: o + na chance da cópia
            E = _seis_mundo(); c0 = habilidade.chance_copia(E['gente']['eu'], 'teima'); v = []
            for g in G: _no_grau(E, 'eu', 'colher_jeito', g); v.append(round(habilidade.chance_copia(E['gente']['eu'], 'teima') - c0, 6))
            R_['colher_jeito'] = (v, num('colher_jeito', 'chance'))
            # o BENZIMENTO: o + na Firmeza contra maldição e na coragem da luta; quantos ele benze num dia (um a mais, recusado)
            v = []
            for g in G:
                E = _seis_mundo(); _no_grau(E, 'bento', 'benzimento', g); f0 = estado.firmeza(E, 'eu')
                ids = ['eu'] + sorted(k for k, q in E['gente'].items() if k not in ('eu', 'bento') and isinstance(q, dict) and q.get('estado') == 'vivo' and q.get('lugar') == 'vila')
                cabe = min(H.num('benzimento', 'pessoas', g), len(ids)); nd = len(E['turno']['dados'])
                rec = PM_recusa(lambda: habilidade.benze(E, 'bento', ids[:cabe + 1])) if cabe < len(ids) else 'benze até'
                quieto(habilidade.benze, E, 'bento', ids[:cabe])
                S = luta.nova([estado.lutador(E, 'eu')], [PCl.gente('Ari')], quieto=True, inicio='perto')
                v.append((estado.firmeza(E, 'eu') - f0, luta._fixo(S, S['L'][0], 'coragem'), cabe if 'benze até' in str(rec) and len(E['turno']['dados']) == nd else -1))
            R_['benzimento'] = (v, [(x, x, min(y, len(ids))) for x, y in zip(num('benzimento', 'mais'), num('benzimento', 'pessoas'))])
    finally: teste.secrets = dado0
    falhas = [k for k in F4_QUINZE if k not in R_ or R_[k][0] != R_[k][1]]
    curto = lambda k, f: '·'.join(str(f(x)) for x in R_[k][0]) if k in R_ else '?'
    return [("HB20 A RÉGUA DAS QUINZE (fase 4): cada uma, em cada grau do Iniciante ao Grão-Mestre, dá o número do catálogo onde o motor a aplica, lido no gancho de verdade: o ajuste (o + e "
             "os blocos), o conserto (o bloco), a leitura (as linhas, somando), o talho (o +), a gravação (o erro perdoado, e a margem exata em que sai inteira), a leva (as doses), a conta "
             "à mesa do Olho de Avaliador, o pregão (quantos ouvem; um a mais, recusado antes do dado), a promessa (cumprida e quebrada; a memória corta em −5), o rastro e o escondido e o "
             "escutar (o +, e no dado da saída e da escuta), a mata (com e sem comitiva), o estalo (a chance), a cópia (a chance), a bênção (a Firmeza, a coragem e quantos ela cobre)",
             f"{len(F4_QUINZE) - len(falhas)} de {len(F4_QUINZE)} iguais ao catálogo nos seis graus" + (f" (DIFERENTES: {', '.join(falhas)})" if falhas else '')
             + f"; I·Ap·Ad·P·M·GM: o bloco do conserto {curto('reparo', lambda x: x)}; o + do talho {curto('risco_talho', lambda x: x)}; o erro perdoado {curto('traco_fiel', lambda x: x[0])}; "
             f"as doses a mais {curto('medida_certa', lambda x: x[0])}; ouvem {curto('voz_praca', lambda x: x)}; a promessa {curto('penhor', lambda x: f'{x[0]:+d}/{x[1]:+d}')}; "
             f"o rastro {curto('faro_trilha', lambda x: f'+{x[1]}')}; a escuta {curto('passo_manso', lambda x: f'+{x[3]}')}; o estalo {curto('olho_luta', lambda x: f'{round(100 * x[0])}%')}; "
             f"a bênção {curto('benzimento', lambda x: f'+{x[0]:g} a {x[2]}')}", not falhas)]


def hb21(n):
    """HB21 A MARCA PELO JOGO, GRAU A GRAU (fase 4): cada uma das quinze, em cada grau do Iniciante ao Grão-Mestre, marca pela regra 6.2 numa cena de prova feita pelo caminho de
    verdade (o comando ou a ação de sempre, num mundo de prova, com o dado de semente fixa ou posto): a marca é a da conta (a dureza da cena, +1 com 3 usos ou com a de luta e de
    dia que venceu, menos o desconto do grau), uma só, no tipo de evento da cena, e nunca 0 (as cenas são duras o bastante para marcar até o Grão-Mestre); o estado inteiro"""
    ok = {}; tab = {}
    for k in F4_QUINZE:
        ms = []
        for g in range(H.GM + 1):
            c = _cena(k, g); ms.append(c['m'])
            ok[(k, g)] = c['m'] == c['esp'] > 0 and c['n'] == 1 and c['tipos'] == [c['tipo']] and c['inteiro']
        tab[k] = (ms, c['tipo'])
    falhas = sorted({k for (k, g), v in ok.items() if not v})
    return [("HB21 A MARCA PELO JOGO, GRAU A GRAU (fase 4): cada uma das quinze, em cada grau, marca pela 6.2 numa cena feita pelo caminho de verdade (o ajuste, o conserto, a leitura, o "
             "estudo do talho, a gravação, a leva, o pedido, o pregão, a promessa cumprida, a saída de caça, a escuta na cripta, a saída pela mata, a luta, a tentativa de cópia, a luta de "
             "quem foi benzido): a marca da conta, uma só, no tipo de evento da cena, nunca 0; o estado inteiro",
             f"{sum(ok.values())} de {len(ok)} cenas (15 × 6 graus)" + (f" (falham: {', '.join(falhas)})" if falhas else '') + '; as marcas, I·Ap·Ad·P·M·GM: '
             + ' · '.join(f"{habilidade.nome(k)} {'·'.join(map(str, ms))} ({t})" for k, (ms, t) in tab.items()), not falhas)]


def _hb22_revisao(ok, L):
    """(o conserto da fase 4) AS CONFERÊNCIAS DA REVISÃO: o pregão pela metade (a dureza de quem decide a metade, não a do quase impossível); o Penhor por quem ouve (o pedido
    perdido e o ganho de outra pessoa não contam); o dom escondido fora da dureza (o errar_de) e do "erra por" (o Traço Fiel), e o dom que muda a faixa do Traço Fiel se
    mostra; a trilha do Mestre, mais barata que a Picada de quem anda, não é a cena da Picada"""
    import provas_magia as PMg, gente, oficio
    mc = habilidade.marca_cena; dado0 = teste.secrets
    try:
        with PMg.pasta():
            teste.secrets = _Dado(2202)
            # o pregão grande a dois: Inês fácil (a opinião +10), Rui quase impossível (−5, no pedido grande); o dado posto erra o de Rui por 1: só Inês passa, a metade convence,
            # e a dureza é a dela
            E = mundo_de_prova(); _nasce(E, 'ines', 'Inês'); _nasce(E, 'rui', 'Rui')
            _mestre(E, gente.lembra(E, 'rui', 'eu', 'a ofensa de prova', -5))
            for i in range(2): _mestre(E, gente.lembra(E, 'ines', 'eu', f'o favor de prova {i}', 5))
            _no_grau(E, 'eu', 'voz_praca', 1)
            t0 = quieto(fala.praca, E, 'eu', 'grande', 'o preço do sal', 'ines,rui', so_conta=True); cs = {o: fala.conta(E, 'eu', o, 'grande') for o in ('ines', 'rui')}
            m0 = _marcas(E, 'voz_praca')
            with _rolas([-1]): t = quieto(fala.praca, E, 'eu', 'grande', 'o preço do sal', 'ines,rui')
            dm = H.dureza(1 - cs['ines']['passa']); dr = H.dureza(1 - cs['rui']['passa']); m = _marcas(E, 'voz_praca') - m0
            ok['praca_metade'] = (dr == 5 > dm and m == mc(dm, 2, True, 'voz_praca', 1) != mc(dr, 2, True, 'voz_praca', 1) and 'A praça se convence: 1 de 2' in t
                                  and 'quem decide a metade, Inês' in str(t0) and not estado.valida(E))
            L.append(f"o pregão a Inês (dureza {dm}) e a Rui (dureza {dr}): a praça se convence com Inês, e a marca é a da dureza {dm}: {m} (a do mais difícil daria {mc(dr, 2, True, 'voz_praca', 1)})")
            # o Penhor por quem ouve: o pedido grande a Otelo, perdido, e o médio a Inês, ganho, no mesmo dia e lugar; o penhor com Otelo, dureza 1; o com Inês, a do pedido dela
            E = mundo_de_prova(); _nasce(E, 'ines', 'Inês'); _no_grau(E, 'eu', 'penhor', 1)
            co = fala.conta(E, 'eu', 'otelo', 'grande'); ci = fala.conta(E, 'eu', 'ines', 'medio')
            _pede(E, 'grande', 'o favor grande', margem=-3); _pede(E, 'medio', 'o pão', margem=0, ouvinte='ines')
            quieto(habilidade.penhor, E, 'eu', 'otelo', 'trazer o sal'); quieto(habilidade.penhor, E, 'eu', 'ines', 'trazer o pão')
            pen = dict((E['gente']['eu'].get('marca') or {}).get('penhor') or {}); mm = []
            for o_ in ('otelo', 'ines'):
                m0 = _marcas(E, 'penhor'); quieto(habilidade.penhor, E, 'eu', o_, fecha='cumprida'); mm.append(_marcas(E, 'penhor') - m0)
            di = H.dureza(1 - ci['passa']); do = H.dureza(1 - co['passa'])
            ok['penhor_por_quem'] = ((pen.get('otelo') or {}).get('dureza') == 1 and (pen.get('ines') or {}).get('dureza') == di and do > 1
                                     and mm == [mc(1, 1, True, 'penhor', 1), mc(di, 1, True, 'penhor', 1)] and not estado.valida(E))
            L.append(f"o Penhor no dia do pedido perdido a Otelo (dureza {do}) e do ganho de Inês (dureza {di}): o de Otelo, dureza 1 ({mm[0]} marca); o de Inês, dureza {di} ({mm[1]})")
            # o dom escondido fora da dureza: o errar_de é a conta da mesa, sem o dom que ninguém viu
            r0 = dict(contra=40, bonus=6, pena=0, mais=8, total=45); r1 = dict(r0, dom=2, total=47)
            ok['errar_sem_dom'] = habilidade.errar_de(r1) == habilidade.errar_de(r0) == 1 - oficio.chance_de(40 - 6 - 0 - 8)
            # a trilha do Mestre, mais barata que a Picada Iniciante de quem anda: não é a cena da Picada (nem marca; a mesa diz "a trilha do ermo")
            E = _ermo(); _da(E, 'eu', 'picada', 'licao'); _mestre(E, [['lugar', 'mata', 'trilha', 'poe', dict(por='otelo', dia=1)]], 'a trilha do Mestre')
            ida, volta = _saida(E)
            ok['picada_trilha'] = ('a trilha do ermo: 3 blocos de mata custam 2' in ida and '(a Picada:' not in ida + volta and '; a Picada:' not in volta
                                   and _soma_hab(_evs(E), 'eu', 'picada') == 0 and not estado.valida(E))
    finally: teste.secrets = dado0
    # o Traço Fiel no Adepto (erra por até 2) com o dom escondido de 2: o dado posto erra por 2 (sem o dom, por 4: um grau abaixo); o dom mudou a faixa e se mostra, e o
    # "erra por" é o da mesa; com o dom de 1, errando por 1 (sem ele, por 2: inteiro também), o dom não decidiu: fica escondido, e a mesa diz "erra por 2"
    c0 = _cena('traco_fiel', 2, margem=-2); c1 = _cena('traco_fiel', 2, margem=-2, dom=2); c2 = _cena('traco_fiel', 2, margem=-1, dom=1)
    ok['traco_dom_faixa'] = (c1['dom_r'] == 2 and c1['m'] == c1['esp'] == c0['m'] and c1['graus'] == c0['graus'] and 'erra por 2' in c1['txt'] and 'Traço Fiel segura' in c1['txt']
                             and c1['visto'] and 'Foi o dom' in c1['txt'] and not c0['visto'] and c1['inteiro'])
    ok['traco_dom_mesa'] = (c2['dom_r'] == 1 and c2['m'] == c2['esp'] and 'erra por 2' in c2['txt'] and 'Traço Fiel segura' in c2['txt'] and not c2['visto']
                            and 'Foi o dom' not in c2['txt'] and c2['inteiro'])
    L.append(f"o Traço Fiel com o dom escondido: o que muda a faixa se mostra ({'sim' if c1['visto'] else 'NÃO'}); o que não muda fica escondido ({'sim' if not c2['visto'] else 'NÃO'})")


def _hb23_dorme(ok):
    """(o conserto da fase 4) A CLASSE APAGADA: as nove de ofício e de fala dormem com ela, como o Benzimento e a ficha de luta: o número de quem não a tem (o Ajuste Fino, o
    Traço Fiel, a Mão de Reparo), o Olho de Avaliador sem linha, a Voz da Praça que não leva a notícia; os comandos (ler, talhar, empenhar, apregoar) recusados antes do dado e do
    evento ("dorme: a classe que o dá está apagada"); e o penhor aberto antes da classe apagar fecha na memória, sem marca"""
    import provas_magia as PMg, provas_classes as PCl, encanto, noticias
    dado0 = teste.secrets
    def apagada(X, voto=None, mao=None, antes=None):
        E = PCl._mundo_vila(1); _nasce(E, 'otelo', 'Otelo'); _nasce(E, 'ines', 'Inês')
        if mao: _mestre(E, [['pessoa', 'eu', f'maestria.{c}', 'poe', v] for c, v in mao.items()])
        PCl._da_classe(E, 'eu', X, voto); a = antes(E) if antes else None
        _mestre(E, [['pessoa', 'eu', 'classe', 'apaga', dict(dia=E['relogio']['dia'], motivo='a prova')]])
        return E, a
    def dorme(E, f):
        nd, ne = len(E['turno']['dados']), len(_evs(E)); t = PM_recusa(f)
        return bool(t) and 'dorme: a classe que o dá está apagada' in t and len(E['turno']['dados']) == nd and len(_evs(E)) == ne
    try:
        with PMg.pasta():
            teste.secrets = _Dado(2302)
            E, _ = apagada('fiel_santuario', 'escudo', dict(fé=4, espada=4), antes=lambda E: quieto(habilidade.penhor, E, 'eu', 'otelo', 'trazer o sal'))
            m0 = _marcas(E, 'penhor'); t = quieto(habilidade.penhor, E, 'eu', 'otelo', fecha='cumprida')
            ok['dorme_penhor'] = dorme(E, lambda: habilidade.penhor(E, 'eu', 'ines', 'trazer o pão')) and _marcas(E, 'penhor') == m0 and 'dorme' in t and not estado.valida(E)
            E, a = apagada('pregoeiro', antes=lambda E: noticias._praca(E, 'eu', 'vila', E['relogio']['dia'], ja=[['pessoa', 'eu', 'marca.praca', 'poe', dict(dia=E['relogio']['dia'], lugar='vila')]]))
            ok['dorme_praca'] = (dorme(E, lambda: fala.praca(E, 'eu', 'medio', 'o sal', 'otelo,ines', so_conta=True)) and bool(a)
                                 and not noticias._praca(E, 'eu', 'vila', E['relogio']['dia'], ja=[['pessoa', 'eu', 'marca.praca', 'poe', dict(dia=E['relogio']['dia'], lugar='vila')]]))
            E, a = apagada('runeiro', mao=dict(encanto=4), antes=lambda E: encanto.traco_fiel(E, 'eu'))
            pc = _peca(E, 2, 'Espada de Otelo', 'otelo')
            ok['dorme_runeiro'] = dorme(E, lambda: habilidade.le(E, 'eu', pc)) and a > 0 == encanto.traco_fiel(E, 'eu')
            E, _ = apagada('mestre_molde', mao=dict(forja=6))
            pc = _peca(E, 3, 'Espada Rara de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}])
            ok['dorme_talho'] = dorme(E, lambda: habilidade.talho(E, 'eu', pc, 'derruba')) and dorme(E, lambda: habilidade.talho_chance(E, 'eu', pc, 'derruba'))
            E, a = apagada('curtidor', mao=dict(couro=2), antes=lambda E: habilidade.ajuste(E, 'eu'))
            ok['dorme_ajuste'] = a != (0, 0) and habilidade.ajuste(E, 'eu') == (0, 0)
            E, a = apagada('armador_hoste', mao=dict(forja=4), antes=lambda E: habilidade.reparo(E, 'eu'))
            ok['dorme_reparo'] = habilidade.reparo(E, 'eu') == 0 and a == H.num('reparo', 'bloco', habilidade.grau_de(E['gente']['eu']['habilidades']['reparo']))
            E, a = apagada('boticario', mao=dict(alquimia=4), antes=lambda E: fala._avaliador(E, fala.conta(E, 'eu', 'otelo', 'medio')))
            ok['dorme_avaliador'] = bool(a) and fala._avaliador(E, fala.conta(E, 'eu', 'otelo', 'medio')) == [] and 'Avaliador' not in fala.diz_conta(E, fala.conta(E, 'eu', 'otelo', 'medio'))
    finally: teste.secrets = dado0


def hb22(n):
    """HB22 OS FREIOS DAS QUINZE (fase 4): os freios de 6.2 em cada uma. UMA MARCA POR CENA: a cena que junta vários usos (três consertos no dia, duas peças lidas e uma relida, dois
    pedidos no lugar, três escutas, os rastros de uma saída, a ida e a volta pela mata, dois benzidos na mesma luta) dá a marca da conta da cena inteira, não a soma das marcas; a
    obra (o ajuste, a gravação, a leva, o estudo, a tentativa) dá uma marca, no evento que a fecha (nenhuma no evento que abre ou que rola o dado); o ajuste refeito não marca; o
    segundo pregão do dia e o segundo fecho do penhor, recusados antes do dado. SEM CONTA DOBRADA ENTRE DOIS GANCHOS DA MESMA CENA: o Olho de Luta (os usos da luta e a janela do
    estalo), o Olho de Avaliador (o pregão e o pedido do mesmo dia), o Passo Manso (o escutar e o andar escondido). UM GRAU POR DIA: com as marcas de dois graus, a cena sobe um
    grau só ("um grau por dia: amanhã"), e o dia seguinte, o outro"""
    ok = {}; L = []; mc = habilidade.marca_cena; dado0 = teste.secrets
    # uma marca por cena (as cenas que juntam vários usos)
    c = _cena('reparo', 1, vezes=3); um = mc(c['d'], 1, False, 'reparo', 1)
    ok['reparo'] = c['m'] == c['esp'] < 3 * um and c['usos'] == 3; L.append(f"três consertos no dia: {c['m']} (não {3 * um})")
    c = _cena('ler_peca', 1, cats=(3, 2), rele=True)
    ok['ler_peca'] = c['m'] == c['esp'] == mc(4, 2, True, 'ler_peca', 1) and 'já a leu antes' in c['txt']; L.append(f"duas peças lidas e uma relida: {c['m']}")
    c = _cena('avaliador', 1, quem=('otelo', 'ines'))
    ok['avaliador'] = c['m'] == c['esp'] and c['n'] <= 2; L.append(f"dois pedidos no lugar: {c['m']}")
    c = _cena('passo_manso', 1, vezes=3)
    ok['passo_manso'] = c['m'] == c['esp'] and len(c['rr']) == 3; L.append(f"três escutas: {c['m']}")
    c = _cena('faro_trilha', 1)
    ok['faro_trilha'] = c['m'] == c['esp'] and c['n'] == 1 and len(c['rr']) >= 2; L.append(f"{len(c['rr'])} rastros numa saída: {c['m']}")
    c = _cena('picada', 1); ok['picada'] = c['m'] == c['esp'] and c['n'] == 1
    c = _cena('benzimento', 1, alvos=('eu', 'dalva'))
    ok['benzimento'] = c['m'] == c['esp'] == mc(4, 2, True, 'benzimento', 1) and c['n'] == 1; L.append(f"dois benzidos na luta: {c['m']}")
    for k in ('ajuste_fino', 'traco_fiel', 'medida_certa', 'risco_talho', 'colher_jeito'):
        c = _cena(k, 1); ok[k] = c['n'] == 1 and c['tipos'] == [c['tipo']]
    try:
        import provas_magia as PMg, provas_oficio as PO, oficio
        with PMg.pasta():
            teste.secrets = _Dado(2201)
            # o ajuste refeito (a mesma peça, o mesmo dono, o grau igual) não marca
            E = PO.ferord(prata=300); pc = _peca(E, 3, 'Martelo de prova', 'eu', familia='martelo'); _no_grau(E, 'eu', 'ajuste_fino', 1)
            for _ in range(2):
                _descansa(E); m0 = _marcas(E, 'ajuste_fino')
                with _rolas([0]): PMg.termina(E, 'eu', quieto(oficio.ajustar, E, 'eu', pc))
            ok['ajuste_refeito'] = _marcas(E, 'ajuste_fino') == m0
            # o segundo pregão do dia e o segundo fecho do penhor: recusados antes do dado
            E = mundo_de_prova(); _nasce(E, 'ines', 'Inês'); _nasce(E, 'rui', 'Rui'); _no_grau(E, 'eu', 'voz_praca', 1); _no_grau(E, 'eu', 'avaliador', 1); _no_grau(E, 'eu', 'penhor', 1)
            quieto(fala.praca, E, 'eu', 'medio', 'o sal', 'ines,rui', so_conta=True); cs = [fala.conta(E, 'eu', o, 'medio') for o in ('ines', 'rui')]
            with _rolas([0]): quieto(fala.praca, E, 'eu', 'medio', 'o sal', 'ines,rui')
            nd = len(E['turno']['dados']); ne = len(_evs(E))
            ok['voz_praca'] = bool(PM_recusa(lambda: fala.praca(E, 'eu', 'medio', 'de novo', 'ines,rui', so_conta=True))) and len(E['turno']['dados']) == nd and len(_evs(E)) == ne
            # sem conta dobrada: o Olho de Avaliador do pregão (dois usos) e o do pedido do mesmo dia somam na mesma cena (a marca da conta dos três)
            ma = _marcas(E, 'avaliador') - H.MARCAS[1]; co = fala.conta(E, 'eu', 'otelo', 'medio')
            dp = H.dureza(1 - max(x['passa'] for x in cs))         # (o conserto da fase 4) o pregão a dois: a dureza de quem decide a metade (o mais fácil)
            _pede(E, 'medio', 'o pão', margem=0); d = max(dp, H.dureza(1 - co['passa']))
            ok['avaliador_dois_ganchos'] = _marcas(E, 'avaliador') - H.MARCAS[1] == mc(d, 3, False, 'avaliador', 1) and ma == mc(dp, 2, False, 'avaliador', 1)
            L.append(f"o Olho de Avaliador no pregão a dois e no pedido do dia: {ma} e depois {_marcas(E, 'avaliador') - H.MARCAS[1]} (a conta dos três usos)")
            quieto(habilidade.penhor, E, 'eu', 'otelo', 'trazer o sal'); ne = len(_evs(E)); quieto(habilidade.penhor, E, 'eu', 'otelo', fecha='cumprida')
            nd = len(E['turno']['dados']); ne2 = len(_evs(E))
            ok['penhor'] = bool(PM_recusa(lambda: habilidade.penhor(E, 'eu', 'otelo', fecha='cumprida'))) and len(E['turno']['dados']) == nd and len(_evs(E)) == ne2 == ne + 1
            ok['inteiros'] = not estado.valida(E)
    finally: teste.secrets = dado0
    _hb22_revisao(ok, L)                                    # (o conserto da fase 4) as conferências da revisão
    # sem conta dobrada: o Olho de Luta (os usos que a luta contou e a janela do estalo, na mesma luta)
    c = _cena('olho_luta', 1, usos={'olho_luta': 2})
    ok['olho_luta'] = c['m'] == c['esp'] == mc(4, 2, True, 'olho_luta', 1) < mc(4, 2, True, 'olho_luta', 1) + mc(4, 1, True, 'olho_luta', 1) and c['n'] == 1
    L.append(f"o Olho de Luta, os usos e a janela: {c['m']}")
    # um grau por dia: com as marcas de dois graus (o Adepto), a cena sobe um só; no dia seguinte, o outro
    dia = {}
    for k in F4_QUINZE:
        c = _cena(k, 0, marcas=H.MARCAS[2], **(dict(longe=1, blocos=1) if k == 'faro_trilha' else {}))      # (a saída de caça curta: cabe num dia)
        E, pid = c['E'], c['pid']; r = _hab(E, k, pid); falta = habilidade.falta_para(E, pid, k)
        E['relogio']['dia'] += 1; quieto(habilidade.sobe, E, pid, k)          # (SÓ NO BANCO: o dia anda à mão)
        dia[k] = (r.get('grau'), 'amanhã' in falta, _hab(E, k, pid).get('grau'))
        ok[f'dia_{k}'] = dia[k] == (1, True, 2)
    falhas = [k for k, v in ok.items() if not v]
    return [("HB22 OS FREIOS DAS QUINZE (fase 4): uma marca por cena (a cena que junta vários usos dá a marca da conta da cena inteira; a obra, uma marca no evento que a fecha; o ajuste "
             "refeito não marca; o segundo pregão do dia e o segundo fecho do penhor, recusados antes do dado); sem conta dobrada entre dois ganchos da mesma cena (o Olho de Luta, os usos "
             "e a janela; o Olho de Avaliador, o pregão e o pedido do dia); um grau por dia (com as marcas de dois graus, a cena sobe um; o dia seguinte, o outro), nas quinze",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; {'; '.join(L)}; um grau por dia: "
             + f"{sum(1 for k in F4_QUINZE if dia[k] == (1, True, 2))} de 15 sobem ao Aprendiz na cena e ao Adepto no dia seguinte", not falhas)]


def hb23(n):
    """HB23 NADA MUDA SEM ELAS, AS QUINZE (fase 4): quem não tem a habilidade vê o motor de sempre. O gancho dá o número de quem não a tem (o ajuste sem o +, o bloco de 5, a leitura
    e o talho e o penhor e o benze e o pregão recusados, a gravação sem perdão, a leva sem dose a mais, a conta sem o Olho de Avaliador, o rastro e o escondido sem o +, a mata
    sem conta, o estalo de 8% e 4%, a cópia sem o +, a Firmeza sem a bênção); os comandos recusam antes de qualquer dado e de qualquer evento; e a mesma cena (com o dado de
    semente fixa), feita por quem não a tem, não marca nada e sai igual, texto por texto, evento por evento, dado por dado e no estado, ao lado de Darci com as quinze no
    Grão-Mestre ou sem nenhuma. (O antes e o agora, dado por dado contra o motor de antes dos ganchos, são a HB14 e a HB17.)"""
    import oficio, encanto, alquimia, caca, manha, provas_oficio as PO, provas_magia as PMg, provas_classes as PCl
    ok = {}; dado0 = teste.secrets; iguais = []
    try:
        with PMg.pasta():
            teste.secrets = _Dado(2301)
            E = PO.ferord(prata=300); _nasce(E, 'otelo', 'Otelo'); rara = _peca(E, 4, 'Espada de Otelo', 'otelo', efeitos=[{'chave': 'derruba'}, {'chave': 'gume'}])
            p = E['gente']['eu']; c = oficio.conta_ajuste(E, 'eu', 3)
            ok['numeros_oficio'] = (c['fino'] == 0 and habilidade.ajuste(E, 'eu') == (0, 0) and habilidade.reparo(E, 'eu') == 0 and oficio.conserto_bloco(E, 'eu') == 5
                                    and encanto.traco_fiel(E, 'eu') == 0 and alquimia.medida_certa(E, 'eu') == 0 and 'Medida Certa' not in alquimia.pede(E, 'eu', 'cura', 1))
            nd, ne = len(E['turno']['dados']), len(_evs(E))
            rec = [PM_recusa(f) for f in (lambda: habilidade.le(E, 'eu', rara), lambda: habilidade.talho(E, 'eu', rara, 'derruba'), lambda: habilidade.talho_chance(E, 'eu', rara, 'derruba'),
                                          lambda: habilidade.penhor(E, 'eu', 'otelo', 'trazer o sal'), lambda: habilidade.penhor(E, 'eu', 'otelo', fecha='cumprida'),
                                          lambda: habilidade.benze(E, 'eu', ['eu']), lambda: fala.praca(E, 'eu', 'medio', 'o sal', 'otelo', so_conta=True),
                                          lambda: fala.praca(E, 'eu', 'medio', 'o sal', 'otelo'))]
            ok['comandos_recusam'] = all(rec) and len(E['turno']['dados']) == nd and len(_evs(E)) == ne
            ok['numeros_campo'] = caca.faro(p) == 0 and manha._passo(p, 'escondido') == manha._passo(p, 'escutar') == 0 and habilidade.passiva(p, 'faro_trilha') == 0
            E = _ermo(); ok['mata'] = caca.picada(E, 'eu', 'mata') == (None, False)
            E = mundo_de_prova(); t = fala.diz_conta(E, fala.conta(E, 'eu', 'otelo', 'medio')); ok['conta_sem_olho'] = 'Avaliador' not in t
            E = _seis_mundo(); cap = []
            for d in (3, 2):
                S = luta.nova([estado.lutador(E, 'eu')], [PCl.gente('Ari')], quieto=True, inicio='perto'); f = S['L'][0]
                S.setdefault('usadas', []).append(f['arma']['item']); S['dureza'] = {'A': d, 'B': d}
                real = teste.rola_cem; teste.rola_cem = lambda E_, o_que, ch, **kw: (cap.append(round(ch, 6)), dict(passou=False))[1]
                try: habilidade.estalo(E, S, f, 'eu')
                finally: teste.rola_cem = real
            ok['estalo'] = cap == [H.ESTALO[3], H.ESTALO[2]]
            _mestre(E, [['pessoa', 'bento', 'habilidade', 'aprende', dict(chave='teima', origem='licao')]])
            c0 = habilidade.chance_copia(E['gente']['eu'], 'teima'); m = habilidade.mao_no(E['gente']['eu'], 'teima'); pede = H.COPIA_PEDE.get(H.HABILIDADES['teima']['teto']); dif = (m - pede) / 2
            ok['copia'] = round(c0, 6) == round(max(H.COPIA['min'], min(H.COPIA['max'], H.COPIA['base'] + (H.COPIA['acima'] * dif if dif > 0 else H.COPIA['abaixo'] * dif))), 6)
            import pessoas
            ok['bencao'] = estado.benzimento(E, E['gente']['eu']) == 0 and not pessoas.ficha(estado.lutador(E, 'eu')).get('benzimento')
    finally: teste.secrets = dado0
    # a mesma cena, por quem não a tem: sem marca, e igual ao lado de Darci com as quinze ou sem nenhuma
    for k in ('ajuste_fino', 'reparo', 'traco_fiel', 'medida_certa', 'avaliador', 'faro_trilha', 'passo_manso', 'picada', 'olho_luta', 'colher_jeito', 'benzimento'):
        rs = []
        for tudo in (False, True):
            _OUTRO['on'] = tudo
            try: c = _cena(k, None)
            finally: _OUTRO['on'] = None
            E = c['E']; st = {x: E[x] for x in estado.ARQS}; st = json.loads(json.dumps(st, default=str)); st['gente']['darci'].pop('habilidades', None)
            st['relogio'].pop('eventos', None)                  # (o contador de eventos: os do Mestre que deram as quinze a Darci)
            rs.append((c.get('txt'), [[e.get('tipo'), e.get('efeitos'), e.get('texto'), e.get('quem'), e.get('onde')] for e in c['ev']], E['turno']['dados'], st, c['m'], c['n']))
        a, b = rs
        ok[f'cena_{k}'] = a[4] == b[4] == 0 and a[5] == b[5] == 0 and json.dumps(a, default=str, sort_keys=True) == json.dumps(b, default=str, sort_keys=True) and bool(a[2] or a[1])
        if ok[f'cena_{k}']: iguais.append(habilidade.nome(k))
    _hb23_dorme(ok)                                         # (o conserto da fase 4) a classe apagada: as nove dormem com ela
    falhas = [k for k, v in ok.items() if not v]
    return [("HB23 NADA MUDA SEM ELAS, AS QUINZE (fase 4): o gancho dá o número de quem não a tem; os comandos (ler, talhar, empenhar, benzer, apregoar) recusam quem não a tem antes de "
             "qualquer dado e de qualquer evento; a mesma cena, feita por quem não a tem, não marca e sai igual (texto, eventos, dados e estado) ao lado de quem tem as quinze no "
             "Grão-Mestre ou de quem não tem nenhuma. (Contra o motor de antes, dado por dado: a HB14 e a HB17.)",
             f"{sum(ok.values())} de {len(ok)} conferências" + (f" (falham: {', '.join(falhas)})" if falhas else '') + f"; as cenas iguais: {len(iguais)} de 11", not falhas)]


# ---------- B0 ----------
def b0(n):
    """B0 A LUTA DE SEMPRE (fase 2): as lutas de hoje, sem habilidade (gente, bichos e magia, ao acaso, com semente fixa), no motor de antes da fase 2 (B0_REF) e no de agora,
    com a escada do medo LIGADA (ela é a regra de hoje desde a 1b): iguais, dado por dado"""
    import provas
    aqui = os.path.dirname(os.path.abspath(__file__)); k = max(200, n // 40); tmp = tempfile.mkdtemp(prefix='m10_b0f2_')
    try:
        raiz = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=aqui, capture_output=True, text=True).stdout.strip()
        arq = subprocess.run(['git', 'archive', B0_REF, 'motor10'], cwd=raiz, capture_output=True)
        if arq.returncode or not raiz: return [('B0 A LUTA DE SEMPRE (fase 2)', f'sem o motor de antes no git ({B0_REF}): não conferido', False)]
        subprocess.run(['tar', '-x', '-C', tmp], input=arq.stdout, check=True)
        script = os.path.join(tmp, 'b0_lutas.py'); open(script, 'w', encoding='utf-8').write(provas._B0_SCRIPT.replace("if hasattr(luta, 'ESCADA'): luta.ESCADA = False\n", ''))
        res = {}
        for nome_, pasta in (('antes', os.path.join(tmp, 'motor10')), ('agora', aqui)):
            sai = os.path.join(tmp, f'{nome_}.json')
            r = subprocess.run([sys.executable, script, pasta, str(k), sai], capture_output=True, text=True)
            if r.returncode: return [('B0 A LUTA DE SEMPRE (fase 2)', f'o motor {nome_} quebrou: {r.stderr[-300:]}', False)]
            res[nome_] = json.load(open(sai, encoding='utf-8'))
        dif = [a['i'] for a, b in zip(res['antes'], res['agora']) if a['h'] != b['h']]
    finally: shutil.rmtree(tmp, ignore_errors=True)
    return [(f'B0 A LUTA DE SEMPRE (fase 2): {k} lutas ao acaso sem habilidade (gente, bichos e magia), no motor de antes da fase 2 ({B0_REF}) e no de agora, com a escada do medo ligada: iguais, dado por dado',
             f'{k - len(dif)} de {k} lutas iguais, linha por linha' + (f'; DIFERENTES: {dif[:10]}' if dif else ''), not dif)]


METAS = (('B0', b0), ('HB1', hb1), ('HB2', hb2), ('HB3', hb3), ('HB4', hb4), ('HB5', hb5), ('HB6', hb6), ('HB7', hb7), ('HB8', hb8), ('HB9', hb9), ('HB10', hb10), ('HB11', hb11),
         ('HB12', hb12), ('HB13', hb13), ('HB14', hb14), ('HB15', hb15), ('HB16', hb16),
         ('HB17', hb17), ('HB18', hb18), ('HB19', hb19), ('HB20', hb20), ('HB21', hb21), ('HB22', hb22), ('HB23', hb23))


def main():
    a = sys.argv[1:]; n = int(a[0]) if a and a[0].isdigit() else 8000
    so = next((x.split('=', 1)[1].split(',') for x in a if x.startswith('so=')), None)
    global HB1_SO; HB1_SO = next((x.split('=', 1)[1].split(',') for x in a if x.startswith('hb1=')), None)
    os.environ['MOTOR10_MUNDO'] = tempfile.mkdtemp(prefix='m10_hab_')          # os mundos de prova: numa pasta de rascunho (nada toca um save de verdade)
    print(f'BANCO DAS HABILIDADES E DA FALA (a parte 2, fase 2: B0, HB1 a HB13, B3; fase 4: HB14 a HB23) · {n} lutas por linha da HB1\n', flush=True)
    ok = tot = 0
    for nome_, f in METAS:
        if so and nome_ not in so: continue
        try: res = f(n)
        except (SystemExit, Exception) as e:
            import traceback; res = [(f'{nome_}', f'A PROVA QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()}', False)]
        for nm, deu, passa in res:
            ok += passa; tot += 1; print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f'\n{ok} de {tot} metas passam.')
    return ok == tot


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
