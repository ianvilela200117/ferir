#!/usr/bin/env python3
"""provas_casa_letras.py — A ETAPA DA VARIEDADE, área 16: O QUE A PORTA DIZ É O QUE A LETRA FAZ. Cada letra é respondida de verdade, e o mundo de antes é comparado com o de depois.      (variedade)

As metas, escritas ANTES de rodar:
  P6 A TABELA: toda resposta de volta, dilema e visita, uma a uma: o que a porta promete, o que custa e o que muda são os da tabela LETRAS, e todo custo está escrito antes de responder.
  P7 A PORTA DIZ O QUE TIRA: para toda letra de volta, dilema, visita, do dia em que o aprendiz passa, dos sonhos, do "não" e do calar, e para toda palavra da bigorna, mede-se o save inteiro antes e depois, com os dados no pior
     e no melhor, cumprindo e largando, e cobra-se o que ficou marcado, até o prazo. Cada perda (prata, matéria, blocos, peça, gente, fama, quem leva a mal, a praça, canto) está no texto da porta; a peça dele, pelo nome;
     o que tem chance, dito como chance; nada se ameaça que não aconteça; e mudança que a prova não sabe o que é derruba-a. A prova não lê a tabela do autor: lê o save.
  P8 A PEÇA QUE SAI: com uma Comum e uma Épica guardadas, o recrutador e o curioso só levam a que a porta nomeou; o curioso que volta abre a porta do ladrão, com as três letras; mudada a peça de lugar, nenhuma outra sai no lugar dela.
  P9 RECUSAR NÃO É PIOR DO QUE CALAR: em cada dilema, quem pediu leva a mal igual pelas duas; e a recusa do trabalho sujo não faz dele careiro.
Nada é gravado no save. Uso: python3 provas_casa_letras.py [P6 ...] [-v]      ·      tabela: mede tudo outra vez e imprime a tabela LETRAS
"""
import collections, itertools, math, pickle, re, sys, time, traceback
import provas_oficina_viva as V
from provas_oficina_viva import EU, O, T, Vigia, ap, carrega_, casa, com, dia, estado, folga, lid, mundo, poe_peca, prata, q, rico, senta
from provas_casa_portas import muda_x, notas, visita
import legado, marca_viva, teste
ERROS = V.ERROS; meta = V.meta; T0 = time.process_time()


# ---------- a tabela das letras: o que cada resposta promete, custa e muda ----------
def _quem(k, q, o): return 'dele' if k == EU else 'de quem' if k == q else 'do outro' if k and k == o else 'de ninguém' if not k else 'de outra pessoa'
def mede(a, E, q=None, o=None, porta=False):
    """(o que custou, o que mudou) entre a foto `a` e o mundo: duas listas de palavras. A passagem do tempo não entra: só o que uma resposta pode mexer"""
    b = foto(E); custa, muda = set(), set(); n = b['agora'] - a['agora']; W = lambda k: _quem(k, q, o)
    if n: custa.add(f'{n} blocos')
    elif b['sono'] != a['sono']: custa.add(f"sono {b['sono'] - a['sono']:+d}")
    for k in a['carga'].keys() | b['carga'].keys():
        n = b['carga'].get(k, 0) - a['carga'].get(k, 0)
        if n < 0: custa.add('prata' if k == 'prata' else f'{-n} {k}')
        if n > 0: muda.add('prata+' if k == 'prata' else f'{n} {k}')
    for k in ('fama', 'treino', 'viu'):
        if a[k] != b[k]: muda.add('a casa viu' if k == 'viu' else k if k == 'treino' else f'fama{b[k] - a[k]:+d}')
    for i in a['itens'].keys() | b['itens'].keys():
        x, y = a['itens'].get(i), b['itens'].get(i)
        if x == y: continue
        if not y: muda.add('a peça some'); continue
        if not x: muda.add('nasce peça ' + W(y[0])); continue
        if x[0] != y[0]: (custa if x[0] == EU else muda).add('a peça fica ' + W(y[0]))
        if x[1] != y[1] and not y[2]: muda.add('a peça sai da loja' if x[1] else 'a peça vai à loja')
        if x[2] != y[2]: muda.add('a peça fica no chão')
        if x[3] != y[3]: muda.add('a peça fica inteira' if y[3] == y[4] else 'a peça piora' if y[3] < x[3] else 'a peça melhora')
        if x[5] != y[5]: muda.add('a maldição dorme')
    for k in a['gente']:
        x, y = a['gente'][k], b['gente'][k]
        if x[0] != y[0]: e = sum(p for *_, p in y[0] if (*_, p) not in x[0]); muda.add(f"memória {W(k)}{'+' if e > 0 else '-' if e < 0 else '='}")
        if x[1] != y[1]: muda.add(f"prata {W(k)}{'+' if y[1] > x[1] else '-'}")
        if x[2] != y[2]: muda.add(f'treino {W(k)}')
        if x[3] != y[3]: muda.add(f'bens {W(k)}')
        if x[4] != y[4]: muda.add(f'fora: {W(k)}')
        if x[5] != y[5]: muda.add(f'caderno {W(k)}')
        if x[6] != y[6]: muda.add(f'da casa: {W(k)}')
    for w in a['diz'].keys() | b['diz'].keys():
        if a['diz'].get(w, 0) != b['diz'].get(w, 0): muda.add(f"dizer {w}{'+' if b['diz'].get(w, 0) > a['diz'].get(w, 0) else '-'}")
    for v in b['vem']:
        if v not in a['vem']: n = v[0] - b['dia']; muda.add(f"chega {v[1]} em {n if n < 7 else 7 * math.ceil(n / 7)}")
    if a['aberto'] != b['aberto'] and b['aberto']: muda.add('aceito')
    if porta and a['portas'] and b['portas'] == a['portas'] and b['dia'] == a['dia']: muda.add('a porta continua aberta')
    for i in b['peca']:
        for c in b['peca'][i]:
            if (a['peca'].get(i) or {}).get(c) != b['peca'][i][c]: muda.add(f'peça.{c}')
    for c in b['casa']:
        if a['casa'].get(c) != b['casa'][c]: muda.add(f'casa.{c}')
    if b['dia'] != a['dia']: muda = {x for x in muda if 'de outra pessoa' not in x and x != 'nasce peça de ninguém'}      # o trabalho atravessou a noite: a vida dos outros não é desta resposta
    return sorted(custa), sorted(muda)
