#!/usr/bin/env python3
"""provas_vestes_alcance.py — área 6: O QUE A TABELA OFERECE SE ALCANÇA, E O QUE O TEXTO PROMETE ACONTECE. Para cada corte, coro, voz, foco, ferramenta, passo, conjunto, sinal e comando:
(1) há caminho até ele num mundo recém-entrado, por gente, preço, serviço ou descoberta; (2) o que se lê acontece, medido com e sem; (3) quem não tem é recusado na ordem, e nada muda;
(4) sem a página, tela, recusa e as outras áreas não dizem nome, nível, defeito nem condição.
Uso: python3 provas_vestes_alcance.py [longa]      (curta: até 60 s de processador; longa: a varredura de centenas de comandos, por mais de 84 dias, em segundo plano)"""
import contextlib, copy, io, json, os, random, re, secrets, sys, tempfile, time, traceback

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_vs_alcance_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, ato, oficio, itens, luta, agora, ganchos as G, essencias as ES, tabelas_essencias as TE, tabelas_materiais as TM, tabelas_mundo as M, tabelas_palavras as TP
import vestes as V, vestes_coro as C, vestes_foco as F, tabelas_vestes as TV, tabelas_vestes_coro as TC, tabelas_vestes_foco as TF, provas_vestes_porta as PO
from provas_vestes_porta import calado, ev, da, abre, le, roda, escreve, meu

RUINS = []; T0 = time.time(); LONGA = sys.argv[1:2] == ['longa']


def diz(nome, ok, mais=''):
    print(('  passa  ' if ok else '  FALHA  ') + nome + (f'   {str(mais)[:600]}' if not ok and mais != '' else ''), flush=True)
    if not ok: RUINS.append(nome)


def cmd(*a):
    """o comando de verdade: a função `comando` do módulo, que abre, faz, grava e escreve na tela. Devolve (passou, o texto)"""
    t = io.StringIO()
    try:
        with contextlib.redirect_stdout(t): V.comando([str(x) for x in a])
        return True, t.getvalue().strip()
    except SystemExit as x: return False, str(x.code)


def forja(*a):
    t = io.StringIO()
    try:
        with contextlib.redirect_stdout(t): oficio.main([str(x) for x in a])
        return True, t.getvalue().strip()
    except SystemExit as x: return False, str(x.code)


def poe(*efs):
    """põe no mundo gravado (a carga e o corpo se dizem pelo total: aqui viram a soma que falta)"""
    E = estado.carrega(); tem = lambda b, c: (E['gente'][b].get('carga') or {}).get(c[6:], 0) if c.startswith('carga.') else E['gente'][b]['corpo'][c]
    efs = [[a, b, c, 'soma', v - tem(b, c)] if a == 'pessoa' and (c.startswith('carga.') or c in ('cansaco', 'sono', 'fome')) else [a, b, c, d, v] for a, b, c, d, v in efs]
    efs = [x for x in efs if not (x[3] == 'soma' and not x[4])]
    if efs: ev(E, efs); estado.grava(E)
    return estado.carrega()
def vai(eu, lid): return poe(['pessoa', eu, 'lugar', 'poe', lid])
def corpo_livre(E, eu, uso='veste'): return [['item', i, 'uso', 'poe', None] for i, x in E['itens']['itens'].items() if x.get('dono') == eu and x.get('uso') == uso]
def descansa(eu): return poe(['pessoa', eu, 'cansaco', 'poe', 0], ['pessoa', eu, 'sono', 'poe', 0], ['pessoa', eu, 'fome', 'poe', 0], ['pessoa', eu, 'carga.comida', 'poe', 60])
def raiz(): E, eu = PO.mundo(); estado.grava(E); return estado.carrega(), eu


# ---------- 1. os cortes: do mundo recém-entrado à peça no corpo, só por comando ----------
def _aprende(eu, k, jeito):
    """acha quem ensina `k` andando de oficina em oficina (só pelo que a tela diz) e aprende. Devolve (ok, o que se leu)"""
    E = estado.carrega(); casas = sorted({p['lugar'] for p in E['gente'].values() if p.get('estado') == 'vivo' and p.get('papel') in ('ferreiro', 'coureiro') and p.get('lugar') in E['lugares']}); lidos = []
    for lid in casas:
        vai(eu, lid); ok, t = cmd('aprende'); lidos.append(t)
        if not ok or f'aprende {k}' not in t: continue
        ok, t = cmd('aprende', k, *jeito); lidos.append(t)      # o aviso: preço e tempo, sem gastar nada
        if not ok or 'sim' not in t: return False, t
        for _ in range(8):
            descansa(eu); ok, t = cmd('aprende', k, *jeito, 'sim'); lidos.append(t)
            if estado.carrega()['gente'][eu]['marca'].get('caderno', {}).get(f'hab/corte-{k}'): return True, t
            if not ok:
                E = estado.carrega(); ato.passa(E, eu, 6, 'servico', texto='espera'); estado.grava(E)      # a jornada de quem ensina acabou: amanhã
        return False, t
    return False, 'nenhuma oficina do mundo ensina: ' + ' | '.join(x[:90] for x in dict.fromkeys(lidos))[:300]


def cortes():
    for i, (k, c) in enumerate(TC.CORTES.items()):
        E, eu = raiz(); of = 'couro'; cobre = c['parte'] or 'tronco'
        poe(['pessoa', eu, 'maestria.couro', 'poe', 6], ['pessoa', eu, 'maestria.forja', 'poe', 6], ['pessoa', eu, 'carga.couro:1', 'poe', 20])
        E = estado.carrega(); rico = next(q for q, p in sorted(E['gente'].items(), key=lambda x: -x[1]['moedas']) if q != eu)      # a prata do teste é de alguém do mundo: nada de prata nova
        jeito = [] if i % 2 else ['servico']
        if not jeito: poe(['pessoa', rico, 'moedas', 'soma', -60], ['pessoa', eu, 'moedas', 'soma', 60])
        prata = oficio.prata_do_mundo(estado.carrega()); lid0 = E['gente'][eu]['lugar']
        ok, t = (True, '') if c['copia'] else _aprende(eu, k, jeito)
        if not ok: diz(f'{k}: há quem ensine, por preço ou serviço', False, t); continue
        diz(f'{k}: aprendido sem prata nova', abs(oficio.prata_do_mundo(estado.carrega()) - prata) < 1e-6, (prata, oficio.prata_do_mundo(estado.carrega())))
        E = estado.carrega(); vai(eu, next(l for l in E['lugares'] if E['lugares'][l].get('pop') and oficio.banca(E, l, of) is not None))
        peca = None
        for _ in range(4):
            poe(['pessoa', eu, 'carga.couro:1', 'poe', 20]); descansa(eu); ok, t = forja('forjar', 'armadura', 'couro', 'Incomum', f'peça {k}', f'cobre={cobre}', 'blocos=0')
            oid = next(iter(oficio.obras_de(estado.carrega(), eu)), None)
            if not oid: break
            ok, t = cmd('corta', oid, k)
            if not ok: break
            for _ in range(6):
                descansa(eu); forja('continua', oid)
                if oid not in oficio.obras_de(estado.carrega(), eu): break
            E = estado.carrega(); peca = next((q for q, x in E['itens']['itens'].items() if x.get('dono') == eu and x.get('corte') == k), None)
            if peca: break
        if not peca: diz(f'{k}: a obra aceita o corte e a peça sai com ele', False, t); continue
        if c['tipo'] == 'por_cima': ok, t = cmd('cobre', peca)
        else: ato.vestir(E, eu, peca); estado.grava(E)
        E = estado.carrega(); tem = k in C.cortes_de(E, eu); ok2, tela = cmd('veste')
        diz(f'{k}: do mundo recém-entrado à peça no corpo; a tela da roupa diz o que ela faz e o que cobra', tem and c['nome'] in tela and c['faz'].split(':')[0][:40] in tela and c['defeito'][:30] in tela, (tem, t, tela))


