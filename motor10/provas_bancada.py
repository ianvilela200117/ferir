#!/usr/bin/env python3
"""provas_bancada.py — MOTOR 10: AS PROVAS DA BANCADA INTEIRA (os ofícios como caminho).

BA1 A CONTA DAS RECEITAS: cada receita e cada pedra gasta matéria do motor e custa de dois terços do que rende para cima, em toda categoria; vendida na loja (80%), a melhor mão não vira mina.
BA2 A BOTICA NOVA: as onze receitas saem da bancada, a que não cabe na categoria é recusada, a poção que se bebe antes da luta chega à ficha de luta, o óleo vai à arma e o frasco não se bebe; a cinza e o sapo
    valem contra todo fogo e todo veneno que o motor tem, e a mesa só os oferece quando o fogo ou o veneno já se viu (o que o mago sabe é do Mestre).
BA3 A PEDRA: grava-se o feitiço que se sabe (o que não se sabe, a cura e a categoria baixa demais são recusados), solta-se na luta sem Mana, e some da carga.
BA4 O FRASCO NA LUTA: a ordem é lida, pega a casa inteira (também os seus), gasta a dose; e a mesa da luta o oferece; cada um faz o que a frase dele diz (o fogo queima, o ácido gasta e expõe, o visgo prende, o fumo cega).
BA5 A PEÇA QUE CRESCE: a luta fácil não conta, a dura conta, o grau vem com o que promete, outro dono recomeça, e o reforço só abre no grau 3.
BA6 A RECEITA PRÓPRIA: batiza, soma no dado e na mesa pela mesma parcela, cresce com as obras, respeita as vagas, e larga-se.
BA7 A ENCOMENDA COM HISTÓRIA: as sete, do pedido ao desfecho (entregue, recusada, prometida e não entregue, com quem pediu morto, e com quem fez morto): fecha, o estado fica inteiro e nenhuma prata nasce; a obra tem de ser
    da mão dele; em todo lugar há quem peça ao alcance; `oficio.py entrega` funciona num processo novo; e em 60 dias ela chega sozinha.
BA8 O PRATO DO DIA: os oito, um por dia, com o que cada um promete no corpo e na luta; o que hoje não faria nada não gasta a matéria; o pão de estrada dura os dois dias dele.
BA9 O ELIXIR DE SANGUE: só do Épico para cima, um de cada categoria na vida, paga em treino do atributo; o atributo se confere antes do gole, e sem ele a chance do Vigor é dita e nada rola.
BA10 A ENTRADA NO SAVE: a prata do mundo é a mesma, o estado é inteiro, a segunda vez recusa, e a prateleira repõe o que se compra.
BA11 A FAIXA NA LUTA (N duelos de iguais): nenhum item sozinho passa de +16, e nenhum tira mais de 4 pontos de quem o leva.
BA12 A LINHA DE COMANDO: o nome como se fala (várias palavras, sem acento, a categoria no feminino) vale na botica, no óleo, na pedra, no beber e na luta; o que não se leva se recusa com o que se leva; e cada
    ordem que a bancada de agora escreve abre a obra que promete.
BA13 O REFORÇO: arma, escudo, malha, couro e foco sobem de categoria com o nome, a história, os efeitos e o lugar no corpo; a peça sem nome próprio troca só a categoria do nome; outra peça é recusada.
BA14 A ENCOMENDA NÃO É MINA: em todo lugar, para todo ofício e toda mão, o que ela paga além da matéria, no ritmo dela, fica na faixa da casa.
Uso: python3 provas_bancada.py [N]      (N: os duelos de cada linha da BA11; sem ele, 200)
"""
import contextlib, copy, io, json, os, shutil, subprocess, sys, tempfile
import tabelas as T, tabelas_mundo as M, tabelas_magia_mundo as W, tabelas_mercado as C, tabelas_bancada as B, tabelas_encomendas as X, tabelas_cozinha as K
import estado, bancada, encomendas, cozinha, alquimia, encanto, oficio, luta, agora, pessoas, caixa, mercado
import provas as P
from itens import item


GENERO = __import__('re').compile(r'\b(ele|ela|dele|dela|nele|nela)\b')      # o motor não sabe o gênero de ninguém (a encomenda e a obra são "ela" de direito: a BA7 tira essas duas frases)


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
            g = max(1, T.FEITICOS[f]['grau']); custo = sum(C.base(f'{a}:{c}') * q for a, q in B.PEDRA_MATERIA.items()); vale = B.PEDRA_RENDE[g] * C.base(f'pedra de {f}:{c}'); R[f'pedra de {f} {T.CATS[c]}: {custo / vale:.2f}'] = custo / vale >= 0.66; pior = max(pior, (0.8 * vale - custo) / __import__('tabelas_oficio').blocos(c) / 6 ** c)
    R[f'com 80% da loja e nenhuma leva perdida, o bloco rende no máximo {pior:.1f} de prata na Comum'] = pior <= 1.7      # 3,5 blocos por dia: 5,6 antes do que se perde; com 83% de acerto a conta cai abaixo de 3
    return _fim('BA1 A CONTA DAS RECEITAS', R)


def _pele():
    """(a BA2) quem bebeu cinza ou sapo leva a parte a menos de cada fogo e de cada veneno do motor: o sopro do dragão, o corpo que arde e a ferida que ele abre, todo feitiço de fogo, o óleo de brasa, o espinho e o enxame"""
    import magia; import tabelas_magia as TM; R = {}; g = lambda n, **k: dict(P._g(n, None, 10, 0, 0, 'igual', 'espada'), **k); mal = lambda m, c=2: {m: B.RESISTE[c]} if m else {}
    def par(males, outro, x=1, **k):
        luta.semente(7); S = luta.nova([g('Rui', controla=True, **k)], [outro], 'perto', quieto=True); f, e = S['L']; f['pv'] = f['pvmax'] = 9000; f['x'], e['x'] = 0, x; f['males'] = dict(males); return S, f, e
    def tira(males, outro, faz):
        t = 0
        for s in range(30): S, f, e = par(males, outro); luta.semente(s); pv = f['pv']; quieto(faz, S, f, e); t += pv - f['pv']
        return t
    menos = lambda m, outro, faz: (lambda a, b: a > 0 and abs(b / a - (1 - B.RESISTE[2])) < 0.04)(tira({}, outro, faz), tira(mal(m), outro, faz)); dr, el = dict(bicho='dragão', nome='Fera'), dict(bicho='elemental-do-fogo', nome='Fera'); sopra = lambda S, f, e: luta.golpe(S, e, f, e['sopro'], livre='o sopro')
    R['o sopro do dragão fere pela metade quem bebeu a cinza Rara; o da serpe, que não é fogo, fere igual'] = menos('fogo', dr, sopra) and tira({}, dict(bicho='serpe', nome='Fera'), sopra) == tira(mal('fogo'), dict(bicho='serpe', nome='Fera'), sopra) > 0
    R['e o corpo que arde devolve a metade'] = menos('fogo', el, lambda S, f, e: magia.fogo_de_volta(S, f, e, dict(distancia=False)))
    fogos = [k for k, v in TM.FEITICOS.items() if v.get('elem') == 'fogo' and v.get('dado')]; R[f'e os {len(fogos)} feitiços de fogo também'] = len(fogos) >= 4 and all(menos('fogo', g('Mau'), lambda S, f, e, k=k: magia.fere(S, e, f, 100, False, k, 0)) for k in fogos)
    def ferida(m): S, f, e = par(mal(m) if m else {}, el); quieto(luta._ferida, S, f, 'braços', False, dict(efeitos={}, queima=True, corpo=True), 200); return f['sangra'][0]
    def oleo(m): S, f, e = par(mal(m) if m else {}, g('Mau')); e['arma']['banho'] = dict(tipo='brasa', cat=0, n=3); S['quieto'] = False; quieto(bancada.oleo_feriu, S, e, f, e['arma'], 100); return f['filetes'][0][0], ' '.join(map(str, S['log']))
    R['e a ferida que ele abre queima a metade'] = ferida('fogo') == int(ferida(None) / 2); (q0, _), (q1, t1) = oleo(None), oleo('fogo'); R[f'e o óleo de brasa queima a metade ({q0} e {q1}), e a mesa diz o que ficou'] = q1 == int(q0 / 2) and f'({q1} por rodada)' in t1
    def envenena(m, k):
        for s in range(60):
            S, f, e = par(mal(m) if m else {}, g('Mau', feiticos=[k], tradicao='verde'), 2); luta.semente(s); quieto(magia.resolve, S, e, k, *(('Rui',) if TM.FEITICOS[k]['tipo'] == 'dano' else (None, f['x'])))
            if f['veneno']: return f['veneno'][0]
    R['o sapo segura o veneno do espinho e o do enxame'] = all(envenena('veneno', k) == max(1, int(envenena(None, k) * (1 - B.RESISTE[2]))) for k in ('espinho', 'enxame'))
    oferta = lambda S, f: {str(o.get('ordem')) for o in agora.opcoes(S, f)}; tem = {'cinza:0': 1, 'sapo:0': 1}; mago = lambda *k: g('Mau', feiticos=list(k), tradicao='arcano'); S, f, e = par({}, mago('seta', 'lança-de-fogo'), 6, carga=dict(tem)); antes = oferta(S, f); quieto(magia.resolve, S, e, 'lança-de-fogo', 'Rui'); depois = oferta(S, f)
    R['a mesa não conta que o mago sabe um feitiço de fogo: a cinza só se oferece depois que ele o lança'] = 'beber cinza' not in antes and 'beber cinza' in depois; S, f, e = par({}, mago('seta', 'bola-de-fogo'), 6, carga=dict(tem)); e['canaliza'] = dict(nome='bola-de-fogo'); c1 = 'beber cinza' in oferta(S, f)
    S, f, e = par({}, dr, 6, carga=dict(tem)); c2 = oferta(S, f); S, f, e = par({}, dict(bicho='serpe', nome='Fera'), 6, carga=dict(tem)); c3 = oferta(S, f); R['ou quando ele o canaliza, e contra o dragão; contra a serpe, a de sapo'] = c1 and 'beber cinza' in c2 and 'beber cinza' not in c3 and 'beber sapo' in c3
    return R


