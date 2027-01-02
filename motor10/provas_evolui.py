#!/usr/bin/env python3
"""provas_evolui.py: MOTOR 10, AS PROVAS DA TÉCNICA QUE É SÓ DELE (a equipe, a frente EVOLUI: o jeito e a trança).

EV1 O JEITO FAZ O QUE DIZ: toda técnica que pergunta tem dois jeitos diferentes, e cada um muda na luta o número que a frase promete (lido da linha da técnica, sem lista de nomes).
EV2 QUEM NÃO TEM JEITO LUTA A MESMA LUTA: com os ganchos e sem eles, dado por dado.
EV3 O CADERNO DO JEITO: a pergunta abre sozinha no Adepto (duas de cada vez), responde-se pela letra ou por palavras, o turno não fecha por cumprir, e o nome inteiro vai à mesa e às ordens.
EV4 AS RECUSAS DO JEITO: antes do Adepto, a técnica que não ganha, o jeito que não é dela, a segunda vez, o evento errado; a copiada vem sem jeito.
EV5 A VOLTA ATRÁS: uma na vida, com um mestre da técnica no Mestre, 10 blocos; a pergunta abre de novo.
EV6 A GENTE DO MUNDO tem o jeito dela pela semente: sempre o mesmo, os dois aparecem, nada se grava, e sem o marco ninguém tem.
EV7 A ENTRADA NO SAVE: só o marco; a prata é a mesma, o estado inteiro, a segunda vez recusa.
EV8 A TRANÇA FAZ O QUE DIZ: cada par, cada campo da linha dela acontece na luta e está na frase, e a frase não diz nada que a linha não tenha; as duas somadas cabem no teto do porte, e cada grau muda um número.
EV9 A TRANÇA DO COMEÇO AO FIM: três lutas ganhas, a pergunta, o nome do jogador, o treino, as duas somem, ela nasce, sai nas ordens e na mesa.
EV10 AS RECUSAS DA TRANÇA: os pares proibidos, o grau, a classe, a conta por nível; e o que virou trança não volta por porta nenhuma.
EV11 OS NOMES: todo par tem ao menos dois que servem e que a ordem da luta entende; o nome torto do jogador é recusado com o porquê.
EV12 A CÓPIA: quem a leva três vezes numa luta e sai vivo pega o jeito dela, se tem a arma e a vaga, e a usa; o jogador só descobre quando a levar.
EV13 A TRANÇA NO CATÁLOGO: quem a leva é o mundo dela; noutro mundo não existe; o registro torto é apontado.
EV14 A FAIXA DO JEITO (N duelos cada, no Perito): nenhum jeito dá mais de 15 pontos sobre a técnica sem jeito, nem tira.
EV15 A FAIXA DA TRANÇA (HB21; N lutas cada, no Perito): a pequena até +14, a que paga Mana até +25, na cena dela; em média, melhor que a melhor das duas. Quem passa do teto na medida curta é medido de novo, com quatro vezes mais lutas.
EV16 OS TEXTOS: sem travessão, sem buraco, uma linha de mesa no máximo, e só quando há o que fazer.
EV17 PELA LINHA DE COMANDO: tudo de novo como o Mestre o toca, um processo por comando: a luta, a pergunta, a resposta, o `cumpre`, a MESA, o nome dele, o treino, a luta com ela.
EV18 AS QUE NÃO SÃO DE LUTA (a Ameaça Surda, o Penhor, a Paciência, o Benzimento, o Risco do Talho): o número prometido muda onde ele é lido. Só com o catálogo novo; sem ele, elas não perguntam nada.
EV19 A MESA DIZ O NÚMERO DELE: o preço da poupada é o que a luta cobra; o grau que sobe sai com o nome inteiro e com os números que a técnica tem na mão dele.
EV20 A CONFERÊNCIA: o que o conferente quebrou. O apelido com o jeito na ordem; o "ainda não" do jeito; o Eco de Golpe, a aposta, o olho do duelo e o pedido de ensino com a técnica que já virou trança; a volta atrás da
  técnica que só a classe dá; a linha curta das ORDENS; o nome que traz uma ordem dentro; o `ver` durante o treino; esquecer a trança, que avisa antes; e o tiro que fura a armadura na conta do teto.
Uso: python3 provas_evolui.py [N] [so=EV15] [todos]      (N: as lutas de cada linha das EV14 e EV15; sem ele, 200 · todos: a EV15 mede todos os pares, e não a amostra)
"""
import contextlib, copy, io, json, math, re, sys
import tabelas as T, tabelas_mundo as M, tabelas_habilidades as H, tabelas_evolui as V
import estado, luta, habilidade as HB, evolui as EV, turno, agora, arvore, pessoas, magia
import provas_habilidades as PH


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def prata(E): return sum(p.get('moedas') or 0 for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())
def _fim(nome, R): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:6]) if mau else ''), not mau)
def todas(): return [k for k in list(H.ARTES) + list(V.PAR) if not (H.ARTES.get(k) or {}).get('tranca') and EV.par(k)]
def reg(g=2, **k): return dict(dict(grau=g, marcas=H.MARCAS[g], origem='mestre', desde=1, dia_grau=None, feitos=[dict(dia=1, como='a prova')] * max(0, g - 3)), **k)


_M = {}
def mundo(entra=True, *tecs, grau=2):
    """um mundo novo com personagem, sem as técnicas da build (a prova põe as que quer)"""
    if entra not in _M:
        import gera, cria
        E = quieto(gera.mundo, 1)[0]; quieto(cria.nasce, E, 'humano', 2, 'fio', 'Prova')
        if not entra: E['mundo']['oculto'].pop(EV.MARCO, None)      # (o mundo do gerador já nasce com ela: tira-se o marco, para a prova da entrada)
        elif not EV.vale(E): quieto(EV.entrada, E)
        E['turno']['perguntas'] = []; _M[entra] = E
    E = copy.deepcopy(_M[entra]); pid = estado.eu(E); p = E['gente'][pid]; p['habilidades'] = {k: reg(grau) for k in tecs}; p.pop('classe', None); p['moedas'] = 5000; return E, pid
def descansa(E, pid): E['gente'][pid]['corpo'] = {k: 0 for k in E['gente'][pid]['corpo']}; E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid])
def perguntas(E, tipo=None): return [q for q in E['turno']['perguntas'] if q.get('evolui') and (tipo is None or q['evolui']['tipo'] == tipo)]


# ---------- a cena posta à mão: a (com a técnica) e b, um alvo que aguenta tudo ----------
def familia(k):
    ar = H.HABILIDADES[k]['armas']; return next((x for x in ('espada', 'lança', 'martelo', 'arco', 'besta', 'punho') if ar is None or x in ar), ar[0] if ar else 'espada')


def atira(nm, hb=None, fam='arco'):
    """o arqueiro do banco das habilidades; o mesmo, de besta, para a técnica que só ela serve"""
    return PH.arqueiro(nm, hb) if fam != 'besta' else PH.veste(PH.padrao(nm, 50, molde='arqueiro', **({'habilidades': dict(hb)} if hb else {})), arma=('besta', PH.R), arma2=('adaga', PH.R), armadura=('couro', PH.R))


def cena(k, jt=None, gr=3, longe=None, outros=1, nomes=()):
    """(S, a, b): a tem k no grau gr (e o jeito jt); os dois param onde a prova os põe; ninguém age sozinho"""
    fam = familia(k); h = H.ARTES.get(k) or {}; hb = {k: gr}
    a = atira('a', hb, fam) if fam in ('arco', 'besta') else PH.lado('a', hb, 'espada' if fam == 'punho' else fam); b = [PH.lado(f'b{i or ""}', None, 'espada') for i in range(outros)]
    S = luta.nova([a] + [PH.lado(n, None, 'espada') for n in nomes], b, quieto=False, inicio='perto'); f = S['L'][0]; e = next(x for x in S['L'] if x['nome'] == 'b'); S['comecou'] = True; S['r'] = 1
    if jt: f['pendor'] = {k: jt}; f['evolui'] = True
    for x in S['L']: x.update(controla=True, turnos_n=1, _ra=2)
    f['folmax'] = f['fol'] = 40; f['fol'] = 30; f['mana'] = f['mana_max'] = 40; f['mana'] = 30
    for x in S['L']:
        if x['lado'] == 'B': x['pv'] = x['pvmax'] = 100000; x['reac'] = 0
    f['x'] = 0; d = longe if longe is not None else (3 if fam in ('arco', 'besta') else 1)
    for x in S['L']:
        if x['lado'] == 'B': x['x'] = d
    if h.get('so_em'): _poe_estado(S, f, e, h)
    if h.get('escudo') and not f.get('escudo'): f['escudo'] = PH.luta.ficha(PH.lado('z', None, 'espada'))['escudo']
    if fam == 'punho': f['sem_arma'] = True
    return S, f, e


def _poe_estado(S, f, e, h):
    """a técnica que só vai em quem está de um jeito (as da leva nova): põe o alvo de todos os jeitos que a luta conhece"""
    e['chao'] = True; e['aberto'] = S['r'] + 9; e['atordoado'] = max(e['atordoado'], 1); e['abalado'] = True; e.setdefault('est', {})['preso'] = 2; luta._filete(S, e, 5, 3, 'prova'); f['agressor'] = e['nome']
    if 'folego' in h['so_em']: e['fol'] = 0


@contextlib.contextmanager
def anota():
    """grava as chamadas que a luta faz aos efeitos: filete, carga, deslizar, tranco, a jogada e o dano do lance"""
    R = dict(filete=[], carga=[], desliza=[], tranco=[], jogada=[], dano=[]); velho = {}
    def troca(mod, nome, chave, pega):
        f0 = getattr(mod, nome); velho[(mod, nome)] = f0
        def novo(*a, **k): r = f0(*a, **k); R[chave].append(pega(a, k, r)); return r
        setattr(mod, nome, novo)
    troca(luta, '_filete', 'filete', lambda a, k, r: (a[1]['nome'], a[2], a[3], a[4])); troca(luta, '_carga', 'carga', lambda a, k, r: (a[1]['nome'], a[3], a[4]))
    troca(HB, '_desliza', 'desliza', lambda a, k, r: (a[1]['nome'], a[3], r)); troca(HB, '_tranco', 'tranco', lambda a, k, r: a[2]['nome']); troca(magia, 'jogada', 'jogada', lambda a, k, r: a[0]); troca(magia, '_dano', 'dano', lambda a, k, r: r)
    try: yield R
    finally:
        for (mod, nome), f0 in velho.items(): setattr(mod, nome, f0)


def faz(k, jt=None, seed=1, usos=0, **kw):
    """a técnica sai uma vez (sem o acaso de ela não sair): (S, a, b, o que a luta anotou, o PV que b perdeu). `usos`: quantas vezes o Tranco dela já saiu nesta luta"""
    S, f, e = cena(k, jt, **kw); f['usos'][k] = usos; luta.semente(seed); h = H.ARTES.get(k); w = luta.arma_de(S, f); f['decl_ok'] = True
    with anota() as R:
        if h and h['g'].get('ponta'):
            HB.arte_faz(S, f, k); alc = max(1, w['alcance']); e['x'] = f['x'] + alc; HB.na_ponta(S, e, e['x'] + 1)
        elif h: HB.arte_faz(S, f, k, None if h['alvo'] in ('si', 'casa', 'colados', 'volta') else 'b', e['x'] if h['alvo'] == 'casa' else None)
        elif k == 'mira_firme': HB.faz(S, f, ('hab', k, None)); f['mirou'] = f.get('fechou'); f['mirada'] = f['mira']; luta.golpe(S, f, e, w)
        elif k == 'varrida': f['varrida'] = 'sempre'; luta.golpe(S, f, e, w)
        elif k in H.DECLARADAS: f['decl'] = dict(k=k, alvo='b', sempre=True); luta.golpe(S, f, e, w)
        elif k == 'golpe_voto': f['voto_ordem'] = 'sempre'; luta.golpe(S, f, e, w)
        else: HB.faz(S, f, ('hab', k, None))
    return S, f, e, R, 100000 - e['pv']


def acerta(k, jt=None, quer=lambda x: x[4] > 0, **kw):
    """a primeira semente em que ela pega (a mesma para com e sem o jeito, se o jeito não mexe no acerto)"""
    for s in range(1, 80):
        x = faz(k, jt, seed=s, **kw)
        if quer(x): return s, x
    raise AssertionError(f'{k}: em 80 sementes não pegou')


def ev1():
    R = {}
    for k in todas():
        a, b = EV.par(k); n = HB.nome(k); R[f'{n}: dois jeitos diferentes'] = a != b and a in V.JEITO and b in V.JEITO and EV.frase(k, a) != EV.frase(k, b)
        for j in (a, b): R[f'{n}, {j}'] = _cumpre(k, j); R[f'{n}, {j}: a frase diz o número'] = _numero(k, j)
    R[f'são {len(todas())} técnicas'] = len(todas()) >= 30
    return _fim('EV1 O JEITO FAZ O QUE DIZ', R)


def _numero(k, j):
    """a frase traz o número da tabela (mudar um sem mudar o outro faria a frase mentir)"""
    t = EV.frase(k, j); x = V.NUMERO.get((k, j, 'dano')) or V.NUMERO.get((k, j, 'mana')) or V.NUMERO.get((k, j, 'cd')) or V.NUMERO.get((k, j, 'acerto'))
    if j == 'seguido': return f'devolve {V.SEGUIDO} de fôlego' in t
    if j == 'fechado': return f'+{V.FECHADO} na Defesa' in t
    if j == 'poupado': return f'custa {x[1] if x else V.POUPADO} de Mana a menos' in t
    if j == 'cheio': return f'{100 * x[1]:.0f}% a mais de dano' in t if x else f'+{V.CHEIO[0]} no acerto' in t and ('dano' in t) == (EV._caso(k) != 'sem dado') and (EV._caso(k) == 'sem dado' or f'{100 * V.CHEIO[1]:.0f}% a mais de dano' in t)
    if EV._caso(k) == 'defesa': return f'{V.FUNDO_DEFESA} a mais de Defesa' in t
    return f'{x[1]} a mais' in t if x else 'metade a mais' in t and V.FUNDO == V.ESTANCA_FUNDO == 1.5


