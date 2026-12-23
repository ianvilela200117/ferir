#!/usr/bin/env python3
"""provas_bancada.py — MOTOR 10: AS PROVAS DA BANCADA INTEIRA (os ofícios como caminho).

BA1 A CONTA DAS RECEITAS: cada receita e cada pedra gasta matéria do motor e custa de dois terços do que rende para cima, em toda categoria; vendida na loja (80%), a melhor mão não vira mina.
BA2 A BOTICA NOVA: as onze receitas saem da bancada, a que não cabe na categoria é recusada, a poção que se bebe antes da luta chega à ficha de luta, o óleo vai à arma e o frasco não se bebe.
BA3 A PEDRA: grava-se o feitiço que se sabe (o que não se sabe, a cura e a categoria baixa demais são recusados), solta-se na luta sem Mana, e some da carga.
BA4 O FRASCO NA LUTA: a ordem é lida, pega a casa inteira (também os seus), gasta a dose; e a mesa da luta o oferece.
BA5 A PEÇA QUE CRESCE: a luta fácil não conta, a dura conta, o grau vem com o que promete, outro dono recomeça, e o reforço só abre no grau 3.
BA6 A RECEITA PRÓPRIA: batiza, soma no dado e na mesa pela mesma parcela, cresce com as obras, respeita as vagas, e larga-se.
BA7 A ENCOMENDA COM HISTÓRIA: as sete, do pedido ao desfecho (entregue, recusada, prometida e não entregue, e com quem pediu morto): fecha, o estado fica inteiro e nenhuma prata nasce; a obra tem de ser
    da mão dele; em todo lugar há quem peça ao alcance; `oficio.py entrega` funciona num processo novo; e em 60 dias ela chega sozinha.
BA8 O PRATO DO DIA: os oito, um por dia, com o que cada um promete no corpo e na luta; o que hoje não faria nada não gasta a matéria; o pão de estrada dura os dois dias dele.
BA9 O ELIXIR DE SANGUE: só do Épico para cima, um de cada categoria na vida, paga em treino do atributo.
BA10 A ENTRADA NO SAVE: a prata do mundo é a mesma, o estado é inteiro, a segunda vez recusa, e a prateleira repõe o que se compra.
BA11 A FAIXA NA LUTA (N duelos de iguais): nenhum item sozinho passa de +16, e nenhum tira mais de 4 pontos de quem o leva.
Uso: python3 provas_bancada.py [N]      (N: os duelos de cada linha da BA11; sem ele, 200)
"""
import contextlib, copy, io, json, os, shutil, subprocess, sys, tempfile
import tabelas as T, tabelas_mundo as M, tabelas_magia_mundo as W, tabelas_mercado as C, tabelas_bancada as B, tabelas_encomendas as X, tabelas_cozinha as K
import estado, bancada, encomendas, cozinha, alquimia, encanto, oficio, luta, agora, pessoas, caixa
import provas as P
from itens import item


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def prata(E): return sum(p.get('moedas') or 0 for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())
def _fim(nome, R): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:6]) if mau else ''), not mau)


_M = {}
def mundo(entra=True):
    """um mundo novo com personagem, na capital, com mão, matéria e feitiços (a prova não mede como se chega lá)"""
    if entra not in _M:
        import gera, cria
        E = quieto(gera.mundo, 1)[0]; quieto(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); pid = estado.eu(E); p = E['gente'][pid]
        p['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); p['maestria'].update({k: 4 for k in X.OFICIOS}); p['moedas'] = 900; p['fama'] = 12
        p['atributos'].update({'Afinidade': 75, 'Empatia': 70, 'Vigor': 65}); p['feiticos'] = sorted(set((p.get('feiticos') or []) + ['seta', 'escudo', 'lança-de-fogo']))
        p['carga'] = {**{f'{m}:{c}': 60 for m in ('erva', 'osso', 'madeira', 'peçonha', 'metal', 'couro') for c in range(3)}, 'carvão': 40, 'comida': 40, 'sal': 20, 'lenha': 20}
        if not entra: E['mundo']['oculto'].pop(bancada.MARCO, None)      # (o mundo do gerador já nasce com a bancada: tira-se o marco, para a prova da entrada)
        elif not bancada.vale(E): quieto(bancada.entrada, E)
        _M[entra] = E
    E = copy.deepcopy(_M[entra]); return E, estado.eu(E)
def descansa(E, pid): E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid])
def nasce(E, pid, tipo, cat, **k): estado.aplica(E, 'gera', [['item', 'nasce', item(tipo, cat, dono=pid, feito_por=pid, **k)]], texto='obra da prova'); return f"i{E['itens']['seq']:04d}"


