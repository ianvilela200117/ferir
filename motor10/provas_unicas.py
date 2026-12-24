#!/usr/bin/env python3
# MOTOR 10 — AS PROVAS DAS HABILIDADES ÚNICAS (a etapa 310, a parte 10; o contrato: projeto/etapa_310/DESENHO.md, 10.2)
"""CU1 toda classe tem a sua, e nenhuma a de outra; ninguém a aprende sem a classe · CU2 os dados (o conferidor, e o que ele recusa) · CU3 os limites e os preços (o uso conta, volta na janela
certa, o gravador recusa o que não fecha) · CU4 as portas (os gatilhos da luta acontecem; sem quem faça, a luta é a mesma, dado por dado) · CU5 a ordem (`Nome: fazer PALAVRA`) chega a quem a faz, uma vez, com o alvo e a palavra · CU7 todas as ordens do ofício, CU8 a obra e a escada, CU9 a estação (o módulo delas: provas_unicas_oficio.py) · LU1 toda única acontece na luta · LU2 as faixas da raridade · LU3 o robô as usa e não trava · LU4 o que elas gastam volta ao estado pelo fecho · CL-TEXTO nenhum texto morto: para cada habilidade,
cada número dela é lido por quem a faz. A CL-TEXTO FALHA enquanto faltar código, e diz quais: `python3 provas_unicas.py falta [luta|obra|...]` lista.
  python3 provas_unicas.py [N] [so=CU1,CL-TEXTO]"""
import ast, contextlib, copy, glob, inspect, io, json, os, random, shutil, sys, tempfile
import tabelas_unicas as U
import tabelas_classes as TC
import unica

SEMENTES = 12
CRONICA = [dict(ano=100, texto='Osric de Pedra, matou o dragão da serra', tags=['lenda']), dict(ano=140, texto='Osric de Pedra morre velho', tags=['lenda', 'morte']),
           dict(ano=120, texto='O mestre Ulfo Brasa forja a Fria (Única)', tags=['peça']), dict(ano=130, texto='Linde da Ponte, segurou o vau por três dias', tags=['lenda']),
           dict(ano=170, texto='Linde da Ponte morre no vau', tags=['lenda', 'morte'])]      # (duas lendas mortas e um mestre de peça Única: as Lendárias da crônica)


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


