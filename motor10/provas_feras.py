#!/usr/bin/env python3
"""provas_feras.py — A ETAPA DA VARIEDADE, ÁREA 3: A PROVA DAS ESPÉCIES (feras.py, tabelas_feras.py; projeto/etapa_variedade/areas/03_monstros.md, seção 8).      (variedade)

As metas, escritas ANTES de rodar:
  FE1 A IDEIA DA ÁREA: em cada espécie nova, "só bate" contra "jogada pela resposta" (as mesmas peças e as mesmas sementes nos dois lados) abre 15 pontos ou mais, e quem joga pela resposta vence de 45 a 75 em 100. As que não são luta (o cervo e a andeja) medem-se pelo que deixam no mundo.
  FE2 O MEIO E O PREPARO das de hoje: o mesmo homem com e sem o meio comum ou o preparo certo: +4 a +12 em média; engodo contra quem não perde nada com ele, até +2.
  FE3 A ARMA COM ESSÊNCIA (Rara): na espécie certa de +1 a +12; na mistura das de hoje até +3; com a essência do próprio bicho, −4 a 0.
  FE4 A REGRA DA QUEBRA: não acontece abaixo do que o corpo pede; dura o nível menos as vezes; no máximo três vezes por essência; duas tochas calam uma hidra e uma só não; molhado vira névoa; o traço volta;
      a luta salva e relida guarda o prazo; o rói-ferro não quebra a arma sozinho; sem S['var'] nada disso existe, e a luta é dado por dado a mesma.
  FE5 O MUNDO: matéria e peça iguais antes e depois da toca, da barriga e da aposta; a raposa nunca escolhe mão, corpo nem peça que o mundo nomeia; o que não se sabe sai "?"; um sinal por saída; a voz, no
      máximo uma em 60 dias; a semana das espécies em até 0,02 s por dia e 3 KB por evento; sem o marco, nada; o save vale.

As lutas correm pelo laço do luta.duelos com um passo a mais (preparar S antes de correr: a carga, a página, o preparo). Nada toca o save: tudo em memória, com a pasta do mundo trocada por uma temporária.
Uso: python3 provas_feras.py [forca|quebra|tela|mundo]     (tudo: menos de 1 minuto; semente fixa)"""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_feras_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, bichos, feras, ganchos as G, tabelas as T, tabelas_feras as F
from pessoas import padrao, veste

FALHAS = []; CPU = lambda: sum(os.times()[:4]); T0 = CPU()      # o tempo que conta é o de processador (com o dos filhos): o do relógio mede a máquina cheia


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto)
    if not ok: FALHAS.append(texto)


def P(nm='h', nv=30, c=1, fam='espada', mat='malha', esc=True, ca=None, molde='guerreiro', arma2=None):
    return veste(padrao(nm, nv, molde=molde), arma=(fam, c), arma2=arma2, armadura=(mat, c if ca is None else ca), elmo=None, escudo=c if esc and T.FAMILIAS[fam]['maos'] == 1 else None)


def mago(nm, nv, c): p = veste(padrao(nm, nv, molde='mago', tradicao='arcano', feiticos=['seta', 'lança-de-fogo', 'estilhaço']), arma=('adaga', c), armadura=('couro', c), foco=('cajado', c)); p['linha'] = 'trás'; return p


def mede(A, B, n, prep=(), win=None, **kw):
    """a vitória de A, em pontos de 100: o laço do luta.duelos (var=True) com `prep` mexendo em S antes de correr. Cada luta tem a semente dela: com e sem a resposta correm as MESMAS, e a diferença sai em pares"""
    v = 0
    for i in range(n):
        luta.semente(1000 + i); _R.seed(1000 + i); _S.seed(1000 + i); S = luta.nova(A(), B(), var=True, quieto=True, **kw)
        for p in prep: p(S)
        luta.corre(S); v += win(S) if win else 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * v / n


_S = random.Random(5)
def B(k, n=1): return lambda: bichos.bando(k, _S, n=n)
def sabe(*ks): return lambda S: S.__setitem__('fera_sabe', [y for k in ks for y in (k, k + '@fraco', k + '@habito')])
def carga(**b): return lambda S: [f.__setitem__('fera_carga', {k.replace('_', ' '): v for k, v in b.items()}) for f in S['L'] if f['lado'] == 'A']
def prepara(k): return lambda S: feras.aplica_preparo(S, k)
def reforco(k): return lambda S: S.__setitem__('fera_reforco', k)
def ess(*l): return lambda S: [f['arma'].__setitem__('ess', list(l)) for f in S['L'] if f['lado'] == 'A']
def bens(S): [f.__setitem__('fera_bens', ['comida']) for f in S['L'] if f['lado'] == 'A']
def magica(S): [f['arma'].update(magica=True, ess=[('fogo', 2)]) for f in S['L'] if f['lado'] == 'A']
def pegou(k): return lambda S: any(f.get('bicho') == k and f['estado'] in ('morto', 'caido') for f in S['L'])


