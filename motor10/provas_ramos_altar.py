#!/usr/bin/env python3
"""provas_ramos_altar.py — a área 10, terceira leva: chave (Chave de Casa, sem Telhado) e altar (Altar, Adro), numa CÓPIA do save (o save não é tocado).
Uso: python3 provas_ramos_altar.py            (a prova curta)
     python3 provas_ramos_altar.py forca [N]  (o ganho do Adro, N lutas por célula)
     python3 provas_ramos_altar.py valor      (um ano de prata de cada lado da chave)"""
import contextlib, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_R = random.Random(11); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
FALHAS = []; T0 = time.time(); MODO = sys.argv[1] if len(sys.argv) > 1 else ''


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


def acaba():
    print(f'\n{len(FALHAS)} falha(s) em {time.time() - T0:.0f} s ({time.process_time():.0f} de processador)')
    for f in FALHAS: print('  -', f)
    sys.exit(1 if FALHAS else 0)


import luta, pessoas, ganchos as G, ramos, tabelas_ramos as TR, ramos_mundo as RM, ramos_altar as RA, tabelas_ramos_altar as TA
G.carrega(); G.registra_banco()


def pes(n, k=None, fundo=None, nv=20, cat=2, **mais):
    p = pessoas.veste(pessoas.padrao(n, nv, molde='guerreiro'), arma=('espada', cat), armadura=('malha', cat))
    if k: p['ramo'] = dict(k=k, fundo=fundo, usos={}, par2=None); p['da_var'] = ['ramo']
    return p


def grupo(pre, n, k=None, fundo=None): return [pes(f'{pre}{i}', k if i == 0 else None, fundo) for i in range(n)]


def ganho(na, nb, N, fundo=None):
    def um(com):
        _R.seed(5); return luta.duelos(lambda: grupo('a', na, 'adro' if com else None, fundo), lambda: grupo('b', nb), N, var=True)[0]
    return um(True) - um(False)


if MODO == 'forca':
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 1500; e = 100 / N ** .5
    print(f'o Adro: ganho em pontos, {N} lutas por célula (erro ±{int(e) + 1})')
    for na, nb in ((1, 1), (2, 2), (3, 3), (2, 3), (3, 2)):
        f, r = ganho(na, nb, N), ganho(na, nb, N, 'remate'); confere(f <= 5 + e and r <= 7 + e, f'{na}x{nb}: Firmada {f:+.1f} · remate {r:+.1f}')
    c0 = RA._colados; RA._colados = lambda S, x: []      # a resposta do desenho: separar os corpos
    g = ganho(3, 3, N, 'remate'); RA._colados = c0; confere(abs(g) < 1, f'com a resposta (os corpos separados), 3x3, remate: {g:+.1f}'); acaba()

# ---------- a cópia do save ----------
_TMP = tempfile.TemporaryDirectory(prefix='provas_altar_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
import estado, ato, agora, etapa_variedade, gente, alma, caixa, manha, sombra, magia_mundo, tabelas_mundo as TMU, tabelas_sombra as TS
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
__import__('leitura').linhas = lambda S, *a: agora.linhas(S)      # a prova lê o agora.linhas: o ensaio de cada ordem, da outra tela, só custa tempo
__import__('caminho').partido = lambda *a, **k: ([.5, .5], .5, True)      # e as lutas de ensaio do rival não são desta área
if os.path.abspath(estado.pasta()) != os.path.abspath(PASTA): sys.exit('a prova não está na cópia: parei.')
E = calado(estado.carrega); V_ANTES = set(estado.valida(E))
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos'))
EU = estado.eu(E); CASA = E['gente'][EU]['lugar']; estado.grava(E); BYTES = pickle.dumps(estado.carrega())
CLASSE = dict(chave_casa='esgueiro', sem_telhado='esgueiro', altar='benzedor', adro='benzedor')
PASSADO = dict(manha_para={'x': 2}, furto_justo=1, bencao_ali={CASA: 5}, bencao_na_rua=3)


def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def limpo(): E = pickle.loads(BYTES); estado.da_etapa_registra(E); estado.grava(E); return E
def le(): return calado(estado.carrega)
def cmd(*c, de=ramos):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): de.comando(list(c))
        return True, b.getvalue().strip()
    except SystemExit as e: return False, str(e.code)
def classe(E, lado, degrau=1):
    for ef in (['deixa', None], ['toma', {'chave': CLASSE[lado], 'via': 'mestre'}], ['degrau', 1]): ap(E, ['pessoa', EU, 'classe', *ef])


def toma(lado, degrau=1, oficina=False):
    E = limpo(); classe(E, lado); ap(E, ['pessoa', EU, 'marca.ramo_conta', 'poe', PASSADO])
    if not oficina: E['gente'][EU]['marca'].pop('oficina_propria', None)
    estado.grava(E); ok, t = cmd('escolhe', lado, 'sim')
    if not ok: confere(False, f'escolhe {lado}: {t}')
    if degrau == 2:
        E = le(); ap(E, ['pessoa', EU, 'classe', 'degrau', 2]); estado.grava(E); ok, t = cmd('plena', 'remate', 'sim')
        if not ok: confere(False, f'plena {lado}: {t}')
    return le()


