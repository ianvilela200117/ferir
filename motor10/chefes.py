#!/usr/bin/env python3
"""chefes.py — A ETAPA DA VARIEDADE, ÁREA 3: OS QUATORZE QUE TÊM NOME (as partes e o jeito de matar, a regra de cada um na luta, os conjuntos, os quatro fins, a entrada).      (variedade)
Os números: tabelas_chefes.py. O segredo do mundo: tabelas_segredo.FERAS. As regras: projeto/etapa_variedade/regras/03_chefes.md. Quem o importa e lhe passa a vez é o feras.py.

O QUE O MUNDO GUARDA
  mundo.oculto['chefe/K']         nome, especie, cat, essencia, habito, motivo, medo, partes, lugar, estado, dia, acorda (o dia em que acordou, ou nada) · rancor, volta, deixou (o engano já lhe levou uma parte), preso, ninho, trato, premio, nivel
  mundo.oculto['feras/ordem']     a fila do que ainda não chegou: [[tipo, chave, lugar, dia], ...]     mundo.oculto['feras/vem'] = [espécie, lugar, dia] (o sinal já se ouviu, o bicho chega no dia)
  mundo.oculto['feras/efeitos']   o que tem prazo, com o contrário a aplicar: [dict(k, tipo, lid, chave, volta, ate)]     mundo.oculto['feras/depois'] = [[dia, K, 'matar'|'sucessor'], ...]
  mundo.oculto['feras/ult']       a última luta: {nome do corpo: dict(jeito, humor, partes, chefe)}     mundo.oculto['feras/carcaca'] = {K: dict(lid, ate, partes)}
NA LUTA (S se salva e se relê): S['cv'] = dict(k, nome, x, ...); no lutador, chefe_k, conj {K: quantas peças}, cv_carga e cv_gastou (os bens que a resposta gasta), cv_reserva (armas fora de uso).

Comandos (também pelo feras.py; só no mundo com o marco da etapa):
  python3 chefes.py chefes                     os que você conhece pelo nome
  python3 chefes.py chefe K                    a página dele: o que não está no caderno é "?"
  python3 chefes.py seguir K                   1 bloco no lugar dele: o hábito
  python3 chefes.py ouvir PESSOA K              1 bloco: o porquê dele, da boca de quem vive perto (a página do K diz quem)
  python3 chefes.py coisa K [de=FERREIRO]      a peça de bancada que o fim dele pede (ou a encomenda, por três vezes a matéria)
  python3 chefes.py enganar K | curar K | aliar K
  python3 chefes.py enfrentar K [com=ID,ID] [correia]     a luta; `correia`: 1 de couro por pessoa, no pulso
  python3 chefes.py tirar PARTE [de=K] [com=ID] [sal]     1 bloco junto do corpo · python3 chefes.py rematar K · soltar K (o que caiu preso, ou o aliado)
  python3 chefes.py paga K                     o trato do mês · python3 chefes.py tempera K [sal]     o frasco do sangue dele entra na próxima peça de metal
  python3 chefes.py febre PESSOA · ontem       o que três peças do Bolor, e três de Mestre Ontem, fazem fora da luta
  python3 chefes.py mestre                     SÓ O MESTRE: todos, a fila, os prazos
"""
import json, math, os, sys
import ganchos as G
import tabelas as T
import tabelas_chefes as C
import tabelas_segredo as SG

FE = SG.FERAS; NOMES = tuple(C.DEIXA)
VIGOR = {}      # só a prova escreve aqui
COMANDOS = ('chefes', 'chefe', 'seguir', 'ouvir', 'coisa', 'enganar', 'curar', 'aliar', 'enfrentar', 'tirar', 'rematar', 'soltar', 'paga', 'tempera', 'febre', 'ontem', 'mestre')
MATERIAL = {m: dict(k=k, parte=p, nome=n, ess=e) for k, (L_, _) in C.DEIXA.items() for p, m, n, e in L_}      # o nome do material -> de quem é
MATERIAL[C.BADALO[0]] = dict(k='sineiro', parte='badalo', nome=C.BADALO[1], ess=C.BADALO[2])


def _L(): import luta; return luta
def _D(): import luta; return luta.D
def _F(): import feras; return feras
def ficha(k): return FE['CHEFE'][k]
def cat(k): return FE['CHEFE'][k]['cat']
def nome(k): return FE['CHEFE'][k]['nome']


# ---------- quem é ele na luta ----------
def monta(k, nome_=None, **mais):
    """o lutador do chefe K, pronto para o luta.nova: o corpo que a luta já roda, com o nome, o nível e a categoria dele"""
    import bichos
    d = ficha(k); mais.setdefault('nivel', d['nivel'])
    p = bichos.bicho(d['corpo'], nome=nome_ or d['nome'], cat=d['cat'], **mais); p['moral'] = 'firme'; p['lider'] = True; p['chefe_k'] = k
    if not p.get('bicho'): p['da_var'] = list(p.get('da_var') or ()) + ['chefe_k']
    return p


def lacaios(k):
    """os que lutam com ele: [(espécie, nome, categoria)], um degrau abaixo do chefe de categoria 3 ou mais (nunca abaixo do que a espécie já é)"""
    import estado
    out = []
    for esp, n in ficha(k).get('lacaios') or C.LACAIOS.get(k, ()):
        e = estado.especie(esp) or {}
        for i in range(n): out.append((esp, f"{e.get('nome', esp)} {i + 1}", max(e.get('cat', 0), cat(k) - (cat(k) > 2))))
    return out


@G.em('ficha.bicho')
def _ficha_bicho(p, F):
    if p.get('chefe_k'): F['chefe_k'] = p['chefe_k']
    for k in ('cv_sabe', 'conj', 'cv_carga'):
        if p.get(k): F[k] = p[k]


def _arma(S):
    """põe S['cv'], uma vez, se há um deles na luta"""
    if S.get('cv'): return S['cv']
    f = next((x for x in S['L'] if x.get('chefe_k')), None)
    if not f: return None
    S['cv'] = dict(k=f['chefe_k'], nome=f['nome'], x=f['x'], dito=[])
    v = VIGOR.get(f['chefe_k'], C.VIGOR.get(f['chefe_k'], (1, 0, 0, 1))); cheio = f['pv'] >= f['pvmax']; f['pvmax'] = int(f['pvmax'] * v[0]); f['pv'] = f['pvmax'] if cheio else int(f['pv'] * v[0]); S['cv']['mais'] = v[1]; S['cv']['acoes'] = v[2]; S['cv']['casco'] = v[3]
    if not f.get('bicho'): f['quite'] = True      # o que foge e tem nome não vira desafeto: ele já tem a história dele
    if isinstance(f.get('fera'), dict): f['fera']['ess'] = ficha(f['chefe_k'])['ess']
    return S['cv']


def _v(S, *ks):
    """o chefe da luta, de pé, se é um destes (sem nomes: qualquer um); senão None"""
    c = S.get('cv')
    if not c or ks and c['k'] not in ks: return None
    f = _L().por_nome(S, c['nome']); return f if f and f['estado'] == 'pe' else None


def _diz(S, que, txt):
    """uma frase da regra que acaba de morder, uma vez por luta: é o erro que ensina"""
    if que not in S['cv']['dito']: S['cv']['dito'].append(que); _L().diz(S, txt)


def _resp(S, txt=None):
    """a resposta aconteceu: a luta a mostra, e a página do medo se escreve quando ela fecha"""
    S['cv']['resp'] = True
    if txt: _diz(S, 'resp:' + txt[:12], txt)


def _sabe(S, f=None): return bool(S.get('cv')) and (S['cv']['k'] in (S.get('cv_sabe') or ()) or any(S['cv']['k'] in (x.get('cv_sabe') or ()) for x in S['L'] if x['lado'] != (_L().por_nome(S, S['cv']['nome']) or {}).get('lado')))


def _tem(f, bem): return max((f.get('cv_carga') or {}).get(bem, 0), (f.get('fera_carga') or {}).get(bem, 0))


def _gasta(f, bem, n=1):
    if (f.get('fera_carga') or {}).get(bem, 0) >= n: _F()._gasta(f, bem, n); return
    c = f.setdefault('cv_carga', {}); c[bem] = c.get(bem, 0) - n; g = f.setdefault('cv_gastou', {}); g[bem] = g.get(bem, 0) + n


def _metal(S, f):
    """quanto metal está à vista em f: as partes de malha e de placa, e a arma que não é de madeira nem de corpo"""
    n = sum({'placa': 2, 'malha': 1}.get(x.get('material'), 0) for x in (f.get('partes') or {}).values()); w = f.get('arma') or {}
    if not f.get('bicho') and not f.get('sem_arma') and S['itens'].get(w.get('item'), {}).get('nome') != 'as mãos' and not w.get('distancia') and w.get('maos') is not None: n += 1
    return n + (1 if f.get('escudo') else 0)


def _nas_maos(S, f):
    """f luta de mãos vazias? (as mãos, ou a arma que quebrou)"""
    if f.get('bicho'): return False
    it = S['itens'].get((f.get('arma') or {}).get('item')) or {}; return bool(f.get('sem_arma') and not f.get('arma2') or it.get('nome') == 'as mãos' or (it.get('dur') or [1])[0] <= 0)


def _arde(f):
    """f está em fogo? (o filete, a ferida que queima, ou a regeneração que uma tocha calou)"""
    d = f.get('fera') or {}; return bool(f.get('queimando') or any(x[2] == 'fogo' for x in f.get('filetes') or ()) or (d.get('q') or [''])[0] == 'fogo' and 'regenera' in (d.get('calado') or ()))
def _molhado(S, f): import magia; return magia._molhado(S, f) or bool((f.get('est') or {}).get('molhado')) or _F()._esta(S, f, 'encharcado')
def _preso(S, f): return bool(_F()._esta(S, f, 'preso') or _F()._esta(S, f, 'enraizado') or f.get('preso') or f.get('agarrado'))
def _gelado(el): return el in ('água', 'gelo')


def _fere(S, e, q, txt, quem=None):
    """dano que não é golpe: o teto que cai, o raio"""
    L = _L(); q = max(0, int(q)); e['pv'] -= q; S['dano_r'] += q / e['pvmax']; e['agressor'] = quem or e.get('agressor'); L.diz(S, f"    {e['nome']} {txt}: {q} ({max(e['pv'], 0)}/{e['pvmax']})")
    if e['pv'] <= 0: L._cai(S, e, q)


def _dados(S, f, vezes):
    """as armas do corpo de f rolam `vezes` os dados (1: volta ao que era)"""
    c = S['cv']
    if 'dados' not in c: c['dados'] = [w['dado'] for w in f.get('armas_corpo') or []]
    for w, d in zip(f.get('armas_corpo') or [], c['dados']): n, x = d.split('d'); w['dado'] = f'{int(n) * vezes}d{x}'


# ---------- as rodadas ----------
@G.em('luta.abre', 60)
def _abre(S): _arma(S)


@G.em('luta.rodada', 60)
def _rodada(S):
    _conj_rodada(S)
    f = _v(S)
    if not f: return
    c = S['cv']; k = c['k']; L = _L(); outro = L.inimigos(S, f)
    if k == 'sineiro':
        c['conta'] = c.get('conta', 0) % C.TRES + 1; _dados(S, f, C.TRES if c['conta'] == C.TRES else 1)
        L.diz(S, f"  {f['nome']} {('conta UMA, e ronda', 'conta DUAS, e ronda', 'conta TRÊS, e vem')[c['conta'] - 1]}")
    elif k == 'trovao-manco' and {'chuva', 'vento'} & set(S['tempo']) and S['r'] % 2 == 0: _raio(S, f)
    elif k == 'fiandeira':
        som = c.get('som') or {}; c['alvo'] = max((o for o in outro if som.get(o['nome'])), key=lambda o: som[o['nome']], default={}).get('nome') if S['r'] > 1 else (outro[0]['nome'] if outro else None); c['canta'] = c['alvo'] if som.get(c['alvo'], 0) >= C.SOM['escudo'] else None; c['som'] = {}
        if S['r'] > 1 and not c['alvo']: _resp(S); L.diz(S, f"  {f['nome']} para, e escuta")
        elif S['r'] > 1: L.diz(S, f"  {f['nome']} vira a cabeça para {c['alvo']}" + (': mas o metal canta em toda parte, e ela bate no som, não em quem o faz' if c['canta'] else ''))
    elif k == 'mae-do-brejo' and c.get('bocas') and _arde(f): _resp(S, f"  Enquanto arde, {f['nome']} não abre boca nova")
    elif k == 'mestre-ontem' and S['r'] % C.VOLTA_CADA == 0: c['cortou'] = False


def _raio(S, f):
    c = S['cv']; L = _L(); P = [o for o in L.de_pe(S, L.outro(f['lado']))]
    if c.get('fincada'):
        it = S['itens'].get(c['fincada'][1]); L.diz(S, f"  O RAIO cai na arma fincada na casa {c['fincada'][0]}"); _resp(S)
        if it: it['dur'][0] = max(1, it['dur'][0] - 1)
        f['atordoado'] = max(f['atordoado'], C.RAIO_DESCE); L.diz(S, f"  {f['nome']} desce atrás do raio, no ferro errado, e fica no chão"); return
    dono = next((o for o in P if par(S, o, 'trovao-manco')), None); alvo = dono or max(P, key=lambda o: _metal(S, o), default=None)
    if not alvo or not dono and _metal(S, alvo) <= 0: _resp(S); L.diz(S, '  O raio procura metal, não acha, e cai no morro'); return
    q = alvo['pvmax'] * C.RAIO_PV; q = _raio_corta(S, alvo, q); L.diz(S, f"  O RAIO cai em {alvo['nome']}, que é quem mais tem metal"); _fere(S, alvo, q, 'leva o raio', quem=f['nome']); alvo['atordoado'] = max(alvo['atordoado'], 1)


@G.em('luta.turno', 60)
def _turno(S, f):
    _conj_turno(S, f)
    if not S.get('cv') or f['nome'] != S['cv']['nome']: return
    k = S['cv']['k']; L = _L()
    if S['cv'].get('acoes'): f['_uni_mais'] = f.get('_uni_mais', 0) + S['cv']['acoes']
    if k == 'coroa-rasa' and not any(o is not f and o.get('bicho') == 'lobo' for o in L.de_pe(S, f['lado'])): f['_uni_mais'] = f.get('_uni_mais', 0) + C.SO_MAIS; _diz(S, 'so', f"  Não há mais quem mandar: {f['nome']} vem sozinho, e vem depressa")
    if k == 'mae-do-brejo' and S['cv'].get('bocas') and not _arde(f):
        for _ in range(S['cv']['bocas']):
            al = [x[0] for x in L.alvos(S, f, L.arma_de(S, f))]
            if not al or f['estado'] != 'pe' or S['fim']: break
            L.golpe(S, f, al[_D().d(len(al)) - 1], L.arma_de(S, f), livre='a boca que nasceu')
    if k == 'bolor': _traco(S, f, 'regenera', S['cv'].get('seco', -1) < S['r'] and not _arde(f))
    if k == 'mae-do-brejo': _traco(S, f, 'regenera', not _arde(f))


def _traco(S, f, tr, fica):
    """o traço cala enquanto a resposta dura, e volta"""
    c = S['cv']
    if not fica and tr in f['tracos']: f['tracos'] = [x for x in f['tracos'] if x != tr]; c['calou'] = tr; _resp(S)
    elif fica and c.get('calou') == tr and tr not in f['tracos']: f['tracos'] = list(f['tracos']) + [tr]; c.pop('calou')


@G.em('luta.fecha_rodada', 60)
def _fecha(S):
    _conj_fecha(S); c = S.get('cv'); L = _L()
    if not c: return
    f = _v(S); k = c['k']
    if k == 'mestre-ontem' and f: _ontem(S, f)
    if not f or S['fim']: return
    if k == 'bolor' and c.get('seco', -1) < S['r'] and not _arde(f) and c.get('vento', -1) < S['r']:
        for o in L.inimigos(S, f):
            if L.dist(o, f) > 1 or 'sem vida' in (o.get('tracos') or ()) or o.get('veneno'): continue
            if sum(L.d20x()) + L.resistencia(S, o, 'pernas') // 2 >= C.ESPORO_CD: continue
            o['veneno'] = [max(1, int(o['pvmax'] * C.ESPORO[0])), C.ESPORO[1]]; _diz(S, 'esporo', f"  Quem fica colado em {f['nome']} respira o que ele solta"); L.diz(S, f"  {o['nome']} tosse verde: envenenado")
    if k == 'credor' and S['r'] % C.BEBE_CADA == 0:
        q = int(c.pop('bebeu', 0) * C.BEBE); q = min(q, f['pvmax'] - f['pv'])
        if q > 0 and c.get('sal', -1) >= S['r']: _resp(S, f"  O sal arde na boca de {f['nome']}: ele não bebe")
        elif q > 0: q = L._cura(S, f, q, f, 'corpo', 'bebe'); f['pv'] += q; S['dano_r'] -= q / f['pvmax']; L.diz(S, f"  {f['nome']} BEBE o que tirou (+{q}: {f['pv']}/{f['pvmax']})")
    if k == 'fiel': _sem_armas(S, f)


def _ontem(S, f):
    c = S['cv']; L = _L(); M = [o for o in L.de_pe(S, f['lado']) if o is f or 'sem vida' in (o.get('tracos') or ())]; H = c.setdefault('livro', [])
    H.append({o['nome']: o['pv'] for o in M})
    if S['r'] % C.VOLTA_CADA == 0 and len(H) > C.VOLTA_ATRAS:
        if c.get('ampulheta', 0) >= C.AMPULHETA or c.get('cortou'): _resp(S)
        else:
            de = H[-1 - C.VOLTA_ATRAS]; L.diz(S, '  A AREIA VOLTA: a noite dele recomeça')
            for o in M:
                if de.get(o['nome'], 0) > o['pv']: g = de[o['nome']] - o['pv']; o['pv'] += g; S['dano_r'] -= g / o['pvmax']; L.diz(S, f"    {o['nome']} está como estava (+{g}: {o['pv']}/{o['pvmax']})")
            H[-1] = {o['nome']: o['pv'] for o in M}
    del H[:-1 - C.VOLTA_ATRAS]


def _sem_armas(S, f):
    """quem perdeu a arma nesta luta sai dela vivo; quem veio de mãos vazias, ele não toca"""
    L = _L()
    for o in L.inimigos(S, f):
        if o.get('cv_desarmou') and _nas_maos(S, o): o['estado'] = 'saiu'; L.diz(S, f"  {f['nome']} baixa a arma diante de {o['nome']} e aponta o caminho por onde veio"); L._para(S, o, f"{o['nome']} ficou sem arma: está fora da luta, vivo")
    L._fim(S)


# ---------- o golpe ----------
@G.em('luta.fixo', 60)
def _fixo(S, f, qual, w, alvo):
    v = _conj_fixo(S, f, qual, w, alvo); c = S.get('cv')
    if not c or f['nome'] != c['nome']: return v
    if qual == 'acerto': v += c.get('mais', 0)
    if c['k'] == 'sineiro' and qual == 'defesa' and c.get('conta', C.TRES) < C.TRES: v += C.RONDA_DEF
    if c['k'] == 'fiandeira' and c.get('canta') and qual == 'defesa': v += C.CANTA['defesa']      # o metal cobre o passo de quem lhe chega
    if c['k'] == 'fiandeira' and qual == 'acerto' and isinstance(alvo, dict): v += C.CANTA['acerto'] if c.get('canta') else C.OUVE_ACERTO if alvo.get('nome') == c.get('alvo') else 0
    return v


@G.em('luta.protecao', 60)
def _protecao(prot, S, a, e, w, pc):
    c = S.get('cv')
    if not c or e['nome'] != c['nome']: return prot
    k = c['k']; L = _L(); prot *= c.get('casco', 1)
    if k == 'come-ferro': return prot * (1 + C.CASCA * c.get('casca', 0))
    if k == 'coroa-rasa':
        lobos = [o for o in L.de_pe(S, e['lado']) if o is not e and L.dist(o, e) <= 1]
        if not lobos: return prot
        if any(_arde(o) for o in lobos): _resp(S, f"    Um dos lobos arde, e a roda em volta de {e['nome']} se abre"); return prot
        _diz(S, 'roda', f"    A matilha fecha a roda em volta de {e['nome']}: o golpe entra menos"); return prot * C.RECUO_PROT
    if k == 'segura-teto' and _molhado(S, e): _resp(S, f"    {e['nome']} amolece na água"); return prot * .5
    if k == 'rescaldo': return prot * C.SOPRO_ABRE ** c.get('sopros', 0)
    return prot


@G.em('luta.feitico', 90)
def _feitico(dano, S, a, e, k, el):
    c = S.get('cv')
    if c and e['nome'] == c['nome'] and c['k'] == 'rescaldo' and _gelado(el):
        import tabelas_feras as F; ja = max(1, F.FEITICO.get(_F()._nivel_magia(k), 1)) if el in (F.DRAGOES['serra']['q'][0], _F()._oposta('fogo')) else 1; _resp(S); dano = dano * max(1, C.AGUA / ja)
    if el == 'raio': dano = _raio_corta(S, e, dano)
    if _area_magia(k): dano = _area_corta(S, e, dano)
    return dano


def _area_magia(k): import tabelas_magia as TM; return bool((TM.FEITICOS.get(k) or {}).get('area') or (TM.FEITICOS.get(k) or {}).get('tipo') == 'area')


@G.em('luta.dano', 60)
def _dano(dano, S, a, e, w):
    return _area_corta(S, e, dano) if w.get('area') else dano


