#!/usr/bin/env python3
"""caminho.py — MOTOR 10, A MISSÃO DA CLASSE EM TRÊS ELOS. A classe é dada uma vez, e depois ninguém falava mais dela: agora há sempre um passo seguinte, com gente do mundo no meio.

  python3 caminho.py            (ou `ver`) os três elos da sua classe: quem chama, o que falta, até quando, a chance
  python3 caminho.py mostra     o primeiro elo: diante do mestre do caminho, na terra dele, com o trabalho feito
  python3 caminho.py prova      a prova de ofício (o segundo e o terceiro elos das classes que não vivem de luta): um bloco, um dado, a chance dita antes
  python3 ato.py duelo NOME     a prova das classes de luta é o duelo (duelo.py)

OS TRÊS ELOS (os dois últimos SÃO os feitos que os degraus já pedem: não há um segundo caminho):
  1. O MESTRE. De 7 a 14 dias depois da classe, alguém que sabe mais do caminho quer ver trabalho: 35 dias para fazer e mostrar, na terra dele. Ele corrige a sua mão: +6 marcas na habilidade da classe que está mais atrás.
  2. O RIVAL. Alguém da mesma classe (não havendo, do mesmo caminho) vem medir-se com você: o duelo, ou a obra contra a obra, a cura contra a cura, o rito contra o rito. Vencida, é o feito de dureza 3 que a Firmada pede.
  3. A ESCOLHA. Já Firmada, o mestre e o rival brigam pelo nome da classe, e você fica com um: o outro vira inimigo, para sempre, e a prova é contra ele. Vencida, é o feito de dureza 5, com notícia, que a Plena pede.
A CHANCE vai dita antes, e fica sempre na faixa da dureza (de 35 a 65% no segundo elo, de 25 a 45% no terceiro): de força muito diferente, um dá PARTIDO ao outro (no duelo, para antes; no ofício, um número).
O PRAZO: falhou, venceu o prazo ou recusou, o elo fecha por uma estação (91 dias) e o outro leva a fama; duas vezes com a mesma pessoa, ela não o prova mais, e o mundo procura outra.
Vale para toda classe (as variantes e as altas também). Quem tem duas classes tem uma missão por vez: a primeira que ainda não é Plena. Os degraus continuam a pedir as habilidades: a missão dá o feito, e mais nada.

O estado mora em marca.caminho = {chave, campo, elo, fase, abre, ate, quem (o mestre), rival, contra, lugar, luta, c (o caminho), base, piso, falhou}. As fases: espera, aberto (o elo 1), caixa (à espera da resposta), prova, degrau (o feito está feito; falta o
degrau), fechado, fim. Os números no tabelas_duelo.py."""
import sys
import tabelas as T
import tabelas_talento as TT
import tabelas_classes as TC
import tabelas_duelo as X
import estado, duelo, classe

MARCA = 'caminho'
CORRE = ('aberto', 'caixa', 'prova')


def _dia(E): return E['relogio']['dia']
def vale(E): return duelo.vale(E) and classe.vale(E)
def _m(E, pid): x = (E['gente'][pid].get('marca') or {}).get(MARCA); return x if isinstance(x, dict) else None
def _poe(pid, m): return ['pessoa', pid, 'marca.' + MARCA, 'poe', m]
def _nome(E, k): return (E['gente'].get(k) or {}).get('nome', k)
def _vivo(E, k): p = E['gente'].get(k); return p if isinstance(p, dict) and p.get('estado') == 'vivo' else None
def _de(f): return ('da ' if f['nome'].startswith('a ') else 'do ') + f['nome'].split(' ', 1)[1]
def _titulo(f): return 'O CAMINHO ' + _de(f).upper()
SOZINHO = {2: f"O segundo elo vem sozinho, de {X.ELO_2_DEPOIS[0] // 7} a {X.ELO_2_DEPOIS[1] // 7} semanas depois do primeiro: quem vive da mesma arte vai ouvir falar de você.",
           3: f"O terceiro elo vem sozinho, de {X.ELO_3_DEPOIS[0] // 7} a {X.ELO_3_DEPOIS[1] // 7} semanas depois da Firmada: dois vão brigar pelo nome da classe, e você escolhe com quem fica."}      # (o jogador de guerra) dizia só "chega por si"


# ==================== QUE CLASSE, E QUE CAMINHO ====================
def da_vez(E, pid):
    """(o campo, a classe, a ficha) da missão: a primeira das duas classes que ainda não é Plena e não está apagada; None se não há"""
    p = E['gente'][pid]
    for campo in ('classe', 'classe2'):
        c = p.get(campo)
        if isinstance(c, dict) and c.get('degrau', 0) < 2:
            f = classe.ficha_de(E, c['chave'])
            return (campo, c, f) if f and not c.get('apagada') else None
    return None


def trilha(p, f):
    """o caminho que a classe pisa nesta pessoa: o das mães dela em que a mão é maior ('arma' é a melhor mão de arma); sem mãe nenhuma, o caminho mais forte da pessoa"""
    cs = [classe._armas(p)[0][1] if x == 'arma' else x for x in f.get('maes') or () if x == 'arma' or x in TC.CAMINHOS]
    return max(cs, key=lambda c: (classe._mao(p, c), -TC.CAMINHOS.index(c))) if cs else classe._caminho_forte(p)


def de_luta(p, f):
    """a classe se prova na luta? (a ficha diz que ela é de duelo, ou a mão maior dele, entre as mães dela, é de arma) Então a prova é o duelo; senão, a do ofício"""
    return f.get('campo') == 'duelo' or trilha(p, f) in TC.MAOS


# ==================== A GENTE DOS ELOS ====================
def _gente(E, pid, m, parente=False):
    """quem pode entrar na missão: adulto, vivo, em casa, que não é da família, não lhe quer mal e não se cansou de prová-lo"""
    import gente, desafeto
    out = []
    for k in sorted(E['gente']):
        q = _vivo(E, k)
        if not q or k == pid or q.get('jogador') or (q.get('idade') or 30) < X.IDADE_MIN or q.get('papel') in ('criança', 'aprendiz') or not (E['lugares'].get(q.get('lugar')) or {}).get('pop'): continue
        if (desafeto._m(q) and not desafeto._m(q).get('fim')) or (m.get('falhou') or {}).get(k, 0) >= X.ELO_VEZES or gente.degrau(E, k, pid)[0] == 'inimigo' or estado.fora(E, k) or (gente._familia(E, pid, k) and not parente): continue
        out.append(k)
    return out


