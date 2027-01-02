#!/usr/bin/env python3
"""provas_quedas.py — A ETAPA DA VARIEDADE, área 15, parte 2: CAIR SEM MORRER (quedas.py, tabelas_quedas.py).      (variedade)

As metas, escritas ANTES de rodar:
  Q1 A SAÍDA: de cada queda (os cinco captores, a cela de grau 2 e 3, a oficina com e sem quem entre, a dívida, o degredo), com 0 de prata, sem amigo e com todo atributo no chão, existe saída em até 28 dias (o culto: 14).
  Q2 OS FREIOS: mil vidas (com `longa`; 300 sem ele) de um ano com quedas ao acaso: nunca três graves juntas, nunca dois cativeiros em menos de 28 dias, nem dois do mesmo captor em menos de 56.
  Q3 O ACORDO: tregua, fala, guarda e bicho nunca prendem; objetivo, só quem ficou caído; bicho não prende; sem ofício à vista e sem dizer, o bando rouba e larga; a ordem escrita `render dizendo o ofício` prende.
  Q4 A ESTRADA: quem viaja 1 em 4 dias em estrada de bando, e luta: 0 a 2 cativeiros por ano na média, com ofício à vista.
  Q5 OS VERBOS DO CATIVO: cada um faz o que diz: diz e cala, a carta por afeto (30 paga, 15 manda parte, 0 cala), a forja abate, `armou` até 3, o fio torto, a guarda que dorme, a fuga que falha, quem vem buscar e quem foi
     proibido, o jurado, o rito; a peça volta com metade do preço. A prata do mundo é a mesma.
  Q6 A CELA: cada linha da oferta, a companhia (três conversas), a visita (quem ele tratou bem vem; ninguém vem a quem ninguém quer), a fuga e a portaria, o terceiro cepo. E as duas telas: o número e a chance da fuga são os do dado, na primeira noite também, com os cinco captores; só se oferece o verbo que o comando aceita; quem divide a cela conta sempre a mesma história.
  Q7 A DÍVIDA: sem juro, a lei de Quitânia não a toca; o credor chama, os serviços abatem, o papel muda de mão, duas recusas executam a melhor peça solta e nunca a do corpo nem a de herança; credor morto; o herdeiro.
  Q8 O OSSO: em ferida grave de quem pega pesado um dia em cinco e é tratado um em dez, sequela em 1 a cada 6 (0,10 a 0,24); em quem repousa, 0. O arrimo, o de outro, o requebra.
  Q9 A FORÇA: sequela sem arrimo −2 a −4 no duelo de iguais; com arrimo −0,5 a +1 (medida longa à parte; 4 mil lutas com `longa`, com folga de 2,2; a curta confere o que cada peça faz); `armou` 3 não sobe o bando mais de +3 pontos.
  Q10 A OFICINA: calote, penhora, fogo; quem entra; compra, fiado, desafio, metade, espera, refaz, alheia, avisa. Q11 O DEGREDO: os sete dias, a guarda da chave, a recusa na estrada, entrar de noite, o perdão, a culpa, quem baniu caiu, a acolhida.
  Q12 O MUNDO: em 2 anos sem o jogador, gente cai (1 por 28 dias no máximo), até 6 ao mesmo tempo, tudo se resolve; resgatar um; prata igual; até 0,01 s e 0,8 KB por dia desta parte.
  Q13 A MORTE: cativo, captor, credor, senhor e quem divide a cela mortos: `estado.valida` limpo e nada trava.
  Q14 CALA: sem o marco, o mundo é idêntico; palavra errada sai limpa e nada muda; nenhum segredo sai em mesa, voce, retomar nem nos comandos; a linha da MESA, até 90 bytes.

Nada é gravado no save. Uso: python3 provas_quedas.py [q1 q11 ...] [longa] (uns 20 s de processador; `longa` roda a amostra grande, os duelos e a classe a cada ato)"""
import contextlib, copy, io, json, os, pickle, random, re, secrets, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_quedas_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x); random.seed(11)
import estado, gera, cria, peso, gente, caixa, mercado, luta, itens, ato, viagem, sombra, etapa_variedade, ganchos as G, tabelas as T, tabelas_mundo as M, tramas, quedas as K, tabelas_quedas as Q, tabelas_segredo as SG
from pessoas import padrao, veste

LONGA = 'longa' in sys.argv; ERROS = []; T0 = time.time(); SAIDA = []
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, f'[{time.time() - T0:.0f} s]', flush=True); ERROS.append(n) if not ok else None
def fecha(n, ok, txt): f = [k for k, v in ok.items() if not v]; meta(n, not f, txt if not f else f'{txt} FALHOU: {f}')
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def foto(E): import marshal; return marshal.dumps({k: v for k, v in E.items() if k[0] != '_'}, 2)      # o estado inteiro em bytes, só para comparar: três vezes mais barato que o json
_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E); _M = copy.deepcopy(_E); q(etapa_variedade.entra, _M, frentes=()); EU = estado.eu(_M)
for t, ef, tx, l in K.efeitos_entrada(_M): estado.aplica(_M, t, ef, onde=l, texto=tx)
LID = _M['gente'][EU]['lugar']; EST = next(k for k, l in _M['lugares'].items() if l.get('tipo') == 'estrada' and LID in l['ponta'])
FERR = next(k for k, p in sorted(_M['gente'].items()) if p['lugar'] == LID and p.get('papel') == 'ferreiro' and p['estado'] == 'vivo')
_BYTES = {m: pickle.dumps(x) for m, x in ((True, _M), (False, _E))}
import gc; gc.collect(); gc.freeze(); gc.set_threshold(200_000, 20, 20)      # o mundo já montado sai da conta do coletor de lixo: ele era um terço de cada cópia
if not LONGA: import leitura; leitura.linhas = lambda *a, **k: []      # a conta que a luta aberta mostra é da área da luta (provas dela): 3 lutas abertas aqui, um décimo da prova
_VIRA = ato._mundo_vira
def leve(E): caixa.virada(E); K.virada(E)                   # o dia do mundo é caro, e é dos outros módulos: aqui vira o que é desta parte; o motor inteiro roda na Q8
ato._mundo_vira = leve
import classe; _FIM = classe.fim_do_ato; classe.fim_do_ato = _FIM if LONGA else lambda *a, **k: None      # a cada ato a classe se procura (área 10), e era metade do que esta prova custava; na Q8 e com `longa`, ela corre
def mundo(marco=True): E = pickle.loads(_BYTES[marco]); estado.da_etapa_registra(E); return E
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def eu(E, k=None): return E['gente'][EU] if k is None else (E['gente'][EU].get('marca') or {}).get(k)
def poe(E, **m): ap(E, *[['pessoa', EU, 'marca.' + k, 'poe', v] for k, v in m.items()])
def af(E, k, a=0, r=0): x, y = gente.afeto(E, k, EU); ap(E, ['pessoa', k, f'afeto.{EU}', 'soma', dict(a=a - x, r=r - y)])
def prata(E, n, k=EU): d = n - E['gente'][k]['moedas']; ap(E, ['pessoa', k, 'moedas', 'soma', d], ['estoque', LID, 'prata', 'soma', -d])      # do caixa do lugar: a conta do mundo não muda
def outro(E, papel=None, menos=(), lid=LID): return next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != EU and k not in menos and p['lugar'] == lid and p.get('papel') != 'criança' and (papel is None or p.get('papel') == papel))
def cmd(E, *a):
    """o comando como na mesa, pela porta do tramas.py; o SystemExit volta como 'SAIU: ...'"""
    try: r = q(tramas.comando, E, [str(x) for x in a])
    except SystemExit as x: r = f'SAIU: {x}'
    if a[0] not in K.DO_MESTRE: SAIDA.append(str(r) + '\n' + '\n'.join(K.mesa(E) + K.voce(E) + K.retomar(E)))
    return str(r)
def dias(E, n):
    for _ in range(n): estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); K.virada(E)
def fraco(E):
    p = eu(E); prata(E, 0); ap(E, *[['pessoa', EU, 'atributos.' + a, 'poe', 10] for a in p['atributos']]); ap(E, ['pessoa', EU, 'pv', 'soma', estado.pv_max(eu(E)) - eu(E)['pv']])
def mao(E, o, n): ap(E, ['pessoa', EU, 'maestria.' + o, 'poe', n])
def peca(E, cat=1, fam='espada', dono=EU, **m):
    reg = dict(itens.item('arma', cat, f'{fam} da prova {len(E["itens"]["itens"])}', familia=fam, dono=dono), feito_por=EU, **m); a = set(E['itens']['itens']); ap(E, ['item', 'nasce', reg]); return next(iter(set(E['itens']['itens']) - a))
def tomba(E, por='bando', de=None, onde=EST, **k): return '\n'.join(K.leva_cativo(E, EU, por, de, onde, **k))
def sao(E): v = estado.valida(E); return not v
def luta_acaba(E, fim, estado_meu='pe'):
    """fecha a luta que um verbo abriu, com o fim dado (o motor da luta tem as provas dele)"""
    L = [l for l in E['turno']['lutas'] if not l['fim']]; arq = estado.arq_abre(L[-1]['arq']); S = json.load(open(arq, encoding='utf-8')); S['fim'] = fim
    for f in S['L']: f['estado'] = ('caido' if (f['lado'] == 'A') != (fim == 'A') else estado_meu)
    json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False); return q(ato.luta_fecha, E, S, arq)


def _roteiro(nome, fr=True, n=130):
    """o banido que não fez tudo certo, e daí em diante não faz nada: (o maior tempo preso de seguida, quantas vezes o prenderam, a soma das multas, o número de dívidas, os tortos), em n dias"""
    E = mundo(); fraco(E) if fr else None; viz = next(x for x in E['lugares'][EST]['ponta'] if x != LID); P0 = mercado.prata_do_mundo(E); torto = []; pior = vezes = 0; preso = None; s = K._senhor(E, LID)
    poe(E, oficina_propria=LID if nome == 'oficina' else None, oficina_paga=999 if nome == 'oficina' else None); ap(E, *K.bane_ef(E, EU, LID, s, 364))
    if nome == 'troca': poe(E, degredo=None); ap(E, *K.prende(E, EU, LID, 3, 'x')); cmd(E, 'cela', 'troca')
    if nome == 'noite': dias(E, 1); ap(E, ['pessoa', EU, 'lugar', 'poe', viz]); dias(E, 8); g = E['lugares'][LID].get('guarda', 0); ap(E, ['lugar', LID, 'guarda', 'soma', 900]); cmd(E, 'entra', LID); ap(E, ['pessoa', EU, 'lugar', 'poe', LID]); t = '\n'.join(K._chegou(E, EU)); ap(E, ['lugar', LID, 'guarda', 'soma', -900]); torto += [] if 'PEGO' in t and K._cela(E, EU)['g'] == 3 else [('não o pegaram', t)]
    if nome.startswith('bando'): dias(E, int(nome[5:])); tomba(E)
    if nome == 'duas': poe(E, sem_oficina=dict(onde=LID, por='calote', quem='lugar', d=K._d(E), parte=0, prazo=None)); dias(E, 9); poe(E, sem_oficina=dict(onde=LID, por='calote', quem='lugar', d=K._d(E), parte=0, prazo=None)) if not eu(E, 'sem_oficina') else None; ap(E, ['pessoa', EU, 'lugar', 'poe', LID])      # volta às claras com as duas quedas no corpo
    for _ in range(n):
        x = K._cela(E, EU) or K._cativo(E, EU); vezes += bool(x) and preso is None; preso = (K._d(E) if preso is None else preso) if x else None; pior = max(pior, K._d(E) - preso if x else 0); y = K._cela(E, EU)
        if y and K._d(E) >= y['ate']: torto.append(('a tela mente: até o Dia', y['ate'], K._d(E)))
        if K._cativo(E, EU) and K._cativo(E, EU).get('livre'): cmd(E, 'cativo', 'sai')
        E['turno']['notas'] = []; dias(E, 1); N = ' '.join(str(z) for z in E['turno'].get('notas') or [])
        if '`tramas.py cela`' in N and not K._cela(E, EU): torto.append(('a nota manda ver a cela, e não há', N[:120]))
    ns = K._nos(E, EU); torto += [v for v in estado.valida(E)[:1]] + ['a prata mudou'] * (mercado.prata_do_mundo(E) != P0) + ['dorme no lugar que o baniu'] * (bool(K._degredos(E, EU).get(LID)) and eu(E)['lugar'] == LID and not estado.fora(E, EU))
    return pior, vezes, sum(K._devido(x) for x in ns.values() if x['tipo'] == 'multa'), len(ns), torto
