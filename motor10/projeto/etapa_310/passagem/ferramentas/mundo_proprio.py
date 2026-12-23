# roda só as três partes PRÓPRIAS do provas_mundo.py (a vila, o alicerce, a terceira volta), sem os bancos dos módulos
import sys, os
sys.path.insert(0, os.getcwd())
import provas_mundo as P
n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
res = []
for nome, f in (('etapa 1', P.provas), ('alicerce 2', P.provas_alicerce2), ('volta 3', P.provas_volta3)):
    try: mais = f(n)
    except Exception as e:
        import traceback; traceback.print_exc(); mais = [(f'{nome}: ESTOUROU', repr(e), False)]
    res += mais
    for nm, deu, passa in mais: print(f"  {'passa' if passa else 'FALHA'}  [{nome}] {nm[:150]}" + ('' if passa else f"\n         {deu[:900]}"))
print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam.")