def desconhecido():
    """o corte que ele não sabe, o que não existe: a mesma recusa, e a lista só diz os que ele sabe"""
    E, eu = raiz(); poe(['pessoa', eu, 'maestria.couro', 'poe', 6], ['pessoa', eu, 'carga.couro:1', 'poe', 20]); E = estado.carrega(); vai(eu, next(l for l in E['lugares'] if E['lugares'][l].get('pop') and oficio.banca(E, l, 'couro') is not None))
    forja('forjar', 'armadura', 'couro', 'Incomum', 'x', 'cobre=pernas', 'blocos=0'); oid = next(iter(oficio.obras_de(estado.carrega(), eu)))
    a = [cmd('corta', oid, k)[1].replace(k, 'K') for k in [q for q, c in TC.CORTES.items() if not c['copia']] + ['naohá']]; lista = cmd('corta')[1]
    diz('o corte que não se sabe responde como o que não existe, e a lista não o conta', len(set(a)) == 1 and not any(k in lista for k, c in TC.CORTES.items() if not c['copia']), (set(a), lista))


# ---------- 2. o que o corte promete, com e sem ----------
def com_corte(k, uso='veste', cat=2):
    E, eu = PO.mundo(); c = TC.CORTES[k]; i = da(E, eu, 'armadura', cat, None if c['tipo'] == 'por_cima' else 'veste', nome=f'peça {k}', material='couro', cobre=[c['parte']] if c['parte'] else [], corte=k)
    if c['tipo'] == 'por_cima': ev(E, [['pessoa', eu, 'marca.por_cima', 'poe', i]])
    return E, eu, i


def promessas():
    # a manga: a ferida do bote sai no braço que se ofereceu, e o dano é metade do que seria
    partes = []; presa = 0
    for s in range(24):
        E, eu, i = com_corte('morder'); arq = abre(E, eu, inimigos=(dict(bicho='lobo', nome='lobo 1'),), aliados=(), inicio='colado'); S = le(arq); m = meu(S)
        for x in S['L']: x['pv'] *= 30; x['pvmax'] *= 30
        escreve(arq, S); _R.seed(s); nm = m['nome']
        for _ in range(4):
            foi = calado(roda, arq, [f'{nm}: chamar oferece braço', f'{nm}: segurar'] if not le(arq).get('fim') and not meu(le(arq)).get('vs_manga') else [f'{nm}: segurar']); S = le(arq)
            if meu(S).get('vs_manga') == 'presa' or S.get('fim'): break
        L = S['log']; j = next((n for n, x in enumerate(L) if 'fica presa na manga' in x), None)
        if j is None: continue
        presa += 1; partes.append(next((x for x in reversed(L[:j]) if 'lobo 1' in x and nm in x), ''))
    ruim = [x for x in partes if re.search(r'cabeça|tronco|perna|peito|pescoço', x)]
    diz('a Manga de Morder: o bote que ela recebe fere o braço', presa >= 8 and not ruim, (presa, ruim[:3]))
    # quem é pego de surpresa: ninguém arma tocaia contra o passo que não soa
    import unica_oficio
    for k, espera in (('feltro', None), ('prego', 'A')):
        E, eu, i = com_corte(k); r = unica_oficio.surpresa(E, eu, 'A'); diz(f'{k}: a tocaia {"não pega" if espera is None else "pega"} quem a usa', r == espera, r)
    import manha
    for k, q in (('feltro', 2), ('prego', -3)):
        E, eu, i = com_corte(k); p = E['gente'][eu]; com = G.soma('manha.mais', E, p, 'escondido'); ev(E, [['item', i, 'uso', 'poe', None]]); diz(f'{k}: {q:+d} no escondido', com - G.soma('manha.mais', E, E['gente'][eu], 'escondido') == q)
    # os passos ruins que o texto de cada corte cita
    for k, passos in dict(legua=('frio', 'chuva'), bico=('ar',), fenda=('branco',), prego=('penha',), feltro=('ouvido',), avental=('calor',)).items():
        E, eu, i = com_corte(k); r = [F.conta_passo(E, [eu], p)[0][1] for p in passos]; ev(E, [['pessoa', eu, 'marca.por_cima', 'poe', None], ['item', i, 'uso', 'poe', None]]); s = [F.conta_passo(E, [eu], p)[0][1] for p in passos]
        diz(f'{k}: o caminho ruim que ele isenta', all(x == 'peça' for x in r) and 'peça' not in s, (r, s))
    for k, c in TC.CORTES.items():      # e o que o texto diz não vai além do que o código faz (as frases que os juízes acharam, e as irmãs)
        t = c['faz'] + c['defeito'] + c['resposta']; ruim = [x for x in ('sol não entra', 'sal e sol', 'gás', 'poeira', 'revista de portão', 'areia', 'conhece o rosto') if x in t]; diz(f'{k}: o texto só promete o que o código faz', not ruim, ruim)
    for e, x in TC.COROS.items():
        t = x['regra'] + x['dobro'] + x['resposta']; ruim = [y for y in ('atravessa água funda', '2 primeiros raios', 'é o dobro, e contra', 'cansa o triplo', 'ponte de tábua', 'uma poção', 'não sai na luta', 'antídoto', 'ou um escudo', 'ferida aberta soma', 'noites sem descanso', 'conserto pesa', 'feitiço de voz', 'alarme', 'n+2 pessoas', 'metal comum') if y in t]
        diz(f'coro de {e}: o texto só promete o que o código faz', not ruim, ruim)