ROTEIROS = {'fica': 'fica depois do dia 7', 'noite': 'entra de noite, e o pegam (grau 3)', 'bando1': 'um bando o leva no dia 1', 'bando6': 'um bando o leva no dia 6', 'oficina': 'fica, e tinha oficina sem guarda', 'troca': 'a pena virou degredo, e ele fica', 'duas': 'volta às claras já com duas quedas'}
def _roteiros(ok, r, fr):
    for k, diz in ROTEIROS.items(): a = _roteiro(k, fr); r[k] = a[:3]; ok[f'{diz}: livre em até 28 dias, uma prisão e uma multa no máximo'] = a[0] <= 28 and a[1] <= 1 and a[2] <= Q.FREIO['multa'] and a[3] <= 1 and not a[4]; a[4] and print('      ', k, a[4][:3])


def q1():
    r = {}; ok = {}
    for por in Q.PRENDE:
        E = mundo(); fraco(E); de = outro(E) if por in ('jurado', 'dono') else None; d0 = K._d(E); ap(E, *K.no_ef(E, EU, 'resgate', de, 40, -30)[0]) if por == 'dono' else None; tomba(E, por, de); cmd(E, 'cativo', 'espera', 40); d1 = K._d(E)
        if por == 'culto': ok['o rito vem no 14'] = K._cativo(E, EU).get('rito') and d1 - d0 == 14; cmd(E, 'cativo', 'rito'); luta_acaba(E, 'B')
        cmd(E, 'cativo', 'sai'); r[por] = d1 - d0; ok[por] = not eu(E, 'cativo') and eu(E)['estado'] == 'vivo' and r[por] <= (14 if por == 'culto' else 28) and not estado.fora(E, EU) and sao(E)
    for g in (2, 3): E = mundo(); fraco(E); ap(E, *K.prende(E, EU, LID, g, 'furto')); d0 = K._d(E); cmd(E, 'cela', 'cumpre'); r[f'cela {g}'] = K._d(E) - d0; ok[f'cela {g}'] = not eu(E, 'detido') and r[f'cela {g}'] <= 28
    for quem in ('lugar', FERR):                              # a oficina: com quem entrou, a metade (trabalho); com a chave na taverna, o jornal paga as semanas
        E = mundo(); E['relogio']['dia'] += 20; fraco(E); poe(E, sem_oficina=dict(onde=LID, por='calote', quem=quem, d=K._d(E) - 8, parte=0, prazo=None, entrou=K._d(E) - 1, achou='rascunho')); d0 = K._d(E); mao(E, 'forja', 2)
        while eu(E, 'sem_oficina') and K._d(E) - d0 < 40:
            if quem == 'lugar' and 'SAIU' not in cmd(E, 'oficina', 'espera'): break
            cmd(E, 'oficina', *(('alheia', 2) if quem == 'lugar' else ('metade', 2))); K._passa(E, EU, 4, 'o resto do dia')
        r['oficina ' + ('fechada' if quem == 'lugar' else 'ocupada')] = K._d(E) - d0; ok['oficina ' + quem] = eu(E, 'oficina_propria') == LID and K._d(E) - d0 <= 28
    E = mundo(); fraco(E); k = outro(E, 'mercador') if any(p['lugar'] == LID and p.get('papel') == 'mercador' for p in E['gente'].values()) else outro(E); ap(E, *K.no_ef(E, EU, 'multa', k, 40, 0)[0]); d0 = K._d(E)
    while K._nos(E, EU) and K._d(E) - d0 < 40:
        i = next(iter(K._nos(E, EU))); a = [i]
        t = cmd(E, 'servico', *a)
        if 'SAIU' in t or 'pacote fechado' in t:
            w = (K._nos(E, EU)[i].get('leva') or {}).get('para')
            if w: ap(E, ['pessoa', EU, 'lugar', 'poe', w]); dias(E, 3); cmd(E, 'servico', i); ap(E, ['pessoa', EU, 'lugar', 'poe', LID]); dias(E, 3)
            else: break
        dias(E, 1)
    r['dívida'] = K._d(E) - d0; ok['dívida'] = not K._nos(E, EU) and r['dívida'] <= 28
    E = mundo(); fraco(E); ap(E, *K.bane_ef(E, EU, LID, K._senhor(E, LID), 364)); dias(E, 7); d0 = K._d(E); viz = next(x for x in E['lugares'][EST]['ponta'] if x != LID)      # banido, fraco e pobre: outra porta abre, e o muro de noite não é parede
    ok['degredo'] = K._nao_parte(E, EU, EST, LID) and not K._nao_parte(E, EU, EST, viz); cd = Q.BANE['entra'] + E['lugares'][LID].get('guarda', 0) // 10; r['muro, de noite, com atributo 10'] = f"{round(100 * K._chance(E, EU, 'Agilidade', cd))}%"
    ok['o muro abre'] = K._chance(E, EU, 'Agilidade', cd) >= .3; z = {}; _roteiros(ok, z, True); fecha('Q1', ok, 'a saída de quem não tem nada, em dias: ' + ', '.join(f'{k} {v}' for k, v in r.items()) + '. O banido que errou, 130 dias parado: ' + ', '.join(f'{k} {v[0]} dias preso, {v[1]} prisão, multa {v[2]}' for k, v in z.items()) + '.')


def q2():
    E = mundo(); r = random.Random(5); pior = 0; gap = 999; mesmo = 999; n = 0; k = outro(E); poe(E, oficina_propria=None)
    limpo = {x: None for x in ('cativo', 'detido', 'sem_oficina', 'degredo', 'quedas', 'nos', 'oficina_propria', 'oficina_paga', 'sinal_pele')}
    V2 = 1000 if LONGA else 300
    for vida in range(V2):
        poe(E, **limpo); ult = None; por_c = {}; d = K._d(E)
        for _ in range(9):
            d += r.randint(1, 40); E['relogio']['dia'] = d; x = r.random(); fim = eu(E, 'cativo'); c = eu(E, 'detido')
            if fim and d - fim['d'] >= 28: poe(E, cativo=None)
            if c and d >= c['ate']: poe(E, detido=None)
            if x < .45:
                por = r.choice(('bando', 'casa', 'jurado')); de = k if por == 'jurado' else None
                if K._pode_prender(E, EU, por, de):
                    tomba(E, por, de); n += 1; gap = min(gap, d - ult) if ult else gap; mesmo = min(mesmo, d - por_c[por]) if por in por_c else mesmo; ult = d; por_c[por] = d
            elif x < .65: ap(E, *(K.prende(E, EU, LID, r.choice((2, 3)), 'x') or [['pessoa', EU, 'marca.x', 'poe', d]]))
            elif x < .85: poe(E, oficina_propria=LID); G.avisa('queda.oficina', E, EU, LID, 'calote'); poe(E, oficina_propria=None)
            else: cmd(E, 'bane', EU, LID, 91)
            pior = max(pior, len(K.graves(E, EU)))
    meta('Q2', pior <= 2 and gap >= 28 and mesmo >= 56, f'{V2} vidas, {n} cativeiros: no máximo {pior} quedas graves juntas; {gap} dias, no mínimo, entre dois cativeiros, e {mesmo} entre dois do mesmo captor.')


def _S(est='caido', **k): return dict(L=[dict(lado='A', id=EU, nome='Prova', estado=est), dict(lado='B', nome='salteador 1', estado='pe')], fim='B', **k)
def _V(**k): return dict(estrada=EST, sai=LID, para=next(x for x in _M['lugares'][EST]['ponta'] if x != LID), feitos=1, longe=2, com=[], encontro=dict(dict(tipo='bando', n=3, nivel=8), **k))
def q3():
    ok = {}; E0 = mundo(); ap(E0, ['pessoa', EU, 'fama', 'soma', 12]) if (eu(E0).get('fama') or 0) < 10 else None; ap(E0, ['lugar', EST, 'bando', 'soma', max(0, 4 - E0['lugares'][EST].get('bando', 0))]); B = pickle.dumps(E0)
    def dec(S, v=None, **m):
        E = pickle.loads(B); estado.da_etapa_registra(E); ap(E, *[['pessoa', EU, 'marca.' + k, 'poe', x] for k, x in m.items()]) if m else None; x = G.primeiro('queda.decide', E, EU, v or _V(), dict(S, disse_oficio=True)); return (x is not None and bool(eu(E, 'cativo'))), E
    for a in ('tregua', 'fala', 'guarda', 'bicho', 'janela', 'x'): ok[f'acordo {a}'] = not dec(_S(acordo=dict(k=a)))[0] and not dec(_S('rendido', acordo=a))[0]
    ok['objetivo: caído, sim'] = dec(_S(acordo=dict(k='objetivo')))[0]; ok['objetivo: rendido, não'] = not dec(_S('rendido', acordo=dict(k='objetivo')))[0]; ok['luta perdida'] = dec(_S())[0] and dec(_S('rendido'))[0]
    ok['bicho não prende'] = not dec(_S(), _V(tipo='bicho'))[0]; ok['fugiu, não'] = not dec(_S('fugiu'))[0]; S = _S(); S['L'][1]['estado'] = 'morto'; ok['ninguém de pé, não'] = not dec(S)[0]
    E = mundo(); ap(E, ['lugar', EST, 'bando', 'soma', 4]); ok['sem ofício à vista, rouba e larga'] = K._decide(E, EU, _V(), _S()) is None; H = mundo(); ap(H, ['lugar', EST, 'bando', 'soma', 4], ['pessoa', EU, 'fama', 'soma', 12]); vez = 0; ok['à vista, 1 em 4'] = .19 <= sum(1 for i in range(600) for _ in [H['relogio'].update(dia=1000 + i)] if K._captor(H, EU, EST, _V()['encontro'], _S())) / 600 <= .31; ok['disse, guardam'] = K._decide(E, EU, _V(), _S(disse_oficio=True)) is not None and eu(E, 'cativo')['disse'] is True
    p = padrao('Prova', 8, molde='guerreiro'); b = padrao('salteador 1', 8, molde='guerreiro'); [veste(x, arma=('espada', 'Comum'), armadura=('couro', 'Comum')) for x in (p, b)]; S = luta.nova([p], [b], quieto=True, var=True); S.setdefault('ordens', {}); f = S['L'][0]; f['controla'] = True
    a = foto(E); ok['a luta resumida, sem os lados: calada'] = [K._luta_fechou(E, s) for s in (dict(L=[dict(id=EU, nome='Prova')], fim='A'), dict(L=[], fim='B'), dict(fim='A'), dict(L=[dict(id=EU, lado='A', estado='pe'), dict(nome='x')], fim='A'))] == [[], [], [], []] and foto(E) == a
    ok['a opção está na tela'] = any(o['k'] == 'render_oficio' for o in K._se_render(S, f)); q(luta.ordem, S, 'Prova: render dizendo o ofício'); ok['a ordem escrita vale'] = S.get('disse_oficio') is True
    fecha('Q3', ok, 'quem fica na mão deles: só quem perdeu o campo, sem acordo.')