@G.em('luta.golpeou', 60)
def _golpeou(S, a, e, w, dano, parte):
    _conj_golpeou(S, a, e, w, dano, parte); c = S.get('cv')
    if not c: return
    k = c['k']; L = _L(); gv = S.get('gv') or {}
    if k == 'fiandeira' and a['nome'] != c['nome']: _som(S, a, C.SOM['impacto'] if w.get('golpe') == 'impacto' else C.SOM['golpe'])
    if e['nome'] == c['nome']:                               # ele levou
        if k == 'rescaldo' and not c.get('bravo'): c['bravo'] = True; L.diz(S, f"  {e['nome']} abre os olhos. Agora ele luta")
        if k == 'sineiro' and w.get('golpe') == 'impacto' and dano > 0 and e['estado'] == 'pe' and c.get('conta'): c['conta'] = 0; _dados(S, e, 1); _resp(S, f"    A pancada soa em {e['nome']}, e ele perde a conta")
        if k == 'mae-do-brejo' and dano > 0 and e['estado'] == 'pe' and not _arde(e):
            n = min(C.BOCAS, sum(1 for _, g in e['feridas'] if g))
            if n > c.get('bocas', 0): c['bocas'] = n; L.diz(S, f"    Da ferida de {e['nome']} nasce outra boca: um ataque a mais por rodada")
        if k == 'mestre-ontem' and gv.get('crit') and S['r'] % C.VOLTA_CADA == 0: c['cortou'] = True; _resp(S, f"    O golpe pega {e['nome']} no meio da frase: esta noite não recomeça")
        if k == 'bolor' and any(x == 'fogo' for x, _ in w.get('ess') or ()): _seca(S, e)
        if k == 'fiel': _gasta_arma(S, a, w)
        return
    if a['nome'] != c['nome']: return
    if k == 'rescaldo' and w.get('area') and c.get('sopro_r') != [S['r'], a['turnos_n']]:
        c['sopro_r'] = [S['r'], a['turnos_n']]; c['sopros'] = c.get('sopros', 0) + 1; L.diz(S, f"    Depois do sopro, a escama de {a['nome']} fica fosca" + (': não há outro fôlego de fogo nele' if c['sopros'] >= C.SOPROS else ''))
        if c['sopros'] >= C.SOPROS: a['sopro'] = None
    if k == 'come-ferro' and dano > 0 and ((e.get('partes') or {}).get(parte) or {}).get('material') in ('malha', 'placa') and c.get('casca', 0) < C.CASCA_ATE: c['casca'] = c.get('casca', 0) + 1; L.diz(S, f"    {a['nome']} engole o ferro, e a casca engrossa ({c['casca']} de {C.CASCA_ATE})")
    if k == 'mao-leve' and dano > 0 and e['estado'] == 'pe' and (gv.get('crit') or e['chao']): _rouba(S, a, e)
    if k == 'credor' and dano > 0: c['bebeu'] = c.get('bebeu', 0) + dano
    if k == 'viuva': _bate_e_volta(S, a)


@G.em('luta.errou', 60)
def _errou(S, a, e, w):
    _conj_errou(S, a, e, w); c = S.get('cv')
    if not c: return
    if c['k'] == 'fiandeira' and a['nome'] != c['nome'] and w.get('golpe') == 'impacto': _som(S, a, C.SOM['impacto'])
    if c['k'] == 'viuva' and a['nome'] == c['nome']: _bate_e_volta(S, a)
    if c['k'] == 'fiel' and (S.get('gv') or {}).get('aparado'):
        if e['nome'] == c['nome']: _gasta_arma(S, a, w)
        elif a['nome'] == c['nome'] and not e.get('escudo'): _gasta_arma(S, e, _L().arma_de(S, e))
    if c['k'] == 'rescaldo' and e['nome'] == c['nome'] and not c.get('bravo'): c['bravo'] = True; _L().diz(S, f"  {e['nome']} abre os olhos. Agora ele luta")


def _gasta_arma(S, a, w):
    it = S['itens'].get(w.get('item')) or {}; L = _L()
    if a.get('bicho') or it.get('nome') == 'as mãos': return
    if (w.get('efeitos') or {}).get('nao_quebra'): _resp(S); return
    tinha = it['dur'][0]; _diz(S, 'gasta', f"    O ferro de {S['cv']['nome']} come o fio de quem o encontra"); L._gasta(S, a, w, max(1, round(it['dur'][1] * C.GASTA_MAIS)))
    if tinha > 0 and it['dur'][0] <= 0: a['cv_desarmou'] = True


def _rouba(S, a, e):
    """a melhor peça de mão, acima de Comum, muda de garra; ela foge com ela"""
    L = _L(); P = [(x['cat'], n) for n in ('arma', 'arma2', 'escudo') if (x := e.get(n)) and x.get('cat', 0) >= 1 and (S['itens'].get(x['item']) or {}).get('nome') != 'as mãos']
    if e.get('cv_correia') or not P: _resp(S, f"    {a['nome']} puxa, e " + ('a correia segura' if P else 'não acha o que levar')); return
    _, n = max(P); x = e[n]; it = S['itens'][x['item']]; e['cv_levou'] = dict(id=it.get('id'), nome=x['nome']); S['cv']['levou'] = True
    if n == 'escudo': e['escudo'] = None
    elif n == 'arma2': e['arma2'] = None
    else: e['arma'] = e['punho']
    a['estado'] = 'saiu'; a['fugiu'] = True; L.diz(S, f"    {a['nome']} ARRANCA {x['nome']} de {e['nome']} e some com a peça"); L._para(S, e, f"{e['nome']} perdeu {x['nome']}"); L._fim(S)


def _bate_e_volta(S, f):
    L = _L(); c = S['cv']
    if f['estado'] != 'pe' or f['chao']: return
    if S['lugar'].get('largura'): _resp(S, f"    Aqui não há espaço para {f['nome']} abrir a asa: ela fica"); return
    if _preso(S, f) or L._nao_anda(S, f): _resp(S, f"    {f['nome']} quer se afastar, e não consegue"); return
    dx = -L.frente(f); n = 0
    while n < C.FOGE_CASAS and L._livre(S, f, f['x'] + dx, False) == 'sim': f['x'] += dx; n += 1
    if n: _diz(S, 'volta', f"    {f['nome']} bate e já está a {n} casa{'s' if n > 1 else ''}: não há golpe que a pegue na volta")


def _seca(S, e): S['cv']['seco'] = S['r'] + C.SECO; _resp(S, f"    O fogo seca o que {e['nome']} solta")


@G.em('luta.feiticou', 60)
def _feiticou(S, a, e, dano, k, el):
    c = S.get('cv')
    if not c or e['nome'] != c['nome']: return
    if c['k'] == 'rescaldo':
        c['bravo'] = True
        if _gelado(el) and dano > 0 and c.get('sopros', 0) < C.SOPROS and c.get('agua_r') != S['r'] and e['estado'] == 'pe':      # a água lhe tira um fôlego de fogo, uma vez por rodada
            c['agua_r'] = S['r']; c['sopros'] = c.get('sopros', 0) + 1; _L().diz(S, f"    A água chia em {e['nome']}: é um fôlego de fogo a menos")
            if c['sopros'] >= C.SOPROS: e['sopro'] = None
    if c['k'] == 'bolor' and el == 'fogo': _seca(S, e)
    if c['k'] == 'bolor' and el == 'vento': c['vento'] = S['r'] + 1; _resp(S, '    O vento leva o esporo para longe')


@G.em('luta.lancou', 60)
def _lancou(S, f, k, alvo):
    if S.get('cv') and S['cv']['k'] == 'fiandeira': _som(S, f, C.SOM['feitico'])


@G.em('luta.pisou', 60)
def _pisou(S, f, de):
    _conj_pisou(S, f, de)
    if S.get('cv') and S['cv']['k'] == 'fiandeira' and ((f.get('partes') or {}).get('tronco') or {}).get('material') == 'placa': _som(S, f, C.SOM['passo'])


def _som(S, f, n):
    c = S['cv']
    if f['nome'] == c['nome']: return
    m = c.setdefault('som', {}); m[f['nome']] = max(m.get(f['nome'], 0), n)


@G.em('luta.barra', 60)
def _barra(S, f, nx): return bool(S.get('cv')) and S['cv']['k'] == 'segura-teto' and f['nome'] == S['cv']['nome']


@G.em('luta.caiu', 60)
def _caiu(S, e):
    c = S.get('cv')
    if not c or e['nome'] != c['nome'] or c.get('caiu'): return
    c['caiu'] = True; L = _L()
    if e.get('var_jeito') == 'captura': e['estado'] = 'caido'; e['morte'] = [3, 0]; L.diz(S, f"    {e['nome']} caiu preso: está VIVO")
    if c['k'] == 'segura-teto':
        if c.get('escora', 0) >= C.ESCORAS: _resp(S); L.diz(S, '    As duas escoras gemem, e o teto fica onde está')
        else:
            L.diz(S, f"    Sem {e['nome']} embaixo, O TETO CAI")
            for o in list(L.de_pe(S)):
                if L.dist(o, e) <= C.TETO_CASAS and o is not e: _fere(S, o, o['pvmax'] * C.TETO_PV, 'fica debaixo da pedra')


# ---------- quem decide sozinho ----------
@G.em('luta.decide', 40)
def _decide(S, f, pagou):
    r = _conj_decide(S, f)
    if r: return r
    c = S.get('cv')
    if not c: return None
    L = _L(); k = c['k']
    if f['nome'] == c['nome']:
        if k == 'rescaldo' and not c.get('bravo'): return ('espera',)
        if f['chao']: return None
        if k == 'sineiro' and c.get('conta', C.TRES) < C.TRES and L.alvos(S, f, L.arma_de(S, f)): return ('espera',)
        if k == 'fiandeira':
            o = L.por_nome(S, c['alvo']) if c.get('alvo') else None
            if not o or o['estado'] != 'pe': return ('espera',)
            if not any(x[0] is o for x in L.alvos(S, f, L.arma_de(S, f))) and not L._nao_anda(S, f):
                dx = 1 if o['x'] > f['x'] else -1
                if o['x'] != f['x'] and L._livre(S, f, f['x'] + dx, True): return ('anda', dx, False, o)
        if k == 'fiel' and (al := L.alvos(S, f, L.arma_de(S, f))) and all(_nas_maos(S, x[0]) for x in al): _resp(S, f"  {f['nome']} não levanta a arma contra quem não tem arma"); return ('espera',)
        return None
    e = _v(S)
    if not e or f['lado'] == e['lado'] or f.get('bicho') or not _sabe(S): return None
    d = L.dist(f, e); meus = L.de_pe(S, f['lado'])
    if k == 'come-ferro' and d <= C.CONJ['longe'] + 1 and not e['atordoado'] and _tem(f, 'metal:1') >= 1 and not _preso(S, e): return ('chefe', 'ferro')
    if k == 'segura-teto' and e['pv'] < e['pvmax'] * .7 and c.get('escora', 0) < C.ESCORAS and _tem(f, 'madeira:1') >= 2: return ('chefe', 'escora')
    if k == 'trovao-manco' and {'chuva', 'vento'} & set(S['tempo']) and not c.get('fincada') and f.get('cv_reserva') and not any(o.get('cv_reserva') for o in meus[:meus.index(f)]): return ('chefe', 'finca', None)
    if k == 'mestre-ontem' and c.get('ampulheta', 0) < C.AMPULHETA:
        if abs(f['x'] - c['x']) <= max(1, L.arma_de(S, f)['alcance']) and not L.arma_de(S, f).get('distancia'): return ('chefe', 'ampulheta')
    if k == 'credor' and c.get('sal', -1) < S['r'] + 1 and _tem(f, 'sal') >= 1 and d <= 2: return ('chefe', 'sal')
    if k == 'fiandeira' and f.get('escudo') and f is max((o for o in meus if o.get('escudo')), key=lambda o: (L.dist(o, e), o['nome'])) and len(meus) > 1:
        if d <= 2 and not L._nao_anda(S, f) and L._livre(S, f, f['x'] - L.frente(f), False) and not c.get('alvo') == f['nome']: return ('anda', -L.frente(f), True, None)
        return ('chefe', 'escudo') if (c.get('som') or {}).get(f['nome'], 0) < C.SOM['escudo'] else ('espera',)
    return None


@G.em('luta.alvo', 40)
def _alvo(S, f, limpos):
    v = _conj_alvo(S, f, limpos); c = S.get('cv')
    if v or not c: return v
    if f['nome'] == c['nome']:
        if c['k'] == 'fiandeira': return next((x for x in limpos if x[0]['nome'] == c.get('alvo')), None)
        if c['k'] == 'fiel': return next((x for x in limpos if not _nas_maos(S, x[0])), None)
        return None
    if c['k'] == 'coroa-rasa' and not f.get('bicho') and _sabe(S): return next((x for x in limpos if x[0]['nome'] != c['nome']), None)
    return None


# ---------- as ordens da resposta ----------
RESPOSTA = {      # K: (a ordem, o nome, o que gasta, o que faz)
 'come-ferro': ('atirar ferro', 'atirar ferro à boca dele', {'metal:1': 1}, 'perde 1 ação, fica preso 1 turno, e a casca volta ao que era'),
 'segura-teto': ('escorar', 'escorar o teto', {'madeira:1': 2}, 'duas escoras, e o teto não cai com ele'),
 'trovao-manco': ('fincar arma', 'fincar uma arma de metal no chão', {}, 'o raio cai nela'),
 'mestre-ontem': ('quebrar ampulheta', 'quebrar a ampulheta', {}, 'a noite não recomeça (um golpe de impacto, ou dois de outro)'),
 'credor': ('jogar sal', 'jogar sal nele', {'sal': 1}, 'ele não bebe enquanto o sal arde'),
 'fiandeira': ('bater no escudo', 'bater no escudo', {}, 'é o maior barulho da rodada: ela vem a você'),
}
_FALA = {'atirar ferro': 'ferro', 'escorar': 'escora', 'escorar teto': 'escora', 'escorar o teto': 'escora', 'quebrar ampulheta': 'ampulheta', 'quebrar a ampulheta': 'ampulheta', 'jogar sal': 'sal', 'salgar': 'sal', 'bater no escudo': 'escudo', 'bater escudo': 'escudo'}
_DE = {'ferro': 'come-ferro', 'escora': 'segura-teto', 'finca': 'trovao-manco', 'ampulheta': 'mestre-ontem', 'sal': 'credor', 'escudo': 'fiandeira'}


def _nao_da(S, f, que):
    """o porquê de f não poder dar esta resposta agora, ou None"""
    e = _v(S, _DE[que]); L = _L()
    if not e: return 'não há aqui a quem isso sirva'
    for b, n in RESPOSTA[_DE[que]][2].items():
        if _tem(f, b) < n: import estado; return f"{f['nome']} não tem {n} de {estado.nome_bem(b)} na carga"
    if que == 'ferro' and L.dist(f, e) > 4: return f"{e['nome']} está longe: até 4 casas"
    if que == 'sal' and L.dist(f, e) > 2: return f"{e['nome']} está longe: até 2 casas"
    if que == 'ampulheta' and abs(f['x'] - S['cv']['x']) > max(1, L.arma_de(S, f)['alcance']): return 'a ampulheta está na casa onde ele começou, e a arma não chega lá'
    if que == 'ampulheta' and S['cv'].get('ampulheta', 0) >= C.AMPULHETA: return 'a ampulheta já é caco'
    if que == 'escora' and S['cv'].get('escora', 0) >= C.ESCORAS: return 'as duas escoras já estão de pé'
    if que == 'escudo' and not f.get('escudo'): return f"{f['nome']} não tem escudo"
    if que == 'finca' and S['cv'].get('fincada'): return 'já há uma arma fincada'
    if que == 'finca' and not f.get('cv_reserva') and _nas_maos(S, f): return f"{f['nome']} não tem arma de metal"
    return None


@G.em('luta.ordem', 40)
def _ordem(S, f, txt):
    t = ' '.join(txt.lower().split()); r = _conj_ordem(S, f, txt)
    if r is not None: return r
    if not S.get('cv'): return None
    que = _FALA.get(t); mais = None
    if que is None and t.split()[:1] == ['fincar'] and len(t.split()) > 1 and S['cv']['k'] == 'trovao-manco': que = 'finca'; mais = txt.split(None, 1)[1]
    if que is None or _DE[que] != S['cv']['k']: return None
    pq = _nao_da(S, f, que)
    if pq: sys.exit(pq)
    S['ordens'][f['nome']] = dict(acao='var', ac=['chefe', que, mais], diz=t); return f"{f['nome']} vai {t if que != 'finca' else 'fincar uma arma no chão'}"


@G.em('luta.acao', 40)
def _acao(S, f, ac):
    if not ac or ac[0] != 'chefe': return False
    que = ac[1]; L = _L()
    if que in _CONJ_ACAO: return _CONJ_ACAO[que](S, f, *ac[2:])
    pq = _nao_da(S, f, que); c = S.get('cv')
    if pq: L.diz(S, f"  {f['nome']} não consegue: {pq}"); L._para(S, f, pq, so_controlado=True); return True
    e = _v(S)
    for b, n in RESPOSTA[c['k']][2].items(): _gasta(f, b, n)
    if que == 'ferro': c['casca'] = 0; _F()._poe(S, e, 'preso', 1, 'ferro'); e['atordoado'] = max(e['atordoado'], C.IMA); _resp(S); L.diz(S, f"  {f['nome']} atira o ferro: ele gruda em {e['nome']}, que para e se torce. A casca racha")
    elif que == 'escora': c['escora'] = c.get('escora', 0) + 1; L.diz(S, f"  {f['nome']} põe uma escora de pé ({c['escora']} de {C.ESCORAS})")
    elif que == 'finca':
        R = f.get('cv_reserva') or []; m = ac[2] if len(ac) > 2 and ac[2] and ac[2] != 'arma' else None; it = next((x for x in R if not m or m.lower() in x['nome'].lower()), None)
        if it: c['fincada'] = [f['x'], None, it['nome']]
        else: c['fincada'] = [f['x'], f['arma']['item'], f['arma']['nome']]; f['cv_fincou'] = True; f['arma'] = f.get('arma2') or f['punho']
        L.diz(S, f"  {f['nome']} finca {c['fincada'][2]} no chão e se afasta dela")
    elif que == 'ampulheta':
        w = L.arma_de(S, f); j = L.jogada(w['acerto']); f['fol'] -= w['folego']; df = e['def_fixa'] - 4
        if j['total'] < df and not j['crit']: L.diz(S, f"  {f['nome']} golpeia a ampulheta e erra ({L._n(j['total'])} contra {L._n(df)})"); return True
        c['ampulheta'] = c.get('ampulheta', 0) + (C.AMPULHETA if w['golpe'] == 'impacto' or j['crit'] else 1); L.diz(S, f"  {f['nome']} acerta a ampulheta: " + ('ela se parte, e a areia é só areia' if c['ampulheta'] >= C.AMPULHETA else 'o vidro racha'))
        if c['ampulheta'] >= C.AMPULHETA:
            _resp(S); c['casco'] = C.AREIA_NU      # a noite que o vestia acaba com ela
            for o in L.de_pe(S, e['lado']):
                if o is not e and 'sem vida' in (o.get('tracos') or ()): o['atordoado'] = max(o['atordoado'], C.AREIA_PARA)
            L.diz(S, '  Os mortos da noite dele param no meio do passo: não sabem o que vem agora. E ele, sem a noite por cima, é um velho')
    elif que == 'sal': c['sal'] = S['r'] + C.SALGADO; _resp(S); L.diz(S, f"  {f['nome']} joga sal em {e['nome']}: a pele dele chia")
    elif que == 'escudo': _som(S, f, C.SOM['escudo']); _resp(S); L.diz(S, f"  {f['nome']} bate no escudo, longo e alto")
    return True


@G.em('luta.opcoes', 40)
def _opcoes(S, f):
    out = _conj_opcoes(S, f); e = _v(S)
    if not e or e['lado'] == f['lado']: return out
    k = S['cv']['k']; r = RESPOSTA.get(k)
    if not r or not (_sabe(S) or S['cv'].get('resp')): return out
    que = next(q for q, d in _DE.items() if d == k); pq = _nao_da(S, f, que)
    if not (pq and ('não tem' in pq or 'já' in pq)): import estado; out.append(dict(k=f'chefe/{que}', nome=f'`{r[0]}`' if pq else r[1], ordem=r[0], faz=r[3], preco='1 ação' + ''.join(f", {n} de {estado.nome_bem(b)}" for b, n in r[2].items()), pode=not pq, porque=pq or ''))
    return out


@G.em('luta.lugar', 60)
def _lugar(S):
    c = S.get('cv'); out = []
    if not c: return out
    if c.get('escora'): out.append(f"escoras de pé: {c['escora']}")
    if c.get('fincada'): out.append(f"{c['fincada'][2]} fincada na casa {c['fincada'][0]}")
    if c['k'] == 'mestre-ontem' and _v(S) and c.get('ampulheta', 0) < C.AMPULHETA: out.append(f"na casa {c['x']}, uma ampulheta de pé" + (', rachada' if c.get('ampulheta') else ''))
    return out


@G.em('luta.linha', 60)
def _linha(S, f):
    c = S.get('cv'); out = [f"({x})" for x in _conj_linha(S, f)]
    if c and f['nome'] == c['nome']:
        if c['k'] == 'come-ferro' and c.get('casca'): out.append(f"casca grossa {c['casca']}/{C.CASCA_ATE}")
        if c['k'] == 'sineiro' and c.get('conta'): out.append(f"contou {c['conta']}")
        if c['k'] == 'mae-do-brejo' and c.get('bocas'): out.append(f"{c['bocas']} {'boca' if c['bocas'] == 1 else 'bocas'} a mais")
        if c['k'] == 'credor' and c.get('sal', -1) >= S['r']: out.append('salgado')
        if c['k'] == 'rescaldo' and not c.get('bravo'): out.append('não se mexe')
    return out


@G.em('luta.recusa', 60)
def _recusa(S, f, ac): return _conj_recusa(S, f, ac)


@G.em('luta.quebra', 40)
def _quebra(S, f, rende): return _conj_quebra(S, f)


@G.em('luta.cura', 60)
def _cura(g, S, e, de, tipo, k):
    c = S.get('cv')
    if c and c['k'] == 'credor' and e['nome'] == c['nome'] and c.get('sal', -1) >= S['r'] and g > 0: _resp(S, f"    O sal arde na boca de {e['nome']}: nada nele fecha"); return 0
    return g // 2 if tipo == 'poção' and (e.get('conj') or {}).get('bolor', 0) >= 2 else g


# ---------- O CONJUNTO: o que as peças do mesmo corpo fazem juntas (tabelas_chefes.CONJUNTO). Vale para quem as vestir, dos dois lados ----------
def _calado(S, f): e = f.get('est') or {}; return bool(e.get('mudo') or f.get('calado', -1) >= S['r'] or _F()._esta(S, f, 'calado'))


def _dorme(S, f, k):
    """a resposta ao conjunto (ou o defeito dele) está valendo agora?"""
    if k in ('bolor', 'mae-do-brejo'): return _arde(f)
    if k in ('segura-teto', 'rescaldo'): return _molhado(S, f)
    if k == 'viuva': return bool(S['lugar'].get('largura') or S.get('masmorra'))
    if k == 'sineiro': return _calado(S, f)
    if k == 'credor': return bool(f.get('cv_deve'))
    return False


def par(S, f, k): return (f.get('conj') or {}).get(k, 0) >= 2 and not _dorme(S, f, k)
def trio(S, f, k): return (f.get('conj') or {}).get(k, 0) >= 3 and not _dorme(S, f, k)
def _uma(f, que):
    """uma vez por luta: True na primeira"""
    u = f.setdefault('cv_usou', [])
    if que in u: return False
    u.append(que); return True


