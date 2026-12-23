#!/usr/bin/env python3
"""provas_nome.py — MOTOR 10: AS PROVAS DO NOME NA LÂMINA (a peça que ganha dono e faz feito, a alcunha que vale, o boato, o orgulho da obra).

NO1 A COMPRA: só compra quem luta com arma, mora perto, tem a prata e melhora com ela; a prata muda de bolsa e não nasce; duas por semana; o senhor paga a do guarda uma vez por mês.
NO2 O AFILHADO (`gente.py dar`): as recusas, uma a uma; a peça entra em uso na hora, ou fica guardada se é pior; o presente pesa uma vez por semana.
NO3 O USO: a chance que a mesa promete é a que o mundo rola; com a Rara o novato passa da ousadia dele; a ronda do guarda soma a categoria da arma.
NO4 O FEITO: um por dia, a ronda uma vez por mês; +1 de fama e 5 de experiência uma vez por semana; o nome de quem forjou na notícia; quem jurou o Nome Calado, nada.
NO5 A FERA SOZINHA: uma a cada 28 dias; venceu, uma fera a menos e a notícia com o nome; perdeu, ferido, e um em dez morre, e a peça fica onde ele caiu; nenhuma prata nasce.
NO6 A CARTA: só do feito cuja notícia chegou; uma por vez; paga 0,9 do valor da bolsa de quem pede; entregue, fecha; não entregue, quem pediu lembra.
NO7 O NÚCLEO QUE BATE À PORTA: só com a mão da capital e o nome lá; aceito e entregue, fecha; devolvido, volta; gasto sem peça, é furto; o "não" manda à capital.
NO8 A MÃO RUIM: a peça some para o bando, o crime é falado e pesa, ele ajuda ou nega, a ronda a traz de volta, o salteador luta com ela na estrada; quem leva três com feito chama ladrão.
NO9 O TÍTULO: uma alcunha por vez, uma troca por semana, num povoado; cada uma faz o que a mesa diz, no teste de verdade; e o preço dela também.
NO10 A FAIXA DOS TÍTULOS NA LUTA (N lutas de cada lado, de meio a meio): de 0 a +5; e a luta sem título sai golpe por golpe a de antes.
NO11 O BOATO: um por mês, só de feito aberto, nunca o nome do dom nem a alcunha; o rival que ouviu corre, e às vezes faz primeiro.
NO12 O ORGULHO: a primeira de cada categoria dá o ponto na parte que saiu melhor no dado; cinco obras-primas; vinte na vida; vendida, o ponto vai com ela; dada, em uso ou no reforço, fica.
NO13 A MESA: três linhas, só o que a notícia trouxe; a linha das peças alheias é uma só; o livro; nenhum travessão; e o texto da regra diz os números da tabela.
NO14 SEM O MARCO, ninguém sente: nada roda, nada se soma, nada se diz; e a entrada só põe o marco.
NO16 O QUE A CONFERÊNCIA CONSERTOU: a carta que já não vale, a entrega que fecha a conta, a peça que voltou antes da resposta, o que se sabe de longe, como se diz, o leilão, a runa que racha, o herdeiro.
NO15 VINTE E SEIS SEMANAS: com e sem a regra, a prata do mundo igual, a morte dos aventureiros na mesma faixa, de 1 a 4 linhas novas por mês no bloco dele, com 6 peças à venda pelo menos 4 saem em meio ano, e o que as cartas somam ao ganho do ferreiro.
Uso: python3 provas_nome.py [N] [so=NO3,NO4] [fala]      (N: as lutas de cada linha da NO10, e uma semente da NO15 a cada 150; sem ele, 200. fala: mostra os textos)
"""
import contextlib, copy, io, math, os, random, re, shutil, sys, tempfile, unicodedata
import tabelas as T, tabelas_mundo as M, tabelas_regiao as RG, tabelas_nome as N, tabelas_dons as TD
import estado, luta, itens, mercado, dons, rivais, regiao, gente, caixa, oficio, turno, nome_lamina as NL
import provas as P

FALA = False


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def _fim(nome, R): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:6]) if mau else ''), not mau)
def diz(*t):
    if FALA: print('     ', *t)


@contextlib.contextmanager
def com(**k):
    """os números da tabela trocados só dentro da prova (para não esperar meses por um dado de 1 em 6)"""
    v = {x: getattr(N, x) for x in k}
    try: [setattr(N, x, y) for x, y in k.items()]; yield
    finally: [setattr(N, x, y) for x, y in v.items()]


_M = {}
def mundo(marco=True):
    """um mundo novo com personagem ferreiro na capital (a prova não mede como se chega lá), com os laços de peso, como o save"""
    if not _M:
        import gera, cria, peso
        E = quieto(gera.mundo, 1)[0]; quieto(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); quieto(peso.entrada, E); pid = estado.eu(E); p = E['gente'][pid]
        p['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); p['treino']['forja'] = 10 ** 4; p['maestria'].update(forja=4, couro=4); p['moedas'] = 300; p['alcunhas'] = []; _M['E'] = E
    E = copy.deepcopy(_M['E']); E['mundo']['oculto'].pop(NL.MARCO, None)
    if marco:
        for t, ef, txt, lid in NL.efeitos_entrada(E): estado.aplica(E, t, ef, onde=lid, texto=txt)
    return E, estado.eu(E)


def poe(E, tipo, cat, dono=None, onde=None, de=None, uso=None, **k):
    """uma peça da mão de `de` (sem ele, do personagem), numa prateleira ou na mão de alguém"""
    estado.aplica(E, 'gera', [['item', 'nasce', itens.item(tipo, cat, dono=dono, onde=onde, feito_por=de or estado.eu(E), **k)]], texto='obra da prova'); i = f"i{E['itens']['seq']:04d}"
    if uso: estado.aplica(E, 'mestre', NL._veste(E, dono, E['itens']['itens'][i]), texto='empunha')
    return i


def dias(E, n):
    """n dias do mundo (as viradas dos módulos; o corpo do personagem não entra)"""
    for _ in range(n): E['relogio']['dia'] += 1; E['relogio']['bloco'] = 0; quieto(__import__('ato')._mundo_vira, E)


def descansa(E, pid): E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid]); E['gente'][pid]['feridas'] = []
def lembra(E, k, de): return [m['peso'] for m in E['gente'][k].get('memoria') or [] if m.get('de') == de]
def na_mao(E, k): return [y['id'] for y in E['itens']['itens'].values() if y.get('dono') == k and y.get('uso') == 'arma']
def inteiro(*Es): return not [t for z in Es for t in estado.valida(z) if 'maestria' not in t]      # (a mão da prova foi posta à força: só disso o conferente reclama)
def noticias_de(E): x = E['mundo'].get('noticias') or []; return [str(y.get('texto', y)) if isinstance(y, dict) else str(y) for y in (x.values() if isinstance(x, dict) else x)]
def aventureiro(E, lo=5, hi=14, familia=None):
    """um aventureiro com arma na mão, deste nível (e desta família), o mais novo primeiro"""
    D = NL._por_dono(E); L = [k for k in rivais.rivais(E) if lo <= E['gente'][k]['nivel'] <= hi and NL._lutador(E, k, D) and familia in (None, NL._lutador(E, k, D).get('familia'))]
    return min(L, key=lambda k: (E['gente'][k]['nivel'], k)) if L else None


def no1():
    E, pid = mundo(); R = {}; g = lambda k: E['gente'][k]; t = lambda i: E['itens']['itens'][i]; cap = g(pid)['lugar']; i = poe(E, 'arma', 1, onde=cap, familia='espada'); preco = mercado.preco_peca(t(i)); D = NL._por_dono(E); sal = regiao.saltos(E, cap)
    L = NL.compradores(E, cap, t(i)); R[f'{len(L)} compradores para uma espada Incomum na capital'] = len(L) >= 2
    R['todos lutam com arma, moram perto e têm arma pior'] = all(NL._lutador(E, k, D) and sal[g(k)['lugar']] <= N.ALCANCE and max(x['cat'] for x in D[k] if x['tipo'] == 'arma') < 1 for _, _, k, *_ in L)
    R['a bolsa paga o preço cheio, e a peça os melhora'] = all((g(b)['moedas'] >= preco if b == k else g(b)['moedas'] - preco >= N.SENHOR_GUARDA) and d - a >= N.GANHO for _, _, k, b, _, a, d in L); R['primeiro quem já usa a família'] = [x[0] for x in L] == sorted((x[0] for x in L), reverse=True)
    foco = [k for k in rivais.rivais(E) if any(x.get('uso') == 'foco' for x in D.get(k, []))]; R[f'quem usa foco não compra ({len(foco)} no mundo)'] = not set(foco) & {x[2] for x in L}
    k = L[0][2]; g(pid).setdefault('lacos', {})[k] = 'amigo'; R['o companheiro não se arma sozinho'] = k not in {x[2] for x in NL.compradores(E, cap, t(i))}; g(pid)['lacos'].pop(k)
    for lid in [x for x, l in E['lugares'].items() if l.get('pop')][:6]: poe(E, 'arma', 1, onde=lid, familia='espada')
    m0 = mercado.prata_do_mundo(E); bolsa = {k: q['moedas'] for k, q in E['gente'].items()}
    with com(COMPRA_CHANCE=1.0, MAO_RUIM=0.0): NL._compra(E)
    novos = [x for x in NL.obras(E) if x.get('dono')]; R['duas por semana no mundo, e não mais'] = len(novos) == N.COMPRA_SEMANA; R['a prata do mundo é a mesma'] = mercado.prata_do_mundo(E) == m0
    R['a prata saiu da bolsa de quem comprou'] = all(bolsa[b] - g(b)['moedas'] == mercado.preco_peca(x) for x in novos for b in [NL._rec(E, x['id']).get('pagou') or x['dono']]); R['a peça já está na mão, e a de antes na guarda'] = all(na_mao(E, x['dono']) == [x['id']] for x in novos)
    diz(*[h for x in novos for h in x['historia'][-1:]]); R['a compra não dá peça a quem está vivo no jogo'] = pid not in {x['dono'] for x in novos}; E, pid = mundo(); i = poe(E, 'arma', 1, onde=g(pid)['lugar'], familia='espada')
    for q in E['gente'].values():
        if q.get('papel') != 'senhor': q['moedas'] = min(q['moedas'], 20)
    L = NL.compradores(E, g(pid)['lugar'], t(i)); R['sem prata, só a guarda, e paga o senhor do lugar'] = bool(L) and all(g(k)['papel'] in N.SENHOR_PAGA and g(b)['papel'] == 'senhor' and g(b)['lugar'] == g(k)['lugar'] for _, _, k, b, *_ in L)
    E['mundo']['oculto']['lamina_conta'] = {f'senhor_{x[3]}': E['relogio']['dia'] - 5 for x in L}; R['o senhor paga uma vez por mês'] = not NL.compradores(E, g(pid)['lugar'], t(i)); E['mundo']['oculto'].pop('lamina_conta')
    for q in E['gente'].values(): q['moedas'] = min(q['moedas'], 20)
    R['sem prata nenhuma, ninguém compra'] = not NL.compradores(E, g(pid)['lugar'], t(i)); R['o estado inteiro'] = inteiro(E); return _fim('NO1 A COMPRA', R)


