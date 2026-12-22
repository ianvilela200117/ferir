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
             f"{casos} ordens ({semacao} sem gastar ação); {len(ruins)} erradas{': ' + '; '.join(ruins[:6]) if ruins else ''}", not ruins)]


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


BANCO = (('CU1', cu1), ('CU2', cu2), ('CU3', cu3), ('CU4', cu4), ('CU5', cu5), ('CU7', _oficio('cu7')), ('CU8', _oficio('cu8')), ('CU9', _oficio('cu9')), ('LU1', lu1), ('LU2', lu2), ('LU3', lu3), ('LU4', lu4), ('CL-TEXTO', cl_texto))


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
