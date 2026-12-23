"""provas_luta_cli.py [N] [so=LC1,LC2,LC3,LC4,LC5,LC6,LC7] — O BANCO DA LUTA PELA LINHA DE COMANDO, E DO QUE A LINHA DA ORDEM PROMETE (o conserto da etapa do Dia 310; a regra: projeto/etapa_310/regra_uluta.md,
"A luta em outro processo" e "O que a linha promete").
A luta tocada como o Mestre a toca: UM PROCESSO NOVO A CADA ORDEM (`ato.py luta nova`, `ato.py luta roda`, `ato.py luta larga`), num save de prova (o mundo do gera.py com o personagem nascido
numa build; nunca o save de verdade). Os outros bancos correm a luta inteira dentro de um processo só, e por isso não viam o que só acontece na retomada: a luta que para no meio da rodada
e o próximo a agir não é o personagem, e o fecho que precisa da luta já marcada como acabada. O dado do processo filho é semeado por fora (o motor não muda): a luta se repete.
  LC1  a luta retomada a cada parada (com ordem, sem ordem, com a ordem de uma única) vai até o fim sem erro, e volta ao estado: o PV da mesa é o do save, a luta fecha, o mundo destranca
  LC2  a luta em que uma técnica SOBE DE GRAU fecha, diz a subida, e o comando seguinte anda
  LC3  largar: a luta largada no meio diz o que ficou de fora do estado; a que já tinha ACABADO no arquivo não se joga fora: fecha, e o resultado volta
As três de baixo medem O QUE O JOGADOR LÊ contra o que a luta faz (na cena de prova de cada única, a do provas_unicas_luta; e pela linha de comando, no personagem da build que a tem):
  LC4  o Rebite cobra o −2 e a peça atingida protege menos até o fim da luta; o Vapor nos Olhos, o Couro Cru e a Raiz Amarga pedem a matéria que o texto cobra, e ela sai da carga do save
  LC5  as condições e os limites escritos: o Casaco Vazio, o Salto da Vara, a Pele Emprestada (o ermo do laço, o bicho de cada degrau), o Emplastro, as Duas na Corda, o Convite, o Quebra-Dedo
  LC6  as ORDENS DE AGORA: o feitiço de ataque sai escrito com `sempre` (e o mago segue lançando); a única que não gasta ação vale escrita antes ou depois do golpe, e a que cede o lugar avisa;
       "(armada)" só para a que está armada; a linha diz as penas do uso; nenhuma vírgula dobrada, chave crua ou nome trocado
E a fila das ordens, pela porta do comando (luta.leva):
  LC7  as ordens de um comando valem todas, em qualquer ordem de escrita (as que a parada lista, duas a duas, em cada build; e pela linha de comando, a poção e o golpe, a Arte e a única, o escudo e a
       seta): nenhuma some calada; a de uma vez devolve a que fica, o `sempre` também; a que cede, a MESA diz (o aviso se perdia entre a ordem e o registro)
"""
import contextlib, copy, io, json, os, random, re, shutil, subprocess, sys, tempfile
import tabelas_build as TB
import tabelas_bichos
import agora, cria, estado, habilidade, luta

AQUI = os.path.dirname(os.path.abspath(__file__))
SEMEIA = "import random, runpy, secrets, sys; r = random.Random(int(sys.argv.pop(1))); secrets.randbelow = r.randrange; sys.argv[0] = 'ato.py'; runpy.run_path('ato.py', run_name='__main__')"      # o comando de verdade (a mesma ordem de carga dos módulos), só com o dado semeado
TODAS = [(m, i, b) for m, L in TB.BUILDS.items() for i, b in enumerate(L)]
CENAS = (                   # quem vem do outro lado (e quem vem junto): gente fraca aos pares (a parada no meio da rodada com gente ainda na fila), um igual, bichos, e um aliado sem ordem
    dict(B=[dict(nome='Rui', nivel=3, veste=dict(arma=['adaga', 'Comum'], armadura=['couro', 'Comum'])), dict(nome='Ana', nivel=3, veste=dict(arma=['maça', 'Comum']))]),
    dict(B=[dict(nome='o salteador', nivel=5, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))]),
    dict(B=[dict(bicho='lobo', nome='lobo 1'), dict(bicho='lobo', nome='lobo 2')]),
    dict(A=[dict(nome='Tomé', nivel=3, veste=dict(arma=['maça', 'Comum'], armadura=['couro', 'Comum']))], B=[dict(nome='Rui', nivel=3, veste=dict(arma=['adaga', 'Comum'], armadura=['couro', 'Comum'])), dict(nome='Ana', nivel=3, veste=dict(arma=['maça', 'Comum'])), dict(nome='Zé', nivel=2, veste=dict(arma=['adaga', 'Comum']))]),
)
FRACO = dict(B=[dict(nome='o ladrão', nivel=2, veste=dict(arma=['adaga', 'Comum']))])
_MUNDO = {}


def mundo(s=3):
    """um mundo do gera (o mesmo para todas as provas), copiado: o gera custa caro"""
    if s not in _MUNDO:
        import gera
        with contextlib.redirect_stdout(io.StringIO()): _MUNDO[s] = gera.mundo(s)[0]
    return copy.deepcopy(_MUNDO[s])


@contextlib.contextmanager
def save_de_prova(molde, qual, prepara=None):
    """uma pasta temporária com o mundo do gera e o personagem nascido naquela build (nunca o save de verdade): dá (a pasta, o id dele)"""
    velho = os.environ.get('MOTOR10_MUNDO')
    with tempfile.TemporaryDirectory() as d:
        os.environ['MOTOR10_MUNDO'] = d
        try:
            E = mundo(); i = [b['molde'] for b in cria.bercos(E)].index(molde)
            with contextlib.redirect_stdout(io.StringIO()): cria.nasce(E, 'humano', i, 'fio', 'Prova', None, qual)
            pid = estado.eu(E)
            if prepara: prepara(E, pid)
            estado.grava(E); yield d, pid
        finally:
            if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = velho


def roda(d, semente, *args):
    """um comando do ato.py num processo novo, como o Mestre o dá: devolve (o código de saída, a saída inteira)"""
    r = subprocess.run([sys.executable, '-c', SEMEIA, str(semente), *args], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=d, PYTHONHASHSEED='0'), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def _ruim(rc, out): return rc != 0 or 'Traceback' in out
def _ultima(out): return (([x for x in out.strip().splitlines() if x.strip()] or ['(sem saída)'])[-1])[:200]


