"""provas_build.py [N] [medir] — O BANCO DA BUILD DO NASCIMENTO E DAS ORDENS DE AGORA (a etapa do Dia 310, a parte 7; a regra: projeto/etapa_310/regra_build.md).
`medir`: só a tabela das medidas da BN5 (cada build contra o berço de antes e contra o guarda de antes), com N por linha; ou o nome de uma prova (bn1 a bn13).
BN9 a BN13 (a revisão da etapa): o que a oferta DIZ contra o que nasce, e os comandos de verdade (`cria.py`, `turno.py`) por cima de um mundo de prova gravado em pasta temporária."""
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
        if any(k not in H.LUTA for k in ts): e('a técnica não é de luta')
        cl = p.get('classe') or {}; f = TC.catalogo(1)[b['classe']]
        if cl.get('chave') != b['classe'] or f['rar'] != 'Comum' or not all((hb.get(h) or {}).get('classe') for h in f['H']): e('a classe (Comum, com a habilidade dela) não nasceu')
        if arvore.vagas_usadas(p) > arvore.vagas(p) if hasattr(arvore, 'vagas_usadas') else habilidade.vagas_usadas(p) != 2 + bool(b['lance']): e('as duas técnicas ocupam duas vagas (e o lance do berço, a terceira), e a da classe, nenhuma')
        lc = b['lance']                                     # (a equipe, novas) o lance do berço: no Iniciante, serve à arma, e não é uma das duas
        if lc and (hb.get(lc, {}).get('grau') != TB.LANCE_GRAU or lc in ts or lc not in H.LUTA or H.HABILIDADES[lc].get('gesto') or (H.HABILIDADES[lc]['armas'] and arma not in H.HABILIDADES[lc]['armas'])): e(f'o lance do berço ({lc}) não nasceu no Iniciante, ou não serve à arma')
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
    return ('BN1 A TABELA DAS BUILDS: três por berço; a arma da build na mão, com a mão de Iniciante; duas técnicas que servem a ela, no Aprendiz, sem gastar ponto da árvore, em duas vagas (dez builds trazem o lance do berço, no Iniciante, na terceira); a classe Comum com a habilidade dela; nada a mais do que o berço dava (a soma da mão, os atributos, o valor do que leva)',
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
        if any(not TB.faz(k, g) or TB.faz(k, g) not in t for k, g in TB.ordens(b)) or any(not TB.curta(k) for k, _ in TB.ordens(b)): e('o lance do berço sem dizer o que faz')      # (a equipe, novas) e a frase curta da MESA da criação
        if '{' in t or '}' in t or '_' in t or 'None' in t or re.search(r'\bC:', t): e('sobrou chave de tabela no texto')
        if not un[0] or un[0][1:] not in t: e('a oferta não diz a única da classe')
        if b['contra'] not in t: e('a oferta esconde a desvantagem')
        if ('de ofício' in ls[0]) != (not b.get('luta', True)): e('a de ofício não diz que perde na luta')
    for k in H.LUTA:                                        # as ORDENS DE AGORA usam a mesma frase: nenhuma habilidade de luta sem ela (a frente do catálogo: já não há a que a luta não lê)
        if k not in TB.FAZ and k not in agora.ARTE_GRANDE_FAZ: P.append(f'{k}: sem a frase do que faz')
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
        proprias = [o['k'] for o in agora.opcoes(S, luta.por_nome(S, 'Prova')) if o['pode'] and o['ordem']]      # (a equipe, novas) O NASCIMENTO SEM HABILIDADE VAZIA: três ordens que são DELE, na primeira parada
        if len(set(proprias)) < 3: P.append(f"{b['nome']}: só {len(set(proprias))} ordens próprias na primeira parada ({proprias})")
        for h in TB.tecs(b):                                # as duas técnicas da build aparecem na primeira parada: com a ordem, ou entre as que valem sozinhas
            nm = agora._nm(habilidade.nome(h))
            if h == 'estanca': F = copy.deepcopy(S); luta.por_nome(F, 'Prova')['pv'] -= 3; F['conta'] = dict(F.get('conta') or {}); t_ = '\n'.join(agora.linhas(F))      # só serve a quem se feriu: aparece na primeira ferida
            else: t_ = t
            if nm not in t_: P.append(f"{b['nome']}: {nm} não aparece nas ordens")
        q = luta.situacao(S); cab = x[0].split(' (escreva')[0] if x else ''      # (a equipe, novas) a linha de cima das ordens, e não cada palavra dela: a tela do celular (a leitura) diz o resto do jeito dela
        if cab not in q or q.index('PAROU PORQUE') > q.index(cab): P.append(f"{b['nome']}: o quadro não mostra as ordens depois do PAROU PORQUE")
    for j in range(max(40, n)):
        m, i, b = TODAS[j % len(TODAS)]; S = _cena(m, i, k=j, carga={'cura:0': 1, 'fúria:0': 1} if j % 2 else {}); f, e, c = _anda(S, r); tot += c; P += [f"{b['nome']}: a ordem listada foi recusada: {x}" for x in e]; listadas.setdefault(b['nome'], set()).update(f)
    S = luta.nova([dict(da_build('guarda', 0), nome='X', id='x')], [bichos.bicho('lobo')], 'perto', quieto=True); mudo = 'ORDENS DE AGORA' not in luta.situacao(S)      # quem o jogador não comanda: nada
    S = luta.nova([dict(do_antes('guarda'), nome='X', id='x', controla=True)], [bichos.bicho('lobo')], 'perto', quieto=True); cheio = [l for l in luta.situacao(S).split('\n') if l.startswith('  `')]      # (a equipe, leitura e novas) quem o jogador comanda e não traz técnica: antes, o quadro calava; agora mostra as ordens que toda pessoa sempre teve (SEMPRE PODE), o gesto da arma e a Guarda Fechada
    if not mudo: P.append('o quadro mostra ordens a quem o jogador não comanda')
    if len(cheio) < 3 or not agora.opcoes(S, luta.por_nome(S, 'X')): P.append(f'quem não traz técnica nenhuma vê {len(cheio)} ordens (o SEMPRE PODE e o gesto da arma pedem três)')
    S = _cena('guarda', 1, contra=[dict(do_antes('guarda'), nome='o guarda', id='g')]); f = luta.por_nome(S, 'Prova'); f['fol'] = 0; sem = [x for x in agora.linhas(S) if x.startswith('  não agora') and 'fôlego' in x]      # sem fôlego: a Arte diz por que não
    if not sem: P.append('sem fôlego, a Arte não diz por que não sai')
    msg = recusa(luta.ordem, _cena('guarda', 0), 'Prova: fazer bigorna') or ''
    if 'atacar ALVO bigorna' not in msg: P.append('`fazer bigorna` não ensina a ordem certa')
    return ('BN3 AS ORDENS DE AGORA: depois do PAROU PORQUE, só para quem o jogador comanda: cada técnica, Arte, feitiço e poção com a ordem exata; toda ordem listada como possível é aceita pela luta; as duas técnicas da build aparecem na primeira parada, e nela há ao menos três ordens próprias; ler não rola nem muda nada; a que não pode diz por quê',
            f"{len(TODAS)} builds na primeira parada (de {min(linhas)} a {max(linhas)} linhas); {max(40, n)} lutas ordem a ordem, {tot} paradas, {sum(len(v - {None}) for v in listadas.values())} ordens diferentes dadas; \"{(sem or ['?'])[0].strip()}\"" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:8])) if P else ''), not P)