def _praca(E):
    """o que se diz dele em todas as praças, somado"""
    diz = collections.Counter()
    for k, v in E['mundo']['oculto'].items():
        if k.startswith('oficina/praca/'): diz.update((v or {}).get('diz') or {})
    return diz
def foto(E):
    p = E['gente'][EU]; oc = E['mundo']['oculto']; diz = _praca(E)
    D = oc.get('oficina/dilema') or {}; R = Vigia.registros(E); cop = lambda x: pickle.loads(pickle.dumps(x))
    return cop(dict(agora=estado.agora(E), dia=E['relogio']['dia'], carga={**{k: v for k, v in p['carga'].items() if k != 'comida'}, 'prata': p['moedas']}, fama=p.get('fama') or 0, treino=(p.get('treino') or {}).get('forja'), viu=oc.get('oficina/viu/eu'), portas=sum(c.get('fim') is None for c in (E['mundo'].get('caixa') or {}).values()), sono=p.get('sono') or 0,
        itens={i: (it.get('dono'), it.get('onde'), it.get('solto'), it['dur'][0], it['dur'][1], it.get('maldita')) for i, it in E['itens']['itens'].items() if it.get('dur')},
        gente={k: ([(m['dia'], m['o_que'], m['peso']) for m in g.get('memoria') or [] if m.get('de') == EU], g['moedas'], (g.get('treino') or {}).get('forja'), {b: n for b, n in (g.get('carga') or {}).items() if b != 'comida'}, (g.get('marca') or {}).get('some'), (g.get('marca') or {}).get('caderno'), R.get(k)) for k, g in E['gente'].items() if k != EU},
        diz=dict(diz), vem=D.get('vem') or [], aberto=(D.get('aberto') or {}).get('letra'), peca={k: {c: v.get(c) for c in ('costura', 'sinal', 'nao_mata', 'so_ferro', 'fatos')} for k, v in oc.items() if k.startswith('peca/') and isinstance(v, dict)},
        casa={c: v for c, v in (O.ox(E, EU) or {}).items() if c in ('calado', 'lacre', 'vendida', 'selo_nao', 'comprador_dia', 'parede')}))


class Sorte:
    """os dados da área forçados: 'baixo' (tudo o que tem chance acontece) ou 'alto' (nada acontece); None: os de sempre. Só o `random()` das chaves `oficina|`; escolher entre pessoas segue como é"""
    def __init__(s, modo): s.modo = modo
    def __enter__(s):
        s.real = estado.sorte; v = {'baixo': 0.0, 'alto': 1 - 1e-9}.get(s.modo)
        def sorte(E, chave, *a, **k):
            r = s.real(E, chave, *a, **k)
            if v is not None and str(chave).startswith('oficina|'): r.random = lambda: v
            return r
        s.partes, s.um = teste.rola_partes, teste.rola
        def partes(E, *a, quem=None, **k): r = s.partes(E, *a, quem=quem, **k); return dict(r, total=0 if s.modo == 'baixo' else 9999) if v is not None and quem == EU else r      # a prova de ferro: no pior, ele perde
        def um(E, *a, **k): r = s.um(E, *a, **k); return dict(r, passou=s.modo == 'baixo') if v is not None else r
        estado.sorte, teste.rola_partes, teste.rola = sorte, partes, um; return s
    def __exit__(s, *a): estado.sorte, teste.rola_partes, teste.rola = s.real, s.partes, s.um


