#!/usr/bin/env python3
"""provas_casa_presenca.py — A ETAPA DA VARIEDADE, área 16: QUEM ESTÁ PRESENTE E PODE AGIR (a matriz inteira: comando e letra × como ele está × como o outro está × prazo).      (variedade)

As metas, escritas ANTES de rodar:
  M1 OS COMANDOS: todo comando da área (os 45 da lista, que tem de cobrir todos os que existem) com ele noutro povoado, na estrada, diante de salteadores, na caça, na masmorra, na mão de alguém, na cela, seguro pela guarda, em luta aberta e morto:
     recusado com frase, sem mudar um byte do save, ou aceito com o motivo escrito em VALE (só o que mostra, e o que não é da casa e se faz em qualquer povoado).
  M1b OS COMANDOS QUE PÕEM ALGUÉM EM CENA (posto, solta, lição, porta, escola, a casa de fora, a arca contada, o testamento, refaz, o fiado, o freguês da semana, quem viu a forja): com essa pessoa ali, valem; noutro lugar, na estrada, na mão de alguém, longe, na cela ou morta, recusados com frase e sem mudar nada, ou aceitos com o motivo em SEM.
  M2 AS LETRAS: toda letra de toda volta, dilema, visita, dia do aprendiz, sonho e "não", pelo comando e pela caixa, em cada um desses estados; e com ele em casa e quem bateu noutro lugar, na estrada, na mão de alguém, longe, na cela e morto, e o mesmo com
     a outra pessoa que a letra põe em cena (USA). Recusada com a frase que diz onde se espera, ou por que não se pode, e nada muda; de outro povoado só vale a do silêncio, por recado; com quem bateu fora de vez, a porta fecha sem pena.
  M3 O PRAZO: o silêncio com ele longe, na estrada, na cela e na mão de alguém: vale a letra que a porta avisou, e o aviso di-lo; nada dele muda de mão; com quem bateu ausente, fecha sem pena; a letra dita no caderno, que já não cabe, vale a do silêncio.
  M4 O QUE FOI MARCADO E TROCA DE MÃO (a peça resgatada, a parte da casa vendida, a prata emprestada) × os dois: só com os dois juntos; diz-se uma vez, espera, e acaba como a tela avisou.
  M5 A ENCOMENDA ACEITA: com quem pediu (ou a segunda pessoa) ausente, noutro lugar ou morto; a recusa por recado; o prazo com quem pediu ausente.
  M6 QUEM VEM DE LONGE vem de verdade e volta: respondida, vencida, e com a porta fechada por outra razão.
  M7 A CASA VENDIDA: a tela não oferece o que se recusa e diz de quem é; morto quem a comprou, por qualquer caminho e já pagas as três partes, ela volta com palavra, na hora.
  M8 A VIRADA: cinco semanas (dia, semana, prazo) com requisição, malho, oficial, balcão e escola × como ele está: a matéria da carga e a peça da mão não mudam com ele fora; o que a casa fez fica nela e volta à mão dele ao chegar; o que esperou diz-se uma vez, e anda quando ele volta. Com ele em casa, tudo isso acontece (a prova mede de verdade).
  M9 A PEÇA QUE FICOU NA CASA (a parede, a guarda, a arca) × vestir, vender à loja, dar, marcar, olhar, entregar, cuidar, consertar, e quem o prende ou rouba: de longe, recusado com o lugar em que ela está; em casa, sai da parede na hora. E os leves: descer a casa vendida, a porta com o lugar, quem saiu no meio do trabalho, a escola de mestre preso.
Não existe no save quem esteja "a dormir" ou "caído": o sono só vive dentro do ato, e quem tem 0 de vida ou está em luta aberta ou morreu; os dois estão na lista.
Nada é gravado no save. Uso: python3 provas_casa_presenca.py [M1 ...]
"""
import copy, pickle, re, sys, time, traceback
import provas_oficina_viva as V
from provas_oficina_viva import EU, O, T, Vigia, ap, carrega_, casa, com, dia, estado, lid, mundo, poe_peca, q, rico, senta
from provas_casa_letras import visita
import caixa, itens, legado, marca_viva as M_
ERROS = V.ERROS; meta = V.meta
P = lambda E, k=EU: E['gente'][k]
POVO = lambda E, n=1: sorted((s, l) for l, s in __import__('regiao').saltos(E, lid(E)).items() if s >= n and E['lugares'][l].get('pop'))[0][1]
EST = lambda E: next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada' and lid(E) in l['ponta'])
TIPO = lambda E, t: next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == t)
def marca(E, k, **m): P(E, k).setdefault('marca', {}).update(m)
def viagem(E, k, fase='anda'): marca(E, k, viagem=dict(estrada=EST(E), sai=lid(E), para=POVO(E), de=None, fase=fase, feitos=1, longe=2, com=[]))
# como ele está: a estrada, a caça e o resto como o jogo os escreve no save
ELE = {
    'noutro povoado': lambda E, k: P(E, k).update(lugar=POVO(E)), 'na estrada': viagem, 'na estrada, com salteadores à frente': lambda E, k: viagem(E, k, 'encontro'),
    'na caça': lambda E, k: marca(E, k, caca=dict(ermo=TIPO(E, 'ermo'), fase='anda')), 'na masmorra': lambda E, k: marca(E, k, masmorra=dict(sala=TIPO(E, 'sala'), fase='anda')),
    'na mão de alguém': lambda E, k: marca(E, k, cativo=dict(por='bando', onde=EST(E), d=E['relogio']['dia'], preco=40, pago=0)), 'na cela': lambda E, k: marca(E, k, detido=dict(g=2, viu=1, onde=lid(E), por='furto', ate=E['relogio']['dia'] + 90)),
    'em luta aberta': lambda E, k: E['turno'].setdefault('lutas', []).append(dict(arq='x.json')), 'morto': lambda E, k: P(E, k).update(estado='morto')}
OUTRO = {'noutro lugar': ELE['noutro povoado'], 'na estrada': viagem, 'na mão de alguém': ELE['na mão de alguém'], 'longe': lambda E, k: marca(E, k, some=dict(onde=POVO(E), casa=1, volta=E['relogio']['dia'] + 40)), 'na cela': ELE['na cela'], 'morto': ELE['morto']}
VOLTA_JA = ('na estrada',)      # quem só saiu e volta: a porta espera por ele


