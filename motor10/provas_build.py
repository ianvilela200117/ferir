"""provas_build.py [N] [medir] — O BANCO DA BUILD DO NASCIMENTO E DAS ORDENS DE AGORA (a etapa do Dia 310, a parte 7; a regra: projeto/etapa_310/regra_build.md).
`medir`: só a tabela das medidas da BN5 (cada build contra o berço de antes e contra o guarda de antes), com N por linha; ou o nome de uma prova (bn1 a bn8)."""
import contextlib, copy, io, json, os, random, re, shutil, sys, tempfile
import tabelas as T
import tabelas_build as TB
import tabelas_regiao as R
import tabelas_habilidades as H
import tabelas_classes as TC
import agora, arvore, bichos, cria, estado, habilidade, luta

_MUNDO = {}


def mundo(s=3):
    """um mundo do gera (o mesmo para todas as provas), copiado: o gera custa caro"""
    if s not in _MUNDO:
        import gera
        with contextlib.redirect_stdout(io.StringIO()): _MUNDO[s] = gera.mundo(s)[0]
    return copy.deepcopy(_MUNDO[s])


def quieto(f, *a, **q):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **q)
def recusa(f, *a, **q):
    try: quieto(f, *a, **q)
    except SystemExit as x: return str(x)
    return None


def nascido(molde, qual, povo='humano', s=3, E=None):
    E = E or mundo(s); i = [b['molde'] for b in cria.bercos(E)].index(molde)
    quieto(cria.nasce, E, povo, i, 'fio', 'Prova', None, qual); return E, estado.eu(E)


# ---------- a medida (BN5) ----------
def limpo(E, pid, molde, antes=False):
    """o lutador de prova, sem o acaso do nascimento: os seis do berço (os outros seis na média), sem dom nem talento; `antes`: como o berço nascia antes da etapa (sem técnica, nó nem classe)"""
    p = E['gente'][pid]; p['atributos'] = {k: R.BERCOS[molde][3].get(k, 50) for k in p['atributos']}; p['dom'] = {}; p['talento'] = {}; p['marca'].pop('talento_base', None)
    if antes: p['habilidades'] = {}; p['arvore'] = []; p.pop('classe', None)
    p['pv'] = estado.pv_max(p); return estado.lutador(E, pid)


_L = {}
def do_antes(molde):
    if ('antes', molde) not in _L: E, pid = nascido(molde, 'a'); _L['antes', molde] = limpo(E, pid, molde, True)
    return copy.deepcopy(_L['antes', molde])
def da_build(molde, i):
    if (molde, i) not in _L: E, pid = nascido(molde, 'abc'[i]); _L[molde, i] = limpo(E, pid, molde)
    return copy.deepcopy(_L[molde, i])


def duelo(fa, fb, n):
    """% de vitórias de fa sobre fb (um contra um, a começar perto e longe, metade de cada, os lados trocados), o empate valendo meio"""
    v = 0.0
    for i in range(n):
        a = dict(fa(), nome='A', id='a'); b = dict(fb(), nome='B', id='b'); ini = 'perto' if i % 2 else 'longe'
        S = luta.nova([a] if i % 4 < 2 else [b], [b] if i % 4 < 2 else [a], ini, quieto=True); luta.corre(S)
        v += 0.5 if S['fim'] not in ('A', 'B') else (S['fim'] == 'A') == (i % 4 < 2)
    return 100 * v / n


def medidas(n, so=None):
    """[(berço, i, build, % contra o berço de antes, % contra o guarda de antes)]"""
    out = []
    for m, L in TB.BUILDS.items():
        for i, b in enumerate(L):
            if so and m not in so and b['chave'] not in so: continue
            out.append((m, i, b, duelo(lambda: da_build(m, i), lambda: do_antes(m), n), duelo(lambda: da_build(m, i), lambda: do_antes('guarda'), n)))
    return out


sn = lambda v: 'sim' if v else 'NÃO'
AQUI = os.path.dirname(os.path.abspath(__file__))
TODAS = [(m, i, b) for m, L in TB.BUILDS.items() for i, b in enumerate(L)]


@contextlib.contextmanager
def rascunho():
    """uma pasta temporária como mundo (nunca o save de verdade)"""
    velho = os.environ.get('MOTOR10_MUNDO')
    with tempfile.TemporaryDirectory() as d:
        os.environ['MOTOR10_MUNDO'] = d
        try: yield d
        finally:
            if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = velho


def _vale(ps, prata, carga, mag):
    """quanto vale o que se leva do berço, em prata: as peças (o preço de tabela), a prata, os bens"""
    import mercado, itens, tabelas_mercado as C
    v = prata + sum((C.base(b) or 0) * q for b, q in carga.items())
    for tipo, qual, cat, cobre, uso in ps:
        kw = dict(familia=qual) if tipo == 'arma' else dict(forma=qual) if tipo == 'foco' else dict(material=qual, cobre=cobre) if tipo == 'armadura' else {}
        v += mercado.preco_peca(itens.item(tipo, cat, **kw))
    return v


