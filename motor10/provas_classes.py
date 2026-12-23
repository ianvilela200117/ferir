#!/usr/bin/env python3
"""provas_classes.py — MOTOR 10, A PARTE 2, FASE 4: O BANCO DAS CLASSES E DA MISSÃO OCULTA (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 10, as metas CL1 a CL12 e o B3
de todos juntos; a missão: projeto/etapa_classes/MISSAO_OCULTA.md).

As lutas são as do banco (provas_dons: o duelo de iguais, nível 50, tudo Raro, começando perto; espelhado), com semente própria. Os mundos são de prova (gera.mundo e
provas_mundo.vila, em pastas de rascunho; a entrada, numa CÓPIA do mundo/ e do ensaio/): nada toca um save de verdade.
  CL1 o degrau na régua · CL2 o item decide · CL3 a variedade · CL4 a segunda classe · CL5 a oferta e a pista · CL6 a prova · CL7 a Única e a Lendária · CL8 o gerador ·
  CL9 a gente · CL10 o voto · CL11 as medidas · CL12 a mesa · B3 o item decide (todos juntos) · MO a missão oculta.
Uso: python3 provas_classes.py [N] [so=CL1,CL6]      N = lutas por linha (padrão 1.200); o provas_mundo.py o roda com o N dele
"""
import contextlib, copy, io, os, random, shutil, sys, tempfile, time
import estado, classe, teste
import tabelas_classes as TC
import tabelas_habilidades as H
import tabelas_mundo as M

AQUI = os.path.dirname(os.path.abspath(__file__))
R = 2


def _f(x): return f'{x:+.1f}'.replace('.', ',')
def _p(x): return f'{x:.1f}%'.replace('.', ',')


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


