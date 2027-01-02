#!/usr/bin/env python3
"""provas_feiticos.py [N] [fe1 fe5 ...] — O BANCO DA SEGUNDA LEVA DA MAGIA (a frente MAGIA da equipe; a regra: projeto/etapa_310/regra_magia.md).

FE1  A FRASE E O FEITIÇO, NA LUTA: cada feitiço novo de luta, mandado pela ordem que a mesa escreve, faz cada coisa que a frase dele diz, e nada do que ela nega.
FE2  A FRASE E O FEITIÇO, NA CENA: cada feitiço de cena e cada truque novo, pelo comando de verdade (`magia_mundo.py lancar ...`), faz o que diz, cobra a Mana e recusa antes de gastar.
FE3  A COMBINAÇÃO: molhado, breu, casca e escuro com cada elemento: a média do dano é a da frase, o que prende prende, o que se gasta se gasta; e sem a cena armada a luta é a de sempre, dado por dado.
FE4  O FEITIÇO DO SEU JEITO: faz-se por comando, com nome; cada ganho e cada perda mudam o que dizem; o nome repetido é recusado; e em nenhum caso ele vence o de sempre em toda cena (N duelos).
FE5  A ÚLTIMA LIÇÃO: quem nasce tem a pergunta aberta; a letra, o nome por extenso e o comando a aplicam; aplicada, a pergunta fecha, e nada rola.
FE6  QUEM ENSINA: no mundo que nasce e no save que já existia, nenhum feitiço novo fica sem gente, escrito, santuário ou ermo que o ensine.
FE7  A ENTRADA (`entrada/magia`): a prata, a matéria e a gente são as mesmas; a segunda vez recusa; sem o marco, a rua fica calada; o estado é inteiro.
FE8  CURTO OU CHEIO: a tabela inteira pela ordem (a Mana, o turno, o que muda), as recusas, só quem o jogador comanda, e a linha da mesa só na cena que o pede.
FE9  O MAGO QUE NÃO ANDA SOZINHO: sem ordem, ele segura e a luta pergunta; lançado o feitiço, segura e pergunta; quem luta com o aço segue como antes, dado por dado.
FE10 O NOME COMO SE ESCREVE: com espaço, com hífen, sem acento, com maiúscula, na luta e fora dela; a poção também; o que não existe é recusado com o parecido.
FE11 A LIÇÃO DE MAGIA: quem criou o personagem não cobra o primeiro feitiço; o pedido ganho na fala vale (de graça, ou a troca pela letra); o "não" dura; a ficha de quem não é mago diz quem ensina.
FE12 O GRAU 5 COM O PREÇO DITO: a ordem com `preco=` sai e cobra; sem ele pergunta; a mesa escreve a ordem inteira.
FE13 DOIS QUE FEREM: toda build de quem luta com a magia nasce com dois feitiços de dano ou mais, e a oferta os diz.
FE14 O QUE É DO MESTRE FICA COM ELE: a mesa não aponta a maldição escondida, nem o fio de cabelo entrega quem tem mão na magia; nenhuma frase velha ficou; e a regra escrita diz os números que o motor cobra.
FE15 A FAIXA (N lutas por linha): nenhum feitiço novo soma mais de 15 pontos sozinho, no kit e na cena dele, nem o do seu jeito que saiu dele; nenhum cheio passa de 15 sobre o curto, nem perde mais de 10 na cena em que a mesa o mostra.
FE16 A MESA SÓ OFERECE O QUE FARIA: em oito cenas de cada tradição, toda ordem de magia que a mesa escreve é aceita e faz alguma coisa; o que não faria nada some da mesa, e escrito à mão é recusado sem gastar.
FE17 O QUE O JOGADOR DE MAGIA ACHOU: cada linha é um defeito visto na mão de quatro magos jogados dia a dia (a tela que calava ou prometia, a frase torta, a ordem que não servia).
Sem nome, roda todas; N (60) só pesa na FE4 e na FE15."""
import contextlib, copy, io, json, os, re, sys, tempfile
import tabelas as T, tabelas_magia as TM, tabelas_feiticos as TF, tabelas_magia_mundo as W, tabelas_mundo as M, tabelas_build as TB
import agora, criaturas, estado, leva_magia as LM, luta, magia as MG
import provas as P, provas_build as PB
from provas_build import quieto, recusa, nascido, mundo, _cli, _abre

R = P.R; gm = P.gm; EU = 'a maga'
def _fim(nome, R_): mau = [k for k, v in R_.items() if not v]; return (nome, f"{len(R_)} conferidas" + (f': ERRADO ({len(mau)}): ' + ' · '.join(mau[:8]) if mau else ''), not mau)
def prata(E): return sum(p.get('moedas') or 0 for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())


# ---------- a luta de prova ----------
def cena(sabe, trad=None, meus=None, inim=None, pos=None, seed=1, **kw):
    """(a luta, quem lança): a maga de mão alta que o jogador comanda, o Aldo do aço ao lado dela, e dois do outro lado; `pos` põe cada um na casa que a prova pede"""
    sabe = [sabe] if isinstance(sabe, str) else list(sabe); t = trad or next(T.FEITICOS[k]['de'] for k in sabe if T.FEITICOS[k]['de'] != 'todas'); luta.semente(seed)
    a = P.lanc5L(t, sabe, EU, controla=True); S = luta.nova([a] + ([gm('o Aldo')] if meus is None else meus), [gm('b1'), gm('b2')] if inim is None else inim, quieto=False, **{**dict(inicio='perto', ermo=['pantera'] * 3), **kw})
    for nm, x in (pos or {}).items(): luta.por_nome(S, nm)['x'] = x
    S['r'] = 1; f = luta.por_nome(S, EU); f['mana'] = f['mana_max'] = 40; return S, f
def q(S, nm): return luta.por_nome(S, nm)
def est(S, nm, k): return (q(S, nm).get('est') or {}).get(k)
def turno(S, f): i = len(S['log']); luta._turno(S, f); return '\n'.join(S['log'][i:])      # só o turno desta pessoa: o que se vê é o feitiço, e não a briga em volta
def manda(S, o): return recusa(luta.ordem, S, f'{EU}: {o}')


def sai(k, ordem, ok, turnos=1, antes=None, n=80, mais=(), **kw):
    """manda a ordem e roda o turno de quem lança, de semente em semente, até o dado pegar como a prova pede (ok(S, f, texto)); None se nunca"""
    for sd in range(1, n + 1):
        S, f = cena([k] + list(mais), seed=sd, **kw)
        if antes: antes(S, f)
        r = manda(S, ordem)
        if r: return S, f, 'RECUSA ' + r
        t = '\n'.join(turno(S, f) for _ in range(turnos))
        if ok(S, f, t): return S, f, t
    return None
def media(k, cena_, alvo='b1', n=150, ordem=None):
    """a média do dano do feitiço k no alvo, só dos lances que pegam sem crítico, com a cena armada por cena_(S, f)"""
    v = []
    for sd in range(1, n + 1):
        S, f = cena(k, seed=sd, pos={EU: 0, 'o Aldo': 9, 'b1': 3, 'b2': 12}); e = q(S, alvo); e['pvmax'] = e['pv'] = 5000; cena_(S, f); manda(S, ordem or f"lancar {k} {'casa 3' if TM.FEITICOS[k]['tipo'] == 'area' else 'em ' + alvo}")
        t = '\n'.join(turno(S, f) for _ in range(2 if T.FEITICOS[k]['grau'] in TM.LONGO else 1))
        m = re.search(rf"{re.escape(MG.nome(k))}: (\d+) em {alvo}", t)
        if m and 'CRÍTICO' not in t: v.append(int(m[1]))
    return sum(v) / max(1, len(v))
def poe(e, k, v): e.setdefault('est', {})[k] = v


# ---------- FE1: cada frase, conferida ----------
def _pega(S, f, t): return 'PEGA' in t
def _em(n): return re.escape(n) if n[:2] not in ('o ', 'a ') else f"(?:em {re.escape(n)}|n{n[0]} {re.escape(n[2:])})"      # o registro contrai: "em o Aldo" sai "no Aldo"
def _fere(k, *nomes): return lambda S, f, t: all(re.search(rf"{re.escape(MG.nome(k))}: [1-9]\d* {_em(n) if n[:2] in ('o ', 'a ') else 'em ' + re.escape(n)}\b", t) for n in nomes)
F = {}
def frase(k): return lambda f: F.__setitem__(k, f)
def _pv(S): return {x['nome']: x['pv'] for x in S['L']}
def _tres(): return [gm('b1'), gm('b2'), gm('b3')]


@frase('clarão')
def _clarao():
    r = sai('clarão', 'lancar clarao em b1', lambda S, f, t: est(S, 'b1', 'cego') and est(S, 'b2', 'cego'), inim=_tres(), pos={EU: 0, 'o Aldo': 4, 'b1': 4, 'b2': 4, 'b3': 5}); S, f, t = r; w = luta.arma_de(S, q(S, 'b1')); A = q(S, 'o Aldo')
    cr = {}
    for c in (True, False):
        luta.semente(9); S2, _ = cena('clarão'); b, a = q(S2, 'b1'), q(S2, 'o Aldo'); a['x'] = b['x']; a['pv'] = a['pvmax'] = 10 ** 6; i = len(S2['log'])
        for _ in range(500):
            if c: poe(b, 'cego', 9)
            b['fol'] = 50; luta.golpe(S2, b, a, luta.arma_de(S2, b))
        cr[c] = sum('CRÍTICO' in x for x in S2['log'][i:])
    return {'cega os inimigos de uma casa (os dois da casa)': bool(r), 'o da casa ao lado, não': not est(S, 'b3', 'cego'), 'nem o seu que está na casa': not est(S, 'o Aldo', 'cego'),
            'erram muito mais (−4 no golpe, −8 no tiro)': MG.no_golpe(S, q(S, 'b1'), A, w)[0] - MG.no_golpe(S, q(S, 'b3'), A, w)[0] == TM.ESTADOS['cego']['golpe'] == -4 and TM.ESTADOS['cego']['tiro'] == -8,
            f'não acertam em cheio ({cr[True]} críticos em 500 golpes; sem ele, {cr[False]})': cr[True] == 0 < cr[False]}


@frase('rajada')
def _rajada():
    def nevoa(S, f): S.setdefault('campo', {})['névoa'] = dict(quem='b2', poe='neblina', pos=True); S['tempo'].append('neblina')
    S, f, t = sai('rajada', 'lancar rajada em b1', _pega, antes=nevoa, pos={EU: 5, 'o Aldo': 0, 'b1': 6, 'b2': 12}); perto = 'com o inimigo colado' not in t
    S2, f2, t2 = sai('seta', 'lancar seta em b1', lambda S, f, t: True, pos={EU: 5, 'o Aldo': 0, 'b1': 6, 'b2': 12})
    return {f"joga para trás ({q(S, 'b1')['x'] - f['x'] - 1} casas)": q(S, 'b1')['x'] == 9, 'e o derruba': q(S, 'b1')['chao'], 'antes que ele bata (a seta, colada, leva o golpe antes)': perto and 'colado' in t2, 'leva a névoa': 'neblina' not in S['tempo']}


@frase('breu')
def _breu():
    S, f, t = sai('breu', 'lancar breu em b1', _pega, pos={EU: 0, 'b1': 5}); b = q(S, 'b1')
    return {'cobre o alvo de breu': est(S, 'b1', 'untado') == TM.FEITICOS['breu']['dur'], f"anda pouco ({luta._passo(S, b)} casa por ação; o outro, {luta._passo(S, q(S, 'b2'))})": luta._passo(S, b) == 1 < luta._passo(S, q(S, 'b2')),
            'o fogo pega nele muito mais (a FE3 mede)': TF.COMBINA['untado', 'fogo']['vezes'] == 1.3 and 'o próximo fogo fere 30% mais' in t}


@frase('faísca')
def _faisca():
    S, f, t = sai('faísca', 'lancar faisca em b1', _fere('faísca', 'b1', 'b2'), inim=_tres(), pos={EU: 0, 'o Aldo': 0, 'b1': 4, 'b2': 5, 'b3': 6}); a, b = media('faísca', lambda S, f: None), media('seta', lambda S, f: None)
    return {'fere o alvo e mais um a 1 casa dele': bool(t), 'só mais um': 'em b3' not in t, f'cada um menos do que a seta ({a:.0f} contra {b:.0f})': a < b, 'é fogo': TM.FEITICOS['faísca']['elem'] == 'fogo'}


@frase('fio-aceso')
def _fio_aceso():
    S, f, t = sai('fio-aceso', 'lancar fio aceso em o Aldo', lambda S, f, t: True, pos={EU: 0, 'o Aldo': 2, 'b1': 2}); A, b = q(S, 'o Aldo'), q(S, 'b1'); w = luta.arma_de(S, A); fan = dict(b, tracos=['imaterial']); sem = dict(A, est={})
    b['pv'] = b['pvmax'] = 9999; i = len(S['log'])
    for _ in range(60): A['fol'] = 50; luta.golpe(S, A, b, w)
    q_ = '\n'.join(S['log'][i:])
    return {'acende a arma de um dos seus até o fim da luta': est(S, 'o Aldo', 'acesa') == TF.SEM_FIM, 'fere mais (+35%)': MG.dano_aco(S, A, b, w, 100) == 135 and MG.dano_aco(S, sem, b, w, 100) == 100, 'queima': 'a arma acesa queima b1' in q_,
            f"corta fantasma ({MG.dano_aco(S, A, fan, w, 100)}; sem ela, {MG.dano_aco(S, sem, fan, w, 100)})": MG.dano_aco(S, A, fan, w, 100) == 135 and MG.dano_aco(S, sem, fan, w, 100) < 100}


@frase('estilhaço')
def _estilhaco():
    S, f, t = sai('estilhaço', 'lancar estilhaco em b1', _fere('estilhaço', 'b1'), pos={EU: 0, 'b1': 6}); b = q(S, 'b1'); return {'fere com gelo': TM.FEITICOS['estilhaço']['elem'] == 'gelo', f"o alvo quase não anda ({luta._passo(S, b)} casa)": b['estado'] != 'pe' or luta._passo(S, b) == 1 < luta._passo(S, q(S, 'b2')) and est(S, 'b1', 'lento') == 3}


@frase('passo-curto')
def _passo_curto():
    S, f, t = sai('passo-curto', 'lancar passo curto', lambda S, f, t: True, antes=lambda S, f: poe(f, 'preso', 3), pos={EU: 5, 'o Aldo': 0, 'b1': 6, 'b2': 6}); d = abs(f['x'] - 5)
    S2, f2 = cena('passo-curto', pos={EU: 5}); longe = manda(S2, 'lancar passo curto casa 14')
    return {f'some daqui e aparece longe ({d} casas)': 5 <= d <= 8, 'sem levar golpe na saída': 'colado' not in t and f['pv'] == f['pvmax'], 'solta-se do que o prende': not est(S, EU, 'preso'), 'a casa dita além das 8 é recusada antes': 'até 8 casas' in (longe or '')}


@frase('desfazer')
def _desfazer():
    S, f, t = sai('desfazer', 'lancar desfazer em o Aldo', lambda S, f, t: True, antes=lambda S, f: (poe(q(S, 'o Aldo'), 'preso', 3), poe(q(S, 'o Aldo'), 'cego', 3)), pos={EU: 0, 'o Aldo': 2}); A = (q(S, 'o Aldo').get('est') or {})
    S2, f2, t2 = sai('desfazer', 'lancar desfazer em b1', _pega, antes=lambda S, f: poe(q(S, 'b1'), 'guardado', 5), pos={EU: 0, 'b1': 4})
    def nevoa(S, f): S.setdefault('campo', {})['névoa'] = dict(quem='b2', poe='neblina', pos=True); S['tempo'].append('neblina')
    S3, f3, t3 = sai('desfazer', 'lancar desfazer', lambda S, f, t: True, antes=nevoa, pos={EU: 0, 'b1': 4}); S4, f4 = cena('desfazer'); m = f4['mana']; nada = manda(S4, 'lancar desfazer em b1')
    return {'desmancha o que está num dos seus': not A.get('preso') and not A.get('cego'), 'no inimigo': not est(S2, 'b1', 'guardado'), 'ou no campo': 'neblina' not in S3['tempo'], 'sem o que desfazer, recusa e nada se gasta': 'não há o que desfazer' in (nada or '') and f4['mana'] == m}


@frase('tremor')
def _tremor():
    S, f, t = sai('tremor', 'lancar tremor casa 5', _fere('tremor', 'b1', 'b2', 'o Aldo'), turnos=2, n=200, pos={EU: 0, 'o Aldo': 5, 'b1': 5, 'b2': 5}); S1, f1 = cena('tremor', pos={EU: 0, 'b1': 5}); manda(S1, 'lancar tremor casa 5'); t1 = turno(S1, f1)
    return {'no turno seguinte (canaliza antes)': 'começa a canalizar' in t1 and 'tremor: ' not in t1, 'fere todos nela, seus também': bool(t), 'e derruba': all(q(S, n)['chao'] or q(S, n)['estado'] != 'pe' for n in ('b1', 'b2', 'o Aldo'))}


@frase('queda-de-estrela')
def _estrela():
    S, f, t = sai('queda-de-estrela', 'lancar queda de estrela casa 6', _fere('queda-de-estrela', 'b1', 'b2', 'b3'), turnos=2, n=200, inim=[gm('b1'), gm('b2'), gm('b3'), gm('b4')], pos={EU: 0, 'o Aldo': 6, 'b1': 5, 'b2': 6, 'b3': 7, 'b4': 9}); qm = any('queima' in (sai('queda-de-estrela', 'lancar queda de estrela casa 6', _fere('queda-de-estrela', 'b1'), turnos=2, pos={EU: 0, 'o Aldo': 0, 'b1': 6, 'b2': 12}, antes=lambda S, f, i=i: luta.semente(900 + i)) or ('', '', ''))[2] for i in range(12))
    return {'cai em três casas': bool(t) and 'em b4' not in t, 'no turno seguinte': 'começa a canalizar' in t, 'queima': qm, 'não toca os seus': q(S, 'o Aldo')['pv'] == q(S, 'o Aldo')['pvmax']}


@frase('juízo')
def _juizo():
    a = media('juízo', lambda S, f: None, n=500); b = media('juízo', lambda S, f: q(S, 'b1').update(maldito=True), n=500); c = media('juízo', lambda S, f: q(S, 'b1').update(tracos=['sem vida']), n=500)
    S, f = cena('juízo', pos={EU: 0, 'b1': 6}); return {f"fere de perto (até {TM.FEITICOS['juízo']['alc']} casas)": TM.FEITICOS['juízo']['alc'] == 4, f'quem é maldito, {b / a:.1f} vezes; o morto-vivo, {c / a:.1f} (a frase: {JUIZO_DIZ})': JUIZO_DIZ in TF.FAZ['juízo'] and all(abs(x / a - JUIZO) < 0.2 for x in (b, c))}


@frase('muralha-de-luz')
def _muralha():
    S, f, t = sai('muralha-de-luz', 'lancar muralha de luz', lambda S, f, t: True, meus=[gm('o Aldo'), gm('o Zé')], pos={EU: 0, 'o Aldo': 2, 'o Zé': 3, 'b1': 9}); return {'mais Defesa para você': est(S, EU, 'guardado') and MG.defesa_mais(S, f) == TM.ESTADOS['guardado']['defesa'], 'e para os seus por perto': est(S, 'o Aldo', 'guardado'), 'a 3 casas, já não': not est(S, 'o Zé', 'guardado')}


