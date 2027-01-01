#!/usr/bin/env python3
"""provas_cena.py: a prova da CENA (área 11, parte 1): o chão que se usa, a Lei do Olho, a beira, a porta, a ponte, o teto do dano, o mundo, os comandos.
Uso: python3 provas_cena.py          (a prova)
     python3 provas_cena.py grade    (a tabela de força, devagar: cada coisa usada por um lado só, 1x1 e 3x3)
Nada é gravado no save: o mundo é gerado numa pasta temporária."""
import sys, os, io, json, random, tempfile, contextlib, copy
_TMP = tempfile.TemporaryDirectory(prefix='provas_cena_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
import ganchos as G
G.carrega(); G.registra_banco()
import luta as L, estado, gera, etapa_variedade
from provas import _g
import cena, indole, cena_fala

RES = {}


def diz(nome, ok, mais=''):
    RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' and not ok else ''), flush=True)


def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as b:
        try: r = fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)
    return b.getvalue() if r is None or r is True else r


def banco(n=1, s=1, inicio='perto', coisas=(), var=True, **k):
    L.semente(s)
    S = L.nova([_g(f'A{i}') for i in range(n)], [_g(f'B{i}') for i in range(n)], var=var, quieto=True, inicio=inicio, **k)
    if coisas: cena.poe(S, list(coisas))
    return S


INI = ('perto', 'colado', 'longe')


PASSIVAS = ('vao', 'atoleiro')      # nelas não se mexe: o lado que as "usa" é o que sabe empurrar (martelo e o Empurrão), contra ele mesmo sem a coisa


