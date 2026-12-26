#!/usr/bin/env python3
"""provas_terras_passado.py — A ETAPA DA VARIEDADE: A PROVA DAS MASMORRAS COM PASSADO E DA FOLHA (terras_passado.py; o desenho: 13_lugares.md, §7, §8 e §16).      (variedade)

As metas, escritas ANTES de rodar:
  P1 O SILÊNCIO: sem o marco, a mesma descida gravada (duas masmorras, com luta, procura, recuo e saída), a semana de um rival e a conferência das missões saem idênticas byte a byte às do motor de antes desta parte.
  P2 AS BOCAS: `descer`, `ir`, `voltar`, `recuar`, `acerta` e `sair` funcionam pelas 19 bocas (8 entradas e 11 outras), com `estado.valida` vazio depois de cada uma; a boca que ele não conhece recusa com as
     mesmas palavras da que não existe; quem sai por outra boca chega ao povoado dela, com a companhia; a sala escondida abre de dentro.
  P3 AS MARCAS: as 35 existem, em sala que há, com um dos sete olhos; ao menos 3 (no Covil, 2) sem passar pelo chefe do fundo; um anão ferreiro sozinho lê inteiras de 1 a 3 por masmorra; a meia vale meia; a
     cópia mostrada na vila completa; no escuro não se lê; a linha de graça sai uma vez por sala.
  P4 A HISTÓRIA: a tela nunca diz se ele acertou; a certa traz +3 e alguém; a errada cai (1 em 8 por semana) com −6 e a farpa; a missão de investigar aceita a conclusão dada, certa ou não.
  P5 OS FINS: cada um dispara, só com os verbos da tabela, `estado.valida` vazio e a prata do mundo igual; o que acaba escreve `limpa`, e a frente, a missão e o rival o leem; em 400 semanas de rival sobra ao menos
     um fim por masmorra; o que a tela mostra não conta os outros.
  P6 A FOLHA: vaza nas taxas da tabela (±20%); cada traço serve para o que diz; o morto deixa a do corpo e o herdeiro recebe a da casa; a folha errada engana.
  P7 O RISCO E O BARRO: três por sala, 60 letras; o rival que lê o falso volta (1 em 2); a ordem dita deixa passar, e a escrita segura.
  P8 A CONTA: a prata do mundo é a mesma em todo comando; nenhuma tela traz a resposta, os fins nem as bocas antes da hora; a virada desta parte em até 2 ms; o save cresce menos de 1 KB por semana.

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_terras_passado.py [P1 P2 ...]"""
import contextlib, hashlib, io, json, os, pickle, random, re, secrets, subprocess, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_terras_passado_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(713); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, gera, cria, peso, ato, masmorra as MS, gente, caderno, caixa, frentes, missoes, rivais, ganchos as G, etapa_variedade as V, tabelas_mundo as M, tabelas_segredo as TS
import terras as Z, terras_passado as X, tabelas_terras_passado as T
G.carrega()
RES = {}; T0 = time.time(); S = TS.TERRAS
def clona(x): return pickle.loads(pickle.dumps(x, 5))
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: r = fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
    return r['texto'] if isinstance(r, dict) and 'texto' in r else r
def h(x): return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='a prova') if ef else None
def oc(E, k, v): ap(E, Z.oc_ef(k, v))
def cmd(E, n, *pos, **op): return q(X.COMANDOS[n][0], E, estado.eu(E), [str(x) for x in pos], op)
def bloco(E, n=1): estado.aplica(E, 'tempo', [['relogio', n]], texto='passa')
def ate(E, b):
    while E['relogio']['bloco'] != b: bloco(E)
def dia(E, n=1):
    for _ in range(n): bloco(E, M.BLOCOS_DIA); X.virada(E)
def tam(E): return len(json.dumps({k: v for k, v in E.items() if k != '_novos'}, ensure_ascii=False))      # o save; os eventos vão para o arquivo deles
def prata(E): return estado.prata_do_mundo(E) if hasattr(estado, 'prata_do_mundo') else sum(p.get('moedas', 0) for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values() if isinstance(l, dict))
@contextlib.contextmanager
def parado():
    v = ato._mundo_vira; ato._mundo_vira = lambda E: None
    try: yield
    finally: ato._mundo_vira = v


_B = {}
def mundo(terras=True):
    if not _B:
        E = gera.mundo(5)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); _B['cru'] = pickle.dumps(E, 5); q(V.entra, E, frentes=('reinos', 'alma', 'terras')); _B['v'] = pickle.dumps(E, 5)
    if not terras: E = pickle.loads(_B['cru']); estado.da_etapa_registra(E); return E, estado.eu(E)
    if 't' not in _B:
        E = pickle.loads(_B['v'])
        if not Z.vale(E): estado.aplica(E, 'entrada', [['mundo', 'oculto', 'entrada/terras', 'poe', 1]], texto='a prova')
        for t, ef, tx, l in X.efeitos_entrada(E):
            if not E['lugares'].get(l, {}).get('bocas'): estado.aplica(E, t, ef, onde=l if l in E['lugares'] else None, texto=tx)
        eu = estado.eu(E); E['turno']['notas'] = []; ap(E, ['pessoa', eu, 'moedas', 'soma', 400], ['pessoa', eu, 'carga.tocha', 'soma', 40], ['pessoa', eu, 'carga.comida', 'soma', 60]); _B['t'] = pickle.dumps(E, 5)
    E = pickle.loads(_B['t']); estado.da_etapa_registra(E); return E, estado.eu(E)
OITO = list(T.PUBLICO); BOCAS = [(m, k) for m in OITO for k in ['a'] + sorted(S['BOCAS'].get(m) or {})]
def vazia(E, mid):
    """a masmorra sem ninguém nem armadilha (para andar nela sem luta)"""
    for n in E['lugares'][mid]['niveis']:
        for s in n['salas']: E['lugares'][s].update(bichos={}, armadilhas=[]); E['lugares'][s].pop('chefe', None); E['lugares'][s].pop('dragao', None)
    E['lugares'][mid].update(vagantes={}); [x.update(estado='aberta') for x in (E['lugares'][mid].get('portas') or {}).values()]
def de_onde(E, mid, k):
    """o povoado de onde se vai a esta boca"""
    if k == 'a': return X._vilas(E, mid)[0]
    de = E['lugares'][mid]['bocas'][k]['de']; return de if X._povoado(E, de) else sorted(v for v in E['lugares'][de]['vizinhos'] if X._povoado(E, v))[0]
