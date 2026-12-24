#!/usr/bin/env python3
"""provas_veio.py — MOTOR 10: AS PROVAS DO VEIO DA ÚNICA (a equipe; projeto/etapa_310/DESENHO_EQUIPE.md, seção 6).

VE1 AS TABELAS: todo número que uma única tem no catálogo tem o seu lugar em tabelas_veio.py (é preço, é janela, ou é efeito que muda de um jeito); as exceções falam de habilidade que existe.
VE2 A CONTA: em todas as que se usam, nos três degraus e nos dois lados: o FUNDO nunca é mais fraco, o LEVE nunca mais forte e sempre perde algo, o preço é o prometido, e onde o veio não serve nada muda.
VE3 QUEM NÃO TEM VEIO NÃO SENTE NADA: sem a marca o código do veio nem se chama; com a marca "como todo mundo", a mesma luta golpe por golpe e a mesma obra bem por bem.
VE4 A SEXTA PERGUNTA: as cinco de sempre com o número e a letra de sempre; cada build com cada resposta (e sem resposta) nasce inteira, no veio dito; o que não serve não se finge.
VE5 A TROCA: abre uma vez, quando a classe chega a Firmada, só para quem nasceu com a escolha; muda ou guarda, e fecha; as recusas dizem por quê.
VE6 O TEXTO: a ordem, o preço, a ficha e as ORDENS DE AGORA dizem o número do veio, o mesmo que a luta usa.
VE7 NA LUTA: o que se paga é o que se disse; a LARGA vale uma vez a mais (e a vez a mais custa em dobro); a LEVE não gasta ação; quem vai FUNDO fica exposto até o fim da rodada.
VE8 FORA DA LUTA: as ordens da oficina, do ermo e da gente saem com cada veio, pagam o preço dele, não fazem prata nem deixam o mundo torto; a obra começada guarda o veio com que começou.
VE9 A FAIXA: cada única de luta com número, em cada veio, dentro da escada da raridade dela (dados/medida_veio.json, com a assinatura dos números), e uma amostra medida agora.
VE10 O SAVE QUE JÁ NASCEU: sem a marca, a MESA é a mesma letra por letra; ninguém do mundo tem veio.
VE11 DO MUNDO À LUTA E DE VOLTA: quem nasceu com veio entra na luta com ele pelo comando do jogo (ato.py luta), a ordem sai, e o preço do veio fica no corpo e na carga depois do fecho.
VE12 A BOLSA E A ESCADA: com os números do veio, o que troca uma coisa por outra não faz prata, a obra não passa da chance de quem está um degrau acima, e o mato e o balcão não passam do teto da casa.
VE13 A TELA: a linha do celular diz os números do veio e o exposto, sem os cortar; os nomes, as frases e o que se diz que custou batem com o que a regra faz.
Uso: python3 provas_veio.py [N] [ve1 ve7 ...]      (N: os duelos de cada casa da amostra da VE9, e o tamanho das outras; sem ele, 100)
     python3 provas_veio.py guarda N [quais]         (mede e guarda em dados/medida_veio.json; N duelos por casa. quais: as chaves, com vírgula; "fora": só as que estão fora da faixa)
"""
import contextlib, copy, hashlib, io, json, os, random, sys
import tabelas_veio as V, tabelas_unicas as U, tabelas_classes as TC, tabelas_build as TB, tabelas_efeitos as TE, tabelas_mundo as M
import estado, veio, unica, unica_luta, luta, cria, agora, leitura
import provas_unicas as PU, provas_unicas_luta as PL, provas_unicas_oficio as PO

AQUI = os.path.dirname(os.path.abspath(__file__)); MEDIDA = os.path.join(AQUI, 'dados', 'medida_veio.json')
quieto, recusa, rascunho = PU.quieto, PU.recusa, PU.rascunho
USAVEIS = [k for k, o in U.HABS.items() if o['quando'] != 'passiva']


def _fim(nome, R, extra=''):
    mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (f'; {extra}' if extra else '') + (f': ERRADO ({len(mau)}): ' + ' · '.join(mau[:6]) if mau else ''), not mau)
def _casas():
    """toda casa em que um veio pode valer: (a chave, a habilidade, o degrau, o lado)"""
    for k in USAVEIS:
        for q in veio._lados(U.HABS[k]):
            for g in range(3): yield k, U.HABS[k], g, q
def _poe(p, v, **k): p.setdefault('marca', {})[veio.MARCA] = dict(v=v, **k)


# ---------- VE1 as tabelas ----------
EFEITOS = ('VEZES', 'DO_OUTRO', 'DOS_DOIS', 'SOBRE_UM', 'MENOS_E_MELHOR', 'PASSOS', 'FILETES', 'DADO', 'DENTRO', 'FICA')
def ve1(n):
    R = {}; tem = {}
    def anda(d, k):
        for c, v in d.items():
            tem.setdefault(c, k)
            if c in V.DENTRO and isinstance(v, dict): [anda(x, k) if isinstance(x, dict) else tem.setdefault(a, k) for a, x in v.items()]
    for k, o, g, q in _casas(): anda(veio._base(o, g, q), k)
    preco = set(V.PONTOS) | {V.MATERIA} | set(V.DO_DEGRAU) | set(V.JANELA) | set(U.VIVOS)
    for c, k in sorted(tem.items()):
        onde = [t for t in EFEITOS if c in getattr(V, t)]
        if c not in preco: R[f'o número "{c}" (de {k}) tem um lugar, e um só, no que é efeito ({", ".join(onde) or "nenhum"})'] = len(onde) == 1
    chaves = {veio._sem(k) for k in USAVEIS}
    ex = [k for k, _ in V.MINIMO] + list(V.SO_UMA) + list(V.DO_MATO) + list(V.JUNTO) + list(V.SOBRA) + list(V.GUARDA_ABERTA) + list(V.LEVE_PERDE) + list(V.TURNOS_NELE) + [k for k, _ in V.SEM_VEIO] + [k for k, _ in V.AO_CONTRARIO]
    ex += list(V.SO_UMA_NA_LUTA) + list(V.GUARDA_DOBRA) + list(V.SEM_PAGAR) + list(V.FUNDO_DELA) + list(V.SEGUNDA_MENOR) + list(V.SEGUNDA_SEM) + [k for k, _ in V.SEM_CRESCER] + [k for k, _ in V.SEM_TRAZER]
    for k in sorted(set(ex)): R[f'a exceção "{k}" é de uma habilidade que existe e se usa'] = k in chaves
    R['os três veios e o de todo mundo têm nome, frase e letra; os três, o porquê de não servir'] = all(v in V.NOME and v in V.DIZ and v in V.NASCE and v in V.LETRA.values() for v in V.VEIOS + (V.COMUM,)) and all(V.PORQUE[veio._porque(U.HABS[k], g, v, q)] for k, o, g, q in _casas() for v in V.VEIOS if not veio.serve(o, g, v, q))
    return _fim('VE1 AS TABELAS: todo número do catálogo das que se usam é preço, janela ou efeito de um jeito só, e cada exceção é de habilidade que existe', R, f'{len(tem)} números em {len(USAVEIS)} habilidades')


# ---------- VE2 a conta ----------
def _vale(c, a):
    """o número de comparar: o filete vale a fração vezes as rodadas, o dado a média dele"""
    if c in V.FILETES and isinstance(a, (list, tuple)): return a[0] * a[1]
    if c in V.DADO and isinstance(a, str): q, _, l = a.partition('d'); return int(q or 1) * (int(l) + 1) / 2
    return a


def _melhor(c, a, b, s=None):
    """de a para b, o número c da habilidade s melhorou (1), piorou (−1) ou ficou (0)? None: não há lado (texto, forma)"""
    if a == b: return 0
    x, y = _vale(c, a), _vale(c, b)
    if not (veio._num(x) and veio._num(y)): return None
    sobe = ((y > x) - (y < x)) * (-1 if (s, c) in V.AO_CONTRARIO else 1)
    if c in V.DOS_DOIS: return sobe if x > 0 else -sobe
    if c in V.VEZES or c in V.SOBRE_UM or c in V.FILETES or c in V.DADO: return sobe
    if c in V.DO_OUTRO or c in V.MENOS_E_MELHOR: return -sobe
    if c in V.PASSOS: return sobe if V.PASSOS[c] > 0 else -sobe
    return None


def _muda(a, b, s=None):
    """{número: 1, −1 ou 0} entre dois efeitos, também dentro das opções; o que some ou aparece conta como o que é: o castigo dele mesmo (negativo no que é bom) que some é melhora"""
    out = {}; ea, eb = veio._efeito(a), veio._efeito(b)
    for c in set(ea) | set(eb):
        if c in V.DENTRO and isinstance(ea.get(c), dict) and isinstance(eb.get(c), dict):
            for q in set(ea[c]) | set(eb[c]):
                x, y = ea[c].get(q), eb[c].get(q)
                if isinstance(x, dict) and isinstance(y, dict): out.update({f'{q}.{d}': w for d, w in _muda(x, y, s).items()})
                else: out[f'{c}.{q}'] = _melhor(q, x, y, s) if x is not None and y is not None else 1 if x is None else -1
            continue
        x, y = ea.get(c), eb.get(c)
        if x is None or y is None: z = y if x is None else x; mau = veio._castigo(c, z); out[c] = (1 if x is None else -1) * (-1 if mau else 1) if z else 0
        else: out[c] = _melhor(c, x, y, s)
    return out


