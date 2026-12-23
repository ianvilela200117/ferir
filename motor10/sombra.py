#!/usr/bin/env python3
"""sombra.py, MOTOR 10, A SOMBRA: A MASMORRA E O LADINO. Os números moram no tabelas_sombra.py.

  NA MASMORRA
    A BOCA DA ESCADA (`masmorra.py atacar passagem`): quem vai junto segura a boca até a ordem do jogador, e ele também, até dar a dele (na_boca). Só nessa luta: S['boca'].
    A RECUSA diz só o que o grupo sabe (ha_gente): no escuro, que há gente, nunca quantos.
    O GESTO ESCONDIDO (gesto, contorna): com o grupo na sala sem ser visto, dá para abrir, procurar, desarmar, pegar e contornar. Cada gesto é um teste de andar escondido
    com −4, e outro −4 por gesto que a sala já sentiu, a chance dita antes; falhou, quem mora ali acorda. Escondido, `pegar` leva um punhado por gesto, e não a sala.
"""
import json, os, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_sombra as TS
import estado, teste


def _MS(): import masmorra; return masmorra


def _meu(p):
    """o que a sombra guarda na pessoa (marca.sombra): {} em quem nunca mexeu nisto"""
    m = (p.get('marca') or {}).get('sombra') if isinstance(p, dict) and isinstance(p.get('marca'), dict) else None
    return m if isinstance(m, dict) else {}


def _guarda(pid, m, **novo): return ['pessoa', pid, 'marca.sombra', 'poe', {k: v for k, v in dict(m, **novo).items() if v}]


# ==================== 1. A BOCA DA ESCADA ====================
def na_boca(E, pid, R, inicio=None):
    """(o gancho do masmorra.atacar com `passagem`) A BOCA ESPERA: a luta que acabou de abrir na boca da escada começa com o grupo segurando o lugar, e quem comanda também, até a ordem
    dele. O `inicio=` que ele escreveu e a passagem não usa (ela começa sempre perto) vira aviso, em vez de sumir calado"""
    if R.get('fase') != 'luta': return R
    import luta
    S = json.load(open(R['luta'], encoding='utf-8')); era = luta.situacao(S); eu = E['gente'][pid]['nome']
    S['boca'] = True; S['ordens']['grupo'] = 'segurar'; S['ordens'].setdefault(eu, dict(acao='segurar', alvo=None)); luta.salva(S, R['luta'])
    aviso = f"A PASSAGEM MANDA: na boca a luta começa perto (o `inicio={inicio}` não vale com ela).\n" if inicio and inicio != 'perto' else ''
    R['texto'] = aviso + R['texto'].replace(era, luta.situacao(S), 1); return R


def _seguram(S):
    """os nomes de quem segura a boca agora (sem quem o jogador comanda)"""
    import luta
    return [f['nome'] for f in luta.de_pe(S, 'A') if not f.get('controla') and luta._ordem_de(S, f) == 'segurar'] if S.get('boca') else []


def diz_boca(S):
    """a linha da boca no quadro da luta: quem segura, e as palavras que soltam"""
    import luta
    eu = next((f for f in luta.de_pe(S, 'A') if f.get('controla')), None)
    if not S.get('boca') or S.get('fim') or not eu: return []
    outros = _seguram(S); minha = (S['ordens'].get(eu['nome']) or {}).get('acao') == 'segurar'; x = []
    if outros: x.append(f"{', '.join(outros)} segura{'m' if len(outros) > 1 else ''} o lugar até a sua ordem (`grupo: atacar` solta; `grupo: segurar` prende de novo, e não mexe em você)")
    if minha: x.append(f"{eu['nome']} segura e bate em quem chega (`{eu['nome']}: atacar` sai da boca)")
    return ['NA BOCA: ' + '; '.join(x) + '.'] if x else []


def apanha_na_boca(S, f):
    """(o gancho do luta._decide) quem segura a boca e está ao alcance deles sem alcançar ninguém FICA: a ordem é do jogador. A luta para e diz, uma vez por pessoa"""
    import luta
    ja = S.setdefault('boca_disse', [])
    if f['nome'] not in ja: ja.append(f['nome']); luta._para(S, f, f"{f['nome']} segura a boca e apanha de longe, sem alcançar ninguém (`grupo: atacar` solta)")
    return ('espera',)