def outros(E): return [k for k in RA._gente(E, E['gente'][EU]['lugar'])]
def prata(E): return sum(g.get('moedas', 0) for g in E['gente'].values())
def moedas(E, k, n): ap(E, ['pessoa', k, 'moedas', 'soma', n - E['gente'][k].get('moedas', 0)])
def ramo(E): return E['gente'][EU]['marca'].get('ramo') or {}
def recados(E): return ' | '.join(x[1] for x in (E['mundo']['oculto'].get('ramos/recado') or []))
def valida(E, q): v = [x for x in estado.valida(E) if x not in V_ANTES]; confere(not v, f'estado.valida igual depois de {q}' + (f': {v[:2]}' if v else ''))
def dia(E, n=1):
    for _ in range(n): E['relogio']['dia'] += 1; calado(ramos.virada, E)
    return E
def passa(ok, t, o_que, tem=''): confere(ok and tem in t, f'{o_que}: {t[:130]}')
def nega(ok, t, o_que, tem=''): confere(not ok and 'Nada mudou' in t and tem in t, f'{o_que}, recusa: {t[:120]}')
def hora(E, b=3): E['relogio']['bloco'] = b
def preso(E, n=30): ap(E, sombra._poe(EU, 'preso', dict(onde=E['gente'][EU]['lugar'], vitima=outros(E)[0], multa=n, dia=E['relogio']['dia'])))
def ate_dever(E, lado, n=45):
    for _ in range(n):
        if (ramo(E).get('dev') or {}).get('lado') == lado: break
        dia(E)
    return E


if MODO == 'valor':
    # a chave: 13 ordens por ano, a paga do dono. O sem Telhado: 6 anúncios por ano; a mão tem a chance média dos ricos do lugar (com o -2), metade se dá; quem é pego paga a multa
    E = toma('sem_telhado'); ric = [v for v in outros(E) if E['gente'][v]['moedas'] >= TA.ANUNCIO_DE]; res = []
    for g in (2, 3, 4, 5, 6):
        E['gente'][EU]['treino'] = dict(E['gente'][EU].get('treino') or {}, manha=0); manha.grau = lambda p, g=g: g; L = []
        E['gente'][EU]['marca']['ramo'].setdefault('usos', {})['an'] = dict(q=ric[0], d=E['relogio']['dia'], lid=CASA)
        for v in ric:
            a, b = sombra.chance_furto(E, EU, v); gorda = E['gente'][v]['moedas'] >= TS.FURTO_GORDA[0]; m = sum(max(1, sombra._leva(E, EU, d, gorda)) for d in range(1, 7)) / 6; L.append(1 - (1 - a) ** 2 if b < .05 else a); L[-1] *= m / 2
        L.sort(); res.append(6.5 * sum(L[-5:]) / 5); print(f'  manha grau {g}: sem Telhado, {res[-1]:.0f} de prata por ano (os 5 melhores alvos)')
    c = 13 * TA.ORDEM_PAGA; m = sum(res) / len(res); print(f'  Chave de Casa: {c} por ano · média do sem Telhado (manha 2 a 6): {m:.0f}'); confere(abs(c - m) / max(c, m) < .15, f'diferença {abs(c - m) / max(c, m):.0%} (pede menos de 15%)'); acaba()

print('1 · a pergunta')
confere(all(k in TR.FEITOS and k in TR.TELA for k in TA.FEITOS) and all(p in TR.PARES_FEITOS for p in ('chave', 'altar')), 'chave e altar ligados, os dois lados de cada')
for lado in TA.FEITOS:
    E = limpo(); classe(E, lado); estado.grava(E); ok, t = cmd('ver'); ok2, t2 = cmd('escolhe', lado, 'sim')
    confere(ok and f'escolhe {lado}' in t and not ok2 and 'Nada mudou' in t2, f'{lado}: a classe {CLASSE[lado]} mostra a pergunta; sem o passado não entra ({t2[:70]})')
# o passado se faz jogando: o recado, o furto, a bênção
E = limpo(); classe(E, 'adro'); hora(E); V = outros(E); estado.grava(E); moedas(E, V[0], 60)
for v in V: E['gente'][v]['moedas'] = max(E['gente'][v]['moedas'], 30)
c = lambda E: E['gente'][EU]['marca'].get('ramo_conta') or {}
r = calado(sombra.recado, E, EU); confere(not str(r).startswith('SAIU') and (c(E).get('manha_para') or '1 em' in str(r)), f"o recado conta para quem pagou: {c(E).get('manha_para')} ({str(r)[:60]})")
rico = next(v for v in V if E['gente'][v].get('papel') in TA.DONO); ap(E, sombra._alerta_ef(E, EU, CASA, 1, rico, 4)); dia(E); confere(c(E).get('furto_justo') == 1, 'furto de quem manda conta')
ap(E, *RA.benzeu(E, EU, CASA)); ap(E, *RA.benzeu(E, EU, next(l for l in E['lugares'] if not RA._santo(E, l)))); confere(c(E).get('bencao_ali') == {CASA: 1} and c(E).get('bencao_na_rua') == 1, f'bênção no santuário e na rua contam')
import inspect; confere('benzeu' in inspect.getsource(magia_mundo.lancar) and "ramos_altar').benzeu" in open('catalogo.py', encoding='utf-8').read(), 'a magia e o Benzimento chamam a conta')