@frase('cura-em-roda')
def _roda():
    def ferido(S, f): [x.update(pv=x['pvmax'] // 3) for x in S['L'] if x['lado'] == 'A']
    S, f, t = sai('cura-em-roda', 'lancar cura em roda', lambda S, f, t: True, antes=ferido, meus=[gm('o Aldo'), gm('o Zé')], pos={EU: 0, 'o Aldo': 2, 'o Zé': 4, 'b1': 9}); c = lambda n: q(S, n)['pv'] > q(S, n)['pvmax'] // 3
    return {'devolve vida a todos os seus por perto': c(EU) and c('o Aldo'), 'a 4 casas, não chega': not c('o Zé')}


@frase('esconjuro')
def _esconjuro():
    esq = lambda n: criaturas.criatura('esqueleto', nome=n, nivel=40, cat=2)
    S, f, t = sai('esconjuro', 'lancar esconjuro casa 5', _fere('esconjuro', 'o esqueleto 1', 'o esqueleto 2'), turnos=2, n=200, inim=[esq('o esqueleto 1'), esq('o esqueleto 2'), gm('b1')], pos={EU: 0, 'o Aldo': 5, 'o esqueleto 1': 4, 'o esqueleto 2': 6, 'b1': 5})
    S2, f2 = cena('esconjuro', inim=[esq(f'o esqueleto {i}') for i in (1, 2, 3, 4)], pos={EU: 0, 'o Aldo': 0, **{f'o esqueleto {i}': 5 for i in (1, 2, 3, 4)}}); manda(S2, 'lancar esconjuro casa 5'); t2 = turno(S2, f2) + turno(S2, f2); a, b = media('esconjuro', lambda S, f: q(S, 'b1').update(maldito=True)), media('seta', lambda S, f: None)
    return {'no turno seguinte': 'começa a canalizar' in t, 'cai em três casas': bool(t), 'até 3 deles (com 4 na casa, 3 lances)': len(re.findall(r'esqueleto \d: [\d,]+ contra', t2)) == 3, f'fere fundo ({a:.0f}; a seta, {b:.0f})': a > 1.25 * b, 'só fere o maldito e o morto-vivo': not re.search(r'esconjuro: \d+ em b1', t) and 'em b1:' not in t, 'não toca os seus': q(S, 'o Aldo')['pv'] == q(S, 'o Aldo')['pvmax']}


@frase('círculo-santo')
def _circulo():
    S, f, t = sai('círculo-santo', 'lancar circulo santo', lambda S, f, t: True, turnos=2, meus=[gm('o Aldo'), gm('o Zé')], pos={EU: 0, 'o Aldo': 2, 'o Zé': 4, 'b1': 11, 'b2': 11}, antes=lambda S, f: q(S, 'o Aldo').update(pv=50)); A = q(S, 'o Aldo'); p = A['pv']; fz = MG.firmeza(S, dict(A, est={})); MG.fecha_rodada(S)
    return {'no turno seguinte': 'começa a canalizar' in t, 'ganham Defesa': est(S, 'o Aldo', 'guardado'), 'guarda contra feitiço': est(S, 'o Aldo', 'guarda') and MG.firmeza(S, A) > fz, 'vida a cada rodada': A['pv'] > p, 'só os por perto': not est(S, 'o Zé', 'guardado')}


@frase('vinha')
def _vinha():
    S, f, t = sai('vinha', 'lancar vinha em b1', _pega, pos={EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 9}); S2, f2, t2 = sai('vinha', 'lancar vinha em b1', _pega, pos={EU: 0, 'o Aldo': 0, 'b1': 3, 'b2': 9})
    return {f"arrasta o inimigo para perto de você (da casa 5 à {q(S, 'b1')['x']})": q(S, 'b1')['x'] == 2, 'e para a 1 casa': q(S2, 'b1')['x'] == 1}


@frase('casca')
def _casca():
    S, f, t = sai('casca', 'lancar casca em o Aldo', lambda S, f, t: True, pos={EU: 0, 'o Aldo': 2, 'b1': 2}); A, b = q(S, 'o Aldo'), q(S, 'b1'); w = luta.arma_de(S, b)
    return {'até o fim da luta': est(S, 'o Aldo', 'casca') == TF.SEM_FIM, f'os golpes tiram menos ({MG.dano_aco(S, b, A, w, 100)} de 100)': MG.dano_aco(S, b, A, w, 100) == round(100 * (1 - TF.CASCA)), 'o fogo, mais (a FE3 mede)': TF.COMBINA['casca', 'fogo']['vezes'] == 1.3}


@frase('granizo')
def _granizo():
    tudo = dict(tempo=['escuro', 'chuva'], lugar=dict(cobertura='B')); S, f = cena(['granizo', 'espinho'], pos={EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 2}, **tudo); b = q(S, 'b1')
    return {f"o escuro, a chuva, a cobertura e gente no caminho não atrapalham ({MG.mira(S, f, b, False, True):+} no lance; o espinho leva {MG.mira(S, f, b, False):+})".replace('-', '−'): MG.mira(S, f, b, False, True) == 0 > MG.mira(S, f, b, False) + 10,
            'cai do alto e fere': bool(sai('granizo', 'lancar granizo em b1', _fere('granizo', 'b1'), pos={EU: 0, 'b1': 5})), 'é gelo': TM.FEITICOS['granizo']['elem'] == 'gelo'}


@frase('aguaceiro')
def _aguaceiro():
    S, f, t = sai('aguaceiro', 'lancar aguaceiro', lambda S, f, t: True, pos={EU: 0, 'b1': 9, 'b2': 9}); arq, b = f, q(S, 'b1'); chove = 'chuva' in S['tempo']; m = MG.mira(S, f, b, False); molha = all(MG._molhado(S, x) for x in S['L']); f['mana'] = 0; f['mana_max'] = 0; turno(S, f)
    return {'faz chover na luta': chove, f'flecha e feitiço erram mais ({m:+})'.replace('-', '−'): m == T.TEMPO['chuva']['tiro'] < 0, 'todos ficam molhados': molha, 'sem Mana para a sustentar, para': 'chuva' not in S['tempo']}


@frase('enxame')
def _enxame():
    S, f, t = sai('enxame', 'lancar enxame casa 5', _fere('enxame', 'b1', 'b2', 'o Aldo'), n=200, pos={EU: 0, 'o Aldo': 5, 'b1': 5, 'b2': 5}); S2, f2 = cena('enxame', inim=_tres(), pos={EU: 0, 'o Aldo': 5, 'b1': 5, 'b2': 5, 'b3': 5}); manda(S2, 'lancar enxame casa 5'); t2 = turno(S2, f2); return {'fere e envenena quem está numa casa, seus também': all(q(S, n)['veneno'] for n in ('b1', 'b2', 'o Aldo')), 'até 3 nela (com 4 na casa, 3 lances)': len(re.findall(r'(?:em b\d|em o Aldo|no Aldo): [\d,]+ contra', t2)) == 3, 'ferem pouco (menos que a seta)': media('enxame', lambda S, f: None) < media('seta', lambda S, f: None)}


@frase('inverno')
def _inverno():
    S, f, t = sai('inverno', 'lancar inverno casa 5', _fere('inverno', 'b1', 'b2'), turnos=2, n=200, pos={EU: 0, 'o Aldo': 5, 'b1': 4, 'b2': 6}); de_pe = [n for n in ('b1', 'b2') if q(S, n)['estado'] == 'pe']
    return {'no turno seguinte': 'começa a canalizar' in t, 'três casas: fere': bool(t), 'o inimigo nelas quase não anda': all(est(S, n, 'lento') and luta._passo(S, q(S, n)) == 1 for n in de_pe), 'não toca os seus': q(S, 'o Aldo')['pv'] == q(S, 'o Aldo')['pvmax']}


@frase('velho-do-ermo')
def _velho():
    S, f, t = sai('velho-do-ermo', 'lancar velho do ermo', lambda S, f, t: MG.velho_veio(S), turnos=2, ermo=['lobo'], pos={EU: 0, 'b1': 12, 'b2': 12}); b = q(S, 'o Velho do Ermo'); c = f.get('foco') if isinstance(f.get('foco'), int) else 2; dois = manda(S, 'lancar velho do ermo'); f['estado'] = 'caido'; MG.fecha_rodada(S)
    S2, f2 = cena('velho-do-ermo', ermo=None); mesa = lambda S, f: any(o['k'] == 'velho-do-ermo' for o in agora._magia(S, f, q(S, 'b1'))); S3, f3 = cena('velho-do-ermo', ermo=['lobo'])
    return {'no turno seguinte': 'começa a canalizar' in t, 'um javali antigo, inteiro, ao seu lado': b['lado'] == 'A' and b.get('bicho') == 'javali' and b['pv'] == b['pvmax'], f"da força do seu foco (o corpo é {T.CATS[b['cat_corpo']]})": b['cat_corpo'] == 2 and b['nivel'] == TF.CAO_NIVEL[2],
            'até o fim: não some se você cair': b['estado'] == 'pe', 'um por luta: a segunda ordem é recusada': 'atende um chamado por luta' in (dois or ''), 'fora do ermo é recusado, e a mesa não o mostra': 'só vale no ermo' in (manda(S2, 'lancar velho do ermo') or '') and not mesa(S2, f2) and mesa(S3, f3)}


@frase('sombra')
def _sombra():
    S, f, t = sai('sombra', 'lancar sombra', lambda S, f, t: True, mais=('sangria',), pos={EU: 0, 'b1': 5, 'b2': 9}); b, A = q(S, 'b1'), q(S, 'o Aldo')
    return {'apaga a luz da luta': 'escuro' in S['tempo'], 'quem não vê no escuro erra': MG.mira(S, b, A, False) == T.TEMPO['escuro']['tiro'] < 0, 'os seus também': MG.mira(S, A, b, False) == T.TEMPO['escuro']['tiro'], 'você enxerga nela': MG.mira(S, f, b, False) == 0}


@frase('unha-da-noite')
def _unha():
    S, f = cena('unha-da-noite', tempo=['escuro'], pos={EU: 0, 'o Aldo': 9, 'b1': 5, 'b2': 12}); a, b = media('unha-da-noite', lambda S, f: None), media('unha-da-noite', lambda S, f: S['tempo'].append('escuro'))
    return {'fere de longe': TM.FEITICOS['unha-da-noite']['alc'] == 6 and bool(sai('unha-da-noite', 'lancar unha da noite em b1', _fere('unha-da-noite', 'b1'), pos={EU: 0, 'b1': 6})), 'o escuro não atrapalha': MG.mira(S, f, q(S, 'b1'), False, False, 'sombra') == 0 > MG.mira(S, f, q(S, 'b1'), False),
            f'e nele fere 30% mais ({b / a - 1:+.0%})': abs(b / a - 1.3) < 0.15}


@frase('mordaça')
def _mordaca():
    def canta(S, f): e = q(S, 'o mago'); e['canaliza'] = dict(nome='raio', alvo=EU, casa=None, trad='arcano', fonte=None, forc=0, forcado=False, r=1, campo=None)
    S, f, t = sai('mordaça', 'lancar mordaca em o mago', _pega, antes=canta, inim=[P.lanc5('arcano', ['seta', 'raio'], 'o mago')], pos={EU: 0, 'o Aldo': 0, 'o mago': 5}); e = q(S, 'o mago'); perdeu = not e.get('canaliza'); tt = ''.join(turno(S, e) for _ in range(3)); solto = turno(S, e) + turno(S, e)
    return {'o alvo não lança (3 turnos)': perdeu and 'lança' not in tt, 'perde o feitiço que preparava': 'PERDE O FEITIÇO' in t, 'a voz volta': 'lança' in solto or 'canaliz' in solto or e['estado'] != 'pe'}


@frase('sono')
def _sono():
    S, f, t = sai('sono', 'lancar sono em b1', lambda S, f, t: q(S, 'b1').get('dorme'), pos={EU: 0, 'b1': 5, 'o Aldo': 5}); S2 = copy.deepcopy(S); t1 = turno(S, q(S, 'b1')); A, b = q(S2, 'o Aldo'), q(S2, 'b1'); i = len(S2['log'])
    for _ in range(40):
        if b['pv'] < b['pvmax']: break
        A['fol'] = 50; luta.golpe(S2, A, b, luta.arma_de(S2, A))
    acorda = 'a pancada acorda b1' in '\n'.join(S2['log'][i:]); t2 = turno(S2, b); return {'dorme e perde o turno': 'perde o turno' in t1, 'se ninguém bater nele antes': acorda and 'perde o turno' not in t2}


@frase('sanguessuga')
def _sanguessuga():
    S, f, t = sai('sanguessuga', 'lancar sanguessuga em b1', _fere('sanguessuga', 'b1'), antes=lambda S, f: f.update(pv=20), pos={EU: 0, 'b1': 5, 'b2': 9}); d = int(re.search(r'sanguessuga: (\d+) em b1', t)[1]); return {f"fere e devolve a você tudo o que tirou ({d}: {f['pv'] - 20})": f['pv'] - 20 == min(d, f['pvmax'] - 20)}


@frase('cão-de-sombra')
def _cao():
    S, f, t = sai('cão-de-sombra', 'lancar cao de sombra', lambda S, f, t: 'toma corpo' in t, turnos=2, pos={EU: 0, 'b1': 11, 'b2': 11}); c = next(x for x in S['L'] if x.get('de_sombra')); S2 = copy.deepcopy(S); f['estado'] = 'caido'; MG.fecha_rodada(S)
    S2.setdefault('campo', {})['luz'] = dict(quem='o Aldo', tira='escuro', tinha=False); MG.fecha_rodada(S2)
    return {'no turno seguinte': 'começa a canalizar' in t, 'luta por você': c['lado'] == 'A' and c.get('bicho') == 'lobo', 'some se você cair': c['estado'] == 'fugiu', 'ou com a luz de um feitiço': next(x for x in S2['L'] if x.get('de_sombra'))['estado'] == 'fugiu'}


@frase('fome-da-cova')
def _fome():
    S, f, t = sai('fome-da-cova', 'lancar fome da cova casa 5', _fere('fome-da-cova', 'b1', 'b2', 'o Aldo'), turnos=2, n=200, antes=lambda S, f: f.update(pv=10), pos={EU: 0, 'o Aldo': 5, 'b1': 5, 'b2': 5}); tirou = sum(int(x) for x in re.findall(r'fome da cova: (\d+) em', t)); g = sum(int(x) for x in re.findall(r'recupera (\d+)', t))
    return {'no turno seguinte': 'começa a canalizar' in t, 'fere todos numa casa, seus também': bool(t), f'devolve a você metade ({tirou}: {g})': tirou * 0.3 <= g <= tirou * 0.5 + 1}


JUIZO, JUIZO_DIZ = 1.6, '60% mais'      # (a frase do juízo) quantas vezes, em quem é maldito ou morto-vivo
def fe1(n):
    Q = {}; falta = [k for k in TF.NOVOS if TM.FEITICOS[k]['tipo'] != 'rito' and k not in F]; Q[f"os {sum(TM.FEITICOS[k]['tipo'] != 'rito' for k in TF.NOVOS)} de luta têm a sua conferência" + (f' (faltam {falta})' if falta else '')] = not falta
    for k, f in F.items():
        try: Q.update({f'{T.nome_feitico(k)}: {x}': bool(v) for x, v in f().items()})
        except SystemExit as e: Q[f'{T.nome_feitico(k)}: recusou: {str(e)[:120]}'] = False
        except Exception as e: import traceback; Q[f'{T.nome_feitico(k)}: QUEBROU {type(e).__name__}: {e} ({traceback.format_exc().splitlines()[-3].strip()[:120]})'] = False
        Q[f'{T.nome_feitico(k)}: a mesa da luta diz a frase'] = agora.FEITICO_FAZ.get(k) == TF.FAZ[k]
    return _fim('FE1 A FRASE E O FEITIÇO, NA LUTA (cada um pela ordem)', Q)


# ---------- a cena de prova: o comando de verdade, por cima de um mundo gravado numa pasta ----------
@contextlib.contextmanager
def dado(face):
    """o 2d20 do teste preso numa face: a prova quer ver os dois lados do dado, e não a sorte"""
    import teste
    v = teste.d20x; teste.d20x = lambda: list(face)
    try: yield
    finally: teste.d20x = v


@contextlib.contextmanager
def pasta(E):
    """o mundo E gravado numa pasta de prova: os comandos rodam por cima dele, e a prova relê o que ficou gravado"""
    velho = os.environ.get('MOTOR10_MUNDO')
    with tempfile.TemporaryDirectory() as d:
        try: os.environ['MOTOR10_MUNDO'] = d; quieto(estado.grava, E); yield d
        finally:
            if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = velho


ALTO, BAIXO = [19], [1]
def comando(mod, *a, face=None):
    """`python3 mod.py a...` (o main de verdade): (a recusa ou None, a tela, o mundo como ficou gravado)"""
    import runpy
    m = __import__(mod); b = io.StringIO(); r = None; av = sys.argv
    with contextlib.redirect_stdout(b), (dado(face) if face else contextlib.nullcontext()):
        try: sys.argv = [mod + '.py', *map(str, a)]; m.main() if hasattr(m, 'main') else runpy.run_path(os.path.join(PB.AQUI, mod + '.py'), run_name='__main__')      # (o turno.py e o fala.py não têm main: rodam pelo arquivo, como o Mestre os roda)
        except SystemExit as e: r = str(e.code) if e.code not in (None, 0) else None
        finally: sys.argv = av
    return r, b.getvalue().strip(), estado.carrega()


def feiticeiro(trad, *sabe, mao=8):
    """(o mundo de prova, o id): o personagem é quem tem mais mão naquela tradição, sabendo o que a prova pede, de Mana cheia e sem carga"""
    E = mundo(); G = E['gente']; pid = max((k for k, p in G.items() if p.get('tradicao') == trad and p.get('estado') == 'vivo' and not estado.fora(E, k)), key=lambda k: (G[k]['maestria'].get(trad, 0), k)); p = G[pid]
    for x in G.values(): x.pop('jogador', None)
    p.update(jogador=True, carga={}, feiticos=list(dict.fromkeys(list(p.get('feiticos') or []) + list(sabe)))); p['maestria'][trad] = mao; p['mana'] = estado.mana_max(p); return E, pid
def daqui(E, pid): return [k for k, x in E['gente'].items() if k != pid and x.get('estado') == 'vivo' and x['lugar'] == E['gente'][pid]['lugar'] and not estado.fora(E, k)]
def desce(E, pid):
    """o personagem dentro de uma masmorra, diante da primeira porta trancada: (a masmorra, a sala, a sala do outro lado)"""
    import regiao
    mid, par = next((m, k) for m, l in E['lugares'].items() if l.get('tipo') == 'masmorra' for k, x in (l.get('portas') or {}).items() if x.get('estado') == 'trancada'); a, b = par.split('|'); p = E['gente'][pid]
    p['lugar'] = next((k for k in regiao.povoados(E) if mid in (E['lugares'][k].get('vizinhos') or [])), p['lugar'])
    p.setdefault('marca', {})['masmorra'] = dict(masmorra=mid, sala=a, fase='anda', com=[], lances=0, blocos=0, lutas=0, vistas=[a], luz=dict(tipo='feitiço', quem=pid), treino=[], barulho=False, anterior=None, ordem=[pid], caminho=[a], de_onde=p['lugar']); return mid, a, b


C_ = {}
def cena_de(*ks): return lambda f: C_.__setitem__(ks, f)
def _gasta(E0, E, pid, f): return estado.mana(E0['gente'][pid]) - estado.mana(E['gente'][pid]) == T.FEITICOS[f]['mana']


@cena_de('destrancar', 'ver-através')
def _porta_da_descida():
    import masmorra
    E, pid = feiticeiro('arcano', 'destrancar', 'ver-através'); mid, a, b = desce(E, pid); E['lugares'][b]['bichos'] = {'esqueleto': 3}; E['lugares'][b]['chefe'] = None; Q = {}
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'destrancar', f'alvo={b}', face=ALTO); Q['destrancar: a fechadura abre'] = not r and masmorra.porta(E, a, b)['estado'] == 'trancada' != masmorra.porta(D, a, b)['estado']; Q['destrancar: sem barulho (o alarme não sobe)'] = (D['lugares'][mid].get('alarme') or 0) == (E['lugares'][mid].get('alarme') or 0) and not D['gente'][pid]['marca']['masmorra'].get('barulho'); Q['destrancar: cobra a Mana'] = _gasta(E, D, pid, 'destrancar')
    F_, fr = nascido('torre', 'a'); F_['gente'][fr]['feiticos'].append('destrancar'); F_['gente'][fr]['mana'] = estado.mana_max(F_['gente'][fr]); _, a2, b2 = desce(F_, fr); masmorra.porta(F_, a2, b2).update(cat=4)      # (quem acabou de nascer, de foco Comum, diante de uma fechadura Épica)
    with pasta(F_): r, t, D = comando('magia_mundo', 'lancar', 'destrancar', f'alvo={b2}', face=BAIXO); Q['destrancar: na fechadura maior que a mão, falhar por muito emperra a porta, e a tela diz'] = masmorra.porta(D, a2, b2)['estado'] == 'emperrada' and 'emperr' in t.lower()
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'ver', 'através', f'alvo={b}'); Q['ver através: mostra quem está do outro lado (3 esqueletos)'] = not r and '3 esqueletos' in t; Q['ver através: quem não lança magia não sente'] = 'OLHA DE VOLTA' not in t and (D['lugares'][mid].get('alarme') or 0) == (E['lugares'][mid].get('alarme') or 0); Q['ver através: cobra a Mana'] = _gasta(E, D, pid, 'ver-através')
    bruxo = next(e for e in list(__import__('tabelas_criaturas').ESPECIES) if (estado.especie(e) or {}).get('feiticos') and not (estado.especie(e) or {}).get('chefe')); E['lugares'][b]['bichos'] = {bruxo: 1}
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'ver-através', f'alvo={b}'); Q[f'ver através: quem lança magia lá dentro ({bruxo}) sente o olhar'] = 'OLHA DE VOLTA' in t and (D['lugares'][mid].get('alarme') or 0) > (E['lugares'][mid].get('alarme') or 0)
    E['lugares'][b]['bichos'] = {}
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'ver-através', f'alvo={b}'); Q['ver através: ninguém do outro lado, a tela diz'] = 'ninguém do outro lado' in t
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'destrancar', 'alvo=nenhures'); Q['a sala que não é vizinha é recusada, e nada se gasta'] = bool(r) and estado.mana(D['gente'][pid]) == estado.mana(E['gente'][pid])
    return Q


@cena_de('achar', 'vigiar')
def _truques_da_descida():
    import magia_cena as MC, masmorra, teste
    E, pid = feiticeiro('arcano', 'achar', 'vigiar'); mid, a, b = desce(E, pid); E['lugares'][a]['armadilhas'] = [dict(tipo='fosso', cat=1)] if not E['lugares'][a].get('armadilhas') else E['lugares'][a]['armadilhas']; Q = {}
    with pasta(E):
        r0, _, D0 = comando('masmorra', 'procurar', face=ALTO); quieto(estado.grava, E); r, t, D = comando('magia_mundo', 'lancar', 'achar'); r1, _, D1 = comando('masmorra', 'procurar', face=ALTO)
        soma = lambda D: next((x['total'] - sum(sum(d) for d in x['dados']) - sum(x.get('d4') or []) for x in D['turno']['dados'] if 'procurar' in x['o_que']), None)
        Q[f'achar: ajuda a procurar, hoje ({soma(D0)} sem, {soma(D1)} com)'] = not (r0 or r or r1) and soma(D1) - soma(D0) == TF.CENA['achar']['procura']; Q['achar: um por dia'] = 'um por dia' in (comando('magia_mundo', 'lancar', 'achar')[0] or ''); D1['relogio']['dia'] += 1; Q['achar: amanhã, já não'] = MC.acha(D1, D1['gente'][pid]) == 0 < MC.acha(D, D['gente'][pid])
    pego = {}
    for fio in (False, True):
        E, pid = feiticeiro('arcano', 'vigiar'); mid, a, b = desce(E, pid); E['lugares'][a]['bichos'] = {}; E['lugares'][a]['chefe'] = None; E['lugares'][mid]['vagantes'] = {'esqueleto': 6}; vem = dorme = 0
        if fio:
            with pasta(E): r, t, E = comando('magia_mundo', 'lancar', 'vigiar'); Q['vigiar: sai na descida, antes de dormir'] = not r
        for i in range(120):
            D = copy.deepcopy(E); D['relogio']['dia'] += i; D['lugares'][mid]['vagantes'] = {'esqueleto': 6}
            if fio: D['gente'][pid]['marca']['vigia'] += i * M.BLOCOS_DIA      # (a mesma noite, noutros dias: o acaso da vaga é do dia)
            try: quieto(masmorra.descansar, D, pid, 1)
            except SystemExit: continue
            d = masmorra.descida(D['gente'][pid]) or {}
            if d.get('fase') == 'encontro': vem += 1; dorme += d['encontro'].get('surpresa') == 'A'
        pego[fio] = (vem, dorme)
    Q[f'vigiar: quem vier não pega ninguém dormindo (sem o fio, {pego[False][1]} de {pego[False][0]}; com ele, {pego[True][1]} de {pego[True][0]})'] = pego[False][1] > 0 == pego[True][1] < pego[True][0]
    return Q


@cena_de('limpar', 'sonho-emprestado')
def _pedidos():
    import fala
    E, pid = feiticeiro('pacto', 'limpar', 'sonho-emprestado'); a, b = daqui(E, pid)[:2]; Q = {}; hab = lambda E, o: fala.conta(E, pid, o, 'medio'); tem = lambda E, o, w: any(w in str(x) for x in hab(E, o)['habs'])
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'limpar'); Q['limpar: o que você pede hoje pega um pouco melhor (+1, dito na conta)'] = not r and hab(D, a)['passa'] > hab(E, a)['passa'] and tem(D, a, 'limpo'); D['relogio']['dia'] += 1; Q['limpar: amanhã, já não'] = not tem(D, a, 'limpo')
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'sonho emprestado', f'alvo={a}', face=ALTO); hoje = hab(D, a)['passa']; X = copy.deepcopy(D); X['relogio']['dia'] += 1; Q['sonho emprestado: hoje, nada muda'] = not r and not tem(D, a, 'sonho')
        Q['sonho emprestado: amanhã, ele está mais disposto ao que você pedir (+4, dito na conta)'] = tem(X, a, 'sonho da noite +4') and hab(X, a)['passa'] > hoje; X['relogio']['dia'] += 1; Q['sonho emprestado: depois de amanhã, já não'] = not tem(X, a, 'sonho'); Q['sonho emprestado: uma vez por semana na mesma pessoa'] = 'uma vez por semana' in (comando('magia_mundo', 'lancar', 'sonho-emprestado', f'alvo={a}')[0] or '')
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'sonho-emprestado', f'alvo={b}', face=BAIXO); op = lambda E: ((E['gente'][b].get('memoria') or [{}])[-1]); Q['sonho emprestado: se falha, ele sabe quem estava lá (opinião −2)'] = op(D).get('de') == pid and op(D).get('peso') == -2 and 'opinião −2' in t
    return Q


@cena_de('palavra-verdadeira')
def _palavra():
    E, pid = feiticeiro('fé', 'palavra-verdadeira'); a = daqui(E, pid)[0]; Q = {}; mem = lambda E: (E['gente'][a].get('memoria') or [{}])[-1]
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'palavra-verdadeira', f'alvo={a}'); Q['palavra verdadeira: sem a pergunta, recusa, e nada se gasta'] = 'pergunta=' in (r or '') and estado.mana(D['gente'][pid]) == estado.mana(E['gente'][pid])
        r, t, D = comando('magia_mundo', 'lancar', 'palavra', 'verdadeira', f'alvo={a}', 'pergunta=foi você quem abriu o portão?', face=ALTO); Q['palavra verdadeira: uma pergunta de sim ou não, e a pessoa não consegue mentir'] = not r and 'A mentira não sai da boca' in t and 'foi você quem abriu o portão?' in json.dumps(D['turno'], ensure_ascii=False)
        Q['palavra verdadeira: ela sabe o que você lhe fez (opinião −1, pegue ou não)'] = mem(D).get('de') == pid and mem(D).get('peso') == -1
    with pasta(E): r, t, D = comando('magia_mundo', 'lancar', 'palavra-verdadeira', f'alvo={a}', 'pergunta=foi você?', face=BAIXO); Q['palavra verdadeira: se falha, não responde'] = 'não responde' in t and mem(D).get('peso') == -1
    return Q


@cena_de('fio-de-cabelo')
def _cabelo():
    E, pid = feiticeiro('pacto', 'fio-de-cabelo'); G = E['gente']; longe = [k for k, x in G.items() if x.get('estado') == 'vivo' and x['lugar'] != G[pid]['lugar'] and not estado.fora(E, k)]; mago = next(k for k in longe if (G[k].get('maestria') or {}).get(G[k].get('tradicao') or '-', 0) >= 2); leigo = next(k for k in longe if not G[k].get('tradicao') and not G[k].get('feiticos')); Q = {}
    with pasta(E):
        r, _, D = comando('magia_mundo', 'lancar', 'fio-de-cabelo', f'alvo={leigo}'); Q['fio de cabelo: sem a coisa da pessoa na mão, recusa'] = 'coisa=' in (r or '')
        r, t, D = comando('magia_mundo', 'lancar', 'fio', 'de', 'cabelo', f'alvo={leigo}', 'coisa=o lenço dela'); Q['fio de cabelo: diz onde ela está hoje'] = not r and estado.em(E, G[leigo]['lugar']) in t; Q['fio de cabelo: quem não tem mão na magia não sente'] = not any(m.get('de') == pid for m in D['gente'][leigo].get('memoria') or [])
        D['gente'][pid]['mana'] = estado.mana_max(D['gente'][pid]); quieto(estado.grava, D); r, t, D = comando('magia_mundo', 'lancar', 'fio-de-cabelo', f'alvo={mago}', 'coisa=o anel dele'); Q['fio de cabelo: quem lança magia sente o puxão'] = any(m.get('de') == pid and m.get('peso') == -1 for m in D['gente'][mago].get('memoria') or [])
        Q['fio de cabelo: que ele sentiu, só o Mestre lê'] = [x for x in t.split('\n') if 'sentiu o puxão' in x and x.startswith('(só o Mestre)')] != [] and not any('sentiu' in x and not x.startswith('(só o Mestre)') for x in t.split('\n'))
    return Q


@cena_de('fogo-manso')
def _bancada():
    import magia_mundo as MM, oficio
    E, pid = feiticeiro('arcano', 'fogo-manso'); of, fer = next((k, q) for k, l in E['lugares'].items() if l.get('oficina') is not None for q, x in E['gente'].items() if x['lugar'] == k and x.get('estado') == 'vivo' and q != pid and not estado.fora(E, q)); E['gente'][pid]['lugar'] = of; c = MM.cat_foco(E, pid, 'arcano'); Q = {}; P_ = lambda E: [oficio.preparo(E, fer, x) for x in range(5)]
    for k in ('fogo_bom', 'ajudante'): E['gente'][fer].get('marca', {}).pop(k, None)
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'fogo manso', f'alvo={fer}'); a, d = P_(E), P_(D); X = copy.deepcopy(D); X['relogio']['dia'] += 1
        Q[f'fogo manso: um preparo a mais (+2) na obra que se remata hoje ({a} e {d}), até o foco'] = not r and d != a and all(y - x in (0, oficio.TO.PREPARO_CADA if hasattr(oficio, 'TO') else 2) for x, y in zip(a, d)); Q['fogo manso: amanhã, já não'] = P_(X) == a
    sem = next(k for k in __import__('regiao').povoados(E) if E['lugares'][k].get('oficina') is None and not E['lugares'][k].get('bancas')) if any(E['lugares'][k].get('oficina') is None and not E['lugares'][k].get('bancas') for k in __import__('regiao').povoados(E)) else None
    if sem:
        E['gente'][pid]['lugar'] = sem
        with pasta(E): r, _, D = comando('magia_mundo', 'lancar', 'fogo-manso'); Q['fogo manso: onde não há bancada, recusa, e nada se gasta'] = 'não há bancada' in (r or '') and estado.mana(D['gente'][pid]) == estado.mana(E['gente'][pid])
    return Q


@cena_de('porta-da-torre')
def _porta_torre():
    import regiao
    E, pid = feiticeiro('arcano', 'porta-da-torre'); casa = E['gente'][pid]['lugar']; Q = {}; outra = next(k for k in regiao.povoados(E) if k != casa and len([1 for x in E['gente'].values() if x.get('estado') == 'vivo' and x['lugar'] == k]) > 3); M_ = T.FEITICOS['porta-da-torre']['mana']
    with pasta(E):
        r, _, D = comando('magia_mundo', 'lancar', 'porta-da-torre'); Q['porta da torre: sem marca, recusa'] = 'não há marca' in (r or ''); r, t, D = comando('magia_mundo', 'lancar', 'porta da torre', 'alvo=marcar'); Q['porta da torre: a marca fica aqui, e custa a Mana dita'] = not r and D['gente'][pid]['marca']['porta_da_torre'] == casa and _gasta(E, D, pid, 'porta-da-torre')
        p = D['gente'][pid]; p['lugar'] = outra; p['mana'] = estado.mana_max(p); vai = daqui(D, pid)[:3]; [D['gente'][c].update(carga={}) for c in vai]; quieto(estado.grava, D)
        r, _, X = comando('magia_mundo', 'lancar', 'porta-da-torre', f"com={','.join(vai)}"); Q['porta da torre: com você, passam 3 no todo'] = 'passam 3' in (r or '')
        X['gente'][vai[0]]['carga'] = {'comida': 2}; quieto(estado.grava, X); r, _, X = comando('magia_mundo', 'lancar', 'porta-da-torre', f'com={vai[0]}'); Q['porta da torre: a carga não passa, e a recusa diz'] = 'a carga não passa' in (r or ''); X['gente'][vai[0]]['carga'] = {}; quieto(estado.grava, X); ag = estado.agora(X)
        r, t, X = comando('magia_mundo', 'lancar', 'porta-da-torre', f'com={vai[0]}'); Q['porta da torre: abre para o lugar onde a sua marca ficou, sem estrada'] = not r and X['gente'][pid]['lugar'] == X['gente'][vai[0]]['lugar'] == casa and estado.agora(X) == ag
        X['gente'][pid].update(lugar=outra, mana=estado.mana_max(X['gente'][pid])); quieto(estado.grava, X); r, _, X = comando('magia_mundo', 'lancar', 'porta-da-torre'); Q['porta da torre: uma vez por semana, e a recusa diz o dia'] = 'de novo no Dia' in (r or '')
    return Q


