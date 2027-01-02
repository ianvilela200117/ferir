#!/usr/bin/env python3
"""sombra.py, MOTOR 10, A SOMBRA: A MASMORRA E O LADINO, NA VILA TAMBÉM. Os números moram no tabelas_sombra.py.

  NA MASMORRA
    A BOCA DA ESCADA (`masmorra.py atacar passagem`): quem vai junto segura a boca até a ordem do jogador, e ele também, até dar a dele (na_boca). Só nessa luta: S['boca'].
    A RECUSA diz só o que o grupo sabe (ha_gente): no escuro, que há gente, nunca quantos.
    O GESTO ESCONDIDO (gesto, contorna): com o grupo na sala sem ser visto, dá para abrir, procurar, desarmar, pegar e contornar. Cada gesto é um teste de andar escondido
    com −4, e outro −4 por gesto que a sala já sentiu, a chance dita antes; falhou, quem mora ali acorda. Escondido, `pegar` leva um punhado por gesto, e não a sala.
  NA VILA (os comandos são do `manha.py`; o que fica na pessoa, em marca.sombra_*)
    A MÃO NA BOLSA (furta): a bolsa é de alguém com nome, e a prata sai dela. Cada furto que passa sobe o alerta daquela vila por 7 dias. Pego (falhar por 5 ou mais): a guarda segura o
    personagem e nada mais anda (presa, o gancho do estado.sem_luta) até a multa (o triplo, para o caixa da vila) ou o cepo (3 dias na praça: a alcunha de Mão-Leve). A vila lembra.
    SEM PRATA (recado, olheiro, achado): um caminho honesto e dois tortos, de um bloco cada, um por dia, com paga miúda de bolsa que existe. Nenhuma prata nasce aqui.
"""
import json, os, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_sombra as TS
import estado, teste
import ganchos as G      # (variedade)


def _MS(): import masmorra; return masmorra


def _m(p, k):
    """o que a sombra guarda na pessoa (marca.sombra_K); None em quem nunca mexeu nisto"""
    m = p.get('marca') if isinstance(p, dict) else None
    return m.get('sombra_' + k) if isinstance(m, dict) else None


def _poe(pid, k, v): return ['pessoa', pid, 'marca.sombra_' + k, 'poe', v]
def _dic(p, k): v = _m(p, k); return v if isinstance(v, dict) else {}


# ==================== 1. A BOCA DA ESCADA ====================
def na_boca(E, pid, R, inicio=None):
    """(o gancho do masmorra.atacar com `passagem`) A BOCA ESPERA: a luta que acabou de abrir na boca da escada começa com o grupo segurando o lugar, e quem comanda também, até a ordem
    dele. O `inicio=` que ele escreveu e a passagem não usa (ela começa sempre perto) vira aviso, em vez de sumir calado"""
    if R.get('fase') != 'luta': return R
    import luta
    S = json.load(open(R['luta'], encoding='utf-8')); eu = E['gente'][pid]['nome']; t = R['texto']; i, j = t.find('RODADA '), t.rfind('\nSiga com ')
    S['boca'] = True; S['ordens']['grupo'] = 'segurar'; S['ordens'].setdefault(eu, dict(acao='segurar', alvo=None)); luta.salva(S, R['luta'])
    aviso = f"A PASSAGEM MANDA: na boca a luta começa perto (o `inicio={inicio}` não vale com ela).\n" if inicio and inicio != 'perto' else ''
    nova = luta.situacao(S); R['texto'] = aviso + (t[:i] + nova + t[j:] if 0 <= i < j else t + '\n' + nova); return R      # o quadro que já estava escrito dá lugar ao de quem segura (sem achá-lo, os dois saem, e o novo por último)


def segura_a_boca(S, f):
    """este é um dos que esperam a ordem do jogador na boca da escada? (quem ele comanda tem a própria ordem)"""
    import luta
    return bool(S.get('boca') and f['lado'] == 'A' and not f.get('controla') and luta._ordem_de(S, f) == 'segurar')


def _seguram(S):
    """os nomes de quem segura a boca agora"""
    import luta
    return [f['nome'] for f in luta.de_pe(S, 'A') if segura_a_boca(S, f)]


def tira_do_lugar(S, f, k, n, arte=False):
    """(os ganchos da escolha do robô) esta única (ou esta Arte), com estes números, tira do lugar quem segura a boca? Quem espera a ordem do jogador não salta a linha, não atravessa e não
    sobe a escada por conta própria. Quem atira ou lança ainda dá um passo atrás de quem cola nele (é a lei de sempre), e o de trás toma o lugar"""
    return segura_a_boca(S, f) and (k in TS.BOCA_TIRA_DITAS or any(n.get(c) for c in (TS.BOCA_TIRA_ARTE if arte else TS.BOCA_TIRA)))


def diz_boca(S):
    """a linha da boca no quadro da luta: quem segura, e as palavras que soltam (também quando quem comanda já saiu da luta ou caiu: os outros seguem segurando até a ordem dele)"""
    import luta
    eu = next((f for f in luta.de_pe(S, 'A') if f.get('controla')), None)
    if not S.get('boca') or S.get('fim'): return []
    outros = _seguram(S); minha = bool(eu) and (S['ordens'].get(eu['nome']) or {}).get('acao') == 'segurar'; x = []
    if outros: x.append(f"{', '.join(outros)} segura{'m' if len(outros) > 1 else ''} o lugar até a sua ordem (`grupo: atacar` solta; `grupo: segurar` prende de novo{', e não mexe em você' if eu else ''})")
    if minha: x.append(f"{eu['nome']} segura e bate em quem chega (`{eu['nome']}: atacar` sai da boca)")
    if eu and luta._ordem_de(S, eu) == 'recuar':            # a ordem de recuar que não sai do lugar diz por quê (calada, ela virava só apanhar)
        nx = eu['x'] - luta.frente(eu); a = next((a for a in luta.de_pe(S, 'A') if a is not eu and a['x'] == nx), None)
        if a and not luta._livre(S, eu, nx, False): x.append(f"{eu['nome']} não consegue recuar: {a['nome']}, atrás, {_tapa(S, eu, a) or 'não abre passagem'} e tapa a escada")
    return ['NA BOCA: ' + '; '.join(x) + '.'] if x else []


def apanha_na_boca(S, f):
    """(o gancho do luta._decide) quem segura a boca e está ao alcance deles sem alcançar ninguém FICA: a ordem é do jogador. A luta para e diz, uma vez por pessoa"""
    import luta
    ja = S.setdefault('boca_disse', [])
    if f['nome'] not in ja: ja.append(f['nome']); luta._para(S, f, f"{f['nome']} segura a boca e apanha de longe, sem alcançar ninguém (`grupo: atacar` solta)")
    return ('espera',)


def toma_o_lugar(S, f, a):
    """(o gancho do luta._troca) na boca, quem segura atrás deixa passar quem recua e toma o lugar dele: sem isto o ferido ficava preso na frente. Quem atira também abre passagem, mas só a
    quem recebeu a ordem de recuar (e não a outro atirador que dá o passo atrás dele: os dois ficariam a trocar de lugar)"""
    import luta
    if a['lado'] != 'A' or f['lado'] != 'A' or _tapa(S, f, a): return False
    return luta._ordem_de(S, f) == 'recuar' if luta.arma_de(S, a)['distancia'] else luta._ordem_de(S, a) == 'segurar'


def _tapa(S, f, a):
    """por que quem está atrás não consegue abrir passagem na escada ('' se consegue)"""
    import luta
    return 'está no chão' if a['chao'] else 'não sai do lugar' if luta._nao_anda(S, a) or luta._agarrado(S, a) or (a.get('est') or {}).get('preso') else 'está sem fôlego' if a['fol'] <= 0 else \
        'toma outro tanto da escada' if a.get('ocupa', 1) != f.get('ocupa', 1) else ''


def fora_do_alcance(S, f, e):
    """quantas casas faltam a `f`, da casa, para o morto `e` não o alcançar mais do lugar onde a porta o para (3.20); 0: já não alcança"""
    import luta, tabelas_leitura as TL
    return max(0, f['x'] + TL.PORTA + max(1, luta.arma_de(S, e)['alcance']) + 1)


def volta_para_dentro(S):
    """(o gancho do luta, no fim da rodada) na masmorra o morto não passa de 4 casas da porta (3.20). Chegou lá e não alcança mais ninguém da casa: ele não fica de alvo, volta para a sala, e a luta
    acaba sem campo de ninguém. Sem isto, quem atira ou lança ia até a casa de fora, tomava fôlego, e limpava a cripta sem risco. O morto que atira, lança ou sopra responde de lá: segue como estava"""
    import luta, tabelas_leitura as TL
    A, B = luta.de_pe(S, 'A'), luta.de_pe(S, 'B')
    if not A or not B or min(e['x'] for e in B) > -TL.PORTA: return False
    if not all(luta.tem(e, 'sem vida') and not (luta.arma_de(S, e)['distancia'] or e.get('feiticos') or e.get('sopro')) for e in B) or any(fora_do_alcance(S, f, e) for f in A for e in B): return False
    for f in A:
        if f.get('jura_pende'): f['jura_quebrou'] = f.pop('jura_pende')      # recuou até ali: o "quebro" aconteceu, como em quem sai da luta recuando
    return True


def cabem(E, sid, n):
    """(os ganchos do masmorra._vaga e do _vem) dos que chegam a esta sala, quantos cabem ({espécie: quantos}): o ninho não recebe da própria espécie mais do que comporta, e quem não cabe
    segue onde estava. Sem isto, a ratazana que vagueia entrava na capela cheia de ratazana e o save acusava bicho demais (o gesto escondido faz o tempo passar ao lado de quem mora ali)"""
    l = E['lugares'][sid]; t = l.get('teto') or {}; ja = l.get('bichos') or {}
    r = {e: min(q, max(0, int(t[e] - (ja.get(e) or 0)))) if isinstance(t.get(e), (int, float)) else q for e, q in n.items()}
    return {e: q for e, q in r.items() if q > 0}


