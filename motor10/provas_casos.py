#!/usr/bin/env python3
"""provas_casos.py — A ETAPA DA VARIEDADE, área 15, parte 3: OS CASOS, A MARCA DO MESTRE, QUEM PAGA (casos.py, tabelas_casos.py, as linhas de frentes.py e diretor.py).      (variedade)

As metas, escritas ANTES de rodar:
  C1 OS REGISTROS: 10 casos com 4 pistas de 4 fontes, 28 rumos, 7 viradas da marca, 5 jeitos de cair; todo gatilho e todo verbo existe no código; todo id existe no mundo, ou está na lista dos que ainda não nasceram. O PREÇO À VISTA: todo `cobra` com coisa concreta (obra, sal, prata, lenha, dias, um número) tem no `faz` o verbo que a tira, ou no `pede` o que já a tirou; e o que o `faz` tira dele, o `cobra` diz.
  C2 A PISTA MORTA: com qualquer uma das quatro pistas morta, a virada ainda se alcança, nos 10 casos; com duas, também (a rua entrega).
  C3 O PALPITE: dizer certo com duas pistas custa 0,8 ou menos da conta de quem espera; chutar custa 1,3 ou mais.
  C4 O RITMO: em 2 anos, nunca 3 casos acordados, nunca duas pistas na mesma semana sem ele as ter comprado, nunca duas viradas em 28 dias; quem anda uma estrada por semana fecha de 4 a 6 (mediana); quem ignora tudo
     tem de 2 a 4 fechados sem ele.
  C5 QUEM PAGA: 500 quedas (100 por jeito): nenhum dos cinco é o melhor em tudo, nem ganha ou empata com outro nas três medidas ao mesmo tempo (os passos da frente em 119 dias, a prata, o que ficam sabendo dele). "Não fazer nada" entra na comparação: cada jeito tem de ser diferente dele, e segurar a frente em pelo menos 15%.
  C6 OS QUERIDOS: em 500 anos de briga com quem paga, ninguém de quem ele gosta morre; e ninguém some sem a pergunta educada ter chegado antes.
  C7 A PRATA do mundo é a mesma depois de todo rumo, de toda queda, da paga da semana e da encomenda. O rumo que leva obra ou matéria recusa sem ela, leva a que ele escolheu e só essa, e a troca traz a outra peça.
  C8 O PESO: até 0,01 s e 1 KB por dia; a linha da MESA até 90 bytes; no máximo um pedido por semana na caixa.
  C9 O SILÊNCIO: nenhuma tela dele traz o que ele não achou, nem a verdade, nem o "depois"; sem o marco, nada muda, nem um byte.
  C10 OS COMANDOS: todos chegam ao fim; a palavra errada sai limpa e não muda nada; o que só dá para uma vez fecha o outro; juntar certo abre, juntar errado cansa. Preso, `olha` recusa antes do dado.
  C11 A MARCA: as duas primeiras viradas correm sozinhas; da terceira em diante só com a porta e o preço à vista; 42 dias entre uma e outra; a fonte da primeira é uma só; a herança leva o que foi feito.
  C12 A FORÇA: casos e marca, 0 ponto no duelo de iguais; o feitiço torto falha 1 em 6.
  C13 OS MORTOS: o mundo segue válido com o dono da pista, quem paga, quem recebe e o acusado mortos.
  C14 O QUE A TELA PROMETE: nos 28 rumos, a quem disse antes, o número da tela é o que se paga, já à metade, com o que seria ao lado, e só quando alguma coisa cai; e tudo o que ele paga (prata, dívida, comida, dias, semanas de peso) cai. A dívida de um rumo sai escrita inteira, sem juro, e o nó que fica é igual ao que a tela disse.
  C15 QUEM PAGA, CARA A CARA: comprar, expor, virar e quitar com a pessoa noutro lugar são recusados sem gravar nada; a fala de quem pagava diz quem é que faz.
  C16 A PRIMEIRA MARCA: chega pela fonte da área 14 a quem está na praça; sem fonte nenhuma, pela rua, no prazo; dali as viradas correm sozinhas.
  C17 O LUGAR TORTO NA LUTA DE VERDADE: a caçada, a descida e a estrada abrem e acabam num lugar torto; e a luta do Mestre abre com o terreno vazio, em registro ou sem ele.
  C18 O PRAZO VENCE: todo efeito com data que um rumo deixa (o peso da semana, a noite do mês, o preço, a peça torta, a ausência, a dívida, a pergunta) é levado, pelo relógio de verdade, até o dia em que cai e além dele: cai, no dia, e acaba.
  C19 A VARREDURA: comandos de verdade sorteados (casos, missões, quedas, oficina, degredo, caixa), só e acompanhado, com e sem preparo, com gravação e relógio, além do maior prazo da área: nenhuma exceção, nenhum campo recusado, `estado.valida` vazio, a mesma prata, nada caro sem aviso num comando anterior, e toda recusa diz que nada mudou.
  C20 A LETRA SEM PESSOA: `diz CASO LETRA` sem `a=` é recusado, diz o que falta e quem está ali; e o fim de um caso acaba num ponto só.

Nada é gravado no save. Uso: python3 provas_casos.py [c1 c2 ...] (uns 25 s de processador, com menos sementes); LONGA=1 no ambiente roda, com o save conferido em cada caso, a classe a cada ato e três dias do mundo inteiro, as sementes do desenho (20 por pista morta, 500 quedas, 500 brigas), em uns minutos"""
import collections, copy, io, json, os, random, re, secrets, statistics, sys, tempfile, time, contextlib

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_casos_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import estado, gera, cria, peso, ato, noticias, gente, frentes, regiao, caixa, caderno, mercado, fila, diretor, etapa_variedade, alma, casos, ganchos as G, tabelas_casos as T, tabelas_segredo as TS, tabelas_mundo as M
from casos import _oc, _p, _nm, _vivo

LONGA = bool(os.environ.get('LONGA')); S = TS.TRAMAS; ERROS = []; T0 = time.time(); CH = ('come-ferro', 'sineiro', 'mae-do-brejo', 'fiandeira', 'mestre-ontem', 'mao-leve', 'viuva', 'rescaldo'); NAO_NASCERAM = {'hurdum', 'kreldia', 'ulgrek', 'gualter_mealheiro', 'selo'}
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, flush=True); ERROS.append(n) if not ok else None
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def sai(fn, *a):
    try: fn(*a); return None
    except SystemExit as x: return str(x)
def abre(t): E = json.loads(t); E['_novos'] = []; return E
def foto(E): return json.dumps({k: v for k, v in E.items() if k[0] != '_'}, sort_keys=True, default=str)
def bytes_(E): import marshal; return marshal.dumps({k: v for k, v in E.items() if k[0] != '_'}, 2)      # o estado inteiro em bytes, só para comparar: três vezes mais barato que o json


def _base():
    """o mundo da semente 5 tem os lugares e a gente dos casos; os que o save ganhou depois são gente miúda com o nome trocado, e as frentes de lá são postas à mão"""
    E = q(gera.mundo, 5)[0]; fala = {x.split(':')[1] for x in casos._voc() if x.startswith(('fala:', 'mostra:', 'ouve:'))}
    novos = dict(erorino=('alquimista', 'ribeira_da_nevoa', 20), tarvok=('aventureiro', 'vale_do_corvo', 24), taskar=('aventureiro', 'vale_do_corvo', 34), vesanado=('aventureiro', 'vale_do_corvo', 38), lesoril=('aventureiro', 'varzea_da_nevoa', 24), iria=('capitão', 'ribeira_da_nevoa', 32), nororado=('senhor', 'castro_do_sal', 44))
    livres = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('papel') in ('lavrador', 'aprendiz', 'caçador') and k not in fala and not p.get('rival') and not p.get('lacos')]
    t = json.dumps(E, ensure_ascii=False)
    for n in novos:
        if n not in E['gente']: t = re.sub(rf'\b{livres.pop(0)}\b', n, t)
    E = json.loads(t)
    for n, (pp, lid, nv) in novos.items(): p = E['gente'][n]; p.update(papel=pp, lugar=lid, nivel=nv, nome=n.capitalize(), moedas=max(p['moedas'], 389 if n == 'nororado' else 40)); p.pop('guilda', None); p.pop('casa', None)
    q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); eu = estado.eu(E); E['gente'][eu]['lugar'] = 'vale_do_corvo'; E['gente'][eu]['moedas'] = 400
    f = E['mundo']['oculto'][f'fio/{eu}']; f.update(tipo='mestre', abertas=4, erro=dict(k='aprendiz', diz='o aprendiz que traiu'), inimigos=['vesanado'], frente='f19'); F = E['mundo']['frentes']; velha = F.pop('f14', None)
    for fid, molde, dono, onde, passo in (('f03', 'mortos', 'chefe:cripta_dos_miraves_3', 'varzea_da_nevoa', 4), ('f14', 'cartel', 'lesoril', 'varzea_da_nevoa', 4), ('f15', 'guerra', 'casa:c_astolan', 'vale_do_corvo', 4), ('f16', 'bando', 'iria', 'ribeira_da_nevoa', 4), ('f19', 'cartel', 'vesanado', 'vale_do_corvo', 1), ('f20', 'falta', 'lugar:pedra_verde', 'pedra_verde', 0)):
        g = copy.deepcopy(next((x for x in F.values() if x['molde'] == molde), F['f10'] if molde == 'falta' else F['f05'])); F[fid] = dict(g, molde=molde if molde != 'falta' else g['molde'], dono=dono, onde=onde, passo=passo, fim=None, desde=1, ult=1)
    E['mundo'].setdefault('seq', {})['frente'] = 20; E['mundo']['missoes'] = {}; return json.dumps({k: v for k, v in E.items() if k[0] != '_'}, ensure_ascii=False)
_B = _base(); S['ITENS']['martelo'] = next(k for k, it in json.loads(_B)['itens']['itens'].items() if it['nome'] == 'O Martelo do Lobo')      # no mundo de teste, a mesma peça tem outro número
import classe; _FIM = classe.fim_do_ato; classe.fim_do_ato = _FIM if LONGA else lambda *a, **k: None      # a cada ato a classe se procura (área 10), e era metade do que esta prova custava; na LONGA ela corre
_V = [0]
def valida(E):
    """o save inteiro conferido, um caso em cada três (na LONGA, em todos): era dois terços do que a prova custava. A varredura (C19) e as mortes (C13) conferem sempre"""
    _V[0] += 1; return estado.valida(E) if LONGA or _V[0] % 3 == 1 else []
import gc; gc.collect(); gc.freeze(); gc.set_threshold(200_000, 20, 20)      # o mundo já montado sai da conta do coletor de lixo: ele era um terço de cada cópia
_FEITOS = {}
def mundo(semente=5, marco=True, dia=432, chefes=True, mesmo=False, alma=False):
    """o mundo de teste no dia da entrada. A entrada (que confere o save inteiro) corre uma vez por mundo diferente, e depois é cópia; `mesmo`: fora da LONGA, a entrada é a da semente 5, e só os dados dali em diante mudam"""
    k = (5 if mesmo and not LONGA else semente, marco, dia, chefes, alma)
    if k not in _FEITOS: _FEITOS[k] = json.dumps({a: b for a, b in _mundo(*k)[0].items() if a[0] != '_'})
    E = abre(_FEITOS[k]); E['relogio']['semente'] = semente; return E, estado.eu(E)
def _mundo(semente, marco, dia, chefes, alma):      # alma: a gente com alma e os reinos, como no jogo (sem ela, missão nenhuma tem motivo)
    E = abre(_B); E['relogio'].update(semente=semente, dia=dia, bloco=0); eu = estado.eu(E)
    for f in E['mundo']['frentes'].values(): f['desde'] = f['ult'] = dia - 3
    if marco: q(etapa_variedade.entra, E, frentes=('reinos', 'alma', 'tramas') if alma else ()); estado.da_etapa_registra(E)
    if marco:
        for tp, ef, tx, l in casos.efeitos_entrada(E) if not alma else (): estado.aplica(E, tp, ef, texto=tx)
        if chefes: E['mundo']['oculto'].update({f'chefe/{k}': dict(estado='vivo', sinal=1) for k in CH})
        E['mundo']['noticias']['n90000'] = dict(dia=dia - 9, onde='vale_do_corvo', texto='f15', peso=1, tags=['frente', 'f15'], chegou={l: [dia - 9, 1] for l in E['lugares'] if E['lugares'][l].get('tipo') in M.POVOADOS}, janela=False)
        E['mundo']['noticias']['n90001'] = dict(E['mundo']['noticias']['n90000'], texto='f19', tags=['frente', 'f19'])
    return E, eu


# ---------- o dia barato: o relógio e a vida dos casos (o mundo inteiro é medido à parte) ----------
def cuida(E, eu):
    p = E['gente'][eu]; p['corpo'] = {k: 0 for k in p['corpo']}; p['pv'] = estado.pv_max(p); p['feridas'] = []; p['estado'] = 'vivo'
_VIRA = ato._mundo_vira
def _barato(E): cuida(E, estado.eu(E)); casos.virada(E); [caixa.vence(E, x) for x, y in caixa.abertos(E) if y['prazo'] < E['relogio']['dia']]; estado.mortes(E)
def dia(E, n=1):
    for _ in range(n): r = E['relogio']; estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA - r['bloco']]], texto='um dia'); _barato(E)
def vai(E, eu, lid): E['gente'][eu]['lugar'] = lid; return G.junta('viagem.chega', E, eu)