print('2 · a Chave de Casa')
E = toma('chave_casa'); hora(E); V = outros(E); dono = max((v for v in V if E['gente'][v]['papel'] in TA.DONO), key=lambda v: E['gente'][v]['moedas']); pobre = next(v for v in V if E['gente'][v]['moedas'] < E['gente'][dono]['moedas'] and alma.de(E, v).get('segredo')); estado.grava(E)
nega(*cmd('entra', pobre), 'sem dono', 'dono'); nega(*cmd('dono', next(v for v in V if E['gente'][v]['papel'] not in TA.DONO)), 'quem não pode ser dono')
passa(*cmd('dono', dono), 'toma dono', 'chave'); nega(*cmd('dono', dono), 'dois donos')
n0 = len(alma.pistas(le(), EU, pobre)); passa(*cmd('entra', pobre), 'entra'); confere(len(alma.pistas(le(), EU, pobre)) == n0 + 1, 'e aprende um sinal'); nega(*cmd('entra', pobre), 'outra vez', '14 dias')
confere('Chave de Casa' in str(calado(sombra.comando, ['furtar', pobre], {})) or 'Chave de Casa' in str(calado(sombra.furta, le(), EU, pobre)), 'furtar por conta própria não sai, e a recusa diz por quê')
E = le(); ap(E, *gente.lembra(E, dono, EU, 'prova', 4)); preso(E); estado.grava(E); confere(bool(sombra.tranca(E)), 'a guarda o segura'); nega(*cmd('entra', pobre), 'preso não entra')
passa(*cmd('dono', 'solta'), 'o dono o solta', 'larga'); confere(not sombra.tranca(le()), 'e a tranca sai'); E = le(); preso(E); estado.grava(E); nega(*cmd('dono', 'solta'), 'de novo no mês', '28 dias'); E = le(); ap(E, sombra._poe(EU, 'preso', None)); estado.grava(E)
E = le(); copia = pickle.dumps(E); E['gente'][EU]['marca']['ramo']['usos'].pop('soltou'); ap(E, ['pessoa', EU, 'marca.detido', 'poe', dict(r='r_belogar', g=1, onde=CASA, desde=E['relogio']['dia'], ate=E['relogio']['dia'] + 3)]); estado.grava(E); passa(*cmd('dono', 'solta'), 'a detenção leve também', 'larga'); confere(not le()['gente'][EU]['marca'].get('detido'), 'e a detenção sai')
E = le(); E['gente'][EU]['marca']['ramo']['usos'].pop('soltou'); ap(E, ['pessoa', EU, 'marca.detido', 'poe', dict(r='r_belogar', g=2, onde=CASA, viu=[], desde=E['relogio']['dia'], ate=E['relogio']['dia'] + 30)]); estado.grava(E); nega(*cmd('dono', 'solta'), 'da cela de verdade, não'); E = pickle.loads(copia); estado.grava(E)
passa(*cmd('pouso'), 'cama do dono', 'cama'); import porta; confere(bool(porta.lar(le(), EU)), 'e o jogo lê a cama')
E = ate_dever(le(), 'chave_casa'); d = ramo(E).get('dev') or {}; confere(d.get('quem') == dono, f"a ordem chega pela caixa: {E['mundo']['oculto'].get(f'ramos/ordem/{EU}')}")
ab = [x for _, x in caixa.abertos(E) if 'ramos.py ordem' in str(x['opcoes'])]; confere(bool(ab) and len(ab[0]['opcoes']) >= 2, 'o pedido diz o comando certo')
o = E['mundo']['oculto'][f'ramos/ordem/{EU}']; o['alvo'] = pobre; moedas(E, pobre, 8); estado.grava(E); tot = prata(E); op0 = gente.opiniao(E, pobre, EU)[0]; meu = E['gente'][EU]['moedas']
p0 = ramos._passa; ramos._passa = lambda E, eu, n, *a, **k: n; passa(*cmd('ordem'), 'cumpre a ordem ruim', 'cumprido'); ramos._passa = p0; E = le(); confere(prata(E) == tot and E['gente'][EU]['moedas'] == meu + TA.ORDEM_PAGA and gente.opiniao(E, pobre, EU)[0] == op0 - 3 and not ramo(E).get('dev'), f"a prata só muda de mão, o cobrado pensa pior, o dever fecha ({tot}->{prata(E)}, {meu}->{E['gente'][EU]['moedas']}, {op0}->{gente.opiniao(E, pobre, EU)[0]}, {ramo(E).get('dev')})")
E = ate_dever(E, 'chave_casa'); f0 = ramo(E).get('faltas', 0); dia(E, 9); confere(ramo(E).get('faltas', 0) == f0 + 1, 'ordem deixada passar é falta')
E['gente'][dono]['papel'] = 'lavrador'; op0 = {v: gente.opiniao(E, v, EU)[0] for v in outros(E)}; dia(E); confere(not ramo(E).get('alvo') and 'a chave caiu' in recados(E) and sum(gente.opiniao(E, v, EU)[0] < x for v, x in op0.items()) == 3, f'defeito: caiu o dono, caiu a chave, e três lembram'); estado.grava(E); nega(*cmd('dono', rico), 'outro dono logo')
E = toma('chave_casa'); ap(E, *gente.lembra(E, dono, EU, 'prova', 1)); estado.grava(E); cmd('dono', dono); E = le(); ef, t = RM._resposta(E, EU, 'chave_casa', pobre); ap(E, *ef); dia(E); confere('conta' in t and not ramo(E).get('alvo'), f'resposta: a conta mostrada ao dono derruba a chave: {t[:80]}')
E = toma('chave_casa'); cmd('dono', dono); passa(*cmd('dono', 'larga'), 'largar é falta', 'falta'); confere(ramo(le()).get('faltas') == 1, 'e a falta se grava')
E = toma('chave_casa', 2); cmd('dono', dono); passa(*cmd('dono', 'segredo'), 'remate: o segredo', E['gente'][dono]['nome']); passa(*cmd('dono', 'larga'), 'remate: larga uma vez', 'sem falta'); confere(not ramo(le()).get('faltas'), 'sem falta gravada'); valida(le(), 'a chave')