def toma_o_lugar(S, f, a):
    """(o gancho do luta._troca) na boca, quem segura atrás deixa passar quem recua e toma o lugar dele, se tem com que segurar: sem isto o ferido ficava preso na frente"""
    import luta
    return not a['chao'] and not luta._nao_anda(S, a) and a['fol'] > 0 and not luta.arma_de(S, a)['distancia'] and a.get('ocupa', 1) == f.get('ocupa', 1) \
        and not luta._agarrado(S, a) and not (S.get('magia') and (a.get('est') or {}).get('preso'))


# ==================== 2. O QUE O GRUPO SABE ====================
def ha_gente(E, pid, d):
    """a recusa de quem pede outra coisa com gente à frente: só o que o grupo sabe (no escuro ele ouviu, e não contou), e o que dá para fazer dali"""
    MS = _MS(); enc = d['encontro']; visto = enc.get('viu') != 'grupo'
    quem = 'no escuro, e não se sabe quantos' if as_cegas(E, pid, d) else MS._diz_bando(enc['n'], enc.get('chefe') and {'qual': enc['chefe']}, enc.get('dragao') and {'nome': enc['dragao']})
    return f"há gente à frente ({quem}): `masmorra.py atacar`" + (' ou `recuar`' if visto else ', `esperar` ou `recuar`' + (', ou um gesto escondido (`abrir`, `procurar`, `desarmar`, `pegar`, `contornar SALA`)' if escondido(d) else ''))


# ==================== 3. O GESTO ESCONDIDO ====================
def escondido(d):
    """o grupo está numa sala com gente, sem ser visto (o covil do dragão tem a regra dele: o punhado)"""
    enc = d.get('encontro') or {}
    return d.get('fase') == 'encontro' and enc.get('viu') == 'grupo' and not enc.get('dragao')


def as_cegas(E, pid, d):
    """o grupo ouviu gente no escuro e continua sem ver: não sabe quantos são, nem o que a sala guarda"""
    return bool((d.get('encontro') or {}).get('ouviu')) and not _MS()._alguem_ve(E, pid, d)


def fases(E, pid, de=('anda',)):
    """as fases em que o ato vale para esta descida: as dele, e o encontro, se o grupo está escondido (e vê: às cegas, a mão não acha nada, e a recusa não conta o que há ali)"""
    MS = _MS(); p = E['gente'].get(pid); d = MS.descida(p) if isinstance(p, dict) and not MS.vai_com(p) else None
    if d and escondido(d) and as_cegas(E, pid, d): sys.exit('no escuro, com gente por perto, a mão não acha nada: só dá para passar ao largo (`masmorra.py contornar SALA`), `esperar`, `recuar` ou `atacar`')
    return tuple(de) + (('encontro',) if d and escondido(d) else ())


def mexido(E, pid, sid):
    """quantos gestos a sala ainda sente (ela esquece um por dia)"""
    v = (_meu(E['gente'][pid]).get('mexeu') or {}).get(sid)
    return max(0, v[0] - TS.GESTO_ESFRIA * max(0, E['relogio']['dia'] - v[1])) if isinstance(v, list) and len(v) == 2 and all(isinstance(x, int) for x in v) else 0


def _mexe(E, pid, sid):
    """o efeito de mais um gesto na sala (as salas que já esqueceram saem da conta)"""
    m = _meu(E['gente'][pid]); dia = E['relogio']['dia']
    return _guarda(pid, m, mexeu=dict({s: [mexido(E, pid, s), dia] for s in (m.get('mexeu') or {}) if mexido(E, pid, s)}, **{sid: [mexido(E, pid, sid) + 1, dia]}))