def faz_atomo(E, eu, a, K):
    """o robô cumpre um gatilho pelo comando, ou pelo que o mundo faria. True se fez alguma coisa"""
    k, _, x = a.partition(':'); l = x.partition('@')[2]; c = (casos._mrec(E, eu) if K == 'marca' else casos.caso(E, K)) or {}
    try:
        if k == 'lugar': vai(E, eu, x); return True
        if k == 'olha': vai(E, eu, x); q(casos.c_olha, E, eu, []); return True
        if k in ('fala', 'mostra', 'papel'):
            pid = x if k != 'papel' else next(q_ for q_, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and g.get('papel') == x.split('@')[0] and g.get('lugar') == l)
            if not _vivo(E, pid): return False
            vai(E, eu, E['gente'][pid]['lugar'])
            if k == 'mostra': n = min(c.get('p') or [], default=None); return bool(n) and bool(q(casos.c_mostra, E, eu, [K, n, pid]))
            G.junta('fala.depois', E, eu, pid, True, 'firme'); return True
        if k == 'fim': b, _, j = x.partition(':'); E['mundo']['oculto'][f'chefe/{b}'] = dict(estado=casos.JEITO.get(j or 'curar')); return True
        if k == 'pagina': estado.aplica(E, 'variedade', caderno.aprende(E, eu, x, 'x') or [['pessoa', eu, 'fama', 'soma', 0]], texto='x'); return True
        if k in ('obra', 'essencia', 'missao'): estado.aplica(E, 'variedade', casos.fez_ef(E, a) or [['pessoa', eu, 'fama', 'soma', 0]], texto='x'); return True
        if k == 'item': E['itens']['itens'][casos._item(E, x)].update(dono=eu, onde=None); return True
    except (SystemExit, StopIteration): return False
    return False
def persegue(E, eu, K, morta=()):
    """um passo atrás da pista que falta: um átomo do primeiro gatilho que dá"""
    c = casos.caso(E, K)
    for n in [x for x, v in c['p'].items() if v[1] == 'dizem'] + casos._faltam(c):
        if n in morta: continue
        for alt in casos._gat(K, n).split('|'):
            if all(casos.alcanca(E, x) for x in alt.split('&')) and any([faz_atomo(E, eu, x, K) for x in alt.split('&') if not casos._um(E, eu, x, K, c['desde'])]): return n
    return None
def traz(E, eu, r):
    """o robô traz o que o rumo leva em coisa: a obra feita por ele, a matéria na carga, e vai ter com quem troca"""
    for v, *a in (f.split(':') for f in r['faz']):
        if v == 'gasta': c = E['gente'][eu]['carga']; c[a[0]] = c.get(a[0], 0) + int(a[1])
        if v == 'peca':
            for i, n in (('i7001', int(a[0])), ('i7002', int(a[0]) + 1)): E['itens']['itens'][i] = dict(tipo='ferramenta', nome=f'obra {i}', cat=n, dono=eu, onde=None, uso=None, dur=[9, 9], id=i, feito_por=eu, historia=[], efeitos=[], oficio='forja', forma='martelo')
            if a[1] in E['gente']: E['gente'][eu]['lugar'] = E['gente'][a[1]]['lugar']
def passa_por(E, eu, expr, K='marca'):
    """o robô cumpre o primeiro caminho do gatilho que der (o que ele pede está no arquivo do Mestre, não aqui)"""
    for alt in expr.split('|'):
        [faz_atomo(E, eu, a, K) for a in alt.split('&')]
        if casos.como(E, eu, expr, K): return True
    return False
def errada(E, K): L = casos.suspeitas(E, K); return next((i, casos._alvo(E, K, x)) for i, x in enumerate(L) if not casos._certa(K, x) and casos._alvo(E, K, x))
def patrao(E): return casos.de_cima(E, 3)
def pronto(E, K, n=2):
    """o caso K já aceso, com as n primeiras pistas conferidas"""
    d = E['relogio']['dia']; eu = estado.eu(E); c = dict(passo=min(n, 3), p={str(i): [d, 'viu'] for i in range(1, n + 1)}, desde=d, ult=d, disse=None, rumo=None, fim=None); estado.aplica(E, 'variedade', [casos._grava(K, c), casos._poe('tramas/casos.pista', d - 7)] + [y for i in range(1, n + 1) for y in caderno.aprende(E, eu, f'caso/{K}@{i}', casos._texto(E, K, i))], texto='x')


def c1():
    E, eu = mundo(); r = []; ats = set(); V = {'passo', 'barra', 'laco', 'farpa', 'opina', 'some', 'preco', 'comida', 'prata', 'acorda', 'pagina', 'pista', 'tarefa', 'desce', 'marca', 'no', 'degrau', 'torto', 'peso', 'peca', 'gasta', 'indaga'}; TIPOS = set(casos.NA_HORA) | {'chefe', 'fim', 'pagina', 'item', 'frente', 'noticia', 'estacao', 'dia', 'caso', 'morte', 'toque', 'marca', 'batida', 'escolha', 'dragao'}; src = open('casos.py', encoding='utf-8').read()
    for K, c in T.CASOS.items():
        t = S['TEXTOS'][K]; r += [K] * (not (len(set(c['fontes'])) == len(t['p']) == len(t['s']) == 4 and len(S['GATILHOS'][K]) == 3 and 2 <= len(S['RUMOS'][K]) <= 3 and len(t['suspeitas']) == 3 and c['onde'] in E['lugares'] and all(x in T.COBRA for x in c['conta'])))
        r += [x for x in [y for R_ in S['RUMOS'][K] for y in R_['faz']] + list(t['sem_voce'][1]) if x.split(':')[0] not in V]
        ats |= {a for x in [c['acende'], c['p1'], *S['GATILHOS'][K], *[y['pede'] for y in S['RUMOS'][K]]] for a in casos._atomos(x)}
    for v in S['MARCA'].values(): ats |= {a for x in [v['porta']] + [y[1] for y in v['pistas']] for a in casos._atomos(x)}
    r += [a for a in ats if a.split(':')[0] not in TIPOS]; g = {a.split(':')[1] for a in ats if a.split(':')[0] in ('fala', 'mostra', 'ouve', 'morte')} | {x.split(':')[1] for L in S['RUMOS'].values() for y in L for x in y['faz'] if x.split(':')[0] in ('laco', 'some', 'farpa', 'no') and ':OF' not in x}
    r += [x for x in g if x not in E['gente'] and x not in NAO_NASCERAM]; n = sum(len(x) for x in S['RUMOS'].values()); des = {y['s'][i] for y in S['TEXTOS'].values() for i in range(4)} | {y[3] for v in S['MARCA'].values() for y in v['pistas']}
    r += [('o preço', K, x['k'], y) for K, L in S['RUMOS'].items() for x in L for y in preco_torto(x)]; falso = [dict(cobra=a, faz=b, pede=p) for a, b, p in (('a obra; e a mina para', ('opina:x:+1',), 'obra:3'), ('sal, e um nome', ('some:x:0',), 'mostra:x'), ('28 dias sem trabalho', ('preco:metal=0:x:1.3:14',), ''), ('3 forjas de donos diferentes', ('marca:5',), 'fim:x:curar'), ('calar', ('prata:eu:x:9',), ''), ('a obra', ('tarefa:3',), ''), ('um rei lhe deve', ('acorda:1',), ''), ('guardar o segredo de um porto inteiro', ('laco:x:+2',), ''), ('calar; e alguém vai perguntar', ('laco:x:+3',), ''))]; r += [('a régua do preço não vê', x['cobra']) for x in falso if not preco_torto(x)]
    r += [d for d in S['JUNTA'] if d not in des]; r += [d for d in des if d and d not in S['JUNTA']]
    meta('C1', not r and len(T.CASOS) == 10 and n == 28 and len(S['MARCA']) == 7 and len(T.CAI) == 5 and len(S['OFERTA']) == 3, f'{len(T.CASOS)} casos, {n} rumos, {len(ats)} gatilhos, {len(g)} pessoas com nome; tortos: {r}')


COISA = (   # a palavra do preço, e o que no rumo a cobra: um verbo do `faz` (o começo dele), ou o `pede` que já a tirou
 (r'\bobra\b', ('peca:',)), (r'\bpeça\b', ('peca:', 'tarefa:')), (r'\bde prata\b', ('prata:eu', 'no:')), (r'\bdívida\b', ('no:',)), (r'\bsal\b', ('gasta:sal', 'peso:sal')), (r'\b(metal|ferro)\b', ('peso:metal', 'preco:metal', 'gasta:metal')), (r'\blenha\b', ('preco:lenha', 'gasta:lenha')),
 (r'\bcomida\b', ('comida:',)), (r'\b(\d+|uma|duas|três) (noite|tarde|bloco)s?\b|\bbancada\b', ('tarefa:', 'peso:noite')), (r'\bforjas?\b', ('gasta:', 'preco:')), (r'\bfeitiço\b', ('torto:',)), (r'\b(cargo|voto)\b', ('some:', 'laco:')), (r'\btrabalho\b', ('tarefa:', 'some:')), (r'\balguém que fica\b|\bnão voltam\b', ('some:',)),
 (r'\bdescem\b|\bse parte\b|\brei lhe deve\b', ()), (r'\bbronze\b', ('so_um',)), (r'\bdias\b', ('some:', 'preco:', 'torto:', 'comida:', 'tarefa:', 'no:')), (r'\bum bicho\b', ('fim:',)), (r'\bpergunta\b|\bguardar\b|\bcalar\b', ('indaga:',)))