# ==================== 2. O QUE O GRUPO SABE ====================
def ha_gente(E, pid, d):
    """a recusa de quem pede outra coisa com gente à frente: só o que o grupo sabe (no escuro ele ouviu, e não contou), e o que dá para fazer dali"""
    MS = _MS(); enc = d['encontro']
    quem = 'no escuro, e não se sabe quantos' if as_cegas(E, pid, d) else MS._diz_bando(enc['n'], enc.get('chefe') and {'qual': enc['chefe']}, enc.get('dragao') and {'nome': enc['dragao']})
    return f"há gente à frente ({quem}): {saida_do_encontro(E, pid, d)}"


def saida_do_encontro(E, pid, d):
    """o que dá para fazer com gente à frente: visto, a luta ou o recuo; sem ser visto, também a espera e o gesto escondido (às cegas, ou sem outra porta, só os que valem ali)"""
    if (d.get('encontro') or {}).get('viu') != 'grupo': return '`masmorra.py atacar` ou `recuar`'
    g = (([] if as_cegas(E, pid, d) else ['`abrir`', '`procurar`', '`desarmar`', '`pegar`']) + (['`contornar SALA`'] if saidas(E, d) else []) + (['`sair`'] if sai_dali(E, pid, d) else [])) if escondido(d) else []
    return '`masmorra.py atacar`, `esperar` ou `recuar`' + (f", ou um gesto escondido ({', '.join(g)})" if g else '')


def a_vista(E, pid, d):
    """(o gancho do masmorra._aqui) o que a sala guarda, com gente à frente: no escuro, nada (a tela contava a prata que ninguém via); sem ser visto, quem diz é a linha dos gestos, com a chance;
    visto, o que está à vista, sem oferecer o `pegar` que seria recusado"""
    MS = _MS(); sid = d['sala']; gd = MS._sala(E, sid).get('guardado')
    if not MS._alguem_ve(E, pid, d) or escondido(d): return []
    x = gd['nome'] if isinstance(gd, dict) and not gd.get('aberto') else MS._tesouro(E, sid); return [f"À vista: {x}."] if x else []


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
    if d and escondido(d) and as_cegas(E, pid, d): sys.exit('no escuro, com gente por perto, a mão não acha nada: só dá para ' + ('passar ao largo (`masmorra.py contornar SALA`), ' if saidas(E, d) else '') + '`esperar`, `recuar` ou `atacar`')
    return tuple(de) + (('encontro',) if d and escondido(d) else ())


def mexido(E, pid, sid):
    """quantos gestos a sala ainda sente (ela esquece um por dia)"""
    v = _dic(E['gente'][pid], 'mexeu').get(sid)
    return max(0, v[0] - TS.GESTO_ESFRIA * max(0, E['relogio']['dia'] - v[1])) if isinstance(v, list) and len(v) == 2 and all(isinstance(x, int) for x in v) else 0


def _mexe(E, pid, sid):
    """o efeito de mais um gesto na sala (as salas que já esqueceram saem da conta)"""
    dia = E['relogio']['dia']
    return _poe(pid, 'mexeu', dict({s: [mexido(E, pid, s), dia] for s in _dic(E['gente'][pid], 'mexeu') if mexido(E, pid, s)}, **{sid: [mexido(E, pid, sid) + 1, dia]}))


def _cat_da_sala(E, sid):
    """a categoria da sala (0 Comum, 1 Incomum...): a dela ou a do nível em que ela está"""
    MS = _MS(); c = MS._sala(E, sid).get('cat'); return c if isinstance(c, int) and not isinstance(c, bool) else MS._nivel(E, sid).get('cat', 0)


def conta(E, pid, d, ids, peca=None):
    """(quem rola, o número, o mais) do gesto: andar escondido do mais barulhento de `ids` contra 20 + a Percepção do melhor vigia da sala, com o peso do gesto: −4, mais −4 por gesto que
    a sala já sentiu, por degrau da categoria dela acima do Comum, e o chefe de pé ali. `peca`: a que se pega; a que vale mais do que a sala, mais −4 por degrau (é a que eles vigiam)"""
    MS = _MS(); sid = d['sala']; per, _, at = MS._vigia(E, pid, d, sid); luz = MS._luz_de(E, pid, d) and not MS._sala(E, sid).get('acesa')
    q, mais = MS._manha().mais_barulhento(E, ids, luz=luz); c = _cat_da_sala(E, sid)
    pesa = TS.GESTO + TS.GESTO_MAIS * mexido(E, pid, sid) + TS.GESTO_FUNDO * c + (TS.GESTO_CHEFE if MS._chefe_vivo(E, sid) else 0) + TS.GESTO_PECA * max(0, ((peca or {}).get('cat') or 0) - c)
    return q, MS.K.ESCONDIDO + per + MS.K.ATENTO.get(at, 0), mais + pesa


def chance(E, pid, d, ids, peca=None):
    """a chance do gesto, a mesma conta do dado: (quem rola, de 0 a 1)"""
    q, contra, mais = conta(E, pid, d, ids, peca); return q, _MS()._manha().chance(E, q, 'escondido', contra=contra, mais=mais)[0]


def mao(E, pid, d):
    """quem mexe na sala quando ninguém diz (`quem=ID`): o de pé mais leve do grupo. None fora do encontro escondido (o ato segue a regra dele)"""
    return max(_MS()._ordem(E, pid, d), key=lambda c: chance(E, pid, d, [c])[1]) if escondido(d) else None


def gesto(E, pid, d, q, L, ef, o_que, lances=1, barulho='', peca=None):
    """O GESTO ESCONDIDO, antes do ato: o teste de quem mexe. Passou: a linha e os efeitos entram em L e ef, e o ato segue (None). Falhou: quem mora ali acorda (o R do encontro)"""
    MS = _MS()
    if not escondido(d): return None
    if barulho: sys.exit(f"{barulho} faz barulho, e quem está ali acorda: de gazua, de grampo ou de chave, sim (ou `masmorra.py atacar` antes)")
    _, contra, mais = conta(E, pid, d, [q], peca); r = MS._manha().testa(E, q, 'escondido', contra=contra, o_que=o_que + ' sem ser visto', oculto=True, mais=mais)
    L.append(teste.diz(E, r)); ef += list(r.get('efeitos') or []) + [_mexe(E, pid, d['sala'])]; MS._treina(d, [q])
    if r['passou']: L.append('Ninguém se mexe.'); return None
    d['lances'] = d.get('lances', 0) + lances
    if por_pouco(E, r): return congela(E, pid, d, L, ef, q)
    olho = vigiada(E, d['sala'], peca)
    if olho: ef.append(_poe(pid, 'olho', sorted(set(_m(E['gente'][pid], 'olho') or ()) | {peca['id']})))
    return acorda(E, pid, d, L, ef, f"Alguém vê {MS._pn(E, q)}" + (f" com a mão na peça que eles vigiam ({peca['nome']}), e dali eles não tiram mais o olho" if olho else ''))


def vigiada(E, sid, peca):
    """a peça que vale mais do que a sala: é a que eles vigiam ("debaixo do olho deles"), e a mão calada só tem uma tentativa nela (sem isto, quem foge de graça dos mortos lentos voltava até conseguir)"""
    return ((peca or {}).get('cat') or 0) > _cat_da_sala(E, sid)


def no_olho(E, pid, it): return it['id'] in (_m(E['gente'][pid], 'olho') or ())      # já viram a mão ali: só com eles caídos


def por_pouco(E, r):
    """o Passo Manso (a equipe, catálogo), quando o motor o tem: a falha por pouco de quem anda calado não o entrega. Sem ele no motor, falhou é falhou"""
    try: import catalogo
    except ImportError: return False
    return bool(getattr(catalogo, 'por_pouco', lambda *a: False)(E, r))


def congela(E, pid, d, L, ef, q):
    """a falha por pouco: ninguém acorda, e nada foi feito; o lance correu, e a sala sentiu o gesto"""
    MS = _MS(); quem = MS._pn(E, q); MS._marca(E, pid, d, f"{quem} pisa em falso, e ninguém acorda", mais=list(ef)); L.append(f"{quem} pisa em falso e congela: alguém se mexe, e volta a ficar quieto. Nada foi feito, e ninguém acordou (o Passo Manso).")
    R = MS._fecha_blocos(E, pid, L); return R or dict(fase='encontro', texto='\n'.join([MS._txt(x) for x in L] + MS.le_encontro(E, pid)))


def punhado(E, pid, d, est, its):
    """(o gancho do masmorra.pegar) escondido, cada gesto leva o que a mão leva calada: um punhado da prata e dos bens, ou UMA peça (a melhor, se ninguém disse qual e a chance é uma só).
    Fora disso, tudo"""
    if not escondido(d): return est, its
    if est: return {b: min(v, TS.PUNHADO_PRATA if b == 'prata' else TS.PUNHADO_BENS) for b, v in est.items()}, []
    ja = [it for it in its if no_olho(E, pid, it)]; its = [it for it in its if it not in ja]
    if ja and not its: sys.exit(f"{ja[0]['nome']}: já viram a mão ali, e eles não tiram o olho. Só com eles caídos. Nada mudou.")
    if len(its) > 1 and any(vigiada(E, d['sala'], it) for it in its): sys.exit('uma peça por gesto, e cada uma tem a sua chance: ' + ' · '.join(_a_mao(E, pid, d, mao(E, pid, d))) + '. Nada mudou.')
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
        R = dict(R, fase='encontro', texto='\n'.join([R['texto']] + [x for x in MS.le_encontro(E, pid) if x.startswith(('ESCOLHA: ', 'NA BOCA', 'SEM SER VISTO'))]))
    return R


def saidas(E, d): return [v for v in _MS()._viz(E, d['sala']) if v != d.get('anterior')]


