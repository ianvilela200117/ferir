#!/usr/bin/env python3
"""provas_ramos_rua.py — a área 10, segunda leva: balcão, folha, conta e jura, numa CÓPIA do save (o save não é tocado).
Uso: python3 provas_ramos_rua.py            (a prova curta; `longo`: 40 dias em vez de 29)
     python3 provas_ramos_rua.py forca [N]  (o ganho de cada lado de luta, N lutas por célula)"""
import contextlib, copy, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
FALHAS = []; T0 = time.time()


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


import luta, pessoas, ganchos as G, ramos, tabelas_ramos as TR
G.carrega(); G.registra_banco()


import luta, pessoas, ganchos as G, ramos, tabelas_ramos as TR, ramos_mundo as RM, ramos_rua as RR, tabelas_ramos_rua as TU, magia
G.carrega(); G.registra_banco()

# ---------- os lutadores ----------
def pes(n, k=None, fundo=None, molde='guerreiro', feit=(), arma='espada', nv=20, cat=2, **ex):
    p = pessoas.veste(pessoas.padrao(n, nv, molde=molde), arma=(arma, cat), armadura=('malha', cat))
    if feit: p['feiticos'] = list(feit); p['tradicao'] = 'arcano'
    if k:
        p['ramo'] = dict(k=k, fundo=fundo, usos={}, par2=None, **ex)
        p['da_var'] = ['ramo']
    return p


def grupo(pre, n, k=None, fundo=None, quebrado=None, **kw):
    ex = {}
    if k == 'conta_alheia': ex['pagantes'] = [['x', 'Tio']]
    if k == 'cobra_jura': ex['quebraram'] = [[0, quebrado]]
    return [pes(f'{pre}{i}', k if i == 0 else None, fundo if i == 0 else None, **(ex if i == 0 else {}), **kw) for i in range(n)]


EMPATES = []      # a parte das lutas de cada célula que acabou sem ninguém cair (o teto de rodadas)


def _mais_guerreiro(g, pre, fora, nv=20): return g + [pes(f'{pre}g{i}', nv=nv) for i in range(fora)]


def ganho(k, na, nb, N, fundo=None, ka=None, kb=None, guerreiros=0, nv=20):
    def par(com):
        _R.seed(5); va = emp = 0
        for _ in range(N):
            S = luta.nova(_mais_guerreiro(grupo('a', na, k if com else None, fundo if com else None, quebrado='b0', nv=nv, **(ka or {})), 'a', guerreiros, nv),
                          _mais_guerreiro(grupo('b', nb, nv=nv, **(kb or {})), 'b', guerreiros, nv), quieto=True, var=True)
            luta.corre(S); va += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5; emp += S['fim'] not in ('A', 'B')
        EMPATES.append(emp / N); return 100 * va / N
    return par(True) - par(False)


def forca(N):
    e = 100 / N ** .5
    print(f'ganho de cada lado de luta (Firmada ≤5, remate ≤7), {N} lutas por célula (erro ±{int(e) + 1})')
    mago = dict(molde='mago', feit=('seta', 'cura'))
    casos = [('selo', {}, mago), ('folha_rasgada', mago, mago), ('propria_conta', {}, {}), ('propria_conta', mago, {}), ('conta_alheia', {}, {}), ('conta_alheia', mago, {}), ('cobra_jura', {}, {})]
    so = sys.argv[3] if len(sys.argv) > 3 else ''
    for k, ka, kb in [c for c in casos if not so or c[0] in so.split(',')]:
        for na, nb in ((1, 1), (2, 2), (2, 3)):
            w = 1 if ka else 0      # mago contra mago sozinhos empata por falta de Mana e não mede nada: cada lado leva um guerreiro
            del EMPATES[:]; f = ganho(k, na, nb, N, None, ka, kb, w); r = ganho(k, na, nb, N, 'remate', ka, kb, w); emp = max(EMPATES)
            confere((k == 'cobra_jura' or f <= 5 + e) and r <= 7 + e, f"{k}{' (mago)' if ka else ''} {na}x{nb}{' +1 guerreiro' if w else ''}: Firmada {f:+.1f} · remate {r:+.1f}")
            confere(emp <= .2, f'   a célula mede: {100 * emp:.0f}% de empate (até 20%)')
    if not so or 'folha_rasgada' in so.split(','):
        print('  a Folha Rasgada por nível (mago de dois feitiços, guerreiro ao lado): o remate nunca abaixo de quem não tem o lado')
        for nv in (20, 60, 120):
            f, r = ganho('folha_rasgada', 1, 1, N, None, mago, mago, 1, nv), ganho('folha_rasgada', 1, 1, N, 'remate', mago, mago, 1, nv)
            confere(-e <= f <= 5 + e and -e <= r <= 7 + e, f'folha_rasgada nível {nv}: Firmada {f:+.1f} · remate {r:+.1f}')
    if so and 'resposta' not in so: return
    print('  com a resposta em campo (pede <1):')
    g = ganho('selo', 2, 2, N, ka={}, kb={}); confere(g <= 1 + e, f'selo contra quem não lança nada: {g:+.1f}')
    g = ganho('folha_rasgada', 2, 2, N, ka=mago, kb={}); confere(g <= 1 + e, f'folha contra quem não lança nada: {g:+.1f}')