def conta(E, pid, d, ids):
    """(quem rola, o número, o mais) do gesto: andar escondido do mais barulhento de `ids` contra 20 + a Percepção do melhor vigia da sala, com o peso do gesto: −4, mais −4 por gesto que
    a sala já sentiu, por degrau da categoria dela acima do Comum, e o chefe de pé ali"""
    MS = _MS(); sid = d['sala']; per, _, at = MS._vigia(E, pid, d, sid); luz = MS._luz_de(E, pid, d) and not MS._sala(E, sid).get('acesa')
    q, mais = MS._manha().mais_barulhento(E, ids, luz=luz); c = MS._sala(E, sid).get('cat'); c = c if isinstance(c, int) and not isinstance(c, bool) else MS._nivel(E, sid).get('cat', 0)
    pesa = TS.GESTO + TS.GESTO_MAIS * mexido(E, pid, sid) + TS.GESTO_FUNDO * c + (TS.GESTO_CHEFE if MS._chefe_vivo(E, sid) else 0)
    return q, MS.K.ESCONDIDO + per + MS.K.ATENTO.get(at, 0), mais + pesa


def chance(E, pid, d, ids):
    """a chance do gesto, a mesma conta do dado: (quem rola, de 0 a 1)"""
    q, contra, mais = conta(E, pid, d, ids); return q, _MS()._manha().chance(E, q, 'escondido', contra=contra, mais=mais)[0]


def mao(E, pid, d):
    """quem mexe na sala quando ninguém diz (`quem=ID`): o de pé mais leve do grupo. None fora do encontro escondido (o ato segue a regra dele)"""
    return max(_MS()._ordem(E, pid, d), key=lambda c: chance(E, pid, d, [c])[1]) if escondido(d) else None


def gesto(E, pid, d, q, L, ef, o_que, lances=1, barulho=''):
    """O GESTO ESCONDIDO, antes do ato: o teste de quem mexe. Passou: a linha e os efeitos entram em L e ef, e o ato segue (None). Falhou: quem mora ali acorda (o R do encontro)"""
    MS = _MS()
    if not escondido(d): return None
    if barulho: sys.exit(f"{barulho} faz barulho, e quem está ali acorda: de gazua, de grampo ou de chave, sim (ou `masmorra.py atacar` antes)")
    _, contra, mais = conta(E, pid, d, [q]); r = MS._manha().testa(E, q, 'escondido', contra=contra, o_que=o_que + ' sem ser visto', oculto=True, mais=mais)
    L.append(teste.diz(E, r)); ef += list(r.get('efeitos') or []) + [_mexe(E, pid, d['sala'])]; MS._treina(d, [q])
    if r['passou']: L.append('Ninguém se mexe.'); return None
    d['lances'] = d.get('lances', 0) + lances
    return acorda(E, pid, d, L, ef, f"{MS._pn(E, q)} é visto")


def punhado(E, pid, d, est, its):
    """(o gancho do masmorra.pegar) escondido, cada gesto leva o que a mão leva calada: um punhado da prata e dos bens, ou UMA peça (a melhor, se ninguém disse qual). Fora disso, tudo"""
    if not escondido(d): return est, its
    if est: return {b: min(v, TS.PUNHADO_PRATA if b == 'prata' else TS.PUNHADO_BENS) for b, v in est.items()}, []
    return {}, sorted(its, key=lambda it: (-(it.get('cat') or 0), it['id']))[:1]


def acorda(E, pid, d, L, ef, por):
    """quem mora na sala acorda com o gesto: vê o grupo, fica alerta, e o barulho soma no alarme. Ninguém perde o turno; o grupo escolhe: a luta ou o recuo"""
    MS = _MS(); d = d or json.loads(json.dumps(MS.descida(E['gente'][pid]))); sid = d['sala']; n = MS.bichos_de(E, sid)
    d['encontro'] = dict(d['encontro'], n=n, viu='eles', surpresa=None, inicio=MS.K.INICIO['notou'], ouviu=False, onde=sid); d['barulho'] = True
    MS._marca(E, pid, d, f"{por}, e quem mora ali acorda", mais=list(ef) + [['lugar', sid, 'atento', 'poe', 1]] + MS._alarme_ef(E, d['masmorra'], TS.GESTO_ALARME))
    L.append(f"{por}: ELES ACORDAM, e o barulho corre a masmorra.")
    R = MS._fecha_blocos(E, pid, L)
    return R or dict(fase='encontro', texto='\n'.join([MS._txt(x) for x in L] + MS.le_encontro(E, pid)))


