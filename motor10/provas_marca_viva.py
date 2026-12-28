#!/usr/bin/env python3
"""provas_marca_viva.py — área 16, parte 2: A MARCA. Sinal, olhar, dizer, falsa, quebrador, voltas, dilemas, a costura e a peça que não mata.
Uso: python3 provas_marca_viva.py [-v] (cerca de 1 minuto). Nada toca o save: mundo gerado em memória, gravado só em pasta temporária."""
import collections, contextlib, copy, io, json, os, pickle, random, re, secrets, sys, tempfile, time
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_marca_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(16); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import estado, gera, cria, peso, etapa_variedade, itens, luta, oficio, ganchos as G
import oficina_viva as O, marca_viva as X, tabelas_marca_viva as T
import ato

ERROS = []; T0 = time.process_time()
LONGA = 'longa' in sys.argv
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, f'[{time.process_time() - T0:.0f} s]' if '-v' in sys.argv else '', flush=True); ERROS.append(n) if not ok else None
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)

_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E); q(etapa_variedade.entra, _E, frentes=('reinos', 'terras', 'alma', 'tramas', 'oficina_viva'))
EU = estado.eu(_E); _E['_novos'] = []; _B = pickle.dumps(_E)


def mundo():
    E = pickle.loads(_B); estado.da_etapa_registra(E); return E
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def lid(E): return E['gente'][EU]['lugar']
def lugares(E): return sorted(l for l, x in E['lugares'].items() if x.get('pop'))
def povo(E, l=None, menos=()):
    l = l or lid(E); return [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == l and not p.get('jogador') and k not in menos and (p.get('idade') or 30) >= 18]
def rico(E, k, n):
    l = max(lugares(E), key=lambda x: (E['lugares'][x].get('estoque') or {}).get('prata', 0)); n = min(n, int(E['lugares'][l]['estoque']['prata']))
    ap(E, ['estoque', l, 'prata', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n])
def peca(E, dono=None, tipo='arma', cat=1, feito=EU, onde=None, **mais):
    if tipo == 'arma': mais.setdefault('familia', 'espada')
    if tipo == 'armadura': mais.setdefault('material', 'metal'); mais.setdefault('cobre', ['tronco'])
    reg = itens.item(tipo, cat, feito_por=feito, dia=E['relogio']['dia'], **mais); reg['dono' if dono else 'onde'] = dono or onde or lid(E)
    iid = f"i{E['itens']['seq'] + 1:04d}"; ap(E, ['item', 'nasce', reg]); return iid
def prata(E): import reinos; return round(reinos.prata_total(E), 6)
def poe(E, k, v): ap(E, ['mundo', 'oculto', k, 'poe', v])
def campo(E, iid, c): return X._peca(E, iid, c)
def passa(E, dias):
    """o relógio anda pelo gravador, e a área recebe o dia e o mês na ordem em que a virada os chama (o mundo inteiro virando junto é a varredura das oficinas, C11)"""
    for _ in range(dias):
        ap(E, ['relogio', 6])
        X._ap(E, X.dia(E), 'o dia da marca')
        if (E['relogio']['dia'] - 1) % 28 == 3: e_ = X.mes(E); X._ap(E, e_, 'o mes da marca'); X.conserta_mes(E, {f[1] for f in e_ if f[0] == 'item'})
def folga(E):
    """o descanso de verdade: come da carga e dorme até o corpo aguentar outra vez"""
    for _ in range(6):
        c = E['gente'][EU]['corpo']
        if c['fome'] and E['gente'][EU]['carga'].get('comida', 0) < 1: ap(E, ['pessoa', EU, 'carga.comida', 'soma', 6])
        if c['fome']: q(ato.comer, E, EU, da_carga=True)
        if c['sono'] <= 1 and c['cansaco'] <= 1: return
        try: q(ato.dormir, E, EU, 3)
        except SystemExit: q(ato.dormir, E, EU, 3, chao=True)      # sem prata para a cama, dorme-se no chão, como o jogo manda


# 1. dois fatos num evento só; o dizer nasce, anda para o vizinho e cai
E = mundo(); i = peca(E, povo(E)[0])
ef = X.fato_ef(E, i, 'salvou', lid(E), povo(E)[0]); ef += X.fato_ef(E, i, 'quebrada', lid(E), povo(E)[0], ja=ef); X._ap(E, ef, 'x')
a = [f['k'] for f in campo(E, i, 'fatos')]; d0 = X.dizer(E, lid(E))
passa(E, 60); viz = [l for l in X._pracas(E) if l != lid(E)]; passa(E, 300)
meta(1, a == ['salvou', 'quebrada'] and d0 and viz and not X.dizer(E, lid(E)) and not estado.valida(E), f'fatos {a}; dizer na hora {d0}; chegou a {len(viz)} vizinhos; sem fato novo some')

# 2. os gestos do sinal e o que o mundo lê
E = mundo(); i = peca(E, EU, sinete='martelo'); vistos = []
avisa_ = {}
for g in (['poe'], ['tira'], ['costura'], ['segundo', 'Ferro', 'Cego'], ['muda']):
    folga(E); b_ = (E['relogio']['dia'], E['relogio']['bloco']); r = q(X.c_sinal, E, [i] + g)
    if g[0] in ('segundo', 'muda'): avisa_[g[0]] = '8 blocos' in r and 'Nada mudou' in r and b_ == (E['relogio']['dia'], E['relogio']['bloco']); r = q(X.c_sinal, E, [i] + g + ['sim'])
    for _ in range(9):
        if 'PAROU' not in r: break
        folga(E); r = q(X.c_sinal, E, [i] + g)      # continuar não pede sim
    print('     ', r) if '-v' in sys.argv else None; vistos.append((g[0], X.sinal(E, i), estado.sinal(E, E['itens']['itens'][i])))
j = peca(E, EU); ok = [v[1] for v in vistos] == ['sinal', 'nenhum', 'nenhum', 'segundo', 'segundo'] and estado.raspada(E, E['itens']['itens'][j]) is False
meta(2, ok and all(avisa_.values()) and len(avisa_) == 2 and not estado.valida(E), f'gesto/campo/estado.sinal: {vistos}; os de 8 blocos avisam antes: {avisa_}')

# 3. olhar: a chance dita é a medida; a mesma tela nas duas
E = mundo(); i = peca(E, EU); poe(E, f'peca/{i}.sinal', 'sinal'); k = povo(E)[0]; f = peca(E, EU, feito=k); poe(E, f'falsa/{f}', dict(de=k, imita=EU, dia=1, vestigios=['golpe', 'peso'])); poe(E, f'peca/{f}.sinal', 'sinal')
c, _ = X.chance_olha(E, i); import teste
n = sum(teste.rola_cem(E, 'x', c)['passou'] for _ in range(2000)); E['turno']['dados'].clear()
t = []
for x in (i, f):
    E2 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E2); secrets.randbelow = lambda m: m - 1; t.append(re.sub(r'#\d+', '#', q(X.c_olha, E2, [x])).split('\n')[-2:]); secrets.randbelow = lambda m: _R.randrange(m)
meta(3, abs(n / 20 - c * 100) <= 2.5 and t[0] == t[1] and '?' in ' '.join(t[0]), f'chance {round(c*100)}%, medida {n/20}%; no erro a peça dele e a falsa mostram o mesmo: {t[0] == t[1]}')


# 3b. a cópia de verdade (_faz_falsa), na mão dele: toda tela a diz igual à obra dele, até o olhar acertar
E = mundo(); k = povo(E)[0]; rico(E, k, 200); import tabelas_materiais as TMAT; m_ = peca(E, EU, tipo='escudo', sinete=EU); E['itens']['itens'][m_].update(materia_de=next(x for x, y in TMAT.MATERIAL.items() if y['base'] == 'metal' and y['cat'] == 1)); poe(E, f'peca/{m_}.sinal', 'sinal'); ap(E, ['estoque', lid(E), 'metal:1', 'soma', 6])
poe(E, 'oficina/imitador', dict(pid=k, cara='fome', vestigios=['golpe', 'peso'], fase=1, desde=1, prox=1, falsas=[], provas=[], vistas=[], cidade=lid(E), fim=None, respondeu=None))
ef, f_ = X._faz_falsa(E); X._ap(E, ef, 'a falsa'); ap(E, ['item', f_, 'dono', 'poe', EU], ['item', f_, 'onde', 'poe', None])
def telas(E, i):
    it = E['itens']['itens'][i]; E2 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E2); secrets.randbelow = lambda n: n - 1
    olha = q(X.c_olha, E2, [i]); secrets.randbelow = lambda n: _R.randrange(n)
    g = []
    for gesto in ('poe', 'costura'):
        E3 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E3); ap(E3, ['mundo', 'oculto', f'lamina.{i}', 'poe', dict(dia=1)])
        try: g.append(q(X.c_sinal, E3, [i, gesto]))
        except SystemExit as x: g.append(str(x))
    linha = [l for l in q(X.c_marca, E, []).split('\n') if f'- {i} ' in l]
    return [re.sub(r'\bi\d{4}\b', 'ID', str(x)) for x in [itens._janela_mundo(E, it), X._diz(E, it), linha, olha, g, X._preco(100, E, lid(E), it)]]
ta, tf = telas(E, m_), telas(E, f_); dif = [n for n, a, b in zip(('janela', 'nome', 'marca', 'olha no erro', 'gestos', 'preço'), ta, tf) if a != b]
secrets.randbelow = lambda n: 0; r = q(X.c_olha, E, [f_]); secrets.randbelow = lambda n: _R.randrange(n); depois = itens._janela_mundo(E, E['itens']['itens'][f_])
meta('3b', not dif and 'Não é sua' in r and E['gente'][k]['nome'] in depois and 'não é sua' in depois and not estado.valida(E), f'telas diferentes entre a obra e a cópia: {dif}; depois de reconhecida a janela diz: {depois.splitlines()[-1]!r}')


# 4 a 8. a luta
def lutador(nome, cat=1, **mais):
    import vila_teste as V, tabelas_criaturas as TC
    from provas import veste
    c = V.COMECOS['guerreiro']
    d = veste(dict(nome=nome, nivel=TC.REF[cat], atributos=dict(c['atributos']), maestria=dict(c['maestria']), equip={}), arma=('espada', cat), armadura=('malha', cat), escudo=cat, elmo=False)
    d.update(mais); return d
def monta(ov, fa, fb, quem='A', **kw):
    S = luta.nova([fa], [fb], quieto=True, var=True, **kw); a, b = S['L'][0], S['L'][1]
    a['id'], b['id'] = 'pA', 'pB'
    if ov is not None: ov(S, a, b)
    return S
def mede(ov, cb=1, ca=1, n=200):
    luta.semente(5); va = 0
    for _ in range(n):
        S = monta(ov, lutador('A', ca), lutador('B', cb)); luta.corre(S); va += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * va / n
def com_peca(quem, **ov):
    def f(S, a, b):
        x = a if quem == 'a' else b; S.setdefault('ov', {})[x['arma']['item']] = dict(ov)
    return f
S = monta(None, lutador('A'), lutador('B')); _R.seed(3); luta.corre(S); l1 = S['log']
S = monta(None, lutador('A'), lutador('B')); E4 = mundo(); C = {}; _R.seed(3); G.avisa('luta.cenario', E4, S, C); luta.corre(S)
meta(4, 'ov' not in S and S['log'] == l1, 'luta sem peça dele: nem a chave nasce, e os dados são os mesmos')
m = {}
for nome, cat in (('Rara', 2), ('Épica', 3)):
    b0 = mede(None, cat, cat); m[nome] = (b0, mede(com_peca('b', de='pA'), cat, cat) - b0, mede(com_peca('b', de='pA', costura=1), cat, cat) - b0)