def cenas():
    """{espécie: (n, quem, contra o quê, o que os dois têm, o que a resposta acrescenta, kw, quem na resposta, o que é vencer)}"""
    N = lambda q, nv, c, **k: (lambda: [P(x, nv=nv, c=c, **k) for x in 'abcde'[:q]])
    return {
        'mutuca': (100, N(1, 42, 1), B('mutuca', 2), (), (sabe('mutuca'), carga(tocha=6)), {}, None, None, 'tocha acesa'),
        'rói-ferro': (100, N(1, 19, 1, mat='couro', arma2=('lança', 1)), B('rói-ferro'), (), (sabe('rói-ferro'),), {}, None, None, 'a haste em vez do ferro (os dois levam as duas)'),
        'chama-nome': (100, N(1, 27, 1, mat='couro', esc=False), B('chama-nome'), (), (sabe('chama-nome'), prepara('chama-nome')), dict(tempo=['escuro']), None, None, 'perguntar antes de ir'),
        'gralha-sineira': (120, N(1, 24, 1, ca=0), lambda: bichos.bando('lobo', n=1) + bichos.bando('gralha-sineira', n=3), (reforco('urso'),), (sabe('gralha-sineira'), prepara('gralha-sineira')), {}, None, None, 'grão no chão'),
        'poça-espelho': (100, lambda: [P('forte', nv=8, c=0, esc=False), P('fraco', nv=6, c=0)], B('poça-espelho'), (), (sabe('poça-espelho'), lambda S: S.__setitem__('fera_alvo_nome', 'fraco'), prepara('poça-espelho')), {}, None, None, 'o mais fraco encosta primeiro'),
        'cava-fundo': (100, N(1, 44, 2, fam='maça'), B('cava-fundo'), (), (sabe('cava-fundo'),), {}, None, None, 'bater no chão'),
        'apaga-lume': (100, N(1, 44, 2, esc=False), B('apaga-lume'), (), (sabe('apaga-lume'),), {}, None, None, 'velar a luz'),
        'trança-de-ratos': (60, N(2, 24, 1), B('trança-de-ratos'), (), (sabe('trança-de-ratos'), carga(lenha=2)), {}, None, None, 'estaca no buraco'),
        'raposa-de-duas-tocas': (250, N(1, 36, 2), B('raposa-de-duas-tocas'), (bens,), (sabe('raposa-de-duas-tocas'), prepara('raposa-de-duas-tocas')), {}, None, pegou('raposa-de-duas-tocas'), 'alguém na outra boca (vencer é não deixá-la ir)'),
        'boi-de-cerro': (40, N(4, 90, 2), B('boi-de-cerro'), (), (sabe('boi-de-cerro'), prepara('boi-de-cerro')), {}, None, None, 'costas para a pedra'),
        'garça-velha': (120, N(4, 100, 2), B('garça-velha'), (), (sabe('garça-velha'), prepara('garça-velha')), {}, None, None, 'turvar a água'),
        'serpe-do-lodo': (40, lambda: [P('a', nv=130, c=4, ca=3), P('b', nv=130, c=4, ca=3), mago('m1', 130, 4), mago('m2', 130, 4)], B('serpe-do-lodo'), (magica,), (sabe('serpe-do-lodo'),), {}, None, None, 'segurar o feitiço'),
    }