def segue(E, pid, R):
    """(o gancho do masmorra.main) o ato escondido acabou e o grupo continua ali, sem ser visto: as escolhas voltam à mesa (só elas: quem mora ali já foi dito na entrada)"""
    MS = _MS(); d = MS.descida(E['gente'][pid]) if pid in E['gente'] else None
    if d and d.get('fase') == 'encontro' and 'ESCOLHA: ' not in R['texto']:
        R = dict(R, fase='encontro', texto='\n'.join([R['texto']] + [x for x in MS.le_encontro(E, pid) if x.startswith(('ESCOLHA: ', 'SEM SER VISTO'))]))
    return R


def saidas(E, d): return [v for v in _MS()._viz(E, d['sala']) if v != d.get('anterior')]


def _a_mao(E, sid):
    """o que dá para pegar ali, um gesto por vez: o punhado da prata e dos bens, e cada peça pelo id"""
    MS = _MS(); est = {b: int(q) for b, q in estado.livre(E, sid).items() if q >= 1}
    its = sorted((it for it in E['itens']['itens'].values() if it.get('onde') == sid and not it.get('dono') and not estado.de_morto(it)), key=lambda it: (-(it.get('cat') or 0), it['id']))
    x = ["`pegar` (" + MS._e(f"{min(q, TS.PUNHADO_PRATA if b == 'prata' else TS.PUNHADO_BENS)}" + (f" dos {q}" if q > (TS.PUNHADO_PRATA if b == 'prata' else TS.PUNHADO_BENS) else '') + f" de {'prata' if b == 'prata' else estado.nome_bem(b)}" for b, q in est.items()) + ')'] if est else []
    return x + [f"`pegar {it['id']}` ({it['nome']})" for it in its[:TS.PECAS_DIZ]]


def gestos(E, pid, d):
    """a linha do encontro (masmorra.le_encontro): o que dá para fazer ali sem ser visto, com a chance de cada um (a do dado)"""
    if not escondido(d): return []
    MS = _MS(); sid = d['sala']; g = MS._grupo(E, pid, d); q = mao(E, pid, d); enc = d['encontro']; x = []
    if not as_cegas(E, pid, d):                             # no escuro, sem quem veja, só se passa ao largo
        gd = MS._sala(E, sid).get('guardado')
        if isinstance(gd, dict) and not gd.get('aberto'): x.append(f"`abrir guardado` ({gd['nome']})")
        else: x += _a_mao(E, sid)
        if MS._achadas(E, sid): x.append('`desarmar`')
        if MS._ve(E, pid, d, q): x.append('`procurar`')
        x += [f"`abrir {v}`" for v in saidas(E, d) if (MS.porta(E, sid, v) or {}).get('estado') == 'trancada']
    vai = [v for v in saidas(E, d) if (MS.porta(E, sid, v) or {}).get('estado') not in ('trancada', 'emperrada')]; L = []
    if x: L.append(f"{MS._pn(E, q)}, {round(100 * chance(E, pid, d, [q])[1])}%: " + ' · '.join(x))
    if vai: L.append(('o grupo todo, ' if len(g) > 1 else '' if x else f"{MS._pn(E, pid)}, ") + ('' if x and len(g) == 1 else f"{round(100 * chance(E, pid, d, g)[1])}%: ") + ' ou '.join(f"`contornar {v}`" for v in vai) + ' (passa ao largo deles)')
    return ['SEM SER VISTO (cada gesto é um teste, e cada um a mais na mesma sala pesa; falhou, eles acordam): ' + (' · ' if len(g) == 1 else '; ').join(L) + '.'] if L else []