meta(5, all(0 <= o <= 14 and -2 <= c <= 20 for _, o, c in m.values()), 'A contra B em pontos de vitória (base, própria obra na mão do outro, mais a costura): ' + '; '.join(f'{k} {b0:.1f} +{o:.1f} +{c:.1f}' for k, (b0, o, c) in m.items()))

S = monta(com_peca('b', de='pA', costura=1), lutador('A', controla=True), lutador('B'), inicio='colado'); a, b = S['L'][0], S['L'][1]
fora = G.primeiro('luta.ordem', S, a, 'chamar costura em B')
op = [o for o in (G.junta('luta.opcoes', S, a) or []) if o['k'] == 'ov:costura']
ac = S['ordens'].get('A', {}).get('ac'); antes = b['arma']['dado']
for _ in range(40):
    G.algum('luta.acao', S, a, ('ov_costura', 'B', b['arma']['item']))
    if S.get('martelada'): break
    b['pv'] = b['pvmax']; b['estado'] = 'pe'; b['chao'] = False
try: outro = str(G.primeiro('luta.ordem', S, a, 'chamar outro'))
except SystemExit as x: outro = str(x)
meta(6, fora == '' and op and ac and S.get('martelada') == {b['arma']['item']: 'costura'} and b['arma']['dado'] != antes and 'costura' not in outro,
     f'ordem aceita, opção na tela, martelada dada, dado {antes} -> {b["arma"]["dado"]}; o "chamar NOME" da área 2 continua com ela')
S2 = pickle.loads(pickle.dumps(S)); import json
try: json.dumps({k: S[k] for k in ('ov', 'martelada', 'ordens')}); ok = True
except TypeError: ok = False
meta(7, ok and S2['ov'] == S['ov'], 'ov e martelada são JSON e sobrevivem a gravar no meio da luta')

mortes = caidos = 0; luta.semente(11)
for _ in range(300):
    S = monta(com_peca('a', nao_mata=True), lutador('A'), lutador('B')); luta.corre(S); e = S['L'][1]; mortes += e['estado'] == 'morto'; caidos += e['estado'] != 'pe' and e['estado'] != 'morto'
S = monta(com_peca('a', nao_mata='meia'), lutador('A'), lutador('B')); w = S['L'][0]['arma']; e = S['L'][1]; m = sum(X.manso(S, e, w) for _ in range(2000)) / 20
meta(8, mortes == 0 and caidos > 60 and abs(m - 75) < 4 and not X.manso(S, dict(e, tracos=['sem vida']), w), f'em 300 lutas: {mortes} mortes pela peça que não mata, {caidos} caídos vivos; meia segura {m:.0f}%; sem vida é destruído')


# a peça tomada: a mão muda, o mês vê
E = mundo(); P = povo(E); i = peca(E, P[0], sinete='m'); X._ap(E, X._troca_ef(E, i, P[0], []), 'x'); ap(E, ['pessoa', P[1], 'papel', 'poe', 'ladino'], ['item', i, 'dono', 'poe', P[1]]); X._ap(E, X.mes(E), 'x')
f_ = (campo(E, i, 'fatos') or [{}])[-1]; y_ = [y[1] for y in X._voltas_prontas(E)]
meta('8b', f_.get('k') == 'tomada' and f_.get('contra') == P[0] and 'a_venda' in y_ and not estado.valida(E), f"roubada: fato {f_.get('k')}, voltas prontas {sorted(set(y_))}")


# 9 e 10. falsário e quebrador: a prata não muda
def fama(E):
    for _ in range(4): peca(E, povo(E)[0], sinete='m')
    poe(E, f'oficina/praca/{lid(E)}', dict(diz=dict(aguenta=4), visto=E['relogio']['dia'])); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4])
nasc = []; falsas = 0; igual = True; roladas = []
for s in range(4):
    _R.seed(s); E = mundo(); fama(E); p0 = prata(E)
    for l in lugares(E):
        if (E['lugares'][l].get('estoque') or {}).get('metal:1', 0) < 20: ap(E, ['estoque', l, 'metal:1', 'soma', 20])
    for k, p in list(E['gente'].items()):
        if p.get('papel') == 'ferreiro' and p['estado'] == 'vivo': ap(E, ['pessoa', k, 'maestria.forja', 'poe', 2])
    for l in lugares(E)[:1]:
        for _ in range(3): peca(E, onde=l)
    v0 = set(estado.valida(E)); X._ap(E, X._nasce_imitador(E), 'x'); x = X._imitador(E); nasc.append(bool(x))
    if x:
        rico(E, x['pid'], 200); p0 = prata(E)
    passa(E, 90); x = E['mundo']['oculto'].get('oficina/imitador') or {}; falsas += len(x.get('falsas') or ())
    if prata(E) != p0 or set(estado.valida(E)) - v0 or E.get('_ov_falhas'): igual = False
    for f in (x.get('falsas') or [])[:1]:
        X._ap(E, X._rola_falsa(E, f, lid(E), EU), 'x'); roladas.append(X._rola_falsa(E, f, lid(E), EU) == [])
meta(9, any(nasc) and falsas > 0 and igual and all(roladas), f'4 sementes: nasceu em {sum(nasc)}; {falsas} peças falsas; prata igual e estado válido: {igual}; a falha rola uma vez: {all(roladas)}')
E = mundo(); fama(E); k = povo(E)[0]; import lacos_var; X._ap(E, lacos_var.farpa_ef(E, k, 'mao_armada', 3), 'x')
for _ in range(4): peca(E, onde=lid(E))
p0 = prata(E); X._ap(E, X._nasce_quebrador(E), 'x'); y = X._quebrador(E); passa(E, 140); y2 = E['mundo']['oculto'].get('oficina/quebrador') or {}
E['turno']['notas'] = []
meta(10, bool(y) and prata(E) == p0 and not estado.valida(E) and y2.get('quebradas') and X._nasce_quebrador(E) == [], f"quebradas {len(y2.get('quebradas') or [])} em 140 dias; prata igual; não nasce outro no mesmo ano; fase {y2.get('fase')}")


# 11. cada (chave, letra) das voltas e dos dilemas
def cenario_volta(E, k):
    P = povo(E); d, o, z = P[0], P[1], P[2]
    for x in (d, o, z): rico(E, x, 120)
    rico(E, EU, 900); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 6], ['pessoa', EU, 'carga.metal:1', 'soma', 6])
    i = peca(E, None if k == 'altar' else d, 'arma' if k in ('inocente', 'juizo', 'bandeira') else 'escudo', material='madeira') if k != 'altar' else peca(E, onde=lid(E), tipo='escudo', material='madeira')
    ap(E, *[['pessoa', EU, f'carga.{b}', 'soma', n] for b, n in oficio.materia_de(E['itens']['itens'][i]).items()])      # a matéria de outra igual, para a letra c
    reg = dict(k=k, iid=i, quem=d, xid='x', eu=EU, dia=E['relogio']['dia'], outro=o, lid=lid(E), aprendiz=z, culpado=o, morto=o, contra=o, motivo_='obra')
    return reg
def tela(E, r): return (tuple(r), pickle.dumps((E['gente'][EU], {k: (v['moedas'], v.get('lacos'), v.get('memoria')) for k, v in E['gente'].items()}, E['itens'], E['mundo']['oculto'])))
ruins = []; iguais = []
for k in T.VOLTAS:
    saidas = []
    for l in 'abcz':
        for caso in (('normal', 'dono_morto', 'sem_prata') if l in 'ac' and LONGA else ('normal', ('dono_morto', 'sem_prata')[(list(T.VOLTAS).index(k) + (l == 'c')) % 2]) if l in 'ac' else ('normal',)):
            E = mundo(); reg = cenario_volta(E, k)
            if caso == 'dono_morto' and reg['iid']: ap(E, ['pessoa', reg['quem'], 'estado', 'poe', 'morto'])
            if caso == 'sem_prata':
                n = E['gente'][reg['quem']]['moedas']; ap(E, ['pessoa', reg['quem'], 'moedas', 'soma', -n], ['estoque', lid(E), 'prata', 'soma', n])
            p0 = prata(E)
            try:
                r = q(X.resolve, E, 'volta', reg, l)
                if prata(E) != p0 or estado.valida(E) or E.get('_ov_falhas'): ruins.append((k, l, caso, E.get('_ov_falhas') or estado.valida(E)[:2] or 'prata'))
            except Exception as x: ruins.append((k, l, caso, repr(x))); continue
            except SystemExit as x: ruins.append((k, l, caso, str(x))); continue
            if caso == 'normal' and any('já não cabe' in x_ for x_ in r): ruins.append((k, l, 'não coube', r))
            if caso == 'normal' and l != 'z': saidas.append(tuple(r))
    if len(set(saidas)) < 3: iguais.append(k)
meta('11a', not ruins and not iguais, f'{len(T.VOLTAS)} voltas x 4 letras x 3 casos: {len(ruins)} falhas {ruins[:4]}; letras iguais: {iguais}')
ruins = []; n_entregas = 0
for k, d_ in T.DILEMAS.items():
    for l in 'abcz':
        E = mundo(); p = povo(E)[0]; rico(E, p, 200); rico(E, EU, 100); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4])
        for b in ('metal:0', 'metal:1', 'carvão', 'madeira:0', 'couro:0', 'comida'): ap(E, ['pessoa', EU, f'carga.{b}', 'soma', 10])
        reg = dict(k=k, de=p, lugar=lid(E), prata=20, xid='x', eu=EU, dia=E['relogio']['dia']); poe(E, 'oficina/dilema', dict(aberto=reg)); p0 = prata(E)
        try:
            poe(E, 'oficina/dilema', dict(aberto=None)); q(X.resolve, E, 'dilema', reg, l)
            reg2 = X._aberto(E)
            if reg2:
                words = list(X._bigorna(reg2))      # as palavras desta letra
                for w in (words + ['recusa'] if l == 'a' or (l == 'b' and k in ('os_dois', 'nao_mata')) else words[-1:]):
                    E2 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E2)
                    ids = []
                    if not d_['custo'] if 'custo' in d_ else True:
                        if not d_.get('custo'):
                            tipos, cat = d_['peca']; ids = [peca(E2, EU, tipos[0], cat, **(dict(familia=d_['familia']) if d_.get('familia') else {})) for _ in range(X._quantas(reg2))]
                    r = q(X.c_entrega, E2, ids + [f'como={w}']); n_entregas += 1
                    if prata(E2) != p0 or E2.get('_ov_falhas') or X._aberto(E2): ruins.append((k, l, w, E2.get('_ov_falhas') or r[:60]))
                    for dia_, vk, dados in (E2['mundo']['oculto'].get('oficina/dilema') or {}).get('vem') or []:
                        ef, L = X.vem(E2, vk, dados); X._ap(E2, ef, 'x')
                        if prata(E2) != p0 or E2.get('_ov_falhas'): ruins.append((k, l, w, 'vem', E2.get('_ov_falhas')))
                        if dados.get('quem'):
                            ap(E2, ['pessoa', dados['quem'], 'estado', 'poe', 'morto']); X.vem(E2, vk, dados)
                    if estado.valida(E2): ruins.append((k, l, w, estado.valida(E2)[:2]))      # uma vez por entrega, com o que veio depois já posto
            if prata(E) != p0 or not reg2 and estado.valida(E) or E.get('_ov_falhas'): ruins.append((k, l, E.get('_ov_falhas') or estado.valida(E)[:2] or 'prata'))
        except Exception as x: import traceback; ruins.append((k, l, repr(x), traceback.format_exc().splitlines()[-3]))
        except SystemExit as x: ruins.append((k, l, str(x)))