def _cumpre(k, j):
    """o número que a frase do jeito promete, conferido na luta (com e sem ele, a mesma semente)"""
    h = H.ARTES.get(k); caso = EV._caso(k); gd = (h or H.HABILIDADES[k])['g']; dois = dict(outros=2) if k == 'varrida' else {}
    if k == 'estanca':
        out = []
        for jt in (None, j):
            S, f, e = cena(k, jt); f['pv'] = int(f['pvmax'] * .3); p0, f0 = f['pv'], f['fol']; HB.ata(S, f); out.append((f['pv'] - p0, f['fol'] - f0))
        return abs(out[1][0] / out[0][0] - V.ESTANCA_FUNDO) < .08 if j == 'fundo' else out[1][1] - out[0][1] == V.SEGUIDO
    if k == 'sopro_volta':
        out = []
        for jt in (None, j):
            S, f, e = cena(k, jt, nomes=('c',)); c = luta.por_nome(S, 'c'); c.update(estado='caido', pv=0, x=f['x']); HB.faz(S, f, ('hab', k, 'c')); out.append((c['pv'], HB.defesa_mais(S, f), HB.defesa_mais(S, c)))
        return abs(out[1][0] / out[0][0] - 1.5) < .08 if j == 'fundo' else [out[1][i] - out[0][i] for i in (1, 2)] == [V.FECHADO] * 2
    if (k, j) == ('mira_firme', 'fundo'):
        fs = [faz(k, jt)[1] for jt in (None, j)]; return fs[1]['mirada'] - fs[0]['mirada'] == 2 and not any(f['mira'] for f in fs)      # (o tiro gasta a mira, e leva o que ela guardou)
    if (k, j) == ('brado', 'fundo'): return [faz(k, x)[2]['medo_fontes']['brado:a'] for x in (j, None)] == [HB.H.num(k, 'cd', 3) + 2, HB.H.num(k, 'cd', 3)]
    if k == 'golpe_voto':
        fs = [cena(k, x)[1] for x in (None, j)]; c = 'dano' if j == 'cheio' else 'mana'; v0, v1 = (HB.n(f, k, c) for f in fs); return abs(v1 - v0 - .15) < 1e-9 if j == 'cheio' else v1 == max(1, v0 - 1) < v0
    if j == 'fechado':
        S, f, e, *_ = faz(k, j, **dois); return (f.get('mirou') if k == 'mira_firme' else HB.defesa_mais(S, f)) == V.FECHADO
    if j == 'poupado': S, f, e = cena(k, j); w = luta.arma_de(S, f); a = HB._arte_custo(S, f, k, w); f['pendor'] = {}; b = HB._arte_custo(S, f, k, w); return a[1] == max(1, b[1] - V.POUPADO) < b[1]
    if j == 'cheio':
        x = [faz(k, jt, seed=3, longe=2 if caso == 'sem dado' else None)[3] for jt in (None, j)]
        if not x[0]['jogada'] or x[1]['jogada'][0] - x[0]['jogada'][0] != V.CHEIO[0]: return False
        if 'dado' not in gd: return True
        s, a = acerta(k, None, lambda y: y[3]['dano']); b = faz(k, j, seed=s); return b[3]['dano'][0] / a[3]['dano'][0] > 1 + V.CHEIO[1] - .1      # (o mesmo dado: 15% a mais, e o que o arredondar tira)
    if j == 'seguido':
        if caso == 'defesa':
            out = []
            for jt in (None, j):
                S, f, e = cena(k, jt); HB.arte_faz(S, f, k); f['turnos_n'] = 2; f0 = f['fol']; HB.comeco(S, f); out.append(f['fol'] - f0)
            return out == [0, V.SEGUIDO]
        if k == 'ferro_brasa': return faz(k, j)[1]['fol'] - faz(k)[1]['fol'] == V.SEGUIDO
        s, a = acerta(k, None, (lambda y: any('a varrida' in t for t in y[0]['log']) and y[0]['L'][2]['pv'] < 100000) if k == 'varrida' else (lambda y: y[4] > 0), **dois); b = faz(k, j, seed=s, **dois); return b[1]['fol'] - a[1]['fol'] == V.SEGUIDO
    if caso == 'defesa': return faz(k, j)[1]['pele_f'] == min(8, faz(k)[1]['pele_f'] + V.FUNDO_DEFESA)
    quer = lambda y: y[4] > 0 and (y[3]['filete'] or y[3]['carga'] or 'cega' in gd); s, a = acerta(k, None, quer); b = faz(k, j, seed=s); ok = []      # fundo
    if any(c in gd for c in ('queima', 'sangra', 'filete')): ok += [len(a[3]['filete']) == len(b[3]['filete']) > 0 and all(1.3 <= y[1] / x[1] <= 1.7 or y[1] - x[1] == 1 for x, y in zip(a[3]['filete'], b[3]['filete']) if x[3] != 'ferida')]
    if any(c in gd for c in ('pernas', 'cabeca', 'carga')): ok += [any(y[2] == math.ceil(x[2] * V.FUNDO) for x, y in zip(a[3]['carga'], b[3]['carga']))]
    if 'cega' in gd: ok += [EV._g_fundo(k)['cega'][3][0] == EV.mais(gd['cega'][3][0], V.FUNDO)]
    return bool(ok) and all(ok)


def _retrato(S): return json.dumps([S['fim'], S['r']] + [[f['nome'], f['estado'], f['pv'], f['fol'], f['x'], f.get('mana'), f['feridas'], f['filetes'], sorted((f.get('hab_usos') or {}).items())] for f in S['L']], default=str)


def ev2():
    """as mesmas lutas com os ganchos (as funções embrulhadas) e sem eles (as de dentro)"""
    R = {}; dif = []; n = 0; velho = {k: getattr(HB, k) for k in EV.NA}; ks = todas()
    try:
        for i in range(60):
            k = ks[i % len(ks)]; k2 = ks[(i * 7 + 3) % len(ks)]; fam = familia(k); mk = lambda nm, hb: PH.arqueiro(nm, hb) if fam in ('arco', 'besta') else PH.lado(nm, hb, 'espada' if fam == 'punho' else fam); r = []
            for sem in (False, True):
                for nm, f0 in velho.items(): setattr(HB, nm, f0.__wrapped__ if sem else f0)
                luta.semente(900 + i); S = luta.nova([mk('a', {k: 3, k2: 2})], [mk('b', {k2: 3} if i % 2 else None)], quieto=True, inicio='longe' if i % 3 == 0 else 'perto'); luta.corre(S); r.append(_retrato(S))
            n += 1; dif += [k] if r[0] != r[1] else []
    finally:
        for nm, f0 in velho.items(): setattr(HB, nm, f0)
    R[f'{n} lutas sem jeito, dado por dado ({len(dif)} diferentes)'] = not dif and n == 60; R['todos os ganchos têm a função de dentro'] = all(hasattr(f0, '__wrapped__') for f0 in velho.values())
    return _fim('EV2 QUEM NÃO TEM JEITO LUTA A MESMA LUTA', R)


def _na_luta(E, pid, dist='perto'):
    """o personagem na luta, parado à espera da ordem: (S, ele, o outro)"""
    o = next(q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and q != pid and (x.get('maestria') or {}).get('espada'))
    S = luta.nova([dict(estado.lutador(E, pid), controla=True)], [estado.lutador(E, o)], inicio=dist, quieto=True); S['comecou'] = True; f = next(x for x in S['L'] if x.get('id') == pid); e = next(x for x in S['L'] if x is not f); f['x'] = 0; e['x'] = 1; return S, f, e


def ev3():
    R = {}; E, pid = mundo(True, 'corte_brasa', 'passo_fantasma', 'corte_fundo'); ks = ['corte_brasa', 'passo_fantasma', 'corte_fundo']
    L = quieto(HB.sobe, E, pid); qs = perguntas(E); R['abrem duas de cada vez, na ordem em que ele as aprendeu'] = [q['evolui']['k'] for q in qs] == ks[:2] and len(L) == 2; R['de novo, não repete'] = not quieto(HB.sobe, E, pid)
    R['a pergunta diz o que cada jeito faz e que é para a vida'] = all('vida toda' in q['texto'] and len(q['opcoes']) == 2 and all(len(o) > 20 for o in q['opcoes'].values()) for q in qs)
    t = quieto(turno.responde, E, f"{qs[0]['n']}a.{qs[1]['n']}b"); R['responder lembra o comando'] = 'evolui.py cumpre' in t; R['o turno não fecha por cumprir'] = 'evolui.py cumpre' in ' '.join(EV.recusa_fecha(E)) and 'evolui.py cumpre' in (recusa(turno.fecha, E, 'nada') or '')
    t = quieto(EV.cumpre, E); hb = E['gente'][pid]['habilidades']; R['cumpre grava os dois'] = (hb['corte_brasa'].get('pendor'), hb['passo_fantasma'].get('pendor')) == EV.par('corte_brasa')[:1] + EV.par('passo_fantasma')[1:]
    R['e diz o nome inteiro'] = 'O CORTE DE BRASA, FUNDO' in t; R['a que esperava abre na vez dela'] = [q['evolui']['k'] for q in perguntas(E)] == ks[2:]; R['a segunda vez não há o que cumprir'] = 'não há escolha' in (recusa(EV.cumpre, E) or '')
    q = perguntas(E)[0]; quieto(turno.livre, E, q['n'], 'quero o fundo, que sangra mais'); quieto(EV.cumpre, E); R['a resposta em palavras vale'] = E['gente'][pid]['habilidades']['corte_fundo'].get('pendor') == 'fundo'; R['não sobra pergunta'] = not perguntas(E)
    m = ' '.join(HB.voce(E)); R['a mesa mostra o nome inteiro'] = '**O Corte de Brasa, fundo**' in m and '**O Passo Fantasma, fechado**' in m
    E['gente'][pid]['mana'] = 9; S, f, e = _na_luta(E, pid); ops = {o['k']: o for o in agora.opcoes(S, f) if o.get('k')}; R['as ordens de agora mostram o nome inteiro e o que o jeito faz'] = ops['corte_brasa']['nome'].endswith('Corte de Brasa, fundo') and 'metade a mais' in ops['corte_brasa']['faz']
    R['a ordem com o nome inteiro é entendida'] = recusa(luta.ordem, S, f"{f['nome']}: fazer corte de brasa, fundo em {e['nome']}") is None and S['ordens'][f['nome']]['hab'] == 'corte_brasa'
    luta.semente(5); S['quieto'] = False; f['turnos_n'] = 1; f['_ra'] = 2; HB.arte_faz(S, f, 'corte_brasa', e['nome']); R['a luta o chama pelo nome inteiro'] = any('orte de Brasa, fundo' in x for x in S['log'])
    E, pid = mundo(True, 'corte_brasa'); quieto(HB.sobe, E, pid); q = perguntas(E)[0]; quieto(turno.livre, E, q['n'], 'tanto faz'); R['a resposta que não diz qual é apontada'] = 'evolui.py pendor corte_brasa a' in (recusa(EV.cumpre, E) or '')
    E['gente'][pid]['habilidades'].pop('corte_brasa'); E['turno']['respondidas'] = []; E, pid = mundo(True, 'corte_brasa'); quieto(HB.sobe, E, pid); E['gente'][pid]['habilidades'].pop('corte_brasa'); EV.no_fecho(E); R['a técnica esquecida leva a pergunta com ela'] = not perguntas(E)
    for como in ('esquecida', 'morto'):                     # entre a resposta e o comando, ela se vai: o turno não fica preso
        E, pid = mundo(True, 'corte_brasa'); quieto(HB.sobe, E, pid); quieto(turno.responde, E, f"{perguntas(E)[0]['n']}a"); (E['gente'][pid]['habilidades'].pop('corte_brasa') if como == 'esquecida' else E['gente'][pid].update(estado='morto')); t = quieto(EV.cumpre, E)
        R[f'{como} depois de responder: cumpre diz e solta o turno'] = 'já não há o que escolher' in t and not EV.recusa_fecha(E)
    E, pid = mundo(True, 'corte_brasa'); quieto(EV.no_fecho, E); R['a que subiu por outro caminho pergunta no fim do turno'] = len(perguntas(E)) == 1; R['o estado inteiro'] = not estado.valida(E)
    return _fim('EV3 O CADERNO DO JEITO', R)


def ev4():
    R = {}; E, pid = mundo(True, 'corte_brasa', 'riposta'); p = E['gente'][pid]; p['habilidades']['ciclone'] = reg(1)
    R['antes do Adepto não'] = 'ainda não chegou ao Adepto' in (recusa(EV.escolhe, E, pid, 'ciclone', 'a') or ''); R['a passiva e a reação não ganham'] = 'não ganha jeito' in (recusa(EV.escolhe, E, pid, 'riposta', 'a') or ''); R['a que ele não tem'] = 'não tem' in (recusa(EV.escolhe, E, pid, 'arco_aco', 'a') or '')
    R['o jeito que não é dela'] = 'a) fundo' in (recusa(EV.escolhe, E, pid, 'corte_brasa', 'cheio') or ''); quieto(EV.escolhe, E, pid, 'corte_brasa', 'b'); R['uma vez só'] = 'para a vida toda' in (recusa(EV.escolhe, E, pid, 'corte_brasa', 'a') or '')
    ap = lambda tipo, ef: recusa(estado.aplica, E, tipo, [ef], onde=p['lugar'], quem=[pid], texto='prova'); R['o evento errado'] = 'só entra em evento' in (ap('viagem', ['pessoa', pid, 'hab.corte_brasa', 'pendor', 'fundo']) or ap('luta', ['pessoa', pid, 'hab.corte_brasa', 'pendor', 'fundo']) or '')
    R['desfazer sem mestre'] = 'volta atrás' in (ap('habilidade', ['pessoa', pid, 'hab.corte_brasa', 'pendor', None]) or ''); quieto(estado.aplica, E, 'habilidade', [['pessoa', pid, 'habilidade', 'aprende', dict(chave='passo_fantasma', origem='copia')]], onde=p['lugar'], quem=[pid], texto='prova')
    R['a copiada vem sem jeito'] = 'pendor' not in E['gente'][pid]['habilidades']['passo_fantasma']; E2 = copy.deepcopy(E); E2['gente'][pid]['habilidades']['corte_brasa']['pendor'] = 'cheio'; R['o jeito torto no registro é apontado'] = any('o jeito é' in x for x in estado.valida(E2))
    R['a técnica nova de amanhã já tem par'] = all(EV.par(k) for k, h in H.ARTES.items() if not h.get('gesto') and not h.get('tranca') and h['g'] and not (h['alvo'] == 'si' and not h['g'].get('ponta') and 'defesa' not in h['g']))
    R['só pergunta o que tem quem faça'] = not any(EV.par(k) for k in H.HABILIDADES if k not in H.ARTES and k not in V.PAR and k not in V.VIDA); R['o estado inteiro'] = not estado.valida(E); return _fim('EV4 AS RECUSAS DO JEITO', R)


