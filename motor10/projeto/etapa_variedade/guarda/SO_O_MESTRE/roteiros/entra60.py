import sys,io,contextlib
sys.path.insert(0,sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3])
import gera,estado,etapa_variedade as EV,ganchos; ganchos.carrega()
for s in range(a,b):
    try:
        with contextlib.redirect_stdout(io.StringIO()): E=gera.mundo(s); E=E[0] if isinstance(E,tuple) else E; EV.entra(E,frentes=tuple(sys.argv[4].split(',')))
        v=estado.valida(E)
        if v: print(s,'INVÁLIDO',str(v)[:200])
    except BaseException as x: print(s,'QUEBROU',type(x).__name__,str(x)[:200])
print('fim',a,b)