meta('11b', not ruins and n_entregas > 30, f'{len(T.DILEMAS)} encomendas x 4 letras, {n_entregas} entregas na bigorna e o que vem depois: {len(ruins)} falhas {ruins[:4]}')

# 11d. o SAVE inteiro depois da entrega e do que vem depois: nenhuma letra aceita é igual a outra em efeito
def estado_de(E):
    oc = {k: v for k, v in E['mundo']['oculto'].items() if k not in ('oficina/dilema', 'oficina/ritmo')}
    return pickle.dumps(({k: (v['moedas'], v.get('lacos'), v.get('afeto'), v.get('memorias'), v.get('memoria'), v.get('estado')) for k, v in E['gente'].items()}, E['itens']['itens'], {l: x.get('estoque') for l, x in E['lugares'].items()}, oc))
iguais_s = []; vistas_s = 0
for k, d_ in T.DILEMAS.items():
    saidas = {}
    for l in X.ACEITA[k]:
        E = mundo(); P = povo(E); p = P[0]; rico(E, p, 100); rico(E, P[1], 100); rico(E, P[2], 100); rico(E, EU, 100); ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4])
        for b in ('metal:0', 'metal:1'): ap(E, ['pessoa', EU, f'carga.{b}', 'soma', 10])
        ids = [peca(E, EU, d_['peca'][0][0], d_['peca'][1], **(dict(familia=d_['familia']) if d_.get('familia') else {})) for _ in range(X._precisa(k, l))] if d_.get('peca') else []
        q(X.resolve, E, 'dilema', dict(k=k, de=p, lugar=lid(E), prata=20, xid='x', eu=EU, dia=E['relogio']['dia']), l)
        if not X._aberto(E): continue
        q(X.c_entrega, E, ids + [f"como={list(X._bigorna(X._aberto(E)))[0]}"])
        def tudo():
            for _ in range(12):
                v = (E['mundo']['oculto'].get('oficina/dilema') or {}).get('vem') or []
                if not v: return
                _, vk, dados = v[0]; poe(E, 'oficina/dilema.vem', v[1:]); ef, L_ = X.vem(E, vk, dados); X._ap(E, ef, 'x')
                if k == 'cova' and dados.get('quem'): ap(E, ['pessoa', dados['quem'], 'estado', 'poe', 'morto'])
        tudo(); saidas[l] = estado_de(E); vistas_s += 1
        if estado.valida(E) or E.get('_ov_falhas'): iguais_s.append((k, l, 'estado'))
    iguais_s += [(k, a, b) for i, a in enumerate(sorted(saidas)) for b in sorted(saidas)[i + 1:] if saidas[a] == saidas[b]]
meta('11d', not iguais_s and vistas_s >= 20, f'{vistas_s} letras aceitas levadas até o fim; pares com o save igual: {iguais_s}')

# 11e. a letra de vários blocos começada em cada um dos 6 blocos do dia: a paga e a matéria saem uma vez só, mesmo com o dia virando no meio
ruins = []; viradas = 0
for k in ('santo', 'pagina'):
    for b in range(6):
        E = mundo(); p = povo(E)[0]; rico(E, p, 200); ap(E, ['pessoa', EU, 'carga.metal:1', 'soma', 6], ['pessoa', EU, 'carga.comida', 'soma', 20], ['relogio', (b - E['relogio']['bloco']) % 6 or 6]); poe(E, 'oficina/ritmo', {})
        xid = q(X.abre_porta, E, dict(area='dilema', k=k, dados=dict(de=p), passo='dilema')); paga = E['mundo']['oculto']['oficina/dilema']['aberto']['prata']
        m0 = E['gente'][EU]['moedas']; c0 = E['gente'][EU]['carga']['metal:1']; d0 = E['relogio']['dia']
        r = q(O.c_responde, E, EU, [xid, 'b']); viradas += E['relogio']['dia'] > d0
        dp = E['gente'][EU]['moedas'] - m0; dm = c0 - E['gente'][EU]['carga'].get('metal:1', 0)
        if dp != paga or dm != (2 if k == 'santo' else 0) or estado.valida(E) or (E['mundo']['oculto'].get('oficina/dilema') or {}).get('aberto'): ruins.append((k, b, dp, paga, dm, r[-80:]))
meta('11e', not ruins and viradas >= 4, f'santo b e pagina b nos 6 blocos ({viradas} viraram o dia): {ruins[:3]}')

# as que só perguntam: o b não aceita, a porta volta com a, c e z
E = mundo(); poe(E, 'oficina/ritmo', {}); p = povo(E)[0]; rico(E, p, 100); reg = dict(k='nao_mata', de=p, lugar=lid(E), prata=20, xid='x', eu=EU, dia=E['relogio']['dia']); r_ = q(X.resolve, E, 'dilema', reg, 'b')
a_ = (E['mundo']['oculto'].get('oficina/dilema') or {}).get('aberto') or {}; ops_ = (E['mundo'].get('caixa') or {}).get(a_.get('xid'), {}).get('opcoes')
meta('11c', a_ and not a_.get('letra') and sorted(ops_ or ()) == ['a', 'c', 'z'] and not estado.valida(E), f'o b pergunta e a porta volta com {sorted(ops_ or ())}')


# 13 e 14. o que a porta não diz; sem sinal, a volta não sabe de quem é
E = mundo(); d = povo(E)[0]; i = peca(E, d, 'escudo', material='madeira', sinete='m'); X._ap(E, X.fato_ef(E, i, 'salvou', lid(E), d), 'x'); passa(E, 14)
c1 = [y[1] for y in X._voltas_prontas(E)]; poe(E, f'peca/{i}.sinal', 'nenhum'); c2 = [y[1] for y in X._voltas_prontas(E)]
poe(E, f'peca/{i}.sinal', 'sinal'); cand = X.candidata(E); xid = X.abre_porta(E, cand) if cand else None
cx = str((E['mundo'].get('caixa') or {}).get(xid))
meta(13, 'salvou' in c1 and c2 == [] and cand and xid and not re.search(r'\bsalvou\b|motivo_|quebr(ou|ada) por', cx), f'com sinal {c1}, raspada {c2}; a porta abre ({cand and cand["k"]}) sem dizer o nome da volta')


# 17. o uso no mundo: três anos com 24 obras fora. As perdas têm teto no ano e se dizem todas; o dono paga o conserto; a prata é a mesma
E = mundo(); L_ = lugares(E); fora_ = []
for n_, k in enumerate([k for l in L_ for k in povo(E, l)[:3]][:24]): fora_.append(peca(E, k, 'escudo' if n_ % 3 else 'arma', n_ % 3, sinete='m')); rico(E, k, 60)
poe(E, 'oficina/ritmo', {}); p0 = prata(E); d_0 = E['relogio']['dia']; quando = {'a partiu no uso': [], 'a tomou de': []}; espera_ = 0; ditas = 0; consertos = 0; vistos_h = 0
for m_ in range(39):
    ap(E, ['relogio', 28 * 6]); E['turno']['notas'] = []; n0 = set(E['mundo']['noticias']); q_a = {k: len(v) for k, v in quando.items()}
    e_ = X.uso_mes(E); X._ap(E, e_, 'x'); X.conserta_mes(E, {f[1] for f in e_ if f[0] == 'item'}); hoje_ = f"Dia {E['relogio']['dia']}: "
    for i in fora_:
        for h in E['itens']['itens'][i]['historia']:
            if h.startswith(hoje_): [quando[t].append(E['relogio']['dia']) for t in quando if t in h]; consertos += 'mandou consertar' in h
    ditas += sum('partiu' in t or 'Tomaram' in t for t in E['turno']['notas']) + sum('partiu' in x['texto'] or 'tomaram' in x['texto'] for k, x in E['mundo']['noticias'].items() if k not in n0)
    espera_ = max(espera_, sum(E['itens']['itens'][i]['dur'][0] == 0 for i in fora_))
teto = lambda L, n: all(sum(a <= b < a + 364 for b in L) <= n for a in L)
perdas_ = sum(map(len, quando.values()))
meta(17, teto(quando['a partiu no uso'], T.NUM['quebras_ano']) and teto(quando['a tomou de'], T.NUM['tomadas_ano']) and 4 <= perdas_ and ditas == perdas_ and consertos >= 10 and espera_ <= 4 and prata(E) == p0 and not estado.valida(E),
     f"em 3 anos, {len(fora_)} obras fora: {len(quando['a partiu no uso'])} partidas e {len(quando['a tomou de'])} tomadas, {ditas} ditas; {consertos} consertos pagos; no pior mês, {espera_} partidas; prata igual: {prata(E) == p0}")

# 18. à venda e bandeira: só a peça que alguém TOMOU. A dada, a comprada e a herdada são de quem as tem
r_ = {}
for como in ('dada', 'comprada', 'deixada', 'tomada'):
    E = mundo(); P = povo(E); i = peca(E, P[0], sinete='m'); poe(E, f'peca/{i}.dono', P[0]); d_ = E['relogio']['dia']; ap(E, ['pessoa', P[1], 'papel', 'poe', 'ladino'], ['item', i, 'dono', 'poe', P[1]])
    if como in ('dada', 'comprada'): poe(E, f'lamina.{i}', dict(como=como, quem=P[1], dia=d_, onde=lid(E)))
    if como == 'deixada': ap(E, ['item', i, 'historia', 'junta', f"Dia {d_}: {E['gente'][P[0]]['nome']} a deixou a {E['gente'][P[1]]['nome']}"])
    X._ap(E, X.mes(E), 'x'); r_[como] = 'a_venda' in [y[1] for y in X._voltas_prontas(E)] or any(f['k'] == 'tomada' for f in campo(E, i, 'fatos') or [])
meta(18, r_ == dict(dada=False, comprada=False, deixada=False, tomada=True), f'na mão de um ladino, vira roubada: {r_}')

# 19. o serviço começado no último bloco do último dia não vence na bigorna
r_ = {}
for k, w in (('ferros', 'justo'), ('santo', 'tudo'), ('pagina', 'certa'), ('prego', 'cumpre')):
    E = mundo(); p = povo(E)[0]; rico(E, p, 200); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 9], ['pessoa', EU, 'carga.metal:1', 'soma', 9], ['relogio', 5 - E['relogio']['bloco']]); d_ = E['relogio']['dia']; E['turno']['notas'] = []
    poe(E, 'oficina/dilema', dict(aberto=dict(k=k, de=p, lugar=lid(E), prata=9 if T.DILEMAS[k]['x'] else 0, letra='a', ate=d_, eu=EU, xid='x', dia=d_), fim=[], vem=[])); m0 = E['gente'][EU]['moedas']; p0 = prata(E)
    t = q(X.c_entrega, E, [f'como={w}']); y = E['mundo']['oculto']['oficina/dilema']
    r_[k] = E['relogio']['dia'] > d_ and t.startswith('Entregue') and E['gente'][EU]['moedas'] - m0 == (9 if T.DILEMAS[k]['x'] else 0) and not y.get('aberto') and [f[3] for f in y['fim']] == [w] and not any('Venceu' in x for x in E['turno']['notas']) and prata(E) == p0
E = mundo(); p = povo(E)[0]; d_ = E['relogio']['dia']; poe(E, 'oficina/dilema', dict(aberto=dict(k='ferros', de=p, lugar=lid(E), prata=0, letra='a', ate=d_ - 1, eu=EU, xid='x', dia=d_ - 9), fim=[], vem=[])); X._ap(E, X.dia(E), 'x')
meta(19, all(r_.values()) and not (E['mundo']['oculto']['oficina/dilema'] or {}).get('aberto'), f'entregues com o dia virando na bigorna: {r_}; a que não está na bigorna vence')