def poe(E, mid, k, com=0):
    """ele ali, com a boca aprendida e o que ela pede cumprido; devolve quem vai junto"""
    eu = estado.eu(E); l = de_onde(E, mid, k); ap(E, ['pessoa', eu, 'lugar', 'poe', l]); C = []
    if com: C = [x for x, y in E['gente'].items() if y.get('estado') == 'vivo' and y.get('lugar') == l and x != eu and not estado.fora(E, x) and (y.get('idade') or 30) >= 18 and not y.get('rival')][:com]
    if k != 'a':
        b = E['lugares'][mid]['bocas'][k]
        if b.get('regra') == 'passo': oc(E, 'passo', dict(aberto=True, lid='grutas_do_vento'))
        if b.get('guarda') == 'posto': oc(E, 'posto', dict(aberto=True, lid=b['de'], vazio=1))
        ap(E, *X.boca_ef(E, eu, mid, k))
        while b.get('regra') == 'passo' and not X._contrapeso(E): bloco(E, M.BLOCOS_DIA)
    return C


# ---------- P1 ----------
def P1():
    roda = r'''
import sys, os, pickle, json, hashlib, contextlib, io, random, secrets
rr = random.Random(5); secrets.randbelow = lambda n: rr.randrange(n); secrets.choice = lambda x: rr.choice(x)
sys.dont_write_bytecode = True; sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1])
import estado, masmorra as MS, missoes, rivais, viagem, ato, ganchos as G
import leitura; leitura.LIGADA = False
G.carrega(); O = []
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: r = fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
    return r['texto'] if isinstance(r, dict) and 'texto' in r else r
for mid, vila, s2 in (('ruinas_da_garca', None, '_2'), ('toca_do_sal', None, '_2')):
    E = pickle.load(open(sys.argv[2], 'rb')); estado.da_etapa_registra(E); eu = estado.eu(E)
    vila = sorted(l for l, x in E['lugares'].items() if x.get('pop') and mid in MS.masmorras(E, l))[0]
    estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', vila], ['pessoa', eu, 'carga.tocha', 'soma', 9]], texto='a prova')
    O.append(q(MS.descer, E, eu, mid, luz='tocha')); O.append(q(MS.procurar, E, eu)); O.append(q(MS.ver, E, eu)); O.append(q(MS.ir, E, eu, MS._viz(E, mid + '_1')[0], True))
    for _ in range(10):
        d = MS.descida(E['gente'][eu])
        if not d: break
        f = d['fase']
        if f == 'encontro': O.append(q(MS.recuar if _ % 3 else MS.atacar, E, eu))
        elif f == 'luta': O.append(q(MS.luta_roda, E, eu, [E['gente'][eu]['nome'] + ': recuar']))
        elif f == 'armadilha': O.append(q(MS.recuar, E, eu))
        else: O.append(q(MS.procurar, E, eu)); O.append(q(MS.sair, E, eu))
    rv = rivais.rivais(E); O.append(q(rivais._limpa, E, rv[0], rivais.grupo(E, rv[0]), mid, estado.sorte(E, 'prova')))
    for k, m in sorted((E['mundo'].get('missoes') or {}).items()): O.append(str(q(missoes.confere, E, k, eu)))
    O.append(estado.valida(E)); O.append(hashlib.sha1(json.dumps(E, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest())
print(json.dumps(O, ensure_ascii=False, default=str))
'''
    git = lambda *a: subprocess.run(['git', '-C', RAIZ, *a], capture_output=True, text=True).stdout.strip()
    nasc = git('log', '--diff-filter=A', '--format=%H', '--', 'terras_passado.py').split(); base = nasc[-1] + '^' if nasc else 'HEAD'; velho = os.path.join(_TMP.name, 'velho'); os.makedirs(velho)
    subprocess.run(f"git -C '{RAIZ}' archive {base} -- . ':!mundo' ':!projeto' | tar -x -C '{velho}'", shell=True, check=True)
    velho = velho if os.path.exists(os.path.join(velho, 'masmorra.py')) else os.path.join(velho, 'motor10'); mundo(False); arq = os.path.join(_TMP.name, 'cru.pkl'); open(arq, 'wb').write(_B['cru']); R = []
    for i, d in enumerate((velho, RAIZ)):
        amb = dict(os.environ, MOTOR10_MUNDO=os.path.join(_TMP.name, f'm{i}')); os.makedirs(amb['MOTOR10_MUNDO'])
        r = subprocess.run([sys.executable, '-B', '-c', roda, d, arq], capture_output=True, text=True, env=amb); R.append(r.stdout.replace(amb['MOTOR10_MUNDO'], 'M')); r.returncode and print(r.stderr[-1500:])
    if R[0] != R[1]: [print('       ', str(a)[:300], '\n    !=  ', str(b)[:300]) for a, b in list(zip(json.loads(R[0] or '[]'), json.loads(R[1] or '[]'))) if a != b][:3]
    diz(f'P1 a descida, o rival e as missões, sem o marco: byte a byte o motor de {base[:9]}', R[0] and R[0] == R[1], f'{len(R[0])} letras, {len(json.loads(R[0] or "[]"))} saídas')
    E, eu = mundo(False); t = ' '.join(str(cmd(E, k, 'x')) for k in ()) ; diz('P1 sem o marco: nenhuma linha na mesa, no retomar, na ficha', not (G.junta('sala.entra', E, eu, 'toca_do_sal_2') or X.risco_mais(E, 'toca_do_sal') or X.menos(E, eu, 'toca_do_sal', 3)))