def aperto(S, k):
    """a hora em que a coisa serve, igual com ela e sem ela: a água só apaga quem arde; o sino de vila chama a guarda; quem corre ao altar já está ferido"""
    if k == 'agua':
        for f in S['L']: L._filete(S, f, max(1, f['pvmax'] // 20), 4, 'fogo', soma=False)
    if k == 'altar':
        for f in S['L'][:1] + [f for f in S['L'] if f['lado'] == 'B'][:1]: f['pv'] = int(.45 * f['pvmax'])


def taxa(n, k, N, xs=(1, 2, 3, 0), base=1000, m=None, com=True):
    """pares de lutas, os lados trocados: (% de vitória de quem usa, taxa de impasse, os que a ponte separou, % das lutas em que se usou, a % só de quando quem usa é o lado de lá). `m`: quantos são os outros"""
    t = [0.0, 0.0]; imp = 0; longe = 0; usou = 0
    for s in range(N):
        for swap in (0, 1):
            na, nb = (n, m or n) if swap == 0 else (m or n, n); L.semente(base + s); eu = 'AB'[swap]
            def faz(lado, q): return [_g(f'{lado}{i}', **(dict(familia='martelo', habilidades=dict(empurrao=3)) if k in PASSIVAS and lado == eu else {})) for i in range(q)]
            S = L.nova(faz('A', na), faz('B', nb), var=True, quieto=True, inicio=INI[s % 3])
            if k: aperto(S, k)
            if k and com:
                cena.poe(S, [f'{k}@{xs[s % len(xs)]}']); S['cena_usos'] = {'A': 0, 'B': 0}; S['cena_usos']['AB'[1 - swap]] = 9
                if k == 'sino': S['sino'] = dict(t='guarda', n=12)
            L.corre(S); w = 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5; w = w if swap == 0 else 1 - w
            t[swap] += w; usou += bool(S.get('sabe_cena'))
            if S['fim'] == 'impasse': longe += S.get('acordo') == 'longe'; imp += S.get('acordo') != 'longe'
    return round(50 * sum(t) / N, 1), imp, longe, round(50 * usou / N), round(100 * t[1] / N, 1)


CASOS = ((1, 1), (3, 3), (1, 2), (2, 3))


def grade(N=200, ks=None, casos=CASOS):
    """as DEZESSEIS coisas, cada uma usada por um lado só (ora o de cá, ora o de lá). A POLÍTICA DE USO é a do robô (`cena.usa_robo`), a mesma dos dois lados: o que fere, quando rende mais de 0,6 de golpe médio;
    a ponte, com um deles em cima ou perdendo, com o vão no meio; a porta, para deixar de fora mais deles do que ficam dentro; o sino, perdendo; o altar, ferido, com um amigo que lute; a água, em chamas; a beira e o lamaçal, pelo empurrão"""
    from multiprocessing import Pool
    J = [(n, m, k, com, N) for n, m in casos for k in ks or cena.TC.COISA for com in ((False, True) if k in PASSIVAS + ('agua', 'altar') else (True,))] + [(n, m, None, True, N) for n, m in casos]
    with Pool(3) as p: R = dict(zip([j[:4] for j in J], p.map(_celula, J, 1)))
    out = {}
    for n, m in casos:
        for k in ks or cena.TC.COISA:
            b = R.get((n, m, k, False)) or R[n, m, None, True]; r = R[n, m, k, True]; out[n, m, k] = d = round(r[0] - b[0], 1)
            print(f"  {n}x{m} {k:<9} {b[0]:5.1f} -> {r[0]:5.1f} ({d:+.1f}); o lado de lá {r[4] - b[4]:+.1f}; usada em {r[3]}%" + (f"; separou {r[2]}" if r[2] else '') + ('   ACIMA DO TETO' if d > 8 + 100 / (2 * N) ** .5 else ''), flush=True)
    return out


def _celula(j): n, m, k, com, N = j; return taxa(n, k, N, m=m, com=com)


def prova():
    # CN0: os nomes
    falta = [n for n in ('poe coisa na do_lugar lid_de atras separa veda tapa barrado preve pega peso mexe usa_robo sem_altar nova_coisa acordo chama quer chance2 rola2 segue vai_ate degrau aprende_ef').split() if not hasattr(cena, n)]
    diz('CN0 os nomes combinados existem', not falta, falta)
    diz('  chance2: a conta exata dos 2d20 que explodem', cena.chance2(2) > .999 and .4 < cena.chance2(22) < .6 and cena.chance2(40) < .1)

    # CN1: sem coisa, a luta é a mesma
    def rol(com):
        fora = {}
        if not com:
            for p, l in list(G._REG.items()):
                fora[p] = l
                G._REG[p] = [x for x in l if getattr(x[-1] if isinstance(x, tuple) else x, '__module__', '') != 'cena']
        try:
            out = []
            for var in (False, True):
                for s in range(15):
                    S = banco(3, s, INI[s % 3], var=var); L.corre(S); out.append((S['fim'], S['r'], [f['pv'] for f in S['L']]))
            return out
        finally: G._REG.update(fora)
    diz('CN1 sem coisa nenhuma, a luta é igual dado a dado', rol(True) == rol(False))

    # CN2: nada disto aumenta o impasse
    vazio = taxa(3, None, 15)[1]
    ruim = {}
    for k in ('vao', 'estante', 'ponte', 'porta'):
        for n in (1, 3):
            imp = taxa(n, k, 15)[1]
            if imp > vazio + 1: ruim[f'{k} {n}x{n}'] = imp
    diz('CN2 beira, estante, ponte e porta no meio não aumentam o impasse', not ruim, ruim)
    travou = 0
    for s in range(12):
        S = banco(1 + 2 * (s % 2), s, 'longe', ['porta@3'], var=True); S['cena'][0]['tranca'] = ['B0', 'B', False]
        L.corre(S); travou += S['fim'] == 'impasse' and not S.get('acordo')
    diz('  com a porta trancada entre os lados, alguém a arrebenta', travou == 0, travou)

    # CN3: o robô usa, e não se mata com isso
    base = taxa(3, None, 25)[0]; med = {k: round(taxa(3, k, 25)[0] - base, 1) for k in ('lustre', 'esteio', 'mula')}
    print('       MEDIDA (3x3, um lado só, 50 lutas): ', med)
    diz('CN3 usar a cena não derruba quem usa (nunca abaixo de −8)', min(med.values()) >= -8, med)

    # CN4: a Lei do Olho
    S = banco(1, 1, coisas=['lustre@3']); L.semente(1); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); b['x'] = 3; S['r'] = 2
    S['fila'] = ['B0']; antes = json.dumps(S, sort_keys=True)
    p1 = cena.preve(S, [3]); S['fila'] = []; p2 = cena.preve(S, [3])
    diz('CN4 quem ainda não agiu sai da frente; quem já agiu é pego', not p1[0] and p1[1] and p2[0] == [b], (len(p1[0]), len(p2[0])))
    S['fila'] = ['B0']; diz('  a prévia não muda nada', json.dumps(S, sort_keys=True) == antes)
    b['olho'] = 2; S['fila'] = []; diz('  quem ficou em `segurar` não é pego', not cena.preve(S, [3])[0])

    # CN5: a beira
    def beira():
        S = banco(2, 3, coisas=['vao@3']); S['r'] = 2; return S, L.por_nome(S, 'B0'), L.por_nome(S, 'A0')
    S, e, a = beira(); e['x'] = 2; S['anda'] = e['nome']; e['x'] = 3; q(G.algum, 'luta.pisou', S, e, 2); diz('CN5 quem anda por si não cai na beira', not e.get('pende'))
    S, e, a = beira(); S.pop('anda', None); e['x'] = 3; q(G.algum, 'luta.pisou', S, e, 2); diz('  quem é empurrado fica pendurado', bool(e.get('pende')))
    q(G.avisa, 'luta.golpeou', S, a, e, L.arma_de(S, a), 5, 'tronco'); diz('  na mesma rodada ainda se segura (os amigos têm a vez de o içar)', e['estado'] == 'pe' and e.get('pende')); S['r'] += 1
    pv = e['pv']; q(G.avisa, 'luta.golpeou', S, a, e, L.arma_de(S, a), 5, 'tronco'); diz('  o golpe em quem está pendurado derruba', e['estado'] != 'pe' and e['pv'] < pv, (e['estado'], pv, e['pv']))
    S, e, a = beira(); e['x'] = 3; a['x'] = 2; q(G.algum, 'luta.pisou', S, e, 2); S['r'] += 1; q(cena._faz_cena, S, a, ('cena', 'beira', e['nome'], True)); diz('  puxado, o inimigo se rende', e['estado'] == 'rendido' and e.get('deve_vida'), e['estado'])

    # CN6: o teto
    S = banco(1, 1, coisas=['esteio@3']); S['r'] = 2; a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); pv = b['pv']
    q(cena.peso, S, a, b, 9, 9, 'x'); um = pv - b['pv']; q(cena.peso, S, a, b, 9, 9, 'x')
    diz('CN6 o dano de cena: no máximo 20% do PV, uma vez por rodada', 0 < um <= int(.2 * b['pvmax']) + 1 and pv - b['pv'] == um, (um, b['pvmax']))

    # CN7: a porta trancada corta tiro, feitiço e golpe; o golpe na porta a conta
    S = banco(1, 1, coisas=['porta@0']); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); a['x'], b['x'] = 0, 1; S['cena'][0]['tranca'] = ['A0', 'A', True]
    d = G.passa('luta.dano', 50, S, a, b, L.arma_de(S, a))
    diz('CN7 a porta trancada: o dano é 0 e a porta leva o golpe', d == 0 and S['cena'][0]['dano'] == 1 and cena.veda(S, a, b), (d, S['cena'][0]))

    # CN8/CN9: o altar; S vai e volta por JSON
    S = banco(1, 1, coisas=['altar@0']); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); S['r'] = 1; q(cena.mexe, S, a, 1, 1, None, True)
    b['tracos'] = list(b.get('tracos') or ()) + ['sem vida']; lim = [(a, 0)]
    diz('CN8 o altar guarda de quem tem morte no corpo, e a conta é pura', cena.sem_altar(S, b, lim) == [] and cena.sem_altar(S, a, lim) == lim)
    q(G.avisa, 'luta.golpeou', S, a, b, L.arma_de(S, a), 1, 'tronco'); diz('  e acaba quando ele bate de lá', cena.sem_altar(S, b, lim) == lim)
    igual = 0
    for s in range(10):
        ks = random.Random(s).sample(list(cena.TC.COISA), 3)
        S = banco(3, s, INI[s % 3], [f'{k}@{i + 1}' for i, k in enumerate(ks)]); L.corre(S); igual += json.loads(json.dumps(S))['fim'] == S['fim']
    diz('CN9 lutas com três coisas acabam e S cabe em JSON', igual == 10, igual)

    # CN10: o objetivo que não é matar
    passou = 0; guarda = 0
    for s in range(20):
        S = banco(3, s, 'perto'); cena.quer(S, 'passar'); L.corre(S); passou += (S.get('obj') or {}).get('fim') == 'feito'
    for s in range(10):
        S = banco(1, s, 'perto'); cena.quer(S, 'segurar'); L.corre(S); guarda += (S.get('obj') or {}).get('fim') in ('feito', 'perdeu') or S['fim'] in ('A', 'B')
    print(f'       MEDIDA: `passar` 3x3 cumprido em {passou} de 20')
    diz('CN10 passar e segurar acabam', passou > 0 and guarda == 10, (passou, guarda))

    mundo()


