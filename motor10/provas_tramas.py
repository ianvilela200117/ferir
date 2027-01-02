#!/usr/bin/env python3
"""provas_tramas.py — A ETAPA DA VARIEDADE, área 15, parte 1: AS MISSÕES COM MOTIVO E O PEDIDO REPETIDO (tramas.py, tabelas_tramas.py).      (variedade)

As metas, escritas ANTES de rodar (as das quedas e dos casos estão em provas_quedas.py e provas_casos.py):
  T1 OS REGISTROS: 20 motivos, 12 fins, 16 complicações, 9 contas, 22 pedidos, 4 cenas; toda chave de alma existe; todo motivo tem 3 fins ou mais; `erva_em_dobro` não está em lugar nenhum; as palavras dos comandos conferem.
  T2 A PARTE COM TRAMA: em 2 anos de papéis (a mistura de tipos medida no mundo que anda, com as coisas que o quadro pede de verdade), nenhum motivo fala de coisa que o papel não pede (par proibido: zero); 25% a 40% das missões de gente têm motivo; nenhum motivo acima de 12%; nunca mais de 4 abertas ao alcance dele, nem duas em 2 dias; o papel que paga em cama, em matéria ou em ensino não traz motivo que fala da prata da paga, e o `matar` de uma casa não traz rastro nem sangue. (O papel sintético; no mundo inteiro que vira, com e sem personagem: `ano`.)
  T3 NENHUM FIM MELHOR EM TUDO: em cada motivo e em cada tipo de missão que o aceita, nenhum fim ganha ou empata em paga, memória, tempo e conta ao mesmo tempo (a farpa conta uma vez só).
     O ganho médio em prata das missões de gente, com motivo em 25% e em 40% delas e os fins escolhidos por igual, fica entre 0,8 e 1,15 do de hoje.
  T4 CADA FIM SE FAZ: todos os fins de todos os motivos, do começo ao fim: a prata do mundo não muda, o save segue válido, e o que não cumpre não é falta.
  T5 CADA COMPLICAÇÃO E CADA CENA, com cada letra: idem. A que o cuidado evita não aparece.
  T6 CADA CONTA, com cada resposta: chega, pergunta, cumpre-se na virada seguinte; a prata não muda. No máximo uma por semana, e um pedido na caixa por semana.
  T7 SABER: quem pergunta, ouve a rua e olha chega à verdade em 60% a 80% das vezes; quem só faz, em menos de 20%. Antes de duas pistas, nem a verdade nem a leitura saem em tela nenhuma.
  T8 O PEDIDO: dois abertos nunca têm a mesma frase, em 200 sementes (com -v; 60 sem ele); o segredo guardado até o fim não perde opinião; contado, quem pediu só sabe depois; o pedido igual na caixa é recusado.
  T9 O MUNDO USA: o rival fecha de 5 jeitos ou mais; quem poupa deixa o alvo vivo; o papel que ninguém pega muda alguma coisa e sai na notícia.
  T10 O SILÊNCIO E O PESO: sem o marco, o mundo fica igual, byte a byte; a virada custa até 0,03 s e 2,5 KB por dia; a MESA da área cabe em 250 bytes; o que é do arquivo do Mestre não sai em `ver`, `mesa` nem `voce`.
  T12 NADA PENDURADO: cada uma das 4 cenas abre sozinha, pelo caminho do jogo, e passa se ele não responde; toda função aberta das três partes tem quem a chame, e todo ponto em que elas se penduram existe; rodado como comando, cada ponto se pendura uma vez só.
  T11 A LUTA: a missão não dá força a ninguém: o que muda numa luta é o alvo (já ferido, mãe de ninhada); medido em luta.duelos(var=True).
  T15 A LETRA CUMPRE O QUE DIZ: todo custo de uma letra (bloco, prata, comida, matéria, cansaço) está na linha dela; a chance e o número escritos são os do dado, e o que saiu se diz depois; a prata oferecida (o segundo pedido, o dobro, a aposta) é a que entra, com quem oferece rico e pobre; a paga, a sobra e o adiantamento da testemunha ditos antes são os que entram, com o pagador pobre; o fim sem paga diz quem fica grato, a quem já sabe, e o `ver` mostra a aposta; a viagem para na escolha e `segue` chega.

Nada é gravado no save. Uso: python3 provas_tramas.py [T1 ...] [-v] (uns 20 s de processador; as três provas da área juntas, cerca de 60) · `python3 provas_tramas.py ano` roda, à parte, 2 anos do mundo inteiro em 6 sementes, com e sem personagem (de 2 a 7 minutos cada; `ano 2 4` só essas; `ano com` só com ele)"""
import collections, contextlib, copy, io, json, os, pickle, random, re, secrets, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_tramas_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(15); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import estado, gera, cria, peso, gente, caixa, mercado, missoes, regiao, classe, caderno, etapa_variedade, alma, tramas as X, tabelas_tramas as T, tabelas_alma as TA, tabelas_lacos_var as TV, tabelas_mundo as M, tabelas_classes as TC, tabelas_segredo as TS, ganchos as G

ERROS = []; T0 = time.time(); UMA = '\x1b[0m'
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, flush=True); ERROS.append(n) if not ok else None
def conta(n, ok, txt): meta(n, all(ok.values()), f'{txt}: {sum(map(bool, ok.values()))} de {len(ok)}' + ('' if all(ok.values()) else ' FALTOU: ' + ', '.join([str(k) for k, v in ok.items() if not v][:12])))
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def sai(fn, *a):
    try: q(fn, *a); return None
    except SystemExit as x: return str(x)
def foto(E): return json.dumps({k: v for k, v in E.items() if k[0] != '_'}, sort_keys=True, default=str)

_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E); _M = copy.deepcopy(_E); q(etapa_variedade.entra, _M, frentes=('reinos', 'alma', 'tramas'))
_M['_novos'] = []; _E['_novos'] = []; EU = estado.eu(_M); _BYTES = {m: pickle.dumps(x) for m, x in ((True, _M), (False, _E))}


import gc; gc.collect(); gc.freeze(); gc.set_threshold(200_000, 20, 20)      # o mundo já montado sai da conta do coletor de lixo: ele era um terço de cada cópia
_V = [0]
def valida(E):
    """o save inteiro conferido, um caso em cada três (com -v, em todos): custa mais do que o resto do caso"""
    _V[0] += 1; return estado.valida(E) if _V[0] % 3 == 0 or '-v' in sys.argv else []
def mundo(marco=True): E = pickle.loads(_BYTES[marco]); estado.da_etapa_registra(E); return E
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def dia(E, n=1):
    for _ in range(n): ap(E, ['relogio', 6]); q(caixa.virada, E); q(X.virada, E)
def lugar(E): return E['gente'][EU]['lugar']
def gentes(E, lid=None, menos=()): lid = lid or lugar(E); return [k for k in sorted(alma.gente_viva(E, lid)) if k not in menos and not alma.crianca(E['gente'][k]) and E['gente'][k].get('papel')]
def rico(E, k, n): L = [x for x in E['lugares'] if (E['lugares'][x].get('estoque') or {}).get('prata', 0) > n]; ap(E, ['estoque', L[0], 'prata', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n])
def carrega(E, **c): ap(E, *[['pessoa', EU, 'carga.' + (b.replace('_', ':')), 'soma', n] for b, n in c.items()])
def mestre_da_forja(E, g=4): ap(E, ['pessoa', EU, 'maestria.forja', 'poe', g]) if (E['gente'][EU].get('maestria') or {}).get('forja', 0) < g else None