def _da_classe(E, k, chave): return any(isinstance(E['gente'][k].get(c), dict) and E['gente'][k][c].get('chave') == chave for c in ('classe', 'classe2'))
def _saltos(E, pid): import regiao; return regiao.saltos(E, E['gente'][pid]['lugar'])


def acha_mestre(E, pid, f, m):
    """quem sabe mais do caminho: o mestre dele, se tem um da mesma arte; a mesma classe antes do mesmo caminho; perto antes de longe; a mão maior. Só a família, se não há mais ninguém"""
    p = E['gente'][pid]; c = trilha(p, f); minha = classe._mao(p, c); sal = _saltos(E, pid); longe = lambda k: sal.get(E['gente'][k]['lugar'], 99)
    for parente in (False, True):
        ks = [k for k in _gente(E, pid, m, parente) if k != m.get('rival') and (_da_classe(E, k, m['chave']) or classe._mao(E['gente'][k], c) >= max(3, minha))]
        ks = ks or [k for k in _gente(E, pid, m, parente) if k != m.get('rival') and classe._mao(E['gente'][k], c) > 0]
        if ks: return min(ks, key=lambda k: ((p.get('lacos') or {}).get(k) != 'mestre', longe(k) > X.ELO_LONGE, not _da_classe(E, k, m['chave']), longe(k), -classe._mao(E['gente'][k], c), -E['gente'][k]['nivel'], k))
    return None


def _morto(E, k): q = E['gente'][k]; return f"{q['nome']} {estado.morte_diz(E, q)}: amanhã o mundo procura outra pessoa para o seu caminho, sem custo para você."


def _arma(E, k): return bool(estado.pecas(E, k)['arma'] or E['gente'][k].get('feiticos'))      # tem com que lutar