# ---------- P2 ----------
def P2():
    import contrato; contrato.confere = lambda *a, **k: None      # quem vai junto, vai: a paga não é desta prova
    import leitura; leitura.LIGADA = False      # as contas que a tela ensaia antes da luta: caras, e não mudam nada
    ruim = []; gem = []; v = 0
    def certo(E, onde, cond, t=''):
        nonlocal v
        v += 1; P = estado.valida(E)
        if not cond or P: ruim.append((onde, P[:2], str(t)[:160]))
    with parado():
        W = {}
        for mid, k in BOCAS:
            b = None if k == 'a' else k
            def abre(com=0):
                if mid not in W: W.clear(); W[mid] = mundo(); vazia(W[mid][0], mid)
                E, eu = W[mid]; p = E['gente'][eu]
                if p['estado'] != 'vivo' or MS.descida(p): W.clear(); return abre(com)
                p.update(pv=p.get('pv_max') or estado.pv_max(p), feridas=[], corpo=dict(fome=0, sono=0, cansaco=0)); [E['lugares'][x].update(bichos={}) for x in (X.boca(E, mid, k), X.boca(E, mid))]; E['lugares'][mid].update(alarme=0); C = poe(E, mid, k, com); return E, eu, C, E['gente'][eu]['lugar'], X.boca(E, mid, k)
            E, eu, C, casa, s = abre()                       # descer e sair logo
            t = q(MS.descer, E, eu, mid, boca=b, luz='tocha'); d = MS.descida(E['gente'][eu]); certo(E, (mid, k, 'descer'), d and d['sala'] == s and d.get('boca') == b, t)
            if not d: continue
            viz = MS._viz(E, s); t = q(MS.sair, E, eu); certo(E, (mid, k, 'sair'), not MS.descida(E['gente'][eu]) and E['gente'][eu]['lugar'] == casa, t)
            E, eu, C, casa, s = abre(2)                      # com gente: ir à sala vizinha, sair de lá (o voltar), todos em casa
            t = q(MS.descer, E, eu, mid, boca=b, com=C, luz='tocha'); viz = MS._viz(E, s)
            if not MS.descida(E['gente'][eu]): certo(E, (mid, k, 'descer com gente'), False, t); continue
            if not viz: certo(E, (mid, k, 'a sala sem passagem'), False)
            t = q(MS.ir, E, eu, viz[0]); certo(E, (mid, k, 'ir'), MS.descida(E['gente'][eu])['sala'] == viz[0], t)
            t = q(MS.voltar, E, eu); certo(E, (mid, k, 'voltar'), MS.descida(E['gente'][eu])['sala'] == s and 'sair' in t, t)
            q(MS.ir, E, eu, viz[0]); outra = X.boca_da_sala(E, viz[0]); t = q(MS.sair, E, eu); certo(E, (mid, k, 'sair de dentro'), not MS.descida(E['gente'][eu]) and all(E['gente'][x]['lugar'] == E['gente'][eu]['lugar'] and not E['gente'][x]['marca'].get('masmorra') for x in C) and (E['gente'][eu]['lugar'] == casa or outra), t)
            E, eu, C, casa, s = abre(); q(MS.descer, E, eu, mid, boca=b, luz='tocha'); E['lugares'][s]['bichos'] = {'esqueleto': 2}      # gente na boca: recuar é sair
            q(MS._encontro, E, eu, dict(sala=s, onde=s, n={'esqueleto': 2}, chefe=None, dragao=None, viu='eles', surpresa=None, inicio='perto', ouviu=False, vem=True, chegou={'esqueleto': 2}), [])
            t = q(MS.recuar, E, eu); certo(E, (mid, k, 'recuar'), not MS.descida(E['gente'][eu]) and E['gente'][eu]['lugar'] == casa, t)
            E, eu, C, casa, s = abre(); q(MS.descer, E, eu, mid, boca=b, luz='tocha'); E['lugares'][s]['bichos'] = {'esqueleto': 2}      # a luta largada na boca: a acerta leva para fora
            q(MS._encontro, E, eu, dict(sala=s, onde=s, n={'esqueleto': 2}, chefe=None, dragao=None, viu='eles', surpresa=None, inicio='perto', ouviu=False, vem=True, chegou={'esqueleto': 2}), []); q(MS.atacar, E, eu); t = ''
            for _ in range(40):
                if (MS.descida(E['gente'][eu]) or {}).get('fase') != 'luta' or E['gente'][eu]['estado'] != 'vivo': break
                t = q(MS.luta_roda, E, eu, [f"{E['gente'][eu]['nome']}: recuar"])
            certo(E, (mid, k, 'acerta'), E['gente'][eu]['estado'] != 'vivo' or not MS.descida(E['gente'][eu]) and 'sai da masmorra' in t or not E['lugares'][s]['bichos'].get('esqueleto'), t); gem.append(E['gente'][eu]['estado'])
            if k != 'a':                                     # entra pela entrada, sai por ela
                E, eu, C, casa, s = abre(); C = poe(E, mid, 'a', 2); casa = E['gente'][eu]['lugar']; q(MS.descer, E, eu, mid, com=C, luz='tocha')
                E['gente'][eu]['marca']['masmorra'].update(sala=s, caminho=[E['lugares'][mid]['entrada'], s]); t = q(MS.sair, E, eu); b_ = E['lugares'][mid]['bocas'][k]
                certo(E, (mid, k, 'entra por a, sai por ' + k), not MS.descida(E['gente'][eu]) and E['gente'][eu]['lugar'] == X._anda(E, mid, k, casa)[1] and all(E['gente'][x]['lugar'] == E['gente'][eu]['lugar'] for x in C) and b_['nome'] in t, t)
    diz(f'P2 descer, ir, voltar, recuar, acerta e sair pelas {len(BOCAS)} bocas, com valida vazio', len(BOCAS) == 19 and not ruim, f'{v} passos; quem largou a luta na boca: {gem.count("vivo")} vivos de {len(gem)}'); [print('      ', x) for x in ruim[:8]]
    E, eu = mundo(); R = []
    for mid in OITO:
        for k in S['BOCAS'][mid]:
            ap(E, ['pessoa', eu, 'lugar', 'poe', de_onde(E, mid, k)]); a = q(MS.descer, E, eu, mid, boca=k).replace(f'"{k}"', '?'); c = q(MS.descer, E, eu, mid, boca='w').replace('"w"', '?'); R.append(a == c and a.startswith('SAIU'))
    diz('P2 a boca que ele não conhece recusa como a que não existe', all(R), len(R))
    E, eu = mundo(); mid = 'cripta_dos_miraves'; vazia(E, mid); ap(E, ['pessoa', eu, 'lugar', 'poe', de_onde(E, mid, 'a')]); q(MS.descer, E, eu, mid, luz='tocha'); s = X.boca(E, mid, 'c'); E['gente'][eu]['marca']['masmorra'].update(sala=s); achou = 0
    for _ in range(12):
        t = q(MS.procurar, E, eu); achou += 'ACHA' in t
        if achou: break
    diz('P2 a outra boca se acha procurando, na sala dela', achou == 1 and X.sabe_boca(E, eu, mid, 'c'), 'em 12 procuras')
    E, eu = mundo(); mid = 'toca_do_sal'; vazia(E, mid); poe(E, mid, 'b'); ap(E, ['pessoa', eu, 'carga.madeira:1', 'soma', 1]); t = cmd(E, 'tapa', mid, 'b'); t2 = q(MS.descer, E, eu, mid, boca='b'); t3 = cmd(E, 'tapa', mid, 'b', tira='1'); t4 = q(MS.descer, E, eu, mid, boca='b', luz='tocha')
    diz('P2 tapar fecha, e desfazer abre', 'tapada' in t and 'tapada' in t2 and 'aberta' in t3 and MS.descida(E['gente'][eu]), (t[:60], t2[:60], t3[:60]) if not MS.descida(E['gente'][eu]) else '')


# ---------- P3 ----------
def tudo_sabe(E, eu, mid, ns=None):
    for n in ns or range(1, len(S['MARCAS'][mid]) + 1): ap(E, *caderno.aprende(E, eu, f'lugar/{mid}@{n}', S['MARCAS'][mid][n - 1][2]))
def na_sala(E, mid, s, com=(), luz='tocha'):
    """ele de pé na sala s, com a descida aberta"""
    eu = estado.eu(E); poe(E, mid, 'a'); [ap(E, ['pessoa', c, 'lugar', 'poe', E['gente'][eu]['lugar']]) for c in com]; q(MS.descer, E, eu, mid, com=list(com), luz=luz); d = E['gente'][eu]['marca']['masmorra']; s = f'{mid}_{s}'; d.update(sala=s, caminho=[E['lugares'][mid]['entrada'], s], anterior=E['lugares'][mid]['entrada'], fase='anda', encontro=None, armadilha=None); return eu