# ---------- BN1 a tabela ----------
def bn1(n):
    P = []; vistos = {}; ar = set(); gasto = []
    P += [f'{m}: {len(L)} builds' for m, L in TB.BUILDS.items() if len(L) != 3] + ([] if set(TB.BUILDS) == set(R.BERCOS) else ['os berços da tabela não são os do mundo'])
    for m, i, b in TODAS:
        E, pid = nascido(m, 'abc'[i]); p = E['gente'][pid]; bz = R.BERCOS[m]; sobre, ma, ps, prata, carga, mag = cria._da_build(m, b); hb = p['habilidades']; ts = TB.tecs(b); arma = next((x[1] for x in ps if x[0] == 'arma' and x[4] == 'arma'), None) or 'cajado'
        e = lambda x: P.append(f"{b['nome']}: {x}")
        if len(set(ts)) != 2 or any(hb.get(k, {}).get('grau') != TB.GRAU or hb[k].get('classe') for k in ts): e('as duas técnicas não nasceram no Aprendiz')
        if any(H.HABILIDADES[k]['armas'] and arma not in H.HABILIDADES[k]['armas'] for k in ts): e(f'a técnica não serve à arma ({arma})')
        if any(k not in H.LUTA or k in ('romper_linha', 'eco_golpe') for k in ts): e('a técnica não é de luta')
        cl = p.get('classe') or {}; f = TC.catalogo(1)[b['classe']]
        if cl.get('chave') != b['classe'] or f['rar'] != 'Comum' or not all((hb.get(h) or {}).get('classe') for h in f['H']): e('a classe (Comum, com a habilidade dela) não nasceu')
        if arvore.vagas_usadas(p) > arvore.vagas(p) if hasattr(arvore, 'vagas_usadas') else habilidade.vagas_usadas(p) != 2: e('as duas técnicas ocupam duas vagas, e a da classe, nenhuma')
        nu = dict(p, arvore=[]); a, z = arvore.pontos(p), arvore.pontos(nu)
        if a['livres'][1] != z['livres'][1] or {k: v[1] for k, v in a['arvores'].items()} != {k: v[1] for k, v in z['arvores'].items()} or [x for x in TB.nos(b) if x not in p['arvore']]: e('o nó de nascença gastou ponto (ou não entrou)')
        if sum(ma.values()) != sum(bz[4].values()) and not (m == 'torre' and sum(ma.values()) == 4): e('a mão somou mais do que a do berço')
        if arma != 'cajado' and not ma.get(arma) and not mag: e('não sabe usar a arma com que nasce')
        velho, novo = _vale(bz[6], bz[7], bz[8], None), _vale(ps, prata, carga, None); gasto.append((novo - velho, b['nome']))
        if novo > velho + 25:                               # uma peça Comum a mais, se tanto (a outra arma de quem luta com outra arma); a prata do berço paga o resto
            e(f'leva mais do que o berço dava ({novo:.0f} contra {velho:.0f} de prata)')
        if soma(p) != soma_berco(E, p, m): e('os atributos não são os do berço')
        if __import__('atributos').papel_de(p) != bz[0]: e('perdeu o papel do berço (os +10 em dois dos atributos novos)')      # (a MM7 achou: o papel se lia pelo `sobre` inteiro, e a build troca o fim dele)
        if estado.valida(E): e('o estado ficou torto')
        ch = (m, b['classe']) ; k2 = (arma, frozenset(ts)); ar.add(k2)
        if k2 in vistos: e(f'igual a {vistos[k2]} (a mesma arma e as mesmas técnicas)')
        vistos[k2] = b['nome']
    for m, L in TB.BUILDS.items():
        if len({b['classe'] for b in L}) != 3: P.append(f'{m}: duas builds com a mesma classe')
        if not any(b.get('luta', True) for b in L): P.append(f'{m}: nenhuma build que luta')
        if L[0].get('ma') and m != 'botica' or L[0].get('pecas') or L[0].get('prata') is not None or L[0].get('carga') is not None or L[0].get('feiticos'): P.append(f'{m}: a primeira build não é a do berço de sempre')      # (a da botica troca a mão na coleta pela da adaga: a regra é nascer sabendo usar a arma)
    gasto.sort()
    return ('BN1 A TABELA DAS BUILDS: três por berço; a arma da build na mão, com a mão de Iniciante; duas técnicas que servem a ela, no Aprendiz, sem gastar ponto da árvore, em duas vagas; a classe Comum com a habilidade dela; nada a mais do que o berço dava (a soma da mão, os atributos, o valor do que leva)',
            f"{len(TODAS)} builds, {len(ar)} pares de arma e técnicas diferentes, {len({b['classe'] for _, _, b in TODAS})} classes; o que levam contra o berço, em prata: de {gasto[0][0]:+.0f} ({gasto[0][1]}) a {gasto[-1][0]:+.0f} ({gasto[-1][1]})" + (': ERRADO: ' + ' · '.join(P[:6]) if P else ''), not P)


def soma(p): return sum(p['atributos'][k] for k in ('Força', 'Agilidade', 'Vigor', 'Vontade', 'Percepção', 'Afinidade'))
def soma_berco(E, p, m):
    import tabelas_povos as TP
    return sum(R.BERCOS[m][3].values()) + sum(v for k, v in (TP.POVOS[p.get('povo') or 'humano'].get('atributos') or {}).items() if k in R.BERCOS[m][3])