NELE = (('peca:', r'\bobra\b'), ('gasta:', r'\bcarga\b'), ('tarefa:', r'\b(noites?|tardes?|blocos?)\b'), ('prata:eu', r'\bprata\b'), ('no:', r'\bdívida\b'), ('peso:', r'\bpor (semana|mês)\b'), ('indaga:', r'\bpergunta\b'))      # e a volta: o que o rumo tira dele, o preço diz
def preco_torto(r):
    """o que o `cobra` de um rumo diz e o `faz` não tira, o número que não é o dele, e o que o `faz` tira dele sem o `cobra` dizer"""
    L = list(r['faz']) + casos._atomos(r['pede']) + ['so_um'] * bool(r.get('so_um')); N = {x for f in r['faz'] for x in f.split(':')[1:]}
    for v, *a in (f.split(':') for f in r['faz']): N |= {str(int(a[0]) // 3)} if v == 'tarefa' else {str(round(100 * float(a[2]) - 100))} if v == 'preco' else {'1', '6'} if v == 'torto' else set()      # três blocos, uma noite; o preço, em %; um feitiço em seis
    return [p for p, V in COISA if re.search(p, r['cobra']) and not any(f.startswith(v) for f in L for v in V)] + [n for n in re.findall(r'\d+', r['cobra']) if n not in N] + [v for v, p in NELE if any(f.startswith(v) for f in r['faz']) and not re.search(p, r['cobra'])]


def c2():
    from itertools import combinations
    r = collections.Counter(); total = collections.Counter(); ruim = []; dias = []
    for K in T.CASOS:
        for sem_, m in [(z, m) for z in range(20 if LONGA else 1) for m in [(x,) for x in '1234'] + (list(combinations('1234', 2)) if LONGA and z < 3 else [('1', '2')] if not LONGA else [])]:
            total[len(m)] += 1; E, eu = mundo(11 + len(dias), dia=432 + 37 * sem_, mesmo=True); velho_a, velho_c = casos.alcanca, casos.como; mortos = {casos._gat(K, n) for n in m}
            casos.alcanca = lambda E_, x: x not in mortos and velho_a(E_, x); casos.como = lambda E_, e_, x, *a, **k: None if x in mortos else velho_c(E_, e_, x, *a, **k)
            try:
                d0 = E['relogio']['dia']; c = dict(passo=1, p={'1': [d0, 'dizem' if '1' in m else 'viu']}, desde=d0, ult=d0, disse=None, rumo=None, fim=None); estado.aplica(E, 'variedade', [casos._grava(K, c), casos._poe('tramas/casos.pista', d0)], texto='x'); 
                for t in range(170):
                    x = casos.caso(E, K)
                    if x['passo'] >= 4 or x['passo'] == 0: break
                    if persegue(E, eu, K, m) is None: vai(E, eu, T.CASOS[K]['onde'])
                    dia(E)
                ok = casos.caso(E, K)['passo'] == 4; r[len(m), ok] += 1; dias.append(t) if ok else ruim.append((K, m))
            finally: casos.alcanca, casos.como = velho_a, velho_c
    meta('C2', not ruim, f'uma pista morta: {r[1, True]} de {total[1]} chegam à virada; duas: {r[2, True]} de {total[2]}; em {statistics.median(dias):.0f} dias (o mais lento, {max(dias)}); não chegam: {ruim[:6]}')


# ---------- a conta: em semanas de vida de alguém (a régua está aqui, e é uma só para as três políticas) ----------
def pesa(F):
    t = 0
    for x in (y.split(':') for y in F):
        v = x[0]; n = x[-1]
        t += int(n) / 40 if v == 'prata' and x[1] == 'eu' or v == 'no' else int(n) / 6 if v == 'tarefa' else (13 if n == '0' else int(n) / 28) if v == 'some' else int(n) / 28 if v in ('preco', 'torto') else abs(int(n)) * (2 if v == 'opina' else 1) if v in ('opina', 'laco') and n[0] == '-' else 3 if v == 'farpa' else 2 if v == 'peso' or v == 'passo' and n[0] == '+' else 3 if v == 'peca' else int(n) * 3 / 40 if v == 'gasta' else 0
    return t
def c3():
    def corre(K, modo, semente):
        """da segunda pista ao fim: as semanas que levou, mais o que o rumo cobra (a média dos rumos), mais o que o palpite errado custou"""
        E, eu = mundo(semente); pronto(E, K); d0 = E['relogio']['dia']; extra = 0; E['mundo']['oculto']['tramas/casos'].pop('virada', None); ouv = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('lugar') == 'vale_do_corvo' and p.get('papel') == 'taverneiro'); q(vai, E, eu, 'vale_do_corvo')
        if modo != 'espera':
            L = casos.suspeitas(E, K); i = next(i for i, s in enumerate(L) if casos._certa(K, s)); i = i if modo == 'certo' else next(j for j in range(3) if j != i and (j > i or i == 2)) if modo == 'errado' else random.Random(f'{K}{semente}').randrange(3)
            s = L[i]; q(casos.c_diz, E, eu, [K, 'abc'[i], f'a={ouv}'])
            if not casos._certa(K, s): extra = 3 if casos._alvo(E, K, s) else pesa(S['TEXTOS'][K]['sem_voce'][1][:1])
        for t in range(120):
            if casos.caso(E, K)['passo'] >= 4: break
            persegue(E, eu, K); dia(E)
        c = casos.caso(E, K); L = S['RUMOS'][K]
        return (E['relogio']['dia'] - d0) / 7 + sum(pesa(casos.metade(r['faz'], bool(c.get('cedo') and r['cedo']))) for r in L) / len(L) + extra
    t = {m: sum(corre(K, m, s) for K in T.CASOS for s in range(10 if LONGA else 1)) for m in ('espera', 'certo', 'errado', 'chute')}; b = t['espera']; x = {m: t[m] / b for m in t}
    meta('C3', x['certo'] <= 0.8 and x['chute'] >= 1.3 and x['errado'] >= 1.3, f"esperar a terceira pista vale 1; dizer certo com duas, {x['certo']:.2f}; chutar entre as três, {x['chute']:.2f}; dizer errado, {x['errado']:.2f}")


def vive(semente, joga, dias=728):
    """dois anos: `joga` anda uma estrada por semana, na direção da pista que falta, faz uma coisa por dia, e decide o que dá; quem não joga fica em casa e não abre nada"""
    E, eu = mundo(semente, chefes=False); r = random.Random(semente); mx = 0; pis = []; vir = []; cx = []; bt = []; t0 = 0; V = regiao.povoados(E); sem_dia = r.randrange(7)
    for d in range(dias):
        if d in (30, 90, 150, 220, 300, 380, 460, 540): E['mundo']['oculto'][f"chefe/{CH[(30, 90, 150, 220, 300, 380, 460, 540).index(d)]}"] = dict(estado='vivo', sinal=1)      # os bichos da área 3 chegam aos poucos
        antes = {K: dict(casos.caso(E, K) or {}) for K in T.CASOS}; ab = len(E['mundo'].get('caixa') or {}); a = time.time(); dia(E); t0 += time.time() - a; ac = casos.acesos(E); mx = max(mx, len(ac)); m = casos.mesa(E); bt += [len(m[0].encode())] if m else []
        if joga:
            if d % 7 == sem_dia:
                alvo = next((E['gente'][x.split(':')[1]]['lugar'] if x.split(':')[0] in ('fala', 'mostra') else x.split(':')[1].split('@')[-1] for K in ac if casos.caso(E, K)['passo'] < 4 for n in casos._faltam(casos.caso(E, K)) for x in casos._atomos(casos._gat(K, n)) if x.split(':')[0] in ('fala', 'mostra', 'olha', 'lugar', 'papel') and casos.alcanca(E, x)), None); aq = E['gente'][eu]['lugar']
                alvo = noticias.origem(E, alvo) if alvo else None; viz = [z for _, z in regiao.estradas(E, aq) if z in V]; D = regiao.saltos(E, alvo, so_abertas=False) if alvo else {}
                if viz: vai(E, eu, min(viz, key=lambda z: (D.get(z, 9), z)) if alvo and alvo != aq else aq if alvo else r.choice(viz))
            for K in ac:
                c = casos.caso(E, K); aq = E['gente'][eu]['lugar']
                if c['passo'] == 4:
                    for i in range(len(S['RUMOS'][K])):
                        if not sai(lambda: q(casos.c_decide, E, eu, [K, 'abc'[i]])): break
                    continue
                for n in casos._faltam(c):
                    x = next((x for x in casos._atomos(casos._gat(K, n)) if casos.alcanca(E, x) and not casos._um(E, eu, x, K, c['desde']) and (x.split(':')[0] in ('fala', 'mostra') and E['gente'][x.split(':')[1]]['lugar'] == aq or x.split(':')[0] in ('olha', 'papel') and noticias.origem(E, x.split(':')[1].split('@')[-1]) == aq)), None)
                    if x: faz_atomo(E, eu, x, K); E['gente'][eu]['lugar'] = aq; break
        for K in T.CASOS:
            c = casos.caso(E, K) or {}; pis += [E['relogio']['dia']] * sum(1 for n in c.get('p') or {} if n not in (antes[K].get('p') or {})); vir += [E['relogio']['dia']] * (c.get('passo') == 4 and antes[K].get('passo') != 4)
        cx += [d] * (len(E['mundo'].get('caixa') or {}) - ab)
    F = {K: x for K in T.CASOS if (x := casos.tem_fim(E, K))}; tam = sum(len(json.dumps({k: v}, ensure_ascii=False)) for k, v in _oc(E).items() if k.startswith('tramas'))
    return dict(mx=mx, pis=pis, vir=vir, cx=cx, bt=max(bt or [0]), dele=sum(1 for x in F.values() if x[2] == eu), outros=sum(1 for x in F.values() if x[2] != eu), s=t0 / dias, tam=tam, E=E)
_VIDAS = {}
def c4():
    A = [vive(s, True) for s in range(20 if LONGA else 5)]; B = [vive(s, False) for s in range(20 if LONGA else 3)]; _VIDAS['a'], _VIDAS['b'] = A, B; T_ = A + B
    md = statistics.median(x['dele'] for x in A); mo = statistics.median(x['outros'] for x in B); junto = sum(1 for x in T_ for a, b in zip(x['pis'], x['pis'][1:]) if b - a < 7); vj = sum(1 for x in T_ for a, b in zip(x['vir'], x['vir'][1:]) if b - a < 28)
    meta('C4', max(x['mx'] for x in T_) <= 2 and 4 <= md <= 6 and 2 <= mo <= 4 and not vj and all(2 <= x['outros'] <= 4 for x in B) and not junto, f"acordados ao mesmo tempo: {max(x['mx'] for x in T_)}; quem anda fecha {sorted(x['dele'] for x in A)} (mediana {md}), e {sorted(x['outros'] for x in A)} sem ele; quem ignora: {sorted(x['outros'] for x in B)} (mediana {mo}); pistas a menos de 7 dias: {junto}; viradas a menos de 28: {vj}")
    meta('C8', max(x['s'] for x in T_) <= 0.01 and max(x['bt'] for x in T_) <= 90 and max(x['tam'] for x in T_) <= 12000 and all(b - a >= 7 for x in T_ for a, b in zip(x['cx'], x['cx'][1:])), f"{1000 * max(x['s'] for x in T_):.1f} ms por dia no pior mundo; a MESA até {max(x['bt'] for x in T_)} bytes; ao fim de 2 anos, {max(x['tam'] for x in T_)} bytes no save; na caixa, {max(len(x['cx']) for x in T_)} pedidos em 2 anos, nunca dois na semana")


def _alvo_paga(E, eu, sem):
    """uma frente de bando com dono vivo, e quem lhe paga"""
    r = random.Random(sem); L = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('papel') in ('aventureiro', 'capitão') and not casos.frente_de(E, k) and not casos._atr(E, k) and k not in ('vesanado',) and p['lugar'] in regiao.povoados(E)]; k = r.choice(L); l = E['gente'][k]['lugar']; e = casos._estrada(E, l)
    fid = q(frentes.nasce, E, 'bando', k, l, estrada=e); E['mundo']['frentes'][fid]['passo'] = 2; de = casos._patrao(E, k) or patrao(E); pg = r.randint(*T.ATRAS['paga'])
    estado.aplica(E, 'mestre', [casos._poe(f'tramas/atras/{k}', dict(de=de, desde=1, paga=pg, n=2))] + [y for i in (1, 2, 3) for y in caderno.aprende(E, eu, f'caso/paga-{k}@{i}', 'x')], texto='x'); E['gente'][eu]['lugar'] = l; return k, fid, de, l
def anda_frentes(E, fids):
    """só as frentes desta conta andam, pela mesma régua do motor"""
    tudo = E['mundo']['frentes']; E['mundo']['frentes'] = {k: tudo[k] for k in tudo if k in fids or k not in _ANTES}
    try: q(frentes.virada, E)
    finally: tudo.update(E['mundo']['frentes']); E['mundo']['frentes'] = tudo
_ANTES = set()
def c5():
    J = ('matou', 'comprou', 'expôs', 'virou', 'quitou'); R_ = {}; NV = {}; n = 100 if LONGA else int(os.environ.get('N5') or 6)
    for j in J + ('nada',):
        P = []; D = []; Sb = []; Nv = []
        for s in range(n):
            E, eu = mundo(1000 + s, chefes=False) if s % 20 == 0 else (abre(_g), eu)
            if s % 20 == 0: _g = json.dumps({k: v for k, v in E.items() if k[0] != '_'}); 
            E['relogio']['semente'] = 1000 + s; E['gente'][eu]['moedas'] = 5000; global _ANTES; _ANTES = set(E['mundo']['frentes']); k, fid, de, l = _alvo_paga(E, eu, s); _ANTES -= {fid}; m0 = E['gente'][eu]['moedas']; p0 = 2
            if j == 'matou': estado.aplica(E, 'mestre', casos._cai_ef(E, k, 'matou', casos._atr(E, k), meu=1) + [['pessoa', k, 'estado', 'poe', 'morto']] + casos.sabe_ef(E, 3, 1), texto='x'); estado.mortes(E)
            elif j == 'expôs': m = next((x for x, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('papel') in ('senhor', 'capitão') and p['lugar'] == l and x != k), None); E['gente'][m or next(x for x, y in sorted(E['gente'].items()) if y['estado'] == 'vivo' and y.get('papel') == 'capitão' and x != k)].update(lugar=l); q(casos.c_derruba, E, eu, [k, 'expor'])
            elif j == 'virou': estado.aplica(E, 'mestre', gente.lembra(E, k, eu, 'ajudou', 5), texto='x'); q(casos.c_derruba, E, eu, [k, 'virar'])
            elif j != 'nada': q(casos.c_derruba, E, eu, [k, {'comprou': 'comprar', 'quitou': 'quitar'}[j]])
            passos = sum(f['passo'] for x, f in E['mundo']['frentes'].items() if x not in _ANTES)
            for d in range(119): dia(E); anda_frentes(E, {fid})
            fim = sum(f['passo'] if f.get('fim') != 'barrada' else (0 if x == fid else f['passo']) for x, f in E['mundo']['frentes'].items() if x not in _ANTES); P.append(fim - 2); D.append(m0 - E['gente'][eu]['moedas']); nv = E['gente'][k]['nivel']; Nv += [E['gente'][f['dono']]['nivel'] - nv for x, f in E['mundo']['frentes'].items() if x not in _ANTES and not f.get('fim') and f['dono'] in E['gente']]; Sb.append((_oc(E).get('tramas/sabem') or {}).get('3', 0))
        NV[j] = round(sum(Nv) / max(1, len(Nv)), 1); R_[j] = tuple(round(sum(x) / len(x), 2) for x in (P, D, Sb))
    melhor = [a for a in J if all(all(x <= y for x, y in zip(R_[a], R_[b])) for b in J if b != a)]; J0 = J + ('nada',); dom = [(a, b) for a in J0 for b in J if a != b and all(x <= y for x, y in zip(R_[a], R_[b])) and R_[a] != R_[b]]
    meta('C5', not melhor and not dom and all(R_[x] != R_['nada'] for x in J) and .85 * R_['nada'][0] > max(R_[x][0] for x in J), f'{n} por jeito (passos da frente em 119 dias, prata, o que sabem): ' + ' · '.join(f'{k} {v}' for k, v in R_.items()) + f'; o melhor em tudo: {melhor or "nenhum"}; um melhor ou igual a outro nas três: {dom or "nenhum"}; o nível de quem manda na frente depois, contra o de antes: {NV}')


def c6():
    NB = 500 if LONGA else 60; mortes = somem = antes = perg = 0; E, eu = mundo(3); q_ = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('lugar') == 'vale_do_corvo' and p.get('papel') in ('taverneiro', 'curandeiro', 'aprendiz')][:3]
    for k in q_: estado.aplica(E, 'mestre', [y for _ in range(4) for y in gente.lembra(E, k, eu, 'amigo de verdade', 5)], texto='x')
    g = json.dumps({k: v for k, v in E.items() if k[0] != '_'})
    for s in range(NB):
        E = abre(g); E['relogio'].update(semente=s); E['mundo']['oculto']['tramas/sabem'] = {'3': 3}; a0 = len(E['mundo'].get('caixa') or {}); visto = False
        for d in range(12):
            E['relogio']['dia'] += 1; _barato(E); x = [y for y in caixa.abertos(E) if 'saúde' in y[1]['pede']]
            if x: visto = True; perg += 1; q(caixa.responde, E, x[0][0], 'b')
            some = [k for k in q_ if casos.estado.fora(E, k)]; mortes += sum(not _vivo(E, k) for k in q_); somem += bool(some); antes += bool(some) and not visto
            if some: break
    meta('C6', not mortes and not antes and somem and perg >= .8 * NB, f'{NB} brigas: a pergunta chegou {perg} vezes; {somem} vezes alguém dele foi passar uns dias longe, {antes} sem a pergunta antes; mortos: {mortes}')


