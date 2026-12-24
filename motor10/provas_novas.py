#!/usr/bin/env python3
"""provas_novas.py: MOTOR 10, AS PROVAS DAS TÉCNICAS NOVAS, DOS GESTOS DA ARMA E DA HORA CERTA (a etapa do Dia 310, a parte 8; a regra: projeto/etapa_310/regra_novas.md).

NV1 AS LINHAS: as 19 técnicas e os 9 gestos têm nome, frase de leigo e números que o motor lê; nenhum grau é mudo, nenhum cai, nenhum fere mais que ×1,40; o gesto não se aprende, não se sorteia, não se copia.
NV2 A ORDEM: cada uma sai pela ordem que a mesa escreve, e cobra o preço que a mesa diz; o que não pode é recusado antes do dado, com a frase, e a luta não se mexe.
NV3 O QUE ELA DIZ, ELA FAZ: o fogo, o sangue, o lugar do golpe, a carga, a pena no turno seguinte (e só nele), prender, puxar, afastar, sair de lado, a segunda seta, a guarda que abre quem erra.
NV4 A LUTA DE SEMPRE: sem ninguém fazer gesto, a luta é a mesma, dado por dado; ler as ordens não a muda; quem passa a ser comandado no meio ganha os dele; a luta guardada em arquivo volta igual.
NV5 O NOME INTEIRO: toda ordem é aceita com e sem acento e com o artigo; quem tem uma única de classe que começa pela mesma palavra faz a técnica com o nome inteiro, e a única com a palavra só.
NV6 A ENTRADA: a prata é a mesma, o estado é inteiro, a segunda vez recusa; cada técnica tem quem a ensine em dois lugares; o ensino passa pela porta de sempre; o mundo novo já nasce com ela.
NV7 OS GESTOS NA CONTA: a Hora Certa rende mais que o golpe comum em quem está aberto, a Guarda Fechada leva menos e prepara, o gesto da arma troca dano por outra coisa.
NV8 A MASMORRA E A CAÇA: quem comanda e usa os gestos não passa de 3 pontos de vitória acima de quem só ataca (senão a Hora Certa cai para +2 e ×1,25).
NV9 A BESTA: sai uma técnica por turno, e ela pesa em quase todo tiro de quem recarrega: nenhuma das pequenas passa de +15 no duelo de besta, do Iniciante ao Perito.
HB19 TRÊS ESCOLHAS: as 33 builds, contra um guarda e contra dois ladrões: nenhuma parada com menos de três ordens, e a maioria com três que pesam diferente.
Uso: python3 provas_novas.py [N] [so=NV1,HB19]      (N: as lutas de cada medida; sem ele, 300. As técnicas na luta de iguais: provas_habilidades.py, HB14 a HB16)
"""
import contextlib, copy, io, json, math, os, pickle, random, re, statistics, sys
import tabelas as T, tabelas_habilidades as H, tabelas_novas as N, tabelas_build as TB
import agora, bichos, estado, habilidade as HB, luta, mare, novas
import provas_habilidades as PH, provas_build as PB

R = PH.R; NOVAS = tuple(N.ARTES_NOVAS); GESTOS = tuple(N.GESTOS); TODAS = NOVAS + GESTOS; EU, ELE = 'Prova', 'o guarda'


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def _fim(nome, D, mais=''): mau = [k for k, v in D.items() if not v]; return nome, f"{len(D)} conferidas" + (f' · {mais}' if mais else '') + (': ERRADO: ' + ' · '.join(mau[:8]) if mau else ''), not mau
def _pc(x): return f'{x:.0f}%'
def _sem_artigo(k): return HB.nome(k).split(' ', 1)[1].lower()


# ---------- a cena de prova: quem tem a técnica, comandado, diante de um guarda de espada, tudo Raro, o nível 50 ----------
def quem(nm, fam, hb=None):
    if fam == 'cajado': return PH._de_cajado(nm, hb)
    if fam == 'besta': return PH._de_besta(nm, hb)
    if fam == 'arco': return PH.arqueiro(nm, hb)
    if fam in ('mãos', 'punho'): return PH._de_maos(nm, hb)
    return PH.lado(nm, hb, fam)


def arma_de(k): h = H.ARTES[k]; return 'cajado' if h.get('mana') else (h.get('armas') or ('espada',))[0]
def longe_de(k): return 3 if arma_de(k) in ('arco', 'besta') else 1


def monta(k, g=3, casas=None, contra=None, manda=True, fam=None, outros=0, sem=1):
    """(S, eu, ele): a luta parada antes do primeiro turno, com os dois à distância certa. `outros`: mais guardas ao lado dele"""
    f = quem(EU, fam or arma_de(k), {k: g} if k in N.ARTES_NOVAS else None); f['controla'] = manda; contra = contra or ('mãos' if arma_de(k) == 'punho' else 'espada')      # (as de mãos, contra quem também luta de mãos)
    luta.semente(sem); S = luta.nova([f], [quem(ELE, contra)] + [quem(f'guarda {i + 2}', contra) for i in range(outros)], 'perto', quieto=False); luta.corre(S, interativo=True)
    eu, ele = luta.por_nome(S, EU), luta.por_nome(S, ELE); c = casas or longe_de(k)
    for e in S['L']:
        if e['lado'] == 'B': e['x'] = eu['x'] + c * luta.frente(eu)
    if H.ARTES[k].get('mana'): eu['mana_max'] = max(eu.get('mana_max') or 0, 20); eu['mana'] = eu['mana_max']
    return S, eu, ele


def poe_estado(S, eu, ele, x):
    if x == 'chao': ele['chao'] = True
    elif x == 'preso': ele.setdefault('est', {})['preso'] = 2
    elif x == 'sangra': ele['filetes'].append([2, 3, 'prova', False])
    elif x == 'tonto': ele['atordoado'] = 1
    elif x == 'folego': ele['fol'] = 0
    elif x == 'errou': ele['abriu'] = S['r'] + 1
    elif x == 'agressor': eu['agressor'] = ele['nome']


def pronta(k, **q):
    """a cena com o que a linha pede já posto (o estado do outro, o agressor)"""
    S, eu, ele = monta(k, **q); so = H.ARTES[k].get('so_em')
    if so: poe_estado(S, eu, ele, so[0])
    return S, eu, ele


def copia(S): S2 = pickle.loads(pickle.dumps(S)); return S2, luta.por_nome(S2, EU), luta.por_nome(S2, ELE)
def turno(S, nome):
    """o turno de um só, com a ordem que está de pé (e mais ninguém age)"""
    S['r'] = max(1, S['r']); S['fila'] = [nome, '-']; n = len(S['log'])
    f = luta.por_nome(S, nome); S['fila'] = [nome] + [x['nome'] for x in S['L'] if x is not f and x['estado'] == 'pe'][:1]; luta.passo(S); S['fila'] = []; return S['log'][n:]


def faz(k, n=60, sem=0, antes=None, **q):
    """a técnica solta n vezes, cada uma na cena fresca e com o seu dado: [(S, eu, ele, o que saiu no registro)]. Só ela: sem o resto do turno"""
    S0, eu, ele = pronta(k, **q)
    if antes: antes(S0, eu, ele)
    out = []
    for i in range(n):
        S, a, b = copia(S0); luta.semente(5000 + sem + i); j = len(S['log']); a['_ra'] = 2; HB.arte_faz(S, a, k, None if H.ARTES[k]['alvo'] in ('si', 'volta') else ELE); out.append((S, a, b, S['log'][j:]))
    return out


def dado(): return pickle.dumps(luta.D.r.getstate() if luta.D.r else None) + pickle.dumps(random.getstate())
def seca(S, texto):
    """a frase da recusa da ordem, ou None se ela passou; e se nem o dado nem a luta se mexeram"""
    S2 = pickle.loads(pickle.dumps(S)); a, d = json.dumps([S2['ordens'], [(f['nome'], f['pv'], f['fol'], f.get('mana'), f['x']) for f in S2['L']]], default=str), dado(); m = recusa(luta.ordem, S2, f'{EU}: {texto}')
    return m, d == dado() and (m is None or a == json.dumps([S2['ordens'], [(f['nome'], f['pv'], f['fol'], f.get('mana'), f['x']) for f in S2['L']]], default=str))


# ---------------------------------------------------------------- AS PROVAS ----------------------------------------------------------------
LIDOS = {'acerto', 'dano', 'queima', 'sangra', 'pernas', 'cabeca', 'puxa', 'afasta', 'recua', 'cega', 'quebra', 'golpes', 'prende', 'derruba', 'tonteia', 'dado', 'alvos', 'defesa', 'devolve', 'abre'}      # os números que o executor sabe usar