def _raio_corta(S, e, q):
    """o raio em quem veste o par, ou está colado nele, cai pela metade; o trio guarda o que tirou"""
    d = next((o for o in _L().de_pe(S, e['lado']) if _L().dist(o, e) <= 1 and par(S, o, 'trovao-manco')), None)
    if not d or _molhado(S, e): return q
    if trio(S, d, 'trovao-manco'): d['cv_raio'] = int(d.get('cv_raio', 0) + q * C.CONJ['raio'])
    return q * C.CONJ['raio']


def _area_corta(S, e, q): return q * C.CONJ['area'] if any(o['x'] == e['x'] and trio(S, o, 'segura-teto') for o in _L().de_pe(S, e['lado'])) else q


def _ruido(S, f):
    if any('fiandeira' in (o.get('conj') or ()) for o in S['L']): S.setdefault('cv_ruido', {})[f['nome']] = S['r']


def _segura(S, f):
    """alguém com o trio do lobo-rei feriu f, e um dos dele está colado em f: não recua nem foge"""
    L = _L()
    for n in f.get('cv_de') or ():
        a = L.por_nome(S, n)
        if a and a['estado'] == 'pe' and trio(S, a, 'coroa-rasa') and any(o is not a and L.dist(o, f) <= 1 for o in L.de_pe(S, a['lado'])): return a
    return None


@G.em('luta.abre', 61)
def _conj_abre(S):
    L = _L()
    for f in S['L']:
        if not f.get('conj'): continue
        if par(S, f, 'mao-leve') and f.get('controla'):
            P = [(it.get('cat', 0), it, o) for o in L.inimigos(S, f) for n in ('arma', 'arma2', 'escudo') if o.get(n) and (it := S['itens'].get(o[n]['item'])) and not o.get('bicho') and it.get('nome') != 'as mãos']
            P += [(it.get('cat', 0), it, o) for o in L.inimigos(S, f) for pc in (o.get('partes') or {}).values() if (it := S['itens'].get(pc['item'])) and it.get('tipo') == 'armadura']
            if P: c, it, o = max(P, key=lambda x: x[0]); L.diz(S, f"  {f['nome']} já sabe o que vale mais ali: {it['nome']}, de {o['nome']}" + (' (' + ', '.join(str(x.get('nome') or x['chave']) for x in it.get('efeitos') or [] if isinstance(x, dict) and x.get('chave')) + ')' if it.get('efeitos') else ''))
        if par(S, f, 'sineiro') and S.get('surpresa') == L.outro(f['lado']): S['surpresa'] = None; L.diz(S, f"  Um zunido sai das peças de {f['nome']}: ninguém é apanhado de surpresa")


def _conj_rodada(S): pass


def _conj_turno(S, f):
    L = _L()
    for x in S['L']:
        if x.get('conj') and x is not f and x.get('cv_marca') and not _marcado(S, x): x['cv_marca'] = None
    if not f.get('conj'): return
    f['cv_reac'] = f['reac']
    if (f.get('conj') or {}).get('mae-do-brejo', 0) >= 2 and f.get('cv_fogo_ate', -1) < S['r'] and (F := [x for x in f['filetes'] if x[2] == 'fogo']):
        for x in F: x[1] += 1
        f['cv_fogo_ate'] = S['r'] + max(x[1] for x in F)
    robo = not f.get('controla')
    if par(S, f, 'coroa-rasa'):
        o = L.por_nome(S, f['cv_junto']) if f.get('cv_junto') else None
        if robo and (not o or o['nome'] not in S['fila']): o = max((x for x in L.de_pe(S, f['lado']) if x is not f and x['nome'] in S['fila']), key=lambda x: x['nivel'], default=None)
        if o and o['estado'] == 'pe' and o['nome'] in S['fila'] and S['fila'][0] != o['nome']: S['fila'].remove(o['nome']); S['fila'].insert(0, o['nome'])
    if robo and par(S, f, 'credor') and S['r'] >= 2 and 'empresta' not in f.get('cv_usou', ()) and L.alvos(S, f, L.arma_de(S, f)): f['cv_pede'] = True
    if f.pop('cv_pede', None) and par(S, f, 'credor') and _uma(f, 'empresta'): f['_uni_mais'] = f.get('_uni_mais', 0) + 1; f['var_deve'] = f.get('var_deve', 0) + 1; L.diz(S, f"  {f['nome']} toma emprestado: uma ação a mais agora, uma a menos no turno que vem")
    if robo and trio(S, f, 'fiel') and not _marcado(S, f) and L.inimigos(S, f): f['cv_marca'] = max(L.inimigos(S, f), key=lambda e: (e['nivel'], e['nome']))['nome']; L.diz(S, f"  {f['nome']} aponta {f['cv_marca']}: é com ele")


def _marcado(S, f):
    o = _L().por_nome(S, f['cv_marca']) if f.get('cv_marca') else None; return o if o and o['estado'] == 'pe' else None


def _conj_fecha(S):
    L = _L()
    for f in S['L']:
        if f.get('cv_adia') and f['cv_adia'][0] <= S['r'] and f['estado'] == 'pe': _, parte, w, q = f.pop('cv_adia'); L.diz(S, f"  A ferida que {f['nome']} não sentiu cobra agora"); L._ferida(S, f, parte, True, w, q)
        if f.get('cv_vem') and f['cv_vem'][1] <= f['turnos_n']: f.pop('cv_vem')


def _conj_fixo(S, f, qual, w, alvo):
    L = _L(); v = 0
    if qual == 'defesa' and f.get('var_deve') and 'empresta' in f.get('cv_usou', ()): v -= C.CONJ['deve']      # quem deve a ação está aberto até pagá-la
    if qual == 'coragem':
        if (f.get('conj') or {}).get('coroa-rasa', 0) >= 2 and len(L.de_pe(S, f['lado'])) < 2: v += C.CONJ['coragem']
        if any(o is not f and par(S, o, 'fiandeira') and L.dist(o, f) > C.CONJ['longe'] for o in L.de_pe(S, f['lado'])): v += C.CONJ['coragem']
    if qual == 'acerto' and isinstance(alvo, dict) and 'conj' in alvo and trio(S, alvo, 'fiel') and (m := _marcado(S, alvo)) and m is not f: v += C.CONJ['marca']
    if not f.get('conj') or qual != 'acerto' or not isinstance(alvo, dict): return v
    if trio(S, f, 'fiel') and (m := _marcado(S, f)) and m is not alvo: v += C.CONJ['marca']
    if par(S, f, 'fiandeira') and S.get('cv_ruido', {}).get(alvo.get('nome'), -9) >= S['r'] - 1 and not L.tem(f, 'vê no escuro'):
        q = 'tiro' if (w or {}).get('distancia') else 'acerto'; v -= sum(T.TEMPO[k].get(q, 0) for k in ('escuro', 'neblina') if k in S['tempo'])
    return v


@G.em('luta.dado', 60)
def _conj_dado(j, S, a, e, w, df, bon):
    if (a.get('conj') or {}).get('mao-leve', 0) >= 3: a['cv_nf'] = [e['nome'], len(e['feridas'])]
    if a.get('conj'): a['cv_reac'] = a['reac']      # o golpe livre dele também gasta reação: não é a da guarda
    if not e.get('conj'): return None
    e['cv_antes'] = [len(e['feridas']), e['atordoado'], bool(e['sem_arma']), e['fol'], bool(e['chao']), bool(e['preso'])]
    if e.get('guarda') and par(S, e, 'segura-teto') and e.get('cv_guarda_r') != S['r'] and e['reac'] < e.get('cv_reac', e['reacoes']): e['cv_guarda_r'] = S['r']; e['reac'] += 1      # pôs-se na frente de quem guarda: a reação volta
    e['cv_reac'] = e['reac']
    return None


def _conj_golpeou(S, a, e, w, dano, parte):
    L = _L(); _ruido(S, a); gv = S.get('gv') or {}
    if e.get('conj') and e.get('cv_antes'):
        n, at, sa, fol, ch, pr = e.pop('cv_antes')
        nova = e['feridas'][n:] if len(e['feridas']) > n else []
        if nova and nova[-1][1] and e['estado'] == 'pe' and trio(S, e, 'mae-do-brejo') and _uma(e, 'grave'):
            q = nova[-1][0]; e['feridas'] = e['feridas'][:-1]; e['atordoado'], e['sem_arma'], e['fol'], e['chao'], e['preso'] = at, sa, fol, ch, pr; e['cv_adia'] = [S['r'] + C.CONJ['grave'], q, {x: w.get(x) for x in ('golpe', 'efeitos', 'queima', 'corpo')}, dano]; L.diz(S, f"    {e['nome']} não sente a ferida. Ainda não")
        elif e['sem_arma'] and not sa and par(S, e, 'fiel'): e['sem_arma'] = False; L.diz(S, f"    A arma não sai da mão de {e['nome']}")
    if not a.get('conj'): return
    if dano > 0 and e['estado'] == 'pe' and trio(S, a, 'coroa-rasa') and a['nome'] not in e.setdefault('cv_de', []): e['cv_de'].append(a['nome'])
    pc = (e.get('partes') or {}).get(parte)
    if trio(S, a, 'come-ferro') and pc and not e.get('bicho') and pc.get('material') in ('malha', 'placa') and (S['itens'].get(pc['item']) or {}).get('dur', [1])[0] <= 0 and _uma(a, 'moela'): b = f"metal:{min(3, pc.get('cat', 0))}"; g = a.setdefault('cv_ganhou', {}); g[b] = g.get(b, 0) + 1; L.diz(S, f"    {a['nome']} apanha do chão o que quebrou")
    nf = a.pop('cv_nf', None); abriu = gv.get('crit') or nf and nf[0] == e['nome'] and len(e['feridas']) > nf[1]
    if abriu and pc and not e.get('bicho') and e['estado'] == 'pe' and not e.get('cv_correia') and trio(S, a, 'mao-leve') and (S['itens'].get(pc['item']) or {}).get('tipo') == 'armadura': e.setdefault('cv_soltou', {})[parte] = e['partes'].pop(parte); L.diz(S, f"    {a['nome']} arranca {pc['nome']} de {e['nome']}: cai no chão ({L._parte(e, parte)} fica nu{'a' if parte == 'cabeça' else ''})")
    if dano > 0 and par(S, a, 'sineiro'):
        a['cv_certos'] = a.get('cv_certos', 0) + 1
        if a['cv_certos'] % C.CONJ['atordoa'] == 0 and e['estado'] == 'pe':
            e['atordoado'] = max(e['atordoado'], 1); L.diz(S, f"    O terceiro golpe de {a['nome']} soa como sino: {e['nome']} fica atordoado")
            if trio(S, a, 'sineiro'):
                for o in list(L.inimigos(S, a)):
                    if L.dist(o, a) <= C.CONJ['ouve'] and not L.tem(o, 'sem vida'): L._moral(S, o, 'sino', cd=C.CONJ_CD)
    if dano > 0 and a.get('cv_raio') and trio(S, a, 'trovao-manco'):
        q = a.pop('cv_raio'); o = min((x for x in L.inimigos(S, a) if x is not e), key=lambda x: L.dist(x, e), default=e if e['estado'] == 'pe' else None)
        if o: _fere(S, o, q, 'recebe de volta o raio', quem=a['nome'])
    if dano > 0 and a.get('cv_andou', 0) >= 2 and not w.get('distancia') and trio(S, a, 'viuva') and e['estado'] == 'pe': a['cv_andou'] = 0; import unica_luta; unica_luta._empurra(S, a, e, L.frente(a), 1)
    if dano > 0 and e['estado'] == 'pe' and e['pv'] * 2 < e['pvmax'] and trio(S, a, 'credor') and not L.tem(e, 'sem vida') and not _brotou(a) and _uma(a, 'cobra'):
        t = sum(L.d20x()) + sum(L.d20x()) + e['vontade_b'] + e.get('coragem', 0)
        if t < C.CONJ_CD and not e.get('bicho') and not e.get('lider') and not e.get('controla') and e.get('moral') != 'firme': e['estado'] = 'rendido'; L.diz(S, f"    {a['nome']} cobra. {e['nome']} larga a arma e SE RENDE ({t} contra {C.CONJ_CD})"); L._fim(S)
        else: s = e['sangra'] or [0, 0]; e['sangra'] = [max(s[0], max(1, int(e['pvmax'] * .04))), max(s[1], 3)]; L.diz(S, f"    {a['nome']} cobra. {e['nome']} não paga, e sangra")


def _brotou(a): return any(n['esp'] == 'hidra' and (n['iid'] or n['k']) in (a.get('nuc_usou') or ()) for n in a.get('nuc') or ())      # carne que brota não cobra: os dois juntos passavam de 1,6 vez o melhor dos dois (provas_chefes.py soma)


def _conj_errou(S, a, e, w):
    _ruido(S, a); e.pop('cv_antes', None)
    if e.get('conj') and trio(S, e, 'fiandeira') and not w.get('distancia') and a['estado'] == 'pe' and a['nome'] not in e.setdefault('cv_teia', []) and e.get('cv_teia_r') != S['r'] and not _arde(a):
        e['cv_teia'].append(a['nome']); e['cv_teia_r'] = S['r']      # um fio por rodada
        if _F()._poe(S, a, 'preso', C.CONJ['teia'], f"{e['nome']}:teia"): _L().diz(S, f"    O fio de {e['nome']} fecha em {a['nome']}: fica preso um turno")


def _conj_pisou(S, f, de):
    if f.get('conj') and S.get('anda', f['nome']) == f['nome']: f['cv_andou'] = f.get('cv_andou', 0) + abs(f['x'] - de)
    if ((f.get('partes') or {}).get('tronco') or {}).get('material') == 'placa': _ruido(S, f)


def _conj_decide(S, f):
    L = _L(); v = f.get('cv_vem')
    if v:
        o = L.por_nome(S, v[0])
        if o and o['estado'] == 'pe' and L.dist(o, f) >= 1 and o['x'] != f['x'] and not L._nao_anda(S, f) and L._livre(S, f, f['x'] + (1 if o['x'] > f['x'] else -1), True): return ('anda', 1 if o['x'] > f['x'] else -1, False, o)
    if not f.get('conj') or f.get('controla'): return None
    if par(S, f, 'come-ferro') and any(b.startswith('metal:') and n > 0 for b, n in {**(f.get('cv_carga') or {}), **(f.get('fera_carga') or {})}.items()) and (it := _gasta_mais(S, f)) and it['dur'][0] <= it['dur'][1] * .4 and f.get('cv_mastigou') != f['turnos_n']: return ('chefe', 'mastigar')
    if par(S, f, 'viuva') and 'grito' not in f.get('cv_usou', ()) and (o := next((o for o in L.inimigos(S, f) if L.dist(o, f) >= 4 and (L.arma_de(S, o).get('distancia') or o.get('feiticos')) and not _surdo(S, o)), None)): return ('chefe', 'grito', o['nome'])
    if f.get('cv_soltou') and not L.alvos(S, f, L.arma_de(S, f)): return ('chefe', 'vestir')
    return None


def _surdo(S, o): return _L().tem(o, 'sem vida') or _calado(S, o) or _preso(S, o)


def _gasta_mais(S, f):
    """a peça de f mais gasta, entre as que ele usa"""
    ids = [f[n]['item'] for n in ('arma', 'arma2', 'escudo') if f.get(n)] + [p['item'] for p in (f.get('partes') or {}).values()]
    P = [S['itens'][i] for i in ids if i in S['itens'] and S['itens'][i].get('nome') != 'as mãos' and S['itens'][i].get('dur')]
    return min(P, key=lambda it: it['dur'][0] / it['dur'][1], default=None)


def _conj_alvo(S, f, limpos):
    if f.get('conj') and (m := _marcado(S, f)): return next((x for x in limpos if x[0] is m), None)
    if (f.get('classe') or {}).get('chave') == 'ladino' or (f.get('fera') or {}).get('pb') == 'leva': return next((x for x in limpos if (x[0].get('conj') or {}).get('mao-leve', 0) >= 2), None)
    return None


def _conj_recusa(S, f, ac):
    if not ac: return None
    sai = ac[0] == 'fugir' or ac[0] == 'anda' and len(ac) > 2 and ac[2]
    if not sai: return None
    if (f.get('conj') or {}).get('segura-teto', 0) >= 2 and ac[0] == 'anda': return f"{f['nome']} não recua: o que ele veste não deixa"
    if ac[0] == 'fugir' and (f.get('conj') or {}).get('fiel', 0) >= 3 and _marcado(S, f): return f"{f['nome']} não foge com {f['cv_marca']} de pé"
    a = _segura(S, f)
    return f"{f['nome']} não larga: {a['nome']} e os dele fecham o caminho" if a else None


def _conj_quebra(S, f): return 'fica' if _segura(S, f) else None


def _conj_ordem(S, f, t):
    L = _L(); p = t.lower().split(); cj = f.get('conj') or {}
    if not p: return None
    def quem(txt, lado):
        txt = txt.strip(); txt = txt[3:] if txt.lower().startswith('em ') else txt
        return L._quem_e(L.inimigos(S, f) if lado else [o for o in L.de_pe(S, f['lado']) if o is not f], txt) or sys.exit(f'não há "{txt}" de pé ' + ('do outro lado' if lado else 'do seu lado'))
    if p[:2] == ['chamar', 'mastigar'] and 'come-ferro' in cj:
        if not par(S, f, 'come-ferro'): sys.exit('uma peça só não mastiga: pede duas')
        S['ordens'][f['nome']] = dict(acao='var', ac=['chefe', 'mastigar'], diz='chamar mastigar'); return f"{f['nome']} vai mastigar"
    if p[:2] == ['chamar', 'emprestado'] and 'credor' in cj:
        if not par(S, f, 'credor'): sys.exit('não há de quem tomar emprestado agora (duas peças, e nenhuma dívida vencida)')
        if 'empresta' in f.get('cv_usou', ()): sys.exit('já se tomou emprestado nesta luta')
        f['cv_pede'] = True; return f"{f['nome']} toma uma ação emprestada no próximo turno: a ordem dele é outra, à parte"
    if p[:2] == ['chamar', 'grito'] and 'viuva' in cj:
        if not par(S, f, 'viuva'): sys.exit('o grito não sai: pede duas peças, e lugar aberto')
        if 'grito' in f.get('cv_usou', ()): sys.exit('o grito já se foi: uma vez por luta')
        o = quem(' '.join(t.split()[2:]), 1); S['ordens'][f['nome']] = dict(acao='var', ac=['chefe', 'grito', o['nome']], diz=f"chamar grito em {o['nome']}"); return f"{f['nome']} vai gritar para {o['nome']}"
    if p[0] == 'junto' and 'coroa-rasa' in cj:
        if not par(S, f, 'coroa-rasa'): sys.exit('uma peça só não junta ninguém: pede duas')
        o = quem(' '.join(t.split()[1:]), 0); f['cv_junto'] = o['nome']; return f"{o['nome']} vai agir logo depois de {f['nome']}, enquanto não disser outro nome"
    if p[0] == 'marcar' and 'fiel' in cj:
        if not trio(S, f, 'fiel'): sys.exit('marcar pede as três peças')
        if _marcado(S, f): sys.exit(f"{f['cv_marca']} ainda está de pé: é com ele até o fim")
        o = quem(' '.join(t.split()[1:]), 1); f['cv_marca'] = o['nome']; return f"{f['nome']} aponta {o['nome']}: até ele cair, é com ele"
    if p[0] == 'vestir' and f.get('cv_soltou'): S['ordens'][f['nome']] = dict(acao='var', ac=['chefe', 'vestir'], diz='vestir'); return f"{f['nome']} vai apanhar a peça e vestir de novo (2 ações)"
    return None


def _faz_mastigar(S, f, *_):
    L = _L(); bem = next((b for b in sorted({**(f.get('cv_carga') or {}), **(f.get('fera_carga') or {})}) if b.startswith('metal:') and _tem(f, b) >= 1), None); it = _gasta_mais(S, f)
    if not bem or not it or it['dur'][0] >= it['dur'][1]: L.diz(S, f"  {f['nome']} não tem " + ('metal na carga' if not bem else 'o que remendar')); return True
    _gasta(f, bem); q = min(C.CONJ['mastiga'], it['dur'][1] - it['dur'][0]); it['dur'][0] += q; L.diz(S, f"  {f['nome']} encosta o metal na peça, e a peça mastiga: {it['nome']} +{q} de durabilidade ({it['dur'][0]}/{it['dur'][1]})")
    if f.get('cv_mastigou') != f['turnos_n']: f['cv_mastigou'] = f['turnos_n']; f['_uni_mais'] = f.get('_uni_mais', 0) + 1      # a peça come sozinha: a primeira do turno não custa ação
    return True


def _faz_grito(S, f, alvo, *_):
    L = _L(); o = L.por_nome(S, alvo); _uma(f, 'grito')
    if not o or o['estado'] != 'pe': L.diz(S, f"  {f['nome']} grita, e não há mais quem responda"); return True
    if _calado(S, f): L.diz(S, f"  {f['nome']} abre a boca, e não sai som"); return True
    if _surdo(S, o): L.diz(S, f"  {f['nome']} grita. {o['nome']} não ouve, ou não pode vir"); return True
    o['cv_vem'] = [f['nome'], o['turnos_n'] + 1]; L.diz(S, f"  {f['nome']} GRITA, e o grito é de outra garganta: {o['nome']} vira a cabeça e vem"); return True


def _faz_vestir(S, f, *_):
    for parte, pc in (f.pop('cv_soltou', None) or {}).items(): f['partes'].setdefault(parte, pc)
    f['var_mais'] = 1; _L().diz(S, f"  {f['nome']} apanha a peça e a prende de novo"); return True


_CONJ_ACAO = dict(mastigar=_faz_mastigar, grito=_faz_grito, vestir=_faz_vestir)