def contorna(E, pid, para=None):
    """`masmorra.py contornar SALA` com gente na sala: o grupo todo passa ao largo e entra na sala seguinte, escondido (os lances do `ir` escondido). Falhou: eles acordam, e ninguém passou"""
    MS = _MS(); p, d = MS._minha(E, pid, fases=('encontro',)); estado.sem_luta(E); enc = d['encontro']; sid = d['sala']; ant = d.get('anterior')
    if enc.get('viu') != 'grupo': sys.exit('eles viram o grupo: não há como passar ao largo (`masmorra.py atacar` ou `recuar`)')
    if enc.get('dragao'): sys.exit('com o dragão ali só há o punhado, o recuo e a luta (`masmorra.py punhado`, `recuar` ou `atacar`)')
    S = saidas(E, d); diz = lambda v: MS._passagem_diz(E, pid, d, sid, v)
    if para == ant and ant: sys.exit('por ali o grupo veio: `masmorra.py recuar` volta sem ser visto')
    if not S: sys.exit('dali só se volta por onde se veio: `masmorra.py recuar`')
    if para is None and len(S) > 1: sys.exit('contornar para onde? ' + ' · '.join(f"`masmorra.py contornar {v}`" for v in S) + ' (' + ', '.join(diz(v) for v in S) + ')')
    para = para or S[0]
    if para not in S: sys.exit(f'"{para}" não é uma sala vizinha {MS._de(E, sid)} (as passagens daqui: ' + ', '.join(diz(v) for v in S) + ')')
    __import__('unica_gente').nao_volta(E, pid, para); pt = MS.porta(E, sid, para); g = MS._grupo(E, pid, d)
    if pt and pt.get('miudos') and any(estado.corpo_de(E['gente'][c]) != 'miúdo' for c in g): sys.exit(f"{MS._cap(MS._porta_diz(E, sid, para, pid))} só dá para gente miúda")
    if pt and pt.get('estado') == 'trancada': sys.exit(f"{MS._cap(MS._porta_diz(E, sid, para, pid))} está trancada: `masmorra.py abrir {para}` primeiro (escondido, é um gesto)")
    if pt and pt.get('estado') == 'emperrada': sys.exit(f"{MS._cap(MS._porta_diz(E, sid, para, pid))} está emperrada: só a força a abre, e a força acorda a sala")
    q, contra, mais = conta(E, pid, d, g); r = MS._manha().testa(E, q, 'escondido', contra=contra, o_que='passar ao largo deles', oculto=True, mais=mais); L = [teste.diz(E, r)]
    ef = list(r.get('efeitos') or []) + [_mexe(E, pid, sid)]; MS._treina(d, g)
    if not r['passou']:
        d['lances'] = d.get('lances', 0) + MS.K.CUSTO['escondido'] * (1 if MS._ve(E, pid, d) else 2); return acorda(E, pid, d, L, ef, f"{MS._pn(E, q)} é visto no meio da sala")
    d.update(fase='anda', encontro=None, largo=list(dict.fromkeys(list(d.get('largo') or []) + [sid]))); MS._marca(E, pid, d, f"o grupo passa ao largo de quem está {MS._em(E, sid)}", mais=ef)
    L.append('O grupo passa ao largo, e ninguém se mexe.'); R = MS.ir(E, pid, para, escondido=True); d = json.loads(json.dumps(MS.descida(E['gente'][pid]) or {}))
    if d.get('sala') == sid and d.get('fase') == 'anda':    # parou na porta (a armadilha dela, achada): o grupo segue ali, escondido
        d.update(fase='encontro', encontro=enc); MS._marca(E, pid, d, 'o grupo para diante da porta, ainda sem ser visto'); R = segue(E, pid, R)
    R['texto'] = '\n'.join(MS._txt(x) for x in L) + '\n' + R['texto']; return R


def volta_a_eles(E, pid, ant, L, visto):
    """(o gancho do recuo) a sala de trás ainda tem quem o grupo contornou: quem recua cai no meio deles (escondido, se ninguém o viu recuar; à vista, se vinha fugindo)"""
    MS = _MS(); L.append('Ali ainda está quem o grupo tinha contornado.')
    enc = MS._ve_quem(E, pid, ant, L, escondido=not visto); return MS._encontro(E, pid, enc, L) if enc else None