def q4():
    """o ano: 91 viagens de 2 blocos, o encontro com a chance do motor, a luta de verdade, a queda pela porta de verdade, e a saída natural: olha três dias, depois foge a cada três noites; não conseguindo, os 28 dias. Com o freio de dois por ano, e sem ele (o freio não pode ser o que segura o número)"""
    E = mundo(); ap(E, ['lugar', EST, 'bando', 'soma', max(0, 5 - E['lugares'][EST].get('bando', 0))]); peca(E); peca(E); l = E['lugares'][EST]; ch = viagem._chance(E, l, EU); r = random.Random(9); K_ = viagem.R.VIAGEM; anos = []; lutas = perdas = 0; pp = {}
    def perde(n, nv):
        if (n, nv) not in pp:
            v = 0
            for _ in range(12):
                a = padrao('Prova', 12, molde='guerreiro'); c = padrao('Amigo', 12, molde='guerreiro'); bs = [padrao(f's{i}', nv, molde='guerreiro') for i in range(n)]; [veste(x, arma=('espada', 'Comum'), armadura=('couro', 'Comum')) for x in [a, c] + bs]
                S = luta.nova([a, c], bs, quieto=True, var=True); luta.corre(S); v += S['fim'] != 'A' and S['L'][0]['estado'] in ('caido', 'rendido')
            pp[n, nv] = v / 12
        return pp[n, nv]
    R_ = {}; saiu = []; B = pickle.dumps(E); teto = dict(K.Q.FREIO)
    for freio in (True, False):
        E = pickle.loads(B); estado.da_etapa_registra(E); r = random.Random(9); anos = []; lutas = perdas = 0; K.Q.FREIO.update({} if freio else dict(ano=99, entre=0, mesmo=0))
        try:
            for ano in range(12):
                poe(E, cativo=None, quedas=None); fraco(E); [ap(E, ['pessoa', EU, 'atributos.' + a, 'poe', 40]) for a in ('Agilidade', 'Astúcia')]; d0 = K._d(E) + 60; E['relogio']['dia'] = d0; n = 0; prox = d0; olhou = 0
                while K._d(E) < d0 + 364:
                    c = eu(E, 'cativo')
                    if c:                                          # um dia de cativo, pelo comando
                        if c.get('livre') or c.get('fora'): cmd(E, 'cativo', 'sai')
                        elif olhou < 3: olhou += 1; cmd(E, 'cativo', 'olha')
                        elif 'SAIU' in cmd(E, 'cativo', 'foge'): cmd(E, 'cativo', 'espera', 1)
                        if not eu(E, 'cativo'): saiu.append(K._d(E) - c['d']); prox = K._d(E) + 4; eu(E)['feridas'] = []; eu(E)['lugar'] = LID; [peca(E) for _ in range(2 - sum(1 for _, it in K._itens(E, EU) if not it.get('uso') and it.get('tipo') == 'arma'))]
                        continue
                    E['relogio']['dia'] = max(prox, K._d(E)); prox = K._d(E) + 4
                    for _ in range(2):
                        if r.random() < ch * (1 - (K_['bicho'] if l.get('passa') in E['lugares'] else 0)):
                            lutas += 1
                            if r.random() < perde(min(5, r.randint(*K_['grupo'])), r.randint(*K_['nivel'].get(l.get('perigo', 1), (3, 8)))):
                                perdas += 1
                                if K._decide(E, EU, _V(), _S()) is not None: n += 1; olhou = 0
                                break
                anos.append(n)
        finally: K.Q.FREIO.update(teto)
        R_[freio] = (sum(anos) / 12, anos, lutas / 12, perdas / 12)
    m, anos, a, b = R_[True]; m2, anos2, _, _ = R_[False]
    meta('Q4', 0 < m <= 2 and max(anos) <= 2 and m2 <= 2 and sum(x == 2 for x in anos) <= 8 and max(saiu) <= 28 and sao(E), f'12 anos de estrada com bando, 1 viagem em 4 dias, sempre lutando (dois de nível 12): {a:.1f} encontros, {b:.1f} derrotas e {m:.1f} cativeiros por ano ({anos}); sem freio nenhum, {m2:.1f} ({anos2}); cada um durou até a saída que o comando deu: {min(saiu)} a {max(saiu)} dias, {sum(saiu) / len(saiu):.0f} na média.')


def q5():
    ok = {}; E = mundo(); P0 = mercado.prata_do_mundo(E); arma = peca(E, 1); ap(E, ['item', arma, 'uso', 'poe', 'arma']) if not any(it.get('dono') == EU and it.get('uso') == 'arma' for it in E['itens']['itens'].values()) else None
    t = tomba(E); c = eu(E, 'cativo'); ok['a carta de quem tem preço'] = '`carta`' in t; Z = mundo(); fraco(Z); tz = tomba(Z, 'culto'); ok['sem preço, a carta de dizer que não venham aparece'] = '`carta PESSOA nao_venha` dizer a alguém que não venha' in tz; ok['a tela diz o que fazer'] = 'cativo diz' in t and '%' in t; ok['a tranca'] = 'cativo' in (K._tranca(E) or '') and estado.onde(E, EU) == EST; ok['levam a melhor'] = bool(c['peca']) and E['itens']['itens'][c['peca']]['onde'] == EST
    pr = K._preco(E, EU, 'bando', True); cmd(E, 'cativo', 'cala'); c = eu(E, 'cativo'); ok['cala'] = c['preco'] in (56, 112) and c['vigia'] == 1; ok['diz só na primeira noite'] = 'SAIU' in cmd(E, 'cativo', 'diz')
    a, b, z = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == LID and k != EU and p.get('papel') not in ('criança',) and not K._laco(E, k, EU)][:3]; af(E, a, 20, 0); prata(E, 60, a); af(E, b, 40, 0); prata(E, 300, b); af(E, z, 0, 0); mx = {k: max(E['gente'][k]['maestria'].values(), default=0) for k in (a, b)}
    [ap(E, ['pessoa', k, 'maestria.' + f, 'poe', 0]) for k in (a, b, z) for f in list(E['gente'][k]['maestria']) if f in T.FAMILIAS]      # nenhum dos três luta: ninguém vem buscar por enquanto
    cmd(E, 'cativo', 'carta', z); ok['uma carta a cada 3'] = 'SAIU' in cmd(E, 'cativo', 'carta', a); r = cmd(E, 'cativo', 'espera', 2); ok['o espera mostra na hora a resposta da carta'] = f"{E['gente'][z]['nome']} não respondeu" in r; ok['0 não responde'] = eu(E, 'cativo')['pago'] == 0; cmd(E, 'cativo', 'carta', a); cmd(E, 'cativo', 'espera', 4); ok['20 manda a terça parte'] = eu(E, 'cativo')['pago'] == 20
    cmd(E, 'cativo', 'carta', b); cmd(E, 'cativo', 'espera', 12); c = eu(E, 'cativo'); ok['40 paga tudo'] = bool(c.get('livre')); ok['e vira dívida'] = sorted(n['tipo'] for n in K._nos(E, EU).values()) == ['resgate', 'resgate'] and all(n['juro'] == 0 for n in K._nos(E, EU).values())
    cmd(E, 'cativo', 'sai'); ok['solto'] = not eu(E, 'cativo') and not estado.fora(E, EU) and K._tranca(E) is None; ok['prata igual'] = mercado.prata_do_mundo(E) == P0
    # a forja, armou, o torto, a guarda, a fuga
    E = mundo(); mao(E, 'forja', 4); ap(E, ['pessoa', EU, 'fama', 'soma', 30]); tomba(E); c = eu(E, 'cativo'); ok['com fama 25, ninguém cala'] = c['disse'] is True; p0 = c['preco']
    for _ in range(3): cmd(E, 'cativo', 'forja')
    c = eu(E, 'cativo'); ok['a forja abate'] = c['pago'] == 3 * K._diaria(E, EU); ok['armou'] = K._oc(E)['tramas/armou'][EST]['n'] == 1; ok['a ferida não repousa no dia de forja'] = eu(E)['corpo']['cansaco'] >= 0
    ap(E, ['pessoa', EU, 'atributos.Astúcia', 'poe', 90]); cmd(E, 'cativo', 'forja', 'torto'); ok['o torto uma vez por arma'] = 'já está rachada' in cmd(E, 'cativo', 'torto'); ok['rachada a arma da vez, a tela não oferece o torto'] = 'cativo torto' not in cmd(E, 'cativo') and '`torto`' not in cmd(E, 'cativo'); cmd(E, 'cativo', 'forja'); cmd(E, 'cativo', 'forja'); A = K._oc(E)['tramas/armou'].get(EST); ok['o fio na arma'] = A['n'] == 2 and A['fio'] == 1 or eu(E, 'cativo').get('sem_fogo') or bool(eu(E, 'cativo').get('livre'))
    # a guarda: cada querer custa o que a tela diz, e a saída por ela tem volta
    fim = set(); P1 = None
    for quer in Q.GUARDA_QUER:
        for metal in (1, 0) if quer in ('anzol', 'nome') else (0,):      # no nome, 1 é quem sabe as letras
            E = mundo(); fraco(E); mao(E, 'forja', 2); tomba(E); cmd(E, 'cativo', 'conversa'); poe(E, cativo=dict(eu(E, 'cativo'), guarda=dict(eu(E, 'cativo')['guarda'], quer=quer), visto=True if quer == 'anzol' else None)); c0 = eu(E, 'cativo'); d0 = K._d(E)
            if quer == 'letra': poe(E, caderno={}); a = foto(E); ok['quem não escreve não escreve carta'] = 'SAIU' in cmd(E, 'cativo', 'atende') and foto(E) == a; ap(E, *K._aprende(E, EU, 'lugar/x', 'x'))
            if quer == 'nome': poe(E, caderno={}); ap(E, *K._aprende(E, EU, 'lugar/x', 'x')) if metal else None; metal = metal if metal else 2
            n = eu(E)['carga'].get('metal:0', 0); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', metal - n]); ok[f'a tela diz o custo ({quer})'] = Q.GUARDA_QUER[quer][2] in cmd(E, 'cativo')
            cmd(E, 'cativo', 'atende'); c = eu(E, 'cativo'); ok[f'{quer} {metal} custa'] = K._d(E) == d0 + 1 and (eu(E)['carga'].get('metal:0', 0) == 0 and c['preco'] == c0['preco'] + (0 if metal else Q.GUARDA['ferro']) if quer == 'anzol' else c['preco'] == 2 * c0['preco'] if quer == 'letra' else not c['guarda'].get('feito'))
            for j in range(0 if quer != 'nome' else 1 if metal == 1 else 3): ok[f'o nome leva as noites dele {metal} {j}'] = not eu(E, 'cativo')['guarda'].get('feito'); cmd(E, 'cativo', 'atende')
            if quer == 'nome': ok[f'quem não sabe as letras leva o dobro {metal}'] = eu(E, 'cativo')['guarda'].get('feito') and K._d(E) - d0 == (Q.GUARDA['licoes'] if metal == 1 else Q.GUARDA['juntos'])
            cmd(E, 'cativo', 'conversa'); cmd(E, 'cativo', 'conversa'); t = cmd(E, 'cativo', 'foge'); ok[f'a guarda dorme: não rola ({quer})'] = 'está solto' in t and '#' not in t and not eu(E, 'sinal_pele'); P1 = mercado.prata_do_mundo(E)
            for j in range(3):
                A = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(A); poe(A, nos=None); A['relogio']['dia'] += j + 1; dias(A, Q.GUARDA['volta'] + 1); fim.add('cobra' if any(n['tipo'] == 'favor' and n['valor'] == Q.GUARDA['cobra'] for n in K._nos(A, EU).values()) else 'castigo'); ok[f'uma volta só {quer} {metal} {j}'] = not K._oc(A).get(f'tramas/guarda/{EU}') and sao(A) and mercado.prata_do_mundo(A) == P1
            tomba(E); ok[f'o captor avisado não deixa falar ({quer})'] = 'SAIU' in cmd(E, 'cativo', 'conversa') and eu(E, 'cativo')['vigia'] >= Q.PRENDE['bando']['vigia'] + Q.GUARDA['vigia'] - 1
    ok['quem dormiu é castigado, ou vem cobrar'] = fim == {'cobra', 'castigo'}
    E = mundo(); fraco(E); tomba(E, 'culto'); a = foto(E); ok['no culto ninguém fala'] = 'SAIU' in cmd(E, 'cativo', 'conversa') and foto(E) == a and 'cativo conversa' not in cmd(E, 'cativo')
    # duas cartas respondidas no mesmo dia: duas dívidas, e o teto as soma
    E = mundo(); P0 = mercado.prata_do_mundo(E); tomba(E); a, b = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == LID and k != EU and p.get('papel') != 'criança'][:2]; [(af(E, k, 20, 0), prata(E, 60, k)) for k in (a, b)]; poe(E, cativo=dict(eu(E, 'cativo'), d=K._d(E), disse=True, preco=500, visto=True, cartas=[dict(a=a, d=K._d(E) + 1), dict(a=b, d=K._d(E) + 1)], proibiu=[k for k in E['gente'] if k != EU]))
    dias(E, 1); ns = K._nos(E, EU); ok['duas cartas, dois nós'] = sorted(n['de'] for n in ns.values()) == [a, b] and sum(n['valor'] for n in ns.values()) == eu(E, 'cativo')['pago'] > 0 and mercado.prata_do_mundo(E) == P0
    E = mundo(); fraco(E); tomba(E); poe(E, cativo=dict(eu(E, 'cativo'), vigia=30)); v0 = 30; t = cmd(E, 'cativo', 'foge', 'forca'); c = eu(E, 'cativo'); ok['a fuga que falha'] = c['falhas'] == 1 and c['vigia'] >= v0 + 1 and any(f['parte'] == 'pernas' for f in eu(E)['feridas']) and 'uma tentativa a cada 3' in cmd(E, 'cativo', 'foge', 'astucia'); ok['a conta na tela'] = 'Força contra' in t
    cmd(E, 'cativo', 'olha'); cmd(E, 'cativo', 'olha'); ok['olha dá a página'] = K._sabe(E, EU, 'lugar/' + EST)
    # vir buscar, e a proibição
    vem = 0; pro = 0
    for i in range(8):
        E = mundo(); E['mundo'].setdefault('oculto', {}); g = outro(E); af(E, g, 60, 0); ap(E, ['pessoa', g, 'maestria.espada', 'poe', 6], ['pessoa', g, 'atributos.Força', 'poe', 95]); tomba(E); E['relogio']['dia'] += i; poe(E, cativo=dict(eu(E, 'cativo'), d=K._d(E), proibiu=[g] if i % 2 else [])); n0 = K._d(E); cmd(E, 'cativo', 'espera', 7); c = eu(E, 'cativo')
        if i % 2: pro += g in (c.get('foram') or [])
        else: vem += g in (c.get('foram') or [])
    ok['quem lhe quer bem vem'] = vem >= 4; ok['quem foi proibido não vem'] = pro == 0
    # o jurado
    J = set()
    for i in range(9):
        E = mundo(); mao(E, 'forja', 4); peca(E); k = outro(E); E['relogio']['dia'] += i; tomba(E, 'jurado', k); c = eu(E, 'cativo'); J.add(c['quer'][0]); t = cmd(E, 'cativo', 'aceita'); ok[f'o jurado solta ({c["quer"][0]})'] = not eu(E, 'cativo') and sao(E)
        if c['quer'][0] == 'forja': x = peca(E, 2); ok['a desforra se entrega'] = 'fechou' in cmd(E, 'entrega', k, x) and not eu(E, 'desforra')
    ok['o jurado quer coisas várias'] = len(J) >= 3
    # a peça volta, e o rito vencido
    E = mundo(); prata(E, 400); tomba(E); i = eu(E, 'cativo')['peca']; t = cmd(E, 'cativo', 'paga', 400); poe(E, cativo=dict(eu(E, 'cativo'), livre='pago')); cmd(E, 'cativo', 'sai'); ok['a peça volta paga'] = E['itens']['itens'][i]['dono'] == EU
    E = mundo(); tomba(E, 'culto'); cmd(E, 'cativo', 'espera', 20); ok['o rito abre a luta'] = 'A LUTA ABRE' in cmd(E, 'cativo', 'rito'); luta_acaba(E, 'A'); cmd(E, 'cativo', 'sai'); ok['o rito vencido'] = not eu(E, 'cativo') and not (eu(E, 'sinal_pele') or {}).get('grilhao')
    # a jura da casa: solto no 28, vende arma na guerra do outro lado
    E = mundo(); tomba(E, 'casa'); cmd(E, 'cativo', 'espera', 28); cmd(E, 'cativo', 'sai'); ok['a casa solta com jura'] = eu(E, 'jura_casa')['ate'] == K._d(E) + 91; i = peca(E); g_ = K._guerra; ok['sem guerra, vende'] = K._jurou(E, EU, i, LID) == []; poe(E, jura_casa=dict(eu(E, 'jura_casa'), casa='c_outra')); K._guerra = lambda *a: True
    try: ok['a jura quebrada'] = bool(K._jurou(E, EU, i, LID)) and not eu(E, 'jura_casa')
    finally: K._guerra = g_
    # o companheiro caído junto; quem ele larga
    E = mundo(); g = outro(E); tomba(E, junto=[g]); ok['cai junto'] = estado.fora(E, g) == EST or bool(K._cativo(E, g)); poe(E, cativo=dict(eu(E, 'cativo'), livre='x')); cmd(E, 'cativo', 'sai'); ok['sai junto'] = not K._cativo(E, g) and sao(E)
    # o contrário: levar o rendido; o pouso
    E = mundo(); P0 = mercado.prata_do_mundo(E); k = outro(E); ap(E, ['mundo', 'oculto', 'tramas/rendidos', 'poe', dict(dia=K._d(E), onde=LID, pids=[k])]); cmd(E, 'prende', k); ok['leva preso'] = K._meus(E, EU) == [k]; dias(E, 3); t = cmd(E, 'entrega', k, 'casa'); ok['a casa paga'] = not K._cativo(E, k) and mercado.prata_do_mundo(E) == P0
    E = mundo(); ap(E, ['lugar', EST, 'bando', 'soma', max(0, 4 - E['lugares'][EST].get('bando', 0))]); ok['sem saber, não há pouso'] = 'SAIU' in cmd(E, 'pouso', EST); ap(E, *K._aprende(E, EU, 'lugar/' + EST, 'x')); k = outro(E); ap(E, ['pessoa', k, 'marca.cativo', 'poe', dict(por='bando', de=None, onde=EST, d=K._d(E), disse=True, preco=80, pago=0, olhou=0, vigia=2)]); b0 = E['lugares'][EST]['bando']
    t = cmd(E, 'pouso', EST); luta_acaba(E, 'A'); ok['o pouso solta quem estava'] = 'LUTA ABRE' in t and not K._cativo(E, k) and E['lugares'][EST]['bando'] < b0 and sao(E)
    fecha('Q5', ok, f'os verbos do cativo, {len(ok)} verificações; quem lhe quer bem veio em {vem} de 4.')