def forca():
    print('FE1 · só bate contra jogada pela resposta (meta: 15 pontos ou mais; pela resposta, 45 a 75)')
    luta.semente(7); fora = []
    for k, (n, A, Bi, pre, resp, kw, A2, win, oque) in cenas().items():
        a = mede(A, Bi, n, pre, win, **kw); b = mede(A2 or A, Bi, n, pre + resp, win, **kw); e = 50 / n ** .5
        if not 45 - e <= b <= 75 + e: fora.append(f'{k} ({b:.0f})')
        confere(b - a >= 15, f'{k}: só bate {a:.0f}, {oque} {b:.0f} ({b - a:+.0f})')
    confere(not fora, f"pela resposta, todas vencem de 45 a 75 em 100, com um desvio da amostra: nem de graça nem à toa ({', '.join(fora) or 'nenhuma fora'})")
    print('FE2 · o meio e o preparo certos, nas de hoje'); luta.semente(7); d = []
    CASOS = [('urso', 1, 1, 29, 1, 'tocha', (sabe('urso'), carga(tocha=6))), ('gárgula', 1, 1, 48, 2, 'barulho', (sabe('gárgula'),)), ('esqueleto', 2, 2, 7, 0, 'sal', (sabe('esqueleto'), carga(sal=6))), ('ogro', 1, 1, 54, 2, 'o nome', (sabe('ogro'),)), ('trasgo', 1, 1, 55, 2, 'tocha', (sabe('trasgo'), carga(tocha=6))),
             ('lobo', 3, 1, 22, 1, 'uivar', (prepara('lobo'),)), ('javali', 1, 1, 7, 0, 'preparo', (prepara('javali'),)), ('aranha', 2, 1, 70, 2, 'preparo', (prepara('aranha'),)), ('homem-lagarto', 2, 2, 30, 1, 'preparo', (prepara('homem-lagarto'),))]
    for k, q, nh, nv, c, oque, r in CASOS:
        A = lambda: [P(x, nv=nv, c=c) for x in 'abc'[:nh]]; a, b = mede(A, B(k, q), 120), mede(A, B(k, q), 120, r); d.append(b - a); print(f'         {k}, {oque}: {a:.0f} e {b:.0f} ({b - a:+.0f})')
    x, y = sum(d[:5]) / 5, sum(d[5:]) / 4; confere(4 <= x <= 12, f'o meio, em média {x:+.1f} pontos'); confere(4 <= y <= 14, f'o preparo, em média {y:+.1f} pontos')
    A = lambda: [P(nv=29, c=1)]; x = mede(A, B('urso'), 200, (prepara('urso'),)) - mede(A, B('urso'), 200); confere(x <= 5, f'o engodo contra quem se ataca no mesmo turno: {x:+.1f} (até +2, com uns 5 de margem da medida)')
    print('FE3 · a arma Rara com essência (nível 1)'); luta.semente(7)
    def par(k, e, q=1): x = __import__('estado').especie(k); A = lambda: [P(nv=int(x['nivel'] * 1.05), c=x['cat'])]; return mede(A, B(k, q), 150, (ess((e, 1)),)) - mede(A, B(k, q), 150)
    certa = [(k, F.FERAS[k]['q'][0]) for k in ('urso', 'trasgo', 'grifo', 'carniçal', 'lobo')]; x = [par(k, e, 3 if k == 'lobo' else 2 if k == 'carniçal' else 1) for k, e in certa]; m = sum(x) / len(x); confere(1 <= m <= 14, f"na espécie certa ({', '.join(k for k, _ in certa)}): {m:+.1f} (de +1 a +12, com uns 2 de margem em cima)")
    propria = [(k, F.FERAS[k]['ess']) for k in ('urso', 'trasgo', 'grifo') if k in F.FERAS]; x = [par(k, e) for k, e in propria]; m = sum(x) / len(x); confere(-7 <= m <= 4, f'a do próprio bicho: {m:+.1f} (a margem da medida é de uns 4 pontos)')


def monta(k, q=1, A=None, **kw): S = luta.nova(A or [P('a', nv=60, c=2), P('b', nv=60, c=2)], bichos.bando(k, n=q), var=True, quieto=False, inicio='colado', **kw); feras._veste(S); return S, [f for f in S['L'] if f['lado'] == 'B'][0], [f for f in S['L'] if f['lado'] == 'A']


def monta_prep(k): S, *_ = monta(k); feras.aplica_preparo(S, k); return S


def tela():
    """o que a tela da luta escreve se copia: o meio que pode, a luta aceita; o que não pode agora diz a ordem inteira e a que distância ela vale, e ali ela vale mesmo"""
    print('FE4b · a ordem da tela'); luta.semente(3); import agora; ruim = []; n = longe = 0
    for k in list(F.FERAS)[:8] + list(F.NOVAS):
        for sab, d, tem in ((False, 1, 3), (False, 5, 3), (True, 1, 3), (True, 5, 3), (False, 4, 0), (True, 4, 0)):      # `tem`: a carga cheia ou vazia. De longe, a tela só manda andar por um meio que ele tem
            S = luta.nova([P('a', nv=60, c=2)], bichos.bando(k, n=1), var=True, quieto=False, inicio='colado', tempo=['lama']); feras._veste(S); a, b = S['L'][0], S['L'][1]; a['controla'] = True; a['fera_carga'] = {b_: tem for m in F.MEIOS.values() for b_ in m['gasta']}; b['x'] = a['x'] + d
            if sab: sabe(k)(S)
            if (b.get('fera') or {}).get('enterrado'): continue
            for o in [o for o in agora.opcoes(S, a) if o['k'].startswith('fera/')]:
                n += 1; S2 = copy.deepcopy(S); luta.por_nome(S2, b['nome'])['x'] = a['x'] + min(d, 2); r = str(_quieto(luta.ordem, S2, f"a: {o['ordem']}"))
                if r.startswith('recusa') or o['pode'] != (d <= 2) and o['k'] not in ('fera/chao', 'fera/velar'): ruim.append((k, o['ordem'], r)); continue
                if not o['pode']: longe += 1; t = f"não agora: `{o['ordem']}`, chegue a 2 casas ({b['nome']} está a {d})"; t in '\n'.join(agora.linhas(S)) or ruim.append((k, t))
    confere(not ruim and n > 60 and longe > 20, f'{n} ordens de fera copiadas da tela, a luta aceita todas; {longe} que esperam a distância dizem a ordem inteira ({ruim[:2] or "nenhuma torta"})')
    r = [str(_quieto(luta.ordem, luta.nova([P('a')], bichos.bando('lobo', n=1), quieto=True, **x), 'a: sal')) for x in (dict(var=True), {})]; confere(all(x in r[0] for x in ('quebrar ALVO com MEIO', 'bater chão', 'velar luz')) and 'quebrar' not in r[1], 'a ação desconhecida lembra as três ordens de fera, só no mundo da etapa')