def P3():
    import contrato; contrato.confere = lambda *a, **k: None
    E, eu = mundo(); L = E['lugares']; M_ = S['MARCAS']; T_ = [(m, i, x) for m in OITO for i, x in enumerate(M_[m], 1)]
    diz('P3 as 35 marcas: sala que há, um dos sete olhos, a linha inteira e a meia', len(T_) == 35 and all(f'{m}_{x[0]}' in L and L[f'{m}_{x[0]}']['masmorra'] == m and x[1] in T.OLHO and x[2] and x[3] and x[2] != x[3] for m, _, x in T_) and all(len(M_[m]) == T.PUBLICO[m]['marcas'] and len(S['BOCAS'][m]) + 1 == T.PUBLICO[m]['bocas'] and len(S['FINS'].get(m) or {}) == T.PUBLICO[m]['fins'] for m in OITO))
    def alcanca(m):
        """as salas a que se chega da entrada, com as passagens escondidas, sem passar pela do chefe do último nível"""
        fundo = {s for s in L[m]['niveis'][-1]['salas'] if L[s].get('chefe') or L[s].get('dragao')}; V = {L[m]['entrada']}; F = list(V)
        while F:
            s = F.pop()
            for v in list(L[s].get('vizinhos') or []) + [y['para'] for y in L[s].get('segredos') or []]:
                if v in L and v not in V | fundo: V.add(v); F.append(v)
        return V
    n = {m: sum(f'{m}_{x[0]}' in alcanca(m) for x in M_[m]) for m in OITO}; diz('P3 sem o chefe do fundo, 3 ou mais (no Covil, 2)', all(n[m] >= X._abre_com(m) for m in OITO), n)
    E['gente'][eu].update(povo='anão'); E['gente'][eu]['maestria']['forja'] = 4; n = {m: sum(X.tem_olho(E, eu, x[1]) for x in M_[m]) for m in OITO}; diz('P3 um anão de forja 4, sozinho, lê inteiras de 1 a 3 por masmorra', all(1 <= x <= 3 for x in n.values()), n)
    mid = 'toca_do_sal'; E, eu = mundo(); vazia(E, mid); na_sala(E, mid, 5); s = f'{mid}_5'; a = G.junta('sala.entra', E, eu, s); b = G.junta('sala.entra', E, eu, s); p0 = prata(E); t = cmd(E, 'le'); t2 = cmd(E, 'le'); ap(E, ['pessoa', eu, 'marca.terras', 'poe', dict(X._t(E, eu), papel=2)]); t3 = cmd(E, 'le', copia='1')
    diz('P3 a linha de graça sai uma vez por sala; quem não entende leva a meia, e não duas vezes', len(a) == 1 and b == [] and X.lidas(E, eu, mid) == .5 and t2.startswith('SAIU') and 'Copiada' in t3, t2[:70])
    ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', None]); eq = next(k for k, y in E['gente'].items() if y['estado'] == 'vivo' and y.get('papel') in ('escriba', 'ancião', 'sacerdote')); ap(E, ['pessoa', eq, 'lugar', 'poe', E['gente'][eu]['lugar']]); burro = next((k for k, y in E['gente'].items() if y['estado'] == 'vivo' and y['lugar'] == E['gente'][eu]['lugar'] and k != eu and not X.tem_olho(E, k, 'letra') and not estado.fora(E, k)), None)
    tb = cmd(E, 'mostra', burro, f'{mid}@3') if burro else 'SAIU'; t = cmd(E, 'mostra', eq, f'{mid}@3'); diz('P3 a cópia mostrada a quem lê completa a marca, e essa pessoa passa a saber', tb.startswith('SAIU') and X.lidas(E, eu, mid) == 1 and caderno.sabe(E['gente'][eq], f'lugar/{mid}@3') and prata(E) == p0 and not estado.valida(E), t[:28])
    E, eu = mundo(); vazia(E, mid); na_sala(E, mid, 5, luz='nada'); a = G.junta('sala.entra', E, eu, f'{mid}_5'); t = cmd(E, 'le'); diz('P3 no escuro não se lê', a == [T.ESCURO] and t.startswith('SAIU'), t[:90])
    E, eu = mundo(); R = 0
    for m in OITO:
        for i, x in enumerate(M_[m], 1):
            E, eu = (E, eu) if i > 1 else mundo(); i == 1 and vazia(E, m); MS.descida(E['gente'][eu]) and ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', None]); na_sala(E, m, x[0]); E['gente'][eu]['maestria'].update({o['maestria'][0]: 4 for o in T.OLHO.values()}); t = cmd(E, 'le'); R += caderno.sabe(E['gente'][eu], f'lugar/{m}@{i}') and x[2] in t
        P = estado.valida(E); P and print('      ', m, P[:2])
    diz('P3 cada marca, lida com o olho dela, dá a página inteira', R == 35, R)


# ---------- P4 ----------
def P4():
    E, eu = mundo(); mid = 'toca_do_touro'; tudo_sabe(E, eu, mid); l = X._vilas(E, mid)[0]; ap(E, ['pessoa', eu, 'lugar', 'poe', l]); C = S['CERTA'][mid]; R = S['RESPOSTAS'][mid]; E0 = clona(E); V_ = {}
    for k in 'abc': E = clona(E0); V_[k] = [re.sub(re.escape(R[k]), 'X', str(t)) for t in (cmd(E, 'conclui', mid, k), cmd(E, 'conta', mid))]
    diz('P4 as três conclusões têm a mesma tela: ninguém diz se acertou', V_['a'] == V_['b'] == V_['c'] and not V_['a'][0].startswith('SAIU'), V_['a'][0][:120])
    er = next(k for k in 'abc' if k != C); fa = lambda E: E['gente'][eu].get('fama') or 0
    E = clona(E0); f0 = fa(E); cmd(E, 'conclui', mid, C); cmd(E, 'conta', mid); g = fa(E) - f0; n = len(X._voltas(E)); dia(E, 16); diz('P4 a certa: +3, e alguém vem ouvir', g == 3 and n == 1 and any('ouvir da sua boca' in str(c) for c in caixa.abertos(E).values() if 1) if isinstance(caixa.abertos(E), dict) else g == 3 and n == 1 and 'ouvir da sua boca' in json.dumps(caixa.abertos(E), ensure_ascii=False), (g, n))
    cai = sem = 0; far = []
    import lacos_var; ve = X._farpa; X._farpa = lambda E, q_, ja=(): far.append(q_) or ve(E, q_, ja)
    E = clona(E0); ap(E, ['pessoa', eu, 'fama', 'soma', 40]); viz = [k for k, y in E['gente'].items() if y['estado'] == 'vivo' and y['lugar'] == l and k != eu and not y.get('rival')][:2]; ap(E, *[['pessoa', k, f'afeto.{eu}', 'soma', dict(a=50, r=20)] for k in viz])
    cmd(E, 'conclui', mid, er); cmd(E, 'conta', mid); E1 = clona(E); quedas = []
    for i in range(1200):
        E1['relogio']['dia'] = Z.oc(E1, f'conta/{mid}')['dia'] + 7 * (i + 1); x = estado.sorte(E1, f'terras|desmente|{mid}').random() < T.CONTA['semana']; cai += x
    f1 = fa(E); X._desmente(E, mid, Z.oc(E, f'conta/{mid}')); X._farpa = ve
    diz('P4 a errada: 1 em 8 por semana (±20%), −6 de fama, a farpa em quem repetiu, e a certa na página', .8 / 8 <= cai / 1200 <= 1.2 / 8 and fa(E) - f1 == T.CONTA['cai'] and len(far) == 2 and caderno.sabe(E['gente'][eu], f'lugar/{mid}@certa') and not estado.valida(E), (round(cai / 1200, 3), fa(E) - f1, far))
    R_ = []
    for k in (C, er):
        E = clona(E0); de = viz[0]; m = dict(tipo='investigar', alvo=mid, de=de, paga=5, onde=l, estado='aberta', dia=E['relogio']['dia'], cat=1, n=1, prazo=E['relogio']['dia'] + 30, fama=1); E['mundo'].setdefault('missoes', {})['mprova'] = m; antes = missoes.confere(E, 'mprova', eu)[0]
        cmd(E, 'conclui', mid, k); depois = missoes.confere(E, 'mprova', eu)[0]; ef = G.junta('missao.fim', E, 'mprova', eu, []); R_.append((antes, depois, any('terras/conta/' in str(e) for e in ef)))
    diz('P4 investigar aceita a conclusão dada, a certa e a errada, e a história passa a correr', R_ == [(False, True, True)] * 2, R_)