def ev5():
    R = {}; E, pid = mundo(True, 'corte_brasa'); p = E['gente'][pid]; quieto(EV.escolhe, E, pid, 'corte_brasa', 'a')
    m = next(q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and q != pid and x.get('lugar') == p['lugar'] and not estado.fora(E, q) and (x.get('maestria') or {}).get('espada'))
    E['gente'][m].setdefault('habilidades', {})['corte_brasa'] = reg(3); E['gente'][m]['maestria']['espada'] = max(T.MAESTRIAS); E['gente'][m]['talento'] = None
    R['o mestre tem de ter a técnica no Mestre'] = 'só um mestre dela' in (recusa(EV.volta, E, pid, 'corte_brasa', m) or ''); E['gente'][m]['habilidades']['corte_brasa'] = reg(4); m0 = prata(E); blocos = 0
    for _ in range(12):
        descansa(E, pid); descansa(E, m); E['gente'][m].setdefault('marca', {})['jornada'] = 0; t = quieto(EV.volta, E, pid, 'corte_brasa', m)
        if 'se desfez' in t: break
        R['a mesa lembra o treino pela metade, numa linha'] = len(EV.voce(E)) == 1 and 'evolui.py volta corte_brasa' in EV.voce(E)[0]
    hb = E['gente'][pid]['habilidades']['corte_brasa']; R['no décimo bloco o jeito se desfaz'] = 'se desfez' in t and '10 de 10' in t and 'pendor' not in hb; R['e a pergunta abre de novo'] = [q['evolui']['k'] for q in perguntas(E)] == ['corte_brasa']; R['a prata é a mesma no mundo'] = prata(E) == m0
    quieto(EV.escolhe, E, pid, 'corte_brasa', 'b'); R['não há segunda volta'] = 'não há segunda' in (recusa(EV.volta, E, pid, 'corte_brasa', m) or ''); R['o estado inteiro'] = not estado.valida(E); return _fim('EV5 A VOLTA ATRÁS', R)


def ev6():
    R = {}; E, pid = mundo(True); com = {}; antes = json.dumps(E['gente'], sort_keys=True, default=str)
    for q, p in E['gente'].items():
        if q == pid or p.get('estado') != 'vivo': continue
        d = estado.lutador(E, q); com.update({(q, k): j for k, j in (d.get('pendor') or {}).items()})
    tem = [(q, k) for q, p in E['gente'].items() if q != pid and p.get('estado') == 'vivo' for k, r in (p.get('habilidades') or {}).items() if HB.grau_de(r) >= V.GRAU and EV.par(k) and k not in V.VIDA]
    R[f'as {len(tem)} técnicas do Adepto que a gente do mundo tem levam jeito'] = set(com) == set(tem) and len(tem) > 0; R['sempre o mesmo'] = all(EV.da_gente(E, q, k) == j for (q, k), j in com.items()); R['nada se grava'] = json.dumps(E['gente'], sort_keys=True, default=str) == antes
    x = [EV.da_gente(E, f'p{i}', 'corte_brasa') for i in range(40)]; R[f"os dois jeitos aparecem ({x.count('fundo')} e {x.count('seguido')})"] = min(x.count('fundo'), x.count('seguido')) >= 8
    q, k = tem[0]; F = pessoas.ficha(estado.lutador(E, q)); R['o jeito chega à ficha da luta'] = k not in (F.get('hab') or {}) or F['pendor'].get(k) == com[(q, k)]; R['a ficha que vai à mesa não conta o que não se sabe'] = not estado.lutador(E, q, visivel=True).get('pendor')
    E['mundo']['oculto'].pop(EV.MARCO); R['sem o marco, ninguém tem'] = not any(estado.lutador(E, q).get('pendor') for q, _ in tem); return _fim('EV6 A GENTE DO MUNDO', R)


def ev7():
    E, pid = mundo(False, 'corte_brasa'); m0 = prata(E); R = {'sem o marco, nada se pergunta': not quieto(HB.sobe, E, pid) and not quieto(EV.no_fecho, E) and not perguntas(E)}
    R['nem se grava jeito que a luta não leria'] = 'ainda não entrou' in (recusa(EV.escolhe, E, pid, 'corte_brasa', 'a') or '') and not E['gente'][pid]['habilidades']['corte_brasa'].get('pendor')
    S = dict(fim='A', dureza=dict(A=3)); E['gente'][pid]['habilidades']['passo_fantasma'] = reg(2); R['nem conta quem anda junto'] = not EV._conta_par(E, S, dict(lado='A', estado='pe', hab_usos=dict(corte_brasa=1, passo_fantasma=1)), pid)
    quieto(EV.entrada, E); R['a prata é a mesma'] = prata(E) == m0; R['o estado inteiro'] = not estado.valida(E); R['a segunda vez recusa'] = 'não roda duas vezes' in (recusa(EV.entrada, E) or ''); R['e passa a perguntar'] = bool(quieto(HB.sobe, E, pid)); import etapa310
    R['a frente está na lista da entrada'] = 'evolui' in etapa310.FRENTES; return _fim('EV7 A ENTRADA NO SAVE', R)


# ---------- a trança ----------
@contextlib.contextmanager
def tranca(a, b, nome='o Teste da Prova', pid='x'):
    ch = EV.chave_de(a, b, pid); EV.poe(ch, nome, sorted((a, b)))
    try: yield ch, H.ARTES[ch]
    finally: EV.tira(ch)


DIZ = dict(queima='queima', sangra='sangra', pernas='desequilibra', cabeca='tonto', puxa='puxa', afasta='para trás', cega='do acerto dele', quebra='armadura', prende='prende|prega', tranco='tira o turno', recua='depois recua', anda='antes recua', defesa='na Defesa',
           planta='só parado', acerto='no acerto', dano='de dano', alvos='', golpes='', dado='', ponta='chegar|chega', segura='', turno='', derruba='', tonteia='')      # o que a frase tem de dizer de cada campo ('' é a forma do golpe, que a frase de leigo já conta)


def _acontece(k, h, c):
    """o campo c da linha acontece na luta? (a primeira semente em que se vê; 80 tentativas)"""
    v = h['g'][c][3]; tiro = familia(k) in H.TIRO; longe = 2 if c == 'puxa' else 1 if c == 'anda' else None
    def viu(x):
        S, f, e, R, dano = x
        if c in ('queima', 'sangra'): fs = [y for y in R['filete'] if y[2] == v[1] and y[1] >= 1 and (y[3] == 'fogo' if c == 'queima' else y[3].startswith('arte:'))]; return bool(fs) and all(any(x[:3] == list(y[1:]) for x in e['filetes']) for y in fs if y[0] == 'b')      # (chegou ao alvo, e ficou nele)
        if c in ('pernas', 'cabeca'): return any(y[1:] == (c, v) for y in R['carga']) and bool(e['barra'][c] or e['calejo_f'][c])
        if c == 'tranco': return bool(R['tranco']) and e['perde_turno']
        if c in ('puxa', 'afasta'): return any(y[0] == 'b' and y[2] >= 1 and (c == 'puxa' or y[1] == v) for y in R['desliza'])
        if c == 'recua': return any(y[0] == 'a' and y[1] == v and y[2] >= 1 for y in R['desliza'])
        if c == 'anda': return f['x'] < 0
        if c == 'defesa': return f.get('pele_f') == v and HB.defesa_mais(S, f) == v
        if c == 'planta': return f.get('plantado') == 1
        if c == 'prende': return (e.get('est') or {}).get('preso', 0) >= v
        if c == 'cega': return bool(e.get('areia'))
        return True
    if c == 'afasta' and h['g'].get('tranco'):              # com o Tranco dentro: quem perde o turno cai onde está; depois dos Trancos da luta, ela empurra
        for s in range(1, 80):
            S, f, e, R, dano = faz(k, seed=s)
            if R['tranco'] and (R['desliza'] or not e['perde_turno']): return False
        return any(viu(faz(k, seed=s, usos=h['g']['tranco'][3])) for s in range(1, 80))
    return any(viu(faz(k, seed=s, longe=longe)) for s in range(1, 60 if tiro else 80))


def ev8():
    R = {}; ps = EV.pares()
    for a, b in ps:
        with tranca(a, b) as (k, h):
            g = h['g']; t = EV.faz_diz(k, 3); mal = [c for c in g if any(g[c]) and not _acontece(k, h, c)]
            if h['porte'] == 'grande' and set(('queima', 'sangra', 'pernas', 'cabeca', 'puxa', 'afasta')) & set(g) and 'dado' not in g: mal.append('efeito sem dano')
            dela = EV._pai(EV._papeis(a, b)[0])['g'] if h['porte'] == 'grande' else {}
            cala = [c for c in g if DIZ.get(c, 'x') and not (c in dela and dela[c][3] == g[c][3] and c in V.JA_DIZ and re.search(V.JA_DIZ[c], t.split(';')[0])) and g[c][3] not in (0, 1.0) and not re.search(DIZ.get(c, 'um campo que a frase não conhece') if c != 'dano' or h['porte'] == 'pequena' else '', t)]
            sobra = [c for c, d in DIZ.items() if d and c not in g and c != 'ponta' and re.search(d, re.sub(r'só em quem [^,)]*(, [^,)+]*)* ou [^,)]*', '', t.split(';', 1)[-1] if h['porte'] == 'grande' else t))]
            duas = [x for x in ('sangra', 'queima', 'puxa', 'prende', 'só em quem', 'depois recua') if len(re.findall(rf'\b{x}\b', t)) > 1]; R[f'{a}+{b}: a frase não diz a mesma coisa duas vezes' + (f' ({duas})' if duas else '')] = not duas
            S, f, e = cena(k); w = luta.arma_de(S, f); fo, mn = HB._arte_custo(S, f, k, w); pg = (mn == h['mana'] and not fo) if h['porte'] == 'grande' else fo == h['folego'] + (w['folego'] if h['alvo'] != 'si' else 0)
            R[f'{a}+{b}' + (f': não acontece {mal}' if mal else '') + (f': a frase cala {cala}' if cala else '') + (f': a frase promete {sobra}' if sobra else '') + ('' if pg else ': o preço')] = not mal and not cala and not sobra and pg
            z = (0,) * 6; forma, posta = (EV._pai(x) for x in EV._papeis(a, b)); gf, gp = forma['g'], posta['g']; bom = [max(x) for x in zip(gf.get('acerto', z), gp.get('acerto', z))]; vale = lambda v: abs(v[0]) * v[1] if isinstance(v, (tuple, list)) else abs(v)
            if EV._reparte(forma) or forma['porte'] == 'pequena' and gf.get('ponta'): bom = [q + math.ceil((x - q) / 2) for q, x in zip(gf.get('acerto', z), bom)]      # (nela, o acerto a mais da outra vale a metade)
            R[f'{a}+{b}: o dano no teto'] = max(g.get('dano', (1,))) <= max(V.TRANCA_DANO, *(max(EV._pai(x)['g'].get('dano', (1,))) for x in (a, b) if EV._muitos(EV._pai(x))), 0)
            piso = [min(x, y) if h['porte'] == 'grande' or gf.get('ponta') or gf.get('alvos') else min(y, 0) for x, y in zip(gf.get('acerto', z), bom)]; perto = lambda n, m: all(v[n] == v[m] for v in g.values())
            R[f'{a}+{b}: o acerto vai até o melhor das duas'] = all(p <= x <= m for p, x, m in zip(piso, g['acerto'], bom)); R[f'{a}+{b}: cada grau muda um número'] = not any(perto(n, n - 1) and (n > V.TRANCA_GRAU or g['acerto'][n - 1] > piso[n - 1]) for n in range(1, 6))
            R[f'{a}+{b}: o acerto e o dano não caem quando o grau sobe'] = all(v[n] >= v[n - 1] or (c == 'acerto' and v[n] in (piso[n], bom[n])) for c, v in g.items() if c in ('acerto', 'dano') for n in range(1, 6))
            if h['alvo'] == 'linha': continue
            teto = [EV._forca({c: v[n] for c, v in gf.items()}, h['porte']) + V.TETO_AREA[h['porte']] for n in range(6)] if h['alvo'] in V.AREA else V.TETO['miuda' if 0 < h.get('mana', 0) <= V.MIUDA else h['porte']]
            teto = [t + V.TETO_SO_EM * bool(h.get('so_em') and h['porte'] == 'pequena') for t in teto]; mao = EV._mao(h['porte'], g, H.HABILIDADES[k]['armas'])
            dela = [c for c in V.CARREGA if c in g and c not in gf]; meia = .5 * (V.AREA_FOGO if EV._reparte(forma) else 1)
            R[f'{a}+{b}: o que a outra põe fica ao menos pela metade'] = all(vale(g[c][n]) >= meia * vale(gp[c][n]) - .11 for c in dela for n in range(6))
            R[f'{a}+{b}: as duas somadas cabem na faixa do porte'] = all(EV._forca({c: v[n] for c, v in g.items()}, h['porte'], mao) <= teto[n] + 1e-9 or (g['acerto'][n] == piso[n] and g.get('dano', z)[n] <= .82) for n in range(6))      # (ou já encolheu tudo o que podia: a EV15 mede)
    R[f'são {len(ps)} pares'] = len(ps) >= 30; return _fim('EV8 A TRANÇA FAZ O QUE DIZ', R)


def _ganha(E, pid, usos, vezes=1, dureza=3, fim='A'):
    """as lutas ganhas em que estas técnicas saíram, pelo caminho de sempre (habilidade.volta e o evento da luta)"""
    out = []
    for _ in range(vezes):
        S = dict(L=[], fim=fim, dureza=dict(A=dureza, B=3), r=3, usadas=[]); f = dict(lado='A', estado='pe', hab={}, hab_usos=dict(usos), nome='Prova', id=pid); S['L'] = [f]; ef = [x for x in HB.volta(E, S, f, pid) if x[2].startswith('marca.')]
        if ef: quieto(estado.aplica, E, 'luta', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto='luta da prova')
        out += [t for _, t in S.get('hab_mesa') or []]
    return out