def toca(d, pid, cena, semente, r, limite=90, quer=(), ate=None):
    """a luta inteira pela linha de comando, um processo por parada: em cada parada, ora sem ordem (vale a de antes), ora uma ordem das ORDENS DE AGORA (as de `quer` primeiro, e as que ainda
    não deu), ora `atacar`. `ate(S)`: para ali, com a luta aberta (para a prova do largar). Devolve o que se viu: os erros, os comandos, as paradas no meio da rodada, o fim, a última saída"""
    R = dict(erros=[], cmds=0, meio=0, de_outro=0, com_unica=0, fim=None, saida='', feitas=set(), arq=os.path.join(d, 'lutas', 'l.json'))
    cen = dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)] + list(cena.get('A') or ()), B=cena['B']); json.dump(cen, open(os.path.join(d, 'cenario.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    rc, out = roda(d, semente, 'luta', 'nova', os.path.join(d, 'cenario.json'), 'l.json'); R['cmds'] += 1; R['saida'] = out
    if _ruim(rc, out): R['erros'].append(f"luta nova: código {rc}: {_ultima(out)}"); return R
    for n in range(1, limite + 1):
        S = json.load(open(R['arq'], encoding='utf-8'))
        if S['fim']: R['fim'] = S['fim']; return R
        if ate and ate(S): return R
        f = luta.por_nome(S, 'Prova'); ordem = []; t = r.random()
        os_ = [o for o in agora.opcoes(S, f) if o['pode'] and o['ordem']] if f['estado'] == 'pe' else []
        prim = [o for o in os_ if o['k'] in quer and o['k'] not in R['feitas']]
        if prim or os_ and t >= 0.35: o = prim[0] if prim else r.choice([o for o in os_ if o['k'] not in R['feitas']] or os_); ordem = [f"Prova: {o['ordem']}"]; R['feitas'].add(o['k'])
        elif t < 0.15 and f['estado'] == 'pe': ordem = ['Prova: atacar']
        if S.get('fila'): R['meio'] += 1; R['de_outro'] += S['fila'][0] != 'Prova'      # a retomada no meio da rodada; e aquela em que o primeiro a agir não é o personagem
        R['com_unica'] += bool(ordem) and ' fazer ' in ordem[0]
        rc, out = roda(d, semente + n, 'luta', 'roda', 'lutas/l.json', *ordem); R['cmds'] += 1; R['saida'] = out
        if _ruim(rc, out): R['erros'].append(f"comando {n} ({ordem[0] if ordem else 'sem ordem'}; a fila era {S.get('fila')}): código {rc}: {_ultima(out)}"); return R
    S = json.load(open(R['arq'], encoding='utf-8')); R['fim'] = S['fim']
    if not S['fim']: R['erros'].append(f'a luta não acabou em {limite} comandos')
    return R


def fechou(d, pid, R, antes):
    """a luta acabada VOLTOU AO ESTADO? O que o jogador vê (a linha do PV, o MORREU) é o que o save guarda; as feridas novas entraram; a luta está fechada no caderno e o mundo destrancou"""
    P = []; S = json.load(open(R['arq'], encoding='utf-8')); f = luta.por_nome(S, 'Prova'); E = estado.carrega(); p = E['gente'][pid]; out = R['saida']
    if 'A LUTA VOLTOU AO ESTADO' not in out: P.append(f"o último comando não disse que a luta voltou ao estado: {_ultima(out)}")
    l = next((l for l in E['turno']['lutas'] if l['arq'] == os.path.join('lutas', 'l.json')), None)
    if not l or l['fim'] != S['fim']: P.append(f"o caderno do turno não fechou a luta (fim {l and l['fim']!r}; o arquivo diz {S['fim']!r})")
    if estado.luta_aberta(E): P.append('o mundo ficou trancado depois do fim da luta')
    if f['estado'] == 'morto':
        if p['estado'] != 'morto' or 'Prova: MORREU' not in out: P.append('morreu na luta, e o save (ou a mesa) não diz')
    else:
        m = re.search(r'Prova: PV (\d+)', out.split('A LUTA VOLTOU AO ESTADO')[-1])
        if not m or int(m.group(1)) != p['pv']: P.append(f"a mesa diz PV {m and m.group(1)}, e o save guarda {p['pv']}")
        if not max(1, f['pv']) <= p['pv'] <= max(1, f['pv']) + max(0, estado.pv_max(p) - antes['pvmax']): P.append(f"acabou a luta com PV {f['pv']}, e o save guarda {p['pv']}")      # (o nível que sobe no mesmo evento sobe o PV junto, pelo que o máximo cresceu; nunca o PV de antes de volta)
        novas = len(f['feridas']) - f['feridas_antes']
        if len(p['feridas']) - antes['feridas'] != novas: P.append(f"{novas} feridas novas na luta, {len(p['feridas']) - antes['feridas']} no save")
    return P


def _antes(pid): p = estado.carrega()['gente'][pid]; return dict(pv=p['pv'], pvmax=estado.pv_max(p), feridas=len(p['feridas']), hab=copy.deepcopy(p.get('habilidades') or {}))


# ---------- LC1 a luta retomada a cada parada ----------
def lc1(n):
    P = []; r = random.Random(311); q = max(11, n // 4); T_ = dict(lutas=0, cmds=0, meio=0, de_outro=0, com_unica=0, mortes=0); builds = set(); unicas = set()
    ordem = sorted(range(len(TODAS)), key=lambda j: (j % 3, j // 3))      # as onze primeiras: uma build de cada berço
    for j in range(q):
        m, i, b = TODAS[ordem[j % len(TODAS)]]; cena = CENAS[(j + j // len(CENAS)) % len(CENAS)]
        with save_de_prova(m, 'abc'[i]) as (d, pid):
            a = _antes(pid); R = toca(d, pid, cena, 1000 * (j + 1), r); T_['lutas'] += 1; builds.add(b['nome']); unicas |= {k for k in R['feitas'] if k and ':' not in str(k)}
            for k in ('cmds', 'meio', 'de_outro', 'com_unica'): T_[k] += R[k]
            P += [f"{b['nome']} (luta {j + 1}): {x}" for x in R['erros']]
            if not R['erros']: P += [f"{b['nome']} (luta {j + 1}): {x}" for x in fechou(d, pid, R, a)]; T_['mortes'] += luta.por_nome(json.load(open(R['arq'], encoding='utf-8')), 'Prova')['estado'] == 'morto'
    if not T_['de_outro']: P.append('nenhuma retomada no meio da rodada com outro na vez: a prova não provou nada')
    return ('LC1 A LUTA RETOMADA EM OUTRO PROCESSO: tocada pela linha de comando, um processo novo a cada parada (sem ordem, com `atacar`, com a ordem de cada técnica, Arte, feitiço e única das ORDENS DE AGORA), vai até o fim sem erro, e volta ao estado: o PV e as feridas da mesa são os do save, a luta fecha no caderno, o mundo destranca',
            f"{T_['lutas']} lutas de {len(builds)} builds, {T_['cmds']} comandos; {T_['meio']} retomadas no meio da rodada, {T_['de_outro']} delas com outro na vez; {T_['com_unica']} ordens `fazer`; o personagem morreu em {T_['mortes']}" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:6])) if P else ''), not P)


# ---------- LC2 a técnica que sobe de grau ----------
def _quase(E, pid):
    """as técnicas da build a UMA marca do grau: a luta em que ele as usa dá a que falta (a marca da cena), e o fecho tem de dizer a subida"""
    p = E['gente'][pid]
    for k in p['marca']['nascenca']['tec']: p['habilidades'][k]['marcas'] = habilidade.pede_marcas(p, k, habilidade.grau_de(p['habilidades'][k]) + 1) - 1


def lc2(n):
    P = []; r = random.Random(312); casos = [('guarda', 0), ('bruxa', 2), ('forja', 0), ('rua', 0), ('nobre', 0), ('caça', 1), ('mercador', 1), ('templo', 1)][:max(4, min(8, n // 10))]; subiu = 0; cmds = 0; exemplo = ''
    for j, (m, i) in enumerate(casos):
        b = TB.BUILDS[m][i]
        with save_de_prova(m, 'abc'[i], _quase) as (d, pid):
            a = _antes(pid); R = toca(d, pid, FRACO, 5000 * (j + 1), r, quer=tuple(TB.tecs(b))); cmds += R['cmds']
            if R['erros']: P += [f"{b['nome']}: {x}" for x in R['erros']]; continue
            P += [f"{b['nome']}: {x}" for x in fechou(d, pid, R, a)]; E = estado.carrega(); p = E['gente'][pid]
            if p['estado'] != 'vivo': continue
            foi = [k for k in a['hab'] if habilidade.grau_de(p['habilidades'][k]) > habilidade.grau_de(a['hab'][k])]; x = re.search(r'★ .* SOBE: .*', R['saida'])
            if foi and not x: P.append(f"{b['nome']}: {habilidade.nome(foi[0])} subiu de grau no save, e a mesa não disse")
            if x and not foi: P.append(f"{b['nome']}: a mesa disse a subida, e o grau do save não mudou")
            if not foi: continue
            subiu += 1; exemplo = exemplo or x.group(0).strip()
            rc, out = roda(d, 1, 'esperar', '1')             # o comando seguinte anda: a luta não ficou aberta
            if _ruim(rc, out) or 'luta aberta' in out: P.append(f"{b['nome']}: depois da luta em que a técnica subiu, o mundo não anda: {_ultima(out)}")
    if not subiu: P.append('nenhuma técnica subiu de grau: a prova não provou nada')
    return ('LC2 A LUTA EM QUE UMA TÉCNICA SOBE DE GRAU FECHA: o personagem com as técnicas da build a uma marca do grau luta pela linha de comando; o último comando sai sem erro, diz que a luta voltou ao estado e a subida (★ ... SOBE), o grau novo está no save, a luta fecha no caderno, e o comando seguinte (`ato.py esperar 1`) anda',
            f"{len(casos)} lutas, {cmds} comandos; a técnica subiu em {subiu}; \"{exemplo}\"" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:6])) if P else ''), not P)


# ---------- LC3 largar ----------
def lc3(n):
    P = []; r = random.Random(313); meio = fechadas = 0; diz = ''
    for j, (m, i) in enumerate([('guarda', 0), ('forja', 1), ('nobre', 0), ('mercador', 1)]):      # (as quatro sempre: com duas, a luta acabava antes de largar, e a prova não provava nada)
        b = TB.BUILDS[m][i]
        # (a) a luta largada no meio: nada volta ao estado, e a saída diz o que ficou de fora (o PV da luta e o do save, as feridas)
        with save_de_prova(m, 'abc'[i]) as (d, pid):
            a = _antes(pid); R = toca(d, pid, CENAS[1], 7000 * (j + 1), r, ate=lambda S: luta.por_nome(S, 'Prova')['pv'] < a['pv'] and luta.por_nome(S, 'Prova')['estado'] == 'pe')
            if R['erros']: P += [f"{b['nome']}: {x}" for x in R['erros']]
            elif not R['fim']:
                S = json.load(open(R['arq'], encoding='utf-8')); f = luta.por_nome(S, 'Prova'); rc, out = roda(d, 1, 'luta', 'larga', 'lutas/l.json', 'a cena mudou'); E = estado.carrega(); p = E['gente'][pid]; meio += 1
                if _ruim(rc, out) or 'luta largada' not in out: P.append(f"{b['nome']}: largar no meio falhou: {_ultima(out)}")
                elif estado.luta_aberta(E) or p['pv'] != a['pv'] or len(p['feridas']) != a['feridas']: P.append(f"{b['nome']}: a luta largada no meio deixou o mundo trancado ou mexeu no estado")
                elif f"PV {f['pv']} na luta ({a['pv']} no save)" not in out: P.append(f"{b['nome']}: a luta largada no meio não diz o PV que ficou de fora ({f['pv']} na luta, {a['pv']} no save): {_ultima(out)}")
                else: diz = diz or next(x.strip() for x in out.splitlines() if 'na luta (' in x)
        # (b) a luta que ACABOU no arquivo e não voltou ao estado (o comando cortado no meio): largar não joga o resultado fora, fecha
        with save_de_prova(m, 'abc'[i]) as (d, pid), tempfile.TemporaryDirectory() as g:
            a = _antes(pid); guarda = os.path.join(g, 'antes')
            R = toca(d, pid, FRACO, 8000 * (j + 1), r, ate=lambda S: bool(shutil.rmtree(guarda, ignore_errors=True) or shutil.copytree(d, guarda, ignore=shutil.ignore_patterns('lutas'))) and False)      # guarda o save de antes de cada comando (e não para)
            if R['erros'] or not R['fim']: P += [f"{b['nome']}: {x}" for x in R['erros'] or ['a luta fraca não acabou']]; continue
            for arq in os.listdir(guarda): shutil.copy(os.path.join(guarda, arq), os.path.join(d, arq))      # o estado volta ao de antes do último comando; o arquivo da luta fica acabado
            E = estado.carrega()
            if not estado.luta_aberta(E): P.append(f"{b['nome']}: a prova não montou a luta acabada e aberta"); continue
            S = json.load(open(R['arq'], encoding='utf-8')); f = luta.por_nome(S, 'Prova'); rc, out = roda(d, 1, 'luta', 'larga', 'lutas/l.json', 'o comando foi cortado'); R['saida'] = out
            if _ruim(rc, out): P.append(f"{b['nome']}: largar a luta acabada falhou: {_ultima(out)}"); continue
            if 'ACABADO' not in out: P.append(f"{b['nome']}: largar a luta acabada não disse que ela tinha acabado: {_ultima(out)}")
            P += [f"{b['nome']} (a acabada): {x}" for x in fechou(d, pid, R, a)]; fechadas += 1
    if not meio or not fechadas: P.append(f'a prova não provou nada ({meio} largadas no meio, {fechadas} acabadas)')
    return ('LC3 LARGAR: `ato.py luta larga` no meio da luta não devolve nada ao estado e DIZ o que ficou de fora (o PV da luta e o do save); a luta que já tinha acabado no arquivo (o comando cortado antes de gravar) não se joga fora: fecha pelo fecho de sempre, e o PV, as feridas e a morte voltam ao estado',
            f"{meio} largadas no meio (\"{diz}\"); {fechadas} acabadas, fechadas com o resultado" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:6])) if P else ''), not P)