def poe(E, modo, k, tab): tab[modo](E, k)
def novo(b): E = pickle.loads(b); estado.da_etapa_registra(E); return E
class Fica:
    """o estado de uma pessoa (e da luta) posto à mão e tirado depois; e se algo mudou no meio"""
    def __init__(s, E, modo, k, tab): s.E, s.k = E, k; s.g = copy.deepcopy(P(E, k)); s.t = copy.deepcopy(E['turno']); tab[modo](E, k); s.a = s.foto()
    def foto(s): E = s.E; return (pickle.dumps(P(E, EU)), pickle.dumps(P(E, s.k)), len(E['_novos']), E['relogio']['dia'] * 6 + E['relogio']['bloco'], {i: (x.get('dono'), x.get('onde')) for i, x in E['itens']['itens'].items()} if len(E['itens']['itens']) < 9 else len(E['itens']['itens']))
    def mudou(s): return s.foto() != s.a
    def tira(s): P(s.E, s.k).clear(); P(s.E, s.k).update(s.g); s.E['turno'].clear(); s.E['turno'].update(s.t)


def cheio():
    """o mundo com tudo a acontecer: casa de nível 4, gente, freguês, peças, matéria"""
    E = mundo(); casa(E, 4, ('balcao', 'brasa_velha', 'arca_funda', 'sino', 'mesa_comprida'), bolsa=1500); carrega_(E, 40); L = O._adultos(E, lid(E), 0); [rico(E, k, 300) for k in L[:3]]; senta(E, L[2], 'aprendiz')
    ap(E, ['pessoa', EU, 'marca.caderno', 'poe', {'liga/a': {'t': 'a liga clara', 'd': 1}}], ['pessoa', EU, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'marca.oficina_paga', 'poe', 90]); E['turno']['notas'] = []; return E, L


# comando: (palavras, os estados em que vale fora de casa, e por quê). Sem linha em VALE: recusa-se em todos
VE = 'só mostra'
VALE = {'ver': (tuple(ELE)[:-1], VE), 'casa': (tuple(ELE)[:-1], VE), 'casa canto': (tuple(ELE)[:-1], VE), 'marca': (tuple(ELE)[:-1], VE), 'imitador': (tuple(ELE)[:-1], VE),
        'sinal {a} tira': (('noutro povoado',), 'a peça vai com ele, e a bancada é a de qualquer povoado'), 'olha {a}': (('noutro povoado',), 'a peça vai com ele'), 'confessa': (('noutro povoado',), 'diz-se em qualquer praça'),
        'entrega como=recusa': (('noutro povoado',), 'por recado, e a bigorna o disse'), 'casa cuida {a}': (('noutro povoado',), 'a peça vai com ele'), 'casa escreve': (('noutro povoado',), 'o livro vai com ele'), 'casa testa livro {o}': (('noutro povoado',), 'com testemunha dali'),
        'imitador cala': (('noutro povoado',), 'é não fazer nada'), 'casa publica': (('noutro povoado',), 'a obra pública é do lugar onde ele está'), 'casa publica poco': (('noutro povoado',), 'a obra pública é do lugar onde ele está'), 'casa publica preco': (('noutro povoado',), 'o preço é o da praça onde ele está'), 'casa escola': (('noutro povoado',), VE), 'casa arma': (('noutro povoado',), 'a bigorna de carroça arma-se em qualquer povoado')}
COMANDOS = ['ver', 'casa', 'casa sobe', 'casa sobe sim', 'casa canto', 'casa canto patio sim', 'casa larga sim', 'casa desce sim', 'casa conserta brasa_velha', 'casa posto {d} caixeiro', 'casa solta {z} sim', 'casa vende {a} justo', 'casa vende sim', 'casa vende nao', 'casa tira {b}', 'casa fundos {a} sim',
            'casa filial {l} {d} sim', 'casa guarda {a}', 'casa guarda metal:0=2', 'casa retira {e}', 'casa conta guarda 5', 'casa conta tira 5', 'casa conta {d}', 'casa arma', 'casa mesa', 'casa mostra', 'casa acode', 'casa licao {z} malho', 'casa porta {z} {l} sim', 'casa escola', 'casa escola funda {d} paga tudo nada sim',
            'casa publica', 'casa publica poco', 'casa publica preco', 'casa cuida {a}', 'casa escreve', 'casa testa livro {o}', 'marca', 'sinal {a} tira', 'olha {a}', 'refaz {r}', 'imitador', 'imitador cala', 'entrega {a} como=faca', 'entrega como=recusa', 'confessa', 'responde {x} a']


def M1():
    ruins = []; n = 0; E, L = cheio(); d, o, z = L[:3]; D = dict(d=d, o=o, z=z, l=POVO(E), a=poe_peca(E, 2), b=poe_peca(E, 1), e=poe_peca(E, 1), r=poe_peca(E, 1))
    assert com(E, f"casa vende {D['b']} justo")[0] and com(E, f"casa guarda {D['e']}")[0] and com(E, 'casa conta guarda 20')[0]
    x = O.ox(E, EU); x.update(fregues=[D['b'], o, 9, E['relogio']['dia']], sino=E['relogio']['dia'], pergunta=[1, z]); x['calado']['brasa_velha'] = True; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x], ['mundo', 'oculto', 'oficina/segundo', 'poe', dict(nome='outro', dia=1)],
        ['item', D['r'], 'dono', 'poe', d], ['mundo', 'oculto', 'oficina/imitador', 'poe', dict(pid=o, cidade=lid(E), cara='fome', fase=2, desde=1, prox=999, falsas=[], vistas=[], provas=['caminho', 'ferro'], soube=1)])
    ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(M_.abre_porta, E, dict(area='dilema', k='do_menino', dados=dict(de=d), passo='dilema')); assert com(E, f'responde {xid} a')[0]; D['x'] = visita(E, 'comprador', quem=o, total=600)
    # a lista cobre todo comando que existe
    ha = {f'casa {c}' for c in (*O._CASA_C, *O._DO_LEGADO, 'vende', 'guarda', 'retira')} | set(O._DA_MARCA) | {'ver', 'casa', 'responde'}; feitos = {' '.join(c.split()[:2 if c.startswith('casa ') else 1]) for c in COMANDOS}
    if ha - feitos: ruins.append(('comando sem linha', ha - feitos))
    for modo in ELE:
        for c in COMANDOS:
            n += 1; f = Fica(E, modo, EU, ELE); base = None
            if modo in VALE.get(c, ((), ''))[0] and VALE[c][1] != VE: base = pickle.dumps(E)      # o que vale mexe no mundo: noutra cópia
            F = novo(base) if base else E
            try: ok, t = com(F, c.format(**D))
            except Exception as e: ok, t = None, f'{type(e).__name__}: {e}'
            if base is None and (ok is None or ok != (modo in VALE.get(c, ((), ''))[0]) or f.mudou() or len(t) < 25): ruins.append((modo, c, ok, 'mudou' if f.mudou() else '', t[:130]))
            if base and (ok is None or not ok and not re.search(r'[a-zç]{4}', t)): ruins.append((modo, c, ok, t[:130]))
            f.tira()
    meta('M1', not ruins, f'{len(COMANDOS)} comandos × {len(ELE)} estados dele = {n} casas: recusadas com frase, sem mudar nada, ou aceitas com o motivo em VALE; erradas {len(ruins)} {ruins[:5]}')