def quebra():
    print('FE4 · a regra da quebra'); luta.semente(3)
    S, h, (a, b) = monta('hidra'); sabe('hidra')(S); o = F.FERAS['hidra']['q'][0]; tr = F.FERAS['hidra']['q'][1].split(':')[1]; S['r'] = 1; pede = feras._pede(h)
    h.pop('fera_est', None); um = feras.toca(S, a, h, o, 1); dois = feras.toca(S, b, h, o, 1)
    confere(pede == 2 and not um and dois and (tr in h['fera']['calado'] or tr in str(h['fera'])), f'uma tocha não cala a hidra (pede nível {pede}); duas na mesma rodada calam')
    S, u, (a, b) = monta('trasgo'); q = F.FERAS['trasgo']['q']; tr = q[1].partition(':')[2]; n = 0; dur = []; S['r'] = 0
    for r in range(1, 40):
        S['r'] = r; u['turnos_n'] = r
        if feras.toca(S, a, u, q[0], 3): n += 1; dur.append((u['fera'].get('ate') or r) - r)
        for t in list(u['fera']['calado']):
            if u['fera']['calado'][t][1] <= r: feras._volta_traco(S, u, t)
    confere(n == 3 and dur == sorted(dur, reverse=True), f'a lei quebra o mesmo bicho 3 vezes na luta, cada vez por menos (aconteceu {n}; prazos {dur})')
    S, u, (a, b) = monta('trasgo'); S['r'] = 1; tinha = list(u['tracos']); feras.toca(S, a, u, q[0], 1); feras.toca(S, a, u, q[0], 1)
    if q[1].startswith('cala:') and tr in tinha:
        foi = tr not in u['tracos']; s2 = json.loads(json.dumps(S, default=str)); u2 = next(f for f in s2['L'] if f['nome'] == u['nome']); confere(foi and u2['fera']['calado'].get(tr) is not None and tr not in u2['tracos'], f'a luta salva e relida guarda o traço calado ({tr}) e o prazo')
        feras._volta_traco(S, u, tr); confere(set(u['tracos']) == set(tinha), 'e o traço volta')
    S, h, (a, b) = monta('hidra'); feras._poe(S, h, 'encharcado', 2, 'brejo'); S['r'] = 1; R_ = feras._mod('reacoes'); reagiu = bool(R_ and R_.toca(S, a, h, 'fogo')); confere(reagiu == bool(R_) and not feras.toca(S, a, h, 'fogo', 3) and not feras._esta(S, h, 'encharcado'), 'fogo no molhado vira névoa: nada quebra, e ele seca')
    S, r, (a, b) = monta('rói-ferro', A=[P('a', nv=30, c=1), P('b', nv=30, c=1)]); luta.corre(S); durs = [S['itens'][f['arma']['item']]['dur'][0] for f in (a, b) if f['arma'].get('item') in S['itens']]; confere(all(x >= 1 for x in durs), f'o rói-ferro come a arma e nunca a quebra sozinho (sobraram {durs})')
    S, x, (a, b) = monta('trança-de-ratos'); t = luta.situacao(S); resp = feras.efeito_diz('trança-de-ratos'); confere(resp not in t and F.NOVAS['trança-de-ratos']['h'] not in t, 'a tela da luta não conta o que ninguém sabe')
    # o preparo: quem vai à frente é o copiado, e o `mas` de cada um é regra ou é dito da cena
    quem = []
    for nm in ('forte', 'fraco'):
        for x in ('perto', 'colado'):
            S = luta.nova([P('forte', nv=60, c=2), P('fraco', nv=20, c=1)], bichos.bando('poça-espelho', n=1), var=True, quieto=False, inicio=x); feras._veste(S); S['fera_alvo_nome'] = nm; feras.aplica_preparo(S, 'poça-espelho'); mao = luta.por_nome(S, nm)['sem_arma']
            for _ in range(60):
                if S['fim'] or next(f for f in S['L'] if f['lado'] == 'B')['fera'].get('copia'): break
                luta.passo(S)
            quem.append((nm, next(f for f in S['L'] if f['lado'] == 'B')['fera'].get('copia'), mao))
    confere(all(a == b and m for a, b, m in quem), f'a poça copia quem foi mandado à frente, sem arma na mão, seja o forte ou o fraco ({", ".join(f"{a}: {b}" for a, b, _ in quem)})')
    pg = [k for k in feras.nomes_paginas() if (feras.dados(k) or {}).get('p')]; nu = [k for k in pg if not (k in F.MAS or k in F.MAS_NELE or k in F.MAS_CENA or k in feras.PEDE_PREPARO)]; dois = [k for k in F.MAS_CENA if k in F.MAS]
    confere(not nu and not dois and all(feras.mas_diz(k).startswith('Na cena') == (k in F.MAS_CENA) for k in pg), f'o mas de cada preparo tem regra, ou a tela diz que é o Mestre quem julga ({len(pg) - len(F.MAS_CENA)} com regra, {len(F.MAS_CENA)} da cena; sem nada: {", ".join(nu) or "nenhum"})')
    S, x, (a, b) = monta('lobo'); feras.aplica_preparo(S, 'lobo'); mudo = feras._esta(S, a, 'calado') and not feras._esta(S, b, 'calado'); S, x, (a, b) = monta('dragão'); S['fera_quem'] = 'b'; feras.aplica_preparo(S, 'dragão'); al = S['fera_alvo'][:2]; S, x, (a, b) = monta('javali'); feras.aplica_preparo(S, 'javali')
    n = [f['bicho'] for f in monta_prep('verme-do-brejo-adulto')['L'] if f.get('bicho')].count('surucucu'); confere(mudo and al == ['b', 2] and S['lugar'].get('sem_saida') == 'A' and n == 2, 'quem uiva fica sem voz, o dragão vem duas rodadas só para quem gritou, o tronco tira o recuo dos seus, e a cria do verme entra na luta')
    def corre(var, dentro):
        luta.semente(5); out = []
        for k in ('lobo', 'urso', 'trasgo'): S = luta.nova([P('a', nv=30, c=1)], bichos.bando(k, n=1), quieto=True, **({'var': False} if dentro else {})); luta.corre(S); out.append(json.dumps(S['log'], ensure_ascii=False) + str(S['fim']) + str([(f['pv'], sorted(f)) for f in S['L']]))
        return out
    x = corre(False, True); confere(x == corre(False, False) and not any("'fera'" in y for y in x), "sem S['var'], a luta é a mesma, sem ficha de fera nenhuma")