def _pontos(n): return {c: (sum(n[c].values()) if c == V.MATERIA else n[c]) for c in V.PONTOS + (V.MATERIA,) if n.get(c) and veio._do_preco(n, c)}
def ve2(n):
    ruins = []; conta = dict.fromkeys(V.VEIOS, 0); nao = dict.fromkeys(V.VEIOS, 0); teto = []; dentro = 0
    for k, o, g, q in _casas():
        s = veio._sem(k); b = veio._base(o, g, q); cima = veio._base(o, g + 1, q) if g < 2 else {}; acima = _muda(b, cima, s) if cima else {}; abaixo = _muda(veio._base(o, g - 1, q), b, s) if g else {}
        for v in V.VEIOS:
            m = veio.numeros(o, g, v, q); onde = f'{k} {TC.DEGRAUS[g]} {v} {"na luta" if q == "luta" else "fora"}'
            if not veio.serve(o, g, v, q):
                nao[v] += 1
                if m != b: ruins.append(f'{onde}: não serve, e mudou')
                continue
            for c, e in (b.get('opcoes') or {}).items():      # (a escolha com preço próprio: o Bebe do Meu, sozinho) o dobro, a metade, e na vez a mais o dobro e 1 de cansaço
                if not isinstance(e, dict) or (e.get('pv') or 0) >= 0: continue
                dentro += 1; z = (veio.numeros(o, g, v, q, v == 'largo').get('opcoes') or {}).get(c) or {}; certo = {'fundo': (2 * e['pv'], 0), 'leve': (e['pv'] / 2, 0), 'largo': (2 * e['pv'], V.CANSA_LARGO)}[v]
                if (round(z.get('pv') or 0, 4), z.get('cansaco') or 0) != (round(certo[0], 4), certo[1]): ruins.append(f"{onde}: a escolha '{c}' paga {z.get('pv')} e {z.get('cansaco') or 0} de cansaço, e o prometido é {certo}")
                if v == 'largo' and (m['opcoes'][c] != e): ruins.append(f"{onde}: a escolha '{c}' mudou na vez de sempre")
            conta[v] += 1; mu = _muda(b, m, s); pb, pm = _pontos(b), _pontos(m); jan = {c: (b.get(c), m.get(c)) for c in V.JANELA if b.get(c) != m.get(c)}
            if v == 'fundo':
                tira = min(b.get('cansaco') or 0, cima.get('cansaco') or 0) < 0 and q != 'luta'      # (a que TIRA cansaço: o 1 do preço come do que ela tira, e não aparece à parte)
                pior = [c for c, w in mu.items() if w == -1 and acima.get(c) != -1 and not (c == 'cansaco' and tira) and not (c == 'defesa' and s in V.GUARDA_DOBRA)]      # (o que o próprio catálogo faz piorar de um degrau para o outro não é do veio)
                if tira and m['cansaco'] != (cima if cima and veio._cresce(b, cima) else b).get('cansaco', 0) + V.CANSA_FUNDO: ruins.append(f'{onde}: a que tira cansaço não paga o 1 do preço')
                if pior: ruins.append(f'{onde}: ficou pior em {pior}')
                if not any(w in (1, None) for w in mu.values()): ruins.append(f'{onde}: nada melhorou')
                if jan and (b.get('usos') or jan != {c: (None, cima.get(c)) for c in ('usos', 'por') if c in cima}): ruins.append(f'{onde}: a janela mudou {jan}')
                quer = {c: 2 * w for c, w in pb.items()}
                if q == 'luta': quer = quer or ({'folego_custa': V.PRECO_MINIMO} if veio.expoe(k) else {})
                elif not (b.get('cansaco') or 0) and not tira: quer['cansaco'] = V.CANSA_FUNDO
                if q == 'luta' and not veio.expoe(k) and (m.get('defesa') != 2 * b['defesa'] or b['defesa'] >= 0): ruins.append(f"{onde}: a guarda aberta não dobrou ({b['defesa']} → {m.get('defesa')})")
                if {c: round(w, 4) for c, w in quer.items() if w} != {c: round(w, 4) for c, w in pm.items() if w}: ruins.append(f'{onde}: o preço é {pm}, e o prometido {quer}')
                for c, w in m.items():
                    if c in V.TETO and veio._num(w) and abs(w) > max(V.TETO[c], abs(b.get(c) or 0), abs((veio._base(o, g + 1, q) if g < 2 else {}).get(c) or 0)) + 1e-9: teto.append(f'{onde}: {c} {w}')
                if any(c in V.SEMPRE_NELE and w > V.ATE_NELE for c, w in m.items() if veio._num(w)): ruins.append(f'{onde}: prende por mais de {V.ATE_NELE} turnos')
            elif v == 'leve':
                melhor = [c for c, w in mu.items() if w == 1 and not (abaixo.get(c) == -1) and not (c == 'defesa' and veio._sem(k) in V.GUARDA_ABERTA)]
                if melhor: ruins.append(f'{onde}: ficou melhor em {melhor}')
                if not any(w in (-1, None) for w in mu.values()): ruins.append(f'{onde}: não perdeu nada (só o desconto)')
                if jan: ruins.append(f'{onde}: a janela mudou {jan}')
                if m.get('acao'): ruins.append(f'{onde}: ainda gasta ação')
                if any(abs(w) > abs(pb.get(c, 0)) + 1e-9 for c, w in pm.items()): ruins.append(f'{onde}: o preço subiu ({pb} → {pm})')
                if any(abs(pm.get(c, 0)) > abs(w) / 2 + 1e-9 for c, w in pb.items() if not (c == V.MATERIA)): ruins.append(f'{onde}: o preço não caiu à metade ({pb} → {pm})')
            else:
                x = veio.numeros(o, g, v, q, True); junto = V.JUNTO.get(veio._sem(k)) if q != 'luta' else None
                if any(mu.get(c) for c in mu if c != junto) or pm != pb: ruins.append(f'{onde}: a vez de sempre mudou')
                mx = _muda(b, x, s); menor = q == 'luta' and (s in V.SEGUNDA_MENOR or s in V.SEGUNDA_SEM)      # a vez a mais faz o mesmo; só nas que a medida mandou cortar ela vale menos, e nunca mais
                if not menor and any(mx.get(c) for c in mx if c != junto and c != 'cansaco' and not (c == 'defesa' and q == 'luta' and s in V.GUARDA_ABERTA)): ruins.append(f'{onde}: a vez a mais não faz o mesmo')
                if menor and (1 in [w for c, w in mx.items() if abaixo.get(c) != -1] or -1 not in mx.values()): ruins.append(f'{onde}: a vez a mais devia valer menos, e nunca mais')
                if m.get('usos') != b['usos'] + V.USO_LARGO or set(jan) != {'usos'}: ruins.append(f'{onde}: a conta não cresceu de um ({jan})')
                quer = {c: 2 * w for c, w in pb.items()}; quer.update({} if (b.get('cansaco') or 0) < 0 else {'cansaco': quer.get('cansaco', 0) + V.CANSA_LARGO})
                if (b.get('cansaco') or 0) < 0 and x['cansaco'] != b['cansaco'] + V.CANSA_LARGO: ruins.append(f'{onde}: a vez a mais não cansa')
                if {c: round(w, 4) for c, w in quer.items() if w} != {c: round(w, 4) for c, w in _pontos(x).items() if w}: ruins.append(f'{onde}: a vez a mais custa {_pontos(x)}, e o prometido é {quer}')
    ruins += [f'acima do teto: {x}' for x in teto] + ([] if dentro else ['nenhuma escolha com preço próprio foi conferida'])
    sem = {v: sorted(k for k in USAVEIS if not any(veio.serve_a(k, v, g) for g in range(3))) for v in V.VEIOS}
    return ('VE2 A CONTA: em toda habilidade que se usa, nos três degraus e nos dois lados: o FUNDO melhora e nunca piora, por duas vezes o preço (2 de fôlego na luta se não havia, 1 de cansaço fora); o LARGO é a mesma, uma vez a mais, e a vez a mais custa em dobro e 1 de cansaço; '
            'o LEVE perde algo, nunca ganha, sem ação e pela metade; o preço que mora numa escolha segue a mesma conta; onde o veio não serve, nada muda',
            f"{sum(conta.values())} casas em que um veio serve ({', '.join(f'{V.NOME[v]} {conta[v]}' for v in V.VEIOS)}), {sum(nao.values())} em que não; nunca servem: {', '.join(f'{V.NOME[v]} em {len(sem[v])}' for v in V.VEIOS)} das {len(USAVEIS)}; {dentro} escolhas com preço próprio" + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:12]) if ruins else ''), not ruins)


# ---------- VE3 quem não tem veio ----------
def _diario(S): return json.dumps([S['log'], S['fim'], S['r'], [(f['nome'], f['pv'], f['estado'], f.get('fol'), f.get('mana'), f.get('cansa_mais')) for f in S['L']]], ensure_ascii=False, default=str)
@contextlib.contextmanager
def _calado():
    """o veio que se chamasse sem ter de ser chamado quebraria a luta aqui"""
    nomes = ('luta', 'deve', 'cobra', 'nas_ordens', 'nas_dele', 'neste_uso', 'lido', 'diz'); velho = {x: getattr(veio, x) for x in nomes}; foi = []
    def nao(x):
        def g(*a, **k): foi.append(x); return velho[x](*a, **k)
        return g
    for x in nomes: setattr(veio, x, nao(x))
    try: yield foi
    finally: [setattr(veio, x, f) for x, f in velho.items()]


@contextlib.contextmanager
def _dado_fixo(s):
    """fora da luta o dado é de verdade (secrets): para comparar duas vezes a mesma ordem, os dois lados rolam a mesma fila"""
    import secrets
    r = random.Random(s); velho = secrets.randbelow; secrets.randbelow = r.randrange
    try: yield
    finally: secrets.randbelow = velho


def ve3(n):
    R = {}; m = 24 if n < 100 else 60; usos = 0; bando = PU._bando
    with _calado() as foi: A = [_diario(PU._uma_luta(i)) for i in range(m)]
    R['sem a marca, a luta não chama o veio uma vez sequer' + (f' (chamou {sorted(set(foi))})' if foi else '')] = not foi
    PU._bando = lambda r, i: [[(_poe(p, V.COMUM), p)[1] for p in L] for L in bando(r, i)]
    try: B = [_diario(PU._uma_luta(i)) for i in range(m)]
    finally: PU._bando = bando
    R[f'{m} lutas de classes ao acaso: com a marca "como todo mundo", o mesmo diário golpe por golpe'] = A == B; usos = sum(x.count('única') for x in A)
    with rascunho():
        ks = [k for k in PO.CASOS if k in USAVEIS and unica._base(veio.a_unica(PO.mundo(k, 0)[0]['gente'][estado.eu(PO.mundo(k, 0)[0])]) or '') == k]; ks = random.Random('ve3').sample(ks, min(len(ks), 6 if n < 100 else 14)); iguais = 0
        for k in ks:
            fora = []
            for com in (False, True):
                d = luta.D; PO._S[0] = 3; luta.semente(93); passos, _ = PO.CASOS[k]; E, eu = PO.mundo(k, 1); T = []
                if com: _poe(E['gente'][eu], V.COMUM)
                try:
                    for x in passos:
                        if callable(x):
                            with _dado_fixo(len(T)): x(E, eu)      # (o passo escrito em função também rola)
                            continue
                        with _dado_fixo(len(T)): T.append(PO.cmd(E, [y.format(it=E.get('_it'), ob=E.get('_ob')) if '{' in y else y for y in x] if isinstance(x, list) else x.format(it=E.get('_it'), ob=E.get('_ob'))))
                        if 'RECUSA' in T[-1]: break
                finally: luta.D = d
                E['gente'][eu].get('marca', {}).pop(veio.MARCA, None); fora.append((T, PO.retrato(E)))
            iguais += fora[0] == fora[1]
        R[f'{len(ks)} ordens da oficina e do ermo ({", ".join(ks[:4])}...): o mesmo texto e o mesmo mundo, com e sem a marca'] = iguais == len(ks)
    return _fim('VE3 QUEM NÃO TEM VEIO NÃO SENTE NADA: o mesmo dado na mesma ordem, o mesmo golpe, a mesma obra', R)


# ---------- VE4 a sexta pergunta ----------
_M = {}
def mundo(s=1):
    import gera
    if s not in _M: _M[s] = quieto(gera.mundo, s)[0]
    return copy.deepcopy(_M[s])