print('3 · o sem Telhado')
E = toma('sem_telhado', oficina=True); E['gente'][EU]['marca']['oficina_propria'] = CASA; estado.grava(E); nega(*cmd('anuncia', rico), 'com oficina sua, dorme', 'oficina')
def rouba(E, q, n=7): ap(E, ['pessoa', q, 'moedas', 'soma', -n], ['pessoa', EU, 'moedas', 'soma', n], sombra._alerta_ef(E, EU, CASA, 1, q, n)); estado.grava(E)
E = toma('sem_telhado'); hora(E); ap(E, ['pessoa', rico, 'moedas', 'soma', 100]); pob = min((v for v in outros(E) if v != rico), key=lambda v: E['gente'][v]['moedas']); estado.grava(E); a0 = sombra.chance_furto(E, EU, rico)[0]
nega(*cmd('anuncia', pob), 'anunciar contra pobre'); nega(*cmd('pouso'), 'sem o furto dito, sem cama'); passa(*cmd('anuncia', rico), 'anuncia', 'até o Dia'); E = le(); confere(sombra.chance_furto(E, EU, rico)[0] < a0, f'o aviso pesa na chance que a mesa mostra ({a0:.0%} -> {sombra.chance_furto(E, EU, rico)[0]:.0%})'); nega(*cmd('anuncia', rico), 'de novo', '56 dias')
ok = False
for i in range(40):      # o furto de verdade, pelo comando da manha
    ap(E := le(), sombra._poe(EU, 'tentou', {}), sombra._poe(EU, 'preso', None)); hora(E); estado.grava(E); r = str(calado(sombra.furta, E, EU, rico))
    if 'entra e sai' in r: estado.grava(E); ok = True; break
confere(ok, f'o furto sai pelo manha.py: {r[:60]}')
passa(*cmd('pouso'), 'o povo dá cama', 'cama'); E = le(); t = ramo(E)['usos']['tirou']; confere(t['n'] > 0 and t['q'] == rico, f'a conta do que tirou: {t}'); preso(E); estado.grava(E); passa(*cmd('some'), 'o povo o esconde', 'perde você'); confere(not sombra.tranca(le()), 'e a guarda larga')
E = le(); tot = prata(E); nega(*cmd('da', rico), 'dar a quem se tirou'); _R.seed(1)
while True:
    st = _R.getstate()
    if _R.randrange(TA.ACHADO) != 0: _R.setstate(st); break