# ---------- LC4 a LC6: o que a linha promete, a luta cumpre ----------
def _cena(k, g=0, s=1, **mais):
    """a luta da cena de prova da única k (a do provas_unicas_luta: o Dono contra o Outro1...), no degrau g, com o dono comandado pelo jogador: (a luta, o dono)"""
    import provas_unicas_luta as PL
    luta.semente(s); return PL.monta(dict(PL.cena(k), **mais), k, g, controla=True, seguro=1)


def _manda(S, *ordens):
    """as ordens como o jogador as escreve (`Dono: ...`): a recusa da luta, ou None"""
    try:
        for o in ordens: luta.ordem(S, f'Dono: {o}')
    except SystemExit as x: return str(x.code) or 'recusada'
    return None


def _rodadas(S, q=1):
    """q rodadas inteiras (ou até o fim da luta)"""
    for _ in range(q):
        if S['fim']: return
        luta.rodada(S)


def _tabela(S): return '\n'.join(agora.linhas(S))
def _da_tabela(S, comeco):
    """a ordem que a tabela das ORDENS DE AGORA escreve (a primeira que começa assim), ou None"""
    m = re.search(r'`(' + re.escape(comeco) + r'[^`]*)`', _tabela(S)); return m and m.group(1)


def _golpes(S, quem='Dono', i=0):
    """os golpes e tiros de `quem` no registro, do índice i em diante: [(em quem, o total, a Defesa, a parte ou None, o dano)]"""
    out = []
    for l in S['log'][i:]:
        m = re.match(rf'\s*{quem} (?:golpeia|atira em) (\S+)(?: \([^)]*\))?: ([\d,]+) contra ([\d,]+), (.*)', l)
        if not m: continue
        x = re.search(r'([a-zçãé]+): (\d+)', m.group(4)); out.append((m.group(1), float(m.group(2).replace(',', '.')), float(m.group(3).replace(',', '.')), x and x.group(1), int(x.group(2)) if x else 0))
    return out


def _par(A, B, marca):
    """o primeiro golpe do Dono em duas lutas da mesma semente (A sem a única, B com ela), se as duas correram IGUAIS até ele, fora as linhas da própria única (quem foi ao chão antes da vez, ou a ordem que
    esperou, rola outro dado: não se compara): (o golpe de A, o de B), ou None"""
    ia, ib = (next((i for i, l in enumerate(Z['log']) if re.match(r'\s*Dono (golpeia|atira em) ', l)), None) for Z in (A, B))
    if ia is None or ib is None or not any(marca in l for l in B['log'][:ib]) or [l for l in B['log'][:ib] if not l.strip().startswith('Dono: ')] != A['log'][:ia]: return None
    return _golpes(A, i=ia)[0], _golpes(B, i=ib)[0]


def _nome_na_tabela(S, k):
    """o nome que a tabela dá à ordem da única (o do uso da luta: "Vapor nos Olhos"), para procurá-lo no registro"""
    pal = (S and luta.por_nome(S, 'Dono')['unicas'][k]['pal'] or [''])[0]; m = re.search(r'`fazer ' + re.escape(pal) + r'[^`]*` ([^:(]+?)(?: \(|:)', _tabela(S)); return m and m.group(1).strip()