# comando que põe alguém em cena: (o texto, quem, os estados dessa pessoa em que vale assim mesmo, por quê)
SEM = {'casa solta {z} sim': (tuple(OUTRO)[:-1], 'manda-se dizer: quando voltar, já não é da casa, e a tela o diz'), 'casa testa livro {o}': (tuple(OUTRO)[:-1], 'deixa-se a quem está longe: a testemunha é que tem de estar ali'),
       'casa vende sim': (('noutro lugar',), 'o freguês vem de até 2 trechos buscar, como todo freguês do balcão'), 'casa filial {l} {d} sim': (('noutro lugar',), 'por carta, a quem já mora no lugar da casa de fora')}
COM_ALGUEM = {'casa posto {v} vigia': 'v', 'casa posto {v} vigia sim': 'v', 'casa solta {z} sim': 'z', 'casa licao {z} malho': 'z', 'casa porta {z} {l} sim': 'z', 'casa escola funda {v} paga tudo nada sim': 'v', 'casa filial {l} {d} sim': 'd', 'casa conta {d}': 'd', 'casa testa livro {o}': 'o', 'refaz {r}': 'd', 'casa vende {b} justo fiado={d}': 'd', 'casa vende sim': 'o', 'imitador olho {d} sim': 'd'}


def M1b():
    ruins = []; n = 0; E, L = cheio(); d, o, z = L[:3]; v = next(k for k in L[3:] if not O._serve_posto(E, k, 'vigia', EU)); a, b_, r = poe_peca(E, 1), poe_peca(E, 1), poe_peca(E, 1); D = dict(d=d, o=o, z=z, v=v, l=POVO(E), b=b_, r=r); hoje = E['relogio']['dia']
    assert com(E, f'casa vende {a} justo')[0] and com(E, 'casa conta guarda 20')[0]; x = O.ox(E, EU); x['fregues'] = [a, o, 9, hoje]; y = legado._esc(E, EU); y['L'][0]['sonho'] = 'porta'; y['fora'].append(dict(pid=L[-1], como='porta', viu={}, licoes=[]))
    ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x], ['item', r, 'dono', 'poe', d], ['item', r, 'dur', 'soma', -E['itens']['itens'][r]['dur'][0]], legado._esc_ef(E, y),
        ['mundo', 'oculto', 'oficina/imitador', 'poe', dict(pid=o, cidade=lid(E), cara='fome', fase=2, desde=1, prox=999, falsas=[], vistas=[], provas=[], soube=1)]); P(E).setdefault('lacos', {})[d] = 'parente'; [P(E, k).setdefault('maestria', {}).update(forja=4) for k in (z, v)]; b = pickle.dumps(E)
    for c, k in COM_ALGUEM.items():
        for modo in ('presente', *OUTRO):
            n += 1; F = novo(b); modo != 'presente' and OUTRO[modo](F, D[k]); c.split()[1] in ('posto', 'olho') and c.endswith('sim') and modo == 'presente' and com(F, c[:-4].format(**D)); vale = modo == 'presente' or modo in SEM.get(c, ((),))[0]; antes = pickle.dumps((F['gente'], F['itens'], F['relogio'])); ok, t = com(F, c.format(**D)); mudou = pickle.dumps((F['gente'], F['itens'], F['relogio'])) != antes
            if c == 'casa vende sim' and not ok or c != 'casa vende sim' and ok != vale or c == 'casa vende sim' and (bens(F) != bens(novo(b))) != vale or not vale and (bens(F) != bens(novo(b)) or mudou and modo != 'morto' and c != 'casa vende sim' or len(t) < 25): ruins.append((c, modo, ok, 'mudou' if mudou else '', t[:200]))
    F = novo(b); P(F, o)['lugar'] = POVO(F, 3); ok, t = com(F, 'casa vende sim'); (bens(F) != bens(novo(b)) or 'por perto' not in t) and ruins.append(('o freguês que se mudou para longe', t))
    meta('M1b', not ruins, f'{len(COM_ALGUEM)} comandos com outra pessoa × {len(OUTRO) + 1} estados dela = {n} casas; erradas {len(ruins)} {ruins[:6]}')