# 20. homem, mulher, peça no feminino e no masculino: nenhuma marca de concordância na tela, e o pronome é o da pessoa
ruins = []; n_t = 0; abre_ = O.abre
for k in T.VOLTAS:
    for dela, tipo in ((True, 'escudo'), (False, 'arma')):
        E = mundo(); P = [x for x in povo(E, menos=()) if E['gente'][x].get('povo') in (None, 'humano')]; import gente
        p = next((x for x in P if gente._dela(E['gente'][x]) == dela), None) or next(x for x in E['gente'] if gente._dela(E['gente'][x]) == dela and X._adulto(E, x)); ap(E, ['pessoa', p, 'lugar', 'poe', lid(E)]); o = next(x for x in P if x != p)
        rico(E, p, 300); rico(E, EU, 400); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', 9], ['pessoa', EU, 'carga.metal:1', 'soma', 9]); i = peca(E, p, tipo, 1); c_ = {}
        O.abre = lambda E_, k_, area, de, pede, prazo, op, padrao, reg, **kw: c_.update(pede=pede, op=op, reg=reg) or 'x'
        try: X.abre_porta(E, dict(area='volta', k=k, dados=dict(quem=p, iid=i, outro=o, contra=o, culpado=o, aprendiz=o, lid=lid(E), dia=1)))
        finally: O.abre = abre_
        telas_ = [c_['pede']] + list(c_['op'].values())
        for l in 'abcz':
            E2 = pickle.loads(pickle.dumps(E)); r = X._R(E2, dict(c_['reg'], k=k)); X.RES_V[k](r, l, i, E2['itens']['itens'][i]); telas_ += r.L
        n_t += len(telas_); t = ' '.join(telas_); mau = 'Ele ' if dela else 'Ela '
        if re.search(r'\[[^\]]*\||\{', t) or mau in t or (' dele ' in t and dela and False): ruins.append((k, dela, re.findall(r'.{30}(?:\||\{|' + mau + r').{20}', t)[:2]))
for k in T.DILEMAS:
    for l_, t in list(X._letras_diz(mundo(), k, povo(E)[0]).items()) + [('p', X._porta_diz(E, k, povo(E)[0]))]: n_t += 1; ruins += [(k, l_, t)] if re.search(r'\[[^\]]*\||\{', t) else []
meta(20, not ruins, f'{n_t} telas de porta e de resposta, com homem e mulher, peça no feminino e no masculino: {ruins[:3]}')

# 21. os fatos que alimentam os dizeres nascem do que ele faz: peça dada, preço que o pobre não paga, peça partida refeita (a dele e a cópia, com a mesma frase)
import nome_lamina
fk = lambda E, i: [f['k'] for f in campo(E, i, 'fatos') or []]
r_ = {}; E = mundo(); P = povo(E); i = peca(E, EU, cat=1, sinete='m'); q(nome_lamina.da, E, EU, P[0], i); r_['obra_dada'] = 'obra_dada' in fk(E, i)
E = mundo(); P = povo(E); i = peca(E, EU, cat=1, sinete='m'); n_ = E['gente'][P[0]]['moedas']; ap(E, ['pessoa', P[0], 'moedas', 'soma', -n_], ['estoque', lid(E), 'prata', 'soma', n_])
X._ap(E, X.negou_ef(E, P[0], i), 'x'); r_['negou_pobre'] = 'negou_pobre' in fk(E, i); j = peca(E, EU, cat=1, sinete='m'); rico(E, P[1], 90); r_['ao rico, não'] = X.negou_ef(E, P[1], j) == []
frases = {}
for nome_, falsa_ in (('culpa_assumida', False), ('falsa_paga', True)):
    E = mundo(); P = povo(E); i = peca(E, P[0], cat=0, sinete=EU, feito=P[2] if falsa_ else EU); ap(E, ['item', i, 'dur', 'soma', -E['itens']['itens'][i]['dur'][0]], ['pessoa', EU, 'carga.metal:0', 'soma', 3], ['pessoa', EU, 'carga.madeira:0', 'soma', 3])
    if falsa_: poe(E, f'falsa/{i}', dict(de=P[2], imita=EU, dia=1, vestigios=['golpe'], modelo=None)); poe(E, f'peca/{i}.sinal', 'sinal')
    poe(E, f'peca/{i}.fatos', [dict(k='falsa_quebrou' if falsa_ else 'quebrada', dia=E['relogio']['dia'], onde=lid(E), quem=P[0], contra=None)]); tem = f'`oficina_viva.py refaz {i}`' in q(X.c_marca, E, [])
    c0 = sum(E['gente'][EU]['carga'].values()); frases[nome_] = q(O.comando, E, ['refaz', i, 'sim']).replace(i, ''); it = E['itens']['itens'][i]
    r_[nome_] = tem and nome_ in fk(E, i) and it['dur'][0] == it['dur'][1] and c0 - sum(E['gente'][EU]['carga'].values()) == 1 and not estado.valida(E)
meta(21, all(r_.values()) and frases['culpa_assumida'] == frases['falsa_paga'], f'{r_}; a tela da cópia é a da obra: {frases["culpa_assumida"] == frases["falsa_paga"]}')

# 22. a medida e o olho, as duas provas que faltavam ao imitador, se alcançam; a medida errada e quem não viu não dão prova, e não dizem mais que isso
r_ = {}
for certo in (True, False):
    E = mundo(); P = povo(E); i = peca(E, P[0], sinete='m'); j = peca(E, P[0], sinete='m'); f = peca(E, EU, feito=P[1]); poe(E, f'falsa/{f}', dict(de=P[1], imita=EU, dia=1, vestigios=['golpe'], reconhecida=True, modelo=i if certo else j))
    poe(E, 'oficina/imitador', dict(pid=P[1], cara='fome', vestigios=['golpe', 'peso'], fase=2, desde=1, prox=99999, falsas=[f], provas=[], vistas=[f], cidade=lid(E) if certo else next(l for l in lugares(E) if l != lid(E)), fim=None, respondeu=None))
    t1 = q(O.comando, E, ['imitador', 'medida', i]); dado0 = len(E['turno'].get('dados') or ()); t2 = q(O.comando, E, ['imitador', 'olho', P[3]]); dado1 = len(E['turno'].get('dados') or ()); _R.seed(5); real_ = teste.rola_cem
    for tent in range(6):      # quem recusa hoje, recusa: pergunta-se a outro
        try: t3 = q(O.comando, E, ['imitador', 'olho', P[3 + tent], 'sim'])
        except SystemExit as x: t3 = str(x)
        if 'não quer dizer' not in t3 and 'Prova nova' in t3 or 'não viu nada' in t3: break
    pr = X._imitador(E).get('provas'); r_[certo] = (sorted(pr), '%' in t2 and dado0 == dado1, E['gente'][P[1]]['nome'] in t1 + t3)
meta(22, r_[True][0] == ['medida', 'olho'] and r_[False][0] == [] and r_[True][1] and r_[False][1] and not r_[False][2] and set(T.PROVAS) == {'mao', 'medida', 'caminho', 'ferro', 'olho'}, f'(provas, a chance dita antes do dado, o nome escapou) com a certa {r_[True]}, com a errada {r_[False]}')

# 23. obra Rara: o cofre do lugar completa a bolsa, a porta diz quanto, e a prata do mundo é a mesma
E = mundo(); p = povo(E)[0]; ap(E, ['pessoa', p, 'papel', 'poe', 'senhor']); rico(E, p, 200); tem = E['lugares'][lid(E)]['estoque'].get('prata', 0); l2 = [l for l in lugares(E) if l != lid(E)]
for l in l2:
    n_ = int(E['lugares'][l]['estoque'].get('prata', 0)); ap(E, ['estoque', l, 'prata', 'soma', -n_], ['estoque', lid(E), 'prata', 'soma', n_])
poe(E, 'oficina/ritmo', {}); bolsa_, cofre_ = X._da_bolsa(E, 'nao_mata', p), X._do_cofre(E, 'nao_mata', p); xid = q(X.abre_porta, E, dict(area='dilema', k='nao_mata', dados=dict(de=p), passo='dilema')); cx = E['mundo']['caixa'][xid]
reg = dict(E['mundo']['oculto']['oficina/dilema']['aberto'], letra='a', ate=E['relogio']['dia'] + 9); poe(E, 'oficina/dilema.aberto', reg); i = peca(E, EU, cat=2, sinete='m'); p0 = prata(E); m0 = E['gente'][EU]['moedas']; c0 = E['lugares'][lid(E)]['estoque']['prata']; b0 = E['gente'][p]['moedas']
q(X.c_entrega, E, [i, 'como=inteira'])
meta(23, cofre_ > 0 and f'{bolsa_} da bolsa e {cofre_} do cofre do lugar' in cx['pede'] and E['gente'][EU]['moedas'] - m0 == bolsa_ + cofre_ and c0 - E['lugares'][lid(E)]['estoque']['prata'] == cofre_ and b0 - E['gente'][p]['moedas'] == bolsa_ and prata(E) == p0 and cofre_ <= T.NUM['cofre'] * c0,
     f'bolsa {bolsa_} e cofre {cofre_}, ditos na porta e pagos na entrega; prata igual')

# 24. a fama da tela é a que entra: no chão, a perda não se anuncia
E = mundo(); a_ = X._fama_diz(E, -2); ap(E, ['pessoa', EU, 'fama', 'soma', 6]); b_ = X._fama_diz(E, -2)
meta(24, a_ == 'a fama fica como está' and b_ == 'fama -2', f'com fama 0: "{a_}"; com 6: "{b_}"')


# 25. o conserto pergunta à área 1 (`obra.recusa`) antes de gastar, em TODO caminho que devolve durabilidade, e avisa (`conserto`) depois de gravar, com a peça e os pontos certos
import tabelas_materiais as TMAT
avisos = []; NAO = [False]; perguntas = []
def _nega(E, pid, o): perguntas.append((pid, o.get('iid'), o.get('pontos'), o.get('pago'))) if o.get('tipo') == 'conserto' else None; return 'esta matéria não volta ao fogo' if NAO[0] and o.get('tipo') == 'conserto' else None
def _ouve(E, pid, iid, q_): avisos.append((pid, iid, q_, E['itens']['itens'][iid]['dur'][0] == E['itens']['itens'][iid]['dur'][1]))
G.carrega(); _guarda = {p_: list(G._REG.get(p_, [])) for p_ in ('obra.recusa', 'conserto')}
G.em('obra.recusa', 99)(_nega); G.em('conserto', 99)(_ouve); ruins = []; letras_ = 0
for k, l in [(k, l) for k in T.VOLTAS for l in 'abc']:
    for nega in (False, True):
        E = mundo(); reg = cenario_volta(E, k); i = reg['iid']; ap(E, ['item', i, 'dur', 'soma', 2 - E['itens']['itens'][i]['dur'][0]]); d0 = E['itens']['itens'][i]['dur'][:]; NAO[0] = nega; avisos.clear(); perguntas.clear()
        nao = X.falta(E, reg, l); antes_ = tela(E, [])
        q(X.resolve, E, 'volta', reg, l); it = E['itens']['itens'].get(i); subiu = it and it['dur'][0] > d0[0]
        if (k, l) in X.CONSERTAM:
            letras_ += not nega
            if not nega and not (nao is None and subiu and avisos == [(EU, i, d0[1] - d0[0], True)]): ruins.append((k, l, 'consertou sem avisar', nao, avisos))
            if nega and not (nao and 'não volta ao fogo' in nao and not subiu and not avisos): ruins.append((k, l, 'consertou o que a área 1 recusa', nao, avisos))
            if not any(x_[1] == i and x_[2] == d0[1] - d0[0] and not x_[3] for x_ in perguntas): ruins.append((k, l, 'não perguntou', perguntas))
        elif subiu or avisos: ruins.append((k, l, 'conserta e não está em CONSERTAM', avisos))
