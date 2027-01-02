"""O BANCO DA ETAPA DO PESO (PS1 a PS9: projeto/etapa_peso/DESENHO.md, "As metas").
Tudo roda em mundos gerados e em pastas de rascunho; a entrada, numa CÓPIA do mundo/ e do ensaio/: nada toca um save de verdade.
  PS1 a luta não muda · PS2 a entrada (determinística, um evento, a segunda recusa) · PS3 o fio do ferreiro (e dos outros berços), as cinco chaves alcançáveis ·
  PS4 o relógio do inimigo · PS5 a prata · PS6 os laços (os robôs: o namorador, o sovina, o generoso; a mágoa dura) · PS7 o perigo que chega (o morador, um ano) ·
  PS8 o oculto não vaza · PS9 a MESA cresce no máximo 0,6 KB.
Uso: python3 provas_peso.py [SEMENTES] [robos=N] [so=PS3,PS4]      (padrão: 12 sementes, robôs em 5; dentro do provas_mundo.py: o PS7 roda no provas_ano.py)"""
import sys, os, io, time, random, shutil, tempfile, contextlib, statistics, json
import estado, tabelas_mundo as M, tabelas_fio as TF, tabelas_lacos as TL

AQUI = os.path.dirname(os.path.abspath(__file__))


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


@contextlib.contextmanager
def rascunho():
    d = tempfile.mkdtemp(prefix='m10_peso_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


@contextlib.contextmanager
def dado(semente):
    """o 2d20 do jogador com semente fixa (só no banco: no jogo é o secrets)"""
    import teste
    velho = teste.d20x; R = random.Random(semente); teste.d20x = lambda: [R.randint(1, 20)]
    try: yield
    finally: teste.d20x = velho


def recusa(f, *a, **k):
    try: quieto(f, *a, **k); return None
    except SystemExit as e: return str(e)


def sn(x): return 'sim' if x else 'NÃO'
def retrato(E): return json.dumps({k: E[k] for k in estado.ARQS}, sort_keys=True, ensure_ascii=False)


def mundo_com(s, berco='forja', nome='Teste'):
    """o mundo gerado da semente, com o personagem nascido no berço pedido (o primeiro, se não houver)"""
    import gera, cria
    E, _ = quieto(gera.mundo, s); bs = cria.bercos(E)
    i = next((k for k, b in enumerate(bs) if b['molde'] == berco), 0)
    quieto(cria.nasce, E, 'humano', i, 'fio', nome); return E


def entra(E):
    import peso
    return quieto(peso.entrada, E)


def vai(E, lid): estado.aplica(E, 'mestre', [['pessoa', 'eu', 'lugar', 'poe', lid]], texto='o banco: o personagem vai')


def cadeia(E, semente=1):
    """o personagem cumpre as cinco chaves pelo estado (o banco anda por ele: vai ao lugar, investiga, forja, limpa a masmorra, toma a peça). Devolve (abertas, linhas)"""
    import fio, itens
    L = []
    with dado(semente):
        for _ in range(12):
            F = fio.de(E, 'eu')
            if not F or F.get('fim'): break
            c = F['camadas'][F['abertas']]
            if c['k'] == 'lembra':
                g = E['gente'].get(c.get('quem')) or {}
                vai(E, g['lugar'] if g.get('estado') == 'vivo' else (c['onde'] if E['lugares'][c['onde']]['tipo'] != 'masmorra' else E['lugares'][c['onde']]['vizinhos'][0]))
                for _ in range(6):
                    r = recusa(lambda: L.extend(fio.investigar(E, 'eu')))
                    if r or fio.de(E, 'eu')['abertas'] > F['abertas']: break
                if r: L.append('RECUSA: ' + r)
            elif c['k'] in ('investiga', 'lugar'):
                lo = c['onde'] if c['k'] == 'investiga' else fio.onde_heranca(E, F)[0]
                if lo not in E['lugares']: L.append('a herança sem lugar'); break
                vai(E, lo if E['lugares'][lo]['tipo'] not in ('masmorra', 'sala') else E['lugares'][lo]['vizinhos'][0])
                for _ in range(10):
                    r = recusa(lambda: L.extend(fio.investigar(E, 'eu')))
                    if r or fio.de(E, 'eu')['abertas'] > F['abertas']: break
                if r: L.append('RECUSA: ' + r)
            elif c['k'] == 'feito':
                it = itens.item('arma', c['cat'], 'Obra do banco', familia='espada', dono='eu'); it['feito_por'] = 'eu'
                estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='o banco: a obra'); L += fio.confere(E, 'eu')
            elif c['k'] == 'limpa':
                m = next(k for k, l in sorted(E['lugares'].items()) if isinstance(l, dict) and l.get('tipo') == 'masmorra' and not l.get('limpa'))
                estado.aplica(E, 'mestre', [['lugar', m, 'limpa', 'poe', dict(dia=E['relogio']['dia'], quem=['eu'])]], texto='o banco: a masmorra limpa'); L += fio.confere(E, 'eu')
            else:
                h = F['heranca']
                if h.get('item'): estado.aplica(E, 'mestre', [['item', h['item'], 'dono', 'poe', 'eu']], texto='o banco: a peça na mão')
                else: estado.aplica(E, 'mestre', [['lugar', h['masmorra'], 'limpa', 'poe', dict(dia=E['relogio']['dia'], quem=['eu'])]], texto='o banco: a masmorra da herança limpa')
                L += fio.confere(E, 'eu')
            if fio.de(E, 'eu')['abertas'] == F['abertas']: L.append(f"a camada {F['abertas'] + 1} ({c['k']}) não abriu"); break
    return fio.de(E, 'eu')['abertas'], L


