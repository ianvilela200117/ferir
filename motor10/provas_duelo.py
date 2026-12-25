#!/usr/bin/env python3
"""provas_duelo.py — MOTOR 10: AS PROVAS DO DUELO, DO INIMIGO QUE VOLTA E DA MISSÃO DA CLASSE (duelo.py, desafeto.py, caminho.py).

DU1  O DUELO PELA REGRA (2N duelos): ninguém morre, nem com quem não segura a mão se você diz "parar"; quatro em cada cinco lados usam uma técnica; e com "seguir" a morte existe.
DU2  A LUTA SEM DUELO É A DE SEMPRE: os ganchos do luta.py não acordam, e a conta de quem tirou quanto não gasta dado.
DU3  O DESAFIO QUE CHEGA: nunca da família, sempre de quem está perto da sua força; a mão que não segura é 1 em 10, e é dita antes; calar custa fama; faltar custa mais; quem veio de fora volta para casa.
DU4  A APOSTA: a prata, a peça e a técnica mudam de mão nos dois sentidos, a prata do mundo é a mesma, e o que não cabe é recusado sem mudar nada; a peça que o outro põe vale perto da sua (a aposta não é mina).
DU5  PELA LINHA DE COMANDO: o duelo do começo ao fim, com as ordens de agora; parar e seguir; render.
DU6  MATAR NUM DUELO: não dá fama, e a casa do morto não esquece.
DU7  O INIMIGO QUE NASCE: da cena, da caça e da masmorra, só gente e goblin; no máximo 3 vivos e um a cada 75 dias; sai da conta de onde veio.
DU8  A VOLTA DELE: vence de 35 a 50% das vezes, no nível 5, no 12 e no 25; a lição e o medo valem o que dizem.
DU9  NA SUA MÃO: solto, entregue ou morto, cada letra faz o que diz; quem jura vem junto; a mesa fica sabendo.
DU10 O ANO DO ROBÔ: de 2 a 5 inimigos com nome, nunca mais de 3 vivos; no máximo um desafio a cada 2 semanas (Dia 360: só com motivo, e pode não vir nenhum); a Firmada da Comum entre os Dias 90 e 200; a prata do mundo igual.
DU11 A MISSÃO SERVE A TODA CLASSE: as 975 do catálogo (com N abaixo de 200, uma em cada sete) têm mestre e rival, e o texto do elo se escreve.
DU12 OS TRÊS ELOS: vencer, perder, recusar, deixar passar, perder duas vezes, a gente que morre, a classe que muda, a segunda classe.
DU13 A CHANCE DITA É A DO DADO: no ofício e no duelo, e dentro da faixa do elo.
DU14 OS TEXTOS E A MESA: uma linha por parte, sem travessão, com o oculto só na folha do Mestre.
DU15 A ENTRADA NO SAVE: antes dela, nada; uma vez só; a prata igual; o mundo do gerador já nasce com ela.
DU17 OS FUROS DA CONFERÊNCIA: esconder a peça boa não rende partido nem inimigo mais fraco; aceitar e largar sem sangue é recusar; o Nome Calado não ganha fama; a ordem escrita de outro jeito; a lista de quem está ferido;
     a aposta que perdeu o sentido; a chance da prova de ofício na mesa; o pedido da classe que mudou; a prata que o inimigo leva.
DU16 O CÉU NA CHANCE: cada ensaio nasce com o tempo e o céu com que a luta de verdade abre, no duelo de agora e na estrada; o duelo de outro dia se mede sem céu.
DU18 O QUE JOGAR MOSTROU: o foco como penhor da técnica; o rival da prova de ofício que não vai embora; quem já mandou a carta não se desafia à parte; a ordem sugerida é a primeira da lista; o duelo não acaba duas vezes.
Uso: python3 provas_duelo.py [N] [so=DU1,DU8]      (sem N, 300: os 600 duelos da DU1; com 60, uma passada curta)
"""
import collections, contextlib, copy, io, json, os, random, shutil, statistics, subprocess, sys, tempfile, zlib
import tabelas as T, tabelas_mundo as M, tabelas_duelo as X, tabelas_classes as TC, tabelas_build as TB
import estado, luta, duelo, desafeto, caminho, classe, habilidade, pessoas, caixa, ato, regiao, viagem, mercado, noticias, gente, teste
import provas_build as PB

AQUI = os.path.dirname(os.path.abspath(__file__))
PARES = [(m, i) for m, L in TB.BUILDS.items() for i in range(len(L))]


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def _p(x): return f'{100 * x:.0f}%'
def _fim(nome, R, mais=''): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (f' · {mais}' if mais else '') + (': ERRADO: ' + ' · '.join(mau[:8]) if mau else ''), not mau)


# ---------- o mundo de prova ----------
_M = {}
def mundo(semente=1, berco=2):
    """um mundo do gerador com personagem (nível 5, Comum), cada vez uma cópia nova"""
    if (semente, berco) not in _M:
        import gera, cria
        E = quieto(gera.mundo, semente)[0]; quieto(cria.nasce, E, 'humano', berco, 'fio', 'Prova'); _M[semente, berco] = E
    E = copy.deepcopy(_M[semente, berco]); return E, estado.eu(E)


def mestre(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='o banco')
def cuida(E, pid):
    """o corpo inteiro e as peças em ordem, por mão do banco (mede-se o que a regra faz, não a cura nem o conserto)"""
    q = E['gente'][pid]; ef = [['ferida', pid, 'sara', i] for i in reversed(range(len(q['feridas'])))]
    if q['pv'] < estado.pv_max(q): ef.append(['pessoa', pid, 'pv', 'soma', estado.pv_max(q) - q['pv']])
    ef += [['pessoa', pid, k, 'soma', -v] for k in ('fome', 'sono', 'cansaco') if (v := (q.get('corpo') or {}).get(k) or 0)]
    ef += [['item', i, 'dur', 'soma', it['dur'][1] - it['dur'][0]] for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it['dur'][0] < it['dur'][1]]
    if ef: mestre(E, *ef)
def nivel(E, pid, n):
    p = E['gente'][pid]; at = pessoas.padrao('Prova', n)['atributos']
    if n > p['nivel']: mestre(E, ['pessoa', pid, 'nivel', 'soma', n - p['nivel']], *[['pessoa', pid, f'atributos.{k}', 'poe', v] for k, v in at.items() if k in T.ATRIBUTOS and v > p['atributos'][k]])
    cuida(E, pid)
def vai(E, pid, lid):
    if E['gente'][pid]['lugar'] != lid: mestre(E, ['pessoa', pid, 'lugar', 'poe', lid])
def dias(E, pid, n, ate=None):
    """n dias inteiros, com o corpo cuidado; `ate`: para quando a condição vale"""
    for i in range(n):
        if ate and ate(): return i
        quieto(ato.passa, E, pid, M.BLOCOS_DIA, 'esperar', para=False)
        if E['gente'][pid]['estado'] != 'vivo': return i
        cuida(E, pid)
    return n
def muda_classe(E, pid, k, maos=None):
    """dá a classe k ao personagem (com as habilidades dela) e as mãos pedidas"""
    p = E['gente'][pid]; f = classe.ficha_de(E, k)
    if maos: mestre(E, *[['pessoa', pid, 'maestria.' + a, 'poe', v] for a, v in maos.items()])
    if (p.get('classe') or {}).get('chave') != k:
        if p.get('classe'): mestre(E, ['pessoa', pid, 'classe', 'deixa', p['classe']['chave']])
        estado.aplica(E, 'mestre', [['pessoa', pid, 'classe', 'toma', dict(chave=k, nome=f['nome'], via='mestre')]] + classe._h_entra(E, pid, k, f, 0), texto='o banco')
@contextlib.contextmanager
def pasta():
    """os arquivos das lutas numa pasta de rascunho"""
    d = tempfile.mkdtemp(prefix='m10_duelo_'); antes = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        os.environ.pop('MOTOR10_MUNDO', None); shutil.rmtree(d, ignore_errors=True)
        if antes is not None: os.environ['MOTOR10_MUNDO'] = antes


def _arq(): d = os.path.join(estado.pasta(), 'lutas'); os.makedirs(d, exist_ok=True); return d
def corre_duelo(E, pid, k, responde='parar', aposta=None, robo=False):
    """o duelo marcado (ou o desafio), do começo ao fim. `responde`: o que ele diz a quem não segura a mão. `robo`: ele também joga no automático, com tudo o que sabe. (a luta, as linhas da mesa, o que o comando disse)"""
    d = _arq(); antes = set(os.listdir(d)); t = quieto(duelo.desafia, E, pid, k, aposta); arq = os.path.join(d, next(a for a in sorted(set(os.listdir(d)) - antes) if not a.endswith('_cena.json'))); S = json.load(open(arq, encoding='utf-8'))
    if robo: S['L'][0]['controla'] = False
    quieto(luta.corre, S, True)
    while not S.get('fim'):
        if S['duelo']['fase'] == 'pergunta': S['duelo']['resposta'] = responde
        quieto(luta.corre, S, True)
    luta.salva(S, arq); L = quieto(ato.luta_fecha, E, S, arq); os.remove(arq); return S, _linhas(L), t
def _linhas(L): return L if isinstance(L, list) else str(L).split('\n')