def partida(E):
    d_ = povo(E)[0]; i = peca(E, d_, sinete='m'); ap(E, ['item', i, 'dur', 'soma', -E['itens']['itens'][i]['dur'][0]], ['pessoa', EU, 'carga.metal:1', 'soma', 2]); return i, d_
E = mundo(); i, d_ = partida(E); NAO[0] = True; avisos.clear(); c0 = (dict(E['gente'][EU]['carga']), estado.agora(E))
try: r = q(X.c_refaz, E, [i, 'sim'])
except SystemExit as x: r = str(x)
if 'não volta ao fogo' not in r or avisos or (dict(E['gente'][EU]['carga']), estado.agora(E)) != c0: ruins.append(('refaz', 'recusada', r))
NAO[0] = False; r0 = q(X.c_refaz, E, [i]); r = q(X.c_refaz, E, [i, 'sim'])
if 'Nada mudou' not in r0 or avisos != [(EU, i, E['itens']['itens'][i]['dur'][1], True)]: ruins.append(('refaz', r0[:80], r[:80], avisos))
E = mundo(); i, d_ = partida(E); rico(E, d_, 400); avisos.clear(); perguntas.clear(); NAO[0] = True
l_ = lid(E); ap(E, ['lugar', l_, 'oficina', 'poe', 4]) if (E['lugares'][l_].get('oficina') or 0) < 4 else None; X.conserta_mes(E); nada = E['itens']['itens'][i]['dur'][0] == 0 and not avisos and any(x_[3] for x_ in perguntas); NAO[0] = False; p0 = prata(E); X.conserta_mes(E)
if not nada or [x_[:3] for x_ in avisos] != [(d_, i, E['itens']['itens'][i]['dur'][0])] or prata(E) != p0: ruins.append(('o mês', nada, avisos, perguntas[:2]))
for p_, L_ in _guarda.items(): G._REG[p_] = L_
meta(25, not ruins and letras_ == len(X.CONSERTAM) == 8, f'{letras_} letras de porta, `refaz` e o mês do mundo: perguntam antes, avisam depois; erradas {ruins[:3]}')

# 26. a denúncia cumpre o que a tela diz, nas três caras: o ferro levado, a mão parada e devolvida no dia, as falsas que somem, a volta de quem tem rancor
ruins = []; dito_ = {}
for cara, c_ in T.CARAS.items():
    _R.seed(3); E = mundo(); fama(E); k = next(p for p in povo(E) if E['gente'][p].get('papel') != 'criança'); ap(E, ['pessoa', k, 'papel', 'poe', 'ferreiro'], ['pessoa', k, 'maestria.forja', 'poe', 2])
    mete = E['gente'][k].get('carga') or {}; ap(E, *[['pessoa', k, 'carga.' + b, 'soma', -n_] for b, n_ in mete.items() if b.startswith('metal:') and n_], ['pessoa', k, 'carga.metal:1', 'soma', 5])
    f1, f2 = peca(E, onde=lid(E), feito=k, sinete='m'), peca(E, EU, feito=k, sinete='m')
    for f in (f1, f2): poe(E, f'falsa/{f}', dict(de=k, dia=1, cara=dict(sinal='sinal')))
    d0 = E['relogio']['dia']; poe(E, 'oficina/imitador', dict(pid=k, cara=cara, cidade=lid(E), desde=d0, fase=2, falsas=[f1, f2], provas=['mao', 'ferro'], vistas=[f2], soube=d0, prox=d0 + 9)); loja = (E['lugares'][lid(E)]['estoque'].get('metal:1') or 0); p0 = prata(E)
    r = q(X.c_imitador, E, ['denuncia']); dito_[cara] = r; mao = X._mao(E, k); d1 = E['relogio']['dia']; levado = 5 - (E['gente'][k]['carga'].get('metal:1') or 0); parado = c_['parado']
    if mao: ruins.append((cara, 'a mão não parou', mao))
    if (cara == 'fome') != (levado == 5 and E['lugares'][lid(E)]['estoque']['metal:1'] == loja + 5): ruins.append((cara, 'o ferro', levado))
    if cara == 'fome' and '5 de metal' not in r or cara != 'rancor' and f'{parado} dias' not in r: ruins.append((cara, 'a tela', r))
    if (cara == 'devoto') == (f1 in E['itens']['itens']) or f2 not in E['itens']['itens']: ruins.append((cara, 'as falsas', f1 in E['itens']['itens'], f2 in E['itens']['itens']))
    if X._imitador(E): ruins.append((cara, 'não caiu'))
    passa(E, parado - 1); a_ = X._mao(E, k); passa(E, 1); b_ = X._mao(E, k)
    if a_ or b_ != 2 or E['mundo']['oculto'].get('oficina/suspensa'): ruins.append((cara, 'a mão volta no dia', a_, b_))
    if ((X._imitador(E) or {}).get('pid') == k) != (cara == 'rancor'): ruins.append((cara, 'volta a copiar', X._imitador(E)))
    if prata(E) != p0 or estado.valida(E): ruins.append((cara, 'prata ou estado', prata(E) - p0, estado.valida(E)[:2]))
meta(26, not ruins, f'{len(dito_)} caras; parados {[c_["parado"] for c_ in T.CARAS.values()]} dias, e a mão volta igual; erradas {ruins[:3]}')

# 27. a palavra da bigorna, uma a uma, contra a lista escrita à mão AQUI (o que se pediu à porta): quem pediu lembra bem só da que cumpre, e só a que se esconde é `cala`
PEDIDO = {('nao_mata', 'inteira'): (1, 0), ('nao_mata', 'meia'): (0, 1), ('do_marido', 'igual'): (1, 0), ('do_marido', 'melhor'): (1, 1), ('do_marido', 'conta'): (1, 0), ('os_dois', 'iguais'): (1, 0), ('os_dois', 'uma_costura'): (0, 1),
          ('ferros', 'justo'): (1, 0), ('ferros', 'pino'): (0, 1), ('nome_alheio', 'perfeita'): (1, 0), ('nome_alheio', 'vestigio'): (0, 1), ('do_menino', 'faca'): (1, 0), ('do_menino', 'cega'): (0, 1), ('do_menino', 'canivete'): (0, 1),
          ('terceiro_golpe', 'falha'): (1, 1), ('terceiro_golpe', 'boa'): (0, 0), ('dote', 'bela'): (1, 0), ('dote', 'feia'): (0, 1), ('dote', 'recado'): (0, 1), ('cadafalso', 'limpo'): (1, 0), ('cadafalso', 'trava'): (0, 1), ('santo', 'tudo'): (1, 0), ('santo', 'lasca'): (0, 1),
          ('prego', 'cumpre'): (1, 0), ('prego', 'por_fora'): (0, 1), ('para_quebrar', 'a_melhor'): (1, 0), ('para_quebrar', 'outra'): (0, 1), ('pagina', 'certa'): (1, 0), ('pagina', 'curta'): (0, 1), ('cova', 'para_ele'): (1, 0), ('cova', 'casca'): (0, 1)}
todas_ = {(k, w) for k, d_ in T.DILEMAS.items() for w in d_['bigorna']}; ruins = [('fora da lista', x) for x in sorted(todas_ ^ set(PEDIDO))]; import legado
E0 = mundo(); ap(E0, ['pessoa', EU, 'maestria.forja', 'poe', 4]); p = povo(E0)[0]; rico(E0, p, 100); rico(E0, EU, 50); [ap(E0, ['pessoa', EU, f'carga.{b}', 'soma', 10]) for b in ('metal:0', 'metal:1')]; S0 = pickle.dumps(E0)
for (k, w), (cumpre, cala) in PEDIDO.items():
    E = pickle.loads(S0); estado.da_etapa_registra(E); d_ = T.DILEMAS[k]; l = 'a'
    q(X.resolve, E, 'dilema', dict(k=k, de=p, lugar=lid(E), prata=20, xid='x', eu=EU, dia=E['relogio']['dia']), l)
    ids = [peca(E, EU, d_['peca'][0][0], d_['peca'][1], **(dict(familia=d_['familia']) if d_.get('familia') else {})) for _ in range(X._precisa(k, l) if (X._aberto(E) or {}).get('outro') or k != 'os_dois' else 1)] if d_.get('peca') else []
    m0 = len(E['gente'][p].get('memorias') or E['gente'][p].get('memoria') or []); v0 = legado._conta_viu(E, EU)[0].get('cala', 0); nv = len(E['_novos']); q(X.c_entrega, E, ids + [f'como={w}'])
    txt = json.dumps(E['_novos'][nv:], ensure_ascii=False); lembrou = 'fez o que pedi' in txt; outra = 'entregou outra coisa' in txt; calou = legado._conta_viu(E, EU)[0].get('cala', 0) - v0
    if lembrou != bool(cumpre) or outra == bool(cumpre) or calou != cala: ruins.append((k, w, lembrou, outra, calou))
    if (k, w) == ('terceiro_golpe', 'falha') and E['itens']['itens'][ids[0]]['dur'][0] != 3 or (k, w) == ('terceiro_golpe', 'boa') and E['itens']['itens'][ids[0]]['dur'][0] != E['itens']['itens'][ids[0]]['dur'][1]: ruins.append((k, w, 'a arma do duelo', E['itens']['itens'][ids[0]]['dur']))
meta(27, not ruins and len(PEDIDO) == 31, f'{len(PEDIDO)} palavras de {len(T.DILEMAS)} encomendas; o duelo: `falha` cumpre e cala, `boa` nem uma nem outra; erradas {ruins[:4]}')

# 28. o primeiro sinal da falsa é cena em qualquer fase, e os 91 dias correm do dia em que ele soube
ruins = []
for fase in (2, 3, 4):
    E = mundo(); fama(E); k = next(p_ for p_ in povo(E)); f1 = peca(E, onde=lid(E), feito=k, sinete='m'); poe(E, f'falsa/{f1}', dict(de=k, dia=1, cara=dict(sinal='sinal'))); d0 = E['relogio']['dia']
    poe(E, 'oficina/imitador', dict(pid=k, cara='fome', cidade=lid(E), desde=d0 - 300, fase=fase, falsas=[f1], provas=[], prox=d0 + 9999)); poe(E, 'oficina/ritmo', dict(E['mundo']['oculto'].get('oficina/ritmo') or {}, agenda=[])); E['turno']['notas'] = []; passa(E, 1)
    if X._imitador(E)['fase'] == 5 or X._imitador(E).get('soube'): ruins.append((fase, 'os 91 dias correram antes de ele saber'))
    soube = None
    for n_ in range(40):
        passa(E, 1)
        if X._imitador(E).get('soube'): soube = X._imitador(E)['soube']; break
    if soube != E['relogio']['dia'] or not any('agradece por uma peça' in str(x_) for x_ in E['turno']['notas']) or X._imitador(E)['fase'] != fase: ruins.append((fase, 'sem a cena', soube, X._imitador(E)['fase'], E['turno']['notas'][-1:]))
    passa(E, 90); a_ = X._imitador(E)['fase']; passa(E, 1); b_ = X._imitador(E)['fase']
    if a_ == 5 or b_ != 5: ruins.append((fase, 'os 91 dias', a_, b_))
meta(28, not ruins, f'fases 2, 3 e 4: a nota chega uma vez, e a cidade vira 91 dias depois dela; erradas {ruins[:3]}')

