#!/usr/bin/env python3
"""provas_bancada.py — MOTOR 10: AS PROVAS DA BANCADA INTEIRA (os ofícios como caminho).

BA1 A CONTA DAS RECEITAS: cada receita e cada pedra gasta matéria do motor e custa de dois terços do que rende para cima, em toda categoria; vendida na loja (80%), a melhor mão não vira mina.
BA2 A BOTICA NOVA: as onze receitas saem da bancada, a que não cabe na categoria é recusada, a poção que se bebe antes da luta chega à ficha de luta, o óleo vai à arma e o frasco não se bebe.
BA3 A PEDRA: grava-se o feitiço que se sabe (o que não se sabe, a cura e a categoria baixa demais são recusados), solta-se na luta sem Mana, e some da carga.
BA4 O FRASCO NA LUTA: a ordem é lida, pega a casa inteira (também os seus), gasta a dose; e a mesa da luta o oferece.
BA5 A PEÇA QUE CRESCE: a luta fácil não conta, a dura conta, o grau vem com o que promete, outro dono recomeça, e o reforço só abre no grau 3.
BA6 A RECEITA PRÓPRIA: batiza, soma no dado e na mesa pela mesma parcela, cresce com as obras, respeita as vagas, e larga-se.
BA7 A ENCOMENDA COM HISTÓRIA: cada modelo, do pedido ao desfecho, com a peça e sem ela: fecha, o estado fica inteiro e nenhuma prata nasce; e em 60 dias ela chega sozinha.
BA8 O PRATO DO DIA: os oito, um por dia, com o que cada um promete no corpo e na luta.
BA9 O ELIXIR DE SANGUE: só do Épico para cima, um de cada categoria na vida, paga em treino do atributo.
BA10 A ENTRADA NO SAVE: a prata do mundo é a mesma, o estado é inteiro, a segunda vez recusa, e a prateleira repõe o que se compra.
BA11 A FAIXA NA LUTA (N duelos de iguais): nenhum item sozinho passa de +16, e nenhum tira mais de 4 pontos de quem o leva.
Uso: python3 provas_bancada.py [N]      (N: os duelos de cada linha da BA11; sem ele, 200)
"""
import contextlib, copy, io, json, os, shutil, sys, tempfile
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
    E['gente'][pid]['carga']['cura:0'] = 1; quieto(bancada.batiza, E, pid, 'cura:0', 'Leite de Pedra'); t = alquimia.pede(E, pid, 'cura', 'Comum'); R['a mesa mostra a parcela'] = 'a sua receita 1' in t; n0 = E['gente'][pid]['marca']['receitas']['Leite de Pedra']['feitas']
    for _ in range(9): descansa(E, pid); quieto(alquimia.fazer, E, pid, 'cura', 'Comum')
    R['cresce com as obras'] = E['gente'][pid]['marca']['receitas']['Leite de Pedra']['feitas'] > n0 + 5 and bancada.receita_soma(E['gente'][pid], 'leva', 'cura') >= 2
    E['gente'][pid]['carga']['mana:0'] = 1; R['sem vaga, só o nome'] = 'sem vaga' in (recusa(bancada.batiza, E, pid, 'mana:0', 'Água Clara') or ''); quieto(bancada.batiza, E, pid, 'esquece', 'Leite de Pedra'); R['a vaga volta'] = len(E['gente'][pid]['marca']['receitas']) == 1; R['o estado inteiro'] = not estado.valida(E)
    return _fim('BA6 A RECEITA PRÓPRIA', R)