def mundo():
    import cria, peso
    E = gera.mundo(7)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); etapa_variedade.entra(E, frentes=('cena', 'indole'))
    eu = estado.eu(E)
    diz('CN11 a entrada: o chão tem nome, e o mundo valida', isinstance(E['mundo']['oculto'].get('cena/fixas'), dict) and estado.valida(E) in ([], None, True), estado.valida(E))
    lids = [k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo')]
    a = [cena.do_lugar(E, k) for k in lids[:80]]; diz('CN12 o chão do lugar é sempre o mesmo, até 4 coisas', a == [cena.do_lugar(E, k) for k in lids[:80]] and max(map(len, a)) <= 4 and sum(map(bool, a)) > 10)
    diz('  todo tipo de lugar tem tabela', not [k for k in lids if cena._tipo(E, k) not in cena.TC.ONDE], sorted({cena._tipo(E, k) for k in lids} - set(cena.TC.ONDE)))
    estado.grava(E)
    E2 = estado.carrega(); diz('CN13 o mundo gravado volta a abrir', estado.eu(E2) == eu)
    if eu:
        falhas = []
        for a_ in (['lugar'], ['prepara', 'estante'], ['prepara', 'sino'], ['prepara', 'x'], ['desce'], ['paga'], ['mestre'], ['nada'], []):
            antes = json.dumps(estado.carrega()['mundo'], sort_keys=True)
            try: r = q(cena.comando, a_)
            except Exception as x: falhas.append((a_, repr(x))); continue
            if str(r).startswith('SAIU') and json.dumps(estado.carrega()['mundo'], sort_keys=True) != antes: falhas.append((a_, 'recusa mudou o mundo'))
        diz('CN14 os comandos: nenhuma exceção, e recusa não muda nada', not falhas, falhas)
        diz('  e o mundo continua válido', estado.valida(estado.carrega()) in ([], None, True))
    for d in range(3):
        E2['relogio']['dia'] += 100; q(cena.virada, E2)
    diz('CN15 a virada com os prazos vencidos: nada recusado', cena._mole.n == 0 and estado.valida(E2) in ([], None, True), (cena._mole.n, cena._mole.ultimo))
    r = (G.junta('viagem.chega', E2, eu), G.junta('bloco', E2, eu, 'nada', False), G.junta('fala.conta', E2, eu, None, 0, 'pedido'))
    diz('  os pontos de fora (chegar, o bloco, a fala) respondem sem exceção', all(isinstance(x, list) for x in r), r)
    diz('  a mesa é curta', len('\n'.join(cena.mesa(E2)).encode()) <= 260)


def consertos():
    """os defeitos achados jogando pelos comandos (um caso para cada um)"""
    import cria, peso, tabelas_oficio as TO
    E = gera.mundo(7)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); etapa_variedade.entra(E, frentes=('cena', 'indole'))
    eu = estado.eu(E); p = lambda: E['gente'][eu]
    pov = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') in cena.M.POVOADOS)
    poe_ = lambda ef: estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova')
    poe_([['pessoa', eu, 'lugar', 'poe', pov], ['pessoa', eu, 'carga.metal:1', 'soma', 3]]); estado.grava(E)
    r = q(cena._c_prepara, E, eu, ['porta'])
    diz('CK1 armar gasta a matéria de qualquer categoria, e diz o que gastou', 'gastou 3 de' in str(r) and not (p().get('carga') or {}).get('metal:1'), r)

    S = banco(1, 1, coisas=['lustre@3']); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); c = S['cena'][0]; b['x'] = 3; S['r'] = 2; S['fila'] = []
    a['x'] = c['x2'] + 6; w = L.arma_de(S, a); w['distancia'] = True
    diz('CK2 o tiro na corda diz a chance antes', '% de acertar a corda' in cena._previa(S, a, c, 1), cena._previa(S, a, c, 1))
    b['ess'] = dict(veste=[['vento', 2]]); b.pop('olho', None)
    diz('CK3 a prévia usa a mesma essência do uso', 'sai da frente' in cena._previa(S, a, c, 1), cena._previa(S, a, c, 1))

    poe_([['pessoa', eu, 'fama', 'soma', 5]]); f0 = p()['fama']; dono = next(k for k, g in E['gente'].items() if k != eu and g.get('estado') == 'vivo')
    poe_([['pessoa', eu, 'marca.divida_cena', 'poe', dict(k='estante', lid=pov, dono=dono, blocos=1, ate=E['relogio']['dia'] + 1)]])
    def anda(dias):      # o relógio de verdade: ato.passa, bloco a bloco, com o corpo e as viradas
        import ato, tabelas_mundo as TM
        for _ in range(dias * TM.BLOCOS_DIA): q(ato.passa, E, eu, 1, 'descansar', 'descanso', 'cama', 'espera', None, False)
    poe_([['pessoa', eu, 'carga.comida', 'soma', 60]]); anda(2)
    diz('CK4 a conta em trabalho que vence sem pagar cobra, e diz quanto', not (p().get('marca') or {}).get('divida_cena') and p()['fama'] == f0 - 2 and any('fama' in n for n in E['turno']['notas']), (f0, p()['fama']))

    def presos(anda=False, **k):
        poe_([['mundo', 'oculto', 'presos', 'poe', dict(dict(dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], lid=pov, estrada=None, mo='soldo', cabo=None, fora=False, anda=anda,
              L=[dict(n='salteador 1', ind='de_soldo', nv=2, como='rendido')]), **k)]])
    presos(); t = cena_fala.c_presos(E, [])
    diz('CK5 a tela dos presos não oferece o que o destino recusa', 'troca:' not in t and 'entrega:' in t, t)
    _, lin = cena_fala.destino(E, eu, 'todos', 'entrega')
    diz('CK6 entregar já no povoado vale na hora', not cena_fala._presos(E) and any('entregue' in x for x in lin), lin)
    presos(); cena_fala.destino(E, eu, 'todos', 'descalca'); x = (E['mundo']['oculto'].get('soltos') or [{}])[-1]
    diz('CK7 o descalço leva 28 dias para voltar', x.get('como') != 'descalca' or x.get('ate') == E['relogio']['dia'] + 28, x)
    chave = TO.PREPAROS['ajudante'][1]; antes = (p().get('marca') or {}).get(chave)
    presos(); cena_fala.destino(E, eu, 'todos', 'fole'); com = (p().get('marca') or {}).get(chave)
    anda(15)
    diz('CK8 o do fole é ajudante enquanto fica, e leva a ajuda quando vai', com == 1 and (p().get('marca') or {}).get(chave) == antes, (antes, com))

    S = banco(1, 1); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); b['pv'] = 1; S['ind'] = dict(cabo=b['nome'], mo='soldo', rende=False, lado='B')
    diz('CK9 onde ninguém mais se rende, mandar largar é recusado antes', 'ajoelha' in str(cena_fala.por_que_nao(S, a, 'largar', b)))
    a['turnos_n'] = a['fala_t'] = 2
    diz('CK10 a segunda fala na mesma vez é recusada, não engolida', 'já falou' in str(cena_fala.recusa(S, a, ('fala', 'ameaca', b['nome'], None))))
    presos(anda=True); poe_([['mundo', 'oculto', 'indole/aberta', 'poe', dict(xid='cx9', pid=dono, k='farda')]])
    t = '\n'.join(cena.mesa(E)); diz('CK11 a mesa traz os presos e quem está à porta', 'Presos' in t and 'à porta' in t, t)
    S = banco(1, 1, coisas=['lustre@3']); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); a['controla'] = True; S['r'] = 2; S['fila'] = []
    c = S['cena'][0]; a['x'] = c['x2']
    def da_roda(): return [o for o in G.junta('luta.opcoes', S, a) if str(o.get('k', '')).startswith('cena/') and cena.coisa(S, o['k'][5:])['k'] == 'lustre']
    b['x'] = c['x']; com = da_roda(); b['x'] = 9; sem = da_roda()      # a mesma cena: só muda quem está debaixo
    diz('CK12 a tela manda derrubar a roda com um inimigo debaixo, e não sem ninguém', com and not sem, (com, sem))
    S = banco(1, 1, coisas=['vao@3']); b = L.por_nome(S, 'A0'); c = S['cena'][0]; c['est'] = 'inteira'; b['x'] = c['x']; S['paradas'] = []
    cena._pisou(S, b, c['x'] - 1)
    diz('CK13 quem fica pendurado: a parada diz o comando', b.get('pende') and 'mexer beira em A0' in str(S['paradas']), S['paradas'])
    diz('  e o mundo continua válido', estado.valida(E) in ([], None, True) and not cena._mole.n, (estado.valida(E), cena._mole.ultimo))