def ba2():
    E, pid = mundo(); R = _pele()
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
    p = E['gente'][pid]; p['carga'].update({'cinza:0': 3, 'cinza:2': 1, 'coruja:0': 2, 'brasa:0': 3, 'brasa:1': 1}); p['marca']['doses'] = {}; c0 = dict(p['carga']); por = [recusa(alquimia.beber, E, pid, 'cinza:0'), recusa(alquimia.beber, E, pid, 'coruja:0'), recusa(bancada.passa_oleo, E, pid, 'brasa', cat=0)]
    R['a mesma poção e o mesmo óleo outra vez no mesmo bloco se recusam, e a dose fica'] = all('Nada mudou' in (t or '') for t in por) and E['gente'][pid]['carga'] == c0; quieto(alquimia.beber, E, pid, 'cinza:2'); E['relogio']['bloco'] = (E['relogio']['bloco'] + 1) % 6
    R['a poção mais fraca não toma o lugar da mais forte, e o óleo melhor entra'] = 'mais forte' in (recusa(alquimia.beber, E, pid, 'cinza:0') or '') and (estado.lutador(E, pid).get('males_p') or {}).get('fogo') == B.RESISTE[2] and 'Incomum' in quieto(bancada.passa_oleo, E, pid, 'brasa')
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
    import tabelas_classes as TC; c = TC.gera(E['relogio']['semente'], 'riscador', []); pede = lambda cat: bancada.pedra_pede(E, pid, 'escudo', cat)[2:]; antes = pede('Comum'), pede('Incomum')      # (o jogador de ofício) a Pedra que Lembra do Riscador só valia na peça gravada, e não na pedra
    E['gente'][pid]['classe'] = dict(chave='riscador', nome=c['nome'], rar=c['rar'], desde=1, via='mestre', degrau=0, voto=None, apagada=None, linha=[], P=list(c['P']), ps=list(c['ps'])); rec = pede('Comum'), pede('Incomum'); E['gente'][pid]['classe']['degrau'] = 1; firme = pede('Comum')
    R['a Pedra que Lembra vale na pedra: um bloco a menos, e com um bloco só, da Firmada em diante, metade da essência'] = rec[0] == antes[0] and rec[1] == (antes[1][0], antes[1][1] - 1) and firme[1] == antes[0][1] and all(firme[0][b] == -(-q // 2) for b, q in antes[0][0].items())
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
    R['a casa longe de toda gente é recusada, e os próprios pés também: o turno não se perde'] = 'não há ninguém perto' in (recusa(luta.ordem, S, 'Rui: atirar fogo casa 99') or '') and all('próprios pés' in (recusa(luta.ordem, S, o) or '') for o in (f"Rui: atirar fogo casa {f['x']}", 'Rui: atirar fogo em Rui'))
    S, f = abre({'fogo:0': 1, 'fôlego:0': 1}); R['"atirar o frasco de fogo em", "beber folego" e "beber poção de fôlego" valem'] = not any(recusa(luta.ordem, S, 'Rui: ' + o) for o in ('atirar o frasco de fogo em Mau 1', 'beber folego', 'beber poção de fôlego'))
    R['a recusa de beber não oferece o frasco'] = 'fogo' not in (recusa(luta.ordem, S, 'Rui: beber cura') or 'fogo')
    def voa(n, c, serve):                                   # dois inimigos e um dos seus na mesma casa; a semente em que o frasco pega os três
        for s in range(400):
            luta.semente(s); S = luta.nova([g('Rui', controla=True, carga={f'{n}:{c}': 1}), g('Tilo')], [g('Mau'), g('Pior')], 'perto', quieto=True); f, *al = S['L']; f['x'] = 0; S['r'] = 1
            for e in al: e['x'] = 2; e['pv'] = e['pvmax'] = 900
            quieto(bancada.atira, S, f, f'{n}:{c}', 2)
            if all(serve(e) for e in al): return S, al
        return None, []
    dur = lambda S, e: S['itens'][e['partes']['tronco']['item']]['dur']
    for c in range(3):
        S, al = voa('ácido', c, lambda e: e['pv'] < e['pvmax']); d = B.FRASCOS['ácido']['gasta'][c]
        R[f'o ácido {T.CATS[c]} fere os três da casa, o seu também, gasta {d} da armadura de cada um e os deixa expostos só até o fim da rodada'] = bool(al) and all(dur(S, e)[1] - dur(S, e)[0] == d and e['exposto'] == S['r'] for e in al)
        S, al = voa('fumo', c, lambda e: (e.get('est') or {}).get('cego')); R[f'o fumo {T.CATS[c]} cega os três por {B.FRASCOS["fumo"]["cego"][c]}'] = bool(al) and all(e['est']['cego'] == B.FRASCOS['fumo']['cego'][c] for e in al)
    S, al = voa('visgo', 0, lambda e: (e.get('est') or {}).get('preso')); R['o visgo prende os três por 2 turnos'] = bool(al) and all(e['est']['preso'] == B.FRASCOS['visgo']['preso'] for e in al)
    S, al = voa('fogo', 0, lambda e: e['pv'] < e['pvmax']); _, a2 = voa('fogo', 2, lambda e: e['pv'] < e['pvmax'] and (not e['feridas'] or e.get('queimando'))); R['o fogo fere os três, e a ferida que ele abre queima'] = len(al) == len(a2) == 3
    luta.semente(3); S = luta.nova([g('Rui', controla=True)], [g('Mau')], 'perto', quieto=True); quieto(bancada._mg().fere, S, S['L'][0], S['L'][1], 40, True, 'frasco-fogo', 0, True); R['a queimadura do frasco fica escrita como fogo'] = bool(S['L'][1]['feridas']) and bool(S['L'][1].get('queimando'))
    luta.semente(3); S = luta.nova([g('Rui', controla=True, carga={'fumo:0': 9})] + [g(f'Amigo {i}') for i in range(4)], [g('Mau'), g('Pior')], 'perto', quieto=True); f, *al = S['L']; f['x'] = 0; pegos = []      # seis na casa: o vidro pega quatro, e o alvo dito é sempre um deles
    for i in range(8):
        S['r'] = i + 1
        for e in al: e['x'] = 2; e['est'] = {}
        quieto(bancada._mg().faz, S, f, bancada.vai(S, f, dict(bem='fumo', alvo='Mau'))); pegos.append([e['nome'] for e in al if (e.get('est') or {}).get('cego')])
    R['com seis na casa, o frasco pega quatro, sempre o alvo dito, e os outros à sorte'] = all(len(x) == 4 and 'Mau' in x for x in pegos) and len({tuple(x) for x in pegos}) > 1
    return _fim('BA4 O FRASCO NA LUTA', R)


def ba5():
    E, pid = mundo(); R = {}; a = nasce(E, pid, 'arma', 1, familia='espada'); estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == 'arma'] + [['item', a, 'uso', 'poe', 'arma']], quem=[pid])
    f = dict(estado='pe', lado='A', partes={}, escudo=None)
    def luta_(d, fim='A'):
        S = dict(mundo=True, dureza={'A': d, 'B': 1}, fim=fim, usadas=[a], itens={a: dict(id=a, dur=[9, 10])}); ef = bancada.volta(E, S, f, pid)
        if ef: estado.aplica(E, 'mestre', ef, texto='a volta')
        return S.get('hab_mesa') or []
    luta_(1); R['a luta fácil não conta'] = not bancada.laco(E['gente'][pid], a); [luta_(3) for _ in range(2)]; R['4 pontos ainda não é grau'] = bancada.laco_grau(E['gente'][pid], a) == 0
    ac = lambda: pessoas.ficha(estado.lutador(E, pid))['arma']['acerto']; ac0 = ac(); diz = luta_(3); R['o grau 1 faz a espada acertar mais, e avisa'] = bancada.laco_grau(E['gente'][pid], a) == 1 and ac() > ac0 and bool(diz)
    livres = E['itens']['itens'][a].get('efeitos_livres') or 0; [luta_(3, 'B') for _ in range(6)]; R['vitória dura vale para o grau 2'] = bancada.laco_grau(E['gente'][pid], a) == 2 and (E['itens']['itens'][a].get('efeitos_livres') or 0) == livres + 1
    R['o reforço ainda não abre'] = bool(recusa(oficio.forjar, E, pid, oficio.molde('arma', 2, familia='espada'), reforca=a)); [luta_(3) for _ in range(15)]; R['40 pontos sem a vitória de dureza 4 não bastam'] = bancada.laco_grau(E['gente'][pid], a) == 2
    luta_(4); R['com ela, o grau 3'] = bancada.laco_grau(E['gente'][pid], a) == 3; descansa(E, pid); r = quieto(oficio.forjar, E, pid, oficio.molde('arma', 2, familia='espada'), reforca=a, blocos=0); R['e o reforço abre'] = bool(r.get('obra'))
    b = nasce(E, pid, 'arma', 1, familia='lança'); it = lambda: E['itens']['itens'][b]; E['gente'][pid]['marca']['laco'] = {b: dict(n=B.LACO[1] - 1, grau=1, forte=0)}; estado.aplica(E, 'vestir', [['item', a, 'uso', 'poe', None], ['item', b, 'uso', 'poe', 'arma']], quem=[pid]); a = b
    luta_(3); tinha = (it().get('teto_efeitos'), it().get('efeitos_livres')); R['a vaga se larga pela ordem, e a peça que não tem laço é recusada'] = 'os pontos se perdem' in bancada.larga(E, pid, b) and not bancada.laco(E['gente'][pid], b) and 'nenhuma' in (recusa(bancada.larga, E, pid, b) or ''); ditas = [t for _ in range(9) for _, t in luta_(3)]
    R['largar e refazer o laço não dá o efeito outra vez, e a mesa não o promete'] = bancada.laco_grau(E['gente'][pid], b) == 2 and bool(tinha[1]) and (it().get('teto_efeitos'), it().get('efeitos_livres')) == tinha and 'efeito por escolher' not in ' '.join(ditas) and 'já tinha' in ' '.join(ditas)
    c = nasce(E, pid, 'escudo', 1); F = copy.deepcopy(E); F['gente'][pid]['marca']['laco'] = {b: dict(n=20, grau=2, forte=3), c: dict(n=40, grau=3, forte=4)}; ms = bancada.laco_mesa(F, pid)
    R['duas peças, uma linha só na mesa, com o que falta a cada uma'] = len(ms) == 1 and '20 de 40 pontos para o grau 3, e falta uma vitória de dureza 4 com ela' in ms[0] and f'aceita o reforço (`oficio.py forjar ... reforca={c}`)' in ms[0]
    R['a guardada que segura a vaga é dita, com a ordem que a abre; a que está em uso, não'] = f'fora de uso, segura uma das 2 vagas (`bancada.py larga {c}` abre a vaga)' in ms[0] and f'larga {b}' not in ms[0]
    G = copy.deepcopy(E); ps = [nasce(G, pid, t, 1, **kw) for t, kw in (('armadura', dict(material='malha', cobre=['cabeça'])), ('armadura', dict(material='malha', cobre=['tronco'])), ('escudo', {}))]; estado.aplica(G, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in G['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') and y['uso'] != 'arma'] + [['item', i, 'uso', 'poe', u] for i, u in zip(ps, ('veste', 'veste', 'escudo'))], quem=[pid])
    arma = next(i for i, y in G['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == 'arma'); G['gente'][pid]['marca'].pop('laco', None); so = lambda: [k for k in ps if bancada.laco(G['gente'][pid], k)]
    def vestido():                                          # uma luta dura com a arma, o elmo, a cota e o escudo
        S = dict(mundo=True, dureza={'A': 4}, fim='A', usadas=[arma], itens={k: dict(id=k, dur=[9, 10]) for k in [arma] + ps}); estado.aplica(G, 'mestre', bancada.volta(G, S, dict(estado='pe', lado='A', partes={'cabeça': dict(item=ps[0]), 'tronco': dict(item=ps[1])}, escudo=dict(item=ps[2])), pid), texto='a volta'); return so()
    seq = [vestido()]
    for k in (ps[0], ps[1]): bancada.larga(G, pid, k); seq.append(vestido())
    R['a peça largada não toma a vaga de volta: ela passa ao que ele usa e ainda não largou'] = seq == [[ps[0]], [ps[1]], [ps[2]]]
    outro = next(k for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid); R['outro dono recomeça do zero'] = not bancada.laco(E['gente'][outro], a); R['o estado inteiro'] = not estado.valida(E)
    for tipo, kw, uso in (('arma', dict(familia='martelo'), 'arma'), ('escudo', {}, 'escudo'), ('armadura', dict(material='malha', cobre=['tronco']), 'veste'), ('foco', dict(forma='cajado'), 'foco')):      # o grau 1 muda a ficha de luta em toda peça, só na mão do dono, e a mesa diz quanto
        E, pid = mundo(); E['gente'][pid]['atributos'].update({'Força': 40, 'Afinidade': 50}); x = nasce(E, pid, tipo, 1, **kw); nu = [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso')]
        estado.aplica(E, 'vestir', nu + [['item', x, 'uso', 'poe', uso]], quem=[pid]); F0 = pessoas.ficha(estado.lutador(E, pid)); mede = lambda F: {'arma': (F['arma'] or {}).get('acerto'), 'escudo': (F['escudo'] or {}).get('bonus'), 'armadura': (F['partes'].get('tronco') or {}).get('rd'), 'foco': pessoas.conj_ficha(F)[1]}[tipo]
        g_ = dict(estado='pe', lado='A', partes={'tronco': dict(item=x)} if tipo == 'armadura' else {}, escudo=dict(item=x) if tipo == 'escudo' else None); S = dict(mundo=True, dureza={'A': 5}, fim='A', usadas=[x] if tipo in ('arma', 'foco') else [], itens={x: dict(id=x, dur=[9, 10])})
        ou = next(k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != pid and p.get('papel') == 'aventureiro')
        def alheia():                                       # o que a mesma peça faz na mão de outra pessoa
            G = copy.deepcopy(E); nu = [['item', i, 'uso', 'poe', None] for i, y in G['itens']['itens'].items() if y.get('dono') == ou and y.get('uso')]; estado.aplica(G, 'mestre', nu + [['item', x, 'uso', 'poe', None], ['item', x, 'dono', 'poe', ou], ['item', x, 'uso', 'poe', uso]], texto='de mão em mão'); return mede(pessoas.ficha(estado.lutador(G, ou)))
        fora = lambda: __import__('magia_mundo').conjuracao(E, pid, 'arcano'); c0 = fora(); v0, a0 = mercado.valor(E['itens']['itens'][x]), alheia(); [estado.aplica(E, 'mestre', bancada.volta(E, S, g_, pid), texto='a volta') for _ in range(2)]; d0, d1 = mede(F0), mede(pessoas.ficha(estado.lutador(E, pid)))
        R[f'o grau 1 do laço muda a ficha de quem usa {tipo} ({d0:g} e {d1:g}), e a mesa diz o que dá'] = d1 > d0 and B.LACO_ASSENTA[tipo] in S['hab_mesa'][0][1]
        R[f'e {tipo} vale e serve a outra pessoa como antes'] = mercado.valor(E['itens']['itens'][x]) == v0 and alheia() == a0
        if tipo == 'foco': R['o foco lança com 1 a mais também fora da luta'] = fora() == c0 + 1
        if tipo == 'arma':                                  # a que a oficina já cortou para ele: o laço soma um grau, até o topo; e quem já tem nome não o ganha de novo
            fala = {}
            for gr in (2, 4):
                G = copy.deepcopy(E); y = G['itens']['itens'][x]; y.update(sob_medida=dict(dono=G['gente'][pid]['nome'], grau=gr, id=pid), nome='Dente'); G['gente'][pid]['atributos']['Força'] = 1; falta = lambda: pessoas._assenta(estado.lutador(G, pid)['equip']['arma'], estado.lutador(G, pid), False)[1]
                G['gente'][pid]['marca'].pop('laco'); q0 = falta(); Z = dict(S, hab_mesa=[]); [estado.aplica(G, 'mestre', bancada.volta(G, Z, g_, pid), texto='a volta') for _ in range(2)]; fala[gr] = (q0 - falta(), Z['hab_mesa'][0][1])
            R['a cortada para ele ganha mais um grau, e a que está no topo não o promete'] = fala[2][0] == 10 and 'pede 10 a menos do atributo, só com você' in fala[2][1] and fala[4][0] == 0 and 'já tinha' in fala[4][1] and 'batiza' not in fala[2][1] + fala[4][1]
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
    F = copy.deepcopy(E); p = F['gente'][pid]; p['marca']['correu'] = [f'leva|{x}' for x in ('mana', 'guarda', 'vigília', 'fôlego')]; f0 = p['fama']; p['marca']['receitas'] = {'Bafo': dict(tipo='leva', q='fogo', cat=0, efeitos=[], feitas=4, dia=1)}; ef = bancada.receita_feita(F, pid, 'leva', 'fogo'); estado.aplica(F, 'mestre', ef, texto='a 5ª obra da quinta receita')
    R['da quinta receita em diante, a notícia corre e a fama não'] = F['gente'][pid]['fama'] == f0 and any('Bafo é receita' in x['texto'] for x in F['mundo']['noticias'].values()) and 'de fama' not in bancada.receita_diz(E, pid, ef)
    F = copy.deepcopy(E); na_vila = len(bancada.receitas_mesa(F, pid)); F['gente'][pid]['marca']['caca'] = dict(ermo=next(iter(F['lugares']))); R['a linha das receitas é uma, e no ermo cala'] = na_vila == 1 and bancada.receitas_mesa(F, pid) == []
    E['gente'][pid]['carga']['mana:0'] = 1; R['sem vaga, só o nome'] = 'sem vaga' in (recusa(bancada.batiza, E, pid, 'mana:0', 'Água Clara') or ''); quieto(bancada.batiza, E, pid, 'esquece', 'Leite de Pedra'); R['a vaga volta'] = len(E['gente'][pid]['marca']['receitas']) == 1; R['o estado inteiro'] = not estado.valida(E)
    E, pid = mundo(); p = E['gente'][pid]; am = nasce(E, pid, 'amuleto', 0); fo = nasce(E, pid, 'foco', 0, forma='cajado'); conta = lambda E, o: linha(E, 'encanto', 'pede ' + o)[0]; antes = [conta(E, o) for o in ('amuleto Comum', 'foco cajado Comum', 'foco varinha Comum')]
    diz = [quieto(bancada.batiza, E, pid, am, 'Olho Bom'), quieto(bancada.batiza, E, pid, fo, 'Vara Torta')]; agora_ = [conta(E, o) for o in ('amuleto Comum', 'foco cajado Comum', 'foco varinha Comum')]
    R['o amuleto e o foco também: a receita soma no teste, e só na obra dela'] = all('+1 no teste' in t for t in diz) and all('a sua receita 1' in t for t in agora_[:2]) and agora_[2] == antes[2]
    for _ in range(9): descansa(E, pid); r = quieto(oficio.forjar, E, pid, oficio.molde('amuleto', 0))['texto'] if _ == 0 else r + quieto(oficio.forjar, E, pid, oficio.molde('amuleto', 0))['texto']
    R['e o dado usa a parcela, a conta cresce, e a 5ª corre o mundo'] = 'a sua receita 2' in r and E['gente'][pid]['marca']['receitas']['Olho Bom']['feitas'] >= 5 and 'amuleto|' in E['gente'][pid]['marca']['correu'] and 'corre o mundo: já a pedem pelo nome' in r
    F = copy.deepcopy(E); q = F['gente'][pid]; q['marca']['correu'] = []; pede_ = {}
    for t, x, of in (('amuleto', '', 'encanto'), ('armadura', 'malha', 'forja'), ('armadura', 'couro', 'couro'), ('escudo', '', 'forja'), ('arma', 'lança', 'forja'), ('leva', 'visgo', 'alquimia'), ('leva', 'veneno', 'alquimia'), ('foco', 'cajado', 'encanto')):
        q['maestria'].update({k: 0 for k in X.OFICIOS}); q['maestria'][of] = 4; q['marca'].update(correu=[f'{t}|{x}'], receitas={'Obra': dict(tipo=t, q=x, cat=0, efeitos=[], feitas=5, dia=1)}); de = next(k for k in sorted(F['gente']) if k != pid and F['gente'][k]['estado'] == 'vivo'); s = encomendas._peca_de(F, 'nome', of, de, 1, pid); falada = encomendas._receita_falada(q)
        pede_[t, x] = (bool(falada) and encomendas._da_receita(s, falada[1])) == bancada._pedivel(t, x) and (not falada or bool(encomendas.diz_peca(s) and encomendas._obra(F, pid, s)[3]))
    R[f'a que "já se pede pelo nome" se pede mesmo, e a que não se pede não o promete (caem: {[k for k, v in pede_.items() if not v]})'] = all(pede_.values()) and not bancada._pedivel('leva', 'veneno') and not bancada._pedivel('foco', 'cajado')
    ex_ = nasce(E, pid, 'elixir', 3, pocao='cura'); E['gente'][pid]['marca']['receitas'] = {}; R['o elixir que saiu da mão dele leva nome, e vira a receita da poção'] = '+1 no teste' in quieto(bancada.batiza, E, pid, ex_, 'Noite Curta') and 'a sua receita 1' in alquimia.pede(E, pid, 'cura', 'Comum') and not estado.valida(E)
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
    E0, pid = mundo(); R = {}; ex = _motivos(E0, pid); n = 0; so_ele = []; daqui = lambda E: E['gente'][pid]
    R[f'as sete histórias têm motivo (há {len(ex)}; a do lado só nasce com a variedade)'] = set(ex) | {'lado'} == set(X.MODELOS) | {'lado'} and len(ex) >= 7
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
                f0 = daqui(E)['fama']; na_mesa = encomendas.mesa(E); quieto(encomendas.virada, E); m = encomendas._m(E, pid); n += 1; ditos = na_mesa + (m.get('fim') or []) + encomendas.mesa(E) + [x['o_que'] for q in E['gente'].values() for x in q.get('memoria') or [] if x.get('de') == pid] + [x['texto'] for x in E['mundo']['noticias'].values()]; so_ele += [f'{h}: {t[:90]}' for t in ditos if GENERO.search(t.replace('O que saiu dela', '').replace('sem ela: ', ''))]
                if como == 'falta': k_ = 'o prazo que passou se diz na mesa, e o desfecho lembra'; R.setdefault(k_, True); R[k_] &= 'passou, e a obra não chegou' in ' '.join(na_mesa) and 'não a entregou' in m['fim'][-1]
                R[f'{h}: fecha, inteiro, sem prata nova'] = not m['L'] and bool(m.get('fim')) and not estado.valida(E) and prata(E) == m0
                if mod in ('filho', 'doente') and como in ('recusa', 'falta'): lb = [x['o_que'] for x in (E['gente'][de].get('memoria') or []) if x.get('de') == pid]; R.setdefault('quem aceitou e faltou não fica como quem disse não', True); R['quem aceitou e faltou não fica como quem disse não'] &= not any('a resposta foi não' in t for t in lb) if como == 'falta' else not any('não entregou' in t or 'não chegou' in t for t in lb)
                if mod == 'nome' and como == 'entrega': R.setdefault('o nome no mundo dá +2 no desfecho, e não mais', True); R['o nome no mundo dá +2 no desfecho, e não mais'] &= daqui(E)['fama'] - f0 in (0, 2)
    R[f'nenhum texto da mesa, da notícia ou da memória diz ele ou ela de quem o motor não sabe {so_ele[:2] or ""}'] = not so_ele
    de, mais = ex['doente']; W = copy.deepcopy(E0); W['gente'][pid]['lugar'] = W['gente'][de]['lugar']; tem = lambda: [z['alvo'] for t, k, z in encomendas._candidatos(W, pid) if t == 'doente' and k == de]; a1 = tem()      # (o jogador de ofício) quem ele curou da febre não adoece outra vez quatro dias depois
    estado.aplica(W, 'mestre', __import__('gente').lembra(W, mais['alvo'], pid, 'tirou a febre de mim', 3), texto='a prova: ele já tirou esta febre'); a2 = tem(); W['relogio']['dia'] += __import__('tabelas_porta').FEBRE_VOLTA; R['de quem ele já curou a febre, ninguém pede remédio logo em seguida; passados os dias, pede'] = a1 == [mais['alvo']] and mais['alvo'] not in a2 and tem() == a1
    R.update(_encomenda_de_perto(E0, pid, ex)); R.update(_encomenda_a_risca(E0, pid, ex)); E, pid = mundo(); import ato; veio = False
    for _ in range(60):
        E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); quieto(ato.esperar, E, pid, 6)
        if any(x['fase'] == 'pedida' for x in encomendas._m(E, pid).get('L') or []): veio = True; break
    R['em 60 dias ela chega sozinha'] = veio
    E, pid = mundo(); casa = E['gente'][pid]['lugar']; ermo = next(k for k, l in sorted(E['lugares'].items()) if isinstance(l, dict) and not l.get('pop')); m = lambda: encomendas._m(E, pid).get('L') or []      # quem está no ermo não tem porta onde se bata: o pedido espera a volta
    E['gente'][pid]['marca']['encomendas'] = dict(L=[], prox=0); E['gente'][pid]['marca']['caca'] = dict(ermo=ermo); quieto(encomendas.virada, E); la = m(); E['gente'][pid]['marca'].pop('caca'); quieto(encomendas.virada, E)
    R['o pedido não chega a quem está no ermo, e vem quando ele volta'] = not la and len(m()) == 1 and E['gente'][pid]['lugar'] == casa
    return _fim(f'BA7 A ENCOMENDA COM HISTÓRIA ({n} histórias)', R)


def _encomenda_a_risca(E0, pid, ex):
    """o que o texto promete e o dado não vê: por inimigo ninguém pede remédio nem guarda luto; a bolsa que encolheu paga o que tem, e diz; a receita que corre traz a encomenda sem a fama; e o que a obra fez longe só chega à mesa com a notícia"""
    import regiao
    R = {}; mau = []; n = 0; capital = next(k for k, l in E0['lugares'].items() if l.get('tipo') == 'capital')      # o que se pede, a mão de quem ouve faz: a ordem que a mesa escreve abre a obra, com qualquer saber de feitiço
    for mod, (de, mais) in ex.items():
        for of in X.PEDE[mod]:
            for sabe in ((['seta'], ['escudo', 'medo'], ['luz']) if of == 'encanto' else (['luz'],)):
                E = copy.deepcopy(E0); p = E['gente'][pid]; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria'][of] = 4; p['feiticos'] = list(sabe); E['gente'][de]['moedas'] = 300; quieto(caixa.responde, E, quieto(encomendas.pede, E, pid, (mod, de, mais)), 'a'); o = encomendas.como_faz(encomendas.aberta(E, pid)['pede'])
                descansa(E, pid); na_mesa = f'`{o}`' in ' '.join(encomendas.mesa(E)); E['gente'][pid]['lugar'] = capital; n0 = E['itens']['oseq']; por = linha(E, *o.split('.py ', 1))[1]; n += 1
                if por or E['itens']['oseq'] != n0 + 1 or not na_mesa: mau.append(f'{mod}/{of} {sabe[0]}: {o}: {(por or "")[:80]}')
    R[f'o que se pede, a mão dele faz: a ordem que a mesa escreve abre a obra ({n} pedidos; caem: {mau[:2]})'] = not mau
    longe_da_mao = []; mudo = []; n = 0                     # ninguém pede o que a mão dele mais perde do que acerta; e a chance (a do dado) e a matéria que falta vêm à mesa antes da resposta
    for of, mod in (('forja', 'nome'), ('couro', 'nome'), ('alquimia', 'nome'), ('encanto', 'nome')):
        for mao, at in ((2, 50), (2, 70), (4, 60), (4, 75), (6, 80)):
            E = copy.deepcopy(E0); de, mais = ex['guarda']; p = E['gente'][pid]; p['lugar'] = capital; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria'][of] = mao; p['feiticos'] = ['seta']; p['atributos'].update({k: at for k in p['atributos']}); p['carga'] = {}; E['gente'][de].update(moedas=9000, lugar=capital); descansa(E, pid)
            if quieto(encomendas.pede, E, pid, (mod, de, {})) is None: continue
            z = encomendas._m(E, pid)['L'][0]['pede']; c = M.le_materia(z['bem'])[1] if z.get('bem') else z['cat']; ch = encomendas._obra(E, pid, z)[3]; n += 1; o = encomendas.como_faz(z); t = ' '.join(encomendas.mesa(E)); E['gente'][pid]['carga'] = {f'{m}:{k}': 99 for m in M.MATERIAS for k in range(3)} | {'carvão': 99}
            conta_ = linha(E, 'oficio' if of in ('forja', 'couro') else of, ('pede ' + o.split(' ', 2)[2]) if not o.startswith('encanto.py pedra') else o.split(' ', 1)[1] + ' conta')[0]
            if c and ch < X.CHANCE: longe_da_mao.append(f'{of} {mao}/{at}: {o} {ch:.0%}')
            if f'**O pedido de' not in t or f'`{o}` (hoje, aqui: {ch:.0%}' not in t or ('falta ' not in t and 'faltam ' not in t) or (of in ('alquimia', 'encanto') and f'acerta {ch:.0%}' not in conta_): mudo.append(f'{of} {mao}/{at}: {t[-160:]} | {conta_[:80]}')
    R[f'ninguém pede o que a mão dele mais perde do que acerta ({n} pedidos; caem: {longe_da_mao[:2]})'] = n >= 20 and not longe_da_mao; R[f'a chance do dado e a matéria que falta vêm à mesa antes da resposta (caem: {mudo[:1]})'] = not mudo
    E = copy.deepcopy(E0); G = E['gente']; p = G[pid]; povo = [k for k in sorted(G) if G[k]['estado'] == 'vivo' and k != pid and G[k].get('papel') != 'criança' and (E['lugares'].get(G[k].get('lugar')) or {}).get('pop')]; a, b, c = povo[:3]
    G[b]['lacos'] = {}; G[c]['lacos'] = {}; G[a]['lacos'] = {b: 'inimigo', c: 'inimigo'}; G[c]['estado'] = 'morto'; [q['lacos'].pop(a, None) for k, q in G.items() if k != a and q.get('lacos')]
    R['por inimigo ninguém pede remédio nem guarda luto'] = not [x for x in encomendas._candidatos(E, pid, [G[a]['lugar']]) if x[1] == a and x[0] in ('doente', 'luto', 'filho')]
    E = copy.deepcopy(E0); p = E['gente'][pid]; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria']['forja'] = 4; de, mais = ex['nome'] if 'nome' in ex else ex['guarda']; quieto(caixa.responde, E, quieto(encomendas.pede, E, pid, ('nome' if 'nome' in ex else 'guarda', de, mais)), 'a'); x = encomendas.aberta(E, pid)['pede']
    velha = nasce(E, pid, x['tipo'], 0, **({'familia': x['familia']} if x.get('familia') else {})); boa = nasce(E, pid, x['tipo'], 2, **({'familia': x['familia']} if x.get('familia') else {})); um = E['itens']['itens'][boa]['nome'].split()[0]; x0 = encomendas.aberta(E, pid); x0['pede']['cat'] = 1
    R[f'a peça se entrega por um pedaço do nome ("{um}", "o {um}"), e vai a que serve'] = encomendas.acha(E, pid, x0, um) == boa == encomendas.acha(E, pid, x0, 'o ' + um) and encomendas.acha(E, pid, x0, 'banana') == 'banana'
    E = copy.deepcopy(E0); p = E['gente'][pid]; de, mais = ex['filho'] if 'filho' in ex else ex['guarda']; mod = 'filho' if 'filho' in ex else 'guarda'; E['gente'][de]['moedas'] = 900; p['lugar'] = E['gente'][de]['lugar']; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria']['alquimia'] = 4; quieto(caixa.responde, E, quieto(encomendas.pede, E, pid, (mod, de, mais)), 'a'); x = encomendas.aberta(E, pid)
    p = E['gente'][pid]; bem = x['pede']['bem']; p['carga'][bem] = p['carga'].get(bem, 0) + x['pede']['n']; p['marca']['fez'] = {bem: x['pede']['n']}; E['gente'][de]['moedas'] = 3; m0 = prata(E); t = quieto(encomendas.entrega, E, pid, None); R['a bolsa que encolheu paga o que tem, e a frase diz'] = f"por 3 de prata (a bolsa só tinha isso: o trato era {x['prata']})" in t and E['gente'][de]['moedas'] == 0 and prata(E) == m0
    longe = max((k for k, l in E['lugares'].items() if l.get('pop')), key=lambda k: regiao.saltos(E, k, so_abertas=False).get(p['lugar'], 0)); d = regiao.saltos(E, longe, so_abertas=False).get(p['lugar'], 0); estado.aplica(E, 'mestre', [['pessoa', pid, 'lugar', 'poe', longe]], texto='foi embora'); E['relogio']['dia'] = encomendas._m(E, pid)['L'][0]['depois']; quieto(encomendas.virada, E)
    hoje = ' '.join(encomendas.mesa(E)); E['relogio']['dia'] += d; depois = ' '.join(encomendas.mesa(E)); R[f'o que a obra fez a {d} estradas chega à mesa {d} dias depois'] = d >= 1 and 'O que saiu dela ainda não se sabe' in hoje and 'O que a sua obra fez' not in hoje and 'O que a sua obra fez' in depois
    E = copy.deepcopy(E0); G = E['gente']; p = G[pid]; av = next((k for k in povo if G[k]['estado'] == 'vivo' and G[k].get('papel') == 'aventureiro'), povo[0]); G[av]['papel'] = 'aventureiro'; p['fama'] = 0; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria']['alquimia'] = 4; tem = lambda: any(x[0] == 'nome' and x[1] == av for x in encomendas._candidatos(E, pid, [G[av]['lugar']])); antes = tem()
    p['marca'].update(correu=['leva|visgo'], receitas={'Baba de Sapo': dict(tipo='leva', q='visgo', cat=0, efeitos=[], feitas=5, dia=1)}); R['a receita que corre o mundo traz a encomenda por ela, mesmo sem fama'] = not antes and tem() and encomendas._peca_de(E, 'nome', 'alquimia', av, 1, pid)['bem'] == 'visgo:1'
    p['maestria'].update(alquimia=0, encanto=4); p['marca'].update(correu=['pedra|raio'], receitas={'Olho do Raio': dict(tipo='pedra', q='raio', cat=2, efeitos=[], feitas=5, dia=1)}); G[av]['moedas'] = 900; diz = {}
    for sabe in ('seta', 'raio'): F = copy.deepcopy(E); F['gente'][pid]['feiticos'] = [sabe]; quieto(encomendas.pede, F, pid, ('nome', av, {})); diz[sabe] = caixa.abertos(F)[-1][1]['pede']
    de, mais = ex['gazua']; viu = {}
    for olho in (X.MARCA_OLHAR - 1, X.MARCA_OLHAR): F = copy.deepcopy(E0); q = F['gente'][pid]; q['maestria'].update({k: 0 for k in X.OFICIOS}); q['maestria']['forja'] = 4; q['atributos'].update({'Empatia': olho, 'Percepção': 50}); quieto(encomendas.pede, F, pid, ('gazua', de, mais)); viu[olho] = (' '.join(caixa.mesa(F) + encomendas.mesa(F)), ' '.join(encomendas.so_mestre(F)))
    R['a mentira da gazua: quem lê rosto a ouve antes de aceitar, quem não lê não a ouve, e o Mestre sabe sempre'] = 'o olhar diz' in viu[X.MARCA_OLHAR][0] and not any(w in viu[X.MARCA_OLHAR - 1][0] for w in ('o olhar diz', 'MENTE', 'outra casa')) and all('MENTE' in y for _, y in viu.values())
    R['a frase da receita só vem quando o que se pede é a obra dela'] = 'amuleto' in diz['seta'] and 'receita de que se fala' not in diz['seta'] and 'pedra de raio' in diz['raio'] and 'receita de que se fala: Olho do Raio' in diz['raio']
    return {**R, **_encomenda_quem_pede(E0, pid)}


def _encomenda_quem_pede(E0, pid):
    """quem bate à porta (não quem guarda mágoa dele, não a criança de colo; e o doente mora ali), a história que espera quem está na estrada, e a que segue depois da morte de quem fez a obra"""
    R = {}; povo = [k for k, l in E0['lugares'].items() if l.get('pop')]; C = lambda E: encomendas._candidatos(E, pid, povo); _, k, m = next(c for c in C(E0) if c[0] == 'doente' and not E0['gente'][c[1]].get('jogador')); al = m['alvo']; pede = lambda E, mod='doente': any(c[0] == mod and c[1] == k for c in C(E)); por = lambda E: any(c[0] == 'doente' and c[1] == k and c[2]['alvo'] == al for c in C(E))
    E = copy.deepcopy(E0); E['gente'][k].setdefault('memoria', []).append(dict(dia=1, de=pid, o_que='armou a mão que matou', peso=-3)); R['quem guarda mágoa dele não bate à porta dele'] = pede(E0) and k not in [c[1] for c in C(E)]
    E = copy.deepcopy(E0); E['gente'][al]['lugar'] = next(x for x in povo if x != E['gente'][k]['lugar']); R['o doente e o filho por quem se pede moram ali, com quem pede'] = not por(E) and all(E0['gente'][c[2]['alvo']]['lugar'] == E0['gente'][c[1]]['lugar'] for c in C(E0) if c[0] in ('doente', 'filho'))
    E = copy.deepcopy(E0); q = E['gente'][k]; q.pop('povo', None); q.update(papel='criança', idade=3); colo = pede(E); q['idade'] = 8; E['gente'][pid]['maestria'].update({x: 0 for x in X.OFICIOS} | {'alquimia': 4}); R['a criança de colo não pede; a de oito anos pede, de graça, e o pedido diz que é criança'] = not colo and pede(E)
    q['moedas'] = 0; quieto(encomendas.pede, E, pid, ('doente', k, dict(alvo=al))); z = caixa.abertos(E)[-1][1]; R['a criança de colo não pede; a de oito anos pede, de graça, e o pedido diz que é criança'] &= 'uma criança' in z['motivo'] and 'prata ela não tem' in z['opcoes']['a']
    E = copy.deepcopy(E0); hoje = E['relogio']['dia']; reg = dict(id='h9', mod='vinganca', de=k, lugar=E['gente'][k]['lugar'], pede=dict(bem='brasa:0', n=2), prata=0, ate=hoje, fase='entregue', alvo=al, bem='brasa:0', depois=hoje); E['gente'][pid]['marca']['encomendas'] = dict(L=[reg], prox=0)
    E['gente'][al]['marca'] = dict(E['gente'][al].get('marca') or {}, caca=dict(ermo=next(x for x, l in E['lugares'].items() if not l.get('pop')))); F = copy.deepcopy(E); quieto(encomendas.virada, F); espera = F['gente'][al]['estado'] == F['gente'][k]['estado'] == 'vivo' and encomendas._m(F, pid)['L']
    F['gente'][al]['marca'].pop('caca'); quieto(encomendas.virada, F); R['ninguém morre em casa estando na estrada: a história espera a volta, e então acaba'] = bool(espera) and encomendas._m(F, pid)['L'] == [] and 'morto' in (F['gente'][al]['estado'], F['gente'][k]['estado'])
    E = copy.deepcopy(E0); E['gente'][pid]['maestria'].update({x: 0 for x in X.OFICIOS} | {'alquimia': 4}); cid = quieto(encomendas.pede, E, pid, ('doente', k, dict(alvo=al))); F = copy.deepcopy(E); estado.aplica(F, 'mestre', [['pessoa', pid, 'estado', 'poe', 'morto']], texto='morre antes de responder'); quieto(encomendas.virada, F); R['quem ia fazer morreu: o pedido sai da caixa'] = any(x == cid for x, _ in caixa.abertos(E)) and not any(x == cid for x, _ in caixa.abertos(F))
    viu = {}                                                # a obra entregue anda sem quem a fez: o desfecho cai, corre como notícia, e a prata do mundo é a mesma
    for mod in ('vinganca', 'doente'):
        F = copy.deepcopy(E0); F['gente'][pid]['marca']['encomendas'] = dict(L=[dict(reg, mod=mod, pede=dict(bem='cura:0', n=2), bem='cura:0')], prox=0); estado.aplica(F, 'mestre', [['pessoa', pid, 'estado', 'poe', 'morto']], texto='morre depois de entregar'); m0 = prata(F); n0 = len(F['mundo'].get('noticias') or {}); quieto(encomendas.virada, F)
        viu[mod] = encomendas._m(F, pid)['L'] == [] and prata(F) == m0 and not estado.valida(F) and len(F['mundo'].get('noticias') or {}) > n0
    R[f'a obra entregue segue o caminho dela depois da morte de quem a fez ({viu})'] = all(viu.values())
    return R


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
    c3, c4 = (quieto(alquimia.pede, E, pid, 'sangue', c) for c in (3, 4)); R['a conta não promete o que não sai: por pouco, o Épico coalha; o Único sai uma abaixo'] = 'coalha' in c3 and 'sai uma abaixo' not in c3 and 'sai uma abaixo' in c4 and 'coalha' not in c4
    F = copy.deepcopy(E); F['gente'][pid]['marca']['doses'] = dict(dia=F['relogio']['dia'], n=T.doses_dia(F['gente'][pid]['atributos']['Vigor'])); n0 = len(F['turno']['dados']); R['o corpo que já teve as doses do dia não perde o elixir: recusa, e nada rola'] = 'Amanhã' in (recusa(alquimia.beber, F, pid, a, None, 'Força') or '') and a in F['itens']['itens'] and len(F['turno']['dados']) == n0
    f0 = E['gente'][pid]['atributos']['Força']; quieto(alquimia.beber, E, pid, a, None, 'Força'); R[f"a Força sobe ({f0} → {E['gente'][pid]['atributos']['Força']})"] = E['gente'][pid]['atributos']['Força'] > f0
    R['um de cada categoria na vida'] = 'uma vez na vida' in (recusa(alquimia.beber, E, pid, b, None, 'Força') or ''); R['o estado inteiro'] = not estado.valida(E); return _fim('BA9 O ELIXIR DE SANGUE', R)


def ba10():
    E, pid = mundo(False); m0 = prata(E); quieto(bancada.entrada, E); R = {'a prata é a mesma': prata(E) == m0, 'o estado inteiro': not estado.valida(E), 'a segunda vez recusa': 'não roda duas vezes' in (recusa(bancada.entrada, E) or '')}
    L = [k for k, l in E['lugares'].items() if l.get('pop')]; cap = next(k for k in L if E['lugares'][k]['tipo'] == 'capital'); est = E['lugares'][cap]['estoque']; R['a capital tem as dez poções e as pedras'] = all(est.get(f'{n}:0') for n in B.NOVAS) and sum(1 for n in B.PEDRAS if est.get(f'{n}:0')) >= 5
    import mercado; F = copy.deepcopy(E); F['gente'][pid].update(lugar=cap, moedas=9999); nv = [b for b in est if b in mercado.C.bens_magia() and M.le_materia(b)[1] is not None and est[b] >= 1]; ver = lambda: [x for x in mercado.ver(F, pid) if 'frasco de' in x or 'pedra de' in x or 'óleo de' in x]; ln = ver()
    R[f'na mesa do mercado as {len(nv)} poções, frascos e pedras cabem numa linha só ({len(ln[0].encode()) if ln else 0} bytes), cada uma com o preço que a compra cobra'] = len(ln) == 1 and len(ln[0].encode()) <= 2300 and all(f"{mercado.nome_bem(b).rsplit(' ', 1)[0]} {mercado._m(est[b])}, a {mercado._m(mercado.custa(F, cap, b, 1, pid))} (" in bancada.na_loja(F, pid, cap, [b])[1] for b in nv)
    F['gente'][pid]['moedas'] = 15; ln = ver(); pr = [mercado.custa(F, cap, b, 1, pid) for b in nv if M.le_materia(b)[1] == 2]; R['a bolsa curta vê o que paga, e do resto só a conta'] = len(ln) == 1 and 'frasco de fogo' in ln[0] and f'{len(pr)} acima da sua bolsa, de {mercado._m(min(pr))} a {mercado._m(max(pr))}' in ln[0] and len(ln[0].encode()) <= 1100
    R['todo lugar com botica tem as novas'] = all(E['lugares'][k]['estoque'].get('fogo:0') for k in L if (E['lugares'][k].get('botica') or 0) >= 1); import ato; est['fogo:0'] = est['pedra de seta:0'] = 0
    for _ in range(40): E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); quieto(ato.esperar, E, pid, 6)
    R[f"em 40 dias a prateleira repõe o frasco ({E['lugares'][cap]['estoque'].get('fogo:0')}) e a pedra ({E['lugares'][cap]['estoque'].get('pedra de seta:0')})"] = E['lugares'][cap]['estoque'].get('fogo:0', 0) >= 1 and E['lugares'][cap]['estoque'].get('pedra de seta:0', 0) >= 1; R['a mesa cabe: até 2.000 bytes'] = len('\n'.join(bancada.mesa(E) + encomendas.mesa(E) + cozinha.mesa(E)).encode()) <= 2000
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


def linha(E, modulo, *a):
    """o comando do jogo como o Mestre o escreve, com o mundo da memória no lugar do save: (o que saiu na tela, o motivo da recusa ou None)"""
    m = __import__(modulo); c0, g0 = estado.carrega, estado.grava; b = io.StringIO(); por = None; estado.carrega = lambda *x, **k: E; estado.grava = lambda *x, **k: None
    try:
        with contextlib.redirect_stdout(b): m.main([x for y in a for x in y.split()])
    except SystemExit as e: por = str(e.code) if e.code is not None else ''
    finally: estado.carrega, estado.grava = c0, g0
    return b.getvalue(), por


def ba12():
    E, pid = mundo(); R = {}; p = E['gente'][pid]
    R['a conta do plural'] = [bancada.quantos(*x) for x in ((2, 'pedra de seta:2'), (1, 'pedra de seta:2'), (2, 'fogo:0'), (3, 'cura:1'), (2, 'brasa:1'))] == ['2 pedras de seta Raras', '1 pedra de seta Rara', '2 frascos de fogo Comuns', '3 doses de poção de cura Incomum', '2 doses de óleo de brasa Incomum']
    igual = lambda m, certa, *outras: all(linha(E, m, o) == linha(E, m, certa) for o in outras) and not linha(E, m, certa)[1]
    igual_por = lambda E_, m, certa, *outras: bool(linha(E_, m, certa)[1]) and all(linha(E_, m, o)[1] == linha(E_, m, certa)[1] for o in outras)      # a mesma recusa
    R['a receita como se fala, na botica'] = igual('alquimia', 'pede fôlego Comum', 'pede folego Comum', 'pede poção de fôlego Comum', 'pede Pocao de Folego Comum') and igual('alquimia', 'pede fogo Comum', 'pede frasco de fogo Comum') and igual('alquimia', 'pede brasa Incomum', 'pede óleo de brasa Incomum')
    n0 = E['itens']['oseq']; R['a pedra como se fala, e a conta não abre obra nem gasta'] = igual('encanto', 'pedra seta Comum conta', 'pedra de seta Comum conta', 'pedra conta seta Comum', 'pedra Seta Comum conta') and igual('encanto', 'pedra lança-de-fogo Incomum conta', 'pedra de lanca de fogo Incomum conta') and E['itens']['oseq'] == n0
    c0 = json.dumps(E['gente'][pid]['carga'], sort_keys=True); R['o fogo dito na obra que não o tem se recusa, em vez de passar calado'] = all('fogo brando ou alto é da leva' in (linha(E, m, o)[1] or '') for m, o in (('oficio', 'forjar arma espada Comum fogo=brando'), ('encanto', 'fazer amuleto Comum fogo=alto'), ('oficio', 'forjar foco varinha Comum fogo=brando'))) and json.dumps(E['gente'][pid]['carga'], sort_keys=True) == c0 and E['itens']['oseq'] == n0
    cb = linha(E, 'encanto', 'pedra seta Incomum conta fogo=brando')[0]; R['a conta da pedra com o fogo dito mostra os blocos dele'] = '5 blocos pesados' in cb and 'fogo=alto' not in cb
    F = copy.deepcopy(E); q = F['gente'][pid]; q['carga'].update({'cura:0': 2, 'brasa:0': 1, 'fogo:0': 2}); q['marca'].update(fez={'cura:0': 2, 'fogo:0': 2}, receitas={'Bafo': dict(tipo='leva', q='fogo', cat=0, efeitos=[], feitas=2, dia=1)}, encomendas=dict(L=[dict(id='h1', mod='nome', de=next(k for k, y in F['gente'].items() if k != pid and y['estado'] == 'vivo' and y['lugar'] == q['lugar']), lugar=q['lugar'], pede=dict(bem='fogo:0', n=2), prata=10, ate=99, fase='aberta', alvo=None)]))
    q['pv'] -= 9; F['turno'].setdefault('lutas', []).append(dict(arq='saidas/x.json')); s0 = json.dumps({k: v for k, v in F.items() if k != 'turno'}, sort_keys=True, default=str)
    passam = [o for m, o in (('alquimia', 'fazer cura Comum'), ('alquimia', 'beber cura'), ('alquimia', 'oleo brasa'), ('encanto', 'pedra seta Comum'), ('oficio', 'batiza cura:0 Leite'), ('oficio', 'batiza esquece Bafo'), ('oficio', 'entrega')) if 'há uma luta aberta' not in (linha(F, m, o)[1] or '')]
    R[f'com a luta aberta, nenhuma ordem da bancada anda ({passam})'] = not passam and 'há uma luta aberta' in (recusa(cozinha.come, F, pid, 'assado') or '') and json.dumps({k: v for k, v in F.items() if k != 'turno'}, sort_keys=True, default=str) == s0
    F['turno']['lutas'] = []; F['gente'][pid]['estado'] = 'morto'; R['quem morreu não batiza nem entrega'] = all('não age' in (linha(F, 'oficio', o)[1] or '') for o in ('batiza cura:0 Leite', 'batiza esquece Bafo', 'entrega'))
    F = copy.deepcopy(E); F['gente'][pid]['carga'] = {}; R['o que não se bebe diz para que serve, mesmo a quem não o leva; e a pedra que só existe na Rara o diz'] = igual_por(F, 'alquimia', 'beber fogo', 'beber frasco de fogo', 'beber fogo Comum') and 'atirar fogo em NOME' in linha(F, 'alquimia', 'beber fogo')[1] and 'alquimia.py oleo brasa' in linha(F, 'alquimia', 'beber óleo de brasa')[1] and 'só existe na Rara' in linha(F, 'encanto', 'pedra raio Comum')[1]
    F = copy.deepcopy(E); k = next(k for k, y in sorted(F['gente'].items()) if k != pid and y['estado'] == 'vivo' and y.get('papel') == 'ferreiro'); dele, meu = nasce(F, k, 'arma', 0, familia='adaga'), nasce(F, pid, 'arma', 0, familia='adaga'); F['itens']['itens'][dele]['efeitos_livres'] = F['itens']['itens'][meu]['efeitos_livres'] = 1      # (o jogador de ofício) a peça da semana de um ferreiro do mundo não é fato do turno
    import turno; n0_ = len(F['_novos']); quieto(oficio.escolhe_sozinho, F, dele, quem=k); do_mundo = F['_novos'][n0_:]; n0_ = len(F['_novos']); quieto(oficio.escolhe_sozinho, F, meu, quem=pid); R['o efeito que um ferreiro do mundo escolhe não enche os fatos do RETOMAR; o do personagem está lá'] = bool(do_mundo) and 'escolhe o efeito' not in ' '.join(turno.fatos(do_mundo, eu=pid)) and 'escolhe o efeito' in ' '.join(turno.fatos(F['_novos'][n0_:], eu=pid))
    R['a ordem que a MESA ensina a quem não é ferreiro ("pede espada Comum") vale, e é a da arma'] = igual('oficio', 'pede arma espada Comum', 'pede espada Comum'); R['e a categoria no feminino, como a tela a escreve ("espada Rara"), é a mesma'] = igual('oficio', 'pede arma espada Raro', 'pede espada Rara') and igual('oficio', 'pede arma espada Épico', 'pede espada epica')
    F = copy.deepcopy(E); q = F['gente'][pid]; q['carga'] = {'madeira:0': 2, 'erva:0': 2}; t = bancada.agora_ver(F, pid) + ' '.join(bancada.agora_mesa(F, pid)); R['o que falta concorda: falta 1, faltam 2'] = 'escudo Comum: falta 1 de metal Comum' in t and 'faltam 2 de ' in t and 'falta 2' not in t
    q['maestria'].update(forja=0, couro=0); q['treino'].update(forja=0, couro=0); q['carga'] = {'erva:0': 6, 'cura:0': 2}; t = '\n'.join(oficio.ver(F, pid)); R['levar erva e poção não faz ferreiro: a oficina fica na linha curta, e a poção não é matéria'] = 'Matéria na carga: 6 de erva Comum' in t and 'cura' not in t.replace('pra curar', '') and 'forjar (a LEI DO VALOR)' not in t
    q['carga']['metal:0'] = 1; R['... e quem leva metal lê a tabela da forja'] = 'forjar (a LEI DO VALOR)' in '\n'.join(oficio.ver(F, pid))
    out, _ = bancada.da_agora(E, pid); mau = []            # cada ordem que a mesa escreve abre a obra que ela promete, com a chance que ela diz
    for nome, ch, o in out:
        F = copy.deepcopy(E); descansa(F, pid); t, por = linha(F, o.split('.py ')[0], o.split('.py ')[1]); obra = next(reversed(F['itens'].get('obras', {}).values()), None)
        if por or not ('aberta' in t or F['itens']['oseq'] > n0): mau.append(f'{o}: {por or t[:60]}')
        elif not 0 <= ch <= 1: mau.append(f'{o}: a chance {ch}')
    R[f'cada ordem da bancada de agora abre a obra ({len(out)} ordens; caem: {mau[:2]})'] = len(out) >= 18 and not mau; t = bancada.agora_mesa(E, pid); R['a bancada de agora é uma linha, com a chance e a ordem'] = len(t) == 1 and t[0].count('%') >= B.AGORA_MOSTRA and '`' in t[0]
    p['carga'].update({'cura:0': 1, 'brasa:0': 1, 'brasa:1': 1}); c0 = dict(p['carga']); t, por = linha(E, 'alquimia', 'beber banana'); R['beber o que não se leva diz o que se leva, e nada muda'] = 'não leva "banana"' in (por or '') and '1 dose de poção de cura Comum' in por and 'Nada mudou' in por and E['gente'][pid]['carga'] == c0
    F = copy.deepcopy(E); F['gente'][pid]['pv'] -= 5; F['gente'][pid]['carga']['cura:1'] = 1; R['a poção de duas categorias: a recusa diz as duas, pelo nome curto ou pelo inteiro'] = igual_por(F, 'alquimia', 'beber cura', 'beber poção de cura', 'beber pocao de cura') and 'leva poção de cura Comum, poção de cura Incomum' in linha(F, 'alquimia', 'beber poção de cura')[1]
    F['gente'][pid]['feiticos'] = ['seta']; R['quem sabe um feitiço que se guarda em pedra lê no encanto a ordem dela, e ela vale'] = '`encanto.py pedra seta Comum conta`' in ' '.join(encanto.mesa(F)) and not linha(F, 'encanto', 'pedra seta Comum conta')[1]; F['gente'][pid]['feiticos'] = ['luz']; R['... e quem não sabe nenhum não lê'] = 'encanto.py pedra' not in ' '.join(encanto.mesa(F))
    E['gente'][pid]['pv'] -= 5; R['beber a poção como se fala'] = not linha(E, 'alquimia', 'beber poção de cura')[1] and not E['gente'][pid]['carga'].get('cura:0')
    a = nasce(E, pid, 'arma', 0, familia='espada'); estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == 'arma'] + [['item', a, 'uso', 'poe', 'arma']], quem=[pid])
    F = copy.deepcopy(E); cat = lambda W_: (W_['itens']['itens'][a].get('veneno') or {}).get('cat'); r1 = linha(F, 'alquimia', 'oleo de brasa Comum na espada')[1]; c1 = cat(F); F = copy.deepcopy(E); r2 = linha(F, 'alquimia', 'oleo brasa:1')[1]; R['o óleo como se fala, na categoria dita'] = not r1 and not r2 and c1 == 0 and cat(F) == 1 and 'não leva' in (linha(E, 'alquimia', 'oleo brasa Rara')[1] or '')
    x = nasce(E, pid, 'elixir', 3, pocao='sangue'); s0 = json.dumps(E['gente'][pid], sort_keys=True); ev = E['relogio'].get('eventos'); por = linha(E, 'alquimia', f'beber {x} atributo=banana')[1]
    R['o elixir confere o atributo antes do dado: nada rola, nada se gasta'] = '"banana" não é um atributo' in (por or '') and json.dumps(E['gente'][pid], sort_keys=True) == s0 and x in E['itens']['itens'] and E['relogio'].get('eventos') == ev
    E['gente'][pid]['atributos']['Força'] = 100; R['o atributo no teto do treino se recusa'] = 'não passa de 100' in (linha(E, 'alquimia', f'beber {x} atributo=Força')[1] or ''); v0 = E['gente'][pid]['atributos']['Vigor']; R['o elixir pelo nome, e o atributo sem acento e em minúscula'] = not linha(E, 'alquimia', 'beber elixir de sangue atributo=vigor')[1] and E['gente'][pid]['atributos']['Vigor'] > v0
    R['o estado inteiro'] = not estado.valida(E); return _fim('BA12 A LINHA DE COMANDO', R)


