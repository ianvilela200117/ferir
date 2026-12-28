#!/usr/bin/env python3
"""provas_casa_portas.py — A ETAPA DA VARIEDADE, área 16: AS PORTAS ÚNICAS DA CASA, com a VIGIA por cima de cada comando e de cada virada (a classe Vigia, em provas_oficina_viva.py).      (variedade)

As metas, escritas ANTES de rodar:
  P1 QUEM FOI EMBORA NÃO VOLTA: nos dez caminhos de saída (o nível que desce por querer e por atraso, duas semanas sem paga, o recrutador, `casa solta`, `casa porta`, a morte, a casa perdida, a semana dele),
     30 dias depois o aprendiz não está em registro nenhum, não cobra, não gasta metal, não abre balcão. A lição e a obra a meio com ele: avisa-se antes, diz-se na saída, vão com ele e voltam com ele; com a morte, perdem-se, e diz-se.
  P2 QUEM ESTÁ FORA NÃO TRABALHA: 28 dias com o recrutador, com o malho e a balança sabidos: metal e prata sem mudar por ele, a tela diz que está fora, `casa porta` recusa; a volta só se diz de quem ainda é da casa.
  P3 A OBRA PAGA: a casa desce no meio de `sobe`, `canto` e `filial`, com a obra parada, e por `casa desce`: a obra fica guardada, a tela diz, não diz PRONTO; volta-se ao nível e ela segue, sem pagar outra vez;
     a casa perdida a leva guardada e a devolve; largada, ou com a casa que não voltou, diz-se o que se perdeu.
  P4 O CONSERTO cujo canto a noite leva: para no bloco em que se soube, conta os que passaram, e não manda seguir.
  P5 A VARREDURA CURTA: comandos sorteados pela porta do jogo, com queda, atraso, morte, viagem, recrutador e casa perdida forçados, a vigia depois de cada comando e de cada dia: nada errado, prata igual, save válido.
As letras das portas (o que cada uma promete, custa, muda e tira) são de provas_casa_letras.py.
Nada é gravado no save. Uso: python3 provas_casa_portas.py [P1 ...] [-v]      ·      longa [SEMENTE ...] [dias=400]: a varredura longa (8 sementes, 400 dias cada)
"""
import collections, pickle, random, re, sys, time, traceback
import provas_oficina_viva as V
from provas_oficina_viva import EU, G, O, T, Vigia, ap, carrega_, casa, com, dia, estado, folga, lid, mundo, mundo_p, poe_peca, prata, q, rico, senta
import legado, marca_viva
ERROS = V.ERROS; meta = V.meta; T0 = time.process_time()


def aprendiz(E, licoes=()):
    k = next(k for k in O._adultos(E, lid(E), 0) if not legado.pode_aprender(E, k)); senta(E, k, 'aprendiz')
    if licoes: y = legado._esc(E, EU); y['L'][0]['licoes'] = list(licoes); ap(E, legado._esc_ef(E, y))
    return k
def muda_x(E, **c): x = O.ox(E, EU); x.update(c); ap(E, ['pessoa', EU, 'marca.oficina_x', 'poe', x])
def tira_prata(E, fica=0): n = E['gente'][EU]['moedas'] - fica; ap(E, ['pessoa', EU, 'moedas', 'soma', -n], ['estoque', lid(E), 'prata', 'soma', n]) if n else None
def notas(E): return ' '.join(str(x) for x in E['turno'].get('notas') or [])
def outro_lugar(E): return next(l for l, v in sorted(E['lugares'].items()) if v.get('pop') and l != lid(E))
def visita(E, k, **d):
    ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(O._abre_visita, E, dict(k=k, dados=d)); assert xid and xid != 'barrado', xid; return xid