def _cli_luta(d, pid, semente, primeiras, B=None, limite=40):
    """a luta pela linha de comando, um processo por comando: as ordens de `primeiras` no primeiro `luta roda`, e depois sem ordem até o fim. Devolve (o código e a saída do primeiro `roda`, as saídas todas, o fim)"""
    cen = dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)], B=B or FRACO['B']); json.dump(cen, open(os.path.join(d, 'cenario.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    rc, out = roda(d, semente, 'luta', 'nova', os.path.join(d, 'cenario.json'), 'l.json'); tudo = [out]; arq = os.path.join(d, 'lutas', 'l.json')
    if _ruim(rc, out): return (rc, out), tudo, None
    prim = roda(d, semente + 1, 'luta', 'roda', 'lutas/l.json', *primeiras); tudo.append(prim[1])
    if _ruim(*prim): return prim, tudo, None
    for n in range(2, limite):
        S = json.load(open(arq, encoding='utf-8'))
        if S['fim']: return prim, tudo, S['fim']
        rc, out = roda(d, semente + n, 'luta', 'roda', 'lutas/l.json'); tudo.append(out)
        if _ruim(rc, out): return prim, tudo, None
    return prim, tudo, json.load(open(arq, encoding='utf-8'))['fim']


def _so_isto(chaves, mais):
    """o prepara de um save de prova: a carga do personagem sem nenhuma das matérias que começam por `chaves`, e com o que `mais` diz"""
    def prepara(E, pid):
        c = E['gente'][pid].setdefault('carga', {})
        for b in [b for b in c if b.partition(':')[0] in chaves]: c.pop(b)
        c.update(mais)
    return prepara


POCOES = ('cura', 'veneno', 'antídoto', 'mana', 'fúria', 'elixir', 'vigor', 'sono')
def lc4(n):
    P = []; m = max(10, min(40, n // 5)); cobrou = abriu = mais = igual = 0
    # (1) O REBITE: a mesma luta, o mesmo dado, com a ordem e sem ela: o total do golpe dele sai 2 abaixo (a linha: "−2 no acerto")
    for s in range(1, m + 1):
        A, _ = _cena('ultima_martelada', 0, s); _manda(A, 'atacar Outro1'); luta.rodada(A)
        B, f = _cena('ultima_martelada', 0, s); r = _manda(B, 'fazer rebite em Outro1'); luta.rodada(B)
        if r: P.append(f'o Rebite: a luta recusa a ordem da tabela: {r}'); break
        par = _par(A, B, 'Dono: '); gb = _golpes(B)             # (a linha do anúncio é dele: `Dono: O REBITE em Outro1`)
        if not par: continue
        ga = [par[0]]
        if round(ga[0][1] - gb[0][1], 2) != 2: P.append(f"o Rebite (semente {s}): o golpe sai com {gb[0][1]:g} e o mesmo golpe sem ele com {ga[0][1]:g}: a linha cobra −2 no acerto, e a luta cobrou {ga[0][1] - gb[0][1]:g}"); break
        cobrou += 1
        # (2) a peça atingida protege menos ATÉ O FIM DA LUTA: dez turnos depois, o mesmo golpe com o mesmo dado tira mais naquela peça do que tiraria sem a emenda aberta; nas outras peças, o mesmo
        if not gb[0][3] or not any('protege' in l and 'a menos até o fim da luta' in l for l in B['log']): continue
        abriu += 1; e = luta.por_nome(B, 'Outro1'); veste = {a: (pc['item'], pc['nome']) for a, pc in e['partes'].items()}; peca = veste[gb[0][3]]      # (a peça é a que cobre a parte atingida: a armadura cobre tronco, braços e pernas; o elmo é outra)
        if B['fim'] or e['estado'] != 'pe' or f['estado'] != 'pe' or mais >= 6: continue
        for x in B['L']: x['turnos_n'] += 10                # (dez turnos de cada um passaram: o que tinha prazo curto venceu)
        for t in range(1, 60):
            X = copy.deepcopy(B); Y = copy.deepcopy(B); luta.por_nome(Y, 'Outro1')['uni'] = []      # (Y: o mesmo homem, sem o que o Rebite pôs nele)
            for Z in (X, Y): luta.semente(t); Z['log'] = []; luta.golpe(Z, luta.por_nome(Z, 'Dono'), luta.por_nome(Z, 'Outro1'), luta.arma_de(Z, luta.por_nome(Z, 'Dono')))
            gx, gy = _golpes(X), _golpes(Y)
            if not gx or not gy or not gx[0][3] or gx[0][3] != gy[0][3]: continue
            if veste.get(gx[0][3]) == peca: mais += gx[0][4] > gy[0][4]; gx[0][4] <= gy[0][4] and P.append(f"o Rebite (semente {s}): dez turnos depois, o golpe na peça da emenda ({peca[1]}, {gx[0][3]}) tira {gx[0][4]}, e sem a emenda {gy[0][4]}: ela não protege menos até o fim da luta")
            else: igual += gx[0][4] == gy[0][4]; gx[0][4] != gy[0][4] and P.append(f"o Rebite (semente {s}): o golpe em OUTRA peça ({gx[0][3]}; a emenda é em {peca[1]}) mudou de {gy[0][4]} para {gx[0][4]}")
    if not P and (cobrou < 3 or not abriu or not mais or not igual): P.append(f'o Rebite: a prova não provou nada ({cobrou} golpes comparados, {abriu} emendas abertas, {mais} golpes depois na peça)')
    # (3) A MATÉRIA: sem ela a luta recusa a ordem e a tabela diz o que falta; com ela a ordem sai (com o nome que a tabela lhe dá) e a matéria desce
    for k, od, que in (('gota_forte', 'fazer vapor em Outro1', 'frasco'), ('avesso', 'fazer couro', 'couro'), ('palmo_a_mais', 'fazer amarga', 'erva')):
        S, f = _cena(k); f['carga'] = {}; f['leva'] = dict(carga={}, prata=0); r = _manda(S, od); t = _tabela(S)
        if not r or 'falta 1' not in r: P.append(f"`{od}` sem {que} na carga: a luta aceita ({r or 'nada recusou'})"); continue
        if 'não agora' not in t or 'falta 1' not in t: P.append(f'`{od}` sem {que} na carga: a tabela não diz o que falta')
        S, f = _cena(k); nm = _nome_na_tabela(S, k); tinha = sum(f['carga'].values()); r = _manda(S, od, 'atacar Outro1'); i = len(S['log']); _rodadas(S, 2); saiu = nm and any(nm.upper() in l for l in S['log'][i:])
        gastou = tinha - sum(f['carga'].values()) + sum((f.get('uni_gasto') or {}).values())
        if r or not saiu: P.append(f"`{od}` com {que} na carga: {'recusada: ' + r if r else f'não saiu no registro com o nome da tabela ({nm})'}")
        elif gastou != 1: P.append(f'`{od}`: gastou {gastou} da carga (a linha cobra 1)')
    # (4) PELA LINHA DE COMANDO, no personagem da build que a tem: sem a matéria o comando recusa e nada rola; com ela, a única sai e a carga DO SAVE desce 1 quando a luta fecha
    cli = 0; r_ = random.Random(314)
    for molde, qual, od, chave, bem, nome in (('botica', 'a', 'fazer vapor em Rui', POCOES, 'cura:0', 'VAPOR NOS OLHOS'), ('caça', 'c', 'fazer couro', ('couro',), 'couro:0', 'COURO CRU')):
        B = [dict(nome='Rui', nivel=2, veste=dict(arma=['adaga', 'Comum']))]
        with save_de_prova(molde, qual, _so_isto(chave, {})) as (d, pid):
            (rc, out), tudo, fim = _cli_luta(d, pid, 9100, [f'Prova: {od}'], B); S = json.load(open(os.path.join(d, 'lutas', 'l.json'), encoding='utf-8'))
            if rc == 0 or 'Traceback' in out or 'falta 1' not in out: P.append(f"{molde} {qual}, `{od}` sem a matéria, pela linha de comando: {'aceita' if rc == 0 else _ultima(out)}")
            elif S['r'] or S['fila']: P.append(f'{molde} {qual}: a ordem recusada andou a luta (rodada {S["r"]})')
        for s in (9200, 9300, 9400):
            with save_de_prova(molde, qual, _so_isto(chave, {bem: 2})) as (d, pid):
                (rc, out), tudo, fim = _cli_luta(d, pid, s + r_.randrange(50), [f'Prova: {od}', 'Prova: atacar Rui'], B); p = estado.carrega()['gente'][pid]; junto = '\n'.join(tudo)
                if _ruim(rc, out) or not fim: P.append(f"{molde} {qual}, `{od}` com a matéria, pela linha de comando: {_ultima(tudo[-1])}"); break
                if nome not in junto: P.append(f'{molde} {qual}: `{od}` não saiu no registro como {nome}'); break
                if p['estado'] != 'vivo': continue           # (morreu: a carga foi com ele; outra semente)
                if p['carga'].get(bem, 0) != 1: P.append(f"{molde} {qual}: a luta fechou e a carga do save tem {p['carga'].get(bem, 0)} de {bem} (tinha 2, a linha cobra 1)")
                cli += 1; break
    if not P and cli < 2: P.append(f'a prova pela linha de comando não provou nada ({cli} de 2 lutas fechadas com o personagem vivo)')
    # (5) e a luta LARGADA no meio depois de a única gastar a matéria: nada volta ao estado (a carga do save segue inteira), e a conta do `luta larga` diz o couro que a luta já tinha gasto
    largou = 0
    for s in (9600, 9700, 9800):
        if P or largou: break
        with save_de_prova('caça', 'c', _so_isto(('couro',), {'couro:0': 2})) as (d, pid):
            json.dump(dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)], B=[dict(nome='Rui', nivel=5, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))]), open(os.path.join(d, 'cenario.json'), 'w', encoding='utf-8'), ensure_ascii=False)
            rc, out = roda(d, s, 'luta', 'nova', os.path.join(d, 'cenario.json'), 'l.json'); rc, out = roda(d, s + 1, 'luta', 'roda', 'lutas/l.json', 'Prova: fazer couro', 'Prova: atacar Rui')
            if _ruim(rc, out): P.append(f'caça c, a luta para largar: {_ultima(out)}'); break
            if json.load(open(os.path.join(d, 'lutas', 'l.json'), encoding='utf-8'))['fim'] or 'COURO CRU' not in out: continue      # (acabou no primeiro comando, ou o couro ainda não saiu: outra semente)
            rc, out = roda(d, s + 2, 'luta', 'larga', 'lutas/l.json', 'a cena mudou'); tem = estado.carrega()['gente'][pid]['carga'].get('couro:0', 0); largou += 1
            if _ruim(rc, out) or '1 de couro:0' not in out: P.append(f'caça c: a luta largada depois do Couro Cru não diz o couro gasto: {_ultima(out)}')
            elif tem != 2: P.append(f'caça c: a luta largada mexeu na carga do save ({tem} de couro; tinha 2)')
    if not P and not largou: P.append('a prova da luta largada depois do Couro Cru não provou nada (nenhuma parou no meio)')
    return ('LC4 O REBITE E A MATÉRIA (o que a linha cobra, a luta cobra): o Rebite sai com −2 no acerto (o mesmo golpe, o mesmo dado, com e sem a ordem) e a peça atingida protege menos até o fim da luta (dez turnos depois, o mesmo golpe tira mais naquela peça, e o mesmo nas outras); o Vapor nos Olhos, o Couro Cru e a Raiz Amarga sem a matéria se recusam (e a tabela diz o que falta), com ela saem e gastam 1; e, pela linha de comando, no Destilador e no Curtidor das builds, a carga do save desce 1 quando a luta fecha (e a luta largada no meio diz a matéria que já tinha gasto, sem mexer no save)',
            f"o Rebite: {cobrou} golpes com −2, {abriu} emendas abertas, {mais} golpes depois na peça (todos tiram mais), {igual} em outra peça (iguais); 3 matérias recusadas e gastas; {cli} lutas pela linha de comando com a carga do save 1 abaixo, {largou} largada no meio com o couro gasto na conta" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:6])) if P else ''), not P)


def _ate_agir(S, quem='Dono', limite=40):
    """anda a luta, um passo de cada vez, até `quem` ter agido nesta rodada (ou o fim)"""
    for _ in range(limite):
        luta.passo(S)
        if S['fim'] or S['r'] >= 1 and quem not in S['fila']: return


def _linha_da(S, k):
    """a linha que a tabela das ORDENS DE AGORA dá à única k do Dono (a da ordem dela), ou ''"""
    pal = luta.por_nome(S, 'Dono')['unicas'][k]['pal'][0]; return next((l for l in agora.linhas(S) if f'`fazer {pal}' in l), '')


