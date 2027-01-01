#!/usr/bin/env python3
"""provas_leitura.py — MOTOR 10: AS PROVAS DA LEITURA DA LUTA (leitura.py; a regra: projeto/etapa_310/regra_leitura.md).

LE1 A REGRA DE OURO: a mesma semente dá a mesma luta, golpe por golpe, com e sem a leitura; ler não muda a luta nem o dado, nem quando o ensaio dá erro no meio.
LE2 O SEGREDO FICA GUARDADO: a tela é a mesma, letra por letra, com e sem cada coisa que o inimigo esconde; e o que ele já mostrou entra na conta.
LE3 O QUE ELES VÃO FAZER: o que a linha diz contra o que cada inimigo faz de verdade no turno seguinte (o ato em 95% das vezes; em quem, quando diz o nome, em 75%, e diz em duas de cada cinco).
LE4 TRÊS ESCOLHAS: as 33 builds em luta, parada a parada: nenhuma com menos de três ordens, e pelo menos dois terços com três que pesam diferente.
LE5 A TELA DO CELULAR: nas mesmas paradas, a tela inteira (o registro também) cabe em 2.500 bytes, com três a dez linhas de ordem, e sai em menos de um segundo.
LE6 TODA ORDEM DA TELA VALE: cada ordem escrita entre crases é aceita pela luta como está, a do aliado e a do grupo também; nenhuma aparece duas vezes.
LE7 A CONTA É A DO MOTOR: o que a linha diz que se tira e se leva é o que sai, em média, jogando a luta de verdade daquele ponto, com outros dados.
LE8 A ABERTA: a luta para quando o inimigo perto se abre, no máximo uma vez por rodada, nunca na que já parou, nunca por quem se levanta antes; e cala para quem ninguém comanda.
LE9 A CHANCE DE FUGIR: a que a mesa lê é a que o dado dá, em seis situações.
LE10 FUGIR, O QUE CUSTA: um golpe livre e a vez, uma tentativa por rodada; quem manda leva os seus; o preso, o surpreso e o jurado não correm (ou a mesa pergunta).
LE11 O MORTO NÃO LARGA A PORTA: na masmorra, nenhum passa de 4 casas dela, e quem recua sai; fora dela, e com o vivo, nada muda.
LE12 FUGIR NO MUNDO: pela linha de comando, no save: a carga ou a arma largada fica para trás, o estado fecha inteiro, e nada nasce.
LE13 O QUE OUTRA MÃO PUSER: uma ordem nova no agora.opcoes entra na tela com a conta dela, sem ninguém a conhecer pelo nome; a de forma e a que não pode também aparecem.
LE14 O TEXTO CUMPRE: a ordem que "segue" é a que segue; quem "já agiu" já agiu; sem travessão, chave crua nem lugar vazio; a cola do Mestre cabe em 450 bytes.
LE15 QUEM SEGUE A PRIMEIRA LINHA ganha pelo menos tanto quanto quem só ataca.
LE16 A LEITURA COM AS OUTRAS FRENTES (a conferência do motor junto): o duelo, os aliados, a neblina, o conjurador, a ação que a única dá, a trança na tabela inteira; a técnica que só espera não leva a conta de outra ordem.
LE17 O QUE A TELA CALAVA: `atar` e as ordens do dom e da peça na tela, aceitas; o sangue que derruba antes de o outro agir; a técnica de tiro que espera; o Golpe de Voto no registro; o registro que junta os erros.
Uso: python3 provas_leitura.py [N] [le1 le9 ...]      (N: as lutas das medidas; sem ele, 300)
"""
import collections, contextlib, copy, io, json, os, pickle, random, re, sys, time
import tabelas as T, tabelas_leitura as TL
import agora, bichos, criaturas, estado, leitura, luta, magia
import provas_build as PB

import ganchos as G_; G_.carrega()      # (variedade) as áreas penduradas, como no jogo
quieto, recusa = PB.quieto, PB.recusa
AQUI = os.path.dirname(os.path.abspath(__file__))
def _fim(nome, R, diz=''): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (f'; {diz}' if diz else '') + (': ERRADO: ' + ' · '.join(mau[:6]) if mau else ''), not mau)
def _semeia(s): luta.semente(s); random.seed(s)


# ---------- as cenas ----------
def homem(nome, molde='guarda', **k): return dict(PB.do_antes(molde), nome=nome, id=nome, **k)
def heroi(m='guarda', i=0, **k): return dict(PB.da_build(m, i), **{**dict(nome='Prova', id='eu', controla=True), **k})
def abre(A, B, inicio='perto', quieto=True, **k): return luta.nova(A, B, inicio, quieto=quieto, **k)
CONTRA = {
    'um guarda': lambda: [homem('guarda 1')], 'dois homens': lambda: [homem('homem 1', 'caça'), homem('homem 2')], 'dois goblins': lambda: criaturas.bando('goblin', n=2),
    'um lobo': lambda: bichos.bando('lobo', n=1), 'dois esqueletos': lambda: criaturas.bando('esqueleto', n=2),
}
GRUPOS = {
    'um contra um': lambda: ([heroi()], [homem('Rui')]), 'contra três, com chefe': lambda: ([heroi(), homem('Ana')], [homem('o chefe', 'nobre', lider=True), homem('ladrão 1', 'rua'), homem('ladrão 2', 'caça')]),
    'contra três lobos': lambda: ([heroi('caça', 0), homem('Ana')], bichos.bando('lobo', n=3)), 'contra quatro goblins': lambda: ([heroi('torre', 0), homem('Ana'), homem('Bia', 'forja')], criaturas.bando('goblin', n=4)),
    'contra o xamã': lambda: ([heroi('guarda', 2)] + [homem(n) for n in ('Ana', 'Bia', 'Caio')], criaturas.chefe('xamã goblin')), 'contra esqueletos': lambda: ([heroi('forja', 0), homem('Ana')], criaturas.bando('esqueleto', n=3)),
}
_nu = lambda f: {k: v for k, v in f.items() if k != 'abertura'}      # a marca da ABERTA é da leitura: some com ela desligada


# ---------- LE1 a regra de ouro ----------
def _corrida(faz, s, liga):
    """a luta inteira, do começo ao fim, com a tela pedida a cada parada: (o registro, os lutadores no fim, o dado da luta, o do python)"""
    leitura.LIGADA = liga
    try:
        _semeia(s); A, B = faz(); S = abre(A, B, 'perto' if s % 2 else 'longe', quieto=False); reg = []; k = 0; luta.corre(S, interativo=True)
        while not S['fim'] and k < 200: k += 1; luta.situacao(S); reg += S['log']; S['log'] = []; luta.corre(S, interativo=True)
        return '\n'.join(reg + S['log']), json.dumps([_nu(f) for f in S['L']], default=str, sort_keys=True), luta.D.r.getstate(), random.getstate(), S['fim'], S['r']
    finally: leitura.LIGADA = True