def P1():
    ruins = []; n = 0; voltou = []
    def caminho(nome, ato_, nivel=2, licoes=('malho', 'balança'), cantos=('balcao',)):
        nonlocal n
        E = mundo(); casa(E, nivel, cantos, bolsa=300); carrega_(E, 40); k = aprendiz(E, licoes); y = legado._esc(E, EU); y['L'][0].update(meia={'fogo': 3}, obra=2, pediu=1); ap(E, legado._esc_ef(E, y))      # sai com uma lição e a peça de quem morreu a meio
        with Vigia() as v:
            v.ve(E); t = ato_(E, k, v) or ''; v.ve(E, t); n += 1
            if k in O.da_casa(E, EU) or k in v.registros(E): ruins.append((nome, 'ainda é da casa', str(t)[-160:])); return
            if O._m(E, EU).get('oficina_propria') and not E['gente'][EU]['moedas']: rico(E, EU, 200)
            ap(E, ['pessoa', EU, 'lugar', 'poe', outro_lugar(E)]) if O._lid(E, EU) else None      # ele viaja: só quem é da casa abriria o balcão
            m0 = E['gente'][k]['moedas']; metal = E['gente'][EU]['carga'].get('metal:0', 0); its = set(E['itens']['itens']); E['turno']['notas'] = []
            for _ in range(30): dia(E); v.ve(E)
            fez = [i for i in set(E['itens']['itens']) - its if E['itens']['itens'][i].get('feito_por') == k]
            if k in O.da_casa(E, EU) or [a for a in legado.em_casa(E) if a['pid'] == k] or k in v.registros(E) or O.custo_semana(E, EU)['paga'].get(k) or fez or E['gente'][k]['moedas'] > m0 and E['gente'][k]['estado'] == 'vivo' or E['gente'][EU]['carga'].get('metal:0', 0) != metal or O._lid(E, EU) and O.balcao_aberto(E, EU):
                ruins.append((nome, '30 dias depois', k in O.da_casa(E, EU), fez, E['gente'][k]['moedas'] - m0, metal - E['gente'][EU]['carga'].get('metal:0', 0)))
            vivo_ = E['gente'][k]['estado'] == 'vivo'; f = next((f for f in legado._esc(E, EU)['fora'] if f['pid'] == k), {})
            if (f.get('obra'), f.get('meia')) != ((2, {'fogo': 3}) if vivo_ else (None, None)): ruins.append((nome, 'o que estava a meio', f))
            if vivo_ and O._lid(E, EU) and not legado.pode_aprender(E, k, True) and (ef := O.entra_ef(E, k, 'aprendiz', 'volta')):      # e volta com ele, sem se pagar outra vez
                ap(E, *ef); a = legado.linha(E, k); v.ve(E); voltou.append(nome)
                if (a.get('obra'), a.get('meia'), a.get('pediu')) != (2, {'fogo': 3}, 1): ruins.append((nome, 'voltou sem o que estava a meio', a))
            if v.ruins: ruins.append((nome, v.ruins[:2]))
    def sem_paga(E, k, v):
        for _ in range(15): tira_prata(E, 8); dia(E); v.ve(E)
        return notas(E)
    def atraso(E, k, v):
        tira_prata(E)
        for _ in range(37): dia(E); v.ve(E)
        return notas(E)
    def recruta(E, k, v):
        for i in range(60):
            E2 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E2); ap(E2, ['relogio', 6 * i]) if i else None
            if estado.sorte(E2, f'oficina|recruta|{k}').random() < .25: break
        ap(E, ['relogio', 6 * i]) if i else None; ap(E, ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia'] + 7])
        xid = visita(E, 'recruta', quem=O._adultos(E, lid(E), 9)[1], rapaz=k); return com(E, f'responde {xid} c')[1]
    def solta(E, k, v):
        t = com(E, f'casa solta {k}')[1]
        if k not in O.da_casa(E, EU) or 'Nada mudou' not in t or 'metal Raro já gasto' not in t: ruins.append(('solta', 'não avisou antes', t))
        return com(E, f'casa solta {k} sim')[1]
    def porta(E, k, v):
        com(E, f'casa porta {k} {outro_lugar(E)}'); y = legado._esc(E, EU); y['L'][0]['passou'] = E['relogio']['dia']; ap(E, legado._esc_ef(E, y), ['pessoa', k, 'maestria.forja', 'poe', 4]); com(E, f'casa porta {k} {outro_lugar(E)}'); return com(E, f'casa porta {k} {outro_lugar(E)} sim')[1]
    def morre(E, k, v): ap(E, ['pessoa', k, 'estado', 'poe', 'morto']); G.avisa('morte', E, k); return notas(E)
    def morre_calado(E, k, v): ap(E, ['pessoa', k, 'estado', 'poe', 'morto']); dia(E); return notas(E)
    def perde(E, k, v): l = lid(E); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); G.avisa('queda.oficina', E, EU, l, 'calote'); return notas(E)
    def perde_calado(E, k, v): ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); dia(E); return notas(E)
    def desce_(E, k, v):
        t = com(E, 'casa desce')[1]
        if 'metal Raro já gasto' not in t: ruins.append(('desce', 'não avisou antes', t))
        return com(E, 'casa desce sim')[1]
    caminho('desce', desce_); caminho('atraso', atraso); caminho('sem paga', sem_paga); caminho('recruta c', recruta); caminho('solta', solta); caminho('porta', porta)
    caminho('morte', morre); caminho('morte sem aviso', morre_calado); caminho('casa perdida', perde); caminho('casa perdida sem aviso', perde_calado)
    meta('P1', not ruins and n == 10 and len(voltou) >= 5 and not O.FALHAS, f'{n} caminhos de saída: 30 dias depois não está em registro nenhum, não cobra, não gasta metal, não abre balcão; o que estava a meio com ele se diz, vai com ele e volta com ele ({len(voltou)} voltaram); errados {ruins[:3]} {O.FALHAS[:1]}')