def lc5(n):
    P = []; m = max(10, min(40, n // 5))
    def caso(nome, cond, diz=''):
        if not cond: P.append(f'{nome}{": " + str(diz)[:150] if diz else ""}')
    # o CASACO VAZIO sem nada no tronco ("sem nada no tronco, não há o que largar")
    S, f = _cena('casaco_vazio'); caso('o Casaco Vazio com a roupa no tronco: a luta recusa', not _manda(S, 'fazer casaco'))
    S, f = _cena('casaco_vazio'); f['partes'].pop('tronco', None); r = _manda(S, 'fazer casaco'); caso('o Casaco Vazio sem nada no tronco: a luta aceita a ordem', r and 'tronco' in r, r); caso('o Casaco Vazio sem nada no tronco: a tabela não diz', 'não agora: Casaco Vazio' in _tabela(S))
    # o SALTO DA VARA de placa nas pernas ("com armadura pesada nas pernas, não sai do chão")
    S, f = _cena('salto_da_vara'); caso('o Salto da Vara de malha: a luta recusa', not _manda(S, 'fazer salto em Outro1'))
    S, f = _cena('salto_da_vara'); f['partes']['pernas'] = dict(f['partes']['pernas'], material='placa'); r = _manda(S, 'fazer salto em Outro1'); caso('o Salto da Vara de placa nas pernas: a luta aceita a ordem', r and 'placa' in r, r)
    # a PELE EMPRESTADA: o ermo do laço (pelo menos 2 daquele bicho vivos) e o bicho de cada degrau (a corça e o lobo; o javali da Firmada; o urso na Plena)
    for laco, bicho, pode in ((dict(_laco=1, lobo=5, corça=5), 'lobo', True), (dict(_laco=1, lobo=1, corça=5), 'lobo', False), (dict(_laco=1, lobo=0, corça=5), 'corça', True), (dict(_laco=0), 'lobo', False)):
        S, f = _cena('pele_emprestada'); f['uni_laco'] = laco; r = _manda(S, f'fazer pele {bicho}'); caso(f"a Pele Emprestada com o ermo do laço em {laco}: `fazer pele {bicho}` {'se recusa' if pode else 'é aceita'}", bool(r) != pode, r)
    for g, veste in ((0, ('corça', 'lobo')), (1, ('corça', 'lobo', 'javali')), (2, ('corça', 'lobo', 'javali', 'urso'))):
        for bicho in ('corça', 'lobo', 'javali', 'urso'):
            S, f = _cena('pele_emprestada', g); r = _manda(S, f'fazer pele {bicho}'); caso(f"a Pele Emprestada no degrau {g}: `fazer pele {bicho}` {'se recusa' if bicho in veste else 'é aceita'}", bool(r) != (bicho in veste), r)
        S, f = _cena('pele_emprestada', g); l = _linha_da(S, 'pele_emprestada'); od = re.search(r'`(fazer pele[^`]*)`', l); x = re.search(r'serve também: ([^)]*)\)', l); ofer = {(od.group(1).split() + ['', '', ''])[2]} | set(re.findall(r'\w+', x.group(1) if x else '')) if od else set()
        caso(f'a Pele Emprestada no degrau {g}: a tabela oferece {sorted(ofer)}, e ele veste {sorted(veste)}', ofer == set(veste))
        if g == 0: caso('a Pele Emprestada na Recebida: o texto da linha promete o javali e o urso sem dizer de que degrau são', 'Firmada' in l and 'Plena' in l, l[:200])
    # o EMPLASTRO: um por pessoa na luta (o segundo vai em outro)
    S, f = _cena('emplastro_mascado'); x = luta.por_nome(S, 'Seu2'); x['pv'] -= 50; f['pv'] -= 50; r = _manda(S, 'fazer emplastro em Seu2'); _ate_agir(S)
    if r or not any('EMPLASTRO' in l for l in S['log']) or f['estado'] != 'pe' or x['estado'] != 'pe': caso('o Emplastro: a prova não montou o primeiro (recusado, ou alguém caiu)', False, r)
    else:
        r = _manda(copy.deepcopy(S), 'fazer emplastro em Seu2'); caso('o Emplastro duas vezes na mesma pessoa, na mesma luta: a luta aceita', r and 'já levou' in r, r); r = _manda(copy.deepcopy(S), 'fazer emplastro'); caso('o Emplastro em outra pessoa (o segundo da luta): a luta recusa', not r, r)
    # as DUAS NA CORDA: até a Firmada, cada flecha num homem; na Plena, as duas podem ir no mesmo
    S, f = _cena('duas_na_corda'); r = _manda(S, 'fazer duas em Outro1 e Outro1'); caso('as Duas na Corda na Recebida, as duas no mesmo homem: a luta aceita', bool(r), r)
    S, f = _cena('duas_na_corda', 2); r = _manda(S, 'fazer duas em Outro1 e Outro1'); caso('as Duas na Corda na Plena, as duas no mesmo homem: a luta recusa', not r, r)
    S, f = _cena('duas_na_corda'); od = _da_tabela(S, 'fazer duas'); caso('as Duas na Corda na Recebida: a ordem da tabela não diz os dois alvos', od and len(set(re.findall(r'Outro\d', od))) == 2, od)
    for od_ in ('fazer duas em Outro1', od or 'fazer duas em Outro1 e Outro2'):
        S, f = _cena('duas_na_corda'); r = _manda(S, od_); i = len(S['log']); _ate_agir(S); gs = _golpes(S, i=i)[:2]
        if f['estado'] == 'pe' or gs: caso(f'as Duas na Corda na Recebida (`{od_}`): as duas flechas não foram a dois homens ({[g[0] for g in gs]})', not r and len(gs) == 2 and gs[0][0] != gs[1][0], r)
    # o CONVITE: a guarda aberta (o número da tabela) vale até o primeiro golpe de perto que lhe derem, e a linha o diz
    import tabelas_unicas as U; cv = -U.HABS['convite']['numeros']['recebida']['defesa']
    viu = 0; l = _linha_da(_cena('convite')[0], 'convite'); caso('o Convite: a linha não diz até quando a guarda fica aberta ("até o primeiro golpe de perto")', 'na Defesa até o primeiro golpe de perto' in l, l[-160:])
    for s in range(1, m + 1):
        A, _ = _cena('convite', 0, s); _manda(A, 'atacar Outro1'); _rodadas(A, 2); S, f = _cena('convite', 0, s); _manda(S, 'fazer convite', 'atacar Outro1'); _rodadas(S, 2)
        i = next((i for i, x in enumerate(S['log']) if 'O CONVITE' in x), None); ga = _golpes(A, 'Outro1'); gs = _golpes(S, 'Outro1', i or 0)
        if i is None or not ga or len(gs) < 2: continue
        js = [j for j, x in enumerate(S['log']) if j > i and re.match(r'\s*Outro1 golpeia Dono', x)][:2]
        if any(q in x for x in S['log'][i:js[1]] for q in ('chão', 'FERIDA', 'atordoa', 'levanta')): continue      # (ele caiu ou se feriu entre um golpe e outro: a Defesa mudou por outra razão)
        d0 = ga[0][2]; viu += 1
        if gs[0][2] != d0 - cv or gs[1][2] != d0: P.append(f'o Convite (semente {s}): a Defesa dele é {d0:g}; o primeiro golpe de perto depois do Convite rolou contra {gs[0][2]:g} e o segundo contra {gs[1][2]:g} (a linha: −{cv} até o primeiro golpe de perto)'); break
    caso('o Convite: a prova não provou nada', viu >= 3 or P, viu)
    # o QUEBRA-DEDO: o −2 no acerto cai em quem levou o golpe, gente também, e a linha o diz (o texto dava o acerto a menos só ao bicho)
    l = _linha_da(_cena('quebra_dedo')[0], 'quebra_dedo'); antes_do_bicho = l.split('No bicho')[0]; viu = 0
    for s in range(1, m + 1):
        S, f = _cena('quebra_dedo', 0, s); _manda(S, 'fazer dedo em Outro1'); _ate_agir(S)
        if any(re.search(r'Outro1: .*acerto −2', x) for x in S['log']): viu += 1
    caso('o Quebra-Dedo: a mão ferida de GENTE acerta menos (−2), e a linha só o diz do bicho', not viu or 'acert' in antes_do_bicho and '−2 no acerto' in antes_do_bicho, antes_do_bicho[:200]); caso('o Quebra-Dedo: a prova não provou nada', viu >= 2, viu)
    return ('LC5 AS CONDIÇÕES E OS LIMITES ESCRITOS: o Casaco Vazio sem nada no tronco, o Salto da Vara de placa nas pernas e a Pele Emprestada com menos de 2 daquele bicho no ermo do laço se recusam (e com a condição, saem); a Pele veste e a tabela oferece só o bicho do degrau (corça e lobo; o javali da Firmada; o urso na Plena), e a linha o diz; o Emplastro não vai duas vezes na mesma pessoa; as Duas na Corda vão a dois homens até a Firmada (a tabela escreve os dois) e ao mesmo só na Plena; a guarda do Convite fecha no primeiro golpe de perto, como a linha diz; o Quebra-Dedo tira o acerto de gente também, como a linha diz',
            f"{'tudo confere' if not P else 'ERRADO: ' + ' · '.join(dict.fromkeys(P[:7]))}", not P)


def lc6(n):
    P = []; m = max(10, min(30, n // 5)); import tabelas_unicas as U, unica_luta
    def caso(nome, cond, diz=''):
        if not cond: P.append(f'{nome}{": " + str(diz)[:150] if diz else ""}')
    # (1) O CONJURADOR: a ordem de feitiço de ataque QUE A TABELA ESCREVE, dada como está, segue por três rodadas: só feitiço no registro, nem cajado nem avanço (até a Mana acabar ou o alvo cair)
    so = bate = 0
    for s in range(1, m + 1):
        S, f = _cena('ps_trad_mana', 0, s); od = _da_tabela(S, 'lancar seta'); i = len(S['log'])
        if not od: P.append('o conjurador: a tabela não lista `lancar seta`'); break
        r = _manda(S, od)
        if r: P.append(f'o conjurador: a luta recusa a ordem da tabela `{od}`: {r}'); break
        _rodadas(S, 3); dele = []
        for x in S['log'][i:]:
            if 'sem Mana' in x or 'não está mais de pé' in x or 'MORRE' in x and 'Outro1' in x: break
            if x.strip().startswith('Dono '): dele.append(x.strip())
        mal = [x for x in dele if x.startswith(('Dono golpeia', 'Dono avança'))]; so += bool(dele) and not mal; bate += bool(mal)
        if mal and not any('o conjurador' in y for y in P): P.append(f'o conjurador (semente {s}): com a ordem da tabela `{od}`, em três rodadas: "{mal[0][:70]}" (lançou {sum(x.startswith("Dono lança") for x in dele)} vezes)')
    caso('o conjurador: a prova não provou nada', so >= 3 or P, so)
    S, f = _cena('ps_trad_mana'); t = _tabela(S); caso('o conjurador: o cabeçalho diz "sem ordem nova, vale a de antes" sem dizer que o feitiço sem `sempre` sai uma vez só', 'sempre' in t.splitlines()[0], t.splitlines()[0][:200])
    # (2) A ÚNICA QUE NÃO GASTA AÇÃO vale escrita antes ou depois do golpe (as duas no mesmo comando); dada numa parada, fica quando a ordem de golpe vem na seguinte; a que gasta a ação cede, e o registro avisa
    for ordens in (('fazer casaco', 'atacar Outro1'), ('atacar Outro1', 'fazer casaco')):
        S, f = _cena('casaco_vazio', 0, 5); r = _manda(S, *ordens); _ate_agir(S); caso(f'`{ordens[0]}` e depois `{ordens[1]}`, no mesmo comando: o Casaco Vazio não armou', not r and (any('O CASACO VAZIO' in x for x in S['log']) or f['estado'] != 'pe'), r)
    fica = cede = 0
    for s in range(1, 60):
        for k, od, deve in (('gota_forte', 'fazer vapor em Outro1', True), ('quebra_dedo', 'fazer dedo em Outro1', False)):
            S, f = _cena(k, 0, s); nm = _nome_na_tabela(S, k) or '?'; _manda(S, od); luta.passo(S)
            if S['fim'] or f['estado'] != 'pe' or 'Dono' not in S['fila']: continue      # (ele foi o primeiro da rodada: a única já saiu)
            i = len(S['log']); _manda(S, 'atacar Outro1'); _ate_agir(S); novo = S['log'][i:]; saiu = any(nm.upper() in x for x in novo); aviso = any('ficou sem efeito' in x for x in novo)
            if f['estado'] != 'pe' and not saiu and not aviso: continue      # (caiu antes da vez)
            if deve: fica += saiu; caso(f'`{od}` (não gasta ação) dada numa parada e `atacar` na seguinte, antes da vez dele: a única sumiu sem aviso', saiu or aviso)
            else: cede += aviso; caso(f'`{od}` (gasta a ação) dada numa parada e `atacar` na seguinte: a única cedeu o lugar (ou saiu) sem o registro dizer', aviso or saiu)
        if fica >= 2 and cede >= 2 or P: break
    caso('as duas ordens em paradas diferentes: a prova não provou nada', fica >= 2 and cede >= 2 or P, (fica, cede))
    # (3) "(ARMADA)" só para a que está armada: o Casaco Vazio antes da ordem e depois dela; o Vento na Cara fora do ermo
    def quadro(S): return next((x for x in luta.situacao(S).splitlines() if x.strip().startswith('Dono ')), '')
    S, f = _cena('casaco_vazio', 0, 5); q0 = quadro(S); _manda(S, 'atacar Outro1', 'fazer casaco'); _ate_agir(S); q1 = quadro(S)
    caso('o quadro diz "(armada)" do Casaco Vazio na rodada 0, sem ordem nenhuma', '(armada)' not in q0, q0[-60:]); caso('o quadro não diz "(armada)" do Casaco Vazio depois de armado', '(armada)' in q1 or f['estado'] != 'pe' or not any('O CASACO VAZIO (armada)' in x for x in S['log']), q1[-60:])
    x = _tabela(_cena('cancela')[0]); caso('a única armada perdeu o fim do parêntese e o jeito de a desarmar', '(armada, dispara sozinha; `sem cancela` desarma)' in x, x[-160:])      # (o jogador de guerra) saía "Cancela (armada"
    S, f = _cena('vento_na_cara', ermo=None); caso('o Vento na Cara fora do ermo: a tabela diz "não agora" e o quadro diz "(armada)"', 'não agora: Vento na Cara' in _tabela(S) and '(armada)' not in quadro(S), quadro(S)[-60:])
    # (4) A LINHA DIZ AS PENAS DO USO (o acerto, o dano e a Defesa que ele tira do próprio dono); e o −2 da linha do Quebra-Dedo é o −2 do golpe
    for k, tem, nao in (('quebra_dedo', ('−2 no acerto', '75% do dano'), ()), ('duas_na_corda', ('−3 no acerto', '50% do dano'), ()), ('convite', (f"−{-U.HABS['convite']['numeros']['recebida']['defesa']} na Defesa",), ()), ('sangue_nos_olhos', ('85% do dano',), ()), ('ultima_martelada', ('−2 no acerto',), ()), ('salto_da_vara', (), ('% do dano',))):
        l = _linha_da(_cena(k)[0], k); pr = l.rpartition(' · ')[2]; caso(f'a linha de `{k}` não diz o preço inteiro ({", ".join(tem)})', l and all(x in pr for x in tem), pr); caso(f'a linha de `{k}` diz "{"".join(nao)}"', not any(x in pr for x in nao), pr)
    viu = 0
    for s in range(1, m + 1):
        A, _ = _cena('quebra_dedo', 0, s); _manda(A, 'atacar Outro1'); luta.rodada(A); B, _ = _cena('quebra_dedo', 0, s); _manda(B, 'fazer dedo em Outro1'); luta.rodada(B); par = _par(A, B, 'QUEBRA-DEDO')
        if par: viu += 1; caso(f'o Quebra-Dedo (semente {s}): a linha diz −2 no acerto, e o golpe saiu {par[0][1] - par[1][1]:g} abaixo do golpe comum', round(par[0][1] - par[1][1], 2) == 2)
    caso('o −2 do Quebra-Dedo: a prova não provou nada', viu >= 3, viu)
    # (5) O TEXTO: nenhuma vírgula dobrada nem chave crua na tabela de nenhuma única de ordem; `beber` pelo nome; o nome da tabela no registro; "leva menos" sem o "+"; o hífen do Mau-olhado; o preço do Risco de Giz
    for k in sorted(k for k in unica_luta.FEITIO if U.palavras(U.HABS[k]) and unica_luta.FEITIO[k][2] not in ('reage', 'passiva')):
        for g in ((0, 2) if n >= 100 else (0,)):
            S, f = _cena(k, g); tortas = [x.strip() for x in agora.linhas(S)[1:] if re.search(r',\s*,|\(\s*\)|:\s*,|,\s*:|\s[,;]', x) or re.search(r'`[^`]*[a-zçãéíó]:\d[^`]*`', x)]
            if tortas: P.append(f'a tabela de `{k}`: "{tortas[0][:110]}"')
    S, f = _cena('gota_forte'); f['pv'] -= 60; od = _da_tabela(S, 'beber'); caso('a poção: a tabela escreve a ordem com a chave crua da carga', od and ':' not in od, od); caso('a poção: a luta recusa a ordem da tabela', od and not _manda(S, od), od)
    for k, od in (('gota_forte', 'fazer vapor em Outro1'), ('ultima_martelada', 'fazer rebite em Outro1'), ('avesso', 'fazer couro')):
        S, f = _cena(k, 0, 3); nm = _nome_na_tabela(S, k); _manda(S, od, 'atacar Outro1'); _ate_agir(S); caso(f'`{od}`: a tabela a chama de {nm}, e o registro não', f['estado'] != 'pe' or nm and any(f'Dono: {x} {nm.upper()}' in y for y in S['log'] for x in ('O', 'A', 'OS', 'AS')), [y.strip() for y in S['log'] if y.strip().startswith('Dono: ')][:2])
        if k == 'avesso': q = quadro(S); caso('o quadro do Couro Cru diz "leva menos +20%"', 'menos +' not in q and ('leva menos (20%)' in q or 'leva menos' not in q), q[-80:])
    pegou = False
    for s in range(1, 40):
        S, f = _cena('modo_rubro', 0, s); _manda(S, 'lancar mau-olhado em Outro1'); luta.rodada(S); x = [y for y in S['log'] if 'leva o MAU' in y]
        if x: pegou = True; caso('o Mau-olhado no registro sai com o sinal de menos no lugar do hífen', 'MAU-OLHADO' in x[0], x[0].strip()[:60]); break
    caso('o Mau-olhado: a prova não provou nada', pegou)
    S, f = _cena('risco_giz'); i = len(S['log']); r = _manda(S, 'fazer giz brasa', 'atacar Outro1'); _ate_agir(S); livre = any('GIZ' in x for x in S['log'][i:]) and bool(_golpes(S, i=i)); pr = U.HABS['risco_giz']['preco'].partition('na luta')[2]
    caso(f"o Risco de Giz: na luta {'não gasta' if livre else 'gasta'} a ação, e o preço escrito diz \"na luta{pr}\"", f['estado'] != 'pe' or r or livre == ('sem gastar ação' in pr), r)
    # (6) PELA LINHA DE COMANDO, no personagem da build: as duas ordens no mesmo `luta roda`, nas duas ordens de escrita (o Esgueiro da Faca de Beco); e o conjurador (a Voz da Torre) com a ordem que a parada lista
    B = [dict(nome='Rui', nivel=3, veste=dict(arma=['adaga', 'Comum'], armadura=['couro', 'Comum']))]; armou = 0; cli_so = cli_bate = 0
    for j, ordens in enumerate((('fazer casaco', 'atacar Rui'), ('atacar Rui', 'fazer casaco'))):
        with save_de_prova('rua', 'a') as (d, pid):
            (rc, out), tudo, fim = _cli_luta(d, pid, 9500, [f'Prova: {x}' for x in ordens], B, limite=4); junto = '\n'.join(tudo); armou += 'Prova: O CASACO VAZIO' in junto
            caso(f'pela linha de comando, `Prova: {ordens[0]}` e `Prova: {ordens[1]}` no mesmo `luta roda`: o Casaco Vazio não armou', not _ruim(rc, out) and ('Prova: O CASACO VAZIO' in junto or 'Prova' in junto and re.search(r'Prova (MORRE|cai)', junto)), _ultima(out))
    for j in range(3):
        with save_de_prova('torre', 'a') as (d, pid):
            json.dump(dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)], B=[dict(nome='Rui', nivel=5, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))]), open(os.path.join(d, 'cenario.json'), 'w', encoding='utf-8'), ensure_ascii=False)
            rc, out = roda(d, 9600 + 10 * j, 'luta', 'nova', os.path.join(d, 'cenario.json'), 'l.json'); x = re.search(r'`(lancar seta[^`]*)`', out)
            if _ruim(rc, out) or not x: P.append(f'a Voz da Torre, pela linha de comando: a parada não lista `lancar seta`: {_ultima(out)}'); break
            saidas = []
            for q in range(4):
                if json.load(open(os.path.join(d, 'lutas', 'l.json'), encoding='utf-8'))['fim']: break
                rc, out = roda(d, 9601 + 10 * j + q, 'luta', 'roda', 'lutas/l.json', *([f'Prova: {x.group(1)}'] if not q else [])); saidas.append(out)
                if _ruim(rc, out): P.append(f'a Voz da Torre, pela linha de comando, `{x.group(1)}`: {_ultima(out)}'); break
            dele = []
            for y in '\n'.join(saidas).splitlines():
                if 'sem Mana' in y or 'não está mais de pé' in y or 'Rui MORRE' in y or 'Rui cai' in y or 'Rui se rende' in y or 'Rui foge' in y: break
                if y.strip().startswith('Prova ') and not y.strip().startswith('Prova   '): dele.append(y.strip())
            mal = [y for y in dele if y.startswith(('Prova golpeia', 'Prova avança'))]; cli_so += sum(y.startswith('Prova lança') for y in dele) >= 2 and not mal; cli_bate += bool(mal)
            if mal: P.append(f'a Voz da Torre, pela linha de comando, com a ordem da parada `{x.group(1)}`: "{mal[0][:70]}"')
    caso('pela linha de comando: a prova não provou nada', armou == 2 and cli_so >= 1 or P, (armou, cli_so))
    return ('LC6 AS ORDENS DE AGORA: a ordem de feitiço de ataque que a tabela escreve, dada como está, faz o conjurador seguir lançando (três rodadas sem cajado nem avanço), e o cabeçalho diz que sem o `sempre` ela vale uma vez; a única que não gasta ação vale escrita antes ou depois do golpe, e fica quando o golpe vem na parada seguinte; a que gasta a ação cede com aviso no registro; o quadro só diz "(armada)" da que está armada; a linha diz as penas do uso (e o −2 dela é o do golpe; o Salto da Vara não diz "% do dano"); nenhuma vírgula dobrada nem chave crua; `beber` pelo nome; o nome da tabela é o do registro; "leva menos" sem "+"; o hífen do Mau-olhado; o preço do Risco de Giz; e, pela linha de comando, o Esgueiro arma o Casaco Vazio nas duas ordens de escrita e a Voz da Torre segue lançando com a ordem que a parada lista',
            f"o conjurador seguiu lançando em {so} de {so + bate} lutas; a única pendente ficou em {fica} e cedeu com aviso em {cede}; pela linha de comando: o Casaco Vazio armou em {armou} de 2, a Voz da Torre seguiu lançando em {cli_so} de {cli_so + cli_bate}; {'tudo confere' if not P else 'ERRADO: ' + ' · '.join(dict.fromkeys(P[:7]))}", not P)