def cenas(h=0, motivo=None, pobre=False, fama=0, selo=0, so=None):
    """cada letra de cada volta, dilema e visita, respondida de verdade: (chave, o texto que a porta mostrou, o que vale por escrito quando se responde, o mundo de antes, o de depois, quem, o outro, a tela)"""
    import itens, oficio
    M_ = marca_viva; TM = M_.T; D = mundo(); casa(D, 4, ('balcao', 'brasa_velha'), bolsa=1500); carrega_(D, 20); P = O._adultos(D, lid(D), 0); [rico(D, k, 300) for k in P[:3]]; d, o, z = P[:3]
    if fama: ap(D, ['pessoa', EU, 'fama', 'soma', fama], *marca_viva.dizer_ef(D, lid(D), 'da_gente', 3))      # o que se pode perder tem de haver
    if pobre: ap(D, ['pessoa', d, 'papel', 'poe', 'lavrador'])
    ap(D, ['pessoa', EU, 'marca.caderno', 'poe', {'liga/a': {'t': 'a liga clara', 'd': 1}}], ['pessoa', EU, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'marca.oficina_paga', 'poe', 60]); senta(D, z, 'aprendiz'); ap(D, ['relogio', h]) if h else None; D['turno']['notas'] = []; base = pickle.dumps(D)
    def novo(b=base): E = pickle.loads(b); estado.da_etapa_registra(E); return E
    for k in [k for k in TM.VOLTAS if not so or k in so]:
        E = novo(); arma = k in ('inocente', 'juizo', 'bandeira'); it = itens.item('arma' if arma else 'escudo', 1, feito_por=EU, **(dict(familia='espada') if arma else dict(material='madeira')))
        if k in ('altar', 'no_prego'): it['onde'] = lid(E)
        else: it['dono'] = o if k == 'inocente' else d
        if k == 'sem_sono': it['maldita'] = dict(nome='fria', cat=1, tipo='marca', condicao=dict(tipo='matar'))
        it['dur'][0] = 0 if k == 'quebrada' else it['dur'][1] - 6; antes = set(E['itens']['itens']); ap(E, ['item', 'nasce', it]); i = (set(E['itens']['itens']) - antes).pop()
        if k == 'a_venda': M_._ap(E, M_.fato_ef(E, i, 'tomada', lid(E), d, contra=o), '(segredo do Mestre) da prova')
        ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(M_.abre_porta, E, dict(area='volta', k=k, passo='volta_boa', dados=dict(iid=i, quem=d, eu=EU, outro=o, lid=lid(E), aprendiz=z, culpado=o))); assert xid, (k, 'a porta não abriu', O.FALHAS)
        op = E['mundo']['caixa'][xid]['opcoes']; reg = dict(O._aberta(E, 'volta'), motivo_=motivo or 'uso'); b = pickle.dumps(E)
        for l in op: E = novo(b); r = q(M_.resolve, E, 'volta', dict(reg), l); yield f'V {k} {l}', op[l], op[l], b, E, d, o, ' '.join(r)
    for k in TM.DILEMAS:
        E = novo(); ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(M_.abre_porta, E, dict(area='dilema', k=k, dados=dict(de=d), passo='dilema')); op = E['mundo']['caixa'][xid]['opcoes']; b = pickle.dumps(E)
        for l in op:
            E = novo(b); ok, t = com(E, f'responde {xid} {l}'); assert ok, (k, l, t); reg = M_._aberto(E); aceito = pickle.dumps(E); yield f'D {k} {l}', op[l], op[l], b, E, d, o, t
            if not reg: continue
            E = novo(aceito); folga(E); q_ = TM.DILEMAS[k]; ids = [poe_peca(E, q_['peca'][1], q_['peca'][0][0], q_.get('familia') or 'espada') for _ in range(M_._quantas(reg))] if q_.get('peca') else []; b2 = pickle.dumps(E)
            for w, txt in list(M_._bigorna(reg).items()) + [('recusa', '')]:
                E = novo(b2); ok, t2 = com(E, ' '.join(['entrega'] + (ids if w != 'recusa' else []) + [f'como={w}'] + (['assim'] if w != 'recusa' else []))); assert ok, (k, l, w, t2)
                dito = re.search(rf'como={w} \((.*?)\)(?:;|\.|$)', t)      # o que o aceite pôs na tela desta palavra
                yield f'E {k} {l} {w}', dito[1] if dito else '', op[l] + ' · ' + (dito[1] if dito else ''), b2, E, d, o, t2
    for k in [k for k in T.VISITAS if not so or k in so]:
        E = novo(); a_ = poe_peca(E, 1); poe_peca(E, 2); rico(E, d, 1200); dados = dict(ladrao=dict(iid=a_, salto=False), selo=dict(outro=o, taxa=9), recruta=dict(rapaz=z), curioso=dict(preco=30, pagina='liga/a'), fugido={}, comprador=dict(total=600), fumaca={})[k]; muda_x(E, selo_nao=selo) if selo else None; xid = visita(E, k, quem=d, **dados); op = E['mundo']['caixa'][xid]['opcoes']; b = pickle.dumps(E)
        for l in op: E = novo(b); ok, t = com(E, f'responde {xid} {l}'); assert ok, (k, l, t); yield f'P {k} {l}', op[l], op[l], b, E, d, o, t


def letras(h=0):
    """(chave, o texto da porta, tudo o que ela disse, o que custou, o que mudou, a tela), e o que chega dias depois da entrega"""
    for ch, txt, dito, b, E, d, o, t in cenas(h):
        if ch.endswith(' recusa'): continue
        A = pickle.loads(b); yield (ch, txt, dito) + mede(foto(A), E, d, o, porta=ch[0] == 'D') + (t,)
        if ch[0] != 'E': continue
        for v in [v for v in O.oc(E)['oficina/dilema']['vem'] if v[1].startswith('d:')]: a = foto(E); ef, L = marca_viva.vem(E, v[1], v[2]); marca_viva._ap(E, ef, '(segredo do Mestre) da prova'); yield (ch + ' depois', '', '') + mede(a, E, d, o) + (' '.join(L),)


