#!/usr/bin/env python3
"""provas_mare.py — MOTOR 10, A ETAPA DO DIA 310: AS PROVAS DO MUNDO MÁGICO (o contrato: projeto/etapa_310/DESENHO.md, seção 6). O pedido do jogador: "esse save é muito medieval e
pouco mágico, não se tem poção de cura, muitos magos, muitas classes diferentes".

MM1 OS CINCO TRUQUES: cada um muda o número que diz (o sono no chão, a ferida, a carga, a durabilidade, a fome), custa 1 de Mana e nenhum bloco, um por dia, e não entra na luta.
MM2 A MAGIA NA GENTE (20 mundos): 70 a 85% sabem um truque, 17 a 23% sabem magia que serve na luta; ninguém segue tradição sem o que ela pede; as listas de feitiços não são a mesma.
MM3 CADA LUGAR TEM A SUA MAGIA: a benzedeira na vila, a curandeira na aldeia e no posto, a torre, o templo, o alquimista e o encantador na cidade; a gente dos ermos, com querer e aprendiz.
MM4 A POÇÃO DE CURA: em todo lugar de povo; a Incomum nas cidades; comprada a prateleira toda, a aldeia repõe em semanas, e a prata não nasce.
MM5 A MESA DE QUALQUER LUGAR mostra a poção, quem faz truque, quem ensina e classes diferentes (o pedido, ao pé da letra), e não cresce mais que o combinado.
MM6 OS RIVAIS: os quarenta têm as quatro tradições; o novato que chega a cada estação também; a prata dele sai do lugar; a notícia diz a magia quando ela decidiu.
MM7 OS CINCO BERÇOS NOVOS: a letra dos seis de antes não muda; cada um nasce inteiro, com a tradição que pode lançar, o foco em uso, a soma 340 e o fio.
MM8 A MARÉ: num mundo de antes (e numa CÓPIA do save do jogador), a entrada devolve os eventos; aplicados, o mundo tem os percentuais do mundo novo, a prata é a mesma, o estado é inteiro, quem o
    personagem conhece segue quem era, e a segunda vez recusa.
MM9 O GANCHO DAS ARTES: sem Arte no catálogo ninguém ganha nenhuma; com ela (`arte=True`), uma parte dos rivais de arma a sabe, só quem tem a mão que o porte pede, e conta como magia de luta.
MM10 QUEM O PERSONAGEM MORTO CONHECIA (a revisão da etapa): quem tratou com um personagem do jogador que já morreu segue com a classe que tinha; quem só ouviu falar dele troca como os outros.
MM11 A ENTRADA DA ETAPA NO SAVE (a revisão da etapa): o mundo novo nasce com o marco, e o `ver` e a `entrada` dizem o mesmo; o segredo do Mestre fica fora dos fatos do RETOMAR; a coletora no feminino.
Uso: python3 provas_mare.py [N]      (N: quantos mundos na MM2, até 20)
"""
import contextlib, copy, io, os, re, shutil, sys, tempfile
import tabelas as T
import tabelas_mundo as M
import tabelas_magia_mundo as W
import tabelas_regiao as R
import tabelas_povos as TP
import tabelas_classes as TC
import estado, mare, vila_teste
import magia_mundo as MM

AQUI = os.path.dirname(os.path.abspath(__file__))
MESA_LINHAS = 2600          # quanto a parte da magia na MESA ("A magia daqui") pode ter, em bytes, no lugar mais cheio de magia


def sn(x): return 'sim' if x else 'NÃO'
def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def pc(a, b): return 100 * a / max(1, b)


@contextlib.contextmanager
def rascunho():
    d = tempfile.mkdtemp(prefix='m10_mare_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        os.environ.pop('MOTOR10_MUNDO', None)
        if velho is not None: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


_MUNDOS = {}
def mundo(s=1):
    import gera
    if s not in _MUNDOS: _MUNDOS[s] = quieto(gera.mundo, s)[0]
    return copy.deepcopy(_MUNDOS[s])


def prata(E):
    """toda a prata do mundo: a bolsa de cada um, o caixa de cada lugar, a carga de quem anda e o que estiver no chão"""
    return sum(p.get('moedas') or 0 for p in E['gente'].values() if isinstance(p, dict)) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values() if isinstance(l, dict)) \
        + sum((l.get('chao') or {}).get('prata', 0) for l in E['lugares'].values() if isinstance(l, dict) and isinstance(l.get('chao'), dict))