def q6():
    ok = {}; E = mundo(); P0 = mercado.prata_do_mundo(E); ap(E, *K.prende(E, EU, LID, 3, 'sangue')); ok['grau 1 é da 12'] = K.prende(E, EU, LID, 1, 'x')[0][4].get('g') == 1 and 'viu' not in K.prende(E, EU, LID, 1, 'x')[0][4]
    t = cmd(E, 'cela'); ok['a oferta'] = all(f'`{k}`' in t for k in ('cumpre', 'fiador', 'ferro', 'troca')); a = foto(E); ruins = []
    for x in ((), ('fiador',), ('fiador', 'ninguem'), ('espera', 'zzz'), ('aceita',), ('verdade',), ('obra', 'zzz'), ('foge', 'zzz'), ('nomeia', EU), ('zzz',)):      # a tela, e tudo o que se recusa, não gravam nada: nem quem divide a cela
        r = cmd(E, 'cela', *x); ruins += [x] if foto(E) != a or x and not r.endswith('Nada mudou.') else []
    ok[f'a cela recusa sem gravar {ruins or ""}'] = not ruins; a = 0
    for _ in range(3): t = cmd(E, 'cela', 'conversa'); a += 'repara' in t
    ok['a companhia nasce'] = K._vivo(E, eu(E, 'detido')['com'][1])
    ok['três conversas'] = a == 3 and 'dá o que tem' in t; ok['quem não vem'] = any('erguntou por você' in str(x) or 'fumo' in str(x) for x in E['turno'].get('notas') or []) or bool(eu(E, 'detido')['viu'])
    ok['fora da oferta'] = 'SAIU' in cmd(E, 'cela', 'nomeia', outro(E)); cmd(E, 'cela', 'ferro'); ok['o ferro solta'] = not eu(E, 'detido') and eu(E, 'sinal_pele')['ferro']; k = outro(E, menos=(K._senhor(E, LID),)); ap(E, ['pessoa', k, 'papel', 'poe', 'mercador']); af(E, k, 0, 0); ok['a mão ferrada pesa'] = K._na_fala(E, EU, k, 'grande') == [(-6, 'viu a mão ferrada')]
    # o fiador, e quem entra no lugar
    E = mundo(); s = K._senhor(E, LID); f = outro(E, menos=(s,)); prata(E, 150, f); af(E, f, 40, 0); ap(E, *K.prende(E, EU, LID, 2, 'x')); cmd(E, 'cela', 'fiador', f); ok['o fiador'] = not eu(E, 'detido'); dias(E, 3); ef = K.prende(E, EU, LID, 2, 'de novo'); ap(E, *ef); ok['entra o fiador'] = not eu(E, 'detido') and bool(K._cela(E, f)) and sao(E); dias(E, 8); ok['e sai'] = not K._cela(E, f)
    # a obra, a troca, a fuga e a portaria
    E = mundo(); mao(E, 'forja', 4); ap(E, *K.prende(E, EU, LID, 2, 'x')); l0 = eu(E, 'detido')['ate']; ap(E, ['estoque', LID, 'metal:0', 'soma', 6]); t = cmd(E, 'cela', 'obra', 'comum'); ok['a obra abate'] = 'SAIU' not in t and (eu(E, 'detido') or {}).get('ate', l0 - 1) < l0
    for of in (None, LID):
        E = mundo(); poe(E, oficina_propria=of); ap(E, *K.prende(E, EU, LID, 3, 'x')); t = cmd(E, 'cela', 'troca'); ok[f'a troca é degredo, oficina {bool(of)}'] = not eu(E, 'detido') and LID in K._degredos(E, EU) and ('Quem fica com a oficina' in t) == bool(of)
    E = mundo(); P0 = mercado.prata_do_mundo(E); prata(E, 30); i = peca(E); ap(E, *K.prende(E, EU, LID, 2, 'x'), *[['pessoa', EU, 'atributos.Agilidade', 'poe', 99]]); t = ''
    for _ in range(3):
        cmd(E, 'cela', 'olha')
    t = cmd(E, 'cela', 'foge')
    if eu(E, 'detido'): dias(E, 1)
    else: ok['a portaria guarda'] = E['itens']['itens'][i]['dono'] != EU and eu(E)['moedas'] == 0 and eu(E, 'portaria'); ap(E, *K.prende(E, EU, LID, 2, 'x')); cmd(E, 'cela', 'cumpre'); ok['cumprida, devolve'] = E['itens']['itens'][i]['dono'] == EU and eu(E)['moedas'] >= 25
    ok['prata igual'] = mercado.prata_do_mundo(E) == P0
    # a visita: o grato paga a semana; o credor oferece
    E = mundo(); g = outro(E, menos=(K._senhor(E, LID),)); af(E, g, 50, 0); prata(E, 60, g); ap(E, *K.prende(E, EU, LID, 2, 'x')); poe(E, oficina_propria=LID, oficina_paga=K._d(E) + 2); [cmd(E, 'cela', 'espera', 2) for _ in range(3) if g not in (eu(E, 'detido')['viu'])]; ok['quem foi bem tratado vem'] = g in eu(E, 'detido')['viu'] and eu(E, 'oficina_paga') >= 9
    E = mundo(); g = outro(E, menos=(K._senhor(E, LID),)); prata(E, 90, g); ap(E, *K.no_ef(E, EU, 'multa', g, 20, 60)[0]); ap(E, *K.prende(E, EU, LID, 2, 'x')); [cmd(E, 'cela', 'espera', 1) for _ in range(6) if not eu(E, 'detido').get('oferta')]; t = cmd(E, 'cela', 'aceita'); ok['a fiança do credor'] = not eu(E, 'detido') and sum(K._devido(n) for n in K._nos(E, EU).values()) == 80
    # o terceiro cepo
    E = mundo(); r = [K.cepo(E, EU, LID) for _ in range(3)]; ok['o terceiro cepo é cela'] = r[:2] == [None, None] and bool(r[2]) and bool(K._cela(E, EU))
    # dar um nome
    E = mundo(); k = outro(E, menos=(K._senhor(E, LID),)); ap(E, *K._aprende(E, EU, 'seg/' + k, 'o que ele fez')); ap(E, *K.prende(E, EU, LID, 3, 'x')); l0 = eu(E, 'detido')['ate']; t = cmd(E, 'cela', 'nomeia', k); ok['dar um nome'] = K._cela(E, k) and eu(E, 'detido')['ate'] - K._d(E) == 14 and sao(E)
    E = mundo(); prata(E, 33); ap(E, *K.prende(E, EU, LID, 2, 'furto')); t = cmd(E, 'cela'); ok['a fuga diz o que fica na portaria'] = '33 de prata' in t and 'procurados' in t
    for v in (('oficina',), ('servico', 'n1'), ('entra', LID), ('ouve', FERR), ('olha',)): f0 = foto(E); t = cmd(E, *v); ok[f'preso, a recusa diz que nada mudou {v[0]}'] = t.startswith('SAIU') and 'Nada mudou' in t and foto(E) == f0
    E = mundo(); tomba(E); t = cmd(E, 'cativo'); ok['sem mão de forja, nem forja nem fio torto na tela'] = 'cativo torto' not in t and '`forja`' not in t and Q.CATIVO['foge'][1] in t; mao(E, 'forja', 4); t = cmd(E, 'cativo'); ok['o cativo lê o que cada verbo custa'] = all(Q.CATIVO[k][1] in t for k in ('foge', 'torto', 'carta')); ok['a chance de rachar o fio, ao lado do preço'] = f"({round(100 * K._chance(E, EU, 'Astúcia', *K._torto(E, EU)))}%)" in t and 'cativo torto' in t; t = cmd(E, 'oficina'); ok['cativo, a recusa diz que nada mudou'] = 'Nada mudou' in t
    # a dureza e a chance que a tela diz são as do dado, na primeira noite também; o que ela oferece, o comando aceita; e só ela
    alvo = outro(mundo()); num = lambda t, a: int(re.search(a + r' contra (\d+)', t).group(1))
    for por in Q.PRENDE:
        for antes in ((), ('diz',), ('cala',), ('olha', 'olha')):
            for a in ('agilidade', 'astucia', 'forca') if not antes else ('agilidade',):
                E = mundo(); mao(E, 'forja', 4); tomba(E, por, alvo if por in ('jurado', 'dono') else None); [cmd(E, 'cativo', v) for v in antes]
                if not K._cativo(E, EU) or K._cativo(E, EU).get('livre'): continue
                t = cmd(E, 'cativo'); A = K.ATR[a]; ch = f"({round(100 * K._chance(E, EU, A, num(t, 'A fuga.*?' + A)))}%)"; cmd(E, 'cativo', 'foge', a); d = [x for x in E['turno']['dados'] if 'fugir' in str(x)][-1]; k = f'{por}, {antes or "na primeira noite"}, {a}: dito {num(t, "A fuga.*?" + A)}, rolado {d["contra"]}'
                if d['contra'] != num(t, 'A fuga.*?' + A) or ch not in t: ok[k] = False
        for g in (0, 4):
            E = mundo(); mao(E, 'forja', g); tomba(E, por, alvo if por in ('jurado', 'dono') else None); f0 = pickle.dumps(E); t = cmd(E, 'cativo')
            for v in ('forja', 'torto', 'paga', 'aceita', 'conversa', 'atende'):
                F = pickle.loads(f0); estado.da_etapa_registra(F); x = cmd(F, 'cativo', v); recusa = 'não tem mão de forja' in x or 'não há fogo' in x or 'aqui não há preço' in x or 'não faz' in x or 'não tem quem o ouça' in x or 'só quem jurou' in x
                if (f'`{v}`' in t or f'`cativo {v}`' in t) and recusa or v in ('forja', 'torto') and (f'`{v}`' in t) == recusa: ok[f'{por}, forja {g}: a tela oferece {v}, e o comando diz {x[:60]}'] = False
            ok[f'primeira noite, {por}'] = 'sem preço' not in t and ('preço inteiro' in t) == bool(K._preco(E, EU, por, True, K._cativo(E, EU)['de']))
    ok['a tela do cativo e o comando dizem o mesmo'] = all(ok.values())
    E = mundo(); tomba(E, 'culto'); k = outro(E); f0 = foto(E); ok['sem preço, não se oferece carta'] = '`carta`' not in cmd(E, 'cativo'); ok['nem o comando a aceita'] = 'Nada mudou' in cmd(E, 'cativo', 'carta', k) and foto(E) == f0; ok['mas proíbe que venham'] = 'SAIU' not in cmd(E, 'cativo', 'carta', k, 'nao_venha') and k in eu(E, 'cativo')['proibiu']
    pron = [x for x in [*Q.JURADO.values(), *Q.OLHA.values(), *(v for x in Q.CATIVO.values() for v in x), *(v[k] for v in Q.SERVICOS.values() for k in ('o_que', 'custo'))] if re.search(r'\b(ele|dele|nele)\b', x, re.I)]; ok[f'do captor e de quem tem o papel, nenhuma frase com pronome {pron or ""}'] = not pron
    # quem divide a cela conta sempre a mesma história: a mesma pessoa, a mesma; história nova, gente nova
    E = mundo(); H = {}; nov = 0; viu = []
    for i in range(6):
        ap(E, *K.prende(E, EU, LID, 2, 'x')); cmd(E, 'cela', 'conversa'); s, k = eu(E, 'detido')['com']; ok[f'a mesma pessoa, a mesma história {i}'] = H.setdefault(k, s) == s and (K._historia(E, k) == s); viu.append((s, k)); cmd(E, 'cela', 'cumpre') if i % 2 else (cmd(E, 'cela', 'ferro') if eu(E, 'detido') else None)
        if eu(E, 'detido'): ap(E, ['pessoa', EU, 'marca.detido', 'poe', None])
        if i == 3: ap(E, ['pessoa', k, 'marca.detido', 'poe', None])      # quem estava lá saiu: a seguinte é outra gente, com outra história
    ok[f'história nova, gente nova {viu}'] = len(set(viu)) == len({k for _, k in viu}) == len({s for s, _ in viu}) >= 2 and sao(E)
    fecha('Q6', ok, f'a cela, {len(ok)} verificações.')