# ---------- P5 ----------
class Chefes:
    """a área 3 de mentira: só o registro (vivo, curado) dos chefes com nome"""
    def __init__(s, est): s.est = est; s.onde = {}
    def reg(s, E, k): return dict(estado=s.est, lugar=s.onde.get(k)) if k in ('segura-teto', 'mestre-ontem', 'fiel') else None
def prepara(E, mid, K):
    """tudo o que o fim K pede, na mão; ele no lugar certo"""
    eu = estado.eu(E); f = X._fins(mid)[K]; P = f['pede']; vazia(E, mid); tudo_sabe(E, eu, mid); com = []
    oc(E, f'conclui/{mid}', dict(k=S['CERTA'][mid], pid=eu, dia=1)); ap(E, ['pessoa', eu, 'fama', 'soma', 60], ['pessoa', eu, 'moedas', 'soma', 300], ['pessoa', eu, 'carga.sal', 'soma', 10], ['pessoa', eu, 'carga.madeira:0', 'soma', 60]); t = X._t(E, eu); t['coisas'] = list(S['COISAS']); ap(E, *X._t_ef(eu, t))
    if P.get('pagina'): ap(E, *caderno.aprende(E, eu, P['pagina'], 'x'))
    if P.get('fim') == 'limpa': ap(E, ['lugar', mid, 'limpa', 'poe', dict(dia=1, quem=[eu], chefe='')])
    a = P.get('gente'); E['gente'][eu]['maestria'].update({o['maestria'][0]: 4 for o in T.OLHO.values()})
    fic = next(k for k, y in sorted(E['gente'].items()) if y['estado'] == 'vivo' and k != eu and not estado.fora(E, k) and not y.get('rival') and y.get('papel') == 'lavrador')
    if a == 'quem aceite ficar': com = [fic]; ap(E, ['pessoa', fic, f'afeto.{eu}', 'soma', dict(a=60, r=40)])
    elif a and a not in T.OLHO:
        x = next((z for z in a.split('|') if z in E['gente']), None) or next((k for z in a.split('|') if z.startswith('casa ') for k in X._seletor(E, z)), None)
        if not x: E['gente'][fic]['casa'] = 'c_' + next(z for z in a.split('|') if z.startswith('casa '))[5:]; x = fic
        com = [x]
    if P.get('nome'): mo = next(k for k, y in sorted(E['gente'].items()) if y['estado'] == 'vivo' and k != eu and k not in com and y.get('papel') == 'lavrador'); E['gente'][mo]['nome'] = 'Ferord'; ap(E, ['pessoa', mo, 'estado', 'poe', 'morto'])
    if f['onde']: ap(E, ['pessoa', eu, 'lugar', 'poe', f['onde'].split('|')[0]])
    else: na_sala(E, mid, X._sala_do_fim(E, mid, f).rsplit('_', 1)[1], com)
    if P.get('hora'): ate(E, max(M.ESCUROS) if P['hora'] == 'noite' else 1)
    return eu, com