def no2():
    E, pid = mundo(); R = {}; g = lambda k: E['gente'][k]; t = lambda i: E['itens']['itens'][i]; aqui = g(pid)['lugar']; k = aventureiro(E, 7, 14, 'espada') or aventureiro(E); g(k)['lugar'] = aqui; longe = next(q for q in rivais.rivais(E) if g(q)['lugar'] != aqui); da = lambda q, i: NL.da(E, pid, q, i)
    rara = poe(E, 'arma', 2, dono=pid, familia='espada'); pior = poe(E, 'arma', 0, dono=pid, familia='adaga'); banco = poe(E, 'ferramenta', 0, dono=pid, oficio='forja'); usa = poe(E, 'arma', 1, dono=pid, uso='arma', familia='lança'); m0 = mercado.prata_do_mundo(E)
    for nm, q, i, x in (('quem não existe', 'ninguém', rara, 'não há a pessoa'), ('quem está longe', longe, rara, 'está'), ('a peça que não há', k, 'i9999', 'não há o item'), ('a que está em uso', k, usa, 'guarde antes'), ('a que não se usa na luta', k, banco, 'não se usa na luta')): R[f'recusa {nm}'] = x in (recusa(da, q, i) or '')
    t(rara)['dur'][0] = 0; R['recusa a quebrada'] = 'conserte antes' in (recusa(da, k, rara) or ''); t(rara)['dur'][0] = t(rara)['dur'][1]; R['recusa a que não é dele'] = 'não é de' in (recusa(da, k, na_mao(E, k)[0]) or '')
    dm = next((q for q in rivais.rivais(E) if NL._duas_maos(E, q)), None); esc = poe(E, 'escudo', 1, dono=pid)
    if dm: l0 = g(dm)['lugar']; g(dm)['lugar'] = aqui; R['recusa o escudo a quem luta com as duas mãos'] = 'não usa escudo' in (recusa(da, dm, esc) or ''); g(dm)['lugar'] = l0
    mi = next((q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and estado.corpo_de(x) == 'miúdo' and not x.get('jogador') and x.get('papel') != 'criança'), None); arm = poe(E, 'armadura', 1, dono=pid, material='malha', cobre=['tronco'])
    if mi: l0 = g(mi)['lugar']; g(mi)['lugar'] = aqui; R['recusa a armadura que não serve no corpo'] = 'não serve no corpo' in (recusa(da, mi, arm) or ''); g(mi)['lugar'] = l0
    a0 = sum(lembra(E, k, pid)); out = NL.da(E, pid, k, rara); diz(out); r = NL._rec(E, rara); a1 = sum(lembra(E, k, pid))
    R['a peça é dele, e já está na mão'] = t(rara)['dono'] == k and na_mao(E, k) == [rara]; R['a história e o livro sabem'] = 'deu a' in t(rara)['historia'][-1] and r.get('como') == 'dada' and r.get('quem') == k; R['a mesa diz o que muda e o que vem depois'] = 'agora' in out and 'leva o seu nome.' in out
    R[f'a Rara pesa como presente grande (+{a1 - a0})'] = a1 - a0 == 4; out = NL.da(E, pid, k, pior); diz(out); R['a pior ele guarda, e a mesa diz'] = t(pior)['uso'] is None and na_mao(E, k) == [rara] and 'guarda' in out and 'serve melhor' in out
    vz = next(q for q, x in E['gente'].items() if x.get('lugar') == aqui and x.get('estado') == 'vivo' and q not in (pid, k)); R['a mesa sabe quem deu (o personagem seguinte não foi)'] = 'recebeu de você' in str(NL._linhas(E, pid)) and f"recebeu de {g(pid)['nome']}" in str(NL._linhas(E, vz)); diz(NL._linhas(E, vz)); R['o segundo presente da semana não pesa'] = 'não pesa mais' in out and sum(lembra(E, k, pid)) == a1; R['de graça: a prata não se mexe'] = mercado.prata_do_mundo(E) == m0; R['o estado inteiro'] = inteiro(E)
    return _fim('NO2 O AFILHADO', R)


def no3():
    E, pid = mundo(); R = {}; g = lambda k: E['gente'][k]; aqui = g(pid)['lugar']; k = aventureiro(E, 7, 14, 'espada') or aventureiro(E, 7, 14); g(k)['lugar'] = aqui; descansa(E, k); rara = poe(E, 'arma', 2, dono=pid, familia='espada'); B3 = rivais._bando('lobo', 3, random.Random('lobo|3'))
    c0 = rivais.chance_contra(E, [k], B3); NL.da(E, pid, k, rara); r = NL._rec(E, rara); f = tuple(r['contra']); c = rivais.chance_contra(E, [k], rivais._bando(f[0], f[1], random.Random(f'{f[0]}|{f[1]}'))); c3 = rivais.chance_contra(E, [k], B3); ous = RG.RIVAL['ousadia'][rivais.faixa(g(k))]
    diz(NL.diz_muda(r), f"três lobos: {c0:.0%} → {c3:.0%} (a ousadia dele pede {ous:.0%})"); R[f"a chance que a mesa diz é a do mundo ({r['depois']:.0%} e {c:.0%})"] = abs(c - r['depois']) < 0.03 and r['depois'] - r['antes'] >= 0.2
    D = NL._por_dono(E); L = []
    for q in rivais.rivais(E):                               # a promessa do afilhado: em média, a Rara da família dele põe o novato acima do que ele ousa
        w = NL._lutador(E, q, D)
        if w and g(q)['nivel'] < 15 and q != k: j = poe(E, 'arma', 2, dono=q, familia=w['familia']); L.append((NL._chance(NL._como_se(E, q), q, ('lobo', 3)), NL._chance(NL._como_se(E, q, j), q, ('lobo', 3))))
    m0, m1 = (sum(x[z] for x in L) / len(L) for z in (0, 1)); R[f'a Rara leva o novato acima da ousadia dele ({len(L)} novatos, três lobos: {m0:.0%} → {m1:.0%}; pede {ous:.0%})'] = m0 < ous * 0.5 and m1 >= ous
    gu = next(q for q, x in E['gente'].items() if x.get('papel') == 'guarda' and x['estado'] == 'vivo'); R['a ronda sem a peça: +0'] = NL.patrulha(E, gu) == 0; i = poe(E, 'arma', 2, dono=gu, uso='arma', familia='espada'); R['a ronda com a Rara: +2'] = NL.patrulha(E, gu) == 2
    E['itens']['itens'][i]['feito_por'] = gu; R['a arma de outra mão não soma'] = NL.patrulha(E, gu) == 0; R['a fração vai com o número'] = all(NL.fracao(x / 100) for x in range(101)) and [NL.fracao(x) for x in (0.02, 0.2, 0.33, 0.5, 0.75, 0.99)] == ['1 em 40', '1 em 5', '1 em 3', 'metade das vezes', '3 em 4', 'quase sempre']
    return _fim('NO3 O USO', R)


def no4():
    E, pid = mundo(); R = {}; g = lambda k: E['gente'][k]; k = aventureiro(E); i = poe(E, 'arma', 1, dono=k, uso='arma', familia='espada'); onde = g(k)['lugar']; hoje = E['relogio']['dia']; f0, x0 = g(pid).get('fama') or 0, g(pid).get('experiencia') or 0; v = lambda: NL._rec(E, i)
    def faz(d, que, txt): E['relogio']['dia'] = hoje + d; NL.feito(E, [k], que, onde, txt)
    diz(NL.leva(E, k)); R['a notícia dele leva o nome de quem forjou'] = NL.leva(E, k).startswith(', com a espada ') and g(pid)['nome'] in NL.leva(E, k) and NL.leva(E, k).endswith(' na mão'); g(pid)['lugar'] = next(l for l, s in sorted(regiao.saltos(E, onde).items()) if s >= 1 and E['lugares'][l].get('pop')); faz(0, 'missao', 'cumpriu a missão da prova'); nt = str(E['turno']['notas'][-1:]); R['longe dali, a mesa diz a fama, e não quem foi nem onde (a notícia traz)'] = 'a notícia traz' in nt and g(k)['nome'] not in nt and 'cumpriu' not in nt; g(pid)['lugar'] = onde; h = E['itens']['itens'][i]['historia'][-1]; diz(v()['feitos'][-1], h, E['turno']['notas'][-1:])
    R['entra no livro e na história da peça'] = v()['n'] == 1 and v()['feitos'][-1]['quem'] == k and 'cumpriu a missão da prova' in h; R['+1 de fama e 5 de experiência (com a régua do povo, até 6)'] = g(pid)['fama'] - f0 == N.FEITO_FAMA and N.FEITO_XP <= g(pid)['experiencia'] - x0 <= N.FEITO_XP + 1; R['e a mesa o diz'] = '+1 de fama' in str(E['turno']['notas'][-1:])
    faz(0, 'masmorra', 'limpou a cova da prova'); R['um por dia'] = v()['n'] == 1; faz(1, 'masmorra', 'limpou a cova da prova'); R['noutro dia, conta'] = v()['n'] == 2; R['a fama, uma vez por semana'] = g(pid)['fama'] - f0 == N.FEITO_FAMA; faz(8, 'ronda', 'tirou 1 salteador'); faz(9, 'ronda', 'tirou 1 salteador')
    R['a ronda, uma vez por mês na mesma peça'] = v()['n'] == 3; R['na semana seguinte a fama volta a contar'] = g(pid)['fama'] - f0 == 2 * N.FEITO_FAMA; nt = str([x for x in E['turno']['notas'] if 'o nome dele na lâmina' in x][-1:]); diz(nt); R['no lugar do feito, a mesa diz quem foi'] = g(k)['nome'] in nt and 'tirou 1 salteador' in nt; [faz(d, 'missao', f'fez a {d}') for d in range(10, 20)]; R[f'o livro guarda os {N.GUARDA_FEITOS} mais novos, e a conta segue'] = len(v()['feitos']) == N.GUARDA_FEITOS and v()['n'] == 13
    f1 = g(pid)['fama']; g(pid)['juramento'] = dict(chave='nome_calado', dia=hoje); faz(40, 'missao', 'fez calado'); R['o Nome Calado: nem fama, nem nome na notícia, nem mesa'] = g(pid)['fama'] == f1 and NL.leva(E, k) == '' and 'fez calado' not in str(NL.mesa(E)); g(pid).pop('juramento')
    poe(E, 'arma', 1, dono=pid, uso='arma', familia='espada'); R['a própria arma não é nome alheio'] = NL.leva(E, pid) == ''; n = v()['n']; g(k)['estado'] = 'morto'; faz(50, 'missao', 'depois de morto'); R['o morto não faz feito'] = v()['n'] == n; return _fim('NO4 O FEITO', R)


def no5(n):
    R = {}; E0, pid = mundo(); c = dict(foi=0, venceu=0, perdeu=0, morreu=0); ok = dict(inteiro=True, prata=True, fera=True, ficou=True, notic=True, ferido=True, mes=True); ex = {}; soma = lambda E: sum(sum((l.get('bichos') or {}).values()) for l in E['lugares'].values() if l.get('tipo') == 'ermo')
    ks = [k for k in rivais.rivais(E0) if NL._lutador(E0, k, NL._por_dono(E0)) and E0['gente'][k]['nivel'] < 60]; [descansa(E0, q) for q in ks]
    for s in range(max(60, n)):
        E = copy.deepcopy(E0); E['relogio']['semente'] = 1000 + s; k = ks[s % len(ks)]; w = NL._lutador(E, k, NL._por_dono(E)); i = poe(E, 'arma', min(2, w['cat'] + 1), dono=k, uso='arma', familia=w['familia']); m0 = mercado.prata_do_mundo(E); b0 = soma(E)
        if not NL.fera(E, k): continue
        c['foi'] += 1; r = NL._rec(E, i); q = E['gente'][k]; it = E['itens']['itens'][i]; ok['prata'] &= mercado.prata_do_mundo(E) == m0; ok['mes'] &= not NL.fera(E, k)
        if r.get('feitos'): c['venceu'] += 1; ok['fera'] &= b0 - soma(E) == 1; ns = [x for x in noticias_de(E) if r['feitos'][-1]['txt'] in x]; ok['notic'] &= any(E['gente'][pid]['nome'] in x for x in ns); ex.setdefault('venceu', ns[-1:])
        else:
            c['perdeu'] += 1; ok['fera'] &= b0 == soma(E)
            if q['estado'] == 'morto': c['morreu'] += 1; ok['ficou'] &= it['onde'] == q['lugar'] and bool(it.get('solto')) and r['caiu']['quem'] == k; ex.setdefault('morreu', r['caiu']['txt'])
            else: ok['ferido'] &= q['pv'] < estado.pv_max(q) and bool(q['feridas']); ex.setdefault('perdeu', r['perdeu']['txt'])
        ok['inteiro'] &= inteiro(E)
    diz(c, ex); R[f"foram {c['foi']}: venceram {c['venceu']}, perderam {c['perdeu']}, morreram {c['morreu']}"] = c['foi'] >= 20 and c['venceu'] > 0 and c['perdeu'] > 0; R['a prata não nasce'] = ok['prata']; R['uma fera a menos no ermo, só de quem venceu'] = ok['fera']; R['a notícia leva o nome do ferreiro'] = ok['notic']; R['quem perde volta ferido'] = ok['ferido']
    R['uma a cada 28 dias'] = ok['mes']; R['quem morre deixa a peça onde caiu'] = ok['ficou']; R[f"um em dez de quem perde ({c['morreu']} de {c['perdeu']})"] = c['morreu'] <= 0.10 * c['perdeu'] + 3 * math.sqrt(0.09 * max(1, c['perdeu'])); R['o estado inteiro'] = ok['inteiro']; R['sem peça dele, ninguém vai'] = not NL.fera(E0, ks[0]); return _fim('NO5 A FERA SOZINHA', R)