def consertos_dos_juizes():
    """sem conta no lugar ninguém nasce; o que se armou se gasta numa luta e não se cobra"""
    import cria, peso, indole, cena_fala
    S = banco(2, 1); indole.poe(S, {'B0': 'cao'}, 'chifre'); n = len(S['L']); S['r'] = 1
    indole._acao(S, L.por_nome(S, 'B0'), ('ind', 'toca', None)); S['r'] = 9; cena._chegam(S)
    cena.chama(S, 'B', 2, 0, 'reforço'); cena._chegam(S)
    diz('CK14 sem conta no lugar o chifre não traz ninguém do nada', len(S['L']) == n, (n, len(S['L'])))
    E = gera.mundo(7)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); etapa_variedade.entra(E, frentes=('cena', 'indole'))
    eu = estado.eu(E); pov = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') in cena.M.POVOADOS)
    estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', pov], ['pessoa', eu, 'moedas', 'soma', 50]], texto='(segredo do Mestre) da prova')
    def luta_(preparo):
        S = banco(1, 1); S['cena_lid'] = [pov, 'rua']; L.por_nome(S, 'A0')['id'] = eu; cena.poe(S, ['lustre@2']); c = S['cena'][0]
        if preparo: c['preparo'] = 'novo'
        c['est'] = 'quebrada'; S['conta_cena'] = [['lustre', 'A0', c['id']]]; S['fim'] = 'A'
        antes = (E['gente'][eu]['moedas'], (E['gente'][eu].get('marca') or {}).get('divida_cena')); q(cena._depois, E, S)
        return antes != (E['gente'][eu]['moedas'], (E['gente'][eu].get('marca') or {}).get('divida_cena'))
    estado.aplica(E, 'mestre', [['mundo', 'oculto', 'cena/preparo', 'poe', {pov: [dict(k='lustre', x=2, dia=E['relogio']['dia'])]}]], texto='(segredo do Mestre) da prova')
    cobrou = luta_(True); resta = (E['mundo']['oculto'].get('cena/preparo') or {}).get(pov)
    diz('CK15 o fardo armado se gasta na primeira luta, e não vem conta por ele', not resta and not cobrou and not estado.valida(E), (resta, cobrou))