def ba1():
    R = {}; pior = 0
    for r in B.RECEITAS:
        for c in range(3):
            mat = alquimia.materia_leva(r, c); custo = sum(C.base(k) * n for k, n in mat.items()); vale = W.DOSES * C.base(M.materia(r, c)); R[f'{r} {T.CATS[c]}: a matéria existe e custa {custo / vale:.2f} do que rende'] = all(estado.bem_conhecido(k) for k in mat) and custo / vale >= 0.66
            pior = max(pior, (0.8 * vale - custo) / __import__('tabelas_oficio').blocos(c) / 6 ** c)
    for f, k in B.PEDRA_DE.items():
        for c in range(k, 3):
            g = max(1, T.FEITICOS[f]['grau']); custo = sum(C.base(f'{a}:{c}') * q for a, q in B.PEDRA_MATERIA.items()); vale = B.PEDRA_RENDE[g] * C.base(f'pedra de {f}:{c}'); R[f'pedra de {f} {T.CATS[c]}: {custo / vale:.2f}'] = custo / vale >= 0.66
    R[f'com 80% da loja e nenhuma leva perdida, o bloco rende no máximo {pior:.1f} de prata na Comum'] = pior <= 1.7      # 3,5 blocos por dia: 5,6 antes do que se perde; com 83% de acerto a conta cai abaixo de 3
    return _fim('BA1 A CONTA DAS RECEITAS', R)


def ba2():
    E, pid = mundo(); R = {}
    for r in list(B.RECEITAS)[:10]:
        ok = False
        for _ in range(6):
            descansa(E, pid); x = quieto(alquimia.fazer, E, pid, r, 'Comum'); ok = ok or x['fim'] == 'acertou'
            if ok: break
        R[f'{r} sai da botica'] = ok and E['gente'][pid]['carga'].get(f'{r}:0', 0) >= 1
    R['o frasco Épico é recusado'] = 'não passa do Raro' in (recusa(alquimia.fazer, E, pid, 'fogo', 'Épico') or ''); R['o frasco não se bebe'] = 'atira-se' in (recusa(alquimia.beber, E, pid, 'fogo:0') or '')
    descansa(E, pid); quieto(alquimia.beber, E, pid, 'cinza:0'); quieto(alquimia.beber, E, pid, 'coruja:0'); d = estado.lutador(E, pid); R['a cinza chega à luta'] = (d.get('males_p') or {}).get('fogo') == B.RESISTE[0]; R['a coruja chega à luta'] = 'noturno' in (d.get('tracos') or [])
    a = nasce(E, pid, 'arma', 0, familia='espada'); estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == 'arma'] + [['item', a, 'uso', 'poe', 'arma']], quem=[pid])
    quieto(bancada.passa_oleo, E, pid, 'brasa'); R['o óleo fica na arma, e a dose sai da bolsa'] = (E['itens']['itens'][a].get('veneno') or {}).get('tipo') == 'brasa'
    k = oficio.conta(E, pid, 2, 'alquimia'); s = k['soma']; bancada.fogo_na_conta(k, 'brando'); R['o fogo brando soma 4 e pede metade a mais dos blocos'] = k['soma'] == s + 4 and bancada.blocos_fogo(9, 'brando') == 14 and bancada.blocos_fogo(9, 'alto') == 6 and bool(recusa(bancada.blocos_fogo, 1, 'alto'))
    out, _ = bancada.da_agora(E, pid); R[f'a bancada de agora lista o que a bolsa paga ({len(out)})'] = len(out) >= 18; R['o estado inteiro'] = not estado.valida(E)
    return _fim('BA2 A BOTICA NOVA', R)