def _conj_opcoes(S, f):
    out = []; cj = f.get('conj') or {}
    def op(k, nome, ordem, faz, preco, pode=True, porque=''): out.append(dict(k='conj/' + k, nome=nome if pode else f'`{ordem}`', ordem=ordem, faz=faz, preco=preco, pode=pode, porque=porque))
    if par(S, f, 'come-ferro') and (it := _gasta_mais(S, f)) and it['dur'][0] < it['dur'][1]:
        tem = any(b.startswith('metal:') and n > 0 for b, n in {**(f.get('cv_carga') or {}), **(f.get('fera_carga') or {})}.items()); op('mastigar', 'mastigar', 'chamar mastigar', f"{it['nome']} recupera {C.CONJ['mastiga']} de durabilidade", '1 de metal; a primeira do turno, sem ação', tem, '' if tem else 'sem metal na carga')
    if par(S, f, 'credor') and 'empresta' not in f.get('cv_usou', ()): op('emprestado', 'tomar emprestado', 'chamar emprestado', f"uma ação a mais agora, uma a menos no turno que vem; até lá, {C.CONJ['deve']} a menos de defesa", 'sem ação; uma vez por luta')
    e = max(_L().inimigos(S, f), key=lambda o: _L().dist(o, f), default=None)
    if par(S, f, 'viuva') and e and 'grito' not in f.get('cv_usou', ()): op('grito', 'o grito', f"chamar grito em {e['nome']}", 'ele vem até você no turno dele', '1 ação; uma vez por luta', not _surdo(S, e), 'esse não ouve, ou não pode vir' if _surdo(S, e) else '')
    o = next((x for x in _L().de_pe(S, f['lado']) if x is not f), None)
    if par(S, f, 'coroa-rasa') and o and not f.get('cv_junto'): op('junto', 'chamar para junto', f"junto {o['nome']}", 'ele age logo depois de você', 'sem ação')
    if trio(S, f, 'fiel') and e and not _marcado(S, f): op('marcar', 'marcar um alvo', f"marcar {e['nome']}", 'os outros têm −4 contra você, e você −4 contra eles, até ele cair', 'sem ação')
    if f.get('cv_soltou'): op('vestir', 'vestir a peça caída', 'vestir', 'a peça volta ao lugar', '2 ações')
    return out


def _conj_linha(S, f):
    out = []
    if f.get('cv_marca') and _marcado(S, f): out.append(f"é com {f['cv_marca']}")
    if f.get('cv_soltou'): out.append('peça no chão: ' + ', '.join(f['cv_soltou']))
    if f.get('cv_vem'): out.append(f"vai a {f['cv_vem'][0]}")
    if f.get('cv_adia'): out.append('uma ferida por cobrar')
    return out


# =====================================================================================================================================================================
# O MUNDO: o que fica do corpo, os quatro fins, o calendário, o que a morte dele faz à região
# =====================================================================================================================================================================
def _st(): import estado; return estado
def _o(E): return E['mundo'].get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _agora(E): import tabelas_mundo as M; return E['relogio']['dia'] * M.BLOCOS_DIA + E['relogio']['bloco']      # os blocos do mundo, corridos
def reg(E, k): return _o(E).get('chefe/' + k) or {}
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _reg_ef(E, k, **campos): return [_poe(f'chefe/{k}.{c}', v) for c, v in campos.items()]
def _m(p, k): v = (p.get('marca') or {}).get('chefes_' + k); return dict(v) if isinstance(v, dict) else {}
def _marca(pid, k, v): return ['pessoa', pid, 'marca.chefes_' + k, 'poe', v]
def _sabe_pag(p, k, pg=''): import caderno; return caderno.sabe(p, f'chefe/{k}' + ('@' + pg if pg else ''))
def _pag(E, pid, k, pg='', txt=None):
    import caderno
    d = ficha(k); n = d['nome'][:1].upper() + d['nome'][1:]
    t = txt or {'': FE['BOATO'].get(k, ''), 'habito': d['habito'], 'medo': d['medo'] + '. Na luta: ' + d['resposta'], 'motivo': d['motivo'], 'partes': _partes_diz(k), 'par': C.CONJUNTO[k][0] + '. Em troca: ' + C.CONJUNTO[k][2], 'trio': C.CONJUNTO[k][1]}[pg]
    return caderno.aprende(E, pid, f'chefe/{k}' + ('@' + pg if pg else ''), f'{n}: {t}')
def _partes_diz(k): return ', '.join(n for _, _, n, _ in C.DEIXA[k][0]) + '; inteiro, se morrer por ' + ' ou '.join(C.DEIXA[k][1])
def _e(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1] if xs else ''
def _cap(t): return t[:1].upper() + t[1:]
def _bem(b): return _st().nome_bem(b)
def _aplica(E, ef, texto, onde=None, quem=(), tipo='variedade'): return _st().aplica(E, _F().tipo_do_ato(E, tipo, quem, texto), ef, onde=onde, quem=list(quem), texto=texto) if ef else None
def _vila(E, lid): l = E['lugares'].get(lid) or {}; return lid if l.get('pop') else next((v for v in list(l.get('vizinhos') or []) + list(l.get('ponta') or []) if (E['lugares'].get(v) or {}).get('pop')), None)
def _vilas(E, lid):
    """os povoados, do mais perto para o mais longe, a passo de vizinho e de estrada (os que não se ligam, no fim, por ordem)"""
    L = E['lugares']; vai = [lid]; visto = {lid}; out = []
    while vai:
        a = vai.pop(0); l = L.get(a) or {}
        if l.get('pop'): out.append(a)
        for b in list(l.get('vizinhos') or []) + list(l.get('ponta') or []) + [l.get('masmorra')]:
            if b in L and b not in visto: visto.add(b); vai.append(b)
    return out + sorted(x for x, l in L.items() if l.get('pop') and x not in visto)


def _sem_laco(E, i):
    """gente viva, de casa, sem laço de sangue nem de casa com o personagem: quem a história pode levar"""
    p = E['gente'][i]; eu = _st().eu(E); perto = set((E['gente'].get(eu) or {}).get('lacos') or {}) | {a for a, b in E['gente'].items() if eu in (b.get('lacos') or {})}
    return p.get('estado') == 'vivo' and not p.get('jogador') and not p.get('rival') and p.get('papel') and p['papel'] != 'criança' and i not in perto and not _st().fora(E, i)


def _quem_morre(E, k, papeis):
    """a pessoa que a morte dele leva: do papel que a conta pede (ou do de reserva), no povoado mais perto que a tenha; por sorte fixa. None se não há ninguém"""
    ter = set((reg(E, k).get('gente') or {}).values())
    for papel in papeis:
        for lid in _vilas(E, reg(E, k).get('lugar'))[:C.MORRE_VILAS]:
            L = sorted(i for i, p in E['gente'].items() if p.get('lugar') == lid and p.get('papel') == papel and i not in ter and _sem_laco(E, i))
            if L: return _st().sorte_fixa(E, f'feras|morre|{k}').choice(L)
    return None


def _escolhe_quem(E, k):
    """a pessoa que ele é, quando ele é alguém (tabelas_segredo.FERAS['QUEM_DE']): escolhida quando ele acorda, por sorte fixa, e gravada em chefe/K.quem"""
    ls = [l for l in FE['QUEM_DE'].get(k) or () if l in E['lugares']] or _vilas(E, reg(E, k).get('lugar'))[:C.MORRE_VILAS]; ter = set((reg(E, k).get('gente') or {}).values()) | {reg(E, k).get('quem')}
    L = sorted(i for i, p in E['gente'].items() if p.get('lugar') in ls and i not in ter and _sem_laco(E, i)); return _st().sorte_fixa(E, f"feras|quem|{k}|{reg(E, k).get('quem') or ''}").choice(L) if L else None


def _cur(E, ja, lid, campo):
    """o número de um campo do lugar, já com o que vai no mesmo evento"""
    raiz, _, sub = campo.partition('.'); v = (E['lugares'][lid].get(raiz) or {}).get(sub, 0) if sub else E['lugares'][lid].get(raiz) or 0
    for x in ja:
        if x[:3] == ['lugar', lid, campo]: v = v + x[4] if x[3] == 'soma' else x[4]
    return v or 0


def quem(E, esp, lid):
    """a chave do chefe acordado que É este corpo que já andava no mundo, ou None: a espécie e o lugar dele"""
    l = (E['lugares'].get(lid) or {}).get('masmorra') or lid
    return next((k for k in FE['CHEFE_SOLTO'] if ficha(k)['corpo'] == esp and (r := reg(E, k)).get('lugar') == l and r.get('estado') in ('vivo', 'enganado') and r.get('acorda') and not (r.get('volta') or 0) > _dia(E)), None)


def conj_de(E, pid):
    """{K: quantas peças de K a pessoa tem consigo: as em uso e a ferramenta inteira, na carga ou na bancada de onde ela está}"""
    P = _st().pecas(E, pid); n = {}
    fer = [x for x in E['itens']['itens'].values() if x.get('conjunto') and x.get('tipo') == 'ferramenta' and x.get('dono') == pid and x['dur'][0] > 0 and x.get('onde') in (None, E['gente'][pid].get('lugar'))]
    for x in [P[c] for c in ('arma', 'arma2', 'escudo', 'foco', 'pescoco')] + list(P['veste']) + fer:
        if x and x.get('conjunto') in NOMES: n[x['conjunto']] = n.get(x['conjunto'], 0) + 1
    return n


# ---------- do mundo para a luta ----------
@G.em('ficha.gente', 45)
def _ficha_gente(E, p, F):
    pid = next((k for k, q in E['gente'].items() if q is p), None); n = conj_de(E, pid) if pid else {}
    if not n: return
    if _m(p, 'frio').get('dia', -9) >= _dia(E): n.pop('rescaldo', None)      # no inverno, sem a lenha do dia, ele dorme
    F['conj'] = n
    if 'credor' in n and (p.get('divida') or (p.get('marca') or {}).get('divida')): F['cv_deve'] = True


def _metalica(it): return it.get('tipo') == 'arma' and (T.FAMILIAS.get(it.get('familia')) or {}).get('material', 'metal') == 'metal' and it.get('familia') not in ('arco', 'cajado')


@G.em('luta.cenario', 41)
def _cenario(E, S, C_):
    if C_.get('chefe') in NOMES: S['cv_luta'] = C_['chefe']
    if C_.get('carcaca') in NOMES: S['cv_carcaca'] = C_['carcaca']
    lid = C_.get('chefe_onde') or S.get('fera_ermo') or C_.get('masmorra') or C_.get('ermo'); S['cv_onde'] = lid      # chefe_onde: o lugar que o `enfrentar` diz, seja de que tipo for (nem todos moram em ermo ou masmorra)
    if not any(f.get('chefe_k') for f in S['L']):      # o corpo que já andava no mundo, e que tem nome
        for f in S['L']:
            k = quem(E, f.get('bicho'), lid) if f['lado'] == 'B' and f.get('bicho') else None
            if k: f['chefe_k'] = k; break
    k = next((f['chefe_k'] for f in S['L'] if f.get('chefe_k')), None)
    if any(x.get('tipo') == 'mare' and lid in (x['lid'],) + tuple(E['lugares'].get(x['lid'], {}).get('vizinhos') or ()) for x in _o(E).get('feras/efeitos') or ()): S['cv_mare'] = True
    _arma(S)      # o corpo dele já aparece inteiro na primeira tela
    for f in S['L']:
        p = E['gente'].get(f.get('id'))
        if not p: continue
        f['cv_sabe'] = [x for x in NOMES if _sabe_pag(p, x, 'medo')] if k else []
        if k:
            falta = {b for x in RESPOSTA.values() for b in x[2]} - set(f.get('fera_carga') or {}); f['cv_carga'] = {b: q for b, q in (p.get('carga') or {}).items() if b in falta and q >= 1}
            f['cv_reserva'] = [dict(nome=it['nome'], id=i) for i, it in E['itens']['itens'].items() if it.get('dono') == f['id'] and not it.get('uso') and _metalica(it)][:3]
            if f['id'] in (C_.get('correia') or ()): f['cv_correia'] = True


@G.em('luta.vai_lancar', 60)
def _mare(S, f, k, alvo):
    """onde a teia dela não tapa mais a fenda, um feitiço em seis se perde"""
    if S.get('cv_mare') and _D().d(6) == 1: return 'um zumbido vem do chão, e o feitiço se desfaz'
    return None