# 29. volta, encomenda e altar não se repetem com a mesma pessoa, a mesma peça e a mesma fala: seis anos de portas, com o prazo de meio ano já passado
E = mundo(); fama(E); vistas_ = []; rs = random.Random(29); poe(E, 'oficina/ritmo', dict(E['mundo']['oculto'].get('oficina/ritmo') or {}, agenda=[])); rico(E, EU, 200); [rico(E, p_, 60) for p_ in povo(E)[:4]]; i = peca(E, povo(E)[0], 'escudo', material='madeira'); alt = peca(E, onde=lid(E), sinete='m')
for ano_ in range(12):
    for f_ in ('salvou', 'quebrada'): X._ap(E, X.fato_ef(E, i, f_, lid(E), E['itens']['itens'][i].get('dono') or EU), 'x') if i in E['itens']['itens'] and E['itens']['itens'][i].get('dono') not in (None, EU) else None
    for _ in range(9):
        c_ = X.candidata(E)
        if c_:
            x = X.abre_porta(E, c_); chave, z_ = ('oficina/volta', 'aberta') if c_['area'] == 'volta' else ('oficina/dilema', 'aberto'); reg = (E['mundo']['oculto'].get(chave) or {}).get(z_)
            if x and reg:
                vistas_.append((c_['k'], reg.get('iid'), reg.get('quem') or reg.get('de'))); O.poe; fim = (E['mundo']['oculto'][chave].get('fim') or []) + ([[reg['k'], reg.get('iid'), E['relogio']['dia'], 'z']] if z_ == 'aberta' else [[reg['k'], E['relogio']['dia'], 'z', None, reg.get('de')]]); ap(E, ['mundo', 'caixa', x, 'fim', 'poe', 'z']) if False else E['mundo']['caixa'].pop(x, None)
                poe(E, chave, dict(E['mundo']['oculto'][chave], **{z_: None, 'fim': fim[-20:]})); q(X.resolve, E, c_['area'], reg, 'z')
        passa(E, 21)
rep = [k_ for k_, n_ in collections.Counter(vistas_).items() if n_ > 1]
meta(29, not rep and len(vistas_) >= 12 and any(v_[1] for v_ in vistas_) and any(not v_[1] for v_ in vistas_), f'{len(vistas_)} portas em {12 * 9 * 21 // 364} anos ({len({v_[0] for v_ in vistas_})} tipos), repetidas: {rep[:3]}')

# 30. sem oficina não há parede: a letra c da volta `salvou` diz "ficar com ela" e nada mais; e toda letra z diz quem e que peça. `imitador olho X sim`, sem ter visto a chance, ensina o comando certo
ruins = []; E = mundo(); reg = cenario_volta(E, 'salvou'); X._ap(E, X.fato_ef(E, reg['iid'], 'salvou', lid(E), reg['quem']), 'x'); telas = []; poe(E, 'oficina/ritmo', dict(E['mundo']['oculto'].get('oficina/ritmo') or {}, agenda=[]))
for casa_ in (False, True):
    E2 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E2); ap(E2, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E2) if casa_ else None], ['pessoa', EU, 'marca.oficina_x', 'poe', O._novo_ox() if casa_ else None]); tem_ = X._tem_parede(E2)
    x = X.abre_porta(E2, dict(area='volta', k='salvou', passo='volta_boa', dados=dict(iid=reg['iid'], quem=reg['quem'], fato=None))); op_ = ((E2['mundo'].get('caixa') or {}).get(x) or {}).get('opcoes') or {}; r = ' '.join(q(X.resolve, E2, 'volta', reg, 'c')); telas.append((tem_, 'parede' in str(op_.get('c')), 'parede' in r))
if telas != [(False, False, False), (True, True, True)]: ruins.append(('parede', telas))
for k in T.VOLTAS:
    E = mundo(); reg = cenario_volta(E, k); r = ' '.join(q(X.resolve, E, 'volta', reg, 'z')); nomes_ = [E['gente'][reg[z_]]['nome'] for z_ in ('quem', 'outro', 'aprendiz')]
    if not any(n_ in r for n_ in nomes_): ruins.append((k, 'z sem nome', r))
for k in T.DILEMAS:
    E = mundo(); p = povo(E)[0]; r = ' '.join(q(X.resolve, E, 'dilema', dict(k=k, de=p, lugar=lid(E), prata=20, xid='x', eu=EU, dia=1), 'z'))
    if E['gente'][p]['nome'] not in r: ruins.append((k, 'z sem nome', r))
E = mundo(); k = povo(E)[0]; outro_ = povo(E)[1]; poe(E, 'oficina/imitador', dict(pid=k, cara='fome', cidade=lid(E), desde=1, fase=2, falsas=[], provas=['mao'], soube=1))
try: r = q(X.c_imitador, E, ['olho', outro_, 'sim'])
except SystemExit as x: r = str(x)
mostra_ = r if f'imitador olho {outro_}' in r else ''
if not mostra_ or f'olho {outro_} sim sim' in r or re.search(rf'olho {outro_} sim`? (primeiro|antes)', r): ruins.append(('olho sim', r[:200]))
meta(30, not ruins, f'parede só com oficina {telas}; {len(T.VOLTAS) + len(T.DILEMAS)} letras z com nome; erradas {ruins[:3]}')

# 31. A MATÉRIA E O TRABALHO DE CADA PEÇA: o que se parte, se refaz e se copia leva a matéria dela (o arco é madeira), e "outra igual" custa a obra inteira (a matéria, os blocos pesados da
# categoria e a mão que ela pede): a porta o diz antes, a resposta o cobra, e o que não sai da mão dele não se oferece
import tabelas_oficio as TOF
ruins = []; copias = 0; FEITIO = [('arma', dict(familia='arco')), ('arma', dict(familia='espada')), ('armadura', dict(material='couro', cobre=['tronco'])), ('escudo', {})]
def porta_(E, k, i, d, o=None):
    poe(E, 'oficina/ritmo', dict(E['mundo']['oculto'].get('oficina/ritmo') or {}, agenda=[])); x = X.abre_porta(E, dict(area='volta', k=k, passo='volta_pesada', dados=dict(iid=i, quem=d, outro=o, fato=None)))
    return (E['mundo']['oculto']['oficina/volta'] or {})['aberta'], (E['mundo']['caixa'][x].get('opcoes') or {})
for tipo_, mais_ in FEITIO:
    for cat_, mao_ in ((0, 0), (1, 0), (2, 0), (2, 2), (3, 8)):
        for k in ('salvou', 'dois_filhos'):
            if k == 'salvou' and cat_ not in (2, 3): continue
            E = mundo(); d, o = povo(E)[:2]; i = peca(E, d, tipo_, cat_, sinete='m', **mais_); it = E['itens']['itens'][i]; of = oficio.oficio_de(it); mat = oficio.materia_de(it); ap(E, ['pessoa', EU, f'maestria.{of}', 'poe', mao_])
            reg, op = porta_(E, k, i, d, o); cabe = cat_ < 3 and mao_ >= TOF.MAO_DA_OBRA[cat_]
            if ('c' in op) != cabe: ruins.append((tipo_, mais_, cat_, mao_, k, 'a letra c', op.get('c')))
            if not cabe:
                if not X.falta(E, reg, 'c'): ruins.append((k, cat_, 'coube o que não se oferece'))
                continue
            bl = TOF.blocos(cat_)
            if not all(f'{n_} de {estado.nome_bem(b_)}' in op['c'] for b_, n_ in mat.items()) or f'{bl} bloco' not in op['c'] or 'pesado' not in op['c']: ruins.append((k, cat_, 'a porta não diz o custo', op['c']))
            if 'falta matéria' not in str(X.falta(E, reg, 'c')): ruins.append((k, cat_, 'sem a matéria, coube'))
            ap(E, *[['pessoa', EU, f'carga.{b_}', 'soma', n_] for b_, n_ in mat.items()]); c0 = dict(E['gente'][EU]['carga']); t0 = estado.agora(E); n0 = E['itens']['seq']; r = q(X.resolve, E, 'volta', reg, 'c'); copias += 1
            nova = E['itens']['itens'].get(f'i{n0 + 1:04d}') or {}; foi = {b_: c0[b_] - (E['gente'][EU]['carga'].get(b_) or 0) for b_ in mat}
            if foi != mat or estado.agora(E) - t0 != bl or [nova.get(x_) for x_ in ('tipo', 'cat', 'familia', 'material', 'dono')] != [it['tipo'], it['cat'], it.get('familia'), it.get('material'), d if k == 'salvou' else o] or estado.valida(E): ruins.append((k, tipo_, cat_, foi, mat, estado.agora(E) - t0, bl, nova.get('dono'), r[-1:]))
    for k, l in (('dois_filhos', 'a'), ('ja_chega', 'a')):
        E = mundo(); d, o = povo(E)[:2]; i = peca(E, d, tipo_, 1, sinete='m', **mais_); bem = oficio._materia_conserto(E['itens']['itens'][i]); c0 = [(E['gente'][x_].get('carga') or {}).get(bem, 0) for x_ in (d, o)]
        q(X.resolve, E, 'volta', dict(k=k, iid=i, quem=d, outro=o, xid='x', eu=EU, dia=1, lid=lid(E)), l); c1 = [(E['gente'][x_].get('carga') or {}).get(bem, 0) for x_ in (d, o)]
        if [b_ - a_ for a_, b_ in zip(c0, c1)] != ([1, 1] if k == 'dois_filhos' else [1, 0]): ruins.append((k, tipo_, bem, c0, c1))
    E = mundo(); d = povo(E)[0]; i = peca(E, d, tipo_, 1, sinete='m', **mais_); bem = oficio._materia_conserto(E['itens']['itens'][i]); ap(E, ['item', i, 'dur', 'soma', -E['itens']['itens'][i]['dur'][0]])
    if (n_ := E['gente'][EU]['carga'].get(bem, 0)): ap(E, ['pessoa', EU, f'carga.{bem}', 'soma', -n_])
    try: r = q(X.c_refaz, E, [i])
    except SystemExit as x: r = str(x)
    if estado.nome_bem(bem) not in r or 'falta matéria' not in r: ruins.append(('refaz', tipo_, bem, r))
    ap(E, ['pessoa', EU, f'carga.{bem}', 'soma', 1]); q(X.c_refaz, E, [i]); q(X.c_refaz, E, [i, 'sim'])
    if E['gente'][EU]['carga'].get(bem, 0) or E['itens']['itens'][i]['dur'][0] != E['itens']['itens'][i]['dur'][1]: ruins.append(('refaz não gastou', tipo_, bem))
E = mundo(); d = povo(E)[0]; i = peca(E, d, 'arma', 1, sinete='m', familia='espada', materia_de='fio-de-trovão'); 'c' in porta_(E, 'salvou', i, d)[1] and ruins.append(('igual', 'a de matéria com nome se copia'))
meta(31, not ruins and copias >= 12, f'{copias} cópias pagas por inteiro, em {len(FEITIO)} feitios; erradas {ruins[:3]}')