# ---------- PS1 A LUTA NÃO MUDA ----------
def ps1(n):
    """os mesmos lados, uma vez com o afeto, o rancor e a marca do fio nas fichas, outra sem: a mesma semente da luta dá a mesma luta, golpe por golpe"""
    import luta, tabelas as T
    from pessoas import padrao, veste
    R = random.Random(3401); casos = iguais = 0; FAM = ('espada', 'machado', 'lança', 'martelo', 'adaga')
    for i in range(n):
        spec = [[dict(nome=f'{lado}{j}', niv=R.choice([1, 5, 12, 20, 50, 150]), molde=R.choice(list(T.MOLDES)), fam=R.choice(FAM), cat=R.randint(0, 5), arm=R.choice(list(T.MATERIAIS)))
                 for j in range(R.choice([1, 1, 2, 3]))] for lado in 'AB']
        ini = R.choice(['perto', 'longe', 'colado']); sem = 34000 + i
        def faz(lado, peso):
            out = []
            for s in lado:
                p = veste(padrao(s['nome'], s['niv'], molde=s['molde']), arma=(s['fam'], s['cat']), armadura=(s['arm'], s['cat']))
                if peso: p['afeto'] = {'eu': dict(a=R.randint(0, 100), r=R.randint(0, 100), da=1)}; p.setdefault('marca', {})['fio_de'] = 'eu'
                out.append(p)
            return out
        res = []
        for peso in (True, False):
            luta.semente(sem); S = luta.nova(faz(spec[0], peso), faz(spec[1], peso), inicio=ini, quieto=True); luta.corre(S)
            res.append((S['fim'], S['r'], [(f['pv'], len(f['feridas']), f['estado'], f.get('folego')) for f in S['L']]))
        casos += 1; iguais += res[0] == res[1]
    return [('PS1 A LUTA NÃO MUDA: os mesmos lados com o afeto, o rancor e a marca do fio nas fichas, e sem eles: a mesma luta, dado por dado (o provas.py 600 e o estresse.py 1500 rodam à parte, iguais)',
             f"{iguais} de {casos} lutas iguais", iguais == casos)]


# ---------- PS2 A ENTRADA ----------
def _entrada_copia(src):
    import turno, peso
    with rascunho() as d:
        shutil.copytree(src, d, dirs_exist_ok=True)
        E = estado.carrega(); eu = estado.eu(E); ja = (E['mundo'].get('oculto') or {}).get(TF.MARCO)
        if not peso.tem(E):                                 # o save sem região (o ensaio/ é da vila de prova): a entrada recusa e não muda nada
            r0 = retrato(E); m = recusa(peso.entrada, E)
            return dict(sem_regiao=True, recusa=m is not None and retrato(E) == r0, P=estado.valida(E))
        m0 = len(turno.mesa(E).encode('utf-8')) if eu else 0; ev0 = E['relogio']['eventos']
        evs = []
        if ja is None: entra(E); evs = [e for e in E['_novos'] if e['id'] > ev0]; estado.grava(E)
        E = estado.carrega(); r1 = retrato(E)
        duas = recusa(peso.entrada, E) is not None; igual = retrato(E) == r1
        cresce = len(turno.mesa(estado.carrega()).encode('utf-8')) - m0 if eu and ja is None else None
        return dict(r=r1, evs=[e['tipo'] for e in evs], duas=duas, igual=igual, P=estado.valida(E), cresce=cresce, ja=ja, E=E, eu=eu)


def ps2(n):
    out = []; ok = True
    for s in (7, 11):                                       # o mundo gerado, duas vezes da mesma semente
        A = mundo_com(s); B = mundo_com(s); entra(A); entra(B)
        d = retrato(A) == retrato(B); um = sum(1 for e in A['_novos'] if e['tipo'] == 'entrada') == 1
        import peso
        r0 = retrato(A); duas = recusa(peso.entrada, A) is not None and retrato(A) == r0
        ok = ok and d and um and duas and not estado.valida(A)
        out.append(f"semente {s}: igual nas duas vezes {sn(d)}, um evento {sn(um)}, a segunda recusa sem mudar nada {sn(duas)}")
    for nome in ('mundo', 'ensaio'):
        src = os.path.join(AQUI, nome)
        if not os.path.exists(os.path.join(src, 'relogio.json')): out.append(f"{nome}/: não há save"); continue
        a = _entrada_copia(src)
        if a.get('sem_regiao'):
            ok = ok and a['recusa']; out.append(f"{nome}/: sem região (não é do mundo novo): a entrada {'recusa sem mudar nada' if a['recusa'] else 'NÃO RECUSA'}"); continue
        b = _entrada_copia(src)
        bom = a['r'] == b['r'] and a['duas'] and a['igual'] and not a['P'] and (a['ja'] is not None or a['evs'] == ['entrada'])
        ok = ok and bom
        out.append(f"{nome}/" + (f" (a entrada já rodou neste save, Dia {a['ja']})" if a['ja'] is not None else '') + f": duas cópias, o mesmo estado {sn(a['r'] == b['r'])}; "
                   f"os eventos: {', '.join(a['evs']) or '—'}; a segunda recusa sem mudar nada {sn(a['duas'] and a['igual'])}; o estado {'inteiro' if not a['P'] else 'QUEBRADO: ' + a['P'][0]}")
    return [('PS2 A ENTRADA: determinística pela semente e pelo estado do dia, gravada num evento só; rodar de novo recusa e não muda nada (numa CÓPIA do mundo/ e do ensaio/)', ' · '.join(out), ok)]