def na_estrada(E, pid, perigo=3):
    """o personagem num trecho de estrada, andando um bloco de cada vez"""
    import regiao, viagem
    for l in E['lugares'].values():
        if l.get('tipo') == 'estrada': l.update(perigo=perigo, bando=6 if perigo else 0, fechada=None)
    quieto(viagem.ir, E, pid, max(regiao.estradas(E, E['gente'][pid]['lugar']), key=lambda x: E['lugares'][x[0]].get('blocos') or E['lugares'][x[0]].get('longe') or 0)[1], devagar=True); return E


@cena_de('casa-benta')
def _benta():
    import magia_cena as MC
    E, pid = feiticeiro('fé', 'casa-benta'); na_estrada(E, pid, 0); Q = {}
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'casa', 'benta'); Q['casa benta: a noite traz metade dos encontros (na estrada e na descida)'] = not r and (MC.noite(E, [pid]), MC.noite(D, [pid])) == (1, 0.5); morto, lobo = dict(tipo='bicho', especie='esqueleto'), dict(tipo='bicho', especie='lobo')
        Q['casa benta: morto não entra; o lobo, sim'] = MC.noite(D, [pid], morto) and not MC.noite(D, [pid], lobo) and not MC.noite(E, [pid], morto); Q['casa benta: duas na mesma noite, recusa'] = 'já está benzido' in (comando('magia_mundo', 'lancar', 'casa-benta')[0] or ''); D['relogio']['dia'] += 2; Q['casa benta: dois dias depois, já não'] = MC.noite(D, [pid]) == 1
        Q['casa benta: a mesa a oferece antes de dormir'] = any('casa benta' in x for x in MC.agora(E, pid))
    return Q


@cena_de('olho-de-gavião')
def _gaviao():
    import unica_oficio, viagem
    Q = {}; vistos = []; certo = True
    for d in range(1, 25):
        E, pid = feiticeiro('verde', 'olho-de-gavião'); E['relogio']['dia'] += d
        try: na_estrada(E, pid)
        except SystemExit: continue
        v = E['gente'][pid]['marca'].get('viagem') or {}
        if v.get('fase') != 'anda' or v['longe'] - v['feitos'] < 1: continue
        with pasta(E):
            r, t, D = comando('magia_mundo', 'lancar', 'olho-de-gaviao')
            if r: certo = False; Q[f'olho de gavião: recusou ({r[:80]})'] = False; break
            viu = 'no bloco que vem' in t; vistos.append(viu); _, _, X = comando('viagem', 'segue'); w = X['gente'][pid]['marca'].get('viagem') or {}; veio = isinstance(w, dict) and w.get('fase') == 'encontro'
            certo &= viu == veio or viu and not veio and 'contorn' in json.dumps(w, ensure_ascii=False)
        if len(vistos) >= 6 and any(vistos) and not all(vistos): break
    Q[f'olho de gavião: mostra o que espera nos 2 próximos trechos (em {len(vistos)} estradas, {sum(vistos)} com gente à espera no bloco que vem; e o bloco trouxe o que ele viu)'] = certo and any(vistos) and not all(vistos)
    E, pid = feiticeiro('verde', 'olho-de-gavião')
    with pasta(E): r, _, D = comando('magia_mundo', 'lancar', 'olho-de-gavião'); Q['olho de gavião: fora da estrada, recusa, e nada se gasta'] = bool(r) and estado.mana(D['gente'][pid]) == estado.mana(E['gente'][pid])
    return Q


@cena_de('língua-de-bicho')
def _bicho():
    import caca
    E, pid = feiticeiro('verde', 'língua-de-bicho'); er = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' and caca.bichos_de(E, k)); p = E['gente'][pid]; Q = {}
    with pasta(E): r, _, _ = comando('magia_mundo', 'lancar', 'língua-de-bicho'); Q['língua de bicho: na vila, recusa'] = 'fala com os bichos do ermo' in (r or '')
    p.setdefault('marca', {})['caca'] = dict(ermo=er, com=[], dia=E['relogio']['dia'], casa=p['lugar'], quer='caça', alvo=None, restam=2, desde=estado.agora(E), fase='procura', encontro=None, luta=None, lutas=0, parou=None)
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'lingua de bicho'); B = caca.bichos_de(E, er); soma = lambda E: sum(x[0] if isinstance(x, tuple) else 0 for x in ()) if False else __import__('magia_cena').rastro(E, E['gente'][pid])
        Q[f'língua de bicho: diz quantos são ({len(B)} espécies)'] = not r and all(caca._nome(e, n) in t for e, n in B.items()); Q['língua de bicho: onde anda a caça (+4 no rastro, hoje, neste ermo)'] = (soma(E), soma(D)) == (0, 4); D['relogio']['dia'] += 1; Q['língua de bicho: amanhã, já não'] = soma(D) == 0
    return Q


def fe2(n):
    Q = {}; feitos = [k for ks in C_ for k in ks]; falta = [k for k in TF.FAZ_CENA if k not in feitos]; Q[f"os {len(TF.FAZ_CENA)} de cena e truques têm a sua conferência" + (f' (faltam {falta})' if falta else '')] = not falta
    for ks, f in C_.items():
        try: Q.update({x: bool(v) for x, v in f().items()})
        except SystemExit as e: Q[f"{', '.join(ks)}: recusou: {str(e)[:160]}"] = False
        except Exception as e: import traceback; Q[f"{', '.join(ks)}: QUEBROU {type(e).__name__}: {e} ({' < '.join(x.strip()[:110] for x in traceback.format_exc().splitlines()[-4:-1])})"] = False
    return _fim('FE2 A FRASE E O FEITIÇO, NA CENA (cada um pelo comando)', Q)


# ---------- FE3: a combinação ----------
ARMA = {'molhado': lambda S, f: S['tempo'].append('chuva'), 'escuro': lambda S, f: S['tempo'].append('escuro'), 'untado': lambda S, f: poe(q(S, 'b1'), 'untado', 9), 'casca': lambda S, f: poe(q(S, 'b1'), 'casca', TF.SEM_FIM)}
def _luta_velha(sd, casos):
    """uma luta só de feitiços e golpes de antes, inteira: o registro dela"""
    luta.semente(sd); a, b, kw = casos[sd % len(casos)]; S = luta.nova(a(), b(), quieto=False, **{**dict(inicio='perto'), **kw}); luta.corre(S); return '\n'.join(S['log'])


def fe3(n):
    Q = {}; seco = {}; de = {'raio': 'raio', 'gelo': 'granizo', 'fogo': 'lança-de-fogo', 'sombra': 'unha-da-noite'}
    for (e_, el), c in TF.COMBINA.items():
        k = de[el]; seco.setdefault(k, media(k, lambda S, f: None, n=200)); m = media(k, ARMA[e_], n=200) / seco[k]; v = c.get('vezes', 1); d = re.search(r'(\d+)% (mais|menos)', c['diz'])
        Q[f'{e_} e {el}: a média do dano é {m:.2f} da seca (a regra: {v}), e a frase diz o mesmo número'] = abs(m - v) < 0.13 and v == (1 + int(d[1]) / 100 * (1 if d[2] == 'mais' else -1) if d else 1)
        S, f = cena([k], pos={EU: 0, 'o Aldo': 9, 'b1': 5, 'b2': 9}); mesa = lambda: next(o['faz'] for o in agora._magia(S, f, q(S, 'b1')) if o['k'] == k); antes = mesa(); ARMA[e_](S, f); Q[f'{e_} e {el}: a mesa diz a combinação só quando ela está armada'] = c['diz'] not in antes and c['diz'] in mesa()
    todos = [k for k, s in TM.FEITICOS.items() if s.get('elem') and any(el == s['elem'] for _, el in TF.COMBINA)]; cego = []
    for k in todos:                                         # todo feitiço de elemento combina, o da chuva de brasa e o do grau 5 também
        for (e_, el), c in TF.COMBINA.items():
            if el == TM.FEITICOS[k]['elem'] and 'RECUSA' in (sai(k, f"lancar {k} {'casa 5' if TM.FEITICOS[k]['tipo'] == 'area' else 'em b1'}{' preco=anos' if T.FEITICOS[k]['grau'] == 5 else ''}", lambda S, f, t: 'b1 está ' + c['diz'] in t, turnos=2, antes=ARMA[e_], pos={EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 12}) or ('', '', 'RECUSA'))[2]: cego.append(f'{k} ({e_})')
    Q[f'os {len(todos)} feitiços de elemento combinam todos' + (f' (não: {cego})' if cego else '')] = not cego
    def arde(antes, n=120):
        q_ = 0
        for sd in range(1, n + 1): S, f = cena('lança-de-fogo', seed=sd, pos={EU: 0, 'o Aldo': 9, 'b1': 5, 'b2': 12}); antes(S, f); manda(S, 'lancar lança-de-fogo em b1'); q_ += 'queima ' in turno(S, f)
        return q_
    a, b = arde(lambda S, f: None), arde(ARMA['molhado']); Q[f'molhado: o fogo não pega (em 120 lanças, {b} queimam; no seco, {a})'] = b == 0 < a
    S, f, t = sai('granizo', 'lancar granizo em b1', _fere('granizo', 'b1'), antes=ARMA['molhado'], pos={EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 12}); Q['molhado: o gelo o prende (1 turno)'] = est(S, 'b1', 'preso') == 1 and luta._nao_anda(S, q(S, 'b1')) and 'se solta' in turno(S, q(S, 'b1'))
    S, f, t = sai('lança-de-fogo', 'lancar lança de fogo em b1', _fere('lança-de-fogo', 'b1'), antes=ARMA['untado'], pos={EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 12}); Q['breu: o fogo segue ardendo, e gasta o breu'] = 'segue ardendo' in t and not est(S, 'b1', 'untado') and any(x[2] == 'fogo' for x in q(S, 'b1')['filetes'])
    casos = [(lambda: [P.mago('m')], lambda: [gm('g', amuleto=R)], dict(inicio='longe')), (lambda: [P.lanc5('arcano', ['seta', 'lança-de-fogo', 'bola-de-fogo', 'raio', 'prender', 'escudo'], 'a')], lambda: [P.lanc5('arcano', ['seta', 'lança-de-fogo', 'raio', 'escudo'], 'b')], {}),
             (lambda: [P.clerigo('c')], lambda: [P.bruxa('b')], {}), (lambda: [P.lanc5('verde', ['raízes', 'espinho', 'névoa', 'seiva'], 'v', linha='trás'), gm('a1')], lambda: [P.arqueira('x'), gm('b1')], {}), (lambda: [gm('a1'), P.arqueira('a2')], lambda: [gm('b1'), P.arqueira('b2')], dict(tempo=['chuva']))]
    guarda = dict(TF.COMBINA); com = [_luta_velha(sd, casos) for sd in range(1, 41)]
    try: TF.COMBINA.clear(); sem = [_luta_velha(sd, casos) for sd in range(1, 41)]
    finally: TF.COMBINA.update(guarda)
    Q[f'sem a cena armada, a luta é a de sempre: {sum(x == y for x, y in zip(com, sem))} de 40 lutas iguais, dado por dado, com e sem a regra'] = com == sem
    return _fim('FE3 A COMBINAÇÃO', Q)


# ---------- FE4: o feitiço do seu jeito ----------
@contextlib.contextmanager
def do_seu_jeito(*pares):
    """os feitiços próprios registrados no catálogo como o mundo os registra (tempero.registra), só durante a prova: [(base, ganho, perda)] -> as chaves deles"""
    import tempero
    ks = [f'{b}~{g}~{p}' for b, g, p in pares]
    try: tempero.registra(dict(mundo=dict(oculto={'feitiço/' + k: dict(base=b, ganho=g, perda=p, nome=k, autor='x') for k, (b, g, p) in zip(ks, pares)}))); yield ks
    finally: tempero.registra(dict(mundo=dict(oculto={})))


def _efeito(b, g, p, de):
    """o que o ganho (ou a perda) `de` faz na luta, no feitiço próprio (b, g, p), contra o feitiço de sempre: (a frase, passou?)"""
    with do_seu_jeito((b, g, p)) as (k,):
        diz = (TF.GANHOS.get(de) or TF.PERDAS[de])['diz']; perto = {EU: 0, 'o Aldo': 0, 'b1': 4, 'b2': 12}; alc = TM.FEITICOS[b].get('alc', 0)
        def lance(f_, pos, antes=lambda S, f: None, ok=None): return sai(f_, f'lancar {f_} em b1', ok or (lambda S, f, t: MG.nome(f_) + ':' in t or 'PEGA' in t), antes=antes, pos=pos)
        gasto = lambda f_: (lambda r: 40 - r[0]['L'][0]['mana'])(sai(f_, f'lancar {f_} em b1', lambda S, f, t: True, pos=perto, antes=lambda S, f: f.update(regen=0, mana_regen=0)))
        if de in ('longe', 'curto'):
            longe = {EU: 0, 'o Aldo': 0, 'b1': alc + (3 if de == 'longe' else 0), 'b2': 15}; r = {x: next((True for sd in range(1, 30) for S, f in [cena([x], seed=sd, pos=longe)] if not manda(S, f'lancar {x} em b1') and (MG.nome(x) + ':' in (t := turno(S, f)) or 'PEGA' in t) and f['x'] == 0), False) for x in (b, k)}
            return diz, (r[b], r[k]) == ((False, True) if de == 'longe' else (True, False))
        if de in ('fundo', 'raso'): m = media(k, lambda S, f: None, n=260) / media(b, lambda S, f: None, n=260); return f'{diz} ({m:.2f})', abs(m - (1.2 if de == 'fundo' else 0.8)) < 0.12
        if de in ('demorado', 'breve'): r = {x: est(lance(x, perto)[0], 'b1', TM.FEITICOS[b]['poe']) or 0 for x in (b, k)}; return f'{diz} ({r[b]} e {r[k]})', r[k] - r[b] == (1 if de == 'demorado' else -1)
        if de == 'ligeiro': colado = {EU: 5, 'o Aldo': 0, 'b1': 6, 'b2': 15}; return diz, 'colado' in turno(*_mandado(b, colado)) and 'colado' not in turno(*_mandado(k, colado))
        if de in ('barato', 'caro'): return f"{diz} ({T.FEITICOS[b]['mana']} e {T.FEITICOS[k]['mana']})", T.FEITICOS[k]['mana'] - T.FEITICOS[b]['mana'] == (-1 if de == 'barato' else 2 if T.FEITICOS[b]['grau'] >= 3 else 1) and gasto(k) - gasto(b) in ((-1, -2) if de == 'barato' else (1, 2))
        if de == 'sangrento': S, f = _mandado(k, perto); a = f['pv']; t = turno(S, f); v = t.count('lança'); return f"{diz} ({a - f['pv']} em {v} lances)", a - f['pv'] == v * int(f['pvmax'] * 0.04)
        e_ = {'fogo': 'untado', 'raio': 'molhado', 'gelo': 'molhado'}[de]; return diz, bool(lance(k, perto, antes=ARMA[e_], ok=lambda S, f, t: 'b1 está ' + TF.COMBINA[e_, de]['diz'] in t)) and not lance(b, perto, antes=ARMA[e_], ok=lambda S, f, t: 'b1 está ' in t)


def _mandado(k, pos):
    S, f = cena([k], pos=pos); manda(S, f'lancar {k} em b1'); return S, f


EXEMPLO = {'longe': ('seta', 'longe', 'caro'), 'fundo': ('seta', 'fundo', 'caro'), 'demorado': ('prender', 'demorado', 'caro'), 'ligeiro': ('seta', 'ligeiro', 'caro'), 'barato': ('seta', 'barato', 'raso'), 'fogo': ('seta', 'fogo', 'caro'), 'raio': ('seta', 'raio', 'caro'), 'gelo': ('seta', 'gelo', 'caro'),
           'caro': ('seta', 'fundo', 'caro'), 'curto': ('seta', 'fundo', 'curto'), 'raso': ('seta', 'barato', 'raso'), 'breve': ('prender', 'barato', 'breve'), 'sangrento': ('seta', 'fundo', 'sangrento')}
FORTES = (('seta', 'fundo', 'curto'), ('seta', 'barato', 'curto'), ('seta', 'fundo', 'sangrento'), ('lança-de-fogo', 'fundo', 'curto'), ('lança-de-fogo', 'barato', 'raso'), ('prender', 'demorado', 'curto'), ('sangria', 'fundo', 'caro'), ('espinho', 'fundo', 'sangrento'))
KIT = {'seta': ['seta'], 'lança-de-fogo': ['seta', 'lança-de-fogo'], 'prender': ['seta', 'prender'], 'sangria': ['sangria'], 'espinho': ['espinho']}


def fe4(n):
    import tempero
    Q = {}; E, pid = nascido('torre', 'a'); p = E['gente'][pid]; p['maestria']['arcano'] = 4; p['mana'] = estado.mana_max(p); p['feiticos'] = ['seta', 'lança-de-fogo', 'prender', 'escudo']; NM = 'Agulha da Névoa'; ch = 'agulha-da-névoa'
    def ate(*a, face, vezes=20):
        """o comando de novo até o estudo acabar (o corpo descansado a cada vez: a prova é do feitiço, e não do sono)"""
        for _ in range(vezes):
            r, t, D = comando('tempero', 'faz', *a, face=face)
            if r or 'NASCE' in t or 'ESTOURA' in t: return r, t, D
            x = D['gente'][pid]; x['corpo'] = {k: 0 for k in x['corpo']}; quieto(estado.grava, D)
        return 'não acabou', t, D
    with pasta(E):
        r, t, _ = comando('tempero', 'ver'); Q['a lista diz o que dá para fazer, e o comando'] = not r and 'cabem 2' in t and 'tempero.py faz' in t and all(x['diz'] in t for x in list(TF.GANHOS.values()) + list(TF.PERDAS.values()))
        Q['o ganho que não cabe é recusado'] = 'o ganho em seta é um de' in (comando('tempero', 'faz', 'seta', 'demorado', 'caro', NM)[0] or ''); Q['o ganho e a perda que se desfazem são recusados'] = 'se desfazem' in (comando('tempero', 'faz', 'seta', 'longe', 'curto', NM)[0] or '')
        Q['o nome de um feitiço que há é recusado, sem acento também'] = all('já há um feitiço com o nome' in (comando('tempero', 'faz', 'seta', 'raio', 'caro', x)[0] or '') for x in ('Lança de Fogo', 'lanca de fogo', 'BREU'))
        import magia_cena; t0 = t = comando('tempero', 'ver')[1]; diz_ = {a: int(b) for a, b in re.findall(r'- ([^(]+) \(grau \d\):.*?passa (\d+)%, hoje', t)}; X = copy.deepcopy(E)
        def sai_(b, n_=4000): c = tempero._pede(X, pid, b)[1]; rs = [magia_cena._rola(X, pid, b, 'x', c) for _ in range(n_)]; X['turno']['dados'].clear(); return 100 * sum(x['total'] - x.get('dom', 0) >= c for x in rs) / n_
        viu = {b: (diz_.get(T.nome_feitico(b)), round(sai_(b))) for b in ('seta', 'lança-de-fogo')}; Q[f'a lista diz a chance do dado de hoje, a mesma que ele tem ({viu}), e o que custa falhar'] = all(a is not None and abs(a - b) <= 3 for a, b in viu.values()) and 'uma ferida leve no braço, e metade do estudo se perde' in t0
        r, t, D = comando('tempero', 'faz', 'lança-de-fogo', 'fundo', 'caro', 'O Dente', 'blocos=1'); mt = lambda D_: D_['gente'][pid]['marca'].get('tempero') or {}; Q['o que fica a meio guarda o nome, o ganho e a perda, e o "Você" diz como seguir'] = not r and (mt(D).get('nome'), mt(D).get('ganho'), mt(D).get('perda'), mt(D).get('feitos')) == ('O Dente', 'fundo', 'caro', 1) and 'O Dente, de lança de fogo (1 de' in tempero.voce(D, pid)[0] and '`tempero.py segue`' in tempero.voce(D, pid)[0]
        r, t, D = comando('tempero', 'faz', 'seta', 'raio', 'caro', NM); Q['começar outro não apaga calado o que está a meio: recusa, e diz como'] = 'está a meio (1 de' in (r or '') and '`larga=sim`' in r and mt(D).get('nome') == 'O Dente'
        r, t, D = comando('tempero', 'segue', 'blocos=1'); Q['`segue` continua o mesmo'] = not r and (mt(D).get('nome'), mt(D).get('feitos')) == ('O Dente', 2); r, t, D = comando('tempero', 'faz', 'seta', 'raio', 'caro', NM, 'blocos=1', 'larga=sim'); Q['e com `larga=sim` começa o outro do zero'] = not r and (mt(D).get('nome'), mt(D).get('feitos')) == (NM, 1)
        r, t, D = ate('seta', 'raio', 'caro', NM, face=ALTO); Q[f'nasce, com o nome que ele deu ({r or t.splitlines()[-2][:60]})'] = not r and ch in D['gente'][pid]['feiticos'] and 'NASCE AGULHA DA NÉVOA' in t and TF.GANHOS['raio']['diz'] in t and TF.PERDAS['caro']['diz'] in t
        v_ = comando('tempero', 'ver')[1]; Q['a lista diz o que ele já fez, e o que faz'] = '1 feito,' in v_ and f'FEITO: {NM} (de seta)' in v_ and TF.GANHOS['raio']['diz'] in v_
        m_ = next(iter(D['gente'][pid]['lacos'])); a_, b_ = D['gente'][m_]['moedas'], D['gente'][pid]['moedas']; r2, t2, D2 = comando('magia_mundo', 'estudar', 'agulha', 'da', 'nevoa', f'com={pid}', f'quem={m_}', 'blocos=1'); g_ = D2['gente']
        Q['ele o ensina a outro, que paga por bloco (a prata só muda de mão)'] = f'estudar {ch} com={pid} quem=ID' in t and not r2 and (g_[m_].get('marca') or {}).get('estudo', {}).get(ch) == 1 and g_[m_]['moedas'] < a_ and a_ + b_ == g_[m_]['moedas'] + g_[pid]['moedas']
        Q['o nome que a ordem não leria é recusado'] = all('letras, números, espaço' in (comando('tempero', 'faz', 'seta', 'raio', 'caro', x)[0] or '') for x in ('Fim: tudo', 'ab', 'x' * 31, 'Lança; morte'))
        Q['o nome já dado é recusado, de qualquer jeito que se escreva'] = all('já há um feitiço com o nome' in (comando('tempero', 'faz', 'lança-de-fogo', 'fundo', 'caro', x)[0] or '') for x in (NM, 'agulha da nevoa', 'Agulha-da-Névoa'))
        if ch in T.FEITICOS:
            S, f = cena([ch, 'raio'], trad='arcano', pos={EU: 0, 'b1': 4, 'b2': 12}); f['mana'] = 40; o = next((o for o in agora._magia(S, f, q(S, 'b1')) if o['k'] == ch), {}); Q['a mesa da luta o mostra, com o ganho e a perda'] = TF.GANHOS['raio']['diz'] in o.get('faz', '') and TF.PERDAS['caro']['diz'] in o.get('faz', ''); Q['a ordem o aceita com espaço e sem acento'] = not manda(S, 'lancar agulha da nevoa em b1') and 'agulha da névoa' in turno(S, f).lower()
        r, t, X = ate('lança-de-fogo', 'fundo', 'caro', 'O Dente', face=BAIXO); Q['se o dado falha, estoura na mão: uma ferida leve, metade do estudo'] = 'ESTOURA' in t and len(X['gente'][pid].get('feridas') or []) > len(D['gente'][pid].get('feridas') or []) and 0 < X['gente'][pid]['marca']['tempero']['feitos'] <= T.FEITICOS['lança-de-fogo']['grau'] * 20
    for de, (b, g, p_) in EXEMPLO.items():
        try: d, ok = _efeito(b, g, p_, de)
        except Exception as e: d, ok = f'QUEBROU {type(e).__name__}: {e}', False
        Q[f'{de}: {d}'] = ok
    melhor = []; n_ = 0
    for b, s in TM.FEITICOS.items():                        # em toda combinação que o comando aceita, alguma coisa fica pior do que era: não há feitiço próprio que só ganhe
        if T.FEITICOS[b].get('base') or T.FEITICOS[b]['grau'] not in TF.TEMPERO['mao'] or s['tipo'] == 'rito': continue
        for g, x in TF.GANHOS.items():
            for p_, y in TF.PERDAS.items():
                if not x['cabe'](s, T.FEITICOS[b]['mana']) or not y['cabe'](s, T.FEITICOS[b]['mana']) or y.get('contra') == g: continue
                a2, b2 = tempero.linhas(b, g, p_, 'x'); n_ += 1
                if not (a2['mana'] > T.FEITICOS[b]['mana'] or b2.get('alc', 0) < s.get('alc', 0) or b2.get('vezes', 1) < 1 or b2.get('dur', 0) < s.get('dur', 0) or b2.get('sangra')): melhor.append((b, g, p_))
    Q[f'em {n_} combinações, toda uma tem uma perda que se sente' + (f' (não: {melhor[:4]})' if melhor else '')] = not melhor
    fora = {(b, g) for b, s in TM.FEITICOS.items() for g, x in TF.GANHOS.items() if x['cabe'](s, T.FEITICOS[b]['mana'])} & {(b, 'fundo') for b in ('tremor', 'queda-de-estrela', 'inverno', 'esconjuro', 'enxame', 'fome-da-cova', 'bola-de-fogo', 'sanguessuga')} | {(b, g) for b, s in TM.FEITICOS.items() for g, x in TF.GANHOS.items() if x['cabe'](s, T.FEITICOS[b]['mana'])} & {(b, 'demorado') for b in ('clarão', 'mordaça', 'sono')}
    Q['o ganho que passaria do teto não se oferece: o "fundo" no que pega a casa inteira ou devolve tudo, o "demorado" no que cega, cala ou adormece' + (f' ({sorted(fora)})' if fora else '')] = not fora
    folga = 100 * 2.6 * (0.5 / max(1, n)) ** 0.5; L = []
    for b, g, p_ in FORTES:
        tr = T.FEITICOS[b]['de']; kit = KIT[b]
        with do_seu_jeito((b, g, p_)) as (k,): v = [P._delta(lambda: [P.lanc5(tr, [k if x == b else x for x in kit], 'com')], lambda: [P.lanc5(tr, kit, 'sem')], lambda: [gm('g', amuleto=R)], n, 1100 + i, inicio=i_) for i, i_ in enumerate(('longe', 'perto'))]
        L.append(f"{b} {g}/{p_} {v[0]:+.0f} e {v[1]:+.0f}"); Q[f'{b} {g}/{p_}: em alguma cena não é melhor que o de sempre (longe {v[0]:+.1f}, perto {v[1]:+.1f}), e em nenhuma passa de 15'] = min(v) <= folga / 2 and max(v) <= 15 + folga
    nm, d, ok = _fim('FE4 O FEITIÇO DO SEU JEITO', Q); return nm, d + ' · os mais fortes, no lugar do de sempre (longe e perto): ' + ' · '.join(L).replace('-', '−'), ok