def _feito_perto(E, pid, cat=1, familia='espada'):
    """alguém daqui fez um feito com uma peça dele, há três dias"""
    k = aventureiro(E, 5, 40); E['gente'][k]['lugar'] = E['gente'][pid]['lugar']; i = poe(E, 'arma', cat, dono=k, uso='arma', familia=familia); NL.feito(E, [k], 'missao', E['gente'][pid]['lugar'], 'cumpriu a missão da prova'); E['relogio']['dia'] += 3; return k, i
def _cartas(E): return [(x, y) for x, y in caixa.abertos(E) if 'escreve' in str(y.get('motivo'))]


def no6():
    import unica_gente
    E, pid = mundo(); R = {}; NL._carta(E); R['sem feito, ninguém escreve'] = not caixa.abertos(E); k, i = _feito_perto(E, pid)
    for q in rivais.rivais(E): E['gente'][q]['moedas'] = max(E['gente'][q]['moedas'], 400)
    m0 = mercado.prata_do_mundo(E); NL._carta(E); ab = _cartas(E); R['do feito, uma carta'] = len(ab) == 1; xid, x = ab[0]; diz(x['de'], '·', x['pede'], '·', x['motivo']); o = x['efeitos']['a'][0][4]['L'][-1]; de = o['de']
    vale = unica_gente.encomenda_vale(o['tipo'], o['familia'], o['cat'], o.get('cobre')); R[f"paga 0,9 do valor ({o['prata']} de {vale:.0f})"] = abs(o['prata'] - 0.9 * vale) <= 1; R['da bolsa de quem pede, que a tem'] = de == x['de'] and E['gente'][de]['moedas'] >= o['prata']; R['42 dias'] = o['ate'] - E['relogio']['dia'] == N.CARTA_PRAZO
    R['o texto diz quem, o quê e onde se entrega'] = all(t in x['motivo'] for t in ('escreve de', 'cumpriu a missão da prova', '`oficio.py entrega ITEM`')); NL._carta(E); R['uma de cada vez'] = len(_cartas(E)) == 1
    E1 = copy.deepcopy(E); quieto(caixa.responde, E1, xid, 'a'); b0, p0 = E1['gente'][de]['moedas'], E1['gente'][pid]['moedas']; j = poe(E1, o['tipo'], o['cat'], dono=pid, **({'familia': o['familia']} if o['tipo'] == 'arma' else dict(material='malha', cobre=o['cobre']) if o['tipo'] == 'armadura' else {})); E1['gente'][pid]['lugar'] = o['lugar']; diz(quieto(unica_gente.entrega, E1, pid, j))
    R['entregue: a prata sai da bolsa de quem pediu'] = b0 - E1['gente'][de]['moedas'] == o['prata'] == E1['gente'][pid]['moedas'] - p0; NL._usa(E1); R['e quem recebeu passa a usar'] = bool(E1['itens']['itens'][j].get('uso')); R['a prata do mundo é a mesma'] = mercado.prata_do_mundo(E1) == m0
    E1['relogio']['dia'] += 40; NL.feito(E1, [k], 'missao', E1['gente'][k]['lugar'], 'cumpriu outra missão'); E1['relogio']['dia'] += 4; NL._carta(E1); L = [y['de'] for _, y in _cartas(E1)]; diz('a seguinte:', [(y['de'], y['pede']) for _, y in _cartas(E1)]); R[f'a carta seguinte é de outra pessoa ({L})'] = de not in L
    E2 = copy.deepcopy(E); quieto(caixa.responde, E2, xid, 'a'); E2['relogio']['dia'] = o['ate']; dias(E2, 2); R['não entregue: quem pediu lembra (−2)'] = N.CARTA_FALHA in lembra(E2, de, pid) or not NL._vivo(E2, de)
    E3 = copy.deepcopy(E); m3 = lembra(E3, de, pid); quieto(caixa.responde, E3, xid, 'b'); R['dizer não não ofende'] = lembra(E3, de, pid) == m3
    E4, pid = mundo(); k = aventureiro(E4, 5, 40); sal = regiao.saltos(E4, E4['gente'][pid]['lugar']); longe = max((l for l in sal if E4['lugares'][l].get('pop')), key=lambda l: sal[l]); E4['gente'][k]['lugar'] = longe; poe(E4, 'arma', 1, dono=k, uso='arma', familia='espada'); NL.feito(E4, [k], 'missao', longe, 'cumpriu a missão da prova')
    NL._carta(E4); R[f'a {sal[longe]} estradas, no mesmo dia: a notícia não chegou, e a carta não vem'] = not caixa.abertos(E4) and not NL._linhas(E4, pid); R['o estado inteiro'] = inteiro(E, E1, E2); return _fim('NO6 A CARTA', R)


def _nucleo_de(E, k):
    estado.aplica(E, 'gera', [['item', 'nasce', itens.item('nucleo', 3, 'núcleo Épico de ogro', dono=k, de='ogro', abatido=k)]], texto='o núcleo da prova'); return f"i{E['itens']['seq']:04d}"


def no7():
    import unica_gente
    E, pid = mundo(); R = {}; g = lambda k: E['gente'][k]; k, i = _feito_perto(E, pid); g(k)['moedas'] = 6000; nid = _nucleo_de(E, k); g(pid)['maestria']['forja'] = 3; R['com a mão abaixo da capital, não'] = not NL.nucleo(E, k, nid); g(pid)['maestria']['forja'] = max(4, NL._capital(E)); m0 = mercado.prata_do_mundo(E)
    g(k)['marca'].pop('plano', None); descansa(E, k); rivais.escolhe(E, k); ab = [(x, y) for x, y in caixa.abertos(E) if y['de'] == k]; R['o aventureiro bate à porta antes de ir à capital'] = len(ab) == 1 and rivais.plano(g(k))['o_que'] == 'caca'; xid, x = ab[0]; diz(x['pede'], x['opcoes'], x['motivo'])
    E1 = copy.deepcopy(E); quieto(caixa.responde, E1, xid, 'a'); R['aceito: o núcleo fica com ele'] = E1['itens']['itens'][nid]['dono'] == pid; o = E1['gente'][pid]['marca']['u_obra']['L'][-1]; E1['relogio']['dia'] += 1; j = poe(E1, 'arma', 3, dono=pid, familia=o['familia'], dia=E1['relogio']['dia']); E1['gente'][pid]['lugar'] = o['lugar']
    b0 = E1['gente'][k]['moedas']; quieto(unica_gente.entrega, E1, pid, j); R[f"entregue: paga o trato ({o['prata']})"] = b0 - E1['gente'][k]['moedas'] == o['prata'] > 0; NL._nucleos(E1); R['e a conta fecha'] = NL._oc(E1)['lamina_nucleo'][nid].get('fim') is True; R['a prata do mundo é a mesma'] = mercado.prata_do_mundo(E1) == m0
    E2 = copy.deepcopy(E); quieto(caixa.responde, E2, xid, 'a'); E2['relogio']['dia'] += N.NUCLEO_PRAZO + 1; NL._nucleos(E2); R['não fez, mas o núcleo está inteiro: volta ao dono'] = E2['itens']['itens'][nid]['dono'] == k and not any(not a.get('boa') for a in E2['gente'][pid].get('alcunhas') or [])
    E3 = copy.deepcopy(E); quieto(caixa.responde, E3, xid, 'a'); E3['gente'][pid]['fama'] = 20; del E3['itens']['itens'][nid]; E3['relogio']['dia'] += N.NUCLEO_PRAZO + 1; NL._nucleos(E3); q = E3['gente'][pid]; R['gastou o núcleo e não entregou: fama −10, alcunha ruim, e ele não esquece'] = q['fama'] == 10 and any(not a.get('boa') for a in q['alcunhas']) and N.NUCLEO_FURTO[0] in lembra(E3, k, pid)
    E4 = copy.deepcopy(E); quieto(caixa.responde, E4, xid, 'b'); E4['gente'][k]['marca'].pop('plano', None); descansa(E4, k); rivais.escolhe(E4, k); R['o "não" manda à capital'] = rivais.plano(E4['gente'][k])['o_que'] == 'forja' and E4['itens']['itens'][nid]['dono'] == k
    E5, pid = mundo(); k = aventureiro(E5, 5, 40); E5['gente'][k]['moedas'] = 6000; nid = _nucleo_de(E5, k); E5['gente'][pid]['maestria']['forja'] = 8; R['sem o nome lá, não'] = not NL.nucleo(E5, k, nid); R['o estado inteiro'] = inteiro(E, E1, E2, E4); return _fim('NO7 O NÚCLEO QUE BATE À PORTA', R)


def no8():
    import viagem
    E, pid = mundo(); R = {}; g = lambda k: E['gente'][k]; t = lambda i: E['itens']['itens'][i]; aqui = g(pid)['lugar']; est, o = regiao.estradas(E, aqui)[0]; estado.aplica(E, 'mestre', [['lugar', e, 'bando', 'poe', 6 if e == est else 0] for e, _ in regiao.estradas(E, aqui)], texto='a prova'); m0 = mercado.prata_do_mundo(E)
    i = poe(E, 'arma', 1, onde=aqui, familia='espada')
    with com(COMPRA_CHANCE=1.0, MAO_RUIM=1.0): NL._compra(E)
    R['uma em seis: some da prateleira, e está com o bando da estrada'] = t(i)['onde'] == est and not t(i).get('dono') and NL._rec(E, i).get('bando') == est and mercado.prata_do_mundo(E) == m0; mesa = '\n'.join(NL.mesa(E)); diz(mesa); R['a mesa diz que sumiu, sem dizer com quem'] = 'sumiu da prateleira' in mesa and 'Ninguém sabe' in mesa and 'bando' not in mesa
    R['quem sabe é o Mestre'] = 'está com o bando' in str(NL.so_mestre(E)); gu = next((q for q, x in E['gente'].items() if x.get('papel') in ('guarda', 'capitão') and x['estado'] == 'vivo'), None); g(gu)['lugar'] = aqui; viz = [q for q, x in E['gente'].items() if x['estado'] == 'vivo' and x.get('papel') and q != pid and x['lugar'] in E['lugares'][est]['ponta']]; a0 = sum(sum(lembra(E, q, pid)) for q in viz)
    with com(CRIME_CHANCE=1.0): NL._bandos(E)
    a1 = sum(sum(lembra(E, q, pid)) for q in viz); R[f'o crime pesa no lugar ({a1 - a0})'] = N.CRIME_PESO * N.CRIME_LEMBRAM <= a1 - a0 <= N.CRIME_PESO; R['e corre com o nome dele'] = any('sangraram um carreteiro' in x and g(pid)['nome'] in x for x in noticias_de(E)); ab = [(x, y) for x, y in caixa.abertos(E) if 'saber se é sua' in y['pede']]; R['e o guarda vem perguntar'] = len(ab) == 1; xid, x = ab[0]; diz(x['de'], x['pede'], x['opcoes'])
    E1 = copy.deepcopy(E); f0 = NL.patrulha(E1, gu); quieto(caixa.responde, E1, xid, 'a'); R[f'ajudou: por {N.BUSCA_DIAS} dias a ronda soma +{N.BUSCA_RONDA}'] = NL.patrulha(E1, gu) - f0 == N.BUSCA_RONDA; b1 = sum(sum(lembra(E1, q, pid)) for q in viz); estado.aplica(E1, 'mestre', [['lugar', est, 'bando', 'poe', 0]], texto='caíram'); NL.ronda(E1, gu, est, 6); y = E1['itens']['itens'][i]
    R['a ronda traz a peça de volta, e o lugar sabe que ele ajudou'] = y['onde'] != est and not NL._rec(E1, i).get('bando') and sum(sum(lembra(E1, q, pid)) for q in viz) > b1; diz(y['historia'][-1]); E1['relogio']['dia'] += N.BUSCA_DIAS; R['depois, a ronda volta ao que era'] = NL.patrulha(E1, gu) <= (y['cat'] if y.get('dono') == gu else 0)
    cre = {True: 0, False: 0}
    for s_ in range(40):
        E2 = copy.deepcopy(E); E2['relogio']['semente'] = s_; a = sum(lembra(E2, x['de'], pid)); quieto(caixa.responde, E2, xid, 'b'); NL._nega(E2); cre[sum(lembra(E2, x['de'], pid)) == a] += 1
    R[f'negou: acreditam em metade das vezes ({cre[True]} de 40)'] = 10 <= cre[True] <= 30; E2 = copy.deepcopy(E); E2['itens']['itens'][i]['sinete'] = True; a = sum(lembra(E2, x['de'], pid)); quieto(caixa.responde, E2, xid, 'b'); NL._nega(E2); R['com o sinete nela, nunca'] = sum(lembra(E2, x['de'], pid)) == a + N.NEGA_PESO
    # na estrada: um deles traz a peça, luta com ela, e quem o derruba a leva
    pasta = tempfile.mkdtemp(); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = pasta; K = RG.VIAGEM; guarda = (K['base'], K['bicho'], K['grupo'], K['nivel']); K['base'] = {1: 1.0, 2: 1.0, 3: 1.0}; K['bicho'] = 0.0; K['grupo'] = (2, 2); K['nivel'] = {1: (1, 1), 2: (1, 1), 3: (1, 1)}
    try:
        E3 = copy.deepcopy(E); estado.aplica(E3, 'mestre', [['lugar', est, 'bando', 'poe', 2], ['lugar', est, 'passa', 'poe', None]], texto='a prova'); g3 = E3['gente'][pid]; g3['nivel'] = 60; g3['atributos'].update({a: 90 for a in ('Força', 'Agilidade', 'Vigor', 'Vontade')}); g3['maestria'].update(espada=6); g3['treino'].update(espada=10 ** 4)
        poe(E3, 'arma', 2, dono=pid, uso='arma', familia='espada'); poe(E3, 'armadura', 2, dono=pid, uso='veste', material='malha', cobre=['tronco', 'braços', 'pernas']); descansa(E3, pid); out = quieto(viagem.ir, E3, pid, o); diz(out); enc = E3['gente'][pid]['marca']['viagem']['encontro']; R['o encontro diz que um deles traz a peça'] = enc.get('peca') == i and 'um deles traz' in out
        quieto(viagem.atacar, E3, pid); import json; S = json.load(open(estado.arq_abre(E3['gente'][pid]['marca']['viagem']['luta']), encoding='utf-8')); quem = E3['gente'][pid]['marca']['viagem']['encontro'].get('peca_com'); w = next(z for z in S['L'] if z['nome'] == quem)['arma']; R['ele luta com ela: a família e a categoria'] = w['cat'] == 1 and w['nome'].startswith('espada'); out = ''
        for _ in range(30):
            if (E3['gente'][pid]['marca'].get('viagem') or {}).get('fase') != 'luta': break
            out = quieto(viagem.luta, E3, pid, ['Prova: atacar'])
        diz(out.splitlines()[-4:]); y = E3['itens']['itens'][i]; R['quem o derruba fica com ela'] = (y.get('dono') == pid and 'agora é de Prova' in out) or ('fugiu com el' in out and y['onde'] == est); R['o estado inteiro, na estrada'] = inteiro(E3)
    finally:
        K['base'], K['bicho'], K['grupo'], K['nivel'] = guarda; shutil.rmtree(pasta)
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
    E4, pid = mundo(); k = aventureiro(E4, 5, 40); lid = E4['gente'][k]['lugar']; e4 = regiao.estradas(E4, lid)[0][0]; estado.aplica(E4, 'mestre', [['lugar', e4, 'bando', 'poe', 4]], texto='a prova'); L = [poe(E4, 'arma', 1, dono=k, uso='arma', familia='espada'), poe(E4, 'escudo', 1, dono=k, uso='escudo'), poe(E4, 'armadura', 1, dono=k, uso='veste', material='malha', cobre=['tronco'])]
    for d, j in enumerate(L[:2]): NL.feito(E4, [k], 'missao', lid, 'fez a da prova') if d == 0 else None
    with com(LADRAO_CHANCE=1.0):
        E4['itens']['itens'][L[2]]['uso'] = None; E4['mundo']['oculto']['lamina'][L[2]].update(n=0); NL._ladrao(E4); R['com duas de feito, o ladrão não vem'] = all(E4['itens']['itens'][j]['dono'] == k for j in L); E4['mundo']['oculto']['lamina'][L[2]].update(n=1); NL._ladrao(E4)
    foi = [j for j in L if E4['itens']['itens'][j].get('dono') != k]; R['com três, uma some à noite'] = len(foi) == 1 and (E4['lugares'][E4['itens']['itens'][foi[0]]['onde']].get('bando') or 0) > 0; diz(E4['itens']['itens'][foi[0]]['historia'][-1] if foi else ''); R['o estado inteiro'] = inteiro(E, E1, E4); return _fim('NO8 A MÃO RUIM', R)