def portas(so=None):
    """cada porta aberta de verdade: (chave, o mundo, xid, quem bateu, a outra pessoa)"""
    E0, L = cheio(); d, o, z = L[:3]; x = O.ox(E0, EU); x['calado']['sino'] = True; ap(E0, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); b0 = pickle.dumps(E0)      # o sino barraria o ladrão
    def pronto(): E = novo(b0); ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); return E
    for k in M_.T.VOLTAS:
        if so and k not in so: continue
        E = pronto(); arma = k in ('inocente', 'juizo', 'bandeira'); it = itens.item('arma' if arma else 'escudo', 1, feito_por=EU, **(dict(familia='espada') if arma else dict(material='madeira')))
        if k in ('altar', 'no_prego'): it['onde'] = lid(E)
        else: it['dono'] = o if k == 'inocente' else d
        it['dur'][0] = 0 if k == 'quebrada' else it['dur'][1] - 6; antes = set(E['itens']['itens']); ap(E, ['item', 'nasce', it]); i = (set(E['itens']['itens']) - antes).pop()
        if k == 'a_venda': M_._ap(E, M_.fato_ef(E, i, 'tomada', lid(E), d, contra=o), '(segredo do Mestre) da prova')
        yield f'V {k}', E, q(M_.abre_porta, E, dict(area='volta', k=k, passo='volta_boa', dados=dict(iid=i, quem=d, eu=EU, outro=o, lid=lid(E), aprendiz=z, culpado=o))), d, {'aprendiz': z}.get(O.USA.get((k, 'a')), o)
    for k in M_.T.DILEMAS:
        if so and k not in so: continue
        E = pronto(); yield f'D {k}', E, q(M_.abre_porta, E, dict(area='dilema', k=k, dados=dict(de=d), passo='dilema')), d, None
    for k in T.VISITAS:
        if so and k not in so: continue
        E = pronto(); a = poe_peca(E, 1); poe_peca(E, 2); rico(E, d, 1200)
        yield f'P {k}', E, visita(E, k, quem=d, **dict(ladrao=dict(iid=a, salto=False), selo=dict(outro=o, taxa=9), recruta=dict(rapaz=z), curioso=dict(preco=30, pagina='liga/a'), fugido={}, comprador=dict(total=600), fumaca={})[k]), None if k == 'ladrao' else d, {'selo': o, 'recruta': z}.get(k)
    for tipo, s in [('passa', None), ('mede', None), ('nao', None)] + [('sonho', s) for s in legado.T.SONHOS if legado.T.SONHOS[s][1]]:
        if so and (s or tipo) not in so: continue
        E = pronto(); y = legado._esc(E, EU); y['L'][0].update(sonho=s or 'passar'); ap(E, legado._esc_ef(E, y), *[['pessoa', EU, 'carga.metal:2', 'soma', 1]])
        yield f'L {s or tipo}', E, q(legado.abre_porta, E, dict(dados=dict(pid=z, tipo='passa' if tipo == 'mede' else tipo, mede=tipo == 'mede'))), z, None


def bens(E): p = P(E); return p['moedas'], {b: n for b, n in p['carga'].items() if b != 'comida'}, sorted(i for i, x in E['itens']['itens'].items() if x.get('dono') == EU)
def aberta(E, xid): return any(r['xid'] == xid for r in O._abertas(E))
def lembra_mal(E, k): return sum(m['peso'] for m in P(E, k).get('memoria') or [] if m.get('de') == EU and m['peso'] < 0) if k else 0


def M2():
    ruins = []; n = 0; letras = 0
    for ch, E, xid, d, o in portas():
        if not xid: ruins.append((ch, 'não abriu', O.FALHAS[-1:])); continue
        cx = E['mundo']['caixa'][xid]; pad = cx['padrao']; onde = E['lugares'][lid(E)]['nome']; b = pickle.dumps(E); reg = next(r for r in O._abertas(E) if r['xid'] == xid); letras += len(cx['opcoes'])
        if 'recado' not in cx['motivo'] or 'preso' not in cx['motivo'] or estado.em(E, lid(E)) not in cx['motivo']: ruins.append((ch, 'o aviso não diz onde, o recado e o prazo', cx['motivo']))
        for l in cx['opcoes']:
            if (t := O._longe_da_porta(E, reg, l)): ruins.append((ch, l, 'com os dois ali, a presença barra', t))
        for modo in ELE:
            for l in cx['opcoes']:
                for via in ('comando', 'caixa'):
                    n += 1
                    if (modo, l) == ('noutro povoado', pad): continue      # vale por recado: medido abaixo
                    f = Fica(E, modo, EU, ELE)
                    try: ok, t = com(E, f'responde {xid} {l}') if via == 'comando' else (True, q(caixa.responde, E, xid, l))
                    except SystemExit as e: ok, t = False, str(e)
                    if ok and not (modo == 'morto' and via == 'caixa') or f.mudou() or not ok and (len(t) < 25 or modo == 'noutro povoado' and (onde not in t or 'recado' not in t)): ruins.append((ch, l, modo, via, ok, t[:140]))
                    f.tira()
        # a do silêncio, de outro povoado: por recado, e nada dele muda de mão
        F = novo(b); a = bens(F); P(F)['lugar'] = POVO(F); ok, t = com(F, f'responde {xid} {pad}')
        if not ok or 'por recado' not in t or bens(F) != a or aberta(F, xid) or estado.valida(F): ruins.append((ch, pad, 'por recado', ok, t[:140], bens(F) != a, estado.valida(F)[:1]))
        # o outro
        for papel, k in (('quem', d), ('outro', o)):
            if not k: continue
            for modo in OUTRO:
                for l in cx['opcoes']:
                    n += 1
                    if papel == 'outro' and not O.USA.get((reg['k'], l)) or papel == 'outro' and ch == 'V a_venda' and modo == 'morto' or papel == 'quem' and l == pad and modo in VOLTA_JA: continue
                    fecha = papel == 'quem' and modo not in VOLTA_JA
                    if fecha and l != 'a': continue      # a porta fecha igual para todas: uma basta
                    F = novo(b) if fecha or modo == 'morto' else E; f = Fica(F, modo, k, OUTRO); a = bens(F); m0 = lembra_mal(F, d); ok, t = com(F, f'responde {xid} {l if l in cx["opcoes"] else pad}')
                    if fecha and (not ok or 'ninguém leva a mal' not in t or bens(F) != a or aberta(F, xid) or lembra_mal(F, d) != m0) or not fecha and (ok or f.mudou() and modo != 'morto' or bens(F) != a or not aberta(F, xid) or P(E, k)['nome'] not in t): ruins.append((ch, l, papel, modo, ok, t[:140]))
                    if fecha and ch[0] == 'L' and modo not in ('morto',) and not any(a_.get({'passa': 'pronto', 'mede': 'mede', 'nao': 'nao_pede'}.get(ch[2:], 'pede')) for a_ in legado._esc(F, EU)['L']): ruins.append((ch, modo, 'o dia dele perdeu-se'))
                    if F is E: f.tira()
    meta('M2', not ruins and letras > 90, f'{letras} letras × os estados dele e do outro, pelo comando e pela caixa = {n} casas: recusada com frase, sem mudar nada; por recado só a do silêncio; quem se foi fecha a porta sem pena; erradas {len(ruins)} {ruins[:5]}')


