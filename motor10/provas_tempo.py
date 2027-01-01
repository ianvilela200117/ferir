#!/usr/bin/env python3
"""provas_tempo.py — A ETAPA DA VARIEDADE, PROVA DE CONJUNTO: O TEMPO (contrato, seção 7: as áreas juntas até +0,1 s por dia).      (variedade)

Numa CÓPIA do save (pasta temporária; o save nunca é escrito), com todas as frentes:
  TE1 a virada do dia, 30 dias (ou N), por gancho: mediana e P95 do tempo PRÓPRIO de cada um (o virada(E) de cada módulo e cada função pendurada num ponto), e o dia inteiro, contra a mesma cópia sem a etapa
  TE2 os comandos de luta: em memória (luta_nova, a tela agora.linhas, luta_roda, carrega, grava) e o comando de verdade num processo novo (python3 ato.py luta ...)
Diz os 5 mais caros. Falha só se a etapa somar mais de 0,1 s na mediana do dia.

Uso: python3 provas_tempo.py [dias] [lutas]"""
import collections, contextlib, functools, io, json, os, shutil, statistics, subprocess, sys, tempfile, time

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI); sys.dont_write_bytecode = True
_TMP = tempfile.mkdtemp(prefix='provas_tempo_'); PASTA = os.path.join(_TMP, 'save'); os.environ['MOTOR10_MUNDO'] = PASTA
NUM = [int(a) for a in sys.argv[1:] if a.isdigit()]; DIAS = NUM[0] if NUM else 30; LUTAS = NUM[1] if len(NUM) > 1 else 12

import estado, ato, agora, etapa_variedade, ganchos as G, tabelas_mundo as M
import provas_troca      # só a lista das frentes

assert os.path.realpath(PASTA) != os.path.realpath(os.path.join(AQUI, 'mundo'))


def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)


def copia():
    shutil.rmtree(PASTA, ignore_errors=True); shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas'))


def med(v): return statistics.median(v) if v else 0.0
def p95(v): return sorted(v)[min(len(v) - 1, int(round(.95 * (len(v) - 1))))] if v else 0.0


# ---------- o relógio por gancho ----------
DIA = collections.defaultdict(float); CHAMADAS = collections.Counter(); _PILHA = []; LIGADO = [False]


def cronometra(nome, fn):
    @functools.wraps(fn)
    def g(*a, **k):
        if not LIGADO[0]: return fn(*a, **k)
        t = time.perf_counter(); _PILHA.append(0.0)
        try: return fn(*a, **k)
        finally:
            d = time.perf_counter() - t; filhos = _PILHA.pop(); DIA[nome] += d - filhos; CHAMADAS[nome] += 1
            if _PILHA: _PILHA[-1] += d
    return g


def liga_relogios():
    G.carrega()
    for mod in estado.modulos('virada'): mod.virada = cronometra(f'virada · {mod.__name__}', mod.virada)
    for ponto, L in G._REG.items(): G._REG[ponto] = [(o, cronometra(f'{ponto} · {fn.__module__}.{fn.__name__}', fn)) for o, fn in L]
    estado.mortes = cronometra('estado.mortes', estado.mortes); estado.aplica = cronometra('estado.aplica (gravar os eventos no mundo)', estado.aplica)


def dias(E, n):
    """n viradas; devolve [(o dia inteiro, {gancho: tempo próprio})]"""
    out = []
    for _ in range(n):
        DIA.clear(); LIGADO[0] = True; t = time.perf_counter()
        estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); q(ato._mundo_vira, E)
        d = time.perf_counter() - t; LIGADO[0] = False; out.append((d, dict(DIA)))
    return out


# ---------- os comandos ----------
def comandos(n):
    """n lutas abertas e jogadas na cópia (a cada uma o save volta ao que era): {comando: [tempos]}"""
    T = collections.defaultdict(list); falhou = []
    arqs = [k + '.json' for k in estado.ARQS if os.path.exists(os.path.join(PASTA, k + '.json'))]
    foto = {a: open(os.path.join(PASTA, a), 'rb').read() for a in arqs}
    def volta():
        for a, b in foto.items(): open(os.path.join(PASTA, a), 'wb').write(b)
        shutil.rmtree(os.path.join(PASTA, 'lutas'), ignore_errors=True); os.makedirs(os.path.join(PASTA, 'lutas'))
    def t(nome, fn, *a):
        i = time.perf_counter(); r = q(fn, *a); T[nome].append(time.perf_counter() - i); return r
    cen = os.path.join(_TMP, 'cena.json')
    B = ([dict(bicho='lobo', nome='lobo 1'), dict(bicho='lobo', nome='lobo 2')], [dict(nome='Rui', nivel=8, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))],
         [dict(nome=f'salteador {i}', nivel=6, veste=dict(arma=['maça', 'Comum'])) for i in range(5)])
    for i in range(n):
        volta(); E = estado.carrega(); eu = estado.eu(E)
        json.dump(dict(inicio='perto', A=[dict(id=eu, controla=True)], B=B[i % 3]), open(cen, 'w'))
        try:
            E = t('carrega (o save inteiro)', estado.carrega); t('ato.luta_nova', ato.luta_nova, E, cen, 'l.json'); t('grava (o save inteiro)', estado.grava, E)
            arq = E['turno']['lutas'][-1]['arq']
            for _ in range(30):
                S = json.load(open(estado.arq_abre(arq), encoding='utf-8'))
                if S.get('fim'): break
                t('a tela (agora.linhas, com o ensaio ao lado de cada ordem)', agora.linhas, S)
                E = estado.carrega(); t('ato.luta_roda', ato.luta_roda, E, arq, []); estado.grava(E)
        except (Exception, SystemExit) as x: falhou.append(f'luta {i}: {x!r}'[:300])
    for i in range(3):      # o comando de verdade: um processo novo por vez
        volta(); E = estado.carrega(); json.dump(dict(inicio='perto', A=[dict(id=estado.eu(E), controla=True)], B=B[i]), open(cen, 'w'))
        for nome, args in (('PROCESSO ato.py luta nova', ['luta', 'nova', cen, 'p.json']), ('PROCESSO ato.py luta roda', ['luta', 'roda', 'p.json'])):
            ini = time.perf_counter(); r = subprocess.run([sys.executable, 'ato.py', *args], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=PASTA, PYTHONDONTWRITEBYTECODE='1'), capture_output=True, text=True)
            T[nome].append(time.perf_counter() - ini)
            if r.returncode or 'Traceback' in r.stderr: falhou.append(f'{nome}: código {r.returncode}: {(r.stderr or r.stdout).strip()[-300:]}')
    volta()
    return T, falhou