def _a_mao(E, pid, d, q):
    """o que dá para pegar ali, um gesto por vez: o punhado da prata e dos bens, e cada peça pelo id (a que vale mais do que a sala, com a chance dela)"""
    MS = _MS(); sid = d['sala']; est = {b: int(q) for b, q in estado.livre(E, sid).items() if q >= 1}
    its = sorted((it for it in E['itens']['itens'].values() if it.get('onde') == sid and not it.get('dono') and not estado.de_morto(it)), key=lambda it: (-(it.get('cat') or 0), it['id']))
    x = ["`pegar` (" + MS._e(f"{min(q, TS.PUNHADO_PRATA if b == 'prata' else TS.PUNHADO_BENS)}" + (f" dos {q}" if q > (TS.PUNHADO_PRATA if b == 'prata' else TS.PUNHADO_BENS) else '') + f" de {'prata' if b == 'prata' else estado.nome_bem(b)}" for b, q in est.items()) + ')'] if est else []
    ja = [it['nome'] for it in its if no_olho(E, pid, it)]; its = [it for it in its if not no_olho(E, pid, it)]
    x += [f"`pegar {it['id']}` ({it['nome']}" + (f": {_pc(chance(E, pid, d, [q], it)[1])}, debaixo do olho deles, uma tentativa só" if vigiada(E, sid, it) else '') + ')' for it in its[:TS.PECAS_DIZ]]
    return x + ([f"{MS._e(ja)}: já viram a mão ali, só com eles caídos"] if ja else [])


def diante(E, pid, d):
    """(o gancho do masmorra.le_encontro) o que a sombra diz a quem tem gente à frente: quem ficaria na frente na boca, e o que dá para fazer sem ser visto"""
    return frente(E, pid, d) + gestos(E, pid, d)


def boca(E, d):
    """a passagem estreita e livre atrás do grupo, onde dá para esperar por eles (a `passagem` do atacar), ou None. Com gente nela (a que o grupo contornou), não há boca: a luta abria em cima
    do morto parado na escada, como se ele não estivesse ali"""
    ant = d.get('anterior'); return ant if ant in E['lugares'] and E['lugares'][ant].get('largura') and not _MS().ocupada(E, ant) else None


def frente(E, pid, d):
    """com a `passagem` à mão, na frente da boca fica o primeiro da marcha (quem atira vai atrás), e é ele quem apanha. Se outro aguenta bem mais, a tela diz quem é e a ordem exata"""
    MS = _MS(); enc = d['encontro']; o = MS._ordem(E, pid, d); g = [x for x in o if not MS._de_tras(E, x)]; pv = lambda x: E['gente'][x]['pv']
    if not boca(E, d) or len(g) < 2: return []
    if enc.get('viu') != 'grupo' and (enc.get('surpresa') == 'A' or enc.get('onde', enc['sala']) != d['sala'] or MS._sala(E, enc['sala']).get('largura') == 1): return []      # (as mesmas condições com que a ESCOLHA oferece a `passagem`)
    m = max(g, key=pv)
    if pv(m) < pv(g[0]) * TS.FRENTE_PV: return []
    return [f"NA BOCA, A FRENTE É DE {MS._pn(E, g[0]).upper()}, e é quem apanha: `masmorra.py ordem {','.join([m] + [x for x in o if x != m])}` põe ali {MS._pn(E, m)}, que tem mais PV (sem gastar lance)."]


def gestos(E, pid, d):
    """a linha do encontro: o que dá para fazer ali sem ser visto, com a chance de cada um (a do dado)"""
    if not escondido(d): return []
    MS = _MS(); sid = d['sala']; g = MS._grupo(E, pid, d); q = mao(E, pid, d); enc = d['encontro']; x = []
    if not as_cegas(E, pid, d):                             # no escuro, sem quem veja, só se passa ao largo
        gd = MS._sala(E, sid).get('guardado')
        if isinstance(gd, dict) and not gd.get('aberto'): x.append(f"`abrir guardado` ({gd['nome']})")
        else: x += _a_mao(E, pid, d, q)
        if MS._achadas(E, sid): x.append('`desarmar`')
        if MS._ve(E, pid, d, q): x.append('`procurar`')
        x += [f"`abrir {v}`" for v in saidas(E, d) if (MS.porta(E, sid, v) or {}).get('estado') == 'trancada']
    vai = [v for v in saidas(E, d) if (MS.porta(E, sid, v) or {}).get('estado') not in ('trancada', 'emperrada')]; L = []
    if x: L.append(f"{MS._pn(E, q)}, {_pc(chance(E, pid, d, [q])[1])}: " + ' · '.join(x))
    if vai or sai_dali(E, pid, d): L.append(('o grupo todo, ' if len(g) > 1 else '' if x else f"{MS._pn(E, pid)}, ") + ('' if x and len(g) == 1 else f"{_pc(chance(E, pid, d, g)[1])}: ") + ' ou '.join([f"`contornar {v}`" for v in vai] + (['`sair` (para fora)'] if sai_dali(E, pid, d) else [])) + ' (passa ao largo deles)')
    return ['SEM SER VISTO (cada gesto é um teste, e cada um a mais na mesma sala pesa; falhou, eles acordam): ' + (' · ' if len(g) == 1 else '; ').join(L) + '.'] if L else []


def _ao_largo(E, pid, d, L):
    """o teste do grupo todo que passa ao largo de quem está na sala (o `contornar SALA` e o `sair`). Passou: as linhas entram em L, a descida segue em `anda`, e None. Falhou: eles acordam (o R)"""
    MS = _MS(); sid = d['sala']; g = MS._grupo(E, pid, d); q, contra, mais = conta(E, pid, d, g); r = MS._manha().testa(E, q, 'escondido', contra=contra, o_que='passar ao largo deles', oculto=True, mais=mais)
    L.append(teste.diz(E, r)); ef = list(r.get('efeitos') or []) + [_mexe(E, pid, sid)]; MS._treina(d, g)
    if not r['passou']:
        d['lances'] = d.get('lances', 0) + MS.K.CUSTO['escondido'] * (1 if MS._ve(E, pid, d) else 2); return congela(E, pid, d, L, ef, q) if por_pouco(E, r) else acorda(E, pid, d, L, ef, f"Alguém vê {MS._pn(E, q)} no meio da sala")
    d.update(fase='anda', encontro=None, largo=list(dict.fromkeys(list(d.get('largo') or []) + [sid]))); MS._marca(E, pid, d, f"o grupo passa ao largo de quem está {MS._em(E, sid)}", mais=ef)
    L.append('O grupo passa ao largo, e ninguém se mexe.'); return None


def sai_dali(E, pid, d):
    """a saída fica do outro lado de quem está à frente? Só na entrada, para quem volta de dentro: com eles ali, `recuar` leva para dentro outra vez"""
    return d.get('fase') == 'encontro' and d['sala'] == estado.boca(E, d) and not na_saida(E, d, pid)      # (variedade)


def sai_calado(E, pid, d):
    """(o gancho do masmorra.sair) com gente na escada: quem não foi visto passa ao largo e sai (um gesto do grupo todo, como o `contornar`). Antes, quem se esgueirava por quem parou na escada
    não saía mais sem luta: `sair` mandava `recuar`, e `recuar` levava para dentro"""
    MS = _MS()
    if not sai_dali(E, pid, d): sys.exit('há gente à frente: `masmorra.py atacar` ou `recuar` (recuar é o jeito de sair dali)')
    if not escondido(d): sys.exit(f"há gente entre o grupo e a saída: `masmorra.py atacar`, ou `recuar` (para dentro; de volta, `masmorra.py ir {d['sala']} escondido` tenta passar sem ser visto)")
    estado.sem_luta(E); L = []
    if R := _ao_largo(E, pid, d, L): return R
    R = MS.sair(E, pid, rola=False); R['texto'] = '\n'.join([MS._txt(x) for x in L] + [R['texto']]); return R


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
    L = []
    if R := _ao_largo(E, pid, d, L): return R
    R = MS.ir(E, pid, para, escondido=True); d = json.loads(json.dumps(MS.descida(E['gente'][pid]) or {}))
    if d.get('sala') == sid and d.get('fase') == 'anda':    # parou na porta (a armadilha dela, achada): o grupo segue ali, escondido
        d.update(fase='encontro', encontro=enc); MS._marca(E, pid, d, 'o grupo para diante da porta, ainda sem ser visto'); R = segue(E, pid, R)
    R['texto'] = '\n'.join(MS._txt(x) for x in L) + '\n' + R['texto']; return R


def na_porta(alvo, calado=''):
    """(o gancho do masmorra.ir e do abrir) o que dá para fazer da armadilha achada na porta. `calado`: o ato de quem mexe sem ser visto; ali não se dispara de longe (o estalo acordaria a sala)"""
    if calado: return f"Sem ser visto: `masmorra.py desarmar`, ou `masmorra.py {calado} {alvo}` assim mesmo (ela dispara em quem abre)."
    return '`masmorra.py desarmar`, `disparar` (de longe), ou abra assim mesmo (ela dispara em quem abre).'


def volta_a_eles(E, pid, ant, L, visto):
    """(o gancho do recuo) a sala de trás ainda tem gente: quem o grupo contornou, ou quem ele nem chegou a ver, porque a armadilha o parou na entrada (antes, ele ficava ali de pé e ninguém
    aparecia). É entrar nela de novo: escondido, se ninguém o viu recuar; à vista, se vinha fugindo"""
    MS = _MS()
    if ant in (MS.descida(E['gente'][pid]).get('largo') or ()): L.append('Ali ainda está quem o grupo tinha contornado.')
    return MS._entra(E, pid, ant, L, escondido=not visto)


def na_saida(E, d, pid=None):
    """o grupo está na sala da entrada, e quem está à frente veio até ele (ou não há sala atrás): recuar dali é sair da masmorra. Quem entra na escada voltando de dentro e acha gente ali recua para dentro.
    Quem desceu pela porta que riscou, e por ela pode sair, também sai por ela"""
    enc = d.get('encontro') or {}; veio = d.get('anterior') in E['lugares']
    if enc and pid and not veio and d['sala'] != estado.boca(E, d): return __import__('unica_oficio').sai_pela_porta(E, pid, d)      # (variedade)
    return bool(enc) and d['sala'] == estado.boca(E, d) and bool(enc.get('vem') or not veio)      # (variedade)