def c7():
    r = []; n = lev = 0
    for K in T.CASOS:
        for i, R_ in enumerate(S['RUMOS'][K]):
            for cedo in (0, 1):
                E, eu = mundo(20 + i, mesmo=True); E['gente'][eu]['moedas'] = 700; p0 = mercado.prata_do_mundo(E); pronto(E, K, 3); 
                estado.aplica(E, 'variedade', [casos._grava(K, dict(casos.caso(E, K), passo=4, conta=E['relogio']['dia'] + 28, **({'cedo': True} if cedo else {})))], texto='x')
                [faz_atomo(E, eu, a, K) or faz_atomo(E, eu, a, K) for a in casos._atomos(R_['pede']) for _ in range(1)]
                if R_['pede'] and not casos.como(E, eu, R_['pede'], K, 0):
                    for _ in range(8): dia(E); [faz_atomo(E, eu, a, K) for a in casos._atomos(R_['pede']) if not casos._um(E, eu, a, K, 0)]
                if any(f.startswith(('peca', 'gasta')) for f in R_['faz']):      # sem a coisa, recusa limpa; com ela, vai a que ele escolheu, e vem a que se trocou
                    a = foto(E); s = sai(lambda: q(casos.c_decide, E, eu, [K, 'abc'[i]])); r += [('de graça', K, R_['k'], s)] * (not s or 'falta' not in s or foto(E) != a); traz(E, eu, R_); lev += 1; tl = casos._rumos(E, eu, K)[i]; r += [('a tela não diz o que leva', K)] * (not re.search('Leva obra i7001|Gasta', tl) or 'falta' in tl)
                com = {b: sum((l.get('estoque') or {}).get(b, 0) for l in E['lugares'].values()) for b in ('comida',)}; cg = dict(E['gente'][eu].get('carga') or {}); x = sai(lambda: q(casos.c_decide, E, eu, [K, 'abc'[i]] + ['peca=i7002'] * (cedo and any(f.startswith('peca') for f in R_['faz'])))); n += 1
                if x: r.append((K, R_['k'], x)); continue
                for v, *a in (f.split(':') for f in casos.metade(R_['faz'], bool(cedo and R_['cedo']))):
                    I = E['itens']['itens']; foi, fica = ('i7002', 'i7001') if cedo else ('i7001', 'i7002')
                    if v == 'peca': r += [('a obra', K, R_['k'])] * (not ((I[foi]['dono'] == a[1] if a[1] in E['gente'] else foi not in I) and I[fica]['dono'] == eu)) + [('a troca', K)] * (len(a) > 2 and I[casos._item(E, a[2])]['dono'] != eu)
                    if v == 'gasta': r += [('a carga', K)] * (cg[a[0]] - E['gente'][eu]['carga'].get(a[0], 0) != int(a[1]))
                if R_['k'] == 'pao' and abs(com['comida'] - sum((l.get('estoque') or {}).get('comida', 0) for l in E['lugares'].values())) > 1e-6: r.append(('comida nasceu', K))
                for _ in range(15 if LONGA else 4): dia(E)
                e = valida(E); p1 = mercado.prata_do_mundo(E); casos.ver(E, eu); casos.ver(E, eu, K); casos.mestre(E); casos.mestre(E, K)
                if e or abs(p1 - p0) > 1e-6: r.append((K, R_['k'], e[:2] if e else p1 - p0))
    for x in _VIDAS.get('a', []) + _VIDAS.get('b', []):
        if (e := valida(x['E'])): r.append(('dois anos', e[:2]))
    meta('C7', not r and n == 56 and lev == 8, f'{n} fins (28 rumos, com e sem o palpite; {lev} levam obra ou matéria: sem ela recusam, com ela a levam) e {15 if LONGA else 4} dias depois de cada um: a mesma prata, e o mundo válido; {len(_VIDAS.get("a", [])) * 2} mundos de dois anos válidos; tortos: {r[:4]}')


def c9():
    E, eu = mundo(); r = []; n = 0
    for K in T.CASOS:
        E, eu = mundo(); pronto(E, K); t = S['TEXTOS'][K]; tela = '\n'.join(casos.mesa(E) + casos.voce(E) + casos.retomar(E) + [casos.ver(E, eu), casos.ver(E, eu, K), q(casos.c_diz, E, eu, [K]), casos.ver(E, eu, 'marca'), str(caderno.ver(E, eu))]); n += len(tela)
        seg = [casos._of(E, t['verdade']), t['verdade'][:40], casos._of(E, t['virada']), t['sem_voce'][0]] + [casos._texto(E, K, i) for i in (3, 4)] + [x['depois'] for x in S['RUMOS'][K]] + [x['tela'] for x in S['RUMOS'][K]] + [v['virada'] for v in S['MARCA'].values() if v['virada']] + [y[2] for v in S['MARCA'].values() for y in v['pistas']]
        r += [(K, x[:40]) for x in seg if x and x in tela]
        estado.aplica(E, 'variedade', [casos._grava(K, dict(casos.caso(E, K), passo=4, conta=E['relogio']['dia'] + 28))], texto='x'); tela = casos.ver(E, eu, K); r += [(K, 'depois', x['depois'][:30]) for x in S['RUMOS'][K] if x['depois'] in tela] + [(K, 'verdade')] * (t['verdade'][:40] in tela)
    dito = [e for e in ('coisa que existe', 'para juntar', 'há o que juntar') if e in tela]
    # o jogo fala com ele: "você". Onde há "ele" numa virada, numa página ou no que se repara na cela, é outro, e está nesta lista
    OUTRO = {'setimo_sino', 'primeira_neve', 'marca 2'}; fala = {**{K: t['virada'] for K, t in S['TEXTOS'].items()}, **{f'marca {v}': x['virada'] for v, x in S['MARCA'].items()}, **{f'página {k}': str(x) for k, x in S['PAGINAS'].items()}, **{f'cela {k}': ' '.join(x[1]) for k, x in S['NAO_CONTA'].items() if x}, 'janela': S['JANELA']}
    r += [(k, 'ele', x[:60]) for k, x in fala.items() if k not in OUTRO and re.search(r'\b(ele|dele|nele)\b', x or '', re.I)]
    E, eu = mundo(marco=False); a = foto(E); casos.virada(E); [G.junta(p, E, *x) for p, x in (('viagem.chega', (eu,)), ('fala.depois', (eu, 'nara', True, 'firme')), ('gente.ver', ('nara',)))]; tudo = casos.mesa(E) + casos.voce(E) + casos.retomar(E) + casos.so_mestre(E); pr = G.passa('materia.preco', 7.0, E, 'vale_do_corvo', 'comida')
    meta('C9', not r and not dito and foto(E) == a and not tudo and pr == 7.0, f'{n} letras de tela, {len(r)} segredos {r[:3]}; sem o marco: o save igual byte a byte, as telas caladas')


def c10():
    r = []; E, eu = mundo(); vai(E, eu, 'vale_do_corvo'); pronto(E, 'ferro_que_falta'); a = foto(E); n = 0
    for f, L in ((casos.c_olha, [['x']]), (casos.c_mostra, [[], ['ferro_que_falta', '1', 'ninguem'], ['ferro_que_falta', '4', 'nara'], ['grito', '1', 'nara'], ['ferro_que_falta', '1', 'valada']]), (casos.c_diz, [[], ['grito', 'a', 'a=nara'], ['ferro_que_falta', 'd', 'a=nara'], ['ferro_que_falta', 'a', 'a=xx']]), (casos.c_junta, [[], ['ferro_que_falta', '1', 'ferro_que_falta', '2'], ['ferro_que_falta', '1', 'grito', '1'], ['ferro_que_falta', '1', 'xx', '1']]),
                 (casos.c_decide, [[], ['ferro_que_falta', 'a'], ['marca', 'matar'], ['marca', 'passa'], ['oferta', 'entrega'], ['xx', 'a']]), (casos.c_ouve, [[], ['xx'], ['valada']]), (casos.c_derruba, [[], ['nara', 'comprar'], ['nara', 'xx'], ['xx', 'virar']])):
        for x in L: s = sai(lambda: q(f, E, eu, x)); n += 1; r += [(f.__name__, x, s)] * (not s or 'Nada mudou.' not in s or foto(E) != a)
    # juntar: o mesmo detalhe em dois casos abre o que abre, o que só parece cansa; a tela não avisa
    X = [(K, str(i + 1), s) for K in T.CASOS for i, s in enumerate(S['TEXTOS'][K]['s'])]; (Ka, na, s1), (Kb, nb, _) = next((x, y) for x in X for y in X if x[2] and x[2] == y[2] and x[0] < y[0] and 'degrau' in S['JUNTA'][x[2]]['abre']); nc = next(n for K, n, s in X if K == Ka and s != s1)
    E, eu = mundo(); pronto(E, Ka, 4); pronto(E, Kb, 4); vai(E, eu, 'vale_do_corvo'); t1 = q(casos.c_junta, E, eu, [Ka, nc, Kb, nb]); s = sai(lambda: q(casos.c_junta, E, eu, [Ka, na, Kb, nb])); dia(E, 7); t2 = q(casos.c_junta, E, eu, [Ka, na, Kb, nb])
    r += ['junta'] * (not ('Não encaixa' in t1 and s and S['JUNTA'][s1]['frase'] in t2 and 'caso/degrau' in json.dumps(E['gente'][eu]['marca']['caderno']) and caderno.sabe(E['gente'][eu], f'caso/junto@{s1}')))
    # o que só dá para uma vez
    U = [(K, i, x) for K, L in S['RUMOS'].items() for i, x in enumerate(L) if x.get('so_um')]; (Ka, ia, ra), (Kb, ib, rb) = next((x, y) for x in U for y in U if x[0] != y[0] and x[2]['so_um'] == y[2]['so_um'])
    E, eu = mundo(); E['gente'][eu]['moedas'] = 900; [(pronto(E, K, 3), estado.aplica(E, 'variedade', [casos._grava(K, dict(casos.caso(E, K), passo=4, conta=999))], texto='x')) for K in (Ka, Kb)]; [passa_por(E, eu, x['pede'], K) for K, x in ((Ka, ra), (Kb, rb)) if x['pede']]; [traz(E, eu, x) for x in (ra, rb)]
    av = casos.ver(E, eu, Kb); q(casos.c_decide, E, eu, [Ka, 'abc'[ia]]); s = sai(lambda: q(casos.c_decide, E, eu, [Kb, 'abc'[ib]])); r += ['so_um'] * (not ('só dá para uma vez' in av and s and 'fechado' in s and 'havia uma vez só' in json.dumps(E['gente'], ensure_ascii=False)))
    # o palpite: a guarda vigia, o amigo guarda, o rival corre, o escriba escreve; e o acusado fica sabendo
    E, eu = mundo(); pronto(E, 'ferro_que_falta'); vai(E, eu, 'vale_do_corvo'); cap = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('papel') in ('capitão', 'guarda') and p.get('lugar') == 'vale_do_corvo'); i, al = errada(E, 'ferro_que_falta'); q(casos.c_diz, E, eu, ['ferro_que_falta', 'abc'[i], f'a={cap}'])
    f1 = estado.fora(E, al); s = sai(lambda: q(casos.c_diz, E, eu, ['ferro_que_falta', 'a', f'a={cap}'])); o0 = gente.opiniao(E, al, eu)[0]; dia(E, 8); o1 = gente.opiniao(E, al, eu)[0]; dia(E, 8); r += ['palpite'] * (not (f1 and s and o1 <= o0 - 3 and not estado.fora(E, al) and not (E['gente'][al]['marca'] or {}).get('some')))
    # a missão do lugar traz a pista; a pauta do diretor o traz; a encomenda do ano corre inteira
    E, eu = mundo(); pronto(E, 'guerra_de_barriga', 1); x = dict(G.junta('missao.trama', E, dict(onde='pedra_verde', de='domingas'))); r += ['missao'] * (x.get('caso', [0])[0] != 'guerra_de_barriga'); E['gente'][eu]['lugar'] = 'pedra_verde'; pa = [t for f_, t in diretor.pauta(E) if f_.startswith('caso/')]; pa and r.extend([]) or pa or r.append('pauta')
    E['mundo']['missoes']['m9'] = dict(tipo='caça', onde='pedra_verde', de='domingas', caso=['guerra_de_barriga', '2'], estado='tomada'); estado.aplica(E, 'missao', G.junta('missao.fim', E, 'm9', eu, []), texto='x'); r += ['missao.fim'] * ('2' not in casos.caso(E, 'guerra_de_barriga')['p'])
    E, eu = mundo(); E['mundo']['oculto']['tramas/casos']['nasceu'] = 1; p0 = mercado.prata_do_mundo(E); ok = casos._oferta(E, eu); xid = caixa.abertos(E)[-1][0]; q(caixa.responde, E, xid, 'a'); dia(E); c = casos.contrato(E, eu); E['itens']['itens']['i9'] = dict(tipo='ferramenta', nome='as grades', cat=1, dono=eu, onde=None, uso=None, dur=[9, 9], id='i9', feito_por=eu, historia=[], efeitos=[]); ln = casos._entrega_oferta(E, eu, 'i9', dict(tipo='forjar')); t = q(casos.c_decide, E, eu, ['oferta', 'entrega']); dia(E, 64)
    r += ['oferta'] * (not (ok and c and ln and 'Entregue' in t and E['itens']['itens']['i9']['dono'] == patrao(E) and any(S['OFERTA'][0]['fim'] in x['texto'] for x in E['mundo']['noticias'].values()) and abs(p0 - mercado.prata_do_mundo(E)) < 1e-6))
    E, eu = mundo(); f = [casos.freio(E, 'f19', E['mundo']['frentes']['f19'])]; E['relogio']['dia'] = 433; estado.aplica(E, 'variedade', [casos._poe('tramas/oferta', dict(i=0, d=1, de=patrao(E), paga=9, eu=eu, sim=1, prazo=999))], texto='x'); f.append(casos.freio(E, 'f19', E['mundo']['frentes']['f19'])); r += ['freio'] * (f != [0, T.DERRUBA['freio']])
    # preso, não olha, e o dado do dia não se gasta
    E, eu = mundo(); vai(E, eu, 'vale_do_corvo'); import quedas; E['gente'][eu]['marca']['detido'] = dict(viu=1, g=2, onde='vale_do_corvo'); a = foto(E); R0 = _R.getstate(); s = sai(lambda: q(casos.c_olha, E, eu, [])); r += [('olha preso', s)] * (not s or 'Nada mudou.' not in s or foto(E) != a or _R.getstate() != R0)
    # no dia da paga, quem olha vê a bolsa; expor sem as três provas vira contra ele
    E, eu = mundo(dia=433 - 433 % 7 + 6); vai(E, eu, 'vale_do_corvo'); k = next((k for k, x in casos._todos(E) if casos.atras(E, k) and E['gente'][k]['lugar'] == 'vale_do_corvo'), None)
    for _ in range(40):
        if k and casos.provas(E, eu, k): break
        q(casos.c_olha, E, eu, []); dia(E, 7)
    k = next((k for k, x in casos._todos(E) if casos.provas(E, eu, k)), None); r += ['a paga'] * (not k)
    if k:
        t = q(casos.c_derruba, E, eu, [k, 'expor']); r += ['expor sem prova'] * (not ('Faltava' in t and any(v >= 2 for v in (_oc(E).get('tramas/sabem') or {}).values()))); lid = E['gente'][casos.de_cima(E, casos._atr(E, k)['n'] + 1)]['lugar']; a = mercado.preco(E, lid, 'comida'); E['gente'][eu]['lugar'] = lid; b = mercado.preco(E, lid, 'comida'); r += ['10%'] * (not b >= a)
    meta('C10', not r, f'{n} erros de uso saem limpos; juntar, o que só dá para uma vez, os quatro ouvidos, a missão, a pauta, a encomenda, a paga; tortos: {r[:4]}')