def P6():
    """a tabela diz, por letra, o que custa e o que muda; o texto da porta diz o que promete e o que custa"""
    ruins = []; vistas = set(); tab = dict(marca_viva.T.LETRAS, **T.LETRAS)
    for ch, txt, dito, custa, muda, tela in letras():
        vistas.add(ch); y = tab.get(ch)
        if not y: ruins.append((ch, 'fora da tabela')); continue
        if (custa, muda) not in [(sorted(filter(None, c.split(', '))), sorted(filter(None, m.split(', ')))) for c, m in y[1:]]: ruins.append((ch, 'custa', custa, 'muda', muda))
        if ' depois' in ch: continue
        base_ = re.sub(r'\d+', '#', txt)
        if base_ != re.sub(r'\d+', '#', y[0]): ruins.append((ch, 'promete', txt, y[0]))
        for c in custa:      # cada custo está escrito na porta
            n, _, oq = c.partition(' ')
            certo = 'prata' in dito or 'preço' in dito if c == 'prata' else f'{n} bloco' in dito if oq == 'blocos' else True if c.startswith('a peça') else c in dito if n == 'sono' else f'{n} de {estado.nome_bem(oq)}' in dito
            if not certo: ruins.append((ch, 'o custo não está na porta', c, dito))
        if 'prata' in custa and not re.search(r'\d+ de prata', tela): ruins.append((ch, 'a tela não diz a prata', tela))
    ruins += [(ch, 'está na tabela e não acontece') for ch in tab if ch not in vistas]
    soltos = [k for k, v in marca_viva.T.DILEMAS.items() if sum(l in v for l in 'abc') < 2] + [k for k, v in marca_viva.T.VOLTAS.items() if sum(l in v for l in 'abc') < 2]
    meta('P6', not ruins and not soltos and len(vistas) > 150 and not O.FALHAS, f'{len(vistas)} respostas de voltas, dilemas e visitas, uma a uma: o que a porta promete, o que custa e o que muda são os da tabela, e todo custo está escrito antes; dilema de uma letra só {soltos}; errados {len(ruins)} {ruins[:4]} {O.FALHAS[:1]}')


# ---------- a porta diz o que a letra TIRA: medido no mundo, e não lido da tabela ----------
def _difere(a, b, c=()):
    """todo caminho do save que mudou: (caminho, antes, depois)"""
    if a == b: return
    if isinstance(a, dict) and isinstance(b, dict) or not a and isinstance(b, dict) or not b and isinstance(a, dict):
        for k in (a or {}).keys() | (b or {}).keys(): yield from _difere((a or {}).get(k), (b or {}).get(k), c + (str(k),))
    else: yield c, a, b
# o que uma resposta pode mexer sem lhe tirar nada (a fala, o relógio, o corpo, o que a casa anota); o que não está aqui nem em `perdas` derruba a prova
NEUTRO = r"""turno/|relogio/|_|mundo/(caixa|seq|noticias)|itens/seq|gente/[^/]+/(corpo|treino|treino_at|afeto|marca/(cena|vinculo|pesados|pesados_dia|caderno|cartas|ramo_conta|renda/tav))|gente/eu/marca/(escola/(L|viu)|missoes|vistos|vistos_ev)|gente/eu/marca/oficina_x/(selo_nao|comprador_dia|parede)|lugares/[^/]+/(estoque|produz|pop)|
    mundo/oculto/(alma/|fila|oficina/(dilema|volta|visita|ritmo|gesto|viu|quebrador|assinou|acima|praca)|peca/|lamina)|itens/itens/i\d+/(historia|uso|maldita|onde|solto|sinete)""".replace('\n    ', '')
