#!/usr/bin/env python3
"""provas_indole.py — a área 11, a parte da índole, do plano e de quem volta. `python3 provas_indole.py [semente]`"""
import os, sys, json, copy, time, tempfile, contextlib, io, hashlib
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RAIZ)
os.environ.setdefault('MOTOR10_MUNDO', tempfile.mkdtemp(prefix='prova_indole_'))
import ganchos as G, luta as L, provas as P
from provas import _g
import indole, tabelas_indole as T
if os.path.exists(os.path.join(RAIZ, "cena_fala.py")): import cena_fala      # o vizinho pendura os ganchos ao ser importado: antes de qualquer medida
if os.path.exists(os.path.join(RAIZ, "cena.py")): import cena
G.carrega(); G.registra_banco()
SEM = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 11
FALHAS = []


def diz(nome, ok, mais=''):
    print(('ok   ' if ok else 'FALHA') + f' {nome}' + (f'  [{mais}]' if mais else ''))
    if not ok: FALHAS.append(nome)


def lados(na=3, nb=3, nivel=8):
    return [_g(f'A{i}', nivel=nivel) for i in range(na)], [_g(f'salteador {i}', nivel=nivel) for i in range(nb)]


def luta(semente, ind=None, plano=None, na=3, nb=3, nivel=8, antes=None, **kw):
    L.semente(semente); a, b = lados(na, nb, nivel); S = L.nova(a, b, quieto=True, var=True, **kw)
    if ind is not None or plano: indole.poe(S, ind or {}, plano)
    if antes: antes(S)
    L.corre(S); return S


def roda(n=1):
    """CN1: sem a chave, a área não muda um byte"""
    def foto(S): return hashlib.md5(json.dumps([S['log'], [(f['nome'], f['estado'], f['pv']) for f in S['L']]], ensure_ascii=False, default=str).encode()).hexdigest()
    com = [foto(luta(SEM * 1000 + i, na=2, nb=2, inicio='perto')) for i in range(40)]
    guarda = {k: list(v) for k, v in G._REG.items()}
    for k, v in G._REG.items(): G._REG[k] = [x for x in v if getattr(x[-1], '__module__', '') != 'indole']
    sem = [foto(luta(SEM * 1000 + i, na=2, nb=2, inicio='perto')) for i in range(40)]
    G._REG.clear(); G._REG.update(guarda)
    diz('CN1 sem S["ind"], 40 lutas iguais byte a byte', com == sem, f'{sum(x != y for x, y in zip(com, sem))} diferentes')


def faz(S, f, ac):
    G.primeiro('luta.acao', S, f, ac) if False else indole._acao(S, f, ac)


def cena3(ind, na=2, nb=3, semente=5):
    L.semente(SEM + semente); a, b = lados(na, nb); S = L.nova(a, b, quieto=True, var=True, inicio='perto'); indole.poe(S, ind); S['r'] = 1
    for f in S['L']: f['controla'] = f['lado'] == 'A'
    return S, {f['nome']: f for f in S['L']}