# ---------- 3. quem não tem é recusado na ordem ----------
def recusas():
    E, eu = PO.mundo(); arq = abre(E, eu, inicio='colado'); foto = PO._le(); S = le(arq); nm = meu(S)['nome']
    verbos = [v if v in ('coro', 'larga capa') else f'chamar {v}' for v in V._verbos()] + ['vira capa', 'chamar vira capa', 'suspender', 'arriscar', 'poupar', 'baixar gelo', 'chamar veste', 'chamar foco']
    ruins = []
    for v in dict.fromkeys(verbos):
        try: r = roda(arq, [f'{nm}: {v}']); ruins.append((v, 'aceita'))
        except SystemExit as x:
            if not x.code: ruins.append((v, 'sem porquê'))
        if PO._le() != foto: ruins.append((v, 'mudou o mundo')); PO._poe(foto)
    diz(f'quem não tem a coisa é recusado na ordem, e nada muda ({len(verbos)} ordens)', not ruins, ruins)
    ruins = []
    for k, v in (('legua', 'larga capa'), ('morder', 'chamar soltar manga'), ('morder', 'chamar oferece braço')):      # tem a peça, e a hora não serve: também na ordem, com porquê
        E, eu, i = com_corte(k); arq = abre(E, eu, inimigos=PO.HUMANOS['guerreiros'], inicio='colado'); foto = PO._le()
        try: roda(arq, [f'{nm}: {v}']); ruins.append((k, v, 'aceita'))
        except SystemExit as x:
            if 'Nada mudou' not in str(x.code): ruins.append((v, x.code))
        if PO._le() != foto: ruins.append((v, 'mudou'))
    diz('com a peça e fora de hora: recusada na ordem, com o porquê e "Nada mudou"', not ruins, ruins)


# ---------- 4. sem a página, ninguém conta ----------
PROIBIDO = None


def proibido(e):
    """o que não se pode ler sobre a essência `e` sem a página: o nome, o coro, a voz, o custa e a frase que a entrega"""
    x = TC.COROS[e]; fr = V.VESTE_FALA[e][2] if e in V.VESTE_FALA and V.VESTE_FALA[e][2] != TE.E[e]['sinal'] else ''
    return [y for y in (TE.E[e]['nome'], x['nome'], x['regra'][:30], x['dobro'][:25], x['resposta'][:25], TV.VESTE[e]['custa'][:25], TV.VESTE[e][3][:30], fr, f'de {e}') if y]


VAZA = ('silêncio que', 'soa e alumia', 'elo à mostra', 'água vestida', 'fogo à mostra', 'se ouve em você', 'sombra comprida', 'sem voz', 'a luz na roupa', 'tirar uma das três', 'uma das três peças', 'peças de peso', 'Parede Surda', 'O MARCO', 'A CHEIA', 'O ARCO', 'Bigorna', 'Ar Ralo', 'Dobra', 'Linha de Casa')


def acha(t, e): return [x for x in proibido(e) if x.lower() in t.lower()] + [x for x in VAZA if x in t]


def segredo():
    """as 24 essências, em coro e numa peça só, sem página nenhuma: toda tela do mundo, toda recusa e toda conta de fala, nos lugares das doze falas da roupa"""
    import fala, materiais, boca
    ruins = []; n = 0; terras = {}
    E0, eu = PO.mundo()
    for lid in E0['lugares']:
        if E0['lugares'][lid].get('pop'): terras.setdefault(tuple(C._terra(E0, lid)), lid)
    for i, e in enumerate(TE.E_ORDEM):
        for uso in ('coro', 'veste', 'foco') if LONGA else ('coro', 'veste') if i % 2 else ('coro',):
            E, eu = PO.mundo(); PO.PECA[uso](E, eu, e, 2 if uso == 'coro' else 5); estado.grava(E); its = [k for k, x in E['itens']['itens'].items() if x.get('dono') == eu and x.get('uso') in ('veste', 'pescoco', 'foco') and 'prova' in x['nome']]; out = []
            out += [cmd('veste')[1], cmd('coro')[1]] + V.mesa(estado.carrega()) + ([cmd('fala', its[0], 'baixo')[1], cmd('fala', its[0], 'alto')[1]] if i % 3 == 0 or uso == 'veste' else [])
            E = estado.carrega(); out += G.junta('peca.mostra', E, E['itens']['itens'][its[0]], eu) + G.junta('gente.ver', E, eu)
            for bl in (0, 5):
                E['relogio']['bloco'] = bl
                for lid in terras.values():
                    E['gente'][eu]['lugar'] = lid; q = next((k for k, p in E['gente'].items() if k != eu and p.get('estado') == 'vivo' and p.get('lugar') == lid), None)
                    if not q: continue
                    for j in ('firme', 'mentira'):
                        out += [t for _, t in G.junta('fala.conta', E, eu, q, 0, j)] + [str(G.primeiro('fala.recusa', E, eu, q, 'mentira' if j == 'mentira' else None, j) or '')]
                    out += [str(G.primeiro('viagem.recusa', E, eu, 'a balsa', lid) or '')] + G.junta('viagem.chega', copy.deepcopy(E) if n == 0 else E, eu)
            n += len(out); r = acha('\n'.join(map(str, out)), e)
            if r: ruins.append((e, uso, r, next(t for t in out if acha(str(t), e))[:120]))
    diz(f'sem a página, nenhuma tela, recusa ou conta de fala diz nome, defeito ou condição ({n} textos, 24 essências)', not ruins, (len(ruins), ruins[:5]))
    resp = {}      # a resposta de `fala` é uma só, seja qual for o nível da peça
    for cat in (1, 3, 5):
        for e in ('gelo', 'raio'):
            for q in ('baixo', 'alto'): E, eu = PO.mundo(); i = PO.roupa(E, eu, e, cat); estado.grava(E); resp.setdefault(q, set()).add(cmd('fala', i, q)[1])
    diz('sem a página, `fala` responde igual em peça de todo nível', all(len(x) == 1 for x in resp.values()), resp)