# 32. a peça no prego, letra a: quem pode paga e leva; quem não pode perde-a para a loja (e a prata do resgate também se vai, como a porta diz); quem deu fim a ela responde por isso
ruins = []
for caso in ('paga', 'não paga', 'sumiu', 'na arca e paga', 'na arca e não paga'):
    E = mundo(); d = povo(E)[0]; i = peca(E, d, 'arma', 1, sinete='m', familia='espada'); ap(E, ['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', lid(E)]); rico(E, EU, 400); reg, op = porta_(E, 'no_prego', i, d); n_ = X._custo(E, reg, 'a', 'volta')[2]; p0 = prata(E)
    if 'volta à loja' not in op['a'] or f'{n_} de prata' not in op['a']: ruins.append((caso, 'a porta', op['a']))
    b0 = E['gente'][EU]['moedas']; q(X.resolve, E, 'volta', reg, 'a'); v_ = [x_ for x_ in E['mundo']['oculto']['oficina/dilema']['vem'] if x_[1] == 'v:prego'][-1]
    if b0 - E['gente'][EU]['moedas'] != n_ or E['itens']['itens'][i].get('dono') != EU or v_[0] != E['relogio']['dia'] + 28: ruins.append((caso, 'o resgate'))
    b1 = E['gente'][EU]['moedas']; m_ = E['gente'][d]['moedas']; ap(E, ['pessoa', d, 'moedas', 'soma', -m_], ['estoque', lid(E), 'prata', 'soma', m_]); rico(E, d, n_) if caso in ('paga', 'na arca e paga') else None
    if 'arca' in caso: x_ = O._novo_ox(); x_['nivel'] = 4; x_['canto'] = {O.T.LADO_DE['arca_funda']: 'arca_funda'}; ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_x', 'poe', x_]); outra = peca(E, EU); q(O.comando, E, ['casa', 'guarda', outra, i])      # o comando de verdade: enterrada, a peça fica sem dono
    nm_ = len(E['gente'][d].get('memorias') or E['gente'][d].get('memoria') or [])
    if caso == 'sumiu': ap(E, ['item', i, 'dono', 'poe', povo(E)[1]])
    ef_, L_ = X.vem(E, v_[1], v_[2]); X._ap(E, ef_, 'o prego'); it = E['itens']['itens'][i]; volta_ = E['gente'][EU]['moedas'] - b1
    certo = {'na arca e paga': (d, None, n_)}.get(caso) or dict(paga=(d, None, n_), sumiu=(povo(E)[1], None, 0)).get(caso, (None, lid(E), 0))
    if (it.get('dono'), it.get('onde'), volta_) != certo or prata(E) != p0 or estado.valida(E) or not L_: ruins.append((caso, it.get('dono'), it.get('onde'), volta_, L_))
    if 'arca' in caso and (E['gente'][EU]['marca']['arca']['pecas'] != [outra] or any('deu fim' in str(m2) for m2 in (E['gente'][d].get('memorias') or E['gente'][d].get('memoria') or [])[nm_:]) or not any('saiu da sua arca' in x_ for x_ in L_)): ruins.append((caso, 'acusado, ou a peça em dois lugares', L_))
    if caso == 'sumiu' and not any('deu fim' in str(m2) for m2 in E['gente'][d].get('memorias') or E['gente'][d].get('memoria') or []): ruins.append((caso, 'ninguém lembra'))
meta(32, not ruins, f'paga e leva, não paga e volta à loja, sumiu e responde; guardada na arca, sai dela e segue o mesmo caminho: erradas {ruins[:3]}')

# 33. A NOITE NO MEIO DO SERVIÇO: começado no bloco 4, na véspera da semana, com três coisas a vencer nessa noite (o empréstimo, o aprendiz que vai, a peça do prego). O que a noite fez fica como num
# mundo igual que só deixou passar os mesmos blocos, e o serviço soma por cima
import legado
ruins = []; noites = 0
def noite_(vence, k_, acaba):
    """o mundo na véspera, com um aprendiz em casa e uma coisa a vencer; e o serviço por começar"""
    E = mundo(); P = povo(E); a_, d = P[0], P[1]; x = O._novo_ox(); x['nivel'] = 4; ap(E, ['pessoa', EU, 'marca.oficina_propria', 'poe', lid(E)], ['pessoa', EU, 'marca.oficina_x', 'poe', x], *[['pessoa', EU, f'carga.{b}', 'soma', 12] for b in ('metal:0', 'metal:1', 'comida', 'carvão')])
    rico(E, a_, 200); rico(E, d, 300); rico(E, EU, 300); X._ap(E, O.entra_ef(E, a_, 'aprendiz'), 'x')
    while E['relogio']['dia'] % 7: ap(E, ['relogio', 6])
    ap(E, ['relogio', 4 - E['relogio']['bloco']]) if E['relogio']['bloco'] < 4 else None; dia_ = E['relogio']['dia']
    i = peca(E, d, 'arma', 1, sinete='m'); j = peca(E, EU, 'arma', 1); ap(E, ['item', i, 'dur', 'soma', -E['itens']['itens'][i]['dur'][0]]) if k_ in ('quebrada', 'refaz') else None
    dados = {'p:paga': dict(pid=a_, n=150), 'p:vai': dict(pid=a_), 'v:prego': dict(iid=j, quem=P[2])}[vence]
    if vence == 'v:prego':
        rico(E, P[2], 60); reg_ = dict(k='no_prego', iid=j, quem=P[2], xid='y', eu=EU, dia=dia_, lid=lid(E)); ap(E, ['item', j, 'dono', 'poe', None], ['item', j, 'onde', 'poe', lid(E)]); q(X.resolve, E, 'volta', reg_, 'a'); dados = [v_ for v_ in O.oc(E)['oficina/dilema']['vem'] if v_[1] == vence][-1][2]
    y = dict(O.oc(E).get('oficina/dilema') or {}); y['vem'] = [[dia_ + 1, vence, dados]]; y['aberto'] = dict(k=k_, de=d, lugar=lid(E), prata=9, letra='a', ate=dia_ + 5, eu=EU, xid='x', dia=dia_) if k_ in T.DILEMAS else None
    poe(E, 'oficina/dilema', y); return E, a_, d, i, j, dados
def o_que(E, a_, vence, dados, i, d):
    """o que a noite muda, sem o que o serviço soma"""
    f_ = legado.linha(E, a_); f_ = f_ and {c: v for c, v in f_.items() if c not in ('viu', 'vu')}; vm = [v for v in (O.oc(E).get('oficina/dilema') or {}).get('vem') or [] if v[1] == vence and v[2] == dados]
    return f_, vm, E['gente'][a_]['moedas'], E['gente'][a_].get('lacos', {}).get(EU), {k: (v.get('dono'), v.get('onde')) for k, v in E['itens']['itens'].items() if k != i}, {k: v['moedas'] for k, v in E['gente'].items() if k not in (EU, d)}
for vence in ('p:paga', 'p:vai', 'v:prego'):
    for k_, como in (('ferros', 'justo'), ('ferros', 'pino'), ('pagina', 'certa'), ('quebrada', 'a'), ('refaz', '')):
        if vence == 'v:prego' and k_ == 'pagina' and not LONGA: continue
        E, a_, d, i, j, dados = noite_(vence, k_, como); B_ = pickle.dumps(E); t0 = estado.agora(E); d0 = E['relogio']['dia']; semente_ = _R.getstate(); eu0 = E['gente'][EU]['moedas']; metal0 = sum(v for b, v in E['gente'][EU]['carga'].items() if b.startswith('metal'))
        if k_ in T.DILEMAS: r = q(X.c_entrega, E, [f'como={como}'])
        elif k_ == 'refaz': q(X.c_refaz, E, [i]); r = q(X.c_refaz, E, [i, 'sim'])
        else: r = str(q(X.resolve, E, 'volta', dict(k=k_, iid=i, quem=d, xid='x', eu=EU, dia=d0, lid=lid(E), motivo_='obra'), como))
        n_ = estado.agora(E) - t0; C = pickle.loads(B_); estado.da_etapa_registra(C); _R.setstate(semente_); q(ato.passa, C, EU, n_, 'servico', para=False, texto='só o tempo'); noites += 1
        a1, c1 = o_que(E, a_, vence, dados, i, d), o_que(C, a_, vence, dados, i, d)
        if a1 != c1: ruins.append((vence, k_, como, [(x_, y_) for x_, y_ in zip(a1, c1) if x_ != y_][:2]))
        if E['relogio']['dia'] != d0 + 1 or n_ < 2 or 'Parou' in r or 'PAROU' in r or estado.valida(E) or prata(E) != prata(C) or E.get('_ov_falhas'): ruins.append((vence, k_, como, n_, r[:90], estado.valida(E)[:2]))
        if vence == 'p:paga' and (E['gente'][a_]['moedas'] - C['gente'][a_]['moedas'] or k_ == 'ferros' and E['gente'][EU]['moedas'] - C['gente'][EU]['moedas'] != X._aberto(pickle.loads(B_))['prata']): ruins.append((vence, k_, 'pago duas vezes', E['gente'][EU]['moedas'], C['gente'][EU]['moedas']))
# e o que já não cabe no último bloco: diz-se por quê, nada se entrega, a matéria volta, e os blocos da encomenda esperam
MEIO = []
@G.em('bloco.passou', 99)
def _no_meio(E, *a_, **k_): MEIO and MEIO.pop()(E)
for caso in ('foi embora', 'gastou a bolsa', 'morreu', 'a peça mudou de mão'):
    E, a_, d, i, j, dados = noite_('p:vai', 'quebrada' if 'peça' in caso else 'ferros', ''); fl_ = next(l_ for l_ in lugares(E) if l_ != lid(E)); m0 = E['gente'][EU]['moedas']; c0 = dict(E['gente'][EU]['carga']); p0 = prata(E); n_d = E['gente'][d]['moedas']
    MEIO[:] = [{'foi embora': lambda E: ap(E, ['pessoa', d, 'lugar', 'poe', fl_]), 'gastou a bolsa': lambda E: ap(E, ['pessoa', d, 'moedas', 'soma', -n_d], ['estoque', lid(E), 'prata', 'soma', n_d]), 'morreu': lambda E: ap(E, ['pessoa', d, 'estado', 'poe', 'morto']), 'a peça mudou de mão': lambda E: ap(E, ['item', i, 'dono', 'poe', povo(E)[3]])}[caso]]
    r = q(X.c_entrega, E, ['como=justo']) if 'peça' not in caso else ' '.join(q(X.resolve, E, 'volta', dict(k='quebrada', iid=i, quem=d, xid='x', eu=EU, dia=E['relogio']['dia'], lid=lid(E), motivo_='obra'), 'a')); MEIO.clear()
    if 'Parou no meio' not in r or E['gente'][EU]['moedas'] != m0 or {b: v for b, v in E['gente'][EU]['carga'].items() if b.startswith('metal')} != {b: v for b, v in c0.items() if b.startswith('metal')} or prata(E) != p0 or estado.valida(E) or 'fez o que pedi' in str(E['gente'][d]) or 'refez de graça' in str(E['gente'][d]): ruins.append((caso, r))
    if caso == 'gastou a bolsa':
        ap(E, ['pessoa', d, 'moedas', 'soma', n_d], ['estoque', lid(E), 'prata', 'soma', -n_d]); ap(E, ['pessoa', d, 'lugar', 'poe', lid(E)]) if E['gente'][d]['lugar'] != lid(E) else None; t0 = estado.agora(E); r = q(X.c_entrega, E, ['como=justo'])
        if not r.startswith('Entregue') or estado.agora(E) - t0 != 1 or (O.oc(E).get('oficina/gesto') or {}): ruins.append((caso, 'o fim', r, estado.agora(E) - t0))
meta(33, not ruins and noites >= 13, f'{noites} serviços de 2 a 4 blocos por cima da noite e da semana, contra o mundo que só esperou; e 4 que no fim já não cabiam: diferenças {ruins[:3]}')