def atras(E, pid, d):
    """(o gancho do masmorra.acerta e do recuar) a sala para onde vai quem perde o campo: a de onde veio. Com gente também nela, a primeira do caminho até a escada, se está livre: sem isto, entre dois
    bandos, fugir era ir de um ao outro sem fim, e não havia saída. Quem não veio de sala nenhuma (a porta riscada) vai pelo caminho que conhece, ou pela passagem que abrir. None: na entrada (é sair)"""
    MS = _MS(); sid = d['sala']; ant = d.get('anterior') if d.get('anterior') in E['lugares'] else None; r = MS._rota(E, pid, d)
    if ant and not MS.ocupada(E, ant): return ant
    if r == []: return None
    if r and not MS.ocupada(E, r[0]): return r[0]
    return ant or next(iter(r or [v for v in MS._viz(E, sid) if (MS.porta(E, sid, v) or {}).get('estado') not in ('trancada', 'emperrada')]), None)


def recuo_diz(E, pid, d):
    """para onde o `recuar` leva dali: 'sai da masmorra', 'volta à capela', 'volta à escada, onde ainda há gente' (a sala que o grupo contornou). Quem vai entrando recua para a escada, quem vem
    voltando recua para dentro, e a tela dizia a mesma frase nos dois"""
    MS = _MS(); v = d.get('anterior') if d.get('anterior') in E['lugares'] else None if na_saida(E, d, pid) else atras(E, pid, d)
    if na_saida(E, d, pid): return 'sai da masmorra'
    return f"volta {MS._a_nome(MS._nm(E, v))}" + (', onde ainda há gente' if v in (d.get('largo') or ()) and MS.ocupada(E, v) else '') if v else 'volta à sala de onde veio'


def recua_para_fora(E, pid, d, enc, jura_ef, quebraram):
    """(o gancho do masmorra.recuar) na entrada, recuar é sair. Quem não viu o grupo fica onde está, e o morto lento também; a fera, o povo e o dragão acordado que vêm atrás (a índole deles) fecham
    a saída, e a luta abre ali. Antes, com gente na escada, `recuar` mandava `sair`, `sair` mandava `recuar`, e só restava a luta"""
    MS = _MS(); L = [f"{x} quebra a Jura do Corpo de Pedra." for x in quebraram]
    MS._marca(E, pid, dict(json.loads(json.dumps(d)), fase='anda', encontro=None, armadilha=None), 'o grupo recua para fora', mais=jura_ef)
    if enc.get('viu') == 'eles':
        R = MS._persegue(E, pid, enc, d['sala'], L)
        if R and R['fase'] == 'encontro': L.append('Não dá para sair com eles em cima: a luta é na entrada.'); R = MS._luta_abre(E, pid, R['encontro']['inicio'], None, d['sala'], L)
        if R: return R
    R = MS.sair(E, pid, rola=False); R['texto'] = '\n'.join([MS._txt(x) for x in L] + [R['texto']]); return R


# ==================== 4. A MÃO NA BOLSA ====================
# O que fica na pessoa: sombra_mao {vila: [[dia, o que soma no alerta, a vítima, a prata]]} · sombra_tentou {vítima: dia} · sombra_preso {onde, vitima, multa, dia} · sombra_pego {vila: flagrantes}
# · sombra_multas {vila: multas aceitas} · sombra_fez {ato do dia de quem não tem prata: dia} · sombra_achado {dia, de, prata}
COMANDOS = ('furtar', 'multa', 'cepo', 'solta', 'recado', 'olheiro', 'achado', 'devolve')
PEGO = 'meteu a mão na bolsa alheia, e a guarda viu'      # a memória de quem viu (a mesa junta numa linha quem lembra só disto: junta)


def _mh(): import manha; return manha
def _nome(E, k): return E['gente'][k]['nome']
def _dia(E): return E['relogio']['dia']
def _dado(n): import secrets; return secrets.randbelow(n) + 1      # o dado do jogador, rolado uma vez


def _mundo(E, pid, o_que):
    """o que todo ato daqui pede: o mundo de verdade (gente que lembra, guarda que vigia), o personagem do jogador, e um lugar com gente. Devolve (a pessoa, o lugar)"""
    import gente
    if not gente.tem(E): sys.exit(f'{o_que} é do mundo de verdade, onde a gente lembra e a guarda vigia: a vila de teste não tem isso. Nada mudou.')
    if pid != estado.eu(E): sys.exit(f'{o_que} é do personagem: quem anda com ele não faz isso por ordem. Nada mudou.')
    p = estado.presente(E, pid, 'fazer isso'); lid = p['lugar']
    if E['lugares'][lid].get('tipo') not in M.POVOADOS: sys.exit(f'{o_que} pede rua e gente: {estado.em(E, lid)} não há. Nada mudou.')
    return p, lid


def _daqui(E, pid, bolsa=0):
    """quem tem nome e está aqui agora (sem viagem nem saída aberta), fora quem anda com ele, com pelo menos `bolsa` de prata"""
    import gente
    lid = estado.onde(E, pid); com = set(gente.companheiros(E, pid))
    return [k for k, q in E['gente'].items() if k != pid and k not in com and isinstance(q, dict) and q.get('estado') == 'vivo' and not q.get('jogador') and q.get('lugar') == lid
            and (q.get('moedas') or 0) >= bolsa and not estado.fora(E, k)]


def furtos(E, pid, lid):
    """os furtos que esta vila ainda sente: [dia, o que soma, a vítima, a prata]"""
    return [x for x in _dic(E['gente'][pid], 'mao').get(lid) or [] if isinstance(x, list) and len(x) == 4 and 0 <= _dia(E) - x[0] < TS.ALERTA_DIAS]


def alerta(E, pid, lid, amanha=False):
    """quanto todo furto está mais difícil naquela vila hoje (`amanha`: como fica quando o dia virar): o que cada furto da semana soma, e mais um tanto pelos de hoje"""
    return sum(x[1] + (TS.ALERTA_HOJE if x[0] == _dia(E) and not amanha else 0) for x in furtos(E, pid, lid) if not amanha or _dia(E) + 1 - x[0] < TS.ALERTA_DIAS)
def _al_diz(E, pid, lid): a, b = alerta(E, pid, lid), alerta(E, pid, lid, True); return f"+{a}" + (f' (amanhã, +{b})' if b != a else '')


def _alerta_ef(E, pid, lid, soma, vid=None, q=0):
    """o efeito de um furto a mais na conta da vila (as contas vencidas saem)"""
    m = {l: furtos(E, pid, l) for l in _dic(E['gente'][pid], 'mao') if furtos(E, pid, l)}
    return _poe(pid, 'mao', dict(m, **{lid: m.get(lid, []) + [[_dia(E), soma, vid, q]]}))


def conta_furto(E, pid, vid):
    """(o número, o mais, a bolsa é gorda?, [o que pesa]) da mão na bolsa de `vid`: a chance da lista e o dado leem daqui"""
    import gente, unica, tabelas_manha as TM
    v = E['gente'][vid]; lid = v['lugar']; F = TM.FURTO; gorda = (v.get('moedas') or 0) >= TS.FURTO_GORDA[0]; al = alerta(E, pid, lid)
    x = [(F['guarda'] if v.get('papel') in TS.FURTO_GUARDA else 0, 'vigia por ofício'), (TS.FURTO_GORDA[1] if gorda else 0, 'bolsa gorda'),
         (TS.FURTO_DESCONFIA[1] if gente.opiniao(E, vid, pid)[0] <= TS.FURTO_DESCONFIA[0] else 0, 'desconfia de você'), (al, 'o alerta da vila')]
    return T.cd(F['contra']) + T.passivo(v['atributos']['Percepção']) + sum(n for n, _ in x), int(unica.mod(E, E['gente'][pid], 'escondido', teste='furto', onde=lid) or 0), gorda, [f'{d} +{n}' for n, d in x if n]


def chance_furto(E, pid, vid):
    """(a chance de levar, a de ser pego: falhar por 5 ou mais), a conta do dado"""
    import tabelas_manha as TM
    c, mais, _, _ = conta_furto(E, pid, vid); ch = lambda n: _mh().chance(E, pid, 'furto', contra=n, mais=mais)[0]
    return ch(c), 1 - ch(c - TM.FALHA + 1)


def _leva(E, pid, d, gorda):
    """a prata que a mão tira com `d` no dado: 1d6 × (1 + metade do grau de manha), e mais a parte da bolsa gorda"""
    return int(d * (1 + _mh().grau(E['gente'][pid]) / 2) * (TS.FURTO_GORDA[2] if gorda else 1))


def _faixa(E, pid, gorda): return f"{max(1, _leva(E, pid, 1, gorda))} a {_leva(E, pid, 6, gorda)}"
def _bolsa(q): return 'gorda' if q >= TS.FURTO_GORDA[0] else 'magra' if q < TS.FURTO_MAGRA else ''
def _pc(x): return 'menos de 1%' if 0 < x < .005 else 'mais de 99%' if .995 < x < 1 else f"{round(100 * x)}%"      # nenhuma chance vira certeza no arredondado
def _papel(q): import gente, tabelas_regiao as R; return R.PAPEL_ELA.get(q['papel'], q['papel']) if gente._dela(q) else q['papel']


def _acha(E, pid, alvo):
    """o id de quem está aqui, pelo id ou pelo nome (sem ligar para acento nem caixa)"""
    import tabelas_unicas as U
    k = U.sem_acento(alvo); aqui = _daqui(E, pid)
    v = next((x for x in aqui if U.sem_acento(x) == k), None) or next((x for x in aqui if U.sem_acento(_nome(E, x)) == k), None)
    if v: return v
    if any(U.sem_acento(x) == k or U.sem_acento(q.get('nome', '')) == k for x, q in E['gente'].items() if isinstance(q, dict)): sys.exit(f'{alvo} não está aqui agora, ou anda com você: a mão só chega na bolsa de quem está por perto (`manha.py furtar` lista). Nada mudou.')
    sys.exit(f'não há "{alvo}" por aqui (`manha.py furtar` lista as bolsas de hoje). Nada mudou.')