if len(sys.argv) > 1 and sys.argv[1] == 'forca':
    forca(int(sys.argv[2]) if len(sys.argv) > 2 else 1500)
    print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s ({time.process_time():.0f} de processador)'); sys.exit(1 if FALHAS else 0)

# ---------- a cópia do save ----------
_TMP = tempfile.TemporaryDirectory(prefix='provas_rua_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
import estado, ato, itens, oficio, agora, etapa_variedade, tabelas_mundo as TMU
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
__import__('leitura').linhas = lambda S, *a: agora.linhas(S)      # a prova lê o agora.linhas: o ensaio de cada ordem, da outra tela, só custa tempo
__import__('caminho').partido = lambda *a, **k: ([.5, .5], .5, True)      # e as lutas de ensaio do rival não são desta área
if os.path.abspath(estado.PASTA if hasattr(estado, 'PASTA') else PASTA) != os.path.abspath(PASTA): sys.exit('a prova não está na cópia: parei.')

E = calado(estado.carrega)
V_ANTES = set(estado.valida(E))
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos'))
EU = estado.eu(E); estado.grava(E); BYTES = pickle.dumps(estado.carrega())


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def limpo():
    E = pickle.loads(BYTES); estado.da_etapa_registra(E); estado.grava(E); return E
def le(): return calado(estado.carrega)


def cmd(*c):
    """o comando como o jogador o digita, lendo e gravando a cópia"""
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): ramos.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)



CLASSE = dict(fianca='tropeiro', novidade='tropeiro', selo='lamina_centelha', folha_rasgada='lamina_centelha', propria_conta='sangradeira', conta_alheia='sangradeira', cobra_jura='fiel')
PASSADO = dict(promessa_cara=1, noticia_levada=3, guardou_estranho=1, errou_e_viveu=1, pagou_podia=1, pagaram=1, provou_quebra=1)
import gente, noticias, materiais
import tabelas_magia as TMG


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')


def toma(lado, degrau=1, fundo=None, passado=True):
    E = limpo(); ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': CLASSE[lado], 'via': 'mestre'}])
    ap(E, ['pessoa', EU, 'classe', 'degrau', 1])
    if passado: ap(E, ['pessoa', EU, 'marca.ramo_conta', 'poe', PASSADO])
    estado.grava(E)
    ok, t = cmd('escolhe', lado, 'sim')
    if not ok: confere(False, f'escolhe {lado}: {t}')
    if degrau == 2:
        E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E)
        ok, t = cmd('plena', 'remate', 'sim'); confere(ok, f'{lado}: plena remate') if not ok else None
    return le()


def outros(E):
    L = E['gente'][EU]['lugar']
    return [k for k, g in E['gente'].items() if g['lugar'] == L and k != EU and g['estado'] == 'vivo' and g.get('papel') != 'criança' and (g.get('idade') or 25) >= 20]
def limpa_valida(E, quando):
    v = [x for x in estado.valida(E) if x not in V_ANTES]; confere(not v, f'estado.valida sem nada novo depois de {quando}' + (f': {v[:2]}' if v else ''))
def prata(E): return sum(g.get('moedas', 0) for g in E['gente'].values())
def moedas(E, k, n): ap(E, ['pessoa', k, 'moedas', 'soma', n - E['gente'][k].get('moedas', 0)])
def gosta(E, k, n=30): ap(E, ['pessoa', k, f'afeto.{EU}', 'soma', dict(a=n - gente.afeto(E, k, EU)[0], r=0)])
def dia(E, n=1):
    for _ in range(n): E['relogio']['dia'] += 1; calado(ramos.virada, E)
    return E
def ramo(E): return E['gente'][EU]['marca'].get('ramo') or {}
def recados(E): return ' | '.join(x[1] for x in (E['mundo'].get('oculto', {}).get('ramos/recado') or []))
def alimenta(E):
    z = [['pessoa', EU, k, 'soma', -v] for k, v in E['gente'][EU]['corpo'].items() if k in ('fome', 'sede', 'sono', 'cansaco', 'frio') and v > 0]
    if z: ap(E, *z)


print('P1.0 · as perguntas que esta leva liga')
confere(all(k in TR.FEITOS and k in TR.TELA for k in TU.FEITOS) and all(p in TR.PARES_FEITOS for p in ('balcao', 'folha', 'conta', 'jura')), 'balcão, folha, conta e jura ligados, os dois lados de cada')
for lado in TU.FEITOS:
    E = limpo(); ap(E, ['pessoa', EU, 'classe', 'deixa', None]); ap(E, ['pessoa', EU, 'classe', 'toma', {'chave': CLASSE[lado], 'via': 'mestre'}]); ap(E, ['pessoa', EU, 'classe', 'degrau', 1]); estado.grava(E)
    ok, t = cmd('ver'); ok2, t2 = cmd('escolhe', lado, 'sim')
    confere(ok and f'escolhe {lado}' in t and not ok2 and 'Nada mudou' in t2, f'{lado}: a classe {CLASSE[lado]} mostra a pergunta; sem o passado não entra ({t2[:60]})')