def _nasce(E, berco, qual, v=None, povo='anão'): t = quieto(cria.nasce, E, povo, berco, 'forja', 'Prova', None, qual, v); return estado.eu(E), t
def ve4(n):
    import turno
    R = {}; E = mundo(); quieto(cria.perguntas, E); ps = E['turno']['perguntas']; q6 = ps[5]; bs = cria.bercos(E)
    R['as cinco de sempre com o número de sempre, e a sexta, o veio'] = [(q['n'], q['cria']) for q in ps] == [(1, 'povo'), (2, 'berco'), (3, 'inclinacao'), (4, 'build'), (5, 'inclinacao2'), (6, 'veio')] and cria.CAMPOS == ('povo', 'berco', 'inclinacao', 'build', 'inclinacao2')
    R['a sexta é curta, diz os quatro com o preço, e que é à escolha'] = list(q6['opcoes']) == list('abcd') and 'à escolha' in q6['texto'] and all(V.NOME[V.LETRA[l]] in t and V.NASCE[V.LETRA[l]] in t for l, t in q6['opcoes'].items()) and len(q6['texto']) + sum(map(len, q6['opcoes'].values())) < 700
    m = turno.mesa(E); tam = len(m.encode()); R[f'a MESA da criação traz a sexta por inteiro, em menos de 13.000 bytes ({tam})'] = tam < 13000 and all(t in m for t in q6['opcoes'].values()) and 'à escolha' in m.split('Para nascer')[-1]
    sem_ = [b['nome'] for b in (x for tb in TB.BUILDS.values() for x in tb) if not veio.serve_a(veio.a_unica(dict(classe=dict(chave=b['classe']))), 'leve')]
    R['a opção do LEVE diz em que builds ele não muda nada, e o FUNDO e o LARGO servem a todas'] = all(x in q6['opcoes']['c'] for x in sem_) and 'não muda nada' not in q6['opcoes']['a'] + q6['opcoes']['b']
    # cada build com cada resposta
    ruins = []; visto = 0; todas = [(i, 'abc'[j], b) for i, x in enumerate(bs) for j, b in enumerate(TB.BUILDS[x['molde']])]; amostra = todas if n >= 100 else todas[::3]
    for i, l, b in amostra:
        for v in (None, 'fundo', 'largo', 'leve', 'comum'):
            F = mundo(); pid, t = _nasce(F, i, l, v); p = F['gente'][pid]; k = veio.a_unica(p, F); quer = v if v in V.VEIOS and veio.serve_a(k, v) else V.COMUM; nm = f"{b['nome']} com {v}"; visto += 1
            if p['marca'].get(veio.MARCA) != {'v': quer}: ruins.append(f'{nm}: a marca é {p["marca"].get(veio.MARCA)}'); continue
            if estado.valida(F) or any(q.get('cria') for q in F['turno']['perguntas']): ruins.append(f'{nm}: o estado ficou torto, ou a pergunta ficou aberta')
            if 'O veio da única: ' not in t or (quer in V.VEIOS) != (f'nasceu {V.NOME[quer]}' in t): ruins.append(f'{nm}: o nascimento não diz o veio')
            if quer in V.VEIOS and not all(veio.lado_diz(U.hab(k), 0, v, q) in t for q in veio._lados(U.hab(k))): ruins.append(f'{nm}: o nascimento não diz os números dele')
            if v in V.VEIOS and quer == V.COMUM and f'o {V.NOME[v]} não muda nada' not in t: ruins.append(f'{nm}: o veio que não serve sumiu calado')
            if n >= 100 or i % 4 == 0:
                me = turno.mesa(F)
                if (quer in V.VEIOS) != (f'no veio {V.NOME[quer]}' in me): ruins.append(f'{nm}: a MESA de quem nasce não diz o veio')
    R[f'{visto} nascimentos ({len(amostra)} builds, com cada resposta e sem ela): a marca, o texto com os números, a MESA e o estado' + (': ' + ' · '.join(ruins[:4]) if ruins else '')] = not ruins
    # os caminhos da resposta: o código, por extenso, em palavras, sem resposta, e o caderno de antes da sexta
    def pede(*cod, livre=None, op=None, antes=False):
        F = copy.deepcopy(E)
        if antes: F['turno']['perguntas'] = [q for q in F['turno']['perguntas'] if q['cria'] != 'veio']
        if livre: quieto(turno.livre, F, 6, livre)
        for c in cod[:-1]: quieto(turno.responde, F, c)
        return cria.pedido(F, cod[-1], op or {})
    base = '1b.2b.3e.4b'
    R['a letra da sexta vale no `responde` e no `nasce`'] = pede(base + '.6a', '')[0]['veio'] == 'fundo' and pede(base + '.6b')[0]['veio'] == 'largo' and pede(base, '6c')[0]['veio'] == 'leve' and pede(base + '.6d')[0]['veio'] == V.COMUM
    R['por extenso e em palavras'] = pede(base, op=dict(veio='fundo'))[0]['veio'] == 'fundo' and pede(base + '.6a', op=dict(veio='comum'))[0]['veio'] == V.COMUM and pede(base, livre='quero o largo')[0]['veio'] == 'largo'
    R['sem a sexta nasce, e ninguém a cobra'] = pede(base)[0]['veio'] is None and pede(base, antes=True)[0]['veio'] is None
    R['a letra e a palavra que não há são recusadas, e a recusa diz as que há'] = 'a, b, c ou d' in (recusa(pede, base + '.6x') or '') and '`veio=fundo`' in (recusa(pede, base, op=dict(veio='raso')) or '') and '`veio=fundo`' in (recusa(pede, base, livre='sei lá') or '')
    to = next(i for i, x in enumerate(bs) if any(b['nome'] == 'Tocaia' for b in TB.BUILDS[x['molde']])); lt = 'abc'[[b['nome'] for b in TB.BUILDS[bs[to]['molde']]].index('Tocaia')]
    d, av = pede(f'1b.2{cria.LETRAS[to]}.3e.4{lt}.6c'); R['o LEVE na Tocaia: nasce como todo mundo, com o aviso, e o caderno diz o que valeu'] = d['veio'] == V.COMUM and any('não muda nada' in x for x in av)
    F = copy.deepcopy(E); F['turno']['perguntas'] = [q for q in F['turno']['perguntas'] if q['cria'] != 'veio']; so = turno.mesa(F).split('SÓ O MESTRE', 1)[-1]; R['o caderno de antes da sexta: o SÓ O MESTRE diz como dizer o veio'] = 'veio=fundo' in so and 'veio=fundo' not in turno.mesa(E).split('SÓ O MESTRE', 1)[-1]
    return _fim('VE4 A SEXTA PERGUNTA: à escolha, igual para todos, e quem não responde não perde nada', R)


# ---------- VE5 a troca ----------
def _firma(E, pid, quieta=True):
    """a classe chega a Firmada pelo caminho de verdade (classe._degrau_ef), com o que ela pede já feito"""
    import classe
    velho = classe._falta_degrau; classe._falta_degrau = lambda E_, p_, c_: [] if c_ == 'classe' and isinstance(E_['gente'][p_].get('classe'), dict) else None
    try: L = []; ef = classe._degrau_ef(E, pid, L)
    finally: classe._falta_degrau = velho
    estado.aplica(E, 'classe', ef, quem=[pid], texto='a prova: o degrau sobe'); return L


def ve5(n):
    import turno
    R = {}; E0 = mundo(); i = next(i for i, b in enumerate(cria.bercos(E0)) if b['molde'] == 'guarda')
    E = mundo(); pid, _ = _nasce(E, i, 'a', 'leve'); tr = lambda q, E_=None: recusa(veio.troca, E_ or E, pid, q) or ''; linha = lambda E_=None: veio.voce(E_ or E)
    R['antes da Firmada não se troca, e a recusa diz quando'] = 'chega a Firmada' in tr('fundo') and not linha() and veio.do_corpo(E['gente'][pid]) == 'leve'
    L = _firma(E, pid); p = E['gente'][pid]; k = veio.a_unica(p, E)
    R['ao chegar a Firmada a troca abre, a tela diz o comando, e o "Você" da MESA tem uma linha só'] = p['classe']['degrau'] == 1 and any('`python3 veio.py troca`' in x for x in L) and len(linha()) == 1 and linha()[0] in turno.mesa(E) and estado.valida(E) == []
    R['a subida se lê: de que classe é, e o que ela traz (saía "O Piqueiro fica FIRMADA (os números sobem ao degrau do meio...")'] = any(x.startswith(f"★ A classe d{p['classe']['nome']} fica FIRMADA: tudo o que ela dá fica mais forte") for x in L)      # (o jogador de guerra)
    R['a linha oferece só os que servem'] = all((v in linha()[0].split('troca ')[1].split('`')[0].split('|')) == (v != 'leve' and veio.serve_a(k, v, 1)) for v in V.VEIOS)
    R['o veio que não há é recusado'] = 'diga o veio' in tr('raso') and 'diga o veio' in tr('')
    E['luta_prova'] = None; aberta = estado.luta_aberta; estado.luta_aberta = lambda E_: True
    try: R['no meio de uma luta não se troca'] = 'no meio de uma luta' in tr('fundo')
    finally: estado.luta_aberta = aberta; E.pop('luta_prova')
    F = copy.deepcopy(E); t = quieto(veio.troca, F, pid, 'fundo'); q = F['gente'][pid]
    R['a troca muda o veio, os números da ficha e fecha'] = veio.do_corpo(q) == 'fundo' and next(x[3] for x in unica.de(q, F) if x[0]['chave'] == k) == veio.numeros(U.hab(k), 1, 'fundo', 'luta') and veio.lado_diz(U.hab(k), 1, 'fundo', veio._lados(U.hab(k))[-1]) in t and not veio.voce(F) and estado.valida(F) == []
    R['e não se troca outra vez'] = 'uma vez' in (recusa(veio.troca, F, pid, 'largo') or '') and veio.do_corpo(F['gente'][pid]) == 'fundo'
    G = copy.deepcopy(E); quieto(veio.troca, G, pid, 'fica'); R['`fica` guarda o veio e fecha'] = veio.do_corpo(G['gente'][pid]) == 'leve' and not veio.aberta(G['gente'][pid]) and 'uma vez' in (recusa(veio.troca, G, pid, 'fundo') or '')
    c = F['gente'][pid]['classe']; c['degrau'] = 0; _firma(F, pid); R['quem caiu do degrau e subiu de novo na mesma classe não ganha outra troca'] = not veio.aberta(F['gente'][pid])
    F['gente'][pid]['classe'].update(chave='pelejador', degrau=0); _firma(F, pid); R['numa classe nova que firma, a escolha volta, uma vez'] = veio.aberta(F['gente'][pid]) and estado.valida(F) == []
    F['gente'][pid]['classe'].update(chave='malhador', degrau=0); R['quem largou a classe com a troca aberta espera a nova firmar'] = not veio.voce(F) and 'uma vez' in (recusa(veio.troca, F, pid, 'largo') or '')
    H = mundo(); hid, _ = _nasce(H, i, 'a'); _firma(H, hid); R['quem não respondeu a sexta também escolhe à Firmada'] = veio.aberta(H['gente'][hid]) and veio.serve_a(veio.a_unica(H['gente'][hid], H), 'fundo', 1) and quieto(veio.troca, H, hid, 'a') and veio.do_corpo(H['gente'][hid]) == 'fundo'
    O = mundo(); oid, _ = _nasce(O, i, 'a'); O['gente'][oid]['marca'].pop(veio.MARCA); L = _firma(O, oid); R['quem nasceu antes de haver veio firma como sempre: nenhuma linha, nenhuma marca'] = not any('veio' in x for x in L) and veio.MARCA not in O['gente'][oid]['marca'] and 'antes de haver veio' in (recusa(veio.troca, O, oid, 'fundo') or '') and not veio.voce(O)
    for torto, por in (({'v': 'raso'}, 'veio que não há'), ({'v': 'fundo', 'abriu': 1}, 'troca aberta sem a classe'), ({'v': 'fundo', 'classe': 'malhador', 'abriu': 999999}, 'dia que não houve'), ('fundo', 'marca que não é registro'), ({'v': 'leve', 'x': 1}, 'campo de fora')):
        T = copy.deepcopy(E); T['gente'][pid]['marca'][veio.MARCA] = torto; R[f'o estado recusa a marca torta ({por})'] = any(veio.MARCA in x for x in estado.valida(T))
    X = copy.deepcopy(E); X['gente'][pid]['estado'] = 'morto'; R['quem morreu com a troca aberta não a faz, e a tela não a pede'] = not veio.voce(X) and 'já não vive' in (recusa(veio.troca, X, pid, 'fundo') or '')
    X = copy.deepcopy(E); X['gente'][pid]['classe']['apagada'] = 'a prova'; R['com a classe apagada não há veio (nem linha, nem troca)'] = veio.do(X, X['gente'][pid]) is None and not veio.voce(X) and 'não tem classe acesa' in (recusa(veio.troca, X, pid, 'fundo') or '')
    return _fim('VE5 A TROCA: uma vez, ao chegar a Firmada, e só para quem nasceu com a escolha', R)


# ---------- VE6 o texto ----------
def _formas(w): return {f'{abs(w):g}'.replace('.', ','), unica._pc(abs(w)), unica._pc(abs(w - 1)), unica._pc(w)}      # como um número pode aparecer numa frase
def _na_mao(S, f, k, m):
    """os números m com o fôlego que sai DESTA mão: na única que é ela o golpe da arma, o maior entre o da arma e o dela (Duas na Corda diz o dela, além do tiro)"""
    b = unica_luta._b(k); q = unica_luta.fol_do_golpe(b, m, unica_luta._troca_certa(S, f, b)); return m if q is None or b == 'duas_na_corda' else dict(m, folego_custa=q)


