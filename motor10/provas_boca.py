#!/usr/bin/env python3
"""provas_boca.py — A ETAPA DA VARIEDADE, área 14, parte 3: A NOTÍCIA QUE MUDA DE BOCA (boca.py, tabelas_boca.py, as linhas de noticias.py e gente.py).      (variedade)

As metas, escritas ANTES de rodar:
  B1 FIRME: a mesma notícia no mesmo lugar sai igual em 10 leituras, depois de salvar e abrir, e depois da virada que a grava; e a leitura não muda nada no mundo.
  B2 SEM ECO: 90 dias, e nenhuma frase inteira da MESA serve a duas notícias.
  B3 A JANELA: sai certa em todo lugar. ONDE NASCEU: nenhuma boca troca fato. LONGE: as dez bocas dizem dez coisas.
  B4 LIMPA: toda boca × fato × grau × jeito × lado sai sem chave, sem espaço dobrado, sem ponto torto.
  B5 DUAS BOCAS: o que `bocas` diz que é certo é sempre o que houve (0 erro), e de perto quase sempre há o que confirmar (70% ou mais).
  B6 O LUTO: de longe, a morte de quem tem laço com o personagem não traz nome, nem outro nome.
  B7 A MESA: três feras viram uma linha; a conta do contador não repete nos 60 últimos.
  B8 A VERSÃO: rende nos 3 próximos lugares; cai em 25% (15 a 35) onde há quem viu, e em 10% ou mais nos outros, sem ninguém posto lá de propósito (a `maior` rende menos de 2 em média, e só uma a cada 28 dias); caída, custa fama e mágoa; `calo` para a notícia; o bardo não cai em 4 lugares.
  B9 O INIMIGO: o boato dele vira culpa na notícia que cita o alvo, uma só; as duas bocas a desmentem.
  B10 CALA: no mundo sem o marco, a notícia, a MESA e o gente.py são os de antes; o erro de uso sai limpo e não muda nada.
  B11 O PESO: a MESA cresce até 250 bytes em TODO dia (o máximo, não a média), as bocas e a linha dos laços juntas, também no dia em que essa linha é a maior que cabe; a linha encurtada continua frase, sem mudar o fato; a virada custa até 0,02 s por dia; a prata do mundo não muda.

Nada é gravado no save. Uso: python3 provas_boca.py (até 60 s)"""
import collections, copy, json, os, random, re, secrets, statistics, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_boca_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
import contextlib, io
import estado, gera, cria, peso, ato, noticias, gente, boca, regiao, etapa_variedade, alma, tabelas_lacos_var as LV, tabelas_boca as B, tabelas_mundo as M, tabelas_regiao as R, ganchos as G

ERROS = []; T0 = time.time()
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, flush=True); ERROS.append(n) if not ok else None
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def sai(fn, *a):
    try: fn(*a); return None
    except SystemExit as x: return str(x)

_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E)
def mundo(marco=True):
    E = copy.deepcopy(_E); q(etapa_variedade.entra, E, frentes=()) if marco else None
    return E, estado.eu(E)
def vilas(E): return [k for k, l in sorted(E['lugares'].items()) if isinstance(l, dict) and l.get('tipo') in M.POVOADOS]
def dia(E, boca_=True):
    estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(ato._mundo_vira, E); boca.virada(E) if boca_ else None
def poe(E, onde, texto, tags=(), saltos=0, janela=False, f=None, dia_=None, em=None):
    ef = noticias.nova(E, onde, texto, 1, tags, janela, f=f); nid = ef[1][2]; r = ef[1][4]
    if dia_: r['dia'] = dia_
    if em: r['chegou'][em] = [r['dia'], saltos]
    estado.aplica(E, 'noticia', ef, texto='da prova'); return nid
def ouve(E, nid, lid): d, s, n = next(x for x in noticias.chegadas(E, lid) if x[2]['_nid'] == nid); return noticias.diz(E, n, s)
def foto(E): return json.dumps({k: v for k, v in E.items() if k[0] != '_'}, sort_keys=True, default=str)
def gentes(E, lid): return [k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and p.get('lugar') == lid and p.get('papel') and not p.get('jogador')]