def perdas(A, E):
    """{(o que se perdeu, de quem ou qual, quanto)} entre dois mundos, pelo save inteiro; ('?', caminho) no que não se sabe o que é"""
    P = set(); a, b = A['gente'], E['gente']; meu = lambda W, i: (W['itens']['itens'].get(i) or {}).get('dono') == EU or i in (((W['gente'][EU].get('marca') or {}).get('arca') or {}).get('pecas') or [])
    noite = A['relogio']['dia'] != E['relogio']['dia']
    foram = estado.agora(E) - estado.agora(A)
    if foram: P.add(('blocos', '', foram))
    elif b[EU]['corpo']['sono'] > a[EU]['corpo']['sono']: P.add(('sono', '', b[EU]['corpo']['sono'] - a[EU]['corpo']['sono']))
    if a[EU]['moedas'] > b[EU]['moedas']: P.add(('prata', '', a[EU]['moedas'] - b[EU]['moedas']))
    for k in a[EU]['carga']:
        if k != 'comida' and (n := a[EU]['carga'][k] - b[EU]['carga'].get(k, 0)) > 0: P.add(('bem', k, n))
    if (n := (a[EU].get('fama') or 0) - (b[EU].get('fama') or 0)) > 0: P.add(('fama', '', n))
    for i, it in A['itens']['itens'].items():
        y = E['itens']['itens'].get(i)
        if meu(A, i) and not meu(E, i): P.add(('peça dele', i, it['nome']))
        elif not y: P.add(('peça some', i, it['nome']))
        elif it.get('dur') and y['dur'][0] < it['dur'][0]: P.add(('peça piora', i, it['dur'][0] - y['dur'][0]))
    for k in a:
        if k == EU or k not in b: continue
        ja = [(m['dia'], m['o_que'], m['peso']) for m in a[k].get('memoria') or [] if m.get('de') == EU]; e = sum(m['peso'] for m in b[k].get('memoria') or [] if m.get('de') == EU and (m['dia'], m['o_que'], m['peso']) not in ja)
        if e < 0: P.add(('leva a mal', k, e))
        if a[k]['estado'] == 'vivo' != b[k]['estado'] and not noite: P.add(('morre', k, 1))
        if (b[k].get('marca') or {}).get('some') and not (a[k].get('marca') or {}).get('some'): P.add(('fica fora', k, 1))
        if len(b[k].get('feridas') or []) > len(a[k].get('feridas') or []) and not noite: P.add(('sai ferido', k, 1))
    ra, rb = Vigia.registros(A), Vigia.registros(E)
    P |= {('sai da casa', k, 1) for k in ra if k not in rb}
    la, lb = ({x['pid']: x for x in ((W['gente'][EU].get('marca') or {}).get('escola') or {}).get('L') or []} for W in (A, E))
    P |= {('não rende', k, 1) for k in lb if k in la and (lb[k].get('erra', 0) > la[k].get('erra', 0) or lb[k].get('amargo') and not la[k].get('amargo'))}
    ea, eb = (((W['gente'][EU].get('marca') or {}).get('escola') or {}) for W in (A, E))
    if eb.get('nunca5') and not ea.get('nunca5'): P.add(('o quinto nível', '', 1))
    xa, xb = O.ox(A, EU) or {}, O.ox(E, EU) or {}
    P |= {('canto calado', k, 1) for k in xb.get('calado') or {} if k not in (xa.get('calado') or {})}
    if xb.get('lacre') and not xa.get('lacre'): P.add(('balcão lacrado', '', 1))
    if xb.get('vendida') and not xa.get('vendida'): P.add(('casa vendida', '', 1))
    da, db = _praca(A), _praca(E); Z = marca_viva.T.DIZERES
    P |= {('na praça', w, abs(db.get(w, 0) - da.get(w, 0))) for w in Z if (db.get(w, 0) - da.get(w, 0)) * Z[w]['abre'] < 0 and (Z[w]['abre'] < 0 or db.get(w, 0) < da.get(w, 0))}
    if not noite:
        sabido = r'gente/eu/(moedas|carga|fama|sono|marca/(escola|oficina_x/(calado|lacre|vendida|gente)))|gente/[^/]+/(moedas|carga|memoria|estado|feridas|lugar|pv|marca/(some|escola))|itens/itens/i\d+(/(dono|dur))?$'
        P |= {('?', '/'.join(c), str(y)[:60]) for c, x, y in _difere({k: v for k, v in A.items() if k != '_novos'}, {k: v for k, v in E.items() if k != '_novos'}) if not re.match(NEUTRO, '/'.join(c)) and not re.match(sabido, '/'.join(c)) and not (c[:2] == ('itens', 'itens') and (c[2] not in A['itens']['itens'] or c[2] not in E['itens']['itens']))}
    return P


def depois(A, E, modo, largada=False):
    """o que a resposta deixou marcado, cobrado até o prazo: anda-se só pelo que é dela (o que ela marcou para chegar, o sinal alheio que se descobre, a encomenda que se deixa vencer). Devolve as perdas, somadas"""
    velho = [v[:2] + [str(v[2])] for v in (O.oc(A).get('oficina/dilema') or {}).get('vem') or []]; P = set()
    def cobra(faz):
        X = pickle.loads(pickle.dumps(E)); faz(); return {p for p in perdas(X, E) if p[0] != 'blocos'}
    if largada and marca_viva._aberto(E):
        def vence(): ap(E, ['mundo', 'oculto', 'oficina/dilema.aberto', 'poe', dict(marca_viva._aberto(E), ate=E['relogio']['dia'] - 1)]); ef = marca_viva.dia(E); marca_viva._ap(E, ef, 'da prova')
        P |= cobra(vence)
    for _ in range(9):
        L = (O.oc(E).get('oficina/dilema') or {}).get('vem') or []; novos = [v for v in L if v[:2] + [str(v[2])] not in velho]
        if not novos: break
        d0, k, x = min(novos, key=lambda v: v[0]); velho.append([d0, k, str(x)]); 
        def chega():
            ap(E, ['mundo', 'oculto', 'oficina/dilema.vem', 'poe', [v for v in L if v is not min(novos, key=lambda v: v[0])]], ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}])
            if largada and k == 'v:prego': ap(E, ['item', x['iid'], 'dono', 'poe', next(y for y in sorted(E['gente']) if y not in (EU, x['quem']))])      # deu fim à peça que guardava
            ef, linhas = O._vem_meu(E, k, x) if k.startswith('c:') else (legado if k.startswith('p:') else marca_viva).vem(E, k, x); O._ap_mole(E, ef, '(segredo do Mestre) da prova')
        P |= {p for p in cobra(chega) if not (largada and p[0] == 'peça dele')}
    if modo == 'baixo' and any(k.startswith('oficina/assinou/') and isinstance(v, dict) and k not in O.oc(A) for k, v in O.oc(E).items()): P |= cobra(lambda: legado._assinado_semana(E, EU))
    return P