# ---------- BN2 a oferta ----------
def bn2(n):
    P = []; E = mundo(); o = cria.ofertas(E); maior = 0
    for m, i, b in TODAS:
        ls = cria.build_linhas(E, b, 'abc'[i]); t = ' '.join(ls); maior = max(maior, len(t)); un = cria._unica(b['classe'])
        e = lambda x: P.append(f"{b['nome']}: {x}")
        if len(ls) != 3 or any(x not in o for x in ls): e('não está na oferta em três linhas')
        if any(not TB.faz(k) or TB.faz(k) not in t for k in TB.tecs(b)): e('uma técnica sem dizer o que faz')
        if '{' in t or '}' in t or '_' in t or 'None' in t or re.search(r'\bC:', t): e('sobrou chave de tabela no texto')
        if not un[0] or un[0][1:] not in t: e('a oferta não diz a única da classe')
        if b['contra'] not in t: e('a oferta esconde a desvantagem')
        if ('de ofício' in ls[0]) != (not b.get('luta', True)): e('a de ofício não diz que perde na luta')
    for k in H.LUTA:                                        # as ORDENS DE AGORA usam a mesma frase: nenhuma habilidade de luta sem ela (menos as que a luta não lê)
        if k not in TB.FAZ and k not in agora.ARTE_GRANDE_FAZ and k not in ('romper_linha', 'eco_golpe'): P.append(f'{k}: sem a frase do que faz')
    for k, (c, _) in TB.FAZ_NUM.items():
        if '{}' not in TB.FAZ[k] or not all(re.search(r'\d', TB.faz(k, g)) for g in range(6)): P.append(f'{k}: o número da frase não sai da tabela')
    P += [f'{k}: o feitiço de luta sem frase' for k, f in __import__('tabelas_magia').FEITICOS.items() if f['tipo'] != 'rito' and not agora.FEITICO_FAZ.get(k)]
    return ('BN2 A OFERTA: as três builds de cada berço em três linhas (quem é e a arma; as duas técnicas e o que fazem; a classe, a única e a desvantagem); o número da frase sai da tabela',
            f"a oferta inteira tem {len(o.encode())} bytes ({sum(len(' '.join(cria.build_linhas(E, b))) for _, _, b in TODAS) // len(TODAS)} letras por build em média, {maior} na maior)" + (': ERRADO: ' + ' · '.join(P[:6]) if P else ''), not P)


# ---------- BN3 as ordens de agora ----------
def _cena(m, i, contra=None, k=0, **q):
    fa = da_build(m, i); fa.update(nome='Prova', id='eu', controla=True, **q); B = [dict(bichos.bicho('lobo'), nome=f'lobo {j + 1}') for j in range(1 + k % 2)] if contra is None else contra
    return luta.nova([fa], B, 'perto' if k % 3 else 'longe', quieto=True)


def _anda(S, r):
    """uma luta de verdade, parada a parada, com o robô das ORDENS DE AGORA: em cada parada manda a primeira que pode e que ainda não usou (senão ataca)"""
    feitas = set(); erros = []; paradas = 0
    while luta.corre(S, interativo=True) == 'parada' and paradas < 60:
        paradas += 1; f = luta.por_nome(S, 'Prova')
        if f['estado'] != 'pe': continue
        os_ = [o for o in agora.opcoes(S, f) if o['pode'] and o['ordem']]; novas = [o for o in os_ if o['k'] not in feitas] or os_
        o = r.choice(novas) if novas else dict(k=None, ordem='atacar')
        try: luta.ordem(S, f"Prova: {o['ordem']}"); feitas.add(o['k'])
        except SystemExit as x: erros.append(f"{o['ordem']}: {x}")
    return feitas, erros, paradas