def M3():
    ruins = []; n = 0
    for ch, E, xid, d, o in portas():
        cx = E['mundo']['caixa'][xid]; b = pickle.dumps(E); pad = cx['padrao']; outra = next((l for l in cx['opcoes'] if l != pad), None)
        def vence(F): ap(F, ['relogio', 6 * (cx['prazo'] + 1 - F['relogio']['dia'])]); q(caixa.virada, F); F['turno']['notas'] = []; r = q(O.resolve, F); return ' '.join(r)
        for modo in ('noutro povoado', 'na estrada', 'na mão de alguém', 'na cela'):
            for dita in (False, True):
                n += 1; F = novo(b); a = bens(F); poe(F, modo, EU, ELE)
                if dita: F['turno'].setdefault('respondidas', []).append(dict(caixa=xid, cod=outra, texto='x', opcao='x', n=1))
                t = vence(F)
                if aberta(F, xid) or bens(F) != a or O.FALHAS or dita and 'já não cabia' not in t: ruins.append((ch, modo, 'dita' if dita else 'silêncio', aberta(F, xid), bens(F) != a, O.FALHAS[-1:], t[:140])); O.FALHAS.clear()
        for modo in OUTRO if d else ():
            n += 1; F = novo(b); a = bens(F); m0 = lembra_mal(F, d); poe(F, modo, d, OUTRO); t = vence(F)
            if aberta(F, xid) or bens(F) != a or lembra_mal(F, d) != m0 or 'ninguém leva a mal' not in t: ruins.append((ch, 'quem bateu', modo, t[:140]))
    meta('M3', not ruins, f'{n} prazos vencidos (o silêncio e a letra dita no caderno, com ele ou com quem bateu ausente): vale o que a porta avisou, nada dele muda de mão, e a ausência do outro não pesa contra ninguém; errados {len(ruins)} {ruins[:5]}')


def M4():
    ruins = []; n = 0; E0, L = cheio(); d, o, z = L[:3]; casa_ = lid(E0); i = poe_peca(E0, 1); hoje = E0['relogio']['dia']; x = O.ox(E0, EU); x['vendida'] = d
    ap(E0, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); b = pickle.dumps(E0)
    CASOS = {'v:prego': (dict(iid=i, quem=d, n=20, lid=casa_), 20), 'c:parte': (dict(quem=d, n=50, falta=0), 50), 'p:paga': (dict(pid=d, n=150), 150)}
    LONGE3 = lambda E, k: P(E, k).update(lugar=POVO(E, 3)); LONGE4 = lambda E, k: P(E, k).update(lugar=POVO(E, 4))
    for k, (dados, prata) in CASOS.items():
        for quem, modos in (('ninguém', {'em casa': lambda E, k: None}), ('ele', {m: f for m, f in ELE.items() if m not in ('em luta aberta', 'morto')}), ('outro', {**OUTRO, 'a 3 trechos': LONGE3, 'a 4 trechos': LONGE4})):
            for modo, f in modos.items():
                n += 1; E = novo(b); ap(E, *O.vem_ef(E, hoje, k, dados)); antes = copy.deepcopy(P(E, d if quem == 'outro' else EU)); f(E, d if quem == 'outro' else EU); ja_ = set(estado.valida(E)); a = bens(E); lug = P(E, d)['lugar']; troca = lambda: bens(E) != a
                deve = quem == 'ninguém' or quem == 'outro' and modo in ('noutro lugar', 'a 3 trechos') or k == 'p:paga' and (quem, modo) == ('ele', 'noutro povoado')
                with Vigia() as v:
                    t = [q(O._vens, E)]; [t.append(q(O._vens, E)) for _ in range(2)]
                    if troca() != deve or len([y for y in t if y]) != (0 if modo == 'morto' and k != 'c:parte' or k == 'c:parte' and quem == 'outro' and modo not in ('noutro lugar', 'a 3 trechos', 'morto') else 1) and modo != 'morto': ruins.append((k, quem, modo, 'troca' if troca() else 'não troca', t))
                    if deve and quem == 'outro': ap(E, ['relogio', 6]); q(O._vens, E); P(E, d)['lugar'] == lug or ruins.append((k, modo, 'não voltou para casa', P(E, d)['lugar']))
                    if not deve and modo != 'morto':      # soltos antes do prazo, encontram-se; ou não, e acaba como a tela disse
                        c = pickle.dumps(E); p = d if quem == 'outro' else EU; P(E, p).clear(); P(E, p).update(antes); q(O._vens, E); troca() or ruins.append((k, quem, modo, 'juntos outra vez, não trocaram'))
                        E = novo(c); m0 = lembra_mal(E, d); ap(E, ['relogio', 6 * 40]); t = ' '.join(q(O._vens, E)); mal = lembra_mal(E, d) < m0; ainda = any(y[1] == k for y in (O.oc(E)['oficina/dilema'].get('vem') or []))
                        certo = dict([('v:prego', (mal == (quem == 'ele'), not ainda, 'fica com você' in t)), ('c:parte', (not mal, ainda == (quem == 'ele'), ('volta a ser sua' in t) == (quem == 'outro'))), ('p:paga', (not mal, ainda))])[k]
                        if not all(certo) or bens(E) != a: ruins.append((k, quem, modo, 'no fim da espera', certo, t[:160]))
                if v.ruins or set(estado.valida(E)) - ja_: ruins.append((k, quem, modo, v.ruins[:1], sorted(set(estado.valida(E)) - ja_)[:1]))
    meta('M4', not ruins, f'{n} encontros marcados × onde está cada um: só troca de mão com os dois juntos, diz-se uma vez, espera, e acaba como avisado; errados {len(ruins)} {ruins[:4]}')