# ---------- PS3 O FIO ----------
def ps3(n):
    import fio, historia
    out = []; ruins = []; tipos = {}; leg = [0, 0]; novos = 0; camadas = {}; berco_ok = 0; nb = 0
    for s in range(1, n + 1):
        E = mundo_com(500 + s); entra(E); F = fio.de(E, 'eu')
        ms = {m['nome'] for m in historia.mestres(E['mundo'].get('cronica') or [])}
        prob = []
        if not F: ruins.append(f"{500 + s}: sem fio"); continue
        a = F['antepassado']; tipos[F['tipo']] = tipos.get(F['tipo'], 0) + 1
        if F['tipo'] != 'mestre' or a['nome'] not in ms: prob.append(f"o antepassado ({a['diz']}) não é mestre da crônica")
        h = F['heranca']
        if h.get('item') and h['item'] not in E['itens']['itens']: prob.append('a peça da herança não existe')
        if not h.get('item') and h.get('masmorra') not in E['lugares']: prob.append('a herança sem lugar')
        q = fio.inimigo(E, F)
        if (E['gente'].get(q) or {}).get('estado') != 'vivo': prob.append('o inimigo não está vivo')
        novos += sum(1 for x in F['inimigos'] if ((E['gente'].get(x) or {}).get('marca') or {}).get('fio_de'))
        camadas[len(F['inimigos'])] = camadas.get(len(F['inimigos']), 0) + 1
        if estado.valida(E): prob.append('o estado quebrou na entrada: ' + estado.valida(E)[0])
        k, L = cadeia(E, 500 + s)
        if k != TF.CAMADAS: prob.append(f"só {k} camadas abertas ({L[-1] if L else ''})")
        if a.get('classe'):
            leg[0] += 1; leg[1] += a['classe'] in ((E['gente']['eu'].get('marca') or {}).get('feitos_classe') or [])
        if estado.valida(E): prob.append('o estado quebrou na cadeia: ' + estado.valida(E)[0])
        if prob: ruins.append(f"{500 + s}: " + '; '.join(prob))
    for s, b in enumerate(('caça', 'guarda', 'mercador'), 1):          # os outros berços: a lenda morta ou a casa caída
        for t in range(max(2, n // 4)):
            E = mundo_com(600 + 10 * s + t, berco=b); entra(E); F = fio.de(E, 'eu'); nb += 1
            if F and F['tipo'] in ('lenda', 'casa', 'mestre') and cadeia(E, 600 + s)[0] == TF.CAMADAS and not estado.valida(E): berco_ok += 1
            elif F: ruins.append(f"{600 + 10 * s + t} ({b}): o fio de {F['tipo']} não fechou")
            else: ruins.append(f"{600 + 10 * s + t} ({b}): sem fio")
    import mercado                                          # o inimigo que nasce (ninguém vivo na faixa): a faixa fechada à força, no banco
    velho = TF.FAIXA; TF.FAIXA = (99.0, 99.5); nasce_ok = 0; m = 3
    try:
        for t in range(m):
            E = mundo_com(650 + t); p0 = mercado.prata_do_mundo(E); entra(E); F = fio.de(E, 'eu')
            novos_ = [x for x in F['inimigos'] if ((E['gente'].get(x) or {}).get('marca') or {}).get('fio_de') == 'eu']
            if novos_ and len(novos_) == len(F['inimigos']) and mercado.prata_do_mundo(E) == p0 and not estado.valida(E) and all(E['gente'][x]['estado'] == 'vivo' for x in novos_) and cadeia(E, 650 + t)[0] == TF.CAMADAS: nasce_ok += 1
            else: ruins.append(f"{650 + t} (o inimigo que nasce): não fechou")
    finally: TF.FAIXA = velho
    ok = not ruins and leg[0] == leg[1]
    out.append(f"{n} ferreiros: o antepassado mestre da crônica, a herança num lugar que existe, o inimigo vivo e as cinco chaves abertas pelo estado em {n - sum(1 for r in ruins if '(' not in r.split(':')[0])} de {n}")
    out.append(f"as camadas do inimigo: " + ', '.join(f"{k}: {v}" for k, v in sorted(camadas.items())) + f"; inimigos nascidos para o fio: {novos}")
    out.append(f"o antepassado de peça Lendária (o Legatário da Bigorna): {leg[0]}, a chave do legado gravada no fim em {leg[1]}")
    out.append(f"os outros berços (caça, guarda, mercador): o fio fechou em {berco_ok} de {nb}")
    out.append(f"sem ninguém vivo na faixa, o inimigo nasce (o nível do alvo, a prata do lugar, a prata do mundo igual) e o fio fecha: {nasce_ok} de {m}")
    if ruins: out.append('FALHAS: ' + ' | '.join(ruins[:4]))
    return [('PS3 O FIO: o do ferreiro sempre tem antepassado da crônica, herança num lugar que existe, inimigo vivo e cinco chaves alcançáveis pelo estado (o banco as cumpre uma a uma)', ' · '.join(out), ok)]


# ---------- PS4 O RELÓGIO ----------
def ps4(n):
    import fio, frentes, mercado
    out = []; ok = True
    E = mundo_com(701); entra(E); F = fio.de(E, 'eu'); fid = F['frente']; p0 = mercado.prata_do_mundo(E)
    quieto(frentes.passo, E, fid, 'o banco'); quieto(frentes.passo, E, fid, 'o banco'); antes = frentes.todas(E)[fid]['passo']
    k, _ = cadeia_uma(E, 701); depois = frentes.todas(E)[fid]['passo']
    recua = antes == 2 and depois == 1 and k == 1
    for _ in range(6):
        if frentes.todas(E)[fid].get('fim'): break
        quieto(frentes.passo, E, fid, 'o banco')
    f = frentes.todas(E)[fid]; F = fio.de(E, 'eu')
    fecha = f['passo'] == 6 and f.get('fim') == 'desfecho' and F.get('perdido') is not None
    k2, _ = cadeia_uma(E, 702); sem_volta = frentes.todas(E)[fid]['passo'] == 6 and fid not in frentes.ativas(E)
    prata = mercado.prata_do_mundo(E) == p0
    ok = recua and fecha and sem_volta and prata and not estado.valida(E)
    out.append(f"o relógio anda (dois passos) e a camada aberta tira um: {antes} → {depois} ({sn(recua)}); o passo 6 fecha (o desfecho e o fio perdido): {sn(fecha)}; "
               f"depois dele, a camada aberta não o desfaz: {sn(sem_volta)}; a prata do mundo igual nos seis passos: {sn(prata)}")
    vistos = {'mais': None, 'ultimo': None, 'depois': None}
    for s in range(702, 760):                               # o inimigo morto: a camada seguinte, ou o erro desfeito; e o morto depois do desfecho
        E = mundo_com(s); entra(E); F = fio.de(E, 'eu'); fid = F['frente']; q = fio.inimigo(E, F)
        chave = 'mais' if len(F['inimigos']) > 1 else 'ultimo'
        if vistos[chave] is None:
            quieto(frentes.passo, E, fid, 'o banco'); quieto(frentes.passo, E, fid, 'o banco'); quieto(frentes.passo, E, fid, 'o banco')
            estado.aplica(E, 'mestre', [['pessoa', q, 'estado', 'poe', 'morto']], texto='o banco: o herdeiro do erro morre'); quieto(frentes.virada, E)
            G = fio.de(E, 'eu'); f = frentes.todas(E)[fid]
            if chave == 'mais':
                nf = frentes.todas(E).get(G['frente']) or {}
                vistos['mais'] = f.get('fim') == 'barrada' and G['ativo'] == 1 and G['frente'] != fid and nf.get('dono') == F['inimigos'][1] and nf.get('passo') == 1 and not estado.valida(E)
            else:
                vistos['ultimo'] = f.get('fim') == 'barrada' and G.get('desfeito') is not None and not estado.valida(E)
        elif vistos['depois'] is None:
            for _ in range(6): quieto(frentes.passo, E, fid, 'o banco')
            estado.aplica(E, 'mestre', [['pessoa', q, 'estado', 'poe', 'morto']], texto='o banco: o herdeiro do erro morre depois do desfecho'); quieto(fio.virada, E)
            G = fio.de(E, 'eu'); vistos['depois'] = (G['ativo'] == 1 if len(F['inimigos']) > 1 else G.get('desfeito') is not None) and not estado.valida(E)
        if all(v is not None for v in vistos.values()): break
    ok = ok and all(vistos.values())
    out.append(f"o inimigo morto com outra camada atrás: a frente barra e a seguinte começa dois passos atrás ({sn(vistos['mais'])}); o último morto: o erro desfeito ({sn(vistos['ultimo'])}); "
               f"morto depois do desfecho: a camada seguinte (ou o desfeito) ainda vem ({sn(vistos['depois'])})")
    return [('PS4 O RELÓGIO DO INIMIGO: anda e recua pela regra; o passo 6 fecha sem volta; o inimigo morto passa a camada seguinte quando houver', ' · '.join(out), ok)]


def cadeia_uma(E, semente):
    """abre só a próxima camada (o banco anda por ele)"""
    import fio
    F = fio.de(E, 'eu'); k0 = F['abertas']; L = []
    with dado(semente):
        c = F['camadas'][k0]
        if c['k'] == 'lembra':
            g = E['gente'].get(c.get('quem')) or {}
            if g.get('estado') == 'vivo': vai(E, g['lugar'])
            for _ in range(6):
                if recusa(lambda: L.extend(fio.investigar(E, 'eu'))) or fio.de(E, 'eu')['abertas'] > k0: break
    return fio.de(E, 'eu')['abertas'], L


# ---------- os robôs do ano (PS5, PS6, PS7, PS8) ----------
def _vive(E, dias, cada_dia=None, olha=None):
    """o robô vive `dias` dias do relógio: come, trabalha (a jornada paga 3 de prata do lugar, se o lugar tem), dorme no chão, espera o dia virar;
    cada_dia(E, d) faz o que o robô faz; olha(E, d) mede no fim do dia (d: o dia contado da partida)"""
    import ato
    d0 = E['relogio']['dia']
    while E['relogio']['dia'] - d0 < dias:
        d = E['relogio']['dia'] - d0; p = E['gente']['eu']
        if p['estado'] != 'vivo': return d
        lid = p['lugar']
        try:
            if p['corpo']['fome'] >= 3 and p['moedas'] >= 1: quieto(ato.comer, E, 'eu')
            if cada_dia: cada_dia(E, d)
            if E['relogio']['dia'] - d0 == d and E['relogio']['bloco'] + 2 < M.BLOCOS_DIA - 3:
                quieto(ato.passa, E, 'eu', 2, 'trabalhar', esforco='pesado', para=False,
                       mais=lambda i: [['estoque', lid, 'prata', 'soma', -3], ['pessoa', 'eu', 'moedas', 'soma', 3]] if i == 0 and E['lugares'][lid]['estoque'].get('prata', 0) >= 3 else [])
            if E['relogio']['dia'] - d0 == d and E['relogio']['bloco'] + 3 < M.BLOCOS_DIA: quieto(ato.dormir, E, 'eu', 3, chao=True, para=False)
        except SystemExit: pass
        if E['relogio']['dia'] - d0 == d:
            try: quieto(ato.passa, E, 'eu', M.BLOCOS_DIA - E['relogio']['bloco'], 'esperar', para=False)
            except SystemExit: pass
        if E['relogio']['dia'] - d0 == d: raise SystemExit(f'o robô parou no dia {d}: o dia não vira')
        if olha: olha(E, d)
    return dias


def _alvo(E, junto=True):
    """a pessoa da vila do personagem que o robô escolhe: adulta, livre, fora da família, viva, e que não é o inimigo do fio"""
    import gente, fio
    F = fio.de(E, 'eu'); inim = set(F['inimigos']) if F else set(); lid = E['gente']['eu']['lugar']
    xs = sorted(k for k, g in E['gente'].items() if isinstance(g, dict) and g.get('estado') == 'vivo' and not g.get('jogador') and (g.get('lugar') == lid or not junto)
                and (g.get('idade') or 0) >= TL.CORTE_IDADE and g.get('papel') != 'criança' and not g.get('rival') and k not in inim and not gente._familia(E, 'eu', k) and gente._livre(E, k) and not estado.fora(E, k))
    return xs[0] if xs else None


def _companheiro(E):
    k = _alvo(E)
    if k: estado.aplica(E, 'mestre', [['pessoa', 'eu', f'lacos.{k}', 'poe', 'jurado'], ['pessoa', k, f'lacos.eu', 'poe', 'jurado'],
                                      ['pessoa', k, 'afeto.eu', 'poe', dict(a=TL.LACO_ENTRADA['jurado'], r=0, da=E['relogio']['dia'], pago=E['relogio']['dia'])]], texto='o banco: o companheiro jura')
    return k


def namorador(s):
    import gente, mercado
    E = mundo_com(800 + s, nome='Namorador'); entra(E); E['gente']['eu']['idade'] = max(TL.CORTE_IDADE, E['gente']['eu'].get('idade') or 0); k = _alvo(E); M_ = dict(casou=None, peito=None, cortes=0, pedidos=0)
    p0 = mercado.prata_do_mundo(E)
    def dia(E, d):
        nonlocal k
        if M_['casou'] or not k or E['gente'][k]['estado'] != 'vivo' or E['gente'][k]['lugar'] != E['gente']['eu']['lugar']:
            if not M_['casou'] and (not k or E['gente'][k]['estado'] != 'vivo'): k = _alvo(E)
            return
        a, r = gente.afeto(E, k, 'eu')
        if a >= TL.CORTE_AFETO and M_['peito'] is None: M_['peito'] = d
        corte = 'eu' in E['gente'] and k in ((E['gente']['eu'].get('marca') or {}).get('corte') or {})
        if corte and E['gente']['eu']['moedas'] >= TL.FESTA_PRATA and d % 7 == 3:
            M_['pedidos'] += 1; recusa(gente.pede, E, 'eu', k)
            if gente.conjuge(E, 'eu') == k: M_['casou'] = d
        elif a >= TL.CORTE_AFETO and not corte and d % 7 == 1:
            M_['cortes'] += 1; recusa(gente.corte, E, 'eu', k)
        elif not corte and d % 7 == 0 and E['gente']['eu']['moedas'] >= 30: recusa(gente.presente, E, 'eu', k, 20)
    with dado(8800 + s): _vive(E, 364, dia)
    c = gente.conjuge(E, 'eu')
    return dict(M_, ficou=bool(c), prata=(p0, mercado.prata_do_mundo(E)), P=estado.valida(E))


def companheiro(s, paga):
    import gente, mercado
    E = mundo_com(900 + s, nome='Generoso' if paga else 'Sovina'); entra(E); k = _companheiro(E); M_ = dict(traiu=None, leal=[])
    p0 = mercado.prata_do_mundo(E)
    def dia(E, d):
        if not k or E['gente'][k]['estado'] != 'vivo': return
        if (E['gente']['eu'].get('lacos') or {}).get(k) != 'jurado':
            if M_['traiu'] is None and (E['gente']['eu'].get('lacos') or {}).get(k) == 'inimigo': M_['traiu'] = d
            return
        if paga and d % 7 == 0:
            if E['gente'][k]['lugar'] != E['gente']['eu']['lugar'] and E['lugares'][E['gente'][k]['lugar']]['tipo'] not in ('masmorra', 'sala', 'ermo', 'estrada'): vai(E, E['gente'][k]['lugar'])      # o generoso vai atrás de quem mudou de lugar
            recusa(gente.paga, E, 'eu', k); recusa(gente.presente, E, 'eu', k, 5)
        if d % 28 == 0: a, r = gente.afeto(E, k, 'eu'); M_['leal'].append(a - r)
    _vive(E, 364, dia)
    if M_['traiu'] is None and k and (E['gente']['eu'].get('lacos') or {}).get(k) == 'inimigo': M_['traiu'] = 364
    return dict(M_, k=k, querer=gente.ganancia(E, k)[0] if k else None, prata=(p0, mercado.prata_do_mundo(E)), P=estado.valida(E))


def magoa():
    """a mágoa dura: a mesma pessoa com afeto 50 e rancor 50, sem alimento, uma estação inteira"""
    import gente
    E = mundo_com(990, nome='Magoado'); entra(E); k = _alvo(E, junto=False)
    estado.aplica(E, 'mestre', [['pessoa', k, 'afeto.eu', 'poe', dict(a=50, r=50, da=1)]], texto='o banco: o afeto e a mágoa')
    _vive(E, M.ESTACAO)
    return gente.afeto(E, k, 'eu')


_MORADOR = {}
def morador(s):
    """o morador (PS7): nasce, passa pela entrada e vive um ano parado na vila dele; o banco olha as frentes perto todo dia, os ramos novos perto, a prata e a MESA"""
    if s in _MORADOR: return _MORADOR[s]
    import peso, frentes, mercado, turno, fio
    E = mundo_com(400 + s, berco='forja', nome='Morador'); entra(E); p0 = mercado.prata_do_mundo(E)
    est = [False] * 4; vistos = set(frentes.todas(E)); ramos_mes = {}; vaza = []; q0 = fio.inimigo(E, fio.de(E, 'eu'))
    def olha(E, d):
        if peso.perto_dele(E, 'eu'): est[min(3, d // M.ESTACAO)] = True
        d0 = peso._perto(E, 'eu')
        for fid, f in frentes.todas(E).items():
            if fid in vistos: continue
            vistos.add(fid)
            if f.get('ramo_de') and d0.get(f['onde'], 99) <= TL.PERTO: ramos_mes[d // 28] = ramos_mes.get(d // 28, 0) + 1
        if d % 30 == 29: vaza.extend(_vazou(E, turno.mesa(E)))
    with rascunho(): _vive(E, 364, olha=olha)
    r = dict(est=est, ramos=max(ramos_mes.values() or [0]), nramos=sum(ramos_mes.values()), prata=(p0, mercado.prata_do_mundo(E)), vaza=vaza, P=estado.valida(E))
    _MORADOR[s] = r; return r


def _vazou(E, txt):
    """o que a parte pública da MESA não pode dizer: o número do afeto e do rancor, o relógio e a frente do fio, o nome do inimigo antes da terceira camada"""
    import fio, re
    pub = txt.split('## SÓ O MESTRE')[0]; F = fio.de(E, 'eu'); out = []
    if re.search(r'\bafeto\b|\brancor\b|lealdade', pub): out.append('o afeto em palavra de número')
    if F:
        for ln in pub.splitlines():
            if 'herdeiro do erro' in ln or re.search(rf"\b{F['frente']}\b", ln): out.append('a frente do fio: ' + ln[:160])
        if F['abertas'] < 3:
            nomes = {E['gente'][q]['nome'] for q in F['inimigos'] if q in E['gente']}
            for ln in pub.splitlines():
                if any(nm in ln for nm in nomes) and re.search(r'\bfio\b|\bsangue\b|\berro\b|\bherança\b', ln): out.append('o nome do inimigo junto do fio: ' + ln[:200])
    return out


def ps5(n, nr):
    import fio, frentes, mercado, peso
    linhas = []; ok = True
    rs = [morador(s) for s in range(1, nr + 1)]
    m = [r for r in rs if r['prata'][0] != r['prata'][1]]; ok = ok and not m
    linhas.append(f"o morador ({nr} anos com o fio andando): a prata igual do primeiro ao último dia em {nr - len(m)}")
    E = mundo_com(711); entra(E); fid = fio.de(E, 'eu')['frente']; p0 = mercado.prata_do_mundo(E)
    for _ in range(6): quieto(frentes.passo, E, fid, 'o banco')
    a = mercado.prata_do_mundo(E) == p0; ok = ok and a
    import gera
    E2, _ = quieto(gera.mundo, 712); E2['mundo']['oculto'][TF.MARCO] = 1
    g = [k for k, f in frentes.ativas(E2).items() if f['molde'] == 'trono']
    b = True
    if g:
        p1 = mercado.prata_do_mundo(E2)
        for _ in range(6): quieto(frentes.passo, E2, g[0], 'o banco')
        gu = [k for k, f in frentes.ativas(E2).items() if f['molde'] == 'guerra']
        for k in gu:
            for _ in range(6):
                if frentes.todas(E2)[k].get('fim'): break
                quieto(frentes.passo, E2, k, 'o banco')
        b = mercado.prata_do_mundo(E2) == p1 and bool(gu)
    ok = ok and b
    linhas.append(f"os seis passos do inimigo (o metal comprado, o preço na cabeça, a herança tomada): a prata igual {sn(a)}; a guerra que nasce do trono, com as armas pagas ao ferreiro: {sn(b)}")
    return [('PS5 A PRATA: fecha a conta em todo o ano (o que o inimigo leva sai de alguém; a festa, o presente, o querer, o cônjuge e a traição só mudam de mão)', ' · '.join(linhas), ok)]


def ps6(n, nr):
    nm = [namorador(s) for s in range(1, nr + 1)]; sv = [companheiro(s, False) for s in range(1, nr + 1)]; gn = [companheiro(s, True) for s in range(1, nr + 1)]
    a, r = magoa()
    casou = [x for x in nm if x['casou'] is not None]; traiu = [x for x in sv if x['traiu'] is not None]; traiu_g = [x for x in gn if x['traiu'] is not None]
    prata = all(x['prata'][0] == x['prata'][1] for x in nm + sv + gn); inteiro = all(not x['P'] for x in nm + sv + gn)
    ok = len(casou) >= 0.6 * nr and len(traiu) >= 0.6 * nr and not traiu_g and r > a and prata and inteiro
    dias = [x['casou'] for x in casou]; dt = [x['traiu'] for x in traiu]
    return [('PS6 OS LAÇOS: o afeto e o rancor saem da memória e dos atos; a mágoa dura mais; num ano de robôs o namorador casa, o companheiro do sovina trai e o do generoso não',
             f"o namorador casa em {len(casou)} de {nr} (o dia: mediana {statistics.median(dias) if dias else '—'}; o amigo do peito: mediana {statistics.median([x['peito'] for x in nm if x['peito'] is not None] or [0])}; a faixa: 60% ou mais); "
             f"o sovina é traído em {len(traiu)} de {nr} (o dia: mediana {statistics.median(dt) if dt else '—'}; a faixa: 60% ou mais); o generoso, em {len(traiu_g)} de {nr} (a faixa: nenhum); "
             f"uma estação sem alimento: o afeto 50 → {a}, o rancor 50 → {r} (a mágoa dura: {sn(r > a)}); a prata igual em todos {sn(prata)}; o estado inteiro {sn(inteiro)}", ok)]


def ps7(nr):
    rs = [morador(s) for s in range(1, nr + 1)]
    cada = sum(all(r['est']) for r in rs); mes = max(r['ramos'] for r in rs); tot = sum(r['nramos'] for r in rs)
    return ('PS7 O PERIGO QUE CHEGA: o morador robô (um ano parado na vila, com o peso) vê uma frente a duas estradas em cada estação, e nenhum mês tem mais de um ramo novo perto dele',
            f"{nr} anos: as quatro estações com frente perto em {cada} de {nr} (" + ' · '.join(''.join('x' if e else '.' for e in r['est']) for r in rs) + f"); o mês com mais ramos perto: {mes}; ramos perto no total: {tot}; "
            f"o estado inteiro {sn(all(not r['P'] for r in rs))}", cada == nr and mes <= 1 and all(not r['P'] for r in rs))


def ps8(n, nr):
    import fio, turno
    out = []; ok = True
    rs = [morador(s) for s in range(1, nr + 1)]; vz = [v for r in rs for v in r['vaza']]
    ok = not vz; out.append(f"a MESA do morador, todo mês de {nr} anos: vazou {len(vz)}" + (f" ({vz[0]})" if vz else ''))
    E = mundo_com(721); entra(E); F = fio.de(E, 'eu'); q = E['gente'][fio.inimigo(E, F)]['nome']
    vis = []
    for k in range(TF.CAMADAS):
        txt = '\n'.join(fio.voce(E)) + '\n' + fio.ver(E, 'eu')
        vis.append(q in txt)
        _uma(E, 721 + k)
    antes = not any(vis[:3]); depois = any(vis[3:])
    mesa = turno.mesa(E); v2 = _vazou(E, mesa)
    ok = ok and antes and depois and not v2
    out.append(f"o nome do inimigo no que o personagem vê: antes da terceira camada {'não aparece' if antes else 'APARECE'}; depois dela {'aparece' if depois else 'NÃO APARECE'}; "
               f"a MESA com o fio aberto: vazou {len(v2)}")
    return [('PS8 O OCULTO NÃO VAZA: a MESA e o que o personagem vê não mostram número de afeto, o relógio do fio nem o nome do inimigo antes da camada que o abre', ' · '.join(out), ok)]


def _uma(E, semente):
    import fio
    F = fio.de(E, 'eu'); k0 = F['abertas']
    c = F['camadas'][k0]
    if c['k'] == 'lembra': return cadeia_uma(E, semente)
    # as outras: a cadeia anda e para assim que uma abre
    import itens
    with dado(semente):
        if c['k'] in ('investiga', 'lugar'):
            lo = c['onde'] if c['k'] == 'investiga' else fio.onde_heranca(E, F)[0]
            vai(E, lo if E['lugares'][lo]['tipo'] not in ('masmorra', 'sala') else E['lugares'][lo]['vizinhos'][0])
            for _ in range(10):
                if recusa(fio.investigar, E, 'eu') or fio.de(E, 'eu')['abertas'] > k0: break
        elif c['k'] == 'feito':
            it = itens.item('arma', c['cat'], 'Obra do banco', familia='espada', dono='eu'); it['feito_por'] = 'eu'
            estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='o banco: a obra'); fio.confere(E, 'eu')
        elif c['k'] == 'limpa':
            m = next(k for k, l in sorted(E['lugares'].items()) if isinstance(l, dict) and l.get('tipo') == 'masmorra' and not l.get('limpa'))
            estado.aplica(E, 'mestre', [['lugar', m, 'limpa', 'poe', dict(dia=E['relogio']['dia'], quem=['eu'])]], texto='o banco: a masmorra limpa'); fio.confere(E, 'eu')
        else:
            h = F['heranca']
            if h.get('item'): estado.aplica(E, 'mestre', [['item', h['item'], 'dono', 'poe', 'eu']], texto='o banco: a peça na mão')
            else: estado.aplica(E, 'mestre', [['lugar', h['masmorra'], 'limpa', 'poe', dict(dia=E['relogio']['dia'], quem=['eu'])]], texto='o banco: a masmorra da herança limpa')
            fio.confere(E, 'eu')
    return fio.de(E, 'eu')['abertas'], []


def ps9(n):
    import turno
    out = []; mx = 0; ok = True
    for nome in ('mundo', 'ensaio'):
        src = os.path.join(AQUI, nome)
        if not os.path.exists(os.path.join(src, 'relogio.json')): out.append(f"{nome}/: não há save"); continue
        a = _entrada_copia(src)
        if a.get('sem_regiao'): out.append(f"{nome}/: sem região, a entrada recusa (a MESA não muda)"); continue
        if a['cresce'] is None: out.append(f"{nome}/: a entrada já rodou neste save (Dia {a['ja']}): a MESA de hoje já a tem"); continue
        mx = max(mx, a['cresce']); out.append(f"{nome}/: a MESA ganhou {a['cresce']} bytes")
    E = mundo_com(731); m0 = len(turno.mesa(E).encode('utf-8')); entra(E); c = len(turno.mesa(E).encode('utf-8')) - m0; mx = max(mx, c)
    out.append(f"o mundo gerado (semente 731): {c} bytes")
    import diretor                                          # o diretor escolhe pelo peso e não grava nada: o estado antes e depois da pauta e do SÓ O MESTRE dele
    r0 = retrato(E); pa = diretor.pauta(E); quieto(diretor.so_mestre, E)
    out.append(f"o diretor com o peso: a pauta ({len(pa)} frentes" + (', ' + pa[0][1] if pa else '') + f") não grava nada: {sn(retrato(E) == r0)}")
    return [('PS9 A MESA: a entrada a faz crescer no máximo 0,6 KB (a linha do fio no Você, o gesto, e as linhas do SÓ O MESTRE); o diretor que escolhe pelo peso não grava nada', ' · '.join(out), mx <= 600 and retrato(E) == r0)]


METAS = dict(PS1=lambda n, nr: ps1(max(60, n * 10)), PS2=lambda n, nr: ps2(n), PS3=lambda n, nr: ps3(n), PS4=lambda n, nr: ps4(n), PS5=ps5, PS6=ps6,
             PS7=lambda n, nr: [ps7(nr)], PS8=ps8, PS9=lambda n, nr: ps9(n))


def provas(n=12, robos=5, so=None):
    """o banco: n sementes no PS3 (e os outros), `robos` anos de robô (0: sem o PS7, que o provas_ano.py roda; o PS5, o PS6 e o PS8 com 2)"""
    if isinstance(n, int) and n > 60: n = max(6, min(20, n // 25))      # o provas_mundo passa o N dele (300): aqui vira o número de sementes
    res = []; nr = robos or 2
    for k, f in METAS.items():
        if so and k not in so: continue
        if k == 'PS7' and not robos: continue
        with rascunho():
            t0 = time.time()
            try: res += f(n, nr)
            except SystemExit as e: res.append((k, f'QUEBROU: {e}', False))
    return res


def main():
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    n = int(pos[0]) if pos else 12; nr = int(op.get('robos', 5)); so = op['so'].split(',') if op.get('so') else None
    print(f'BANCO DA ETAPA DO PESO (PS1 a PS9) · {n} sementes · robôs em {nr}\n', flush=True)
    res = provas(n, nr, so)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} metas passam.")
    return all(p for _, _, p in res)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