# ---------- BN4 as vagas ----------
def bn4(n):
    E, pid = nascido('guarda', 'a'); p = E['gente'][pid]; R_ = {}; dia = E['relogio']['dia']
    def poe(k, o='mestre'): return estado.aplica(E, 'mestre', [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=o)]], texto='prova')
    R_['nasce com 2 de 4 (a da classe não ocupa)'] = (habilidade.vagas_usadas(p), habilidade.vagas(p), habilidade.vagas_livres(p)) == (2, 4, 2) and arvore.vagas(p) == 4
    E3, p3 = nascido('guarda', 'b'); q3 = E3['gente'][p3]; R_['com o lance do berço, nasce com 3 de 4'] = (habilidade.vagas_usadas(q3), habilidade.vagas(q3), habilidade.vagas_livres(q3)) == (3, 4, 1)      # (a equipe, novas) o Alabarda da Ronda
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
    R_['as que ninguém ensinava se ensinam'] = all('Me' in H.HABILIDADES[k]['origens'] for k in ('corte_fundo', 'golpe_quebra', 'varrida', 'teima', 'brado')) and all('Me' in H.HABILIDADES[k]['origens'] for k, a in H.ARTES.items() if a['porte'] == 'pequena' and not a.get('gesto'))      # (a equipe, novas) o gesto é de quem tem a arma na mão: não se ensina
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
        if ns[:6] != list(enumerate(cria.ORDEM, 1)) or cria.ORDEM[:5] != cria.CAMPOS: P.append(f'as perguntas não abriram de 1 a 6: {ns[:7]}')      # (a equipe, veio) as cinco de sempre com o número de sempre, e a sexta, à escolha: o veio da única
        if [q['texto'] for q in t if not q.get('cria')] != outras: P.append('uma pergunta que não é da criação se perdeu')
        if hora() != st or estado.valida(E): P.append('o relógio andou, ou o estado ficou torto')
        quieto(cria.reabre, E); ns2 = [(q['n'], q.get('cria')) for q in E['turno']['perguntas']]
        if ns2 != ns: P.append('reabrir duas vezes não dá no mesmo')
        estado.grava(E); E = estado.carrega(); proximo = 'eu' if 'eu' not in E['gente'] else next(f'eu_{i}' for i in range(2, 99) if f'eu_{i}' not in E['gente']); bs = [b['molde'] for b in cria.bercos(E)]
        povos_ = list(TP.POVOS); combos = [(povos_[k % len(povos_)], k % len(bs), 'abc'[(k + k // 3) % 3]) for k in range(max(12, len(bs)))]; vistos = set(); mesas = []
        for k, (povo, bi, qual) in enumerate(combos):
            F = copy.deepcopy(E); m = bs[bi]; cp, cb, ci = 'abcdef'[povos_.index(povo)], cria.LETRAS[bi], cria.LETRAS[k % 17]; cod = f'1{cp}.2{cb}.3{ci}.4{qual}' + (f'.5{cria.LETRAS[(k + 3) % 17]}' if povo == 'humano' else '')
            try:
                if k % 2: quieto(turno.responde, F, cod); ds, _ = cria.pedido(F)      # metade pelo turno.py responde, metade pelo código no `nasce`; os dois pelo `pedido`, que é o que o comando chama (a revisão da etapa)
                else: ds, _ = cria.pedido(F, cod)
                quieto(cria.nasce, F, ds['povo'], ds['berco'], ds['inclinacao'], f'Prova', ds.get('inclinacao2'), ds.get('build'))
            except SystemExit as x: P.append(f'{cod}: {x}'); continue
            pid = estado.eu(F); p = F['gente'][pid]; b = TB.BUILDS[m][('abc').index(qual)]
            if pid != proximo or (p.get('povo') or 'humano') != povo or p['marca']['nascenca']['build'] != b['chave'] or p['inclinacao'] != cria.TT.CAMINHOS[k % 17]: P.append(f'{cod}: nasceu outro ({pid}, {p.get("povo")}, {p["marca"]["nascenca"]})')
            if estado.valida(F) or any(q.get('cria') for q in F['turno']['perguntas']): P.append(f'{cod}: o estado ficou torto, ou a pergunta ficou aberta')
            u = _luta_do_save(F, pid, b, r)
            if u != set(TB.tecs(b)): P.append(f"{cod} ({b['nome']}): na luta não saiu {set(TB.tecs(b)) - u}")
            vistos.add((povo, m)); mesas.append(len(turno.mesa(F).encode()))
        F = copy.deepcopy(E); nao = recusa(cria.pedido, F, '1b.2a.3e') or ''      # (a revisão da etapa) sem a build dita o nascimento RECUSA e diz o que falta: antes nascia a primeira do berço, calado
        if 'a build' not in nao or 'o povo' in nao: P.append(f'sem a build dita, o pedido não recusou dizendo que falta a build («{nao[:80]}»)')
        G_ = copy.deepcopy(E); G_['turno']['perguntas'] = [q for q in G_['turno']['perguntas'] if q.get('cria')]; mc = len(turno.mesa(G_).encode())      # a MESA da criação (só as perguntas dela abertas): enxuta
        if mc >= 13000: P.append(f'a MESA da criação tem {mc} bytes (a meta: menos de 13 KB)')      # (a equipe, novas e veio) a meta era 12 KB: subiu para caber a frase de cada técnica ao lado do nome e a sexta pergunta, que diz os quatro veios por inteiro (DESENHO_EQUIPE.md, seção 6)
        ds, _ = cria.pedido(F, '1b.2a.3e.4a'); quieto(cria.nasce, F, ds['povo'], ds['berco'], ds['inclinacao'], 'Prova', ds.get('inclinacao2'), ds.get('build')); p = F['gente'][estado.eu(F)]
        if p['marca']['nascenca']['build'] != TB.BUILDS[bs[0]][0]['chave'] or estado.valida(F): P.append('com a build dita (4a) não nasceu a primeira do berço')
        quieto(estado.grava, F); G = estado.carrega()
        if estado.valida(G) or estado.eu(G) != proximo: P.append('gravado e aberto de novo, o estado não vale')
    falta = {x for x in TP.POVOS} - {a for a, _ in vistos}, set(bs) - {b for _, b in vistos}
    if any(falta): P.append(f'faltou provar {falta}')
    return ('BN7 REABRIR A CRIAÇÃO NUMA CÓPIA DO SAVE: as perguntas de hoje na frente, de 1 a 6, e as outras depois; o relógio não anda; cada povo e cada berço, metade pelo `responde` e metade pelo código, nasce inteiro e usa as duas técnicas numa luta; sem a build dita, o pedido recusa; a MESA da criação cabe em 13 KB',
            f"{len(combos)} combinações, {len({a for a, _ in vistos})} povos e {len({b for _, b in vistos})} berços (antes da Maré o save tinha {len(antes_mare)}); nasce como {proximo}; {len(outras)} outras perguntas guardadas; a MESA da criação: {mc} bytes; a de quem nasce: até {max(mesas or [0])} bytes" + (': ERRADO: ' + ' · '.join(P[:6]) if P else ''), not P)


# ---------- BN8 os códigos ----------
def bn8(n):
    R_ = {}; E = mundo(); quieto(cria.perguntas, E); q = E['turno']['perguntas']
    le = lambda c, E_=E: cria._le_codigos(copy.deepcopy(E_), c)
    R_['três códigos se leem pelo número (a build e a 5 que faltam, quem recusa é o `pedido`: BN10)'] = le('1a.2a.3e') == dict(povo='humano', berco=0, inclinacao='forja') and 'a build' in (recusa(cria.pedido, copy.deepcopy(E), '1a.2a.3e') or '')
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


# ---------- AS PROVAS DA REVISÃO DA ETAPA (BN9 a BN13): o que o jogador LÊ na oferta contra o que nasce, e os comandos de verdade por cima de um mundo de prova ----------
def _inteira(f):
    """a prova que quebra no meio (o motor de antes não tem o que ela chama) FALHA dizendo onde, e as outras seguem"""
    def g(n):
        try: return f(n)
        except SystemExit as x: return (f.__name__.upper(), f'QUEBROU: {str(x)[:300]}', False)
        except Exception as x:
            import traceback; return (f.__name__.upper(), f'QUEBROU: {type(x).__name__}: {x} · {traceback.format_exc().splitlines()[-3].strip()}', False)
    g.__name__ = f.__name__; return g


def _dita(o, i, j, curta=False):
    """O QUE A OFERTA DIZ ao jogador que o berço de letra i leva com a build j (a oferta inteira, ou a curta): dict(prata, do_berco, pecas, carga, muda, aperto). A prata e a carga são as da
    linha do berço com o que a linha da build diz que muda por cima; as peças, as da linha da build quando ela as diz (a curta as diz sempre, entre parênteses), senão as do berço.
    None: a oferta não tem a linha. Lê só o TEXTO (é o que o jogador tem na mão quando escolhe)"""
    L = o.split('\n'); sb, sd, rec = (' · leva ', ' · muda: ', '    ') if curta else (' · leva: ', ' · muda o que o berço leva: ', '     ')
    k = next((n for n, x in enumerate(L) if x.startswith(f'  {cria.LETRAS[i]}) ') and sb in x), None)
    if k is None: return None
    d = next((x for x in L[k + 1:k + 12] if x.startswith(f"{rec}{'abc'[j]}) ")), ''); muda = d.split(sd, 1)[1] if sd in d else ''; leva = L[k].split(sb, 1)[1].split(' · ')[0]
    nomes = lambda t: sorted(x.strip().rsplit(' ', 1)[0] if x.strip().rsplit(' ', 1)[-1] in T.CATS else x.strip() for x in re.split(r', | e ', t) if x.strip())
    out = dict(prata=None, do_berco=None, pecas=[], carga={}, muda=muda, aperto='a casa está apertada' in leva + muda)
    for x in leva.split(', '):                              # a linha do berço: as peças, a prata, os bens
        m = re.match(r'(\d+) de (.+?)(?: \(.*)?$', x.strip())
        if m and m.group(2) == 'prata': out['prata'] = out['do_berco'] = int(m.group(1))
        elif m: out['carga'][m.group(2)] = float(m.group(1))
        elif x.strip(): out['pecas'] += nomes(x)
    for x in muda.split('; '):                              # a linha da build: o que ela muda
        m = re.match(r'(\d+) de (.+?)(?: \(.*)?$', x.strip())
        if x.startswith('as peças são '): out['pecas'] = nomes(x[len('as peças são '):])
        elif m and m.group(2) == 'prata': out['prata'] = int(m.group(1))
        elif m: out['carga'][m.group(2)] = float(m.group(1))
        elif x.startswith('sem '): out['carga'][x[4:].strip()] = 0.0
    if curta:
        m = re.match(r"\s+[abc]\) [^(]+\(([^()]*)\)", d); out['pecas'] = nomes(re.sub(r', e magia$', '', m.group(1))) if m else []
    out['pecas'] = sorted(out['pecas']); out['carga'] = {k_: v for k_, v in out['carga'].items() if v}
    return out


def _nasceu(F, pid):
    """o que o personagem TEM ao nascer: (a prata, as peças pelo nome delas, a carga pelo nome do bem)"""
    p = F['gente'][pid]
    return p['moedas'], sorted(it['nome'].rsplit(' de ', 1)[0].lower() for it in F['itens']['itens'].values() if it.get('dono') == pid), {estado.nome_bem(k): float(v) for k, v in (p.get('carga') or {}).items() if v}


# ---------- BN9 a prata, as peças e a carga: a oferta diz o que nasce ----------
@_inteira
def bn9(n):
    import mercado, turno
    P = []; nasc = 0; zeros = 0; dif = 0
    for rot, bolsa, caixa in (('o mundo como está', None, None), ('a casa sem prata (a bolsa de quem cria e o caixa do lugar vazios)', 0, 0), ('a bolsa curta (7 na bolsa, 4 no caixa)', 7, 4)):
        E = mundo(); bs = cria.bercos(E)
        if bolsa is not None:
            ef = [['pessoa', k, 'moedas', 'soma', bolsa - (E['gente'][k].get('moedas') or 0)] for k in sorted({b['chefe'] for b in bs})] + [['estoque', lid, 'prata', 'soma', caixa - E['lugares'][lid]['estoque'].get('prata', 0)] for lid in sorted({b['lugar'] for b in bs})]
            if estado.aplica(E, 'mestre', [x for x in ef if x[4]], texto='prova: a casa apertada') is None: P.append(f'{rot}: a prova não conseguiu apertar a casa')
        o = cria.ofertas(E); oc = cria.ofertas_curta(E) if hasattr(cria, 'ofertas_curta') else ''; G = copy.deepcopy(E); quieto(cria.perguntas, G); q = next(x for x in G['turno']['perguntas'] if x.get('cria') == 'berco')
        for i, b in enumerate(bs):
            m = b['molde']; mo = re.search(r'leva (\d+) de prata', q['opcoes'][cria.LETRAS[i]]); d0 = _dita(o, i, 0)
            if not mo or d0 is None or int(mo.group(1)) != d0['do_berco']: P.append(f"{rot}, {m}: a pergunta do berço não diz a prata que a oferta diz ({mo.group(1) if mo else 'nada'} e {d0 and d0['do_berco']})")
            for j, bd in enumerate(TB.BUILDS[m]):
                if bolsa == 7 and j != i % 3: continue      # na bolsa curta, uma build por berço basta (a conta é a mesma)
                F = copy.deepcopy(E); tot = mercado.prata_do_mundo(F); c0 = F['gente'][b['chefe']].get('moedas') or 0; l0 = F['lugares'][b['lugar']]['estoque'].get('prata', 0)
                quieto(cria.nasce, F, 'humano', i, 'fio', 'Prova', None, 'abc'[j]); pid = estado.eu(F); p = F['gente'][pid]; prata, pecas, carga = _nasceu(F, pid); d = _dita(o, i, j); c = _dita(oc, i, j, curta=True); nasc += 1; zeros += prata == 0
                e = lambda x: P.append(f"{rot}, {bd['nome']}: {x}")
                if d is None: e('a oferta inteira não tem a linha dele'); continue
                if d['prata'] != prata: dif += 1; e(f"a oferta diz {d['prata']} de prata e ele nasce com {prata}")
                if d['pecas'] != pecas: e(f"a oferta diz as peças {d['pecas']} e ele nasce com {pecas}")
                if d['carga'] != carga: e(f"a oferta diz a carga {d['carga']} e ele nasce com {carga}")
                f0 = list((R.BERCOS[m][10] or {}).get('feiticos') or []); f1 = list(p.get('feiticos') or [])
                if any(f"perde o feitiço {T.nome_feitico(f)}" not in d['muda'] for f in f0 if f not in f1) or any(f"ganha o feitiço {T.nome_feitico(f)}" not in d['muda'] for f in f1 if f not in f0): e('a oferta não diz o feitiço que a build tira ou dá')
                if c is None or c['prata'] != prata or c['pecas'] != pecas: e(f"a oferta curta diz {c and (c['prata'], c['pecas'])} e ele nasce com {(prata, pecas)}")
                if mercado.prata_do_mundo(F) != tot or estado.valida(F): e('o nascimento criou ou sumiu com prata, ou deixou o estado torto')
                x = c0 - (F['gente'][b['chefe']].get('moedas') or 0); y = l0 - F['lugares'][b['lugar']]['estoque'].get('prata', 0)
                if x + y != prata or x < 0 or y < 0 or (y and x != c0): e(f"a prata não saiu primeiro da bolsa de quem cria e depois do caixa (da bolsa {x} de {c0}, do caixa {y} de {l0}, e ele tem {prata})")
                if bolsa == 0 and (prata or not d['aperto'] or not c['aperto']): e('com a casa sem prata, não nasceu com 0, ou a oferta não disse que a casa está apertada')
    return ('BN9 A OFERTA DIZ O QUE NASCE: a prata (a de hoje: primeiro da bolsa de quem cria, o resto do caixa do lugar; nada cria prata), as peças e a carga que a oferta inteira, a curta e a pergunta do berço dizem são as que o personagem tem ao nascer, com a casa farta, vazia e curta',
            f"{nasc} nascimentos em 3 mundos: {dif} com prata diferente da dita; {zeros} nascem com 0 (ditos antes)" + (f': ERRADO ({len(P)}): ' + ' · '.join(P[:5]) if P else ''), not P)


# ---------- os comandos de verdade (cria.py, turno.py), cada cenário numa cópia fresca de um mundo de prova gravado em pasta temporária ----------
def _cli(d, *a):
    """roda o comando como o Mestre o roda, por cima do mundo da pasta d: (o código de saída, o que ele disse)"""
    import subprocess
    r = subprocess.run([sys.executable] + [str(x) for x in a], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=d), capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout + r.stderr).strip()


def _abre(d): os.environ['MOTOR10_MUNDO'] = d; return estado.carrega()
def _vivo(d): return next((p for p in _abre(d)['gente'].values() if isinstance(p, dict) and p.get('jogador') and p.get('estado') == 'vivo'), None)


@contextlib.contextmanager
def _mesa_de_prova(outras=0):
    """o mundo de prova gravado numa pasta, com as perguntas da criação abertas (e `outras` perguntas que não são dela); devolve a função que dá uma CÓPIA fresca dessa pasta"""
    velho = os.environ.get('MOTOR10_MUNDO')
    with tempfile.TemporaryDirectory() as raiz:
        try:
            b = os.path.join(raiz, 'base'); os.makedirs(b); os.environ['MOTOR10_MUNDO'] = b; quieto(estado.grava, mundo()); _cli(b, 'cria.py', 'perguntas'); k = [0]
            for x in range(outras): _cli(b, 'turno.py', 'pergunta', ('Ficar ou partir?', 'De manhã?')[x % 2], 'a=sim', 'b=não')
            def nova(): k[0] += 1; d = os.path.join(raiz, f'c{k[0]}'); shutil.copytree(b, d); return d
            yield nova
        finally:
            if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = velho


# ---------- BN10 o nascimento não completa calado ----------
@_inteira
def bn10(n):
    P = []; cru = []
    with _mesa_de_prova() as nova:
        E0 = _abre(nova()); bs = cria.bercos(E0); guarda = [b['molde'] for b in bs].index('guarda'); L = cria.LETRAS[guarda]; alab = TB.BUILDS['guarda'][1]['chave']; r_ = cria.LETRAS[len(cria.TT.CAMINHOS)]
        def caso(nome, passos, nasce=None, diz=(), nao_diz=()):
            """os comandos em ordem; `nasce`: None (o último tem de RECUSAR, e ninguém nasce) ou (o povo, a build, o que a saída do nascimento tem de dizer)"""
            d = nova(); rc = 0; o = ''
            for a in passos: rc, o = _cli(d, *a)
            p = _vivo(d); cru.append(o)
            if nasce is None:
                if not rc or p or not all(x in o for x in diz) or any(x in o for x in nao_diz): P.append(f"{nome}: não recusou como devia ({'nasceu ' + (p.get('povo') or 'humano') if p else 'recusou'}: «{o[:140]}»)")
            elif not p or (p.get('povo') or 'humano') != nasce[0] or p['marca']['nascenca']['build'] != nasce[1] or not all(x in o for x in diz): P.append(f"{nome}: não nasceu como pedido ({(p.get('povo') or 'humano') + ', ' + p['marca']['nascenca']['build'] if p else 'não nasceu'}: «{o[:140]}»)")
            else:                                           # o caderno do turno (a MESA e o RETOMAR saem dele) diz o que NASCEU, e não a resposta que o próprio nasce desfez
                cad = {c: r['opcao'].split(' (antes: ')[0] for r in _abre(d)['turno'].get('respondidas') or [] for c in [r.get('nasceu') or r.get('cria')] if c}
                quer = dict(povo=nasce[0], berco=E0['gente'][bs[guarda]['chefe']]['nome'], inclinacao=p['inclinacao'], inclinacao2=p.get('inclinacao2') or 'nenhuma', build=next(b['nome'] for b in TB.BUILDS['guarda'] if b['chave'] == nasce[1]))
                mau = [f'{c}: diz "{cad[c][:40]}", nasceu "{quer[c]}"' for c in cad if quer[c] not in cad[c]]
                if mau: P.append(f"{nome}: o caderno do turno ficou com a resposta desfeita ({'; '.join(mau)})")
        N = lambda *a: ('cria.py', 'nasce') + a + ('nome=Prova',); Rp = lambda c: ('turno.py', 'responde', c)
        caso('sem resposta nenhuma', [N()], diz=('o povo', 'o berço', 'a inclinação', 'a build'))
        caso('sem a build', [N(f'1b.2{L}.3e')], diz=('a build',), nao_diz=('o povo',))
        caso('sem o povo', [N(f'2{L}.3e.4b')], diz=('o povo',))
        caso('o humano sem a 5', [Rp(f'1a.2{L}.3e.4b'), N()], diz=(f'5{r_}',))
        caso('o humano com a 5 "nenhuma"', [Rp(f'1a.2{L}.3e.4b'), N(f'5{r_}')], nasce=('humano', alab), diz=('Inclinação: forja.',))
        caso('o humano que repete na 5 o caminho da 3', [Rp(f'1a.2{L}.3e.4b.5e'), N()], diz=(f'5{r_}', 'OUTRO caminho'))
        caso('o humano que repete na 5 o caminho da letra b', [Rp(f'1a.2{L}.3b.4b.5b'), N()], diz=('"5a"',), nao_diz=('"5b"',))      # a saída que a recusa mostra tem de servir
        caso('o humano que repetiu, e disse a 5 de novo no nasce', [Rp(f'1a.2{L}.3e.4b.5e'), N('5c')], nasce=('humano', alab), diz=('Inclinação: forja e peso',))
        caso('quem não é humano e respondeu a 5', [Rp(f'1b.2{L}.3e.4b.5c'), N()], nasce=('anão', alab), diz=('ficou de lado',))
        caso('o povo em resposta livre', [('turno.py', 'livre', '1', 'anão'), Rp(f'2{L}.3e.4b'), N()], nasce=('anão', alab))
        caso('o povo por extenso, por cima do caderno', [Rp(f'1b.2{L}.3e.4b'), N('povo=humano', 'inclinacao2=nenhuma')], nasce=('humano', alab))
        caso('o berço e a build trocados no próprio nasce', [Rp(f'1b.2{cria.LETRAS[(guarda + 1) % len(bs)]}.3e.4a'), N(f'2{L}.4b')], nasce=('anão', alab))
        caso('o berço que não há', [N(f'1b.2z.3e.4b')], diz=('não há o berço',))
        caso('o código de pergunta que não é da criação', [N(f'1b.2{L}.3e.4b.9a')], diz=('não é de nenhuma pergunta',))
        d = nova(); _cli(d, *N(f'1b.2{L}.3e.4b')); rc, o = _cli(d, *N()); cru.append(o)      # com o personagem vivo, o que falta não é resposta: é que ele já existe
        if not rc or 'já existe' not in o: P.append(f'com o personagem vivo, o `cria.py nasce` não diz que ele já existe: «{o[:140]}»')
    if any('None' in o or re.search(r'\b(berco|inclinacao2?)\b(?!=)', o) for o in cru): P.append('uma recusa mostra chave crua do programa (None, berco, inclinacao2)')
    return ('BN10 O NASCIMENTO NÃO COMPLETA CALADO (o comando `cria.py nasce` de verdade): sem o povo, o berço, a inclinação ou a build, recusa e diz o que falta; o humano diz a 5 (ou "nenhuma"), e a recusa diz a saída; quem não é humano e respondeu a 5 nasce, com o aviso; a resposta livre e o dito por extenso valem; o caderno do turno diz o que nasceu, e não a resposta desfeita; com personagem vivo, diz que ele já existe',
            f"{len(cru)} cenários pelo comando" + (f': ERRADO ({len(P)}): ' + ' · '.join(P[:5]) if P else ''), not P)


# ---------- BN11 os códigos num turno, o nome no outro ----------
@_inteira
def bn11(n):
    P = []
    with _mesa_de_prova(outras=2) as nova:
        d = nova(); bs = cria.bercos(_abre(d)); g = [b['molde'] for b in bs].index('guarda'); L = cria.LETRAS[g]; cod = f'1a.2{L}.3e.4b'; r_ = cria.LETRAS[len(cria.TT.CAMINHOS)]
        _cli(d, 'turno.py', 'responde', cod); rc, o = _cli(d, 'turno.py', 'fecha', 'o jogador escolheu; falta o nome', 'parado')
        def retomar():
            t = open(os.path.join(d, 'RETOMAR.md'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'RETOMAR.md')) else ''
            return [x for x in t.split('## PERGUNTAS ABERTAS')[-1].split('## SÓ O MESTRE')[0].split('\n') if re.match(r'\d+\. ', x)], t.split('## SÓ O MESTRE')[-1]
        def confere(quando):
            ab, so = retomar(); ns = [(q['n'], q.get('cria')) for q in _abre(d)['turno']['perguntas']]
            if rc: P.append(f'{quando}: o turno não fechou: «{o[:140]}»'); return
            if [x.split('. ')[0] for x in ab] != [str(k) for k in range(1, 9)] or not all(w in x for x, w in zip(ab, ('Que povo', 'Que berço', 'Que inclinação', 'Que build', 'segunda inclinação', 'Em que veio', 'Ficar ou partir', 'De manhã'))): P.append(f'{quando}: o RETOMAR não devolve as seis da criação na frente, de 1 a 6, e as outras depois ({[x[:22] for x in ab]})')
            if ns[:6] != list(enumerate(cria.ORDEM, 1)): P.append(f'{quando}: o caderno não guarda as seis da criação de 1 a 6 ({ns})')      # (a equipe, veio) a sexta: o veio da única
            if 'já respondeu' not in so or not all(x in so for x in cod.split('.')): P.append(f'{quando}: o SÓ O MESTRE do RETOMAR não diz o que o jogador já respondeu ({cod})')
        confere('fechado o turno das respostas')
        rc2, o2 = _cli(d, 'cria.py', 'nasce', 'nome=Prova')                     # no turno seguinte, sem repetir os códigos: recusa, e diz como repetir
        if not rc2 or _vivo(d) or cod not in o2: P.append(f'no turno seguinte, o nasce sem os códigos não recusou dizendo como repetir ({cod}): «{o2[:140]}»')
        rc, o = _cli(d, 'turno.py', 'fecha', 'ainda sem o nome', 'parado'); confere('fechado mais um turno sem o nome')
        rc3, o3 = _cli(d, 'turno.py', 'responde', cod); rc4, o4 = _cli(d, 'cria.py', 'nasce', f'5{r_}', 'nome=Prova'); p = _vivo(d)
        if rc3: P.append(f'repetir os códigos no turno do nome não marcou as mesmas perguntas: «{o3[:140]}»')
        if not p or (p.get('povo') or 'humano') != 'humano' or bs[g]['chefe'] not in (p.get('lacos') or {}) or p['marca']['nascenca']['build'] != TB.BUILDS['guarda'][1]['chave'] or p.get('inclinacao') != 'forja':
            P.append(f"no turno do nome, não nasceu o que o jogador escolheu dois turnos antes ({'nasceu outro' if p else 'não nasceu'}: «{o4[:140]}»)")
        outras = [q['texto'] for q in _abre(d)['turno']['perguntas'] if not q.get('licao')]      # (a última lição é pergunta nova de quem nasceu: leva_magia.pergunta)
        if p and outras != ['Ficar ou partir?', 'De manhã?']: P.append(f'depois do nascimento, as perguntas que não eram da criação se perderam ou as da criação ficaram ({outras})')
        d = nova(); _cli(d, 'turno.py', 'responde', cod); _cli(d, 'cria.py', 'nasce', f'5{r_}', 'nome=Prova'); E = _abre(d); k = estado.eu(E)      # nasceu e morreu no MESMO turno: as respostas eram dele, e não do próximo
        quieto(estado.aplica, E, 'mestre', [['pessoa', k, 'estado', 'poe', 'morto']], texto='Prova morreu'); quieto(estado.grava, E); rc, o = _cli(d, 'turno.py', 'fecha', 'nasceu e morreu', 'parado'); ab, so = retomar()
        if rc or len(ab) != 2 or 'já respondeu' in so: P.append(f"quem nasceu e morreu no mesmo turno deixou as respostas dele ao próximo ({len(ab)} perguntas abertas no RETOMAR{', e o SÓ O MESTRE as dá como do jogador' if 'já respondeu' in so else ''})")
        d = nova(); _cli(d, 'turno.py', 'livre', '1', 'anão'); rc, o = _cli(d, 'turno.py', 'fecha', 'só o povo, por extenso', 'parado'); so = retomar()[1]      # sem código nenhum: a linha diz só o `livre`
        if rc or 'no turno do nome: `turno.py livre 1 "anão"` e `cria.py nasce nome=NOME`' not in so: P.append(f"com só uma resposta por extenso, o SÓ O MESTRE não diz como a repetir: «{next((x for x in so.split(chr(10)) if 'já respondeu' in x), so)[:260]}»")
    return ('BN11 OS CÓDIGOS NUM TURNO, O NOME NO OUTRO (os comandos de verdade): o `turno.py fecha` sem personagem vivo devolve as seis perguntas da criação às abertas, na frente, de 1 a 6; o SÓ O MESTRE do RETOMAR diz o que o jogador já respondeu; dois turnos depois, repetidos os códigos, nasce o que ele escolheu',
            'dois turnos fechados entre as respostas e o nome' + (f': ERRADO ({len(P)}): ' + ' · '.join(P[:5]) if P else ''), not P)


# ---------- BN12 a letra do berço e o marco da etapa ----------
@_inteira
def bn12(n):
    P = []; mudou = None
    with _mesa_de_prova() as nova:
        r_ = cria.LETRAS[len(cria.TT.CAMINHOS)]
        chefe_de = lambda E, txt: next((k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and txt.split(' em ')[0].endswith(f"{p['nome']} ({cria._papel_diz(p) if hasattr(cria, '_papel_diz') else p.get('papel')})")), None)
        # (a) o relógio andou depois de as perguntas abrirem: a letra aponta outra família
        d = nova(); E = _abre(d); q = next(x for x in E['turno']['perguntas'] if x.get('cria') == 'berco'); viu = dict(q['opcoes'])
        for dia in range(1, 30):
            E['relogio']['dia'] += 1; bs = cria.bercos(E); mudou = next((i for i, b in enumerate(bs) if E['gente'][b['chefe']]['nome'] not in viu.get(cria.LETRAS[i], '')), None)
            if mudou is not None: break
        if mudou is None: P.append('em 30 dias nenhuma letra de berço mudou de família no mundo de prova: a prova (a) não mediu nada')
        else:
            quieto(estado.grava, E); L = cria.LETRAS[mudou]; rc, o = _cli(d, 'cria.py', 'nasce', f'1a.2{L}.3e.4a.5{r_}', 'nome=Prova'); p = _vivo(d)
            if not rc or p or 'reabre' not in o: P.append(f"a letra {L} mudou de família (o relógio andou {dia} dia) e o nascimento não recusou mandando reabrir ({'nasceu na família de ' + ', '.join(_abre(d)['gente'][k]['nome'] for k in p.get('lacos') or {}) + ', e a pergunta mostrava «' + viu[L][:50] + '»' if p else o[:140]})")
            so = _cli(d, 'turno.py', 'abre')[1].split('## SÓ O MESTRE')[-1]
            if not p and ('ATENÇÃO' not in so or 'reabre' not in so): P.append('a MESA da criação não avisa o Mestre de que a pergunta do berço já não é a de hoje')
            if not p:
                rc, o = _cli(d, 'cria.py', 'reabre'); E2 = _abre(d); q2 = next((x for x in E2['turno']['perguntas'] if x.get('cria') == 'berco'), None); rc2, o2 = _cli(d, 'cria.py', 'nasce', f'1a.2{L}.3e.4a.5{r_}', 'nome=Prova'); p = _vivo(d)
                if rc or not q2 or not p or chefe_de(E2, q2['opcoes'][L].split(' · leva ')[0].split(';')[0]) not in (p.get('lacos') or {}): P.append(f'depois do `cria.py reabre`, a letra {L} não nasceu na família que a pergunta nova mostra: «{(o if rc else o2)[:140]}»')
        # (b) a pergunta de antes da etapa (só seis berços): pedir a letra que ela não mostrava
        d = nova(); E = _abre(d); q = next(x for x in E['turno']['perguntas'] if x.get('cria') == 'berco'); q['opcoes'] = {k: v for k, v in q['opcoes'].items() if k < 'g'}; quieto(estado.grava, E)
        rc, o = _cli(d, 'cria.py', 'nasce', f'1a.2h.3e.4a.5{r_}', 'nome=Prova'); p = _vivo(d)
        if not rc or p or 'reabre' not in o: P.append(f"a pergunta aberta só ia até a letra f, e o berço h {'nasceu' if p else 'não foi recusado mandando reabrir'}: «{o[:140]}»")
        rc, o = _cli(d, 'cria.py', 'nasce', f'1a.2c.3e.4a.5{r_}', 'nome=Prova'); p = _vivo(d)
        if not rc or p or 'reabre' not in o: P.append(f"a pergunta aberta mostra 6 berços e hoje há {len(cria.bercos(E))}: a letra c (que ela mostrava) não foi recusada mandando reabrir: «{o[:140]}»")
        # (c) o save com região e SEM o marco da etapa
        d = nova(); E = _abre(d); E['mundo']['oculto'].pop('entrada/310', None); quieto(estado.grava, E)
        for a in (('cria.py', 'nasce', f'1a.2c.3e.4b.5{r_}', 'nome=Prova'), ('cria.py', 'perguntas'), ('cria.py', 'reabre')):
            rc, o = _cli(d, *a)
            if not rc or 'etapa310.py entrada' not in o or _vivo(d): P.append(f"sem o marco da etapa, `{' '.join(a[:2])}` não recusou mandando à entrada: «{o[:120]}»")
        if not all('etapa310.py entrada' in _cli(d, *a)[1] for a in (('turno.py', 'abre'), ('cria.py', 'ofertas', 'curto'))): P.append('sem o marco da etapa, a MESA da criação (SÓ O MESTRE) ou a oferta não avisam')
        E = _abre(d); q = next(x for x in E['turno']['perguntas'] if x.get('cria') == 'berco'); q['opcoes'] = {k: v for k, v in q['opcoes'].items() if k < 'g'}; quieto(estado.grava, E); so = _cli(d, 'turno.py', 'abre')[1].split('## SÓ O MESTRE')[-1]
        if 'etapa310.py entrada' not in so or 'python3 cria.py reabre' in so: P.append('sem o marco e com a pergunta de antes, o SÓ O MESTRE manda o Mestre ao `cria.py reabre`, que recusa enquanto a etapa não entra')
        d = nova(); _cli(d, 'cria.py', 'nasce', f'1a.2c.3e.4b.5{r_}', 'nome=Prova'); E = _abre(d); E['mundo']['oculto'].pop('entrada/310', None); quieto(estado.grava, E); so = _cli(d, 'turno.py', 'abre')[1].split('SÓ O MESTRE')[-1]
        if not _vivo(d) or 'etapa310.py entrada' not in so: P.append('com o personagem vivo num save sem o marco, o SÓ O MESTRE da MESA não avisa')
        d = nova(); so = _cli(d, 'turno.py', 'abre')[1].split('## SÓ O MESTRE')[-1]; manda = re.findall(r'`([a-z_]+\.py[^`]*)`', next((x for x in so.split('\n') if 'volta com a MESA' in x), ''))
        ruins = [c for c in manda if (lambda r: r[0] or 'não há a pessoa' in r[1] or r[1].startswith(c.split('.py')[0] + '.py —'))(_cli(d, *c.split()))]      # o comando que a MESA da criação manda o Mestre rodar tem de responder sem personagem vivo
        if not manda or ruins: P.append(f'a MESA da criação manda o Mestre a um comando que não responde sem personagem ({ruins or "nenhum comando dito"})')
        rc, o = _cli(d, 'cria.py', 'nasce', f'1a.2c.3e.4b.5{r_}', 'nome=Prova')      # e o caminho bom: o mundo com o marco, a pergunta de hoje
        if rc or not _vivo(d): P.append(f'no mundo com o marco e a pergunta de hoje, não nasceu: «{o[:140]}»')
    return ('BN12 A LETRA DO BERÇO E O MARCO DA ETAPA (os comandos de verdade): a pergunta do berço que já não é a de hoje (o relógio andou; ou é a de antes da etapa, com menos letras) faz o nascimento recusar e mandar ao `cria.py reabre`, e a MESA avisa; '
            'o save sem o marco da etapa recusa `perguntas`, `reabre` e `nasce`, e a MESA e a oferta avisam', (f'a letra {cria.LETRAS[mudou]} mudou de família com o relógio' if mudou is not None else 'nenhuma letra mudou') + (f': ERRADO ({len(P)}): ' + ' · '.join(P[:5]) if P else ''), not P)


# ---------- BN13 os textos: o voto dito, a MESA da criação enxuta, o foco que o berço alcança ----------
@_inteira
def bn13(n):
    import turno, tabelas_magia_mundo as W
    R_ = {}; E = mundo(); bs = cria.bercos(E); ms = [b['molde'] for b in bs]; det = []
    # o voto, o laço e a dívida do berço: o nascimento e a MESA dizem qual é e o que o quebra (ou o que custa)
    votos = set()
    for s in (3, 4, 5, 6):
        F = mundo(s); i = [b['molde'] for b in cria.bercos(F)].index('templo'); out = quieto(cria.nasce, F, 'humano', i, 'fio', 'Prova', None, 'b'); p = F['gente'][estado.eu(F)]; v = p['voto']['qual']; votos.add(v); m = turno.mesa(F)
        regra = {'lâmina': 'arma de corte nem de ponta', 'socorro': 'não recusar cura pedida'}[v]; linha = next((x for x in out.split('\n') if 'VOTO' in x), '')
        R_[f'o voto do Martelo do Altar (mundo {s}: {v}): o nascimento e a MESA dizem qual é, o que proíbe e o que custa quebrá-lo'] = v in linha and regra in linha and 'QUEBRAR' in linha and linha in m
    contra = TB.acha('templo', 'b')['contra']; R_['a oferta do Martelo do Altar diz os votos que o berço pode dar'] = all(a in contra for a, _ in W.VOTO_DE if a != 'pobreza') and votos <= {a for a, _ in W.VOTO_DE if a != 'pobreza'}
    for molde, palavra, campo in (('bruxa', 'DÍVIDA', 'divida'), ('druida', 'LAÇO', 'laco')):
        F = mundo(); out = quieto(cria.nasce, F, 'humano', ms.index(molde), 'fio', 'Prova', None, 'a'); p = F['gente'][estado.eu(F)]; linha = next((x for x in out.split('\n') if palavra in x), '')
        R_[f'o berço {molde}: o nascimento e a MESA dizem {palavra.lower()}'] = bool(linha) and linha in turno.mesa(F) and (str(p.get('divida') or 0) in linha if campo == 'divida' else F['lugares'][p['laco']['ermo']]['nome'] in linha)
    # a MESA da criação, enxuta: tudo o que se escolhe está nela, e ela cabe
    G = mundo(); quieto(cria.perguntas, G); mc = turno.mesa(G); tam = len(mc.encode()); det.append(f'a MESA da criação: {tam} bytes')
    R_['a MESA da criação tem menos de 13 KB'] = tam < 13000      # (a equipe, veio) era 12 KB, antes da sexta pergunta (o veio da única)
    R_['e traz os seis povos, os onze berços com a prata de hoje e as 33 builds pelo nome'] = all(f'  {cria.LETRAS[k]}) {p}:' in mc for k, p in enumerate(cria.POVOS)) and all(G['gente'][b['chefe']]['nome'] in mc for b in bs) and mc.count(' · leva ') >= len(bs) and all(b['nome'] in mc for _, _, b in TODAS)
    quieto(turno.responde, G, f'2{cria.LETRAS[ms.index("rua")]}'); mb = turno.mesa(G); det.append(f'dito o berço: {len(mb.encode())}')
    R_['dito o berço, a MESA traz as três builds DELE por inteiro (e segue abaixo de 13 KB)'] = len(mb.encode()) < 13000 and all(x in mb for b in TB.BUILDS['rua'] for x in cria.build_linhas(G, b, berco=bs[ms.index('rua')])[1:])
    q4 = next(x for x in G['turno']['perguntas'] if x.get('cria') == 'build'); R_['a pergunta da build, dito o berço, separa as três linhas de cada uma'] = all('. Luta: ' in v and '. Classe ' in v for v in q4['opcoes'].values())
    # o foco que o berço dá serve a quem nasce nele (com os atributos do berço; o dado do nascimento ainda pode tirar 5)
    curto = [f"{m} ({b['nome']}): {qual} pede {T.FOCOS[qual]['pede'][0]} {T.FOCOS[qual]['pede'][1]}" for m, _, b in TODAS for tipo, qual, *_ in cria._da_build(m, b)[2] if tipo == 'foco' and R.BERCOS[m][3].get(T.FOCOS[qual]['pede'][0], 50) < T.FOCOS[qual]['pede'][1]]
    R_['o foco que o berço dá não pede mais do que o berço tem' + (f" ({'; '.join(curto)})" if curto else '')] = not curto
    # os textos tortos
    o = cria.ofertas(E); R_['a oferta não promete o que só o Mestre vê, nem o contra que todo berço tem'] = 'SÓ O MESTRE' not in o and 'inimigos que nunca viu' not in o
    F = mundo(); quieto(cria.nasce, F, 'humano', ms.index('guarda'), 'fio', '  Borin   Pé-de-Ferro ', None, 'b'); pid = estado.eu(F); nomes = [it['nome'] for it in F['itens']['itens'].values() if it.get('dono') == pid]
    R_['o nome entra aparado, e o elmo se chama elmo'] = F['gente'][pid]['nome'] == 'Borin Pé-de-Ferro' and all(x.endswith(' de Borin Pé-de-Ferro') for x in nomes) and len(set(nomes)) == len(nomes) and any(x.startswith('Elmo ') for x in nomes)
    G = mundo(); velho = next(p['nome'] for p in G['gente'].values() if p['estado'] == 'vivo'); ev = G['relogio']['eventos']; recusas = []; quieto(cria.perguntas, G); cod = f'1a.2{cria.LETRAS[ms.index("guarda")]}.3a.4b.5r'      # (o jogador de ofício) o nome de um vivo parava o mundo na primeira conta de luta entre os dois
    for ruim in (velho, velho.upper(), 'Grupo', 'Ana: a Boa'):
        try: cria.pedido(G, cod, dict(nome=ruim)); recusas.append(f'passou "{ruim}"')
        except SystemExit as x: recusas += [] if 'Nada nasceu' in str(x) and G['relogio']['eventos'] == ev else [f'"{ruim}": {x}']
    R_['o nome de quem já vive (e o que a ordem da luta não lê) é recusado, sem nada nascer; com um segundo nome, nasce' + (f" ({'; '.join(recusas)})" if recusas else '')] = not recusas and cria.pedido(G, cod, dict(nome=velho + ' da Serra'))[0]['build'] == 'b'
    mf = turno.mesa(F); R_['a linha da build na MESA de quem nasce não tem plural de programa ("ponto(s) livre(s)")'] = 'ponto(s)' not in mf and 'livre(s)' not in mf and ('pontos livres' in mf or 'ponto livre' in mf)
    mau = [k for k, v in R_.items() if not v]
    return ('BN13 OS TEXTOS DO NASCIMENTO: o voto, o laço e a dívida do berço ditos a quem nasce; a MESA da criação enxuta (menos de 13 KB) com tudo o que se escolhe; o foco que o berço alcança; os textos tortos',
            f"{len(R_)} conferidas; {'; '.join(det)}" + (': ERRADO: ' + ' · '.join(mau[:5]) if mau else ''), not mau)


BANCO = dict(bn1=bn1, bn2=bn2, bn3=bn3, bn4=bn4, bn5=bn5, bn6=bn6, bn7=bn7, bn8=bn8, bn9=bn9, bn10=bn10, bn11=bn11, bn12=bn12, bn13=bn13)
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