def M5():
    ruins = []; n = 0; E0, L = cheio(); d, o, z = L[:3]; ids = [poe_peca(E0, 1), poe_peca(E0, 1)]; ap(E0, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); rico(E0, d, 400); rico(E0, o, 400)
    xid = q(M_.abre_porta, E0, dict(area='dilema', k='os_dois', dados=dict(de=d), passo='dilema')); ok, t = com(E0, f'responde {xid} a'); assert ok, t; reg = M_._aberto(E0); o = reg['outro']; b = pickle.dumps(E0)
    if 'também com você na estrada ou preso' not in t: ruins.append(('o aceite não diz que o prazo corre', t))
    E = novo(b); ok, t = com(E, f"entrega {' '.join(ids)} como=iguais assim")
    if not ok or [E['itens']['itens'][i]['dono'] for i in ids] != [d, o]: ruins.append(('os dois ali', ok, t))
    for papel, k in (('quem', d), ('outro', o)):
        for modo in OUTRO:
            n += 1; E = novo(b); poe(E, modo, k, OUTRO); a = bens(E); f = pickle.dumps(E['itens']); ok, t = com(E, f"entrega {' '.join(ids)} como=iguais assim")
            if modo == 'morto' and papel == 'quem': certo = ok and 'morreu' in t and not M_._aberto(E) and bens(E) == a
            elif modo == 'morto': certo = not ok and '1 peça' in t and com(E, f'entrega {ids[0]} como={next(iter(M_._bigorna(M_._aberto(E))))} assim')[0]      # morto o segundo, é uma arma só
            else: certo = not ok and P(E, k)['nome'] in t and pickle.dumps(E['itens']) == f and bens(E) == a
            if not certo: ruins.append((papel, modo, ok, t[:160]))
        for modo in OUTRO if papel == 'quem' else ():      # o prazo com quem pediu ausente
            n += 1; E = novo(b); m0 = lembra_mal(E, d); poe(E, modo, d, OUTRO); ap(E, ['relogio', 6 * 43]); ef = M_.dia(E); q(O._ap_mole, E, ef, 'x'); mal = lembra_mal(E, d) < m0
            if M_._aberto(E) or mal != (modo == 'noutro lugar'): ruins.append(('prazo', modo, mal))      # quem só mudou de vila continuava à espera, e a entrega recusada diz onde
    E = novo(b); P(E)['lugar'] = POVO(E); ok, t = com(E, 'entrega como=recusa')
    if not ok or 'recado' not in t or lembra_mal(E, d) >= 0: ruins.append(('recusa por recado', ok, t))
    meta('M5', not ruins, f'{n} entregas e prazos com alguém ausente: a peça só sai da mão com todos ali; errados {len(ruins)} {ruins[:4]}')


def M6():
    ruins = []; n = 0; real = portas; longe = None
    for k in ('salvou', 'dois_filhos', 'juizo', 'a_venda', 'selo', 'fugido', 'comprador'):
        E, L = cheio(); d, o, z = L[:3]; lon = POVO(E, 2); P(E, d)['lugar'] = lon; o in E['gente'] and k in ('dois_filhos', 'selo') and P(E, o).update(lugar=lon); ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); quem = [d] + ([o] if k in ('dois_filhos', 'selo') else [])
        if k in M_.T.VOLTAS:
            it = itens.item('escudo', 1, feito_por=EU, material='madeira'); it['dono'] = d; it['dur'][0] -= 6; antes = set(E['itens']['itens']); ap(E, ['item', 'nasce', it]); i = (set(E['itens']['itens']) - antes).pop()
            xid = q(M_.abre_porta, E, dict(area='volta', k=k, passo='volta_boa', dados=dict(iid=i, quem=d, eu=EU, outro=o, lid=lid(E), aprendiz=z, culpado=o)))
        else: rico(E, d, 1200); xid = visita(E, k, quem=d, **dict(selo=dict(outro=o, taxa=9), fugido={}, comprador=dict(total=600))[k])
        if any(P(E, y)['lugar'] != lid(E) for y in quem): ruins.append((k, 'não veio')); continue
        b = pickle.dumps(E)
        for jeito in ('responde', 'vence', 'morre um', 'cativo'):
            n += 1; E = novo(b)
            if jeito == 'responde': ok, t = com(E, f'responde {xid} b'); ok or ruins.append((k, t))
            elif jeito == 'vence': ap(E, ['relogio', 6 * 15]); q(caixa.virada, E); q(O.resolve, E)
            else: ap(E, ['pessoa', d, 'estado', 'poe', 'morto']) if jeito == 'morre um' else poe(E, 'na mão de alguém', d, OUTRO); q(O.resolve, E); P(E, d)['marca'].pop('cativo', None)
            aberta(E, xid) and ruins.append((k, jeito, 'segue aberta')); ap(E, ['relogio', 6 * 20]); [q(O._vens, E) for _ in range(2)]
            if (r := [y for y in quem if P(E, y)['estado'] == 'vivo' and P(E, y)['lugar'] != lon]) or estado.valida(E): ruins.append((k, jeito, 'não voltou', r, estado.valida(E)[:1]))
    meta('M6', not ruins, f'{n} portas de quem mora a 2 trechos: vem de verdade, e volta para casa de todo jeito; erradas {len(ruins)} {ruins[:4]}')