_ALC = dict(lobo=dict(nome='Mata-Lobo', tipo='frente'), forja=dict(nome='o Ferreiro da Rara', tipo='obra', oficio='forja'), couro=dict(nome='o Coureiro da Rara', tipo='obra', oficio='couro'), encanto=dict(nome='o Runeiro da Rara', tipo='obra', oficio='encanto'), alquimia=dict(nome='o Boticário da Rara', tipo='obra', oficio='alquimia'),
            cova=dict(nome='o que limpou a Cova', tipo='masmorra'), rei=dict(nome='o Campeão do Rei', tipo='torneio'), gente=dict(nome='Mata-Quirino', tipo='frente'), ruim=dict(nome='Mão-Leve', tipo='furto', boa=False))
def _tem(E, pid, *q): E['gente'][pid]['alcunhas'] = [dict(dict(dia=1, onde=E['gente'][pid]['lugar'], boa=True), **_ALC[x]) for x in q]
def _usa(E, pid, q): _tem(E, pid, q); E['gente'][pid]['marca']['titulo'] = dict(nome=_ALC[q]['nome'], dia=1)


def no9():
    import masmorra, caca, manha, viagem
    E, pid = mundo(); R = {}; p = lambda: E['gente'][pid]; descansa(E, pid); _tem(E, pid, 'lobo', 'forja', 'ruim'); R['nenhum vale sem escolha'] = NL.titulo(E, p()) == (None, None) and 'nenhum vale agora' in str(NL.linha_titulo(E, pid)); tr = lambda n: NL.troca(E, pid, n)
    R['recusa a ruim'] = 'é alcunha ruim' in (recusa(tr, 'Mão-Leve') or ''); R['recusa a que não tem'] = 'não tem a alcunha' in (recusa(tr, 'Papa-Fina') or ''); R['recusa largar o que não usa'] = 'não usa título' in (recusa(tr, 'nenhum') or ''); out = quieto(tr, 'mata-lobo'); diz(out); R['vale, e a mesa diz o ganho e o preço'] = NL.titulo(E, p())[0]['nome'] == 'Mata-Lobo' and '+7% de dano contra lobos' in out and '2 a menos' in out
    R['uma por vez, uma troca por semana'] = 'uma vez a cada 7 dias' in (recusa(tr, 'o Ferreiro da Rara') or ''); E['relogio']['dia'] += 7; l0 = p()['lugar']; ermo = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo'); p()['lugar'] = ermo; R['só num povoado'] = 'povoado' in (recusa(tr, 'o Ferreiro da Rara') or ''); p()['lugar'] = l0; quieto(tr, 'o Ferreiro da Rara'); R['trocou'] = NL.titulo(E, p())[0]['nome'] == 'o Ferreiro da Rara'
    p()['alcunhas'] = [a for a in p()['alcunhas'] if a['nome'] != 'o Ferreiro da Rara']; R['perdeu a alcunha, perdeu o título'] = NL.titulo(E, p()) == (None, None); p()['marca'].pop('titulo')
    tec = lambda of: next(x['soma'] for x in oficio.partes_da_obra(E, pid, 0, of) if x['parte'] == 'tecnica'); um = lambda of: oficio.conta(E, pid, 0, of)['soma']; base = {of: tec(of) for of in ('forja', 'couro')}; b1 = {of: um(of) for of in ('encanto', 'alquimia')}
    for of in ('forja', 'couro', 'encanto', 'alquimia'):
        _usa(E, pid, of); R[f'a de {of}: +1 só no ofício dela'] = {x: tec(x) - base[x] for x in base} == {x: int(x == of) for x in base} and {x: um(x) - b1[x] for x in b1} == {x: int(x == of) for x in b1}
    _usa(E, pid, 'cova'); a = masmorra._do_fundo(E, pid); p()['marca'].pop('titulo'); R['a da masmorra: +2 para achar armadilha'] = a - masmorra._do_fundo(E, pid) == 2; _usa(E, pid, 'rei'); R['a do torneio: +2 de coragem'] = estado.lutador(E, pid)['titulo'].get('coragem') == 2; _usa(E, pid, 'gente'); R['a de quem matou gente de nome: +2 de coragem'] = estado.lutador(E, pid)['titulo'].get('coragem') == 2
    S = luta.nova([estado.lutador(E, pid)], [P._g('Alvo', None, 20, 0, 0)], 'perto', quieto=True); c1 = luta._fixo(S, S['L'][0], 'coragem'); p()['marca'].pop('titulo'); S = luta.nova([estado.lutador(E, pid)], [P._g('Alvo', None, 20, 0, 0)], 'perto', quieto=True); R['e a coragem entra na conta da luta'] = c1 - luta._fixo(S, S['L'][0], 'coragem') == 2
    _usa(E, pid, 'lobo'); d = estado.lutador(E, pid); B = rivais._bando('lobo', 1, random.Random(1)) + [P._g('Gente', None, 5, 0, 0)]; S = luta.nova([d], B, 'perto', quieto=True); f = S['L'][0]; lobo = next(x for x in S['L'] if x.get('bicho') == 'lobo'); gen = next(x for x in S['L'] if x['nome'] == 'Gente'); R['a Mata-Lobo: o dano a mais só contra lobo'] = NL.dano(f, lobo) == N.TITULO_DANO and NL.dano(f, gen) == 0; f2, l2 = __import__('json').loads(__import__('json').dumps([f, lobo], default=str)); R['e segue valendo na luta retomada noutro processo (o arquivo da luta)'] = NL.dano(f2, l2) == N.TITULO_DANO
    aqui = (caca._soma(E, p(), 'fuga'), manha._a_mais(E, p(), 'escondido'), manha._a_mais(E, p(), 'achar'), viagem._fuga_diz(E, pid)); p()['marca'].pop('titulo'); sem = (caca._soma(E, p(), 'fuga'), manha._a_mais(E, p(), 'escondido'), manha._a_mais(E, p(), 'achar'), viagem._fuga_diz(E, pid)); R['o preço: −2 em fugir e em se esconder, e só neles'] = (aqui[0] - sem[0], aqui[1] - sem[1], aqui[2] - sem[2]) == (-2, -2, 0) and aqui[3] != sem[3]
    _usa(E, pid, 'lobo'); sal = regiao.saltos(E, l0); longe = max((l for l in sal if E['lugares'][l].get('pop')), key=lambda l: sal[l]); p()['alcunhas'][0].update(dia=E['relogio']['dia'], onde=longe); R[f'onde o nome ainda não chegou ({sal[longe]} estradas), ninguém o reconhece'] = NL.reconhece(E, p()) == 0; E['relogio']['dia'] += sal[longe]; R['chegou: reconhecem'] = NL.reconhece(E, p()) == N.TITULO_RECONHECE
    ds = {k: NL.efeito(dict(nome=d['alcunha'][:1].upper() + d['alcunha'][1:] if not d['alcunha'].startswith('o ') else d['alcunha'], boa=True, tipo='feito')) for k, d in TD.FEITOS.items()}; R[f'a alcunha de cada feito primeiro vale como título ({sum(map(bool, ds.values()))} de {len(ds)})'] = all(ds.values()); diz({k: v and v['diz'] for k, v in ds.items()})
    mata = {n: (NL.efeito(dict(nome='Mata-' + n, boa=True, tipo=q)) or {}).get('diz', '') for n, q in (('Lobo', 'frente'), ('Lobisomem', 'frente'), ('Serpe', 'dragao'), ('Xamã', 'chefe'), ('Vampiro', 'chefe'))}; diz(mata); R['o X da Mata-X, no plural certo'] = 'contra lobos' in mata['Lobo'] and 'lobisomens' in mata['Lobisomem'] and 'dragões' in mata['Serpe'] and 'goblins' in mata['Xamã'] and 'vampiros' in mata['Vampiro']
    R['o estado inteiro'] = inteiro(E); return _fim('NO9 O TÍTULO QUE VALE', R)


def _vence(fa, fb, n, seed):
    """quantas vezes em cem o lado A vence, com os lados trocados a cada luta"""
    v = 0
    for i in range(n):
        luta.semente(seed + i); a, b = fa(), fb(i); S = luta.nova(a, b, 'perto', quieto=True) if i % 2 == 0 else luta.nova(b, a, 'perto', quieto=True); quieto(luta.corre, S); eu = 'A' if i % 2 == 0 else 'B'; v += 1 if S['fim'] == eu else 0.5 if S['fim'] not in ('A', 'B') else 0
    return 100 * v / n
def _bicho(esp, n):
    import bichos, criaturas, tabelas_bichos as TB
    def f(i): B = rivais._bando(esp, n, random.Random(i)); return B if esp in TB.ESPECIES else [criaturas.no_cenario(b) for b in B]
    return f