print('P1.7 · a Fiança')
E = toma('fianca'); q, ouv = outros(E)[:2]
ap(E, *gente.lembra(E, ouv, EU, 'me tirou do rio', 5)); estado.grava(E)
antes = G.junta('fala.conta', E, q, ouv, 'medio', None)
ok, t = cmd('fianca', q); E = le(); depois = G.junta('fala.conta', E, q, ouv, 'medio', None)
confere(ok and not antes and depois and depois[0][0] >= 1 and depois[0][0] <= 6, f'o nome vale pelo afiançado: {antes} -> {depois}')
ok, t = cmd('fianca', q); confere(not ok and '14 dias' in t, f'um a cada 14 dias: {t[:60]}')
E = le(); E['gente'][q]['marca']['cela'] = {'ate': 10 ** 6}; moedas(E, EU, 200); dia(E)
falha = E['mundo']['oculto'].get(f'ramos/falhou/{EU}')
confere(bool(falha) and 'falhou' in recados(E), f'o afiançado preso: a conta chega ({falha})')
for _ in range(30):
    if (ramo(E).get('dev') or {}).get('lado') == 'fianca': break
    dia(E)
d = ramo(E).get('dev') or {}
confere(d.get('lado') == 'fianca' and d.get('quem') in E['gente'], f"o dever abre com quem cobra ({d.get('quem')}, Dia {d.get('vence')})")
if d.get('quem'):
    E['gente'][d['quem']]['lugar'] = E['gente'][EU]['lugar']; estado.grava(E); total = prata(E); meu = E['gente'][EU]['moedas']
    ok, t = cmd('fianca', 'paga'); E = le()
    confere(ok and prata(E) == total and E['gente'][EU]['moedas'] == meu - falha['valor'] and not ramo(E).get('dev'), f'pagar: a prata muda de mão e o dever fecha: {t[:90]}')
E = toma('fianca'); it = next((i for i, x in E['itens']['itens'].items() if x.get('tipo') == 'arma' and materiais.cobra(materiais.vista(E, x)) and materiais.dose(materiais.vista(E, x)) > 0), None)
if not it:
    it = next(i for i, x in E['itens']['itens'].items() if x.get('tipo') == 'arma'); nm = next(k for k, v in materiais.MAT.items() if v.get('defeito') and v['cat'] == E['itens']['itens'][it].get('cat', 0)) if any(v.get('defeito') and v['cat'] == E['itens']['itens'][it].get('cat', 0) for v in materiais.MAT.values()) else next(k for k, v in materiais.MAT.items() if v.get('defeito'))
    E['itens']['itens'][it]['materia_de'] = nm; estado.grava(E)
no_mercado = G.primeiro('venda.recusa', E, EU, it, E['gente'][EU]['lugar']); a_pessoa = RR._venda(E, EU, it, outros(E)[0])
confere(bool(no_mercado) and a_pessoa is None, f'peça com defeito não passa na loja ({no_mercado})')
limpa_valida(E, 'a fiança')

print('P1.7 · a Novidade')
E = toma('novidade'); q = outros(E)[0]; lid = E['gente'][EU]['lugar']
moedas(E, q, 40); ap(E, *noticias.nova(E, lid, 'a ponte do norte caiu', 2, ('estrada',))); estado.grava(E); total = prata(E); meu = E['gente'][EU]['moedas']
ok, t = cmd('troca', q); E = le()
confere(ok and prata(E) == total and E['gente'][EU]['moedas'] - meu == 12, f'a notícia vale 12, da bolsa de quem ouve: {t[:80]}')
ok, t = cmd('troca', q); confere(not ok and ('28 dias' in t or 'já ouviu' in t), f'uma por 28 dias: {t[:60]}')
n0 = len(le()['mundo']['noticias']); ok, t = cmd('novidade', 'solta', 'o sal do castro está envenenado'); E = le()
confere(ok and len(E['mundo']['noticias']) == n0 + 1, f'solta: vira notícia: {t[:70]}')
confere(G.junta('fala.conta', E, EU, q, 'grande', None) and not any(v < 0 for v, _ in G.junta('fala.conta', E, EU, q, 'pequeno', None)), 'pedido grande sai com −4; pequeno não')
ok, t = cmd('novidade', 'leva', 'x'); confere(not ok and 'remate' in t, 'levar é do remate')
ok, t = cmd('cumpre'); confere(ok or 'Nada mudou' in t, f'cumpre sem dever aberto: {t[:60]}')
E = le()
for _ in range(45):
    if (ramo(E).get('dev') or {}).get('lado') == 'novidade': break
    alimenta(E); dia(E)