def _hora(E):
    if E['relogio']['bloco'] not in TS.FURTO_HORAS: sys.exit('a esta hora a bolsa está em casa, atrás da porta: a mão na bolsa é de dia, das 8h às 20h. Nada mudou.')


def _quem_diz(E, pid, v, tag=''):
    """uma linha da lista das bolsas: quem (e o laço, se é da gente dele), a chance de levar e a de ser pego, e o que pesa"""
    import gente
    q = E['gente'][v]; laco = gente.lacos_de(E, pid).get(v); a, b = chance_furto(E, pid, v); _, _, gorda, pq = conta_furto(E, pid, v); bo = _bolsa(q.get('moedas') or 0)
    return f"- `manha.py furtar {v}`: {q['nome']}" + (f" ({gente.laco_diz(laco)})" if laco else '') + (f", {_papel(q)}" if q.get('papel') else '') + f": leva {_pc(a)}, é pego {_pc(b)}" + (f" · bolsa {bo}" if bo else '') + (f" ({', '.join(x for x in pq if 'bolsa gorda' not in x)})" if [x for x in pq if 'bolsa gorda' not in x] else '') + tag


def lista(E, pid):
    """`manha.py furtar` (só olha): as bolsas de hoje, a chance de cada uma, o alerta da vila e o preço de ser pego"""
    import tabelas_manha as TM
    p, lid = _mundo(E, pid, 'a mão na bolsa'); hoje = {k for k, d in _dic(p, 'tentou').items() if d == _dia(E)}; L = []
    vale = lambda v: (lambda a, b, m: a * m - TM.FURTO['pena'] * b * m)(*chance_furto(E, pid, v), min(E['gente'][v].get('moedas') or 0, _leva(E, pid, 3.5, (E['gente'][v].get('moedas') or 0) >= TS.FURTO_GORDA[0])))
    vs = sorted((v for v in _daqui(E, pid, 1) if v not in hoje), key=lambda v: (-vale(v), v)); fs = furtos(E, pid, lid)
    L.append(f"A MÃO NA BOLSA, {estado.em(E, lid)}: 1 bloco por tentativa, de dia, uma por pessoa por dia. A mão leva {_faixa(E, pid, False)} de prata; de bolsa gorda, {_faixa(E, pid, True)}.")
    if E['relogio']['bloco'] not in TS.FURTO_HORAS: L.append('A esta hora as bolsas estão em casa, atrás da porta: a lista vale para o dia, das 8h às 20h.')
    if fs: L.append(f"O alerta da vila: {_al_diz(E, pid, lid)} em toda bolsa daqui; cada furto pesa {TS.ALERTA_DIAS} dias, e o último some no Dia {max(x[0] for x in fs) + TS.ALERTA_DIAS}.")
    L += [_quem_diz(E, pid, v) for v in vs[:TS.LISTA]]
    if len(vs) > TS.LISTA: L.append(f"E mais {len(vs) - TS.LISTA} que rendem menos, contando o risco (`manha.py furtar NOME ver` diz a chance de qualquer um).")
    if not vs: L.append('Não há bolsa por perto que a mão ainda não tenha tentado hoje.')
    if hoje: L.append('Hoje já tentou: ' + ', '.join(_nome(E, k) for k in sorted(hoje) if k in E['gente']) + '.')
    L.append(f"Falhar por pouco: a mão volta vazia, e ninguém viu. Ser pego (falhar por {TM.FALHA} ou mais): a guarda, a multa de {TM.FURTO['pena']} vezes o que a mão levaria ou {TM.FURTO['preso_dias']} dias de cepo, e a vila lembra.")
    if (x := __import__('reinos').furto_diz(E, lid)): L[-1] = f"Falhar por pouco: a mão volta vazia, e ninguém viu. Ser pego (falhar por {TM.FALHA} ou mais): {x}; e a vila lembra."      # (variedade) fora de Belogar
    return '\n'.join(L)


def _fraqueza(E, p):
    """a classe dele tem a fraqueza da manha ("quem o pega lembra −3, não −2")?"""
    import classe
    return any('quem o pega lembra' in str((classe.ficha_de(E, p[c]['chave']) or {}).get('fraqueza', '')) for c in ('classe', 'classe2') if isinstance(p.get(c), dict) and p[c].get('chave') and not p[c].get('apagada'))


def furta(E, pid, alvo=None, ver=False):
    """`manha.py furtar [NOME] [ver]`: a mão na bolsa de alguém com nome. Um bloco; a prata sai da bolsa da vítima. Falhou por 5 ou mais: a guarda segura (a multa ou o cepo), e a vila lembra"""
    import ato, dons, gente, noticias, unica_gente, tabelas_manha as TM
    if not alvo: return lista(E, pid)
    p, lid = _mundo(E, pid, 'a mão na bolsa'); v = _acha(E, pid, alvo); b = E['gente'][v]; em = estado.em(E, lid)
    if ver: return _quem_diz(E, pid, v, ' · (só olha: nada foi rolado)' + ('' if E['relogio']['bloco'] in TS.FURTO_HORAS else ' · só de dia, das 8h às 20h: agora a bolsa está em casa'))
    unica_gente.nao_volta(E, pid, lid); _hora(E)
    if (nao := G.vale(E) and __import__('ramos').PARTES and __import__('ramos_altar').nao_furta(E, pid)): sys.exit(nao)      # (variedade) a Chave de Casa
    if _dic(p, 'tentou').get(v) == _dia(E): sys.exit(f"a mão já tentou a bolsa de {b['nome']} hoje: uma vez por pessoa por dia. Nada mudou.")
    if (b.get('moedas') or 0) < 1: sys.exit(f"a bolsa de {b['nome']} está vazia: não há o que levar. Nada mudou.")
    c, mais, gorda, pq = conta_furto(E, pid, v); a, pg = chance_furto(E, pid, v)
    r = _mh().testa(E, pid, 'furto', contra=c, o_que=f"a mão na bolsa de {b['nome']}", mais=mais); d = _dado(6); q = max(1, _leva(E, pid, d, gorda))
    ef = list(r.get('efeitos') or []) + [_poe(pid, 'tentou', dict({k: x for k, x in _dic(p, 'tentou').items() if x == _dia(E)}, **{v: _dia(E)})), ['pessoa', pid, 'treino.manha', 'soma', 1]]
    L = [f"A chance era {_pc(a)} de levar e {_pc(pg)} de ser pego" + (f" ({', '.join(pq)})" if pq else '') + '.', teste.diz(E, r)]
    if r['passou']:
        q = min(q, b['moedas']); soma = TS.ALERTA + (TS.ALERTA_GRANDE[1] if q >= TS.ALERTA_GRANDE[0] else 0)
        ef += [['pessoa', v, 'moedas', 'soma', -q], ['pessoa', pid, 'moedas', 'soma', q], _alerta_ef(E, pid, lid, soma, v, q)]
        _, pq_ = ato.passa(E, pid, 1, 'habilidade', texto=f"{p['nome']} tira {q} de prata da bolsa de {b['nome']}, {em}, e ninguém vê", mais=lambda i: ef, uso=('luta', 'manha'))
        L.append(f"A mão entra e sai: {q} de prata da bolsa de {b['nome']} (o dado: {d}). Ninguém viu. {b['nome']} ainda vai dar pela falta: o alerta da vila está em {_al_diz(E, pid, lid)}.")
    else:
        if r['falhou_feio']: ef.append(_alerta_ef(E, pid, lid, TS.ALERTA))      # o grito também põe a vila em alerta, com dono ou sem dono (o Casaco Vazio)
        _, pq_ = ato.passa(E, pid, 1, 'habilidade', texto=f"{p['nome']} ronda a bolsa de {b['nome']}, {em}", mais=lambda i: ef, uso=('luta', 'manha'))
        if not r['falhou_feio']: L.append(f"A hora não vem: {b['nome']} muda a bolsa de lado, e a mão volta vazia. Ninguém viu.")
        else: L.append(_flagra(E, pid, v, q, lid))
    s = _mh().sobe(E, pid)
    return '\n'.join(L) + (s if s.startswith(' (') else '\n' + s.lstrip('. ') + '.' if s else '') + (f"\nPAROU: {pq_}" if pq_ else '')


def _flagra(E, pid, v, q, lid):
    """a mão pega na bolsa: a vítima, a guarda e a vila lembram, a notícia corre, e a guarda segura o personagem até ele escolher (o Casaco Vazio responde antes)"""
    import dons, gente, noticias, unica_gente, tabelas_manha as TM
    p, b = E['gente'][pid], E['gente'][v]; em = estado.em(E, lid); G = TS.FURTO_PEGO; vez = 1 + sum(x for x in _dic(p, 'pego').values() if isinstance(x, int)); n = TM.FURTO['pena'] * q
    ef = [_poe(pid, 'preso', dict(onde=lid, vitima=v, multa=n, dia=_dia(E))), _poe(pid, 'pego', dict(_dic(p, 'pego'), **{lid: _dic(p, 'pego').get(lid, 0) + 1}))]
    ef += gente.lembra(E, v, pid, 'meteu a mão na minha bolsa', G['vitima_fraqueza'] if _fraqueza(E, p) else G['vitima']); viram = [v]
    for k in _daqui(E, pid):
        if k == v or not E['gente'][k].get('papel'): continue
        ef += gente.lembra(E, k, pid, PEGO, G['guarda'] if E['gente'][k]['papel'] in ('guarda', 'capitão') else G['vila']); viram.append(k)
    ef += noticias.nova(E, lid, f"{p['nome']} meteu a mão na bolsa de {b['nome']}, e a guarda viu, {em}", 1, ('crime',), quem=pid, ja=ef)
    if vez >= TS.ALCUNHA_FLAGRA: ef += dons.alcunha(E, pid, 'furto', lid, ja=ef, texto=f"{p['nome']} meteu a mão na bolsa alheia outra vez, e a guarda viu, {em}", viram=viram)
    t = unica_gente._falha(E, pid, ef, f"{b['nome']} sente a mão na bolsa e grita, e a guarda segura {p['nome']}", com=[v])
    return t + e_agora(E, pid)