NO10_CASOS = (('lobo', 1, 0, 'alabarda', 79), ('urso', 1, 1, 'espada', 40), ('urso', 1, 1, 'alabarda', 10), ('lobo', 3, 1, 'alabarda', 33), ('goblin', 4, 0, 'alabarda', 24), ('orc', 2, 1, 'espada', 40))
def no10(n):
    R = {}; out = []; folga = 177 / n ** 0.5; tit = {}       # a folga: dois erros e meio do sorteio, na diferença de duas contas de n lutas
    for esp, q, c, arma, nv in NO10_CASOS:                   # a luta de meio a meio: é onde um número a mais mais pesa
        g = lambda **k: [dict(P._g('A', None, nv, c, c, 'igual', arma), **k)]; a = _vence(g, _bicho(esp, q), n, 1000); b = _vence(lambda: g(titulo=dict(nome='x', mata=[esp], n=N.TITULO_DANO)), _bicho(esp, q), n, 1000); tit.setdefault(esp, []).append(b - a); out.append(f'{q} {esp} ({arma}, de {a:.0f}%) {b - a:+.1f}')
    for esp, L in tit.items(): m = sum(L) / len(L); f_ = folga / len(L) ** 0.5; R[f'o título Mata-{esp}: {m:+.1f} (de 0 a +5, folga {f_:.1f})'] = -f_ <= m <= 5 + f_
    m = sum(map(sum, tit.values())) / len(NO10_CASOS); f_ = folga / len(NO10_CASOS) ** 0.5; R[f'os quatro, em média: {m:+.1f}'] = -f_ <= m <= 5 + f_; soma = 0; out.append(f'a média {m:+.1f}')
    for nv in (10, 30, 80):
        i = lambda **k: [dict(P._g('A', None, nv, 1, 1), **k)]; a = _vence(i, lambda j: [P._g('B', None, nv, 1, 1)], n, 5000); b = _vence(lambda: i(titulo=dict(nome='x', coragem=2)), lambda j: [P._g('B', None, nv, 1, 1)], n, 5000); soma += b - a; out.append(f'coragem (nível {nv}) {b - a:+.1f}')
    f_ = folga / 3 ** 0.5; R[f'o título de coragem: {soma / 3:+.1f}'] = -f_ <= soma / 3 <= 5 + f_
    igual = 0
    for s_ in range(20):
        def cena(**k): luta.semente(s_); S = luta.nova([dict(P._g('A', None, 20, 1, 1), **k), P._g('C', None, 20, 1, 1)], _bicho('lobo', 3)(s_), 'perto', quieto=True); quieto(luta.corre, S); return S['fim'], S['r'], [(f['nome'], f['estado'], f['pv']) for f in S['L']]
        igual += cena() == cena(titulo=dict(nome='x', mata=['dragão'], n=N.TITULO_DANO))
    R['o título que não fala do inimigo não muda um golpe (20 lutas)'] = igual == 20
    def alvo(**k):                                           # o preço: a espécie o procura primeiro
        q = 0
        for s_ in range(30):
            luta.semente(s_); S = luta.nova([P._g('C', None, 20, 1, 1), dict(P._g('A', None, 20, 1, 1), **k)], _bicho('lobo', 3)(s_), 'perto', quieto=True); quieto(luta.corre, S); L = {f['nome']: f for f in S['L']}; q += (L['A']['pvmax'] - L['A']['pv']) - (L['C']['pvmax'] - L['C']['pv'])
        return q / 30
    x0, x1 = alvo(), alvo(titulo=dict(nome='x', mata=['lobo'], n=N.TITULO_DANO)); R[f'o preço da Mata-X: apanha mais que o companheiro ({x0:+.0f} → {x1:+.0f} de PV)'] = x1 > x0; nome, deu, ok = _fim('NO10 A FAIXA DOS TÍTULOS NA LUTA', R); return nome, deu + ' · ' + ' · '.join(out) + f' (cada conta destas, ±{folga:.0f}: é o sorteio de {n} lutas; com 4.000 de cada lado e o mesmo dado, a Mata-X vai de 0 a +4)', ok


def _limpo(t): return ' '.join(re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()).split())


def no11():
    R = {}; ruins = []
    for k, (quem, t) in N.BOATOS.items():
        d = TD.FEITOS[k]; tx = _limpo(quem + ' ' + t); nus = [re.sub(r'^(o|a|as|os) (que )?', '', _limpo(d[x])) for x in ('dom', 'alcunha')]
        if any(x in tx for x in nus) or re.search(r'\b(dom|alcunha|titulo|feito primeiro)\b', tx): ruins.append(k)
    R[f'os {len(N.BOATOS)} boatos: um para cada feito, e nenhum diz o nome do dom nem a alcunha {ruins or ""}'] = set(N.BOATOS) == set(TD.FEITOS) and not ruins
    E, pid = mundo(); g = lambda k: E['gente'][k]; vistos = []; mesas = 0; d0 = E['relogio']['dia']; certo = True; correu = None
    for _ in range(400):
        E['relogio']['dia'] += 1; NL._boato(E); b = NL._bo(E); m = [t for t in NL.mesa(E) if 'O que se conta' in t]; mesas += bool(m)
        if b.get('dia') == E['relogio']['dia'] and b.get('k'): vistos.append((b['dia'], b['k'])); certo &= b['k'] in dons.feitos_vale(E) and dons.feito_aberto(E, b['k']) and len(m) == 1; correu = correu or (b.get('corre') and NL.diz_boato(E))
    diz(vistos); diz(NL.diz_boato(E, sempre=True)); diz(correu); R['o primeiro vem na semana, depois um por mês'] = vistos[0][0] - d0 in (N.BOATO_PRIMEIRO, N.BOATO_PRIMEIRO + 1) and all(y[0] - x[0] >= N.BOATO_CADA for x, y in zip(vistos, vistos[1:])) and vistos[1][0] - vistos[0][0] == N.BOATO_CADA; R['só de feito que vale neste mundo e ainda está aberto'] = certo; R[f'o mesmo, só {N.BOATO_DE_NOVO} dias depois'] = all(y[0] - x[0] >= N.BOATO_DE_NOVO for a_, x in enumerate(vistos) for y in vistos[a_ + 1:] if x[1] == y[1]) and len({x[1] for x in vistos}) >= 3
    R[f'na mesa por {N.BOATO_MESA} dias, depois só no `dons.py ver`'] = mesas <= len(vistos) * (N.BOATO_MESA + 1) + N.BOATO_MESA and bool(NL.diz_boato(E, sempre=True)); k = NL._bo(E)['k']; E['mundo'].setdefault('feitos', {})[k] = dict(quem=pid, dia=E['relogio']['dia']); E['relogio']['dia'] += 1; NL._boato(E); R['ele mesmo fez: o boato se cala'] = NL._bo(E).get('fim') == pid and NL.diz_boato(E, sempre=True) == ''
    fez = foi = 0; frase = certo = True
    for s_ in range(120):                                    # o rival que ouviu, e corre
        E2, pid = mundo(); E2['relogio']['semente'] = s_; q = aventureiro(E2, 5, 60); casa = E2['gente'][pid]['lugar']; E2['gente'][q]['lugar'] = casa if s_ % 2 else next(l for l, z in sorted(regiao.saltos(E2, casa).items()) if z == 2 and E2['lugares'][l].get('pop')); ab = [x for x in dons.feitos_vale(E2) if dons.feito_aberto(E2, x)]
        if not ab: continue
        E2['mundo']['oculto']['boato'] = dict(eu=pid, dia=E2['relogio']['dia'] - 20, k=ab[0], onde=g(pid)['lugar'], corre=q, quem=q, ate=E2['relogio']['dia']); foi += 1; NL._boato(E2); b = NL._bo(E2); dele = b.get('fim') == q; fez += dele; certo &= dele == (not dons.feito_aberto(E2, ab[0])) and dele == (ab[0] in dons.feitos(E2['gente'][q])); dito = lambda: f"{E2['gente'][q]['nome']} fez primeiro" in NL.diz_boato(E2, sempre=True)
        if dele: ja = dito(); E2['relogio']['dia'] += 1; um = dito(); E2['relogio']['dia'] += 1; frase &= (ja, um, dito()) == ((True,) * 3 if s_ % 2 else (False, False, True))
    R[f'o rival consegue uma vez em quatro ({fez} de {foi})'] = abs(fez / foi - N.BOATO_CONSEGUE) < 0.13; R['fez primeiro: o feito fecha e o dom é dele'] = certo; R['a mesa o diz quando a notícia chega (ali, na hora; a duas estradas, dois dias depois)'] = frase; R['o estado inteiro'] = inteiro(E, E2); return _fim('NO11 O BOATO DE GLÓRIA', R)


def no12():
    import provas_oficio as PO, unica_gente
    E, pid = mundo(); R = {}; p = lambda: E['gente'][pid]; I = lambda i: E['itens']['itens'][i]; descansa(E, pid); at0 = dict(p()['atributos']); esp = lambda c, fam='espada': oficio.molde('arma', c, familia=fam); faces = ([19, ], [19, ], [18, ], [18, ])
    def obra(E, peca, *fs, **k): descansa(E, pid); return quieto(PO.obra_de, E, peca, *(fs or faces), quem=pid, **k)
    r = obra(E, esp(1), [12], [12], [12], [12]); R['a Incomum não dá orgulho'] = p()['atributos'] == at0 or 'ORGULHO' not in r['texto']; at0 = dict(p()['atributos']); r = obra(E, esp(2)); i = r['item']; t = [x for x in r['texto'].splitlines() if 'ORGULHO' in x]; diz(r['sai'], t); o = NL._org(p()); R['saiu a Rara, a primeira da vida'] = r['sai'] == 2 and len(t) == 1 and 'A primeira Rara da sua vida' in t[0]
    at, n = o['pecas'][i][0]; melhor = max(r['rolagem']['partes'], key=lambda y: (sum(y['dado']), y['soma'])); R[f'+{n} em {at}, da parte de melhor dado ({melhor["parte"]})'] = n == 1 and at in {a[0] for q in oficio.partes_da_obra(E, pid, 2) if q['parte'] == melhor['parte'] for a in q['atributos']} and f'{at} +1' in t[0] and p()['atributos'][at] - at0[at] >= 1; R['o orgulho ficou na peça certa'] = I(i)['cat'] == 2 and I(i)['feito_por'] == pid
    r2 = obra(E, esp(2, 'machado')); R['só a primeira conta'] = r2['sai'] == 2 and 'ORGULHO' not in r2['texto'] and NL._org(p())['total'] == 1; v = NL.voce(E); diz(v); ps = oficio.partes_da_obra(E, pid, 2); onde = {q: NL._atributo(p(), dict(partes=[dict(y, dado=[20 if y['parte'] == q else 5]) for y in r['rolagem']['partes']]), ps) for q in [y['parte'] for y in ps]}; diz(onde); R['cada parte pode ser a do orgulho, e a dela é a dela'] = all(x[0] == q and x[1] in {a[0] for y in ps if y['parte'] == q for a in y['atributos']} for q, x in onde.items()) and len({x[1] for x in onde.values()}) >= 3
    R['a mesa diz quanto tem, e o que o leva embora'] = len(v) == 1 and f'ORGULHO: +1 de {N.ORGULHO_TETO} · vai embora' in v[0] and i in v[0]
    E1 = copy.deepcopy(E); a1 = E1['gente'][pid]['atributos'][at]; out = quieto(mercado.vender_peca, E1, pid, i); out = out if isinstance(out, str) else str(out); diz(out); R['vendida na loja, o ponto vai com ela'] = E1['gente'][pid]['atributos'][at] == a1 - 1 and 'O orgulho foi com ela' in out and NL._org(E1['gente'][pid])['total'] == 1 and not NL._org(E1['gente'][pid])['pecas'] and NL.voce(E1) == [f'ORGULHO: +0 de {N.ORGULHO_TETO} (na vida já ganhou 1)']
    E2 = copy.deepcopy(E); k = aventureiro(E2, 5, 40); E2['gente'][k]['lugar'] = E2['gente'][pid]['lugar']; a2 = E2['gente'][pid]['atributos'][at]; quieto(NL.da, E2, pid, k, i); R['dada, o ponto fica'] = E2['gente'][pid]['atributos'][at] == a2 and 'vai embora' not in str(NL.voce(E2))
    E3, _ = mundo(); ten = lambda c: oficio.molde('ferramenta', c, oficio='tenaz'); r3 = obra(E3, ten(0), [20, 2], [20, 2], [2], [2]); j = r3['item']; a3 = NL._org(E3['gente'][pid]); diz([x for x in r3['texto'].splitlines() if 'ORGULHO' in x], a3); r4 = obra(E3, ten(2), reforca=j); a4 = NL._org(E3['gente'][pid]); diz(r4['item'], a4)      # (a tenaz: a peça de luta só se reforça com o laço da bancada)
    R['no reforço, o orgulho passa à peça nova'] = j in a3['pecas'] and j not in E3['itens']['itens'] and j not in a4['pecas'] and a4['pecas'][r4['item']][:len(a3['pecas'][j])] == a3['pecas'][j] and a4['total'] == sum(n_ for L_ in a4['pecas'].values() for _, n_ in L_)
    # as contas de cima, uma a uma (a prova chama o gancho com a peça já nascida)
    def nasce(E, cat, prima=False, tipo='arma', **k):
        ef = []; it = itens.item(tipo, cat, dono=pid, feito_por=pid, **({'familia': 'espada'} if tipo == 'arma' else {}), **k); rr = r['rolagem'] if tipo == 'arma' else dict(atributo='Afinidade', total=60); t = NL.orgulho(E, pid, it, rr, dict(sobe=True) if prima else {}, ef, partes=oficio.partes_da_obra(E, pid, 2) if tipo == 'arma' else None)
        estado.aplica(E, 'forjar', [['item', 'nasce', it]] + ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto='a obra da prova'); return t
    E4 = copy.deepcopy(E); [E4['gente'][pid]['atributos'].update({a: 40}) for a in list(E4['gente'][pid]['atributos'])]; L = [nasce(E4, c) for c in (3, 4, 5, 6)]; diz(*L); tt = [int(re.search(r'\+(\d+) \(o ORGULHO', x).group(1)) for x in L]; R[f'a primeira de cada categoria: {tt}, e o teto de {N.ORGULHO_TETO} na vida'] = tt == [2, 4, 8, 5] and NL._org(E4['gente'][pid])['total'] == N.ORGULHO_TETO
    R['no teto, a obra-prima já não soma'] = nasce(E4, 2, True) == '' and NL._org(E4['gente'][pid])['total'] == N.ORGULHO_TETO; E5 = copy.deepcopy(E); L = [nasce(E5, 1, True) for _ in range(7)]; diz(L[0]); R['cinco obras-primas contam, a sexta não'] = [bool(x) for x in L] == [True] * 5 + [False] * 2 and NL._org(E5['gente'][pid])['primas'] == N.ORGULHO_PRIMAS
    E6, _ = mundo(); a6 = E6['gente'][pid]['atributos']['Afinidade']; t = nasce(E6, 2, tipo='amuleto'); diz(t); R['o amuleto (um dado só): vai no atributo do dado'] = E6['gente'][pid]['atributos']['Afinidade'] == a6 + 1 and 'O melhor dado' not in t; E7, _ = mundo(); q = E7['gente'][pid]; q['jogador'] = False; ef = []; R['quem não é o personagem não tem'] = NL.orgulho(E7, pid, itens.item('arma', 2, dono=pid, feito_por=pid, familia='espada'), r['rolagem'], {}, ef) == '' and not ef
    R['o estado inteiro'] = inteiro(E, E1, E2, E4, E5, E6); return _fim('NO12 O ORGULHO DA OBRA', R)