def _vivos(E): return [(k, p) for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador')]
def _povo(E): return [k for k, l in E['lugares'].items() if l.get('pop')]


# ---------- MM1 OS TRUQUES ----------
def mm1():
    import ato
    R_ = {}; mana = lambda E: estado.mana(E['gente']['eu'])
    def base():
        E = vila_teste.cria('guerreiro', semente=1)
        estado.aplica(E, 'mestre', [['pessoa', 'eu', 'feitico', 'aprende', f] for f in T.TRUQUES], texto='prova'); return E
    # acender: dormir no chão com o fogo descansa como a cama
    def dorme(fogo):
        E = base(); estado.aplica(E, 'mestre', [['pessoa', 'eu', 'sono', 'soma', 14], ['pessoa', 'eu', 'cansaco', 'soma', 14]], texto='prova')
        t0 = estado.agora(E); m0 = mana(E)
        if fogo: quieto(MM.lancar, E, 'eu', 'acender')
        gasto = m0 - mana(E); parado = estado.agora(E) == t0; quieto(ato.dormir, E, 'eu', 1, chao=True)
        c = E['gente']['eu']['corpo']; return c['sono'], c['cansaco'], gasto, parado
    a, b = dorme(False), dorme(True); R_[f'acender: um bloco no chão, o sono fica em {b[0]} em vez de {a[0]} e o cansaço em {b[1]} em vez de {a[1]}'] = b[0] < a[0] and b[1] < a[1] and b[2] == 1 and b[3]
    # benzedura
    E = base(); estado.aplica(E, 'mestre', [['ferida', 'eu', 'abre', 'braços', False]], texto='prova'); antes = copy.deepcopy(E['gente']['eu']['feridas']); quieto(MM.lancar, E, 'eu', 'benzedura'); dep = E['gente']['eu']['feridas']
    R_['benzedura: a ferida leve anda meio dia de repouso'] = dep != antes; R_['a segunda no dia recusa'] = 'um por dia' in (recusa(MM.lancar, E, 'eu', 'benzedura') or '')
    # conservar
    E = base(); estado.aplica(E, 'mestre', [['pessoa', 'eu', 'carga.comida', 'soma', 3], ['pessoa', 'eu', 'fome', 'soma', 6]], texto='prova'); quieto(MM.lancar, E, 'eu', 'conservar'); c0 = E['gente']['eu']['carga']['comida']
    quieto(ato.comer, E, 'eu', da_carga=True); c1 = E['gente']['eu']['carga'].get('comida', 0)
    estado.aplica(E, 'mestre', [['pessoa', 'eu', 'fome', 'soma', 6]], texto='prova'); quieto(ato.comer, E, 'eu', da_carga=True)
    c2 = E['gente']['eu']['carga'].get('comida', 0); R_['conservar: a primeira refeição da carga não gasta, a segunda gasta'] = c1 == c0 and c2 == c0 - 1
    # remendar
    E = base(); iid = next(i for i, it in E['itens']['itens'].items() if it.get('dono') == 'eu' and it.get('uso') == 'arma'); estado.aplica(E, 'mestre', [['item', iid, 'dur', 'soma', -5]], texto='prova')
    d0 = E['itens']['itens'][iid]['dur'][0]; quieto(MM.lancar, E, 'eu', 'remendar', alvo=iid); d1 = E['itens']['itens'][iid]['dur'][0]; R_[f'remendar: {d0} → {d1} de durabilidade'] = d1 == d0 + W.TRUQUES['remendar']['dur']
    # aquietar
    E = base(); estado.aplica(E, 'mestre', [['pessoa', 'eu', 'fome', 'soma', 4]], texto='prova'); f0 = E['gente']['eu']['corpo']['fome']; quieto(MM.lancar, E, 'eu', 'aquietar'); f1 = E['gente']['eu']['corpo']['fome']
    R_['aquietar: a fome cai'] = f1 < f0
    P = estado.valida(E); R_['o estado fica inteiro'] = not P
    fs = estado.lutador(E, 'eu').get('feiticos') or []; R_['nenhum truque da casa vai à ficha da luta'] = not any(f in T.TRUQUES for f in fs)
    # pago a outra pessoa
    q = next(k for k, p in _vivos(E) if p['lugar'] == E['gente']['eu']['lugar']); estado.aplica(E, 'mestre', [['pessoa', q, 'feitico', 'aprende', 'remendar'], ['item', iid, 'dur', 'soma', -5], ['pessoa', 'eu', 'moedas', 'soma', 5]], texto='prova')
    m0 = E['gente']['eu']['moedas']; tot = prata(E); quieto(MM.lancar, E, q, 'remendar', alvo=iid); R_['pago a outra pessoa, custa 1 de prata, e a prata fecha'] = m0 - E['gente']['eu']['moedas'] == W.SERVICO['truque'] and prata(E) == tot
    # quem ensina: um truque em poucos blocos
    E = vila_teste.cria('guerreiro', semente=1); q = next(k for k, p in _vivos(E) if p['lugar'] == E['gente']['eu']['lugar']); estado.aplica(E, 'mestre', [['pessoa', q, 'feitico', 'aprende', 'acender'], ['pessoa', 'eu', 'moedas', 'soma', 200]], texto='prova')
    n = 0
    while 'acender' not in (E['gente']['eu'].get('feiticos') or []) and n < 12:
        r = recusa(MM.estudar, E, 'eu', 'acender', {'com': q}, 1); n += 1
        if r or ato.jornada(E, q) >= M.JORNADA: quieto(ato.dormir, E, 'eu', 2)
    R_['qualquer um que saiba ensina o truque (o guerreiro aprendeu)'] = 'acender' in (E['gente']['eu'].get('feiticos') or [])
    return ('MM1 OS CINCO TRUQUES', ' · '.join(f'{k}: {sn(v)}' for k, v in R_.items()), all(R_.values()))


# ---------- MM2 A MAGIA NA GENTE ----------
def mm2(n):
    N = tr = lu = mes = 0; torto = []; listas = {}; faixa = []; tot = 0
    sem = range(1, max(5, min(20, n)) + 1)
    for s in sem:
        E = mundo(s); c = mare.conta(E); N += c['n']; tr += c['truque']; lu += c['luta'] - c['mestre']; mes += c['mestre']; faixa.append((pc(c['truque'], c['n']), pc(c['luta'] - c['mestre'], c['n'])))
        if estado.valida(E): torto.append(f'mundo {s}: {estado.valida(E)[0]}')
        for k, p in _vivos(E):
            t = p.get('tradicao')
            if t and MM.poder(E, p, t): torto.append(f"{p['nome']} ({p['papel']}, {t}): {MM.poder(E, p, t)}")
            if t:
                tot += 1; L = tuple(f for f in p['feiticos'] if T.FEITICOS[f]['grau'] >= 1); listas.setdefault((t, (p.get('maestria') or {}).get(t)), set()).add(L)
                if any(T.FEITICOS[f]['de'] not in (t, 'todas') for f in p['feiticos']): torto.append(f"{p['nome']} sabe feitiço de outra tradição")
    var = {k: len(v) for k, v in listas.items() if k[1] == 4}
    ok = 70 <= pc(tr, N) <= 85 and 17 <= pc(lu, N) <= 23 and all(66 <= a <= 88 and 15.5 <= b <= 25 for a, b in faixa) and pc(mes, N) <= 11 and not torto and len(var) == 4 and min(var.values()) >= 4
    return ('MM2 A MAGIA NA GENTE', f"{len(faixa)} mundos, {N} pessoas: {pc(tr, N):.0f}% sabem um truque (por mundo, de {min(a for a, _ in faixa):.0f} a {max(a for a, _ in faixa):.0f}%), {pc(lu, N):.1f}% sabem magia que serve na luta "
            f"(de {min(b for _, b in faixa):.1f} a {max(b for _, b in faixa):.1f}%), e fora dessa conta {pc(mes, N):.1f}% são o mestre de uma Arte (11 ou menos); {tot} seguem uma tradição, sem o que ela pede: {len(torto)}" + (f" ({torto[0]})" if torto else '')
            + f"; listas de feitiços diferentes na mão de Treinado: {', '.join(f'{k[0]} {v}' for k, v in sorted(var.items()))}", ok)


# ---------- MM3 CADA LUGAR ----------
def mm3():
    falta = []; ermo = []
    for s in (1, 2, 3, 4, 5):
        E = mundo(s); L = E['lugares']; aqui = lambda lid, *ps: [p for _, p in _vivos(E) if p['lugar'] == lid and p.get('papel') in ps]
        for lid in _povo(E):
            t = L[lid]['tipo']; n = L[lid]['nome']
            if t == 'vila' and not any(p.get('tradicao') in ('fé', 'verde') for p in aqui(lid, 'benzedeira')): falta.append(f'{n} sem benzedeira')
            if t in ('aldeia', 'posto') and not aqui(lid, 'curandeiro'): falta.append(f'{n} sem curandeira')
            if t in R.TORRE:
                mg = [k for k, p in _vivos(E) if p['lugar'] == lid and p.get('papel') == 'mago']; ap = max((sum(1 for x in (E['gente'][m].get('lacos') or {}).values() if x == 'aprendiz') for m in mg), default=0)
                if ap < 2 or len(aqui(lid, 'sacerdote')) < 2 or not aqui(lid, 'alquimista') or not aqui(lid, 'encantador'): falta.append(f'{n} ({t}): torre com {ap} aprendizes, {len(aqui(lid, "sacerdote"))} sacerdotes, '
                                                                                                                            f'{len(aqui(lid, "alquimista"))} alquimista, {len(aqui(lid, "encantador"))} encantador')
        for papel, q, _ in R.MAGIA_ERMO:
            es = [(k, p) for k, p in _vivos(E) if p.get('papel') == papel]
            bons = [k for k, p in es if (p.get('querer') or {}).get('o_que') and 'aprendiz' in (p.get('lacos') or {}).values()]
            ermo.append(len(bons)); falta += [f'mundo {s}: {len(bons)} {papel} com querer e aprendiz'] if len(bons) < q else []
    return ('MM3 CADA LUGAR TEM A SUA MAGIA', f"em 5 mundos ({sum(len(_povo(mundo(s))) for s in (1, 2, 3, 4, 5))} lugares de povo), o que falta: {'; '.join(falta[:4]) or 'nada'}; a gente dos ermos com querer e aprendiz: de {min(ermo)} a {max(ermo)} druidas e bruxas de cada por mundo", not falta)


# ---------- MM4 A POÇÃO ----------
def mm4():
    import mercado
    sem = []; inc = []; ald = []; precos = {'grande': [], 'miúdo': []}
    for s in (1, 2, 3, 4, 5):
        E = mundo(s)
        for lid in _povo(E):
            l = E['lugares'][lid]; q = l['estoque'].get('cura:0', 0)
            if q < 1 or not (l.get('produz') or {}).get('cura:0'): sem.append(l['nome'])
            if l['tipo'] in ('aldeia', 'posto'): ald.append(q)
            if l['tipo'] in ('cidade', 'capital') and l['estoque'].get('cura:1', 0) < 1: inc.append(l['nome'])
            precos['miúdo' if l['tipo'] in ('aldeia', 'posto') else 'grande'].append(mercado.custa(E, lid, 'cura:0', 1, None))
    E = mundo(2); vazias = [k for k in _povo(E) if E['lugares'][k]['tipo'] in ('aldeia', 'posto')]; tot = prata(E); voltas = {}
    estado.aplica(E, 'mestre', [['estoque', k, 'cura:0', 'soma', -E['lugares'][k]['estoque']['cura:0']] for k in vazias], texto='alguém comprou tudo')
    for dias in range(1, 121):
        E['relogio']['dia'] += 1; mercado.virada(E)
        for k in vazias:
            if k not in voltas and E['lugares'][k]['estoque'].get('cura:0', 0) >= 1: voltas[k] = dias
    fica = [sum(1 for k in _povo(E) if E['lugares'][k]['estoque'].get('cura:0', 0) >= 1), len(_povo(E))]
    ok = not sem and not inc and min(ald) >= 2 and max(ald) <= 4 and len(voltas) == len(vazias) and 3 <= sorted(voltas.values())[len(voltas) // 2] <= 30 and fica[0] >= fica[1] - 1 and prata(E) == tot and all(6 <= x <= 9 for x in precos['grande']) and all(4 <= x <= 9 for x in precos['miúdo'])
    return ('MM4 A POÇÃO DE CURA', f"em 5 mundos, lugares de povo sem cura Comum ou sem quem a reponha: {len(sem)}; a aldeia e o posto guardam de {min(ald):g} a {max(ald):g}; cidades sem a Incomum: {len(inc)}; no balcão, uma custa de {min(precos['grande'])} a {max(precos['grande'])} na vila e na cidade, de {min(precos['miúdo'])} a {max(precos['miúdo'])} na aldeia e no posto; "
            f"compradas todas as das {len(vazias)} aldeias e postos, a primeira volta em {min(voltas.values(), default=0)} a {max(voltas.values(), default=0)} dias ({len(voltas)} repuseram); 120 dias depois, {fica[0]} de {fica[1]} lugares têm cura na prateleira; a prata não mudou: {sn(prata(E) == tot)}", ok)


# ---------- MM5 A MESA ----------
def mm5():
    import cria, turno
    ruim = []; tams = []; vistos = 0
    for s in (1, 2, 3):
        E = mundo(s); quieto(cria.nasce, E, 'humano', 0, 'forja', 'Prova')
        for lid in _povo(E):
            G = copy.deepcopy(E); G['gente']['eu']['lugar'] = lid; txt = turno.mesa(G).split('## SÓ O MESTRE')[0]; vistos += 1
            parte = txt[txt.index('## A magia daqui'):] if '## A magia daqui' in txt else ''; parte = parte.split('\n\n')[0]; tams.append(len(parte.encode()))
            quem = next((x for x in txt.splitlines() if x.startswith('Quem está aqui')), ''); cls = {n for n in (_classe(G, k) for k, p in _vivos(G) if p['lugar'] == lid) if n and n in quem}
            falta = [o for o, tem in (('poção', bool(re.search(r'poção (de [^·;]*?, )?de cura', txt))), ('truque', 'um truque da casa' in parte or 'ensina a' in parte), ('ensina', 'ensina' in parte), ('classes', len(cls) >= 2)) if not tem]
            if falta: ruim.append(f"{G['lugares'][lid]['nome']} ({G['lugares'][lid]['tipo']}): sem {', '.join(falta)}")
    return ('MM5 A MESA DE QUALQUER LUGAR', f"{vistos} lugares de povo em 3 mundos: a poção de cura, quem faz truque, quem ensina e duas classes diferentes ou mais à vista; o que falta: {'; '.join(ruim[:3]) or 'nada'}; "
            f"a parte da magia tem de {min(tams)} a {max(tams)} bytes (o teto: {MESA_LINHAS})", not ruim and max(tams) <= MESA_LINHAS)


def _classe(E, k):
    import gente
    return gente.oficio_visto(dict(classe=E['gente'][k].get('classe'))) if E['gente'][k].get('classe') else ''


# ---------- MM6 OS RIVAIS ----------
def mm6():
    import rivais, nomes
    trs = {}; n40 = []
    for s in (1, 2, 3, 4, 5):
        E = mundo(s); rv = [p for p in (E['gente'][k] for k in rivais.rivais(E))]; n40.append(len(rv)); mg = [p for p in rv if p.get('tradicao')]; trs[s] = (len(mg), len({p['tradicao'] for p in mg}))
    E = mundo(1); tot = prata(E); novos = []; mortos = 0
    for est in range(12):                                   # três anos de estações, com oito rivais mortos em cada uma: quem chega
        ks = sorted(k for k in rivais.rivais(E))[:8]
        for k in ks: E['gente'][k]['estado'] = 'morto'; mortos += 1
        E['relogio']['dia'] += M.ESTACAO; antes = set(E['gente']); rivais.novos(E); novos += [k for k in E['gente'] if k not in antes]
    G = [E['gente'][k] for k in novos]; mg = [p for p in G if p.get('tradicao')]; cl = {(p.get('classe') or {}).get('chave') for p in G} - {None}
    foco = all(any(it.get('dono') == k and it.get('uso') == 'foco' and it.get('forma') == R.FOCO_DE[E['gente'][k]['tradicao']] for it in E['itens']['itens'].values()) for k in novos if E['gente'][k].get('tradicao'))
    lanca = all(not MM.poder(E, p, p['tradicao']) for p in mg); P = [x for x in estado.valida(E) if 'morto' not in x and 'morreu' not in x and 'morte' not in x]
    # a notícia
    E2 = mundo(1); a = next(k for k in rivais.rivais(E2) if E2['gente'][k].get('tradicao') == 'arcano'); b = next(k for k in rivais.rivais(E2) if not E2['gente'][k].get('tradicao')); na, nb = rivais._magia_diz(E2, a), rivais._magia_diz(E2, b)
    # a peça do núcleo: quem luta pelo foco manda fazer um foco, não uma espada (o mesmo ferreiro, a mesma lei: MU3)
    import itens
    cap = next(k for k, l in E2['lugares'].items() if l['tipo'] == 'capital'); p2 = prata(E2); obras = []
    for i in range(12):
        estado.aplica(E2, 'mestre', [['item', 'nasce', itens.item('nucleo', 3, 'núcleo de prova', dono=a, de='serpe')]], texto='prova'); nid = f"i{E2['itens']['seq']:04d}"; s1 = E2['itens']['seq']
        E2['relogio']['dia'] += 1; rivais._r_forja(E2, a, [a], dict(o_que='forja', alvo=nid)); obras += [E2['itens']['itens'][f'i{s1 + 1:04d}']] if E2['itens']['seq'] > s1 else []
    uso = [it for it in E2['itens']['itens'].values() if it.get('dono') == a and it.get('uso') == 'foco']; peca = bool(obras) and all(it['tipo'] == 'foco' and it.get('forma') == 'cajado' for it in obras) and len(uso) == 1 and uso[0]['id'] == obras[-1]['id'] \
        and prata(E2) == p2 and not estado.valida(E2)
    ok = peca and all(x == 40 for x in n40) and all(10 <= a_ <= 16 and b_ == 4 for a_, b_ in trs.values()) and len(novos) >= 20 and 0.1 <= len(mg) / len(novos) <= 0.55 and len({p['tradicao'] for p in mg}) >= 3 and len(cl) >= 5 \
        and all(p.get('classe') for p in G) and foco and lanca and prata(E) == tot and not P and 'a magia decidiu' in na and nb == ''
    return ('MM6 OS RIVAIS', f"os 40 de cada mundo têm de {min(a_ for a_, _ in trs.values())} a {max(a_ for a_, _ in trs.values())} de magia, das quatro tradições; em 12 estações chegaram {len(novos)}: {len(mg)} de magia "
            f"({', '.join(sorted({p['tradicao'] for p in mg}))}), {len(cl)} classes, o foco certo em uso: {sn(foco)}, podem lançar: {sn(lanca)}, a prata do mundo não mudou: {sn(prata(E) == tot)}; a notícia do mago diz \"{na.strip('; ')}\", a do guerreiro, nada: {sn(nb == '')}; o núcleo do mago vira foco ({len(obras)} de 12 obras), e a prata fecha: {sn(peca)}"
            + (f' · {P[0]}' if P else ''), ok)


# ---------- MM7 OS BERÇOS ----------
ANTIGOS = ['forja', 'caça', 'guarda', 'mercador', 'templo', 'nobre']
NOVOS = {'torre': 'arcano', 'bruxa': 'pacto', 'druida': 'verde', 'botica': None, 'rua': None}


def mm7():
    import cria, fio, atributos, talento
    L = []; ok = [b['molde'] for b in cria.bercos(mundo(1))] == ANTIGOS + list(NOVOS)
    L.append(f"a letra dos seis de antes não mudou, e os cinco novos vêm depois: {sn(ok)}")
    for i, (molde, trad) in enumerate(NOVOS.items()):
        certo = True
        for povo in (POVOS_[(i * 2) % len(POVOS_)], POVOS_[(i * 2 + 1) % len(POVOS_)]):
            E = mundo(1 + i); bs = cria.bercos(E); k = [b['molde'] for b in bs].index(molde); tot = prata(E); quieto(cria.nasce, E, povo, k, 'arcano', 'Prova'); p = E['gente']['eu']; b = R.BERCOS[molde]
            c = (estado.valida(E) == [] and prata(E) == tot and p.get('tradicao') == trad and sum(b[3].values()) == 340 and fio.berco(E, p) == molde and atributos.papel_de(p) == b[0] and b[0] in __import__('tabelas_atributos').PAPEL
                 and all(x in p['maestria'] for x in cria._da_build(molde, cria.TB.BUILDS[molde][0])[1]) and (not trad or (MM.poder(E, p, trad) is None and any(it.get('dono') == 'eu' and it.get('uso') == 'foco' and it.get('forma') == R.FOCO_DE[trad] for it in E['itens']['itens'].values())
                                                                        and all(talento.mao_no(p, trad) >= __import__('tabelas_magia').MAO[T.FEITICOS[f]['grau']] for f in p['feiticos'])
                                                                        and {T.FEITICOS[f]['grau'] for f in p['feiticos']} == {0, 1})) and bs[k]['chefe'] in p['lacos'] and E['gente'][bs[k]['chefe']]['lacos'].get('eu') == 'aprendiz' and not p.get('casa'))
            certo = certo and c
        ok = ok and certo; L.append(f"{molde}: {sn(certo)}")
    ini = [b[2][:30] for b in R.BERCOS.values()]; ok = ok and len(set(ini)) == len(ini)
    return ('MM7 OS CINCO BERÇOS NOVOS', ' · '.join(L), ok)


POVOS_ = list(TP.POVOS)


# ---------- MM8 A MARÉ ----------
def _velho(s):
    """um mundo de antes da Maré: o gerador sem o passo da magia (os truques, a gente nova, a panela) e com as vilas sem botica"""
    import gera
    cls = next(c for c in vars(gera).values() if isinstance(c, type) and hasattr(c, 'magia')); f = cls.magia
    try: cls.magia = lambda self: None; E = quieto(gera.mundo, s)[0]
    finally: cls.magia = f
    return E


def _entra(E):
    """aplica a entrada em E e mede: dict com o que mudou"""
    import turno
    J = {k for k, p in E['gente'].items() if p.get('jogador')}; tot = prata(E); antes = copy.deepcopy(E); m0 = len(turno.mesa(E).encode()); con = [k for k, p in _vivos(E) if mare.conhece(E, p)]
    ev = quieto(mare.efeitos_entrada_magia, E); puro = E == antes
    for tipo, ef, txt in ev: estado.aplica(E, tipo, copy.deepcopy(ef), texto=txt)
    fixo = lambda p: {c: p.get(c) for c in ('nome', 'nivel', 'papel', 'lugar', 'talento', 'atributos', 'maestria', 'moedas', 'lacos', 'casa', 'povo', 'idade')}
    mesma = all(fixo(E['gente'][k]) == fixo(antes['gente'][k]) or set(E['gente'][k].get('lacos') or {}) > set(antes['gente'][k].get('lacos') or {}) for k, p in _vivos(antes))
    conhecidos = all((antes['gente'][k].get('classe') or {}).get('chave') in (None, (E['gente'][k].get('classe') or {}).get('chave')) and set(antes['gente'][k].get('feiticos') or []) <= set(E['gente'][k].get('feiticos') or []) for k in con)
    c = mare.conta(E); G = [p for _, p in _vivos(E)]; cl = {}; [cl.__setitem__(p['classe']['chave'], cl.get(p['classe']['chave'], 0) + 1) for p in G if isinstance(p.get('classe'), dict)]
    rar = {r: pc(sum(v for k, v in cl.items() if TC.raridade(k) == r), len(G)) for r in ('Comum', 'Incomum', 'Rara', 'Épica')}; rar['sem'] = 100 - pc(sum(cl.values()), len(G))
    sem_cura = [E['lugares'][k]['nome'] for k in _povo(E) if E['lugares'][k]['estoque'].get('cura:0', 0) < 1]
    ouviu = [n for n in (E['mundo'].get('noticias') or {}).values() if 'maré' in (n.get('tags') or [])]
    return dict(puro=puro, P=estado.valida(E), prata=prata(E) == tot, truque=pc(c['truque'], c['n']), luta=pc(c['luta'] - c['mestre'], c['n']), nomes=len(cl), topo=pc(max(cl.values()), sum(cl.values())), rar=rar, mesa=len(turno.mesa(E).encode()) - m0,
                duas=recusa(mare.efeitos_entrada_magia, E) or '', n=(len(_vivos(antes)), len(G)), sem_cura=sem_cura, noticia=bool(ouviu) and set(_povo(E)) <= set(ouviu[0]['chegou']), mesma=mesma, conhecidos=conhecidos, con=len(con),
                eventos=len(ev), publico=[t for tipo, _, t in ev if tipo not in ('gera', 'mestre')], jog={k for k, p in E['gente'].items() if p.get('jogador')} == J)


def _bom(d, cheio=True):
    """o que a Maré tem de deixar; `cheio`: o save (as metas todas, e as faixas do contrato); sem ele, um mundo só de prova, com a folga por mundo da MM2"""
    r = d['rar']; lo, hi = (17, 23) if cheio else (15.5, 25)
    return (d['puro'] and not d['P'] and d['prata'] and (70 if cheio else 66) <= d['truque'] <= (85 if cheio else 88) and lo <= d['luta'] <= hi and 'não roda duas vezes' in d['duas'] and not d['sem_cura'] and d['noticia'] and d['mesma'] and d['conhecidos'] and d['jog'] and d['mesa'] <= 2500
            and (not cheio or (d['nomes'] >= 55 and d['topo'] <= 8 and 15 <= r['sem'] <= 30 and 40 <= r['Comum'] <= 60 and 15 <= r['Incomum'] <= 28 and 4 <= r['Rara'] <= 12 and 0.4 <= r['Épica'] <= 3)))


def _diz(nome, d):
    r = d['rar']
    return (f"{nome}: de {d['n'][0]} para {d['n'][1]} pessoas; {d['truque']:.0f}% com truque, {d['luta']:.1f}% com magia de luta; sem classe {r['sem']:.0f}%, Comum {r['Comum']:.0f}, Incomum {r['Incomum']:.0f}, Rara {r['Rara']:.1f}, Épica {r['Épica']:.1f}; "
            f"{d['nomes']} nomes de classe, a mais comum {d['topo']:.0f}%; a MESA {d['mesa']:+d} bytes; a prata igual: {sn(d['prata'])}; inteiro: {sn(not d['P'])}{' (' + d['P'][0] + ')' if d['P'] else ''}; sem poção: {len(d['sem_cura'])}; "
            f"todos ouviram: {sn(d['noticia'])}; os {d['con']} que o personagem conhece seguem quem eram: {sn(d['conhecidos'] and d['mesma'])}; a segunda vez recusa: {sn('não roda duas vezes' in d['duas'])}")


def mm8():
    import cria, gente
    L = []; ok = True
    for s in (3, 6):                                        # o mundo de antes, com um personagem que tem família e conhecidos
        E = _velho(s); quieto(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q = next(k for k, p in _vivos(E) if p.get('classe') and k not in (E['gente']['eu'].get('lacos') or {}))
        estado.aplica(E, 'mestre', gente.lembra(E, q, 'eu', 'tirou a minha carroça da lama', 3), texto='prova'); d = _entra(E); ok = ok and _bom(d, cheio=False); L.append(_diz(f'o mundo de antes, semente {s}', d))
    src = os.path.join(AQUI, 'mundo')
    if os.path.exists(os.path.join(src, 'relogio.json')):
        with rascunho() as d_:
            shutil.copytree(src, d_, dirs_exist_ok=True); E = estado.carrega()
            if mare.vale(E):                                # o save que já teve a Maré (o Mestre a rodou): mede-se só a recusa e o estado
                r = recusa(mare.efeitos_entrada_magia, E) or ''; ok = ok and 'não roda duas vezes' in r and not estado.valida(E); L.append(f"o save (a Maré já subiu nele): a entrada recusa: {sn('não roda duas vezes' in r)}; inteiro: {sn(not estado.valida(E))}")
            else:
                d = _entra(E); estado.grava(E); volta = estado.valida(estado.carrega()) == []; ok = ok and _bom(d) and volta; L.append(_diz('uma CÓPIA do save', d) + f"; gravado e aberto de novo, inteiro: {sn(volta)}")
    return ('MM8 A MARÉ', ' · '.join(L), ok)


# ---------- MM9 O GANCHO DAS ARTES ----------
def mm9():
    import talento, tabelas_habilidades as H
    vazio = not mare.artes_do_catalogo(); antes = dict(H.HABILIDADES); sem = [k for k, p in _vivos(mundo(1)) if mare.arte_de(p)] if vazio else []
    dada = rv = torto = luta = 0; P = []
    try:
        if vazio:                                           # um catálogo de prova: uma Arte pequena e uma grande em cada caminho de arma
            molde = next(h for h in H.HABILIDADES.values() if h.get('campo') == 'batalhar' and 'Me' in (h.get('origens') or ()))
            for c in ('fio', 'haste', 'peso', 'tiro'):
                for porte in ('pequena', 'grande'): H.HABILIDADES[f'arte_prova_{c}_{porte}'] = dict(molde, nome=f'a Arte de prova do {c}', caminho=c, origens=('Me', 'Li', 'Lv'), arte=True, porte=porte)
        for s in range(1, 7):
            E = mundo(s)
            for k, p in _vivos(E):
                if vazio:
                    ef = mare.arte(E, k, p)
                    if ef: estado.aplica(E, 'gera', ef, texto='prova'); p = E['gente'][k]
                rv += bool(p.get('rival') and not p.get('tradicao')); As = [a for a in mare.arte_de(p) if (p['habilidades'][a] or {}).get('origem') != 'arvore' and (p.get('rival') or (p['habilidades'][a] or {}).get('origem') != 'mestre')]      # (o mestre da Arte é outro sorteio: mestres.py)
                if not As: continue
                dada += 1; luta += mare.sabe_luta(p); torto += not p.get('rival') or bool(p.get('tradicao')) or any(talento.mao_no(p, H.HABILIDADES[a]['caminho']) < W.ARTE_MAO.get(H.HABILIDADES[a].get('porte'), 6) for a in As)
            P += estado.valida(E)
    finally: H.HABILIDADES.clear(); H.HABILIDADES.update(antes)
    fr = 100 * W.ARTE_FRACAO; ok = not sem and dada and not torto and not P and luta == dada and fr / 3 <= pc(dada, rv) <= 2 * fr
    return ('MM9 O GANCHO DAS ARTES', (f'o catálogo de hoje não tem Arte, e ninguém sabe nenhuma: {sn(not sem)}; com oito de prova, ' if vazio else f'o catálogo tem {len(mare.artes_do_catalogo())} Artes: ') + f"em 6 mundos {dada} de {rv} rivais de arma sabem uma ({pc(dada, rv):.0f}%; "
            f"a conta: {fr:.0f}%), fora da mão que ela pede: {torto}; contam como magia de luta: {sn(luta == dada)}; o estado inteiro: {sn(not P)}{' (' + P[0] + ')' if P else ''}", bool(ok))


# ---------- MM10 QUEM O PERSONAGEM MORTO CONHECIA (a revisão da etapa do Dia 310) ----------
def mm10():
    import cria, gente
    L = []; ok = True; cl = lambda E, k: (E['gente'][k].get('classe') or {}).get('chave')
    def morre_e_entra(E, tratou=(), ouviu=()):
        """o primeiro personagem tratou com uns, e outros só ouviram falar dele; ele morre e deixa a cadeira, nasce outro, e a Maré sobe"""
        for k in tratou: estado.aplica(E, 'mestre', gente.lembra(E, k, 'eu', 'tirou a minha carroça da lama', 3), texto='prova')
        for k in ouviu: estado.aplica(E, 'mestre', gente.lembra(E, k, 'eu', 'ouviu falar de Prova, que matou o lobo da estrada', 1), texto='prova')
        estado.aplica(E, 'mestre', [['pessoa', 'eu', 'estado', 'poe', 'morto']], texto='prova'); cria._deixa_cadeira(E, ['eu']); quieto(cria.nasce, E, 'humano', 0, 'fio', 'Outra')
        for tipo, ef, txt in quieto(mare.efeitos_entrada_magia, E): estado.aplica(E, tipo, copy.deepcopy(ef), texto=txt)
        return E
    for s in (3, 6):
        E0 = _velho(s); quieto(cria.nasce, E0, 'humano', 2, 'fio', 'Prova'); R0 = morre_e_entra(copy.deepcopy(E0))
        troca = [k for k, p in _vivos(E0) if cl(E0, k) and cl(R0, k) != cl(E0, k) and 'eu' not in (p.get('lacos') or {})]      # quem a Maré troca de classe quando ninguém o conhece
        if len(troca) < 4: ok = False; L.append(f'semente {s}: a Maré só trocou a classe de {len(troca)}: nada a medir'); continue
        a, b = troca[:2], troca[2:4]; R1 = morre_e_entra(copy.deepcopy(E0), a, b)
        guardou = all(cl(R1, k) == cl(E0, k) and set(E0['gente'][k].get('feiticos') or []) <= set(R1['gente'][k].get('feiticos') or []) for k in a); boato = all(cl(R1, k) != cl(E0, k) for k in b)
        inteiro = not estado.valida(R1) and estado.eu(R1) == 'eu_2'; ok = ok and guardou and boato and inteiro
        L.append(f"semente {s}: a Maré trocava a classe de {len(troca)}; os 2 que trataram com o personagem MORTO seguem com a classe que tinham: {sn(guardou)}; os 2 que só ouviram falar dele trocam como os outros: {sn(boato)}; inteiro: {sn(inteiro)}")
    return ('MM10 QUEM O PERSONAGEM MORTO CONHECIA SEGUE QUEM ERA (a guarda da Maré vale para todo personagem do jogador, o de agora e os que morreram; o boato não conta)', ' · '.join(L), ok)


# ---------- MM11 A ENTRADA DA ETAPA: o marco, o segredo fora dos fatos, a coletora no feminino ----------
def mm11():
    import cria, etapa310, turno, contrato, gente, tabelas_mercado as C
    R_ = {}; diz = lambda E: etapa310.ver(E).split('\n')[0]
    E = mundo(1); R_['o mundo do gera nasce com o marco da etapa e o da Maré'] = etapa310.vale(E) and mare.vale(E)
    R_['nele, o `ver` diz que a etapa vale e a `entrada` recusa por isso'] = 'vale neste save' in diz(E) and 'já vale' in (recusa(etapa310.entrada, E) or '')
    with rascunho() as d:                                   # o primeiro turno fechado do mundo novo: nele ninguém rodou entrada nenhuma (as coletoras são o gerador a fazer o mundo)
        G = mundo(1)
        for x in ('Ficar ou partir?', 'De manhã?'): quieto(turno.pergunta, G, x, ['a=sim', 'b=não'])
        quieto(estado.grava, G); quantas = sum(1 for e in turno._eventos_desde(0) if turno.da_entrada(e)); quieto(turno.fecha, G, 'o mundo nasceu', parado=True)
        R_[f'o primeiro RETOMAR do mundo novo não fala de uma entrada que não houve ({quantas} eventos das coletoras no gerador)'] = quantas > 0 and 'a entrada da etapa' not in open(os.path.join(d, 'RETOMAR.md'), encoding='utf-8').read()
        segs = [e for e in turno._eventos_desde(0) if e['tipo'] in ('gera', 'mestre') and 'segredo do Mestre' in (e.get('texto') or '')]
        R_[f'o que o evento chama de segredo do Mestre não vai aos fatos ({len(segs)} no mundo do gerador: o lobisomem no ermo; e o fio de quem nasce)'] = bool(segs) and all(turno.secreto(e) for e in segs + [dict(tipo='gera', texto='o fio de Prova (segredo do Mestre)')])
    F = mundo(1); F['mundo']['oculto'].pop(etapa310.MARCO, None)
    R_['só com o marco da Maré, os dois dizem o mesmo: o save está pela metade'] = 'PELA METADE' in diz(F) and 'pela metade' in (recusa(etapa310.entrada, F) or '')
    with rascunho() as d:                                   # o turno da entrada, fechado de verdade: o que vai aos fatos do RETOMAR e o que fica no SÓ O MESTRE
        V = _velho(3); quieto(cria.nasce, V, 'humano', 2, 'fio', 'Prova'); R_['no mundo de antes, o `ver` diz que a entrada não rodou'] = 'NÃO rodou' in diz(V)
        for x in ('Ficar ou partir?', 'De manhã?'): quieto(turno.pergunta, V, x, ['a=sim', 'b=não'])
        quieto(estado.grava, V); quieto(turno.fecha, V, 'o turno de antes', parado=True); V = estado.carrega(); tot = prata(V); g0 = set(V['gente'])
        evs, O = quieto(etapa310.entrada, V); quieto(estado.grava, V); V = estado.carrega(); quieto(turno.fecha, V, 'a etapa entrou no save', parado=True)
        t = open(os.path.join(d, 'RETOMAR.md'), encoding='utf-8').read(); fatos = t.split('**Os fatos do turno**')[-1].split('## PERGUNTAS ABERTAS')[0]; so = t.split('## SÓ O MESTRE')[-1]
        seg = [e for e in evs if e['tipo'] in ('gera', 'mestre')]; claro = [e for e in evs if e['tipo'] == 'entrada']; novos = [V['gente'][k]['nome'] for k in V['gente'] if k not in g0]
        R_[f'a entrada roda no mundo de antes ({len(evs)} eventos, {len(novos)} pessoas novas), a prata igual e o estado inteiro'] = len(evs) > 10 and len(novos) > 10 and prata(V) == tot and not estado.valida(V) and etapa310.vale(V)
        R_[f'os fatos do RETOMAR não mostram o segredo da entrada ({len(seg)} eventos do gerador e do Mestre: quem chegou, quem acordou com o quê)'] = bool(seg) and not any((e.get('texto') or '?').replace('a Noite da Maré: ', '') in fatos for e in seg)
        R_[f'e mostram o que o jogador pediu às claras ({len(claro)} eventos)'] = bool(claro) and all((e.get('texto') or '?') in fatos for e in claro)
        R_['o SÓ O MESTRE do RETOMAR guarda o segredo numa linha, com a conta dos eventos'] = 'a entrada da etapa' in so and f'{len(seg)} eventos' in so
        R_['depois da entrada, o `ver` diz que vale e a segunda entrada recusa'] = 'vale neste save' in diz(V) and 'não roda duas vezes' in (recusa(etapa310.entrada, V) or '')
    K = mundo(2)                                            # a coletora: o papel no feminino ("Inês, mineira")
    for q in K['gente'].values():
        if isinstance(q, dict) and isinstance(q.get('maestria'), dict) and (q['maestria'].get('coleta') or 0) >= C.COLETOR_MAO: q['maestria']['coleta'] = 2      # o mundo de antes da matéria: ninguém Treinado ainda
    ks = [ef[0][1] for ef, _ in contrato.efeitos_coletores(K)]
    for k in ks[:2]: K['gente'][k]['nome'] = 'Inês'; K['gente'][k].pop('povo', None)
    txts = {ef[0][1]: t for ef, t in contrato.efeitos_coletores(K)}; elas = [k for k in txts if gente._dela(K['gente'][k]) and K['gente'][k].get('papel') in R.PAPEL_ELA]
    R_[f'a coletora sai com o papel no feminino ({len(elas)} de {len(txts)} são mulheres)'] = bool(elas) and all(f"{K['gente'][k]['nome']}, {R.PAPEL_ELA[K['gente'][k]['papel']]} " in txts[k] for k in elas)
    mau = [k for k, v in R_.items() if not v]
    return ('MM11 A ENTRADA DA ETAPA NO SAVE: o mundo novo nasce com o marco, e o `ver` e a `entrada` dizem o mesmo; fechado o turno da entrada, o segredo do Mestre fica fora dos fatos e o que o jogador pediu aparece; a coletora no feminino',
            f"{len(R_)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:5]) if mau else ''), not mau)


def provas(n=300):
    out = []
    for f in (mm1, lambda: mm2(n), mm3, mm4, mm5, mm6, mm7, mm8, mm9, mm10, mm11):
        try: out.append(f())
        except SystemExit as e: out.append((getattr(f, '__name__', 'MM').upper(), f'QUEBROU: {e}', False))
        except Exception as e:
            import traceback; out.append((getattr(f, '__name__', 'MM').upper(), f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()}', False))
    return out


if __name__ == '__main__':
    res = provas(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 300)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam.")
    sys.exit(0 if all(p for _, _, p in res) else 1)