def ganha_dono(E, pid, m):
    """(o gancho da virada da peça reconhecida, unica_gente._v_reconhece) a falha que o Casaco Vazio deixou sem dono ganha um, dias depois: a guarda diz qual peça o entregou, e a conta das vezes em que
    foi pego é a de hoje, não a do dia da falha. Devolve os efeitos dela"""
    pego = _dic(E['gente'][pid], 'pego'); ef = [list(x) for x in m['ef']]; k = next((x for x in ef if x[2] == 'marca.sombra_preso' and isinstance(x[4], dict)), None)
    if k: k[4] = dict(k[4], peca=m.get('peca') or 'a peça que ele largou'); lid = k[4]['onde']
    return [_poe(pid, 'pego', dict(pego, **{lid: pego.get(lid, 0) + 1})) if k and x[2] == 'marca.sombra_pego' else x for x in ef]


def e_agora(E, pid):
    """a escolha de quem a guarda segura, na linha de baixo da frase do flagrante ('' se ninguém o segura); quem respondeu `casaco nao` também a lê na hora"""
    if (x := __import__('reinos').furto(E, pid)): return '\n' + x      # (variedade) em Quitânia é nó, e nas Marés o cais cobra: ninguém fica preso
    return f"\n{_escolhe(E, pid)}" if presa(E) else ''


def _conta_da_guarda(p):
    """o que a guarda tem contra a pessoa (sombra_preso), inteiro; None se não há nada (a marca torta não prende ninguém, nem quebra a mesa)"""
    m = _m(p, 'preso'); return m if isinstance(m, dict) and isinstance(m.get('onde'), str) and isinstance(m.get('multa'), int) else None


def _vitima(E, m): return _nome(E, m['vitima']) if m.get('vitima') in E['gente'] else 'alguém'
def _por_que(E, m): return f"a mão na bolsa de {_vitima(E, m)}" + (f": alguém reconheceu {m['peca']}" if m.get('peca') else '')      # o que a guarda diz ao segurar


def _preso(E, pid):
    """o que a guarda tem contra ele, se ele está na vila que o segura; senão recusa com a frase"""
    m = _conta_da_guarda(E['gente'][pid])
    if not m: sys.exit('a guarda não segura ninguém. Nada mudou.')
    if estado.onde(E, pid) != m['onde']: sys.exit(f"é a guarda {estado.de(E, m['onde'])} que espera por isso: só lá. Nada mudou.")
    return m


def _pao(E, pid, lid): return 'a pão e água' if max(E['lugares'][lid]['estoque'].get('comida', 0), (E['gente'][pid].get('carga') or {}).get('comida', 0)) >= 1 else 'só a água: não há pão no celeiro da vila nem na sua carga'


def _escolhe(E, pid):
    """a escolha de quem foi pego, com o preço de cada saída"""
    import tabelas_manha as TM
    p = E['gente'][pid]; m = _conta_da_guarda(p); lid = m['onde']; pode = _dic(p, 'multas').get(lid, 0) < TS.MULTAS
    return 'ESCOLHA: ' + (f"`manha.py multa` ({m['multa']} de prata, que vão para o caixa {estado.de(E, lid)}; você tem {p['moedas']})" if pode else f"(a guarda daqui já aceitou a sua multa {TS.MULTAS} vezes, e não aceita mais)") \
        + f"{' ou' if pode else ''} `manha.py cepo` ({TM.FURTO['preso_dias']} dias na praça, {_pao(E, pid, lid)})."


def presa(E):
    """(o gancho do estado.sem_luta) a guarda segura o personagem, e ele ainda não escolheu: a frase da tranca. None se ninguém o segura (longe daquela vila, ela só espera)"""
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None; m = _conta_da_guarda(p)
    if not m or p.get('estado') != 'vivo' or estado.onde(E, pid) != m['onde']: return None
    if G.vale(E) and __import__('ramos').PARTES and __import__('ramos_altar').em_asilo(E, pid): return None      # (variedade) o asilo do Altar
    return f"a guarda segura {p['nome']} ({_por_que(E, m)}): nada mais anda antes da escolha. {_escolhe(E, pid)} (A cena mudou? O Mestre solta: `manha.py solta \"por quê\"`.)"


PANO = '`manha.py casaco larga=prata`, `manha.py casaco larga=PEÇA` (uma que ele veste) ou `manha.py casaco nao` (veem quem foi).'
def _pano(p): import unica_gente; m = unica_gente._u(p, 'casaco'); return m if isinstance(m, dict) and isinstance(m.get('onde'), str) else None


def tranca(E):
    """(o gancho do estado.sem_luta) o que segura tudo até o jogador escolher: a guarda, ou a mão que fechou no pano de quem tem o Casaco Vazio (sem a tranca, o dia virava e a guarda o pegava calada)"""
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None; m = _pano(p) if p and p.get('estado') == 'vivo' else None
    return presa(E) or (f"a mão fechou no pano de {p['nome']}, {estado.em(E, m['onde'])}: nada mais anda antes da resposta. {PANO}" if m else None) or G.primeiro('ato.tranca', E)      # (variedade) a cela, o cativeiro


def multa(E, pid):
    """`manha.py multa`: paga à vila três vezes o que a mão levaria; não custa tempo"""
    m = _preso(E, pid); p = E['gente'][pid]; lid = m['onde']; k = _dic(p, 'multas').get(lid, 0)
    if k >= TS.MULTAS: sys.exit(f"a guarda {estado.de(E, lid)} já aceitou a multa de {p['nome']} {TS.MULTAS} vezes: agora, só o cepo (`manha.py cepo`). Nada mudou.")
    if p['moedas'] < m['multa']: sys.exit(f"a multa é de {m['multa']} de prata, e {p['nome']} tem {p['moedas']}: sem ela, é o cepo (`manha.py cepo`). Nada mudou.")
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'moedas', 'soma', -m['multa']], ['estoque', lid, 'prata', 'soma', m['multa']], _poe(pid, 'preso', None), _poe(pid, 'multas', dict(_dic(p, 'multas'), **{lid: k + 1}))],
                  onde=lid, quem=[pid], texto=f"{p['nome']} paga {m['multa']} de prata de multa pelo furto, {estado.em(E, lid)}")
    return f"{p['nome']} paga {m['multa']} de prata ao caixa {estado.de(E, lid)}, e a guarda solta o braço." + (' Da próxima vez, ela avisa, é o cepo.' if k + 1 >= TS.MULTAS else '')


def cepo(E, pid):
    """`manha.py cepo`: três dias na praça, a pão e água, à vista de todos: a alcunha de Mão-Leve nasce ali e corre a estrada"""
    import ato, dons, tabelas_manha as TM
    m = _preso(E, pid); p = E['gente'][pid]; lid = m['onde']; n = TM.FURTO['preso_dias']; ef = [_poe(pid, 'preso', None)]
    if (x := estado.da_etapa('quedas')) and (t := x.cepo(E, pid, lid)): return t      # (variedade) o terceiro cepo na mesma vila em um ano é cela
    pao = _pao(E, pid, lid); outra = None
    ef += dons.alcunha(E, pid, 'furto', lid, ja=ef, texto=f"{p['nome']} passou {n} dias no cepo por furto, {estado.em(E, lid)}")
    estado.aplica(E, 'habilidade', ef, onde=lid, quem=[pid], texto=f"{p['nome']} vai para o cepo {estado.de(E, lid)}: {n} dias, por furto")
    def mais(i):
        q = E['gente'][pid]; fome = q['corpo']['fome']
        if not fome or (E['relogio']['bloco'] != TS.CEPO_COME and fome < TS.CEPO_FOME): return []
        de = ['estoque', lid, 'comida', 'soma', -1] if E['lugares'][lid]['estoque'].get('comida', 0) >= 1 else ['pessoa', pid, 'carga.comida', 'soma', -1] if (q.get('carga') or {}).get('comida', 0) >= 1 else None
        return [de, ['pessoa', pid, 'fome', 'soma', M.REFEICAO]] if de else []
    for _ in range(n * M.BLOCOS_DIA):
        if E['gente'][pid]['estado'] != 'vivo': break
        ato.passa(E, pid, 1, 'esperar', dorme='chao' if E['relogio']['bloco'] in TS.CEPO_DORME else None, texto=f"{p['nome']} no cepo", para=False, mais=mais)
        if presa(E): outra = _vitima(E, _conta_da_guarda(E['gente'][pid])); estado.aplica(E, 'habilidade', [_poe(pid, 'preso', None)], onde=lid, quem=[pid], texto=f"{p['nome']} já está no cepo: os dias de agora pagam também a mão na bolsa de {outra}")      # a peça largada foi reconhecida nesses dias
    if E['gente'][pid]['estado'] != 'vivo': return f"{p['nome']} morreu no cepo {estado.de(E, lid)}, antes de os {n} dias acabarem."
    return f"{n} dias no cepo {estado.de(E, lid)}, {pao}, com a praça inteira passando. " + (f"No meio deles alguém reconheceu a peça que ele largou, e estes dias pagam também a mão na bolsa de {outra}. " if outra else '') + (f"Agora o chamam de Mão-Leve, e o nome corre a estrada. " if any(a.get('tipo') == 'furto' for a in dons.alcunhas(E['gente'][pid])) else '') + f"A guarda solta {p['nome']}: a conta com a vila está paga; a memória dela, não."