def vale_luta():
    """IN2, IN3, IN4: cada índole faz o que diz, a porta única, o virar"""
    S, f = cena3({'salteador 1': 'pe_leve'}); s = f['salteador 1']; s['pv'] = 1
    diz('IN2 Pé-Leve ferido procura a saída', indole._decide(S, s, False) == ('ind', 'foge', None))
    S, f = cena3({'salteador 1': 'de_soldo'}); s = f['salteador 1']
    for n in ('salteador 0', 'salteador 1', 'salteador 2'): f[n]['pv'] = 3
    ok = indole._decide(S, s, False) == ('ind', 'sai', None); faz(S, s, ('ind', 'sai', None))
    diz('IN2 de Soldo faz a conta e sai quite', ok and s['estado'] == 'saiu' and s.get('quite'))
    S, f = cena3({'salteador 1': 'cao'}); s = f['salteador 1']; c = indole.cabo(S)
    diz('IN2 o Cão guarda o cabo', s.get('guarda') == c['nome'])
    indole.tira(S, c, 'rendido')
    diz('IN2 cabo rendido: o Cão larga a arma', s['estado'] == 'rendido')
    S, f = cena3({'salteador 1': 'arrastado'}, na=3, nb=3); s = f['salteador 1']
    diz('IN2 o Arrastado, inteiro, bate com -1', indole._fixo(S, s, 'acerto', None, None) == -1)
    indole.tira(S, indole.cabo(S), 'rendido')
    diz('IN2/IN4 cabo fora: o Arrastado vira ou vai embora', s['estado'] == 'saiu' or s['lado'] == 'A' and s['lado0'] == 'B', f"{s['estado']} {s['lado']}")
    S, f = cena3({'salteador 1': 'segundo'}); s = f['salteador 1']; c = indole.cabo(S); indole.tira(S, c, 'saiu')
    diz('IN2 o Segundo herda o mando', S['ind']['cabo'] == 'salteador 1')
    S, f = cena3({'salteador 0': 'mao_fria'}); f['salteador 1']['pv'] = f['salteador 2']['pv'] = 5; indole.tira(S, f['salteador 0'], 'rendido')
    diz('IN2 cabo Mão-Fria fora: os dele largam', all(f[n]['estado'] != 'pe' for n in ('salteador 1', 'salteador 2')) or bool(S['fim']), str([(n, f[n]['estado']) for n in f if n.startswith('s')]))
    S, f = cena3({'salteador 1': 'conta_certa'}); s = f['salteador 1']
    outro = next(n for n in ('A0', 'A1') if n != s['cacado'])
    diz('IN2 de Conta Certa: -2 na defesa contra quem não é o alvo', indole._fixo(S, s, 'defesa', None, f[outro]) == -2 and indole._fixo(S, s, 'defesa', None, f[s['cacado']]) == 0)
    S, f = cena3({'salteador 1': 'pe_leve'}); s = f['salteador 1']; op = indole.TE.OPOSTA['vento']
    indole._avesso(S, s, [(op, 2)]); calou = indole.de(S, s['nome']) is None; ate = s['ind']['calou']
    S['r'] = ate + 1; volta = indole.de(S, s['nome']) == 'pe_leve'; indole._avesso(S, s, [(op, 2)])
    diz('IN2 a essência oposta cala uma vez, e passa', calou and volta and s['ind']['calou'] == ate)
    S, f = cena3({'salteador 0': 'peito'}); s = f['salteador 0']; antes = len([x for x in S['log'] if 'coragem' in x.lower()])
    ok = indole.tira(S, s, 'rendido') and not indole.tira(S, s, 'rendido')
    diz('IN3 tira: sai uma vez só, e a luta segue com os outros de pé', ok and not S['fim'])
    for n in ('salteador 1', 'salteador 2'):
        if f[n]['estado'] == 'pe': indole.tira(S, f[n], 'saiu')
    diz('IN3 saído o último, a luta acaba', bool(S['fim']), str(S['fim']))
    S, f = cena3({'A0': 'pe_leve'}); f['A0']['pv'] = 1
    diz('IN3 o personagem comandado não foge por índole', indole._decide(S, f['A0'], False) is None)
    S, f = cena3({'salteador 1': 'pe_leve'}); X = copy.deepcopy(S); o = next(x for x in X['L'] if x['nome'] == 'salteador 1'); indole._esconde(X, o)
    diz('esconde: a cópia da tela não leva a índole sem a página', 'ind' not in o and indole._linha(S, f['salteador 1']) == [])
    S, f = cena3({'salteador 1': 'pe_leve'}); a = f['A0']; a['x'], f['salteador 1']['x'] = 3, 5
    r = indole._ordem(S, a, 'medir salteador 1'); indole._acao(S, a, S['ordens']['A0']['ac'])
    diz('medir gasta a ação, ensina e mostra', r == '' and S['ind_viu'] == ['pe_leve'] and indole._linha(S, f['salteador 1']) == ['o Pé-Leve'])
    try: indole._ordem(S, a, 'medir ninguém'); ok = False
    except SystemExit as e: ok = 'Nada mudou' in str(e)
    diz('medir com nome errado recusa', ok)


def planos():
    """cada plano acontece em lutas inteiras, sem exceção, e nada nasce nem some"""
    for k, h in T.PLANOS.items():
        viu = erro = 0; msg = ''
        for i in range(8):
            try:
                S = luta(SEM * 77 + i, {'salteador 1': (h['quem'] or ('couro_velho',))[0] if (h['quem'] or ('',))[0] != 'goblin' else 'segundo'}, k, na=3, nb=4, inicio='perto')
                nomes = [f['nome'] for f in S['L']] + [f['nome'] for f in S.get('fora', [])]
                if len(set(nomes)) != len(nomes) or len([x for x in nomes if not x.startswith('refor')]) != 7: erro += 1; msg = str(nomes)
                viu += S.get('plano_viu') == k or (S['plano'] or {}).get('feito') is not None
                json.dumps(S, default=None)
            except Exception as e:
                erro += 1; msg = f'{type(e).__name__}: {e}'
        diz(f'IN5 plano {k}: 8 lutas 3x4 sem erro', not erro, f'aconteceu em {viu}/8 {msg}')