def ba3():
    E, pid = mundo(); R = {}; ok = 0
    for _ in range(8):
        descansa(E, pid); ok += quieto(bancada.grava_pedra, E, pid, 'seta', 'Comum')['fim'] == 'acertou'
    R['grava a seta'] = ok >= 1 and E['gente'][pid]['carga'].get('pedra de seta:0', 0) == 2 * ok; R['a cura não se guarda'] = 'não se guarda' in (recusa(bancada.grava_pedra, E, pid, 'cura', 'Comum') or ''); R['a lança não é Comum'] = bool(recusa(bancada.grava_pedra, E, pid, 'lança-de-fogo', 'Comum'))
    E['gente'][pid]['feiticos'] = ['escudo']; R['quem não sabe não grava'] = bool(recusa(bancada.grava_pedra, E, pid, 'seta', 'Comum')); d = estado.lutador(E, pid); d['controla'] = True; luta.semente(2)
    S = luta.nova([d], [P._g('Alvo', None, 20, 0, 0, 'igual', 'espada')], 'longe', quieto=True); f = S['L'][0]; op = [o['ordem'] for o in agora.opcoes(S, f) if o.get('pode')]
    R['a mesa da luta oferece a pedra'] = any('pedra de seta' in o for o in op); m0 = f.get('mana'); luta.ordem(S, f"{f['nome']}: usar pedra de seta em Alvo"); luta.corre(S, interativo=True); luta.corre(S, interativo=True) if S['r'] < 1 else None
    R['a pedra se parte sem gastar Mana'] = f.get('mana') == m0; R['o estado inteiro'] = not estado.valida(E)
    return _fim('BA3 A PEDRA DE FEITIÇO', R)


def ba4():
    R = {}; g = lambda n, fam='espada', **k: dict(P._g(n, None, 10, 0, 0, 'igual', fam), **k)
    def abre(carga): luta.semente(3); S = luta.nova([g('Rui', controla=True, carga=carga)], [g('Mau 1'), g('Mau 2')], 'perto', quieto=True); return S, S['L'][0]
    for n in B.FRASCO:
        S, f = abre({f'{n}:0': 2}); luta.ordem(S, f'Rui: atirar {n} em Mau 1')
        for _ in range(4):                                  # anda até ficar a 4 casas, e atira
            if f['carga'].get(f'{n}:0', 0) == 2 and not S['fim']: luta.corre(S, interativo=True)
        R[f'o frasco de {n} sai e gasta a dose'] = f['carga'].get(f'{n}:0', 0) == 1 or f['estado'] != 'pe'
        S, f = abre({f'{n}:0': 2}); R[f'a mesa da luta oferece o de {n}'] = any(str(o.get('ordem')).startswith(f'atirar {n}') for o in agora.opcoes(S, f))
    S, f = abre({'fogo:0': 1}); R['atirar sem dizer onde é recusado'] = bool(recusa(luta.ordem, S, 'Rui: atirar fogo')); R['atirar o que não tem é recusado'] = bool(recusa(luta.ordem, S, 'Rui: atirar visgo em Mau 1')); R['atirar poção é recusado'] = bool(recusa(luta.ordem, S, 'Rui: atirar cura em Mau 1'))
    return _fim('BA4 O FRASCO NA LUTA', R)


def ba5():
    E, pid = mundo(); R = {}; a = nasce(E, pid, 'arma', 1, familia='espada'); estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == 'arma'] + [['item', a, 'uso', 'poe', 'arma']], quem=[pid])
    f = dict(estado='pe', lado='A', partes={}, escudo=None)
    def luta_(d, fim='A'):
        S = dict(mundo=True, dureza={'A': d, 'B': 1}, fim=fim, usadas=[a], itens={a: dict(id=a, dur=[9, 10])}); ef = bancada.volta(E, S, f, pid)
        if ef: estado.aplica(E, 'mestre', ef, texto='a volta')
        return S.get('hab_mesa') or []
    luta_(1); R['a luta fácil não conta'] = not bancada.laco(E['gente'][pid], a); [luta_(3) for _ in range(2)]; R['4 pontos ainda não é grau'] = bancada.laco_grau(E['gente'][pid], a) == 0
    diz = luta_(3); R['o grau 1 sobe o sob medida e avisa'] = bancada.laco_grau(E['gente'][pid], a) == 1 and (E['itens']['itens'][a].get('sob_medida') or {}).get('id') == pid and bool(diz)
    livres = E['itens']['itens'][a].get('efeitos_livres') or 0; [luta_(3, 'B') for _ in range(6)]; R['vitória dura vale para o grau 2'] = bancada.laco_grau(E['gente'][pid], a) == 2 and (E['itens']['itens'][a].get('efeitos_livres') or 0) == livres + 1
    R['o reforço ainda não abre'] = bool(recusa(oficio.forjar, E, pid, oficio.molde('arma', 2, familia='espada'), reforca=a)); [luta_(3) for _ in range(15)]; R['40 pontos sem a vitória de dureza 4 não bastam'] = bancada.laco_grau(E['gente'][pid], a) == 2
    luta_(4); R['com ela, o grau 3'] = bancada.laco_grau(E['gente'][pid], a) == 3; descansa(E, pid); r = quieto(oficio.forjar, E, pid, oficio.molde('arma', 2, familia='espada'), reforca=a, blocos=0); R['e o reforço abre'] = bool(r.get('obra'))
    outro = next(k for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid); R['outro dono recomeça do zero'] = not bancada.laco(E['gente'][outro], a); R['o estado inteiro'] = not estado.valida(E)
    return _fim('BA5 A PEÇA QUE CRESCE', R)