def ba13():
    E0, pid = mundo(); p = E0['gente'][pid]; p['maestria'].update(forja=6, couro=6, encanto=6); p['carga'].update({f'{m}:{c}': 200 for m in ('erva', 'osso', 'madeira', 'metal', 'couro') for c in range(3)}); R = {}
    casos = dict(arma=(dict(familia='espada'), 'forjar arma espada Incomum', 'arma', 'forjar arma machado Incomum'), escudo=({}, 'forjar escudo Incomum', 'escudo', None), malha=(dict(material='malha', cobre=['cabeça']), 'forjar armadura malha Incomum cobre=cabeça', 'veste', 'forjar armadura malha Incomum'),
                 couro=(dict(material='couro', cobre=['tronco']), 'forjar armadura couro Incomum cobre=tronco', 'veste', 'forjar armadura malha Incomum cobre=tronco'), foco=(dict(forma='varinha'), 'forjar foco varinha Incomum', 'foco', 'forjar foco cajado Incomum'))
    for nm, (k, ordem, uso, outra) in casos.items():
        for proprio in (True, False):                       # com nome próprio (e um efeito por escolher), e sem
            E = copy.deepcopy(E0); i = nasce(E, pid, nm if nm in ('arma', 'escudo', 'foco') else 'armadura', 0, **k); it = E['itens']['itens'][i]; it['teto_efeitos'] = __import__('tabelas_oficio').efeitos_max(0) + 1; it['efeitos_livres'] = 1; velho = it['nome']
            if proprio: it['nome'] = 'Teimosa'
            it['historia'] = ['Dia 1: matou um lobo']; estado.aplica(E, 'vestir', [['item', j, 'uso', 'poe', None] for j, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == uso] + [['item', i, 'uso', 'poe', uso]], quem=[pid]); E['gente'][pid]['marca']['laco'] = {i: dict(n=40, grau=3, forte=4)}
            if proprio and outra: R[f'{nm}: outra peça não serve de reforço'] = 'o reforço' in (linha(E, 'oficio', f'{outra} reforca={i}')[1] or '')
            m0 = prata(E); novo = None
            for _ in range(10):                             # até o dado dizer sim
                descansa(E, pid); por = linha(E, 'encanto', f"{ordem.replace('forjar', 'fazer')} reforca={i}")[1] if nm == 'foco' and not proprio else linha(E, 'oficio', f'{ordem} reforca={i}')[1]      # o foco se faz também pelo encanto.py: lá o reforca= não pode passar calado
                if por: break
                for _ in range(12):
                    if not oficio.obras_de(E, pid): break
                    descansa(E, pid); linha(E, 'oficio', 'continua')
                if i not in E['itens']['itens']: novo = E['itens']['itens'].get(f"i{E['itens']['seq']:04d}"); break
            q = novo or {}; h = f'{nm}{"" if proprio else ", sem nome próprio"}'; lc = E['gente'][pid]['marca'].get('laco') or {}
            R[f'{h}: sobe, com o nome, a história, o efeito por escolher e o lugar no corpo'] = q.get('cat', 0) >= 1 and q.get('nome') in (('Teimosa',) if proprio else [velho.replace('Comum', w[q.get('cat', 0)]) for w in (T.CATS, __import__('itens').FEM)]) and q.get('historia', [''])[0] == 'Dia 1: matou um lobo' and (q.get('efeitos_livres') or 0) >= 1 and q.get('uso') == uso
            R[f'{h}: o laço passa ao grau 2 da peça nova, a velha some, e a prata é a mesma'] = list(lc) == [q.get('id')] and lc[q['id']]['grau'] == 2 and prata(E) == m0 and not estado.valida(E)
    return _fim('BA13 O REFORÇO', R)