def c11():
    r = []; E, eu = mundo(); m = lambda: casos._mrec(E, eu); r += ['não nasce'] * (not m()); vai(E, eu, 'vale_do_corvo')
    MP = S['MARCA_PAPEIS']; ini, ff = MP['inimigo'], MP['frente']; pistas = lambda v: [passa_por(E, eu, y[1]) for y in S['MARCA'][v]['pistas'] if not casos.como(E, eu, y[1], 'marca')]
    f1, f2 = 'uma fonte', next(x for x in S['FONTE_MARCA'] if S['FONTE_MARCA'][x]); p = casos.marca_vista(E, f1), casos.marca_vista(E, f1), casos.marca_vista(E, f2)
    r += ['a fonte'] * (p != (True, False, False) or not m().get('p')); pistas(1); a = 0
    while sum(k[0] == '1' for k in m()['p']) < 3 and a < 60: dia(E); a += 1
    a = m()['v']; passa_por(E, eu, S['MARCA'][1]['porta']); dia(E, 2)
    r += ['a porta 1'] * (a != 0 or m()['v'] != 1 or not caderno.sabe(E['gente'][eu], 'caso/marca')); dv = m()['ult']; E['itens']['itens']['i8'] = dict(tipo='arma', nome='x', cat=1, dono=eu, onde=None, uso=None, dur=[9, 9], id='i8', feito_por=eu, historia=[], efeitos=[]); v0 = G.primeiro('venda.recusa', E, eu, 'i8', None); G.junta('fala.depois', E, eu, 'nara', True, 'firme'); v1 = G.primeiro('venda.recusa', E, eu, 'i8', None); r += ['a dúvida'] * (not (v0 and v1 is None))
    E['mundo']['oculto']['tramas/caso/grito'] = dict(passo=5, p={}, desde=1, ult=1, fim=['sem', 1, None]); E['mundo']['frentes'][ff]['passo'] = 3; d = 0
    while m()['v'] < 2 and d < 120: pistas(2); dia(E); d += 1
    r += ['a virada 2'] * (m()['v'] != 2 or m()['ult'] - dv < 42 or (_oc(E).get('tramas/sabem') or {}).get('4', 0) not in (0, 1)); s = sai(lambda: q(casos.c_decide, E, eu, ['marca', 'passa']))
    vai(E, eu, E['gente'][ini]['lugar']); t = q(casos.c_ouve, E, eu, [ini]); d = 0
    while not casos._mpronta(E, eu) and d < 120: dia(E); pistas(3); passa_por(E, eu, 'obra:3'); d += 1
    tela = casos.ver(E, eu, 'marca'); v = m()['v']; r += ['a porta 3'] * (not s or v != 2 or 'Passar cobra' not in tela); q(casos.c_decide, E, eu, ['marca', 'passa']); r += ['a virada 3'] * (m()['v'] != 3)
    p0 = E['mundo']['frentes'][ff]['passo']; d = 0
    while not any('chave' in x['pede'] for _, x in caixa.abertos(E)) and d < 40: dia(E); d += 1
    x = next((k for k, x in caixa.abertos(E) if 'chave' in x['pede']), None); E['gente'][eu]['moedas'] = 900; x and q(caixa.responde, E, x, 'b'); dia(E, 2); r += ['a escolha'] * (not (x and m().get('escolheu') and E['gente'][eu]['moedas'] == 500))
    F = abre(foto(E)); her = 'nara'; F['gente'][eu].setdefault('lacos', {})[her] = 'aprendiz'; da_marca = lambda: [f for f in G.junta('heranca', F, eu, her) if str(f[2]).startswith('tramas/marca/')]; h1 = da_marca(); F['gente'][eu]['lacos'][her] = 'amigo'; h2 = da_marca(); r += ['a herança'] * (not (len(h1) == 2 and h1[1][4]['v'] == 3 and len(h2) == 1))      # (variedade) só os efeitos da marca: outras áreas também penduram na herança
    # os três fins, com o que cada um pede
    fins = []
    bord = S['ITENS']['bordao']; cov = next(a.split(':')[1] for y in S['FINS_PEDE'].values() for a in casos._atomos(y) if a.startswith('dragao:'))
    for x, pre in ((x, casos._atomos(y.split('|')[0])) for x, y in S['FINS_PEDE'].items()):
        F = abre(foto(E)); y = casos._mrec(F, eu); y.update(v=7, batida=1); F['itens']['itens'].setdefault(bord, dict(tipo='foco', forma='cajado', nome='x', dur=[80, 80], cat=6, dono=None, onde=cov, id=bord, uso=None, historia=[], efeitos=[])); F['itens']['itens'][bord].update(uso=None, dono=None, onde=cov); F['lugares'][cov].setdefault('dragao', {'nome': 'x'})
        s = sai(lambda: q(casos.c_decide, F, eu, ['marca', x])); [faz_atomo(F, eu, a, 'marca') for a in pre]; t = sai(lambda: q(casos.c_decide, F, eu, ['marca', x])); fins.append((x, bool(s), t)); e = valida(F); r += [('fim', x, s, t, e[:1])] * (not s or bool(t) or not casos._mrec(F, eu).get('fim') or bool(e) or not F['mundo']['frentes'][MP['serra']].get('fim'))
    # o inimigo caiu cedo: a porta passa para a oficina dele, e a rua traz o que ele contaria
    F = abre(foto(E)); y = casos._mrec(F, eu); y.update(v=2); y['p'] = {k: z for k, z in y['p'].items() if k[0] in '12'}; F['mundo']['oculto']['tramas/fez'] = {}; a = casos._mporta(F, eu, 3); F['mundo']['frentes'][ff]['fim'] = 'barrada'; [F['mundo']['oculto']['tramas/fez'].update({z: [F['relogio']['dia'], 'viu']}) for z in casos._atomos(S['MARCA_SEM'][3][2])]; r += ['caiu cedo'] * (a or not casos._mporta(F, eu, 3))
    meta('C11', not r, f'a marca até a terceira virada pelos comandos, a escolha na caixa, a herança e os três fins; tortos: {r[:4]}')


def c12():
    import luta, provas_criaturas as PC
    faz = lambda n: lambda: [PC.homem(1, n)]; reg = {k: list(v) for k, v in G._REG.items()}; v = []
    for com in (1, 0):
        if not com:
            for k in G._REG: G._REG[k] = [x for x in G._REG[k] if x[1].__module__ != 'casos']
        luta.semente(4); v.append(luta.duelos(faz(0), faz(1), n=400 if LONGA else 200, inicio='perto', var=True))
    G._REG.clear(); G._REG.update(reg); luta.semente(5); n = sum(bool(casos._nao_sai(dict(torto=1), {}, 'x', None)) for _ in range(6000)); z = casos._nao_sai({}, {}, 'x', None)
    E, eu = mundo(); estado.aplica(E, 'variedade', [casos._poe('tramas/torto.varzea_da_nevoa', 999)], texto='x'); A, B = {}, {}; casos._torto(E, A, dict(lugar='varzea_da_nevoa')); casos._torto(E, B, dict(lugar='vale_do_corvo'))
    meta('C12', v[0] == v[1] and 0.145 <= n / 6000 <= 0.19 and z is None and A == {'torto': 1} and not B, f'iguais com e sem os casos: {v[0]} e {v[1]}; no lugar torto, {100 * n / 6000:.1f}% dos feitiços não saem')


def c13():
    r = []; E, eu = mundo(8); [pronto(E, K) for K in ('ferro_que_falta', 'guerra_de_barriga')]; vai(E, eu, 'vale_do_corvo'); i, al = errada(E, 'ferro_que_falta'); ouv = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p.get('lugar') == 'vale_do_corvo' and p.get('papel') == 'taverneiro'); q(casos.c_diz, E, eu, ['ferro_que_falta', 'abc'[i], f'a={ouv}'])
    for k in ('vesanado', 'nororado', 'simao', 'tome', 'nara', 'valada', 'louao', 'domingas', 'isabel', 'gilela', 'fausto', ouv): 
        if _vivo(E, k): estado.aplica(E, 'mestre', [['pessoa', k, 'estado', 'poe', 'morto']], texto='x'); estado.mortes(E); dia(E, 3); r += valida(E)[:1]
    dia(E, 200); r += estado.valida(E)[:1]; [casos.ver(E, eu), casos.mestre(E), casos.so_mestre(E), casos.voce(E)]; [casos.mestre(E, K) for K in T.CASOS]
    E['gente'][eu]['estado'] = 'morto'; casos.virada(E); a = casos.mesa(E), casos.voce(E), casos.so_mestre(E)
    F, e2 = mundo(9); ato._mundo_vira = _VIRA; t = time.time()      # na LONGA; na curta, cinco dias do mundo inteiro correm na Q8 das quedas
    for _ in range(3 if LONGA else 0): estado.aplica(F, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='x'); q(ato._mundo_vira, F); casos.virada(F); cuida(F, e2)
    r += estado.valida(F)[:1] if LONGA else []; meta('C13', not r, f'doze mortos, um a um, e o mundo válido depois de cada um; {3 if LONGA else 0} dia(s) do mundo inteiro ({time.time() - t:.1f} s) também; tortos: {r[:3]}')


def c14():
    r = []; muda = igual = dividas = 0
    E, eu = mundo(20); k = next(x for x, p in sorted(E['gente'].items()) if x != eu and p['estado'] == 'vivo'); E['gente'][k]['lugar'] = E['gente'][eu]['lugar']; nm = E['gente'][k]['nome']
    r += [('pelo nome', n) for n in (k, nm, nm.lower(), nm.split(' ')[0]) if casos._gente_aqui(E, eu, n) != k]
    l = 'pedra_verde' if 'pedra_verde' in E['lugares'] else next(iter(E['lugares'])); E['gente'][eu]['lugar'] = next(x for x in E['lugares'] if x != l); y = casos._falta(E, eu, f'lugar:{l}', next(iter(T.CASOS)), 0); r += [('ir em', y)] * (y != 'ir ' + estado.ao_nome(E['lugares'][l]['nome']))
    for K in T.CASOS:
        E, eu = mundo(20); E['gente'][eu]['moedas'] = 700; pronto(E, K, 3); estado.aplica(E, 'variedade', [casos._grava(K, dict(casos.caso(E, K), passo=4, conta=E['relogio']['dia'] + 28, cedo=True))], texto='x'); tela = casos._rumos(E, eu, K)
        for i, x in enumerate(S['RUMOS'][K]):
            F = casos.metade(x['faz'], bool(x['cedo'])); m = F != list(x['faz']); so_gente = [f for f in x['faz'] if f.startswith('some:') and f.rpartition(':')[0] not in {y.rpartition(':')[0] for y in F}]; diz = bool(re.search(r'seriam|e não \d|cai à metade|não fica mágoa', tela[i])); r += [('a unidade', K, x['k'])] * bool(re.search(r'\(seriam (?!\d+\))', tela[i])); muda += m; igual += not m; r += [('a frase', K, x['k'])] * (diz != (m and len(so_gente) < sum(f not in F for f in x['faz'])))
            for f in [f for f in x['faz'] if f not in F and f not in so_gente and f.split(':')[0] not in ('laco', 'opina')]:      # o número da tela é o que se paga; o de antes, só ao lado de "seriam" ou de "e não"
                v, n, y = f.split(':')[0], f.rpartition(':')[2], next(z.rpartition(':')[2] for z in F if z.rpartition(':')[0] == f.rpartition(':')[0]); r += [('o número', K, x['k'], f)] * (not re.search(rf'\b{y}\b', tela[i]) or bool(re.search(rf'(?<!seriam )(?<!e não )\b{n}\b', tela[i])))
            for f in x['faz']:
                p = f.split(':')
                if x['cedo'] and (p[0] in ('no', 'comida', 'tarefa', 'peso') or p[0] == 'prata' and p[1] == 'eu') and int(p[-1]) > 0: g = [y for y in F if y.rpartition(':')[0] == f.rpartition(':')[0]]; r += [('não caiu', K, x['k'], f)] * any(int(y.rpartition(':')[2]) * 2 > int(p[-1]) for y in g)
            for f in [y for y in F if y.startswith('no:')]:
                n = int(f.split(':')[2]); [faz_atomo(E, eu, a, K) for a in casos._atomos(x['pede'])]; a = {k: dict(v) for k, v in ((E['gente'][eu].get('marca') or {}).get('nos') or {}).items()}; t = q(casos.c_decide, E, eu, [K, 'abc'[i]]); b = E['gente'][eu]['marca'].get('nos') or {}; novo = [v for k, v in b.items() if k not in a]; dividas += 1
                r += [('a dívida', K, x['k'], novo, t)] * (not (len(novo) == 1 and novo[0]['valor'] == n and not novo[0].get('juro') and not novo[0].get('juros') and novo[0]['vence'] == E['relogio']['dia'] + T.NO_DIAS and f'{n} de prata a {_nm(E, novo[0]["de"])}, sem juro' in tela[i] and f'{n} de prata a' in t and not valida(E)))
                estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA * 60]], texto='x'); import quedas; r += [('cresceu', K)] * (quedas._devido((E['gente'][eu]['marca']['nos'])[next(k for k in b if k not in a)]) != n)
    meta('C14', not r and muda and igual and dividas, f'{muda} rumos em que a metade muda alguma coisa, e a tela diz; {igual} em que não muda, e ela cala; {dividas} dívida(s) igual(is) à da tela, sem juro 60 dias depois; tortos: {r[:3]}')