def ba6():
    E, pid = mundo(); R = {}; a = nasce(E, pid, 'arma', 1, familia='espada'); quieto(bancada.batiza, E, pid, a, 'Dente do Brejo'); R['a peça tem o nome'] = E['itens']['itens'][a]['nome'] == 'Dente do Brejo'
    v = oficio.valor(E, pid, 1, 'forja', peca=oficio.molde('arma', 1, familia='espada')); v0 = oficio.valor(E, pid, 1, 'forja', peca=oficio.molde('arma', 1, familia='lança')); R['a obra igual ganha prumo; a outra, não'] = v['fx']['prumo'] == v0['fx']['prumo'] + 1 or v['fx']['prumo'] == __import__('tabelas_oficio').PRUMO_MAX
    E['gente'][pid]['carga']['cura:0'] = 1; R['a poção comprada não vira receita dele'] = 'saiu da mão' in (recusa(bancada.batiza, E, pid, 'cura:0', 'Leite de Pedra') or ''); E['gente'][pid]['marca']['fez'] = {'cura:0': 1, 'mana:0': 1}
    quieto(bancada.batiza, E, pid, 'poção de cura', 'Leite de Pedra'); t = alquimia.pede(E, pid, 'cura', 'Comum'); R['a mesa mostra a parcela'] = 'a sua receita 1' in t; n0 = E['gente'][pid]['marca']['receitas']['Leite de Pedra']['feitas']
    fam0 = E['gente'][pid]['fama']; nots = lambda: sum(1 for x in E['mundo']['noticias'].values() if 'Leite de Pedra é receita' in x['texto']); falou = []
    for _ in range(9): descansa(E, pid); falou.append(quieto(alquimia.fazer, E, pid, 'cura', 'Comum')['texto'])
    R['a 5ª obra corre o mundo: +2 de fama, a notícia e a frase'] = E['gente'][pid]['fama'] == fam0 + B.RECEITA_FAMA[1] and nots() == 1 and sum('corre o mundo' in t for t in falou) == 1 and any('passa a dar' in t for t in falou)
    R['cresce com as obras'] = E['gente'][pid]['marca']['receitas']['Leite de Pedra']['feitas'] > n0 + 5 and bancada.receita_soma(E['gente'][pid], 'leva', 'cura') >= 2
    F = copy.deepcopy(E); F['gente'][pid]['carga']['erva:0'] = 60; quieto(bancada.batiza, F, pid, 'esquece', 'Leite de Pedra'); quieto(bancada.batiza, F, pid, 'cura', 'Leite Novo')
    for _ in range(9): descansa(F, pid); quieto(alquimia.fazer, F, pid, 'cura', 'Comum')
    R['esquecer e batizar de novo não paga fama outra vez'] = F['gente'][pid]['marca']['receitas']['Leite Novo']['feitas'] >= 5 and F['gente'][pid]['fama'] == E['gente'][pid]['fama']
    E['gente'][pid]['carga']['mana:0'] = 1; R['sem vaga, só o nome'] = 'sem vaga' in (recusa(bancada.batiza, E, pid, 'mana:0', 'Água Clara') or ''); quieto(bancada.batiza, E, pid, 'esquece', 'Leite de Pedra'); R['a vaga volta'] = len(E['gente'][pid]['marca']['receitas']) == 1; R['o estado inteiro'] = not estado.valida(E)
    return _fim('BA6 A RECEITA PRÓPRIA', R)


