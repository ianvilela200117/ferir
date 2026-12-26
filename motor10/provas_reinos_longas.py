#!/usr/bin/env python3
"""provas_reinos_longas.py — MOTOR 10, A ETAPA DA VARIEDADE, área 12: AS PROVAS LONGAS DOS REINOS, para rodar em segundo plano (cerca de um minuto e meio com a máquina livre).

As metas são as de cada arquivo, sem uma a menos; aqui só se junta o que não cabe na prova curta:
  provas_reinos.py       RE5 (os 1000 duelos de Vau do Eco) · RE9 (os dois anos com tudo ligado) · RE12 (o mundo inteiro, com duas pontes e duas cidades)
  provas_reinos_leis.py  LE2 (as 1000 entradas com vazio) · LE6 (os 1000 anos dos pregos) · LE9 (os dois anos da prata)
  provas_reinos_mesa.py  ME2 (os anos sem jogador) · ME3 (os doze lances) · ME6 (as 24 essências)
  provas_reinos_vida.py  VI9 (os dois anos) · VI1 e VI4 (nas duas sementes; na prova curta, numa)
  provas_reinos_conserto.py  C7 (o caderno vazio, também na borda) · C11 (o nó, também no empréstimo pequeno)
A prova curta da área são os cinco arquivos sem argumento: provas_reinos.py, provas_reinos_leis.py, provas_reinos_mesa.py, provas_reinos_vida.py e provas_reinos_conserto.py.

Uso: python3 provas_reinos_longas.py            as longas dos cinco
     python3 provas_reinos_longas.py curtas     a prova curta da área: os cinco, dois por vez (até 60 s)"""
import concurrent.futures as cf, os, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); LONGAS = ('provas_reinos', 'provas_reinos_leis', 'provas_reinos_mesa', 'provas_reinos_vida', 'provas_reinos_conserto')
if __name__ == '__main__':
    curtas = sys.argv[1:] == ['curtas']; mal = []; t = time.time(); c0 = os.times()
    roda = lambda p: (p, subprocess.run([sys.executable, os.path.join(AQUI, p + '.py')] + ([] if curtas else ['longas']), cwd=AQUI, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True))
    with cf.ThreadPoolExecutor(2 if curtas else 1) as X:     # as longas, uma por vez: a máquina é dividida
        for p, r in X.map(roda, LONGAS[::-1]): print(f'== {p}\n{r.stdout}', flush=True); mal += [p] if r.returncode else []
    c = os.times(); print(f"{'AS CURTAS' if curtas else 'AS LONGAS'}: {c.children_user - c0.children_user:.0f} s de processador, {time.time() - t:.0f} no relógio · " + ('FALHARAM: ' + ', '.join(mal) if mal else 'todas certas')); sys.exit(1 if mal else 0)