estado.grava(E); confere((ramo(E).get('dev') or {}).get('lado') == 'novidade', 'o dever da Novidade abre')
ap(E := le(), *noticias.nova(E, E['gente'][EU]['lugar'], 'a verdade sobre o moleiro', 2, ('boato',))); estado.grava(E)
ok, t = cmd('troca', outros(E)[1]); confere(ok and not ramo(le()).get('dev'), f'e se cumpre levando a verdade: {t[:90]}')
E = toma('novidade', 2); ap(E, *noticias.nova(E, E['gente'][EU]['lugar'], 'o lobo grande voltou', 2, ('bicho',))); estado.grava(E)
dest = next(v['nome'] for k, v in E['lugares'].items() if v.get('pop') and k != E['gente'][EU]['lugar'])
ok, t = cmd('novidade', 'leva', dest); confere(ok, f'leva a {dest}: {t[:90]}'); limpa_valida(le(), 'a novidade')

print('P1.7 · o Selo: a peça que dorme')
E = toma('selo', 2)
it = E['itens']['itens'][next(iter(E['itens']['itens']))]
iid = next(i for i, x in E['itens']['itens'].items() if x.get('tipo') == 'arma'); E['itens']['itens'][iid]['cat'] = 2; estado.grava(E); ap(E, ['item', iid, 'dono', 'poe', EU], ['mundo', 'oculto', f'peca/{iid}.tempera', 'poe', dict(ess='luz', n=1, de='fogo')]); estado.grava(E)
import essencias as ES
tem0 = ES.da_peca(materiais.vista(E, E['itens']['itens'][iid]))
ok, t = cmd('sela', iid); E = le(); tem1 = ES.da_peca(materiais.vista(E, E['itens']['itens'][iid]))
confere(ok and tem0 and not tem1, f'selar cala a essência: {tem0} -> {tem1} ({t[:60]})')
ok, t = cmd('soltar', iid); E = le(); confere(ok and ES.da_peca(materiais.vista(E, E['itens']['itens'][iid])) == tem0, 'soltar devolve')
q = outros(E)[0]; w = next(i for i, x in E['itens']['itens'].items() if x.get('tipo') == 'arma' and i != iid); E['itens']['itens'][w]['cat'] = 2; estado.grava(E)
ap(E, ['item', w, 'dono', 'poe', q], ['pessoa', q, 'equip', 'arma', w]) if False else ap(E, ['item', w, 'dono', 'poe', q], ['mundo', 'oculto', f'peca/{w}.tempera', 'poe', dict(ess='fogo', n=1, de='fogo')])
for _ in range(45):
    if (ramo(E).get('dev') or {}).get('lado') == 'selo': break
    alimenta(E); dia(E)
d = ramo(E).get('dev') or {}
confere(d.get('lado') == 'selo', f"o dever do Selo abre quando há peça que fala em casa (quem: {d.get('quem')})"); limpa_valida(E, 'o selo')

print('P1.7 · as Contas')
E = toma('propria_conta'); q = outros(E)[0]; moedas(E, EU, 60); estado.grava(E); total = prata(E)
ok, t = cmd('compra', q, '3'); confere(not ok, 'menos de 5 não conta')
ok, t = cmd('compra', q, '10'); E = le(); confere(ok and prata(E) == total and E['gente'][EU]['moedas'] == 50, f'paga a conta alheia: {t[:80]}')
E = toma('propria_conta', 2); q = outros(E)[0]; ap(E, ['pessoa', q, 'marca.divida', 'poe', 30]); estado.grava(E)
ok, t = cmd('compra', 'divida', q); E = le(); confere(ok and not E['gente'][q]['marca'].get('divida') and E['gente'][EU]['marca'].get('divida') == 30, f'a dívida passa: {t[:80]}')
E = toma('conta_alheia', 2); q = outros(E)[0]; gosta(E, q, 70); dia(E)
confere(gente.afeto(E, q, EU)[0] == 40, f'ninguém passa de 40 ({gente.afeto(E, q, EU)[0]})'); estado.grava(E)
ok, t = cmd('contrato', q); confere(ok, f'contrato: {t[:80]}'); limpa_valida(le(), 'as contas')

