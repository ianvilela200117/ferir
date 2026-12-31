#!/usr/bin/env python3
"""provas_elementos_grade.py: A ETAPA DA VARIEDADE, ÁREA 7: A GRADE. O gerador de cenas que mede a força dos feitiços novos em toda parte, e não só na cena em que o autor pensou.      (variedade)

A CENA sai do cruzamento de: nível 20 e 50 · 1x1, 2x2 e 3x3 · os de lá de couro, malha, placa, mortos, misturados, de magia (um que queima, um que cura, um de malha) ou de arco (no 3x3, também dois arcos com um de malha na frente) · a mesma categoria ou uma acima · perto ou longe · os amigos de quem lança de couro, de arco ou de machado (estes, só na mesma categoria). E a CHUVA, nos feitiços que ela muda (CHUVA).
A MÃO: `robo` (quem não tem ordem), `escrita` (a ordem do jogador na hora em que o robô a daria, com a linha inteira da mesa) e `oferta` (quem lança tudo o que a tela oferece, toda vez que oferece, também com o inimigo colado).
A FORÇA: quantos pontos de vitória o feitiço dá, as mesmas lutas, dado por dado, com ele e sem ele. O TETO: +20 em toda cena, em cada mão, dentro de dois erros.
A PASSADA é um funil: poucas lutas em todas as cenas, nas mãos `robo` e `oferta`; nas que sobem, mais, nas três mãos e também com o jogador do lado que recebe (`espelho`); 400 nas que seguem suspeitas. Só estas dizem que o teto caiu.
Fora da grade: volta-para-casa (acaba a luta em fuga: não dá vitória, salva vidas) e os quatro que só se lançam fora da luta.

Uso: python3 provas_elementos_grade.py [curta | inteira] [partes=N] [FEITIÇO ...]       (a inteira leva mais de uma hora de conta: em segundo plano, com a saída num arquivo)"""
import os, sys, time
if __name__ == '__main__': sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(sys.path[0])
import ganchos as G, luta as L, magia as MG, bichos, tabelas as T
from pessoas import padrao, veste
from provas import mago, arqueira
import elementos_var as Z, tabelas_elementos_var as V

N = V.NOVOS_EL; TETO = 20; MAOS = ('robo', 'escrita', 'oferta')
QUEM = [k for k in Z.ORDEM_ROB if k != 'volta-para-casa']      # os 22 que dão ou tiram vitória
SABE = {'arcano': ('seta', 'escudo'), 'fé': ('cura', 'juízo'), 'verde': ('espinho', 'raízes'), 'pacto': ('mau-olhado', 'sangria')}      # o que quem lança já tem, com o feitiço ou sem ele
CHUVA = ('trovoada', 'enxurrada', 'sopro-do-cogumelo')      # o raio e a água, que o molhado faz render, e a nuvem que a chuva assenta
FUNIL = ((16, 5), (60, 12), (400, None))      # (lutas, a força que faz subir à passada seguinte)


# ---------- a gente ----------
def _ferro(nome, nv, c, mat):
    return veste(padrao(nome, nv), arma=('martelo' if mat == 'placa' else 'espada', c), armadura=(mat, c), escudo=c if mat != 'placa' or T.FAMILIAS['martelo']['maos'] == 1 else None)
def lancador(k, nv, c, com=True, nome='Ana', atras=False):
    s = (k,) if com else ()
    if k == 'sombra-a-sombra': return veste(padrao(nome, nv, maestria={'espada': 6, 'pacto': 6}, feiticos=['mau-olhado', *s], tradicao='pacto'), arma=('espada', c), armadura=('malha', c), escudo=c)
    t = N[k]['trad']; return dict(mago(nome, nv, c, m=8, trad=t, sabe=SABE[t] + s), **(dict(linha='trás') if atras else {}), **(dict(carga={'sal': 3}) if k == 'risco-de-sal' else {}))
def _amigo(nome, nv, am): return arqueira(nome, nv, 2) if am == 'arco' else veste(padrao(nome, nv), arma=('machado', 2), armadura=('couro', 2)) if am == 'machado' else _ferro(nome, nv, 2, 'couro')
def _la(i, nome, nv, c, tipo):
    if tipo == 'misturados': tipo = ('placa', 'mortos', 'malha')[i]
    if tipo == 'magia' and i < 2: return mago(nome, nv, c, m=8, trad=('arcano', 'fé')[i], sabe=(('seta', 'lança-de-fogo', 'escudo'), ('cura', 'juízo'))[i])
    if tipo == 'arco' or tipo == 'arco e malha' and i < 2: return arqueira(nome, nv, c)
    if tipo in ('magia', 'arco e malha'): tipo = 'malha'
    return bichos.bicho('múmia', nome=nome, nivel=nv, cat=c) if tipo == 'mortos' else _ferro(nome, nv, c, tipo)