def _diz_o_preco(o, n, v, q, t, so_preco=False):
    """o que falta no texto t dos números n: o preço, a conta e o efeito, cada um com o número dele (so_preco: só o preço)"""
    falta = []; s = veio._sem(o['chave']); e = veio._efeito(n); ja = ' '.join(unica_luta._pena(n, s)) if q == 'luta' else ''
    for c, w in n.items():
        if s == 'palavra_engolida' and q == 'luta' and c == 'mana_custa' and 'Mana do feitiço, se o engole' in t: continue
        if not w or not veio._do_preco(n, c) or c in V.JANELA or c in U.VIVOS: continue
        if c == V.MATERIA: ds = [unica_luta._quanto(m, x) if q == 'luta' else f'{x} de {m} da carga' for m, x in w.items()]
        elif c == 'acao' and q == 'luta': ds = [f"{w} {'ação' if w == 1 else 'ações'}"]
        elif c in V.FRASE_PRECO: ds = [veio._frase(veio.frase_preco(s, c, q), w)]
        else: continue                                         # (o que o vocabulário só marca, como o preço de sempre)
        falta += [d for d in ds if d not in t]
    if q == 'luta' and not n.get('acao') and 'sem gastar ação' not in t: falta.append('sem gastar ação')
    if so_preco: return falta
    lim = unica.limite_diz(n) or (f"{n['usos']} por luta" if q == 'luta' and n.get('usos') else '')
    if lim and lim not in t: falta.append(lim)
    if v == 'fundo' and q == 'luta' and not any(x in t for x in ((veio.expoe_diz(), V.EXPOSTO_CURTO) if veio.expoe(o['chave']) else (V.GUARDA_DOBRA_DIZ, f"−{-n['defesa']} na Defesa"))): falta.append('o exposto')      # (na linha das ORDENS DE AGORA, o exposto curto: a VE13)
    falta += [V.FRASE_ZERO[c] for c, w in e.items() if c in V.FRASE_ZERO and veio._num(w) and w == 0 and V.FRASE_ZERO[c] not in t]
    for c, w in e.items():
        if c in V.DENTRO or c in ('teste', 'chance_de') or w in (0, None, '', []) or c == 'dano' and w == 1: continue
        d = veio.palavras({c: w, **{x: e[x] for x in ('teste', 'chance_de') if c in ('cd', 'chance') and e.get(x)}}, s).split(' · ')[0]
        if not d: falta.append(f'{c} (sem frase)' if c not in ('conta',) else ''); continue
        if d not in t and not (veio._num(w) and (w < 0 and ('no acerto' in ja or 'na Defesa' in ja) or c == 'dano' and '% do dano' in ja)): falta.append(d[:60])
        if veio._num(w) and w != V.SEM_FIM and not any(x in d for x in _formas(w)) and c not in unica._sim_ou_nao() and c in V.FRASE and not (c == 'reduz' and w == 1 or c in V.SIM_OU_NAO and w == 1 or '{c}' in V.FRASE_NELA.get((s, c), V.FRASE[c]) and V.CATEGORIAS[w - 1] in d): falta.append(f'{c}: a frase não traz o número ({d})')
    return [x for x in falta if x]


def ve6(n):
    ruins = []; vistas = 0; comum = 0
    for k, o, g, q in _casas():
        if unica.diz(k, g) != unica.diz(k, g, v={'outra': 'fundo'}) or unica.diz(k, g, True) != unica.diz(k, g, True, v=None): ruins.append(f'{k}: o texto de todo mundo mudou')
        comum += 1
        for v in V.VEIOS:
            m = veio.numeros(o, g, v, q); inteiro = unica.diz(k, g, v={k: v}); curto = unica.diz(k, g, True, v={k: v}); onde = f'{k} {g} {v} {q}'
            if not veio.serve(o, g, v, q):
                if not veio.serve_a(k, v, g) and (curto != unica.diz(k, g, True) or 'não muda nada' not in inteiro): ruins.append(f'{onde}: não serve, e o texto não o diz')
                continue
            vistas += 1; t = veio.lado_diz(o, g, v, q); f = _diz_o_preco(o, m, v, q, t)
            if f: ruins.append(f'{onde}: a linha não diz {f[:3]}')
            if v == 'largo' and _diz_o_preco(o, veio.numeros(o, g, v, q, True), v, q, t.split('a vez a mais: ')[-1], True): ruins.append(f'{onde}: a linha não diz o preço da vez a mais')
            if t not in inteiro: ruins.append(f'{onde}: o texto inteiro não traz a linha')
            if q == veio._lados(o)[0] and (f'no veio {V.NOME[v]}' not in curto or (unica.limite_diz(m) or '') not in curto): ruins.append(f'{onde}: a linha curta não diz o veio ou a conta')
            if '—' in t or 'None' in t or 'ERRO' in t: ruins.append(f'{onde}: texto torto ({t[:60]})')
    # as ORDENS DE AGORA: o preço da luta é o do veio, e a vez a mais da LARGA aparece quando chega
    ks = [k for k in USAVEIS if unica_luta._b(k) in unica_luta.FEITIO and unica.feita(k, 'luta') and unica_luta.FEITIO[unica_luta._b(k)][2] != 'passiva' and unica_luta._minha(k)]; ks = ks if n >= 100 else ks[::4]; ord_ = 0
    for k in ks:
        o = U.HABS[k]
        for v in V.VEIOS:
            g = next((g for g in range(3) if veio.serve(o, g, v, 'luta')), None)
            if g is None: continue
            try: S, f = PL.monta(PL.cena(k), k, g)
            except Exception as e: ruins.append(f'{k}: a cena não monta ({type(e).__name__} {e})'[:90]); break
            f['unicas'][k]['v'] = v; f['controla'] = True; a = next((x for x in unica_luta.agora(S, f) if x['k'] == k), None); ord_ += 1
            if not a: ruins.append(f'{k} {v}: não aparece nas ordens de agora'); continue
            m = _na_mao(S, f, k, veio.numeros(o, g, v, 'luta')); fa = _diz_o_preco(o, m, v, 'luta', a['preco'] + ' ' + (a.get('veio') or '') + ' ' + (unica.limite_diz(m) or f"{m.get('usos')} por luta"))      # (a conta sai na linha à parte: `cabe`)
            if fa or not (a.get('veio') or '').startswith(V.NOME[v]): ruins.append(f'{k} {v}: a ordem de agora não diz {fa[:2]}')
            tela = next((leitura._linha(x, 48) for x in agora.opcoes(S, f) if x['k'] == k and x.get('unica') and x.get('preco')), '')      # (o jogador de magia) a tela cortava o preço em 64 letras, e o que ficava de fora era o que dói
            if tela and (tela.endswith('...') or v == 'fundo' and ('exposto' if veio.expoe(k) else 'na Defesa') not in tela): ruins.append(f'{k} {v}: a tela corta o preço ({tela[-40:]})')
            if v == 'largo':
                f.setdefault('unica_usos', {})[k] = [veio._base(o, g, 'luta')['usos'], 0, 0]; a = next(x for x in unica_luta.agora(S, f) if x['k'] == k); x = veio.numeros(o, g, v, 'luta', True)
                if f"{x['cansaco']} de cansaço" not in a['preco']: ruins.append(f'{k}: a vez a mais da LARGA não aparece no preço de agora')
    return ('VE6 O TEXTO: a linha da ordem, o preço, a conta e a ficha dizem o número do veio (o mesmo dicionário que a luta lê), a linha curta diz o veio, e o texto de quem não tem veio é o de sempre',
            f"{vistas} casas e {ord_} ordens de luta conferidas" + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:6]) if ruins else ''), not ruins)