def P2():
    ruins = []
    for letra in ('a', 'c'):
        for caso in ('fica', 'solto'):
            E = mundo(); casa(E, 2, ('balcao',), bolsa=300); carrega_(E, 40); poe_peca(E, 1); k = aprendiz(E, ('malho', 'balança'))
            if letra == 'c':
                while estado.sorte(E, f'oficina|recruta|{k}').random() < .25: ap(E, ['relogio', 6])
                ap(E, ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia'] + 7])
            with Vigia() as v:
                v.ve(E); xid = visita(E, 'recruta', quem=O._adultos(E, lid(E), 9)[1], rapaz=k); ok, t = com(E, f'responde {xid} {letra}'); v.ve(E, t); nm = E['gente'][k]['nome']
                if not ok or 'não trabalha nem recebe' not in t: ruins.append((letra, caso, 'a tela', t))
                tela = com(E, 'casa ver')[1]; ok, t = com(E, f'casa porta {k} {outro_lugar(E)}')
                if f'{nm} (aprendiz, fora)' not in tela or ok or 'não está aqui' not in t: ruins.append((letra, caso, 'ver/porta', t, tela[:300]))
                if caso == 'solto': ok, t = com(E, f'casa solta {k}'); v.ve(E, t); ruins += [] if ok and 'não está aqui' in t else [(letra, 'solta', t)]
                if O.custo_semana(E, EU)['paga'].get(k): ruins.append((letra, caso, 'cobra'))
                metal = E['gente'][EU]['carga']['metal:0']; m0 = E['gente'][k]['moedas']; tr = dict(E['gente'][k].get('treino') or {}); its = set(E['itens']['itens']); aqui = lid(E); ap(E, ['pessoa', EU, 'lugar', 'poe', outro_lugar(E)]); E['turno']['notas'] = []
                for _ in range(27): dia(E); v.ve(E); ruins += [(letra, caso, 'balcão aberto')] if O.balcao_aberto(E, EU) else []
                if E['gente'][EU]['carga']['metal:0'] != metal or E['gente'][k]['moedas'] != m0 or (E['gente'][k].get('treino') or {}) != tr or [i for i in set(E['itens']['itens']) - its if E['itens']['itens'][i].get('feito_por') == k]: ruins.append((letra, caso, 'trabalhou fora'))
                for _ in range(32): dia(E); v.ve(E)
                volta = f'{nm} volta para casa' in notas(E)
                if estado.fora(E, k) or volta != (caso == 'fica') or (k in O.da_casa(E, EU)) != (caso == 'fica') or caso == 'fica' and not O.na_casa(E, k, EU): ruins.append((letra, caso, 'a volta', volta, estado.fora(E, k)))
                if v.ruins: ruins.append((letra, caso, v.ruins[:2]))
    meta('P2', not ruins and not O.FALHAS, f'recrutado com e sem peça, da casa e já solto: 28 dias fora sem trabalhar, treinar, cobrar nem abrir balcão; a volta: errados {ruins[:3]} {O.FALHAS[:1]}')


CAI = []
@G.em('bloco.passou', ordem=98)
def _cai(E, *a, **k):
    if CAI and E['relogio']['dia'] >= CAI[0]: CAI.clear(); O._nota(E, 'A casa atrasou: ' + O.desce(E, 'atraso', EU))      # a noite do meio leva um nível


def P3():
    ruins = []; n = 0
    def v_(nome, ok, *t):
        nonlocal n
        n += 1
        if not ok: ruins.append((nome,) + tuple(str(x)[-260:] for x in t))
    S = mundo_p(); casa(S, 3, ('mastim',), bolsa=1500); carrega_(S); folga(S); cri = next(l for l in sorted(S['lugares']) if S['lugares'][l].get('pop') and l != lid(S)); SB = pickle.dumps(S)
    real = O.feito; O.feito = lambda E, n_: (True, '')
    try:
        for cmd, nivel_ in (('casa sobe', 3), ('casa canto fole_burro', 3), ('filial', 4)):
            for como in ('no meio', 'parada', 'desce'):
                E = pickle.loads(SB); estado.da_etapa_registra(E)
                if cmd == 'filial':
                    soc = next(k for k in O._adultos(E, lid(E), 0) if O._p(E, k).get('papel') != 'guarda'); ap(E, ['pessoa', soc, 'lugar', 'poe', cri]); c_ = f'casa filial {cri} {soc}'
                else: c_ = cmd
                muda_x(E, nivel=nivel_); total = None
                with Vigia() as v:
                    v.ve(E); p0 = prata(E)
                    if cmd == 'filial':      # a obra da filial, já paga e aberta (o que ela pede de feito é de outra prova)
                        ef = O._abre_obra(E, EU, lid(E), dict(k='filial', lid=cri, pid=soc, blocos=T.FILIAL['blocos']), min(T.FILIAL['prata'], E['gente'][EU]['moedas']), {}, 'abre a casa de fora', paga_em=cri); v.ve(E, ' '.join(ef))
                    b0 = E['gente'][EU]['moedas']
                    if como == 'no meio': CAI.append(E['relogio']['dia'] + 1); ok, t = com(E, c_ + ('' if cmd == 'filial' else ' sim')); CAI.clear()
                    else:
                        ok, t = com(E, c_ + ' 1 sim') if cmd != 'filial' else (True, ''); v.ve(E, t); v_((cmd, como, 'abre'), ok and O.ox(E, EU)['obra'], t)
                        if como == 'parada': t = O.desce(E, 'atraso', EU)
                        else: ok, av = com(E, 'casa desce'); v_((cmd, 'desce avisa da obra'), ok and 'a obra fica guardada' in av and 'Nada mudou' in av, av); ok, t = com(E, 'casa desce sim')
                    v.ve(E, t); x = O.ox(E, EU); g = (x.get('guardadas') or [None])[0]
                    v_((cmd, como, 'guardada'), g and not x['obra'] and x['nivel'] == nivel_ - 1 and 'guardada' in t and f'nível {nivel_}' in t and 'PRONTO' not in t, t)
                    if not g: continue
                    if como == 'no meio': m_ = re.search(r'trabalha (\d+) bloco', t); v_((cmd, 'conta os blocos'), m_ and int(m_[1]) == g['feitos'] and f"{g['feitos']} de {g['blocos']}" in t, t)
                    ok, t = com(E, c_); v_((cmd, como, 'recusa e diz o nível'), not ok and f'nível {nivel_}' in t or cmd == 'casa sobe', t)
                    v_((cmd, como, 'a tela'), 'Obra guardada' in com(E, 'casa ver')[1] and 'guardada' in ' '.join(O.mesa(E)))
                    muda_x(E, nivel=nivel_); v.ve(E); f0 = g['feitos']; b0 = E['gente'][EU]['moedas']; carga0 = {b_: n_ for b_, n_ in E['gente'][EU]['carga'].items() if b_.startswith(('metal', 'madeira'))}; vez = 0; d0 = E['relogio']['dia']; tot = ''
                    ap(E, ['pessoa', EU, 'marca.oficina_paga', 'poe', d0 + 60])
                    while O._obras(O.ox(E, EU)) and vez < 12: folga(E); ok, t = com(E, c_); tot += t; v.ve(E, t); vez += 1
                    x = O.ox(E, EU); feita = {'casa sobe': x['nivel'] == nivel_ + 1, 'casa canto fole_burro': 'fole_burro' in x['canto'].values(), 'filial': bool(x.get('filial'))}[cmd]
                    v_((cmd, como, 'segue sem pagar'), feita and 'sem pagar outra vez' in tot and 'PRONTO' in tot and E['gente'][EU]['moedas'] >= b0 and all(E['gente'][EU]['carga'].get(b_, 0) == n_ for b_, n_ in carga0.items()) and prata(E) == p0 and not estado.valida(E), tot, b0 - E['gente'][EU]['moedas'], x)
                    v_((cmd, como, 'a vigia'), not v.ruins, v.ruins[:2])
        # a casa perdida com a obra: volta guardada; e o prazo que passa diz o que se perdeu
        for volta in (True, False):
            E = pickle.loads(SB); estado.da_etapa_registra(E); l_ = lid(E)
            with Vigia() as v:
                v.ve(E); ok, t = com(E, 'casa canto fole_burro 1 sim'); v.ve(E, t); E['turno']['notas'] = []
                if not O.ox(E, EU)['obra']: v_('abre canto', False, t); continue
                ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); G.avisa('queda.oficina', E, EU, l_, 'calote'); v.ve(E); v_('a queda diz a obra', 'A obra paga' in notas(E), notas(E))
                if volta: dia(E, 10); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', l_]); ok, t = com(E, 'casa ver'); v.ve(E, t); x = O.ox(E, EU); v_('volta guardada', ok and 'A casa volta' in t and x and x['nivel'] == 2 and x['guardadas'], t)
                else:
                    E['turno']['notas'] = []
                    for _ in range(184): dia(E); v.ve(E)
                    v_('o prazo diz o que se perdeu', 'já não volta' in notas(E) and 'perdem-se' in notas(E) and not O._m(E, EU).get('oficina_x_perdida'), notas(E))
                v_('a vigia', not v.ruins, v.ruins[:2])
        E = pickle.loads(SB); estado.da_etapa_registra(E); com(E, 'casa canto fole_burro 1 sim'); O.desce(E, 'atraso', EU); ok, t = com(E, 'casa larga'); ok2, t2 = com(E, 'casa larga sim'); v_('larga a guardada', ok and ok2 and 'guardada' in t and 'perde' in t and 'perdem-se' in t2 and not O._obras(O.ox(E, EU)), t, t2)
    finally: O.feito = real; CAI.clear()
    meta('P3', not ruins and n > 40 and not O.FALHAS, f'a obra paga em {n} medidas (subir, canto e filial; a queda no meio, com a obra parada e por querer; a casa perdida que volta e a que não volta; largar): erradas {ruins[:3]} {O.FALHAS[:1]}')


