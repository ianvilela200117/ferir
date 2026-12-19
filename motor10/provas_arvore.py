#!/usr/bin/env python3
"""provas_arvore.py — A ETAPA DOS RAMOS: O BANCO DA BUILD (REGRAS 37; tabelas_arvore.py, arvore.py; as respostas do turno 42).

As metas, escritas ANTES de rodar (o duelo de iguais do banco das habilidades: nível 50, mão de Mestre, tudo Raro, espelhado):
  AR1 A RÉGUA DOS RAMOS: cada ramo de arma cheio (I, a forquilha a, III, IV; e a forquilha b) dá de +3 a +30 pontos de vitória (nenhum ramo morto, nenhum que decida sozinho).
  AR2 A ÁRVORE CHEIA (os três ramos e o selo) dá no máximo +40 pontos.
  AR3 O ITEM DECIDE: a árvore cheia contra a arma uma categoria acima (sem árvore): quem tem a arma vence em 55% ou mais.
  AR4 AS REGRAS DA COMPRA (sem dado): a forquilha fecha o irmão, o degrau pede o de baixo, a mão pede o degrau, os pontos (os da árvore primeiro, depois os livres),
      o selo pede o IV em dois ramos, o cruzamento pede o II nas duas, as vagas (4, +1 a cada 10 níveis), e nenhum nó morto (o prumo acima do teto vira cheio).
  AR5 O GRAVADOR (num mundo de prova, cópia do save): o nó entra pelo evento "arvore", a habilidade nasce no grau do degrau, a forquilha recusada não muda nada, o estado fica inteiro.

Uso: python3 provas_arvore.py [N]       N = lutas por linha (padrão 2.000)"""
import contextlib, io, os, shutil, sys, tempfile
import luta
import tabelas as T
import tabelas_arvore as A
import arvore
from pessoas import padrao, veste

R = 2
FAM = dict(fio='espada', haste='lança', peso='martelo', tiro='arco')


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def build(arv, ramos, forq='a', selo=False):
    """os nós e as habilidades (no grau do degrau) de quem enche estes ramos"""
    nos, hb = [], {}
    a = A.ARVORES[arv]
    for ri in ramos:
        r = a['ramos'][ri]
        for d in (1, 2, 3, 4):
            ns = r['nos'][d]; n = ns[0] if (d != 2 or forq == 'a') else ns[1]
            nos.append(n['chave'])
            for e in n['ef']:
                if e[0] == 'hab': hb[e[1]] = max(hb.get(e[1], 0), arvore.grau_do(n['chave'], e[1]))
    if selo: nos.append(a['selo']['chave'])
    return nos, hb


def lado(nome, fam, nos=None, hb=None, cat=R, arm=R):
    e = arm if T.FAMILIAS[fam]['maos'] == 1 and not T.FAMILIAS[fam].get('distancia') else None
    p = padrao(nome, 50, **({'habilidades': dict(hb)} if hb else {}), **({'arvore': list(nos)} if nos else {}))
    return veste(p, arma=(fam, cat), armadura=('malha', arm), escudo=e)


def vence(fa, fb, n, seed):
    D0 = luta.D; luta.semente(seed); v = 0.0
    try:
        for _ in range(n):
            S = luta.nova(fa(), fb(), quieto=True, inicio='perto'); luta.corre(S)
            v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
    finally: luta.D = D0
    return v / max(1, n)