def bn3(n):
    P = []; r = random.Random(310); listadas = {}; linhas = []; tot = 0
    for k, (m, i, b) in enumerate(TODAS):
        S = _cena(m, i, k=k); antes = json.dumps(S, default=str, sort_keys=True); st = random.getstate(); D = []; real = luta.D.secrets.randbelow if hasattr(luta.D, 'secrets') else None
        x = agora.linhas(S)
        if json.dumps(S, default=str, sort_keys=True) != antes or random.getstate() != st: P.append(f"{b['nome']}: ler as ordens mexeu na luta")
        t = '\n'.join(x); linhas.append(len(x))
        for h in TB.tecs(b):                                # as duas técnicas da build aparecem na primeira parada: com a ordem, ou entre as que valem sozinhas
            nm = agora._nm(habilidade.nome(h))
            if h == 'estanca': F = copy.deepcopy(S); luta.por_nome(F, 'Prova')['pv'] -= 3; F['conta'] = dict(F.get('conta') or {}); t_ = '\n'.join(agora.linhas(F))      # só serve a quem se feriu: aparece na primeira ferida
            else: t_ = t
            if nm not in t_: P.append(f"{b['nome']}: {nm} não aparece nas ordens")
        q = luta.situacao(S)
        if (x and x[0] not in q) or q.index('PAROU PORQUE') > q.index(x[0]): P.append(f"{b['nome']}: o quadro não mostra as ordens depois do PAROU PORQUE")
    for j in range(max(40, n)):
        m, i, b = TODAS[j % len(TODAS)]; S = _cena(m, i, k=j, carga={'cura:0': 1, 'fúria:0': 1} if j % 2 else {}); f, e, c = _anda(S, r); tot += c; P += [f"{b['nome']}: a ordem listada foi recusada: {x}" for x in e]; listadas.setdefault(b['nome'], set()).update(f)
    S = luta.nova([dict(da_build('guarda', 0), nome='X', id='x')], [bichos.bicho('lobo')], 'perto', quieto=True); mudo = 'ORDENS DE AGORA' not in luta.situacao(S)      # quem o jogador não comanda: nada
    S = luta.nova([dict(do_antes('guarda'), nome='X', id='x', controla=True)], [bichos.bicho('lobo')], 'perto', quieto=True); mudo = mudo and 'ORDENS DE AGORA' not in luta.situacao(S)      # nem quem não traz nada disso
    if not mudo: P.append('o quadro mostra ordens a quem não as tem')
    S = _cena('guarda', 1, contra=[dict(do_antes('guarda'), nome='o guarda', id='g')]); f = luta.por_nome(S, 'Prova'); f['fol'] = 0; sem = [x for x in agora.linhas(S) if x.startswith('  não agora') and 'fôlego' in x]      # sem fôlego: a Arte diz por que não
    if not sem: P.append('sem fôlego, a Arte não diz por que não sai')
    msg = recusa(luta.ordem, _cena('guarda', 0), 'Prova: fazer bigorna') or ''
    if 'atacar ALVO bigorna' not in msg: P.append('`fazer bigorna` não ensina a ordem certa')
    return ('BN3 AS ORDENS DE AGORA: depois do PAROU PORQUE, só para quem o jogador comanda: cada técnica, Arte, feitiço e poção com a ordem exata; toda ordem listada como possível é aceita pela luta; as duas técnicas da build aparecem na primeira parada; ler não rola nem muda nada; a que não pode diz por quê',
            f"{len(TODAS)} builds na primeira parada (de {min(linhas)} a {max(linhas)} linhas); {max(40, n)} lutas ordem a ordem, {tot} paradas, {sum(len(v - {None}) for v in listadas.values())} ordens diferentes dadas; \"{(sem or ['?'])[0].strip()}\"" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:8])) if P else ''), not P)


# ---------- BN4 as vagas ----------
def bn4(n):
    E, pid = nascido('guarda', 'a'); p = E['gente'][pid]; R_ = {}; dia = E['relogio']['dia']
    def poe(k, o='mestre'): return estado.aplica(E, 'mestre', [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=o)]], texto='prova')
    R_['nasce com 2 de 4 (a da classe não ocupa)'] = (habilidade.vagas_usadas(p), habilidade.vagas(p), habilidade.vagas_livres(p)) == (2, 4, 2) and arvore.vagas(p) == 4
    poe('gancho'); poe('empurrao'); p = E['gente'][pid]
    R_['com 4, não há vaga'] = habilidade.vagas_livres(p) == 0
    q = next(k for k, x in E['gente'].items() if k != pid and x['estado'] == 'vivo' and x['lugar'] == p['lugar'])
    estado.aplica(E, 'mestre', [['pessoa', q, 'habilidade', 'aprende', dict(chave='tranco', origem='mestre', grau=2)], ['pessoa', q, 'memoria', 'junta', dict(dia=dia, de=pid, o_que='x', peso=5)]], texto='prova')
    x = recusa(habilidade.ensina, E, pid, q, 'tranco') or ''; R_['o mestre recusa ANTES do primeiro bloco, com a conta do nível'] = 'não tem vaga' in x and 'nível 5 cabem 4' in x and not (E['gente'][pid]['marca'].get('ensino'))
    R_['a lição também'] = 'não há vaga' in quieto(habilidade.licao, E, pid, 'teima', 'prova')
    import classe
    ef, L = classe._sai_da_classe(E, pid, p['classe']['chave']); R_['quem deixa a classe sem vaga perde a habilidade dela (e com vaga, a guarda)'] = any(e[2:4] == ['habilidade', 'esquece'] for e in ef)
    estado.aplica(E, 'mestre', [['pessoa', pid, 'habilidade', 'esquece', 'gancho']], texto='prova'); ef, L = classe._sai_da_classe(E, pid, p['classe']['chave']); R_['com vaga, a guarda'] = any(e[2:4] == ['habilidade', 'aprende'] for e in ef)
    cod = ''.join(open(os.path.join(AQUI, a), encoding='utf-8').read() for a in ('habilidade.py', 'classe.py')); R_['nenhum 6 fixo no código (H.VAGAS)'] = 'H.VAGAS' not in cod
    R_['o estado inteiro'] = not estado.valida(E); mau = [k for k, v in R_.items() if not v]
    return ('BN4 AS VAGAS: a conta do nível (4 no nível 5), a mesma em toda porta (o mestre, a lição, o estalo, a saída da classe) e no gravador', f"{len(R_)} conferidas" + (': ERRADO: ' + ' · '.join(mau) if mau else ''), not mau)