# ---------- VE7 na luta ----------
def ve7(n):
    ruins = []; usadas = {v: set() for v in V.VEIOS}; pagas = 0; mais = 0; expostos = 0; lutas = 0; agora = [None]; nele = []; funda = 0
    gasta, poe, faz = unica.luta_gasta, unica_luta._poe, unica_luta.faz; golpes = []
    def olha(S, f, k, n_=None, sem=()):
        nonlocal pagas, mais
        x = agora[0]
        if not x or k != x[0] or f['nome'] != 'Dono': return gasta(S, f, k, n_, sem=sem)
        o = U.HABS[k]; ja = ((f.get('unica_usos') or {}).get(k) or [0])[0]; b = veio._base(o, x[1], 'luta'); quer = veio.numeros(o, x[1], x[2], 'luta', x[2] == 'largo' and ja >= (b.get('usos') or 0)); m = n_ or unica.luta_n(f, k)
        if k == 'palavra_engolida' and 'mana_custa' not in m: quer = {c: w for c, w in quer.items() if c != 'mana_custa'}      # (na reação a Mana é a do feitiço do outro: conferida à parte)
        antes = {a: f.get(a) or 0 for a in ('fol', 'mana', 'pv', 'cansa_mais', 'divida')}; r = gasta(S, f, k, n_, sem=sem); pagas += 1; usadas[x[2]].add(k)
        foi = {a: (f.get(a) or 0) - w for a, w in antes.items()}
        for a, c, s in (('fol', 'folego_custa', -1), ('mana', 'mana_custa', -1), ('cansa_mais', 'cansaco', 1), ('divida', 'divida', 1)):
            q = max(0, quer.get(c) or 0) if c not in sem else 0
            if round(foi[a] - s * q, 6): ruins.append(f'{k} {x[1]} {x[2]}: pagou {foi[a]} de {c}, e o preço dito é {q}')
        if (quer.get('pv') or 0) < 0 and 'pv' not in sem and -foi['pv'] != unica._pv_do_preco(f, quer): ruins.append(f'{k} {x[1]} {x[2]}: o PV do preço não é o dito')
        if quer.get('usos') and quer.get('por') in (None, 'luta') and ja + 1 > quer['usos']: ruins.append(f'{k} {x[1]} {x[2]}: usou {ja + 1}, e a conta é {quer["usos"]}')
        if x[2] == 'largo' and ja >= (b.get('usos') or 0): mais += 1
        if x[2] == 'leve' and m.get('acao'): ruins.append(f'{k}: a LEVE gastou ação')
        if x[2] == 'fundo': f['_foi_fundo'] = S['r']
        return r
    def ve(S, e, k, f, t, c, **m):
        if agora[0] and t is not None and c and e['lado'] != f['lado'] and str(k).split(':')[0] == agora[0][0] and t > TE.PRAZO_MAX: nele.append(f'{agora[0][0]} {agora[0][1]} {agora[0][2]}: pede {t} turnos num inimigo')
        return poe(S, e, k, f, t, c, **m)
    def sopro(S, f, ac):                                     # o fôlego que a linha das ORDENS DE AGORA diz é o que sai, com o golpe da arma dentro
        x = agora[0]
        if not x or f['nome'] != 'Dono' or ac[1] != x[0] or ac[4] == 'remate': return faz(S, f, ac)
        m = unica.luta_n(f, ac[1]); q = unica_luta.fol_do_golpe(unica_luta._b(ac[1]), m, unica_luta._troca_certa(S, f, unica_luta._b(ac[1]))); a = f['fol']; us = lambda: ((f.get('unica_usos') or {}).get(ac[1]) or [0])[0]; ja = us(); r = faz(S, f, ac)
        if q is not None and us() > ja and f['estado'] == 'pe':
            golpes.append(x[0])
            if a - f['fol'] != q and not (x[0] == 'troco' and m['golpes'] > 1): ruins.append(f"{x[0]} {x[1]} {x[2]}: o golpe tirou {a - f['fol']} de fôlego, e a linha diz {q}")
        return r
    unica.luta_gasta, unica_luta._poe, unica_luta.faz = olha, ve, sopro
    ks = [k for k in USAVEIS if veio._base(U.HABS[k], 0, 'luta') or veio._base(U.HABS[k], 2, 'luta')]; vezes = 1 if n < 100 else 2
    try:
        for j, k in enumerate(ks):
            for v in V.VEIOS:
                for g in ((0, 1, 2) if n >= 100 else ((j + len(v)) % 3,)):
                    if not veio.serve(U.HABS[k], g, v, 'luta'): continue
                    agora[0] = (k, g, v); luta.semente(31 * j + g)
                    for s in range(vezes):
                        try: S, f = _com_ela(k, g, v, 'AB'[s % 2]); luta.corre(S); lutas += 1
                        except Exception as e: ruins.append(f'{k} {g} {v}: {type(e).__name__} {e}'[:120]); break
    finally: unica.luta_gasta, unica_luta._poe, unica_luta.faz = gasta, poe, faz; agora[0] = None
    ruins += sorted(set(nele))
    # a FUNDA que aparece no registro foi paga: nenhuma entra na luta de graça
    deve = veio.deve; pagou = [0]; veio.deve = lambda S, f, c: (pagou.__setitem__(0, pagou[0] + 1), deve(S, f, c))[1]
    try:
        for j, k in enumerate(ks):
            for g in (0, 1, 2):
                if not veio.serve(U.HABS[k], g, 'fundo', 'luta'): continue
                luta.semente(57 * j + g); pagou[0] = 0; S, f = _com_ela(k, g, 'fundo', 'A', 1); luta.corre(S); nm = unica_luta._nm(k).lower(); fez = [x for x in S['log'] if nm in x.lower()]
                if fez and not pagou[0] and not any('armad' in x or '(junta' in x for x in fez): ruins.append(f'{k} {g}: a FUNDA agiu sem se pagar ({fez[0].strip()[:90]})')
                funda += bool(fez)
    finally: veio.deve = deve
    # o exposto da FUNDA: começa quando o turno acaba, vale até o fim da rodada, e só se diz a quem ainda tem o que temer
    def expoe(pal, k, v):
        S = _duelo(k, 0, v); f = S['L'][0]; S['quieto'] = False; r0 = S['r']; f['unicas'][k]['v'] = v; veio.deve(S, f, k) if v == 'fundo' else None
        no_golpe = (f.get('exposto') or 0) >= S['r'] and bool(f.get('exposto')); veio.cobra(S); return no_golpe, f.get('exposto') == S['r'], S
    a = expoe('quebra', 'quebra_dedo', 'fundo'); S = a[2]; f = S['L'][0]; dano = TE.EXPOSTO
    fatos = {'o exposto não vale no próprio golpe, e vale quando o turno acaba': a[0] is False and a[1] is True, f'exposto é +{unica._pc(dano - 1 if dano >= 1 else dano)}% no dano que leva, como o texto diz': '+50%' in veio.expoe_diz() and (dano in (0.5, 1.5)),
             'a luta diz que ele ficou exposto': any('foi fundo e ficou exposto' in x for x in S['log'])}
    S = _duelo('quebra_dedo', 0, 'fundo'); f = S['L'][0]; S['quieto'] = False; veio.deve(S, f, 'quebra_dedo'); veio.cobra(S, True); fatos['quem foi fundo por último na rodada não fica exposto a ninguém (nem a tela o diz)'] = not (f.get('exposto') or 0) >= S['r'] and not any('exposto' in x for x in S['log'])
    for k in V.GUARDA_DOBRA: a = expoe('', k, 'fundo'); fatos[f'{k}: a que chama o golpe não expõe por cima, e a luta não diz que expôs'] = not a[0] and not a[1] and not any('exposto' in x for x in a[2]['log'])
    dois = []                                                # (a equipe, leitura) o veio mexia no número de alvos: com três pedidos (FUNDO), ou com um (LEVE), o traço entre dois nunca saía
    for v in V.VEIOS:
        for g in (0, 1, 2): luta.semente(5); S, f = _com_ela('decalque', g, v, 'A', 1); t = PL.a_ordem(S, f, 'decalque', True); dois.append(bool(t) and t.count(' e ') == 1 and recusa(luta.ordem, S, t) is None)
    fatos[f'o traço entre dois liga dois em todo veio, e a ordem é aceita ({sum(dois)} de {len(dois)})'] = all(dois)
    def troco(v, q):                                         # o cansaço da soltura é só da conta cheia, e uma vez (saía em dobro na cheia, e uma vez na que não estava)
        luta.semente(3); S, f = _com_ela('troco', 2, v, 'A', 1); e = next(x for x in S['L'] if x['lado'] != f['lado']); f['x'], e['x'] = 0, 1; e['pv'] = e['pvmax'] = 9000; f['uni_troco0'] = 0; f['uni_levou'] = [e['nome']] * q; f['cansa_mais'] = 0; f['fol'] = f['folmax']
        faz(S, f, ('unica', 'troco', [e['nome']], None, None)); return f['cansa_mais']
    fatos[f"o Troco na Plena: a conta cheia cansa uma vez (o dobro no FUNDO), e a que não encheu não cansa ({[troco(v, q) for v in (None, 'fundo') for q in (4, 2)]})"] = [troco(v, q) for v in (None, 'fundo') for q in (4, 2)] == [1, 0, 2, 0]
    def engole(v, usos=0):
        import tabelas as T
        fk = next(x for x, y in T.FEITICOS.items() if y.get('mana', 0) > 1 and y['mana'] % 2 == 0 and y['grau'] <= 2); luta.semente(3); S, f = _com_ela('palavra_engolida', 0, v, 'A', 1); e = next(x for x in S['L'] if x['lado'] != f['lado']); f['x'], e['x'] = 0, 2; f['mana'] = f['mana_max'] = 40; e['mana'] = 40; f['reac'] = 1
        f['unica_usos'] = {'palavra_engolida': [usos, 0, 0]}; m = dict(unica.luta_n(f, 'palavra_engolida'), devolve_mana=0); jog = __import__('magia').jogada; vez = []
        __import__('magia').jogada = lambda *a, **c: dict(jog(*a, **c), falha=False, total=99 - 50 * (len(vez) or vez.append(1) or 0))      # (ele ganha a disputa: paga inteiro)
        try: unica_luta._engole(S, f, 'palavra_engolida', m, 'inimigo_lanca', quem=e, ac=('lanca', fk))
        finally: __import__('magia').jogada = jog
        return (40 - f['mana']) / T.FEITICOS[fk]['mana']
    d = [engole(None), engole('fundo'), engole('leve'), engole('largo'), engole('largo', 1)]; fatos[f'a Palavra Engolida: a Mana do feitiço do outro, em dobro no FUNDO e na vez a mais, metade no LEVE ({d})'] = d == [1, 2, 0.5, 1, 2]
    def caderno(v):                                          # quem cai com o nome aberto: dobra a dívida que saiu, e não a da vez a mais
        luta.semente(3); S, f = _com_ela('nome_no_caderno', 0, v, 'A', 1); e = next(x for x in S['L'] if x['lado'] != f['lado']); f['divida'] = 0; f['mana'] = 30
        faz(S, f, ('unica', 'nome_no_caderno', [e['nome']], None, None)); f['estado'] = 'morto'; unica_luta.caiu(S, f); return f['divida']
    d = [caderno(v) for v in (None, 'largo', 'fundo')]; fatos[f'o Nome no Caderno: caído com o nome aberto, a dívida dobra a que saiu ({d})'] = d == [2, 2, 4]
    for x, ok in fatos.items():
        if not ok: ruins.append(x)
    if len(set(golpes)) < 25: ruins.append(f'só {len(set(golpes))} únicas de golpe conferiram o fôlego')
    return ('VE7 NA LUTA: cada única com uso de luta, em cada veio: roda sem erro, paga exatamente o que a mesa diz, não passa da conta (a LARGA usa a vez a mais, em dobro), nada fica num inimigo mais de 3 turnos, e quem vai FUNDO fica exposto quando o turno acaba, até o fim da rodada',
            f"{lutas} lutas, {pagas} usos pagos ({', '.join(f'{V.NOME[v]} em {len(usadas[v])}' for v in V.VEIOS)}), {mais} vezes a mais, {funda} vezes a FUNDA no registro, e paga; {len(golpes)} golpes de {len(set(golpes))} únicas tiraram o fôlego que a linha da ordem diz" + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:6]) if ruins else ''), not ruins and (n < 100 or mais > 20))


def _com_ela(k, g, v, lado='A', seguro=None, c=None):
    """a luta da cena de k, com ela no veio v desde o começo (o que a cena já traz feito, como o aliado que ele viu cair, já o acha com o veio); a que é de ordem de outro módulo entra pela mesma ficha"""
    da = PL._da
    def com_veio(S, f, k_, g_):
        da(S, f, k_, g_)
        if k_ == k and f['nome'] == 'Dono' and v: f['unicas'][k_]['v'] = v
    PL._da = com_veio
    try:
        S, f = PL.monta(c or PL.cena(k), k, g, lado, seguro=seguro)
        if k not in (f.get('unicas') or {}): com_veio(S, f, k, g)
    finally: PL._da = da
    return S, f


def _duelo(k, g, v): S, f = _com_ela(k, g, v); S['L'].sort(key=lambda x: x is not f); return S


# ---------- VE8 fora da luta ----------
# os casos do banco do ofício em que a condição traz escrito o número de todo mundo: aqui ela se confere com o número do veio
NO_CASO = {'semente_guardada': lambda E, A, n: PO.P(E)['carga']['erva:0'] >= PO.P(A)['carga']['erva:0'] + n['rende'],
           'coracao_cru': lambda E, A, n: PO.curso(E, 'coracao_cru')['rastro'] == n['rastro'] and PO.P(E).get('divida', 0) == PO.P(A).get('divida', 0) + n['divida']}
def _oficio(k, g, v):
    """o caso k da oficina e do ermo (provas_unicas_oficio.CASOS) com o veio v: ('' ou o que houve, o que foi pago pela única dele, o mundo)"""
    passos, prova = PO.CASOS[k]; E, eu = PO.mundo(k, g); _poe(E['gente'][eu], v) if v else None; T = []; A = E; prata = __import__('mercado').prata_do_mundo(E)
    if v and unica._base(veio.a_unica(E['gente'][eu], E) or '') != k: return 'outra', E
    for x in passos:
        if callable(x): p0 = __import__('mercado').prata_do_mundo(E); x(E, eu); prata += __import__('mercado').prata_do_mundo(E) - p0; continue
        c = [y.format(it=E.get('_it'), ob=E.get('_ob')) if '{' in y else y for y in x] if isinstance(x, list) else x.format(it=E.get('_it'), ob=E.get('_ob')); A = copy.deepcopy(E); t = PO.cmd(E, c); T.append(t)
        if 'RECUSA: ' in t: return 'RECUSOU ' + t[t.index('RECUSA') + 8:][:120], E
    torto = estado.valida(E)
    if torto: return f'o mundo não confere: {torto[:1]}', E
    if __import__('mercado').prata_do_mundo(E) > prata: return 'nasceu prata', E
    return '' if (NO_CASO[k](E, A, veio.numeros(U.HABS[k], g, v, 'numeros')) if v and k in NO_CASO else prova(E, '\n'.join(T), A)) else 'a ordem não fez o que diz', E


def _gente(k, g, v):
    import mercado
    onde, arruma, ordem = PU._cenas_gente()[k]; c = PU._Cena(k, g, onde); _poe(c.p, v)
    if unica._base(veio.a_unica(c.p, c.E) or '') != k: return 'outra', c.E
    arruma(c); c.nasceu = 0; prata = mercado.prata_do_mundo(c.E); t = ordem(c)
    if mercado.prata_do_mundo(c.E) - c.nasceu > prata: return 'nasceu prata', c.E
    torto = estado.valida(c.E); return f'o mundo não confere: {torto[:1]}' if torto else '' if t else 'não disse nada', c.E