# ---------- FE5: a última lição ----------
@contextlib.contextmanager
def sem_dado():
    """aqui nada pode rolar: o dado do teste, se alguém o pedir, derruba a conferência"""
    import teste
    def nao(*a, **k): raise RuntimeError('ROLOU UM DADO onde nada rola')
    v = teste.d20x; teste.d20x = nao
    try: yield
    finally: teste.d20x = v
def _abertas(E): return {q_['licao']: q_ for q_ in E['turno']['perguntas'] if q_.get('licao')}
def _parado(E, D): return {k: E['relogio'].get(k) for k in ('dia', 'bloco')} == {k: D['relogio'].get(k) for k in ('dia', 'bloco')} and prata(E) == prata(D)


def fe5(n):
    Q = {}; torto = []; so_ = []
    for m, i, b in PB.TODAS:                                # toda build de todo berço: a pergunta certa, com a frase de cada feitiço
        E, pid = nascido(m, 'abc'[i]); p = E['gente'][pid]; A = _abertas(E); quer = {'truque'} | ({'feitico'} if p.get('tradicao') else set()); F_ = LM.licao_falta(E, pid)
        if set(A) != quer or any(list(A[k]['chaves'].values()) != F_[k] or any(T.nome_feitico(f) not in A[k]['opcoes'][l] or LM.faz(f) not in A[k]['opcoes'][l] or not LM.faz(f) or f"{T.FEITICOS[f]['mana']} de Mana" not in A[k]['opcoes'][l] for l, f in A[k]['chaves'].items()) for k in quer): torto.append(b['chave'])
        if any(f in (p.get('feiticos') or []) for k in quer for f in A[k]['chaves'].values()): so_.append(b['chave'])
    Q[f'as {len(PB.TODAS)} builds nascem com a pergunta aberta (um truque; quem é de uma tradição, também um feitiço de grau 1), cada opção com a frase e a Mana' + (f' (não: {torto})' if torto else '')] = not torto; Q['nenhuma oferece o que ele já sabe' + (f' (oferecem: {so_})' if so_ else '')] = not so_
    for m, dois in (('torre', True), ('bruxa', True), ('druida', True), ('templo', True), ('forja', False), ('rua', False)):
        E, pid = nascido(m, 'b' if m == 'templo' else 'a'); A = _abertas(E); L = {k: list(q_['chaves'])[-1] for k, q_ in A.items()}; quero = [A[k]['chaves'][l] for k, l in L.items()]
        with pasta(E), sem_dado():
            r, t, D = comando('turno', 'responde', '.'.join(f"{A[k]['n']}{l}" for k, l in L.items())); p = D['gente'][pid]
            Q[f"{m}: a letra já aplica ({', '.join(quero)}), a pergunta fecha, o relógio e a prata não andam"] = not r and all(f in p['feiticos'] for f in quero) and not _abertas(D) and not (p.get('marca') or {}).get('licao') and _parado(E, D) and all(f'sabe {T.nome_feitico(f)}' in t for f in quero) and sum('(feito: aprendeu)' in x['opcao'] for x in D['turno']['respondidas']) == len(quero)
            r2, t2, D2 = comando('turno', 'responde', f"{A['truque']['n']}a"); Q[f'{m}: a segunda resposta não dá outra lição'] = D2['gente'][pid]['feiticos'] == p['feiticos']
            r3, t3, D3 = comando('magia_mundo', 'licao', 'vigiar'); Q[f'{m}: nem o comando'] = 'não tem lição a escolher' in (r3 or '') and D3['gente'][pid]['feiticos'] == p['feiticos']
    E, pid = nascido('torre', 'a'); A = _abertas(E); nt, nf_ = A['truque']['n'], A['feitico']['n']
    with pasta(E), sem_dado():
        import magia_mundo as MM
        Q['a mesa lembra as perguntas abertas'] = any(f'as perguntas {nt} e {nf_}' in x for x in MM.voce(E)); r, t, D = comando('turno', 'livre', nf_, 'quero aprender o Fio Aceso, se der'); Q['o nome por extenso, em vez da letra, vale'] = not r and 'fio-aceso' in D['gente'][pid]['feiticos'] and set(_abertas(D)) == {'truque'} and any(f'a pergunta {nt} ' in x for x in MM.voce(D))
        r, t, D = comando('magia_mundo', 'licao', 'bola', 'de', 'fogo'); Q['o que não é da lição é recusado, e nada muda'] = 'escolha um de' in (r or '') and set(_abertas(D)) == {'truque'} and 'bola-de-fogo' not in D['gente'][pid]['feiticos']
        r, t, D = comando('turno', 'livre', nt, 'nenhum desses me serve'); Q['o que não nomeia feitiço nenhum não escolhe por ele'] = not r and not any(f in T.TRUQUES and f != 'acender' for f in D['gente'][pid]['feiticos']) and bool(LM.licao_falta(D, pid)); Q['e a mesa segue lembrando, com o comando'] = any('magia_mundo.py licao' in x for x in MM.voce(D))
        r, t, D = comando('magia_mundo', 'licao', 'Vigiar'); Q['o comando a aplica'] = not r and 'vigiar' in D['gente'][pid]['feiticos'] and not any('LIÇÃO' in x for x in MM.voce(D)) and not estado.valida(D)
    E, pid = nascido('torre', 'a'); A = _abertas(E); nt = A['truque']['n']
    with pasta(E), sem_dado(): r, t, D = comando('magia_mundo', 'licao', 'vigiar'); Q['dito pelo comando com a pergunta aberta, a pergunta dele fecha, respondida'] = not r and set(_abertas(D)) == {'feitico'} and any(x['n'] == nt and '(feito: aprendeu)' in x['opcao'] for x in D['turno']['respondidas'])
    for t_ in T.TRADICOES:                                  # cada um dos de grau 1, e cada truque, pode ser a lição
        g = [f for f, d in T.FEITICOS.items() if d['de'] == t_ and d['grau'] == 1 and not d.get('base')]; E, pid = nascido({'arcano': 'torre', 'fé': 'templo', 'verde': 'druida', 'pacto': 'bruxa'}[t_], 'b' if t_ == 'fé' else 'a'); base = set(E['gente'][pid]['feiticos']); Q[f"{t_}: os {len(g)} de grau 1 ou ele já sabe, ou a lição oferece"] = set(g) <= base | set(LM.licao_falta(E, pid)['feitico'])
    return _fim('FE5 A ÚLTIMA LIÇÃO', Q)


# ---------- FE6 e FE7: a leva no mundo ----------
def _antigo():
    """o save de antes da leva: a mesma gente, sem os feitiços novos, sem os escritos que os trazem e sem o marco, no Dia 300 (os outros marcos ficam: a etapa já entrou nele)"""
    E = mundo(); I = E['itens']['itens']
    for p in E['gente'].values():
        if isinstance(p, dict) and p.get('feiticos'): p['feiticos'] = [f for f in p['feiticos'] if f not in TF.NOVOS]
    for i in [i for i, it in I.items() if it.get('tipo') == 'escrito' and any(f in TF.NOVOS for f in it.get('feiticos') or [])]: del I[i]
    E['mundo']['oculto'].pop(LM.MARCO, None); E['relogio']['dia'] = 300; return E


def fe6(n):
    Q = {}; todos = [f for f, d in T.FEITICOS.items() if d['de'] in T.TRADICOES and 1 <= d['grau'] <= 4 and not d.get('base')]
    A = _antigo(); quieto(LM.entrada, A); gem = [mundo(s) for s in (3, 5)]
    for nome, E in (('no mundo que nasce (semente 3)', gem[0]), ('no mundo que nasce (semente 5)', gem[1]), ('no save que já existia', A)):
        falta = [f for f in todos if not LM.fontes(E, f)]; Q[f'{nome}: os {len(todos)} feitiços de grau 1 a 4 têm quem ensine' + (f' (sem ninguém: {falta})' if falta else '')] = not falta
        G = E['gente']; gente = {f: [k for k in LM.fontes(E, f) if k in G] for f in TF.NOVOS if T.FEITICOS[f]['grau'] in (1, 2)}; so = [f for f, L in gente.items() if not L]; Q[f'{nome}: todo novo de grau 1 e 2 tem gente que o ensine, e não só escrito' + (f' (não: {so})' if so else '')] = not so
        alto = [(k, f) for k, p in G.items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') for f in p.get('feiticos') or [] if f in TF.NOVOS and T.FEITICOS[f]['de'] in T.TRADICOES and (p.get('maestria') or {}).get(T.FEITICOS[f]['de'], 0) < TM.MAO[T.FEITICOS[f]['grau']]]; Q[f'{nome}: quem sabe um novo tem a mão que ele pede' + (f' (não: {alto[:3]})' if alto else '')] = not alto
        outra = [(k, f) for k, p in G.items() if isinstance(p, dict) and p.get('tradicao') for f in p.get('feiticos') or [] if f in TF.NOVOS and T.FEITICOS[f]['de'] not in ('todas', p['tradicao'])]; Q[f'{nome}: ninguém sabe feitiço de outra tradição'] = not outra
        tr = [f for f in TF.TRUQUES_NOVOS if not any(f in (p.get('feiticos') or []) for p in G.values() if isinstance(p, dict))]; Q[f'{nome}: os truques novos têm quem os saiba' + (f' (não: {tr})' if tr else '')] = not tr
        dito = LM.ver(E); Q[f'{nome}: a lista do Mestre diz onde, um por um'] = 'NINGUÉM' not in dito and all(any(x.startswith(T.nome_feitico(f) + ' (') for x in dito.splitlines()) for f in LM.novos())
    E = A; f, i = next((f, i) for f in todos for i in LM.fontes(E, f) if i in E['itens']['itens']); Q[f"o que só um escrito ensina está num lugar de verdade ({T.nome_feitico(f)}: {E['itens']['itens'][i]['nome']})"] = E['itens']['itens'][i].get('onde') in E['lugares']
    return _fim('FE6 QUEM ENSINA', Q)


def _materia(E):
    """tudo o que se conta no mundo, fora a prata: os bens nas lojas e nas bolsas, e as peças que não são escrito"""
    c = {}
    for l in E['lugares'].values():
        for b, v in (l.get('estoque') or {}).items():
            if b != 'prata' and isinstance(v, (int, float)): c[b] = c.get(b, 0) + v
    for p in E['gente'].values():
        for b, v in ((p.get('carga') or {}) if isinstance(p, dict) else {}).items(): c[b] = c.get(b, 0) + v
    return c, sum(it.get('tipo') != 'escrito' for it in E['itens']['itens'].values())


def fe7(n):
    import etapa310, mercado
    Q = {}; E = _antigo(); P0 = mercado.prata_do_mundo(E); M0 = _materia(E); G0 = copy.deepcopy(E['gente']); L0 = sum(it.get('tipo') == 'escrito' for it in E['itens']['itens'].values()); torto = estado.valida(E); Q['o save de prova está inteiro antes'] = not torto
    povo = [l for l in E['lugares'] if any(isinstance(p, dict) and p.get('lugar') == l and p.get('estado') == 'vivo' for p in E['gente'].values())]
    Q['sem o marco, a rua fica calada'] = not LM.vale(E) and not any(LM.rua(E, l) for l in povo)
    with pasta(E):
        r, t, D = comando('leva_magia', 'entrada'); Q['a entrada pelo comando'] = not r and D['mundo']['oculto'].get(LM.MARCO) == 300 and 'a prata do mundo é a mesma' in t; Q['a prata do mundo é a mesma'] = mercado.prata_do_mundo(D) == P0; Q['a matéria e as peças são as mesmas'] = _materia(D) == M0; Q['só nascem escritos'] = sum(it.get('tipo') == 'escrito' for it in D['itens']['itens'].values()) > L0
        muda = {c for k, p in D['gente'].items() if isinstance(p, dict) for c in set(p) | set(G0[k]) if p.get(c) != G0[k].get(c)}; Q[f'na gente só mudam o que sabem e o que lembram ({sorted(muda)})'] = set(D['gente']) == set(G0) and muda <= {'feiticos', 'memoria', 'maestria', 'mana'}; Q['ninguém desaprende'] = all(set(G0[k].get('feiticos') or []) <= set(p.get('feiticos') or []) for k, p in D['gente'].items() if isinstance(p, dict))
        Q['o estado sai inteiro'] = not estado.valida(D); r2, t2, D2 = comando('leva_magia', 'entrada'); Q['a segunda vez é recusada, e nada muda'] = 'não entra duas vezes' in (r2 or '') and D2['gente'] == D['gente'] and len(D2['itens']['itens']) == len(D['itens']['itens'])
        ruas = [x for b in ('manhã', 'tarde') for d in (300, 301, 302) for l in povo for x in LM.rua(dict(D, relogio=dict(D['relogio'], dia=d, bloco=b)), l)]; Q[f'com o marco, a rua mostra a magia de quem está nela ({len(ruas)} vezes)'] = len(ruas) > 0 and all(x.startswith('- Na rua, agora: ') for x in ruas)
        Q['e a mesma hora mostra a mesma coisa'] = all(LM.rua(D, l) == LM.rua(D, l) for l in povo)
    Q['a entrada é uma das frentes da etapa'] = 'leva_magia' in etapa310.FRENTES; Q['o mundo novo do zero também a tem'] = LM.vale(mundo()) and 'não entra duas vezes' in (recusa(LM.efeitos_entrada, mundo()) or ''); vazio = [t for t, ef, x, l in LM.efeitos_entrada(_antigo()) if not ef]; Q['nenhum evento vazio (o etapa310 para num deles)'] = not vazio
    return _fim('FE7 A ENTRADA', Q)


# ---------- FE8: curto ou cheio ----------
PEDE = {                      # a cena que pede o cheio de cada um, e o que a frase dele diz: (o que arma, as casas, o resto da cena)
    'seta': (lambda S, f: S['tempo'].append('escuro'), {EU: 0, 'o Aldo': 0, 'b1': 6, 'b2': 9}, {}),
    'escudo': (lambda S, f: None, {EU: 0, 'o Aldo': 3, 'b1': 9, 'b2': 9}, {}),
    'cura': (lambda S, f: q(S, 'o Aldo').update(pv=q(S, 'o Aldo')['pvmax'] // 4), {EU: 0, 'o Aldo': 4, 'b1': 12, 'b2': 12}, {}),
    'amparo': (lambda S, f: (q(S, 'o Aldo').update(sangra=[5, 3]), f.update(sangra=[4, 3])), {EU: 0, 'o Aldo': 2, 'b1': 12, 'b2': 12}, {}),
    'medo': (lambda S, f: None, {EU: 0, 'o Aldo': 0, 'b1': 4, 'b2': 5, 'b3': 7}, dict(inim=lambda: _tres())),
    'afugentar': (lambda S, f: None, {EU: 0, 'o Aldo': 0, 'b1': 4, 'b2': 5}, dict(inim=lambda: [_fera('b1'), _fera('b2')])),
    'espinho': (lambda S, f: None, {EU: 0, 'o Aldo': 0, 'b1': 5}, dict(inim=lambda: [gm('b1')])),
    'sangria': (lambda S, f: f.update(pv=f['pvmax'] // 3), {EU: 5, 'o Aldo': 0, 'b1': 6, 'b2': 12}, {}),
    'prender': (lambda S, f: None, {EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 9}, {}),
    'raízes': (lambda S, f: None, {EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 9}, {}),
    'lança-de-fogo': (lambda S, f: None, {EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 4}, {}),
    'bola-de-fogo': (lambda S, f: None, {EU: 0, 'o Aldo': 5, 'b1': 5, 'b2': 5}, {}),
}
def _fera(nm): import bichos; return bichos.bicho('lobo', nome=nm)
def _cheia(k, ordem=None, ok=None, seed=None, n=80, arma=None, pos=None):
    """a cena que pede o cheio de k, com a ordem (a da mesa, se nenhuma): (S, f, o que saiu na tela, a linha da mesa). Com `ok`, de semente em semente até ele"""
    a_, p_, kw = PEDE[k]; kw = {x: v() if callable(v) else v for x, v in kw.items()}
    for sd in [seed] if seed else range(1, n + 1):
        kw = {x: v() if callable(v) else v for x, v in PEDE[k][2].items()}; S, f = cena([k], seed=sd, pos=pos or p_, **kw); (arma or a_)(S, f); o = next((o for o in agora.opcoes(S, f) if o['k'] == f'{k} cheio'), None); r = manda(S, ordem or (o or {}).get('ordem', f'lancar {k} cheio'))
        if r: return S, f, 'RECUSA ' + r, o
        t = '\n'.join(turno(S, f) for _ in range(2 if T.FEITICOS[k]['grau'] == 2 else 1))
        if ok is None or ok(S, f, t): return S, f, t, o
    return S, f, 'NUNCA', o
def _soma(t, nm='b1'): m = re.search(rf'em {nm}: ([\d,]+) contra', t); return float(m[1].replace(',', '.')) if m else None


def fe8(n):
    Q = {}; CH = TF.CHEIO; Q['a tabela inteira tem a sua cena'] = set(PEDE) == set(CH)
    for k, c in CH.items():
        S, f, t, o = _cheia(k); a_, p_, kw = PEDE[k]; kw = {x: v() if callable(v) else v for x, v in kw.items()}; g2 = T.FEITICOS[k]['grau'] == 2; x0 = p_[EU]
        Q[f'{k}: a mesa o mostra na cena que o pede, com a frase, e a ordem dela vale'] = bool(o) and o['faz'] == c['diz'] and f"{c['mana']} de Mana" in o['preco'] and 'RECUSA' not in t
        S1, f1 = cena([k], pos=p_, **kw); a_(S1, f1); f1.update(regen=0, mana_regen=0); m0 = f1['mana']; manda(S1, o['ordem'] if o else 'x'); t1 = turno(S1, f1)
        Q[f"{k}: gasta o turno todo{', e sai no começo do próximo' if g2 else ''}, e {c['mana']} de Mana"] = m0 - f1['mana'] == c['mana'] and f1['x'] == x0 and (('começa a canalizar' in t1 and MG.nome(k) + ': ' not in t1) if g2 else t1.count(' lança ') + t1.count(' ergue ') + t1.count(' ampara') + t1.count(' cura ') <= 2) and ('sai no começo do próximo turno' in c['diz']) == g2
    S, f, t, o = _cheia('seta', seed=3); S2, f2, t2, _ = _cheia('seta', 'lancar seta em b1', seed=3); Q[f'seta: no escuro, a cheia soma 12 no lance (o −8 do escuro não conta, e +4): {_soma(t2)} e {_soma(t)}'] = _soma(t) - _soma(t2) == 12
    lim = lambda *q_: MG.mira(*q_, False, True); S, f = cena(['seta'], pos={EU: 0, 'o Aldo': 3, 'b1': 6, 'b2': 5}); S['tempo'] += ['chuva', 'escuro']; q(S, 'b1')['cobertura'] = True; Q['seta: nem a chuva, nem gente no caminho'] = MG.mira(S, f, q(S, 'b1'), False) < 0 == lim(S, f, q(S, 'b1'))
    S, f, t, o = _cheia('escudo'); Q['escudo: em você e num dos seus a até 4 casas'] = bool(est(S, EU, 'guardado')) and bool(est(S, 'o Aldo', 'guardado')) and MG.ficha('escudo', True)['alc'] == 4
    S, f, t, o = _cheia('cura'); Q['cura: alcança 4 casas (a curta é colada)'] = q(S, 'o Aldo')['pv'] > q(S, 'o Aldo')['pvmax'] // 4 and f['x'] == 0 and (MG.ficha('cura')['alc'], MG.ficha('cura', True)['alc']) == (1, 4)
    S, f, t, o = _cheia('amparo'); Q['amparo: todos os seus sangrando a até 2 casas'] = not q(S, 'o Aldo').get('sangra') and not f.get('sangra')
    def cair(S, f): q(S, 'o Aldo').update(estado='caido', pv=0, sangra=[5, 3]); f.update(sangra=[4, 3])
    S, f, t, o = _cheia('amparo', arma=cair); Q['amparo: e os caídos'] = not q(S, 'o Aldo').get('sangra') and 'firme' in t.lower() or 'estanca' in t.lower() and not q(S, 'o Aldo').get('sangra')
    dois = lambda S, f, t: len(re.findall(r'em b[12]: ', t)) == 2; S, f, t, o = _cheia('medo', ok=dois); Q['medo: no alvo e em mais um a 1 casa dele; o que está a 3, não'] = dois(S, f, t) and 'em b3' not in t; S, f, t, o = _cheia('afugentar', ok=dois); Q['afugentar: no alvo e em mais um bicho a 1 casa'] = dois(S, f, t)
    pega = lambda S, f, t: 'o veneno entra' in t; S, f, t, o = _cheia('espinho', ok=pega); d = int(re.search(r'espinho[^:]*: (\d+) em b1', t)[1]); v = q(S, 'b1')['veneno']; S2, f2, t2, _ = _cheia('espinho', 'lancar espinho em b1', ok=pega); d2 = int(re.search(r'espinho[^:]*: (\d+) em b1', t2)[1]); v2 = q(S2, 'b1')['veneno']
    Q[f'espinho: o veneno morde o dobro por 5 rodadas ({v[0]} de um golpe de {d}; o curto, {v2[0]} de {d2}, por {v2[1]})'] = abs(v[0] / d - 2 * v2[0] / d2) < 0.12 and (v[1], v2[1]) == (5, 3); a, b = _cheia('espinho', seed=5)[2], _cheia('espinho', 'lancar espinho em b1', seed=5)[2]; Q['espinho: +4 no lance'] = _soma(a) - _soma(b) == 4
    fere_ = lambda S, f, t: 'recupera' in t; S, f, t, o = _cheia('sangria', ok=fere_); d, g = int(re.search(r'sangria[^:]*: (\d+) em b1', t)[1]), int(re.search(r'recupera (\d+)', t)[1]); S2, f2, t2, _ = _cheia('sangria', 'lancar sangria em b1', ok=fere_); Q[f'sangria: devolve tudo o que tirou ({g} de {d}), e quem está colado não bate antes'] = g == d and 'colado' not in t and 'colado' in t2
    for k in ('prender', 'raízes'):
        S, f, t, o = _cheia(k, ok=_pega); S2, f2, t2, _ = _cheia(k, f'lancar {k} em b1', ok=_pega); Q[f"{k}: 4 turnos em vez de 2, e puxa o alvo 1 casa ({est(S, 'b1', 'preso')} e {est(S2, 'b1', 'preso')})"] = (est(S, 'b1', 'preso'), est(S2, 'b1', 'preso')) == (4, 2) and (q(S, 'b1')['x'], q(S2, 'b1')['x']) == (4, 5)
    ambos = lambda S, f, t: all(re.search(rf'fogo[^:]*: [1-9]\d* em {b}', t) for b in ('b1', 'b2')); S, f, t, o = _cheia('lança-de-fogo', ok=ambos); Q['lança de fogo: fere cada inimigo na linha até o alvo'] = ambos(S, f, t) and o['ordem'].endswith('em b1')
    def lanca(meio, n_=260):
        v = []
        for sd in range(1, n_):
            S, f = cena(['lança-de-fogo'], seed=sd, pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 4 if meio else 12}); [x.update(pv=5000, pvmax=5000) for x in (q(S, 'b1'), q(S, 'b2'))]; manda(S, 'lancar lança de fogo cheia em b1'); t = turno(S, f) + turno(S, f); m = re.search(r'fogo[^:]*: (\d+) em b1', t)
            if m and 'CRÍTICO' not in t: v.append(int(m[1]))
        return sum(v) / max(1, len(v))
    r = lanca(True) / lanca(False); Q[f'lança de fogo: o corpo no caminho tira 30% da força dela ({r:.2f})'] = abs(r - 0.7) < 0.1
    S, f, t, o = _cheia('bola-de-fogo', ok=lambda S, f, t: 'em b1' in t and 'em b2' in t); Q['bola de fogo: poupa os seus'] = 'Aldo:' not in t and q(S, 'o Aldo')['pv'] == q(S, 'o Aldo')['pvmax']
    # o que não se pede não aparece, e o que não serve é recusado antes de gastar
    fora = {'seta': {}, 'escudo': dict(meus=[]), 'cura': {}, 'amparo': {}, 'medo': dict(inim=[gm('b1')]), 'afugentar': dict(inim=[_fera('b1')]), 'espinho': {}, 'sangria': {}, 'prender': {}, 'raízes': {}, 'lança-de-fogo': dict(inim=[gm('b1')]), 'bola-de-fogo': {}}
    for k, kw in fora.items(): S, f = cena([k], pos={EU: 0, 'b1': 2, **({'o Aldo': 0} if 'meus' not in kw else {}), **({'b2': 8} if 'inim' not in kw else {})}, **kw); fora[k] = any(o['k'] == f'{k} cheio' for o in agora.opcoes(S, f))
    Q['na cena que não o pede, a mesa não o mostra' + (f' (mostra: {[k for k, v in fora.items() if v]})' if any(fora.values()) else '')] = not any(fora.values())
    for k in ('prender', 'raízes'): S, f = cena([k], inim=[gm('b1')], pos={EU: 0, 'o Aldo': 0, 'b1': 5}); Q[f'{k}: contra um só, a mesa não o mostra (dois curtos rendem mais), e a ordem à mão vale'] = not any(o['k'] == f'{k} cheio' for o in agora.opcoes(S, f)) and manda(S, f'lancar {k} cheio em b1') is None
    S, f = cena(['clarão', 'seta']); m = f['mana']; Q['o que só tem o curto é recusado, e diz qual dos seus tem o cheio'] = 'só tem o curto' in (manda(S, 'lancar clarão cheio em b1') or '') and 'seta' in manda(S, 'lancar clarão cheio em b1') and f['mana'] == m
    S, f = cena(['escudo'], meus=[]); Q['o cheio que não mudaria nada é recusado, com o preço do curto'] = 'não muda nada aqui' in (manda(S, 'lancar escudo cheio') or '')
    S, f = cena(['seta'], pos={EU: 0, 'b1': 5}); f['mana'] = 1; manda(S, 'lancar seta cheia em b1'); t = turno(S, f); Q['sem Mana para o cheio, não sai, e a luta diz o preço dos dois'] = 'seta' not in t and any('não tem Mana para seta cheia' in x and 'sem o cheio, custa' in x for x in S['paradas'])
    S, f = cena(['seta']); Q['a palavra vale de todo jeito: cheio, CHEIA, antes ou depois do alvo'] = not any(manda(S, x) for x in ('lancar seta cheio em b1', 'lancar seta CHEIA em b1', 'lancar seta em b1 cheia'))
    casos = [(lambda: [P.mago('m')], lambda: [P.lanc5('arcano', ['seta', 'lança-de-fogo', 'bola-de-fogo', 'prender', 'escudo'], 'a')], {}), (lambda: [P.clerigo('c'), gm('a1')], lambda: [P.bruxa('b'), gm('b1')], {}), (lambda: [P.lanc5('verde', ['raízes', 'espinho', 'afugentar'], 'v')], lambda: [gm('g', amuleto=R)], dict(inicio='longe'))]
    guarda = dict(CH); com = [_luta_velha(sd, casos) for sd in range(1, 25)]
    try: CH.clear(); sem = [_luta_velha(sd, casos) for sd in range(1, 25)]
    finally: CH.update(guarda)
    Q['quem o jogador não comanda segue no curto: 24 lutas iguais, dado por dado, com e sem a tabela'] = com == sem and not any('chei' in x for x in com)
    return _fim('FE8 CURTO OU CHEIO', Q)


# ---------- FE9: o mago que não anda sozinho ----------
def _corre(S, ordens=(), n=14):
    """a luta como a mesa a corre: a cada parada, a próxima ordem da fila (sem ordem, segue): (as paradas, as casas por onde quem lança passou)"""
    P_ = []; X = [q(S, EU)['x']]; ordens = list(ordens); p = luta.corre(S, interativo=True)
    while p == 'parada' and n:
        P_.append(list(S['paradas'])); n -= 1
        if ordens and ordens[0]: manda(S, ordens[0])
        ordens = ordens[1:]; p = luta.corre(S, interativo=True); X.append(q(S, EU)['x'])
    return P_, X


def fe9(n):
    Q = {}; sem = 'luta de longe e está sem ordem: segura onde está'; so = 'e não tem outra ordem: segura onde está'; juntas = lambda P_: ' · '.join(x for L in P_ for x in L)
    K = {'arcano': ['seta', 'escudo'], 'verde': ['espinho', 'raízes'], 'pacto': ['sangria', 'mau-olhado']}
    anda = []; pergunta = []; bate = 0
    for t, ks in K.items():
        for sd in range(1, 11):
            S, f = cena(ks, trad=t, seed=sd, inicio='longe', pos={}); S['r'] = 0; P_, X = _corre(S, n=3)
            if len(set(X)) > 1: anda.append((t, sd, X))
            if sem not in juntas(P_): pergunta.append((t, sd))
    Q['sem ordem nenhuma, ela não dá um passo (30 lutas, as três tradições do cajado)' + (f' (andou: {anda[:3]})' if anda else '')] = not anda; Q['e a luta para e pergunta' + (f' (não: {pergunta[:3]})' if pergunta else '')] = not pergunta
    S, f = cena(['seta', 'escudo'], pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 9}); manda(S, 'lancar seta em b1'); t = turno(S, f); Q['lançado o feitiço, segura onde está, e a luta para com a razão'] = f['x'] == 0 and any(so in x and 'seta' in x for x in S['paradas']) and S['ordens'][EU]['acao'] == 'segurar' and t.count(' lança ') == 1
    S['paradas'] = []; t = turno(S, f); Q['no turno seguinte segue segurando, sem perguntar outra vez'] = f['x'] == 0 and not S['paradas']
    S, f = cena(['seta', 'escudo'], pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 9}); manda(S, 'atacar b1'); manda(S, 'lancar seta em b1'); turno(S, f); Q['quem tinha ordem de antes volta a ela'] = S['ordens'][EU]['acao'] == 'atacar' and not any(so in x for x in S['paradas'])
    S, f = cena(['seta', 'escudo'], pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 9}); manda(S, 'lancar seta em b1 sempre'); t = '\n'.join(turno(S, f) for _ in range(3)); Q['com `sempre`, segue lançando, sem andar'] = t.count(' lança ') >= 5 and f['x'] == 0
    for vivo in (True, False):                              # (jogador de magia) a ordem que seguia num alvo que caiu não volta debaixo da ordem nova (o mago passava a vez batendo de cajado)
        S, f = cena(['seta', 'clarão'], pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 6}); luta.leva(S, [f'{EU}: lancar seta em b1 sempre']); vivo or q(S, 'b1').update(estado='morto', pv=0); luta.leva(S, [f'{EU}: lancar clarão em b2']); turno(S, f)
        Q['o feitiço de uma vez volta ao que segue, se o alvo dele está de pé' if vivo else 'e, se o alvo dele caiu, pergunta: a ordem acabada não volta'] = (S['ordens'][EU].get('alvo') == 'b1') if vivo else (S['ordens'][EU]['acao'] == 'segurar' and any(so in x for x in S['paradas']))
    S, f = cena(['raio', 'seta'], pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 9}); manda(S, 'lancar raio em b1'); turno(S, f); a = list(S['paradas']); turno(S, f); Q['o feitiço longo: a pergunta vem quando ele sai, e não antes'] = not any(so in x for x in a) and any(so in x for x in S['paradas']) and f['x'] == 0
    S, f = cena(['seta', 'escudo'], pos={EU: 0, 'o Aldo': 0, 'b1': 7, 'b2': 9}); manda(S, 'lancar seta em b1'); q(S, 'b1').update(estado='morto', pv=0); turno(S, f); Q['o alvo caiu antes: guarda a Mana e o lugar, e pergunta'] = f['mana'] == 40 and f['x'] == 0 and any('não está mais de pé' in x for x in S['paradas'])
    for sd in range(1, 12):
        S, f = cena(['seta', 'escudo'], seed=sd, pos={EU: 5, 'o Aldo': 0, 'b1': 6, 'b2': 12}); S['ordens'][EU] = dict(acao='segurar'); bate += 'b1' in turno(S, f)
    Q[f'segurando, bate em quem chega ({bate} de 11 turnos)'] = bate >= 9
    Q['o mago do mundo, que o jogador não comanda, segue a cabeça dele'] = not _pergunta_sozinho()
    def aco(sd):
        luta.semente(sd); S = luta.nova([gm(EU, amuleto=R), P.arqueira('o Aldo')], [gm('b1'), gm('b2')], inicio='longe', quieto=False); q(S, EU)['controla'] = True; luta.corre(S); return '\n'.join(S['log'])
    com = [aco(sd) for sd in range(1, 21)]; g = MG.sem_ordem
    try: MG.sem_ordem = lambda S, f: None; sem_ = [aco(sd) for sd in range(1, 21)]
    finally: MG.sem_ordem = g
    Q['quem luta com o aço segue como antes: 20 lutas iguais, dado por dado'] = com == sem_
    def perto(arma): S, f = cena(['seta', 'escudo']); f['arma'] = dict(f['arma'], item=arma); S['itens'][arma] = dict(S['itens'].get(arma) or {}, familia='espada'); return MG.de_longe(S, f)
    Q['quem tem espada na mão, mesmo sabendo a seta, não é tomado por quem luta de longe'] = not perto('uma espada'); S, f = cena(['juízo', 'cura']); Q['nem o clérigo da maça, que briga de perto'] = not MG.de_longe(S, f)
    # (o jogador de magia) o pé da tela e a dureza de quem luta de longe com feitiço
    with tempfile.TemporaryDirectory() as d:
        ex = {}
        for nm, ks, arma in (('mago', ['seta', 'escudo'], None), ('espada', ['seta', 'escudo'], 'uma espada')):
            S, f = cena(ks)
            if arma: f['arma'] = dict(f['arma'], item=arma); S['itens'][arma] = dict(familia='espada')
            json.dump(S, open(os.path.join(d, 'l.json'), 'w'), default=list); ex[nm] = MG.exemplo(os.path.join(d, 'l.json'), EU)
    Q['o pé da tela que abre a luta manda o mago lançar, e quem tem espada atacar'] = ex == {'mago': 'lancar seta sempre', 'espada': 'atacar'}
    import bichos, habilidade, random, tabelas_habilidades as H
    import conta
    E, pid = nascido('torre', 'a'); k = max(60, n); err = [0, 0]; dz = []
    for esp, qt in (('goblin', 2), ('goblin', 4), ('javali', 1)):
        v = 0
        for sd in range(k):
            luta.semente(sd); S = luta.nova([estado.lutador(E, pid)], bichos.bando(esp, random.Random(sd), n=qt), quieto=True, inicio='longe')
            if not sd: ps = [[[pf(f) for f in S['L'] if f['lado'] == l] for l in 'AB'] for pf in (conta._perfil, lambda f: habilidade._perfil_da_dureza(S, f))]; dz.append(habilidade.dureza_luta(S)['A'])
            luta.corre(S, interativo=False); v += S['fim'] == 'A'
        for i, p in enumerate(ps): err[i] += abs(conta.chance_perfis(*p) - v / k) / 3 * 100
        dz[-1] = (dz[-1], H.dureza(1 - v / k))
    Q[f'a dureza da luta do mago chega mais perto da luta de verdade (o erro da conta, de {err[0]:.0f} para {err[1]:.0f} pontos; a dureza dita e a medida: {dz})'] = err[1] < err[0] - 5 and abs(dz[-1][0] - dz[-1][1]) <= 1
    return _fim('FE9 O MAGO QUE NÃO ANDA SOZINHO', Q)