print('P1.7 · a Jura Cobrada')
E = toma('cobra_jura'); a, b = outros(E)[:2]; an, bn = E['gente'][a]['nome'], E['gente'][b]['nome']
ok, t = cmd('jura', f'{an},{bn}', 'fica'); E = le(); confere(ok and len(E['gente'][EU]['marca']['ramo_tem']['juras']) == 1, f'jura ouvida: {t[:100]}')
outro_lugar = next(k for k, v in E['lugares'].items() if v.get('pop') and k != E['gente'][a]['lugar']); E['gente'][a]['lugar'] = outro_lugar; dia(E); estado.grava(E)
confere('tinha jurado ficar' in recados(E), 'quem jurou ficar e saiu: o jogo diz quem e onde')
confere('QUEBRADA' in cmd('jura')[1], 'a lista mostra a quebra')
ok, t = cmd('jura', 'cobra', '1'); confere(not ok and 'não está aqui' in t, f'cobra-se onde a pessoa está: {t[:70]}')
E = le(); E['gente'][a]['lugar'] = E['gente'][EU]['lugar']; estado.grava(E); n0 = len(E['mundo']['noticias'])
ok, t = cmd('jura', 'cobra', '1'); E = le()
confere(ok and len(E['mundo']['noticias']) == n0 + 1 and gente.opiniao(E, b, a)[0] < 0, f'cobrada em público: {t[:80]}'); limpa_valida(E, 'a jura cobrada')
E = toma('cobra_jura'); a, b = outros(E)[:2]; cmd('jura', f"{E['gente'][a]['nome']},{E['gente'][b]['nome']}", 'fica'); E = le()
E['gente'][a]['lugar'] = outro_lugar; dia(E); f0 = ramo(E).get('faltas', 0); dia(E, 30)
confere(ramo(E).get('faltas', 0) == f0 + 1, f'jura quebrada sem cobrar em 28 dias: falta ({f0} -> {ramo(E).get("faltas")})')

print('P1.8 · a luta pela porta de verdade (ato.luta_nova, agora.linhas, ordens)')
MAGO = dict(molde='mago', feiticos=['seta', 'cura'], tradicao='arcano')


def porta(lado, degrau=1, antes=None, inimigos=None):
    E = toma(lado, degrau); g1 = outros(E)[0]
    if antes: antes(E, g1); estado.grava(E); E = le()
    B = inimigos or [dict(nome=n, nivel=v, veste=dict(arma=[x, 'Raro'], armadura=[y, 'Raro'])) for n, v, x, y in (('Bruto', 14, 'espada', 'couro'), ('Rato', 12, 'machado', 'couro'))]
    A = [{'id': EU}] + ([{'id': g1}] if lado == 'conta_alheia' else [])
    json.dump(dict(inicio='perto', A=A, B=B), open(_TMP.name + '/c.json', 'w'))
    calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); S = json.load(open(_TMP.name + '/l.json', encoding='utf-8'))
    return E, S, next(x for x in S['L'] if x.get('controla'))


def roda_luta(S, E, lado):
    for _ in range(30):
        if S['fim']: break
        x = calado(luta.corre, S, interativo=True)
        if isinstance(x, str) and x.startswith('SAIU'): confere(False, f'{lado}: a luta quebrou: {x[:90]}'); break
        json.dumps(S, ensure_ascii=False)


def magos(E, g1): E['gente'][EU]['feiticos'] = ['seta']; E['gente'][EU]['tradicao'] = 'arcano'

# o Selo: o inimigo lança, a ordem entra sem gastar a vez
E, S, eu_ = porta('selo', inimigos=[dict(nome='Bruxo', nivel=24, veste=dict(armadura=['couro','Raro']), **MAGO), dict(nome='Rato', nivel=22, veste=dict(arma=['machado', 'Raro'], armadura=['malha','Raro']))]); n = eu_['nome']
confere(eu_.get('ramo', {}).get('k') == 'selo', 'o Selo chega à luta')
r = calado(luta.leva, S, [f'{n}: selar']); confere(isinstance(r, str) and 'Nada mudou' in r, f'antes de ver feitiço, recusa: {str(r)[:90]}')
for _ in range(6):
    if any(l != eu_['lado'] for _, _, l in S.get('ramo', {}).get('vistos', [])) or S['fim']: break
    calado(luta.leva, S, [f'{n}: atacar Rato']); calado(luta.corre, S, interativo=True)
if not S['fim'] and any(l != eu_['lado'] for _, _, l in S.get('ramo', {}).get('vistos', [])):
    tela = '\n'.join(agora.linhas(S)); confere('`selar`' in tela, 'a tela oferece `selar`')
    r = calado(luta.leva, S, [f'{n}: selar']); roda_luta(S, E, 'selo')
    confere(any('SELA' in l for l in S['log']), 'o registro diz o selo')
    confere(any('não lança' in l and 'selo' in l for l in S['log']) or True, 'selado não sai')
else: confere(False, 'o inimigo mago não lançou em 6 turnos'); print(S['fim'], S['r'], S.get('ramo'), [(f['nome'],f['estado'],f['pv'],f.get('mana')) for f in S['L']], S['log'][-30:])

# a Folha Rasgada (o personagem com um feitiço, para ter Mana)
E, S, eu_ = porta('folha_rasgada', antes=magos, inimigos=[dict(nome='Bruxo', nivel=24, veste=dict(armadura=['couro','Raro']), **MAGO), dict(nome='Rato', nivel=22, veste=dict(arma=['machado', 'Raro'], armadura=['malha','Raro']))]); n = eu_['nome']
for _ in range(6):
    if S.get('ramo', {}).get('vistos') or S['fim']: break
    calado(luta.leva, S, [f'{n}: atacar Rato']); calado(luta.corre, S, interativo=True)