def segredo_na_luta():
    """o coro dos outros: a luta diz o que se viu, e não o nome, a regra inteira nem o defeito em dobro"""
    ruins = []; roda_ess = TE.E_ORDEM if LONGA else [x for i, x in enumerate(TE.E_ORDEM) if i % 3 == 0] + ['peso', 'terra', 'silêncio', 'raio', 'vazio']      # a curta: as que a luta nomeia mais e um terço das outras
    for i, e in enumerate(dict.fromkeys(roda_ess)):
        E, eu = PO.mundo(); inim = next(k for k, p in sorted(E['gente'].items()) if k != eu and p.get('estado') == 'vivo' and p.get('nivel', 0) >= 8 and estado.corpo_de(p) != 'miúdo'); ev(E, corpo_livre(E, inim) + corpo_livre(E, inim, 'pescoco') + [['pessoa', eu, 'lugar', 'poe', E['gente'][inim]['lugar']]]); PO.tres(E, inim, e)
        arq = abre(E, eu, inimigos=(dict(id=inim), dict(nome='Rui', nivel=8, molde='mago')), inicio='colado', mais=dict(tempo=['chuva'] if e in ('água', 'raio') else ['escuro'] if e == 'sombra' else [])); S = le(arq)
        for x in S['L']: x['pv'] *= 10; x['pvmax'] *= 10
        escreve(arq, S); txt = []
        for _ in range(4):
            S = le(arq)
            if S.get('fim') or meu(S)['estado'] != 'pe': break
            txt.append(PO.tela(S) + '\n' + '\n'.join(str(l) for o in S['L'] if o['lado'] == 'B' for l in G.junta('luta.linha', S, o))); m = meu(S); alvo = next((o['nome'] for o in S['L'] if o['lado'] == 'B' and o['estado'] == 'pe'), None); lanca = next((o['ordem'] for o in agora.opcoes(S, m) if str(o['ordem']).startswith(('lancar', 'fugir')) and o['pode'] and _R.random() < .7), None)
            try: roda(arq, [f"{m['nome']}: {lanca or 'atacar ' + str(alvo)}"])
            except SystemExit: roda(arq, [f"{m['nome']}: segurar"])
        t = '\n'.join(txt + le(arq)['log']); r = [x for x in proibido(e)[1:5] if x in t] + [x for x in VAZA if x in t]
        if r: ruins.append((e, r, [l for l in (txt + le(arq)['log']) for x in r if x in l][:1]))
    diz('na luta, o coro do inimigo não se entrega sem a página', not ruins, ruins)


# ---------- 5. o caminho ----------
def caminho():
    E, eu = PO.mundo(); O = E['mundo']['oculto']; ruins = []; resp = set(); com = {k.split('/')[-1]: v['k'] for k, v in O.items() if k.startswith('vestes/passo/')}
    for lid in [*com, *[k for k, l in E['lugares'].items() if not l.get('pop') and k not in com][:10]]:
        ok, t = cmd('caminho', lid); resp.add(re.sub(r'(quem é dali).*', r'\1', t.replace(F._cap(E['lugares'][lid]['nome']), 'X')))
    diz('lugar nunca visto: uma resposta só, haja perigo ou não, e ela manda perguntar', len(resp) == 1 and all('?' in x and 'pergunt' in x.lower() for x in resp), resp)
    lid, k = next((l, k) for l, k in sorted(com.items())); r = TF.PASSOS[k]; perto = F.quem_e_dali(E, lid) if hasattr(F, 'quem_e_dali') else []
    diz('há gente de perto que conta de cada lugar que cobra', bool(perto) and all(F.quem_e_dali(E, l) for l in com), [l for l in com if hasattr(F, 'quem_e_dali') and not F.quem_e_dali(E, l)])
    if perto:
        q = perto[0]; vai(eu, E['gente'][q]['lugar']); ok, t = cmd('caminho', lid, f'pergunta={q}'); ok2, t2 = cmd('caminho', lid)
        diz('perguntado a quem é dali, o lugar e a peça se contam', ok and ok2 and r['sinal'] in t2.lower() and r['peca'].split(',')[0] in t2, (t, t2))
    E, eu = PO.mundo(); v = dict(estrada=lid, feitos=0, longe=3); L = F._chega(E, eu, lid, v); estado.grava(E); ok, t = cmd('caminho', lid)
    diz('visto, sem página: o sinal, o custo e o jeito pobre; a peça é "?"', r['sinal'] in t.lower() and r['peca'].split(',')[0] not in t + '\n'.join(L) and '?' in t, (L, t))
    # quem passa com a peça aprende
    ess = r['ess'][0]; E, eu = PO.mundo(); roupa = PO.roupa(E, eu, ess); F._chega(E, eu, lid, dict(estrada=lid, feitos=0, longe=3)); estado.grava(E); E = estado.carrega()
    diz('quem passou com a peça fica sabendo dela', bool(E['gente'][eu]['marca'].get('caderno', {}).get(f'hab/passo-{k}')))