def alcance_e_varredura():
    """a coisa a duas casas, a roda larga, o enxame que poupa quem o soltou, a corrida uma por rodada; e ordens sorteadas com cada coisa na luta"""
    S = banco(1, 1, coisas=['estante@3']); a = L.por_nome(S, 'A0'); c = S['cena'][0]; a['x'] = c['x'] - 2
    diz('CK16 o que se joga se alcança a duas casas; a três, não', cena._ao_alcance(S, a, c) and not cena._ao_alcance(S, dict(a, x=c['x'] - 3), c))
    diz('CK17 a roda é larga: três casas', cena._casas_uso(S, dict(k='lustre', x=3), 1) == [2, 3, 4])
    S = banco(2, 2, coisas=['vespeiro@2']); L.semente(2); a, b = L.por_nome(S, 'A0'), L.por_nome(S, 'B0'); a['x'] = b['x'] = 2; S['r'] = 1
    cena.mexe(S, a, S['cena'][0]['id'], longe=True)
    diz('CK18 o enxame vai no outro lado, não em quem o soltou', cena._no_enxame(S, b) and not cena._no_enxame(S, a) and b.get('filetes') and not a.get('filetes'))
    S = banco(1, 1); a = L.por_nome(S, 'A0'); S['r'] = 1; cena.quer(S, 'passar'); cena._atravessa(S, a); x = a['x']; cena._atravessa(S, a)
    diz('CK19 `atravessar` é uma corrida por rodada', a['x'] == x and cena._decide(S, a, 0) == ('espera',), (x, a['x']))
    R = random.Random(3); maus = []; verbos = ('mexer {c}', 'mexer {c} em {o}', 'mexer {c} para trás', 'mexer beira em {o}', 'pular', 'trabalhar', 'atravessar', 'quero passar', 'quero vencer', 'medir {o}', 'tomar {c}', 'atacar {o}', 'atacar {o}', 'segurar')
    for i, k in enumerate(list(cena.TC.COISA) * 3):
        S = banco(2, 500 + i, INI[i % 3], [f'{k}@{i % 4}'])
        S['L'][0]['controla'] = True; S['degrau'] = 5
        nome = cena.TC.COISA[k]['nome'].split(' ', 1)[1]
        try:
            for _ in range(8):
                t = R.choice(verbos).format(c=nome, o=R.choice(['B0', 'B1', 'A1']))
                try: q(L.ordem, S, f'A0: {t}')
                except SystemExit: pass
                if str(L.corre(S, interativo=True)) != 'parada' or S['fim']: break
                json.dumps(S)
        except Exception as x: maus.append((k, t, repr(x)[:120]))
    diz('CK20 ordens sorteadas com cada coisa na luta: nenhuma exceção', not maus, maus[:4])