def pontos(fam, nos, hb, n, seed):
    com = lambda: [lado('com', fam, nos, hb)]; sem = lambda: [lado('sem', fam)]
    a = vence(com, sem, n // 2, seed); b = vence(sem, com, n - n // 2, seed + 7919)
    return 100 * (a + (1 - b)) / 2 - 50


def ok(c): return 'passa' if c else 'FALHA'


def ar1_ar3(N):
    out = []; seed = 4242
    for arv, fam in FAM.items():
        linhas = []
        for ri in range(3):
            for fq in 'ab':
                nos, hb = build(arv, [ri], fq); seed += 13
                v = pontos(fam, nos, hb, N, seed); linhas.append((A.ARVORES[arv]['ramos'][ri]['nome'] + f' ({fq})', v))
        bom = all(3 <= v <= 30 for _, v in linhas)
        out.append(f"  {ok(bom)}  AR1 {A.ARVORES[arv]['nome'].upper()} ({fam}): " + ' · '.join(f"{n} {v:+.1f}" for n, v in linhas))
        nos, hb = build(arv, [0, 1, 2], 'a', selo=True); seed += 13
        v = pontos(fam, nos, hb, N, seed)
        out.append(f"  {ok(v <= 40)}  AR2 {A.ARVORES[arv]['nome'].upper()} CHEIA (a forquilha a, e o selo): {v:+.1f} (até +40)")
        seed += 13
        com = lambda: [lado('arvore', fam, nos, hb)]; acima = lambda: [lado('arma', fam, cat=R + 1)]
        a = vence(acima, com, N // 2, seed); b = vence(com, acima, N - N // 2, seed + 7919); w = 100 * (a + (1 - b)) / 2
        out.append(f"  {ok(w >= 55)}  AR3 O ITEM DECIDE ({fam}): a arma uma acima, sem árvore, contra a árvore cheia: vence {w:.0f}% (55% ou mais)")
    return out


def ar4():
    L = []; erros = []
    p = dict(nome='Prova', nivel=12, estado='vivo', maestria={'forja': 4, 'martelo': 2}, arvore=[], habilidades={})
    def tenta(k, espera_ok):
        r = arvore.recusa(p, k)
        if (r is None) != espera_ok: erros.append(f"{k}: {'recusou: ' + r if r else 'aceitou'}")
        elif r is None:
            p['arvore'].append(k)
            for e in arvore.NOS[k]['ef']:
                if e[0] == 'hab': p['habilidades'][e[1]] = dict(grau=arvore.grau_do(k, e[1]), origem='arvore')
    tenta('forja_dura', False)            # o II sem o I
    tenta('forja_olho', True); tenta('forja_dura', True)
    tenta('forja_leve', False)            # a forquilha fechou
    tenta('forja_nucleo', False)          # o IV sem o III
    tenta('forja_reparo', True)           # o III (mão 4 = Treinado)
    tenta('forja_nucleo', False)          # o IV pede a mão de Mestre (6)
    tenta('forja_selo', False)            # o selo pede o IV em dois ramos
    tenta('x_forja_peso', False)          # o cruzamento pede o II no Peso
    tenta('peso_batida', True); tenta('peso_larga', True)
    P = arvore.pontos(p)
    if P['arvores']['forja'] != (4, 6): erros.append(f"os pontos da forja: {P['arvores']['forja']} (esperado: 4 da mão, 6 gastos)")
    if P['livres'] != (arvore.A.livres_do_nivel(12), 2 + 1): erros.append(f"os livres: {P['livres']} (esperado: {arvore.A.livres_do_nivel(12)} do nível 12 (as faixas do turno 49), 3 gastos: a forja passou 2 da mão; o peso, 3 de 4 da mão (2), 1 a mais)")
    tenta('x_forja_peso', True)
    # as vagas: nível 12 = 5 vagas; a Mão de Reparo ocupa 1
    p['habilidades'].update({f'h{i}': {} for i in range(4)})
    p['habilidades'] = {k: v for k, v in p['habilidades'].items() if not k.startswith('h')} | {k: dict(grau=0) for k in ('sanha', 'riposta', 'teima', 'brado')}
    tenta('forja_tempera', False)         # 5 de 5 vagas: a Têmpera Certa não cabe
    # nenhum nó morto: o prumo no teto vira cheio
    q = dict(nome='Q', nivel=30, estado='vivo', maestria={'forja': 8}, arvore=['forja_olho', 'forja_leve'])
    pr, sobra = arvore.prumo(q, 'forja', 5, 5)
    if (pr, sobra) != (5, 2): erros.append(f"o prumo no teto: {(pr, sobra)} (esperado: 5 e 2 cheios)")
    L.append(f"  {ok(not erros)}  AR4 AS REGRAS DA COMPRA: " + ('a forquilha, o degrau, a mão, os pontos, o selo, o cruzamento, as vagas e o prumo que vira cheio, como escrito' if not erros else '; '.join(erros)))
    return L


def ar5():
    import estado
    tmp = tempfile.mkdtemp(prefix='arvore_'); erros = []
    try:
        shutil.copytree(estado.pasta(), os.path.join(tmp, 'mundo'), ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl'))
        open(os.path.join(tmp, 'mundo', 'eventos.jsonl'), 'w').close()
        os.environ['MOTOR10_MUNDO'] = os.path.join(tmp, 'mundo')
        E = estado.carrega()
        pid = next(k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and not q.get('bicho') and (q.get('maestria') or {}).get('espada', 0) >= 4 and q.get('nivel', 0) >= 20)
        p = E['gente'][pid]; hb0 = dict(p.get('habilidades') or {})
        ks = ['fio_corte', 'fio_gume']
        for k in ks:
            r = arvore.recusa(E['gente'][pid], k)
            if r: erros.append(f'{k}: {r}'); continue
            quieto(estado.aplica, E, 'arvore', arvore.efeitos_poe(E, pid, k), quem=[pid], texto='prova'); estado.grava(E)
        E = estado.carrega(); p = E['gente'][pid]
        if p.get('arvore') != ks: erros.append(f"os nós gravados: {p.get('arvore')}")
        g = (p.get('habilidades') or {}).get('corte_fundo', {})
        if g.get('grau', -1) < 1 or g.get('origem') != 'arvore': erros.append(f"o Corte Fundo: {g}")
        try:
            quieto(estado.aplica, E, 'arvore', [['pessoa', pid, 'arvore', 'poe', 'fio_riposta']], quem=[pid], texto='prova')
            erros.append('a forquilha fechada foi aceita')
        except SystemExit: pass
        E = estado.carrega()
        if E['gente'][pid].get('arvore') != ks: erros.append('a recusa mudou o estado')
        v = estado.valida(E) if hasattr(estado, 'valida') else []
        if v: erros.append(f'o estado: {v[:3]}')
    finally:
        os.environ.pop('MOTOR10_MUNDO', None); shutil.rmtree(tmp, ignore_errors=True)
    return [f"  {ok(not erros)}  AR5 O GRAVADOR (um mundo de prova): " + ('o nó entra pelo evento, a habilidade nasce no grau do degrau, a forquilha fechada recusa sem mudar nada, o estado inteiro' if not erros else '; '.join(map(str, erros)))]


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 2000
    so = next((a.split('=', 1)[1].split(',') for a in sys.argv[1:] if a.startswith('so=')), None)
    print(f"O BANCO DA BUILD ({N} lutas por linha)")
    if not so or 'AR4' in so:
        for l in ar4(): print(l)
    if not so or 'AR5' in so:
        for l in ar5(): print(l)
    if not so or 'AR1' in so:
        for l in ar1_ar3(N): print(l, flush=True)