# as que o FUNDO recusa com razão nesta cena: o preço em dobro que quem a prova veste não tem (ou o alvo já teve a sua no dia)
def ve8(n):
    ruins = []; feitas = {v: set() for v in V.VEIOS}; pago = []; d = luta.D; paga = unica.gasta; recusas = 0
    def olha(E, pid, chave, **x):
        r = paga(E, pid, chave, **x); pago.append(unica._base(chave)); return r
    ks = [k for k in PO.CASOS if k in USAVEIS]; gs = [k for k in PU._so_dela() if k in PU._cenas_gente()]; passo = 1 if n >= 100 else 4
    with rascunho():
        for j, (k, faz) in enumerate([(k, _oficio) for k in ks[::passo]] + [(k, _gente) for k in gs[::passo]]):
            for v in V.VEIOS:
                g = (j // passo + len(v)) % 3 if n < 300 else None
                for g in ((0, 1, 2) if g is None else (g,)):
                    if g < PU.SO_DESDE.get(k, 0) or not veio.serve(U.HABS[k], g, v, 'numeros'): continue
                    r = None
                    try:
                        for s in range(1, 15 if faz is _oficio else 2):
                            PO._S[0] = s; luta.semente(s * 31 + g); pago.clear(); unica.gasta = olha
                            try: r, E = faz(k, g, v)
                            except SystemExit as e: r = f'RECUSOU {str(e)[:120]}'
                            except Exception as e: r = f'{type(e).__name__} {str(e)[:100]}'
                            if not r or r in ('outra', 'nasceu prata') or r.startswith('o mundo'): break
                    finally: luta.D = d; unica.gasta = paga
                    if not r and k not in pago and k != 'correia_cintura': r = 'saiu sem pagar o preço'      # (a correia só cobra de quem segura, quando alguém cai: a Presa Jurada FUNDA saía de graça)
                    if not r: feitas[v].add(k)
                    elif r.startswith('RECUSOU') and (v == 'fundo' and any(x in r for x in ('pede', 'não aguenta', 'não tem', 'falta', 'cansa')) or v == 'leve' and 'não valem' in r): recusas += 1      # o preço em dobro é de verdade: quem não o tem ouve quanto falta (e a troca de uma unidade só pede a que valha a outra)
                    elif r != 'outra': ruins.append(f'{k} {TC.DEGRAUS[g]} {v}: {r}')
        # o preço pago é o do veio, o cansaço também; e o LARGO fora da luta: a vez a mais custa em dobro, e a de depois se recusa
        R = {}
        for v, usos in ((None, 0), ('fundo', 0), ('leve', 0), ('largo', 0), ('largo', 1)):
            E, eu = PO.mundo('ultima_martelada', 0); _poe(E['gente'][eu], v) if v else None; o = U.hab('ultima_martelada'); m = veio.numeros(o, 0, v, 'numeros', bool(usos)) if v else veio._base(o, 0, 'numeros')
            x = unica._numeros_de(E, eu, 'ultima_martelada', {}); R[f'a Última Martelada {v or "comum"}: o preço que se paga é o do texto'] = x[2] == (m if not usos else veio.numeros(o, 0, v, 'numeros'))
        k = next(k for k in ('estojo_cheio', 'pedra_do_rio', 'emplastro_mascado', 'bolso_falso', 'ferida_repartida') if k in USAVEIS and veio.serve(U.HABS[k], 0, 'largo', 'numeros') and (veio._base(U.HABS[k], 0, 'numeros').get('por') == 'dia')); o = U.HABS[k]; E, eu = PO.mundo(k, 0) if PO.classe_de(k) else (None, None)
        if E and unica._base(veio.a_unica(E['gente'][eu], E) or '') == k:
            _poe(E['gente'][eu], 'largo'); b = veio._base(o, 0, 'numeros')['usos']; pr = []
            for u in range(b + 2):
                x = unica._numeros_de(E, eu, k, {}); q = unica._no_limite(E, eu, o, x[2], None); pr.append('não' if q else _soma_preco(x[2]))
                if not q: PO.aplica(E, ['pessoa', eu, 'marca.unicas', 'soma', unica.conta(E, eu, o, x[2])])
            R[f"{o['nome']} LARGA: {b} pelo preço de sempre, a seguinte mais cara, e a outra recusada ({pr})"] = pr[:b] == [pr[0]] * b and pr[b] not in ('não', pr[0]) and pr[b] > pr[0] and pr[b + 1] == 'não'
        # a obra começada guarda o veio: quem troca no meio não muda o que já começou
        E, eu = PO.mundo('ultima_martelada', 1); _poe(E['gente'][eu], 'fundo'); g0 = veio.guarda(E['gente'][eu], 'ultima_martelada', 1, E); import unica_oficio
        a = unica_oficio._num('ultima_martelada', g0); _poe(E['gente'][eu], 'leve'); R['o degrau guardado leva o veio, e o número lido depois da troca é o de antes'] = g0 == 1 + V.GUARDA * V.COD['fundo'] and a == unica_oficio._num('ultima_martelada', g0) == veio.numeros(U.hab('ultima_martelada'), 1, 'fundo', 'numeros') and unica_oficio._num('ultima_martelada', 1) == veio._base(U.hab('ultima_martelada'), 1, 'numeros')
    ruins += [k for k, ok in R.items() if not ok]
    return ('VE8 FORA DA LUTA: as ordens da oficina, do ermo e da gente saem com cada veio, o preço que se paga é o do texto (e se paga), nenhuma prata nasce, o estado fica inteiro; a LARGA vale uma vez a mais e não duas; a obra começada guarda o veio com que começou',
            f"{sum(map(len, feitas.values()))} ordens feitas ({', '.join(f'{V.NOME[v]} {len(feitas[v])}' for v in V.VEIOS)}); {recusas} recusadas com o porquê (falta o preço em dobro do FUNDO; a troca de uma unidade do LEVE)" + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:6]) if ruins else ''), not ruins)


def _soma_preco(n): return sum(abs(w) for w in _pontos(n).values())