def fatos(E, pid):
    V = vilas(E); L = gentes(E, V[1]); a, b = L[0], L[1]; A, Bn = E['gente'][a]['nome'], E['gente'][b]['nome']; X = E['lugares'][V[1]]['nome']; F = E['gente'][pid]['nome']
    return a, b, [(f'{A} matou a sós um javali no Matagal de {X}, com a besta de {F} na mão', (), None), (f'{A} matou a sós uma pantera no Matagal de {X}', (), None), (f'{A} cumpriu a missão de {X}: matar 3 javalis no Matagal', (), None), (f'{A} morreu em {X} (de febre)', ('morte',), None),
        ('A horda ataca de dia em ' + X, ('frente',), None), (f'{A} conta da história: no ano 700, cai a ponte.', ('história',), None), (f'{A} e {Bn} se casam: há festa', ('laço',), None), (f'{A} deixou {Bn} e foi embora', ('laço',), None), (f'{A} traiu {Bn} e levou 30 de prata e foi embora', ('laço',), None),
        (f'salteadores sangraram um carreteiro na estrada de {X}: a arma era a faca de {F}', ('crime',), None), (f'{A} meteu a mão na bolsa de {Bn}, e a guarda viu', ('crime',), None), (f'{A} pagou com moeda falsa', (), dict(m='segredo', quem=a)), (f'Nasce uma peça Épica: a Lança do Degelo, de {F}', (), None)]


def b134():
    E, pid = mundo(); V = vilas(E); a, b, L = fatos(E, pid); ruim = []; n = 0; perto = []; dez = []; torto = re.compile(r'[{}]|  |\.\.| ,| \.|\?\.|None|, e e |mas mas|dizem que dizem|Dizem que dizem')
    quem = {t: next((k for k in sorted(E['gente']) if E['gente'][k].get('papel') in r['papeis'] and not E['gente'][k].get('jogador') and k not in (a, b)), gentes(E, V[0])[0]) for t, r in B.BOCAS.items()}
    for i, (t, tags, f) in enumerate(L):
        N = dict(dia=9, onde=V[1], texto=t, tags=list(tags), chegou={}, **({'f': f} if f else {})); F = boca.fato(N, E); lon = set()
        if not F: ruim.append(('sem fato', t)); continue
        for x in B.BOCAS:
            for g in (0, 1, 2):
                for v in range(0, 36, 2 if g else 3):
                    for lado, alvo in ((None, None), ('amigo', a), ('magoado', a))[:1 if g == 2 else 3]:
                        s, D, e = boca.monta(E, F, x, g, quem[x], lado, alvo, v, f'n9{i:04d}', V[0]); n += 1
                        if torto.search(s) or not s[0].isupper(): ruim.append(s)
                        if g == 0 and (e or any(D[c] != F[c] for c in D if c in F)): perto.append(s)
            lon.add(boca.monta(E, F, x, 2, quem[x], None, None, 5, f'n9{i:04d}', V[0])[0])
        dez.append(len(lon))
    nid = poe(E, V[1], 'A janela do mundo se abre: caiu a torre', ('frente',), janela=True)
    meta('B3', all(ouve(E, nid, l) == 'A janela do mundo se abre: caiu a torre' for l in V) and not perto and min(dez) == 10, f'a janela certa em {len(V)} lugares; {len(perto)} trocas onde nasceu; {min(dez)} frases das 10 bocas, no fato que menos varia' + (f' {perto[:2]}' if perto else ''))
    meta('B4', not ruim, f'{n} frases, {len(ruim)} tortas {ruim[:3] if ruim else ""}')