def P4():
    ruins = []
    for lado in ('brasa_velha', 'mesa_comprida'):
        E = mundo_p(); casa(E, 3, ('mastim', lado), bolsa=300); carrega_(E); folga(E); x = O.ox(E, EU); x['calado'][lado] = True; muda_x(E, calado=x['calado']); ap(E, ['relogio', 5 - E['relogio']['bloco']]) if E['relogio']['bloco'] < 5 else None
        c0 = dict(E['gente'][EU]['carga']); t0 = estado.agora(E); CAI.append(E['relogio']['dia'] + 1)
        with Vigia() as v: v.ve(E); ok, t = com(E, f'casa conserta {lado}'); v.ve(E, t)
        CAI.clear(); foram = estado.agora(E) - t0; total = T.CONSERTA[lado][0]
        if not ok or lado in O.ox(E, EU)['canto'].values() or 'Siga com' in t or total > 1 and ('ficou sem objeto' not in t or f"passaram {estado.tantos(foram, 'bloco')}" not in t and foram < 6) or any(E['gente'][EU]['carga'].get(b, 0) != c0.get(b, 0) for b in T.CONSERTA[lado][1] if b != 'comida' and 'ficou sem objeto' in t) or v.ruins: ruins.append((lado, foram, total, t, v.ruins[:2]))
    meta('P4', not ruins and not O.FALHAS, f'o conserto cujo canto a noite leva: para, conta os blocos que passaram, não gasta a matéria, não manda seguir; errados {ruins[:2]} {O.FALHAS[:1]}')