def nv1(n):
    D = {}
    for k in TODAS:
        h, c = H.ARTES[k], H.HABILIDADES[k]; nm = HB.nome(k); g = h['g']; fr = N.frase(k, 0); topo = N.GESTO_TOPO + 1 if k in GESTOS else 6
        D[f'{nm}: seis casas em cada número, e todos lidos pelo motor'] = set(g) <= LIDOS and all(isinstance(v, tuple) and len(v) == 6 for v in g.values())
        D[f'{nm}: a frase de leigo sai inteira'] = 15 <= len(fr) <= 175 and '{' not in fr and not re.search(r'[_—–]', fr + c['faz'] + nm + c['custo'])
        D[f'{nm}: a frase cabe na linha da luta sem corte'] = max(len(N.frase(k, i).replace(f', sem gastar ação{novas.SO_UMA}', '')) for i in range(6)) <= N.FRASE_CABE
        D[f'{nm}: nenhum golpe passa de ×1,40, nem de +8 no acerto'] = max(g.get('dano') or (1,)) <= 1.40 and max(g.get('acerto') or (0,)) <= 8
        def num(v): return v[0] * (v[1] if len(v) > 1 else 1) if isinstance(v, tuple) else T.media(v) if isinstance(v, str) and hasattr(T, 'media') else sum(int(x) * (int(y) + 1) / 2 for x, y in re.findall(r'(\d+)d(\d+)', v)) if isinstance(v, str) else float(v)
        cai = [c_ for c_, v in g.items() for i in range(1, topo) if (num(v[i]) > num(v[i - 1]) if c_ in ('cega', 'quebra') else num(v[i]) < num(v[i - 1]))]
        D[f'{nm}: nenhum grau perde o que o de baixo tinha'] = not cai
        if k in NOVAS: D[f'{nm}: nenhum grau é mudo'] = all(any(v[i] != v[i - 1] for v in g.values()) for i in range(1, 6)); D[f'{nm}: diz em poucas palavras o que faz (a MESA)'] = 5 <= len(TB.curta(k)) <= 28
        else: D[f'{nm}: o gesto não ocupa vaga, não tem mestre nem nó, e a mão o faz subir'] = c.get('gesto') is True and not c['origens'] and h.get('arvore') is None and any(len(set(v[:topo])) > 1 for v in g.values())
        D[f'{nm}: a frase está na oferta e nas ordens'] = TB.faz(k, 0).startswith(fr[:20])
    sem = [k for k, h in H.HABILIDADES.items() if 'Me' in h['origens'] and not H.apelao(k) and not 5 <= len(TB.curta(k)) <= 28]; D[f"tudo o que se ensina tem a frase curta da MESA{': ' + ', '.join(sem) if sem else ''}"] = not sem
    fams = [x for x in ('espada', 'adaga', 'machado', 'montante', 'lança', 'alabarda', 'maça', 'martelo', 'malho', 'arco', 'besta', 'punho', 'cajado')]
    D['cada família de arma tem o gesto dela, e um só'] = all(sum(x in (h['armas'] or ()) for h in N.GESTOS.values()) == 1 for x in fams)
    E, pid = PB.nascido('guarda', 'a')
    D['o estado recusa quem quer aprender um gesto'] = all('ninguém o aprende' in str(_erro_de(E, pid, k)) for k in GESTOS)
    D['o gesto fora das listas que dão, sorteiam e copiam'] = not any(k in x for k in GESTOS for x in [H.ARTES_DE_ANTES] + list(H.ESTALO_LISTA.values()) + [HB.artes_da_familia(f, None) for f in fams]) and not any(k in mare.artes_do_catalogo() for k in TODAS)
    rg = _regra()
    if rg: D.update({f'{HB.nome(k)}: o livro da regra diz os números que o motor usa': linha_md(k) in rg for k in TODAS + SUBIRAM})
    return _fim('NV1 AS LINHAS (19 técnicas e 9 gestos)', D)


# ---------- A TABELA DO LIVRO: os números da regra escrita saem daqui (`python3 provas_novas.py tabela`), e a NV1 confere que o texto da regra ainda os diz ----------
SUBIRAM = ('corte_brasa', 'passo_fantasma', 'arco_aco', 'estocada_longa', 'gancho', 'giro_malho', 'empurrao', 'tiro_firme', 'flecha_brasa')      # as nove pequenas das árvores de arma que subiram
CAMPO = dict(dado='dado {}', dano='dano {}', golpes='golpes {}', acerto='acerto {}', alvos='até {} alvos', defesa='Defesa {}', queima='queima {} do dano por 3 rodadas', sangra='sangra {} do dano por 3 rodadas', pernas='carga de pernas {}', cabeca='carga de cabeça {}',
             cega='o outro golpeia pior, {} no turno seguinte', quebra='a armadura melhor que a arma vale só {}', prende='preso (turnos) {}', tonteia='tira (ações) {}', puxa='puxa (casas) {}', afasta='afasta (casas) {}', recua='recua (casas) {}', devolve='fôlego de volta {}')


def _casas_md(k):
    """os números da linha, casa a casa, como o livro os escreve"""
    g = H.ARTES[k]['g']; topo = N.GESTO_TOPO + 1 if k in GESTOS else 6; out = []
    um = lambda c, x: f'{x:+d}' if c in ('acerto', 'defesa') else f'{100 * x:.0f}%' if c in ('dano', 'quebra') else f'{100 * x[0]:.0f}%' if c in ('queima', 'sangra') else str(x[0]) if c == 'cega' else str(x)
    for c, d in CAMPO.items():
        if c not in g or not any(g[c][:topo]): continue
        v = [um(c, x) for x in g[c][:topo]]; d = d.replace('por 3', f'por {g[c][0][1]}') if c in ('queima', 'sangra') else d; out.append(d.format(v[0] if len(set(v)) == 1 else '·'.join(v)))
    return '; '.join(out).replace('-', '−')


def linha_md(k):
    import tabelas_arvore as A
    h = H.ARTES[k]; c = H.HABILIDADES[k]; nm = HB.nome(k); onde = f"{A.ARVORES[h['arvore']]['nome']}, {A.ARVORES[h['arvore']]['ramos'][h['ramo']]['nome']}" if h.get('arvore') else ' ou '.join(h['armas']) if h['armas'] else 'qualquer arma'
    if k in GESTOS: return f"| **{HB.Nome(k)}** | {onde} | {c['custo']} | {h['faz']} | {_casas_md(k)} |"
    med = ' · '.join(f'{x:+.1f}'.replace('.', ',').replace('-', '−') for x in (c['medido'] or ())[:4])
    return f"| {onde} | **{HB.Nome(k)}** | {c['custo']} | {h['faz']} | {_casas_md(k)} | {med} ({h['cena']}) |"


def _regra():
    arq = os.path.join(PB.AQUI, 'projeto', 'etapa_310', 'regra_novas.md'); return open(arq, encoding='utf-8').read() if os.path.exists(arq) else ''


def _erro_de(E, pid, k):
    E = copy.deepcopy(E)
    try:
        r = quieto(estado.aplica, E, 'gera', [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem='mestre', grau=0)]], texto='a prova'); return 'aprendeu' if k in (E['gente'][pid].get('habilidades') or {}) else str(r)
    except (SystemExit, Exception) as e: return str(e)