passa(*cmd('da', pob), 'dá metade', 'recebe'); confere(prata(le()) == tot, 'a prata só muda de mão'); nega(*cmd('da', pob), 'dar duas vezes')
E = toma('sem_telhado'); cmd('anuncia', rico); rouba(E := le(), rico, 8); E = ate_dever(E, 'sem_telhado'); confere((ramo(E).get('dev') or {}).get('lado') == 'sem_telhado', 'o dever vem de ter tirado'); estado.grava(E); v0 = E['gente'][rico]['moedas']; op0 = gente.opiniao(E, pob, EU)[0]; dado0 = RA._dado; RA._dado = lambda n: 1
passa(*cmd('da', pob), 'defeito: acham', 'acham'); RA._dado = dado0; E = le(); confere(E['gente'][rico]['moedas'] == v0 + 4 and gente.opiniao(E, pob, EU)[0] == op0 - 3 and not ramo(E).get('dev'), f"a prata volta ao dono, quem recebeu pensa pior, o dever conta ({v0}->{E['gente'][rico]['moedas']}, {gente.opiniao(E, pob, EU)[0]}, {ramo(E).get('dev')})")
E = toma('sem_telhado'); moedas(E, EU, 100); estado.grava(E); tot = prata(E); dia(E); confere(E['gente'][EU]['moedas'] == TA.TETO and prata(E) == tot and 'ficam na porta' in recados(E), f"o que passa de {TA.TETO} fica na primeira porta")
E = toma('sem_telhado', 2); cmd('anuncia', rico); rouba(E := le(), rico, 6); passa(*cmd('verdade', 'quer'), 'remate: a verdade', 'devolve'); confere(alma.sabe_parte(le(), EU, rico, 'quer'), 'e o caderno guarda'); ef, t = RM._resposta(le(), EU, 'sem_telhado', rico); confere(bool(ef), f'resposta: {t[:80]}'); valida(le(), 'o sem Telhado')

print('4 · o Altar')
E = toma('altar'); hora(E); alvo = next(v for v in outros(E) if alma.de(E, v).get('segredo')); nega(*cmd('interdita', alvo), 'sem fato', 'fato')
E = le(); ap(E, *alma._pagina(E, EU, alvo, 'esconde')); estado.grava(E); passa(*cmd('interdita', alvo), 'interdita', 'até o Dia'); E = le()
confere(any(n == TA.INTER_FALA for n, _ in G.junta('fala.conta', E, EU, alvo, 'medio', None)) and estado.lutador(E, alvo).get('interdito') and RA._fixo(dict(L=[]), dict(interdito=True, lado=0, nome='x'), 'coragem') == TA.INTER_CORAGEM and RA._fixo(dict(L=[dict(asilo=True, lado=1)]), dict(lado=0), 'coragem') == TA.ASILO_CORAGEM, 'a fala soma 6, e a luta lê a coragem')
cura = next(k for k in outros(E) if E['gente'][k].get('papel') in TA.SERVEM and k != alvo); confere('não lhe serve' in str(calado(magia_mundo.preco_servico, E, alvo, cura, 5)), 'quem cura e reza não serve o interdito')
nega(*cmd('interdita', rico), 'outro no prazo', '56 dias'); passa(*cmd('retrata', alvo), 'retrata', 'acaba'); confere(not RA.interdito(le(), alvo), 'e acaba')
E = toma('altar'); ap(E, *alma._pista(E, EU, alvo, 'sinal')); estado.grava(E); RA._dado = lambda n: 1; passa(*cmd('interdita', alvo), 'defeito: o fato falso', 'O interdito é você'); RA._dado = dado0; E = le(); confere('não lhe serve' in str(calado(magia_mundo.preco_servico, E, EU, cura, 5)), 'e ninguém do santuário o serve'); dia(E, 29); confere(not RA.interdito(E, EU), 'em 28 dias passa')
E = toma('altar'); ap(E, *alma._pagina(E, EU, alvo, 'esconde')); estado.grava(E); cmd('interdita', alvo); E = le(); ef, t = RM._resposta(E, EU, 'altar', rico); ap(E, *ef); confere(not RA.interdito(E, alvo), f'resposta: {t[:80]}')
E = ate_dever(toma('altar'), 'altar', 75); confere((ramo(E).get('dev') or {}).get('lado') == 'altar', 'a ordem do templo chega'); E['gente'][ramo(E)['dev']['quem']]['lugar'] = CASA; estado.grava(E); passa(*cmd('ordem'), 'e se cumpre', 'cumprido')
E = toma('altar', 2); preso(E); estado.grava(E); passa(*cmd('asilo'), 'remate: o asilo', 'até o Dia'); E = le(); confere(not sombra.tranca(E) and estado.lutador(E, EU).get('asilo'), 'a guarda espera, e a luta sabe'); dia(E, 8); confere(bool(sombra.tranca(E)), 'passado o prazo, ela o segura')
it0 = RA._proibida; RA._proibida = lambda E, p: {'nome': 'a lâmina'}; E = toma('altar'); nega(*cmd('interdita', alvo), 'peça que o templo proíbe: dorme', 'proíbe'); RA._proibida = it0; valida(le(), 'o Altar')