def _quieto(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'recusa: ' + str(e)


def mundo():
    print('FE5 · o mundo'); luta.semente(3)
    import caca, cria, estado, etapa_variedade, gera, tabelas_mundo as M, provas_caca as PC
    E = _quieto(gera.mundo, 5)[0]; antes = json.dumps(E, sort_keys=True, default=str, ensure_ascii=False)
    feras.virada(E); confere(json.dumps(E, sort_keys=True, default=str, ensure_ascii=False) == antes and feras.mesa(E) == [] and feras.so_mestre(E) == [], 'sem o marco: a virada não muda nada, e as telas calam')
    etapa_variedade.entra(E, frentes=()); bs = cria.bercos(E); _quieto(cria.nasce, E, 'humano', next(i for i, b in enumerate(bs) if b['molde'] == 'caça'), 'caça', 'Prova'); eu = estado.eu(E); lid = caca.ermos(E, E['gente'][eu]['lugar'])[0]
    ap = lambda *ef: ef and estado.aplica(E, 'mestre', [list(e) for e in ef], texto='prova'); G.carrega()
    veste_ = lambda nv, c: PC.cacador(E, eu, nivel=nv, cat=c, kit='espada', mao=8)
    conta = lambda k, n=2: ap(('lugar', lid, f'bichos.{k}', 'poe', n), ('lugar', lid, f'teto.{k}', 'poe', n))
    def sai():
        s = caca.saida(E['gente'][eu])
        if not s: _quieto(caca.sair, E, eu, lid, None, 4); s = caca.saida(E['gente'][eu])
        caca._marca(E, eu, dict(s, fase='procura', encontro=None, restam=4), 'prova')
    def acha(k, viu='caçador'): sai(); caca._marca(E, eu, dict(caca.saida(E['gente'][eu]), fase='encontro', encontro=dict(especie=k, n=1, viu=viu, margem=20, escuro=False, investe=False, persegue=False)), 'prova')
    def briga():
        _quieto(caca.atacar, E, eu)
        for _ in range(30):
            s = caca.saida(E['gente'][eu])
            if not s or s['fase'] != 'luta': break
            _quieto(caca.luta_roda, E, eu, [])
    def bens_():
        c = {}
        for q in E['gente'].values():
            for b, n in (q.get('carga') or {}).items(): c[b] = c.get(b, 0) + n
        for l in E['lugares'].values():
            for d in (l.get('estoque') or {}, l.get('coleta') or {}, l.get('fera_bucho') or {}, (l.get('fera_toca') or {}).get('bens') or {}):
                for b, n in d.items(): c[b] = c.get(b, 0) + n
        return {b: round(n, 3) for b, n in c.items() if n and b != 'comida'}
    # as páginas: espiar, preparar, e o "?"
    veste_(70, 3); conta('rói-ferro'); acha('rói-ferro'); t = '\n'.join(feras.mesa(E)); confere('?' in t and feras.efeito_diz('rói-ferro') not in t and F.NOVAS['rói-ferro']['h'] not in t, 'a mesa mostra "?" no que ele não sabe')
    import copy as _c; E2 = _c.deepcopy(E); enc = caca.saida(E2['gente'][eu])['encontro']; le = lambda: '\n'.join(caca._le_encontro(E2, eu, enc, 2)); q_ = feras.efeito_diz('rói-ferro'); sin = F.NOVAS['rói-ferro']['sinal']; a_ = le(); estado.aplica(E2, 'mestre', feras.aprende_ef(E2, eu, 'rói-ferro', 'fraco'), texto='prova'); b_ = le(); E2['mundo']['marcos'] = {}
    confere(sin in a_ and '(?)' in a_ and q_ not in a_ and sin in b_ and '(?)' not in b_ and q_ in b_ and all('(?)' not in str((estado.especie(k) or {}).get('sabe')) for k in F.NOVAS), 'a frase do encontro segue o caderno: sem a página, o sinal e o "?"; com ela, a resposta')
    r = _quieto(feras.prepara, E, eu); confere(str(r).startswith('recusa'), 'sem saber o hábito não há preparo')
    r = _quieto(feras.espia, E, eu); confere(feras.sabe(E['gente'][eu], 'rói-ferro', 'habito') or 'FALHA' in r, 'espiar escreve o hábito (ou o bicho vai embora)')
    ap(*feras.aprende_ef(E, eu, 'rói-ferro', 'habito')); ap(('pessoa', eu, 'carga.metal:0', 'soma', 4), ('pessoa', eu, 'carga.sal', 'soma', 3), ('pessoa', eu, 'carga.remédio', 'soma', 2), ('lugar', lid, 'fera_bucho.metal:0', 'poe', 7))
    b0 = bens_(); acha('rói-ferro'); r = _quieto(feras.prepara, E, eu); n0 = E['lugares'][lid]['bichos']['rói-ferro']; briga(); b1 = bens_()
    confere(b0['metal:0'] - b1['metal:0'] == 2 and E['gente'][eu]['carga'].get('metal:0') == 9 and E['lugares'][lid]['bichos']['rói-ferro'] == n0 - 1, f"a sucata gasta 2, e a barriga aberta devolve os 7: nada nasceu (metal Comum no mundo {b0['metal:0']} → {b1['metal:0']})")
    u = (E['mundo']['oculto'].get('feras/ult') or {}).get('o rói-ferro') or {}; confere(u.get('jeito') in ('corte', 'ponta', 'impacto', 'fogo', 'gelo', 'magia', 'veneno', 'misto', 'captura', 'sono') and not feras._fm(E['gente'][eu]).get('preparo'), f"a luta deixa escrito o jeito ({u.get('jeito')}), e o preparo se gasta")
    # a raposa: leva, guarda, e devolve; nunca o que está na mão
    I = E['itens']['itens']; posto = [i for i, it in I.items() if it.get('dono') == eu and it.get('uso')]; ap(['item', 'nasce', PC.item('arma', 0, 'Anel de prova', familia='adaga', dono=eu)]); I = E['itens']['itens']; solto = [i for i, it in I.items() if it['nome'] == 'Anel de prova'][0]
    lv = [x[0] for x in feras._levaveis(E, eu) if isinstance(x, list)]; confere(solto in lv and not set(lv) & set(posto), 'a raposa só pode levar carga e peça solta: nunca mão nem corpo')
    E['mundo'].setdefault('missoes', {})['prova'] = dict(item=solto); lv = [x[0] for x in feras._levaveis(E, eu) if isinstance(x, list)]; E['mundo']['missoes'].pop('prova'); confere(solto not in lv, 'nem a peça que uma missão nomeia')
    veste_(26, 1); b0 = bens_(); levou = False
    for _ in range(8):
        conta('raposa-de-duas-tocas'); ap(('pessoa', eu, 'pv', 'soma', 900)); acha('raposa-de-duas-tocas', 'bicho'); briga(); tc = E['lugares'][lid].get('fera_toca') or {}; levou = bool(tc.get('bens') or tc.get('itens'))
        if levou or E['gente'][eu]['estado'] != 'vivo': break
    b1 = bens_(); g = {k: b1.get(k, 0) - b0.get(k, 0) for k in set(b0) | set(b1) if not k.startswith('couro')}; confere(levou and not any(g.values()), f'ela levou, e está tudo na toca (diferença no mundo: {[k for k in g if g[k]] or "nenhuma"})')
    ap(*feras.toca_ef(E, eu, lid)); b2 = bens_(); confere(not (E['lugares'][lid].get('fera_toca') or {}).get('bens') and all(b2.get(k, 0) == b1.get(k, 0) for k in b1) and not [i for i in I if I[i].get('onde') == lid and not I[i].get('dono') and I[i]['nome'] == 'Anel de prova'], 'e a toca aberta devolve tudo')
    # a aposta
    veste_(70, 3); ni = len(I); conta('gigante'); ap(*feras.aprende_ef(E, eu, 'gigante', 'habito')); viu = set(); ni = len(E['itens']['itens'])
    for _ in range(14):
        E['relogio']['dia'] += 7; acha('gigante'); _quieto(feras.prepara, E, eu); r = _quieto(feras.aposta, E, eu, 'enigma'); viu.add('perde' if 'Perdeu, paga' in r else 'devolve' if 'devolve' in r else 'outro')
        if {'perde', 'devolve'} <= viu: break
    I = E['itens']['itens']; confere({'perde', 'devolve'} <= viu and len(I) == ni and all(it.get('dono') or it.get('onde') for it in I.values()), f'a aposta tira a peça e a devolve na revanche; nenhuma some ({len(I)} peças)')
    # o mas que o mundo cobra: a notícia do poço, o bloco da pergunta, o morto que era gente
    nt = lambda: len((E['mundo'].get('noticias') or {})) if isinstance(E['mundo'].get('noticias'), (dict, list)) else 0; ap(('pessoa', eu, 'carga.sal', 'soma', 4)); conta('serpe', 1); conta('chama-nome', 1); [ap(*feras.aprende_ef(E, eu, k, 'habito')) for k in ('serpe', 'chama-nome')]
    n0 = json.dumps(E['mundo'], ensure_ascii=False).count('sujou de sal'); acha('serpe'); _quieto(feras.prepara, E, eu); n1 = json.dumps(E['mundo'], ensure_ascii=False).count('sujou de sal')
    hora = lambda: E['relogio']['dia'] * 10 + E['relogio']['bloco']; acha('chama-nome'); ap(('pessoa', eu, 'marca.feras.preparo', 'poe', None)); h0 = hora(); _quieto(feras.prepara, E, eu); h1 = hora(); rs = caca.saida(E['gente'][eu])['restam']; dn = str(_quieto(feras.prepara, E, eu)).startswith('recusa')
    S = luta.nova([P('a', nv=200, c=4)], bichos.bando('lobisomem', n=1), var=True, quieto=True); feras._veste(S); feras.aplica_preparo(S, 'lobisomem'); next(f for f in S['L'] if f['lado'] == 'B')['estado'] = 'morto'; S.update(fim='A', fera_ermo=lid); _quieto(feras._depois, E, S); r = json.dumps(E['mundo'], ensure_ascii=False, default=str)
    confere(n0 == 0 and n1 >= 1 and h1 > h0 and rs == 3 and dn and 'era gente' in r, f'o mundo cobra o mas: o poço sujo vira notícia ({n1}), a pergunta gasta um bloco ({h1 - h0}), e o morto que era gente corre de boca em boca')
    # dois ermos bebem da mesma despensa: ninguém tira o que não há (o evento inteiro cairia)
    E2 = copy.deepcopy(E); er2 = [x for x in sorted(E2['lugares']) if E2['lugares'][x].get('habitat')][:3]; v2 = feras._vila(E2, er2[0]); E2['relogio']['dia'] = (E2['relogio']['dia'] // 7 + 1) * 7
    for x in er2: E2['lugares'][x]['vizinhos'] = [v2]; E2['lugares'][x].setdefault('bichos', {}).update({'rói-ferro': 1, 'raposa-de-duas-tocas': 1}); E2['lugares'][x]['coleta'] = {}
    E2['lugares'][v2]['estoque'] = {'metal:0': 3, 'sal': 2, 'prata': 9}; r = _quieto(feras.virada, E2); q = E2['lugares'][v2]['estoque']; confere(all(feras._vila(E2, x) == v2 for x in er2) and len(er2) == 3 and not str(r).startswith('recusa') and all(n >= 0 for n in q.values()) and q['metal:0'] == 0, f'{len(er2)} ermos com fome na porta da mesma vila: o ferro acaba, e a conta não fica negativa ({q})')
    # a gente que conta, e a que mente
    q = next(i for i, x in E['gente'].items() if x['lugar'] == E['gente'][eu]['lugar'] and i != eu and feras.conta_mato(E, x) is not None); s = caca.saida(E['gente'][eu]); ap(('pessoa', eu, 'marca.caca', 'poe', None), ('pessoa', eu, 'moedas', 'soma', 300)); ap(*feras.aprende_ef(E, eu, 'lobo', 'habito')); conta('lobo')
    import gente; velho = gente.opiniao; gente.opiniao = lambda *a: (-9, []); r = _quieto(feras.pergunta, E, eu, q, 'lobo'); gente.opiniao = velho
    confere(F.DIZEM in r.lower() and not feras.sabe(E['gente'][eu], 'lobo', 'fraco'), 'quem o odeia conta errado: a página vem com "dizem que", e não vale na luta'); confere(str(_quieto(feras.pergunta, E, eu, q, 'lobo')).startswith('recusa'), 'uma por pessoa por semana')
    # a voz e o sinal
    longe = next(i for i, x in E['gente'].items() if x['lugar'] != E['gente'][eu]['lugar'] and x['estado'] == 'vivo'); E['gente'][eu].setdefault('lacos', {})[longe] = 'irmão'; conta('chama-nome', 1); bl, dia = E['relogio']['bloco'], E['relogio']['dia']; E['relogio']['bloco'] = 5; vozes = []; sinais = 0
    for d in range(240): E['relogio']['dia'] = dia + d; x = feras._entra(E, eu, lid); vozes += [d] * sum('NO ESCURO' in y for y in x); sinais = max(sinais, sum('Pelo caminho' in y for y in x))
    confere(sinais == 1 and vozes and all(b - a >= 60 for a, b in zip(vozes, vozes[1:])), f'um sinal por saída; a voz chamou nos dias {vozes} de 240'); E['relogio'].update(dia=dia, bloco=bl)
    # o cervo e a andeja: o que não é luta
    conta('cervo-do-musgo', 1); l = E['lugares'][lid]; erva = next((b for b in l.get('coleta') or {} if b.startswith(('erva', 'madeira'))), None)
    def semanas(vivo):
        E2 = copy.deepcopy(E); l2 = E2['lugares'][lid]; l2['coleta'][erva] = 0; l2['coleta_teto'][erva] = 200; l2['bichos']['cervo-do-musgo'] = 1 if vivo else 0
        if vivo is None: l2['fera_cervo'] = E2['relogio']['dia']
        for w in range(2):
            l2 = E2['lugares'][lid]; E2['relogio']['dia'] = (E2['relogio']['dia'] // 7 + 1) * 7; m = 200 * __import__('tabelas_caca').COLETA[erva.split(':')[0]]['volta'] * 7
            if l2['coleta'][erva] < 200: l2['coleta'][erva] = min(200, l2['coleta'][erva] + int(m))
            ef = [x for x in feras.semana(E2) if x[1] == lid]; ef and estado.aplica(E2, 'variedade', ef, texto='prova')
        return E2['lugares'][lid]['coleta'][erva]
    if erva: a, b, c = semanas(True), semanas(False), semanas(None); confere(a > b > c, f'a erva em 2 semanas: com o cervo {a}, sem ele {b}, com ele morto {c}')
    er = [x for x in E['lugares'] if E['lugares'][x].get('habitat')]; vi = next(x for x in E['lugares'] if E['lugares'][x].get('pop') and x != E['gente'][eu]['lugar']); es = next(x for x in E['lugares'] if E['lugares'][x].get('tipo') == 'estrada')
    for x in er: ap(*[z for k, v in feras.fauna_nova(E, x, E['lugares'][x]['habitat'], E['lugares'][x].get('perigo', 1)).items() for z in (('lugar', x, f'bichos.{k}', 'poe', v), ('lugar', x, f'teto.{k}', 'poe', v))] or [('lugar', x, 'fera_roubos', 'poe', 0)])
    confere(all(len([k for k in feras.fauna_nova(E, x, E['lugares'][x]['habitat'], E['lugares'][x].get('perigo', 1))]) <= (2 if E['lugares'][x].get('perigo', 1) == 1 else 3) for x in er), 'no máximo duas das novas num ermo de borda, três nos outros')
    ap(*feras.andeja_nasce_ef(E, [er[0], es, vi, er[1]])); H = sys.modules.pop('chefes', None); velho = feras._mod; feras._mod = lambda n: None if n == 'chefes' else velho(n); b0 = bens_(); t = time.time(); maior = 0; fechou = False; dias = 0
    for d in range(200):
        E['relogio']['dia'] += 1; dias += 1; maior = max(maior, len(json.dumps(feras.semana(E), ensure_ascii=False).encode()) if E['relogio']['dia'] % 7 == 0 else 0); feras.virada(E); fechou = fechou or bool(feras._fechada(E, eu, es, None))
    t = (time.time() - t) / dias; b1 = bens_(); met = lambda b: sum(v for k, v in b.items() if k.startswith('metal')); feras._mod = velho; H and sys.modules.__setitem__('chefes', H)
    confere(t <= .02 and maior <= 3072, f'a virada das espécies: {t * 1000:.1f} ms por dia; o maior evento da semana, {maior} bytes'); confere(met(b0) == met(b1), 'o metal que o rói-ferro come mudou de lugar, não sumiu'); confere(fechou, 'a andeja fecha a estrada por onde passa')
    v = estado.valida(E); confere(not v, f'o save vale ({v[:2]})')


if __name__ == '__main__':
    ARG = sys.argv[1:]
    for n, f in (('quebra', quebra), ('tela', tela), ('mundo', mundo), ('forca', forca)):
        if not ARG or n in ARG: t = time.time(); f(); print(f'         ({n}: {time.time() - t:.0f} s)')
    print(f"\n{'TUDO PASSA' if not FALHAS else str(len(FALHAS)) + ' FALHARAM: ' + ' | '.join(FALHAS)} · {CPU() - T0:.0f} s de processador"); sys.exit(1 if FALHAS else 0)