@contextlib.contextmanager
def rascunho():
    d = tempfile.mkdtemp(prefix='m10_uni_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        os.environ.pop('MOTOR10_MUNDO', None)
        if velho is not None: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


@contextlib.contextmanager
def faz_de_conta(fn):
    """todas as únicas feitas por `fn(...)` (o núcleo se prova sem os domínios); ao sair, o registro volta"""
    unica._dominios(); a, b = dict(unica.FEITAS), {k: dict(v) for k, v in unica.PASSIVAS.items()}
    unica.FEITAS.clear(); unica.PASSIVAS.clear()
    if fn: unica.FEITAS.update({(k, w): fn for k in U.HABS for w in ('luta', 'fora')})
    try: yield
    finally: unica.FEITAS.clear(); unica.FEITAS.update(a); unica.PASSIVAS.clear(); unica.PASSIVAS.update(b)


def recusa(f, *a, **k):
    try: quieto(f, *a, **k); return None
    except SystemExit as e: return str(e) or 'recusou'


def _ativas(hs): return [o for o in hs if o['quando'] != 'passiva']


# ---------- CU1 TODA CLASSE TEM A SUA ----------
def cu1(n):
    import tabelas_habilidades as H
    sem = []; dono = {}; repete = {}; total = 0; ruins = []      # (ruins: as de Rara para cima com UMA só: no catálogo que veio, as que já tinham uma ou nenhuma; mostradas, não reprovam)
    for s in range(1, SEMENTES + 1):
        cat = TC.catalogo(s, CRONICA)
        for k in cat:
            total += 1; hs = unica.da_classe(k, dict(relogio=dict(semente=s), mundo=dict(cronica=CRONICA))); at = _ativas(hs)
            if not at: sem.append(f'{k} (semente {s})'); continue
            p = k.split(':'); marca = at[0]['chave']      # a Secreta tem a única do feito torto MAIS o sabor do caminho de quem o fez: a dela é a dupla; a da crônica, a da lenda (o molde) ou a do mestre
            if p[0] == 'S': marca += ' com ' + next((o['chave'] for o in hs if o['chave'].startswith('sabor_')), '?')
            quem = 'L:' + marca if p[0] == 'L' or k == 'legatario' else k      # (o Legatário do núcleo É a Lendária da crônica de um mestre: o molde e quem nasce dele)
            if dono.setdefault(marca, quem) != quem: repete.setdefault(marca, {dono[marca]}).add(quem)
            if k in TC.NUCLEO and TC.nivel(k) >= TC.NIVEL['Rara'] and len(hs) < 2 and k not in ruins: ruins.append(k)
    var = {k: v for k, v in repete.items() if any(x.split(':')[0] in ('C', 'I') for x in v)}; outras = {k: v for k, v in repete.items() if k not in var}
    # ninguém a aprende: não é habilidade que se ensine, o gravador não a põe em ninguém, e quem não tem a classe não a usa
    comum = sorted(set(U.HABS) & set(H.HABILIDADES)); entrou = []
    with rascunho():
        import vila_teste, estado
        E = quieto(vila_teste.cria, semente=7); eu = estado.eu(E); E['gente'][eu].pop('classe', None)
        for k in U.HABS:
            for ef in (['pessoa', eu, 'habilidade', 'aprende', dict(chave=k, grau=0, origem='mestre')], ['pessoa', eu, 'habilidade', 'aprende', k], ['pessoa', eu, 'marca.unicas', 'soma', {k: [E['relogio']['dia'], 1]}]):
                F = copy.deepcopy(E)
                if recusa(estado.aplica, F, 'mestre', [ef], texto='prova') is None: entrou.append(k)
        usou = [k for k in U.HABS if unica.pode(E, eu, k) is None]
    ensina = [x for x in dir(unica) if x.startswith(('aprende', 'ensina', 'da_a'))]
    ok = not (sem or repete or comum or entrou or usou or ensina)
    diz = lambda d: '; '.join(f"{k}: {', '.join(sorted(v)[:4])}{' e mais ' + str(len(v) - 4) if len(v) > 4 else ''}" for k, v in list(d.items())[:4])
    return [(f'CU1 A ÚNICA DE CADA CLASSE: em {SEMENTES} sementes, toda classe do catálogo tem a sua habilidade única, nenhuma repete a de outra, e ninguém a aprende nem a usa sem a classe',
             f"{total} classes, {len(sem)} sem única{': ' + ', '.join(sem[:3]) if sem else ''}; {len(dono)} únicas; repetidas {len(repete)}" + (f" (as variantes que ainda usam a da base, sem o variantes.json: {len(var)}: {diz(var)})" if var else '')
             + (f" ({diz(outras)})" if outras else '') + f"; aprendidas sem a classe {len(set(entrou))}, usadas {len(usou)}, de nome igual a uma comum {len(comum)}; de Rara para cima com uma só: {', '.join(ruins) or 'nenhuma'}", ok)]


# ---------- CU2 OS DADOS ----------
def cu2(n):
    P = U.confere(); base = copy.deepcopy(U.HABS['convite']); reac = next(copy.deepcopy(o) for o in U.HABS.values() if o['quando'] == 'reação')
    def muda(o, f): x = copy.deepcopy(o); f(x); return x
    tortas = {      # o que o conferidor tem de recusar
        'o efeito fora do vocabulário': muda(base, lambda o: o['numeros']['firmada'].update(invencivel=1)), 'o degrau sem número': muda(base, lambda o: o['numeros'].update(plena={})),
        'o degrau que falta': muda(base, lambda o: o['numeros'].pop('plena')), 'o número vazio': muda(base, lambda o: o['numeros']['plena'].update(defesa=None)),
        'o gatilho fora da lista': muda(reac, lambda o: o.update(gatilho_id=['quando_eu_quiser'])), 'a reação sem gatilho': muda(reac, lambda o: o.update(gatilho_id=[])),
        'o limite fora da lista': muda(base, lambda o: [x.update(por='sempre que der') for x in o['numeros'].values()]), 'a que se usa sem preço': muda(base, lambda o: o.update(preco='')),
        'a que se usa sem limite': muda(base, lambda o: (o.update(limite='sem limite'), [(x.pop('usos', None), x.pop('por', None)) for x in o['numeros'].values()])),
        'a que não cresce': muda(base, lambda o: o['numeros'].update({g: dict(o['numeros']['recebida']) for g in U.GRAUS})), 'o domínio fora da lista': muda(base, lambda o: o.update(dominio='culinária')),
        'a chave com acento': muda(base, lambda o: o.update(chave='convição'))}
    passou = [k for k, o in tortas.items() if not U.confere_uma(o)]
    if not U.confere(dict(U.HABS), [('convite', 'comuns.json', 'altas.json')]): passou.append('a chave repetida')
    linhas = []
    for a in sorted(glob.glob(os.path.join(U.PASTA, '*.json'))):      # um arquivo que o JSON aceita calado: a mesma chave duas vezes no mesmo objeto
        def par(ps):
            ks = [k for k, _ in ps]; linhas.extend(f'{os.path.basename(a)}: "{k}" duas vezes' for k in set(ks) if ks.count(k) > 1); return dict(ps)
        json.load(open(a, encoding='utf-8'), object_pairs_hook=par)
    ok = not P and not passou and not linhas
    return [('CU2 OS DADOS: o conferidor passa o catálogo inteiro e recusa o torto (chave repetida, degrau sem número, efeito, gatilho, preço e limite fora da lista fechada)',
             f"{len(U.HABS)} habilidades em {len(U.ARQUIVOS)} arquivos, {len(P) + len(linhas)} problemas{': ' + '; '.join((P + linhas)[:4]) if P or linhas else ''}; {len(tortas) + 1} tortas de propósito, {len(passou)} passaram{': ' + ', '.join(passou) if passou else ''}", ok)]


# ---------- CU3 OS LIMITES E OS PREÇOS ----------
def _rico(E, pid):
    """a pessoa que pode pagar tudo (a bolsa, a Mana, a carga): o que se prova é o limite; o preço que falta se prova à parte"""
    import estado, tabelas_mundo as M
    p = E['gente'][pid]; p['moedas'] = 10 ** 6; p['mana'] = None if p.get('mana') is None else estado.mana_max(p); p['pv'] = estado.pv_max(p); p['atributos'].update({a: 90 for a in p['atributos']})
    p['tradicao'] = p.get('tradicao') or 'arcano'; p['corpo'].update({m: 0 for m in p['corpo']})
    c = p.setdefault('carga', {})
    for m in M.MATERIAS: c[M.materia(m, 0)] = 99
    for m in M.POCOES: c[M.materia(m, 0)] = 99
    for b in ('comida', 'remédio', 'sal', 'água benta'): c[b] = 99
    p.pop('mana', None); return p


def _veste(E, pid, k, g):
    p = E['gente'][pid]; f = TC.gera(E['relogio']['semente'], k, CRONICA)
    p['classe'] = dict(chave=k, nome=f['nome'], rar=f['rar'], desde=1, via='mestre', degrau=g, voto=None, apagada=None, linha=[], P=list(f['P']), ps=list(f['ps']))


SALTO = {'dia': 1, 'pessoa por dia': 1, 'noite': 1, 'semana': 7, 'estacao': 91}      # os dias que passam até a janela seguinte (o que o núcleo tem de achar sozinho)


def cu3(n):
    import vila_teste, estado, tabelas_mundo as M
    casos = 0; ruins = []; voltou = 0; recusou = 0
    def rec(k, g, o_que): ruins.append(f'{k} na {U.GRAUS[g]}: {o_que}')
    with rascunho(), faz_de_conta(lambda *a, **x: 'feito'):
        E0 = quieto(vila_teste.cria, semente=7); eu = estado.eu(E0); E0['relogio'].update(dia=8, bloco=2); E0['mundo'] = dict(E0.get('mundo') or {}, cronica=CRONICA)
        cat = TC.catalogo(7, CRONICA); tem = {}
        for c in cat:
            for o in unica.da_classe(c, E0): tem.setdefault(o['chave'], c)
        pares = [k for k in tem if '+' not in k] + sorted(k for k in tem if '+' in k)[:20]
        for k in pares:
            for g in (0, 1, 2):
                E = copy.deepcopy(E0); _veste(E, eu, tem[k], g); p = _rico(E, eu); o = U.hab(k)
                if o['quando'] == 'passiva': continue
                nn = o['numeros'][U.GRAUS[g]]; ls = unica.limites(nn); casos += 1
                if o['dominio'] == 'luta' and not ls: continue                      # a conta é a da luta (abaixo)
                fora = any(por in ('saida', 'viagem') for por, _ in ls)
                if fora: p.setdefault('marca', {})['caca'] = dict(ermo=next(l for l, z in E['lugares'].items() if z.get('tipo') == 'ermo'), casa=p['lugar'], quer='caça', alvo=None, restam=2, com=[], dia=8, desde=estado.agora(E), fase='procura', lutas=0)
                x = dict(alvo='o1') if any(por in unica.PEDE_ALVO for por, _ in ls) else {}
                if any(por == 'obra' for por, _ in ls): E['itens'].setdefault('obras', {})['o1'] = dict(de=eu)      # (a obra aberta: a marca vive enquanto ela vive)
                q = min([q for por, q in ls if por not in unica.DESCANSO] or [1]) if not any(por in unica.DESCANSO for por, _ in ls) else 1
                if any(q_ == 0 for por, q_ in ls if por not in unica.DESCANSO):
                    if unica.pode(E, eu, k, **x) is None: rec(k, g, 'zero usos, e pôde')
                    continue
                falhou = False
                for i in range(q):
                    m = unica.pode(E, eu, k, **x)
                    if m: rec(k, g, f'o uso {i + 1} de {q} não saiu: {m}'); falhou = True; break
                    ef = unica.gasta(E, eu, k, **x); e = ef and recusa(estado.aplica, E, 'mestre', ef, texto='prova')      # (a que vale sempre e não cobra não tem o que gravar sozinha: entra no evento do ato)
                    if e: rec(k, g, f'o gravador recusou o uso {i + 1}: {e[:120]}'); falhou = True; break
                    _rico(E, eu)
                if falhou or not ls: continue
                if unica.pode(E, eu, k, **x) is None: rec(k, g, f'passou do limite {ls}'); continue
                v = {kk: [vv[0], 1] for kk, vv in unica.conta(E, eu, o, nn, x.get('alvo')).items()}
                if recusa(estado.aplica, copy.deepcopy(E), 'mestre', [['pessoa', eu, 'marca.unicas', 'soma', v]], texto='prova') is None: rec(k, g, 'o gravador deixou passar do limite'); continue
                recusou += 1
                E['itens'].get('obras', {}).pop('o1', None)
                if estado.valida(E): rec(k, g, f'o estado não fecha: {estado.valida(E)[0][:100]}'); continue
                dd = max([SALTO.get(por, q_ if por in unica.DESCANSO else 0) for por, q_ in ls])
                if dd:                                       # a janela seguinte: um dia antes ainda não (se cabe), no dia certo, sim
                    F = copy.deepcopy(E); d0 = F['relogio']['dia']; certo = d0 + dd if any(por in unica.DESCANSO + ('dia', 'pessoa por dia', 'noite') for por, _ in ls) else (((d0 - 1) // dd) + 1) * dd + 1
                    F['relogio']['dia'] = certo - 1
                    if certo - 1 > d0 and unica.pode(F, eu, k, **x) is None: rec(k, g, f'voltou antes da hora (o Dia {certo - 1})'); continue
                    F['relogio']['dia'] = certo; m = unica.pode(F, eu, k, **(dict(alvo='o2') if x and any(por in unica.SO_ALVO for por, _ in ls) else x))      # (outra obra, outra pessoa: a de antes já teve o uso dela)
                    if m: rec(k, g, f'não voltou no Dia {certo}: {m}'); continue
                    voltou += 1
                elif fora:
                    F = copy.deepcopy(E); F['gente'][eu]['marca']['caca']['desde'] += 3; m = unica.pode(F, eu, k, **x)
                    if m: rec(k, g, f'não voltou na saída seguinte: {m}'); continue
                    voltou += 1
                elif x:
                    if unica.pode(E, eu, k, alvo='o2') and not any(por not in unica.PEDE_ALVO for por, _ in ls): rec(k, g, 'o limite de um alvo trancou outro'); continue
                    voltou += 1
        # o preço que falta: sem bolsa, sem Mana, sem PV, sem carga, não se usa; e o que se usa, se paga inteiro
        pobres = 0; pagou = 0
        for k in pares:
            o = U.hab(k)
            if o['quando'] == 'passiva' or o['dominio'] == 'luta': continue
            nn = o['numeros']['recebida']; E = copy.deepcopy(E0); _veste(E, eu, tem[k], 0); p = _rico(E, eu); x = dict(alvo='o1') if any(por in unica.PEDE_ALVO for por, _ in unica.limites(nn)) else {}
            if any(por in ('saida', 'viagem') for por, _ in unica.limites(nn)) or unica.pode(E, eu, k, **x): continue
            m, ef = unica.preco(E, eu, nn, **x)
            tira = [e for e in ef if isinstance(e[-1], (int, float)) and e[1] == eu and e[2] in ('moedas', 'mana', 'pv') or str(e[2]).startswith('carga.')]
            if nn.get('prata') and nn['prata'] < 0 and sum(e[-1] for e in ef if e[2] in ('moedas', 'prata')): rec(k, 0, 'a prata do preço nasceu ou sumiu')
            if tira:
                F = copy.deepcopy(E); q = F['gente'][eu]; q['moedas'] = 0; q['mana'] = 0; q['pv'] = 1; q['carga'] = {}
                if unica.pode(F, eu, k, **x) is None: rec(k, 0, 'usou-se sem ter com que pagar')
                pobres += 1
            pagou += 1
        # a luta: o uso, a rodada, o fôlego, a Mana, a reação, o PV; e o que é do dia volta ao estado
        lutas = 0
        for k in pares:
            o = U.hab(k)
            for g in (0, 1, 2):
                nl = (o['numeros'] if o['dominio'] == 'luta' else o.get('luta_numeros') or {}).get(U.GRAUS[g])
                if not nl or o['quando'] == 'passiva': continue
                f = dict(nome='ele', id=eu, unicas={k: dict(g=g, gat=[], pal=[], q=o['quando'])}, pv=1000, pvmax=1000, fol=99, mana=99, reac=99); S = dict(r=1, L=[f]); lutas += 1
                if nl.get('pv_abaixo_eu'): f['pv'] = max(2, int(f['pvmax'] * nl['pv_abaixo_eu']))
                q = nl.get('usos'); por = nl.get('por') or 'luta'
                if q == 0:
                    if unica.luta_pode(S, f, k) is None: rec(k, g, 'na luta: zero usos, e pôde')
                    continue
                if q is None: continue
                for i in range(q):
                    m = unica.luta_pode(S, f, k)
                    if m: rec(k, g, f'na luta, o uso {i + 1} de {q} não saiu: {m}'); break
                    unica.luta_gasta(S, f, k); f.update(fol=99, mana=99, reac=99); f['pv'] = f['pv'] if nl.get('pv_abaixo_eu') else max(f['pv'], 600)
                    if por != 'rodada' and nl.get('uma_por_rodada'): S['r'] += 1
                else:
                    if unica.luta_pode(S, f, k) is None: rec(k, g, f'na luta, passou de {q} por {por}')
                    S['r'] += 1; m = unica.luta_pode(S, f, k)
                    if por == 'rodada' and m: rec(k, g, f'na luta, não voltou na rodada seguinte: {m}')
                    if por != 'rodada' and m is None: rec(k, g, f'na luta, voltou sozinha na rodada seguinte ({q} por {por})')
                    if o['dominio'] == 'luta' and unica.limites(nl) and not any(por_ in unica.PEDE_ALVO + ('saida', 'viagem') for por_, _ in unica.limites(nl)):
                        E = copy.deepcopy(E0); _veste(E, eu, tem[k], g); ef = unica.da_luta(E, f); e = recusa(estado.aplica, E, 'luta', ef, texto='prova') if ef else 'nada voltou'
                        if e: rec(k, g, f'o uso do {por} não voltou da luta ao estado: {e[:90]}')
                        elif not unica.do_dia(E, eu).get(k): rec(k, g, 'a luta seguinte não sabe do uso de hoje')
    return [('CU3 OS LIMITES E OS PREÇOS: o uso conta; no limite, recusa antes de qualquer dado; volta na janela certa (o dia, a semana, a estação, a saída, o alvo, a rodada, a luta) e não antes; o gravador recusa o que não fecha; sem com que pagar, não se usa',
             f"{casos} casos fora da luta ({voltou} voltaram na hora, {recusou} recusados pelo gravador no limite), {pobres} sem com que pagar, {lutas} na luta; {len(ruins)} errados{': ' + '; '.join(ruins[:5]) if ruins else ''}", not ruins)]


# ---------- CU4 AS PORTAS DA LUTA ----------
GATILHOS_FORA = ('sempre_no_lugar', 'sempre_contra_o_marcado', 'armadilha', 'falhou_o_teste', 'acaso_do_ermo')      # os cinco que não são da luta: o passivo do lugar e o do marcado se leem no número; a armadilha e o teste (unica_gente), o acaso do ermo (unica_oficio)


def _bando(r, i):
    """dois lados de gente com classe (as do catálogo da semente 5, ao acaso), um pouco de tudo: tiro, haste, magia"""
    from pessoas import padrao, veste
    import tabelas as T, tabelas_magia as TM
    FEITICOS_MAGO = [k for k, v in T.FEITICOS.items() if v['de'] in ('arcano', 'todas') and 1 <= v.get('grau', 0) <= 3 and TM.FEITICOS[k]['tipo'] != 'rito']
    cat = TC.catalogo(5); ks = sorted(k for k in cat if 'ps_haste_distancia' not in cat[k]['ps']); out = []      # (fora o Passo Medido: a passiva dele o núcleo já faz, e ela lê quem chegou na rodada pela porta das únicas)
    for lado in 'AB':
        L = []
        for j in range(3):
            fam = r.choice(('espada', 'lança', 'machado', 'martelo', 'adaga', 'arco')); k = r.choice(ks); c = cat[k]; mago = j == 2 and i % 2
            p = padrao(f'{lado}{j}', r.choice((25, 35, 45)), molde='mago', tradicao='arcano', maestria={'arcano': 4, 'maça': 2, 'espada': 2}, feiticos=r.sample(FEITICOS_MAGO, 3)) if mago else padrao(f'{lado}{j}', r.choice((25, 35, 45)), molde='arqueiro' if fam == 'arco' else 'guerreiro')
            p = veste(p, arma=(fam, 1), armadura=(r.choice(('couro', 'malha')), 1), **({'foco': ('cajado', 1)} if mago else {}))
            p['classe'] = dict(chave=k, nome=c['nome'], rar=c['rar'], desde=1, via='gera', degrau=r.randrange(3), voto=None, apagada=None, linha=[], P=list(c['P']), ps=list(c['ps']))
            if fam == 'arco' or mago: p['linha'] = 'trás'
            L.append(p)
        out.append(L)
    return out


def _uma_luta(i, sem_unicas=False):
    import luta
    r = random.Random(f'cu4|{i}'); A, B = quieto(_bando, r, i); velho = unica.ficha
    if sem_unicas: unica.ficha = lambda F, p: None
    try:
        luta.semente(9000 + i); S = luta.nova(A, B, inicio=('colado', 'perto', 'longe')[i % 3]); quieto(luta.corre, S)
    finally: unica.ficha = velho
    return S


def cu4(n):
    import luta
    m = max(30, min(n, 120)); igual = 0; dif = []
    campos = lambda S: (S['fim'], S['r'], S['log'])
    with faz_de_conta(None):
        for i in range(m):
            a, b = campos(_uma_luta(i)), campos(_uma_luta(i, True)); igual += a == b
            if a != b: dif.append(i)
    ouviu = {}
    def espia(S, f, k, nn, quando, **x): ouviu[quando] = ouviu.get(quando, 0) + 1; return None
    with faz_de_conta(espia):
        velha = unica.ficha; todos = [g for g in U.VOC['gatilhos'] if g not in GATILHOS_FORA]
        def cheia(F, p):
            velha(F, p)
            for u in (F.get('unicas') or {}).values(): u['gat'] = list(todos)
        unica.ficha = cheia
        try:
            for i in range(m): _uma_luta(i)
        finally: unica.ficha = velha
    mudos = [g for g in todos if not ouviu.get(g)]; import unica_gente, unica_oficio
    fora = [x for x in (('armadilha', unica_gente, 'armadilha'), ('falhou_o_teste', unica_gente, 'falhou'), ('acaso_do_ermo', unica_oficio, 'acha')) if not hasattr(x[1], x[2])]
    return [(f'CU4 AS PORTAS DA LUTA: sem ninguém que faça as únicas, a luta de gente com classe é a mesma, dado por dado; e cada gatilho da lista acontece na luta (os {len(GATILHOS_FORA)} de fora dela têm a porta deles)',
             f"{igual} de {m} lutas iguais; {len(todos) - len(mudos)} de {len(todos)} gatilhos ouvidos ({', '.join(f'{k} {v}' for k, v in sorted(ouviu.items(), key=lambda x: -x[1]))})" + (f"; MUDOS: {', '.join(mudos)}" if mudos else '') + (f"; diferentes: {dif[:5]}" if dif else ''),
             igual == m and not mudos and not fora)]


# ---------- CU5 A ORDEM ----------
def cu5(n):
    import luta
    from pessoas import padrao, veste
    viu = []; casos = 0; ruins = []; semacao = 0
    def fz(S, f, k, nn, quando, **x):
        if quando != 'ordem': return None
        viu.append((k, (x.get('alvo') or {}).get('nome'), [y['nome'] for y in x.get('alvos') or []], x.get('como'), x.get('casa'))); unica.luta_gasta(S, f, k)
    dono = {}
    for c in TC.catalogo(5):
        for o in unica.da_classe(c, semente=5): dono.setdefault(o['chave'], c)
    with faz_de_conta(fz):
        for k, c in dono.items():
            o = U.hab(k)
            if '+' in k or o['quando'] == 'passiva' or not U.palavras(o) or not (o['dominio'] == 'luta' or o.get('luta_numeros')): continue
            cl = TC.gera(5, c); fixas, solta = U.formas(o)
            def cena():
                luta.semente(3); A = veste(padrao('Eu', 40), arma=('espada', 1)); B = veste(padrao('Rui', 40), arma=('espada', 1)); C = veste(padrao('Ana Lua', 40), arma=('espada', 1)); A['controla'] = True
                A['classe'] = dict(chave=c, nome=cl['nome'], rar=cl['rar'], desde=1, via='gera', degrau=2, voto=None, apagada=None, linha=[], P=list(cl['P']), ps=list(cl['ps']))
                S = quieto(luta.nova, [A], [B, C], inicio='colado'); f = next(x for x in S['L'] if x['nome'] == 'Eu'); f.update(controla=True, fol=30, mana=40)
                for x in S['L']: x.update(pvmax=20000, pv=4000)      # (a carne que aguenta a rodada, e abaixo de um quarto do PV: há as que só valem aí)
                return S, f
            for como in [None] + list(fixas[:1]) + (['coisa'] if solta else []):
                casos += 1; S, f = cena(); w = U.palavras(o)[0]; txt = f"Eu: fazer {w}{' ' + como if como else ''} em ana lua"; nl = unica.luta_n(f, k); viu.clear()
                luta.ordem(S, 'Eu: atacar Rui'); m = recusa(luta.ordem, S, txt)
                if m: ruins.append(f'{k}: `{txt}` recusada: {m[:90]}'); continue
                quieto(luta.rodada, S); meus = [v for v in viu if v[0] == k]
                if meus != [(k, 'Ana Lua', ['Ana Lua'], como, None)]: ruins.append(f'{k}: `{txt}` chegou assim: {meus}'); continue
                if not nl.get('acao'):                      # sem ação: o golpe da ordem de antes sai no mesmo turno
                    semacao += 1
                    if f['estado'] == 'pe' and not any('Eu ' in l and 'Rui' in l for l in S['log']): ruins.append(f'{k}: não gasta ação, e o golpe não saiu')
                if (S['ordens'].get('Eu') or {}).get('acao') != 'atacar': ruins.append(f'{k}: a ordem de antes não voltou: {S["ordens"].get("Eu")}')
            S, f = cena()                                   # o que não se lê, não se aceita, e nada muda
            for torta in (f'Eu: fazer {w} em ninguém', f'Eu: fazer {w} casa muitas') + ((f'Eu: fazer {w} xyz em Rui',) if not solta else ()):
                if recusa(luta.ordem, S, torta) is None: ruins.append(f'{k}: passou `{torta}`')
    return [('CU5 A ORDEM: `Nome: fazer PALAVRA [como] [em ALVO | casa N]` chega uma vez a quem a faz, com o alvo e a palavra; a que não gasta ação deixa sair o golpe da ordem de antes; a ordem torta se recusa',
             f"{casos} ordens ({semacao} sem gastar ação); {len(ruins)} erradas{': ' + '; '.join(ruins[:99]) if ruins else ''}", not ruins)]


# ---------- LU1 A LU4 AS ÚNICAS NA LUTA (o banco da medida é o provas_unicas_luta.py: `mede` faz a tabela inteira) ----------
def lu1(n): import provas_unicas_luta as PL; return PL.lu1(n)
def lu2(n): import provas_unicas_luta as PL; return PL.lu2(n)
def lu3(n): import provas_unicas_luta as PL; return PL.lu3(n)
def lu4(n): import provas_unicas_luta as PL; return PL.lu4(n)


# ---------- CL-TEXTO NENHUM TEXTO MORTO ----------
# Os números que o NÚCLEO lê por todos (quem registra a função e passa pelo pode/gasta, luta_pode/luta_gasta os tem feitos): o limite, o descanso, o preço
DO_NUCLEO = {'fora': set(unica.PAGOS) | {'usos', 'por', 'a_cada_dias', 'descanso_dias'}, 'luta': {'usos', 'por', 'uma_por_rodada', 'pv_abaixo', 'pv_abaixo_eu', 'folego_custa', 'mana_custa', 'reacao', 'pv', 'cansaco', 'divida', 'acao'}}
MODULOS = ('unica', 'unica_luta', 'unica_oficio', 'unica_gente')


def _le_modulos():
    """{nome da função: (as strings do corpo dela, os nomes que ela chama)} dos módulos das únicas"""
    out = {}
    for m in MODULOS:
        src = inspect.getsource(__import__(m))
        for nd in ast.walk(ast.parse(src)):
            if isinstance(nd, (ast.FunctionDef, ast.Lambda)):
                corpo = list(ast.walk(nd)); s = {x.value for x in corpo if isinstance(x, ast.Constant) and isinstance(x.value, str)} | {x.arg for x in corpo if isinstance(x, ast.keyword) and x.arg}
                ch = {x.func.id if isinstance(x.func, ast.Name) else x.func.attr for x in corpo if isinstance(x, ast.Call) and isinstance(x.func, (ast.Name, ast.Attribute))}
                nome = nd.name if isinstance(nd, ast.FunctionDef) else f'<lambda {m}:{nd.lineno}>'
                a, b = out.get(nome, (set(), set())); out[nome] = (a | s, b | ch)
    return out


NUCLEO_FN = {n for n, x in vars(unica).items() if inspect.isfunction(x)}      # as funções do núcleo não contam como leitura: elas mexem em todo número (o texto, o conferidor), e o que leem por todos está no DO_NUCLEO


def _lidos(fn, mod, visto=None):
    """as strings que a função (e as que ela chama nos módulos das únicas) lê"""
    nome = fn if isinstance(fn, str) else fn.__name__ if fn.__name__ != '<lambda>' else f'<lambda {fn.__module__}:{fn.__code__.co_firstlineno}>'
    visto = visto if visto is not None else set()
    if nome in visto or nome not in mod: return set()
    visto.add(nome); s, ch = mod[nome]; out = set(s)
    for c in ch - NUCLEO_FN: out |= _lidos(c, mod, visto)
    return out


def falta():
    """[(domínio, chave, nome, o que falta)]: a habilidade sem função, o uso na luta sem função, o número que ninguém lê, a passiva sem gancho, o remate do trio e a liga sem função"""
    unica._dominios(); mod = _le_modulos(); out = []; ps = {}
    for g, d in unica.PASSIVAS.items():
        for k, fn in d.items(): ps.setdefault(k, []).append(fn)
    import unica_luta
    def confere(k, o, q, onde, fns, dom, nucleo):
        if onde == 'luta' and fns: a, b = unica_luta.le_por_todas(k); fns = fns + a + ([unica.FEITAS[(k, 'fora')]] if (k, 'fora') in unica.FEITAS and q == 'numeros' else []); nucleo = nucleo | b      # (o que o corredor da luta lê por ela; a de magia que tem as duas funções)
        if not fns: out.append((dom, k, o['nome'], 'sem código' if onde != 'luta' or q == 'numeros' else 'o uso na luta sem código')); return
        lidos = set().union(*(_lidos(fn, mod) for fn in fns)) | nucleo
        ks = {x for g in (o.get(q) or {}).values() for x, v in list(g.items()) + [y for e in (g.get('opcoes') or {}).values() for y in e.items()] if v not in (0, None, False, [], {}, '')}
        mortos = sorted(ks - lidos)
        if mortos: out.append((dom, k, o['nome'], f"número que ninguém lê{' (na luta)' if q == 'luta_numeros' else ''}: {', '.join(mortos)}"))
    for k, o in U.HABS.items():
        onde = unica.onde_principal(k); fn = unica.feita(k)
        if o['quando'] == 'passiva':
            nl = TC.PASSIVA_LUTA.get(k); fs = ps.get(k, []) + ([fn] if fn else [])
            if nl: confere(k, o, 'numeros', onde, fs or [len], o['dominio'], set(nl) | {'familia', 'conta', 'por', 'usos', 'longe', 'reacao'})      # a passiva que é número na luta: o classe.ficha a lê
            else: confere(k, o, 'numeros', onde, fs, o['dominio'], {'usos', 'por'} if fs else set())
        else: confere(k, o, 'numeros', onde, [fn] + ps.get(k, []) if fn else [], o['dominio'], DO_NUCLEO[onde])      # (e a parte dela que vale sempre, por gancho)
        if o.get('luta_numeros') and o['dominio'] != 'luta' and k not in TC.PASSIVA_LUTA:
            fl = unica.feita(k, 'luta'); confere(k, o, 'luta_numeros', 'luta', [fl] if fl else [], 'luta', DO_NUCLEO['luta'])
    for c, r in U.REMATES.items():
        for tipo in r:
            if not isinstance(r[tipo], dict): continue
            if not (unica.FEITAS.get((f'remate:{c}', 'luta' if tipo == 'luta' else 'fora'))): out.append(('luta' if tipo == 'luta' else 'fora', f'remate:{c}', f'o remate de {c}', f'o remate do trio sem código ({tipo})'))
    for k in U.LIGAS:
        if not any(unica.FEITAS.get((f'liga:{k}', w)) for w in ('luta', 'fora')): out.append(('ligas', f'liga:{k}', k, 'a liga sem código'))
    return out


def cl_texto(n):
    F = falta(); por = {}
    for d, k, nm, q in F: por.setdefault(d, []).append((k, q))
    tudo = len(U.HABS) + sum(1 for o in U.HABS.values() if o.get('luta_numeros') and o['dominio'] != 'luta') + len(U.LIGAS) + sum(isinstance(v, dict) for r in U.REMATES.values() for v in r.values())
    return [('CL-TEXTO NENHUM TEXTO MORTO: cada habilidade (e o uso dela na luta, o remate do trio, a liga) tem código, e cada número do catálogo é lido por quem a faz',
             f"{tudo - len({(d, k) for d, k, _, _ in F})} de {tudo} feitas; faltam {len(F)}" + (': ' + ' · '.join(f"{d} {len(v)} ({', '.join(k for k, _ in v[:4])}{'...' if len(v) > 4 else ''})" for d, v in sorted(por.items(), key=lambda x: -len(x[1]))) + ' (a lista: `provas_unicas.py falta`)' if F else ''), not F)]


# ---------- CU7 A CU9 AS ÚNICAS DO OFÍCIO (o módulo delas: provas_unicas_oficio.py) ----------
def _oficio(k): return lambda n: getattr(__import__('provas_unicas_oficio'), k)(n)


# ==================== AS ÚNICAS ENTRE A GENTE (unica_gente.py): CU10 as ordens, CU11 a estação da prata, CU12 a dívida ====================
_GENTE = {}
DOM_GENTE = ('cura', 'fala', 'preço', 'manha', 'estudo', 'magia')


def _mundo_gente(s=1):
    """o mundo gerado e o personagem nele, uma vez por prova; cada caso leva a sua cópia"""
    import gera, cria
    if s not in _GENTE: E, _ = quieto(gera.mundo, s); quieto(cria.nasce, E, 'humano', 0, 'fio', 'Tino da Prova'); _GENTE[s] = E
    E = copy.deepcopy(_GENTE[s]); E['mundo']['cronica'] = CRONICA_GENTE; return E


CRONICA_GENTE = CRONICA + [dict(ano=120, texto='Nara Branca, venceu a peste de Belogar', tags=['lenda', 'peste']), dict(ano=141, texto='Nara Branca morre velha', tags=['lenda', 'morte'])]


def _dono_gente(E, k):
    """uma classe do catálogo deste mundo que tenha a única `k`"""
    s = E['relogio']['semente']
    if ('dono', s) not in _GENTE:
        d = _GENTE[('dono', s)] = {}
        for c in TC.catalogo(s, CRONICA_GENTE):
            for o in unica.da_classe(c, E): d.setdefault(o['chave'].split('+')[0], c)
    return _GENTE[('dono', s)].get(k)


class _Cena:
    """o caso: E (a cópia), eu (com a única no degrau g, e com que pagar), q (alguém do lugar), q2 (outro)"""
    def __init__(c, k, g, onde='vila', s=1):
        import estado
        c.E = E = _mundo_gente(s); c.eu = eu = estado.eu(E); c.k = k; c.g = g; c.estado = estado; o = U.HABS[k]['classe']
        ch = _dono_gente(E, k) or (o.replace('S:*', 'S:peste_vivida').replace(':*', ':forja') if o.startswith('S') else o.replace('*', 'marca')); f = TC.gera(E['relogio']['semente'], ch, CRONICA_GENTE)      # (a Secreta não está no catálogo: a chave dela é a do dado)
        E['gente'][eu]['classe'] = dict(chave=ch, nome=f['nome'], rar=f['rar'], desde=1, via='mestre', degrau=g, voto=None, apagada=None, linha=[], P=list(f['P']), ps=list(f['ps']))
        assert unica.tem(E['gente'][eu], k, E), f'{ch} não tem {k}'
        if onde == 'masmorra': c._desce()
        elif onde in ('estrada', 'só'): import viagem; c._gente(); _rico(E, eu); quieto(viagem.ir, E, eu, next(iter(x for x in ('poco_bravo',) if x in E['lugares']), None) or c._destino(), [c.q] if onde == 'estrada' else []); E['gente'][eu]['marca']['viagem'].update(fase='anda', encontro=None)
        else: c._gente()
        _rico(E, eu); E['gente'][eu]['maestria']['cura'] = 8; E['gente'][eu]['moedas'] = 5000; c.nasceu = 0; c.antes = json.dumps(E['gente'], sort_keys=True, default=str)
        for f in ('seta', 'prender'):
            if f not in (c.p.get('feiticos') or []): c.poe(['pessoa', eu, 'feitico', 'aprende', f])

    p = property(lambda c: c.E['gente'][c.eu])              # (o gravador troca a pessoa a cada evento: nunca se guarda a de antes)
    d = property(lambda c: c.E['gente'][c.eu]['marca']['masmorra'])

    def _destino(c):
        import regiao; return next(o for _, o in regiao.estradas(c.E, c.E['gente'][c.eu]['lugar'], abertas=True))

    def _gente(c):
        g = c.E['gente']; L = [q for q, x in g.items() if q != c.eu and x['estado'] == 'vivo' and x['lugar'] == g[c.eu]['lugar'] and (x.get('idade') or 30) > 16]; c.q, c.q2 = L[0], L[1]; c.todos = L

    def _desce(c):
        import masmorra, contrato
        E = c.E; g = E['gente']; c.mid, v = next((i, v) for i, l in E['lugares'].items() if l.get('tipo') == 'masmorra' and len(l.get('portas') or {}) >= 2 for v in l['vizinhos'] if any(x['lugar'] == v and x['estado'] == 'vivo' for x in g.values()))
        c.poe(['pessoa', c.eu, 'lugar', 'poe', v]); c._gente(); _rico(E, c.eu); velho = contrato.confere; contrato.confere = lambda *a, **k: None
        try: quieto(masmorra.descer, E, c.eu, c.mid, [c.q])
        finally: contrato.confere = velho
        c.luz(); c.sala = masmorra._viz(E, c.d['sala'])[0]; c.salas = masmorra._viz(E, c.d['sala'])

    def poe(c, *ef, tipo='mestre'):
        c.nasceu = getattr(c, 'nasceu', 0) + sum(e[4] for e in ef if e[2:4] == ['moedas', 'soma'])
        c.estado.aplica(c.E, tipo, [list(e) for e in ef], onde=c.E['gente'][c.eu]['lugar'], quem=[c.eu], texto='(a prova)')

    def fere(c, q=None, parte='braços', grave=False, pv=0): c.poe(['ferida', q or c.q, 'abre', parte, grave], *([['pessoa', q or c.q, 'pv', 'soma', -pv]] if pv else []))

    def luz(c): c.d['luz'] = dict(tipo='tocha', quem=c.eu)

    def tranca(c, est='trancada'):
        import masmorra
        ps = c.E['lugares'][c.mid]['portas']; k = masmorra._pk(c.d['sala'], c.sala); ps[k] = dict(ps.get(k) or dict(material='madeira'), estado=est, cat=1, tranca=1); return c.sala

    def armadilha(c, tipo, **k): c.E['lugares'][c.d['sala']]['armadilhas'] = [dict(tipo=tipo, cat=1, onde='chão', **k)]

    def peca(c, tipo='arma', cat=1, dono=None, **k):
        """uma peça nova dele, solta (sem uso)"""
        I = c.E['itens']['itens']; b = copy.deepcopy(next(x for x in I.values() if x['tipo'] == tipo)); i = f'i9{len(I):03d}'
        b = {a: v for a, v in b.items() if a not in ('uso', 'maldita', 'sob_medida', 'onde')}; b.update(id=i, dono=dono or c.eu, cat=cat, feito_por=c.eu, dur=[20, 20], historia=['Dia 1: forjada'], efeitos=[], encantos=[]); b.update(k); I[i] = b; return i

    def usa_arma(c): return next(i for i, x in c.E['itens']['itens'].items() if x.get('dono') == c.eu and x['tipo'] == 'arma' and x.get('uso'))

    def manda(c, script, *linha, quem=None):
        """a ordem como o jogador a escreve, sem o disco: o main do script passa por aqui primeiro"""
        import unica_gente
        a, b = c.estado.carrega, c.estado.grava; c.estado.carrega = lambda *x, **k: c.E; c.estado.grava = lambda *x, **k: None; o = io.StringIO(); l = [y for x in linha for y in (x if isinstance(x, list) else x.split(' '))]
        try:
            with contextlib.redirect_stdout(o): ok = unica_gente.comando(script, l + ([f'quem={quem}'] if quem else []))
        finally: c.estado.carrega, c.estado.grava = a, b
        if not ok: raise AssertionError(f"ninguém pegou `{script}.py {' '.join(l)}`")
        return o.getvalue().strip()

    def vira(c, dias=1):
        import unica_gente
        for _ in range(dias): c.E['relogio']['dia'] += 1; quieto(unica_gente.virada, c.E)

    def carga(c, bem, n): c.p.setdefault('carga', {})[bem] = n


def _cenas_gente():
    """{única: (onde, o que se arruma antes, as ordens)}: cada uma pela ordem que está no dado dela. A ordem é texto, ou uma função da cena"""
    doente = lambda *qs: lambda c: c.poe(*[x for q in qs for x in (['pessoa', getattr(c, q), 'marca.u_doente', 'poe', dict(desde=1, dano=4)], ['pessoa', getattr(c, q), 'pv', 'soma', -4])])
    fere = lambda **k: lambda c: c.fere(**k); nada = lambda c: None
    trata = lambda w, **k: ('vila', fere(**k), lambda c: c.manda('magia_mundo', f'tratar {c.q} {w}'))
    def junto(q):                                           # dá prata a quem tem de pagar
        return lambda c: c.poe(['pessoa', c.q, 'moedas', 'soma', q])
    def veste_de(c, q): return next((x for x in c.E['itens']['itens'].values() if x.get('dono') == q and x['tipo'] == 'armadura' and x.get('uso') and x['cat'] < 2), None)
    def fregues(c):                                         # (o conserto da prata) o freguês da Medida é quem VAI vestir a peça: o primeiro da vila que veste armadura abaixo da Rara, com a prata para pagá-la (a peça sai por até um terço da bolsa dele)
        c.q = next(q for q in c.todos if veste_de(c, q)); c.poe(['pessoa', c.q, 'moedas', 'soma', 4000])
    def medida(c): v = veste_de(c, c.q); return c.manda('mercado', f"medida {c.peca('armadura', cat=2, material=v.get('material'), cobre=['cabeça', 'tronco', 'braços', 'pernas'], nome='armadura de prova')} para={c.q}")
    def abate(c): import unica_gente; ef = unica_gente.abateu(c.E, c.eu, 'javali', 1, 2, c.estado.onde(c.E, c.eu), [c.eu, c.q]); ef and c.poe(*ef)
    def mato(c): r = c.manda('mercado', f'palavra javali com={c.q}'); abate(c); c.poe(['pessoa', c.q, 'moedas', 'soma', 90]); return r + c.manda('mercado', 'palavra entrega')
    def quente(c): import mercado; return c.manda('mercado', f'quente {c.peca()}')
    def rei(c): import caixa; quieto(unica.usa, c.E, c.eu, 'encomenda_rei'); return str(quieto(caixa.responde, c.E, list(c.E['mundo']['caixa'])[-1], 'a'))
    def brecha(c):
        import caixa
        caixa.nova(c.E, c.q, '10 de prata', c.E['relogio']['dia'] + 5, dict(a='dá', b='nega'), dict(a=[['pessoa', c.eu, 'moedas', 'soma', -10], ['pessoa', c.q, 'moedas', 'soma', 10]], b=[['pessoa', c.q, 'memoria', 'junta', dict(dia=1, de=c.eu, o_que='negou', peso=-2)]]), 'b')
        return c.manda('caixa', f"brecha {list(c.E['mundo']['caixa'])[-1]} b")
    def casaco(c): import unica_gente; r = unica_gente._falha(c.E, c.eu, [['pessoa', c.q, 'pv', 'soma', -1]], 'viram ele', [c.q]); return r + c.manda('manha', 'casaco larga=prata')
    def clique(c):
        import masmorra, unica_gente
        for s in range(8):                                  # até o dado passar (é a armadilha que já disparou)
            E2 = copy.deepcopy(c.E); E2['relogio']['semente'] = f"{E2['relogio']['semente']}{s}"; L = []; quieto(masmorra._dispara, E2, c.eu, c.d['sala'], 0, [c.eu], L); t = ' '.join(L)
            if (E2['gente'][c.eu]['marca'].get('u_arma_guardada') or 'Clique' in t): c.E = E2; return t
        return t
    def moita(c): c.p['marca']['viagem'].update(fase='encontro', encontro=dict(tipo='bicho', especie='lobo', n=2, viu='nós'))
    def orvalho(c): import unica_gente; ef = unica_gente.colheu(c.E, c.eu, 'erva:0', 4); ef and c.poe(*ef)
    def luva(c): c.tranca()
    def miuda(w): return lambda c: c.manda('fala', f'conta {c.q} medio {w}') + c.manda('fala', ['pede', c.q, 'medio', 'um lugar na carroça', w])
    def bolsa(c): c.q = min((q for q in c.todos if c.E['gente'][q].get('papel') not in ('senhor', 'nobre', 'capitão')), key=lambda q: c.E['gente'][q]['moedas'])
    def runa(c): i = c.peca(cat=3, encantos=[dict(feitico='seta', grau=1)], teto_efeitos=6); return c.manda('encanto', ['mae', i, 'Aurora'])
    def nome(c): i = c.peca(cat=2, dur=[9, 20]); r = c.manda('encanto', f'nomeia {i}'); c.vira(); return r + c.manda('encanto', f'nomeia {i} solta')
    def decalque(c): i = next(i for i, x in c.E['itens']['itens'].items() if x['tipo'] == 'arma' and x.get('dono') in c.todos and x.get('uso')); c.E['itens']['itens'][i]['encantos'] = [dict(feitico='seta', grau=1)]; return c.manda('encanto', f'decalque {i}')
    def esmola(c): import mercado; c.carga('pano', 20); quieto(mercado.vender, c.E, c.eu, 'pano', 15); return c.manda('mercado', 'esmola')
    def papel(c): import unica_gente, mercado; c.carga('metal:0', 30); l = next(y for _, y in unica_gente._perto(c.E, c.estado.onde(c.E, c.eu)) if mercado.tem_mercado(c.E, y)); return c.manda('mercado', f'vender metal:0 6 papel={l}')
    def caderno(c): return c.manda('fala', ['caderno', c.q, 'trazer a corda', 'dias=3'])
    def gemea(c): r = c.manda('encanto', f'gemea {c.q}'); return r + c.manda('encanto', f'aperta {c.eu} volta', quem=c.q)
    def bando(c): c.d.update(fase='encontro', encontro=dict(viu='grupo', sala=c.d['sala'], n={'lobo': 2}, chefe=None))
    def sangue(c): c.carga('pano', 5); c.poe(['pessoa', c.q, 'moedas', 'soma', 90]); return c.manda('mercado', f'vender pano 5 sangue com={c.q}')
    def confissao(c): r = c.manda('fala', f'confissao {c.q}'); return r
    def morto(c): c.poe(['pessoa', c.q, 'estado', 'poe', 'morto'])
    def nua(c): c.poe(*[['item', i, 'uso', 'poe', None] for i, x in c.E['itens']['itens'].items() if x.get('dono') == c.eu and x.get('uso')])
    def leilao(c): i = c.peca(); c.poe(*[['pessoa', q, 'moedas', 'soma', 300] for q in c.todos[:4]]); return c.manda('mercado', f'leilao {i}')
    def aldeia(c):                                          # (a Recebida) onde não há loja: a aldeia e o posto
        E = c.E; l = next(i for i, x in E['lugares'].items() if x.get('tipo') in ('aldeia', 'posto') and sum(q['lugar'] == i and q['estado'] == 'vivo' for q in E['gente'].values()) >= 2); c.poe(['pessoa', c.eu, 'lugar', 'poe', l]); c._gente(); c.carga('comida', 30); c.poe(['estoque', l, 'prata', 'soma', -int(E['lugares'][l]['estoque'].get('prata', 0))], *[['pessoa', q, 'moedas', 'soma', 40] for q in c.todos])
    def telhado(c): return c.manda('manha', f'telhado {c.q}')
    return {
        'sono_pedra': ('vila', lambda c: c.poe(['pessoa', c.eu, 'marca.u_sanha', 'poe', dict(dia=1)], ['pessoa', c.eu, 'pv', 'soma', -40], ['pessoa', c.eu, 'cansaco', 'soma', 6]), lambda c: c.manda('ato', 'dormir 3 pedra')),
        'brecha': ('vila', nada, brecha), 'sinete': ('vila', nada, lambda c: c.manda('oficio', f'sela {c.peca(cat=2)}')), 'encomenda_rei': ('vila', nada, rei), 'marca_mae': ('vila', nada, runa), 'nome_fica': ('vila', nada, nome),
        'desafio': ('vila', nada, lambda c: c.manda('classe', f'desafio {c.q}')), 'jura_prende': ('vila', nada, lambda c: c.manda('fala', ['jura', c.q, 'quem matou?'])), 'mortos_falam': ('vila', morto, lambda c: c.manda('magia_mundo', 'ouvir')),
        'dois_pesos': ('vila', lambda c: c.carga('pano', 5), lambda c: c.manda('mercado', 'vender pano 5 peso=dois')), 'quanto_te_pagam': ('vila', bolsa, lambda c: c.manda('fala', f'compra {c.q}')), 'mao_firme_p': trata('reino', grave=True),
        'o_clique': ('masmorra', lambda c: c.armadilha('lâmina'), clique), 'runa_pele': ('vila', nada, lambda c: c.manda('encanto', f'pele {c.q} seta')), 'golpe_peste': ('vila', doente('q', 'q2'), lambda c: c.manda('magia_mundo', f'tratar {c.q},{c.q2} peste')),
        'pedra_conta': ('masmorra', nada, lambda c: c.manda('masmorra', f'escutar {c.sala} pedra')), 'ja_tive': ('vila', doente('q'), lambda c: c.manda('cura', f'doente {c.q}')), 'outra_cara': ('vila', nada, miuda('cara=Zé')),
        'ferro_contou': ('vila', nada, lambda c: c.manda('itens', f'escuta {c.peca(cat=2)}')), 'bebe_do_meu': ('vila', lambda c: c.poe(['pessoa', c.q, 'pv', 'soma', -60]), lambda c: c.manda('magia_mundo', f'tratar {c.q} sangue')),
        'risco_giz': ('vila', nada, lambda c: c.manda('encanto', f'giz {c.usa_arma()} brasa')), 'emplastro_mascado': ('vila', fere(pv=30), lambda c: c.manda('cura', f'emplastro {c.q}')), 'fiado': ('vila', nada, lambda c: c.manda('mercado', 'comprar comida 5 fiado')),
        'mal_em_mim': ('vila', fere(), lambda c: c.manda('magia_mundo', f'mal {c.q}')), 'casaco_vazio': ('vila', nada, casaco), 'costura_em_pe': ('vila', fere(grave=True), lambda c: c.manda('cura', f'costura {c.q}')), 'quem_da_mais': ('vila', nada, leilao),
        'palavra_na_boca': ('vila', nada, lambda c: c.manda('magia_mundo', 'guarda seta')), 'bolso_falso': ('vila', nada, lambda c: c.manda('oficio', f"bolso {c.peca('armadura', material='couro')} guarda=prata:20")), 'ja_estava_atras': ('masmorra', bando, lambda c: c.manda('manha', 'atras')),
        'nome_no_caderno': ('vila', nada, caderno), 'vendido_quente': ('vila', nada, quente), 'tala_de_ferro': trata('tala', grave=True), 'chave_um_dente': ('masmorra', luva, lambda c: c.manda('manha', f'chave {c.sala}') + (c.luz() or '') + c.manda('masmorra', f'abrir {c.sala} dente')),
        'medida_do_fregues': ('vila', fregues, medida), 'segunda_pele': trata('pele', grave=True), 'sola_virada': ('masmorra', nada, lambda c: c.manda('manha', f'sola com={c.q}')),
        'luva_sem_mao': ('masmorra', luva, lambda c: c.manda('manha', f'luva {c.sala}')), 'vendido_no_mato': ('vila', nada, mato), 'banha_de_caca': ('vila', abate, lambda c: c.manda('caca', 'banha')), 'cova_de_lobo': ('estrada', nada, lambda c: c.manda('viagem', 'acampa 4 cova')),
        'ainda_com_orvalho': ('vila', orvalho, lambda c: c.manda('mercado', 'vender erva:0 2 orvalho')), 'virar_moita': ('só', moita, lambda c: c.manda('manha', 'moita')), 'paga_quando_sarar': trata('sem_cobrar', grave=True),
        'gole_de_prova': ('vila', nada, lambda c: c.manda('mercado', 'vender cura:0 5 prova')), 'letra_miuda': ('vila', nada, miuda('miuda')), 'ler_o_bolso': ('vila', nada, lambda c: c.manda('fala', f'le {c.q}')), 'moeda_de_esmola': ('vila', nada, esmola),
        'assinado_em_sangue': ('vila', nada, sangue), 'meia_dose': ('vila', lambda c: c.poe(['pessoa', c.eu, 'pv', 'soma', -40], ['pessoa', c.q, 'pv', 'soma', -40]), lambda c: c.manda('alquimia', f'beber cura:0 com={c.q} meia')), 'ponto_escrito': trata('ponto', grave=True),
        'sono_no_pano': ('vila', nada, lambda c: c.manda('manha', f'pano {c.q}')), 'febre_na_pedra': ('vila', lambda c: (c.fere(grave=True), c.poe(['pessoa', c.q, 'marca.enjoo', 'poe', dict(ate=99)])), lambda c: c.manda('magia_mundo', f'tratar {c.q} pedra')), 'vela_pelo_doente': ('vila', fere(grave=True), lambda c: c.manda('magia_mundo', f'vela {c.q}')),
        'cama_de_musgo': ('estrada', fere(grave=True), lambda c: c.manda('viagem', f'acampa 4 musgo={c.q}')), 'ferida_repartida': ('vila', fere(grave=True), lambda c: c.manda('magia_mundo', f'reparte {c.q} com={c.eu}')), 'copo_batizado': ('vila', nada, lambda c: c.manda('manha', f'copo {c.q}')),
        'frasco_de_centelha': ('vila', lambda c: c.p.update(mana=max(0, c.estado.mana_max(c.p) - 6)), lambda c: c.manda('alquimia', 'centelha') + c.manda('alquimia', 'beber centelha')), 'cegar_a_runa': ('masmorra', lambda c: c.armadilha('runa', achada=1), lambda c: c.manda('manha', 'cega')),
        'pedra_de_tropeco': ('vila', nada, lambda c: c.manda('encanto', 'tropeco seta')), 'porta_esquecida': ('masmorra', luva, lambda c: c.manda('manha', f'esquece {c.sala}')), 'pecado_contado': ('vila', nada, confissao),
        'sombra_alugada': ('masmorra', nada, lambda c: c.manda('manha', f'sombra {c.sala}')), 'porta_abaixo': ('masmorra', luva, lambda c: c.manda('masmorra', f'abrir {c.sala} marreta')), 'olha_a_freguesia': ('vila', nada, lambda c: c.manda('fala', 'feira')), 'papel_prata': ('vila', nada, papel),
        'faixa_vespera': ('vila', nada, lambda c: c.manda('habilidade', f'faixa {c.q}')), 'caldo_grosso': ('vila', nada, lambda c: c.manda('habilidade', f'caldo {c.q}')), 'pedra_gemea': ('vila', nada, gemea), 'santo_de_pau': ('vila', nada, lambda c: c.manda('encanto', f'santo {c.q}')),
        'pelo_telhado': ('vila', nada, telhado), 'um_pelo_outro': ('vila', nua, lambda c: c.manda('manha', ['troca', 'a carta', 'em', c.q])), 'fala_no_adro': ('vila', nada, lambda c: c.manda('fala', 'adro')),
        'lamparina_acesa': ('masmorra', nada, lambda c: c.manda('masmorra', 'descansar 2 vela')), 'porta_em_porta': ('vila', aldeia, lambda c: c.manda('mercado', 'porta comida 10')), 'cadeira_da_cama': ('vila', fere(grave=True), lambda c: c.manda('habilidade', f'cadeira {c.q}')),
        'decalque': ('vila', nada, decalque)}


SO_DESDE = {'costura_em_pe': 1}      # (a Costura em Pé da Recebida é só da luta: o texto dela o diz)
SERVE_SEM = ('ja_tive', 'o_clique')      # a febre qualquer mão de cura trata (a única rola dois dados), e a armadilha dispara em qualquer um: sem a única a ordem acontece, e nada dela entra


def _foto(c): return json.dumps([c.E['gente'], c.E['itens'], c.E['mundo'], c.E['lugares']], sort_keys=True, default=str)


def _bolso(c): p = c.p; return json.dumps([p['corpo'], p.get('mana'), {a: v for a, v in (p.get('marca') or {}).items() if a == 'unicas' or a.startswith('u_')}], sort_keys=True)      # o que a única gasta e o que ela deixa


def _so_dela():
    """as únicas ativas da gente que têm função fora da luta (as que são só da luta provam-se com a luta)"""
    unica._dominios(); return [k for k, o in U.HABS.items() if o['dominio'] in DOM_GENTE and o['quando'] != 'passiva' and unica.feita(k, 'fora')]


DUAS = {'mao_firme_p': 'carga.remédio', 'gole_de_prova': 'carga.cura:0', 'ainda_com_orvalho': 'carga.erva:0'}      # as que tiram duas vezes por regra: 1 remédio a mais por paciente grave · o frasco que se dá à roda · o que se vende e o que murcha na banca
def _dobrado(c, ordem):
    """(o que a ordem disse, o que o evento dela tirou duas vezes dele: a prata, o PV, a Mana e a carga saem uma vez só)"""
    import collections
    dobra = []; ap = c.estado.aplica
    def espia(E, tipo, ef, *a, **kw):
        v = collections.Counter(tuple(x[:3]) for x in ef or [] if len(x) > 4 and x[0] == 'pessoa' and x[1] == c.eu and x[3] == 'soma' and isinstance(x[4], (int, float)) and x[4] < 0 and (x[2] in ('moedas', 'pv', 'mana') or x[2].startswith('carga.')))
        dobra.extend(k[2] for k, q in v.items() if q > 1); return ap(E, tipo, ef, *a, **kw)
    c.estado.aplica = espia
    try: return ordem(c), dobra
    finally: c.estado.aplica = ap


def cu10(n):
    """cada ordem, nos três degraus: faz (um evento, pelo menos), paga (e uma vez só), e não faz prata; quem não a tem recebe a recusa, e nada muda"""
    import mercado
    C = _cenas_gente(); ks = _so_dela(); ruins = [f'{k}: sem cena na prova' for k in ks if k not in C]; feitas = 0; recusou = 0; graus = (0, 1, 2) if n >= 100 else (0, 2)
    with rascunho():
        for k in ks:
            if k not in C: continue
            onde, arruma, ordem = C[k]; ok = 0
            for g in graus:
                if g < SO_DESDE.get(k, 0): ok += 1; continue
                try:
                    c = _Cena(k, g, onde); arruma(c); c.nasceu = 0; prata = mercado.prata_do_mundo(c.E); antes = _foto(c); t, dobra = _dobrado(c, ordem)
                    dep = mercado.prata_do_mundo(c.E) - c.nasceu; usou = _foto(c) != antes
                    if dep > prata: ruins.append(f'{k} na {U.GRAUS[g]}: nasceu prata ({prata} → {dep})')
                    elif not t or not usou: ruins.append(f'{k} na {U.GRAUS[g]}: {"nada mudou no mundo" if t else "não disse nada"}')
                    elif [y for y in dobra if y != DUAS.get(k)]: ruins.append(f"{k} na {U.GRAUS[g]}: o preço saiu duas vezes ({', '.join(dobra)})")
                    else: ok += 1
                except SystemExit as e: ruins.append(f'{k} na {U.GRAUS[g]}: RECUSOU ({str(e)[:110]})')
                except Exception as e: ruins.append(f'{k} na {U.GRAUS[g]}: {type(e).__name__} {str(e)[:110]}')
            feitas += ok == len(graus)
            try:                                            # quem não a tem
                c = _Cena(k, 0, onde); arruma(c); P = c.E['gente'][c.eu]['classe']; P['P'] = [y for y in P['P'] if y != k]; P['chave'] = 'malhador'; P['P'] = []; P['ps'] = []; antes = _bolso(c); ordem(c); u = c.p.get('marca') or {}
                if k not in SERVE_SEM or any(y.startswith(k) for y in u.get('unicas') or {}) or u.get('u_arma_guardada'): ruins.append(f'{k}: quem não a tem a usou')
                else: recusou += 1
            except SystemExit as e: recusou += 1; _bolso(c) == antes or ruins.append(f'{k}: a recusa mudou a pessoa')
            except Exception as e: ruins.append(f'{k}, sem ela: {type(e).__name__} {str(e)[:90]}')
    with rascunho():                                        # as ligas que viraram regra: a Plena paga metade da Mana em cansaço, e não gasta o bloco; a Recebida, não
        def bolso(g):
            c = _Cena('ler_o_bolso', g); p = c.p; c.poe(['pessoa', c.eu, 'mana', 'poe', 1]); a = c.p['corpo']['cansaco']
            try: c.manda('fala', f'le {c.q}'); return int(c.estado.mana(c.p)), c.p['corpo']['cansaco'] - a
            except SystemExit: return None
        def bloco(g): c = _Cena('chave_um_dente', g, 'masmorra'); C['chave_um_dente'][1](c); a = c.estado.agora(c.E); C['chave_um_dente'][2](c); return c.estado.agora(c.E) - a
        L = (bolso(0), bolso(2), bloco(0), bloco(2)); L == (None, (0, 1), 1, 0) or ruins.append(f'as ligas: {L}')
    return [('CU10 AS ORDENS DA GENTE: cada única de fala, preço, cura, manha, estudo e magia funciona pela ordem dela, nos três degraus, sem fazer prata; e recusa quem não a tem sem mudar nada', f'{feitas} de {len(ks)} em {len(graus)} degraus; {recusou} recusas limpas' + (f"; RUINS {len(ruins)}: {' · '.join(ruins[:6])}" if ruins else ''), not ruins)]


# ---------- CU11 A ESTAÇÃO DA PRATA ----------
ESTACAO = 91
def _oferta(c, dia, o_que):
    """o que o ofício dele põe na mão naquele dia: a peça do ferreiro (uma Comum a cada 4 dias, a cada 12 uma Incomum), a erva da colheita (4, dia sim, dia não), a caça (um javali a cada 4), as doses (6 por semana), o pano (12 por semana; na `gaveta`, com a loja sem prata)"""
    if o_que == 'peça': 
        if dia % 4: return None
        t = ('arma', 'armadura', 'escudo', 'arma')[dia // 4 % 4]; I = c.E['itens']['itens']; fs = sorted({(x.get('familia'), x.get('material')) for x in I.values() if x['tipo'] == t and x['cat'] <= 1}, key=str); f, m = fs[dia // 4 % len(fs)]      # (o ferreiro que varia: a loja paga menos pela igual)
        return c.peca(t, familia=f, material=m, nome=f'{f or t} de {m}', cat=1 if dia % 12 == 0 else 0, historia=[f"Dia {c.E['relogio']['dia']}: forjada"])
    bem, n, cada = dict(erva=('erva:0', 4, 2), caça=('couro:0', 2, 4), dose=('cura:0', 6, 7), pano=('pano', 12, 7), gaveta=('pano', 12, 7))[o_que]
    for x in list(c.p['carga']): c.p['carga'][x] = 9 if x == 'remédio' else 0
    if dia % cada: return None
    if o_que == 'caça': c.carga('comida', 6)
    if o_que == 'gaveta': l = c.p['lugar']; c.poe(['estoque', l, 'prata', 'soma', -int(c.E['lugares'][l]['estoque'].get('prata', 0))])      # a loja quer o pano e não tem prata
    c.carga(bem, n); return bem


def _vende_tudo(c, o_que, x):
    import mercado
    if o_que == 'peça': quieto(mercado.vender_peca, c.E, c.eu, x); return
    for bem in list(c.p['carga']):
        n = int(c.p['carga'].get(bem) or 0)
        if n and bem != 'remédio': quieto(mercado.vender, c.E, c.eu, bem, n)


def _politica():
    """{única: (o que ele faz para viver, como a usa quando pode)}: a política de quem quer a prata: usa sempre que o limite deixa, e vende o resto como todo mundo"""
    import mercado
    def quente(c, x): c.manda('mercado', f'quente {x}')
    def selo(c, x): c.manda('oficio', f'sela {x}'); quieto(mercado.vender_peca, c.E, c.eu, x)
    def medida(c, x):                                       # (o conserto da prata) a peça é de quem vai usá-la: procura o freguês dela, do mais rico ao mais pobre; não havendo, vende à loja como todo mundo
        for q in sorted((q for q in c.todos if c.E['gente'][q]['estado'] == 'vivo'), key=lambda q: -c.E['gente'][q]['moedas']):
            if recusa(c.manda, 'mercado', f'medida {x} para={q}') is None: return
        raise SystemExit('ninguém aqui leva esta peça')
    def le(c, x):
        import fala
        m = fala.mercador(c.E, c.p['lugar']); m and c.manda('fala', f'le {m}'); quieto(mercado.vender_peca, c.E, c.eu, x)
    def orvalho(c, x): import unica_gente; ef = unica_gente.colheu(c.E, c.eu, 'erva:0', 4); ef and c.poe(*ef); c.manda('mercado', f"vender erva:0 {min(4, (3, 5, 8)[c.g])} orvalho")
    def mato(c, x):
        import unica_gente
        q = max(c.todos, key=lambda q: c.E['gente'][q]['moedas']); c.manda('mercado', f'palavra javali com={q}'); ef = unica_gente.abateu(c.E, c.eu, 'javali', 1, 2, c.estado.onde(c.E, c.eu), [c.eu]); ef and c.poe(*ef); c.manda('mercado', 'palavra entrega')
    def sangue(c, x): q = max(c.todos, key=lambda q: c.E['gente'][q]['moedas']); c.manda('mercado', f'vender pano 5 sangue com={q}')      # (o conserto da prata) 5 de pano: o que uma casa usa numa estação; o resto vai à loja
    def papel(c, x):
        import unica_gente
        m = c.p['marca'].get('u_papel')
        if m: l0 = c.p['lugar']; c.poe(['pessoa', c.eu, 'lugar', 'poe', m['lugar']]); c.manda('mercado', 'recebe'); c.poe(['pessoa', c.eu, 'lugar', 'poe', l0])      # vai receber lá, e volta (a viagem não se conta: é o melhor caso)
        l = next(y for _, y in unica_gente._perto(c.E, c.p['lugar']) if mercado.tem_mercado(c.E, y)); c.manda('mercado', f'vender pano 12 papel={l}'); c.papel = l
    def esmola(c, x): _vende_tudo(c, 'pano', x); c.manda('mercado', 'esmola')
    def porta(c, x):
        if not c.g and c.E['lugares'][c.p['lugar']].get('tipo') not in ('aldeia', 'posto'): c.poe(['pessoa', c.eu, 'lugar', 'poe', next(i for i, y in c.E['lugares'].items() if y.get('tipo') in ('aldeia', 'posto') and sum(q['lugar'] == i and q['estado'] == 'vivo' for q in c.E['gente'].values()) >= 2)])      # a Recebida só bate onde não há loja
        c.manda('mercado', f'porta pano {(5, 12, 12)[c.g]}')
    def rei(c, x):
        import caixa
        quieto(unica.usa, c.E, c.eu, 'encomenda_rei'); quieto(caixa.responde, c.E, list(c.E['mundo']['caixa'])[-1], 'a'); m = c.p['marca']['u_obra']['L'][0]; i = c.peca(m['tipo'], m['cat'], familia=m['familia']) if m.get('familia') else c.peca(m['tipo'], m['cat'], **(dict(cobre=list(m['cobre'])) if m.get('cobre') else {}))
        l0 = c.p['lugar']; c.rei = mercado.valor(c.E['itens']['itens'][i]) * mercado.parte_peca_de(c.E, c.eu, c.E['itens']['itens'][i]); c.poe(['pessoa', c.eu, 'lugar', 'poe', m['lugar']]); c.manda('oficio', f'entrega {i}'); c.poe(['pessoa', c.eu, 'lugar', 'poe', l0])
    return {'quem_da_mais': ('peça', lambda c, x: c.manda('mercado', f'leilao {x}')), 'vendido_quente': ('peça', quente), 'sinete': ('peça', selo), 'medida_do_fregues': ('peça', medida), 'ler_o_bolso': ('peça', le), 'boca_de_praca': ('peça', None),
            'ainda_com_orvalho': ('erva', orvalho), 'vendido_no_mato': ('caça', mato), 'gole_de_prova': ('dose', lambda c, x: c.manda('mercado', 'vender cura:0 5 prova')), 'dois_pesos': ('pano', lambda c, x: c.manda('mercado', 'vender pano 12 peso=dois')),
            'porta_em_porta': ('gaveta', porta), 'papel_prata': ('gaveta', papel), 'assinado_em_sangue': ('pano', sangue), 'moeda_de_esmola': ('pano', esmola), 'encomenda_rei': ('peça', rei)}


def _estacao_de(k, g, o_que, usa, dias=ESTACAO):
    """a estação no mesmo lugar, com o mundo andando: quanta prata ele fez. `usa` None: vende como todo mundo → (a prata, os usos, quanto ainda lhe devem)"""
    import ato, mercado
    c = _Cena(k, g); c.rei = 0
    if usa is None and k != 'boca_de_praca' or usa == 'nada': c.p['classe'].update(chave='malhador', P=[], ps=[])
    c.p['moedas'] = 5000; c.nasceu = 0; usos = 0; rei = 0
    for dia in range(dias):
        x = _oferta(c, dia, o_que)
        if x and callable(usa):
            foto = copy.deepcopy(c.E)
            try: usa(c, x); usos += 1; rei += c.rei; c.rei = 0
            except SystemExit: c.E = foto                   # não pode hoje (o limite, a bolsa vazia, o trato aberto): vende como todo mundo
        if x: 
            if o_que != 'peça' or c.E['itens']['itens'].get(x, {}).get('dono') == c.eu:
                try: _vende_tudo(c, o_que, x)
                except SystemExit: pass                     # a gaveta vazia: a peça fica
        c.p['corpo'].update({m: 0 for m in c.p['corpo']}); quieto(ato.passa, c.E, c.eu, 6, 'esperar', esforco='leve')
        if c.p['pv'] < 1: break
    dev = sum(y.get('prata', 0) for m in ('u_papel', 'u_sangue') for y in ((c.p['marca'].get(m) or {}).get('L') or ([c.p['marca'][m]] if c.p['marca'].get(m) else [])) if isinstance(y, dict))
    return round(c.p['moedas'] - 5000 - c.nasceu - rei + dev), usos


def cu11(n, so=None):
    """a prata a mais que cada única de preço dá numa estação, contra o mesmo homem que vende o mesmo à loja: o teto é a paga de quem trabalha a estação inteira (o aprendiz, o oficial, o mestre: um por degrau). Com N < 300, só a Plena, em 28 dias, e só o teto se julga: em quatro contratos de sangue, um freguês que não paga (a chance dele está escrita) já come o lucro"""
    import tabelas_mundo as M
    dias, graus = (ESTACAO, (0, 1, 2)) if n >= 300 else (28, (2,))
    P = _politica(); linhas = []; ruins = []; base = {}; teto = [M.SALARIO[x] * M.JORNADA * dias for x in ('aprendiz', 'oficial', 'mestre')]
    with rascunho():
        for k, (o_que, usa) in P.items():
            if so and k not in so: continue
            v = []; us = []
            for g in graus:
                if o_que not in base: base[o_que] = _estacao_de('fiado', 0, o_que, 'nada', dias)[0]
                x, u = _estacao_de(k, g, o_que, usa, dias); v.append(x - base[o_que]); us.append(u)
                if v[-1] > teto[g]: ruins.append(f'{k} na {U.GRAUS[g]}: {v[-1]:+d} (o teto é {teto[g]})')
            if v[-1] < 0 and U.hab(k)['dominio'] == 'preço' and dias >= ESTACAO: ruins.append(f'{k} na {U.GRAUS[graus[-1]]} dá prejuízo: {v[-1]:+d}')
            linhas.append(f"{k} {' / '.join(f'{x:+d}' for x in v)}" + (f" ({'/'.join(map(str, us))} usos)" if any(us) else ''))
    return [(f'CU11 A ESTAÇÃO DA PRATA: {dias} dias usando a única de preço sempre que pode, contra vender o mesmo à loja: a mais fica abaixo da paga de quem trabalha esse tempo ({teto[0]} / {teto[1]} / {teto[2]}), e nenhuma de preço, na Plena, dá prejuízo na estação inteira (a esmola é da fala: a prata é o preço dela)' + ('' if dias >= ESTACAO else ' [28 dias: só o teto]'),
             f"a prata a mais, em {len(graus)} {'degraus' if len(graus) > 1 else 'degrau'} (vendendo à loja: {', '.join(f'{a} {b}' for a, b in base.items())}): {'; '.join(linhas)}" + (f"; RUINS: {' · '.join(ruins)}" if ruins else ''), not ruins)]


# ---------- CU11 OS LAÇOS (o conserto da prata): em cada única de preço que a revisão furou, o robô que TENTA a mina ----------
NOS_DO_TETO = ('com_venda', 'com_compra', 'com_preco', 'com_mestre', 'com_compra2', 'com_selo')      # os nós da árvore de comércio que mais sobem a venda e baixam a compra


def _capital(c):
    """leva a cena à capital do mundo de prova: a praça com mais gente e mais prata, o pior caso de quem tira prata da loja e dos moradores"""
    l = next(i for i, x in c.E['lugares'].items() if x.get('tipo') == 'capital'); c.poe(['pessoa', c.eu, 'lugar', 'poe', l]); c._gente(); return l


def _dorme(c):
    import ato
    c.p['corpo'].update({m: 0 for m in c.p['corpo']}); quieto(ato.passa, c.E, c.eu, 6, 'esperar', esforco='leve')


def _laco_do_gole(g, dias, compra_antes, teto=False, bem='cura:0'):
    """o robô da revisão: compra a prateleira de poção da capital e vende-a de volta com a prova, todo dia. `compra_antes`: compra e vende na mesma hora (o laço que dava 139 por dia);
    senão vende hoje, com a prova, o que comprou ontem, e compra de novo. `teto`: com a mão de Mestre, os atributos em 100 e os nós do comércio
    → (a prata que fez, com a sobra vendida no fim como todo mundo; as doses que saíram com a prova no mesmo dia em que ele as comprou ali)"""
    import mercado
    c = _Cena('gole_de_prova', g); l = _capital(c); c.p['moedas'] = 3000; na_hora = 0
    for x in list(c.p['carga']): c.p['carga'][x] = 0       # nenhuma dose de casa: só as da prateleira
    if teto: c.p['maestria']['comércio'] = 8; c.p['arvore'] = list(NOS_DO_TETO); c.p['atributos'].update({a: 100 for a in c.p['atributos']})
    def compra():
        for q in range(int(c.E['lugares'][l]['estoque'].get(bem, 0)), 0, -1):
            if mercado.custa(c.E, l, bem, q, c.eu) <= c.p['moedas']: return recusa(mercado.comprar, c.E, c.eu, bem, q)
    def prova():
        q = int(c.p['carga'].get(bem, 0)) - 1
        while q >= 3:                                       # do lote inteiro para baixo: o que a loja aceitar com a prova
            try: c.manda('mercado', f'vender {bem} {q} prova'); return q
            except SystemExit: q = q * 2 // 3
        return 0
    for _ in range(dias):
        if compra_antes: de_casa = int(c.p['carga'].get(bem, 0)); compra(); na_hora += max(0, prova() - de_casa)      # o que passou do que ele já trazia saiu hoje daquela prateleira
        else: prova(); compra()
        _dorme(c)
    q = min(int(c.p['carga'].get(bem, 0)), mercado.cabe(c.E, c.eu, bem))
    if q: recusa(mercado.vender, c.E, c.eu, bem, q)
    return c.p['moedas'] - 3000, na_hora


def _a_dose_dele(g):
    """o uso honesto do Gole de Prova: 5 doses que ele trouxe, vendidas na vila com a prova e sem ela → (com, sem)"""
    import mercado
    def cena(): c = _Cena('gole_de_prova', g); c.carga('cura:0', 6); return c
    c = cena(); sem = quieto(mercado.vender, c.E, c.eu, 'cura:0', 5)['prata']; c = cena(); p0 = c.p['moedas']; recusa(c.manda, 'mercado', 'vender cura:0 5 prova'); return c.p['moedas'] - p0, sem


def _laco_da_medida(g, dias, unica_='medida_do_fregues', ordem='medida {i} para={q}'):
    """o robô que faz TODO DIA a peça que um morador da capital pode levar (a arma da mão dele, a armadura inteira do material que veste, o escudo; da Rara para baixo) e a vende pela Medida (ou, dada a
    `ordem`, pelo contrato de sangue: o que ainda falta receber no fim conta como recebido), do mais rico ao mais pobre; e o mesmo homem, sem a única, que vende as MESMAS peças à loja nos mesmos dias
    → (a prata do primeiro, a do segundo, as peças vendidas, quantos fregueses)"""
    import mercado, tabelas as T, tabelas_mundo as M
    def pecas_para(c, q):
        I = c.E['itens']['itens']; b = c.E['gente'][q]; veste = next((x for x in I.values() if x.get('dono') == q and x['tipo'] == 'armadura' and x.get('uso')), None)
        fams = sorted((f for f in (b.get('maestria') or {}) if f in T.FAMILIAS), key=lambda f: -M.peso_da_peca('arma', familia=f)) or ['espada']       # (quem não tem mão em arma nenhuma: a espada, que o código de antes vendia a qualquer um)
        return [(t, cat, k) for cat in (2, 1, 0) for t, k in [('arma', dict(familia=f)) for f in fams] + [('armadura', dict(material=(veste or {}).get('material') or 'couro', cobre=['cabeça', 'tronco', 'braços', 'pernas'])), ('escudo', {})]]
    def faz(c, t, cat, k): return c.peca(t, cat, nome=f'{t} de prova', historia=[f"Dia {c.E['relogio']['dia']}: forjada"], **k)
    c = _Cena(unica_, g); _capital(c); c.p['moedas'] = 5000; feitas = []; fora = {}
    for dia in range(dias):
        for q in sorted((q for q in c.todos if c.E['gente'][q]['estado'] == 'vivo'), key=lambda q: -c.E['gente'][q]['moedas']):
            for t, cat, k in pecas_para(c, q):
                ch = (q, t, cat, str(k))
                if fora.get(ch, -1) >= dia: continue
                i = faz(c, t, cat, k)
                try: c.manda('mercado', ordem.format(i=i, q=q)); feitas.append((dia, t, cat, k, q)); break
                except SystemExit as e:
                    del c.E['itens']['itens'][i]
                    if ': já f' in str(e): break           # os contratos abertos já são quantos a única deixa: hoje não assina mais ninguém
                    fora[ch] = dia + 6 if ' de prata' in str(e) else 10 ** 6      # o que ele não pode pagar, tenta de novo na semana seguinte; o que ele não usa, não tenta mais
            else: continue
            break
        _dorme(c)
    d = _Cena('fiado', 0); d.p['classe'].update(chave='malhador', P=[], ps=[]); _capital(d); d.p['moedas'] = 5000; por = {x[0]: x for x in feitas}
    for dia in range(dias):
        if dia in por: recusa(mercado.vender_peca, d.E, d.eu, faz(d, *por[dia][1:4]))
        _dorme(d)
    aberto = sum(m['prata'] for m in (c.p['marca'].get('u_sangue') or {}).get('L', []))
    return c.p['moedas'] - 5000 + aberto, d.p['moedas'] - 5000, feitas, len({x[4] for x in feitas})


def _laco_da_quente(cat, dias, familia='espada'):
    """o robô que forja TODO DIA uma peça nova e a vende quente (a Plena), aceita a próxima encomendada e a entrega com a peça do dia seguinte; e o mesmo homem, sem a única, que vende as mesmas à loja
    → (a prata do primeiro, a do segundo, as vendas quentes, as entregas)"""
    import mercado, caixa
    def nova(c): return c.peca('arma', cat, familia=familia, nome='espada de prova', historia=[f"Dia {c.E['relogio']['dia']}: forjada"])
    c = _Cena('vendido_quente', 2); _capital(c); d = _Cena('fiado', 0); d.p['classe'].update(chave='malhador', P=[], ps=[]); _capital(d); q = ent = 0
    for x in (c, d): x.p['moedas'] = 5000
    for _ in range(dias):
        i = nova(c)
        if (c.p['marca'].get('u_obra') or {}).get('L') and recusa(c.manda, 'oficio', f'entrega {i}') is None: ent += 1
        elif recusa(c.manda, 'mercado', f'quente {i}') is None:
            q += 1
            for x in list(caixa.abertos(c.E)): recusa(caixa.responde, c.E, x[0], 'a')
        i = nova(d); recusa(mercado.vender_peca, d.E, d.eu, i)
        for x in (c, d):                                    # a que ninguém quis não fica na mochila
            for i in [i for i, y in x.E['itens']['itens'].items() if y.get('dono') == x.eu and y['nome'] == 'espada de prova']: del x.E['itens']['itens'][i]
            _dorme(x)
    return c.p['moedas'] - 5000, d.p['moedas'] - 5000, q, ent


def _laco_do_leilao(g, dias, cat=2):
    """o robô que leva a leilão uma espada Rara cada vez que Quem Dá Mais volta a valer na capital; e o mesmo homem, sem a única, que vende as mesmas à loja nos mesmos dias
    → (a prata do primeiro, a do segundo, as arrematadas, os leilões)"""
    import mercado
    c = _Cena('quem_da_mais', g); _capital(c); d = _Cena('fiado', 0); d.p['classe'].update(chave='malhador', P=[], ps=[]); _capital(d); passo = U.HABS['quem_da_mais']['numeros'][U.GRAUS[g]]['a_cada_dias']; foi = tentou = 0
    for x in (c, d): x.p['moedas'] = 5000
    for dia in range(dias):
        if dia % passo == 0:
            i, j = (x.peca('arma', cat, familia='espada', nome='espada de prova', historia=[f"Dia {x.E['relogio']['dia']}: forjada"]) for x in (c, d)); tentou += 1
            c.manda('mercado', f'leilao {i}'); foi += c.E['itens']['itens'][i]['dono'] != c.eu; recusa(mercado.vender_peca, d.E, d.eu, j)
        _dorme(c); _dorme(d)
    return c.p['moedas'] - 5000, d.p['moedas'] - 5000, foi, tentou


def _caso_da_encomenda():
    """a adaga Incomum vendida quente na Plena: o que a encomenda seguinte paga, se aceita a mesma adaga comprada de volta, e se a entrega de uma nova pesa no balcão → as frases do que falhou"""
    import mercado, caixa
    c = _Cena('vendido_quente', 2); l = c.p['lugar']; hoje = f"Dia {c.E['relogio']['dia']}: forjada"; ruins = []
    a = c.peca('arma', 1, familia='adaga', nome='adaga de prova', historia=[hoje]); vale = mercado.valor(c.E['itens']['itens'][a]); c.manda('mercado', f'quente {a}')
    quieto(caixa.responde, c.E, list(c.E['mundo']['caixa'])[-1], 'a'); m = c.p['marca']['u_obra']['L'][0]; p0 = c.p['moedas']
    if m['prata'] > 0.6 * vale: ruins.append(f"a encomenda de uma adaga que vale {vale:g} paga {m['prata']} (o teto da casa são 60%: {0.6 * vale:g})")
    quieto(mercado.comprar_peca, c.E, c.eu, a); t = recusa(c.manda, 'oficio', f'entrega {a}')
    if t is None: ruins.append(f"a adaga vendida quente, comprada de volta e entregue rendeu {c.p['moedas'] - p0:+d} de prata na hora")
    else:
        b = c.peca('arma', 1, familia='adaga', nome='adaga nova de prova', historia=[hoje]); b0 = mercado.balcao(c.E, l); t = recusa(c.manda, 'oficio', f'entrega {b}')
        if t is not None: ruins.append(f'a adaga nova não foi aceita na entrega ({t[:80]})')
        elif mercado.balcao(c.E, l) <= b0: ruins.append('a entrega à loja não ocupou o balcão')
    c = _Cena('vendido_quente', 2)                          # com o balcão ocupado: a próxima sai pelo preço desta venda, e não pelo do balcão vazio
    for _ in range(3): quieto(mercado.vender_peca, c.E, c.eu, c.peca('arma', 1, familia='adaga', nome='adaga de antes'))
    a = c.peca('arma', 1, familia='espada', nome='espada de prova', historia=[hoje]); p0 = c.p['moedas']; c.manda('mercado', f'quente {a}'); pagou = c.p['moedas'] - p0
    quieto(caixa.responde, c.E, list(c.E['mundo']['caixa'])[-1], 'a'); m = c.p['marca']['u_obra']['L'][0]
    if m['prata'] > pagou + 1: ruins.append(f"com 3 lugares do balcão ocupados, a casa pagou {pagou} pela espada quente e encomenda a próxima por {m['prata']}")
    c = _Cena('vendido_quente', 2)                          # duas vendas quentes em dois dias, com a caixa respondida só no fim: o que ele aceita, ele tem
    for f in ('espada', 'machado'): dia = c.E['relogio']['dia']; i = c.peca('arma', 1, familia=f, nome=f + ' de prova', historia=[f'Dia {dia}: forjada']); c.manda('mercado', f'quente {i}'); c.vira()
    n = [recusa(caixa.responde, c.E, x[0], 'a') for x in list(caixa.abertos(c.E))].count(None); tem = len((c.p['marca'].get('u_obra') or {}).get('L', []))
    if not n or tem != n: ruins.append(f'aceitou {n} encomendas e ficou com {tem}')
    return ruins


def _caso_do_corpo():
    """a peça que o freguês leva na Medida muda o que ele usa para melhor: quem luta de espada não passa a lutar da adaga que comprou, e ninguém troca a armadura inteira por um peito → as frases do que falhou"""
    ruins = []
    def cena(): c = _Cena('medida_do_fregues', 2); c.poe(['pessoa', c.q, 'moedas', 'soma', 4000]); c.E['itens']['itens'] = {i: x for i, x in c.E['itens']['itens'].items() if x.get('dono') != c.q}; return c
    c = cena(); c.E['gente'][c.q]['maestria'] = {'espada': 4, 'adaga': 1}; c.peca('arma', 0, dono=c.q, familia='espada', uso='arma', nome='espada do guarda'); i = c.peca('arma', 1, familia='adaga', nome='adaga de prova')
    t = recusa(c.manda, 'mercado', f'medida {i} para={c.q}'); uso = c.E['itens']['itens'][i].get('uso')
    if t is not None or uso != 'arma2': ruins.append(f'o guarda da espada (mão 4) comprou uma adaga Incomum (mão 1) e ela foi para {uso} ({str(t)[:60]})')
    c = cena(); c.peca('armadura', 0, dono=c.q, material='couro', cobre=['tronco', 'braços', 'pernas'], uso='veste', nome='couro do guarda'); i = c.peca('armadura', 1, material='couro', cobre=['tronco'], nome='peito de prova')
    if recusa(c.manda, 'mercado', f'medida {i} para={c.q}') is None: ruins.append('o guarda trocou a armadura inteira por um peito, e saiu com os braços e as pernas de fora')
    return ruins


def _caso_do_sangue():
    """o contrato de sangue na Plena: com a loja farta de pano, quanto o trato paga a mais do que ela; e se o freguês assina o que uma casa não usa → as frases do que falhou"""
    import mercado, math
    ruins = []; pr = U.HABS['assinado_em_sangue']['numeros']['plena']['preco']
    def cena():
        c = _Cena('assinado_em_sangue', 2); l = c.p['lugar']; c.poe(['estoque', l, 'pano', 'soma', 2000]); c.q = max(c.todos, key=lambda q: c.E['gente'][q]['moedas']); c.carga('pano', 5); c.carga('comida', 1500); return c
    c = cena(); loja = quieto(mercado.vender, c.E, c.eu, 'pano', 5)['prata']       # o que a loja paga hoje pelos mesmos 5 de pano (o preço do dia, com a fartura)
    c = cena(); t = recusa(c.manda, 'mercado', f'vender pano 5 sangue com={c.q}'); m = ((c.p['marca'].get('u_sangue') or {}).get('L') or [None])[0]
    if t is not None or not m: ruins.append(f'o contrato de 5 de pano não se assinou ({str(t)[:80]})')
    elif not loja <= m['prata'] <= math.floor(loja * (1 + pr)) + 1: ruins.append(f"5 de pano: a loja paga {loja} e o trato {m['prata']} ({m['prata'] / max(1, loja) - 1:+.0%}; o prometido é {pr:.0%} a mais)")
    c = cena(); c.poe(['pessoa', c.q, 'moedas', 'soma', 5000]); t = recusa(c.manda, 'mercado', f'vender comida 1500 sangue com={c.q}')
    if t is None: ruins.append(f"o freguês assinou 1.500 de comida ({c.p['marca']['u_sangue']['L'][0]['prata']} de prata): uma casa não usa isso")
    c = cena(); c.poe(['pessoa', c.q, 'moedas', 'soma', 12 - c.E['gente'][c.q]['moedas']]); t = recusa(c.manda, 'mercado', f'vender pano 5 sangue com={c.q}')
    if t is None: ruins.append(f"o freguês de 12 de prata assinou por {c.p['marca']['u_sangue']['L'][0]['prata']}")
    # a PEÇA: a mesma porta da Medida (só a quem a vai usar, uma de cada tipo por estação), sobre o que a loja paga hoje, com o balcão
    def com_espada():
        c = cena(); c.poe(['pessoa', c.q, 'moedas', 'soma', 5000]); c.E['itens']['itens'] = {i: x for i, x in c.E['itens']['itens'].items() if x.get('dono') != c.q}
        for _ in range(3): quieto(mercado.vender_peca, c.E, c.eu, c.peca('arma', 1, familia='adaga', nome='adaga de antes'))
        return c, c.peca('arma', 1, familia='espada', nome='espada de prova')
    c, i = com_espada(); c.E['gente'][c.q]['maestria'] = {}; t = recusa(c.manda, 'mercado', f'vender {i} sangue com={c.q}')
    if t is None: ruins.append('quem não tem mão em espada assinou por uma')
    c, i = com_espada(); c.E['gente'][c.q]['maestria'] = {'espada': 3}; loja = mercado.paga_peca(c.E, c.eu, c.E['itens']['itens'][i]); t = recusa(c.manda, 'mercado', f'vender {i} sangue com={c.q}'); m = ((c.p['marca'].get('u_sangue') or {}).get('L') or [None])[0]
    if t is not None or not m: ruins.append(f'a espada não se assinou ({str(t)[:80]})')
    else:
        if m['prata'] > math.floor(loja * (1 + pr)) + 1: ruins.append(f"a espada, com 3 lugares do balcão ocupados: a loja paga {loja} e o trato {m['prata']}")
        if c.E['itens']['itens'][i].get('uso') != 'arma': ruins.append('a espada do trato não foi à mão do freguês')
        if recusa(c.manda, 'mercado', f"vender {c.peca('arma', 2, familia='espada', nome='outra espada de prova')} sangue com={c.q}") is None: ruins.append('o mesmo freguês assinou por duas armas na mesma estação')
    return ruins


def _caso_do_fiado():
    """a adaga da prateleira levada fiado: deve o que a compra à vista cobra, mais o juro do degrau → as frases do que falhou. Com a ficha comum (os atributos em 50): é a ela que a loja cobra
    os 10% a mais pelos BENS, que o fiado punha também na peça (a adaga de 10 devia 14, e não 12)"""
    import mercado, math
    ruins = []
    for g in (0, 2):
        def cena():
            c = _Cena('fiado', g); i = c.peca('arma', 0, familia='adaga', nome='adaga de prova'); c.E['itens']['itens'][i].update(dono=None, onde=c.p['lugar']); c.p['atributos'].update({a: 50 for a in c.p['atributos']}); return c, i
        c, i = cena(); p0 = c.p['moedas']; quieto(mercado.comprar_peca, c.E, c.eu, i); vista = p0 - c.p['moedas']; juro = U.HABS['fiado']['numeros'][U.GRAUS[g]]['juro']
        c, i = cena(); t = recusa(c.manda, 'mercado', f'comprar {i} fiado'); m = ((c.p['marca'].get('u_deve') or {}).get('L') or [None])[0]
        if t is not None or not m: ruins.append(f'a adaga não saiu fiado na {U.GRAUS[g]} ({str(t)[:80]})')
        elif m['prata'] != math.ceil(round(vista * (1 + juro), 6)): ruins.append(f"na {U.GRAUS[g]}, a adaga de {vista} à vista deve {m['prata']} no fiado (o juro é {juro:.0%}: {math.ceil(round(vista * (1 + juro), 6))})")
    return ruins


def _caso_sem_a_peca():
    """CADA ordem das únicas da gente, dada sem mais nada: a que pede uma peça, uma pessoa ou uma sala diz o uso dela (antes 24 iam ao Livro procurar o item "None" ou a pessoa "None", e duas caíam com erro
    de programa); a que vale sozinha se faz ou recusa pelo estado → as frases do que falhou"""
    import unica_gente
    ruins = []
    for script, d in unica_gente.COMANDOS.items():
        for ordem, (k, nomes) in d.items():
            c = _Cena(k if isinstance(k, str) else 'vendido_quente', 2); antes = _foto(c)
            try: t = recusa(c.manda, script, ordem)
            except Exception as e: ruins.append(f'`{script}.py {ordem}` cai: {type(e).__name__}'); continue
            if t is not None and ('None' in t or nomes[:1] == ('peca',) and f'{script}.py {ordem} ' not in t or _foto(c) != antes): ruins.append(f'`{script}.py {ordem}`: {t[:70]}')
            if t is None and nomes[:1] == ('peca',): ruins.append(f'`{script}.py {ordem}` fez-se sem a peça')
    return ruins


def cu11_lacos(n):
    """(o conserto da prata) os laços que a revisão achou, tentados pelo robô: o que compra a prateleira antes de vender com a prova; o que faz a peça do freguês e vende todo dia, do morador mais rico
    ao mais pobre; a encomenda, o contrato de sangue e o fiado pelos comandos. Com N < 300: 28 dias e só a Plena (o Gole, também a Firmada)"""
    import tabelas_mundo as M
    dias, graus = (ESTACAO, (0, 1, 2)) if n >= 300 else (28, (2,)); teto = [M.SALARIO[x] * M.JORNADA * dias for x in ('aprendiz', 'oficial', 'mestre')]; out = []
    with rascunho():
        L = []; ruins = []
        for g in (0, 1, 2) if n >= 300 else (1, 2):
            R = {(a, t): _laco_do_gole(g, dias, a, t) for a in (True, False) for t in (False, True)}; pior = max(R, key=lambda x: R[x][0])
            na_hora = R[True, False][1] + R[True, True][1]; com, sem = _a_dose_dele(g)
            L.append(f"{U.GRAUS[g]} {R[pior][0]:+d} no melhor dos quatro robôs ({'compra e vende na hora' if pior[0] else 'vende o de ontem e compra de novo'}{', com a ficha no teto' if pior[1] else ''}), {na_hora} doses vendidas com a prova no dia em que saíram daquela prateleira; a dose dele: 5 com a prova pagam {com}, sem ela {sem}")
            if R[pior][0] > 0: ruins.append(f'{U.GRAUS[g]}: o laço fez {R[pior][0]:+d}')
            if na_hora: ruins.append(f'{U.GRAUS[g]}: a prova valeu para {na_hora} doses compradas ali no mesmo dia')
            if com <= sem: ruins.append(f'{U.GRAUS[g]}: a prova não paga mais pela dose dele ({com} contra {sem})')
        out.append((f'CU11 O LAÇO DO GOLE DE PROVA: o robô que compra a prateleira de poção da capital e a vende de volta com a prova, {dias} dias seguidos, nunca faz prata (na hora ou de um dia para o outro; com a ficha de nascença ou com a mão de Mestre, os atributos em 100 e os nós do comércio); a prova não vale para a dose comprada ali no dia, e segue pagando mais pela dose que ele trouxe',
                    '; '.join(L) + (f"; RUINS: {' · '.join(ruins)}" if ruins else ''), not ruins))
        L = []; ruins = []
        for g in graus:
            com, sem, feitas, fregueses = _laco_da_medida(g, dias); mais = com - sem
            L.append(f"{U.GRAUS[g]} {mais:+d} ({len(feitas)} peças a {fregueses} fregueses, {com:+d} de prata; as mesmas na loja, {sem:+d})")
            if mais > teto[g]: ruins.append(f'{U.GRAUS[g]}: {mais:+d} (o teto é {teto[g]})')
            if not feitas: ruins.append(f'{U.GRAUS[g]}: ninguém comprou (a única morreu)')
        out.append((f'CU11 O LAÇO DA MEDIDA DO FREGUÊS: o robô que faz todo dia a peça que um morador da capital pode levar e a vende pela Medida, do mais rico ao mais pobre, {dias} dias: a mais do que vender as mesmas peças à loja, fica abaixo da paga de quem trabalha esse tempo ({" / ".join(str(teto[g]) for g in graus)})',
                    '; '.join(L) + (f"; PASSA DO TETO: {' · '.join(ruins)}" if ruins else ''), not ruins))
        L = []; ruins = []                                  # as outras três que vendem a peça por fora do balcão da loja (que é o freio do ferreiro)
        for cat in (1, 2):
            com, sem, q, ent = _laco_da_quente(cat, dias); mais = com - sem; L.append(f"a Venda Quente (Plena), uma espada {('Incomum', 'Rara')[cat - 1]} nova por dia, {mais:+d} ({q} quentes e {ent} encomendas entregues, {com:+d}; na loja, {sem:+d})")
            if mais > teto[-1]: ruins.append(f'a Venda Quente, espada {cat}: {mais:+d} (o teto é {teto[-1]})')
            if not ent: ruins.append('a Venda Quente: nenhuma encomenda entregue (a Plena morreu)')
        for g in graus:
            com, sem, feitas, fregueses = _laco_da_medida(g, dias, 'assinado_em_sangue', 'vender {i} sangue com={q}'); mais = com - sem
            L.append(f"Assinado em Sangue, {U.GRAUS[g]}, {mais:+d} ({len(feitas)} peças a {fregueses} fregueses, {com:+d}; na loja, {sem:+d})")
            if mais > teto[g]: ruins.append(f'Assinado em Sangue, {U.GRAUS[g]}: {mais:+d} (o teto é {teto[g]})')
            if not feitas: ruins.append(f'Assinado em Sangue, {U.GRAUS[g]}: ninguém assinou (a única morreu)')
        for g in graus:
            com, sem, foi, tentou = _laco_do_leilao(g, dias); mais = com - sem; L.append(f"Quem Dá Mais, {U.GRAUS[g]}, uma espada Rara por leilão, {mais:+d} ({foi} arrematadas em {tentou} leilões, {com:+d}; na loja, {sem:+d})")
            if mais > teto[g]: ruins.append(f'Quem Dá Mais, {U.GRAUS[g]}: {mais:+d} (o teto é {teto[g]})')
            if not foi: ruins.append(f'Quem Dá Mais, {U.GRAUS[g]}: ninguém arrematou nada (a única morreu)')
        out.append((f'CU11 O LAÇO DA VENDA QUENTE, O DO SANGUE E O DO LEILÃO: o robô que forja uma peça nova por dia e a vende quente, com a próxima encomendada (a encomenda sai pelo preço da venda, com o balcão de hoje), o que a vende por contrato de sangue a quem a vai usar, e o que leva uma Rara a cada leilão (o lance vai até um terço da bolsa), {dias} dias: a mais do que vender as mesmas à loja, ficam abaixo da paga de quem trabalha esse tempo ({" / ".join(str(teto[g]) for g in graus)})',
                    '; '.join(L) + (f"; PASSA DO TETO: {' · '.join(ruins)}" if ruins else ''), not ruins))
        casos = (('a encomenda', _caso_da_encomenda), ('o contrato de sangue', _caso_do_sangue), ('o fiado da peça', _caso_do_fiado), ('a peça no corpo do freguês', _caso_do_corpo), ('a ordem sem a peça', _caso_sem_a_peca)); ruins = []
        for nome, f in casos:
            try: ruins += [f'{nome}: {x}' for x in f()]
            except (SystemExit, Exception) as e: ruins.append(f'{nome}: a prova quebrou ({type(e).__name__}: {str(e)[:90]})')
        out.append(('CU11 OS TRATOS PELO PREÇO CERTO: a encomenda paga pelo valor da peça pedida (a adaga não vale a espada), não aceita a peça que já passou pela prateleira, a entrega ocupa o balcão, e com o balcão ocupado a próxima não sai mais cara que esta; o contrato de sangue paga a mais sobre o que a LOJA pagaria hoje, do que uma casa usa (a peça, só a quem a vai usar, uma de cada tipo por estação), e o freguês assina pelo que tem; o fiado da peça deve o preço à vista mais o juro; a peça comprada não desarma nem desnuda o freguês; e nenhuma ordem das únicas da gente procura "None": a que pede uma peça diz o uso dela',
                    f'{len(casos)} casos pelos comandos do jogo' + (f"; RUINS {len(ruins)}: {' · '.join(ruins)}" if ruins else ''), not ruins))
    return out


# ---------- CU9 OS LAÇOS DO OFÍCIO (o conserto da prata): derreter e reforjar a mesma peça; a Gota Forte na praça em falta ----------
def _laco_do_fogo(metal=40, voltas=80, tenaz=True):
    """o robô da revisão: o ferreiro da Volta ao Fogo (a Plena, mão de Mestre), com a tenaz que poupa ferro e só `metal` de metal Comum: forja a espada, derrete-a e forja de novo com o que saiu, até o
    metal acabar (ou `voltas`) → (as espadas feitas, as voltas em que o metal NÃO diminuiu, o máximo de metal acima do Comum que ele chegou a ter, o metal que sobrou)"""
    from itens import item
    PO = __import__('provas_unicas_oficio'); E, eu = PO.mundo('volta_ao_fogo', 2); p = PO.P(E); p['maestria']['forja'] = 8
    for b in list(p['carga']):
        if b.startswith('metal'): p['carga'][b] = 0
    p['carga']['metal:0'] = metal; tem = lambda: {b: int(v) for b, v in PO.P(E)['carga'].items() if b.startswith('metal') and v}; feitas = nao_caiu = acima = 0
    if tenaz: PO.aplica(E, ['item', 'nasce', item('ferramenta', 1, forma='tenaz', dono=eu, efeitos=[{'chave': 'poupa_ferro'}])])
    for _ in range(voltas):
        antes = set(E['itens']['itens']); m0 = sum(tem().values()); PO.descansa(E)
        if 'RECUSA' in PO.cmd(E, 'oficio forjar arma espada Comum'): break
        PO.ate_fechar(E, eu); nova = next((i for i in E['itens']['itens'] if i not in antes and E['itens']['itens'][i].get('tipo') == 'arma'), None)
        if nova: feitas += 1; PO.descansa(E); PO.cmd(E, f'oficio derrete {nova}')
        nao_caiu += sum(tem().values()) >= m0; acima = max(acima, sum(v for b, v in tem().items() if b != 'metal:0')); PO.vira(E)
    return feitas, nao_caiu, acima, tem()


def _fogo_da_achada(cat):
    """a espada desta categoria que ele NÃO forjou (a comprada, a achada: sem a marca do que a obra levou), derretida na Plena → {o metal que saiu}"""
    import oficio
    PO = __import__('provas_unicas_oficio'); E, eu = PO.mundo('volta_ao_fogo', 2); p = PO.P(E)
    for b in list(p['carga']):
        if b.startswith('metal'): p['carga'][b] = 0
    PO.aplica(E, ['item', 'nasce', oficio.item('arma', cat, familia='espada', dono=eu)]); PO.cmd(E, f"oficio derrete i{E['itens']['seq']:04d}")
    return {b: int(v) for b, v in PO.P(E)['carga'].items() if b.startswith('metal') and v}


def _laco_da_gota(dias, teto=True):
    """o robô da revisão: o destilador (a Plena) na capital, com a poção Rara em falta na praça: todo dia em que a conta fecha (o que a loja cobra pelas doses Incomuns contra o que paga pela Rara),
    compra as doses, ferve e vende. `teto`: com a mão de Mestre em comércio, os atributos em 100 e os nós → (a prata que fez, as gotas fervidas, o melhor dia)"""
    import mercado
    PO = __import__('provas_unicas_oficio'); c = _Cena('gota_forte', 2); l = _capital(c); c.p['moedas'] = 3000; q = U.HABS['gota_forte']['numeros']['plena']['doses_que_entram']; gotas = melhor = 0
    for x in list(c.p['carga']): c.p['carga'][x] = 0
    if teto: c.p['maestria']['comércio'] = 8; c.p['arvore'] = list(NOS_DO_TETO); c.p['atributos'].update({a: 100 for a in c.p['atributos']})
    c.E['lugares'][l]['estoque']['cura:2'] = 0             # a Rara em falta na praça: o preço dela no teto
    for _ in range(dias):
        p0 = c.p['moedas']
        if int(c.E['lugares'][l]['estoque'].get('cura:1', 0)) >= q and mercado.custa(c.E, l, 'cura:1', q, c.eu) < mercado.paga(c.E, c.eu, 'cura:2', 1):
            if recusa(mercado.comprar, c.E, c.eu, 'cura:1', q) is None and 'RECUSA' not in PO.cmd(c.E, 'alquimia gota cura Raro'): recusa(mercado.vender, c.E, c.eu, 'cura:2', 1); gotas += 1
        melhor = max(melhor, c.p['moedas'] - p0); _dorme(c)
    return c.p['moedas'] - 3000, gotas, melhor


def cu9_lacos(n):
    """(o conserto da prata) os laços do ofício que a revisão achou, tentados pelo robô: derreter e reforjar a mesma peça com a tenaz que poupa ferro; a Gota Forte com a Rara em falta"""
    PMe = __import__('provas_mercado'); out = []; dias = ESTACAO      # a estação inteira com qualquer N: num mês, um dia de sorte pesa demais na conta por dia
    with rascunho():
        ruins = []; L = []
        for tenaz in (True, False):
            feitas, nao_caiu, acima, sobra = _laco_do_fogo(tenaz=tenaz); L.append(f"{'com a tenaz que poupa ferro' if tenaz else 'sem a tenaz'}: {feitas} espadas com 40 de metal Comum, e sobrou {sobra or 'nada'}")
            if nao_caiu: ruins.append(f"{'com' if tenaz else 'sem'} a tenaz, em {nao_caiu} voltas o metal não diminuiu")
            if acima: ruins.append(f"{'com' if tenaz else 'sem'} a tenaz, o metal Comum virou {acima} de metal melhor")
            if feitas >= 80: ruins.append(f"{'com' if tenaz else 'sem'} a tenaz, o metal não acabou em 80 voltas")
        for cat in (1, 2):
            sai = _fogo_da_achada(cat); L.append(f"a espada {('Incomum', 'Rara')[cat - 1]} achada devolve {sai or 'nada'}")
            if any(M_cat >= cat for M_cat in (int(b.split(':')[1]) for b in sai)): ruins.append(f"a espada {('Incomum', 'Rara')[cat - 1]} que ele não forjou devolveu {sai}")
        out.append(('CU9 O LAÇO DA VOLTA AO FOGO: o robô que derrete e reforja a mesma espada (a Plena, mão de Mestre, com a tenaz que poupa ferro e sem ela) perde metal a cada volta, até acabar; o metal que sai é o que a obra levou, nunca melhor (a peça que nasceu acima da matéria não devolve matéria melhor); e a peça que ele não forjou devolve uma categoria abaixo da dela',
                    '; '.join(L) + (f"; RUINS: {' · '.join(ruins)}" if ruins else ''), not ruins))
        R = {t: _laco_da_gota(dias, t) for t in (True, False)}; pior = max(R.values()); ruim = pior[0] / dias > PMe.MINA_DEPOIS
        out.append((f'CU9 A GOTA FORTE NA PRAÇA EM FALTA: ao preço de tabela a gota não ganha nada (seis doses valem a de cima); com a Rara em falta na capital e a melhor mão de comércio, um dia pode fechar a favor, mas o robô que ferve todo dia em que a conta fecha, {dias} dias, não passa de {PMe.MINA_DEPOIS} de prata por dia',
                    f"com a ficha no teto: {R[True][0]:+d} de prata em {R[True][1]} gotas (o melhor dia, {R[True][2]:+d}); com a ficha de nascença: {R[False][0]:+d} em {R[False][1]} gotas (o melhor dia, {R[False][2]:+d})" + ('; É MINA' if ruim else ''), not ruim))
    return out


# ---------- CU12 A DÍVIDA COBRA ----------
def _opina_de(c, q): import gente; return gente.opiniao(c.E, q, c.eu)[0]


def cu12(n):
    """a palavra tem dia, alguém que se lembra, e cobra sozinha na virada; e a MESA diz o que se deve, e até quando"""
    import unica_gente, mercado
    casos = []; mesa = lambda c: ' '.join(quieto(unica_gente.voce, c.E))
    def caso(nome, *passos): casos.append((nome, [k for k, v in passos if not v]))
    with rascunho():
        for g in (0, 2):
            c = _Cena('fiado', g); quieto(c.manda, 'mercado', 'comprar comida 5 fiado'); x = c.p['marca']['u_deve']['L'][0]; d = f"Dia {x['ate']}"; m = x['com']; na_mesa = d in mesa(c); a = _opina_de(c, m); c.vira(x['ate'] - c.E['relogio']['dia']); antes = c.p['marca']['u_deve']['L'][0]['vencida']
            c.vira(); y = c.p['marca']['u_deve']['L'][0]; fechada = recusa(mercado.comprar, c.E, c.eu, 'comida', 1); noticia = any('fiado' in str(z) for z in (c.E['mundo'].get('noticias') or {}).values()) if isinstance(c.E['mundo'].get('noticias'), dict) else 'fiado' in json.dumps(c.E['mundo'].get('noticias'), default=str)
            caiu = _opina_de(c, m) < a; tem = c.p['moedas']; c.manda('mercado', 'pagar'); caso(f'o Fiado na {U.GRAUS[g]}', ('a mesa', na_mesa), ('não cobra antes', not antes), ('vence', y['vencida']), ('a loja fecha', fechada), ('a opinião cai', caiu), ('a notícia corre', noticia), ('paga e abre', c.p['moedas'] == tem - x['prata'] and recusa(mercado.comprar, c.E, c.eu, 'comida', 1) is None))
        c = _Cena('nome_no_caderno', 2); c.manda('fala', ['caderno', c.q, 'trazer a corda', 'dias=3']); na_mesa = 'Dia 4' in mesa(c); quem = unica_gente._moradores(c.E, c.E['gente'][c.q]['lugar'], (c.q,))[:3]; import gente; a = [gente.opiniao(c.E, z, c.q)[0] for z in quem]; c.vira(4); so = 'cumpriu ou quebrou' in ' '.join(quieto(unica_gente.so_mestre, c.E)); c.vira(8)
        caso('o Nome no Caderno', ('a mesa', na_mesa), ('o Mestre é perguntado', so), ('cobra sozinho', not c.p['marca'].get('u_caderno')), ('os que souberam lembram', all(gente.opiniao(c.E, z, c.q)[0] < b for z, b in zip(quem, a))))
        paga = calote = 0
        for s in range(12):
            c = _Cena('assinado_em_sangue', 0); c.E['relogio']['semente'] = f'{s}'; c.carga('pano', 5); c.poe(['pessoa', c.q, 'moedas', 'soma', 90]); c.manda('mercado', f'vender pano 5 sangue com={c.q}'); m = c.p['marca']['u_sangue']['L'][0]; na_mesa = f"Dia {m['ate']}" in mesa(c); tem = c.p['moedas']; c.vira(m['ate'] - 1)
            ok = not c.p['marca'].get('u_sangue'); mal = bool(c.E['gente'][c.q].get('maldicoes')); paga += c.p['moedas'] == tem + m['prata'] and not mal; calote += c.p['moedas'] == tem and mal
            if not (na_mesa and ok): break
        caso('o Contrato em Sangue', ('a mesa', na_mesa), ('fecha no dia', ok), ('paga, ou acorda com a praga', paga + calote == 12), ('paga quase sempre', paga >= 6))
        c = _Cena('encomenda_rei', 2); import caixa; quieto(unica.usa, c.E, c.eu, 'encomenda_rei'); quieto(caixa.responde, c.E, list(c.E['mundo']['caixa'])[-1], 'a'); m = c.p['marca']['u_obra']['L'][0]; na_mesa = f"Dia {m['ate']}" in mesa(c); f0 = c.p.get('fama', 0); a = _opina_de(c, m['de']); c.vira(m['ate'])
        caso('a Encomenda do Rei', ('a mesa', na_mesa), ('vence', not c.p['marca'].get('u_obra')), ('o senhor lembra', _opina_de(c, m['de']) < a))
        c = _Cena('vendido_no_mato', 1); c.manda('mercado', f'palavra javali com={c.q}'); m = c.p['marca']['u_trato']; na_mesa = f"Dia {m['ate']}" in mesa(c); a = _opina_de(c, c.q); c.vira(m['ate']); caso('a caça prometida', ('a mesa', na_mesa), ('vence', not c.p['marca'].get('u_trato')), ('o freguês lembra', _opina_de(c, c.q) < a))
        c = _Cena('papel_prata', 0); c.carga('metal:0', 30); l = next(y for _, y in unica_gente._perto(c.E, c.p['lugar']) if mercado.tem_mercado(c.E, y)); c.manda('mercado', f'vender metal:0 4 papel={l}'); m = c.p['marca']['u_papel']; na_mesa = f"Dia {m['ate']}" in mesa(c); c.vira(m['ate']); caso('o Papel que Vale Prata', ('a mesa', na_mesa), ('vence e é papel', not c.p['marca'].get('u_papel')))
        c = _Cena('quanto_te_pagam', 2); c.q = min((q for q in c.todos if c.E['gente'][q].get('papel') not in ('senhor', 'nobre', 'capitão')), key=lambda q: c.E['gente'][q]['moedas']); c.manda('fala', f'compra {c.q}'); caso('o favor comprado', ('a mesa', 'lhe deve um favor' in mesa(c)))
    ruins = [f"{k}: {', '.join(v)}" for k, v in casos if v]
    return [('CU12 A DÍVIDA COBRA: a palavra tem dia, está na MESA, alguém se lembra, e na virada cobra sozinha (o fiado, o caderno, o contrato em sangue, a encomenda, a caça prometida, o papel, o favor)', f'{len(casos) - len(ruins)} de {len(casos)} casos' + (f"; RUINS: {' · '.join(ruins)}" if ruins else ''), not ruins)]


# ---------- CU13 A CURA E A FALA: o peso fica, e ninguém compra o sim ----------
CURA_USO = {'mao_firme_p': 'reino', 'tala_de_ferro': 'tala', 'segunda_pele': 'pele', 'ponto_escrito': 'ponto', 'febre_na_pedra': 'pedra', 'paga_quando_sarar': 'sem_cobrar'}      # as que entram na ordem de tratar


def _dias_da_ferida(k, g):
    """a ferida GRAVE de outro, com quem trata (mão de Treinado) todo dia, e a única sempre que o limite deixa: em quantos dias sara (o teto da conta: 40)"""
    import ato, magia_mundo
    c = _Cena(k or 'fiado', g); c.p['maestria']['cura'] = 4; c.fere(grave=True)
    if not k: c.p['classe'].update(chave='malhador', P=[], ps=[])
    for d in range(40):
        if not c.E['gente'][c.q]['feridas'] or c.E['gente'][c.q]['estado'] != 'vivo': return d
        c.p['carga']['remédio'] = 9; c.p['moedas'] = 5000; c.p.pop('mana', None); L = {'emplastro_mascado': ('cura', f'emplastro {c.q}'), 'costura_em_pe': ('cura', f'costura {c.q}'), 'mal_em_mim': ('magia_mundo', f'mal {c.q}'), 'ferida_repartida': ('magia_mundo', f'reparte {c.q} com={c.eu}'),
             'vela_pelo_doente': ('magia_mundo', f'vela {c.q}'), 'cadeira_da_cama': ('habilidade', f'cadeira {c.q}')}
        for o in ([('magia_mundo', f'tratar {c.q} {CURA_USO[k]}')] if k in CURA_USO else [L[k]] if k in L else []) + [None]:
            if not c.E['gente'][c.q]['feridas']: break
            foto = c.E
            try: c.manda(*o) if o else quieto(magia_mundo.tratar, c.E, c.eu, c.q)
            except SystemExit: pass
        for q in (c.eu, c.q): c.E['gente'][q]['corpo'].update({m: 0 for m in c.E['gente'][q]['corpo']})
        b = c.E['relogio']['bloco']; quieto(ato.passa, c.E, c.eu, 6 - b if b < 6 else 6, 'esperar', esforco='leve')
    return 40


def cu13(n):
    import re
    ruins = []; linhas = []; graus = (0, 1, 2) if n >= 300 else (0, 2)
    with rascunho():
        base = _dias_da_ferida(None, 0)
        for k in list(CURA_USO) + ['emplastro_mascado', 'costura_em_pe', 'mal_em_mim', 'ferida_repartida', 'vela_pelo_doente', 'cadeira_da_cama', 'mao_firme', 'cha_cama']:
            v = [_dias_da_ferida(k, g) for g in graus]; linhas.append(f"{k} {'/'.join(map(str, v))}"); min(v) < max(2, base / 2) and ruins.append(f'{k}: {v} dias (a sem única: {base})')
        F = {'nada': '', 'outra_cara': ' cara=Zé', 'letra_miuda': ' miuda', 'quanto_te_pagam': '', 'ler_o_bolso': '', 'copo_batizado': '', 'moeda_de_esmola': '', 'cara_briga': '', 'ps_voz_tropa': '', 'ps_nome_abre': '', 'pecado_contado': ''}; antes = {'ler_o_bolso': lambda c: c.manda('fala', f'le {c.q}'), 'copo_batizado': lambda c: c.manda('manha', f'copo {c.q}'), 'moeda_de_esmola': _cenas_gente()['moeda_de_esmola'][2]}; falas = []; b = {}
        for k, op in F.items():
            for vontade in (50, 90):
                import fala
                c = _Cena(k if k != 'nada' else 'fiado', 2); c.p['atributos'].update({a: 50 for a in c.p['atributos']}, Vontade=vontade); c.p['fama'] = 0
                if k in antes: antes[k](c)
                p = {}
                for deg in ('medio', 'grande'):
                    t = c.manda('fala', f'conta {c.q} {deg}{op}') if op else fala.diz_conta(c.E, fala.conta(c.E, c.eu, c.q, deg)); p[deg] = int(re.search(r'passa (\d+)%', t).group(1))
                b.setdefault(vontade, p); falas.append(f"{k} {p['medio']}/{p['grande']}" + (' (V 90)' if vontade == 90 else ''))
                if p['grande'] > max(95, b[vontade]['grande']) or vontade == 50 and p['grande'] > 60: ruins.append(f"{k}, Vontade {vontade}: o pedido grande passa {p['grande']}%")
    return [('CU13 A CURA E A FALA: com a única de cura usada todo dia, a ferida grave ainda leva pelo menos metade dos dias que leva com o tratamento de todo dia (e nunca sara no mesmo dia); e nenhuma única de fala garante o sim (o pedido grande passa no máximo 60% a quem tem Vontade 50; e a única nunca leva ninguém acima de 95%)',
             f"dias da grave, sem única {base}: {', '.join(linhas)} · a fala na Plena (médio/grande, %): {', '.join(falas)}" + (f"; RUINS: {' · '.join(ruins)}" if ruins else ''), not ruins)]


# ---------- CU14 O QUE SE LEVA À LUTA AGE LÁ, E AS NOVE DA GENTE NA LUTA ----------
def _briga(c, ordens=('atacar',), com=(), B=None, mexe=None, inicio='perto', seed=1, rod=40, de=None, olha=None):
    """uma luta de verdade, pela porta do ato: devolve o que a mesa leu (a abertura com ela); `mexe` põe a cena no número antes da primeira rodada"""
    import ato, estado, luta
    luta.semente(seed); d = os.path.join(estado.pasta(), 'lutas'); os.makedirs(d, exist_ok=True); a = os.path.join(d, 't_cenario.json'); b = os.path.join(d, 't_luta.json')
    B = B or [dict(nome=x, nivel=3, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum'])) for x in ('Rufo', 'Tato')]
    json.dump(dict(inicio=inicio, A=[dict(id=c.eu, controla=True)] + [dict(id=x) for x in com], B=B), open(a, 'w')); out = [quieto(ato.luta_nova, c.E, a, b)]; g = c.E['turno']['lutas'][-1]['arq']; nome = de or c.p['nome']
    if mexe: S = json.load(open(estado.arq_abre(g))); mexe({f['nome']: f for f in S['L']}, S); json.dump(S, open(estado.arq_abre(g), 'w'))
    for i in range(rod):
        if out[-1].find('VOLTOU AO ESTADO') >= 0 or 'FIM:' in out[-1]: break
        try: out.append(quieto(ato.luta_roda, c.E, estado.arq_abre(g), [f'{nome}: {ordens[i] if i < len(ordens) else "atacar"}']))
        except SystemExit as e: out.append(f'(recusa) {e}'); out.append(quieto(ato.luta_roda, c.E, estado.arq_abre(g), []))
    if olha is not None: olha.update({f['nome']: f for f in json.load(open(estado.arq_abre(g)))['L']})      # como cada um ficou
    return '\n'.join(out)


def _acha(faz, serve, vezes=12):
    """a mesma cena em outras sementes, até o dado dar a ocasião (o golpe pegar, o teste falhar)"""
    t = ''
    for s in range(1, vezes + 1):
        c, t = faz(s)
        if serve(c, t): return c, t
    return c, t


def _num(k, g): return U.HABS[k]['numeros'][U.GRAUS[g]]


def cu14(n):
    casos = []; caso = lambda nome, *ps: casos.append((nome, [k for k, v in ps if not v])); um = [dict(nome='Rufo', nivel=2, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))]; import unica_gente
    olha = lambda c, q=None: {k: v for k, v in c.E['gente'][q or c.eu]['marca'].items() if k.startswith('u_') and v}
    with rascunho():
        for g in (0, 2):
            dg = U.GRAUS[g]
            def boca(s): c = _Cena('palavra_na_boca', g); c.manda('magia_mundo', 'guarda seta'); return c, _briga(c, ('fazer solta em Rufo',), seed=s)
            c, t = _acha(boca, lambda c, t: 'u_boca' not in olha(c), 6 if ('palavra_na_boca', 'luta') in unica.FEITAS else 1); caso(f'a palavra na boca, {dg}', ('entra', 'na boca' in t), ('sai', ('palavra_na_boca', 'luta') not in unica.FEITAS or 'u_boca' not in olha(c)))      # (soltar na luta é ordem da parte da luta)
            def pele(s): c = _Cena('runa_pele', g); c.manda('encanto', f'pele {c.q} seta'); return c, _briga(c, ('usar runa',), com=[c.q], de=c.E['gente'][c.q]['nome'], inicio='longe', seed=s)
            c, t = _acha(pele, lambda c, t: 'u_runa' not in olha(c, c.q)); caso(f'a runa na pele, {dg}', ('entra', 'na pele' in t), ('solta uma vez, e apaga', 'u_runa' not in olha(c, c.q)))
            def giz(s): c = _Cena('risco_giz', g); c.manda('encanto', f'giz {c.usa_arma()} brasa'); return c, _briga(c, seed=s)
            c, t = _acha(giz, lambda c, t: 'giz' in t.split('RODADA 1', 1)[-1]); caso(f'o risco de giz, {dg}', ('entra', 'o giz de brasa' in t), ('queima', 'giz' in t.split('RODADA 1', 1)[-1]), ('apaga', 'u_giz' not in olha(c)))
            def faixa(s): c = _Cena('faixa_vespera', g); c.manda('habilidade', f'faixa {c.eu}'); return c, _briga(c, mexe=lambda L, S: L[c.p['nome']].update(sangra=[6, 4]), seed=s)
            c, t = _acha(faixa, lambda c, t: 'segura o sangue' in t and c.p['estado'] == 'vivo'); caso(f'a faixa da véspera, {dg}', ('entra', 'as juntas atadas' in t), ('fecha', 'segura o sangue' in t), ('gasta', olha(c).get('u_faixa', {}).get('fecha_filete', 0) < _num('faixa_vespera', g)['fecha_filete']))
            c = _Cena('caldo_grosso', g); c.manda('habilidade', f'caldo {c.eu}'); viu = {}; t = _briga(c, mexe=lambda L, S: viu.update(L[c.p['nome']]), rod=1); caso(f'o caldo grosso, {dg}', ('coragem', viu['coragem'] > 0 and 'de coragem' in t))
            c = _Cena('santo_de_pau', g); c.manda('encanto', f'santo {c.eu}'); t = _briga(c, B=[dict(nome='Bruxo', nivel=5, molde='mago', feiticos=['seta'], veste=dict(foco=['cajado', 'Comum']))], inicio='longe', seed=4); caso(f'o santo de pau, {dg}', ('entra', 'o santo de pau' in t), ('racha', 'u_santo' not in olha(c)))
            for k in ('ponto_escrito', 'tala_de_ferro', 'mao_firme_p'):
                c0 = _Cena('fiado', 0); c0.fere(c0.eu, grave=True); sem = {}; _briga(c0, mexe=lambda L, S: sem.update(L[c0.p['nome']]), rod=1); c = _Cena(k, g); c.fere(c.eu, grave=True); c.manda('magia_mundo', f'tratar {c.eu} {CURA_USO[k]}'); tem = {}; t = _briga(c, mexe=lambda L, S: tem.update(L[c.p['nome']]), rod=1)
                m = tem['arma']['acerto'] - sem['arma']['acerto']; v = _num(k, g).get('pena_da_ferida', 1); caso(f'{k}, {dg}: o braço ferido pesa menos', (f'{m:+g} no acerto (a pena é {v:g})', m > 0 if v < 1 else m == 0), ('não some', m <= 4))
            c = _Cena('pedra_de_tropeco', g); c.manda('encanto', 'tropeco seta'); t = _briga(c, seed=4, rod=1); caso(f'a pedra de tropeço, {dg}', ('estala no primeiro', 'estala debaixo de' in t.split('RODADA 0')[0]), ('gasta', not olha(c).get('u_tropeco') or c.E['turno']['lutas'][-1]['fim'] is None))
            c = _Cena('o_clique', g); c.poe(unica_gente._poe(c.eu, 'arma_guardada', dict(tipo='lâmina', cat=1, dia=1))); t = _briga(c, seed=4); caso(f'o clique, {dg}', ('estala no primeiro', 'solta o fio da armadilha' in t), ('gasta', 'u_arma_guardada' not in olha(c)))
            c = _Cena('sono_no_pano', g); c.poe(unica_gente._poe(c.eu, 'pano', dict(lugar=unica_gente._aqui_mesmo(c.E, c.eu), ate=99))); t = _briga(c, seed=4); caso(f'o sono no pano, {dg}', ('um dorme', 'dorme, com o pano na cara' in t), ('só acorda com pancada', 'ACORDA' in t), ('gasta', 'u_pano' not in olha(c)))
            c = _Cena('sono_pedra', g, 'estrada'); c.poe(unica_gente._poe(c.eu, 'pedra', dict(ate=c.estado.agora(c.E) + 3, surpreso=1))); t = _briga(c, rod=2); caso(f'o sono de pedra, {dg}: o preço', ('perde o primeiro turno', 'perde o primeiro turno' in t))
            def cova(s):
                import luta, viagem
                luta.semente(s); c = _Cena('cova_de_lobo', g, 'estrada'); num = _num('cova_de_lobo', g); v = dict(c.p['marca']['viagem']); v.update(fase='encontro', encontro=dict(tipo='bando', n=3, nivel=5, taxa=11, viu='eles', escuro=False, cova=dict(n=num['presos'], turnos=num['turnos'], cd=num['cd'], teste=num['teste'])))
                c.poe(['pessoa', c.eu, 'marca.viagem', 'poe', v]); return c, quieto(viagem.atacar, c.E, c.eu, 'perto')
            c, t = _acha(cova, lambda c, t: 'cai na cova' in t); caso(f'a cova de lobo, {dg}', ('testa', t.count('a cova: ') == _num('cova_de_lobo', g)['presos']), ('cai quem falha', 'cai na cova' in t))
            c = _Cena('marca_mae', g); i = c.usa_arma(); (c.E['itens']['itens'][i].get('encantos') or c.poe(['item', i, 'encanto', 'grava', dict(feitico='seta', grau=1, por=c.eu)])); c.manda('encanto', ['mae', i, 'Aurora']); c.E['itens']['itens'][i]['encantos'][0]['carregado'] = True; t = _briga(c, ('usar arma', 'usar arma'), inicio='longe', seed=4); caso(f'a Marca-Mãe, {dg}', ('solta duas vezes', t.count('encanto') >= 2 and '(recusa)' not in t))
            # as nove da gente que se usam na luta
            def tripa(s): c = _Cena('linha_tripa', g); q = c.E['gente'][c.q]['nome']; return c, _briga(c, (f'fazer tripa em {q}',), com=[c.q], B=um, mexe=lambda L, S: (L[q].update(pv=60, sangra=[9, 4]), L[c.p['nome']].update(x=L[q]['x'], uni_fresco=[0, 60])), seed=s)
            c, t = _acha(tripa, lambda c, t: 'TRIPA em' in t); caso(f'a linha de tripa, {dg}', ('fecha', 'TRIPA em' in t))
            def hoje(s): c = _Cena('hoje_nao', g); c.poe(['pessoa', c.q, 'pv', 'soma', -(c.E['gente'][c.q]['pv'] - 8)]); return c, _briga(c, ('folego', 'folego'), com=[c.q], seed=s)
            c, t = _acha(hoje, lambda c, t: 'HOJE N' in t.upper()); caso(f'o Hoje Não, {dg}', ('segura quem cai', 'HOJE N' in t.upper()))
            def conta(s): c = _Cena('vai_conta', g); return c, _briga(c, ('fazer vai em Rufo', 'fazer vai em Tato'), mexe=lambda L, S: (L['Rufo'].update(pv=20), L['Tato'].update(pv=12)), seed=s)
            c, t = _acha(conta, lambda c, t: 'VAI EMBORA' in t); m = (olha(c).get('u_soltos') or {}).get('L') or [{}]; caso(f'o Vai e Conta, {dg}', ('ele vai', 'VAI EMBORA' in t), ('e deve', bool(m[0]) or not _num('vai_conta', g).get('verdades')), ('e conta', not m[0] or 'verdade' in c.manda('fala', ['verdade', m[0]['nome'], 'quem mandou?']).lower()))
            def paga(s): c = _Cena('quanto_te_pagam', g); return c, _briga(c, ('fazer bolsa em Rufo',), seed=s)
            c, t = _acha(paga, lambda c, t: 'Rufo pega a prata e sai da luta' in t); caso(f'o Quanto Te Pagam, {dg}', ('ele larga a luta', 'Rufo pega a prata e sai da luta' in t), ('e a prata saiu', c.p['moedas'] < 5000))
            c = _Cena('ja_tive', g); t = _briga(c, ('fazer passa em Rufo',), mexe=lambda L, S: L[c.p['nome']].update(veneno=[9, 3], sangra=[8, 4], x=L['Rufo']['x'] - 1), seed=2); caso(f'o Já Tive, {dg}', ('passa', 'passa' in t.split('RODADA 1', 1)[-1] and '(recusa)' not in t))
            for mal, poe_, some in (('o veneno', dict(veneno=[9, 3]), lambda e: not e['veneno']), ('o sangue', dict(sangra=[9, 4]), lambda e: not e['sangra']), ('o medo', dict(abalado=True), lambda e: not e['abalado'])):
                c = _Cena('mal_em_mim', g); q = c.E['gente'][c.q]['nome']; eu = c.p['nome']; viu = {}; t = _briga(c, (f'fazer mal em {q}',), com=[c.q], B=um, inicio='longe', mexe=lambda L, S: L[q].update(poe_), rod=1, olha=viu); v = _num('mal_em_mim', g)['divide']; fica = [x for x in t.split('\n') if 'O MAL EM MIM' in x]
                caso(f'o Mal em Mim, {dg}: {mal}', ('puxa', bool(fica) and some(viu[q])), ('e fica com a parte', bool(fica) and (mal == 'o medo' or f'{max(1, round(9 * v))} por' in fica[0])))
            c = _Cena('mal_em_mim', g); c.p['carga']['água benta'] = 1; eu = c.p['nome']; t = _briga(c, (f'fazer mal em {eu}',), B=um, inicio='longe', mexe=lambda L, S: L[eu].update(veneno=[9, 3])); caso(f'o Mal em Mim, {dg}: o dele, na água benta', ('some', 'passa para a água benta' in t), ('e gasta', not c.p['carga'].get('água benta') or c.p['estado'] != 'vivo'))
            c = _Cena('costura_em_pe', g); c.fere(grave=True); c.p['carga']['remédio'] = 2; q = c.E['gente'][c.q]['nome']; antes = {}; viu = {}; t = _briga(c, (f'fazer costura em {q}',), com=[c.q], B=um, inicio='longe', mexe=lambda L, S: (antes.update(L[q]), antes.update(ac=L[q]['arma']['acerto'])), rod=1, olha=viu); ali = viu[q]['arma']['acerto'] - antes['ac']
            caso(f'a Costura em Pé, {dg}', ('cala a parte do degrau', ali == (4 if g == 2 else 2)), ('a ferida fica', viu[q]['feridas'][:1] == [['braços', True]]))
            def atras(s): c = _Cena('ja_estava_atras', g); return c, _briga(c, ('fazer atras em Rufo',), com=[c.q], B=um, seed=s, rod=4)
            c, t = _acha(atras, lambda c, t: 'pelas costas: +' in t); r1 = t.split('RODADA 1', 1)[-1].split('RODADA 2 —', 1)[0]; caso(f'Já Estava Atrás, {dg}', ('ninguém o acha', 'Ninguém do outro lado contou' in t and f"golpeia {c.p['nome']}" not in r1), ('não age', f"  {c.p['nome']} golpeia" not in r1), ('bate por trás', 'JÁ ESTAVA ATRÁS' in t and 'pelas costas: +' in t))
            c = _Cena('bebe_do_meu', g); q = c.E['gente'][c.q]['nome']; eu = c.p['nome']; viu = {}; t = _briga(c, (f'fazer sangue em {q}',), com=[c.q], B=um, inicio='longe', mexe=lambda L, S: (L[q].update(pv=20),), rod=1, olha=viu); caso(f'Bebe do Meu, {dg}', ('passa', 'BEBE DO MEU em' in t), ('um por um', viu[q]['pv'] - 20 == 121 - viu[eu]['pv'] > 0))
            c = _Cena('bebe_do_meu', g); eu = c.p['nome']; viu = {}; t = _briga(c, ('fazer sangue si',), B=um, inicio='longe', mexe=lambda L, S: L[eu].update(fol=2), rod=1, olha=viu); caso(f'Bebe do Meu, {dg}: si', ('fôlego por PV', 'bebe do próprio pulso' in t))
    import luta; luta.D = luta.Dados()                      # (a semente era só da prova)
    ruins = [f"{k}: {', '.join(v)}" for k, v in casos if v]
    return [('CU14 O QUE SE LEVA À LUTA AGE LÁ (o giz, a runa, a palavra na boca, a faixa, o caldo, o santo, a tala, o tropeço, o clique, o pano, a cova, a Marca-Mãe; e o preço do sono de pedra), e as nove da gente que se usam na luta fazem o que dizem', f'{len(casos) - len(ruins)} de {len(casos)} casos em 2 degraus' + (f"; RUINS: {' · '.join(ruins)}" if ruins else ''), not ruins)]


# ---------- CU15 A GENTE DO MUNDO ----------
def cu15(n):
    """quem não é o personagem usa a única sem ordem, pela régua do degrau: o curandeiro, o mercador, o ladrão; o personagem não ganha essa régua, e a prata do mundo não muda"""
    import unica_gente, mercado, magia_mundo, gente
    casos = []; caso = lambda nm, *fs: casos.append((nm, [q for q, ok in fs if not ok])); R_ = unica_gente.DO_MUNDO
    def cena(k, g, quem='q'):                               # a mesma cena, com a única em outra pessoa: o personagem fica com a classe sem nada
        c = _Cena(k, g if g is not None else 0); cl = dict(c.p['classe']); c.p['classe'] = dict(cl, chave='malhador', nome='o Malhador', rar='Comum', P=[], ps=[]); q = getattr(c, quem) if isinstance(quem, str) else quem(c)
        c.E['gente'][q]['classe'] = cl if g is not None else None; g is None and c.E['gente'][q].pop('classe'); c.z = q; return c
    with rascunho():
        def trata(g):
            c = cena('emplastro_mascado', g); b = c.E['gente'][c.z]; b['maestria'] = dict(b.get('maestria') or {}, cura=4); b['moedas'] = 100; b['carga'] = dict(b.get('carga') or {}, **{'remédio': 5}); c.fere(c.eu, grave=True); t = quieto(magia_mundo.tratar, c.E, c.z, c.eu)
            return c.p['feridas'][0]['repouso'], c, t
        r0 = trata(None)[0]
        import fala
        dono = lambda c: fala.mercador(c.E, c.p['lugar']) or c.q
        def balcao(g): c = cena('fiado', g, dono); return mercado.compra_vezes(c.E, c.eu), mercado.parte_de(c.E, c.eu), mercado.parte_de(c.E, c.q2 if c.q2 != c.z else c.q), c
        b0 = balcao(None)
        for g in (0, 1, 2):
            dg = U.GRAUS[g]; r, c, t = trata(g); caso(f'o curandeiro, {dg}', ('dá mais repouso: a régua e o Chá de Cama', abs(r - r0 - R_['cura'][g] - (cha := _num('cha_cama', g)['repouso_dias'])) < 0.06), ('a mesa diz quanto', f"({unica_gente._virg(R_['cura'][g] + cha)} a mais pela mão de quem trata)" in str(t)))
            caso(f'a febre, {dg}', ('o lugar com curandeiro segura parte', unica_gente.poupa(c.E, c.p['lugar']) >= R_['febre'][g]))
            b = balcao(g); caso(f'o mercador, {dg}', ('a compra sobe', abs(b[0] - b0[0] - R_['balcao'][g]) < 1e-6), ('a venda desce', abs(b0[1] - b[1] - R_['balcao'][g]) < 1e-6), ('só contra o personagem', b[2] == b0[2]))
            c = b[3]; p0 = mercado.prata_do_mundo(c.E); m0 = c.E['gente'][c.z]['moedas']; quieto(gente._q_lucra, c.E, c.z, c.E['gente'][c.z], random.Random(5)); x = c.E['gente'][c.z]['moedas'] - m0
            c = cena('fiado', None, dono); m0 = c.E['gente'][c.z]['moedas']; quieto(gente._q_lucra, c.E, c.z, c.E['gente'][c.z], random.Random(5)); caso(f'os negócios da semana, {dg}', ('ganha mais', x - (c.E['gente'][c.z]['moedas'] - m0) == R_['lucra'][g]), ('e sai do lugar', mercado.prata_do_mundo(b[3].E) == p0))
            c = cena('casaco_vazio', g); caso(f'o ladrão, {dg}', ('escapa da guarda', abs(unica_gente.escapa(c.E, c.z) - (1 - R_['escapa'][g])) < 1e-9), ('o personagem não', unica_gente.escapa(c.E, c.eu) == 1))
            c = _Cena('fiado', g); caso(f'o personagem mercador, {dg}', ('não ganha a régua do mundo', unica_gente.lucra(c.E, c.eu) == 0 and unica_gente.dele(c.E, c.eu, 'preço') is None))
        c = cena('emplastro_mascado', 1); nome = U.HABS['emplastro_mascado']['nome']; b = c.E['gente'][c.z]
        for k in ('conhece', 'conhecido', 'viu'): b.pop(k, None)
        diz = {}
        v = gente._conhecido
        try:
            for sabe in (True, False): gente._conhecido = lambda E, p, s=sabe: s; diz[sabe] = unica_gente._nome_dela(c.E, c.z, 'cura')
            gente._conhecido = lambda E, p: True; b['classe'] = dict(b['classe'], chave='S:' + b['classe']['chave']); diz['secreta'] = unica_gente._nome_dela(c.E, c.z, 'cura')
        finally: gente._conhecido = v
        caso('o nome dela na mesa', ('quem se conhece, sim', nome in diz[True]), ('quem não, não', not diz[False]), ('a Secreta, nunca', not diz['secreta']))
        import teste, manha
        c = _Cena('emplastro_mascado', 1); c.fere(grave=True); caso('o Chá de Cama na conta', ('pelo nome', '(o Chá de Cama +' in quieto(magia_mundo.tratar, c.E, c.eu, c.q)))
        c = _Cena('emplastro_mascado', 1); c.fere(c.eu, pv=30); g = c.E['gente']; g['eu_2'] = copy.deepcopy(g['eu']); g['eu'].update(estado='morto', jogador=False, morte=dict(dia=1)); c.eu = 'eu_2'      # (a equipe, o jogador de ofício) quem nasceu depois do primeiro
        try: t = c.manda('cura', 'emplastro eu')
        except SystemExit as e: t = str(e)
        caso('`cura.py emplastro eu`', (f'eu é o personagem de hoje, e não o morto ("{t[:60]}")', 'na ferida de' in t and c.p['feridas'][0]['repouso'] > 0))
        c = _Cena('casaco_vazio', 1, 'masmorra'); caso('a Mão no Bolso na conta', ('pelo nome', 'com a Mão no Bolso +' in teste.diz(c.E, manha.testa(c.E, c.eu, 'achar', cat=1))))
        c = _Cena('quem_da_mais', 1); caso('a Boca de Praça na conta', ('pelo nome', '(a Boca de Praça +' in quieto(mercado.vender_peca, c.E, c.eu, c.peca('arma', 1))['texto']))
    ruins = [f"{k}: {', '.join(v)}" for k, v in casos if v]
    return [('CU15 A GENTE DO MUNDO USA AS SUAS: o curandeiro adianta o repouso e segura a febre, o mercador puxa o balcão só contra o personagem e lucra do lugar, o ladrão escapa da guarda, pela régua do degrau; o personagem não a ganha; e o nome só vai à mesa de quem ele conhece. E a passiva do personagem está na conta pelo nome', f'{len(casos) - len(ruins)} de {len(casos)} casos' + (f"; RUINS: {' · '.join(ruins[:8])}" if ruins else ''), not ruins)]


BANCO = (('CU1', cu1), ('CU2', cu2), ('CU3', cu3), ('CU4', cu4), ('CU5', cu5), ('CU7', _oficio('cu7')), ('CU8', _oficio('cu8')), ('CU9', lambda n: _oficio('cu9')(n) + cu9_lacos(n)), ('CU10', cu10), ('CU11', lambda n: cu11(n) + cu11_lacos(n)), ('CU12', cu12), ('CU13', cu13), ('CU14', cu14), ('CU15', cu15), ('LU1', lu1), ('LU2', lu2), ('LU3', lu3), ('LU4', lu4), ('CL-TEXTO', cl_texto))


def provas(n, so=None): return [r for k, f in BANCO if not so or k in so for r in f(n)]


def main():
    a = sys.argv[1:]
    if a and a[0] == 'falta':
        F = [x for x in falta() if len(a) < 2 or x[0] == a[1]]; print('\n'.join(f'{d} · {k} ({nm}): {q}' for d, k, nm, q in F) or 'nada falta'); return not F
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if x.isdigit()]; n = int(pos[0]) if pos else 300; so = op['so'].split(',') if op.get('so') else None
    print(f'BANCO DAS HABILIDADES ÚNICAS (a etapa 310, a parte 10: CU1 a CU5, as do ofício CU7 a CU9, as da luta LU1 a LU4, a CL-TEXTO) · N = {n}\n', flush=True); res = []
    for k, f in BANCO:
        if so and k not in so: continue
        for r in f(n): res.append(r); print(f"  {'passa' if r[2] else 'FALHA'}  {r[0]}: {r[1]}", flush=True)
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} metas passam.')
    return all(p for _, _, p in res)


if __name__ == '__main__': sys.exit(0 if main() else 1)