def c20():
    """a letra dita sem dizer a quem é recusada, e diz o que falta e quem está ali; e o fim de um caso acaba num ponto só"""
    r = []; n = 0
    for K in T.CASOS:
        E, eu = mundo(20); pronto(E, K, 3); a = foto(E); s = sai(tramas.comando, E, ['diz', K, 'a']); r += [('sem pessoa', K, s)] * (not s or 'falta a quem: a=PESSOA' not in s or not s.endswith('Nada mudou.') or foto(E) != a or not ('aqui estão: ' in s or 'aqui não há' in s)); t = q(tramas.comando, E, ['diz', K]); r += [('a lista', K, t)] * ('a) ' not in t)
        for i, x in enumerate(S['RUMOS'][K]):
            for quem in (eu, next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != eu)):
                F = abre(foto(E)); estado.aplica(F, 'variedade', [casos._grava(K, dict(casos.caso(F, K), passo=5, fim=[x['k'], F['relogio']['dia'], quem]))], texto='x'); t = q(tramas.comando, F, ['ver', K]); n += 1; r += [('dois pontos', K, x['k'], t[-90:])] * ('..' in t)
        F = abre(foto(E)); estado.aplica(F, 'variedade', [casos._grava(K, dict(casos.caso(F, K), passo=5, fim=['sem_voce', F['relogio']['dia'], None]))], texto='x'); t = q(tramas.comando, F, ['ver', K]); n += 1; r += [('dois pontos', K, 'só', t[-90:])] * ('..' in t)
    meta('C20', not r and n > 30, f'dizer sem dizer a quem é recusado, com quem está ali; {n} fins, cada um com um ponto só; tortos: {r[:3]}')


def c15():
    r = []; E, eu = mundo(1000, chefes=False); E['gente'][eu]['moedas'] = 5000; k, fid, de, l = _alvo_paga(E, eu, 1); m = next(x for x, y in sorted(E['gente'].items()) if y['estado'] == 'vivo' and y.get('papel') == 'capitão' and x != k); E['gente'][m]['lugar'] = l; longe = next(x for x in regiao.povoados(E) if x != l)
    for v in T.COMO_CAI:
        F = abre(foto(E)); F['gente'][k]['lugar'] = longe; a = foto(F); s = sai(casos.c_derruba, F, eu, [k, v]); r += [('de longe', v, s)] * (not s or foto(F) != a)
        F = abre(foto(E)); estado.aplica(F, 'mestre', gente.lembra(F, k, eu, 'ajudou', 5), texto='x'); t = q(casos.c_derruba, F, eu, [k, v]); r += [('a fala', v, t)] * ('sozinho' in t or v in ('expor', 'quitar') and 'uem pagava' not in t or '  ' in t or '{' in t)
    meta('C15', not r, f'os 4 jeitos de longe, recusados sem gravar; os 4 de perto, com a fala inteira; tortos: {r[:3]}')


def c16():
    r = []; pr = lambda E, eu: (casos._mrec(E, eu) or {}).get('primeira')
    E, eu = mundo(); f = next(k for k in S['FONTE_MARCA'] if k in E['gente']); vai(E, eu, 'vale_do_corvo'); dia(E, 2); r += ['nasceu sem fonte'] * bool(pr(E, eu)); F = abre(foto(E)); F['mundo']['oculto']['alma/copia'] = dict(item='i1', lid='varzea_da_nevoa', de=f); dia(F, 3); r += ['de longe'] * bool(pr(F, eu)); vai(F, eu, 'varzea_da_nevoa'); dia(F); r += ['a cópia'] * ((pr(F, eu) or [0])[0] != f)
    F = abre(foto(E)); d0 = F['relogio']['dia']
    while not pr(F, eu) and F['relogio']['dia'] - d0 < 400: dia(F)
    a = F['relogio']['dia'] - d0; r += [('a rua', a, pr(F, eu))] * (not pr(F, eu) or pr(F, eu)[0] != 'rua' or not T.MARCA_R['espera'] - 5 <= a <= T.MARCA_R['espera'] + 60)
    while (casos._mrec(F, eu) or {}).get('v', 0) < 1 and F['relogio']['dia'] - d0 < 900: dia(F); persegue_marca(F, eu)
    b = F['relogio']['dia'] - d0; r += [('a virada 1', b)] * ((casos._mrec(F, eu) or {}).get('v', 0) < 1); r += valida(F)[:1]
    meta('C16', not r, f'pela fonte da área 14, no dia em que ele chega à praça; sem fonte, a rua a traz em {a} dias, e a virada 1 vem em {b}; tortos: {r[:3]}')
def persegue_marca(E, eu):
    """o robô atrás da marca: uma pista por semana, e a porta da virada que vem"""
    x = S['MARCA'][casos._mrec(E, eu)['v'] + 1]
    if E['relogio']['dia'] % 7 == 0: passa_por(E, eu, next((y[1] for y in x['pistas'] if not casos.como(E, eu, y[1], 'marca')), x['porta'])); casos.como(E, eu, x['porta'], 'marca') or passa_por(E, eu, x['porta'])


def c17():
    import luta as LU, provas_acertos as PA, provas_caca as PC_, caca, masmorra, viagem, leitura
    r = []; n = 0; antes = {}; le = leitura.linhas; leu = []
    def linhas(*a, **k):
        """a leitura ensaia a luta dezenas de vezes: na prova curta, só na primeira das seis; as lutas correm inteiras em todas"""
        if n and not LONGA: return []
        x = le(*a, **k); leu.append(len(x)); return x
    def liga(m):
        o = antes[m] = m.atacar
        def f(E, pid, *a, **k):
            if not G.vale(E): q(etapa_variedade.entra, E, frentes=('reinos', 'alma', 'tramas')); estado.da_etapa_registra(E)
            onde = estado.onde(E, pid); E['mundo']['oculto']['tramas/torto'] = {x: E['relogio']['dia'] + 9 for x in {onde, noticias.origem(E, onde) or onde}}; return o(E, pid, *a, **k)
        m.atacar = f
    [liga(m) for m in (caca, masmorra, viagem)]; leitura.linhas = linhas
    try:
        with PC_.rascunho():
            for nome, m, abre_, marca, conta in PA._saidas():
                if m is viagem: abre_ = lambda s: _na_estrada(viagem)
                x = None
                for s in range(1, 9):
                    LU.semente(100 + s); x = q(abre_, s)
                    if x: break
                E, eu = x; S_ = json.load(open(estado.arq_abre(E['gente'][eu]['marca'][marca]['luta']), encoding='utf-8')); p0 = mercado.prata_do_mundo(E); r += [('não é torta', nome)] * (S_.get('torto') != 1); k = 0
                while k < 60 and ((E['gente'][eu]['marca'].get(marca) or {}).get('fase') == 'luta'):
                    k += 1
                    try: q(m.luta if m is viagem else m.luta_roda, E, eu, [f"{E['gente'][eu]['nome']}: atacar"])
                    except SystemExit: q(m.luta if m is viagem else m.luta_roda, E, eu, [])
                n += 1; r += [('não acabou', nome)] * (k >= 60) + [(nome, y) for y in valida(E)[:1]] + [('prata', nome)] * (abs(mercado.prata_do_mundo(E) - p0) > 1e-6)
            for lug in (None, {}, {'largura': 2}):      # a luta que o Mestre monta à mão
                E, eu = mundo(); E['gente'][eu]['lugar'] = 'varzea_da_nevoa'; E['mundo']['oculto']['tramas/torto'] = {'varzea_da_nevoa': 999}; b = os.path.join(_TMP.name, f'mao{n}'); C = dict(A=[dict(id=eu)], B=[dict(bicho='lobo')], **({} if lug is None else {'lugar': lug})); json.dump(C, open(b + '_c.json', 'w', encoding='utf-8')); n += 1
                q(ato.luta_nova, E, b + '_c.json', b + '_l.json'); r += [('a do Mestre', lug)] * (json.load(open(estado.arq_abre(E['turno']['lutas'][-1]['arq']), encoding='utf-8')).get('torto') != 1)
    finally: [setattr(m, 'atacar', o) for m, o in antes.items()]; leitura.linhas = le
    meta('C17', not r and n == 6 and any(leu), f'{n} lutas abertas num lugar torto (a caçada, a descida e a estrada até o fim); tortos: {r[:3]}')
def _na_estrada(viagem):
    """um bando na primeira estrada, e a viagem que dá com ele"""
    import tabelas_regiao as RG
    E, eu = mundo(chefes=False); V_ = RG.VIAGEM; base, bicho = V_['base'], V_['bicho']; V_['base'], V_['bicho'] = {1: 1.0, 2: 1.0, 3: 1.0}, 0.0; cuida(E, eu)
    try:
        for e, o in regiao.estradas(E, E['gente'][eu]['lugar']):
            F = abre(foto(E)); estado.aplica(F, 'mestre', [['lugar', e, 'bando', 'poe', 3], ['estoque', e, 'prata', 'soma', 30]], texto='x'); q(viagem.ir, F, eu, o)
            if ((F['gente'][eu]['marca'].get('viagem') or {}).get('encontro') or {}): q(viagem.atacar, F, eu); return F, eu
    finally: V_['base'], V_['bicho'] = base, bicho


CORRE = ('peso', 'preco', 'torto', 'some', 'no', 'indaga')      # o que um rumo deixa correndo, e tem dia para acabar
def vira(E, eu, n=1, onde=None):
    """n dias pelo relógio de verdade: salta até o último bloco, e quem cruza a meia-noite é o `ato.passa`, com a virada inteira da área"""
    for i in range(n):
        if onde: E['gente'][eu]['lugar'] = onde
        b = M.BLOCOS_DIA - 1 - E['relogio']['bloco']; estado.aplica(E, 'tempo', [['relogio', b]], texto='o dia') if b else None; cuida(E, eu); E['_so'] = E['gente'][eu]['corpo']['sono']; q(ato.passa, E, eu, 1, 'esperar', texto='a meia-noite', para=False)
def _virada_da_area(E):
    import tramas; tramas.virada(E); [caixa.vence(E, x) for x, y in caixa.abertos(E) if y['prazo'] < E['relogio']['dia']]
def escolhe(K, i, cedo=False, semente=5):
    """o rumo i do caso K, pelo comando, com o que ele pede já feito"""
    import tramas
    E, eu = mundo(semente); E['gente'][eu]['moedas'] = 700; r = S['RUMOS'][K][i]; d = E['relogio']['dia']; pronto(E, K, 3); [faz_atomo(E, eu, a, K) for a in casos._atomos(r['pede'])]; cuida(E, eu); ef = [y for a in casos._atomos(r['pede']) if a.startswith('olha:') for y in casos.fez_ef(E, a)]; estado.aplica(E, 'variedade', ef, texto='o olhar que o dado negou') if ef else None; d = E['relogio']['dia']; traz(E, eu, r)
    estado.aplica(E, 'variedade', [casos._grava(K, dict(casos.caso(E, K), passo=4, conta=d + 28, **({'cedo': True} if cedo else {})))], texto='x'); return E, eu, r, q(tramas.comando, E, ['decide', K, 'abc'[i]])