def dias_dele(fama=0):
    """as portas do aprendiz: o dia em que ele passa (e o de se medir), os oito sonhos, o "não": (chave, texto, texto, antes, depois, quem, None, tela)"""
    import itens; D = mundo(); casa(D, 4, ('balcao',), bolsa=1500); carrega_(D, 20); L_ = [k for k in O._adultos(D, lid(D), 0) if not legado.pode_aprender(D, k)][:2]; z = L_[0]; [senta(D, k, 'aprendiz') for k in L_]; ap(D, ['pessoa', EU, 'fama', 'soma', fama or 1], ['pessoa', EU, 'maestria.forja', 'poe', 6], ['pessoa', z, 'maestria.forja', 'poe', 4])
    poe_peca(D, 1, 'arma', de=z, dono=z); ap(D, ['item', 'nasce', dict(itens.item('ferramenta', 1, oficio='forja', feito_por=EU), dono=EU)]); base = pickle.dumps(D)
    for tipo, sonho in [('passa', None), ('mede', None), ('nao', None)] + [('sonho', s) for s in legado.T.SONHOS if legado.T.SONHOS[s][1]]:
        for sem in (False, True) if sonho in ('ferro_de_matar', 'arado') else (False,):
            E = pickle.loads(base); estado.da_etapa_registra(E); y = legado._esc(E, EU); a = next(a for a in y['L'] if a['pid'] == z)
            if sonho: a['sonho'] = sonho
            if sem: ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', -E['gente'][EU]['carga'].get('metal:0', 0)])
            ap(E, legado._esc_ef(E, y), ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(legado.abre_porta, E, dict(dados=dict(pid=z, tipo='passa' if tipo == 'mede' else tipo, mede=tipo == 'mede'))); assert xid, (tipo, sonho, O.FALHAS); op = E['mundo']['caixa'][xid]['opcoes']; b = pickle.dumps(E)
            for l in op:
                E = pickle.loads(b); estado.da_etapa_registra(E); ok, t = com(E, f'responde {xid} {l}')
                if ok: yield f'A {sonho or tipo} {l}', op[l], op[l], b, E, z, None, t


def _esta_dito(p, E0, dito, q_, o_, casa_):
    """a perda p está escrita na porta?"""
    k, quem, n = p; Z = marca_viva.T.DIZERES; nm = lambda x: (E0['gente'].get(x) or {}).get('nome', '?')
    if k == 'prata': return re.search(rf'(?<!\d){n} de prata', dito) or 'paga' in dito
    if k == 'bem': return re.search(rf'(?<!\d){n} (de )?{re.escape(estado.nome_bem(quem))}', dito, re.I)
    if k == 'blocos': return f'{n} bloco' in dito
    if k == 'fama': return bool(m := re.findall(r'(?:fama |até )-(\d+)', dito)) and max(map(int, m)) >= n
    if k == 'sono': return 'sono' in dito
    if k == 'peça dele': return f'{n} [{quem}]' in dito or 'a peça volta à loja' in dito      # a que ele resgatou nesta mesma letra
    if k == 'peça some': return re.search(r'se perde|perde-se|desfa|refund|enterra|quebr|partir ao meio', dito)
    if k == 'peça piora': return re.search(r'durabilidade|quebra|falha|bonita só por fora', dito)
    if k == 'leva a mal':
        quem_ = [m[1] for m in re.finditer(r'([^;()·]*)\blev(?:a|am|ar) a mal', dito)]      # de quem se diz: o que vem antes, na mesma frase
        certo = r'quem (veio|pediu|a levou)|os dois|\b[Ee]l[ea]\b' if quem == q_ else r'quem (a usa|o usa|a perdeu|o perdeu|deu o golpe|você apontar|procura)|os dois|outr[oa]'
        return any(nm(quem) in s or re.search(certo, s) for s in quem_)
    if k == 'na praça': return Z[quem]['mal'] in dito
    if k == 'fica fora': return 'dias fora' in dito
    if k == 'sai da casa': return re.search(r'v(ai|ão) embora|não volta', dito)
    if k == 'não rende': return re.search(r'sem render|não aprende', dito)
    if k == 'sai ferido': return re.search(r'ferido|ferida|queima', dito)
    return {'morre': 'morre', 'o quinto nível': 'quinto nível', 'canto calado': 'sem ela', 'balcão lacrado': 'lacram o balcão', 'casa vendida': 'vender a casa'}.get(k, '\0') in dito


def P7(mostra=False):
    """para cada letra, com os dados da área no pior e no melhor, com quem tem prata e quem não tem, cumprindo e largando: o mundo antes e depois, e o que ficou marcado, até o prazo"""
    ruins = {}; vistas = collections.defaultdict(set); textos = collections.defaultdict(set); de_modo = dict(baixo=collections.defaultdict(set), alto=collections.defaultdict(set)); feias = collections.defaultdict(list)
    for modo, kw in (('baixo', dict(motivo='obra', pobre=True, fama=20, selo=2)), ('alto', dict(motivo='uso', fama=20)), ('baixo', dict(motivo='outro', fama=20, so=('quebrada', 'no_prego')))):
        with Sorte(modo):
            largada = kw.get('motivo') == 'outro'
            for ch, txt, dito, b, E, q_, o_, tela in itertools.chain(cenas(**kw), dias_dele(fama=20)):
                if largada and ch[0] == 'E': continue
                A = pickle.loads(b); q_ = (marca_viva._aberto(A) or marca_viva._aberto(E) or dict(de=q_))['de']; P = {p for p in perdas(A, E) if not (ch[0] == 'E' and p[0] == 'peça dele')}      # na entrega, a peça é a que ele escolheu e escreveu
                marcado = depois(A, E, modo, largada); textos[ch].add(txt); dono = ch.split(); de_modo[modo][ch] |= {p[0] for p in P | marcado if p[:2] != ('na praça', 'caro')}
                if ch[0] == 'E': feias[' '.join(dono[:3])].append((dono[3], modo, {p for p in P | marcado if p[0] in ('leva a mal', 'na praça')}))
                for p in P | marcado:
                    vistas[ch].add(p[0] if p[0] != 'na praça' else p[:2])
                    if not _esta_dito(p, A, dito, q_, o_, None): ruins.setdefault((ch,) + p[:1] + ((p[1],) if p[0] in ('na praça', '?') else ()), (p, dito, modo))
    # o contrário também: a porta não ameaça o que nunca acontece
    Z = marca_viva.T.DIZERES
    for ch, T_ in textos.items():
        for t in T_:
            tem = set().union(vistas[ch], *([vistas[c] for c in vistas if c.startswith('E' + ch[1:] + ' ')] if ch[0] == 'D' else []))      # o sim à porta fala também do que vem com a entrega
            if (x := de_modo['baixo'][ch] - de_modo['alto'][ch] - {'?'}) and not re.search(r'\d em \d|\d+%|\bse\b|\bou\b|na terceira|sem entrega|depois', t): ruins[(ch, 'a chance não está dita')] = (x, t)
            if re.search(r'lev(a|am|ar) a mal', t) and 'leva a mal' not in tem: ruins[(ch, 'ameaça à toa', 'leva a mal')] = t
            for w in Z:
                if Z[w].get('mal') and Z[w]['mal'] in t and ('na praça', w) not in tem: ruins[(ch, 'ameaça à toa', w)] = t
            if re.search(r'fama -|até -', t) and 'fama' not in tem: ruins[(ch, 'ameaça à toa', 'fama')] = t
    # o sim em que toda palavra da bigorna acaba mal di-lo já à porta
    for d_, L in feias.items():
        ws = {w for w, *_ in L if w != 'recusa'}
        if all(any(x for w, m, x in L if w == w_) for w_ in ws) and not all(re.search(r'depois|reclamam|fica sabendo', t) for t in textos['D' + d_[1:]]): ruins[(d_, 'nenhuma saída limpa, e a porta cala')] = textos['D' + d_[1:]]
    if mostra: return vistas, textos, ruins
    letras_ = {ch for ch in vistas.keys() | textos.keys()}; faltam = [ch for ch in list(marca_viva.T.LETRAS) + list(T.LETRAS) if ' depois' not in ch and ch not in letras_]
    meta('P7', not ruins and not faltam and len(letras_) > 200 and not O.FALHAS, f'{len(letras_)} letras (voltas, dilemas, a bigorna, visitas, o dia, os sonhos, o "não" e o calar), três vezes cada, medidas no save até o prazo: toda perda está escrita antes, e nada se ameaça à toa; {sum(map(len, vistas.values()))} perdas; sem medir {faltam[:3]}; erradas {len(ruins)} {list(ruins.items())[:3]} {O.FALHAS[:1]}')


def P8():
    ruins = []; n = 0
    def v_(nome, ok, *t):
        nonlocal n
        n += 1
        if not ok: ruins.append((nome,) + tuple(str(x)[-300:] for x in t))
    for s in range(4):
        E = mundo(); casa(E, 2, (), bolsa=300); ap(E, ['relogio', 6 * s]) if s else None; carrega_(E, 20); k = next(k for k in O._adultos(E, lid(E), 0) if not legado.pode_aprender(E, k)); senta(E, k, 'aprendiz'); q_ = O._adultos(E, lid(E), 9)[1]
        epica, comum, parede = poe_peca(E, 3), poe_peca(E, 0), poe_peca(E, 0); x = O.ox(E, EU); x['parede'][parede] = ['justo', E['relogio']['dia'], None]; muda_x(E, parede=x['parede']); b = pickle.dumps(E)
        xid = visita(E, 'recruta', quem=q_, rapaz=k); op = E['mundo']['caixa'][xid]['opcoes']; b2 = pickle.dumps(E); ok, t = com(E, f'responde {xid} a'); D = E['itens']['itens']
        v_('dá a mais simples, a que nomeou', ok and f'[{comum}]' in op['a'] and 'não volta para você' in op['a'] and D[comum]['dono'] == k and D[epica]['dono'] == D[parede]['dono'] == EU, op['a'], t)
        for _ in range(58): dia(E)
        v_('e fica com quem foi', D[comum]['dono'] == k and D[epica]['dono'] == EU)
        E = pickle.loads(b2); estado.da_etapa_registra(E); ap(E, ['item', comum, 'some']); ok, t = com(E, f'responde {xid} a'); v_('sumiu a nomeada, nenhuma outra sai', not ok and E['itens']['itens'][epica]['dono'] == EU and 'já não está guardada' in t, t)
        E = pickle.loads(b); estado.da_etapa_registra(E); ap(E, ['item', comum, 'some'], ['item', epica, 'some']); xid = visita(E, 'recruta', quem=q_, rapaz=k); v_('só a da parede: a letra a não aparece', set(E['mundo']['caixa'][xid]['opcoes']) == {'b', 'c'} and com(E, f'responde {xid} b')[0], E['mundo']['caixa'][xid]['opcoes'])
        # o curioso mandado embora, que volta
        for caso in ('fica', 'some', 'arca', 'guarda'):
            E = pickle.loads(b); estado.da_etapa_registra(E); muda_x(E, parede={}); rico(E, q_, 60)
            if caso == 'guarda': casa(E, 2, ('mastim',), bolsa=0)
            with Sorte('baixo'):
                xid = visita(E, 'curioso', quem=q_, preco=30, pagina='liga/x'); c_ = E['mundo']['caixa'][xid]['opcoes']['c']; ok, t = com(E, f'responde {xid} c'); v_('a porta nomeia', f'[{epica}]' in c_ and '1 em 3' in c_, c_)
                E['turno']['notas'] = []
                if caso == 'some': ap(E, ['item', epica, 'uso', 'poe', 'arma'])
                if caso == 'arca': ap(E, ['pessoa', EU, 'marca.arca', 'poe', dict(pecas=[epica], bens={}, prata=0, sabem=[], lid=lid(E))], ['item', epica, 'dono', 'poe', None])
                for _ in range(12): dia(E)
            reg = O._aberta(E, 'visita'); I = E['itens']['itens']; cx = (E['mundo'].get('caixa') or {}).get((reg or {}).get('xid')) or {}; todas = [x['k'] if isinstance(x, dict) else x[0] for x in (O.oc(E)['oficina/visita'].get('fim') or [])]
            if caso == 'fica': v_('volta como ladrão', I[epica]['dono'] == q_ and I[comum]['dono'] == EU and ('ladrao' in todas or reg and reg['k'] == 'ladrao' and set(cx['opcoes']) == {'a', 'b', 'c'}) and 'sumiu' in notas(E), reg, todas, notas(E))
            elif caso == 'guarda': v_('a mesma guarda', I[epica]['dono'] == EU and 'mastim' in notas(E), notas(E))
            else: v_(f'a nomeada não está ({caso}): nada sai', I[epica]['dono'] != q_ and all(I[i]['dono'] == EU for i in (comum, parede)) and 'já não estava na guarda' in notas(E), notas(E))
            ok, t = com(E, 'casa ver'); v_('casa ver diz a do ladrão', caso != 'some' or 'Se entrar ladrão' in t and f'[{(O._na_guarda(E, EU) or [dict(id="-")])[0]["id"]}]' in t, t[-300:])
    meta('P8', not ruins and n >= 40 and not O.FALHAS, f'{n} medidas com Comum e Épica guardadas: sai a que a porta nomeou, ou nenhuma; erradas {ruins[:3]} {O.FALHAS[:1]}')


def P9():
    ruins = []; n = 0; M_ = marca_viva
    for pobre in (False, True):
        for k in M_.T.DILEMAS:
            E = mundo(); casa(E, 2, (), bolsa=300); carrega_(E, 20); d = O._adultos(E, lid(E), 0)[0]; rico(E, d, 300); ap(E, ['pessoa', d, 'papel', 'poe', 'lavrador' if pobre else 'mercador'], ['pessoa', EU, 'marca.caderno', 'poe', {'liga/a': {'t': 'a liga clara', 'd': 1}}], ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}])
            xid = q(M_.abre_porta, E, dict(area='dilema', k=k, dados=dict(de=d), passo='dilema')); b = pickle.dumps(E); R = {}
            for l in ('c', 'z', 'prazo'):
                if l == 'c' and 'c' in M_.ACEITA[k]: continue      # ali o c é outro sim
                E = pickle.loads(b); estado.da_etapa_registra(E)
                if l == 'prazo': ap(E, ['relogio', 6 * 8]); q(V.caixa.virada, E); q(O.resolve, E)
                else: com(E, f'responde {xid} {l}')
                R[l] = (sum(m['peso'] for m in E['gente'][d].get('memoria') or [] if m.get('de') == EU), foto(E)['diz'].get('caro', 0)); n += 1
            if any(x[0] >= 0 for x in R.values()) or R['z'] != R['prazo'] or 'c' in R and R['z'][0] > R['c'][0] or 'c' in R and R['c'][1] > R['z'][1] or k in M_.T.SUJO and any(x[1] for x in R.values()): ruins.append((k, pobre, R))
    meta('P9', not ruins and n > 70 and not O.FALHAS, f'{n} recusas e silêncios: calar (ou deixar vencer) pesa pelo menos o mesmo que recusar, e o trabalho sujo recusado não faz careiro; errados {ruins[:3]} {O.FALHAS[:1]}')


if __name__ == '__main__':
    if 'tabela' in sys.argv:      # imprime a tabela medida, para conferir a olho e copiar
        L = {}
        for h in range(0, 60, 6):
            for ch, txt, dito, custa, muda, tela in letras(h): y = L.setdefault(ch, ['' if ch.endswith('depois') else txt, set()]); y[1].add((', '.join(custa), ', '.join(muda)))
        for ch, (txt, s) in L.items(): print(f'    {ch!r}: ({txt!r}, ' + ', '.join(repr(x) for x in sorted(s)) + '),')
        sys.exit()
    for k in [a for a in sys.argv[1:] if re.fullmatch(r'P\d', a)] or ['P6', 'P7', 'P8', 'P9']:
        t = time.process_time(); O.FALHAS.clear()
        try: globals()[k]()
        except (Exception, SystemExit): meta(k, False, traceback.format_exc()[-1800:])
        if '-v' in sys.argv: print(f'     ({time.process_time() - t:.1f} s)')
    print(f'{len(ERROS)} falha(s); {time.process_time() - T0:.0f} s' + (f': {ERROS}' if ERROS else '')); sys.exit(1 if ERROS else 0)
