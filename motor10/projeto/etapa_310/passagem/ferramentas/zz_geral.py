# as provas gerais do provas_mundo.py (sem os bancos que a bateria já roda à parte); uso: python3 mundo_geral.py PASTA_DO_MOTOR N
import os, sys
os.chdir(sys.argv[1]); sys.path.insert(0, sys.argv[1]); n = int(sys.argv[2])
import provas_mundo as P
res = []
for f in (P.provas, P.provas_alicerce2, P.provas_volta3):
    for nm, deu, passa in f(n): res.append(passa); print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
print(f'{sum(map(bool, res))} de {len(res)} provas passam.')