def objetivos(N=14):
    """nenhum objetivo dá a vitória que a força não daria: a luta aberta pela porta de verdade (ato.luta_nova), com as marcas que o save real sempre tem no personagem"""
    import copy, tempfile, ato, cria, peso
    velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = tempfile.mkdtemp(prefix='prova_cena_obj_')
    try:
        E = gera.mundo(7)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); etapa_variedade.entra(E, frentes=('cena', 'indole')); eu = estado.eu(E)
        E['gente'][eu].setdefault('marca', {}).update(duelo=dict(prox=E['relogio']['dia'] + 3, quem=['x'], seguidas=0), viagem=None, caca=None, brasas=None); E['mundo']['oculto'].update({'cena/lutas': 40, 'cena/degrau': 5}); estado.grava(E); c, arq = (os.path.join(os.environ['MOTOR10_MUNDO'], x) for x in ('c.json', 'l.json')); T_ = {}
        for a, b in ((1, 1), (2, 3), (3, 3)):
            v = dict(arma=['lança', 'Comum'], armadura=['couro', 'Comum'])
            json.dump(dict(inicio='perto', luz=True, cena=[], A=[dict(id=eu)] + [dict(nome=f'Amigo {i}', nivel=2, veste=v) for i in range(a - 1)], B=[dict(nome=f'Salteador {i + 1}', nivel=2, veste=v) for i in range(b)]), open(c, 'w')); E['turno']['lutas'] = []
            r = q(ato.luta_nova, E, c, arq); S0 = json.load(open(arq)); E['turno']['lutas'] = []
            if (a, b) == (2, 3): diz('CK27 a luta aberta pela porta de verdade, com as marcas do save real, traz a área', S0.get('var') and S0.get('ind') and not S0.get('duelo'), (str(r)[-60:], [k for k in ('var', 'ind', 'duelo', 'cena') if S0.get(k)]))
            for f in S0['L']: f.pop('controla', None)
            S0['quieto'] = True
            for k in (None, 'segurar', 'passar', 'vivo'):
                for s in range(N):
                    S = copy.deepcopy(S0); L.semente(9000 + s)
                    if k: cena.quer(S, k, **(dict(quem=['Salteador 1']) if k == 'vivo' else {}))
                    L.corre(S); T_[k] = T_.get(k, 0) + (S['fim'] == 'A')
        folga = 100 * 1.6 * (.5 / (3 * N)) ** .5      # um desvio e meio da diferença
        d = {k: round(100 * (T_[k] - T_[None]) / (3 * N)) for k in T_}; diz('CK28 nenhum objetivo vence mais do que a luta de sempre', all(x <= folga for x in d.values()) and T_['passar'] == 0, d)
    finally:
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho


def dos_dois_lados():
    """segurar é acordo, e não vitória; o perdido não volta; a ponte pede dois golpes e só um cai com ela; o amigo iça; o inimigo também usa a porta, a ponte e o sino; a tela diz o preço que cobra"""
    S = banco(2, 2); S['r'] = 1; cena.quer(S, 'segurar'); S['obj']['rod'] = 5
    for r in range(1, 12):
        if S['fim']: break
        S['r'] = r
        for e in S['L']: e['x'] = 1 if e['lado'] == 'A' else 3
        cena._fecha_rodada(S)
    diz('CK21 segurar cumprido acaba em acordo, sem dono do campo', S['fim'] == 'impasse' and S.get('acordo') == 'objetivo', (S['fim'], S.get('acordo')))
    S = banco(2, 2); cena.quer(S, 'segurar'); cena._perdeu(S, S['obj']); diz('CK22 o que se perdeu não se retoma', bool(cena.nao_quer(S, 'segurar')) and not cena.nao_quer(S, 'passar'))
    S = banco(2, 3); cena.quer(S, 'vivo', quem=['B0']); cena._cumpriu(S, S['obj'], ''); diz('CK23 pegar um vivo com os outros de pé não vence a luta', not S['fim'] and S['obj']['fim'] == 'feito', S['fim'])
    S = banco(2, 3, coisas=['ponte@2']); f = L.por_nome(S, 'A0'); c = S['cena'][0]; S['r'] = 1; f['x'] = c['x'] - 1
    for e in S['L']:
        if e['lado'] == 'B': e['x'] = c['x'] + 1; e['chao'] = True; e['reac'] = 0
    diz('CK24 a ponte: o preço dito são dois golpes, um por rodada', '2 golpes na corda, um por rodada' in cena._preco(S, f, c), cena._preco(S, f, c)); q(cena._faz_cena, S, f, ('cena', c['id'], 'usa', None)); um = c.get('corte', 0); q(cena._faz_cena, S, f, ('cena', c['id'], 'usa', None)); de_novo = c.get('corte', 0); S['r'] = 2; q(cena._faz_cena, S, f, ('cena', c['id'], 'usa', None))
    pend = [e for e in S['L'] if e.get('pende')]; diz('CK24 no segundo golpe, na outra rodada, cai, e só um fica pendurado', um == 1 and de_novo == 1 and c['est'] == 'quebrada' and len(pend) == 1, (um, de_novo, c['est'], len(pend)))
    if pend:
        am = next(e for e in S['L'] if e['lado'] == 'B' and e is not pend[0]); am['x'] = pend[0]['x']; am['chao'] = False; am['fol'] = am['folmax']; ac = cena._decide(S, am, 0); diz('CK25 o amigo ao lado iça o que está pendurado', ac == ('cena', 'beira', pend[0]['nome'], True), ac)
    S = banco(1, 3, coisas=['estante@3', 'porta@2']); f = S['L'][0]
    diz('CK26 o preço é o que se cobra', cena._preco(S, f, S['cena'][0]) == '1 de fôlego; ainda golpeia' and cena._preco(S, f, S['cena'][1]) == '1 ação e 1 de fôlego', [cena._preco(S, f, c) for c in S['cena']])
    diz('CK29 o que se arma: a matéria, os blocos e quanto dura, antes do comando', len(cena._armacoes()) == len(cena.TC.PREPARO) and all('bloco' in x and ('dias' in x or 'para sempre' in x) for x in cena._armacoes()), cena._armacoes()[:2])
    usos = {k: taxa(3, k, 8)[3] for k in ('porta', 'ponte', 'sino')}; diz('CK30 quem o jogador não comanda também usa a porta, a ponte e o sino', all(usos.values()), usos)