@contextlib.contextmanager
def rascunho():
    d = tempfile.mkdtemp(prefix='m10_cls_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


def recusa(f, *a, **k):
    try: quieto(f, *a, **k); return None
    except SystemExit as e: return str(e)


# ---------- quem luta: a classe na ficha de prova ----------
def _fam(f): return 'martelo' if 'peso' in f['maes'] else 'lança' if 'haste' in f['maes'] else 'arco' if 'tiro' in f['maes'] else 'espada'


def com_classe(k, topo, f=None, segunda=None):
    """o que o lado 'com' leva: as habilidades da classe no grau da casa e a classe (o degrau; o grau das próprias). topo: o teto (Plena); senão a entrada (Recebida;
    a Lendária, saída da cadeia: as assinaturas no Perito, 8.1)"""
    f = f or classe.ficha_de(_E0(), k)
    def graus(kk, ff, top, teto2=5):
        g0 = 3 if TC.raridade(kk) == 'Lendária' and not top else TC.entra(kk)
        return {h: min(TC.teto(kk), ff['teto'].get(h, 5), teto2) if top else g0 for h in ff['H'] if h in H.HABILIDADES}
    hb = graus(k, f, topo); gp = max(hb.values()) if hb else (TC.teto(k) if topo else TC.entra(k))
    kw = dict(habilidades=hb, classe=dict(chave=k, nome=f['nome'], rar=f['rar'], degrau=2 if topo else 0, g=gp, voto=None, apagada=None, P=list(f['P']), ps=list(f['ps'])), fam=_fam(f))
    if 'o_posto' in f['ps']: kw['no_posto'] = True          # (a etapa 310, a parte 10) o Guarda-Linha no campo dele: a luta no lugar onde mora (é só ali que o Posto vale)
    if 'presa_jurada' in f['P']: kw['presa'] = 'sem'          # o Espreitador no duelo: o outro é a presa jurada (a fraqueza dele vale contra quem não é)
    if segunda:
        f2 = classe.ficha_de(_E0(), segunda); hb2 = graus(segunda, f2, True, TC.SEGUNDA_TETO)
        for h, g in hb2.items(): kw['habilidades'][h] = max(kw['habilidades'].get(h, 0), g)
        kw['classe2'] = dict(chave=segunda, nome=f2['nome'], rar=f2['rar'], degrau=2, g=max(hb2.values()) if hb2 else 4, voto=None, apagada=None, P=list(f2['P']), ps=list(f2['ps']))
    return kw


_E0_ = []
def _E0():
    if not _E0_:
        import gera
        E, _ = quieto(gera.mundo, 1); _E0_.append(E)
    return _E0_[0]


# ---------- CL1 O DEGRAU NA RÉGUA ----------
def _modelo(k, f, topo):
    """(c) o valor das classes que não se medem no duelo (o feitio, a fala, o ofício, e as de luta cujas assinaturas a luta não roda: o Sopro de Volta é de dia, fora dela):
    a assinatura mais forte vale metade dos pontos da força dela, e cada outra um décimo (a raridade sobe a variedade, não o dano). A força: a habilidade pelo grau da casa
    (6.2: fraco 5, normal 10, forte 20); a própria, normal na Rara, forte da Épica para cima, apelão no topo da que tem teto apelão; a passiva 2,5, metade na Recebida.
    LEITURA da construção: o DESENHO pede o feitio, a fala e o 3 contra 3 medidos; o banco os mede por este modelo, e o duelo, de verdade. Ele repete a frase de 8.1
    (no dia em que chega, a Comum vale um fraco, a Rara um normal, a Épica um forte), na metade da escala dos pontos de efeito"""
    import tabelas_efeitos as TE
    g0 = 3 if f['rar'] == 'Lendária' and not topo else TC.entra(k)
    vs = []
    for t, x in TC.assinaturas(f):
        if t == 'H': g = min(TC.teto(k), f['teto'].get(x, 5)) if topo else g0; vs.append(H.pontos_do_grau(x, g))
        elif t == 'P':
            forca = 'forte' if TC.nivel(k) >= TC.NIVEL['Épica'] else 'normal' if TC.nivel(k) >= TC.NIVEL['Rara'] else 'fraco'
            vs.append(TE.FORCA_PONTOS['apelão' if (TC.PROPRIAS.get(x) or {}).get('apelao') and topo else forca])
        else: vs.append(2.5 if topo else 1.25)
    vs.sort(reverse=True)
    return min(TC.VALOR_MAX, (vs[0] if vs else 0) * 0.5 + 0.1 * sum(vs[1:]))


CL1_LUTAS = 8000                    # o duelo da CL1: lutas por casa (com 400, o ruído passa de 2 pontos, mais que a folga)
FORA_DO_DUELO = ('sangrador',)      # as de luta medidas pelo modelo: a assinatura forte (o Sopro de Volta, a Mão que Estanca no caído) é de dia ou não roda na luta do banco


def cl1(n):
    import provas_dons as PD
    duelo = [k for k, f in TC.NUCLEO.items() if f['campo'] in ('duelo', 'grupo') and f['rar'] not in ('Mítica', 'Primordial') and k not in FORA_DO_DUELO]
    n = max(n, CL1_LUTAS)
    specs = []
    for i, k in enumerate(duelo):
        f = TC.NUCLEO[k]
        for topo in (False, True):
            kw = com_classe(k, topo, dict(f, chave=k)); fam = kw.pop('fam')
            specs.append(dict(nivel=50, com=dict(kw, fam=fam), sem=dict(fam=fam), n=n, cena='tres' if f['campo'] == 'grupo' else None, seed_k=i * 2 + topo))
    res = PD.pool(specs, 81000); linhas = []; fora = []
    for i, k in enumerate(duelo):
        f = TC.NUCLEO[k]; (lo, hi), top = TC.ESCADA[f['rar']]['valor']; e, t = res[2 * i], res[2 * i + 1]
        ok = lo - TC.FOLGA <= e <= hi + TC.FOLGA and t <= top + TC.FOLGA and max(e, t) <= TC.VALOR_MAX
        if not ok: fora.append(f"{f['nome']} {_f(e)}/{_f(t)} (a faixa {lo}–{hi}, topo até {top})")
        linhas.append(f"{f['nome']} ({f['rar']}, {'3 contra 3' if f['campo'] == 'grupo' else 'duelo'}): {_f(e)} · {_f(t)}")
    mod = []; fora_m = []
    for k, f in TC.NUCLEO.items():
        if k in duelo or f['rar'] in ('Mítica', 'Primordial'): continue
        (lo, hi), top = TC.ESCADA[f['rar']]['valor']; e, t = _modelo(k, dict(f, chave=k), False), _modelo(k, dict(f, chave=k), True)
        if not (lo - TC.FOLGA <= e <= hi + TC.FOLGA and t <= top + TC.FOLGA): fora_m.append(f"{f['nome']} {_f(e)}/{_f(t)} ({lo}–{hi}, até {top})")
        mod.append(f"{f['nome']} {_f(e)}/{_f(t)}")
    ok = not fora and not fora_m
    return [(f"CL1 O DEGRAU NA RÉGUA: cada classe do núcleo, na entrada (Recebida; a Lendária saída da cadeia) e no topo (Plena), no campo dela, dentro da tabela de 8.1 (±1,5), nenhuma acima de 40 "
             f"(o duelo e o 3 contra 3 medidos, {n} lutas por casa, espelhado; o feitio, a fala e o ofício pelo modelo (c), LEITURA)",
             'medidas: ' + '; '.join(linhas) + ' · pelo modelo: ' + ', '.join(mod) + (f" · FORA: {'; '.join(fora + fora_m)}" if not ok else ' · todas na faixa'), ok)]


# ---------- CL2 e B3 O ITEM DECIDE ----------
def cl2_b3(n):
    import provas_dons as PD
    n = max(n, CL1_LUTAS // 2)          # (a etapa 310, a parte 10: com 100 a 300 lutas o ruído, 3 a 5 pontos, decidia a prova)
    leg = com_classe('legatario', True, dict(TC.NUCLEO['legatario'], chave='legatario')); fam = leg.pop('fam')
    dupla = com_classe('legatario', True, dict(TC.NUCLEO['legatario'], chave='legatario'), segunda='malheiro'); dupla.pop('fam')
    tudo = dict(dupla); tudo['habilidades'] = dict(tudo['habilidades'], trunfos=5, sanha=5, tranco=5)
    tudo.update(dom=PD.gd(fam), dom_raro='peso_mao', mais_at={'Força': 10, 'Vigor': 10})
    specs = [dict(nivel=50, com=dict(leg, fam=fam), sem=dict(fam=fam, cat=R + 1), n=n),           # CL2: a Lendária no topo, tudo Raro, contra o conjunto Épico sem classe
             dict(nivel=50, com=dict(tudo, fam=fam), sem=dict(fam=fam, cat=R + 1), n=n, peso3=True),     # B3: todos juntos, contra uma acima
             dict(nivel=50, com=dict(tudo, fam=fam), sem=dict(fam=fam, cat=R + 2), n=n, peso3=True)]     # B3: contra duas acima
    a, b, c = [50 - x for x in PD.pool(specs, 82000)]       # a vitória do de cima
    return [(f"CL2 O ITEM DECIDE: a Lendária no topo (o Legatário Pleno, tudo Raro) contra o conjunto Épico sem classe: o Épico vence 60% ou mais ({n} lutas, espelhado)", f"o Épico vence {_p(a)}", a >= 60),
            (f"B3 O ITEM DECIDE (todos juntos): peças Raras, três habilidades no Grão-Mestre, o Peso cheio e o Grande Dom, a Lendária no topo e uma segunda (o Malheiro), contra o conjunto "
             f"uma categoria acima sem nada: o de cima vence 35% ou mais; contra DUAS acima, 85% ou mais", f"uma acima vence {_p(b)} · duas acima vencem {_p(c)}", b >= 35 and c >= 85)]


# ---------- CL3 A VARIEDADE ----------
def cl3(n):
    ruins = []; vistas = 0
    for s in (1, 2, 3):
        for k, f in TC.catalogo(s, _E0()['mundo'].get('cronica')).items():
            if f['rar'] == 'Primordial': continue
            vistas += 1; esc = TC.ESCADA[f['rar']]; fs = TC.familias(f); cs = TC.campos(f); d = TC.dano_fixo(f)
            if len(fs) < esc['fam'] or len(cs) < esc['campos'] or d > esc['dano'] + 1e-9: ruins.append(f"{f['nome']} ({f['rar']}: {len(fs)} famílias, {len(cs)} campos, dano {d:.2f})")
    leg = [round(TC.dano_fixo(TC.NUCLEO[k]), 2) for k in ('legatario', 'fiador')]
    return [("CL3 A VARIEDADE: as famílias de estado (Comum 1 a Lendária 5), dois campos da Rara para cima, o dano fixo no teto da raridade (0, 0, 3, 5, 5, 10%), em todas as classes de três mundos",
             f"{vistas} classes conferidas; as Lendárias do núcleo no dano {leg}" + (f" · FORA: {len(ruins)} ({'; '.join(ruins[:6])})" if ruins else ' · todas no mínimo da raridade e no teto do dano'), not ruins)]


# ---------- CL4 A SEGUNDA CLASSE ----------
def cl4(n):
    import provas_dons as PD
    n = max(n, CL1_LUTAS)
    d = com_classe('legatario', True, dict(TC.NUCLEO['legatario'], chave='legatario'), segunda='malheiro'); fam = d.pop('fam')
    v = PD.pool([dict(nivel=50, com=dict(d, fam=fam), sem=dict(fam=fam), n=n)], 83000)[0]
    # o tributo: o teto da segunda no Mestre (o estado recusa o Grão-Mestre na assinatura da segunda)
    p = dict(nome='x', classe=dict(chave='legatario', degrau=2), classe2=dict(chave='malheiro', degrau=2))
    teto2 = estado._teto_classe(p, 'trunfos', 'classe:malheiro')
    return [("CL4 A SEGUNDA CLASSE: a pior dupla no topo (o Legatário Pleno, o Malheiro de segunda), com o tributo (as assinaturas da segunda param no Mestre), até 40 entre iguais",
             f"{_f(v)} entre iguais ({n} lutas, espelhado); o teto da assinatura da segunda: {H.GRAUS[teto2]}", v <= 40 and teto2 == TC.SEGUNDA_TETO)]


# ---------- o mundo de prova com o personagem ----------
def vila_classes(semente=1):
    import provas_mundo as PM
    E = PM.vila(semente)
    estado.aplica(E, 'gera', [['mundo', 'oculto', classe.MARCO, 'poe', E['relogio']['dia']]], texto='o mundo de prova nasce na regra das classes')
    return E


def _poe(E, ef, tipo='mestre'): return estado.aplica(E, tipo, ef, texto='o banco')


# ---------- CL5 A OFERTA E A PISTA ----------
def cl5(n):
    rnd = random.Random(85000); sem_chave = 0; duas = 0; sem_aceito = 0; volta_ok = 0; volta_n = 0; ofertas = 0; recusou = 0
    with rascunho():
        E = vila_classes(); estado.grava(E); p = E['gente']['eu']; cats = list(classe.catalogo(E))
        for i in range(n):
            ma = {c if c not in TC.MAOS else TC.TT.MAOS[c][0]: rnd.choice((0, 0, 2, 2, 4, 4, 6)) for c in rnd.sample(TC.CAMINHOS, 3)}
            v = {c: rnd.randrange(0, 60) for c in TC.VISTO_DIZ}; tr = {c if c not in TC.MAOS else TC.TT.MAOS[c][0]: rnd.randrange(0, 120) for c in TC.CAMINHOS}
            _poe(E, [['pessoa', 'eu', 'maestria', 'poe', ma]] if False else [['pessoa', 'eu', f'maestria.{k}', 'poe', x] for k, x in ma.items()] + [['pessoa', 'eu', 'marca.vistos', 'poe', v], ['pessoa', 'eu', 'marca.vistos_ev', 'poe', 1]]
                 + [['pessoa', 'eu', f'treino.{k}', 'poe', x] for k, x in tr.items()])
            if isinstance(E['gente']['eu'].get('classe'), dict): _poe(E, [['pessoa', 'eu', 'classe', 'deixa', None]])
            antes = {k for k, o in (E['gente']['eu']['marca'].get('ofertas') or {}).items() if o.get('pronta')}
            quieto(classe.reconhece, E, 'eu')
            ofs = E['gente']['eu']['marca'].get('ofertas') or {}; novas = [k for k, o in ofs.items() if o.get('pronta') and k not in antes]
            ofertas += len(novas); duas += sum(1 for k in novas if k in antes)
            for k in novas:
                if not classe.chaves(E, 'eu', k)[0]: sem_chave += 1
            if novas and rnd.random() < 0.5:
                k = novas[0]; quieto(classe.recusa, E, 'eu', k); recusou += 1
                f = classe.ficha_de(E, k)
                if f['rar'] in TC.VOLTA:
                    volta_n += 1; dia = E['relogio']['dia']; o = E['gente']['eu']['marca']['ofertas'][k]
                    if o.get('volta') == dia + TC.VOLTA[f['rar']] and not classe.pode_ter(E, 'eu', k, f): volta_ok += 1
            elif novas:
                k = novas[0]
                if recusa(estado.aplica, E, 'classe', [['pessoa', 'eu', 'classe', 'toma', dict(chave=k, via='oferta')]], texto='sem o aceito') is None: pass
                if E['gente']['eu'].get('classe'): sem_aceito += 0
                quieto(classe.aceita, E, 'eu', k, (classe.ficha_de(E, k).get('voto') or (None,))[0])
            o2 = [k for k, o in (E['gente']['eu']['marca'].get('ofertas') or {}).items() if o.get('pronta')]
            for k in o2: quieto(classe.recusa, E, 'eu', k)
        # nada entra sem o "aceito": a classe tomada pelo verbo, sem oferta aberta, recusa
        _poe(E, [['pessoa', 'eu', 'marca.ofertas', 'poe', {}]])
        if isinstance(E['gente']['eu'].get('classe'), dict): _poe(E, [['pessoa', 'eu', 'classe', 'deixa', None]])
        sem_aceito = 0 if recusa(estado.aplica, E, 'classe', [['pessoa', 'eu', 'classe', 'toma', dict(chave='malhador', via='oferta')]], texto='sem oferta') else 1
    # a pista: toda classe do núcleo com uma fonte no mundo gerado
    Eg = _E0(); sem_pista = [f['nome'] for k, f in TC.NUCLEO.items() if not classe.pista_de(Eg, k)]
    ok = sem_chave == 0 and duas == 0 and sem_aceito == 0 and volta_ok == volta_n and not sem_pista and ofertas > 0
    return [(f"CL5 A OFERTA E A PISTA: {n} personagens simulados (mãos, bancada e trabalho visto ao acaso): a oferta só com as três chaves; nada sem o \"aceito\"; a recusa volta no prazo; "
             "nunca duas ofertas da mesma; toda classe do núcleo com uma fonte de pista no mundo gerado",
             f"{ofertas} ofertas, {sem_chave} sem as chaves, {duas} repetidas; {recusou} recusas, {volta_ok} de {volta_n} voltando no prazo; a classe sem oferta pelo verbo: "
             f"{'recusada' if not sem_aceito else 'ENTROU'}; sem pista: {', '.join(sem_pista) or 'nenhuma'}", ok)]


# ---------- CL6 A PROVA ----------
def cl6(n):
    teste.GERADOR_CEM = random.Random(86000); passou = 0; ch_ok = True; uma = True; fecha = True; soma_ch = 0.0; m = 0
    try:
        with rascunho():
            E = vila_classes(); estado.grava(E)
            for i in range(n):
                k = ('marcador', 'sangrador', 'espreitador', 'medianeiro')[i % 4]; f = TC.NUCLEO[k]
                _poe(E, [['pessoa', 'eu', 'marca.ofertas', 'poe', {}]] + [['pessoa', 'eu', f'maestria.{c if c not in TC.MAOS else TC.TT.MAOS[c][0]}', 'poe', (4, 6)[i % 2]] for c in f['maes']])
                if k in (E['gente']['eu'].get('classes_fechadas') or []): E['gente']['eu']['classes_fechadas'].remove(k)      # (o banco) a mesma pessoa de novo, para a amostra
                ch = classe.chance_prova(E['gente']['eu'], dict(f, chave=k)); antes = len(E['turno']['dados'])
                quieto(classe.prova, E, 'eu', k); r = E['turno']['dados'][antes]; m += 1; soma_ch += ch
                ch_ok = ch_ok and r['contra'] == round(100 * ch); passou += r['passou']
                uma = uma and recusa(classe.prova, E, 'eu', k) is not None
                if not r['passou']: fecha = fecha and k in E['gente']['eu'].get('classes_fechadas', []) and not classe.pode_ter(E, 'eu', k, dict(f, chave=k))
                E['turno']['dados'].clear()
    finally: teste.GERADOR_CEM = None
    tx = 100 * passou / max(1, m); esp = 100 * soma_ch / max(1, m)
    ok = ch_ok and uma and fecha and abs(tx - esp) <= max(3.0, 300 / max(1, m) ** 0.5)
    return [("CL6 A PROVA: provas declaradas e roladas pelo dado (o teste.rola_cem): uma vez só; falhou, fecha para sempre; a chance mostrada bate com a exata",
             f"{m} provas: passaram {_p(tx)} (a chance média mostrada {_p(esp)}); a chance do dado igual à mostrada em todas: {'sim' if ch_ok else 'NÃO'}; a segunda declaração recusada: {'sempre' if uma else 'NEM SEMPRE'}; "
             f"a falhada fechou: {'sempre' if fecha else 'NEM SEMPRE'}", ok)]


# ---------- CL7 e CL11 A ÚNICA, A LENDÁRIA E AS MEDIDAS (o ano do mundo) ----------
def cl7_11(n, sementes=None):
    import gera, regiao
    sementes = sementes or list(range(1, max(2, min(20, n // 60)) + 1))
    dois = 0; passou_unica = 0; estacoes = 0; certo = 0; leg_ok = 0; leg_n = 0; t0 = time.time()
    for s in sementes:
        E, _ = quieto(gera.mundo, s); viu = {}
        def depois(E, dia):
            nonlocal dois, estacoes, certo, passou_unica
            for u in [m['unica'] for m in TC.MEDIDAS.values()] + [k for k in classe.catalogo(E) if TC.raridade(k) == 'Lendária']:
                donos = [q for q, x in E['gente'].items() if isinstance(x, dict) and x.get('estado') == 'vivo' and isinstance(x.get('classe'), dict) and x['classe']['chave'] == u]
                if len(donos) > 1: dois += 1
            if (dia - 1) % M.ESTACAO == 0 and dia > 1:
                for med, d in TC.MEDIDAS.items():
                    if not d['conta']: continue
                    reg = (E['mundo'].get('medidas') or {}).get(med) or {}; L = reg.get('lider')
                    if not L: continue
                    estacoes += 1; x = E['gente'][L]; mao = classe._armas(x)[0][0] if d['caminho'] == 'arma' else classe._mao(x, d['caminho'])
                    dono = estado._dono_de(E, d['unica'])
                    if mao < TC.UNICA_MAO or dono == L: certo += 1
                    if dono == L and viu.get(med) not in (None, L): passou_unica += 1
                    viu[med] = dono
        with rascunho(): quieto(regiao.anda, E, 364, depois)
        # a Lendária volta ao legado na morte: um NPC toma a Lendária (o Mestre), morre, e a virada a devolve
        lk = next((k for k in classe.catalogo(E) if TC.raridade(k) == 'Lendária' and not estado._dono_de(E, k)), None)
        q = next((q for q, x in sorted(E['gente'].items()) if isinstance(x, dict) and x.get('estado') == 'vivo' and not x.get('rival') and not isinstance(x.get('classe'), dict)), None)
        if lk and q:
            leg_n += 1
            with rascunho():
                quieto(estado.aplica, E, 'mestre', [['pessoa', q, 'classe', 'toma', dict(chave=lk, via='legado')], ['mundo', 'classes', lk, 'poe', dict(dono=q)]], texto='o banco')
                quieto(estado.aplica, E, 'mestre', [['pessoa', q, 'estado', 'poe', 'morto']], texto='o banco')
                quieto(classe.virada, E)
                if not isinstance(E['gente'][q].get('classe'), dict) and not estado._dono_de(E, lk) and (E['mundo'].get('classes') or {}).get(lk, {}).get('dono') is None: leg_ok += 1
    dt = time.time() - t0
    return [(f"CL7 A ÚNICA E A LENDÁRIA: {len(sementes)} sementes, um ano: um dono por vez; a Única passa na medida; a Lendária volta ao legado na morte",
             f"dias com dois donos: {dois}; a Única passou {passou_unica} vez(es) de um dono a outro; a Lendária voltou ao legado {leg_ok} de {leg_n} ({dt:.0f}s)", dois == 0 and leg_ok == leg_n),
            (f"CL11 AS MEDIDAS: {len(sementes)} sementes, um ano: a Única com quem lidera no fim da estação (se tem a mão de Mestre); nunca dois donos",
             f"{estacoes} fins de estação com líder: {certo} certos (o líder com a Única, ou sem a mão dela); dias com dois donos: {dois}", certo == estacoes and dois == 0)]


# ---------- CL8 O GERADOR ----------
def cl8(n):
    import nomes
    ruins = []; lend_ok = True; tortos_ok = True; iguais = True; uniq = True; feio = 0; tot = 0
    for s in range(1, 21):
        import gera
        E, _ = quieto(gera.mundo, s); cr = E['mundo'].get('cronica')
        cat = TC.catalogo(s, cr); cat2 = TC.catalogo(s, cr)
        iguais = iguais and all(cat[k]['nome'] == cat2[k]['nome'] and cat[k]['H'] == cat2[k]['H'] for k in cat)
        nx2 = sum(1 for k in cat if TC.raridade(k) == 'Rara' and (k.startswith('X:') or TC.NUCLEO.get(k, {}).get('par')))
        nx3 = sum(1 for k in cat if k.startswith('X:') and len(k.split('+')) == 3)
        if nx2 != 130 or nx3 != 598: ruins.append(f"semente {s}: {nx2} cruzadas, {nx3} trios")
        lend = [k for k in cat if k.startswith('L:')]; esperado = TC.lendas_da_cronica(cr)
        lend_ok = lend_ok and len(lend) == len(esperado)
        tv = TC.tortos_vale(s); tortos_ok = tortos_ok and len(tv) == TC.TORTOS_POR_MUNDO and len(set(tv)) == 12 and all(t in TC.TORTOS for t in tv)
        nomes_ = [TC._sem_acento(f['nome']) for f in cat.values()]; uniq = uniq and len(nomes_) == len(set(nomes_))
        for f in cat.values():
            if f.get('gerada') in ('cruzada', 'tres'):
                tot += 1; resto = f['nome'].split(' ', 1)[1]
                if nomes.famoso(resto) or nomes.feio(resto): feio += 1
        gravado = set((E['mundo'].get('classes') or {}))
        if any(TC.raridade(k) not in ('Única', 'Lendária') for k in gravado): ruins.append(f"semente {s}: o mundo.json guarda classe que não mudou")
    # as ligas e os moldes na faixa da Rara (o modelo (c), como o CL1; as de duelo pelo dano fixo no teto)
    fora = [x for _, vs in TC.LIGAS.items() for x, *_ in vs if TC.num((TC.PROPRIAS[x].get('luta') or {}).get('dano', 0), 5) > TC.ESCADA['Rara']['dano']]
    ok = not ruins and lend_ok and tortos_ok and iguais and uniq and feio == 0 and not fora and len(TC.TORTOS) >= 32
    return [("CL8 O GERADOR: 20 sementes: 130 cruzadas e 598 trios; as Lendárias = as lendas mortas mais os mestres de peça Única ou Lendária; 12 feitos tortos de um banco de 32 ou mais; "
             "nenhum nome repetido, famoso ou feio; mesma semente, mesmas classes; nada gravado além do que mudou; cada liga na faixa da Rara",
             f"o banco dos tortos: {len(TC.TORTOS)}; " + ('; '.join(ruins) if ruins else '130 e 598 em todas') + f"; Lendárias pela crônica: {'certas' if lend_ok else 'ERRADAS'}; "
             f"nomes únicos: {'sim' if uniq else 'NÃO'}; famosos ou feios: {feio} de {tot}; a mesma semente: {'iguais' if iguais else 'DIFERENTES'}; ligas fora: {fora or 'nenhuma'}", ok)]


# ---------- CL9 A GENTE ----------
CL9_GENTE_MIN = 100          # (LEITURA) a faixa da CL9 se confere no save de 100 pessoas ou mais
FAIXA_GENTE = dict(sem=(15, 30), Comum=(40, 60), Incomum=(15, 28), Rara=(4, 12), Épica=(0.5, 3))      # (a etapa do Dia 310: a lei velha era Comum 45–65, Incomum 12–22, Rara 3–8, Épica 0,2–1,5; o jogador
                            # pediu "muitas classes diferentes", e o contrato, seção 6, subiu a parte das de cima)
NOMES_GENTE = dict(media=60, menor=52, topo=8.0)      # (idem) nomes de classe diferentes entre os vivos de um mundo: na média das 20 sementes, e no pior; e a parte da gente com classe que a mais comum leva


def _conta_gente(E):
    c = {}; N = 0; unicas = 0; lend = 0
    for q, x in E['gente'].items():
        if not isinstance(x, dict) or x.get('estado') != 'vivo' or x.get('jogador'): continue
        N += 1; r = TC.raridade(x['classe']['chave']) if isinstance(x.get('classe'), dict) else 'sem'
        if r == 'Única': unicas += 1
        elif r == 'Lendária': lend += 1
        else: c[r] = c.get(r, 0) + 1
    return c, N, unicas, lend


def _entrada_em(src):
    import turno
    with rascunho() as d:
        shutil.copytree(src, d, dirs_exist_ok=True)
        E = estado.carrega(); eu = estado.eu(E); m0 = len(turno.mesa(estado.carrega()).encode('utf-8')) if eu else 0
        ja = (E['mundo'].get('oculto') or {}).get(classe.MARCO)          # o save que já recebeu a entrada (o Mestre a rodou e guardou): mede-se o que ela deixou
        t0 = time.time()
        if ja is None: ev, L = quieto(classe.entrada, E); estado.grava(E)
        dt = time.time() - t0
        E = estado.carrega(); P = estado.valida(E); cresce = len(turno.mesa(estado.carrega()).encode('utf-8')) - m0 if eu else 0
        duas = recusa(classe.entrada, estado.carrega()) is not None
        c, N, u, l = _conta_gente(E)
        ofs = [k for k, o in ((E['gente'][eu].get('marca') or {}).get('ofertas') or {}).items() if o.get('pronta')] if eu else []
        return dict(c=c, N=N, u=u, l=l, P=P, duas=duas, cresce=cresce, dt=dt, ofs=ofs, eu_cls=isinstance((E['gente'].get(eu) or {}).get('classe'), dict) and ja is None, ja=ja)


def cl9(n):
    import gera
    tot = {}; N = 0; U = []; Ls = 0; nomes = []; topo = []
    for s in range(1, 21):
        E, _ = quieto(gera.mundo, s); c, nn, u, l = _conta_gente(E); N += nn; U.append(u); Ls += l
        for k, v in c.items(): tot[k] = tot.get(k, 0) + v
        cl = {}; [cl.__setitem__(p['classe']['chave'], cl.get(p['classe']['chave'], 0) + 1) for p in E['gente'].values() if p.get('estado') == 'vivo' and isinstance(p.get('classe'), dict)]
        nomes.append(len(cl)); topo.append(100 * max(cl.values()) / sum(cl.values()))
    pc = {k: 100 * tot.get(k, 0) / N for k in FAIXA_GENTE}
    ok = all(lo <= pc[k] <= hi for k, (lo, hi) in FAIXA_GENTE.items()) and max(U) <= 3 and Ls == 0 \
        and sum(nomes) / len(nomes) >= NOMES_GENTE['media'] and min(nomes) >= NOMES_GENTE['menor'] and max(topo) <= NOMES_GENTE['topo']
    out = [f"o mundo gerado (20 sementes, {N} pessoas): " + ' · '.join(f"{k} {_p(pc[k])}" for k in FAIXA_GENTE) + f" · Únicas de {min(U)} a {max(U)} · Lendárias {Ls} · nomes de classe por mundo: média {_p(sum(nomes) / len(nomes))}, de {min(nomes)} a {max(nomes)}; a mais comum leva até {_p(max(topo))}% da gente com classe"]
    for nome in ('mundo', 'ensaio'):
        src = os.path.join(AQUI, nome)
        if not os.path.exists(os.path.join(src, 'relogio.json')): out.append(f"{nome}/: não há save"); continue
        r = _entrada_em(src); pc2 = {k: 100 * r['c'].get(k, 0) / max(1, r['N']) for k in FAIXA_GENTE}
        conta = r['N'] >= CL9_GENTE_MIN          # (e num save só a conta é por gente inteira: a faixa folga uma pessoa, porque com 220 vivos um Épico é 0,45% e dois são 0,9%) o save pequeno (o ensaio/, 16 pessoas) não tem gente para a porcentagem: confere-se a entrada, não a faixa
        bom = (not conta or all(lo <= pc2[k] + 100 / r['N'] and pc2[k] - 100 / r['N'] <= hi for k, (lo, hi) in FAIXA_GENTE.items())) and r['u'] <= 3 and r['l'] == 0 and r['duas'] and not r['P'] and not r['eu_cls']
        ok = ok and bom
        out.append(f"{nome}/ depois da entrada{'' if r['ja'] is None else ' (já rodada neste save, Dia ' + str(r['ja']) + ')'} ({r['N']} pessoas{'' if conta else ', poucas para a faixa: só mostrada'}, {r['dt']:.1f}s): " + ' · '.join(f"{k} {_p(pc2[k])}" for k in FAIXA_GENTE) + f" · Únicas {r['u']} · Lendárias {r['l']}; "
                   f"a segunda vez {'recusa' if r['duas'] else 'NÃO RECUSA'}; o personagem {'TOMOU CLASSE SEM ACEITAR' if r['eu_cls'] else 'sem classe, com a oferta de ' + (', '.join(r['ofs']) or 'nada')}; "
                   f"a MESA ganhou {r['cresce']} bytes; o estado {'inteiro' if not r['P'] else 'QUEBRADO: ' + r['P'][0]}")
    return [("CL9 A GENTE: o mundo gerado e o mundo de hoje depois do evento de entrada: sem classe de 15 a 30% · Comum de 40 a 60% · Incomum de 15 a 28% · Rara de 4 a 12% · Épica de 0,5 a 3% · "
             "Única de 0 a 3 · Lendária 0; e, no mundo gerado, 60 nomes de classe ou mais na média, nenhum com mais de 8% da gente (a entrada numa CÓPIA do mundo/ e do ensaio/: nada se escreve neles)", ' · '.join(out), ok)]


# ---------- CL10 O VOTO ----------
def cl10(n):
    import luta, provas_dons as PD
    para = 0; apagou = 0; acende = 0; perde = 0; mesa = 0; m = max(4, n // 300)
    for i in range(m):
        with rascunho():
            E = vila_classes(); estado.grava(E)
            _poe(E, [['pessoa', 'eu', 'maestria.espada', 'poe', 6], ['pessoa', 'eu', 'marca.ofertas', 'poe', {'sanhudo': dict(dia=1, pronta=True)}]])
            quieto(classe.aceita, E, 'eu', 'sanhudo')
            F = estado.lutador(E, 'eu'); amigo = PD.gente('amigo', 30); inimigo = PD.gente('inimigo', 30)
            luta.semente(87000 + i); S = luta.nova([F, amigo], [inimigo], quieto=True, inicio='perto')
            e = recusa(luta.ordem, S, f"{S['L'][0]['nome']}: recuar")
            if e and 'para e pergunta' in e: para += 1
            quieto(luta.ordem, S, f"{S['L'][0]['nome']}: recuar quebra")
            if S['L'][0].get('voto_quebrou'):
                S['fim'] = 'B'; S['L'][0]['id'] = 'eu'
                L = quieto(classe.da_luta, E, S)
                c = E['gente']['eu']['classe']
                if c.get('apagada'): apagou += 1
                if any('APAGADA' in x for x in classe.linha_classe(E, 'eu')): mesa += 1
                if i % 2 == 0:
                    quieto(classe.penitencia, E, 'eu', 'o feito a serviço do voto')
                    if not E['gente']['eu']['classe'].get('apagada') and E['gente']['eu']['classe']['degrau'] == 0: acende += 1
                else:
                    E['relogio']['dia'] += TC.PENITENCIA['dias'] + 1; quieto(classe.virada, E)
                    if not isinstance(E['gente']['eu'].get('classe'), dict) and 'sanhudo' in E['gente']['eu'].get('classes_fechadas', []): perde += 1
    ok = para == m and apagou == m and acende == (m + 1) // 2 and perde == m // 2 and mesa == m
    return [("CL10 O VOTO: quebras simuladas (o Sanhudo e o voto de não recuar): a ordem que quebra para e pergunta; quebrado, apaga na hora; a penitência no prazo acende um degrau abaixo; sem ela, perde e fecha; a mesa sempre diz",
             f"{m} quebras: parou e perguntou {para}; apagou {apagou}; a mesa disse {mesa}; a penitência acendeu {acende} de {(m + 1) // 2}; sem ela, perdeu e fechou {perde} de {m // 2}", ok)]


# ---------- CL12 A MESA ----------
def cl12(n):
    with rascunho():
        E = vila_classes(); estado.grava(E)
        _poe(E, [['pessoa', 'eu', 'maestria.forja', 'poe', 2], ['pessoa', 'eu', 'treino.forja', 'poe', 60]])
        quieto(classe.reconhece, E, 'eu'); v1 = classe.voce(E); od = classe.oferta_diz(E, 'eu', 'malhador')
        quieto(classe.aceita, E, 'eu', 'malhador'); v2 = classe.voce(E)
        _poe(E, [['pessoa', 'eu', 'marca.tortos', 'poe', ['tres_noites']], ['pessoa', 'eu', 'marca.cadeia', 'poe', dict(classe='legatario', obras=[], faltam=4)],
                 ['mundo', 'oculto', 'cadeia_eu', 'poe', dict(prazo=40, classe='legatario')]])
        v3 = ' '.join(classe.voce(E)); sm = ' '.join(classe.so_mestre(E))
    oferta = any('OFERTA DE CLASSE' in x for x in v1) and any(x.startswith('Dá:') for x in od) and any(x.startswith('Custa:') for x in od) and any('aceito' in x for x in od)
    linha = any(x.startswith('CLASSE:') and 'Recebida' in x and 'para Firmada' in x for x in v2)
    oculto = 'prazo da cadeia' not in v3 and 'tres_noites' not in v3 and 'prazo da cadeia' in sm and 'tres_noites' in sm
    return [("CL12 A MESA: a linha mostra classe, degrau e o que falta; a oferta diz o que dá, o que custa e o que deixa; os feitos tortos e o prazo da cadeia só no SÓ O MESTRE",
             f"a oferta: {'dá, custa e aceita' if oferta else 'INCOMPLETA'}; a linha: {'classe, degrau e o que falta' if linha else 'INCOMPLETA'}; o oculto: {'só no SÓ O MESTRE' if oculto else 'VAZOU'}",
             oferta and linha and oculto)]


# ---------- MO A MISSÃO OCULTA ----------
def vi(n):
    """(o jogador de ofício) o trabalho visto de quem nasceu depois da entrada das classes: conta desde o nascimento; e cada obra, saída e tratamento, uma vez"""
    import provas_catalogo as PC, oficio
    ev = lambda tp, ef=(), txt='', quem=('eu',): dict(tipo=tp, efeitos=[list(x) for x in ef], texto=txt, quem=list(quem)); fecha = ('obra', 'o1', 'fecha')
    evs = [ev('alquimia', [('obra', 'abre', {})]), ev('dormir'), ev('alquimia', [fecha]), ev('alquimia', [('obra', 'abre', {})]), ev('alquimia', [fecha]), ev('forjar', [fecha], 'Prova larga a obra: espada'),
           ev('cacar'), ev('luta'), ev('cacar'), ev('luta'), ev('cacar', [('pessoa', 'eu', 'marca.caca', 'poe', None)]), ev('cura', quem=('outro', 'eu')), ev('cura'), ev('cura')]
    conta = classe.conta_atos(evs, 'eu'); certo = conta == dict(levas=2, saidas_ermo=1, tratamentos=2)
    with rascunho():
        E, pid, _ = PC.praca(); ve = lambda: classe.vistos(E, pid)[0].get('obras', 0); sem = not E['gente'][pid]['marca'].get('vistos_ev'); ns = [ve()]
        for _ in range(2): quieto(oficio.continua, E, pid, PC._obra_pronta(E, pid, oficio.molde('arma', 0, familia='espada'))); ns.append(ve())
        estado.grava(E); ns.append(ve())
    return [('VI O TRABALHO VISTO de quem nasce agora conta desde o nascimento (na memória e no arquivo), uma vez por obra, por saída e por tratamento dado; a obra largada não conta', f"{conta}; obras do recém-nascido, passo a passo: {ns}", certo and sem and ns == [0, 1, 2, 2])]


def mo(n):
    import gente
    with rascunho():
        E = vila_classes()
        estado.aplica(E, 'gera', [['pessoa', 'nasce', 'bento', dict(nome='Bento', lugar='vila', nivel=20, atributos=dict(E['gente']['eu']['atributos']), maestria={'forja': 6}, moedas=100)]], texto='o banco')
        estado.aplica(E, 'gera', [['pessoa', 'bento', 'papel', 'poe', 'ferreiro']], texto='o banco')
        estado.grava(E)
        r0 = quieto(classe.reconhece, E, 'eu'); fechado = not (E['gente']['eu']['marca'].get('missoes'))
        _poe(E, gente.lembra(E, 'bento', 'eu', 'ajudou', 5) + [['pessoa', 'eu', 'maestria.forja', 'poe', 4]])
        sm = ' '.join(classe.so_mestre(E)); vc0 = ' '.join(classe.voce(E))
        quieto(classe.reconhece, E, 'eu'); ms = E['gente']['eu']['marca'].get('missoes') or {}
        abriu = 'bento' in ms; vc = ' '.join(classe.voce(E))
        m = ms.get('bento') or {}; pr = 0
        if m:
            if m['tipo'] in ('entrega', 'visita'): _poe(E, [['pessoa', 'eu', 'lugar', 'poe', m['alvo']]] if m['alvo'] in E['lugares'] else [['pessoa', 'eu', 'marca.missoes', 'poe', dict(ms, bento=dict(m, feito=True))]])
            elif m['tipo'] == 'caca': _poe(E, [['pessoa', 'eu', 'marca.abates', 'poe', m['abates0'] + m['n']]])
            quieto(classe.reconhece, E, 'eu')
            if estado.onde(E, 'eu') != 'vila': _poe(E, [['pessoa', 'eu', 'lugar', 'poe', 'vila']])
            pr0 = E['gente']['eu']['moedas'] + E['gente']['bento']['moedas']
            quieto(classe.missao_cumpre, E, 'eu', 'bento'); pr = E['gente']['eu']['moedas'] + E['gente']['bento']['moedas'] - pr0
        fechou = 'bento' in (E['mundo']['oculto'].get('missoes_fechadas') or [])
        # (o jogador de ofício) o alvo é lugar de gente (ou o ermo, na visita), nunca sala de masmorra; e quem não tem prata não promete
        estado.aplica(E, 'gera', [['lugar', 'nasce', f'sala{i}', dict(nome='a cozinha', em='na cozinha', tipo='sala')] for i in range(30)] + [['lugar', 'nasce', 'longe', dict(nome='Vila de Longe', tipo='vila')], ['lugar', 'nasce', 'mata', dict(nome='o Mato', em='no Mato', tipo='ermo')]], texto='o banco'); alvos = {}
        for i in range(60):
            q = f'q{i}'; E['gente'][q] = dict(E['gente']['bento'], nome=q, papel=('ferreiro', 'curandeiro', None)[i % 3]); z = classe._pedido(E, q, 'eu'); alvos.setdefault(z['tipo'], set()).add(E['lugares'][z['alvo']]['tipo']); z['ate'] = 9; E['gente'].pop(q)
        gente_la = {t for k in ('entrega', 'visita') for t in alvos.get(k, ())} <= {'vila', 'ermo'} and 'ermo' not in alvos.get('entrega', ())
        fr = [classe._missao_frase(dict(E, gente=dict(E['gente'], bento=dict(E['gente']['bento'], moedas=v))), 'bento', dict(tipo='visita', alvo='mata', ate=9, paga=25, n=2)) for v in (100, 4, 0)]
        _poe(E, [['pessoa', 'eu', 'marca.missoes', 'poe', dict(bento=dict(tipo='visita', alvo='mata', ate=99, paga=25, n=2, feito=True))], ['pessoa', 'eu', 'lugar', 'poe', 'longe']])      # "volte a ele": de longe não se dá por cumprido
        try: quieto(classe.missao_cumpre, E, 'eu', 'bento'); longe = False
        except SystemExit as e: longe = 'é lá que se dá' in str(e)
        diz_certo = 'paga 25 de prata' in fr[0] and 'hoje tem 4' in fr[1] and 'não tem prata' in fr[2] and all('no Mato' in x for x in fr)
        # (a equipe, feitiços) aonde se manda: o lugar de povo, e nunca a sala de uma masmorra; e o que um save de antes abriu numa sala, a mesa diz de novo
        X = copy.deepcopy(E); X['lugares'].update({f'cripta_{i}': dict(nome='o pátio de dentro', tipo='sala', em='no pátio de dentro', estoque={}) for i in range(60)}); X['lugares']['aldeia'] = dict(copy.deepcopy(X['lugares']['vila']), nome='a Aldeia', em='na Aldeia', tipo='aldeia'); alvos = set()
        for s in range(30): X['relogio']['semente'] = s; alvos.add((X['lugares'].get(classe._pedido(X, 'bento', 'eu')['alvo']) or {}).get('tipo'))
        X['mundo']['oculto']['missoes_fechadas'] = []; X['gente']['eu']['lugar'] = 'vila'; X['gente']['eu']['marca']['missoes'] = {'bento': dict(tipo='entrega', alvo='cripta_3', ate=X['relogio']['dia'] + 9, paga=25, n=2, dia=1, abates0=0)}; dito = ' '.join(quieto(classe.reconhece, X, 'eu') or []); novo = X['gente']['eu']['marca']['missoes']['bento']['alvo']
        aonde = 'sala' not in alvos and X['lugares'][novo]['tipo'] != 'sala' and 'O PEDIDO, MELHOR DITO' in dito and ' a a ' not in dito and ' a o ' not in dito
    ok = fechado and abriu and pr == 0 and fechou and 'PEDIDO' in vc and 'PEDIDO' not in vc0 and longe and gente_la and diz_certo
    return [("MO A MISSÃO OCULTA: o pedido de confiança selado abre só com a confiança (opinião 4) e o feito (a mão de Treinado no caminho dele); fechado, não vai à mesa; cumprido, paga do bolso de quem pede (a prata não nasce) e fecha",
             f"antes da confiança: {'selado' if fechado else 'ABERTO'}; com ela: {'abriu (' + m.get('tipo', '?') + ')' if abriu else 'NÃO ABRIU'}; à mesa só depois de aberto: {'sim' if 'PEDIDO' in vc and 'PEDIDO' not in vc0 else 'NÃO'}; "
             f"a prata somada antes e depois: {'igual' if pr == 0 else f'MUDOU {pr}'}; fechou: {'sim' if fechou else 'NÃO'}; o alvo é lugar de gente: {'sim' if gente_la else f'NÃO {alvos}'}; a paga que a bolsa não tem se diz: {'sim' if diz_certo else f'NÃO {fr}'}; de longe não se cumpre: {'sim' if longe else 'NÃO'}", ok),
            ("MO2 AONDE O PEDIDO DE CONFIANÇA MANDA: a um lugar de povo, e nunca à sala de uma masmorra; o que um save de antes abriu numa sala é refeito, e a mesa diz", f"30 sementes: {', '.join(sorted(str(a) for a in alvos))}; o de antes: {dito[:140] or 'CALADO'}", aonde)]


METAS = dict(CL1=cl1, CL2=cl2_b3, CL3=cl3, CL4=cl4, CL5=cl5, CL6=cl6, CL7=cl7_11, CL8=cl8, CL9=cl9, CL10=cl10, CL12=cl12, MO=mo, VI=vi)


def provas(n=1200, so=None):
    res = []
    for k, f in METAS.items():
        if so and k not in so and not (k == 'CL2' and 'B3' in so) and not (k == 'CL7' and 'CL11' in so): continue
        with rascunho():
            try: res += f(n if k in ('CL1', 'CL2', 'CL4') else max(300, n // 2) if k in ('CL5', 'CL6') else n)
            except SystemExit as e: res.append((k, f'QUEBROU: {e}', False))
    return res


def main():
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    n = int(pos[0]) if pos else 1200; so = op['so'].split(',') if op.get('so') else None
    print(f'BANCO DAS CLASSES (a parte 2, fase 4: CL1 a CL12, o B3 de todos juntos, a missão oculta) · N = {n}\n', flush=True)
    res = provas(n, so)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} metas passam.')
    return all(p for _, _, p in res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