# ---------- BN5 a medida ----------
RUIDO = lambda n: 200 * (0.25 / n) ** 0.5       # dois desvios da medida com n lutas (em pontos)


def bn5(n):
    N = max(200, 2 * n); M_ = medidas(N); d = RUIDO(N); P = []; ge = duelo(lambda: do_antes('nobre'), lambda: do_antes('guarda'), N)
    for m, i, b, x, y in M_:
        lo, hi = TB.FAIXA_LUTA if b.get('luta', True) else TB.FAIXA_OFICIO
        if not lo - d <= x <= hi + d: P.append(f"{b['nome']} {x:.0f}% contra o berço")
        if y > (max(TB.FAIXA_GUARDA, ge + 7) if m == 'nobre' else TB.FAIXA_GUARDA) + d: P.append(f"{b['nome']} {y:.0f}% contra o guarda")
    vs = sorted(v for v, _ in TB.NA_LUTA) + [101]
    for m in TB.BUILDS:                                     # a palavra da oferta ("na luta, começa ...") contra a medida
        md = sum(y for a, _, _, _, y in M_ if a == m) / 3; v = TB.BERCO_LUTA[m]
        if not v - 4 <= md <= vs[vs.index(v) + 1] + 4: P.append(f"{m}: a oferta diz \"{TB.na_luta(m).split(':')[0]}\", e a medida é {md:.0f}%")
    fora = [f"{b['nome']} {x:.1f}" for m, i, b, x, y in M_ if b.get('luta', True) and not TB.FAIXA_LUTA[0] <= x <= TB.FAIXA_LUTA[1]]; xs = sorted(M_, key=lambda z: z[3])
    return (f'BN5 A MEDIDA: cada build contra o humano do mesmo berço, como ele nascia antes (sem técnica nem classe): de luta, de {TB.FAIXA_LUTA[0]} a {TB.FAIXA_LUTA[1]}%; de ofício, de {TB.FAIXA_OFICIO[0]} a {TB.FAIXA_OFICIO[1]}%; contra o guarda de antes, até {TB.FAIXA_GUARDA}% (a casa nobre, que com a espada Incomum já fazia {ge:.0f}%, até 7 a mais); e a palavra da oferta sobre a força do berço é a da medida',
            f"{N} lutas por linha (± {d:.1f} de ruído): de {xs[0][3]:.0f}% ({xs[0][2]['nome']}) a {xs[-1][3]:.0f}% ({xs[-1][2]['nome']}), a média {sum(z[3] for z in M_) / len(M_):.0f}%" + (f"; dentro do ruído, mas fora do número seco: {', '.join(fora)}" if fora and not P else '') + (': FORA: ' + ' · '.join(P) if P else ''), not P)