def P5():
    import contrato; contrato.confere = lambda *a, **k: None; usados = set(); ruim = []; feitos = 0; fecha = []
    v0 = X.verbos
    def ve(E, pid, VS, *a, **k): usados.update(v[0] for v in VS); return v0(E, pid, VS, *a, **k)
    X.verbos = ve
    for mid in OITO:
        for K, f in X._fins(mid).items():
            ch = Chefes('curado' if f['chefe'] else 'vivo'); ch.onde = {k: f'{mid}_{E_s}' for k, E_s in (('segura-teto', 11), ('mestre-ontem', 35), ('fiel', 24))}; sys.modules['chefes'] = ch
            E, eu = mundo(); eu, com = prepara(E, mid, K); p0 = prata(E); falta = X._falta(E, eu, mid, K, {}, True); s0 = f"{mid}_{f['sala']}" if f['sala'] else None
            if s0 and any(v[0] == 'limpa' for v in f['faz']): E['lugares'][s0]['bichos'] = {'esqueleto': 1}; E['gente'][eu]['marca']['masmorra'].update(fase='encontro', encontro=dict(sala=s0, onde=s0, n={'esqueleto': 1}, chefe=None, dragao=None, viu='eles', surpresa=None, inicio='perto', ouviu=False))
            op = dict(sim='1', nome='Ferord', **({'com': com[0]} if com else {})); t = cmd(E, 'fim', mid, K, **op); l = E['lugares'][mid]; ok = not falta and not t.startswith('SAIU') and (bool(X.fim_de(E, mid)) if f['acaba'] else K in (l.get('feitos') or [])) and not estado.valida(E) and prata(E) == p0
            if f['acaba']: ok = ok and bool(l.get('limpa')) and not any((E['lugares'][s].get('bichos') or {}) and any(E['lugares'][s]['bichos'].values()) for n in l['niveis'] for s in n['salas']); fecha.append((mid, K))
            for d in sorted({r['d'] for _, _, r in X._voltas(E)}):
                if d > E['relogio']['dia']: E['relogio']['dia'] = d
                q(X.vence, E); x = estado.valida(E); ok = ok and not x and prata(E) == p0; x and print('      ', mid, K, d, x[:2])
            ok = ok and not [r for _, _, r in X._voltas(E)]; feitos += ok; ok or ruim.append((mid, K, falta, t[:200], estado.valida(E)[:2], prata(E) - p0))
    X.verbos = v0; n = sum(len(X._fins(m)) for m in OITO); diz(f'P5 os {n} fins disparam, e o que volta volta; valida vazio, a prata igual', feitos == n == 24, feitos); [print('      ', x) for x in ruim[:8]]
    diz('P5 só com os verbos da tabela', usados <= set(T.VERBO) | {'paga', 'papel'}, sorted(usados))
    sys.modules.pop('chefes', None); E, eu = mundo(); q(prepara, E, 'cripta_dos_miraves', 'contar'); f = next(k for k, x in frentes.ativas(E).items() if x.get('molde') == 'mortos'); E['mundo']['frentes'][f].update(dono='chefe:cripta_dos_miraves_3', alvo='cripta_dos_miraves', onde='varzea_da_nevoa'); m = dict(tipo='limpar', alvo='cripta_dos_miraves', de='x', paga=1, onde='varzea_da_nevoa', estado='aberta', dia=1); E['mundo'].setdefault('missoes', {})['mprova'] = m; t = cmd(E, 'fim', 'cripta_dos_miraves', 'contar')
    diz('P5 a frente, a missão de limpar e o rival leem o fim', bool(f) and f not in frentes.ativas(E) and missoes.confere(E, 'mprova', eu)[0], missoes.confere(E, 'mprova', eu))
    R = {}
    for mid in OITO:
        if not X._fins(mid): continue
        E, eu = mundo(); rv = rivais.rivais(E)[0]
        for i in range(400): E['relogio']['dia'] += 7; G.soma('rival.desce', E, rv, [rv], mid, 1)
        ap(E, ['lugar', mid, 'limpa', 'poe', dict(dia=E['relogio']['dia'], quem=[rv], chefe='')]); pis = X._pisada(E, mid); mais = sum(T.MEIA if i in pis else 1 for i in range(1, len(S['MARCAS'][mid]) + 1)); R[mid] = ([K for K, f in X._fins(mid).items() if not X._morto(E, mid, K) and mais >= max(f['pede'].get('marcas', 0), X._abre_com(mid) if f['pede'].get('certo') else 0)], len(pis))
    diz('P5 em 400 semanas de rival, sobra ao menos um fim por masmorra (sem os chefes da área 3)', all(v[0] and v[1] <= T.PISA for v in R.values()), {k: len(v[0]) for k, v in R.items()})
    E, eu = mundo(); R = []
    for m in OITO:
        E, eu = mundo(); F_ = X._fins(m); t0 = cmd(E, 'fins', m); tudo_sabe(E, eu, m, [1]); t1 = cmd(E, 'fins', m); esc = [f['nome'] for K, f in F_.items() if X._morto(E, m, K) or len(X._falta(E, eu, m, K, {})) > 1 or f['chefe']]; vela = any(not X._morto(E, m, K) and (len(X._falta(E, eu, m, K, {})) > 1 or bool(F_[K]['chefe'])) for K in F_)
        R.append(not any(f['nome'].lower() in t0.lower() for f in F_.values()) and '?' not in t0 and t1.count('? Um outro jeito') == vela and not any(x.lower() in t1.lower() for x in esc))
    diz('P5 a tela dos fins não conta os que ele não sabe', all(R), len(R))
    E, eu = mundo(); prepara(E, 'toca_do_touro', 'soldo'); oc(E, 'conclui/toca_do_touro', dict(k=next(k for k in 'abc' if k != S['CERTA']['toca_do_touro']), pid=eu, dia=1)); g0 = E['gente'][eu]['moedas']; t = cmd(E, 'fim', 'toca_do_touro', 'soldo'); diz('P5 com a conclusão errada, gasta e não acontece nada', 'Nada acontece' in t and E['gente'][eu]['moedas'] < g0 and not X.fim_de(E, 'toca_do_touro') and not estado.valida(E))