def respostas():
    """a resposta escrita de cada um dos dois planos funciona; e quem está pronto para voltar entra na espera das áreas"""
    def com(plano, q):
        S, f = cena3({'salteador 0': q}); S['plano'] = dict(k=plano, lado='B', passo=1, quem=['salteador 1'], casa=None, feito=None); return S, f, f['salteador 1']
    S, f, s = com('ferro_pescoco', 'mao_fria'); f['A1']['controla'] = False; s['refem'] = ['A1', 1]; indole._golpeou(S, f['A0'], s, L.arma_de(S, f['A0']), 2, 'tronco')
    diz('IN9 qualquer ferida em quem segura solta o refém e acaba com o plano', not s.get('refem') and bool(S['plano']['feito']), str(S['plano']))
    for ordem, ac, dono in (('medir', ('ind', 'medir', 'salteador 1'), indole), ('amarrar', ('fala', 'amarrar', 'salteador 1'), sys.modules.get('cena_fala'))):
        if not dono: continue
        S, f, s = com('trapo', 'mao_fria'); s['trapo'] = True; s['x'] = f['A0']['x']; f['A0']['fol'] = 5; (dono._acao if dono is indole else dono.acao)(S, f['A0'], ac)
        diz(f'IN9 `{ordem}` em quem se ajoelhou de mentira acaba com o plano', not s.get('trapo') and bool(S['plano']['feito']) and s['estado'] == 'pe' and not s.get('atado'), str(S['plano']))


def volta(dias=180, todas=True):
    """IN10: o relógio de verdade (a virada de todas as áreas), com oito no rol: `python3 provas_indole.py volta [dias]`; na prova rápida, 80 dias com três áreas"""
    import gera, etapa_variedade, estado, cria, peso, ato
    fr = [m for m in G.MODULOS if os.path.exists(os.path.join(RAIZ, m + '.py'))] if todas else ('cena', 'indole', 'materiais')
    with contextlib.redirect_stdout(io.StringIO()):
        E, _ = gera.mundo(6); cria.nasce(E, 'humano', 2, 'fio', 'Prova'); peso.entrada(E); etapa_variedade.entra(E, frentes=fr); eu = estado.eu(E); est = next(k[5:] for k in E['mundo']['oculto'] if k.startswith('cabo/'))
        for n, k in enumerate(('segundo', 'cao', 'sem_nada', 'arrastado', 'de_soldo', 'primeira', 'mao_fria', 'pe_leve')): estado.aplica(E, 'variedade', indole.solto_ef(E, f'Fulano{n}', k, 'soldo', est, 'solto'), texto='prova')
        d0 = E['relogio']['dia']; viu = []
        while E['relogio']['dia'] < d0 + dias:
            estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); ato._mundo_vira(E); v = E['mundo']['oculto'].get('indole/volta_dia')
            if v and v not in viu: viu.append(v)
    diz(f'IN10 em {dias} dias de relógio, com {len(fr)} áreas na fila, há quem volte', len(viu) >= (3 if dias >= 180 else 1) and not indole._mole.n and not estado.valida(E), f'{viu} {indole._mole.n}')


def do_save(prata=0, frentes=('cena', 'indole', 'materiais'), carga=None):
    """uma CÓPIA do save, em pasta temporária, com a área entrada e o personagem num povoado, com esta prata e esta carga: (E, ele, a pasta)"""
    import shutil, tempfile, estado, etapa_variedade, regiao
    P = tempfile.mkdtemp(prefix='prova_save_'); os.environ['MOTOR10_MUNDO'] = P
    for n in os.listdir(os.path.join(RAIZ, 'mundo')):
        if n.endswith('.json') or n.endswith('.jsonl') or n.endswith('.md'): shutil.copy(os.path.join(RAIZ, 'mundo', n), P)
    with contextlib.redirect_stdout(io.StringIO()):
        E = estado.carrega(); G.vale(E) or etapa_variedade.entra(E, frentes=frentes); eu = estado.eu(E); p = E['gente'][eu]
        ef = [['pessoa', eu, 'carga.' + b, 'soma', -q] for b, q in (p.get('carga') or {}).items() if q] + [['pessoa', eu, 'carga.' + b, 'soma', q] for b, q in (carga or {}).items()]
        if p['moedas'] != prata: ef.append(['pessoa', eu, 'moedas', 'soma', prata - p['moedas']])
        if not regiao.povoado(E, p['lugar']): ef.append(['pessoa', eu, 'lugar', 'poe', next(k for k in sorted(E['lugares']) if regiao.povoado(E, k))])
        if ef: estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova')
    return E, eu, P