def q7():
    import reinos_leis
    ok = {}; E = mundo(); P0 = mercado.prata_do_mundo(E); s = K._senhor(E, LID); k = outro(E, menos=(s,)); prata(E, 0); ap(E, *K.no_ef(E, EU, 'multa', k, 100, 0)[0]); n0 = copy.deepcopy(eu(E, 'nos')); dv = lambda: K._devido(K._nos(E, EU)['n1'])
    for _ in range(3): E['relogio']['dia'] += 28; reinos_leis._nos_virada(E, EU)
    ok['sem juro, e a lei de lá não toca'] = eu(E, 'nos') == n0; E['relogio']['dia'] -= 84 - 1; prata(E, 60, k); K.virada(E); x = next((x for x, r in caixa.abertos(E) if any('tramas/credor' in str(z) for z in r['efeitos'].values())), None); ok['o credor chama'] = bool(x)
    if x: q(caixa.responde, E, x, 'c'); K.virada(E); ok['mais 28 dias, uma vez'] = K._nos(E, EU)['n1']['adiou'] and K._nos(E, EU)['n1']['vence'] == K._d(E) + 28
    # os oito serviços
    fez = {}
    for sv in Q.SERVICOS:
        E = mundo(); P0 = mercado.prata_do_mundo(E); k = outro(E, menos=(K._senhor(E, LID),)); prata(E, 40, k); mao(E, 'forja', 4); ap(E, *K.no_ef(E, EU, 'multa', k, 300, 0, pede=sv)[0]); a = []
        if sv == 'lamina': a = [peca(E)]
        if sv == 'ensina': ap(E, *K._aprende(E, EU, 'liga/prova', 'x')); a = ['liga/prova']
        if sv == 'cobra': c = next(z for z, p in sorted(E['gente'].items()) if p['lugar'] == LID and z not in (EU, k) and p['estado'] == 'vivo' and p.get('papel') != 'criança'); prata(E, 80, c); a = [c]
        if sv == 'mao_livre' and E['relogio']['bloco'] != 1: K._passa(E, EU, (1 - E['relogio']['bloco']) % 6, 'espera')
        t = ''
        for _ in range(8):
            t = cmd(E, 'servico', 'n1', *a)
            if 'blocos. PAROU' in t: K._passa(E, EU, 3, 'descansa'); continue
            break
        if sv == 'leva': w = K._nos(E, EU)['n1']['leva']['para']; ap(E, ['pessoa', EU, 'lugar', 'poe', w]); ok['o pacote chega'] = any('pacote' in y for y in K._chegou(E, EU)); t = cmd(E, 'servico', 'n1')
        fez[sv] = 300 - (K._devido(K._nos(E, EU)['n1']) if K._nos(E, EU) else 0); ok[f'serviço {sv}'] = fez[sv] > 0 and mercado.prata_do_mundo(E) == P0 and sao(E)
    # calar é uma palavra: quebrada (quem pediu soube), a conta volta; cumprida, a pessoa lembra
    lv = estado.da_etapa('lacos_var')
    for quebra in (0, 1):
        E = mundo(); k = outro(E, menos=(K._senhor(E, LID),)); ap(E, *K.no_ef(E, EU, 'multa', k, 100, 0, pede='calar')[0]); cmd(E, 'servico', 'n1'); c = eu(E, 'calar'); ok['calar paga'] = not K._nos(E, EU) and c['n'] == 100; dias(E, 5); ok['calado, nada volta'] = not K._nos(E, EU)
        if quebra: ap(E, *lv.farpa_ef(E, k, 'segredo_solto', 3)); dias(E, 1); ok['falou: a conta volta'] = [n['valor'] for n in K._nos(E, EU).values()] == [100] and not eu(E, 'calar') and sao(E)
        else: E['relogio']['dia'] = c['ate']; dias(E, 1); ok['calou 91 dias'] = not eu(E, 'calar') and not K._nos(E, EU) and any('não viu' in x.get('o_que', '') for x in E['gente'][k]['memoria'])
    # o amigo que rasga: descobre-se, e fica o troco da área 14
    E = mundo(); k = outro(E, menos=(K._senhor(E, LID),)); ap(E, ['mundo', 'oculto', f'tramas/rasgou/{k}', 'poe', K._d(E) + 1]); dias(E, 2); ok['quem rasgou tem um troco a pedir'] = bool(lv.vinc(E, k)['favor'].get('devo')) and any('rasgou' in str(x) for x in E['turno'].get('notas') or []) and sao(E)
    # o papel muda de mão; a execução
    E = mundo(); P0 = mercado.prata_do_mundo(E); k = outro(E, menos=(K._senhor(E, LID),)); ap(E, *K.no_ef(E, EU, 'multa', k, 50, 60)[0]); s = K._senhor(E, LID); prata(E, 120, s); ap(E, ['pessoa', k, 'estado', 'poe', 'morto']); dias(E, 1); n = K._nos(E, EU).get('n1'); ok['o credor morre: outro segura'] = n is None or n['de'] != k and n['linha'] in Q.PAPEL; ok['prata igual na venda'] = mercado.prata_do_mundo(E) == P0
    E = mundo(); P0 = mercado.prata_do_mundo(E); k = outro(E, menos=(K._senhor(E, LID),)); prata(E, 60, k); a, b, h = peca(E, 0), peca(E, 1), peca(E, 3, heranca=True); ap(E, *K.no_ef(E, EU, 'multa', k, 2000, -2, recusou=2)[0]); K._dividas_vira(E, EU); D = lambda i: E['itens']['itens'][i]['dono']
    F = mundo(); prata(F, 0); prata(F, 200, k); a2, b2, c2 = peca(F, 0), peca(F, 1), peca(F, 3); va, vb = (K._valor(F['itens']['itens'][x]) for x in (a2, b2)); dv = round(va) + 1; Pf = mercado.prata_do_mundo(F); ap(F, *K.no_ef(F, EU, 'multa', k, dv, -2, recusou=1)[0]); t = cmd(F, 'servico'); poe(F, nos={'n1': dict(K._nos(F, EU)['n1'], recusou=2)}); K._dividas_vira(F, EU); O = lambda i: F['itens']['itens'][i]['dono']
    ok['leva a mais barata que cobre, e devolve o troco'] = O(b2) == k and O(a2) == EU and O(c2) == EU and not K._nos(F, EU) and eu(F)['moedas'] == round(vb) - dv and mercado.prata_do_mundo(F) == Pf and any('De troco' in str(x) for x in F['turno'].get('notas') or []); ok['a tela da dívida diz qual peça'] = F['itens']['itens'][b2]['nome'] in t
    ok['leva a melhor solta, e não a de herança'] = D(b) == k and D(a) == EU and D(h) == EU and 0 < K._devido(K._nos(E, EU)['n1']) < 2000
    E = mundo(); k = outro(E, menos=(K._senhor(E, LID),)); prata(E, 60, k); [ap(E, ['item', i, 'uso', 'poe', 'arma2']) for i, it in list(E['itens']['itens'].items()) if it.get('dono') == EU and not it.get('uso') and False]; poe(E, oficina_propria=LID, oficina_paga=99); [ap(E, ['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', LID]) for i, it in list(E['itens']['itens'].items()) if it.get('dono') == EU and not it.get('uso')]
    ap(E, *K.no_ef(E, EU, 'multa', k, 90, -2, recusou=2)[0]); K._dividas_vira(E, EU); ok['sem peça, a oficina'] = not eu(E, 'oficina_propria') and eu(E, 'sem_oficina')['por'] == 'penhora' and not K._nos(E, EU)
    E = mundo(); g = outro(E, menos=(K._senhor(E, LID),)); k = outro(E, menos=(K._senhor(E, LID), g)); af(E, g, 50, 0); prata(E, 100, g); ap(E, *K.no_ef(E, EU, 'multa', k, 50, 3)[0]); cmd(E, 'papel', 'n1', g); ok['o amigo compra o papel'] = K._nos(E, EU)['n1']['de'] == g; prata(E, 70); cmd(E, 'paga', 'n1'); ok['paga e rasga'] = not K._nos(E, EU)
    ap(E, *K.no_ef(E, EU, 'multa', k, 50, 3)[0]); H = [e for e in G.junta('heranca', E, EU, g) if e[2] == 'marca.nos' and e[1] == g]; ok['o herdeiro recebe o papel, uma vez'] = len(H) == 1 and sum(K._devido(n) for n in H[0][4].values()) == 50
    ef, _ = K.no_ef(E, EU, 'papel', k, 20, 28); ok['a porta do tramas.py'] = ef[0][2] == 'marca.nos'; fecha('Q7', ok, 'a dívida; cada serviço, de 300, abate: ' + ', '.join(f'{a} {b}' for a, b in fez.items()) + '.')