# ---------- VE9 a faixa ----------
def assina(k, g, v):
    """a assinatura do que se mede: os números de luta deste veio neste degrau, e a cena"""
    return hashlib.sha1(json.dumps([veio.numeros(U.HABS[k], g, v, 'luta'), veio.numeros(U.HABS[k], g, v, 'luta', True), V.EXPOE, PL.cena(k)] + (['não expõe'] if v == 'fundo' and not veio.expoe(k) else []), sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]


def casas_de_luta(): return [(k, g, v) for k in PL.mediveis() if U.HABS[k]['quando'] != 'passiva' for g in (0, 2) for v in V.VEIOS if veio.serve(U.HABS[k], g, v, 'luta')]
def _vit(c, k, g, v, n, seed):
    q = 0.0
    for lado in 'AB':
        luta.semente(seed + (7919 if lado == 'B' else 0))
        for _ in range(n // 2):
            S, f = _com_ela(k, g, v, lado, c=c) if k else PL.monta(c, k, g, lado)
            luta.corre(S); q += 1 if S['fim'] == lado else 0 if S['fim'] in ('A', 'B') else 0.5
    return 100 * q / (2 * (n // 2))


def fora_da_faixa(k, g, d, n, folga=TC.FOLGA):
    """'' ou o que está fora: a entrada na faixa de entrada da raridade, a Plena até o teto dela; e na entrada nenhum veio passa de +15 onde a faixa não passa. O erro da medida conta a favor"""
    o = U.HABS[k]; (lo, hi), top = TC.ESCADA[o['raridade']]['valor']; er = 1.5 * 100 * (0.375 / n) ** 0.5
    if g == 0 and k not in PL.SO_TETO and d < min(lo, 0) - folga - er: return f'fraca na entrada ({d:+.1f}; {lo} a {hi})'
    if g == 0 and d > hi + folga + er: return f'forte na entrada ({d:+.1f}; {lo} a {hi})'
    if g == 2 and d > top + folga + er: return f'acima do teto na Plena ({d:+.1f}; {top})'
    if g == 2 and d < -folga - er: return f'atrapalha na Plena ({d:+.1f})'
    return ''


def _le():
    try: return json.load(open(MEDIDA, encoding='utf-8'))
    except OSError: return {}
def _a_comum(G, k, g):
    """a medida da de todo mundo nesta casa, com os mesmos dados do veio (o `guarda` a mede onde um veio saiu da faixa), ou None"""
    x = G.get(f'{k}|{g}|{V.COMUM}'); return x if x and x['sig'] == assina(k, g, None) else None


def fora(G, k, g, x):
    """'' ou o que está fora. Onde a de todo mundo, com os mesmos dados, já encosta no teto da raridade ou o passa, a habilidade é que é alta, e o veio se julga pelo que põe por cima dela: até a folga, com o erro das duas medidas"""
    f = fora_da_faixa(k, g, x['d'], x['n']); c = f and x['d'] > 0 and _a_comum(G, k, g); (lo, hi), top = TC.ESCADA[U.HABS[k]['raridade']]['valor']
    return '' if c and c['d'] >= (hi if g == 0 else top) and x['d'] - c['d'] <= TC.FOLGA + 1.5 * 100 * (0.25 / x['n'] + 0.25 / c['n']) ** 0.5 else f


REFAZ = 24                                                   # as casas cuja medida ficou velha (o número mudou no catálogo) medem-se na hora, até esta conta; acima dela a prova pede o `guarda`
def ve9(n):
    G = _le(); cs = casas_de_luta(); ch = lambda k, g, v: f'{k}|{g}|{v}'; nome = 'VE9 A FAIXA: cada única de luta com número, em cada veio que lhe serve, contra a mesma pessoa sem ela: a entrada na faixa da raridade, a Plena até o teto (a medida guardada, com a assinatura dos números, e uma amostra medida agora)'
    vale = {c: G[ch(*c)] for c in cs if ch(*c) in G and G[ch(*c)]['sig'] == assina(*c)}; nova = [c for c in cs if c not in vale]
    if len(nova) > REFAZ: return nome, f"{len(nova)} casas de {len(cs)} sem medida, ou com a medida velha ({', '.join(ch(*c) for c in nova[:4])}...): `python3 provas_veio.py guarda 100 fora` mede só estas", False
    for k, g, v in nova: c = PL.cena(k); vale[(k, g, v)] = dict(n=n, d=round(_vit(c, k, g, v, n, 101) - _vit(c, None, 0, None, 2 * n, 11), 1))
    saiu = [f'{ch(*c)}: {f}' for c in cs for f in [fora(G, c[0], c[1], vale[c])] if f]; media = {}; alta = [c for c in cs if fora_da_faixa(c[0], c[1], vale[c]['d'], vale[c]['n']) and not fora(G, c[0], c[1], vale[c])]
    [media.setdefault((v, g), []).append(vale[(k, g, v)]['d']) for k, g, v in cs]
    r = random.Random('ve9'); am = r.sample([c for c in cs if c not in nova], min(4 if n < 100 else 9, len(cs) - len(nova))); longe = []; er = 100 * (0.25 / n + 0.125 / n) ** 0.5
    for k, g, v in am:
        c = PL.cena(k); d = _vit(c, k, g, v, n, 77) - _vit(c, None, 0, None, 2 * n, 77); x = vale[(k, g, v)]
        if abs(d - x['d']) > 3.2 * (er ** 2 + 100 ** 2 * 0.375 / x['n']) ** 0.5: longe.append(f"{ch(k, g, v)}: {d:+.1f}, a guardada {x['d']:+.1f}")
    return nome, (f"{len(cs)} casas ({min(x['n'] for x in vale.values())} duelos cada uma, no mínimo" + (f"; {len(nova)} medidas agora, que a guardada era de outro número" if nova else '') + '); a média em pontos, na Recebida e na Plena: '
                  + ', '.join(f"{V.NOME[v]} {sum(media[(v, 0)]) / len(media[(v, 0)]):+.1f} e {sum(media[(v, 2)]) / len(media[(v, 2)]):+.1f}" for v in V.VEIOS)
                  + f"; fora da faixa: {len(saiu)}{': ' + '; '.join(saiu[:8]) if saiu else ''}" + (f"; em {len(alta)} a de todo mundo, com os mesmos dados, já está no teto, e o veio soma pouco a ela: " + '; '.join(f"{ch(*c)} {vale[c]['d']:+.1f}, a de todo mundo {_a_comum(G, c[0], c[1])['d']:+.1f}" for c in alta) if alta else '')
                  + f"; a amostra: {len(am) - len(longe)} de {len(am)}{': ' + '; '.join(longe) if longe else ''}"), not (saiu or longe)


def guarda(n, quais=''):
    """mede e guarda (só as pedidas; as outras ficam). A pessoa sem única mede-se uma vez por cena, com quatro vezes os duelos"""
    G = _le(); ch = lambda k, g, v: f'{k}|{g}|{v}'; cs = casas_de_luta(); vivas = {ch(*c) for c in cs} | {ch(k, g, V.COMUM) for k, g, _ in cs}; G = {k: x for k, x in G.items() if k in vivas}; sem = {}
    if quais == 'fora': cs = [c for c in cs if ch(*c) not in G or G[ch(*c)]['sig'] != assina(*c) or fora(G, c[0], c[1], G[ch(*c)])]
    elif quais: cs = [c for c in cs if c[0] in quais.split(',')]
    for j, (k, g, v) in enumerate(cs):
        c = PL.cena(k); cc = PL.chave_da_cena(c)
        if cc not in sem: sem[cc] = _vit(c, None, 0, None, 4 * n, 11)
        x = G[ch(k, g, v)] = dict(n=n, sig=assina(k, g, v), d=round(_vit(c, k, g, v, n, 101) - sem[cc], 1)); a = _a_comum(G, k, g)
        if fora_da_faixa(k, g, x['d'], n) and x['d'] > 0 and (not a or a['n'] < n): G[ch(k, g, V.COMUM)] = dict(n=n, sig=assina(k, g, None), d=round(_vit(c, k, g, None, n, 101) - sem[cc], 1))      # saiu por cima: a de todo mundo, com os mesmos dados
        if j % 10 == 9 or j == len(cs) - 1:
            with open(MEDIDA, 'w', encoding='utf-8') as a: a.write('{\n' + ',\n'.join(f'{json.dumps(x, ensure_ascii=False)}: {json.dumps(G[x])}' for x in sorted(G)) + '\n}\n')
            print(f'{j + 1} de {len(cs)}', flush=True)


# ---------- VE10 o save que já nasceu ----------
def ve10(n):
    import shutil, turno
    R = {}; src = os.path.join(AQUI, 'mundo'); vivo = None
    E = mundo(); R['ninguém do mundo do gerador tem veio'] = not any((p.get('marca') or {}).get(veio.MARCA) for p in E['gente'].values())
    pid, _ = _nasce(E, 0, 'a'); E['gente'][pid]['marca'].pop(veio.MARCA); a = turno.mesa(E); F = copy.deepcopy(E); velho = veio.voce; veio.voce = lambda E_: []
    try: b = turno.mesa(F)
    finally: veio.voce = velho
    R['o personagem de antes (sem a marca): a MESA não tem uma palavra do veio, e é a mesma com o módulo calado'] = a == b and 'veio da única' not in a and 'veio.py' not in a      # ("o veio escondido" da mina é outra coisa)
    R['e o estado dele vale'] = estado.valida(E) == []
    if os.path.exists(os.path.join(src, 'relogio.json')):
        with rascunho() as d:
            shutil.copytree(src, d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('saidas', 'lutas')); S = estado.carrega(); vivo = estado.eu(S)
            R['o save ao lado do motor (numa cópia) abre, vale, e ninguém nele tem veio'] = estado.valida(S) == [] and not any((p.get('marca') or {}).get(veio.MARCA) for p in S['gente'].values() if isinstance(p, dict)) and veio.voce(S) == []
    return _fim('VE10 O SAVE QUE JÁ NASCEU não sente nada: sem a marca, tudo como sempre (a entrada no save não é preciso)', R)


# ---------- VE11 do mundo à luta, e de volta ----------
def ve11(n):
    """o caminho do jogo inteiro: nasce, abre a luta pelo ato.luta_nova (quem leva a pessoa é o estado.lutador), dá a ordem pelo ato.luta_roda até acabar, e o fecho devolve o preço ao mundo"""
    import ato, pessoas
    ruins = []; vistos = set(); conta = dict(lutas=0, usos=0, mais=0, expostos=0); mudo = 0
    with rascunho() as d:
        E0 = mundo(); quieto(cria.perguntas, E0); bs = cria.bercos(E0); cen = os.path.join(d, 'cen.json')
        for i, x in enumerate(bs):
            for j, b in enumerate(TB.BUILDS[x['molde']]):
                k = veio.a_unica(dict(classe=dict(chave=b['classe']))); o = U.HABS[k]
                if k in vistos: continue                    # (uma build por única)
                vistos.add(k)
                if n < 100 and len(vistos) % 3 != 1: continue
                for v in (None,) + V.VEIOS:
                    E = mundo(); pid, _ = _nasce(E, i, 'abc'[j], v); p = E['gente'][pid]; nm = f"{b['nome']} {v or 'sem veio'}"; serve = v in V.VEIOS and veio.serve(o, 0, v, 'luta')
                    for so_visto in (False, True):
                        u = (pessoas.ficha(estado.lutador(E, pid, visivel=so_visto)).get('unicas') or {}).get(k)
                        if u is None: mudo += 1
                        elif u.get('v') != (v if serve else None): ruins.append(f"{nm}: na ficha da luta o veio é {u.get('v')}")
                    if u is None or not U.palavras(o): continue
                    json.dump(dict(A=[dict(id=pid)], B=[dict(nome='Bruto', nivel=2, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))], inicio='perto', luz=True), open(cen, 'w', encoding='utf-8'))
                    c = p.setdefault('carga', {}); [c.__setitem__(m, 6) for m in ('erva:0', 'couro:0', 'cura:0')]; p['moedas'] = 60; c0, k0, m0 = dict(c), p['corpo']['cansaco'], p['moedas']; luta.semente(500 + i * 10 + j); arq = f'v{i}{j}{v}.json'
                    quieto(ato.luta_nova, E, cen, arq); log = ''; caminho = os.path.join(d, 'lutas', arq); f = None
                    for _ in range(60):
                        S = json.load(open(caminho, encoding='utf-8')); f = next(y for y in S['L'] if y.get('id') == pid)
                        if S['fim']: break
                        t = PL.a_ordem(S, f, k, teima=True) if k in unica_luta.FEITIO else None; t = [t.replace('Dono: ', f['nome'] + ': ', 1)] if t else []
                        try: log += quieto(ato.luta_roda, E, caminho, t)
                        except SystemExit as e: ruins.append(f'{nm}: a ordem {t} foi recusada: {str(e)[:120]}'); break
                    conta['lutas'] += 1; q = ((f.get('unica_usos') or {}).get(k) or [0])[0]; conta['usos'] += q; b0 = veio._base(o, 0, 'luta'); p = E['gente'][pid]
                    if not S['fim']: ruins.append(f'{nm}: a luta não acabou'); continue
                    mau = estado.valida(E)
                    if mau: ruins.append(f'{nm}: o estado: {mau[0][:100]}')
                    if p['estado'] != 'vivo': continue
                    if v == 'largo' and serve and q > (b0.get('usos') or 0): conta['mais'] += 1
                    if v == 'fundo' and serve and q: conta['expostos'] += 'foi fundo e ficou exposto' in log
                    if q > (veio.numeros(o, 0, v, 'luta').get('usos') if serve else b0.get('usos') or 0): ruins.append(f'{nm}: usou {q} vezes')
                    if p['corpo']['cansaco'] < k0 + M.LUTA_CANSA + (f.get('cansa_mais') or 0): ruins.append(f"{nm}: o cansaço do preço não voltou ({p['corpo']['cansaco']})")
                    if v == 'largo' and serve and q > (b0.get('usos') or 0) and not (f.get('cansa_mais') or 0) >= V.CANSA_LARGO: ruins.append(f'{nm}: a vez a mais não cansou')
                    for m, w in (f.get('uni_gasto') or {}).items():
                        if p['carga'].get(m, 0) > c0.get(m, 0) - w: ruins.append(f'{nm}: a carga não desceu ({m} {w})')
                    if (f.get('uni_prata') or 0) > 0 and p['moedas'] > m0 - f['uni_prata'] + 1: ruins.append(f'{nm}: a prata do preço não saiu')
    return ('VE11 DO MUNDO À LUTA E DE VOLTA: quem nasceu com veio entra na luta com ele (pela ficha que o estado dá, a da luta e a da MESA), a ordem sai pelo comando do jogo, e o preço do veio (o cansaço, a carga, a prata) fica no mundo depois do fecho; quem não escolheu entra com a de todo mundo',
            f"{len(vistos)} únicas de quem nasce, {conta['lutas']} lutas até o fim, {conta['usos']} usos, {conta['mais']} lutas com a vez a mais do LARGO, {conta['expostos']} em que o FUNDO o deixou exposto" + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:6]) if ruins else ''), not ruins and conta['usos'] > 0 and not mudo)


# ---------- VE12 a bolsa e a escada ----------
def ve12(n):
    """a conta exata (sem dado) das duas leis da casa que o FUNDO podia furar: a poção e a peça trocadas por outra coisa nunca valem mais do que valiam (as metas da CU9), e a obra com a única não passa
    da chance de quem está um degrau acima (a escada, 33.14, a meta da CU8). O degrau guardado na obra leva o veio dentro (veio.guarda), e é por ele que o número sai aqui"""
    import math, mercado, oficio, tabelas_mercado as C, tabelas_oficio as TO, unica_oficio as O, provas_oficio as PO, provas_unicas_oficio as PU, provas_mercado as PMe, provas_unicas as PUn
    ruins = []; trocas = contas = 0; topo = (0, ''); nm = lambda k, v, g: f"{U.HABS[k]['nome']} {V.NOME[v]} na {TC.DEGRAUS[g]}"; com = lambda g, v: g + V.GUARDA * V.COD[v]
    for v in V.VEIOS:
        for g in (0, 1, 2):
            if veio.serve(U.HABS['gota_forte'], g, v, 'numeros'):
                q = O._num('gota_forte', com(g, v)); q = q['doses_que_entram'] / q['doses_que_saem']
                for po in C.POCAO_BASE:
                    for c in (0, 1):
                        trocas += 1
                        if q * C.base(M.materia(po, c)) < C.base(M.materia(po, c + 1)): ruins.append(f"{nm('gota_forte', v, g)}: {q:g} doses de {po} {c} valem menos que a de cima")
            if veio.serve(U.HABS['volta_ao_fogo'], g, v, 'numeros'):
                q = O._num('volta_ao_fogo', com(g, v))['materia_volta']
                for c in (0, 1, 2):
                    for fam in TO.MATERIA_ARMA:
                        it = oficio.item('arma', c, familia=fam, dono='eu'); m = sum(math.floor(q * x) * (C.base(b) or 0) for b, x in oficio.materia_de(oficio.molde('arma', c, familia=fam)).items() if b.startswith('metal')); trocas += 1
                        if m > C.PAGA_PECA * mercado.valor(it): ruins.append(f"{nm('volta_ao_fogo', v, g)}: o metal da {fam} {c} vale mais que a peça vendida")
    with rascunho():
        memo = {}; conta = lambda q, cat: memo.setdefault((q, cat), (lambda E: (E, oficio.valor(E, 'eu', cat)))(PO.ferreiro_de(q)))
        for q, cat, sobe in PU.ESCADA[::1 if n >= 100 else 2]:
            E, c0 = conta(q, cat); a = min(cat, c0['teto']); b0 = PU._acima(c0['chances'], a); lim = PU._acima(conta(sobe, cat)[1]['chances'], a)
            for v in V.VEIOS:
                for g in (0, 1, 2):
                    G = com(g, v)
                    for k in tuple(PU.DITAS) + ('ultima_martelada', 'brasa_na_cinza', 'ferro_com_sede'):
                        if not veio.serve(U.HABS[k], g, v, 'numeros'): continue
                        x = O._num(k, G); c = None; contas += 1
                        if k == 'carcaca_unica' and (cat < 3 or TO.VALOR_NUCLEO.get(cat, 0) > x['nucleo_vale']) or k == 'bigorna_real' and cat < 3: continue
                        if k in PU.DITAS: c = oficio.valor(E, 'eu', cat, un={k: dict(g=G, cat=cat, **PU.DITAS[k])}); w = PU._acima(c['chances'], a)
                        elif k == 'ferro_com_sede': w = O._com_soma(c0, a, x['soma_parte'] * x['usos'])
                        else:                                 # (as dos dados, no melhor uso possível, dado por dado)
                            ps = O._partes_do(x, dict(quarto='acaso', id=None)) or TO.PARTES + ('acaso',)
                            como = ('de_novo', x['soma_parte'], bool(x['fica_melhor'])) if k == 'ultima_martelada' else ('face', lambda f, s, y=x['entra_valendo_ate']: y if s < y else None); w = max(O._politica(c0, 'forja', 'acaso', None, a, z, como) for z in ps)
                        if w > lim + 0.005: ruins.append(f'{nm(k, v, g)}: {q}, obra {cat}, {w:.0%} (o degrau de cima: {lim:.0%})')
                        if c and c['teto'] != c0['teto']: ruins.append(f'{nm(k, v, g)}: sobe o teto da obra')
                        if w - b0 > topo[0]: topo = (w - b0, f'{nm(k, v, g)} ({q}: {b0:.0%} vira {w:.0%}, e o de cima tem {lim:.0%})')
            un = {k: dict(g=com(1, 'fundo'), cat=cat, **PU.DITAS[k]) for k in ('obra_prometida', 'dente_na_liga', 'rebite_dobrado')}; c = oficio.valor(E, 'eu', cat, un=un)
            if c['soma'] - c0['soma'] > O.SOMA_OBRA: ruins.append(f"três FUNDAS juntas somam {c['soma'] - c0['soma']} à obra")
        # o mato: uma estação (91 dias) de quem a usa no FUNDO, na Plena, todo dia em que ela deixa, por cima de quem não a tem: o teto é o da CU9 (os outros degraus do FUNDO têm os números do de cima, que ela já mede)
        ks = [k for k in PU.CAMPO if k in USAVEIS and veio.serve(U.HABS[k], 2, 'fundo', 'numeros')]; ks = ks if n >= 100 else ks[::3]; mato = []; velho = PU.mundo; no = [None]
        def com_marca(k, g=0, *a, **q):
            E, eu = velho(k, g, *a, **q)
            if no[0]: _poe(E['gente'][eu], no[0])
            return E, eu
        PU.mundo = com_marca
        try:
            for k in ks:
                no[0] = 'fundo'; a = [PU.estacao(k, 2, True, s) for s in (0, 1)]; no[0] = None; b = [PU.estacao(k, 2, False, s) for s in (0, 1)]; da, ag = (sum(x[i] for x in a) / 2 - sum(x[i] for x in b) / 2 for i in (0, 1)); mato.append((round(da, 1), U.HABS[k]['nome']))
                if da > PU.CAMPO_MAX or ag > PMe.MINA_DEPOIS: ruins.append(f"{nm(k, 'fundo', 2)}: {da:+.1f} de matéria e {ag:+.1f} de prata por dia")
        finally: PU.mundo = velho
        # a prata: o ferreiro da Venda Quente, uma espada Rara nova por dia, 28 dias, na Firmada com o FUNDO, contra a paga de um oficial (a CU11; na Plena o FUNDO dela é a de todo mundo, que a CU11 já mede)
        quente = ''
        if n >= 100:
            cena = PUn._Cena; teto = M.SALARIO['oficial'] * M.JORNADA * 28
            class Funda(cena):
                def __init__(c, k, g, *a, **q):
                    cena.__init__(c, k, 1 if k == 'vendido_quente' else g, *a, **q)
                    if k == 'vendido_quente': _poe(c.p, 'fundo')
            PUn._Cena = Funda
            try: a, b, q, e = PUn._laco_da_quente(2, 28); quente = f'; a Venda Quente FUNDA na Firmada, {a - b:+d} de prata em 28 dias ({q} vendas; o teto: {teto})'
            finally: PUn._Cena = cena
            if a - b > teto or not q: ruins.append(f'a Venda Quente FUNDA na Firmada: {a - b:+d} em {q} vendas')
    return ('VE12 A BOLSA E A ESCADA: com os números de cada veio, a dose e a peça trocadas por outra coisa nunca valem mais do que valiam; a obra não passa da chance de quem está um degrau acima, o teto dela não sobe, e o que as únicas somam não passa do limite; e o FUNDO, no mato e no balcão, não passa do teto da casa',
            f"{trocas} trocas e {contas} obras, na conta exata; a que mais rende: {topo[1]}; {len(mato)} estações no mato, a melhor {'%+.1f' % max(mato)[0]} de matéria por dia ({max(mato)[1]}; o teto: {PU.CAMPO_MAX}){quente}" + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:6]) if ruins else ''), not ruins and trocas > 0 and contas > 0)