print('5 · o Adro')
E = toma('adro'); q = outros(E)[0]; ap(E, ['pessoa', q, 'cansaco', 'soma', 5]); estado.grava(E); soma = lambda E: sum(RA._cansaco(E, k) for k in outros(E) + [EU]); s0 = soma(E); passa(*cmd('reparte', q), 'reparte o cansaço', 'de 5'); confere(soma(le()) == s0 and RA._cansaco(le(), q) < 3, 'nada some, só se divide'); nega(*cmd('reparte', q), 'de novo', '7 dias')
confere('não pega' in str(RA.nao_pega(E, EU, CASA)) and not RA.nao_pega(E, EU, next(l for l in E['lugares'] if not RA._santo(E, l))) and not RA.nao_pega(E, q, CASA), 'bênção de santuário não pega nele; fora, pega')
moedas(E, q, 60); E['gente'][EU]['moedas'] = 0
for _ in range(40):
    if any('bênção' in x['pede'] for _, x in caixa.abertos(E)): break
    dia(E)
xid = next((k for k, x in caixa.abertos(E) if 'bênção' in x['pede']), None); confere(bool(xid), 'alguém oferece prata por bênção')
if xid: tot = prata(E); caixa.responde(E, xid, 'a'); dia(E); confere(prata(E) == tot and ramo(E).get('faltas') == 1, 'aceitar é falta; a prata sai da bolsa de quem pediu')
E = toma('adro', 2); preso(E); estado.grava(E); gd = [k for k in outros(E) if E['gente'][k].get('papel') in ('guarda', 'capitão')]; op0 = {k: gente.opiniao(E, k, EU)[0] for k in gd}; passa(*cmd('rua'), 'remate: a rua', 'vai embora'); E = le(); confere(not sombra.tranca(E) and all(gente.opiniao(E, k, EU)[0] == op0[k] - 2 for k in gd), 'e a guarda volta pensando pior'); valida(E, 'o Adro')

print('6 · a luta pela porta de verdade')
def porta_luta(degrau=1, antes=None, B=None, n=2):
    E = toma('adro', degrau); antes and antes(E); estado.grava(E); A = [{'id': EU}] + [{'id': k} for k in sorted(outros(E), key=lambda k: -(E['gente'][k].get('nivel') or 1))[:n]]
    json.dump(dict(inicio='perto', A=A, B=B or [dict(nome=x, nivel=30, veste=dict(arma=['espada', 'Raro'], armadura=['couro', 'Raro'])) for x in ('Bruto', 'Rato', 'Zé')]), open(_TMP.name + '/c.json', 'w'))
    r = calado(ato.luta_nova, E, _TMP.name + '/c.json', _TMP.name + '/l.json'); S = json.load(open(_TMP.name + '/l.json', encoding='utf-8')); return E, S, next(x for x in S['L'] if x.get('controla'))
E, S, f = porta_luta(); confere((f.get('ramo') or {}).get('k') == 'adro', 'o Adro chega à luta'); amigo = next(o for o in S['L'] if o['lado'] == f['lado'] and o is not f)
confere('SAIU' in str(calado(luta.leva, S, [f"{f['nome']}: repartir Bruto"])), 'inimigo não se reparte')
ofer = False; falou = False
for _ in range(25):
    if S['fim'] or f['estado'] != 'pe': break
    tela = '\n'.join(agora.linhas(S))
    if '`repartir ' in tela and not ofer:
        o = tela.split('`repartir ')[1].split('`')[0]; r = str(calado(luta.leva, S, [f"{f['nome']}: repartir {o}"])); ofer = not r.startswith('SAIU'); confere(ofer and bool(f['ramo'].get('reparte')), f'a tela oferece e a ordem entra: {r[:90]}')
        confere('SAIU' in str(calado(luta.leva, S, [f"{f['nome']}: repartir {o}"])), 'uma vez por luta')
    r = calado(luta.corre, S, interativo=True); json.dumps(S, ensure_ascii=False)
    if str(r).startswith('SAIU'): confere(False, f'a luta quebrou: {r[:90]}'); break
confere(ofer, 'a ordem apareceu na tela')
_R.seed(3); logs = []; luta.duelos(lambda: grupo('a', 3, 'adro', 'remate'), lambda: grupo('b', 3), 1, var=True)
diz0 = luta.diz; luta.diz = lambda S, t, *a, **k: (logs.append(t), diz0(S, t, *a, **k))[1]; luta.duelos(lambda: grupo('a', 3, 'adro', 'remate'), lambda: grupo('b', 3), 30, var=True); luta.diz = diz0
confere(any('REPARTE' in x for x in logs) and any('do golpe (' in x for x in logs), f"o robô reparte, e os colados levam ({sum('REPARTE' in x for x in logs)} vezes, {sum('do golpe (' in x for x in logs)} partes)")