def ev9():
    R = {}; E, pid = mundo(True, 'corte_brasa', 'passo_fantasma', 'riposta'); p = E['gente'][pid]; us = dict(corte_brasa=2, passo_fantasma=1); p['habilidades']['corte_brasa'].update(marcas=H.MARCAS[2] + 9, pendor='fundo'); p['habilidades']['passo_fantasma'].update(reg(3), pendor='seguido')
    L = _ganha(E, pid, us, 2); R['a mesa conta as lutas'] = len(L) == 2 and '1 de 3' in L[0] and '2 de 3' in L[1]; quieto(HB.sobe, E, pid); R['com duas, ainda não'] = not perguntas(E, 'tranca')
    _ganha(E, pid, us, 3, dureza=1); _ganha(E, pid, us, 3, fim='B'); _ganha(E, pid, dict(corte_brasa=3), 3); R['a luta fácil, a perdida e a de uma só não contam'] = E['gente'][pid]['marca']['pares'] == {'corte_brasa+passo_fantasma': 2}
    _ganha(E, pid, us); quieto(HB.sobe, E, pid); q = (perguntas(E, 'tranca') or [None])[0]; R['na terceira, a pergunta abre'] = bool(q) and len(q['opcoes']) == 3 and q['opcoes']['c'] == 'ainda não'
    R['ela diz o que faz, o preço e que é para a vida'] = all(x in q['texto'] for x in ('queima 35%', 'recua 3 casas', '1 de fôlego', '10 blocos', 'somem, com o jeito que têm', 'sobra uma vaga')); R['e oferece dois nomes'] = q['opcoes']['a'] != q['opcoes']['b'] and all(x.startswith('TRANÇAR: ') for x in (q['opcoes']['a'], q['opcoes']['b']))
    E1 = copy.deepcopy(E); quieto(turno.responde, E1, f"{q['n']}a"); quieto(EV.cumpre, E1); R['a letra dá o nome do motor'] = E1['gente'][pid]['marca']['tranca']['nome'] == q['opcoes']['a'].split(': ')[1]
    E2 = copy.deepcopy(E); quieto(turno.responde, E2, f"{q['n']}c"); t = quieto(EV.cumpre, E2); quieto(HB.sobe, E2, pid); R['"ainda não" guarda as duas'] = 'seguem cada um por si' in t and not perguntas(E2, 'tranca') and 'corte_brasa' in E2['gente'][pid]['habilidades']
    _ganha(E2, pid, us, V.TRANCA_DE_NOVO - 1); quieto(HB.sobe, E2, pid); cedo = not perguntas(E2, 'tranca'); _ganha(E2, pid, us); quieto(HB.sobe, E2, pid); R['e a pergunta volta depois de mais cinco'] = cedo and len(perguntas(E2, 'tranca')) == 1; E2['turno']['perguntas'] = []; R['ou quando ele pede'] = 'pergunta' in quieto(EV.pede_tranca, E2, pid, 'passo fantasma', 'corte de brasa')
    E4 = copy.deepcopy(E); quieto(turno.responde, E4, f"{q['n']}a"); E4['gente'][pid]['habilidades'].pop('passo_fantasma'); R['a que se foi depois da resposta não prende o turno'] = 'já não há o que escolher' in quieto(EV.cumpre, E4) and not EV.recusa_fecha(E4)
    quieto(turno.livre, E, q['n'], 'Mordida da Raposa'); R['o turno não fecha por cumprir'] = 'evolui.py cumpre' in ' '.join(EV.recusa_fecha(E)); t = quieto(EV.cumpre, E); R['o nome é o dele'] = 'a Mordida da Raposa' in t and E['gente'][pid]['marca']['tranca'] == dict(de=['corte_brasa', 'passo_fantasma'], nome='a Mordida da Raposa', n=0)
    E3 = copy.deepcopy(E); [E3['gente'][pid]['habilidades'][k].pop('pendor') for k in ('corte_brasa', 'passo_fantasma')]; quieto(EV.no_fecho, E3); R['a que está em treino não pergunta jeito'] = not perguntas(E3); R['blocos torto é recusado'] = 'um número de blocos' in (recusa(EV.treina, E3, pid, 'dois') or '')
    R['a mesa lembra o treino'] = len(EV.voce(E)) == 1 and 'evolui.py treina' in EV.voce(E)[0]; R['até lá, as duas seguem na mão'] = {'corte_brasa', 'passo_fantasma'} <= set(E['gente'][pid]['habilidades']); h0 = estado.agora(E); m0 = prata(E)
    for i in range(5): descansa(E, pid); t = quieto(EV.treina, E, pid)
    hb = E['gente'][pid]['habilidades']; ch = 'tr_corte_brasa_passo_fantasma_' + pid; R['dez blocos de treino, e ela nasce'] = 'NASCE UMA TÉCNICA SUA: A MORDIDA DA RAPOSA' in t and estado.agora(E) - h0 >= 10; R['as duas somem, e sobra uma vaga'] = set(hb) == {ch, 'riposta'}; R['a prata é a mesma'] = prata(E) == m0
    R['no menor grau das duas, com as marcas dela'] = (hb[ch]['grau'], hb[ch]['marcas']) == (2, H.MARCAS[2] + 9); R['a trança não ganha jeito'] = not EV.par(ch) and ch not in [x['evolui'].get('k') for x in perguntas(E)]; R['o estado inteiro'] = not estado.valida(E)
    R['a mesa diz que é dele'] = 'TÉCNICA SUA: **A Mordida da Raposa**' in ' '.join(HB.voce(E)) and not EV.voce(E); S, f, e = _na_luta(E, pid); o = next(o for o in agora.opcoes(S, f) if o.get('k') == ch); R['sai nas ordens com o que faz'] = o['ordem'] == f"fazer mordida da raposa em {e['nome']}" and 'queima 35%' in o['faz'] and o['pode']
    f['pvmax'] = f['pv'] = 5000; e['pvmax'] = e['pv'] = 5000; luta.semente(3); S['quieto'] = False; luta.ordem(S, f"{f['nome']}: fazer mordida da raposa em {e['nome']} sempre")
    for _ in range(30):
        if S['fim'] or luta.corre(S, interativo=True) != 'parada' or f['hab_usos'].get(ch, 0) > 3: break
    R['e o turno a cumpre, pelo nome'] = f['hab_usos'].get(ch, 0) >= 2 and any('Mordida da Raposa' in x for x in S['log']); HB.volta(E, dict(S, fim='A', dureza=dict(A=3, B=3)), f, pid); g0 = estado.lutador(E, pid); R['a ficha a leva'] = ch in pessoas.ficha(g0)['hab']
    E['gente'][pid]['habilidades'][ch]['marcas'] = H.MARCAS[3]; E['gente'][pid]['maestria'].update({x: 8 for x in H.FIO}); E['relogio']['dia'] += 1; E['gente'][pid]['talento'] = None; t = ' '.join(quieto(HB.sobe, E, pid)); R[f'sobe de grau como as outras'] = E['gente'][pid]['habilidades'][ch]['grau'] == 3 and 'Perito' in t
    R['e depois do Adepto não pergunta jeito'] = not [x for x in perguntas(E) if x['evolui'].get('k') == ch]; R['o estado segue inteiro'] = not estado.valida(E); return _fim('EV9 A TRANÇA DO COMEÇO AO FIM', R)


def _trancado(nivel=5, nome='o Golpe da Prova', tecs=('corte_brasa', 'corte_fundo'), mais=()):
    """o personagem com a trança já feita"""
    E, pid = mundo(True, *tecs, *mais); E['gente'][pid]['nivel'] = nivel; quieto(estado.aplica, E, 'habilidade', [['pessoa', pid, 'tranca', 'faz', dict(nome=nome, de=list(tecs))]], onde=E['gente'][pid]['lugar'], quem=[pid], texto='prova'); return E, pid, EV.chave_de(*tecs, pid)


@contextlib.contextmanager
def _linhas(**muda):
    """umas linhas da tabela mudadas por um instante (o par que as técnicas de hoje não deixam juntar)"""
    velho = [(d, dict(d)) for k in muda for d in (H.HABILIDADES[k], H.ARTES.get(k)) if d is not None]
    try: [d[k].update(v) for k, v in muda.items() for d in (H.HABILIDADES, H.ARTES) if k in d]; yield
    finally: [(d, d.clear(), d.update(v)) for d, v in velho]


def ev10():
    R = {}; q = EV.recusa_par; g = [k for k, h in H.ARTES.items() if h['porte'] == 'grande']; R['duas que pagam Mana não'] = all('pagam Mana' in (q(a, b) or '') for a in g for b in g if a != b); R['a passiva, a de fala e a de ofício não'] = all('não se trança' in (q(k, 'corte_brasa') or '') for k in ('riposta', 'lingua', 'paciencia'))
    R['sem arma que sirva às duas'] = 'não há arma' in q('corte_brasa', 'gancho'); R['a mesma'] = 'mesma' in q('gancho', 'gancho'); 
    with _linhas(gancho=dict(armas=None), empurrao=dict(armas=None)): R['a que puxa e a que empurra'] = 'uma puxa e a outra empurra' in (q('gancho', 'empurrao') or '')
    R['o pé parado e o que anda'] = 'pé parado' in q('tiro_firme', 'tiro_andando')
    with _linhas(tiro_certo=dict(mana=V.MIUDA)): R['a corrida do tiro num gesto barato'] = 'gesto tão curto' in (q('tiro_certo', 'tiro_andando') or '')
    with _linhas(empurrao=dict(g=dict({c: v for c, v in H.ARTES['empurrao']['g'].items() if c != 'afasta'}, prende=(1,) * 6))): R['prender e tirar o turno'] = 'não deixa o outro lutar' in (q('empurrao', 'tranco') or '')
    with _linhas(corte_brasa=dict(armas=('punho',)), passo_fantasma=dict(armas=('punho', 'espada'), escudo=True)): R['o escudo com as mãos nuas'] = 'pede o escudo no braço' in (q('corte_brasa', 'passo_fantasma') or '')
    R['a que não gasta ação com a que recua'] = 'na hora de bater' in (q('berro_feira', 'passo_fantasma') or '')
    R['e sem nada disso, as duas se trançam'] = q('tiro_certo', 'tiro_andando') is None and q('corte_brasa', 'passo_fantasma') is None
    ruins = [(a, b) for a, b in EV.pares() if (h := EV._junta(a, b))['alvo'] not in ('um', 'si') and any(any(h['g'].get(c) or ()) for c in V.CONTROLE)]; R['derrubar ou tirar o turno de muitos, nunca'] = not ruins and 'de muitos' in q('giro_malho', 'rasteira') and 'de muitos' in q('giro_malho', 'tranco')
    for a, b in EV.pares(): R[f'{a}+{b} e o contrário dão a mesma'] = EV._junta(a, b) == EV._junta(b, a)
    E, pid = mundo(True, 'corte_brasa', 'passo_fantasma', 'corte_fundo', 'arco_aco'); p = E['gente'][pid]; faz_ = lambda *de, nome='o Golpe da Prova', tipo='habilidade': recusa(estado.aplica, E, tipo, [['pessoa', pid, 'tranca', 'faz', dict(nome=nome, de=list(de))]], onde=p['lugar'], quem=[pid], texto='prova') or ''
    p['habilidades']['corte_fundo'] = reg(1); R['abaixo do Adepto não'] = 'ainda não chegou ao Adepto' in faz_('corte_brasa', 'corte_fundo'); p['habilidades']['corte_fundo'] = reg(2); R['a que ele não tem'] = 'não tem' in faz_('corte_brasa', 'ciclone'); p['habilidades']['arco_aco'] = reg(2, classe=True, origem='classe:duelista')
    R['a assinatura da classe'] = 'assinatura da classe' in faz_('corte_brasa', 'arco_aco'); R['o evento errado'] = 'só nasce em evento' in faz_('corte_brasa', 'corte_fundo', tipo='luta'); R['o nome torto'] = 'já há uma técnica' in faz_('corte_brasa', 'corte_fundo', nome='o Passo Fantasma'); p['habilidades']['arco_aco'] = reg(2)
    R['nada disso gravou'] = 'trancas' not in p and len(p['habilidades']) == 4; p['nivel'] = 10; R['a primeira nasce'] = faz_('corte_brasa', 'corte_fundo') == ''; p = E['gente'][pid]; R['no nível 10, só uma'] = 'já fez 1' in faz_('passo_fantasma', 'arco_aco', nome='o Segundo Golpe'); p['nivel'] = 30; R['do 30 em diante, duas'] = faz_('passo_fantasma', 'arco_aco', nome='o Segundo Golpe') == ''
    p = E['gente'][pid]; chs = [t['chave'] for t in p['trancas']]; R['trança com trança não'] = 'não se trança' in faz_(*chs, nome='o Terceiro'); R['o estado inteiro'] = not estado.valida(E)
    ap = lambda tipo, org, k='corte_brasa': recusa(estado.aplica, E, tipo, [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=org)]], onde=p['lugar'], quem=[pid], texto='prova') or ''; R['a que virou trança não volta: da cópia, do mestre, do livro, do legado, do nó'] = all('não se aprende de novo' in ap('habilidade', o) for o in ('copia', 'mestre', 'livro', 'legado', 'arvore'))
    R['nem pela conta de quem ensina'] = 'não se aprende de novo' in (recusa(HB._origem_nova, p, 'corte_brasa', 'mestre') or ''); n1 = next(n['chave'] for n in arvore.NOS.values() if n.get('arte') and n['ef'][0][1] == 'corte_brasa'); n2 = next(n['chave'] for n in arvore.NOS.values() if not n.get('arte') and n['tipo'] == 'no' and n['degrau'] == 1 and any(e[1] == 'corte_fundo' for e in n['ef']) and n['arvore'] == 'fio'); p['arvore'] = []; (p.get('marca') or {}).pop('nascenca', None)
    F = copy.deepcopy(E); m = next(k for k, x in F['gente'].items() if k != pid and x.get('estado') == 'vivo' and not x.get('rival')); next(it for it in F['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') == 'arma')['familia'] = 'espada'
    for k, x in F['gente'].items():
        if k != pid: x['habilidades'] = dict(corte_brasa=reg(4), lamina_vento=reg(4)) if k == m else {}
    F['gente'][m].update(lugar=F['gente'][pid]['lugar'], viagem=None); t = ' '.join(HB.mestres(F)); F['gente'][pid].pop('trancas'); R['a MESA não oferece quem a ensine (e oferecia)'] = 'Lâmina de Vento' in t and 'Corte de Brasa' not in t and 'Corte de Brasa' in ' '.join(HB.mestres(F))
    p['nivel'] = 60; p['maestria']['espada'] = 8; R['o nó de Arte dela é recusado, com o porquê'] = 'não daria mais nada' in (arvore.recusa(p, n1) or ''); R['o nó de sempre é só caminho: compra-se, e ela não volta'] = arvore.recusa(p, n2) is None and [x[2] for x in arvore.efeitos_poe(E, pid, n2)] == ['arvore']; t = arvore.ver_arvore(p, 'fio'); R['e a árvore diz isso antes'] = t.count('já virou o Golpe da Prova') == 2 and 'o nó é só caminho' in t
    arvore.recusa(E['gente'][next(q for q in E['gente'] if q != pid)], n2); R['quem não trançou vê a árvore de sempre'] = 'já virou' not in arvore._ef_diz(arvore.NOS[n2]); quieto(estado.aplica, E, 'classe', [['pessoa', pid, 'habilidade', 'aprende', dict(chave='corte_brasa', origem='classe:duelista', grau=2)]], onde=p['lugar'], quem=[pid], texto='prova'); R['só a classe a dá de novo, como assinatura'] = E['gente'][pid]['habilidades']['corte_brasa'].get('classe') is True and not EV.erros(E['gente'][pid])
    E['gente'][pid]['habilidades']['corte_brasa'].pop('classe'); R['a que voltou por fora é apontada'] = any('ainda está na mão' in x for x in EV.erros(E['gente'][pid])); return _fim('EV10 AS RECUSAS DA TRANÇA', R)