# ---------- LC7 as ordens de um comando ----------
DURO = [dict(nome='Rui', nivel=5, veste=dict(arma=['maça', 'Comum'], armadura=['malha', 'Comum']))]
JUNTAS = (                  # (a build, as duas ordens de um comando, o que tem de sair no registro, o que não pode sair): a de uma vez com a que fica, a de uma vez com a única que não gasta ação
    ('botica', 'a', ('beber cura', 'atacar Rui'), ('Prova bebe a poção de cura', 'Prova golpeia Rui'), None),
    ('forja', 'c', ('fazer giro do malho', 'fazer rebite em Rui'), ('Prova: O REBITE', 'Prova faz o Giro do Malho'), None),
    ('rua', 'a', ('fazer passo fantasma em Rui', 'fazer casaco'), ('Prova: O CASACO VAZIO', '(o Passo Fantasma)'), None),
    ('torre', 'a', ('lancar escudo', 'lancar seta em Rui sempre'), ('Prova ergue o escudo', 'Prova lança seta em Rui'), 'Prova golpeia'),
    ('torre', 'c', ('fazer passo fantasma em Rui', 'lancar seta em Rui sempre'), ('(o Passo Fantasma)', 'Prova lança seta em Rui'), None),
)
def _aberta(d, pid, semente, B):
    """a luta aberta pela linha de comando num save de prova: (o arquivo dela, a luta lida)"""
    json.dump(dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)], B=B), open(os.path.join(d, 'cenario.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    rc, out = roda(d, semente, 'luta', 'nova', os.path.join(d, 'cenario.json'), 'l.json'); arq = os.path.join(d, 'lutas', 'l.json'); return arq, None if _ruim(rc, out) else json.load(open(arq, encoding='utf-8'))


def lc7(n):
    P = []; pares = avisos = vieram = cedeu = seguiu = bicho = 0; nua = lambda o: {k: v for k, v in (o or {}).items() if k not in ('antes', 'postura')}
    # (1) DUAS A DUAS, todas as ordens que a tabela lista na primeira parada (e o `atacar`), nas builds, nas duas ordens de escrita: escritas no mesmo comando, cada uma está na fila (ou declarada), ou o
    # registro diz que ficou sem efeito. Nenhuma some calada, e a de uma vez nunca espera debaixo da que fica (a Arte debaixo da seta com `sempre` só sairia acabada a Mana)
    for j, (m, i, b) in enumerate(TODAS if n >= 100 else [x for j, x in enumerate(TODAS) if j % 3 == j // 3 % 3 or x[2]['nome'] == 'Lâmina e Faísca']):      # (uma build de cada berço, e a que tem Arte e feitiço)
        with save_de_prova(m, 'abc'[i]) as (d, pid):
            arq, S0 = _aberta(d, pid, 100 + j, DURO)
            if not S0: P.append(f"{b['nome']}: a luta não abriu"); continue
            ods = list(dict.fromkeys(o['ordem'] for o in agora.opcoes(S0, luta.por_nome(S0, 'Prova')) if o['pode'] and o['ordem'] and not o['ordem'].startswith(('sem ', 'com ')))) + ['atacar Rui', 'atacar']
            so = {}
            for o in ods: S = copy.deepcopy(S0); luta.leva(S, [f'Prova: {o}']); f = luta.por_nome(S, 'Prova'); so[o] = (nua(S['ordens'].get('Prova')), (f.get('decl') or {}).get('k'), (S['ordens'].get('Prova') or {}).get('postura'))
            S1 = copy.deepcopy(S0); luta.por_nome(S1, 'Rui')['nome'] = 'o javali'      # (o bicho sozinho leva o artigo no nome, e a caça contrai o que mostra, "no javali": a ordem copiada da mesa, como está, entra)
            for o in re.findall(r'^  `([^`]+)`', tabelas_bichos.contrai('\n'.join(agora.linhas(S1))), re.M):
              for o in dict.fromkeys((o, o.replace(' em o javali', ' no javali'))):      # (entre crases a mesa não contrai mais: entra como ela escreve, "em o javali", e como se fala, "no javali")
                q = agora.recusa(S1, luta.por_nome(S1, 'Prova'), o); bicho += ' no javali' in o
                if q: P.append(f"{b['nome']}: a mesa da caça escreve `{o}`, e a luta a recusa: {q}")
            luta.leva(S1, ['Prova: segurar'])
            if any('ele chega e faz' in l for l in agora.linhas(S1)): P.append(f"{b['nome']}: segurando, a mesa diz da Arte que \"ele chega e faz\", e ele espera o alvo")
            for x in ods:
                for y in ods:
                    if x == y: continue
                    S = copy.deepcopy(S0)
                    try: luta.leva(S, [f'Prova: {x}', f'Prova: {y}'])
                    except SystemExit: continue             # (a segunda não cabe com a primeira: a luta recusa as duas, e diz)
                    pares += 1; f = luta.por_nome(S, 'Prova'); fila = luta._fila(S, f); decl = (f.get('decl') or {}).get('k'); disse = any('ficou sem efeito' in l for l in S['log'])
                    some = [z for z in (x, y) if not (so[z][1] == decl if so[z][1] else so[z][0] in [nua(o) for o in fila] or z == 'atacar' and any(o.get('acao') == 'atacar' for o in fila)) or so[z][2] and so[z][2] not in [o.get('postura') for o in fila]]; avisos += bool(some) and disse
                    if some and not disse: P.append(f"{b['nome']}: `{x}` e `{y}` no mesmo comando: `{some[0]}` some da fila, calada")
                    if disse and not some: P.append(f"{b['nome']}: `{x}` e `{y}` no mesmo comando: a mesa diz que uma ficou sem efeito, e as duas valem")
                    vez = [luta.de_uma_vez(o) for o in fila]
                    if vez != sorted(vez, reverse=True): P.append(f"{b['nome']}: `{x}` e `{y}` no mesmo comando: a de uma vez espera debaixo da que fica")
    # (2) E SAEM: pela linha de comando, um processo por comando, nas duas ordens de escrita
    for molde, qual, ordens, marcas, nunca in JUNTAS:
        for ods in (ordens, ordens[::-1]):
            for s in range(1, 9):                           # (até uma luta em que ele agiu: quem cai antes, ou derruba o outro no primeiro golpe, não prova nada)
                with save_de_prova(molde, qual) as (d, pid):
                    (rc, out), tudo, fim = _cli_luta(d, pid, 9900 + 40 * s, [f'Prova: {x}' for x in ods], DURO, limite=4); junto = '\n'.join(tudo); f = luta.por_nome(json.load(open(os.path.join(d, 'lutas', 'l.json'), encoding='utf-8')), 'Prova')
                if _ruim(rc, out): P.append(f"{molde} {qual}, `{ods[0]}` e `{ods[1]}`: {_ultima(out)}"); break
                falta = [x for x in marcas if x not in junto]
                if falta and f['turnos_n'] < 3: continue
                if falta: P.append(f"{molde} {qual}, pela linha de comando: `{ods[0]}` e `{ods[1]}` no mesmo comando, e em {f['turnos_n']} turnos dele não saiu \"{falta[0]}\"")
                elif nunca and nunca in junto and 'sem Mana' not in junto: P.append(f"{molde} {qual}, pela linha de comando: com `{ods[0]}` e `{ods[1]}`, saiu \"{nunca}\"")
                else: vieram += 1
                break
    # (3) EM PARADAS DIFERENTES, pela linha de comando: a de uma vez devolve o `lancar ... sempre` (o conjurador lança o escudo e segue de seta); a que ainda não tinha saído cede à ordem nova, e a MESA diz
    for s in range(1, 9):
        with save_de_prova('torre', 'a') as (d, pid):
            arq, S = _aberta(d, pid, 9100 + 20 * s, [dict(nome='Rui', nivel=2, veste=dict(arma=['adaga', 'Comum'], armadura=['malha', 'Comum']))]); saidas = []
            for q, od in enumerate(('lancar seta em Rui sempre', 'lancar escudo', None, None)):
                if not S or S['fim'] or luta.por_nome(S, 'Prova')['estado'] != 'pe': break
                rc, out = roda(d, 9101 + 20 * s + q, 'luta', 'roda', 'lutas/l.json', *([f'Prova: {od}'] if od else [])); S = None if _ruim(rc, out) else json.load(open(arq, encoding='utf-8')); saidas.append(out)
                if not S: P.append(f'torre a, a seta e o escudo: {_ultima(out)}')
        depois = '\n'.join(saidas[1:]).partition('Prova ergue o escudo')[2]
        if not depois or 'Prova lança seta' not in depois and not re.search(r'Prova (golpeia|avança)', depois): continue      # (o escudo não saiu, ou a luta acabou nele)
        if re.search(r'Prova (golpeia|avança)', depois) and 'sem Mana' not in depois: P.append('torre a, pela linha de comando: `lancar seta em Rui sempre`, e `lancar escudo` na parada seguinte: depois do escudo ele larga a seta e vai de cajado')
        else: seguiu += 1
        break
    for od, chave, nova in (('fazer rebite em Rui', 'O REBITE', 'fazer tranco em Rui'), ('fazer giro do malho', 'faz o Giro do Malho', 'atacar Rui')):
        for s in range(1, 25):
            with save_de_prova('forja', 'c') as (d, pid):
                arq, S = _aberta(d, pid, 9300 + 10 * s, DURO + [dict(DURO[0], nome='Ana')]); rc, out = roda(d, 9301 + 10 * s, 'luta', 'roda', 'lutas/l.json', f'Prova: {od}'); S = json.load(open(arq, encoding='utf-8')); f = luta.por_nome(S, 'Prova')
                if _ruim(rc, out) or S['fim'] or f['estado'] != 'pe' or (S['ordens'].get('Prova') or {}).get('acao') not in ('unica', 'fazer'): continue      # (saiu já no primeiro comando, ou ele caiu)
                rc, out = roda(d, 9302 + 10 * s, 'luta', 'roda', 'lutas/l.json', f'Prova: {nova}')
            if 'ficou sem efeito' not in out and chave not in out: P.append(f'forja c, pela linha de comando: `{od}` esperava a vez, veio `{nova}` na parada seguinte, e a mesa não diz que ela ficou sem efeito')
            cedeu += 'ficou sem efeito' in out; break
    if not P and (pares < 50 or bicho < 5 or vieram < 2 * len(JUNTAS) or not seguiu or cedeu < 2): P.append(f'a prova não provou nada ({pares} pares, {bicho} ordens no bicho, {vieram} de {2 * len(JUNTAS)} saíram, {seguiu} seguiu, {cedeu} de 2 cederam)')
    return ('LC7 AS ORDENS DE UM COMANDO valem todas, em qualquer ordem de escrita, e entram como a mesa as escreve (também no bicho sozinho, com o artigo contraído, "no javali"): as ordens que a parada lista, duas a duas, ficam as duas na fila (ou o registro diz qual ficou sem efeito); pela linha de comando, a poção e o golpe, a Arte e o Rebite, a Arte e o Casaco Vazio, o escudo e a seta, a Arte e a seta saem as duas; a de uma vez devolve o `lancar ... sempre`; a que ainda esperava cede à ordem da parada seguinte, e a mesa o diz',
            f"{pares} pares de ordens ({avisos} com aviso), {bicho} ordens com o artigo contraído, {vieram} de {2 * len(JUNTAS)} pares saíram pela linha de comando, a seta seguiu depois do escudo em {seguiu}, {cedeu} de 2 cederam com aviso" + (': ERRADO: ' + ' · '.join(dict.fromkeys(P[:6])) if P else ''), not P)


PROVAS = dict(LC1=lc1, LC2=lc2, LC3=lc3, LC4=lc4, LC5=lc5, LC6=lc6, LC7=lc7)
if __name__ == '__main__':
    a = sys.argv[1:]; n = next((int(x) for x in a if x.isdigit()), 60); so = next((x[3:].upper().split(',') for x in a if x.startswith('so=')), None)
    print(f'BANCO DA LUTA PELA LINHA DE COMANDO (LC1 a LC3: a luta retomada em outro processo, a técnica que sobe, o largar; LC4 a LC6: o que a linha da ordem promete, a luta cumpre; LC7: as ordens de um comando valem todas) · N = {n}\n'); ok = 0; feitas = [k for k in PROVAS if not so or k in so]
    for k in feitas:
        nome, diz, passa = PROVAS[k](n); ok += passa; print(f"  {'passa' if passa else 'FALHA'}  {nome}: {diz}")
    print(f'\n{ok} de {len(feitas)} metas passam.'); sys.exit(0 if ok == len(feitas) else 1)