def c18():
    """tudo o que um rumo deixa correndo VENCE: o relógio vai à véspera de cada dia marcado, a meia-noite passa pelo ato.passa, e o prometido cai (e acaba). Quem cumpre não paga"""
    import tramas
    r = []; n = 0; v0 = ato._mundo_vira; ato._mundo_vira = _virada_da_area; sal = lambda E, eu: E['gente'][eu]['carga']
    try:
        for K, L in S['RUMOS'].items():
            for i, x in enumerate(L):
                fs = [f for f in casos.metade(x['faz'], False) if f.split(':')[0] in CORRE and not (f.startswith('some') and f.endswith(':0'))]
                if not fs: continue
                for cedo in (False, True):
                    E, eu, x, t = escolhe(K, i, cedo); d0 = E['relogio']['dia']; p0 = mercado.prata_do_mundo(E); de = casos.oficina(E)
                    for v, *a in (f.split(':') for f in casos.metade(x['faz'], bool(cedo and x['cedo'])) if f.split(':')[0] in CORRE and not (f.startswith('some') and f.endswith(':0'))):
                        F = abre(foto(E)); estado.da_etapa_registra(F); n += 1; salta = lambda F, dd: estado.aplica(F, 'tempo', [['relogio', M.BLOCOS_DIA * (dd - F['relogio']['dia'])]], texto='x') if dd > F['relogio']['dia'] else None; ruim = lambda m: r.append((K, x['k'], cedo, v, m))
                        try:
                            if v in ('some', 'torto', 'preco'):
                                k = de if a[0] == 'OF' else a[0]; fim = d0 + int(a[-1]); bem = k.replace('=', ':'); vale = {'some': lambda: bool(estado.fora(F, k)), 'torto': lambda: casos._oc(F).get('tramas/torto', {}).get(k, 0) > F['relogio']['dia'], 'preco': lambda: casos._preco(100, F, a[1] if v == 'preco' else '', bem) != 100}[v]
                                if v == 'some' and (not k or F['gente'][k].get('jogador')): continue
                                ruim('não começou') if not vale() else None; salta(F, fim - 2); vira(F, eu); ruim('acabou antes') if not vale() else None; vira(F, eu, 2); ruim('não acabou') if vale() else None
                            elif v == 'indaga':
                                for l in ('a', 'b'):
                                    H = abre(foto(F)); estado.da_etapa_registra(H); s = de if a[1] == 'OF' else a[1]; salta(H, d0 + int(a[2]) - 2); vira(H, eu); g = lambda: [(i_, y) for i_, y in caixa.abertos(H) if 'pergunta o que houve' in y['pede']]; ruim('perguntou antes') if g() else None; vira(H, eu, 8)
                                    if not g(): ruim('ninguém perguntou'); continue
                                    xid, y = g()[0]; quem = y['de']; m = lambda k: -999 if not _vivo(H, k) else gente.opiniao(H, k, eu)[0] - 10 * sum(1 for f in (sys.modules['lacos_var'].vinc(H, k)['farpas'] if 'lacos_var' in sys.modules else ()) if f['k'] == 'segredo_solto'); A = m(quem), m(s) if s in H['gente'] else 0
                                    if l == 'a': q(caixa.responde, H, xid, 'a'); vira(H, eu)
                                    else: vira(H, eu, T.INDAGA_R['prazo'] + 3)
                                    B = m(quem), m(s) if s in H['gente'] else 0; ruim((l, A, B)) if not (B[1] < A[1] and B[0] >= A[0] if l == 'a' and s != eu else B[0] < A[0]) else None; r += [(K, l, z) for z in valida(H)[:1]]
                            elif v == 'no':
                                k = next(k for k, y in F['gente'][eu]['marca']['nos'].items() if y['valor'] == int(a[1])); salta(F, F['gente'][eu]['marca']['nos'][k]['vence'] - 1); vira(F, eu, 14); y = F['gente'][eu]['marca']['nos'].get(k) or {}; ruim('venceu, e ninguém cobrou') if y.get('chamou') is None else None
                            elif v == 'peso':
                                b, qt, cada, vz = a[0].replace('=', ':'), int(a[1]), int(a[2]), int(a[3]); onde = T.CASOS[K]['onde']
                                for jeito in (('foi', 'faltou', 'metade') if b == 'noite' else ('ferro', 'sal', 'nada')):
                                    H = abre(foto(F)); estado.da_etapa_registra(H); H['gente'][eu]['lugar'] = 'vale_do_corvo'; pg = 0; c = H['gente'][eu]['carga']; c.update({'sal': 40 if jeito == 'sal' else 0, 'metal:0': 40 if jeito == 'ferro' else 0}); w = 'i7009'; [y.update(uso=None) for y in H['itens']['itens'].values() if y.get('dono') == eu and y.get('uso') == 'arma']; H['itens']['itens'][w] = dict(tipo='arma', nome='a do peso', cat=1, dono=eu, onde=None, uso='arma', dur=[90, 90], id=w, feito_por=eu, historia=[], efeitos=[], familia='espada')
                                    for z in range(vz):
                                        if b == 'noite' and jeito == 'foi': salta(H, d0 + z * cada + 10); vira(H, eu, 1, onde); H['gente'][eu]['lugar'] = 'vale_do_corvo'
                                        if b == 'noite' and jeito == 'metade' and z % 2: salta(H, d0 + z * cada + 25); vira(H, eu, 1, onde); H['gente'][eu]['lugar'] = 'vale_do_corvo'
                                        salta(H, d0 + (z + 1) * cada - 1); H['turno']['notas'] = []; avisa = any('a noite deste mês' in y for y in casos.voce(H)); c = H['gente'][eu]['carga']; a0 = (c.get('metal:0', 0), c.get('sal', 0), H['itens']['itens'][w]['dur'][0]); vira(H, eu); c = H['gente'][eu]['carga']; b0 = (c.get('metal:0', 0), c.get('sal', 0), H['itens']['itens'][w]['dur'][0])
                                        if b == 'noite': deve = jeito == 'faltou' or jeito == 'metade' and not z % 2; pg += H['gente'][eu]['corpo']['sono'] - H['_so'] >= T.NOITE['sono']; ruim(('o aviso', jeito, z)) if avisa != deve else None; ruim((jeito, z, 'pagou' if not deve else 'não pagou')) if any('noite prometida' in str(y) for y in H['turno']['notas']) != deve else None
                                        else: pg += tuple(p - o for p, o in zip(a0, b0)) == {'ferro': (qt, 0, 0), 'sal': (0, qt, 0), 'nada': (0, 0, 5)}[jeito]
                                    certo = {'foi': 0, 'faltou': vz, 'metade': (vz + 1) // 2}.get(jeito, vz); ruim((jeito, 'pagou', pg, 'de', certo)) if pg != certo else None; ruim((jeito, 'não acaba')) if casos._oc(H).get('tramas/pesos') else None; r += [(K, z) for z in valida(H)[:1]]
                        except (Exception, SystemExit) as e: ruim(f'{type(e).__name__}: {str(e)[:120]}')
                        r += [(K, x['k'], z) for z in valida(F)[:1]] + [(K, x['k'], 'prata')] * (abs(mercado.prata_do_mundo(F) - p0) > 1e-6)
    finally: ato._mundo_vira = v0
    meta('C18', not r and n >= 20, f'{n} coisas que um rumo deixa correndo (peso, preço, feitiço torto, quem some, dívida, quem pergunta), levadas ao dia marcado pelo ato.passa: caem, acabam, e quem cumpre não paga; tortos: {r[:4]}')


import tramas, quedas, missoes, classe, tabelas_porta as TP
_CONTOU = set()
def _comandos(E, eu, R):
    """um comando qualquer da área, do jeito que o jogador (ou o Mestre) o escreveria aqui e agora: quase sempre com cabimento, às vezes torto"""
    import tabelas_quedas as Q
    g = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != eu and p.get('lugar') == E['gente'][eu]['lugar']] or [eu]; P = lambda: R.choice(g) if R.random() < .9 else R.choice(sorted(E['gente'])); ac = casos.acesos(E) or list(T.CASOS); mk = E['gente'][eu].get('marca') or {}
    it = [k for k, x in sorted(E['itens']['itens'].items()) if x.get('dono') == eu] or ['x']; ms = [k for k, m in sorted((E['mundo'].get('missoes') or {}).items()) if m['estado'] in ('aberta', 'tomada')] or ['m1']; tr = [k for k in ms if (E['mundo']['missoes'].get(k) or {}).get('trama')] or ms; pg = [k for k, _ in casos._todos(E) if _vivo(E, k)] or g; nos = list(mk.get('nos') or {}) or ['n1']; lid = R.choice(regiao.povoados(E)); n = lambda: R.randint(1, 4); K4 = [k for k in ac if (casos.caso(E, k) or {}).get('passo') == 4]
    if quedas._cativo(E, eu): return R.choice([['cativo'], ['cativo', R.choice(list(Q.CATIVO) + ['sai', 'rito'])], ['cativo', 'espera', n() * 3], ['cativo', 'foge', R.choice(['agilidade', 'astucia', 'forca'])], ['cativo', 'foge', 'agilidade', 'so'], ['cativo', 'carta', P()], ['cativo', 'paga', R.choice([5, 40, 200])], ['cativo', 'atende'], ['quedas'], ['ver'], ['ouve', P()]])
    if quedas._cela(E, eu): return R.choice([['cela'], ['cela', R.choice(list(Q.CELA) + ['aceita', 'verdade', 'desculpa', 'conversa', 'olha'])], ['cela', 'espera', n() * 3], ['cela', 'fiador', P()], ['cela', 'nomeia', P()], ['cela', 'foge', 'astucia'], ['cela', 'cumpre'], ['quedas'], ['servico', R.choice(nos)]])
    casos_ = [['ver'], ['ver', R.choice(ac)], ['ver', 'marca'], ['olha'], ['mostra', R.choice(ac), n(), P()], ['mostra', 'marca', '1.2', P()], ['mostra', 'oferta', P()], ['diz', R.choice(ac)], ['diz', R.choice(ac), R.choice('abc'), 'a=' + P()], ['junta', R.choice(list(T.CASOS)), n(), R.choice(list(T.CASOS)), n()], ['ouve', P()], ['decide', R.choice(K4 or ac), R.choice('abc')], ['decide', R.choice(K4 or ac), R.choice('abc'), 'peca=' + R.choice(it)], ['decide', 'marca', R.choice(['passa', 'devolver', 'matar', 'forjar'])], ['decide', 'oferta', R.choice(['entrega', 'rompe'])], ['derruba', R.choice(pg), R.choice(list(T.COMO_CAI))]]
    miss = [['ver', R.choice(tr)], ['pergunta', R.choice(tr)], ['rua', R.choice(tr)], ['clausula', R.choice(tr), R.choice(['vivo', 'abrir', 'parar', 'dizer', 'testemunha'])], ['passo', R.choice(tr + list(_oc_tramas(E)) + g), R.choice('abcd')], ['#toma', R.choice(ms)], ['#fim', R.choice(tr), R.choice('abcdefg')], ['#fim', R.choice(tr), R.choice('abcdefg')], ['#entrega', R.choice(ms)], ['#larga', R.choice(ms)], ['mestre'], ['mestre', R.choice(ac)]]
    quedas_ = [['quedas'], ['oficina'], ['oficina', R.choice(list(Q.VOLTA_OFICINA))], ['oficina', 'compra', 'fiado'], ['oficina', 'desafio', R.choice(it)], ['oficina', 'metade', n()], ['oficina', 'alheia', n()], ['arrimo'], ['arrimo', R.choice(Q.PARTES)], ['mede', P()], ['requebra', R.choice(Q.PARTES)], ['servico'], ['servico', R.choice(nos)], ['paga', R.choice(nos), R.choice([5, 20, 90])], ['papel', R.choice(nos)], ['avisa'], ['degredo'], ['degredo', R.choice(['perdao', 'culpa', 'guarda']), P()], ['degredo', 'guarda', P(), R.choice(['aberta', 'fechada'])], ['entra', lid], ['acolhida'], ['acolhida', R.choice(list(Q.ACOLHIDA))], ['pouso'], ['resgata', P()], ['resgata', P(), 'paga'], ['prende', P()], ['entrega', P()]]
    tm = [k for k in tr if (E['mundo']['missoes'].get(k) or {}).get('estado') == 'tomada']
    if (cp := [k for k in tm if (E['mundo']['missoes'][k].get('cp') or {}).get('l') == '?']) and R.random() < .6: k = R.choice(cp); op = tramas.T.COMPLICA[E['mundo']['missoes'][k]['trama']['c']]['op']; l = R.choice(sorted(op)); return ['passo', k, l] + ['conta'] * ('teste' in op[l][1] and f'{k}{l}' not in _CONTOU and not _CONTOU.add(f'{k}{l}'))      # a escolha na mesa: a conta primeiro, e depois a letra
    if K4 and R.random() < .25: return ['decide', R.choice(K4), R.choice('abc')]
    if (ab := [k for k in tr if k[0] == 'v' and (E['mundo']['missoes'].get(k) or {}).get('estado') == 'aberta'][-2:]) and R.random() < .3: return R.choice([['clausula', R.choice(ab), R.choice(list(tramas.T.CLAUSULAS))], ['#toma', R.choice(ab)]])
    if mk.get('sem_oficina') and R.random() < .2: return ['oficina', R.choice(list(Q.VOLTA_OFICINA))]
    if tm and R.random() < .3: return R.choice([['#fim', R.choice(tm), R.choice('abcdefg')], ['#fim', R.choice(tm), R.choice('abcdefg')], ['passo', R.choice(tm), R.choice('abc')], *[['passo', R.choice(tm), R.choice('abc'), 'conta']] * 2, ['pergunta', R.choice(tm)], ['ver', R.choice(tm)]])
    return R.choice(R.choice([casos_, miss, quedas_]))