def _custo(sp, of):
    """a matéria da encomenda, a preço de tabela"""
    if sp.get('bem'): r, c = M.le_materia(sp['bem']); mat = alquimia.materia_leva(r, c) if of == 'alquimia' else {f'{k}:{c}': n for k, n in B.PEDRA_MATERIA.items()}
    else: mat = oficio.materia_de(oficio.molde(sp['tipo'], sp['cat'], familia=sp.get('familia'), material=sp.get('material'), cobre=sp.get('cobre')))
    return sum((C.base(k) or 0) * v for k, v in mat.items())


def ba14():
    """seis encomendas seguidas em cada lugar de povo, para cada ofício e cada mão, pelo `encomendas.pede` de verdade (quem já pediu não pede de novo, e a bolsa de quem pagou fica menor): o que elas pagam além da
    matéria a preço de tabela, no ritmo de uma por ciclo (o intervalo mais os dias do desfecho), sem contar a obra que se perde na bancada: é o mais que se pode ganhar"""
    E, pid = mundo(); ciclo = sum(X.INTERVALO) / 2 + sum(sum(Y['dias']) / 2 for Y in X.MODELOS.values()) / len(X.MODELOS); R = {}; diz = []; bolsas = {k: q.get('moedas') for k, q in E['gente'].items()}; dia = E['relogio']['dia']; seis = 6
    for of in X.OFICIOS:
        for mao in (2, 4, 8):
            L = {}
            for lid in sorted(k for k, l in E['lugares'].items() if l.get('pop')):
                for k, v in bolsas.items(): E['gente'][k]['moedas'] = v
                p = E['gente'][pid]; p['lugar'] = lid; p['maestria'].update({k: 0 for k in X.OFICIOS}); p['maestria'][of] = mao; p['marca']['encomendas'] = dict(L=[], prox=0); g = 0
                for i in range(seis):
                    E['relogio']['dia'] = dia + 20 * i; E['mundo']['caixa'] = {}
                    if not quieto(encomendas.pede, E, pid): break
                    x = encomendas._m(E, pid)['L'][0]; g += max(0, x['prata'] - _custo(x['pede'], of)); E['gente'][x['de']]['moedas'] -= x['prata']; E['gente'][pid]['marca']['encomendas']['L'] = []
                L[lid] = g / seis / ciclo
            m, topo = sum(L.values()) / len(L), max(L.values()); R[f'{of}, mão {mao}: {m:.1f} de prata por dia em média, {topo:.1f} no melhor lugar'] = m <= 2 and topo <= (4 if mao == 2 else 8)
        diz.append(f'{of} {m:.1f} (até {topo:.1f})')
    nome, deu, ok = _fim('BA14 A ENCOMENDA NÃO É MINA', R); return nome, deu + ' · por dia, com a mão de Lendário: ' + ' · '.join(diz), ok


def provas(n=200):
    out = []
    for f in (ba1, ba2, ba3, ba4, ba5, ba6, ba7, ba8, ba9, ba10, ba12, ba13, ba14, lambda: ba11(n)):
        try: out.append(f())
        except SystemExit as e: out.append((getattr(f, '__name__', 'BA').upper(), f'QUEBROU: {e}', False))
        except Exception as e: import traceback; out.append((getattr(f, '__name__', 'BA').upper(), f'QUEBROU: {type(e).__name__}: {e} · {traceback.format_exc().splitlines()[-3].strip()[:200]}', False))
    return out


if __name__ == '__main__':
    res = provas(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 200)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