def q8():
    ok = {}; r = random.Random(3); torto = {'trabalha': 0, 'repousa': 0}; N = 240; E = mundo(); num = {}
    faz = dict(teima=(.3, 0), trabalha=(.2, .1), repousa=(0, 0)); torto = {k: 0 for k in faz}      # (a chance, por dia, de pegar pesado; a de alguém tratar)
    for modo, (pg, tr) in faz.items():
        for i in range(N):
            poe(E, fecha_torto=None, sequela=None, forcou=None, tratado_dia=None, luta_dia=None, ermo_dia=None); E['gente'][EU]['feridas'] = []; parte = Q.PARTES[i % 4]; ap(E, ['ferida', EU, 'abre', parte, True])
            for d in range(21 + (6 if pg else 0)):      # o dia de trabalho não repousa: a ferida demora mais
                if r.random() < pg: poe(E, forcou=K._d(E))
                if r.random() < tr: poe(E, tratado_dia=K._d(E))
                E['relogio']['dia'] += 1; K._osso(E, EU)
            E['gente'][EU]['feridas'] = []; K._osso(E, EU); torto[modo] += bool(eu(E, 'sequela'))
    t = torto['trabalha'] / N; ok['1 em 6'] = .10 <= t <= .24; ok['quem repousa, 0'] = torto['repousa'] == 0
    # pelo motor inteiro: a ferida, o dia, o repouso
    ato._mundo_vira = _VIRA; fim, classe.fim_do_ato = classe.fim_do_ato, _FIM
    try: E = mundo(); P0 = mercado.prata_do_mundo(E); ap(E, ['ferida', EU, 'abre', 'braços', True]); tomba(E); cmd(E, 'cativo', 'espera', 5); ok['o motor inteiro, cinco dias cativo'] = not eu(E, 'fecha_torto') and eu(E)['estado'] == 'vivo' and sao(E) and mercado.prata_do_mundo(E) == P0 and eu(E)['corpo']['fome'] < 6
    finally: ato._mundo_vira = leve; classe.fim_do_ato = fim
    E = mundo(); ap(E, ['ferida', EU, 'abre', 'braços', True]); K._passa(E, EU, 23 * 6, 'repouso'); ok['em repouso, fecha reta'] = not eu(E, 'sequela') and not eu(E, 'fecha_torto') and not any(f.get('grave') for f in eu(E)['feridas'])
    E = mundo(); ap(E, ['ferida', EU, 'abre', 'braços', True]); av = 0
    for _ in range(9): K._passa(E, EU, 6, 'trabalho', pesado=1); av += 'fechando torto' in str(E['turno'].get('notas'))
    ok['avisa antes'] = av >= 4 and (eu(E, 'fecha_torto') or {}).get('braços', 0) >= 7; ok['a MESA avisa'] = any('fechando torto' in x for x in K.mesa(E)); E['gente'][EU]['feridas'] = []; K._osso(E, EU); ok['e fecha torta'] = 'braços' in (eu(E, 'sequela') or {})
    ok['a ficha da luta sabe'] = estado.lutador(E, EU).get('seq_q') == {'braços': False}
    if K._mao(eu(E)) < 4: ok['sem mão, não'] = 'SAIU' in cmd(E, 'arrimo', 'bracos')
    mao(E, 'forja', 4); poe(E, oficina_propria=LID, oficina_paga=K._d(E) + 20); ap(E, *[['pessoa', EU, 'carga.' + b, 'soma', n * 2] for b, n in Q.SEQUELA['braços']['materia'].items()]); K._passa(E, EU, (1 - E['relogio']['bloco']) % 6, 'espera'); t2 = cmd(E, 'arrimo', 'bracos'); ok['o arrimo'] = bool(((eu(E, 'sequela') or {}).get('braços') or {}).get('arrimo')) and estado.lutador(E, EU)['seq_q'] == {'braços': True}
    g = outro(E, menos=(K._senhor(E, LID),)); ap(E, ['pessoa', g, 'marca.sequela', 'poe', {'pernas': dict(d=1, arrimo=None)}]); af(E, g, 30, 0); ok['do outro, só medindo'] = 'mede' in cmd(E, 'arrimo', 'pernas', f'em={g}'); K._passa(E, EU, 3, 'x'); K._passa(E, EU, (1 - E['relogio']['bloco']) % 6, 'espera'); cmd(E, 'mede', g); ap(E, *[['pessoa', EU, 'carga.' + b, 'soma', n * 2] for b, n in Q.SEQUELA['pernas']['materia'].items()]); t3 = cmd(E, 'arrimo', 'pernas', f'em={g}'); a0 = K._afeto(E, g, EU)[0]; ok['o arrimo de outro'] = bool(K._m(E, g, 'sequela')['pernas']['arrimo']) and a0 > 30
    E = mundo(); poe(E, sequela={'pernas': dict(d=1, arrimo=None)}); mao(E, 'cura', 6); cmd(E, 'requebra', 'pernas'); ok['requebra'] = not eu(E, 'sequela') and eu(E)['feridas'][-1]['grave'] and sao(E)
    fecha('Q8', ok, f"a ferida grave de quem pega pesado um dia em cinco (e é tratado um em dez) fecha torta em {100 * t:.0f}% ({N} casos); de quem teima (um dia em três, sem trato), em {100 * torto['teima'] / N:.0f}%; de quem repousa, em 0%." + ('' if ok['o arrimo'] and ok['o arrimo de outro'] else f' [{t2[:90]} | {t3[:90]}]'))


def _lut(n, nv=10, s=None, **m):
    p = padrao(n, nv, molde='guerreiro'); veste(p, arma=('espada', 'Comum'), armadura=('couro', 'Comum'))
    if s: p['seq_q'] = s; p['da_var'] = ['seq_q']; p['fol_menos'] = 2 if s.get('tronco') is False else 0
    return p
def _pct(a, b, n, mexe=None):
    v = 0
    for _ in range(n):
        S = luta.nova(a(), b(), quieto=True, var=True); mexe and mexe(S); luta.corre(S); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * v / n
def q9():
    ok = {}; r = {}; N9, M9 = 500, 350      # os duelos (4 mil lutas, folga de 2,2) correm com `longa`; na curta, o que cada arma e cada arrimo faz
    _R.seed(9); random.seed(9); luta.semente(9)                 # a mesma sorte, rode a Q9 só ou depois das outras
    for v in (False, True) if LONGA else (): r[v] = sum(_pct(lambda: [_lut('A', s={k: v})], lambda: [_lut('B')], N9) for k in Q.PARTES) / 4 - 50
    if LONGA: ok['sem arrimo'] = -4 - 2.2 <= r[False] <= -2 + 2.2; ok['com arrimo'] = -.5 - 2.2 <= r[True] <= 1 + 2.2
    # as armas dele no bando: pelo ponto de verdade
    E = mundo(); poe(E, viagem=dict(_V(), fase='encontro')); ap(E, ['mundo', 'oculto', 'tramas/armou', 'poe', {EST: dict(n=3, fio=0, mao=EU)}]); n = []
    def arma(S): K._arma_na_mao(E, S, {}); n.append(sum(1 for f in S['L'] if f.get('q_arma')))
    lado = lambda: [_lut('Prova', 14), _lut('Amigo', 14)]; bando = lambda: [_lut(f'salteador {i}', 10) for i in range(1, 5)]
    a = _pct(lado, bando, M9) if LONGA else 0; b = _pct(lado, bando, M9 if LONGA else 3, arma); ok['três armas na mão deles'] = n and min(n) == 3; ok['não mais de +3 (folga da medida 5)'] = not LONGA or a - b <= 3 + 5
    S = luta.nova(lado(), bando(), quieto=True, var=True); ap(E, ['mundo', 'oculto', 'tramas/armou', 'poe', {EST: dict(n=1, fio=1, mao=EU)}]); K._arma_na_mao(E, S, {}); f = next(f for f in S['L'] if f.get('q_fio')); w = f['arma']; q(K._golpe, S, f, S['L'][0], w, 5, 'tronco'); ok['o fio torto parte no primeiro golpe'] = f['arma'] is f['punho'] and f['q_quebrou'] and 'martelado é seu' in w['nome']; json.dumps(S, default=str)
    # os cinco arrimos fazem o que dizem
    S = luta.nova([_lut('A', s={k: True for k in Q.PARTES})], [_lut('B')], quieto=True, var=True); e, a_ = S['L']; e['chao'] = True; q(K._golpe, S, a_, e, a_['arma'], 9, 'pernas'); ok['a mola'] = e['chao'] is False; e['sem_arma'] = True; q(K._golpe, S, a_, e, a_['arma'], 9, 'braços'); ok['a luva, e cansa'] = e['sem_arma'] is False and e['fol'] == e['folmax'] - 1 - Q.MOLA
    e['feridas'].append(['tronco', True]); q(K._golpe, S, a_, e, a_['arma'], 9, 'tronco'); ok['a cinta, uma vez'] = e['feridas'][-1] == ['tronco', False]; e['feridas'].append(['tronco', True]); q(K._golpe, S, a_, e, a_['arma'], 9, 'tronco'); ok['só uma'] = e['feridas'][-1] == ['tronco', True]; ok['a perna range'] = K.range_(mundo(), dict(marca=dict(sequela=dict(pernas=dict(arrimo=1))))) == -3; ok['a placa e o raio'] = K._raio(10, S, a_, e, None, 'raio') == 11 and K._firme(S, e, 'medo', 'medo') == 8
    fecha('Q9', ok, 'o que as armas dele e os cinco arrimos fazem na luta (os duelos, com `longa`).' if not LONGA else f'no duelo de iguais, {4 * N9} lutas de cada: sem arrimo {r[False]:+.1f}, com arrimo {r[True]:+.1f} (medida longa: ver o relatório da área); três armas dele no bando tiram {a - b:.1f} pontos do grupo.')