# ---------- 6. a lista: a página de cada coisa se aprende ----------
def paginas():
    """de cada essência há metal que se acha, e a peça dela fala em cada uso; cada dobro de coro, cada conjunto e cada comando têm porta"""
    ruins = []
    for e in TE.E:
        ms = [k for k, m in TM.MATERIAL.items() if m['essencia'] == e and m['base'] == 'metal' and (m['onde'] or m['de'] or m['so_ele'])]
        if not ms: ruins.append((e, 'sem matéria')); continue
        outra = next(k for k, m in TM.MATERIAL.items() if m['essencia'] not in (e, ES.oposta(e)) and m['essencia'] not in ES.vizinhas(e))
        for tipo, uso in (('armadura', 'veste'), ('foco', 'foco'), ('ferramenta', 'ferramenta')):
            for cat, n in ((1, 1), (3, 2), (6, 3)):
                L = ES.da_peca(dict(tipo=tipo, cat=cat, materia_de=ms[0], liga='casa-distante', liga_de=[e, TM.MATERIAL[outra]['essencia']]))
                if (e, n) not in [(a, b) for a, b, _ in L]: ruins.append((e, uso, n, L))
    diz('as 24 essências: há matéria no mundo, e a obra casada leva a peça a cada um dos três níveis, na veste, no foco e na ferramenta', not ruins, ruins[:4])
    # o dobro do coro: cada um dos 24 chega à página, na luta ou no dia
    fonte = open('vestes_coro.py', encoding='utf-8').read()
    ruins = []
    for e in ('peso', 'vida', 'podridão', 'sangue', 'fome', 'mente', 'sombra', 'silêncio'):
        E, eu = PO.mundo(); PO.tres(E, eu, e); ev(E, [['pessoa', eu, 'carga.comida', 'soma', 90]]); p = E['gente'][eu]; q = next((k for k, x in E['gente'].items() if k != eu and x.get('estado') == 'vivo' and x['lugar'] == p['lugar']), None)
        try:
            if e in ('vida', 'fome'): (ev(E, [['pessoa', eu, 'fome', 'soma', 6]]), ato.comer(E, eu, True))
            elif e in ('podridão', 'sangue'): ato.passa(E, eu, 6 * 5, 'servico', esforco='nada', dorme=None, texto='o tempo passa', para=False)
            elif e == 'peso':
                import viagem, regiao; estado.grava(E); d = regiao.estradas(E, p['lugar'], True)[0][1]; calado(viagem.main, ['ir', d, 'sozinho'])
                for _ in range(8):
                    try: calado(viagem.main, ['segue'])
                    except SystemExit: break
                E = estado.carrega()
            elif e in ('sombra', 'silêncio'):
                E['gente'][q].setdefault('memoria', []).append(dict(dia=1, de=eu, o_que='o conhece', peso=1)); G.junta('fala.depois', E, eu, q, False, 'firme')
            else:
                arq = abre(E, eu, inimigos=(dict(nome='Rui', nivel=1, molde='guerreiro'),), aliados=(), inicio='colado'); S = le(arq); m = meu(S); r_ = next(o for o in S['L'] if o['lado'] == 'B'); r_['pv'] = 1; m['pv'] *= 5; m['pvmax'] *= 5
                escreve(arq, S)
                for _ in range(6):
                    S = le(arq)
                    if S.get('fim'): break
                    roda(arq, [f"{m['nome']}: atacar Rui"])
                E = estado.carrega()
        except SystemExit as x: ruins.append((e, str(x.code)[:200])); continue
        if not (E['gente'][eu].get('marca') or {}).get('caderno', {}).get(f'comb/coro-{e}'): ruins.append(e)
    diz('o que cada coro cobra fora da luta vira página quando cobra', not ruins, ruins)
    orfaos = [s for t in TC.DIZ.values() for s, *_ in t['sinais'] if not re.search(rf"'{s}'", fonte)]; mudas = [t for t in TC.DIZ if not re.search(rf"'{t}'", fonte)]
    diz('todo sinal e toda terra da tabela do que a roupa diz têm quem os ponha', not orfaos and not mudas, (orfaos, mudas))
    coms = set(TP.PALAVRAS['vestes']); faz = {n for m in (V, C, F) for n in dir(m) if n.startswith('c_')}
    diz('todo comando da tabela de palavras existe, e todo comando está nela', {f'c_{x}' for x in coms} == faz, coms ^ {x[2:] for x in faz})
    tudo = [(a, t) for a in ('vestes.py', 'vestes_coro.py', 'vestes_foco.py', 'tabelas_vestes.py', 'tabelas_vestes_coro.py', 'tabelas_vestes_foco.py', 'tabelas_palavras.py') for t in [open(a, encoding='utf-8').read()]] + [(a, open(f'projeto/etapa_variedade/{a}', encoding='utf-8').read()) for a in ('regras/06_equipamentos.md', 'regras/06_equipamentos_coro.md', 'regras/06_foco_ferramenta_passos.md', 'areas/06_equipamentos.md', 'areas/06_SO_O_MESTRE.md')]
    diz('o que saiu da tabela não sobra em texto nenhum', not [a for a, t in tudo if re.search(r'[Dd]uas [Cc]aras|duascaras|vira capa', t)], [a for a, t in tudo if re.search(r'[Dd]uas [Cc]aras|duascaras|vira capa', t)])


def portugues():
    ruins = []
    for e in TF.FOCO:
        for n in (1, 2, 3):
            for t in (F.texto(e, n), V.texto_uso(e, 'veste', n) or ''):
                if re.search(r'\bda (fechar|abrir|acabar)\b|quando você (encharcado|preso|ferido|molhado|caído)|menos quando (encharcado|ferido)|\b(quando|se) (o|a) \w+ (encharcad|ferid|pres)[oa]\b|  ', t): ruins.append((e, n, t))
    diz('as frases do foco e da veste estão em português', not ruins, ruins)


# ---------- 7. a varredura ----------
def nomes():
    """nenhum nome que não exista (symtable: o global lido e nunca posto)"""
    import builtins, symtable; ruins = []
    for a in ('vestes.py', 'vestes_coro.py', 'vestes_foco.py', 'tabelas_vestes.py', 'tabelas_vestes_coro.py', 'tabelas_vestes_foco.py', 'provas_vestes_alcance.py'):
        t = symtable.symtable(open(a, encoding='utf-8').read(), a, 'exec'); tem = {s.get_name() for s in t.get_symbols() if s.is_assigned() or s.is_imported() or s.is_namespace()} | set(dir(builtins)) | {'__file__', '__name__', '__doc__'}

        def desce(x):
            for s in x.get_symbols():
                if s.is_global() and s.is_referenced() and s.get_name() not in tem and not s.is_assigned(): ruins.append((a, x.get_name(), s.get_name()))
            for y in x.get_children(): desce(y)
        desce(t)
    diz('nenhum nome que não exista', not ruins, ruins[:6])