def na_copia_do_save():
    """a conta, a promessa e a coisa que se tira, na cópia do save (o Dia passa de 400), com a luta aberta por ato.luta_nova"""
    import shutil, ato, caixa, leitura, provas_indole as PI
    velho = os.environ.get('MOTOR10_MUNDO'); hoje = lambda: E['relogio']['dia']; caixas = lambda t: [(k, x) for k, x in caixa.abertos(E) if t in (x.get('motivo') or '') + x['pede']]
    def anda(dias, corpo=False):      # `corpo`: pelo ato de verdade, bloco a bloco; sem ele, só o relógio e a virada de todos os módulos
        ate = hoje() + dias
        while hoje() < ate and not corpo: estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(ato._mundo_vira, E)
        while hoje() < ate: q(ato.passa, E, eu, 1, 'descansar', 'descanso', 'cama', 'espera', None, False)
    def abre(coisas, obj=None):
        v = dict(arma=['lança', 'Comum'], armadura=['couro', 'Comum']); c, arq = os.path.join(P, 'c.json'), os.path.join(P, 'l.json')
        json.dump(dict(dict(inicio='perto', luz=True, cena=coisas, A=[dict(id=eu)], B=[dict(nome='Salteador 1', nivel=60, veste=v)]), **(dict(obj=obj) if obj else {})), open(c, 'w')); E['turno']['lutas'] = []; r = q(ato.luta_nova, E, c, arq); E['turno']['lutas'] = []
        return json.load(open(arq)), str(r)
    def quebra(k):
        S, _ = abre([f'{k}@2']); f = L.por_nome(S, E['gente'][eu]['nome']); f['estado'] = 'pe'; S['cena'][0]['est'] = 'quebrada'; S['conta_cena'] = [[k, f['nome'], 1]]; S['fim'] = 'A'; return cena._depois(E, S)
    try:
        E, eu, P = PI.do_save(9, ('cena', 'indole')); fama = lambda: E['gente'][eu].get('fama', 0); n0 = cena._mole.n + cena_fala._mole.n
        S, tela = abre(['estante@3']); f = L.por_nome(S, E['gente'][eu]['nome']); diz('CK31 ninguém tem nada na mão, e a tela não diz que leva', 'leva a coisa' not in tela and f['nome'] in tela and isinstance(f.get('leva'), dict), f.get('leva')); leitura.LIGADA = False      # daqui em diante o que se confere é a cobrança, e a conta das ordens da tela é o que custa tempo
        S, _ = abre(['estante@3'], dict(k='tirar', alvo=1)); f = L.por_nome(S, E['gente'][eu]['nome']); f['pv'] = f['pvmax'] = 9999; o = S['obj']; q(L.ordem, S, f"{f['nome']}: segurar"); L.semente(4); q(L.rodada, S)
        diz('CK32 tirar de lá não se cumpre sozinho', not o['fim'] and not S['obj']['fim'], S['obj'])
        carga = f['leva']; f['reac'] = 0; o = S['obj']; f['x'] = 3; cena._faz_cena(S, f, ('cena', 'tomar', 1)); f['x'] = 3; cena._faz_cena(S, f, ('cena', 'tomar', 1)); com = 'leva a coisa' in cena._linha(S, f); cena._objetivo(S); cedo = o['fim']
        T_ = copy.deepcopy(S); L.por_nome(T_, f['nome'])['estado'] = 'caido'; cena._objetivo(T_); f['x'] = o['casa0']; cena._objetivo(S)
        diz('CK32 quem toma leva, guarda a própria bolsa, e cumpre ao voltar; se cai com ela, perde-se', com and not cedo and o['fim'] == 'feito' and f['leva'] == carga and T_['obj']['fim'] == 'perdeu', (com, cedo, o, T_['obj']))
        # a conta: hoje + 7, fica aberta, e a perda se diz
        f0 = fama(); d0 = hoje(); r = quebra('estante'); c = caixas('conta da briga'); diz('CK33 a conta sai com prazo de sete dias a contar de hoje', len(c) == 1 and c[0][1]['prazo'] == d0 + 7 > 100 and len(c[0][1]['opcoes']) == 3 and 'que você pague a estante quebrada' in c[0][1]['pede'], (r, c))
        r = quebra('lustre'); c2 = [x for x in caixas('conta da briga') if x[0] != c[0][0]]; diz('  a segunda conta não oferece trabalho enquanto a primeira o oferece', len(c2) == 1 and sorted(c2[0][1]['opcoes']) == ['a', 'c'], (r, c2))
        q(caixa.responde, E, c2[0][0], 'a'); E['turno']['notas'].clear(); anda(7); aberta = E['mundo']['caixa'][c[0][0]]['fim'] is None and fama() == f0; anda(1, True)
        diz('CK34 aberta sete dias sem cobrar fama; no oitavo cobra, e a nota diz', aberta and fama() == f0 - min(2, f0) and any('a estante' in n and 'prazo passou' in n for n in E['turno']['notas']), (aberta, f0, fama(), E['turno']['notas'][-3:]))
        # sem prata, e já com uma conta em trabalho: nenhum pedido se perde calado
        p = E['gente'][eu]; estado.aplica(E, 'mestre', [['pessoa', eu, 'moedas', 'soma', -p['moedas']], ['pessoa', eu, 'fama', 'soma', 5]], texto='(segredo do Mestre) da prova'); quebra('estante'); c = caixas('conta da briga'); q(caixa.responde, E, c[0][0], 'b')
        r = quebra('sino'); a = caixas('conta da briga'); f1 = fama(); r2 = quebra('altar'); diz('CK35 sem prata e com conta aberta: ou há duas saídas, ou o preço se diz e se cobra', len(a) == 1 and 'hoje você tem 0' in a[0][1]['opcoes']['a'] and fama() == f1 - 2 and any('fama −2' in x for x in r2), (r, a, r2, f1, fama()))
        # a promessa dita na fala
        dono = next(k for k, g in E['gente'].items() if k != eu and g.get('estado') == 'vivo' and g['lugar'] == p['lugar']); estado.aplica(E, 'mestre', [['pessoa', eu, 'marca.promessa_oficio', 'poe', dict(dia=hoje() - cena_fala.F.CONSERTO_DIAS, lid=p['lugar'], quem=dono)]], texto='(segredo do Mestre) da prova')
        f0 = fama(); cena_fala.dia(E); c = caixas('conserto que você prometeu'); certo = len(c) == 1 and c[0][1]['prazo'] == hoje() + 7
        for k, x in caixas('conta da briga'): q(caixa.responde, E, k, 'c')
        f0 = fama(); E['turno']['notas'].clear(); anda(7); aberta = E['mundo']['caixa'][c[0][0]]['fim'] is None and fama() == f0; anda(1)
        diz('CK36 o conserto prometido: sete dias de prazo, e só depois a fama, dita', certo and aberta and fama() == f0 - min(1, f0) and any('conserto prometido' in n for n in E['turno']['notas']) and not (E['gente'][eu]['marca'] or {}).get('promessa_oficio'), (certo, aberta, f0, fama(), E['turno']['notas'][-3:]))
        anda(22); diz('CK37 passado o maior prazo, nada recusado e o mundo válido', cena._mole.n + cena_fala._mole.n == n0 and estado.valida(E) in ([], None, True) and not (E['mundo']['oculto'].get('cena/conta')), (cena._mole.ultimo, estado.valida(E)[:2], E['mundo']['oculto'].get('cena/conta')))
        shutil.rmtree(P)
    finally:
        leitura.LIGADA = True
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho


if __name__ == '__main__':
    if sys.argv[1:2] == ['save']: na_copia_do_save(); sys.exit()
    if sys.argv[1:2] == ['grade']: grade(int((sys.argv[2:] or [200])[0]), (sys.argv[3].split(',') if sys.argv[3:] else None)); sys.exit()
    (consertos(), consertos_dos_juizes()) if sys.argv[1:] == ['consertos'] else (prova(), consertos(), consertos_dos_juizes(), alcance_e_varredura(), dos_dois_lados(), objetivos(), na_copia_do_save())
    ruins = [k for k, v in RES.items() if not v]
    print(f'{len(RES) - len(ruins)}/{len(RES)} passaram'); sys.exit(1 if ruins else 0)