ARTIGOS = """o Coice|a Foice|o Trovão|as Garras do Lobo|os Mil Cortes|as Sete Quedas|as Duas Luas|os Três Irmãos|o Quebra-Ossos|as Mãos de Ferro|a Pele do Urso|as Canções de Aço|os Punhais Cegos|as Luzes Frias|as Flores de Sangue|o Dente da Serpente|a Vontade de Ferro|a Tempestade
a Escuridão|o Fantasma|a Guarda do Lobo|as Nuvens Negras|a Coragem do Bode|o Bote da Cobra|a Haste Partida|a Cicatriz|o Nariz do Diabo|a Metamorfose|o Pé Leve|as Torres Caídas|os Mares|as Árvores|o Arco-Íris|a Íris|o Beija-Flor|a Estrela-Cadente|a Morte Certa|o Norte
o Último Suspiro|o Português|a Lei do Mais Forte|a Nau dos Loucos|a Razão|os Dragões|a Mansidão|o Leão|o Relâmpago|a Fênix|o Tigre|a Arte da Fuga""".replace('\n', '|').split('|')      # o nome sem o artigo tem de achar este


def ev11():
    R = {}; E, pid = mundo(True); p = E['gente'][pid]; mal = [f'{n} saiu {x}' for n in ARTIGOS if (x := EV.arruma_nome(n.split(' ', 1)[1])) != n]; R[f'o artigo de {len(ARTIGOS)} nomes' + (f': {mal[:4]}' if mal else '')] = not mal
    for a, b in EV.pares():
        ns = EV.nomes(E, p, a, b); mal = []
        for nm in ns[:2]:
            with tranca(a, b, nm) as (k, h):
                S, f, e = cena(k); o = H.HABILIDADES[k]['ordem']; quem = '' if h['alvo'] == 'si' else ' em b'
                mal += [nm] if recusa(luta.ordem, S, f'a: fazer {o}{quem}') is not None or S['ordens']['a'].get('hab') != k else []
                S, f, e = cena(k); mal += [nm + ' sem acento'] if recusa(luta.ordem, S, f'a: fazer {EV._liso(o)}{quem}') is not None else []
        R[f'{a}+{b}: {" / ".join(ns[:2])}' + (f' NÃO ENTENDE {mal}' if mal else '')] = len(ns) >= 2 and not mal
        g = EV._junta(a, b)['g']; faz = {t for c, xy in V.TRACO.items() for t in xy if c in g or c not in V.CONHECE}; mente = [n for n in ns for c, (x, y) in V.TRACO.items() if c in V.CARREGA and (n.startswith(x + ' que ') and x not in faz or n.endswith(' ' + y) and y not in faz)]; R[f'{a}+{b}: nenhum nome promete o que ela não faz' + (f' ({mente})' if mente else '')] = not mente
    import luta as L_; solta = hasattr(L_, '_LIGAS')      # (quem lê a ordem como se fala, `no guarda`, já troca o "no" por "em": o do nome não pode ir junto)
    for nm in ('Corte no Escuro', 'Martelo na Testa', 'Dança na Chuva', 'Sanha num Sopro', 'Estocada ao Sol', 'Corte que a Noite Deu', 'Arco no Lobo'):
        with tranca('corte_brasa', 'passo_fantasma', EV.arruma_nome(nm)) as (k, h):
            mal = []
            for quem, o in [('b', f'{nm.lower()} em b'), ('b', f'{EV._liso(nm)} em b'), ('b', f'{nm.lower()} em b sempre'), ('o lobo', f'{nm.lower()} em o lobo'), ('b', f"{EV._liso(nm).replace(' no ', ' em ').replace(' na ', ' em ').replace(' num ', ' em ').replace(' ao ', ' em ')} em b")] + [('o lobo', f'{nm.lower()} no lobo')] + ([('b', f'o {nm.lower()} no b')] if solta else []):
                S, f, e = cena(k); e['nome'] = quem; r = recusa(L_.ordem, S, f'a: fazer {o}'); mal += [f'{o}: {r}'] if r is not None or S['ordens'].get('a', {}).get('hab') != k or S['ordens']['a'].get('alvo') != quem else []
            R[f'{EV.arruma_nome(nm)}: a ordem se entende inteira' + (f' ({mal})' if mal else '')] = not mal
    for x, y in (('Passo da Raposa', 'o Passo da Raposa'), ('"Ventania"', 'a Ventania'), ('chama Noite Sem Lua', 'a Noite sem Lua'), ('o nome dela é Mordida do Lobo', 'a Mordida do Lobo'), ('DANÇA MORTAL', 'a Dança Mortal'), ('mão de ferro', 'a Mão de Ferro'), ('SANHA NUM SOPRO', 'a Sanha num Sopro'), ('Canção de aço', 'a Canção de Aço'),
                 ('Quero-Quero', 'o Quero-Quero'), ('quero Ventania', 'a Ventania'), ('nome: Raposa', 'a Raposa'), ("golpe d'água", "o Golpe d'Água"), ('Golpe d’Água', "o Golpe d'Água"), ('Corte Um', 'o Corte Um')): n = EV.arruma_nome(x); R[f'{x} vira {n}'] = n == y and EV.nome_ruim(E, n) is None
    for x, y in (('corte de brasa', 'já há uma técnica'), ('Bola de fogo', 'já é um feitiço'), ('passo em falso', 'ordens da luta'), ('Fúria 3', 'só de letras'), ('X', '3 a 30 letras'), ('Convite ao baile', 'habilidade de classe'), ('o Fecho', 'ordens da luta'),
                 ('---', '3 a 30 letras'), ('- a -', '3 a 30 letras'), ('Uma', 'falta o nome'), ('', 'falta o nome'), ('quero', 'falta o nome'), ('Corte Fundo Seguido', 'o nome inteiro do Corte Fundo'), ('Arco de Aço, Fechado', 'o nome inteiro do Arco de Aço' if ',' not in EV.arruma_nome('Arco de Aço, Fechado') else 'só de letras')): R[f'"{x}" é recusado com o porquê'] = y in (EV.nome_ruim(E, EV.arruma_nome(x)) or '')
    R['"Chama Viva" não perde o Chama'] = EV.arruma_nome('Chama Viva') == 'a Chama Viva' and EV.arruma_nome('chama viva') == 'a Chama Viva' and EV.arruma_nome('Chama') == 'a Chama'
    for nm, outra, jt in (('Corte Seguido', 'corte_fundo', 'seguido'), ('Arco Seguido', 'arco_aco', 'seguido'), ('Corte Fundo Seguido Longo', 'corte_fundo', 'seguido')):      # o nome que leva a palavra de um jeito, com outra técnica desse jeito na mão
        with tranca('lamina_vento', 'passo_fantasma', EV.arruma_nome(nm)) as (k, h):
            S, f, e = cena(k); f['hab'][outra] = 3; f['pendor'] = {outra: jt}; f['evolui'] = True; r = recusa(luta.ordem, S, f'a: fazer {nm.lower()} em b'); R[f'com {HB.nome(outra)}, {EV.flex(outra, jt)}, na mão, "fazer {nm.lower()}" é a trança' + (f' ({r})' if r else '')] = r is None and S['ordens']['a'].get('hab') == k and S['ordens']['a'].get('alvo') == 'b'
            S, f, e = cena(k); f['hab'][outra] = 3; f['pendor'] = {outra: jt}; f['evolui'] = True; r = recusa(luta.ordem, S, f"a: fazer {H.HABILIDADES[outra]['nome'].split(' ', 1)[1].lower()} {EV.flex(outra, jt)} em b"); o = S['ordens'].get('a') or {}; R[f'e o nome inteiro da outra, ao lado da trança {nm}, segue dela'] = r is None and (o.get('hab') == outra or (f.get('decl') or {}).get('k') == outra)
    E['gente'][pid]['habilidades'] = {k: reg(2) for k in ('corte_brasa', 'passo_fantasma')}; E['gente'][pid].setdefault('marca', {})['pares'] = {'corte_brasa+passo_fantasma': 3}; quieto(HB.sobe, E, pid); EV.E = None
    for k in ('corte_brasa', 'passo_fantasma'): quieto(EV.escolhe, E, pid, k, 'a')
    quieto(EV.no_fecho, E); q = perguntas(E, 'tranca')[0]; quieto(turno.livre, E, q['n'], 'Corte de Brasa'); t = recusa(EV.cumpre, E) or ''; R['o nome que não serve não trava: diz o comando que troca'] = 'Nada foi gravado' in t and 'cumpre nome=' in t; R['e o outro nome entra'] = 'a Raposa Velha' in quieto(EV.cumpre, E, 'raposa velha')
    R['em treino, o nome ainda se troca'] = 'o Coice da Mula' in quieto(EV.troca_nome, E, pid, 'coice da mula') and E['gente'][pid]['marca']['tranca'] == dict(de=['corte_brasa', 'passo_fantasma'], nome='o Coice da Mula', n=0) and 'segue o de antes' in (recusa(EV.troca_nome, E, pid, 'bola de fogo') or '')
    return _fim('EV11 OS NOMES', R)


def ev12():
    R = {}; E, pid, ch = _trancado(); o = next(q for q, x in E['gente'].items() if q != pid and x.get('estado') == 'vivo' and (x.get('maestria') or {}).get('espada')); q = E['gente'][o]; q['habilidades'] = {}; q['nivel'] = 20; q['pv'] = estado.pv_max(q)
    S, f, e = _na_luta(E, pid); luta.semente(1); f['turnos_n'] = 0
    for i in range(60):
        f.update(turnos_n=i, _ra=2, fol=20); e.update(pv=900, pvmax=900, x=1, estado='pe'); f['x'] = 0; HB.arte_faz(S, f, ch, e['nome'])
        if (e.get('tr_levou') or {}).get(ch, 0) >= 3: break
    R['a luta conta as que pegam'] = e['tr_levou'][ch] == 3; volta = lambda vezes, est='fugiu': EV._levou(E, S, dict(e, id=o, tr_levou={ch: vezes}, estado=est), o); R['duas não bastam'] = not volta(2); R['morto não aprende'] = not volta(3, 'morto')
    quieto(estado.aplica, E, 'luta', volta(3), onde=q['lugar'], quem=[o], texto='prova'); E2 = copy.deepcopy(E); E3 = copy.deepcopy(E); L = quieto(HB.sobe, E, o); r = E['gente'][o]['habilidades'].get(ch) or {}; R['pega o jeito, no Iniciante, da cópia'] = (r.get('grau'), r.get('origem')) == (0, 'copia'); R['é do Mestre'] = any('só o Mestre' in x for x in L); R['uma vez'] = not quieto(HB.sobe, E, o)
    R['a cópia para no Mestre'] = H.ORIGEM_TETO['copia'] == 4; R['o estado inteiro'] = not estado.valida(E); S2, f2, e2 = _na_luta(E, pid); d = pessoas.ficha(estado.lutador(E, o)); R['e a leva à luta'] = ch in d['hab'] and d.get('evolui') is True
    E2['gente'][o]['habilidades'] = {k: reg(0) for k in list(H.HABILIDADES)[:arvore.vagas(E2['gente'][o])]}; quieto(HB.sobe, E2, o); R['sem vaga, não'] = ch not in E2['gente'][o]['habilidades']; E3['gente'][o]['maestria'] = {'arco': 4}; quieto(HB.sobe, E3, o); R['sem a arma dela, não'] = ch not in E3['gente'][o]['habilidades']
    R['o personagem não copia a própria'] = not EV._levou(E, S, dict(f, tr_levou={ch: 9}), pid)
    import duelo      # (o jogador de guerra) quem só assistiu ao duelo colhia a trança, uma vez em quatro: a técnica "que ninguém mais tem" saía da calçada
    viu = lambda h: sum(bool(duelo._quem_olhou(E, dict(L=[dict(id=pid, hab_usos={h: 3})]), pid, f'x{i}')[0]) for i in range(60)); q0 = copy.deepcopy(E['gente'][pid]['lugar']); E['gente'][o]['habilidades'].pop(ch, None)
    for lid in [l for l, x in E['lugares'].items() if x.get('pop')]:
        E['gente'][pid]['lugar'] = lid
        if viu('corte_fundo'): break
    R[f"quem assiste ao duelo colhe a técnica comum ({viu('corte_fundo')} em 60), e a trança nunca"] = viu('corte_fundo') > 0 == viu(ch); E['gente'][pid]['lugar'] = q0
    with tranca('corte_brasa', 'corte_fundo') as (k, h):    # quem a copiou a usa: a que prende de perto (o Agarrão com outra, na leva nova) sai na mão do robô como um golpe
        h['g']['prende'] = (1,) * 6; S, f, e = cena(k); R['a gente do mundo solta de perto a que prende'] = HB._robo_quer(S, f, k, luta.inimigos(S, f), False) == (e['nome'], None) and h['g']['prende'] == (1,) * 6
    with tranca('empurrao', 'tranco') as (k, h):            # e a que empurra com o Tranco dentro: enquanto ele pega, é um golpe; depois, a regra de quem abre distância (a última ação do turno)
        S, f, e = cena(k); f['_ra'] = 2; a_ = HB._robo_quer(S, f, k, luta.inimigos(S, f), False); f['usos'][k] = h['g']['tranco'][3]; R['a que empurra com o Tranco dentro sai como um golpe enquanto ele pega'] = a_ == (e['nome'], None) and HB._robo_quer(S, f, k, luta.inimigos(S, f), False) is None
    return _fim('EV12 A CÓPIA', R)