# ---------- P6 ----------
def P6():
    E, eu = mundo(); l = E['gente'][eu]['lugar']; mid = 'toca_do_sal'; d0 = E['relogio']['dia']; cont = [0]; v_ = X._ap; X._ap = lambda *a, **k: cont.__setitem__(0, cont[0] + 1); R = {}; am = next(k for k, y in E['gente'].items() if y['estado'] == 'vivo' and k != eu)
    for nome, onde, com, p in (('casa', 'casa', None, T.VAZA['casa']), ('pessoa', am, None, T.VAZA['pessoa']), ('carga', 'carga', None, 0)):
        E['gente'][eu]['marca']['terras'] = dict(folhas={mid: dict(tr={'perigo': dict(t='x', dia=1)}, d=1, onde=onde)}); cont[0] = 0; N = 16000 if nome == 'casa' else 5000
        for i in range(N): E['relogio']['dia'] = d0 + 7 * i; X._semana_folha(E, eu)
        R[nome] = (cont[0] / N, p)
    X._ap = v_; diz('P6 a folha vaza nas taxas da tabela (±20%)', all(abs(a - p) <= .2 * p for a, p in R.values()), {k: round(a, 4) for k, (a, _) in R.items()})
    E, eu = mundo(); er = next(k for k, x in sorted(E['lugares'].items()) if x.get('tipo') == 'ermo' and (x.get('longe') or 1) >= 2); lg = E['lugares'][er]['longe']; viz = next(v for v in E['lugares'][er]['vizinhos'] if X._povoado(E, v)); ap(E, ['pessoa', eu, 'lugar', 'poe', viz]); G.junta('ermo.entra', E, eu, er); t0 = cmd(E, 'desenha', er); t1 = cmd(E, 'papel', '9'); ate(E, 2)
    if t1.startswith('SAIU'): ap(E, *X._t_ef(eu, dict(X._t(E, eu), papel=9)))
    t2 = cmd(E, 'desenha', er, sim='1'); import caca, catalogo; L_ = []; n = catalogo.abre_picada(E, eu, er, lg, [], {}, [], L_); f = X._folhas(E, eu).get(er)
    diz('P6 desenhar pede papel e luz; o caminho tira 1 bloco da ida', t0.startswith('SAIU') and f and 'caminho' in f['tr'] and n == lg - 1 and 'Pela folha' in L_[0] and not estado.valida(E), (t2[:120], n, lg))
    g = next(k for k, y in E['gente'].items() if y['estado'] == 'vivo' and y['lugar'] == viz and k != eu and not estado.fora(E, k)); cmd(E, 'copia', er); t = cmd(E, 'da', er, g); diz('P6 quem recebe a cópia usa o traço; quem não tem, não', X.leva(E, g, er, 'caminho') and X.menos(E, g, er, 3) == 1 and not X.leva(E, next(k for k in E['gente'] if k not in (g, eu)), er, 'caminho'), t[:90])
    t = cmd(E, 'mapa'); diz('P6 o mapa dele: um SVG só com as folhas dele', 'MAPA_MEU.svg' in t and open(t.rsplit(': ', 1)[1]).read().count('<circle') == 1, '')
    E, eu = mundo(); est = next(k for k, x in E['lugares'].items() if x.get('tipo') == 'estrada'); N = 3000; tira = 0; ap(E, *X._t_ef(eu, dict(folhas={est: dict(tr={'abrigo': dict(t='x', dia=1), 'caminho': dict(t='y', dia=1)}, d=1, onde='carga')})))
    for i in range(N): E['relogio']['dia'] += 1; tira += G.passa('viagem.encontro', dict(tipo='bando', n=2, nivel=1), E, eu, dict(estrada=est, acampa=True, feitos=100 + i, com=[])) in (None, False)
    diz('P6 o abrigo tira metade dos encontros da noite', .45 <= tira / N <= .55, round(tira / N, 3))
    f = X._folhas(E, eu)[est]; ap(E, *X.vaza_ef(E, eu, est, f)); b0 = E['lugares'][est].get('bando', 0); E['relogio']['dia'] += 21; X.vence(E); diz('P6 a folha que correu: em 20 dias um bando passa a usar o trecho', E['lugares'][est].get('bando', 0) == b0 + 1 and not estado.valida(E), (b0, E['lugares'][est].get('bando', 0)))
    E, eu = mundo(); her = next(k for k, y in E['gente'].items() if y['estado'] == 'vivo' and k != eu); fo = lambda o, **k: dict(tr={'perigo': dict(t='x', dia=1)}, d=1, onde=o, **k); ap(E, *X._t_ef(eu, dict(folhas={'toca_do_sal': fo('casa', lid=l), 'toca_do_touro': fo('carga')})), *caderno.aprende(E, eu, 'lugar/toca_do_sal@1', 'x')); ef = X._herda(E, eu, her); ap(E, *ef)
    diz('P6 o herdeiro recebe a folha da casa; a do corpo fica no corpo; as páginas, não', list(X._folhas(E, her)) == ['toca_do_sal'] and list(X._folhas(E, eu)) == ['toca_do_touro'] and not caderno.sabe(E['gente'][her], 'lugar/toca_do_sal@1'))
    E, eu = mundo(); ap(E, *X._t_ef(eu, dict(papel=9))); ap(E, *X._marca_ef(E, eu, 'toca_do_sal', 2)); E['gente'][eu]['marca']['desceu'] = ['toca_do_sal']; ate(E, 2); p0 = prata(E); t = cmd(E, 'desenha', 'toca_do_sal'); t2 = cmd(E, 'desenha', 'toca_do_sal', sem='boca'); l = E['gente'][eu]['lugar']; Q = [k for k, y in E['gente'].items() if y['estado'] == 'vivo' and y['lugar'] == l and k != eu and not estado.fora(E, k)]; t3 = cmd(E, 'da', 'toca_do_sal', Q[0]); a0 = gente.opiniao(E, Q[0], eu)[0]; t4 = cmd(E, 'da', 'toca_do_sal', Q[0], cala='1')
    diz('P6 a tela pergunta antes de pôr a boca; quem recebe pergunta pelo que ficou em branco, e calar custa', t.startswith('SAIU') and 'em branco: boca' in t2 and t3.startswith('SAIU') and gente.opiniao(E, Q[0], eu)[0] < a0 and not estado.valida(E), (t[:140], t4[:80]))
    E['gente'][Q[1]]['papel'] = 'mercador'; ap(E, *X._t_ef(eu, dict(papel=1, folhas={'toca_do_sal': fo('carga', copias=1) | dict(tr=dict(boca=dict(t='b', ks=['b'], dia=1), perigo=dict(t='x', dia=1)))}))); ap(E, ['pessoa', Q[1], 'moedas', 'soma', 50]); p0 = prata(E); t = cmd(E, 'vende', 'toca_do_sal', Q[1]); diz('P6 vendida, a boca corre; a prata muda só de mão', '16 de prata' in t and E['lugares']['toca_do_sal']['bocas']['b'].get('falada') and prata(E) == p0 and not estado.valida(E), t[:90])
    par, ch = next((tuple(c[0]), c[4]) for c in S['CRUZA'] if c[1] == 'duvida')
    E, eu = mundo(); ap(E, *X._t_ef(eu, dict(folhas={m: fo('carga') | dict(tr=dict(duvida=dict(t='x', dia=1), caminho=dict(t='y', dia=1))) for m in par + ('toca_do_sal',)}))); ate(E, 2); t = cmd(E, 'cruza', *par); t2 = cmd(E, 'cruza', 'toca_do_sal', par[1]); t3 = cmd(E, 'cruza', 'toca_do_sal', par[1])
    diz('P6 cruzar duas folhas ensina o que nenhuma diz; as que não se encontram, não', caderno.sabe(E['gente'][eu], ch) and 'não se encontram' in t2 and t3.startswith('SAIU') and not estado.valida(E))

    # o nome do traço na tela: com acento, em toda tela que o mostra, e aceito das duas maneiras
    a = next(k for k in S['DUVIDA'] if k in E['lugares']); ve = X.sabe_de; X.sabe_de = lambda E, pid, al: {'caminho': dict(t='por ali'), 'duvida': dict(t='o que não fechou')}
    try:
        E, eu = mundo(); ap(E, *X._t_ef(eu, dict(papel=5))); ap(E, *caderno.aprende(E, eu, f'lugar/{a}', 'x')); ate(E, 2); W = [cmd(E, 'desenha', a, sem='dúvida'), cmd(E, 'folhas'), cmd(E, 'desenha', a, sem='duvida'), cmd(E, 'desenha', a, falso='dúvida'), cmd(E, 'folhas'), cmd(E, 'desenha', a, sem='zz'), cmd(E, 'da', a, next(k for k, y in E['gente'].items() if y['estado'] == 'vivo' and y['lugar'] == E['gente'][eu]['lugar'] and k != eu and not estado.fora(E, k)))]
    finally: X.sabe_de = ve
    diz('P6 a dúvida leva acento em toda tela, e se escreve com ele ou sem', all('dúvida' in str(W[i]) for i in range(6)) and not any('duvida' in str(x) for x in W) and 'em branco: dúvida' in W[0] and 'em branco: dúvida' in W[2] and 'ERRADO' in W[3] and str(W[5]).startswith('SAIU') and set(X._folhas(E, eu)[a]['tr']) == {'caminho', 'duvida'}, W)
    mid = OITO[0]; E, eu = mundo(); li = X.lidas; X.lidas = lambda *a_: 9
    try: t = [cmd(E, 'conclui', mid, k) for k in 'abc']
    finally: X.lidas = li
    diz('P6 a conclusão sai entre aspas', all(x.startswith('Você fica com esta: "') and '". Ninguém' in x for x in t))