def _motivos(E0, pid):
    """um motivo de cada uma das sete histórias no mundo recém-nascido (que não tem conta velha, luto nem frente): {modelo: (quem pede, o resto)}; o que falta, a prova põe"""
    G = E0['gente']; ex = {}; vivos = [k for k in sorted(G) if G[k]['estado'] == 'vivo' and k != pid and G[k].get('papel') != 'criança' and not G[k].get('jogador')]; lad = next((k for k in vivos if G[k].get('papel') == 'ladino'), vivos[0])
    G[vivos[1]].setdefault('memoria', []).append(dict(dia=1, de=lad, o_que='me roubou na feira', peso=-3)); morto = next(k for k in vivos[2:] if k != lad and any(l in ('cônjuge', 'pai', 'filho', 'irmão') for l in (G[k].get('lacos') or {}).values()))
    viuvo = next(k for k, l in sorted(G[morto]['lacos'].items()) if l in ('cônjuge', 'pai', 'filho', 'irmão') and k != pid); estado.aplica(E0, 'mestre', [['pessoa', morto, 'estado', 'poe', 'morto']], texto='o luto da prova')
    import frentes; G = E0['gente']                          # (o evento troca o estado por um novo: tomar a gente outra vez)
    for f in frentes.ativas(E0).values():                   # a ameaça que já andou um passo, onde há capitão: a guarda pede
        if f.get('tipo') == 'ameaça' and any(G[k].get('papel') == 'capitão' and G[k]['estado'] == 'vivo' and G[k]['lugar'] == f['onde'] for k in G): f['passo'] = 1
    for lid in sorted(k for k, l in E0['lugares'].items() if l.get('pop')):
        G[pid]['lugar'] = lid
        for m, de, mais in encomendas._candidatos(E0, pid): ex.setdefault(m, (de, mais))
    ex.setdefault('vinganca', (vivos[1], dict(alvo=lad, fato='me roubou na feira'))); ex['luto'] = (viuvo, dict(alvo=morto)); ex.setdefault('gazua', (lad, dict(alvo=None))); return ex


def ba7():
    E0, pid = mundo(); R = {}; ex = _motivos(E0, pid); n = 0; daqui = lambda E: E['gente'][pid]
    R[f'as sete histórias têm motivo (há {len(ex)})'] = len(ex) == len(X.MODELOS)
    for mod, (de, mais) in ex.items():
        for of in X.PEDE[mod]:
            for como in ('entrega', 'recusa', 'falta', 'morre'):
                E = copy.deepcopy(E0); p = daqui(E); p['lugar'] = E['gente'][de]['lugar']; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria'][of] = 4; m0 = prata(E); cid = quieto(encomendas.pede, E, pid, (mod, de, mais)); h = f'{mod}/{of}/{como}'
                if not cid: R[f'{h} não pediu'] = False; continue
                op = E['mundo']['caixa'][cid]['opcoes']; ls = list(op); R.setdefault('as letras vão sempre do a em diante, e a última é o não', True); R['as letras vão sempre do a em diante, e a última é o não'] &= ls == list('abc')[:len(ls)] and op[ls[-1]] == 'diz não'
                quieto(caixa.responde, E, cid, ls[-1] if como == 'recusa' else 'a'); ab = encomendas.aberta(E, pid)
                if como == 'entrega':
                    q = ab['pede']; alvo = q.get('bem') or nasce(E, pid, q['tipo'], q['cat'], **{k: v for k, v in q.items() if k in ('familia', 'material', 'cobre', 'forma')})
                    if q.get('bem'): daqui(E)['carga'][alvo] = daqui(E)['carga'].get(alvo, 0) + q['n']; R.setdefault('o que veio da loja não serve de obra dele', True); R['o que veio da loja não serve de obra dele'] &= 'pede obra da mão de Prova' in (recusa(encomendas.entrega, E, pid, alvo) or ''); daqui(E)['marca']['fez'] = {alvo: q['n']}
                    quieto(encomendas.entrega, E, pid, None); R.setdefault('entregar duas vezes é recusado', True); R['entregar duas vezes é recusado'] &= bool(recusa(encomendas.entrega, E, pid, alvo))
                if como == 'falta': E['relogio']['dia'] = encomendas._m(E, pid)['L'][0]['ate'] + 1; quieto(encomendas.virada, E)
                if como == 'morre': estado.aplica(E, 'mestre', [['pessoa', de, 'estado', 'poe', 'morto']], texto='morre quem pediu'); R.setdefault('quem morreu não recebe', True); R['quem morreu não recebe'] &= 'não está mais entre os vivos' in (recusa(encomendas.entrega, E, pid, None) or '')
                else: E['relogio']['dia'] = encomendas._m(E, pid)['L'][0]['depois']
                f0 = daqui(E)['fama']; quieto(encomendas.virada, E); m = encomendas._m(E, pid); n += 1; R[f'{h}: fecha, inteiro, sem prata nova'] = not m['L'] and bool(m.get('fim')) and not estado.valida(E) and prata(E) == m0
                if mod == 'nome' and como == 'entrega': R.setdefault('o nome no mundo dá +2 no desfecho, e não mais', True); R['o nome no mundo dá +2 no desfecho, e não mais'] &= daqui(E)['fama'] - f0 in (0, 2)
    R.update(_encomenda_de_perto(E0, pid, ex)); E, pid = mundo(); import ato; veio = False
    for _ in range(60):
        E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); quieto(ato.esperar, E, pid, 6)
        if any(x['fase'] == 'pedida' for x in encomendas._m(E, pid).get('L') or []): veio = True; break
    R['em 60 dias ela chega sozinha'] = veio
    return _fim(f'BA7 A ENCOMENDA COM HISTÓRIA ({n} histórias)', R)