def no13():
    import encomendas, inspect
    E, pid = mundo(); R = {}; aqui = E['gente'][pid]['lugar']; ks = [k for k in rivais.rivais(E) if NL._lutador(E, k, NL._por_dono(E))][:8]
    for n_, k in enumerate(ks): E['gente'][k]['lugar'] = aqui if n_ < 5 else E['gente'][k]['lugar']; poe(E, 'arma', 1, dono=k, uso='arma', familia='espada'); E['mundo']['oculto'].setdefault('lamina', {})[f"i{E['itens']['seq']:04d}"] = dict(dia=E['relogio']['dia'], onde=E['gente'][k]['lugar'], como='comprada', quem=k, contra=['lobo', 1], antes=0.1, depois=0.5)
    for k in ks: NL.feito(E, [k], 'missao', E['gente'][k]['lugar'], 'cumpriu a missão da prova')
    m = NL.mesa(E); diz('\n'.join(m)); R['o nome do bloco e até três linhas'] = m[0] == '**SUAS PEÇAS NO MUNDO**' and 2 <= len(m) <= 1 + N.MESA_LINHAS; R[f"o bloco cheio cabe em mil bytes ({len(chr(10).join(m).encode())})"] = len('\n'.join(m).encode()) <= 1000; R['a linha das peças alheias é uma só'] = 'Em mão alheia' in m[-1] and not any('mão alheia' in x for x in encomendas.mesa(E))
    longe = [k for k in ks if E['gente'][k]['lugar'] != aqui]; dito = '\n'.join(NL._linhas(E, pid) and [x for _, x in NL._linhas(E, pid)]); R['o que houve longe, hoje, ainda não chegou'] = not any(E['gente'][k]['nome'] + ' cumpriu' in dito for k in longe); E['relogio']['dia'] += 12; dito = '\n'.join(x for _, x in NL._linhas(E, pid)); R['doze dias depois, chegou'] = all(E['gente'][k]['nome'] + ' cumpriu' in dito for k in longe if regiao.saltos(E, E['gente'][k]['lugar']).get(aqui, 99) <= 12)
    E['relogio']['dia'] += 60; R['o velho sai da mesa, e fica no livro'] = not [x for x in NL.mesa(E) if x.startswith('- Dia')] and 'NA MÃO DE QUEM' in NL.livro(E); E1 = copy.deepcopy(E); mesa = turno.mesa(E1); E2 = copy.deepcopy(E); E2['mundo']['oculto'].pop(NL.MARCO); mais = len(mesa.encode()) - len(turno.mesa(E2).encode()); R[f'na mesa inteira, a regra soma {mais} bytes (até 1.000)'] = 0 < mais <= 1000 and mesa.count('SUAS PEÇAS NO MUNDO') == 1
    textos = [str(v) for k, v in vars(N).items() if not k.startswith('_')] + re.findall(r"'[^']{12,}'", inspect.getsource(NL)); R['nenhum travessão nos textos'] = not any(c in t for t in textos for c in ('\u2014', '\u2013')); E2 = copy.deepcopy(E); E2['gente'][pid]['estado'] = 'morto'; R['morto o personagem, o bloco se cala'] = NL.mesa(E2) == []
    arq = os.path.join(estado.AQUI if hasattr(estado, 'AQUI') else os.path.dirname(os.path.abspath(__file__)), 'projeto', 'etapa_310', 'regra_nome.md')
    if os.path.exists(arq):                                  # o texto da regra e a tabela dizem o mesmo
        t = open(arq, encoding='utf-8').read(); O_ = N.ORGULHO; quer = [f'**{N.COMPRA_SEMANA} compras por semana**', f'até **{N.ALCANCE} estradas**', f'em {round(100 * N.GANHO)} pontos ou mais', f'não desce de {N.SENHOR_GUARDA} de prata', f'a cada **{N.FERA_CADA} dias**', f'**+{N.FEITO_FAMA} de fama e {N.FEITO_XP} de experiência**',
            f'até **{N.CARTA_LONGE} estradas**', f'**{N.CARTA_PAGA} do valor**'.replace('.', ','), f'em **{N.CARTA_PRAZO} dias**', f'depois de **{N.CARTA_DE_NOVO} dias**', f'até **{N.NUCLEO_LONGE} estradas**', f'**{N.NUCLEO_PRAZO} dias**', f'lembra (−{-N.NUCLEO_FALHA})', f'−{-N.NUCLEO_FURTO[0]}, {-N.NUCLEO_FURTO[1]} de fama a menos', f'a cada {N.CRIME_CADA} dias no mundo', f'até **{N.CRIME_LEMBRAM} pessoas**', f'por {N.BUSCA_DIAS} dias a ronda dali soma **+{N.BUSCA_RONDA}**', f'**{N.LADRAO_PECAS} peças**',
            f'a cada {N.TITULO_TROCA} dias, num povoado', f'+{round(100 * N.TITULO_DANO)}% de dano', f'+{N.TITULO_ARMADILHA} para achar armadilha', f'+{N.TITULO_CORAGEM} de coragem', f'+{N.TITULO_TECNICA} na Técnica', f'**−{-N.TITULO_RECONHECE} em se esconder e em fugir**', f'Fica {N.BOATO_MESA} dias na mesa', f'depois de {N.BOATO_DE_NOVO} dias', f'de {N.BOATO_CORRE_DIAS[0]} a {N.BOATO_CORRE_DIAS[1]} dias',
            f'Rara +{O_[2]}, Épica +{O_[3]}, Única +{O_[4]}, Lendária +{O_[5]}, Mítica +{O_[6]}', f'até {N.ORGULHO_PRIMAS} na vida', f'**{N.ORGULHO_TETO} na vida**', f'tem até {N.MESA_LINHAS} linhas', f'a compra por {N.COMPRA_RECENTE} dias, o feito por {N.FEITO_RECENTE}']
        fora = [x for x in quer if x not in t]; cola = t.split('## B.')[1].split('---')[0].split('\n\n', 1)[1].strip(); R[f'o texto da regra diz os {len(quer)} números da tabela {fora or ""}'] = not fora; R[f'a cola do Mestre em {len(cola.encode())} bytes, sem travessão'] = len(cola.encode()) <= 450 and '\u2014' not in t
    return _fim('NO13 A MESA', R)


def no14():
    import etapa310, encomendas
    E, pid = mundo(False); R = {}; k = aventureiro(E); i = poe(E, 'arma', 2, dono=k, uso='arma', familia='espada'); _usa(E, pid, 'lobo'); enc = dict(tipo='bando', n=2, nivel=3); antes = copy.deepcopy(E); ef = []
    neutro = dict(leva=NL.leva(E, k) == '', patrulha=NL.patrulha(E, k) == 0, fera=not NL.fera(E, k), nucleo=not NL.nucleo(E, k, i), titulo=NL.titulo(E, E['gente'][pid]) == (None, None), tecnica=NL.tecnica(E, pid, 'forja') == 0, armadilha=NL.armadilha(E, pid) == 0, luta=NL.na_luta(E, pid) is None and 'titulo' not in estado.lutador(E, pid), reconhece=NL.reconhece(E, E['gente'][pid]) == 0,
                  orgulho=NL.orgulho(E, pid, itens.item('arma', 2, dono=pid, feito_por=pid, familia='espada'), {}, dict(sobe=True), ef) == '' and not ef, vendida=NL.vendida(E, pid, i, ef) == '' and not ef, encontro=NL.no_encontro(E, 'x', enc) is enc, mesa=NL.mesa(E) == [], voce=NL.voce(E) == [], mestre=NL.so_mestre(E) == [], linha=NL.linha_titulo(E, pid) == [], boato=NL.diz_boato(E, True) == '', recusa=all('entrada do Nome na Lâmina' in (recusa(f) or '') for f in (lambda: NL.troca(E, pid, 'Mata-Lobo'),)))
    NL.feito(E, [k], 'missao', E['gente'][k]['lugar'], 'x'); NL.ronda(E, k, 'x', 1); [NL.virada(E) for _ in range(3)]; mau = [q for q, v in neutro.items() if not v]; R[f'{len(neutro)} portas caladas {mau or ""}'] = not mau; R['e nada muda no estado'] = E == antes; m0 = mercado.prata_do_mundo(E); n0 = len(E['itens']['itens'])
    ap = lambda tipo, ef, texto, lid=None: estado.aplica(E, tipo, ef, onde=lid, texto=texto); etapa310.das_frentes(E, ap); R['a entrada só põe o marco'] = NL.vale(E) and mercado.prata_do_mundo(E) == m0 and len(E['itens']['itens']) == n0; d = E['mundo']['oculto'][NL.MARCO]; E['relogio']['dia'] += 5; etapa310.das_frentes(E, ap); R['e não entra duas vezes'] = E['mundo']['oculto'][NL.MARCO] == d
    import gera; R['o mundo novo já nasce com ela'] = NL.vale(quieto(gera.mundo, 3)[0]); R['o estado inteiro'] = inteiro(E); return _fim('NO14 SEM O MARCO, NINGUÉM SENTE', R)