def acha_rival(E, pid, f, m, elo, menos=()):
    """quem se mede com ele: (a pessoa, os pisos do partido, a chance), ou None. A mesma classe antes do mesmo caminho; perto antes de longe; o de nível mais parecido. No duelo, o primeiro cuja chance cabe na faixa do elo"""
    p = E['gente'][pid]; c = trilha(p, f); sal = _saltos(E, pid); longe = lambda k: sal.get(E['gente'][k]['lugar'], 99); luta = m['luta']; resto = None
    ks = [k for k in _gente(E, pid, m) if k not in menos and (not luta or _arma(E, k)) and not (E['gente'][k].get('marca') or {}).get('duelo_casa')]
    for serve in (lambda k: _da_classe(E, k, m['chave']), lambda k: classe._mao(E['gente'][k], c) >= 2, lambda k: classe._mao(E['gente'][k], c) > 0, lambda k: luta and duelo.duela(E, k)):
        bons = sorted((k for k in ks if serve(k)), key=lambda k: (longe(k) > X.ELO_LONGE, abs(E['gente'][k]['nivel'] - p['nivel']) // 5, longe(k), k)); ks = [k for k in ks if k not in bons]
        for k in bons[:X.ELO_TENTA]:
            ps, ch, cabe = mede(E, pid, k, m, elo)
            if cabe: return k, ps, ch
            if resto is None or abs(ch - X.ELO_FAIXA[elo][0]) < abs(resto[2] - X.ELO_FAIXA[elo][0]): resto = (k, ps, ch)
    return resto


# ==================== A CHANCE (dita antes, e sempre na faixa do elo) ====================
def partido(E, pid, k, elo):
    """o partido do duelo: em que parte do PV a luta acaba para (o personagem, o outro), o menor que põe a chance na faixa do elo. (os dois pisos, a chance, se coube)"""
    lo, hi = X.ELO_FAIXA[elo]; P = X.ELO_PISOS; falta = lambda c: max(lo - c, c - hi, 0); perto = lambda c: falta(c) <= X.ELO_FOLGA; de = lambda ps, n=X.ENSAIOS: duelo.chance(E, pid, k, True, n, piso=ps)
    c = de([P[0], P[0]]); c = de([P[0], P[0]], X.ENSAIOS_DITOS) if perto(c) else c      # o ensaio curto aponta, o comprido confirma (é o número que vai à mesa)
    if not falta(c): return [P[0], P[0]], c, True
    par = (lambda x: [x, P[0]]) if c > hi else (lambda x: [P[0], x]); melhor = ([P[0], P[0]], c); acima = c > hi
    if not perto(c):
        c = de(par(P[-1]))
        if not perto(c) and (c > hi) == acima: return par(P[-1]), c, False      # nem com o maior partido
    for x in P[1:]:
        if not perto(de(par(x))): continue
        c = de(par(x), X.ENSAIOS_DITOS)
        if falta(c) < falta(melhor[1]): melhor = (par(x), c)
        if not falta(c): break
    return melhor[0], melhor[1], falta(melhor[1]) <= X.ELO_FOLGA / 5      # (dois pontos, e não cinco: a carta dizia 20% num elo que promete de 25 a 45)


def mede(E, pid, k, m, elo):
    """(o partido, a chance, se cabe na faixa) contra k. No duelo o partido são os dois pisos, e a chance é ensaiada; no ofício é um número, e a conta é exata (sempre cabe)"""
    if m['luta']: return partido(E, pid, k, elo)
    o = oficio(E, pid, k, m['c'], elo, inteiro=True); return o['partido'], o['chance'], True


def _peca(E, pid, c):
    """a melhor peça que ele mesmo fez e tem com ele, para a prova do ofício que faz peça"""
    if not X.PELEJA[c][2]: return None
    ps = [x for x in E['itens']['itens'].values() if x.get('feito_por') == pid and x.get('dono') == pid and x.get('dur', [1])[0] > 0 and c != 'alquimia']
    if c in X.PECA_DE:                                      # (a equipe, o jogador de ofício) quem ferve faz poção, e quem grava faz pedra: a mesa prometia que "a melhor peça" contava, e nenhuma delas é peça do Livro
        import tabelas_mundo as M, bancada
        p = E['gente'][pid]; ps += [dict(id=k, cat=M.le_materia(k)[1] or 0, nome=estado.nome_bem(k)) for k, n in (p.get('carga') or {}).items() if n > 0 and bancada.saiu(p, k) > 0 and (M.le_materia(k)[0] in M.PEDRAS) == (c == 'encanto')]
    return max(ps, key=lambda x: (x.get('cat', 0), len(x.get('efeitos') or []), x['id']), default=None)


def oficio(E, pid, k, c, elo, combinado=None, inteiro=False):
    """a prova de ofício contra k: {atributo, mais, contra, chance, partido, peca}. O número dele é a média do que ele faria (2d20, os dados e o bônus do atributo, a mão). O partido o empurra até a chance caber na faixa, e fica
    `combinado` no dia do pedido, sem contar a fome nem o cansaço: daí em diante, a mão que cresce e a peça melhor contam inteiras. `inteiro`: a chance com o corpo descansado"""
    import corpo
    c = c if c in X.PELEJA else 'forja'; at = X.PELEJA[c][0]; p, q = E['gente'][pid], E['gente'][k]; pc = _peca(E, pid, c)
    mais = X.MAO_VALE * classe._mao(p, c) + (X.PECA_VALE * pc.get('cat', 0) if pc else 0); media = sum(s * w for s, w in T.dados_dist(q['atributos'][at]).items())
    dado = contra = int(round(X.MEDIA + T.bonus(q['atributos'][at]) + X.MAO_VALE * classe._mao(q, c) + media)); lo, hi = X.ELO_FAIXA[elo]; soma = T.bonus(p['atributos'][at]) + mais; ch = lambda n: T.chance_teste(n - soma, p['atributos'][at])
    if combinado is not None: contra = dado + combinado
    else:
        while ch(contra) > hi: contra += 1
        while ch(contra) < lo: contra -= 1
    return dict(atributo=at, mais=mais, contra=contra, chance=ch(contra - (0 if inteiro else corpo.pena(p, estado.agora(E)))), partido=contra - dado, peca=pc)


def chance(E, pid, m, inteiro=False):
    """a chance na prova que está marcada (o duelo com o partido combinado, ou o ofício): como os dois estão agora, ou (`inteiro`) com os dois descansados"""
    return duelo.chance(E, pid, m['contra'], inteiro, n=X.ENSAIOS_DITOS, piso=m.get('piso')) if m['luta'] else oficio(E, pid, m['contra'], m['c'], m['elo'], m.get('partido'), inteiro)['chance']


def diz_prova(E, pid, m, k, piso=None, curto=False):
    """o que é a prova contra k, numa frase"""
    if m['luta']:
        a, b = piso or m.get('piso') or (0.5, 0.5); t = 'o duelo a primeiro sangue'
        return t + ('' if a == b == 0.5 or curto else f", com partido: a luta acaba quando você perde {duelo.diz_piso(a)} do PV, ou quando {_nome(E, k)} perde {duelo.diz_piso(b)}")
    o = oficio(E, pid, k, m['c'], m['elo'], m.get('partido') if m.get('contra') == k else None); t = X.PELEJA[m['c'] if m['c'] in X.PELEJA else 'forja'][1]
    return t.split(':')[0] if curto else t + (f"; {'você dá' if o['partido'] > 0 else _nome(E, k) + ' dá'} partido de {abs(o['partido'])}" if o['partido'] else '')


# ==================== O PRIMEIRO ELO: o trabalho visto ====================
def _feitos(E, pid, m):
    """(os atos do ofício, os blocos de prática) desde que o mestre pediu"""
    ato_, n = X.ELO_1_ATOS[m['c']]; b = m['base']
    return (classe.vistos(E, pid)[0].get(ato_, 0) - b['atos'] if ato_ else 0), int(__import__('talento').no_caminho(E['gente'][pid], m['c']) - b['treino'])


def cumpriu(E, pid, m):
    ato_, n = X.ELO_1_ATOS[m['c']]; a, t = _feitos(E, pid, m); return bool(ato_ and a >= n) or t >= X.ELO_1_TREINO


def _pede(E, pid, m):
    """o que o mestre quer ver, e quanto já há"""
    ato_, n = X.ELO_1_ATOS[m['c']]; a, t = _feitos(E, pid, m); x = f"{X.ELO_1_TREINO} blocos de prática com {TT.O_QUE[m['c']].split(' (')[0]} ({max(0, min(t, X.ELO_1_TREINO))})"
    return f"{n} {TC.VISTO_DIZ[ato_]} ({max(0, min(a, n))}), ou {x}" if ato_ else x


def mostra(E, pid):
    """`caminho.py mostra`: o mestre olha o trabalho. O elo fecha, e ele corrige a mão"""
    import gente, habilidade as HB
    p = estado.presente(E, pid, 'mostrar o trabalho'); m = _m(E, pid)
    if not m or m['fase'] != 'aberto' or m['elo'] != 1: sys.exit('ninguém está à espera de ver o seu trabalho agora: `caminho.py ver` diz em que pé está a missão da classe. Nada mudou.')
    k = m['quem']; q = E['gente'][k]
    if not _vivo(E, k): sys.exit(_morto(E, k) + ' Nada mudou.')
    if p['lugar'] != q['lugar'] or estado.fora(E, k): sys.exit(f"{q['nome']} vive {estado.em(E, q['lugar'])}: é lá que se mostra o trabalho. Nada mudou.")
    if not cumpriu(E, pid, m): sys.exit(f"{q['nome']} quer ver mais: {_pede(E, pid, m)}. Nada mudou.")
    f = classe.ficha_de(E, m['chave']); c = p[m['campo']]; hs = classe._h_suas(p, m['chave'], f); h = min(hs, key=lambda x: (hs[x].get('grau', 0), hs[x].get('marcas', 0), x), default=None)
    r = estado.sorte(E, f'caminho|depois|{pid}'); n = dict(m, elo=2, fase='espera', abre=_dia(E) + r.randint(*X.ELO_2_DEPOIS), ate=None) if c.get('degrau', 0) == 0 else dict(m, elo=3, fase='espera', abre=_dia(E) + r.randint(*X.ELO_3_DEPOIS), ate=None)
    estado.aplica(E, 'habilidade' if h else 'classe', [_poe(pid, n)] + ([['pessoa', pid, f'hab.{h}', 'soma', X.ELO_1_MARCAS]] if h else []) + gente.lembra(E, k, pid, f'mostrou-me o trabalho {_de(f)}, e servia', X.ELO_1_OPINIAO), onde=p['lugar'], quem=[pid, k], texto=f"{p['nome']} mostra o trabalho a {q['nome']}: o primeiro elo do caminho {_de(f)}")
    return [f"{_titulo(f)}, O PRIMEIRO ELO, CUMPRIDO. {q['nome']} vira o seu trabalho nas mãos, corrige um dedo aqui, um peso ali, e diz que serve."] + ([f"+{X.ELO_1_MARCAS} marcas {HB._contrai('em', h)}"] if h else []) + HB.sobe(E, pid, h) + classe.reconhece(E, pid) + [SOZINHO[n['elo']]]


# ==================== O FIM DE UM ELO ====================
def _feito(E, pid, m, dureza, o_que, noticia):
    """o feito com a classe da missão: o mesmo que o degrau pede (classe.feito); na segunda classe, com a chave dela. Devolve as linhas"""
    p = E['gente'][pid]; c = p[m['campo']]; fe = classe._m(p).get('classe_feito') or {}; mesma = fe.get('chave') == c['chave']
    if mesma and fe.get('dureza', 0) >= dureza and (fe.get('noticia') or not noticia): return classe.reconhece(E, pid)      # (já tinha feito maior: nada a gravar)
    if m['campo'] == 'classe': return classe.feito(E, pid, None, dureza, o_que, noticia)
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.classe_feito', 'poe', dict(chave=c['chave'], dureza=max(dureza, fe.get('dureza', 0) if mesma else 0), noticia=bool(noticia or (mesma and fe.get('noticia'))), dia=_dia(E), o_que=o_que)]], onde=estado.onde(E, pid), quem=[pid], texto=f'o feito: {o_que}')
    return [f"o feito com {c['nome']}: dureza {dureza}" + (' (notícia)' if noticia else '')] + classe.reconhece(E, pid)


def _venceu(E, pid, m, fama_ja=0):
    """a prova vencida: o feito do degrau, a fama e a notícia"""
    import gente, noticias, dons
    p = E['gente'][pid]; k = m['contra']; elo = m['elo']; f = classe.ficha_de(E, m['chave']); q = E['gente'][k]; lid = p['lugar']; o_que = f"venceu {q['nome']} {'em duelo' if m['luta'] else 'n' + diz_prova(E, pid, m, k, curto=True)}"
    fama = 0 if dons.calado(E, pid) else max(0, X.ELO_FAMA[elo] - fama_ja); ef = [_poe(pid, dict(m, fase='degrau', ate=None, feito=_dia(E)))] + ([['pessoa', pid, 'fama', 'soma', fama]] if fama else [])
    if not m['luta'] and q['estado'] == 'vivo': ef += gente.lembra(E, k, pid, 'mediu a arte comigo, e venceu', X.OPINIAO['venceu'])
    txt = f"{p['nome']} venceu {q['nome']}: o nome {_de(f)}, {estado.em(E, lid)}, é seu" if elo == 3 else f"{p['nome']}, {f['nome'].split(' ', 1)[1]}, mediu-se com {q['nome']} e venceu"
    ef += _volta(E, k); ef += noticias.nova(E, lid, txt.replace('é seu', 'é de ' + p['nome']) if elo == 3 else txt, 3 if elo == 3 else 1, ('classe',), ja=ef, quem=pid)
    estado.aplica(E, 'classe', ef, onde=lid, quem=[pid] + ([k] if q['estado'] == 'vivo' else []), texto=f"o {'terceiro' if elo == 3 else 'segundo'} elo do caminho {_de(f)}: {o_que}")
    L = [f"{_titulo(f)}, O {'TERCEIRO' if elo == 3 else 'SEGUNDO'} ELO, CUMPRIDO: {o_que}" + (f" (+{fama} de fama)" if fama else '')] + _feito(E, pid, m, X.ELO_DUREZA[elo], o_que, elo == 3)
    falta = classe._falta_degrau(E, pid, m['campo'])
    return L + ([f"Para a {TC.DEGRAUS[1 if elo == 2 else 2]} falta: {'; '.join(falta)}"] if falta and E['gente'][pid][m['campo']].get('degrau', 0) < elo - 1 else [])


def _perdeu_ef(E, pid, m, k):
    """os efeitos do elo perdido, recusado ou vencido no prazo: fecha por uma estação, e o outro leva a fama; duas vezes com a mesma pessoa, ela não prova mais"""
    n = (m.get('falhou') or {}).get(k, 0) + 1; elo = m['elo']; m2 = dict(m, fase='fechado', abre=_dia(E) + X.ELO_FECHA, ate=None, falhou=dict(m.get('falhou') or {}, **{k: n}))
    if n >= X.ELO_VEZES: m2['quem' if k == m.get('quem') else 'rival'] = None; m2['contra'] = None
    return [_poe(pid, m2)] + (__import__('dons').fama(E, k, X.ELO_FAMA_RIVAL) if elo > 1 and _vivo(E, k) else [])


def _perdeu(E, pid, m, motivo):
    import noticias
    p = E['gente'][pid]; k = m['quem'] if m['elo'] == 1 else m['contra']; f = classe.ficha_de(E, m['chave']); ef = _perdeu_ef(E, pid, m, k) + _volta(E, k); novo = ef[0][4]
    if m['elo'] > 1 and _vivo(E, k): ef += noticias.nova(E, p['lugar'], f"{_nome(E, k)} levou o nome {_de(f)} contra {p['nome']}", 1, ('classe',), ja=ef, quem=k)
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"o caminho {_de(f)}: {motivo}")
    ja = novo['falhou'][k] >= X.ELO_VEZES
    return [f"{_titulo(f)}: {motivo}. O elo fecha até o Dia {novo['abre']}" + (f", e {_nome(E, k)} leva a fama" if m['elo'] > 1 else '') + (f". {_nome(E, k)} não o chama uma terceira vez: o mundo procura outra pessoa" if ja else '') + '.']


def do_duelo(E, ok, motivo=None):
    """(duelo.fecha, duelo.virada) o duelo do elo acabou: True, False, ou None (ninguém venceu: fica marcado, se há prazo)"""
    pid = estado.eu(E); m = _m(E, pid) if pid else None
    if not m or m['fase'] != 'prova' or not m['luta'] or not _vivo(E, pid): return []
    k = m['contra']; q = _vivo(E, k)
    if not q and not ok: return []                          # (ele morreu antes de o elo se decidir: a virada procura outra pessoa, sem custo)
    if ok is None and _dia(E) >= m['ate']: ok = False; motivo = 'ninguém venceu, e o prazo acabou'
    if ok is None:
        casa = (q.get('marca') or {}).get('duelo_casa')
        estado.aplica(E, 'classe', [duelo._marca(pid, _duelo_marcado(m))] + ([['pessoa', k, 'marca.duelo_casa', 'poe', dict(casa, volta=m['ate'] + 1)]] if isinstance(casa, dict) else []), quem=[pid, k], texto='o duelo do caminho fica marcado outra vez')
        return [f"O elo continua em aberto: outro duelo até o Dia {m['ate']}."]
    return _venceu(E, pid, m, X.FAMA_VENCE) if ok else _perdeu(E, pid, m, motivo or f"{_nome(E, m['contra'])} venceu")


def _duelo_marcado(m): return dict(com=m['contra'], de='ele', lugar=m['lugar'], ate=m['ate'], aposta=dict(t='nada'), elo=m['elo'], piso=m.get('piso'))


def prova(E, pid):
    """`caminho.py prova`: a prova de ofício, um bloco e um dado, diante de quem quiser ver"""
    import ato, teste
    p = estado.presente(E, pid, 'fazer a prova'); m = _m(E, pid)
    if not m or m['fase'] != 'prova': sys.exit('não há prova marcada: `caminho.py ver` diz em que pé está a missão da classe. Nada mudou.')
    k = m['contra']; q = E['gente'][k]; f = classe.ficha_de(E, m['chave'])
    if not _vivo(E, k): sys.exit(_morto(E, k) + ' Nada mudou.')
    if m['luta']: sys.exit(f"a prova é no duelo: `ato.py duelo {q['nome']}`. Nada mudou.")
    if p['lugar'] != m['lugar'] or q['lugar'] != m['lugar'] or estado.fora(E, k): sys.exit(f"a prova é {estado.em(E, m['lugar'])}, com {q['nome']}, até o Dia {m['ate']}. Nada mudou.")
    o = oficio(E, pid, k, m['c'], m['elo'], m.get('partido')); diz = diz_prova(E, pid, m, k)
    r = teste.rola(E, f"a prova {_de(f)}", o['atributo'], o['contra'], mais=o['mais'], quem=pid)
    L = [f"{_titulo(f)}, A PROVA contra {q['nome']}: {diz}" + (f"; você leva {o['peca']['nome']}" if o['peca'] else '') + '.', f"A chance era de {duelo.diz_chance(o['chance'])}. {teste.diz(E, r)}: {'VENCEU' if r['passou'] else 'PERDEU'}"]
    L += _venceu(E, pid, m) if r['passou'] else _perdeu(E, pid, m, f"{q['nome']} fez melhor")
    ato.passa(E, pid, 1, 'classe', esforco='leve', texto=f"a prova {_de(f)}")      # (o bloco passa depois do acerto: no último bloco do prazo, a virada do dia não pode dar por perdida a prova que ele acabou de fazer)
    return L


# ==================== OS ELOS QUE SE ABREM (a virada do dia) ====================
def virada(E):
    """o dia virou: a missão nasce, o elo se abre, o prazo vence, o degrau que subiu chama o elo seguinte"""
    pid = estado.eu(E)
    if not (E.get('mundo') or {}).get('meta') or not pid or not vale(E) or not _vivo(E, pid): return
    v = da_vez(E, pid); m = _m(E, pid); hoje = _dia(E)
    if not v:
        if m and m['fase'] not in ('fim',) and not any(isinstance(E['gente'][pid].get(c), dict) and E['gente'][pid][c].get('apagada') for c in ('classe', 'classe2')) and m['fase'] != 'caixa': estado.aplica(E, 'mestre', [_poe(pid, dict(m, fase='fim', ate=None))], quem=[pid], texto='o caminho da classe acabou: ela é Plena')
        return
    campo, c, f = v; r = estado.sorte(E, f'caminho|{pid}')
    if not m or m['chave'] != c['chave']:                   # a classe nova: o caminho dela começa (o de quem já é Firmada, no terceiro elo)
        if m and m['fase'] in ('caixa', 'prova'): _larga(E, pid, m)
        n = dict(chave=c['chave'], campo=campo, elo=1 if c.get('degrau', 0) == 0 else 3, fase='espera', abre=hoje + r.randint(*X.ELO_ABRE), ate=None, quem=None, rival=None, contra=None, falhou={}, c=trilha(E['gente'][pid], f), luta=de_luta(E['gente'][pid], f))
        estado.aplica(E, 'mestre', [_poe(pid, n)], quem=[pid], texto=f"o caminho {_de(f)} começa a andar (segredo do Mestre)"); return
    if estado.fora(E, pid) or not (E['lugares'].get(E['gente'][pid]['lugar']) or {}).get('pop'): return
    if m['fase'] in ('espera', 'fechado') and hoje >= m['abre']: _chama(E, pid, m, c, f)
    elif m['fase'] == 'aberto' and not _vivo(E, m['quem']): _chama(E, pid, dict(m, quem=None), c, f)
    elif m['fase'] == 'aberto' and hoje > m['ate']: _nota(E, _perdeu(E, pid, m, f"o prazo de {_nome(E, m['quem'])} passou"))
    elif m['fase'] == 'prova' and not _vivo(E, m['contra']): estado.aplica(E, 'mestre', [_poe(pid, dict(m, fase='espera', abre=hoje + X.ELO_ABRE[0], ate=None, contra=None, **{'quem' if m['contra'] == m['quem'] else 'rival': None}))], quem=[pid], texto='quem ia prová-lo morreu: o mundo procura outra pessoa')
    elif m['fase'] == 'prova' and hoje > m['ate'] and not (m['luta'] and duelo._aberto(E, pid)): _nota(E, _perdeu(E, pid, m, 'não apareceu para a prova'))
    elif m['fase'] == 'caixa' and not any(x.get('caminho') or x['de'] in (m.get('quem'), m.get('rival')) for _, x in __import__('caixa').abertos(E)): estado.aplica(E, 'mestre', [_poe(pid, dict(m, fase='espera', abre=hoje + X.ELO_ABRE[0]))], quem=[pid], texto='o pedido do caminho se perdeu: volta a abrir')
    elif m['fase'] == 'degrau' and c.get('degrau', 0) >= m['elo'] - 1: estado.aplica(E, 'mestre', [_poe(pid, dict(m, elo=3, fase='espera', abre=hoje + r.randint(*X.ELO_3_DEPOIS)))], quem=[pid], texto=f"o caminho {_de(f)}: o terceiro elo vem aí")


def _nota(E, L):
    if L: E['turno']['notas'].append('(à mesa) ' + ' '.join(L))


def _larga(E, pid, m):
    """a classe mudou com o pedido na caixa, ou com a prova marcada: um e outra se desfazem sem custo (a letra respondida depois poria de volta o caminho da classe que ele largou)"""
    if m['fase'] == 'caixa':
        ef = [['mundo', 'caixa', x, 'fim', 'poe', r['padrao']] for x, r in __import__('caixa').abertos(E) if r['de'] in (m.get('quem'), m.get('rival')) and any(y[:3] == ['pessoa', pid, 'marca.' + MARCA] for y in r['efeitos'].get('a') or [])]
        if ef: estado.aplica(E, 'mestre', ef, quem=[pid], texto='o pedido do caminho da classe de antes não vale mais')
    a = duelo._aberto(E, pid)
    if a and a.get('elo'): estado.aplica(E, 'mestre', [duelo._marca(pid, None)], quem=[pid], texto='a prova da classe de antes não vale mais')


def _volta(E, k):
    """acabou a prova: quem veio de fora volta para casa amanhã"""
    c = ((E['gente'].get(k) or {}).get('marca') or {}).get('duelo_casa'); return [['pessoa', k, 'marca.duelo_casa', 'poe', dict(c, volta=_dia(E) + 1)]] if isinstance(c, dict) and _vivo(E, k) else []


def _vem(E, k, lid, volta):
    """quem vem de fora para a prova (e volta para casa no dia dito: duelo._vai_para_casa)"""
    q = E['gente'][k]
    return ([['pessoa', k, 'marca.duelo_casa', 'poe', dict(casa=q['lugar'], volta=volta)], ['pessoa', k, 'lugar', 'poe', lid]] if q['lugar'] != lid else []) + ([['pessoa', k, 'marca.plano', 'poe', dict(o_que='desafio', ate=volta)]] if q.get('rival') else [])


def _chama(E, pid, m, c, f):
    """o elo se abre: o mestre chama, o rival chega, ou vem a escolha"""
    import caixa
    p = E['gente'][pid]; hoje = _dia(E); lid = p['lugar']; espera = lambda n, por: estado.aplica(E, 'mestre', [_poe(pid, dict(m, fase='espera', abre=hoje + n))], quem=[pid], texto=por)
    if c.get('degrau', 0) >= 1 and m['elo'] < 3: m = dict(m, elo=3)      # (a Firmada veio por outro feito: o rival já não tem o que provar)
    m = dict(m, c=trilha(p, f), luta=de_luta(p, f))
    if m['elo'] == 1:
        k = m.get('quem') if m.get('quem') and _vivo(E, m['quem']) else acha_mestre(E, pid, f, m)
        if not k: return espera(X.ELO_FECHA, 'não há no mundo quem saiba mais deste caminho')
        n = dict(m, fase='aberto', quem=k, ate=hoje + X.ELO_1_PRAZO); ato_ = X.ELO_1_ATOS[n['c']][0]
        n['base'] = m['base'] if m.get('base') and m['fase'] == 'aberto' else dict(atos=classe.vistos(E, pid)[0].get(ato_, 0) if ato_ else 0, treino=__import__('talento').no_caminho(p, n['c']))
        estado.aplica(E, 'classe', [_poe(pid, n)], onde=lid, quem=[pid, k], texto=f"{_nome(E, k)} quer ver o trabalho de {p['nome']}: o primeiro elo do caminho {_de(f)}"); return _nota(E, [f"{_titulo(f)} chama: {_nome(E, k)}, {estado.em(E, E['gente'][k]['lugar'])}, quer ver o seu trabalho (`caminho.py ver`)"])      # (o que falta e o prazo, a linha da mesa diz)
    if m['luta'] and (duelo._aberto(E, pid) or any('um duelo' in x['pede'] for _, x in caixa.abertos(E))): return espera(3, 'há outro duelo marcado: o elo espera')
    if m['elo'] == 3: return _escolha(E, pid, m, f, espera)
    k = m['rival'] if _serve(E, m, m.get('rival')) and m['rival'] != m.get('quem') else None; ps, ch, cabe = mede(E, pid, k, m, 2) if k else (None, 0, False)
    if not cabe:
        x = acha_rival(E, pid, f, m, 2, [m.get('quem')])
        if not x: return espera(X.ELO_ABRE[1], 'ninguém da mesma arte por perto para medir-se com ele')
        k, ps, ch = x
    ate = hoje + X.ELO_RESPOSTA + X.ELO_2_PRAZO; n = dict(m, rival=k, contra=k, lugar=lid, ate=ate, fase='prova', **_combina(m, ps)); L_ = [duelo._marca(pid, _duelo_marcado(n))] if m['luta'] else []; fora = E['gente'][k]['lugar'] != lid
    return caixa.nova(E, k, f"a prova do caminho {_de(f)}: {diz_prova(E, pid, n, k)}", hoje + X.ELO_RESPOSTA, dict(a=f"aceito: aqui, até o Dia {ate} (vencida, é o feito que a Firmada pede)", b=f"recuso (o elo fecha por {X.ELO_FECHA} dias, e {_nome(E, k)} leva a fama)"),
                      dict(a=[_poe(pid, n)] + L_, b=_perdeu_ef(E, pid, dict(m, rival=k, contra=k), k) + ([['pessoa', k, 'marca.duelo_casa', 'poe', dict(casa=E['gente'][k]['lugar'], volta=hoje + 1)]] if fora else [])), 'b',
                      motivo=f"{_quem_e(E, k, m)}; a sua chance, {_inteiros(E, pid, m)}: {duelo.diz_chance(chance(E, pid, n, True))}", tipo='classe', mais=_vem(E, k, lid, ate + 1) + [_poe(pid, dict(m, rival=k, fase='caixa'))])


def _combina(m, x): return dict(piso=x, partido=None) if m['luta'] else dict(piso=None, partido=x)      # o partido fica combinado no dia do pedido
def _serve(E, m, k): return bool(k and _vivo(E, k) and not estado.fora(E, k) and (m.get('falhou') or {}).get(k, 0) < X.ELO_VEZES and (not m['luta'] or _arma(E, k)))
def conta_com(E, pid, k): m = _m(E, pid); return bool(m and m['fase'] in ('caixa', 'prova') and k in (m.get('contra'), m.get('rival')))      # (duelo.fecha) ele veio para a prova da classe, e ela ainda não se fez
def ocupa(E, pid): m = _m(E, pid); return bool(m and m.get('luta') and m['fase'] in ('caixa', 'prova'))      # (duelo.virada) com a prova da classe em aberto, ninguém mais o desafia


def _inteiros(E, pid, m): return 'os dois inteiros' + duelo.diz_melhor(E, pid) if m['luta'] else 'com o corpo descansado'


def _quem_e(E, k, m):
    q = E['gente'][k]; c = q.get('classe') if _da_classe(E, k, m['chave']) else None
    return f"{(c or {}).get('nome', '').split(' ', 1)[-1] + ' como você' if c else 'do mesmo caminho'}, nível {q['nivel']}" + (f", de {E['lugares'][q['lugar']]['nome']}" if q['lugar'] in E['lugares'] else '')


def _escolha(E, pid, m, f, espera):
    """o terceiro elo: o mestre e o rival brigam pelo nome da classe, e o personagem fica com um. O outro vira inimigo; a prova é contra ele, na terra do mestre"""
    import caixa, gente
    p = E['gente'][pid]; hoje = _dia(E); G = E['gente']; luta = m['luta']; conta = {}
    def quer(k): conta[k] = mede(E, pid, k, m, 3) if _serve(E, m, k) else (None, 0, False); return conta[k][2]
    def outro(menos):
        x = acha_rival(E, pid, f, m, 3, menos)
        if x: conta[x[0]] = (x[1], x[2], True)
        return x[0] if x else None
    a = m.get('quem') if quer(m.get('quem')) else None; b = m.get('rival') if m.get('rival') != a and quer(m.get('rival')) else None
    b = b or outro([a]); a = a or (outro([b]) if luta else acha_mestre(E, pid, f, dict(m, rival=b))); m = dict(m, quem=a, rival=b)
    if not a or not b or a == b: return espera(X.ELO_ABRE[1], 'faltam duas pessoas da arte para a escolha')
    lid = G[a]['lugar']; ate = hoje + X.ELO_RESPOSTA + X.ELO_3_PRAZO; op = {}; ef = {}
    ja = m.get('lado') if m.get('lado') in (a, b) else None      # (já escolheu, perdeu a prova uma vez: o lado não muda, e a prova volta)
    for letra, com, contra in (('a', a, b), ('b', b, a)):
        if ja and com != ja: continue
        n = dict(m, fase='prova', contra=contra, lugar=lid, ate=ate, lado=com, **_combina(m, (conta.get(contra) or mede(E, pid, contra, m, 3))[0])); L_ = [duelo._marca(pid, _duelo_marcado(n))] if luta else []; ch = chance(E, pid, n, True)
        letra = 'a' if ja else letra; op[letra] = f"{'volto à prova' if ja else 'fico com ' + G[com]['nome']} contra {G[contra]['nome']} ({'' if ja else G[contra]['nome'].split()[0] + (' vira sua inimiga; ' if gente._dela(G[contra]) else ' vira seu inimigo; ')}a prova é {estado.em(E, lid)}, até o Dia {ate}; a sua chance, {_inteiros(E, pid, m)}: {duelo.diz_chance(ch)})"
        r0 = ((G[contra].get('afeto') or {}).get(pid) or {}).get('r', 0); ef[letra] = [_poe(pid, n)] + L_ + _vem(E, contra, lid, ate + 1)
        if not ja: ef[letra] += [['pessoa', contra, f'afeto.{pid}', 'soma', dict(a=0, r=max(0, X.ELO_RANCOR - r0))], ['pessoa', com, f'afeto.{pid}', 'soma', dict(a=X.ELO_AFETO, r=0)]]
    nao = 'b' if ja else 'c'; op[nao] = f"{'não volto' if ja else 'não escolho'} (o elo fecha por {X.ELO_FECHA} dias" + ('' if ja else ', e os dois lembram') + ')'
    ef[nao] = [_poe(pid, dict(m, fase='fechado', abre=hoje + X.ELO_FECHA, ate=None))] + ([] if ja else gente.lembra(E, a, pid, 'não quis escolher quando eu pedi', -1) + gente.lembra(E, b, pid, 'não quis escolher quando eu pedi', -1))
    pede = f"que você volte à prova pelo nome {_de(f)}" if ja else f"que você escolha: {G[a]['nome']} e {G[b]['nome']} brigam pelo nome {_de(f)}, e o nome é de um só"
    return caixa.nova(E, ja or a, pede, hoje + X.ELO_RESPOSTA, op, ef, nao, tipo='classe', mais=[_poe(pid, dict(m, fase='caixa'))], motivo=f"a prova: {diz_prova(E, pid, m, b, curto=True)}; vencida, é o feito com notícia que a Plena pede")


# ==================== A MESA ====================
def voce(E):
    """uma linha só: o passo de agora (calada quando não há o que fazer hoje)"""
    pid = estado.eu(E); m = _m(E, pid) if pid and vale(E) else None
    if not m or m['fase'] not in ('aberto', 'prova') or not _vivo(E, pid): return []
    v = da_vez(E, pid)
    if not v or v[1]['chave'] != m['chave']: return []
    f = v[2]
    if m['fase'] == 'aberto':
        if not _vivo(E, m['quem']): return []
        q = E['gente'][m['quem']]; aqui = q['lugar'] == E['gente'][pid]['lugar']
        return [f"{_titulo(f)} (1 de 3): {q['nome']}, {'aqui mesmo' if aqui else estado.em(E, q['lugar'])}, quer ver até o Dia {m['ate']}: {_pede(E, pid, m)}. " + ('Está feito: ' if cumpriu(E, pid, m) else 'Depois, ') + ('' if aqui else 'lá, ') + '`caminho.py mostra`']
    k = m['contra']
    if not _vivo(E, k): return []                           # (morreu hoje: a virada do dia procura outra pessoa)
    cmd = f"`ato.py duelo {_nome(E, k)}`" if m['luta'] else f"`caminho.py prova`: um dado só, e a sua chance agora é {duelo.diz_chance(chance(E, pid, m))}"      # (a conta do ofício é exata e não custa nada; a do duelo se ensaia, e sai no `ato.py duelo NOME chance`)
    return [f"{_titulo(f)} ({m['elo']} de 3): {diz_prova(E, pid, m, k, curto=True)}, com {_nome(E, k)}, {'aqui' if m['lugar'] == E['gente'][pid]['lugar'] else estado.em(E, m['lugar'])}, até o Dia {m['ate']} ({cmd})"]


def ver(E, pid):
    """`caminho.py ver`: os três elos, e em que pé está cada um"""
    v = da_vez(E, pid); m = _m(E, pid)
    if not vale(E): return ['a missão da classe ainda não vale neste mundo.']
    if not v: return ['não há missão de classe: ' + ('a sua já é Plena.' if any(isinstance(E['gente'][pid].get(c), dict) and E['gente'][pid][c].get('degrau', 0) >= 2 for c in ('classe', 'classe2')) else 'ela começa com a classe (e para enquanto a classe está apagada).')]
    campo, c, f = v
    if not m or m['chave'] != c['chave']: return [f"{_titulo(f)}: ninguém chamou ainda. Quem sabe mais do caminho costuma ouvir falar de quem tem a classe em uma ou duas semanas."]
    if m['elo'] < 3 and c.get('degrau', 0) >= 1 and m['fase'] in ('espera', 'fechado'): m = dict(m, elo=3)      # (o jogador de guerra) a Firmada veio por outro feito: o que ele espera é a escolha (o _chama já faz assim), e não o mestre nem o rival
    luta = de_luta(E['gente'][pid], f); elo = m['elo']; est = lambda n: 'já passou' if elo == 3 > n else 'cumprido' if elo > n or (elo == n and m['fase'] == 'degrau') else 'agora' if elo == n and m['fase'] in CORRE else f"fechado até o Dia {m['abre']}" if elo == n and m['fase'] == 'fechado' else 'ainda não'
    if elo == 3 and c.get('degrau', 0) >= 1 and not m.get('quem') and not m.get('rival'): cedo = 'a Firmada já veio'
    else: cedo = ''
    L = [_titulo(f), f"  1. O MESTRE ({cedo or est(1)}): mostrar trabalho a quem sabe mais, na terra dele. Ele corrige a sua mão" + (f" (+{X.ELO_1_MARCAS} marcas numa habilidade da classe)" if classe._h_suas(E['gente'][pid], c['chave'], f) else '') + '.',
         f"  2. O RIVAL ({'a Firmada já veio' if elo == 3 and not m.get('rival') else est(2)}): {'o duelo a primeiro sangue' if luta else X.PELEJA[m['c'] if m['c'] in X.PELEJA else 'forja'][1].split(':')[0]} com alguém da mesma arte. Vencer é o feito que a Firmada pede.",
         f"  3. A ESCOLHA ({est(3).replace('cumprido', 'cumprida').replace('fechado', 'fechada')}): já Firmada, dois brigam pelo nome da classe e você fica com um; o outro vira inimigo, e a prova é contra ele. Vencer é o feito que a Plena pede."]
    if m['fase'] in ('aberto', 'prova') and not _vivo(E, m['quem' if m['fase'] == 'aberto' else 'contra']): return L + ['  ' + _morto(E, m['quem' if m['fase'] == 'aberto' else 'contra'])]
    if m['fase'] == 'prova':
        k = m['contra']; estado.em_cena(E, k); o = None if m['luta'] else oficio(E, pid, k, m['c'], elo, m.get('partido'))
        L.append(f"  A prova: {diz_prova(E, pid, m, k)}. A sua chance hoje: {duelo.diz_chance(chance(E, pid, m))}" + (f" (2d20 + {o['atributo']} + {o['mais']} da mão" + (f" e de {o['peca']['nome']}" if o['peca'] else '') + f", contra {o['contra']})" if o else '') + '.')
        if o: L.append(f"  Até lá, o que você ganhar conta: cada grau de mão vale {X.MAO_VALE}" + (f", e cada categoria da melhor {X.PECA_DE.get(m['c'], 'peça')} que você fez e leva, {X.PECA_VALE}" if X.PELEJA[m['c'] if m['c'] in X.PELEJA else 'forja'][2] else '') + '.')
    if m['fase'] == 'espera': L.append('  ' + {1: 'Ninguém chamou ainda: quem sabe mais do caminho costuma ouvir falar de quem tem a classe em uma ou duas semanas.', **SOZINHO}[elo])
    if m['fase'] == 'caixa': L.append('  O pedido está na caixa, à espera da sua resposta.')
    if m['fase'] == 'degrau': fal = classe._falta_degrau(E, pid, campo); L.append(f"  O feito está feito. Para a {TC.DEGRAUS[c.get('degrau', 0) + 1]} falta: {'; '.join(fal)}." if fal else '  O feito está feito.')
    return L + ['  ' + x for x in voce(E)]


def so_mestre(E):
    pid = estado.eu(E); m = _m(E, pid) if pid and vale(E) else None
    if not m or m['fase'] not in ('espera', 'fechado'): return []
    return [f"o caminho da classe: o elo {m['elo']} abre no Dia {m['abre']}"]


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 or (a and a[0] not in ('ver', 'mostra', 'prova')): print(__doc__); sys.exit()
    E_ = estado.carrega(); eu_ = estado.eu(E_) or sys.exit('não há personagem vivo')
    if not a or a[0] == 'ver': print('\n'.join(ver(E_, eu_))); sys.exit()
    R_ = mostra(E_, eu_) if a[0] == 'mostra' else prova(E_, eu_)
    P_ = estado.valida(E_)
    if P_: sys.exit('NÃO FOI GRAVADO, o estado ficou torto:\n  ' + '\n  '.join(P_[:8]))
    estado.grava(E_); print('\n'.join(R_))