def ev13():
    R = {}; E, pid, ch = _trancado(nome='a Lâmina do Avô'); R['está no catálogo'] = ch in H.ARTES and ch in H.HABILIDADES and ch in H.LUTA and H.chave('lamina do avo') == ch; base = [k for k in H.ARTES if not H.ARTES[k].get('tranca')]
    R['quem dá técnica no mundo não a vê'] = not H.HABILIDADES[ch].get('arte') and ch not in HB.artes_da_familia('espada', None) and 'Me' not in H.HABILIDADES[ch]['origens']; J = json.loads(json.dumps({k: v for k, v in E.items() if not k.startswith('_')}, default=str)); E2, _ = mundo(True); EV.registra(E2)
    R['noutro mundo não existe'] = ch not in H.ARTES and ch not in H.HABILIDADES and ch not in H.LUTA and H.chave('lamina do avo') is None and list(H.ARTES) == base and ch not in HB.ARTES_GOLPE; R['a chave sem registro é apontada'] = bool(EV.erros(E['gente'][pid])); EV.registra(J); R['volta com o save, igual'] = ch in H.ARTES and H.ARTES[ch]['nome'] == 'a Lâmina do Avô' and not estado.valida(E)
    p = J['gente'][pid]; p['habilidades'].pop(ch); R['esquecida, a conta da vida fica'] = not EV.erros(p) and len(p['trancas']) == 1; p['trancas'] = 'x'; R['o registro torto é apontado'] = bool(EV.erros(p)); a, b = 'corte_brasa', 'passo_fantasma'
    with tranca(a, b) as (k, h): R['a trança é linha própria: mexer nela não mexe nas duas'] = h['g'] is not H.ARTES[a]['g'] and h['g'] is not H.ARTES[b]['g']; t = HB.ver(k); R['`habilidade.py ver` a mostra inteira'] = 'a TRANÇA do Corte de Brasa com o Passo Fantasma' in t and 'queima' in t
    EV.registra(E2); return _fim('EV13 A TRANÇA NO CATÁLOGO', R)


# ---------- as faixas ----------
def vence(faz_a, faz_b, n, seed, pend=None, **kw):
    D0 = luta.D; v = 0.0
    try:
        for i in range(n):
            luta.semente(seed + i); S = luta.nova(faz_a(), faz_b(), quieto=True, **{**dict(inicio='perto'), **kw})
            for f in S['L']:
                if f['nome'] == 'com' and pend: f['pendor'] = dict(pend); f['evolui'] = True
            luta.corre(S); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    finally: luta.D = D0
    return v / max(1, n)


def lutador_de(nm, hb, fam):
    """o lutador da prova, com a arma da técnica: o arqueiro, o de mãos nuas, ou o do banco das habilidades"""
    return atira(nm, hb, fam) if fam in H.TIRO else PH.veste(PH.padrao(nm, 50, **({'habilidades': dict(hb)} if hb else {}))) if fam == 'punho' else PH.lado(nm, hb, fam)


def arma_que_serve(armas): return next((x for x in ('espada', 'lança', 'martelo', 'arco', 'besta') if armas is None or x in armas), (armas or ('espada',))[0])


APOIO = dict(espada='corte_fundo', adaga='corte_fundo', lança='rasteira', martelo='rasteira', arco='flecha_brasa', besta='flecha_brasa')      # a que só pega em quem sangra, arde ou caiu: os dois lados levam a técnica que faz isso (sem ela a trança não teria em quem ir)