def varredura(n=90, dias=0):
    """comandos de verdade, gravando, em lugares, prisões e missões, sozinho e acompanhado: nada quebra, nenhum campo é recusado, a prata não muda, e o que gasta avisou no comando de antes"""
    import tramas, viagem; R = random.Random(9 + dias); E, eu = PO.mundo(11); ruins = []; feitos = {}
    for e, uso in (('vida', 'coro'), ('peso', 'coro'), ('elo', 'coro'), ('mente', 'coro'), ('raio', 'foco'), ('passagem', 'foco'), ('fogo', 'veste'), ('passagem', 'veste')): PO.PECA[uso](E, eu, e, 2 if uso == 'coro' else 5)
    ev(E, [['item', i, 'uso', 'poe', None] for i, x in E['itens']['itens'].items() if x.get('dono') == eu and 'prova' in x['nome'] and x.get('uso')])
    for k, c in TC.CORTES.items(): da(E, eu, 'armadura', 1, None, nome=f'peça {k}', material='couro', cobre=[c['parte']] if c['parte'] else [], corte=k)
    for x in ('luz', 'vida', 'fome', 'sangue', 'tempo'): da(E, eu, 'ferramenta', 5, None, nome=f'martelo de {x}', forma='martelo', oficio='forja', nucleo_essencia=x, nucleo_de='prova')
    ev(E, [['pessoa', eu, 'maestria.couro', 'poe', 6], ['pessoa', eu, 'maestria.forja', 'poe', 6], ['pessoa', eu, 'carga.couro:1', 'soma', 30], ['pessoa', eu, 'carga.sal', 'soma', 5]]); estado.grava(E)
    E = estado.carrega(); prata = oficio.prata_do_mundo(E); d0 = E['relogio']['dia']; pops = [k for k, l in E['lugares'].items() if l.get('pop')]; ermos = [k for k, l in E['lugares'].items() if not l.get('pop')]; avisou = set()
    for i in range(n):
        E = estado.carrega(); p = E['gente'][eu]
        if p['estado'] != 'vivo': ruins.append(('morreu', i)); break
        if E['turno'].get('lutas') and any(not l['fim'] for l in E['turno']['lutas']): ato.luta_larga(E, next(l['arq'] for l in E['turno']['lutas'] if not l['fim']), 'prova'); estado.grava(E)
        meus = [k for k, x in E['itens']['itens'].items() if x.get('dono') == eu]; aqui = [k for k, x in E['gente'].items() if k != eu and x['estado'] == 'vivo' and estado.onde(E, k) == estado.onde(E, eu)]; q = R.choice(aqui) if aqui else 'ninguém'
        com = f'com={q}' if aqui and R.random() < .3 else None; quem = [f'quem={q}'] if aqui and R.random() < .1 else []; obra = next(iter(oficio.obras_de(E, eu)), 'o1')
        c = R.choice([['veste'] + quem, ['fala', R.choice(meus), R.choice(('baixo', 'alto'))], ['amanhece', R.choice(meus)], ['atravessa'], ['coro'], ['coro', R.choice(['elo', 'mente', 'peso']), E['gente'][q]['nome'] if aqui else 'X'], ['escuta'], ['corta'], ['corta', obra, R.choice([*TC.CORTES, 'xx'])],
                      ['aprende'], ['aprende', R.choice([*TC.CORTES, 'xx'])] + R.choice([[], ['servico'], [f'de={q}']]), ['cobre', R.choice(meus)], ['cobre', R.choice([k for k in meus if E['itens']['itens'][k].get('corte')])], ['cobre', 'nada'], ['brasao', R.choice(meus), 'Belogar'], ['caminho', R.choice(pops + ermos)] + ([com] if com else []),
                      ['caminho', R.choice(ermos), f'pergunta={q}'], ['lavra', R.choice(['luz', 'vida', 'fome', 'sangue', 'tempo']), R.choice(meus + [obra])], ['come', R.choice(meus)], ['entrega', 'comida', q], ['guarda'], ['marca'], ['abre'] + ([com] if com else []), 'troca', 'lugar', 'obra', 'prende', 'solta', 'missao'] + (['dia'] * 3 if dias else []))
        v0 = json.dumps([p['moedas'], p.get('carga'), p.get('pv'), sorted(meus)]); nome = c if isinstance(c, str) else c[0]
        try:
            if c == 'troca':
                quero = R.choice(['vida', 'peso', 'elo', 'mente', 'raio', 'passagem', 'fogo', 'martelo']); ef = [['item', k, 'uso', 'poe', None] for k in meus if E['itens']['itens'][k].get('uso') and ('prova' in E['itens']['itens'][k]['nome'] or 'martelo de' in E['itens']['itens'][k]['nome'] or 'peça' in E['itens']['itens'][k]['nome'])]; ev(E, ef); ja = set()
                for k in meus:
                    x = E['itens']['itens'][k]; u = {'amuleto': 'pescoco', 'foco': 'foco', 'armadura': 'veste'}.get(x['tipo']); part = tuple(x.get('cobre') or [x['tipo']])
                    if x.get('corte') and TC.CORTES[x['corte']]['tipo'] == 'por_cima' or u is None or part in ja: continue
                    if quero in (x.get('liga_de') or []) + [x.get('nucleo_essencia')] or x.get('corte') and R.random() < .3 and part != ('tronco',): ev(E, [['item', k, 'uso', 'poe', u]]); ja.add(part)
                estado.grava(E)
            elif c == 'lugar': ev(E, [['pessoa', eu, 'lugar', 'poe', R.choice(pops)]]); G.junta('viagem.chega', E, eu); estado.grava(E)
            elif c == 'obra': c = 'obra'; descansa(eu); forja('forjar', 'armadura', 'couro', 'Incomum', 'x', f"cobre={R.choice(['braços', 'pernas', 'cabeça', 'tronco'])}", 'blocos=0') if not oficio.obras_de(E, eu) else forja('continua')
            elif c == 'prende':
                try: calado(tramas.main, ['preso', eu, 'por=' + R.choice(['cela', 'bando']), f'onde={p["lugar"]}'])
                except SystemExit: pass
            elif c == 'solta': ev(E, [['pessoa', eu, 'marca.cativo', 'poe', None], ['pessoa', eu, 'marca.cela', 'poe', None], ['pessoa', eu, 'marca.detido', 'poe', None]]); estado.grava(E)
            elif c == 'missao': E['mundo'].get('missoes') and G.junta('missao.trama', E, next(iter(E['mundo']['missoes'].values())))
            elif c == 'dia':
                descansa(eu); E = estado.carrega(); pv = estado.pv_max(E['gente'][eu]); pv = pv - E['gente'][eu].get('pv', pv); pv and ev(E, [['pessoa', eu, 'pv', 'soma', pv]]); dorme = R.random() < .5; ato.passa(E, eu, R.randint(6, 40), 'servico', esforco='nada', dorme=dorme or None, texto='o tempo passa', para=False); estado.grava(E)
            else:
                ok, t = cmd(*c); feitos['recusa' if not ok else 'aceita'] = feitos.get('recusa' if not ok else 'aceita', 0) + 1
                if not t: ruins.append((c, 'sem texto'))
                E = estado.carrega(); p = E['gente'][eu]; v1 = json.dumps([p['moedas'], p.get('carga'), p.get('pv'), sorted(k for k, x in E['itens']['itens'].items() if x.get('dono') == eu)])
                if v1 != v0 and nome in ('aprende', 'lavra', 'come', 'atravessa', 'fala', 'corta', 'veste', 'caminho', 'cobre') and 'sim' not in c and estado.agora(E) == estado.agora(estado.carrega()) and nome not in ('caminho', 'aprende'): ruins.append((c, 'gastou sem o `sim`', v0[:80], v1[:80]))
                if ok and nome in ('aprende', 'lavra', 'come', 'atravessa') and 'sim' in t: cmd(*c, 'sim')
        except SystemExit as x: feitos['recusa'] = feitos.get('recusa', 0) + 1
        except Exception as x: ruins.append((c, repr(x), traceback.format_exc().splitlines()[-3].strip())); break
        feitos[nome] = feitos.get(nome, 0) + 1
        if i % 12 == 0:
            E = estado.carrega(); v = estado.valida(E)
            if v: ruins.append((c, v[:2])); break
    E = estado.carrega(); v = estado.valida(E); passou = E['relogio']['dia'] - d0
    if v: ruins.append(v[:3])
    if not dias and abs(oficio.prata_do_mundo(E) - prata) > 1e-6: ruins.append(('prata', prata, oficio.prata_do_mundo(E)))      # (com os dias, o próprio mundo cunha e gasta)
    diz(f'{n} comandos de verdade, {passou} dias: nada quebra, nenhum campo recusado, a prata do mundo não muda e nada gasta sem aviso', not ruins and passou >= dias, (ruins[:4], feitos)); print('   ', feitos)