def voltas_na_porta(todas=False):
    """IN11: cada volta de `_quem_volta`, na cópia do save, com ele sem prata, sem metal e sem comida (e rico): o dia vira pelo ato de verdade, há duas saídas ou mais, e o prazo passa; e a mesma coisa pela linha de comando"""
    import shutil, subprocess, estado, ato, caixa
    velho = os.environ.get('MOTOR10_MUNDO'); VS = T.VOLTAS; maus = []; viu = set(); n0 = indole._mole.n
    def dias(E, eu, n):
        with contextlib.redirect_stdout(io.StringIO()):
            ate = E['relogio']['dia'] + n
            while E['relogio']['dia'] < ate: ato.passa(E, eu, 1, 'descansar', 'descanso', 'cama', 'espera', None, False)
    try:
        for rico in (False, True):
            E0, eu, P = do_save(60 if rico else 0, carga=dict({'metal:0': 4, 'couro:0': 2, 'comida': 30}) if rico else None); est = next(k for k in sorted(E0['lugares']) if E0['lugares'][k].get('tipo') == 'estrada' and E0['lugares'][k].get('bando'))
            for k in VS:
                E = copy.deepcopy(E0); hoje = E['relogio']['dia']; ind = (VS[k]['quem'] or ('sem_nada',))[0]; T.VOLTAS = {q: dict(h, quem=h['quem'] if q == k else ()) for q, h in VS.items()}
                x = dict(n='Fulano', ind=ind, mo='soldo', onde=est, dia=hoje - 60, como='morto' if k == 'parente' else 'solto', **(dict(mao=True) if k == 'mao_de_ferro' else {}))
                E['mundo']['oculto'].update({'soltos': [x], 'indole/viu': list(VS), 'indole/volta_dia': None})
                if not rico and k == 'preco':                          # a linha de comando de verdade, no caso que travava o dia
                    estado.grava(E); r = subprocess.run([sys.executable, os.path.join(RAIZ, 'ato.py'), 'descansar', '6'], capture_output=True, text=True, cwd=RAIZ, env=dict(os.environ)); d = json.load(open(os.path.join(P, 'relogio.json')))['dia']
                    if r.returncode or d != hoje + 1: maus.append(('ato.py', r.returncode, d, (r.stderr or r.stdout)[-160:]))
                try: dias(E, eu, 1)
                except (Exception, SystemExit) as e: maus.append((k, rico, 'a virada', repr(e)[:160])); continue
                if E['relogio']['dia'] != hoje + 1: maus.append((k, rico, 'o dia não andou')); continue
                ab = E['mundo']['oculto'].get('indole/aberta'); esp = E['mundo']['oculto'].get('indole/espera')
                if k == 'estrada':
                    if esp: viu.add((k, rico))
                    continue
                if not ab: maus.append((k, rico, 'não veio ninguém')) if k not in ('aviso', 'mao_de_ferro') else None; continue
                c = E['mundo']['caixa'][ab['xid']]; viu.add((k, rico))
                if len(c['opcoes']) < 2 or c['prazo'] != hoje + 8: maus.append((k, rico, c['opcoes'], c['prazo'], hoje))
                for l in c['opcoes']:                                 # toda saída oferecida vale na hora, e o mundo fica inteiro
                    F = copy.deepcopy(E)
                    try: caixa.responde(F, ab['xid'], l)
                    except SystemExit as e: maus.append((k, rico, l, str(e)[:120]))
                    if estado.valida(F): maus.append((k, rico, l, estado.valida(F)[:1]))
                if not rico and k in ('preco', 'mao_de_ferro') or todas:
                    dias(E, eu, 7)
                    if E['mundo']['caixa'][ab['xid']]['fim'] is not None: maus.append((k, 'venceu antes do prazo'))
                    dias(E, eu, 1)
                    if E['mundo']['caixa'][ab['xid']]['fim'] != c['padrao'] or estado.valida(E): maus.append((k, 'depois do prazo', estado.valida(E)[:1]))
            shutil.rmtree(P)
    finally:
        T.VOLTAS = VS
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
    diz('IN11 na cópia do save, pobre e rico: cada volta tem duas saídas, todas valem, o dia vira e nada é recusado', not maus and indole._mole.n == n0 and len(viu) >= 2 * (len(VS) - 1), f'{maus[:4]} {indole._mole.ultimo} faltou {[(k, r) for k in VS for r in (False, True) if (k, r) not in viu]}')