def nv2(n):
    D = {}
    for k in TODAS:
        h = H.ARTES[k]; nm = HB.nome(k); S, eu, ele = pronta(k); o = next((x for x in agora.opcoes(S, eu) if x['k'] == k), None)
        D[f'{nm}: a mesa a mostra, com a ordem, o que faz e o preço'] = bool(o and o['pode'] and o['ordem'].startswith('fazer ') and o['faz'] and o['preco'])
        if not o or not o['pode']: continue
        saiu = 0
        for s in range(6):
            S2, a, b = copia(S); luta.semente(300 + s); quieto(luta.ordem, S2, f"{EU}: {o['ordem']}"); t = ' '.join(turno(S2, EU)).lower(); saiu += (_sem_artigo(k) in t) or k == 'guarda_fechada' and 'fecha a guarda' in t
            D[f'{nm}: uma vez por turno, e não duas'] = D.get(f'{nm}: uma vez por turno, e não duas', True) and a['arte_t'] == a['turnos_n'] and t.count(_sem_artigo(k) + ')') <= max(1, HB._an(k, 'golpes', 3, 1))
        D[f'{nm}: a ordem da mesa sai na luta'] = saiu == 6
        fo, mn = HB._arte_custo(S, eu, k, HB._arte_arma(S, eu, k)); pv = max(1, int(eu['pvmax'] * h['pv'])) if h.get('pv') else 0; diz = o['preco']; f0 = eu['folmax'] - 4
        paga = {(f0 - a['fol'], (eu.get('mana') or 0) - (a.get('mana') or 0), eu['pv'] - a['pv']) for S2, a, b, _ in faz(k, 25, antes=lambda S, a, b: a.update(fol=f0))}
        D[f'{nm}: cobra o que a mesa diz ({diz})'] = paga == {(fo - (HB._an(k, 'devolve', 0, 0) or 0), mn, pv)} and (f'{mn} de Mana' in diz if mn else f'{fo} de fôlego' in diz if fo else 'sem custo' in diz or 'as ações do turno' in diz) and (f'{pv} do seu PV' in diz if pv else 'PV' not in diz)
    # o que não pode é recusado antes do dado
    def cai(rot, k, muda, tem, texto=None, **q):
        S, eu, ele = pronta(k, **q); muda(S, eu, ele); m, limpo = seca(S, texto or f'fazer {_sem_artigo(k)} em {ELE}'); D[f'recusada: {rot}'] = bool(m) and tem in m and limpo
    solta = lambda S, eu, ele: ele.update(chao=False, atordoado=0, fol=ele['folmax'], abriu=-1, aberto=-1, filetes=[], est={})
    cai('a Hora Certa em quem não está aberto', 'hora_certa', solta, 'pede um inimigo no chão'); cai('o Bote em quem está inteiro', 'bote_tocaia', solta, 'pede um inimigo')
    cai('a Cobrança em quem não o acertou', 'cobranca', lambda S, eu, ele: eu.update(agressor=None), 'acertou por último'); cai('a Areia em quem já caiu nela', 'areia_olhos', lambda S, eu, ele: novas.pega('areia_olhos', [ele]), 'já caiu nela')
    cai('o gesto que saiu no turno de antes', 'passo_lado', lambda S, eu, ele: eu.update(gesto_t={'passo_lado': eu['turnos_n']}), 'volta no turno que vem'); cai('a Ombrada sem escudo', 'ombrada', lambda S, eu, ele: eu.update(escudo=None), 'escudo no braço')
    cai('sem Mana', 'dardo_mana', lambda S, eu, ele: eu.update(mana=0), 'Mana'); cai('a Faca na Costela de espada na mão', 'faca_costela', lambda *a: None, 'adaga na mão', fam='espada'); cai('as Duas Setas de lança na mão', 'duas_setas', lambda *a: None, 'arco na mão', fam='lança', casas=1)
    cai('num nome que não existe', 'hora_certa', lambda *a: None, 'em quem?', texto='fazer hora certa em Zé')
    return _fim('NV2 A ORDEM (a que a mesa escreve sai, e cobra o que diz; o que não pode cai antes do dado)', D)


def _jogadas(t, nome): return [float(x.replace(',', '.')) for l in t for x in re.findall(rf'^  {re.escape(nome)} (?:golpeia|atira em) {EU}[^:]*: ([\d,]+) contra', l)]