def duelo(hb, armas, n, seed, pend=None):
    """os pontos de vitória no duelo de iguais, espelhado (o do arco, de longe)"""
    fam = arma_que_serve(armas); ini = 'longe' if fam in H.TIRO else 'perto'; pede = any('sangra' in (H.ARTES.get(k, {}).get('so_em') or ()) for k in hb or {}); apoio = {APOIO[fam]: 2} if pede and fam in APOIO else {}
    com = lambda: [lutador_de('com', {**apoio, **hb}, fam)]; sem = lambda: [lutador_de('sem', apoio or None, fam)]
    return 100 * (vence(com, sem, n // 2, seed, pend, inicio=ini) + 1 - vence(sem, com, n - n // 2, seed + 7919, pend, inicio=ini)) / 2 - 50


def quatro(hb, armas, n, seed, pend=None, longe=False):
    """um contra quatro mais fracos: a vitória com ela menos a vitória sem ela, com as mesmas sementes"""
    fam = next((x for x in ('montante', 'alabarda', 'malho', 'espada', 'lança') if armas is None or x in armas), 'espada'); b4 = lambda: [PH.lado(f'b{i}', None, 'espada', cat=1, arm=1) for i in range(4)]; ini = 'longe' if longe else 'perto'
    return 100 * (vence(lambda: [PH.lado('com', hb, fam)], b4, n, seed, pend, inicio=ini) - vence(lambda: [PH.lado('sem', None, fam)], b4, n, seed, inicio=ini))


def grupo(hb, armas, n, seed, pend=None):
    """o arqueiro com dois na frente, contra três"""
    a = lambda nm, h: [dict(PH.arqueiro(nm, h), linha='trás')] + [PH.lado(f'a{i}', None, 'espada') for i in (1, 2)]; b = lambda: [PH.lado(f'b{i}', None, 'espada') for i in range(3)]
    return 100 * (vence(lambda: a('com', hb), b, n, seed, pend, inicio='longe') - vence(lambda: a('sem', None), b, n, seed, inicio='longe'))


def chega(hb, armas, n, seed, pend=None):
    """o arco (ou a besta) contra a espada que chega"""
    fam = arma_que_serve(armas); b = lambda: [PH.lado('b', None, 'espada')]; return 100 * (vence(lambda: [atira('com', hb, fam)], b, n, seed, pend, inicio='longe') - vence(lambda: [atira('sem', None, fam)], b, n, seed, inicio='longe'))


def medida(h, armas):
    """(a cena desta linha, quantas vezes o acaso do duelo ela tem)"""
    c = h.get('cena') or ''
    if h['alvo'] == 'casa': return grupo, 2 ** .5
    if armas is None and c.startswith('o arco') and 'chega' in c: return (lambda hb, armas, *a, **kw: chega(hb, ('arco',), *a, **kw)), 2 ** .5      # (o Sinal de Amarra prende quem vem: no duelo de espadas, já colados, ele não muda nada, e a medida dava sempre zero)
    if armas and all(x in H.TIRO for x in armas): return (chega, 2 ** .5) if 'chega' in c or 'arco' not in c or h['alc'] or h['porte'] == 'pequena' and h['g'].get('anda') else (duelo, 1)      # (a de mão, que vai a poucas casas, e o tiro que recua, o arqueiro usa em quem chega)
    if h['alvo'] in ('colados', 'volta', 'linha') and 'quatro' in c or h['g'].get('ponta'): return (lambda *a, **k: quatro(*a, longe='longe' in c, **k)), 2 ** .5
    return duelo, 1


def ev14(n):
    R = {}; out = []; f = 100 / n ** .5
    for k in todas():
        if k in ('estanca', 'ferro_brasa', 'sopro_volta', 'golpe_voto'): continue      # (as que o duelo não vê: a EV1 confere o número de cada uma)
        h = EV._pai(k) or dict(alvo='um', g={}, cena='', alc=None); mede, x = medida(h, H.HABILIDADES[k]['armas']); ar = H.HABILIDADES[k]['armas']; v0 = mede({k: 3}, ar, n, 1000); vs = [mede({k: 3}, ar, n, 1000, {k: j}) for j in EV.par(k)]
        for j, v in zip(EV.par(k), vs): R[f'{k} {j} {v - v0:+.1f}'] = -5 - f * x <= v - v0 <= 15 + f * x
        out.append(f"{k} {v0:+.0f} ({' · '.join(f'{j} {v:+.0f}' for j, v in zip(EV.par(k), vs))})")
    nm, deu, ok = _fim('EV14 A FAIXA DO JEITO', R); return nm, deu + ' · ' + '; '.join(out), ok


EV15_PARES = 48              # quantos pares a EV15 mede de cada vez (com as técnicas da leva nova, os pares passam de trezentos: a amostra é sempre a mesma; `todos` mede todos)


def ev15(n, todos=False):
    R = {}; out = []; f = 100 / n ** .5; ganho = []; ps = EV.pares(); quantos = len(ps); so = {}
    if not todos and quantos > EV15_PARES: ps = sorted(__import__('random').Random(310).sample(ps, EV15_PARES))
    for a, b in ps:
        with tranca(a, b) as (k, h):
            ar = H.HABILIDADES[k]['armas']
            if h.get('escudo'): ar = tuple(x for x, t in __import__('tabelas').FAMILIAS.items() if t['maos'] == 1 and x not in H.TIRO and x != 'punho' and (ar is None or x in ar))      # (a que pede o escudo, com uma arma de uma mão)
            mede, x = medida(h, ar); cena = (h.get('cena'), mede.__name__, ar)       # (a de cada uma sozinha se mede uma vez por cena, em duas metades: uma diz qual das duas é a melhor, a outra diz quanto ela dá; escolher e medir com as mesmas lutas punha a maior sorte na conta)
            for y in (a, b): so[(y, *cena)] = so[(y, *cena)] if (y, *cena) in so else [mede({y: 3}, ar, n // 2, s) for s in (5000, 6500)]
            (a1, a2), (b1, b2) = (so[(y, *cena)] for y in (a, b)); sa, sb = (a1 + a2) / 2, (b1 + b2) / 2; v = v1 = mede({k: 3}, ar, n, 5000); teto = PH.ARTE_META[h['porte']][1]
            if v > teto: v = mede({k: 3}, ar, 4 * n, 9000); x /= 2      # quem passa do teto na medida curta é medido de novo, com outra semente e quatro vezes mais lutas: vale essa, com a margem dela
            ganho.append(v - ((a2 if a1 >= b1 else b2) + (a1 if a2 >= b2 else b1)) / 2); out.append(f'{a}+{b} {sa:+.0f} · {sb:+.0f} → {v:+.0f}' + (f' (na medida curta, {v1:+.0f})' if v != v1 else '')); R[f'{a}+{b} {v:+.1f} (até {teto})'] = v <= teto + f * x
            if h['porte'] == 'grande' and h['g'].get('anda'):      # a que paga Mana e agora recua antes do tiro: contra quem chega (onde o tiro grande, sozinho, já pode passar da faixa), não rende mais do que a melhor das duas ali
                c, ca, cb = (chega({y: 3}, ar, n, 5000) for y in (k, a, b)); R[f'{a}+{b}, contra quem chega: {c:+.1f} (sozinhas, {ca:+.1f} e {cb:+.1f})'] = c <= max(teto, ca, cb) + f * 2 ** .5
    m = sum(ganho) / len(ganho); R[f'em média, {m:+.1f} sobre a melhor das duas'] = m > -f / len(ganho) ** .5; nm, deu, ok = _fim('EV15 A FAIXA DA TRANÇA (HB21)', R); return nm, deu + f' · {len(ps)} de {quantos} pares, em média {m:+.1f} sobre a melhor das duas · ' + '; '.join(out), ok


def ev16():
    R = {}; txt = []
    for k in todas(): txt += [EV.frase(k, j) for j in EV.par(k)] + [EV.inteiro(k, j) for j in EV.par(k)]
    for a, b in EV.pares():
        with tranca(a, b) as (k, h): txt += [EV.faz_diz(k, g) for g in range(6)] + EV.nomes({'gente': {}}, {}, a, b) + [EV.preco_diz(h)]; R['o preço dito é o cobrado, com as ações'] = R.get('o preço dito é o cobrado, com as ações', True) and {0: 'sem gastar ação', 1: '', 2: '2 ações', 'resto': 'o resto do turno'}[h['acoes']] in txt[-1] and ('ações' in txt[-1]) == (h['acoes'] == 2) and ('além do da arma' in txt[-1]) == (h['porte'] == 'pequena' and h['alvo'] != 'si')
    E, pid = mundo(True, 'corte_brasa', 'passo_fantasma'); txt += quieto(HB.sobe, E, pid); q = perguntas(E); txt += [x['texto'] for x in q] + [o for x in q for o in x['opcoes'].values()] + [quieto(EV.escolhe, E, pid, 'corte_brasa', 'a'), quieto(EV.escolhe, E, pid, 'passo_fantasma', 'b')]
    R['sem nada a fazer, a mesa cala'] = EV.voce(E) == []; _ganha(E, pid, dict(corte_brasa=1, passo_fantasma=1), 3); txt += quieto(HB.sobe, E, pid) + [EV.ver(E, pid)]; q = perguntas(E, 'tranca')[0]; txt += [q['texto']]; R[f"a pergunta da trança cabe no celular ({len(q['texto'])} letras)"] = len(q['texto']) <= 620
    F = copy.deepcopy(E); g = F['gente'][pid]; g['maestria'].update(besta=4); maior = (0, '')
    for a, b in EV.pares():
        g['habilidades'] = {k: reg(2, pendor=EV.par(k)[0]) for k in (a, b)}; F['turno']['perguntas'] = []; quieto(EV._pergunta_tranca, F, pid, a, b, 3); x = F['turno']['perguntas'][-1]['texto']; maior = max(maior, (len(x), f'{a}+{b}')); txt.append(x)
    R[f'e a maior das {len(EV.pares())} também ({maior[0]} letras, {maior[1]})'] = maior[0] <= 760
    quieto(turno.responde, E, f"{q['n']}b"); txt += [quieto(EV.cumpre, E)] + EV.voce(E); R['a mesa: no máximo uma linha'] = len(EV.voce(E)) == 1 and len(EV.voce(E)[0]) < 200
    t = EV.ver(E, pid); R['com a trança em treino, a tela não oferece trançar as duas de novo (o motor recusa)'] = 'evolui.py tranca ' not in t and 'em treino: ' in t and 'uma trança em treino' in (recusa(EV.pede_tranca, E, pid, 'corte_brasa', 'passo_fantasma') or '')
    for _ in range(5): descansa(E, pid); txt.append(quieto(EV.treina, E, pid))
    txt += [EV.ver(E, pid)] + HB.voce(E); R[f'{len(txt)} textos sem travessão'] = not [x for x in txt if '—' in x or '–' in x]; R['sem buraco'] = not [x for x in txt if re.search(r'\{|\}|None|\bnan\b|  +\S', x.replace('\n', ' ').replace('  ', ' ', 0))]; mal = [x for x in txt if re.search(r'\bde o\b|\bde a\b|\bem o\b|\bcom o o\b|\bpor o\b', x)]; R['as preposições contraídas' + (f': {mal[0][:80]}' if mal else '')] = not mal
    R['nenhum id à mostra'] = not [x for x in txt if 'tr_' in x]; return _fim('EV16 OS TEXTOS', R)


def ev17():
    """a pergunta do começo ao fim como o Mestre a toca: um processo novo a cada comando, num save de prova (a Faca de Beco, com as duas técnicas a uma marca do Adepto)"""
    import os, random, subprocess, provas_luta_cli as LC
    R = {}; ks = ['corte_fundo', 'passo_fantasma']; ch = ''; ditas = []; roda = LC.roda
    def ouve(*a): r = roda(*a); ditas.append(r[1]); return r      # (a luta pela linha de comando imprime o relato e o esvazia: a prova guarda tudo o que a mesa leu)
    def quase(E, pid):
        p = E['gente'][pid]; p['marca']['pares'] = {'+'.join(ks): V.TRANCA_LUTAS}
        for k in ks: p['habilidades'][k].update(grau=1, marcas=HB.pede_marcas(p, k, 2) - 1)
    with LC.save_de_prova('rua', 'a', quase) as (d, pid):
        def cmd(*a): r = subprocess.run([sys.executable, *a], cwd=LC.AQUI, env=dict(os.environ, MOTOR10_MUNDO=d), capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
        X = LC.toca(d, pid, LC.FRACO, 77, random.Random(5), quer=tuple(ks)); E = estado.carrega(); qs = perguntas(E, 'pendor'); R['a luta fecha, e as duas que subiram perguntam' + (f" ({X['erros'][:1]})" if X['erros'] else '')] = not X['erros'] and [q['evolui']['k'] for q in qs] == ks and X['saida'].count('quer um jeito') == 2
        if len(qs) != 2: return _fim('EV17 PELA LINHA DE COMANDO', R)
        rc, t = cmd('turno.py', 'responde', f"{qs[0]['n']}a.{qs[1]['n']}b"); R['ele responde pelas letras, e a mesa lembra o comando'] = rc == 0 and 'evolui.py cumpre' in t; rc, t = cmd('turno.py', 'fecha', 'a prova'); R['o turno não fecha por cumprir'] = rc != 0 and 'evolui.py cumpre' in t
        rc, t = cmd('evolui.py', 'cumpre'); R['um comando grava os dois, e a trança pergunta'] = rc == 0 and 'O CORTE FUNDO, FUNDO' in t and 'O PASSO FANTASMA, FECHADO' in t and 'andam se procurando' in t; E = estado.carrega(); hb = E['gente'][pid]['habilidades']; R['ficou no save'] = [hb[k].get('pendor') for k in ks] == ['fundo', 'fechado']
        rc, t = cmd('turno.py', 'abre', 'inteira'); R['a MESA diz os nomes inteiros'] = rc == 0 and '**O Corte Fundo, fundo**' in t and '**O Passo Fantasma, fechado**' in t; q = (perguntas(E, 'tranca') or [dict(n=0)])[0]
        rc, t = cmd('turno.py', 'livre', str(q['n']), 'mordida da cobra'); rc2, t2 = cmd('evolui.py', 'cumpre'); R['o nome é o que ele escreveu'] = rc == rc2 == 0 and 'a Mordida da Cobra' in t2 and 'evolui.py treina' in t2; saidas = []
        for _ in range(9):
            rc, t = cmd('evolui.py', 'treina', 'blocos=4'); saidas.append(t)
            if rc or 'NASCE' in t: break
            cmd('ato.py', 'comer'); cmd('ato.py', 'dormir', '6', 'chao')
        E = estado.carrega(); hb = E['gente'][pid]['habilidades']; ch = EV.chave_de(*ks, pid); R['dez blocos de treino, e ela nasce no save' + ('' if ch in hb else f' ({saidas[-1].strip()[-160:]})')] = 'A MORDIDA DA COBRA' in saidas[-1] and ch in hb and not set(ks) & set(hb) and not estado.valida(E)
        rc, t = cmd('habilidade.py', 'ver', 'mordida da cobra'); R['o catálogo a mostra pelo nome, grau a grau'] = rc == 0 and 'A MORDIDA DA COBRA' in t and 'a TRANÇA' in t
        LC.roda = ouve
        try: X = LC.toca(d, pid, LC.FRACO, 78, random.Random(6), quer=(ch,)) if ch in hb else dict(erros=['não nasceu'])
        finally: LC.roda = roda
        tudo = '\n'.join(ditas); R['nas ORDENS DE AGORA ela está com o que faz'] = bool(re.search(r'`fazer mordida da cobra[^`]*` Mordida da Cobra: [^\n]*um golpe que sangra', tudo)); R['e na luta ela sai pelo nome' + (f" ({X['erros'][:1]})" if X['erros'] else '')] = not X['erros'] and ch in X['feitas'] and len(re.findall('Mordida da Cobra', tudo)) > 1
    return _fim('EV17 PELA LINHA DE COMANDO', R)


def ev18():
    """as que não são de luta: o número que a frase promete muda onde ele é lido (a conta da fala, a obra, a bênção, o livro de talhos), e só na mão de quem deu aquele jeito"""
    R = {}; ks = list(V.VIDA)
    if not hasattr(H, 'TC'):                                # sem o catálogo novo os números que o jeito muda não existem: elas não perguntam (nada se promete que não se cumpra)
        E, pid = mundo(True, *ks); R['sem o catálogo novo, nenhuma pergunta'] = not any(EV.par(k) for k in ks) and not quieto(HB.sobe, E, pid) and not perguntas(E); return _fim('EV18 AS QUE NÃO SÃO DE LUTA (sem o catálogo novo, só se confere que elas calam)', R)
    import fala, catalogo as CT
    E0, pid = mundo(True, *ks); dia = E0['relogio']['dia']; lid = E0['gente'][pid]['lugar']; ali = [q for q, x in E0['gente'].items() if q != pid and x.get('estado') == 'vivo' and estado.onde(E0, q) == lid][:9]; o = ali[0]
    def com(k, j, g=2): E = copy.deepcopy(E0); E['gente'][pid]['habilidades'] = {k: reg(g, **({'pendor': j} if j else {}))}; return E, E['gente'][pid]
    def so_ele(k, j, g): return dict(habilidades={k: reg(g, pendor=j)})      # (sem copiar o mundo: só para ler o grau)
    for k in ks:
        a, b = EV.par(k); R[f'{k}: dois jeitos, e cada um muda um número só'] = a != b and set(V.VIDA[k][a]) != set(V.VIDA[k][b])
        for j in (a, b):
            for c in H.HABILIDADES[k]['g']:
                x = V.VIDA[k][j].get(c); quer = [H.num(k, c, g) if not x else H.num(k, c, g) + x[1] if x[0] == '+' else math.ceil(H.num(k, c, g) * x[1]) for g in range(2, 6)]
                veio = [[H.num(k, c, le(so_ele(k, j, g))) for g in range(2, 6)] for le in (lambda p: HB.grau_de(p['habilidades'][k]), lambda p: fala._hab(p, k), lambda p: CT.grau(p, k))]; R[f'{k} {j}: {c}'] = all(v == quer for v in veio)      # (do Adepto ao Grão-Mestre, por onde quer que se leia o grau)
            t = quieto(HB._linha_hab, *(lambda E, p: (E, p, pid, k, p['habilidades'][k]))(*com(k, j))); R[f'{k} {j}: a mesa diz o nome inteiro'] = f"**{HB.Nome(k)}, {EV.flex(k, j)}**" in t
            R[f'{k} {j}: não vai à luta'] = not (estado.lutador(com(k, j)[0], pid).get('pendor'))
    ameaca = lambda j: quieto(fala.conta, com('ameaca_surda', j)[0], pid, o, 'medio', 'duro', None, True); R['a Ameaça seca: +2 na conta, e a chance sobe'] = ameaca('seco')['hab'] == ameaca(None)['hab'] + 2 == ameaca('longo')['hab'] + 2 and ameaca('seco')['passa'] > ameaca(None)['passa']
    medo = lambda j: CT._medo(com('ameaca_surda', j)[0], pid, [o], [])[0][4][o]; R['a longa: o medo dura um dia a mais'] = medo('longo') == medo(None) + 1 == medo('seco') + 1
    pen = dict(o_que='o conserto do sino', ate=dia + 5); empenha = lambda j: quieto(fala.conta, com('penhor', j)[0], pid, o, 'medio', 'firme', penhor=pen); R['o Penhor firme: salva por 2 a mais, e a chance sobe'] = empenha('firme')['segura'] == empenha(None)['segura'] + 2 and empenha('firme')['passa'] > empenha(None)['passa'] == empenha('manhoso')['passa']
    def quebra(j):
        E, p = com('penhor', j); p['marca']['penhor'] = {o: dict(pen, ate=dia - 1, desde=dia - 6)}; n = len(E['gente'][o].get('memoria') or []); quieto(CT._cobra, E); return sum(m['peso'] for m in (E['gente'][o].get('memoria') or [])[n:])
    R['o manhoso: a palavra quebrada pesa 2 a menos'] = quebra('manhoso') == quebra(None) + 2 < 0
    def obra(j): E, p = com('paciencia', j); p['marca']['paciencia'] = dia; p['corpo']['cansaco'] = 9; h = HB.trabalho(E, pid); return h['prumo'], h['folga'], h['diz'], sum(e[4] for e in HB.marca_obra(E, pid, h, .5) if e[2] == 'cansaco')
    n, c, l = (obra(j) for j in (None, 'caprichoso', 'leve')); R['a Paciência caprichosa: 1 a mais de prumo na obra'] = c[0] == n[0] + 1 and c[1] == n[1] and f'prumo {c[0]}' in c[2]; R['a leve: a obra que fecha tira 1 a mais de cansaço'] = l[1] == n[1] + 1 and l[0] == n[0] and l[3] == n[3] - 1
    def bencao(j, quem): E, p = com('benzimento', j); descansa(E, pid); quieto(CT.benze, E, pid, [pid] + ali[:quem - 1]); return [CT.benzido(E, E['gente'][q]) for q in [pid] + ali[:quem - 1]]
    cabe = H.num('benzimento', 'pessoas', 2); R['o Benzimento forte: 1 a mais em cada um'] = bencao('forte', 2) == [x + 1 for x in bencao(None, 2)]; R['o largo: metade a mais de gente'] = len(ali) >= math.ceil(cabe * 1.5) and all(bencao('largo', math.ceil(cabe * 1.5))) and 'alcança' in (recusa(bencao, None, cabe + 1) or '') and 'alcança' in (recusa(bencao, 'largo', math.ceil(cabe * 1.5) + 1) or '')
    import provas_bancada as PB
    def risca(j): E, p = com('risco_talho', j); iid = PB.nasce(E, pid, 'arma', 3, familia='espada', efeitos=[{'chave': 'brasa'}, {'chave': 'gume'}, {'chave': 'expoe'}]); return CT.talho(E, pid, iid, so_conta=True), CT._vezes_mes(p), CT._usos_mes(E, p, 'brasa')[1]
    n, a, f = (risca(j) for j in (None, 'agudo', 'farto')); mais = lambda t: int(re.search(r'2d20 \+(\d+)', t[0]).group(1)); R['o Risco agudo: +2 no estudo'] = mais(a) == mais(n) + 2 and a[2] == n[2]; R['o farto: o talho abre uma obra a mais por mês'] = f[2] == n[2] + 1 and mais(f) == mais(n) and f[1] == f'{f[2]} vezes'
    E, pid = mundo(True, 'paciencia', grau=1); E['gente'][pid]['habilidades']['paciencia'].update(grau=2, marcas=H.MARCAS[2]); quieto(HB.sobe, E, pid); q = perguntas(E, 'pendor'); R['no Adepto ela pergunta'] = len(q) == 1 and 'CAPRICHOSA' in q[0]['opcoes']['a'] and 'LEVE' in q[0]['opcoes']['b']
    if q: quieto(turno.responde, E, f"{q[0]['n']}b"); t = quieto(EV.cumpre, E); R['e o comando a cumpre (sem falar em luta)'] = E['gente'][pid]['habilidades']['paciencia'].get('pendor') == 'leve' and 'A PACIÊNCIA, LEVE' in t and 'Na luta' not in t and not estado.valida(E)
    return _fim('EV18 AS QUE NÃO SÃO DE LUTA', R)


def ev19():
    """o número que a mesa diz é o que ele tem: o preço da poupada é o que a luta cobra, e a linha do grau que sobe traz o nome inteiro e os números com o jeito dentro"""
    R = {}; tc = getattr(H, 'TC', None); ks = todas() + [k for k in V.VIDA if EV.par(k)]; E, pid = mundo(True); p = E['gente'][pid]; mudou = 0
    for k in ks:
        for j in EV.par(k):
            p = E['gente'][pid]; p['habilidades'] = {k: reg(2, pendor=j, marcas=999)}; p['maestria'].update({x: 8 for x in [HB.caminho_hab(p, k), *(H.HABILIDADES[k]['armas'] or ())]}); g0 = H.HABILIDADES[k]['g']; m = ' '.join(HB.voce(E))
            if j == 'poupado' and k in H.ARTES:
                S = luta.nova([dict(estado.lutador(E, pid), controla=True, mana=9)], [estado.lutador(E, next(q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and q != pid))], inicio='perto', quieto=True); f = next(x for x in S['L'] if x.get('id') == pid); paga = HB._arte_custo(S, f, k, HB._arte_arma(S, f, k))[1]
                R[f'{k}: a mesa cobra o que a luta cobra ({paga} de Mana)'] = paga == H.ARTES[k]['mana'] - 1 and f'{paga} de Mana' in m and f"{H.ARTES[k]['mana']} de Mana" not in m; o = dict(k=k, nome=HB.nome(k), faz='um golpe'); EV.nas_ordens(S, f, [o]); R[f'{k}: nas ordens, o nome inteiro, e o preço sem conta por fazer'] = o['nome'] == EV.inteiro(k, j) and 'a menos' not in o['faz']
            L = quieto(HB.sobe, E, pid, k); t = L[0] if L else ''; quer = f"★ {HB.Nome(k).upper()}, {EV.flex(k, j).upper()}, SOBE: {HB.grau_diz(2)} → {HB.grau_diz(3)}"
            if tc: d = tc.diz(dict(H.HABILIDADES[k], g=EV.g_dele(k, j)), k, 2, 3); mudou += d != tc.diz(H.HABILIDADES[k], k, 2, 3); quer += f' ({d})' if d else ''
            R[f'{k} {j}: a subida' + ('' if t == quer else f' ("{t[:120]}")')] = t == quer and H.HABILIDADES[k]['g'] is g0 and (k not in H.ARTES or H.ARTES[k]['g'] is g0)
    if tc:                                                  # os números, ditos à mão
        for k, j, x in (('corte_brasa', 'fundo', '52% do dano por 3 → 60%'), ('pele_ferro', 'fundo', 'Defesa +6 → +7'), ('ameaca_surda', 'seco', '+3 → +4'), ('paciencia', 'leve', '2 → 3'), ('benzimento', 'largo', '5 → 6'), ('risco_talho', 'agudo', '+4 → +5')):
            E['gente'][pid]['habilidades'] = {k: reg(2, pendor=j, marcas=999)}; t = quieto(HB.sobe, E, pid, k)[0]; R[f'{k} {j}: {x}' + ('' if x in t else f' ("{t[:140]}")')] = x in t
        R['e o jeito muda o que ela diz'] = mudou >= 10
    return _fim('EV19 A MESA DIZ O NÚMERO DELE', R)


def _um_vivo(E, pid): return next(q for q, x in sorted(E['gente'].items()) if q != pid and x.get('estado') == 'vivo' and estado.onde(E, q) == estado.onde(E, pid))


def ev20():
    """o que a conferência quebrou, uma linha por defeito (cada uma caía antes do conserto)"""
    import catalogo, duelo as DU, ensino, random
    R = {}
    for o in ('tranco, fechado no guarda 1', 'tranco fechado em guarda 1 sempre', 'o tranco fechado, no guarda 1'):      # o apelido que a própria mesa oferece, com o jeito depois
        S, f, e = cena('tranco', None, nomes=()); e['nome'] = 'guarda 1'; f['pendor'] = {'tranco': 'fechado'}; f['evolui'] = True
        r = recusa(luta.ordem, S, f"{f['nome']}: fazer {o}"); d = f.get('decl') or {}; R[f'a ordem "fazer {o}"'] = r is None and (d.get('k'), d.get('alvo')) == ('tranco', 'guarda 1')
    # o "ainda não" do jeito
    for x in ('ainda não sei', 'não', 'depois eu vejo'):
        E, pid = mundo(True, 'corte_brasa'); quieto(HB.sobe, E, pid); quieto(turno.livre, E, perguntas(E)[0]['n'], x); r = recusa(EV.cumpre, E)
        R[f'"{x}" adia, e o turno não fica preso'] = r is None and not EV.recusa_fecha(E) and not E['gente'][pid]['habilidades']['corte_brasa'].get('pendor') and len(perguntas(E)) == 1
    E, pid = mundo(True, 'corte_brasa'); quieto(EV.escolhe, E, pid, 'corte_brasa', 'a'); r = recusa(EV.escolhe, E, pid, 'corte_brasa', 'b') or ''; R['o segundo jeito é recusado em português de mesa'] = 'já tem jeito' in r and 'evento' not in r
    for x, quer in (('não quero o fundo', None), ('não sei, talvez o fundo', None), ('b)', 'seguido')):
        E, pid = mundo(True, 'corte_brasa'); quieto(HB.sobe, E, pid); quieto(turno.livre, E, perguntas(E)[0]['n'], x); r = recusa(EV.cumpre, E); R[f'"{x}" não grava o contrário do que ele disse'] = E['gente'][pid]['habilidades']['corte_brasa'].get('pendor') == quer and ('não entendi' in (r or '')) == (quer is None)
    # o "sim" e o "agora não" da trança não viram nome, e a que está em treino se larga
    E0, pid = mundo(True, 'corte_brasa', 'passo_fantasma'); hb = E0['gente'][pid]['habilidades']; hb['corte_brasa']['pendor'] = 'fundo'; hb['passo_fantasma']['pendor'] = 'fechado'; _ganha(E0, pid, dict(corte_brasa=1, passo_fantasma=1), 3); quieto(HB.sobe, E0, pid)
    for x, quer in (('sim', None), ('agora não', None), ('depois', None), ('Depois da Queda', 'epois da Queda'), ('quero que se chame Raposa Velha', 'a Raposa Velha')):
        E = copy.deepcopy(E0); quieto(turno.livre, E, perguntas(E, 'tranca')[0]['n'], x); r = recusa(EV.cumpre, E); n = (E['gente'][pid]['marca'].get('tranca') or {}).get('nome'); R[f'a trança com a resposta "{x}"'] = (n is None and (x != 'sim' or 'falta o nome' in (r or ''))) if quer is None else (n or '').endswith(quer)
    if hasattr(EV, 'larga'): t = quieto(EV.larga, E, pid); quieto(HB.sobe, E, pid); R['a que está em treino se larga, e as duas ficam'] = 'fica pelo caminho' in t and not E['gente'][pid]['marca'].get('tranca') and {'corte_brasa', 'passo_fantasma'} <= set(E['gente'][pid]['habilidades']) and not perguntas(E, 'tranca') and not estado.valida(E)
    else: R['a que está em treino se larga'] = False
    # a que virou trança não volta pelo Eco de Golpe, e a luta fecha
    E, pid, ch = _trancado(nivel=40, mais=('eco_golpe',)); p = E['gente'][pid]; g = p['trancas'][0]['de'][0]; E['gente'][pid]['habilidades']['eco_golpe'] = reg(3); eco = []
    for dia in range(300, 330):
        E2 = copy.deepcopy(E); E2['relogio']['dia'] = dia; eco.append(recusa(catalogo.eco, E2, dict(L=[dict(id=pid, estado='pe', nome='Prova', eco={g: 3})]), [pid]))
    R['o Eco de Golpe não quebra a luta com a que virou trança'] = not any(eco); q = _um_vivo(E, pid); E['gente'][q].update(nivel=40, habilidades={'eco_golpe': reg(3)}); pegou = 0
    for dia in range(300, 330):
        E2 = copy.deepcopy(E); E2['relogio']['dia'] = dia; quieto(catalogo.eco, E2, dict(L=[dict(id=q, estado='pe', nome='x', eco={ch: 1})]), [q]); pegou += ch in E2['gente'][q]['habilidades']
    R['e ninguém pega a trança de um golpe só por ele'] = not pegou
    ks = set(E['gente'][pid]['habilidades']); r = recusa(HB.esquece, E, pid, ch) or ''; R['esquecer a trança avisa antes que é para sempre'] = 'para sempre' in r and 'mesmo' in r and set(E['gente'][pid]['habilidades']) == ks
    E3 = copy.deepcopy(E); R['e com a confirmação, ela se vai'] = recusa(HB.esquece, E3, pid, ch, True) is None and ch not in E3['gente'][pid]['habilidades'] and not estado.valida(E3)
    # o duelo e o ensino
    E['gente'][q]['habilidades'] = {g: reg(3)}; E['gente'][q]['lugar'] = p['lugar']; R['a que virou trança não se aposta'] = DU.tecnica_de(E, pid, q) != g; k2 = 'riposta'; E['gente'][q]['habilidades'][k2] = reg(3); R['e a outra, sim'] = DU.tecnica_de(E, pid, q) == k2
    olho = lambda usos: [(E.__setitem__('relogio', dict(E['relogio'], dia=d)), DU._quem_olhou(E, dict(L=[dict(id=pid, hab_usos=usos)]), pid, q)[0])[1] for d in range(300, 360)]; dia0 = E['relogio']['dia']; so_ela = olho({ch: 2}); com = olho({ch: 2, k2: 1}); E['relogio']['dia'] = dia0
    R['quem só olha um duelo não colhe a trança'] = not any(so_ela) and all(x is None or x[1] == k2 for x in com); R['e a comum, colhe'] = any(com)
    n = lambda k: HB.nome(k).split(' ', 1)[1]; r = recusa(ensino.pedido, E, pid, q, 'medio', f'que me ensine o {n(g)} sem cobrar') or ''; R['pedir que ensinem a que virou trança para antes do dado'] = 'já virou' in r and 'Nada rolou' in r
    R['e o pedido da outra segue'] = quieto(ensino.pedido, E, pid, q, H.FALA_ORDEM[-1], f'que me ensine a {n(k2)} sem cobrar') == ('tecnica', k2)
    # a volta atrás da que só a classe dá
    if EV.par('golpe_voto'):
        E, pid = mundo(True, 'golpe_voto'); E['gente'][pid]['habilidades']['golpe_voto']['pendor'] = EV.par('golpe_voto')[0]; q = _um_vivo(E, pid); E['gente'][q]['habilidades'] = {'golpe_voto': reg(4)}; o0 = H.HABILIDADES['golpe_voto']['origens']; m0 = prata(E)
        r = recusa(EV.volta, E, pid, 'golpe_voto', q, 1); R['a volta atrás vale para a que só a classe dá'] = r is None and H.HABILIDADES['golpe_voto']['origens'] == o0 and prata(E) == m0
    # a linha curta das ordens, o nome, o ver
    E, pid = mundo(True, 'passo_fantasma', 'corte_brasa'); hb = E['gente'][pid]['habilidades']; hb['passo_fantasma']['pendor'] = 'fechado'; hb['corte_brasa']['pendor'] = 'fundo'; E['gente'][pid]['mana'] = 9; S, f, e = _na_luta(E, pid); ops = {o['k']: o for o in agora.opcoes(S, f) if o.get('k')}; R['a linha das ordens diz o jeito, sem cortar'] = ops['passo_fantasma']['faz'].endswith(V.CURTA['fechado']) and ops['corte_brasa']['faz'].endswith(V.CURTA['fundo'])
    R['o nome com "sem voto" dentro é recusado'] = all('das ordens' in (EV.nome_ruim(E, EV.arruma_nome(x)) or '') for x in ('Golpe sem Voto', 'Corte sem Riposta')) and EV.nome_ruim(E, EV.arruma_nome('Voto de Sangue')) is None
    E, pid = mundo(True, 'corte_brasa', 'corte_fundo', 'passo_fantasma'); E['gente'][pid]['marca'] = dict(E['gente'][pid].get('marca') or {}, tranca=dict(de=['corte_brasa', 'corte_fundo'], nome='o Golpe da Prova', n=3), pares={'corte_brasa+corte_fundo': 3, 'corte_brasa+passo_fantasma': 3}); t = quieto(EV.ver, E, pid)
    R['em treino, o `ver` não oferece jeito nem trança com as que vão sumir'] = 'O Passo Fantasma (Adepto)' in t and 'O Corte de Brasa (Adepto)' not in t and 'evolui.py tranca' not in t
    x = dict(acerto=4, dano=1.2); R['a conta do teto vê a armadura furada, no tiro e com o Tranco'] = EV._forca(dict(x, quebra=.5), 'pequena', 'tiro') > EV._forca(x, 'pequena', 'tiro') and EV._forca(dict(x, tranco=1, quebra=.5), 'pequena') > EV._forca(dict(x, tranco=1), 'pequena')
    # quem usa a besta lê, já na pergunta que é para a vida, que a trança soma a metade nela
    E, pid = mundo(True, 'tiro_firme', 'corte_brasa'); p = E['gente'][pid]; diz = lambda b, *de: (p['maestria'].update(besta=b), EV._na_besta(p, EV._junta(*de)))[1]
    R['a pergunta avisa quem usa a besta que nela soma a metade'] = 'soma a metade' in diz(3, 'tiro_firme', 'dose_ruim') and not diz(0, 'tiro_firme', 'dose_ruim') and not diz(3, 'tiro_firme', 'tiro_certo') and not diz(3, 'corte_brasa', 'corte_fundo')
    S = next(x[0] for s in range(1, 60) if (x := faz('ombrada', 'seguido', seed=s))[4] > 0); t = '\n'.join(S['log']); R['o registro diz o jeito uma vez só'] = 'a Ombrada, seguida: 1 de fôlego volta' in t and 'seguida, seguida' not in t
    # a volta atrás pela metade: a mesa só a lembra enquanto ela ainda se faz
    E, pid = mundo(True, 'corte_brasa', 'corte_fundo'); q = _um_vivo(E, pid); p = E['gente'][pid]; p['habilidades']['corte_brasa']['pendor'] = 'fundo'; p['marca'] = dict(p.get('marca') or {}, pendor_treino=dict(chave='corte_brasa', mestre=q, n=4)); lembra = lambda **m: bool(EV.voce({**E, 'gente': {**E['gente'], **m}}))
    R['a MESA cala a volta atrás com o mestre morto, ou da técnica que se foi'] = lembra() and not lembra(**{q: dict(E['gente'][q], estado='morto')}) and not lembra(**{pid: dict(p, habilidades={'corte_fundo': reg(2)})})
    E, pid = mundo(True, 'corte_brasa', 'corte_fundo'); q = _um_vivo(E, pid); p = E['gente'][pid]; p['habilidades']['corte_brasa']['pendor'] = 'fundo'
    E4 = copy.deepcopy(E); E4['gente'][pid]['marca'] = dict(p.get('marca') or {}, tranca=dict(de=['corte_brasa', 'corte_fundo'], nome='o Golpe da Prova', n=3)); E5 = copy.deepcopy(E4); E5['gente'][pid]['habilidades'].pop('corte_fundo'); t = quieto(HB.esquece, E4, pid, 'corte_brasa'); quieto(EV.no_fecho, E5)
    R['esquecer uma das duas acaba com o treino da trança, e diz'] = 'o treino da trança se perdeu' in t and all(not x['gente'][pid]['marca']['tranca'] and not EV.voce(x) and not estado.valida(x) for x in (E4, E5))
    E['gente'][q]['habilidades'] = {'corte_brasa': reg(4)}; R['zero blocos não é treino'] = 'de 1 para cima' in (recusa(EV.volta, E, pid, 'corte_brasa', q, 0) or '') and 'de 1 para cima' in (recusa(EV._vez, '0', 5) or '')
    # a Mão que Estanca funda cura mais também quem ela levanta do chão
    def ergue(j):
        S, f, e = cena('estanca', j, gr=5); o = next((x for x in S['L'] if x['lado'] == f['lado'] and x is not f), None)
        if o is None: o = e; o['lado'] = f['lado']
        o.update(x=f['x'], pv=0, estado='caido', morte=[0, 0], curado=0); quieto(HB.ata, S, f, o['nome']); return o['estado'], o['pv'], o['pvmax']
    (e0, v0, m0), (e1, v1, _) = ergue(None), ergue('fundo'); R[f'a Mão que Estanca funda levanta com mais ({v0} e {v1} de {m0})'] = e0 == e1 == 'pe' and v1 == max(1, int(m0 * H.ESTANCA_LEVANTA * V.ESTANCA_FUNDO)) > v0
    return _fim('EV20 A CONFERÊNCIA', R)


def provas(n=200, so=None, todos=False):
    out = []
    for nome, f in (('EV1', ev1), ('EV2', ev2), ('EV3', ev3), ('EV4', ev4), ('EV5', ev5), ('EV6', ev6), ('EV7', ev7), ('EV8', ev8), ('EV9', ev9), ('EV10', ev10), ('EV11', ev11), ('EV12', ev12), ('EV13', ev13), ('EV14', lambda: ev14(n)), ('EV15', lambda: ev15(n, todos)), ('EV16', ev16), ('EV17', ev17), ('EV18', ev18), ('EV19', ev19), ('EV20', ev20)):
        if so and nome not in so: continue
        try: out.append(f())
        except SystemExit as e: out.append((nome, f'QUEBROU: {e}', False))
        except Exception as e: import traceback; out.append((nome, f'QUEBROU: {type(e).__name__}: {e} · ' + ' · '.join(x.strip()[:160] for x in traceback.format_exc().splitlines()[-7:-1]), False))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]; so = next((x[3:].upper().split(',') for x in a if x.startswith('so=')), None)
    res = provas(next((int(x) for x in a if x.isdigit()), 200), so, 'todos' in a)
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