def _oc_tramas(E): return [k.split('/')[-1] for k in casos._oc(E) if k.startswith(('tramas/solto/', 'tramas/pedidos'))] + ['naufrago', 'sonho']
def _acontece(E, eu, R):
    """o que o resto do jogo traria: a pista que falta, a prova, a missão com motivo, a queda, a dívida, a ferida, a estrada, a obra"""
    import tabelas_quedas as Q; ap = lambda *ef: estado.aplica(E, 'mestre', [y for y in ef if y], texto='(segredo do Mestre) a varredura') if any(ef) else None; mk = E['gente'][eu].get('marca') or {}; preso = quedas._cativo(E, eu) or quedas._cela(E, eu); d = E['relogio']['dia']; g = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != eu and p.get('lugar') == E['gente'][eu]['lugar'] and not estado.fora(E, k)]; x = R.random(); ac = casos.acesos(E)
    if preso: return
    if x < .28 and ac:
        K = R.choice(ac); c = casos.caso(E, K)
        if c['passo'] == 4: [faz_atomo(E, eu, a, K) for r in S['RUMOS'][K] for a in casos._atomos(r['pede']) if a.split(':')[0] not in ('lugar', 'olha') and R.random() < .6]
        elif 1 <= c['passo'] <= 3 and casos._faltam(c): casos.solta(E, eu, K, R.choice(casos._faltam(c)), R.choice(['viu', 'dizem']), livre=True)
    elif x < .36: K = R.choice(list(T.CASOS)); casos.existe(K, E) and not casos.caso(E, K) and len(ac) < 2 and pronto(E, K, 3)
    elif x < .42 and (L := [k for k, _ in casos._todos(E) if _vivo(E, k)]): k = R.choice(L); ap(*(casos.prova_ef(E, eu, k) or [])); E['gente'][eu]['lugar'] = E['gente'][k]['lugar']
    elif x < .58 and len(g) > 2:
        q_, com = R.sample(g, 2); t = R.choice(('leva', 'colhe', 'caça', 'limpar', 'matar', 'investigar', 'escolta')); mid = f"v{d}_{R.randrange(999)}"; lid = E['gente'][eu]['lugar']; reg = dict(de=q_, onde=lid, tipo='entrega' if t in ('leva', 'colhe') else t, alvo=com if t == 'matar' else R.choice(list(TP.COLHE)) if t == 'colhe' else R.choice(list(TP.CACA)), n=1, paga=12, prazo=d + R.randint(14, 30), frente=None, estado='aberta', quem=None, desde=d, cat=0)
        if t == 'leva': reg.update(leva=True, com=com, alvo=R.choice(TP.LEVA)[0])
        if t == 'escolta': reg.update(quem_vai=com, alvo=R.choice(regiao.povoados(E)))
        if R.random() < .3: reg.update(paga=0, troca=R.choice([dict(k='casa', dias=3), dict(k='materia', bem='madeira:0', n=2), dict(k='ensino', arte='forja', n=2)]))      # a porta também paga assim
        for _ in range(12):
            y = dict(tramas.trama(E, reg) or {})
            if y.get('trama'): break
        ap(['mundo', 'missoes', mid, 'poe', dict(reg, **y)]); R.random() < .7 and q(missoes.toma, E, eu, mid, True); m = E['mundo']['missoes'][mid]; t == 'colhe' and ap(['pessoa', eu, 'carga.' + reg['alvo'], 'soma', 1]); R.random() < .5 and m['estado'] == 'tomada' and y.get('trama') and ap(['mundo', 'missoes', mid, 'sei', 'poe', ['voz', 'rua', 'mao']])
        if m['estado'] == 'tomada' and (m.get('trama') or {}).get('c') and R.random() < .8: q(tramas._acontece, E, eu, mid, tramas.T.COMPLICA[m['trama']['c']]['qd'])
    elif x < .66:
        por = R.choice(list(Q.PRENDE)); de = R.choice(g) if por in ('jurado', 'dono') and g else None; est = R.choice([k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada'])
        if (de or por not in ('jurado', 'dono')) and quedas._pode_prender(E, eu, por, de): ap(*[['pessoa', eu, 'marca.' + k, 'poe', None] for k in ('viagem', 'caca', 'masmorra') if mk.get(k)]); quedas.leva_cativo(E, eu, por, de, est, junto=[y for y in g[:1] if R.random() < .5 and y != de])
    elif x < .70: ap(*quedas.prende(E, eu, E['gente'][eu]['lugar'], R.choice([1, 2, 3]), 'furto'))
    elif x < .74 and len(quedas.graves(E, eu)) < 2 and E['lugares'][E['gente'][eu]['lugar']].get('pop'): lid = E['gente'][eu]['lugar']; ap(*quedas.bane_ef(E, eu, lid, quedas._senhor(E, lid), R.choice([28, 91, 364])))
    elif x < .80 and g: ap(*quedas.no_ef(E, eu, 'multa', R.choice(g), R.choice([20, 60, 200]), R.choice([0, 28]))[0])
    elif x < .85 and not mk.get('sem_oficina') and len(quedas.graves(E, eu)) < 2: ap(['pessoa', eu, 'marca.oficina_propria', 'poe', E['gente'][eu]['lugar']], ['pessoa', eu, 'marca.oficina_paga', 'poe', d + 99]); quedas.comando(E, ['fogo', eu]) if R.random() < .5 else quedas.tira_oficina(E, eu, R.choice(['penhora', 'tomada']), R.choice(['lugar'] + g[:1]))
    elif x < .88: ap(['ferida', eu, 'abre', R.choice(Q.PARTES), True])
    elif x < .92: import itens; i = set(E['itens']['itens']); ap(['item', 'nasce', dict(itens.item('arma', R.randint(0, 3), f'obra {len(i)}', familia='espada', dono=eu), feito_por=eu)])
    else: vai(E, eu, R.choice(regiao.povoados(E))) if not quedas._nao_parte(E, eu, None, None) else None
def _acaba_lutas(E, R):
    for l in [x for x in E['turno'].get('lutas') or [] if not x['fim']]: arq = estado.arq_abre(l['arq']); Z = json.load(open(arq, encoding='utf-8')); Z['fim'] = R.choice('AB'); [f.update(estado='caido' if (f['lado'] == 'A') != (Z['fim'] == 'A') else 'pe') for f in Z['L']]; json.dump(Z, open(arq, 'w', encoding='utf-8'), ensure_ascii=False); q(ato.luta_fecha, E, Z, arq)
def varre(semente, passos, mundo_inteiro=False, seg=999, depois=0):
    """um personagem usa a área como o jogador: comandos de verdade, gravados e relidos, e o relógio andando pelo ato.passa. Devolve (o que saiu torto, quantos de cada comando saíram, quantos recusados, dias)"""
    import missoes, tabelas_quedas as Q
    R = random.Random(semente); _CONTOU.clear(); cf, lg = missoes.confere, missoes.longe_da_paga; missoes.confere = lambda E, mid, *a: (True, 'feito') if R.random() < .7 and (E['mundo']['missoes'][mid]['tipo'] != 'entrega' or E['mundo']['missoes'][mid].get('leva')) else cf(E, mid, *a); missoes.longe_da_paga = lambda *a: False      # o que o papel pedia, quase sempre feito
    E, eu = mundo(5 + semente % 4, mesmo=True, alma=True); E['relogio']['semente'] = 100 + semente; p = E['gente'][eu]; p['maestria']['forja'] = R.choice([0, 2, 4, 8]); p['moedas'] = R.choice([0, 60, 400, 900]); d0 = E['relogio']['dia']; r = []; ok = collections.Counter(); nao = dados = 0; visto = ''; v0 = ato._mundo_vira; ato._mundo_vira = v0 if mundo_inteiro else _virada_da_area; fa = classe.fim_do_ato; classe.fim_do_ato = _FIM if mundo_inteiro else lambda *a, **k: None;      # na curta, só a área vira o dia
    t0 = time.time(); log = []
    if R.random() < .6: g = [k for k, x in sorted(E['gente'].items()) if x['estado'] == 'vivo' and x.get('lugar') == p['lugar'] and k != eu][:3]; [estado.aplica(E, 'mestre', [['pessoa', k, f'afeto.{eu}', 'soma', dict(a=50, r=0)]], texto='amigos') for k in g]
    p0 = mercado.prata_do_mundo(E); V = lambda: sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())
    def um_dia():
        cuida(E, eu); mk = E['gente'][eu].get('marca') or {}
        if mk.get('cativo') and mk['cativo'].get('livre'): q(tramas.comando, E, ['cativo', 'sai'])
        elif quedas._cativo(E, eu) or quedas._cela(E, eu): q(tramas.comando, E, ['cativo', 'rito'] if (quedas._cativo(E, eu) or {}).get('rito') else ['cativo' if quedas._cativo(E, eu) else 'cela', 'espera', '1'])
        else: q(ato.passa, E, eu, M.BLOCOS_DIA - E['relogio']['bloco'], 'esperar', texto='o dia', para=False)
        _acaba_lutas(E, R); cuida(E, eu) if E['gente'][eu]['estado'] == 'vivo' else None
    try:
        for i in range(passos + 1):
            if E['gente'][eu]['estado'] != 'vivo' or time.time() - t0 > seg: break
            fase = 'acontece'; a = []
            try:
                if i == passos:                             # e depois de tudo, o tempo passa: o que ficou pendurado vence, dia a dia
                    fase = 'o tempo depois'
                    for _ in range(depois):
                        if E['gente'][eu]['estado'] == 'vivo': um_dia()
                    r += [('inválido', 'depois', z) for z in estado.valida(E)[:2]]; r += [('prata', 'depois')] * (not mundo_inteiro and abs(mercado.prata_do_mundo(E) - p0) > 1e-6); [f(E) for f in (tramas.mesa, tramas.voce, tramas.retomar, tramas.so_mestre)]; break
                _acontece(E, eu, R) if R.random() < .55 else None; fase = 'gravação'; E.pop('_so', None)
                if i % (12 if LONGA else passos) == (0 if LONGA else 34): q(estado.grava, E); E = estado.carrega(); estado.da_etapa_registra(E)
                fase = 'comando'; a = [str(x) for x in _comandos(E, eu, R)]; log.append(' '.join(a))
                telas = [['quedas']] + ([['cativo']] if quedas._cativo(E, eu) else [['cela']] if quedas._cela(E, eu) else [['ver'], ['servico'], ['oficina'], ['degredo']] + ([['ver', a[1]]] if a[0] in ('decide', '#fim', 'passo', '#toma', 'clausula') and len(a) > 1 else []))
                for x in telas:                             # o que a tela disse antes: nada que custe caro pode sair daqui para fora
                    try: visto += '\n' + str(q(tramas.comando, E, x))
                    except SystemExit as e: visto += '\n' + str(e)
                visto = (visto + '\n' + '\n'.join(str(y) for y in E['turno'].get('notas') or []) + '\n' + '\n'.join(y['pede'] + str(y['opcoes']) for _, y in caixa.abertos(E)))[-30000:]; olha_save = LONGA or i % 2 == 0; antes = bytes_(E) if olha_save else None; m0, c0, i0, pr = E['gente'][eu]['moedas'], dict(E['gente'][eu]['carga']), {k: x['nome'] for k, x in E['itens']['itens'].items() if x.get('dono') == eu}, mercado.prata_do_mundo(E); d1 = E['relogio']['dia']; nd = len(E['turno'].get('dados') or [])
                try:
                    t = q(getattr(missoes, {'#toma': 'toma', '#larga': 'larga', '#entrega': 'entrega'}[a[0]]) if a[0] != '#fim' else tramas.fim, E, eu, *a[1:], *([True] if a[0] == '#toma' else [])) if a[0][0] == '#' else q(tramas.comando, E, a); ok[a[0]] += 1; t = str(t)
                    r += [('texto', a, y, t[max(0, t.find(y) - 80):t.find(y) + 60]) for y in ('None', "{'", '{}', '[]', 'nan ', "('") if y in t and a[0] != 'mestre'][:1]
                    if d1 == E['relogio']['dia']:           # o dia não virou: o que saiu dele, saiu deste comando
                        s = m0 - E['gente'][eu]['moedas']; foi = [n for k, n in i0.items() if (E['itens']['itens'].get(k) or {}).get('dono') != eu]
                        if s > 4 and str(int(s)) not in visto and str(int(s)) not in ' '.join(a): r.append(('caro sem aviso', a, s, t[:140]))
                        r += [('peça sem aviso', a, n, t[:140]) for n in foi if n not in visto and not (a[:2] == ['cela', 'foge'] and 'deixa na portaria as peças' in visto) and not any(k in ' '.join(a) for k in i0)]
                    for y in (E['turno'].get('dados') or [])[nd:] if a[0] in ('passo', 'cativo', 'cela') and len(a) > 2 else []:      # o número do dado, e a chance dele, estavam na tela de antes
                        dados += 1; so = 'so' in a and f"{Q.FUGA['ferido']} menos se for só" in visto; r += [('dado sem aviso', a, y.get('contra'), t[:140])] * (a[0] != 'passo' and f"contra {y['contra']} (" not in visto and not (so and f"contra {y['contra'] + Q.FUGA['ferido']} (" in visto) or a[0] == 'passo' and '% de passar' not in visto)
                    visto += '\n' + t
                except SystemExit as e:
                    nao += 1; e = str(e); r += [('recusa que grava', a, e[:140])] * ('ada mudou' in e and olha_save and bytes_(E) != antes) + [('campo recusado', a, e[:200])] * (e.startswith('evento') or 'recusado, nada mudou' in e) + [('recusa sem "Nada mudou"', a, e[:140])] * ('ada mud' not in e and 'luta' not in e and a[0][0] != '#') + [('recusa gaguejada', a, e[-140:])] * (e.count('ada mudou') > 1 or '..' in e)
                if abs(mercado.prata_do_mundo(E) - pr) > 1e-6 and not (mundo_inteiro and d1 != E['relogio']['dia']): r.append(('prata', a, mercado.prata_do_mundo(E) - pr))
                fase = 'luta'; _acaba_lutas(E, R)
                fase = 'relógio'
                for _ in range(R.choice([0, 0, 1, 1, 2]) if not mundo_inteiro else R.choice([0, 0, 0, 1])):
                    if R.random() < .1: estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA * R.choice([6, 20, 27])]], texto='semanas')
                    um_dia()
                if R.random() < .3 and (ab := caixa.abertos(E)):
                    fase = 'caixa'; x, y = R.choice(ab); l = R.choice(list(y['opcoes'])); a = a + [y['pede'][:60], l]
                    try: q(caixa.responde, E, x, l)
                    except SystemExit as e: r += [('caixa', a, str(e)[:160])] * ('não cabe agora' not in str(e))      # a recusa limpa da própria caixa
                fase = 'telas'
                if i % (6 if LONGA else passos) == (0 if LONGA else 34): r += [('inválido', a, z) for z in estado.valida(E)[:2]]
                if i % 6 == 0: [f(E) for f in (tramas.mesa, tramas.voce, tramas.retomar, tramas.so_mestre)]
            except (Exception, SystemExit) as e:
                import traceback; tb = traceback.extract_tb(e.__traceback__); r.append((f'{type(e).__name__} em {fase}', a, str(e)[:200], ' < '.join(f'{os.path.basename(f.filename)}:{f.lineno}' for f in tb[-3:][::-1]))); break
    finally: ato._mundo_vira = v0; missoes.confere, missoes.longe_da_paga = cf, lg; classe.fim_do_ato = fa
    varre.log = log; varre.dados = getattr(varre, 'dados', 0) + dados
    return r, ok, nao, E['relogio']['dia'] - d0
def c19():
    """a varredura curta: centenas de comandos de verdade, gravados, com o relógio andando além do maior prazo da área (um ano)"""
    r = []; ok = collections.Counter(); nao = dias = 0
    for s in range(60 if LONGA else 7): x = varre(s, 130 if LONGA else 70, depois=370 if LONGA or s == 0 else 0); r += [(s, *y) for y in x[0]]; ok += x[1]; nao += x[2]; dias += x[3]
    meta('C19', not r and sum(ok.values()) > 150 and len(ok) >= 20, f'{sum(ok.values())} comandos feitos ({len(ok)} palavras) e {nao} recusados, em {dias} dias de relógio: nenhuma exceção, nenhum campo recusado, a mesma prata, nada caro sem aviso antes, {varre.dados} dados com o número já dito; tortos: {r[:4]}')


if __name__ == '__main__':
    ato._mundo_vira = _barato; so = sys.argv[1:]
    for f in (c1, c2, c3, c4, c5, c6, c7, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20):
        if not so or f.__name__ in so: a = time.time(); f(); print(f'       ({time.time() - a:.1f} s)', flush=True)
    print(f"{'TUDO PASSOU' if not ERROS else 'FALHARAM: ' + ', '.join(ERROS)} em {time.time() - T0:.0f} s"); sys.exit(bool(ERROS))