def solta(E, pid, por=''):
    """`manha.py solta "por quê"`: a mão do Mestre, quando a cena mudou (a fuga, a luta com a guarda, alguém que falou por ele): tira a tranca, e o porquê fica no registro"""
    if not isinstance(_m(E['gente'][pid], 'preso'), dict): sys.exit('a guarda não segura ninguém. Nada mudou.')
    if not por.strip(): sys.exit('diga por quê: `manha.py solta "o mercador falou por ele"`. Nada mudou.')
    estado.aplica(E, 'mestre', [_poe(pid, 'preso', None)], onde=estado.onde(E, pid), quem=[pid], texto=f"a guarda solta {_nome(E, pid)}: {por.strip()}"); return f"A guarda solta {_nome(E, pid)}: {por.strip()}."


# ==================== 5. SEM PRATA ====================
def _pobre(E, pid, k, o_que):
    """o que os três atos pedem: um de cada por dia. Devolve (a pessoa, o lugar, o efeito que marca o dia)"""
    p, lid = _mundo(E, pid, o_que)
    if _dic(p, 'fez').get(k) == _dia(E): sys.exit(f'{o_que} é um por dia, e o de hoje já foi. Nada mudou.')
    return p, lid, _poe(pid, 'fez', dict({x: d for x, d in _dic(p, 'fez').items() if d == _dia(E)}, **{k: _dia(E)}))


def _paga(E, pid, de, n):
    """a paga miúda, da bolsa de quem manda: conta na jornada do dia, como o serviço da vila"""
    import ato
    return [['pessoa', de, 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n], ['pessoa', pid, 'marca.jornada_dia', 'poe', _dia(E)], ['pessoa', pid, 'marca.jornada', 'poe', ato.jornada(E, pid) + 1]]


def _jornada(E, pid):
    import ato
    if ato.jornada(E, pid) >= M.JORNADA: sys.exit(f'a jornada de hoje acabou ({M.JORNADA} blocos pagos por dia): ninguém mais paga serviço hoje (`manha.py achado` ainda pode). Nada mudou.')


def _de_quem(E, pid, chave, so=None):
    """(quem manda, outro daqui) pelo acaso do mundo: alguém com a bolsa que paga, e que não quer mal a ele"""
    import gente
    vs = [k for k in _daqui(E, pid, TS.PAGA_DE) if E['gente'][k].get('papel') != 'criança' and gente.opiniao(E, k, pid)[0] > TS.FURTO_DESCONFIA[0]]; s = estado.sorte(E, f'{chave}|{pid}')
    if not vs: sys.exit('ninguém aqui tem prata para isso, ou ninguém confia em você. Nada mudou.')
    a = s.choice([k for k in vs if E['gente'][k].get('papel') == so] or vs); os_ = [k for k in _daqui(E, pid) if k != a]
    return a, (s.choice(os_) if os_ else None), s


def _uma_vez(E, quem, pid, o_que, peso):
    """a memória que cada um guarda uma vez só"""
    import gente
    return [] if any(isinstance(m, dict) and m.get('de') == pid and m.get('o_que') == o_que for m in E['gente'][quem].get('memoria') or []) else gente.lembra(E, quem, pid, o_que, peso)


def recado(E, pid):
    """`manha.py recado`: o caminho honesto: um bloco, a paga do diarista da bolsa de quem manda, e quem mandou lembra"""
    import ato
    p, lid, fez = _pobre(E, pid, 'recado', 'o recado')
    if E['relogio']['bloco'] == TS.RECADO_NUNCA: sys.exit('de madrugada ninguém manda recado (`manha.py olheiro` e `manha.py achado` ainda podem). Nada mudou.')
    _jornada(E, pid); a, b, s = _de_quem(E, pid, 'recado'); q = min(TS.RECADO, E['gente'][a]['moedas'])
    diz = s.choice(TS.RECADO_DIZ).format(a=_nome(E, a), b=_nome(E, b) if b else 'a última casa da rua')
    ef = _paga(E, pid, a, q) + [fez] + _uma_vez(E, a, pid, 'levou o meu recado, e não abriu', TS.RECADO_LEMBRA) + (__import__('ramos_mundo').soma_ef(E, pid, {'manha_para': (a, 1)}) if G.vale(E) else [])
    _, pq = ato.passa(E, pid, 1, 'trabalhar', esforco='leve', texto=f"{p['nome']} {diz}", mais=lambda i: ef)
    return f"{p['nome']} {diz}. {_nome(E, a)} paga {q} de prata, da própria bolsa." + (f" PAROU: {pq}" if pq else '')


def _testa_olho(E, pid, qual):
    """(o teste, o número) do olheiro e do achado, os dois pelo olho"""
    return (('atencao', T.cd(TS.OLHEIRO_CD)) if qual == 'olheiro' else ('achar', T.cd(TS.ACHADO_CD)))


def chance_olho(E, pid, qual): t, c = _testa_olho(E, pid, qual); return _mh().chance(E, pid, t, contra=c)[0]


def olheiro(E, pid):
    """`manha.py olheiro`: o caminho torto: um bloco vigiando a rua para quem não quer ser visto. Falhou por 5 ou mais: a guarda viu quem vigiava"""
    import ato, gente
    p, lid, fez = _pobre(E, pid, 'olheiro', 'o olheiro'); _jornada(E, pid); a, _, s = _de_quem(E, pid, 'olheiro', 'ladino'); q = min(TS.OLHEIRO, E['gente'][a]['moedas']); ch = chance_olho(E, pid, 'olheiro')
    t, c = _testa_olho(E, pid, 'olheiro'); r = _mh().testa(E, pid, t, contra=c, o_que='vigiar a rua'); diz = s.choice(TS.OLHEIRO_DIZ).format(a=_nome(E, a)); ef = list(r.get('efeitos') or []) + [fez]
    L = [f"A chance era {_pc(ch)}.", teste.diz(E, r)]
    if r['passou']: ef += _paga(E, pid, a, q) + _uma_vez(E, a, pid, 'vigiou a rua para mim, e calou', TS.RECADO_LEMBRA) + (__import__('ramos_mundo').soma_ef(E, pid, {'manha_para': (a, 1)}) if G.vale(E) else []); L.append(f"{p['nome']} {diz}. {_nome(E, a)} paga {q} de prata, da própria bolsa, e ninguém fala mais nisso.")
    elif not r['falhou_feio']: L.append(f"{p['nome']} {diz}, mas a guarda dobra a esquina antes do aviso: {_nome(E, a)} desiste, e quem não avisa não recebe.")
    else:
        gs = [k for k in _daqui(E, pid) if E['gente'][k].get('papel') in ('guarda', 'capitão')]
        for k in gs: ef += gente.lembra(E, k, pid, 'andava de olheiro para gente que não presta', TS.OLHEIRO_PEGO)
        ef.append(_alerta_ef(E, pid, lid, TS.ALERTA)); L.append(f"{p['nome']} {diz}, e a guarda vê quem está vigiando: não prende, mas lembra. Sem paga, e o alerta da vila contra o furto sobe {TS.ALERTA}.")
    _, pq = ato.passa(E, pid, 1, 'trabalhar', texto=f"{p['nome']} vigia a rua para {_nome(E, a)}, {estado.em(E, lid)}", mais=lambda i: ef)
    return '\n'.join(L) + (f"\nPAROU: {pq}" if pq else '')


def achado(E, pid):
    """`manha.py achado`: um bloco de olho no chão da praça: a moeda que caiu da bolsa de alguém com nome. Dá para devolver no mesmo dia (`manha.py devolve`)"""
    import ato
    p, lid, fez = _pobre(E, pid, 'achado', 'o achado'); vs = _daqui(E, pid, TS.PAGA_DE); s = estado.sorte(E, f'achado|{pid}')
    if not vs: sys.exit('ninguém aqui tem bolsa de onde caia moeda. Nada mudou.')
    a = s.choice(vs); ch = chance_olho(E, pid, 'achado'); t, c = _testa_olho(E, pid, 'achado'); r = _mh().testa(E, pid, t, contra=c, o_que='achar moeda no chão da praça'); ef = list(r.get('efeitos') or []) + [fez]
    L = [f"A chance era {_pc(ch)}.", teste.diz(E, r)]
    if r['passou']:
        q = min(_dado(TS.ACHADO), E['gente'][a]['moedas']); ef += [['pessoa', a, 'moedas', 'soma', -q], ['pessoa', pid, 'moedas', 'soma', q], _poe(pid, 'achado', dict(dia=_dia(E), de=a, prata=q, onde=lid))]
        L.append(f"{q} de prata {s.choice(TS.ACHADO_DIZ).format(a=_nome(E, a))}: é de {_nome(E, a)}, que ainda não deu pela falta. Fica com {p['nome']}, ou volta para o dono (`manha.py devolve`, hoje).")
    else: L.append('Só lama, casca de noz e um botão.')
    _, pq = ato.passa(E, pid, 1, 'habilidade', texto=f"{p['nome']} procura moeda no chão da praça, {estado.em(E, lid)}", mais=lambda i: ef)
    return '\n'.join(L) + (f"\nPAROU: {pq}" if pq else '')


def devolve(E, pid):
    """`manha.py devolve`: a moeda achada hoje volta para o dono, e ele lembra (uma vez por pessoa). Não custa tempo"""
    p, lid = _mundo(E, pid, 'devolver'); m = _m(p, 'achado')
    if not isinstance(m, dict) or m.get('dia') != _dia(E) or m.get('onde') != lid or not isinstance(m.get('prata'), int): sys.exit('não há moeda achada hoje, aqui, para devolver. Nada mudou.')
    a, q = m.get('de'), m['prata']
    if a not in _daqui(E, pid): sys.exit(f"{_nome(E, a) if a in E['gente'] else 'o dono'} não está mais aqui: a moeda fica. Nada mudou.")
    if p['moedas'] < q: sys.exit(f"{p['nome']} já não tem os {q} de prata para devolver. Nada mudou.")
    ef = _uma_vez(E, a, pid, 'achou a minha prata, e devolveu', TS.DEVOLVE)
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'moedas', 'soma', -q], ['pessoa', a, 'moedas', 'soma', q], _poe(pid, 'achado', None)] + ef, onde=lid, quem=[pid, a], texto=f"{p['nome']} devolve {q} de prata a {_nome(E, a)}")
    return f"{p['nome']} põe {q} de prata na mão de {_nome(E, a)}. " + ('Conta, conta de novo, e olha para quem devolveu: isso fica.' if ef else 'Agradece: não é a primeira vez.')