def cenas(k, tudo=True):
    """[(o nome da cena, o lado de quem lança (com ou sem k), o outro lado, como começa)]"""
    out = []; esc = dict(tempo=['escuro']) if k == 'sombra-a-sombra' else {}
    for tempo in (None, 'chuva') if k in CHUVA and tudo else (None,):
      for nv in (20, 50):
        for n in (1, 2, 3):
            for tipo in ('couro', 'malha', 'placa', 'mortos', 'misturados', 'magia', 'arco', 'arco e malha'):
                for acima in (0,) if tempo else (0, 1):
                    for ini in ('perto', 'longe'):
                        for am in ('couro', 'arco', 'machado') if n > 1 and not acima else ('couro', 'arco') if n > 1 else ('couro',):
                            if n == 1 and tipo == 'misturados' or n < 3 and tipo == 'arco e malha' or tempo and am == 'machado': continue
                            a = lambda com, nv=nv, n=n, am=am: [lancador(k, nv, 2, com, atras=n > 1)] + [_amigo(x, nv, am) for x in ('Bia', 'Bel')[:n - 1]]
                            b = lambda nv=nv, n=n, tipo=tipo, acima=acima: [_la(i, x, nv, 2 + acima, tipo) for i, x in enumerate(('Cai', 'Dom', 'Edu')[:n])]
                            out.append((f"nível {nv}, {n}x{n}, {tipo}{', uma acima' if acima else ''}, {ini}" + {'arco': ', com arcos', 'machado': ', com machados'}.get(am, '') + (f', {tempo}' if tempo else ''), a, b, dict(inicio=ini, **(dict(tempo=[tempo]) if tempo else esc))))
    for nv in (20, 50) if tudo else ():      # quem anda contra quatro que atiram: é a cena em que qualquer abrigo vale mais
        for ini in ('perto', 'longe'):
            a = lambda com, nv=nv: [lancador(k, nv, 2, com, atras=True)] + [_amigo(x, nv, 'machado') for x in ('Bia', 'Bel')]
            out.append((f'nível {nv}, 3x4, arco, {ini}, com machados', a, lambda nv=nv: [_la(i, x, nv, 2, 'arco') for i, x in enumerate(('Cai', 'Dom', 'Edu', 'Fia'))], dict(inicio=ini, **esc)))
    return out


MARCOS = {      # as células da prova comum: as mais altas que a grade inteira achou, e uma de sempre (a mais alta da hora-surda, magia contra magia, só no `fundo`: sozinha gastava um terço desta prova)
 'trovoada': ('nível 50, 3x3, placa, longe, com arcos, chuva', 'nível 50, 2x2, placa, longe, com arcos, chuva'), 'voz-de-dentro': ('nível 50, 2x2, placa, longe, com arcos',),
 'risco-de-sal': ('nível 50, 2x2, mortos, longe, com arcos',), 'sombra-a-sombra': ('nível 50, 1x1, arco, longe',), 'rédea-do-vento': ('nível 50, 3x3, arco, longe, com machados', 'nível 50, 3x3, malha, longe, com arcos',), 'enxurrada': ('nível 20, 3x3, placa, perto, com arcos',),
 'enquanto-eu-rezar': ('nível 20, 3x3, couro, perto',), 'contra-palavra': ('nível 50, 1x1, magia, longe',), 'hora-emprestada': ('nível 50, 3x3, arco, perto, com arcos',), '*': ('nível 50, 2x2, malha, longe',)}


# ---------- as três mãos ----------
def _oferece(S, f, k):
    """a tela oferece k a f agora? (a cauda da ordem, ou None)"""
    if f['mana'] < MG.custo_ja(S, f, k) or f.get('canaliza') or f.get('el_reza') is not None or MG.falta_mao(f, k, None) or f['chao'] or Z.surdo(S, f['x'], True): return None
    q = Z.em_quem(S, f, k, None); return None if not q or 'MOTIVO' in q[1] else q[1]
def _na_hora(S, f, k):
    """a hora em que o robô o lançaria (a ordem escrita de quem espera a boa hora)"""
    if f['mana'] < MG.custo_ja(S, f, k) or (f.get('el_rob') or {}).get(k, -99) > S['r'] - V.ROB['de_novo'].get(k, V.ROB['de_novo']['*']) or Z._colado(S, f) and k not in Z.COLADO_VALE: return None
    i = L.inimigos(S, f); q = i and Z.ROB[k](S, f, i) and Z.em_quem(S, f, k, None)
    if not q or 'MOTIVO' in q[1]: return None
    f['el_rob'] = {**(f.get('el_rob') or {}), k: S['r']}; return q[1]