# 34. O QUE A TELA DIZ, O MUNDO FAZ: a encomenda aceita diz o que levar (peça, categoria, quantas) e o comando inteiro; as palavras da bigorna são as da letra; o tropeiro paga com o metal e o trabalho dele
ruins = []; ditos = 0
def aceita(k, l, n_povo=3, **mais):
    E = mundo(); P = povo(E); [rico(E, p_, 200) for p_ in P[:3]]; ap(E, ['pessoa', EU, 'maestria.forja', 'poe', 4], *[['pessoa', EU, f'carga.{b}', 'soma', 10] for b in ('metal:0', 'metal:1')])
    r = q(X.resolve, E, 'dilema', dict(k=k, de=P[0], lugar=lid(E), prata=20, xid='x', eu=EU, dia=E['relogio']['dia'], **mais), l); return E, P, ' '.join(r)
for k, d_ in T.DILEMAS.items():
    for l in X.ACEITA[k]:
        E, P, t = aceita(k, l); reg = X._aberto(E)
        if not reg: continue
        m_ = q(X.c_marca, E, []); ditos += 1; n_ = X._quantas(reg); cmd = 'oficina_viva.py entrega ' + ('' if d_.get('custo') else 'ITEM ' * n_) + 'como=PALAVRA'
        for tela_ in (t, m_):
            if cmd not in tela_ or 'peça(s)' in tela_ or any(f'como={w} (' not in tela_ for w in X._bigorna(reg)): ruins.append((k, l, tela_[-200:]))
            if d_.get('peca') and not re.search(estado.tantos(n_, 'peça'), tela_): ruins.append((k, l, 'quantas', tela_[-200:]))
            if d_.get('custo') and estado.tantos(d_['custo'][2], 'bloco') not in tela_: ruins.append((k, l, 'custo', tela_[-200:]))
        if n_ == 1 and any('uma delas' in v for v in X._bigorna(reg).values()): ruins.append((k, l, 'uma peça só, e fala de duas'))
# nome_alheio b: assinada com o próprio nome; nenhuma palavra falsifica, as duas cumprem e deixam o sinal; e a jura do nome calado não a oferece nem a entrega
for w in ('assinada', 'memoria'):
    E, P, t = aceita('nome_alheio', 'b'); reg = X._aberto(E); d_ = T.DILEMAS['nome_alheio']; i = peca(E, EU, d_['peca'][0][0], d_['peca'][1]); q(X.c_entrega, E, [i, f'como={w}']); vm = [v for v in O.oc(E)['oficina/dilema']['vem'] if v[1] == 'd:nome_alheio']
    if set(X._bigorna(reg)) != {'assinada', 'memoria'} or campo(E, i, 'sinal') != 'sinal' or 'fez o que pedi' not in str(E['gente'][P[0]]) or not vm: ruins.append(('nome_alheio', w, campo(E, i, 'sinal'), vm))
    for _, vk, dados in vm:
        L_ = X.vem(E, vk, dados)[1]
        if not L_ or 'imitação' in str(L_) or not any('Contam também' in x_ for x_ in L_): ruins.append(('nome_alheio', w, L_))
xs = []
for calado in (False, True):
    E = mundo(); p = povo(E)[0]; rico(E, p, 100); poe(E, 'oficina/ritmo', {})
    if calado: E['gente'][EU]['juramento'] = dict(chave='nome_calado', dia=E['relogio']['dia'])      # a jura de verdade, como a escreve a provas_nome
    xid = q(X.abre_porta, E, dict(area='dilema', k='nome_alheio', dados=dict(de=p), passo='dilema')); xs.append('b' in E['mundo']['caixa'][xid]['opcoes'])
if xs != [True, False]: ruins.append(('nome_alheio', 'a jura do nome calado', xs))
# prego b: o mesmo metal e os mesmos blocos da ordem do reino, ditos na porta; sem metal, a letra não aparece
for tem in (0, 1, 2, 6):
    E = mundo(); p = povo(E)[0]; rico(E, p, 100); poe(E, 'oficina/ritmo', {}); c_ = E['gente'][EU]['carga'].get('metal:0', 0); ap(E, ['pessoa', EU, 'carga.metal:0', 'soma', tem - c_]) if tem != c_ else None
    xid = q(X.abre_porta, E, dict(area='dilema', k='prego', dados=dict(de=p), passo='dilema')); op = E['mundo']['caixa'][xid]['opcoes']; bem, n_, bl = T.DILEMAS['prego']['custo']
    if ('b' in op) != (tem >= n_): ruins.append(('prego', tem, sorted(op)))
    if 'b' not in op: continue
    reg = O.oc(E)['oficina/dilema']['aberto']; paga = int(re.search(r'paga (\d+) de prata', op['b'])[1]); m0 = E['gente'][EU]['moedas']; t0 = estado.agora(E); p0 = prata(E); r = q(O.c_responde, E, EU, [xid, 'b'])
    if (E['gente'][EU]['moedas'] - m0, tem - E['gente'][EU]['carga'].get(bem, 0), estado.agora(E) - t0) != (paga, n_, bl) or prata(E) != p0 or f'{n_} de {estado.nome_bem(bem)}' not in op['b'] or estado.tantos(bl, 'bloco') not in op['b']: ruins.append(('prego', tem, op['b'], r))
# quebrada c: cobra o que diz (o dobro do conserto), e diz
E = mundo(); d = povo(E)[0]; rico(E, d, 300); i = peca(E, d, 'arma', 1, sinete='m'); reg, op = porta_(E, 'quebrada', i, d); m0 = E['gente'][d]['moedas']; r = q(X.resolve, E, 'volta', reg, 'c'); pago = m0 - E['gente'][d]['moedas']; E2 = mundo(); rico(E2, d, 300); i2 = peca(E2, d, 'arma', 1, sinete='m')
if 'em dobro' not in op['c'] or pago <= 0 or pago != 2 * (X._preco_it(E2, E2['itens']['itens'][i2]) // 5): ruins.append(('quebrada c', op['c'], pago))
# a resposta de quem pede concorda com quem pede
seg = __import__('tabelas_segredo').OFICINA_RESPOSTAS['do_menino']; q_ = {}
for p_, v in E['gente'].items(): q_.setdefault(__import__('gente')._dela(v), p_)
for dela in (True, False):
    for t in seg:
        x_ = X.concorda(E, t, q_[dela], None)
        if not x_.startswith('Ela ' if dela else 'Ele ') or '|' in x_ or (' dele' in x_ or ' ele' in x_) == dela and ' de' in x_[20:] and re.search(r'\bdel[ea]\b', x_): ruins.append(('do_menino', dela, x_))
meta(34, not ruins and ditos >= 20, f'{ditos} encomendas aceitas ditas no aceite e na tela da marca; erradas {ruins[:3]}')

# 16. a varredura: comandos sorteados, gravação e relógio além do ano
ruins = []; feitos = collections.Counter(); rs = random.Random(7); _R.seed(7); E = mundo(); fama(E); rico(E, EU, 300); p0 = prata(E)
for _ in range(3): peca(E, EU, sinete='m'); peca(E, EU, 'escudo', material='madeira'); peca(E, onde=lid(E))
ap(E, ['pessoa', EU, 'carga.comida', 'soma', 20]); dia0 = E['relogio']['dia']
for passo in range(380 if LONGA else 260):
    minhas = [i for i, it in E['itens']['itens'].items() if it.get('dono') == EU and it['tipo'] in X.PECAS]
    todas = sorted(E['itens']['itens'])
    it = rs.choice(minhas or todas) if rs.random() < .7 else rs.choice(todas + ['x9'])
    acao = rs.choice(['sinal', 'olha', 'refaz', 'imitador', 'confessa', 'marca', 'entrega', 'porta', 'dia', 'dia', 'dia', 'peca'])
    try:
        if acao == 'sinal': r = q(X.c_sinal, E, [it, rs.choice(list(X.GESTOS) + ['herda', 'x'])] + (['Sinal', 'Dois'] if rs.random() < .5 else []) + ['sim'] * rs.randrange(2))
        elif acao == 'olha': r = q(X.c_olha, E, [it])
        elif acao == 'imitador': r = q(X.c_imitador, E, rs.choice([[], ['caminho'], ['ferro'], ['medida', it], ['olho', rs.choice(povo(E))], ['olho', rs.choice(povo(E)), 'sim'], ['denuncia'], ['banco'], ['parte'], ['praca'], ['muda'], ['cala'], ['x']]))
        elif acao == 'refaz': r = q(X.c_refaz, E, [rs.choice([y[0] for y in X.partidas(E)] or todas)] + ['sim'] * rs.randrange(2))
        elif acao == 'confessa': r = q(X.c_confessa, E, [])
        elif acao == 'marca': r = q(X.c_marca, E, []); X.linhas_mesa(E); X.linhas_voce(E); X.linhas_mestre(E); q(X.chegou, E, EU)
        elif acao == 'entrega':
            reg = X._aberto(E); w = rs.choice((list(X._bigorna(reg)) if reg else ['x']) + ['recusa']); r = q(X.c_entrega, E, ([] if reg and T.DILEMAS[reg['k']].get('custo') else minhas[:1]) + [f'como={w}'])
        elif acao == 'porta':
            cand = X.candidata(E)
            if cand:
                x = X.abre_porta(E, cand); feitos['porta_' + cand['area']] += 1
                chave, c = ('oficina/volta', 'aberta') if cand['area'] == 'volta' else ('oficina/dilema', 'aberto')
                reg = (E['mundo']['oculto'].get(chave) or {}).get(c); l = rs.choice('abcz')
                if not x or not reg: assert x is None, x      # a porta pode não abrir (passo ainda cedo, fila): nada fica gravado
                elif not X.falta(E, reg, l):
                    poe(E, chave, dict(E['mundo']['oculto'][chave], **{c: None}, **({'fim': ((E['mundo']['oculto'][chave].get('fim') or []) + [[reg['k'], reg.get('iid'), E['relogio']['dia'], l]])[-20:]} if c == 'aberta' else {})))
                    r = q(X.resolve, E, cand['area'], reg, l)
                    if c == 'aberta': pass
                else: poe(E, chave, dict(E['mundo']['oculto'][chave], **{c: None}))
        elif acao == 'peca':
            if len(minhas) < 8: peca(E, EU, rs.choice(['arma', 'escudo']), rs.choice([0, 1, 2]), material='madeira') if False else peca(E, EU, sinete='m')
            d = rs.choice(povo(E)); i = peca(E, d, 'escudo', material='madeira'); X._ap(E, X.fato_ef(E, i, rs.choice(['salvou', 'quebrada', 'tomada', 'crime']), lid(E), d, contra=rs.choice(povo(E))), 'x')
            p0 = prata(E)
        else:
            passa(E, rs.randint(1, 8))
        feitos[acao] += 1
    except SystemExit as x:
        feitos['recusa'] += 1
        if re.search(r'oficina/|falsa/|peca/|Traceback|KeyError|devoto|rancor', str(x)): ruins.append((acao, 'vaza', str(x)))
    except Exception as x:
        import traceback; ruins.append((acao, repr(x), traceback.format_exc().splitlines()[-3])); break
    if passo % 60 == 59:
        q(estado.grava, E); v = estado.valida(E)
        if v or E.get('_ov_falhas') or prata(E) != p0: ruins.append((passo, v[:3], E.get('_ov_falhas'), prata(E) - p0)); break
    E['turno']['notas'] = E['turno'].get('notas', [])[-5:]
meta(16, not ruins and E['relogio']['dia'] - dia0 > (280 if LONGA else 200), f"{380 if LONGA else 260} comandos, {E['relogio']['dia'] - dia0} dias: {dict(feitos)}; falhas {ruins[:4]}")

print(f'{"TUDO CERTO" if not ERROS else "FALHARAM " + str(ERROS)} em {time.process_time() - T0:.1f} s')
sys.exit(1 if ERROS else 0)