def _encomenda_de_perto(E0, pid, ex):
    """o alcance (de todo lugar de povo há quem peça a quem forja, a até três estradas), a pessoa que se mudou, o pedido de quem morreu na caixa, a culpa de quem armou a mão, e a ORDEM na linha de comando"""
    R = {}; E = copy.deepcopy(E0); G = E['gente']; p = G[pid]; povo = [k for k, l in E['lugares'].items() if l.get('pop')]; sem = []
    for lid in povo:
        p['lugar'] = lid
        for of in X.OFICIOS:
            if not any(of in X.PEDE[c[0]] for L_ in encomendas._aneis(E, pid) for c in encomendas._candidatos(E, pid, L_)): sem.append(f'{lid}/{of}')
    R[f'em todo lugar há motivo ao alcance, para todo ofício (sem: {sem[:4]})'] = len(sem) == 0
    de, mais = ex['guarda' if 'guarda' in ex else 'filho']; mod = 'guarda' if 'guarda' in ex else 'filho'; p['lugar'] = G[de]['lugar']; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria']['alquimia'] = 4; cid = quieto(encomendas.pede, E, pid, (mod, de, mais))
    F = copy.deepcopy(E); estado.aplica(F, 'mestre', [['pessoa', de, 'estado', 'poe', 'morto']], texto='morre antes da resposta'); quieto(encomendas.virada, F); R['o pedido de quem morreu sai da caixa'] = not any(k == cid for k, _ in caixa.abertos(F)) and not encomendas._m(F, pid)['L']
    quieto(caixa.responde, E, cid, 'a'); x = encomendas.aberta(E, pid)['pede']; p = E['gente'][pid]; p['carga'][x['bem']] = p['carga'].get(x['bem'], 0) + x['n']; p['marca']['fez'] = {x['bem']: x['n']}; outro = next(k for k in povo if k != p['lugar']); E['gente'][de]['lugar'] = outro
    R['quem pediu mudou-se: a mesa diz o lugar de agora, e a entrega é lá'] = estado.em(E, outro) in ' '.join(encomendas.mesa(E)) and estado.em(E, outro) in (recusa(encomendas.entrega, E, pid, None) or ''); E['gente'][de]['lugar'] = p['lugar']
    with tempfile.TemporaryDirectory() as d:                # como o Mestre a dá: um processo novo, com o save em disco
        velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d; estado.grava(E); G = lambda *a: subprocess.run([sys.executable, 'oficio.py', *a], cwd=os.path.dirname(os.path.abspath(__file__)), env=dict(os.environ), capture_output=True, text=True)
        a, b, c = G('entrega', 'espada'), G('entrega', x['bem']), G('entrega', x['bem']); E2 = estado.carrega(); os.environ.pop('MOTOR10_MUNDO') if velho is None else os.environ.__setitem__('MOTOR10_MUNDO', velho)
    R['`oficio.py entrega BEM` na linha de comando: o que não serve se recusa, o que serve se entrega e fica gravado, e a segunda vez não paga'] = a.returncode != 0 and 'pede' in a.stderr and b.returncode == 0 and 'Entregue' in b.stdout and c.returncode != 0 and encomendas._m(E2, pid)['L'][0]['fase'] == 'entregue' and 'Traceback' not in a.stderr + b.stderr + c.stderr
    if 'vinganca' in ex:                                    # a conta velha cobrada com a obra dele: a casa do morto sabe de quem é
        E = copy.deepcopy(E0); G_ = E['gente']; de = ex['luto'][0]; alvo = next((k for k in sorted(G_) if G_[k]['estado'] == 'vivo' and k not in (pid, de) and __import__('gente').parentes(E, k)), None); casa = __import__('gente').parentes(E, alvo); viu = False
        for i in range(12):
            F = copy.deepcopy(E); F['relogio']['dia'] += i; x = dict(id=f'h{i}', mod='vinganca', de=de, lugar=G_[de]['lugar'], pede=dict(bem='brasa:1', n=2), prata=0, ate=F['relogio']['dia'], fase='entregue', alvo=alvo, bem='brasa:1', depois=F['relogio']['dia']); quieto(encomendas.desfecho, F, pid, x)
            if F['gente'][alvo]['estado'] == 'morto': viu = any(m.get('de') == pid and m.get('peso') == -3 for k in casa for m in F['gente'][k].get('memoria') or [] if F['gente'][k]['estado'] == 'vivo' and k != de); break
        R['a casa do morto lembra de quem armou a mão'] = viu or set(casa) <= {de}
    return R