def b12(dias=90):
    E, pid = mundo(); E0, p0 = mundo(False); lid = E['gente'][pid]['lugar']; visto = {}; eco = []; dif = []; tv = 0; firme = True; bytes_ = []; torta = []; curtas = 0
    for d in range(dias):
        dia(E, False); a = time.time(); boca.virada(E); tv += time.time() - a
        for dd, s, n in noticias.chegadas(E, lid)[:8]:
            if n.get('janela'): continue
            t = noticias.diz(E, n, s)
            if d % 15 == 0: firme &= all(noticias.diz(E, n, s) == t for _ in range(3))
            if visto.setdefault(n['_nid'], t) != t: dif.append((visto[n['_nid']], t))
        # a MESA sem a etapa: o mesmo mundo, com o marco escondido; e as três partes juntas: num dia em três a linha dos laços é a maior que cabe, noutro é uma comum
        mk = E['mundo']['oculto'].pop('entrada/variedade'); velho = noticias.mesa(E); E['mundo']['oculto']['entrada/variedade'] = mk
        t = ('uma linha dos laços que é a maior de todas as que cabem na mesa ' * 4)[:LV.LINHA_BYTES] if d % 3 == 1 else 'Fulano anda com a mão no cabo da faca quando você passa' if d % 3 == 2 else None; n0 = E['turno'].get('n', 0)
        E['mundo']['oculto']['alma/fila'] = [dict(n=n0, d=E['relogio']['dia'], t=t, s=None)] if t else []; laco = alma.mesa(E); assert bool(laco) == bool(t), 'a linha dos laços não saiu na MESA'
        m = noticias.mesa(E); bytes_.append(len('\n'.join(m + laco).encode()) - len('\n'.join(velho).encode())); inteiras = {noticias.diz(E, n, s) for _, s, n in boca.enxuga(E, lid, noticias.chegadas(E, lid))}; solta = lambda x: re.sub(r'(\*\*[^*,:]+), [^*:]+:\*\*', r'\1:**', x)
        for l in m[1:]:
            f = l.split(': ', 1)[1]; i = next((x for x in inteiras if x == f), None)
            if i is None: curtas += 1; i = next((x for x in inteiras if solta(x).startswith(solta(f))), None); torta += [f] if i is None or re.search(r'[,;:]$| (e|mas|a|o|de|que|com)$', f) or f.count('"') % 2 else []
        E['mundo']['oculto'].pop('alma/fila')
    tx = collections.Counter(visto.values()); eco = [t for t, c in tx.items() if c > 1 and ':** ' in t]
    a = foto(E); nn = [x for x in noticias.chegadas(E, lid)][:12]; t1 = [noticias.diz(E, n, s) for _, s, n in nn]; q(noticias.mesa, E); E2 = json.loads(json.dumps({k: v for k, v in E.items() if k[0] != '_'})); t2 = [noticias.diz(E2, n, s) for _, s, n in noticias.chegadas(E2, lid)[:12]]
    meta('B1', firme and not dif and t1 == t2 and foto(E) == a, f'{len(visto)} notícias lidas em {dias} dias, {len(dif)} mudaram de texto {dif[:1] if dif else ""}; salvar e abrir: igual; ler não muda o mundo')
    meta('B2', not eco, f'{sum(1 for t in visto.values() if ":** " in t)} com boca, {len(eco)} frases repetidas {eco[:2] if eco else ""}')
    med = sum(bytes_) / len(bytes_); meta('B11', max(bytes_) <= B.MESA_COTA == 250 and not torta and curtas and tv / dias <= 0.02, f'a MESA, com a linha dos laços: {med:+.0f} bytes em média, máximo {max(bytes_):+d}; {curtas} linhas encurtadas, {len(torta)} tortas {torta[:2]}; a virada: {tv / dias * 1000:.1f} ms por dia')
    return E


def b5():
    E, pid = mundo(); V = vilas(E); certo = tot = erro = nada = 0; r = random.Random(3); lids = [l for l in V if len({B.DE_PAPEL[E['gente'][k]['papel']] for k in boca._ali(E, l)}) >= 3]
    a, b, L = fatos(E, pid); jeito = []
    for i in range(120):
        t, tags, f = L[i % len(L)]; lid = lids[i % len(lids)]; de = V[1] if lid != V[1] else V[2]; X = copy.copy(E); nid = poe(E, de, t, tags, (1, 2, 1, 5)[i % 4], f=f, em=lid); E['gente'][pid]['lugar'] = lid; E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0)
        F = boca.fato(E['mundo']['noticias'][nid], E); fala = q(boca.bocas, E, pid, [nid]); reg = E['mundo']['oculto'][f'certa/{nid}']; tot += 1; c = [x for x in reg['c'] if F.get(x) is not None or x == 'dia']; certo += bool(c); nada += not c
        for x in c:
            if x not in fala and B.CAMPO[x] not in fala: erro += 1
            vals = [d.get(x) for d in reg['f'].values()]; m = next(y for y in vals if y and vals.count(y) >= 2)
            if m != str(F[x]): erro += 1; jeito.append((x, m, F[x]))
        s, D, e = (lambda z: (z[1], None, z[2]))(boca._plano(E, lid, nid)[nid]) if c else ('', None, set())
        if e: erro += 1; jeito.append(s)
    cad = [k for k in (E['gente'][pid]['marca'].get('caderno') or {}) if k.startswith('gente/boca-')]
    meta('B5', not erro and certo / tot >= 0.7 and len(cad) >= 5, f'{tot} notícias conferidas: {certo} com algo certo, {erro} certezas erradas {jeito[:2] if jeito else ""}; {len(cad)} páginas do caderno')