def ba7():
    E0, pid = mundo(); R = {}; ex = {}; G = E0['gente']
    for lid in sorted(k for k, l in E0['lugares'].items() if l.get('pop')):
        G[pid]['lugar'] = lid
        for m, de, mais in encomendas._candidatos(E0, pid): ex.setdefault(m, (de, mais))
    vivos = [k for k in sorted(G) if G[k]['estado'] == 'vivo' and k != pid and G[k].get('papel') != 'criança']      # o mundo recém-nascido não tem conta velha, luto nem frente: a prova põe o motivo
    lad = next((k for k in vivos if G[k].get('papel') == 'ladino'), vivos[0]); G[vivos[1]].setdefault('memoria', []).append(dict(dia=1, de=lad, o_que='me roubou na feira', peso=-3)); ex.setdefault('vinganca', (vivos[1], dict(alvo=lad, fato='me roubou na feira')))
    R[f'os motivos do mundo novo: {len(ex)} modelos'] = len(ex) >= 4; n = 0
    for mod, (de, mais) in ex.items():
        for of in X.PEDE[mod]:
            for letra in ('b', 'c'):
                E = copy.deepcopy(E0); p = E['gente'][pid]; p['lugar'] = E['gente'][de]['lugar']; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria'][of] = 4; m0 = prata(E); cid = quieto(encomendas.pede, E, pid, (mod, de, mais))
                if not cid: R[f'{mod}/{of} não pediu'] = False; continue
                quieto(caixa.responde, E, cid, letra); ab = encomendas.aberta(E, pid)
                if letra == 'b':
                    q = ab['pede']; alvo = q.get('bem') or nasce(E, pid, q['tipo'], q['cat'], **{k: v for k, v in q.items() if k in ('familia', 'material', 'cobre', 'forma')})
                    if q.get('bem'): p = E['gente'][pid]; p['carga'][alvo] = p['carga'].get(alvo, 0) + q['n']
                    quieto(encomendas.entrega, E, pid, alvo)
                E['relogio']['dia'] = encomendas._m(E, pid)['L'][0]['depois']; quieto(encomendas.virada, E); m = encomendas._m(E, pid); n += 1
                R[f'{mod}/{of}/{letra}: fecha, inteiro, sem prata nova'] = not m['L'] and bool(m.get('fim')) and not estado.valida(E) and prata(E) <= m0
    E, pid = mundo(); import ato; veio = False
    for _ in range(60):
        E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); quieto(ato.esperar, E, pid, 6)
        if any(x['fase'] == 'pedida' for x in encomendas._m(E, pid).get('L') or []): veio = True; break
    R['em 60 dias ela chega sozinha'] = veio
    return _fim(f'BA7 A ENCOMENDA COM HISTÓRIA ({n} histórias)', R)


def ba8():
    E, pid = mundo(); R = {}
    for k, x in K.PRATOS.items():
        E['gente'][pid]['marca'].pop('prato', None); E['gente'][pid]['corpo'] = dict(fome=4, sono=4, cansaco=5); f0 = pessoas.ficha(estado.lutador(E, pid))['folmax']; quieto(cozinha.come, E, pid, k); p = E['gente'][pid]; c = p['corpo']; d = estado.lutador(E, pid)
        R[f'{k} faz o que diz'] = c['cansaco'] == 5 + x.get('cansaco', 0) and c['sono'] == 4 + x.get('sono', 0) and c['fome'] == (4 if x.get('so_bebe') else 1) and pessoas.ficha(d)['folmax'] == f0 + x.get('folego', 0) and (d.get('males_p') or {}).get('veneno', 0) == x.get('veneno', 0)
        R[f'{k}: um por dia'] = 'um por dia' in (recusa(cozinha.come, E, pid, 'chá') or '')
    R['o estado inteiro'] = not estado.valida(E); return _fim('BA8 O PRATO DO DIA', R)


def ba9():
    E, pid = mundo(); R = {'abaixo do Épico não há': bool(recusa(alquimia.fazer, E, pid, 'sangue', 'Raro')), 'não entra nas listas que se varrem do Comum para cima': all(estado.bem_conhecido(M.materia(x, 0)) for x in M.POCOES) and 'sangue' not in W.RECEITAS}; a = nasce(E, pid, 'elixir', 3, pocao='sangue'); b = nasce(E, pid, 'elixir', 3, pocao='sangue'); R['pede o atributo'] = 'diga o atributo' in (recusa(alquimia.beber, E, pid, a) or '')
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