def ba8():
    E, pid = mundo(); R = {}; p0 = E['gente'][pid]
    for k, x in K.PRATOS.items():
        p = E['gente'][pid]; p['marca'].pop('prato', None); p['corpo'] = dict(fome=4, sono=4, cansaco=5); p['mana'] = 1; mm = estado.mana_max(p); f0 = pessoas.ficha(estado.lutador(E, pid))['folmax']; quieto(cozinha.come, E, pid, k); p = E['gente'][pid]; c = p['corpo']; d = estado.lutador(E, pid)
        R[f'{k} faz o que diz'] = c['cansaco'] == 5 + x.get('cansaco', 0) and c['sono'] == 4 + x.get('sono', 0) and c['fome'] == (4 if x.get('so_bebe') else 1) and pessoas.ficha(d)['folmax'] == f0 + x.get('folego', 0) and (d.get('males_p') or {}).get('veneno', 0) == x.get('veneno', 0) and p['mana'] == 1 + (max(1, int(mm * x['mana'])) if x.get('mana') else 0)
        R[f'{k}: um por dia'] = 'um por dia' in (recusa(cozinha.come, E, pid, 'chá') or '')
    E, pid = mundo(); p = E['gente'][pid]; p['corpo'] = dict(fome=2, sono=0, cansaco=0); c0 = dict(p['carga']); R['o que hoje não faria nada se recusa, sem gastar'] = all('não faria nada' in (recusa(cozinha.come, E, pid, k) or '') for k in ('caldo', 'chá', 'azul')) and p['carga'] == c0
    t = cozinha.mesa(E)[0]; R['e a mesa não o oferece'] = not any(f'{k} (' in t for k in ('caldo', 'chá', 'azul')) and 'assado (' in t
    import ato; m0 = p['moedas']; R['o prato que não há se recusa com a lista, sem cobrar a refeição'] = 'os que há' in (recusa(cozinha.come, E, pid, 'banquete') or '') and p['moedas'] == m0; quieto(cozinha.come, E, pid, 'Pao'); R['o nome vale sem acento'] = E['gente'][pid]['marca']['prato']['prato'] == 'pão'
    fome = []; bl = 0                                       # o pão segura a fome por 12 blocos, mesmo com outro prato no dia seguinte; e o prato de hoje acaba com a noite
    for i in range(14):
        a = E['gente'][pid]['corpo']['fome']; quieto(ato.passa, E, pid, 1, 'esperar', para=False); fome.append(E['gente'][pid]['corpo']['fome'] - a)
        if i == 6: E['gente'][pid]['corpo'].update(cansaco=0, sono=0, fome=1); quieto(cozinha.come, E, pid, 'assado')
    R['o pão segura a fome por 12 blocos, e o prato de amanhã não o corta'] = sum(x > 0 for x in fome[:6] + fome[7:12]) == 0 and sum(x > 0 for x in fome[12:]) >= 1
    E, pid = mundo(); E['gente'][pid]['corpo'].update(fome=1); quieto(cozinha.come, E, pid, 'assado'); d = E['relogio']['dia']
    while (E['relogio']['dia'], E['relogio']['bloco']) < (d + 1, 1): quieto(ato.passa, E, pid, 1, 'esperar', para=False)
    noite = cozinha.vale(E, E['gente'][pid], 'folego'); quieto(ato.passa, E, pid, 1, 'esperar', para=False); R['o prato vale até o fim da noite, e não o dia seguinte'] = bool(noite) and not cozinha.vale(E, E['gente'][pid], 'folego')
    R['o estado inteiro'] = not estado.valida(E); return _fim('BA8 O PRATO DO DIA', R)