def main():
    T0 = time.time(); fr = provas_troca.frentes()
    # a mesma cópia sem a etapa
    copia(); E = estado.carrega(); tinha = G.vale(E)
    sem = [d for d, _ in dias(E, DIAS)] if not tinha else []
    Tsem = {}
    if not tinha:      # os mesmos comandos antes da etapa
        copia(); Tsem = comandos(LUTAS)[0]
    copia(); E = estado.carrega()
    t = time.perf_counter()
    if not tinha: q(etapa_variedade.entra, E, frentes=fr)
    entrada = time.perf_counter() - t
    liga_relogios(); com = dias(E, DIAS)
    torto = estado.valida(E)
    # TE1
    tot = [d for d, _ in com]; nomes = sorted({k for _, g in com for k in g}); V = {k: [g.get(k, 0.0) for _, g in com] for k in nomes}
    V['(fora dos ganchos: o laço da virada)'] = [d - sum(g.values()) for d, g in com]
    print(f'save do dia {E["relogio"]["dia"] - DIAS}, {DIAS} viradas, {len(fr)} frentes; a entrada custa {entrada:.1f} s; mundo {"válido" if not torto else "TORTO: " + str(torto[:3])}')
    print(f'O DIA INTEIRO: com a etapa mediana {med(tot):.3f} s, P95 {p95(tot):.3f} s' + (f' · sem a etapa mediana {med(sem):.3f} s, P95 {p95(sem):.3f} s · soma {med(tot) - med(sem):+.3f} s' if sem else ''))
    print('por gancho (tempo próprio por dia; ms):       mediana      P95     pior    média')
    ordem = sorted(V, key=lambda k: -sum(V[k]))
    for k in ordem[:20]: print(f'  {k[:58]:58s} {1000 * med(V[k]):8.1f} {1000 * p95(V[k]):8.1f} {1000 * max(V[k]):8.1f} {1000 * sum(V[k]) / len(V[k]):8.1f}')
    print('OS 5 MAIS CAROS da virada (pela soma dos dias): ' + ' · '.join(f'{k} {1000 * sum(V[k]) / len(V[k]):.0f} ms/dia' for k in ordem[:5]))
    # TE2
    if not tinha: copia(); E = estado.carrega(); q(etapa_variedade.entra, E, frentes=fr); q(estado.grava, E)      # a etapa gravada na cópia: os comandos a leem dali
    T, falhou = comandos(LUTAS)
    print(f'\nos comandos de luta ({LUTAS} lutas; ms):           mediana      P95     pior      n   sem a etapa (mediana, P95)')
    for k in sorted(T, key=lambda k: -med(T[k])): print(f'  {k[:58]:58s} {1000 * med(T[k]):8.0f} {1000 * p95(T[k]):8.0f} {1000 * max(T[k]):8.0f} {len(T[k]):6d}' + (f'   {1000 * med(Tsem[k]):8.0f} {1000 * p95(Tsem[k]):8.0f}' if Tsem.get(k) else ''))
    print('OS 5 MAIS CAROS dos comandos: ' + ' · '.join(f'{k} {1000 * med(T[k]):.0f} ms' for k in sorted(T, key=lambda k: -med(T[k]))[:5]))
    for x in falhou[:6]: print('  FALHOU ' + x)
    soma = med(tot) - med(sem) if sem else None
    ruim = bool(torto) or bool(falhou) or (soma is not None and soma > .1)
    print(f'\n{"FALHA " if soma is not None and soma > .1 else "ok    "} TE1 a etapa soma {soma:+.3f} s na mediana do dia (cota +0,100)' if soma is not None else '\n(o save já tem a etapa: sem comparação)')
    print(f'{"FALHA " if falhou else "ok    "} TE2 os comandos de luta correm na cópia do save ({len(falhou)} falha(s))')
    print(f'{time.time() - T0:.0f} s')
    return 1 if ruim else 0


if __name__ == '__main__':
    try: rc = main()
    finally: shutil.rmtree(_TMP, ignore_errors=True)
    sys.exit(rc)