def _pergunta_sozinho():
    """a luta de um mago que ninguém comanda para por falta de ordem dele?"""
    for sd in range(1, 9):
        S, f = cena(['seta', 'escudo'], seed=sd, inicio='longe'); f['controla'] = False; S['r'] = 0; P_, X = _corre(S, n=3)
        if any('sem ordem' in x or 'não tem outra ordem' in x for L in P_ for x in L): return True
    return False


# ---------- FE10: o nome como se escreve ----------
def fe10(n):
    import magia_mundo as MM
    Q = {}; sem = lambda x: T.chave_nome(x); mau = []; fora = []
    def jeitos(k): return {k, k.replace('-', ' '), k.upper(), k.replace('-', ' ').title(), sem(k), sem(k).replace(' ', '-')}
    for k in T.FEITICOS:
        for j in jeitos(k):
            f, u = T.acha_feitico(j.split(), ()); mau += [(k, j, f)] if f != k else []; pos = T.feitico_dito(['lancar'] + j.split() + ['alvo'], 1); fora += [(k, j, pos)] if pos[1] != k else []
    Q[f'os {len(T.FEITICOS)} nomes, com espaço, com hífen, sem acento, em maiúscula: a luta e os comandos leem todos' + (f' (não: {(mau + fora)[:3]})' if mau + fora else '')] = not mau and not fora
    ruim = []
    for k, s in TM.FEITICOS.items():                        # na ordem da luta, com o alvo no fim
        if s['tipo'] == 'rito' or k in T.TRUQUES or T.FEITICOS[k]['grau'] >= 5: continue
        S, f = cena([k], trad=T.FEITICOS[k]['de'] if T.FEITICOS[k]['de'] != 'todas' else 'arcano', inim=[_fera('b1'), gm('b2')], pos={EU: 0, 'o Aldo': 1, 'b1': 3, 'b2': 9}); q(S, 'b1')['maldito'] = True; S.setdefault('campo', {})['névoa'] = dict(quem='b2', poe='neblina', pos=True); S['tempo'].append('escuro' if k == 'névoa' else 'neblina'); f.update(pv=f['pvmax'] // 2, sangra=[2, 3])      # (há o que curar, o que estancar e o que desfazer: o feitiço que não teria o que fazer é recusado, FE16)
        fim = {'area': 'casa 3', 'chuva': 'casa 3'}.get(s['tipo'], 'em b1' if s['tipo'] in MG.HOSTIS else '')
        for j in (k.replace('-', ' '), sem(k).replace('-', ' ').upper()):
            r = manda(S, f'lancar {j} {fim}'.strip()); o = S['ordens'].get(EU) or {}
            if r or o.get('feitico') != k: ruim.append((k, j, r))
    Q['na ordem da luta, com espaço e sem acento, em quem se quer' + (f' (não: {ruim[:3]})' if ruim else '')] = not ruim
    S, f = cena(['cura-em-roda', 'cura'], pos={EU: 0, 'o Aldo': 1}); q(S, 'o Aldo')['pv'] //= 2; r = manda(S, 'lancar cura em roda'); a = S['ordens'][EU]['feitico']; manda(S, 'lancar cura em o Aldo'); Q['"cura em roda" não é "cura" em alguém chamado roda'] = not r and a == 'cura-em-roda' and S['ordens'][EU]['feitico'] == 'cura' and S['ordens'][EU]['alvo'] == 'o Aldo'
    S, f = cena(['seta'], inim=[gm('goblin 1'), gm('elemental de lama')]); Q['o nome do alvo também: sem o "em", em maiúscula, com artigo dentro'] = not manda(S, 'lancar seta goblin 1') and S['ordens'][EU]['alvo'] == 'goblin 1' and not manda(S, 'lancar seta em Elemental de Lama') and S['ordens'][EU]['alvo'] == 'elemental de lama'
    r = manda(S, 'lancar setta em goblin 1') or ''; Q['o que não existe é recusado, com o parecido e o que ela sabe'] = 'feitiço desconhecido' in r and 'seta' in r.split('sabe:')[0] and 'sabe: seta' in r
    antes = dict(S['ordens'][EU]); Q['o que sobra depois do nome é recusado, e não vira outro alvo'] = all(manda(S, x) for x in ('lancar seta no escuro', 'lancar seta forte em goblin 1', 'lancar seta fulano')) and S['ordens'][EU] == antes
    # a poção
    ps = []
    for j in ('cura', 'cura:0', 'poção de cura', 'pocao de cura', 'POÇÃO DE CURA', 'poção de cura Comum', 'pocao de cura comum', 'uma poção de cura'):
        S, f = cena(['seta']); f['carga'] = {'cura:0': 2}; f['pv'] = f['pvmax'] // 3; r = manda(S, f'beber {j}'); t = turno(S, f); ps += [(j, r)] if r or f['carga'].get('cura:0') != 1 or f['pv'] <= f['pvmax'] // 3 else []
    Q['a poção, na luta: de todo jeito que se diga' + (f' (não: {ps[:3]})' if ps else '')] = not ps
    S, f = cena(['seta'], pos={EU: 0, 'o Aldo': 1}); f['carga'] = {'cura:0': 1}; q(S, 'o Aldo')['pv'] = q(S, 'o Aldo')['pvmax'] // 3; r = manda(S, 'beber poção de cura em o Aldo'); turno(S, f); Q['e dada a outro'] = not r and q(S, 'o Aldo')['pv'] > q(S, 'o Aldo')['pvmax'] // 3 and not f['carga'].get('cura:0')
    E, pid = feiticeiro('arcano', 'fio-aceso'); p = E['gente'][pid]; p['carga'] = {'cura:0': 3, 'antídoto:0': 1}; p['pv'] = estado.pv_max(p) // 2; ps = []
    with pasta(E):
        for i, j in enumerate((['poção', 'de', 'cura'], ['pocao', 'de', 'cura', 'Comum'])):
            r, t, D = comando('alquimia', 'beber', *j); ps += [(j, r, t)] if r or D['gente'][pid]['carga'].get('cura:0', 0) != 2 - i else []
        r, t, D = comando('alquimia', 'beber', 'antidoto'); r2, t2, D2 = comando('alquimia', 'beber', 'pocao', 'de', 'nada')
        Q['a poção, fora da luta, pelo comando' + (f' (não: {ps})' if ps else '')] = not ps; Q['o antídoto sem acento é lido (e recusado só se não há veneno), e o que não existe é recusado'] = 'desconhec' not in (r or '') and 'não há' not in (r or '')[:12] and bool(r2)
    # o comando de verdade, num processo de verdade (as palavras soltas, como a linha de comando as entrega)
    E, pid = nascido('torre', 'a')
    with pasta(E) as d:
        c, o = _cli(d, 'magia_mundo.py', 'licao', 'Fio', 'Aceso'); c2, o2 = _cli(d, 'magia_mundo.py', 'lancar', 'fyo', 'aceso'); Q['num processo de verdade: `python3 magia_mundo.py licao Fio Aceso`'] = c == 0 and 'sabe fio aceso' in o.lower(); Q['e o nome errado diz o parecido'] = c2 != 0 and 'fio aceso' in o2.lower()
    return _fim('FE10 O NOME COMO SE ESCREVE', Q)


# ---------- FE11: a lição de magia ----------
def _aluno():
    """quem acabou de nascer na torre: (o mundo, ele, quem o criou, outro que ensina o arcano aqui, um feitiço de grau 1 que esse outro sabe e ele não)"""
    E, pid = nascido('torre', 'a'); p = E['gente'][pid]; m = next(k for k, v in p['lacos'].items() if v in ('mestre', 'pai', 'mãe') and E['gente'][k].get('feiticos')); p['moedas'] = 500
    g1 = lambda k: [f for f in E['gente'][k].get('feiticos') or [] if T.FEITICOS[f]['de'] == 'arcano' and T.FEITICOS[f]['grau'] == 1 and f not in p['feiticos']]
    o = next(k for k in daqui(E, pid) if k != m and len(g1(k)) >= 2); return E, pid, m, o, g1(o)[0]


def _pede(o, x, face):
    """o pedido de que ensine, como a mesa manda: a chance antes (`conta`), o dado depois (`pede`)"""
    comando('fala', 'conta', o, f'ensina={x}'); return comando('fala', 'pede', o, f'ensina={x}', face=face)
def _quase(E, pid, f):
    """quantos blocos de estudo deixam faltando um só para aprender este feitiço"""
    import magia_mundo as MM, talento
    p = E['gente'][pid]; return talento.blocos(p, MM.trad_de(p, f), W.ESTUDO[T.FEITICOS[f]['grau']]) - 1
def _face_do_preco(E, o, f):
    """a face do dado em que este pedido se ganha com um preço"""
    for x in range(2, 20):
        with pasta(E): r, t, D = _pede(o, f, [x])
        if any(q_.get('ensina') for q_ in D['turno']['perguntas']): return x, t, D
    return None, '', None


def fe11(n):
    import ensino, magia_mundo as MM, tabelas_habilidades as H, contrato
    Q = {}; E, pid, m, o, f = _aluno(); p = E['gente'][pid]; G = E['gente']; ch = ensino.cheio(E, o); nm = G[o]['nome']; nf_ = T.nome_feitico(f); est_ = lambda *a: comando('magia_mundo', 'estudar', *a, 'blocos=1'); gasto = lambda D: p['moedas'] - D['gente'][pid]['moedas']
    # a casa
    linha = next(x for x in MM.mesa(E) if 'A VOCÊ, o primeiro feitiço' in x); cmd = re.search(r'magia_mundo\.py estudar (\S+) com=(\S+?)`', linha); prim = cmd[1]; Q['a mesa diz que quem o criou ensina o primeiro sem cobrar, com o comando'] = cmd[2] == m and T.FEITICOS[prim]['grau'] >= 1
    with pasta(E):
        r, t, D = est_(prim, f'com={m}'); Q[f'a casa: o primeiro feitiço ({T.nome_feitico(prim)}), pelo comando da mesa, sem cobrar'] = not r and gasto(D) == 0 and 'quem criou você não cobra o primeiro feitiço' in t and D['gente'][pid]['marca'].get('licao_casa') == prim
        outro = next(x for x in G[m]['feiticos'] if T.FEITICOS[x]['grau'] and x != prim and x not in p['feiticos']); c = ensino.conta(D, pid, m, outro); Q['a escolha é uma só: o segundo sai pelo preço de sempre'] = c['prata'] == ensino.cheio(E, m) and not c['diz'] and ensino.conta(D, pid, m, prim)['prata'] == 0
        tr = [x for x in G[m]['feiticos'] if T.FEITICOS[x]['grau'] == 0 and x not in p['feiticos']]; Q['truque da casa, quem o criou não cobra'] = all(ensino.conta(D, pid, m, x)['prata'] == 0 for x in tr) and bool(tr); Q['a mesa passa a dizer qual ele escolheu'] = any(f'A VOCÊ, {T.nome_feitico(prim)} sem cobrar' in x for x in MM.mesa(D))
    with pasta(E): r, t, D = est_(f, f'com={o}'); Q[f'quem não o criou cobra ({ch} de prata o bloco)'] = not r and gasto(D) == ch and D['gente'][o]['moedas'] == G[o]['moedas'] + ch
    # o pedido na fala: de graça
    with pasta(E):
        r, t, D = comando('fala', 'conta', o, f'ensina={f}'); Q['o `conta` diz a chance e o preço de hoje, sem rolar'] = not r and f'{ch} de prata por bloco' in t and f'fala.py pede {o} ensina={f}' in t and not D['gente'][pid]['marca'].get('ensina') and D['relogio'] == E['relogio']
        r, t, D = _pede(o, nf_.title(), ALTO); c = (D['gente'][pid]['marca'].get('ensina') or {}).get(f) or {}; Q['ganho por 6 ou mais: ensina sem cobrar, e já vale'] = not r and c.get('como') == 'graca' and 'COMBINADO' in t and f'estudar {f} com={o}' in t; Q['a mesa o diz'] = any(f'A VOCÊ, {nf_} sem cobrar' in x for x in MM.mesa(D))
        r2, t2, D2 = comando('fala', 'pede', o, f'ensina={f}', face=ALTO); Q['pedir de novo o que já está dado não rola'] = 'Nada rolou' in (r2 or ''); r, t, D = est_(f, f'com={o}'); Q['e a lição sai sem prata'] = not r and gasto(D) == 0 and 'o combinado: sem cobrar' in t
        E2 = estado.carrega(); E2['gente'][pid]['marca']['estudo'][f] = _quase(E2, pid, f); quieto(estado.grava, E2); r, t, D = est_(f, f'com={o}'); Q['aprendido, o combinado cumprido sai da ficha'] = f in D['gente'][pid]['feiticos'] and f not in (D['gente'][pid]['marca'].get('ensina') or {})
    # o não
    with pasta(E):
        r, t, D = _pede(o, f, BAIXO); c = (D['gente'][pid]['marca'].get('ensina') or {}).get(f) or {}; dia = E['relogio']['dia']; Q['o não vale por 7 dias, e a tela diz até quando'] = c.get('como') == 'nao' and c['dia'] == dia + 7 and f'Dia {dia + 7}' in t
        r2, t2, D2 = comando('fala', 'pede', o, f'ensina={f}', face=ALTO); Q['antes disso, o pedido é recusado sem rolar'] = 'Nada rolou' in (r2 or '') and f'Dia {dia + 7}' in r2; Q['e a lição segue pelo preço cheio'] = ensino.conta(D, pid, o, f)['prata'] == ch
        D['relogio']['dia'] = dia + 7; quieto(estado.grava, D); r, t, D = _pede(o, f, ALTO); Q['passada a semana, ouve outra vez'] = not r and ((D['gente'][pid]['marca'].get('ensina') or {}).get(f) or {}).get('como') == 'graca'
    # com um preço: a letra
    face, t, P1 = _face_do_preco(E, o, f); q_ = next(x for x in P1['turno']['perguntas'] if x.get('ensina')); Q['ganho por menos: a pergunta abre com as três trocas e os números'] = set(q_['opcoes']) == set('abcd') and str(ch) in q_['opcoes']['c'] and f"Dia {E['relogio']['dia'] + 7}" in q_['opcoes']['b'] and 'bloco' in q_['opcoes']['a']
    def letra(l):
        with pasta(P1): r, t, D = comando('turno', 'responde', f"{q_['n']}{l}"); return r, t, D
    for l, como in dict(a='servico', b='prazo', c='metade').items():
        r, t, D = letra(l); c = (D['gente'][pid]['marca'].get('ensina') or {}).get(f) or {}; Q[f'a letra {l} já combina ({como})'] = not r and c.get('como') == como and 'Combinado:' in t and not any(x.get('ensina') for x in D['turno']['perguntas'])
        with pasta(D):
            ag = estado.agora(D); r, t, X = est_(f, f'com={o}'); g_ = D['gente'][pid]['moedas'] - X['gente'][pid]['moedas']; anda = estado.agora(X) - ag
            if l == 'a': Q[f'em serviço: sem prata, e a lição leva um bloco de trabalho a mais ({anda} blocos)'] = not r and g_ == 0 and anda == 2 and 'em serviço' in t
            if l == 'c': Q[f'metade da prata: {g_}, e não {ch}'] = not r and g_ == max(1, ch // 2)
            if l == 'b': Q['um prazo: até lá, o preço cheio'] = not r and g_ == ch and ensino.conta(D, pid, o, f)['prata'] == ch; D['relogio']['dia'] = c['dia']; Q['e, chegado o dia, sem cobrar'] = ensino.conta(D, pid, o, f)['prata'] == 0
    r, t, D = letra('d'); Q['a letra d desiste, e nada fica combinado'] = not r and not (D['gente'][pid]['marca'].get('ensina') or {}).get(f) and not any(x.get('ensina') for x in D['turno']['perguntas'])
    # as recusas, antes de qualquer dado
    with pasta(E), sem_dado():
        naosabe = next(x for x in T.FEITICOS if T.FEITICOS[x]['de'] == 'arcano' and T.FEITICOS[x]['grau'] == 3 and x not in G[o]['feiticos']); fe_ = next(k for k in daqui(E, pid) if G[k].get('tradicao') == 'fé'); cur = next(x for x in G[fe_]['feiticos'] if T.FEITICOS[x]['de'] == 'fé')
        Q['pedir o que ele não sabe é recusado'] = 'não ensina o que não sabe' in (comando('fala', 'pede', o, f'ensina={naosabe}')[0] or ''); Q['pedir o de outra tradição também'] = 'uma tradição por pessoa' in (comando('fala', 'pede', fe_, f'ensina={cur}')[0] or '')
        r = comando('fala', 'pede', o, 'pequeno', f'que me ensine {nf_} sem cobrar')[0] or ''; Q['o pedido dito menor do que é não rola: a chance certa vai à mesa antes'] = 'Nada rolou' in r and f'ensina={f}' in r
    E3 = copy.deepcopy(E); E3['gente'][pid]['moedas'] = 0
    with pasta(E3), sem_dado(): r, t, D = est_(f, f'com={o}'); Q['sem a prata, a lição para e diz o caminho'] = 'PAROU' in t and f'fala.py conta {o} ensina={f}' in t and D['relogio'] == E3['relogio']
    with pasta(E), sem_dado():
        r, t, D = comando('ensino', 'combina', *nf_.split(), f'com={o}', 'metade', 'trocou', 'por', 'lenha'); Q['SÓ O MESTRE: o que se combinou na cena, sem dado'] = not r and (D['gente'][pid]['marca'].get('ensina') or {}).get(f, {}).get('como') == 'metade'
    # a técnica pedida na fala
    kh = next(((k, h) for k in daqui(E, pid) for h in G[k].get('habilidades') or {} if h in H.HABILIDADES and h not in (p.get('habilidades') or {})), None)
    with pasta(E): r, t, D = _pede(kh[0], kh[1], ALTO); Q[f"a técnica pedida assim ({H.HABILIDADES[kh[1]]['nome']}) também vale"] = not r and (D['gente'][pid]['marca'].get('ensino_aceito') or {}).get('chave') == kh[1]
    # quem não é mago
    for molde in ('guarda', 'forja', 'mercador'):
        E, pid = nascido(molde, 'a'); L = [x for x in MM.voce(E) if x.startswith('Magia: ')]; p = E['gente'][pid]; Q[f'{molde}: a ficha diz a Mana, e que está sem tradição'] = len(L) == 1 and f'Mana {estado.mana(p)} de {estado.mana_max(p)}' in L[0] and 'sem tradição' in L[0]; Q[f'{molde}: onde há santuário, a ficha diz a porta da fé; onde não há, não'] = ('magia_mundo.py voto' in L[0]) == (E['lugares'][p['lugar']].get('santuario') is not None)
        c = re.search(r'magia_mundo\.py estudar (\S+) com=(\S+?)`', L[0])
        if not c: Q[f'{molde}: onde ninguém ensina, a ficha o diz'] = 'aqui ninguém ensina o arcano' in L[0]; continue
        p['moedas'] = 100; p.setdefault('marca', {})['estudo'] = {c[1]: _quase(E, pid, c[1])}
        with pasta(E): r, t, D = est_(c[1], f'com={c[2]}'); Q[f"{molde}: e o comando dela ensina de verdade ({E['gente'][c[2]]['nome']}, {T.nome_feitico(c[1])}): ele entra no arcano, e a tela avisa que as outras se fecham"] = not r and c[1] in D['gente'][pid]['feiticos'] and D['gente'][pid].get('tradicao') == 'arcano' and 'ENTRA NO ARCANO' in t
    # (o jogador de magia) o ermo do laço ensina de perto, como o santuário
    E, pid = nascido('druida', 'a'); p = E['gente'][pid]; v = next(f for f, x in T.FEITICOS.items() if x['grau'] == 1 and x['de'] == 'verde' and f not in p['feiticos']); erm = p['laco']['ermo']
    with pasta(E): r, t, D = est_(v, 'ermo'); Q['ao pé do ermo do laço, o druida estuda nele'] = not r and int(D['gente'][pid]['marca']['estudo'].get(v, 0)) == int((p['marca'].get('estudo') or {}).get(v, 0)) + 1
    p['lugar'] = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') not in ('ermo', 'estrada', 'masmorra') and erm not in (l.get('vizinhos') or []))
    with pasta(E): r, t, D = est_(v, 'ermo'); Q['longe dele, não: a tela diz onde, e nada passa'] = 'está longe daqui' in (r or '') and D['relogio'] == E['relogio']
    import unica, historia_publica; at = [o['chave'] for o, *_ in unica.de(E['gente'][pid], E) if o['quando'] != 'passiva']      # (o jogador de magia) a única pelo nome que a tela mostra
    with pasta(E): r, t, D = comando('unica', 'usa', 'nada disso'); Q['a única que não existe: a tela diz as suas'] = 'não há a habilidade "nada disso"' in (r or '') and all(unica.U.hab(k)['nome'] in r for k in at)
    for k in at:
        with pasta(E): r, t, D = comando('unica', 'usa', *unica.U.hab(k)['nome'].split()); Q[f"a única pelo nome da tela ({unica.U.hab(k)['nome']})"] = 'não há a habilidade' not in (r or '') + t
    Q['a crônica não chama Genoveva de sozinho'] = 'sozinho' not in historia_publica.limpa('Genoveva segurou sozinho a ponte de Pedra Verde contra um bando inteiro.')
    import fio, historia; ls = historia.lendas_mortas(E['mundo'].get('cronica') or []); ha = [x['nome'] for x in ls if fio.do_sangue(dict(povo='elfo'), x)]
    from collections import Counter; saiu = Counter()
    for i in range(12):
        F = copy.deepcopy(E); F['gente'][pid].update(povo='elfo', nome=f'Prova {i}'); fio.berco, velho = (lambda E, p: 'fora'), fio.berco
        try: saiu[fio.tira(F, pid)[0]['antepassado']['nome']] += 1
        finally: fio.berco = velho
    Q[f'o antepassado do elfo é elfo, se a crônica tem um ({dict(saiu)})'] = not ha or set(saiu) <= set(ha)
    # (o jogador de magia) o rito de quebrar a maldição tem quem o faça: o clérigo Mestre, no santuário, sem o feitiço na lista
    E, pid = nascido('templo', 'a'); lid = E['gente'][pid]['lugar']; cl = next(k for k, q in sorted(E['gente'].items()) if k != pid and q['estado'] == 'vivo' and q['lugar'] == lid and q.get('tradicao') == 'fé' and MM.voto_vale(q)); q = E['gente'][cl]
    q['feiticos'] = [f for f in q['feiticos'] if f != 'quebrar-maldição']; q['maestria']['fé'] = 4; Q['o rito: a mão de Treinado, sem o feitiço, não'] = bool(MM.pode_quebrar(E, q))
    q['maestria']['fé'] = 6; Q['a de Mestre, num santuário, sim'] = MM.pode_quebrar(E, q) is None; Q['e a maldição lida diz o nome e a ordem'] = f'quem={cl}`' in MM.quem_quebra(E, pid)
    s0 = E['lugares'][lid].pop('santuario'); Q['fora do santuário, não'] = bool(MM.pode_quebrar(E, q)); E['lugares'][lid]['santuario'] = s0
    # (o jogador de magia) nenhum feitiço dos graus 1 a 4 sem quem o ensine
    for sd in (1, 2, 3):
        E = quieto(mundo, sd) if sd > 1 else E; Q[f'mundo {sd}: nenhum feitiço de grau 1 a 4 sem quem o ensine'] = not LM._orfaos(E)
    for q in E['gente'].values(): q['feiticos'] = [f for f in q.get('feiticos') or [] if f != 'bola-de-fogo']
    for k in [k for k, i in E['itens']['itens'].items() if 'bola-de-fogo' in (i.get('feiticos') or [])]: E['itens']['itens'][k]['feiticos'] = ['luz']
    Q['o órfão se vê'] = LM._orfaos(E) == ['bola-de-fogo']; quieto(LM.orfaos, E); Q['e o comando lhe dá quem o ensine, uma vez'] = not LM._orfaos(E) and 'nenhum feitiço está sem' in (recusa(lambda: LM.orfaos(E)) or '')
    E, pid = nascido('druida', 'a'); Q['a mesa diz ao druida que o ermo do laço ensina'] = any('estudar FEITICO ermo' in x for x in MM.voce(E))
    E, pid = nascido('templo', 'a'); p = E['gente'][pid]; antes = any('FEITICO santuario' in x for x in MM.mesa(E)); p.update(tradicao='fé', voto=dict(qual='socorro', santuario=p['lugar'], dia=1)); Q['e a quem fez o voto, que o altar ensina (antes do voto, calada)'] = not antes and any('FEITICO santuario' in x for x in MM.mesa(E))
    import caixa; de = next(k for k, q in sorted(E['gente'].items()) if k != pid and q['estado'] == 'vivo' and q['lugar'] == p['lugar']); q0 = dict(E['mundo'].get('caixa') or {})
    E['mundo']['caixa'] = dict(q0, cxp=dict(de=de, pede='um duelo', prazo=999, opcoes=dict(a='aceito', b='recuso'), padrao='b', efeitos=dict(a=[['pessoa', pid, 'marca.duelo_marcado', 'poe', dict(com=de, de='ele', lugar=p['lugar'], ate=999)]], b=[])))
    dito = caixa.responde(E, 'cxp', 'a'); Q['o duelo aceito na caixa diz a ordem e até quando'] = f'ato.py duelo {de}`' in dito and 'até o Dia 999' in dito
    import caminho                                          # o rival da ESCOLHA fazia a tela dizer cumprido o elo que ele nunca fez (a Firmada veio por outro feito)
    F = copy.deepcopy(E); F['gente'][pid]['classe'] = dict(chave='erveiro', degrau=1); F['gente'][pid].setdefault('marca', {})['caminho'] = dict(chave='erveiro', campo='classe', elo=3, fase='caixa', abre=1, ate=None, quem=de, rival=de, contra=None, falhou={}, c='cura', luta=False)
    try: cam = str(caminho.ver(F, pid))
    except (SystemExit, KeyError) as e: cam = f'ERRO {e!r}'
    Q[f'o elo do rival não se diz cumprido a quem chegou à escolha ({cam[:150]})'] = 'O RIVAL (já passou)' in cam and '(cumprido)' not in cam
    import magia_mundo as MM                                # `laco` sozinho dava de exemplo um ermo que não existe
    F = copy.deepcopy(E); vila, erm = next((l, [k for k in F['lugares'][l].get('vizinhos') or [] if F['lugares'][k].get('tipo') == 'ermo']) for l in sorted(F['lugares']) if F['lugares'][l].get('pop') and any(F['lugares'][k].get('tipo') == 'ermo' for k in F['lugares'][l].get('vizinhos') or []))
    F['gente'][pid]['lugar'] = vila; F['gente'][pid].pop('laco', None); so = MM.diz_laco(F, pid); F['gente'][pid]['laco'] = dict(ermo=erm[0], dia=1); com = MM.diz_laco(F, pid)
    Q['`laco` sozinho lista os ermos daqui, e a quem tem laço diz qual e que outro o larga'] = all(f'laco {k}`' in so for k in erm) and 'larga este' in com and f'laco {erm[0]}`' not in com
    import unica, estado as ES                              # em quem, pelo nome que a tela mostra: antes só servia `alvo=` com o ID, e a tela não dizia nem isso
    viu = []; guarda = (unica.usa, unica.sys.argv, ES.carrega, ES.grava, unica.de); alguem = E['gente'][de]['nome'].lower()
    try:
        unica.usa = lambda E_, p_, k_, **x: viu.append(x.get('alvo')) or ''; ES.carrega = lambda *a, **k: F2; ES.grava = lambda *a, **k: None; F2 = copy.deepcopy(E); F2['gente'][de]['lugar'] = F2['gente'][pid]['lugar']; unica.de = lambda *a, **k: []
        for f in ([alguem], ['em', alguem.title()], [f'alvo={alguem}'], [f'alvo={de}']): unica.sys.argv = ['unica.py', 'usa', 'emplastro_mascado', *f, f'quem={pid}']; quieto(unica.main)
    finally: unica.usa, unica.sys.argv, ES.carrega, ES.grava, unica.de = guarda
    Q[f'a única se usa em alguém pelo nome ({viu})'] = len(viu) == 4 and len(set(viu)) == 1 and E['gente'].get(viu[0], {}).get('nome', '').lower() == alguem
    return _fim('FE11 A LIÇÃO DE MAGIA', Q)


# ---------- FE12: o grau 5, com o preço dito ----------
def _moedas(): return [dict(m='nucleo', item='it_1', nome='de dragão'), dict(m='anos', anos=5), dict(m='mana', dias=28)]
def _g5(k, seed=1, moedas=None, cai=True, **kw):
    """a luta em que o grau 5 tem o que fazer: os lobos do ermo para o Ermo em Armas, o Aldo morto para o Chamado de Volta, a dívida para a Dívida Passada"""
    S, f = cena([k], seed=seed, inim=_tres(), pos={EU: 0, 'o Aldo': 1, 'b1': 4, 'b2': 5, 'b3': 9}, **{**dict(ermo=['lobo'] * 3), **kw}); f['g5_moedas'] = _moedas() if moedas is None else moedas; f['divida'] = 3
    if k == 'chamado-de-volta' and cai: q(S, 'o Aldo').update(estado='morto', pv=0)
    return S, f
def _linha(S, f, k): return next((o for o in agora.opcoes(S, f) if o['k'] == k), None)
def _luta_no_mundo(E, pid, ordem, seed=1, B=None, limite=30):
    """a luta de verdade, pelos comandos do Mestre (`ato.py luta nova` e `luta roda`), por cima de um mundo gravado: a ordem dita e, depois dela, `atacar` até o fim. Devolve (as telas, o mundo no fim)"""
    nm = E['gente'][pid]['nome']; D0 = luta.D; luta.semente(seed); T_ = []
    try:
        with pasta(E) as d:
            c = os.path.join(d, 'cenario.json'); json.dump(dict(inicio='perto', luz=True, A=[dict(id=pid, controla=True)], B=B or [dict(nome='o ladrão', nivel=2, veste=dict(arma=['adaga', 'Comum']))]), open(c, 'w', encoding='utf-8'), ensure_ascii=False)
            r, t, D = comando('ato', 'luta', 'nova', c, 'l.json'); T_.append(t + (f' RECUSA {r}' if r else ''))
            for i in range(limite):
                if not estado.luta_aberta(D): break
                r, t, D = comando('ato', 'luta', 'roda', 'lutas/l.json', *([f'{nm}: {ordem}'] if not i else [f'{nm}: atacar'] if i % 2 else [])); T_.append(t + (f' RECUSA {r}' if r else ''))
            return '\n'.join(T_), D
    finally: luta.D = D0


def fe12(n):
    import itens
    Q = {}; NM = T.nome_feitico
    for k in P.G5_TRAD:
        S, f = _g5(k); m0 = f['mana']; r = manda(S, f'lancar {k}') or ''; Q[f'{NM(k)}: sem o preço, pergunta, e diz as três moedas'] = 'diga qual' in r and all(f'preco={x}' in r for x in ('nucleo', 'anos', 'mana')) and not S['ordens'].get(EU)
        r = manda(S, f'lancar {k} preco=ouro') or ''; Q[f'{NM(k)}: a moeda que ele não tem é recusada, com as que tem'] = 'não pode pagar com "ouro"' in r and 'preco=anos' in r and f['mana'] == m0 and not f.get('g5_pagos')
        o = _linha(S, f, k); Q[f'{NM(k)}: a mesa escreve a ordem inteira, com o preço, e a diz possível'] = bool(o) and o['pode'] and ' preco=nucleo' in o['ordem'] and all(f'preco={x}' in o['preco'] for x in ('nucleo', 'anos', 'mana'))
        r = manda(S, o['ordem']); t = turno(S, f); Q[f'{NM(k)}: a ordem da mesa, copiada, sai, e paga com o que ela diz'] = not r and [x['moeda'] for x in f['g5_pagos']] == ['nucleo'] and 'o núcleo de dragão se desfaz' in t and f['mana'] <= m0 - MG.custo(f, k) + TM.MANA_LUTA
        r = manda(S, o['ordem']) or ''; Q[f'{NM(k)}: o segundo da mesma luta é recusado'] = any(x in r for x in ('um grau 5 por luta', 'em quem?', 'ninguém dos seus caiu')) and len(f['g5_pagos']) == 1      # (o alvo da ordem velha pode já ter caído; e, depois do Chamado, não há quem erguer)
        for pr, moeda in ((' PREÇO=ANOS', 'anos'), (' preço=mana', 'mana')):
            S, f = _g5(k); em = ' em b1' if TM.FEITICOS[k]['tipo'] in ('hora', 'chuva', 'divida') else ''; r = manda(S, f'lancar {NM(k)}{em}{pr}'); t = turno(S, f); Q[f'{NM(k)}: com espaço no nome e acento no preço, paga com {moeda}'] = not r and [x['moeda'] for x in f.get('g5_pagos') or []] == [moeda]
    S, f = _g5('hora-parada', moedas=[]); r = manda(S, 'lancar hora parada em b1 preco=anos') or ''; Q['sem moeda nenhuma: recusa, e diz quais são'] = 'não há com que pagar' in r; o = _linha(S, f, 'hora-parada')
    S, f = _g5('hora-parada', moedas=[dict(m='anos', anos=9, mata=True), dict(m='mana', dias=28)]); o = _linha(S, f, 'hora-parada'); Q['os anos que matam: a mesa avisa, e escreve a ordem com a outra moeda'] = 'morre no fim da luta' in o['preco'] and 'preco=mana' in o['ordem']
    S, f = _g5('chamado-de-volta', cai=False); r = manda(S, 'lancar chamado de volta preco=anos') or ''; Q['chamado de volta: com todos de pé e inteiros, recusa, e nada se gasta'] = 'ninguém dos seus caiu' in r and not f.get('g5_pagos') and not _linha(S, f, 'chamado-de-volta')
    S, f = _g5('chamado-de-volta'); r = manda(S, 'lancar chamado de volta em o Aldo preco=anos'); t = turno(S, f); A = q(S, 'o Aldo'); Q['chamado de volta: o morto volta de pé, inteiro (dito em quem, também)'] = not r and A['estado'] == 'pe' and A['pv'] == A['pvmax']
    A.update(estado='morto', pv=0); Q['chamado de volta: uma vez na vida de cada um'] = MG.voltariam(S, f)[0] == []
    S, f = _g5('ermo-em-armas', ermo=['pantera'] * 3); r = manda(S, 'lancar ermo em armas preco=anos') or ''; Q['ermo em armas: se nenhum bicho daqui atende ao foco, recusa, e nada se gasta'] = 'nada deste ermo atende' in r and not f.get('g5_pagos') and not _linha(S, f, 'ermo-em-armas')
    S, f = _g5('ermo-em-armas'); manda(S, 'lancar ermo em armas preco=anos'); t = turno(S, f); v = [x for x in S['L'] if x['lado'] == f['lado'] and x.get('bicho')]; Q['ermo em armas: até 3 bichos, inteiros'] = len(v) == 3 and all(x['pv'] == x['pvmax'] for x in v)
    S, f = _g5('dívida-passada'); d0 = f['divida'] + (f.get('divida0') or 0); manda(S, 'lancar dívida passada em b1 preco=anos'); turno(S, f); Q['dívida passada: a dívida passa ao alvo, e a de quem lança zera'] = (f.get('divida0') or 0) + f['divida'] == 0 < (q(S, 'b1').get('divida') or 0) >= d0
    S, f = cena(['seta']); Q['preco= no feitiço que não é de grau 5 é recusado'] = 'só do feitiço de grau 5' in (manda(S, 'lancar seta em b1 preco=anos') or '')
    # no mundo de verdade, pelos comandos do Mestre: cada moeda, da ordem ao que fica gravado
    for moeda in ('nucleo', 'anos', 'mana'):
        E, pid = feiticeiro('arcano', 'hora-parada'); p = E['gente'][pid]; p['idade'] = 30; quieto(estado.aplica, E, 'gera', [['item', 'nasce', itens.item('nucleo', 5, 'o núcleo da prova', dono=pid)]], texto='o banco: o núcleo Lendário'); nid = f"i{E['itens']['seq']:04d}"; mm = estado.mana_max(p)
        t, D = _luta_no_mundo(E, pid, f'lancar hora parada preço={moeda}'); x = D['gente'][pid]; vivo = x['estado'] == 'vivo'
        Q[f'no mundo, pelo comando: preço={moeda} sai na luta, e a conta fica no save'] = 'RECUSA' not in t and 'Traceback' not in t and 'paga o preço de hora parada' in t and not estado.luta_aberta(D) and dict(nucleo=nid not in D['itens']['itens'], anos=x['idade'] == 30 + W.anos_grau5((estado._povo_reg(p).get('vida') or (0, 0, 90))[2]), mana=x.get('mana_funda') == D['relogio']['dia'] + W.GRAU5['mana_dias'] and estado.mana_max(x) == int(mm * W.GRAU5['mana']))[moeda] and vivo
        Q[f'no mundo, preço={moeda}: a tela do fim diz a conta'] = 'pagou hora parada com' in t; Q[f'no mundo, preço={moeda}: o estado fica inteiro'] = estado.valida(D) == []
    return _fim('FE12 O GRAU 5, COM O PREÇO DITO', Q)


# ---------- FE13: dois que ferem ----------
def fe13(n):
    import cria
    Q = {}; E0 = mundo(); BS = {b['molde']: b for b in cria.bercos(E0)}
    for molde, i, b in PB.TODAS:
        _, _, pecas, _, _, mg = cria._da_build(molde, b)
        if not mg or not mg.get('tradicao') or molde not in BS: continue
        E, pid = nascido(molde, 'abc'[i]); p = E['gente'][pid]; nm = b['nome']; ferem = [f for f in p['feiticos'] if TM.FEITICOS[f]['tipo'] == 'dano']; aco = [x[1] for x in pecas if x[0] == 'arma' and x[1] != 'adaga']      # (a adaga é a de quem não luta com ela; o arco e a maça são a arma da build: esses dois levam um feitiço que fere, e a arma)
        Q[f"{nm} ({molde}): nasce com {' e '.join(map(T.nome_feitico, ferem)) or 'nenhum'} que ferem" + (f' (e luta com {aco[0]})' if aco else '')] = len(ferem) >= (1 if aco else 2)
        diz = cria._berco_cheio(E0, 0, BS[molde]); muda = cria._muda(E0, BS[molde], b); leva = {f for f in T.FEITICOS if any(re.search(rf'\b{re.escape(w)}\b', diz.split('leva:')[0].split('sabe', 1)[-1]) for w in {T.nome_feitico(f)})}
        leva = (leva | {f for f in T.FEITICOS if f'ganha o feitiço {T.nome_feitico(f)}' in muda}) - {f for f in T.FEITICOS if f'perde o feitiço {T.nome_feitico(f)}' in muda}; Q[f"{nm}: a oferta os diz, e é o que nasce (diz {', '.join(sorted(leva))})"] = leva == {f for f in p['feiticos'] if f not in T.TRUQUES or f in leva}
        d = estado.lutador(E, pid); d['controla'] = True; luta.semente(5); S = luta.nova([d], [gm('b1')], inicio='longe', quieto=False); f = S['L'][0]; os_ = {o['k']: o for o in agora.opcoes(S, f)}
        for k in ferem: Q[f'{nm}: {T.nome_feitico(k)} está nas ordens da luta, com a Mana do nascimento'] = k in os_ and os_[k]['pode'] and recusa(luta.ordem, S, f"{f['nome']}: {os_[k]['ordem']}") is None
    return _fim('FE13 DOIS QUE FEREM (toda build de magia, da oferta à luta)', Q)


# ---------- FE14: o que é do Mestre fica com ele; e nenhuma frase velha ficou ----------
VELHAS = (r'um dado a mais', r'um dado inteiro', r'em volta de uma casa', r'o dobro no', r'dobro d[oa]s? (?:maldit|mort)', r'todos nela morrem', r'até quatro', r'enxerga tudo')      # o que as frases do pacote diziam antes das contas de hoje (o breu dava "um dado a mais" ao fogo; hoje, 30% mais)
def _frases():
    """todo texto da segunda leva que o jogador lê: {de onde: a frase}"""
    out = {}
    for rot, d in (('na luta', TF.FAZ), ('na cena', TF.FAZ_CENA), ('truque', TF.FAZ_TRUQUE), ('rito', TF.FAZ_RITO)): out.update({f'{T.nome_feitico(k)} ({rot})': v for k, v in d.items()})
    out.update({f'{T.nome_feitico(k)} (cheio)': v['diz'] for k, v in TF.CHEIO.items()}); out.update({f'{a} com {b}': v['diz'] for (a, b), v in TF.COMBINA.items()}); out.update({f'{k} (do seu jeito)': v['diz'] for d in (TF.GANHOS, TF.PERDAS) for k, v in d.items()})
    return out


def fe14(n):
    Q = {}; mald = [dict(nome='a marca', tipo='míngua', passo=1, cat=2)]; onde = {EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 9}
    luta_ = lambda **b: cena(['esconjuro', 'juízo', 'castigo'], trad='fé', inim=[dict(gm('b1'), **b), gm('b2')], pos=onde); mesa = lambda S, f: [(o['k'], o['ordem'], o['faz'], o['preco'], o['pode']) for o in agora.opcoes(S, f)]
    limpa, suja = luta_(), luta_(maldicoes=mald); Q['a mesa da luta é a mesma diante de quem esconde uma maldição e de quem não tem nenhuma'] = mesa(*limpa) == mesa(*suja) and not any(o[0] == 'esconjuro' for o in mesa(*suja))
    Q['a ordem escrita vale nos dois (a recusa entregaria o segredo de graça)'] = manda(limpa[0], 'lancar esconjuro casa 5') is None and manda(suja[0], 'lancar esconjuro casa 5') is None
    t0, t1 = ('\n'.join(turno(*x) for _ in range(2)) for x in (limpa, suja)); Q['quem lança descobre, pago com a Mana e o turno: no limpo, ninguém sente nada'] = 'não há maldito nem morto-vivo' in t0 and 'esconjuro:' not in t0 and limpa[1]['mana'] < 40; Q['no maldito, a palavra pega'] = 'em b1:' in t1 and 'ninguém sente nada' not in t1
    mv = cena(['esconjuro', 'juízo'], trad='fé', inim=[criaturas.criatura('esqueleto', nome='o esqueleto', nivel=40, cat=2)], pos={EU: 0, 'o Aldo': 0, 'o esqueleto': 4}); Q['o morto-vivo se vê: aí a mesa mostra o esconjuro'] = any(o[0] == 'esconjuro' for o in mesa(*mv))
    # os escritos do fundo: a entrada os põe, e só o Mestre sabe onde
    E = _antigo()
    with pasta(E):
        r, t, D = comando('leva_magia', 'entrada'); fundo = [(i, it) for i, it in D['itens']['itens'].items() if it.get('tipo') == 'escrito' and it.get('onde') in D['lugares'] and D['lugares'][it['onde']].get('masmorra') and i not in E['itens']['itens']]
        r2, _, D = comando('turno', 'abre'); tela = open(os.path.join(os.environ['MOTOR10_MUNDO'], 'MESA_INTEIRA.md'), encoding='utf-8').read() if os.path.exists(os.path.join(os.environ['MOTOR10_MUNDO'], 'MESA_INTEIRA.md')) else ''      # (o conserto 4) a inteira
        jogador = [x for x in tela.split('\n') if 'só o Mestre' not in x]; ruins = [it['nome'] for _, it in fundo if any(it['nome'] in x and D['lugares'][D['lugares'][it['onde']]['masmorra']]['nome'] in x for x in jogador)]
        Q[f'o escrito que dorme no fundo de uma masmorra ({len(fundo)}) não aparece na mesa'] = not ruins and bool(tela); Q['a lista de quem ensina cada um é do Mestre (e o diz)'] = 'SÓ O MESTRE' in t and '(SÓ O MESTRE)' in (LM.ver.__doc__ or '')
    F_ = _frases(); Q[f'nenhuma frase velha ({len(F_)} frases da leva)'] = not (v := [k for k, x in F_.items() if any(re.search(p, x) for p in VELHAS)]) or print(v)
    Q['nenhum travessão, e nenhuma chave crua (o nome com hífen é da ordem, e não da frase)'] = not (v := [k for k, x in F_.items() if '\u2014' in x or any(f in x for f in T.FEITICOS if '-' in f)]) or print(v)
    Q['toda frase cabe numa linha do celular (até 140 letras)'] = not (v := [(k, len(x)) for k, x in F_.items() if len(x) > 140]) or print(v)
    # o texto da regra (projeto/etapa_310/regra_magia.md), contra as tabelas: o que o livro diz é o que o motor cobra
    arq = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeto', 'etapa_310', 'regra_magia.md')
    if os.path.exists(arq):
        t = open(arq, encoding='utf-8').read(); lin = {c[0]: c[1:] for c in ([y.strip() for y in x.strip('| ').split('|')] for x in t.split('\n') if x.startswith('|')) if len(c) >= 3}; nm = lambda k: MG.nome(k).lower()
        alc = lambda k: 'cena' if TM.FEITICOS[k]['tipo'] == 'rito' else str(TM.FEITICOS[k]['alc'] or '')
        Q['a regra escrita traz cada feitiço novo com o grau, a Mana e o alcance que o motor cobra'] = not (v := [k for k in TF.NOVOS if T.FEITICOS[k]['grau'] and [lin.get(nm(k), [])[i:i + 1] for i in (0, 1, 2)] != [[str(T.FEITICOS[k]['grau'])], [str(T.FEITICOS[k]['mana'])], [alc(k)]]]) or print(v, [lin.get(nm(k)) for k in v])
        Q['a regra escrita traz os três truques, e cada cheio com a Mana dele'] = all(f'**{nm(k)}**' in t for k in TF.TRUQUES_NOVOS) and all(lin.get(f"{nm(k)} {c['pal']}", ['?'])[0] == str(c['mana']) for k, c in TF.CHEIO.items())
        cena_ = sum(TM.FEITICOS[k]['tipo'] == 'rito' for k in TF.NOVOS); Q['as contas da regra escrita são as do motor'] = f'São {len(TF.NOVOS)} feitiços novos ({len(TF.NOVOS) - cena_} de luta e {cena_} de cena' in t
        Q['a cola do GUIA cabe em 450 bytes, e não há travessão'] = len(t.split('## (b)')[1].split('\n\n')[1].strip().encode()) <= 450 and '\u2014' not in t
    Q['todo feitiço e todo truque novo tem a sua frase'] = all(LM.faz(f) for f in LM.novos() if T.FEITICOS[f]['grau'] <= 4)
    return _fim('FE14 O QUE É DO MESTRE FICA COM ELE, E NENHUMA FRASE VELHA', Q)


# ---------- FE15: a faixa ----------
TETO = 15                     # o contrato, 0.10: nada novo passa de +15 sozinho no grau em que chega às mãos de alguém
def _kit(k, base=None): b = list(P.BASE5[T.FEITICOS[k]['de']] if base is None else base); return b + [k], b
def _lanca(k, sabe, nm, **kw): return P.lanc5(T.FEITICOS[k]['de'], sabe, nm, **{**(dict(m=8) if T.FEITICOS[k]['grau'] >= 4 else {}), **kw})      # (o grau 4 só chega à mão do Lendário)
def _guerreiros(q, l='g'): return [gm(f'{l}{i}', amuleto=R) for i in range(q)]
def _um(): return [gm('o guerreiro', amuleto=R)]
def _contra(k, quem=_um, base=None, **kw): c, s_ = _kit(k, base); return lambda n, s: P._delta(lambda: [_lanca(k, c, 'com')], lambda: [_lanca(k, s_, 'sem')], quem, n, s, **kw)
def _duelo(k, **kw): c, s_ = _kit(k); return lambda n, s: P._pontos(lambda: [_lanca(k, c, 'com')], lambda: [_lanca(k, s_, 'sem')], n, s, **kw)
def _grupo(k, q, quem=None, base=None, junto=None, li=None, **kw):
    """o lançador atrás e q − 1 do aço à frente dele, contra q (ou contra `quem`)"""
    c, s_ = _kit(k, base); li = dict(linha='trás') if li is None else li; meus = lambda sabe, nm: [_lanca(k, sabe, nm, **li)] + [gm(f'{nm}{i}', amuleto=R, **(junto or {})) for i in range(q - 1)]
    return lambda n, s: P._delta(lambda: meus(c, 'com'), lambda: meus(s_, 'sem'), quem or (lambda: _guerreiros(q, 'b')), n, s, **kw)
VE = dict(tracos=['vê no escuro'])
_mago_deles = lambda *sabe: (lambda: [P.mago('m', linha='trás', **(dict(sabe=sabe) if sabe else {}))])
REGUA = [                     # a cena de cada feitiço novo de luta: a que ele pede, e outra, comum, para os que rendem em qualquer uma
    ('clarão', 'contra a arqueira', _contra('clarão', lambda: [P.arqueira('a arqueira', am=R)])), ('clarão', '3 contra 3', _grupo('clarão', 3)), ('rajada', 'o guerreiro que vem', _contra('rajada', inicio='longe')),
    ('breu', 'com a lança de fogo', _contra('breu', base=['seta', 'lança-de-fogo'], inicio='longe')), ('faísca', '3 contra 3', _grupo('faísca', 3)), ('faísca', 'o guerreiro que vem', _contra('faísca', inicio='longe')), ('fio-aceso', '5 contra 5', _grupo('fio-aceso', 5)),
    ('estilhaço', 'o guerreiro que vem', _contra('estilhaço', inicio='longe')), ('passo-curto', 'o guerreiro que vem', _contra('passo-curto', inicio='longe')), ('desfazer', 'contra a bruxa', _contra('desfazer', lambda: [P.bruxa('a bruxa')])),
    ('tremor', '5 contra 5', _grupo('tremor', 5)), ('queda-de-estrela', '5 contra 5', _grupo('queda-de-estrela', 5)),
    ('juízo', 'contra o maldito', _contra('juízo', lambda: [dict(P.clerigo('o maldito', sabe=()), maldicoes=[dict(nome='a marca', tipo='míngua', passo=1, cat=2)])])), ('juízo', 'clérigo contra clérigo', _duelo('juízo')),
    ('esconjuro', '4 contra 3 múmias e 3 esqueletos', _grupo('esconjuro', 4, lambda: [criaturas.criatura('múmia', nome=f'mu{i}') for i in range(3)] + [criaturas.criatura('esqueleto', nome=f'e{i}', nivel=40, cat=2) for i in range(3)])),
    ('muralha-de-luz', '3 contra 3', _grupo('muralha-de-luz', 3, li={})), ('cura-em-roda', '5 contra 5', _grupo('cura-em-roda', 5)), ('círculo-santo', '5 contra 5', _grupo('círculo-santo', 5)),
    ('vinha', '3 contra 3, com um mago lá atrás', _grupo('vinha', 3, lambda: _mago_deles('seta', 'lança-de-fogo', 'bola-de-fogo')() + _guerreiros(2, 'b'))), ('casca', '5 contra 5', _grupo('casca', 5)), ('casca', 'o guerreiro que vem', _contra('casca', inicio='longe')),
    ('granizo', '3 contra 3', _grupo('granizo', 3)), ('granizo', '3 contra 3, de noite', _grupo('granizo', 3, tempo=['escuro'])), ('aguaceiro', '3 contra 3, com dois arcos lá', _grupo('aguaceiro', 3, lambda: [P.arqueira('x1', am=R), P.arqueira('x2', am=R), gm('b1', amuleto=R)])),
    ('enxame', '5 contra 5', _grupo('enxame', 5)), ('inverno', '5 contra 5', _grupo('inverno', 5)), ('velho-do-ermo', 'druida contra druida, no ermo', _duelo('velho-do-ermo', ermo=['pantera'] * 6)), ('velho-do-ermo', '3 contra 3, no ermo', _grupo('velho-do-ermo', 3, ermo=['pantera'] * 6)),
    ('sombra', '3 contra 3, os seus veem no escuro', _grupo('sombra', 3, junto=VE, li=VE)), ('sombra', 'bruxa contra bruxa', _duelo('sombra')), ('unha-da-noite', '3 contra 3, de noite', _grupo('unha-da-noite', 3, tempo=['escuro'])), ('unha-da-noite', '3 contra 3', _grupo('unha-da-noite', 3)),
    ('mordaça', 'contra o mago', _contra('mordaça', _mago_deles())), ('sono', '3 contra 3', _grupo('sono', 3)), ('sanguessuga', 'bruxa contra bruxa', _duelo('sanguessuga')), ('cão-de-sombra', 'o guerreiro que vem', _contra('cão-de-sombra', inicio='longe')), ('fome-da-cova', '5 contra 5', _grupo('fome-da-cova', 5))]
# o cheio contra o curto: a mesma maga, o mesmo lado contra, os mesmos dados; uma lança o cheio toda vez que a mesa mostra a linha dele, a outra o curto
CHEIOS = [('seta', 'de noite, um guerreiro', 1, 1, dict(tempo=['escuro'])), ('escudo', '3 contra 3', 3, 3, {}), ('cura', '3 contra 3', 3, 3, {}), ('amparo', '2 contra 2', 2, 2, {}), ('medo', '2 contra 3', 2, 3, {}), ('afugentar', '2 contra 3 lobos', 2, 'lobos', {}), ('espinho', 'um guerreiro', 1, 1, {}),
          ('sangria', 'um guerreiro', 1, 1, {}), ('prender', '3 contra 3', 3, 3, {}), ('raízes', '3 contra 3', 3, 3, {}), ('lança-de-fogo', '3 contra 3', 3, 3, {}), ('bola-de-fogo', '5 contra 5', 5, 5, {})]
@contextlib.contextmanager
def _cheio_da_mesa(k):
    """o robô da maga lança o cheio de k quando a mesa mostraria a linha dele (é o jogador que o manda; aqui, a prova manda por ele)"""
    velho = MG.escolhe
    def escolhe(S, f):
        r = velho(S, f)
        if f['nome'] != 'com' or f.get('_restam', 0) < 2 or f.get('mana', 0) < MG.custo(f, k, True): return r
        meu = bool(r and r[0] == 'lanca' and r[1] == k and not r[4].get('fonte'))
        if not meu and k not in ('cura', 'amparo', 'bola-de-fogo'): return r      # (o robô do curto não as usa nestas cenas)
        al = luta.por_nome(S, r[2]) if meu and r[2] else None; em = agora._cheio(S, f, k, al if al is not None and al['lado'] != f['lado'] else agora._perto(S, f))
        return r if em is None else ('lanca', k, em[4:] if em.startswith(' em ') else r[2] if meu else None, int(em[6:]) if em.startswith(' casa ') else r[3] if meu else None, dict(cheio=True))
    MG.escolhe = escolhe
    try: yield
    finally: MG.escolhe = velho


def _o_cheio(k, meus, deles, n, s, **kw):
    import bichos
    tr = T.FEITICOS[k]['de']; sabe = list(dict.fromkeys(list(P.BASE5[tr]) + [k])); li = dict(linha='trás') if meus > 1 and k not in ('medo', 'afugentar') else {}; lado = lambda: [P.lanc5(tr, sabe, 'com', **li)] + _guerreiros(meus - 1, 'a')
    la = (lambda: [bichos.bicho('lobo', nome=f'l{i}', nivel=40) for i in range(3)]) if deles == 'lobos' else lambda: _guerreiros(deles); c = P._vence(lado, la, n, s, inicio='longe', **kw)
    with _cheio_da_mesa(k): return 100 * (P._vence(lado, la, n, s, inicio='longe', **kw) - c)


# o feitiço do seu jeito na mesma régua: os pares que mais somam, no lugar do de sempre (no "fundo" da casa inteira e da sanguessuga, e no "demorado" de quem cega, davam de +20 a +27: o comando já não os oferece)
PROPRIOS = (('sanguessuga', 'barato', 'curto'), ('estilhaço', 'fundo', 'curto'), ('clarão', 'barato', 'sangrento'), ('queda-de-estrela', 'longe', 'caro'), ('velho-do-ermo', 'ligeiro', 'caro'), ('tremor', 'barato', 'sangrento'))
@contextlib.contextmanager
def _no_lugar(k, g, p):
    """as linhas de k trocadas pelas do feitiço do seu jeito, só durante a medida: o mesmo kit, a mesma cena, os mesmos dados"""
    import tempero
    a, b = T.FEITICOS[k], TM.FEITICOS[k]; a2, b2 = tempero.linhas(k, g, p, 'x'); T.FEITICOS[k], TM.FEITICOS[k] = {x: y for x, y in a2.items() if x not in ('base', 'nome', 'autor')}, b2
    try: yield
    finally: T.FEITICOS[k], TM.FEITICOS[k] = a, b


def fe15(n):
    Q = {}; L = []; C = []; J = []; folga = 100 * 2.6 * (0.5 / max(1, n)) ** 0.5; de_luta = {k for k in TF.FAZ if k in TM.FEITICOS and TM.FEITICOS[k]['tipo'] != 'rito'}
    Q[f'todo feitiço novo de luta está na régua ({len(de_luta)})'] = de_luta == {k for k, _, _ in REGUA} or print('fora da régua:', sorted(de_luta ^ {k for k, _, _ in REGUA}))
    for k, nm, f in REGUA:
        v = f(n, 9100); L.append(f'{T.nome_feitico(k)} {v:+.0f} ({nm})'); Q[f'{T.nome_feitico(k)}, {nm}: {v:+.1f} não passa de +{TETO} (folga de {folga:.0f})'] = v <= TETO + folga
    for k, nm, a, b, kw in CHEIOS:
        v = _o_cheio(k, a, b, n, 5200, **kw); C.append(f'{MG.nome_c(k, True)} {v:+.0f} ({nm})'); Q[f'{MG.nome_c(k, True)}, {nm}: {v:+.1f} sobre o curto, de −10 a +{TETO} (folga de {folga:.0f})'] = -10 - folga <= v <= TETO + folga
    for k, g, p_ in PROPRIOS:
        nm, f = next((nm, f) for q_, nm, f in REGUA if q_ == k)
        with _no_lugar(k, g, p_): v = f(n, 9100)
        J.append(f'{T.nome_feitico(k)} {g}/{p_} {v:+.0f}'); Q[f'{T.nome_feitico(k)} {g}/{p_}, do seu jeito, {nm}: {v:+.1f} não passa de +{TETO} (folga de {folga:.0f})'] = v <= TETO + folga
    nm, d, ok = _fim(f'FE15 A FAIXA ({n} lutas por linha)', Q); return nm, d + ' · ' + ' · '.join(L).replace('-', '−') + ' · O CHEIO: ' + ' · '.join(C).replace('-', '−') + ' · DO SEU JEITO: ' + ' · '.join(J).replace('-', '−'), ok


# ---------- FE16: a mesa só oferece o que faria ----------
EM_VAO = ('nada a fazer', 'ninguém sente nada', 'não havia o que curar', 'só o maldito', 'só o bicho', 'não dorme', 'nada atende', 'já atendeu', 'não há o que')
def _cenas16():
    """as cenas da luta em que a mesa pode errar: (o nome, o que se põe na luta)"""
    def fere(S, f): q(S, 'o Aldo').update(pv=30, sangra=[5, 3], x=f['x'])
    def teto(S, f): fere(S, f); q(S, 'o Aldo')['curado'] = 99999; f.update(pv=f['pvmax'] // 2, curado=99999)
    def cai(S, f): q(S, 'o Aldo').update(estado='caido', pv=0, morte=[0, 1], x=f['x'])
    def posto(S, f):
        for x in S['L']: x.setdefault('est', {}).update(dict(benzido=99, acesa=99, casca=99, guarda=[3, 99]) if x['lado'] == 'A' else dict(olhado=99))
    def molha(S, f): S['tempo'] += ['escuro', 'chuva', 'neblina']
    def cola(S, f): q(S, 'b1')['x'] = f['x'] + 1
    return [('todos inteiros', lambda S, f: None), ('o Aldo ferido', fere), ('a cura do dia no teto', teto), ('o Aldo no chão', cai), ('tudo já posto', posto), ('noite, chuva e neblina', molha), ('o inimigo colado', cola), ('de longe', lambda S, f: q(S, 'b1').update(x=11))]


def fe16(n):
    Q = {}; ruins, feitas = [], 0; da_luta = [k for k in TM.FEITICOS if k in T.FEITICOS and TM.FEITICOS[k]['tipo'] != 'rito' and T.FEITICOS[k]['grau'] < MG.GRAU5]
    mortos = lambda: [criaturas.criatura('esqueleto', nome='b1', nivel=40, cat=2), gm('b2')]; magos = lambda: [gm('b1'), P.mago('b2')]
    for t in P.BASE5:
        sabe = [k for k in da_luta if T.FEITICOS[k]['de'] in (t, 'todas')]
        for quem, inim in (('guerreiros', None), ('morto-vivo', mortos), ('com um mago', magos)):
            for nm, poe_ in _cenas16():
                def arma(sd=3): S, f = cena(sabe, trad=t, inim=inim and inim(), pos={EU: 0, 'o Aldo': 1, 'b1': 4, 'b2': 7}, seed=sd); poe_(S, f); return S, f
                S, f = arma()
                for ordem in [o['ordem'] for o in agora.opcoes(S, f) if o.get('magia') and o['pode'] and o['ordem'].startswith('lancar')]:
                    S2, f2 = arma(); r = manda(S2, ordem); i = len(S2['log']); feitas += 1
                    if r is None: L_ = [turno(S2, f2) for _ in range(2)]; r = next((x.strip() for y in L_ for x in y.split('\n') if any(v in x for v in EM_VAO)), None)
                    if r: ruins.append(f'{t}, {quem}, {nm}: {ordem} -> {r[:110]}')
    Q[f'as {feitas} ordens que a mesa escreveu foram aceitas e fizeram alguma coisa'] = not ruins or print('\n'.join(ruins[:12]))
    tem_ = lambda S, f, k: any(o['k'] == k for o in agora.opcoes(S, f)); onde = {EU: 0, 'o Aldo': 0, 'b1': 4, 'b2': 7}
    def some(k, sabe, antes, ordem, diz, trad=None, inim=None, dep=None):
        """a linha está na mesa antes de `antes`, some depois, e a ordem escrita à mão é recusada com `diz`, sem gastar a Mana nem o turno"""
        S, f = cena([k] + list(sabe), trad=trad, inim=inim and inim(), pos=onde); (dep or (lambda *a: None))(S, f); ha = tem_(S, f, k); antes(S, f); m = f['mana']; r = manda(S, ordem); Q[f'{MG.nome(k)}: {diz}'] = ha and not tem_(S, f, k) and diz in (r or '') and 'Nada se gasta' in (r or '') and f['mana'] == m and not (S.get('ordens') or {}).get(EU) or print(k, ha, tem_(S, f, k), r)
    sangra = lambda S, f: q(S, 'o Aldo').update(sangra=[5, 3], pv=40)
    some('amparo', [], lambda S, f: q(S, 'o Aldo').update(sangra=None), 'lancar amparo em o Aldo', 'não sangra', dep=sangra)
    some('cura', [], lambda S, f: q(S, 'o Aldo').update(curado=99999), 'lancar cura em o Aldo', 'não tem o que curar', dep=sangra)
    some('cura-em-roda', [], lambda S, f: q(S, 'o Aldo').update(curado=99999), 'lancar cura em roda', 'nenhum dos seus por perto tem o que curar', dep=sangra)
    some('bênção', [], lambda S, f: [poe(x, 'benzido', 99) for x in S['L'] if x['lado'] == 'A'], 'lancar bênção', 'já estão benzidos')
    some('guarda', [], lambda S, f: [poe(x, 'guarda', [3, 99]) for x in S['L'] if x['lado'] == 'A'], 'lancar guarda', 'já estão guardados')
    some('mau-olhado', [], lambda S, f: [poe(q(S, b), 'olhado', 99) for b in ('b1', 'b2')], 'lancar mau olhado em b1', 'já está com mau-olhado')
    some('fio-aceso', [], lambda S, f: [poe(x, 'acesa', 99) for x in S['L'] if x['lado'] == 'A'], 'lancar fio aceso em o Aldo', 'já está com a arma acesa')
    some('casca', [], lambda S, f: [poe(x, 'casca', 99) for x in S['L'] if x['lado'] == 'A'], 'lancar casca em o Aldo', 'já está com a pele de casca')
    some('sombra', [], lambda S, f: S['tempo'].append('escuro'), 'lancar sombra', 'já está no escuro')
    some('aguaceiro', [], lambda S, f: S['tempo'].append('chuva'), 'lancar aguaceiro', 'já chove na luta')
    some('vinha', [], lambda S, f: [q(S, b).update(x=f['x'] + 1) for b in ('b1', 'b2')], 'lancar vinha em b1', 'já está colado')
    for k in ('sono', 'medo'): S, f = cena([k], trad='pacto', inim=[criaturas.criatura('esqueleto', nome='b1', nivel=40, cat=2)], pos={EU: 0, 'o Aldo': 0, 'b1': 4}); Q[f'{MG.nome(k)}: diante só de um morto-vivo a linha não aparece, e a ordem diz por quê'] = not tem_(S, f, k) and 'não tem vida' in (manda(S, f'lancar {k} em b1') or '')
    # a magia de quem não a mostrou é segredo: a mesa não oferece calar nem atar, a ordem à mão vale; à vista (o foco, o que lançou, o que prepara), a linha aparece, e aponta o mago
    for k in ('nó', 'mordaça'):
        S, f = cena([k], trad='pacto', pos=onde); S2, f2 = cena([k], trad='pacto', inim=[gm('b1'), P.mago('b2')], pos=onde); o2 = [o['ordem'] for o in agora.opcoes(S2, f2) if o['k'] == k]
        Q[f'{MG.nome(k)}: a mesa só o oferece em quem mostra que lança, e aponta para ele; à mão, vale em qualquer um'] = not tem_(S, f, k) and manda(S, f'lancar {MG.nome(k)} em b1') is None and o2 == [f'lancar {MG.nome(k)} em b2'] or print(k, tem_(S, f, k), o2)
        S, f = cena([k], trad='pacto', inim=[gm('b1'), dict(P.mago('b2'), foco=None)], pos=onde); a = tem_(S, f, k); q(S, 'b2')['foco'] = None; q(S, 'b2')['lancou'] = True; Q[f'{MG.nome(k)}: quem já lançou nesta luta fica à vista, mesmo sem foco'] = tem_(S, f, k)
    S, f = cena(['luz'], trad='arcano'); a = tem_(S, f, 'luz'); q(S, 'b1')['de_sombra'] = 'b2'; o = [x for x in agora.opcoes(S, f) if x['k'] == 'luz']; Q['luz: some onde não há escuro, e aparece (e diz por quê) diante de um cão de sombra'] = not a and len(o) == 1 and 'cão de sombra se desfaz' in o[0]['faz']
    # a cena mudou entre a ordem e a vez de quem lança: o feitiço que não faria mais nada não sai, a Mana fica, e a luta pergunta
    def mudou(k, sabe, ordem, muda, diz, dep=None, pos=None):
        S, f = cena([k] + list(sabe), pos=pos or onde); (dep or (lambda *a: None))(S, f); r = manda(S, ordem); muda(S, f); m = f['mana']; tx = turno(S, f); o = (S.get('ordens') or {}).get(EU) or {}
        Q[f'{MG.nome(k)}: {diz}, na vez dele: a Mana fica, e a luta para e diz por quê'] = r is None and f['mana'] == m and f'lança {MG.nome(k)}' not in tx and diz in str(S['paradas']) and 'guarda a Mana' in str(S['paradas']) and o.get('acao') == 'segurar' or print(k, r, f['mana'], m, o, S['paradas'], tx)
    mudou('vinha', [], 'lancar vinha em b1', lambda S, f: q(S, 'b1').update(x=f['x'] + 1), 'já está colado')
    mudou('amparo', [], 'lancar amparo em o Aldo', lambda S, f: q(S, 'o Aldo').update(sangra=None), 'não sangra', dep=sangra)
    mudou('casca', [], 'lancar casca em o Aldo', lambda S, f: poe(q(S, 'o Aldo'), 'casca', 99), 'já está com a pele de casca')
    mudou('aguaceiro', [], 'lancar aguaceiro', lambda S, f: S['tempo'].append('chuva'), 'já chove na luta')
    # a recusa diz em quem faria, com a ordem que a luta aceita
    S, f = cena(['cura'], pos=onde); sangra(S, f); r = manda(S, 'lancar cura') or ''; o = re.search(r'Em o Aldo, sim: `([^`]+)`', r); Q['cura sem dizer em quem, com quem lança inteiro: a recusa diz em quem faria, e essa ordem passa'] = bool(o) and manda(S, o.group(1)) is None or print(r)
    S, f = cena(['vinha'], pos={**onde, 'b1': 1}); r = manda(S, 'lancar vinha em b1') or ''; o = re.search(r'Em b2, sim: `([^`]+)`', r); Q['vinha em quem já está colado: a recusa aponta o de longe, e essa ordem passa'] = bool(o) and manda(S, o.group(1)) is None or print(r)
    # o medo que pega diz sempre o que fez: tremeu, fugiu, ou aguentou
    vistos = {'cede': 0, 'aguenta': 0, 'calado': 0}
    for sd in range(1, 41):
        S, f = cena(['medo'], pos=onde, seed=sd); manda(S, 'lancar medo em b1'); L_ = turno(S, f).split('\n')
        for i, x in enumerate(L_):
            if 'PEGA' in x: y = L_[i + 1] if i + 1 < len(L_) else ''; vistos['aguenta' if 'aguenta o medo' in y else 'cede' if re.search('FRAQUEJA|FOGE|ACUADO|RENDE|não arreda', y) else 'calado'] += 1
    Q[f'medo: todo lance que pega diz o que fez ({vistos["cede"]} cederam, {vistos["aguenta"]} aguentaram)'] = vistos['calado'] == 0 and vistos['cede'] > 0 and vistos['aguenta'] > 0 or print(vistos)
    return _fim('FE16 A MESA SÓ OFERECE O QUE FARIA', Q)


# ---------- FE17: a conferência (o que um segundo par de olhos achou, uma linha por defeito) ----------
def fe17(n):
    import encanto, tempero
    Q = {}; onde = {EU: 0, 'o Aldo': 0, 'b1': 5, 'b2': 9}
    with do_seu_jeito(('sombra', 'ligeiro', 'sangrento'), ('aguaceiro', 'ligeiro', 'sangrento'), ('seta', 'longe', 'sangrento'), ('seta', 'longe', 'caro')) as (sb, ag, sg, cr):
        def no_escuro(k): S, f = cena([k, 'unha-da-noite'], pos=onde); turno(S, f) if manda(S, f'lancar {k}') is None else None; return S, f
        (S, f), (S2, f2) = no_escuro(sb), no_escuro('sombra'); Q['a sombra do seu jeito não cega quem a chamou, como a de sempre'] = 'escuro' in S['tempo'] and MG.mira(S, f, q(S, 'b1'), False) == MG.mira(S2, f2, q(S2, 'b1'), False) == 0 and MG.mira(S, q(S, 'b1'), f, False) < 0
        S, f = cena([ag], pos=onde); q(S, 'o Aldo')['filetes'] = [[5, 3, 'fogo', True]]; r = manda(S, f'lancar {ag}'); turno(S, f); i = len(S['log']); luta._fecha_rodada(S); Q['a chuva do seu jeito apaga o fogo, como a de sempre'] = r is None and any('a água apaga o fogo em o Aldo' in x for x in S['log'][i:])
        MG.poe_campo(S, f, 'sombra'); MG.poe_campo(S, q(S, 'b1'), sb); MG.acaba_campo(S, 'sombra'); a = 'escuro' in S['tempo']; MG.acaba_campo(S, sb); Q['duas sombras: some uma, e a outra ainda escurece; some a outra, e volta a luz'] = a and 'escuro' not in S['tempo']
        S, f = cena([sg], pos=onde); f['encantos'] = [dict(item=f['arma']['item'], idx=0, feitico=sg, grau=2, cat=2, carregado=True, dorme=False, nome='a peça')]; pv = f['pv']; MG.lanca(S, f, sg, 'b1', fonte=0); Q['o preço em sangue sai também quando o feitiço vem gravado na peça'] = pv - f['pv'] == int(f['pvmax'] * 0.04)
        try: encanto.gravar({}, 'x', 'y', cr); r = ''
        except (SystemExit, KeyError) as e: r = str(e)      # (sem a recusa, passa daqui e cai no mundo vazio)
        Q['o que tem o preço na Mana não se grava em peça (ela não gasta Mana)'] = 'não se grava' in r and 'Mana' in r
    S, f = cena(['névoa'], pos=onde); MG.poe_campo(S, f, 'névoa', 'neblina'); MG.poe_campo(S, f, 'névoa', 'lama'); a = list(S['tempo']); MG.acaba_campo(S, 'névoa'); Q['a neblina que vira lama sai do tempo, e no fim não fica nenhuma'] = a == ['lama'] and not S['tempo'] or print(a, S['tempo'])
    S, f = cena(['aguaceiro'], pos=onde); MG.poe_campo(S, f, 'aguaceiro'); MG.poe_campo(S, q(S, 'b1'), 'aguaceiro'); MG.acaba_campo(S, 'aguaceiro'); Q['a chuva que outro chama por cima acaba com ele, e não fica até o fim da luta'] = 'chuva' not in S['tempo']
    E, pid = nascido('torre', 'a'); p = E['gente'][pid]; p['maestria']['arcano'] = 4; p['mana'] = estado.mana_max(p); p['feiticos'] = ['seta', 'faísca', 'prender', 'escudo']
    E['mundo'].setdefault('oculto', {})['feitiço/olho-dágua'] = dict(base='seta', ganho='longe', perda='caro', nome='Olho dÁgua', autor=pid)
    with pasta(E):
        for nm in ('Seta Cheia', 'Prender em Casa', 'Escudo Sempre'): Q[f'"{nm}" é como se manda o feitiço na luta: o nome é recusado'] = 'palavra da ordem' in (comando('tempero', 'faz', 'seta', 'longe', 'caro', nm)[0] or '')
        Q['o nome que cairia na mesma chave de outro é recusado (escrevia por cima dele)'] = 'se confunde com' in (comando('tempero', 'faz', 'seta', 'longe', 'caro', "Olho d'Água")[0] or '')
        Q['o nome comum que começa como outro feitiço segue valendo'] = not comando('tempero', 'faz', 'seta', 'longe', 'caro', 'Seta de Vidro', 'blocos=1')[0]
    tempero.registra(dict(mundo=dict(oculto={})))
    E, pid = nascido('druida', 'a')
    with pasta(E): k = _abertas(E)['feitico']['n']; r, t, D = comando('turno', 'livre', str(k), 'quero a queda de estrela'); Q['a última lição, por escrito, com um feitiço que ele não pode ter: diz que nada se aplicou, e a lista'] = not r and 'Nada se aplicou' in t and 'magia_mundo.py licao' in t and 'granizo' not in t.split('Nada se aplicou')[1] or print(r, t)
    E, pid = feiticeiro('fé', 'palavra-verdadeira'); a, b = daqui(E, pid)[:2]; E['gente'][pid]['mana'] = estado.mana_max(E['gente'][pid]); c0 = lambda q_: __import__('magia_mundo').praga_contra(E, q_)
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'palavra-verdadeira', f'alvo={a}', 'pergunta=foi você?', face=ALTO); D['gente'][pid]['mana'] = 12; quieto(estado.grava, D); r2, t2, D2 = comando('magia_mundo', 'lancar', 'palavra-verdadeira', f'alvo={b}', 'pergunta=foi você?', face=ALTO)
        Q['a palavra verdadeira de porta em porta: a segunda pessoa da semana resiste mais, e a tela diz por quê'] = not r and not r2 and 'a notícia correu' not in t and f"+{TF.CENA['palavra-verdadeira'].get('corre', 4)} porque a notícia correu: 1 pessoa" in t2 and f"({c0(b) + TF.CENA['palavra-verdadeira'].get('corre', 4)}:" in t2 or print(r, r2, t2)
    E, pid = feiticeiro('fé', 'palavra-verdadeira'); a, b = daqui(E, pid)[:2]; x = E['gente'][a]; x.update({k: copy.deepcopy(E['gente'][pid][k]) for k in ('feiticos', 'maestria', 'tradicao', 'atributos', 'voto') if k in E['gente'][pid]}); x['mana'] = 8
    with pasta(E):
        r, t, D = comando('magia_mundo', 'lancar', 'palavra-verdadeira', f'alvo={b}', 'pergunta=foi você?', f'quem={a}', face=ALTO); r2 = comando('magia_mundo', 'lancar', 'palavra-verdadeira', f'alvo={b}', 'pergunta=foi você?', f'quem={a}', face=ALTO)[0]
        Q['o "uma vez por semana" vale também para o companheiro que lança (a marca dele se perdia no mesmo evento)'] = not r and 'uma vez por semana' in (r2 or '') or print(r, r2)
    quatro = [b for b, d in T.FEITICOS.items() if d['grau'] == 4 and not d.get('base') and TM.FEITICOS[b]['tipo'] != 'rito']; Q[f'o grau 4 não se faz barato: a 7 de Mana cabem dois na luta, e a queda de estrela passava do teto ({len(quatro)} feitiços)'] = len(quatro) >= 4 and not any(TF.GANHOS['barato']['cabe'](TM.FEITICOS[b], T.FEITICOS[b]['mana']) for b in quatro)
    # (a terceira volta) o nome dito num feitiço que não se mira: quem lançava andava até ele, e nada saía
    torto = []
    for k in [k for k, x in TM.FEITICOS.items() if x['tipo'] in ('campo', 'chamar', 'ermo') and k in T.FEITICOS]:
        S, f = cena([k], trad=None if T.FEITICOS[k]['de'] != 'todas' else 'arcano', pos=onde, tempo=['escuro'] if k == 'luz' else []); S['ermo'] = ['lobo', 'javali']; m = f['mana']; r = manda(S, f"lancar {k} em b1{' preco=mana' if T.FEITICOS[k]['grau'] == 5 else ''}"); turno(S, f)
        if r or f['x'] or f['mana'] >= m: torto.append(k)
    Q['a névoa, a luz, a chuva, a sombra e o bicho chamado, com `em NOME`, saem dali mesmo' + (f' (não: {torto})' if torto else '')] = not torto
    S, f = cena(['guarda', 'passo-curto'], trad='fé', pos={EU: 0, 'o Aldo': 1, 'b1': 4}); r = [manda(S, f'lancar {x}') or '' for x in ('guarda em o Aldo', 'guarda em b1', 'passo curto em b1')]; Q['a guarda em quem está noutra casa, ou no inimigo, e o passo curto em alguém: a recusa diz por quê'] = 'só pega quem está na sua casa' in r[0] and 'do seu lado' in r[1] and 'casa N' in r[2]
    r = {x: (lambda S, f: (manda(S, f'lancar {x}'), (S['ordens'].get(EU) or {}).get('feitico')))(*cena(['nó'], pos={EU: 0, 'b1': 3})) for x in ('nó em b1', 'nó no b1', 'no em b1', 'nó casa 3', 'nó')}; Q['o nó se escreve sozinho, e com o alvo de qualquer jeito'] = all(r[x] == (None, 'nó') for x in r if 'casa' not in x) and 'não vai numa casa' in (r['nó casa 3'][0] or '') or print(r)
    S, f = cena(['bola-de-fogo'], pos=onde); r = manda(S, 'lancar bola de fogo casa 99') or ''; Q['a casa 99, longe de todos, é recusada; a do inimigo fora do alcance, não'] = 'não há inimigo perto da casa 99' in r and manda(S, 'lancar bola de fogo casa 9') is None
    S, f = cena(['chamado-de-volta'], trad='fé', pos=onde); q(S, 'o Aldo').update(pv=0, estado='caido'); manda(S, 'lancar chamado de volta casa 5 preco=mana'); turno(S, f); Q['o Chamado de Volta com uma casa dita chama, e não anda'] = f['x'] == 0 and q(S, 'o Aldo')['estado'] == 'pe'
    S, f = cena(['afugentar'], pos=onde); Q['o afugentar em gente é recusado antes da Mana'] = 'não é bicho' in (manda(S, 'lancar afugentar em b1') or '')
    S = sai('estilhaço', 'lancar estilhaço em b1', lambda S, f, t: 'quase sem andar (3' in t and 'preso (1' in t, antes=ARMA['molhado'], pos=onde); Q['o gelo no molhado prende E deixa quase sem andar (tirava os 3 turnos do estilhaço e dava 1)'] = bool(S) and 'RECUSA' not in S[2]
    S = sai('nó', 'lancar nó em b1', lambda S, f, t: 'PEGA' in t, pos=onde); Q['o nó em quem não lança diz que não mudou nada'] = bool(S) and 'não sabe feitiço nenhum' in '\n'.join(S[0]['log'])
    S, f = cena(['chamar'], trad='verde', pos=onde); S['ermo'] = ['corça']; f['m_trad']['verde'] = 8; r = manda(S, 'lancar chamar'); t = turno(S, f) + turno(S, f); Q['o bicho fêmea que atende é "chamada"'] = r is None and 'a corça chamada vem' in t or print(r, t)
    S, f = cena(['amparo', 'cura-em-roda'], trad='fé', pos={EU: 0, 'o Aldo': 3, 'b1': 9, 'b2': 9}); q(S, 'o Aldo').update(sangra=[5, 3], pv=50); r = manda(S, 'lancar amparo em o Aldo'); t = turno(S, f); r2 = manda(S, 'lancar cura em roda em o Aldo'); Q['o amparo (e a cura em roda) em quem está longe: anda até ele (dizia que quem sangrava a 3 casas não sangrava)'] = r is None and 'ampara o Aldo: estanca o sangue' in t and r2 is None or print(r, t, r2)
    # a chance vai à mesa antes do dado: `conta` no fim do comando diz a conta do dado, e nada rola, nada se gasta
    import magia_cena
    for tr, f_, a_ in (('pacto', 'sonho-emprestado', ()), ('fé', 'palavra-verdadeira', ('pergunta=foi você?',)), ('pacto', 'praga', None)):
        E, pid = feiticeiro(tr, f_); a = daqui(E, pid)[0]; cmd = ('praga', a) if a_ is None else ('lancar', f_, f'alvo={a}', *a_)
        with pasta(E), sem_dado(): r, t, D = comando('magia_mundo', *cmd, 'conta')
        diz = int((re.search(r': (\d+)% de dar certo', t) or [0, -99])[1]); contra = float((re.search(r'contra (\d+)', t) or [0, 0])[1]); n_ = 3000
        def rola_(X=copy.deepcopy(E)): r = magia_cena._rola(X, pid, f_, 'x', contra); X['turno']['dados'].clear(); return r['total'] - r.get('dom', 0) >= contra
        sai_ = 100 * sum(rola_() for _ in range(n_)) / n_; Q[f'{T.nome_feitico(f_)} conta: {diz}% dito, {sai_:.0f}% no dado; nada rola, nada se gasta'] = r is None and abs(diz - sai_) <= 4 and 'Nada rolou' in t and D['gente'] == E['gente'] and D['relogio'] == E['relogio'] or print(r, t)
    E, pid = feiticeiro('fé', 'cura', 'bênção'); a = daqui(E, pid)[0]; E['gente'][a]['pv'] = 5; E['gente'][a].setdefault('marca', {})['curado'] = dict(dia=E['relogio']['dia'], n=estado.pv_max(E['gente'][a]))
    with pasta(E): r = comando('magia_mundo', 'lancar', 'cura', f'alvo={a}')[0]; r1, _, _ = comando('magia_mundo', 'lancar', 'bênção', f'alvo={a}'); r2, _, D = comando('magia_mundo', 'lancar', 'bênção', f'alvo={a}'); Q['a cura além do teto do dia e a segunda bênção no mesmo bloco se recusam antes da Mana'] = 'já chegou ao teto' in (r or '') and r1 is None and 'já está com a bênção' in (r2 or '') or print(r, r1, r2)
    E, pid = feiticeiro('pacto', 'fio-de-cabelo')
    with pasta(E): Q['o fio de cabelo sem dizer quem: a recusa ensina o comando'] = 'alvo=QUEM' in (comando('magia_mundo', 'lancar', 'fio-de-cabelo')[0] or '')
    Q['a pedra de feitiço tem o nome do feitiço, e não a chave; e a loja a entende assim'] = estado.nome_bem('pedra de bola-de-fogo:1') == 'pedra de bola de fogo Incomum' and __import__('porta').bem_de('pedra de bola de fogo Incomum'.split()) == 'pedra de bola-de-fogo:1'
    return _fim('FE17 A CONFERÊNCIA', Q)


# ---------- FE18: o que o jogador de magia achou ----------
def fe18(n):
    import bichos, caca, fio, magia_mundo as MM, masmorra, missoes, unica, unica_luta, provas_veio as PVe
    Q = {}; E, pid = nascido('torre', 'a'); cl = E['gente'][pid]['classe']; nome = cl['nome']
    # `unica.py ver` pelo nome que a mesa mostra (o guia manda `unica.py ver CLASSE`, e só a chave de dentro servia)
    with pasta(E):
        vs = [comando('unica', 'ver', *x) for x in (nome.split(), [nome.split()[-1].lower()], ['Palavra', 'na', 'Boca'], [cl['chave']])]; r, t, D = comando('unica', 'ver', 'Conjurado')
        Q[f'unica.py ver: a classe pelo nome da mesa ({nome}), com e sem artigo, a habilidade pelo nome, e a chave'] = all(not r_ and 'PALAVRA NA BOCA' in t_ for r_, t_, _ in vs); Q['e o que não existe diz o parecido'] = 'quis dizer' in (r or '')
    Q['as passivas numa linha só, sem ponto e ponto e vírgula juntos'] = not any('.;' in l or '..' in l for l in unica.linhas_classe(unica.da_classe(cl['chave'])))
    S, f = PVe._com_ela('palavra_na_boca', 0, 'fundo'); f['controla'] = True; f['uni_guardada'] = ['faísca', 1]; a = next(x for x in unica_luta.agora(S, f) if x['k'] == 'palavra_na_boca'); Q['a Palavra na Boca: a linha da luta diz o feitiço que está na boca'] = 'solta faísca' in a['faz'] and 'guarda' not in a['faz']
    # o feitiço de campo custa Mana todo turno, e a linha dele o diz
    for k, tr in (('aguaceiro', 'verde'), ('névoa', 'arcano'), ('sombra', 'pacto'), ('luz', 'fé')):
        S, f = cena([k], trad=tr); S['tempo'] = ['escuro'] if k == 'luz' else []; o = _linha(S, f, k); Q[f'{k}: a linha diz que segue custando por rodada, e não quantas vezes dá'] = bool(o) and f'{TM.SUSTENTA} por rodada' in o['preco'] and 'dá para' not in o['preco']
    # o bicho fêmea na frase dos estados
    for esp, nm, ha, nao in (('corça', 'a corça', ('está molhada: o gelo a prende', 'fica presa'), 'molhado'), ('javali', 'o javali', ('está molhado: o gelo o prende', 'fica preso'), 'molhada')):
        t = ''
        for sd in range(1, 60):
            S, f = cena(['granizo'], inim=[bichos.bicho(esp, nome=nm)], seed=sd, pos={EU: 0, nm: 4}); q(S, nm).update(pv=5000, pvmax=5000); ARMA['molhado'](S, f); l = (_linha(S, f, 'granizo') or {}).get('faz', ''); manda(S, f'lancar granizo em {nm}'); t = turno(S, f)
            if 'fica pres' in t: break
        Q[f'{nm} {ha[0]}, e {ha[1]}'] = all(x in t for x in ha) and nao not in t + l and ha[0][5:] in l
    for nm, quer in (('Aurora', 'coberta de'), ('Bento', 'coberto de')):      # (e a gente de nome de mulher, no registro e no quadro)
        for sd in range(1, 60):
            S, f = cena(['breu'], inim=[gm(nm)], seed=sd, pos={EU: 0, nm: 4}); manda(S, f'lancar breu em {nm}'); t = turno(S, f)
            if 'de BREU' in t: break
        Q[f'{nm} está {quer} breu, no registro e no quadro'] = f'{nm} está {quer} BREU' in t and f'{quer} breu' in MG.linha(S, q(S, nm))
    import leitura
    for nm, quer in (('Aurora', 'a guarda está ABERTA'), ('Bento', 'a guarda está ABERTA')):      # a parada de quem ficou sem fôlego; e o golpe livre em quem lança colado (saía "(lança com o inimigo colado)", como se fosse a arma)
        S, f = cena(['seta'], inim=[gm(nm)], pos={EU: 0, nm: 1}); S.update(paradas=[], houve_parada=False); q(S, nm)['chao'] = True; leitura.abriu(S); Q[f'{nm} no chão: {quer}'] = any(quer + ' até se levantar' in x for x in S['paradas'])
    S, f = cena(['seta'], inim=[gm('Aurora')], pos={EU: 0, 'Aurora': 1}); manda(S, 'lancar seta em Aurora'); t = turno(S, f); Q['o golpe livre em quem lança colado diz o que é'] = '(golpe livre: feitiço com o inimigo colado)' in t and '(lança com' not in t
    S, f = cena(['seta'], inim=[gm('Aurora')], pos={EU: 0, 'Aurora': 3}); a1 = manda(S, 'atacar Aurora agressiva'); o1 = copy.deepcopy(S['ordens']); S, f = cena(['seta'], inim=[gm('Aurora')], pos={EU: 0, 'Aurora': 3}); a2 = manda(S, 'atacar Aurora agressiva sempre'); Q['`atacar NOME sempre` é `atacar NOME`'] = not a1 and not a2 and S['ordens'] == o1
    S, f = cena(['seta'], inim=[gm('o comparsa')], pos={EU: 0, 'o comparsa': 3}); manda(S, 'lancar seta no comparsa sempre'); Q['a ordem que segue se escreve como a da lista (no comparsa)'] = luta._escrita(S['ordens'][f['nome']]) == 'lancar seta no comparsa sempre'
    # as frases tortas da mesa, e a conta que a tela não fazia
    F, _ = fio.tira(E, pid); F = dict(copy.deepcopy(F), abertas=0); F['antepassado']['feito'] = 'fechou a fenda.'; Q['o fio: o feito do antepassado não deixa um ponto dentro da frase'] = '(fechou a fenda). O erro' in ' '.join(fio.abre_ef(E, F)[1])
    E2, p2 = nascido('druida', 'a'); t = ' '.join(MM.compromisso_diz(E2, p2)); Q['o laço do druida: a tabela do ermo vem depois de dois pontos'] = 'a fartura desse ermo: abaixo de' in t
    quem = W.MESA_MAGIA['quem']; tem = [k for k in daqui(E, pid) if any(T.FEITICOS[x]['grau'] for x in E['gente'][k].get('feiticos') or [])]
    try: W.MESA_MAGIA['quem'] = len(tem) - 1; t = '\n'.join(MM.mesa(E)); W.MESA_MAGIA['quem'] = len(tem) - 2; t2 = '\n'.join(MM.mesa(E))
    finally: W.MESA_MAGIA['quem'] = quem
    Q['quem mais sabe magia aqui: um sabe, dois sabem'] = 'e mais 1 que sabe magia' in t and 'e mais 2 que sabem magia' in t2; Q['a missão de caça diz o plural do nome composto'] = missoes.texto_curto(E, dict(tipo='caça', n=3, alvo='aranha')) == 'matar 3 aranhas-de-toca'
    enc = dict(especie='corça', n=1, viu='caçador', margem=5, escuro=True, feridos=None); ermo = next(k for k, l_ in E['lugares'].items() if l_.get('tipo') == 'ermo')
    t = ' '.join(caca._le_encontro(E, pid, enc, 1)); Q['a caça no escuro diz a conta de quem vê no escuro, como a masmorra'] = f'a luta terá {masmorra._escuro_diz()}' in t and 'vê no escuro' in t
    # o pedido de lição sem a conta mostrada: a recusa manda mostrar a conta DESSE pedido
    E, pid, m, o, f_ = _aluno()
    with pasta(E): r, t, D = comando('fala', 'pede', o, f'ensina={f_}'); Q['o `pede` de lição sem a conta à vista manda o `conta` com o feitiço'] = f'conta {o} ensina={f_}' in (r or '')
    # o feitiço de nome comprido (o próprio, com nome) nas ordens da habilidade única; a recusa dela; e a linha dele na mesa da luta
    E, pid = nascido('torre', 'a'); p = E['gente'][pid]; ch = 'faca-de-gelo'; E['mundo'].setdefault('oculto', {})['feitiço/' + ch] = dict(base='seta', ganho='gelo', perda='curto', nome='faca de gelo', autor=pid)
    __import__('tempero').registra(E); p['feiticos'].append(ch); p['mana'] = estado.mana_max(p)
    with pasta(E): Q['`guarda faca de gelo`, em três palavras, vale'] = recusa(__import__('unica_gente').comando, 'magia_mundo', ['guarda', 'faca', 'de', 'gelo']) is None
    S, f = cena([ch], trad='arcano'); l = (_linha(S, f, ch) or {}).get('faz', ''); Q['a linha do feitiço próprio não abre parêntese que o corte deixa aberto'] = 'fere de longe; é de gelo: prende quem está molhado; ' in l
    S, f = PVe._com_ela('palavra_na_boca', 0, 'fundo'); f.update(controla=True, uni_guardada=None); r = recusa(luta.ordem, S, f"{f['nome']}: fazer solta em {next(x['nome'] for x in S['L'] if x['lado'] != f['lado'])}") or ''; Q['a única que não pode diz o porquê depois de dois pontos'] = 'na Boca: não há palavra guardada' in r
    __import__('tempero').registra(dict(mundo=dict(oculto={})))
    # a ação a mais que a habilidade única dá também lança (a Hora Emprestada é de quem lança o pacto, e só o golpe a gastava)
    def lances(hora):
        S, f = cena(['sangria'], trad='pacto', pos={EU: 0, 'o Aldo': 0, 'b1': 3, 'b2': 12}); q(S, 'b1').update(pv=9000, pvmax=9000); PVe.PL._da(S, f, 'hora_emprestada', 0); r = [manda(S, 'lancar sangria em b1 sempre')] + ([manda(S, 'fazer hora')] if hora else [])
        return turno(S, f).count('lança sangria') if not any(r) else r
    Q['a ação a mais da Hora Emprestada lança feitiço: 2 lances sem ela, 3 com ela'] = (lances(False), lances(True)) == (2, 3)
    # "eu", numa ordem, é o personagem, mesmo quando ele não é o primeiro do save (o primeiro morreu, e quem joga é o eu_2)
    dois = dict(gente={'eu': {}, 'eu_2': dict(jogador=True)}); Q['a palavra eu, numa ordem, é o personagem'] = estado.eu_dito(dois, ['tratar', 'eu', 'olga'], dict(alvo='eu', e='zeno')) == (['tratar', 'eu_2', 'olga'], dict(alvo='eu_2', e='zeno'))
    # o número solto no estudo (`estudar escudo 1 com=...`, como o `jornal 1`) era ignorado, e o estudo ia até a jornada do mestre acabar
    E, pid, m, o, f1 = _aluno(); g1 = next(f for f in E['gente'][m]['feiticos'] if T.FEITICOS[f]['de'] == 'arcano' and T.FEITICOS[f]['grau'] == 1 and f not in E['gente'][pid]['feiticos'])
    with pasta(E):
        r, t, D = comando('magia_mundo', 'estudar', g1, '1', f'com={m}'); Q['estudar com o número solto estuda só o que se pediu'] = r is None and ' 1 bloco' in t and ' 2 blocos' not in t.split(':')[0]
    return _fim('FE18 O QUE O JOGADOR DE MAGIA ACHOU', Q)


BANCO = {'fe1': fe1, 'fe2': fe2, 'fe3': fe3, 'fe4': fe4, 'fe5': fe5, 'fe6': fe6, 'fe7': fe7, 'fe8': fe8, 'fe9': fe9, 'fe10': fe10, 'fe11': fe11, 'fe12': fe12, 'fe13': fe13, 'fe14': fe14, 'fe15': fe15, 'fe16': fe16, 'fe17': fe17, 'fe18': fe18}
def provas(n=60, so=None):
    out = []
    for k, f in BANCO.items():
        if so and k not in so: continue
        try: out.append(f(n))
        except SystemExit as e: out.append((k.upper(), f'QUEBROU: {str(e)[:400]}', False))
        except Exception as e: import traceback; out.append((k.upper(), f'QUEBROU: {type(e).__name__}: {e} · ' + ' < '.join(x.strip()[:160] for x in traceback.format_exc().splitlines()[-5:-1]), False))
        print(f"  {'passa' if out[-1][2] else 'FALHA'}  {out[-1][0]}: {out[-1][1]}", flush=True)
    return out


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 60; res = provas(n, [x for x in sys.argv[1:] if x in BANCO] or None)
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