def _meio_ano(E, pid, n_pecas, sem=26):
    """{o que houve em `sem` semanas}: as peças dele nas lojas, o personagem quieto na capital"""
    cid = [k for k, l in sorted(E['lugares'].items()) if l.get('pop') and mercado.tem_mercado(E, k)]; fam = ('espada', 'alabarda', 'lança', 'machado', 'arco', 'besta'); G = [k for k, p in E['gente'].items() if p.get('rival') and p['estado'] == 'vivo']
    for j in range(n_pecas): poe(E, 'arma', 1, onde=cid[j % len(cid)], familia=fam[j % len(fam)])
    m0 = mercado.prata_do_mundo(E); nome = E['gente'][pid]['nome']; c = dict(compras=0, feitos=0, noticias=0, mortes=0, cartas=0, paga=0); real = estado.aplica
    def ap(E_, tipo, ef, onde=None, quem=(), texto='', **k):
        x = real(E_, tipo, ef, onde=onde, quem=quem, texto=texto, **k)
        if x is not None: c['compras'] += ' compra ' in texto and tipo == 'rival' and ' de prata' in texto; c['feitos'] += texto.startswith('o nome na lâmina'); c['noticias'] += sum(1 for y in ef if y[:2] == ['mundo', 'noticias'] and nome in str(y[-1]) and ' na mão' in str(y[-1]))
        if x is not None and texto.startswith('a carta de '): c['cartas'] += 1; c['paga'] += E_['mundo']['caixa'][ef[0][2]]['efeitos']['a'][0][4]['L'][-1]['prata']
        return x
    estado.aplica = ap
    try:
        for _ in range(sem * 7):
            descansa(E, pid); dias(E, 1)
    finally: estado.aplica = real
    c['mortes'] = sum(1 for k in G if E['gente'].get(k, {}).get('estado') != 'vivo'); c['prata'] = mercado.prata_do_mundo(E) - m0; c['inteiro'] = inteiro(E); c['vivos'] = len(G); return c