# ---------- 5. nada nasce com efeito que não age: todo lugar do corpo × todo efeito que se sorteia ----------
def _obra(eu, quem, k, cat):
    """uma obra de armadura de couro, com o corte `k` (ou nenhum), do começo ao fim, por quem for. Devolve (a peça, o texto do remate)"""
    c = TC.CORTES.get(k); cobre = (c or {}).get('parte') or 'tronco'
    poe(*[['pessoa', quem, x, 'poe', v] for x, v in (('maestria.couro', 6), ('carga.couro:0', 30), ('carga.couro:1', 30), ('carga.couro:2', 30), ('cansaco', 0), ('sono', 0), ('fome', 0))]); E = estado.carrega()
    antes = set(E['itens']['itens']); quieto = lambda fn, *a, **m: calado(fn, E, quem, *a, **m)
    quieto(oficio.forjar, itens_molde(cat, cobre), 0); o = next(x for x in E['itens']['obras'].values() if x['quem'] == quem)
    if k: o['corte'] = k      # (o jogador, por `corta`: ver cortes(); aqui, a mesma obra na mão de quem for)
    o['blocos'] = o['pede']; r = oficio.continua(E, quem, o['id']); novo = [i for i in E['itens']['itens'] if i not in antes]
    return E, (E['itens']['itens'][novo[0]] if novo else None), r['texto']


def itens_molde(cat, cobre): return dict(tipo='armadura', cat=cat, nome=oficio.molde('armadura', cat, material='couro', cobre=[cobre])['nome'], material='couro', cobre=[cobre])