def ve13(n):
    """o que o jogador LÊ, e não o dicionário por baixo: a linha da tela do celular (leitura._linha, que corta), a frase de cada veio, o nome por que se chama a habilidade, o que se diz que se pagou"""
    import agora, leitura, unica_oficio as UO
    ruins = []; linhas = 0; R = {}; conv = U.hab('convite'); ks = [k for k in USAVEIS if unica_luta._b(k) in unica_luta.FEITIO and unica.feita(k, 'luta') and unica_luta._minha(k)]; ks = ks if n >= 100 else ks[::4] + ['de_pe']
    for k in ks:
        o = U.HABS[k]
        for v in V.VEIOS:
            g = next((g for g in range(3) if veio.serve(o, g, v, 'luta')), None)
            if g is None: continue
            S, f = PL.monta(PL.cena(k), k, g); f['unicas'][k]['v'] = v; f['controla'] = True; a = next((x for x in agora._unicas(S, f) if x['k'] == k and x['pode'] and not x.get('pronta')), None)
            if not a: continue
            for larg, _, _ in __import__('tabelas_leitura').TEXTO:
                if larg <= 0: continue
                x = leitura._linha(a, larg); linhas += 1; dele = x.split(V.NOME[v] + ':')[-1].split(' · ')[0] if V.NOME[v] + ':' in x else ''
                if not dele: ruins.append(f"{o['nome']} {v}: a linha de {larg} letras não diz o que o veio faz ({x[-90:]})")
                if v == 'fundo' and veio.expoe(k) and V.EXPOSTO_CURTO not in x: ruins.append(f"{o['nome']} FUNDO: a linha de {larg} letras corta o exposto ({x[-90:]})")
            t = leitura._linha(a, 400); fa = _diz_o_preco(o, _na_mao(S, f, k, veio.numeros(o, g, v, 'luta')), v, 'luta', t, True)
            if fa: ruins.append(f"{o['nome']} {v}: a tabela inteira corta o preço ({fa[:2]})")
        # a vez a mais da LARGA custa o dobro em tudo o que se paga, também na guarda que se abre
        g = next((g for g in range(3) if veio.serve(o, g, 'largo', 'luta')), None)
        if g is not None and k in V.GUARDA_ABERTA: R[f"{o['nome']} LARGO: a vez a mais abre a guarda em dobro"] = veio.numeros(o, g, 'largo', 'luta', True)['defesa'] == 2 * veio._base(o, g, 'luta')['defesa']
    R['o Convite LARGO e a Palavra na Boca LARGA: a vez a mais abre a guarda em dobro'] = all(veio.numeros(U.hab(k), g, 'largo', 'luta', True)['defesa'] == 2 * veio._base(U.hab(k), g, 'luta')['defesa'] for k in V.GUARDA_ABERTA for g in range(3) if veio.serve(U.hab(k), g, 'largo', 'luta'))
    t = '\n'.join(veio.mostra(conv, 0, 'fundo')); R['o texto do Convite FUNDO não diz que ele fica exposto (paga com a guarda)'] = 'exposto na luta' not in t and V.GUARDA_DOBRA_DIZ in t
    t = '\n'.join(veio.mostra(U.hab('quebra_dedo'), 0, 'fundo')); R['e o de quem fica exposto o diz'] = 'o deixa exposto na luta' in t
    mal = [f'{o["nome"]} {q}' for o in (U.HABS[k] for k in USAVEIS if '+' not in k) for q, w in (('luta', 'exposto na luta'), ('numeros', 'mais cansado')) if (w in veio.diz_veio('fundo', o)) != (q in veio._lados(o) and any(veio.serve(o, g, 'fundo', q) for g in range(3)) and not (q == 'luta' and not veio.expoe(o['chave'])))]
    R[f'a frase do FUNDO só cobra o que esta habilidade cobra (o exposto na luta, o cansaço fora dela) ({mal[:3]})'] = not mal
    R['a guarda aberta em dobro da vez a mais é preço, e não se diz que ela vale menos'] = not any('vale menos' in veio.lado_diz(U.hab(k), 0, 'largo', 'luta') for k in V.GUARDA_ABERTA)
    R['a Última Martelada gasta o martelo de forja, e não a peça da obra'] = '4 de durabilidade do martelo de forja' in veio.lado_diz(U.hab('ultima_martelada'), 0, 'fundo', 'numeros')
    R['o Rebite gasta a armadura, e o Racha-Tábua, o escudo: a linha não diz "a arma do alvo"'] = not any('a arma do alvo perde' in veio.lado_diz(U.hab(k), 0, 'fundo', 'luta') for k in ('ultima_martelada', 'porta_abaixo')) and 'a arma do alvo perde' in veio.lado_diz(U.hab('vendido_quente'), 0, 'fundo', 'luta')
    with rascunho():
        E, eu = PO.mundo('quebra_dedo', 0) if PO.classe_de('quebra_dedo') else (PU.quieto(__import__('vila_teste').cria), None)
        sem = [o['nome'] for o in (U.HABS[k] for k in USAVEIS if '+' not in k) if not veio.de_quem(E, o['nome']) or veio.de_quem(E, o['nome'].upper())['nome'] != o['nome'] or veio.de_quem(E, o['nome'].split(' ', 1)[-1] if o['nome'].split(' ')[0] in ('o', 'a', 'os', 'as') else o['nome'])['nome'] != o['nome']]
        R[f'`veio.py ver` atende pelo nome que a tela escreve, com o artigo ou sem ele ({sem[:4]})'] = not sem
        R['e pelo nome da classe'] = (veio.de_quem(E, 'o Malhador') or {}).get('chave') == 'ultima_martelada'
        # o que o Cheiro de Gente diz que custou é o que o corpo pagou
        for v, usos in (('fundo', 0), ('largo', 0), ('largo', 1), ('leve', 0)):
            g = next(g for g in range(3) if veio.serve(U.hab('cheiro_de_gente'), g, v, 'numeros')); E, eu = PO.mundo('cheiro_de_gente', g); _poe(E['gente'][eu], v); o = U.hab('cheiro_de_gente'); b = veio._base(o, g, 'numeros')['usos']
            for _ in range(usos * b): PO.aplica(E, ['pessoa', eu, 'marca.unicas', 'soma', unica.conta(E, eu, o, unica.tem(E['gente'][eu], 'cheiro_de_gente', E)[2])])
            c0 = E['gente'][eu]['corpo']['cansaco']; s = UO.surpresa(E, eu, 'A', gente=True); t = UO.aviso(E, eu); q = E['gente'][eu]['corpo']['cansaco'] - c0; R[f'o Cheiro de Gente {v}{" (a vez a mais)" if usos else ""} diz o cansaço que pagou ({q}: {t.strip()[-40:]})'] = s != 'A' and (f'({q:g} de cansaço)' in t if q else 'de cansaço' not in t)
    ruins += [k for k, ok in R.items() if not ok]
    return ('VE13 A TELA: a linha que cabe no celular diz o que o veio faz e que ele fica exposto (e a tabela inteira diz o preço inteiro), a vez a mais da LARGA dobra também a guarda aberta, o Convite não se diz exposto, o Rebite gasta a armadura, `ver` atende pelo nome da tela, e o que se diz que custou é o que se pagou',
            f'{linhas} linhas da tela e {len(R)} conferidas' + (f': ERRADO ({len(ruins)}): ' + ' · '.join(ruins[:6]) if ruins else ''), not ruins and linhas > 0)


BANCO = dict(ve1=ve1, ve2=ve2, ve3=ve3, ve4=ve4, ve5=ve5, ve6=ve6, ve7=ve7, ve8=ve8, ve9=ve9, ve10=ve10, ve11=ve11, ve12=ve12, ve13=ve13)
def provas(n=100, so=None):
    out = []
    for k, f in BANCO.items():
        if so and k not in so: continue
        try: out.append(f(n))
        except SystemExit as e: out.append((k.upper(), f'QUEBROU: {str(e)[:300]}', False))
        except Exception as e: import traceback; out.append((k.upper(), f'QUEBROU: {type(e).__name__}: {e} · {" · ".join(x.strip() for x in traceback.format_exc().splitlines()[-5:-1])[:400]}', False))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['guarda']: guarda(int(a[1]), a[2] if len(a) > 2 else ''); sys.exit(0)
    res = provas(int(a[0]) if a and a[0].isdigit() else 100, [x for x in a if x in BANCO])
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}")
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam."); sys.exit(0 if all(p for _, _, p in res) else 1)