print('7 · o mundo usa')
E = toma('altar'); forca_ = lambda E, k, lado: E['gente'][k]['marca'].__setitem__('ramo', dict(lado=lado, par=TR.LADOS[lado]['par']))
lad = next(k for k in outros(E) if E['gente'][k].get('papel') == 'ladino'); pad = next(k for k in outros(E) if E['gente'][k].get('papel') == 'sacerdote'); tot = prata(E); viu = {}
for lado, quem in (('sem_telhado', lad), ('chave_casa', lad), ('altar', pad), ('adro', pad)):
    E = toma('altar'); forca_(E, quem, lado); moedas(E, EU, 30)
    if lado == 'altar': ap(E, *gente.lembra(E, quem, EU, 'prova', -5))
    if lado == 'chave_casa': [ap(E, *gente.lembra(E, v, EU, 'prova', -3)) for v in outros(E) if E['gente'][v]['papel'] in TA.DONO]
    tot = prata(E); txt = ''; RM._ap.n = ramos.ap_s.n = 0
    for _ in range(45):
        if lado == 'adro' and RA._cansaco(E, EU) < 4: ap(E, ['pessoa', EU, 'cansaco', 'soma', 4])
        dia(E); txt += recados(E)
    nm = E['gente'][quem]['nome']; confere(prata(E) == tot and {'sem_telhado': f'{nm} tirou', 'chave_casa': f'{nm} veio cobrar', 'altar': f'{nm} interditou você', 'adro': f'{nm} leva'}[lado] in txt and not RM._ap.n + ramos.ap_s.n, f'{nm} usa {lado}, e a prata do mundo não muda ({RM._ap.ultimo} {ramos.ap_s.ultimo})')

print('8 · a matriz: comando x situação')
TODOS = [('dono', 'P'), ('dono', 'solta'), ('dono', 'segredo'), ('dono', 'larga'), ('entra', 'P'), ('pouso',), ('ordem',), ('anuncia', 'P'), ('some',), ('da', 'P'), ('verdade', 'quer'), ('interdita', 'P'), ('retrata', 'P'), ('asilo',), ('reparte', 'P'), ('rua',)]
DO = dict(chave_casa=TODOS[:7], sem_telhado=TODOS[7:11] + [('pouso',)], altar=TODOS[11:14] + [('ordem',)], adro=TODOS[14:])
PODE = dict(casa=9, preso={('dono', 'solta'), ('some',), ('asilo',), ('rua',)})
for lado in TA.FEITOS:
    base = toma(lado, 2); hora(base)
    if lado == 'chave_casa':
        cmd('dono', dono); base = ate_dever(le(), lado)
    if lado == 'sem_telhado':
        base['gente'][EU]['marca']['ramo']['usos'] = dict(tirou=dict(q=rico, n=6, lid=CASA), povo={CASA: 10 ** 6}); moedas(base, EU, 20); moedas(base, pob, 2); estado.grava(base)
    if lado == 'altar':
        base = ate_dever(base, lado, 75); base['gente'][ramo(base)['dev']['quem']]['lugar'] = CASA; ap(base, *alma._pagina(base, EU, pobre, 'esconde')); base['mundo']['oculto']['ramos/interditos'] = {pob: dict(por=EU, onde=CASA, ate=10 ** 6)}
    if lado == 'adro': ap(base, ['pessoa', pobre, 'cansaco', 'soma', 5 - RA._cansaco(base, pobre)])
    PESSOA = {'da': pob, 'anuncia': rico, 'retrata': pob}
    for quando in ('casa', 'longe', 'estrada', 'masmorra', 'preso', 'luta aberta', 'morto'):
        bad = []; n = 0
        for c in DO[lado]:
            E = pickle.loads(pickle.dumps(base)); hora(E); p = E['gente'][EU]; longe = next(l for l, v in E['lugares'].items() if v.get('pop') and l != CASA)
            if quando == 'longe': p['lugar'] = longe
            if quando == 'estrada': p['marca']['viagem'] = dict(de=CASA, para=longe, chega=10 ** 6, por='estrada')
            if quando == 'masmorra': p['marca']['masmorra'] = dict(x=1)
            if quando == 'preso': preso(E)
            if quando == 'morto': p['estado'] = 'morto'
            if quando == 'luta aberta': E['turno'].setdefault('lutas', []).append(dict(arq='x', fim=None))
            estado.grava(E); antes = json.dumps([le()['gente'], le()['mundo']], sort_keys=True); ok, t = cmd(*[PESSOA.get(c[0], pobre) if x == 'P' else x for x in c]); n += ok; mudou = json.dumps([le()['gente'], le()['mundo']], sort_keys=True) != antes
            if not ok and (mudou or not t.rstrip().endswith('Nada mudou.')) or ok and quando in ('estrada', 'masmorra', 'luta aberta', 'morto') or ok and quando == 'preso' and c not in PODE['preso'] or ok and quando == 'longe' and ('P' in c or c in (('pouso',), ('ordem',), ('some',), ('rua',), ('dono', 'solta'))): bad.append((c, ok, t[:90]))
        if quando in ('casa', 'preso'): confere(n >= (len(DO[lado]) - 2 if quando == 'casa' and lado != 'adro' else 1), f'{lado}, {quando}: o que deve sair sai ({n})')
        confere(not bad, f'{lado}, {quando}: {n} de {len(DO[lado])} saem, o resto recusa sem mudar nada {bad[:2]}')