def joga(a, b, o, k, com, s, mao='robo', prepara=None, espelho=False, quem='Ana'):
    """uma luta com o dado s: (o ponto do lado de quem lança, k saiu?). `espelho`: quem lança é o outro lado, e do lado de cá joga quem recebe"""
    L.semente(s); A, B = (b(), a(com)) if espelho else (a(com), b()); S = L.nova(A, B, quieto=True, var=True, **dict(dict(inicio='perto'), **o)); prepara and prepara(S); p0 = L.passo; acha = _na_hora if mao == 'escrita' else _oferece
    for f in S['L']: f['el_lido'] = True      # o rosto já foi lido: a pior cena para o teto
    def passo(S):
        S['fila'] or L._abre_rodada(S); f = L.por_nome(S, S['fila'][0]) if S['fila'] else None; meu = f and f['nome'] == quem and f['estado'] == 'pe'
        if meu and (q := acha(S, f, k)) is not None:
            f['controla'] = True; S['ordens'].pop(quem, None)
            try: L.ordem(S, f'{quem}: lancar {k}{q}{Z.cauda(S, f, k)}')
            except SystemExit: f['controla'] = False; S['ordens'].pop(quem, None)      # a mesa ainda pode recusar o que o robô faria (a mão ocupada)
        p0(S)
        if f and f['nome'] == quem and f.get('controla') and not f.get('canaliza') and f.get('el_reza') is None: f['controla'] = False; S['ordens'].pop(quem, None)
    if mao != 'robo' and com: L.passo = passo
    try: L.corre(S)
    finally: L.passo = p0
    eu = 'B' if espelho else 'A'; return 1 if S['fim'] == eu else 0 if S['fim'] in ('A', 'B') else .5, (S.get('conta') or {}).get(k + '_lances', 0) > 0


def forca(c, k, n, mao='robo', s=7, prepara=None, espelho=False, guarda=None, desde=()):
    """(a força em pontos, o erro, % das lutas em que saiu, os pontos um a um). `guarda`: onde ficam as lutas sem o feitiço, que as três mãos dividem; `desde`: o que já se jogou"""
    nome, a, b, o = c; g = guarda if guarda is not None else {}; d = list(desde)
    for i in range(len(d), n):
        z = s * 100003 + i; j = (nome, espelho, z)
        if j not in g: g[j] = joga(a, b, o, k, False, z, prepara=prepara, espelho=espelho)[0]
        y, u = joga(a, b, o, k, True, z, mao, prepara, espelho); d.append((100 * (y - g[j]), u))
    mu = sum(x for x, _ in d) / n; return mu, (sum((x - mu) ** 2 for x, _ in d) / n / n) ** .5, 100 * sum(u for _, u in d) / n, d


def funil(c, k, maos=MAOS, prepara=None, espelho=False, funil=FUNIL, s=7, g=None, ja=None):
    """[(k, a cena, a mão, a força, o erro, % usado, lutas, passou do teto?)], cada mão até onde o funil a levar. `ja`: {mão: as lutas de uma passada anterior}, que entram na conta desta"""
    g = {} if g is None else g; out = []
    for m in maos:
        d = (ja or {}).get(m) or []
        for n, sobe in funil:
            if sobe is not None and n > 5 and not d:
                f, e, u, d = forca(c, k, 5, m, s, prepara, espelho, g)
                if not u: n = 5; break      # nesta cena ele nem sai
            if sobe is None: d = []      # a passada funda joga outras lutas: as que fizeram a cena subir subiram por serem boas
            f, e, u, d = forca(c, k, n, m, s + 500 * (sobe is None), prepara, espelho, g, d)
            if not u or sobe is None or f < sobe: break
        if ja is not None: ja[m] = d
        out.append((k, c[0] + (' (espelho)' if espelho else ''), m, f, e, u, n, sobe is None and f > TETO + 2 * e))
    return out


def _uma_cela(x):
    """a passada larga: o robô e quem lança tudo o que a tela oferece. Subiu numa das duas: as três mãos, e quem joga do lado que recebe, pelo resto do funil"""
    ks, i, esp, fu = x; g = {}; out = []      # os da mesma tradição dividem as lutas sem o feitiço: quem lança é o mesmo
    for k in ks:
        ja = {}; c = cenas(k)[i]; r = funil(c, k, ('robo', 'oferta'), funil=fu[:1], g=g, ja=ja)
        out += r if len(fu) < 2 or max(y[3] for y in r) < fu[0][1] else funil(c, k, MAOS, funil=fu[1:], g=g, ja=ja) + (funil(c, k, ('robo',), espelho=True, funil=fu[1:], g=g) if esp else [])
    return out