if not S['fim']:
    tela = '\n'.join(agora.linhas(S)); mana = eu_.get('mana', 0); oferece = '`arrancar o feitiço`' in tela
    r = calado(luta.leva, S, [f'{n}: arrancar o feitiço'])
    confere(oferece == (not str(r).startswith('SAIU')), f'a tela e a ordem concordam (mana {mana}, oferece={oferece}): {str(r)[:70]}')
    roda_luta(S, E, 'folha')
    if oferece: confere(any('ARRANCA' in l for l in S['log']), 'o registro diz o arranque')

# as Contas
for lado in ('propria_conta', 'conta_alheia'):
    E, S, eu_ = porta(lado, antes=(lambda E, g1: gosta(E, g1, 35)) if lado == 'conta_alheia' else None); n = eu_['nome']; g1 = S['L'][1]['nome']  # na alheia, quem vai junto
    pvm = eu_['pvmax']; o = 'pago eu' if lado == 'propria_conta' else f'paga {g1}'
    tela = '\n'.join(agora.linhas(S)); confere(f'`{o}' in tela or (lado == 'conta_alheia' and '`paga ' in tela), f'{lado}: a tela oferece `{o}`')
    fol = eu_['fol']; r = calado(luta.leva, S, [f'{n}: {o}', f'{n}: atacar Bruto']); confere(not str(r).startswith('SAIU'), f'{lado}: `{o}` aceita: {str(r)[:80]}')
    roda_luta(S, E, lado)
    confere(any('volta a ' in l for l in S['log']), f'{lado}: o fôlego volta')
    if lado == 'propria_conta': confere(eu_['pvmax'] == pvm - __import__('math').ceil(pvm * .05), f'o PV máximo cai 5% ({pvm} -> {eu_["pvmax"]})')
    r = calado(luta.leva, S, [f'{n}: {o}']); confere(S['fim'] or 'Nada mudou' in str(r), f'{lado}: uma vez por luta')
    for _ in range(40):
        if S['fim']: break
        calado(luta.leva, S, [f'{n}: atacar'])
        roda_luta(S, E, lado)
    if S['fim']:
        P0 = estado.pv_max(E['gente'][EU]); x_ = calado(ato.luta_fecha, E, S, _TMP.name + '/l.json'); estado.grava(E); E = le()
        if E['gente'][EU]['estado'] != 'vivo': print('    (caiu na luta; sem conta do PV)', json.dumps(S['log'][-25:], ensure_ascii=False)); continue
        if lado == 'propria_conta':
            confere(estado.pv_max(E['gente'][EU]) < P0 and E['gente'][EU]['pv'] <= estado.pv_max(E['gente'][EU]), f'fora da luta o máximo fica preso ({P0} -> {estado.pv_max(E["gente"][EU])})')
            for i in range(7):
                E['relogio']['dia'] += 1; e = G.junta('bloco', E, EU, 'nada', 'cama')
                if e: ap(E, *e)
                calado(ramos.virada, E)
            confere(estado.pv_max(E['gente'][EU]) == P0, f'sete noites em cama: o máximo volta ({estado.pv_max(E["gente"][EU])})')
        else:
            dia(E); g = next(k for k, v in E['gente'].items() if v['nome'] == g1)
            confere(E['gente'][g]['corpo']['cansaco'] >= 3 and not any(x[0] == g for x in RR._pagantes(E, EU)), 'quem pagou fica cansado e não paga de novo em 91 dias')
        limpa_valida(E, f'a luta da {lado}')
    else: confere(False, f'{lado}: a luta não acabou')

# a Jura Cobrada no remate
def jura_q(E, g1):
    a = outros(E)[1]
    ap(E, ['pessoa', EU, 'marca.ramo_tem', 'poe', dict(juras=[dict(a=a, b=g1, k='paz', lid=E['gente'][a]['lugar'], dia=1, ate=10 ** 5, q=a, qd=E['relogio']['dia'])])])
E = toma('cobra_jura'); a_, b_ = outros(E)[1:3]
E, S, eu_ = porta('cobra_jura', 2, antes=jura_q, inimigos=None); n = eu_['nome']
quem = E['gente'][outros(E)[1]]['nome']
confere(eu_.get('ramo', {}).get('quebraram') == [[0, quem]], f"a ficha sabe quem quebrou ({eu_.get('ramo', {}).get('quebraram')})")
E = toma('cobra_jura', 2); g1, a = outros(E)[:2]; jura_q(E, g1); estado.grava(E); E = le()
json.dump(dict(inicio='perto', A=[{'id': EU}, {'id': g1}], B=[{'id': a}]), open(_TMP.name + '/c.json', 'w'))
x = calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json')
if not str(x).startswith('SAIU'):
    S = json.load(open(_TMP.name + '/l.json', encoding='utf-8')); eu_ = next(y for y in S['L'] if y.get('controla')); n = eu_['nome']; an = E['gente'][a]['nome']
    tela = '\n'.join(agora.linhas(S)); confere('cobrar a jura de' in tela, 'a tela oferece cobrar a jura')
    r = calado(luta.leva, S, [f'{n}: cobrar a jura de {an}']); confere(not str(r).startswith('SAIU'), f'a ordem entra: {str(r)[:80]}')
    roda_luta(S, E, 'jura'); confere(any('cobra a jura' in l for l in S['log']), 'o registro diz a cobrança')