# ---------- P7 ----------
def P7():
    E, eu = mundo(); mid = 'toca_do_sal'; vazia(E, mid); na_sala(E, mid, 3); s = f'{mid}_3'; t = [cmd(E, 'risca', f'linha {i}') for i in range(4)]; lg = cmd(E, 'risca', 'x' * 61); R = E['lugares'][s]['riscos']
    diz('P7 três riscos por sala (o mais velho cai), 60 letras', [r['t'] for r in R] == ['linha 1', 'linha 2', 'linha 3'] and lg.startswith('SAIU') and not estado.valida(E))
    rv = rivais.rivais(E)[0]; a = G.soma('rival.desce', E, rv, [rv], mid, E['lugares'][s]['nivel']); E['lugares'][s]['riscos'] = [dict(de=eu, dia=1, t='x', f=1)]; vol = 0
    for i in range(600): E['relogio']['dia'] += 1; vol += G.soma('rival.desce', E, rv, [rv], mid, E['lugares'][s]['nivel']) < -1
    diz('P7 o rival lê: +0,05 no verdadeiro; no falso, volta 1 vez em 2', abs(a - .05) < 1e-9 and .43 <= vol / 600 <= .57, (a, round(vol / 600, 2)))
    R = []
    for mid, s in (('ruinas_da_garca', 26), ('ruinas_do_urso', 12)):
        E, eu = mundo(); vazia(E, mid); na_sala(E, mid, s); sid = f'{mid}_{s}'
        def barro(): E['lugares'][sid]['bichos'] = {'golem-de-barro': 1}; ap(E, ['pessoa', eu, 'marca.masmorra', 'poe', None]); na_sala(E, mid, s); E['gente'][eu]['marca']['masmorra'].update(fase='encontro', encontro=dict(sala=sid, onde=sid, n={'golem-de-barro': 1}, chefe=None, dragao=None, viu='eles', surpresa=None, inicio='perto', ouviu=False))
        barro(); t = cmd(E, 'ordena', 'passa'); ap(E, *caderno.aprende(E, eu, f'lugar/{mid}@letra', 'x')); t2 = cmd(E, 'ordena', 'passa'); d = MS.descida(E['gente'][eu]); a = t.startswith('SAIU') and d['fase'] == 'anda' and sid in d['largo']; barro(); t3 = cmd(E, 'ordena', 'segura'); b = 'acorda' in t3; E['gente'][eu]['maestria']['forja'] = 4; ap(E, ['pessoa', eu, 'carga.metal:0', 'soma', 2]); barro(); t4 = cmd(E, 'ordena', 'segura'); c = not E['lugares'][sid]['bichos'].get('golem-de-barro') and MS.descida(E['gente'][eu])['fase'] == 'anda'; R.append((a, b, c, not estado.valida(E)))
    diz('P7 a ordem do barro: sem a letra, recusa; dita, passa; escrita sem saber, acorda; escrita por quem forja, segura', R == [(True,) * 4] * 2, (R, t4[:100]))


# ---------- P8 ----------
def P8():
    E, eu = mundo(); mid = 'cripta_dos_miraves'; vis = []; ap_ = estado.aplica
    def ouve(E, tipo, ef, **k): vis.append(k.get('texto') or ''); return ap_(E, tipo, ef, **k)
    estado.aplica = ouve; telas = []
    try:
        for m in OITO: telas += [cmd(E, 'fins', m), cmd(E, 'conta', m), cmd(E, 'conclui', m, 'a'), cmd(E, 'fim', m, 'contar'), cmd(E, 'fim', m, 'selar'), cmd(E, 'tapa', m, 'b'), cmd(E, 'mostra', eu, f'{m}@1')]
        telas += [cmd(E, 'folhas')] + X.voce(E) + X.retomar(E) + X.mesa_pedacos(E, eu); dia(E, 40); telas += [str(x) for x in E['turno'].get('notas') or []]
    finally: estado.aplica = ap_
    seg = [r for m in OITO for r in S['RESPOSTAS'][m].values()] + [f['nome'] for m in OITO for f in X._fins(m).values()] + [b['nome'] for m in OITO for b in S['BOCAS'][m].values()] + [x[i] for m in OITO for x in S['MARCAS'][m] for i in (2, 3)]
    T_ = '\n'.join(telas + [t for t in vis if '(segredo do Mestre)' not in t]); ach = [x for x in seg if x in T_]; diz('P8 nenhuma tela nem evento à vista traz resposta, fim, boca ou marca antes da hora', not ach, ach[:3])
    E, eu = mundo(); tudo_sabe(E, eu, 'toca_do_touro'); oc(E, 'conclui/toca_do_touro', dict(k='b', pid=eu, dia=1)); oc(E, 'conta/toca_do_touro', dict(k='b', pid=eu, dia=E['relogio']['dia'], onde=E['gente'][eu]['lugar'])); [ap(E, ['lugar', m, f'bocas.{k}', 'poe', dict(b, aberta=1, falada=1)]) for m in OITO for k, b in list(E['lugares'][m]['bocas'].items())]
    am = next(k for k, y in E['gente'].items() if y['estado'] == 'vivo' and k != eu); ap(E, *X._t_ef(eu, dict(papel=3, folhas={m: dict(tr=dict(perigo=dict(t='x', dia=1), caminho=dict(t='y', dia=1)), d=1, onde=am) for m in OITO}))); t0 = tam(E); p0 = prata(E); ts = []; ruim = []
    for i in range(84):
        bloco(E, M.BLOCOS_DIA); a = time.process_time(); q(X.virada, E); ts.append(time.process_time() - a); prata(E) == p0 or ruim.append(i)
    ts.sort(); cresce = (tam(E) - t0) / 12; diz('P8 a virada em até 2 ms na mediana (e a média com as semanas em até 8), a prata igual, valida vazio', ts[42] <= .002 and sum(ts) / 84 <= .008 and not ruim and not estado.valida(E), f'mediana {1000 * ts[42]:.2f} ms, média {1000 * sum(ts) / 84:.2f} ms'); print(f'       o save, com 8 folhas em mãos de outros, 11 bocas abertas e uma história errada (o pior caso): {cresce:.0f} bytes por semana')
    E, eu = mundo(); t0 = tam(E); dia(E, 84); diz('P8 parado, o save cresce menos de 1 KB por semana', (tam(E) - t0) / 12 < 1024, f'{(tam(E) - t0) / 12:.0f} bytes')
    E, eu = mundo(); tudo_sabe(E, eu, 'toca_do_touro', [1, 2]); L = X.mesa_pedacos(E, eu); diz('P8 a mesa: um pedaço só, até 40 letras', len(L) == 1 and len(L[0]) <= 40, L); tem = [t for t in ('toca_do_touro',) if X.so_mestre(E)]; diz('P8 o Mestre vê a certa e o que falta ler', tem and 'a certa é' in X.so_mestre(E)[0])


TODAS = [P1, P2, P3, P4, P5, P6, P7, P8]
if __name__ == '__main__':
    quer = [x.upper() for x in sys.argv[1:]]
    for f in TODAS:
        if quer and f.__name__ not in quer: continue
        t = time.time(); f(); print(f'       ({f.__name__}: {time.time() - t:.1f} s)', flush=True)
    ruins = [k for k, v in RES.items() if not v]; print(f'\n{len(RES) - len(ruins)} de {len(RES)} certos em {time.time() - T0:.0f} s' + (': ' + '; '.join(ruins) if ruins else '')); sys.exit(1 if ruins else 0)