def q10():
    ok = {}; tela = []; P = lambda E: mercado.prata_do_mundo(E)
    def perdeu(por='calote', dia=0, quem=None):
        E = mundo(); mao(E, 'forja', 4); poe(E, oficina_propria=None); G.avisa('queda.oficina', E, EU, LID, por); x = eu(E, 'sem_oficina')
        if quem: poe(E, sem_oficina=dict(x, quem=quem, entrou=K._d(E), achou='marca'))
        dias(E, dia); return E
    E = perdeu(); ok['o calote abre a queda'] = eu(E, 'sem_oficina')['por'] == 'calote' and any('oficina' in x for x in K.mesa(E)); dias(E, 8); x = eu(E, 'sem_oficina'); ok['alguém entra, ou a chave na taverna'] = x['entrou'] and x['quem']; prata(E, 260); p0 = P(E)
    if x['quem'] == 'lugar': cmd(E, 'oficina', 'espera')
    else: cmd(E, 'oficina', 'compra')
    ok['volta paga'] = eu(E, 'oficina_propria') == LID and not eu(E, 'sem_oficina') and P(E) == p0
    E = perdeu(quem=FERR); prata(E, 20); af(E, FERR, 0, 0); p0 = P(E); cmd(E, 'oficina', 'compra', 'fiado'); n = [n for n in K._nos(E, EU).values()]; ok['fiado'] = eu(E, 'oficina_propria') == LID and n and n[0]['valor'] == 150 and n[0]['penhor'] == 'oficina' and P(E) == p0
    g = 0
    for i in range(6):
        E = perdeu(quem=FERR); E['relogio']['dia'] += i; cmd(E, 'oficina', 'desafio'); it = peca(E, 3 if i % 2 else 0); cmd(E, 'oficina', 'desafio', it); dias(E, 15); v = eu(E, 'oficina_propria') == LID; g += v; ok[f'desafio {i}'] = v or eu(E, 'sem_oficina').get('perdeu')
        if i % 2: ok['a peça melhor ganha'] = v
    E = perdeu('fogo'); poe(E, sem_oficina=dict(eu(E, 'sem_oficina'), prazo=K._d(E) + 28)); prata(E, 80); p0 = P(E); K._passa(E, EU, (1 - E['relogio']['bloco']) % 6, 'x'); t = cmd(E, 'oficina', 'refaz'); ok['refaz'] = eu(E, 'oficina_propria') == LID and P(E) == p0
    # depois do fogo: a tela não vende a porta sem telhado, o comando também não; as vigas se pagam uma vez, e o que subiu fica
    E = perdeu('fogo'); poe(E, sem_oficina=dict(eu(E, 'sem_oficina'), prazo=K._d(E) + 28)); prata(E, 400); dias(E, 3); t = cmd(E, 'oficina'); f0 = foto(E); r = cmd(E, 'oficina', 'compra'); ok['no fogo, só refazer'] = '`refaz`' in t and '`compra`' not in t and 'taverna' not in t and 'Nada mudou' in r and foto(E) == f0
    v0 = ato.passa; ato.passa = lambda E_, pid, n, *a, **k: v0(E_, pid, 2, *a, **k) if n > 2 else v0(E_, pid, n, *a, **k); m0 = eu(E)['moedas']; r = [cmd(E, 'oficina', 'refaz') for _ in range(3)]; ato.passa = v0; ok['as vigas se pagam uma vez'] = 'faltam 4 blocos' in r[0] and 'faltam 2 blocos' in r[1] and eu(E, 'oficina_propria') == LID and m0 - eu(E)['moedas'] == Q.FOGO['prata']
    E = perdeu('fogo'); poe(E, sem_oficina=dict(eu(E, 'sem_oficina'), prazo=K._d(E) + 28)); dias(E, 30); t = cmd(E, 'oficina'); ok['passado o prazo, a porta se compra'] = '`refaz`' not in t and '`compra`' in t
    for quem in (None, FERR): E = perdeu(quem=quem); dias(E, 9); x = eu(E, 'sem_oficina'); t = cmd(E, 'oficina'); prata(E, 150 + K._semanas(E, x)); ok[f'as semanas, na tela {quem}'] = f'{K._semanas(E, x)} das semanas' in t and '{' not in t and 'SAIU' not in cmd(E, 'oficina', 'compra')
    E = perdeu(); r = cmd(E, 'oficina', 'alheia', 3); ok['a bancada alheia'] = 'SAIU' not in r and 'de 10 blocos' in r
    for _ in range(6): K._passa(E, EU, 4, 'x'); cmd(E, 'oficina', 'alheia', 2)
    ok['a bancada alheia ensina'] = any(k.startswith('liga/') for k in eu(E, 'caderno') or {}); poe(E, oficina_propria=LID); ok['só para quem não tem'] = 'SAIU' in cmd(E, 'oficina', 'alheia', 2)
    E = perdeu(quem=FERR); 
    cmd_t = ['']
    for _ in range(16): t = cmd(E, 'oficina', 'metade', 2); cmd_t[0] = t if 'Dois nomes' in t else cmd_t[0]; K._passa(E, EU, 4, 'x')
    ok['a tela diz a parte que a conta tira'] = Q.SOCIO['diz'] in cmd_t[0] and 'etade da venda' not in cmd_t[0]
    ok['a metade'] = eu(E, 'socio') and eu(E, 'oficina_propria') == LID; i = peca(E); prata(E, 100); p0 = P(E); L = K._metade(E, EU, i, LID); ok['metade da venda'] = bool(L) and P(E) == p0
    k = outro(E); E = perdeu(); poe(E, encomendas=dict(L=[dict(de=k, ate=K._d(E) + 5)], prox=99)); t = cmd(E, 'avisa'); ok['avisa'] = eu(E, 'encomendas')['L'][0]['ate'] == 1 + 5 + 14 or 'mais 14' in t
    # a prova: só da perda torta, só a página dela, e a página se busca perguntando
    def tira(por, quem, r=0):
        E = mundo(); mao(E, 'forja', 4); poe(E, oficina_propria=LID, oficina_paga=99); af(E, quem, 0, r) if quem != 'lugar' else None; K.tira_oficina(E, EU, por, quem); return E
    for nome, E in (('o calote', perdeu(quem=FERR)), ('a penhora direita', tira('penhora', FERR)), ('a tomada direita', tira('tomada', FERR)), ('o fogo sem dono', tira('fogo', 'lugar'))):
        ap(E, *K._aprende(E, EU, 'seg/prova', 'x'), *K._aprende(E, EU, 'caso/x@1', 'x')); t = cmd(E, 'oficina'); a = foto(E); ok[f'{nome} não tem prova'] = '`prova`' not in t and '`pergunta`' not in t and all('SAIU' in cmd(E, 'oficina', *x) for x in (('prova', 'seg/prova'), ('prova', 'caso/x@1'), ('prova',), ('pergunta',))) and foto(E) == a and not eu(E, 'oficina_propria')
    for por, r in (('penhora', 30), ('tomada', 30), ('fogo', 0)):
        E = tira(por, FERR, r); ap(E, *K._aprende(E, EU, 'seg/prova', 'x')); a = foto(E); ok[f'{por} torta: outra página não serve'] = '`prova`' in cmd(E, 'oficina') and all('SAIU' in cmd(E, 'oficina', *x) for x in (('prova',), ('prova', 'seg/prova'))) and foto(E) == a; n = 0
        ok[f'{por} torta: a chance antes'] = f"{round(100 * K._chance(E, EU, 'Astúcia', Q.VOLTA['pergunta_cd']))}% de achar" in cmd(E, 'oficina')
        while not K._sabe(E, EU, eu(E, 'sem_oficina')['prova']) and n < 30: cmd(E, 'oficina', 'pergunta'); ok['perguntar é uma vez por semana'] = 'SAIU' in cmd(E, 'oficina', 'pergunta'); dias(E, 7); n += 1
        cmd(E, 'oficina', 'prova'); ok[f'{por} torta: a prova'] = eu(E, 'oficina_propria') == LID and not eu(E, 'sem_oficina') and K._afeto(E, FERR, EU)[1] >= r
    # a tela só oferece o que o comando aceita (com prata, mão e luz): 24 estados da porta, ou os 288 no modo longo
    todos = [(por, quem, en, rc, ja, pe) for por in ('calote', 'penhora', 'tomada', 'fogo') for quem in ('lugar', FERR) for en in (False, True) for rc in (0, 40, 70) for ja in (None, -1, 5) for pe in (None, 3)]
    for por, quem, entrou, rc, janela, pe in todos if LONGA else random.Random(4).sample(todos, 24):
        E = mundo(); d = K._d(E) + 60; E['relogio']['dia'] = d; mao(E, 'forja', 4); prata(E, 400); af(E, FERR, 0, rc)
        poe(E, oficina_propria=None, sem_oficina=dict(dict(onde=LID, por=por, quem=quem, d=d - 40, parte=0, prazo=d + (5 if rc else -5) if por == 'fogo' else None), **({'entrou': d - 30} if entrou else {}), **({'janela': d + janela} if janela else {}), **({'perdeu': d - pe} if pe else {}))); t = cmd(E, 'oficina'); B_ = pickle.dumps(E)
        for k, a in (('compra', ('compra',)), ('compra fiado', ('compra', 'fiado')), ('desafio', ('desafio',)), ('metade', ('metade', 1)), ('espera', ('espera',)), ('refaz', ('refaz',))):
            tem = f'`{k}`' in t; sai = cmd(E, 'oficina', *a).startswith('SAIU')
            if not sai: E = pickle.loads(B_); estado.da_etapa_registra(E)
            if tem == sai: tela.append((por, quem, entrou, rc, janela, pe, k, 'oferece e recusa' if tem else 'aceita e cala'))
    ok['a tela só oferece o que abre'] = not tela; tela and print('      ', tela[:4])
    # quem perde a porta serve de verdade: ajudante até onde a mão chega, à mesa de quem ganhou; e vai embora
    import oficio
    def ganha(r=0):
        E = perdeu(quem=FERR); af(E, FERR, 0, r); prata(E, 60); it = peca(E, 3); poe(E, sem_oficina=dict(eu(E, 'sem_oficina'), desafio=K._d(E), peca=it)); a0 = oficio.preparos(E, EU)['ajudante']; K._oficina_vira(E, EU); return E, a0
    E, a0 = ganha(); P0 = P(E); o = eu(E, 'oficial_q'); ok['o oficial é ajudante'] = a0 is None and bool(o) and oficio.preparos(E, EU)['ajudante'] == o['cat'] and oficio.preparo(E, EU, 0) >= 2; m0 = eu(E)['moedas']; dias(E, 7); ok['e come à mesa'] = eu(E)['moedas'] == m0 - Q.VOLTA['mesa'] and P(E) == P0
    dias(E, Q.VOLTA['oficial']); ok['e sai no dia'] = not eu(E, 'oficial_q') and oficio.preparos(E, EU)['ajudante'] is None and sao(E); E, _ = ganha(); prata(E, 0); dias(E, 7); ok['sem mesa, sai'] = not eu(E, 'oficial_q') and oficio.preparos(E, EU)['ajudante'] is None; E, _ = ganha(50); ok['com rancor, não fica'] = eu(E, 'oficina_propria') == LID and not eu(E, 'oficial_q')
    fecha('Q10', ok, f'a oficina perdida, {len(ok)} verificações.')


