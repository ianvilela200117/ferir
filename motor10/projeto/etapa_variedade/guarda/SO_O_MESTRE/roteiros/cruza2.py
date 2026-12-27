import sys,os,shutil,io,contextlib,random,traceback,copy; M=os.getcwd(); sys.path.insert(0,M)
P='__SCRATCH__/ensaio/cz2'; shutil.rmtree(P,ignore_errors=True); shutil.copytree(M+'/mundo',P); os.environ['MOTOR10_MUNDO']=P; os.chdir(P)
import estado, etapa_variedade as EV, ganchos as G, ato, terras, materiais_mundo as MM, caca, caderno, tabelas_materiais as TM, mercado
E=estado.carrega(); eu=estado.eu(E); EV.entra(E,frentes=('materiais','terras','reinos','alma','tramas'))
[terras.abre(E,k,eu) for k in terras.T_]; G.carrega()
prob=0
def corre(f,*a):
    global prob
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): r=f(*a)
        return 'ok '+(r.get('texto','') if isinstance(r,dict) else str(r or ''))+b.getvalue()
    except SystemExit as z: return 'RECUSA '+str(z)
    except Exception: prob+=1; return 'ERRO '+traceback.format_exc()[-900:]
tir=0
for k in terras.T_:
    l=terras.lid(E,k); x=E['lugares'].get(l)
    if not x: continue
    for m,n in list((x.get('veios') or {}).items()):
        if n<1 or m not in TM.MATERIAL: continue
        for via in ('coletar','terras'):
            D=copy.deepcopy(E); p=D['gente'][eu]; v=next(iter(x.get('vizinhos') or []),None)
            if not v: continue
            p['lugar']=v; p['atributos'].update({a:95 for a in p['atributos']}); p['maestria']['coleta']=6; p['pv']=p.get('pvmax') or p['pv']
            for c in [y for y,q in D['gente'].items() if q.get('vai_com')==eu]: pass
            for q in ('corda','tocha'): p.setdefault('carga',{})[q]=5
            p['carga']['madeira:0']=9
            estado.aplica(D,'investigar',caderno.aprende(D,eu,f'lugar/{l}@{m}','viu'))
            try: assert not estado.valida(D)
            except AssertionError: print('valida antes',estado.valida(D)[:2])
            antes=mercado.prata_do_mundo(D)
            if via=='coletar':
                r=corre(MM.abre_veio,D,eu,m,l,(),6,{}); 
                for _ in range(8):
                    s=caca.saida(D['gente'][eu])
                    if not s or D['gente'][eu]['estado']!='vivo': break
                    r+=' || '+corre(caca.fugir if s['fase']=='encontro' else caca.volta,D,eu) if s['fase']!='luta' else ' || '+corre(caca.luta_roda,D,eu,[])
            else:
                ef,d=terras._tira_ef(D,eu,l,m); r=d
                if ef: r+=corre(estado.aplica,D,'coletar',ef,l,[eu],'tira')[:60]
            got={b:q for b,q in D['gente'][eu]['carga'].items() if b.startswith(m)}; tir+=bool(got)
            e=estado.valida(D); 
            if e: prob+=1
            print(k,'|',m,'|',via,'|',got,'| cru',(D['mundo']['oculto'].get(f'cru/{eu}') or {}).get(m),'| valida',e[:2],'|',r.replace('\n',' / ')[-330 if 'ERRO' not in r else -900:])
print('PROBLEMAS',prob,'tirou',tir)