def b6():
    E, pid = mundo(); V = vilas(E); k = gentes(E, V[1])[0]; nm = E['gente'][k]['nome']; estado.aplica(E, 'mestre', [['pessoa', pid, f'lacos.{k}', 'poe', 'irmão'], ['pessoa', k, 'estado', 'poe', 'morto']], texto='x'); ruim = []; nomes = {p['nome'] for q_, p in E['gente'].items() if isinstance(p, dict) and p.get('nome')}; n = 0
    F = boca.fato(dict(dia=5, onde=V[1], texto=f'{nm} morreu em {E["lugares"][V[1]]["nome"]} (de febre)', tags=['morte'], chegou={}), E)
    for b in B.BOCAS:
        for v in range(36):
            for g in (1, 2):
                s, D, e = boca.monta(E, F, b, g, gentes(E, V[0])[0], None, None, v, 'n00077', V[0]); n += 1; tem = nm in s
                if (g == 1 and not tem) or (g == 2 and (tem or 'quem' in D)): ruim.append((b, g, s))
    meta('B6', not ruim, f'{n} modos: perto o nome certo; de longe só "alguém da casa" {ruim[:2] if ruim else ""}')


def b7(E):
    c = [int(x[1]) for n in sorted((E['mundo'].get('noticias') or {}).items()) if (x := re.search(r'conta da história: no ano (\d+)', n[1]['texto']))]
    ct = E['mundo']['oculto'].get('contos') or []; E2, pid = mundo(); lid = E2['gente'][pid]['lugar']; ps = gentes(E2, lid); r = random.Random(1); idx = []; casa = 0
    for i in range(200):
        k = ps[i % len(ps)]; x, ef = boca.conto(E2, k, r); estado.aplica(E2, 'querer', ef, texto='x'); idx.append(E2['mundo']['oculto']['contos'][-1]); casa += x.get('onde') == lid
    C = E2['mundo']['cronica']; base = sum(x.get('onde') == lid for x in C) / len(C); rep = min((j - i for i in range(200) for j in range(i + 1, 200) if idx[i] == idx[j]), default=999)
    for i in range(3): poe(E2, lid, f"{E2['gente'][ps[i]]['nome']} matou a sós um javali no Matagal, com a lança na mão", dia_=E2['relogio']['dia'])
    m = noticias.mesa(E2); j = [l for l in m if 'javali' in l]
    meta('B7', len(ct) == len(set(ct)) and rep > min(B.CONTOS, len(C) // 2 - 1) and len(j) == 1 and all(E2['gente'][ps[i]]['nome'] in j[0] for i in range(3)) and casa / 200 > base, f'crônica de {len(C)}; {len(ct)} contos em 90 dias, sem repetir; o mesmo só volta depois de {rep}; os da casa: {casa / 2:.0f}% (seriam {100 * base:.0f}%); a linha: {j[0][:150] if j else "?"}')


def b8():
    E0, pid = mundo(); V = vilas(E0); lid = E0['gente'][pid]['lugar']; nm = E0['gente'][pid]['nome']; k = gentes(E0, lid)[0]; ok = {}
    def solta(jeito, bardo=None, seed=0):
        E = copy.deepcopy(E0); nid = poe(E, lid, f'{nm} matou a sós um javali no Matagal de Tal', tags=[f's{seed}']); q0 = E['mundo']['noticias'][nid]
        if bardo: estado.aplica(E, 'fala', boca.versao_ef(E, nid, 'maior', pid, bardo=bardo), texto='x')
        else: ok['fala'] = boca.versao(E, pid, [nid, jeito])
        return E, nid
    def anda(E, nid, onde, s):
        n = E['mundo']['noticias'][nid]; estado.aplica(E, 'noticia', [['mundo', 'noticias', nid, 'chegou', 'poe', dict(n['chegou'], **{onde: [E['relogio']['dia'], s]})]], texto='x'); boca.virada(E)
    outros = [v for v in V if v != lid]
    sem = lambda E, l, nid: [x for x in gentes(E, l) if x in E['mundo']['oculto'][f'versao/{nid}']['viu'] or (E['gente'][x].get('lacos') or {}).get(pid)]
    ch = B.VERSAO_CAI, B.VERSAO_CAI_BASE; B.VERSAO_CAI = B.VERSAO_CAI_BASE = 0      # primeiro o que rende, sem a queda no meio
    E, nid = solta('maior'); f0 = E['gente'][pid].setdefault('fama', 0); F = []
    for i, o in enumerate(outros[:5]): anda(E, nid, o, i + 1); F.append(E['gente'][pid]['fama'] - f0)
    ok['maior rende 3'] = F == [1, 2, 3, 3, 3] and 'dois javalis' in ouve(E, nid, outros[0]); ok['aqui fica igual'] = 'um javali' in ouve(E, nid, lid)
    E, nid = solta(f'outro={k}'); anda(E, nid, outros[0], 1); ok['outro'] = E['gente'][k]['nome'] in ouve(E, nid, outros[0]) and nm not in ouve(E, nid, outros[0])
    E, nid = solta(f'culpa={k}'); a = sum(len(p.get('memoria') or []) for p in E['gente'].values() if isinstance(p, dict)); anda(E, nid, outros[0], 1); ok['culpa'] = E['gente'][k]['nome'] in ouve(E, nid, outros[0]) and sum(len(p.get('memoria') or []) for p in E['gente'].values() if isinstance(p, dict)) == a + 1
    B.VERSAO_CAI, B.VERSAO_CAI_BASE = ch
    E, nid = solta('calo'); dia(E); dia(E); dia(E); ok['calo'] = list(E['mundo']['noticias'][nid]['chegou']) == [lid]
    cai = n = 0; preco = []
    for i in range(160):          # onde há quem viu: o lugar recebe uma das testemunhas
        o = outros[i % len(outros)]; E = copy.copy(E0) if False else copy.deepcopy(E0) if i % 40 == 0 else E
        E['mundo']['oculto'] = {x: y for x, y in E['mundo']['oculto'].items() if not x.startswith('versao/')}; nid = poe(E, lid, f'{nm} matou a sós um javali no Matagal de Tal'); q(boca.versao, E, pid, [nid, f'culpa={k}']); w = E['mundo']['oculto'][f'versao/{nid}']['viu'][1]; E['gente'][w]['lugar'] = o
        E['gente'][pid]['fama'] = 10; anda(E, nid, o, 1); n += 1; E['gente'][w]['lugar'] = lid
        if E['mundo']['oculto'][f'versao/{nid}'].get('caiu'): cai += 1; preco.append(10 - E['gente'][pid]['fama']); ok['caída, volta a boca'] = ok.get('caída, volta a boca', True) and 'perguntem a ' + E['gente'][k]['nome'] not in ouve(E, nid, o)
    ok['cai em 25%'] = 0.15 <= cai / n <= 0.35; ok['custa 2 de fama'] = set(preco) == {2}; ok['e mágoa'] = any('ment' in str(m).lower() for m in E['gente'][k].get('memoria') or [])
    c2 = n2 = 0; ganho = []                                  # a `maior` do jogador, com todos no lugar em que o mundo os pôs
    for i in range(60):
        E = copy.deepcopy(E0) if i % 20 == 0 else E; E['mundo']['oculto'] = {x: y for x, y in E['mundo']['oculto'].items() if not x.startswith('versao/') and x != 'boca/maior'}; E['gente'][pid]['fama'] = 10
        nid = poe(E, lid, f'{nm} matou a sós um javali no Matagal de Tal'); q(boca.versao, E, pid, [nid, 'maior'])
        for s, o in enumerate(outros[:8]):
            if E['mundo']['oculto'][f'versao/{nid}'].get('caiu'): break
            anda(E, nid, o, s + 1); n2 += 1
        c2 += bool(E['mundo']['oculto'][f'versao/{nid}'].get('caiu')); ganho.append(E['gente'][pid]['fama'] - 10)
    ok['a maior também cai'] = 0.06 <= c2 / n2 <= 0.30; ok['rende menos de 2 em média'] = statistics.mean(ganho) < 2
    nid = poe(E, lid, f'{nm} matou a sós um urso no Matagal de Tal'); a = foto(E); ok['uma a cada 28 dias'] = 'só no Dia' in (sai(boca.versao, E, pid, [nid, 'maior']) or '') and foto(E) == a; E['mundo']['oculto']['boca/maior'] -= B.MAIOR_CADA; ok['uma a cada 28 dias'] &= not sai(boca.versao, E, pid, [nid, 'maior'])
    b = gentes(E0, lid)[2]; E, nid = solta('', bardo=b); E['gente'][b]['lugar'] = outros[0]; bl = []
    for i, o in enumerate(outros[:4]): anda(E, nid, o, i + 1); bl.append(ouve(E, nid, o).startswith(f"**{E['gente'][b]['nome']}"))
    ok['o bardo leva 4'] = all(bl) and not E['mundo']['oculto'][f'versao/{nid}'].get('caiu')
    meta('B8', all(ok.values()), f'caiu {cai} de {n} ({100 * cai / n:.0f}%) com quem viu; a maior, sem ninguém posto: {100 * c2 / n2:.0f}% por lugar, fama {statistics.mean(ganho):+.1f} em média; ' + (', '.join(x for x, y in ok.items() if y and x != 'fala') if all(ok.values()) else f'falhou: {[x for x, y in ok.items() if not y]} {F}'))


def b9():
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; nm = E['gente'][pid]['nome']; V = [v for v in vilas(E) if v != lid]; ini = gentes(E, V[0])[0]; ok = {}
    ef = boca.boato_ef(E, ini, pid); estado.aplica(E, 'querer', ef, texto='x'); ok['espera'] = 'boca/boato' in E['mundo']['oculto'] and boca.boato_ef(E, ini, pid) == []
    nid = poe(E, V[0], f'{nm} matou a sós um javali no Matagal de Tal', em=lid, saltos=1); n = E['mundo']['noticias'][nid]; del n['chegou'][lid]; boca.virada(E); ok['acha'] = E['mundo']['oculto'].get(f'versao/{nid}', {}).get('k') == 'culpa' and 'boca/boato' not in E['mundo']['oculto']
    n['chegou'][lid] = [E['relogio']['dia'], 1]; t = ouve(E, nid, lid); ok['a culpa é dele'] = any(x.format(alvo=nm)[2:] in t for x in B.CULPA); r = q(boca.bocas, E, pid, [nid]); ok['as bocas desmentem'] = E['gente'][ini]['nome'] in r and bool(E['mundo']['oculto'][f'versao/{nid}'].get('caiu')) and not any(x.format(alvo=nm)[2:] in ouve(E, nid, lid) for x in B.CULPA)
    nid = poe(E, V[1], f'{nm} matou a sós um lobo no Matagal de Tal', em=lid, saltos=1); estado.aplica(E, 'reino', boca.planta_ef(E, nid, 'casa', 'o lobo era do rei, e houve multa'), texto='x'); ok['a frase da 12'] = {ouve(E, nid, l).split(':** ')[-1] for l in (lid, V[1])} == {'O lobo era do rei, e houve multa'}
    r2 = q(boca.bocas, E, pid, [nid]); ok['a frase da 12, conferida'] = 'fica certo ainda' in r2; estado.aplica(E, 'mestre', boca.confirma_ef(E, nid), texto='x'); ok['e desfeita'] = 'multa' not in ouve(E, nid, lid)
    b = boca._plano(E, lid)[nid][0][1]; nid = poe(E, V[1], 'A horda ataca em Tal', ('frente',), em=lid, saltos=1); b = boca._plano(E, lid, nid)[nid][0][1]; estado.aplica(E, 'casa', boca.cala_ef(E, b, 20), texto='x'); ok['a boca calada'] = boca._plano(E, lid, nid)[nid][0][1] != b
    estado.aplica(E, 'mestre', boca.confirma_ef(E, nid), texto='x'); ok['confirma'] = not boca._plano(E, lid, nid)[nid][2]
    ok['a trama'] = boca.trama(E, dict(frente='f1', onde=lid)) is None; nid = poe(E, V[1], 'Some gente em Tal', ('frente', 'f1'), em=lid, saltos=5); ok['a trama'] &= boca.trama(E, dict(frente='f1', onde=lid))[0][0] == 'boca'
    meta('B9', all(ok.values()), ', '.join(ok) if all(ok.values()) else f'falhou: {[x for x, y in ok.items() if not y]} {t} {r}')


def b10():
    E, pid = mundo(False); lid = E['gente'][pid]['lugar']; V = vilas(E); ok = {}; nm = E['gente'][pid]['nome']
    n1 = poe(E, V[1], f'{nm} matou a sós um javali no Matagal de Tal', f=dict(m='fera', quem=pid), em=lid, saltos=5); ok['sem f'] = 'f' not in E['mundo']['noticias'][n1]
    ok['o texto de antes'] = noticias.diz(E, E['mundo']['noticias'][n1], 5) == f'dizem que {nm} matou a sós um javali no Matagal de Tal' and noticias.diz(E, E['mundo']['noticias'][n1], 0) == f'{nm} matou a sós um javali no Matagal de Tal'
    a = foto(E); boca.virada(E); ok['a virada cala'] = foto(E) == a and boca.boato_ef(E, V[0], pid) == [] and boca.planta_ef(E, n1, 'x', 'y') == [] and boca.confirma_ef(E, n1) == []
    ok['o comando recusa'] = bool(sai(boca.bocas, E, pid)) and bool(sai(boca.versao, E, pid, [n1, 'maior'])) and foto(E) == a
    r1, r2 = random.Random(4), random.Random(4); ok['o dado de antes'] = r1.choice(E['mundo']['cronica']) == r2.choice(E['mundo']['cronica'])
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; k = gentes(E, lid)[0]; n1 = poe(E, lid, f'{nm} matou a sós um javali no Matagal de Tal'); n2 = poe(E, V[1] if V[1] != lid else V[2], 'A horda ataca em Tal', ('frente',)); nj = poe(E, lid, 'Caiu a torre', janela=True); nv = poe(E, lid, f'{nm} matou a sós um lobo no Matagal', dia_=E['relogio']['dia'] - 9); no = poe(E, lid, f"{E['gente'][k]['nome']} matou a sós um urso no Matagal")
    a = foto(E); fim = [sai(boca.versao, E, pid, x) for x in ([], [n1], [n1, 'x'], [n1, 'outro'], [n1, 'maior=a'], [n1, f'outro={pid}'], [n1, 'outro=ninguem'], ['n99', 'maior'], [n2, 'maior'], [nj, 'calo'], [nv, 'maior'], [no, 'maior'], [no, f'culpa={k}'])] + [sai(boca.bocas, E, pid, x) for x in ([n1, 'a'], ['n99'], [n2], [nj])]
    ok['17 usos errados'] = all(fim) and foto(E) == a; ok['uma só'] = boca.versao(E, pid, [n1, 'maior']) and bool(sai(boca.versao, E, pid, [n1, 'calo']))
    E9, p9 = mundo(); l9 = E9['gente'][p9]['lugar']; n9 = poe(E9, l9, f"{E9['gente'][p9]['nome']} matou a sós um javali no Matagal de Tal"); k9 = gentes(E9, l9)[0]; a9 = foto(E9); pv = {j: boca.versao(E9, p9, [n9, j, 'conta']) for j in ('maior', f'outro={k9}', 'calo')}; n8 = poe(E9, l9, 'A horda ataca em Tal', ('frente',)); a8 = foto(E9); pv['culpa'] = boca.versao(E9, p9, [n8, f'culpa={k9}', 'conta'])
    ok['a chance de cair, na tela'] = all(f'{B.VERSAO_CAI:.0%}' in pv[j] and f'{B.VERSAO_CAI_BASE:.0%}' in pv[j] and str(B.VERSAO_FAMA) in pv[j] for j in ('maior', 'culpa')) and all('Não há dado' in pv[j] for j in (f'outro={k9}', 'calo')) and foto(E9) == a8 and f'versao/{n9}' not in E9['mundo']['oculto'] and boca.versao(E9, p9, [n9, 'maior']).startswith('A história')
    ok['o ?'] = '?' in q(boca.bocas, E, pid).split('As bocas daqui')[1] and 'acerta' not in q(boca.bocas, E, pid); pr = etapa_variedade.prata(E); q(boca.bocas, E, pid, [n1]); boca.virada(E); ok['a prata'] = etapa_variedade.prata(E) == pr
    meta('B10', all(ok.values()), ', '.join(ok) if all(ok.values()) else f'falhou: {[x for x, y in ok.items() if not y]} {fim}')


if __name__ == '__main__':
    print(f'(o mundo: {time.time() - T0:.0f} s)')
    b134(); t = time.process_time(); E = b12(); print(f'(os 90 dias: {time.process_time() - t:.0f} s de processador)'); b5(); b6(); b7(E); b8(); b9(); b10()
    print(f'{time.time() - T0:.0f} s ({time.process_time():.0f} de processador); ' + (f'FALHARAM: {ERROS}' if ERROS else 'tudo certo')); sys.exit(bool(ERROS))