def no15(n):
    R = {}; vezes = max(1, n // 150); T_ = {q: [] for q in ('com', 'sem', 'seis')}
    for s_ in range(vezes):
        for q in T_: E, pid = mundo(q != 'sem'); E['relogio']['semente'] = 500 + s_; T_[q].append(_meio_ano(E, pid, 6 if q == 'seis' else 24)); diz(q, T_[q][-1])
    so = lambda q, x: sum(y[x] for y in T_[q]); R['a prata do mundo é a mesma'] = not any(y['prata'] for L in T_.values() for y in L); R['o estado inteiro'] = all(y['inteiro'] for L in T_.values() for y in L); meses = 6.5 * vezes
    R[f"com 24 peças, no máximo duas compras por semana ({so('com', 'compras')} em {26 * vezes} semanas)"] = 6 * vezes <= so('com', 'compras') <= 52 * vezes; novas = {q: (so(q, 'compras') + so(q, 'noticias')) / meses for q in ('com', 'seis')}; R[f"linhas novas no bloco dele (a compra e o feito com o nome): {novas['com']:.1f} por mês com 24 peças, {novas['seis']:.1f} com 6 (de 1 a 4)"] = all(1 <= x <= 4 for x in novas.values())
    R[f"com 6 peças à venda, saíram {so('seis', 'compras')} de {6 * vezes} em meio ano (pelo menos 4 em cada 6)"] = so('seis', 'compras') >= 4 * vezes; mc, ms = so('com', 'mortes'), so('sem', 'mortes'); R[f"a morte dos aventureiros: {mc} com, {ms} sem, de {so('com', 'vivos')}"] = mc <= ms + 3 * max(1.5, math.sqrt(ms)) and mc / so('com', 'vivos') <= 0.20; R['sem o marco, nenhuma compra e nenhum feito'] = so('sem', 'compras') == so('sem', 'feitos') == so('sem', 'cartas') == 0
    dia = so('com', 'paga') / (182 * vezes); R[f"as cartas ({so('com', 'cartas')}), todas atendidas, somam {dia:.1f} de prata por dia (até 6, a metade do jornal do oficial)"] = 1 <= so('com', 'cartas') <= 7 * vezes and dia <= 6
    nome, deu, ok = _fim('NO15 VINTE E SEIS SEMANAS', R); return nome, deu + ' · ' + ' · '.join(f"{q}: " + ', '.join(f'{x} {so(q, x)}' for x in ('compras', 'feitos', 'noticias', 'cartas', 'mortes')) for q in T_) + f' · as cartas somam {dia:.1f} de prata por dia', ok


def no16():
    """o que a conferência achou e consertou: cada linha destas caía antes"""
    import unica_gente, unica_oficio, unica, provas_oficio as PO
    R = {}; E, pid = mundo(); g = lambda k: E['gente'][k]; t = lambda i: E['itens']['itens'][i]; viva = lambda E_: [x for x, _ in caixa.abertos(E_)]
    # o núcleo: a carta de quem já não o tem; a conta fecha com a entrega, e só com ela; a quem já chamam de ladrão, ninguém o deixa
    k, _ = _feito_perto(E, pid); g(k)['moedas'] = 6000; nid = _nucleo_de(E, k); g(pid)['maestria']['forja'] = max(4, NL._capital(E)); g(pid)['fama'] = 30; NL.nucleo(E, k, nid); xid = next(x for x, y in caixa.abertos(E) if y['de'] == k); outro = next(q for q in rivais.rivais(E) if q != k)
    E1 = copy.deepcopy(E); estado.aplica(E1, 'leilao', [['item', nid, 'dono', 'poe', outro]], texto='o leilão da prova'); NL._nucleos(E1); foi = recusa(caixa.responde, E1, xid, 'a'); R['o núcleo foi a leilão com a carta aberta: ela já não vale, e ele é de quem o comprou'] = xid not in viva(E1) and bool(foi) and E1['itens']['itens'][nid]['dono'] == outro
    E1 = copy.deepcopy(E); estado.aplica(E1, 'rival', [['pessoa', k, 'estado', 'poe', 'morto']], texto='morreu'); NL._nucleos(E1); R['quem escreveu morreu: a carta também já não vale'] = xid not in viva(E1)
    quieto(caixa.responde, E, xid, 'a'); o = g(pid)['marca']['u_obra']['L'][-1]; fim = lambda E_: bool(NL._oc(E_)['lamina_nucleo'][nid].get('fim')); mau = lambda E_: [a['nome'] for a in E_['gente'][pid].get('alcunhas') or [] if not a.get('boa')]
    E1 = copy.deepcopy(E); E1['relogio']['dia'] += 2; poe(E1, 'arma', 3, dono=k, familia=o['familia'], dia=E1['relogio']['dia']); NL._nucleos(E1); R['uma Épica dele na mão de quem pediu, sem a entrega, não fecha a conta'] = not fim(E1)
    def entrega(dia_da_peca, no_dia):
        E_ = copy.deepcopy(E); E_['relogio']['dia'] = no_dia; j = poe(E_, 'arma', 3, dono=pid, familia=o['familia'], dia=dia_da_peca); E_['gente'][pid]['lugar'] = o['lugar']; quieto(unica_gente.entrega, E_, pid, j); estado.aplica(E_, 'mestre', [['item', nid, 'some']], texto='gastou o núcleo noutra'); E_['relogio']['dia'] += 1; NL._nucleos(E_); E_['relogio']['dia'] = o['ate'] + 1; NL._nucleos(E_); return fim(E_) and not mau(E_) and E_['gente'][pid]['fama'] >= 30
    R['entregou a Épica que já tinha pronta: a conta fecha, e ninguém o chama de ladrão'] = entrega(1, E['relogio']['dia'] + 2); R['entregou no último dia: fecha também'] = entrega(o['ate'], o['ate'])
    E1 = copy.deepcopy(E); estado.aplica(E1, 'mestre', [['item', nid, 'some']], texto='gastou'); E1['relogio']['dia'] = o['ate'] + 1; E1['gente'][pid]['marca'].pop('u_obra'); NL._nucleos(E1); n2 = _nucleo_de(E1, k); E1['relogio']['dia'] += 30; R['a quem já chamam de ladrão, ninguém deixa outro núcleo'] = bool(mau(E1)) and not NL.nucleo(E1, k, n2); R['o furto pesa uma vez só em quem o sofreu'] = not any('ouviu falar' in m['o_que'] and m.get('de') == pid for m in E1['gente'][k]['memoria'] if m['dia'] == o['ate'] + 1)
    # a peça com o bando: a resposta que chega depois da peça; negar tem os dois lados; o ladrão; o que se sabe de longe
    E, pid = mundo(); gu = next(q for q, x in E['gente'].items() if x.get('papel') in ('guarda', 'capitão') and x['estado'] == 'vivo'); lid = g(gu)['lugar']; est = regiao.estradas(E, lid)[0][0]; E['lugares'][est]['bando'] = 4; i = poe(E, 'arma', 1, onde=lid, familia='espada'); NL._some(E, t(i), lid, est)
    ee = E['lugares'][est]['em']; jan = itens._janela_mundo(E, t(i)); li = ' '.join(x for _, x in NL._linhas(E, pid)); R['a janela da peça que sumiu não diz quem a tem, nem onde ela anda'] = ee not in jan and 'bando' not in jan and 'sumiu da prateleira' in jan and 'Ninguém sabe quem levou' in li
    E1 = copy.deepcopy(E); estado.aplica(E1, 'rival', NL.viu(E1, dict(peca=i)), texto='o bando fechou o caminho, e um deles a trazia'); jan = itens._janela_mundo(E1, E1['itens']['itens'][i]); li = ' '.join(x for _, x in NL._linhas(E1, pid)); diz(li); R['viu-a na mão de um deles, na estrada: daí em diante a mesa sabe com quem ela está'] = 'Está com o bando' in jan and f'um salteador {estado.de(E1, est)} levava a sua espada' in li and 'Ninguém sabe' not in li
    E1 = copy.deepcopy(E); g1 = E1['gente']; [g1[q].update(papel='mercador') for q in g1 if g1[q].get('papel') in ('guarda', 'capitão')]; longe = max(regiao.saltos(E1, lid).items(), key=lambda y: (y[1], y[0])); g1[pid]['lugar'] = longe[0]
    with com(CRIME_CHANCE=1.0): NL._bandos(E1)
    jan = itens._janela_mundo(E1, E1['itens']['itens'][i]); E1['relogio']['dia'] += longe[1] + 1; ja2 = itens._janela_mundo(E1, E1['itens']['itens'][i]); R[f'o crime feito longe ({longe[1]} estradas) só entra na janela quando a notícia chega'] = 'bando' not in jan and 'na mão do bando, sangrou' in ja2 and 'Está com o bando' in ja2
    with com(CRIME_CHANCE=1.0): NL._bandos(E)
    jan = itens._janela_mundo(E, t(i)); li = ' '.join(x for _, x in NL._linhas(E, pid)); diz(jan); diz(li); R['o guarda perguntou: a mesa já não diz que ninguém sabe'] = 'Está com o bando' in jan and 'Está com o bando' in li and 'Ninguém sabe' not in li
    xid = next(x for x, y in caixa.abertos(E) if 'saber se é sua' in y['pede']); viram = NL._rec(E, i)['viram']; pesa = lambda E_: sum(sum(lembra(E_, q, pid)) for q in viram); E1 = copy.deepcopy(E); ef, _ = NL._volta(E1, i, NL._rec(E1, i), lid); estado.aplica(E1, 'rival', ef, texto='a peça apareceu'); quieto(caixa.responde, E1, xid, 'a'); R['a peça voltou antes da resposta: o livro não a devolve ao bando, e a ronda não ganha nada'] = not NL._rec(E1, i).get('bando') and NL.patrulha(E1, gu) == 0
    quieto(caixa.responde, E, xid, 'b'); a0 = pesa(E)
    E1 = copy.deepcopy(E); estado.aplica(E1, 'rival', [['pessoa', E1['mundo']['caixa'][xid]['de'], 'estado', 'poe', 'morto']], texto='o guarda morreu'); nt = len(E1['turno'].get('notas') or [])
    with com(NEGA_CRE=1.0): NL._nega(E1)
    R['o guarda que morreu antes de ouvir não acredita em nada'] = pesa(E1) == a0 and len(E1['turno'].get('notas') or []) == nt and not (NL._oc(E1).get('lamina_nega') or {}).get(i)
    with com(NEGA_CRE=1.0): NL._nega(E)
    R[f'negou, e o guarda acreditou: o lugar esquece o mal ({a0} → {pesa(E)})'] = a0 < 0 <= pesa(E)
    E, pid = mundo(); k = aventureiro(E, 5, 40); velha = na_mao(E, k); lid = g(k)['lugar']; est = regiao.estradas(E, lid)[0][0]; E['lugares'][est]['bando'] = 3; L = [poe(E, 'arma', 2, dono=k, uso='arma', familia='espada'), poe(E, 'escudo', 0, dono=k), poe(E, 'armadura', 0, dono=k, material='malha', cobre=['tronco'])]
    for i in L: NL.feito(E, [k], 'missao', lid, 'fez a da prova') if t(i).get('uso') else estado.aplica(E, 'rival', [NL._poe(i, dict(n=1))], texto='a prova')
    E1 = copy.deepcopy(E)
    with com(LADRAO_CHANCE=1.0): NL._ladrao(E1)
    R['o ladrão levou a arma da mão: ele volta à que tinha guardada'] = not E1['itens']['itens'][L[0]].get('dono') and na_mao(E1, k) == velha; g(k)['maldicoes'] = [dict(k='mao', de='peça', fonte=L[0], grau=1, dia=1)]
    with com(LADRAO_CHANCE=1.0): foi = recusa(NL._ladrao, E)
    R['a que não larga a mão, o ladrão não leva (e a semana do mundo não para)'] = foi is None and t(L[0]).get('dono') == k and na_mao(E, k) == [L[0]]
    E, pid = mundo(); aqui = g(pid)['lugar']; fora = [q for q in rivais.rivais(E) if g(q)['lugar'] != aqui]; a_ = fora[0]; b_ = next(q for q in fora if g(q)['lugar'] != g(a_)['lugar']); i = poe(E, 'arma', 2, dono=a_, familia='espada'); estado.aplica(E, 'rival', [NL._poe(i, dict(dia=1, onde=g(a_)['lugar'], como='comprada', quem=a_, contra=['lobo', 1], antes=0.1, depois=0.4))], texto='a compra da prova'); E['relogio']['dia'] += 20; sabia = [z[1] for z in NL._alheias(E, pid)]
    estado.aplica(E, 'rival', [['item', i, 'dono', 'poe', b_]], texto='mudou de mão'); R['a peça mudou de mão longe dele: a mesa não diz com quem está antes da notícia'] = sabia == [a_] and not NL._alheias(E, pid) and g(b_)['nome'] not in NL.livro(E)
    # como se diz: ela, ele, e o nome próprio que já traz o artigo
    ela = next(q for q in rivais.rivais(E) if gente._dela(g(q)) and g(q).get('papel') in RG.PAPEL_ELA); g(ela)['lugar'] = aqui; i = poe(E, 'arma', 1, dono=ela, uso='arma', familia='espada'); estado.aplica(E, 'rival', [NL._poe(i, dict(dia=E['relogio']['dia'], onde=aqui, como='comprada', quem=ela, contra=['lobo', 1], antes=0.1, depois=0.4))], texto='a compra da prova'); d = RG.PAPEL_ELA[g(ela)['papel']]; real = rivais.chance_contra; s0 = E['relogio']['semente']; vt = ''
    R[f"a mesa e o livro dizem \"{d}\" dela"] = f"{g(ela)['nome']} ({d}, nível" in str(NL._linhas(E, pid)) and f"({d}, " in NL.livro(E)
    poe(E, 'arma', 1, dono=ela, familia='espada'); diz(NL.mesa(E)); R['duas iguais na mesma mão: a mesa conta, e não repete'] = 'a sua espada (2)' in str(NL.mesa(E)) and 'a sua espada e a sua espada' not in str(NL.mesa(E))
    j = poe(E, 'arma', 0, dono=pid, familia='adaga'); out = quieto(NL.da, E, pid, ela, j); diz(out); R['a que ela já usa serve melhor "nela"'] = 'serve melhor nela' in out
    try:                                                     # (a chance presa no corte da ousadia: quase todas perdem)
        for s_ in range(60):
            E1, _ = mundo(); E1['relogio']['semente'] = s0 + s_; elas = [q for q in rivais.rivais(E1) if gente._dela(E1['gente'][q]) and NL._lutador(E1, q, NL._por_dono(E1))]; q = elas[s_ % len(elas)]; descansa(E1, q); x = poe(E1, 'arma', 1, dono=q, uso='arma', familia='espada')
            rivais.chance_contra = lambda *a, **y: RG.RIVAL['ousadia'][rivais.faixa(E1['gente'][q])] + 1e-9
            if NL.fera(E1, q) and NL._rec(E1, x).get('perdeu'): vt = NL._rec(E1, x)['perdeu']['txt']; break
    finally: rivais.chance_contra = real
    diz(vt); R['e que ela voltou ferida'] = vt.endswith('voltou ferida')
    j = poe(E, 'arma', 1, dono=ela, familia='alabarda', nome='A Fome'); R['a peça de nome próprio com artigo não ganha outro'] = NL.diz_peca(E, t(j), pid) == 'A Fome (da sua mão)'
    cartas = []                                              # a carta do guarda: o arco é "seu", e a de nome próprio se chama pelo nome
    for fam, nm in (('arco', None), ('alabarda', 'A Fome')):
        E1, p1 = mundo(); gu = next(q for q, x in E1['gente'].items() if x.get('papel') in ('guarda', 'capitão') and x['estado'] == 'vivo'); l1 = E1['gente'][gu]['lugar']; est = regiao.estradas(E1, l1)[0][0]; E1['lugares'][est]['bando'] = 4; x = poe(E1, 'arma', 1, onde=l1, familia=fam, nome=nm); NL._some(E1, E1['itens']['itens'][x], l1, est)
        with com(CRIME_CHANCE=1.0): NL._bandos(E1)
        cartas += [y['pede'] + ' | ' + y['opcoes']['a'] for _, y in caixa.abertos(E1) if y['pede'].startswith('saber se é')]
    diz(cartas); R['a carta do guarda: "se é seu o arco", "se é sua A Fome"'] = len(cartas) == 2 and cartas[0].startswith('saber se é seu o arco que ') and 'com ele | é meu' in cartas[0] and cartas[1].startswith('saber se é sua A Fome que ')
    escreve = []                                             # a alcunha como a mão a escreve: sem acento, sem traço, sem o artigo
    for q, txt in (('encanto', 'runeiro da rara'), ('alquimia', 'o boticario da rara'), ('lobo', 'mata lobo')): E1, p1 = mundo(); _tem(E1, p1, q, 'ruim'); escreve.append((recusa(NL.troca, E1, p1, txt), (NL.titulo(E1, E1['gente'][p1])[0] or {}).get('nome')))
    diz(escreve); R['a alcunha se pede sem acento, sem traço e sem o artigo'] = escreve == [(None, 'o Runeiro da Rara'), (None, 'o Boticário da Rara'), (None, 'Mata-Lobo')]
    # o presente: a maldita que não larga a mão; o que fica guardado também entra no livro
    k = aventureiro(E, 7, 14, 'espada') or aventureiro(E); g(k)['lugar'] = aqui; w = na_mao(E, k)[0]; g(k)['maldicoes'] = [dict(k='mao', de='peça', fonte=w, grau=1, dia=1)]; j = poe(E, 'arma', 3, dono=pid, familia='espada'); out = quieto(NL.da, E, pid, k, j); diz(out); R['a mão não larga a maldita: a mesa diz isso, e não que a dele serve melhor'] = 'não larga' in out and 'serve melhor' not in out and na_mao(E, k) == [w]; R['o presente guardado também entra no livro'] = NL._rec(E, j).get('quem') == k and 'recebeu de você' in str(NL._linhas(E, pid))
    # a peça encomendada não se dá por engano: a encomenda ficava aberta, e no fim contava como não entregue
    E, pid = mundo(); k, _ = _feito_perto(E, pid); g(k)['moedas'] = 5000; g(k)['lugar'] = g(pid)['lugar']; xid = unica_gente._encomenda(E, pid, g(pid)['lugar'], 'arma', 'espada', 1, N.CARTA_PAGA, N.CARTA_PRAZO, falha=N.CARTA_FALHA, fama=0, de=k, livre=True); quieto(caixa.responde, E, xid, 'a'); j = poe(E, 'arma', 1, dono=pid, familia='espada'); outra = poe(E, 'arma', 1, dono=pid, familia='adaga'); foi = recusa(NL.da, E, pid, k, j) or ''; diz(foi)
    R['a peça que ele encomendou não se dá por engano: a mesa manda entregar'] = 'oficio.py entrega' in foi and t(j)['dono'] == pid and recusa(NL.da, E, pid, k, outra) is None and recusa(unica_gente.entrega, E, pid, j) is None and t(j)['dono'] == k
    # a peça se dá também pelo nome de quem recebe, com ou sem acento; e quem está longe continua longe
    q1 = next(q for q in sorted(E['gente']) if g(q).get('estado') == 'vivo' and not g(q).get('jogador') and g(q).get('papel') != 'criança' and any(ord(c) > 127 for c in g(q)['nome'])); sem = NL._digita(g(q1)['nome']); g(q1)['lugar'] = next(o for o in E['lugares'] if o != g(pid)['lugar'] and regiao.povoado(E, o)); y = poe(E, 'arma', 1, dono=pid, familia='adaga')
    longe = recusa(NL.da, E, pid, g(q1)['nome'], y) or ''; g(q1)['lugar'] = g(pid)['lugar']; perto = recusa(NL.da, E, pid, sem, y); diz(g(q1)['nome'], sem, longe, perto); R['a peça se dá pelo nome da pessoa, com ou sem acento'] = f"{g(q1)['nome']} está " in longe and perto is None and t(y)['dono'] == q1
    # o orgulho: o leilão o leva como a loja; a runa que racha na brasa baixa a peça antes da conta
    E, pid = mundo(); descansa(E, pid); at0 = sum(g(pid)['atributos'].values()); r = quieto(PO.obra_de, E, oficio.molde('arma', 2, familia='espada'), [19, ], [19, ], [18, ], [18, ], quem=pid); i = r['item']; pts = NL._org(g(pid))['total']; a1 = sum(g(pid)['atributos'].values()); fr = next(x for x in r['texto'].splitlines() if 'ORGULHO' in x); diz(fr); R['a frase do orgulho não promete "para sempre" um ponto que a venda leva'] = 'para sempre' not in fr and 'vendida' in fr; E1 = copy.deepcopy(E); descansa(E1, pid); [q.update(moedas=9000) for x, q in E1['gente'].items() if x != pid]; m0 = mercado.prata_do_mundo(E1); gasta = unica.gasta
    try: unica.gasta = lambda *a, **q: []; out = quieto(unica_gente._leilao, E1, pid, 'quem_da_mais', dict(lances=4, ate_do_valor=0.9, blocos=1), peca=i, minimo=1)
    finally: unica.gasta = gasta
    diz(out); R['arrematada no leilão, o ponto vai com ela'] = pts == 1 and E1['itens']['itens'][i]['dono'] != pid and not NL._org(E1['gente'][pid])['pecas'] and 'O orgulho foi com ela' in out and mercado.prata_do_mundo(E1) == m0
    E1, pid = mundo(); real = unica_oficio.nasce
    try: unica_oficio.nasce = lambda E_, o_, c_, r_, it_, ef_: '; ' + unica_oficio._rebaixa(it_) if it_ else ''; descansa(E1, pid); r = quieto(PO.obra_de, E1, oficio.molde('arma', 2, familia='espada'), [19, ], [19, ], [18, ], [18, ], quem=pid)
    finally: unica_oficio.nasce = real
    R['a Rara que a runa rachou sai Incomum: não é a primeira Rara da vida'] = E1['itens']['itens'][r['item']]['cat'] == 1 and 'ORGULHO' not in r['texto'] and not NL._org(E1['gente'][pid]).get('total')
    # o herdeiro que jogou: depois de morto, as peças dele continuam a contar
    E, pid = mundo(); h = next(q for q in rivais.rivais(E)); estado.aplica(E, 'heranca', [['pessoa', pid, 'jogador', 'poe', None], ['pessoa', h, 'jogador', 'poe', True]], texto='o herdeiro da prova'); NL.virada(E); i = poe(E, 'arma', 1, onde=aqui, familia='espada'); estado.aplica(E, 'heranca', [['pessoa', h, 'jogador', 'poe', None], ['pessoa', pid, 'jogador', 'poe', True]], texto='outro personagem'); R['as peças do herdeiro contam depois dele'] = i in [x['id'] for x in NL.obras(E)]
    return _fim('NO16 O QUE A CONFERÊNCIA CONSERTOU', R)


def provas(n=200, so=()):
    out = []
    for f in (no1, no2, no3, no4, no5, no6, no7, no8, no9, no10, no11, no12, no13, no14, no15, no16):
        nm = f.__name__.upper()
        if so and nm not in so: continue
        try: out.append(f(n) if f in (no5, no10, no15) else f())
        except SystemExit as e: out.append((nm, f'QUEBROU: {e}', False))
        except Exception as e: import traceback; out.append((nm, f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()[:200]}', False))
    return out


if __name__ == '__main__':
    a_ = sys.argv[1:]; FALA = 'fala' in a_
    res = provas(int(next((x for x in a_ if x.isdigit()), 200)), tuple(y.upper() for x in a_ if x.startswith('so=') for y in x[3:].split(',')))
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