# ---------- BN6 aprender com mestre ----------
def bn6(n):
    import gente, tabelas_mundo as M_
    R_ = {}
    def cena(grau=1, op=0, prata=100, k='corte_fundo', oficio='oficial'):
        E, pid = nascido('mercador', 'a'); p = E['gente'][pid]; q = next(x for x, o in E['gente'].items() if x != pid and o['estado'] == 'vivo' and o['lugar'] == p['lugar'] and not estado.fora(E, x) and not (o.get('habilidades') or {}))
        E['gente'][q].update(grau_oficio=oficio, memoria=[dict(de=pid, o_que='x', peso=op, dia=1)] if op else [], povo=None, marca={}); E['gente'][q].pop('povo'); E['gente'][q]['habilidades'] = {}; p['moedas'] = prata
        estado.aplica(E, 'mestre', [['pessoa', q, 'habilidade', 'aprende', dict(chave=k, origem='mestre', grau=grau)]], texto='prova'); return E, pid, q
    def descansa(E, *ps):
        for x in ps: E['gente'][x]['corpo'].update({m: 0 for m in ('fome', 'sono', 'cansaco') if m in E['gente'][x]['corpo']})
    dito = {}
    for k, op in (('ajuste_fino', 0), ('corte_fundo', 1), ('tranco', 3)):      # fraca, normal, forte: a opinião que basta, e a que falta
        t = H.HABILIDADES[k]['teto']; E, pid, q = cena(op=op, k=k); a = habilidade.ensino_conta(E, pid, q, k); E2, p2, q2 = cena(op=op - 1, k=k); b = habilidade.ensino_conta(E2, p2, q2, k)
        dito[t] = (op, a[2]); R_[f'{t}: com a opinião {op}, de graça; com {op - 1}, paga o salário'] = H.ENSINA_OPINIAO[t] == op and a[:2] == (None, 0) and b[:2] == (None, M_.SALARIO['oficial'])
    E, pid, q = cena(grau=0); R_['quem só tem o Iniciante não ensina'] = 'Aprendiz ou mais' in (recusa(habilidade.ensina, E, pid, q, 'corte_fundo') or '')
    E, pid, q = cena(op=-3); R_['a quem ele quer mal, nem por prata'] = 'nem por prata' in (recusa(habilidade.ensina, E, pid, q, 'corte_fundo') or '')
    E, pid, q = cena(prata=3); x = recusa(habilidade.ensina, E, pid, q, 'corte_fundo') or ''; R_['sem prata e sem estima, recusa e diz os três caminhos'] = 'estima' in x and '6 de prata' in x and 'fala.py' in x
    E, pid, q = cena(); p0, q0 = E['gente'][pid]['moedas'], E['gente'][q]['moedas']; bl = habilidade.ensino_conta(E, pid, q, 'corte_fundo')[2]; d0 = E['relogio']['dia']; vezes = 0; txt = ''
    while 'corte_fundo' not in E['gente'][pid]['habilidades'] and vezes < 60:
        descansa(E, pid, q); vezes += 1
        try: txt = quieto(habilidade.ensina, E, pid, q, 'corte_fundo')
        except SystemExit as x:                             # a jornada dele acabou: a noite passa
            if 'jornada' not in str(x): R_['o ensino pago'] = str(x) and False; break
            import ato; quieto(ato.passa, E, pid, 1, 'esperar', esforco='nada', texto='prova', para=False)
    r = E['gente'][pid]['habilidades'].get('corte_fundo') or {}; pagou = p0 - E['gente'][pid]['moedas']; dias = E['relogio']['dia'] - d0
    R_['paga por bloco, dentro da jornada dele, e a prata só muda de mão'] = pagou == bl * M_.SALARIO['oficial'] and E['gente'][q]['moedas'] - q0 == pagou and dias >= bl // M_.JORNADA - 1
    R_['nasce no Iniciante, de um mestre (até o Mestre)'] = r.get('grau') == 0 and str(r.get('origem', '')).startswith('mestre:') and not estado.valida(E)
    R_['as que ninguém ensinava se ensinam'] = all('Me' in H.HABILIDADES[k]['origens'] for k in ('corte_fundo', 'golpe_quebra', 'varrida', 'teima', 'brado')) and all('Me' in H.HABILIDADES[k]['origens'] for k, a in H.ARTES.items() if a['porte'] == 'pequena')
    E, pid, q = cena(op=1); m = habilidade.mestres(E); R_['a MESA diz quem ensina o quê, numa linha'] = len(m) == 1 and 'corte_fundo' in m[0] and 'de graça' in m[0] and f'[{q}]' in m[0] and '\n' not in m[0] and m[0] in '\n'.join(habilidade.voce(E))
    R_['os blocos: 6, 10 e 20'] = tuple(H.ENSINA_BLOCOS[x] for x in ('fraco', 'normal', 'forte')) == (6, 10, 20)
    mau = [k for k, v in R_.items() if not v]
    return ('BN6 APRENDER COM MESTRE: quem tem o Aprendiz já ensina (ela nasce no Iniciante); de graça com a opinião 0, 1 ou 3 (fraca, normal, forte), ou pelo salário dele por bloco, dentro da jornada; 6, 10 ou 20 blocos; a MESA diz quem ensina o quê',
            f"{len(R_)} conferidas; pago: {bl} blocos por {pagou} de prata em {dias} dias; o texto: \"{txt[:150]}\"; a MESA: \"{(m or ['?'])[0][:170]}\"" + (': ERRADO: ' + ' · '.join(mau) if mau else ''), not mau)


# ---------- BN7 reabrir a criação no save ----------
def _luta_do_save(E, pid, b, r):
    """o personagem luta uma luta (contra um lobo, ou dois; e outra, se ela acabar antes de as duas saírem) mandando as duas técnicas: devolve as que usou de verdade e as que valem sozinhas e estavam acesas"""
    ts = TB.tecs(b); usou = set()
    for z in range(16):
        fa = dict(estado.lutador(E, pid), controla=True); fa['nome'] = 'Prova'; S = luta.nova([fa], [dict(bichos.bicho('lobo'), nome=f'lobo {j + 1}') for j in range(2 if z % 4 == 3 else 1)], 'longe' if z % 2 else 'perto', quieto=True); k = 0
        while luta.corre(S, interativo=True) == 'parada' and k < 40:
            k += 1; f = luta.por_nome(S, 'Prova')
            if f['estado'] != 'pe': continue
            o = next((o for o in agora.opcoes(S, f) if o['k'] in ts and o['k'] not in (f.get('hab_usos') or {}) and o['k'] not in usou and o['pode']), None)
            luta.ordem(S, f"Prova: {o['ordem']}" if o else 'Prova: ' + ('recuar' if 'pe_lebre' in ts and 'pe_lebre' not in usou and k > 1 and f['pv'] > 0 else 'atacar'))
        f = luta.por_nome(S, 'Prova'); usou |= {t for t in ts if (f.get('hab_usos') or {}).get(t)} | {t for t in ts if t in agora.SOZINHAS and t in (f.get('hab') or {})}
        if usou >= set(ts): break
    return usou