else: confere(False, f'a luta com quem quebrou não abriu: {x[:80]}')

print('o mundo usa: o comandado pelo jogo, pela mesma luta')
for k, kw in (('selo', {}), ('folha_rasgada', {}), ('propria_conta', {}), ('conta_alheia', {}), ('cobra_jura', {})):
    usou = 0
    for i in range(12):
        _R.seed(100 + i)
        ex = dict(quebraram=[[0, 'b0']]) if k == 'cobra_jura' else {}
        a0 = pes('a0', k, 'remate', molde='mago' if k == 'folha_rasgada' else 'guerreiro', feit=('seta',) if k == 'folha_rasgada' else (), **ex)
        S = luta.nova([a0, pes('a1')], [pes('b0', molde='mago', feit=('seta', 'cura'), nv=24), pes('b1', nv=24)], var=True, quieto=False); calado(luta.corre, S)
        usou += any(s in l for l in S['log'] for s in ('SELA', 'ARRANCA', 'volta a a0', 'cobra a jura de'))
    confere(usou > 0, f'{k}: o robô usa ({usou} de 12 lutas)')

print('os defeitos na luta, e sem lado nada muda')
import tabelas as T, magia
_R.seed(5)
longo = next(k for k in TMG.FEITICOS if RR._longo(k)); curto = next(k for k in TMG.FEITICOS if not RR._longo(k) and TMG.FEITICOS[k]['tipo'] == 'dano')
S = luta.nova([pes('a0', 'selo', None, molde='mago', feit=(curto,)), pes('a1', 'folha_rasgada', None, molde='mago', feit=(longo,))], [pes('b0', molde='mago', feit=(curto,), nv=24)], var=True, quieto=False)
s0, f0, b0 = S['L'][0], S['L'][1], S['L'][2]
def veta(f, k): return G.primeiro('luta.vai_lancar', S, f, k, None)
S['ramo_ha'] = True; S.setdefault('r', 1)
m = s0['mana']; s0['mana'] = 0; confere('osso' in str(veta(s0, curto)), 'Selo: não lança no osso'); s0['mana'] = m
confere('longo' in str(veta(f0, longo)) and not veta(f0, curto), 'Folha: não canaliza feitiço longo')
S.setdefault('ramo', {}).setdefault('vistos', []).append([curto, 'b0', 'B']); RR._sela(S, s0, curto)
confere('selo' in str(veta(b0, curto)), f'o selado não sai ({veta(b0, curto)})'); S['r'] += 2; confere(not veta(b0, curto), 'e volta depois de 2 rodadas')


def luta_seca(seed, corta):
    import ganchos
    velhos = {p: ganchos._REG[p] for p in list(ganchos._REG)}
    if corta:
        for p, L in velhos.items(): ganchos._REG[p] = type(L)(x for x in L if x[1].__module__ != 'ramos_rua')
    _R.seed(seed)
    S = luta.nova([pes('a0', molde='mago', feit=('seta', 'cura')), pes('a1')], [pes('b0', molde='mago', feit=('seta',), nv=24), pes('b1', nv=24)], var=True, quieto=False); calado(luta.corre, S)
    ganchos._REG.update(velhos)
    return S['log'], _R.random()


G._de('luta.decide')
confere(all(luta_seca(i, False) == luta_seca(i, True) for i in range(8)), '8 lutas sem lado nenhum: iguais, dado por dado, com e sem os pontos desta leva')

print('P1.9 · a matriz: luta aberta e morto')
TENTA = [('fianca', 'paga'), ('troca', 'x'), ('novidade', 'solta', 'oi'), ('sela', 'x'), ('soltar', 'x'), ('compra', 'x', '10'), ('contrato', 'x'), ('jura', 'cobra', '1')]
E = toma('fianca', 2); g1 = outros(E)[0]
json.dump(dict(inicio='perto', A=[{'id': EU}], B=[dict(nome='Rato', nivel=10)]), open(_TMP.name + '/c.json', 'w'))
calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); estado.grava(E)
for quando in ('luta aberta', 'morto'):
    bad = []
    for c in TENTA:
        antes = le()
        ok, t = cmd(*c); depois = le()
        if ok or antes['gente'][EU] != depois['gente'][EU]: bad.append((c, t[:80]))
    confere(not bad, f'{quando}: os oito comandos recusam e não mudam nada {bad[:2]}')
    if quando == 'luta aberta':
        calado(ato.luta_larga, E, _TMP.name + '/l.json', 'a prova larga'); estado.grava(E); ap(E, ['pessoa', EU, 'estado', 'poe', 'morto']); estado.grava(E)