def ba9():
    E, pid = mundo(); R = {'abaixo do Épico não há': bool(recusa(alquimia.fazer, E, pid, 'sangue', 'Raro')), 'não entra nas listas que se varrem do Comum para cima': all(estado.bem_conhecido(M.materia(x, 0)) for x in M.POCOES) and 'sangue' not in W.RECEITAS}; a = nasce(E, pid, 'elixir', 3, pocao='sangue'); b = nasce(E, pid, 'elixir', 3, pocao='sangue'); R['pede o atributo, e diz antes a chance do Vigor e o que a recusa custa'] = all(t in (recusa(alquimia.beber, E, pid, a) or '') for t in ('Diga o atributo', '% (Vigor contra', 'a metade do treino', 'Nada mudou'))
    f0 = E['gente'][pid]['atributos']['Força']; quieto(alquimia.beber, E, pid, a, None, 'Força'); R[f"a Força sobe ({f0} → {E['gente'][pid]['atributos']['Força']})"] = E['gente'][pid]['atributos']['Força'] > f0
    R['um de cada categoria na vida'] = 'uma vez na vida' in (recusa(alquimia.beber, E, pid, b, None, 'Força') or ''); R['o estado inteiro'] = not estado.valida(E); return _fim('BA9 O ELIXIR DE SANGUE', R)


def ba10():
    E, pid = mundo(False); m0 = prata(E); quieto(bancada.entrada, E); R = {'a prata é a mesma': prata(E) == m0, 'o estado inteiro': not estado.valida(E), 'a segunda vez recusa': 'não roda duas vezes' in (recusa(bancada.entrada, E) or '')}
    L = [k for k, l in E['lugares'].items() if l.get('pop')]; cap = next(k for k in L if E['lugares'][k]['tipo'] == 'capital'); est = E['lugares'][cap]['estoque']; R['a capital tem as dez poções e as pedras'] = all(est.get(f'{n}:0') for n in B.NOVAS) and sum(1 for n in B.PEDRAS if est.get(f'{n}:0')) >= 5
    R['todo lugar com botica tem as novas'] = all(E['lugares'][k]['estoque'].get('fogo:0') for k in L if (E['lugares'][k].get('botica') or 0) >= 1); import ato; est['fogo:0'] = 0
    for _ in range(40): E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); quieto(ato.esperar, E, pid, 6)
    R[f"em 40 dias a prateleira repõe o frasco ({E['lugares'][cap]['estoque'].get('fogo:0')})"] = E['lugares'][cap]['estoque'].get('fogo:0', 0) >= 1; R['a mesa cabe: até 2.000 bytes'] = len('\n'.join(bancada.mesa(E) + encomendas.mesa(E) + cozinha.mesa(E)).encode()) <= 2000
    return _fim('BA10 A ENTRADA NO SAVE', R)


def ba11(n):
    R = {}; out = []
    for nv, c in ((5, 0), (50, 2)):
        its = {'cura': dict(carga={f'cura:{c}': 1}), **{k: dict(carga={f'{k}:{c}': 1}) for k in ('fôlego', 'fogo', 'ácido', 'fumo', 'visgo')}, **{f'pedra de {k}': dict(pedras=[(f'pedra de {k}:{c}', k, c)]) for k in ('seta', 'escudo', 'medo') + (('lança-de-fogo', 'raio') if c else ())}, 'brasa': dict(oleo='brasa')}
        for nm, kw in its.items():
            v = 0; luta.semente(5)
            for i in range(n):
                a = P._g('A', None, nv, c, c, 'igual', 'espada'); b = P._g('B', None, nv, c, c, 'igual', 'espada'); x = copy.deepcopy(kw); ol = x.pop('oleo', None); a.update(x)
                if ol: a['equip']['arma']['veneno'] = dict(cat=c, tipo=ol, ate=99)
                S = luta.nova([a] if i % 4 < 2 else [b], [b] if i % 4 < 2 else [a], 'perto' if i % 2 else 'longe', quieto=True); luta.corre(S); v += 0.5 if S['fim'] not in ('A', 'B') else (S['fim'] == 'A') == (i % 4 < 2)
            d = 100 * v / n - 50; out.append(f'{nm} {T.CATS[c][:3]} {d:+.0f}'); folga = 100 / n ** 0.5; R[f'{nm} {T.CATS[c]} {d:+.1f}'] = -4 - folga <= d <= 16 + folga
    nome, deu, ok = _fim('BA11 A FAIXA NA LUTA', R); return nome, deu + ' · ' + ' · '.join(out), ok


def provas(n=200):
    out = []
    for f in (ba1, ba2, ba3, ba4, ba5, ba6, ba7, ba8, ba9, ba10, lambda: ba11(n)):
        try: out.append(f())
        except SystemExit as e: out.append((getattr(f, '__name__', 'BA').upper(), f'QUEBROU: {e}', False))
        except Exception as e: import traceback; out.append((getattr(f, '__name__', 'BA').upper(), f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()[:200]}', False))
    return out


if __name__ == '__main__':
    res = provas(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 200)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