def _com_nome(x): return x, _uma_cela(x)
def _selo():
    """a regra que se mede: mudou o módulo, a tabela ou a grade, o que se guardou não serve mais"""
    import hashlib; return hashlib.sha256(b''.join(open(x.__file__, 'rb').read() for x in (Z, V)) + open(os.path.abspath(__file__), 'rb').read()).hexdigest()[:16]
def grade(quais=(), partes=1, fu=FUNIL, espelho=True, celas=None, diz=print, diario=None):
    """a grade inteira (ou só `celas`, por número). Devolve todas as linhas, e escreve as que chegaram ao fundo do funil. `diario`: um arquivo onde cada cena acabada se anota; a conta que a máquina interrompeu segue dali, se a regra é a mesma"""
    tudo = []; gr = {}
    for k in quais or QUEM: gr.setdefault(k if k in ('sombra-a-sombra', 'risco-de-sal') else N[k]['trad'], []).append(k)
    tr = [(tuple(ks), i, espelho, fu) for ks0 in gr.values() for i in celas or range(max(len(cenas(k)) for k in ks0)) if (ks := [k for k in ks0 if i < len(cenas(k))])]
    feito = {}; livro = None
    if diario:
        import json; xs = open(diario).read().split('\n') if os.path.exists(diario) else ['']
        if xs[0] == _selo(): feito = {tuple(y[:2]): y[2] for y in map(json.loads, [x for x in xs[1:-1] if x])}      # a última linha pode ter ficado pela metade
        livro = open(diario, 'w'); print(_selo(), file=livro); [print(json.dumps([*a, b]), file=livro) for a, b in feito.items()]; livro.flush()
    def pronta(x, r): livro and print(json.dumps(['+'.join(x[0]), x[1], r]), file=livro, flush=True); _anota(r, tudo, diz)
    for x in tr:
        if ('+'.join(x[0]), x[1]) in feito: _anota([tuple(y) for y in feito['+'.join(x[0]), x[1]]], tudo, diz)
    tr = [x for x in tr if ('+'.join(x[0]), x[1]) not in feito]
    if partes > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(partes) as p: [pronta(x, r) for x, r in p.imap_unordered(_com_nome, tr)]
    else: [pronta(x, _uma_cela(x)) for x in tr]
    livro and livro.close()
    return tudo
def _anota(r, tudo, diz):
    tudo += r
    for x in r:
        if x[6] >= 400: diz(f"{'PASSA' if x[7] else 'ok':6}{x[0]:19} {x[2]:8} {x[3]:+6.1f} (erro {x[4]:.1f}, {x[6]} lutas, sai em {x[5]:.0f}%)  {x[1]}", flush=True)


def resumo(tudo, diz=print):
    """por feitiço e por mão: a maior força nas cenas que chegaram ao fundo, e o que as cenas rasas dizem em média (o lado de baixo)"""
    for k in dict.fromkeys(x[0] for x in tudo):
        for m in MAOS:
            xs = [x for x in tudo if x[0] == k and x[2] == m and x[5] > 0]
            if not xs: continue
            fundo = [x for x in xs if x[6] >= 400]; top = max(fundo, key=lambda x: x[3]) if fundo else None; pior = sorted(xs, key=lambda x: x[3])[:1][0]
            diz(f"{k:19} {m:8} sai em {len(xs):3} cenas, média {sum(x[3] for x in xs) / len(xs):+5.1f}; " + (f"a maior {top[3]:+.1f} ({top[1]})" if top else 'nenhuma suspeita') + f"; a pior {pior[3]:+.0f} com {pior[6]} lutas ({pior[1]})", flush=True)


if __name__ == '__main__':
    G.carrega(); G.registra_banco(); a = sys.argv[1:]; t0 = time.time(); p = next((int(x[7:]) for x in a if x.startswith('partes=')), 1); q = [x for x in a if x in N]
    r = grade(q, p, ((6, 14), (40, 18), (400, None)) if 'curta' in a else FUNIL); print(); resumo(r); ruim = [x for x in r if x[7]]
    print(f"\n{len(r)} medidas, {sum(x[6] for x in r)} lutas, {len(ruim)} acima do teto, {time.time() - t0:.0f} s no relógio"); sys.exit(1 if ruim else 0)