def le1(n):
    R = {}; q = max(1, n // 60); lutas = 0; paradas = 0
    for nome, faz in GRUPOS.items():
        for s in range(q):
            a, b = _corrida(faz, 100 + s, True), _corrida(faz, 100 + s, False); lutas += 1
            for i, diz in enumerate(('o registro', 'os lutadores', 'o dado da luta', 'o outro dado', 'o fim', 'a conta das rodadas')): R[f'{nome} ({s}): {diz}'] = a[i] == b[i]
    for j, (m, i, b) in enumerate(PB.TODAS[::3]):          # ler não muda a luta nem o dado
        _semeia(j); S = abre([heroi(m, i)], CONTRA[list(CONTRA)[j % len(CONTRA)]](), quieto=False); luta.corre(S, interativo=True); antes = json.dumps(S, default=str, sort_keys=True); d, st, r = luta.D, luta.D.r.getstate(), random.getstate(); dec = luta._decide
        leitura._monta(S); leitura.inteira(S); paradas += 1
        R[f"{b['nome']}: ler não mexeu em nada"] = json.dumps(S, default=str, sort_keys=True) == antes and luta.D is d and luta.D.r.getstate() == st and random.getstate() == r and luta._decide is dec
    # o ensaio que dá erro no meio: o dado volta, a tabela seca aparece, e a luta segue
    _semeia(5); S = abre([heroi()], [homem('Rui')]); luta.corre(S, interativo=True); d, st, dec, era = luta.D, luta.D.r.getstate(), luta._decide, luta._turno
    def quebra(S_, f): luta.D.d(20); raise RuntimeError('o ensaio quebrou')
    luta._turno = quebra
    try: q = luta.situacao(S)
    finally: luta._turno = era
    R['o ensaio que quebra devolve o dado'] = luta.D is d and luta.D.r.getstate() == st and luta._decide is dec and 'ORDENS DE AGORA' in q
    era = leitura._monta; leitura._monta = lambda *a: 1 / 0
    try: q = luta.situacao(S)
    finally: leitura._monta = era
    R['a leitura que quebra não para a luta: sai a tabela seca'] = 'ORDENS DE AGORA' in q and luta.D is d and luta.D.r.getstate() == st
    return _fim('LE1 A REGRA DE OURO: a mesma luta, golpe por golpe, com e sem a leitura; ler não muda a luta nem o dado, nem quando dá erro', R, f'{lutas} lutas inteiras iguais no registro, nos lutadores e no dado; {paradas} paradas lidas sem mexer em nada')


# ---------- LE2 o segredo ----------
def _tela(faz, s=3):
    """(a luta na primeira parada, as linhas do quadro que não são da leitura, as que são)"""
    _semeia(s); A, B = faz(); S = abre(A, B, 'perto'); luta.corre(S, interativo=True); q = luta.situacao(S).split('\n'); k = next(i for i, l in enumerate(q) if l.startswith('PAROU PORQUE'))
    return S, q[:k], leitura._monta(S)


def le2(n):
    R = {}; vistas = 0; iguais = 0; foras = []
    com = lambda mais, m='guarda', i=0: (lambda: ([heroi('forja', 0)], [{**homem('Rui'), **{k: copy.deepcopy(v) for k, v in mais.items()}}]))
    seco = lambda: ([heroi('forja', 0)], [homem('Rui')]); base = _tela(seco)
    def escondido(que, faz, sem=None):
        """a tela com a coisa escondida é a tela sem ela (se o QUADRO já mostra diferença, o fôlego maior de uma técnica, a coisa não estava escondida)"""
        nonlocal vistas, iguais
        S, quadro, t = _tela(faz); _, quadro2, t2 = _tela(sem) if sem else base
        if quadro != quadro2: foras.append(que); return S
        vistas += 1; iguais += t == t2; R[f'{que}: a tela é a mesma com e sem'] = t == t2; return S
    for m, i, b in PB.TODAS[::3]:                           # as técnicas, as Artes, a única e a classe de cada build, num homem igual a um que não tem nada disso
        x = PB.da_build(m, i); tem = {k: x[k] for k in ('habilidades', 'unicas_traz', 'classe') if x.get(k)}; S = escondido(f"as técnicas, a única e a classe de {b['nome']}", com(tem)); f, g = luta.por_nome(S, 'Rui'), luta.por_nome(leitura.esquece(S), 'Rui')
        R[f"{b['nome']}: ele as tem, e a cópia esqueceu"] = bool(f.get('hab')) and not any(g.get(k) for k in ('hab', 'unicas', 'classe'))
    R['a maior parte se pôde comparar'] = vistas >= len(foras)
    escondido('a poção na bolsa', com(dict(carga={'cura:0': 2, 'fúria:0': 1})))
    escondido('o dom raro que nem ele sabe', com(dict(dons=dict(raro='folego_mula', raro_n=40, visto=False))))
    escondido('o feitiço que ele ainda não lançou', com(dict(feiticos=['seta', 'raízes'], mana=20, mana_max=20)), com(dict(feiticos=['lança-de-fogo', 'escudo'], mana=20, mana_max=20)))
    def chefe(sem):
        def f():
            B = criaturas.chefe('xamã goblin')
            for e in B:
                if sem and e.get('fases'): e['fases'] = []
            return [heroi('forja', 0), homem('Ana')], B
        return f
    escondido('a mudança do chefe (a que ele faz com menos vida)', chefe(False), chefe(True))
    sopro = dict(sopro=dict(nome='sopro', dados='4d8', folego=3, tipo='fogo', dist=3, larg=1))
    R['o sopro que ninguém viu sai da cópia'] = not luta.por_nome(leitura.esquece(dict(base[0], L=[dict(f, **(sopro if f['nome'] == 'Rui' else {})) for f in base[0]['L']])), 'Rui').get('sopro')
    # o que ele JÁ MOSTROU entra na conta
    m, i, b = next((m, i, b) for m, i, b in PB.TODAS if 'tranco' in PB.da_build(m, i)['habilidades']); S, _, _ = _tela(com(dict(habilidades=PB.da_build(m, i)['habilidades']))); f = luta.por_nome(S, 'Rui'); f['hab_usos'] = {'tranco': 1}
    R['a técnica que ele já usou fica na cópia'] = set(luta.por_nome(leitura.esquece(S), 'Rui')['hab']) == {'tranco'}
    S, _, _ = _tela(com(dict(feiticos=['seta', 'raízes'], mana=20, mana_max=20))); R['a Mana à vista, a linha diz que há feitiço, e não diz qual'] = 'guarda um feitiço que você ainda não viu' in leitura.le(S) and 'raízes' not in '\n'.join(leitura._monta(S)).lower()
    for _ in range(12):
        if (S.get('mostrou') or {}).get('Rui') or S['fim']: break
        luta.corre(S, interativo=True)
    viu = (S.get('mostrou') or {}).get('Rui') or []; R['o feitiço lançado fica marcado, e só ele fica na cópia'] = bool(viu) and (S['fim'] is not None or luta.por_nome(leitura.esquece(S), 'Rui')['feiticos'] == [k for k in ('seta', 'raízes') if k in viu])
    return _fim('LE2 O SEGREDO FICA GUARDADO: a mesma tela, letra por letra, com e sem o que o inimigo esconde; o que ele mostrou entra na conta', R, f'{iguais} de {vistas} coisas escondidas não mudaram uma letra' + (f'; {len(foras)} o próprio quadro já mostrava' if foras else ''))


# ---------- LE3 o que eles vão fazer ----------
_ATO = {**dict.fromkeys(('bate', 'vem_bate', 'levanta_bate'), 'golpe'), **dict.fromkeys(('atira', 'recua_atira', 'vem_atira'), 'tiro'), **dict.fromkeys(('lanca', 'lanca_so', 'comeca'), 'lança'), **dict.fromkeys(('solta', 'solta_so'), 'solta'), **dict.fromkeys(('faz', 'faz_so'), 'faz')}


def le3(n):
    tot = ato = quem = ditos = 0; por = {}; R = {}; q = max(4, n // 12); era = luta._decide
    for nome, faz in GRUPOS.items():
        t0 = a0 = q0 = d0 = 0
        for s in range(q):
            _semeia(300 + s); A, B = faz(); S = abre(A, B, 'perto' if s % 3 else 'longe'); k = 0
            while luta.corre(S, interativo=True) == 'parada' and k < 12:
                k += 1; le = [e['nome'] for e in luta.de_pe(S, 'B') if not (e.get('feiticos') and not (S.get('mostrou') or {}).get(e['nome']))]      # (de quem guarda feitiço a linha só diz que guarda)
                with leitura.guardado(): prev = {nm: leitura._mais_votado(v) for nm, v in leitura._preve(leitura.esquece(S), le).items()}
                prev = {nm: v for nm, v in prev.items() if v}; S['paradas'] = []; acs = []
                def olha(S_, f, pagou): ac = era(S_, f, pagou); acs.append((f['nome'], ac)); return ac
                luta._decide = olha
                try:
                    while prev and not S['fim'] and not S['paradas']:
                        antes = {e['nome']: (e['turnos_n'], e.get('canaliza')) for e in S['L']}; acs.clear(); luta.passo(S)
                        for e in S['L']:
                            if e['nome'] in prev and e['turnos_n'] > antes[e['nome']][0]:
                                x = leitura._pesa_mais(S, e, [a for nm, a in acs if nm == e['nome']], antes[e['nome']][1]); p = prev.pop(e['nome']); t0 += 1; mesmo = x[0] in ('vem', 'vem_bate') if p[0] == 'vem_se' else _ATO.get(p[0], p[0]) == _ATO.get(x[0], x[0]); a0 += mesmo
                                if p[1] and p[1] != 'um de vocês': d0 += 1; q0 += mesmo and p[1] == x[1]
                finally: luta._decide = era
        por[nome] = (t0, a0, d0, q0); tot += t0; ato += a0; ditos += d0; quem += q0
    R['o ato, em 95% das vezes'] = ato >= 0.95 * tot; R['e em quem, quando diz o nome, em 75%'] = quem >= 0.75 * ditos; R['diz o nome em duas de cada cinco vezes'] = ditos >= 0.4 * tot; R['a conta tem com que contar'] = tot >= 60
    diz = f"{tot} turnos de inimigo: o ato certo em {100 * ato / max(1, tot):.0f}%; disse em quem em {ditos}, certo em {100 * quem / max(1, ditos):.0f}% (" + ' · '.join(f'{k}: {100 * a / max(1, t):.0f}% e {100 * c / max(1, d):.0f}%' for k, (t, a, d, c) in por.items()) + ')'
    return _fim('LE3 O QUE ELES VÃO FAZER: a linha contra o que cada um fez de verdade', R, diz)


# ---------- LE4, LE5, LE6, LE14, LE15: a mesma caminhada, parada a parada ----------
_AND = {}
def anda(n):
    """as 33 builds em luta contra os cinco adversários, com o robô que manda a primeira linha de luta da tela; em cada parada guarda o que as provas conferem. A mesma caminhada serve a cinco provas"""
    if n in _AND: return _AND[n]
    leitura.ERROS.clear()
    D = dict(lutas=0, paradas=0, ordens=[], pesam=[], sem=[], bytes=[], linhas=[], tempo=[], recusas=[], dobradas=[], texto=[], vit=0, poucas=[], segue=0, agiu=0, aceitas=0); nomes = list(CONTRA)
    for j in range(max(len(PB.TODAS), n // 2)):
        m, i, b = PB.TODAS[j % len(PB.TODAS)]; s = 4000 + j; _semeia(s); S = abre([heroi(m, i)], CONTRA[nomes[(j + j // len(PB.TODAS)) % len(nomes)]](), 'perto' if j % 3 else 'longe', quieto=False, var=True); k = 0; D['lutas'] += 1
        while luta.corre(S, interativo=True) == 'parada' and k < 60:
            k += 1; f = luta.por_nome(S, 'Prova')
            if f['estado'] != 'pe': S['log'] = []; continue
            # (variedade) `enxuga` entrou aqui porque a tela de verdade passa por ele: o `ato.luta_roda` junta os erros seguidos antes de imprimir, e a prova media uma tela que o jogador não vê
            S['log'] = leitura.enxuga(S['log'], S); t = time.process_time(); q = luta.situacao(S); D['tempo'].append(time.process_time() - t); tela = '\n'.join(S['log']) + '\n\n' + q; S['log'] = []; meu = q[q.index('PAROU PORQUE'):].split('\n')[1:]
            _semeia(s * 100 + k)                            # (o dado da luta continua o mesmo do robô que só ataca? não importa: aqui cada um segue o seu caminho)
            X = leitura.esquece(S); ops = leitura.conta(S, f, leitura.opcoes(S, f), X); a, o = leitura.arruma(S, f, ops); vivas = a + o; onde = f"{b['nome']} ({j}, parada {k})"
            D['paradas'] += 1; D['ordens'].append(len(vivas)); D['pesam'].append(leitura.distintas(vivas)); D['sem'].append(leitura.distintas([x for x in vivas if not x.get('sem_conta')])); D['bytes'].append(len(tela.encode()) + TL.RODAPE); ls = [l for l in meu if l.startswith('  `')]; D['linhas'].append(len(ls))
            if len(vivas) < 3: D['poucas'].append(f'{onde}: {len(vivas)}')
            escritas = [x for l in meu if l.startswith(('  `', '  também', '  os outros')) for x in re.findall(r'`([^`]+)`', l if not l.startswith('  `') else l.split('`', 2)[0] + '`' + l.split('`', 2)[1] + '`')]
            if len(set(escritas)) != len(escritas): D['dobradas'].append(f'{onde}: {[x for x in escritas if escritas.count(x) > 1][:2]}')
            for x in escritas:
                if re.search(r'[A-ZÀ-Ý]{3,}', x): continue      # (a forma com um lugar para preencher)
                Y = pickle.loads(pickle.dumps(S)); r = recusa(luta.leva, Y, [x if ':' in x else f'Prova: {x}']); D['aceitas'] += r is None
                if r: D['recusas'].append(f'{onde}: `{x}`: {r[:80]}')
            for l in meu:
                if '—' in l or 'None' in l or '{' in l or re.search(r'\b[a-zà-ú]+_[a-zà-ú]+', l) or ', ,' in l or '  ' in l.strip() or ' : ' in l: D['texto'].append(f'{onde}: {l[:110]}')
            cab = next(l for l in meu if l.startswith('ORDENS DE AGORA')); era = S['ordens'].get('Prova'); seg = re.search(r'segue `([^`]+)`', cab)
            if seg:                                         # a ordem que "segue" é a que segue: escrita de novo, dá a mesma ordem
                # (variedade) a medida antiga reescrevia a ordem com o fôlego que houvesse e acusava de mentira o "segue" de quem está sem fôlego: a ordem continua (vale quando ele respirar), só não se dá de novo agora. O caso antigo fica: sem fôlego cheio, a única recusa que se aceita é a de fôlego; com ele cheio confere-se que é a mesma ordem
                r0 = recusa(luta.ordem, pickle.loads(pickle.dumps(S)), f'Prova: {seg.group(1)}')
                cabe_ = not (' (agora não cabe)' in cab and era.get('acao') in ('fazer', 'var'))      # (variedade) a técnica que pede o inimigo aberto: só se aceita a recusa se a linha o diz
                if r0 and ' de fôlego (' not in r0 and cabe_: D['texto'].append(f'{onde}: diz que segue `{seg.group(1)}`, e a luta recusa: {r0}')
                Y = pickle.loads(pickle.dumps(S)); x = luta.por_nome(Y, 'Prova'); x['fol'] = x['folmax']; r = recusa(luta.ordem, Y, f'Prova: {seg.group(1)}'); z = Y['ordens'].get('Prova') or {}; D['segue'] += 1
                if (r and cabe_) or not r and (z.get('acao'), z.get('alvo')) != (era.get('acao'), None if leitura._alvo_caiu(S, f) else era.get('alvo')): D['texto'].append(f'{onde}: diz que segue `{seg.group(1)}`, e a de antes é {era}')      # (variedade) alvo caído: a mesma ordem, reescrita, sai sem nome
            elif era and era.get('acao') != 'unica' and not (leitura._alvo_caiu(S, f) and era.get('acao') in ('lancar', 'fazer') and not era.get('antes') and 'segura e pergunta' in cab): D['texto'].append(f'{onde}: há ordem de antes e o cabeçalho não diz qual')      # (variedade) o feitiço cujo alvo caiu acabou com ele: 'segura e pergunta' é a verdade
            ja = any('já agiu nesta rodada' in l for l in meu); D['agiu'] += ja
            if ja != (bool(S['fila']) and 'Prova' not in S['fila'] and S['r'] >= 1): D['texto'].append(f'{onde}: "já agiu nesta rodada" fora de hora')
            manda = (o or vivas or [dict(ordem='atacar')])[0]['ordem']; luta.leva(S, [manda if ':' in manda else f'Prova: {manda}'])
        D['vit'] += S['fim'] == 'A'
    D['erros'] = list(leitura.ERROS); _AND[n] = D; return D


def le4(n):
    D = anda(n); p = D['paradas']; tres = lambda xs: 100 * sum(x >= 3 for x in xs) / p
    R = {'nenhuma parada com menos de três ordens' + (f" ({D['poucas'][:3]})" if D['poucas'] else ''): not D['poucas'], 'dois terços das paradas com três que pesam diferente': tres(D['pesam']) >= 200 / 3}
    return _fim('LE4 TRÊS ESCOLHAS: as 33 builds, parada a parada', R, f"{D['lutas']} lutas, {p} paradas; {sum(D['ordens']) / p:.1f} ordens em cada (a menor, {min(D['ordens'])}); com três ou mais que pesam diferente: {tres(D['pesam']):.0f}% (só as que ferem ou guardam, sem contar fugir e render-se: {tres(D['sem']):.0f}%); com uma só: {100 * sum(x <= 1 for x in D['pesam']) / p:.0f}%")


def _passos(A, B):
    """quantos turnos de luta a tela desta parada ensaia (o relógio muda com a máquina; isto, não)"""
    _semeia(5); S = abre(A, B, 'perto'); luta.corre(S, interativo=True); era = luta.passo; n = [0]
    def conta(X): n[0] += 1; return era(X)
    luta.passo = conta
    try: leitura._monta(S)
    finally: luta.passo = era
    return n[0]


def _sem_areas():
    ts = []
    for j in range(0, len(PB.TODAS), 3):
        m, i, b = PB.TODAS[j]; _semeia(4000 + j); S = abre([heroi(m, i)], CONTRA[list(CONTRA)[j % len(CONTRA)]](), 'perto', quieto=False); luta.corre(S, interativo=True); t = time.process_time(); luta.situacao(S); ts.append(time.process_time() - t)
    return sum(ts) / len(ts)


def _com_save(N=12):      # (variedade)
    """as telas da porta de verdade (ato.luta_nova e luta_roda) numa CÓPIA do save: a ficha do personagem como é, as coisas de cenário e o robô da primeira linha; em uma de cada duas lutas o inimigo traz um plano já visto. Devolve (os bytes de cada parada, (por extenso, em curto) do plano em cada luta, os
    erros, e quantas telas passaram do teto quando ainda cabiam com as ordens no mínimo)"""
    import copy, shutil, tempfile, ato, estado, etapa_variedade, indole
    velho = os.environ.get('MOTOR10_MUNDO'); tmp = tempfile.mkdtemp(prefix='prova_leitura_save_'); tam = []; planos = []; erros = []; mal = []; era = leitura._cabe
    def cabe(S, blocos, ler, gasto):
        t = era(S, blocos, ler, gasto); n, menos, avisa = TL.TEXTO[-1]; minimo = leitura._desenha(S, blocos, ler, n, menos, avisa, 10**6)
        if gasto + len('\n'.join(t).encode()) > TL.TELA and gasto + len('\n'.join(minimo).encode()) <= TL.TELA: mal.append(gasto)
        return t
    leitura._cabe = cabe
    try:
        pasta = os.path.join(tmp, 'mundo'); shutil.copytree(os.path.join(AQUI, 'mundo'), pasta, ignore=shutil.ignore_patterns('saidas', 'lutas')); os.makedirs(os.path.join(pasta, 'lutas')); os.environ['MOTOR10_MUNDO'] = pasta
        E0 = estado.carrega()
        if not E0['mundo']['oculto'].get(etapa_variedade.MARCO): etapa_variedade.entra(E0, frentes=('cena', 'indole'))
        E0['turno']['lutas'] = []; E0['mundo']['oculto'].update({'cena/lutas': 40, 'cena/degrau': 5}); estado.grava(E0); eu = estado.eu(E0); shutil.copytree(pasta, pasta + '.0')
        v = dict(arma=['lança', 'Comum'], armadura=['couro', 'Comum'])
        coisas = (None, ['fogueira', 'porta', 'sino'], ['lustre', 'mesa', 'braseiro'], ['ponte', 'agua', 'altar'])
        for j in range(N):
            shutil.rmtree(pasta); shutil.copytree(pasta + '.0', pasta); E = estado.carrega(); semente = 7000 + j; _semeia(semente); a, b = ((1, 2), (2, 3), (3, 4), (1, 1))[j % 4]
            C = dict(inicio='perto' if j % 3 else 'longe', luz=True, A=[dict(id=eu)] + [dict(nome=f'Amigo {i}', nivel=8, veste=v) for i in range(a - 1)], B=[dict(nome=f'Salteador {i + 1}', nivel=8, veste=v) for i in range(b)])
            if coisas[j % len(coisas)]: C['cena'] = coisas[j % len(coisas)]
            c, arq = (os.path.join(pasta, x) for x in ('c.json', 'l.json')); json.dump(C, open(c, 'w'))
            try:
                out = ato.luta_nova(E, c, arq); k = 0; ps = [0, 0]
                if j % 2 == 0 and b > 1: S = json.load(open(arq, encoding='utf-8')); indole._poe_plano(S, 'levar', 'B'); S['plano_viu'] = 'levar'; luta.salva(S, arq)
                while 'FIM' not in out and k < 12:
                    k += 1; tam.append(len(out.encode()) + TL.RODAPE); ps[0] += 'plano deles, ' in out; ps[1] += 'plano deles: ' in out
                    S = json.load(open(arq, encoding='utf-8'))
                    if S['fim']: break
                    l = next((x for x in out.split('\n') if x.startswith('  `')), None); o = l.split('`')[1] if l else 'atacar'
                    out = ato.luta_roda(E, arq, [o if ':' in o else f"{next(f['nome'] for f in S['L'] if f.get('id') == eu)}: {o}"])
                planos.append(ps)
            except (SystemExit, Exception) as e: erros.append(f'luta {j}: {type(e).__name__}: {str(e)[:120]}')
    finally:
        leitura._cabe = era
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(tmp, ignore_errors=True)
    return tam, planos, erros, len(mal)


def le5(n):
    D = anda(n); # (variedade) a caminhada anda com o marco (var=True), que é como se joga; sem ele a tela é a de antes, com a falha velha escrita: em 300 lutas a maior parada tem 2718 bytes
    b, t = sorted(D['bytes']), sorted(D['tempo']); p = len(b)
    ps = {g: _passos([heroi('torre', 0)] + [homem(f'Um{i}', controla=i < c) for i in range(a)], criaturas.bando('goblin', n=e)) for g, a, c, e in ((2, 0, 0, 1), (4, 0, 0, 3), (8, 2, 0, 5), (10, 3, 2, 6), (16, 5, 0, 10))}
    R = {f'a parada ensaia o mesmo tanto na luta de dois e na de dezesseis ({ps})': max(ps.values()) <= 1.5 * TL.TURNOS, f'cabe em {TL.TELA} bytes': b[-1] <= TL.TELA, f"nenhuma tela seca por erro ({D['erros'][:2]})": not D['erros'], 'de três a dez linhas de ordem': min(D['linhas']) >= 3 and max(D['linhas']) <= 10, 'menos de um segundo, em média, a tela sem o marco': _sem_areas() < 1.0, f'menos de um segundo, em média, a tela com o marco e todas as áreas ({sum(t) / p:.2f} s)': sum(t) / p < 1.0}      # (variedade) o teto vale nas duas
    tam, planos, erros, mal = _com_save()
    R[f'com o save e as coisas de cenário: nenhuma luta quebra ({erros[:2]})'] = not erros and len(tam) > 20
    R[f'com o save e as coisas de cenário, a tela só passa de {TL.TELA} bytes quando o registro e o quadro já não deixam lugar para as ordens no mínimo ({mal} fora disso)'] = not mal      # (variedade)
    R[f'o plano por extenso uma vez por luta, no máximo, e depois só o nome ({planos})'] = max((a for a, _ in planos), default=0) <= 1 and any(a for a, _ in planos) and any(c for _, c in planos)      # (variedade)
    # com o registro cada vez maior: a tela encolhe até caber, a saída nunca some, e nenhuma ordem se perde calada
    _semeia(6); S = abre([heroi(), homem('Ana')], CONTRA['dois goblins'](), 'colado'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); X = leitura.esquece(S); ler = leitura.le(S, X); b_ = [leitura._bloco(S, f, X, 1)]; todas = {o['ordem'] for o in b_[0]['ops']}; cortou = 0; mau = []
    for gasto in range(0, 2600, 10):
        t_ = leitura._cabe(S, b_, ler, gasto); tela = '\n'.join(t_); ls = [l for l in t_ if l.startswith(('  `', '  também'))]; mais = re.search(r'e mais (\d+)$', ls[-1]); fora = int(mais.group(1)) if mais else 0; cortou += bool(fora); escritas = {re.findall(r'`([^`]+)`', l)[0] for l in ls if l.startswith('  `')} | {x for l in ls if l.startswith('  também') for x in re.findall(r'`([^`]+)`', l)}
        if len(todas - escritas) != fora or not {'recuar', 'fugir'} <= escritas or sum(l.startswith('  `') for l in ls) < 3 or fora and gasto + len(tela.encode()) > TL.TELA: mau.append(gasto)
    R[f'com o registro crescendo, encolhe sem perder ordem calada (e a linha "também" se corta em {cortou} de 260 tamanhos)' + (f' (mal em {mau[:4]})' if mau else '')] = not mau and cortou > 0
    return _fim('LE5 A TELA DO CELULAR: o registro, o quadro e as ordens', R, f"a parada tem {sum(b) // p} bytes em média, e a maior {b[-1]}; de {min(D['linhas'])} a {max(D['linhas'])} linhas de ordem; {sum(t) / p:.2f} s de processador em média com todas as áreas, 90% em até {t[int(p * 0.9)]:.2f} s; com o save e o cenário, {sum(x > TL.TELA for x in tam)} de {len(tam)} telas passam de {TL.TELA} pelo registro e o quadro (a maior {max(tam, default=0)})")


def le6(n):
    D = anda(n); R = {'toda ordem escrita é aceita' + (f" ({D['recusas'][:3]})" if D['recusas'] else ''): not D['recusas'], 'nenhuma ordem escrita duas vezes' + (f" ({D['dobradas'][:2]})" if D['dobradas'] else ''): not D['dobradas']}
    # com aliados: a que se manda ao aliado, a de cobrir, a do grupo; dois comandados, cinco linhas cada um
    _semeia(8); S = abre([heroi(), homem('Ana', controla=True), homem('Bia')], CONTRA['dois goblins'](), 'colado', quieto=False); luta.corre(S, interativo=True); f, a = luta.por_nome(S, 'Prova'), luta.por_nome(S, 'Ana'); f['pv'] = int(f['pvmax'] * 0.3); a['pv'] = int(a['pvmax'] * 0.6)
    for x in S['L']: x['x'] = 0 if x['lado'] == 'A' else 1
    t = leitura._monta(S); d = '\n'.join(t); od = [x for l in t if l.startswith(('  `', '  também', '  os outros')) for x in re.findall(r'`([^`]+)`', l)]
    donos = []; quem = None
    for l in t:
        if l.startswith('ORDENS DE AGORA'): quem = l.split(', ')[1].split(' (')[0]
        elif l.startswith(('  `', '  também')): donos += [(quem, x) for x in re.findall(r'`([^`]+)`', l)]
        elif l.startswith('  os outros'): donos += [(None, x) for x in re.findall(r'`([^`]+)`', l)]
    mau = [(q, x, r) for q, x in donos for r in [recusa(luta.leva, pickle.loads(pickle.dumps(S)), [x if ':' in x else f'{q}: {x}'])] if r]
    R['dois comandados: um bloco para cada um'] = d.count('ORDENS DE AGORA') == 2; R['no aperto, o aliado que cobre: `Ana: guardar Prova` ou `Bia: guardar Prova`'] = bool(re.search(r'`(Ana|Bia): guardar Prova`', d)); R['cobrir a ferida: `guardar Ana`'] = '`guardar Ana`' in d; R['o grupo de quem ninguém comanda'] = '`grupo: recuar`' in d
    R['todas aceitas' + (f' ({mau[:2]})' if mau else '')] = not mau and len(donos) >= 10
    return _fim('LE6 TODA ORDEM DA TELA VALE: aceita como está escrita', R, f"{D['aceitas']} ordens dadas como a tela as escreve, em {D['paradas']} paradas; e {len(donos)} numa luta de grupo, com dois comandados")


# ---------- LE7 a conta é a do motor ----------
def _joga(b, ordem, s, com=None):
    """a luta de verdade daquele ponto, com esta ordem, até ser de novo a vez dele (o feitiço longo sai no começo dela: entra): (o que ele tirou, o que perdeu, o que a ordem lhe devolveu no turno dele, se caiu, se morreu)"""
    Y = pickle.loads(b); _semeia(s); luta.leva(Y, [f'Prova: {x}' for x in (ordem, com) if x]); g = luta.por_nome(Y, 'Prova'); pe = [e for e in Y['L'] if e['lado'] == 'B']; vida = lambda: sum(max(0, e['pv']) for e in pe); v0, pv, t0 = vida(), g['pv'], g['turnos_n']; voltas = 2 if luta.habilidade.tem(g, 'olho_luta') and Y.get('hab') else 1; cura = 0
    for _ in range(200):
        if Y['fim'] or g['estado'] != 'pe' or Y['fila'] and g['turnos_n'] >= t0 + voltas and Y['fila'][0] == 'Prova': break
        if not Y['fila']: luta._abre_rodada(Y); continue
        meu = Y['fila'][0] == 'Prova' and g['turnos_n'] == t0; c = g.get('curado', 0); luta.passo(Y); cura += (g.get('curado', 0) - c) if meu else 0
    fim = [(vida(), max(0, g['pv']))]; caiu = Y['duelo'].get('perdeu') == 'Prova' if Y.get('duelo') else g['estado'] in ('caido', 'morto')      # (num duelo, perdê-lo)
    if Y['fim']: luta._fecha_luta(Y)                        # (como o luta.corre, no fim: quem caiu rola a vida)
    morreu = g['estado'] == 'morto'
    if g.get('canaliza') and g['estado'] == 'pe' and not Y['fim']:
        era = luta.magia.comeco; viu = []
        def olha(S_, f_): era(S_, f_); viu.append((vida(), max(0, g['pv'])))
        luta.magia.comeco = olha
        try: luta.passo(Y)
        finally: luta.magia.comeco = era
        fim = viu
    return max(0, v0 - fim[0][0]), pv - fim[0][1], cura, caiu, morreu


def le7(n):
    R = {}; pior = erra = 0; q = max(150, n); linhas = mortes = 0
    def confere(rotulo, o, b):
        """cada número desta linha contra as lutas jogadas"""
        nonlocal pior, erra, linhas, mortes
        xs = [_joga(b, o['ordem'], 910_000 + s, o.get('com')) for s in range(q)]; nc = o['conta']['n']
        for j, k in enumerate(('tira', 'leva', 'cura', 'cai', 'morre')):
            v = [x[j] for x in xs]; me = sum(v) / q; dp = (sum((x - me) ** 2 for x in v) / q) ** 0.5; vez = k in ('cai', 'morre'); erro = 3.3 * dp * (1 / q + 1 / nc) ** 0.5 + (0.03 if vez else 1); dif = abs(me - o['conta'][k] / nc); linhas += me > 0 or k in ('tira', 'leva'); pior = pior if vez else max(pior, dif); erra = max(erra, dif) if vez else erra; mortes += k == 'morre' and me > 0
            if dif > erro: R[f"{rotulo}, `{o['ordem']}`: diz que {k} {o['conta'][k] / nc:.2f}, e sai {me:.2f}"] = False
    for j, (m, i, c) in enumerate((('guarda', 0, 'um guarda'), ('caça', 0, 'dois homens'), ('torre', 0, 'dois goblins'), ('rua', 0, 'um guarda'), ('templo', 1, 'dois esqueletos'), ('forja', 0, 'um guarda'), ('caça', 0, 'no fim da vida'))):
        _semeia(70 + j); S = abre([heroi(m, i)], CONTRA['dois homens' if c == 'no fim da vida' else c](), 'perto'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova')
        if c == 'no fim da vida': f['pv'] = int(f['pvmax'] * 0.4)
        ops = [o for o in leitura.conta(S, f, leitura.opcoes(S, f), todas=True) if o.get('conta')][:4]; b = pickle.dumps(S)
        for o in ops: confere(f'{m} {i} contra {c}', o, b)
    # o feitiço longo gasta a vez e sai no começo da outra: o dano dele é desta ordem, e a linha diz quando
    _semeia(5); S = abre([heroi('torre', 0, feiticos=['seta', 'raio'], mana=30, mana_max=30)], [homem('Rui')], 'longe'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); o = next(o for o in leitura.conta(S, f, leitura.opcoes(S, f), todas=True) if o['ordem'].startswith('lancar raio'))
    x = leitura.diz_conta(o); confere('o feitiço longo', o, pickle.dumps(S)); R[f'o feitiço longo tira na vez que vem, e a linha o diz ("{x}")'] = bool(re.match(r'tira uns \d+ \(sai na próxima vez\), leva ', x))
    # a poção: o que devolve vem dito, o que ele leva é o que os golpes tiram, e no aperto ela sobe para o meio das saídas
    _semeia(5); S = abre([heroi(carga={'cura:0': 2})], [homem('Rui')], 'colado'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); f['pv'] = int(f['pvmax'] * 0.35); ops = leitura.conta(S, f, leitura.opcoes(S, f), todas=True); o = next(o for o in ops if o['ordem'].startswith('beber cura'))
    x = leitura.diz_conta(o); confere('a poção', o, pickle.dumps(S)); R[f'a poção diz o que devolve ("{x}")'] = bool(re.match(r'devolve uns \d+, (tira uns \d+, )?leva ', x)); R['no aperto, a poção vem com as saídas'] = any(y is o for y in leitura.arruma(S, f, ops)[0])
    # a única que não gasta ação, de quem lança e está sem ordem: a conta é a das duas ordens da linha
    bx = next(x for x in PB.TODAS if x[2]['nome'] == 'Sangue Pago'); _semeia(3); S2 = abre([heroi(*bx[:2])], [homem('Rui'), homem('Davi')], 'perto', quieto=False, surpresa='B'); luta.corre(S2, interativo=True); g = luta.por_nome(S2, 'Prova'); o = next((o for o in leitura.conta(S2, g, leitura.opcoes(S2, g), todas=True) if o['ordem'] == 'fazer hora' and o.get('com') and o.get('conta')), None); R['a única com o feitiço tem a conta dos dois'] = bool(o)
    if o: confere('a única com o feitiço', o, pickle.dumps(S2))
    f['pv'] = int(f['pvmax'] * 0.9); ops = leitura.conta(S, f, leitura.opcoes(S, f), todas=True); R['fora do aperto, não há saída que passe na frente'] = not leitura.arruma(S, f, ops)[0]
    R['toda conta bate com a luta jogada'] = not any(v is False for v in R.values()); R[f'e a de morrer foi conferida onde se morre ({mortes} linhas)'] = mortes >= 4
    # cair e morrer, na linha: sozinho, quem cai perde o campo e rola a vida; quem só pode morrer lê uma coisa só
    z = dict.fromkeys(leitura.CONTA, 0); diz = lambda **k: leitura.diz_conta(dict(conta={**z, 'n': 10, 'tira': 200, 'leva': 200, **k})); R['o texto: o inimigo no fim, sem o "tira quase nada"'] = [diz(tira=20, acaba=6), diz(tira=20, acaba=1), diz(tira=30, acaba=6)] == ['leva uns 20; um a menos: 6 em 10', 'tira quase nada, leva uns 20', 'tira uns 5, leva uns 20; um a menos: 6 em 10']; R['o texto: cai, cai e morre, morre'] = [diz(cai=1), diz(cai=3, morre=2), diz(cai=2, morre=2), diz()] == ['tira uns 20, leva uns 20; você cai: 1 em 10', 'tira uns 20, leva uns 20; você cai: 3 em 10, morre: 2 em 10', 'tira uns 20, leva uns 20; você morre: 2 em 10', 'tira uns 20, leva uns 20']
    # a conta não muda de uma leitura para a outra, e duas ordens parecidas não trocam de lugar ao sabor do dado
    _semeia(3); S = abre([heroi()], CONTRA['um guarda'](), 'perto'); luta.corre(S, interativo=True); a = leitura._monta(S); luta.semente(99); random.seed(4); R['a mesma parada dá a mesma tela, seja qual for o dado da luta'] = leitura._monta(S) == a
    certo = 0; era = TL.SEMENTE
    try:
        for v in range(8): TL.SEMENTE = 1000 * v; o = {x['k']: x for x in leitura.conta(S, luta.por_nome(S, 'Prova'), leitura.opcoes(S, luta.por_nome(S, 'Prova')), todas=True)}; certo += o['agressiva']['conta']['tira'] > o['atacar']['conta']['tira']
    finally: TL.SEMENTE = era
    R[f'com tudo tira mais que atacar em {certo} de 8 sementes do ensaio'] = certo >= 7
    return _fim('LE7 A CONTA É A DO MOTOR: contra a luta jogada de verdade daquele ponto', R, f'{linhas} números conferidos com {q} lutas cada; a maior diferença, {pior:.0f} de PV, e {100 * erra:.0f} em 100 no cair e no morrer')


# ---------- LE8 a aberta ----------
def le8(n):
    R = {}; q = max(60, n); por = {}; lutas = paradas = abertas = 0; antes = 0
    for liga in (False, True):
        leitura.LIGADA = liga
        try:
            for s in range(q):
                m, i, b = PB.TODAS[s % len(PB.TODAS)]; _semeia(s); S = abre([heroi(m, i)], CONTRA[list(CONTRA)[s % len(CONTRA)]](), 'perto', var=True); k = 0; na_r = {}      # (variedade) var=True: só com o marco o aviso sai quando o fim da rodada desfaz a abertura (leitura.fechou). Sem ele a tela é a de antes, com a exceção velha: a luta 242 anuncia aberto quem acabou de morrer
                while luta.corre(S, interativo=True) == 'parada' and k < 80:
                    k += 1; ab = [p for p in S['paradas'] if 'está ABERTA' in p]
                    if ab:
                        abertas += 1; na_r[S['r']] = na_r.get(S['r'], 0) + 1; e = next(e for e in S['L'] if ab[0].startswith(e['nome'])); f = luta.por_nome(S, 'Prova'); j = leitura._como_abriu(S, e)
                        for x in TL.ABERTA.values(): por[x[:22]] = por.get(x[:22], 0) + (magia._gen(e, x)[:22] in ab[0])
                        if len(ab) > 1 or not j: R[f'({s}) a parada diz uma coisa verdadeira'] = False
                        if f['estado'] == 'pe' and luta.dist(e, f) > max(TL.ABERTA_CASAS, luta.arma_de(S, f)['alcance']): R[f'({s}) só de quem está ao alcance'] = False
                        if j != 'preso' and e['nome'] in S['fila'] and ('Prova' not in S['fila'] or S['fila'].index('Prova') > S['fila'].index(e['nome'])): R[f'({s}) não para por quem se levanta antes'] = False
                if any(v > 1 for v in na_r.values()): R[f'({s}) no máximo uma por rodada'] = False
                if liga: lutas += 1; paradas += k
                else: antes += k
        finally: leitura.LIGADA = True
    R['a luta parou por alguém aberto'] = abertas >= max(3, q // 40); R['e a conversa não dobra: menos de uma parada a mais por luta'] = paradas - antes < lutas
    def cena(**k): _semeia(4); S = abre([heroi(**k)], [homem('Rui')], 'colado'); S['r'] = 1; S['fila'] = ['Prova', 'Rui']; S['paradas'] = []; S['houve_parada'] = False; e = luta.por_nome(S, 'Rui'); leitura.abriu(S); return S, e
    for que, poe in (('chao', dict(chao=True)), ('turno', dict(perde_turno=True)), ('folego', dict(fol=0))):
        S, e = cena(); e.update(poe); leitura.abriu(S); R[f'{que}: para, e diz como ele está'] = S['paradas'] == [f'Rui {TL.ABERTA[que]}'] and S['houve_parada']; leitura.abriu(S); R[f'{que}: não para de novo pela mesma coisa'] = len(S['paradas']) == 1
    S, e = cena(); e['chao'] = True; S['houve_parada'] = True; leitura.abriu(S); R['na rodada que já parou, cala'] = not S['paradas']
    S, e = cena(controla=False); e['chao'] = True; leitura.abriu(S); R['para quem ninguém comanda, cala'] = not S['paradas']
    S, e = cena(); e['chao'] = True; S['fila'] = ['Rui', 'Prova']; leitura.abriu(S); R['o que se levanta antes da vez dele não conta'] = not S['paradas']
    S, e = cena(); e['chao'] = True; e['x'] = 6; leitura.abriu(S); R['longe, cala'] = not S['paradas']
    # (o jogador de guerra) a fêmea concorda ("a corça está preso no lugar" foi à mesa)
    _semeia(4); S = abre([heroi()], bichos.bando('corça', random.Random(1), n=1), 'colado', quieto=False); S['r'] = 1; S['fila'] = ['Prova']; S['paradas'] = []; S['houve_parada'] = False; e = S['L'][1]; leitura.abriu(S); e['preso'] = 2; leitura.abriu(S)
    _semeia(4); S2 = abre([heroi()], bichos.bando('corça', random.Random(1), n=1), 'colado', quieto=False); x = S2['L'][1]; x['feridas'] = x['feridas'] + [('cabeça', False), ('cabeça', False)]; S2['fim'] = 'A'
    R['a mesma ferida duas vezes sai contada (saía "cabeça e cabeça")'] = 'a corça (cabeça, 2 vezes)' in luta.resultado_diz(S2)      # (o jogador de guerra)
    R['a corça está presa, e não preso'] = S['paradas'] == ['a corça está presa no lugar: a guarda está ABERTA']; luta.diz(S, 'corça 2 fica ATORDOADO'); luta.diz(S, 'o lobo fica ATORDOADO'); R['e o registro também'] = S['log'][-2:] == ['corça 2 fica ATORDOADA', 'o lobo fica ATORDOADO']
    return _fim('LE8 A ABERTA: a luta para também na hora boa', R, f"{lutas} lutas: {paradas / lutas:.1f} paradas em cada (sem a ABERTA, {antes / q:.1f}); {abertas} por inimigo aberto (" + ', '.join(f'{v} {k.split(":")[0]}' for k, v in por.items() if v) + ')')


# ---------- LE9 e LE10 fugir ----------
def _colados(S):
    for x in S['L']: x['x'] = 0 if x['lado'] == 'A' else 1
    return S


def le9(n):
    R = {}; q = max(400, 2 * n); diz = []
    def longe(S): luta.por_nome(S, 'Prova')['x'] = -5
    def chao(S): _colados(S); luta.por_nome(S, 'Prova')['chao'] = True
    def tontos(S):
        _colados(S)
        for e in luta.de_pe(S, 'B')[1:]: e['chao'] = True
    casos = {'longe deles': (('guarda', 0), 'dois goblins', longe, 'fugir'), 'dois colados': (('guarda', 0), 'dois goblins', _colados, 'fugir'), 'dois colados, largando a arma': (('guarda', 0), 'dois goblins', _colados, 'fugir largando a arma'), 'do chão': (('caça', 0), 'um guarda', chao, 'fugir'),
             'um colado, o outro no chão': (('rua', 0), 'dois homens', tontos, 'fugir'), 'do lobo': (('torre', 0), 'um lobo', _colados, 'fugir')}
    for nome, ((m, i), c, poe, od) in casos.items():
        foi = 0; ditas = set(); base = None
        for s in range(q):
            if base is None: _semeia(1); S = abre([heroi(m, i)], CONTRA[c](), 'perto'); luta.corre(S, interativo=True); poe(S); base = pickle.dumps(S); f = luta.por_nome(S, 'Prova'); z = leitura.fuga(S, f, 'arma' if 'arma' in od else None); tela = [o for o in leitura.sempre(S, f) if o['ordem'] == od]; dita = z['chance']; R[f'{nome}: a linha diz a chance'] = bool(tela) and leitura.pct(dita) in tela[0]['faz']
            Y = pickle.loads(base); _semeia(s); luta.ordem(Y, f'Prova: {od}'); luta.corre(Y, interativo=True); foi += luta.por_nome(Y, 'Prova')['estado'] == 'saiu'
        erro = 3 * (dita * (1 - dita) / q) ** 0.5 + 0.004; R[f'{nome}: diz {leitura.pct(dita)}, sai {100 * foi / q:.0f}%'] = abs(foi / q - dita) <= erro; diz.append(f'{nome} {leitura.pct(dita)} (saiu {100 * foi / q:.0f}%)')
    S = _colados(abre([heroi()], CONTRA['um guarda'](), 'perto')); luta.por_nome(S, 'guarda 1')['chao'] = True; f = luta.por_nome(S, 'Prova'); R['ninguém pode ir atrás: é certo, e a linha diz 100%'] = leitura.fuga(S, f)['chance'] == 1.0 and '100%' in leitura._fugas(S, f)[0]['faz']
    import tabelas_caca as K; S = _colados(abre([heroi()], CONTRA['dois goblins'](), 'perto')); f = luta.por_nome(S, 'Prova'); e = luta.de_pe(S, 'B')[0]
    R['o número é o da caçada, mais o cerco'] = leitura.fuga(S, f)['contra'] == T.pelo_peso(K.FUGA_BASE_PESO, K.FUGA_BASE) + T.passivo(e['atributos']['Agilidade']) + TL.COLADO + TL.COLADO_MAIS and leitura.fuga(S, f, 'arma')['contra'] == leitura.fuga(S, f)['contra'] + TL.LARGA
    S = _colados(abre([heroi()], criaturas.bando('goblin', n=8), 'perto')); f = luta.por_nome(S, 'Prova'); R['na horda, contam os quatro que cabem em volta'] = leitura.fuga(S, f)['contra'] == T.pelo_peso(K.FUGA_BASE_PESO, K.FUGA_BASE) + max(T.passivo(e['atributos']['Agilidade']) for e in luta.de_pe(S, 'B')) + TL.COLADO + (T.CERCO - 1) * TL.COLADO_MAIS
    S = _colados(abre([heroi('torre', 0)], CONTRA['dois goblins'](), 'perto')); f = luta.por_nome(S, 'Prova'); era = leitura.fuga(S, f)['contra'], leitura._largaveis(S, f); f['soltou'] = ['fogo']; R['o fogo que o mago já soltou (a marca da bancada) não é carga largada: a chance é a mesma'] = era == (leitura.fuga(S, f)['contra'], leitura._largaveis(S, f)) and bool(era[1])
    return _fim('LE9 A CHANCE DE FUGIR: a que a mesa lê é a que o dado dá', R, f'{q} fugas de cada: ' + ' · '.join(diz))


def le10(n):
    R = {}; q = max(200, n)
    falhou = livres = mortes = 0; mau = []
    for s in range(q):
        _semeia(s); S = _colados(abre([heroi()], CONTRA['dois goblins'](), 'perto', quieto=False)); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); S['log'] = []; luta.ordem(S, 'Prova: fugir'); luta.corre(S, interativo=True); g = [l for l in S['log'] if '(pelas costas)' in l]
        if f['estado'] == 'saiu':
            if g or S['fim'] != 'B' or S['fila']: mau.append((s, 'saiu, e ainda levou, ou a luta não acabou'))
            continue
        falhou += 1; livres += len(g); mortes += f['estado'] != 'pe'
        if len(g) != 1: mau.append((s, f'{len(g)} golpes livres'))
        if f['estado'] == 'pe':
            if 'Prova' in S['fila']: mau.append((s, 'não perdeu a vez'))
            if S['fila'] and not recusa(luta.ordem, S, 'Prova: fugir'): mau.append((s, 'tentou duas vezes na mesma rodada'))
            if S['fila'] and any(o['k'].startswith('fugir') for o in leitura.sempre(S, f)): mau.append((s, 'a tela oferece a segunda tentativa'))
            r = S['r']; t = f['turnos_n']; S['paradas'] = []
            while S['r'] == r and not S['fim'] and S['fila']: luta.passo(S)
            if f['estado'] == 'pe' and f['turnos_n'] != t: mau.append((s, 'agiu na rodada em que tentou'))
    R['quem falha leva um golpe livre, um só, e perde a vez; quem passa sai sem golpe, e a luta acaba com o campo deles' + (f' ({mau[:3]})' if mau else '')] = not mau and falhou > 10
    # quem já agiu paga com a vez da rodada seguinte
    for s in range(60):
        _semeia(s); S = _colados(abre([heroi()], CONTRA['dois goblins'](), 'perto')); f = luta.por_nome(S, 'Prova'); luta._abre_rodada(S); S['fila'] = ['goblin 1']; luta.ordem(S, 'Prova: fugir'); luta.passo(S)
        if f['estado'] != 'pe': continue
        deve = list(S.get('foge_deve') or []); S['paradas'] = []
        while S['fila'] and not S['fim']: luta.passo(S)
        if S['fim'] or f['estado'] != 'pe': continue
        r, t = S['r'], f['turnos_n']; luta.passo(S); fila = list(S['fila']); R['quem já tinha agido fica devendo a vez da rodada seguinte, e a paga'] = deve == ['Prova'] and S['r'] == r + 1 and 'Prova' not in fila and f['turnos_n'] == t + 1 and not S.get('foge_deve'); break
    # quem manda leva os seus; o que ele comanda um a um, não; o caído fica no chão
    _semeia(2); S = _colados(abre([heroi(), homem('Ana'), homem('Bia', controla=True), homem('Caio')], CONTRA['dois goblins'](), 'perto')); luta.por_nome(S, 'Caio')['estado'] = 'caido'; f = luta.por_nome(S, 'Prova'); f['jogador'] = True; t = leitura._fugas(S, f)[0]['faz']; R['a linha diz quem vai, quem fica e quem está no chão'] = 'com Ana' in t and 'Bia fica' in t and 'Caio fica no chão' in t
    for s in range(80):
        Y = pickle.loads(pickle.dumps(S)); _semeia(s); luta.ordem(Y, 'Prova: fugir'); luta.corre(Y, interativo=True)
        if luta.por_nome(Y, 'Prova')['estado'] == 'saiu': R['e é isso que acontece'] = [luta.por_nome(Y, x)['estado'] for x in ('Prova', 'Ana', 'Bia', 'Caio')] == ['saiu', 'saiu', 'pe', 'caido'] and not Y['fim']; break
    # quem não pode correr
    def cena(**k): S = _colados(abre([heroi(**k)], CONTRA['um guarda'](), 'perto')); return S, luta.por_nome(S, 'Prova')
    S, f = cena(); f['preso'] = 2; R['preso no lugar'] = 'algo prende Prova no lugar' in (recusa(luta.ordem, S, 'Prova: fugir') or '') and not leitura._fugas(S, f)
    S = abre([heroi()], CONTRA['um guarda'](), 'perto', surpresa='A'); R['pego de surpresa'] = 'surpresa' in (recusa(luta.ordem, S, 'Prova: fugir') or '')
    S = abre([heroi()], CONTRA['um guarda'](), 'perto', lugar=dict(largura=2, sem_saida='A')); R['sem saída atrás'] = 'não há por onde' in (recusa(luta.ordem, S, 'Prova: fugir') or '')
    S, f = cena(); f['dons'] = dict(jura='corpo_pedra'); x = recusa(luta.ordem, S, 'Prova: fugir') or ''; R['quem jurou não recuar: a luta pergunta antes'] = 'quebra' in x and 'Nada rolou' in x and '`Prova: fugir quebra`' in x; R['e a tela não oferece'] = not any(o['pode'] for o in leitura.sempre(S, f) if o['k'] == 'fugir'); luta.corre(S, interativo=True); luta.ordem(S, 'Prova: fugir quebra'); luta.corre(S, interativo=True); R['com o "quebra", corre, e a jura quebra'] = f.get('jura_quebrou') == 'fugir'
    S, f = cena(); R['o que não se entende, a luta diz como se escreve'] = 'largando a carga' in (recusa(luta.ordem, S, 'Prova: fugir para casa') or ''); R['largar a carga que não há'] = 'não leva carga' in (recusa(luta.ordem, S, 'Prova: fugir largando a carga') or '')
    return _fim('LE10 FUGIR, O QUE CUSTA e quem vai junto', R, f'{q} tentativas com dois goblins colados: {falhou} falharam, {livres} golpes livres, {mortes} caíram nele')


# ---------- LE11 o morto e a porta ----------
def le11(n):
    R = {}; q = max(40, n // 3); passou = saiu = caiu = ficou = 0; fora = 0
    for s in range(q):
        for mas in ('m1', None):
            _semeia(s); S = abre([heroi('guarda', 0)], criaturas.bando('esqueleto', n=2), 'perto', lugar=dict(largura=2)); f = luta.por_nome(S, 'Prova'); f['pv'] = f['pvmax'] = 900
            if mas: S['masmorra'] = mas
            luta.ordem(S, 'Prova: recuar'); menor = 0
            for _ in range(14):
                if S['fim']: break
                luta.rodada(S); menor = min([menor] + [e['x'] for e in S['L'] if e['lado'] == 'B'])
            if mas: passou += menor < -TL.PORTA; saiu += f['estado'] == 'saiu' or S['fim'] == 'impasse'; ficou += f['estado'] == 'pe'
            else: fora += menor < -TL.PORTA
    R[f'na masmorra, nenhum passou de {TL.PORTA} casas da porta'] = passou == 0; R['quem recua do morto sai da luta'] = saiu >= 0.95 * q; R['fora dela, o morto vai atrás como sempre'] = fora > q / 2
    S = abre([heroi()], bichos.bando('lobo', n=1), 'perto'); S['masmorra'] = 'm1'; e = luta.de_pe(S, 'B')[0]; R['o vivo não tem porta'] = not leitura.porta(e, -9); R['nem o morto do seu lado'] = not leitura.porta(dict(luta.de_pe(abre([heroi()], criaturas.bando('esqueleto', n=1)), 'B')[0], lado='A'), -9)
    S = abre([heroi()], criaturas.bando('esqueleto', n=2), 'perto'); S['masmorra'] = 'm1'; f = luta.por_nome(S, 'Prova'); R['e a linha de recuar o diz'] = any(f'param a {TL.PORTA} casas da porta' in o['faz'] for o in leitura.sempre(S, f) if o['k'] == 'recuar')
    return _fim('LE11 O MORTO NÃO LARGA A PORTA: quem recua dele sai mesmo', R, f'{q} retiradas na masmorra: {saiu} saíram; fora dela, em {fora} de {q} o morto foi além da casa −{TL.PORTA}')


# ---------- LE12 fugir no mundo ----------
def le12(n):
    import provas_luta_cli as PC
    R = {}; vistas = {}; B = [dict(nome='Rui', nivel=5, veste=dict(arma=['espada', 'Comum'])), dict(nome='Davi', nivel=5, veste=dict(arma=['espada', 'Comum']))]
    soma = lambda E: sum(p.get('moedas') or 0 for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values()); pecas = lambda E: len(E['itens']['itens'])
    for od in ('fugir largando a carga', 'fugir largando a arma', 'fugir'):
        for s in range(8):
            with PC.save_de_prova('guarda', 'a', lambda E, pid: E['gente'][pid].setdefault('carga', {}).update({'pano': 3, 'cura:0': 1})) as (d, pid):
                E0 = estado.carrega(); arma = next(i for i, it in E0['itens']['itens'].items() if it.get('dono') == pid and it.get('uso') == 'arma'); carga0 = dict(E0['gente'][pid]['carga'])
                (rc, out), tudo, fim = PC._cli_luta(d, pid, 5000 + 40 * s, [f'Prova: {od}'], B, limite=1); S = json.load(open(os.path.join(d, 'lutas', 'l.json'), encoding='utf-8')); f = luta.por_nome(S, 'Prova')
                if s == 0: R[f'`{od}`: a primeira tela o oferece com a chance'] = bool(re.search(rf'`{od}`[^\n]*\d+%', tudo[0])) if od != 'fugir largando a arma' else True      # (quem leva carga larga a carga: a arma, só escrita)
                if rc or 'Traceback' in out: R[f'`{od}` ({s}): {out.strip().splitlines()[-1][:120]}'] = False; break
                if f['estado'] != 'saiu': continue
                E = estado.carrega(); p = E['gente'][pid]; it = E['itens']['itens'][arma]; vistas[od] = out
                R[f'`{od}`: saiu, a luta fechou como perdida, e o estado está inteiro'] = S['fim'] == 'B' and estado.valida(E) == [] and p['estado'] == 'vivo'
                R[f'`{od}`: nenhuma prata nem peça nasceu'] = soma(E) == soma(E0) and pecas(E) == pecas(E0)
                if 'carga' in od: R['a carga ficou para trás, e a mesa o diz'] = not any((p.get('carga') or {}).values()) and 'deixou a carga para trás' in out; R['e a arma veio com ele'] = it.get('dono') == pid and it.get('uso') == 'arma'
                elif 'arma' in od: R['a arma ficou no chão do lugar, solta (e não na prateleira da loja), com a história dela'] = it.get('dono') is None and it.get('uso') is None and it.get('solto') is True and it.get('onde') == estado.onde(E, pid) and 'por quem fugiu' in (it.get('historia') or [''])[-1] and 'para trás' in out; R['e a carga veio com ele'] = all((p.get('carga') or {}).get(k, 0) == v for k, v in carga0.items())
                else: R['sem largar nada, nada fica'] = it.get('dono') == pid and it.get('uso') == 'arma' and all((p.get('carga') or {}).get(k, 0) == v for k, v in carga0.items())
                break
    R['as três fugas foram vistas até o fim'] = len(vistas) == 3
    return _fim('LE12 FUGIR NO MUNDO: pela linha de comando, com o save aberto e fechado', R, 'com a carga, com a arma e sem largar nada')


# ---------- LE13 o que outra mão puser ----------
def le13(n):
    R = {}; era = agora.opcoes
    novas = [dict(k='gesto_da_prova', nome='Gesto da Prova', ordem='atacar guarda 1 defensiva', faz='bate de um jeito que ninguém conhece', preco='1 de fôlego', pode=True, porque=''), dict(k='forma_da_prova', nome='Forma da Prova', ordem='', faz='`fazer forma QUEM`: outra mão pôs aqui', preco='', pode=True, porque='', pronta=True),
             dict(k='nao_da_prova', nome='Coisa que Não Pode', ordem='fazer coisa', faz='', preco='', pode=False, porque='falta 1 de coisa')]
    agora.opcoes = lambda S, f: era(S, f) + copy.deepcopy(novas)
    try:
        _semeia(1); S = abre([heroi()], CONTRA['um guarda'](), 'perto'); luta.corre(S, interativo=True); q = luta.situacao(S); l = next((x for x in q.split('\n') if 'Gesto da Prova' in x), '')
        R['a ordem nova tem linha, com a conta, o que faz e o preço'] = l.startswith('  `atacar guarda 1 defensiva` Gesto da Prova: tira ') and 'leva ' in l and 'ninguém conhece' in l and '1 de fôlego' in l
        R['a de forma aparece com o lugar a preencher'] = '`fazer forma QUEM`' in q; R['a que não pode diz por quê'] = 'Coisa que Não Pode, falta 1 de coisa' in q
        ops = leitura.opcoes(S, luta.por_nome(S, 'Prova')); R['nenhuma ordem repetida'] = len({o['ordem'] for o in ops if o['ordem']}) == sum(1 for o in ops if o['ordem'])
    finally: agora.opcoes = era
    cod = open(os.path.join(AQUI, 'leitura.py'), encoding='utf-8').read(); import tabelas_habilidades as H; import tabelas_unicas as U
    R['o módulo não conhece técnica nem Arte pelo nome'] = not [k for k in H.LUTA if len(k) > 6 and re.search(rf"'{k}'", cod) and k not in ('olho_luta', 'pe_ligeiro', 'corrente', 'trunfos')]
    return _fim('LE13 O QUE OUTRA MÃO PUSER entra sozinho, com a conta', R)


# ---------- LE14 o texto cumpre ----------
def le14(n):
    D = anda(n); R = {'o texto das paradas' + (f" ({D['texto'][:3]})" if D['texto'] else ''): not D['texto']}
    arq = os.path.join(AQUI, 'projeto', 'etapa_310', 'regra_leitura.md'); t = open(arq, encoding='utf-8').read() if os.path.exists(arq) else ''; g = re.search(r'```guia\n(.*?)\n```', t, re.S); m = re.search(r'```mudancas\n(.*?)\n```', t, re.S)
    R['a regra escrita existe'] = bool(t); R[f"a cola do Mestre cabe em 450 bytes ({len(g.group(1).encode()) if g else 'falta'})"] = bool(g) and len(g.group(1).encode()) <= 450; R['e o MUDANCAS, em duas linhas'] = bool(m) and len(m.group(1).split('\n')) == 2
    for nome, v in (('RETIRADA', '8 casas'), ('LE_CASAS', f'{TL.LE_CASAS} casas'), ('APERTO', f'{100 * TL.APERTO:.0f}%'), ('TELA', '2.500 bytes'), ('COLADO', f'+{TL.COLADO}'), ('COLADO_MAIS', f'+{TL.COLADO_MAIS}'), ('LARGA', f'−{-TL.LARGA}'), ('PORTA', f'{TL.PORTA} casas da porta'), ('ENSAIOS', str(TL.ENSAIOS)), ('LE_PERCEPCAO', str(TL.LE_PERCEPCAO))): R[f'o número da regra escrita é o da tabela: {nome} ({v})'] = v in t
    # (o jogador de guerra) a Guarda de Ponta com todos já colados diz por que espera, uma vez só; e a peça que está no fim avisa antes da luta que a quebra (a dele; a do inimigo, não)
    def ponta(casas):
        _semeia(5); S = abre([heroi('guarda', 1)], [homem('Rui')], quieto=False); p, r = luta.por_nome(S, 'Prova'), luta.por_nome(S, 'Rui'); r['x'] = p['x'] + casas; p['pv'] = p['pvmax'] = r['pv'] = r['pvmax'] = 900; S['log'] = []; luta.ordem(S, 'Prova: fazer guarda de ponta')
        for _ in range(4): luta.corre(S, interativo=True)
        return sum('guarda a ordem da Guarda de Ponta: ninguém mais há de entrar no alcance' in x for x in S['log'])
    def gasta(d, de='Prova'):
        a, b = heroi('guarda', 1), homem('Rui'); (a if de == 'Prova' else b)['equip']['arma']['dur'] = [d, 10]; return ' '.join(abre([a], [b])['avisos'])
    R['a Guarda de Ponta que não sai diz por quê, uma vez'] = (ponta(1), ponta(3)) == (1, 0); av = {d: f'está por pouco ({d} de 10): toda luta tira 1, e no zero a peça quebra' in gasta(d) for d in (1, 2, 3, 10)}
    R[f'a peça no fim avisa na abertura ({av})'] = av == {1: True, 2: True, 3: False, 10: False} and 'por pouco' not in gasta(1, 'Rui')
    return _fim('LE14 O TEXTO CUMPRE: a ordem que "segue", o "já agiu", nenhuma chave crua; a regra escrita com os números da tabela', R, f"{D['paradas']} paradas lidas: {D['segue']} com a ordem de antes escrita, {D['agiu']} com quem já tinha agido")


# ---------- LE15 quem segue a primeira linha ----------
def le15(n):
    D = anda(n); nomes = list(CONTRA); v = lutas = 0; leitura.LIGADA = False
    try:
        for j in range(D['lutas']):                         # as mesmas lutas (a build, o adversário, a distância), mandando só `atacar`; quatro vezes cada, que isto é barato
            m, i, b = PB.TODAS[j % len(PB.TODAS)]
            for z in range(4): _semeia(4000 + j + 100_000 * z); S = abre([heroi(m, i)], CONTRA[nomes[(j + j // len(PB.TODAS)) % len(nomes)]](), 'perto' if j % 3 else 'longe'); luta.ordem(S, 'Prova: atacar'); luta.corre(S); v += S['fim'] == 'A'; lutas += 1
    finally: leitura.LIGADA = True
    a, b = D['vit'] / D['lutas'], v / lutas; erro = 2 * (0.25 / D['lutas'] + 0.25 / lutas) ** 0.5
    return _fim('LE15 QUEM SEGUE A PRIMEIRA LINHA de luta da tela ganha pelo menos tanto quanto quem só ataca', {f'{100 * a:.0f}% contra {100 * b:.0f}% (o erro da medida, {100 * erro:.0f} pontos)': a >= b - erro}, f"{D['lutas']} lutas pela primeira linha, {lutas} só atacando")


# ---------- LE16 a leitura com as outras frentes ----------
def le16(n):
    import duelo
    R = {}; q = max(100, n // 2); z = dict.fromkeys(leitura.CONTA, 0)
    # O DUELO acaba na metade do PV, com os dois de pé: a conta diz em quantas ele o perde e em quantas o vence, e não "você cai: 0 em 10"
    _semeia(2); S = duelo.marca(abre([heroi()], [homem('Rui')], 'perto'), 'Prova', 'Rui'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); f['pv'] = int(f['pvmax'] * 0.6); ops = leitura.conta(S, f, leitura.opcoes(S, f), todas=True); o = next(o for o in ops if o['k'] == 'atacar'); x = leitura.diz_conta(o); b = pickle.dumps(S)
    v = [_joga(b, o['ordem'], 910_000 + s)[3] for s in range(q)]; me = sum(v) / q; dita = o['conta']['cai'] / o['conta']['n']; erro = 3.3 * (me * (1 - me)) ** 0.5 * (1 / q + 1 / o['conta']['n']) ** 0.5 + 0.03
    R[f'o risco de perder o duelo é o do dado (dito {dita:.2f}, saiu {me:.2f})'] = me > 0.1 and abs(me - dita) <= erro; R[f'a linha diz o duelo ("{x}")'] = 'perde o duelo: ' in x and 'você' not in x
    R['o texto: vence e perde'] = leitura.diz_conta(dict(conta=dict(z, n=10, tira=200, leva=200, cai=3, acaba=4, duelo=10))) == 'tira uns 20, leva uns 20; vence o duelo: 4 em 10; perde o duelo: 3 em 10'
    R['num duelo, largar é baixar a arma: `render` à vista, e nenhuma fuga'] = not any(str(o['ordem']).startswith('fugir') for o in ops) and any(o['ordem'] == 'render' and not o['so_aperto'] for o in ops); R['e nenhuma saída toma a frente'] = not leitura.arruma(S, f, ops)[0]
    Y = pickle.loads(b); h = luta.por_nome(Y, 'Prova'); Y['paradas'] = []; h.update(pv_visto=int(h['pvmax'] * 0.8), pv=int(h['pvmax'] * 0.7)); duelo.a_meio(Y, h); uma = list(Y['paradas']); h['pv_visto'] = h['pv']; Y['paradas'] = []; duelo.a_meio(Y, h)
    R['o duelo para a meio caminho de se perder (as paradas da metade e do quarto nunca vinham), e uma vez só'] = len(uma) == 1 and 'a meio caminho de perder o duelo' in uma[0] and not Y['paradas']
    # quem segue de seta com `sempre` não vai até o outro: o gesto de perto, escrito como escolha, levava a conta da seta e nunca saía
    _semeia(4); S = abre([heroi('torre', 0)], [homem('Rui')], 'longe'); luta.corre(S, interativo=True); luta.leva(S, ['Prova: lancar seta em Rui sempre']); t = leitura._monta(S)
    R['a técnica que só espera o alcance diz que espera, e não uma conta'] = any(l.startswith('  não agora: ') and 'Ponta do Cajado, longe: a ordem espera' in l for l in t) and not any('`fazer ponta do cajado' in l for l in t)
    # com aliados, o que a linha diz que ELE tira é o dele: o corte que sangra da mão de um aliado, e a riposta dele, contavam como seus (segurar, sem se mexer, "tirava uns 55")
    _semeia(3); S = abre([heroi(), homem('Ana', 'forja'), homem('Bia', 'forja'), homem('Caio', 'forja')], [homem('Rui'), homem('Davi'), homem('Edu')], 'perto'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); X = leitura.esquece(S); longe_ = []
    for od in ('atacar Rui', 'segurar'):
        o = leitura.conta(S, f, [leitura._op('x', '', od)], X, todas=True)[0]; b = pickle.dumps(S); soma = 0
        for s in range(q):
            Y = pickle.loads(b); _semeia(920_000 + s); luta.leva(Y, [f'Prova: {od}']); Y['quieto'] = False; Y['log'] = []; g = luta.por_nome(Y, 'Prova'); t0 = g['turnos_n']
            while not (Y['fim'] or g['estado'] != 'pe' or Y['fila'] and g['turnos_n'] > t0 and Y['fila'][0] == 'Prova'):
                if Y['fila']: luta.passo(Y)
                else: luta._abre_rodada(Y)
            soma += sum(int(m[1]) for l in Y['log'] for m in [re.match(r'\s+Prova golpeia .*: (\d+) \(\d+/\d+\)$', l)] if m)
        longe_.append((od, round(o['conta']['tira'] / o['conta']['n']), round(soma / q)))
    R[f'com aliados, a conta dele é a dele (dito, e os golpes dele no registro: {longe_})'] = all(abs(d - r) <= 8 + r / 3 for _, d, r in longe_)
    # a neblina de dia dizia "não se deixa ler no escuro"; e a do céu, em que a flecha vai a 6 casas, cegava a leitura como a do feitiço
    _semeia(2); S = abre([heroi()], [homem('Rui')], 'perto', tempo=['neblina']); luta.corre(S, interativo=True); f, e = luta.por_nome(S, 'Prova'), luta.por_nome(S, 'Rui'); f['atributos']['Percepção'] = 90; p = lambda x: (e.update(x=f['x'] + x), leitura._nao_le(S, [f], e))[1]; feito = [p(1), p(2)]; S['ceu'] = dict(q='neblina', casas=6, ate=2); doce = [p(4), p(5)]; S['tempo'] = ['neblina', 'escuro']; breu = p(3)
    R['a neblina do feitiço só deixa ler quem está colado; a do céu, a quatro casas; e a frase diz neblina, e não escuro'] = feito == ['', 'neblina'] and doce == ['', 'neblina'] and breu == 'escuro' and 'neblina' in TL.ATOS['neblina'][0]
    # a frase cortada
    R['a frase cortada não para no meio do parêntese nem no "e"'] = [leitura._corta(t, n) for t, n in (('devolve a você tudo o que tirou (a curta, metade), e quem está colado não bate antes', 48), ('sem gastar ação, 2 de fôlego, ele também não anda, e, acabado o turno, fica exposto', 64), ('a lâmina acende: quem ela fere queima por 3 rodadas', 48))] == ['devolve a você tudo o que tirou...', 'sem gastar ação, 2 de fôlego, ele também não anda...', 'a lâmina acende: quem ela fere queima...']
    R['com 2 de PV, "leva quase nada; você cai: 9 em 10" se desdizia'] = leitura.diz_conta(dict(conta=dict(z, n=10, tira=200, leva=18, cai=9, morre=6))) == 'tira uns 20; você cai: 9 em 10, morre: 6 em 10' and leitura.diz_conta(dict(so_leva=True, conta=dict(z, n=10, leva=18, cai=9, morre=6))) == 'você cai: 9 em 10, morre: 6 em 10'
    # a única na linha do celular: o catálogo começa pela cena, e o corte deixava só a cena ("Baixa a arma e mostra o peito...")
    import tabelas_unicas as U, unica, unica_luta as UL; UL._luta(); C = TL.CURTO; cv = dict(k='convite', unica=True, nome='Convite', ordem='fazer convite', faz=U.HABS['convite']['faz'], preco='')
    R['a frase curta de cada única: a chave existe, até 48 letras, sem número e sem travessão'] = all(k.replace(' si', '') in U.HABS and 0 < len(v) <= 48 and not re.search(r'[\d\u2014]', v) for k, v in C.items())
    sem = [k for k in U.HABS if unica.feita(k, 'luta') and not k.startswith('sabor_') and k not in C and UL._minha(k, unica.feita(k, 'luta')) and UL.FEITIO[UL._b(k)][2] not in ('passiva', 'reage')]; R[f'a única que vira ordem na luta tem a frase curta (sem ela: {sem})'] = len(sem) <= 5
    R['no celular a linha dela diz o efeito; na tabela inteira, o texto todo'] = C['convite'] in leitura._linha(cv, 90) and C['convite'] in leitura._linha(cv, 48) and 'Baixa a arma e mostra o peito' in leitura._linha(cv, 10 ** 4)
    # a de quem escolheu um veio perdia o efeito junto com os números de todo mundo ("Some no Mato: no ermo, · FUNDO: a até 5 casas"), e o maior preço da FUNDA, ficar exposto, saía no corte
    def _funda(k):
        _semeia(3); S = abre([heroi()], [homem('Rui')], 'perto'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); S['unicas'] = True; f['unicas'] = {k: dict(g=0, v='fundo', q='ativa', gat=[], pal=list(U.palavras(U.HABS[k])))}; UL.prepara(S, f)
        o = next((o for o in agora.opcoes(S, f) if o.get('k') == k), cv); return {n_: leitura._linha(o, n_) for n_ in (90, 48, 400)}
    tx = _funda('convite'); tr = _funda('runa_brasa')        # (o Convite FUNDO paga com a guarda em dobro; as outras, com o exposto)
    R[f'com o veio: a frase e o número dele, e o preço que dói ({tx[90].strip()[:150]})'] = C['convite'] + ' · FUNDO: ' in tx[90] and 'FUNDO: golpe livre de 120%' in tx[48] and all('−6 na Defesa' in x for x in tx.values()) and 'sem ficar exposto por cima' not in tx[90] and 'golpe de perto que lhe derem, resta 1' in tx[90]
    R[f'... e a que deixa exposto o diz sempre ({tr[48].strip()[:150]})'] = C['runa_brasa'] + ' · FUNDO: ' in tr[90] and 'FUNDO: ' in tr[48] and all('fica exposto (+50% no dano' in x for x in tr.values())
    # de longe, "já está longe o bastante para sair da luta" prometia a saída a quem o outro lado persegue: a REGRA (3.14) só dá a saída a quem acaba a rodada longe
    _semeia(3); S = abre([heroi()], [homem('Rui')], 'longe'); ln = next((l for l in leitura._monta(S) if '`recuar`' in l), ''); R[f'recuar de longe: sai se não vierem atrás ({ln.strip()[:110]})'] = 'sai da luta nesta rodada, se não vierem atrás' in ln
    # os três primeiros lugares são os que o Mestre oferece: ao mago de longe, a segunda oferta era `atacar goblin 1`, que não tira nada, na frente do feitiço que feria (o que "pesa diferente" era pesar menos)
    _semeia(3); S = abre([heroi()], [homem('Rui')], 'perto'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); mk = lambda k, tira, leva, nota: dict(leitura._op(k, '', k), nota=nota, conta=dict(dict.fromkeys(leitura.CONTA, 0), n=10, tira=10 * tira, leva=10 * leva)); vem = lambda *x: [o['k'] for o in leitura.arruma(S, f, [mk(*y) for y in x])[1]]
    R['a que perde em tudo não toma o lugar de escolha'] = vem(('seta', 20, 0, .5), ('cheia', 15, 0, .4), ('atacar', 0, 0, 0)) == ['seta', 'cheia', 'atacar']; R['e a que troca uma coisa por outra passa a que só é igual'] = vem(('bigorna', 35, 20, .3), ('igual', 34, 20, .29), ('guarda', 10, 10, .1)) == ['bigorna', 'guarda', 'igual']
    # O MAGO NÃO ANDA SOZINHO (40.8) valia para o feitiço e não para a Arte: solto o Dardo de Mana, ele ia bater de cajado com o resto da vez. E o alvo do `sempre` que caía por outra mão custava a vez seguinte
    mg = next(x for x in PB.TODAS if x[2]['nome'] == 'Voz da Torre'); _semeia(3); S = abre([heroi(*mg[:2])], [homem('Rui'), homem('Davi')], 'perto', quieto=False, surpresa='B'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); x0 = f['x']; luta.leva(S, ['Prova: fazer dardo de mana em Rui']); S['paradas'] = []; q = 0
    while f['turnos_n'] < 1 and q < 9: luta.passo(S); q += 1
    R['solta a Arte que voa, o mago segura onde está, e a luta pergunta'] = f['x'] == x0 and any('DARDO' in l for l in S['log']) and not any('Prova avança' in l for l in S['log']) and any('segura onde está' in x for x in S['paradas'])
    _semeia(3); S = abre([heroi(*mg[:2])], [homem('Rui'), homem('Davi')], 'longe'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); diz = lambda: leitura.cabeca(S, f, []); S['paradas'] = []; luta.leva(S, ['Prova: lancar seta em Rui sempre']); ruim = luta.por_nome(S, 'Rui'); antes_ = diz(); ruim['estado'] = 'morto'; leitura.abriu(S); q = list(S['paradas']); leitura.abriu(S)
    R['caiu o alvo do feitiço que segue: a luta para já, uma vez só, e o cabeçalho não diz que ele segue'] = 'segue `lancar seta em Rui sempre`' in antes_ and any('(Rui) não está mais de pé: a ordem `lancar seta em Rui sempre` acabou' in x for x in q) and S['paradas'] == q and 'sem ordem nova, segura e pergunta' in diz()
    ruim['estado'] = 'pe'; luta.leva(S, ['Prova: atacar Rui agressiva']); ruim['estado'] = 'fugiu'; R['a de golpe passa ao mais perto, e o cabeçalho diz'] = 'segue `atacar agressiva`' in diz()
    bx = next(x for x in PB.TODAS if x[2]['nome'] == 'Sangue Pago'); _semeia(3); S = abre([heroi(*bx[:2])], [homem('Rui'), homem('Davi')], 'perto', quieto=False, surpresa='B'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); x0 = f['x']; da = lambda: next((l.strip() for l in leitura._monta(S) if '`fazer hora`' in l), ''); ln = da(); par = re.findall(r'`([^`]+)`', ln)[:2]
    R[f'a única que não gasta ação, de quem lança e está sem ordem, vem escrita com o feitiço, e com a conta dos dois ({ln[:110]})'] = bool(re.match(r'`fazer hora` e `lancar [^`]+ em \w+ sempre` Hora Emprestada: tira uns ', ln))
    luta.leva(S, [f'Prova: {x}' for x in par]); q = [x.get('acao') for x in luta._fila(S, f)]; S['ordens'].clear(); luta.leva(S, [f'Prova: {par[1]}']); R['os dois juntos valem, e com o feitiço já mandado ela vem sozinha'] = q == ['unica', 'lancar'] and '` e `' not in da()
    S['ordens'].clear(); luta.leva(S, ['Prova: fazer hora']); S['paradas'] = []; q = 0
    while f['turnos_n'] < 1 and q < 9: luta.passo(S); q += 1
    R['mandada só ela, ele não vai ao inimigo de adaga na mão, e a luta pergunta'] = f['x'] == x0 and any('A HORA EMPRESTADA' in l for l in S['log']) and any('segura onde está' in x for x in S['paradas'])
    Y = dict(L=[dict(nome='Prova', lado='A')] + [dict(nome=f'goblin {i}', lado='B') for i in (1, 2, 3)], avisos=[f'{x} está sem proteção em: {o}' for x, o in (('Prova', 'cabeça'), ('goblin 1', 'cabeça'), ('goblin 2', 'cabeça'), ('goblin 3', 'cabeça, mãos'))] + ['o céu: chove'])
    R['num bando, a mesma falta numa frase só, e a dele à parte'] = leitura.avisos(Y) == ['Prova está sem proteção em: cabeça', 'goblin 1 e 2 estão sem proteção em: cabeça', 'goblin 3 está sem proteção em: cabeça, mãos', 'o céu: chove']
    # o conjurador que só mostrou o que não fere: o ensaio, sem o resto, dizia "vem e bate", e ele lançava
    _semeia(6); S = abre([heroi()], [heroi('torre', 0, nome='Rui', id='Rui', controla=False)], 'perto'); luta.corre(S, interativo=True); luta.por_nome(S, 'Rui')['feiticos'] = ['seta', 'luz']; diz = {k: (S.update(mostrou={'Rui': [k]}), leitura.le(S))[1] for k in ('luz', 'seta')}
    R['de quem luta de longe e só mostrou o que não fere, a linha diz que ele guarda um feitiço; do que feriu, o que ele lança'] = 'Rui tem Mana e guarda um feitiço que você ainda não viu' in diz['luz'] and 'Rui lança seta em Prova' in diz['seta']
    # a tela pedida com a fuga mandada e ainda por correr: a pergunta "a luta aceita `fugir largando a arma`?" escrevia na luta de verdade, e ele largava a espada
    _semeia(6); S = abre([heroi()], [homem('Rui')], 'perto'); luta.corre(S, interativo=True); luta.leva(S, ['Prova: fugir']); era = json.dumps(S, default=str, sort_keys=True); luta.situacao(S); R['a tela não mexe na fuga que está por correr'] = json.dumps(S, default=str, sort_keys=True) == era and S['foge'] == {'Prova': ''}
    S = abre([heroi()], [homem('Rui')], 'colado'); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova'); f.update(acesa='sanha', sanha=1, sanha_max=1); era = json.dumps(S, default=str, sort_keys=True); luta.situacao(S); R['nem deixa na luta a parada que só a prova de uma ordem fez ("a Sanha apagou")'] = json.dumps(S, default=str, sort_keys=True) == era
    # a ação que a única dá (a Hora Emprestada, as Gotas) só servia para golpear: quem lança pagava por ela e lançava as mesmas duas vezes
    _semeia(4); S = abre([heroi('torre', 0)], [homem('Rui')], 'longe', quieto=False); luta.corre(S, interativo=True); luta.leva(S, ['Prova: lancar seta em Rui sempre']); b = pickle.dumps(S); fez = []
    for mais in (0, 1):
        Y = pickle.loads(b); _semeia(5); Y['log'] = []; g = luta.por_nome(Y, 'Prova'); g['_uni_mais'] = mais; Y['fila'] = ['Prova', 'Rui']; Y['r'] = 1; luta.por_nome(Y, 'Rui').update(pv=900, pvmax=900); luta.passo(Y); fez.append(sum('Prova lança seta' in l for l in Y['log']))
    R[f'a ação que a única dá também lança (os lances do turno, sem ela e com ela: {fez})'] = fez == [T.ACOES, T.ACOES + 1]
    # o que o comando escreve por cima do quadro (as linhas do duelo que se abre) entra na medida do celular
    m = [len('\n'.join(leitura._monta(dict(S, cabecalho=c))).encode()) for c in (0, 700)]; R[f'o cabeçalho do comando entra na medida da tela ({m[0]} bytes sem ele, {m[1]} com 700 por cima)'] = m[1] < m[0]
    # a tabela inteira (`python3 leitura.py LUTA.json`) num mundo com trança quebrava: a luta gravada só traz a chave dela
    import evolui as EV, provas_luta_cli as PC, subprocess
    def tranca(E, pid): a, b_ = next((a, b_) for a, b_ in EV.pares() if 'espada' in (EV._armas(a, b_) or ('espada',)) and not any(EV._pai(k).get('escudo') for k in (a, b_))); ch = EV.chave_de(a, b_, pid); p_ = E['gente'][pid]; p_['habilidades'][ch] = dict(grau=3, marcas=0, origem='mestre', desde=1, dia_grau=None, feitos=[]); p_['trancas'] = [dict(chave=ch, nome='o Golpe da Prova', de=sorted((a, b_)), dia=1)]
    with PC.save_de_prova('guarda', 'a', tranca) as (d, pid):
        json.dump(dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)], B=[dict(nome='Rui', nivel=5, veste=dict(arma=['espada', 'Comum']))]), open(os.path.join(d, 'c.json'), 'w', encoding='utf-8')); rc, out = PC.roda(d, 7, 'luta', 'nova', os.path.join(d, 'c.json'), 'l.json')
        r = subprocess.run([sys.executable, 'leitura.py', 'l.json'], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=d), capture_output=True, text=True); R['a tabela inteira sai num mundo com trança, e a trança está nela'] = rc == 0 and r.returncode == 0 and 'golpe da prova' in r.stdout and 'tira uns' in r.stdout
    # o improviso preparado "na próxima fuga (na estrada ou do bicho)" entrava também na fuga da luta, que não o gastava: servia em todas
    def foge_com(E, pid, **m): E['gente'][pid].setdefault('marca', {}).update(m); Y = dict(L=[dict(id=pid, lado='A')]); leitura.do_mundo(E, Y); return Y['L'][0].get('sola', 0)
    with PC.save_de_prova('guarda', 'a') as (d, pid):
        E = estado.carrega(); R['o improviso da estrada não entra na fuga da luta; a sola virada, sim'] = (foge_com(E, pid, improviso=dict(t=estado.agora(E), para='fuga', soma=6, coisa='ar', frase='x', de=pid)), foge_com(E, pid, u_sola=dict(ate_dia=E['relogio']['dia'], n=5))) == (0, 5)
    R['e a conta diz de quanto tempo é'] = any(l.startswith('(tira e leva: a média de uma rodada, ') for l in t); return _fim('LE16 A LEITURA COM AS OUTRAS FRENTES: a conta do duelo, a técnica que espera', R)


# ---------- LE17 a conferência da leitura: o que a tela calava ----------
def le17(n):
    """jogadas as 21 builds em 18 cenas, parada a parada (Dia 310): o que a luta aceitava e a tela não dizia, e o que ela dizia torto"""
    R = {}
    def cena(A, B, inicio='colado', antes=None):
        _semeia(3); S = abre(A, B, inicio); luta.corre(S, interativo=True); f = luta.por_nome(S, 'Prova')
        for a in luta.de_pe(S, 'A'): a['x'] = f['x']
        if antes: antes(S, f)
        return S, f
    ordens = lambda S, f: {o['ordem']: o for o in leitura.opcoes(S, f)}; vale = lambda S, x: recusa(luta.leva, pickle.loads(pickle.dumps(S)), [x if ':' in x else f'Prova: {x}']) is None
    def sangra(S, f): f['sangra'] = [20, 5]; luta.por_nome(S, 'Ana')['sangra'] = [12, 2]
    S, f = cena([heroi(), homem('Ana')], [homem('Rui')], antes=sangra); o = ordens(S, f); q = [x for x in ('atar', 'atar Ana', 'Ana: atar Prova') if x in o]; R[f'quem sangra vê o `atar`, o do aliado colado e o que o aliado faz nele ({q})'] = len(q) == 3 and all(vale(S, x) for x in q)
    R['e a linha diz quanto o sangue tira'] = 'estanca o sangue que tira 20 por rodada' in o.get('atar', {}).get('faz', ''); Y = pickle.loads(pickle.dumps(S)); luta.leva(Y, ['Prova: atar']); t0 = luta.por_nome(Y, 'Prova')['turnos_n']
    for _ in range(9):
        if luta.por_nome(Y, 'Prova')['turnos_n'] > t0 or Y['fim']: break
        luta.passo(Y) if Y['fila'] else luta._abre_rodada(Y)
    R['mandado, o sangue para'] = not luta.por_nome(Y, 'Prova')['sangra']
    S, f = cena([heroi(), homem('Ana')], [homem('Rui')]); R['sem sangue, sem dom e sem peça, nada novo na tela'] = not [x for x in ordens(S, f) if x.split(': ')[-1].split()[0] in ('atar', 'puxar', 'dobrar', 'animar', 'sede')]
    def dons(S, f): f['dons'] = dict(f.get('dons') or {}, feitos=['maos_puxam', 'voz_dobra']); a = luta.por_nome(S, 'Ana'); a.update(estado='caido', pv=0, morte=[0, 0]); f.update(sede_arma=True, sede_acesa=False)
    S, f = cena([heroi(), homem('Ana')], [homem('Rui')], antes=dons); o = ordens(S, f); q = [x for x in ('puxar Ana', 'dobrar', 'sede') if x in o]; R[f'quem tem o dom e a Sede vê as ordens deles, e a luta aceita ({q})'] = len(q) == 3 and all(vale(S, x) for x in q)
    def fim(S, f): f['pv'] = 15; f['sangra'] = [20, 3]; S['fila'] = ['Prova']; S['r'] = 1
    S, f = cena([heroi()], [homem('Rui')], antes=fim); l = leitura.le(S); l = l if isinstance(l, str) else ' '.join(map(str, l or [])); R[f'o sangue que o derruba antes de o outro agir é dito, e a linha não some ({l[:110]})'] = 'nada antes de Prova cair' in l
    log = ['— RODADA 1 —'] + [f'  goblin 4 atira em Teste: {x} contra 29,5, erra' for x in ('19,5', '−2,5', '8,5')] + ['  goblin 4 atira em Teste: 30 contra 29,5, tronco: 6 (90/100)', '  goblin 5 atira em Teste: 7 contra 29,5, erra']; cheio = ['x' * TL.REGISTRO]
    R['o registro grande junta os erros seguidos, com os dados todos; o pequeno fica como é'] = leitura.enxuga(log) == log and leitura.enxuga(cheio + log)[1:] == [log[0], '  goblin 4 atira em Teste e erra as 3: 19,5 · −2,5 · 8,5 contra 29,5', log[4], log[5]]
    v = collections.Counter({('vem_bate', 'Prova', None): 11, ('bate', 'Ana', None): 9}); w = collections.Counter({('vem_bate', 'Prova', None): 11, ('bate', 'Prova', None): 6, ('bate', 'Ana', None): 3}); R['em quem, contado em todas as vezes em que ele bate, e não só nas em que vem'] = (leitura._mais_votado(v)[1], leitura._mais_votado(w)[1]) == ('um de vocês', 'Prova')
    R['o número negativo leva o sinal de menos'] = (luta._n(-2.75), luta._n(23.5), luta._n(0)) == ('−2,75', '23,5', '0')
    # a técnica de tiro mandada com o inimigo colado esperava a luta inteira, calada
    a = heroi('caça', 1); a['habilidades'] = dict(a['habilidades'], tiro_perna=dict(grau=2)); S, f = cena([a], [homem('Rui')]); r = luta.por_nome(S, 'Rui'); f['pv'] = f['pvmax'] = r['pv'] = r['pvmax'] = 900; luta.leva(S, ['Prova: fazer tiro na perna em Rui']); vezes = 0
    for _ in range(4): vezes += luta.corre(S, interativo=True) == 'parada' and any('espera: com o inimigo colado' in x for x in S['paradas'])
    R[f'o tiro que espera porque o inimigo colou para a luta e diz por quê, uma vez ({vezes})'] = vezes == 1
    # o Golpe de Voto gastava a Mana calado
    S, f = cena([heroi('templo', 1)], [homem('Rui')]); r = luta.por_nome(S, 'Rui'); f['pv'] = f['pvmax'] = r['pv'] = r['pvmax'] = 900; m0 = f['mana']; S['quieto'] = False; S['log'] = []; luta.leva(S, ['Prova: fazer voto em Rui sempre'])
    while f['mana'] == m0 and S['r'] < 12 and not S['fim']: luta.passo(S) if S['fila'] else luta._abre_rodada(S)
    R['o Golpe de Voto que saiu está no registro, com o preço'] = f['mana'] < m0 and any('o Golpe de Voto de Prova: +' in x and 'de Mana)' in x for x in S['log'])
    return _fim('LE17 O QUE A TELA CALAVA: o atar, as ordens do dom e da peça, o sangue que derruba antes, a técnica que espera, o Voto; o registro enxuto', R)


BANCO = dict(le1=le1, le2=le2, le3=le3, le4=le4, le5=le5, le6=le6, le7=le7, le8=le8, le9=le9, le10=le10, le11=le11, le12=le12, le13=le13, le14=le14, le15=le15, le16=le16, le17=le17)


def provas(n=300, so=None):
    out = []
    for k, f in BANCO.items():
        if so and k not in so: continue
        t = time.time()
        try: out.append(f(n))
        except SystemExit as e: out.append((k.upper(), f'QUEBROU: {e}', False))
        except Exception as e: import traceback; out.append((k.upper(), f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()[:200]}', False))
        leitura.LIGADA = True
        if '-t' in sys.argv: print(f'  ({k}: {time.time() - t:.0f} s)', flush=True)
    return out


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 300; res = provas(n, [x for x in sys.argv[2:] if x in BANCO])
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