@G.em('luta.volta', 41)
def _volta(E, S, f, pid, ja):
    p = E['gente'][pid]; ef = []; c = S.get('cv') or {}
    if f['estado'] == 'morto': return []
    for b, n in (f.get('cv_gastou') or {}).items():
        n = min(n, (p.get('carga') or {}).get(b, 0) + sum(e[4] for e in ja if e[:4] == ['pessoa', pid, f'carga.{b}', 'soma']))
        if n > 0: ef.append(['pessoa', pid, f'carga.{b}', 'soma', -n])
    for b, n in (f.get('cv_ganhou') or {}).items(): ef.append(['pessoa', pid, f'carga.{b}', 'soma', n])
    if c.get('k') and f['lado'] == 'A':
        ef += _pag(E, pid, c['k'])
        if c.get('resp'): ef += _pag(E, pid, c['k'], 'medo')
        if any(o.get('chefe_k') and o['estado'] == 'morto' for o in S['L']): ef += _pag(E, pid, c['k'], 'partes')
    for o in S['L']:      # o que o jeito de matar fez, visto uma vez, fica escrito
        if o['lado'] == f['lado'] or o['estado'] not in ('morto', 'caido') or not (o.get('bicho') or o.get('chefe_k')) or max(o.get('cat_corpo') or 0, 2 * bool(o.get('chefe_k'))) < 1: continue
        j = o.get('var_jeito'); import caderno
        if j in C.JEITO and not any(x[2] == f'marca.caderno.comb/jeito-{j}' for x in ef if x[0] == 'pessoa'): ef += caderno.aprende(E, pid, f'comb/jeito-{j}', f"Matar por {j}: {C.JEITO[j]['diz']}")
    for k, n in (f.get('conj') or {}).items(): ef += (_pag(E, pid, k, 'par') if n >= 2 else []) + (_pag(E, pid, k, 'trio') if n >= 3 else [])
    if (f.get('conj') or {}).get('mae-do-brejo', 0) >= 2 and not _arde(f):      # a ferida leve mais nova fecha
        L = [bool(x.get('grave')) for x in p.get('feridas') or []] + [bool(x[4]) for x in ja if x[:3] == ['ferida', pid, 'abre']]; i = next((i for i in range(len(L) - 1, -1, -1) if not L[i]), None)
        if i is not None: ef.append(['ferida', pid, 'sara', i])
    lv = f.get('cv_levou'); lid = S.get('cv_onde')
    if lv and lv.get('id') in E['itens']['itens'] and lid in E['lugares'] and not any(o.get('chefe_k') and o['estado'] in ('morto', 'caido', 'rendido') for o in S['L']):
        i = lv['id']
        if E['itens']['itens'][i].get('dono') == pid: ef += [['item', i, 'uso', 'poe', None]] * bool(E['itens']['itens'][i].get('uso')) + [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', lid], _poe(f"chefe/{c['k']}.ninho", list(reg(E, c['k']).get('ninho') or []) + [[i, pid]])]
    return ef


@G.em('luta.depois', 41)
def _depois(E, S):
    """as contas da luta que o `enfrentar` abriu (nas outras, quem abriu a luta acerta): a contagem, o despojo, o corpo; e o que caiu preso"""
    k = S.get('cv_luta'); K = S.get('cv_carcaca'); campo = S.get('fim') == 'A'; lid = S.get('cv_onde'); eu = [f['id'] for f in S['L'] if f.get('lado') == 'A' and f.get('id') and f.get('estado') in ('pe', 'caido') and E['gente'].get(f['id'], {}).get('estado') == 'vivo']
    if K:
        c = _o(E).get('feras/carcaca') or {}
        if K in c and campo: _bichos_mortos(E, S, eu, lid, [_poe('feras/carcaca', dict(c, **{K: {a: b for a, b in c[K].items() if a != 'vem'}}))]); return ['O corpo é seu outra vez.']
        if K in c: _aplica(E, [_poe('feras/carcaca', {a: b for a, b in c.items() if a != K})], 'os bichos ficaram com o corpo', onde=lid); return ['O corpo ficou com os bichos.']
        return []
    if not k or not any(f.get('chefe_k') == k for f in S['L']): return []
    f = next(f for f in S['L'] if f.get('chefe_k') == k); out = []
    if f['estado'] == 'morto' or campo and f['estado'] == 'rendido' or campo and f['estado'] == 'caido' and f.get('var_jeito') != 'captura' and not eu: out = _bichos_mortos(E, S, eu if campo else [], lid, [])
    elif campo and f['estado'] == 'caido':
        _bichos_mortos(E, S, eu, lid, _reg_ef(E, k, preso=dict(lid=lid, ate=_dia(E) + 1)), fora=k)
        out = [f"{_cap(nome(k))} está caído e vivo, na sua mão, até o fim do dia que vem: `chefes.py rematar {k}` (as três partes inteiras), `chefes.py curar {k}`, `chefes.py aliar {k}`, ou `chefes.py soltar {k}`."]
    elif f['estado'] == 'fugiu' or not campo: out = [f"{_cap(nome(k))} " + ('foi-se' if f['estado'] == 'fugiu' else 'ficou com o campo') + '.']
    return out


def _bichos_mortos(E, S, eu, lid, mais, fora=None):
    """o evento da luta ganha: a conta do lugar, o despojo de cada corpo, as partes e o núcleo (bichos.despojo_mais, como na toca). `fora`: o chefe que não morreu"""
    import bichos
    ef = []; bens = {}; corpos = []; l = E['lugares'].get(lid) or {}; conta = {}; campo_l = 'vagantes' if l.get('tipo') == 'masmorra' else 'bichos'
    for i, f in enumerate(x for x in S['L'] if x['lado'] == 'B' and (x.get('bicho') or x.get('chefe_k')) and x['estado'] in ('morto', 'caido', 'rendido')):
        k = f.get('chefe_k'); esp = ficha(k)['corpo'] if k else f['bicho']; ct = cat(k) if k else f.get('cat_corpo')
        if k and k == fora: continue
        corpos.append(dict(especie=esp, cat=ct, nome=f['nome'], **({'chefe': k} if k else {})))
        if not k or k in FE['CHEFE_SOLTO']: conta[esp] = conta.get(esp, 0) + 1
        if eu and _st().especie(esp):
            for b, q in bichos.despojo(esp, _st().sorte(E, f'feras|corpo|{lid}|{i}'), cat=ct)[0].items(): bens[b] = bens.get(b, 0) + q
    for b, n in conta.items():
        n = min(n, int((l.get(campo_l) or {}).get(b, 0)))
        if n: ef.append(['lugar', lid, f'{campo_l}.{b}', 'soma', -n])
    for b, q in bens.items():
        if q: ef.append(['pessoa', eu[0], f'carga.{b}', 'soma', q])
    M_ = bichos.despojo_mais(E, corpos, eu, lid, 'toca'); out = ([f"Do que caiu: {', '.join(f'{q} de {_bem(b)}' for b, q in bens.items() if q)}."] if any(bens.values()) else []) + bichos.despojo_diz(E, M_)
    k = next((c['chefe'] for c in corpos if c.get('chefe')), None); _aplica(E, ef + mais + M_, f"{_e(dict.fromkeys(c['nome'] for c in corpos))} caiu {_st().em(E, lid)}" if corpos else 'a luta acabou', onde=lid, quem=eu, tipo='despojo' if eu else 'variedade')
    c = (_o(E).get('feras/carcaca') or {}).get(k)
    if c: out.append(_carcaca_diz(E, k, c))
    return out


# ---------- as partes ----------
def partes_da_luta(S, f, E=None):
    """o que sobrou dele, contado na luta: {parte: quantas saem} do chefe; {matéria: 1} do bicho comum (o jeito dá um a mais)"""
    j = f.get('var_jeito') or _F().jeito(S, f); k = f.get('chefe_k')
    if not k: b = C.A_MAIS.get(j); return {b: 1} if b else {}
    return _partes(k, j, f.get('var_fim'), [x[0] for x in f.get('feridas') or () if x[1]], E)


def _partes(k, j, fim=None, graves=(), E=None):
    J = C.JEITO.get(j) or C.JEITO['misto']; L = [p for p, _, _, _ in C.DEIXA[k][0]]
    if j == 'misto': est = (C.JEITO.get(fim) or {}).get('estraga', ())
    elif j == 'engano': fica = _st().sorte_fixa(E, f'feras|engano|{k}').choice(L) if E else L[0]; est = [p for p in L if p != fica]
    else: est = J['estraga']
    if j not in ('captura', 'sono'): est = set(est) | {C.GRAVE.get(g) for g in graves}
    return {p: 2 if p == J['apura'] else 1 for p in L if p not in est}


@G.em('despojo', 41)
def _despojo(E, corpos, quem_, lid, como):
    """o corpo do que tinha nome fica no chão, com as partes e o prazo; do bicho comum, o jeito dá um a mais. Aqui se escreve também a morte dele, seja quem for que o matou"""
    ult = _o(E).get('feras/ult') or {}; ef = []; dono = quem_[0] if quem_ else None
    for c in corpos:
        u = {} if como == 'rival' else ult.get(c.get('nome')) or {}; k = next((x for x in (u.get('chefe'), c.get('chefe')) if x in NOMES), None) or quem(E, c.get('especie'), lid)
        if k and reg(E, k).get('estado') not in (None, 'morto'):
            p = u.get('partes')
            if p is None: p = _partes(k, _jeito_de(E, dono), E=E)
            if como == 'rival': ef += _peca_do_rival(E, k, dono, p)
            else: ef.append(_poe('feras/carcaca', dict({a: b for a, b in (_o(E).get('feras/carcaca') or {}).items() if b['ate'] > _agora(E)}, **{k: dict(lid=lid, ate=_agora(E) + (C.CARCACA_LONGA if _frio(E, lid) else C.CARCACA), partes=p, la=[_agora(E), list(quem_)])})))
            ef += morte_ef(E, k, dono, como, ef); continue
        if (c.get('cat') or 0) < 1 or not dono or como == 'rival' or not u.get('partes'): continue
        if (f := getattr(_mod('materiais'), 'do_corpo', None)) and f(E, c, u, dono): continue      # a matéria de nome que a condição daquele corpo deu sai em vez desta: um a mais, nunca dois
        b = next(iter(u['partes'])); e = _st().especie(c['especie']) or {}
        if b in ('osso', 'couro') or b in {x.split(':')[0] for x in e.get('despojo') or {}}: ef.append(['pessoa', dono, f"carga.{b}:{min(C.ESTRAGOU_CAT, c['cat'])}", 'soma', 1])
    return ef


def _mod(n): return _st().da_etapa(n)
def _frio(E, lid): return _st().estacao(E) == 'inverno' or bool((E['lugares'].get(lid) or {}).get('masmorra')) or (E['lugares'].get(lid) or {}).get('tipo') == 'masmorra'
def _jeito_de(E, pid):
    """o jeito de quem mata fora da luta do jogador: o golpe da arma que ele traz"""
    a = _st().pecas(E, pid).get('arma') if pid in E['gente'] else None; return (T.FAMILIAS.get((a or {}).get('familia')) or {}).get('golpe') or ('magia' if E['gente'].get(pid, {}).get('tradicao') else 'corte')


def _peca_do_rival(E, k, pid, partes):
    """a peça que o rival manda fazer do que tirou: nasce com o conjunto. Uma só; a melhor parte que o jeito dele deixou"""
    import itens
    p = next((x for x in C.DEIXA[k][0] if x[0] in partes and C.PARTES[x[0]]['obra'] != 'têmpera'), None)
    if not p or pid not in E['gente']: return []
    parte, mat, nm, ess = p; tipo, fam = C.PARTES[parte]['obra'][0]; q = E['gente'][pid]; mais = dict(dono=pid, historia=[f"Dia {_dia(E)}: feita de {nm}, que {q['nome']} tirou {_st().de_nome(nome(k))}"])
    try: it = itens.item(tipo, cat(k), f"{_cap(nm)} de {q['nome']}", **({'familia': fam[0]} if fam else {}), **({'material': 'couro'} if tipo == 'armadura' else {}), **mais)
    except SystemExit: return []
    it.update(conjunto=k, materia_de=mat); return [['item', 'nasce', it]]


def _carcaca_diz(E, k, c):
    n = c['ate'] - _agora(E); return f"O corpo {_st().de_nome(nome(k))} dura {_st().tantos(max(0, n), 'bloco', 'blocos')}: " + (', '.join(f"{next(x[2] for x in C.DEIXA[k][0] if x[0] == p)} ({p}{', 2' if q > 1 else ''})" for p, q in c['partes'].items()) or 'nada que preste') + '. `chefes.py tirar PARTE`, 1 bloco cada.'


def _guarda_ef(E, pid, mat, ct, n, dada=False, ja=()):
    """os efeitos de guardar `n` de uma parte: na carga, como toda matéria (a área 1), ou na conta das partes enquanto a matéria de nome não chega a este mundo"""
    b = f'{mat}:{ct}'; p = E['gente'][pid]; ef = []
    if _st().bem_conhecido(b): ef.append(['pessoa', pid, f'carga.{b}', 'soma', n])
    else: v = next((x[4] for x in reversed(list(ja)) if x[:3] == ['pessoa', pid, 'marca.chefes_partes']), None) or _m(p, 'partes'); ef.append(_marca(pid, 'partes', dict(v, **{b: v.get(b, 0) + n})))
    if dada: v = _m(p, 'dadas'); ef.append(_marca(pid, 'dadas', dict(v, **{mat: v.get(mat, 0) + n})))
    return ef


# ---------- a morte, e o que ela faz à região ----------
def _gente_de(E, k, lado):
    """quem vive dele (`vivo`) ou quem perdeu com ele (`morto`): duas pessoas com nome da vila mais perto, as mesmas enquanto viverem"""
    v = _vila(E, reg(E, k).get('lugar')); L = sorted(i for i, p in E['gente'].items() if p.get('lugar') == v and p.get('estado') == 'vivo' and not p.get('jogador') and not p.get('rival') and p.get('papel') and p['papel'] != 'criança')
    g = (reg(E, k).get('gente') or {}).get(lado)
    if (E['gente'].get(g) or {}).get('estado') == 'vivo': return g
    if not L: return None
    _st().sorte_fixa(E, f'feras|gente|{k}').shuffle(L); return L[0] if lado == 'vivo' or len(L) < 2 else L[1]


def morte_ef(E, k, pid, como, ja=()):
    """os efeitos da morte dele: o estado, o que vem em 20 e em 90 dias, a notícia, a memória de quem vivia dele e de quem perdeu, o prêmio, o ninho, e o contador do Mestre"""
    import gente, noticias, nucleos
    r = reg(E, k); hoje = _dia(E); lid = r.get('lugar'); ef = _reg_ef(E, k, estado='morto', dia=hoje, preso=None, volta=None, trato=None, por=pid, premio=None); meu = bool(pid) and E['gente'].get(pid, {}).get('jogador')
    ef.append(_poe('feras/depois', list(_o(E).get('feras/depois') or []) + [[hoje + C.MATAR_DEPOIS, k, 'matar'], [hoje + C.SUCESSOR, k, 'sucessor']])); ef += _desfaz_favor(E, k)
    if any(x[1] == k for x in _o(E).get('feras/ordem') or []): ef.append(_poe('feras/ordem', [x for x in _o(E)['feras/ordem'] if x[1] != k]))
    q = E['gente'].get(pid) or {}
    if q: ef += noticias.nova(E, _vila(E, lid) or lid, f"{q['nome']} matou {nome(k)}", peso=2, ja=list(ja) + ef, quem=pid)
    a, b = _gente_de(E, k, 'vivo'), _gente_de(E, k, 'morto')
    if pid and a: ef += gente.lembra(E, a, pid, f'matou {nome(k)}', max(-5, C.VIVO_RANCOR // 2)) * 2      # o fato pesa até cinco: conta em dois
    if pid and k in FE['FOI_GENTE'] and b: ef += gente.lembra(E, b, pid, f'matou {nome(k)}, que tinha sido gente', max(-5, C.GENTE_RANCOR))
    elif pid and b: ef += gente.lembra(E, b, pid, f'livrou a gente de {nome(k)}', 4)
    v = _vila(E, lid); pr = min(int(r.get('premio') or 0), int((E['lugares'].get(v) or {}).get('estoque', {}).get('prata', 0)))
    if pr > 0 and q: ef += [['estoque', v, 'prata', 'soma', -pr], ['pessoa', pid, 'moedas', 'soma', pr]]
    ef += _ninho_ef(E, k, pid)
    n = FE['DESPERTA_CHEFE']['morto'][cat(k) > 3]; return ef + nucleos.desperta_ef(E, ('' if meu else 'mundo/') + 'chefe/' + k, n)


def _ninho_ef(E, k, pid):
    """o que ele levou e está no ninho: do dono, se é ele quem chega; senão, de quem chega, com a história escrita"""
    ef = []; I = E['itens']['itens']
    for i, de in reg(E, k).get('ninho') or []:
        if i not in I or I[i].get('dono'): continue
        if pid in E['gente'] and E['gente'][pid]['estado'] == 'vivo': ef += [['item', i, 'onde', 'poe', None], ['item', i, 'dono', 'poe', pid]] + ([['item', i, 'historia', 'junta', f"Dia {_dia(E)}: achada no ninho; era de {E['gente'].get(de, {}).get('nome', 'alguém')}"]] if de != pid else [])
    return ef + ([_poe(f'chefe/{k}.ninho', None)] if ef else [])


# ---------- os efeitos na região: cada um com o contrário escrito ----------
def verbo_ef(E, k, v, prazo, ja=()):
    """(efeitos, registros com prazo) de um verbo do fim. `prazo`: dias, ou 'favor' (dura enquanto ele for aliado). O contrário guarda o tanto que mexeu, nunca o valor antigo"""
    t = v[0]; ef = []; R = []; hoje = _dia(E); ja = list(ja); ate = None if prazo == 'favor' else hoje + (prazo or C.PRAZO); com = prazo == 'favor' or t in C.COM_PRAZO
    lid = v[1] if len(v) > 1 else None
    def muda(campo, n):
        """soma n no campo (nunca abaixo do piso) e devolve o que mexeu de verdade"""
        piso = 1 if campo == 'perigo' else 0; teto = 3 if campo == 'perigo' else 10 ** 9; c = _cur(E, ja + ef, lid, campo); d = max(piso, min(teto, c + n)) - c; d = int(d) if float(d).is_integer() else round(d, 4)
        if d: ef.append(['lugar', lid, campo, 'soma', d])
        return d
    def volta(tipo, chave, x):
        if com and x not in (0, None): R.append(dict(k=k, tipo=tipo, lid=lid, chave=chave, volta=x, ate=ate))
    if t in ('frente', 'morre'): pass
    elif lid not in E['lugares']: return [], []
    if t in ('teto', 'bichos'):
        if E['lugares'][lid].get('tipo') != 'ermo': return [], []
        if t == 'teto': muda('teto.' + v[2], v[3])
        muda('bichos.' + v[2], v[3])
    elif t == 'vagantes' and E['lugares'][lid].get('tipo') == 'masmorra': volta('soma', 'vagantes.' + v[2], -muda('vagantes.' + v[2], v[3]))
    elif t in ('perigo', 'bando'):
        if t == 'bando' or E['lugares'][lid].get('tipo') != 'estrada': es = [lid] if E['lugares'][lid].get('tipo') == 'estrada' else [e for e, l in E['lugares'].items() if l.get('tipo') == 'estrada' and (l.get('passa') == lid or lid in (l.get('ponta') or ()))][:1] or [e for a in _vilas(E, lid)[:C.MORRE_VILAS] for e, l in E['lugares'].items() if l.get('tipo') == 'estrada' and a in (l.get('ponta') or ())][:1]      # nenhuma passa ali: a do povoado mais perto
        else: es = [lid]
        for lid in es: n = muda(t, v[2]); t == 'perigo' and volta('soma', t, -n)
    elif t == 'produz' and isinstance((E['lugares'][lid].get('produz') or {}).get(v[2]), (int, float)): c = _cur(E, ja, lid, f'produz.{v[2]}'); muda(f'produz.{v[2]}', c * (v[3] - 1)); volta('vezes', f'produz.{v[2]}', 1 / v[3])
    elif t == 'coleta':
        for b in sorted(x for x in E['lugares'][lid].get('coleta_teto') or {} if x.startswith(v[2] + ':')): c = _cur(E, ja, lid, f'coleta_teto.{b}'); muda(f'coleta_teto.{b}', c * (v[3] - 1)); volta('vezes', f'coleta_teto.{b}', 1 / v[3]); v[3] < 1 and muda(f'coleta.{b}', _cur(E, ja, lid, f'coleta.{b}') * (v[3] - 1))
    elif t == 'frente':
        lid = v[2]; f = next(((i, f) for i, f in sorted((E['mundo'].get('frentes') or {}).items()) if f.get('molde') == v[1] and f.get('onde') == lid and not f.get('fim')), None)
        if f: n = max(-f[1]['passo'], min(v[3], len(f[1].get('passos') or [1]) - 1 - f[1]['passo'])); ef += [['mundo', 'frentes', f[0], 'passo', 'soma', n]] if n else []
        elif v[3] > 0: return verbo_ef(E, k, ('adoece', lid, 'gente', 1), prazo, ja)
    elif t == 'adoece': 
        L = sorted(i for i, p in E['gente'].items() if p.get('lugar') == lid and p.get('estado') == 'vivo' and not p.get('jogador') and not (p.get('marca') or {}).get('u_doente') and not _st().fora(E, i))
        if L: x = _st().sorte_fixa(E, f'feras|adoece|{k}').choice(L); ef.append(['pessoa', x, 'marca.u_doente', 'poe', dict(desde=hoje, dano=3)]); R.append(dict(k=k, tipo='sara', lid=lid, chave=x, volta=1, ate=ate))
    elif t == 'morre':
        q = reg(E, k).get('quem'); x = q if k in FE['QUEM_DE'] and (E['gente'].get(q) or {}).get('estado') == 'vivo' else _escolhe_quem(E, k) if k in FE['QUEM_DE'] else _quem_morre(E, k, C.RESERVA.get(v[1], (v[1],)))
        if x: ef.append(['pessoa', x, 'estado', 'poe', 'morto'])
        else:                                                # ninguém com nome por perto: um a menos na conta do povoado mais perto que tenha gente
            lid = next((l for l in _vilas(E, reg(E, k).get('lugar')) if E['lugares'][l].get('pop', 0) > 1), None)
            if lid: ef.append(['lugar', lid, 'pop', 'soma', -1])
    elif t in ('fecha', 'abre') and E['lugares'][lid].get('tipo') == 'masmorra':
        L = E['lugares']; P = L[lid].get('portas') or {}; fundo = max(n['n'] for n in L[lid]['niveis'])
        if t == 'fecha':
            for a in sorted(s for s, x in L.items() if x.get('masmorra') == lid and x.get('nivel') == 1):
                for b in L[a].get('vizinhos') or ():
                    if (L.get(b) or {}).get('nivel') == 2: ef.append(['lugar', lid, 'portas.' + '|'.join(sorted((a, b), key=lambda s: (len(s), s))) if '|'.join((a, b)) not in P else 'portas.' + '|'.join((a, b)), 'poe', dict(estado='emperrada', material='ferro', cat=cat(k), fechadura=None)])
        else: ef += [['lugar', lid, 'portas.' + x, 'poe', dict(d, estado='aberta')] for x, d in P.items() if d.get('estado') == 'trancada' and any((L.get(s) or {}).get('nivel') == fundo for s in x.split('|'))]
    elif t in ('raio', 'inverno', 'mare', 'dívida', 'ratos'): R.append(dict(k=k, tipo=t, lid=lid, chave=str(v[2]), volta=v[3] if len(v) > 3 and isinstance(v[3], (int, float)) else 1, ate=ate))
    return ef, R


def _verbos(E, k, vs, prazo, ja=()):
    """os efeitos de uma lista de verbos, com o registro dos que têm prazo"""
    ef = []; R = []
    for v in vs: a, b = verbo_ef(E, k, tuple(v), prazo, list(ja) + ef); ef += a; R += b
    velhos = next((x[4] for x in reversed(list(ja)) if x[:3] == ['mundo', 'oculto', 'feras/efeitos']), None) or _o(E).get('feras/efeitos') or []
    return ef + ([_poe('feras/efeitos', list(velhos) + R)] if R else [])


def _volta_ef(E, x, ja):
    """o contrário de um registro, sobre o número de agora"""
    if x['tipo'] == 'sara': return [['pessoa', x['chave'], 'marca.u_doente', 'poe', None]] if (E['gente'].get(x['chave'], {}).get('marca') or {}).get('u_doente') and E['gente'][x['chave']]['estado'] == 'vivo' else []
    if x['tipo'] not in ('soma', 'vezes') or x['lid'] not in E['lugares']: return []
    c = _cur(E, ja, x['lid'], x['chave']); piso = 1 if x['chave'] == 'perigo' else 0; n = x['volta'] if x['tipo'] == 'soma' else c * (x['volta'] - 1); n = max(piso, min(3 if x['chave'] == 'perigo' else 10 ** 9, c + n)) - c; n = int(round(n)) if abs(n - round(n)) < 1e-3 else round(n, 4)
    return [['lugar', x['lid'], x['chave'], 'soma', n]] if n else []


def _desfaz_favor(E, k):
    L = _o(E).get('feras/efeitos') or []; m = [x for x in L if x['k'] == k and x['ate'] is None]; ef = []
    for x in m: ef += _volta_ef(E, x, ef)
    return ef + [_poe('feras/efeitos', [x for x in L if x not in m])] if m else []


# ---------- a entrada ----------
def efeitos_entrada(E):
    """o que a entrada grava, num evento: os quatorze (vivos e dormindo) e a fila. O que o mundo não tem, fica de fora. Nada muda para ninguém neste dia"""
    ef = []; hoje = _dia(E); ordem = []
    for k in NOMES:
        d = ficha(k)
        if d['onde'] in E['lugares'] and not reg(E, k): ef.append(_poe('chefe/' + k, dict(nome=d['nome'], especie=d['corpo'], cat=d['cat'], essencia=d['ess'], habito=d['habito'], motivo=d['motivo'], medo=d['medo'], partes={}, lugar=d['onde'], estado='vivo', dia=hoje, acorda=None)))
    for dias, tipo, chave, lid, _ in FE['CALENDARIO']:
        if lid and lid not in E['lugares'] or tipo == 'chefe' and ficha(chave)['onde'] not in E['lugares']: continue
        ordem.append([tipo, chave, lid, hoje + (dias if dias is not None else FE['CAUSA'][chave])])
    return [('entrada', ef + [_poe('feras/ordem', ordem)], '(segredo do Mestre) os que têm nome, e a fila do que chega', None)] if ef else []


def _cabe(E, tipo, k, lid, dia):
    """a linha do calendário pode sair agora?"""
    hoje = _dia(E); est = _st().estacao(E); O = _o(E); X = FE['CONDICAO'].get(k) or {}
    if k in FE['CAUSA'] and (O.get('despertar') or 0) >= FE['CAUSA_DESPERTAR']: pass
    elif hoje < dia: return False
    if X.get('estação') and est != X['estação']: return False
    if k == 'credor': return isinstance(O.get(FE['CREDOR_CHAVE']), (int, float)) and hoje >= O[FE['CREDOR_CHAVE']] + FE['CREDOR_ESPERA']      # a área 12 o solta
    if tipo == 'chefe' and reg(E, k).get('acorda'): return True
    if lid and hoje - (O.get('feras/mexeu') or {}).get(lid, -999) < C.MEXIDA: return False
    return True


def _acorda_ef(E, k, ja=()):
    """ele acorda: o boato sem nome corre, e a página dele se abre no caderno"""
    import noticias
    st = _st(); r = reg(E, k); v = _vila(E, r['lugar']); eu = st.eu(E); ef = _reg_ef(E, k, acorda=_dia(E), gente={a: g for a in ('vivo', 'morto') if (g := _gente_de(E, k, a))})
    if k in FE['QUEM_DE'] and (q := _escolhe_quem(E, k)): ef += _reg_ef(E, k, quem=q)
    if v: ef += noticias.nova(E, v, _cap(FE['BOATO'][k]), peso=2, ja=list(ja) + ef)
    return ef + (_pag(E, eu, k) if eu else [])


def _solta(E):
    """uma vez por semana: a primeira da ordem que pode e cuja fila (a grande, ou a miúda) está livre. Uma só, e nunca duas para tirar atraso"""
    import fila, noticias
    O = _o(E); ordem = list(O.get('feras/ordem') or []); hoje = _dia(E); ef = []
    if ordem and any(x[0] == 'núcleo' for x in ordem) and not (O.get('nucleos/rival') or {}).get('dia'): ordem = [x for x in ordem if x[0] != 'núcleo']; ef.append(_poe('feras/ordem', ordem))      # a vez do núcleo do rival é dos núcleos: aqui só se risca quando passou
    if O.get('feras/vem'): return ef
    miuda_ = lambda x: x[0] == 'espécie' and x[1] != 'andeja'      # a espécie comum corre na fila miúda; o que tem nome e a andeja, na grande
    L = [x for x in ordem if x[0] != 'núcleo' and _cabe(E, *x)]
    if not L: return ef
    x = next((x for x in L if fila.vez(E, 'feras', miuda_(x))), L[0]); miuda = miuda_(x)      # a grande ocupada não segura a espécie que vem atrás
    tipo, k, lid, _ = x; fora = [y for y in ordem if y is not x]
    if tipo == 'chefe' and reg(E, k).get('acorda'): return ef + [_poe('feras/ordem', fora)]
    if not fila.vez(E, 'feras', miuda): return ef + fila.espera_ef(E, 'feras', miuda)
    ef = [_poe('feras/ordem', fora)] + fila.marca_ef(E, 'feras', k, miuda) + ([_poe('feras/mexeu', dict(O.get('feras/mexeu') or {}, **{lid: hoje}))] if lid else [])
    if k == 'andeja': return ef + _F().andeja_nasce_ef(E, FE['RUMO'])
    if tipo == 'chefe': return ef + _acorda_ef(E, k, ef)
    if FE['BOATO'].get(k): ef += noticias.nova(E, _vila(E, lid) or lid, _cap(FE['BOATO'][k]), ja=ef)
    return ef + [_poe('feras/vem', [k, lid, hoje + C.SINAL])]


def _chega(E):
    """a espécie cujo sinal já se ouviu entra na conta do lugar"""
    v = _o(E).get('feras/vem')
    if not v or _dia(E) < v[2]: return []
    esp, lid, _ = v; F = __import__('tabelas_feras'); l = E['lugares'].get(lid) or {}; n = (F.TETO.get(esp) or (1, 1))[1]; ef = [_poe('feras/vem', None)]
    if l.get('tipo') == 'masmorra':
        L = sorted(s for s, x in E['lugares'].items() if x.get('masmorra') == lid and x.get('nivel') in (1, 2) and not any((x.get('bichos') or {}).values()) and not x.get('chefe') and not any(i.get('onde') == s for i in E['itens']['itens'].values()))
        if L: ef.append(['lugar', _st().sorte_fixa(E, f'feras|sala|{esp}').choice(L), f'bichos.{esp}', 'soma', 1])
        return ef
    ja = [e for e in F.NOVAS if (l.get('teto') or {}).get(e)]
    if esp != 'serpe-do-lodo' and len(ja) >= F.TETO_ERMO.get(l.get('perigo'), F.TETO_ERMO_RESTO): return ef
    ef += [['lugar', lid, f'teto.{esp}', 'soma', n], ['lugar', lid, f'bichos.{esp}', 'soma', n]]
    if esp == 'serpe-do-lodo' and l.get('perigo', 1) < 3: ef.append(['lugar', lid, 'perigo', 'poe', 3])
    return ef


@G.em('sala.entra', 45)
def _desperta_dentro(E, pid, sid):
    """o que mora numa masmorra acorda antes, sem gastar a vez de ninguém, se alguém entra lá"""
    m = (E['lugares'].get(sid) or {}).get('masmorra'); out = []
    for k in NOMES:
        r = reg(E, k)
        if r.get('lugar') == m and m and r.get('estado') == 'vivo' and not r.get('acorda'):
            _aplica(E, _acorda_ef(E, k) + [_poe('feras/ordem', [x for x in _o(E).get('feras/ordem') or [] if x[1] != k])], '(segredo do Mestre) alguém entrou onde ele dorme', onde=m); out.append('Alguma coisa aqui dentro mudou de lugar. Há alguém, e não é bicho: `chefes.py chefes`')
    return out[:1]


@G.em('ermo.entra', 45)
def _rastro(E, pid, lid):
    """o rastro do que está acordado ali: uma linha, e só para quem ainda não sabe o hábito"""
    p = E['gente'][pid]; k = next((k for k in NOMES if (r := reg(E, k)).get('lugar') == lid and r.get('acorda') and r['estado'] == 'vivo' and not _sabe_pag(p, k, 'habito')), None)
    return [f"Há um rastro que não é de bicho nenhum que se conheça: `chefes.py seguir {k}`."] if k and _st().sorte(E, f'feras|rastro|{k}').random() < .5 else []


# ---------- a virada ----------
def virada(E):
    """o dia virou: os prazos todo dia; na semana, a fila, o que ele come, os tratos; a cada trinta dias, os rivais. Um evento só"""
    if not G.vale(E): return
    import fila
    hoje = _dia(E); O = _o(E); ef = []; eu = _st().eu(E); semana = hoje % 7 == 0
    L = O.get('feras/efeitos') or []; ruiu = [x for x in L if x['ate'] is not None and x['ate'] <= hoje]
    if ruiu:
        for x in ruiu: ef += _volta_ef(E, x, ef)
        ef.append(_poe('feras/efeitos', [x for x in L if x not in ruiu]))
    D = O.get('feras/depois') or []
    if any(x[0] <= hoje for x in D):
        ef.append(_poe('feras/depois', [x for x in D if x[0] > hoje]))
        for _, k, que in [x for x in D if x[0] <= hoje]: ef += _cobra(E, k, que, ef)
    for k in NOMES:
        r = reg(E, k)
        if r.get('estado') == 'enganado' and (r.get('volta') or hoje + 1) <= hoje: ef += _reg_ef(E, k, estado='vivo', volta=None, rancor=1)
        if r.get('preso') and r['preso']['ate'] < hoje: ef += _reg_ef(E, k, preso=None, rancor=1)
    if (c := O.get('feras/carcaca')) and any(x['ate'] <= _agora(E) for x in c.values()): ef.append(_poe('feras/carcaca', {k: x for k, x in c.items() if x['ate'] > _agora(E)}))
    ef += _chega(E)
    if eu and E['gente'][eu]['estado'] == 'vivo': ef += _veste_dia(E, eu, ef)
    if semana: ef += _come_ferro(E, ef); ef += _regras(E, ef); ef += _tratos(E, eu, ef); ef += _premios(E, ef); ef += _solta(E)      # um de cada vez: cada um vê o que o de antes já tirou do estoque
    _aplica(E, ef, '(segredo do Mestre) os que têm nome')
    if hoje % C.RIVAL_CADA == 0: _rivais(E)


def _cobra(E, k, que, ja):
    """vinte dias depois da morte, o que ela faz; noventa, quem vem no lugar"""
    import noticias
    if que == 'matar': return _verbos(E, k, FE['FIM'][k]['matar'], None, ja)
    ef = _verbos(E, k, FE['SUCESSOR'][k], None, ja); v = _vila(E, reg(E, k).get('lugar'))
    return ef + (noticias.nova(E, v, _cap(FE['FIM'][k]['sucessor']), peso=2, ja=list(ja) + ef) if v else [])


def _sobra(E, ja, lid): import feras; return feras.sobra(E, ja, lid)


def _come_ferro(E, ja):
    r = reg(E, 'come-ferro')
    if r.get('estado') != 'vivo' or not r.get('acorda'): return []
    lid = r['lugar']; v = _vila(E, lid); n = min(C.FERRO_SEMANA, int(_sobra(E, ja, v).get('metal:0', 0)))
    if not v or n < 1: return []
    c = (r.get('comeu') or 0) + n; return [['estoque', v, 'metal:0', 'soma', -n], ['lugar', lid, 'fera_bucho.metal:0', 'soma', n]] + _reg_ef(E, 'come-ferro', comeu=c, nivel=min(C.FERRO_ATE, ficha('come-ferro')['nivel'] + C.FERRO_MAIS * (c // C.FERRO_NIVEL)))


def _regras(E, ja):
    """o que é regra do próprio chefe, enquanto o prazo dura: uma vez por semana, no estoque do lugar"""
    import noticias
    ef = []
    def tira(lid, b, q):
        h = _sobra(E, list(ja) + ef, lid).get(b, 0); n = min(int(h), max(1, int(h * q))); return [['estoque', lid, b, 'soma', -n]] if n > 0 else []
    for x in _o(E).get('feras/efeitos') or []:
        lid = x['lid']
        if lid not in E['lugares'] or x['tipo'] not in ('raio', 'inverno', 'ratos', 'dívida'): continue
        if x['tipo'] == 'raio' and _st().sorte(E, f"feras|raio|{x['k']}").randrange(5) == 0: ef += tira(lid, 'lenha', .1) + tira(lid, 'comida', .02) + noticias.nova(E, lid, f"O raio pôs fogo num telhado {_st().em(E, lid)}", ja=list(ja) + ef)
        elif x['tipo'] == 'inverno' and _st().estacao(E) == 'inverno': ef += tira(lid, 'lenha', .05 * x['volta'])
        elif x['tipo'] == 'dívida': ef += _cobrador(E, x, list(ja) + ef)
        elif x['tipo'] == 'ratos': ef += tira(lid, 'comida', (1 - x['volta']) / 8)
    return ef


def _cobrador(E, x, ja):
    """os empréstimos mudaram de dono: uma vez por semana, quem tem mais prata naquela terra paga a parte da semana a quem comprou a conta, o senhor mais rico de fora dela. A prata muda de mão, não nasce"""
    import noticias
    G_ = E['gente']; d = sorted((i for i, p in G_.items() if p.get('lugar') == x['lid'] and _sem_laco(E, i) and (p.get('moedas') or 0) >= C.COBRA_MIN), key=lambda i: (-G_[i]['moedas'], i)); c = sorted((i for i, p in G_.items() if p.get('lugar') != x['lid'] and p.get('papel') == 'senhor' and p.get('estado') == 'vivo' and not p.get('jogador')), key=lambda i: (-(G_[i].get('moedas') or 0), i))
    if not d or not c: return []
    n = max(1, int(G_[d[0]]['moedas'] * C.COBRA_PARTE)); ef = [['pessoa', d[0], 'moedas', 'soma', -n], ['pessoa', c[0], 'moedas', 'soma', n]]
    return ef + (noticias.nova(E, x['lid'], f"Um cobrador com papel na mão levou {n} de prata de {G_[d[0]]['nome']}: o que se devia ali agora se deve a {G_[c[0]]['nome']}", ja=ja + ef) if (x['ate'] or 0) - _dia(E) > C.PRAZO - 7 else [])      # a notícia, na primeira semana só


def _premios(E, ja):
    """quem perdeu com ele junta prata pela cabeça dele: duas semanas depois de ele acordar, do que a vila tem"""
    ef = []
    for k in NOMES:
        r = reg(E, k); v = _vila(E, r.get('lugar'))
        if r.get('estado') == 'vivo' and r.get('acorda') and not r.get('premio') and _dia(E) - r['acorda'] >= 14 and v:
            q = min(int(E['lugares'][v].get('estoque', {}).get('prata', 0) * .3), C.PREMIO[cat(k)])
            if q >= 10: ef += _reg_ef(E, k, premio=q)
    return ef


def _tratos(E, eu, ja):
    """o trato do aliado: quem não paga no mês falta; duas faltas, e ele se vai como enganado. Uma vez por ano, o aliado dá uma parte"""
    import noticias
    ef = []; hoje = _dia(E)
    for k in NOMES:
        r = reg(E, k); t = r.get('trato')
        if r.get('estado') != 'aliado' or not t: continue
        if FE['FIM_NUM'][k]['trato'] and hoje >= t['ate']:
            f = t.get('faltas', 0) + 1
            if f >= C.TRATO_FALTAS: ef += _reg_ef(E, k, estado='enganado', volta=hoje + C.PRAZO, trato=None, rancor=1) + _desfaz_favor(E, k); continue
            ef += _reg_ef(E, k, trato=dict(t, ate=hoje + C.TRATO_DIAS, faltas=f))
        if eu and hoje - (r.get('deu') or hoje) >= C.DADA_DIAS: ef += _dada_ef(E, k, eu, list(ja) + ef) + _reg_ef(E, k, deu=hoje)
    return ef


def _veste_dia(E, pid, ja):
    """o que o conjunto cobra por dia de quem o veste, e as páginas que só se escrevem vestindo"""
    n = conj_de(E, pid); ef = []; p = E['gente'][pid]
    if not n and not _m(p, 'febre') and not _m(p, 'partes'): return []
    for k, q in n.items(): ef += (_pag(E, pid, k, 'par') if q >= 2 else []) + (_pag(E, pid, k, 'trio') if q >= 3 else [])
    c = p.get('carga') or {}
    if n.get('come-ferro', 0) >= 2:
        b = next((f'metal:{i}' for i in range(3) if c.get(f'metal:{i}', 0) >= 1), None)
        if b: ef.append(['pessoa', pid, f'carga.{b}', 'soma', -1])
        else:
            P = _st().pecas(E, pid); L = [x for x in [P[a] for a in ('arma', 'arma2', 'escudo')] + list(P['veste']) if x and x['dur'][0] > 1]
            if L: ef.append(['item', min(L, key=lambda x: (x['dur'][0] / x['dur'][1], x['id']))['id'], 'dur', 'soma', -1])
    if n.get('rescaldo', 0) >= 2 and _st().estacao(E) == 'inverno': ef.append(['pessoa', pid, 'carga.lenha', 'soma', -1] if c.get('lenha', 0) >= 1 else _marca(pid, 'frio', dict(dia=_dia(E))))
    f = _m(p, 'febre')
    if n.get('bolor', 0) >= 2 and (p.get('marca') or {}).get('u_doente'): ef.append(['pessoa', pid, 'marca.u_doente', 'poe', None])
    if f.get('ate') and f['ate'] <= _dia(E): ef.append(_marca(pid, 'febre', dict(dia=f['dia'])))
    P = _m(p, 'partes'); vai = {b: q for b, q in P.items() if _st().bem_conhecido(b)}      # a matéria de nome chegou a este mundo: as partes passam à carga
    if vai: ef += [['pessoa', pid, f'carga.{b}', 'soma', q] for b, q in vai.items()] + [_marca(pid, 'partes', {b: q for b, q in P.items() if b not in vai} or None)]
    return ef


def _rivais(E):
    """um rival à altura tenta um dos acordados, e nunca o que o jogador seguiu há pouco. A chance é a do motor; vencendo, a região sente do mesmo jeito"""
    import rivais, bichos
    hoje = _dia(E); st = _st(); eu = st.eu(E); seg = _m(E['gente'][eu], 'segue') if eu else {}
    A = [k for k in NOMES if (r := reg(E, k)).get('estado') == 'vivo' and r.get('acorda') and r['acorda'] + C.RIVAL_CADA <= hoje and hoje - seg.get(k, -99) > C.SEGUIDO and not r.get('preso')]; rs = st.sorte(E, 'feras|rivais')
    if not A: return
    k = rs.choice(A); r = reg(E, k); lid = r['lugar']; nv = r.get('nivel') or ficha(k)['nivel']; R = sorted(i for i in rivais.rivais(E) if E['gente'][i]['nivel'] >= C.RIVAL_NIVEL * nv and not (E['gente'][i].get('marca') or {}).get('some') and not (E['gente'][i].get('marca') or {}).get('cativo'))
    if not R: return
    R.sort(key=lambda i: (abs(E['gente'][i]['nivel'] - nv), i)); x = R[:6][rs.randrange(min(6, len(R)))]
    c = min(C.RIVAL_ATE, rivais.chance_contra(E, [x], [monta(k, nivel=nv)]))
    if rs.random() >= c: rivais._perde(E, [x], c, lid, rs, f'contra {nome(k)}'); return
    corpo = ficha(k)['corpo']; l = E['lugares'][lid]; campo = 'vagantes' if l.get('tipo') == 'masmorra' else 'bichos'; ef = bichos.despojo_mais(E, [dict(especie=corpo, cat=cat(k), nome=nome(k), chefe=k)], [x], lid, 'rival')
    if k in FE['CHEFE_SOLTO'] and (l.get(campo) or {}).get(corpo, 0) >= 1: ef.append(['lugar', lid, f'{campo}.{corpo}', 'soma', -1])
    st.aplica(E, 'rival', ef, onde=lid, quem=[x], texto=f"{E['gente'][x]['nome']} matou {nome(k)} {st.em(E, lid)}")


# ---------- os comandos ----------
def _oa(k): return 'a' if nome(k).startswith('a ') else 'o'
def _estado(k, r): return dict(vivo='anda por ali', morto='mort' + _oa(k), enganado='foi-se, por um tempo', curado='em paz', aliado='aliad' + _oa(k))[r['estado']]
def _chave(E, p, txt):
    """a chave do que se nomeou, entre os que a pessoa conhece (os outros não existem para ela)"""
    t = (txt or '').lower().replace(' ', '-').strip('-'); s = lambda x: ''.join(c for c in __import__('unicodedata').normalize('NFD', x) if not __import__('unicodedata').combining(c))
    L = [k for k in NOMES if _sabe_pag(p, k) and reg(E, k)]; k = next((k for k in L if s(t) in (k, s(nome(k).lower().replace(' ', '-')), s(nome(k).split(' ', 1)[1].lower().replace(' ', '-')))), None)
    return k or sys.exit('os que você conhece: ' + (', '.join(L) or 'nenhum ainda') + (f' (veio "{txt}")' if txt else ''))


def _junto(E, pid, lid):
    """a pessoa está ali agora? (na saída àquele ermo, dentro da masmorra, morando no lugar, ou ao lado do corpo que acabou de cair)"""
    o = _st().onde(E, pid); return o == lid or (E['lugares'].get(o) or {}).get('masmorra') == lid or any(c['lid'] == lid and c['la'][0] == _agora(E) and pid in c['la'][1] for c in (_o(E).get('feras/carcaca') or {}).values()) or any((reg(E, k).get('la') or [0])[0] == _agora(E) and reg(E, k)['lugar'] == lid for k in NOMES if reg(E, k))


def _como_chega(E, de, lid):
    """o que fazer para ir ter com ele, em palavras: o povoado (ou posto) mais perto de onde se vai até lá, por onde se passa e o primeiro passo; à masmorra, desce-se"""
    import masmorra, regiao, viagem
    L = E['lugares']; m = L[lid].get('tipo') == 'masmorra'
    P = [lid] if L[lid].get('pop') else [k for k, l in L.items() if l.get('pop') and (lid in masmorra.masmorras(E, k) if m else lid in (l.get('vizinhos') or []) or k in (L[lid].get('vizinhos') or []))]
    C_ = {k: sum(L[e]['longe'] for e, _ in c) for k in P if (c := [] if k == de else regiao.caminho(E, de, k)) is not None}
    if not C_: return 'não há estrada aberta que leve até lá'
    k = min(C_, key=C_.get); passo = [] if k == de else [f"vá{'' if k == lid else ' antes'} para {L[k]['nome']}, {viagem.rota(E, de, k)}"]
    return ', e dali '.join(passo + ([f'desça com `masmorra.py descer {lid}`'] if m else []))


def _vai(E, pid, lid, com=()):
    """a ida e a volta, se ele não está ali: os blocos do caminho, de uma vez. Recusa o que é longe demais"""
    import ato
    if _junto(E, pid, lid): return ''
    p = _st().presente(E, pid, 'ir até lá'); l = E['lugares'][lid]
    if p['lugar'] not in (l.get('vizinhos') or []) and lid not in (E['lugares'][p['lugar']].get('vizinhos') or []): sys.exit(f"{_cap(l['nome'])} não fica perto de {E['lugares'][p['lugar']]['nome']}: {_como_chega(E, p['lugar'], lid)}. Nada mudou.")
    n = 2 * int(l.get('longe') or 1); feitos, pq = ato.passa(E, pid, n, 'cacar', esforco='leve', texto=f"{p['nome']} vai {_st().em(E, lid)}", com=list(com), uso='estrada')
    if feitos < n or E['gente'][pid]['estado'] != 'vivo': sys.exit(_grava(E, f"Não chegou: {pq or 'o corpo não deu'}. {feitos} de {n} blocos andados."))
    return f"O caminho: {_st().tantos(n, 'bloco', 'blocos')} de ida e volta. "


def _grava(E, t): _st().grava(E); return t


def _bloco(E, pid, n, texto, com=(), esforco='leve', uso=None, tipo='cacar'):
    import ato
    feitos, pq = ato.passa(E, pid, n, tipo, esforco=esforco, texto=texto, com=list(com), uso=uso)
    if feitos < n or E['gente'][pid]['estado'] != 'vivo': sys.exit(_grava(E, f"Parou: {pq or 'o corpo não deu'}. {feitos} de {n} blocos feitos."))


def ver(E, pid, k):
    """a página dele: o que não está no caderno é "?" """
    p = E['gente'][pid]; r = reg(E, k); d = ficha(k); s = lambda pg: _sabe_pag(p, k, pg); F_ = FE['FIM'][k]; st = _st(); hab = s('habito')
    onde = st.em(E, r['lugar']) if hab or r.get('estado') != 'vivo' or _m(p, 'segue').get(k) else 'para os lados de ' + E['lugares'][_vila(E, r['lugar']) or r['lugar']]['nome']
    L = [f"{_cap(d['nome'])} · categoria {T.CATS[d['cat']] if s('partes') or hab else '?'} · {onde} · {_estado(k, r)}", f"  o que se diz: {FE['BOATO'][k]}",
         f"  o que faz: {d['habito'] if hab else '? (`chefes.py seguir ' + k + '`, 1 bloco lá)'}", f"  o que teme: {d['medo'] + '. Na luta: ' + d['resposta'] if s('medo') else '?'}"]
    g = _gente_de(E, k, 'vivo')
    L.append(f"  por que está ali: {d['motivo'] if s('motivo') else '?' + (' (quem vive perto dele sabe um pedaço: ' + E['gente'][g]['nome'] + ', ' + g + ', ' + st.em(E, E['gente'][g]['lugar']) + ': `chefes.py ouvir ' + g + ' ' + k + '`)' if hab and g else '')}")
    L.append(f"  o que deixa: {_partes_diz(k) if s('partes') else '?'}"); L.append('  o jeito de matar muda o que sobra: ' + ('; '.join(f"{j}, {C.JEITO[j]['diz']}" for j in C.JEITO if __import__('caderno').sabe(p, f'comb/jeito-{j}')) or '?'))
    L.append(f"  as peças dele juntas: duas, {C.CONJUNTO[k][0] if s('par') else '?'}; três, {C.CONJUNTO[k][1] if s('trio') else '?'}")
    if r['estado'] in ('vivo', 'curado') and s('motivo'): n, m, b, _ = FE['COISA'][k]; L.append(f"  a coisa que falta: {n} ({', '.join(f'{q} de {_bem(x)}' for x, q in m.items())}; {b} blocos de bancada): " + ('pronta' if _coisa(E, pid, k) else f'`chefes.py coisa {k}`'))
    nn = numero(E, pid, k)
    if r['estado'] == 'vivo': L.append('  enganar: ' + (f'Astúcia contra {nn("enganar")}' + (' (já deixou o que tinha de deixar)' if r.get('deixou') else '') if s('medo') else '?') + ' · curar: ' + (f"{FE['COISA'][k][3]} contra {nn('curar')}, com a coisa" if s('motivo') else '?') + (f' · aliar: Empatia contra {nn("aliar")}' if r.get('rancor') else ''))
    elif r['estado'] == 'curado' and k != 'mestre-ontem': L.append(f"  aliar: Empatia contra {nn('aliar')}; o trato: {F_['aliar'][0]}")
    elif r['estado'] == 'aliado': L.append(f"  o trato: {F_['aliar'][0]}; em troca: {F_['aliar'][1]}" + (f"; o próximo vence no Dia {r['trato']['ate']} (`chefes.py paga {k}`)" if FE['FIM_NUM'][k]['trato'] and r.get('trato') else ''))
    if r.get('premio') and r['estado'] == 'vivo': L.append(f"  dão {r['premio']} de prata por ele em {E['lugares'][_vila(E, r['lugar'])]['nome']}")
    if r.get('preso'): L.append(f"  está preso, na sua mão, até o Dia {r['preso']['ate']}: `rematar`, `curar`, `aliar` ou `soltar`")
    return '\n'.join(L)


def lista(E, pid):
    p = E['gente'][pid]; L = [f"- {_cap(nome(k))} (`{k}`): {_estado(k, reg(E, k))}" for k in NOMES if _sabe_pag(p, k) and reg(E, k)]
    c = [_carcaca_diz(E, k, x) for k, x in (_o(E).get('feras/carcaca') or {}).items() if x['ate'] > _agora(E)]; P = _m(p, 'partes')
    return '\n'.join(['Os que têm nome:'] + (L or ['- ? (de nenhum se sabe o nome ainda)']) + c + (['Guardado: ' + ', '.join(f'{q} de {_nome_mat(b)}' for b, q in P.items())] if P else []))


def _nome_mat(b): m, _, c = b.partition(':'); return (MATERIAL.get(m) or {}).get('nome', m) + (f' {T.CATS[int(c)]}' if c.isdigit() else '')
def _coisa(E, pid, k): x = _m(E['gente'][pid], 'coisa').get(k); return bool(x) and x['dia'] <= _dia(E)


def numero(E, pid, k):
    """o número de cada fim: o da categoria, menos as páginas a mais, menos o preso, mais o rancor"""
    p = E['gente'][pid]; r = reg(E, k); tem = {x for x in ('habito', 'medo', 'motivo', 'partes') if _sabe_pag(p, k, x)}; pede = dict(enganar={'medo'}, curar={'motivo'}, aliar=set())
    return lambda que: C.NUMERO[cat(k)] - C.PAGINA_MENOS * len(tem - pede[que]) - (C.PRESO_MENOS if r.get('preso') else 0) + (C.RANCOR if r.get('rancor') else 0)


def _pode(E, k, estados=('vivo',)):
    r = reg(E, k)
    if r['estado'] not in estados: sys.exit(f"{_cap(nome(k))} {dict(vivo='anda por ali, e não deve nada a você', morto='está morto', enganado='foi-se, e ainda não voltou', curado='já não é inimigo de ninguém', aliado='já é seu aliado')[r['estado']]}. Nada mudou.")
    if not r.get('acorda'): sys.exit('não há rastro nenhum dele. Nada mudou.')
    return r


def seguir(E, pid, k):
    import teste, caca
    r = _pode(E, k); p = E['gente'][pid]
    if _sabe_pag(p, k, 'habito'): sys.exit(f"o hábito {_st().de_nome(nome(k))} já está no seu caderno. Nada mudou.")
    t = _vai(E, pid, r['lugar']); _bloco(E, pid, 1, f"{p['nome']} segue um rastro {_st().em(E, r['lugar'])}", uso='caça'); x = teste.rola(E, f"seguir {nome(k)}", 'Percepção', C.RASTRO[cat(k)], mais=caca.mao(p), quem=pid)
    ef = [_marca(pid, 'segue', dict(_m(E['gente'][pid], 'segue'), **{k: _dia(E)}))] + (_pag(E, pid, k, 'habito') if x['passou'] else []); _aplica(E, ef, f"{p['nome']} seguiu {nome(k)}", onde=r['lugar'], quem=[pid]); t += teste.diz(E, x)
    if x['passou']: return t + f"\nEscrito no caderno: {ficha(k)['habito']}."
    if x['contra'] - x['total'] >= C.ATACA: return t + f"\nEle o achou primeiro.\n" + enfrentar(E, pid, k, surpresa='A', aqui=True)
    return t + '\nO rastro some.'


def ouvir(E, pid, quem_, k):
    """o porquê dele, da boca de quem vive perto: pede o hábito escrito, e que a pessoa não odeie quem pergunta. Um bloco, sem dado"""
    import gente
    p = _st().presente(E, pid, 'conversar'); q = E['gente'].get(quem_) or sys.exit(_st().falta_pessoa(quem_))
    if not _sabe_pag(p, k, 'habito'): sys.exit('sem saber o que ele faz, não há pergunta que se entenda: antes, `chefes.py seguir ' + k + '`. Nada mudou.')
    if q['lugar'] != p['lugar'] or q['estado'] != 'vivo': sys.exit(f"{q['nome']} não está aqui. Nada mudou.")
    if quem_ != _gente_de(E, k, 'vivo'): return f"{q['nome']} não sabe por que ele está ali. Quem sabe um pedaço é outra pessoa: `chefes.py chefe {k}`."
    v = gente.opiniao(E, quem_, pid)[0]; _bloco(E, pid, 1, f"{p['nome']} ouve {q['nome']}", esforco='nada', tipo='esperar')
    if v < 0: return f"{q['nome']} olha para a porta, e não diz nada a você."
    _aplica(E, _pag(E, pid, k, 'motivo'), f"{q['nome']} contou o que sabe", onde=p['lugar'], quem=[pid, quem_]); return f"{q['nome']} demora, e conta. Escrito no caderno: {ficha(k)['motivo']}."


def coisa(E, pid, k, de=None):
    """a coisa que o fim dele pede: obra de bancada que não vira item. O ferreiro a faz; quem não forja paga a matéria três vezes a quem forja"""
    import oficio, teste, math
    st = _st(); p = st.presente(E, pid, 'trabalhar na bancada'); r = _pode(E, k, ('vivo', 'curado')); lid = p['lugar']; n, mat, blocos, _ = FE['COISA'][k]
    if not _sabe_pag(p, k, 'motivo'): sys.exit('sem saber por que ele está ali, não se sabe o que fazer para ele. Nada mudou.')
    if _m(p, 'coisa').get(k): sys.exit(f'{n} já está ' + ('com você' if _coisa(E, pid, k) else 'na bancada, por acabar') + '. Nada mudou.')
    q = pid if not de else de
    if q not in E['gente']: sys.exit(st.falta_pessoa(q))
    if q != pid and (E['gente'][q]['lugar'] != lid or oficio.mao(E['gente'][q]) < C.ENCOMENDA_MAO): sys.exit(f"{E['gente'][q]['nome']} não serve: é preciso um ferreiro daqui com mão {T.MAESTRIAS[C.ENCOMENDA_MAO]} ou melhor. Nada mudou.")
    if q == pid and oficio.mao(p) < 1: sys.exit(f'{n} é obra de ferreiro: encomende, com `de=` um ferreiro daqui, por {C.ENCOMENDA_VEZES} vezes a matéria. Nada mudou.')
    if oficio.banca_dele(E, pid, lid) is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem oficina. Nada mudou.")
    vez = 1 if q == pid else C.ENCOMENDA_VEZES; pede = {b: a * vez for b, a in mat.items()}; falta = [f'{a} de {_bem(b)}' for b, a in pede.items() if (p.get('carga') or {}).get(b, 0) < a]
    if falta: sys.exit(f"{_cap(n)} pede {', '.join(f'{a} de {_bem(b)}' for b, a in pede.items())}; faltam na sua carga {', '.join(falta)}. Nada mudou.")
    if q == pid: _bloco(E, pid, blocos, f"{p['nome']} trabalha em {n}", esforco='pesado', uso=('bancada', 'forja'), tipo='trabalhar')
    x = teste.rola(E, n, 'Força', C.NUMERO[cat(k)] - C.COISA_MENOS, mais=oficio.mao(E['gente'][q]), quem=q); ok = x['passou']; p = E['gente'][pid]
    ef = [['pessoa', pid, f'carga.{b}', 'soma', -(a if ok else math.ceil(a / 2))] for b, a in pede.items()] + ([_marca(pid, 'coisa', dict(_m(p, 'coisa'), **{k: dict(dia=_dia(E) + (0 if q == pid else math.ceil(blocos / 2)))}))] if ok else [])
    _aplica(E, ef, f"{E['gente'][q]['nome']} fez {n}" if ok else f"{n} não deu certo", onde=lid, quem=[pid]); t = teste.diz(E, x)
    return t + (f'\n{_cap(n)} está ' + ('pronta para levar.' if q == pid else f"encomendada: fica pronta no Dia {_m(E['gente'][pid], 'coisa')[k]['dia']}.") if ok else '\nNão deu: metade da matéria se perdeu.')


def _dada_ef(E, k, pid, ja=()):
    """o que ele deixa de si a quem não o matou: uma parte DADA (sem o defeito da essência)"""
    x = FE['FIM_NUM'][k]['dada']; mat = C.BADALO[0] if x == 'badalo' else next(m for p, m, _, _ in C.DEIXA[k][0] if p == x); return _guarda_ef(E, pid, mat, cat(k), 1, dada=True, ja=ja)
def _dada_diz(k): x = FE['FIM_NUM'][k]['dada']; return C.BADALO[1] if x == 'badalo' else next(n for p, _, n, _ in C.DEIXA[k][0] if p == x)


def fim(E, pid, k, que):
    """enganar, curar, aliar: um teste, com o número à vista. O que falha gasta a coisa e espera dez dias; por oito ou mais, ele ataca"""
    import gente, nucleos, teste
    st = _st(); p = E['gente'][pid]; r = _pode(E, k, dict(enganar=('vivo',), curar=('vivo',), aliar=('curado', 'vivo'))[que]); N = FE['FIM_NUM'][k]; F_ = FE['FIM'][k]; hoje = _dia(E); lid = r['lugar']
    if que == 'enganar' and not _sabe_pag(p, k, 'medo'): sys.exit('ninguém engana o que não sabe o que teme: a página do medo dele ainda é "?". Nada mudou.')
    if que == 'curar' and not _sabe_pag(p, k, 'motivo'): sys.exit('ninguém cura o que não sabe o que dói: o porquê dele ainda é "?". Nada mudou.')
    if que == 'curar' and not _coisa(E, pid, k): sys.exit(f"falta a coisa: {FE['COISA'][k][0]} (`chefes.py coisa {k}`). Nada mudou.")
    if que == 'aliar' and r['estado'] == 'vivo' and not r.get('rancor') and not r.get('preso'): sys.exit('só o que foi curado, ou o que foi enganado e voltou, ouve uma proposta. Nada mudou.')
    if que == 'aliar' and k == 'mestre-ontem' and r['estado'] == 'curado': sys.exit('a noite acabou, e ele com ela: não há mais ninguém ali. Nada mudou.')
    if _m(p, 'tenta').get(k, 0) > hoje: sys.exit(f"ele está de sobreaviso: de novo, só no Dia {_m(p, 'tenta')[k]}. Nada mudou.")
    gasta = N['eng'][2] if que == 'enganar' else {}; falta = [f'{a} de {_bem(b)}' for b, a in gasta.items() if (p.get('carga') or {}).get(b, 0) < a]
    if falta: sys.exit(f"para isso leva-se {', '.join(f'{a} de {_bem(b)}' for b, a in gasta.items())}; faltam {', '.join(falta)}. Nada mudou.")
    n = numero(E, pid, k)(que); t = '' if r.get('preso') else _vai(E, pid, lid); r.get('preso') or _bloco(E, pid, 1, f"{p['nome']} chega perto {st.de_nome(nome(k))}"); p = E['gente'][pid]
    x = teste.rola(E, f'{que} {nome(k)}', dict(enganar='Astúcia', curar=FE['COISA'][k][3], aliar='Empatia')[que], n, quem=pid); t += teste.diz(E, x); ef = [['pessoa', pid, f'carga.{b}', 'soma', -a] for b, a in gasta.items()]
    if que == 'curar': ef.append(_marca(pid, 'coisa', {a: b for a, b in _m(p, 'coisa').items() if a != k} or None))
    if not x['passou']:
        ef += [_marca(pid, 'tenta', dict(_m(p, 'tenta'), **{k: hoje + C.ESPERA}))] + (_reg_ef(E, k, preso=None) if r.get('preso') else []); _aplica(E, ef, f"{p['nome']} tentou {que} {nome(k)}, e não deu", onde=lid, quem=[pid])
        if x['contra'] - x['total'] >= C.ATACA: return t + '\nEle vem para cima.\n' + enfrentar(E, pid, k, surpresa='A', aqui=True)
        return t + f'\nNão deu. Ele fica de sobreaviso até o Dia {hoje + C.ESPERA}.' + (' A coisa se gastou.' if que == 'curar' else '')
    novo = dict(enganar='enganado', curar='curado', aliar='aliado')[que]; ef += _reg_ef(E, k, estado=novo, dia=hoje, preso=None, rancor=1 if que == 'enganar' else None); vivo = _gente_de(E, k, 'vivo')
    if que == 'enganar':
        dias, parte, _, vs = N['eng']; ef += _reg_ef(E, k, volta=hoje + dias, la=[_agora(E)]) + _ninho_ef(E, k, pid) + _verbos(E, k, vs, dias, ef); texto = F_['enganar']
        if parte and not r.get('deixou'): ef += _guarda_ef(E, pid, next(m for q, m, _, _ in C.DEIXA[k][0] if q == parte), cat(k), 1, ja=ef) + _reg_ef(E, k, deixou=1)      # uma vez só: quem é enganado de novo não deixa mais nada
        elif parte: texto = F_['de_novo']
    elif que == 'curar':
        ef += _dada_ef(E, k, pid, ef) + _ninho_ef(E, k, pid) + _verbos(E, k, N['cura'], None, ef) + _reg_ef(E, k, premio=None); texto = F_['curar']; q = int(((E['lugares'][lid].get('fera_bucho') or {}).get('metal:0', 0)) // 2) if k == 'come-ferro' else 0
        if q: ef += [['lugar', lid, 'fera_bucho.metal:0', 'soma', -q], ['pessoa', pid, 'carga.metal:0', 'soma', q]]
        if vivo: ef += gente.lembra(E, vivo, pid, f'curou {nome(k)}', C.VIVO_ABRE // 2) * 2
    else: ef += _reg_ef(E, k, trato=dict(ate=hoje + C.TRATO_DIAS, faltas=0, com=pid), deu=hoje) + _verbos(E, k, N['favor'], 'favor', ef); texto = f"O trato: {F_['aliar'][0]}. Em troca: {F_['aliar'][1]}"
    ef += nucleos.desperta_ef(E, 'chefe/' + k, FE['DESPERTA_CHEFE'][novo][cat(k) > 3]); _aplica(E, ef, f"{p['nome']} conseguiu: {que} {nome(k)}", onde=lid, quem=[pid])
    return t + '\n' + _cap(texto) + '.' + (f' Fica com você: {_dada_diz(k)}, dada, e não tirada.' if que == 'curar' else '')


def enfrentar(E, pid, k, com=(), correia=False, surpresa=None, aqui=False):
    """a luta contra ele: monta o cenário como o duelo e abre pelo ato. Na luta marcada, o sal, o ferro, a madeira e as armas de reserva da carga vão junto"""
    import ato
    st = _st(); r = _pode(E, k, ('vivo', 'enganado', 'curado', 'aliado')); lid = r['lugar']; com = [c for c in com if c != pid]
    if r['estado'] == 'enganado': sys.exit(f'{_cap(nome(k))} não está ali: foi-se por um tempo. Nada mudou.')
    if r.get('preso'): sys.exit(f'ele está caído e preso: `chefes.py rematar {k}`. Nada mudou.')
    for c in com:
        if (E['gente'].get(c) or sys.exit(st.falta_pessoa(c))).get('lugar') != E['gente'][pid]['lugar'] or E['gente'][c]['estado'] != 'vivo': sys.exit(f"{E['gente'][c]['nome']} não está com você. Nada mudou.")
    A = [pid] + list(com); ef = []
    if correia:
        for i in A:
            if (E['gente'][i].get('carga') or {}).get('couro:0', 0) < 1: sys.exit(f"{E['gente'][i]['nome']} não tem 1 de {_bem('couro:0')} para a correia. Nada mudou.")
            ef.append(['pessoa', i, 'carga.couro:0', 'soma', -1])
    st.sem_luta(E); t = '' if aqui else _vai(E, pid, lid, com); _aplica(E, ef, 'a correia no pulso', onde=lid, quem=A); l = E['lugares'][lid]
    B = [dict(bicho=ficha(k)['corpo'], nome=nome(k), chefe_var=k, **({'nivel': r['nivel']} if r.get('nivel') else {}))] + [dict(bicho=e, nome=n, cat=c) for e, n, c in lacaios(k)]
    return t + _abre(E, pid, A, B, lid, f'chefe_{k}', dict(chefe=k, correia=A if correia else []), surpresa, f"{_cap(nome(k))}, {st.em(E, lid)}." + (' Ele viu você primeiro.' if surpresa else ''))


def _abre(E, pid, A, B, lid, nm, mais, surpresa, cab):
    import ato
    st = _st(); arq = f"{nm}_d{_dia(E)}b{E['relogio']['bloco']}.json"; d = os.path.join(st.pasta(), 'lutas'); os.makedirs(d, exist_ok=True); cena = os.path.join(d, arq.replace('.json', '_cena.json')); m = E['lugares'][lid].get('tipo') == 'masmorra'
    c = dict(inicio='perto', lugar={}, surpresa=surpresa, tempo=[], luz=True if m else None, A=[dict(id=i, **({'controla': True} if i == pid else {})) for i in A], B=B, ermo=lid if E['lugares'][lid].get('tipo') == 'ermo' else None, masmorra=lid if m else None, chefe_onde=lid, **mais)
    json.dump(c, open(cena, 'w', encoding='utf-8'), ensure_ascii=False); t = ato.luta_nova(E, cena, arq); return f"{cab}\n\n{t}\n\nSiga com `python3 ato.py luta roda {arq} \"{E['gente'][pid]['nome']}: ORDEM\"`."


def tirar(E, pid, parte, k=None, com=None, sal=False):
    """uma parte do corpo, 1 bloco; quem ajuda, com mão 2 ou mais, tira outra no mesmo bloco. O que falha vira matéria comum. No ermo, o cheiro chama"""
    import caca, oficio
    st = _st(); p = E['gente'][pid]; c = {a: b for a, b in (_o(E).get('feras/carcaca') or {}).items() if b['ate'] > _agora(E)}; k = k or next(iter(c), None)
    if k not in c: sys.exit('não há corpo nenhum de que tirar. Nada mudou.')
    x = c[k]; lid = x['lid']
    if x.get('vem'): sys.exit(f"há {x['vem'][1]} de {(st.especie(x['vem'][0]) or {}).get('nome', x['vem'][0])} em volta do corpo: `chefes.py enfrentar carcaça`, ou `chefes.py soltar carcaça` e perder o que falta. Nada mudou.")
    pt = {'tendao': 'tendão', 'pele': 'couro', 'garra': 'presa', 'bico': 'presa'}.get(parte, parte); ha = [a for a, q in x['partes'].items() if q]
    if pt not in ha: sys.exit(f"do corpo ainda se tira: {', '.join(ha) or 'nada'} (veio \"{parte}\"). Nada mudou.")
    if com and ((E['gente'].get(com) or sys.exit(st.falta_pessoa(com)))['estado'] != 'vivo' or E['gente'][com]['lugar'] != p['lugar'] and com not in x['la'][1]): sys.exit(f"{E['gente'][com]['nome']} não está com você. Nada mudou.")
    if not (x['la'][0] == _agora(E) and pid in x['la'][1]) and not _junto(E, pid, lid):
        t = _vai(E, pid, lid)
        if x['ate'] <= _agora(E): return _grava(E, t + 'Quando chegou, os bichos já tinham acabado com ele.')
    else: t = ''
    if sal:
        if (E['gente'][pid].get('carga') or {}).get('sal', 0) < C.CARCACA_SAL or x.get('sal'): sys.exit(f"o corpo pede {C.CARCACA_SAL} de sal na sua carga, uma vez só. Nada mudou.")
        x = dict(x, sal=True, ate=x['ate'] + C.CARCACA_LONGA - C.CARCACA); _aplica(E, [['pessoa', pid, 'carga.sal', 'soma', -C.CARCACA_SAL], _poe('feras/carcaca', dict(c, **{k: x}))], 'sal no corpo', onde=lid, quem=[pid])
    _bloco(E, pid, 1, f"{p['nome']} abre o corpo {st.de_nome(nome(k))}", com=[com] if com else (), uso='caça'); mao = lambda i: oficio.mao(E['gente'][i]) if k in C.CORPO_FORJA else max(caca.mao(E['gente'][i], 'couro'), caca.mao(E['gente'][i])); rs = st.sorte(E, f'feras|tira|{k}'); ef = []; vez = [(pid, pt)]; out = []
    if com and mao(com) >= C.AJUDA_MAO and (o := next((a for a in ha if a != pt), None)): vez.append((com, o))
    P = dict(x['partes'])
    for i, a in vez:
        q = P.pop(a); ch = C.TIRA[max(0, min(8, int(mao(i))))]; bom = sum(rs.randrange(100) < ch for _ in range(q)); _, mat, nm, _ = next(y for y in C.DEIXA[k][0] if y[0] == a)
        if bom: ef += _guarda_ef(E, pid, mat, cat(k), bom, ja=ef)
        if q - bom: b = f"{C.PARTES[a]['base']}:{C.ESTRAGOU_CAT}"; ef.append(['pessoa', pid, f'carga.{b}', 'soma', C.ESTRAGOU * (q - bom)])
        out.append(f"{E['gente'][i]['nome']} ({ch}%): " + (f'{bom} de {nm}' if bom else '') + (' e ' if bom and q > bom else '') + (f"o resto rasga, e vira {C.ESTRAGOU * (q - bom)} de {_bem(b)}" if q > bom else ''))
    x = dict(x, partes=P, la=[_agora(E), x['la'][1] if pid in x['la'][1] else [pid]]); vem = None
    if P and E['lugares'][lid].get('tipo') == 'ermo' and rs.random() < C.BICHO_VEM:
        L = [(e, q) for e, q in sorted(caca.bichos_de(E, lid).items()) if (st.especie(e) or {}).get('cat', 0) <= 2 and not (st.especie(e) or {}).get('chefe') and __import__('tabelas_caca').indole(e)[0] >= .5]
        if L: e, q = rs.choice(L); vem = [e, min(q, 1 + rs.randrange(3))]; x['vem'] = vem
    ef += _pag(E, pid, k, 'partes'); ef.append(_poe('feras/carcaca', {**{a: b for a, b in c.items() if a != k}, **({k: x} if P else {})})); _aplica(E, ef, f"{p['nome']} tirou {_e(next(y[2] for y in C.DEIXA[k][0] if y[0] == a) for _, a in vez)}", onde=lid, quem=[pid], tipo='despojo')
    return t + '\n'.join(out) + (f"\nO cheiro chamou: {st.tantos(vem[1], (st.especie(vem[0]) or {}).get('nome', vem[0]), (st.especie(vem[0]) or {}).get('plural', vem[0] + 's'))} em volta. `chefes.py enfrentar carcaça` ou `chefes.py soltar carcaça`." if vem else '\n' + _carcaca_diz(E, k, x) if P else '\nDo corpo não há mais o que tirar.')


def rematar(E, pid, k):
    """o que caiu preso morre sem rasgo: as três partes inteiras, sem apuro"""
    import bichos
    r = reg(E, k)
    if not r.get('preso'): sys.exit('ele não está preso na sua mão. Nada mudou.')
    lid = r['preso']['lid']; l = E['lugares'][lid]; corpo = ficha(k)['corpo']; campo = 'vagantes' if l.get('tipo') == 'masmorra' else 'bichos'; u = dict(_o(E).get('feras/ult') or {}); u[nome(k)] = dict(u.get(nome(k)) or {}, jeito='captura', chefe=k, partes=_partes(k, 'captura')); _aplica(E, [_poe('feras/ult', u)], '(segredo do Mestre) o preso', onde=lid)
    bens = bichos.despojo(corpo, _st().sorte(E, f'feras|corpo|{lid}|rem'), cat=cat(k))[0] if _st().especie(corpo) else {}; ef = [['pessoa', pid, f'carga.{b}', 'soma', q] for b, q in bens.items() if q] + bichos.despojo_mais(E, [dict(especie=corpo, cat=cat(k), nome=nome(k), chefe=k)], [pid], lid, 'toca')
    if k in FE['CHEFE_SOLTO'] and (l.get(campo) or {}).get(corpo, 0) >= 1: ef.append(['lugar', lid, f'{campo}.{corpo}', 'soma', -1])
    _aplica(E, ef, f"{E['gente'][pid]['nome']} acabou com {nome(k)}, que estava preso", onde=lid, quem=[pid], tipo='despojo'); return _carcaca_diz(E, k, _o(E)['feras/carcaca'][k])


def soltar(E, pid, k):
    if k in ('carcaça', 'carcaca'):
        c = _o(E).get('feras/carcaca') or {}; x = next((a for a in c if c[a].get('vem')), None) or sys.exit('não há corpo a largar. Nada mudou.'); _aplica(E, [_poe('feras/carcaca', {a: b for a, b in c.items() if a != x})], 'o corpo ficou para os bichos', onde=c[x]['lid'], quem=[pid]); return 'Você recua, e eles comem.'
    r = reg(E, k)
    if r.get('preso'): _aplica(E, _reg_ef(E, k, preso=None), f"{E['gente'][pid]['nome']} soltou {nome(k)}", onde=r['lugar'], quem=[pid]); return f"{_cap(nome(k))} se levanta, olha, e vai."
    if r.get('estado') == 'aliado': _aplica(E, _reg_ef(E, k, estado='curado', trato=None) + _desfaz_favor(E, k), f"{E['gente'][pid]['nome']} desfez o trato com {nome(k)}", onde=r['lugar'], quem=[pid]); return 'O trato acabou, sem dívida.'
    sys.exit('ele não está na sua mão. Nada mudou.')


def paga(E, pid, k, iid=None):
    st = _st(); r = reg(E, k); t = FE['FIM_NUM'][k]['trato']; p = E['gente'][pid]
    if r.get('estado') != 'aliado': sys.exit('não há trato com ele. Nada mudou.')
    if not t: return f"O trato com ele é de palavra: {FE['FIM'][k]['aliar'][0]}. Não se paga em bem."
    b, n = t; ate = max(r['trato']['ate'], _dia(E)) + C.TRATO_DIAS
    if ate - _dia(E) > 3 * C.TRATO_DIAS: sys.exit('ele já tem o bastante adiantado. Nada mudou.')
    if b == 'peça':
        it = E['itens']['itens'].get(iid) or sys.exit('diga qual peça: `chefes.py paga ' + k + ' ITEM`, Incomum ou melhor, sua e fora de uso. Nada mudou.')
        if it.get('dono') != pid or it.get('uso') or it['cat'] < 1 or it['tipo'] not in ('arma', 'armadura', 'escudo', 'foco'): sys.exit(f"{it['nome']} não serve: pede-se peça sua, Incomum ou melhor, fora de uso. Nada mudou.")
        ef = [['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', r['lugar']], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: dada a quem forra o ninho com o que brilha"]]
    else:
        if (p.get('carga') or {}).get(b, 0) < n: sys.exit(f"o trato do mês é {n} de {_bem(b)}, e você não os tem na carga. Nada mudou.")
        ef = [['pessoa', pid, f'carga.{b}', 'soma', -n]]
    _aplica(E, ef + _reg_ef(E, k, trato=dict(r['trato'], ate=ate, faltas=0)), f"{p['nome']} pagou o trato", onde=p['lugar'], quem=[pid]); return f"Pago. O próximo vence no Dia {ate}."


# ---------- a oficina: o sangue, a casa certa de cada parte, a parte dada ----------
def _tira_parte_ef(E, pid, mat, ct, n=1):
    """gasta uma parte, venha da carga ou da conta das partes (None se não há)"""
    b = f'{mat}:{ct}'; p = E['gente'][pid]; P = _m(p, 'partes')
    if (p.get('carga') or {}).get(b, 0) >= n: return [['pessoa', pid, f'carga.{b}', 'soma', -n]]
    return [_marca(pid, 'partes', {a: q - (n if a == b else 0) for a, q in P.items() if q - (n if a == b else 0) > 0} or None)] if P.get(b, 0) >= n else None


def tempera(E, pid, k, sal=False):
    """o frasco vai à água da têmpera: a próxima peça de metal que ele terminar nasce com a liga do sangue e conta no conjunto"""
    x = next((y for y in C.DEIXA[k][0] if y[0] == 'sangue'), None) or sys.exit('dele não se tira sangue. Nada mudou.'); p = E['gente'][pid]; ef = _tira_parte_ef(E, pid, x[1], cat(k))
    if ef is None: sys.exit(f'você não tem {x[2]}. Nada mudou.')
    if _m(p, 'sangue').get('ate', 0) >= _dia(E): sys.exit('a têmpera já espera um sangue. Nada mudou.')
    if sal and (p.get('carga') or {}).get('sal', 0) < 1: sys.exit('falta 1 de sal na carga. Nada mudou.')
    ate = _dia(E) + (C.SANGUE_SAL if sal else C.SANGUE_DIAS); _aplica(E, ef + ([['pessoa', pid, 'carga.sal', 'soma', -1]] if sal else []) + [_marca(pid, 'sangue', dict(k=k, ess=x[3], ate=ate))], f"{p['nome']} guardou {x[2]} para a têmpera", onde=_st().onde(E, pid), quem=[pid])
    return f'{_cap(x[2])} espera a próxima peça de metal da sua mão, até o Dia {ate}.'


def _parte_da_obra(o): m = o.get('materia_de') or o.get('materia_nome'); return MATERIAL.get(str(m).partition(':')[0]) if m else None


@G.em('obra.recusa', 45)
def _obra_recusa(E, pid, o):
    x = _parte_da_obra(o); pc = o.get('peca') if isinstance(o.get('peca'), dict) else o      # a obra guarda a peça em o['peca'], e em o['tipo'] o que se faz na bancada (forjar, leva, gravar...)
    if not x or o.get('tipo') == 'conserto' or x['parte'] == 'badalo' or not pc.get('tipo'): return None
    casa = C.PARTES[x['parte']]['obra']
    if casa == 'têmpera': return f"{x['nome']} não se bate: tempera (`chefes.py tempera {x['k']}`)"
    fam = pc.get('familia') or pc.get('forma'); ok = any(t == pc['tipo'] and (not f or fam in f) for t, f in casa)
    return None if ok else f"{x['nome']} é {C.PARTES[x['parte']]['diz']}: faz " + ', '.join(t + (f" ({', '.join(f)})" if f else '') for t, f in casa) + ', e não isto'


@G.em('obra.nasce', 45)
def _obra_nasce(E, pid, o, it):
    p = E['gente'].get(pid) or {}; x = MATERIAL.get(str(it.get('materia_de') or '').partition(':')[0]) or _parte_da_obra(o)
    if x: 
        it.setdefault('materia_de', next(m for m, y in MATERIAL.items() if y is x)); it.setdefault('conjunto', x['k'])
        if _m(p, 'dadas').get(it['materia_de']): it.setdefault('dada', True)
    s = _m(p, 'sangue')
    if s.get('ate', 0) >= _dia(E) and _de_metal(it) and not it.get('liga'): it.setdefault('liga', 'sangue-' + s['k']); it.setdefault('liga_de', [s['ess']]); it.setdefault('conjunto', s['k'])


def _de_metal(it): return it.get('tipo') == 'escudo' or it.get('tipo') == 'arma' and _metalica(it) or it.get('tipo') == 'armadura' and it.get('material') in ('malha', 'placa')


@G.em('obra.fechou', 45)
def _obra_fechou(E, pid, iid, o):
    p = E['gente'].get(pid) or {}; ef = []; out = []; it = E['itens']['itens'].get(iid) or {}
    if it.get('liga', '').startswith('sangue-') and not o.get('liga_segue') and _m(p, 'sangue').get('k') == it['liga'][7:]: ef.append(_marca(pid, 'sangue', None)); out.append(f"O sangue {_st().de_nome(nome(it['conjunto']))} entrou na têmpera: ela conta no conjunto dele.")
    if it.get('dada') and not o.get('materia_segue'): d = _m(p, 'dadas'); m = it['materia_de']; ef.append(_marca(pid, 'dadas', {a: q - (a == m) for a, q in d.items() if q - (a == m) > 0} or None)); out.append('Foi dada, e não tirada: a essência dela não cobra nada.')
    _aplica(E, ef, 'a obra e o que era dele', onde=p.get('lugar'), quem=[pid]); return out


@G.em('obra.fechou', 55)      # depois de tudo o que devolve matéria da obra perdida: o recobro e a Têmpera Certa (o motor) e a ferramenta de hidra (nucleos.py, 50), que se somam em o['volta']
def _hora_perdida(E, pid, iid, o):
    """o trio de Mestre Ontem guarda só o que se perdeu mesmo: o que entrou na obra, menos o que já voltou"""
    p = E['gente'].get(pid) or {}
    if o.get('fim') != 'perdeu' or not isinstance(o.get('materia'), dict) or conj_de(E, pid).get('mestre-ontem', 0) < 3 or _dia(E) - _m(p, 'ontem').get('trio', -9) < 7: return []
    v = o.get('volta') or {}; falta = {b: q - v.get(b, 0) for b, q in o['materia'].items() if q and q > v.get(b, 0)}
    if not falta: return []
    _aplica(E, [_marca(pid, 'perdeu', dict(bl=_agora(E), materia=falta))], 'a obra perdida que a hora ainda guarda', onde=p.get('lugar'), quem=[pid])
    return ['A hora ainda não assentou: `chefes.py ontem` desfaz o último bloco (volta a matéria que se perdeu: ' + ', '.join(f'{q:g} de {_bem(b)}' for b, q in falta.items()) + '; a última página do caderno se apaga).']


def ontem(E, pid):
    """o trio de Mestre Ontem: a obra perdida neste bloco se desfaz. A matéria volta, a hora não, e o que ele escreveu por último se apaga"""
    p = E['gente'][pid]; x = _m(p, 'perdeu')
    if not x or x['bl'] != _agora(E): sys.exit('não há nada a desfazer neste bloco. Nada mudou.')
    L = [(v.get('d') or 0, c) for c, v in ((p.get('marca') or {}).get('caderno') or {}).items() if v and not (c.startswith('chefe/') and '@' not in c)]; u = max(L)[1] if L else None; import caderno
    _aplica(E, [['pessoa', pid, f'carga.{b}', 'soma', q] for b, q in x['materia'].items()] + [_marca(pid, 'perdeu', None), _marca(pid, 'ontem', dict(_m(p, 'ontem'), trio=_dia(E)))] + (caderno.esquece(E, pid, u) if u else []), f"{p['nome']} desfez a última hora", onde=p['lugar'], quem=[pid]); return 'A matéria está outra vez na carga. Havia uma coisa que você sabia ontem, e hoje a página está em branco.'


def febre(E, pid, quem_):
    """o trio do Bolor: a doença de alguém passa para quem o veste, fica três dias calada, e some"""
    p = _st().presente(E, pid, 'pôr a mão na testa de alguém'); q = E['gente'].get(quem_) or sys.exit(_st().falta_pessoa(quem_)); f = _m(p, 'febre')
    if conj_de(E, pid).get('bolor', 0) < 3: sys.exit('as suas peças não fazem isso. Nada mudou.')
    if q['lugar'] != p['lugar'] or not (q.get('marca') or {}).get('u_doente'): sys.exit(f"{q['nome']} não está aqui, ou não está doente. Nada mudou.")
    if _dia(E) - f.get('dia', -9) < 7: sys.exit(f"só uma vez por semana: de novo no Dia {f['dia'] + 7}. Nada mudou.")
    import gente; _bloco(E, pid, 1, f"{p['nome']} põe a mão na testa de {q['nome']}", esforco='nada', tipo='esperar')
    _aplica(E, [['pessoa', quem_, 'marca.u_doente', 'poe', None], _marca(pid, 'febre', dict(dia=_dia(E), ate=_dia(E) + 3))] + gente.lembra(E, quem_, pid, 'tirou a febre de mim com a mão', 4), f"a febre largou {q['nome']}", onde=p['lugar'], quem=[pid, quem_]); return f"A febre larga {q['nome']} e entra em você, calada. Em três dias some."


@G.em('teste.rolou')
def _refaz(r, E):
    """o par de Mestre Ontem: uma vez por dia, o teste que falhou fora da luta se refaz; vale o segundo, mesmo pior"""
    pid = r.get('quem')
    if r.get('passou') or r.get('oculto') or r.get('atributo') == 'obra' or r.get('dom') or conj_de(E, pid).get('mestre-ontem', 0) < 2 or _m(E['gente'][pid], 'ontem').get('dia') == _dia(E) or _st().luta_aberta(E): return None
    import teste
    a, b = teste.d20x(), teste.d20x(); q = teste.d4s(len(r['d4'])) if r.get('d4') else []; n = dict(r, dados=[a, b], total=r['total'] - sum(map(sum, r['dados'])) - sum(r.get('d4') or ()) + sum(a) + sum(b) + sum(q), refeito=r['total'])
    if r.get('d4'): n['d4'] = q
    n['passou'] = n['total'] >= n['contra']; _aplica(E, [_marca(pid, 'ontem', dict(_m(E['gente'][pid], 'ontem'), dia=_dia(E)))], 'a hora se repetiu', onde=E['gente'][pid]['lugar'], quem=[pid]); return n


@G.em('peca.mostra', 45)
def _peca_mostra(E, it, pid):
    k = it.get('conjunto')
    if k not in NOMES: return []
    p = E['gente'].get(pid) or {}; n = conj_de(E, pid).get(k, 0) if pid in E['gente'] else 0
    return [f"é {_st().de_nome(nome(k))}: duas peças dele se procuram ({C.CONJUNTO[k][0] if _sabe_pag(p, k, 'par') else '?'}); três, {C.CONJUNTO[k][1] if _sabe_pag(p, k, 'trio') else '?'}" + (f" · em troca: {C.CONJUNTO[k][2]}" if _sabe_pag(p, k, 'par') else '') + (f' · você veste {n}' if n else '')]


def fogo(E, pid):
    """a forja onde os três do Rescaldo estão tem um fogo que não é comum (quem o pergunta é a saga da Mítica, área 4); e o aliado o empresta no inverno"""
    return conj_de(E, pid).get('rescaldo', 0) >= 3 and _m(E['gente'][pid], 'frio').get('dia', -9) < _dia(E) or reg(E, 'rescaldo').get('estado') == 'aliado' and _st().estacao(E) == 'inverno'
def sem_lenha(E, pid): return G.vale(E) and conj_de(E, pid).get('rescaldo', 0) >= 2 and _m(E['gente'][pid], 'frio').get('dia', -9) < _dia(E)      # o par: a panela dele não pede lenha, em casa ou no ermo (quem pergunta é cozinha.py)


@G.em('bloco')
def _bloco_quente(E, pid, esforco, dorme):
    """o par do Rescaldo: o frio do chão não cansa. No ermo, quem dorme no chão descansa como numa cama (a diferença entre a cama e o chão, do próprio motor)"""
    if dorme != 'chao' or not (_st().fora(E, pid) or (E['gente'][pid].get('marca') or {}).get('viagem')) or not sem_lenha(E, pid): return []
    import tabelas_mundo as M
    return [['pessoa', pid, 'sono', 'soma', M.SONO_CAMA - M.SONO_CHAO], ['pessoa', pid, 'cansaco', 'soma', M.CANSACO_CAMA - M.SONO_CHAO]]


def registra(E):
    """põe (ou tira) as partes dos quatorze na tabela dos materiais de nome, quando ela existe"""
    try: import tabelas_materiais as TM
    except ImportError: return
    M_ = getattr(TM, 'MATERIAL', None)
    if not isinstance(M_, dict): return
    if not G.vale(E): [M_.pop(m) for m in [m for m, x in M_.items() if isinstance(x, dict) and x.get('de') == 'chefe' and m in MATERIAL]]; return
    for m, x in MATERIAL.items(): M_.setdefault(m, material(m))


def material(m):
    """a parte na forma do contrato (seção 2, e a `parte de chefe` da área 1): o que a tabela dos materiais de nome espera de cada matéria"""
    import tabelas_essencias as TE
    x = MATERIAL[m]; e = TE.E[x['ess']]; s = C.SINAL_MAT[m]
    return dict(nome=x['nome'], base='metal' if x['parte'] == 'badalo' else C.PARTES[x['parte']]['base'], cat=cat(x['k']), essencia=x['ess'], segunda=None, visto=C.VISTO[x['parte']], sinal=s, defeito=e['defeito'], g=(), anula='a parte dada, e não tirada',
                trato=dict(k=x['ess'], t=e['trato'], a=C.TRATO['a'], b=C.TRATO['b']), vivo=False, onde=(), janela=None, de='chefe', chefe=x['k'], dono=None, lei={}, quer='quem caça os mesmos nomes', sabe=(), nega=(), preco=C.PRECO_VEZES,
                sobre=f"{C.PARTES[x['parte']]['diz'] if x['parte'] in C.PARTES else 'o que ele guardava'}, de quem tinha nome", grupo='parte', tira=None, so_ele=None, na_mao=None, rende='obra')


# ---------- as telas ----------
def mesa(E):
    if not G.vale(E): return []
    st = _st(); pid = st.eu(E); L = []
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    for k, x in (_o(E).get('feras/carcaca') or {}).items():
        if x['ate'] > _agora(E): L.append(f"- O corpo {st.de_nome(nome(k))}: {', '.join(x['partes'])}, por mais {st.tantos(x['ate'] - _agora(E), 'bloco', 'blocos')} (`chefes.py tirar PARTE`)")
    for k in NOMES:
        if reg(E, k).get('preso'): L.append(f"- {_cap(nome(k))}, preso até o Dia {reg(E, k)['preso']['ate']}: `chefes.py chefe {k}`")
    a = [k for k in NOMES if (r := reg(E, k)).get('acorda') and r['estado'] == 'vivo' and _dia(E) - r['acorda'] <= 7 and _sabe_pag(E['gente'][pid], k)]
    if a: L.append(f"- Fala-se de uma coisa que ninguém explica: `chefes.py chefe {a[-1]}`")
    return L[:3]


def so_mestre(E):
    if not G.vale(E): return []
    st = _st(); hoje = _dia(E); O = _o(E); L = []
    eu = st.eu(E); aqui = E['gente'][eu]['lugar'] if eu else None; perto = {st.onde(E, eu), *(E['lugares'][aqui].get('vizinhos') or [])} if aqui else set(); longe = []
    for k in NOMES:
        r = reg(E, k)
        if not r.get('acorda') or r['estado'] == 'morto': continue
        if r['lugar'] not in perto and aqui not in (E['lugares'][r['lugar']].get('vizinhos') or []) and r['estado'] in ('vivo', 'curado'): longe.append(f"{nome(k)}, {st.em(E, r['lugar'])}"); continue
        L.append(f"{nome(k)} ({k}, {r['estado']}): {st.em(E, r['lugar'])}; {r['motivo']}" + (f"; volta no Dia {r['volta']}" if r.get('volta') else '') + (f"; {FE['FIM'][k]['aliar'][1]}" if r['estado'] == 'aliado' else ''))
    if longe: L.append('acordados, longe daqui: ' + '; '.join(longe))
    q = next((x for x in O.get('feras/ordem') or [] if x[0] != 'núcleo'), None)
    if q: L.append(f"o próximo da fila: {q[1]}, do Dia {q[3]} em diante")
    if O.get('feras/vem'): L.append(f"chega no Dia {O['feras/vem'][2]}: {O['feras/vem'][0]}")
    for d, k, que in O.get('feras/depois') or []: L.append(f"Dia {d}: " + (f"a morte {st.de_nome(nome(k))} cobra" if que == 'matar' else f"quem vem no lugar {st.de_nome(nome(k))}: {FE['FIM'][k]['sucessor']}"))
    for x in (O.get('feras/efeitos') or [])[:6]: L.append(f"em curso, {st.em(E, x['lid'])}: {x['tipo']} {x['chave']}" + (f", até o Dia {x['ate']}" if x['ate'] else ', enquanto for aliado'))
    return L


def retomar(E):
    return [x[2:] for x in mesa(E)]


def mestre(E):
    st = _st(); L = ['SÓ O MESTRE'] + so_mestre(E) + ['a fila: ' + ', '.join(f'{x[1]} (Dia {x[3]})' for x in _o(E).get('feras/ordem') or [])]
    return '\n'.join(L)


USO = dict(chefes='chefes', chefe='chefe K', seguir='seguir K', ouvir='ouvir PESSOA K', coisa='coisa K [de=FERREIRO]', enganar='enganar K', curar='curar K', aliar='aliar K', enfrentar='enfrentar K [com=ID,ID] [correia]', tirar='tirar PARTE [de=K] [com=ID] [sal]', rematar='rematar K', soltar='soltar K', paga='paga K [ITEM]', tempera='tempera K [sal]', febre='febre PESSOA', ontem='ontem', mestre='mestre')


def main(a=None):
    a = list(sys.argv[1:] if a is None else a); st = _st()
    if not a or a[0] in ('ajuda', '-h', '--help'): print(__doc__); return
    c = a[0]
    if c not in USO: sys.exit(f'comando desconhecido: "{c}" (os que há: {", ".join(USO)})')
    E = st.carrega(); G.carrega()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    op = dict(x.split('=', 1) for x in a[1:] if '=' in x); r = [x for x in a[1:] if '=' not in x]; fl = [x for x in r if x in ('sal', 'correia')]; r = [x for x in r if x not in fl]; pid = op.pop('quem', None) or st.eu(E)
    if pid not in E['gente']: sys.exit(st.falta_pessoa(pid))
    vale = dict(coisa={'de'}, enfrentar={'com'}, tirar={'de', 'com'}); ruim = [x for x in op if x not in vale.get(c, ())] + [x for x in fl if (x == 'sal') != (c in ('tirar', 'tempera')) or (x == 'correia') != (c == 'enfrentar')]
    minimo = dict(chefes=0, ontem=0, mestre=0, ouvir=2).get(c, 1)
    if ruim or len(r) < minimo: sys.exit(f"{'não conheço ' + repr(ruim[0]) if ruim else 'falta dizer'}: `chefes.py {USO[c]}`. Nada mudou.")
    p = E['gente'][pid]
    if c == 'chefes': print(lista(E, pid)); return
    if c == 'chefe': print(ver(E, pid, _chave(E, p, ' '.join(r)))); return
    if c == 'mestre': print(mestre(E)); return
    if (t := G.primeiro('ato.tranca', E)): sys.exit(t)
    st.sem_luta(E); com = [x for x in (op.get('com') or '').split(',') if x]
    if c == 'seguir': t = seguir(E, pid, _chave(E, p, ' '.join(r)))
    elif c == 'ouvir': t = ouvir(E, pid, r[0], _chave(E, p, ' '.join(r[1:])))
    elif c == 'coisa': t = coisa(E, pid, _chave(E, p, ' '.join(r)), op.get('de'))
    elif c in ('enganar', 'curar', 'aliar'): t = fim(E, pid, _chave(E, p, ' '.join(r)), c)
    elif c == 'enfrentar' and r[0] in ('carcaça', 'carcaca'):
        x = next(((k, x) for k, x in (_o(E).get('feras/carcaca') or {}).items() if x.get('vem')), None) or sys.exit('não há bicho nenhum em volta de um corpo. Nada mudou.'); k, x = x; t = _abre(E, pid, [pid] + com, [dict(bicho=x['vem'][0], nome=f"{(st.especie(x['vem'][0]) or {}).get('nome', x['vem'][0])} {i + 1}") for i in range(x['vem'][1])], x['lid'], 'carcaca', dict(carcaca=k), None, 'Os bichos em volta do corpo.')
    elif c == 'enfrentar': t = enfrentar(E, pid, _chave(E, p, ' '.join(r)), com, 'correia' in fl)
    elif c == 'tirar': t = tirar(E, pid, ' '.join(r), _chave(E, p, op['de']) if op.get('de') else None, (com or [None])[0], 'sal' in fl)
    elif c == 'rematar': t = rematar(E, pid, _chave(E, p, ' '.join(r)))
    elif c == 'soltar': t = soltar(E, pid, r[0] if r[0] in ('carcaça', 'carcaca') else _chave(E, p, ' '.join(r)))
    elif c == 'paga': t = paga(E, pid, _chave(E, p, r[0]), r[1] if len(r) > 1 else None)
    elif c == 'tempera': t = tempera(E, pid, _chave(E, p, ' '.join(r)), 'sal' in fl)
    elif c == 'febre': t = febre(E, pid, r[0])
    elif c == 'ontem': t = ontem(E, pid)
    st.grava(E); print(t)


def _liga_caderno():
    import caderno
    caderno.soma_total('chefe', _paginas)
def _paginas(E): return sum(1 for k in NOMES if reg(E, k))
_liga_caderno()


if __name__ == '__main__': __import__('chefes').main()