def bn7(n):
    src = os.path.join(AQUI, 'mundo'); P = []; L = []
    if not os.path.exists(os.path.join(src, 'relogio.json')): return ('BN7 REABRIR A CRIAÇÃO NO SAVE', 'não há save ao lado do motor: nada a medir', True)
    import mare, turno, tabelas_povos as TP
    with rascunho() as d:
        shutil.copytree(src, d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('saidas', 'lutas')); E = estado.carrega(); r = random.Random(7)
        vivo = next((k for k, p in E['gente'].items() if p.get('jogador') and p['estado'] == 'vivo'), None)
        if vivo:                                            # o save já tem personagem vivo: na cópia, ele morre (a prova é a da cadeira vaga)
            recusou = 'está vivo' in (recusa(cria.reabre, E) or ''); P += [] if recusou else ['reabriu com o personagem vivo']
            estado.aplica(E, 'mestre', [['pessoa', vivo, 'estado', 'poe', 'morto']], texto='prova'); cria._deixa_cadeira(E, [vivo])
        antes_mare = [b['molde'] for b in cria.bercos(E)]
        if not mare.vale(E):
            for tipo, ef, texto in quieto(mare.efeitos_entrada_magia, E): estado.aplica(E, tipo, ef, texto=texto)
        hora = lambda: json.dumps({k: v for k, v in E['relogio'].items() if k != 'eventos'}, sort_keys=True); st = hora(); outras = [q['texto'] for q in E['turno']['perguntas'] if not q.get('cria')]
        diz = quieto(cria.reabre, E); t = E['turno']['perguntas']; ns = [(q['n'], q.get('cria')) for q in t]
        if ns[:5] != list(enumerate(cria.CAMPOS, 1)): P.append(f'as perguntas não abriram de 1 a 5: {ns[:6]}')
        if [q['texto'] for q in t if not q.get('cria')] != outras: P.append('uma pergunta que não é da criação se perdeu')
        if hora() != st or estado.valida(E): P.append('o relógio andou, ou o estado ficou torto')
        quieto(cria.reabre, E); ns2 = [(q['n'], q.get('cria')) for q in E['turno']['perguntas']]
        if ns2 != ns: P.append('reabrir duas vezes não dá no mesmo')
        estado.grava(E); E = estado.carrega(); proximo = 'eu' if 'eu' not in E['gente'] else next(f'eu_{i}' for i in range(2, 99) if f'eu_{i}' not in E['gente']); bs = [b['molde'] for b in cria.bercos(E)]
        povos_ = list(TP.POVOS); combos = [(povos_[k % len(povos_)], k % len(bs), 'abc'[(k + k // 3) % 3]) for k in range(max(12, len(bs)))]; vistos = set(); mesas = []
        for k, (povo, bi, qual) in enumerate(combos):
            F = copy.deepcopy(E); m = bs[bi]; cp, cb, ci = 'abcdef'[povos_.index(povo)], cria.LETRAS[bi], cria.LETRAS[k % 17]; cod = f'1{cp}.2{cb}.3{ci}.4{qual}' + (f'.5{cria.LETRAS[(k + 3) % 17]}' if povo == 'humano' else '')
            try:
                if k % 2: quieto(turno.responde, F, cod); q4 = ''; ds = cria._le_codigos(F)      # metade pelo turno.py responde, metade pelo código no `nasce`
                else: ds = cria._le_codigos(F, cod)
                quieto(cria.nasce, F, ds['povo'], ds['berco'], ds['inclinacao'], f'Prova', ds.get('inclinacao2'), ds.get('build'))
            except SystemExit as x: P.append(f'{cod}: {x}'); continue
            pid = estado.eu(F); p = F['gente'][pid]; b = TB.BUILDS[m][('abc').index(qual)]
            if pid != proximo or (p.get('povo') or 'humano') != povo or p['marca']['nascenca']['build'] != b['chave'] or p['inclinacao'] != cria.TT.CAMINHOS[k % 17]: P.append(f'{cod}: nasceu outro ({pid}, {p.get("povo")}, {p["marca"]["nascenca"]})')
            if estado.valida(F) or any(q.get('cria') for q in F['turno']['perguntas']): P.append(f'{cod}: o estado ficou torto, ou a pergunta ficou aberta')
            u = _luta_do_save(F, pid, b, r)
            if u != set(TB.tecs(b)): P.append(f"{cod} ({b['nome']}): na luta não saiu {set(TB.tecs(b)) - u}")
            vistos.add((povo, m)); mesas.append(len(turno.mesa(F).encode()))
        F = copy.deepcopy(E); ds = cria._le_codigos(F, '1b.2a.3e'); quieto(cria.nasce, F, ds['povo'], ds['berco'], ds['inclinacao'], 'Prova', ds.get('inclinacao2'), ds.get('build')); p = F['gente'][estado.eu(F)]
        if p['marca']['nascenca']['build'] != TB.BUILDS[bs[0]][0]['chave'] or estado.valida(F): P.append('sem a build dita não nasceu a primeira do berço')
        quieto(estado.grava, F); G = estado.carrega()
        if estado.valida(G) or estado.eu(G) != proximo: P.append('gravado e aberto de novo, o estado não vale')
    falta = {x for x in TP.POVOS} - {a for a, _ in vistos}, set(bs) - {b for _, b in vistos}
    if any(falta): P.append(f'faltou provar {falta}')
    return ('BN7 REABRIR A CRIAÇÃO NUMA CÓPIA DO SAVE: as perguntas de hoje na frente, de 1 a 5, e as outras depois; o relógio não anda; cada povo e cada berço, metade pelo `responde` e metade pelo código, nasce inteiro e usa as duas técnicas numa luta; sem a build dita, a primeira',
            f"{len(combos)} combinações, {len({a for a, _ in vistos})} povos e {len({b for _, b in vistos})} berços (antes da Maré o save tinha {len(antes_mare)}); nasce como {proximo}; {len(outras)} outras perguntas guardadas; a MESA de quem nasce: até {max(mesas or [0])} bytes" + (': ERRADO: ' + ' · '.join(P[:6]) if P else ''), not P)


# ---------- BN8 os códigos ----------
def bn8(n):
    R_ = {}; E = mundo(); quieto(cria.perguntas, E); q = E['turno']['perguntas']
    le = lambda c, E_=E: cria._le_codigos(copy.deepcopy(E_), c)
    R_['três códigos continuam valendo (a build fica por conta do berço)'] = le('1a.2a.3e') == dict(povo='humano', berco=0, inclinacao='forja')
    R_['a ordem de hoje'] = le('1a.2b.3c.4c.5a') == dict(povo='humano', berco=1, inclinacao='peso', build='c', inclinacao2='fio')
    R_['fora de ordem, pela chave'] = le('4b.3c.1b.2a') == dict(povo=cria.POVOS[1], berco=0, inclinacao='peso', build='b')
    R_['a 5 "nenhuma"'] = 'inclinacao2' not in le('1a.2b.3c.4c.5r')
    V = mundo(); quieto(cria.perguntas, V); V['turno']['perguntas'] = [x for x in V['turno']['perguntas'] if x['cria'] != 'build']      # o caderno de antes da build: a 4 era a segunda inclinação
    for k, x in enumerate(V['turno']['perguntas'], 1): x['n'] = k
    R_['as perguntas de antes: a 4 é a segunda inclinação'] = le('1a.2b.3c.4a', V) == dict(povo='humano', berco=1, inclinacao='peso', inclinacao2='fio')
    S = mundo(); R_['sem pergunta aberta: a ordem de hoje, e o "4r" de antes não atrapalha'] = le('1a.2b.3c.4b', S).get('build') == 'b' and 'build' not in le('1a.2b.3c.4r', S)
    R_['a build que não há é recusada'] = 'a, b ou c' in (recusa(cria._le_codigos, copy.deepcopy(E), '1a.2a.3e.4d') or '') and 'não é de nenhuma pergunta' in (recusa(cria._le_codigos, copy.deepcopy(E), '1a.2a.3e.9d') or '')
    import turno
    F = copy.deepcopy(E); quieto(turno.responde, F, '2c'); q4 = next(x for x in F['turno']['perguntas'] if x['cria'] == 'build'); nm = [b['nome'].upper() for b in TB.BUILDS[cria.bercos(F)[2]['molde']]]
    R_['dito só o berço, a pergunta da build mostra as três dele'] = all(nm[i] in q4['opcoes']['abc'[i]] for i in range(3))
    dito = quieto(turno.responde, F, '1b.3e.4b'); R_['a resposta guardada diz o nome da build'] = 'Alabarda da Ronda' in dito and 'berço a:' not in dito; d = cria._le_codigos(F); R_['respondido em duas vezes, o `nasce` lê o que o caderno guardou'] = d == dict(povo=cria.POVOS[1], berco=2, inclinacao='forja', build='b')
    mau = [k for k, v in R_.items() if not v]
    return ('BN8 OS CÓDIGOS: cada resposta se lê pela pergunta daquele número (a chave), e não pela posição', f"{len(R_)} conferidas" + (': ERRADO: ' + ' · '.join(mau) if mau else ''), not mau)


BANCO = dict(bn1=bn1, bn2=bn2, bn3=bn3, bn4=bn4, bn5=bn5, bn6=bn6, bn7=bn7, bn8=bn8)
def provas(n=300, so=None): return [f(n) for k, f in BANCO.items() if not so or k in so]


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 300; ps = [x for x in sys.argv[2:] if x != 'medir']
    if 'medir' in sys.argv:
        for m in TB.BUILDS: print(f"{m} de antes contra o guarda de antes: {duelo(lambda: do_antes(m), lambda: do_antes('guarda'), n):.0f}%") if not ps or m in ps else None
        for m, i, b, x, y in medidas(n, ps): print(f"{m:9} {'abc'[i]} {b['nome']:24} contra o berço de antes {x:4.0f}%{'' if TB.FAIXA_LUTA[0] <= x <= TB.FAIXA_LUTA[1] else ' *'} · contra o guarda de antes {y:4.0f}%{'' if y <= TB.FAIXA_GUARDA else ' *'}", flush=True)
        sys.exit()
    res = provas(n, [x for x in ps if x in BANCO])
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam.")
    sys.exit(0 if all(p for _, _, p in res) else 1)