def no_save(dias=200):
    """IN12 (fora da prova rápida: `python3 provas_indole.py save [dias]`): a cópia do save, com 0 de prata e nada na carga, todas as áreas dentro, oito no rol: exceção nenhuma, e as voltas não param"""
    import shutil, estado, ato
    E, eu, P = do_save(0, [m for m in G.MODULOS if os.path.exists(os.path.join(RAIZ, m + '.py'))]); est = next(k for k in sorted(E['lugares']) if E['lugares'][k].get('tipo') == 'estrada' and E['lugares'][k].get('bando')); mau = []; viu = []
    for n, k in enumerate(('mao_fria', 'cao', 'sem_nada', 'arrastado', 'de_soldo', 'primeira', 'segundo', 'pe_leve')): quieto(estado.aplica, E, 'variedade', indole.solto_ef(E, f'Fulano{n}', k, 'soldo', est, 'solto'), texto='prova')
    for _ in range(dias):
        try: quieto(estado.aplica, E, 'tempo', [['relogio', 6]], texto='um dia'); quieto(ato._mundo_vira, E)
        except (Exception, SystemExit) as e: mau.append((E['relogio']['dia'], repr(e)[:200]))
        ab = E['mundo']['oculto'].get('indole/aberta')
        if ab and (not viu or viu[-1][1:] != (ab['k'], ab['xid'])): viu.append((E['relogio']['dia'], ab['k'], ab['xid']))
    diz(f'IN12 {dias} dias na cópia do save, sem prata e sem metal', not mau and len(viu) >= dias // 60 and not (indole._mole.n or cena._mole.n or cena_fala._mole.n) and not estado.valida(E), f'voltas {viu}; {len(mau)} exceções {mau[:2]}; recusas {indole._mole.n, cena._mole.n, cena_fala._mole.n}; {estado.valida(E)[:2]}'); shutil.rmtree(P)


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def forca():
    """IN1: o que a índole e o plano somam ao lado deles (pares com a mesma semente), 3 contra 3, nível 8"""
    def vit(ind, plano, n=40):
        s = 0
        for i in range(n):
            S = luta(SEM * 5000 + i, ind, plano, inicio='perto'); s += .5 if S['fim'] not in ('A', 'B') else 1 if S['fim'] == 'B' else 0
        return 100 * s / n
    base = vit({}, None)      # o bando com motivo e sem índole: o que a fala faz com S['ind'] não é desta medida
    for k in ('pe_leve', 'de_soldo', 'cao', 'peito', 'mao_fria', 'sem_nada', 'primeira', 'couro_velho', 'olho_branco', 'conta_certa', 'arrastado', 'segundo'):
        d = vit({'salteador 0' if k not in T.SO_COM_CABO else 'salteador 1': k}, None) - base
        MEDIDAS[k] = round(d, 1)
    media = sum(MEDIDAS.values()) / len(MEDIDAS)
    print('     medida (vitórias DELES, +/- contra sem índole):', MEDIDAS)
    # o alvo é -6..+12 (medido com 200 lutas no `grade`); com 40 lutas o desvio da diferença anda por 8 pontos, e essa é a folga escrita aqui: -14..+20
    fora = {k: v for k, v in MEDIDAS.items() if not -6 - FOLGA_40 <= v <= 12 + FOLGA_40}
    diz('IN1 índole sozinha: entre -6 e +12 (folga de 8 com 40 lutas), média perto de zero', not fora and -6 <= media <= 8, f'média {media:.1f} fora {fora}')
    pl = {k: round(vit({'salteador 1': q}, k) - base, 1) for k, q in (('levar', 'pe_leve'), ('roda', 'couro_velho'), ('cansar', 'couro_velho'))}      # os três que mais mexem a força; os dez, no `grade`
    print('     medida dos planos:', pl)
    diz('IN1 plano: levar, roda e cansar entre -6 e +12 (mesma folga)', all(-6 - FOLGA_40 <= v <= 12 + FOLGA_40 for v in pl.values()), str(pl))
MEDIDAS = {}
FOLGA_40, FOLGA_200 = 8, 5      # pontos de folga da medida: cerca de um desvio e meio da diferença de duas proporções


# ---------- a medida grande: `python3 provas_indole.py grade [N]` (fora da prova rápida) ----------
INDS = ('pe_leve', 'de_soldo', 'cao', 'peito', 'mao_fria', 'sem_nada', 'primeira', 'couro_velho', 'olho_branco', 'conta_certa', 'arrastado', 'segundo')
NA_CHEFIA = ('cao', 'arrastado', 'segundo', 'mao_fria'); NELE = ('peito', 'primeira', 'pe_leve', 'de_soldo', 'sem_nada')      # a resposta certa: quem se derruba primeiro
# a única que pode passar do piso COM a resposta: derrubado o chefe, o Arrastado larga a arma e vai embora, e é esse o prêmio de quem o leu
PREMIO = ('arrastado',)


def _resposta(S, f):
    r = S.get('resposta')
    if not r or f['lado'] != 'A': return None
    como, k = r; ini = L.inimigos(S, f); p = S.get('plano') or {}
    if not ini: return None
    alvo = None
    if como in ('ind', 'controle'):
        nome = 'salteador 1' if k in T.SO_COM_CABO else 'salteador 0'
        if k in NA_CHEFIA: alvo = (S.get('ind') or {}).get('cabo')
        elif k in NELE: alvo = nome
    elif not p.get('feito'):
        if k == 'ferro_pescoco': alvo = next((o['nome'] for o in ini if o.get('refem')), None)      # a resposta: ferir quem segura, na hora em que segura
        if k in ('levar', 'chifre'): alvo = next((n for n in p.get('quem') or ()), None)
        if k == 'tempo': alvo = (S.get('ind') or {}).get('cabo')
    # o do chifre fica atrás da linha deles: só se larga o golpe à mão por ele quando se alcança; nos outros, caça-se quem faz o plano
    if alvo and any(o['nome'] == alvo and (k != 'chifre' or L.dist(f, o) <= max(1, L.arma_de(S, f)['alcance'])) for o in ini): f['cacado'] = alvo
    return None


def _espera(S, f, pagou):
    r = S.get('resposta')
    if r and r[1] == 'trapo' and f['lado'] == 'A' and not f['chao'] and f['fol'] > 0 and (e := next((e for e in L.inimigos(S, f) if e.get('trapo') and L.dist(f, e) <= 4), None)): return ('ind', 'medir', e['nome'])
    if not r or f['lado'] != 'A' or f['chao'] or r[1] not in ('isca', 'cansar', 'roda') or (S.get('plano') or {}).get('feito'): return None
    ini = L.inimigos(S, f)
    return ('espera',) if ini and S['r'] <= 3 and not any(L.dist(f, e) <= 1 for e in ini) else None


def mede(como, k, nivel, n):
    """(vitórias DELES, empate vale meio; % em que o plano se cumpriu; % em que saíram com a bolsa)"""
    v = feito = levou = 0
    for i in range(n):
        L.semente(55000 + i); a, b = lados(3, 4 if k == 'isca' or como == 'base4' else 3, nivel)
        if k == 'ferro_pescoco': a.append(_g('A3', nivel=nivel))      # o que se protege: sem ninguém fora da luta ou caído do lado de cá, este plano nem começa
        S = L.nova(a, b, quieto=True, var=True, inicio='perto')
        if k == 'ferro_pescoco': S['L'][3]['guardado'] = True
        if como == 'ind': indole.poe(S, {'salteador 1' if k in T.SO_COM_CABO else 'salteador 0': k})
        elif como in ('plano', 'plano-com', 'cabo'):      # 'cabo': o mesmo homem à frente, com a índole dele, e plano nenhum
            q = (T.PLANOS[k]['quem'] or ('couro_velho',))[0]; indole.poe(S, {'salteador 1': 'segundo' if q == 'goblin' else q}, k if como != 'cabo' else None)
        else: indole.poe(S, {})
        if k == 'chifre': S['reserva'] = {'B': 2}
        if como in ('ind', 'controle', 'plano-com') and MEDE['com']: S['resposta'] = ('plano' if como == 'plano-com' else como, k)
        L.corre(S); v += 1 if S['fim'] == 'B' else 0 if S['fim'] == 'A' else .5
        feito += (S.get('plano') or {}).get('feito') == 'cumprido'; levou += any(f.get('roubou') and f['estado'] == 'saiu' for f in S['L'])
    return 100 * v / n, 100 * feito / n, 100 * levou / n


MEDE = dict(com=False)


def grade(n=200, so=None):
    G.em('luta.turno', 44)(_resposta); G.em('luta.decide', 30)(_espera)
    for nivel in (2, 8):
        for com in (False, True):
            MEDE['com'] = com; rot = f"nível {nivel}, {'com' if com else 'sem'} a resposta"
            teto = (4 if com else 12) + FOLGA_200; piso = -6 - FOLGA_200
            base = mede('base', '-', nivel, n)[0]; base4 = mede('base4', '-', nivel, n)[0]
            for k in () if so else INDS:
                d = mede('ind', k, nivel, n)[0] - (mede('controle', k, nivel, n)[0] if com else base)      # com a resposta, o controle é o mesmo alvo sem a índole
                diz(f'{rot}: índole {k}', (d >= piso or com and k in PREMIO) and d <= teto, f'{d:+.1f}')
            for k in so or T.PLANOS:
                if k == 'chao': continue
                v, feito, levou = mede('plano-com' if com else 'plano', k, nivel, n); d = v - (base4 if k == 'isca' else mede('base', k, nivel, n)[0] if k == 'ferro_pescoco' else base)
                so_ = '' if k not in ('ferro_pescoco', 'trapo') else round(v - mede('cabo', k, nivel, n)[0], 1)      # nestes dois quase toda a conta é do homem que manda, e não do plano: o plano se mede contra ele
                diz(f'{rot}: plano {k}', piso <= d <= teto + 8 * (so_ != '' and com) and (so_ == '' or so_ <= teto), f'{d:+.1f}; cumpriu {feito:.0f}%, levou {levou:.0f}%' + ('' if so_ == '' else f'; só o plano, contra o mesmo chefe sem ele: {so_:+.1f}'))


def mundo():
    """IN6-IN8: a entrada, o cenário, a volta da luta, quem volta (todas as voltas), o rival; e nenhuma recusa engolida"""
    import gera, etapa_variedade, estado, cria, peso
    with contextlib.redirect_stdout(io.StringIO()):
        E, _ = gera.mundo(SEM); cria.nasce(E, 'humano', 2, 'fio', 'Prova'); peso.entrada(E); etapa_variedade.entra(E, frentes=('indole',))
    eu = estado.eu(E); oc = lambda: E['mundo'].get('oculto') or {}
    cabos = [k for k in oc() if k.startswith('cabo/')]
    diz('entrada: há quem mande nas estradas com bando', bool(cabos) and estado.valida(E) == [], f'{len(cabos)} estradas')
    est = cabos[0][5:]; frases = []; quantos = {}
    for i in range(60):
        L.semente(SEM + i); a, b = lados(2, 3, 12); S = L.nova(a, b, quieto=True, var=True, inicio='perto'); S['degrau'] = 5
        b0 = [f for f in S['L'] if f['lado'] == 'B']; b0[0]['lider'] = True
        E['relogio']['dia'] += 1
        indole._cenario(E, S, {})
        for f in S['L']:
            k = (f.get('ind') or {}).get('k')
            if k and f['lado'] == 'B': quantos[k] = quantos.get(k, 0) + 1
        if S.get('plano'): quantos['plano'] = quantos.get('plano', 0) + 1
        L.corre(S); indole._depois(E, S); json.dumps(S)
    diz('IN6 índoles sorteadas num mundo: variadas, e há plano', len([k for k in quantos if k != 'plano']) >= 8 and 5 <= quantos.get('plano', 0) <= 45, str(quantos))
    lugar = E['gente'][eu]['lugar']; viu = []; erro = ''
    povoado = E['lugares'][est]['ponta'][0]; E['gente'][eu]['lugar'] = povoado
    E['gente'][eu]['moedas'] = 200; E['gente'][eu].setdefault('carga', {})['comida'] = 40
    ks = list(T.INDOLES)
    for d in range(400):
        E['relogio']['dia'] += 1
        rol = oc().get('soltos') or []
        if d % 9 == 0 and len(rol) < 8:
            como = ('solto', 'morto', 'fugiu', 'solto', 'descalca')[d % 5]
            estado.aplica(E, 'variedade', indole.solto_ef(E, f'Fulano{d}', ks[d % len(ks)] if como != 'descalca' else 'sem_nada', 'soldo', est, como), texto='prova')
            if como == 'descalca': oc()['soltos'][-1]['ate'] = E['relogio']['dia'] + 5
        try: indole.virada(E)
        except Exception as e: erro = f'{type(e).__name__}: {e}'; break
        ab = oc().get('indole/aberta')
        if ab and ab['k'] not in viu: viu.append(ab['k'])
        if ab and d % 3 == 0:
            import caixa
            x = E['mundo']['caixa'].get(ab['xid'])
            if x and x.get('fim') is None:
                try: caixa.responde(E, ab['xid'], sorted(x['opcoes'])[d % len(x['opcoes'])])
                except SystemExit as e: erro = str(e)
                except Exception as e: erro = f'{type(e).__name__}: {e}'
    diz('IN7 dois anos de virada sem exceção e sem recusa engolida', not erro and indole._mole.n == 0, erro or indole._mole.ultimo)
    diz('IN7 quem volta: as voltas fora da estrada aparecem', len(viu) >= 4, str(viu))
    diz('IN7 o save continua valendo', estado.valida(E) == [], str(estado.valida(E)[:3]))
    linhas = [indole._soltos(E)] + indole.so_mestre(E) + indole.linha_mesa(E)
    diz('telas do mundo montam', all(isinstance(x, str) for x in linhas))
    import lacos_var
    guarda = lacos_var.rival_de, lacos_var._oficio, lacos_var.vinc
    pid = next(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and k != eu and p.get('papel') == 'guarda')
    lacos_var.rival_de = lambda E: pid; lacos_var._oficio = lambda E, p: None; lacos_var.vinc = lambda E, p, *a: dict(g=2, t='rival')
    oc()['indole/jeito'] = {'machado': 2}; indole._rival(E); cedo = oc().get('indole/rival')
    oc()['indole/jeito'] = {'machado': 4, 'fogo': 1}; indole._rival(E); r1 = copy.deepcopy(oc().get('indole/rival'))
    oc()['indole/jeito'] = {'fogo': 9}; indole._rival(E); r2 = oc().get('indole/rival')
    E['relogio']['dia'] += 29; indole._rival(E); r3 = oc().get('indole/rival')
    diz('IN8 o rival aprende na 3a luta, e só troca depois de 28 dias', not cedo and r1['licao'] == 'machado' and r2 == r1 and r3['licao'] == 'fogo', str((cedo, r1, r3)))
    lacos_var.rival_de, lacos_var._oficio, lacos_var.vinc = guarda
    L.semente(SEM); a, b = lados(1, 1); S = L.nova(a, b, quieto=True, var=True, inicio='perto'); f = next(x for x in S['L'] if x['lado'] == 'B'); f['id'] = pid; indole._cenario(E, S, {})
    diz('IN8 o rival entra na luta já sabendo', f.get('licao') == 'fogo')


if __name__ == '__main__':
    if sys.argv[1:2] == ['grade']:
        SEM = 11; grade(int(sys.argv[2]) if len(sys.argv) > 2 else 200, sys.argv[3].split(',') if len(sys.argv) > 3 else None); print(f'{len(FALHAS)} falhas: {FALHAS}'); sys.exit(1 if FALHAS else 0)
    if sys.argv[1:2] == ['porta']: voltas_na_porta(True); sys.exit(1 if FALHAS else 0)
    if sys.argv[1:2] == ['save']: no_save(int(sys.argv[2]) if len(sys.argv) > 2 else 200); sys.exit(1 if FALHAS else 0)
    if sys.argv[1:2] == ['volta']: volta(int(sys.argv[2]) if len(sys.argv) > 2 else 180); sys.exit(1 if FALHAS else 0)
    t = time.time(); roda(); vale_luta(); planos(); respostas(); mundo(); volta(80, False); voltas_na_porta(); forca()
    print(f'{len(FALHAS)} falhas: {FALHAS}; {time.time() - t:.0f} s'); sys.exit(1 if FALHAS else 0)