# ==================== 6. A MESA ====================
def _caminhos(E, pid):
    """os três caminhos de quem está sem prata, os que ainda valem hoje, com a chance de cada um"""
    import ato
    fez = {k for k, d in _dic(E['gente'][pid], 'fez').items() if d == _dia(E)}; paga = ato.jornada(E, pid) < M.JORNADA; x = []
    if paga and 'recado' not in fez and E['relogio']['bloco'] != TS.RECADO_NUNCA: x.append(f"`manha.py recado` (honesto, {TS.RECADO} de prata)")
    if paga and 'olheiro' not in fez: x.append(f"`manha.py olheiro` (torto, {TS.OLHEIRO}, {_pc(chance_olho(E, pid, 'olheiro'))})")
    if 'achado' not in fez: x.append(f"`manha.py achado` (1 a {TS.ACHADO}, {_pc(chance_olho(E, pid, 'achado'))})")
    return x


def mesa(E):
    """UMA linha, e só quando importa hoje: a guarda que segura (ou espera) o personagem; o alerta da vila; os três caminhos de quem está sem prata"""
    import gente
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or not gente.tem(E): return []
    m = _conta_da_guarda(p); lid = estado.onde(E, pid)
    if m and lid == m['onde']: return [f"**A GUARDA SEGURA VOCÊ** ({_por_que(E, m)}). {_escolhe(E, pid)}"]
    x = [f"**A guarda {estado.de(E, m['onde'])} espera você** pela mão na bolsa de {_vitima(E, m)}: ao voltar lá, a multa ({m['multa']} de prata) ou o cepo."] if m and m['onde'] in E['lugares'] else []
    if estado.fora(E, pid) or E['lugares'].get(lid, {}).get('tipo') not in M.POVOADOS: return x
    al = alerta(E, pid, lid)
    if al: x.append(f"**De olho na bolsa:** a vila deu pela falta, e aqui o dado de todo furto tem de vencer um número maior: {_al_diz(E, pid, lid)} (o último some no Dia {max(y[0] for y in furtos(E, pid, lid)) + TS.ALERTA_DIAS}).")
    if p['moedas'] < TS.POBRE:
        c = _caminhos(E, pid)
        if c: x.append('**Sem prata**, 1 bloco cada: ' + ' · '.join(c) + '.')
    return [' '.join(x)] if x else []


def so_mestre(E):
    """o que a vila ainda não sabe: de quem falta prata, e desde quando"""
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict): return []
    x = [f"{_nome(E, y[2])} deu pela falta de {y[3]} (Dia {y[0]})" for y in furtos(E, pid, estado.onde(E, pid)) if y[2] in E['gente']]
    return ['furtos sem dono aqui (ninguém sabe quem foi): ' + ' · '.join(x)] if x else []


def junta(L):
    """(o gancho do gente.mesa) quem lembra só do mesmo flagrante, ou só ouviu falar da mesma alcunha (a do Mão-Leve, a do feito primeiro), sai numa linha só: "Aldo, Berta e mais 30": senão a
    praça inteira virava página (a fama do feito enchia 31 linhas iguais)"""
    import collections, re
    fama = lambda x: ';' not in x and re.search(r' \W ouviu falar de ', x); le = [re.match(r'- ([^:(]+): (.*)$', x) for x in L]; vezes = collections.Counter(m.group(2) for m in le if m)
    g = {}; out = []
    for x, m in zip(L, le):
        k = m.group(2) if m and (PEGO in x or fama(x) or vezes[m.group(2)] > 1) else None      # (a junção) e quem lembra exatamente da mesma coisa ("disse não quando eu bati à porta") também
        if not k: out.append(x); continue
        if k not in g: g[k] = [len(out), []]; out.append(None)
        g[k][1].append(m.group(1))
    for k, (i, ns) in g.items():
        ate = 3 if PEGO in k or fama('- x: ' + k) else 8      # a fama e o flagrante são da praça inteira: três nomes bastam; a memória igual diz até oito
        if len(ns) > 1: k = next((b + k[len(a):] for a, b in TS.JUNTOS.items() if k.startswith(a)), k).replace(' ouviu falar de', ' ouviram falar de')
        out[i] = '- ' + (ns[0] if len(ns) == 1 else ', '.join(ns[:-1]) + ' e ' + ns[-1] if len(ns) <= ate else f"{', '.join(ns[:3])} e mais {len(ns) - 3}") + ': ' + k
    return out


# ==================== 7. A LINHA DE COMANDO ====================
def palavras(script, pos, op):
    """(o gancho do masmorra.main) a palavra que o comando não conhece RECUSA com a frase: antes, `ir SALA escondda` andava às claras, `sair blocos=9` saía, e ninguém dizia nada. Devolve as
    palavras, com as fixas na grafia certa (`escondida` vale por `escondido`)"""
    import tabelas_unicas as U
    import tabelas_palavras; c = pos[0] if pos else None; v = (TS.PALAVRAS.get(script) or {}).get(c) or tabelas_palavras.PALAVRAS.get(script, {}).get(c)      # (as dos outros scripts, no tabelas_palavras.py)
    if v is None: return pos
    livres, fixas, ops, uso = v; out = [pos[0]]; n = 0
    def nao(x): sys.exit(f'não entendi "{x}": `{script}.py {uso}`. Nada mudou.')
    for x in (y for y in pos[1:] if y.strip()):
        s = U.sem_acento(x); f = next((y for y in fixas if s == y or (y == 'escondido' and s.startswith('escondid')) or (y == '#' and s.isdigit())), None)
        if f: out.append(x if f == '#' else f)
        elif n < livres: n += 1; out.append(x)
        else: nao(x)
    for k, x in op.items():
        if k not in ops and k not in ('quem', 'por'): nao(f'{k}={x}')
    return out


_LE = {}


def _le(f):
    """as palavras que a função conhece: os nomes dos parâmetros dela e o que ela pede pelo nome (`x.get('dias')`), também nas de dentro"""
    import inspect
    c = getattr(inspect.unwrap(f), '__code__', f) if callable(f) else f
    if c not in _LE: _LE[c] = set(c.co_varnames[:c.co_argcount + c.co_kwonlyargcount]) | {y for y in c.co_consts if isinstance(y, str)}.union(*[_le(y) for y in c.co_consts if hasattr(y, 'co_consts')])
    return _LE[c]


def das_unicas(script, ordem, f, resto, onde, op, uso=None):
    """(unica_gente.comando, unica_oficio.ordem) o que sobra na ordem de uma única: a palavra a mais, se a função não lê o `onde` (as soltas), e a opção que nenhuma única conhece"""
    import unica, unica_gente, unica_oficio
    if onde not in _le(f): sobrou(script, resto, uso or ordem)
    if not op: return
    if 'todas' not in _LE: _LE['todas'] = set().union(*[_le(g) for m in (unica, unica_gente, unica_oficio) for g in list(vars(m).values()) + list(unica.FEITAS.values()) if hasattr(g, '__code__')])
    sobrou(script, [f'{k}={v}' for k, v in op.items() if k not in _LE['todas'] and k not in ('quem', 'por')], uso or ordem)


def sobrou(script, resto, uso):
    """(quem lê as palavras a seu modo: a peça da forja, a da mesa de runas) o que ficou sem dono recusa com a mesma frase"""
    if resto: sys.exit(f'não entendi "{" ".join(map(str, resto))}": `{script}.py {uso}`. Nada mudou.')


def que_luz(E, pid):
    """(o gancho do masmorra.main) `masmorra.py luz` sem dizer qual SÓ MOSTRA a luz do grupo e o que há para acender (antes, apagava)"""
    MS = _MS(); p, d = MS._minha(E, pid); g = MS._grupo(E, pid, d); t = [c for c in g if (E['gente'][c].get('carga') or {}).get('tocha', 0) >= 1]; f = [c for c in g if MS._sabe_luz(E['gente'][c])]
    x = ([f"`masmorra.py luz tocha` ({MS._e(MS._pn(E, c) + ' leva ' + str(E['gente'][c]['carga']['tocha']) for c in t)})"] if t else []) + (["`masmorra.py luz feitiço` (" + MS._e(MS._pn(E, c) for c in f) + ')'] if f else []) + (['`masmorra.py luz nada` (apaga)'] if (d.get('luz') or {}).get('tipo') else [])
    return MS._txt(f"A luz do grupo: {MS._luz_diz(E, d.get('luz'))}." + (' ' + ' · '.join(x) if x else ' Ninguém leva tocha nem sabe o feitiço.') + ' (só olhou: nada mudou)')


def comando(pos, op):
    """(o gancho do manha.main) os atos da mão na bolsa e do dia sem prata: faz, grava ANTES de falar, e diz"""
    import ato
    pos = palavras('manha', pos, op)
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E); w, r = pos[0], list(pos[1:])
    if pid not in E['gente']: sys.exit(f'não há a pessoa "{pid}". Nada mudou.' if pid else 'não há personagem. Nada mudou.')
    antes = E['relogio']['eventos']
    if w == 'furtar': t = furta(E, pid, ' '.join(x for x in r if x != 'ver') or None, 'ver' in r)
    elif w == 'solta': t = solta(E, pid, ' '.join(r))
    else: t = dict(multa=multa, cepo=cepo, recado=recado, olheiro=olheiro, achado=achado, devolve=devolve)[w](E, pid)
    if E['relogio']['eventos'] == antes: print(t); return      # só olhou
    estado.grava(E); print(t); print(ato.ultima_linha(E, pid))