def cena(E, pid, B, nome='cena', forca=None, com=(), controla=True):
    """uma luta da cena contra B (gente que não é do mundo), no automático; `com`: quem luta ao lado dele. `forca`: a luta não corre, e o banco põe os do outro lado como diz (o estado, ou um registro). (a luta, as linhas)"""
    d = _arq(); c = os.path.join(d, nome + '_cena.json'); json.dump(dict(inicio='perto', lugar={}, surpresa=None, tempo=[], luz=True, A=[dict(id=pid, controla=controla)] + list(com), B=B), open(c, 'w', encoding='utf-8'), ensure_ascii=False)
    quieto(ato.luta_nova, E, c, nome + '.json'); arq = os.path.join(d, nome + '.json'); S = json.load(open(arq, encoding='utf-8'))
    if forca is None: quieto(luta.corre, S)
    else:
        eu = next(f for f in S['L'] if f.get('id') == pid); S['fim'] = 'A'; S['luta_fechada'] = S['comecou'] = True
        for f, x in zip((f for f in S['L'] if f['lado'] == 'B'), forca):
            f.update(dict(feridas=f['feridas'] + [['braços', True]], tirou={eu['nome']: {'espada': 40}}, pv=f['pvmax'] // 3)); f.update(x if isinstance(x, dict) else dict(estado=x)); S['fim'] = x.get('_fim', 'A') if isinstance(x, dict) else S['fim']
            if f['estado'] in ('morto', 'caido'): f['pv'] = 0
    luta.salva(S, arq); L = quieto(ato.luta_fecha, E, S, arq); os.remove(arq); return S, _linhas(L)
def salteadores(n, nv, r): return [desafeto._homem(i, nv, r) for i in range(n)]
def veste(b):
    from itens import cat_i
    b = copy.deepcopy(b); ve = b.pop('veste'); g = lambda x: (x[0], cat_i(x[1])); return pessoas.veste(pessoas.padrao(b.pop('nome'), b.pop('nivel'), molde=b.pop('molde', 'guerreiro'), **b), arma=g(ve['arma']), armadura=g(ve['armadura']))
def guardas(n, nv): return [dict(nome=f'guarda {i + 1}', nivel=nv, molde='guerreiro', veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum'])) for i in range(n)]
@contextlib.contextmanager
def ninguem_morre(pid, conta):
    """(o ano do robô) quem joga bebe, recua e foge; o robô não. O que o mataria numa luta deixa-o caído, e a conta anda"""
    velho = ato.luta_fecha
    def fecha(E, S, arq=None):
        for f in S['L']:
            if f.get('id') == pid and f['estado'] == 'morto': f.update(estado='caido', pv=0, estavel=True); conta['quase morreu'] += 1
        return velho(E, S, arq)
    ato.luta_fecha = fecha
    try: yield
    finally: ato.luta_fecha = velho


# ---------- O ANO DO ROBÔ ----------
def ano(s, n_dias=364, sem=False):
    """o robô de uma Comum de luta (o Guarda-Linha), com dois guardas ao lado: treina todo dia, uma cena a cada sete semanas contra três salteadores (o ritmo do jogador de verdade: seis lutas em 310 dias), uma viagem a cada duas semanas, aceita o duelo de 45% para cima, e segue a
    missão da classe. As contas do ano. `sem`: o mesmo robô num mundo sem a marca da entrada (o de antes desta frente)"""
    E, pid = mundo(500 + s); sem and mestre(E, ['mundo', 'oculto', duelo.MARCO, 'poe', None]); E['relogio']['semente'] = 9000 + s; luta.semente(100 + s); C = collections.Counter(); p0 = mercado.prata_do_mundo(E); d0 = E['relogio']['dia']; nomes = {}; maxv = 0; desafios = []; firmada = None; erros = []; voltas = []
    hoje = lambda: E['relogio']['dia'] - d0; marca = lambda x: (E['gente'][pid].get('marca') or {}).get(x)
    def pilha():
        nonlocal maxv, firmada
        for k, x in E['gente'].items():
            if desafeto._m(x): nomes.setdefault(k, hoje())
        maxv = max(maxv, len(desafeto.todos(E)))
        if firmada is None and (E['gente'][pid].get('classe') or {}).get('degrau', 0) >= 1: firmada = hoje()
    def tenta(f, *a, **k):
        try: return quieto(f, *a, **k)
        except SystemExit as x: erros.append(str(x)[:140]); return None
    def viaja():
        es = [(e, o) for e, o in regiao.estradas(E, E['gente'][pid]['lugar']) if not E['lugares'][e].get('fechada')]
        if not es: return
        e, o = random.Random(E['relogio']['dia'] * 7 + s).choice(es); C['viagens'] += 1; viagem.ir(E, pid, o); g = 0
        while isinstance(marca('viagem'), dict) and g < 200:
            g += 1; v = marca('viagem'); enc = v.get('encontro') or {}
            if v['fase'] == 'anda': viagem.segue(E, pid)
            elif v['fase'] == 'encontro':
                if enc.get('desafeto'): voltas.append(enc['chance']); viagem.atacar(E, pid)
                elif enc.get('tipo') == 'bando' and E['gente'][pid]['moedas'] >= enc.get('taxa', 0): viagem.pagar(E, pid)
                else: viagem.fugir(E, pid)
            elif v['fase'] == 'luta': viagem.luta(E, pid, []); C['volta vencida'] += bool(enc.get('desafeto')) and not (marca('viagem') or {}).get('luta') and isinstance(marca('viagem'), dict)
    with ninguem_morre(pid, C):
        while hoje() < n_dias:
            w = hoje() // 7
            for _ in range(7):
                tenta(ato.treinar, E, pid, 2, 'espada'); tenta(ato.passa, E, pid, M.BLOCOS_DIA - 2, 'esperar', para=False); cuida(E, pid)
                for xid, x in caixa.abertos(E):
                    if x['pede'].startswith('um duelo a primeiro'): desafios.append(x['desde'] - d0); tenta(caixa.responde, E, xid, 'a' if duelo.chance(E, pid, x['de'], True) >= 0.45 else x['padrao'])
                    elif x['pede'].startswith('a vida'): C['na mão'] += 1; tenta(caixa.responde, E, xid, 'abab'[C['na mão'] % 2])
                    elif 'a prova do caminho' in x['pede'] or 'você escolha' in x['pede'] or 'volte à prova' in x['pede']: tenta(caixa.responde, E, xid, 'a')
                    else: tenta(caixa.responde, E, xid, x['padrao'])
                a = duelo._aberto(E, pid)
                if a and duelo._vivo(E, a['com']):
                    vai(E, pid, a['lugar']); r = tenta(corre_duelo, E, pid, a['com'], robo=True)
                    if r: C['duelos'] += 1; C['duelos vencidos'] += r[0]['fim'] == 'A'
                    cuida(E, pid)
                m = caminho._m(E, pid) or {}
                if m.get('fase') == 'aberto' and caminho.cumpriu(E, pid, m): vai(E, pid, E['gente'][m['quem']]['lugar']); tenta(caminho.mostra, E, pid)
                pilha()
            nv = E['gente'][pid]['nivel']; x = w % 7 == 0 and tenta(cena, E, pid, salteadores(3, max(2, int(nv * 0.7)), random.Random(1000 * s + w)), f'sem{w}', com=guardas(2, nv), controla=False); C['cenas'] += w % 7 == 0; C['cenas vencidas'] += bool(x and x[0]['fim'] == 'A'); pilha(); cuida(E, pid)
            if w % 2: tenta(viaja); pilha()
            if isinstance(marca('viagem'), dict): mestre(E, ['pessoa', pid, 'marca.viagem', 'poe', None])
            cuida(E, pid)
    return dict(s=s, dias=hoje(), nascem=sorted(nomes.values()), maxv=maxv, desafios=desafios, firmada=firmada, prata=mercado.prata_do_mundo(E) - p0, valida=estado.valida(E)[:1], C=dict(C), erros=collections.Counter(erros).most_common(4), voltas=[round(1 - x, 2) for x in voltas],
                caminho={k: v for k, v in (caminho._m(E, pid) or {}).items() if k in ('elo', 'fase', 'falhou', 'feito')}, nivel=E['gente'][pid]['nivel'], hab={k: (r['grau'], r['marcas']) for k, r in (E['gente'][pid].get('habilidades') or {}).items()})


# ==================== AS PROVAS ====================
def _par_de_builds(r):
    x, y = r.sample(PARES, 2); return dict(PB.da_build(*x), nome='Ana', id='a'), dict(PB.da_build(*y), nome='Bento', id='b')
def _duelos(n, semente, solta=False, resposta=None):
    """n duelos entre builds ao acaso, no automático. As contas: os mortos, os lados que usaram técnica, as rodadas"""
    r = random.Random(semente); C = collections.Counter(); luta.semente(semente)
    for _ in range(n):
        a, b = _par_de_builds(r); S = luta.nova([a], [b], 'perto', quieto=True); S['dureza'] = habilidade.dureza_luta(S); duelo.marca(S, 'Ana', 'Bento', solto=['Bento'] if solta else [])
        S['duelo']['resposta'] = resposta; luta.corre(S); luta._fecha_luta(S)
        C['mortos'] += sum(f['estado'] == 'morto' for f in S['L']); C['rodadas'] += S['r']; C['tecnica'] += sum(sum((f.get('hab_usos') or {}).values()) > 0 for f in S['L']); C['grave'] += any(fs[1] for f in S['L'] for fs in f['feridas'][f.get('feridas_antes', 0):])
        C['dureza'] = max(C['dureza'], max(S['dureza'].values())); C['cansou'] += S['fim'] == 'empate'; C['sério'] += S['duelo']['fase'] == 'serio'
    return C


def du1(n):
    a = _duelos(n, 77); b = _duelos(n, 78, True); c = _duelos(max(20, n // 4), 79, True, 'seguir')
    R = {f'{2 * n} duelos sem morte': a['mortos'] + b['mortos'] == 0, 'quatro em cada cinco lados usam uma técnica': a['tecnica'] + b['tecnica'] >= 0.78 * 4 * n, 'de duas a quatro rodadas': 1.8 <= a['rodadas'] / n <= 4.5, 'a dureza é a de uma luta pequena': max(a['dureza'], b['dureza']) <= X.DUREZA_MAX,
         'com "seguir", a morte existe': c['mortos'] > 0 and c['sério'] > 0, 'quase todo duelo tem vencedor': a['cansou'] <= 0.05 * n}
    return [_fim('DU1 O DUELO PELA REGRA: ninguém morre (nem com quem não segura a mão, se você para), e a técnica aparece', R,
                 f"mortos {a['mortos'] + b['mortos']} em {2 * n}; técnica em {_p((a['tecnica'] + b['tecnica']) / (4 * n))} dos lados; {a['rodadas'] / n:.1f} rodadas; ferida grave em {_p(a['grave'] / n)}; com \"seguir\", {_p(c['mortos'] / max(20, n // 4))} morrem".replace('.', ','))]


def du2(n):
    """a luta comum: com os ganchos e com eles arrancados, o mesmo registro linha por linha"""
    k = max(30, n // 3); fora = lambda *a, **kw: 0; velhos = desafeto.tirou, desafeto.guarda; D0 = luta._duelo
    def lote():
        r = random.Random(5); out = []; luta.semente(9)
        for i in range(k):
            a, b = _par_de_builds(r); S = luta.nova([a], [b], 'perto', quieto=True); S['mundo'] = True; luta.corre(S); luta._fecha_luta(S); out.append(zlib.crc32(json.dumps([S['fim'], S['r'], [(f['nome'], f['pv'], f['estado'], f['feridas']) for f in S['L']], S.get('log')], ensure_ascii=False, sort_keys=True, default=str).encode()))
        return out
    def nunca(): raise RuntimeError('o gancho do duelo acordou numa luta comum')
    try: luta._duelo = nunca; com = lote(); desafeto.tirou, desafeto.guarda = fora, fora; sem = lote()
    finally: desafeto.tirou, desafeto.guarda = velhos; luta._duelo = D0
    return [_fim('DU2 A LUTA SEM DUELO É A DE SEMPRE', {'o gancho do duelo não acorda': True, f'{k} lutas iguais com e sem a conta do dano': com == sem})]


def _para(E, pid):
    """o personagem num lugar com gente de arma por perto"""
    ls = collections.Counter(p['lugar'] for k, p in E['gente'].items() if duelo.duela(E, k)); vai(E, pid, max(ls, key=lambda l: (ls[l], l)))
def _dado(E, s): E['relogio']['semente'] = 7000 + s
def _pedido(E): xs = caixa.abertos(E); return xs[-1] if xs else (None, None)


def du3(n):
    R = {}; k = max(3, n // 60); vistos = []; E0, pid = mundo(); _para(E0, pid); mestre(E0, ['pessoa', pid, 'fama', 'soma', 500])      # (Dia 360) com nome no mundo: a inveja é motivo
    for s in range(k):
        E = copy.deepcopy(E0); _dado(E, s); xid = quieto(duelo.chega, E, pid)
        if not xid: continue
        x = E['caixa'][xid] if isinstance(E.get('caixa'), dict) and xid in E['caixa'] else dict(caixa.abertos(E))[xid]; q = E['gente'][x['de']]; vistos.append((E, xid, x, duelo.chance(E, pid, x['de'], True, n=X.ENSAIOS_DITOS)))
        R[f"{s}: da família não é"] = not gente._familia(E, pid, x['de']); R[f"{s}: a mão dele vai dita"] = duelo.diz_mao(E, x['de']) in x['motivo']; R[f"{s}: a chance dita é a medida"] = duelo.diz_chance(vistos[-1][3]) in x['motivo']
        R[f"{s}: a carta diz por que veio"] = any(z in x['motivo'] for z in ('veio por rixa', 'veio por rivalidade', 'veio por inveja'))
        R[f"{s}: veio até aqui"] = q['lugar'] == E['gente'][pid]['lugar']; R[f"{s}: estado inteiro"] = not estado.valida(E)
    ch = [c for *_, c in vistos]; R['chega quem é de força parecida'] = len(ch) >= k * 0.6 and all(X.BANDA[0] <= c <= X.BANDA[1] for c in ch)      # (a conferência: a faixa é a do número DITO; o ensaio de 40 só aponta)
    # (Dia 360, o jogador: "porque esse povo fica propondo duelo do nada?") sem motivo ninguém vem; a rixa é motivo, um "não" só não é, e o amigo não vem por inveja
    W = copy.deepcopy(E0); W['gente'][pid]['fama'] = 0; W['gente'][pid].pop('classe', None); W['gente'][pid].pop('classe2', None); R['sem motivo, ninguém desafia'] = not duelo._candidatos(W, pid) and quieto(duelo.chega, W, pid) is None
    z = next(q for q in sorted(W['gente']) if W['gente'][q].get('rival') and W['gente'][q]['estado'] == 'vivo' and duelo.duela(W, q)); W['gente'][z]['lugar'] = W['gente'][pid]['lugar']; mestre(W, *gente.lembra(W, z, pid, 'fechou a porta', -1)); R['um não só não é rixa'] = duelo.motivo(W, pid, z) is None
    mestre(W, *gente.lembra(W, z, pid, 'partiu a minha lâmina', -3)); R['a rixa é motivo, e diz qual'] = duelo.motivo(W, pid, z) == 'por rixa: partiu a minha lâmina'
    W = copy.deepcopy(E0); W['gente'][pid].pop('classe', None); W['gente'][pid].pop('classe2', None); W['gente'][z]['lugar'] = W['gente'][pid]['lugar']; R['a fama maior é motivo, e só de perto'] = 'inveja' in (duelo.motivo(W, pid, z) or '') and duelo.motivo(W, pid, z, X.INVEJA_LONGE + 1) is None; mestre(W, *gente.lembra(W, z, pid, 'me salvou', X.AMIGO)); R['o amigo não vem por inveja'] = duelo.motivo(W, pid, z) is None
    mao = sum(duelo.solto(E0, f'x{i}') for i in range(3000)) / 3000; R['1 em 10 não segura a mão'] = abs(mao - X.MAO_SOLTA) < 0.02
    if vistos:                                              # recusar, calar, aceitar e faltar; quem veio de fora volta
        E1, xid, x, _ = vistos[0]; nao = x['padrao']; de = x['de']
        E = copy.deepcopy(E0); mestre(E, ['pessoa', pid, 'pv', 'soma', -E['gente'][pid]['pv'] // 2]); y = quieto(duelo.chega, E, pid, de); y = dict(caixa.abertos(E))[y]['motivo'] if y else ''      # (o jogador de ofício) a carta fica dez dias aberta: o número do ferido leva o dia dele
        R[f'o ferido lê a conta do dia em que a carta veio ("{y[-60:]}")'] = f"com o corpo como estava no Dia {E['relogio']['dia']}" in y and 'hoje' not in y
        E = copy.deepcopy(E1); f0 = E['gente'][pid]['fama']; o0 = gente.opiniao(E, de, pid); quieto(caixa.responde, E, xid, nao); R['recusar custa 1 de fama'] = E['gente'][pid]['fama'] == f0 - 1; R['e o outro lembra'] = gente.opiniao(E, de, pid) < o0
        E = copy.deepcopy(E1); dias(E, pid, X.RESPOSTA - 1); R['um turno comprido não o vence calado'] = any(q == xid for q, _ in caixa.abertos(E))
        E = copy.deepcopy(E1); dias(E, pid, X.RESPOSTA + 2); R['calar é recusar'] = E['gente'][pid]['fama'] <= f0 - 1 and not duelo._aberto(E, pid)
        E = copy.deepcopy(E1); quieto(caixa.responde, E, xid, 'a'); a = duelo._aberto(E, pid); R['aceito, fica marcado'] = bool(a) and a['com'] == de and any('O duelo marcado' in l for l in duelo.mesa(E)); n0 = len(E['turno']['notas']); dias(E, pid, X.RESPOSTA + X.ESPERA + 2)
        R['faltar custa 2 de fama'] = E['gente'][pid]['fama'] <= f0 - 2 and not duelo._aberto(E, pid); casa = (E1['gente'][de]['marca'].get('duelo_casa') or {}).get('casa'); R['e o desafiante volta para casa'] = not casa or E['gente'][de]['lugar'] == casa
        E = copy.deepcopy(E1); mestre(E, ['pessoa', pid, 'marca.duelo', 'poe', dict(duelo._m(E, pid), seguidas=3)]); caixa_ = quieto(caixa.responde, E, xid, nao); x2 = quieto(duelo.chega, E, pid)
        if x2: y = dict(caixa.abertos(E))[x2]; c = duelo.chance(E, pid, y['de'], True); R['três vitórias seguidas chamam alguém mais forte'] = X.BANDA_FORTE[0] <= c <= X.BANDA_FORTE[1] and 'três' in y['motivo']
        R['quem já veio não volta logo'] = x['de'] not in [q for _, q in duelo._candidatos(E, pid)]
    return [_fim('DU3 O DESAFIO QUE CHEGA', R, f"chances {[round(c, 2) for c in ch]}; mão solta {_p(mao)}")]


def _adversario(E, pid, lo=0.2, hi=0.8, serve=lambda q: True):
    """alguém do mundo cuja chance cabe na faixa, trazido para junto dele"""
    for k in sorted((k for k in E['gente'] if duelo.duela(E, k) and duelo._em_casa(E, k) and not gente._familia(E, pid, k)), key=lambda k: (abs(E['gente'][k]['nivel'] - E['gente'][pid]['nivel']), k)):
        if serve(k) and lo <= duelo.chance(E, pid, k, True, n=24) <= hi: vai(E, k, E['gente'][pid]['lugar']); return k
def _duelo_dado(E, pid, k, aposta, vence, morto=False):
    """o duelo marcado com esta aposta, e o desfecho por mão do banco: quem perde começa na metade (ou morre, passada a regra). As linhas"""
    mestre(E, ['pessoa', pid, 'marca.duelo_marcado', 'poe', dict(com=k, de='ele', lugar=E['gente'][pid]['lugar'], ate=E['relogio']['dia'] + 5, aposta=aposta)]); d = _arq(); antes = set(os.listdir(d)); quieto(duelo.desafia, E, pid, k)
    arq = os.path.join(d, next(a for a in sorted(set(os.listdir(d)) - antes) if not a.endswith('_cena.json'))); S = json.load(open(arq, encoding='utf-8')); a, b = duelo._par(S); p = b if vence == 'A' else a; v = a if vence == 'A' else b
    if morto: S['duelo']['fase'] = 'serio'; p.update(estado='morto', pv=-5); S['fim'] = v['lado']; S['luta_fechada'] = True
    else:
        S['duelo']['solto'] = []; p['pv'] = duelo._limite(S, p); quieto(duelo.fim, S); S['luta_fechada'] = True
    luta.salva(S, arq); L = _linhas(quieto(ato.luta_fecha, E, S, arq)); os.remove(arq); return S, L


def du4(n):
    R = {}; E0, pid = mundo(); _para(E0, pid); nivel(E0, pid, 8); k = _adversario(E0, pid, serve=lambda q: duelo.tecnica_de(E0, pid, q)); rico = max((q for q in E0['gente'] if q not in (pid, k)), key=lambda q: E0['gente'][q].get('moedas') or 0)
    mestre(E0, ['pessoa', rico, 'moedas', 'soma', -80], ['pessoa', pid, 'moedas', 'soma', 40], ['pessoa', k, 'moedas', 'soma', 40]); P0 = mercado.prata_do_mundo(E0); G0 = E0['gente']
    I0 = E0['itens']['itens']; minha = estado.pecas(E0, pid)['arma']['id']; tec = duelo.tecnica_de(E0, pid, k); outra = next((i for i, it in sorted(I0.items()) if it.get('dono') == k and it.get('tipo') in X.PECAS), None)
    for v in 'AB':
        s = 1 if v == 'A' else -1
        E = copy.deepcopy(E0); S, L = _duelo_dado(E, pid, k, dict(t='prata', n=20), v); R[f'a prata: {v}'] = E['gente'][pid]['moedas'] - G0[pid]['moedas'] == 20 * s and G0[k]['moedas'] - E['gente'][k]['moedas'] == 20 * s; R[f'a prata do mundo: {v}'] = mercado.prata_do_mundo(E) == P0
        R[f'a fama de quem venceu: {v}'] = (E['gente'][pid if v == 'A' else k].get('fama') or 0) - (G0[pid if v == 'A' else k].get('fama') or 0) == X.FAMA_VENCE; R[f'a notícia corre: {v}'] = 'duelo' in json.dumps(E['mundo'].get('noticias') or E['mundo'], ensure_ascii=False)
        R[f'ninguém preso nem morto: {v}'] = all(E['gente'][q]['estado'] == 'vivo' for q in (pid, k)) and not estado.valida(E)
        if outra: E = copy.deepcopy(E0); _duelo_dado(E, pid, k, dict(t='peca', item=minha, contra=outra), v); I = E['itens']['itens']; R[f'a peça: {v}'] = (I[outra]['dono'], I[minha]['dono']) == ((pid, pid) if v == 'A' else (k, k)) and not estado.valida(E)
        E = copy.deepcopy(E0); _duelo_dado(E, pid, k, dict(t='peca', item=minha, n=15), v); R[f'a peça contra prata: {v}'] = (E['gente'][pid]['moedas'] - G0[pid]['moedas'] == 15) if v == 'A' else E['itens']['itens'][minha]['dono'] == k; R[f'a prata do mundo, peça: {v}'] = mercado.prata_do_mundo(E) == P0
        if tec: E = copy.deepcopy(E0); S, L = _duelo_dado(E, pid, k, dict(t='tecnica', item=minha, k=tec), v); R[f'a técnica: {v}'] = (tec in (E['gente'][pid]['marca'].get('vencidas') or []) and any('habilidade.py copia' in l for l in L)) if v == 'A' else E['itens']['itens'][minha]['dono'] == k
    if tec: R['a técnica ganha se treina de verdade'] = False; R['a aposta da técnica diz o que se ganha com ela'] = 'vencendo, dá para copiá-la' in duelo.diz_aposta(E0, pid, k, dict(t='tecnica', item=minha, k=tec))      # (o jogador de ofício)
    if tec:
        E = copy.deepcopy(E0); _duelo_dado(E, pid, k, dict(t='tecnica', item=minha, k=tec), 'A'); cuida(E, pid)
        try: quieto(habilidade.copia, E, pid, tec, k); R['a técnica ganha se treina de verdade'] = True
        except SystemExit as e: R['a técnica ganha se treina de verdade: ' + str(e)[:80]] = False; R.pop('a técnica ganha se treina de verdade')
    for nome_, ap in (('mais prata do que tem', '99999'), ('peça que não é dele', 'it_nenhum'), ('o que não existe', 'o_castelo')):
        t = recusa(duelo.desafia, copy.deepcopy(E0), pid, k, ap); R[f'recusa: {nome_}'] = bool(t) and t.endswith('Nada mudou.')
    longe = next(q for q in sorted(G0) if G0[q]['estado'] == 'vivo' and G0[q]['lugar'] != G0[pid]['lugar'] and duelo.duela(E0, q)); manso = next(q for q in sorted(G0) if G0[q]['estado'] == 'vivo' and G0[q].get('papel') not in X.PAPEIS and not duelo.duela(E0, q) and q != pid); E = copy.deepcopy(E0); vai(E, manso, G0[pid]['lugar'])
    R['recusa: quem está longe'] = (recusa(duelo.desafia, copy.deepcopy(E0), pid, longe) or '').endswith('Nada mudou.'); R['recusa: quem não vive de arma'] = 'não há honra' in (recusa(duelo.desafia, E, pid, manso) or '')
    E = copy.deepcopy(E0); mestre(E, ['pessoa', pid, 'pv', 'soma', -int(estado.pv_max(E['gente'][pid]) * 0.4)]); R['recusa: ferido demais'] = 'um duelo pede 75%' in (recusa(duelo.desafia, E, pid, k) or '')
    E = copy.deepcopy(E0); corre_duelo(E, pid, k); cuida(E, pid); cuida(E, k); R['um desafio seu a cada 28 dias em cada lugar'] = 'outro desafio seu só no Dia' in (recusa(duelo.desafia, E, pid, k) or '')
    import itens                                            # a troca é justa: todo lutador do mundo, a faca velha e a peça boa, do mais fraco ao mais forte (sem isto, uma faca de 10 de prata valia um escudo de 180)
    fora = []; pos = collections.Counter()
    for c in (0.3, 0.45, 0.5, 0.6, 0.62, 0.7, 0.8):
        for it in (itens.item('arma', 0, 'faca', familia='adaga'), itens.item('arma', 0, 'espada', familia='espada'), itens.item('armadura', 1, 'couro', material='couro'), itens.item('arma', 2, 'espada', familia='espada')):
            v = duelo._valor(it)
            for q in sorted(G0):
                if not duelo.duela(E0, q): continue
                x = duelo._contra(E0, q, it, c); w = duelo._valor(I0[x['contra']]) if x and 'contra' in x else x['n'] if x else None; pos['nada' if w is None else 'peça' if 'contra' in x else 'prata'] += 1
                if w is not None and (not X.PECA_RAZAO[0] * v - 1 <= w <= X.PECA_RAZAO[1] * v or c * w - (1 - c) * v > 0.26 * v or c >= 0.7 or w > (G0[q].get('moedas') or 0) and 'n' in x): fora.append((c, it['nome'], v, q, w))
    R['a peça dele vale perto da sua, e a aposta não é mina'] = not fora and pos['peça'] > 0 and pos['prata'] > 0
    t = duelo.chance; pobre = next(i for i, it in sorted(I0.items()) if it.get('dono') == pid and it.get('tipo') in X.PECAS)
    try: duelo.chance = lambda *a, **b: 0.75; y = recusa(duelo.desafia, copy.deepcopy(E0), pid, k, pobre) or ''; R['quem sabe que perde não põe peça, e diz quanta prata aceita'] = 'não põe peça na mesa' in y and 'aceita até' in y and y.endswith('Nada mudou.')
    finally: duelo.chance = t
    return [_fim('DU4 A APOSTA', R, f"técnica na mesa: {tec}; contra a sua peça, {dict(pos)}" + (f'; fora: {fora[:4]}' if fora else ''))]



def _cli(d, *a):
    r = subprocess.run([sys.executable] + [str(x) for x in a], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=d, PYTHONDONTWRITEBYTECODE='1'), capture_output=True, text=True, timeout=600); return r.returncode, r.stdout + r.stderr
def _disco(d): return {a: open(os.path.join(d, a), encoding='utf-8').read() for a in sorted(os.listdir(d)) if a.endswith('.json')}


def du5(n):
    """a linha de comando de verdade, num save de rascunho: a lista, a conta, a recusa, o duelo com as ordens de agora, o que para e pergunta, o que se rende"""
    R = {}; E0, pid = mundo(); _para(E0, pid); nivel(E0, pid, 8); eu = E0['gente'][pid]['nome']; k = _adversario(E0, pid, serve=lambda q: not duelo.solto(E0, q)); quem = E0['gente'][k]['nome']; frouxo = _adversario(E0, pid, serve=lambda q: duelo.solto(E0, q) and q != k)
    @contextlib.contextmanager
    def save(E):
        with pasta() as d: estado.grava(E); yield d
    def joga(d, arq, ordem, mais=()):
        """as ordens até o fim: (as saídas, quantas vezes parou para perguntar)"""
        out = []; pausas = 0; o = ordem
        for _ in range(40):
            c, t = _cli(d, 'ato.py', 'luta', 'roda', arq, f'{eu}: {o}', *mais); out.append(t)
            if c or 'O DUELO: ' in t: return out, pausas
            if 'DUELO PARADO' in t:
                pausas += 1; R.setdefault('parado, diz as duas ordens', f'`{eu}: parar`' in t and f'`{eu}: seguir`' in t)
                c, t = _cli(d, 'ato.py', 'luta', 'roda', arq, f'{eu}: atacar'); R.setdefault('parado, outra ordem é recusada', c != 0 and 'está parado' in t); o = joga.resposta
            else: o = ordem
        return out, pausas
    joga.resposta = 'parar'
    with save(E0) as d:
        c, t = _cli(d, 'ato.py', 'duelo'); R['a lista diz quem aceita, a chance e a mão'] = c == 0 and 'QUEM ACEITA UM DUELO' in t and quem in t and 'a sua chance é de uns' in t and 'medida mais de perto' in t and X.DIZ_LIMPO in t
        antes = _disco(d); c, t = _cli(d, 'ato.py', 'duelo', quem, 'chance'); R['a conta não muda nada'] = c == 0 and 'Para valer: `ato.py duelo' in t and _disco(d) == antes
        c, t = _cli(d, 'ato.py', 'duelo', quem, 'aposta=99999'); R['a aposta que não cabe é recusada, e o disco fica igual'] = c != 0 and 'Nada mudou.' in t and _disco(d) == antes
        c, t = _cli(d, 'ato.py', 'duelo', quem, 'apostta=5'); R['a palavra errada é recusada'] = c != 0 and 'Nada mudou.' in t and _disco(d) == antes
        c, t = _cli(d, 'ato.py', 'duelo', quem); t0 = t; R['o desafio abre a luta'] = c == 0 and 'O DUELO:' in t and 'A sua chance:' in t and 'DUELO a primeiro sangue' in t; arq = next(a for a in os.listdir(os.path.join(d, 'lutas')) if a.startswith('duelo_') and not a.endswith('_cena.json'))
        c, t = _cli(d, 'ato.py', 'luta', 'roda', arq, f'{eu}: parar'); R['correndo, "parar" é recusado'] = c != 0 and 'Nada rolou' in t
        out, _ = joga(d, arq, f'atacar {quem}'); R['as ordens de agora aparecem no duelo'] = 'ORDENS DE AGORA' in t0 or any('ORDENS DE AGORA' in x for x in out); t = '\n'.join(out); E = quieto(estado.carrega); R['acaba, e diz quem venceu'] = 'O DUELO: ' in t and ('duelo a primeiro sangue' in t); R['o que ficou no disco é inteiro'] = not estado.valida(E) and not estado.luta_aberta(E) and sum((duelo._m(E, pid).get('conta') or {}).values()) == 1
        R['ninguém morreu'] = all(E['gente'][q]['estado'] == 'vivo' for q in (pid, k)); R['a prata é a mesma'] = mercado.prata_do_mundo(E) == mercado.prata_do_mundo(E0); c, t = _cli(d, 'ato.py', 'duelo'); R['a lista conta os seus duelos'] = 'Os seus duelos: ' in t
    with save(E0) as d:
        _cli(d, 'ato.py', 'duelo', quem); arq = next(a for a in os.listdir(os.path.join(d, 'lutas')) if a.startswith('duelo_') and not a.endswith('_cena.json')); c, t = _cli(d, 'ato.py', 'luta', 'roda', arq, f'{eu}: render'); E = quieto(estado.carrega)
        R['render acaba o duelo, e ninguém fica preso'] = f'{eu} baixou a arma' in t and (duelo._m(E, pid).get('conta') or {}).get('perdeu') == 1 and E['gente'][pid]['estado'] == 'vivo' and not estado.valida(E)
    parou = 0; seguiu = 0
    if frouxo:
        E1 = copy.deepcopy(E0); vai(E1, frouxo, E1['gente'][pid]['lugar']); nm = E1['gente'][frouxo]['nome']
        for tentativa in range(max(4, n // 40)):
            joga.resposta = 'seguir' if parou else 'parar'
            with save(E1) as d:
                c, t = _cli(d, 'ato.py', 'duelo', nm); R['quem não segura a mão é dito antes'] = X.DIZ_SOLTA in t; arq = next(a for a in os.listdir(os.path.join(d, 'lutas')) if a.startswith('duelo_') and not a.endswith('_cena.json')); out, p = joga(d, arq, f'atacar {nm}'); E = quieto(estado.carrega)
                if not p: continue
                if joga.resposta == 'parar': parou += 1; R['parar acaba pela regra, sem morte'] = all(E['gente'][q]['estado'] == 'vivo' for q in (pid, frouxo)) and not estado.valida(E)
                else: seguiu += 1; R['seguir vira luta de verdade'] = 'daqui em diante é luta de verdade' in '\n'.join(out) and not estado.valida(E)
            if parou and seguiu: break
        R['o duelo parou e perguntou'] = parou > 0
    return [_fim('DU5 PELA LINHA DE COMANDO: o duelo do começo ao fim, com as ordens de agora', R, f'parou {parou}, seguiu {seguiu}')]


def du6(n):
    """seguir até o fim e matar: sem fama, com a casa do morto contra; a aposta é de quem ficou de pé, e sai do que caiu com o morto"""
    R = {}; E0, pid = mundo(); _para(E0, pid); nivel(E0, pid, 8); casa = lambda q: [x for x in E0['gente'] if x not in (pid, q) and E0['gente'][x]['estado'] == 'vivo' and gente._familia(E0, q, x)]
    k = _adversario(E0, pid, 0, 1, lambda q: casa(q) and (E0['gente'][q].get('moedas') or 0) >= 20 and (E0['gente'][q].get('fama') or 0) >= 1) or _adversario(E0, pid, 0, 1, casa); vai(E0, k, E0['gente'][pid]['lugar']); G0 = E0['gente']; P0 = mercado.prata_do_mundo(E0); v = min(20, G0[k]['moedas'], G0[pid]['moedas'])
    E = copy.deepcopy(E0); S, L = _duelo_dado(E, pid, k, dict(t='prata', n=v), 'A', True); t = ' '.join(L)
    R['o outro morreu, e o estado está inteiro'] = E['gente'][k]['estado'] == 'morto' and not estado.valida(E); R['matar não dá fama'] = (E['gente'][pid].get('fama') or 0) <= (G0[pid].get('fama') or 0) and 'a morte não dá fama' in t
    R['a casa do morto não esquece'] = all(gente.opiniao(E, x, pid) < gente.opiniao(E0, x, pid) for x in casa(k)); R['a aposta é paga, com a prata que caiu'] = E['gente'][pid]['moedas'] - G0[pid]['moedas'] == v and f'leva {v} de prata' in t; R['a prata do mundo é a mesma'] = mercado.prata_do_mundo(E) == P0
    R['a notícia diz que passou da regra'] = 'passou da regra' in json.dumps(E['mundo'], ensure_ascii=False) or 'passou da regra' in t
    outra = next((i for i, it in sorted(E0['itens']['itens'].items()) if it.get('dono') == k and it.get('tipo') in X.PECAS and it.get('uso') not in ('arma', 'foco')), None) or estado.pecas(E0, k)['arma']['id']; minha = estado.pecas(E0, pid)['arma']['id']
    E = copy.deepcopy(E0); _duelo_dado(E, pid, k, dict(t='peca', item=minha, contra=outra), 'A', True); R['a peça do morto é de quem venceu'] = E['itens']['itens'][outra].get('dono') == pid and not E['itens']['itens'][outra].get('corpo') and not estado.valida(E)
    E = copy.deepcopy(E0); S, L = _duelo_dado(E, pid, k, dict(t='peca', item=minha, contra=outra), 'B', True); R['se morre o personagem, o estado aguenta'] = E['gente'][pid]['estado'] == 'morto' and E['itens']['itens'][minha].get('dono') == k and not estado.valida(E)
    S = json.loads(json.dumps(S)); S['duelo']['fase'] = 'regra'; R['a luta de verdade não é "pela regra"'] = duelo.pela_regra(S) and not duelo.pela_regra(dict(S, duelo=dict(S['duelo'], fase='serio')))
    return [_fim('DU6 MATAR NUM DUELO: sem fama, com inimigos', R)]


def _solta_luta(E, pid, B, forca, marca=None):
    """o fim de uma luta posta à mão (sem mundo em volta da luta): quem ganha nome? `marca`: a viagem, a caça ou a masmorra em que ela aconteceu. (a luta, as linhas)"""
    A = [estado.lutador(E, pid)]; S = luta.nova(A, B, quieto=True); S['mundo'] = True; S['fim'] = 'A'; m = E['gente'][pid]['marca']
    for f, x in zip((f for f in S['L'] if f['lado'] == 'B'), forca):
        f.update(dict(feridas=f['feridas'] + [['pernas', False]], tirou={S['L'][0]['nome']: {'espada': 30}}, pv=max(1, f['pvmax'] // 3))); f.update(x if isinstance(x, dict) else dict(estado=x)); S['fim'] = x.get('_fim', 'A') if isinstance(x, dict) else S['fim']
    if marca: m.update(marca)
    try: L = quieto(desafeto.nasce, E, S)
    finally:
        for x in marca or {}: m.pop(x, None)
    return S, L
def _goblins(n):
    import criaturas; return criaturas.bando('goblin', random.Random(4), n=n)
def _novo(E): ds = desafeto.todos(E, True); return ds[-1] if ds else None


def du7(n):
    R = {}; E0, pid = mundo(); _para(E0, pid); P0 = mercado.prata_do_mundo(E0); r = random.Random(3); B3 = salteadores(3, 6, r); G = lambda E, d: E['gente'][d]; M_ = lambda E, d: desafeto._m(E['gente'][d])
    # a cena: o que escapou, o mais forte; a cicatriz, o medo, a lição
    E = copy.deepcopy(E0); B = copy.deepcopy(B3); B[1]['nivel'] = 9; S, L = cena(E, pid, B, forca=['fugiu', 'fugiu', 'morto']); ds = desafeto.todos(E); d = ds[0] if ds else None; t = ' '.join(L)
    R['quem escapou ganha nome, e a mesa diz'] = len(ds) == 1 and 'UM DELES ESCAPOU, e tem nome: ' + G(E, d)['nome'] in t; R['é o mais forte dos que escaparam'] = bool(d) and G(E, d)['nivel'] == 9
    R['a cicatriz é a da ferida'] = M_(E, d)['ferida'] == ['braços', True] and X.CICATRIZ['braços'][1][0] in desafeto.diz(E, d); R['o medo e a lição são do que o feriu'] = (M_(E, d)['medo'], M_(E, d)['licao']) == ('espada', 'espada')
    R['volta em 7 a 28 dias'] = X.VOLTA[0] <= M_(E, d)['volta'] - E['relogio']['dia'] <= X.VOLTA[1]; R['quer mal a ele'] = gente.degrau(E, d, pid)[0] == 'inimigo'; R['nada nasce do nada (a cena)'] = mercado.prata_do_mundo(E) == P0 and not estado.valida(E)
    R['a mesa diz numa linha, sem o dia'] = len(desafeto.mesa(E)) == 1 and str(M_(E, d)['volta']) not in desafeto.mesa(E)[0]; R['o dia, só na folha do Mestre'] = any(f"Dia {M_(E, d)['volta']}" in x for x in desafeto.so_mestre(E))
    W = copy.deepcopy(E); W['relogio']['dia'] += 7; calada = not desafeto.mesa(W); quieto(desafeto._cresce, W, d); R['passada a semana a mesa se cala, até ele esperar na estrada'] = calada and len(desafeto.mesa(W)) == 1 and 'já espera na estrada' in desafeto.mesa(W)[0]
    n0 = len(E['gente']); S, L = cena(E, pid, B3, 'c2', forca=['fugiu'] * 3); R['um só a cada 75 dias'] = len(E['gente']) == n0
    E['relogio']['dia'] += X.ENTRE; cena(E, pid, B3, 'c3', forca=['fugiu'] * 3); R['passados os dias, outro'] = len(E['gente']) == n0 + 1; E['relogio']['dia'] += X.ENTRE; cena(E, pid, B3, 'c4', forca=['fugiu'] * 3); E['relogio']['dia'] += X.ENTRE; n3 = len(desafeto.todos(E)); cena(E, pid, B3, 'c5', forca=['fugiu'] * 3); R['nunca mais de 3 vivos'] = n3 == len(desafeto.todos(E)) == X.VIVOS
    # quem caiu e não morreu
    E = copy.deepcopy(E0); S, L = cena(E, pid, B3, 'c6', forca=['caido', 'morto', 'morto']); d = _novo(E); xid, x = _pedido(E); R['na cena, o caído que respira está na sua mão'] = bool(d) and M_(E, d)['fim'] == desafeto.NA_MAO and 'AINDA RESPIRA' in ' '.join(L) and x['de'] == d and sorted(x['opcoes']) == ['a', 'b', 'c'] and not estado.valida(E)
    B = copy.deepcopy(B3); B[0]['nome'] = 'sargento da guarda'; E = copy.deepcopy(E0); S, L = cena(E, pid, B, 'c7', forca=['caido', 'morto', 'morto']); xid, x = _pedido(E); R['quem a guarda não procura não vai para a forca'] = sorted(x['opcoes']) == ['a', 'b'] and 'guarda' not in ' '.join(x['opcoes'].values()) and x['padrao'] == 'a'
    E = copy.deepcopy(E0); S, L = cena(E, pid, B3, 'c8', forca=[dict(estado='caido', _fim='B'), dict(estado='pe', _fim='B'), dict(estado='pe', _fim='B')]); d = _novo(E); R['com o campo deles, o caído volta por si'] = bool(d) and M_(E, d)['fim'] is None and 'UM DOS CAÍDOS VIVEU' in ' '.join(L)
    # quem não ganha nome: o morto, o bicho, quem já tem nome
    E = copy.deepcopy(E0); cena(E, pid, B3, 'c9', forca=['morto'] * 3); R['morto não volta'] = not desafeto.todos(E, True)
    import bichos
    E = copy.deepcopy(E0); _solta_luta(E, pid, [bichos.bicho('lobo', nome='lobo 1')], ['fugiu']); R['bicho não ganha nome'] = not desafeto.todos(E, True)
    E = copy.deepcopy(E0); k = next(q for q in sorted(E['gente']) if duelo.duela(E, q) and not gente._familia(E, pid, q)); _solta_luta(E, pid, [estado.lutador(E, k)], ['fugiu']); R['quem já é do mundo não vira outro'] = not desafeto.todos(E, True)
    # as contas: o bando da estrada, o ermo da caça, a sala da masmorra
    Ls = E0['lugares']; est = max((l for l in Ls if Ls[l].get('tipo') == 'estrada'), key=lambda l: (Ls[l].get('bando', 0), l)); E = copy.deepcopy(E0)
    if E['lugares'][est].get('bando', 0) < 3: mestre(E, ['lugar', est, 'bando', 'soma', 3 - E['lugares'][est].get('bando', 0)])
    rico = max(E['gente'], key=lambda q: E['gente'][q].get('moedas') or 0); mestre(E, ['pessoa', rico, 'moedas', 'soma', -30], ['estoque', est, 'prata', 'soma', 30]); P1 = mercado.prata_do_mundo(E); b0, s0 = E['lugares'][est]['bando'], E['lugares'][est]['estoque']['prata']
    _solta_luta(E, pid, [veste(b) for b in B3], ['fugiu', 'morto', 'morto'], dict(viagem=dict(estrada=est, encontro=dict(tipo='bando', n=3)))); d = _novo(E); l = E['lugares'][est]
    R['da estrada: sai do bando, com a parte dele da prata'] = bool(d) and l['bando'] == b0 - 1 and E['gente'][d]['moedas'] == int(s0 / b0) and mercado.prata_do_mundo(E) == P1 and M_(E, d)['estrada'] == est and not estado.valida(E)
    E = copy.deepcopy(E0); _solta_luta(E, pid, [veste(b) for b in B3], ['caido', 'morto', 'morto'], dict(viagem=dict(estrada=est, encontro=dict(tipo='bando', n=3)))); R['na estrada, o caído é rematado (a regra de lá)'] = not desafeto.todos(E, True)
    for onde, faz in (('ermo', lambda l: dict(caca=dict(ermo=l))), ('sala', lambda l: dict(masmorra=dict(encontro=dict(sala=l))))):
        E = copy.deepcopy(E0); l = next((x for x in sorted(Ls) if Ls[x].get('tipo') == onde and (Ls[x].get('bichos') or {}).get('goblin', 0) > 0), None)
        if not l: l = next(x for x in sorted(Ls) if Ls[x].get('tipo') == onde and isinstance(Ls[x].get('bichos'), dict)); mestre(E, ['lugar', l, 'bichos.goblin', 'soma', 4])
        g0 = E['lugares'][l]['bichos']['goblin']; _solta_luta(E, pid, _goblins(2), ['fugiu', 'morto'], faz(l)); d = _novo(E); R[f'goblin, de {onde}: sai da conta'] = bool(d) and E['lugares'][l]['bichos'].get('goblin', 0) == g0 - 1 and M_(E, d)['especie'] == 'goblin' and desafeto.diz(E, d).startswith('goblin') and not estado.valida(E) and mercado.prata_do_mundo(E) == P0
    return [_fim('DU7 O INIMIGO QUE NASCE', R)]


def melhora(E, pid, cat):
    """as peças em uso dele passam a ser desta categoria (por mão do banco: mede-se a luta, não a oficina)"""
    import itens
    for i, it in E['itens']['itens'].items():
        if it.get('dono') == pid and it.get('uso') and it.get('tipo') in ('arma', 'armadura', 'escudo'):
            n = itens.item(it['tipo'], cat, it['nome'], **{k: it[k] for k in ('familia', 'material') if it.get(k)}); it.update({k: v for k, v in n.items() if k not in ('nome', 'historia', 'id', 'dono', 'uso', 'onde')})


def _volta(s, nv, ensaios=48, cat=0):
    """um inimigo que nasce de uma cena e volta: (a chance dele, medida à parte; quantos homens traz; o encontro; o mundo). `cat`: a categoria das peças do personagem"""
    E, pid = mundo(400 + s % 3, 2 if s % 2 else 1); _dado(E, s); nivel(E, pid, nv); cat and melhora(E, pid, cat); r = random.Random(s); luta.semente(700 + s); cena(E, pid, salteadores(2, max(3, nv // 2), r), forca=['fugiu', 'morto']); d = _novo(E)
    if not d: return None
    quieto(desafeto._cresce, E, d); e, o = regiao.estradas(E, E['gente'][pid]['lugar'])[0]; v = dict(estrada=e, sai=E['gente'][pid]['lugar'], para=o, feitos=0, longe=2, com=[], fase='anda', desde=estado.agora(E)); enc = desafeto._encontro(E, pid, v, d); c = desafeto._ensaia(E, [pid], desafeto.lado_b(E, enc), desafeto._m(E['gente'][d]), enc['escuro'], 99 + s, ensaios)
    return 1 - c, enc['n'] - 1, enc, E, pid, d, v


def du8(n):
    R = {}; k = max(3, n // 50); mais = []
    for nv in (5, 12, 25):
        xs = [x for x in (_volta(s, nv) for s in range(k)) if x]; m = statistics.mean(x[0] for x in xs); R[f'no nível {nv}, ele vence de 35 a 50% ({_p(m)})'] = 0.35 - 0.12 / k ** 0.5 <= m <= 0.50 + 0.12 / k ** 0.5; R[f'no nível {nv}, traz no máximo 3'] = all(0 <= x[1] <= 3 for x in xs); mais.append(f"nível {nv}: {_p(m)}, homens {[x[1] for x in xs]}")
        R[f'no nível {nv}, a chance dita é a medida'] = statistics.mean(abs((1 - x[2]['chance']) - x[0]) for x in xs) <= 0.17
    p, h, enc, E, pid, d, v = _volta(1, 8); t = desafeto.le(E, enc, v, 'a conta da fuga'); m = desafeto._m(E['gente'][d]); R['o encontro diz quem é, a chance e as ordens'] = E['gente'][d]['nome'].upper() in t and duelo.diz_chance(enc['chance']) in t and '`viagem.py atacar`' in t and '`viagem.py fugir`' in t
    S = luta.nova([estado.lutador(E, pid)], [estado.lutador(E, d)], quieto=True); f = S['L'][1]; f['licao'] = 'espada'; a = S['L'][0]; w = luta.arma_de(S, a); fam = desafeto._fonte(S, w); f['licao'] = fam; R['a lição: +2 contra a arma que o feriu'] = desafeto.guarda(S, f, w) == X.LICAO; f['licao'] = 'nenhuma'; R['e nada contra outra'] = desafeto.guarda(S, f, w) == 0
    c0 = f.get('coragem', 0); pegou = desafeto.tempera(S, f['nome'], dict(m, medo=fam, ferida=None)); R['o medo: −4 na coragem diante do que ele teme'] = pegou and f['coragem'] == c0 + X.MEDO; S = luta.nova([estado.lutador(E, pid)], [estado.lutador(E, d)], quieto=True); f = S['L'][1]; R['e nada se você trocou de arma'] = not desafeto.tempera(S, f['nome'], dict(m, medo='arco' if fam != 'arco' else 'espada', ferida=None))
    d0 = f['def_fixa']; desafeto.tempera(S, f['nome'], dict(m, medo=None, ferida=['pernas', True])); R['a cicatriz pesa: a perna dura, −2 na Defesa'] = f['def_fixa'] == d0 - 2
    return [_fim('DU8 A VOLTA DELE', R, ' · '.join(mais))]


def du9(n):
    """solto, entregue, morto: K dados do mundo para cada letra, na primeira e na segunda vez"""
    R = {}; k = max(10, n // 6); p, h, enc, E0, pid, d, v = _volta(2, 8); mestre(E0, ['pessoa', pid, 'fama', 'soma', 4 - (E0['gente'][pid].get('fama') or 0)]); G0 = E0['gente'][pid]; P0 = mercado.prata_do_mundo(E0); hoje = E0['relogio']['dia']; C = collections.Counter(); ruim = []; aviso = {}
    for solto_ in (0, 1):
        for letra in 'abc':
            for s in range(k):
                E = copy.deepcopy(E0); _dado(E, s); m = desafeto._m(E['gente'][d]); mestre(E, desafeto._poe(d, dict(m, solto=solto_, voltas=1, pronto=False, fim=desafeto.NA_MAO, ate=hoje + 3, para=E['gente'][pid]['lugar']))); L = quieto(desafeto.decide, E, pid, dict(desafeto=d)); xid, x = _pedido(E); aviso[solto_] = x['opcoes']; quieto(caixa.responde, E, xid, letra); q = E['gente'][d]; m = desafeto._m(q)
                fim = 'jurou' if m.get('fim') == desafeto.LADO else 'morto' if q['estado'] == 'morto' else 'volta' if m.get('fim') is None else m['fim']; C[solto_, letra, fim] += 1; df = (E['gente'][pid].get('fama') or 0) - 4
                if estado.valida(E) or mercado.prata_do_mundo(E) != P0 or df != dict(a=0, b=X.FAMA_PRESO, c=X.FAMA_MATA)[letra]: ruim.append((solto_, letra, fim, df, estado.valida(E)[:1]))
                if fim == 'jurou' and 'jurado' not in R: R['jurado'] = (E['gente'][pid].get('lacos') or {}).get(d) == 'jurado' and not desafeto.mesa(E); n0 = len(E['turno']['notas']); dias(E, pid, 1); R['quem jurou: a mesa fica sabendo'] = any('jurou a vida' in y for y in E['turno']['notas'][n0:])
    R['cada letra deixa o estado, a prata e a fama certos'] = not ruim; R['solto uma vez, ele sempre volta'] = C[0, 'a', 'volta'] == k; j = C[1, 'a', 'jurou'] / k; f = (C[0, 'b', 'volta'] + C[1, 'b', 'volta']) / (2 * k); R['solto duas vezes, perto de 1 em 4 jura'] = abs(j - X.LADO) <= 1.3 / k ** 0.5; R['à guarda, perto de 1 em 5 foge'] = abs(f - X.FOGE) <= 1.0 / k ** 0.5 and C[0, 'b', 'morto'] > 0; R['morto, fica morto'] = C[0, 'c', 'morto'] == C[1, 'c', 'morto'] == k
    R['a letra diz a chance'] = '1 em 4' in aviso[1]['a'] and '1 em 4' not in aviso[0]['a'] and '1 em 5' in aviso[0]['b'] and 'custa 1 de fama' in aviso[0]['c']
    E = copy.deepcopy(E0); m = desafeto._m(E['gente'][d]); mestre(E, desafeto._poe(d, dict(m, voltas=1, pronto=False, fim=desafeto.NA_MAO, ate=hoje + X.DECIDE + 1, para=E['gente'][pid]['lugar']))); quieto(desafeto.decide, E, pid, dict(desafeto=d)); xid, x = _pedido(E)
    preso = any(xid in y for y in caixa.recusa_fecha(E)); quieto(caixa.pergunta, E, xid); R['o turno não fecha sem a pergunta à mesa'] = preso and not any(xid in y for y in caixa.recusa_fecha(E))
    # três voltas, e acabou: a viagem inteira, com ele no caminho
    E = copy.deepcopy(E0); vi = 0
    for volta in range(X.VOLTAS + 1):
        if desafeto._m(E['gente'][d]).get('fim') or E['gente'][d]['estado'] != 'vivo': break
        m = desafeto._m(E['gente'][d]); mestre(E, desafeto._poe(d, dict(m, pronto=True))); v_ = dict(v, sai=E['gente'][pid]['lugar'], encontro=enc, fase='luta', luta='x'); S = luta.nova([estado.lutador(E, pid)], [estado.lutador(E, d)], quieto=True); S['fim'] = 'A'; S['L'][1]['estado'] = 'fugiu'
        ef, L, _ = desafeto.contas(E, pid, v_, enc, S, True, [pid], 0); mestre(E, *ef); vi += 1; m = desafeto._m(E['gente'][d])
    R['três voltas, e ele desiste'] = vi == X.VOLTAS and m['fim'] == desafeto.CANSOU and 'pela última vez' in ' '.join(L) and gente.degrau(E, d, pid)[0] != 'inimigo' and not estado.valida(E)
    return [_fim('DU9 NA SUA MÃO', R, f"jurou {_p(j)}, fugiu da cadeia {_p(f)}")]


def du10(n):
    """um ou dois anos inteiros do robô (é a prova longa: com N abaixo de 100, só meio ano)"""
    meio = n < 100; anos = [ano(s, 182 if meio else 364) for s in range(1 if n < 200 else 2)]; R = {}; f = 0.5 if meio else 1.0
    for a in anos:
        s = a['s']; g = len(a['nascem']); d = a['desafios']; espera = (d[-1] - d[0]) / (len(d) - 1) if len(d) > 2 else 0
        R[f'{s}: de 2 a 5 inimigos com nome num ano ({g})'] = 2 * f <= g <= 5; R[f'{s}: nunca mais de 3 vivos'] = a['maxv'] <= X.VIVOS; R[f'{s}: só vem quem tem motivo, e nunca mais de um a cada 2 semanas ({espera:.0f} dias)'] = len(d) < 2 or espera >= X.DESCANSO; R[f'{s}: dois desafios nunca em menos de 14 dias'] = all(y - x >= X.DESCANSO for x, y in zip(d, d[1:]))
        R[f'{s}: a prata do mundo é a mesma'] = a['prata'] == 0; R[f'{s}: o estado chega inteiro ao fim'] = not a['valida']; R[f'{s}: nenhum comando do robô foi recusado'] = not a['erros']
    fs = [a['firmada'] for a in anos if a['firmada']]
    if fs: m = statistics.median(fs); R[f'a Firmada da Comum entre os Dias 90 e 200 ({m:.0f})'] = 90 <= m <= 200
    elif not meio: R['a Firmada da Comum chegou'] = False
    vs = [x for a in anos for x in a['voltas']]
    return [_fim('DU10 O ANO DO ROBÔ', R, f"nascem {[a['nascem'] for a in anos]}; desafios {[len(a['desafios']) for a in anos]}; Firmada {[a['firmada'] for a in anos]}; a chance dele nas voltas {vs}; {[a['C'] for a in anos]}")]


def _maos_da(E, f):
    """as mãos de quem poderia ter esta classe: Oficial em cada caminho que ela pede"""
    from classe import _armas
    arma = {'fio': 'espada', 'haste': 'lança', 'peso': 'martelo', 'tiro': 'arco'}; return {arma.get(c, 'espada' if c == 'arma' else c): 2 for c in f.get('maes') or () if c == 'arma' or c in TC.CAMINHOS} or {'espada': 2}


def du11(n):
    """todas as classes do mundo: há mestre, há rival, são duas pessoas, e o pedido se escreve (a chance do duelo não se ensaia aqui: é a DU13)"""
    E, pid = mundo(); p = E['gente'][pid]; ruim = []; luta_ = 0; longe = 0; da_classe = 0; velho = caminho.mede; sal = regiao.saltos(E, p['lugar']); total = 0; caminhos = collections.Counter(); cat = list(classe.catalogo(E)); passo = 1 if n >= 200 else 7
    try:
        caminho.mede = lambda E, pid, k, m, elo: ([0.5, 0.5], 0.5, True) if m['luta'] else velho(E, pid, k, m, elo)
        for k in cat[::passo]:
            f = classe.ficha_de(E, k); total += 1
            if not f: ruim.append((k, 'sem ficha')); continue
            p['maestria'] = _maos_da(E, f); m = dict(chave=k, campo='classe', falhou={}, c=caminho.trilha(p, f), luta=caminho.de_luta(p, f), elo=1, quem=None, rival=None); luta_ += m['luta']; caminhos[m['c']] += 1
            a = caminho.acha_mestre(E, pid, f, m); r = caminho.acha_rival(E, pid, f, dict(m, quem=a), 2, [a]) if a else None
            if not a or not r or r[0] == a: ruim.append((k, 'mestre', a, 'rival', r and r[0])); continue
            longe += sal.get(E['gente'][r[0]]['lugar'], 99) > X.ELO_LONGE; da_classe += caminho._da_classe(E, r[0], k); m.update(quem=a, contra=r[0], elo=2, base=dict(atos=0, treino=0), **caminho._combina(m, r[1])); t = caminho._pede(E, pid, m) + caminho.diz_prova(E, pid, m, r[0]) + caminho._titulo(f)
            if not t or '—' in t or 'None' in t: ruim.append((k, t[:80]))
    finally: caminho.mede = velho
    R = {f'{total} classes com mestre e rival': not ruim, 'os 17 caminhos entram': len(caminhos) >= (17 if passo == 1 else 12), 'as de luta e as de ofício': 0 < luta_ < total}
    return [_fim('DU11 A MISSÃO SERVE A TODA CLASSE', R, f"{luta_} se provam no duelo, {total - luta_} no ofício; rival da mesma classe em {da_classe}, de longe em {longe}" + (f'; {ruim[:4]}' if ruim else ''))]


# ---------- a missão da classe, elo a elo ----------
def _salta(E, pid):
    """a espera do elo acaba hoje, por mão do banco, e a virada do dia chama quem tem de chamar"""
    if not caminho._m(E, pid): quieto(caminho.virada, E)
    m = caminho._m(E, pid); m['fase'] in ('espera', 'fechado') and mestre(E, caminho._poe(pid, dict(m, abre=E['relogio']['dia']))); quieto(caminho.virada, E); return caminho._m(E, pid)


def _elo_na_caixa(E, pid): m = caminho._m(E, pid); return next(((i, x) for i, x in caixa.abertos(E) if x['de'] in (m.get('quem'), m.get('rival'))), (None, None))


def _responde(E, pid, letra): W = copy.deepcopy(E); xid, _ = _elo_na_caixa(W, pid); quieto(caixa.responde, W, xid, letra); return W, caminho._m(W, pid)


def _faz_prova(E, pid, vence):
    """a prova marcada (o duelo, ou o ofício), com outro dado de cada vez, até sair o fim que o banco quer olhar"""
    for i in range(60):
        W = copy.deepcopy(E); luta.semente(7000 + i); m = caminho._m(W, pid); vai(W, pid, m['lugar']); L = corre_duelo(W, pid, m['contra'], robo=True)[1] if m['luta'] else quieto(caminho.prova, W, pid)
        if caminho._m(W, pid)['fase'] == ('degrau' if vence else 'fechado'): return W, ' '.join(L)
    raise RuntimeError(f"em 60 provas o personagem nunca {'venceu' if vence else 'perdeu'}")


def _sobe(E, pid, k, alvo):
    """as habilidades da classe no grau que o degrau pede (além do feito), por mão do banco: mede-se a missão, não o treino"""
    import tabelas_habilidades as H
    for h, r in classe._h_da(E['gente'][pid], k).items(): g = max(r.get('grau', 0), min(alvo['grau'], estado._teto_classe(E['gente'][pid], h, f'classe:{k}'))); r.update(grau=g, marcas=max(r.get('marcas', 0), H.MARCAS[g]))


def _elos(E, pid, nome, treino, R):
    """os três elos de uma classe, e os desvios de cada um. Põe em R o que conferiu"""
    P0 = mercado.prata_do_mundo(E); G = lambda W: W['gente']; fama = lambda W, k: G(W)[k].get('fama') or 0; op = lambda W, k: gente.opiniao(W, k, pid)[0]; hoje = lambda W: W['relogio']['dia']; torto = []
    def ok(W, o):
        if estado.valida(W) or mercado.prata_do_mundo(W) != P0: torto.append((o, estado.valida(W)[:1], mercado.prata_do_mundo(W) - P0))
        return W
    def r(o, v): R[f'{nome}: {o}'] = bool(v)
    # O PRIMEIRO ELO
    m = _salta(E, pid); a = m['quem']; r('o mestre chama, e a mesa diz', m['fase'] == 'aberto' and m['elo'] == 1 and classe._mao(G(E)[a], m['c']) > 0 and '(1 de 3)' in caminho.voce(E)[0]); vai(E, pid, next(k for k, l in E['lugares'].items() if l.get('pop') and k != G(E)[a]['lugar'])); r('longe dele, não se mostra', 'Nada mudou' in (recusa(caminho.mostra, E, pid) or '')); vai(E, pid, G(E)[a]['lugar']); r('sem trabalho, ele quer ver mais', 'quer ver mais' in (recusa(caminho.mostra, E, pid) or ''))
    W = copy.deepcopy(E); mestre(W, caminho._poe(pid, dict(m, ate=hoje(W) - 1))); quieto(caminho.virada, W); n = caminho._m(ok(W, 'o prazo do 1'), pid); r('passou o prazo do mestre, o elo fecha uma estação', n['fase'] == 'fechado' and n['abre'] == hoje(W) + X.ELO_FECHA and n['falhou'] == {a: 1}); m2 = _salta(W, pid); r('e volta a abrir', m2['fase'] == 'aberto' and m2['elo'] == 1)
    mestre(W, caminho._poe(pid, dict(m2, ate=hoje(W) - 1))); quieto(caminho.virada, W); m2 = _salta(W, pid); r('duas vezes com o mesmo mestre, quem chama é outro', m2['fase'] == 'aberto' and m2['quem'] != a)
    W = copy.deepcopy(E); mestre(W, ['pessoa', a, 'estado', 'poe', 'morto']); r('morto o mestre, a ordem e a tela dizem que vem outro', all('procura outra pessoa' in y for y in (recusa(caminho.mostra, W, pid) or '', ' '.join(caminho.ver(W, pid)))) and not caminho.voce(W)); quieto(caminho.virada, W); n = caminho._m(W, pid); r('morto o mestre, outro toma o lugar, sem custo', n['quem'] not in (a, None) and n['fase'] == 'aberto' and not n['falhou'])
    mestre(E, ['pessoa', pid, 'treino.' + treino, 'soma', X.ELO_1_TREINO]); hs = lambda W: sum(x.get('marcas', 0) for x in classe._h_da(G(W)[pid], m['chave']).values()); gr = lambda W: sum(x.get('grau', 0) for x in classe._h_da(G(W)[pid], m['chave']).values()); h0, g0, o0 = hs(E), gr(E), op(E, a); r('feito o trabalho, a mesa diz que está feito', 'Está feito' in caminho.voce(E)[0]); quieto(caminho.mostra, E, pid); n = caminho._m(ok(E, 'o elo 1'), pid)
    r('o mestre corrige a mão (6 marcas), e passa a gostar', (hs(E) - h0 == X.ELO_1_MARCAS or gr(E) > g0) and op(E, a) >= o0 + 1 and n['elo'] == 2 and n['fase'] == 'espera')
    # O SEGUNDO ELO
    m = _salta(E, pid); xid, x = _elo_na_caixa(E, pid); ok(E, 'o pedido do 2'); r('o rival chega à caixa, e a chance vai dita', m['fase'] == 'caixa' and m['elo'] == 2 and x and 'a sua chance' in x['motivo'] and 'a prova do caminho' in x['pede']); b = m['rival']; r('o rival é outra pessoa', b not in (a, pid, None)); f0 = fama(E, b)
    W, n = _responde(E, pid, 'b'); r('recusar fecha o elo, e ele leva a fama', n['fase'] == 'fechado' and fama(W, b) == f0 + X.ELO_FAMA_RIVAL and n['falhou'].get(b) == 1); ok(W, 'recusar'); m2 = _salta(W, pid); r('uma estação depois, o mesmo volta', m2['fase'] == 'caixa' and m2['rival'] == b); W, n = _responde(W, pid, 'b'); m2 = _salta(W, pid); r('na terceira vez, quem vem é outro', m2['fase'] == 'caixa' and m2['rival'] not in (b, a, None)); ok(W, 'recusar duas vezes')
    r('sem resposta, vale a recusa', x['padrao'] == 'b'); E2, m = _responde(E, pid, 'a'); ok(E2, 'aceitar'); r('aceito, a prova fica marcada, e a mesa diz com que ordem', m['fase'] == 'prova' and m['contra'] == b and '(2 de 3)' in caminho.voce(E2)[0] and (f"`ato.py duelo {G(E2)[b]['nome']}`" if m['luta'] else '`caminho.py prova`') in caminho.voce(E2)[0] and bool(duelo._aberto(E2, pid)) == m['luta'])
    W = copy.deepcopy(E2); mestre(W, caminho._poe(pid, dict(m, ate=hoje(W) - 1)), *([duelo._marca(pid, dict(duelo._aberto(W, pid), ate=hoje(W) - 1))] if m['luta'] else [])); quieto(duelo.virada, W); quieto(caminho.virada, W); n = caminho._m(ok(W, 'faltar'), pid); r('faltar à prova perde o elo', n['fase'] == 'fechado' and not duelo._aberto(W, pid) and n['falhou'].get(b) == 1)
    W = copy.deepcopy(E2); mestre(W, ['pessoa', b, 'estado', 'poe', 'morto']); r('morto o rival, a ordem e a tela dizem que vem outro', all('procura outra pessoa' in y for y in (recusa(caminho.prova, W, pid) or '', ' '.join(caminho.ver(W, pid)))) and not caminho.voce(W)); quieto(duelo.virada, W); quieto(caminho.virada, W); n = caminho._m(W, pid); r('morto o rival, o elo espera outro, sem custo', n['fase'] == 'espera' and n['rival'] is None and not n['falhou'] and not duelo._aberto(W, pid))
    W, t = _faz_prova(E2, pid, False); n = caminho._m(ok(W, 'perder o 2'), pid); r('perder fecha o elo, e ele leva a fama', n['falhou'].get(b) == 1 and fama(W, b) >= f0 + X.ELO_FAMA_RIVAL and 'O elo fecha' in t and not classe._m(G(W)[pid]).get('classe_feito'))
    if not m['luta']:                                        # (o duelo se acerta antes de o tempo andar; a prova de ofício gasta um bloco, e ele pode ser o último do prazo)
        W0 = copy.deepcopy(E2); W0['relogio'].update(dia=m['ate'], bloco=M.BLOCOS_DIA - 1); n0 = len(W0['turno']['notas']); W, _ = _faz_prova(W0, pid, True); ok(W, 'a prova no último bloco'); r('no último bloco do prazo, a prova vale', hoje(W) == m['ate'] + 1 and not caminho._m(W, pid)['falhou'] and fama(W, b) == fama(W0, b) and not any('não apareceu' in y for y in W['turno']['notas'][n0:]))
    eu0 = fama(E2, pid); E, t = _faz_prova(E2, pid, True); ok(E, 'vencer o 2'); fe = classe._m(G(E)[pid]).get('classe_feito') or {}; r('vencer é o feito de dureza 3 (não mais)', fe.get('dureza') == X.ELO_DUREZA[2] and fe.get('chave') == m['chave']); r('nenhum degrau sem as habilidades', G(E)[pid]['classe']['degrau'] == 0 and 'Para a Firmada falta' in t); r('a fama do elo', fama(E, pid) - eu0 >= X.ELO_FAMA[2])
    _sobe(E, pid, m['chave'], TC.FIRMADA); classe.reconhece(E, pid); r('com as habilidades, a classe fica Firmada', G(E)[pid]['classe']['degrau'] == 1); quieto(caminho.virada, E); n = caminho._m(E, pid); r('a Firmada chama o terceiro elo', n['elo'] == 3 and n['fase'] == 'espera')
    # O TERCEIRO ELO
    m = _salta(E, pid); xid, x = _elo_na_caixa(E, pid); ok(E, 'o pedido do 3'); r('a escolha: três letras, com o preço e a chance de cada lado', m['fase'] == 'caixa' and x and set(x['opcoes']) == set('abc') and all((' vira sua inimiga;' if gente._dela(G(E)[z]) else ' vira seu inimigo;') in x['opcoes'][q] and 'a sua chance' in x['opcoes'][q] for q, z in (('a', m['rival']), ('b', m['quem'])))); a, b = m['quem'], m['rival']
    W, n = _responde(E, pid, 'c'); r('não escolher fecha o elo, e os dois lembram', n['fase'] == 'fechado' and op(W, a) < op(E, a) and op(W, b) < op(E, b)); ok(W, 'não escolher')
    for letra, com, contra in (('a', a, b), ('b', b, a)):
        W, n = _responde(E, pid, letra); ok(W, 'escolher ' + letra); r(f'a letra {letra}: um vira inimigo, o outro gosta mais', n['contra'] == contra and gente.degrau(W, contra, pid)[0] == 'inimigo' and gente.degrau(W, com, pid)[0] != 'inimigo' and ((G(W)[com].get('afeto') or {}).get(pid) or {}).get('a', 0) > ((G(E)[com].get('afeto') or {}).get(pid) or {}).get('a', 0) - 1 and n['lugar'] == G(E)[a]['lugar'])
        if letra == 'a': E3 = W
    W, t = _faz_prova(E3, pid, False); ok(W, 'perder o 3'); m2 = _salta(W, pid); xid, x = _elo_na_caixa(W, pid); r('perdida, a prova volta do mesmo lado', m2['fase'] == 'caixa' and set(x['opcoes']) == set('ab') and 'volte à prova' in x['pede']); W, n = _responde(W, pid, 'a'); r('e contra a mesma pessoa', n['fase'] == 'prova' and n['contra'] == b); ok(W, 'voltar à prova')
    eu0 = fama(E3, pid); W, t = _faz_prova(E3, pid, True); ok(W, 'vencer o 3'); fe = classe._m(G(W)[pid]).get('classe_feito') or {}; r('vencer é o feito de dureza 5, com notícia, e a fama', fe.get('dureza') == X.ELO_DUREZA[3] and fe.get('noticia') and fama(W, pid) - eu0 >= X.ELO_FAMA[3]); r('nem a Plena vem sem as habilidades', G(W)[pid]['classe']['degrau'] == 1); _sobe(W, pid, m['chave'], TC.PLENA); classe.reconhece(W, pid); r('com elas, a classe fica Plena', G(W)[pid]['classe']['degrau'] == 2); quieto(caminho.virada, W); r('Plena, a missão acaba', caminho._m(W, pid)['fase'] == 'fim' and not caminho.voce(W))
    r('o estado inteiro e a prata igual em cada passo', not torto); return E2, torto


def du12(n):
    """a missão de uma classe de ofício (o Bigorneiro) e a de uma de luta (o Guarda-Linha), com todos os desvios"""
    R = {}; E, pid = mundo(); muda_classe(E, pid, 'C:forja:2', dict(forja=2)); of, t1 = _elos(E, pid, 'ofício', 'forja', R); E, pid = mundo(2); nivel(E, pid, 8); lu, t2 = _elos(E, pid, 'luta', 'espada', R)
    # a classe que muda no meio, a que se apaga, e a segunda classe
    W = copy.deepcopy(lu); muda_classe(W, pid, 'C:haste'); quieto(caminho.virada, W); m = caminho._m(W, pid); R['a classe mudou: a missão começa de novo, e o duelo dela se desfaz'] = m['chave'] == 'C:haste' and m['elo'] == 1 and m['fase'] == 'espera' and not duelo._aberto(W, pid) and not estado.valida(W)
    W = copy.deepcopy(of); c = W['gente'][pid]['classe']; W['gente'][pid]['classe'] = dict(c, apagada='o banco'); R['apagada, a missão se cala'] = caminho.da_vez(W, pid) is None and not caminho.voce(W)
    W = copy.deepcopy(of); p = W['gente'][pid]; p['classe2'] = dict(p['classe'], chave='C:fio:2', nome='o Esgrimeiro', via='mestre'); R['duas classes, uma missão por vez: a primeira'] = caminho.da_vez(W, pid)[0] == 'classe'; p['classe'] = dict(p['classe'], degrau=2); R['... e a segunda quando a primeira é Plena'] = caminho.da_vez(W, pid)[0] == 'classe2'
    quieto(caminho.virada, W); m = caminho._m(W, pid); R['a missão da segunda classe nasce do começo'] = m['chave'] == 'C:fio:2' and m['campo'] == 'classe2' and m['elo'] == 1; caminho._feito(W, pid, dict(m, elo=2), 3, 'o banco', False); p = W['gente'][pid]; R['o feito dela é dela, e conta para o degrau dela'] = (classe._m(p).get('classe_feito') or {}).get('chave') == 'C:fio:2' and (p['classe2'].get('degrau', 0) == 1 or not any('um feito' in x for x in classe._falta_degrau(W, pid, 'classe2')))
    # (o jogador de guerra) o nó da árvore que dá a habilidade da classe não a tira da classe: o degrau continua a pedi-la, e o mestre do caminho corrige a mão nela
    W, pid = mundo(2); nivel(W, pid, 8); muda_classe(W, pid, 'C:haste:2', {'lança': 2}); mestre(W, ['pessoa', pid, 'habilidade', 'aprende', dict(chave='manter', origem='arvore', grau=1)]); m = _salta(W, pid); p = W['gente'][pid]; h = p['habilidades']['manter']
    R['a habilidade da classe que o nó tomou ainda é da classe'] = h['origem'] == 'arvore' and 'Manter à Distância' in classe.linha_classe(W, pid)[0] and any('Manter à Distância no Adepto' in x for x in classe._falta_degrau(W, pid))
    vai(W, pid, W['gente'][m['quem']]['lugar']); mestre(W, ['pessoa', pid, 'treino.lança', 'soma', X.ELO_1_TREINO]); h0 = h['marcas']; t = ' '.join(quieto(caminho.mostra, W, pid)); R['... e o mestre do caminho corrige a mão nela'] = W['gente'][pid]['habilidades']['manter']['marcas'] == h0 + X.ELO_1_MARCAS and f'+{X.ELO_1_MARCAS} marcas' in t
    return [_fim('DU12 OS TRÊS ELOS', R, 'o Bigorneiro e o Guarda-Linha' + (f'; torto: {(t1 + t2)[:3]}' if t1 + t2 else ''))]


def du13(n):
    """o número dito e o dado que se rola: no ofício a conta é exata; no duelo, o ensaio contra outros duelos"""
    R = {}; E, pid = mundo(); fora = []; medidos = []; K = max(300, 3 * n); G = E['gente']; r = random.Random(3)
    for c in X.PELEJA:
        ks = [k for k in sorted(G) if k != pid and G[k].get('estado') == 'vivo' and classe._mao(G[k], c) > 0]
        for elo, (lo, hi) in X.ELO_FAIXA.items():
            for k in r.sample(ks, min(4, len(ks))):
                o = caminho.oficio(E, pid, k, c, elo, inteiro=True)
                if not lo <= o['chance'] <= hi: fora.append((c, elo, k, round(o['chance'], 2)))
    R['no ofício, a chance fica na faixa do elo em todos os caminhos'] = not fora
    for c, elo, cansaco in (('forja', 2, 0), ('cura', 3, 0), ('comércio', 2, 60)):
        W = copy.deepcopy(E); k = next(k for k in sorted(G) if k != pid and G[k].get('estado') == 'vivo' and classe._mao(G[k], c) > 0); pt = caminho.oficio(W, pid, k, c, elo, inteiro=True)['partido']; cansaco and mestre(W, ['pessoa', pid, 'cansaco', 'soma', cansaco]); o = caminho.oficio(W, pid, k, c, elo, pt)
        v = sum(bool(quieto(teste.rola, W, 'o banco', o['atributo'], o['contra'], mais=o['mais'], quem=pid)['passou']) for _ in range(K)); medidos.append((c, round(o['chance'], 2), round(v / K, 2))); R[f"{c}: a chance dita é a do dado" + (' (cansado)' if cansaco else '')] = abs(v / K - o['chance']) <= 1.5 / K ** 0.5
    W = copy.deepcopy(E); k = next(k for k in sorted(G) if k != pid and G[k].get('estado') == 'vivo' and classe._mao(G[k], 'alquimia') > 0); p = W['gente'][pid]; mais = lambda c: caminho.oficio(W, pid, k, c, 2, 0)['mais']; a0, e0 = mais('alquimia'), mais('encanto')      # (o jogador de ofício) a poção e a pedra
    p['carga'].update({'cura:1': 1, 'pedra de seta:2': 1}); compradas = (mais('alquimia') - a0, mais('encanto') - e0); p['marca']['fez'] = {'cura:1': 1, 'pedra de seta:2': 1}; R['a melhor poção (e a melhor pedra) da própria mão conta na prova; a comprada, não'] = compradas == (0, 0) and (mais('alquimia') - a0, mais('encanto') - e0) == (X.PECA_VALE, 2 * X.PECA_VALE)
    nivel(E, pid, 10); achou = 0
    for elo in (2, 3):
        m = dict(chave=E['gente'][pid]['classe']['chave'], campo='classe', falhou={}, c='fio', luta=True, elo=elo, quem=None, rival=None); f = classe.ficha_de(E, m['chave']); x = caminho.acha_rival(E, pid, f, m, elo)
        if not x: continue
        k, ps, ch = x; lo, hi = X.ELO_FAIXA[elo]; q = max(80, n); real = duelo.ensaia(duelo._descansado(E, pid, True), duelo._descansado(E, k, True), q, 4321 + elo, ps); achou += 1; medidos.append((f'duelo, elo {elo}, partido {ps}', round(ch, 2), round(real, 2)))
        R[f'duelo do elo {elo}: a chance dita fica na faixa'] = lo - X.ELO_FOLGA / 5 <= ch <= hi + X.ELO_FOLGA / 5; R[f'duelo do elo {elo}: a chance dita é a do dado'] = abs(real - ch) <= 0.05 + 1.1 / q ** 0.5
    R['houve rival de luta nos dois elos'] = achou == 2
    return [_fim('DU13 A CHANCE DITA É A DO DADO', R, '; '.join(f'{a}: dita {_p(b)}, saiu {_p(c)}' for a, b, c in medidos) + (f'; fora: {fora[:3]}' if fora else ''))]


def du14(n):
    """o que se lê: as frases dos três módulos, os comandos que elas dizem, as linhas da mesa e o que é só do Mestre"""
    import ast, re
    R = {}; risco = []; cmd = []
    for a in ('duelo.py', 'desafeto.py', 'caminho.py', 'tabelas_duelo.py'):
        t = open(os.path.join(AQUI, a), encoding='utf-8').read(); arv = ast.parse(t); docs = {id(x.value) for x in ast.walk(arv) if isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant)}
        risco += [(a, x.value[:60]) for x in ast.walk(arv) if isinstance(x, ast.Constant) and isinstance(x.value, str) and id(x) not in docs and ('—' in x.value or '–' in x.value)]
        for m in re.finditer(r'`([a-z_]+\.py)((?: [^`{}\s]+)*)', t):
            f = os.path.join(AQUI, m[1]); v = (m[2].split() or [''])[0]
            if not os.path.exists(f) or (v.isalpha() and v.islower() and v not in open(f, encoding='utf-8').read()): cmd.append(m[0])
    R['nenhum travessão nas frases'] = not risco; R['todo comando dito existe'] = not cmd
    E, pid = mundo(); _para(E, pid); nivel(E, pid, 8); k = _adversario(E, pid); d0 = E['relogio']['dia']
    R['sem nada em curso, a mesa se cala'] = not duelo.mesa(E) and not desafeto.mesa(E) and not caminho.voce(E)
    for i in range(3):
        cena(E, pid, salteadores(2, 8, random.Random(i)), f'c{i}', forca=['fugiu', 'morto']); E['relogio']['dia'] += X.ENTRE + 1
    E['relogio']['dia'] = d0; mestre(E, duelo._marca(pid, dict(com=k, de='ele', lugar=E['gente'][pid]['lugar'], ate=d0 + 5, aposta=dict(t='nada')))); _salta(E, pid); ds = desafeto.todos(E); linhas = [duelo.mesa(E), desafeto.mesa(E), caminho.voce(E)]
    R['três inimigos, um duelo e a missão: uma linha de cada'] = len(ds) == 3 and all(len(x) == 1 and '\n' not in x[0] for x in linhas); R['a linha do duelo e a da missão dizem o comando'] = all('`' in x[0] for x in (linhas[0], linhas[2])); tam = [len(x[0]) for x in linhas]; R[f'cabem no telefone ({tam})'] = max(tam) <= 460
    oculto = [str(desafeto._m(E['gente'][d])['volta']) for d in ds]; aberto = ' '.join(x[0] for x in linhas) + ' '.join(caminho.ver(E, pid)); R['o dia da volta é só do Mestre'] = not any(f'Dia {v}' in linhas[1][0] for v in oculto) and all(f'Dia {v}' in ' '.join(desafeto.so_mestre(E)) for v in oculto)
    W = copy.deepcopy(E); mestre(W, caminho._poe(pid, dict(caminho._m(W, pid), fase='espera', elo=2, abre=d0 + 17))); R['o dia do elo é só do Mestre'] = f'Dia {d0 + 17}' not in ' '.join(caminho.ver(W, pid) + caminho.voce(W)) and f'Dia {d0 + 17}' in ' '.join(caminho.so_mestre(W)); R['nada saiu com None nem com chave crua'] = 'None' not in aberto and 'desafeto_' not in aberto and 'eu_' not in aberto
    x = ' '.join(caminho.ver(W, pid)); R['a mesa diz que o elo vem sozinho, e em quanto tempo'] = f'vem sozinho, de {X.ELO_2_DEPOIS[0] // 7} a {X.ELO_2_DEPOIS[1] // 7} semanas depois do primeiro' in x      # (o jogador de guerra) dizia só "chega por si"
    # (o jogador de guerra) a Firmada que veio por outro feito: o caminho dizia "O MESTRE (ainda não)... ninguém chamou ainda"; e o `recuar` do duelo não dizia que deixar a praça é perder
    W = copy.deepcopy(E); campo = next(c for c in ('classe', 'classe2') if isinstance(W['gente'][pid].get(c), dict)); W['gente'][pid][campo]['degrau'] = 1
    mestre(W, caminho._poe(pid, dict({q: v for q, v in caminho._m(W, pid).items() if q not in ('quem', 'rival')}, fase='espera', elo=1, abre=d0 + 17))); x = ' '.join(caminho.ver(W, pid)); R['a Firmada por outro feito: o que se espera é a escolha'] = x.count('a Firmada já veio') == 2 and 'inguém chamou ainda' not in x
    import leitura; S = luta.nova([dict(PB.da_build(*PARES[0]), nome='Ana', id='a', controla=True)], [dict(PB.da_build(*PARES[1]), nome='Bento', id='b')], 'perto', quieto=True); faz = lambda: next(o['faz'] for o in leitura.opcoes(S, luta.por_nome(S, 'Ana')) if o['ordem'] == 'recuar')
    y = faz(); duelo.marca(S, 'Ana', 'Bento', solto=[]); R['recuar, no duelo, diz que perde o duelo (e na luta comum, que sai da luta)'] = 'sai da luta' in y and 'perde o duelo' in faz() and 'sai da luta' not in faz() and 'quem sai perde' in duelo.quadro(S)
    def segue(quem):      # um duelo de dureza 5 para a Ana, parado com `quem` a um quarto do PV, e a Ana segue
        S = luta.nova([dict(PB.da_build(*PARES[0]), nome='Ana', id='a')], [dict(PB.da_build(*PARES[0]), nome='Bento', id='b')], 'colado', quieto=True); S['dureza'] = dict(A=5, B=1); duelo.marca(S, 'Ana', 'Bento', solto=['Ana', 'Bento']); f = luta.por_nome(S, quem); f['pv'] = f['pvmax'] // 4
        S['duelo'].update(fase='pergunta', perdeu=quem, como='metade', resposta='seguir'); duelo.responde(S); return S['duelo']['fase'] == 'serio' and S['dureza']['A']
    R['seguir: a dureza é a da luta que sobra (ganha, 2; perdida, 4 ou 5)'] = segue('Bento') == X.DUREZA_MAX and segue('Ana') >= 4
    W = copy.deepcopy(E); bom = duelo.lista(W, pid); W['gente'][pid]['pv'] = estado.pv_max(W['gente'][pid]) // 2; mau = duelo.lista(W, pid); R['ferido demais para duelar, a lista diz antes de ele tentar'] = 'QUEM ACEITA' not in mau or 'Desafie com' in bom and 'Desafie com' not in mau and 'um duelo pede 75%' in mau
    # (o jogador de guerra) a lista mede em 40 ensaios e o desafio em 120: quem ela diz que aceita, aceita, e põe na mesa a prata que ela disse (na beirada, o desafio recusava)
    outro = _adversario(E, pid, serve=lambda q: q != k and (E['gente'][q].get('moedas') or 0) >= 20); mede = duelo.chance; W = copy.deepcopy(E); W['gente'][pid].update(moedas=9999, pv=estado.pv_max(W['gente'][pid])); nm = W['gente'][outro]['nome']; cumpre = []
    try:
        for b, c in ((X.ACEITA[1], X.ACEITA[1] + 0.02), (X.ACEITA[0], X.ACEITA[0] - 0.02), (0.5, 0.7)):
            duelo.chance = lambda *a, n=None, b=b, c=c, **x: c if n == X.ENSAIOS_DITOS else b; l = next(x for x in duelo.lista(W, pid).split('\n') if x.startswith(f'  {nm}, nível')); v = re.search(r'põe até (\d+) de prata', l); t = recusa(duelo.desafia, W, pid, nm, v.group(1), True); cumpre.append(t is None and 'é de uns' in l)
    finally: duelo.chance = mede
    R[f'o que a lista diz, o desafio cumpre ({cumpre})'] = cumpre == [True] * 3
    import turno; t = quieto(turno.mesa, E); cima, baixo = t.split('## SÓ O MESTRE'); R['a MESA inteira traz as três linhas, e guarda o oculto na folha do Mestre'] = all(x[0] in cima for x in linhas) and not any(y in cima for y in desafeto.so_mestre(E)) and all(y in baixo for y in desafeto.so_mestre(E))
    return [_fim('DU14 OS TEXTOS E A MESA', R, (f'{risco[:3]} ' if risco else '') + (f'{cmd[:4]}' if cmd else ''))]


def du15(n):
    """o save de antes: sem o marco tudo se cala; a porta põe o marco uma vez só; o mundo do gerador já nasce com ele"""
    import etapa310
    R = {}; E, pid = mundo(); R['o mundo do gerador já nasce com ela'] = duelo.vale(E) and 'duelo' in etapa310.FRENTES; mestre(E, ['mundo', 'oculto', duelo.MARCO, 'poe', None]); P0 = mercado.prata_do_mundo(E); foto = lambda W: json.dumps({k: W[k] for k in ('gente', 'lugares', 'itens', 'mundo')}, sort_keys=True, ensure_ascii=False, default=str)
    a = foto(E)
    for f in (duelo.virada, desafeto.virada, caminho.virada): quieto(f, E)
    R['sem o marco, o dia vira igual'] = foto(E) == a; R['sem o marco, a mesa e o Mestre se calam'] = not (duelo.mesa(E) + desafeto.mesa(E) + caminho.voce(E) + duelo.so_mestre(E) + desafeto.so_mestre(E) + caminho.so_mestre(E))
    W = copy.deepcopy(E); S, L = _solta_luta(W, pid, [veste(b) for b in salteadores(2, 6, random.Random(1))], ['fugiu', 'morto']); R['sem o marco, quem escapa só escapa'] = not desafeto.todos(W, True) and not L
    evs = []; ap = lambda t, ef, tx, l=None: evs.append(estado.aplica(E, t, ef, onde=l, texto=tx)); c = etapa310.das_frentes(E, ap); R['a porta põe só o marco'] = c == {'duelo': 1} and duelo.vale(E) and not estado.valida(E) and mercado.prata_do_mundo(E) == P0; R['na segunda vez, nada'] = etapa310.das_frentes(E, ap) == {} and 'não roda duas vezes' in (recusa(duelo.efeitos_entrada, E) or '')
    dias(E, pid, 2); m = duelo._m(E, pid); R['a primeira semana é de sossego, e a missão começa a andar'] = E['relogio']['dia'] + 5 <= m.get('prox', 0) and (caminho._m(E, pid) or {}).get('fase') == 'espera'
    with pasta() as d:
        W = copy.deepcopy(E); mestre(W, ['mundo', 'oculto', duelo.MARCO, 'poe', None]); quieto(estado.grava, W); c1, t1 = _cli(d, 'duelo.py', 'entrada'); c2, t2 = _cli(d, 'duelo.py', 'entrada'); R['pela linha de comando também'] = c1 == 0 and 'entraram' in t1 and c2 != 0 and 'não roda duas vezes' in t2
    return [_fim('DU15 A ENTRADA NO SAVE', R)]


def du16(n):
    """a chance que se diz é a da luta que vem: o céu do ensaio contra o da luta aberta de verdade, no mesmo bloco (na estrada, o do encontro: o relógio já andou quando ele ataca)"""
    import ceu
    R = {}; visto = []; nome0, corre0 = ceu.nome, luta.corre; E0, pid = mundo(); _para(E0, pid); nivel(E0, pid, 8); lid = E0['gente'][pid]['lugar']; k = _adversario(E0, pid); vai(E0, k, lid); retrato = lambda S: (sorted(S['tempo']), S.get('ceu'))
    def anota(S, *a, **kw): visto.append(retrato(S)); S['fim'] = 'A'; return S
    def ensaios(f, *a, **kw):
        visto.clear(); luta.corre = anota
        try: return quieto(f, *a, **kw)
        finally: luta.corre = corre0
    def aberta(d, antes): return json.load(open(os.path.join(d, next(a for a in sorted(set(os.listdir(d)) - antes) if not a.endswith(('_cena.json', '_cenario.json')))), encoding='utf-8'))
    try:
        for q, b in (('chuva', 2), ('neblina', 5), ('lama', 2), ('limpo', 5)):      # de manhã e de noite: a praça tem luz, o céu é o mesmo
            E = copy.deepcopy(E0); E['relogio']['bloco'] = b; ceu.nome = lambda *a, **kw: q
            with pasta():
                ensaios(duelo.chance, E, pid, k, n=3); v = list(visto); d = _arq(); antes = set(os.listdir(d)); quieto(duelo.abre, E, pid, k, dict(com=k, de='eu', lugar=lid, aposta=dict(t='nada')), 0.5); S = aberta(d, antes)
            R[f'duelo, {q}, bloco {b}: o ensaio nasce como a luta'] = len(v) == 3 and all(x == retrato(S) for x in v) and S['ceu']['q'] == q and 'escuro' not in S['tempo']
        ensaios(duelo.chance, E0, pid, k, True, n=3); R['o duelo de outro dia se mede sem céu'] = visto == [([], None)] * 3
        E = copy.deepcopy(E0); cena(E, pid, salteadores(2, 5, random.Random(1)), forca=['fugiu', 'morto']); d_ = _novo(E); quieto(desafeto._cresce, E, d_); e, o = regiao.estradas(E, lid)[0]; v0 = dict(estrada=e, sai=lid, para=o, feitos=0, longe=2, com=[], fase='anda', desde=estado.agora(E))
        for q, b in (('chuva', 2), ('neblina', 4)):         # o bloco 4 vira noite quando o relógio anda: a luta segue sendo a do entardecer
            F = copy.deepcopy(E); F['relogio']['bloco'] = b; t0 = estado.agora(F); ceu.nome = lambda E, lid, t=None, pid=None: q if t == t0 else 'limpo'; mestre(F, ['pessoa', pid, 'marca.viagem', 'poe', v0])
            enc = ensaios(desafeto._encontro, F, pid, v0, d_); v = list(visto); mestre(F, ['pessoa', pid, 'marca.viagem', 'poe', dict(v0, fase='encontro', encontro=enc)]); F['relogio']['bloco'] = b + 1
            with pasta():
                d = _arq(); antes = set(os.listdir(d)); quieto(viagem.atacar, F, pid); S = aberta(d, antes)
            R[f'na estrada, {q}, bloco {b}: o ensaio nasce como a luta'] = len(v) >= X.ENSAIOS_CERTOS and all(x == retrato(S) for x in v) and S['ceu']['q'] == q
    finally: ceu.nome, luta.corre = nome0, corre0
    return [_fim('DU16 O CÉU NA CHANCE', R)]


def du17(n):
    R = {}; E0, pid = mundo(); _para(E0, pid); nivel(E0, pid, 8); mestre(E0, ['pessoa', pid, 'fama', 'soma', 5 - (E0['gente'][pid].get('fama') or 0)]); melhora(E0, pid, 2); hoje = E0['relogio']['dia']; eu = E0['gente'][pid]['nome']; k = _adversario(E0, pid, serve=lambda q: not duelo.solto(E0, q)); quem = E0['gente'][k]['nome']; lid = E0['gente'][pid]['lugar']
    # a peça boa escondida no dia da conta
    cs = duelo.chance(E0, pid, k, True); W = copy.deepcopy(E0); usa = [it for it in W['itens']['itens'].values() if it.get('dono') == pid and it.get('uso')]
    for it in usa: it['uso'] = None
    nu = duelo.ensaia(duelo._descansado(W, pid, True), duelo._descansado(W, k, True), X.ENSAIOS, 5); R[f'a peça boa guardada conta na chance do duelo que vem ({_p(cs)}, nu {_p(nu)})'] = duelo.chance(W, pid, k, True) == cs > nu and 'o melhor que você guarda' in duelo.diz_melhor(W, pid) and not duelo.diz_melhor(E0, pid)
    R['e a conta não mexe no Livro'] = all(it['uso'] is None for it in usa); R['no duelo que se abre agora, vale o que está em uso'] = duelo.chance(W, pid, k) < cs
    B = salteadores(2, 5, random.Random(1)); W = copy.deepcopy(E0); cena(W, pid, B, forca=['fugiu', 'morto']); d = _novo(W); quieto(desafeto._cresce, W, d); e, o = regiao.estradas(W, lid)[0]; v = dict(estrada=e, sai=lid, para=o, feitos=0, longe=2, com=[], fase='anda', desde=estado.agora(W)); cheio = desafeto._encontro(W, pid, v, d)
    Z = copy.deepcopy(W)
    for it in Z['itens']['itens'].values():
        if it.get('dono') == pid: it['uso'] = None
    nu = desafeto._encontro(Z, pid, v, d); peso = lambda x: 3 * x['n'] + sum(x.get('veste') or ()); R['quem viaja com a espada na bolsa não encontra um inimigo mais fraco'] = peso(nu) >= peso(cheio) - 1 and nu['chance'] < cheio['chance']
    import cria, gera      # quem nasce fraco (o guarda da maça, a mercadora) não encontra um que sozinho o vence 8 em 10: ele vem antes de sarar, e a tela diz
    Z = quieto(gera.mundo, 1)[0]; quieto(cria.nasce, Z, 'humano', list(TB.BUILDS).index('guarda') + 1, 'fio', 'Prova', build=2); z = estado.eu(Z); luta.semente(7); cena(Z, z, salteadores(2, 4, random.Random(2)), forca=['fugiu', 'morto']); d2 = _novo(Z); quieto(desafeto._cresce, Z, d2); lz = Z['gente'][z]['lugar']; e2, o2 = regiao.estradas(Z, lz)[0]; v2 = dict(v, estrada=e2, sai=lz, para=o2, desde=estado.agora(Z)); enc = desafeto._encontro(Z, z, v2, d2); cheio = 1 - desafeto._ensaia(Z, [z], desafeto._lado_dele(Z, d2, 0, 0, random.Random(1)), desafeto._m(Z['gente'][d2]), enc['escuro'], 5, 60)
    sar = enc.get('sara', 1); R[f'contra quem é fraco ele vem antes de sarar, e a tela diz ({_p(cheio)} inteiro; com {_p(sar)} do PV, {_p(1 - enc["chance"])})'] = cheio > X.SOBRA and sar < 1 and 1 - enc['chance'] < cheio - 0.1 and f"está com {round(100 * sar)}% do PV" in desafeto.le(Z, enc, v2, 'a fuga'); S = luta.nova([estado.lutador(Z, z)], [estado.lutador(Z, d2, **{q: y for q, y in desafeto.lado_b(Z, enc)[0].items() if q != 'id'})], quieto=True); R['e na luta ele está assim'] = S['L'][1]['pv'] == round(Z['gente'][d2]['pv'] * sar)
    # descansado é descansado: a Mana, o fôlego e o que é de uma vez por dia
    W = copy.deepcopy(E0); W['gente'][pid]['mana'] = 0; a = duelo._descansado(W, pid, True); R['descansado, a Mana está cheia'] = a['mana'] == estado.mana_max(W['gente'][pid]) and a['pv'] == estado.pv_max(W['gente'][pid]) and not a['hab_dia']
    # aceitar e largar
    marcado = dict(com=k, de='ele', lugar=lid, ate=hoje + 5, aposta=dict(t='nada'))
    def larga(sangue):
        E = copy.deepcopy(E0); mestre(E, duelo._marca(pid, marcado)); d_ = _arq(); antes = set(os.listdir(d_)); quieto(duelo.desafia, E, pid, k); arq = os.path.join(d_, next(x for x in sorted(set(os.listdir(d_)) - antes) if not x.endswith('_cena.json'))); S = json.load(open(arq, encoding='utf-8')); f, g = duelo._par(S)
        if sangue: f['pv'] -= 1; f['feriram'] = [g['nome']]
        f['estado'] = 'rendido'; quieto(duelo.fim, S); S['luta_fechada'] = True; luta.salva(S, arq); L = ' '.join(_linhas(quieto(ato.luta_fecha, E, S, arq))); os.remove(arq); return E, L
    E, L = larga(False); R['aceitar e largar sem sangue custa o que custa recusar'] = E['gente'][pid]['fama'] == 4 and gente.opiniao(E, k, pid) < gente.opiniao(E0, k, pid) and 'vale como recusa' in L and not estado.valida(E)
    E, L = larga(True); R['largar depois do sangue é só perder'] = E['gente'][pid]['fama'] == 5 and 'recusa' not in L and gente.opiniao(E, k, pid) >= gente.opiniao(E0, k, pid)
    # a Jura do Nome Calado: nunca tem fama
    import dons
    velho = dons.calado
    try:
        dons.calado = lambda E, q: q == pid; E = copy.deepcopy(E0); S, L = _duelo_dado(E, pid, k, dict(t='nada'), 'A'); R['o Nome Calado vence e não ganha fama, e a tela não a promete'] = E['gente'][pid]['fama'] == 5 and f'{eu}: +' not in ' '.join(L)
        W = copy.deepcopy(E0); cena(W, pid, salteadores(1, 5, random.Random(1)), forca=['caido']); xid, x = _pedido(W); R['nem por entregar um preso'] = 'de fama (1 em 5' not in x['opcoes']['b'] and 'a forca (1 em 5' in x['opcoes']['b']; quieto(caixa.responde, W, xid, 'b'); R['e não ganha mesmo'] = W['gente'][pid]['fama'] == 5
    finally: dons.calado = velho
    # a ordem como o jogador escreve
    le = duelo._le_ordem; R['a aposta escrita de outro jeito'] = all(le(x.split()) == ({'aposta': '20'}, ['Zé', 'da', 'Mata']) for x in ('Zé da Mata aposta=20', 'Zé da Mata aposta 20', 'Zé da Mata Aposta = 20', 'Zé da Mata 20 de prata', 'Zé da Mata por 20 de prata', 'Zé da Mata aposta=20 de prata')) and le(['Zé', 'aposta=Tecnica']) == ({'aposta': 'tecnica'}, ['Zé'])
    R['ninguém duela consigo'] = all('consigo mesmo' in (recusa(duelo.desafia, copy.deepcopy(E0), pid, x) or '') for x in (pid, eu))
    E = copy.deepcopy(E0); mestre(E, ['pessoa', pid, 'pv', 'soma', -int(E['gente'][pid]['pv'] * 0.5)]); y = quieto(duelo.lista, E, pid); R['ferido, a lista diz que é a ferida'] = 'um duelo pede 75%' in y and 'Ninguém aceita' not in y
    # a aposta que perdeu o sentido: ele já aprendeu a técnica
    tec = next(iter(E0['gente'][pid]['habilidades'])); E = copy.deepcopy(E0); arma = estado.pecas(E, pid)['arma']['id']; mestre(E, duelo._marca(pid, dict(marcado, aposta=dict(t='tecnica', item=arma, k=tec)))); y = quieto(duelo.desafia, E, pid, k); R['a técnica já sabida: o duelo se faz, só pela fama'] = 'só pela fama' in y and 'O DUELO:' in y
    # o ofício: a chance na mesa, e o pedido da classe que mudou
    E, p2 = mundo(); muda_classe(E, p2, 'C:forja:2', dict(forja=2)); m = _salta(E, p2); mestre(E, caminho._poe(p2, dict(m, elo=2, fase='espera', abre=E['relogio']['dia']))); m = _salta(E, p2); W, m2 = _responde(E, p2, 'a'); mestre(W, ['pessoa', p2, 'cansaco', 'soma', 8])
    R['a mesa diz a chance de agora antes do dado da prova'] = m2['fase'] == 'prova' and f"a sua chance agora é {duelo.diz_chance(caminho.chance(W, p2, m2))}" in caminho.voce(W)[0]
    xid, x = _elo_na_caixa(E, p2); muda_classe(E, p2, 'C:haste'); quieto(caminho.virada, E); R['a classe mudou com o pedido na caixa: ele cai, sem custo'] = bool(xid) and xid not in dict(caixa.abertos(E)) and caminho._m(E, p2)['chave'] == 'C:haste' and not caminho._m(E, p2)['falhou'] and not estado.valida(E)
    # a prata que ele leva de quem caiu vai com ele, e a frase diz quem
    W = copy.deepcopy(E0); cena(W, pid, B, 'v1', forca=['fugiu', 'morto']); d = _novo(W); quieto(desafeto._cresce, W, d); rico = max((q for q in W['gente'] if q not in (pid, d)), key=lambda q: W['gente'][q].get('moedas') or 0); mestre(W, ['pessoa', rico, 'moedas', 'soma', -40], ['pessoa', pid, 'moedas', 'soma', 40]); P0 = mercado.prata_do_mundo(W); mp, md = W['gente'][pid]['moedas'], W['gente'][d]['moedas']
    enc = desafeto._encontro(W, pid, v, d); mestre(W, ['pessoa', pid, 'marca.viagem', 'poe', dict(v, fase='encontro', encontro=enc)]); quieto(viagem.atacar, W, pid); a = estado.arq_abre(viagem.minha(W, pid)['luta']); S = json.load(open(a, encoding='utf-8')); S.update(fim='B', luta_fechada=True, comecou=True); S['L'][0].update(estado='caido', pv=0, estavel=True); luta.salva(S, a); y = quieto(viagem.acerta, W, pid)
    R['vencido na estrada, quem leva a prata é ele'] = f"{W['gente'][d]['nome']} não veio pela prata, mas leva" in y and 'Os salteadores levam' not in y and W['gente'][d]['moedas'] - md == mp - W['gente'][pid]['moedas'] > 0 and mercado.prata_do_mundo(W) == P0 and not estado.valida(W)
    return [_fim('DU17 OS FUROS DA CONFERÊNCIA', R)]


def du18(n):
    """o que a segunda conferência achou jogando: cada linha é um defeito que se viu na tela"""
    R = {}; E0, pid = mundo(); _para(E0, pid); nivel(E0, pid, 8); mestre(E0, ['pessoa', pid, 'fama', 'soma', 5 - (E0['gente'][pid].get('fama') or 0)]); eu = E0['gente'][pid]['nome']; hoje = E0['relogio']['dia']; lid = E0['gente'][pid]['lugar']; k = _adversario(E0, pid, serve=lambda q: duelo.tecnica_de(E0, pid, q) and not duelo.solto(E0, q)); quem = E0['gente'][k]['nome']
    # o mago de cajado também aposta contra a técnica: o que ele tem na mão é o foco
    E = copy.deepcopy(E0); I = E['itens']['itens']; arma = estado.pecas(E, pid)['arma']; foco = next(i for i, it in sorted(I.items()) if it.get('tipo') == 'foco' and it['cat'] == 0 and not estado._presa(E, it) and it['dur'][0] > 0); arma['uso'] = None; I[foco].update(dono=pid, uso='foco', onde=None)
    R['o foco é o penhor de quem não tem arma'] = duelo._penhor(E, pid)['id'] == foco and duelo._penhor(E0, pid)['id'] == arma['id']; ap = duelo._aposta_da_ordem(E, pid, k, 'tecnica', 0.5); R['e a ordem o aceita'] = ap['t'] == 'tecnica' and ap['item'] == foco
    W = copy.deepcopy(E); xid = quieto(duelo.chega, W, pid, k); x = dict(caixa.abertos(W))[xid]; R['a carta lhe oferece a letra da técnica'] = I[foco]['nome'] in x['opcoes']['b'] and 'recuso' in x['opcoes'].get('c', '')
    W = copy.deepcopy(E); _duelo_dado(W, pid, k, ap, 'B'); R['perdido, o foco muda de mão'] = W['itens']['itens'][foco]['dono'] == k and not estado.valida(W)
    I[foco].update(uso=None); R['de mão vazia, a recusa diz por quê'] = 'mão está vazia' in (recusa(duelo._aposta_da_ordem, E, pid, k, 'tecnica', 0.5) or '')
    R['a ordem `NOME tecnica` é a aposta'] = duelo._le_ordem(['Zé', 'técnica']) == ({'aposta': 'técnica'}, ['Zé'])
    # quem já mandou a carta não se desafia à parte (ia embora no dia seguinte, e a carta aceita virava falta)
    W = copy.deepcopy(E0); quieto(duelo.chega, W, pid, k); R['quem já chamou espera a resposta'] = 'já chamou você' in (recusa(duelo.desafia, W, pid, k) or '')
    # o rival que veio de longe para a prova de ofício não vai embora por causa de um duelo
    E, p2 = mundo(); muda_classe(E, p2, 'C:forja:2', dict(forja=2)); m = _salta(E, p2); mestre(E, caminho._poe(p2, dict(m, elo=2, fase='espera', abre=hoje))); m = _salta(E, p2); W, m = _responde(E, p2, 'a'); b = m['contra']; mestre(W, ['pessoa', b, 'marca.duelo_casa', 'poe', dict(casa=lid if lid != m['lugar'] else next(z for z, l in sorted(W['lugares'].items()) if l.get('pop') and z != lid), volta=m['ate'] + 1)])
    _duelo_dado(W, p2, b, dict(t='nada'), 'A'); cuida(W, p2); dias(W, p2, 3); R['o rival da prova de ofício fica até ela, haja o duelo que houver'] = caminho._m(W, p2)['fase'] == 'prova' and W['gente'][b]['lugar'] == m['lugar'] and '2d20' not in (recusa(caminho.prova, W, p2) or ''); R['e a prova se faz'] = caminho._m(W, p2)['fase'] in ('degrau', 'fechado')
    # a ordem que a abertura sugere é a primeira da lista
    W = copy.deepcopy(E0); t = quieto(duelo.desafia, W, pid, k); ls = t.split('\n'); i = next(j for j, l in enumerate(ls) if l.startswith('ORDENS DE AGORA')); R['a abertura sugere a primeira ordem da lista'] = f"{eu}: {ls[i + 1].split('`')[1]}" in ls[-1]; shutil.rmtree(_arq())
    # quem cai sangrando depois do fim, e quem vence sem ter ferido
    a, b = _par_de_builds(random.Random(3)); luta.semente(5); S = luta.nova([a], [b], 'perto'); duelo.marca(S, 'Ana', 'Bento'); f = S['L'][1]; f['pv'] = duelo._limite(S, f); duelo.fim(S); n0 = len(S['log']); f['pv'] = 0; duelo.cai(S, f); R['o duelo não acaba duas vezes'] = 'já acabado' in S['log'][n0] and S['duelo']['venceu'] == 'Ana'
    W = copy.deepcopy(E0); S, L = _duelo_dado(W, pid, k, dict(t='nada'), 'A'); R['vencer sem tocar no outro não dá experiência, e a tela diz'] = any('sem experiência: não foi você' in l for l in L) and W['gente'][pid].get('experiencia') == E0['gente'][pid].get('experiencia')
    return [_fim('DU18 O QUE JOGAR MOSTROU', R)]


PROVAS = {f'DU{i}': f for i, f in enumerate((du1, du2, du3, du4, du5, du6, du7, du8, du9, du10, du11, du12, du13, du14, du15, du16, du17, du18), 1)}


def provas(n=300, so=()):
    out = []
    with pasta():
        for nome, f in PROVAS.items():
            if so and nome not in so: continue
            try: out += f(n)
            except SystemExit as e: out.append((nome, f'QUEBROU: {e}', False))
            except Exception as e: import traceback; out.append((nome, f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()[:200]}', False))
    return out


if __name__ == '__main__':
    n_ = next((int(a) for a in sys.argv[1:] if a.isdigit()), 300); so_ = next((a[3:].upper().split(',') for a in sys.argv[1:] if a.startswith('so=')), ()); mau = [a for a in sys.argv[1:] if not a.isdigit() and not a.startswith('so=')]
    if mau or [x for x in so_ if x not in PROVAS]: print(__doc__); sys.exit(2)
    res = provas(n_, so_)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
