"""ensaio.py MOTOR10 FRENTES DIAS [save|semente N] : abre uma CÓPIA do save (ou mundo novo), faz a entrada das frentes e vira DIAS dias. Mede prata, validade, ficha, bytes, tempo, MESA."""
import sys, os, shutil, time, json, io, contextlib, hashlib
M, FR, D = sys.argv[1], [x for x in sys.argv[2].split(',') if x], int(sys.argv[3]); modo = sys.argv[4] if len(sys.argv) > 4 else 'save'
P = f'__SCRATCH__/ensaio/m{os.getpid()}'
if modo == 'save': shutil.copytree(M + '/mundo', P)
else: os.makedirs(P)
os.environ['MOTOR10_MUNDO'] = P; sys.path.insert(0, M); os.chdir(P)
import estado, ato, mercado, etapa_variedade as V
import tabelas_mundo as TM
q = io.StringIO()
def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
if modo == 'save': E = quieto(estado.carrega)
else: import gera; E = gera.mundo(int(modo))
eu = estado.eu(E); h = lambda: hashlib.md5(json.dumps(E['gente'].get(eu), sort_keys=True).encode()).hexdigest()[:8]
print('dia', E['relogio']['dia'], 'prata', mercado.prata_do_mundo(E), 'ficha', h(), 'valida', estado.valida(E)[:3])
tam = lambda: len(json.dumps({k: v for k, v in E.items() if k != 'log'}, default=str))
import types; MM = types.SimpleNamespace()
def mesa():
    try: return len(quieto(MM.texto, E).encode()) if hasattr(MM, 'texto') else None
    except Exception as e: return repr(e)[:100]
a = tam(); t = time.process_time()
if FR: L = V.entra(E, frentes=FR); print('entrada', len(L), 'linhas', round(time.process_time() - t, 1), 's; mundo +', tam() - a, 'B; ficha', h())
p0 = mercado.prata_do_mundo(E); b0 = tam(); t = time.process_time(); pior = 0
for d in range(D):
    t1 = time.process_time()
    estado.aplica(E, 'tempo', [['relogio', TM.BLOCOS_DIA]], texto='um dia'); quieto(ato._mundo_vira, E); pior = max(pior, time.process_time() - t1)
    if d % 7 == 6 or d == D - 1:
        e = estado.valida(E); pr = mercado.prata_do_mundo(E)
        if e: print('TORTO no dia', E['relogio']['dia'], e[:4]); break
        if abs(pr - p0) > 1e-6: print('PRATA', E['relogio']['dia'], p0, '->', pr); p0 = pr
print(f'{D} dias: {(time.process_time() - t) / max(1, D):.3f} s/dia (pior {pior:.2f}); mundo {tam() - b0:+} B; prata {mercado.prata_do_mundo(E)}; ficha', h(), 'vivo', E['gente'][eu]['estado'] if eu else None)
for k in ('novos', 'eventos', 'pendentes'):
    if isinstance(E.get(k), list): print(k, len(E[k]), sum(len(json.dumps(x, ensure_ascii=False, default=str)) for x in E[k]) // max(1, D), 'B/dia')
n = E['mundo'].get('noticias') or {}; print('noticias', len(n), 'oculto', len(json.dumps(E['mundo'].get('oculto') or {}, default=str)))
shutil.rmtree(P)