def q11():
    ok = {}; E = mundo(); P0 = mercado.prata_do_mundo(E); s = K._senhor(E, LID); g = outro(E, menos=(s,)); viz = next(x for x in E['lugares'][EST]['ponta'] if x != LID); af(E, g, 40, 0); poe(E, oficina_propria=LID, oficina_paga=99); cmd(E, 'bane', EU, LID, 91)
    ok['sete dias'] = K._nao_parte(E, EU, EST, LID) is None; ok['a chave'] = 'pendura' in cmd(E, 'degredo', 'guarda', g, 'aberta'); ap(E, ['pessoa', EU, 'lugar', 'poe', viz]); dias(E, 8); ok['guardada, não se perde'] = eu(E, 'oficina_propria') == LID; ok['a estrada recusa'] = 'degredo' in (K._nao_parte(E, EU, EST, LID) or '')
    cmd(E, 'entra', LID); ok['de noite, deixa'] = K._nao_parte(E, EU, EST, LID) is None; ap(E, ['pessoa', EU, 'lugar', 'poe', LID]); L = K._chegou(E, EU); ok['rola na chegada'] = any('contra' in x for x in L); ok['dentro ou preso'] = any('Está dentro' in x for x in L) != bool(K._cela(E, EU)); dias(E, 1); ok['ficou: a guarda acha'] = bool(K._cela(E, EU))
    E = mundo(); poe(E, oficina_propria=LID, oficina_paga=99); cmd(E, 'bane', EU, LID, 28); ap(E, ['pessoa', EU, 'lugar', 'poe', viz]); dias(E, 7); ok['sem guarda, tomada'] = (eu(E, 'sem_oficina') or {}).get('por') == 'tomada'; dias(E, 22); ok['a data abre'] = not eu(E, 'degredo')
    E = mundo(); cmd(E, 'bane', EU, LID, 364); ap(E, ['pessoa', EU, 'lugar', 'poe', viz], ['pessoa', s, 'estado', 'poe', 'morto']); dias(E, 1); ok['quem baniu caiu'] = not eu(E, 'degredo') and sao(E)
    E = mundo(); cmd(E, 'bane', EU, LID, 364); f = outro(E, menos=(s,)); ap(E, ['pessoa', f, 'papel', 'poe', 'capitão']); af(E, f, 50, 0); ok['cedo, não'] = 'cedo' in cmd(E, 'degredo', 'perdao', f); ap(E, ['pessoa', EU, 'lugar', 'poe', viz]); dias(E, 28); cmd(E, 'degredo', 'perdao', f); ok['o perdão'] = not eu(E, 'degredo')
    E = mundo(); cmd(E, 'bane', EU, LID, 364); f = outro(E, menos=(s,)); af(E, f, 80, 0); cmd(E, 'degredo', 'culpa', f); ok['a culpa de outro'] = not eu(E, 'degredo') and K._degredos(E, f) and E['gente'][f]['lugar'] != LID and sao(E)
    ok['o serviço de fora abre a porta'] = True; _roteiros(ok, {}, False)      # e com o personagem inteiro, os mesmos quatro erros
    # a terceira queda: a multa do mesmo credor soma, e o cordão não tem fim em 98
    E = mundo(); s = K._senhor(E, LID); ap(E, *K._multa(E, EU, s)); ap(E, *K._multa(E, EU, s)); ns = K._nos(E, EU); ok['duas multas, uma dívida'] = len(ns) == 1 and K._devido(ns['n1']) == 2 * Q.FREIO['multa']; poe(E, nos={f'n{i}': dict(ns['n1'], valor=1) for i in range(1, 120)}); ok['cem dívidas não quebram o dia'] = K.no_ef(E, EU, 'multa', s, 5)[1] == 'n120'
    E = mundo(); casa = E['lugares'][LID].get('casa'); alvo = next((l for l, x in E['lugares'].items() if x.get('casa') not in (None, casa) and x.get('oficina') is not None and K._ate(E, l, LID, 3) and (z := K._senhor(E, l)) and E['gente'][z]['papel'] in ('senhor', 'nobre')), None)
    if alvo: cmd(E, 'bane', EU, LID, 91); ap(E, ['pessoa', EU, 'lugar', 'poe', alvo]); cmd(E, 'acolhida', 'bancada'); ok['a acolhida'] = eu(E, 'oficina_propria') == alvo; dias(E, 57); ok['e o pedido depois'] = not eu(E, 'oficina_propria') and bool(K._nos(E, EU)); ok['uma por degredo'] = 'SAIU' in cmd(E, 'acolhida', 'cor')
    fecha('Q11', ok, f"o degredo, {len(ok)} verificações{'' if alvo else ' (nesta semente não há senhor de outra casa a 3 estradas: a acolhida não rodou)'}.")


def q12():
    ok = {}; E = mundo(); P0 = mercado.prata_do_mundo(E); n0 = len(E.get('_novos') or []); mx = 0; caiu = set(); ult = None; t = 0; gap = 999; by = 0; ap(E, *[['lugar', k, 'bando', 'soma', 4] for k, l in E['lugares'].items() if l.get('tipo') == 'estrada'][:6]); orig = estado.aplica; tam = [0]; q_ = set()
    def conta(E_, tipo, ef, **k): x = orig(E_, tipo, ef, **k); tam[0] += len(json.dumps(ef, default=str)) + len(str(k.get('texto'))); return x
    for d in range(728):
        estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); estado.aplica = conta; t1 = time.time()
        try: K.virada(E)
        finally: t += time.time() - t1; estado.aplica = orig
        L = set(K._caidos(E)); novo = L - caiu
        if L - q_: gap = min(gap, K._d(E) - ult) if ult else gap; ult = K._d(E)
        q_ = L; caiu |= L; mx = max(mx, len(L)); E['turno']['notas'] = []
    preso = [k for k, p in E['gente'].items() if k not in K._caidos(E) and (K._cativo(E, k) or (p.get('marca') or {}).get('sem_oficina'))]
    ok['gente cai'] = len(caiu) >= 3; ok['1 por 28 dias'] = gap >= 28; ok['até 6'] = mx <= 6; ok['nada fica preso'] = not preso; ok['prata igual'] = mercado.prata_do_mundo(E) == P0; ok['são'] = sao(E); ok['custo'] = t / 728 < .01; ok['peso'] = tam[0] / 728 < 800
    E = mundo(); m = next(k for k, p in E['gente'].items() if p.get('papel') == 'mercador' and p['estado'] == 'vivo'); est = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'estrada'); ap(E, ['pessoa', m, 'marca.cativo', 'poe', dict(por='bando', de=None, onde=est, d=1, disse=True, preco=60, pago=0, olhou=0, vigia=2)], ['mundo', 'oculto', 'tramas/caidos', 'poe', [m]]); ap(E, ['pessoa', EU, 'lugar', 'poe', E['lugares'][est]['ponta'][0]]); prata(E, 100); P0 = mercado.prata_do_mundo(E)
    cmd(E, 'resgata', m); ok['resgata'] = not K._cativo(E, m) and eu(E)['moedas'] == 40 and mercado.prata_do_mundo(E) == P0 and K._afeto(E, m, EU)[0] > 0
    fecha('Q12', ok, f'dois anos: {len(caiu)} pessoas caíram, até {mx} ao mesmo tempo, {gap} dias ou mais entre duas; {1000 * t / 728:.2f} ms e {tam[0] / 728:.0f} bytes por dia.')


def q13():
    ok = {}
    def morre(E, k): ap(E, ['pessoa', k, 'estado', 'poe', 'morto'])
    E = mundo(); k = outro(E); tomba(E, 'jurado', k); morre(E, k); dias(E, 1); ok['o captor morre'] = eu(E, 'cativo')['livre'] and sao(E); cmd(E, 'cativo', 'sai')
    E = mundo(); g = outro(E); tomba(E, junto=[g]); morre(E, g); dias(E, 2); ok['o companheiro morre'] = sao(E); poe(E, cativo=dict(eu(E, 'cativo'), livre='x')); cmd(E, 'cativo', 'sai'); ok['e ele sai'] = not eu(E, 'cativo') and sao(E)
    E = mundo(); ap(E, *K.prende(E, EU, LID, 3, 'x')); dias(E, 1); morre(E, eu(E, 'detido')['com'][1]); dias(E, 1); morre(E, K._senhor(E, LID)); dias(E, 2); t = cmd(E, 'cela'); cmd(E, 'cela', 'cumpre'); ok['quem divide a cela, e o senhor'] = not eu(E, 'detido') and sao(E)
    E = mundo(); tomba(E); morre(E, EU); K.virada(E); K.mesa(E); K.voce(E); K.retomar(E); K.so_mestre(E); ok['o personagem morre preso'] = sao(E)
    E = mundo(); poe(E, sem_oficina=dict(onde=LID, por='penhora', quem=FERR, d=1, parte=0, prazo=None, entrou=1, achou='marca')); morre(E, FERR); dias(E, 1); ok['quem entrou morre: a porta abre'] = eu(E, 'sem_oficina')['quem'] == 'lugar' and eu(E, 'sem_oficina')['janela'] and sao(E)
    ap(E, *K.no_ef(E, EU, 'fianca', outro(E), 0, 60)[0]); morre(E, K._nos(E, EU)['n1']['de']); dias(E, 70); ok['o fiador morre'] = sao(E); fecha('Q13', ok, 'mortos no meio: o mundo fica são.')


def q14():
    ok = {}; E = mundo(False); a = foto(E); K.virada(E); ok['sem o marco, calado'] = [K.mesa(E), K.voce(E), K.retomar(E), K.so_mestre(E), K.prende(E, EU, LID, 3, 'x'), G.junta('bloco', E, EU, 'pesado', None), K._decide(E, EU, _V(), _S(disse_oficio=True)), K._tranca(E), K.caiu(E, EU)] and not K.mesa(E) and K._decide(E, EU, _V(), _S(disse_oficio=True)) is None and 'SAIU' in cmd(E, 'quedas') and foto(E) == a
    E = mundo(); ruins = []
    for st in ('livre', 'cativo', 'cela', 'degredo', 'oficina'):
        E = mundo(); tomba(E) if st == 'cativo' else ap(E, *K.prende(E, EU, LID, 2, 'x')) if st == 'cela' else ap(E, *K.bane_ef(E, EU, LID, None, 91)) if st == 'degredo' else poe(E, sem_oficina=dict(onde=LID, por='calote', quem='lugar', d=1, parte=0, prazo=None)) if st == 'oficina' else None
        st == 'cela' and cmd(E, 'cela'); a = foto(E)
        for c in K.COMANDOS + K.DO_MESTRE:
            for x in (('zzz',), ('zzz', 'yyy'), ('n9', '-3')):
                if (c, st) in (('quedas', st), ('servico', st)) or c == 'acolhida' and st == 'degredo': continue
                r = cmd(E, c, *x)
                if not r.startswith('SAIU') and c not in ('quedas', 'servico', 'paga') or foto(E) != a: ruins.append((st, c, x, r[:60])); E = mundo(); break
    ok['a palavra errada sai limpa'] = not ruins; seg = [t for v in SG.TRAMAS['NAO_CONTA'].values() for t in (v[0],)] + list(SG.TRAMAS['CAPTOR_OCULTO']['sinais']); todo = '\n'.join(SAIDA); ok['nenhum segredo na tela'] = not any(t in todo for t in seg)
    ok['a tabela se confere'] = Q.confere() == []; b = 0
    for fz in (lambda E: tomba(E), lambda E: ap(E, *K.prende(E, EU, LID, 3, 'x')), lambda E: ap(E, *K.bane_ef(E, EU, LID, None, 91)), lambda E: poe(E, fecha_torto={'cabeça': 5}), lambda E: ap(E, *K.no_ef(E, EU, 'multa', outro(E), 99, -1)[0])): E = mundo(); fz(E); L = K.mesa(E); b = max(b, len(' '.join(L).encode())); ok['uma linha'] = len(L) == 1 and ok.get('uma linha', True)
    ok['90 bytes'] = b <= 90; fecha('Q14', ok, f'sem o marco, nada; {len(SAIDA)} telas lidas, sem segredo; a MESA, até {b} bytes.' + (f' {ruins[:4]}' if ruins else ''))


def main(so=()):
    for f in (q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14):
        if so and f.__name__ not in so: continue
        try: f()
        except (Exception, SystemExit) as x:
            import traceback; traceback.print_exc(); meta(f.__name__.upper(), False, f'quebrou: {type(x).__name__}: {str(x)[:300]}')
    print(f"{'TUDO CERTO' if not ERROS else 'FALHAS: ' + ', '.join(ERROS)} em {time.time() - T0:.0f} s"); return 1 if ERROS else 0
if __name__ == '__main__': sys.exit(main([x for x in sys.argv[1:] if x != 'longa']))