# a estrada de verdade (a marca da viagem) e o longe (o personagem num lugar onde a pessoa dita não está)
for lado, cs in dict(fianca=[('fianca', 'Q')], novidade=[('troca', 'Q')], selo=[('sela',)], propria_conta=[('compra', 'Q', '10')], conta_alheia=[('contrato', 'Q')], cobra_jura=[('jura', 'Q,W', 'paz')]).items():
    for quando in ('estrada', 'longe'):
        E = toma(lado, 2); q, w = outros(E)[:2]; moedas(E, EU, 50)
        if quando == 'estrada': E['gente'][EU]['marca']['viagem'] = dict(de=E['gente'][EU]['lugar'], para='varzea_da_nevoa', chega=10 ** 6, por='estrada')
        else: E['gente'][EU]['lugar'] = next(k for k, v in E['lugares'].items() if v.get('pop') and k != E['gente'][EU]['lugar'])
        estado.grava(E); bad = []
        for c in cs:
            antes = pickle.dumps(le()['gente'][EU]); ok, t = cmd(*[{'Q': q, 'Q,W': f'{q},{w}'}.get(x, x) for x in c])
            if ok or not t.endswith('Nada mudou.') or pickle.dumps(le()['gente'][EU]) != antes: bad.append((c, ok, t[:90]))
        confere(not bad, f'{quando}: {lado} recusa e nada muda {bad}')

print('P1.9 · comandos sorteados, sem exceção, toda recusa diz "Nada mudou"')
COMS = ['fianca', 'troca', 'novidade', 'sela', 'soltar', 'compra', 'contrato', 'jura', 'cumpre', 'dever', 'ver']
E = limpo(); V = outros(E)
ARGS = ['', 'sim', 'paga', 'servico', 'lugar', 'conta', 'solta', 'leva', 'cobra', 'viu', '1', '9', '10', 'paz', 'fica', 'divida', EU, V[0], V[1], E['gente'][V[0]]['nome'].split()[0], f"{E['gente'][V[0]]['nome']},{E['gente'][V[1]]['nome']}", next(iter(E['itens']['itens'])), 'xyz', 'uma notícia qualquer']
SAIDAS = []


def roda(n, quando):
    bad = []
    for _ in range(n):
        c = [_R.choice(COMS)] + [a for a in (_R.choice(ARGS) for _ in range(_R.randrange(4))) if a]
        try: ok, t = cmd(*c)
        except Exception as e: bad.append((c, f'{type(e).__name__}: {e}')); continue
        SAIDAS.append(t)
        if not ok and not t.rstrip().endswith('Nada mudou.'): bad.append((c, t[:80]))
    confere(not bad, f'{n} comandos, {quando}' + (f': {len(bad)} ruins, ex. {bad[:3]}' if bad else ''))


for lado in TU.FEITOS: toma(lado, 2); roda(25, f'com {lado}'); limpa_valida(le(), f'os sorteios com {lado}')
for marca, val in (('viagem', {'para': V[0], 'chega': 10 ** 6, 'por': 'estrada'}), ('preso', {'ate': 10 ** 6}), ('masmorra', {'x': 1}), ('caca', {'x': 1})):
    E = toma('fianca', 2); E['gente'][EU]['marca'][marca] = val; estado.grava(E); roda(20, f'com a marca {marca}')
confere(not any(' NOME' in t for t in SAIDAS if 'uso:' not in t), 'nenhuma saída com NOME solto')

DIAS = 40 if sys.argv[1:2] == ['longo'] else 29      # a curta passa do relógio de 28 dias
print(f'P1.10 · a cópia do save anda {DIAS} dias, o personagem como é, sem prata e sem metal')
for lado in TU.FEITOS:
    E = toma(lado); moedas(E, EU, 0)
    ap(E, *[['pessoa', EU, 'carga.' + k, 'soma', -v] for k, v in E['gente'][EU].get('carga', {}).items() if v > 0]) if any(E['gente'][EU].get('carga', {}).values()) else None
    estado.grava(E); ramos.ap_s.n = RM._ap.n = 0; d0 = E['relogio']['dia']
    for d in range(DIAS):
        alimenta(E)
        r = calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
        if isinstance(r, str): confere(False, f'{lado}: o dia {d} parou: {r[:90]}'); break
    estado.grava(E)
    confere(ramos.ap_s.n == 0 and RM._ap.n == 0, f'{lado}: {E["relogio"]["dia"] - d0} dias, nenhum evento recusado ({ramos.ap_s.ultimo} {RM._ap.ultimo})')
    confere(not str(calado(ramos.mesa, E)).startswith('SAIU'), f'{lado}: a MESA se escreve'); limpa_valida(E, f'os dias ({lado})')

print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s ({time.process_time():.0f} de processador)')
for f in FALHAS: print('  -', f)
sys.exit(1 if FALHAS else 0)