print('9 · 200 comandos sorteados')
E = limpo(); V = outros(E); ARGS = ['', 'sim', 'solta', 'larga', 'segredo', 'quer', 'esconde', 'x', '1', EU, V[0], V[1], rico, dono, pobre, E['gente'][V[0]]['nome'].split()[0], CASA]; SAIDAS = []
for lado in TA.FEITOS:
    toma(lado, 2); bad = []
    for _ in range(50):
        c = [_R.choice(list(RA.COMANDOS) + ['dever', 'ver', 'cumpre'])] + [a for a in (_R.choice(ARGS) for _ in range(_R.randrange(3))) if a]
        try: ok, t = cmd(*c)
        except Exception as e: bad.append((c, f'{type(e).__name__}: {e}')); continue
        SAIDAS.append(t)
        if not ok and not t.rstrip().endswith('Nada mudou.'): bad.append((c, t[:80]))
    confere(not bad, f'50 comandos com {lado} {bad[:3]}'); valida(le(), f'os sorteios ({lado})')
confere(not any(' NOME' in t for t in SAIDAS) and not any('None' in t for t in SAIDAS), 'nenhuma saída com NOME ou None solto')

print('10 · 40 dias na cópia, o personagem como é, sem prata e sem metal')
def dias(lado, n, pobre_):
    E = toma(lado, oficina=True) if lado else limpo()
    if pobre_:
        moedas(E, EU, 0); ef = [['pessoa', EU, 'carga.' + k, 'soma', -v] for k, v in E['gente'][EU].get('carga', {}).items() if v > 0]; ef and ap(E, *ef)
    if lado == 'chave_casa': estado.grava(E); cmd('dono', dono); E = le()
    ramos.ap_s.n = RM._ap.n = 0; d0 = E['relogio']['dia']; v0 = set(estado.valida(E))
    for _ in range(n):
        z = [['pessoa', EU, k, 'soma', -v] for k, v in E['gente'][EU]['corpo'].items() if k in ('fome', 'sono', 'cansaco') and v > 0]; z and ap(E, *z)
        r = calado(ato.passa, E, EU, TMU.BLOCOS_DIA, 'descansar', 'nada', True, 'a prova dorme', None, False)
        if isinstance(r, str): confere(False, f'{lado}: parou: {r[:90]}'); break
    estado.grava(E); novo = [x for x in estado.valida(E) if x not in v0]
    confere(E['relogio']['dia'] - d0 == n and ramos.ap_s.n + RM._ap.n == 0 and not novo and not str(calado(ramos.mesa, E)).startswith('SAIU'), f"{lado or 'sem lado'}{', sem nada' if pobre_ else ''}: {E['relogio']['dia'] - d0} dias, nenhum evento recusado, valida igual {ramos.ap_s.ultimo} {RM._ap.ultimo} {novo[:1]}"); return E
for lado in TA.FEITOS: dias(lado, 40, lado in ('sem_telhado', 'adro'))

print('11 · sem lado nenhum, o jogo igual dado por dado')
E = limpo(); f = estado.lutador(E, outros(E)[0]); confere('interdito' not in f and 'asilo' not in f, 'a ficha de quem não tem lado não muda'); confere(G.soma('manha.mais', E, E['gente'][EU], 'furto') == sum(x[1](E, E['gente'][EU], 'furto') or 0 for x in G._REG['manha.mais'] if x[0][2] != 'ramos_altar'), 'a mão não muda sem anúncio')


def registro():
    _R.seed(4); L = []; d0 = luta.diz; luta.diz = lambda S, t, *a, **k: (L.append(t), d0(S, t, *a, **k))[1]; luta.duelos(lambda: grupo('a', 3), lambda: grupo('b', 3), 25, var=True); luta.diz = d0; return L


def mundo():
    """20 dias do mundo; sem lado gravado, o personagem e a prata de todos"""
    _R.seed(4); E = limpo(); RM.T.PAPEL_PAR = dict(par0, ladino=(), sacerdote=(), benzedeira=())
    for _ in range(20): dia(E)
    return {k: [p.get('moedas'), p.get('memoria'), p.get('corpo')] for k, p in E['gente'].items()}


par0 = RM.T.PAPEL_PAR; A, B = registro(), mundo(); fila = {p: L[:] for p, L in G._REG.items()}; V0 = RA.virada
for p, L in G._REG.items(): L[:] = [x for x in L if x[0][2] != 'ramos_altar']
RA.virada = lambda *a: None; tirados = sum(map(len, fila.values())) - sum(map(len, G._REG.values()))
confere(tirados >= 10 and registro() == A, f'25 lutas de 3 contra 3: os mesmos {len(A)} registros com e sem esta leva ({tirados} pontos tirados)'); confere(mundo() == B, '20 dias: a prata, a memória e o corpo de todos iguais')
for p, L in fila.items(): G._REG[p][:] = L
RA.virada = V0; RM.T.PAPEL_PAR = par0
acaba()