def varre(s, dias, passo=1.0, fala=False):
    """uma semente: comandos sorteados pela porta do jogo, os dias passando, e as desgraças forçadas; a vigia depois de cada coisa. (o que houve, o que saiu errado)"""
    r = random.Random(4000 + s); V._R.seed(s); E = mundo_p(); casa(E, 2 + s % 3, ('balcao', 'brasa_velha')[:1 + s % 2], bolsa=1200); carrega_(E, 200); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4], ['pessoa', EU, 'marca.caderno', 'poe', {f'liga/{k}': {'t': f'a liga {k}', 'd': 1} for k in 'abc'}])
    d0 = E['relogio']['dia']; c0 = lid(E); cont = collections.Counter(); ex = []; real = O.feito; O.feito = lambda E_, n_: (True, '')      # o que cada nível pede de feito é da C5 da outra prova: aqui sobe-se
    def vivos(l=None): return [k for k in O._adultos(E, l or lid(E), 0) if E['gente'][k]['estado'] == 'vivo']
    def peca(): L = [i for i, it in E['itens']['itens'].items() if it.get('dono') == EU and not it.get('uso')]; return r.choice(L) if L else poe_peca(E, r.randrange(3))
    def da_casa(): return r.choice(list(O.da_casa(E, EU)) or vivos() or ['x'])
    def obra():
        L = O._obras(O.ox(E, EU)); return O._obra_cmd(r.choice(L)) if L else 'casa sobe'
    def lado(): return r.choice([l for l in T.LADO_DE])
    cmds = [lambda: obra(), lambda: obra(), lambda: 'casa sobe sim', lambda: f'casa canto {lado()} sim', lambda: f'casa canto {lado()} sim', lambda: f'casa conserta {r.choice(sorted((O.ox(E, EU) or {}).get("calado") or {}) or [lado()])}', lambda: 'casa desce sim' if r.random() < .3 else 'casa desce', lambda: 'casa larga sim' if r.random() < .3 else 'casa larga',
            lambda: f'casa solta {da_casa()}', lambda: f'casa solta {da_casa()} sim', lambda: f'casa licao {da_casa()} obra', lambda: f'casa porta {da_casa()} {r.choice(povoados)} sim', lambda: f'casa licao {da_casa()} {r.choice(list(legado.T.LICOES))}', lambda: f'casa licao {da_casa()} {r.choice(list(legado.T.LICOES))}', lambda: f'casa vende {peca()} {r.choice(list(T.LOJA))}', lambda: f'casa vende {peca()} justo fiado={r.choice(vivos() or ["x"])}',
            lambda: 'casa vende sim', lambda: f'casa fundos {peca()} sim', lambda: f'casa guarda {peca()}', lambda: 'casa guarda metal:0=3', lambda: 'casa conta guarda 12', lambda: 'casa conta tira 5', lambda: 'casa mesa', lambda: 'casa mostra', lambda: 'casa acode', lambda: 'casa arma', lambda: 'casa ver', lambda: 'ver', lambda: f'casa filial {r.choice(povoados)} {r.choice(todos())} sim',
            lambda: f'casa escola funda {r.choice(todos())} precisa tudo casa sim', lambda: 'casa escola', lambda: f'casa publica {r.choice(list(legado.T.PUBLICA))} sim', lambda: 'casa publica', lambda: f'sinal {peca()} {r.choice(["poe", "tira", "costura"])}', lambda: 'imitador ' + r.choice(['banco', 'parte', 'denuncia'])]
    povoados = [l for l, v_ in sorted(E['lugares'].items()) if v_.get('pop')]
    def todos(): return [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k != EU and (p.get('idade') or 30) >= 18] or ['x']
    def desgraca():
        """uma queda, um atraso, uma morte, uma viagem, um recrutador, uma casa perdida ou uma casa nova"""
        x = O.ox(E, EU); casa_ = O._lid(E, EU); k = 'casa' if not casa_ and r.random() < .5 else 'volta' if casa_ and casa_ != lid(E) and r.random() < .5 else r.choice(('desce', 'bolsa', 'morte', 'socio', 'viagem', 'volta', 'recruta', 'recruta', 'recruta', 'recruta', 'perde', 'casa', 'gente', 'gente', 'gente', 'gente', 'gente', 'gente', 'rico', 'rico', 'visita', 'visita', 'dilema', 'noite', 'some', 'some', 'some')); cont[k] += 1
        if k == 'desce': return O.desce(E, 'atraso', EU)
        if k == 'some':      # ele, ou alguém dali, some por uns dias: na cela, na mão de alguém, na estrada, longe
            m = EU if r.random() < .5 else r.choice(vivos() or [EU]); w = r.choice(('detido', 'cativo', 'viagem', 'some')); est = next(y for y, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada'); po = E['lugares'][est]['ponta']
            if w == 'some' and m == EU or w == 'viagem' and lid(E) not in po: w = 'cativo'
            if not any((E['gente'][m].get('marca') or {}).get(y) for y in ('detido', 'cativo', 'viagem', 'some')):
                ap(E, ['pessoa', m, f'marca.{w}', 'poe', dict(detido=dict(g=2, viu=[], onde=lid(E), por='furto', ate=E['relogio']['dia'] + 90, desde=E['relogio']['dia'], com=None, olhou=0, falou=0), cativo=dict(por='bando', de=None, onde=est, d=E['relogio']['dia'], preco=40, pago=0, olhou=0, vigia=9, tentou=None, fez=0, falhas=0, feitos=1),
                    viagem=dict(estrada=est, sai=po[0], para=po[1], feitos=1, longe=2, fase='anda', com=[]), some=dict(onde=povoados[0], casa=1, volta=E['relogio']['dia'] + 40))[w]]); sumidos.append((m, w)); cont['some ' + ('ele' if m == EU else 'outro')] += 1
        if k == 'noite': CAI.append(E['relogio']['dia'] + 1)
        if k == 'bolsa': tira_prata(E, r.choice((0, 9, 14)))
        if k == 'morte' and O.da_casa(E, EU): m = r.choice(list(O.da_casa(E, EU))); ap(E, ['pessoa', m, 'estado', 'poe', 'morto']); G.avisa('morte', E, m) if r.random() < .5 else dia(E)
        if k == 'socio':
            m = next((y for y in ((x or {}).get('vendida'), ((x or {}).get('filial') or {}).get('pid'), next((o['pid'] for o in O._obras(x) if o['k'] == 'filial'), None)) if y and O._vivo(E, y)), None)
            if m: ap(E, ['pessoa', m, 'estado', 'poe', 'morto']); G.avisa('morte', E, m)
        if k == 'viagem': ap(E, ['pessoa', EU, 'lugar', 'poe', r.choice(povoados)])
        if k == 'volta' and casa_: ap(E, ['pessoa', EU, 'lugar', 'poe', casa_])
        if k == 'perde' and casa_ and r.random() < .3: ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', None]); G.avisa('queda.oficina', E, EU, casa_, 'calote') if r.random() < .5 else dia(E)
        if k == 'casa' and not casa_: ap(E, ['pessoa', EU, 'lugar', 'poe', c0 if r.random() < .5 else r.choice(povoados)]); ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_paga', 'poe', E['relogio']['dia'] + 7]); rico(E, EU, 500)
        if k == 'rico': rico(E, EU, 400); carrega_(E, 20)
        if k == 'gente' and casa_ == lid(E) and vivos():
            for po in ['aprendiz'] + r.sample(list(T.POSTO), 3):
                y = next((y for y in vivos() if y not in O.da_casa(E, EU) and not O._crianca(E['gente'][y]) and not (po == 'aprendiz' and legado._mao(E['gente'][y]))), None) if not O._cabe_mais_um(E, EU, po) else None
                if y and (ef := O.entra_ef(E, y, po)):
                    ap(E, *ef); cont['senta ' + po] += 1
                    if po == 'aprendiz': z = legado._esc(E, EU); z['L'][-1]['licoes'] = ['malho', 'balança', 'fogo'][:r.randrange(1, 4)]; z['L'][-1].update(meia={'erro': 2}) if r.random() < .5 else None; z['L'][-1].update(obra=1, pediu=1) if r.random() < .5 else None; ap(E, legado._esc_ef(E, z))      # um que já sabe bater e atender, e às vezes com uma lição e a peça de quem morreu a meio
        if k == 'recruta' and (A := O._quem_no_posto(E, 'aprendiz', EU)) and casa_ == lid(E) and len(vivos()) > 1 and not (O.oc(E).get('oficina/visita') or {}).get('aberta'):
            ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(O._abre_visita, E, dict(k='recruta', dados=dict(quem=next(y for y in vivos() if y != A[0]), rapaz=A[0])))
            if xid and xid != 'barrado': return manda(f'responde {xid} {r.choice("aac")}')
        if k == 'visita' and casa_ == lid(E) and not (O.oc(E).get('oficina/visita') or {}).get('aberta'):
            w = r.choice(list(T.VISITAS)); d_ = O._visita_pede(E, EU, w) if x else None
            if d_:
                ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(O._abre_visita, E, dict(k=w, dados=d_)); cont['v ' + w] += 1
                if xid and xid != 'barrado': return manda(f"responde {xid} {r.choice(list(E['mundo']['caixa'][xid]['opcoes']))}")
        if k == 'dilema' and not (O.oc(E).get('oficina/dilema') or {}).get('aberto'):
            w = r.choice(list(marca_viva.T.DILEMAS)); P_ = marca_viva._pede_quem(E, w)
            if P_:
                ap(E, ['mundo', 'oculto', 'oficina/ritmo', 'poe', {}]); xid = q(marca_viva.abre_porta, E, dict(area='dilema', k=w, dados=dict(de=P_[0]), passo='dilema'))
                if xid: cont['d ' + w] += 1; return manda(f"responde {xid} {r.choice(list(E['mundo']['caixa'][xid]['opcoes']))}")
        return ''
    def manda(txt):
        ok, t = com(E, txt); cont['feito' if ok else 'recusa'] += 1
        if ok: cont[' '.join(txt.split()[:2]) if txt.startswith('casa') else txt.split()[0]] += 1
        return t if ok else ''
    def sorteia():
        """até cinco comandos ao acaso, a vigia depois de cada um, parando no primeiro que a casa aceita"""
        for _ in range(5):
            c = cmds[r.randrange(len(cmds))](); t = manda(c)
            if t: return c + ': ' + t
            v.ve(E)
    sumidos = []; ult = ''; [desgraca() for _ in range(6)]
    try:
        with Vigia() as v:
            v.ve(E); p0 = prata(E)
            while E['relogio']['dia'] - d0 < dias and not v.ruins and E['gente'][EU]['estado'] == 'vivo':
                E['turno']['notas'] = []
                for faz in ((desgraca,) if r.random() < .55 else ()) + (sorteia,):
                    antes = set(E['mundo']['caixa']) if 'caixa' in E['mundo'] else set(); ult = f'{faz.__name__}'; t = faz() or ''; ult += ' ' + str(t)[:300]; v.ve(E, t); E['turno']['notas'] = []
                    if v.ruins: break
                CAI.clear()
                if sumidos and r.random() < .35: m, w = sumidos.pop(0); E['gente'][m]['estado'] == 'vivo' and ap(E, ['pessoa', m, f'marca.{w}', 'poe', None])      # e volta
                if E['gente'][EU]['moedas'] < 40 and r.random() < .3: rico(E, EU, 400); carrega_(E, 20)
                if (ab := marca_viva._aberto(E)) and r.random() < .4: v.ve(E, manda(f"entrega como={r.choice(list(marca_viva._bigorna(ab)) + ['recusa'])}"))
                if max(E['gente'][EU]['corpo'][c] for c in ('cansaco', 'sono')) >= 4 and not O._na_rua(E): folga(E); v.ve(E)
                for _ in range(max(1, int(r.choice((1, 1, 1, 2, 3, 7)) * passo))):
                    dia(E); v.ve(E); E['turno']['notas'] = []
                    if v.ruins: ult = 'o dia'; break
                if prata(E) != p0: v.ruins.append((E['relogio']['dia'], f'prata {prata(E) - p0}', ult)); break
                if cont['feito'] % 20 == 0 and (x_ := estado.valida(E)): v.ruins.append(('valida', x_[:2], ult)); break
            ex += [(s, y, ult) for y in v.ruins[:2]]; cont['vistas'] = v.n
            if (x_ := estado.valida(E)): ex.append((s, 'valida', x_[:2]))
            if O.FALHAS: ex.append((s, 'recusas do gravador', O.FALHAS[:2]))
    except (Exception, SystemExit): ex.append((s, ult, traceback.format_exc()[-1500:]))
    finally: O.feito = real; CAI.clear()
    cont['dias'] = E['relogio']['dia'] - d0
    return cont, ex


def P5(sementes=(1, 2, 3), dias=90):
    tot = collections.Counter(); ruins = []
    for s in sementes: c, ex = varre(s, dias, 1.0); tot += c; ruins += ex; O.FALHAS.clear()
    if '-v' in sys.argv: print('     ', dict(tot))
    meta('P5', not ruins and tot['vistas'] > 300 and tot['feito'] > 40, f"{len(sementes)} sementes, {tot['dias']} dias, {tot['feito']} comandos feitos e {tot['recusa']} recusados, {tot['vistas']} vistas da casa inteira; errados {ruins[:3]}")


if __name__ == '__main__':
    if 'longa' in sys.argv:
        dias = next((int(a[5:]) for a in sys.argv if a.startswith('dias=')), 400); L = [int(a) for a in sys.argv[1:] if a.isdigit()] or range(1, 9); mau = 0
        for s in L: t = time.process_time(); c, ex = varre(s, dias); mau += bool(ex); O.FALHAS.clear(); print('FALHA' if ex else 'ok   ', 'semente', s, dict(c), f'{time.process_time() - t:.0f} s', *ex, sep=' ', flush=True)
        sys.exit(1 if mau else 0)
    for k in [a for a in sys.argv[1:] if re.fullmatch(r'P\d', a)] or ['P1', 'P2', 'P3', 'P4', 'P5']:
        t = time.process_time(); O.FALHAS.clear()
        try: globals()[k]()
        except (Exception, SystemExit): meta(k, False, traceback.format_exc()[-1800:])
        if '-v' in sys.argv: print(f'     ({time.process_time() - t:.1f} s)')
    print(f'{len(ERROS)} falha(s); {time.process_time() - T0:.0f} s' + (f': {ERROS}' if ERROS else '')); sys.exit(1 if ERROS else 0)