PRATA = 60
def missao(E, tipo, k=None, c=None, q_=None, v=0, de=None, prazo=30, **mais):
    """uma missão de verdade no quadro do lugar dele, com o motivo pedido. O id"""
    lid = lugar(E); L = gentes(E); de = de or L[0]; W = E['mundo']; n = ((W.get('seq') or {}).get('missao') or 0) + 1; mid = f'm{n:04d}'; h = E['relogio']['dia']; er = next(x for x, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo' and l.get('bichos'))
    if E['gente'][de]['moedas'] < PRATA: rico(E, de, PRATA)
    reg = dict(de=de, onde=lid, tipo=tipo, alvo='erva:0', n=1, paga=20, prazo=h + prazo, frente=None, estado='aberta', quem=None, desde=h, cat=0); fr = next((f for f, y in sorted((W.get('frentes') or {}).items()) if not y.get('fim') and y.get('dono') in E['gente'] and E['gente'][y['dono']]['estado'] == 'vivo'), None)
    if tipo == 'caça': reg.update(alvo=max(E['lugares'][er]['bichos'], key=lambda b: E['lugares'][er]['bichos'][b]), ermo=er)
    if k and T.MOTIVOS[k]['q'] == 'alvo': reg.update(frente=fr)
    if tipo == 'leva': reg.update(tipo='entrega', leva=True, com=L[1], alvo='um embrulho', perto=True, para=EU)
    if tipo == 'colhe': reg.update(tipo='entrega', alvo='erva:0')
    if tipo in ('matar', 'investigar', 'limpar'): reg.update(frente=fr, alvo=fr, nome_alvo='a ameaça', ermo=er)
    if tipo == 'escolta': reg.update(quem_vai=L[2], alvo=lid)
    reg.update(mais); suj = q_
    if k and not suj:
        r = T.MOTIVOS[k]['q']; suj = X._do_meio(E, reg, k)[1] if r in ('recebe', 'vai', 'alvo', 'de') else None if r in ('rua', 'antes') else next(x for x in L[3:] if x not in (reg['de'], reg.get('com')))
    if k or c: reg['trama'] = dict(m=k, c=c, q=suj, v=v)
    ap(E, ['mundo', 'seq', 'missao', 'soma', 1], ['mundo', 'missoes', mid, 'poe', reg]); return mid
def pronta(E, mid, sei=('voz', 'rua', 'mao'), **mais): ap(E, *[['mundo', 'missoes', mid, a, 'poe', b] for a, b in {**dict(estado="tomada", quem=EU, ev0=0, la=1, sei=list(sei)), **mais}.items()])


class feito:
    """dentro dele, o que o papel pedia está feito (o que se mede aqui é o fim, e não a caçada)"""
    def __enter__(self): self.c, self.l = missoes.confere, missoes.longe_da_paga; missoes.confere = lambda *a: (True, 'feito'); missoes.longe_da_paga = lambda *a: False
    def __exit__(self, *a): missoes.confere, missoes.longe_da_paga = self.c, self.l


class lidas:
    """dentro dele, a alma de cada pessoa se lê uma vez por dia (nada ali muda ninguém): era metade do que a T2 e a T8 custavam"""
    def __enter__(self): self.de = de = alma.de; L = {}; alma.de = lambda E, k, *a: L[z] if (z := (id(E), E['relogio']['dia'], k, a)) in L else L.setdefault(z, de(E, k, *a))
    def __exit__(self, *a): alma.de = self.de


def provido(E): rico(E, EU, 60) if E['gente'][EU]['moedas'] < 60 else None; carrega(E, metal_0=6, comida=10, madeira_0=4, erva_0=3); mestre_da_forja(E)
def trata(txt): return txt if isinstance(txt, str) else '\n'.join(txt or [])
def cara(E, mid):
    """com quem se fala tem de estar ali"""
    m = E['mundo']['missoes'][mid]; L = [k for k in (X.quem(m), (m.get('trama') or {}).get('q')) if k in E['gente'] and estado.onde(E, k) != lugar(E) and E['gente'][k]['estado'] == 'vivo']
    if L: ap(E, *[['pessoa', k, 'lugar', 'poe', lugar(E)] for k in L])


def t1():
    ok = {}; A = set(TA.DESEJOS) | set(TA.MEDOS) | set(TA.LIMITES) | set(TA.SEGREDOS) | set(TA.DIVIDAS); al = {k for f in T.FINS.values() for k in f['quem']}
    for n, t, x in (('motivos', T.MOTIVOS, 20), ('fins', T.FINS, 12), ('complicações', T.COMPLICA, 16), ('contas', T.CONTAS, 9), ('pedidos', T.PEDIDOS, 22), ('cenas', T.CENA, 4)): ok[f'{n} {len(t)}'] = len(t) == x
    ok['as chaves da alma'] = not [a for r in T.MOTIVOS.values() for a in r['a'] if a not in A] and not al - A
    ok['três fins ou mais'] = all(1 + len(r['x']) >= 3 for r in T.MOTIVOS.values()); ok['os fins existem'] = all(f in T.FINS for r in T.MOTIVOS.values() for f in r['x']); ok['as contas existem'] = all(y['conta'][0] in T.CONTAS for r in T.MOTIVOS.values() for y in [r['feito'], *r['x'].values()] if y and y.get('conta'))
    ok['as farpas existem'] = all(y['farpa'][0] in TV.FARPAS for r in T.MOTIVOS.values() for y in [r['feito'], *r['x'].values()] if y and y.get('farpa'))
    par = {(k, t, a) for k, r in T.MOTIVOS.items() for t in r['t'] for a in COISAS.get(t, ['x'])}; vale = {x for x in par if X._serve(dict(tipo='entrega' if x[1] in ('leva', 'colhe') else x[1], leva=x[1] == 'leva', alvo=x[2]), x[0])}; e = [y for x in vale for y in torto(*x)]; tr = dict(troca=dict(k='casa', dias=3)); e += [(x[0], 'troca') for x in vale if x[0] in SO_PRATA and X._serve(dict(tipo='entrega' if x[1] in ('leva', 'colhe') else x[1], leva=x[1] == 'leva', alvo=x[2], **tr), x[0])]; ok[f'nenhuma frase fala de outra coisa {e[:3]}'] = not e; ok['a régua vê o que o filtro tira'] = len({x[0] for x in par - vale if torto(*x)}) >= 8
    ok['cada coisa tem motivo'] = all(sum(x[1:] == (t, a) for x in vale) >= 2 for t, L in COISAS.items() for a in L); ok['a coisa é do quadro'] = all(y in [z.split(':')[0] for z in COISAS[t]] for r in T.MOTIVOS.values() for t, L in (r.get('serve') or {}).items() for y in L) and set(T.INTEIRO) <= set(COISAS['leva']); ok['a fala é do papel dele'] = all(t in r['t'] for r in T.MOTIVOS.values() for c in ('serve', 'fala') for t in r.get(c) or {})
    ok['a erva não está'] = 'erva_em_dobro' not in T.MOTIVOS and 'herda_a_briga' in T.MOTIVOS and not any('erva_em_dobro' in open(f, encoding='utf8').read() for f in ('tramas.py', 'tabelas_tramas.py', 'casos.py', 'quedas.py', 'tabelas_segredo.py') if os.path.exists(f))
    ok['todo tipo tem motivo'] = all(sum(t in r['t'] for r in T.MOTIVOS.values()) >= 4 for t in ('matar', 'escolta', 'investigar', 'limpar', 'leva', 'caça', 'colhe')); ok['toda complicação tem quando'] = {r['qd'] for r in T.COMPLICA.values()} == {'tomar', 'caminho', 'lugar', 'entrega'}
    import tabelas_palavras as P; ok['as palavras'] = set(X.COMANDOS) <= set(P.PALAVRAS['tramas']) and 'fim' in P.PALAVRAS['missoes'] and set(getattr(X.mod('casos'), 'COMANDOS', {})) <= set(P.PALAVRAS['tramas'])
    E = mundo(); ok['o erro sai limpo'] = True
    for a in (['nada'], ['ver', 'm9999'], ['passo', 'm9999', 'a'], ['pergunta'], ['clausula', 'm0001', 'zzz'], ['rua', 'm9999'], ['passo', 'naufrago', 'a'], ['pergunta', 'm9999', 'cara']):
        f = foto(E); t = sai(X.comando, E, a); ok['o erro sai limpo'] &= bool(t) and foto(E) == f
    conta('T1', ok, 'os registros')


# a coisa que o papel pede, e o que a frase não pode dizer dela (escrito à mão aqui, sem olhar a coluna `serve`)
import tabelas_porta as TP
COISAS = dict(leva=[x[0] for x in TP.LEVA], colhe=list(TP.COLHE), caça=[*TP.CACA, 'aranha'])
COME = ('corça', 'javali')
PROIBE = [      # (a palavra na frase do motivo ou do fim, em que papel e com que coisa ela cabe)
 (r'\bcarta\b|\blacre\b|quem está escrito', lambda t, a: a == 'uma carta lacrada'), (r'estanho|não canta|ourives', lambda t, a: a == 'um anel de noivado'), (r'desembrulhe|enrolada no que você leva', lambda t, a: a in ('meia colcha', 'um sino sem badalo')),
 (r'(?<!bota de )\bcouro\b|\bcarne\b|\bprovar\b', lambda t, a: t == 'caça' and a in COME), (r'\bpelo gasto|coleira', lambda t, a: t == 'caça' and a in COME + ('lobo', 'urso')), (r'sem o bicho|Só o bicho|é bicho', lambda t, a: t in ('caça', 'limpar')), (r'claro que é para mim', lambda t, a: t in ('caça', 'colhe')),
 (r'medida para outra pessoa', lambda t, a: False), (r'embrulho', lambda t, a: t == 'leva'), (r'de que entregou|o recibo|a quem recebe', lambda t, a: t == 'leva'), (r'Limpe tudo', lambda t, a: t == 'limpar'), (r'enquanto o perigo durar|uma bota de couro claro|segurava o preço', lambda t, a: t != 'caça' or a not in ('corça', 'ratazana')),
 (r'O que eu pedi pode esperar', lambda t, a: t != 'caça' or a in COME), (r'curandeiro já não cobra', lambda t, a: t != 'colhe' or a == 'erva:0')]
SO_PRATA = {'bolsa_alheia', 'ultimo_gosto'}      # os que falam da prata da paga: não cabem no papel que paga em cama, em matéria ou em ensino
BICHO_OU_GENTE = {'quer_que_falhe'}               # os que falam de rastro: não cabem no `matar` de uma casa
def torto(k, t, a):
    """as frases do motivo k que dizem outra coisa do que o papel (t, a) pede"""
    r = X._mo('m', dict(tipo='entrega' if t in ('leva', 'colhe') else t, leva=t == 'leva', alvo=a, trama=dict(m=k))); return [(k, t, a, p) for p, f in PROIBE for y in [' · '.join([r['diz'], r['rua'], r['mao'], r['v'], r.get('ou') or '', r['vence'], r['quer'], *[z.get('n') or '' for z in r['x'].values()]])] if re.search(p, y, re.I) and not f(t, a)]


TAREFA = 3          # os blocos do que o papel pede, em média: quem não o faz não os gasta
def vetor(E, k, t, f, d, forja=2):
    """(a paga líquida, a memória, o tempo, a conta que volta) de um fim. A farpa conta uma vez, e no lugar da memória daquela pessoa"""
    pr = {b: mercado.preco(E, lugar(E), b) or 0 for b in ('metal:0', 'comida')}; q_ = T.MOTIVOS[k]['q']; tem = lambda x: x != 'suj' or q_ in ('laco', 'magoa', 'recebe', 'vai', 'alvo', 'de')
    p = 20 * d.get('paga', 0) + 40 * (d.get('ganha', 0) if f != 'dono' else 0) + (d['rende'][1] * pr[d['rende'][0]] if d.get('rende') else 0) - d.get('bolso', 0) - (X._metal(d) * pr['metal:0'] if X._forja(f, d) else 0) - (d['mat'][1] * pr.get(d['mat'][0], 2) if d.get('mat') else 0) - (T.LEVA_DIAS * pr['comida'] if f == 'leva' else 0)
    m = {x: d.get(x) or 0 for x in ('de', 'suj', 'seg')}; fp = d.get('farpa')
    if fp: m[fp[1]] = -max(3, -m[fp[1]])
    mem = sum(v for x, v in m.items() if tem(x)) + 3 * (d.get('rua') or 0) + 2 * bool(d.get('favor')) - 2 * (d.get('frente') or 0)
    c = d.get('conta'); ch = 0 if not c else max(T.FALSO[2], T.FALSO[0] - T.FALSO[1] * forja) if c[2] == 'forja' else c[2]; return round(p, 2), mem, -((d.get('blocos') or 0) + (TAREFA if d.get('est') == 'cumprida' and not d.get('sem') else 0)), round(ch * T.CONTAS[c[0]]['vale'], 2) if c else 0


def t3():
    E = mundo(); ruim = []; ganho = []; n = 0; pior = set(); quase = set(); FOLGA = (2, 1, 1, .2)      # a prata que o `dono` acha é da pessoa do meio, não dele
    for k, r in T.MOTIVOS.items():
        for t in r['t']:
            V = {f: vetor(E, k, t, f, d) for _, f, d in X.fins_de('m', dict(tipo=t, trama=dict(m=k))) if f != 'aperta' and not (f == 'leva' and r['q'] in ('de',))}; n += 1
            for f, v in V.items():
                if all(all(a >= b for a, b in zip(v, w)) for g, w in V.items() if g != f): ruim.append((k, f, V))
            ganho.append(sum(v[0] for v in V.values()) / len(V) / 20)
            for fj in range(5):                                # nenhum fim é sobra: a nenhum outro ele perde (ou empata) nas quatro, com qualquer mão de forja; e nenhum está a um fio de ganhar de todos
                W = {f: vetor(E, k, t, f, d, fj) for _, f, d in X.fins_de('m', dict(tipo=t, trama=dict(m=k))) if f in V}
                pior |= {(k, f, g) for f, v in W.items() for g, w in W.items() if g != f and all(b >= a for a, b in zip(v, w))}
                quase |= {(k, f) for f, v in W.items() if all(all(a + z >= b for a, b, z in zip(v, w, FOLGA)) for g, w in W.items() if g != f)}
    unico = {k for k, f, _ in ruim}; media = sum(ganho) / len(ganho); ok = {'nenhum melhor em tudo': not ruim, f'nenhum pior em tudo que outro {sorted(pior)[:4]}': not pior, f'nem a um fio de ganhar de todos {sorted(quase)[:4]}': not quase, 'o ganho médio': all(.8 <= 1 - x + x * media <= 1.15 for x in (.25, .4))}
    conta('T3', ok, f'os fins: {n} pares de motivo e tipo, a paga média de um fim é {media:.2f} da do papel; nenhum perde de outro nas quatro medidas, de Forja 0 a 4; com motivo em 40% das missões, o ganho é {.6 + .4 * media:.2f} do de hoje')
    for x in ruim if '-v' in sys.argv else []: print('   ', x)


def t2():
    """dois anos de papéis: a gente de verdade do mundo pede, com a mistura de tipos que o mundo que anda mostrou em 2 anos (166 missões). Dois volumes: o de lá, e o de um mundo com gente que pede quatro vezes mais"""
    MIS = ['caça'] * 88 + ['colhe'] * 24 + ['limpar'] * 19 + ['matar'] * 18 + ['investigar'] * 13 + ['escolta'] * 4; fr = []; mm = []; C = collections.Counter(); tot = com = 0; pior = 0; junto = 0; comp = casas = 0; proibidos = []
    for s, V in enumerate((.5, .23, .5, .23, .5)):      # o último é o mundo em que um papel de perto em cada três paga em cama, em matéria ou em ensino: nele só se mede o que o motivo diz da paga
        E = mundo(); E['relogio']['semente'] = E['relogio']['semente'] + s; r = random.Random(s); G_ = [k for k in sorted(alma.gente_viva(E)) if not alma.crianca(E['gente'][k]) and E['gente'][k].get('papel') in ('senhor', 'capitão', 'caçador', 'ferreiro', 'curandeiro', 'mercador', 'lavrador', 'nobre', 'taverneiro', 'sacerdote', 'ancião')]
        fs = [f for f, y in sorted((E['mundo'].get('frentes') or {}).items()) if not y.get('fim')]; W = E['mundo']; W['missoes'] = {}; h0 = E['relogio']['dia']; n = 0; c = collections.Counter(); viz = regiao.saltos(E, lugar(E), so_abertas=False)
        for d in range(728):
            E['relogio']['dia'] = h0 + d
            for m in [m for m, y in W['missoes'].items() if y['prazo'] < E['relogio']['dia'] - 60]: del W['missoes'][m]
            for m in W['missoes'].values(): m['estado'] = 'venceu' if m['prazo'] < E['relogio']['dia'] else m['estado']
            for m in [m for m in W['missoes'].values() if m['estado'] == 'aberta' and m['desde'] == E['relogio']['dia'] - 7]: m['estado'] = 'cumprida' if r.random() < .45 else 'aberta'      # 27 das 60 acharam quem as fizesse
            if (x := r.random()) < V + V / 7:                  # e uma parte, das de perto, no lugar dele
                t = r.choice(MIS) if x < V else r.choice(('leva', 'colhe', 'caça')); q_ = r.choice(G_ if x < V else [k for k in G_ if E['gente'][k]['lugar'] == lugar(E)]); lid = E['gente'][q_]['lugar']; o = [k for k in G_ if k != q_]; n += 1
                reg = dict(de=q_, onde=lid, tipo='entrega' if t in ('leva', 'colhe') else t, alvo=r.choice(COISAS[t]) if t in COISAS else f'x{n}', n=1, paga=10, prazo=E['relogio']['dia'] + r.randint(14, 30), frente=r.choice(fs) if t in ('limpar', 'matar', 'investigar') and fs else None, estado='aberta', quem=None, desde=E['relogio']['dia'], cat=0)
                if t == 'leva': reg.update(leva=True, com=q_, de=r.choice(o))
                if s == 4 and t in ('leva', 'colhe', 'caça') and n % 3 == 0: reg['troca'] = [dict(k='casa', dias=3), dict(k='materia', bem='madeira:0', n=2), dict(k='ensino', arte='forja', n=2)][n // 3 % 3]; reg['paga'] = 0      # a porta também paga em cama, em matéria e em ensino
                if t == 'escolta': reg.update(quem_vai=r.choice(o), alvo=lid)
                with lidas(): x = dict(X.trama(E, reg)); reg.update(x); W['missoes'][f'p{n}'] = reg; k = (x.get('trama') or {}).get('m'); c[k] += 1; proibidos += torto(k, t, reg['alvo']) if k else []; dn = (W['frentes'].get(reg['frente']) or {}).get('dono') if t == 'matar' else None; casa = bool(dn) and dn not in E['gente'] and not dn.startswith('chefe:'); casas += casa; proibidos += [(k, 'troca')] * (k in SO_PRATA and 'troca' in reg) + [(k, dn)] * (casa and k in BICHO_OU_GENTE) + [('ja_ferido', dn)] * (casa and (x.get('trama') or {}).get('c') == 'ja_ferido'); comp += s < 4 and bool((x.get('trama') or {}).get('c'))
                ali = [y for y in W['missoes'].values() if (y.get('trama') or {}).get('m') and viz.get(y['onde'], 99) <= T.PERTO]; pior = max(pior, sum(y['estado'] == 'aberta' for y in ali)); ds = sorted(y['desde'] for y in ali); junto += any(b - a < T.CADA for a, b in zip(ds, ds[1:]))
            if d % 7 == 0: X._anota(E); E['_novos'] = []
        if s == 4: trocas = sum('troca' in y for y in W['missoes'].values()); break
        tot += n; com += n - c[None]; fr.append(1 - c[None] / n); del c[None]; C += c; mm.append(max(c.values()) / sum(c.values()))
    raros = set()                                              # o motivo de uma coisa só (a carta lacrada é um papel em cada 200) pode faltar em 4 mundos: então o papel dele aparece 60 vezes, e ele tem de sair, na mesma conta
    for k in set(T.MOTIVOS) - set(C):
        for t, L in ((t, L) for t, L in (T.MOTIVOS[k].get('serve') or {}).items() if len(L) == 1):
            for i in range(60):
                E = mundo(); g = gentes(E); reg = dict(de=g[i % 3 + 1], onde=lugar(E), tipo='entrega' if t in ('leva', 'colhe') else t, alvo=L[0], n=1, paga=10, prazo=E['relogio']['dia'] + 20, frente=None, estado='aberta', quem=None, desde=E['relogio']['dia'], cat=0, **(dict(leva=True, com=g[i % len(g)]) if t == 'leva' else {})); E['relogio']['semente'] += i
                if (dict(X.trama(E, reg)).get('trama') or {}).get('m') == k: raros.add(k); break
    top = C.most_common(1)[0]; ok = {'a parte': all(.25 <= f <= .40 for f in fr), 'o motivo mais comum': top[1] / com <= .12, 'nem num mundo só': max(mm) <= .13, 'quatro abertas': pior <= T.ABERTAS, 'uma a cada 2 dias': junto == 0, f'os vinte saem, menos {sorted(set(T.MOTIVOS) - set(C) - raros)}': len(set(C) | raros) == 20, f'houve casa no alvo ({casas}), e papel sem prata': casas >= 5 and trocas >= 5, f'nenhum par proibido {proibidos[:3]}': not proibidos}
    conta('T2', ok, f"em 2 anos, 4 mundos (dois cheios, dois quietos), {tot} missões: com motivo {', '.join(f'{f:.0%}' for f in fr)}; o mais comum, {top[0]}, {top[1] / com:.1%} das que têm; {len(C)} motivos saíram, e {len(raros)} quando o papel dele apareceu; {comp / tot:.0%} com complicação; até {pior} abertas ao alcance")


def corre(E, mid, l, nome, ok):
    """um fim do começo ao fim, com as contas de antes e depois"""
    p0 = mercado.prata_do_mundo(E); fama = E['gente'][EU].get('fama') or 0; f = next(x for x in X.fins_de(mid, E['mundo']['missoes'][mid]) if x[0] == l)
    with feito():
        try: t = q(X.fim, E, EU, mid, l)
        except SystemExit as x: ok[nome] = False; NOTA.append((nome, str(x))); return ''
        n = 0
        while E['mundo']['missoes'][mid]['estado'] == 'tomada' and n < 3 and f[1] != 'aperta':      # a peça que saiu errada, a escolha que ficou na mesa
            n += 1; m = E['mundo']['missoes'][mid]
            if (m.get('cp') or {}).get('l') == '?': q(X.passo, E, EU, mid, 'a'); continue
            if m.get('of'): ap(E, ['mundo', 'missoes', mid, 'of', 'poe', None], ['mundo', 'missoes', mid, 'obra', 'poe', f[1]])
            try: t += q(X.fim, E, EU, mid, l)
            except SystemExit as x: NOTA.append((nome, str(x))); break
    m = E['mundo']['missoes'][mid]; est = m['estado']; v = valida(E)
    ok[nome] = (est == f[2].get('est', 'tomada')) and mercado.prata_do_mundo(E) == p0 and not v and (est != 'falhou' or (E['gente'][EU].get('fama') or 0) >= fama) and t and '{' not in t and 'None' not in t
    if not ok[nome]: NOTA.append((nome, est, mercado.prata_do_mundo(E) - p0, v[:2], t[:300]))
    return t


NOTA = []
def t4():
    ok = {}; n = 0
    for k, r in T.MOTIVOS.items():
        ts = r['t'] if '-v' in sys.argv else (r['t'][len(k) % len(r['t'])],)      # com -v, em todos os tipos
        for t in dict.fromkeys(ts):
            for l, f, d in X.fins_de('m', dict(tipo=t, trama=dict(m=k))):
                E = mundo(); provido(E); mid = missao(E, t, k, v=n % 2 if r.get('ou') else 0); pronta(E, mid); cara(E, mid); m = E['mundo']['missoes'][mid]; n += 1
                if f == 'leva' and (not m['trama']['q'] or E['gente'][m['trama']['q']].get('papel') in T.SENHORES): ap(E, ['mundo', 'missoes', mid, 'trama', 'poe', dict(m['trama'], q=next(x for x in gentes(E) if E['gente'][x]['papel'] not in T.SENHORES and x != X.quem(m)))])
                if f == 'chama' and not any(E['gente'][x]['papel'] in T.SENHORES + ('guarda',) for x in gentes(E)): ap(E, ['pessoa', next(x for x in sorted(E['gente']) if E['gente'][x].get('papel') == 'guarda' and E['gente'][x]['estado'] == 'vivo'), 'lugar', 'poe', lugar(E)])
                if f == 'aperta': cara(E, mid); q(X.fim, E, EU, mid, l)
                corre(E, mid, l, f'{k}.{f}/{t}', ok); dia(E, 1)
    if '-v' in sys.argv: [print('   ', x) for x in NOTA[:25]]
    conta('T4', ok, 'cada fim se faz, sem criar nem perder prata')


def leva_a(E, mid, qd):
    """a complicação do momento, por onde ela vem de verdade"""
    m = E['mundo']['missoes'][mid]; pt = {'caminho': ('viagem.bloco', dict(estrada='x', para='y', sai=lugar(E))), 'lugar': ('ermo.entra', X._la(E, m))}
    if qd == 'tomar': return q(X.tomou, E, EU, mid)
    if qd == 'caminho' and (m.get('leva') or m['tipo'] == 'escolta'): return trata(q(X._na_estrada, E, EU, pt['caminho'][1]))
    if qd in ('lugar', 'caminho'): return trata(q(X._chegou, E, EU, pt['lugar'][1]))
    with feito(): return q(X.fim, E, EU, mid, 'a')


def t5():
    ok = {}
    for c, r in T.COMPLICA.items():
        for i, l in enumerate(r['op']):
            E = mundo(); provido(E); t = r['t'][i % len(r['t'])]; k = 'ultimo_gosto' if c == 'porta_de_luto' else None if r.get('so') else next(k for k, y in T.MOTIVOS.items() if t in y['t'] and y['q'] != 'alvo'); mid = missao(E, t, k, c); pronta(E, mid, sei=(), la=None); cara(E, mid); nome = f'{c}.{l}/{t}'
            if c == 'saiu_na_frente':
                import rivais; z = rivais.rivais(E)
                if z: ap(E, ['pessoa', z[0], 'lugar', 'poe', lugar(E)])
            if c == 'outro_pedido': o = next(x for x in gentes(E) if x not in (X.quem(E['mundo']['missoes'][mid]), E['mundo']['missoes'][mid]['trama']['q'])); rico(E, o, 30); X._vizinhos_de, vz = (lambda *a, **b: [o]), X._vizinhos_de
            for g in gentes(E) if c == 'revista' else ():      # o amigo na guarda deixa passar: aqui não há amigo
                if E['gente'][g]['papel'] in ('guarda', 'capitão') and (z := gente.afeto(E, g, EU)[0]): ap(E, ['pessoa', g, f'afeto.{EU}', 'soma', dict(a=-z, r=0)])
            if c == 'ninhada': ap(E, ['relogio', 6 * 91]) if (E['relogio']['dia'] % 364) // 91 else None; ap(E, ['mundo', 'missoes', mid, 'prazo', 'poe', E['relogio']['dia'] + 9])
            ap(E, ['relogio', 3]) if c in ('segue_voce', 'o_alvo_fala') and E['relogio']['bloco'] in (0, *M.ESCUROS) else None
            p0 = mercado.prata_do_mundo(E); s = leva_a(E, mid, r['qd']); m = E['mundo']['missoes'][mid]
            if c == 'outro_pedido': X._vizinhos_de = vz
            if (m.get('cp') or {}).get('l') != '?': ok[nome] = False; NOTA.append((nome, 'não veio', m.get('cp'), s)); continue
            txt = q(X.comando, E, ['ver', mid])
            try: x = q(X.comando, E, ['passo', mid, l, 'conta']) if 'teste' in r['op'][l][1] else ''; x += q(X.comando, E, ['passo', mid, l])
            except SystemExit as y: ok[nome] = False; NOTA.append((nome, str(y))); continue
            m = E['mundo']['missoes'][mid]; v = valida(E); ok[nome] = m['cp']['l'] == l and mercado.prata_do_mundo(E) == p0 and not v and s and '{' not in s + x and 'None' not in s + x and 'passo' in txt and bool(sai(X.comando, E, ['passo', mid, l]))
            if not ok[nome]: NOTA.append((nome, m, v[:2], x))
            if m['estado'] == 'tomada':                    # e a missão ainda se fecha
                with feito(): q(X.fim, E, EU, mid, 'a')
                ok[nome + ' fecha'] = E['mundo']['missoes'][mid]['estado'] == 'cumprida' and mercado.prata_do_mundo(E) == p0
    # a letra que tem dado diz a chance antes e o que saiu depois; na revista, quem responde é a lei do reino (a área 12)
    DADO = re.compile(r'\d em \d|metade das vezes'); tela = lambda E, mid, l: next(y for y in q(X.comando, E, ['ver', mid]).split('\n') if y.strip().startswith(l + ') '))
    for c, r in T.COMPLICA.items():
        for l, (t, d) in r['op'].items():
            if 'sorte' not in d and 'ferida' not in d: continue
            viu = set(); frases = set(d['sorte'][3:]) if 'sorte' in d else {'a perna abriu', 'as pernas aguentaram'}; antes = True
            for s in range(40):
                E = mundo(); provido(E); E['relogio']['semente'] += s; tp = next(z for z in r['t'] if z != 'escolta'); mid = missao(E, tp, None, c); pronta(E, mid, sei=(), la=None, cp=dict(l='?', d=E['relogio']['dia'])); cara(E, mid); y = '\n'.join(X._tela_cp(E, mid)); antes &= bool(DADO.search(next(z for z in y.split('\n') if z.startswith(f'  {l}) ')))); x = q(X.comando, E, ['passo', mid, l]); viu |= {z for z in frases if z in x}
                if viu == frases: break
            ok[f'{c}.{l}: a chance antes, e o que saiu depois'] = antes and viu == frases
    import reinos, reinos_vida as RV
    preso = 'erva:1'; prende = RV.proibido; RV.proibido = lambda E, pid, r: [dict(k=preso, lei=None, item=False)] if r == 'r_orvalia' else []      # a matéria com essência é da área 1: sem ela, a lista de proibidos vem de fora
    de = reinos.de
    for nome, r, alvo, mais, sai_, pal in (('procurado', 'r_hoje', 'erva:0', dict(r_hoje=dict(g=2)), True, 'a sua cara'), ('a lei', 'r_orvalia', preso, None, True, 'a lei daqui não'), ('limpo', 'r_orvalia', 'erva:0', None, False, 'nada do que você leva'), ('de outro reino', 'r_orvalia', 'erva:0', dict(r_mares=dict(g=2)), False, 'nada do que')):
        r1 = set(); achou = True
        for s in range(8):
            E = mundo(); provido(E); E['relogio']['semente'] += s; mid = missao(E, 'colhe', None, 'revista', alvo=alvo); ap(E, ['pessoa', EU, 'carga.' + alvo, 'soma', 1], ['pessoa', EU, 'marca.procurado', 'poe', mais]); pronta(E, mid, sei=(), la=None, cp=dict(l='?', d=1)); reinos.de = lambda *a: r
            try: achou &= pal in '\n'.join(X._tela_cp(E, mid)); q(X.comando, E, ['passo', mid, 'a'])
            finally: reinos.de = de
            r1.add(E['mundo']['missoes'][mid]['estado'] == 'falhou')
        ok[f'a revista, {nome}'] = achou and r1 == {sai_}
    RV.proibido = prende
    for c, faz in (('outro_pedido', dict(cl='dizer')), ('embrulho_mexe', dict(cl='abrir')), ('bolsa_vazia', dict(cl='testemunha')), ('hora_marcada', dict(perg=1))):
        E = mundo(); r = T.COMPLICA[c]; mid = missao(E, r['t'][0], None, c); pronta(E, mid, sei=(), **faz); s = leva_a(E, mid, r['qd']); ok[f'{c} evitada'] = (E['mundo']['missoes'][mid].get('cp') or {}).get('l') != '?'
    for k, r in T.CENA.items():
        for l in r['op']:
            E = mundo(); provido(E); p0 = mercado.prata_do_mundo(E); L = q(X.cena, E, k)
            if k == 'reliquia': ok[f'{k}.{l}'] = bool(L) and bool(l == 'c' or sai(X.comando, E, ['passo', k, l])); continue
            ok[f'{k}.{l} vem'] = len(L) >= 4
            try: x = q(X.comando, E, ['passo', k, l]); ok[f'{k}.{l}'] = mercado.prata_do_mundo(E) == p0 and not valida(E) and '{' not in x and not X._oc(E).get('tramas/cena')
            except SystemExit as y: ok[f'{k}.{l}'] = False; NOTA.append((k, l, str(y)))
    if '-v' in sys.argv: [print('   ', x) for x in NOTA[:25]]
    conta('T5', ok, 'as complicações e as cenas, letra a letra')


def t6():
    ok = {}; SAIDAS = dict(lingua='ab', descoberto='ab', procura='abc', culpa='abc', fiador='abc', despejo='ab')
    for k in T.CONTAS:
        for l in SAIDAS.get(k, '-'):
            for s in range(1 if l != '-' and k != 'lingua' else 4):
                E = mundo(); provido(E); de, q_ = gentes(E)[:2]; E['relogio']['semente'] += s; ap(E, X._poe('tramas/conta/1', dict(k=k, dia=E['relogio']['dia'] + 2, mid=None, de=de, q=q_, ch=1, onde=lugar(E)))); p0 = mercado.prata_do_mundo(E); n0 = len(E['turno'].get('notas') or []); cx = None; nome = f'{k}.{l}'
                for _ in range(6):
                    dia(E); cx = next((x for x, r in caixa.abertos(E) if any('tramas/resp/' in str(f) for z in r['efeitos'].values() for f in z)), None)
                    if cx: break
                nota = (E['turno'].get('notas') or [])[n0:]
                if cx:
                    if l not in E['mundo']['caixa'][cx]['opcoes']: ok[nome] = False; continue
                    q(caixa.responde, E, cx, l); dia(E)
                else: ok.setdefault(f'{k} chega', False); ok[f'{k} chega'] |= bool(nota) or l != '-'
                v = valida(E); feita = not X._contas(E) and not [c for c, x in X._oc(E).items() if c.startswith('tramas/resp/') and isinstance(x, dict)]
                bom = feita and mercado.prata_do_mundo(E) == p0 and not v and '{' not in ' '.join(E['turno'].get('notas') or []); ok[nome] = ok.get(nome, True) and bom and (l == '-' or bool(cx) or k == 'lingua')
                if not bom: NOTA.append((nome, feita, mercado.prata_do_mundo(E) - p0, v[:2], cx))
    # o ritmo: seis contas vencidas no mesmo dia
    E = mundo(); provido(E); L = gentes(E); d0 = E['relogio']['dia']; ap(E, *[X._poe(f'tramas/conta/{i}', dict(k=k, dia=d0, mid=None, de=L[i], q=L[i + 1], ch=1, onde=lugar(E))) for i, k in enumerate(('procura', 'vinga', 'culpa', 'gratidao', 'fiador', 'volta'))]); ds = []; cs = []
    for _ in range(70):
        a, b = len(X._contas(E)), {x for x, _ in caixa.abertos(E)}; dia(E)
        if len(X._contas(E)) < a: ds.append(E['relogio']['dia'])
        cs += [E['relogio']['dia']] * len({x for x, r in caixa.abertos(E) if 'tramas/' in str(r['efeitos'])} - b)
    ok['uma conta por semana'] = len(ds) == 6 and all(b - a >= 7 for a, b in zip(ds, ds[1:])); ok['um pedido por semana'] = all(b - a >= 7 for a, b in zip(cs, cs[1:]))
    E = mundo(); [ap(E, *f) for i in range(9) if (f := X.conta_ef(E, 'gratidao', 9, 1))]; ok['até seis esperando'] = len(X._contas(E)) == T.CONTAS_MAX
    E = mundo(); z = gentes(E)[4]; provido(E); ap(E, X._poe(f'tramas/boca/{z}', dict(ate=E['relogio']['dia'] + 28, mid='m', veio=None))); c0 = E['gente'][EU]['carga']['comida']; dia(E, 5); ok['a boca a mais come'] = E['gente'][EU]['carga']['comida'] == c0 - 5; dia(E, 26); ok['e um dia já não'] = not [c for c, x in X._oc(E).items() if c.startswith('tramas/boca/') and x]
    if '-v' in sys.argv: [print('   ', x) for x in NOTA[:25]]
    conta('T6', ok, 'as contas que voltam')


def t7():
    """o caminho de verdade: pergunta, rua, chega. Mil missões com motivo, com a Percepção e a Empatia que um personagem novo tem"""
    n = sabe = so = 0; vaza = []; buraco = []; E0 = mundo(); at = dict(E0['gente'][EU]['atributos']); r = random.Random(3); ps = X._passa; X._passa = lambda E, pid, n, texto: ap(E, ['relogio', int(n)]) if n > 0 else None      # o bloco passa sem o mundo inteiro andar
    for i in range(240):
        if i % 12 == 0: E = mundo(); E['relogio']['semente'] += i; LS = gentes(E)
        k = r.choice(list(T.MOTIVOS)); t = r.choice(T.MOTIVOS[k]['t']); de = r.choice(LS)
        reg_q = T.MOTIVOS[k]['q']
        if reg_q == 'alvo' and t == 'caça': continue
        mid = missao(E, t, k, de=de, v=i % 2 if T.MOTIVOS[k].get('ou') else 0); cara(E, mid); m = lambda: E['mundo']['missoes'][mid]; r1 = T.MOTIVOS[k]; seg = [X._fmt(E, m(), x) for x in (r1['v'], r1.get('ou') or r1['v'])]; telas = [q(X.comando, E, ['ver', mid])]; n += 1
        for c in (['pergunta', mid], ['rua', mid]):
            if m()['estado'] != 'aberta': continue
            try: x = q(X.comando, E, c)
            except SystemExit: x = ''
            if not X.sabe(m()): telas.append(x)
        ap(E, *[['mundo', 'missoes', mid, a, 'poe', b] for a, b in dict(estado='tomada', quem=EU, ev0=0).items()])
        so += (not r1.get('f')) + 0 >= 2                      # quem só faz tem uma pista, a da mão: nunca duas
        if not X.sabe(m()): telas.append(q(X.comando, E, ['ver', mid]) + ' '.join(X.mesa(E) + X.voce(E)))
        x = trata(q(X._chegou, E, EU, X._la(E, m()))); x += trata(q(X._da_pista, E, EU, mid, 'mao')) if 'mao' not in X.sei(m()) and (not r1.get('f')) else ''; sabe += X.sabe(m()); vaza += [k for t_ in telas for y in seg if y in t_]; buraco += [k for t_ in telas + [x, q(X.comando, E, ['ver', mid])] if '{' in t_ or 'None' in t_]; ap(E, ['mundo', 'missoes', mid, 'poe', None])
    X._passa = ps; ok = {'quem procura sabe': .6 <= sabe / n <= .8, 'quem só faz não': so / n < .2, 'nada vaza antes': not vaza, f'nenhum buraco na frase {set(buraco) or str()}': not buraco}; conta('T7', ok, f'saber: {sabe / n:.0%} de {n} com pergunta, rua e olho; {so / n:.0%} só fazendo')


def t8():
    ok = {}; iguais = 0; pares = 0; E0 = mundo(); L0 = [k for k in sorted(alma.gente_viva(E0)) if not alma.crianca(E0['gente'][k]) and E0['gente'][k].get('papel')]; troca = 0
    NS = 200 if '-v' in sys.argv else 60                       # as 200 do desenho, com -v
    for s in range(NS):
        E = E0; E['relogio']['semente'] = 5000 + s; r = random.Random(s); ms = {}; h = E['relogio']['dia']
        for q_ in r.sample(L0, 4):
            with lidas(): m0 = classe._pedido(E, q_, EU)
            m = X.pedido_proprio(E, q_, EU, dict(m0), ms); troca += m['tipo'] != m0['tipo']; m.update(dia=h, ate=h + m['prazo'], abates0=0); ms[q_] = m
        E['gente'][EU]['marca']['missoes'] = ms; fr = [classe._missao_frase(E, k, m).split('pede: ', 1)[1].split(' (até')[0] for k, m in ms.items()]; pares += 6; iguais += len(fr) - len(set(fr)) + (len({(m['tipo'], m.get('v'), m.get('fr')) for m in ms.values()}) < 4)
    ok[f'{NS} sementes, {iguais} iguais'] = iguais == 0
    def pedido(E, tipo, v, **m): k = gentes(E)[1]; h = E['relogio']['dia']; ap(E, ['pessoa', EU, 'marca.missoes', 'poe', {k: dict(tipo=tipo, v=v, dia=h, ate=h + 10, prazo=10, dureza='leve', paga=5, n=2, alvo=lugar(E), abates0=0, **m)}]); return k
    vira = lambda E: q(classe.virada, E)
    E = mundo(); k = pedido(E, 'segredo', 'caixa'); o0 = gente.opiniao(E, k, EU)[0]
    for _ in range(11): ap(E, ['relogio', 6]); vira(E)
    m = E['gente'][EU]['marca']['missoes'].get(k) or {}; ok['guardado é feito'] = m.get('feito') and gente.opiniao(E, k, EU)[0] == o0; ap(E, ['pessoa', EU, 'lugar', 'poe', E['gente'][k]['lugar']]) if lugar(E) != E['gente'][k]['lugar'] else None
    p0 = mercado.prata_do_mundo(E); q(classe.missao_cumpre, E, EU, k); ok['guardou: +2 a mais'] = gente.opiniao(E, k, EU)[0] - o0 >= min(4, 10 - o0) and mercado.prata_do_mundo(E) == p0 and not valida(E); ok['a versão descansa'] = ('segredo', 'caixa') in X._fechados(E)
    E = mundo(); k = pedido(E, 'segredo', 'caixa'); o0 = gente.opiniao(E, k, EU)[0]
    for _ in range(26): ap(E, ['relogio', 6]); vira(E)
    ok['sem volta em 14 dias, a falta'] = not E['gente'][EU]['marca']['missoes'] and gente.opiniao(E, k, EU)[0] < o0
    for (tp, v), r in T.PEDIDOS.items():
        for l in 'abc':
            E = mundo(); provido(E); k = pedido(E, tp, v, **(dict(feito=True) if tp in ('visita', 'entrega', 'caca') else {})); ap(E, *[['mundo', 'oculto', 'tramas/ritmo', 'poe', {}]]); p0 = mercado.prata_do_mundo(E); ap(E, ['relogio', 6 * 6]); q(X._tenta, E); x = next((x for x, y in caixa.abertos(E) if 'guarde o que prometeu' in y['pede']), None)
            if not x: ok[f'{tp}/{v} tenta'] = False; continue
            if l not in E['mundo']['caixa'][x]['opcoes']: ok[f'{tp}/{v} sem usar'] = (tp, v) not in T.USA or 'prata' in T.USA[(tp, v)]; continue
            o0 = gente.opiniao(E, k, EU)[0]; q(caixa.responde, E, x, l); ap(E, ['relogio', 6]); q(X._letras, E); m = E['gente'][EU]['marca']['missoes'][k]; bom = mercado.prata_do_mundo(E) == p0 and not valida(E) and bool(m.get('quebrou')) == (l != 'a') and gente.opiniao(E, k, EU)[0] == o0
            if l != 'a': q(classe.missao_cumpre, E, EU, k) if tp in ('segredo', 'recado', 'vinganca') else q(classe.missao_cumpre, E, EU, k); bom &= f'tramas/solto/{k}' in X._oc(E)
            ok[f'{tp}/{v}.{l}'] = bom
    E = mundo(); k = gentes(E)[1]; ap(E, X._poe(f'tramas/solto/{k}', dict(k='usou', dia=E['relogio']['dia'], t='segredo'))); o0 = gente.opiniao(E, k, EU)[0]; ap(E, ['relogio', 6 * 14]); q(X._solto, E); ok['usou: em 14 dias, sabe'] = gente.opiniao(E, k, EU)[0] < o0 and not X._oc(E).get(f'tramas/solto/{k}')
    E = mundo(); ap(E, X._poe(f'tramas/solto/{k}', dict(k='contou', dia=E['relogio']['dia'], t='segredo'))); q(X.comando, E, ['passo', k, 'a']); ok['dizer antes dói menos'] = o0 - gente.opiniao(E, k, EU)[0] <= 3 and bool(sai(X.comando, E, ['passo', k, 'a']))
    E = mundo(); h = E['relogio']['dia'] + 5; a = q(caixa.nova, E, k, 'um favor', h, dict(a='sim', b='não'), dict(a=[], b=[]), 'b'); ok['a caixa não repete'] = bool(a) and q(caixa.nova, E, k, 'um favor', h, dict(a='sim', b='não'), dict(a=[], b=[]), 'b') is None and bool(q(caixa.nova, E, k, 'outro favor', h, dict(a='sim', b='não'), dict(a=[], b=[]), 'b'))
    if '-v' in sys.argv: print('    trocas de tipo:', troca, 'de 800')
    conta('T8', ok, 'o pedido de confiança')


def t9():
    ok = {}; F = collections.Counter(); vivos = 0; p = 0; import rivais
    E = mundo(); R_ = rivais.rivais(E); f0 = X.fecha
    def conta_fim(E, mid, pid, f, d, **k): F[f] += 1; return f0(E, mid, pid, f, d, **k)
    X.fecha = conta_fim
    try:
        for i, k in enumerate(list(T.MOTIVOS) * 4):
            if i % 20 == 0: E = mundo()
            r = T.MOTIVOS[k]; t = next((t for t in ('matar', 'investigar', 'limpar', 'caça') if t in r['t']), None); z = R_[(i * 7) % len(R_)]
            if not t or not alma.de(E, z): continue
            if i % 3 == 0: ap(E, ['pessoa', z, 'marca.alma', 'poe', dict(alma.de(E, z), nunca=('matar', 'crianca', 'mal_feito', 'casa', 'palavra', 'de_pobre')[(i // 3) % 6])])
            mid = missao(E, t, k); m = E['mundo']['missoes'][mid]; ap(E, ['mundo', 'missoes', mid, 'estado', 'poe', 'tomada'], ['mundo', 'missoes', mid, 'quem', 'poe', z]); p0 = mercado.prata_do_mundo(E); a = m['trama']['q']; n0 = sum(F.values())
            if t == 'matar' and q(X.rival_antes, E, mid, z, [z]): vivos += E['gente'][a]['estado'] == 'vivo' if a in E['gente'] else 1
            else:
                q(missoes.cumpre, E, mid, z, tipo_ev='rival', grupo=[z]); F['feito'] += sum(F.values()) == n0
            est = E['mundo']['missoes'][mid]['estado']; p += est in ('cumprida', 'falhou') and mercado.prata_do_mundo(E) == p0; ok.setdefault('fecham', True); ok['fecham'] &= est in ('cumprida', 'falhou') and mercado.prata_do_mundo(E) == p0 and not valida(E)
    finally: X.fecha = f0
    ok[f'{len(F)} jeitos'] = len(F) >= 5; ok['quem poupa deixa vivo'] = vivos > 0
    mudou = 0
    for k, r in T.MOTIVOS.items():
        E = mundo(); t = r['t'][0]; mid = missao(E, t, k, prazo=1); ap(E, ['lugar', lugar(E), 'pop', 'soma', 30]) if (E['lugares'][lugar(E)].get('pop') or 0) < 30 else None; p0 = mercado.prata_do_mundo(E); n0 = len(E['mundo'].get('noticias') or []); a = foto(E); ap(E, ['relogio', 12]); q(missoes.virada, E); L = E['mundo'].get('noticias') or []; L = list(L.values()) if isinstance(L, dict) else L
        ok[f'vence {k}'] = E['mundo']['missoes'][mid]['estado'] == 'venceu' and len(L) > n0 and mercado.prata_do_mundo(E) == p0 and not valida(E) and '{' not in L[-1]['texto']
    # o papel reescrito, e a noite certa
    E = mundo(); mid = missao(E, 'leva', 'dote_falso', prazo=20); ap(E, ['mundo', 'oculto', 'entrada/tramas', 'poe', E['relogio']['dia'] - 40]); ap(E, ['relogio', 6 * 11]); q(X._reescreve, E); m = E['mundo']['missoes'][mid]; ok['reescrito'] = bool(m.get('rx')) or 'fila' in str(X._oc(E).keys()); x = q(X.comando, E, ['ver', mid]); ok['a frase riscada'] = not m.get('rx') or 'rua' in X.sei(E['mundo']['missoes'][mid]) and 'riscada' in x
    E = mundo(); k = gentes(E)[2]; provido(E); mid = q(X.favor, E, k); ok['o favor tem motivo'] = bool(mid) and bool(E['mundo']['missoes'][mid]['trama']['m']) and E['mundo']['missoes'][mid]['prazo'] == E['relogio']['dia'] + 28 or not any(X._batem(E, k, y) for y, r in T.MOTIVOS.items() if 'colhe' in r['t'])
    conta('T9', ok, f"o mundo usa: o rival fechou de {len(F)} jeitos ({', '.join(f'{a} {b}' for a, b in F.most_common())}), {vivos} alvos poupados")


def t10():
    ok = {}; E = mundo(False); a = foto(E); ok['sem o marco: nada'] = X.trama(E, dict(de=gentes(E)[0], onde=lugar(E), tipo='caça', alvo='x', desde=1, prazo=9)) == [] and X.mesa(E) == X.voce(E) == X.so_mestre(E) == X.retomar(E) == [] and q(X.virada, E) is None and foto(E) == a and 'etapa' in (sai(X.comando, E, ['ver']) or '')
    E = mundo(); provido(E); V = [y[k] for y in list(X._sm()['TEXTO_PROPRIO'].values()) for k in ('v', 'ou') if y.get(k)] + [X._sm()['LETRA']['sinal']]; ids = []
    for k, t in (('dote_falso', 'leva'), ('fera_de_casa', 'caça'), ('a_sobra', 'colhe')): mid = missao(E, t, k); pronta(E, mid, sei=(), la=None); ids.append(mid)
    ts = [q(X.comando, E, ['ver', m]) for m in ids] + [q(X.comando, E, ['ver'])] + X.mesa(E) + X.voce(E) + X.retomar(E); ok['nada do Mestre na tela'] = not [v for v in V for t in ts if v[:40] in t]; ok['a MESA cabe'] = len('\n'.join(X.mesa(E)).encode()) <= T.MESA_BYTES and bool(X.mesa(E))
    n = len(E['_novos']); t = time.time()
    for _ in range(28): ap(E, ['relogio', 6]); q(X.virada, E)
    dt = (time.time() - t) / 28; by = sum(len(json.dumps(e, ensure_ascii=False, default=str)) for e in E['_novos'][n:]) / 28; ok[f'{dt * 1000:.0f} ms por dia'] = dt <= .06; ok[f'{by:.0f} bytes por dia'] = by <= 2500
    L = X.efeitos_entrada(mundo()); ef = [f for _, e, _, _ in L for f in e]; ok['a entrada não toca na prata nem na ficha'] = not [f for f in ef if 'moedas' in f or 'prata' in f or (f[0] == 'pessoa' and f[1] == EU)]
    ok['os dois pedidos'] = X.versao('constanca', dict(tipo='segredo', dia=349)) == 'caixa' and X.versao('eulalia', dict(tipo='segredo', dia=349)) == 'carta' and X.versao('baltasar', dict(tipo='segredo', dia=349)) is None
    conta('T10', ok, 'o silêncio e o peso')


def t11():
    """nível 30 contra nível 30, a mesma mão: o que a missão muda na luta mora no alvo, e só nele"""
    import luta; from pessoas import padrao
    E = mundo(); mid = missao(E, 'matar', 'quem_foi_antes', 'ja_ferido'); pronta(E, mid); er = X._la(E, E['mundo']['missoes'][mid]); dono = X._dono_da_frente(E, E['mundo']['missoes'][mid]); ond = X._aqui; X._aqui = lambda *a: er; r = {}; nova = luta.nova
    def monta(*a, **k): S = nova(*a, **k); X._alvo_na_luta(E, S, {}); return S
    luta.nova = monta
    try:
        for nome, fl in (('nada', {}), ('ferido', dict(metade=1)), ('junto', dict(junto=1)), ('mãe', dict(mae=1))):
            ap(E, ['mundo', 'missoes', mid, 'fl', 'poe', fl or None]); r[nome] = luta.duelos(lambda: [dict(padrao('A', 30), id=EU)], lambda: [dict(padrao('B', 30), id=dono)], n=300 if '-v' in sys.argv else 200, var=True)[0]
    finally: luta.nova = nova; X._aqui = ond
    ok = {'sem complicação, 0 ponto': abs(r['nada'] - 50) <= 8, 'o alvo ferido ajuda': r['ferido'] >= r['nada'] + 8, 'o que apanhou de outro, menos': r['nada'] - 3 <= r['junto'] <= r['ferido'] + 3, 'a mãe custa': r['mãe'] <= r['nada'] + 2}; conta('T11', ok, f'a força (vitórias em 100, iguais de nível 30): {r}')


def t12():
    import ast
    ok = {}; cena = lambda E: (X._oc(E).get('tramas/cena') or {}).get('k'); chega = lambda E: G.junta('viagem.chega', E, EU)
    def ate(E, faz, n=400):
        for i in range(n):
            E['relogio']['dia'] += 1; faz(E)
            if cena(E): return cena(E), i + 1
        return None, n
    E = mundo(); provido(E); vil = lugar(E); E['gente'][EU].setdefault('carga', {})['osso-de-alba'] = 1      # a matéria é da área das essências: até ela chegar, o gatilho espera calado
    E['lugares'][vil]['santuario'] = 0; chega(E); a = cena(E); E['lugares'][vil]['santuario'] = 2; q(chega, E); ok['a relíquia: só onde há santuário'] = a != 'reliquia' and cena(E) == 'reliquia'
    X._oc(E)['tramas/cena']['dia'] -= T.CENA_DIAS['resto']; q(X._cena_passa, E); ok['sem resposta, passa'] = cena(E) is None
    E = mundo(); k, n = ate(E, lambda E: q(chega, E)); ok[f'o terceiro roubo ({k}, {n} chegadas)'] = k == 'tres_roubos'
    if k == 'tres_roubos': s = X._oc(E)['tramas/cena']['suj']; m0 = len(E['gente'][s].get('memoria') or []); E['relogio']['dia'] += T.CENA_DIAS['tres_roubos']; q(X._cena_passa, E); ok['sem resposta, vale o silêncio'] = cena(E) is None and not valida(E) and len(X._contas(E)) == 1
    E = mundo(); k, n = ate(E, X._sonho, 900); import fila; ok[f'o nome no sonho ({n} dias)'] = k == 'nome_novo' and fila.lua(E) == 'cheia'
    import reinos
    E = mundo(); mar = next((l for l in sorted(regiao.povoados(E)) if reinos.reino_de(E, l) == 'r_mares'), None) or vil; f0 = reinos.reino_de; reinos.reino_de = lambda E, l: 'r_mares' if l == mar else f0(E, l); E['gente'][EU]['lugar'] = mar
    try: k, n = ate(E, lambda E: q(X._naufrago, E, EU))
    finally: reinos.reino_de = f0
    ok['o náufrago'] = k == 'naufrago'
    TOCA = ('junta', 'primeiro', 'avisa', 'passa', 'soma', 'cada', 'algum', 'ha'); C = collections.Counter(); pontos = set(); fontes = {f: open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in sorted(os.listdir(RAIZ)) if f.endswith('.py') and not f.startswith('provas_')}
    def le(f):
        """os nomes que o arquivo f usa, e os pontos que ele toca (a árvore dele, e não o texto: comentário não conta)"""
        pilha = [ast.parse(fontes.pop(f))]
        while pilha:                                       # o mesmo que ast.walk, na metade do tempo
            n = pilha.pop()
            for v in n.__dict__.values():
                if v.__class__ is list: pilha += [x for x in v if isinstance(x, ast.AST)]
                elif isinstance(v, ast.AST): pilha.append(v)
            if isinstance(n, ast.Name): C[n.id] += 1
            elif isinstance(n, ast.Attribute): C[n.attr] += 1
            elif isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.isidentifier(): C[n.value] += 1
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in TOCA and n.args and isinstance(n.args[0], ast.Constant): pontos.add(n.args[0].value)
    defs = []; penas = set()
    for f in ('tramas', 'casos', 'quedas'):
        for n in ast.parse(fontes[f + '.py']).body:
            if not isinstance(n, ast.FunctionDef): continue
            penas |= {(f, d.args[0].value) for d in n.decorator_list if isinstance(d, ast.Call) and getattr(d.func, 'attr', '') == 'em'}
            if not n.decorator_list and not n.name.startswith('__'): defs.append((f, n.name))
    [le(f + '.py') for f in ('tramas', 'casos', 'quedas')]
    def linha(p):
        """o ponto p tocado numa linha que se lê sozinha: poupa a árvore do arquivo inteiro. O que não se acha assim vai pela árvore"""
        for t in fontes.values():
            for x in t.splitlines() if repr(p) in t else ():
                if repr(p) not in x: continue
                try: a = ast.parse(re.sub(r'^el(?=if )', '', x.strip()) + (' pass' if x.rstrip().endswith(':') else ''))
                except SyntaxError: continue
                if any(isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in TOCA and n.args and isinstance(n.args[0], ast.Constant) and n.args[0].value == p for n in ast.walk(a)): return True
    pontos |= {p for _, p in penas if p not in pontos and linha(p)}
    for falta, tem, pal in [(n, C, rf'\b{n}\b') for _, n in defs] + [(p, pontos, re.escape(repr(p))) for _, p in sorted(penas)]:      # só se lê a árvore de quem fala do que ainda falta
        for f in sorted((f for f in fontes if re.search(pal, fontes[f])), key=lambda f: len(fontes[f])) if falta not in tem else ():
            le(f)
            if falta in tem: break
    solta = [f'{f}.{n}' for f, n in defs if not C[n]]
    import subprocess, tempfile                              # e o comando da linha: cada ponto pendurado uma vez, e pelo módulo importado
    with tempfile.TemporaryDirectory() as td:
        y = subprocess.run([sys.executable, '-c', "import runpy, sys, atexit; sys.path.insert(0, '.'); sys.argv = ['tramas.py', 'nada']\ndef fim():\n    import ganchos as G; L = [(p, f.__module__, f.__qualname__) for p, x in G._REG.items() for *_, f in x]; print('PONTOS', len(L), len(L) - len(set(L)), sum(m == '__main__' for _, m, _ in L), sum(m == 'tramas' for _, m, _ in L))\natexit.register(fim); runpy.run_path('tramas.py', run_name='__main__')"], cwd=RAIZ, env={**os.environ, 'MOTOR10_MUNDO': td, 'PYTHONDONTWRITEBYTECODE': '1'}, capture_output=True, text=True); y = [int(z) for z in (re.findall(r'PONTOS (.*)', y.stdout) or ['0 1 1 0'])[0].split()]; ok[f'o comando pendura cada ponto uma vez {y}'] = y[1:3] == [0, 0] and y[3] >= 10
    mudos = sorted((f, p) for f, p in penas if p not in pontos); ok[f'função sem quem chame {solta}'] = not solta; ok[f'ponto que ninguém toca {mudos}'] = not mudos
    conta('T12', ok, f'nada pendurado: as 4 cenas abrem no jogo, {len(penas)} pontos')


def _dia_do_mundo(E, eu):
    """um dia: sem personagem, `regiao.anda`; com ele, a virada inteira (`ato._mundo_vira`), e o corpo dele volta ao são, para que os dois anos passem"""
    if not eu: return q(regiao.anda, E, 1)
    import ato
    estado.aplica(E, 'tempo', [['relogio', 6]], texto='x'); q(ato._mundo_vira, E); p = E['gente'][eu]; p['corpo'] = {k: 0 for k in p['corpo']}; p.update(feridas=[], estado='vivo', pv=estado.pv_max(p))


def ano(dias=728, sementes=(2, 3, 4, 5, 7, 11), modos=(False, True)):
    """à parte (de 2 a 7 minutos por mundo): o mundo inteiro virando, dia a dia, com e sem personagem. A mesma medida da T2, no mundo de verdade: a parte de 25% a 40% em CADA um, nenhum motivo acima de 12% em nenhum, e os vinte no conjunto"""
    ok = {}; X.G.carrega(); TOT = collections.Counter(); n = c = 0
    for s, com in [(s, com) for s in sementes for com in modos]:
        _R.seed(s); E = q(gera.mundo, s)[0]
        if com: q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E)
        q(etapa_variedade.entra, E, frentes=('reinos', 'alma', 'tramas')); estado.da_etapa_registra(E); eu = estado.eu(E) if com else None; vistas = {}; F = collections.Counter(); f0 = X.fecha; mt = []; t0 = time.time()
        def conta_fim(E, mid, pid, f, d, **k): F[f] += 1; return f0(E, mid, pid, f, d, **k)
        X.fecha = conta_fim
        try:
            for d in range(dias):
                _dia_do_mundo(E, eu)
                for k, m in missoes.todas(E).items(): vistas[k] = dict(vistas.get(k) or m, estado=m['estado'])
                E['_novos'] = []
        finally: X.fecha = f0
        g = [m for m in vistas.values() if m['de'] in E['gente']]; h = [m for m in g if (m.get('trama') or {}).get('m')]; C = collections.Counter(m['trama']['m'] for m in h); TOT += C; n += len(g); c += len(h); a, b = C.most_common(1)[0]
        s = f"{s}{', com ele' if com else ''}"; ok[f'mundo {s}: a parte'] = .25 <= len(h) / len(g) <= .40; ok[f'mundo {s}: o mais comum'] = b / len(h) <= .12; ok[f'mundo {s}: o save'] = not estado.valida(E)
        print(f"  mundo {s}: {len(g)} missões de gente, {len(h) / len(g):.0%} com motivo, {len(C)} motivos; o mais comum {a}, {b / len(h):.1%}; não saíram {sorted(set(T.MOTIVOS) - set(C))}; {dict(collections.Counter(m['estado'] for m in g))}; o rival fechou de outro jeito {dict(F)}; {time.time() - t0:.0f} s", flush=True)
    a, b = TOT.most_common(1)[0]; ok['o motivo mais comum'] = b / c <= .12; ok['os vinte saem'] = len(TOT) == 20 or len(sementes) < 6; conta('ANO', ok, f"{len(sementes) * len(modos)} mundos de {dias} dias, {n} missões: {c / n:.0%} com motivo, {len(TOT)} motivos, o mais comum {a}, {b / c:.1%}")


MASC = re.compile(r"\b(ele|dele|nele|sozinho|vermelho)\b|\b(foi|fui|era|ser|sou|está|estava|fica|ficou|sai|saiu|vai|veio|volta|voltou|voltava|chegou|anda|andava)( \w+)? \w+(ado|ido|oso|eto)\b")
def t13():
    """quem pede é mulher, e quem está no meio também: nenhuma frase de motivo, de complicação, de cláusula ou de conta fala delas no masculino"""
    ok = {}; E0 = mundo(); D = [k for k in gentes(E0) if gente._dela(E0['gente'][k])]
    for k in [k for k in sorted(alma.gente_viva(E0)) if gente._dela(E0['gente'][k]) and not alma.crianca(E0['gente'][k]) and E0['gente'][k].get('papel') not in (None, *T.SENHORES) and k not in D][:max(0, 3 - len(D))]: ap(E0, ['pessoa', k, 'lugar', 'poe', lugar(E0)]); D.append(k)
    a, b, g = D[:3]; nomes = [E0['gente'][x]['nome'] for x in (a, b)]; F = foto(E0)
    def frases(E, m, *L): return [z for x in L if x for y in re.split(r'[.;:?]', X._fmt(E, m, x)) for z in [y] if any(n in z for n in nomes) and MASC.search(z)]
    for k, r in T.MOTIVOS.items():
        E = json.loads(F); E['_novos'] = []; estado.da_etapa_registra(E); mid = missao(E, r['t'][0], k, de=a); ap(E, ['mundo', 'missoes', mid, 'trama', 'poe', dict(E['mundo']['missoes'][mid]['trama'], q=b)], ['mundo', 'missoes', mid, 'com' if E['mundo']['missoes'][mid].get('leva') else 'de', 'poe', a]); m = E['mundo']['missoes'][mid]; cara(E, mid)
        L = frases(E, m, *[r.get(x) for x in ('diz', 'rua', 'mao', 'v', 'ou', 'vence', 'quer')], *[y.get('n') for y in r['x'].values()]); t = q(X.comando, E, ['clausula', mid, r['rec']]) if not X._sem_clausula(E, m, r['rec']) else ''; q(X.comando, E, ['pergunta', mid]) if 'voz' not in X.sei(E['mundo']['missoes'][mid]) else None
        L += [y for y in re.split(r'[.\n]', t + '\n' + q(X.comando, E, ['ver', mid])) if any(n in y for n in nomes) and MASC.search(y)]; ok[f'{k} {L[:2]}' if L else k] = not L
    m = dict(m, seg=g); nomes.append(E['gente'][g]['nome'])
    for k, r in T.COMPLICA.items(): L = frases(E, m, r['sinal'], *[x[0] for x in r['op'].values()]); ok[f'complicação {k} {L[:1]}' if L else 'c ' + k] = not L
    velho = [f'{nomes[0]} não sabe: foi enganado por quem vendeu', f'{nomes[0]} vai buscar sozinho', f'{nomes[0]} fica vermelho, e diz que não', f'{nomes[0]} sabe, e não disse para não ser perguntado como sabe', f'até metade da bolsa dele, que era de {nomes[1]}']; ok['a régua vê os de antes'] = all(MASC.search(x) for x in velho)
    conta('T13', ok, 'mulher que pede, e mulher no meio')
def t14():
    """o que as telas prometem: a cláusula só onde ela diz alguma coisa, vivo ou viva, o preço com tudo o que o mexe, a recusa com um ponto só"""
    ok = {}; E = mundo(); provido(E)
    for t in ('caça', 'matar', 'escolta', 'investigar', 'limpar', 'leva', 'colhe'):
        for k in T.CLAUSULAS:
            mid = missao(E, t, None, frente=None); cara(E, mid); m = E['mundo']['missoes'][mid]; f = foto(E); s = sai(X.comando, E, ['clausula', mid, k]); cabe = not (k == 'vivo' and t not in ('caça', 'matar', 'escolta') or k == 'abrir' and t in ('caça', 'matar', 'escolta')); r = E['mundo']['missoes'][mid].get('cl') == k
            ok[f'cláusula {k} em {t}'] = r == cabe and (cabe or bool(s) and s.endswith('Nada mudou.') and foto(E) == f)
    ok['todo motivo tem uma cláusula que o acorda'] = not [k for k, r in T.MOTIVOS.items() if all(X._sem_clausula(E, dict(tipo='entrega' if t in ('leva', 'colhe') else t, leva=t == 'leva', frente=None), r['rec']) for t in r['t']) and r['q'] != 'alvo']
    import missoes
    for ela in (True, False):
        g = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and not p.get('jogador') and gente._dela(p) == ela); t = missoes.texto(E, dict(tipo='escolta', quem_vai=g, alvo=lugar(E), n=1)); ok[f'escolta de {"mulher" if ela else "homem"}'] = t.endswith(', viva' if ela else ', vivo')
    lid = lugar(E); b = next(b for b in sorted(E['lugares'][lid]['estoque']) if mercado.C.base(b) and mercado.fator(E, lid, b) < 1.5); a = mercado.vezes_hoje(E, lid, b); ap(E, ['mundo', 'oculto', f'tramas/caro/{lid}', 'poe', dict(x=1.5, ate=E['relogio']['dia'] + 9)]); c = mercado.vezes_hoje(E, lid, b); base = mercado.C.base(b); v = lambda x: f'(× {mercado._n(x)})'
    ok['o preço que a tela diz'] = c > a and all(v(c) in y and mercado._n(base * c) in y for y in (mercado._linha_bem(E, EU, lid, b), trata(mercado.diz_preco(E, EU, b))))
    ap(E, ['pessoa', EU, 'marca.detido', 'poe', dict(onde=lid, d=E['relogio']['dia'], ate=E['relogio']['dia'] + 7, grau=2, por='x')]); L = [sai(X.comando, E, a) or '' for a in (['olha'], ['oficina'], ['servico', 'n1'], ['ver'], ['diz', 'x', 'a'])]; L = [x for x in L if 'Nada mudou' in x]; ok[f'um ponto só, uma vez só {len(L)}'] = len(L) >= 3 and all(x.endswith('Nada mudou.') and x.count('Nada mudou') == 1 for x in L)
    conta('T14', ok, 'o que a tela promete')

def t15():
    """a letra cumpre o que diz: o que custa está escrito, a chance dita é a do dado, a prata oferecida é a que entra, e a estrada espera a escolha"""
    ok = {}; UN = dict(blocos=lambda n: rf'\b{n} blocos?\b', prata=lambda n: rf'\b{n} de prata\b', comida=lambda n: rf'\b{n} de comida\b', cansaco=lambda n: rf'cansaço \+{n}\b')
    def na_mesa(c, i=0, s=None, **mais):
        E = mundo(); provido(E); r = T.COMPLICA[c]; t = r['t'][i % len(r['t'])]; k = 'ultimo_gosto' if c == 'porta_de_luto' else None if r.get('so') else next(k for k, y in T.MOTIVOS.items() if t in y['t'] and y['q'] != 'alvo'); mid = missao(E, t, k, c); m = E['mundo']['missoes'][mid]; o = next(x for x in gentes(E) if x not in (X.quem(m), m['trama']['q']))
        if s is not None: ap(E, ['pessoa', o, 'moedas', 'soma', -E['gente'][o]['moedas']], ['estoque', lugar(E), 'prata', 'soma', E['gente'][o]['moedas']]); rico(E, o, s) if s else None
        pronta(E, mid, sei=(), cp=dict(l='?', d=E['relogio']['dia'], **mais), seg=o); cara(E, mid); return E, mid, o
    letra = lambda E, mid, l: next(y for y in q(X.comando, E, ['ver', mid]).split('\n') if y.strip().startswith(l + ') '))
    def custos(d): return [UN[a](d[a]) for a in UN if isinstance(d.get(a), int) and d[a] > 0] + ([rf"\b{d['mat'][1]} de "] if d.get('mat') else [])
    n = 0
    for c, r in T.COMPLICA.items():                            # todo custo da letra, o certo e o do dado, está na linha dela
        E, mid, _ = na_mesa(c, s=30)
        for l, (t, d) in r['op'].items():
            y = letra(E, mid, l); L = custos(d) + [z for x in (d['sorte'][1:3] if 'sorte' in d else d['teste'][1:3] if 'teste' in d else ()) for z in custos(x)]; n += len(L); falta = [z for z in L if not re.search(z, y)]; ok[f'{c}.{l} diz o que custa {falta or ""}'] = not falta
            if 'teste' in d:                                   # e o dado: a chance antes, a mesma que ele rola, e o que saiu depois
                viu = set(); certo = 'Passou: ' in y and 'Falhou: ' in y and bool(re.search(r'\d+% de passar', y)); m = E['mundo']['missoes'][mid]; ouv = X._ouve(m)
                for s in range(30):
                    F, md, _ = na_mesa(c, s=30); F['relogio']['semente'] += s; y = letra(F, md, l); q(X.comando, F, ['passo', md, l, 'conta']); x = q(X.comando, F, ['passo', md, l]); dd = F['turno']['dados'][-1]; viu.add(dd['passou']); certo &= ('Passou: ' if dd['passou'] else 'Falhou: ') in x and (ouv is not None or f"contra {dd['contra']}," in y) and not valida(F)
                    if len(viu) == 2: break
                ok[f'{c}.{l}: o dado escrito é o que rola'] = certo and len(viu) == 2
    for k, x in T.CENA.items():
        E = mundo(); L = '\n'.join(q(X.cena, E, k))
        for l, (t, d) in x['op'].items(): y = next(z for z in L.split('\n') if z.startswith(f'  {l}) ')); L2 = custos(d); n += len(L2); ok[f'{k}.{l} diz o que custa'] = all(re.search(z, y) for z in L2)
    ok[f'havia custos a dizer ({n})'] = n >= 20
    for bolsa in (100, 40, 26, 14):                            # a oferta da tela é a que entra, com o segundo rico e com o pobre; por menos de um terço da paga, não vem
        for l in 'bc':
            E, mid, o = na_mesa('outro_pedido', s=bolsa); of = min(20, bolsa // 2); y = q(X.comando, E, ['ver', mid]); p0, m0 = mercado.prata_do_mundo(E), E['gente'][EU]['moedas']; ok[f'a oferta na tela, bolsa {bolsa}'] = f'Oferece {of} de prata' in y and f'muda de lado: {of} de prata' in y
            for s in range(30 if l == 'c' else 1):
                E, mid, o = na_mesa('outro_pedido', s=bolsa); E['relogio']['semente'] += s; y = letra(E, mid, l); m0 = E['gente'][EU]['moedas']; q(X.comando, E, ['passo', mid, l, 'conta']) if l == 'c' else None; x = q(X.comando, E, ['passo', mid, l])
                if l == 'b' or 'Passou: ' in x: break
            a, b = map(int, re.search(r'metade, (\d+) de quem pôs o papel e (\d+) de', y).groups()) if l == 'c' else (of, 0); g = E['gente'][EU]['moedas'] - m0; ok[f'outro_pedido.{l}, bolsa {bolsa}: entra {g}, dito {a + b}'] = g == a + b
    for bolsa, vem in ((100, True), (14, True), (12, False), (0, False)):
        E, mid, o = na_mesa('outro_pedido', s=bolsa); ap(E, ['mundo', 'missoes', mid, 'cp', 'poe', None]); vz = X._vizinhos_de; X._vizinhos_de = lambda *a, **b: [o]
        try: q(X.tomou, E, EU, mid)
        finally: X._vizinhos_de = vz
        ok[f'o segundo com {bolsa} {"vem" if vem else "não vem"}'] = ((E['mundo']['missoes'][mid].get('cp') or {}).get('l') == '?') == vem
    for cofre in (500, 40, 39, 0):
        E, mid, _ = na_mesa('dobro_na_estrada'); ap(E, ['mundo', 'missoes', mid, 'cp', 'poe', None], ['estoque', lugar(E), 'prata', 'soma', cofre - (E['lugares'][lugar(E)]['estoque'].get('prata') or 0)]); y = trata(q(X._na_estrada, E, EU, dict(estrada='x', para='y', sai=lugar(E)))); m0 = E['gente'][EU]['moedas']
        if cofre < 40: ok[f'o dobro que o lugar não tem ({cofre}) não se oferece'] = not y; continue
        x = q(X.comando, E, ['passo', mid, 'b']); ok[f'o dobro, com {cofre} no lugar'] = 'o dobro: 40 de prata' in y and 'vende: 40 de prata' in y and E['gente'][EU]['moedas'] - m0 == 40
    for bolsa, of in ((50, 10), (4, 4)):                       # a aposta: até o que o outro tem; e quem não volta a tempo, paga
        for tarde in (0, 1):
            E, mid, o = na_mesa('saiu_na_frente', s=bolsa); p0 = mercado.prata_do_mundo(E); y = letra(E, mid, 'b'); q(X.comando, E, ['passo', mid, 'b']); m0 = E['gente'][EU]['moedas']; ap(E, ['mundo', 'missoes', mid, 'paga', 'poe', 0]); ate = E['mundo']['missoes'][mid]['aposta']['dia']
            if tarde: E['relogio']['dia'] = ate + 1; X._apostas(E); X._apostas(E)
            else:
                with feito(): q(X.fim, E, EU, mid, 'a')
            ok[f'aposta de {of}, {"tarde" if tarde else "a tempo"}'] = f'aposta {of} de prata' in y and E['gente'][EU]['moedas'] - m0 == (-of if tarde else of) and mercado.prata_do_mundo(E) == p0 and not E['mundo']['missoes'][mid].get('aposta')
    E, mid, o = na_mesa('saiu_na_frente', s=0); ok['com quem nada tem não se aposta'] = 'não tem o que apostar' in (sai(X.comando, E, ['passo', mid, 'b']) or '')
    import viagem                                              # a viagem de verdade para no bloco da complicação, e continua depois da letra
    E = mundo(); provido(E); mid = missao(E, 'leva', None, 'segue_voce'); pronta(E, mid, sei=()); a = lugar(E); [ap(E, ['lugar', e, 'bando', 'poe', 0]) for e, _ in regiao.estradas(E, a)]; ch = viagem._chance; viagem._chance = lambda *a: 0
    try:
        e, b = max(regiao.estradas(E, a), key=lambda x: E['lugares'][x[0]]['longe']); lg = E['lugares'][e]['longe']; t = q(viagem.ir, E, EU, b, un=(), com=()); v = E['gente'][EU]['marca'].get('viagem') or {}; ok[f'a viagem para na escolha ({v.get("feitos")} de {lg})'] = v.get('feitos') == 1 and lg > 1 and 'A viagem para' in t and f'passo {mid} LETRA' in t and 'parou' not in v and lugar(E) == a
        q(X.comando, E, ['passo', mid, 'a'])
        for _ in range(12):
            if lugar(E) == b: break
            E['gente'][EU]['corpo'].update({k: 0 for k in E['gente'][EU]['corpo']}); q(viagem.anda, E, EU)
        ok['e o `segue` chega'] = lugar(E) == b and not valida(E)
    finally: viagem._chance = ch
    def bolsa(E, k, n): tem = E['gente'][k]['moedas']; rico(E, k, n - tem) if n > tem else ap(E, ['pessoa', k, 'moedas', 'soma', n - tem], ['estoque', lugar(E), 'prata', 'soma', tem - n]) if n < tem else None
    def cumpre(E, mid, l):
        m0 = E['gente'][EU]['moedas']
        with feito(): s = sai(X.comando, E, ['passo', mid, l]) if l is None else sai(X.fim, E, EU, mid, l)
        return s, E['gente'][EU]['moedas'] - m0
    for c, l in (('hora_marcada', 'b'), ('saiu_na_frente', 'a'), ('porta_de_luto', 'b'), ('mora_ali', 'c'), ('ninhada', 'b')):      # o pagador pobre: o número da letra é o que entra, e o que não sobe não se anuncia
        for tem in (6, 100):
            E, mid, _ = na_mesa(c, s=30); bolsa(E, X.quem(E['mundo']['missoes'][mid]), tem); y = letra(E, mid, l); q(X.comando, E, ['passo', mid, l]); s, g = cumpre(E, mid, 'a'); d = re.search(r'a paga fica em (\d+) de prata', y)
            ok[f'{c}.{l}, bolsa {tem}: entra {g}, dito {d and d.group(1)}'] = not s and bool(d) and g == int(d.group(1)) and ('sobe um quarto' in y) == (tem == 100 and c in ('mora_ali', 'ninhada'))
    def fim_de(E, mid, f): l = next(l for l, x, _ in X.fins_de(mid, E['mundo']['missoes'][mid]) if x == f); return l, next(y for y in X.fins(E, mid, EU) if y.startswith(f'  {l}) '))
    for t, tem in (('colhe', 22), ('colhe', 100), ('leva', 100)):      # a sobra sai do que resta na bolsa depois da paga, e o valor está dito antes
        E = mundo(); provido(E); mid = missao(E, t, 'a_sobra'); pronta(E, mid); m = E['mundo']['missoes'][mid]; bolsa(E, X.quem(m), tem); l, y = fim_de(E, mid, 'fica'); s, g = cumpre(E, mid, l); D = sum(map(int, re.findall(r'(\d+) de prata', y)))
        ok[f'a sobra em {t}, bolsa {tem}: entra {g}, dito {D} {s or ""}'] = not s and g == D and ('da sobra' in y) == (tem == 100)
    E = mundo(); provido(E); mid = missao(E, 'colhe', 'a_sobra'); pronta(E, mid, cl='testemunha'); bolsa(E, X.quem(E['mundo']['missoes'][mid]), 5); y = X.preco(E, EU, mid, E['mundo']['missoes'][mid], 'feito', X.fins_de(mid, E['mundo']['missoes'][mid])[0][2]); s, g = cumpre(E, mid, 'a'); ok[f'a testemunha adianta: entra {g}, dito {y}'] = not s and g == 20 and y.startswith('20 de prata')
    for sei in ((), ('voz', 'rua')):                             # o fim sem paga diz quem fica grato e quem guarda mágoa, a quem já sabe; e a aposta pendente aparece
        E = mundo(); provido(E); mid = missao(E, 'colhe', 'a_sobra'); pronta(E, mid, sei=sei, aposta=dict(r=gentes(E)[2], n=7, dia=E['relogio']['dia'] + 3)); m = E['mundo']['missoes'][mid]; y = X._quem_fica(E, EU, m, 'conta', dict(de=-3, rua=1)); nm = E['gente'][X.quem(m)]['nome']
        ok[f'quem fica, sabendo {len(sei)}'] = y == ('quem fica grato: ?' if not sei else y) and (not sei or f'guarda mágoa: {nm}' in y and 'a gente daqui' in y)
        v = q(X.comando, E, ['ver', mid]); ok[f'a aposta no ver {len(sei)}'] = 'Aposta pendente: 7 de prata' in v
        E2 = mundo(); mid = missao(E2, 'colhe', 'ultimo_gosto'); pronta(E2, mid, sei=sei); z = X.preco(E2, EU, mid, E2['mundo']['missoes'][mid], 'poupa', dict(est='falhou', suj=4, de=-2)); ok[f'no preço do fim {len(sei)}'] = z.startswith('sem paga, ') and ('quem fica grato: ?' in z if not sei else 'fica grato: ' in z)
    for como in ('entrega', 'fim'):      # a missão sem história: a testemunha também adianta, por qualquer das duas portas
        E = mundo(); provido(E); mid = missao(E, 'colhe'); pronta(E, mid, cl='testemunha'); bolsa(E, X.quem(E['mundo']['missoes'][mid]), 5); m0 = E['gente'][EU]['moedas']
        with feito(): s = q(missoes.entrega, E, EU, mid) if como == 'entrega' else q(X.fim, E, EU, mid, 'a')
        g = E['gente'][EU]['moedas'] - m0; ok[f'sem história ({como}): a testemunha adianta, entra {g}'] = g == 20 and ('20' in s or '+20' in s)
    E = mundo(); provido(E); k = next(k for k, r in sorted(T.MOTIVOS.items()) if 'aperta' in r['x']); mid = missao(E, 'leva', k); pronta(E, mid); m = E['mundo']['missoes'][mid]; d = next(d for _, f, d in X.fins_de(mid, m) if f == 'aperta')
    for tem in (20, 500):      # levar: a paga sai de quem recebe; o preço da verdade só anuncia o que ele pode pagar
        bolsa(E, m['de'], tem); bolsa(E, X.quem(m), 100); m = E['mundo']['missoes'][mid]; n = X._nova_paga(E, m, d); y = X.preco(E, EU, mid, m, 'aperta', d); a = X._paga(E, dict(m, paga=n), 1)[0]
        ok[f'o preço da verdade, quem paga com {tem}: dito {n}, sai {a}'] = X.quem(m) != m['de'] and n == a and (('não sobe' in y) if tem == 20 else n > m['paga'] and str(n) in y)
    conta('T15', ok, 'a letra cumpre o que diz')


if __name__ == '__main__':
    so = [x for x in sys.argv[1:] if x != '-v']; L = [(k.upper(), v) for k, v in sorted(globals().items(), key=lambda x: int(x[0][1:]) if x[0][:1] == 't' and x[0][1:].isdigit() else 99) if k[:1] == 't' and k[1:].isdigit()]
    if so[:1] == ['ano']: ano(sementes=tuple(int(x) for x in so[1:] if x.isdigit()) or (2, 3, 4, 5, 7, 11), modos=(True,) if 'com' in so else (False, True)); sys.exit(1 if ERROS else 0)
    for n, f in L:
        if not so or n in so: t = time.time(); f(); print(f'      ({time.time() - t:.1f} s)', flush=True)
    print(f'\n{"TUDO CERTO" if not ERROS else "FALHOU: " + ", ".join(ERROS)} ({time.time() - T0:.0f} s)'); sys.exit(1 if ERROS else 0)