def M7():
    ruins = []; E, L = cheio(); d = L[0]; x = O.ox(E, EU); x['vendida'] = d; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); ok, t = com(E, 'ver'); nm = P(E, d)['nome']
    if 'A casa pede' in t or 'Subir (' in t or 'casa canto ' in t or f'A CASA É DE {nm.upper()}' not in t or 'Com você ficam' not in t: ruins.append(('a tela', t[:400]))
    for c in ('casa sobe sim', 'casa canto patio sim', f'casa filial {POVO(E)} {L[1]} sim'):
        ok, t = com(E, c); (ok or nm not in t) and ruins.append((c, t))
    b = pickle.dumps(E)
    for jeito in ('comando', 'virada', 'paga', 'gancho'):
        E = novo(b); E['turno']['notas'] = []; ap(E, ['pessoa', d, 'estado', 'poe', 'morto'])
        if jeito == 'comando': t = com(E, 'casa')[1]
        elif jeito == 'virada': dia(E); t = ' '.join(E['turno']['notas'])
        elif jeito == 'paga': ap(E, ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia']]); q(O.paga_semana, E); t = ' '.join(E['turno']['notas'])
        else: t = ' '.join(q(O._morte, E, d))
        if (O.ox(E, EU) or {}).get('vendida') or t.count('volta a ser sua') != 1 or nm not in t: ruins.append((jeito, (O.ox(E, EU) or {}).get('vendida'), t[:300]))
    E = novo(b); a = poe_peca(E, 1); com(E, f'casa vende {a} justo'); P(E)['lugar'] = POVO(E); ok, t = com(E, f'casa tira {a}'); (ok or 'na casa' not in t) and ruins.append(('casa tira de longe', t))
    i = poe_peca(E, 2); t = com(E, 'marca')[1]; f"{E['itens']['itens'][i]['nome']} [{i}]" in t or ruins.append(('marca sem categoria', t[:300]))
    meta('M7', not ruins, f'a casa vendida: a tela, a morte de quem comprou por quatro caminhos, `casa tira` de longe, e a peça com a categoria em `marca`; errados {len(ruins)} {ruins[:3]}')


CARGA = lambda E: {b: n for b, n in P(E)['carga'].items() if b != 'comida'}
def virando():
    """a casa em que tudo corre sozinho: a requisição, o malho, o oficial, o balcão e a escola"""
    E, L = cheio(); d, o, z = L[:3]; of = L[3]; P(E, of).setdefault('maestria', {})['forja'] = 4; senta(E, of, 'oficial'); y = legado._esc(E, EU); y['L'][0].update(licoes=['malho'], dia=E['relogio']['dia'], sonho='ficar')
    prof = L[-1]; y['casa'] = dict(lid=lid(E), prof=prof, leis=dict(entra='precisa', ensina='tudo', jura='nada'), turma=E['relogio']['dia'], alunos=[L[-2], L[-3]], formados=0); ap(E, legado._esc_ef(E, y), ['pessoa', EU, 'moedas', 'soma', 0],
        ['mundo', 'oculto', 'oficina/vento', 'poe', {lid(E): dict(k='requisicao', dia=E['relogio']['dia'], ate=E['relogio']['dia'] + 56, o='espada')}]); a, m = poe_peca(E, 1), poe_peca(E, 2); assert com(E, f'casa vende {a} justo')[0]; return E, d, of, prof, a, m


def M8():
    ruins = []; E, d, of, prof, a, m = virando(); b = pickle.dumps(E); fez = {}
    for modo in ('em casa', *(k for k in ELE if k != 'morto')):
        E = novo(b); modo != 'em casa' and ELE[modo](E, EU); casa_ = O._lid(E, EU); c0 = CARGA(E); ha = set(E['itens']['itens']); falas = []
        for i in range(35):
            E['turno']['notas'] = []; dia(E); falas += [str(x) for x in E['turno']['notas']]
            if modo in ('em casa', 'em luta aberta'): continue
            if CARGA(E) != c0: ruins.append((modo, i, 'a carga mudou de longe', {k: (c0.get(k), CARGA(E).get(k)) for k in {**c0, **CARGA(E)} if c0.get(k) != CARGA(E).get(k)})); break
            for k, it in E['itens']['itens'].items():
                if k not in ha and it.get('dono') == EU and O.onde_esta(E, EU, k) != casa_: ruins.append((modo, i, 'peça nova na mão dele, longe', k)); break
        t = ' | '.join(falas); novas = [k for k, it in E['itens']['itens'].items() if k not in ha and it.get('dono') == EU]; fez[modo] = len(novas)
        if len(estado.valida(E)) > (modo in ('na caça', 'na masmorra')) or E['itens']['itens'][m]['dono'] != EU: ruins.append((modo, estado.valida(E)[:1], 'a peça da mão'))
        if modo == 'em casa':
            if CARGA(E) == c0 or 'não esperou resposta' not in t or 'da sua carga' not in t: ruins.append((modo, 'a prova não mede: nada correu', t[:300]))
        elif modo != 'em luta aberta':
            if t.count('não bate peça enquanto você está longe') != 1 or t.count('veio buscar metal') != 1: ruins.append((modo, 'o que espera diz-se uma vez', t.count('não bate peça'), t.count('veio buscar metal')))
            P(E)['marca'] = {k: v for k, v in P(E)['marca'].items() if k not in ('viagem', 'caca', 'masmorra', 'cativo', 'detido')}; P(E)['lugar'] = casa_; E['turno']['notas'] = []; falas = []; guar = [i for i, v in O.ox(E, EU)['parede'].items() if v[0] == 'guarda']; c1 = CARGA(E)
            for i in range(7): dia(E); falas += [str(x) for x in E['turno']['notas']]; E['turno']['notas'] = []
            t = ' | '.join(falas)
            if 'soube que você voltou' not in t or 'não esperou resposta' in t or any(i in O.ox(E, EU)['parede'] for i in guar) or CARGA(E).get('metal:0', 0) != c1.get('metal:0', 0) - 2 or guar and 'volta à sua mão' not in t: ruins.append((modo, 'a volta', guar, c1, CARGA(E), t[:400]))
    # a escola: mestre fora = turma parada, pão que não se cobra, e a tela
    for modo in OUTRO:
        E = novo(b); OUTRO[modo](E, prof); E['turno']['notas'] = []; [dia(E) for _ in range(9)]; t = ' '.join(map(str, E['turno']['notas'])); s = com(E, 'casa escola')[1]
        if 'de pão para' in t or 'a turma para' not in t or 'PARADA' not in s: ruins.append(('escola', modo, t[:200], s[:200]))
        if modo == 'na cela':
            t0 = legado._esc(E, EU)['casa']['turma']; P(E, prof)['marca'].pop('detido'); dia(E); legado._esc(E, EU)['casa']['turma'] > t0 or ruins.append(('escola', 'a turma não andou os dias parados'))
    meta('M8', not ruins and fez['em casa'] >= 2, f'{len(fez)} estados dele × 35 dias: com ele fora, nem a carga nem a mão mudam, o que a casa fez fica nela ({fez}), e volta com ele; {len(OUTRO)} estados do mestre da escola; errados {len(ruins)} {ruins[:4]}')


def M9():
    import ato, mercado, itens as I, quedas; ruins = []; n = 0; E, L = cheio(); d, o, z = L[:3]; a, g, c = poe_peca(E, 1), poe_peca(E, 1), poe_peca(E, 1); assert com(E, f'casa vende {a} justo')[0] and com(E, f'casa guarda {c}')[0]
    x = O.ox(E, EU); x['parede'][g] = ['guarda', E['relogio']['dia']]; ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); ap(E, *[['item', i, 'dur', 'soma', -3] for i in (a, g, c)]); ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(M_.abre_porta, E, dict(area='dilema', k='do_menino', dados=dict(de=d), passo='dilema')); assert xid and com(E, f'responde {xid} a')[0]
    USOS = {'vestir': lambda E, i: q(ato.vestir, E, EU, i), 'loja': lambda E, i: q(mercado.vender_peca, E, EU, i, True), 'dar': lambda E, i: q(__import__('unica_gente').vendavel, E, EU, i, d), 'sinal': lambda E, i: q(O.comando, E, ['sinal', i, 'tira']), 'olha': lambda E, i: q(O.comando, E, ['olha', i]),
            'entrega': lambda E, i: q(O.comando, E, ['entrega', i, 'como=faca']), 'cuida': lambda E, i: q(O.comando, E, ['casa', 'cuida', i])}
    b = pickle.dumps(E); casa_ = E['lugares'][lid(E)]['nome']
    for i, onde in ((a, 'parede'), (g, 'guarda'), (c, 'arca')):
        for nome, usa in USOS.items():
            n += 1; F = novo(b); P(F)['lugar'] = P(F, d)['lugar'] = POVO(F); antes = pickle.dumps((F['gente'], F['itens']))
            try: t = str(usa(F, i)); ok = True
            except SystemExit as e: t = str(e.code); ok = False
            if ok or not (onde == 'arca' and nome in ('vestir', 'loja')) and onde not in t or onde != 'arca' and casa_ not in t or pickle.dumps((F['gente'], F['itens'])) != antes or 'Nada mudou' not in t and nome not in ('loja', 'dar') and onde != 'arca': ruins.append((onde, nome, ok, t[:160]))
        if onde == 'arca': continue      # no Livro, a da arca não é de ninguém: a loja, o conserto e quem o prende nem a veem
        F = novo(b); it = F['itens']['itens'][i]; aqui = bool(estado._presa(F, it)); P(F)['lugar'] = POVO(F); la = bool(estado._presa(F, it)); (not la or aqui) and ruins.append((onde, 'quem o prende leva', aqui, la))
        G_ = __import__('ganchos').primeiro('obra.recusa', F, EU, dict(iid=i, tipo='conserto')); (not G_ or onde not in G_) and ruins.append((onde, 'conserto', G_))
    # em casa: sai da parede na hora
    for nome in ('vestir', 'loja'):
        F = novo(b); F['turno']['notas'] = []
        try: USOS[nome](F, a)
        except SystemExit as e: ruins.append(('em casa', nome, str(e))); continue
        if a in P(F)['marca']['oficina_x']['parede'] or a in com(F, 'ver')[1].split('À porta')[0]: ruins.append(('em casa', nome, 'segue na parede'))
    # a guarda volta à mão ao chegar, também a da casa perdida
    F = novo(b); casa0 = lid(F); P(F)['lugar'] = POVO(F); ap(F, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); q(O._perdeu, F, EU, casa0, 'calote'); t = ' '.join(map(str, F['turno'].get('notas') or []))
    try: USOS['vestir'](F, a); ruins.append(('casa perdida', 'veste de longe'))
    except SystemExit as e: casa_ in str(e) or ruins.append(('casa perdida', str(e)))
    P(F)['lugar'] = casa0; r = q(O._chega, F, EU); (not any('volta à sua mão' in y for y in r) or O.fora_da_mao(F, EU, a) or O.fora_da_mao(F, EU, g)) and ruins.append(('casa perdida', 'a volta', r, t[:200]))
    # os leves
    F = novo(b); x = O.ox(F, EU); x['vendida'] = d; ap(F, ['pessoa', EU, 'marca.oficina_x', 'poe', x]); ok, t = com(F, 'casa desce sim'); (ok or P(F, d)['nome'] not in t) and ruins.append(('desce vendida', t))
    F = novo(b); ap(F, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = visita(F, 'comprador', quem=o, total=600); t1 = com(F, 'ver')[1]; P(F)['lugar'] = POVO(F); t2 = com(F, 'ver')[1]; pad = F['mundo']['caixa'][xid]['padrao']
    porta = [y for y in t2.split('\n') if y.startswith('À porta')]; (f'À porta, {estado.em(F, casa0)}' not in t1 or not porta or 'só vale, por recado' not in porta[0] or porta[0].count(') ') > 2) and ruins.append(('a porta de longe', porta, t1[-200:]))
    F = novo(b); P(F).update(fama=0); t = com(F, 'casa publica')[1]; ('fama igual' in t or 'nada hoje' not in t) and ruins.append(('a fama', t[-400:]))
    F = novo(b); ELE['na masmorra'](F, EU); t = com(F, 'casa publica preco esconder')[1]; ('obra' in t or 'Nada mudou' not in t) and ruins.append(('na masmorra', t))
    for k in M_.T.DILEMAS: (p := M_._pedem(dict(k=k))); ', Raro' in p and ruins.append(('categoria', p))
    # quem saiu no meio do trabalho foi ele
    for c, quer in ((f'casa licao {z} malho', 'aqui'), ('casa publica poco sim', 'aqui')):
        for modo in ('noutro povoado', 'na cela'):
            F = novo(b); real = estado.aplica; feito = [0]
            def leva(E_, *k, **kk):
                r = real(E_, *k, **kk)
                if any(y[0] == 'relogio' for y in (k[1] if len(k) > 1 else kk.get('ef') or ()) if y) and not feito[0]: feito[0] = 1; ELE[modo](E_, EU)
                return r
            estado.aplica = leva
            try: ok, t = com(F, c)
            finally: estado.aplica = real
            if not feito[0] or 'você' not in t or P(F, z)['nome'] + ' já não' in t: ruins.append((c, modo, feito, t[:250]))
    meta('M9', not ruins, f'3 lugares da casa × {len(USOS)} usos de longe = {n} casas, mais quem prende e o conserto; em casa sai na hora; a casa perdida; e os leves; errados {len(ruins)} {ruins[:5]}')


TODAS = dict(M1=M1, M1b=M1b, M2=M2, M3=M3, M4=M4, M5=M5, M6=M6, M7=M7, M8=M8, M9=M9)
if __name__ == '__main__':
    t0 = time.process_time()
    for k in [a for a in sys.argv[1:] if a in TODAS] or TODAS:
        t1 = time.process_time()
        try: TODAS[k]()
        except Exception: meta(k, False, 'rebentou: ' + traceback.format_exc()[-1500:])
        if '-v' in sys.argv: print('     ', k, round(time.process_time() - t1, 1), 's')
    print(f'{len(ERROS)} falha(s); {time.process_time() - t0:.0f} s' + (f': {ERROS}' if ERROS else '')); sys.exit(bool(ERROS))