def matriz():
    import pessoas, tabelas as T, tabelas_efeitos as TEF
    E, eu = PO.mundo(); ruins = []; n = 0; It = E['itens']['itens']; PARTE = dict(cabeça=None, tronco=None, braços=None, pernas=None)
    lugares = [(x, 'armadura', 'veste', dict(material=m, cobre=[x])) for x in PARTE for m in ('couro', 'malha', 'placa')] + [(f'{k} ({c["parte"] or "por cima"})', 'armadura', 'veste' if c['parte'] else None, dict(material='couro', cobre=[c['parte']] if c['parte'] else [], corte=k)) for k, c in TC.CORTES.items()]
    lugares += [('escudo', 'escudo', 'escudo', {}), ('pescoço', 'amuleto', 'pescoco', {}), ('foco', 'foco', 'foco', dict(forma='cajado'))] + [(f'mão ({x})', 'arma', 'arma', dict(familia=x)) for x in T.FAMILIAS]
    for lugar, tipo, uso, mais in lugares:
        for cat in range(0, 6) if LONGA else (0, 3, 5):
            it = dict(itens.item(tipo, cat, 'peça', efeitos=[], **mais), dono=eu, uso=uso, id='i9999', efeitos_livres=1); cabem = oficio.efeitos_que_cabem(it)
            if TC.sem_efeito(mais) != (not cabem): ruins.append((lugar, cat, 'cabe', cabem))
            for i, x in It.items():
                if x.get('dono') == eu: x['uso'] = None
            it['sob_medida'] = None; It['i9999'] = it
            if uso == 'escudo': It['i9998'] = dict(itens.item('arma', 0, 'espada', familia='espada'), dono=eu, uso='arma', id='i9998')
            for k in cabem:
                n += 1; it['efeitos'] = [dict(chave=k, **({'contra': 'bicho'} if k == 'cacadora' else {}))]; f = pessoas.ficha(estado.lutador(E, eu)); a = f.get('arma') or {}
                age = k in (a.get('efeitos') or {}) if uso == 'arma' else any(k in s['efeitos'] for s in f['fontes'])
                if not age: ruins.append((lugar, cat, k))
            It.pop('i9998', None); It.pop('i9999')
    diz(f'{len(lugares)} lugares, {6 if LONGA else 3} categorias, {n} pares: todo efeito que cabe chega à ficha de quem veste; na de por cima, nenhum cabe', not ruins and n > (3000 if LONGA else 1000), (n, ruins[:12]))
    # o que nasce de verdade, com o dado alto (muitos efeitos), na mão do jogador e na do mundo
    ruins = []; com = 0; saiu = {}
    for quem_e in ('jogador', 'mundo'):
        for k in ('legua', 'avental', 'fole', None):
            for cat in (0, 2) if LONGA else (2,):
                E, eu = raiz(); lid = next(l for l in E['lugares'] if E['lugares'][l].get('pop') and oficio.banca(E, l, 'couro') is not None); ev(E, [['mundo', 'oculto', oficio.SORTEIO, 'poe', 1]]); estado.grava(E)
                quem = eu if quem_e == 'jogador' else next(q for q, p in E['gente'].items() if q != eu and p.get('estado') == 'vivo' and p.get('papel') in ('ferreiro', 'coureiro') and p['lugar'] in E['lugares'] and oficio.banca(E, p['lugar'], 'couro') is not None)
                if quem == eu: vai(eu, lid)
                era = secrets.randbelow; secrets.randbelow = lambda n: n - 1 - _R.randrange(max(1, n // 6))
                try: E, it, t = _obra(eu, quem, k, cat)
                finally: secrets.randbelow = era
                if it is None: ruins.append((quem_e, k, cat, 'a obra se perdeu', t[:200])); continue
                fx = it.get('efeitos') or []; saiu[quem_e, k, cat] = (it['cat'], len(fx)); cima = k in ('legua', 'avental')
                if cima and (fx or it.get('efeitos_livres') or it.get('cheios_livres') or 'por escolher' in t or 'o fogo deu' in t or 'cheio' in t): ruins.append((quem_e, k, cat, fx, t))
                if not cima: com += bool(fx)
                v = estado.valida(E)
                if v: ruins.append((quem_e, k, v[:2]))
                if cima and ('Proteção' in itens.janela(it) or 'não leva efeito' not in itens.janela(it)): ruins.append((k, 'a janela', itens.janela(it)))
                if cima:      # e depois de nascida: nem o comando, nem outro caminho lhe dá efeito
                    i = it['id'] if it.get('id') else next(q for q, x in E['itens']['itens'].items() if x is it)
                    for ef in ([['item', i, 'efeitos_livres', 'soma', 1]], [['item', i, 'efeito', 'junta', dict(chave='couraca')]]):
                        try: ev(E, ef); ruins.append((k, 'aceitou', ef))
                        except SystemExit: pass
    diz('a peça de por cima nasce sem efeito e nada diz que o teria, feita por quem joga ou pelo mundo; as outras seguem nascendo com o sorteado', not ruins and com >= (6 if LONGA else 3), (com, ruins[:4], saiu))


# ---------- 6. nada se perde calado; o que se escreve se digita ----------
def leves():
    # a lição paga de um corte não se perde quando se começa outro
    E, eu = raiz(); a, b = [k for k, c in TC.CORTES.items() if not c['copia']][:2]; q = next(q for q, p in E['gente'].items() if q != eu and p.get('estado') == 'vivo' and p.get('papel') in ('ferreiro', 'coureiro') and p.get('lugar') in E['lugares'])
    rico = max((x for x in E['gente'] if x != eu), key=lambda x: E['gente'][x]['moedas']); poe(['pessoa', q, 'marca.vs_ensina', 'poe', [a, b]], ['pessoa', eu, 'lugar', 'poe', E['gente'][q]['lugar']], ['pessoa', rico, 'moedas', 'soma', -60], ['pessoa', eu, 'moedas', 'soma', 60])
    _, t0 = cmd('aprende', a); diz('o preço da lição diz a mão que o corte pede e a que ele tem', re.search(r'pede mão 2 .*couro \d.*forja \d', t0), t0)
    for k in (a, b): descansa(eu); poe(['pessoa', eu, 'marca.vs_aula', 'poe', {**((estado.carrega()['gente'][eu]['marca'].get('vs_aula')) or {}), k: dict(licao=1, serv=0)}])
    E = estado.carrega(); prata = E['gente'][eu]['moedas']; r = []
    for k in (b, a):
        descansa(eu); _, t = cmd('aprende', k); r.append('Pede 1 bloco ' in t); ok, t = cmd('aprende', k, 'sim'); r.append(ok and 'aprendeu' in t)
        if k == b: r.append(estado.carrega()['gente'][eu]['marca'].get('vs_aula') == {a: dict(licao=1, serv=0)})
    diz('duas lições começadas: cada uma guarda a sua conta, e retoma de onde parou', all(r) and not estado.carrega()['gente'][eu]['marca'].get('vs_aula'), (r, t))
    # o corte se desfaz antes do primeiro bloco, e a obra que já leva o que se perderia não o aceita
    E = estado.carrega(); vai(eu, next(l for l in E['lugares'] if E['lugares'][l].get('pop') and oficio.banca(E, l, 'couro') is not None)); poe(['pessoa', eu, 'carga.couro:1', 'poe', 20]); forja('forjar', 'armadura', 'couro', 'Incomum', 'x', 'cobre=pernas', 'blocos=0'); oid = next(iter(oficio.obras_de(estado.carrega(), eu)))
    ok, t = cmd('corta', oid, 'legua'); diz('com a mão curta, a recusa diz as duas mãos, e nada muda', not ok and 'mão 2' in t and 'Nada mudou' in t, t); poe(['pessoa', eu, 'maestria.couro', 'poe', 6])
    ok, t = cmd('corta', oid, 'legua'); ok2, _ = cmd('corta', oid, 'nada'); diz('ao cortar, diz que não leva efeito nem melhora com a matéria, e `nada` desfaz', ok and ok2 and TC.SEM_EFEITO in t and not oficio.obras_de(estado.carrega(), eu)[oid].get('corte'), t)
    E = estado.carrega(); E['itens']['obras'][oid]['molde'] = 'couraca'; estado.grava(E); ok, t = cmd('corta', oid, 'legua'); diz('a obra com efeito já escolhido não vai por cima', not ok and 'se perderia' in t, t)
    # a Seiva tira só o que o outro recebe
    ruins = []
    for falta in (2, 5, 999):
        E, eu = PO.mundo(); PO.tres(E, eu, 'vida'); arq = abre(E, eu, inicio='colado'); S = le(arq); m = meu(S); bia = next(f for f in S['L'] if f['lado'] == 'A' and f is not m); bia['x'] = m['x']; m.setdefault('vs_sabe_coro', []).append('vida')
        bia['pv'] = max(1, bia['pvmax'] - falta); p0, b0 = m['pv'], bia['pv']; porque, p = C._conta(S, m, [bia['nome']])
        if porque: ruins.append((falta, porque)); continue
        C.faz(S, m, 'coro', [bia['nome']])
        if p0 - m['pv'] != bia['pv'] - b0 or bia['pv'] <= b0: ruins.append((falta, p0 - m['pv'], bia['pv'] - b0))
    diz('a Seiva Dividida: o que sai de um é o que entra no outro', not ruins, ruins)
    # o texto ao lado da ordem não traz molde que ninguém digita; no caderno, a ordem é a inteira
    ruins = []; molde = re.compile(r'`[^`]*\b(NOME|ALIADO|INIMIGO|FEITIÇO|DE e PARA)\b[^`]*`')
    for t in [F.texto(e, k) for e in TF.FOCO for k in (1, 2, 3)] + [TC.dito(x['regra'], 2) for x in TC.COROS.values()] + [TV.VESTE[e][k] for e in TV.VESTE for k in (1, 2, 3)]:
        if molde.search(TF.na_luta(t)): ruins.append(('luta', TF.na_luta(t)[:120]))
        for x in re.findall(r'`([^`]+)`', t):
            v = x.split()[0]
            if v == 'coro' or any(x.startswith(y) for y in TF.VERBOS): ruins.append(('caderno', x))
    diz('na luta, nenhuma explicação traz molde de ordem; no caderno, toda ordem vem com `chamar`', not ruins, ruins[:6])
    # quem não tem as três, a voz, a pessoa
    E, eu = PO.mundo(); arq = abre(E, eu, inicio='colado'); nm = meu(le(arq))['nome']; r = {}
    for v in ('coro', 'chamar coro', 'baixar fogo', 'baixar gelo'):
        try: roda(arq, [f'{nm}: {v}']); r[v] = 'aceita'
        except SystemExit as x: r[v] = str(x.code)
    diz('sem a peça, `coro` e `baixar` respondem que nada no que ele leva responde', all('responde a isso' in x and 'Nada mudou' in x and 'as três' not in x for x in r.values()), r)
    E = estado.carrega(); lid = next(iter(E['lugares'])); a = cmd('caminho', lid, 'com=naoexiste'); diz('caminho com quem não existe: recusa', not a[0] and 'naoexiste' in a[1], a)
    diz('a Manga diz "o próximo bote", que é o que faz', 'próximo bote' in TC.CORTES['morder']['faz'] and 'primeiro' not in TC.CORTES['morder']['faz'])


if __name__ == '__main__':
    provas = (matriz, segredo, segredo_na_luta, varredura) if LONGA else (nomes, cortes, desconhecido, matriz, leves, promessas, recusas, segredo, segredo_na_luta, caminho, paginas, portugues, varredura)
    so = [a for a in sys.argv[1:] if a != 'longa']
    for fn in [f for f in provas if not so or f.__name__ in so]:
        t = time.process_time(); print(fn.__name__)
        try: fn(*((700, 85) if LONGA and fn is varredura else ()))
        except (Exception, SystemExit): traceback.print_exc(); diz(fn.__name__ + ' quebrou', False)
        print(f'   ({time.process_time() - t:.0f} s de processador)', flush=True)
    print(f'{len(RUINS)} falhas · {time.process_time():.0f} s de processador, {time.time() - T0:.0f} s de relógio'); sys.exit(1 if RUINS else 0)