def nv3(n):
    D = {}; v = max(80, min(n, 300)); an = HB._an
    # o lugar do golpe
    for k in [k for k in TODAS if H.ARTES[k].get('parte')]:
        onde = [p for S, a, b, _ in faz(k, v) for p, _g in b['feridas']]; D[f'{HB.nome(k)}: a ferida é sempre d{"a" if H.ARTES[k]["parte"] in ("cabeça",) else "e"} {H.ARTES[k]["parte"]} ({len(onde)} em {v})'] = set(onde) <= {H.ARTES[k]['parte']}
    # o fogo e o sangue que ficam
    for k, c, fonte in (('carvao_vivo', 'queima', 'fogo'), ('dose_ruim', 'sangra', f'arte:{EU}'), ('cipo_espinho', 'sangra', f'arte:{EU}')):
        L = faz(k, v); pegou = [(eu, ele) for S, eu, ele, t in L if ele['pv'] < ele['pvmax']]; D[f'{HB.nome(k)}: quem é ferido {"arde" if c == "queima" else "sangra"} por {an(k, c, 3)[1]} rodadas'] = len(pegou) > v // 5 and all(any(x[2] == fonte and x[1] == an(k, c, 3)[1] for x in e['filetes']) for _, e in pegou)
        D[f'{HB.nome(k)}: quem não é ferido não {"arde" if c == "queima" else "sangra"}'] = all(not e['filetes'] for S, _, e, t in L if e['pv'] == e['pvmax'])
    # as cargas: a técnica junta mais que o golpe comum da mesma arma
    for k in [k for k in TODAS if 'pernas' in H.ARTES[k]['g'] or 'cabeca' in H.ARTES[k]['g']]:
        c = 'pernas' if 'pernas' in H.ARTES[k]['g'] else 'cabeca'; tem = []; sem_ = []
        for S, a, b, t in faz(k, v): tem.append(b['barra'][c] + 100 * bool(b['chao'] if c == 'pernas' else b['perde_turno']))
        S0, *_ = pronta(k)
        for i in range(v): S, a, b = copia(S0); luta.semente(5000 + i); S['carga_cabeca'] = True; luta.golpe(S, a, b, luta.arma_de(S, a), livre='golpe'); sem_.append(b['barra'][c] + 100 * bool(b['chao'] if c == 'pernas' else b['perde_turno']))
        D[f'{HB.nome(k)}: enche a carga de {"pernas" if c == "pernas" else "cabeça"} ({statistics.mean(tem):.1f} contra {statistics.mean(sem_):.1f} do golpe comum)'] = statistics.mean(tem) > statistics.mean(sem_) + 1
    # golpeia pior no turno seguinte dele, e só nele: o mesmo dado, com e sem
    for k in [k for k in NOVAS if 'cega' in H.ARTES[k]['g']]:
        q = an(k, 'cega', 3)[0]; bem = mal = depois = 0
        for S, a, b, t in faz(k, 40, sem=700):
            if not b.get('areia'): continue
            S1, _, b1 = copia(S); S2, _, b2 = copia(S); b2.pop('areia'); luta.semente(9); x = _jogadas(turno(S1, ELE), ELE); luta.semente(9); y = _jogadas(turno(S2, ELE), ELE)
            if x and y: bem += abs((x[0] - y[0]) - q) < 1e-6; mal += abs((x[0] - y[0]) - q) >= 1e-6
            depois += novas.pena(b1) != 0 and b1['turnos_n'] > b1['areia'][1]
            S1['fila'] = []; luta.semente(9); turno(S1, ELE); depois += novas.pena(b1) != 0
        D[f'{HB.nome(k)}: {novas._menos(q)} no acerto dele no turno seguinte, e nada no outro'] = bem > 5 and not mal and not depois
    # prender: na luta com magia e na sem magia, por um turno dele
    for k in ('sinal_amarra', 'agarrao'):
        L = [x for x in faz(k, 60) if novas._preso(x[0], x[2]) and not x[2]['preso']]; ok = len(L) > 5      # (fora a ferida grave na perna, que prende de outro jeito e até o fim)
        for S, a, b, t in L: ok &= luta._nao_anda(S, b); turno(S, ELE); ok &= not (b.get('est') or {}).get('preso')
        D[f'{HB.nome(k)}: preso no turno seguinte, e solto depois dele ({"com" if L and L[0][0].get("magia") else "sem"} magia na luta)'] = ok
    # as casas
    for k, casas, dx in (('cipo_espinho', 3, -1), ('virote_joga', 3, 1), ('ombrada', 1, 1), ('ponta_cajado', 1, 1)):
        L = [(a, b) for S, a, b, t in faz(k, v, casas=casas) if b['pv'] < b['pvmax'] and b['estado'] == 'pe']; D[f'{HB.nome(k)}: {"puxa" if dx < 0 else "empurra"} uma casa quem ela fere'] = len(L) > v // 5 and all(abs(b['x'] - a['x']) == casas + dx for a, b in L)
    L = faz('passo_lado', v); D['o Passo de Lado: sai uma casa, e ninguém o acerta por isso'] = all(abs(b['x'] - a['x']) == 2 and a['pv'] == a['pvmax'] for S, a, b, t in L)
    # derruba, a Firmeza, a voz
    L = faz('ajoelha', v); D['o Ajoelha: põe no chão quem a Firmeza não segura, sem tirar PV'] = sum(b['chao'] for *_, b, t in L) > v // 5 and all(b['pv'] == b['pvmax'] for *_, b, t in L)
    L = faz('berro_feira', v, casas=2, outros=6); q = [sum(bool(e.get('areia')) for e in S['L']) for S, a, b, t in L]; D[f'o Berro de Feira: até {an("berro_feira", "alvos", 3)} inimigos a 3 casas, sem ferir'] = 0 < max(q) <= an('berro_feira', 'alvos', 3) and all(e['pv'] == e['pvmax'] for S, *_ in L for e in S['L'])
    L = faz('berro_feira', 30, casas=5); D['o Berro de Feira: a 5 casas ninguém o ouve'] = all(not b.get('areia') for *_, b, t in L)
    # duas setas, e a segunda no seguinte
    D['as Duas Setas: duas por puxada'] = all(sum('as Duas Setas' in l for l in t) == 2 for *_, t in faz('duas_setas', 40))
    L = faz('duas_setas', v, outros=3, antes=lambda S, a, b: b.update(pv=1)); setas = [[l for l in t if 'as Duas Setas' in l] for S, a, b, t in L if b['estado'] != 'pe' and any(e['lado'] == 'B' and e['estado'] == 'pe' for e in S['L'])]; D['as Duas Setas: caiu o primeiro, a outra vai no seguinte'] = sum(len(x) == 2 and 'no guarda (' not in x[1] for x in setas) > 5 and all(len(x) == 2 and ('no guarda (' not in x[1] or re.search('erra|aparado', x[0])) for x in setas)
    # a armadura melhor que a arma
    for k in ('veia_pedra', 'faca_costela'):
        S, a, b = monta(k); w = luta.arma_de(S, a); a['_arte'] = dict(k=k, gr=3); f0 = a['fol']; q = novas.quebra(a, w, dict(cat=w['cat'] + 1), True, None); D[f'{HB.nome(k)}: só contra a armadura melhor que a arma, e sem cobrar fôlego a mais'] = q == an(k, 'quebra', 3) and a['fol'] == f0 + 1 and novas.quebra(a, w, dict(cat=w['cat']), True, None) is None and novas.quebra(a, w, dict(cat=w['cat'] + 1), True, .1) == .1
    # o robô com a arma leve: a que vence armadura só sai contra a armadura melhor que a arma (contra a igual, o fôlego a mais não se paga)
    for k, fam in (('veia_pedra', 'adaga'), ('faca_costela', 'adaga'), ('veia_pedra', 'espada')):
        S, a, b = monta(k, fam=fam); w = luta.arma_de(S, a); igual = novas.robo(S, a, k, w); [pc.update(cat=w['cat'] + 1) for pc in b['partes'].values() if pc]; melhor = novas.robo(S, a, k, w); D[f"{HB.nome(k)}, o robô de {fam}: contra a armadura igual, {'não' if fam == 'adaga' else 'também'}; contra a melhor, sim"] = (igual is False) == (fam == 'adaga') and melhor is not False
    # a que não gasta ação: os golpes do turno são os de sempre
    def golpes(o):
        c = 0
        for i in range(30): S, a, b = monta('areia_olhos'); luta.semente(60 + i); luta.ordem(S, f'{EU}: {o}'); c += sum(l.startswith(f'  {EU} golpeia') and 'Areia' not in l for l in turno(S, EU))
        return c
    D['a Areia nos Olhos: não gasta ação'] = abs(golpes(f'fazer areia nos olhos em {ELE}') - golpes(f'atacar {ELE}')) <= 3
    # o sangue que a Cobrança cobra nunca derruba
    D['a Cobrança: com 1 de PV, não se mata'] = all(a['pv'] == 1 for S, a, b, t in faz('cobranca', 10, antes=lambda S, a, b: a.update(pv=1)))
    # os estados que a Hora Certa e o Bote aceitam, um a um
    for k in ('hora_certa', 'bote_tocaia'):
        for x in H.ARTES[k]['so_em']:
            S, a, b = monta(k); poe_estado(S, a, b, x); m, _ = seca(S, f'fazer {_sem_artigo(k)} em {ELE}'); D[f'{HB.nome(k)}: vale em quem está {N.ESTADOS[x]}'] = m is None
    # a Guarda Fechada
    S, a, b = monta('guarda_fechada'); a['fol'] -= 3; d0, f0 = luta.defesa(S, b, a) if hasattr(luta, 'defesa') else None, a['fol']; HB.arte_faz(S, a, 'guarda_fechada'); q = an('guarda_fechada', 'defesa', a['hab']['guarda_fechada'])
    D[f'a Guarda Fechada: +{q} na Defesa e 1 de fôlego de volta'] = a['pele_f'] == q and a['fol'] == f0 + 1
    erra = lambda casas: [(S2, a2, b2, t) for S2, a2, b2, t in _guarda(casas, 40)]
    G = erra(1); er = [(b2, t) for S2, a2, b2, t in G if any(re.search(r'(erra|aparado)', l) for l in t if l.startswith(f'  {ELE}'))]; D[f'a Guarda Fechada: quem erra colado fica ABERTO ({len(er)} de {len(G)})'] = len(er) > 10 and all(b2.get('abriu', -1) >= 1 and any('está com a guarda ABERTA' in l for l in t) for b2, t in er)
    D['a Guarda Fechada: quem acertou tudo não se abre'] = all(b2.get('abriu', -1) < 1 for S2, a2, b2, t in G if not any(re.search(r'(erra|aparado)', l) for l in t if l.startswith(f'  {ELE}')))
    D['a Guarda Fechada: quem erra de longe (o arco a 5 casas) não se abre'] = all(b2.get('abriu', -1) < 1 for S2, a2, b2, t in _guarda(5, 25, 'arco'))
    S2, a2, b2, t = next(x for x in G if x[2].get('abriu', -1) >= 1); D['a Guarda Fechada: a luta para para ele cobrar, e a mesa oferece a Hora Certa'] = any('guarda ABERTA' in x for x in S2['paradas']) and any(o['k'] == 'hora_certa' and o['pode'] and recusa(luta.ordem, copia(S2)[0], f"{EU}: {o['ordem']}") is None and re.match(r'acerta \+\d+ e fere \d+% mais.*: .* errou na sua guarda$', o['faz']) for o in agora.opcoes(S2, a2)) and 'errou na sua guarda' in ' '.join(agora.linhas(S2))
    S3, a3, b3 = copia(S2); luta.semente(1); turno(S3, EU); D['a Guarda Fechada: a Defesa a mais acaba no próximo turno dele'] = not a3.get('pele_f')
    S3, a3, b3 = copia(S2); S3['r'] = b3['abriu'] + 1; D['a Guarda Fechada: a abertura passa'] = not novas.esta(S3, a3, b3, 'errou')
    # (o conferente) quatro que erram na mesma guarda: os quatro se abrem, e a luta para uma vez só
    muitos = paradas = 0
    for i in range(20):
        S, a, b = monta('guarda_fechada', outros=3, sem=i); HB.arte_faz(S, a, 'guarda_fechada'); S['paradas'] = []; luta.semente(1800 + i)
        for e in [x for x in S['L'] if x['lado'] == 'B']: turno(S, e['nome'])
        ab = sum(x.get('abriu', -1) >= S['r'] for x in S['L']); muitos += ab > 1; paradas = max(paradas, sum('guarda ABERTA' in x for x in S['paradas']))
    D[f'a Guarda Fechada: vários se abrem na mesma guarda ({muitos} de 20), e a luta para uma vez ({paradas})'] = muitos > 5 and paradas == 1
    ruins = []                                              # (o conferente) quem guardou por estar sem fôlego: a parada não manda fazer o que a luta recusa
    for i in range(20):
        S, a, b = monta('guarda_fechada', sem=i); a['fol'] = 0; HB.arte_faz(S, a, 'guarda_fechada'); S['paradas'] = []; luta.semente(2800 + i); turno(S, ELE)
        ruins += [o for x in S['paradas'] for o in re.findall('`([^`]+)`', x) if recusa(luta.ordem, copia(S)[0], o)]
    D[f"a Guarda Fechada: a parada só escreve ordem que a luta aceita{': ' + ruins[0] if ruins else ''}"] = not ruins
    # (o conferente) a areia é da mão livre: nada da arma que está na outra vai nela, nem se gasta
    S, a, b = monta('areia_olhos', fam='besta', casas=2); HB.arte_faz(S, a, 'areia_olhos', ELE); D['a Areia nos Olhos: a besta continua carregada'] = a['recarga'] == 0
    S, a, b = monta('areia_olhos', fam='besta', casas=2); a.update(recarga=1, _ra=2); D['a Areia nos Olhos: sai com a besta por recarregar'] = HB.arte_pode(S, a, 'areia_olhos', ELE)[0] == 'sim'
    def arma_viva(S, a, b): a['arma'].update(veneno=2, efeitos=dict(derruba=True, vampira=.5, sangria=(.3, 3, False, False), expoe=True, brasa=True)); a.update(pv=a['pv'] - 50, uni_na_mao=[['remate', {}]], conta_golpes=True)
    L = faz('areia_olhos', v, antes=arma_viva); pegou = [x for x in L if x[2]['pv'] < x[2]['pvmax']]
    D['a Areia nos Olhos: o efeito, a dose e o remate que estão na arma ficam na arma'] = len(pegou) > v // 5 and all(a['pv'] == a['pvmax'] - 50 and not b['chao'] and not b['filetes'] and b['exposto'] < S['r'] and not b.get('veneno') and a['arma']['veneno'] == 2 and a.get('uni_na_mao') and 'derruba' not in a['usou'] for S, a, b, t in pegou)
    D['a Areia nos Olhos: a arma não se gasta nem conta como usada, e o primeiro golpe da luta ainda está por vir'] = all(S['itens'][a['arma']['item']]['dur'][0] == S['itens'][a['arma']['item']]['dur'][1] and a['arma']['item'] not in S['usadas'] and not a.get('classe_bateu') and not a.get('classe_golpes') for S, a, b, t in L)
    S, a, b = monta('areia_olhos'); a['raro'] = 'peso_mao'; a['_arte'] = dict(k='areia_olhos', gr=3); D['a Areia nos Olhos: não é técnica de dano (o Peso da Mão não sobe com terra)'] = not HB.tecnica_dano(a)
    # (o conferente) na besta, que dá um tiro e recarrega, três delas somam a metade: no golpe, no fogo e no número da tela
    for k in ('tiro_firme', 'flecha_brasa', 'veia_pedra', 'virote_joga'):
        ac, dn = an(k, 'acerto', 3), an(k, 'dano', 3); x = _no_golpe(k, 'besta'); y = _no_golpe(k, 'espada' if k == 'veia_pedra' else 'arco') if k != 'virote_joga' else None; m = k != 'virote_joga'
        D[f"{HB.nome(k)}: na besta {'soma a metade' if m else 'vai inteiro (é dela)'} (acerto {x['acerto']:+d}, dano ×{x['dano']:.2f})"] = x['acerto'] == (ac // 2 if m else ac) and abs(x['dano'] - (1 + (dn - 1) / 2 if m else dn)) < 1e-9 and (not y or (y['acerto'], y['dano']) == (ac, dn))
    q = an('flecha_brasa', 'queima', 3)[0]
    for fam, x in (('besta', .5), ('arco', 1)):
        L = [(b['pvmax'] - b['pv'], b['filetes']) for S, a, b, t in faz('flecha_brasa', v, fam=fam, casas=3, antes=lambda S, a, b: a['hab'].update(flecha_brasa=3)) if b['pv'] < b['pvmax'] and b['estado'] == 'pe' and b['filetes']]; D[f"a Flecha de Brasa: {'na besta, a metade do fogo' if x < 1 else 'no arco, o fogo inteiro'} ({len(L)} em {v})"] = len(L) > v // 5 and all(fl[0][0] == max(1, int(d * q * x)) for d, fl in L)
    for k, fam in (('veia_pedra', 'besta'), ('veia_pedra', 'espada'), ('tiro_firme', 'besta'), ('tiro_firme', 'arco'), ('virote_joga', 'besta')):
        S, a, b = monta(k, fam=fam, casas=1 if fam == 'espada' else 4); a['hab'][k] = 3; o = next(o for o in agora.opcoes(S, a) if o['k'] == k); m = k != 'virote_joga' and fam == 'besta'; D[f"{HB.nome(k)}: a linha da luta {'diz' if m else 'não diz'} que soma a metade ({fam})"] = (N.NA_BESTA in o['preco']) == m and any(N.NA_BESTA in l for l in agora.linhas(S)) == m
    H.ARTES['trn'] = dict(H.ARTES['corte_brasa'], de=('corte_brasa', 'veia_pedra')); H.HABILIDADES['trn'] = dict(H.HABILIDADES['corte_brasa'], armas=None); w = monta('tiro_firme', fam='besta', casas=4)[1]['arma']
    D['a trança que leva uma das três também soma a metade na besta, e o `ver` o diz'] = novas.no_golpe('trn', 3, w).get('meia') is True and not novas.no_golpe('trn', 3, dict(w, recarga=0)).get('meia') and any('na besta' in l for l in HB._ver_arte('trn')) and any('na besta' in l for l in HB._ver_arte('tiro_firme')) and not any('na besta' in l for l in HB._ver_arte('virote_joga') + HB._ver_arte('corte_brasa')); del H.ARTES['trn'], H.HABILIDADES['trn']
    return _fim('NV3 O QUE ELA DIZ, ELA FAZ', D)


def _no_golpe(k, fam, g=3):
    """o que a técnica põe no golpe desta arma (o `_arte` da ficha, na hora em que o golpe sai)"""
    S, a, b = monta(k, g=g, fam=fam, casas=3 if fam in ('arco', 'besta') else 1); a.setdefault('hab', {})[k] = g; x = []; g0 = luta.golpe; luta.golpe = lambda S, a, e, w, **q: x.append(dict(a['_arte']))
    try: HB.arte_faz(S, a, k, ELE)
    finally: luta.golpe = g0
    return x[0]


def _guarda(casas, m, contra='espada'):
    """o guarda ataca, um turno, quem está na Guarda Fechada"""
    out = []
    for i in range(m):
        S, a, b = monta('guarda_fechada', casas=casas, contra=contra, sem=i); HB.arte_faz(S, a, 'guarda_fechada'); S['paradas'] = []; luta.semente(800 + i); t = turno(S, ELE); out.append((S, a, b, t))
    return out


ORDENS = ('atacar', 'atacar agressiva', 'folego', 'atacar', 'recuar', 'atacar defensiva', 'segurar')
def _joga(m, i, q, seed, manda, vale=True, le=False):
    """uma luta inteira de uma build do berço (contra um guarda, dois lobos ou dois homens), pelo robô ou com as ordens de sempre; devolve o registro e como todos acabaram"""
    velho, N.GESTO_VALE = N.GESTO_VALE, vale
    try:
        luta.semente(seed); fa = PB.da_build(m, i); fa.update(nome=EU, id='eu', **({'controla': True} if manda else {}))
        B = [dict(PB.do_antes('guarda'), nome='g', id='g1')] if q == 0 else [dict(bichos.bicho('lobo'), nome=f'lobo {j + 1}') for j in range(2)] if q == 1 else [dict(PB.do_antes('caça'), nome='c1', id='c1'), dict(PB.da_build('guarda', 1), nome='c2', id='c2')]
        S = luta.nova([fa], B, 'perto' if seed % 2 else 'longe', quieto=False); k = 0
        if not manda: luta.corre(S)
        while manda and luta.corre(S, interativo=True) == 'parada' and k < 80:
            k += 1
            if luta.por_nome(S, EU)['estado'] != 'pe': continue
            if le: agora.linhas(S); quieto(luta.situacao, S)
            luta.ordem(S, f'{EU}: ' + ORDENS[(k + seed) % len(ORDENS)])
        return list(S['log']), [(f['nome'], f['pv'], f['fol'], f['x'], f['estado']) for f in S['L']], S['r']
    finally: N.GESTO_VALE = velho


def nv4(n):
    D = {}; m = max(1, min(3, n // 60)); cenas = [(b, i, q, 7000 + 97 * s + q) for b, L in TB.BUILDS.items() for i in range(len(L)) for q in range(3) for s in range(m)]
    for manda in (False, True): dif = [c for c in cenas if _joga(*c, manda) != _joga(*c, manda, vale=False)]; D[f'{len(cenas)} lutas {"comandadas sem gesto" if manda else "do robô"}, iguais dado por dado às de antes ({len(dif)} diferentes)'] = not dif
    dif = [c for c in cenas[::3] if _joga(*c, True) != _joga(*c, True, le=True)]; D[f'ler as ORDENS DE AGORA não muda a luta ({len(cenas[::3])} lutas)'] = not dif
    # quem o jogador comanda no meio da luta
    luta.semente(5); fa = PB.do_antes('guarda'); fa.update(nome='Tomé', id='tome'); S = luta.nova([dict(PB.da_build('guarda', 0), nome=EU, id='eu', controla=True), fa], [dict(PB.do_antes('guarda'), nome=ELE, id='g1')], 'colado', quieto=False); luta.corre(S, interativo=True)
    t = luta.por_nome(S, 'Tomé'); antes = set(t.get('hab') or {}); quieto(luta.ordem, S, 'Tomé: atacar'); D['quem passa a ser comandado no meio da luta ganha os gestos dele'] = not antes & set(GESTOS) and {'hora_certa', 'guarda_fechada', 'passo_lado'} <= set(t['hab'])
    b = luta.por_nome(S, ELE); b['chao'] = True; quieto(luta.ordem, S, f'Tomé: fazer hora certa em {ELE}'); D['e a ordem do gesto dele sai'] = 'a Hora Certa' in ' '.join(turno(S, 'Tomé'))
    # guardada em arquivo e aberta de novo
    import tempfile
    ok = True
    for k in ('guarda_fechada', 'areia_olhos', 'agarrao', 'passo_lado', 'carvao_vivo'):
        S, a, b, _ = faz(k, 4)[-1]
        with tempfile.TemporaryDirectory() as d:
            arq = os.path.join(d, 'l.json'); luta.salva(S, arq); S2 = json.load(open(arq, encoding='utf-8')); luta.semente(44); x = [turno(S, y) for y in (ELE, EU, ELE)]; luta.semente(44); ok &= x == [turno(S2, y) for y in (ELE, EU, ELE)]
    D['a luta guardada em arquivo com a guarda, a areia, a perna presa e o descanso do gesto volta igual'] = ok
    S = luta.nova([dict(bichos.bicho('lobo'), nome='lobo', controla=True)], [dict(PB.do_antes('guarda'), nome=ELE)], 'perto', quieto=True); D['o bicho não tem gesto'] = not set(S['L'][0].get('hab') or {}) & set(GESTOS)
    return _fim('NV4 A LUTA DE SEMPRE', D)


def nv5(n):
    import magia, unica, unica_luta, tabelas_unicas as U
    D = {}; bate = {}
    for u in U.HABS:
        for p in U.palavras(U.hab(u)): bate.setdefault(p, []).append(u)
    pares = []
    for k in TODAS:
        nm = HB.nome(k); s = _sem_artigo(k); fim_ = '' if H.ARTES[k]['alvo'] in ('si', 'volta') else f' em {ELE}'
        for jeito, w in (('como se escreve', s), ('sem acento', magia._sem_acento(s)), ('com o artigo', nm), ('com maiúscula', s.title())):
            S, a, b = pronta(k); m, _ = seca(S, f'fazer {w}{fim_}'); S2 = pickle.loads(pickle.dumps(S)); quieto(luta.ordem, S2, f'{EU}: fazer {w}{fim_}') if m is None else None
            D[f'{nm}, {jeito}'] = m is None and (S2['ordens'].get(EU) or {}).get('hab') == k
        pal = magia._sem_acento(s).split()[0]
        if len(s.split()) > 1: pares += [(k, u, pal) for u in bate.get(pal, ()) if unica.feita(u, 'luta')]
    for k, u, pal in pares:                                 # a única da classe que começa pela mesma palavra
        o = U.hab(u); f = quem(EU, arma_de(k), {k: 3} if k in NOVAS else None); f['controla'] = True; luta.semente(3)
        S = luta.nova([f], [quem(ELE, 'espada')], 'colado', quieto=True); luta.corre(S, interativo=True); a, b = luta.por_nome(S, EU), luta.por_nome(S, ELE); a['mana'] = a['mana_max'] = 20
        S['unicas'] = True; a['unicas'] = {u: dict(g=1, gat=[], pal=list(U.palavras(o)), q=o.get('quando'))}; unica_luta.prepara(S, a)
        if H.ARTES[k].get('so_em'): poe_estado(S, a, b, H.ARTES[k]['so_em'][0])
        S2 = pickle.loads(pickle.dumps(S)); m = recusa(luta.ordem, S2, f"{EU}: fazer {_sem_artigo(k)} em {ELE}"); D[f"{HB.nome(k)} com {o['nome']}: o nome inteiro é da técnica"] = m is None and (S2['ordens'].get(EU) or {}).get('hab') == k
        S2 = pickle.loads(pickle.dumps(S)); m = recusa(luta.ordem, S2, f'{EU}: fazer {pal} em {ELE}'); D[f"{HB.nome(k)} com {o['nome']}: `fazer {pal}` é da única"] = m is not None and o['nome'].split(' ', 1)[-1].lower() in m.lower() or (S2['ordens'].get(EU) or {}).get('unica') == u or m is not None and f'fazer {pal}' in m
    S, a, b = pronta('guarda_fechada')                      # (o conferente) a ordem em que só sobra o verbo, ou só o alvo: a frase, e não uma quebra
    for o in ('fazer', 'fazer sempre', 'fazer sempre agressiva', 'fazer fecho=fundo', f'fazer em {ELE}', 'fazer casa 3', 'fazer nada', 'fazer hora'):
        try: m, limpo = seca(S, o)
        except Exception as x: m, limpo = '', False
        D[f'`{o}`: recusada com a frase, e nada muda'] = bool(m) and limpo
    return _fim('NV5 O NOME INTEIRO', D, f'{len(pares)} pares que dividem a primeira palavra')


def _sabem(E, k): return [pid for pid, p in sorted(E['gente'].items()) if isinstance(p, dict) and k in (p.get('habilidades') or {}) and not p.get('jogador')]
def _ensinam(E, k): return [x for x in _sabem(E, k) if E['gente'][x].get('estado') == 'vivo' and not E['gente'][x].get('rival') and HB.grau_de(E['gente'][x]['habilidades'][k]) >= H.ENSINA_DESDE]
def _de_antes(E):
    """o mundo como era antes desta parte: sem o marco e sem ninguém que saiba as técnicas novas"""
    E['mundo']['oculto'].pop(novas.MARCO, None)
    for p in E['gente'].values():
        for k in NOVAS: (p.get('habilidades') or {}).pop(k, None)
    return E


def nv6(n):
    import etapa310, mercado, teste
    D = {}; E = PB.mundo(3); D['o mundo novo já nasce com ela'] = novas.vale(E) and 'novas' in etapa310.FRENTES and sum(bool(_ensinam(E, k)) for k in NOVAS) >= 17
    A = _de_antes(copy.deepcopy(E)); A2 = copy.deepcopy(A); prata, hb = mercado.prata_do_mundo(A), {x: dict(p.get('habilidades') or {}) for x, p in A['gente'].items()}; evs = []
    def ap(E): return lambda tipo, ef, texto, lid=None: evs.append((tipo, texto)) if estado.aplica(E, tipo, ef, onde=lid, texto=texto) is not None else sys.exit(f'recusado: {texto}')
    D['sem o marco, ninguém no mundo sabe nada de novo, e o estado é inteiro'] = not novas.vale(A) and not any(_sabem(A, k) for k in NOVAS) and not estado.valida(A)
    a, b = dado(), quieto(etapa310.das_frentes, A, ap(A)); D['entra pela porta de sempre, sem rolar dado'] = b.get('novas') == 2 and a == dado() and novas.vale(A)
    D['a prata do mundo é a mesma'] = mercado.prata_do_mundo(A) == prata; D['o estado segue inteiro'] = not estado.valida(A)
    D['a segunda vez recusa'] = 'não roda duas vezes' in (recusa(novas.efeitos_entrada, A) or '') and quieto(etapa310.das_frentes, A, ap(A)) == {}
    quieto(etapa310.das_frentes, A2, ap(A2)); D['a mesma semente dá a mesma gente'] = all(_sabem(A, k) == _sabem(A2, k) for k in NOVAS)
    D['ninguém esqueceu nada, e ninguém passa da vaga'] = all(set(h) <= set(A['gente'][x].get('habilidades') or {}) and HB.vagas_livres(A['gente'][x]) >= min(0, HB.vagas_livres(A2['gente'][x])) for x, h in hb.items() if A['gente'][x].get('maestria') is not None)
    mao = lambda k: [x for x, p in A['gente'].items() if p.get('estado') == 'vivo' and not p.get('rival') and not p.get('jogador') and novas._mao_que(p, k) >= min(N.ENSINA_GRAU) and (HB.vagas_livres(p) > 0 or k in (p.get('habilidades') or {}))]
    pouco = [k for k in NOVAS if len(_ensinam(A, k)) < min(N.ENSINAM, len(mao(k)))]; D['cada técnica tem ao menos dois que a ensinam (ou todos os que têm a mão dela)'] = not pouco
    dois = [k for k in NOVAS if len({A['gente'][x].get('lugar') for x in _ensinam(A, k)}) >= 2]; D[f'em lugares diferentes ({len(dois)} de {len(NOVAS)})'] = len(dois) >= 14
    D['o mestre de ofício ou de tradição com a mão 5 ou mais tem a do ramo dele'] = all(k in p['habilidades'] or HB.vagas_livres(p) < 1 or novas._grau(p, k, novas._mao_que(p, k)) < H.ENSINA_DESDE for p in A['gente'].values() if p.get('estado') == 'vivo' and not p.get('jogador') and isinstance(p.get('maestria'), dict)
                                                                                for k, h in N.ARTES_NOVAS.items() if h.get('arvore') and not h.get('armas') and not h.get('escudo') and p['maestria'].get(h['arvore'], 0) >= N.ENSINA_MAO)
    # o ensino, pela porta de sempre: aprende, e a ordem aparece na luta
    E, pid = PB.nascido('guarda', 'a'); k = 'carvao_vivo'; m = next(x for x in _ensinam(E, k) if E['gente'][x].get('lugar') in E['lugares']); p = E['gente'][pid]; p['lugar'] = E['gente'][m]['lugar']; p['moedas'] = 4000; p['atributos'] = {x: 60 for x in p['atributos']}; p['marca'].pop('viagem', None)
    if HB.vagas_livres(p) < 1: p['habilidades'].pop(next(x for x in p['habilidades'] if H.HABILIDADES[x].get('arte')))
    mesa = HB.mestres(E); D['a MESA do lugar diz quem ensina técnica nova, numa linha, também a quem não tem a mão do ofício'] = len(mesa) == 1 and 'habilidade.py ensina' in mesa[0] and any(f'({x}: {TB.curta(x)})' in HB.mestres(E, todos=True)[0] for x in NOVAS) and HB.mao_no(p, k) < 1
    F = copy.deepcopy(E); q = F['gente'][pid]; aqui = sorted(x for x, o in F['gente'].items() if x != pid and o.get('estado') == 'vivo' and o.get('lugar') == q['lugar'] and not o.get('rival') and not estado.fora(F, x)); caro, graca = aqui[0], aqui[-1]
    for x in aqui: F['gente'][x].update(habilidades={}, memoria=[dict(de=pid, o_que='x', peso=3, dia=1)] if x == graca else [], marca={}); F['gente'][x].pop('povo', None)      # num lugar de muitos mestres a linha mostra três: o de graça vem na frente do que cobra, e a mesma técnica não se repete
    for x in (caro, graca): estado.aplica(F, 'mestre', [['pessoa', x, 'habilidade', 'aprende', dict(chave='arco_aco', origem='mestre', grau=2)]], texto='prova')
    mf = (HB.mestres(F) or [''])[0]; D[f'dois ensinam a mesma: a MESA diz o de graça, uma vez, e que há mais um ({mf[45:150]})'] = mf.count('arco_aco') == 1 and f'[{graca}]' in mf and f'[{caro}]' not in mf and 'de graça' in mf and mf.endswith('e mais 1 (`habilidade.py ensina`)')
    fr = ''
    for _ in range(60):
        p = E['gente'][pid]                                 # (o estado troca a pessoa inteira a cada evento)
        if k in p['habilidades']: break
        p['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][m]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][m]['lugar'] = p['lugar']; r = recusa(HB.ensina, E, pid, m, k); fr = r or fr
        if r and 'jornada' not in r: break
        if r: quieto(__import__('ato').esperar, E, pid, 6)      # o mestre já deu a jornada de hoje: o dia passa
    D[f'quem a sabe ensina o Carvão Vivo a quem lhe paga{": " + fr[:90] if k not in p["habilidades"] else ""}'] = k in p['habilidades']
    f = estado.lutador(E, pid); f.update(controla=True); S = luta.nova([f], [quem(ELE, 'espada')], 'colado', quieto=True); luta.corre(S, interativo=True); D['e na luta a ordem dela aparece'] = any(o['k'] == k and o['pode'] for o in agora.opcoes(S, luta.por_nome(S, f['nome'])))
    # as duas das mãos nuas não têm nó, nem livro, nem peça: além do mestre, nascem do estalo de quem lutou de mãos
    S, eu, ele = monta('agarrao'); [(luta.ordem(S, f'{EU}: atacar'), luta.rodada(S)) for _ in range(2)]; eu['estado'] = 'pe'; S['dureza'] = dict(A=3, B=3); viu = set(); g0 = teste.rola_cem
    try:
        teste.rola_cem = lambda *a, **q: dict(passou=True)      # o dado de cem que passou (a chance é a de sempre: HB11)
        for d in range(12):
            F = dict(relogio=dict(dia=100 + d, semente=1), gente={'eu': dict(nome=EU, jogador=True, habilidades={}, marca={}, nivel=20, maestria={})}); viu |= {x[4]['chave'] for x in HB.estalo(F, S, eu, 'eu')[0] if x[2] == 'habilidade'} & set(N.MAOS_NUAS)
    finally: teste.rola_cem = g0
    D['as duas das mãos nuas nascem também do estalo de quem lutou sem arma'] = viu == set(N.MAOS_NUAS)
    return _fim('NV6 A ENTRADA', D)


# ---------- os gestos na conta (os números do berço: o nível 5, tudo Comum) ----------
def _berco(m, i, inicio='colado', sem=1):
    luta.semente(sem); fa = PB.da_build(m, i); fa.update(nome=EU, id='eu', controla=True); fa['unicas'] = {}
    S = luta.nova([fa], [dict(PB.do_antes('guarda'), nome=ELE, id='g1')], inicio, quieto=True); luta.corre(S, interativo=True); return S


def _rende(S0, ordem, n, aberto=False):
    """o PV que a ordem tira num turno (o outro parado), no berço"""
    t = 0
    for i in range(n):
        S, a, b = copia(S0)
        if aberto: b['chao'] = True; b['aberto'] = 2
        luta.semente(20260 + i); luta.ordem(S, f'{EU}: {ordem}'); turno(S, EU); t += b['pvmax'] - max(0, b['pv'])
    return t / n


def _troca(S0, ordem, n):
    """(tira, leva, % em que o outro ficou aberto) numa rodada em que os dois agem"""
    t = l = ab = 0
    for i in range(n): S, a, b = copia(S0); luta.semente(9000 + i); luta.ordem(S, f'{EU}: {ordem}'); turno(S, EU); (turno(S, ELE) if b['estado'] == 'pe' and not S['fim'] else None); t += b['pvmax'] - max(0, b['pv']); l += a['pvmax'] - max(0, a['pv']); ab += b.get('abriu', -1) >= S['r']
    return t / n, l / n, 100 * ab / n


def _ciclo(m, i, n, guarda):
    """% de vitórias de uma ordem por rodada contra o guarda: só atacar, ou só a Guarda Fechada até ele se abrir, e então a Hora Certa"""
    v = 0
    for q in range(n):
        S = _berco(m, i, 'perto', 500 + q); luta.semente(500 + q); r = 0
        while not S['fim'] and r < 25:
            a, b = luta.por_nome(S, EU), luta.por_nome(S, ELE)
            if a['estado'] != 'pe' or b['estado'] != 'pe': break
            o = f'atacar {ELE}' if not guarda else f'fazer hora certa em {ELE}' if novas.serve(S, a, 'hora_certa', b) else 'fazer guarda fechada'
            if recusa(luta.ordem, S, f'{EU}: {o}'): luta.ordem(S, f'{EU}: atacar {ELE}')
            luta.rodada(S); r += 1
        v += luta.por_nome(S, ELE)['estado'] != 'pe' and luta.por_nome(S, EU)['estado'] == 'pe'
    return 100 * v / n


def nv7(n):
    D = {}; out = []; f = 160 / n ** .5                     # a folga do acaso, em % (n turnos de cada)
    for m, i, gesto in (('guarda', 0, 'passo de lado'), ('guarda', 1, 'ponta baixa'), ('guarda', 2, 'pancada no elmo')):
        S0 = _berco(m, i); nm = TB.BUILDS[m][i]['nome']; pe, ab, hc, g = _rende(S0, f'atacar {ELE}', n), _rende(S0, f'atacar {ELE}', n, True), _rende(S0, f'fazer hora certa em {ELE}', n, True), _rende(S0, f'fazer {gesto} em {ELE}', n)
        q = 100 * (hc / ab - 1); D[f'{nm}: a Hora Certa rende de 10 a 40% mais que o golpe comum em quem está no chão ({q:+.0f}%)'] = 10 - f <= q <= 40 + f
        q = 100 * g / pe; D[f'{nm}: o gesto da arma fere de 50 a 100% do golpe comum ({q:.0f}%)'] = 50 - f <= q <= 100 + f
        t0, l0, _ = _troca(S0, f'atacar {ELE}', n); t1, l1, a1 = _troca(S0, 'fazer guarda fechada', n); q = 100 * (1 - l1 / l0); D[f'{nm}: a Guarda Fechada leva de 10 a 35% menos ({q:.0f}%)'] = 10 - f <= q <= 35 + f
        D[f'{nm}: e fere até a metade do que feriria ({t1:.0f} contra {t0:.0f})'] = t1 <= t0 * (.5 + f / 100); D[f'{nm}: e o outro erra e se abre em 8 de 10 rodadas ({a1:.0f}%)'] = a1 >= 80
        k = max(60, n); x, y = _ciclo(m, i, k, False), _ciclo(m, i, k, True); fd = 140 / k ** .5; D[f'{nm}: guardar e cobrar vence tanto quanto só bater ({y:.0f}% contra {x:.0f}%)'] = abs(x - y) <= 8 + fd
        out.append(f'{nm}: golpe {pe:.0f}, gesto {g:.0f}, caído {ab:.0f}, Hora Certa {hc:.0f}; guarda leva {l1:.0f} em vez de {l0:.0f}, fere {t1:.0f} em vez de {t0:.0f}, abre {a1:.0f}%, vence {y:.0f}% em vez de {x:.0f}%')
    return _fim('NV7 OS GESTOS NA CONTA (o nível 5, tudo Comum)', D, ' · '.join(out))


# ---------- a masmorra e a caça ----------
def _manda(S, f, gestos):
    """quem comanda com juízo: recua muito ferido, se há quem lute; e, com os gestos, cobra de quem está aberto e se guarda quando aperta"""
    if f['pv'] < .30 * f['pvmax'] and any(x['lado'] == f['lado'] and x['estado'] == 'pe' and x is not f for x in S['L']): return 'recuar'
    if gestos:
        ab = [e for e in novas.abertos(S, f) if luta.dist(f, e) <= max(1, luta.arma_de(S, f)['alcance'])]
        if ab: return f"fazer hora certa em {min(ab, key=lambda e: e['pv'])['nome']}"
        if (f['pv'] < .5 * f['pvmax'] or f['fol'] <= 1) and any(luta.dist(f, e) <= 2 for e in luta.inimigos(S, f)): return 'fazer guarda fechada'
    return 'atacar'


def _vence(fa, fb, gestos, n, **kw):
    """(% de vitórias, gestos por luta): quem o jogador comanda decide a cada rodada (o que é mais do que a mesa pergunta: a folga é toda a favor dos gestos)"""
    v = u = 0
    for i in range(n):
        luta.semente(31000 + i); S = luta.nova(fa(), fb(), quieto=True, **kw); luta.corre(S, interativo=True); f = next(x for x in S['L'] if x.get('controla'))
        while not S['fim'] and S['r'] < T.MAX_RODADAS:
            if f['estado'] == 'pe':
                o = _manda(S, f, gestos); m = recusa(luta.ordem, S, f"{f['nome']}: {o}"); u += o.startswith('fazer') and not m
                if m: luta.ordem(S, f"{f['nome']}: atacar")
            luta.rodada(S)
        v += S['fim'] == 'A'
    return 100 * v / n, u / n


def nv8(n):
    import provas_masmorra as MM
    D = {}; out = []; k = max(60, n)
    with MM.pasta():
        P = MM._grupo_vila(); G = lambda: [P('eu', controla=True), P('tome'), P('rute', linha='trás')]; so = lambda: [P('eu', controla=True)]; bb = lambda e, q: (lambda: bichos.bando(e, n=q))
        for nm, fa, fb, kw in (('três e seis esqueletos', G, bb('esqueleto', 6), 'perto'), ('três e seis corpos-secos', G, bb('corpo-seco', 6), 'perto'), ('um e um esqueleto', so, bb('esqueleto', 1), 'perto'), ('três e um urso', G, bb('urso', 1), 'longe'), ('três e quatro lobos', G, bb('lobo', 4), 'longe')):
            a, _ = _vence(fa, fb, False, k, inicio=kw); b, u = _vence(fa, fb, True, k, inicio=kw); out.append((b - a, f'{nm} {a:.0f}% → {b:.0f}% ({u:.1f} gestos)'))
    m = statistics.mean(x for x, _ in out); f = 200 * (.5 / (k * len(out))) ** .5; D[f'quem usa os gestos vence, em média, até 3 pontos mais ({m:+.1f}, ±{f / 2:.1f})'] = m <= 3 + f
    return _fim('NV8 A MASMORRA E A CAÇA', D, ' · '.join(x for _, x in out))


# ---------- a besta ----------
def nv9(n):
    """A BESTA (o conferente): sai uma técnica por turno, e ela pesa em quase todo tiro de quem recarrega. No duelo de besta (o nível 50, tudo Raro), nenhuma das pequenas que ela sabe passa de +15, do
    Iniciante ao Perito (antes da metade: o Tiro Firme +20, a Flecha de Brasa +19, a Veia da Pedra +17)"""
    D = {}; out = []; q = max(100, n); f = 200 * (.25 / q) ** .5
    for i, k in enumerate(N.MEIA_NA_BESTA + ('virote_joga', 'tiro_andando')):
        vs = []
        for g in (0, 3):
            com, sem = (lambda: [PH._de_besta('com', {k: g})]), (lambda: [PH._de_besta('sem')]); s = 7000 + 100 * i + g
            vs.append(100 * (PH.vence(com, sem, q // 2, s, inicio='longe') + 1 - PH.vence(sem, com, q - q // 2, s + 7919, inicio='longe')) / 2 - 50)
        D[f"{HB.nome(k)}: na besta, até +15 ({vs[0]:+.1f} e {vs[1]:+.1f}, ±{f:.1f})"] = max(vs) <= 15 + f; out.append(f"{HB.nome(k)} {vs[0]:+.1f} e {vs[1]:+.1f}")
    return _fim('NV9 A BESTA (a vitória a mais, no Iniciante e no Perito)', D, ' · '.join(out) + f' (±{f:.1f})')


# ---------- as três escolhas ----------
def _perfil(S, f, ordem, n):
    """(tira, leva, em quantas de 10 abre ou acaba com alguém) de uma ordem agora, ensaiada numa cópia; a luta e o dado de verdade não andam"""
    D0, g0 = luta.D.r.getstate(), random.getstate(); base = pickle.dumps({k: v for k, v in S.items() if k != 'log'}); ini = [x['nome'] for x in S['L'] if x['lado'] != f['lado'] and x['estado'] == 'pe']; t = l = c = 0
    try:
        for q in range(n):
            luta.semente(20260 + q); X = pickle.loads(base); X.update(log=[], quieto=True, paradas=[]); g = luta.por_nome(X, f['nome']); pv = {x['nome']: x['pv'] for x in X['L']}; ab = {x['nome'] for x in X['L'] if x['chao'] or x['perde_turno'] or x['atordoado']}
            if recusa(luta.ordem, X, f"{f['nome']}: {ordem}"): return None
            v = g['turnos_n']
            for _ in range(3):                              # até o fim da rodada em que a ordem valeu
                luta.rodada(X)
                if X['fim'] or g['estado'] != 'pe' or g['turnos_n'] > v: break
            ele = [luta.por_nome(X, x) for x in ini]; t += sum(max(0, pv[y['nome']] - max(0, y['pv'])) for y in ele); l += max(0, pv[f['nome']] - max(0, g['pv'])); c += any(y['estado'] != 'pe' or y['nome'] not in ab and (y['chao'] or y['perde_turno'] or y['atordoado']) for y in ele)
    finally: luta.D.r.setstate(D0); random.setstate(g0)
    return t / n, l / n, 10 * c / n


def _distintas(ps):
    """quantas pesam diferente entre si: 8 de PV ou um quarto do que se tira ou se leva, ou 2 em 10 de abrir ou acabar com o outro"""
    fica = []
    for p in ps:
        if p and all(abs(p[0] - q[0]) >= max(8, .25 * max(p[0], q[0])) or abs(p[1] - q[1]) >= max(8, .25 * max(p[1], q[1])) or abs(p[2] - q[2]) >= 2 for q in fica): fica.append(p)
    return len(fica)


def hb19(n):
    D = {}; e = max(20, min(60, n // 5)); quantas = 1 if n < 100 else 3; ordens = []; pesam = []; fraca = {}
    for b, (m, L) in enumerate(TB.BUILDS.items()):
        for i, bd in enumerate(L):
            for cena in (0, 1):
                luta.semente(900 + 10 * b + i + 500 * cena); fa = PB.da_build(m, i); fa.update(nome=EU, id='eu', controla=True)
                S = luta.nova([fa], [dict(PB.do_antes('guarda'), nome=ELE, id='g1')] if cena == 0 else [dict(PB.do_antes('caça'), nome=f'ladrão {q + 1}', id=f'l{q}') for q in range(2)], 'perto', quieto=True); luta.corre(S, interativo=True)
                for _ in range(quantas):
                    f = luta.por_nome(S, EU)
                    if S['fim'] or f['estado'] != 'pe': break
                    al = agora._perto(S, f)['nome']; os_ = [f'atacar {al}', f'atacar {al} agressiva', f'atacar {al} defensiva', 'recuar'] + (['folego'] if f['fol'] < f['folmax'] / 2 else []) + [o['ordem'] for o in agora.opcoes(S, f) if o['pode'] and o['ordem']]
                    ps = [_perfil(S, f, o, e) for o in dict.fromkeys(os_)]; ordens.append(sum(p is not None for p in ps)); pesam.append(_distintas(ps)); fraca.setdefault(bd['nome'], []).append(pesam[-1]); luta.corre(S, interativo=True)
    tres = 100 * sum(x >= 3 for x in pesam) / len(pesam); pior = sorted(fraca, key=lambda x: statistics.mean(fraca[x]))[:4]
    D[f'nenhuma parada com menos de três ordens (a menor tem {min(ordens)}; a média, {statistics.mean(ordens):.1f})'] = min(ordens) >= 3
    D[f'em 60% das paradas ou mais, três ou mais que pesam diferente ({tres:.0f}%; a média, {statistics.mean(pesam):.1f})'] = tres >= 60
    return _fim('HB19 TRÊS ESCOLHAS', D, f"{len(pesam)} paradas das 33 builds: {statistics.mean(ordens):.1f} ordens, {statistics.mean(pesam):.1f} que pesam diferente, {tres:.0f}% com três ou mais; as mais curtas: " + ', '.join(f'{x} {statistics.mean(fraca[x]):.1f}' for x in pior))


BANCO = dict(NV1=nv1, NV2=nv2, NV3=nv3, NV4=nv4, NV5=nv5, NV6=nv6, NV7=nv7, NV8=nv8, NV9=nv9, HB19=hb19)


def provas(n=300, so=None):
    out = []
    for nm, f in BANCO.items():
        if so and nm not in so: continue
        try: out.append(f(n))
        except (SystemExit, Exception) as e: import traceback; out.append((nm, f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()[:200]}', False))
    return out


if __name__ == '__main__':
    if 'tabela' in sys.argv: print('\n'.join(linha_md(k) for k in TODAS + SUBIRAM)); sys.exit(0)
    n = next((int(x) for x in sys.argv[1:] if x.isdigit()), 300); so = next((x[3:].upper().split(',') for x in sys.argv[1:] if x.startswith('so=')), None)
    res = provas(n, so)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
